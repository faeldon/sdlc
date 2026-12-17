DECISION: READY

**Why**
All three parts of the intent are built and tested by the reviewers' account: `runs/unrun` is watched and guarded, the board shows an unrun reply as unrun, and a hold that is only waiting stays unspent. Every round 2 reviewer passed, including on the three changes kept from round 1. Round 2's gate is green on attempt 2, and attempt 1's single failure was a git temp-file error in a `test_retro.py` test this change doesn't touch.

**Open items**
- None. No CHANGE is unresolved. The round 2 nits (the untested `board.py` wiring from code, the README line wrap from docs) are low value and recorded in `findings.md` as minor.

**Decisions to confirm**
- CONFIRM: D2: the build gives a once-vouched `runs/unrun` that was later edited or removed its own stop, `UNRUN_CHANGED` (restore the copy `runs/edited.md` names, or ship by hand), where the intent's Outcome named `UNRUN_FORGED`, whose "remove it" can't clear that stop. Your yes at the landing is enough: it changes only the message, the run still stops as the intent asks, `plan.md` explains the departure, and `test_the_changed_note_stop_clears_by_its_own_remedy` follows the remedy for both a delete and an edit.

**For the person at ship**
- Look first at `plugins/factory/scripts/factory.py`: `unrun_replies()` and `_note_unrun()` decide when a missing or edited note stops a run. Then look at `only_waiting()` in `cmd_start()`, which decides when a held yes is kept.
- The intent says the unrun reading shows in "the board's and `status`'s round counts", but `status` shows no round counts, so this appears on the board alone. You've already marked that seen (D3).
- No reviewer saw the new struck-through UNRUN chip rendered. UI and UX judged it from source and noted that its meaning is carried only by a hover tooltip.

**Release impact**
- IMPACT: patch — fixes how an unrun reply is guarded and shown and stops a still-waiting hold from losing its yes; nobody holding the previous release has to do anything differently.

**Undone items**
- UNDONE: The `tell` tests in `tests/test_factory_edits.py` (378, 412) fail when the suite runs inside a factory agent's session, which has `SDLC_FACTORY_AGENT_SESSION` set, so `tell` refuses. They pass with it unset. A conftest fixture that unsets it for the tests would let a builder run them as they are. → nit: tests/conftest.py, tests/test_factory_edits.py: Unset SDLC_FACTORY_AGENT_SESSION in a fixture so the tell tests pass inside an agent session {tests S med}
