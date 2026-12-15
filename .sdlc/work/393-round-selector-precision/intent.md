---
id: 393
slug: round-selector-precision
tier: 2
impact:
stage: dropped
created: 2026-12-15
opened: 2026-12-15T11:01Z
updated: 2026-12-15
dropped_at: build
idea: 2026-12-15-22
depends_on:
serves: [O5]
origin: self
---

# 393 — Narrow the round-test selector to the scripts, commands and helpers a test actually uses

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A factory build round's gate is `./round-check.sh`, which runs only the tests
`.sdlc/round-tests.py` picks from the round's diff. On the last two changes it picked nearly
everything, so a round's gate cost what the full suite costs: 388's round gate took 602 s and
392's 647 s, against about 609 s for the whole suite.

Re-running the selector on each change's own diff (2026-12-15) shows why:

- **392** (`scripts/guard.py`, `docs/REFERENCE.md`, `tests/test_guard.py`) picked 56 of 77 test
  files, 55 of them from `guard.py` alone, and 44 of those never mention `guard`.
  `starts_script()` (`round-tests.py:730`) asks only whether a test starts *a* script as a
  process (`uv_run`, a `--script` argv, or a helper that does), never which one. So a change that
  reaches `guard.py`'s `main()` runs every test that starts `sdlc.py` or `factory.py`.
- **388** picked all of `tests/` because it touched `tests/in_process.py`: a Python file under
  `tests/` that isn't a `tests/test_*.py` is in the widen-everything rule, though the selector
  already builds a graph of which tests read which helpers.
- A change to `plugins/factory/scripts/factory.py` alone picks 75 of 77 files. A test that runs
  `factory.py <command>` as a process sees the whole 12,000-line script as one unit, and almost
  any changed definition reaches `main()`. The selector already reads the command names a test's
  argv holds (`argv_strings()`, used for `@command` callers) but not for this rule.

Every rule widening on doubt is right, and stays; these three widen where the selector could
tell. The full gate (`check.sh`) still runs at the landing's tip, at ship and in CI, so a test the
round skips is still run before anything lands; what a too-wide round costs is time, every round.

## Outcome

- On 392's diff, the selector picks the tests that start `guard.py` or read it, not every test
  that starts any script; on 388's, the tests that read `tests/in_process.py`, not all of
  `tests/`; on a `factory.py` change reaching one command, the tests that run that command (or
  whose argv it can't read), not every test that starts `factory.py`.
- Each rule falls back to today's wider answer whenever it can't read what a test starts, which
  command it runs, or who reads a helper.
- `.sdlc/round-corpus.py`'s replay of real gate failures still picks a failing test for every
  failure it holds, and `tests/test_round_tests.py` pins each narrowing and each fallback.
- **Measured in `notes.md`:** the selector replayed over the last 20 closed changes' diffs,
  before and after, with the test files picked and their summed time from one `--durations` run
  of the full suite, so the round-gate time saved is a number, not a claim.
- **Moves O5:** a factory round's gate costs what its diff can affect, so a run takes fewer
  minutes and less of the machine per round.

## Affected

- **Area:** this repo's own round gate. `.sdlc/round-tests.py` (`starts_script()`, `runners()`,
  the helper widening rule, `argv_strings()`), `tests/test_round_tests.py`, and
  `.sdlc/round-corpus.py` only as the check.
- **Downstream:** every factory build round in this repo. No host reads any of it: the selector,
  `round-check.sh` and the corpus live in this repo's `.sdlc/` and root, never in `defaults/`,
  `templates/` or `scripts/`, and a host's `[commands] round_check` is its own command.
- **Contracts:** a round gate may run fewer tests than the full gate, but never skip one its diff
  can make fail; the landing's tip gate, ship and CI still run `check.sh` whole.

## Constraints

- Every rule still widens on doubt: an argv it can't read, a script it can't place, a helper read
  in a way it can't follow, or a selector error, runs what it runs today.
- The round corpus must still catch every real gate failure it holds.
- The selector still runs nothing but `git` and writes nothing, and stays fast enough that a
  round doesn't wait on it (it already caches what it parses by text).
- `.sdlc/round-tests.py` is on `[review] sensitive`, so the run is reviewed at full depth.

## Open questions

- ~~How much of a command's reach is safe to trust: a test running `factory.py gate` runs on a
  change that reaches `gate` within `CALLER_DEPTH`, but a hub every command reads (past
  `HUB_READERS`) would still reach all of them. Is "any command reached through a hub" the
  whole script, as today?~~ Resolved: a hub is taken but never followed, today and after, so
  the reach is unchanged; only which starting tests a reached entry picks narrows (spec, Design).
- ~~For a helper under `tests/`, is "imports or reads it by name" enough, or do fixtures a
  `conftest.py` provides (read by name, not import) need their own rule, as `conftest.py` is
  read implicitly by every test below it?~~ Resolved: `conftest.py` stays whole-suite, and a
  helper it names widens (R8); other helpers pick their importers and readers by name (R7).
- ~~The replay's 20 changes: the last 20 closed by number, or the last 20 that went through the
  factory, whose rounds actually ran the selector?~~ Resolved: the last 20 closed on the base
  branch, each landed diff standing in for its rounds' (spec R14, Design).

## Dropped

The replay this change was built to take answered its own question: over the last 20 closed
changes, narrowing the selector by which script a test starts, which command it runs and which
tests import a changed helper saves 45 s of 69,671 summed seconds (0.1%), for about 950 added
lines in a sensitive gate file. The diagnosis behind it was wrong: a script change's wide picks
come from the name graph (`main`, which every script defines and tests read in process as
`sdlc.main(...)`, and names two scripts share), and a round's seconds from three files
(`test_train.py` 35%, `test_retro.py` 12%, `test_land.py` 9%) that almost every change picks.
The replay table and that reading stay in this change's notes.md; the next levers are placing an
in-process `X.main` by its module, and making those three files cheaper.
