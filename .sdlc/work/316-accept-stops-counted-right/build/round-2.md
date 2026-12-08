I made the one kept change, and the docs tests pass.

- **KEPT (docs, `docs/REFERENCE.md:1668`):** added the reviewer's clause to the `accept_stops` paragraph, right after the `By: autopilot` clause: "a loop's attempt recorded before its `By:` line existed can't be told from a person's, and is counted". So older landings in a retrospective are still overcounted, and the doc now says so. I also rewrapped the paragraph's last lines, since round 1 had left one line well past the width the rest of the file keeps.

Nothing else changed. `plan.md` and `notes.md` are unchanged, and no code was touched. I ran three doc test files: `test_factory_docs.py`, `test_feature_map.py` and `test_nothing_local.py`, which checks that nothing names a project or a home path (48 passed).

## Evidence

$ uv run --group dev pytest -q tests/test_factory_docs.py tests/test_feature_map.py tests/test_nothing_local.py
