VERDICT: PASS

## Notes

No security findings in this round. Nothing is Critical, High or Medium, and there are no decisions to raise.

**Trust boundaries the diff touches:**
1. The train state in the git common dir, which only the script writes. The new `moved` record lives there too.
2. The base branch's committed ignore rules, which now decide what the gate's before/after compare and `accept_build()`'s digest count.
3. The arbiter's brief, which is model input.

**STRIDE**
- **Tampering: can a change make its own acceptance digest ignore its edits?** No. `_landing_hashes()` leaves a path out only through `landing._unlanded()`. That needs the path to be outside the change's tracked diff against the merge base, and ignored by the base's committed rules (`_base_ignored()`). A change can't widen the base's rules, and a tracked edit is always counted. So the digest leaves out only files that can never land, and a passed acceptance check can't be carried onto different landing code this way. After the landing commits, `landed_build()` is the commit itself.
- **Tampering: the gate's tree compare.** A check that writes only base-ignored, untracked output now reads `Tree: unchanged`. That output can't reach the base branch, so it hides no tampering with what lands.
- **Elevation and injection: the recorded undo.** `moved.undo` (`git -C <tree> reset --keep <sha>`) is only display text. It goes into the train state and `--stop`'s `moved_undo`, and nothing passes it to a shell or to `_git_run`. I grepped every reader of `moved`. The values in it are a worktree path from `parking.ready()` and a `rev-parse` sha, never model output.
- **Destructive operations.**
  - `_put_back()` still uses `reset --keep`, which refuses where uncommitted work would be lost. It still amends the records first and checks the folder out from the kept head.
  - It resets to `moved.from` only when the change was `relanded`, meaning it had its own landing commit before the move. Otherwise the target stays `pre`, as before.
  - D1's default is the safer of the two options it lists. A change committed only after its move is never reset to a commit that lacks its work. The person gets the move's undo instead, as `moved_undo`.
- **Recording before the move.** Writing the state before the branch moves fixes the 415 Medium: a begin killed part way now leaves a record. While that state is provisional, a concurrent `--begin` sees it and refuses, which is stricter than before. The all-left-out path deletes only the state this begin wrote. The race between `read_train()` and `write_train()` already existed and is unchanged.
- **Agent brief.** The arbiter's new `checks.md` clause still forbids running a `checks.md` section's commands ("settle a claim about a check by reading it"). No tool or permission changed.
- **Secrets and dependencies.** No new dependency, and no secret or personal data in code, records or tests.

- NIT: plugins/factory/scripts/landing.py:3393: the recorded undo puts the worktree path into a shell line unquoted (`git -C {tree} reset --keep {head}`), so a path with spaces breaks it when the person pastes it; quote it with `shlex.quote()`, or match the quoting of `sdlc.py base`'s own undo {robustness S low}

**What I checked:** the intent, plan and `decisions.md` (D1 is an open default I agree with). I read the full diff of `factory.py`, `landing.py` and `arbiter.md`, along with `_unlanded()`, `fresh_branch()`, the guards at the top of `_train_begin()`, `_train_stop()` and the readers of `moved`. The gate record `build/round-1.gate.md` is PASS (`./check.sh`, exit 0); its tail doesn't show a test count. I ran no tests. Two of my read-only commands exited 75 because the machine's slots were short, and both ran on their retry.
