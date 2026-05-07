---
name: eautomate-billing-recon
description: Use this skill when an agent needs to reconcile e-automate billing records against another source of truth (SalesChain orders, ConnectWise tickets, customer-supplied statements). Returns a diff report of matched, unmatched, and disputed line items.
version: 0.1.0
author: LDI Agent OS
used-by: [business-analyst.billing-analyst, sales-operations.deal-tracker]
sensitivity-tier: high
---

# e-automate Billing Reconciliation

Compares e-automate invoice line items against an external dataset and produces a structured reconciliation report. **High sensitivity tier — touches client financial data.**

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `account_id` | string | yes | e-automate customer ID |
| `period_start` | ISO date | yes | Inclusive |
| `period_end` | ISO date | yes | Inclusive |
| `comparison_source` | enum | yes | `saleschain` \| `connectwise` \| `customer-statement` |
| `comparison_payload` | object/file | conditional | Required when `comparison_source = customer-statement` |

## Outputs

```json
{
  "account_id": "string",
  "period": { "start": "ISO date", "end": "ISO date" },
  "matched": [{ "invoice_id": "string", "amount": 0.0 }],
  "unmatched_in_eautomate": [],
  "unmatched_in_source": [],
  "amount_disputes": [{ "invoice_id": "string", "eautomate_amount": 0.0, "source_amount": 0.0, "delta": 0.0 }],
  "summary": { "match_rate": 0.0, "dispute_total": 0.0 }
}
```

## Example invocation

> "Reconcile NYU Langone invoices for April against the customer-supplied statement at `<path>`."

## Required connectors

- Zapier bridge for e-automate read
- File access for customer statements (when applicable)
- Egress: `hooks.zapier.com`

## Audit log obligations

Append one line per run with `sensitivity_tier: "high"`, `data_touched: ["eautomate.account.<id>", "<comparison_source>"]`. Raine reviews high-tier entries weekly.
