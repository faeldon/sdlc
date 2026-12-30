VERDICT: PASS

The hand gate now says what it waited for before it gives up, and the new test fails on the old code.

## Notes
- `checks.md` doesn't exist for this change. It is Tier 1, so there are no acceptance checks to read.
- The spec names no end-to-end command beyond the hand gate's wait. I ran the closest path, the hand-gate tests that exercise `_hand_slot()`.
- I didn't run the whole suite. The gate record `build/round-1.gate.md` shows PASS (`./check.sh --round --remote`, Scope: round).

## Evidence
- **Diff:** `scripts/sdlc.py` moves each timeout check below what its branch prints. `MemoryTimeout` now comes after the memory line. `SlotTimeout` comes after the waiting line and the place in line. Each is still before its sleep. This is the order the intent asks for. The limits, refusals and lines are unchanged.
- **Tests on the change:** I ran `pytest tests/test_hand_gate.py -k hand_gate -n 0`, and all 93 passed in 30.7s. That includes the new `test_a_hand_gate_past_its_limit_at_the_first_look_says_what_it_waited_for` and the two tests the intent names (`test_the_hand_gate_takes_a_gates_weight`, `test_a_hand_gate_behind_the_head_waits_on_memory`), with no limit raised.
- **Tests on the old code:** I copied the tree to a scratch directory, restored `scripts/sdlc.py` from the base commit (6165db2b) there, and ran the new test. It failed at the first assertion, `tests/test_hand_gate.py:1530`, in 1.6s. So it fails on the old code every time, not only on a slow machine. I removed the scratch copy afterwards.
