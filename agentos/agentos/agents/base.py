from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from ..tools.base import ToolRegistry


@dataclass
class AgentContext:
    """Per-invocation context handed to an agent."""

    tools: "ToolRegistry"
    metadata: dict[str, Any] = field(default_factory=dict)
    parent_run_id: str | None = None


class Agent:
    """Base class for agents.

    Subclasses set ``name`` and implement ``handle``. ``handle`` returns any
    JSON-serializable value; the runtime captures it as the agent's response.
    """

    name: str = ""
    description: str = ""

    def handle(self, message: Any, ctx: AgentContext) -> Any:
        raise NotImplementedError

    def describe(self) -> dict[str, Any]:
        return {"name": self.name, "description": self.description}
