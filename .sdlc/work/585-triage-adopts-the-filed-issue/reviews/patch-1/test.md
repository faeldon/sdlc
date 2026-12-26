VERDICT: PASS

Both patch-1 changes have a test that fails without them, and I found nothing to ask for.

## Notes

- **D5 (the `filed_unread` record):** `test_an_own_issue_closed_before_start_keeps_its_signal` closes #10 before `start`, then checks three things:
  - The ledger holds `[10]`.
  - After the intent's `idea:` line is removed, `closes` says neither `filed` nor `filed_unread`.
  - The landing's `issue` signal still holds.

  Without the new `closed` condition in `record_filed_issue()`, the first assertion fails. The builder's report says it did fail on `None == '[10]'`. I did not rerun that break. The test takes core's real `closes` output, so a change to core's wording fails it. That makes it a real pin on the copied `NOT_OPEN_UNREAD` constant.
- **D6 (a pending adoption ignores a planted marker):** `test_a_pending_adoption_ignores_a_planted_seed_marker` covers the cases that matter:
  - With no `adopt:` key, the body's marker still decides.
  - With the key, the seed goes to the posted entry and `problems()` flags the waiting issue.
  - A reader going through the real `REGISTER_SENDS` store shows the same change in `problems()`.
  - A newly filed seed whose marker the filer planted never lands its entry on the adopted issue (#10).
- **Gate:** `build/patch-1.gate.md` is PASS (`./check.sh --round --remote`, scope round).
- **Tests I ran:** the two new tests, named, 2 passed.
- **`checks.md`:** I didn't read or run it. The builder reports that `accept 585` passed, and the landing runs it.
- NIT: tests/test_register_github.py: the `filed_unread` reasons other than "isn't open", such as an unreadable register, have no test that nothing is recorded. The branch is simple, so the risk is low. {tests S low}
