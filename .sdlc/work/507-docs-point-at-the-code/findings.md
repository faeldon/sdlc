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

## F1. [nit] [correctness] The new README text keeps the old paragraph's bare line numbers (`309, 374`, `359, 366`, `425`, `435`, `463`, `434`, `254`, `308`).

plugins/factory/README.md:1675: The new README text keeps the old paragraph's bare line numbers (`309, 374`, `359, 366`, `425`, `435`, `463`, `434`, `254`, `308`). These are change numbers, but they read as line numbers, and they are now part of a section that people will read as a host would. Spell them as `(change 309)` or drop them.

Evidence: plugins/factory/README.md:1675
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `_fields` reads only spans of lowercase letters, so a future cause name with an underscore or a digit would be silently missed by the R7 test

tests/test_metrics.py:2800: `_fields` reads only spans of lowercase letters, so a future cause name with an underscore or a digit would be silently missed by the R7 test

Evidence: tests/test_metrics.py:2800
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [context] the new section keeps bare change-number tags such as `(309, 374)` and `(435)`.

plugins/factory/README.md:1665: the new section keeps bare change-number tags such as `(309, 374)` and `(435)`. They were copied over from `AGENTS.md`, so they are only change numbers, not a doc issue.

Evidence: plugins/factory/README.md:1665
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
