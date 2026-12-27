VERDICT: PASS

No Critical or Required findings. Each of R1–R10 has code, and a test or a `checks.md` check that would fail without it.

## Notes
- I read the diff and the gate record, `build/round-1.gate.md`, which is PASS (`./check.sh --round --remote`, exit 0). I ran no tests myself.
- **R1:** `_put_back()` now returns a refusal from `_amend_record()` before anything moves. `_amend_left()` puts the eject's and stop's own amend refusals into `problems`. The test is `test_a_put_back_reads_the_record_s_refusal`.
- **R2–R5:** the stop and eject tests, and the done-and-left-rounds test, cover carrying a stopped round's edits uncommitted. The README and `skills/land/resume.md` wording match.
- **R6:** the refusal names each path and says to rerun `train --eject <NNN>`. The test is `test_left_edits_that_cannot_apply_refuse_naming_them`.
- **R7:** the order is right: the check runs in a scratch index, then `put_back_from` is saved, then the amend, clear, reset, carry and re-apply. A refusal after the clear goes through `_give_back()`. The test is `test_a_refused_reset_gives_the_edits_back`.
- **R9:** `_amend_record(leave=…)` leaves those paths out and unstages them. The test is `test_amend_record_leaves_what_it_is_told_to`.
- **R10:** the `checks.md` section covers the README sentence and the old test phrase being gone.
- Decision D1 (unstage a `leave` path that is already staged) is an open default of the builder's. The code matches it, and it is consistent with R4 and R9.
- NIT: plugins/factory/scripts/train.py:`_index_entries`/`_give_back`: `_give_back` takes the `index` snapshot as a list of `ls-files -s` strings and re-splits it on a tab. A small typed helper would read more clearly. {refactor S low}
- NIT: plugins/factory/scripts/train.py:`_put_back`: the function is long, with about eight early returns. Splitting the "left edits" phase into its own helper would help. {refactor M low}
- Done well: the check runs in a scratch index before anything moves, the undo tree is recorded first, and `_counted_dirty()` is shared with `_amend_record()`, so the two count dirty paths the same way.
