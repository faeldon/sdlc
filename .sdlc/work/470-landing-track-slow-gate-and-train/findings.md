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

## F1. [nit] [correctness] `train_gating` reads `land-step.md` and checks `is_dir()` after the read.

plugins/factory/scripts/landing.py:3706: `train_gating` reads `land-step.md` and checks `is_dir()` after the read. Checking `mine.is_dir()` first would be clearer.

Evidence: plugins/factory/scripts/landing.py:3706
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] no test checks that `build` is in `LAND_TIMES_STEPS`, which a typical-time lookup for `build` would depend on.

tests/test_train.py:4253: no test checks that `build` is in `LAND_TIMES_STEPS`, which a typical-time lookup for `build` would depend on. A one-line assertion on a `build` row's typical time would pin it.

Evidence: tests/test_train.py:4253
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [correctness] `train_gating` skips a change whose `land-step.md` is a stop or eject, and no test names that skip.

plugins/factory/scripts/landing.py:3707: `train_gating` skips a change whose `land-step.md` is a stop or eject, and no test names that skip. It does the same for an unstacked or missing-checkout change. Only the bisect prefix case is tested.

Evidence: plugins/factory/scripts/landing.py:3707
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the landing-step list doesn't mention that a train's lower changes record the tip's step.

plugins/factory/README.md:1439: the landing-step list doesn't mention that a train's lower changes record the tip's step. REFERENCE.md says it, so it is optional.

Evidence: plugins/factory/README.md:1439
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
