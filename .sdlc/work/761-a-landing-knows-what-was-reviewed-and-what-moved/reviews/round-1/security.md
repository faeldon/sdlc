VERDICT: PASS

## Notes

I found no Critical or High issue. All three fixes make the landing's checks stricter, and the new code reads only records the ledger vouches for, plus commits a review already read.

**Trust boundaries I looked at**

- **The edits the resolver agent may make in `resolve --continue`.** The script, not the prompt, decides which files the resolver may touch. This change lets it touch more: the files `split_sides()` finds.
  - Those files are found only from commits on `HEAD` and `REBASE_HEAD` since their merge base. Both sides were built, reviewed and approved, so the resolver's own edits can't add a file to the list.
  - The resolver could commit mid-rebase, since its "never commit" rule is only in its prompt. A commit needs the conflicts resolved first, though, and once they are, `_conflicted()` is empty and `split_sides()` finds nothing. `deleted_sides()` has the same exposure today, so this change adds none.
  - The new files go the same way as a deleted file's: allowed, staged, recorded as `carried` and put in the marker the landing's reviewers read. No edit reaches the base branch without a review.
  - The git calls take lists of arguments, never a shell. `_lines_moved()` reads `git show` output as bytes and decodes it with `errors="replace"`. Each path git names comes from a commit, never from a model.
- **The `changed since its last review` signal (tampering and elevation of privilege).**
  - `_review_reach()` trusts only rounds that `done_patches()` returns: a vouched ask record and a vouched done record. It reads `REVIEWED: yes` from that done record and `BASE-TREE` from the vouched ask (`patch_asks()`).
  - A round whose snapshot isn't vouched, or whose opening tree, fork or held commit git can't read, clears nothing, and `patch_unreviewed()` returns None. I walked these cases: a hand edit, then an unreviewed round, then a reviewed round opening on that edit; a rebase moving the fork. In each, the rule either keeps the signal or clears only content a review read.
  - The old code took a reviewed round's whole-tree snapshot as reviewed. That was a real self-approval path under O6, and this change closes it.
- **The gate limit.** `len(attempts)` comes from the gate's own protected record and is now checked before `build/patch-<k>.fixes`, which nothing vouches for. In `_train_verdicts()`, `fixes >= attempts` still falls through to `check` as before, but only under the limit.

**Medium (fails safe; correctness, not security)**

- `plugins/factory/scripts/landing.py:1249` (`_hashes_at()`): this hashes git blob bytes (`cat-file blob`). `BASE-TREE` is written by `git add -A`, so it holds blobs after the clean filter. But the build and patch snapshots, and the `now` side through `_tree_hashes()`, hash the file's bytes on disk.
  - Where a host converts line endings (`.gitattributes` `eol=crlf`, or `autocrlf` on Windows) or runs a clean/smudge filter such as LFS, the two never match. No reviewed patch round would then clear anything, and `patch_unreviewed()` would flag paths that hold exactly what was reviewed.
  - That errs towards a signal, so it isn't exploitable. It does mean such a host's batches would stop for the person every time.
  - Fix: hash the snapshot's side the way git stores it (`git hash-object --path=<p>` with filters), or compare blob ids on both sides. Or at least note the limit beside `_hashes_at()`. No test covers a filtered checkout.

**Low**

- `plugins/factory/scripts/factory.py:14288`: the evidence bar for a split is 3 distinct stripped lines with two word characters, taken from the conflicted file and added to one other file by the same commit. Common lines such as `return None`, `else:` or `import os` would meet it. A commit that touched both files but moved nothing could then let the resolver edit an unrelated file.
  - The harm is small: the edit is still recorded as `carried` and read by the landing's reviewers.
  - A tighter rule would count only lines found in neither the target's old content nor elsewhere in the conflicted file's new content.

- NIT: plugins/factory/scripts/factory.py:14288: SPLIT_LINES_MIN=3 with `\w\w` takes common lines like `return None` as evidence of a move; requiring lines absent from the target's prior content would tighten the fence {robustness S low}
- NIT: plugins/factory/scripts/landing.py:1249: `_hashes_at()` hashes cleaned blobs while snapshots hash checked-out bytes, so a host with eol or LFS filters never clears a reviewed round; say so in its docstring or hash both sides the same way {robustness S med}

**What is done well**

- Each place where something can't be read ends in a signal or `None`, never a clear, as the intent's Constraints require.
- The gate-limit fix moves the trusted count ahead of the untrusted file instead of trying to vouch for the file.
- The split case uses the deleted file's fence path, not a second one.

**What I checked and ran**

- I read the intent, the notes, the build round record and the gate record. The round gate (`Scope: round`) is green.
- I read the full diff of `factory.py`, `landing.py`, `patch_round.py`, `train.py`, the prompt and the agent file.
- I read the helpers the new code depends on: `vouched`, `patch_asks`, `done_patches`, `patch_unamended`/`_amended_in_head`, `worktree_tree`, `_tree_hashes`, `deleted_sides`, `_conflicted`, and the resolver's tools.
- I ran the change's new tests in the foreground with one worker (`SDLC_CPUS=1`), selected by `-k` (`split_files_conflict`, `clears_only_what`, `keeps_an_edit_a_reviewed`, `put_back_changes_unreviewed`, `third_red_gate_whatever`) across `test_train_resolve.py`, `test_land_base.py` and `test_patch_round.py`: 7 passed.
- The change adds no dependency, secret or destructive operation.
