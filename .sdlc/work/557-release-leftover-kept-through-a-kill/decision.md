DECISION: READY

**Why:** The record naming the leftover as `pushed` is now written before the ref moves, and the four stop points around those two writes are tested, as is the refusal of a commit release never pushed. All reviewers passed in round 1, and the gate's second attempt passed on `./check.sh --round`. The one gap they raised is in the question's wording when the plan changes after a stop, and it predates this change.

**Open items**
- None. No reviewer raised a CHANGE.

**Decisions to confirm**
- None. The change has no `decisions.md`.

**For the person at ship**
- Look first at `scripts/closing.py`: `_propose_release()` and `_make_release()`. The `update-ref` now runs after the record is saved, on every pass, and a refused ref move stops the run before the push.
- The new order widens the wording gap slightly. A stop at the ref's move, followed by a changed plan, now asks without "in place of `<sha>`". The commit it replaces is still only release's own.
- The tests are in `tests/test_release_pull_request.py`, beside 543's leftover tests, not the `tests/test_pull_request.py` the intent names.

- IMPACT: patch — a release proposal killed partway is now finished by the next `/sdlc:release` instead of being refused over release's own leftover commit.

**Undone items**
- UNDONE: `_release_question()` names a leftover commit it replaces ("in place of `abc1234`") only with no release record. A proposal stopped after its record and before its push, then asked again on another plan, replaces the leftover without the question naming it. Read in the code, not run; the same before 557. → nit: scripts/closing.py, tests/test_release_pull_request.py: Release's question names the leftover it replaces after a stopped proposal too {robustness S low}
- UNDONE: pre-existing: scripts/closing.py:4333: `_release_question()` says "in place of `<sha>`, which an earlier release left there" only when there is no release record. A proposal stopped after its record and before its push, then asked again on another plan, replaces the leftover without the question naming it. The builder's `notes.md` records this too. I read it in the code and did not run it. → dropped: the same gap as the first item, which is filed as a nit
- UNDONE: pre-existing: scripts/closing.py:4334: the release question names the leftover commit it replaces only when there is no release record, so a proposal stopped after its record and before its push, then asked again on another plan, replaces that commit without saying so. The builder's `notes.md` records it too. I read this in the code and did not run it. → dropped: the same gap as the first item, which is filed as a nit
