# LDI Agent OS -- Operations Cadence

**Owner:** Sam Oakes (operational), Raine (compliance hand on the daily)
**Last revised:** 2026-05-07

Five recurring tasks make the Agent OS sustainable. Each is operationalized
as a `/schedule` cadence inside Cowork by Sam (see
`docs/cowork-handoff/schedule-setup.md`). This file is the contract --
inputs, outputs, escalation -- regardless of which runtime invokes it.

## 1. Daily -- audit-log aggregation and anomaly check

| Field          | Value                                                                     |
| -------------- | ------------------------------------------------------------------------- |
| Owner          | Raine                                                                     |
| Trigger        | Every business day at 09:00 ET                                            |
| Inputs         | Last 24h of `shared/audit-log/activity.jsonl`                             |
| Process        | Aggregate by agent, dept, action; flag spikes (`block` > 3 in window, any `error`, any Tier 3 action without an approver name); write a one-page summary |
| Output         | `shared/audit-log/daily/<date>.md` summary; Slack/email to Raine + Evan if any anomaly |
| Escalation     | Anomaly >= severity 2 -> Raine pages Evan same day; severity 3 -> halt new deployments |
| Acceptance     | A randomly chosen 5-min window can be reconstructed from the audit log alone (criterion #4) |

## 2. Weekly -- adoption metrics roll-up per deployed department

| Field          | Value                                                                     |
| -------------- | ------------------------------------------------------------------------- |
| Owner          | Sam                                                                       |
| Trigger        | Friday 16:00 ET                                                           |
| Inputs         | Audit log filtered by dept; `orchestration/cross-dept-handoff-log.md`     |
| Process        | Per dept: invocation count, unique users, top tasks, % handoffs vs. self-serve, % blocked, mean turnaround |
| Output         | `docs/adoption/<YYYY-WW>.md`; included in monthly governance report      |
| Escalation     | A live dept with zero invocations for 7 days -> Sam contacts dept lead   |
| Acceptance     | Adoption per dept is observable without asking the dept                   |

## 3. Weekly -- skill library diff (added, reused, inherited)

| Field          | Value                                                                     |
| -------------- | ------------------------------------------------------------------------- |
| Owner          | Sam                                                                       |
| Trigger        | Friday 17:00 ET (after adoption metrics)                                  |
| Inputs         | Git diff of `.claude/skills/` since last Friday; `used-by:` frontmatter changes |
| Process        | Identify: skills added, skills updated, skills newly used by another dept (inheritance), unused skills |
| Output         | `docs/skills-diff/<YYYY-WW>.md`                                           |
| Escalation     | Skill name collision -> route to Architect for rename; unused skill > 30 days -> deprecation review |
| Acceptance     | Reuse vs. duplication trend is measurable                                 |

## 4. Monthly -- governance report to Paul + Robert

| Field          | Value                                                                     |
| -------------- | ------------------------------------------------------------------------- |
| Owner          | Evan                                                                      |
| Trigger        | First Tuesday of the month                                                |
| Inputs         | Daily summaries of the prior month; weekly adoption rolls; skill-diff rolls; Validator report counts; any Raine-flagged items |
| Process        | One-page narrative + appendix tables; covers: deployments since last report, escalations, near-misses, plan for next month |
| Output         | `docs/governance-monthly/<YYYY-MM>.md`; emailed to Paul (audit) + Robert (external sponsor) + Evan signs |
| Escalation     | Any Tier 3 incident or near-miss surfaces in the narrative, not the appendix |
| Acceptance     | Executive sponsors have a single dated artifact per month that summarizes risk and progress |

## 5. Per-department, +30 days post-launch -- dept lead review prompt

| Field          | Value                                                                     |
| -------------- | ------------------------------------------------------------------------- |
| Owner          | Department lead (with Sam present)                                        |
| Trigger        | Calendar event scheduled by Deployer at deploy time                       |
| Inputs         | Validator report; 30 days of audit-log entries scoped to the dept; user feedback notes |
| Process        | Lead answers: what does the dept actually use; what should be promoted to a shared skill; what should be deprecated; what's the next quarter's ask |
| Output         | `departments/<dept>/post-launch-review-<YYYY-MM>.md`; promotion / deprecation entries flow back to Phase 4-style Architect runs as needed |
| Escalation     | If the dept reports unsanctioned workarounds -> Raine same day            |
| Acceptance     | Every live dept has a +30 review on file before the next dept's discovery starts |

## Cadence dependencies

- The daily anomaly check has to be running for the weekly rolls to be
  trustworthy.
- The weekly adoption + skill diff are both inputs to the monthly
  governance report.
- The +30 dept review depends on adoption metrics for that dept to be
  meaningful, so don't deprioritize the weekly job in favor of any
  one-off.

## See also

- `docs/cowork-handoff/schedule-setup.md` -- the exact /schedule command
  sequence Sam runs in Cowork to operationalize all five cadences.
- `governance/soc2-pointers.md` -- maps each cadence to TSC controls.
