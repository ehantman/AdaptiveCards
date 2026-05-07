---
name: pdf
description: Use this skill when an agent needs to read or generate PDFs — extracting text and tables from inbound RFPs and customer statements, or producing final-form proposals and reports.
version: 0.1.0
author: LDI Agent OS
used-by: [business-analyst.proposal-builder, business-analyst.report-writer, sales-operations.rfp-analyst, sales-operations.rep-enablement]
sensitivity-tier: low
---

# PDF Skill

Read PDFs (text + table extraction) and write PDFs (typically by exporting from a `.docx` or `.xlsx` produced via the docx/xlsx skills).

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `mode` | enum | yes | `read` \| `write` \| `extract-tables` |
| `path` | string | yes | Absolute path |
| `pages` | range | no | E.g. `1-5,12` |
| `source` | string | conditional | For `write`: path to source `.docx` or `.xlsx` to convert |

## Outputs

- `read`: page-aligned text blocks
- `extract-tables`: array of tables with row/column structure
- `write`: written PDF path + checksum

## Example invocation

> "Extract every table from this 47-page RFP at `<path>` so the RFP Analyst can map requirements to our response sections."

## Required connectors

None — local file I/O.

## Audit log obligations

`sensitivity_tier`: inherits content. Inbound RFPs and customer statements are typically `medium`.
