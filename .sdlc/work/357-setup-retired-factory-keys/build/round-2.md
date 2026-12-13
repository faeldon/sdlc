## Builder report: round 2 of 357, setup-retired-factory-keys (rework)

All three kept changes and the nit are done. The setup_lifecycle, round_tests and machine test files pass by name: 264 passed. I did not rerun the full suite; the gate will. All changes are left uncommitted.

**One thing you should know:** I briefly emptied `tests/test_setup_lifecycle.py` this round. A Python one-off I used to edit it failed partway through its write and left the file at zero lines. I restored it from `HEAD` (`git checkout HEAD -- tests/test_setup_lifecycle.py`) and rewrote the whole 357 test section with this round's fixes. The diff against `HEAD` is purely additive (161 insertions).

**KEPT lines**
- **code, `core.autocrlf` (R7):** `_factory_removed()` now reads `\r\n` as `\n` on both sides, for this comparison only. `proposed` is still built byte for byte from the working file. The new test `test_a_removed_factory_key_waits_for_its_commit_under_autocrlf` turns on `core.autocrlf=true`, commits an LF file and checks out a CRLF copy. It removes the line through `proposed`, then asserts no entry is reported and that `uncommitted` lists `.sdlc/factory.toml`. It failed before the fix (`uncommitted` was `[]`) and passes after.
- **test, R2's `complete`:** this is now its own test, `test_a_deprecated_factory_key_keeps_setup_incomplete`, on the `evals/scaffold.sh set-up` fixture. It asserts `complete` is true before `gate_jobs = 3` is committed to `main`, and false after.
- **test, R6's `proposed` from the working file:** `test_setup_proposes_removing_only_the_keys_line` now adds an uncommitted `mode = 'auto'` line to the base checkout's `factory.toml`. It asserts `proposed` keeps that line and drops only the `gate_jobs` line.

**Nit, R5:** the worktree now commits `[machine]` with `slots = 8` instead of deleting its file. The base branch's `gate_jobs` is still reported from the worktree, which shows the worktree's file never hides it.

The `test_round_tests.py` selection test still passes, so the new tests stay within the `_resolve_trunk` cap. `plan.md` is unchanged and `notes.md` has nothing added. I raised no new decisions this round; round 1's `[default]` on when `FACTORY_KEYS["gate_jobs"]` is dropped still stands.

- UNTESTABLE: none

## Evidence

$ uv run --group dev ruff format scripts/sdlc.py tests/test_setup_lifecycle.py && uv run --group dev ruff check scripts/sdlc.py tests/test_setup_lifecycle.py && git diff --stat tests/test_setup_lifecycle.py
$ uv run --group dev pytest -q tests/test_setup_lifecycle.py tests/test_round_tests.py tests/test_machine.py -n 2
