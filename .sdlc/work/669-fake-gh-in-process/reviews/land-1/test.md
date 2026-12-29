VERDICT: PASS

The landing conflict was one line of `pyproject.toml`. The resolution keeps both sides: 670's reworded `real_processes` marker and this change's new `real_gh` marker. I checked the diff against the rebase base and it is correct. `tests/conftest.py` still reads `real_gh` through `get_closest_marker`, so the marker is declared and used.

`build/land-1.gate.md` shows `GATE: PASS` on attempt 1 (`./check.sh --remote`, exit 0, Tree: unchanged). I ran no tests.

Round 1's test review already passed and the rest of the change is unchanged. The resolution touched no test, no requirement and no check in `checks.md`.

## Notes
- The resolver ran no tests. That is acceptable for a marker-line conflict, because the landing's gate ran the whole suite on the rebased tree.
- `checks.md` is unchanged since round 1, and I ran none of its checks.
