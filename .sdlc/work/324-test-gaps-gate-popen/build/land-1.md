I resolved the one conflict in `tests/test_windows.py`, and both sides are kept in full. The file's tests and 324's new `gate --land` test pass.

**`tests/test_windows.py`**

There was one conflicted hunk, at `_unlf_writes`:

- **From 315, already stacked:** `_unlf_writes` keeps the wider signature `Path | str | ast.AST`. `_helper_findings()` needs it because it passes parsed function nodes.
- **From 324:** `test_a_popen_breaking_a_rule_is_caught` stays, placed just before `_unlf_writes` as 324 had it. I dropped 324's older `Path | str` signature line, which was only unchanged context from before 315.

The rest of the file merged without conflict:

- 324's `_subprocess_calls`, `_unencoded_text_calls` and `_shell_calls` helpers and the two rewired scans.
- 315's helper check and its tests.
- 321's `.sdlc/round-tests.py` entry in `SCRIPTS`, so 324's `Popen` scans now cover that script too.

I couldn't find anything from either spec that had to be left out. 316 doesn't touch this file.

**Noticed and left alone**

`_helper_findings()` (315) has its own inline text-mode scan over `run`, `check_output` and `Popen`. It overlaps with 324's `_unencoded_text_calls`, which reads only `run` and `Popen`. So the script-wide scans don't read `check_output`. Merging the two would be a refactor, and adding `check_output` would be new behaviour.

I didn't run the full suite; the gate runs it at the train's tip.

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_windows.py
$ uv run --group dev pytest -q tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write
$ uv run --group dev ruff check tests/test_windows.py && uv run --group dev ruff format --check tests/test_windows.py
$ ! grep -nE "^(<<<<<<<|=======|>>>>>>>)" tests/test_windows.py
