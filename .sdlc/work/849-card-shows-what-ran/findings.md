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

## F1. [nit] [correctness] scripts/board.html:~915: `landRow()` splices a live cell for `patching` too, and `gate` is then kept only through the `patching ||` filter.

scripts/board.html:~915: `landRow()` splices a live cell for `patching` too, and `gate` is then kept only through the `patching ||` filter. The spec says `patching` leaves the gate cell as recorded. The logic works, but one comment saying so would make it easier to follow {docs S low}.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F2. [nit] [correctness] scripts/board.html:~895: `gateCell()`'s long doc comment re-describes what the code shows.

scripts/board.html:~895: `gateCell()`'s long doc comment re-describes what the code shows. A pointer to R5/R6 would be enough {style S low}.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F3. [nit] [context] docs/REFERENCE.md:~2150: the board's card paragraph is now one very long run of prose.

docs/REFERENCE.md:~2150: the board's card paragraph is now one very long run of prose. Splitting it into a short list would be easier to read {docs S low}.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
