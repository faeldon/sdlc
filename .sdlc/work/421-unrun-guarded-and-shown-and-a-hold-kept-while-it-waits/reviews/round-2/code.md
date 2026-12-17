VERDICT: PASS

## Notes

All three kept changes were made, and so was the nit handed to the builder:

- **Code (kept):** A `runs/unrun` the ledger once vouched for, then edited or deleted, now stops with `UNRUN_CHANGED`, which says to restore the copy `runs/edited.md` names. `test_the_changed_note_stop_clears_by_its_own_remedy` follows that message for both cases: removing the note leaves the stop in place, and restoring the copy clears it.
- **UX (kept):** "remove it" now appears only in `UNRUN_FORGED`, for a note the ledger never vouched for, and `test_a_never_vouched_note_clears_by_removing_it` shows that it works. `factory_records.py` holds both messages as copies, and `tests/test_modules.py` covers their names.
- **Docs (kept):** `AGENTS.md` now limits the hold-spending write to a reason other than still waiting, naming `only_waiting()`.
- **Handed nit:** The board's reading reports a deleted vouched note as `UNRUN_CHANGED`. `ever_vouched_in()` is pinned against `factory.py`'s `ever_vouched()`, including person's-write rows, rows for another change or record, and garbled lines.

My round-1 nit is still true. `card_reading()` is tested with a ledger path, but no test goes through `board.py`:

- NIT: tests/test_unrun.py:519: the board's wiring (`board.py` passing the ledger path to `card_reading()`) has no test; dropping the argument would silently lose the forged problem on the card {tests S low}

**Done well:** The remedy test performs what the message tells the person to do, so it checks that the stop can actually be cleared and not just how it is worded.

**Gate:** `build/round-2.gate.md` is green on attempt 2 (`./check.sh`, exit 0). Attempt 1 failed one `test_retro.py` test on a `git add` temp-file error, in code this change doesn't touch.

**Ran:** `env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_unrun.py -k "changed_note_stop or never_vouched or board_shows or gone_is_forged or unvouched_unrun" -p no:cacheprovider` (7 passed).
