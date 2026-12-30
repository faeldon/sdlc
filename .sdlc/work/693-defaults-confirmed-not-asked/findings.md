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

## F1. [nit] [correctness] use the spec's wording, or note in the docstring that an overturned call is built only by a done patch round

`run_records.py:1556`: use the spec's wording, or note in the docstring that an overturned call is built only by a done patch round

Evidence: run_records.py:1556
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] a carried default that supersedes a reviewer's is shown at landing without naming the reviewer it replaced, so a security origin is lost from the person's view

plugins/factory/scripts/landing.py:760: a carried default that supersedes a reviewer's is shown at landing without naming the reviewer it replaced, so a security origin is lost from the person's view

Evidence: plugins/factory/scripts/landing.py:760
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F3. [nit] [context] "has `count` and `rate` null and its `unmeasured` set, never zero, and is in `unmeasured`" says the same thing twice; "and is in `unmeasured`" can go.

docs/REFERENCE.md:3125: "has `count` and `rate` null and its `unmeasured` set, never zero, and is in `unmeasured`" says the same thing twice; "and is in `unmeasured`" can go.

Evidence: docs/REFERENCE.md:3125
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] the added text runs the line far past the file's wrap width, so rewrap the paragraph.

plugins/factory/README.md:1084: the added text runs the line far past the file's wrap width, so rewrap the paragraph.

Evidence: plugins/factory/README.md:1084
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
