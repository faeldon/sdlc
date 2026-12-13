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

## F1. [pre-existing] [context] lines 658-659, 680, 696, 706, 710, 752, 762, 816 and 1303 still call the change-folder and register audit `check` (`sdlc.py check`).

docs/REFERENCE.md:658: lines 658-659, 680, 696, 706, 710, 752, 762, 816 and 1303 still call the change-folder and register audit `check` (`sdlc.py check`). Line 577 says it was renamed to `sdlc.py vet` with no alias, so each of these should say `vet`. The `[commands] check` mentions elsewhere are correct and stay.

Evidence: docs/REFERENCE.md:658
Class: docs review, round 1
Disposition: recorded
By: docs

## F2. [nit] [context] the `- **none**:` tracker bullet is separated from the `github` and `command` bullets by the CI and upstream paragraphs; move it up after line 1214

docs/REFERENCE.md:1244: the `- **none**:` tracker bullet is separated from the `github` and `command` bullets by the CI and upstream paragraphs; move it up after line 1214

Evidence: docs/REFERENCE.md:1244
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
