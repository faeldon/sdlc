- KEPT: code: C1: scripts/closing.py:411: no close test would fail if the machine-wait spans were no longer wired into the ready and idle splits (R13); every close test expects the four fields to be 0
- KEPT: test: C2: tests/test_archive.py:2519: no close test commits `runs/machine-waits.jsonl` and asserts non-zero `wait_pool`, `wait_memory`, `idle_pool` and `idle_memory` with `idle_slot` 0 (the same gap as C1, so one test covers both)
- KEPT: test: C3: tests/test_machine.py:1059: no test makes two waits in one change folder, so a row that overwrote the last instead of appending (R10) would pass
- KEPT: test: C4: tests/test_gate_queue.py:755: no test switches cause within one wait, so neither the ticket's rewrite on a change (R2) nor the split of the seconds into both `pool` and `memory` is covered
- KEPT: test: C5: tests/test_board.py:4539: the read-only test compares names and mtimes, so a `machine_use()` that tried the existing slot locks would still pass (R7, R16)
- KEPT: docs: C6: docs/REFERENCE.md:2111: says `ready_wait` splits into "six fields", but the list that follows names eight
- KEPT: docs: C7: docs/REFERENCE.md:2127: says `idle` splits into "five fields", but the list that follows names seven
- KEPT: docs: C8: docs/REFERENCE.md:1754: the `pipeline` paragraph's list of records omits `runs/machine-waits.jsonl`, and its *Speed* sentence omits the waits for the machine that `_machine_text()` now prints

## Notes

- I ran no tests. I settled each claim by reading `scripts/closing.py`, `scripts/retro.py`, `plugins/factory/scripts/factory.py`, the named tests and `docs/REFERENCE.md`, plus greps across `tests/`.
- `build/round-1.gate.md` reports `GATE: PASS`. Attempt 2 ran the round check (`./round-check.sh`, `Scope: round`) and exited 0. The part of its output kept there shows no pytest count. Attempt 1 failed with 2 tests failing, 5690 passed and 62 skipped.
- C5: `machine_slots()` opens every slot file with `O_CREAT`, so while a step is live they all exist, and trying their locks would change neither a name nor an mtime.
- C8: `pipeline.machine` is already described near line 2145, so a short pointer from the paragraph at line 1754 is enough.
