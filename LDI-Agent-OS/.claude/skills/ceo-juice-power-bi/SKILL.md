---
name: ceo-juice-power-bi
description: Use this skill when an agent needs metrics from CEO Juice / Power BI dashboards (service KPIs, MPS performance, billing health, fleet utilization). Returns the requested measure values and the dashboard snapshot URL.
version: 0.1.0
author: LDI Agent OS
used-by: [business-analyst.kpi-analyst, sales-operations.pipeline-reporter, service-field-ops.dispatcher]
sensitivity-tier: medium
---

# CEO Juice / Power BI Query

Reads measures from LDI's CEO Juice Power BI workspace. Cross-tenant access flows through the MS365 connector with a service principal scoped read-only.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `report_id` | string | yes | Power BI report GUID |
| `measure` | string | yes (or `measures[]`) | Measure name as defined in the dataset |
| `measures` | string[] | yes (or `measure`) | Batch read |
| `filters` | object | no | Date range, customer, branch |

## Outputs

```json
{
  "report_id": "string",
  "snapshot_url": "https://app.powerbi.com/...",
  "results": [
    { "measure": "string", "value": 0, "unit": "string", "as_of": "ISO-8601" }
  ]
}
```

## Example invocation

> "Pull MTD service-call resolution rate and SLA-breach count for the New Jersey branch."

## Required connectors

- MS365 (Power BI scope)
- Egress: `*.microsoft.com`, `*.office.com`

## Audit log obligations

`sensitivity_tier: "medium"`. `data_touched` lists the report_id and measure names.
