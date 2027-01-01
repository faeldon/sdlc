Review done; writing it up.

VERDICT: PASS

## Notes

Both faults are fixed, and the intent's outcomes and constraints are met. I found no Critical or Required findings.

- **Changelog `{name}` (Outcome 1).** `_resolve_units()` now fills `{name}` in a named unit's `changelog`, both its own and the one it takes from `[release]`. Because it's a plain replacement, `{x}` stays as written. The implicit unit is left alone, as the constraint asks. `test_a_changelog_s_name_is_the_unit_s[release|unit]` pins the config side. `test_each_unit_writes_its_own_changelog` pins the release side: one file per unit, and no file literally named `CHANGELOG-{name}.md`.
- **A failed changelog write puts everything back (Outcome 2).** `_add_section()` now returns why it failed, after `_restore_release()`. Every changelog is already in `report["files"]` (`_release_plan`, about line 11516), so a changelog written earlier in the same run is put back too. A file that didn't exist before is removed with `unlink(missing_ok=True)`, which copes with a missing folder. `test_a_changelog_that_can_t_be_written_leaves_main_as_it_was` runs the release twice. It asserts a clean checkout, no new tag or commit, and no `units/` folder. It also asserts that the rerun is refused for the same reason, not for uncommitted changes.
- **The newer reading wins (Outcome 3).** `began` is stamped before `tracker.holders()`, and `_newer()` is checked under the lock before the save. The lock is never held around a call to GitHub, and the file keeps its shape. The test's timing is sound: `fresh()` first loads the copy after its listing (line 264). So with `at=0`, the "newer fresh" case really lists after the first reading's listing, and the first reading saves last. The builder's break of `_newer` going red confirms this.
- **A bad copy never blocks a save.** The future-dated, damaged and unreadably dated cases are each tested. The builder's evidence reports that each guard was broken on purpose and its case went red.

Optional and nits:

- NIT: scripts/register_github.py:256: a failed reading that began before a newer successful one still saves `why` and `tried` over that newer copy. The holders stay, but `status` then says GitHub couldn't be reached even though a later reading got through. Giving the failure save the same `_newer()` check (leaving the newer copy's `why` as it is) would close this. It's outside the outcome as the intent scoped it, since no entry drops out of view. {robustness S low}
- NIT: scripts/sdlc.py:11634: if a unit's `changelog` names an existing directory, `is_file()` is false, so the path goes into `rel.created`. The write then fails, and the put-back's `unlink` on that directory raises `IsADirectoryError` or `PermissionError` as a traceback instead of the refusal. This is a contrived path. Catching `OSError` around that `unlink`, or checking `not path.exists()` before adding to `created`, would fix it. {robustness S low}
- NIT: docs/REFERENCE.md:2817: the rewrapped paragraph leaves one line at about 130 characters, past the file's usual width. {docs S low}

Done well: the changes are small and stay inside the helpers the intent named. `_add_section()` now fails the same way `_after_bump()` does. The new tests reuse the existing `_second_between` harness and the `UNITS` fixture, and each one asserts the behaviour rather than just running the code.

What I ran: I read the intent, the build report, the gate record (round scope, PASS) and the full diff. I then ran `uv run --group dev pytest -q tests/test_release_units.py -k changelog tests/test_register_github.py::test_a_copy_no_reading_could_have_left_never_blocks_a_save -p no:xdist`: 4 passed. The `-k` filter applies to both files, so only the four release changelog tests ran, not the register test I named. I didn't rerun the register tests; the build report has them passing and the gate is green.
