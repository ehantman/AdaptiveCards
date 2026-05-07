# LDI Agent OS

**Version:** 2.0.0
**Status:** Scaffolded — pending Cowork attach + live deployments
**Build root:** `~/LDI-Agent-OS/`

LDI Agent OS is the company-wide AI operations layer for LDI Connect. It is a
tiered system: a Build Engine (Tier 0) that scaffolds new department agents,
an Enterprise Master Router (Tier 1) that dispatches across departments,
department systems (Tier 2) such as the Business Analyst and Sales Operations,
and Tier 3 shared infrastructure (skills, knowledge base, templates, audit
log) that every department inherits. The whole tree is packaged into two
Cowork plugins for distribution through LDI's private marketplace.

For the operating runbook see `docs/runbook.md`. For the day-one acceptance
report see `docs/acceptance-report.md`. For Cowork-side handoffs (folder
attach, schedule setup, plugin rollout) see `docs/cowork-handoff/`.

## Governance ownership matrix

| Role                              | Person        | Authority                                                                          |
| --------------------------------- | ------------- | ---------------------------------------------------------------------------------- |
| Executive Sponsor — Internal AI   | Evan Hantman  | Final approval on internal deployments; AI policy authority; budget                |
| Executive Sponsor — External AI   | Robert Handel | Final approval on sales-facing and client-touching deployments                     |
| AI Execution Owner                | Sam Oakes     | Runs Build Engine day-to-day; owns onboarding, adoption metrics, skills library    |
| Security / Compliance             | Raine         | Reviews cross-dept data flows; SOC 2 trajectory; sensitivity tiering               |
| Infrastructure Executor           | Dan Tier      | Provisions environments, folders, access controls                                  |
| Prototype Architect               | Matt Stabile  | Maintains BA prototype; contributes skills to shared library                       |

## Top-level layout

```
LDI-Agent-OS/
  CLAUDE.md            # Tier 1 enterprise master router prompt
  memory.md            # enterprise working memory
  .claude/             # skills + Build Engine sub-agents + settings
  build-engine/        # discovery, architecture, scaffolds, validation, deployments
  orchestration/       # registry, router doc, cross-dept handoff log
  departments/         # Tier 2: business-analyst, sales-operations, service-field-ops
  shared/              # Tier 3: templates, knowledge-base, audit-log
  governance/          # AUP, NIST mapping, approved tools, SOC 2 pointers
  plugins/             # ldi-agent-os-build-engine, ldi-agent-os-client
  docs/                # runbook, acceptance report, cowork-handoff/
```

## First-session checklist (for Cowork operators)

1. Open Cowork. `Attach Folder` on `~/LDI-Agent-OS/` (read/write).
2. Read `CLAUDE.md` to load the router prompt and registry.
3. Confirm `governance/acceptable-use-policy.md` is current.
4. Run the BA validation checklist (`docs/cowork-handoff/ba-validation-checklist.md`).
5. Begin the Sales Ops Build Engine run per `docs/cowork-handoff/sales-ops-run-prep.md`.
6. Operationalize the five recurring cadences via `/schedule`
   (`docs/cowork-handoff/schedule-setup.md`).
