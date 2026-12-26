I added the two checks `pr-check` was missing for a repo switching to pull-request landing, and the full gate passed again. I reran every cited command unpiped, the full gate included, which ran on the remote mirror (run 51965331460). Everything is uncommitted on the change's branch.

## Slices built

1. **`register` line** (`scripts/closing.py`). It is `met` only when `[register] backend = "issues"` and that setting can stand. Otherwise it is `unmet`:
   - on the file register it names `/sdlc:setup register`;
   - on issues without the GitHub tracker it gives `backend_problem()`'s reason.

   A file register with no `inbox.md` is still `unmet`, as the intent's open question recommends.
2. **`numbers above history` line**, from a new `_numbers_line()` in `closing.py`. It asks GitHub for its next number through the tracker's existing `next_guess()`, so I added no new tracker method. It compares that with the highest number the repo has used: `.sdlc/last-id`, the change folders, open changes' worktrees, and every `Close` or `Drop` commit.
   - `unmet` names GitHub's next number, the highest used, and how many issues to open and close. It files no issues itself.
   - `unknown` when GitHub can't be read or no tracker reads it; it is never guessed `met`.

   I updated `_history_highest()`'s docstring in `sdlc.py`, since `pr-check` now calls it too.
3. Both lines sit in `required`, so the exit code and the refusals in `land-check` and `train --begin` follow with no other change.
4. **`docs/REFERENCE.md`**: the *To switch* list names both lines. I removed the *Its limits* bullet about commits only the local base branch has, since the register line covers it.

## Tests

- **`tests/test_pull_request.py`**:
  - The ready-repo test now uses a repo with the issue register, lists the two new lines, and expects GitHub to be asked twice (settings, then the newest number).
  - Two cases added to the parametrized unmet test: register on the file, and last-id 7 against GitHub's newest at 5, which must say "open and close 2".
  - New `test_pr_check_s_numbers_stand_above_every_one_history_used`: one case each for a `Close` commit, an uncommitted folder and a worktree. GitHub's next equal to the highest used is `unmet`; one above it is `met`.
  - New `test_pr_check_s_numbers_are_unknown_when_github_can_t_say`: GitHub failing, and no GitHub tracker.
  - New `test_pr_check_s_register_is_met_on_issues_alone`: three states.
- **`tests/test_land_pr.py`**: the pull-request fixture now puts the register on issues; with a file register those repos now fail `pr-check`, which is the intended change. New `_file_register` case: `land-check` and `train --begin` refuse, naming `register`.

## Proof each piece can fail

- **Register line:** I forced the line to always pass. Two tests went red: `test_pr_check_s_register_is_met_on_issues_alone` (`'met' == 'unmet'`) and `test_an_unmet_prerequisite_refuses_before_the_question[_file_register]` (exit 0, expected 1). Restored, green.
- **Numbers above history:** I let the check pass when GitHub's next equals a used number. All three cases of `test_pr_check_s_numbers_stand_above_every_one_history_used` went red (exit 0, expected 1). Restored.
- **The walk counts `Close` commits:** I left `_history_highest()` out of the maximum. The `_closed_at` case went red. Restored.
- **Never guessed met:** I made an unread GitHub return `met`. `test_pr_check_s_numbers_are_unknown_when_github_can_t_say` went red (`'met' == 'unknown'`). Restored, green.

## Runs

- The `pr_check` tests in `test_pull_request.py`: 20 passed.
- `test_land_pr.py`: 28 passed.
- `test_train.py`, `test_autopilot.py` and `test_pull_request.py` together: 1075 passed, 2 skipped.
- `ruff check`: all checks passed.

## Notes

- Branches with no worktree aren't counted among used numbers. The intent mentions branches, but `next_id()` deliberately ignores them, because a branch that only looks like a change (`2024-cleanup`) would push the count up. `pr-check` follows the same rule as numbering.
- The fake `gh`'s `top()` counts issues only, not pull requests. The tests drive GitHub's next number through `FAKE_GH_START`, so this doesn't affect them.
- The docs list search (`git grep` for `Allow rebase merging`, `gh signed in`, `prerequisites`) found only REFERENCE.md's *To switch* list restating the prerequisites, and that is updated.

No `plan.md`, nothing left in `notes.md`, no decisions raised. No review skips: `scripts/closing.py` is a sensitive path, so every reviewer runs.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_pull_request.py -k pr_check
$ uv run --group dev pytest -q -n 4 tests/test_land_pr.py
$ uv run --group dev pytest -q -n 4 tests/test_train.py tests/test_autopilot.py tests/test_pull_request.py
$ uv run --group dev ruff check scripts tests
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 595
```
