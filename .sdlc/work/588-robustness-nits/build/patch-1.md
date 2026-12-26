Patch round 1 changed nothing: the code from round 1 already does what D3 confirms, so there was nothing to build.

D3 confirms the default from D1: a resumed `stale` proposal stops through `_pr_propose()`'s own `stop()`, not `_close_stopped()`. The landing in `plugins/factory/scripts/landing.py` already does this. When a train is resuming and close's `--check` calls the proposal `stale` without `unfinished`, the train stops with a refusal that names `/sdlc:close NNN` in its reason and its `way_on`. Nothing is written in the worktree and the branch doesn't move, which R16 requires once a change is `proposing`. As D1 noted, the cost is that `runs/land-step.md` keeps no record of why it stopped.

The 5 landing tests for this ran green: `test_a_resumed_stale_proposal_goes_on_only_for_close_s_own_push[unfinished|moved]` and the three `test_a_killed_train_proposes_once` cases. The `[moved]` case checks that the stop runs no close, leaves the worktree's status and branch head unchanged, and keeps `proposing` set. I made no edits and ran no git command.

- BUILT: D3: a resumed `stale` without `unfinished` stops through `_pr_propose()`'s `stop()`, a refusal naming `/sdlc:close NNN` with `way_on`, writing nothing in the worktree (`landing.py`, built in round 1 and unchanged)

## Evidence

```
$ uv run --group dev pytest -q tests/test_land_pr.py -k "resumed_stale or killed_train"
```
