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

## F1. [nit] [correctness] `pull` is read twice with `(pull or {})` in the refusal loop.

plugins/factory/scripts/landing.py:1394: `pull` is read twice with `(pull or {})` in the refusal loop. A single local would read more clearly.

Evidence: plugins/factory/scripts/landing.py:1394
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the R2 `ALLOW_RULES` assertion looks for the string `" pull-base "`, so a rule worded differently would pass it.

tests/test_base_pull.py:455: the R2 `ALLOW_RULES` assertion looks for the string `" pull-base "`, so a rule worded differently would pass it. Match on the command token instead.

Evidence: tests/test_base_pull.py:455
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [correctness] R5 names `test_a_local_train_runs_close_alone`, but that test spies only after begin.

tests/test_land_pr.py:578: R5 names `test_a_local_train_runs_close_alone`, but that test spies only after begin. The new `test_a_local_begin_runs_no_pull` is what actually proves R5.

Evidence: tests/test_land_pr.py:578
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the survey `--paths` sentence runs past the file's wrapping width.

docs/REFERENCE.md:3403: the survey `--paths` sentence runs past the file's wrapping width. Rewrap it.

Evidence: docs/REFERENCE.md:3403
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the `pull-base` clause makes that line far longer than its neighbours.

plugins/factory/README.md:2080: the `pull-base` clause makes that line far longer than its neighbours. Rewrap it.

Evidence: plugins/factory/README.md:2080
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [context] the `pull` sentence is one long line.

plugins/factory/skills/land/SKILL.md:244: the `pull` sentence is one long line. Rewrap it.

Evidence: plugins/factory/skills/land/SKILL.md:244
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
