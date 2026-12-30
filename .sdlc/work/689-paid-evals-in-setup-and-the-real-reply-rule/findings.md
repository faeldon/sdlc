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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-30-4

## F1. [nit] [correctness] the added sentence left a long, unevenly wrapped line ("reuses its own earlier green build when a patch round's paths, …"), so the paragraph no longer wraps like its neighbours.

docs/REFERENCE.md:1038: the added sentence left a long, unevenly wrapped line ("reuses its own earlier green build when a patch round's paths, …"), so the paragraph no longer wraps like its neighbours. Rewrap it.

Evidence: docs/REFERENCE.md:1038
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the `split("- **")[0]` slice depends on the bullet being followed by another bold bullet.

tests/test_skills.py:1712: the `split("- **")[0]` slice depends on the bullet being followed by another bold bullet. It works today, but a bare slice error would hide a restructure.

Evidence: tests/test_skills.py:1712
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [context] the edit reflowed the paragraph unevenly.

docs/REFERENCE.md:1036-1038: the edit reflowed the paragraph unevenly. The line "reuses its own earlier green build when a patch round's paths, amended in, are all that changed since and touch no" runs long.

Evidence: docs/REFERENCE.md:1036-1038
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
