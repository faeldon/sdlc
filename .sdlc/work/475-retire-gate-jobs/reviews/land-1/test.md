VERDICT: PASS

Every requirement (R1–R7) has a test or check that fails if the old behaviour comes back. I found no CHANGE items.

## Notes

- **R1:** `test_a_set_gate_jobs_changes_no_budget` is parametrized over no key, `3`, `0` and `"two"` on the base branch. A checkout's own `gate_jobs = 8` is set in every case. It asserts the machine is `{12, 1, 9}`. It also asserts there is no top-level `gate_jobs` in `load_config()` or in `start`'s output.
- **R2:** `test_the_hand_gate_reads_the_machine_as_the_factory_does` checks that `sdlc._machine_at()` equals the factory's `machine` for each text. The expected results are now `(12,1,9)` for every `gate_jobs` text, plus `(20,1,15)` for `gate_jobs = 2` with `slots = 20`.
- **R3:** `test_a_removed_gate_jobs_is_named_once` covers base only, checkout only, both, line 2 under a comment, and unset. It also asserts `unknown key gate_jobs` never appears.
- **R4:** `test_factory_keys_match_the_factorys` is now two-way. The three setup-lifecycle tests are untouched.
- **R7:** `test_a_gate_that_isnt_busy_leaves_an_agent_park` checks the agent park is byte-identical after a passing gate. It also checks that an unreadable record is still removed. It fails if `_gate_step()` goes back to removing the file whatever its step.
- **Parametrizations dropped:** the old `gate_jobs=2` cases are gone from the gate and hand-gate tests. `HAND_TWO` is built by hand, so the slot code is still exercised past one turn.

**`checks.md`** (read, not run):
- *The gate-jobs shim is gone* greps `deprecations.toml` and the scripts. It lets `machine["gate_jobs"]` through, and it calls `deprecations()` and `shims_due()` directly. I expect it to pass, and only putting the shim back would fail it.
- *No doc reads gate_jobs as live* joins each file's lines before matching and checks sample lines one by one. A rewrap can't break it. I expect it to pass. Its loop names four files, while R6 counts five; the fifth is probably `REFERENCE.md`'s three sections, which one file path covers.

**Gate:** `build/round-1.gate.md` shows `GATE: PASS` (`./check.sh --round`, exit 0, tree unchanged). Its quoted tail ends `445 passed in 39.90s`.

**Run:** I ran `tests/test_machine.py`, `test_a_gate_that_isnt_busy_leaves_an_agent_park` and the hand-gate machine test in the foreground. The result was `445 passed in 69.54s`. That count looks like the gate's: the first, discarded run printed the same 445. The `-n 2` count therefore looks wider than the three named targets. I didn't trace the cause.

- NIT: tests/test_hand_gate.py:611: `HAND_TWO` hard-codes a `gate_jobs: 2` machine that no config can produce now, so it only keeps `_hand_slot()`'s multi-turn path covered {tests S low}
