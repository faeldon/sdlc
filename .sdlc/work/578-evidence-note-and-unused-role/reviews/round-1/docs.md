VERDICT: PASS

No doc turned false. The diff only rewords `EVIDENCE_NOTE` and drops the `role` parameter from `_wrong()`, which is a private function.

I found no stale doc line:
- A grep of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` finds no text that quotes the old note or `_wrong()`.
- The `docs/REFERENCE.md` match for "checks each against" (line 1210) is about intake, not evidence records.
- The old note's wording survives only in `tests/fixtures/*.evidence.md`. Those are records already written, which the intent says keep their header. They are fixtures, not docs I review.

## Notes
- NIT: plugins/factory/scripts/evidence.py:191: the old and new notes both say "this record's last run of it". That is accurate, so it needs no change. {docs S low}
- Done well: the note's new sentence matches the intent's Outcome. The unchanged parts of the note stay as they were.
- Read: the diff, `intent.md`, and the four docs the prompt named. I read them only by grep for the changed names and phrases, not line by line. I did not run the gate.
