from __future__ import annotations

import logging
import time
import uuid
from dataclasses import dataclass, field
from typing import Any

from ..tools.base import ToolRegistry
from .base import AgentContext
from .registry import AgentRegistry

logger = logging.getLogger("agentos.runtime")


@dataclass
class Invocation:
    id: str
    agent: str
    message: Any
    started_at: float
    finished_at: float | None = None
    result: Any = None
    error: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def ok(self) -> bool:
        return self.error is None

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "agent": self.agent,
            "message": self.message,
            "started_at": self.started_at,
            "finished_at": self.finished_at,
            "result": self.result,
            "error": self.error,
            "metadata": self.metadata,
        }


class AgentRuntime:
    """Dispatches messages to agents and records invocations."""

    def __init__(
        self,
        agents: AgentRegistry,
        tools: ToolRegistry | None = None,
    ) -> None:
        self.agents = agents
        self.tools = tools or ToolRegistry()
        self._history: list[Invocation] = []

    def dispatch(
        self,
        agent_name: str,
        message: Any,
        *,
        metadata: dict[str, Any] | None = None,
        parent_run_id: str | None = None,
    ) -> Invocation:
        agent = self.agents.get(agent_name)
        ctx = AgentContext(tools=self.tools, metadata=metadata or {}, parent_run_id=parent_run_id)
        inv = Invocation(
            id=uuid.uuid4().hex,
            agent=agent_name,
            message=message,
            started_at=time.time(),
            metadata=metadata or {},
        )
        try:
            inv.result = agent.handle(message, ctx)
        except Exception as exc:
            inv.error = f"{type(exc).__name__}: {exc}"
            logger.exception("agent %s failed", agent_name)
        finally:
            inv.finished_at = time.time()
            self._history.append(inv)
        return inv

    def history(self) -> list[Invocation]:
        return list(self._history)
