# Cowork Handoff -- BA Re-home Validation Checklist

**Owner of execution:** Matt Stabile
**Owner of sign-off:** Sam (operational), Raine (governance), Evan (final)
**Trigger:** Phase 6 of the build is complete; the Standard Department
Package now lives at `departments/business-analyst/`.
**Closes acceptance criterion #1.**

The migration is "complete" only after Matt runs the three representative
tasks below in Cowork after Attach Folder, and confirms that each output
matches the pre-migration prototype. Until that confirmation lands in
this file, the BA package is "scaffolded but unverified".

## Pre-flight (do this first)

1. Open Cowork. `Attach Folder` on `~/LDI-Agent-OS/`.
2. Confirm the root `CLAUDE.md` loads cleanly and the registry shows
   `business-analyst` as `live`.
3. Confirm Matt's BA prototype workspace is still available so output
   diffs are possible.
4. Confirm MS365, SalesChain, e-automate, Power BI connectors are bound
   in the Cowork tenant (Dan task; if any unbound, halt).

## The three representative tasks

Each task should be invoked in Cowork via the BA department entry point
(`business-analyst.intake-clarifier`). Capture the final artifact and
diff against the pre-migration prototype's output for the same inputs.

### Task 1 -- Monthly billing recon (regression baseline #1)

- Period: most recently closed month.
- Expected output: `.xlsx` recon plus a one-page `.docx` cover.
- Pass criteria: variance rows match prototype output line-for-line;
  cover narrative carries the same headline number.
- File: `departments/business-analyst/out/<run-id>/final/`.

### Task 2 -- Service scorecard refresh (regression baseline #2)

- Period: current week.
- Expected output: refreshed Power BI dashboard tiles.
- Pass criteria: every tile's number matches prototype's dashboard for
  the same source pull window; last-refresh timestamp on the dashboard
  is current.

### Task 3 -- Inventory aging review (regression baseline #3)

- Period: current month.
- Expected output: `.xlsx` aging report.
- Pass criteria: SKU rows match prototype output; aging buckets identical.

## Sign-off

Capture below once each task passes. If any task fails, file a
correction in `build-engine/validation-reports/business-analyst/corrections.json`
and re-run after the correction lands.

| Task                          | Pass / Fail | Date        | Notes |
| ----------------------------- | ----------- | ----------- | ----- |
| 1 -- Monthly billing recon    | TODO(Matt)  | TODO        |       |
| 2 -- Service scorecard refresh| TODO(Matt)  | TODO        |       |
| 3 -- Inventory aging review   | TODO(Matt)  | TODO        |       |

| Approver | Sign-off                  |
| -------- | ------------------------- |
| Matt     | TODO -- migration parity  |
| Sam      | TODO -- operational fit   |
| Raine    | TODO -- governance fit    |
| Evan     | TODO -- final acceptance  |

## After all tasks pass

1. Update `orchestration/department-registry.json` -- replace the
   `deployed_at` TODO with the actual launch date Matt records here.
2. Append a `phase-6-acceptance` entry to `shared/audit-log/activity.jsonl`.
3. Mark acceptance criterion #1 as PASS in `docs/acceptance-report.md`.
