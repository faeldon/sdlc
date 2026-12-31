VERDICT: PASS

I read the diff, the gate record and `checks.md`. I did not run any test or check myself. The gate's record is `build/round-1.gate.md`: `Verdict: PASS`, `Scope: round`, exit 0.

Each requirement has a test that fails without it:
- **Two updates at once keep both:** `test_two_updates_to_the_copy_at_once_keep_both` has five cases: touched with touched, touched with fresh, fresh with touched, and touched with a failed fresh, in both orders. The second update runs on another thread between the first's load and its save. It asserts the `wrote` marks, the `holders` and the failure's `why` all survive. Unlocked, the first save would overwrite them.
- **No wait on a landing:** `test_updating_the_copy_waits_on_no_landing` holds `_main_lock()` on another thread and shows `_touched()` and `fresh()` still finish.
- **A lock that can't be made:** `test_a_lock_that_can_t_be_made_leaves_the_copy_as_today` makes the lock path a directory. `os.open` then raises `OSError`, the update runs unlocked, and the copy is still saved.
- **The `'²'` key:** `test_a_key_int_cant_read_is_no_key` covers `fresh`, `adopting` and `ids_used`, each with a `'²'` key. The old `isdigit()` check would raise `ValueError` in each.
- **Uninstall lists the imported guide:** `test_uninstall_lists_the_passage_in_an_imported_guide` uses a `CLAUDE.md` that only imports `docs/GUIDE.md`. It asserts the guide's path and line 3.
- **No line twice:** `test_uninstall_lists_a_line_once_however_its_path_is_written` sets `policy = "./AGENTS.md"` and asserts each line is listed once.
- **The `issue()` docstring:** this is prose, so it is a check in `checks.md`, not a test.

The tests can fail. The race helper asserts that the second thread ran (`assert threads`). The `test_groom` change only excludes the new lock file from its "writes nothing" comparison.

The `checks.md` check has three greps on `scripts/trackers/github.py`:
- `reads it four ways`, tolerant of line wraps.
- `listing's place (fresh(), 783)`, also tolerant of wraps.
- A count of `reads it three ways` that must be 0.

I expect it to pass on the new text and fail on the old. It only reads files, so it leaves the tree unchanged. The greps use short tokens joined with `[[:space:]]+`, so a rewrap won't break them.

## Notes
- NIT: tests/test_register_github.py:3095: the race helper's 0.5s join makes each locked case wait half a second. That is only suite time, and the join is what lets an unlocked run lose the update. {tests S low}
- The change adds no reader of an agent's free reply.
- The edge cases the intent names are all covered: an unwritable lock, a `'²'` key, an `./` path and a `CLAUDE.md` that only imports a guide.
