# Pricing Proposal Template — Description

> Placeholder for the LDI-branded master `.xlsx`. Drop the real `pricing-proposal-template.xlsx` next to this file.

## Purpose

Canonical pricing layout produced by `sales-operations.pricing-advisor` and embedded as the pricing summary in RFP responses.

## Expected sheets in the master `.xlsx`

| Sheet | Purpose |
|---|---|
| `Cover` | Customer name, validity window, LDI prepared-by signature block |
| `Line Items` | One row per SKU: description, qty, list, contract, promo, ext. price |
| `Service Plan` | MPS / managed IT pricing with billing cadence |
| `Terms` | Payment terms, freight, validity, price-hold conditions |
| `Calc` | Hidden calculation sheet — driven by named ranges, no manual edits |

## Named ranges the `xlsx` skill must respect

- `customer_name`
- `validity_start`, `validity_end`
- `line_items_table` (dynamic; agents append rows here)
- `service_plan_table`
- `subtotal`, `tax`, `total`

## Sensitivity tier

`medium` until customer-named; `high` when populated and shared externally.
