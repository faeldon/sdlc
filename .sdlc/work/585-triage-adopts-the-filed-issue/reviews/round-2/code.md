VERDICT: PASS

The round-1 security finding is fixed. A filer can no longer clear the landing's `issue` signal by editing their issue body.

- **Entry comment, not body.** `filed_from_itself()` reads the member's entry comment, which the filer can't edit. `filed_by_someone()` and `adopt()` both use it, so deleting `<!-- sdlc:filed -->` or planting a seed marker no longer clears `filed`.
- **Seed id from the entry.** `view()` takes a seed's id from the member's entry. It falls back to the body marker only while no entry is posted. A planted marker can no longer take another seed's id.
- **Ledger backstop.** `factory.record_own_issue()` adds the change's own number to the ledger's `closes` record. `intent_closes()` then still names it, so `land_signals()` fires `issue` through the 219 path, the one a branch can't edit. Open-seed calls it. Autopilot calls it too, and holds the change if the write fails.

The record is skipped only when the group's `Issue:` numbers don't include the change's own number, which is the case where nothing was dropped from `closes:`.

## Notes

- NIT: scripts/sdlc.py:13165: `recorded_issues()` calls `holder_of()` once per entry, and each call goes through `_holders()` and `view()`. If those hit the cached copy it costs only parsing; if not, it is one listing per entry. I didn't verify this further. {robustness S low}
- Done well:
  - The ledger record sits beside the existing `record_closes` path, so there is no new trust mechanism.
  - Each fix has a test that goes red when the fix is broken: removed mark, planted marker, open-seed record, autopilot record.
  - The builder's FINDING is correct and fair. A change opened by hand gets no ledger record, but its `filed` still rests on the member's entry. The remaining exposure is a branch editing its own `sdlc.py`, which the landing already trusts for every other risk signal.
- Ran: `test_a_filed_own_issue_stays_filed_whatever_its_body`, `test_a_planted_seed_marker_still_gets_the_filed_mark`, `test_a_planted_seed_marker_takes_no_other_seed` and `test_a_seed_on_its_own_issue_records_it_in_the_ledger`. All 5 collected cases passed (the first is parametrized).
- I read the round-2 gate record (PASS, scope round). I did not run the gate.
