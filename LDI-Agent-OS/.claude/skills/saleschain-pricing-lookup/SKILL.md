---
name: saleschain-pricing-lookup
description: Use this skill when an agent needs current SalesChain pricing for a product, manufacturer SKU, or customer-specific contract. Returns list price, contract price (if applicable), effective date, and any active promotions.
version: 0.1.0
author: LDI Agent OS
used-by: [sales-operations.rfp-analyst, sales-operations.pricing-advisor, business-analyst.proposal-builder]
sensitivity-tier: medium
---

# SalesChain Pricing Lookup

Resolves pricing for a SKU or list of SKUs against SalesChain. Bridged via Zapier until native MCP available.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `sku` | string | yes (or `skus[]`) | Manufacturer or SalesChain SKU |
| `skus` | string[] | yes (or `sku`) | Max 100 per call |
| `customer_id` | string | no | If supplied, returns contract price |
| `quantity` | number | no | For tier-priced items |

## Outputs

```json
{
  "results": [
    {
      "sku": "string",
      "description": "string",
      "list_price": 0.0,
      "contract_price": 0.0,
      "promo_price": 0.0,
      "currency": "USD",
      "effective_date": "ISO date",
      "promotion_id": "string|null"
    }
  ]
}
```

## Example invocation

> "What is AHS contract pricing on SKUs CF400X-CYAN and CF401X-MAGENTA at qty 50?"

## Required connectors

- Zapier bridge to SalesChain
- Egress: `hooks.zapier.com`

## Audit log obligations

`sensitivity_tier: "medium"`. `data_touched` lists SKUs and customer_id when present.
