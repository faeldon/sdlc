# Patch round 1: a planted `tests/remote_gate_impact.json` can no longer reach the runner (F2)

The security reviewer's F2 is fixed. When `carry_impact()` carries no impact file, it now takes that path out of the scratch commit, and `.gitignore` names it. The new test failed before the fix and passes after it. All 136 tests in `test_remote_gate.py` pass, and ruff is clean.

## What changed

- **`tests/remote_gate.py`, `Gate.carry_impact()`:**
  - It now notes whether the carry happened: only a successful `update-index --add` counts.
  - On every other path it runs `git update-index --force-remove -- tests/remote_gate_impact.json` on the temp index. Those paths are: no usable map, a step that raised, `hash-object` failing, or the add itself failing. A file the worktree holds at that path, which `git add -A` staged, never reaches the runner.
  - If that removal itself fails, the gate falls back (75) rather than push a tree that may still hold the file. This choice was mine: the person's direction says the file must never reach the runner but doesn't say what happens when the removal fails.
  - The docstring says all this.
- **`.gitignore`** now names `tests/remote_gate_impact.json`.
- **`tests/test_remote_gate.py`:**
  - New `test_a_planted_impact_file_never_reaches_the_runner`, with two cases: "no usable map" and "a failed carry". It plants an untracked file at that path and checks that the gate passes, the pushed tree doesn't hold it, and the worktree's file is left alone.
  - New `test_the_impact_path_is_ignored` checks that `.gitignore` lists the path.
  - The older R10 test's docstring now says the index is as `git add -A` made it, less that path.

## Proof each new test can fail

- Before the fix, all three new tests failed on their assertions: the planted file was in the pushed tree for both cases, and `.gitignore` didn't list the path.
- With the removal skipped (`if not carried and False:`), both planted-file cases failed on `assert 'tests/remote_gate_impact.json' not in {…}`. After restoring the code with Edit, they pass.

- BUILT: R1: on every path where `carry_impact()` carries no impact file, `tests/remote_gate_impact.json` is removed from the scratch commit's temp index (a removal that fails is a fallback); `.gitignore` lists the path; a test checks a planted untracked file stays out of the scratch commit when no map is usable and when the carry fails

## Evidence

- `uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_remote_gate.py -k "planted or impact_path_is_ignored"`, before the fix: 3 failed, each on its assertion.
- `uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_remote_gate.py`, after the fix: 136 passed.
- The same file with `-k planted` and the removal skipped: 2 failed on their assertions.
- After restoring, `-k "impact or planted or carries or narrow"`: 10 passed.
- `uv run --quiet --group dev ruff check .`: all checks passed. `uv run --quiet --group dev ruff format --check .`: 542 files already formatted.
- I ran no git command myself; only the tests run git, inside their scratch repos. I didn't run the full `factory.py check`, since the gate runs next.
