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

## F1. [nit] [correctness] scripts/retro.py:`_survey_report`: when `since` exists but its commit holds no report, `survey()` still calls `_last_rows(home, since)` with the unreported commit.

scripts/retro.py:`_survey_report`: when `since` exists but its commit holds no report, `survey()` still calls `_last_rows(home, since)` with the unreported commit. I think that is harmless, since `_last_rows` finds no report there. A short test would confirm it.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] scripts/retro.py:`survey`: `out["drifted"]` is built before the `tests` fallback and is the only place the `drifted` field is set.

scripts/retro.py:`survey`: `out["drifted"]` is built before the `tests` fallback and is the only place the `drifted` field is set. The skill and preview never read it, so it is carried but unused.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [context] the paragraph rewrapped for the `/sdlc:retro` edit has one overlong line, "may run the suite, `cat` a report the gate left, or fetch CI's.

docs/REFERENCE.md:2870: the paragraph rewrapped for the `/sdlc:retro` edit has one overlong line, "may run the suite, `cat` a report the gate left, or fetch CI's. Each runs as `retro.evidence` does, but stopped after 600 seconds rather". Rewrap it with the paragraph's other lines.

Evidence: docs/REFERENCE.md:2870
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
