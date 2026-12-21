`landing.py` is merged and the markers are gone. One test fails: `test_the_factory_build_and_land_skills_stay_under_their_budgets`. The `sdlc-factory:land` `SKILL.md` is 33962 bytes against a 33000 budget. I didn't edit that file, so I can't say whether the overrun comes from 510 or 511 or from stacking them.

**`plugins/factory/scripts/landing.py`**: the only conflict was the `land_shown()` / `land_blocks()` docstring.
- **From 510 (HEAD):** `land_shown()` now joins the blocks that the new `land_blocks()` returns, with its two docstrings.
- **From 511:** the `land_blocks()` docstring now includes "and a check's `warning` on the line after its command, 511 R7".
- **511's code:** the `warning` line in the checks listing was outside the conflict and merged cleanly. It is still there.

**Left alone:** the over-budget `SKILL.md` above. It needs a trim or a raised budget, so it's for the person to decide.

## Evidence

```
$ grep -n -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/scripts/landing.py
$ uv run --group dev pytest -q tests -k "land" -x -n 2
$ uv run --group dev pytest -q tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
$ uv run --group dev pytest -q tests -k "land_blocks or land_shown or warning" -n 2
```

The `grep` found no markers, which is its non-zero exit, and I ran it unnegated inside a longer command. The `-k "land"` run and the budget test failed as described above.
