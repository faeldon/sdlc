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
> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.

Skill evals: ran, 1 of 3; environment: ship, ship-open-finding; run: .sdlc/reports/cases-2026-12-04-4

## F1. [nit] [correctness] `_autopilot_read` reads the state file on every `/autopilot` request and every poll, which is cheap.

scripts/board.py:225: `_autopilot_read` reads the state file on every `/autopilot` request and every poll, which is cheap. The `interrupted` band has no expiry, so an abandoned state file shows it indefinitely. R14 specifies that, but a future cap might be worth considering.

Evidence: scripts/board.py:225
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F2. [nit] [correctness] the R4 test asserts `git status` is empty only after both runs, so it can't say which of the two runs would dirty a checkout

tests/test_ship_marker.py:132: the R4 test asserts `git status` is empty only after both runs, so it can't say which of the two runs would dirty a checkout

Evidence: tests/test_ship_marker.py:132
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test
