# Template: Dashboard Shell (Power BI)

**Owner:** Business Analyst (primary), Sales Operations (consumer)
**Bound to skills:** `ceo-juice-power-bi`, `xlsx`
**Sensitivity:** Tier 2

## Standard tile layout

```
+----------+----------+----------+----------+
|   KPI    |   KPI    |   KPI    |   KPI    |
|  card    |  card    |  card    |  card    |
+----------+----------+----------+----------+
|         Trend (12-month)        | Filter |
|              line chart         |  panel |
+----------------------------------+--------+
|  Distribution     |  Top-N table          |
|     bar           |                       |
+-------------------+-----------------------+
|         Annotations / Last refresh        |
+-------------------------------------------+
```

## Required elements per dashboard

- Title + subtitle (purpose + audience).
- Refresh-on-open dataset binding.
- Last-refresh timestamp tile (always bottom-right).
- Source-of-truth list (which skills produced which tile).
- Owner email and review cadence (weekly / monthly).

## Dataset hygiene

- One dataset per dashboard; reuse only with explicit approval.
- All measures named with the convention `<Domain>.<Metric>` (e.g.
  `Service.MTTR_days`).

## Real .pbit

`TODO(Matt + Sam)`: ship a `.pbit` Power BI template alongside this file.
