I resolved all three files by keeping both sides, and `tests/test_bugs.py` and `tests/test_retro.py` pass (445 tests). I did not run the full suite.

**`scripts/retro.py`** (the `escapes` table text): I kept 429's `_readings_text(...)` first, then `_sources_text(...)`, then 428's `_by_hand_text(...)`. The final `# fmt: skip` stays. Each change's appended section is still there, in that order.

**`tests/test_bugs.py`**
- **Zero-figures fixture:** the `window` dict keeps 428's `by_hand` block and 429's `older` and `unplaced` keys.
- **Trend test:** the keys the test filters out of `rate["window"]` are now `("by_way", "by_hand", "older", "unplaced")`. That covers both changes' new readings, and the core `escapes`/`changes`/`rate` assertion is unchanged.

**`tests/test_retro.py`**: both sides added a separate test section here. I kept 428's "stages run by hand" section and 429's "each record read once" section, one after the other, and removed the markers.

I changed nothing beyond the three conflicted files, and noticed nothing to flag.

## Evidence

```
$ uv run --group dev ruff format --check scripts/retro.py tests/test_bugs.py tests/test_retro.py
$ uv run --group dev pytest -q -n 2 tests/test_bugs.py tests/test_retro.py
```
