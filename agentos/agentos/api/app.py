from __future__ import annotations

from dataclasses import dataclass

from ..agents.registry import AgentRegistry
from ..agents.runtime import AgentRuntime
from ..persistence.store import Store
from ..tools.base import ToolRegistry
from ..tools.builtin import install as install_builtin_tools
from ..workflows.engine import WorkflowEngine


@dataclass
class App:
    """Container that wires the foundation together."""

    tools: ToolRegistry
    agents: AgentRegistry
    runtime: AgentRuntime
    engine: WorkflowEngine
    store: Store

    def close(self) -> None:
        self.store.close()


def build_default_app(db_path: str = "agentos.db") -> App:
    tools = install_builtin_tools(ToolRegistry())
    agents = AgentRegistry()
    runtime = AgentRuntime(agents=agents, tools=tools)
    engine = WorkflowEngine(runtime=runtime, tools=tools)
    store = Store(db_path)
    return App(tools=tools, agents=agents, runtime=runtime, engine=engine, store=store)
