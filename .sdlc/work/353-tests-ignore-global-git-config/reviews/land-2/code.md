VERDICT: PASS

## Notes

**The fix for R1 is done.** `git_identity` is now session-scoped and patches through its own `MonkeyPatch.context()`. A test's `monkeypatch.undo()` can't remove `GIT_CONFIG_GLOBAL`, `GIT_CONFIG_NOSYSTEM` or the author variables. This covers all seven `undo()` calls without editing those files, which is the second of the two options the person offered.

**Requirements against the intent:**
- **No global or system config:** both variables are set for every test, and child processes inherit them. The stand-in test shows that a signing config fails the commit once they are removed.
- **Author identity:** it still applies, and no longer falls back to the person's `~/.gitconfig` after an `undo()`.
- **Adoption test:** its own override is folded into the shared fixture.
- **Scope:** nothing under `scripts/` or `plugins/` changed.

**Done well:** moving the identity along with the config isolation fixes a hidden dependency on the person's `user.name`. The new `portable` test in `tests/test_suite_shape.py` pins the `undo()` case itself.

**What I ran:**
- **Gate record:** `build/land-2.gate.md` is PASS on `./check.sh` for build `d5600b762135c958`, which matches commit `d5600b76`. The builder's report says the gate didn't run, but this record is from a later run.
- **Named tests:** I ran these with `GIT_CONFIG_GLOBAL` pointing at a temporary file that sets `commit.gpgsign=true` and a nonexistent `gpg.program`. All 6 passed, and I removed the file afterwards.

```
GIT_CONFIG_GLOBAL=/tmp/353-rev/gitconfig uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_the_handoff_passes_the_hold_and_the_child_takes_no_lock tests/test_suite_shape.py::test_a_tests_own_undo_keeps_git_from_the_persons_config tests/test_suite_shape.py::test_no_test_reads_the_persons_global_or_system_git_config tests/test_holding.py::test_a_stop_that_asks_spends_the_yes tests/test_holding.py::test_nothing_waiting_leaves_the_question_as_it_was tests/test_land.py::test_a_fix_list_that_cant_be_vouched_is_never_written
```
