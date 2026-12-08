- KEPT: behaviour: C1: plugins/factory/scripts/landing.py:214: when a host's note names its own `run:` folder, an inconclusive run reads as a pass at the landing. `run-cases` keeps that path in the note (scripts/sdlc.py:4703) but writes `inconclusive: true` only to the `scope.json` in its own folder. `_case_record()` follows the note's path, so the landing shows no inconclusive line or signal and no "approved as shown" clause, though docs/REFERENCE.md says it does. Make the landing find the inconclusive result in this case too, and add a test for a note with its own `run:`.

## Notes

- I settled this by reading the code and ran no tests or gate. `_cases_part()` takes `inconclusive` only from `_case_record()`, which opens `<note's run>/scope.json`, and `cases_note_lists()` and `read_cases_note()` both take `run:` from the note.
- The new test in `tests/test_land.py` (line 5102) only covers a note whose `run:` is the folder holding the record, so it doesn't catch this.
- This is not a repeat of the round 1 finding. That fix added the read of `inconclusive`, and this is a path where the read still misses it.
- For the rework: C1 suggests that `run-cases` add its own `run:` last, on inconclusive notes only. Both parsers take the last `run:`, so that would work. R12 and docs/REFERENCE.md:156 say `run:` is added only when the note has none, so the REFERENCE.md sentence would need to say there is an exception.
- `test_a_hosts_note_naming_its_run_keeps_it` uses exit 0, so it can stay as it is.
