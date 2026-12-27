VERDICT: PASS

## Notes
- Both Outcome items are in the diff:
  - `view()` in `scripts/register_github.py` now assigns each trusted notes comment instead of using `setdefault`, so the last one in the oldest-first walk wins. Its docstring and `_notes_posted()`'s docstring are updated to match.
  - The addition check in `plugins/factory/scripts/train.py` now reads `name in (state.get("ready_at_begin") or [])`.
- Only comments from `TRUSTED` authors reach the assignment, so an outsider's newer comment can't replace a member's. `post_notes()` still reads every notes comment through `_notes_posted()`, so the rerun check is unchanged.
- Both new tests would fail on the old code:
  - `test_an_entrys_newest_notes_are_read` posts two member notes and a newer outsider one, and expects the second member note. The old `setdefault` returned the first.
  - `test_a_join_check_reads_a_state_with_no_ready_at_begin` calls `_join_refusal` with `{"order": []}`. The old expression evaluated `name in None`, which raises `TypeError`.
- I did not run the tests, and I did not run the gate. `build/round-1.gate.md` shows `GATE: PASS` for `./check.sh --round --remote`, with `Scope: round`.
- Both changes are small and match the intent.
