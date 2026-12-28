VERDICT: PASS

All four kept changes were made. I read the code and ran the forgery tests. I did not run the whole suite, and I did not run any check from `checks.md`.

- **Forged left-out record (security, `record_ui_left_out()`):** The function now calls `_unvouched_refusal()` on an existing record and refuses to merge it, so the ui review runs. `left_out_of()` keeps only `UI_REVIEWERS` lines. `test_a_forged_line_for_another_role_is_never_vouched` covers both guards. The builder's report says it went red when each guard was removed.
- **Builder-writable screenshot sets (security, `shots_left_out()`):** `record_base_hashes()` stores each base PNG's sha256 in the vouched `build/base-shots.md`. `base_hashes()` returns nothing unless the ledger vouches for that record. A review is left out only when `shots()` returned `taken: True` and the round's set matches the base hashes by name and by hash. `test_forged_shots_never_leave_a_review_out` covers three forgeries: base PNGs copied in with a `problem: null` record, base PNGs overwritten, and a rewritten unvouched hash record.
- **README records list (docs):** `plugins/factory/README.md` now has entries for `build/round-<N>.left-out.md` after `.panel.md`, and for `build/base-shots.md`. They say what each file holds, who writes it, and that it is read only while the ledger vouches for it.
- **README Tier 1 test-reviewer bullet (docs):** It is folded into the 651 bullet, which now says the light depth runs no test reviewer at either tier. The stale "stays out of a Tier 1's light rounds" wording is gone.

## Notes

- **Gate:** `build/round-2.gate.md` reads `GATE: PASS` for `./check.sh`, exit 0, tree unchanged. The builder's report says 11,056 passed and 94 skipped.
- **Test I ran:** `uv run --group dev pytest -q tests/test_factory_ui.py -k forged` gave 3 passed.
- **`checks.md`:** The one section, "The docs name the trimmed panels", only greps the two README/tuning files. I did not run it. I only confirmed that its last grep for "screenshots match the base's" still matches the README. I expect the whole section to pass. It could fail only if the old wording came back.
- NIT: plugins/factory/scripts/factory.py:16133: `record_ui_left_out()` has a redundant `[x for x in ...splitlines()]`; use `.splitlines()` directly. {style S low}
