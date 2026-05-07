import unittest

from agentos.agents.base import Agent
from agentos.agents.registry import AgentRegistry
from agentos.agents.runtime import AgentRuntime
from agentos.errors import CycleDetected, WorkflowError
from agentos.tools.base import ToolRegistry
from agentos.tools.builtin import install
from agentos.workflows.definition import Step, Workflow
from agentos.workflows.engine import RunStatus, WorkflowEngine, render


class Reverser(Agent):
    name = "reverser"

    def handle(self, message, ctx):
        return str(message)[::-1]


def _engine() -> WorkflowEngine:
    tools = install(ToolRegistry())
    agents = AgentRegistry()
    agents.register(Reverser())
    runtime = AgentRuntime(agents=agents, tools=tools)
    return WorkflowEngine(runtime=runtime, tools=tools)


class TestRender(unittest.TestCase):
    def test_full_string_template_returns_value(self) -> None:
        scope = {"inputs": {"name": "ada"}, "steps": {"a": {"result": [1, 2]}}}
        self.assertEqual(render("{{inputs.name}}", scope), "ada")
        self.assertEqual(render("{{steps.a.result}}", scope), [1, 2])

    def test_partial_string_template(self) -> None:
        scope = {"inputs": {"name": "ada"}}
        self.assertEqual(render("hi {{inputs.name}}!", scope), "hi ada!")

    def test_nested(self) -> None:
        scope = {"inputs": {"x": 1}}
        out = render({"a": "{{inputs.x}}", "b": ["{{inputs.x}}", 9]}, scope)
        self.assertEqual(out, {"a": 1, "b": [1, 9]})


class TestWorkflowDefinition(unittest.TestCase):
    def test_cycle_detected(self) -> None:
        with self.assertRaises(CycleDetected):
            Workflow(
                name="bad",
                steps=[
                    Step(id="a", kind="tool", target="echo", depends_on=["b"]),
                    Step(id="b", kind="tool", target="echo", depends_on=["a"]),
                ],
            )

    def test_unknown_dependency(self) -> None:
        with self.assertRaises(WorkflowError):
            Workflow(
                name="bad",
                steps=[Step(id="a", kind="tool", target="echo", depends_on=["x"])],
            )

    def test_serialization_round_trip(self) -> None:
        wf = Workflow(
            name="w",
            steps=[
                Step(id="a", kind="tool", target="echo", input={"text": "hi"}),
                Step(id="b", kind="agent", target="reverser", input="{{steps.a.result}}", depends_on=["a"]),
            ],
        )
        data = wf.to_dict()
        wf2 = Workflow.from_dict(data)
        self.assertEqual(wf.to_dict(), wf2.to_dict())


class TestWorkflowExecution(unittest.TestCase):
    def test_two_step_pipeline(self) -> None:
        engine = _engine()
        wf = Workflow(
            name="rev-pipeline",
            steps=[
                Step(id="a", kind="tool", target="echo", input={"text": "hello"}),
                Step(id="b", kind="agent", target="reverser",
                     input="{{steps.a.result}}", depends_on=["a"]),
            ],
        )
        run = engine.run(wf)
        self.assertEqual(run.status, RunStatus.SUCCEEDED)
        self.assertEqual(run.steps["a"].result, "hello")
        self.assertEqual(run.steps["b"].result, "olleh")

    def test_failure_short_circuits(self) -> None:
        engine = _engine()
        wf = Workflow(
            name="fail",
            steps=[
                Step(id="a", kind="tool", target="echo", input={"missing": "x"}),
            ],
        )
        run = engine.run(wf)
        self.assertEqual(run.status, RunStatus.FAILED)
        self.assertIsNotNone(run.steps["a"].error)

    def test_retries(self) -> None:
        # Tool that fails the first call then succeeds.
        tools = install(ToolRegistry())
        attempts: dict[str, int] = {"n": 0}

        @tools.register("flaky")
        def flaky() -> str:
            attempts["n"] += 1
            if attempts["n"] < 2:
                raise RuntimeError("nope")
            return "ok"

        agents = AgentRegistry()
        runtime = AgentRuntime(agents=agents, tools=tools)
        engine = WorkflowEngine(runtime=runtime, tools=tools)
        wf = Workflow(
            name="retry",
            steps=[Step(id="x", kind="tool", target="flaky", input={}, retries=2)],
        )
        run = engine.run(wf)
        self.assertEqual(run.status, RunStatus.SUCCEEDED)
        self.assertEqual(run.steps["x"].attempts, 2)
        self.assertEqual(run.steps["x"].result, "ok")

    def test_inputs_propagate(self) -> None:
        engine = _engine()
        wf = Workflow(
            name="in",
            steps=[
                Step(id="a", kind="agent", target="reverser", input="{{inputs.text}}"),
            ],
        )
        run = engine.run(wf, inputs={"text": "abc"})
        self.assertEqual(run.steps["a"].result, "cba")


if __name__ == "__main__":
    unittest.main()
