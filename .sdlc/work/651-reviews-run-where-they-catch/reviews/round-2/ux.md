VERDICT: PASS

This change affects the factory's review panels and has no page flow of its own. The only page in the shots is the board, and the change adds a short "left out <roles>" label to its review step. I found nothing that blocks the person.

Both rework points from last round are fixed in the code and the README:
- **Forged left-out lines:** `record_ui_left_out()` now refuses a record the ledger doesn't vouch for. `left_out_of()` reads only roles in `UI_REVIEWERS`, so a forged line for another role leaves that role expected.
- **Forged shots:** `build/base-shots.md` is a new vouched record of the base set's hashes. A review is left out only when `shots()` took the round's set in that call and every PNG matches the vouched hash. A set reused from disk never counts.
- **README:** the records list now has entries for `round-<N>.left-out.md` and `base-shots.md`. The test-reviewer rationale is folded into the 651 bullet at ~1999.

## Notes
- **Read:** the 1280x800 board screenshot, `intent.md`, `factory.py` 16060–16189, the README records list and test-reviewer lines, and the board's left-out grep.
- **Not read:** the 390x844 screenshot, the spec, `decisions.md`, the gate record and the tests. I did not confirm the new tests for each forgery.
- **Not seen:** error and unvouched states in the board. The code shows the left-out label only for a vouched record, and otherwise the role stays expected, which is the safe reading.
- **Wording:** `SHOTS_MATCH` ("its screenshots match the base's on every page and width") says why a review was left out in the person's terms. The board's "left out ui, ux" names the roles the same way each time.
- **Done well:** each left-out review is named with its reason on the board and in the panel. A missing or unvouched record fails safe, so the review runs and nothing is skipped without saying so.
