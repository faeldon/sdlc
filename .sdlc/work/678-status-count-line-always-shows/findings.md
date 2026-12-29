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

## F1. [nit] [correctness] the docstring still says the test covers "a theme only held…"; it doesn't mention the new `nits`-line assertion.

tests/test_next_up.py:1325: the docstring still says the test covers "a theme only held…"; it doesn't mention the new `nits`-line assertion.

Evidence: tests/test_next_up.py:1325
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [context] `docs {M?

docs/REFERENCE.md:1570: `docs {M? S low}`. The count line is never named as printed even when nothing else is put forward. Adding "whenever a seed is in progress" would make the 678 rule explicit, but nothing there is false today.

Evidence: docs/REFERENCE.md:1570
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
