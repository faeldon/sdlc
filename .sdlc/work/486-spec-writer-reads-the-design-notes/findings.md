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

## F1. [nit] [correctness] plugins/factory/skills/build/SKILL.md:~462: the "With `hold_only` there is no spec draft to revise…" line now runs past the wrapped width after the inserted notes sentence.

plugins/factory/skills/build/SKILL.md:~462: the "With `hold_only` there is no spec draft to revise…" line now runs past the wrapped width after the inserted notes sentence.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] plugins/factory/skills/build/SKILL.md:~480: the "before the yes, all in the seed folder, each deciding nothing.

plugins/factory/skills/build/SKILL.md:~480: the "before the yes, all in the seed folder, each deciding nothing. **A no** (…" line also overruns the wrapping.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] the R9 refusal test checks only the `refusals` text and that no `opened` file exists.

tests/test_factory_seed.py:2160: the R9 refusal test checks only the `refusals` text and that no `opened` file exists. It would not catch a `new` that ran and was then undone, but `_git_state` equality covers most of that

Evidence: tests/test_factory_seed.py:2160
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the new text cites the change number in prose (`486`).

AGENTS.md:128: the new text cites the change number in prose (`486`). This is a style point only. Other entries in this file cite line numbers the same way.

Evidence: AGENTS.md:128
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
