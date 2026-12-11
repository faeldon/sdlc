VERDICT: PASS

## Notes

- NIT: tests/test_round_tests.py:603: the R5 caps equal today's counts for several definitions (`cmd_ready` 24 of 24), so a later change that only adds a test file starting a script would turn this red; D1 set the numbers, so this is for a later look at the shape of the bound {robustness M low}
- NIT: tests/test_round_tests.py:236: nothing tests that `argv_strings()` returns every word of a test file that won't parse, the widening the spec's design names {tests S low}

**Kept changes: all made.**
- **Module-level case:** `test_a_process_starting_test_waits_for_an_entry_point` now prepends `import os` to `entry.py`. Removing `loose or` fails it.
- **`args=` case:** `tests/test_args_kw.py` is now in `ARGV`. Removing the `args=` line fails `test_a_quoted_command_counts_only_in_an_argv_position`.
- **Hub boundary nit:** `test_a_definition_read_by_exactly_hub_readers_is_followed` was added, and changing `<= hub` to `< hub` fails it.

**The rework's new `_entry_known()` is covered.**
- Dropping `changed <= defined` fails the deleted-command case.
- Dropping the `main` check fails `test_a_test_that_runs_a_script_whole_follows_every_script`.

**The nit that is still true:** with the unparsable-file fallback in `argv_strings()` changed to return an empty set, the tests I ran still passed.

**Checks:** the change has no `checks.md`.

**Gate:** `build/round-2.gate.md` is `GATE: PASS` with `Scope: round`, exit 0. I found no test count in its recorded output tail.

**What I ran:** `pytest -q tests/test_round_tests.py` with a `-k` filter, in the foreground. It ran through `pytest.main` from a stdin script under `uv run --quiet --group dev python -`.
- Unmodified code: 39 passed, 9 deselected.
- Each mutation was applied to the loaded module in memory only. `git status` afterwards showed only the change's own two modified files and its work folder.
