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

## F1. [nit] [correctness] the spec's R9 check asks for `test_the_shown_record_says_whether_direct_was_offered` to be extended; a separate parametrized test was added instead.

tests/test_land_direct_train.py:433: the spec's R9 check asks for `test_the_shown_record_says_whether_direct_was_offered` to be extended; a separate parametrized test was added instead. It covers the same ground and more (with and without a base check), so this is only a mismatch with the spec's wording

Evidence: tests/test_land_direct_train.py:433
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `_dialog` and `TODAY_DIALOG` sit between tests, and `RECOMMENDED` is defined after the test that uses it.

tests/test_land_direct_train.py:305: `_dialog` and `TODAY_DIALOG` sit between tests, and `RECOMMENDED` is defined after the test that uses it. It works only because the lookup happens at call time.

Evidence: tests/test_land_direct_train.py:305
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [context] the edit left `On yes, land directly the train records … through sdlc.py close NNN` as one very long line, while the paragraph around it wraps at about 100 columns.

docs/REFERENCE.md:632: the edit left `On yes, land directly the train records … through sdlc.py close NNN` as one very long line, while the paragraph around it wraps at about 100 columns. Rewrapping it would keep the file consistent.

Evidence: docs/REFERENCE.md:632
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
