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

## F1. [nit] [correctness] `land_message()` skips a patch round whose ask record won't read without saying so (`if k in asks`).

plugins/factory/scripts/landing.py:2194: `land_message()` skips a patch round whose ask record won't read without saying so (`if k in asks`). That is safe, because `_patch_plan()` already refuses on an unreadable ask, but a comment would say why the skip can't hide a missing paragraph.

Evidence: plugins/factory/scripts/landing.py:2194
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] only the single-round case is tested; the spec's "several done rounds, oldest first" edge has no test

tests/test_land.py:1850: only the single-round case is tested; the spec's "several done rounds, oldest first" edge has no test

Evidence: tests/test_land.py:1850
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [correctness] no test for the plan-time refusal, where an unreadable ask record must refuse before `_set_impact()` writes anything

tests/test_land.py:1850: no test for the plan-time refusal, where an unreadable ask record must refuse before `_set_impact()` writes anything

Evidence: tests/test_land.py:1850
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] "the landing then commits the patch with the rest of the change" and the new sentence after it say much the same thing.

plugins/factory/README.md:748: "the landing then commits the patch with the rest of the change" and the new sentence after it say much the same thing.

Evidence: plugins/factory/README.md:748
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
