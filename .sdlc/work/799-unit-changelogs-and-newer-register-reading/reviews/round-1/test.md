VERDICT: PASS

Every outcome in the intent has a test that would fail without the change. The round's gate passed, and I ran no tests myself.

- **`{name}` filled in:** `test_a_changelog_s_name_is_the_unit_s` covers both the unit's own `changelog` and the one taken from `[release]`. It also checks that another brace (`{x}`) stays as written and that a `changelog` with no `{name}` is unchanged. `test_each_unit_writes_its_own_changelog` runs a release with two units. It checks each unit's notes land only in its own file, no literal `CHANGELOG-{name}.md` is created, and the tree is clean afterwards.
- **A changelog that can't be written:** `test_a_changelog_that_can_t_be_written_leaves_main_as_it_was` uses a folder that doesn't exist. It runs the release twice and asserts each run:
  - exits 1;
  - gives a `changelog failed:` refusal;
  - never gives an "uncommitted" refusal;
  - leaves `git status` clean with the tags and HEAD unchanged;
  - creates no `units` folder.
- **The newer reading is kept:** the "fresh, newer fresh" case in the two-updates test has the first reading save last. It asserts that the later reading's holders (1 and 2) are kept. Without `_newer()` the older list `[1, 2, 3]` would win.
- **A copy that can't block a save:** `test_a_copy_no_reading_could_have_left_never_blocks_a_save` covers a copy stamped in the future, a damaged one and an unreadably stamped one. Each is saved over.

## Notes
- **Gate:** `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, exit 0, tree unchanged). I ran no test.
- **`checks.md`:** the change has none.
- **Not covered:** the put-back after a partial success, where the first unit's changelog is written and a later one fails. It goes through the same `_restore_release()` the single-file test exercises, so the risk is small.
- NIT: tests/test_release_units.py: add a case where one unit's changelog is written and a later one fails, to pin the put-back of the file already written {tests S low}
- NIT: docs/REFERENCE.md:2815: the edited line runs past the wrap width used around it {docs S low}
