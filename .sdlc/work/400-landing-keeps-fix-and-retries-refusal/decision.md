DECISION: READY

**Why:** All 15 requirements have code in the diff. Every test the spec names exists, and every reviewer returned PASS. The gate record shows `./check.sh` green. The reviewers found only low nits. Nothing is open at Critical or High, and no reviewer disagreed with the builder. The spec is not in question. `decisions.md` has no open ledger lines, so there are no defaults to settle.

**Open items**
- None are unresolved CHANGE items.
- Nit (code reviewer): a comment in `landing.py` at about line 3357, on why the retry's in-memory clear is harmless.
- Nit (code reviewer): a docstring note on `_carry_fix`, at about line 3643.
- Nit (test reviewer): add a carried-then-`FIX: ALREADY MADE` test case.
- Nit (security reviewer): tie the carried file to the train's `began` stamp.
- Nit (docs reviewer): add the carried-fix hold to the AGENTS.md autopilot paragraph.

These are small and optional. They don't block landing.

**Decisions to confirm:** None.

**For the person at ship**
- Look first at `_put_back()` and `_carry_fix()` in `plugins/factory/scripts/landing.py`. They hold the new restore and `git rm` of the change's own `FIX_DOCS`.
- Next, look at `_train_reading()`'s refusal-retry branch and `_worktree_print()`.
- Then look at `land_batch()` in `autopilot.py` for the new hold.
- `landing.py` and `autopilot.py` are on `[review] sensitive`.
- No published interface needs the person's approval. Each reviewer's account of the diff touches none.
- The spec's Verification names one manual check: a real landing with a fix, then an ejection, then a rerun. The rerun should show the `Carried fix:` line and make the fix again. A second rerun after removing a stray file should go on at `stack`.

- IMPACT: patch — a landing now keeps a fix through an ejection and retries a refusal whose cause is gone. Neither adds a command or a key, and nothing a holder of the previous release must change.

- UNDONE: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` reads the runner's own `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`: run from a Claude Code session that sets them, its `{}` and `x` cases fail. It should `monkeypatch.delenv` both before setting the host's. Not this change's. → nit: tests/test_machine.py: test_a_sessions_bash_timeouts_make_room_for_the_wait should delenv the runner's BASH timeout vars {tests S med}
