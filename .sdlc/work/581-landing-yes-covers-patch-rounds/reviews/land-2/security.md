VERDICT: PASS

- NIT: plugins/factory/scripts/patch_round.py:762: a sensitive path that contains a newline would write a `TERMS:` line that `read_patch_ask()` can't read. `patch_state()` would then still call the round running, while `patch_asks()[k]` raises `KeyError` in `patch_verdicts()`. Reject or escape such a path in `open_train_round()` {robustness S low}

## Notes

**What changed since my round-2 PASS.** Only three edits touch code or docs, and none of them changes a trust boundary:
- **Patch round 1 (R2):** it edited AGENTS.md only. The 581 sentence now has its own one-line block before *Dropping*, and the *skills' cases* block is rewrapped. Both are text only.
- **Landing round 1 (resolution):** the conflict in `factory.py` `cmd_agent` was resolved by putting both blocks one after the other. Main's `record_panel()` for `build` comes first, then 581's `record_review_build()` check. I checked that the `reading = patch_round.review_build(...)` capture before `_claude()` survived the merge, so the build is still read when the session starts. The README's `runs/` list merges both sides' wording and nothing more.
- **Landing round 2:** no edits.

**My round-1 CHANGE is still fixed in the rebased code.** That was the builder being able to rewrite review replies. `record_review_build()` vouches `<build>\n<digest of the reply as written>`. `_reply_current()` checks that the record is vouched and that both lines match. `_train_verdicts()` weighs `verified.md` only through `_reply_current()`, and otherwise sends the round to `arbitrate`.

**Medium (from round 1, still open, not blocking).** `landing.cmd_land_patched()` amends in whatever the worktree holds and never compares it with the round's `DONE-TREE`. A train killed between `patch-verdicts --record` and `land --patched` would amend any edit made in the meantime when it resumes. The fix is to refuse in `cmd_land_patched()` when `factory.worktree_tree()` outside the change folders differs from the done record's `DONE-TREE`.

**Low, Info.**
- A same-user process can still append lines to the records ledger in the git common dir. Every vouched record in the factory has this limit, and this change adds nothing to it.
- If the builder deletes a reply or its `.build` file, the reviewer is only asked again, so this fails safe.

**What I checked and ran.**
- I read `intent.md`, `decisions.md`, `findings.md`, `build/land-1.md`, `build/land-2.md` and `build/patch-1.md`, and my round-1 and round-2 reviews.
- I read the diff from `93f99fda` for `factory.py` and AGENTS.md, and `patch_round.py` lines 480–600 (`_train_verdicts`, `_reply_current`, `review_build`, `record_review_build`).
- I grepped `landing.py` for a `DONE-TREE` guard and found none.
- I didn't run the gate. `build/land-2.gate.md` has three attempts, each `Scope: bisect`, PASS, exit 0.
