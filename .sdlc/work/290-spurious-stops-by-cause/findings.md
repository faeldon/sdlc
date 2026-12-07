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

## F1. [nit] [correctness] `scripts/retro.py` `_stops_by`: the clause reads "by cause, a mend with two counted under each: …", where the spec's example reads `by cause: …`.

`scripts/retro.py` `_stops_by`: the clause reads "by cause, a mend with two counted under each: …", where the spec's example reads `by cause: …`. The wording is allowed, since R7 requires the line to say so, but it is a little clumsy.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `test_autonomy_text_names_stops_by_cause` asserts the line's wording, which the spec's example words differently ("by cause: …" against the code's "by cause, a mend with two counted under each: …").

tests/test_retro.py: `test_autonomy_text_names_stops_by_cause` asserts the line's wording, which the spec's example words differently ("by cause: …" against the code's "by cause, a mend with two counted under each: …"). Both are consistent with R7, so only the pinned text needs to stay in step

Evidence: tests/test_retro.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [context] the list of records `autonomy` is read from names `runs/mended` but not the new `runs/mend-causes`.

docs/REFERENCE.md:1492: the list of records `autonomy` is read from names `runs/mended` but not the new `runs/mend-causes`. The by-cause paragraph a few lines below names it, so the reader can still find it.

Evidence: docs/REFERENCE.md:1492
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] the `spurious_stops` sentence now runs about 180 characters over the wrap that the lines around it keep.

docs/REFERENCE.md:1507: the `spurious_stops` sentence now runs about 180 characters over the wrap that the lines around it keep.

Evidence: docs/REFERENCE.md:1507
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
