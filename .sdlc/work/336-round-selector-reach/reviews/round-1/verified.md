- KEPT: code: C1: tests/test_round_tests.py:343: R4's module-level branch is untested for a script with `main()`, so dropping `loose or` in `.sdlc/round-tests.py` would fail nothing; add a case that changes only a module-level line of `entry.py` and expects `tests/test_whole.py`
- KEPT: code: C2: tests/test_round_tests.py:225: R3's `args=` position is untested; add an `ARGV` case holding the name only as `go(args=["tidy"])`
- KEPT: test: C3: tests/test_round_tests.py: the same `args=` gap as C2; one `ARGV` entry answers both
- KEPT: test: C4: tests/test_round_tests.py: the same module-level gap as C1; one added case in `test_a_process_starting_test_waits_for_an_entry_point` answers both

## Notes
- **What I ran:** `git status`, `git diff`, and a `grep` and `sed` over `tests/test_round_tests.py`. I read the spec, intent, plan, decisions and the round 1 gate record, which is a PASS at round scope. I ran no tests and no mutations.
- **C1 and C4:** the only scratch script with a `main()` is `ENTRY`, and its test edits only function bodies. The module-level test edits `app.py` and the won't-parse case has no readable `main()`, so `not _has_main()` already widens both.
- **C2 and C3:** `ARGV` holds only a positional string and an assigned list. The one other `args=` in the test file is a `Popen` fixture for `starts_script()`, which doesn't go through `argv_strings()`. The real-repo bound tests set only upper limits, so picking fewer files can't fail them.
- **Scope of the rework:** all four are missing tests. None shows a defect in the selector's code.
