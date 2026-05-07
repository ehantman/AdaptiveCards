# Manufacturer Relationship Index

> Stub. Tracks LDI's authorized-dealer status, rep contacts, MAP/MDF programs, and current promo windows by manufacturer. Owner: Sales Operations once deployed.

## Schema (per manufacturer entry)

```yaml
manufacturer: ""
authorization_level: ""        # e.g. authorized dealer, premier partner
primary_rep:
  name: ""
  email: ""
  phone: ""
ldi_account_manager: ""
mdf_program: ""                # marketing development funds
co-op_program: ""
current_promotions:
  - id: ""
    window:
      start: ""
      end: ""
    summary: ""
escalation_path: ""
last_reviewed: ""              # ISO date
```

## Entries

> _populate_ — one section per manufacturer.
