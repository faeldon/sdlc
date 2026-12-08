VERDICT: CHANGES

- CHANGE: tests/test_host_cases.py: R5's "no checkout's index changes" assertion can't fail. The main checkout is clean at the base tip, so `read-tree` into its real index leaves `git status --porcelain` the same. With `GIT_INDEX_FILE` dropped from `_base_tree()`'s git calls, `test_the_base_tree_is_removed_after[success]` and `[writes into its cwd]` both still pass, although a person's staged file in the main checkout is unstaged (`A  staged.txt` becomes `?? staged.txt`). Stage a file in the main checkout (`h.root`) before `_state(h)` is taken, in `test_the_base_tree_is_removed_after` and `test_a_host_run_removes_its_tree_too`, so a write to the real index fails them.

## Notes

- NIT: tests/test_host_cases.py:test_the_base_tree_is_removed_after: `CASE_SCOPE_TIMEOUT = 0.5` applies to every outcome. `success` and `writes into its cwd` fail if `sh` plus Python start takes over 0.5 s on a loaded gate, and `exit` and `not json` then pass as timeouts without testing their own path. Lower it only for `timeout`. {tests S med}
- NIT: tests/test_host_cases.py:test_a_timed_out_scope_takes_its_children_with_it: the fake must start Python, spawn the grandchild and write its pid within 0.5 s, or `pid_file.read_text` raises `FileNotFoundError`. A few seconds of timeout, still well under the 30 s sleep and the 10 s bound, avoids the flake. {tests S med}
- NIT: tests/test_host_cases.py:test_the_scope_runs_from_the_base_tree: no test uses a checkout path with a space, so R1's "quoted for `sh`" for `{checkout}` rests only on `_fill()`. {tests S low}
- NIT: tests/test_host_cases.py:test_the_base_tree_is_made_only_to_run: the spec's edge case "no merge base: unread, and no tree made" isn't among the spied cases. {tests S low}
- NIT: tests/test_host_cases.py:test_the_docs_name_a_hosts_cases: `"base branch" in para` was already true before this change. Assert `fresh checkout of the base branch` instead. The two absent-phrase assertions still cover R12. {tests S low}

**Coverage by requirement:**
- **R1, R2, R3, R6, R7:** each has a test that would fail against the old `cwd=checkout`, or, for R7, against a tree built from the merge base.
- **R4:** both reasons, no call and no report folder are asserted.
- **R5:** covered apart from the index property above.
- **R8:** the POSIX grandchild test and the `portable` Windows test cover the group, `taskkill` and the bounded second wait.
- **R9:** covered by the `ROWS` rows, including the 300-character one, and the scope's quoted-exit cases.
- **R10 to R13:** covered by the renamed tests, the docs test and the own-repo spy.

**Tests that only a revert could fail:** `test_the_runner_edit_guard_is_gone` and the docs test's absent-phrase assertions are of this kind and would normally be `checks.md` sections. The approved spec names them as tests (R10 to R12), so I'm not asking for a move.

**Checks:** there is no `checks.md`.

**Runs:**
- The gate record is green (`./round-check.sh`, `Scope: round`, exit 0). Its last 80 lines show no test count; the builder's report gives 5405 passed, 55 skipped.
- `pytest -q -p no:cacheprovider tests/test_host_cases.py -k "timed_out or base_tree or two_scopes or without_checkout or symlink or module"`: 16 passed, 51 deselected, in 49.86 s.
- I confirmed the CHANGE with an in-memory mutation of `_git_env` in a temp directory, with no repo file edited.
