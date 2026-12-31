VERDICT: PASS

The kept deletion change is made and tested. The spec's end-to-end path behaves as described. I raise no CHANGE and no PREEXISTING failure.

- **Kept change** (`landing.py:3797`, a deletion made after a reviewed round): `unmade_edits()` now treats a path as the round's own deletion only if the round's vouched snapshot already had it gone. This is `_gone_unmade()`. A `git rm` or `git mv` made after a reviewed round is named and refused, and the batch is no longer clear.
- **Earlier kept change** (a round's own `git rm`): `made` now comes from the round's whole diff, `_patch_diff(...)[1]`, rather than `_patch_item()`'s filtered paths. A round's own deletion therefore clears. A test covers it.
- **Settled point** (`fixes_unknown` on an already-proposed run): not raised again. The rework handles it anyway, at `landing.py:4450`.

## Notes
There is no `checks.md` in the change folder, so there is nothing to read or run there.

The round-3 gate record `build/round-3.gate.md` shows PASS for `./check.sh --round --remote`, with `Scope: round`. I did not rerun the gate.

## Evidence
I read `unmade_edits()` and `_gone_unmade()` in `plugins/factory/scripts/landing.py`. I then ran the seven tests in `tests/test_land_base.py` that match `deletion or unmade or no_patch_round or reviewed_round`. All 7 passed.

The two tests that matter here are `test_a_patch_round_s_own_deletion_is_no_unmade_edit` and `test_a_deletion_after_a_reviewed_round_is_named_and_refused`. The second is parametrised over `git rm` and `git mv`, and each variant runs the landing path end to end:

1. A change is committed.
2. A reviewed patch round edits `README.md`.
3. A tracked file outside the folder is then deleted or moved.
4. `land-check` names the path in the batch's signals and reports `clear` as false.
5. `land` exits 1 with the "unmade" refusal and leaves HEAD unchanged.

For `git mv`, the new path is also named as "changed since its last review".
