VERDICT: PASS

## Notes

I found no Critical, High or Medium problems in this change.

**Trust boundary.** The only untrusted input is the list of paths a train round left in the change's worktree. They come from `git status` through `_stray_paths()`, so each is relative to the repo and never contains `..`. Whoever can leave those paths is the builder, and the builder can already run any command as the user. So what this change protects is mostly against mistakes: deleting a file outside the worktree by accident, or a crash halfway through. It is not a privilege boundary. The STRIDE category that matters is Tampering, meaning a symlinked parent sending a delete outside the worktree. This change closes that.

**What I checked:**
- **Symlinked parent.** `_left_refusal()` walks each parent below the worktree's root and refuses one that is a symlink or isn't a directory. It then refuses a path whose parent, once resolved, is outside the worktree. That second check is a backstop, since the walk already covers it. A symlink at the path itself is allowed and removed as a link: `is_dir() and not is_symlink()`, then `unlink`. That matches the Outcome.
- **Git turning a parent into a symlink after the check.** In both `_clear()` and `_give_back()`, git checks out the paths the target commit holds before any path is removed. That checkout could write a symlink where the left path's parent is, for example where a round replaced a symlink `a` with a directory holding `a/b`. `_remove_left()` runs `_left_refusal()` again just before each `unlink`, so this case is still refused. The early check in `_clear()` adds the "nothing removed before every path is checked" guarantee for every refusal it can detect ahead of time.
- **Directories and other OS errors.** A directory is refused before `unlink` is called. Any other `OSError` is caught and reported by its `strerror`, which names no secret. `_give_back()` keeps restoring the index after a refusal and reports each path it couldn't remove. So the edits stay where they were, as 634 R7 requires, and `put_back_from` still names the tree.
- **Absolute paths.** Git never produces one, but if one came through, the resolved-parent check would refuse it.
- **Out of scope here.** A process running as the same user could swap a parent for a symlink between the check and the `unlink`. That is Info only: such a process can already delete the file itself, and the intent rates this whole area low for the same reason.
- No new dependencies, no secrets, no new commands run. The base branch is never named in a git call.

**What I ran.**
- I read the round-1 gate record: PASS, both attempts, round scope.
- I ran three tests by name, in the foreground: `test_a_put_back_never_removes_through_a_symlinked_parent`, `test_a_left_path_turned_directory_gives_a_why_not_a_traceback` and 634's `test_a_refused_reset_gives_the_edits_back`. All three passed.
- The symlink test also checks that the outside file survives both `_clear()` and `_give_back()`, and that a symlink at the left path itself is removed as a link without touching its target.

**Done well.** Checking again just before each removal is the right design. It makes `_remove_left()` safe whatever git did between the first check and the delete, and both functions share one helper instead of each having its own loop.

- NIT: plugins/factory/scripts/train.py:567: once the parent walk has passed, the `target.parent.resolve().is_relative_to(tree.resolve())` check can't fail for a path from git; a short comment calling it a backstop would stop someone later "simplifying" the walk away {docs S low}
