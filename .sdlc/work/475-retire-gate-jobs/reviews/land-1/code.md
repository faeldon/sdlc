VERDICT: PASS

I found no Critical or Required findings. This is a read-only review of the whole landing diff. I ran no tests, and I did not read a landing gate record. `build/land-1.gate.md` isn't in the change folder, and the round-1 gate record is in the diff but I didn't open it.

## Notes
- **R1/R2:** `factory._machine()` and `sdlc._machine_at()` no longer read `gate_jobs`. Both give `gate_jobs: 1` and a weight from `step_weight("gate", slots, 1)`. The two copies stay in step, and the rewritten `test_hand_gate.py` and `test_machine.py` tests cover this.
- **R3:** `_removed_warnings()` gives one warning per removed key. It warns about the base branch's file first, and only reads this checkout's file when the base doesn't set the key. So "both" gives one warning, not two. The `unknown key` filter skips `REMOVED_KEYS`, so no second warning appears.
- **R4:** `FACTORY_KEYS` is untouched, and the reverse pin against `REMOVED_KEYS` is rewritten.
- **R5:** a grep of `scripts/` and `plugins/factory/scripts/` finds no leftover `_gate_jobs`, `DEPRECATED_KEYS`, `GATE_JOBS_DEFAULT` or `get("gate_jobs"`. The `deprecations.toml` entry is gone.
- **R7:** `parking.drop_gate_park()` keeps a `PARKED: agent` record byte for byte. It still removes a gate's park and a record that won't read. `test_a_gate_that_isnt_busy_leaves_an_agent_park` covers both cases.
- **Landing conflict:** the one conflict, in `plugins/factory/README.md`, was resolved prose-only. It keeps 475's wording and 479's added sentence about checks inside an agent's session, and it has no leftover `gate_jobs` live-read text.
- **Done well:** the removed-key table is a single source for the warning, the unknown-key filter and the drift pin. `gate_turns()` keeps its `gate_jobs` parameter, so pure tests and the older-version slot-file naming still work. The comments explain why.
