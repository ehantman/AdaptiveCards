# LDI Connect -- Manufacturer Index (seed)

**Owner:** Sales Operations (primary), Sam (operational)
**Last seeded:** 2026-05-07
**Sensitivity:** Tier 2

LDI is an independent dealer with relationships across the major office
tech OEMs. This file is a routing aid -- agents consult it when deciding
which manufacturer's promo, configuration tool, or rebate program applies.

## Active relationships

| Manufacturer | Lines we sell                                  | LDI program tier (TODO confirm) | Q2 2026 promotions                           |
| ------------ | ---------------------------------------------- | ------------------------------- | -------------------------------------------- |
| Canon        | imageRUNNER, imagePROGRAF                      | TODO                            | TODO -- pull from SalesChain on first run    |
| Sharp        | MX-series MFPs, displays                       | TODO                            | TODO                                         |
| HP           | LaserJet, PageWide enterprise                  | TODO                            | TODO                                         |
| Xerox        | AltaLink, VersaLink, PrimeLink                 | TODO                            | TODO                                         |

## Routing rules for the Tier 1 router

- Pricing or configuration questions in a SalesChain-bound flow: route to
  `sales-operations.pricing-advisor` after a `saleschain-pricing-lookup`
  call.
- Service / field / parts questions: route to
  `service-field-ops.<sub-agent>` (TODO -- once that dept is scaffolded).
- Manufacturer rebate / SPIF questions: handled by Sales Ops Pricing
  Advisor with finance reconciliation handoff.

## Open items

- `TODO(Sales Ops)`: per-manufacturer contact roster (rep names, escalations).
- `TODO(Sales Ops)`: full Q2 2026 promotion table -- pull live from
  SalesChain during the first Build Engine run for Sales Operations.
- `TODO(Matt)`: extract any manufacturer-specific report logic from BA
  prototype that should become a shared skill.
