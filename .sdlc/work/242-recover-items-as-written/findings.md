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

## F1. [nit] [correctness] `recover_unread()` re-reads and re-parses `decision.md` on every call, and `land_signals()` already parses it once for `read_proposals()`.

plugins/factory/scripts/landing.py:325: `recover_unread()` re-reads and re-parses `decision.md` on every call, and `land_signals()` already parses it once for `read_proposals()`. Calling `read_recover()` once there would do both

Evidence: plugins/factory/scripts/landing.py:325
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] brace expansion in `recover_subjects()` has no cap; a subject with many `{a,b}` groups grows exponentially; return None past a fixed count so the refusal quotes it

plugins/factory/scripts/landing.py:384: brace expansion in `recover_subjects()` has no cap; a subject with many `{a,b}` groups grows exponentially; return None past a fixed count so the refusal quotes it

Evidence: plugins/factory/scripts/landing.py:384
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F3. [nit] [correctness] the steps fixture and the refusal test have no case for a `- RECOVER:` item whose steps are indented less than the line itself (a dedent edge).

tests/test_land.py: the steps fixture and the refusal test have no case for a `- RECOVER:` item whose steps are indented less than the line itself (a dedent edge). The reader would end the item there.

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] it could add that an item whose subject covers no touched path also leaves the change for `/sdlc:ship`.

`plugins/factory/README.md:138`: it could add that an item whose subject covers no touched path also leaves the change for `/sdlc:ship`. This is the new refusal. `{docs S low}`

Evidence: plugins/factory/README.md:138
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
