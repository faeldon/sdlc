VERDICT: PASS

## Notes

The rework makes the change kept last round, so none of it is raised again:

- **First landing.** In `_land_step()` at `stage: test`, the landing now reads `round_owners()` once and stops while it is `None`. It refuses with `ROUNDS_UNREAD` and gives no plain line (landing.py:3549–3550). That happens before `_ship_args()` runs, so a patch round's own untracked file is never called a stray, and the "remove each, or stage it with git add" advice never reaches the board.
- **Rerun after a failed commit.** The same check is at landing.py:3604–3605.
- **No `patch_unamended()` check.** The builder left it out, and that holds up: `round_owners()` returns a dict, not `None`, when there are no rounds to read (round_edits.py:168–169). So a change with no patch rounds is never refused this way.
- **One wording.** `ROUNDS_UNREAD` is now a constant, and `_amend_patch()` and `unmade_refusal()` refuse with it too, so all three give the same words.
- **Tests.** `test_a_round_tree_git_cant_read_is_never_clean` now has the `stage: test` cases the kept change asked for. They check that the refusal is exactly the unread words, that no record in the folder holds `UNSNAPPED`, and that `kept.txt` is still there. The new `test_a_rerun_after_a_failed_commit_refuses_rounds_it_cant_read` covers the rerun path: it refuses, commits nothing, and commits once the reading is back.

**Security.**
- The refusal text is a fixed string, so no untracked path or record text can get into it.
- The untracked paths still reach `sdlc.py ship` as `--add=<path>`, one argument each, with no shell, so a name starting with `-` can't be read as an option.
- The new refusal runs before anything is written, and it commits nothing. It is more cautious than before: data the old wording could lose is now kept.
- No new dependencies, secrets or destructive steps.

**Nit from round 1, dropped.** It said `_ship_args()`'s refusal could name the unread records instead of calling the files strays. That is no longer true: both callers now refuse before `_ship_args()` when the reading is `None`, so the board gets the real cause. What's left is that `_ship_args()`'s docstring still describes a `None` reading that no caller now passes. That's only documentation, not worth a nit.

**Builder's FINDING.** It says `land-check` gives no warning at `stage: test` when a patch round's tree won't read. That was already true before this change, and the landing itself now refuses with the right words. I agree it should be filed for later, not fixed here.

**What I checked and ran.**
- Read `_land_step()`, `_ship_args()`, `_land_refused()`, `round_owners()`, and the two tests, as changed and added.
- Ran the 5 cases of those two tests with `pytest`: 5 passed.
- The gate record `build/round-2.gate.md` is PASS (`Scope: round`).
