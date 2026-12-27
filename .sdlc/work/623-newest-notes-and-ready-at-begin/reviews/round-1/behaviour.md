VERDICT: PASS

No CHANGE items, no decisions.

## Notes
- The spec names no end-to-end command, so I ran the closest path: the change's own tests. `entries --notes` on an issues register reads through `rg.notes_of`, and the train's addition check is `_join_refusal`.
- `checks.md` doesn't exist for this change, so I read no acceptance checks.
- Both changes match the Approach. `view()` now assigns each trusted notes comment, so the newest wins. The `ready_at_begin` default is now parenthesised.
- Only a trusted member's comment is assigned, so an outsider's newer comment still can't replace the notes.
- `_notes_posted()` still reads every notes comment, so 621's rerun check is unchanged. Only its docstring changed.
- The Outcome says the notes test "fails with today's `setdefault`". I didn't run it against the old code to confirm that.

## Evidence
- I read the gate record, `build/round-1.gate.md`. It shows `GATE: PASS`, `Scope: round`, exit 0. I did not rerun the gate.
- I read the diff against the base: `train.py` (1 line), `register_github.py`, and two tests.
- I ran three named tests, and all three passed:
  - `test_an_entrys_newest_notes_are_read`: two member notes comments plus an outsider's newer comment read back the second member's text.
  - `test_stopped_notes_are_posted_over_older_ones`: 621's rerun test, which still passes.
  - `test_a_join_check_reads_a_state_with_no_ready_at_begin`: `_join_refusal` on `{"order": []}` returns the ready change with no `TypeError`.
