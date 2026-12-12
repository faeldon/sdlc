Both conflicts are resolved and the tests pass; I'm writing up the report now.

Both changes are kept: 342's cost split by plugin version and 344's rework split by cause. Nothing had to be dropped from either, and I edited only the two named files.

**`scripts/retro.py`**
- **Helpers:** 342's `_cost_group`, `_plugin_version` and `_version_order` and 344's `_rework_causes` were added at the same spot. All four are kept, unchanged.
- **`_cost()` docstring:** it now describes both `per_version` and the rework split by cause. The function body had no conflict.
- **`_cost_text()` docstring:** it now lists both additions.
- **`_cost_text()` return:** the order is tier table, plugin-version table, waste share, `Rework by cause:`, by role, by model. I kept 342's filter that drops an empty part, which happens when no landed change has dollars. The rework line still comes right after the waste line, as 344's R9 requires, and the version table still follows the tier table.

**`docs/REFERENCE.md`** (*Retrospectives*, the `cost` paragraph)
- 342's `per_version` text and its wording for `waste`, `by_role` and `by_model` are kept. The two sides said the same thing about the latter, so it appears once.
- 344's `waste.rework_causes` description follows it.
- I reworded the last sentence so the *Cost* section mentions both the version table and the `Rework by cause:` line.

I found nothing else to report. I ran `tests/test_retro.py` and `tests/test_modules.py`, not the full suite, which the gate runs at the train's tip.

## Evidence

$ ! grep -n -E '^(<<<<<<<|=======$|>>>>>>>)' docs/REFERENCE.md scripts/retro.py && uv run --group dev ruff check scripts/retro.py && uv run --group dev ruff format --check scripts/retro.py
$ uv run --group dev pytest -q -n auto tests/test_retro.py tests/test_modules.py
