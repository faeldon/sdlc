VERDICT: PASS

## Notes
- No `checks.md` exists for this change, so there are no acceptance checks to read.
- The spec names no end-to-end command, so I ran the closest path, the change's own tests. I ran the machine-reading tests in `tests/test_machine.py`, `tests/test_gate_queue.py` and `tests/test_board.py`. They cover the writer with and without CPU figures, `read_reading()` on good, missing and malformed keys, `machine_use()`, `status`, and the page's `machineLine()`. All 435 passed.
- The gate record `build/round-1.gate.md` is PASS (`./check.sh --round`, `Scope: round`). I did not rerun the gate.
- From the diff, the behaviour matches the intent:
  - `_read_memory()` adds `load`, `cores` and `stalled` only when a CPU reading is given, so a failed or absent reading writes the memory reading alone.
  - `read_reading()` validates each new key and returns None for any that is missing or malformed.
  - `status` appends ` · cpu 11.7/10`, plus `, stalled` when PSI said so, only when both `load` and `cores` are present.
  - `machineLine()` adds the same words with `textContent` only.
- One cosmetic point, not a failure: when `status` prints a bare `■ Machine` header (no slots in use, but a `rules` note set), the CPU suffix follows it directly as `■ Machine · cpu …`.

## Evidence
```
$ SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_machine.py tests/test_gate_queue.py tests/test_board.py -k "cpu or reading or machine"
```
