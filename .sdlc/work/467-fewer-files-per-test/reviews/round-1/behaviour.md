VERDICT: PASS

The change does what the intent says. `tests/conftest.py` sets `GIT_TEMPLATE_DIR` once per session, and a new `tests/test_git_template.py` proves the result. No script or plugin code changed, and the grep for `GIT_TEMPLATE_DIR` under `scripts` and `plugins` found nothing, so a real gate never gets the variable.

## Notes
- `checks.md` doesn't exist for this change (the folder holds only `intent.md`, `plan.md`, `decisions.md`, `build/` and `runs/`), so there are no acceptance checks to read.
- I read the gate record, `build/round-1.gate.md`: it is green, and its scope is the round check. I didn't run the gate again.
- The intent names no end-to-end command, so I ran the closest path its own tests exercise. That was the new template test file plus `tests/test_train.py`, which writes a hook. Together they gave 289 passed and 1 skipped.
- I did not re-run the builder's before/after file counts, because the 7-worker full-suite runs behind them are heavy. The builder's report gives 212,167 files before and 153,587 after, and 0 sample hooks after.
- The builder's wall-time figures (401 s before, 383 s after) are one run each, and the builder itself calls the difference noise.
- The builder's two open decisions are marked `[default: …]`, so they don't block. They are leaving out the shared template repo, and putting empty `hooks/` and `info/` folders in the template instead of editing the tests that write hooks. I agree with both.

## Evidence
```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_git_template.py tests/test_train.py -n 2
$ grep -n "GIT_TEMPLATE_DIR" -r scripts plugins | head
```
