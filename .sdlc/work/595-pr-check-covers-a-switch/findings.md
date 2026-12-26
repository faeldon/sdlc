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

## F1. [nit] [correctness] `_numbers_line` is the only user of `sdlc._history_highest`, and the Outcome promises "closed changes on the base branch".

scripts/closing.py:5441: `_numbers_line` is the only user of `sdlc._history_highest`, and the Outcome promises "closed changes on the base branch". `_history_highest` reads `git log --all`, so it also counts `Close` and `Drop` commits on other branches. That is the safer reading, since a number any branch used is used. The docstring in `closing.py` and REFERENCE both say "each Close or Drop commit", so it is not misleading.

Evidence: scripts/closing.py:5441
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] add a `numbers above history` case to the `land-check` refusal parametrisation, to pin the second line's refusal as well

tests/test_land_pr.py:225: add a `numbers above history` case to the `land-check` refusal parametrisation, to pin the second line's refusal as well

Evidence: tests/test_land_pr.py:225
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [context] docs/REFERENCE.md:~559: a host can still set `land = "pr"` while its register is in the file.

docs/REFERENCE.md:~559: a host can still set `land = "pr"` while its register is in the file. `pr-check` now flags that, but only `land-check` and `train --begin` refuse on it. The removed "commits only the local base branch has" limit was still true for a host that skipped `pr-check`. The *To switch* register line now covers it, so this is optional.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
