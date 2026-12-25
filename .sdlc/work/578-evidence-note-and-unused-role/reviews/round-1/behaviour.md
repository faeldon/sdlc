VERDICT: PASS

## Notes

- Check 1 (`_wrong()` signature): I expect it to pass. `evidence.py:1300` is `def _wrong(text: str, run: Run) -> str | None:`. The call at line 1383 is `if wrong := _wrong(part or command, run):`. No `_wrong(...role` text is left.
- Check 2 (note text): I expect it to pass. The concatenated string contains "A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran." It ends with "Never edited: `land` refuses a record it didn't write." I checked the literal text across the implicit string concatenation.
- The spec is Tier 1, so there is no spec.md. The intent's Approach is the reference.
- The gate record `build/round-1.gate.md` is PASS (attempt 2 is a remote round check). I did not rerun the gate.

## Evidence

This change has no CLI path, so I took the closest one: the evidence module's own tests. I read the diff against the merge base. It touches only `plugins/factory/scripts/evidence.py`, with three changes:

- `_wrong()` loses its `role` parameter.
- The single caller in `_judged()` is updated.
- `EVIDENCE_NOTE`'s middle sentence is reworded.

`_judged()` keeps its own `role`. I ran `uv run --group dev pytest -q -n 2 tests -k evidence`. It showed 168 passed.
