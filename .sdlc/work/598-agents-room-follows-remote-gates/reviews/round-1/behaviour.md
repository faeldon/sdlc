VERDICT: PASS

## Notes
- `## The docs name the wide room` is the one check in `checks.md`. I expect it to exit 0. I ran its pieces as read-only greps, not the block itself.
  - The README, MACHINE.md and REFERENCE.md each contain "wide room".
  - The README has `agents 6 of 6, small commands 9 of 17`.
  - MACHINE.md has `agents <used> of <size>`.
  - REFERENCE.md has `agents <n> of <n>`.
  - The README no longer has "Agents together never hold more than the pool less".
- All seven new tests the spec names (R1–R9) exist and pass.
- The gate record `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, `Scope: round`). I did not rerun the gate or the whole suite.
- I did not run the spec's person-only checks: a real factory run with several reviewers starting together, and a fallback gate. They need live runs.
- `decisions.md` has no entries, so no decision was open.

## Evidence
I ran the named tests on the round's changes with `pytest -k "wide or room or admitted or hand_gate or machine_doc or ticket"` over `tests/test_machine.py`, `tests/test_gate_queue.py`, `tests/test_hand_gate.py` and `tests/test_board.py`. All 176 passed.

For the end-to-end path I ran `sdlc.py status` from the worktree. Its machine line printed:

`■ Machine: 5 of 18 slots in use (agent 5); agents 5 of 6, small commands 5 of 17; slots by measured fit 5, by fixed weight 0 · cpu 0.7× …`

That is the spec's R8 remote-first form: `agents <n> of 6, small commands <n> of 17`. It stays on one line and keeps the existing cause words. The worktree's base branch is remote-first, so the wide-room form is the expected one.
