import os
import tempfile
import unittest

from agentos.errors import NotFound
from agentos.persistence.store import Store
from agentos.workflows.definition import Step, Workflow
from agentos.workflows.engine import RunStatus, WorkflowRun


class TestStore(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".db")
        self.tmp.close()
        self.store = Store(self.tmp.name)

    def tearDown(self) -> None:
        self.store.close()
        os.unlink(self.tmp.name)

    def test_workflow_round_trip(self) -> None:
        wf = Workflow(name="w1", steps=[Step(id="s", kind="tool", target="echo", input={"text": "x"})])
        self.store.save_workflow(wf)
        loaded = self.store.load_workflow("w1")
        self.assertEqual(loaded.to_dict(), wf.to_dict())

    def test_workflow_upsert(self) -> None:
        wf = Workflow(name="w", steps=[Step(id="s", kind="tool", target="echo")])
        self.store.save_workflow(wf)
        wf2 = Workflow(name="w", steps=[Step(id="s2", kind="tool", target="echo")])
        self.store.save_workflow(wf2)
        self.assertEqual(self.store.load_workflow("w").steps[0].id, "s2")

    def test_missing_workflow(self) -> None:
        with self.assertRaises(NotFound):
            self.store.load_workflow("ghost")

    def test_run_round_trip(self) -> None:
        run = WorkflowRun(id="r1", workflow="w", status=RunStatus.SUCCEEDED, started_at=1.0, finished_at=2.0)
        self.store.save_run(run)
        loaded = self.store.load_run("r1")
        self.assertEqual(loaded["status"], "succeeded")
        self.assertEqual(loaded["workflow"], "w")

    def test_list_runs_filter(self) -> None:
        self.store.save_run(WorkflowRun(id="a", workflow="x", status=RunStatus.SUCCEEDED, started_at=1.0))
        self.store.save_run(WorkflowRun(id="b", workflow="y", status=RunStatus.SUCCEEDED, started_at=2.0))
        rows = self.store.list_runs(workflow="x")
        self.assertEqual([r["id"] for r in rows], ["a"])


if __name__ == "__main__":
    unittest.main()
