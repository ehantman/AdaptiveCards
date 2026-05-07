---
name: saleschain-pricing-lookup
description: Use this skill when looking up SKU pricing, configurations, deal history, and active promotions in SalesChain -- including manufacturer programs (Canon, Sharp, HP, Xerox).
version: 0.1.0
author: Matt Stabile
used-by:
  - sales-operations
  - business-analyst
sensitivity-tier: 2
---

# saleschain-pricing-lookup

## Trigger

Invoke when an agent needs current pricing, valid configurations,
historical deal context, or active promotion eligibility for an LDI SKU
or family.

## Inputs

- `sku_or_family` (string, required).
- `customer_id` (string, optional) -- contract pricing if available.
- `quantity` (number, optional, default 1).
- `as_of` (ISO-8601 date, optional, default now).

## Outputs

Structured JSON with `list_price`, `contract_price` (if applicable),
`active_promotions[]`, `valid_configurations[]`, `recent_deals[]`
(redacted to public deal metadata).

## Example invocation

```
agent: sales-operations.rfp-analyst
call: saleschain-pricing-lookup
args: {"sku_or_family": "Canon-IR-Advance", "customer_id": "ATL-HEALTH", "quantity": 30}
```

## Failure modes

- SalesChain rate-limited -> return `{"warning": "rate_limited", "retry_after": N}`.
- Quote requires manual config -> return `{"warning": "manual_config_needed"}` with
  a partial config payload.

## Implementation TODO

`TODO(Matt)`: port SalesChain API auth + pricing endpoint client. Confirm
sensitivity classification of contract pricing rows -- if any row is Tier 3
(e.g. enterprise account contracted floors), bump per-call tier and add
a Raine sign-off check.
