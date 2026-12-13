VERDICT: PASS

## Notes

- **End-to-end path (slots full):** I ran the spec's Verification look in a scratch host with `[machine] slots = 1`, using two `factory.py check` runs rather than two full builds.
  - The waiting card showed `waiting for the machine: place 1 · gate · 7s · slots full`.
  - The band showed `1 of 1 slots in use (gate 1) · memory: no pressure at <time>`.
  - `status` ended its queue line with `slots full`, and `/state.json` carried `machine` and `machine_wait`.
  - Afterwards no hold or ticket was left in the git common dir. The waiting change had one `check` row (`pool` 20.1, `took` true), and the change that never waited had none.
- **Page render:** the Playwright headless shell this environment expects isn't installed, so I rendered the page with the installed Chrome from my scratch script. There were no page errors.
- **Covered by named tests only (15 passed):** the memory-pressure cause, the machine park's wording, the rows for the other steps, close's splits and the retrospective's figures. I didn't run a real `agent`, `precheck`, `accept`, close or retro. The person's look under two real builds and real memory pressure is still to do.
- **`checks.md`:** the change folder has none, so there are no checks to predict.
- **Gate:** `build/round-1.gate.md` records attempt 2 as PASS with `Scope: round`.
- **Open defaults:** D1 to D3 in `decisions.md` are unanswered. D3 changes the spec's `, retry` to `; retry` in the machine park's line. I didn't raise any of them again.
- **For the other reviewers, not failures of this path:**
  - The comments at `plugins/factory/scripts/factory.py:77` and `:5647` still say `check` writes nothing, but it now appends a row to `runs/machine-waits.jsonl` when it waited.
  - The band's line is hidden when no slot is held and nothing waits, so the last memory reading isn't shown on an idle board. R8 doesn't say either way.

## Evidence

$ python3 /tmp/b359b.YSd59b/e2e.py "$PWD" /tmp/b359b.YSd59b
$ uv run --group dev pytest -q -n 1 tests/test_metrics.py::test_machine_waits_split_ready_wait_and_idle tests/test_metrics.py::test_the_causes_still_add_up_with_machine_waits tests/test_metrics.py::test_a_wait_recorded_twice_counts_once tests/test_retro.py::test_the_retro_counts_machine_waits_by_step_and_cause tests/test_retro.py::test_a_line_without_machine_fields_is_still_split tests/test_board.py::test_a_park_on_the_machine_reads_apart_from_a_host_park tests/test_board.py::test_reading_the_machine_writes_nothing tests/test_gate_queue.py::test_a_waiting_ticket_names_its_cause tests/test_gate_queue.py::test_a_wait_that_cant_be_recorded_still_runs_its_step tests/test_machine.py::test_each_heavy_step_records_its_wait
