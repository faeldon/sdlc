# Notes

- [x] `_append_wait()` (359) still makes a change's `runs/` folder when a `check` on a change → dropped: the same fault as the `pre-existing:` item on `factory.py:5154`, which is filed as a bug
  built by hand waits past the grace, after which the hand gate refuses it as a factory run and
  the board shows it as one. 360's use rows never make the folder (D1); the wait rows could
  follow the same rule.
- [x] `factory_records.machine_use()` (a run's use rows, 360) and `sdlc.py`'s `machine_use()` → dropped: the spec named the reader, the two live in separate modules, and nothing behaves wrongly
  (the board's strip, 359) share a name for different things; the spec named the reader, so it
  was kept.

- [x] pre-existing: plugins/factory/scripts/factory.py:5154: `_append_wait()` goes through `_record_write(append=True)`, which creates `runs/`. A `check` on a change built by hand that waits past the grace therefore marks it as a factory run, and the hand gate then refuses it. The builder also noted this in `notes.md`. → bug: 2026-12-13-22
- [x] pre-existing: plugins/factory/scripts/factory.py:5086: `_record_write(..., append=True)` follows a symlink at a record path in the change's tree. The builder controls that tree, so a factory-written JSON line could be appended to a file outside it (Low). The fix is to open with `O_NOFOLLOW`, or to refuse a record path that is a symlink. → bug: 2026-12-13-23
