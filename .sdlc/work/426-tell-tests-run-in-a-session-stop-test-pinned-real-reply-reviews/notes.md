# Notes

- [x] `_train_stop()`'s `committed = mine.get("pre") or _landing_commit(tree, name) is not None` → nit: 2026-12-17-21
  (`plugins/factory/scripts/landing.py`): the `pre` half is redundant. A change with `pre` set is
  put back to `pre` (`_back_to()`), which is its landing commit, so `_landing_commit()` is already
  true there; no test can fail on deleting it. Drop it to `_landing_commit(...) is not None`
  alone, in a change that may touch production code (426 touched none).
