VERDICT: CHANGES

- CHANGE: tests/test_round_tests.py: R3's `args=` position has no test. With the `k.arg == "args"` line in `argv_strings()` removed, the scratch-repo tests still pass (32 passed). Add `"tests/test_args_kw.py": 'def test_it():\n    go(args=["tidy"])\n'` to `ARGV`.
- CHANGE: tests/test_round_tests.py: R4's "a module-level change still picks the process-starting tests" has no test for a script that has a `main()`. With `loose or` removed from `starters = starters or loose or not _has_main(...)`, the same tests still pass (32 passed), because the only module-level case edits `app.py`, which has no `main()`. In `test_a_process_starting_test_waits_for_an_entry_point`, add a case that writes `"import os\n" + ENTRY` to `scripts/entry.py` and asserts `tests/test_whole.py` is picked.

## Notes

- NIT: tests/test_round_tests.py:181: R1's boundary is untested: both hub tests use `HUB_READERS + 1` readers, so changing `<= hub` to `< hub` still passes; add a definition with exactly `HUB_READERS` readers whose reader's test is picked {tests S med}
- NIT: tests/test_round_tests.py:603: the R5 caps equal today's counts for several definitions (`cmd_ready` 24 of 24), so a later change that only adds a test file starting a script would turn this red; D1 set the numbers, so this is for a later look at the shape of the bound {robustness M low}
- NIT: tests/test_round_tests.py:236: nothing tests that `argv_strings()` returns every word of a test file that won't parse, the widening the spec's design names {tests S low}

**Coverage by requirement**
- **R1:** the depth, hub-not-followed and changed-hub tests each match one bullet of the spec.
- **R2:** the chain test is renamed with its body unchanged, and the other test it names is untouched.
- **R3:** the positional, assigned and non-argv cases are covered; `args=` is the gap above.
- **R4 (as D1 bounds it):** the unreached, three-hops-up, command-reached and `main`-changed cases are covered; the module-level case is the gap above.
- **R5:** one parametrized case per definition, with D1's caps. D2, the test leaving its own file out, is still an open default.
- **R6:** the corpus matches history. By my git reads of the closed changes in 321–335, only the 322 and 324 landing records hold `Verdict: FAIL`, and their failing files are the three listed. All three files are in `ALWAYS`, so this test fails only if `ALWAYS` stops being picked. It says nothing about misses from the narrower reach, and `notes.md` says so too. The person should not read the empty `KNOWN_MISSES` as a measured miss rate of zero.
- **R7:** the diff leaves the listed existing tests unchanged.
- **R8 and R9:** both are covered.

**Checks and runs**
- The change has no `checks.md`.
- The gate record (`build/round-1.gate.md`) is PASS, exit 0, with `Scope: round`. Its saved tail shows no test count.
- I ran `tests/test_round_tests.py` three times through `uv run --group dev python`, calling `pytest.main`. Each run applied one change to the selector in memory only: no `loose`, no `args=`, and the hub off by one. The `-k` filter was `not window_failure and not on_this_repo and not round_check and not runs_no_process`. Each run gave 32 passed, 15 deselected. No file in the tree was edited.
