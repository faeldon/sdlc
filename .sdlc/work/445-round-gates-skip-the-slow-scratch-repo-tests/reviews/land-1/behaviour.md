VERDICT: PASS

The round mode does what the intent says, and both checks in `checks.md` should pass.

## Notes
- **`checks.md`, "The repo's round_check is check.sh's round mode":** I expect it to pass. `.sdlc/config.toml` holds `round_check = "./check.sh --round"` as a whole line.
- **`checks.md`, "check.sh passes the round flag to its one pytest step":** I expect it to pass. `check.sh` has exactly one `pytest -q` line, and it ends with `${round[@]+"${round[@]}"}`. I read both checks and did not run them. I only looked at the two files by eye.
- **Running `check.sh` plainly:** The `--round` flag is handled in `check.sh`. Only `0:` (no arguments) and `1:--round` are accepted, and any other argument exits 2. Without the flag, the `round` array is empty and nothing is left out.
- **The gate:** `round-1.gate.md` records PASS for `./check.sh`, exit 0, so I did not run the gate. This is the landing's full gate, which runs `check` and never leaves a test out.
- **End to end (collect-only on `tests/test_retro.py` and `tests/test_train.py`):**

  | Run | Collected |
  |---|---|
  | `--round`, `SDLC_CHANGED=docs/x.md` (no trigger) | 118 of 685 (567 deselected) |
  | `--round`, `SDLC_CHANGED=scripts/retro.py` | 404 of 685 (281 deselected) |
  | no `--round` | 685, nothing left out |

  With `scripts/retro.py` changed, `test_retro.py` is kept and `test_train.py` is still trimmed. That matches the trigger map.
- **Targeted tests:** `tests/test_round_gate.py` and `tests/test_prompt_paths.py` pass (12 passed).
- **Not run:** a full `./check.sh --round`, because the gate record already covers the suite.

## Evidence
```
$ SDLC_CHANGED=docs/x.md uv run --quiet --group dev pytest --collect-only -q --round tests/test_retro.py tests/test_train.py 2>&1 | tail -4
$ SDLC_CHANGED=scripts/retro.py uv run --quiet --group dev pytest --collect-only -q --round tests/test_retro.py tests/test_train.py 2>&1 | tail -4
$ uv run --quiet --group dev pytest --collect-only -q tests/test_retro.py tests/test_train.py 2>&1 | tail -3
$ uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_round_gate.py tests/test_prompt_paths.py
```
