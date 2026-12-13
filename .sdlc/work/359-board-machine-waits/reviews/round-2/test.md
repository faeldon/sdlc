VERDICT: PASS

All five kept test changes, including the `closing.py` wiring one, are done, and so are both nits handed to the builder. I ran six new or changed tests by name, and all passed.

## Notes

- **Close wiring (R13):** `test_close_splits_the_machines_waits_from_the_branch` commits wait rows on the branch. It asserts non-zero `wait_pool`/`wait_memory` and `idle_pool`/`idle_memory`, `idle_slot` of 0 and both sums, so removing either piece of wiring would fail it. The builder reports removing each and seeing it fail; I did not repeat that.
- **Appended rows (R10):** `test_a_second_wait_adds_a_row_and_keeps_the_first` would fail if a later wait overwrote the first.
- **Cause switching (R2):** the new test asserts the ticket's cause reads `slots` then `memory`, and that the row has both `pool` and `memory` above 0.
- **Slot locks (R7, R16):** `test_reading_the_machine_opens_no_slot_lock` records every `os.open`, checks the hold lock was tried, and fails on any slot lock.
- **Nits handed to the builder:** the static page test now asserts both call sites, and `dominant == "memory"` has its own test.
- **Round 1 nits still true, raised again:**

- NIT: tests/test_board_browser.py:328: `"memory pressure" in strip` is already satisfied by the queue row's cause, so the band's memory reading and its time are never asserted on the page; write a reading and assert `memory: under pressure at` {tests S low}
- NIT: scripts/factory_records.py:1957: `read_hold()` and `read_reading()` have no test for corrupt or half-written content, which the board has to survive {tests S low}

**Gate:** `build/round-2.gate.md` records `GATE: PASS` for `./round-check.sh` (`Scope: round`, exit 0, 750.1s). The 80 lines of output it keeps show only plugin validation, so I have no test count from it.

**Checks:** the change folder has no `checks.md`.

**What I ran:** `uv run --group dev pytest -q -n ${SDLC_CPUS:-2}` on these six tests, with 6 passed:
- `tests/test_archive.py::test_close_splits_the_machines_waits_from_the_branch`
- `tests/test_machine.py::test_a_second_wait_adds_a_row_and_keeps_the_first`
- `tests/test_gate_queue.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds`
- `tests/test_board.py::test_reading_the_machine_opens_no_slot_lock`
- `tests/test_board.py::test_the_machine_lines_are_built_as_text`
- `tests/test_retro.py::test_memory_dominates_when_it_held_the_more`
