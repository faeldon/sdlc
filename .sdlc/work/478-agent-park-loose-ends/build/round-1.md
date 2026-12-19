I've fixed both of 468's loose ends in the agent park, and all three outcomes now have tests. The work is uncommitted on the branch; the named tests, ruff and the board's park tests pass, and I didn't run the full suite.

**What I built**

1. **No snapshot after a parked step.** In `autopilot.py`, `build_step()` stops right after an `agent` call whose output says `parked`, so the `build`, `fix` and `rework` steps no longer run `snapshot` for a round nothing built. This answers the intent's open question: `agent`'s JSON already says it parked, so autopilot doesn't need to read `runs/parked.md`.
2. **A sibling reviewer leaves the park.** A reviewer's agent park now records whose it is on a `ROLE: <role>` line after `ROUND:`. `drop_agent_park()` now takes the starting session's task, role and round. A review session leaves a park that names a different reviewer of the same round; every other case removes it as before. `factory.py agent` passes these through.
3. **A re-park counts on.** `park_fields()` already added one to `ATTEMPTS` for the same step and round. The count only went back to 1 because a sibling had deleted the record, so fixing step 2 fixes this.

`read_park()` ignores the new `ROLE:` line, so the copy in `scripts/factory_records.py`, the board and `status` didn't need changing. The pinned-reader tests in `test_modules.py` still pass, and an older reader treats the record the same way.

**Tests added**
- `tests/test_autopilot.py::test_a_parked_build_step_takes_no_snapshot`, run for each of `build`, `fix` and `rework`. A parked `agent` is followed by no `snapshot`, and one that ran is still followed by one. It failed 3 of 3 before the fix.
- `tests/test_factory_park.py::test_a_sibling_reviewer_leaves_the_park_and_it_counts_on` covers outcomes 2 and 3:
  - The code reviewer parks while the test reviewer is starting, and the test reviewer's session leaves that park at `ATTEMPTS: 1`.
  - The code reviewer's next try parks again with `ATTEMPTS: 2` and keeps the original `SINCE`.
  - The code reviewer's own session then removes the park.

  The code reviewer's park is written from a stand-in for `record_closes`, which runs after `verdicts` and before the park is removed; that's how two reviewers started together overlap. I first saw it fail because there was no `role`. I then switched the new rule off briefly to confirm the old behaviour removes the park (`FileNotFoundError` on `parked.md`), and switched it back. Those red runs were deliberate failures, so they aren't cited below.

**Test runs**
- `tests/test_factory_park.py`, `tests/test_modules.py` and `tests/test_autopilot.py`, rerun without a pipe: 356 passed.
- The board's park tests: 5 passed.
- `ruff check` and `ruff format --check` on the five changed files: clean.

**`plan.md`** is written, and the build follows it. `notes.md` has nothing in it.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest tests/test_factory_park.py tests/test_modules.py tests/test_autopilot.py -q -n 1
$ uv run --group dev ruff check plugins/factory/scripts/parking.py plugins/factory/scripts/autopilot.py plugins/factory/scripts/factory.py tests/test_factory_park.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/parking.py plugins/factory/scripts/autopilot.py plugins/factory/scripts/factory.py tests/test_factory_park.py tests/test_autopilot.py
$ uv run --group dev pytest tests/test_board.py -q -k park
```
