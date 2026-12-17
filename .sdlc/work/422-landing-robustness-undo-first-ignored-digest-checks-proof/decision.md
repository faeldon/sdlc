DECISION: ESCALATE

**Why**
Round 2 is all PASS, `./check.sh` is green, and the one fault kept from round 1 (`--stop` offering a reset that would drop landed work) is fixed and tested. D1 still needs you: your intent says an ejection or stop returns a moved change to where it was before the move, but the build does that only when the change already had its own landing commit. In the usual case, where the work was uncommitted, it keeps the change on the newer base, which narrows an approved outcome around a `reset`.

**Open items**
None. No reviewer's CHANGE is unresolved, there is no `notes.md`, and the remaining nits are recorded or weighed minor in `findings.md`.

**Decisions to confirm**
- ESCALATED: D1: This narrows the intent's outcome ("an ejection or stop returns the change to where it was before the move") and turns on when a `reset --keep` may run, so it is a scope and destructive-operation call that only you can make. The builder's reason holds in the code (before the move no commit held the work), and both round-2 reviews of it pass, but your approved wording says otherwise.

**For the person at ship**
- Start with `plugins/factory/scripts/landing.py` (a sensitive path): `_back_to()`, `_put_back()`, and the condition in `_train_stop()` that offers `moved_undo`, which should appear only while the change has no `pre` and no landing commit.
- `test_a_stop_offers_no_undo_that_would_drop_a_landed_commit` sets `pre` before it stops, so the `_landing_commit()` half of that condition has no test of its own (F8, recorded as a nit).
- `plugins/factory/README.md:154` still says an ejected or stopped change goes back to its commit from before the train, without D1's exception (F7, minor).

- IMPACT: patch — fixes to the landing train's undo record, what a build's digest counts and the arbiter's brief; nobody has to do anything differently
