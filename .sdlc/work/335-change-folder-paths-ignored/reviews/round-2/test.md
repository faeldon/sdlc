Both changes kept from round 1 are now in the tests, and the file's 15 tests pass; I'm writing up the verdict.

VERDICT: PASS

## Notes

**Kept changes, both made**
- **R9, files actually in the folder:** `test_ship_refuses_an_ignored_plugin_file_no_probe_names` ignores only `round-2.md`, which no probe names. Only the on-disk scan can catch it, so the test fails if `_ours` always returns False.
- **R10, non-dotted host file:** `test_ship_ignores_a_hidden_ignored_file` now ignores and writes `Thumbs.db`, then asserts exit 0 and that it isn't staged. It fails if `_ours` accepts every non-dotted path.

I judged both from the code and did not re-run the builder's temporary edits to `_ours`.

**Nits handed to the builder, both made**
- The `nowhere` case now asserts that the real `folder_ignores()` fills `errors`.
- The probe test now asserts core's names and `RECORD_PROBES`.

**Round-1 nits**
- This one is still true:
  - NIT: tests/test_folder_ignores.py:209: R5's `work.ignores: null` and R11's silence on None are only asserted for `analyze`, not for `config` or `readiness` {tests S low}
- I'm dropping the other, about a repo that ignores `.sdlc/work/` getting just one `ignored` problem from `analyze`. The existing `test_check_flags_an_ignored_work` (`tests/test_sdlc.py:853`) already asserts exactly `["ignored"]` for that repo.

**Run**
- The gate record `build/round-2.gate.md` is PASS (`./round-check.sh`, `Scope: round`, exit 0, tree unchanged). Its last 80 lines hold only plugin validation output, so they show no test count.
- `uv run --group dev pytest -q tests/test_folder_ignores.py` gave `15 passed`.

The change has no `checks.md`, so there are no acceptance checks to judge.
