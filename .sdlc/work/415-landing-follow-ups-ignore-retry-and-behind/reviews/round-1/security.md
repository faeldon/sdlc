VERDICT: PASS

## Notes

**Trust boundaries looked at, with STRIDE applied to each:**

1. **Which paths count as unreviewed** (`land_unreviewed()`, `cmd_snapshot()`, the new `_unlanded()`). The thing to rule out is tampering: could a change mark one of its own paths "never lands" and slip it past re-review? It can't:
   - The ignore rules come from the base branch's committed tree (`_base_ignored()` reads `refs/heads/<base>` into a scratch directory), so the worktree's own `.gitignore` can't widen the exemption.
   - Any path in the change's tracked diff against its fork, deletions included, always counts.
   - A path is left out only when it is both untracked and ignored by the base. 405's commit and stack checks already refuse to stage such a path, so it never lands.
   - If any git read fails, `_unlanded()` returns empty and every path counts, as before.

2. **A retried `land-fix --commit`.** The marker `build/land-<n>.fixed` is believed only if it is in the `HEAD` commit and the records ledger vouches for its exact text (`vouched_text`). No agent commits, so a builder can't plant a marker to skip the `FIX: ALREADY MADE` evidence check in `_not_already_made()`. The ledger entry is written before the file. If that write fails, there is simply no marker and the old path runs. A marker written but not amended in (the amend failed) isn't in `HEAD`, so it's ignored. That is the right direction to fail in.

3. **The new branch move at `train --begin`** (`_bring_up_behind()` → `fresh_branch()`).
   - It runs after the yes, and `land_question()` names it whenever a batch holds a far-behind change, so the yes covers it.
   - It runs the factory's own `sdlc.py` (`_sdlc()` → `sdlc_path()`), never the change's own script.
   - The move is `sdlc.py base`/`resolve` as before: never a stash, a merge, `--force` or `--hard`.
   - A real conflict is aborted and the change left out for the person. No agent resolves it.
   - `fresh_branch()` is a straight lift of `cmd_fresh()`'s tail. The refusal wording and the undo on a failed abort are kept.
   - Under `--by auto` or autopilot this moves the branch with no person seeing it. That matches `fresh`'s existing status as a named write before a build, and the gate at the train's tip still judges the result.

**Medium:**
- `plugins/factory/scripts/landing.py`, `_bring_up_behind()`: the undo that `fresh_branch()` returns is thrown away (`state, _, why = ...`), and `brought_up` in the output carries only the state. `fresh`'s contract is that it prints its undo. Here, the train's `pre` for the change is taken after the move, so an ejection or `--stop` brings the change back to the moved commit, never to where it was. If something fails partway through the loop, changes already moved have no recorded way back except the reflog. Fix: keep the undo per change in `brought_up` (and in the train state), as `cmd_fresh()` emits it.

**Low:**
- `train --begin` takes no lock between `read_train() is None` and `write_train()`, so two begins at once can race. That gap was there before this change, but the `fresh` subprocesses now make the window wider. With two begins, both could move the same branch. The harm is limited because `sdlc.py base` and `resolve` refuse a worktree already mid-rebase.
- NIT: plugins/factory/scripts/landing.py:3310: begin moves branches before writing train state, so a crash between the two leaves moved branches and no record of them; record the undo first (see Medium) {robustness S med}

**Done well:** the ignore rule is read from the base and fails closed. The marker is checked against both the commit and the ledger, not the worktree. A conflict `fresh` can't settle is left out of the train rather than handed to the resolver. The new rule in the resolver's brief keeps a side's deletion: that closes a way for a merge to quietly bring back a test the base removed on purpose.

**What I checked:** the diff of `landing.py`, `factory.py` and `resolver.md`; `_train_command`'s run-lock handling; `_base_ignored()`; `sdlc.py`'s `cmd_resolve` and its `base` refusal path; which `sdlc.py` `_sdlc()` runs; `SIGNAL_KINDS`. The gate record (`build/round-1.gate.md`) shows `./check.sh` passed (exit 0). Nothing was run beyond reads.
