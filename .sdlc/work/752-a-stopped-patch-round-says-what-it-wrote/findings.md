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

## F1. [nit] [correctness] `cost_rows()` still parses `runs/costs.jsonl` itself, so "parsed in one place" isn't fully met.

`plugins/factory/scripts/factory.py`: `cost_rows()` still parses `runs/costs.jsonl` itself, so "parsed in one place" isn't fully met. The builder raised this as D2. It could build on `parse_costs()["rows"]`

Evidence: plugins/factory/scripts/factory.py
Class: code review, round 1
Disposition: recorded
Theme: refactor
Cost: S
Value: med
By: code

## F2. [nit] [contract] the aside record is read with `errors="replace"`, while `read_snapshot_file()` just above reads strict UTF-8.

plugins/factory/scripts/landing.py:3573: the aside record is read with `errors="replace"`, while `read_snapshot_file()` just above reads strict UTF-8. Both readers are vouched, so either works, but one way of reading would be clearer

Evidence: plugins/factory/scripts/landing.py:3573
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F3. [nit] [correctness] the costs test stubs `parse_costs` and asserts the stubbed values come back.

tests/test_board.py:380: the costs test stubs `parse_costs` and asserts the stubbed values come back. That proves `cost()` and `costs_of()` call the shared parser, but not that each adds its own figure correctly. The older sum tests cover that, so no gap.

Evidence: tests/test_board.py:380
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] plugins/factory/README.md (the `done` row of the patch-steps table): the row's words "a stopped round leaves no snapshot" appear nowhere else I checked.

plugins/factory/README.md (the `done` row of the patch-steps table): the row's words "a stopped round leaves no snapshot" appear nowhere else I checked. I found no stale claim, but I didn't grep the whole README for "no snapshot".

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
