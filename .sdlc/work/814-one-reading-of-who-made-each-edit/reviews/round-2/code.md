None only arises with rounds, so the fix holds and the test passes.

VERDICT: PASS

The change kept last round is done. In `_land_step()` at lines 3549 and 3604, `round_owners()` returning `None` now refuses with `ROUNDS_UNREAD` before `_ship_args()` runs, with no stray plain line. `round_owners()` returns `None` only when `patch_unamended()` is non-empty. It returns an empty reading when there are no rounds, so an unconditional check is equivalent to the suggested one. `test_a_round_tree_git_cant_read_is_never_clean` now covers `stage: test`. It asserts the unread refusal, that `UNSNAPPED` isn't written anywhere, and that the round's file is still there.

## Notes
- NIT: tests/test_modules.py:1: `_factory_beside()`'s docstring says "all eight others", but there are twelve modules now (wrong before this change too) {docs S low}
- NIT: plugins/factory/scripts/round_edits.py:153: `earlier |= mine` also counts a stopped round's paths that no done round took in. R6's exemption can therefore cover a file a stopped round made, edited by hand, then changed by round k. A line in `_rounds_made()`'s docstring should say which reading was meant {robustness S low}
- NIT: plugins/factory/scripts/round_edits.py:125: a path two rounds made now goes to the later one for rounds with no end tree too. The old code did this only for rounds with `ends`. R3 supports it, but the spec's case list A–G doesn't name it {docs S low}
- Done well: the unread reading is refused once, early, in the same words on the first and rerun paths, and the test pins both the refusal text and that no advice to delete the file is written.
- Ran `tests/test_land_base.py -k cant_read_is_never_clean`: 4 passed. I didn't run the gate.
