VERDICT: PASS

The change does what the intent says. `tests/conftest.py` now sets `GIT_TEMPLATE_DIR` for the whole session to a folder holding only empty `hooks/` and `info/`. The new tests show that an init writes no sample hooks, no `description` and no `info/exclude`. They cover an init in a test, a bare init, and an init in a child process. A hook written into a new repo still runs.

## Notes
- **Spec:** it is a Tier 1 change, so I used the intent's Approach as the spec. No spec path or CLI command applies, so I ran the change's own new tests.
- **Gate:** the landing gate record, `build/land-1.gate.md`, is green. The round gate record, `build/round-1.gate.md`, is green too and was not rerun.
- **Scope:** the diff touches only `tests/conftest.py`, `tests/test_git_template.py` and `docs/CONTRIBUTING.md`, apart from the change's own folder. Nothing in `scripts/` or `plugins/` changed, as the constraints require.
- **`checks.md`:** this change has none, so there is nothing to read or run.
- **Measure:** I did not re-measure files created or wall time. The build report holds the before and after figures.

## Evidence

```
$ uv run --group dev pytest tests/test_git_template.py -q -p no:cacheprovider
```
