---
name: docx
description: Use this skill when producing .docx outputs -- proposals, executive summaries, performance review documents, RFP responses with consistent LDI branding and section structure.
version: 0.1.0
author: LDI Agent OS
used-by:
  - business-analyst
  - sales-operations
  - service-field-ops
sensitivity-tier: 1
---

# docx

## Trigger

Invoke when the requested output is a .docx file. Typical: pricing
proposals, RFP responses, executive summaries, performance review docs.

## Inputs

- `path` (string, required) -- output path within the build root.
- `template` (string, optional) -- name of an LDI template from
  `shared/templates/` (e.g. `rfp-response-template`).
- `sections` (array, required) -- ordered list of `{heading, body}` blocks
  or `{type: "table", columns: [...], rows: [...]}`.
- `metadata` (object, optional) -- title, author, subject for doc props.

## Outputs

- File written to `path`.
- JSON return: `{"path": "...", "sections": N, "bytes": K}`.

## Example invocation

```
agent: sales-operations.rfp-analyst
call: docx
args: {
  "path": "departments/sales-operations/out/atlantic-health-rfp-response.docx",
  "template": "rfp-response-template",
  "sections": [{"heading": "Executive Summary", "body": "..."}]
}
```

## Failure modes

- Template not found -> refuse with available template list.
- Path outside build root -> refuse.

## Notes

For Tier 3 destinations (client deliverables), the caller must run the
Tier 3 redaction skill on `sections[].body` before invoking this skill.
