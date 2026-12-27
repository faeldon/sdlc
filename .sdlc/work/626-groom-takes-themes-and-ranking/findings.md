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

Skill evals: ran, 2 of 3; failed: idea; run: .sdlc/reports/cases-2026-12-27-3

## F1. [nit] [correctness] skills/idea/SKILL.md (the "no theme or priority" yes line): the `…that changes nothing, as "Groom register"?

skills/idea/SKILL.md (the "no theme or priority" yes line): the `…that changes nothing, as "Groom register"? (yes / edit a row / no)` text is a long single line. Wrapping it would help readers, but the text may need to stay literal for `GROOM_QUESTIONS`.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] tests/test_groom.py:~420: R12's `Set <bug> Theme:` check asserts the issue label and the entry field.

tests/test_groom.py:~420: R12's `Set <bug> Theme:` check asserts the issue label and the entry field. It doesn't assert the groom's commit trailer on the issues backend. This is covered elsewhere, so it adds nothing here.

Evidence: reviews/round-1/test.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [context] docs/REFERENCE.md:~1277: it says the groom proposes a theme for "every idea and bug with none, moved or not".

docs/REFERENCE.md:~1277: it says the groom proposes a theme for "every idea and bug with none, moved or not". `cmd_groom`'s `themeless` leaves out an entry an open change takes and one tagged `[building]`. The same sentence in README.md, docs/FEATURES.md and docs/PROCESS.md has the same gap. Adding "that isn't being built" would make it exact.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] docs/REFERENCE.md:~1283: the line about what a groom refuses to change is now one very long line.

docs/REFERENCE.md:~1283: the line about what a groom refuses to change is now one very long line. Rewrapping it would match the file's other paragraphs.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
