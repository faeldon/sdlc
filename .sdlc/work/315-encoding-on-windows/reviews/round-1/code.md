VERDICT: CHANGES

- CHANGE: [correctness] tests/test_windows.py:339: `_helper_findings()` starts only from names a portable test's body reads, so it misses a fixture the test requests as a parameter but never mentions. The portable `test_uninstall_leaves_the_pre_setup_tree(bare, plugin)` runs the `plugin` fixture, whose writes at tests/test_setup_lifecycle.py:69, 70 and 73 have no `newline=`, and the new check passes it. Seed and extend the walk with the parameter names of each portable test and each reached fixture, and include `autouse=True` fixtures from the file and `conftest.py`. Fix those three writes and any others this turns up, and add a requested-but-unmentioned fixture to `test_an_unencoded_helper_of_a_portable_test_is_caught`.
- PREEXISTING: [correctness] scripts/factory_records.py:824: `cost()` reads `runs/costs.jsonl` strictly with no `try`, so a byte that won't decode raises `UnicodeDecodeError` out of `card_reading()`. The build's `notes.md` records it too.

## Notes

**Done well**
- `_text_or_empty()` leaves `OSError` to each caller, so their error handling is unchanged.
- The strict readers that stay apart say why: `open_ledger()` and `vouched_in()` in new comments, `_terms()` through its existing pinned-copy docstring.
- `card_reading()` no longer raises on a stray byte in `decisions.md`. Ship still reads that file strictly through `open_ledger()`.
- The test-helper edits I read add only the missing `encoding=`, `errors=` or `newline=` keywords.

**What I ran**
- `pytest tests/test_windows.py tests/test_modules.py::test_a_stray_byte_in_the_ledger_reads_past_it -k helper`: 77 passed, 140 deselected. The `-k` filter also deselected the stray-byte test, so I did not run it myself.
- A read-only AST probe that followed fixture parameters through every test file. Its only finding was `test_setup_lifecycle.py`'s `plugin` fixture. It did not seed `autouse` fixtures that no test names.
- I did not run the gate. `build/round-1.gate.md` records it green; the Windows CI result can only be seen after landing.
