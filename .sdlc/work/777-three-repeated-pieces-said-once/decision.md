DECISION: READY

**Why:** All three pieces are built. The reviewers' round 1 verdicts are all PASS, and the gate is green. Each new test fails on the old code: the undecodable cost line, the blocking line carrying `(supersedes D<n>)`, and the one-pass rename. The record's callers are covered by existing tests and a structural check in `checks.md`. The two nits are minor and already weighed low.

**Open items:** none. The two nits, F1 (a test name) and F2 (a docstring that lists callers), are `minor` in `findings.md`.

**Decisions to confirm:** none. There is no `decisions.md`.

- SHOWN: `factory.cost_rows()` now skips a damaged cost line instead of raising, and leaves out a row with no `session`. — A bad `costs.jsonl` no longer stops the next agent from starting. `purpose_of()`, `session_moves()` and the trial now get the rows minus any with no `session`. The intent's open questions say none exist in the last 400 closed changes.
- SHOWN: The record's rename path in `land_record.py` is covered by existing tests and a `checks.md` grep, not a new behavioural test. — Only restoring a second copy of the rename would fail that check. It was run by hand and passed. The code reviewer, test reviewer and behaviour reviewer read it, and the test reviewer and behaviour reviewer didn't run it.

**For the person at ship:** Look first at `scripts/closing.py`, where `_ids_renamed()` and `_ids_named()` now hold the one-pass rename. Then look at `scripts/land_record.py`, which now calls `sdlc.closing._ids_renamed` twice, and at `factory.cost_rows()`. No published interface is touched. The "a number is never given twice" contract is unchanged, since only how a new id is written into text changed, not how it is chosen.

- IMPACT: patch — an internal refactor. A damaged costs file is now tolerated, and a blocking line that carries the supersedes words now reads as built.

There is no `notes.md`, so there are no `- UNDONE:` items.
