VERDICT: PASS

Running the path against the rebased diff showed no failures. These are the results:

- `sdlc.py checks 511` lists the three checks with `warnings: []` and `problems: []`.
- The 78 selected tests in `test_acceptance`, `test_train`, `test_land` and `test_prompts` pass. They include the train fixture runs for `SDLC_BASE` and `merge-base`, and the landing warning and approve-prompt tests.
- The land-2 resolution kept the 512 side's single `land_shown()` plus 511's docstring edit. It left no conflict markers and no `land_blocks`, so it matches `build/land-2.md`.
- The land-2 note about `8a6794f92` not being an ancestor is the script's to catch at the close, not a finding.

## Notes

I read the checks in `checks.md` and did not run them. I expect all three to pass:

- **The builder names SDLC_BASE:** `plugins/factory/agents/builder.md` lines 134–140 hold all four strings. They are the quoted `"$SDLC_BASE"` with "never `git merge-base`", the `git diff --quiet "$SDLC_BASE" -- <file>` example, the by-hand `SDLC_BASE=$(git merge-base HEAD <base>) sh -c` line, and "passes silently".
- **The reference states SDLC_BASE:** `docs/REFERENCE.md` lines 1370–1375 hold "Every check `accept` runs is told `SDLC_BASE`", "variable is unset" and "is warned about (the `warnings` of `checks`, `accept`". `accept --base <commit>` is there once.
- **Ship shows the warnings:** `skills/ship/SKILL.md` line 153 holds both strings.

I did not rerun the gate, which is the record in `build/round-1.gate.md`. I also did not run `accept 511`, so the spec's `base` and `warnings` output for this change is untested.

## Evidence

```
$ uv run --quiet --script scripts/sdlc.py checks 511 2>&1 | head -40
$ uv run --group dev pytest -q -n 2 tests/test_acceptance.py tests/test_train.py tests/test_land.py tests/test_prompts.py -k "SDLC_BASE or sdlc_base or merge_base or base or warning or approve" 2>&1 | tail -8
```
