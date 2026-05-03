from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path
from typing import Any

from ..config import Config
from ..workflows.definition import Workflow
from .app import build_default_app
from .http import serve


def _print(value: Any) -> None:
    sys.stdout.write(json.dumps(value, indent=2, default=str) + "\n")


def cmd_serve(args: argparse.Namespace) -> int:
    cfg = Config()
    app = build_default_app(args.db or cfg.db_path)
    server = serve(app, host=args.host or cfg.http_host, port=args.port or cfg.http_port)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
        app.close()
    return 0


def cmd_register_workflow(args: argparse.Namespace) -> int:
    app = build_default_app(args.db)
    try:
        data = json.loads(Path(args.path).read_text())
        wf = Workflow.from_dict(data)
        app.store.save_workflow(wf)
        _print({"saved": wf.name})
    finally:
        app.close()
    return 0


def cmd_list_workflows(args: argparse.Namespace) -> int:
    app = build_default_app(args.db)
    try:
        _print(app.store.list_workflows())
    finally:
        app.close()
    return 0


def cmd_run_workflow(args: argparse.Namespace) -> int:
    app = build_default_app(args.db)
    try:
        if args.path:
            data = json.loads(Path(args.path).read_text())
            wf = Workflow.from_dict(data)
            app.store.save_workflow(wf)
        else:
            wf = app.store.load_workflow(args.name)
        inputs = json.loads(args.inputs) if args.inputs else {}
        run = app.engine.run(wf, inputs=inputs)
        app.store.save_run(run)
        _print(run.to_dict())
        return 0 if run.status.value == "succeeded" else 1
    finally:
        app.close()


def cmd_list_runs(args: argparse.Namespace) -> int:
    app = build_default_app(args.db)
    try:
        _print(app.store.list_runs(workflow=args.workflow, limit=args.limit))
    finally:
        app.close()
    return 0


def cmd_show_run(args: argparse.Namespace) -> int:
    app = build_default_app(args.db)
    try:
        _print(app.store.load_run(args.run_id))
    finally:
        app.close()
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="agentos", description="AgentOS control CLI")
    p.add_argument("--db", default=None, help="path to SQLite database")
    sub = p.add_subparsers(dest="command", required=True)

    s = sub.add_parser("serve", help="run the HTTP API")
    s.add_argument("--host", default=None)
    s.add_argument("--port", type=int, default=None)
    s.set_defaults(func=cmd_serve)

    s = sub.add_parser("register-workflow", help="register a workflow JSON file")
    s.add_argument("path")
    s.set_defaults(func=cmd_register_workflow)

    s = sub.add_parser("list-workflows", help="list registered workflows")
    s.set_defaults(func=cmd_list_workflows)

    s = sub.add_parser("run-workflow", help="run a workflow (by name or JSON file)")
    g = s.add_mutually_exclusive_group(required=True)
    g.add_argument("--name", help="name of a previously registered workflow")
    g.add_argument("--path", help="path to a workflow JSON file (saves it then runs)")
    s.add_argument("--inputs", help="inputs as JSON string", default=None)
    s.set_defaults(func=cmd_run_workflow)

    s = sub.add_parser("list-runs", help="list workflow runs")
    s.add_argument("--workflow", default=None)
    s.add_argument("--limit", type=int, default=20)
    s.set_defaults(func=cmd_list_runs)

    s = sub.add_parser("show-run", help="show a single workflow run")
    s.add_argument("run_id")
    s.set_defaults(func=cmd_show_run)
    return p


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(levelname)s %(message)s")
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
