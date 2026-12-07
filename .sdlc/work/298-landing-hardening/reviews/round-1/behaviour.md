VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/evidence.py:213: `_note_unrecorded()` vouches its rewrite even when the note it read wasn't vouched. A hand-edited `runs/unrecorded` stops a reply at first, but once another reply's run is recorded the edited text is vouched and `unrecorded()` returns None. R4 says a note with a line deleted is never read as "no failed write". Leave a note that is present and unvouched unvouched when rewriting it, and test that the stop survives another reply's recorded run.

## Notes

**End-to-end path.** The spec's only end-to-end path is the person's check after landing, on a real train, which I couldn't run. I ran the closest things instead:
- The tests for the new behaviour, selected by name from the four changed test files: 107 passed.
- The portable tests in `tests/test_land.py` and `tests/test_train.py`: 104 passed, 1 skipped.
- A scratch script against the built `factory.py` in a temporary git repo, which shows the failure above:
  - The note the script wrote reads as `disk full`.
  - After a hand edit it reads as "isn't a record the script wrote".
  - After another reply's run is recorded, the edited text is vouched and the first reply reads as None.

**How the edit can happen.** `WATCHED` stops a builder or resolver session that edits the note. It doesn't cover a hand edit or a behaviour reviewer's shell. The scratch script calls `_note_unrecorded()` and `unrecorded()` directly; I didn't drive a full `factory.py agent` run.

**Suite.** `build/round-1.gate.md` records the gate as passing on this build, and I didn't rerun it.

**checks.md.** The change has no `checks.md`, so there are no acceptance checks to assess. It has no `decisions.md` either.

## Evidence

$ uv run --group dev python /tmp/behaviour-298/note.py plugins/factory/scripts/factory.py
$ uv run --group dev pytest -q -m portable tests/test_land.py tests/test_train.py
$ uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py tests/test_evidence_record.py tests/test_factory_edits.py -k "recover or untracked or unrecorded or rewrote or failed_record or sed_backup or conflict_stages or symlink or status_once or plain_line or read_only_command or stack_conflict or replay"
