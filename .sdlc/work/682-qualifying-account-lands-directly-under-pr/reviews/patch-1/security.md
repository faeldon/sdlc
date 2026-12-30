VERDICT: PASS

## Notes

This round fixes D1 as it was decided, and it introduces no Critical or High finding. I reviewed only the round's diff against `fd92a7e6`: `scripts/closing.py`, `docs/REFERENCE.md` and the two new tests in `tests/test_direct_landing.py`.

**Trust boundary and STRIDE.** The boundary is between the person's `yes, land it directly`, given on `--check`'s preview, and the change's branch that a later `--way direct` run reads. The threat is tampering: a same-user process (or a stray commit) adds a commit to `refs/heads/<branch>` after the question, and that commit reaches the base branch unreviewed. Under `land = "pr"` this is the one way to skip review.

- **The key now names the commit.** `_direct_key(commands, commit)` hashes `{deploy, cleanup, way: "direct", commit}` through `_commands_key()`, the same way a fold's tip is named. `--check` (`_check_pr`) reads `refs/heads/<branch>` and prints the key. `_land_direct()` reads the branch again and compares before it reads or writes anything else. If the branch moved, the key doesn't match and nothing is written.
- **The `Close` is built only on the pinned SHA.** `_pr_commit(c, commit, …)` runs `commit-tree … -p <commit>`, and `_pr_tree()` builds the tree from that `commit`, never from the branch name. So a move after the lock check still can't get into what is pushed: the record's `direct` and the push (`{close}:refs/heads/<base>`) both name that object.
- **A second check under `_main_lock()`.** This closes the gap between the key check and the `Close` commit. Strictly it isn't needed, because the parent is already pinned. But it turns a silent "push the old commit while the branch has moved on" into a refusal, which is the right outcome: the person sees the branch has changed.
- **Reruns.** A rerun on a `direct` record skips the key, as before (`_direct_unasked`). That is fine because it pushes the recorded `Close`, whose parent was fixed when it was made.
- **An unreadable branch.** If `rev-parse` fails, `commit` is `""` on both sides. The key could then match, but the `merge-base --is-ancestor c.tip ""` check that follows refuses. That fails closed.

**Info (no action needed).**
- `scripts/closing.py`, `_check_pr`: `--check` reads the branch twice, once in `_direct_preview()` (`git log since..<branch>`) and once for the key. A commit made between those two reads would be in the key but not in the preview. The window is microseconds, inside one read-only command, and needs a same-user process. Fixing it would mean passing one rev-parsed SHA to both. It isn't worth a round.
- The residual risk is unchanged from round 1. Anything running as the same user can also run `git push` itself, so this control is about honest consent, not a boundary against a hostile local process. The spec and REFERENCE.md already say GitHub's reply to the push is the authority.

**Done well.**
- The refusal wording now says why the key might not match ("…or `<branch>` moved since the question").
- `test_a_commit_added_after_the_check_is_refused` asserts that no remote ref changed, no local ref changed and no record was written.
- `test_a_commit_added_while_the_run_reads_is_refused_under_the_lock` commits from inside `_landing_refusals` to reach the window under the lock. It also checks that no `Close` commit exists in any ref.
- The builder's mutation runs (removing `"commit"` from the hash, and changing the lock check to `if False:`) show that each test can fail.

**Docs.** The new sentence in REFERENCE.md ("names the change's commit as the question saw it … refused, and asked about again, never pushed unreviewed") matches the code.

**What I checked.**
- `git diff fd92a7e6` for the three paths.
- Code I read: `_direct_key`, `_land_direct`, `_push_direct`, `_resume_direct`, `_pr_commit`, `_commands_key` and `_direct_preview`, plus `_direct_unasked`.
- The two new tests.
- Records: `decisions.md` (D1), `build/patch-1.md`, and `build/patch-1.gate.md`, which is PASS with `Scope: round` and exit 0.
- I ran no tests and didn't run the gate.
