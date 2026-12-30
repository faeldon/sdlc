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

## F1. [nit] [correctness] the added sentence runs past the line width the surrounding text keeps.

docs/REFERENCE.md:3549: the added sentence runs past the line width the surrounding text keeps. The `seed_agent=` sentence at 3783 does the same.

Evidence: docs/REFERENCE.md:3549
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the agents' transcript fixtures use invented entries.

tests/test_metrics.py:1348: the agents' transcript fixtures use invented entries. A reply copied from a real workflow agent's transcript would pin their shape better.

Evidence: tests/test_metrics.py:1348
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [context] the added sentence runs past the file's ~100-column wrap

docs/REFERENCE.md:3549-3551: the added sentence runs past the file's ~100-column wrap

Evidence: docs/REFERENCE.md:3549-3551
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] the inserted `seed_agent=` sentence leaves "The factory carries each row into…" as a long line, so the paragraph needs a re-wrap

docs/REFERENCE.md:3783-3785: the inserted `seed_agent=` sentence leaves "The factory carries each row into…" as a long line, so the paragraph needs a re-wrap

Evidence: docs/REFERENCE.md:3783-3785
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
