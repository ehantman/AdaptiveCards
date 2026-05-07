# Appendix A -- Governance Ownership Matrix

Verbatim from the build prompt; canonical reference for every other doc
in this repo. If this matrix changes, update `README.md`, `memory.md`,
and the root `CLAUDE.md` on the same day.

| Role                              | Person        | Authority                                                                          |
| --------------------------------- | ------------- | ---------------------------------------------------------------------------------- |
| Executive Sponsor -- Internal AI  | Evan Hantman  | Final approval on internal deployments; AI policy authority; budget                |
| Executive Sponsor -- External AI  | Robert Handel | Final approval on sales-facing and client-touching deployments                     |
| AI Execution Owner                | Sam Oakes     | Runs Build Engine day-to-day; owns onboarding, adoption metrics, skills library    |
| Security / Compliance             | Raine         | Reviews cross-dept data flows; SOC 2 trajectory; sensitivity tiering               |
| Infrastructure Executor           | Dan Tier      | Provisions environments, folders, access controls                                  |
| Prototype Architect               | Matt Stabile  | Maintains BA prototype; contributes skills to shared library                       |

## Cross-references

- `README.md` -- top-of-repo statement.
- `memory.md` -- enterprise working memory; load at every session start.
- `CLAUDE.md` -- root router prompt embeds the matrix.
- `governance/acceptable-use-policy.md` ss.5 -- escalation owners derive from this matrix.
- `governance/nist-controls.md` GOVERN-1.2 -- "Roles and responsibilities".
