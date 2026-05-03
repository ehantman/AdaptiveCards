import unittest

from agentos.agents.base import Agent, AgentContext
from agentos.agents.registry import AgentRegistry
from agentos.agents.runtime import AgentRuntime
from agentos.errors import AlreadyRegistered, NotFound
from agentos.tools.base import ToolRegistry
from agentos.tools.builtin import install


class Echoer(Agent):
    name = "echoer"

    def handle(self, message, ctx: AgentContext):
        return ctx.tools.call("echo", text=str(message))


class Boom(Agent):
    name = "boom"

    def handle(self, message, ctx):
        raise RuntimeError("kapow")


class TestAgents(unittest.TestCase):
    def test_register_and_dispatch(self) -> None:
        agents = AgentRegistry()
        agents.register(Echoer())
        runtime = AgentRuntime(agents=agents, tools=install(ToolRegistry()))

        inv = runtime.dispatch("echoer", "ping")
        self.assertTrue(inv.ok)
        self.assertEqual(inv.result, "ping")
        self.assertEqual(len(runtime.history()), 1)

    def test_unknown_agent(self) -> None:
        runtime = AgentRuntime(agents=AgentRegistry(), tools=ToolRegistry())
        with self.assertRaises(NotFound):
            runtime.dispatch("nope", "x")

    def test_duplicate_registration(self) -> None:
        agents = AgentRegistry()
        agents.register(Echoer())
        with self.assertRaises(AlreadyRegistered):
            agents.register(Echoer())

    def test_error_captured(self) -> None:
        agents = AgentRegistry()
        agents.register(Boom())
        runtime = AgentRuntime(agents=agents)
        inv = runtime.dispatch("boom", None)
        self.assertFalse(inv.ok)
        self.assertIn("kapow", inv.error or "")


if __name__ == "__main__":
    unittest.main()
