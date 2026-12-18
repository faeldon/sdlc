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

## F1. [nit] [contract] `_close_value()` lets Unicode format and separator characters through into the WAIT's text; escape categories Cf, Zl and Zp

plugins/factory/scripts/landing.py:956: `_close_value()` lets Unicode format and separator characters through into the WAIT's text; escape categories Cf, Zl and Zp

Evidence: plugins/factory/scripts/landing.py:956
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F2. [nit] [context] docs/REFERENCE.md:~981 (*status*, `■ Needs you`): the added sentence about open deploys leading the section describes behaviour `sdlc.py` already had (`deploys_of()`, line 13963), and this diff doesn't change it.

docs/REFERENCE.md:~981 (*status*, `■ Needs you`): the added sentence about open deploys leading the section describes behaviour `sdlc.py` already had (`deploys_of()`, line 13963), and this diff doesn't change it. It is true, but it belongs to the earlier deploy change, so it sits oddly in this one.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F3. [nit] [context] docs/REFERENCE.md:~986 (*status*, `■ Needs you`): the added sentence about open deploys leading the section describes behaviour `sdlc.py` already had (`deploys_of()`, line 13963), and this diff doesn't change it.

docs/REFERENCE.md:~986 (*status*, `■ Needs you`): the added sentence about open deploys leading the section describes behaviour `sdlc.py` already had (`deploys_of()`, line 13963), and this diff doesn't change it. It is true, but it belongs to the earlier deploy change, so it sits oddly in this one.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
