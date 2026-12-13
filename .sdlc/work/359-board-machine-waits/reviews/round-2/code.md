VERDICT: PASS

## Notes

All the kept changes that fall to this review (close's wiring for R13 and the four test gaps) were made. The three kept docs changes show in the diff's scope too, but judging them is the docs reviewer's job. The nit about the expired-wait wording was also done. The two "nothing recorded" comments left in `factory.py` are still true: autopilot's own session has no change folder, and `_accept_attempt`'s docstring is about the attempt.

- NIT: plugins/factory/scripts/factory.py:5345: `charge()` sets `cause` before `_note_cause()` writes it, so a failed replace (on Windows, a reader holding the ticket open) is never retried and the board shows the old cause until it changes again {robustness S low}
- NIT: scripts/metrics.py:1892: the `if c not in split: continue` branch serves only hand-built split dicts, since `ready_split()` and `idle_split()` always return every cause and splits are never stored {refactor S low}
- NIT: tests/test_gate_queue.py:816: `_holder(..., seconds=1.0)` leaves under a second for the waiter to get past its grace while the slot is still held. On a loaded machine it could miss the `slots` wait and fail `noted == [...]`. Release the holder once the ticket reads `slots` instead of on a timer {tests S med}

**Done well:** `test_close_splits_the_machines_waits_from_the_branch` goes through `_lead_line()` with real branch files. It checks non-zero pool and memory values in both splits, that `idle_slot` drops to 0 even though the round gate's `Waited:` line is still there, and that each split adds up. The builder also reports that it fails when either half of the wiring is removed. I didn't repeat that removal, because I write nothing.

**What I ran:**
- **Gate:** `build/round-2.gate.md` is green (`./round-check.sh`, `Scope: round`, exit 0). I did not run the gate or the whole suite.
- **Tests:** these four passed (4 passed in 5.15s), run with `uv run --group dev pytest -q -n "${SDLC_CPUS:-2}"`:
  - `tests/test_gate_queue.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds`
  - `tests/test_archive.py::test_close_splits_the_machines_waits_from_the_branch`
  - `tests/test_board.py::test_reading_the_machine_opens_no_slot_lock`
  - `tests/test_machine.py::test_a_second_wait_adds_a_row_and_keeps_the_first`
