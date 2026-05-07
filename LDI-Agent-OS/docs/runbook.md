# LDI Agent OS -- Runbook

**Audience:** anyone operating the system day to day -- Sam (primary),
Matt (BA), Raine (compliance), Dan (infra), dept leads.

This runbook is the entry point. Per-task detail lives in
`docs/cowork-handoff/`.

## Day-zero setup (do once)

1. Dan: confirm Anthropic Team or Enterprise tenant has private
   marketplace access.
2. Dan: bind connectors per `governance/approved-tools.md` -- MS365,
   SalesChain, e-automate, CEO Juice, Power BI, HubSpot, Zapier, Bitly,
   Gmail, Calendar.
3. Dan: publish `ldi-agent-os-build-engine` plugin
   (see `docs/cowork-handoff/plugin-rollout.md`).
4. Sam: install Build Engine plugin in own Cowork session; Attach Folder.
5. Matt: run BA validation checklist
   (`docs/cowork-handoff/ba-validation-checklist.md`); close acceptance
   criterion #1.
6. Sam: arm five operations cadences
   (`docs/cowork-handoff/schedule-setup.md`); the daily anomaly check
   begins immediately.
7. Dan: publish `ldi-agent-os-client` plugin once BA parity is signed.
8. Sam: pilot Client install with Sales Ops cohort; capture install
   timings; close acceptance criterion #5.

## Day-to-day (recurring)

| When             | Who      | What                                                              |
| ---------------- | -------- | ----------------------------------------------------------------- |
| Every session    | Anyone   | `Attach Folder` on `~/LDI-Agent-OS/`; confirm router identifies   |
| Daily 09:00 ET   | Raine    | Audit-log anomaly check fires automatically; review summary       |
| Friday 16:00 ET  | Sam      | Adoption metrics roll-up                                          |
| Friday 17:00 ET  | Sam      | Skill diff                                                        |
| First Tuesday    | Evan     | Monthly governance report; sign and email to Paul + Robert        |
| Per dept +30 days| Dept lead| Post-launch review prompt fires; complete the review              |

## First Build Engine run -- Sales Operations

Step-by-step in `docs/cowork-handoff/sales-ops-run-prep.md`. Eight
steps; <= 10 business days; <= 1 hour of Evan time. The run produces
the Sales Ops department live in the registry plus all five sub-agents
populated by the Architect.

## Adding a new department

After Sales Ops, the path is identical for each new department:

1. Sam + dept lead + Raine: 90-min prep.
2. `-> routing: build-engine.discovery` -> discovery package.
3. Sam + dept lead: review and approve.
4. `-> routing: build-engine.architect` -> spec.
5. Sam + dept lead + Raine + Evan (30 min): sign-off.
6. `-> routing: build-engine.scaffolder` -> Standard Department Package.
7. `-> routing: build-engine.validator` -> four-battery report.
8. `-> routing: build-engine.deployer` -> live + onboarding + +30 review.

## Adding a new shared skill

1. Author the `SKILL.md` at `.claude/skills/<skill-name>/`.
2. PR to the build-engine plugin; bump PATCH per `plugins/VERSIONING.md`.
3. Raine reviews if the skill touches a new connector or a higher tier.
4. Once merged, Deployer's next deploy will publish across to inheriting
   departments via the `used-by:` frontmatter.

## Adding a new template

Same as a skill: author at `shared/templates/<name>.md`; PR with PATCH
bump.

## Handling a failure

| Failure                                   | First responder        | See                                       |
| ----------------------------------------- | ---------------------- | ----------------------------------------- |
| Audit log unwritable                      | Raine (SOC 2 stop)     | `governance/soc2-pointers.md`             |
| Validator fails for a department          | Sam                    | `.claude/agents/validator/CLAUDE.md`      |
| Tier 3 cross-flow detected                | Raine                  | `shared/knowledge-base/escalation-rules.md` |
| Connector auth failure                    | Dan                    | `governance/approved-tools.md`            |
| Plugin install >5 min for a non-technical user | Sam               | `docs/cowork-handoff/plugin-rollout.md`   |
| Registry concurrency violation            | Sam (serialize) + Dan  | `.claude/agents/deployer/CLAUDE.md`       |

## Where things live (cheat reference)

- Router prompt: `CLAUDE.md`
- Registry: `orchestration/department-registry.json`
- Cross-dept handoff history: `orchestration/cross-dept-handoff-log.md`
- Governance: `governance/`
- Skills: `.claude/skills/`
- Build Engine agents: `.claude/agents/`
- Departments: `departments/<dept>/`
- Audit log: `shared/audit-log/activity.jsonl`
- Cowork handoffs: `docs/cowork-handoff/`
- Acceptance status: `docs/acceptance-report.md`
- Cheatsheet: `docs/cowork-cheatsheet.md`
