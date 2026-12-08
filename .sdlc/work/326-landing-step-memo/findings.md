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

## F1. [nit] [correctness] `_git_run()` silently drops `input` when `binary=True`; no caller passes both today

plugins/factory/scripts/landing.py:1890: `_git_run()` silently drops `input` when `binary=True`; no caller passes both today

Evidence: plugins/factory/scripts/landing.py:1890
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the note says the 395 "before" figure is "a little above" what the steps started before this change, but with only the step memos removed (`load_config()`'s kept) the count is 225, not near 395; state 225 as the pre-change count here and in the `STEP_GIT_BOUND` comment in tests/test_train.py, beside the 395 the spec asks for

.sdlc/work/326-landing-step-memo/notes.md:12: the note says the 395 "before" figure is "a little above" what the steps started before this change, but with only the step memos removed (`load_config()`'s kept) the count is 225, not near 395; state 225 as the pre-change count here and in the `STEP_GIT_BOUND` comment in tests/test_train.py, beside the 395 the spec asks for

Evidence: .sdlc/work/326-landing-step-memo/notes.md:12
Class: test review, round 1
Disposition: recorded
Theme: docs
Cost: S
Value: med
By: test

## F3. [nit] [correctness] R3 says no memo is left after "a refusal's early return", but the test never makes a step refuse; call one of the four steps on an unknown change and assert `factory._GIT_MEMO is None`

tests/test_train.py: R3 says no memo is left after "a refusal's early return", but the test never makes a step refuse; call one of the four steps on an unknown change and assert `factory._GIT_MEMO is None`

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test
