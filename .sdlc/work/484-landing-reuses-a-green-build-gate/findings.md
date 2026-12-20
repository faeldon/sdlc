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

## F1. [nit] [correctness] `reusable_gate()` loops over every live change to call `build_due()`.

plugins/factory/scripts/landing.py:4081: `reusable_gate()` loops over every live change to call `build_due()`. It runs once per `_train_gate()` iteration, so it repeats git work in a large train. Compute it once per reading.

Evidence: plugins/factory/scripts/landing.py:4081
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the untracked refusal rests on an `Untracked:` line in the record that R1 doesn't list.

`tests/test_train.py`: the untracked refusal rests on an `Untracked:` line in the record that R1 doesn't list. Add it to the spec's R1 text, or note it in `plan.md`, so the record's shape is documented.

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [context] "`./check.sh` run plainly (CI, the landing's gate, …) leaves nothing out" now has an exception, which the added sentence a few lines on states.

docs/CONTRIBUTING.md:136: "`./check.sh` run plainly (CI, the landing's gate, …) leaves nothing out" now has an exception, which the added sentence a few lines on states. Saying "the landing's gate, unless it reuses the round's (below)" would avoid the brief contradiction.

Evidence: docs/CONTRIBUTING.md:136
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] docs/REFERENCE.md:506-510 and plugins/factory/README.md:327-331: the phrase "but for a change alone … but for the register and its own folder" repeats "but for" and is hard to parse.

docs/REFERENCE.md:506-510 and plugins/factory/README.md:327-331: the phrase "but for a change alone … but for the register and its own folder" repeats "but for" and is hard to parse. Splitting it into two sentences would read better.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] plugins/factory/README.md:~334 and ~349: a few lines run well past the wrapping width.

plugins/factory/README.md:~334 and ~349: a few lines run well past the wrapping width.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
