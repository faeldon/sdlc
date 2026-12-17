DECISION: READY

**Why:** All five reviewers returned PASS in round 1, and the gate record shows `./check.sh` exiting 0. The change does what the intent says. `_tree_changed()` now makes a second `git diff` over the change's own `checks.md`, `plan.md` and `intent.md`, and `_train_reading()` passes it the change name. The new test lands a train of one whose fix edits only `checks.md`. The builder saw it fail before the fix, with "gate named twice", and pass after. No Critical or High finding is open, and there is no disagreement between a reviewer and the builder. `notes.md` and `decisions.md` don't exist for this change.

**Open items:**
- None open. The test reviewer's nit (tests/test_train.py:3973) isn't in `notes.md`. It says no test shows that a fix touching only another path under `.sdlc/work/` is still taken as no change. It also says only `checks.md` is exercised, not `plan.md` or `intent.md`.

**Decisions to confirm:** none. There are no open defaults and no blocking decisions.

**For the person at ship:**
- Look first at `_tree_changed()` in `plugins/factory/scripts/landing.py`. The second `git diff --quiet` has to stay a call of its own, because an exclude pathspec wins over a path named beside it.
- Also check the call site in `_train_reading()`'s amended-commit check.
- `landing.py` is on `[review] sensitive`, so the landing will ask a person.
- No published interface is touched.
- None of the reviewers ran the test against the old code. The builder's own record is the evidence that it fails before the fix.

- IMPACT: patch — a landing fix to a change's own records now lets the train continue instead of stopping. Nobody holding the previous release has to do anything differently.

No unticked `- [ ]` items exist in `notes.md`, so there are no UNDONE lines. The prompt names no irreversible paths, so there are no RECOVER lines.
