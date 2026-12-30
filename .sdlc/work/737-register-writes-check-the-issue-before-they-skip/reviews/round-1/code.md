I've read the spec, the build report, the gate record and the full diff, and I haven't found a defect. I ran no tests myself. The gate record shows `./check.sh --round --remote` passing.

VERDICT: PASS

## Notes

- Correctness: each requirement has code and a test.
  - R1–R3: `_Run.once()` now skips a write recorded `done` or `sending` only when `shows` finds it in the listing or in the issue read directly. The listing is tried first, so a clean run makes no extra call (R12). If the direct read fails, `once` returns before it touches the record (R13).
  - R4: the `sending` state also goes through the check, which closes the lag duplicate.
  - R5: a move records `from` before the post. `_finish_move()` then finishes it from the record's comment id only, never from the id alone.
  - R6: `_retire()` marks every copy with the same text, each under its own key. `_shut()` handles the issues those copies sit on.
  - R7: `_posted()` goes through `_entry_of()` and counts only `TRUSTED` authors.
  - R9: the rename's `to` is recorded before the comment edit, and every rerun reuses it.
  - R10: `retitle()` keeps its guards and also accepts a body marked with the `renamed_from` id.
  - R11: `_post_once()` compares only the newest member comment under the mark, and `_notes_posted()` is gone.
  - R14: the new `from` and `to` fields are only added, so an old record without them still reads.
- Contract:
  - Every write is still recorded `sending` before its call.
  - `closing.py` and the tracker are untouched.
  - A rename's new id is never taken twice.
  - `block:` keeps the old skip, which is stated.
  - D1 and D2 are builder defaults, and both read as reasonable. D1 closes the seed issue a duplicate copy sat on, and D2 requires the `file:` key to be on record before a stopped filing counts as a rename's rerun.
- Done well: the checks are small pure functions, one per kind of write. `once()` reads at most one issue between writes. The builder says each test was proven red by a break and then put back.

- NIT: scripts/register_github.py:733: the comment `# Each issue read directly this run, until the run writes to it.` only restates the code and the `once()` docstring. Remove it. {style S low}
- NIT: scripts/register_github.py:541: the comment `# A rename's rerun is this edit's to finish, as a filing a stop cut short is (`skipped`).` restates what `_renaming()`'s docstring already says. Consider removing it. {style S low}
- NIT: scripts/register_github.py:1007: the comment `# A rename's rerun files nothing: …` restates the lines under it. {style S low}
