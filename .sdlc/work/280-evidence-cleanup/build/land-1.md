I resolved both conflicts. One test fails on the stacked result, and it is in a file I'm not allowed to edit.

## Resolution

**`plugins/factory/scripts/factory.py`**: the only conflict was the `evidence_problems()` docstring.
- From 278 (HEAD), I kept the sentence that a file read but never run (`_reads_a_file()`) is refused in words saying a Read-tool read is no command.
- From 280, I kept the sentence that with no trusted record, or a failed latest write (`unrecorded()`), the reply is one problem naming the record, its own lines never read. I dropped 278's now-false clause "`read_evidence()`'s rules apply as before (R9)".
- The code outside the conflict merged cleanly. `command_parts()`, `_reads_a_file()` and `unrecorded()` all still exist, and 280's removal of `read_evidence()`, `is_read()` and `READS` leaves nothing of 278's code dangling.

**`AGENTS.md`**: the evidence paragraph conflicted between 264 and 280.
- From 280, I kept the "no old-rules fallback; evidence fails, `runs/unrecorded`/`unrecorded()`" wording.
- From 264, I kept the sentence that a reply still unread after its mend is a `reask` stop, run only behind the person's yes (`--task reask` / `--task land-reask`, `reasked()`), and after it `hand`.
- I took 280's re-wrapped text as the base and spliced the 264 sentence in.

## Not kept
`tests/test_land.py::test_a_landing_round_reasks_once_then_stops` (from 264) fails on the stack:
- After the reask it expects `next == "stop"` but gets `"pass"`.
- 280 makes stand-in sessions write a vouched record from the calls the reply says it ran (`said_calls()` and `_recorded()` in `tests/factory_helpers.py`).
- The reask in 264's test replies with `NO_EXIT`, which cites `uv run pytest -q` with no `exit:` line. With 280's helpers that reply now has a record and its command counts as run, so the evidence passes and no stop follows.
- That fixture assumes the old rules, where a missing `exit:` fails. It needs updating, for example a reask stand-in whose session has no run recorded or one that exits non-zero. It is a test change, outside the files I may edit, so I left it.

Everything else I ran passed (200 tests).

## Noticed, left alone
Other 264/269/278/279 tests that rely on typed `exit:` lines may fail the same way. I ran only the evidence, module, mend and reask tests, not the full suite.

## Evidence

$ grep -n '^<<<<<<<\|^>>>>>>>' AGENTS.md plugins/factory/scripts/factory.py
$ uv run --group dev pytest -q -n auto tests -k "evidence or modules or mend or reask"
