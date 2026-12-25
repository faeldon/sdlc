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

## F1. [nit] [correctness] plugins/factory/scripts/landing.py (`pr_refusals`): `factory.worktrees(root)` is called twice in one expression to find the main checkout.

plugins/factory/scripts/landing.py (`pr_refusals`): `factory.worktrees(root)` is called twice in one expression to find the main checkout. The same expression repeats in `_pr_waiting`, `_pr_propose` and `_land_close_step`. A small `main_of(root)` helper would replace all of them.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the `proposing` and R17 guards have no test that fails when they are broken (see D2/D3).

tests/test_land_pr.py: the `proposing` and R17 guards have no test that fails when they are broken (see D2/D3). Either add one that does, or drop the guards.

Evidence: tests/test_land_pr.py
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] `closed_on_base()` trusts a commit subject alone; also check the `Close` commit's trailers or its parent shape against `proposed.commits`

plugins/factory/scripts/landing.py:3600: `closed_on_base()` trusts a commit subject alone; also check the `Close` commit's trailers or its parent shape against `proposed.commits`

Evidence: plugins/factory/scripts/landing.py:3600
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F4. [nit] [contract] a resumed proposal falls through to `close --approved` on `stale` without knowing why it is stale; stop for `/sdlc:close` unless the stale is close's own unfinished push

plugins/factory/scripts/landing.py:3530: a resumed proposal falls through to `close --approved` on `stale` without knowing why it is stale; stop for `/sdlc:close` unless the stale is close's own unfinished push

Evidence: plugins/factory/scripts/landing.py:3530
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F5. [nit] [context] the `train.py` row says "it commits nothing".

docs/CONTRIBUTING.md:460: the `train.py` row says "it commits nothing". The train now also proposes, so it may be worth adding "proposes where `land` is `"pr"`". It still commits nothing, so the line stays true.

Evidence: docs/CONTRIBUTING.md:460
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [context] the `proposed change` entry covers only a change shipped by hand.

docs/FEATURES.md:59: the `proposed change` entry covers only a change shipped by hand. It could mention that a factory train now proposes too.

Evidence: docs/FEATURES.md:59
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
