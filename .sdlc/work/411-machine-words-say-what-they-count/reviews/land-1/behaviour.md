VERDICT: PASS

The change does what its intent asks. I found no failure.

## Notes
- **Fallback announcement (`factory.py`):** this is the fallback branch's new stderr line. The new test `test_a_fallback_mid_wait_is_announced_once` passes. It sees exactly one line, `008-x: no CPU reading now, so this step waits on its fixed weight: 7 gate slots`. The branch sits under `cores is not None` and sets `cores` to `None`, so the line can't print twice. I didn't run the full test file.
- **Machine line:** `status` and `board.html` now both print `slots by measured fit N, by fixed weight M`. The two existing tests that assert those words pass. `docs/REFERENCE.md` quotes the same words.
- **README:** the sentence now reads "so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it".
- **Gate:** `build/round-1.gate.md` records `GATE: PASS`, attempt 1, exit 0. I didn't run the gate again.
- **`checks.md`, README check:** I read it and expect it to pass. After whitespace squeezing, the README text matches the grep string. I also ran its `tr … | grep -qF` pipeline once, and it exited 0. This run was a mistake, since checks are read-only for me.
- **`checks.md`, reference check:** I expect it to pass. `slots by measured fit <n>,` and `by fixed weight <n>` join across the line wrap once whitespace is squeezed. The board example `slots by measured fit 0, by fixed weight 8` is on one line.
- **Not run:** nothing I wanted to run was blocked.

## Evidence
```
$ uv run --group dev pytest tests/test_machine.py::test_a_fallback_mid_wait_is_announced_once tests/test_gate_queue.py::test_status_says_how_each_held_step_was_admitted tests/test_gate_queue.py::test_the_board_counts_holds_by_admission -q -p no:cacheprovider -n 0
```
