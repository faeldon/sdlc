VERDICT: PASS

The rework made the kept change, and its tests would fail without the fix.

## Notes
- **Kept change (security, `filed` decided from the filer's body):** done. Round 2's tests cover it in three places:
  - `test_a_filed_own_issue_stays_filed_whatever_its_body` is parametrized: the mark removed, and a seed marker planted. It asserts `_closes_report` still says `filed == [10]`. A reading that took `filed` from the body alone would fail it.
  - `test_a_planted_seed_marker_still_gets_the_filed_mark` asserts the exact body `adopt()` writes when a marker was planted. The mark is still written and the filer's text is kept below it.
  - `test_a_planted_seed_marker_takes_no_other_seed` builds two holders by hand and asserts `view()['seeds']`. The entry decides which seed a holder is, not a planted body marker.
- **Ledger backstop:** two tests cover it.
  - `test_a_seed_on_its_own_issue_records_it_in_the_ledger` runs autopilot's `open_seed` path. It asserts `closes: [15]` on the intent and `intent_closes` is `{1, 15}`.
  - `test_open_seed_leaves_the_taken_issue_off_closes` was extended for the same record and for the landing signal's kind.
- **R11 in the landing:** `test_a_filed_own_issue_is_an_issue_signal` is parametrized over `filed` and `filed_unread`. It also asserts that an empty `closes` carries no `issue`, so it can fail both ways.
- **Run:** I ran six of these tests by name in the foreground, with `SDLC_CPUS=2`. The command was `uv run --group dev pytest -q -p no:randomly` with each `tests/...::name`. Nine cases passed in 10.12s. I did not run the gate or any `checks.md` section. `build/round-2.gate.md` says `GATE: PASS`, `Scope: round`, exit 0 (remote).
- **`checks.md`:** the round touched no section, and the four sections are unchanged. Round 1 judged them sound, and I expect them to pass as before.
- **D4:** the builder's logged finding stands. A change opened by hand with `/sdlc:intent` and then built by the factory has no ledger record of its own issue. Only the entry check protects it. The finding is not a test gap, and the builder already logged it.
- NIT: tests/test_register_github.py:1156: `test_a_planted_seed_marker_takes_no_other_seed` has no `tmp_path` or `gh`, so it only exercises `view()`. That is the right level for it, but a case where the entry is missing (the fallback to the body marker the builder describes) has no test of its own. {tests S low}
