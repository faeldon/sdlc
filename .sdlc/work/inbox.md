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

## [2026-12-24-5] [idea] Weigh factory.py agent against Claude Code's background sessions

`factory.py agent` starts every agent as a headless claude session, files its reply and keeps its
session for resuming. Claude Code now offers background sessions, `claude agents` and messages
between sessions, which may do part of that. Evaluate which parts a built-in covers and which are
guards to keep (the vouched records, the HEAD check, the machine slots). No snapshot of Claude
Code's built-ins was taken this window, so take one with `sdlc.py harness --probe` first. An
evaluation, never a swap.
After: 2026-12-23-23
Theme: simplification
Raised by the retrospective of 2026-12-24.

## [2026-12-24-30] [idea] The factory tunes its own settings from what its runs show

`/sdlc-factory:tune`: `factory.py tune` prints the factory's settings in `.sdlc/factory.toml`
(slots, reviewers, rounds, light depth, models, efforts) beside its runs' figures, reading the
core's through its copies, with the same short prompt and the same three outlets as `/sdlc:setup
tune`. `round_check` and `land_rest` are core `[commands]` keys, which `sdlc.py tune` covers since
561.
Theme: machine
Raised 2026-12-24.

## [2026-12-26-8] [idea] The marshal adds ready changes with no signal to a train under way

The marshal's plan may add a change that became ready mid-landing, but only one with no signal,
which would have landed without asking; one with a signal is proposed for the next landing.
`train --run` checks it against dependencies, the batch limit and the signals.
After: 2026-12-26-7
Theme: landing
Raised 2026-12-26.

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

## [2026-12-27-2] [nit] `_fault_refusal` checks each `EVIDENCE:` line with `line not in tail`, a substring test.

Raised by the code review of 596-marshal-plans-the-train, round 1: plugins/factory/scripts/train.py:2332: `_fault_refusal` checks each `EVIDENCE:` line with `line not in tail`, a substring test. A very short line such as `error` passes the "word for word" check and also matches the evidence's own-gate-record test. Require the evidence to match a whole output line, or set a minimum length.

Theme: robustness
Paths: plugins/factory/scripts/train.py
Cost: S
Value: med
Raised by: 596-marshal-plans-the-train (correctness)

## [2026-12-27-7] [nit] `view()` keeps the first notes comment, not the newest

Left undone by 621-setup-and-github-follow-ups, filed as a nit when it landed: `register_github.view()` keeps the *first* notes comment a member wrote for an entry (`setdefault`), so `entries --notes` on an issues register shows the oldest notes once newer ones are posted. 621's `post_notes()` reads every notes comment (`_notes_posted()`) so its rerun check isn't fooled by that, but the reader itself still shows the oldest.
See .sdlc/work/621-setup-and-github-follow-ups/notes.md in its commit.

Theme: correctness
Paths: scripts/register_github.py
Cost: S
Value: med
Raised by: 621-setup-and-github-follow-ups
