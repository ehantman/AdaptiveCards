from __future__ import annotations

import json
import sqlite3
import threading
import time
from contextlib import contextmanager
from typing import Any, Iterator

from ..agents.runtime import Invocation
from ..errors import NotFound
from ..workflows.definition import Workflow
from ..workflows.engine import WorkflowRun

_SCHEMA = """
CREATE TABLE IF NOT EXISTS workflows (
    name        TEXT PRIMARY KEY,
    definition  TEXT NOT NULL,
    created_at  REAL NOT NULL,
    updated_at  REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS workflow_runs (
    id          TEXT PRIMARY KEY,
    workflow    TEXT NOT NULL,
    status      TEXT NOT NULL,
    payload     TEXT NOT NULL,
    started_at  REAL,
    finished_at REAL
);
CREATE INDEX IF NOT EXISTS idx_runs_workflow ON workflow_runs(workflow);
CREATE TABLE IF NOT EXISTS invocations (
    id          TEXT PRIMARY KEY,
    agent       TEXT NOT NULL,
    payload     TEXT NOT NULL,
    started_at  REAL NOT NULL,
    finished_at REAL
);
CREATE INDEX IF NOT EXISTS idx_invocations_agent ON invocations(agent);
"""


class Store:
    """Lightweight SQLite-backed persistence for workflows and runs."""

    def __init__(self, path: str = "agentos.db") -> None:
        self.path = path
        self._lock = threading.Lock()
        self._conn = sqlite3.connect(path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        with self._tx() as cur:
            cur.executescript(_SCHEMA)

    @contextmanager
    def _tx(self) -> Iterator[sqlite3.Cursor]:
        with self._lock:
            cur = self._conn.cursor()
            try:
                yield cur
                self._conn.commit()
            except Exception:
                self._conn.rollback()
                raise
            finally:
                cur.close()

    def close(self) -> None:
        with self._lock:
            self._conn.close()

    # --- workflows ---

    def save_workflow(self, workflow: Workflow) -> None:
        now = time.time()
        payload = json.dumps(workflow.to_dict())
        with self._tx() as cur:
            cur.execute(
                """INSERT INTO workflows(name, definition, created_at, updated_at)
                   VALUES (?, ?, ?, ?)
                   ON CONFLICT(name) DO UPDATE SET
                       definition = excluded.definition,
                       updated_at = excluded.updated_at""",
                (workflow.name, payload, now, now),
            )

    def load_workflow(self, name: str) -> Workflow:
        with self._tx() as cur:
            row = cur.execute(
                "SELECT definition FROM workflows WHERE name = ?", (name,)
            ).fetchone()
        if not row:
            raise NotFound(f"workflow {name!r} not found")
        return Workflow.from_dict(json.loads(row["definition"]))

    def list_workflows(self) -> list[dict[str, Any]]:
        with self._tx() as cur:
            rows = cur.execute(
                "SELECT name, definition, created_at, updated_at FROM workflows ORDER BY name"
            ).fetchall()
        return [
            {
                "name": r["name"],
                "created_at": r["created_at"],
                "updated_at": r["updated_at"],
                "definition": json.loads(r["definition"]),
            }
            for r in rows
        ]

    def delete_workflow(self, name: str) -> None:
        with self._tx() as cur:
            cur.execute("DELETE FROM workflows WHERE name = ?", (name,))

    # --- workflow runs ---

    def save_run(self, run: WorkflowRun) -> None:
        with self._tx() as cur:
            cur.execute(
                """INSERT INTO workflow_runs(id, workflow, status, payload, started_at, finished_at)
                   VALUES (?, ?, ?, ?, ?, ?)
                   ON CONFLICT(id) DO UPDATE SET
                       status = excluded.status,
                       payload = excluded.payload,
                       finished_at = excluded.finished_at""",
                (
                    run.id,
                    run.workflow,
                    run.status.value,
                    json.dumps(run.to_dict()),
                    run.started_at,
                    run.finished_at,
                ),
            )

    def load_run(self, run_id: str) -> dict[str, Any]:
        with self._tx() as cur:
            row = cur.execute(
                "SELECT payload FROM workflow_runs WHERE id = ?", (run_id,)
            ).fetchone()
        if not row:
            raise NotFound(f"run {run_id!r} not found")
        return json.loads(row["payload"])

    def list_runs(self, workflow: str | None = None, limit: int = 100) -> list[dict[str, Any]]:
        with self._tx() as cur:
            if workflow:
                rows = cur.execute(
                    "SELECT payload FROM workflow_runs WHERE workflow = ? "
                    "ORDER BY started_at DESC LIMIT ?",
                    (workflow, limit),
                ).fetchall()
            else:
                rows = cur.execute(
                    "SELECT payload FROM workflow_runs ORDER BY started_at DESC LIMIT ?",
                    (limit,),
                ).fetchall()
        return [json.loads(r["payload"]) for r in rows]

    # --- invocations ---

    def save_invocation(self, inv: Invocation) -> None:
        with self._tx() as cur:
            cur.execute(
                """INSERT INTO invocations(id, agent, payload, started_at, finished_at)
                   VALUES (?, ?, ?, ?, ?)
                   ON CONFLICT(id) DO UPDATE SET
                       payload = excluded.payload,
                       finished_at = excluded.finished_at""",
                (inv.id, inv.agent, json.dumps(inv.to_dict()), inv.started_at, inv.finished_at),
            )

    def list_invocations(self, agent: str | None = None, limit: int = 100) -> list[dict[str, Any]]:
        with self._tx() as cur:
            if agent:
                rows = cur.execute(
                    "SELECT payload FROM invocations WHERE agent = ? "
                    "ORDER BY started_at DESC LIMIT ?",
                    (agent, limit),
                ).fetchall()
            else:
                rows = cur.execute(
                    "SELECT payload FROM invocations ORDER BY started_at DESC LIMIT ?",
                    (limit,),
                ).fetchall()
        return [json.loads(r["payload"]) for r in rows]
