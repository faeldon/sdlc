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

## F1. [nit] [correctness] in `by_approval`, a link to a change older than the window counts as a link but not as a change.

scripts/retro.py:2240: in `by_approval`, a link to a change older than the window counts as a link but not as a change. D1 already says so, but the report doesn't, so a reader could misread the per-change figure. A one-line caption under the table would help.

Evidence: scripts/retro.py:2240
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [context] the rework sentence is long and nested inside a parenthesis.

docs/REFERENCE.md:1754-1758: the rework sentence is long and nested inside a parenthesis. A short sentence of its own would read better.

Evidence: docs/REFERENCE.md:1754-1758
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F3. [nit] [context] the horizon is written as "28 days".

docs/REFERENCE.md: the horizon is written as "28 days". SKILL.md says `horizon_days` instead. I didn't confirm that `ESCAPE_HORIZON_DAYS` is 28. A grep of the constant would settle it.

Evidence: docs/REFERENCE.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
