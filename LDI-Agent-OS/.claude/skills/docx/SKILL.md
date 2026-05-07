---
name: docx
description: Use this skill when an agent needs to read, generate, or modify Microsoft Word (.docx) documents — RFP responses, proposals, performance reviews, governance reports.
version: 0.1.0
author: LDI Agent OS
used-by: [business-analyst.proposal-builder, business-analyst.report-writer, sales-operations.rfp-analyst, sales-operations.rep-enablement]
sensitivity-tier: low
---

# DOCX Document Skill

Read and write `.docx` files. Honors styles defined in LDI master templates.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `mode` | enum | yes | `read` \| `write` \| `fill-template` |
| `path` | string | yes | Absolute path |
| `template` | string | conditional | Required for `fill-template`; path under `shared/templates/` |
| `fields` | object | conditional | Key-value map for template substitution |
| `content` | markdown / structured | conditional | For `write` mode |

## Outputs

- `read`: markdown representation preserving headings, tables, lists
- `write` / `fill-template`: written file path + checksum

## Example invocation

> "Fill `shared/templates/rfp-response-template.docx` with these section answers and save as `<output path>`."

## Required connectors

None — local file I/O.

## Audit log obligations

`sensitivity_tier`: inherits document content. Most RFP and proposal output is `medium` (client-facing draft).
