# Template: RFP Response

**Owner:** Sales Operations
**Bound to skill:** `docx`
**Sensitivity:** Tier 2 by default; Tier 3 if the RFP names an enterprise
account.

## Required sections (in order)

1. **Cover page** -- LDI logo, RFP name, customer name, response date,
   prepared-by line.
2. **Executive Summary** -- 1-2 paragraphs. Use `executive-summary-template`
   as the inner shape.
3. **Understanding of the Customer** -- restated need, named stakeholders,
   constraints.
4. **Proposed Solution** -- products / configurations / service plan.
   Pricing table sourced via `saleschain-pricing-lookup`. Inventory
   availability via `eautomate-inventory-query`.
5. **Implementation Plan** -- timeline, milestones, training.
6. **Service Levels and SLAs** -- standard SLA table; deviations called
   out explicitly.
7. **Pricing Summary** -- fenced; inserted from a separate
   `pricing-proposal-template` artifact.
8. **About LDI** -- standing copy block from
   `shared/knowledge-base/ldi-org-chart.md` summary.
9. **Appendices** -- optional manufacturer briefs, references.

## Style

- LDI brand: tone "concise, expert, helpful". No hype words.
- Headings sentence case.
- Tables centered numerically; left-aligned text.

## Checklist before delivery

- [ ] Pricing pulled live from SalesChain (timestamp in footnote).
- [ ] Inventory checked on every line item.
- [ ] Tier 3 redaction applied if customer is in `enterprise-accounts.md`.
- [ ] Validator agent run (if produced via Build Engine flow).
- [ ] Robert sign-off if customer is in `enterprise-accounts.md`.

## Real .docx

`TODO(Sam + Sales Ops)`: produce a real `.docx` master file post-build,
keyed off this structure. Stored alongside this file.
