---
name: xlsx
description: Use this skill when an agent needs to read, write, or transform Microsoft Excel (.xlsx) workbooks — pricing sheets, RFP response grids, KPI rollups, billing reconciliation outputs.
version: 0.1.0
author: LDI Agent OS
used-by: [business-analyst.proposal-builder, business-analyst.kpi-analyst, sales-operations.rfp-analyst, sales-operations.pricing-advisor, sales-operations.pipeline-reporter]
sensitivity-tier: low
---

# XLSX Workbook Skill

Read and write `.xlsx` files using `openpyxl` (or equivalent). Honor cell formats, formulas, named ranges, and multi-sheet structure.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `mode` | enum | yes | `read` \| `write` \| `update` |
| `path` | string | yes | Absolute path |
| `sheet` | string | conditional | Sheet name; required for read/update |
| `range` | string | no | A1 notation (e.g. `B2:F50`) |
| `data` | 2D array / object | conditional | Required for write/update |
| `template` | string | no | Path to LDI master template under `shared/templates/` |

## Outputs

- `read`: 2D array or object map of the selected range
- `write` / `update`: written file path + checksum

## Example invocation

> "Populate the LDI pricing-proposal template at `shared/templates/pricing-proposal-template.xlsx` with the pricing rows from this dataset, and save to `<output path>`."

## Required connectors

None — local file I/O.

## Audit log obligations

`sensitivity_tier`: inherits the sensitivity of the data being written. Default `low`; raise to `medium`/`high` when client data is involved.
