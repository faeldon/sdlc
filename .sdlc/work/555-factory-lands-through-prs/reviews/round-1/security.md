VERDICT: PASS

## Notes

**Trust boundaries the diff touches.** I looked at four places where outside data comes in:
- **GitHub, through `sdlc.py close --check` and `pr-check`.** This covers a pull request's state, its number and url, commits a teammate pushed, and merges a teammate made to the remote base.
- **The base branch's committed config,** which a teammate's merge can change. It holds `land_deploy`, `close_cleanup` and `[git] land`.
- **The train state in the git common dir.**
- **The automatic `--approved`,** which lets a host's deploy and cleanup run with no question.

I went through each with STRIDE. The one that matters most is elevation through the automatic `--approved`. It holds up:
- `_approved()` passes close's key only when the deploy and cleanup close names now are the ones `train --begin` recorded. It also requires that no fold is named.
- Close works out the key again from what it reads at run time (`_commands_key(ran, c.fold)`). A config that changes between `--check` and the run therefore makes close refuse the key. No race opens there.
- A teammate's merge that changes `land_deploy` or `close_cleanup` on the remote base gives a different command, so the train stops for `/sdlc:close <NNN>`. That is stricter than a local landing, where close runs whatever the base says when it closes.
- Commits a teammate pushes to the change's branch show up as `fold` and stop the train. Rewritten branches, squash merges and merges missing commits are still refused by close's own checks (`_merged_shape()`, `_unmerged()`).

**Push, merge and the base branch.** The factory itself pushes nothing: no new `git push` and no new `allowed-tools` rule (the land skill's frontmatter is unchanged). Its only push is still close's `_propose()`, through `sdlc.py` of the same version. It never merges, approves or reviews a pull request. A `stale` proposal is reported as `waiting` and never refreshed (`_pr_waiting()`). `Sdlc-Landed:` is written by the landing as before.

**Medium / Low**
- **Low, `landing.py` `_pr_propose()`:** when a rerun is `resuming` and close reports `stale`, the code falls through and runs `close --approved <key>`. Close's key doesn't name the step, so close could take its "again" step there: a leased push of a rebased tree the tip's gate never ran on. What stops it today is `_pr_first()`'s `pr-check`, which refuses while the remote base has moved. The remaining cases fail safe: a fold stops the train, and R9 rules out a second ship. The fix is to fall through on `stale` only when close says why it is stale (an unfinished push), or to stop the train for `/sdlc:close` otherwise.
- **Low, `landing.py` `closed_on_base()`:** it matches the change's `Close` commit by its subject alone. A commit on the base titled `Close <name>`, merged on GitHub by someone with write access, would make the train record the change `landed` once its worktree is gone. Only the train's bookkeeping is affected; close's guards still decide what is deployed. Checking the commit's `Sdlc-*` trailers, or its `~k` parent shape, would close this.
- **Info, `train.py` `_train_begin()`:** `close_plans` is read again at `--begin`, not taken from what `land-check --asking` showed. A commit to the base between the question and the begin would be recorded as covered. That needs write access to the base, and is no worse than local mode, so it isn't a CHANGE.

- NIT: plugins/factory/scripts/landing.py:3600: `closed_on_base()` trusts a commit subject alone; also check the `Close` commit's trailers or its parent shape against `proposed.commits` {robustness S med}
- NIT: plugins/factory/scripts/landing.py:3530: a resumed proposal falls through to `close --approved` on `stale` without knowing why it is stale; stop for `/sdlc:close` unless the stale is close's own unfinished push {robustness S med}

**Done well**
- The automatic yes is tied to exactly the commands the question named, and close checks the key again itself.
- The wait is bounded: one read every 60 seconds for up to an hour, and a single read under autopilot, spaced by `train_read`.
- `train --eject` refuses a proposed change, and `train --stop` leaves it untouched.
- The board and `status` read only the train state, never GitHub. The board's text comes from the factory's own state.
- The new tests and `pr.md` hold no secrets.

**What I checked.** I read `intent.md`, `spec.md`, `decisions.md` and the gate record (PASS on both attempts, scope round). I read the diffs of `landing.py`, `train.py`, `autopilot.py`, `board.py`, `sdlc.py`, `run_records.py`, the land and autopilot skills, and `pr.md`. In `closing.py` I read `_check_pr()`, `_covered()`, `_agreed()`, `_commands_key()` and `_question()`, and `run_records.proposal_state()`. I ran no tests.
