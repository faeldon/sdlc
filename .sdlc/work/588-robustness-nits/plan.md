# Plan

> How 588 is built, written after reading the code. The Approach's three steps are its
> requirements (A1–A3 below).

## Files to change

- `tests/remote_gate.py`: `check_seconds()` (A1) and `Gate.keep_times()` (A3), which reuses
  `suite_files(self.root)`, the reading `split()`'s caller makes on a runner, and `read_times()`.
- `scripts/closing.py`: `_close_pr()` adds `unfinished: true` to close's report (so to `--check`'s)
  when the proposal is `stale` for one cause alone, `_unfinished(entry)`: the base and the branch are
  where the record says and nothing waits to be folded. Close's `--check` has no other field that
  tells close's own unfinished push from a base or a branch that moved: under a kill before close
  records the number GitHub gave, `--check` reads `stale` with nothing else to go on (probed by
  hand), and that is the resume `test_a_killed_train_proposes_once` already covers, so a plain stop
  on every resumed `stale` would break it. A key on the report is the smallest reading that keeps
  the factory off `PROPOSALS` itself.
- `plugins/factory/scripts/landing.py`: `_pr_propose()` (A2): a resumed `stale` without
  `unfinished` stops through the function's own `stop()`, naming `/sdlc:close NNN`.
- `skills/close/pull-request.md` (Step 0 lists `--check`'s keys) and `docs/CONTRIBUTING.md` (the
  kept times) say the new behaviour.

## Work order

1. **A1, `check_seconds()`:** tests for a job that isn't a dict, a step that isn't a dict, steps
   that aren't a list, and an aware time beside a naive one, each `None`; then the guard widened.
2. **A3, `keep_times()`:** the keep test gets a tree with `pyproject.toml` and its test files, and
   a kept file the tree no longer has drops out; a tree whose suite can't be read leaves the file
   as it was; a merge that changes nothing doesn't write. Then the code.
3. **A2, the resumed `stale`:** close's `--check` says `unfinished` after a push killed mid-refresh,
   and not when the base moved; the landing stops a resumed `stale` without it, and goes on with
   it (the existing kill test). Then the code, closing first.

## Tests

- A1: `test_remote_gate.py::test_a_malformed_run_has_no_check_time` (new, parametrized).
- A3: `test_remote_gate.py::test_a_run_keeps_the_times_its_log_reports` (now with a deleted file),
  `test_kept_times_drop_only_what_the_tree_lost` (new: unreadable suite, unchanged merge).
- A2: `test_pull_request.py::test_a_refresh_that_stopped_before_its_push_is_finished` and
  `test_check_writes_nothing_and_asks_once_per_yes`-style R22 test assert `unfinished` each way;
  `test_land_pr.py::test_a_resumed_stale_proposal_stops_unless_close_left_it_unfinished` (new), and
  `test_a_killed_train_proposes_once[_kill_before_close_records]` for the go-on side.

## Rollback

`git revert` undoes all of it. A kept times file pruned on this machine stays pruned, and is
rebuilt by the next runs' logs; nothing is published.
