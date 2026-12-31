VERDICT: PASS

The kept change is made. `unmade_edits()` now treats a path deleted after a done patch round as an edit no round made. `_gone_unmade()` clears a deletion only when the round's vouched end snapshot already had the path gone. The round's own `git rm` still lands: `test_a_patch_round_s_own_deletion_is_no_unmade_edit` covers it.

`test_a_deletion_after_a_reviewed_round_is_named_and_refused` does what the finding asked, for both `git rm` and `git mv`. A reviewed round edits README.md, then a tracked file outside the folder is deleted or moved. The landing names the path and refuses it. Without `_gone_unmade()` the builder saw both cases fail, and I didn't repeat that.

## Notes
- **Gate:** `build/round-3.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, scope round, exit 0).
- **My run:** `pytest -q -n 2 tests/test_land_base.py -k "deletion or round_made or outside_its_folder"` ran 9 passed.
- **Round 2 nit, rename old path:** now covered by the `mv` case. A move leaves its old path named.
- **Round 2 nit, "unread" branch:** still true. `unmade_edits()` returns `None` when git or a round's records can't be read, and no test covers that.
- **Not checked:** no `checks.md` is in the change folder, so I read none.
- NIT: tests/test_land_base.py: the "unread" branch of `unmade_edits()` (it returns None) has no test, and neither has `_gone_unmade()` returning None for a missing or unvouched snapshot. {tests S low}
