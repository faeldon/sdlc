VERDICT: PASS

I found no Critical or Required findings. I didn't run any test myself. The gate record (`build/round-1.gate.md`) is `GATE: PASS` for attempt 1, and I relied on it.

Each requirement has code, and each requirement with a test has the test the spec names:
- **R1, R10:** `land_batch()` now holds a change whose newest attempt timed out before anything runs. After `--begin` it runs `accept` only for the changes in `--begin`'s `accept` list. The old pre-train accept loop is gone.
- **R3, R9:** `accept_checks()` ejects each change that doesn't pass, and `train_ran()` keeps the hold `land_batch()` already gave it (`held.setdefault`). A refused eject ends the train with `train --stop`.
- **R4:** `TRAIN_COMMANDS` has `eject`.
- **R5, R6, R7:** `_train_eject()` takes checks still due as the fault, using `_accept_fault()` and `landing.accept_due()`. It records the change through `_record_left_out()` with the spec's way on. `_moved_undo()` is one helper shared by eject and stop.
- **R8:** The spec says `_train_reading()` already ends a train with no live change, so the diff adds no code for it. The train test covers it.
- **R11:** `BRING_UP_WAY` is held once in `train.py` and `_train_begin()` puts it on every refusal.
- **R12:** The docs and the `checks.md` section match the new wording. The `checks.md` section only a revert could fail, so I didn't run it.

I found the test for every named case by name in `tests/test_autopilot.py` and `tests/test_train.py`.

## Notes
- NIT: plugins/factory/scripts/train.py:2603: the `_moved_undo()` docstring is garbled: "offered once it is put back only while…". Reword it as "The undo of begin's move of `mine`, offered only while the put-back didn't undo the move and the work is uncommitted (422)…" {docs S low}
- Done well: both `--begin`'s `accept` and the eject's fault read `accept_due()`, so the three call sites can't disagree. A refused eject falls back to `train --stop`, which keeps the existing contract.
- Commands run: `git diff`, `git status`, and a grep that confirmed the named tests exist.
