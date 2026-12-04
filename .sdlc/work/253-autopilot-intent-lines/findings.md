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
> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.

Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [contract] `intent_serves()` calls `GOAL_REF_RE.fullmatch(ref)` on each item of the goal's `serves` without checking it's a string.

plugins/factory/scripts/autopilot.py:1150: `intent_serves()` calls `GOAL_REF_RE.fullmatch(ref)` on each item of the goal's `serves` without checking it's a string. A hand-edited state file holding a number there would raise `TypeError` and end the wave instead of falling back to `none`. Fix: skip any item that isn't a `str`.

Evidence: plugins/factory/scripts/autopilot.py:1150
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F2. [nit] [correctness] no test of `open_wave()` passing the direction through to `open_seed()` when the wave is empty or the status can't be read.

tests/test_autopilot.py: no test of `open_wave()` passing the direction through to `open_seed()` when the wave is empty or the status can't be read. The loop test covers only the happy path

Evidence: tests/test_autopilot.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [context] it names `status --json`'s `direction` as the goal source but not the new `outcomes`.

`plugins/factory/README.md:653`: it names `status --json`'s `direction` as the goal source but not the new `outcomes`. Line 634 says the outcomes come from the goal, which is enough.

Evidence: plugins/factory/README.md:653
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
