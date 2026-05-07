# Business Analyst -- Department Memory

**Owner:** Matt Stabile
**Updated:** 2026-05-07 (Phase 6 re-home)

Department-specific working memory. The Tier 1 router carries enterprise
memory; this file carries BA-specific facts.

## Standing context

- Primary consumer of BA outputs is the executive team (Evan, Robert) and
  Sales Ops (when live).
- BA was the first AI workflow that produced useful output at LDI; Matt
  built the prototype. Treat existing recurring reports as load-bearing.
- Power BI is the dashboard surface of record. CEO Juice is the most
  common upstream metric source.

## Recurring outputs (keep stable across the migration)

| Output                                  | Cadence  | Audience              | Source skills                                    |
| --------------------------------------- | -------- | --------------------- | ------------------------------------------------ |
| Monthly billing recon                   | Monthly  | Finance, Evan         | `eautomate-billing-recon` -> `xlsx` -> `docx`     |
| Service scorecard refresh               | Weekly   | Service ops, Evan     | `ceo-juice-power-bi`                             |
| Pipeline-vs-target snapshot             | Weekly   | Robert, Sales Ops lead| MS365 (HubSpot export) -> `xlsx`                  |
| Inventory aging review                  | Monthly  | Operations            | `eautomate-inventory-query` (aged-flag mode) -> `xlsx` |

These four are the regression set for the migration acceptance check.

## Idiosyncrasies the agents should know

- `TODO(Matt)`: list the three or four "always remember" rules from your
  prototype (e.g. "for Atlantic Health, never join with X dataset",
  "round to whole units in service scorecards").
- `TODO(Matt)`: name the dashboards that are public-internal vs.
  exec-only.

## Open items

- `TODO(Matt)`: identify any BA prototype skills that should be promoted
  to `.claude/skills/` (Phase 6.4 promotion) versus kept dept-local.
- `TODO(Matt)`: document the 30-day post-launch review prompts you want
  asked.
