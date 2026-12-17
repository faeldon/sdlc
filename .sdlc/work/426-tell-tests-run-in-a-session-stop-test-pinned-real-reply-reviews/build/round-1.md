## Report: 426, build round 1

All three parts are built and uncommitted, and no production code changed. Two places differ from the intent. Deleting the `pre` half of `committed` fails no test, and can't be made to (a default and a finding below). And the briefs' new clause is pinned in `checks.md`, not in the suite.

**Part 1: the `tell` tests now run inside an agent session.**
- `tests/conftest.py` has a new named fixture, `as_the_person`. It is not autouse. It unsets `SDLC_FACTORY_AGENT_SESSION` for the test that uses it.
- This session has the variable set to `1`, so the first run was a natural red. 10 tests failed on `tell`'s refusal.
- The intent named only `test_factory_edits.py`, but the same failure showed up in `test_factory_decisions.py` (3 tests) and `test_factory_loop.py` (1 test).
- I applied `@pytest.mark.usefixtures("as_the_person")` to all 11 tests that run `tell` as the person: 7 in edits, 3 in decisions, 1 in loop.
- `test_an_agent_session_is_marked_and_tell_refuses_inside_one` in `test_factory_agent.py` is untouched. It sets the variable itself and still sees the refusal.
- After the fix: 22 passed, with the variable still set.

**Part 2: a stop taken straight after `land`.**
- New test in `tests/test_land.py`: `test_a_stop_straight_after_land_offers_no_undo`. It runs `--stop` right after `land`, with no `cmd_train(root)` between. It asserts that `pre` is unset, that no `moved_undo` is offered, and that the work stays on the branch.
- I tried two mutations and restored the code each time; `git diff` on `scripts/` is empty now:
  - **`_landing_commit()` half deleted:** the new test fails and 422's still passes. That proves the nit.
  - **`pre` half deleted:** no train test fails. Whenever `pre` is set, `_put_back` resets the branch to `pre`, which is the landing commit, so `_landing_commit()` already returns true. Only a train state the code never writes could pin it.

**Part 3: the reviewer briefs.**
- `reviewer-code.md` (correctness pass) and `reviewer-test.md` (a new *What to check* bullet) now say: a change that adds or narrows a reader of agent-written text needs tests built from real replies, several shapes of each; and every refusal it adds must say how to fix the reply in one mend.
- The intent said to pin this in the suite next to the other brief checks. Only a revert could fail that wording, so I wrote it as a `checks.md` section instead, per the builder's acceptance rule. The check joins lines first, so a rewrap can't break it.
- `tests/test_skills.py`, `test_factory_docs.py` and `test_nothing_local.py` still pass: 567 passed.

**`plan.md`:** written first, since the change touches more than a couple of files. Later updated for the two extra test modules and the `pre` half.

**`notes.md`:** one open line: drop the redundant `pre` half of `committed` in a change that may touch production code.

I didn't run the whole suite myself; the gate does.

- DECISION: [default] Leave the `pre` half of `_train_stop()`'s `committed` unpinned? Going ahead with leaving it, and its removal is filed in `notes.md`.
  - OPTION: leave it unpinned — no test built on a state the code never writes; the intent's "either half" goes unmet for a half that is dead code
  - OPTION: pin it with a hand-written train state (`pre` set, tip not a landing commit) — meets the intent's wording; the test pins a state that can't happen
  - WHY: the intent rules out production changes here, and a test of an impossible state proves nothing
- FINDING: The intent's premise that deleting either half of `committed` in `_train_stop()` can fail a test doesn't hold for the `pre` half. It is redundant: when `pre` is set, the put-back resets to it, and it is the landing commit. A later change could simply delete it.
- UNTESTABLE: none

## Evidence

```
$ test "$SDLC_FACTORY_AGENT_SESSION" = 1 && uv run --group dev pytest -q -p no:randomly tests/test_factory_edits.py tests/test_factory_decisions.py::test_tell_appends_a_direction_and_removes_the_words_file tests/test_factory_decisions.py::test_tell_refuses_outside_build tests/test_factory_decisions.py::test_tell_ticks_an_open_finding_and_refuses_any_other_line tests/test_factory_loop.py::test_a_direction_told_during_a_review_reads_as_direct_not_stop tests/test_factory_agent.py::test_an_agent_session_is_marked_and_tell_refuses_inside_one
$ uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_a_stop_straight_after_land_offers_no_undo tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit
$ for f in plugins/factory/agents/reviewer-code.md plugins/factory/agents/reviewer-test.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'reader of agent-written text' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'built from real replies, several shapes of each' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'how to fix the reply in one mend' || exit 1; done
$ uv run --group dev ruff check tests/conftest.py tests/test_land.py tests/test_factory_edits.py tests/test_factory_decisions.py tests/test_factory_loop.py && uv run --group dev ruff format --check tests/conftest.py tests/test_land.py tests/test_factory_edits.py tests/test_factory_decisions.py tests/test_factory_loop.py
$ uv run --group dev pytest -q -p no:randomly tests/test_skills.py tests/test_factory_docs.py tests/test_nothing_local.py
$ git diff --quiet -- plugins/factory/scripts scripts && git status --short
```
