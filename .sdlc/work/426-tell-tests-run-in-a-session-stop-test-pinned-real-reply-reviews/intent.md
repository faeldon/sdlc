---
id: 426
slug: tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews
tier: 1
impact: patch
stage: shipped
created: 2026-12-17
opened: 2026-12-17T14:30Z
updated: 2026-12-17
shipped: 2026-12-17
idea: 2026-12-10-5
depends_on:
serves: [O3]
origin: self
---

# 426 — The tell tests run inside an agent session, the stop's landed-commit half is pinned, and reviewers ask for real-reply tests of agent-text readers

## Problem

Three small test gaps, each left by a recent change:

- **The `tell` tests fail inside an agent session (nit 2026-12-17-18).** `tests/test_factory_edits.py`'s
  `tell` tests (around lines 378 and 412) fail when the suite runs inside a factory agent's session,
  which has `SDLC_FACTORY_AGENT_SESSION` set (`AGENT_SESSION_ENV`, `plugins/factory/scripts/factory.py`
  ~4780), so `tell` refuses as it should for an agent. They pass with it unset, so a builder can't
  run them as they are, and 421's builder had to note it rather than run them.
- **Half of `_train_stop()`'s `committed` test is unpinned (nit 2026-12-17-19).** 422's
  `test_a_stop_offers_no_undo_that_would_drop_a_landed_commit` (`tests/test_land.py` ~4652) runs
  `cmd_train(root)` between `land` and `--stop`, which sets `mine["pre"]`, so deleting the
  `or _landing_commit(tree, name) is not None` half of `committed` would still pass it.
- **Readers of agent-written text get tests from invented replies (2026-12-10-5).** A change that
  adds or narrows a reader of agent-written text (evidence, a decision's lines, a draft's split)
  is often tested on replies the builder wrote, not real ones, and a refusal it adds may not say
  how to fix the reply in one mend; 328 left a reviewer-prompt rule for it undone. The code and
  test reviewers' briefs don't ask for it.

## Outcome

- A fixture in `tests/conftest.py` (or the test module) unsets `SDLC_FACTORY_AGENT_SESSION` for
  the tests that exercise `tell` as the person, so they pass with it set in the environment; a
  test that checks `tell` refuses inside an agent session still sets it itself and still passes.
- `tests/test_land.py` gains a stop taken straight after `land`, before any `cmd_train(root)`,
  asserting no `moved_undo`, so deleting either half of `committed` in `_train_stop()` fails a
  test.
- `plugins/factory/agents/reviewer-code.md` and `reviewer-test.md` say that a change adding or
  narrowing a reader of agent-written text needs tests built from real replies, several shapes
  each, and that every refusal it adds says how to fix the reply in one mend; the clause is pinned
  where the briefs' shared wording is pinned.
- `./check.sh` passes.
- **Moves O3:** fewer stops from a reply a reader misjudges, and a builder that can run the whole
  suite from inside its own session.

## Affected

- **Area:** the test suite and two reviewer briefs.
- **Files & components:** `tests/conftest.py`, `tests/test_factory_edits.py`, `tests/test_land.py`,
  `plugins/factory/agents/reviewer-code.md`, `plugins/factory/agents/reviewer-test.md`, and the test
  that pins the briefs' wording.
- **Downstream:** factory builders running the suite; every future review of a change to an
  agent-text reader.
- **Contracts:** no production code changes; `AGENT_SESSION_ENV`'s refusal in `tell` stays as it is.

## Constraints

- The fixture never hides the refusal: a test of `tell` inside an agent session still sees it.

## Open questions

- None.

## Approach

Add an autouse-free fixture that `monkeypatch.delenv`s `SDLC_FACTORY_AGENT_SESSION` and apply it
to the `tell` tests that act as the person; add the post-`land` stop test beside 422's; add the
one clause to both reviewer briefs and pin it with the others.

Nits taken in: 2026-12-17-18, 2026-12-17-19.
