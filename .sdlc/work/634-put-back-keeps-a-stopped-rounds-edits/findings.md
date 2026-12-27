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

## F1. [nit] [correctness] plugins/factory/scripts/train.py:`_index_entries`/`_give_back`: `_give_back` takes the `index` snapshot as a list of `ls-files -s` strings and re-splits it on a tab.

plugins/factory/scripts/train.py:`_index_entries`/`_give_back`: `_give_back` takes the `index` snapshot as a list of `ls-files -s` strings and re-splits it on a tab. A small typed helper would read more clearly.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] plugins/factory/scripts/train.py:`_put_back`: the function is long, with about eight early returns.

plugins/factory/scripts/train.py:`_put_back`: the function is long, with about eight early returns. Splitting the "left edits" phase into its own helper would help.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] the R1 test is long and does several things (eject refusal, stop refusal, and two after-move cases in a loop), so a failure is hard to localise

tests/test_train.py:7545: the R1 test is long and does several things (eject refusal, stop refusal, and two after-move cases in a loop), so a failure is hard to localise

Evidence: tests/test_train.py:7545
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] plugins/factory/README.md:~363: the new put-back text uses "tree" and "`edits`" with no pointer to where the state field is defined.

plugins/factory/README.md:~363: the new put-back text uses "tree" and "`edits`" with no pointer to where the state field is defined. This is fine for a README that names the state elsewhere.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
