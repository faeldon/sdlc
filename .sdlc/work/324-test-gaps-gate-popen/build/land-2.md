I resolved the one conflict, in `tests/test_windows.py`. All of that file's tests pass, as do 324's new `gate --land` test and the unvouched-record test beside it. I didn't run the full suite; the gate does that at the train's tip.

**`tests/test_windows.py`**
- **From 324:** `_subprocess_calls()`, `_unencoded_text_calls()`, `_shell_calls()`, the two scans rewritten to use them, and `test_a_popen_breaking_a_rule_is_caught`. The encoding and `shell=` scans now read both `run` and `Popen` calls.
- **From the stacked side:** 321's `.sdlc/round-tests.py` entry in `SCRIPTS`, so 324's wider scans now cover that script too. 316 doesn't touch this file.
- **The overlapping line:** `_unlf_writes` keeps `HEAD`'s signature, `source: Path | str`. The incoming side had `Path | str | ast.AST`, but that isn't part of 324's own change. It comes from `ae64db8d` ("Text read on Windows names its encoding…"), which sat under 324's earlier copy (`73c5df03`) and isn't in this train. `HEAD`'s `_calls` can't take a parsed node, so the wider annotation would have been wrong here.

Nothing from any of the three changes was dropped.

**Noticed and left alone:** `ae64db8d` also edits `_calls`, `_unlf_writes` and the encoding checks in this file, and its helper check has its own list of `run`, `check_output` and `Popen` calls. If it lands later, expect to merge this file again. Its changes aren't carried over here.

## Evidence

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_windows.py

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write tests/test_land.py::test_an_unvouched_pass_is_not_passed

$ uv run --group dev ruff check --no-cache tests/test_windows.py && uv run --group dev ruff format --no-cache --check tests/test_windows.py

$ ! grep -nE "^(<<<<<<<|=======|>>>>>>>)|ast\.AST \||\| ast\.AST" tests/test_windows.py

$ git log --oneline HEAD..73c5df03
