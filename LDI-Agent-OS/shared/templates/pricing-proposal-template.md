# Template: Pricing Proposal

**Owner:** Sales Operations
**Bound to skills:** `xlsx` (data tab), `docx` (cover + commentary)
**Sensitivity:** Tier 2; Tier 3 if customer is in `enterprise-accounts.md`

## Workbook tabs (.xlsx)

1. **Cover** -- customer, prepared-by, valid-through date, version.
2. **Line Items** -- columns: SKU, Description, Qty, List, Discount, Net,
   Extended. Pull SKU + List + Net from `saleschain-pricing-lookup`.
3. **Inventory Availability** -- columns: SKU, On-hand, On-order, In-transit,
   ETA. Pull from `eautomate-inventory-query`.
4. **Service Plan** -- contract type, term, monthly, included volume,
   overage rate.
5. **Totals** -- one-time hardware, one-time install, monthly service,
   annualized total.
6. **Assumptions** -- delivery, installation, training, parking / freight.

## Cover doc (.docx)

- One-page narrative -- restate customer's problem, summarize solution,
  call out anything customer-specific (lead times, manufacturer programs).
- Pricing summary table mirroring the .xlsx Totals tab.

## Pricing freshness rule

A pricing proposal older than 14 days must be re-run before send. The
SalesChain skill returns a timestamp on every quote -- record it in the
Cover tab.

## Real .xlsx + .docx

`TODO(Sam + Sales Ops)`: produce real workbook + cover doc masters
post-build, keyed off this structure.
