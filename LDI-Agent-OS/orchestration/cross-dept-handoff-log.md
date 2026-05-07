# Cross-Department Handoff Log

**Owner:** Tier 1 Enterprise Master Router (this is its log)
**Format:** append-only, human-readable, dated
**Companion file:** `shared/audit-log/activity.jsonl` (production audit trail)
**Reviewed:** Sam (weekly), Raine (incidental)

This log is router-specific. Every cross-department or cross-tier
handoff produces an entry here in addition to the audit log. Format is
human-readable so Sam can scan a week of handoffs in a few minutes.

## Entry shape

Each entry is a fenced section. Append; do not edit historical entries.

```
### <ISO-8601 timestamp> -- <handoff-id>

-> routing: <target-dept>.<target-sub-agent>
-> reason: <one-sentence>
-> context: <payload>
-> return-to: <originating-dept>.<originating-sub-agent>

status: open | closed | escalated | blocked
opened: <ISO-8601>
closed: <ISO-8601 or empty>
return: <one-line summary of the response, or empty if open>
escalation_id: <if any>
notes: <free text, optional>
```

## Status definitions

- **open** -- handoff emitted, target acknowledged, no return yet.
- **closed** -- target returned a value within the canonical handoff
  format; payload accepted by router.
- **escalated** -- an escalation rule fired; entry has `escalation_id`
  pointing at the `_system.governance` follow-up.
- **blocked** -- refused at the router due to a pre-condition (malformed
  block, target not live, tier mismatch).

## First entries

This log starts empty. The first real entries land when:

1. The Validator dry-runs cross-dept handoffs during BA re-home (Phase 6
   acceptance).
2. The Sales Operations Build Engine run fires its first
   `business-analyst <-> sales-operations` handoff post-deploy (Phase 7).

Until then, this file's history is intentionally empty below this line.

---
