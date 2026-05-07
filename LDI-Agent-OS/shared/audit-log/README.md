# Audit Log — Schema and Operations

> The audit log is the SOC 2 anchor for LDI Agent OS. Owner: Raine. Review cadence: daily aggregation, weekly review of `high` entries, monthly governance report to Evan + Robert.

## Storage

- **Path:** `shared/audit-log/activity.jsonl`
- **Format:** JSON Lines (one JSON object per line). Append-only.
- **Rotation:** Owned by Raine. Until rotation policy is defined, the file is not rotated.

## Line schema

```json
{
  "timestamp": "ISO-8601",
  "agent": "<tier>.<dept>.<sub-agent>",
  "user": "<email or system>",
  "task": "<short verb phrase>",
  "data_touched": ["<resource paths or system names>"],
  "sensitivity_tier": "low|medium|high",
  "status": "started|completed|failed|escalated",
  "handoff_to": "<target agent or null>",
  "notes": "<free text, no PII>"
}
```

### Field rules

- **`agent`** — fully qualified identifier. Examples: `tier1.router`, `tier0.scaffolder`, `tier2.business-analyst.proposal-builder`, `tier2.sales-operations.rfp-analyst`. The router is `tier1.router`.
- **`user`** — the human (or `system`) on whose behalf the action ran. For autonomous scheduled runs, use `system:<schedule-id>`.
- **`task`** — short verb phrase. E.g. `"draft RFP response section"`, `"reconcile April invoices"`, `"route handoff"`.
- **`data_touched`** — concrete resource references. Paths under `LDI-Agent-OS/`, system names like `eautomate.account.<id>`, sharepoint URLs, etc. Never include raw PII.
- **`sensitivity_tier`** — inherits the highest tier of any resource in `data_touched`. A handoff that crosses tiers logs at the higher tier.
- **`status`** — lifecycle. `started` and `completed`/`failed`/`escalated` form a pair; long-running tasks may emit interim `started` lines but must terminate with one of the closing statuses.
- **`handoff_to`** — set when this action emitted a handoff block. The receiving agent emits its own `started` entry with the same correlation context in `notes`.
- **`notes`** — free text, **no PII, no message contents, no client-identifying narrative beyond `data_touched`**.

## Standing instruction (echoed in every agent's `CLAUDE.md`)

> Every agent appends one JSON line per significant action to `shared/audit-log/activity.jsonl` using the schema in `shared/audit-log/README.md`. "Significant" includes: task start, task completion or failure, every cross-department handoff, every read of a `medium` or `high` sensitivity resource, and every write to a department-bound file. Read-only access to `low` resources may be batched into a single completion entry.

## Operations

| Cadence | Action | Owner |
|---|---|---|
| Daily | Aggregate count by agent, sensitivity tier, and status; alert on anomalies | Raine |
| Weekly | Spot-review every `high` entry; confirm `data_touched` is paths/system-names, not PII | Raine |
| Weekly | Skill-library diff: which skills were invoked from which departments | Sam |
| Monthly | Governance report to Evan + Robert | Evan (rolled up by Raine) |

## SOC 2 mapping

See `governance/soc2-pointers.md` for the field-to-control-family mapping.
