# LDI Agent OS -- Client Plugin

**Version:** 2.0.0
**Audience:** every LDI Connect employee in a deployed department
**Distribution:** LDI's private Cowork marketplace

## What this plugin contains

The user-facing slice of the Agent OS:

- The Tier 1 Enterprise Master Router (`CLAUDE.md`).
- The shared skills library (`.claude/skills/`).
- The shared knowledge base and templates.
- Every department with `status: "live"` in the registry (at install
  time: `business-analyst`).
- The audit log infrastructure (append-only).
- The Cowork cheatsheet and the public-facing AUP.

## What this plugin does NOT contain

- The Build Engine (`.claude/agents/{discovery,architect,scaffolder,validator,deployer}`).
- The build-engine workspace (`build-engine/`).
- Any department that is not `live` (e.g. `sales-operations` while it is
  still `scaffolded`).
- Internal-only docs: NIST mapping, SOC 2 pointers, the cross-dept
  handoff log, the build-engine index, the acceptance report.

The split is by design. End users do not need (and must not have) the
ability to create departments, write the registry, or promote skills.

## Prerequisites

- Build Engine plugin must be installed first (or the registry will be
  empty).
- At least one department `live` in the registry (BA at install time).
- Connectors bound: MS365, SalesChain, e-automate, CEO Juice, Power BI,
  Gmail, Calendar.

## Install

After install, in a Cowork session:

1. `Attach Folder` on `~/LDI-Agent-OS/`.
2. Confirm the root `CLAUDE.md` loads.
3. Read your department's onboarding guide
   (`departments/<dept>/onboarding-guide.md`).
4. Begin asking your department for work using the patterns in the
   onboarding guide.

A non-technical user should be able to complete the install in **<= 5
minutes** end-to-end (acceptance criterion #5).

## What end users can do

- Ask any `live` department for work via the canonical ask patterns.
- Read the AUP and the cheatsheet.
- Read shared templates (read-only).
- Trigger department workflows; see results in their MS365 OneDrive.

## What end users cannot do

- Edit governance docs.
- Edit the registry.
- Invoke Build Engine agents.
- Create new shared skills.
- Promote dept-local skills.
