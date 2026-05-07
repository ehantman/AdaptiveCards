from __future__ import annotations

import json
from typing import Any

from .base import ToolRegistry


def install(registry: ToolRegistry) -> ToolRegistry:
    @registry.register("echo", description="Return the input text unchanged.")
    def echo(text: str) -> str:
        return text

    @registry.register("json.parse", description="Parse a JSON string into an object.")
    def json_parse(text: str) -> Any:
        return json.loads(text)

    @registry.register("json.dump", description="Serialize an object to a JSON string.")
    def json_dump(value: Any) -> str:
        return json.dumps(value)

    @registry.register("math.add", description="Add two numbers.")
    def math_add(a: float, b: float) -> float:
        return a + b

    @registry.register("string.upper", description="Uppercase the input string.")
    def string_upper(text: str) -> str:
        return text.upper()

    return registry
