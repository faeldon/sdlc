VERDICT: PASS

## Notes

Each section of `checks.md` is read, not run. I expect all three to pass.

- **`## The approver's prompt defines the unchecked note once`: expected to pass.**
  - `approver.md` line 167 gives the form once: `- UNCHECKED: <what no reviewer checked> — <why it is worth seeing>`.
  - Lines 169–170 say "When unsure which kind a note is, use `- UNCHECKED:`".
  - Lines 163–164 say "never a reason to escalate, never an `- ESCALATED:` line, never a look".
  - Line 80 says "as a `- SHOWN:` line, or `- UNCHECKED:` (below)".
  - The form is not repeated anywhere else in the file.
- **`## The land skill reports the notes of a landing nobody saw`: expected to pass.**
  - Step 4 (lines 309–310) reads "List each item of the loop's `notes`, a change no person's yes covered, under its change…".
  - The phrase `notes on what went unchecked` appears exactly once in the skill, in Step 0's `clear` sentence on line 116.
- **`## No doc says a plain note makes the landing ask`: expected to pass.**
  - A whitespace-tolerant scan of `plugins`, `docs` and `scripts` finds no `Shown at landing` and no `notes to see at landing`.
  - The README names `- UNCHECKED:` and `Approver's notes:` (lines 180–182), and so does REFERENCE (lines 4035–4038).

Nothing went unrun, apart from the `checks.md` commands, which I never run.

## Evidence

- **Gate record:** `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, exit 0). I did not run the gate again.
- **Named tests:** I ran `tests/test_land_question.py`, `tests/test_factory_decisions.py`, `tests/test_train.py` and `tests/test_autopilot.py`, the four files the spec's Verification names. Result: 666 passed in 246s, none skipped. Those files hold the R2–R11 tests. They cover the reader, the signal and clear/refuse paths, the escalation rules, the commit text, the train's `notes` report and autopilot's risk and holds.
- **Spec's grep:** `git grep` for `Shown at landing` and `notes to see at landing` over `plugins docs scripts` printed nothing.
- **Other greps:** the greps in Notes above also returned what I expected.
