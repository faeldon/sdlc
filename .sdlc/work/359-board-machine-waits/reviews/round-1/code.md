VERDICT: CHANGES

- CHANGE: [correctness] scripts/closing.py:411: R13's wiring into close has no test that would fail without it. If you remove `**records.machine_spans(...)` from `_ready_split()`, or `"pool"`/`"memory"` from `_idle_split()`'s `timed` (line 433), close writes `wait_pool=0`/`idle_pool=0`, which is what every close test in `tests/test_archive.py` expects. `test_a_wait_recorded_twice_counts_once` and the `metrics` tests call `idle_waits()`, `idle_split()` and `ready_split()` directly and never go through `closing.py`. Add a close test (or extend `test_close_splits_a_factory_changes_ready_wait` and `..._idle`) that commits a `runs/machine-waits.jsonl` on the branch, with one row inside the ready wait and one inside idle. Assert non-zero `wait_pool`/`wait_memory` and `idle_pool`/`idle_memory`, and `idle_slot=0` although a round gate has a `Waited:` line.

## Notes

- NIT: plugins/factory/scripts/factory.py:8424: an expired `accept` wait still says "nothing was recorded" (so does `precheck`, at landing.py:1493) although a row is now appended to `runs/machine-waits.jsonl`; say no attempt was recorded, and fix the matching "nothing recorded" / "the folder as it was" comments {docs S med}
- NIT: plugins/factory/scripts/factory.py:5345: `charge()` sets `cause` before `_note_cause()` writes it, so a failed replace (on Windows, a reader holding the ticket open) is never retried and the board shows the old cause until it changes again {robustness S low}
- NIT: scripts/metrics.py:1892: the `if c not in split: continue` branch serves only hand-built split dicts, since `ready_split()` and `idle_split()` always return every cause and splits are never stored {refactor S low}

**Done well**
- Recording is kept apart from scheduling: every write drops `OSError`, and the queue and `take_plan()` inputs are unchanged.
- The board learns what is held from published holds and never touches a slot lock. A test checks that reading it leaves a dead hold in place.
- The new names core reads are pinned to the factory's copies.

**Requirements:** I found code for each of R1–R17. The untested part is the one in the CHANGE above. I left whether the docs still match to the docs reviewer.

**Gate:** the record (`build/round-1.gate.md`, `Scope: round`) passed on attempt 2. Attempt 1's two failures were fixed in the tests. I did not run the gate. The browser test for the card line skips without Chromium, so the person's look still covers the page.

**Tests run:** this passed, 9 tests:
`uv run --group dev pytest -q -n 1 tests/test_machine.py::test_each_heavy_step_records_its_wait tests/test_gate_queue.py::test_a_waiting_ticket_names_its_cause tests/test_board.py::test_the_band_shows_the_slots_in_use_by_kind tests/test_board.py::test_reading_the_machine_writes_nothing`

The CHANGE rests on reading the diff and searching the tests; I did not remove the lines and rerun.
