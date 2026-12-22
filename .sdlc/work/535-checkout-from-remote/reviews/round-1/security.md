VERDICT: CHANGES

- CHANGE: scripts/sdlc.py:3368: `checkout` lets a pushed branch overwrite any file the person can write. `_write_state()` writes the counter to the fixed path `.sdlc/last-id.tmp` with `write_text()`, which follows symlinks, and this new call runs it in a tree whose content comes from the remote. Anyone who can push a branch `NNN-slug` can commit `.sdlc/last-id.tmp` as a symlink to, say, `~/.ssh/authorized_keys` or `~/.zshrc`, and leave `.sdlc/last-id` missing or low. When someone runs `sdlc.py checkout NNN` under local numbering, the target's content is replaced by the number. I reproduced it: a file outside the clone went from `precious` to `003`, with exit 0 and no warning. Fix it in `_write_state()`: never write through an existing temp path. Either `tmp.unlink(missing_ok=True)` and then open it with mode `"x"`, or use a fresh `tempfile.mkstemp()` name in that folder, before the `os.replace()`. Add a test in `tests/test_checkout.py` whose branch commits that symlink and asserts the target is unchanged.

## Notes

**Severity.** I rate this High, not Critical. It needs push access to the remote, local numbering (`archive.target` not `github`) and a person running the command. The attacker picks the file but not the content, so it destroys data and doesn't run code. It still crosses the boundary this change sets for itself: a branch's content chooses nothing that happens outside its worktree. `new` calls the same function, but on the base branch's tree, which is trusted.

**Low and Info**

- NIT: scripts/sdlc.py:7296: from reading only: `opened` counts a checkout's `url` only when GitHub is unreadable. If another machine refreshed the pull request and it then merged, its head differs from `pushed`, so `_undroppable()` returns None and lets a merged change be dropped. Use `entry.get("number") or entry.get("url")` {robustness S med}
- Info: `git worktree add` runs the person's `post-checkout` hook. With a relative `core.hooksPath`, that hook is the branch's own file. This is how git treats any checkout, so I ask for no change. A sentence in REFERENCE.md's limits would help people checking out a branch they don't trust.

**What I checked by reading**

- **Branch names:** each name from `ls-remote` must match `DIR_RE` (digits, lowercase letters, hyphens). It can't traverse a path, act as a git option or inject into the shell through `{worktree}`.
- **Host command:** `worktree_setup` is read from the local base branch's committed config, never the change's branch. It runs with `host_env()`, stdin closed, a 15-minute limit and its own process group, after the lock is released.
- **Rebuilt proposal record:** `proposed_entry()` requires one parent, a full base sha held here that is an ancestor, and an exact commit count. A branch name in `Sdlc-Base:` is refused.
- **Approval:** the record never holds `number` or `approved`, so a yes from another machine doesn't carry over, and `_covered()` needs a number.
- **Pull request unreadable:** close now refuses when the entry has a link, so it opens no second pull request.
- **Destructive operations:** `checkout` has no push, reset or branch move. The one `+` refspec updates only a remote-tracking ref. A failed `worktree add` restores the earlier record and ref.
- **Remote reads:** they never prompt for a password.
- **Permissions:** `checkout` is in neither `READ_ONLY` nor `ALLOW_RULES`, and no skill grants it.
- **Secrets and dependencies:** I saw no secrets in the diff, and it adds no dependency.

**What I ran**

- `git diff` and `git status`, plus reads of the scripts and the new tests.
- One reproduction of the finding, in a temporary scratch repo with a local bare remote, since removed.
- No test suite and no gate. The round's gate record says PASS, exit 0. Its excerpt shows no test count; the builder reports 8232 passed.
- Three read-only commands first exited 75 for want of machine slots. I retried what the verdict needed, and it ran.
