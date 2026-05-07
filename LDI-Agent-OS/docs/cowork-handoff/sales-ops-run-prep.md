# Cowork Handoff -- Sales Operations Build Engine Run Prep

**Owner of execution:** Sam Oakes
**Sponsor:** Robert Handel (external) + Evan Hantman (final approval)
**Compliance attendee:** Raine
**Department lead:** TODO(Sam) -- name once confirmed

**Acceptance criterion #2:** Build Engine deploys Sales Ops in **under 2
weeks**, **<= 5 hours of Evan's time**.

This is the runbook for the first live Build Engine run inside Cowork.
Every artifact the run will produce already has a destination folder
(`build-engine/discovery-scans/sales-operations/`,
`build-engine/architecture-specs/sales-operations.yaml.template`,
`build-engine/scaffolds/sales-operations/`,
`build-engine/validation-reports/sales-operations/`,
`build-engine/deployments/sales-operations/`).

## Pre-flight (do this before step 1)

- Cowork session attached to `~/LDI-Agent-OS/`.
- Connectors bound: HubSpot, SalesChain, e-automate, Power BI, MS365.
- BA dept showing `live` in registry (proves the Standard Department
  Package contract).
- Sam, the Sales Ops lead, and Raine all calendared for steps 1, 3, 5.
- Evan calendared for one 30-min review at step 5 only.

## Run sequence

| #  | Action                                                                         | Owner                  | Output                                                  | Target time |
| -- | ------------------------------------------------------------------------------ | ---------------------- | ------------------------------------------------------- | ----------- |
| 1  | 90-min prep with Sales Ops lead; Raine attends for data-flow review            | Sam + lead + Raine     | Scope confirmation + intake notes for Discovery         | day 1       |
| 2  | Invoke Discovery agent (`-> routing: build-engine.discovery`)                  | Sam                    | Signal scan + intake doc set in `build-engine/discovery-scans/sales-operations/` | day 1-2 |
| 3  | Review scan with the Sales Ops lead                                            | Sam + lead             | Approved discovery package (frontmatter sign-offs)      | day 3       |
| 4  | Invoke Architect (`-> routing: build-engine.architect`)                        | Sam                    | `build-engine/architecture-specs/sales-operations.yaml` (filled from `.template`) | day 4-5 |
| 5  | Architecture review: Sam + lead + Raine + Evan (Evan: 30 min only)             | All                    | Spec frontmatter sign-offs flip to `true`               | day 6       |
| 6  | Invoke Scaffolder (`-> routing: build-engine.scaffolder`)                      | Sam                    | ~24 files in `departments/sales-operations/` in <2 min  | day 6       |
| 7  | Invoke Validator (`-> routing: build-engine.validator`)                        | Sam                    | `validation-reports/sales-operations/report.md` + signoffs.yaml + corrections.json (if any) | day 7-8 |
| 8  | Invoke Deployer (`-> routing: build-engine.deployer`)                          | Sam                    | Sales Ops `live` in registry + skills promoted + onboarding sent + 30-day review on calendar | day 8-10 |

Total elapsed time target: **<= 10 business days** (under 2 weeks).
Evan time: **30 min step 5 + maybe 30 min review at end = <= 1 hour** of
the 5h budget. The rest of Evan's hours stay in reserve for any
escalation that fires during the run.

## Expected artifacts after step 8

```
build-engine/discovery-scans/sales-operations/
  signal-scan.json
  intake.md
  data-sources.md
  frontmatter.yaml
  README.md

build-engine/architecture-specs/sales-operations.yaml   # signed off

build-engine/scaffolds/sales-operations/
  MANIFEST.md   # Scaffolder

departments/sales-operations/
  CLAUDE.md
  memory.md
  agents/{rfp-analyst,pricing-advisor,deal-tracker,rep-enablement,pipeline-reporter}/CLAUDE.md
  skills/...
  templates/...
  routing.json
  governance.config
  onboarding-guide.md

build-engine/validation-reports/sales-operations/
  report.md
  corrections.json
  signoffs.yaml

build-engine/deployments/sales-operations/
  deployment-record.md
  onboarding-delivered.md
```

Plus one new entry in `orchestration/department-registry.json` and
appended lines in `shared/audit-log/activity.jsonl` for every step.

## Acceptance test for criterion #3 (cross-dept handoff)

Once Sales Ops is `live`, run a single end-to-end test:

1. Ask Sales Ops `pipeline-reporter` to produce a report that requires
   longitudinal analytical context (forces the cross-dept handoff).
2. Confirm the canonical handoff block lands at
   `business-analyst.report-builder`, the BA returns, and Sales Ops
   integrates the BA payload.
3. Confirm `orchestration/cross-dept-handoff-log.md` shows the round-trip
   as `closed` and the audit log carries matching `route` lines.

Closes acceptance criterion #3.

## If something goes wrong

| Failure                              | Fallback                                                 |
| ------------------------------------ | -------------------------------------------------------- |
| Discovery package incomplete         | Re-run step 1; Sam owns                                  |
| Architecture sign-off missing        | Halt at step 5; do not proceed without Raine + Robert    |
| Validator fails functional / integration | Architect or Scaffolder re-runs per `corrections.json`|
| Validator fails governance           | Halt; Raine review; do not bypass                        |
| Deployer registry race               | Sam manually serializes; one Cowork session at a time    |
| Time over 2 weeks                    | Pause; Evan + Sam review; do not skip Validator          |
