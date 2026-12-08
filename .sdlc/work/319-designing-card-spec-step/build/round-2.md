All four kept changes and the nit are fixed. A revision now reads as running, an upgraded run's card reads as before this change, and a `spec` card's next step no longer says `/sdlc:spec`. The board, modules and seed test files pass (585 passed, 54 skipped), and lint and format are clean. I did not run the full gate; the factory runs it next. Nothing is committed.

**Kept changes**
- **code, board.py:670 (a revision read as waiting):** `spec_running()` now also counts a revision as running. That is when `decisions.md` holds a `(person, revise)` line, is newer than `runs/spec-draft.md`, and is younger than `AGENT_TIMEOUT`; the time counts from `decisions.md`'s last-modified time. Case `022-spec-revising` now uses the real shape: one session id with its cost row, and the revise line written after the draft. I saw it fail first, reading `paused`. Two new cases show the card goes back to waiting: `027-spec-revised` (the revised draft came back after the line) and `028-spec-revise-stale` (the line is older than `AGENT_TIMEOUT`).
- **code, board.py:586 (upgraded run's track replaced):** `_spec_progress()` now returns None whenever `runs/step.md` exists. `test_an_upgraded_runs_spec_keeps_its_paused_track` sets up `STEP: spec` at `plan` with a scaffold spec. It checks that adding a spec-writer session, running or with its draft in, leaves the card's track exactly as it was without one. I saw it fail first.
  - I used `after="review"` in that test, as 112's own test does. With the reviewer's `AFTER: upgrade` the card shows no track at all, even before this change, so the comparison would prove nothing.
- **behaviour, factory_records.py:503:** the same fault as the first code item, fixed by the same change. The test now uses the files a resumed session really leaves.
- **ux, board.py:995 (`next: /sdlc:spec` on a spec card):** `next_action()` gives a `spec` track its own step. Running: "the factory is drafting its spec: wait for it, or /sdlc-factory:spec NNN if its session ended". Waiting: "answer the spec draft's question in the session running /sdlc-factory:spec NNN (rerun it if that session ended)". Both are added to `PRECEDENCE`, just below "factory building", so the two-states test covers every pair. The new test checks the text on real cards too.

**Nit:** `seed_draft()` now calls `spec_running()` instead of repeating the rule, and still reports a sessions or costs file that won't read as a problem. A seed being revised therefore also reads as running, as a change does. The seed tests pass.

`plan.md` is updated with the revise rule, the `runs/step.md` guard, the next step and the new tests. Nothing is left in `notes.md`, and there are no decisions to raise.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest tests/test_board.py::test_an_upgraded_runs_spec_keeps_its_paused_track tests/test_board.py::test_a_designing_card_shows_its_spec_step -q
$ uv run --group dev ruff check scripts/board.py scripts/factory_records.py tests/test_board.py && uv run --group dev ruff format --check scripts/board.py scripts/factory_records.py tests/test_board.py
$ uv run --group dev pytest -q -n 4 tests/test_board.py tests/test_modules.py tests/test_factory_seed.py
