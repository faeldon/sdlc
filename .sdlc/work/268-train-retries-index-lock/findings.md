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

Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] `_land_refused()` treats any `why` containing the text `index.lock` as a lock refusal and replaces `plain` with `LOCK_PLAIN`, so a refusal that merely quotes that text loses its own `plain` and its eject.

plugins/factory/scripts/landing.py:130: `_land_refused()` treats any `why` containing the text `index.lock` as a lock refusal and replaces `plain` with `LOCK_PLAIN`, so a refusal that merely quotes that text loses its own `plain` and its eject. Matching only git's "Another git process" phrase, or `index.lock` together with "File exists", would be tighter.

Evidence: plugins/factory/scripts/landing.py:130
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the added sentence leaves an over-long line before `rerun /sdlc-factory:land`.

plugins/factory/README.md:108: the added sentence leaves an over-long line before `rerun /sdlc-factory:land`. Reflow it.

Evidence: plugins/factory/README.md:108
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] `_met_lock` excludes a gate's or accept's output, and no test pins that.

tests/test_train.py:1: `_met_lock` excludes a gate's or accept's output, and no test pins that. A red gate whose output mentions `index.lock` should stay a single try. Its `problem` branch is also untested; only `refusals` and `said` are exercised.

Evidence: tests/test_train.py:1
Class: test review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: test

## F4. [nit] [correctness] the retry path's stderr line (`train: … met git's lock: trying again`) is never asserted.

tests/test_train.py:1: the retry path's stderr line (`train: … met git's lock: trying again`) is never asserted.

Evidence: tests/test_train.py:1
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [context] plugins/factory/README.md:~109: the edited bullet leaves a very long line (`...rerun /sdlc-factory:land to go on past it.

plugins/factory/README.md:~109: the edited bullet leaves a very long line (`...rerun /sdlc-factory:land to go on past it. train --cancel stops the loop after the step`). Rewrap it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
