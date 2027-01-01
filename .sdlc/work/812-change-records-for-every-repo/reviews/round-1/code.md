VERDICT: PASS

No Critical or Required findings. I walked R1–R13 against the diff. Each has code and a test that would fail without it. R13's docs are the docs reviewer's.

I did not re-run the gate. I read its record (`build/round-1.gate.md`), which shows `GATE: PASS` on `./check.sh --round --remote`.

- **R1–R4 (the four tables):** `reviewed()` takes dicts that `retro.py` has already read. `change_records.py` has no parser of its own. `metrics.stops()` is now shared with `summarize()`, and `_introducer()` is shared with `bugs_retro()`.
- **R6 (other repos' rows):** `_records_host()` keeps only numbers, `_records_words()` vocabulary words, shaped dates and `host-<k>:<n>` labels, and runs `_scrub()` before storing.
- **R7–R10 (the key):** `_records_key()` returns None when the base branch doesn't resolve, a host has `failed`, or a code file can't be read. `_records_reused()` treats a file with no `built` table, or one that isn't SQLite, as stale. The key is written in the same transaction as the rows, before `os.replace`.
- **R11 (retro and survey):** `_failures()` calls `_records_current(write=True)`. `_survey_failures()` calls it with `write=False` and falls back to memory, so it writes nothing.
- **R12 (811's tables):** `test_811_s_tables_are_kept_byte_for_byte` pins the five existing `CREATE` statements.

## Notes

- **Decisions D1 and D2:** both are open builder defaults and both are reasonable. D1 stubs `_records_path` instead of `_ledger_dir`, so the survey keeps its kept cases and the comparison means something. D2 stores `introduced_by` as `parse_trailers()` reads it, which reuses the shared reader as the constraints ask.
- **Done well:** `_host_at()` is split out of `read_host()`, so the key reads a host's head without copying the reader or reading its history. `_records_write()` removes its temporary file on failure. The key test suite has one test per part of the key.
- **Ran:** `pytest tests/test_change_records.py -n 2` gave 53 passed. I ran nothing else.
- NIT: scripts/retro.py:3995: `_numbers_only` has no docstring, though its neighbours do {docs S low}
