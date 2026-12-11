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

## F1. [nit] [correctness] the 270 test's docstring and `notes.md` say B is "reviewed once".

tests/test_train.py:2038: the 270 test's docstring and `notes.md` say B is "reviewed once". That is only true because of the changed ordering, and the test still asserts it.

Evidence: tests/test_train.py:2038
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `test_the_old_folder_is_never_the_change_folder` lost its assertion that a linked worktree's `work_dir(tree)` is `tree/.sdlc/work`.

tests/test_work_folder.py:66: `test_the_old_folder_is_never_the_change_folder` lost its assertion that a linked worktree's `work_dir(tree)` is `tree/.sdlc/work`. The assertion cost under a second, and `work_rel` being a constant is no reason to drop the check on `work_dir`. Keeping it would hold the "no contract test weakened" line more safely.

Evidence: tests/test_work_folder.py:66
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [correctness] the register-move test's docstring still says "B is reviewed once" and "B stacked once".

tests/test_train.py:2038: the register-move test's docstring still says "B is reviewed once" and "B stacked once". These read correctly with two changes, but "idea filed before A's close and another before B's" now makes B's second move land after its own close step has started. A comment saying which close each idea precedes would help.

Evidence: tests/test_train.py:2038
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] none.

none.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
