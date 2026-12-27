# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-23-21] [idea] Handback prints the facts for landing now or with others

At handback (`stage NNN test`, and a patch round's `done`), print the facts that *Landing now, or
waiting* in `skills/status/factory.md` weighs: the other changes within a step of ready and their
steps, overlaps with them, the measured landing-gate time and the machine's load. Today the handback
prints only the run's cost, so the land-now, land-together or wait call is easy to skip. Seen
2026-12-23, when 539's patch round finished and was reported ready alone while 541 was minutes from
READY. Seed 2026-12-26-8 adds ready changes to a train already under way; this one comes earlier,
at handback, before any train begins.
Theme: landing
Raised 2026-12-23.

## [2026-12-26-25] [idea] patch-mend for a train round's unreadable arbiter verified.md

Left undone by 581-landing-yes-covers-patch-rounds, carried forward when it landed: A train round whose arbiter writes a `verified.md` the script can't read stops the train (`cause` `patch`) rather than mending it once, as a landing round's `mend` does. A `patch-mend` for the arbiter's own reply would keep the train going.
See .sdlc/work/581-landing-yes-covers-patch-rounds/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-37] [idea] A landing train patches independent faults at the same time

When two live changes each have a fault the train can prove without a bisect (596's R24), and their
patch rounds touch no path in common, open both rounds at once, each on its own stacked tree, then
amend in order and gate the tip once. The later round builds against the earlier change before its
patch, so a conflict at the restack, or a red tip that still holds either fault's evidence, falls
back to running the later round again on the new stack, one at a time as today: the worst case
costs one wasted round. In the 585/590/594 train this would have saved about 33 minutes.
After: 2026-12-26-7
Theme: landing
Raised 2026-12-26.

## [2026-12-27-11] [idea] Probe whether `claude --bg` can keep the stream-json output and what it costs

Left undone by 624-agent-sessions-weighed, carried forward when it landed: [idea] Run the paid probe in `evaluation.md`'s *Cost*: does `claude --bg` take `-p` with `--output-format stream-json`, and does its cost differ from `factory.py agent`'s own call? It settles whether a wrap of the session start could ever keep the stream.
See .sdlc/work/624-agent-sessions-weighed/notes.md in its commit.
Raised 2026-12-27.

## [2026-12-27-12] [idea] Show `claude agents --json` live sessions beside busy locks in sweep or the board

Left undone by 624-agent-sessions-weighed, carried forward when it landed: [idea] Let `sweep` or the board show `claude agents --json`'s live sessions beside the factory's busy locks, read-only: a second witness that a step's session is still running, by its `sessionId` against `runs/<agent>.sessions`.
See .sdlc/work/624-agent-sessions-weighed/notes.md in its commit.
Raised 2026-12-27.

## [2026-12-27-13] [idea] Stop one running agent session without waiting for the timeout or a train cancel

Left undone by 624-agent-sessions-weighed, carried forward when it landed: [idea] Offer a stop for one running agent session, as `claude stop` gives for a background one: today only the three-hour `AGENT_TIMEOUT` or a train's `--cancel` ends one early.
See .sdlc/work/624-agent-sessions-weighed/notes.md in its commit.
Raised 2026-12-27.

## [2026-12-27-14] [idea] The groom takes over the themes pass and asks the person to rank the unranked seeds

`/sdlc:idea --groom` also proposes a theme for every idea and bug that has none, not only the
seeds whose code moved, so `--themes` and its status nudge can go: one pass, one question, one
commit for the register. It lists the seeds under *Needs a decision* with their evidence for the
person to rank, and never sets a priority the person didn't give.
Theme: register
Raised 2026-12-27.

## [2026-12-27-16] [idea] tune lists autopilot's signal-kind and pushed/stacked risk weights

Left undone by 616-factory-tunes-its-settings, carried forward when it landed: `tune` lists `autopilot.risk_weights.<k>` for `RISK_WEIGHTS`' keys alone, as R2 says, but `autopilot_config()` also takes a weight for every landing signal kind (`RISK_OTHER` by default) and for the `pushed` and `stacked` factors (`RISK_FACTORS`). A host setting one of those sees no key for it in `tune`. Listing them would need R2 widened.
See .sdlc/work/616-factory-tunes-its-settings/notes.md in its commit.
Raised 2026-12-27.

## [2026-12-27-17] [idea] The factory's tune and the retrospective point to each other's tune

Left undone by 625-tunes-are-pointed-to, which shipped the retrospective's pointer to `/sdlc:setup tune` alone, since `/sdlc-factory:tune` (616) wasn't on its base. `/sdlc-factory:tune` should end its report by naming `/sdlc:setup tune` when `sdlc.py tune` holds figures for the core keys that shape a factory run (`commands.check`, `commands.round_check`, `commands.land_rest`, `[review] sensitive`), saying which, read through `sdlc-path` and never editing `.sdlc/config.toml`. The retrospective's process pass should name `/sdlc-factory:tune` too when the setting its figures argue against is a `.sdlc/factory.toml` key.
Theme: retro
Raised 2026-12-27.
