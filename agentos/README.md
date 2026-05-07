# AgentOS

Foundation for LDI Connect's agentic workforce, workflow, and automation
platform. Pure-Python (stdlib only) so it runs anywhere with Python 3.10+.

## What's in the foundation

| Layer | Module | Purpose |
| --- | --- | --- |
| Agents | `agentos.agents` | Agent base class, registry, runtime/dispatcher |
| Tools | `agentos.tools` | Pluggable tool/skill system agents can call |
| Workflows | `agentos.workflows` | DAG-based workflow definitions and execution engine |
| Persistence | `agentos.persistence` | SQLite-backed store for agents, workflows, runs |
| API | `agentos.api` | HTTP server (stdlib) + CLI |

## Quick start

```bash
cd agentos
# Either install the package (`pip install -e .`) or set PYTHONPATH=.
PYTHONPATH=. python -m agentos serve --port 8080
# in another shell
PYTHONPATH=. python -m agentos run-workflow --path examples/demo_workflow.json --inputs '{"text":"hello"}'
```

## Programmatic example

```python
from agentos import AgentRuntime, AgentRegistry, ToolRegistry
from agentos.agents import Agent

tools = ToolRegistry()

@tools.register("echo")
def echo(text: str) -> str:
    return text

class Greeter(Agent):
    name = "greeter"
    def handle(self, message, ctx):
        return ctx.tools.call("echo", text=f"hello, {message}")

agents = AgentRegistry()
agents.register(Greeter())

runtime = AgentRuntime(agents=agents, tools=tools)
print(runtime.dispatch("greeter", "world"))
```

## Layout

```
agentos/
  agents/        Agent base, registry, runtime
  tools/         Tool registry + builtins
  workflows/     Workflow definitions + engine
  persistence/   SQLite store
  api/           HTTP API + CLI
tests/           Unit tests (stdlib unittest)
examples/        Example agents and workflows
```

## Tests

```bash
cd agentos
PYTHONPATH=. python -m unittest discover -s tests -v
```
