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

## F1. [nit] [correctness] tests/impact_gate.py:`shares`: a file whose tests all have 0 seconds falls back to a count share.

tests/impact_gate.py:`shares`: a file whose tests all have 0 seconds falls back to a count share. Make sure a test covers that fallback.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] `carry_impact()` doesn't clear `IMPACT_PATH` from the temp index on its no-map or failure paths, so a tree file there reaches the runner

tests/remote_gate.py:1046: `carry_impact()` doesn't clear `IMPACT_PATH` from the temp index on its no-map or failure paths, so a tree file there reaches the runner

Evidence: tests/remote_gate.py:1046
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F3. [nit] [correctness] "no map" and "bad JSON" in `test_nothing_narrows_when` can only error, never fail an assertion, when `load()`'s `except` is removed.

tests/test_impact_gate.py:1: "no map" and "bad JSON" in `test_nothing_narrows_when` can only error, never fail an assertion, when `load()`'s `except` is removed. It still goes red, so this only affects how the failure reads.

Evidence: tests/test_impact_gate.py:1
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the comment line that ends "which this repo no longer sets (565, 657), so it runs by hand.

check.sh:17: the comment line that ends "which this repo no longer sets (565, 657), so it runs by hand. `--failed` is this repo's `[commands] bisect_check` (564): a" is well over the width of its neighbours. Rewrap it.

Evidence: check.sh:17
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the example comment says `land_rest` is "what round_check leaves out".

docs/REFERENCE.md:34: the example comment says `land_rest` is "what round_check leaves out". The generic contract in REFERENCE.md is still right, because it is the host's own `round_check`. Only this repo's `--rest` now leaves out less than its `--round` does, and CONTRIBUTING.md already says so. No edit needed.

Evidence: docs/REFERENCE.md:34
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
