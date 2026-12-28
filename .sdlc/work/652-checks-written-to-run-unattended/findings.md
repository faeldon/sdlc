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

## F1. [nit] [correctness] `record_off_list()` writes a vouched record by calling `_vouch()` and then repeating the `mkdir` and `write_text` below it.

plugins/factory/scripts/factory.py:5649: `record_off_list()` writes a vouched record by calling `_vouch()` and then repeating the `mkdir` and `write_text` below it. `record_told()` repeats the same pair. A small `_write_vouched(root, folder, path, text)` helper would remove the duplicate if a third record ever needs it.

Evidence: plugins/factory/scripts/factory.py:5649
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `_off_list()` skips a malformed record line silently.

plugins/factory/scripts/run_state.py:548: `_off_list()` skips a malformed record line silently. This is safe, since the result is "not named", but a reader seeing a half-written record gets no hint.

Evidence: plugins/factory/scripts/run_state.py:548
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] the "at least three shapes" floor doesn't pin which shapes they are, but `test_the_prescribed_check_shapes_behave` selects the phrase and absence shapes by `-qzE` and `grep -cF`, so dropping one fails there

tests/test_defaults.py:318: the "at least three shapes" floor doesn't pin which shapes they are, but `test_the_prescribed_check_shapes_behave` selects the phrase and absence shapes by `-qzE` and `grep -cF`, so dropping one fails there

Evidence: tests/test_defaults.py:318
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] plugins/factory/README.md:~1003: the `fix` table row is dense.

plugins/factory/README.md:~1003: the `fix` table row is dense. It now covers the red gate and the off-list checks in one cell.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
