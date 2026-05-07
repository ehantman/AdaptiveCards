# LDI Agent OS -- Cross-Department Escalation Rules

**Owner:** Raine (compliance), Sam (operational)
**Last reviewed:** 2026-05-07

These rules are the contract every department's `routing.json` honors.
The Tier 1 router enforces them at handoff time.

## Escalation triggers

A handoff escalates (i.e. requires explicit human or higher-tier review)
when ANY of the following apply:

1. **Tier elevation:** the source agent operates at sensitivity tier N,
   and the request would materially expose data at tier > N. Default
   action: refuse the handoff and emit an escalation entry.
2. **Tier 3 cross-flow:** any handoff whose payload references an
   enterprise account (Atlantic Health, NYU Langone, Northwell) or
   service-record PHI-adjacent data. Requires Raine sign-off per
   engagement; logged regardless.
3. **Cross-customer aggregation:** producing a single artifact that
   joins data from multiple customers. Requires named approver.
4. **External egress:** any payload whose downstream tool would publish
   externally (Bitly link to a public asset is fine; HubSpot field that
   syncs to a non-LDI tenant is not).
5. **Validator failure:** if the Validator agent has failed for the
   current department in the last 24h, all cross-dept handoffs from that
   department halt until re-validated.
6. **Registry status != live:** target department status must be `live`
   in `orchestration/department-registry.json`. `scaffolded` and
   `deprecated` are not routable.

## Escalation path

| Trigger        | Default approver           | Backup           | SLA                |
| -------------- | -------------------------- | ---------------- | ------------------ |
| Tier elevation | Raine                      | Evan             | 1 business day     |
| Tier 3 flow    | Raine + Robert             | Evan             | Per engagement     |
| Cross-customer | Robert                     | Evan             | 1 business day     |
| External egress| Raine                      | Evan             | Same day           |
| Validator fail | Sam (re-run); Raine if 2nd | Evan             | Same day           |
| Registry block | Sam (deploy)               | Dan (infra)      | Same day           |

## Audit emission for escalations

Every escalation produces an audit entry with `action: "block"` or
`action: "escalate"`, `status: "blocked"` until resolved, and the
approver name once cleared.

## Routing format

Escalations use the canonical handoff block (see `CLAUDE.md`) with
`reason:` set to the trigger name above.
