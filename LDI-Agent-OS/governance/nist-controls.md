# LDI Agent OS — NIST AI RMF Mapping

**Owner:** Raine (compliance), Evan (policy)
**Framework:** NIST AI Risk Management Framework (AI RMF 1.0) -- Govern, Map,
Measure, Manage
**SOC 2 trajectory:** This mapping is the backbone evidence for an SOC 2
Type 2 readiness program. Pointers in `governance/soc2-pointers.md`.

LDI runs three workstreams under one Agent OS: **Infrastructure** (Dan),
**AI Policy** (Evan / Raine), **Client-facing AI** (Robert / Sam). Each
NIST function is mapped to controls operationalized in this repo.

## GOVERN

Establish and maintain a culture of risk management.

| NIST sub-category (representative) | LDI control                                                | Evidence in repo                                  |
| ---------------------------------- | ---------------------------------------------------------- | ------------------------------------------------- |
| GOVERN-1: Policies and processes   | Acceptable Use Policy + canonical web copy                 | `governance/acceptable-use-policy.md`             |
| GOVERN-1.2: Roles and responsibilities | Governance ownership matrix                            | `README.md`, `memory.md`, `docs/governance-ownership.md` |
| GOVERN-2: Accountability structures | Single-writer registry, mandatory handoff blocks          | `orchestration/department-registry.json`, `CLAUDE.md` |
| GOVERN-3: Workforce diversity, equity, inclusion | Out of scope for this version; tracked separately | n/a                                              |
| GOVERN-4: Culture of test, evaluation, validation | Validator agent in Build Engine                  | `.claude/agents/validator/CLAUDE.md`              |
| GOVERN-5: Stakeholder engagement   | Monthly governance report cadence                          | `docs/operations-cadence.md`                      |
| GOVERN-6: Third-party risk         | Approved tools allowlist; egress denied by default         | `governance/approved-tools.md`, `.claude/settings.json` |

## MAP

Establish context to frame AI risk.

| NIST sub-category | LDI control                                              | Evidence in repo                              |
| ----------------- | -------------------------------------------------------- | --------------------------------------------- |
| MAP-1: Context    | Discovery agent produces signal scan + intake docs       | `.claude/agents/discovery/CLAUDE.md`, `build-engine/discovery-scans/` |
| MAP-2: Categorization | Sensitivity tiers (1/2/3) attached to every artifact | `governance/acceptable-use-policy.md` ss.3, `SKILL.md` frontmatter |
| MAP-3: AI capabilities, targeted usage | Architecture spec produced before any scaffold | `build-engine/architecture-specs/<dept>.yaml` |
| MAP-4: Risks and benefits | Architecture spec sections include intended use, prohibited use, residual risk | `architecture-specs/` template (see Phase 7) |
| MAP-5: Impacts on individuals, communities, organizations | Sensitivity tier + Raine approval for Tier 3 cross-flows | AUP ss.3 |

## MEASURE

Identify, analyze, assess.

| NIST sub-category | LDI control                                              | Evidence in repo                              |
| ----------------- | -------------------------------------------------------- | --------------------------------------------- |
| MEASURE-1: Identify metrics | Adoption metrics roll-up; skill library diff       | `docs/operations-cadence.md`                  |
| MEASURE-2: Test sets | Validator runs four-battery (functional, governance, integration, performance) | `.claude/agents/validator/CLAUDE.md` |
| MEASURE-3: Tracking | Audit log schema captures who/what/when/sensitivity     | `shared/audit-log/README.md`, `activity.jsonl` |
| MEASURE-4: Feedback | 30-day post-launch dept lead review                    | `docs/operations-cadence.md`                  |

## MANAGE

Allocate risk resources, respond, recover.

| NIST sub-category | LDI control                                              | Evidence in repo                              |
| ----------------- | -------------------------------------------------------- | --------------------------------------------- |
| MANAGE-1: Risk treatment | Sensitivity tier gates; deny-by-default network    | AUP ss.4, `.claude/settings.json`             |
| MANAGE-2: Resource allocation | Build Engine prioritizes departments with executive sponsor | `docs/cowork-handoff/sales-ops-run-prep.md` |
| MANAGE-3: Third-party risks | Approved tools allowlist + connector allowlist      | `governance/approved-tools.md`                |
| MANAGE-4: Incident response | Blocked-action audit entries escalate to Raine within 1 BD | AUP ss.6                                |

## SOC 2 trajectory pointer

The audit log + this NIST mapping + the AUP, taken together, form the
control narrative for an SOC 2 Type 2 readiness program. Detailed pointers
to control objectives (CC1-CC9) live in `governance/soc2-pointers.md`.
