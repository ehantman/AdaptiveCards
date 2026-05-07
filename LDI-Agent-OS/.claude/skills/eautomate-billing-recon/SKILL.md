---
name: eautomate-billing-recon
description: Use this skill when reconciling billing records between e-automate and finance systems -- meter reads, invoiced quantities, contract overage flags, and missing-bill detection.
version: 0.1.0
author: Matt Stabile
used-by:
  - business-analyst
  - service-field-ops
sensitivity-tier: 2
---

# eautomate-billing-recon

## Trigger

Invoke when an agent needs to compare e-automate billing rows against
finance-side records, surface variances, or produce a recon report.

## Inputs

- `period` (string, required) -- e.g. `2026-04` for April 2026.
- `customer_filter` (string, optional) -- account name or ID prefix.
- `tolerance_dollars` (number, optional, default 1.00).

## Outputs

Structured JSON with arrays for `matched`, `variance`, `missing_in_finance`,
`missing_in_eautomate`, plus a top-level `summary`.

## Example invocation

```
agent: business-analyst.report-builder
call: eautomate-billing-recon
args: {"period": "2026-04"}
```

## Failure modes

- Period not yet closed -> return `{"warning": "period_open"}` and proceed.
- Tier mismatch -> refuse if caller's sensitivity tier < 2.

## Implementation TODO

`TODO(Matt)`: port the billing-recon SQL/API calls from BA prototype.
Confirm with finance which finance system is canonical. Output column
order must match the existing BA monthly recon report so downstream
templates don't break.
