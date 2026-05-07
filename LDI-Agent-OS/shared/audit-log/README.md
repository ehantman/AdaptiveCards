# LDI Agent OS -- Audit Log

**Owner:** Raine
**Production file:** `activity.jsonl`
**Build progress file:** `build-progress.jsonl` (Claude Code scaffold checkpoints)
**Retention:** 12 months minimum (then cold-storage archive)
**Format:** newline-delimited JSON; append only

The audit log is the single artifact supporting LDI's SOC 2 trajectory
across every department. It is treated as a production system. Every
significant action by every agent appends one line.

## Schema

```json
{
  "ts": "2026-05-07T14:00:00-04:00",
  "agent": "build-engine.scaffolder",
  "dept": "sales-operations",
  "task": "Generate Standard Department Package",
  "action": "write",
  "data_touched": ["departments/sales-operations/CLAUDE.md", "departments/sales-operations/agents/rfp-analyst/CLAUDE.md"],
  "sensitivity_tier": 2,
  "user": "sam.oakes@ldi",
  "status": "ok"
}
```

### Field contract

| Field            | Type        | Required | Notes                                                   |
| ---------------- | ----------- | -------- | ------------------------------------------------------- |
| ts               | ISO-8601    | yes      | Local TZ acceptable; UTC preferred                      |
| agent            | string      | yes      | `tier.dept.sub-agent` or `build-engine.<agent>`         |
| dept             | string      | yes      | dept slug; `_system` for cross-cutting                  |
| task             | string      | yes      | One-line description                                    |
| action           | string      | yes      | `read | write | invoke | route | block | escalate | error` |
| data_touched     | string[]    | yes      | Paths or resource refs; redacted to label if Tier 3     |
| sensitivity_tier | 1 \| 2 \| 3 | yes      | Highest tier touched in this action                     |
| user             | string      | when known | LDI principal who initiated; `_agent` for unattended  |
| status           | string      | yes      | `ok | partial | blocked | error`                       |

## Append rule

Every agent CLAUDE.md mandates: "Log every significant action to
`shared/audit-log/activity.jsonl` using the standard schema." Significant
means: any read of Tier 2+ data, any write, any cross-agent route, any
block or escalate decision.

## Raine's review cadence

- **Daily:** aggregate over the last 24h. Anomaly check: spikes in
  `block` / `error`, Tier 3 actions without approval, agents acting
  outside their declared tier, off-hours bursts.
- **Weekly:** cross-dept handoff log review (`orchestration/cross-dept-handoff-log.md`).
- **Monthly:** sample 30 entries; spot-check completeness per acceptance
  criterion 4.
- **Quarterly:** review schema for fitness; bump if needed.

## Spot-check completeness

For any randomly selected 5-minute window, audit entries must reconstruct:
who acted, what data class was touched, what action, what result -- without
needing to consult any other log. The Validator and Deployer agents both
verify this on their own emissions.

## Archive policy

After 12 months, lines roll to LDI cold storage with read-only access for
Raine and external auditors. The file rotation procedure is owned by Dan
and lives in the infrastructure runbook (out of scope for this repo).

## Build progress file

`build-progress.jsonl` is a separate stream used by Claude Code during the
initial scaffold. It is not part of the production audit trail. Once the
system is live, no agent writes to it.
