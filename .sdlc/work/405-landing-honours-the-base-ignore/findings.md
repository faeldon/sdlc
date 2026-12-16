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

## F1. [nit] [correctness] `_ship_args()` and `_untracked_outside()` each recompute `_base_ignored()` for the same entries (about 20 git calls each).

plugins/factory/scripts/landing.py:2175: `_ship_args()` and `_untracked_outside()` each recompute `_base_ignored()` for the same entries (about 20 git calls each). Computing the base's ignore files once per step would cut the cost.

Evidence: plugins/factory/scripts/landing.py:2175
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `info/exclude` and `core.excludesFile` are deliberately not applied.

plugins/factory/scripts/landing.py:2790: `info/exclude` and `core.excludesFile` are deliberately not applied. The comment says why, but the effect is that a path hidden by those would never reach the check at all.

Evidence: plugins/factory/scripts/landing.py:2790
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] no case for a nested `.gitignore` in the base, or for the base being unreadable, which should fall back to refusing.

tests/test_land.py: no case for a nested `.gitignore` in the base, or for the base being unreadable, which should fall back to refusing. The plan decided that nested files count and the fallback is in the code, but neither is pinned.

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [correctness] the branch's own `.gitignore` line is never tried as an exemption.

tests/test_land.py: the branch's own `.gitignore` line is never tried as an exemption. A small second case would pin the "a change can't widen its own exemption" constraint.

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [context] `plugins/factory/README.md`:812: `build/land-<n>.untracked` could say ignored paths are omitted.

`plugins/factory/README.md`:812: `build/land-<n>.untracked` could say ignored paths are omitted.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
