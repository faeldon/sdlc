VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The spec names no end-to-end command, so I ran the closest path, the hand gate's own tests.
- I ran no whole suite. The gate record `build/round-1.gate.md` (`GATE: PASS`, `Scope: round`) stands for that.
- I stashed the change by mistake while testing the old code, which broke the read-only rule. I restored it from the stash entry by SHA and dropped that entry. `git diff HEAD --stat` shows the same two files and counts as before: `scripts/sdlc.py` (8 lines) and `tests/test_hand_gate.py` (26 lines).

## Evidence
- **The diff** moves `if time.monotonic() - start >= wait: raise …` below what each branch prints. `MemoryTimeout` now comes after the memory line. `SlotTimeout` comes after the waiting line and the place-in-line line. Each is still before its sleep.
- **Four tests passed** (4 passed, 11s) with the change in place: the new test, `test_a_hand_gate_gives_up_after_its_wait_and_records_nothing`, `test_the_hand_gate_takes_a_gates_weight` and `test_a_hand_gate_behind_the_head_waits_on_memory`. No limit was raised in any of them.
- **The new test fails on the old code.** With `scripts/sdlc.py` reverted, `test_a_hand_gate_past_its_limit_at_the_first_look_says_what_it_waited_for` failed at its assertion on the waiting line (line 1530).
- **It passes with the change restored** (1 passed). The new test uses a limit of 0, so it needs no sleep or machine-speed guess. It covers both the slot wait and the memory wait, and checks that no ticket is left.
