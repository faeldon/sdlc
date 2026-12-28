VERDICT: PASS

No CHANGE items. All four findings kept from round 1 are fixed in the rework, and I found nothing new.

## Notes

The gate record `build/round-2.gate.md` is `GATE: PASS` (`./check.sh`, exit 0, tree unchanged). I didn't rerun the gate.

How each kept finding now stands:
- **Security, `record_ui_left_out()` merging a forged record:** fixed. It now calls `_unvouched_refusal()` on an existing record first and refuses to merge it. `left_out_of()` keeps only `UI_REVIEWERS` roles. `test_a_forged_line_for_another_role_is_never_vouched` covers it. A forged `code` or `security` line stays unvouched and the role stays expected.
- **Security, `shots_left_out()` trusting builder-writable PNGs:**
  - **Base hashes:** `take_base_shots()` now records each PNG's sha256 in the vouched `build/base-shots.md`.
  - **Leave-out rule:** a review is left out only when `record["taken"]` is true (the set was shot in this call, not reused) and every round hash equals a vouched base hash.
  - **Tests:** `test_forged_shots_never_leave_a_review_out` and its neighbours cover both forgeries.
- **Docs, the README records list:** the list now has entries for `round-<N>.left-out.md` and `base-shots.md`. They say what each holds, who writes it, and that it is read only while the ledger vouches for it.
- **Docs, the stale "test reviewer stays out of a Tier 1's light rounds" line:** `grep` no longer finds it in the README.

Expectations for each `checks.md` section, from reading it against the code. I didn't run any of them.
- **"The docs name the trimmed panels":** I expect it to pass.
  - The first four `grep … && false` lines should find nothing, which matches my reads of the README and `tuning.py`.
  - The fifth line should find "screenshots match the base's" in the README, which my read confirmed.

## Evidence

- I read `build/round-2.gate.md` (PASS) and `checks.md`.
- I read `shots_left_out()`, `record_base_hashes()`, `base_hashes()`, `record_ui_left_out()` and `left_out_of()` in `factory.py`. They match the fixes the round-1 findings asked for.
- I ran the five `checks.md` greps by hand, as plain `grep` calls and not through the check runner. Four of the five phrases came back absent, and "screenshots match the base's" was found.
- I read the README's records list around line 1405, which has the new entries.
- I ran `pytest tests/test_factory_ui.py -k "left_out or forged or match or base"` with 2 workers. All 8 passed.
- The spec names no separate command to run. The closest end-to-end path is those tests, which exercise `agent` emitting `left_out` and `verdicts` reading it.
