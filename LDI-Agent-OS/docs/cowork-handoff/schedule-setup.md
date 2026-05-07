# Cowork Handoff -- /schedule Setup for the Five Cadences

**Operator:** Sam Oakes
**Prerequisite:** `Attach Folder` on `~/LDI-Agent-OS/` is complete; the
Cowork session has access to MS365 + Power BI connectors.
**Closes:** the operations-cadence section of acceptance criterion #4
(audit-log review) and #5 (system supports recurring tasks).

`/schedule` is a Cowork runtime feature -- Claude Code itself cannot
arm these. Sam runs the commands below from a Cowork session.

## Five cadences to arm

The contracts live in `docs/operations-cadence.md`. The commands below
arm each one. **Run each command once, verify, and confirm the next
fire time before moving on.**

### 1. Daily audit-log aggregation (Raine)

```
/schedule daily 09:00 ET
prompt:
  Read shared/audit-log/activity.jsonl for the last 24 hours.
  Aggregate by agent, dept, action. Flag: any block > 3 occurrences,
  any error, any Tier 3 action without an approver name in the
  data_touched field. Write the result to shared/audit-log/daily/<today>.md.
  Email summary to Raine and Evan; Slack-ping Raine if any anomaly.
```

Verify: the first morning's run produces a non-empty file in `shared/audit-log/daily/`.

### 2. Weekly adoption roll-up (Sam)

```
/schedule weekly Friday 16:00 ET
prompt:
  For each department with status: live in orchestration/department-registry.json,
  compute the past 7 days of: invocation count, unique users, top 5 tasks,
  handoff vs self-serve ratio, blocked-action count, mean turnaround.
  Write to docs/adoption/<ISO-week>.md.
```

Verify: first Friday's file has one section per live dept.

### 3. Weekly skill diff (Sam)

```
/schedule weekly Friday 17:00 ET
prompt:
  Diff .claude/skills/ since last Friday. Group by: added, updated,
  newly inherited (used-by frontmatter expanded), unused for 30+ days.
  Write to docs/skills-diff/<ISO-week>.md.
```

Verify: first Friday's file lists the seed skills as "no diff".

### 4. Monthly governance report (Evan)

```
/schedule monthly first-Tuesday 09:00 ET
prompt:
  Compose a one-page governance report for the prior month. Pull from:
  shared/audit-log/daily/*.md, docs/adoption/*.md, docs/skills-diff/*.md,
  build-engine/validation-reports/*/report.md. Cover: deployments since
  last report, escalations, near-misses, plan for next month. Write to
  docs/governance-monthly/<YYYY-MM>.md. Stage for Evan's signature; on
  signature, email to Paul + Robert.
```

Verify: the first month's draft surfaces in `docs/governance-monthly/`
with the structure intact even if some sections read "no activity".

### 5. Per-department +30 review (Deployer-armed, but listed here)

The Deployer agent creates this calendar event automatically at deploy
time -- see `.claude/agents/deployer/CLAUDE.md`. Sam's responsibility is
to confirm the event landed on the dept lead's calendar within 24h of
the Deployer running.

For BA (already live, Phase 6), Sam manually arms the +30 prompt since
the Deployer didn't run. Use:

```
/schedule once <30 days from BA deployed_at> 14:00 ET
prompt:
  Reach out to Matt Stabile to capture the BA +30 post-launch review.
  Inputs: build-engine/validation-reports/business-analyst/report.md (when
  it exists), the last 30 days of audit-log entries scoped to dept=business-analyst,
  user feedback. Output: departments/business-analyst/post-launch-review-<YYYY-MM>.md.
```

## Smoke test before going live

After arming all five, do this small smoke test:

1. Append a synthetic audit line to `activity.jsonl` (`status: "ok"`,
   `action: "test"`).
2. Trigger the daily cadence manually via `/schedule run-now <id>`.
3. Confirm a daily summary lands and contains the synthetic line.
4. Roll back the synthetic line.

## What this doc does NOT do

- Doesn't bind the connectors -- that's Dan's pre-attach step.
- Doesn't publish the plugins -- see `docs/cowork-handoff/plugin-rollout.md`.
- Doesn't write to the registry -- only the Deployer.
