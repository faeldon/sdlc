# Plan

## Files to change

- `scripts/board.html`: `dur()` is left as it is (R1: it and nit 2026-12-19-14 go to 457);
  `machineLine(m, now)` takes the state's
  own served time, `st.at` (seconds, already in `board.state()`'s output, so no change to
  `board.py` or `machine_use()`), and `gateQueue(q, m, now)` and `render()` pass it. A new
  constant `MACHINE_STALE_SECONDS` (300). The age is computed from `Date.parse(r.at)` against
  `now`; a `.stale` CSS rule for `.m-cpu` and `.m-mem`.
- `scripts/sdlc.py`: `status`'s `■ Machine` line appends ` · <_ago(age)> ago` after the `cpu`
  figure, the age from `factory_records._run_time(r["at"])` against `time.time()`. Reuses `_ago()`.
- `plugins/factory/MACHINE.md`, `docs/REFERENCE.md`: one sentence each on the age and `stale`.
- Tests: `tests/test_board.py` (strip, `dur()`), `tests/test_gate_queue.py` (`status`). Four
  tests that pin `machineLine(m)` or `gateQueue(q, m)` by regex name the new signatures, and
  `_machine_line()` runs through `_run_cards()`, which carries `dur()` and the constant.

## Work order

1. (Dropped by R1: `dur()` days, left to 457.)
2. The strip's age and staleness: a node test with a fresh and a stale reading against a fixed
   `now`, then `machineLine()`, `gateQueue()`, `render()` and the CSS; the existing strip tests
   pass a `now`.
3. `status`'s age: the existing cpu test writes a reading 3 minutes old and expects `· 3m ago`.
4. Docs.

## Tests

- `test_the_strip_says_its_reading_age_and_stale_past_the_bound`: a fresh reading shows
  `mem ok · 3m ago` in its usual classes with the bar; one past the bound reads `cpu stale`,
  `mem stale · 2h 0m ago`, class `stale`, never `over`, no bar, title still `read at …`.
- `test_status_says_the_cpu_reading_beside_the_slots` (extended): `status` prints the age.

## Rollback

Nothing written outside the code; `git revert` undoes it.
