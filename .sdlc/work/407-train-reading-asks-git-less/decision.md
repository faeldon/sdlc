DECISION: READY

**Why:** All nine requirements are met by the reviewers' account. The five round-1 reviewers (code, test, docs, security, behaviour) all returned PASS, and the gate (`./check.sh`) is green. The reading profile fell from 329 to 242 git processes, under R3's ceiling of 316, and the three bounds were lowered as the spec says. No reviewer found a Critical or High issue, and none found a disagreement with the builder. The one decision in `decisions.md`, R1's revision, is ticked as the person's. The build follows it: `notes.md` drops the commit-history check and tells the cuts apart by their `## Cuts` entries.

**Open items:**
- None. The code reviewer's NIT (a docstring note on `_landing_commit`) and the test reviewer's NIT (`log --first-parent -1 main` in the R8 test) are low-value and are already in `findings.md`.

**Decisions to confirm:**
- None. There is no unticked blocking decision and no open default.

**For the person at ship:**
- Look first at `plugins/factory/scripts/landing.py`, which is on the `[review] sensitive` list. The three cuts to read against `notes.md`'s `## Cuts` are:
  - `_landing_commit()` (cut A): one `show` now replaces two calls.
  - `_change_checkouts()` (cut B): the branch now comes from `worktrees()`.
  - `_rebasing()` (cut C): one `rev-parse` takes both `--git-path`s.
- Check the new bounds in `tests/test_train.py`: `READING_GIT_BOUND` is 255 and `TRAIN_GIT_BOUND` is 515. `STEP_GIT_BOUND` stays at 156.
- The new test `test_a_carried_fix_already_made_is_done_with` covers R8.
- No published interface is touched. The reading's JSON, the state file and the records are unchanged.
- After landing, the next real `train --run` should show the same steps in its log as before.

- IMPACT: patch — the train's plain reading starts fewer git processes with identical output; nothing anyone receives changes.

- UNDONE: `tests/machine.py` follow-up (the unticked item) is the one entry below, its text exactly as written in `notes.md`:
- UNDONE: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` (`host0`, `host2`) fails inside a factory builder session. The session sets `BASH_DEFAULT_TIMEOUT_MS=420000` and `BASH_MAX_TIMEOUT_MS=900000`, and the test only sets the variables its case names, never `delenv`-ing the rest, so it reads the session's raised values. It passes with both unset. This change touches nothing in its path. The fix is for the test to `delenv` both before it sets its own. → nit: tests/test_machine.py: make test_a_sessions_bash_timeouts_make_room_for_the_wait delenv both Bash timeout variables first {tests S med}
