---
name: xlsx
description: Use this skill when producing .xlsx outputs -- structured spreadsheets with named tables, simple formulas, and multi-sheet workbooks. Tier 1.
version: 0.1.0
author: LDI Agent OS
used-by:
  - business-analyst
  - sales-operations
  - service-field-ops
sensitivity-tier: 1
---

# xlsx

## Trigger

Invoke when the requested output is a .xlsx file -- pricing matrices,
recon reports, pipeline snapshots, performance review data tabs.

## Inputs

- `path` (string, required) -- output path within the build root.
- `sheets` (array, required) -- each sheet has `name`, `columns`, `rows`,
  optional `tables[]`, optional `formulas{}`.
- `style` (string, optional) -- LDI brand style or "plain". Default "plain".

## Outputs

- File written to `path`.
- JSON return: `{"path": "...", "sheets": N, "rows": M, "bytes": K}`.

## Example invocation

```
agent: business-analyst.report-builder
call: xlsx
args: {
  "path": "departments/business-analyst/out/2026-04-recon.xlsx",
  "sheets": [{"name": "Variance", "columns": ["Customer", "Variance$"], "rows": [...]}]
}
```

## Failure modes

- Path outside build root -> refuse.
- Existing file at path -> diff and ask before overwriting unless caller
  passes `overwrite: true`.

## Notes

This is a thin wrapper over a host `.xlsx` capability provided by the
runtime. The skill exists so agent prompts call a stable, named verb
rather than a runtime-specific path.
