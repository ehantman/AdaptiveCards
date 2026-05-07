# LDI Agent OS — Acceptable Use Policy

**Version:** 2.0.0
**Owner:** Evan Hantman (policy authority), Raine (compliance review)
**Reference (canonical):** https://myldi.com/ai-security-and-governance
**Local snapshot date:** 2026-05-07

This local snapshot exists so the Tier 1 router and every Build Engine
sub-agent can pre-read the policy before touching department data. The
canonical document at `myldi.com/ai-security-and-governance` is the source
of truth; if this file diverges, update the snapshot on the same day Raine
or Evan revise the canonical version.

## 1. Scope

This policy governs all use of LDI Agent OS by LDI Connect employees,
contractors, and any agent (human or automated) operating within the
`~/LDI-Agent-OS/` workspace, including the Build Engine sub-agents,
department routers, sub-agents, and skills, plus any Cowork plugin
distributed from this build root.

## 2. Approved tools

Tools are allowlisted in `governance/approved-tools.md` and tiered by
sensitivity. Agents may invoke only tools allowed at or below their
operating sensitivity tier. Settings in `.claude/settings.json` (and any
department `governance.config`) enforce this at runtime.

Network egress is denied by default. Any connector that reaches outside
LDI's tenant must be explicitly added by Raine.

## 3. Sensitivity tiers

| Tier | Label                        | Examples                                                                        |
| ---- | ---------------------------- | ------------------------------------------------------------------------------- |
| 1    | Public / low-risk            | Templates, public catalog content, Bitly short links, generic .docx/.xlsx/.pdf  |
| 2    | Internal                     | MS365 mail/files within tenant, SalesChain pricing, e-automate inventory, Power BI dashboards |
| 3    | Client / regulated           | Enterprise account data (Atlantic Health, NYU Langone, Northwell), PHI-adjacent service records, executed contracts |

Sensitivity tier is recorded in:
- every `SKILL.md` frontmatter (`sensitivity-tier:`)
- every department `governance.config`
- every entry in `orchestration/department-registry.json`

The Tier 1 router refuses cross-department handoffs that would route Tier 3
data into a Tier 1 or Tier 2 destination without explicit Raine approval.

## 4. Prohibited actions

The following are prohibited for every agent in the system:

1. **Reading message content during discovery scans.** Discovery is pattern
   and structure only -- subjects, recipient counts, frequencies, attachment
   types. Bodies are off limits.
2. **Cross-tier data leakage.** A Tier 3 record may not appear in a Tier 1
   or 2 output without an approved transformation (redaction, aggregation).
3. **Unlogged actions.** Every significant action must append to
   `shared/audit-log/activity.jsonl` using the standard schema.
4. **Untrusted egress.** No agent may call out to a destination not on the
   approved-tools allowlist.
5. **Registry self-write.** Only the Deployer agent writes
   `orchestration/department-registry.json`.
6. **Unsanctioned model providers.** All LLM calls go through the LDI
   Cowork tenant. No personal API keys.
7. **Persisting client PII outside MS365 / approved systems.**
8. **Bypassing handoff blocks.** All cross-agent calls use the canonical
   handoff format documented in `CLAUDE.md`.

## 5. Audit and review

| Cadence            | Who        | What                                                              |
| ------------------ | ---------- | ----------------------------------------------------------------- |
| Daily              | Raine      | Aggregate `activity.jsonl` and check for anomalies                |
| Weekly             | Sam        | Adoption metrics roll-up per deployed department                  |
| Weekly             | Sam        | Skill library diff (added, reused, inherited)                     |
| Monthly            | Evan       | Governance report to Robert and Paul                              |
| Per dept, +30 days | Dept lead  | Department-level review prompt                                    |

The audit log is the single artifact supporting LDI's SOC 2 trajectory
across every department. Retention is **12 months minimum**. See
`governance/soc2-pointers.md`.

## 6. Violations

Any agent that detects its own attempted violation must:
1. Halt the action.
2. Append a `status: "blocked"` entry to the audit log with reason.
3. Return a structured error to the caller, naming the policy clause.

Repeated or material violations escalate to Raine within one business day,
with cc to Evan.

## 7. Change control

Edits to this snapshot require sign-off from Evan (policy) and Raine
(compliance), and a parallel update to the canonical web copy. The change
record is the git commit history of this file.
