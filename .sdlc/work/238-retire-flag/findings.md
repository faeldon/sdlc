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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-04-1

## F1. [nit] [correctness] `RETIRE_WORDS` pins only the first half of the shared description wording, so the "no edit-or-retire / retire-or-retag question" tails can drift apart between the skills

tests/test_skills.py:353: `RETIRE_WORDS` pins only the first half of the shared description wording, so the "no edit-or-retire / retire-or-retag question" tails can drift apart between the skills

Evidence: tests/test_skills.py:353
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [context] the new sentence sits mid-paragraph, between the retire rules and the `sdlc.py bugs` listing.

docs/REFERENCE.md:565: the new sentence sits mid-paragraph, between the retire rules and the `sdlc.py bugs` listing. A short paragraph of its own would be easier to find.

Evidence: docs/REFERENCE.md:565
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F3. [nit] [correctness] the new argument-order paragraph has one line well past the wrap width, where the rest of the file wraps near 100 columns

skills/bug/SKILL.md:44: the new argument-order paragraph has one line well past the wrap width, where the rest of the file wraps near 100 columns

Evidence: skills/bug/SKILL.md:44
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code
