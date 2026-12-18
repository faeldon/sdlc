# 449 — Plan

> How the build goes: the files it changes, its order as working slices, the tests that prove the
> intent's Outcome, and what a revert wouldn't undo.

## Files to change

- `plugins/factory/scripts/factory.py`: `machine_slots()` keeps the last CPU reading it took
  (`seen`: the entry's `_read_cpu()` for a step with a measure, and each poll's) and passes it
  to `_read_memory(where, seen)`, its one caller, which, with one, adds `load`, `cores`
  (`usable_cores()`) and `stalled` to the JSON it writes. With none, the same two keys as today.
  The write stays inside `suppress(OSError)` around `_record_write()`; the reading is a record
  alone, never passed to admission. *Changed while building:* the intent's Approach had
  `_read_memory()` read the CPU itself, but that is a new read for every step, which 366 R5
  forbids for a step admitted by weight (`reads no CPU past its entry`, pinned by nine tests in
  `tests/test_machine.py`), and the intent itself says the figure is "read at admission and thrown
  away": so the reading admission took is kept instead. A step admitted by weight keeps none.
- `scripts/factory_records.py`: `read_reading()` gives `load` (finite number, 0 or more, as
  `read_hold()` checks `cores`), `cores` (`_whole()`, 1 or more) and `stalled` (a bool), each None
  unless well-formed; an older file without them still reads.
- `scripts/sdlc.py`: `cmd_status`'s `■ Machine` line gains ` · cpu <load>/<cores>` (one decimal on
  the load, `, stalled` when PSI said so) when the reading has both numbers. `machine_use()` passes
  the reading through unchanged; its docstring names the new keys.
- `scripts/board.html`: `machineLine()` alone adds the same ` · cpu <load>/<cores>` words after
  the memory words, by `h()` as now.
- `docs/REFERENCE.md`, `plugins/factory/README.md`: the sentence on the reading names the CPU
  figures. `plugins/factory/MACHINE.md` (found while building: it explains the strip's words one
  by one) gains a bullet for `cpu …`.

Reused: `_read_cpu()`, `usable_cores()`, `_record_write()`, `_whole()`, `_run_time()`.

## Work order

1. **Writer.** Test: a step admitted by fit, `cpu_reading()` stood in, keeps the reading it
   entered on, and the one its last wait for cores decided on, with no extra read; a step
   admitted by weight, or with no reading, one that fails or one that won't read, keeps only
   `pressure` and `at`. Then the code.
2. **Reader.** Test: `read_reading()` on a file with good figures, without them, and with each
   malformed (bool load, NaN/negative load, zero or float cores, non-bool stalled). Then the code.
3. **Status.** Test: a reading with figures in the git common dir and a live hold, `status` prints
   `cpu 11.7/10` (and `stalled`); with none, no `cpu`. Then the code.
4. **Board.** Test on `machineLine()`'s source: the `cpu` words come from `r.load`/`r.cores`, only
   when both are numbers. Then the code. Docs last.

## Tests

- Slice 1 proves Outcome 1 and 2 (writer side) and the constraint that a failed reading writes
  memory alone.
- Slice 2 proves Outcome 3.
- Slice 3 proves Outcome 4 and Outcome 2's `status` half, through `machine_use()`.
- Slice 4 proves Outcome 5 and Outcome 2's board half.

## Rollback

Nothing outside the tree: the reading file in the git common dir is rewritten at the next memory
reading, and an older reader ignores the extra keys.
