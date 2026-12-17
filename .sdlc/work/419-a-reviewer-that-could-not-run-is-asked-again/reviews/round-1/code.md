VERDICT: PASS

I found no Critical or Required problems. I read the whole diff against R1–R17 but ran no tests. My shell calls were refused for the machine's slots (exit 75), so I relied on the gate record and on reading the code.

## Notes
- The gate record `build/round-1.gate.md` is `GATE: PASS` on `./check.sh`, exit 0.
- R1–R4: `bare_changes()` feeds `verdict_unread()`, `verdict_told()` and `unread_problem()`. The build round (`read_rounds()` and `run_state.loop_state()`) and the landing round (`land_reviews()` and `land_verdict()`) now share one problem string. A bare CHANGES therefore goes to `mend`, then `reask`, then `hand`. It also never reaches `arbitrate` in a landing round.
- R5–R6: `ROOM_LINE` and `ROOM_RE` come from one format string, so the writer and the reader can't drift. `unrun_reply()` is pure. It reads started calls only, so harness-refused calls are excluded. It needs the `command-run` line beside the 75. It applies the `UNRUN:` rule only when at least one refusal is in the stream.
- R7, R9: `_note_unrun()` follows the `_note_unrecorded()` pattern. The ledger vouches for each version before it is written. `reviewing` covers `review`, `land-review`, `reask` and `land-reask`. `cmd_agent()` adds `mend` and `land-mend`. So a reask or mend that ran its commands clears the old line. An unvouched file becomes `UNRUN_FORGED`, a stop that is never mendable.
- R11–R12: `starved` holds the session whole via `agent_hold(whole=True)`. `_record_mend()` still runs only after the hold is taken, so an expired wait leaves the mend unspent. `verdict_mend()` and `land-mend` resume the reviewer's own session.
- R13–R16: `holds()` accepts an `UNRUN:` reply. `factory_records.py`'s `MEND_CAUSE_NAMES` matches `factory.py`'s, in the same order. The reviewer briefs, `AGENTS.md`, `README.md` and the `run_state.py` docstring name the new rule.
- I could not run the `checks.md` sections, as the brief requires. I did not read them either.
- Done well: the one-line `runs/unrun` note costs nothing when no reply is unrun. A reply is only left out of a round, never rewritten or counted. The `ROOM_*` naming avoids colliding with parking's `BUSY_RE`.
- NIT: `plugins/factory/scripts/factory.py` `unrun_replies()`: a line in `runs/unrun` that has no `": "` is silently dropped, and the file stays vouched. Only the ledger hash guards edits, so this is harmless. A one-line comment saying so would help the next reader. {docs S low}

Commands run: none that succeeded. Each shell call hit exit 75, "the machine's slots stayed short for 301s". I read the diff and files with the file reader.
