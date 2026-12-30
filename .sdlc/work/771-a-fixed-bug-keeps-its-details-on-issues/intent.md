---
id: 771
slug: a-fixed-bug-keeps-its-details-on-issues
tier: 1
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-30T23:06Z
updated: 2026-12-31
shipped: 2026-12-31
idea: 2026-12-31-25
depends_on:
serves: [O4, O6]
origin: self
fixes: [2026-12-31-25]
---

# 771 — A fixed bug keeps its severity, date and origin when the register is on GitHub issues

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

When a change that fixes a bug lands, its `Close` commit records four things about the bug on an
`Sdlc-Fixes:` line: its severity, the day it was reported, the change that caused it, and its files.
With the register on GitHub issues, all four are written as `unknown`. `closing.fix_trailers()` looks
the bug up in the git history of `inbox.md`, and on issues no commit holds it.

In this repo every bug fixed since the register moved on 2026-12-30 is recorded that way: 23 bugs in 11
landed changes, 706 the first.

The retrospective reads those lines, so its figures are wrong and nothing says so:

- A bug with no report date is left out of the reported bugs, the days to fix and the escapes.
- A bug with no origin isn't tied to the change that caused it, so the escape rate and the declared
  rework between changes both read lower than they were.

The details aren't lost. A bug's entry stays on its issue after the bug is fixed.

- **Moves O4:** the retrospective's bug figures rest on every bug that was fixed, or say which it couldn't read.
- **Moves O6:** the escape rate, by which the factory is judged against work by hand, counts the bugs it missed.

## Outcome

- With the register on GitHub issues, the `Close` commit of a change that fixes a bug records the bug's
  severity, report date, origin and files as its entry held them, whether the change lands directly, in a
  train or through a pull request.
- The same is true when a close stopped after it had retired the bug's entry and is run again.
- When GitHub can't be read at that step, or the entry isn't there, the close goes on and records
  `unknown`, as it does today, and its report says why.
- The retrospective fills in what a past `Sdlc-Fixes:` line has as `unknown` from the bug's own entry on
  GitHub, wherever it reads that line. In this repo that covers all 23.
- When it can't, because GitHub couldn't be read or the entry is gone, it says how many fixed bugs have
  unknown details, and gives the figures that depend on them as unmeasured or as a lower bound, never as
  if those bugs weren't there.
- With the register in a file, every line and figure is as today.
- No commit in history is rewritten, and no trailer's format changes.
- Each of these has a test that fails on today's code. `./check.sh` passes.

## Adds or removes

It adds no rule, field or setting. It makes one existing lookup ask the register wherever the register
is, and gives the retrospective one place that reads a fixed bug's details instead of three that each
read the trailer. Removing the details from the trailer and always asking GitHub wouldn't do: a repo with
its register in a file has nowhere else to read them, and a retrospective would need the network for facts
that a commit can hold.

## Affected

- **Area:** close's record of the bugs a change fixed, and the retrospective's bug figures
- **Files & components:** `scripts/closing.py` (`fix_trailers()`), `scripts/land_change.py`,
  `scripts/register_github.py`, `scripts/retro.py` (`bugs_retro()`, the rework links, the escape rates),
  their tests, and the lines in `docs/REFERENCE.md` that describe `Sdlc-Fixes:`
- **Downstream:** the retrospective's report, its scorecard and its version and way comparisons
- **Contracts:** the trailer format is a contract, extended and never redefined; measuring never refuses;
  an unreadable GitHub nulls what needed it and never zeroes it; core never calls `gh`

## Constraints

- A close never fails or stops because a bug's details couldn't be read.
- Everything read from GitHub goes through the register's own code, which trusts only a member's comments.
- The close adds at most one read of GitHub for this, and none when what it already read holds the entry.
- The retrospective stays read-only. With the register in a file, it reads nothing from GitHub.

## Approach

1. **Give the register one lookup by id.** `register_github.py` gets a function that returns the entries for
   given ids whether they are open or already retired. `history_of()` already works this out from an issue's
   comments, and `retired_ever()` already lists issues of any state. The file backend keeps today's search of
   git history.
2. **`fix_trailers()` asks the register.** On issues it uses that lookup. Both callers, close's own step and
   the pull request's, keep calling it as they do now. A rerun finds the entry though it is retired. On a
   failed read it writes `unknown`, and the report says why.
3. **The retrospective reads a fixed bug in one place.** One helper takes a change's recorded fixes and fills
   each `unknown` from the entry on GitHub, never replacing a recorded value. `bugs_retro()`, the escape
   rates and the rework links all read through it. The read isn't limited to the window, since the rate also
   compares the window before.
4. **What stays unknown is said.** The bugs' figures give the count of fixes with unknown details and why.
5. **Tests.** Extend `tests/test_bugs.py` and the issues-register tests, which today check these lines only
   with the register in a file: a direct landing, a train's, a pull request's, a rerun after the entry was
   retired, GitHub unreadable at close and at the retrospective, and a past `unknown` filled in.
