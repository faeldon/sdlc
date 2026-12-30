VERDICT: PASS

The name clash that `build/land-1.md` reported is resolved in the committed code. The remote-reading function is now `_pull_refusals` (`scripts/closing.py:1611`). It is called at line 1540 and sets `report["pull"]`. 682's `_landing_refusals` (line 2981) stands alone, and its callers at lines 2978 and 4111 still reach it.

## Notes

- **`close-skill-shows-the-pull`**: I expect it to pass. `skills/close/SKILL.md` is in the diff, and `build/land-accept.md` records the same check passing in every attempt.
- **`release-skill-shows-the-pull`**: I expect it to pass, for the same reasons. `skills/release/SKILL.md` is in the diff.
- **`docs-name-the-landing-pull`**: I expect it to pass. `docs/REFERENCE.md` and `AGENTS.md` are both in the diff. The AGENTS.md sentence about close and release also making the pull is the merged text that `land-1.md` describes.
- I ran none of the checks myself.
- The spec names no separate command to run, so I used the change's own tests, which are the closest path.

## Evidence

- `build/land-1.md`, written before the fix, reported 37 test failures from the name clash. The checkout now has a single `_landing_refusals` definition and a distinct `_pull_refusals`.
- I ran `uv run --group dev pytest -q tests/test_base_pull.py -n 2`: 87 passed in 22.9s. Those tests cover the pull report, the refusals, and close's and release's pull.
- `build/land-1.gate.md` shows attempts 1 and 2 as FAIL and attempt 3 as PASS, so the gate record is green. I did not rerun the gate or the full suite.
- `build/land-accept.md` shows the three acceptance checks passing in every attempt.
