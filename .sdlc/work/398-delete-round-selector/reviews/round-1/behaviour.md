VERDICT: PASS

The change does what the intent's Outcome lists, and I found nothing to send back.

- **Deleted files:** the four files (`.sdlc/round-tests.py`, `.sdlc/round-corpus.py`, `.sdlc/round-corpus.json`, `tests/test_round_tests.py`) are gone.
- **`round-check.sh`:** it is still there at mode 100755. The body is `set -euo pipefail`, `cd "$(dirname "$0")"` and `exec ./check.sh`. The header calls it a stand-in that stays until no base branch names it.
- **`.sdlc/config.toml`:** `[commands]` holds `check` alone. `[review] sensitive` lists `check.sh` and no longer lists `round-check.sh` or `.sdlc/round-tests.py`. The comment no longer names the round check or its selector.
- **`.sdlc/SDLC.md`:** the gate block now says a factory build round's gate is `./check.sh` too, in full. A grep of `.sdlc/SDLC.md`, `.sdlc/config.toml`, `tests/test_windows.py` and `tests/test_factory_depth.py` for any round-check, round-tests, round_check or round-corpus mention found none.
- **Tests:** the new `tests/test_factory_depth.py::test_the_gate_itself_is_reviewed_in_depth` pins `check.sh` on the sensitive list. With `tests/test_windows.py` and `tests/test_defaults.py`, 389 tests passed.
- **Drift:** `sdlc.py drift` reports nothing: `breaking`, `refresh` and `report` are all empty.
- **Round gate:** `build/round-1.gate.md` records `Command: ./round-check.sh`, `Exit: 0`, `Seconds: 443.8`. That run went through the stand-in to the whole `check.sh`, and I didn't rerun it.
- **`notes.md`:** it has the before figures (602.3, 647.4 and 415.0 s) and the after figure (460.22 s). It says the round gates are still recorded as `Scope: round` with `./round-check.sh`. It has the unticked item to delete `round-check.sh` later.

## Notes

The spec names no end-to-end path beyond the round gate itself, so I ran the nearest paths: the tests the change touched, `drift`, and the deleted-files check.

`checks.md` has five sections. I read them and didn't run them; I expect all five to pass:
1. **Selector, corpus and tests gone:** passes. I confirmed the four files are absent.
2. **`round-check.sh` stays and only hands off:**
   - The file is executable and git records mode 100755.
   - It has the line `exec ./check.sh` and the word "stand-in".
   - It contains none of `SDLC_CHANGED`, `round-tests`, `ruff` or `pytest`.
3. **Config names no round check and lists `check.sh`:** `.sdlc/config.toml` contains no `round_check`, `round-check`, `round-tests` or `round check`, and it has the line `  "check.sh",`.
4. **Windows list:** `tests/test_windows.py` no longer names either deleted script.
5. **SDLC.md:** the wrapped sentence "A factory build round's gate is `./check.sh` too" matches once whitespace is squeezed, and there is no `round-check` or `round-tests` left.

A grep of the `.sdlc/config.toml` section (`[commands]` through `[review]`) shows the `round_check` line gone.

## Evidence

$ grep -n 'round-check\|round-tests\|round_check\|round-corpus' .sdlc/SDLC.md .sdlc/config.toml tests/test_windows.py tests/test_factory_depth.py

$ uv run --group dev pytest tests/test_factory_depth.py::test_the_gate_itself_is_reviewed_in_depth tests/test_windows.py tests/test_defaults.py -q -n 2

$ uv run --quiet --script scripts/sdlc.py drift

$ test ! -e .sdlc/round-tests.py && test ! -e .sdlc/round-corpus.py && test ! -e .sdlc/round-corpus.json && test ! -e tests/test_round_tests.py
