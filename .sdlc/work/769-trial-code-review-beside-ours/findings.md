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

## F1. [important] [cost] `records()` runs `git show <commit>:<work>/<name>/runs/trial.md` once for every landed change, and this repo has 681 `Close` commits.

plugins/factory/scripts/trial.py:507: `records()` runs `git show <commit>:<work>/<name>/runs/trial.md` once for every landed change, and this repo has 681 `Close` commits. Almost all of them have no trial record, so nearly every call fails. `standing()` calls it from `left_why()` at each take-in. `in_run()` calls it from `_run_fields()`, `_start_out()` and `cmd_seed_start()`, so every `start` and every seed start pays it, twice for a build's `start`. Name the changes that ever had a record with one call, such as `git log --first-parent --diff-filter=A --name-only --format= -- '<work>/*/runs/trial.md'`, and `show` only those. The same applies to the 4 `Drop` merges, where it is cheaper to read only the named changes.

Evidence: plugins/factory/scripts/trial.py:507
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] `kept` counts every `KEPT` line of the round, other reviewers' included, and the rework share is divided by it.

plugins/factory/scripts/trial.py:432: `kept` counts every `KEPT` line of the round, other reviewers' included, and the rework share is divided by it. R16 says "split by kept finding", so this is probably intended, but `rework_usd` for a reviewer is diluted by the docs and tests reviewers' kept changes. Say so in the report, or count `code` kept only.

Evidence: plugins/factory/scripts/trial.py:432
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F3. [nit] [correctness] the comment above `TRIAL_CHANGES` and the others only restates the names.

plugins/factory/scripts/trial.py:99: the comment above `TRIAL_CHANGES` and the others only restates the names. Remove it.

Evidence: plugins/factory/scripts/trial.py:99
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F4. [nit] [context] the reflowed "read from the base branch's copy" paragraph has one line longer than its neighbours, so the wrap is ragged.

plugins/factory/README.md:1926: the reflowed "read from the base branch's copy" paragraph has one line longer than its neighbours, so the wrap is ragged.

Evidence: plugins/factory/README.md:1926
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [correctness] the comment above `TRIAL_CHANGES` and the constants after it only restates what the names say.

plugins/factory/scripts/trial.py:97: the comment above `TRIAL_CHANGES` and the constants after it only restates what the names say. Remove it.

Evidence: plugins/factory/scripts/trial.py:97
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F6. [nit] [correctness] `share = c["rework"] / c["kept"]` divides by every `KEPT` line of the round, other reviewers' included, so a reviewer's `rework_usd` is diluted by the docs and tests reviewers' kept changes.

plugins/factory/scripts/trial.py:1006: `share = c["rework"] / c["kept"]` divides by every `KEPT` line of the round, other reviewers' included, so a reviewer's `rework_usd` is diluted by the docs and tests reviewers' kept changes. This is probably what R16 means by "split by kept finding", but the report doesn't say so. Say it there, or count `code` kept only.

Evidence: plugins/factory/scripts/trial.py:1006
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code
