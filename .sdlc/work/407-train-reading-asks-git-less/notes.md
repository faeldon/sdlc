# Notes

## How the profiles were taken

A throwaway harness (`tests/prof407_scratch.py`, run by path with `uv run --group dev pytest
tests/prof407_scratch.py -q -n 0`, never committed and removed before the gate) drives the train
of `test_a_driven_train_reads_git_within_its_bound`: `_three(tmp_path, check="true")`, `_begin`,
`drive_train(..., strict=True)`, with this file's stand-ins (`in_process.in_process`,
`GIT_EDITOR=false`). It wraps `subprocess.run` as `git_calls()` does, counting each git process
started outside an in-process `sdlc.py` call, and wraps `factory._git_call` to count memo hits (a
`keep` read whose key the open memo holds). Each process is named by the nearest frame in
`landing.py` or `factory.py` below `_git_call`, `_git`, `_git_z` and `_git_run`, with its
`_git_class()`, and by that frame's caller. `cmd_train` with no flags is wrapped as
`_counted_readings()` does, so the readings are counted alone. The after profile is the same
harness on the finished code.

The before total is 329, not 310's 352: 385 and 388 landed between, each removing repeats within a
command (388's notes measure the readings after both). R3's ceiling of 316 was still met with room.

## Reading profile (before)

On the base branch's code (`dec95022`), before any cut. Each row is one plain reading.

| # | next | change | git processes | memo hits | by calling function (class) |
| --- | --- | --- | --- | --- | --- |
| 1 | commit | 001-aa | 26 | 26 | _changed_with_fork (pass) ×6, current_branch (keep) ×4, _base_tip (keep) ×3, _slot_dir (keep) ×3, _landing_commit (keep) ×2, _all_checkouts (keep) ×2, reviewed_docs (pass) ×2, worktrees (keep) ×1, _base_command (keep) ×1, _docs_at (keep) ×1, _changed_with_fork (keep) ×1 |
| 2 | commit | 002-bb | 32 | 27 | _changed_with_fork (pass) ×6, _landing_commit (keep) ×5, _slot_dir (keep) ×4, current_branch (keep) ×4, _base_tip (keep) ×3, _all_checkouts (keep) ×2, reviewed_docs (pass) ×2, worktrees (keep) ×1, _base_factory (keep) ×1, _base_command (keep) ×1, _train_reading (keep) ×1, _docs_at (keep) ×1, _changed_with_fork (keep) ×1 |
| 3 | commit | 003-cc | 35 | 27 | _landing_commit (keep) ×8, _changed_with_fork (pass) ×6, _slot_dir (keep) ×4, current_branch (keep) ×4, _base_tip (keep) ×3, _all_checkouts (keep) ×2, reviewed_docs (pass) ×2, worktrees (keep) ×1, _base_factory (keep) ×1, _base_command (keep) ×1, _train_reading (keep) ×1, _docs_at (keep) ×1, _changed_with_fork (keep) ×1 |
| 4 | stack | 002-bb | 27 | 18 | _landing_commit (keep) ×9, _rebasing (keep) ×6, current_branch (keep) ×4, _base_tip (keep) ×2, worktrees (keep) ×1, _slot_dir (keep) ×1, _base_factory (keep) ×1, _base_command (keep) ×1, _train_reading (keep) ×1, _all_checkouts (keep) ×1 |
| 5 | stack | 003-cc | 22 | 11 | _landing_commit (keep) ×9, _rebasing (keep) ×6, current_branch (keep) ×4, worktrees (keep) ×1, _base_tip (keep) ×1, _base_command (keep) ×1 |
| 6 | gate | 003-cc | 22 | 12 | _landing_commit (keep) ×9, _rebasing (keep) ×6, current_branch (keep) ×4, worktrees (keep) ×1, _base_tip (keep) ×1, _base_command (keep) ×1 |
| 7 | review | 002-bb | 30 | 27 | _landing_commit (keep) ×9, _rebasing (keep) ×6, current_branch (keep) ×4, _base_tip (keep) ×3, _changed_with_fork (pass) ×2, worktrees (keep) ×1, _base_command (keep) ×1, _docs_at (keep) ×1, reviewed_docs (pass) ×1, _changed_with_fork (keep) ×1, _is_ancestor (keep) ×1 |
| 8 | review | 003-cc | 37 | 27 | _landing_commit (keep) ×9, _rebasing (keep) ×6, current_branch (keep) ×4, _changed_with_fork (pass) ×4, _base_tip (keep) ×3, _docs_at (keep) ×2, reviewed_docs (pass) ×2, _changed_with_fork (keep) ×2, _is_ancestor (keep) ×2, worktrees (keep) ×1, _base_command (keep) ×1, _all_checkouts (keep) ×1 |
| 9 | close | 001-aa | 38 | 51 | _landing_commit (keep) ×9, _rebasing (keep) ×6, current_branch (keep) ×4, _changed_with_fork (pass) ×4, _base_tip (keep) ×3, _docs_at (keep) ×2, reviewed_docs (pass) ×2, _changed_with_fork (keep) ×2, _all_checkouts (keep) ×2, _is_ancestor (keep) ×2, worktrees (keep) ×1, _base_command (keep) ×1 |
| 10 | close | 002-bb | 35 | 42 | _landing_commit (keep) ×6, _rebasing (keep) ×4, _changed_with_fork (pass) ×4, _base_tip (keep) ×3, current_branch (keep) ×3, _slot_dir (keep) ×2, _all_checkouts (keep) ×2, _docs_at (keep) ×2, reviewed_docs (pass) ×2, _changed_with_fork (keep) ×2, _is_ancestor (keep) ×2, worktrees (keep) ×1, _base_factory (keep) ×1, _base_command (keep) ×1 |
| 11 | close | 003-cc | 20 | 21 | _landing_commit (keep) ×3, _base_tip (keep) ×2, current_branch (keep) ×2, _rebasing (keep) ×2, _changed_with_fork (pass) ×2, worktrees (keep) ×1, _base_factory (keep) ×1, _base_command (keep) ×1, _slot_dir (keep) ×1, _all_checkouts (keep) ×1, _docs_at (keep) ×1, reviewed_docs (pass) ×1, _changed_with_fork (keep) ×1, _is_ancestor (keep) ×1 |
| 12 | done | - | 5 | 8 | worktrees (keep) ×1, _base_tip (keep) ×1, _base_factory (keep) ×1, current_branch (keep) ×1, _base_command (keep) ×1 |

Total: 329 git processes in 12 readings. By calling function and its caller, over all twelve:

| calling function (class) < its caller | processes |
| --- | --- |
| _landing_commit (keep) < _train_reading | 78 |
| current_branch (keep) < _change_checkouts | 42 |
| _rebasing (keep) < _train_reading | 40 |
| _changed_with_fork (pass) < _changed_paths | 34 |
| _base_tip (keep) < _base_factory | 17 |
| reviewed_docs (pass) < _rounds_at_depth | 14 |
| worktrees (keep) < _train_command | 12 |
| _base_command (keep) < _base_check | 12 |
| _base_tip (keep) < _base | 11 |
| _docs_at (keep) < reviewed_docs | 11 |
| _changed_with_fork (keep) < _changed_paths | 11 |
| _all_checkouts (keep) < main_checkout | 10 |
| _is_ancestor (keep) < _land_gate_state | 8 |
| _slot_dir (keep) < train_path | 6 |
| _base_factory (keep) < _mode | 6 |
| _slot_dir (keep) < recorded_closes | 3 |
| _slot_dir (keep) < _base_factory | 3 |
| _train_reading (keep) < _train_command | 3 |
| _all_checkouts (keep) < _placeholders | 3 |
| _slot_dir (keep) < vouched_text | 3 |
| _rebasing (keep) < _train_waits | 2 |

## Cuts

Each is the spec's kind 3, one question for several: one git process gives what two or more did,
each answer read as before. Nothing is kept longer than the memo already kept it, and no read moves
past a boundary.

### A. `_landing_commit()`: the tip's message and its intent in one `git show`

Rows: `_landing_commit (keep) < _train_reading` in every reading (78 before).

`log -1 --format=%B <sha>` and `show <sha>:<folder>/intent.md` become one `show -s
--format=%B%x00 <sha> <sha>:<folder>/intent.md`, split at the NUL. `-s` drops a commit's diff, and
a blob is printed whatever it says. The tip's `rev-parse refs/heads/<name>` stays, since step 2
reads the same answer from the memo. A tip with no intent fails the combined call, and the
function returns None just as it did before: with no `Sdlc-Landed:` the intent was never read,
and with one, an absent intent read as "" and so as not shipped. Saves 24 on this train (78 → 54).

### B. `_change_checkouts()`: each branch from the `worktree list` already asked

Rows: `current_branch (keep) < _change_checkouts` in every reading (42 before).

The reading asked `branch --show-current` once in each checkout. Now it takes the branch from
`factory.worktrees()`, the same `worktree list --porcelain` that `_all_checkouts()` reads, and
the memo answers both. It calls `current_branch()` only for a checkout listed with no branch (a
detached HEAD, mid-rebase). This is what `sdlc.py`'s `_change_trees()` has done since 385 R8. A
listed checkout whose folder is gone is skipped, as before, when git run in it failed and gave no
branch. Saves 42 (42 → 0).

### C. `_rebasing()`: both `--git-path`s in one `rev-parse`

Rows: `_rebasing (keep) < _train_reading` (40 before) and `_rebasing (keep) < _train_waits` (2
before).

`rev-parse --git-path rebase-merge` and `rev-parse --git-path rebase-apply` become `rev-parse
--git-path rebase-merge --git-path rebase-apply`, one line each. A failure gives no path, so the
answer is False, as two failures gave before. Saves 21 (42 → 21).

### Not cut

- Kind 1 (asked only where it's read): `build_due()` never runs on this train (no `[commands]
  build`), and the `_changed_with_fork` and `reviewed_docs` rows belong to the named change's own
  `_land_readiness()` or `land_verdict()`, which already ask only for it.
- Kind 2 (asked before a boundary): no commit-keyed read repeats after a boundary in any row.
- The `_base_tip`, `_base_command` and `_slot_dir` rows are one or two calls a reading, each asked
  once and served from the memo after that.

## Reading profile (after)

On the finished code, same harness, same train.

| # | next | change | git processes | memo hits | by calling function (class) |
| --- | --- | --- | --- | --- | --- |
| 1 | commit | 001-aa | 22 | 27 | _changed_with_fork (pass) ×6, _base_tip (keep) ×3, _slot_dir (keep) ×3, _landing_commit (keep) ×2, _all_checkouts (keep) ×2, reviewed_docs (pass) ×2, worktrees (keep) ×1, _base_command (keep) ×1, _docs_at (keep) ×1, _changed_with_fork (keep) ×1 |
| 2 | commit | 002-bb | 27 | 28 | _changed_with_fork (pass) ×6, _slot_dir (keep) ×4, _landing_commit (keep) ×4, _base_tip (keep) ×3, _all_checkouts (keep) ×2, reviewed_docs (pass) ×2, worktrees (keep) ×1, _base_factory (keep) ×1, _base_command (keep) ×1, _train_reading (keep) ×1, _docs_at (keep) ×1, _changed_with_fork (keep) ×1 |
| 3 | commit | 003-cc | 29 | 28 | _landing_commit (keep) ×6, _changed_with_fork (pass) ×6, _slot_dir (keep) ×4, _base_tip (keep) ×3, _all_checkouts (keep) ×2, reviewed_docs (pass) ×2, worktrees (keep) ×1, _base_factory (keep) ×1, _base_command (keep) ×1, _train_reading (keep) ×1, _docs_at (keep) ×1, _changed_with_fork (keep) ×1 |
| 4 | stack | 002-bb | 17 | 19 | _landing_commit (keep) ×6, _rebasing (keep) ×3, _base_tip (keep) ×2, worktrees (keep) ×1, _slot_dir (keep) ×1, _base_factory (keep) ×1, _base_command (keep) ×1, _train_reading (keep) ×1, _all_checkouts (keep) ×1 |
| 5 | stack | 003-cc | 12 | 12 | _landing_commit (keep) ×6, _rebasing (keep) ×3, worktrees (keep) ×1, _base_tip (keep) ×1, _base_command (keep) ×1 |
| 6 | gate | 003-cc | 12 | 13 | _landing_commit (keep) ×6, _rebasing (keep) ×3, worktrees (keep) ×1, _base_tip (keep) ×1, _base_command (keep) ×1 |
| 7 | review | 002-bb | 20 | 27 | _landing_commit (keep) ×6, _base_tip (keep) ×3, _rebasing (keep) ×3, _changed_with_fork (pass) ×2, worktrees (keep) ×1, _base_command (keep) ×1, _docs_at (keep) ×1, reviewed_docs (pass) ×1, _changed_with_fork (keep) ×1, _is_ancestor (keep) ×1 |
| 8 | review | 003-cc | 27 | 28 | _landing_commit (keep) ×6, _changed_with_fork (pass) ×4, _base_tip (keep) ×3, _rebasing (keep) ×3, _docs_at (keep) ×2, reviewed_docs (pass) ×2, _changed_with_fork (keep) ×2, _is_ancestor (keep) ×2, worktrees (keep) ×1, _base_command (keep) ×1, _all_checkouts (keep) ×1 |
| 9 | close | 001-aa | 28 | 50 | _landing_commit (keep) ×6, _changed_with_fork (pass) ×4, _base_tip (keep) ×3, _rebasing (keep) ×3, _docs_at (keep) ×2, reviewed_docs (pass) ×2, _changed_with_fork (keep) ×2, _all_checkouts (keep) ×2, _is_ancestor (keep) ×2, worktrees (keep) ×1, _base_command (keep) ×1 |
| 10 | close | 002-bb | 28 | 42 | _landing_commit (keep) ×4, _changed_with_fork (pass) ×4, _base_tip (keep) ×3, _rebasing (keep) ×2, _slot_dir (keep) ×2, _all_checkouts (keep) ×2, _docs_at (keep) ×2, reviewed_docs (pass) ×2, _changed_with_fork (keep) ×2, _is_ancestor (keep) ×2, worktrees (keep) ×1, _base_factory (keep) ×1, _base_command (keep) ×1 |
| 11 | close | 003-cc | 16 | 22 | _base_tip (keep) ×2, _landing_commit (keep) ×2, _changed_with_fork (pass) ×2, worktrees (keep) ×1, _base_factory (keep) ×1, _base_command (keep) ×1, _rebasing (keep) ×1, _slot_dir (keep) ×1, _all_checkouts (keep) ×1, _docs_at (keep) ×1, reviewed_docs (pass) ×1, _changed_with_fork (keep) ×1, _is_ancestor (keep) ×1 |
| 12 | done | - | 4 | 9 | worktrees (keep) ×1, _base_tip (keep) ×1, _base_factory (keep) ×1, _base_command (keep) ×1 |

Total: 242 git processes in 12 readings, 87 fewer than 329 (26%). By calling function and its
caller, over all twelve:

| calling function (class) < its caller | processes |
| --- | --- |
| _landing_commit (keep) < _train_reading | 54 |
| _changed_with_fork (pass) < _changed_paths | 34 |
| _rebasing (keep) < _train_reading | 20 |
| _base_tip (keep) < _base_factory | 17 |
| reviewed_docs (pass) < _rounds_at_depth | 14 |
| worktrees (keep) < _train_command | 12 |
| _base_command (keep) < _base_check | 12 |
| _base_tip (keep) < _base | 11 |
| _docs_at (keep) < reviewed_docs | 11 |
| _changed_with_fork (keep) < _changed_paths | 11 |
| _all_checkouts (keep) < main_checkout | 10 |
| _is_ancestor (keep) < _land_gate_state | 8 |
| _slot_dir (keep) < train_path | 6 |
| _base_factory (keep) < _mode | 6 |
| _slot_dir (keep) < recorded_closes | 3 |
| _slot_dir (keep) < _base_factory | 3 |
| _train_reading (keep) < _train_command | 3 |
| _all_checkouts (keep) < _placeholders | 3 |
| _slot_dir (keep) < vouched_text | 3 |
| _rebasing (keep) < _train_waits | 1 |

## Bounds

Each figure comes from its test, run with its bound set to 0 and the count read from the failure.
The base figures were taken on the base branch's code in this worktree, with the cuts taken out
for the run and put back afterwards.

| test | base branch | with the cuts | bound |
| --- | --- | --- | --- |
| `test_a_driven_train_reads_git_within_its_bound` | 329 | 242 | `READING_GIT_BOUND` 370 → 255 (242 + 5%, rounded up) |
| `test_a_driven_train_of_two_starts_few_git_processes` | 512 | 468 | `TRAIN_GIT_BOUND` 559 → 515 (468 + 10%, rounded up) |
| `test_a_driven_trains_steps_read_git_within_their_bound` | 142 | 142 | `STEP_GIT_BOUND` stays 156: the steps' count didn't fall (R4) |

## Test durations

`uv run --group dev pytest tests/test_train.py -q -n 0 --durations=0`, the `s` figures summed, on
an Apple M1 Max (10 cores). Other factory builds were running on the machine throughout, so both
runs are noisy. The before run also passed `-p no:randomly`, which changes nothing because
`pytest-randomly` isn't installed.

- Before (base branch's code): 600.18s summed over 181 listed entries; 286 passed, 1 skipped in
  601.29s wall.
- After (finished change, R8's new test included): 555.28s summed over 180 listed entries; 287
  passed, 1 skipped in 556.47s wall. 44.9s less (7.5%). With the load the machine was under, only
  the direction can be trusted, not the size.

## Follow-ups

- [x] `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` (`host0`, → nit: 2026-12-17-3
  `host2`) fails inside a factory builder session. The session sets `BASH_DEFAULT_TIMEOUT_MS=420000`
  and `BASH_MAX_TIMEOUT_MS=900000`, and the test only sets the variables its case names, never
  `delenv`-ing the rest, so it reads the session's raised values. It passes with both unset. This
  change touches nothing in its path. The fix is for the test to `delenv` both before it sets its
  own.
