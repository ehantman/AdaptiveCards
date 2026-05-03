from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal

from ..errors import CycleDetected, WorkflowError

StepKind = Literal["agent", "tool"]


@dataclass
class Step:
    id: str
    kind: StepKind
    target: str  # agent name or tool name
    input: Any = None  # static value or template like "{{steps.foo.result}}"
    depends_on: list[str] = field(default_factory=list)
    retries: int = 0
    retry_backoff_seconds: float = 0.0

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "kind": self.kind,
            "target": self.target,
            "input": self.input,
            "depends_on": list(self.depends_on),
            "retries": self.retries,
            "retry_backoff_seconds": self.retry_backoff_seconds,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Step":
        return cls(
            id=data["id"],
            kind=data["kind"],
            target=data["target"],
            input=data.get("input"),
            depends_on=list(data.get("depends_on", [])),
            retries=int(data.get("retries", 0)),
            retry_backoff_seconds=float(data.get("retry_backoff_seconds", 0.0)),
        )


@dataclass
class Workflow:
    name: str
    steps: list[Step]
    description: str = ""

    def __post_init__(self) -> None:
        ids = [s.id for s in self.steps]
        if len(set(ids)) != len(ids):
            raise WorkflowError("duplicate step ids")
        valid = set(ids)
        for step in self.steps:
            for dep in step.depends_on:
                if dep not in valid:
                    raise WorkflowError(f"step {step.id!r} depends on unknown step {dep!r}")
        self.topological_order()  # raises CycleDetected if invalid

    def topological_order(self) -> list[Step]:
        by_id = {s.id: s for s in self.steps}
        in_deg = {s.id: len(s.depends_on) for s in self.steps}
        out: list[Step] = []
        ready = [sid for sid, d in in_deg.items() if d == 0]
        adj: dict[str, list[str]] = {s.id: [] for s in self.steps}
        for s in self.steps:
            for dep in s.depends_on:
                adj[dep].append(s.id)
        while ready:
            ready.sort()  # deterministic order
            sid = ready.pop(0)
            out.append(by_id[sid])
            for nxt in adj[sid]:
                in_deg[nxt] -= 1
                if in_deg[nxt] == 0:
                    ready.append(nxt)
        if len(out) != len(self.steps):
            raise CycleDetected("workflow contains a cycle")
        return out

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "description": self.description,
            "steps": [s.to_dict() for s in self.steps],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Workflow":
        return cls(
            name=data["name"],
            description=data.get("description", ""),
            steps=[Step.from_dict(s) for s in data["steps"]],
        )
