I'm finishing the approval review: all six round-1 reviews passed, and I've checked the `hold` code and the intent template. Writing the decision now.

DECISION: READY

**Why:** The one review round is all `VERDICT: PASS`, the gate is green (`./check.sh`, exit 0), and the code and test reviewers found code and a test for each of R1–R14. What's left is five nits recorded as minor in `findings.md` and a few UX wording notes, and nothing suggests the spec was wrong.

**Open items:** none. No reviewer asked for a CHANGE.

**Decisions to confirm:** none. The change folder has no `decisions.md`, and the prompt names no open default.

**For the person at ship:**
- **Look first at `plugins/factory/scripts/factory.py`:** `cmd_hold()` and `set_depends()` edit a change's `intent.md` in place. Then look at `waits_on()` and `named_paths()`, which decide what gets proposed.
- **New interfaces, as the spec has them:**
  - The `factory.py hold` command (R6, R7).
  - The `runs/held.md` record (R6, R11).
  - The dialog's `yes, hold until … land` answer, and the one answer each form moves to typed (R3).
  - `waits_on` and `held` on `status` records and board cards, with their wait lines (R12, R13).
  - The build skill's new `Bash(... hold *)` rule (R14).
- **Choices the spec-writer left for you (`runs/spec-questions.md`), built as drafted and not in a ledger:**
  - You can't decline a proposed dependency and still hold; the only way past a proposal is `yes`, which builds now.
  - A held change whose wait is over doesn't move to Needs you.
  - `hold` doesn't sync the issue.
- **Small things worth knowing:**
  - With one dependency the answer reads `yes, hold until 001 land`, which is the spec's literal wording.
  - A trailing comment on a `depends_on:` line is read as ids, and a hold would write them back (F1). The shipped intent template has no such comment.
  - No screenshot shows a held card, so the UI and UX reviewers judged it from the code.
  - The spec's live checks of the dialog and board, and the paid skill cases, weren't run.

- IMPACT: minor — build can now open a change and hold it until its dependencies land, and `status` and the board show the wait.
