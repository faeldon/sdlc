# 375 — Plan

> Tier 1 with a plan: the Approach touches four files. How the intent's Approach is built, in
> slices, and what each test proves.

## Files to change

- `plugins/factory/scripts/factory.py`: a new `HISTORY_MIN_WALL` beside `HISTORY_ROWS`; in
  `_use_end()`, the `MACHINE_HISTORY` row only when `wall >= HISTORY_MIN_WALL` (was `wall > 0`).
  The `MACHINE_USE` row is untouched. Reuse `_append_history()` and `measured_cores()` as they
  are.
- `tests/test_machine.py`: the history tests beside 366's; the test that a failed history write
  never stops a step gets a clock past the floor, so it still exercises the failing write.
- `plugins/factory/agents/reviewer-code.md`: Correctness pass and verdict rule copy
  `guide/review.md`'s exemption.
- `plugins/factory/agents/approver.md`: both "a requirement with no test" lines read a sound
  `checks.md` check as the requirement's test.
- `plugins/factory/README.md`: the machine-history paragraph says a block under the floor adds no
  row.
- `tests/test_skills.py` (found while building): `test_the_approver_raises_a_look_only_for_what_no_one_approved`
  pinned the old "a requirement with no test" wording, now pinned to the new; and since
  `reviewer-code.md` now names `checks.md` and has Bash, `test_no_agent_but_the_builder_runs_checks`
  requires it be told never to run a section, so the prompt says so and `NEVER_RUNS_CHECKS` names
  it.

## Work order

1. **History floor.** Red: a test running a near-instant block and a long one through
   `machine_slots()` (a stand-in clock), asserting only the long one reaches the history while
   both reach `MACHINE_USE`; and one seeding a step's history, running a string of instant blocks,
   and asserting `measured_cores()` is unchanged. Green: the constant and the one condition.
   README sentence.
2. **Prompts.** The two agent files' wording. Only a revert could fail the wording, so it is
   proved by `checks.md` sections, not suite tests.

## Tests

- `test_a_block_under_the_floor_adds_no_history_row`: Outcome 3, both sides of the floor, use
  row kept.
- `test_instant_blocks_leave_the_measured_cores_as_they_were`: Outcome 3, `measured_cores()`.
- `checks.md`: Outcome 1 (reviewer-code's two places) and Outcome 2 (approver's two places).

## Rollback

Nothing `git revert` wouldn't undo: rows already skipped were never written, and the history is a
measure, never a verdict.
