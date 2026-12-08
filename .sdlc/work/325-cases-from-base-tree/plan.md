---
id: 325
slug: cases-from-base-tree
kind: plan
created: 2026-12-08
updated: 2026-12-08
---

# 325 — A host's cases scope and runner run from the base branch's own tree · plan

> Written by the builder after reading `scripts/sdlc.py`'s cases code (`_host_cases()`,
> `_host_scope()`, `_cases_report()`, `_run_host_cases()`, `_scope_runner_edited()`, `_sh()`,
> `_remove_workspace()`), `tests/test_host_cases.py` and the docs the spec names.

## Files to change

- `scripts/sdlc.py`:
  - `_host_cases()` resolves the base branch to a commit, reads the config at it, and returns
    `commit` beside `scope` and `run` (one commit for config and code).
  - `_git_env()` (new): `_git()` with an extra environment, for the throwaway index.
  - `_base_tree()` (new, context manager): `mkdtemp(prefix="sdlc-cases-")`, `read-tree` into
    `<tmp>/index`, `checkout-index -a --prefix=<tmp>/tree/` with `GIT_LFS_SKIP_SMUDGE=1`, yields
    the tree (None when git fails), and removes `<tmp>` in `finally` through
    `_remove_workspace()`, which already makes each folder writable first.
  - `_their_words()` (new): a host's last line cut to 200 characters and JSON-quoted (R9).
  - `_kill_group()` (new) and `CASE_KILL_GRACE`: kill a scope's whole process group, `os.killpg`
    on POSIX (`signal` imported inside), `taskkill /T /F /PID` on Windows (R8).
  - `_host_scope(tree, checkout, merge_base, command)`: `Popen` in its own group, `cwd=tree`,
    `{base}` and `{checkout}` filled; its non-zero exit through `_their_words()`.
  - `_cases_report()`: R4's refusal before any tree, then the scope inside `_base_tree()`; the
    call to `_scope_runner_edited()` goes.
  - `_run_host_cases()`: R4's skip before `_case_run_dir()`, `run` inside `_base_tree()` with
    `{checkout}`, both skip reasons through `_their_words()`; docstring names R4's skip.
  - `_scope_runner_edited()`: removed (R10).
- `tests/test_host_cases.py`: the fake gains an import of a sibling module and logs its kind;
  `_cases_table()` names `{checkout}`; the R1–R13 tests the spec names; the two 313 guard tests
  renamed to assert the base answer.
- `docs/REFERENCE.md`: the `[cases]` example lines, the placeholder list, the "commands
  `sdlc.py` runs itself" paragraph, and the *Your own skills' cases* bullets (R11).
- `AGENTS.md`: the skills' cases paragraph (R12).
- `skills/ship/cases.md`: "the base branch's own runner" (R12).

## Work order

1. **Quoting (R9).** `_their_words()`, used by `_host_scope()` and both of `_run_host_cases()`'s
   skip reasons; the `ROWS` table updated and a 300-character row added.
2. **The scope from the base tree (R1, R2 scope, R3, R4 scope, R5, R6, R7, R10 scope, R13).**
   `_host_cases()`'s `commit`, `_git_env()`, `_base_tree()`, `{checkout}`; the fake table names
   `{checkout}`; the guard's call in `_cases_report()` goes.
3. **The run from the base tree (R2 run, R4 run, R10).** `_run_host_cases()` inside the tree;
   `_scope_runner_edited()` removed; the two 313 tests renamed.
4. **The bounded scope (R8).** `Popen` in its own group, `_kill_group()`, `CASE_KILL_GRACE`; the
   POSIX test with a grandchild, the `portable` Windows test with fakes.
5. **Docs (R11, R12).** REFERENCE, AGENTS.md, ship's `cases.md`, and the docs test.

## Tests

All in `tests/test_host_cases.py`:

- R1: `test_the_scope_runs_from_the_base_tree`.
- R2: `test_a_change_editing_a_module_its_scope_imports_gets_the_base_answer`,
  `test_a_change_editing_a_module_its_run_imports_gets_the_base_verdict`.
- R3: `test_a_changed_symlink_or_a_cd_still_runs_the_base_script` (symlink, cd).
- R4: `test_a_command_without_checkout_runs_nothing`, and an `{checkout}`-less case added to
  `test_ship_refuses_a_host_change_whose_note_says_nothing_of_its_cases`.
- R5, split in four as built: `test_the_base_tree_is_made_only_to_run` (spy on `_base_tree()`:
  no `[cases]`, no change, R4's refusal), `test_the_base_tree_is_removed_after` (parametrized
  over success, exit, not JSON, timeout, `OSError` and a scope that writes into its cwd; the tree
  under the temp dir and outside the repo, gone after, `worktree list` and each
  `status --porcelain` unchanged), `test_a_host_run_removes_its_tree_too` and
  `test_a_tree_that_wont_check_out_is_unread`.
- R6: `test_two_scopes_get_two_trees`.
- R7: `test_a_scope_added_on_the_base_branch_after_the_cut_still_runs`.
- R8: `test_a_timed_out_scope_takes_its_children_with_it` (POSIX),
  `test_a_timed_out_scope_on_windows_kills_the_tree` (`portable`, its pipes never closed),
  `test_an_interrupted_scope_is_killed_with_its_group` (`portable`, round 1);
  `tests/test_windows.py`.
- R9: `test_a_host_runs_exit_and_note_are_read_as_the_table_says`'s rows.
- R10: `test_the_runner_edit_guard_is_gone`, and the two renamed 313 tests,
  `test_a_change_editing_the_script_its_scope_runs_gets_the_base_scope` and
  `test_a_change_editing_the_script_its_run_calls_gets_the_base_verdict`.
- R11, R12: `test_the_docs_name_a_hosts_cases`.
- R13: `test_the_plugins_own_repo_keeps_its_suite` with the spy.

## Rollback

`git revert` undoes it all. Nothing outside the repo stays: each base tree is a temp folder
removed after its run (one that won't remove is left as `sdlc-cases-*` under the temp dir,
removable by hand). A host that added `{checkout}` to its `[cases]` keeps a command that works
with either version, since an unknown placeholder is passed through as text only on the old one:
after a revert it should drop `{checkout}` again.
