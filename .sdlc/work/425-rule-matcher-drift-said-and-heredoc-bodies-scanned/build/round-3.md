I made the one KEPT edit: the guard bullet in `docs/REFERENCE.md` (around line 569) now uses the reviewer's wording. A quoted heredoc fed to a shell is read as the shell reads its script, lines gathered until they parse. From a quote that never closes to the end of the body, or past 200 gathered lines, it is matched on its text, mentions included.

No other file changed, and `plan.md` and `notes.md` are as they were. I reran the two test files that check the docs, and both pass (19 tests). I raised no new decisions.

## Evidence

```
$ uv run --group dev pytest -q tests/test_nothing_local.py tests/test_feature_map.py
```
