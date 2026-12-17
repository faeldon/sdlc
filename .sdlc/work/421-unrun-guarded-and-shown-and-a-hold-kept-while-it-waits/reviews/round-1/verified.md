- KEPT: code: C1: plugins/factory/scripts/factory.py:2509: once `runs/unrun` has been vouched, removing it as `UNRUN_FORGED` instructs returns the same stop on every rerun, and `_note_unrun()` won't vouch a fresh note. The stop needs a remedy that works (restore a version the script wrote), pinned by a test that follows it, with `factory_records.py`'s wording in step
- KEPT: ux: C2: plugins/factory/scripts/factory.py:2475: `UNRUN_FORGED` says "remove it, then rerun" for an ever-vouched note, edited or missing. That case should say to restore the last version the script wrote, with "remove it" kept only for a never-vouched note and the pinned copy at `scripts/factory_records.py:186` in step
- KEPT: docs: C3: AGENTS.md:133: it says any approving hold that doesn't start gets `RELEASED:`, but `cmd_start()` now leaves a hold unspent when its only reason is still waiting on its changes (`only_waiting()`)

## Notes

- I read the intent, plan, `decisions.md`, the diff of `factory.py`, `factory_records.py` and `AGENTS.md`, `test_a_vouched_unrun_note_gone_is_forged`, and `build/round-1.gate.md` (PASS, `./check.sh`, exit 0). I ran no tests, since the code settles all three.
- C1 and C2 are one defect raised by two roles and should get one fix. `unrun_replies()` returns `UNRUN_FORGED` for a missing note whenever `ever_vouched()` is true, so "remove it" can't clear that stop. The new test pins the stop but never follows the message.
- D1 (reuse the wording) is marked superseded by D2, which is still an open default and asks for the same fix as C1 and C2.
- A restore message has to say where the script's version can be found. A note deleted outside a builder or resolver session may have no `.before` copy, and the ledger holds hashes, so the builder should check that the named source exists.
- D3 (`status` shows no round counts, though the intent's Outcome names it) was not among this round's changes and is left for the person.
