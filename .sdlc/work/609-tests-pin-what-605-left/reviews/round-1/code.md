VERDICT: PASS

No Critical or Required findings. The round gate (`build/round-1.gate.md`) is green, and I ran no tests myself.

## Notes

- NIT: tests/test_metrics.py:1753: the PowerShell check is gated by `if command.split()[0].lower() in metrics.PS_WRITES`. It skips quietly for rows that start with a quoted string, such as the `'x' | Out-File ...` row, and for any row whose first word isn't a cmdlet. A separate parametrized `PowerShell` test over the cmdlet rows would be clearer, and it would fail by name if a row stopped applying. {tests S low}
- Each of the three outcomes is covered by the diff:
  - **PowerShell call:** `_shell(command, None, "PowerShell")` is asserted against the same expected result as the `Bash` row. `PS_WRITES` is applied in `metrics.py:957` whatever the tool, so removing it fails both calls.
  - **`_GIT_MEMO` exemption:** the new `EXEMPT` text names both memos and why each is safe. `sdlc.py`'s `git_memo()` resets the memo to `None` in a `finally`, and `retro.py`'s calls are its only users. That matches the new wording.
  - **Lock-held deploy test:** `test_a_deploy_whose_lock_is_held_at_its_close_commit_is_stopped` uses the existing `_held` helper and asserts exact equality on the report's `deploy` entry and on the recorded entry, with `at` left out of the record comparison. It also asserts that nothing ran. The expected text "its lock couldn't be taken" comes from `closing.py:1766` and `closing.py:1923`, so it fails if either is reverted.
- No production code changed.
