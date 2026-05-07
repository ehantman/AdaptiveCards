# LDI Agent OS — Enterprise Working Memory

This is the durable memory the Tier 1 router consults on every session start.
It is not a chat log; it is a small, opinionated summary of standing facts.
Edit deliberately. Keep it short.

## Identity

- **System:** LDI Agent OS v2.0
- **Owning company:** LDI Connect (independent office tech dealer, NY Metro)
- **Distribution:** two Cowork plugins on LDI's private marketplace
  (`ldi-agent-os-build-engine`, `ldi-agent-os-client`).

## Governance ownership matrix

| Role                              | Person        | Authority                                                                          |
| --------------------------------- | ------------- | ---------------------------------------------------------------------------------- |
| Executive Sponsor — Internal AI   | Evan Hantman  | Final approval on internal deployments; AI policy authority; budget                |
| Executive Sponsor — External AI   | Robert Handel | Final approval on sales-facing and client-touching deployments                     |
| AI Execution Owner                | Sam Oakes     | Runs Build Engine day-to-day; owns onboarding, adoption metrics, skills library    |
| Security / Compliance             | Raine         | Reviews cross-dept data flows; SOC 2 trajectory; sensitivity tiering               |
| Infrastructure Executor           | Dan Tier      | Provisions environments, folders, access controls                                  |
| Prototype Architect               | Matt Stabile  | Maintains BA prototype; contributes skills to shared library                       |

## Current quarter priorities

1. **Re-home BA system** into the Standard Department Package contract
   without regression on Matt's existing workflows.
2. **First Build Engine run:** Sales Operations, target under 2 weeks,
   <=5 hours of Evan's time.
3. **Audit log live** with Raine reviewing weekly; SOC 2 evidence trail
   in place.
4. **Plugin marketplace publish:** both plugins signed off and pushed by Dan.
5. **Operations cadences scheduled** — daily anomaly check, weekly adoption
   roll-up, weekly skill diff, monthly governance report, 30-day post-launch
   review per department.

## Standing rules

- Discovery scans are pattern + structure only. Never read message bodies.
- Every significant action logs to `shared/audit-log/activity.jsonl` using
  the standard schema.
- The Deployer is the sole writer to `orchestration/department-registry.json`.
- Cross-department handoffs use the canonical handoff block (see `CLAUDE.md`).
- Sensitivity tiers gate which tools an agent may use. See
  `governance/approved-tools.md`.

## Known unknowns / TODOs at the system level

- BA prompt content (TODO: Matt to port from prototype).
- Confidential enterprise account details (TODO: legal-cleared write-up).
- Live SalesChain / e-automate API logic (TODO: Matt; see Tier 3 skills).
- Product catalog content (TODO: Sales Ops).
- Org chart expansion past the governance matrix (TODO: HR).
