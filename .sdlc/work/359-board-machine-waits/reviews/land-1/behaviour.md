VERDICT: PASS

## Notes

- **End-to-end path (slots full):** this is the spec's Verification case, run in a fresh scratch host with `[machine] slots = 1` and two `factory.py check` runs standing in for two full builds.
  - The waiting card read `waiting for the machine: place 1 · gate · 7s · slots full`.
  - The band read `1 of 1 slots in use (gate 1) · memory: no pressure at <time>`.
  - `status` ended its queue line with `slots full`, and `/state.json` carried `machine` and the waiting card's `machine_wait`.
  - The page reported no errors.
  - Afterwards no hold or ticket was left in the git common dir. The waiting change had one `check` row (`pool` 20.1, `took` true), and the change that never waited had none.
- **Park, close and retrospective:** the named tests for the machine-park wording, close's splits, recording and the retrospective passed (14 passed).
- **Not run:** I didn't run a real `agent`, `precheck`, `accept`, close or `/sdlc:retro`, or try real memory pressure. The person's look under two real builds is still to do.
- **`checks.md`:** the change folder has none, so there is nothing to predict.
- **Gate:** `build/land-1.gate.md` records PASS for `./check.sh` on the rebased build. I didn't run the suite again.
- **Settled points:** D1 to D3 in `decisions.md` are answered, and the findings already marked minor or filed aren't raised again.

## Evidence

$ python3 /tmp/b359land.cmDmDj/scripts/e2e.py "$PWD" /tmp/b359land.cmDmDj
$ uv run --group dev pytest -q -n 1 tests/test_board.py::test_a_park_on_the_machine_reads_apart_from_a_host_park tests/test_board.py::test_reading_the_machine_writes_nothing tests/test_board.py::test_reading_the_machine_opens_no_slot_lock tests/test_archive.py::test_close_splits_the_machines_waits_from_the_branch tests/test_gate_queue.py::test_a_wait_that_cant_be_recorded_still_runs_its_step tests/test_gate_queue.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds tests/test_machine.py::test_each_heavy_step_records_its_wait tests/test_machine.py::test_an_expired_wait_is_recorded tests/test_retro.py::test_the_retro_counts_machine_waits_by_step_and_cause tests/test_retro.py::test_a_line_without_machine_fields_is_still_split
