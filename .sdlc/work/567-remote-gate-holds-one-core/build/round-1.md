All 16 requirements are built, and the five commands the script refused have now passed run unpiped. The full gate (`factory.py check 567`) passed earlier: 9660 passed, 89 skipped, with lint, the format check and both plugin validates clean. Nothing is committed, and `HEAD` is still `c87d4217`.

## Slices

1. **The key (R1).** `[commands] round_remote` is in `CONFIG_KEYS`, null by default. The build skill's `gate` bullet now names `commands.round_remote`, which is the reader `test_every_key_has_a_reader` needs. I reworded that bullet so the skill stays within its byte budget. I reran `sdlc.py record`, and `drift` reports nothing.
2. **The remote attempt (R2, R3, R9, R10).**
   - `_gate_step()`'s held run is now `_held_run()`: one `machine_slots()` block around one run, with the tree hashed right before and after that run.
   - Where the scope is `round` and the base branch names `round_remote`, the remote runs first as an agent step (`step: remote-gate`, an agent's share). Any exit but 75 decides the attempt.
   - `REMOTE_FALLBACK_EXIT = 75` is a constant, not a key.
   - Every other gate makes the same one call it made before.
3. **The fallback (R4–R8).** When the remote exits 75 and left the tree unchanged, `round_check` runs in a second `_held_run()` as an ordinary gate, on a gate's share. The two runs make one attempt:
   - `Command:` and `Exit:` are the deciding run's.
   - `Seconds:` and `Waited:` add the two runs.
   - The tail holds both outputs, and the JSON `why` says the remote couldn't run, so `round_check` ran here.
   - Busy is read only from the deciding run, so the remote's 75 never parks.
   - A slot wait that runs out parks through the existing busy path.
4. **Reuse at landing (R11).** `train.reusable_gate()` accepts a `Scope: round` pass whose command is the base branch's `round_check` or its `round_remote`.
5. **`check.sh` and the helper (R12–R14).**
   - On the helper's 75, `check.sh` now exits 75 and runs nothing else.
   - When the remote can't run, the helper's message now names `./check.sh --round` as the gate to run here.
   - `Gate.env` sets `GH_HOST=github.com`, and the three `gh api` calls end with `--hostname github.com`.
6. **Config and docs (R15, R16).**
   - `.sdlc/config.toml` now sets `round_check = "./check.sh --round"` and `round_remote = "./check.sh --round --remote"`.
   - The four docs the spec names are updated, plus a few nearby lines that restated the same facts.
   - `checks.md` holds both checks. `sdlc.py accept 567` passes them and leaves the tree unchanged.

## Each requirement's broken run

- **R1:** with the key absent, `test_round_remote_is_a_commands_key` failed on its `CONFIG_KEYS` assertion.
- **R2:** with the remote held as kind and step `gate`, `test_a_remote_round_gate_holds_one_agent_slot` failed on the holds. Given the gate's share, it failed on `'12' == '3'`.
- **R3:** with the fallback guard replaced by `if True`, `test_a_remote_round_gate_decides_on_its_own_exit` [0, 1, 3] failed: the `round_check` marker was present and the verdicts were wrong.
- **R4:** with the fallback given the agent's share, `test_a_remote_fallback_runs_the_round_check_on_a_gates_share` failed with "a gate's share, never an agent's".
- **R5:** with `Seconds:` and `Waited:` summed over the last run only, `test_a_remote_fallback_is_one_attempt` failed on the totals.
- **R6:** with busy read from the remote's run, `test_a_remote_75_falls_back_even_where_75_is_busy` failed: BUSY where PASS was expected.
- **R7:** with the tree guard dropped, `test_a_remote_round_gate_that_edits_the_tree_fails` failed, while R3's tests still passed.
- **R8:** with the fallback's `SlotWaitExpired` swallowed, `test_a_remote_fallback_that_waits_past_the_slot_wait_parks` failed: it recorded a FAIL instead of parking.
- **R9:** with the remote recorded as step `gate`, `test_a_remote_round_gate_never_teaches_the_gate_history` failed on `['gate'] != ['remote-gate']`.
- **R10:** with the `scope == "round"` guard dropped, both cases of `test_round_remote_never_runs_outside_a_round_check` failed on the remote's marker.
- **R11:** with the reuse rule back to `round_check` alone, `test_a_remote_round_pass_is_reusable` failed on `None == rest`.
- **R12:** with `75) ;;` put back in `check.sh`, `test_check_remote_hands_75_back` failed on `0 == 75`. The old couldn't-run wording failed the new assertion in `test_no_mirror_falls_back_before_anything_runs`.
- **R13:** with `BUDGET = 26 * 60`, `test_the_budget_fits_the_gate_timeout` failed on `1560 + 300 <= 1800`.
- **R14:** without `--hostname`, `test_every_gh_call_names_github_com` failed on the api calls. Without `GH_HOST`, it failed on `{'ghe.example.invalid'}`.
- **R15, R16:** proved by `checks.md`, so no broken run was needed.

I undid every break with Edit, then reran its test, and each was green.

## Named runs

- The key test and the key-reader test: 2 passed.
- All of `test_factory_gate.py` and `test_factory_park.py`, including the existing round-gate tests unedited: 181 passed.
- The R11 test with the existing reuse tests in `test_train.py`: 13 passed.
- `test_remote_gate.py` and `test_round_gate.py`: 89 passed.
- The skill-budget test and the key-reader test: 2 passed.

## Changes from the plan and existing tests

- `test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed` pinned every argument after the privacy call's path. It now pins only the `--jq .private` pair, because R14 adds `--hostname github.com` after it.
- `test_check_remote_hands_75_back` replaces the two old fallback tests in `test_round_gate.py`, as the spec says.
- `plan.md` now lists the extra doc places this touched: the two reuse sentences, the machine-use rows' step names, retro's `round_check` figure and how the docs describe `gate_fail`.

Nothing is left in `notes.md`.

- FINDING: Until this change lands, its own round gates will fail outright if the mirror can't run. They read the base branch's config, which still says `round_check = "./check.sh --round --remote"` and has no `round_remote`, but they run this worktree's `check.sh`, which now hands 75 back. So a mirror that can't run records a red attempt with `Exit: 75` instead of falling back. A red gate showing exit 75 on this change means the mirror couldn't run, not that the code is wrong.
- PERSON: With `gate.mirror` set, start a factory round. While its gate waits on the mirror, `sdlc.py status` or the board should show that change holding one agent slot, and a second change's gate should start beside it without `waiting for cores`. The maintainer runs this.
- PERSON: With `gate.mirror` unset, then set again afterwards, a round gate's record should show the helper's couldn't-run line followed by the local `--round` run's output, with `Command: ./check.sh --round`. While it runs, the board's band should show a gate's share. The maintainer runs this.

## Evidence

```
$ uv run --quiet --group dev pytest -q -p no:randomly tests/test_config_resolution.py::test_round_remote_is_a_commands_key "tests/test_surface.py::test_every_key_has_a_reader"
$ uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_factory_gate.py tests/test_factory_park.py
$ uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train.py -k "remote_round_pass or reusable_gate or round_scope"
$ uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_remote_gate.py tests/test_round_gate.py
$ uv run --quiet --group dev pytest -q -p no:randomly tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets tests/test_surface.py::test_every_key_has_a_reader
$ uv run --quiet --script scripts/sdlc.py accept 567 > /dev/null
$ uv run --quiet --group dev ruff check .
$ uv run --quiet --group dev ruff format --check .
$ git grep -c "round_remote" -- docs/REFERENCE.md plugins/factory/README.md docs/CONTRIBUTING.md .sdlc/SDLC.md .sdlc/config.toml plugins/factory/skills/build/SKILL.md
$ ! git grep -n "runs here instead" -- tests/remote_gate.py check.sh docs README.md plugins/factory/README.md .sdlc
```
