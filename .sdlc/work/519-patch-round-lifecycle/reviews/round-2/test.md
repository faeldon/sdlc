VERDICT: PASS

## Notes

The kept security change was made. `_patch_item()` now drops untracked files the base ignores, so the signal, the `.amended` record and the staging use one list. The put-back test no longer deletes `out/gate.log`, and asserts it is in neither `HEAD` nor `.amended`.

The first landing commit and a tracked file the patch deletes each have a test of their own. R1–R13 each have a test that would fail without the change, R14 is the gate's record and R15 is covered by `checks.md`.

Last round's nit is also done. Rounds 1 and 3 each stop on their own review changes, with a red-gate stop between them, and the fourth ask must hold both lines.

- NIT: tests/test_patch_lifecycle.py:221: `test_every_reader_says_what_its_cell_does` asks all nine readers of one fixture, and `_gate` and `_agent` can write records before `needs_of`, `column` and the later readers read it. Those cells therefore depend on the table's order; give the two writing readers their own fixture, or ask them last {tests S low}
- NIT: plugins/factory/scripts/landing.py:3031: no test covers the new "git couldn't read which of patch round <k>'s paths it tracks" return; stand in a `_git_z` that returns None for `ls-files` and assert `patch_unreviewed()` is None {tests S low}

**Checks** (read, not run)
- `The docs name a running patch round`: I expect it to pass. It greps for the new wording with each file's lines joined, so it would fail without the doc edits, survives a rewrap and leaves the tree unchanged.

**The run**
- **Gate:** `build/round-2.gate.md` says `GATE: PASS`, `Command: ./check.sh --round`, `Scope: round`, `Exit: 0`. The part of the output it keeps has no test count.
- **Strays:** a stray the base doesn't ignore is still covered by the existing test in `tests/test_train.py` (around line 4650). I read it but didn't run it.
- **Named tests:** 5 passed in 14.56s. The command was `uv run --group dev pytest -q -p no:cacheprovider` on these:
  - `tests/test_land.py::test_a_put_back_changes_unreviewed_patch_is_a_signal`
  - `tests/test_land.py::test_a_first_landing_names_no_patched_path_the_base_ignores`
  - `tests/test_land.py::test_a_patch_amends_in_a_tracked_file_the_base_ignores`
  - `tests/test_patch_round.py::test_a_kept_line_is_offered_until_a_done_round_names_it`
  - `tests/test_patch_round.py::test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them`
