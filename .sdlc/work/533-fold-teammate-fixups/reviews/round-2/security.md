VERDICT: CHANGES

- CHANGE: scripts/closing.py:2424: the reworked `.sdlc/work/` refusal (R6) still misses a fixup that replaces the folder's parent under another spelling. It refuses `.sdlc/work` and paths below it, never a file or symlink at `.SDLC` itself. On a filesystem that ignores case, I pushed a fixup adding one symlink, `.SDLC`, and closed with the question's own key. Close exited 0 and pushed it. `reset --keep` had deleted the worktree's whole `.sdlc/` and put the link in its place: `intent.md`, `inbox.md` and `config.toml` were gone from disk, and so was the git-ignored `.sdlc/reports/notes.md`, which no commit holds. The preview said only `Folded into the change: Ana: Tidy (.SDLC)`, and `deletes` was absent. Anyone who can push to the branch can do this once the person says yes. Fix: refuse when either path contains the other, casefolded: `q, r = f"{p.casefold()}/", f"{rel.casefold()}/"`, then `q.startswith(r) or r.startswith(q)`. Say in the refusal that the path replaces or touches the work folder. Add a `.SDLC` symlink case (mode `120000`, through `update-index --cacheinfo`) to `test_a_fixup_under_the_work_folder_is_refused`, asserting that an ignored file under the worktree's `.sdlc/reports/` survives.

## Notes

**Why this is raised now.** It is on the line the rework rewrote, and it gets past the same control as last round's finding. That finding's fix was made as I asked, but my wording covered only the folder and what is below it. I rate it High, as I did that one: it needs push access and a yes, but it destroys files git can't restore. I checked the proposed condition on seven paths: it refuses `.SDLC`, `.sdlc` and `.sdlc/WORK`, and still allows `.sdlc/config.toml` and `.sdlc/workshop.md`.

**The kept changes**

- **Forged trailers: done.** `_read_commit()` collapses whitespace in the author and subject and removes it from the email. That covers every separator `splitlines()` breaks on, and the test runs nine of them through a real fold.
- **Work folder in another case: done as worded.** `.SDLC/work/…` and `.sdlc/Work/…` are refused, with the original spelling shown. The gap above is what remains.
- **Failed fetch: done.** Both fetches check the result and stop before the commits are sorted. The refusal gives git's reason and no forced-push command.
- **`checks.md`: done.** It matches whole words, and reads only the pull request section of `docs/REFERENCE.md`.
- **`--check` wording: done** in `pull-request.md` and `_close_pr()`'s docstring.
- **The preview nit: done.** `_one_line()` quotes any unprintable path in the folded lines, the deleted lines and the refusal.

**Info**

- Git itself lets a differently-cased symlink replace a directory on such a filesystem, so any tracked folder could be hit the same way by any merged commit. That is wider than this change. The finding covers only the folder R6 promises to protect.

**Done well**

- The approval key still fixes the exact remote tip, and the lease names that tip.
- `_push_change()` is still the only forced push.
- A failed fetch no longer leads to advice that could destroy a teammate's work.

**What I checked and ran**

- I read `spec.md`, `checks.md`, the round 2 build report, the whole diff of `scripts/closing.py` and `pull-request.md`, and the reworked tests. There is no `decisions.md`.
- `build/round-2.gate.md` says `GATE: PASS`, exit 0, scope `round`. The part I read shows no test count.
- `uv run --group dev pytest tests/test_pull_request.py -q -p no:cacheprovider -n "${SDLC_CPUS:-2}" -k "forges or fetched_is_no or under_the_work or hide_another or drop_folds or credit or names_every_fixup"`: 32 passed.
- I reproduced the finding first with plain git, then through close itself, using a temporary test file outside the repo and this suite's fixtures. That run also collected the rest of `tests/test_pull_request.py`: 183 passed, 1 skipped, my two probe cases included. They print what happened and assert nothing about it.
- I removed the temporary files, and `git status` lists the same paths as before.
