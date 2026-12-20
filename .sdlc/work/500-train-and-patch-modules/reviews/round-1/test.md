VERDICT: PASS

I found no requirement without a test that would fail without it, and no test that can't fail.

## Notes

- **Gate record:** `build/round-1.gate.md` says `GATE: PASS`. It ran `./check.sh --round` with `Scope: round`, exit 0, in 413.8 s. I didn't rerun the gate.
- **R1:** The load, binding and read-nothing tests are parametrised over both modules (`test_modules.py:1126`, `1168`, `1221`). `test_git_reads.py:520` now lists `train` and `patch_round`.
- **R2–R5:** `test_the_train_lives_in_train`, `test_the_patch_round_lives_in_patch_round`, `test_the_patch_rounds_neighbours_stay` and `test_patch_round_defines_no_constant` all exist.
- **R6–R8, R13, R14:** These are covered by `test_the_line_between_landing_and_its_modules_holds`, `test_no_name_is_defined_twice_across_the_split`, `test_the_train_and_the_patch_round_commit_nothing`, `test_no_factory_function_shadows_a_new_module` and the two docstring tests.
- **R9:** `config.toml:46` and `test_factory_depth.py:107` both list `train.py`.
- **R10:** `test_board.py` compares the pinned `TRAIN_RUN_LOCK` and `TRAIN_STATE` against `factory.train`.
- **R11:**
  - `round_gate.py` lists `train.py` in `_LANDING` (line 19) and `patch_round.py` in `UNTRIGGERED` (line 47).
  - `test_round_gate.py:263-264` asserts the `train.py` trigger for `test_train.py` and `test_land.py`.
- **R12:** `test_windows.py:44-45` lists both modules. `.sdlc/function-heat.py` lists both modules and sets `TOP = 8`.
- **Named tests I ran:** `uv run --group dev pytest -q -n 2 tests/test_modules.py tests/test_round_gate.py tests/test_function_heat.py tests/test_factory_depth.py tests/test_git_reads.py`. Result: 327 passed in 29.25 s.
- **Checks in `checks.md`:** I didn't run them.
  - *The docs point to the two modules*: I expect it to pass. Its `! grep -n 'landing\.py' …` clause is the one that could fail, if a comment in `scripts/board.py`, `scripts/factory_records.py` or `scripts/retro.py` still names `landing.py`.
  - *`landing.py` is shorter by what moved*: it passes by the line counts, with `landing.py` at 3,477 lines (under 4,000) and `train.py` at 2,344 (over 1,500).
  - *Tests changed only in how they reach a moved name*: it reads the diff of `tests/`, and I expect it to pass. Its exempt-file list matches R17.
  - None of the three can pass without the change. The block that normalises and compares the test diff leaves the tree untouched.
- **No reader of agent-written text** is added or narrowed, so that rule doesn't apply.
