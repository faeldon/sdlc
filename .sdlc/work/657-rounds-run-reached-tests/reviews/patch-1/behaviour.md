VERDICT: PASS

- FINDING: `git diff 3137d5fe…` against the worktree also lists deletions of the change folder, `tests/impact_gate.py`, `tests/impact_map.py` and `tests/test_impact_gate.py`. These files are on disk and untracked, so the diff isn't a clean view of the round. I reviewed only the three named paths.

## Notes

Both checks in `checks.md` are unchanged in this round, and I expect each to pass.
- **"Nothing builds the map and nothing is added"** (R14): the round touches neither `check.sh`, the workflow, `pyproject.toml`, `uv.lock` nor `impact_gate.py`. In `tests/conftest.py` and `tests/remote_gate.py`, a count of lines that import or quote `impact_map` returns 0.
- **"The docs name the map"** (R15): the round left in place the `impact-map.json` mention that `tests/remote_gate.py` must hold. It still has one match. I didn't touch the docs lines; nothing in this round changes them.

I didn't run the checks. I couldn't run the full suite and didn't need to, because `build/patch-1.gate.md` records a green round check (`./check.sh --round --remote`, exit 0).

## Evidence

I read the diff of `.gitignore`, `tests/remote_gate.py` and `tests/test_remote_gate.py`, and `build/patch-1.md`.

- **The change:** `carry_impact()` now tracks whether the carry actually added the file. On every other path it runs `git update-index --force-remove -- tests/remote_gate_impact.json` on the temp index. Those paths are no usable map, an exception, a failed `hash-object` and a failed add. A planted untracked file that `git add -A` staged therefore never reaches the runner. If the removal itself fails, the gate falls back with exit 75. `.gitignore` also names the path.
- **Tests:** I ran `pytest tests/test_remote_gate.py -k "planted or impact_path_is_ignored or failed_impact_carry or carries_the_impact"`. All 6 passed. They cover the planted file with no usable map and with a failed carry, the `.gitignore` entry, the older failed-carry test, and the carries-only-in-round-mode test. The planted-file tests also assert that the worktree's own file is left in place.
- **Behaviour against the spec:** the removal also runs when no map is usable, so a round the map doesn't narrow behaves as before, minus any planted file. `--force-remove` on a path the index doesn't hold exits 0, so the ordinary case has no new failure mode.
