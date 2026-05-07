# Dashboard Shell Template — Description

> Placeholder for the LDI-branded master `.pptx` (or alternate format). Used by `business-analyst.kpi-analyst` and `sales-operations.pipeline-reporter` for weekly / monthly readouts.

## Purpose

Consistent visual frame for KPI readouts so dashboards across departments are recognizable as LDI artifacts.

## Expected slides in the master `.pptx`

| Slide | Purpose |
|---|---|
| `Cover` | Period, audience, prepared-by |
| `Headline` | 3–5 KPIs with delta vs. prior period |
| `Trend` | Quarter-over-quarter chart placeholder |
| `Cohort breakdown` | Per-account or per-branch breakdown |
| `Risks & escalations` | Stalled deals, SLA breaches, billing disputes |
| `Action items` | Owner + due-by table |

## Variable placeholders

- `{period}`, `{audience}`, `{prepared_by}`, `{prepared_at}`
- `{kpi_1_label}`, `{kpi_1_value}`, `{kpi_1_delta}` (… through `{kpi_5_*}`)
- `{trend_chart_path}` — agents render the chart and reference its path

## Sensitivity tier

`medium` for internal readouts; `high` when client-named or shared externally.
