---
id: 831
slug: notes-stop-holding-a-landing
kind: plan
created: 2027-01-02
updated: 2027-01-02
---

# 831 — The approver's notes stop holding up a landing, unless one says something went unchecked · plan

> The builder's plan, written after the build: the files it changed and the order it built them
> in.

## Files to change

- `scripts/run_records.py`: `UNCHECKED_RE`, `unchecked_items()`, and `_note_items()`, the one
  reader both kinds go through, ending a note at a line of either kind (R2).
- `plugins/factory/scripts/landing.py`: `decision_unchecked()`, `land_parts()`'s `unchecked`, the
  `shown` signal read from it alone, the dialog's and the commit's two heads, the question's
  clause, and the heads' names, which the train reads back (R3, R4, R6–R8).
- `plugins/factory/scripts/train.py`: `commit_notes()`, and each entry's `notes`, read from its
  landing commit when the reading first meets it, `unseen_notes()`, and `notes` on the reading
  and the loop's exit JSON (R8).
- `plugins/factory/scripts/run_state.py`: `unreasoned()`'s docstring (R5).
- `plugins/factory/agents/approver.md`: the `- UNCHECKED:` line (R1).
- `plugins/factory/skills/land/SKILL.md`: Step 0's parts and `clear`, Step 4's report (R9).
- `plugins/factory/README.md`, `docs/REFERENCE.md`, `plugins/factory/skills/decide/SKILL.md`,
  `plugins/factory/prompts/mend.md`: the docs (R12).
- `tests/test_factory_decisions.py`, `tests/test_land_question.py`, `tests/test_train.py`,
  `tests/test_train_marshal.py`, `tests/test_autopilot.py`, `tests/test_modules.py`,
  `tests/test_train_lifecycle.py`, `tests/prompts/mend-reason.txt`: the tests and the snapshot.
- `checks.md` (new): R1, R9 and R12.

## Work order

1. The reader (R2), then the landing's parts, signal, dialog and commit (R3–R7).
2. The train entry's notes and the loop's report (R8).
3. The autopilot tests (R10, R11), then the prompt, the skill and the docs (R1, R9, R12).

## Tests

Each requirement's test or check is named in the build report, with the run that showed it can
fail.

## Rollback

`git revert` of the landing commit restores every signal and heading. Commits landed while this was
in place keep `Approver's notes:` paragraphs, which no reader parses; nothing outside the repo is
written.
