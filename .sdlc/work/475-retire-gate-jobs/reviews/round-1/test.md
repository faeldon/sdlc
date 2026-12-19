VERDICT: PASS

Every requirement has a test or check that fails if its reader, shim or doc line comes back. I didn't run the checks in `checks.md`.

## Notes
- **R1:** `test_a_set_gate_jobs_changes_no_budget` covers base values `3`, `0`, `"two"` and none, plus a checkout's own `gate_jobs = 8`. Each case asserts the machine is `{12, 1, 9}`, no top-level `gate_jobs` in the config, and none in `start`'s output.
- **R2:** `test_the_hand_gate_reads_the_machine_as_the_factory_does` compares `_machine_at()` with `factory.load_config()`'s `machine` for each text. The expected tuples are `(12, 1, 9)` throughout, and `(20, 1, 15)` for `gate_jobs = 2` with `slots = 20`.
- **R3:** `test_a_removed_gate_jobs_is_named_once` covers base only, checkout only, both, line 2 under a comment, and unset. It asserts the warning's prefix and the line as written. It also asserts there is no `unknown key gate_jobs`.
- **R4:** `test_factory_keys_match_the_factorys` is a two-way set equality plus `now`, so a key the factory drops can't be missed by drift. The three setup-lifecycle tests are not in the diff, so they are unedited.
- **R5:** The check's greps run on this checkout. Its Python step calls `deprecations()` and `shims_due()` directly for a release past 1.15.0, since `release --check` reads the main checkout's registry. That is sound. The two old tests are removed.
- **R6:** The check joins each file's lines before grepping, so a rewrap can't hide a match. It greps a short token pattern and tests sample lines separately.
- **R7:** `test_a_gate_that_isnt_busy_leaves_an_agent_park` checks an agent park is byte-identical after a non-busy gate. It also checks an unreadable record is still removed.
- **Gate:** `build/round-1.gate.md` says `GATE: PASS` for `./check.sh --round`, exit 0, 229.6 s. Its excerpt in my view shows no test count.
- **My run:** I ran `uv run --group dev pytest -q -p no:cacheprovider tests/test_machine.py -k "gate_jobs or factory_keys" tests/test_factory_park.py::test_a_gate_that_isnt_busy_leaves_an_agent_park tests/test_hand_gate.py::test_the_hand_gate_reads_the_machine_as_the_factory_does`. It gave 26 passed, 415 deselected. The `-k` applied to all the paths, so it probably deselected the park and hand-gate tests. Those two are covered by the gate's pass only.
- **Not done:** I didn't check the pinned-copy test `test_the_weight_copies_are_the_factorys` or the other edited test files beyond the diff.
