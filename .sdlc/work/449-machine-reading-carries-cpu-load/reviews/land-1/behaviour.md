VERDICT: PASS

The spec's path works as written. The writer, `read_reading()`, the `status` line and the board's `machineLine()` agree with the intent, and the tests I ran passed.

- **Writer:** `_read_memory()` adds `load`, `cores` and `stalled` only when the step holds a CPU reading, and writes `pressure` and `at` alone otherwise. `machine_slots()` keeps the last reading it took. It takes no new poll, so a step admitted by fixed weight records no CPU figures.
- **Reader:** `read_reading()` checks `load` as a finite number of 0 or more, `cores` as a whole number of 1 or more and `stalled` as a bool. Anything else, or a file from an older factory, gives None for that key, and the file still reads.
- **`status`:** the `■ Machine` line ends with `cpu <load>/<cores>` to one decimal and adds `, stalled` when PSI said so. It prints no `cpu` words unless the reading has both numbers.
- **Board:** `machineLine()` adds the same words beside the memory words, and the page builds the text through `h()`.

## Notes
- **checks.md:** this change has none, so there is nothing to read.
- **Gate record:** I read `build/round-1.gate.md` and `build/land-1.gate.md`. The round gate is PASS for scope `round`, and I did not run the gate again.
- **Cores wording:** `cores` is the usable cores (`usable_cores()`), so the figure reads as load over the cores the factory may use, not the machine's raw count. That matches the spec.
- **Stale figure:** the open question about a stale CPU figure is settled by keeping it beside its `at` stamp, as memory's is kept. The spec said to do this, so I raise no finding.

## Evidence
```
$ uv run --group dev pytest -q -n 2 tests/test_machine.py tests/test_gate_queue.py tests/test_board.py tests/test_modules.py -k "cpu or reading or machine"
```
