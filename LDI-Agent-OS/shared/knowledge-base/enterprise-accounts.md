# LDI Connect -- Enterprise Accounts (seed)

**Owner:** Robert Handel (external sponsor), Sam (operational), Raine (data flow)
**Sensitivity:** Tier 3 throughout. Access to detail is per-engagement.
**Last seeded:** 2026-05-07

This file is a stub. Confidential details (executed-contract terms,
pricing floors, deal pipeline) are `TODO(legal-cleared)` -- they live in
controlled MS365 folders, not in this repo.

## In-scope enterprise accounts

| Account             | Vertical    | LDI primary contact  | Notes                                           |
| ------------------- | ----------- | -------------------- | ----------------------------------------------- |
| Atlantic Health     | Healthcare  | TODO                 | Multi-site MFP fleet + service                  |
| NYU Langone         | Healthcare  | TODO                 | PHI-adjacent service notes -- Tier 3            |
| Northwell           | Healthcare  | TODO                 | Multi-region; large RFPs                        |

## What agents may use without approval

- Account name (above) for routing decisions only.
- Existence of a relationship.
- High-level vertical classification.

## What requires per-task Raine approval

- Specific contract terms (pricing floors, SLAs, exclusivity).
- Site-level configuration data.
- Service-record content (especially anything that may include PHI context).
- Any output that names a clinical site, ward, or department.

## Required transformations for Tier 3 outputs

1. Redact any direct PHI references (patient names, MRNs, clinical units).
2. Aggregate to the account level when possible.
3. Use the `pdf` / `docx` skills with the Tier 3 redaction skill in front
   (TODO -- skill stub to add when first Tier 3 deliverable is scoped).

## Open items

- `TODO(Robert + Raine)`: legal-cleared one-page profile per account.
- `TODO(Sam)`: per-account contact roster and engagement cadence.
- `TODO(Matt)`: confirm which BA reports already touch Tier 3 data and
  whether existing redaction is sufficient.
