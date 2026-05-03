import json
import os
import tempfile
import threading
import unittest
import urllib.request

from agentos.api.app import build_default_app
from agentos.api.http import serve


class TestHTTP(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".db")
        cls.tmp.close()
        cls.app = build_default_app(cls.tmp.name)
        cls.server = serve(cls.app, host="127.0.0.1", port=0)
        cls.host, cls.port = cls.server.server_address[:2]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()
        cls.app.close()
        os.unlink(cls.tmp.name)

    def _url(self, path: str) -> str:
        return f"http://{self.host}:{self.port}{path}"

    def _request(self, method: str, path: str, body=None):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(
            self._url(path),
            data=data,
            method=method,
            headers={"Content-Type": "application/json"} if data else {},
        )
        with urllib.request.urlopen(req) as resp:
            return resp.status, json.loads(resp.read().decode())

    def test_health(self) -> None:
        status, body = self._request("GET", "/health")
        self.assertEqual(status, 200)
        self.assertEqual(body, {"status": "ok"})

    def test_workflow_lifecycle(self) -> None:
        wf = {
            "name": "http-wf",
            "steps": [
                {"id": "a", "kind": "tool", "target": "string.upper", "input": {"text": "hi"}},
            ],
        }
        status, body = self._request("POST", "/workflows", wf)
        self.assertEqual(status, 200)
        self.assertEqual(body["name"], "http-wf")

        status, body = self._request("GET", "/workflows/http-wf")
        self.assertEqual(status, 200)
        self.assertEqual(len(body["steps"]), 1)

        status, run = self._request("POST", "/workflows/http-wf/runs", {"inputs": {}})
        self.assertEqual(status, 200)
        self.assertEqual(run["status"], "succeeded")
        self.assertEqual(run["steps"]["a"]["result"], "HI")

        status, runs = self._request("GET", "/workflows/http-wf/runs")
        self.assertEqual(status, 200)
        self.assertEqual(len(runs), 1)


if __name__ == "__main__":
    unittest.main()
