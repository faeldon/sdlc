DECISION: READY

**Why:** R1–R10 each have a test that fails without the change. Round 1 is all `VERDICT: PASS`, and the gate record reads `GATE: PASS` (`./check.sh`, 4247 passed). The build follows `spec.md`. The one added detail, staging close's register blob even when its plan leaves the text unchanged, is explained in `plan.md`. The only rewritten test, `test_close_and_inbox_commit_keep_both_entries` from 134, is covered by the intent's `reworks: [134]`.

**Open items** (all NITs, none blocking):
- scripts/closing.py:696 (code): if the working register is deleted but `HEAD` still tracks it, the plan runs on an empty string. Leaving the file and setting `register_left` would be safer.
- scripts/sdlc.py:5246 (security): stage `outside` files with `--literal-pathspecs`, so a tracked filename shaped like a glob can't widen the staging.
- docs/REFERENCE.md:517 and skills/ship/conflict.md:70 (code, docs): the added lines run past their neighbours' wrap.
- tests/test_register_lands.py:340 (test): add a comment pinning that `measure` runs before the commit, since the `_another_session_writes` stand-in relies on that order.

**Decisions to confirm:** none. There is no `decisions.md` entry and no open default.

**For the person at ship:**
- Look first at `_close_commit()` in `scripts/closing.py`. It is a `[review] sensitive` path and is where the `Close` commit is built. Check three things:
  - The blob is staged from `HEAD:<reg>`.
  - The working register is written only when it equals `HEAD`'s copy or the re-planned copy has no refusals.
  - `undo()` restores the working register only if close wrote it.
- Then look at `cmd_resolve()`'s `continue` branch in `scripts/sdlc.py`. It now stages every tracked file the worktree changed against the index, outside the conflict, and reports them in `outside`. This is a behaviour change from the old refusal.
- No published interface is touched beyond what the approved spec names. The new report keys `outside` and `register_left` are read only by a person.
- On the next ship that resolves a conflict for real, check that `conflicts.md` lists every file the resolution touched. This is the spec's own Verification item.

- IMPACT: patch — it fixes two bugs: close no longer commits another session's uncommitted register edit, and `resolve --continue` no longer refuses an edit outside the conflicted files. Nothing anyone upgrading has to do differently.

**Undone items:** there is no `notes.md` and no unticked `- [ ]` item, so there are no dispositions to give.
