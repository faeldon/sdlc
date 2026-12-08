- KEPT: code: C1: tests/test_windows.py: `_helper_findings()` follows only names a portable test's body reads, so it skips a fixture requested as a parameter but never mentioned. The `plugin` fixture's writes (tests/test_setup_lifecycle.py:69, 70, 73) have no `newline=` and pass the check, though `test_uninstall_leaves_the_pre_setup_tree` runs them. Follow requested and autouse fixtures, fix those writes, and plant such a fixture in the catching test.

## Notes

- **The code:** the walk in `_helper_findings()` is seeded and extended by `_names_used()`, which collects only names that are read, not parameter names. `test_uninstall_leaves_the_pre_setup_tree` takes `plugin` and never mentions it in its body.
- **Why it counts:** the intent asks for every write a portable test's helpers make to name `newline=`, and for the check to cover what portable tests run. A fixture is caught today only if the test body happens to mention its name.
- **What I ran:** `git status`, `git diff`, and an in-memory copy of the check's functions over every `tests/test_*.py`, with and without parameter names added to the walk. Adding them turns up exactly `plugin:69`, `plugin:70` and `plugin:73`, and nothing else. I did not run the gate or any test.
- **Autouse fixtures:** my run did not add them separately. The two autouse fixtures I saw in `conftest.py` are `git_identity` and `no_memory_reading`, and the lines I read show only environment and monkeypatch setup. Including them is cheap and closes the same gap for later.
- **Not part of this change request:** the `claude` fixture's write at tests/conftest.py:301 also has no `newline=`. The run found no portable test that reaches it, so it needs no fix here.
