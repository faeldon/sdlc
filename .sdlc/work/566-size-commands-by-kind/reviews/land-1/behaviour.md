VERDICT: PASS

## Notes
- `checks.md`: the change has none, so there is nothing to read or run.
- The gate record `build/land-1.gate.md` shows `./check.sh` with Verdict PASS and Exit 0 on build 90c371a. I did not rerun it.
- The rebase resolved two conflicts in `factory.py`: the helper block after `command_hold`, and `cmd_command_run`. In the merged code, change 560's `slot_free()` early return and 566's `size=command_kind(command)` argument to `command_hold()` both stay, and neither blocks the other.
- The wording change reaches `CAUSE_WORDS["cpu"]` in `sdlc.py`, the board's copy in `board.html`, and the wait's stderr line. All three say "cores reserved".
- I couldn't replay 2026-12-25's history through the new keys. That Outcome bullet is covered only by the unit tests and the gate.

## Evidence
I loaded `factory.py` by path and called `command_kind()` on the shapes the intent names:

| Command | Kind |
|---|---|
| `./check.sh` | suite |
| `uv run factory.py check` | suite |
| `pytest` (no path) | suite |
| `pytest -n auto tests/a.py` | suite |
| `pytest -n 4 tests/a.py` | suite |
| `cd x && pytest -q` | suite |
| `pytest -n 1 tests/a.py` | small |
| `pytest tests/a.py::t` | small |
| `pytest -k foo tests/a.py` | small |
| `ruff check .` | small |
| `git status` | small |

These match the Outcome's classification.

I read the merged diff, `git diff dcde3ee...HEAD`, for the rest:
- `command_hold` passes `size` to `machine_slots`.
- `measured_cores` reads a `suite` command's own rows plus the old untagged ones, and a `small` command's rows only.
- The history trim key is now `(step, level, size)`.
- The wait line now reads `waiting for cores (X of N reserved, load L; this step needs C)`.
- `MACHINE.md` documents the same wording.

I found no conflict-marker leftovers.
