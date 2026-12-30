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

## F1. [nit] [correctness] `_ungated(main, state["base"])` in the train summary leaves out the `state` argument that `_train_reading` passes (line 1196).

plugins/factory/scripts/train.py:4063: `_ungated(main, state["base"])` in the train summary leaves out the `state` argument that `_train_reading` passes (line 1196). A `--way direct` train on a base that names `pr_checks` would then report as gated here but not there. Pass `state`.

Evidence: plugins/factory/scripts/train.py:4063
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `gate_kind()` still calls `covers(g)` without `pr_gated`.

plugins/factory/scripts/landing.py:4457: `gate_kind()` still calls `covers(g)` without `pr_gated`. The early `pr` return above it makes this safe now, but the call would silently disagree with the other callers if that return moved.

Evidence: plugins/factory/scripts/landing.py:4457
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] the `pr_checks` section should tell a host to pin each required check's source in the ruleset and to list `.github/workflows/` as `[review] sensitive`, since the PR's own workflow runs the gate

docs/REFERENCE.md:576: the `pr_checks` section should tell a host to pin each required check's source in the ruleset and to list `.github/workflows/` as `[review] sensitive`, since the PR's own workflow runs the gate

Evidence: docs/REFERENCE.md:576
Class: security review, round 1
Disposition: recorded
Theme: docs
Cost: S
Value: med
By: security

## F4. [nit] [correctness] R8 says the FAIL attempt names each failing check's conclusion and link.

`.sdlc/work/708-pr-landing-remote-check-is-the-gate/build/round-1.md`: R8 says the FAIL attempt names each failing check's conclusion and link. The builder wrote `lint: failing, <pr url>/checks`, and its own decision line flags that as a default. The test asserts only `"lint: failing, "`, so a missing link wouldn't be caught. Assert the URL, or have the arbiter confirm the spec's wording.

Evidence: .sdlc/work/708-pr-landing-remote-check-is-the-gate/build/round-1.md
Class: test review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: test

## F5. [nit] [correctness] the builder's notes say R7's `unknown` word on a merged pull request is tested only in the pure test.

`tests/test_land_pr.py`: the builder's notes say R7's `unknown` word on a merged pull request is tested only in the pure test. Adding `unknown` to the integration parametrization would close that gap.

Evidence: tests/test_land_pr.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [context] the added paragraph has one long line, `…the leak scan alone, and that each change is gated by…`, and the paragraph around it is wrapped at about 100 columns.

plugins/factory/skills/land/pr.md:26-30: the added paragraph has one long line, `…the leak scan alone, and that each change is gated by…`, and the paragraph around it is wrapped at about 100 columns. Rewrap it.

Evidence: plugins/factory/skills/land/pr.md:26-30
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [context] docs/REFERENCE.md:~3576: the `gate=` list is described in prose, and the metrics paragraph at ~3240 also lists `pr`.

docs/REFERENCE.md:~3576: the `gate=` list is described in prose, and the metrics paragraph at ~3240 also lists `pr`. Both agree, so this is only a reminder to keep the two lists in step.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
