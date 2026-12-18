VERDICT: PASS

The round mode works as the intent describes. I ran only the three scratch-repo test files for the end-to-end path, not the whole suite.

- **No trigger path in `SDLC_CHANGED`:** 156 of 965 tests were collected and 809 were left out. That matches the intent's 808 `tmp_path` tests, give or take one.
- **`scripts/retro.py` in `SDLC_CHANGED`:** `test_retro.py`'s tests came back, 442 collected with 523 left out. `test_train.py` and `test_land.py` stayed skipped.
- **No `SDLC_CHANGED` at all:** all 965 were collected, so nothing is left out.
- **The new and edited tests:** `tests/test_round_gate.py`, `tests/test_prompt_paths.py` and `tests/test_hand_gate.py` pass together (103 passed).

## Notes
- **Gate record:** I read `build/round-1.gate.md`. It shows PASS for `./check.sh`, the full gate. The `.sdlc/config.toml` diff now carries `round_check = "./check.sh --round"`. I did not rerun the gate.
- **Check 1, "The repo's round_check is check.sh's round mode":** I expect it to pass. `.sdlc/config.toml` line 11 is exactly `round_check = "./check.sh --round"`.
- **Check 2, "check.sh passes the round flag to its one pytest step":** I expect it to pass. The pytest line in `check.sh` ends in `${round[@]+"${round[@]}"}`, which the grep pattern matches as a basic regular expression. Only that one line holds `pytest -q`, since the comments say `pytest -rs`, `pytest's` and `pytest-xdist`.
- **Not run:** I did not run `./check.sh --round` through all its steps, since the gate is the script's.

## Evidence
```
$ SDLC_CHANGED="docs/x.md" uv run --quiet --group dev pytest -q --collect-only --round tests/test_train.py tests/test_land.py tests/test_retro.py
$ SDLC_CHANGED="scripts/retro.py" uv run --quiet --group dev pytest -q --collect-only --round tests/test_train.py tests/test_land.py tests/test_retro.py
$ uv run --quiet --group dev pytest -q --collect-only --round tests/test_train.py tests/test_land.py tests/test_retro.py
$ uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_round_gate.py tests/test_prompt_paths.py tests/test_hand_gate.py
```
