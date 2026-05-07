from __future__ import annotations

from typing import Iterable

from ..errors import AlreadyRegistered, NotFound
from .base import Agent


class AgentRegistry:
    def __init__(self) -> None:
        self._agents: dict[str, Agent] = {}

    def register(self, agent: Agent) -> Agent:
        if not agent.name:
            raise ValueError("agent.name is required")
        if agent.name in self._agents:
            raise AlreadyRegistered(f"agent {agent.name!r} already registered")
        self._agents[agent.name] = agent
        return agent

    def get(self, name: str) -> Agent:
        try:
            return self._agents[name]
        except KeyError as exc:
            raise NotFound(f"unknown agent {name!r}") from exc

    def names(self) -> Iterable[str]:
        return list(self._agents)

    def describe(self) -> list[dict[str, str]]:
        return [a.describe() for a in self._agents.values()]
