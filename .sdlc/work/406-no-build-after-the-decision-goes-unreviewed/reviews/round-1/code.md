VERDICT: PASS

The change covers R1–R10, and the new tests for them pass. The gate record `build/round-1.gate.md` shows PASS (R11).

## Notes
- **R1–R4, R8:** `decided_after_decision()` is called from `_task_prompt()`'s `decided` branch. It runs after the not-a-decided-line check and before the prompt is built, so the older refusals keep their order and words. It tests for the file `decision.md`, so a restart's `decision-<n>.md` archive doesn't count as a decision.
- **R5:** `run_state.py` adds a problem when `decision.md` exists and the latest build is unreviewed. That makes the reading a `stop`, never `handback`, `precheck` or `done`.
- **R9, R10:** `checks.md` holds the checks for the skill and README text, and the text they look for is present in both. The `decide` span the first check reads is 44 lines.
- **Done well:** the guard sits at the single choke point, so it stops the session, the cost row and the ledger write together. The stop is layered behind it as defense in depth, and the tests cover READY, ESCALATE, unreadable and autopilot.
- **Tests run:** I ran 11 named tests from `tests/test_factory_decisions.py` and `tests/test_factory_loop.py` (selected with `-k`), and all 11 passed. I did not run the gate or any `checks.md` section.
- **Nits:** none.
