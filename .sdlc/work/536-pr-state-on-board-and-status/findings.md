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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-24-1
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] `remote_proposals()` reads the base branch's whole first-parent history twice (`_ended_on_base()`) whenever the listing holds any change-named branch.

scripts/sdlc.py:3342: `remote_proposals()` reads the base branch's whole first-parent history twice (`_ended_on_base()`) whenever the listing holds any change-named branch. That includes your own proposed change, which the folder check then drops, so in PR mode every 2-second board poll pays for it. Drop the names that have folders first, and call `_ended_on_base()` only if any remain.

Evidence: scripts/sdlc.py:3342
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [contract] `_unknown()` folds whitespace but keeps other control characters, so an ESC sequence in a tracker's error text would reach the terminal through `status`; drop non-printable characters there

scripts/pr_reading.py:135: `_unknown()` folds whitespace but keeps other control characters, so an ESC sequence in a tracker's error text would reach the terminal through `status`; drop non-printable characters there

Evidence: scripts/pr_reading.py:135
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F3. [nit] [contract] the listing's rows aren't checked to be dicts, here or in `load()`, so a damaged cache or a faulty tracker holding `{"open": [3]}` makes `remote_proposals()` raise in `status` and the board, until the reading expires; keep only dict rows

scripts/pr_reading.py:152: the listing's rows aren't checked to be dicts, here or in `load()`, so a damaged cache or a faulty tracker holding `{"open": [3]}` makes `remote_proposals()` raise in `status` and the board, until the reading expires; keep only dict rows

Evidence: scripts/pr_reading.py:152
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [correctness] `PR_EVERY == 300` is pinned, but the spec's `PR_TIMEOUT = 10` and newest-100 `PR_LIMIT` are not.

tests/test_pr_reading.py:356: `PR_EVERY == 300` is pinned, but the spec's `PR_TIMEOUT = 10` and newest-100 `PR_LIMIT` are not. Every test that depends on either patches it or passes its own value, so assert both beside `PR_EVERY`

Evidence: tests/test_pr_reading.py:356
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F5. [nit] [correctness] no test gives a reason longer than `WHY_MAX`, so the cut and its `…` are untested

scripts/pr_reading.py:141: no test gives a reason longer than `WHY_MAX`, so the cut and its `…` are untested

Evidence: scripts/pr_reading.py:141
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [correctness] no test has `gh` exit 0 and print something that isn't JSON ("printed no JSON")

scripts/trackers/github.py:512: no test has `gh` exit 0 and print something that isn't JSON ("printed no JSON")

Evidence: scripts/trackers/github.py:512
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [nit] [correctness] the `approved` and `behind` greps of `docs/CONTRIBUTING.md` match words the file likely already held at HEAD (my count found three lines with one or the other).

.sdlc/work/536-pr-state-on-board-and-status/checks.md:30: the `approved` and `behind` greps of `docs/CONTRIBUTING.md` match words the file likely already held at HEAD (my count found three lines with one or the other). Grep the new signature, or the backticked `behind` phrase, instead

Evidence: .sdlc/work/536-pr-state-on-board-and-status/checks.md:30
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F8. [important] [context] it says `status` and the board read "each pull request at most once every five minutes", but that limit applies to each of them separately.

docs/REFERENCE.md:391: it says `status` and the board read "each pull request at most once every five minutes", but that limit applies to each of them separately. `status` can't see the board's in-memory reading, so with both in use a pull request or the list can be asked for twice in five minutes (spec, *The board*; `scripts/pr_reading.py`'s docstring). Change the start of the paragraph to: "They read it through the tracker: `status` and a running board each ask for a pull request at most once every five minutes (so at most twice with both in use), and again at once after close pushes, and as often for one list of the pull requests open into the base branch, …". This keeps the phrase `checks.md` looks for, "at most once every five minutes".

Evidence: docs/REFERENCE.md:391
Class: docs review, round 1
Disposition: fixed
By: docs

## F9. [nit] [context] "read through the tracker at most once in `PR_EVERY`" has the same per-reader limit; "by each" would make it exact

AGENTS.md:200: "read through the tracker at most once in `PR_EVERY`" has the same per-reader limit; "by each" would make it exact

Evidence: AGENTS.md:200
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F10. [nit] [context] "read at most once every five minutes" could also say "by each"

docs/FEATURES.md:59: "read at most once every five minutes" could also say "by each"

Evidence: docs/FEATURES.md:59
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F11. [nit] [context] the comment still says the proposal's words are "what close last saw", but they now include GitHub's reading

scripts/board.py:1436: the comment still says the proposal's words are "what close last saw", but they now include GitHub's reading

Evidence: scripts/board.py:1436
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F12. [nit] [correctness] the rewritten paragraph leaves one line far longer than the lines around it, so it needs rewrapping.

docs/REFERENCE.md:393: the rewritten paragraph leaves one line far longer than the lines around it, so it needs rewrapping.

Evidence: docs/REFERENCE.md:393
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code
