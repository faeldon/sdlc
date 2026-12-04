I found no conflict markers in `AGENTS.md` or `plugins/factory/scripts/factory.py`, and I made no edits. An earlier pass had already merged both files; I checked each against the two specs. The slice I ran has one failure, which needs a test edit outside my files.

**`AGENTS.md`**
- 280's wording is kept: with no trustworthy record, or one whose latest write failed (`runs/unrecorded`, `unrecorded()`), the evidence fails. The old-rules fallback (`read_evidence()`, `is_read()`) is gone.
- The main-side `reask` and `hand` sentence is kept: a reply still unread after its mend is a `reask` stop, then `hand`.
- The `mended` sentence ends with `; a reply still unread after its mend …`, so both changes read as one passage.

**`factory.py`**
- 280 side: `evidence_problems()` no longer falls back to `read_evidence()`. A missing, unvouched or unrecorded record each returns one named problem. The comment above `_record_evidence()` now says a record that can't be written is noted in `runs/unrecorded` and the reply stops (280).
- Main side: the `FILE_READERS`, `READ_NOT_RUN` and `_reads_a_file()` check from 278 is kept. So is the `REASK` and `land-reask` handling in `cmd_agent`, which now logs `{role} {rnd}{kind}` to `MENDED`.
- The `evidence_problems()` docstring joins both: the 278 file-read refusal and the 280 no-record sentence.
- `grep` finds no `read_evidence(` or `is_read(` call left. `read_evidence_record` is the new record parser.

**One test fails after the merge:** `tests/test_land.py::test_a_landing_round_reasks_once_then_stops`.
- 280 changed the test helper `_replies()` to return `said_calls(reply)`, so the stand-in session now "ran" `uv run pytest -q` with exit 0.
- The test is main's own (264). After the reask it expects `("stop", [], [])` for a reply that is still `NO_EXIT`. With the helper's new calls the record shows the command run, so the verdict is `pass`.
- I can't fix this: the test files aren't ones I may edit. The fix is to give that one test a stand-in session with no calls, so the reask reply has no record and stops.
- 280's spec is not left short. The failure comes from the test helper, not the merged code.

**Noticed and left alone**
- The other 307 tests in the three files I ran pass.

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_evidence_record.py tests/test_factory_loop.py tests/test_land.py
$ uv run --group dev pytest -q tests/test_land.py::test_a_landing_round_reasks_once_then_stops
$ ! grep -n 'read_evidence(\|is_read(' plugins/factory/scripts/factory.py AGENTS.md
