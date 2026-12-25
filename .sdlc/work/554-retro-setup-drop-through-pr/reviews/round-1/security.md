VERDICT: CHANGES

- CHANGE: scripts/sdlc.py:11281: `retrospectives()` now reads every commit on the base branch's first-parent line with the format `…%x00%s%x00%(trailers:key=Sdlc-Counted,valueonly,separator=%x20)`, splits the output on newlines, and unpacks exactly five fields at line 11287. Git doesn't unfold a trailer value that continues onto the next line, so the continuation comes out as a row of its own. I reproduced this in a scratch repo: one commit whose message ends in `Sdlc-Counted: abc` followed by an indented `def` line, then a `Retrospective` commit, and `retrospectives()` raises `ValueError: not enough values to unpack (expected 5, got 1)`. The commit doesn't need to be a retrospective. Any commit that reaches the base branch's line can do it, such as a contributor's commit rebase-merged through a pull request whose message nobody reads closely. From then on `retro_due()` raises, so `status` (sdlc.py:15962), the release paths (sdlc.py:10657, closing.py:4284), `retro` and `retro-commit` fail in every clone. Because a protected base branch's history can't be rewritten, the only way out is a code change. Fix:
  - add `unfold` to the trailer placeholder;
  - separate commits with `%x1e` and fields with `%x00`, as `bugs_retro()` already does, instead of relying on newlines;
  - skip any row that doesn't split into exactly five fields;
  - take `counted` only from a row whose subject matches `RETRO_RE`, and only when it is a full 40-hex sha;
  - add a test with a folded `Sdlc-Counted` trailer on a non-retrospective commit.

## Notes

**Trust boundaries I traced:**
- The remote and GitHub: pull request state, merge sha, the remote branch tip, teammates' open pull requests.
- Commit messages already on the base branch: the `Sdlc-Counted` trailer and the `Retrospective` subject.
- `sdlc-records.json` in the git common dir. It is written by the same user, the same trust as `sdlc-proposals.json`.
- The checkout's files, which go into the commit and into the pull request text.
- The change's issue, which is the drop's only record.

**What holds:**
- **Push gate.** `_push_change()` takes the new shapes only by `RECORD_BRANCH_RE.fullmatch`, checks the base branch before that, and sends every push, deletes included, with a lease naming the exact commit expected. `tests/test_record_pull_request.py:280` covers `main`, `HEAD`, `sdlc-retro`, `sdlc-setup-x/y` and `sdlc-release-2`. `test_only_the_named_steps_push` pins `_push_record` and `_drop_record_branch` to their callers.
- **Commits pushed by someone else.** These are listed and never overwritten or deleted (`_record_foreign()`, `_drop_record_branch()`, `_leave_record()`).
- **Setup.** In pull-request mode `setup-commit` still filters through `setup_writable()`. A path it refuses lands in `unfit`, which stops the proposal before anything is written.
- **Building the commit.** The commit is built in its own index with `--literal-pathspecs`. With no path named, no `add` runs, so the whole tree is never staged. `commit-tree` runs no hooks.
- **Putting files back.** `_clear_checkout()` deletes or restores only files whose content on disk still matches the commit it made. A file edited since is left alone and reported under `left`.
- **Pull request text.** Closing keywords are defused (`defused()`), so a report saying "fixes #12" closes nothing. Only the script's own text and the approved files go in.
- **Drop.** It refuses with no GitHub tracker, before anything is removed. `_step_keep_drop()` refuses if the branch moved after the archive was read. `KEPT_REF` is written before the worktree goes. The branch is deleted with `branch -d` only after an `update-ref` that checks its old value, with no `-D` or `--force`. The base branch is never pushed. The cleanup reads `c.cfg`, as the existing local drop does, so this adds no new way for a change to turn on its own cleanup.
- **Permissions.** The `allowed-tools` rules for `retro-commit *` and `setup-commit *` were already there and are unchanged.

**Medium / Low / Info:**
- Low: closing.py:4629 `_read_record()`. A first run that stopped between its push and recording the number looks the pull request up by branch name with `gh pr view <branch>`, which `proposal()` doesn't filter by `isCrossRepository`. A fork's pull request from a branch of the same name could be adopted in that window. The window is narrow, and the branch's hex is only known after the push. `_tell_record()`'s `propose()` does filter forks, and `_finish_record()` only fast-forwards to the remote's own tip. Fix: check `isCrossRepository` on the branch lookup too, or match `head` against `entry["pushed"]` as `_read_proposal()` does.
- Low: closing.py:5315 `_say_others()`. Teammates' pull request titles go into `--check`'s JSON, which the retro skill shows the model. The titles are filtered to this repo's own branches, so only people who can push here can set them. The text is untrusted, and the WAIT still guards every write.
- Info: closing.py:5139 `_finish_record()` checks only that GitHub's merge sha is a commit held locally, not that it is on the remote base branch's line, though its refusal says the base branch doesn't hold it. The fast-forward goes to the remote's tip either way, as `git pull --ff-only` would, so nothing is exposed. The message overstates the check.
- NIT: scripts/closing.py:5163 `_tree_with()` writes every path as mode `100644`. When `_replayed_register()` renumbers ids in another file, an executable file loses its exec bit and a symlink becomes a plain file holding its target. Keep the mode from `ls-tree` {robustness S med}

**What I ran:**
- I read the diffs of `closing.py`, `sdlc.py`, `retro.py`, `trackers/github.py`, the retro and setup side files, and the skills' `allowed-tools`.
- I reproduced the trailer crash twice in scratch repos: once with `git log` alone, and once through `retrospectives()` loaded from the worktree's `sdlc.py`.
- I never ran the gate. Its record says `GATE: PASS`. Its first attempt failed, and I didn't read the attempt that passed, so I don't have a test count.
- Two shell calls exited 75 because the machine had no free slots. A retry then went through, so nothing my verdict rests on was left unrun.
