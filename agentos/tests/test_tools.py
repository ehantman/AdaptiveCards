import unittest

from agentos.errors import AlreadyRegistered, NotFound, ToolError
from agentos.tools.base import ToolRegistry
from agentos.tools.builtin import install


class TestToolRegistry(unittest.TestCase):
    def test_register_and_call(self) -> None:
        r = ToolRegistry()

        @r.register("greet", description="say hi")
        def greet(name: str) -> str:
            return f"hi {name}"

        self.assertEqual(r.call("greet", name="ada"), "hi ada")
        self.assertIn("greet", list(r.names()))

    def test_duplicate_registration(self) -> None:
        r = ToolRegistry()
        r.register("x")(lambda: 1)
        with self.assertRaises(AlreadyRegistered):
            r.register("x")(lambda: 2)

    def test_unknown_tool(self) -> None:
        r = ToolRegistry()
        with self.assertRaises(NotFound):
            r.call("missing")

    def test_bad_args(self) -> None:
        r = ToolRegistry()
        r.register("needs_arg")(lambda x: x)
        with self.assertRaises(ToolError):
            r.call("needs_arg", wrong=1)

    def test_builtins_install(self) -> None:
        r = install(ToolRegistry())
        self.assertEqual(r.call("echo", text="hello"), "hello")
        self.assertEqual(r.call("math.add", a=2, b=3), 5)
        self.assertEqual(r.call("string.upper", text="abc"), "ABC")
        self.assertEqual(r.call("json.parse", text='{"a": 1}'), {"a": 1})


if __name__ == "__main__":
    unittest.main()
