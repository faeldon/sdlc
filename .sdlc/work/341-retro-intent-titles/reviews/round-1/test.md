VERDICT: CHANGES

- CHANGE: tests/test_retro.py:3416: R5's "first verdict that holds" order has no test, because no id in the fixture meets two verdicts. Swapping the `if by` and `elif gave_up` branches in `_intent_follow()`, or checking the doc's Dropped, Revised or vanished state first, would pass. Add an `I` id named by both a closed or open change and a dropped one (expect `done` with the built change), and one a closed change names that the current doc strikes `Dropped` or no longer holds (expect `done`).
- CHANGE: tests/test_retro.py:3403: an open change at `stage: dropped` that names a proposal (D2, plan *As built*) has no test, since `_open_change` always writes `stage: build`. Removing the `r["stage"] != "dropped"` filter and the matching `dropped` line in `_intent_follow()` passes every test. Add an open change at `stage: dropped` with `proposed:`, and assert `dropped` with that change.
- CHANGE: tests/test_retro.py:3484: R8 scores a doc that has `I` lines but no `## Proposed intents` heading, and no follow-through test has such a doc. Reducing the condition to the heading check alone would pass. Add a `then` of `"# Direction\n\n- I1. Keep drafts\n"` and assert one row and no "intent titles" line in `missing`.
- CHANGE: tests/test_retro.py:3525: R9's `intents <d> of <n>` wording is never asserted; the only report test expects `intents unread`, so a report that always printed `intents unread` would pass. Add a report case whose last retrospective recorded proposals, and assert `intents 1 of 2` (or its figures) in the Value text.
- CHANGE: tests/test_skills.py:2793: R12 requires this test to fail if the skill drops the stop, but it asserts only the condition, `an `I<n>` id that isn't open there`. Deleting "name it and stop" from `skills/intent/SKILL.md` passes. Assert the stop's own words in the same sentence.

## Notes
- **Gate:** `build/round-1.gate.md` reads `Verdict: PASS`, `Exit: 0`, `Scope: round`, `Command: ./round-check.sh`, `Seconds: 1318.2`. Its last 80 lines hold only the `claude plugin validate` output, so I couldn't read a pytest count from it.
- **My run:** `uv run --group dev pytest -q` on these five named tests in `tests/test_retro.py` gave `6 passed in 76.68s` (one test has two cases):
  - `test_follow_through_scores_the_proposed_intents`
  - `test_a_matching_title_is_a_question_not_a_count`
  - `test_follow_through_counts_intents_in_its_share`
  - `test_an_older_retrospective_s_intents_are_unmeasured_once`
  - `test_the_report_shows_the_value_figures_in_its_window`
- **Well covered:**
  - R1: the struck forms, `next_ids`, and the wrong-doc and wrong-mark problems.
  - R2: the same doc with and without `I` lines, including `status --json`.
  - R3: refused, struck and carried.
  - R4: both records, read as text.
  - R6, R7 and R10.
- **`checks.md`:** the change has none, so there were no checks to judge.
- **Decisions:** D1 and D2 are defaults and I raise no new decision. D2's behaviour is what the second CHANGE asks a test for.

- NIT: tests/test_retro.py:3444: no case has a change that both names a proposal and shares its title, so dropping the `not in c.get("proposed", [])` filter on `same_title` would pass {tests S med}
