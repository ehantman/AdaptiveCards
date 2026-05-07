---
name: pdf
description: Use this skill when producing or reading .pdf files -- final-form proposals, signed contracts (read-only), executive briefs, and OCR of scanned vendor docs.
version: 0.1.0
author: LDI Agent OS
used-by:
  - business-analyst
  - sales-operations
  - service-field-ops
sensitivity-tier: 1
---

# pdf

## Trigger

Invoke for any .pdf produce/read task. Common uses: convert a `.docx`
output to PDF for distribution, extract text from a vendor RFP PDF,
parse manufacturer spec sheets.

## Inputs

- `mode` (string, required) -- one of `produce`, `read`, `convert`.
- `path` (string, required).
- `source` (string, required if `mode: convert`) -- e.g. a .docx path.
- `extract` (object, optional, `mode: read`) -- `{tables: bool, text: bool, images: bool}`.

## Outputs

- For `produce` / `convert`: file written, return path + size.
- For `read`: structured `{text, tables[], images[]}` JSON.

## Example invocation

```
agent: sales-operations.rfp-analyst
call: pdf
args: {"mode": "read", "path": "in/atlantic-health-rfp-2026.pdf", "extract": {"tables": true, "text": true}}
```

## Failure modes

- Encrypted PDF -> return `{"error": "encrypted"}` with no extraction.
- Tier mismatch -> if input source is Tier 3, caller must declare it.

## Notes

For client-facing PDFs, run final output through the docx skill first
to keep section structure and brand consistent, then convert.
