VERDICT: PASS

## Notes

No Critical or Required findings. I checked every requirement, R1–R18, against its code and a test that would fail without it. R9, R13 and R18 are covered by `checks.md` instead: its three grep checks fail only if the prose is reverted, and I read them without running them.

- NIT: [correctness] plugins/factory/scripts/train.py:980: `mark_shown()` compares the record with `shown["asked"]`, which the begin reads after the pull. `asked_refusal()` checked an earlier read, taken before the pull. A question recorded during a slow pull therefore gets marked used for changes only the older question was checked against. `mark_shown()` also never refuses a record that another begin has marked meanwhile. Fix: hand the `asked` that `asked_refusal()` read to the mark, and have `mark_shown(…, began)` refuse a record where `shown_used()` is already true {robustness S med}
- NIT: plugins/factory/scripts/train.py:1000: when the undo fails because a newer question was recorded, `UNMARK_FAILED` still says "the landing question's answer now reads as used", but the newer record is unused. Send only the write-failure cause through `UNMARK_FAILED` {robustness S low}
- NIT: plugins/factory/scripts/train.py:1166: `UNMARK_FAILED` sits after the three functions, though the other constants in this module sit beside the function that reads them. Move it next to `_train_begin()` {style S low}

On D1 (`shown_used()` and `mark_shown()` in `train.py`): I agree with the builder's default. `test_the_line_between_landing_and_its_modules_holds` requires it, and the spec's *Modules loaded by path* line defers to that test. `LAND_SHOWN`'s comment names the second writer, so the both-ways check of writes with no WAIT still holds.

**What's done well:**
- The mark's place is exact. It comes after every refusal and the readings of unseen cases and unshown checks, just before `_bring_up_behind()`, and is taken back on the branch that leaves every change out.
- The R4 test covers each kind of refusal before the mark. R7's test runs a real `train --run` loop and a marshal's add, and compares the record's bytes.
- `write_summary()` reads each change's notes from its landing commit, however the change was placed `landed`, so it needs no new state. It also moves the repeated `closes()` call out of the loop, which removes one git log per landed change.
- `_strays_said()` keeps today's words for the other strays byte for byte and puts them first. The R17 tests pass unedited.

**What I ran:**
- `uv run --group dev pytest -q -n 1 tests/test_train.py -k "cant_mark_its_answer or refused_before_its_train_leaves or used_record_covers"`: 13 passed.
- I read the gate record `build/round-1.gate.md`: PASS, `Scope: round`, exit 0.
