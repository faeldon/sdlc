# 338 — notes

## Line counts

- `plugins/factory/scripts/factory.py`: 10,802 lines before (this checkout's base; the intent's
  10,784 was an earlier count), 10,044 after: 758 fewer.
- `plugins/factory/scripts/holding.py`: 844 lines (its docstring, imports and binding included).

## Left for later

- [x] `factory.py` binds `SINCE_RE` and `FENCE_RE` twice each; the later binding is the one in → seed: 2026-12-12-2
  force, which `held_record()` and `_md_spans()` read as `factory.<name>`. Unchanged here (spec,
  *Never*); worth a seed of its own.
