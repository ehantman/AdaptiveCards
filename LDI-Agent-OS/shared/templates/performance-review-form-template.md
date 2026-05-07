# Performance Review Form Template — Description

> Placeholder for the LDI-branded master `.docx`. Used by `business-analyst.report-writer` (and HR-adjacent flows once that department exists) for structured performance reviews.

## Purpose

Standard form that captures objective KPIs alongside narrative review fields, so reviews across managers are comparable.

## Expected sections of the master `.docx`

1. **Header** — reviewee, manager, period, review type (annual / quarterly / probationary)
2. **KPI table** — populated from CEO Juice / Power BI via the `ceo-juice-power-bi` skill
3. **Goal review** — prior period goals + outcomes
4. **Narrative** — manager assessment (free text)
5. **Self-assessment** — reviewee free text
6. **Forward goals** — next-period objectives
7. **Sign-off** — manager + reviewee + HR

## Required fields

| Field | Description |
|---|---|
| `reviewee_name` | |
| `manager_name` | |
| `period_start`, `period_end` | ISO dates |
| `review_type` | enum |
| `kpi_table` | Generated from Power BI |
| `prior_goals_table` | Carried from prior review |

## Sensitivity tier

`high` — personnel data. Audit-log entries from this template should reflect that.
