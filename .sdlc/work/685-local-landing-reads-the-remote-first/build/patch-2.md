The landing gate failed because of a name clash my change made with 682, the change landed just below it in the train. 682 added its own `_landing_refusals()` in `scripts/closing.py`. My `_landing_refusals()` sat higher in the same file, so 682's definition replaced it. `_close_refusals()` then ran 682's direct-landing checks instead of the remote reading: no `pull` key, no refusals for the remote, and a second run of the output and deploy checks.

I renamed mine to `_pull_refusals()`, and nothing else changed. The full gate now passes. I ran no git command, and the work is uncommitted.

# 685 — patch round 2

## What I fixed

In `scripts/closing.py`, `_landing_refusals` became `_pull_refusals` in this change's four places:
- the definition;
- its one call, in `_close_refusals()`;
- the mentions in the docstrings of `cmd_close()` and `landing_pull()`.

682's `_landing_refusals()`, its two callers and its tests in `test_deploy_lifecycle.py` and `test_direct_landing.py` are untouched. No top-level name in `closing.py` or `sdlc.py` is defined twice now (checked with `ast`). Ruff couldn't have caught this: its redefinition rule flags only a name that was never used before it is redefined, and mine was called first.

- FIXED: tests/test_archive.py::test_check_says_where_and_writes_nothing
- FIXED: tests/test_archive.py::test_close_refuses_an_incomplete_change_before_merging
- FIXED: tests/test_archive.py::test_close_refuses_a_held_entry_with_a_gap
- FIXED: tests/test_archive.py::test_close_output_is_unchanged[shipped]
- FIXED: tests/test_archive.py::test_close_output_is_unchanged[check]
- FIXED: tests/test_archive.py::test_close_output_is_unchanged[rerun]
- FIXED: tests/test_archive.py::test_close_output_is_unchanged[pushed]
- FIXED: tests/test_archive.py::test_close_reads_its_intent_and_entries_once_after_the_merge
- FIXED: tests/test_deploy.py::test_close_refuses_while_another_deploy_is_open[running]
- FIXED: tests/test_deploy.py::test_close_refuses_while_another_deploy_is_open[crashed]
- FIXED: tests/test_deploy.py::test_close_refuses_while_another_deploy_is_open[stopped]
- FIXED: tests/test_deploy.py::test_close_refuses_while_another_deploy_is_open[old]
- FIXED: tests/test_land.py::test_a_train_follows_a_move_its_close_pulled_in
- FIXED: tests/test_pull_request.py::test_a_local_close_stays_local[]
- FIXED: tests/test_pull_request.py::test_a_local_close_stays_local[[git]\nland = "local"\n]
- FIXED: tests/test_base_pull.py, all 37 failures the gate names: `test_a_landing_reports_the_pull_in_one_shape` (all 16 cases), `test_a_close_behind_the_remote_pulls_then_refuses_as_behind`, `test_a_close_on_a_branch_holding_the_remote_tip_lands`, `test_a_close_on_a_diverged_base_is_refused_before_its_merge`, `test_a_close_on_a_base_ahead_of_the_remote_lands`, `test_a_base_the_pull_left_behind_refuses_the_close` (both causes), `test_an_unreadable_remote_refuses_only_a_landing_that_pushes` (the close cases), `test_a_remote_without_the_base_branch_lands_as_today`, the close cases of `test_a_check_reads_the_remote_and_writes_nothing`, and the rest of that file's close tests.

## Proof

The landing gate went red on these tests with the two definitions side by side, which serves as the broken run. After the rename they pass.

## Decisions

- No new decisions. The fix changes no requirement, impact or call.

- UNTESTABLE: none
- PERSON: one real close in this repo after an empty commit is pushed to `origin/main` from another clone. `/sdlc:close --check` should show `pull.state: behind` with a refusal pointing to `/sdlc:ship`, and after ship the close should land and push with no `push_failed`. The maintainer runs it.

## Evidence

- `build/land-1.gate.md`: 52 failures, in `test_base_pull.py` (37), `test_archive.py` (8), `test_deploy.py` (4), `test_pull_request.py` (2) and `test_land.py` (1).
- `git grep` for `_landing_refusals` turned up two definitions in `scripts/closing.py`, at lines 1611 (this change's) and 2981 (682's).
- After the rename, the `ast` scan for repeated top-level names found none in `closing.py` or `sdlc.py`. `ruff check` and `ruff format --check`: clean.
- `pytest tests/test_base_pull.py tests/test_archive.py tests/test_deploy.py tests/test_deploy_lifecycle.py tests/test_direct_landing.py tests/test_land.py::test_a_train_follows_a_move_its_close_pulled_in`: 423 passed.
- `pytest tests/test_pull_request.py -k test_a_local_close_stays_local`: 2 passed.
- `factory.py check 685`: static tests 8 passed, remote gate run 52674523007 passed, and `claude plugin validate` printed `✔ Validation passed`.
