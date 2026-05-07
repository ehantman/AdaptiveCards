# Cowork Handoff -- Plugin Rollout & Sign-off Sequence

**Operator of publish:** Dan Tier (Anthropic Team / Enterprise admin role)
**Operator of pilot rollout:** Sam Oakes
**Closes acceptance criterion #5** (both plugins install in <5 min by a
non-technical user).

`docs/runbook.md` covers the day-to-day. This file is the one-time
publish-and-pilot sequence.

## Two plugins, separate rollouts

| Plugin                          | Audience                           | Goes first? |
| ------------------------------- | ---------------------------------- | ----------- |
| `ldi-agent-os-build-engine`     | Evan, Sam, Matt                    | Yes         |
| `ldi-agent-os-client`           | Every employee in a deployed dept  | After       |

The Build Engine plugin must publish first because the Client plugin
depends on at least one `live` department in the registry.

## Sign-off sequence (do in order)

1. **Robert** -- exec sponsor (external / sales-facing) -- signs
   `plugins/ldi-agent-os-build-engine/CHANGELOG.md` 2.0.0 entry, then
   `plugins/ldi-agent-os-client/CHANGELOG.md` 2.0.0 entry.
   Captures: "no client-facing data flows beyond what's documented".

2. **Raine** -- governance config -- signs both `plugin.json` files'
   `signing` blocks. Captures: "tools, tiers, audit log, redaction all
   match policy".

3. **Evan** -- final approval -- signs both. Captures: "internal
   alignment across the AI program; budget; scope".

4. **Dan** -- publishes -- pushes to private marketplace, in this order:
   1. Build Engine plugin.
   2. Client plugin.

5. **Sam** -- pilot rollout -- after Dan confirms publish:
   1. Send install instructions to **Sales Ops first** (pilot cohort).
   2. Wait 48h. Capture install timing per user (target <= 5 min) and
      first-use feedback.
   3. If pilot is clean, broaden to remaining departments per the
      adoption cadence.

## Pilot cohort install instructions (template)

Sam adapts and sends to the pilot:

> Subject: LDI Agent OS Client -- 5-minute install
>
> Hi <name>,
>
> The LDI Agent OS is live. To install:
>
> 1. Open Cowork (<URL>).
> 2. Marketplace -> Private -> "LDI Agent OS -- Client" -> Install.
> 3. After install, click `Attach Folder` on the prompt that pops up
>    (the system handles the path).
> 4. Open the new folder; you should see a brief intro from the system.
>
> That's the install. To do real work, see your department's onboarding
> guide at `departments/<your-dept>/onboarding-guide.md`. The whole flow
> should take five minutes. If it doesn't, reply to this email and tell
> me where it stuck.
>
> Sam

## What does NOT roll out yet

- Sales Operations live agent invocations -- gated behind the first
  Build Engine run (separate runbook).
- Service / Field Ops -- queued.
- Tier 3 client-touching flows -- per-engagement Raine sign-off.

## Rollback

If a critical issue is found post-publish:

1. Dan flips both plugins to `unlisted` in the marketplace.
2. Sam emails the pilot cohort with rollback notice.
3. The audit log captures the roll-forward; do not delete history.
4. Re-version per `plugins/VERSIONING.md` and re-run sign-off.

## Acceptance for criterion #5

A non-technical user installs and reaches "system says hello" in **<= 5
minutes**. Sam captures three pilot install timings; if median <= 5 min
and worst <= 8 min, criterion #5 closes PASS.
