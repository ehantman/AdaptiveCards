---
name: eautomate-inventory-query
description: Use this skill when querying real-time inventory levels from e-automate -- on-hand, on-order, in-transit, by SKU or warehouse, including substitute and EOL flags.
version: 0.1.0
author: Matt Stabile
used-by:
  - business-analyst
  - sales-operations
  - service-field-ops
sensitivity-tier: 2
---

# eautomate-inventory-query

## Trigger

Invoke when an agent needs current inventory state from e-automate. Typical
prompts: "Do we have 12 of <SKU> available this week?", "What's the lead
time on <model>?", "Is <SKU> EOL?".

## Inputs

- `sku` (string, required) -- e-automate SKU.
- `warehouse` (string, optional) -- defaults to all LDI warehouses.
- `include_substitutes` (bool, optional, default true).
- `as_of` (ISO-8601 date, optional, default now).

## Outputs

Structured JSON:

```json
{
  "sku": "...",
  "as_of": "2026-05-07T14:00:00-04:00",
  "warehouses": [
    {"name": "...", "on_hand": 0, "on_order": 0, "in_transit": 0}
  ],
  "substitutes": [{"sku": "...", "on_hand": 0}],
  "eol": false,
  "lead_time_days": 0
}
```

## Example invocation

```
agent: sales-operations.pricing-advisor
call: eautomate-inventory-query
args: {"sku": "CAN-IR-C5560i", "warehouse": "LIC"}
```

## Failure modes

- e-automate auth failure -> return `{"error": "auth", "retry_after": ...}`,
  log `status: "blocked"`, do not retry from skill code.
- SKU not found -> return `{"error": "not_found"}`.
- Tier mismatch -> caller's sensitivity tier must be >= 2; skill refuses
  otherwise.

## Implementation TODO

`TODO(Matt)`: port production-ready API logic from existing BA prototype
(auth flow, paged listing, retry/backoff, response normalization). Stub
implementation should return a clearly fake payload with `"_stub": true`
so callers don't mistake it for live data.
