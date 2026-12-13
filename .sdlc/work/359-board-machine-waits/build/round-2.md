I've addressed all eight kept changes and the three nits from round 1. The full suite has not run this round; the next gate will run it. Every test file I touched passes when run by name, and ruff is clean.

**Kept changes:**
- **code, `closing.py`, close's wiring for R13:** added `test_archive.py::test_close_splits_the_machines_waits_from_the_branch`. It commits `runs/machine-waits.jsonl` on the branch with one row inside idle and one inside the ready wait. The round-1 gate's `Waited:` line stays in place, and the test asserts:
  - the idle fields come out as `idle_pool=2`, `idle_memory=2`, `idle_slot=0`;
  - the ready wait gives `wait_pool=3`, `wait_memory=3`;
  - each split adds up to its part.

  I then took the wiring out twice, `machine_spans(...)` from `_ready_split()` and `pool`/`memory` from `_idle_split()`'s `timed`, and the test failed each time. The code is back as it was.
- **test, `test_archive.py:2519`:** covered by the same test.
- **test, rows appended:** added `test_machine.py::test_a_second_wait_adds_a_row_and_keeps_the_first`. The same folder's `check` waits twice, and the test asserts two rows, with the first unchanged.
- **test, a wait that switches cause:** added `test_gate_queue.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds`. The step waits for a slot, then for memory. The test asserts the ticket's `cause` reads `slots`, then `memory`, and that the row has both `pool > 0` and `memory > 0`.
- **test, no slot lock opened:** added `test_board.py::test_reading_the_machine_opens_no_slot_lock`. It records every path given to `os.open` during `sdlc.machine_use()` and `board.state()`, and asserts the hold's lock was tried and no slot lock was opened.
- **docs, `REFERENCE.md:2111`:** "as six fields" now reads "as fields".
- **docs, `REFERENCE.md:2127`:** "as five fields" now reads "as fields".
- **docs, the `pipeline` paragraph:**
  - `runs/machine-waits.jsonl` is now in its list of records;
  - a pointer says `machine` is those changes' waits by step and cause (*Metrics*);
  - the *Speed* sentence now names "the waits for the machine".

**Nits:**
- An expired `accept` or `precheck` wait now says "no check ran and no attempt was recorded", since the wait's own row is written. I fixed the matching comments in `factory.py` and `landing.py`, and the test that asserts the words. I left one comment as it was: on the seed path, which has no folder, the wait still records nothing.
- `test_the_machine_lines_are_built_as_text` now also asserts that `card()` calls `machineWait(c.machine_wait)` and that `render()` calls `gateQueue(st.gate_queue, st.machine)`.
- Added `test_retro.py::test_memory_dominates_when_it_held_the_more`, which checks `dominant: memory` and the words "memory dominates".

`plan.md`'s Tests section now lists the tests this round added. `notes.md` is unchanged, and this round raises no decisions.

## Evidence

$ uv run --group dev ruff check scripts plugins tests
$ uv run --group dev ruff format --check scripts plugins tests
$ uv run --group dev pytest -q -n 1 tests/test_machine.py tests/test_gate_queue.py
$ uv run --group dev pytest -q tests/test_archive.py -k "split or machine or lead"
$ uv run --group dev pytest -q tests/test_board.py -k "gate_queue or strip_names or band_shows or reading_the_machine or opens_no_slot_lock or waits_for_the_machine or machine_lines or park_on_the_machine or parked or render_key or writes_nothing"
$ uv run --group dev pytest -q -n 1 tests/test_retro.py tests/test_metrics.py tests/test_feature_map.py tests/test_suite_shape.py -k "machine or cause or split or pipeline or documented or fixture or feature or memory_dominates"
