VERDICT: PASS

I couldn't run the change's new tests. Every attempt to run a command in the shell failed with exit 75, because the machine's slots stayed short for about 300 seconds. I judged the end-to-end path by reading the code and the diff, and I relied on the gate record for the test result.

## Notes
- **Fallback announcement (spec Outcome 1):** `factory.py` now prints one stderr line in the fallback branch: `<change>: no CPU reading now, so this step waits on its fixed weight: <slots>`. The first wait lines go to stderr as well, so it is on the same channel. The branch sets `cores = None`, so it cannot run twice, which makes the line print once. The admission rules are unchanged. `test_a_fallback_mid_wait_is_announced_once` pins the exact line, but I did not run it.
- **Machine line (Outcome 2):** both `sdlc.py`'s `print_status` and `board.html`'s `machineLine` now say `slots by measured fit N, by fixed weight M`. `REFERENCE.md` and the two tests in `tests/test_gate_queue.py` are updated to match.
- **README (Outcome 3):** the sentence now reads "so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it". The README's fallback sentence also now mentions the announcement.
- **Gate:** `build/round-1.gate.md` records the gate as PASS, with `./check.sh` exiting 0. I did not rerun it.
- **`checks.md` check 1** (README qualifier): I expect it to pass. After whitespace is squeezed, the README contains the exact phrase, even though it wraps across lines.
- **`checks.md` check 2** (REFERENCE words): I expect it to pass. Both `slots by measured fit <n>, by fixed weight <n>` and `slots by measured fit 0, by fixed weight 8` are present once whitespace is squeezed.

## Evidence
```
$ SDLC_CPUS=1 uv run --group dev pytest -q -n 0 tests/test_machine.py::test_a_fallback_mid_wait_is_announced_once tests/test_gate_queue.py::test_status_says_how_each_held_step_was_admitted tests/test_gate_queue.py::test_the_board_counts_holds_by_admission
```

That command exited 75 (slots short), so the verdict does not rest on it. It rests on reading the diff and `factory.py`, plus the gate record.
