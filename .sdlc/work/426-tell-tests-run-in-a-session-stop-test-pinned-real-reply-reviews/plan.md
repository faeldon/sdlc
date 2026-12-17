---
id: 426
slug: tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews
kind: plan
created: 2026-12-17
updated: 2026-12-17
---

# 426 — The tell tests run inside an agent session, the stop's landed-commit half is pinned, and reviewers ask for real-reply tests of agent-text readers · plan

> Tier 1, written because the Approach touches more than a couple of files. No production code
> changes.

## Files to change

- `tests/conftest.py`: a named (not autouse) fixture, `as_the_person`, that unsets
  `SDLC_FACTORY_AGENT_SESSION` for the test that uses it.
- `tests/test_factory_edits.py`: every test that runs `tell` as the person uses it (the 378 and
  412 blocks, the `_tell` helper's callers).
- `tests/test_factory_decisions.py`: the three `tell` tests that act as the person use it too.
- `tests/test_factory_loop.py`: `test_a_direction_told_during_a_review_reads_as_direct_not_stop`
  (`_told`) uses it.
- `tests/test_factory_agent.py`: untouched; its refusal test sets the variable itself and still
  sees `tell` refuse (the intent's constraint).
- `tests/test_land.py`: a stop taken straight after `land`, with no `cmd_train(root)` between,
  beside 422's `test_a_stop_offers_no_undo_that_would_drop_a_landed_commit`.
- `plugins/factory/agents/reviewer-code.md`, `reviewer-test.md`: one clause each, in the
  correctness pass / *What to check*: a change adding or narrowing a reader of agent-written text
  needs tests from real replies, several shapes each, and every refusal it adds says how to fix
  the reply in one mend.
- `.sdlc/work/426-…/checks.md` (new): the clause in both briefs is pinned as an acceptance check,
  not a suite test, since only a revert could fail it (the builder's rule; the intent's "pinned
  with the others" is followed into `checks.md`).

The intent named only `test_factory_edits.py`; running the `tell` tests inside this session showed
`test_factory_decisions.py` and `test_factory_loop.py` fail the same way, so they're in scope.

## Work order

1. Fixture and the `tell` tests: run them in this session (where the variable is set) and see them
   fail on `tell`'s refusal; add the fixture and apply it; they pass, and the refusal test in
   `test_factory_agent.py` still passes.
2. The stop test: write it; check it passes, then that deleting either half of `committed` in
   `_train_stop()` fails it (or 422's), restoring the code after. As built: deleting the
   `_landing_commit()` half fails the new test (422's still passes). Deleting the `pre` half
   fails no test, and can't in any real state: a change with `pre` set is put back to `pre`
   (`_back_to()`), its landing commit, so `_landing_commit()` already holds. Pinning it would need
   a train state the code never writes, so it is left unpinned (a `[default]` in the report) and
   its removal is filed in `notes.md`.
3. The briefs' clause and its `checks.md` section; run the check.

## Tests

- Outcome 1: the `tell` tests named above, run with `SDLC_FACTORY_AGENT_SESSION=1` set (this
  session); `test_factory_agent.py`'s refusal test still green.
- Outcome 2: `test_a_stop_straight_after_land_offers_no_undo` in `tests/test_land.py`.
- Outcome 3: `checks.md`'s section grepping both briefs.

## Rollback

`git revert` covers it all: tests, two agent briefs and a check; nothing is written outside the
repo.
