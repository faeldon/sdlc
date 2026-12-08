VERDICT: PASS

## Notes

**The kept change was made**
- `_helper_findings()` now starts from each portable test's parameter names as well as the names its body reads. It follows the parameters of each fixture it reaches, and adds `autouse=True` fixtures from both the file and `conftest.py`.
- The three `plugin` fixture writes in `tests/test_setup_lifecycle.py` now pass `newline="\n"`. The other helpers the wider walk turned up there (`_git`, `_setup`, `bare`, `_set_up`) are fixed too.
- `test_an_unencoded_helper_of_a_portable_test_is_caught` now covers:
  - a requested fixture the test never mentions, and the fixture that one requests;
  - an autouse fixture in `conftest.py`;
  - a fixture nothing requests, which is left alone.

I found nothing in the two reworked files that the rework broke. A search of `tests/` found no `usefixtures`, `getfixturevalue`, renamed fixtures or `indirect=`, so the walk doesn't currently miss a fixture reached those ways.

**Done well:** the walk follows parameters only for fixtures, not for ordinary helpers, which matches how pytest resolves them. The new test pins both what is caught and what is ignored.

**What I ran**
- `uv run --group dev pytest -q tests/test_windows.py -k helper`: 77 passed.
- `uv run --group dev pytest -q tests/test_setup_lifecycle.py::test_uninstall_leaves_the_pre_setup_tree`: passed.
- I read `build/round-2.gate.md`, which records GATE: PASS. I did not run the gate.
