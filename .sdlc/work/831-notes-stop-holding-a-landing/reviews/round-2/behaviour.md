VERDICT: PASS

## Notes

- **Kept change from round 1 (notes read from `decision.md` only when `_land_step` finished):** it is fixed, and I did not need to raise it again.
  - `train.py` now sets `mine["notes"] = commit_notes(tree, head)` at the same point `pre` is set. That is the first time the reading meets the commit, and it reads the landing commit's own message.
  - A change with an existing commit gets its notes recorded without going through the commit step. That covers a rerun after a crash and a change a train put back, then landed in a new auto train.
  - After an amend, the notes come from the amended commit's message, so the report and the commit cannot disagree.
  - `unseen_notes()` reads only `mine["notes"]`, skips changes a person's yes covered, and skips landings with no notes.
- **checks.md:** I read each check and ran none.
  - **The approver's prompt defines the unchecked note once:** I expect it to pass. `approver.md` was edited only in its prose, and the round's gate is green.
  - **The land skill reports the notes of a landing nobody saw:** I expect it to pass. The Step 4 and Step 0 wording is in `land/SKILL.md`, and this round changed only `landing.py`, `train.py` and their tests.
  - **No doc says a plain note makes the landing ask:** I expect it to pass. The rework did not touch any doc.
- **Not run:** the whole suite. I relied on `build/round-2.gate.md`, which records `GATE: PASS` for `./check.sh --round --remote`, Scope: round.

## Evidence

I read `build/round-2.gate.md`: attempt 1, verdict PASS, exit 0, scope round. I read `_land_step` in `landing.py`. It still ends in "landed before, its commit made: it stands, and the train stacks it" without re-reading `decision.md`, which is the case the round 1 finding named.

I read `train.py` around line 1550. The reading records `notes` from `commit_notes()`, which runs `git log -1 --format=%B <commit>` and parses the note paragraphs by `NOTES_HEADS`. Its docstring says it reads the message, so a later `decision.md` or an amend cannot make the record differ from the commit.

I ran the note tests across `tests/test_train.py`, `tests/test_land_question.py` and `tests/test_train_lifecycle.py` with `-k note`, using 2 workers. All 10 passed.
