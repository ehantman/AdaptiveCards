from __future__ import annotations

import inspect
from dataclasses import dataclass, field
from typing import Any, Callable, Iterable

from ..errors import AlreadyRegistered, NotFound, ToolError


@dataclass
class Tool:
    name: str
    fn: Callable[..., Any]
    description: str = ""
    schema: dict[str, Any] = field(default_factory=dict)

    def __call__(self, **kwargs: Any) -> Any:
        try:
            return self.fn(**kwargs)
        except TypeError as exc:
            raise ToolError(f"bad arguments for tool {self.name!r}: {exc}") from exc


def _infer_schema(fn: Callable[..., Any]) -> dict[str, Any]:
    sig = inspect.signature(fn)
    params: dict[str, Any] = {}
    required: list[str] = []
    for name, p in sig.parameters.items():
        if p.kind in (inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD):
            continue
        ann = p.annotation if p.annotation is not inspect._empty else "Any"
        params[name] = {"type": getattr(ann, "__name__", str(ann))}
        if p.default is inspect._empty:
            required.append(name)
    return {"parameters": params, "required": required}


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, Tool] = {}

    def register(
        self, name: str, *, description: str = ""
    ) -> Callable[[Callable[..., Any]], Tool]:
        def decorator(fn: Callable[..., Any]) -> Tool:
            self.add(Tool(name=name, fn=fn, description=description, schema=_infer_schema(fn)))
            return self._tools[name]

        return decorator

    def add(self, tool: Tool) -> None:
        if tool.name in self._tools:
            raise AlreadyRegistered(f"tool {tool.name!r} already registered")
        self._tools[tool.name] = tool

    def get(self, name: str, /) -> Tool:
        try:
            return self._tools[name]
        except KeyError as exc:
            raise NotFound(f"unknown tool {name!r}") from exc

    def call(self, name: str, /, **kwargs: Any) -> Any:
        return self.get(name)(**kwargs)

    def names(self) -> Iterable[str]:
        return list(self._tools)

    def describe(self) -> list[dict[str, Any]]:
        return [
            {"name": t.name, "description": t.description, "schema": t.schema}
            for t in self._tools.values()
        ]
