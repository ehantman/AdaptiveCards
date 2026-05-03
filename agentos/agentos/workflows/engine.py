from __future__ import annotations

import logging
import re
import time
import uuid
from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from ..agents.runtime import AgentRuntime
from ..errors import StepFailed
from ..tools.base import ToolRegistry
from .definition import Step, Workflow

logger = logging.getLogger("agentos.workflows")

_TEMPLATE_RE = re.compile(r"\{\{\s*([^}]+?)\s*\}\}")


class RunStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"


@dataclass
class StepResult:
    step_id: str
    status: RunStatus
    result: Any = None
    error: str | None = None
    attempts: int = 0
    started_at: float | None = None
    finished_at: float | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "step_id": self.step_id,
            "status": self.status.value,
            "result": self.result,
            "error": self.error,
            "attempts": self.attempts,
            "started_at": self.started_at,
            "finished_at": self.finished_at,
        }


@dataclass
class WorkflowRun:
    id: str
    workflow: str
    status: RunStatus
    inputs: dict[str, Any] = field(default_factory=dict)
    steps: dict[str, StepResult] = field(default_factory=dict)
    started_at: float | None = None
    finished_at: float | None = None
    error: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "workflow": self.workflow,
            "status": self.status.value,
            "inputs": self.inputs,
            "steps": {k: v.to_dict() for k, v in self.steps.items()},
            "started_at": self.started_at,
            "finished_at": self.finished_at,
            "error": self.error,
        }


def _resolve_path(root: dict[str, Any], path: str) -> Any:
    cur: Any = root
    for part in path.split("."):
        if isinstance(cur, dict):
            if part not in cur:
                raise KeyError(f"missing key {part!r} in template path {path!r}")
            cur = cur[part]
        else:
            cur = getattr(cur, part)
    return cur


def render(value: Any, scope: dict[str, Any]) -> Any:
    """Render ``{{ path.to.value }}`` references inside strings, lists, dicts."""
    if isinstance(value, str):
        # Whole-string template -> return the raw value (preserves type).
        m = _TEMPLATE_RE.fullmatch(value.strip())
        if m:
            return _resolve_path(scope, m.group(1))
        return _TEMPLATE_RE.sub(lambda mm: str(_resolve_path(scope, mm.group(1))), value)
    if isinstance(value, list):
        return [render(v, scope) for v in value]
    if isinstance(value, dict):
        return {k: render(v, scope) for k, v in value.items()}
    return value


class WorkflowEngine:
    """Executes workflows against an AgentRuntime and ToolRegistry.

    Steps without unsatisfied dependencies run sequentially in topological
    order. Each step supports retries with linear backoff.
    """

    def __init__(self, runtime: AgentRuntime, tools: ToolRegistry | None = None) -> None:
        self.runtime = runtime
        self.tools = tools or runtime.tools

    def run(self, workflow: Workflow, inputs: dict[str, Any] | None = None) -> WorkflowRun:
        inputs = inputs or {}
        run = WorkflowRun(
            id=uuid.uuid4().hex,
            workflow=workflow.name,
            status=RunStatus.RUNNING,
            inputs=inputs,
            started_at=time.time(),
        )
        scope: dict[str, Any] = {"inputs": inputs, "steps": {}}
        try:
            for step in workflow.topological_order():
                result = self._run_step(step, scope, parent_run_id=run.id)
                run.steps[step.id] = result
                scope["steps"][step.id] = {"result": result.result, "error": result.error}
                if result.status is RunStatus.FAILED:
                    run.status = RunStatus.FAILED
                    run.error = f"step {step.id} failed: {result.error}"
                    raise StepFailed(step.id, RuntimeError(result.error or "unknown"))
            run.status = RunStatus.SUCCEEDED
        except StepFailed:
            pass  # already recorded
        finally:
            run.finished_at = time.time()
        return run

    def _run_step(self, step: Step, scope: dict[str, Any], *, parent_run_id: str) -> StepResult:
        result = StepResult(step_id=step.id, status=RunStatus.RUNNING, started_at=time.time())
        rendered = render(step.input, scope)
        last_error: str | None = None
        for attempt in range(step.retries + 1):
            result.attempts = attempt + 1
            try:
                if step.kind == "tool":
                    kwargs = rendered if isinstance(rendered, dict) else {"value": rendered}
                    result.result = self.tools.call(step.target, **kwargs)
                elif step.kind == "agent":
                    inv = self.runtime.dispatch(
                        step.target, rendered, parent_run_id=parent_run_id
                    )
                    if not inv.ok:
                        raise RuntimeError(inv.error or "agent error")
                    result.result = inv.result
                else:
                    raise ValueError(f"unknown step kind {step.kind!r}")
                result.status = RunStatus.SUCCEEDED
                result.finished_at = time.time()
                return result
            except Exception as exc:
                last_error = f"{type(exc).__name__}: {exc}"
                logger.warning(
                    "step %s attempt %d failed: %s", step.id, attempt + 1, last_error
                )
                if attempt < step.retries and step.retry_backoff_seconds > 0:
                    time.sleep(step.retry_backoff_seconds * (attempt + 1))
        result.status = RunStatus.FAILED
        result.error = last_error
        result.finished_at = time.time()
        return result
