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

Skill evals: ran, 2 of 3; failed: ship; passed on rerun: ship-open-finding; run: .sdlc/reports/cases-2026-12-24-2
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] the docstring "`breaking` for the `major` one from before 546 says" is hard to parse; say "a `major` line from before 546 reads as `breaking`"

plugins/factory/scripts/landing.py:264: the docstring "`breaking` for the `major` one from before 546 says" is hard to parse; say "a `major` line from before 546 reads as `breaking`"

Evidence: plugins/factory/scripts/landing.py:264
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [important] [correctness] the new test was inserted between `@pytest.mark.portable` and `def test_release_one_unit`.

tests/test_release_units.py:447: the new test was inserted between `@pytest.mark.portable` and `def test_release_one_unit`. The mark now belongs to the new test, and `test_release_one_unit` no longer runs in CI's Windows job (`pytest -q -m portable` on it reports `1 deselected`). Give each of the two tests its own `@pytest.mark.portable`.

Evidence: tests/test_release_units.py:447
Class: test review, round 1
Disposition: fixed
By: test

## F3. [important] [correctness] R18 narrows a reader of agent-written specs, but it is tested only on an invented spec.

tests/test_metrics.py:2384: R18 narrows a reader of agent-written specs, but it is tested only on an invented spec. Add a case copied from a real one, `.sdlc/work/048-architecture-indicators/spec.md` at `598fcc26f`. There, plain item 5 wraps as `... Size (R2) and growth (R6,` / `   R7) stay on the retrospective's window.` inside a plain-numbered list. Keep its neighbouring items, and assert that every item is read as `R<n>` and that the `R7)` line stays in item 5's text. Mark the R18 tests `@pytest.mark.portable`, as the spec asks of new tests of pure functions.

Evidence: tests/test_metrics.py:2384
Class: test review, round 1
Disposition: fixed
By: test

## F4. [nit] [correctness] no case has a marked or unindented `R<n>` item after a numbered one, so dropping the `REQ_WRAPPED_RE` half of the new condition would likely go unnoticed

tests/test_metrics.py:2379: no case has a marked or unindented `R<n>` item after a numbered one, so dropping the `REQ_WRAPPED_RE` half of the new condition would likely go unnoticed

Evidence: tests/test_metrics.py:2379
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [correctness] the first `shown = _check(root, capsys)` is overwritten before it is read

tests/test_release_pull_request.py:839: the first `shown = _check(root, capsys)` is overwritten before it is read

Evidence: tests/test_release_pull_request.py:839
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [pre-existing] [context] it says `sdlc.py ship` deletes a fixed bug's register entry with the fix.

docs/REFERENCE.md:1027: it says `sdlc.py ship` deletes a fixed bug's register entry with the fix. Ship edits nothing in the register and only reports "close retires bug …"; `/sdlc:close` deletes the entry in the `Close` commit, as REFERENCE.md:976-982 already says. The edit is to replace "`sdlc.py ship` deletes it with the fix, and `/sdlc:close` writes" with "`/sdlc:close` deletes it in the `Close` commit and writes".

Evidence: docs/REFERENCE.md:1027
Class: docs review, round 1
Disposition: recorded
By: docs
