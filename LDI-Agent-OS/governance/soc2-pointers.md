# LDI Agent OS -- SOC 2 Trajectory Pointers

**Owner:** Raine
**Status:** Pre-audit; readiness program

This document is the bridge between the LDI Agent OS engineering artifacts
and the SOC 2 control narrative. It is not a SOC 2 report. It is a map of
where each Trust Services Criterion (TSC) finds evidence in this repo and
in the Cowork runtime.

## Audit log as primary evidence

`shared/audit-log/activity.jsonl` is append-only and captures, per the
schema in `shared/audit-log/README.md`:

- timestamp (ISO-8601, UTC)
- agent (full path: `dept.sub-agent` or `build-engine.<agent>`)
- dept (slug)
- task (free text, short)
- action (verb: read | write | invoke | route | block | error)
- data_touched (resource refs; redacted if Tier 3)
- sensitivity_tier (1 | 2 | 3)
- user (LDI principal, if attributed)
- status (ok | partial | blocked | error)

Retention: **12 months minimum**, then archive to LDI's cold storage with
read-only access for Raine and external auditors.

## Trust Services Criteria mapping (representative)

| TSC                              | Evidence path                                     |
| -------------------------------- | ------------------------------------------------- |
| CC1 (Control Environment)        | `governance/acceptable-use-policy.md`, ownership matrix in `README.md` |
| CC2 (Communication and Information) | Operations cadence (`docs/operations-cadence.md`); monthly governance report |
| CC3 (Risk Assessment)            | `governance/nist-controls.md` MAP function        |
| CC4 (Monitoring Activities)      | Daily anomaly check by Raine; Validator agent     |
| CC5 (Control Activities)         | Tier-gated approved tools; Deployer-only registry write |
| CC6 (Logical and Physical Access) | `.claude/settings.json` allow/deny; Dan-managed access controls |
| CC7 (System Operations)          | Audit log; Build Engine validation reports       |
| CC8 (Change Management)          | Git commit history; plugin versioning policy (`plugins/VERSIONING.md`) |
| CC9 (Risk Mitigation)            | Egress denied by default; sensitivity tier gates |

## Raine's review cadence

| When                       | What                                                  |
| -------------------------- | ----------------------------------------------------- |
| Daily                      | `activity.jsonl` aggregate + anomaly check            |
| Weekly                     | Cross-dept handoff log review                         |
| Monthly                    | Control narrative refresh; sample 30 audit entries; spot-check Tier 3 actions |
| Per dept, +30 days post-launch | Department-level data flow review                |
| Quarterly                  | Approved tools allowlist refresh                      |
| Annually                   | Full SOC 2 readiness gap analysis                     |

## Spot-check completeness goal

Acceptance criterion 4: any randomly selected 5-minute window of agent
activity should produce audit entries that, with no other context,
reconstruct: who acted, what data class was touched, what action, what
result. The Validator and Deployer agents both verify this for their own
emissions.

## Gaps and dependencies

- Live SOC 2 Type 2 audit requires a 6-12 month observation window.
- External auditor selection: TODO(Evan + Raine).
- Sub-processor inventory: TODO(Raine), to live alongside this document.
- Customer-facing trust portal: out of scope until first Type 1.
