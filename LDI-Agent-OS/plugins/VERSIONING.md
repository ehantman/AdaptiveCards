# LDI Agent OS Plugins -- Versioning Policy

**Owner:** Sam Oakes (operational), Evan (sign-off)
**Scope:** both `ldi-agent-os-build-engine` and `ldi-agent-os-client`
**Style:** Semantic versioning -- `MAJOR.MINOR.PATCH`

The two plugins are versioned in lockstep at MAJOR. They may diverge at
MINOR / PATCH because skills can land in the Build Engine plugin one
publish before the Client picks them up.

## Bump rules

| Change                                                                                | Bump      |
| ------------------------------------------------------------------------------------- | --------- |
| New department deployment (registry status moves to `live`)                           | MINOR     |
| New shared skill (added to `.claude/skills/`)                                         | PATCH     |
| Skill `used-by:` expansion (inheritance)                                              | PATCH     |
| Knowledge-base content expansion (no schema change)                                   | PATCH     |
| Template added                                                                        | PATCH     |
| Governance doc edit that does not change clauses                                      | PATCH     |
| Governance doc clause change (AUP, tools allowlist)                                   | MINOR     |
| Router behavior change that affects handoff block format                              | MAJOR     |
| Registry schema change                                                                | MAJOR     |
| Build Engine agent prompt material change (new battery, new step)                     | MAJOR for build-engine plugin; MINOR for client |
| Removal of a deprecated dept                                                          | MINOR     |
| Removal of a skill any live dept currently uses                                       | MAJOR     |

## What constitutes "breaking router changes"

- Handoff block field rename or addition.
- Sole-writer rule change.
- Sensitivity-tier semantics change.
- Audit log schema field rename / removal.

Any of these requires Raine + Evan + Robert sign-off in the changelog
entry, plus a one-month notice to all dept leads.

## Tagging

Tag both plugins on the same git commit when MAJOR bumps:
`plugin/build-engine/v<X.Y.Z>` and `plugin/client/v<X.Y.Z>`. Tag MINOR
and PATCH per plugin only.

## Compatibility

- A Client plugin at version `X.Y.*` is compatible with any Build Engine
  plugin at version `X.*`.
- Cross-MAJOR is not compatible. Refuse to load.

## Changelog discipline

Every release entry in each plugin's `CHANGELOG.md` lists, in order:
added components, changed components, removed components, governance
implications (if any), sign-offs.
