# LDI Connect -- Product Catalog (seed)

**Owner:** Sales Operations
**Status:** Stub
**Last seeded:** 2026-05-07

`TODO(Sales Ops)`: populate this file from the canonical SalesChain catalog
during the first Build Engine run for the Sales Operations department.

## Expected structure (when populated)

For each product line:

```
## <Manufacturer> -- <Family>
- SKUs: <list or range>
- Use cases: <one-liners>
- Standard configurations: <bullets>
- Lead times: <typical>
- Common service contracts: <bullets>
- Related shared skills: <skill names>
```

## Stub minimum

Until populated, agents needing catalog detail must call the
`saleschain-pricing-lookup` skill directly rather than reading from this
file. Document references here are advisory only.

## Acceptance test for population

This file is considered populated when:
1. Every active manufacturer in `manufacturer-index.md` has at least one
   product family section here, and
2. Each section names a primary contact and at least one shared skill, and
3. Sam signs off on the diff.
