DECISION: READY

**Why:** The two-line change to `next_up()`'s `nits` rule leaves out any nit already in `taken_ids`, the set the theme groups and `startable` use. All three reviewers passed round 1, and the gate record is PASS. The new test covers a theme with every nit taken, a theme with one of two taken, and an untaken theme. It checks both `next_up()` and `status --json`. It failed before the fix and passes after it, and the builder showed this by reverting the fix. Nothing suggests the intent was wrong.

**Open items:** none. All three reviewers gave PASS.

**Decisions to confirm:** none. There is no `decisions.md`, so there are no blocking decisions or open defaults.

**What the person should see at the landing**
- SHOWN: docs reviewer's NIT on `docs/REFERENCE.md:941`. It suggests a half-sentence saying a nits line counts only nits no open change or draft takes. It's cosmetic, and the intent limited the change to two files.
- SHOWN: the behaviour reviewer saw no `nits` lines in this worktree's own `status --json`. It read that as consistent with the change, not as proof. The new test is the proof.

**For the person at ship:** look first at the `nits` rule in `next_up()` in `scripts/sdlc.py`, which carries a `# 506` comment, and at `test_the_nits_lines_leave_out_the_nits_an_open_change_takes` in `tests/test_next_up.py`. No published interface is touched, because the intent's *Contracts* is none.

- IMPACT: patch — `status` and the board's register stop listing nits an open change already takes, which is a fix to what someone holding the previous release sees.

**Undone items:** `notes.md` doesn't exist, so there are no unticked `- [ ]` items to dispose of.
