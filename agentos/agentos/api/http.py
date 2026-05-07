from __future__ import annotations

import json
import logging
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Callable

from ..errors import AgentOSError, NotFound
from ..workflows.definition import Workflow
from .app import App

logger = logging.getLogger("agentos.http")

Route = tuple[str, re.Pattern[str], Callable[..., Any]]


class Router:
    def __init__(self) -> None:
        self.routes: list[Route] = []

    def add(self, method: str, pattern: str, handler: Callable[..., Any]) -> None:
        regex = re.compile("^" + re.sub(r"\{(\w+)\}", r"(?P<\1>[^/]+)", pattern) + "$")
        self.routes.append((method.upper(), regex, handler))

    def match(self, method: str, path: str) -> tuple[Callable[..., Any], dict[str, str]] | None:
        for m, regex, handler in self.routes:
            if m != method.upper():
                continue
            mm = regex.match(path)
            if mm:
                return handler, mm.groupdict()
        return None


def build_router(app: App) -> Router:
    r = Router()

    def list_agents() -> Any:
        return app.agents.describe()

    def list_tools() -> Any:
        return app.tools.describe()

    def invoke_agent(name: str, body: dict[str, Any]) -> Any:
        inv = app.runtime.dispatch(name, body.get("message"), metadata=body.get("metadata") or {})
        app.store.save_invocation(inv)
        return inv.to_dict()

    def list_workflows() -> Any:
        return app.store.list_workflows()

    def create_workflow(body: dict[str, Any]) -> Any:
        wf = Workflow.from_dict(body)
        app.store.save_workflow(wf)
        return wf.to_dict()

    def get_workflow(name: str) -> Any:
        return app.store.load_workflow(name).to_dict()

    def delete_workflow(name: str) -> Any:
        app.store.delete_workflow(name)
        return {"deleted": name}

    def run_workflow(name: str, body: dict[str, Any]) -> Any:
        wf = app.store.load_workflow(name)
        run = app.engine.run(wf, inputs=body.get("inputs") or {})
        app.store.save_run(run)
        return run.to_dict()

    def list_runs(name: str | None = None) -> Any:
        return app.store.list_runs(workflow=name)

    def get_run(run_id: str) -> Any:
        return app.store.load_run(run_id)

    r.add("GET", "/health", lambda: {"status": "ok"})
    r.add("GET", "/agents", list_agents)
    r.add("POST", "/agents/{name}/invoke", invoke_agent)
    r.add("GET", "/tools", list_tools)
    r.add("GET", "/workflows", list_workflows)
    r.add("POST", "/workflows", create_workflow)
    r.add("GET", "/workflows/{name}", get_workflow)
    r.add("DELETE", "/workflows/{name}", delete_workflow)
    r.add("POST", "/workflows/{name}/runs", run_workflow)
    r.add("GET", "/workflows/{name}/runs", lambda name: list_runs(name))
    r.add("GET", "/runs/{run_id}", get_run)
    return r


def _json_response(handler: BaseHTTPRequestHandler, status: int, body: Any) -> None:
    payload = json.dumps(body, default=str).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(payload)))
    handler.end_headers()
    handler.wfile.write(payload)


def make_handler(router: Router) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        server_version = "AgentOS/0.1"

        def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
            logger.info("%s - %s", self.address_string(), format % args)

        def _dispatch(self, method: str) -> None:
            match = router.match(method, self.path.split("?", 1)[0])
            if not match:
                return _json_response(self, 404, {"error": "not found"})
            handler, kwargs = match
            body: dict[str, Any] = {}
            length = int(self.headers.get("Content-Length") or 0)
            if length:
                raw = self.rfile.read(length)
                try:
                    body = json.loads(raw.decode("utf-8")) if raw else {}
                except json.JSONDecodeError:
                    return _json_response(self, 400, {"error": "invalid JSON body"})
            try:
                # Pass body as keyword for handlers that accept it.
                import inspect

                sig = inspect.signature(handler)
                call_kwargs: dict[str, Any] = dict(kwargs)
                if "body" in sig.parameters:
                    call_kwargs["body"] = body
                result = handler(**call_kwargs)
                _json_response(self, 200, result)
            except NotFound as exc:
                _json_response(self, 404, {"error": str(exc)})
            except AgentOSError as exc:
                _json_response(self, 400, {"error": str(exc)})
            except Exception as exc:  # pragma: no cover - defensive
                logger.exception("unhandled error")
                _json_response(self, 500, {"error": f"{type(exc).__name__}: {exc}"})

        def do_GET(self) -> None:
            self._dispatch("GET")

        def do_POST(self) -> None:
            self._dispatch("POST")

        def do_DELETE(self) -> None:
            self._dispatch("DELETE")

    return Handler


def serve(app: App, host: str = "127.0.0.1", port: int = 8080) -> ThreadingHTTPServer:
    """Start the HTTP server. Returns the server (caller controls lifecycle)."""
    router = build_router(app)
    server = ThreadingHTTPServer((host, port), make_handler(router))
    logger.info("AgentOS HTTP listening on http://%s:%d", host, port)
    return server
