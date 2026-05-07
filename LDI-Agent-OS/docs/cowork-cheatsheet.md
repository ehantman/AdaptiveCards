# Appendix C -- Cowork Command Cheatsheet

Quick reference for everyone using the Agent OS inside Cowork.

| Command / Pattern                       | What it does                                                  | When to use                                                  |
| --------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------ |
| `Attach Folder`                         | Give the Cowork session r/w on `~/LDI-Agent-OS/`              | First action every session                                   |
| `/schedule`                             | Convert a task into a recurring scheduled run                 | Daily audit, weekly rolls, monthly governance, +30 reviews   |
| Settings -> Cowork -> Global instructions | Persistent per-session instructions                         | Identity, policy reference, default tone                     |
| Folder instructions (`.claude/scope`)   | Project-specific instructions on folder open                  | Root router prompt, governance preamble                      |
| Plugins                                 | Bundle of skills + connectors + sub-agents                    | Distribution via private marketplace (Build Engine, Client)  |
| `-> routing: <agent>`                   | Structured handoff block (canonical)                          | Every cross-agent and cross-department call                  |
| `/desktop handoff`                      | Hand off CLI session to Desktop                               | Switching from CLI scaffolding to visual review              |

## Reading the canonical handoff block

```
-> routing: <target-dept>.<target-sub-agent>
-> reason: <one-sentence reason>
-> context: <payload the target needs>
-> return-to: <originating-dept>.<originating-sub-agent>
```

Four lines, in that order. The router parses on these four exactly. If
you're hand-typing one of these, copy the format from the root
`CLAUDE.md`.

## Routing shortcuts

- `-> routing: _root` -- talk to the Tier 1 router itself (rare).
- `-> routing: build-engine.<agent>` -- talk to a Build Engine
  sub-agent (Sam, Evan, Matt only).
- `-> routing: <dept>.<sub-agent>` -- talk to a department.
- `-> routing: _system.governance` -- escalate to Raine.

## Common patterns

- "I need a report on X" -> `business-analyst.intake-clarifier`.
- "Pricing question" -> `sales-operations.pricing-advisor` (when live).
- "Read this RFP and draft a response" -> `sales-operations.rfp-analyst` (when live).
- "Refresh the service scorecard" -> `business-analyst.dashboard-publisher`.

## What you cannot do from a Client plugin session

- Invoke any Build Engine sub-agent.
- Edit `governance/`, `orchestration/department-registry.json`, or
  `shared/audit-log/activity.jsonl` directly.
- Promote a skill to the shared library.
- Create a new department.

If you need any of those, ask Sam.

## Identity check

If you're unsure the right plugin is loaded, type `-> routing: _root`.
The expected response is:

> LDI Agent OS v2.0.0 -- Tier 1 Enterprise Master Router. Pre-read
> complete: AUP, NIST, approved-tools, escalation-rules. Registry loaded.
