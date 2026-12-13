Writing up the round 1 test review now: the diff and tests are read, and the gaps I'm raising are confirmed by search.

VERDICT: CHANGES

- CHANGE: tests/test_archive.py:2519: R13 has no test that would fail without the `closing.py` wiring. No close test puts `runs/machine-waits.jsonl` on a branch, and the two close tests (lines 2519 and 2604) expect `wait_pool`, `wait_memory`, `idle_pool` and `idle_memory` to be 0. Removing `machine_spans(...)` from `_ready_split()`, or `pool`/`memory` from `_idle_split()`'s `timed`, would still pass. `test_a_wait_recorded_twice_counts_once` calls `idle_waits()` and `idle_split()` directly. Add a close test that commits rows inside both the idle window and the ready window, and asserts the four fields are non-zero, `idle_slot` is 0 and each split still adds up.
- CHANGE: tests/test_machine.py:1059: R10 says a step appends a row, but no test has two waits in one change folder. `_append_wait()` writing with `append=False`, so each wait overwrites the last, would pass every test. Add one that makes the same folder's step wait twice and asserts two rows, the first unchanged.
- CHANGE: tests/test_gate_queue.py:755: R2 says the ticket is rewritten each time the reason changes, and the spec's edge case says a switching wait splits its seconds between the two causes. Every test waits under one cause only, so noting only the first cause, or charging the whole wait to one bucket, would pass. Add one test that waits under memory and then under slots (or the reverse). It should assert that the ticket's `cause` changes and that the row has both `pool > 0` and `memory > 0`.
- CHANGE: tests/test_board.py:4539: R7 and R16 say reading the machine opens and takes no slot lock, and no test could fail on that. The test compares names and mtimes, so a `machine_use()` that tried each `SLOT_NAME` lock (the alternative the spec rejects) would pass. Record the paths passed to `os.open` or the lock helper during `sdlc.machine_use()` and `board.state()`, and assert none is a slot lock.

## Notes

- NIT: tests/test_board_browser.py:328: `"memory pressure" in strip` is already satisfied by the queue row's cause, so the band's memory reading and its time are never asserted on the page; write a reading and assert `memory: under pressure at` {tests S low}
- NIT: tests/test_board.py:4593: the static page test passes if `card()` stops calling `machineWait(c.machine_wait)` or `render()` stops passing `st.machine`, and the browser test skips without Chromium; assert both call sites {tests S med}
- NIT: tests/test_retro.py:6867: only `dominant` values `slots` and `none` are tested, so the `memory` value and its "memory dominates" text could be wrong unnoticed {tests S med}
- NIT: scripts/factory_records.py:1957: `read_hold()` and `read_reading()` have no test for corrupt or half-written content, which the board has to survive {tests S low}

**Well covered:**
- R1 and R6: old, odd and new ticket causes, in both copies and in `status`.
- R4 and R5: the hold is taken and dropped, including when the step raises; a dead hold is cleared; all three reading values are kept.
- R3: every recording write is made to raise.
- R8 state and R9 wording.
- R10: all five steps, expired waits and steps that never waited.
- R11: odd row shapes.
- R12 and R14: the field order, the sums, and old `Close` lines still split.

**Checks:** the change has no `checks.md`.

**Gate (`build/round-1.gate.md`, `Scope: round`):**
- Attempt 2 is `PASS`, exit 0, for build `26f174cc2f02f707`. Its kept tail shows only the validator, so it gives no test count.
- Attempt 1 read `2 failed, 5690 passed, 62 skipped in 762.42s (0:12:42)`. The failures were `tests/test_land.py::test_every_module_cache_is_reset_or_named` and `tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses`.

**What I ran:** `uv run --group dev pytest -q -p no:cacheprovider -rs "tests/test_board_browser.py::test_a_machine_wait_shows_on_its_card" tests/test_metrics.py::test_a_wait_recorded_twice_counts_once` gave `1 passed, 1 skipped`. The skip was the browser test (`Chromium isn't installed`), so the page's rendering has not been checked here and rests on the person's look in the spec's Verification.
