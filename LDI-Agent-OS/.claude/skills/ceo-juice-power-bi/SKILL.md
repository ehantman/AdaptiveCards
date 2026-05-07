---
name: ceo-juice-power-bi
description: Use this skill when pulling CEO Juice report data and embedding it into Power BI dashboards -- benchmarks, performance metrics, scorecard data shaped for LDI dashboard shells.
version: 0.1.0
author: Matt Stabile
used-by:
  - business-analyst
  - sales-operations
sensitivity-tier: 2
---

# ceo-juice-power-bi

## Trigger

Invoke when an agent needs to refresh a CEO Juice scorecard, push a CEO
Juice metric set into a Power BI dataset, or produce a dashboard tile from
CEO Juice data.

## Inputs

- `report_id` (string, required) -- CEO Juice report identifier.
- `target_dataset` (string, required) -- Power BI dataset name.
- `period` (string, optional) -- e.g. `Q1-2026`.
- `dashboard_shell` (string, optional) -- name of an LDI dashboard shell
  template from `shared/templates/`.

## Outputs

Structured JSON with `dataset_refresh_id`, `rows_pushed`, `dashboard_url`
(if `dashboard_shell` was provided).

## Example invocation

```
agent: business-analyst.report-builder
call: ceo-juice-power-bi
args: {"report_id": "service-scorecard", "target_dataset": "LDI-Service-KPIs", "period": "2026-Q1"}
```

## Failure modes

- CEO Juice schema drift -> return `{"warning": "schema_changed"}` with a
  diff payload; do not auto-map.
- Power BI auth failure -> log `status: "blocked"`, return error.

## Implementation TODO

`TODO(Matt)`: port the CEO-Juice -> Power BI ETL helper from BA prototype.
Decide whether dataset writes go through Power BI REST or via a Zapier
hop. Document the choice in this file.
