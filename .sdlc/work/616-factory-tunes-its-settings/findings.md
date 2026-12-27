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

## F1. [nit] [correctness] the new comments above `TUNE_WINDOW`, `TUNE_FEW` and `LIGHTENS_REVIEW` restate what the constants' names and the module docstring already say.

plugins/factory/scripts/tuning.py:76: the new comments above `TUNE_WINDOW`, `TUNE_FEW` and `LIGHTENS_REVIEW` restate what the constants' names and the module docstring already say. Removing them would leave the docstring as the single place.

Evidence: plugins/factory/scripts/tuning.py:76
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `_read_change` makes one `git show` per record file for each of up to 30 changes.

plugins/factory/scripts/tuning.py:186: `_read_change` makes one `git show` per record file for each of up to 30 changes. That is the same cost as `retro._records_at()`, so it is acceptable, but a single `git cat-file --batch` read would be faster if `tune` gets slow.

Evidence: plugins/factory/scripts/tuning.py:186
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [context] plugins/factory/README.md:~432: one reflowed line runs past the file's wrap width ("your approval of the run accepts it unseen.

plugins/factory/README.md:~432: one reflowed line runs past the file's wrap width ("your approval of the run accepts it unseen. That is the trade this layer makes; the reviewers check the").

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
