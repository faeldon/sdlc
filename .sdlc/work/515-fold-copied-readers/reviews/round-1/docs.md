VERDICT: PASS

## Notes
- NIT: docs/CONTRIBUTING.md:213: the substring example changed from `_untracked_outside(`/`_all_untracked_outside(` to `_terms(`/`_main_terms(`. Both names exist now, so it is true. It no longer comes from the one history it cited ("502"), but it still illustrates the point. {docs S low}

Done well:
- The diff removes `_unseen_paths`, `_untracked_outside`, `_all_untracked_outside`, the factory's `_terms`, `capped_park` and `shown_items`. A search of AGENTS.md, README.md, docs/ and the factory README finds no other doc naming any of them, so none went stale.
- The `run_records.py` docstrings were updated along with the code. `KEPT_APART` still exists, so AGENTS.md line 82 (the "pairs `tests/test_modules.py` lists in `KEPT_APART`" sentence) still holds.

Read: AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md (the last only by grep for removed names). I also read `intent.md` and the diff.

I did not read `spec.md` or `plan.md`, and I did not check the factory README beyond a grep.
