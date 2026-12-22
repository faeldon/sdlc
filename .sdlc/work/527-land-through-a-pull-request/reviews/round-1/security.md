VERDICT: CHANGES

- CHANGE: scripts/closing.py:2906: finishing a merged change silently destroys commits made on its local branch after it was proposed. `_finish()` and `_step_shape()` never compare the local branch tip with the record's `commit`. The state is `merged` whatever `moved` says, so `git reset --keep <merged>^` drops the newer commits, then the worktree is removed and `branch -d` succeeds. I reproduced it: propose, commit a fix locally ("second ship"), and let the earlier version merge, as auto-merge can at any moment. `close --check` then gives `asks: false`, no refusals and no mention of the commit. `close` exits 0 with every step done, no ref holds the commit, and `main` lacks the fix. The branch and worktree reflogs go too, so only a dangling object is left. Fix: before any write, in `_finish()` and in `_check_pr()`'s merged branch, `--unrecorded` included, refuse unless the local tip is `entry["commit"]` or the merged change commit (`sha^`, for a rerun after the reset). List the commits that didn't merge and the way on (keep them on another branch or open them as a new change). Check again right before the reset, and add a test that ships again, merges the earlier proposal and closes.
- CHANGE: scripts/closing.py:2859: a deploy or cleanup command that no yes covered can run on the person's machine, which R22 says always asks. `_finish()` compares the commands only with `c.shown`, which this same run worked out moments earlier, never with the record's `approved`. If anything fetches the base branch between `--check` and the run (an editor's autofetch, another session), both sides already hold the new command and the guard passes. I reproduced it: a teammate changes `land_deploy`, the PR merges, `--check` says `asks: false` and shows the old deploy, a plain `git fetch` runs, and `close` exits 0 having run the new command. Fix: tie the run to what was asked. For example, `--check` prints a hash of the commands (and whether it asked), the skill passes it to the run, and the run refuses on a mismatch. With no hash passed, refuse unless the commands equal `entry["approved"]`. `_wait()` and `_make_proposal()` should save `approved` only under the same rule. Add the fetch-in-between case to `test_a_changed_deploy_is_asked_again`.

## Notes

**Severity**
- The first change is High: irreversible loss of shipped work, with no question, in a sequence auto-merge makes ordinary.
- The second is at the low end of High. The command comes from a base branch the team reviewed, and it needs a fetch in a short window. But it can be a production deploy, and the guard written to stop it is bypassed.

**Low and Info**
- NIT: scripts/trackers/github.py:72: the auto-merge mutation leaves out `expectedHeadOid`, though core already passes the pushed `sha` to `propose()`, which ignores it; passing it stops auto-merge being turned on over a commit somebody pushed since close's own check {robustness S med}
- NIT: scripts/closing.py:2964: a pull request that merges between the drop's read and its withdrawal is no longer listed as open, so `propose()` returns no error and a landed change is recorded as dropped; read `proposal()` again when the withdrawal found nothing open {robustness S med}
- NIT: scripts/closing.py:2532: the intent's prose goes into the PR body as written, so "fixes #12" there closes that issue on merge, which `owns()` guards against only for the change's own number; the builder's `notes.md` has this open {robustness M med}
- Info: refusals and `why` carry remote commit subjects, author names and GitHub's error text into output a model reads. They are only reported, no command is built from them, and the skill leaves the decision to the person. No change needed.

**Done well**
- **Forced push:** `_push_change()` names the full ref and an exact expected sha, or that none exists. It refuses the base branch and any name that isn't a change's, and never prompts for credentials. A teammate's commit is refused both before the push and by the lease.
- **Choosing the mode:** `land` is read from the base branch's commit, so a change can't choose its own way in. An unknown value is refused by name.
- **GitHub calls:** arguments are passed as lists with no shell, bodies go through stdin, and GraphQL values are variables. Forks' pull requests with the same branch name are filtered out. Nothing calls `gh pr merge` or `gh pr review`.
- **Unreadable pull requests:** one with a recorded number is never guessed to be merged or closed.
- **Merge check:** the head, the parents and every tree are compared before cleanup, so a tampered or squashed merge is refused.
- **`release.remote`:** `remote get-url` checks it before it reaches `fetch`, `ls-remote` or `push`, so an option-like value is refused.
- **Secrets and dependencies:** I found no secret in the diff, and there is no new dependency.

**What I checked and ran**
- I read the intent, spec, decisions, build report and notes, and the diffs of `closing.py`, `sdlc.py`, `run_records.py`, `github.py`, the factory scripts, the close and drop skills and `tests/conftest.py`. I also read REFERENCE.md's section on this and parts of `tests/test_pull_request.py`.
- I did not read the diffs of `board.py`, `board.html`, `retro.py` or `metrics.py`.
- The gate record is `GATE: PASS` (`./check.sh --round`, exit 0). I didn't rerun it.
- I ran two throwaway probe files on the change's own test fixtures, from a temporary directory I then removed: 2 passed each, with the outcomes described above. The worktree is unchanged.
- Nothing here was exercised against GitHub itself. The spec leaves that to the person's trial.
