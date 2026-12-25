VERDICT: PASS

- FINDING: `command_kind()` calls `pytest -k foo` and a `cd x && pytest -q` chain "suite", which is conservative. The intent's open question raised `-k`, and the plan should name it if the builder meant it.

## Notes
- The worktree holds no `checks.md`, so there were no acceptance checks to read.
- The gate record `build/round-1.gate.md` is PASS (scope: round, exit 0). I didn't rerun it.
- I didn't run the full-suite replay of 2026-12-25's history (about 1 core small, about 10 suite). The unit tests cover the key separation.

## Evidence
- I loaded `factory.py` by path and ran `command_kind()` on each shape the intent names.
  - `./check.sh`, `./check.sh --round`, `uv run python factory.py check`, bare `pytest`, `pytest -n auto` and `pytest -n 4 tests/a.py` all gave `suite`.
  - `pytest -n 1 tests/a.py`, `pytest tests/a.py`, `ruff check .` and `git status` all gave `small`.
- I ran 149 tests from `tests/test_machine.py` and `tests/test_gate_queue.py`, selected by `-k "kind or command or cores or reserved"`, with `-n 2` under `SDLC_CPUS=2`. All passed.
- The `machine_pool.py` diff matches the Approach:
  - **History rows:** each carries `size`, and the trim keys on `(step, level, size)`. Untagged rows form their own key.
  - **Suite reads:** `measured_cores` lets a suite also read untagged rows.
  - **Wait line:** it now reads "N of M reserved, load X; this step needs Y".
  - **Cause wording:** `CAUSE_WORDS["cpu"]` is `cores reserved`.
