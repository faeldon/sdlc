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

## [2026-12-24-30] [idea] The factory tunes its own settings from what its runs show

`/sdlc-factory:tune`: `factory.py tune` prints the factory's settings in `.sdlc/factory.toml`
(slots, reviewers, rounds, light depth, models, efforts) beside its runs' figures, reading the
core's through its copies, with the same short prompt and the same three outlets as `/sdlc:setup
tune`. `round_check` and `land_rest` are core `[commands]` keys, which `sdlc.py tune` covers since
561.
Theme: machine
Raised 2026-12-24.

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

## [2026-12-27-7] [nit] `view()` keeps the first notes comment, not the newest

Left undone by 621-setup-and-github-follow-ups, filed as a nit when it landed: `register_github.view()` keeps the *first* notes comment a member wrote for an entry (`setdefault`), so `entries --notes` on an issues register shows the oldest notes once newer ones are posted. 621's `post_notes()` reads every notes comment (`_notes_posted()`) so its rerun check isn't fooled by that, but the reader itself still shows the oldest.
See .sdlc/work/621-setup-and-github-follow-ups/notes.md in its commit.

Theme: correctness
Paths: scripts/register_github.py
Cost: S
Value: med
Raised by: 621-setup-and-github-follow-ups

## [2026-12-27-8] [nit] `name in state.get("ready_at_begin") or []` is read by Python as `(name in …) or []`, so it raises TypeError if `ready_at_begin` is None.

Raised by the security review of 604-marshal-adds-ready-changes, round 1: plugins/factory/scripts/train.py:2566: `name in state.get("ready_at_begin") or []` is read by Python as `(name in …) or []`, so it raises TypeError if `ready_at_begin` is None. Today `_no_additions()` always runs first and guarantees a list. Write `name in (state.get("ready_at_begin") or [])`.

Theme: robustness
Paths: plugins/factory/scripts/train.py
Cost: S
Value: med
Raised by: 604-marshal-adds-ready-changes (contract)

## [2026-12-27-9] [bug] A flaky stage-line test can turn a landing gate red

`tests/test_machine.py::test_every_captured_run_leaves_one_stage_line[bash]` runs `set -e; echo a | false` and expects the first stage to exit 0. When `false` exits before `echo` writes, `echo` dies of a broken pipe and exits 141, so the test reads `<key> 141 1` and fails with nothing wrong. It turned a landing train's tip gate red (3,284 other tests passed) and opened a patch round that changed nothing. Give the pipeline a first stage that writes nothing (`true | false`), or accept 141 too.

Severity: high
Paths: tests/test_machine.py
Introduced by: 611-untold-pipes-never-pass
Theme: robustness

## [2026-12-27-10] [bug] A gate-opened patch round's commit line says "the person's words"

`_patched_line()` in `plugins/factory/scripts/landing.py` builds a landed commit's `Patched (patch-<k>): …` line from the round's answers, kept lines and direction, and falls back to "the person's words" when there are none, which is exactly a round the landing gate opened. A landed commit then says `Patched (patch-1): the person's words` though the person gave none and the round changed nothing. It should name what opened the round (the landing gate) and whether it changed anything.

Severity: high
Paths: plugins/factory/scripts/landing.py
Introduced by: 581-landing-yes-covers-patch-rounds
Theme: landing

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
