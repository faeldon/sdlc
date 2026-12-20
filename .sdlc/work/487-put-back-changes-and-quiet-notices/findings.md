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

## F1. [nit] [correctness] the diff adds a stray blank line after `LANDED = "Sdlc-Landed"` that has nothing to do with this change.

plugins/factory/scripts/factory.py:12664: the diff adds a stray blank line after `LANDED = "Sdlc-Landed"` that has nothing to do with this change.

Evidence: plugins/factory/scripts/factory.py:12664
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] D1/D2 and D3/D4 repeat the same default and finding, so the ledger holds the same question twice.

.sdlc/work/487-put-back-changes-and-quiet-notices/decisions.md: D1/D2 and D3/D4 repeat the same default and finding, so the ledger holds the same question twice.

Evidence: .sdlc/work/487-put-back-changes-and-quiet-notices/decisions.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] a stray blank line was added after `LANDED = "Sdlc-Landed"`, unrelated to the change

plugins/factory/scripts/factory.py:12664: a stray blank line was added after `LANDED = "Sdlc-Landed"`, unrelated to the change

Evidence: plugins/factory/scripts/factory.py:12664
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [correctness] the Tests section names `test_status_names_land_for_a_put_back_change` and `test_board_names_land_for_a_put_back_change`.

.sdlc/work/487-put-back-changes-and-quiet-notices/plan.md:50: the Tests section names `test_status_names_land_for_a_put_back_change` and `test_board_names_land_for_a_put_back_change`. The built test is one, `test_a_put_back_change_names_the_factory_s_landing`

Evidence: .sdlc/work/487-put-back-changes-and-quiet-notices/plan.md:50
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [context] plugins/factory/scripts/factory.py:~12664: the diff adds a stray blank line before `FRESH_SKIPPED`.

plugins/factory/scripts/factory.py:~12664: the diff adds a stray blank line before `FRESH_SKIPPED`. It isn't a doc issue. {code cost-S value-low}

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
