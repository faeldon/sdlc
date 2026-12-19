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

## F1. [nit] [correctness] `ESCALATION_NEEDS` and `ESCALATION_ONLY` match `needs_of()`'s words by prefix.

scripts/board.py:700: `ESCALATION_NEEDS` and `ESCALATION_ONLY` match `needs_of()`'s words by prefix. If `needs_of()` rewords a need, the open-escalation row silently drops to "other". A test that feeds `needs_of()`'s real output through `yours()` would pin it.

Evidence: scripts/board.py:700
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [context] this line is about `/sdlc:status`'s `■ Needs you` section, which keeps its `needs you:` line.

docs/REFERENCE.md:987: this line is about `/sdlc:status`'s `■ Needs you` section, which keeps its `needs you:` line. The clause "which on the board leads the attention band" sits next to it and could be read as describing the board's cards. A clearer split would settle it.

Evidence: docs/REFERENCE.md:987
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
