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

## F1. [nit] [correctness] "When another open line holds that rank, say which" sits only under *For a new line*, so a re-rank (`--rank S<n> <n>`) onto a taken rank isn't told to say so, though the spec's Step 1 asks for it whenever a rank is given

plugins/factory/skills/instruct/SKILL.md:78: "When another open line holds that rank, say which" sits only under *For a new line*, so a re-rank (`--rank S<n> <n>`) onto a taken rank isn't told to say so, though the spec's Step 1 asks for it whenever a rank is given

Evidence: plugins/factory/skills/instruct/SKILL.md:78
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] R13 says the skill is classed `outside`, but this only checks that a class is one of the three, so `inside` or `supervised` would pass; assert `SKILL_RUNS["sdlc-factory:instruct"] == "outside"`

tests/test_surface.py:481: R13 says the skill is classed `outside`, but this only checks that a class is one of the three, so `inside` or `supervised` would pass; assert `SKILL_RUNS["sdlc-factory:instruct"] == "outside"`

Evidence: tests/test_surface.py:481
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [correctness] R10's `instruct --…` pattern searches the raw text, so an inline form wrapped between `instruct` and its flag in a skill's prose would slip through; search the text with its whitespace collapsed

tests/test_skills.py:3178: R10's `instruct --…` pattern searches the raw text, so an inline form wrapped between `instruct` and its flag in a skill's prose would slip through; search the text with its whitespace collapsed

Evidence: tests/test_skills.py:3178
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] "a file whose part is none left empty" is hard to parse; "leaving empty any file whose part the line has none of" reads more clearly.

docs/REFERENCE.md:2691: "a file whose part is none left empty" is hard to parse; "leaving empty any file whose part the line has none of" reads more clearly.

Evidence: docs/REFERENCE.md:2691
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] this rewritten line says `instruct --set` re-ranks a line or gives it new how-to-check words, but omits the new name.

docs/FEATURES.md:83: this rewritten line says `instruct --set` re-ranks a line or gives it new how-to-check words, but omits the new name. The new skill entry at line 116 does list renaming. The omission predates this change.

Evidence: docs/FEATURES.md:83
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
