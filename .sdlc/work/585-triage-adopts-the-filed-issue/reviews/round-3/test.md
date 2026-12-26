I've read the round-3 rework and its tests, and I'm now writing the verdict.

VERDICT: PASS

Both kept changes are made, and a test covers each fix.

## Notes
- **Closed own issue (security):** this is fixed in two places.
  - `test_a_closed_own_issue_is_filed_unread` closes #10 after the change takes it. It asserts that `_closes_report` gives `filed_unread` containing "#10 isn't open", and that a plain change gets neither field. Without the `filed is None` branch in `_closes_report` the assertion fails. Without the `None` return in `filed_by_someone()` it fails too.
  - `test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal` runs `cmd_start` on a hand-written intent. It asserts the ledger holds `[10]` once, then closes the issue and asserts `landing.land_signals` still adds `issue`. It checks the ledger copy, not just the preflight fields.
  - `test_an_agent_run_records_a_filed_own_issue_without_start` covers the agent path, which autopilot uses. It asserts `record_filed_issue` is called for the change.
- **Docs (REFERENCE `filed` sentence):** the rewrite is in the diff. Its claims match the code and tests: the entry decides, the body mark only adds to it, and `filed_unread` carries a reason. This is a docs finding for the docs reviewer, not a test one.
- **Round-1 and round-2 coverage, still standing:** the earlier tests still cover R11 and the `filed_unread` kind of `issue` signal (`test_land.py:8317`). The two cases are `filed` and `filed_unread`.
- **Gate:** `build/round-3.gate.md` says `GATE: PASS`, `Scope: round`. Attempt 1 ran `./check.sh --round --remote` and exited 0. Attempt 2 ran `./check.sh --round` and exited 0. I ran no test and no `checks.md` section myself.
- **`checks.md`:** the round touched no section, and I expect all four to pass as before.
- NIT: tests/test_register_github.py:1156: `test_a_planted_seed_marker_takes_no_other_seed` has no `tmp_path` or `gh`, so it only exercises `view()`. That is the right level for it, but the fallback to the body's `FILED_MARK` when the member's entry is missing has no test of its own. {tests S low}
