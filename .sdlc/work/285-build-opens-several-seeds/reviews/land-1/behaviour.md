VERDICT: PASS

## Notes
- I ran `tests/test_factory_seed.py` and `tests/test_nits.py`, which hold the checks the spec names. All 65 passed. The rebase conflict was only in the `description` and `argument-hint` frontmatter of the build skill's `SKILL.md`. `build/land-1.md` says the skills tests passed after it was resolved.
- The gate record `build/land-1.gate.md` reads `GATE: PASS` (`./check.sh`, exit 0).
- The change has no `checks.md`, so there were no acceptance checks to read.
- I ran no live `seed` or `open-seed` against a scratch repo. The spec's R1–R11 checks cover that path, and the tests above exercise it. `open-seed` would run a host's `worktree_setup` command, so I left it to the tests.

## Evidence

$ uv run --group dev pytest tests/test_factory_seed.py tests/test_nits.py -q -n auto
