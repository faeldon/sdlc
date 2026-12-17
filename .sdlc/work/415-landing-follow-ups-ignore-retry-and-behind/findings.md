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

## F1. [nit] [correctness] a leftover `land-<n>.fixed` marker in `HEAD` skips the `_not_already_made()` check on a later `land-fix --commit` with nothing changed.

plugins/factory/scripts/landing.py:2693: a leftover `land-<n>.fixed` marker in `HEAD` skips the `_not_already_made()` check on a later `land-fix --commit` with nothing changed. This only happens within the same landing round `n`, and `_say_fixed()` is idempotent, so the harm is small. Clearing or ignoring the marker once both steps are done would close it.

Evidence: plugins/factory/scripts/landing.py:2693
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] begin moves branches before writing train state, so a crash between the two leaves moved branches and no record of them; record the undo first (see Medium)

plugins/factory/scripts/landing.py:3310: begin moves branches before writing train state, so a crash between the two leaves moved branches and no record of them; record the undo first (see Medium)

Evidence: plugins/factory/scripts/landing.py:3310
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F3. [nit] [correctness] the retry test stubs `_say_fixed` with a lambda that returns a refusal string, which models a failure but not a process death after the amend.

tests/test_land.py: the retry test stubs `_say_fixed` with a lambda that returns a refusal string, which models a failure but not a process death after the amend. The `.fixed` marker path is the same either way.

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] plugins/factory/README.md:~160: the `[land] behind` sentence now runs long and breaks mid-clause before "So is what your own `[land] probe` says".

plugins/factory/README.md:~160: the `[land] behind` sentence now runs long and breaks mid-clause before "So is what your own `[land] probe` says". A short split would read better.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
