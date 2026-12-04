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

## F1. [nit] [correctness] `state.get("answered") or state` is the source of `reviewers` for the "told" reviewer.

`plugins/factory/scripts/factory.py:6368`: `state.get("answered") or state` is the source of `reviewers` for the "told" reviewer. A test covering the narrowed "answered" round would pin which reviewer list applies.

Evidence: plugins/factory/scripts/factory.py:6368
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `version_mismatches()` has a comment about `round-10` sorting before `round-2`, but no test uses two-digit rounds, so removing that guard wouldn't fail anything.

tests/test_factory_decisions.py: `version_mismatches()` has a comment about `round-10` sorting before `round-2`, but no test uses two-digit rounds, so removing that guard wouldn't fail anything. Add a case with `round-2.md` and `round-10.md`

Evidence: tests/test_factory_decisions.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [correctness] `_task_prompt()`'s review branch picks reviewers from `(state.get("answered") or state)["reviewers"]`.

tests/test_prompts.py: `_task_prompt()`'s review branch picks reviewers from `(state.get("answered") or state)["reviewers"]`. The "answered" state path is never exercised in a test, so a reviewer could be told twice or not at all in that state without a test failing

Evidence: tests/test_prompts.py
Class: test review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: test

## F4. [nit] [context] the new sentence is long, and it covers recording, the builder prompt and the reviewer in one run.

plugins/factory/README.md:392: the new sentence is long, and it covers recording, the builder prompt and the reviewer in one run.

Evidence: plugins/factory/README.md:392
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [correctness] no test uses two-digit rounds, so the `round-10` before `round-2` sort guard in `version_mismatches()` could be removed without a failure.

tests/test_factory_decisions.py: no test uses two-digit rounds, so the `round-10` before `round-2` sort guard in `version_mismatches()` could be removed without a failure. Add a case with `round-2.md` and `round-10.md`

Evidence: tests/test_factory_decisions.py
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F6. [nit] [correctness] the `(state.get("answered") or state)["reviewers"]` path in `_task_prompt()`'s review branch is never exercised, so a reviewer could be told twice or not at all in that state unnoticed

tests/test_prompts.py: the `(state.get("answered") or state)["reviewers"]` path in `_task_prompt()`'s review branch is never exercised, so a reviewer could be told twice or not at all in that state unnoticed

Evidence: tests/test_prompts.py
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test
