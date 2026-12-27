VERDICT: PASS

## Notes

**Trust boundaries.** This change reads paths and content that a builder left in a change's worktree. A builder is a model session and its output counts as untrusted. That data reaches three places: git, run as argument lists with `--literal-pathspecs` and no shell; `Path.unlink` on worktree paths; and `commit --amend` in `_amend_record()`. I checked each by STRIDE. Tampering and integrity are where the risk is: whether a left edit can end up in a commit nobody approved, and whether a path can reach outside the worktree. No secrets, network access, authentication or new dependencies are involved.

**Medium: a staged rename lets part of a left edit into a commit** (`plugins/factory/scripts/landing.py:3335`, `plugins/factory/scripts/train.py` `_stray_paths()`)
- **Cause:** `_status_entries()` skips the old path of a rename. If a builder runs `git mv a b`, the left paths are just `[b]`. `_amend_record(leave=[b])` unstages `b`, but `a`'s deletion stays staged, and `commit --amend` puts it into `kept`.
- **Checked:** I confirmed this in a scratch repo. After `git mv a b` and `git restore --staged -- b`, `D  a` is still staged.
- **When it goes right:** the `reset --keep` that follows brings `a` back, so nothing lands. Two problems remain: the undo commit `kept` holds an unapproved deletion, and the round's deletion of `a` is lost (the rename comes back as a copy).
- **When a later step refuses:** `_give_back()` restores only `b`. The change is left on `kept`, its landing commit, which now carries a deletion that no review saw. This breaks R4 and REVIEW.md's "a commit that stages what the change didn't write".
- **Fix:** count a rename's or copy's old path as a left path too. One way is to have `_stray_paths()`, and the `staged` list in `_amend_record`, read the second field of R/C entries. Then add a test that stops a round after a `git mv`.
- **Severity:** it needs a staged rename and, for the bad outcome, a later step refusing. It isn't remotely exploitable, so I've put it here rather than as a CHANGE. It's cheap to fix and the correctness pass should weigh it.

**Low: `unlink` can follow a symlinked parent** (`train.py` `_clear()`, `_give_back()`)
- **Cause:** `(tree / p).unlink()` runs after a `git checkout <commit> -- paths`. That checkout can put a symlinked directory back in a parent position: for example, `kept` holds `d -> /elsewhere`, and the round turned `d` into a directory holding `d/x`. The unlink then goes through the symlink and deletes `/elsewhere/x`, outside the worktree.
- **Why it's only Low:** a builder able to set this up can already run any shell command in its own session, so no new boundary is crossed.
- **Hardening:** remove absent paths with `git rm --cached` plus a check that no parent is a symlink (`os.path.realpath` must stay under `tree`), or skip any path whose parent is a symlink.
- **Related crash:** if one of those paths is now a directory (a file swapped with a directory), `unlink` raises an exception instead of returning a `why`. The state's `put_back_from` still names the tree, so nothing is lost, but the person gets a traceback.

**Done well:**
- Every git call is an argument list, with `--literal-pathspecs` and `--` before paths.
- The diff is written as bytes into a temporary directory.
- `put_back_from` is saved through `write_train` before anything moves (R7).
- A refused three-way apply changes nothing (R6).
- Left edits are unstaged after the re-apply, so the caller's amend leaves them out.
- `_amend_record`'s guard against stray paths is unchanged for any path not named in `leave`.
- There's no stash, no `reset --hard` and no merge.
- `worktree_tree()` and `git status` use the same ignore rules, so the saved tree and the left paths agree.

**What I checked and ran:**
- Read `intent.md`, `spec.md`, `decisions.md` (D1 is settled), the gate record (`build/round-1.gate.md`: PASS, round scope) and the full diff of `train.py`, `landing.py`, `patch_round.py`, the README and `resume.md`.
- Read `worktree_tree()`, `_status_entries()`, `_stage()`, `_git_run()` and `_base_ignored()`.
- Ran one scratch-repo test of git's behaviour on a staged rename (above). I did not run the gate.
