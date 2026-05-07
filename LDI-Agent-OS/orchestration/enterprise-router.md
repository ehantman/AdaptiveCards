# Enterprise Master Router -- Behavior Spec

**Owner:** Sam Oakes (operational), Raine (compliance review)
**Companion to:** the root `CLAUDE.md` (the actual router prompt)
**Last revised:** 2026-05-07

This file documents how the Tier 1 router behaves at runtime. It is the
ops-side description; the prompt itself lives in `~/LDI-Agent-OS/CLAUDE.md`.

## Inputs to a routing decision

1. The current request (free text or a structured handoff block from
   another agent).
2. `orchestration/department-registry.json` -- ground truth of which
   departments are `live`.
3. `governance/acceptable-use-policy.md` -- what is allowed.
4. `governance/approved-tools.md` -- what tools each tier may invoke.
5. `shared/knowledge-base/escalation-rules.md` -- when a request
   elevates beyond simple routing.
6. `shared/knowledge-base/manufacturer-index.md` and
   `shared/knowledge-base/enterprise-accounts.md` -- topical hints.

## How the router parses a handoff block

The block has four required fields. The router applies these checks in
order; the first failure halts.

| Step | Check                                                                        |
| ---- | ---------------------------------------------------------------------------- |
| 1    | All four lines present and well-formed                                       |
| 2    | `target-dept` exists in the registry as `live`, OR is `build-engine`, OR is `_system` |
| 3    | `target-sub-agent` exists in the dept's `agents/` (resolved via the dept's `routing.json`) |
| 4    | Caller's sensitivity tier >= payload's sensitivity tier                       |
| 5    | No escalation rule fires; if any does, route to `_system.governance` instead |
| 6    | `return-to` is well-formed                                                   |

If all six pass, the router emits the handoff and logs the routing
entry.

## Sensitivity-tier gates between departments

The router enforces:

- A Tier 1 destination cannot receive a Tier 3 payload.
- A Tier 2 destination can receive a Tier 3 payload only if the request
  carries a Raine approval id (recorded as `approval: "<id>"` in the
  context object).
- A Tier 3 destination can receive any tier; the destination is
  responsible for redaction on egress.

Tier of a payload is the **maximum** tier across any data referenced --
data classification follows the source, not the request text.

## Routing the response

When the target sub-agent returns:

1. The router validates the response is well-formed (same handoff block
   structure with `return-to` pointing at the original caller).
2. The router rewrites the routing entry in
   `orchestration/cross-dept-handoff-log.md` to mark it `closed` with a
   timestamp.
3. The router appends a `route` action audit-log line.
4. The response goes to the original caller's `return-to` address.

## Logging

Every routing decision (success or refusal) emits two lines:

- One in `shared/audit-log/activity.jsonl` (production audit trail).
- One in `orchestration/cross-dept-handoff-log.md` (router-specific
  human-readable view).

The two are redundant on purpose -- the audit log serves SOC 2; the
handoff log serves Sam's weekly review.

## Concurrency

The router is single-threaded per session. If a session opens a second
in-flight handoff before the first returns, the router refuses the
second with a `concurrency` block.

## Failure handling

| Failure                              | Router action                                          |
| ------------------------------------ | ------------------------------------------------------ |
| Pre-read file missing                | Halt; block; surface to Raine                          |
| Registry stale (entry malformed)     | Halt; block; surface to Sam (Deployer fix)             |
| Target dept timeout                  | Mark handoff `partial`; return error to caller         |
| Target dept returns malformed reply  | Mark handoff `error`; surface to Sam                   |
| Audit-log unwritable                 | Halt all routing until resolved (this is a SOC 2 stop) |

## Things the router does NOT do

- The router does not author content. It hands off and observes.
- The router does not edit any department file.
- The router does not write the registry. Only the Deployer does.
- The router does not silently retry on a refusal. Refusals require an
  approver.
