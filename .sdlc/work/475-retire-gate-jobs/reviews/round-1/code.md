VERDICT: PASS

Each of R1–R7 has code, and each has a test that would fail without it, or a `checks.md` check. I ran no tests. I read the diff against the spec and the round-1 gate record, which is PASS (`./check.sh --round`, exit 0).

## Notes
- Correctness: R1 and R2 are in the diff. `_machine()` calls `machine_of(slots)`, and `_machine_at()` fixes `gate_jobs` at 1. The two copies agree, and `test_the_hand_gate_reads_the_machine_as_the_factory_does` pins that. `factory_records.py` is untouched, as the design chose.
- R3: `_removed_warnings()` is called for the base file before the early return for a checkout with no file. The checkout half runs only when the base branch has no match, so there is one warning and not two. `unknown key` skips the removed keys. `key_line()` stays. The tests for R3 are in `tests/test_machine.py`.
- R4: `FACTORY_KEYS` is unchanged apart from its comment. `test_factory_keys_match_the_factorys` is rewritten against `REMOVED_KEYS`.
- R5: the shim block is gone from `.sdlc/deprecations.toml`. I grepped `scripts/` and `plugins/factory/scripts/`. The only `gate_jobs` hits outside `factory.py` are the pure slot functions' parameter and `machine["gate_jobs"]` indexing, which the `checks.md` check explicitly allows.
- R6: I ran the checker's own greps for `gate_jobs.*(deprecated|still read|still bounds)`, `divided by .gate_jobs`, `first .gate_jobs. slots`, `default .gate_jobs` and a `gate_jobs =` sample line over `AGENTS.md`, `docs/REFERENCE.md`, `plugins/factory/MACHINE.md` and `plugins/factory/README.md`. They found nothing. I did not run the `checks.md` sections themselves, as the review rules forbid it.
- R7: `parking.drop_gate_park()` removes a gate's park or an unreadable record and leaves an agent's park alone. `_gate_step()` now calls it, and `test_a_gate_that_isnt_busy_leaves_an_agent_park` covers it.
- Done well: the slot code and its pinned copies stay out of bug 2026-12-19-31's way, and the warning text names the file, the line as written and the replacement key.
- Tests and commands run: none. I read the diff, the spec and the gate record, and ran greps.
