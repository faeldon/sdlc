# Findings

> What a change's review found, one `## ` section a finding, committed with the change.
> `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
> heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
> ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
> words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
> `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
> line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
> `## Evidence` section: each command on a `$ ` line, then the tail of its output.

Fresh review: skipped, the factory's rounds stand in

## F1. [pre-existing] [correctness] `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config.

tests/test_adoption.py:454: `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config. With `commit.gpgsign=true`, close's commit can't find `gpg` on the test's narrowed `PATH` and fails, as in round 1's first gate attempt. Point `GIT_CONFIG_GLOBAL` at an empty file for the test, or set `commit.gpgsign=false` in the scratch repo.

Evidence: tests/test_adoption.py:454
Class: code review, round 1
Disposition: recorded
By: code

## F2. [nit] [correctness] the `_lead_line()` docstring was edited without rewrapping, leaving a short line in the middle of a sentence ("That message is the / exception's raw text, for")

scripts/closing.py:449: the `_lead_line()` docstring was edited without rewrapping, leaving a short line in the middle of a sentence ("That message is the / exception's raw text, for")

Evidence: scripts/closing.py:449
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [important] [correctness] close starts the idle split at `max(first, opened)` (`scripts/closing.py`, `_lead_line()`), and no test would fail without it.

tests/test_archive.py: close starts the idle split at `max(first, opened)` (`scripts/closing.py`, `_lead_line()`), and no test would fail without it. Every idle fixture opens at 09:00, before the first run at 10:00. Add a case to `test_close_splits_a_factory_changes_idle` opened at `2026-10-01T10:25Z` with the `IDLE_ASKED` dialog (10:22 to 10:25), asserting `idle=10`, `idle_asked=0`, `idle_decide=5`, `idle_gate=2`, `idle_slot=1` and `idle_rest=2`. Without the clamp, the dialog from before `opened` is counted as idle (R1, R4).

Evidence: tests/test_archive.py
Class: test review, round 1
Disposition: fixed
By: test

## F4. [pre-existing] [correctness] `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config, so with `commit.gpgsign=true` close's commit can't find `gpg` on the test's narrowed PATH and the test fails.

tests/test_adoption.py:423: `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config, so with `commit.gpgsign=true` close's commit can't find `gpg` on the test's narrowed PATH and the test fails.

Evidence: tests/test_adoption.py:423
Class: test review, round 1
Disposition: recorded
By: test

## F5. [nit] [correctness] `test_every_lead_cause_field_is_documented` searches all of REFERENCE.md, but R11 names its *Metrics* section; cut the text to that section first

tests/test_metrics.py:2139: `test_every_lead_cause_field_is_documented` searches all of REFERENCE.md, but R11 names its *Metrics* section; cut the text to that section first

Evidence: tests/test_metrics.py:2139
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [correctness] the `_lead_text(plain) == _lead_text(before)` assert compares an empty `idle_causes` with a missing one, which render alike; assert the expected sentence text instead

tests/test_retro.py:3022: the `_lead_text(plain) == _lead_text(before)` assert compares an empty `idle_causes` with a missing one, which render alike; assert the expected sentence text instead

Evidence: tests/test_retro.py:3022
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [pre-existing] [correctness] `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config, so close's commit fails with `cannot run gpg` when `commit.gpgsign` is true (the gate record's attempt 1; the builder also put it in `notes.md`)

tests/test_adoption.py:454: `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config, so close's commit fails with `cannot run gpg` when `commit.gpgsign` is true (the gate record's attempt 1; the builder also put it in `notes.md`)

Evidence: tests/test_adoption.py:454
Class: behaviour review, round 1
Disposition: recorded
By: behaviour

## F8. [nit] [context] the `Sdlc-Lead` entry mentions only the ready-and-waiting split.

docs/FEATURES.md:188: the `Sdlc-Lead` entry mentions only the ready-and-waiting split. It's still true, but it could add that a factory change's idle time is split by cause too

Evidence: docs/FEATURES.md:188
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
