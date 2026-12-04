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

## F1. [nit] [correctness] the edited line runs well past the file's wrap width

plugins/factory/README.md:757: the edited line runs well past the file's wrap width

Evidence: plugins/factory/README.md:757
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `test_a_handback_step_fills_the_track` also writes `decision.md`, which makes every step done on its own, so it can't fail if the `board.py` change is reverted.

tests/test_board.py:885: `test_a_handback_step_fills_the_track` also writes `decision.md`, which makes every step done on its own, so it can't fail if the `board.py` change is reverted. Drop the decision file so only the step record drives the result.

Evidence: tests/test_board.py:885
Class: test review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: test

## F3. [nit] [correctness] the reflowed line is now over the file's wrap width.

plugins/factory/README.md:756: the reflowed line is now over the file's wrap width.

Evidence: plugins/factory/README.md:756
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the added `handback` makes the line much longer than its neighbours, so rewrap it

plugins/factory/README.md:756: the added `handback` makes the line much longer than its neighbours, so rewrap it

Evidence: plugins/factory/README.md:756
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
