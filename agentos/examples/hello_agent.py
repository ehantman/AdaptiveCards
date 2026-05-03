"""Minimal agent + tool example.

Run from the agentos/ directory:

    PYTHONPATH=. python examples/hello_agent.py
"""

from agentos.agents.base import Agent
from agentos.agents.registry import AgentRegistry
from agentos.agents.runtime import AgentRuntime
from agentos.tools.base import ToolRegistry
from agentos.tools.builtin import install


class Greeter(Agent):
    name = "greeter"
    description = "Greets a name using the echo tool."

    def handle(self, message, ctx):
        return ctx.tools.call("echo", text=f"hello, {message}!")


def main() -> None:
    tools = install(ToolRegistry())
    agents = AgentRegistry()
    agents.register(Greeter())
    runtime = AgentRuntime(agents=agents, tools=tools)
    inv = runtime.dispatch("greeter", "world")
    print(inv.result)


if __name__ == "__main__":
    main()
