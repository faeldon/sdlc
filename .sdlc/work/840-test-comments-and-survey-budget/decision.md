DECISION: READY

**Why:** All three items in the intent are built. The docstring no longer states a count, the survey budget test is in `STATIC`, and both limit comments now say what their figure is and name the tests that guard 817's cuts. Both reviewers returned `VERDICT: PASS`, and the gate record in `build/round-1.gate.md` is a PASS. The three `checks.md` sections ran red before the edits and green after. The diff touches only test comments, one docstring and one list entry. The limits keep their values, 267 and 187.

**Open items:** None.

**Decisions to confirm:** None. The folder has no `decisions.md`, so there are no blocking decisions and no open defaults.

- SHOWN: Neither reviewer checked that the five tests named in the new `tests/test_train_gate.py` comments actually guard 817's cuts — both only confirmed the tests exist, and the code reviewer ran no tests.
- IMPACT: none — only test comments, one docstring and one static-gate list entry changed, and no host receives anything different.

**For the person at ship:** Look first at the comments above `READING_GIT_BOUND` and `STEP_GIT_BOUND` in `tests/test_train_gate.py`, then the one added line in `tests/static_gate.py`. No published interface is touched. The intent's *Contracts* is "none".

**Undone items:** `notes.md` doesn't exist, so there are no unticked `- [ ]` items to dispose of.
