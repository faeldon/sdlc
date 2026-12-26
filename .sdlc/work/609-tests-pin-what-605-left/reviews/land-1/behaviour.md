VERDICT: PASS

No `PowerShell` cmdlet row in the test fails to be read as an edit, and no unrelated behaviour changed. I found no failures, and `checks.md` has one check, which I expect to pass.

## Notes
- **`checks.md`, "The memo exemption names both scripts":** I read it and didn't run it. It greps `tests/in_process.py` for `factory.py's: a step starts with none` and for ``sdlc.py's: none outside `git_memo()` ``. Both strings are in the new `EXEMPT["_GIT_MEMO"]` text, so I expect it to exit 0.
- **Spec path:** the intent is tests only and names no command to run, so I ran the closest path: the tests it adds or changes.
- **Gate:** `build/round-1.gate.md` shows `GATE: PASS` (attempts 1 and 2, `Scope: round`). I did not run the gate again.
- **Not run:** I did not revert the code to see each new test fail, because that would write to the tree.

## Evidence
- **Diff:** `git diff b1dfdd0...HEAD -- tests` touches only `tests/in_process.py`, `tests/test_deploy.py` and `tests/test_metrics.py`, plus the change's `.sdlc` files. There is no production code change.
- **Tests:** I ran `pytest tests/test_deploy.py::test_a_deploy_whose_lock_is_held_at_its_close_commit_is_stopped` and `tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command`. All 34 passed.
- **PowerShell nit (34):**
  - The metrics test now also calls `metrics._shell(command, None, "PowerShell")` for any parametrized row whose first word is in `PS_WRITES`.
  - It asserts the same expected result as the `Bash` call. Rows such as `Set-Content` and `Add-Content` must be read as edits, and the `New-Item -ItemType Directory` row must not.
  - If `PS_WRITES` stopped applying to a `PowerShell` call, those rows would fail.
- **Memo exemption nit (35):** `EXEMPT["_GIT_MEMO"]` now gives separate reasons for `factory.py`'s memo and `sdlc.py`'s. Both memos are in the one entry.
- **Deploy lock nit (36):**
  - The new deploy test holds the change's deploy lock, then runs close.
  - It asserts the output's `deploy` and the stored record both read `state: stopped`, `exit: None`, the deploy command, and why "its lock couldn't be taken".
  - It also asserts the deploy command never ran.
