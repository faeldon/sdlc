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

## F1. [nit] [correctness] `assert total > 2` guards the loop's range, but its failure message is just a number

tests/test_register_github.py:497: `assert total > 2` guards the loop's range, but its failure message is just a number

Evidence: tests/test_register_github.py:497
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `_post_once()` has its own `sending` skip that the builder didn't examine (it is in `notes.md`).

scripts/register_github.py: `_post_once()` has its own `sending` skip that the builder didn't examine (it is in `notes.md`). Check whether it is also unreachable.

Evidence: scripts/register_github.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [correctness] the 30s limit costs 30s of gate time if the regression comes back.

tests/test_pull_request.py: the 30s limit costs 30s of gate time if the regression comes back. A shorter bound, such as 10s, would still fail the broken pattern clearly.

Evidence: tests/test_pull_request.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] "writes nothing twice" overstates things, because decisions.md D2 says a stopped write is sent again while GitHub's listing lags.

docs/REFERENCE.md:1293: "writes nothing twice" overstates things, because decisions.md D2 says a stopped write is sent again while GitHub's listing lags. The wording could say "once GitHub's listing has caught up", or it could stay as is, since the docstring now says it.

Evidence: docs/REFERENCE.md:1293
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
