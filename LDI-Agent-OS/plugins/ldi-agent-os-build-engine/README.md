# LDI Agent OS -- Build Engine Plugin

**Version:** 2.0.0
**Audience:** deployment team only -- Evan, Sam, Matt
**Distribution:** LDI's private Cowork marketplace

## What this plugin contains

The Tier 0 Build Engine: the five meta-agents (Discovery, Architect,
Scaffolder, Validator, Deployer), the shared skills library, the
governance docs, the root router, the orchestration layer, the
build-engine workspace, the seeded departments, and the runbooks.

## Why this plugin is restricted

The Build Engine carries meta-capabilities -- creating new departments,
writing to the registry, promoting skills, sending onboarding email. The
split between this plugin and `ldi-agent-os-client` is a governance
control, not a packaging convenience. End users get the Client plugin;
only the deployment team gets this one.

## Prerequisites

- Anthropic Team or Enterprise tenant.
- Cowork private marketplace access (Dan owns).
- All connectors bound: MS365, Google Drive, SalesChain, e-automate, CEO
  Juice, Power BI, HubSpot, Zapier, Bitly, Gmail, Calendar.
- AUP snapshot at `governance/acceptable-use-policy.md` matches the
  canonical web copy at `myldi.com/ai-security-and-governance`.
- Network egress is denied by default. Any extra binding requires Raine.

## Install

Cowork side -- the Anthropic Team / Enterprise admin imports the plugin
through the marketplace UI. Steps in
`docs/cowork-handoff/plugin-rollout.md`.

After install, in a Cowork session:

1. `Attach Folder` on the install root.
2. Confirm the root `CLAUDE.md` loads -- the system identifies as
   "LDI Agent OS v2.0.0 -- Tier 1 Enterprise Master Router."
3. Confirm `business-analyst` shows `live` in the registry.
4. Run the BA validation checklist (`docs/cowork-handoff/ba-validation-checklist.md`).
5. Arm `/schedule` cadences (`docs/cowork-handoff/schedule-setup.md`).
6. Begin the first Build Engine run for Sales Operations
   (`docs/cowork-handoff/sales-ops-run-prep.md`).

## Sign-offs required before publish

- Robert -- as external sponsor (sales-facing aspects).
- Raine -- governance config.
- Evan -- final.

## Versioning

See `plugins/VERSIONING.md`. New department deployment bumps minor.
New shared skill bumps patch. Breaking router changes bump major.

## Out of scope for this plugin

- Live agent invocations (require runtime + connectors).
- `/schedule` cadence binding (Cowork runtime feature).
- Marketplace publish (Anthropic admin action by Dan).
- Network egress policy enforcement (operational, by Raine + Dan).
