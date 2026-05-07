# LDI Product Catalog — Snapshot

> Stub. Lightweight product/category overview for agents that need orienting context without a live SalesChain query. Refresh quarterly. Owner: Sales Operations once deployed.

## Categories

- **Print & Imaging Hardware** — MFPs, single-function printers, production print
- **Managed Print Services (MPS)** — fleet management, supplies fulfillment, service contracts
- **Document Workflow** — capture, OCR, ECM
- **IT Services** — managed IT (ConnectWise-anchored)
- **Supplies & Consumables** — toners, drums, parts

## Per-category schema

```yaml
category: ""
top_skus: []                    # 5–10 representative SKUs
primary_manufacturers: []
typical_margin_band: ""         # "low | medium | high"
service_implications: ""        # what service / supply attach pattern looks like
related_skills:                 # which Tier-3 skills agents typically pair with this category
  - saleschain-pricing-lookup
  - eautomate-inventory-query
notes: ""
```

## Entries

> _populate_ — one block per category.
