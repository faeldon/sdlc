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

## F1. [nit] [correctness] `ran and wall > 0` — `wall > 0` is nearly always true, so it only guards the division by `wall` (the `cores` calculation).

plugins/factory/scripts/machine_pool.py:340: `ran and wall > 0` — `wall > 0` is nearly always true, so it only guards the division by `wall` (the `cores` calculation). A one-word comment saying so would help.

Evidence: plugins/factory/scripts/machine_pool.py:340
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the tests build `accept_ran` inputs by hand.

tests/test_machine.py: the tests build `accept_ran` inputs by hand. They don't use a real `sdlc.py accept` JSON, which this change reads. The shape matches `cmd_accept`'s output, so I'm not asking for a change.

Evidence: tests/test_machine.py
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [context] "(so does a shorter `accept` or `precheck` whose every check ran and gave an exit)" leaves out that a check held as not read-only, skipped or timed out doesn't count.

docs/REFERENCE.md:620: "(so does a shorter `accept` or `precheck` whose every check ran and gave an exit)" leaves out that a check held as not read-only, skipped or timed out doesn't count. A reader could take "ran" to cover those. Adding "none skipped or timed out" would settle it.

Evidence: docs/REFERENCE.md:620
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] the sentence is long and breaks mid-clause after "A step whose step and level have".

plugins/factory/README.md:462: the sentence is long and breaks mid-clause after "A step whose step and level have". Rewrapping it would help.

Evidence: plugins/factory/README.md:462
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
