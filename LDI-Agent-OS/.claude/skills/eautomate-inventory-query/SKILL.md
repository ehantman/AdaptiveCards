---
name: eautomate-inventory-query
description: Use this skill when an agent needs current inventory levels, stock status, or item availability from e-automate. Returns structured JSON with item code, on-hand quantity, warehouse location, and last-updated timestamp.
version: 0.1.0
author: LDI Agent OS
used-by: [business-analyst.inventory-analyst, sales-operations.rfp-analyst, sales-operations.pricing-advisor, service-field-ops.dispatcher]
sensitivity-tier: medium
---

# e-automate Inventory Query

Pulls live inventory state from e-automate. Until a native MCP exists, the call is bridged through Zapier per `governance/approved-tools.md`.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `item_code` | string | yes (or `item_codes[]`) | Exact e-automate item code |
| `item_codes` | string[] | yes (or `item_code`) | Batch lookup, max 50 |
| `warehouse` | string | no | Defaults to all warehouses |
| `as_of` | ISO-8601 | no | Defaults to current |

## Outputs

```json
{
  "items": [
    {
      "item_code": "string",
      "description": "string",
      "on_hand": 0,
      "allocated": 0,
      "available": 0,
      "warehouse": "string",
      "updated_at": "ISO-8601"
    }
  ],
  "queried_at": "ISO-8601"
}
```

## Example invocation

> "What is on-hand for item codes TN-227 and DR-227 in NJ-Main?"

Returns the JSON above with two entries.

## Required connectors

- Zapier bridge (`hooks.zapier.com`) — until native e-automate MCP lands
- Egress allowlist entry: `hooks.zapier.com` (see `.claude/settings.json`)

## Audit log obligations

Every call appends one line to `shared/audit-log/activity.jsonl` with `data_touched` listing the queried item codes and warehouse, `sensitivity_tier: "medium"`.
