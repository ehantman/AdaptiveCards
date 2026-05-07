# RFP Response Template — Description

> This `.md` is a placeholder for the LDI-branded master `.docx`. Drop the real `rfp-response-template.docx` next to this file when ready.

## Purpose

Standard structure for outbound RFP responses produced by `sales-operations.rfp-analyst` (and any other agent invoking the `docx` skill in `fill-template` mode).

## Expected sections of the master `.docx`

1. **Cover page** — LDI branding, RFP title, customer name, response date, primary contact
2. **Executive summary** — 1 page, populated by the agent from RFP scope
3. **Company overview** — fixed boilerplate
4. **Solution narrative** — generated section, mapped to RFP requirement table
5. **Pricing summary** — pulled in from the `pricing-proposal-template`
6. **Implementation plan** — generated, references service-field-ops capabilities when present
7. **References** — fixed list
8. **Terms & conditions appendix** — fixed boilerplate; legal-flagged variations require Raine sign-off

## Required template fields (for `docx` `fill-template` mode)

| Field | Description |
|---|---|
| `customer_name` | Account legal name |
| `rfp_title` | As stated on the RFP |
| `response_date` | ISO date |
| `primary_contact` | LDI account owner |
| `executive_summary` | Generated |
| `requirement_table` | Generated |
| `pricing_summary_block` | Composed by the pricing-advisor |
| `implementation_plan` | Generated |

## Sensitivity tier

`medium` for drafts; client review copies are `high` once names are populated.
