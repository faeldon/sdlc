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

## F1. [nit] [correctness] The `_landing_commit` docstring should say that a failed combined `show` can mean the commit exists but the intent file is missing, and that this still returns None.

plugins/factory/scripts/landing.py:3027: The `_landing_commit` docstring should say that a failed combined `show` can mean the commit exists but the intent file is missing, and that this still returns None. A later reader may take the early return for an error path.

Evidence: plugins/factory/scripts/landing.py:3027
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the R8 test asserts on the `Close` commit found by `log --first-parent -1 main`.

tests/test_train.py:5105: the R8 test asserts on the `Close` commit found by `log --first-parent -1 main`. It would read the wrong commit if another change landed after this one in the same train. That can't happen in this one-change fixture.

Evidence: tests/test_train.py:5105
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test
