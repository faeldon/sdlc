VERDICT: PASS

I found no Critical or Required findings. The change delivers each point of the intent's Outcome, with tests that would fail without it. I read the diff and the gate record (`build/round-1.gate.md`: PASS, `Scope: round`) and ran nothing myself.

## Notes
- **Correctness:**
  - `check.sh` runs `pytest --static` after ruff and the format check, and before the remote helper and the suite. `--rest` and `--failed` with named ids still exit before it.
  - Under `--remote`, a red static step exits 75 with the "couldn't run" line and names the right local gate. That is the intent's recommended answer to its open question, so no `Remote:` record is written for a run that never started.
  - `test_check_remote_hands_a_red_static_step_back` covers the round, full and failed forms. The step-order tests in `tests/test_round_gate.py` (`STEPS` and the red-step cases) cover the step's position and its stop-on-red.
  - `tests/test_static_gate.py` covers exactly-the-set collection, the 5 s budget, refusal beside `--round`/`--rest`/`--failed`, and the fixture and missing-id guards.
  - D1 (exit 75 with the remote's wording) and D2 (leave the shard test out of the set) are builder defaults that match the intent's recommendations. I raise nothing against them.
- **Contract:** `[commands]` keys are unchanged, and exit 75 keeps its meaning. `AGENTS.md` and `CONTRIBUTING.md` were updated, though the docs reviewer judges whether they are accurate.
- **Done well:** `pytest_ignore_collect` skips test files outside the set under `--static`, which cuts the step from about 4.5 s to about 2.5 s. The conftest refusals are usage errors, so a renamed or fixture-taking test in the set fails loudly.
- NIT: tests/test_static_gate.py:41: `test_the_set_passes_within_its_budget` asserts a wall-clock time (under 5 s) against a roughly 1.5 s run. It could flake on a loaded machine, and the factory runs several builds at once. A looser bound, or a time taken from the in-process run, would be steadier. {robustness S low}
- NIT: tests/test_static_gate.py: nothing proves `conftest.py` calls `_keep_static`'s fixture refusal. The builder's report says so, and only `offenders()` itself is tested. {tests S low}
- Tests run: none. The gate record is the evidence I used.
