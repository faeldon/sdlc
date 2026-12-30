DECISION: READY

**Why**
- The diff only deletes four id-less guards that no input can reach. `inbox_entries()` is the only source of entries, and `parse_entries()` makes an entry only from a heading that carries an id.
- The `rank` guard in `_next_themes()` is left alone, as the intent asks. The code review and the docs review both returned PASS, with no findings.
- The one red test in the builder's remote gate was a timing test this diff doesn't touch (`test_hand_gate.py`). It passed when rerun locally. The round gate record is `GATE: PASS`.

**Open items**
- None.

**Decisions to confirm**
- None. There is no `decisions.md` and no open default.

**What the person should see at the landing**
- SHOWN: The remote gate's one red test, `test_hand_gate.py::test_a_hand_gate_gives_up_after_its_wait_and_records_nothing`, is a timing test the diff doesn't touch. It passed when the builder reran it locally. I did not check that against the evidence record.
- SHOWN: Neither reviewer re-traced the builder's argument that every entry comes from `parse_entries()`. The code reviewer judged it consistent with the diff, and I did the same.
- SHOWN: The build report says the gate mirror's Actions budget runs out around 2026-12-31.

**For the person at ship**
- Look first at the four deletions in `scripts/sdlc.py`: `_standings()`, `next_up()`'s `waits`, and the `--all` waiting row in `cmd_status`. The fourth is `_free_and_held()` in `tests/test_next_up.py`.
- No published interface is touched. The intent lists its contracts as none.

- IMPACT: none — it removes unreachable branches, and no command prints anything different.

**Undone items**
- There is no `notes.md`, so there are no unticked items to dispose of.
