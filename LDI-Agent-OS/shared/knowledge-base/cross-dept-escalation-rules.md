# Cross-Department Escalation Rules

> Authoritative reference for the Tier 1 router. Sub-agents emit a handoff block (see `orchestration/enterprise-router.md`); the router validates the target against `orchestration/department-registry.json` and applies the rules below.

## General principles

1. **Sensitivity inherits upward.** A handoff that touches a `high` sensitivity-tier resource is logged as `high` end-to-end, even if the originating sub-agent is `low`.
2. **Ambiguous routes ask the user.** The router never guesses between two plausible targets.
3. **Every handoff produces two log entries** — one in `shared/audit-log/activity.jsonl`, one in `orchestration/cross-dept-handoff-log.md`.
4. **No cross-tenant data movement** without Raine's prior sign-off recorded in `governance/`.

## Standard escalation patterns

| Trigger | Originating | Routes to | Notes |
|---|---|---|---|
| RFP arrives mentioning service KPIs | sales-operations.rfp-analyst | business-analyst.kpi-analyst | KPI data assembly |
| Pricing dispute on an invoice | business-analyst.billing-analyst | sales-operations.pricing-advisor | Confirm contract pricing |
| Stalled deal touches existing service contract | sales-operations.deal-tracker | service-field-ops.dispatcher | Confirm SLA status |
| RFP includes legal terms (MSA / DPA / BAA) | sales-operations.rfp-analyst | governance escalation → Raine | Out-of-band; pause auto-response |

## Sensitivity-tier ceilings

| Tier | Auto-route allowed? | Requires human-in-loop? |
|---|---|---|
| low | yes | no |
| medium | yes | optional (dept lead can require) |
| high | yes, **with confirmation** | yes — originating dept lead must acknowledge in audit log |

## Hard stops (router refuses to route)

- Any handoff to a department whose registry entry has `status: "deprecated"`.
- Any handoff whose `data_touched` includes a path under `governance/` from a non-governance agent.
- Any handoff that would write to `orchestration/department-registry.json` from any agent other than the Deployer.
