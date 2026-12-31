VERDICT: PASS

The change meets the intent. I found nothing Critical or Required.

- **Review signal (`landing.py`).** `_review_reach()` clears a path only when a reviewed round changed it and opened on content a review had already read.
  - An unvouched or unreadable ask record, snapshot or opening tree clears nothing.
  - A path the snapshot doesn't name is taken as the fork holds it, which matches what a snapshot holds (only paths the change touches).
  - `patch_unreviewed()`'s `{**held, **reach}` merge is consistent with `_review_reach()` dropping a path whose reviewed content equals what the commit holds.
- **Split files (`factory.py`, `train.py`).** `split_sides()` needs at least 3 lines with `\w\w` content moved from the conflicted file into another. It reads commits from both sides, so it doesn't matter which change made the split.
  - The fence, the prompt part (`## split` in `train-resolve.md`), the resolver line and the carried staging all follow the deleted-file path.
- **Gate limit (`patch_round.py`).** `patch_verdicts()` and `_train_verdicts()` now check the gate record's failure count against `PATCH_FIXES` before the `.fixes` file.
- **Gate record.** `build/round-1.gate.md` is `GATE: PASS` (round scope). Its evidence record and the builder's report agree on the tests added. I didn't run the gate or any `checks.md` section.

## Notes
- NIT: plugins/factory/scripts/factory.py:14290: `SPLIT_LINES_MIN = 3` is a fixed heuristic, so a split of one or two meaningful lines still stops the landing for the person. It fails safe. {robustness S low}
- NIT: plugins/factory/README.md:1117: the added sentence runs past the line wrapping used around it. {style S low}
- Done well: each fix has a test that fails on the old code, and the builder's report says it broke each fix on purpose and the matching test went red. The brackets-only case (`braces.txt`) and the case of a file the splitting commit changed but moved nothing to (`README.md`) are both tested.
- I read the diff and the builder's report. I ran no tests.
