301 is built and left uncommitted. Two kinds of reply that used to stop the build loop with a `rerun` (which just re-read the same file and stopped again) now go through the same mend, then reask, then hand-off steps as lines that disagree:

- a reviewer reply with no `VERDICT:` line at all;
- an approver reply with no `DECISION:` line, including 300's case where `DECISION: READY` came after a sentence on the same line.

All 7 touched test files pass (1147 tests). One full gate run earlier had 2 failures; I fixed both and reran their files, but didn't rerun the whole suite. The script's gate does that next.

**Plan.** Tier 1, but the work touches more than a couple of files, so I wrote `plan.md`. It now also lists the three existing tests that pinned the old `rerun` behaviour.

**Slices**
1. **Reviewer with no verdict.** New helpers in `factory.py`, next to `preamble()`, which is unchanged:
   - `unanswered()`: the reply file exists but has no line the script reads as an answer. A missing file is still `missing`.
   - `verdict_unread()`: lines that disagree, or no line at all.
   - `verdict_told()`: picks the mend wording.

   `run_state.loop_state()` and `verdict_mend()` now use `verdict_unread()`, so the mend resumes the reviewer's own session. The mend and reask prompts say what the script found.
2. **Approver with no decision.** `loop_state()` sends the approver to mend when `decision_preamble()` or `unanswered(decision.md)` is true. `decision_preamble()` is unchanged. The approver's mend prompt picks the new `no-decision` wording.
3. **Prompts.** Two new parts in `prompts/mend.md`, `no-verdict` and `no-decision`, declared in `PROMPT_PARTS`, with recorded copies in `tests/prompts/`.

The mend is still recorded under the existing causes (`verdict-lines`, `decision-lines`), so the retrospective counts it. I updated the descriptions in `cmd_verdicts`, the factory README, the build skill and AGENTS.md, and rewrapped one AGENTS.md paragraph to 100 columns.

**Tests added**
- `test_a_reviewer_s_missing_verdict_is_mended_then_reasked_then_handed` and `test_an_approver_s_late_decision_is_mended_then_reasked_then_handed`, through a shared `_ladder` helper. Each checks: `mend` with a resumed session and the new wording; `runs/mend-causes` records the cause; `reask` runs in a fresh session with the same wording; then `hand`. Both failed before the fix with `rerun`, as expected.
- Golden prompt cases `mend-no-verdict` and `mend-no-decision`.

**Existing tests changed.** Three tests asserted `rerun` for exactly these replies; they now assert `mend`:
- `test_an_approver_s_disagreeing_decisions_are_mended_by_the_approver`
- `test_a_verdict_after_prose_is_read`
- `test_a_second_reply_never_replaces_the_verdict`

`test_a_stop_names_its_way` now uses a `VERDICT: CHANGES` with no `- CHANGE:` line as its "anything else is `rerun`" example, since a verdict-less reply now mends.

**Left in `notes.md`:** the landing (`landing.land_verdict()`) still mends only disagreeing verdict lines. A landing reply with no verdict still stops, and `test_a_landing_verdict_that_disagrees_is_mended` pins that. The intent only names the build loop, so I left it alone.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_factory_agent.py tests/test_factory_loop.py tests/test_prompts.py tests/test_feature_map.py tests/test_modules.py tests/test_land.py tests/test_skills.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
