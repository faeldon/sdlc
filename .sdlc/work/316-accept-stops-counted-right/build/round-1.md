Both fixes are built and their tests pass. Nothing is committed; it's all left for the landing.

**1. Only a person's `accept` counts as a stop.** The intent missed one source: autopilot also runs `accept` itself before its train (`autopilot.land_batch()`), and that stops nobody either. So the record now marks both kinds of run nobody asked for:
- `factory.py`: `cmd_accept()` writes `By: train` on an attempt the train loop runs and `By: autopilot` on one autopilot runs. It tells them apart by each loop's environment marker, using a new `_accept_by()`. A person's run, at the landing's Step 3 or after a train stops for `accept`, has no marker and writes no `By:` line, as before.
- `scripts/factory_records.py`: has copies of `TRAIN_BY` and `AUTOPILOT_BY`, and `landing_accepts()` now counts only attempts with none of the three `By:` lines (`precheck`, train, autopilot).
- `tests/test_modules.py` ties the two new names to `factory.py`'s values, as `PRECHECK_BY` already is.
- `docs/REFERENCE.md` now says which attempts `accept_stops` counts.

The open question is answered: the record didn't say who ran an attempt, so the code that writes it now adds the line, as the constraint asks.

**2. A person's rerun after a refused commit asks for `accept` first.** `_land_readiness()` now asks for `accept` on a change that was shipped but whose commit was refused, as it does at `stage: test`. `cmd_land()`'s rerun path refuses with the same words before it writes anything. Those words are now one constant, `ACCEPT_FIRST`, so the two places can't drift. The skills'-cases and impact checks still apply only at `stage: test`; the first run did them before ship stamped the change.

**Tests added** (`tests/test_land.py`):
- `test_a_persons_rerun_after_a_refused_commit_asks_for_accept`: the commit is refused, `checks.md` is edited, and the person's rerun is refused naming `factory.py accept 001`, with nothing committed. After `accept` passes, the rerun makes one commit. It failed before the fix, because `before` came back as `[]` instead of `["accept"]`.
- `test_only_a_persons_accept_is_a_stop`: one record holds a `precheck` attempt, a train attempt, an autopilot attempt and a person's. Each loop attempt carries its own `By:` line, and the count is 1. It failed before the fix, on the missing `TRAIN_BY`.

**Test runs:**
- The two new tests, the existing `precheck` stop test and the two module tests tying names to `factory.py`: 6 passed (the `precheck` test runs twice, once for a check that runs and once for one that's held).
- `test_land.py`, `test_train.py`, `test_autopilot.py`, `test_modules.py` and `test_retro.py`: 943 passed, 1 skipped. That run was before the lint fixes; `test_land.py` and `test_modules.py` were rerun after them: 295 passed.
- `ruff check` and `ruff format --check` on the changed files are clean.

**This round's evidence fix:** both commands the script rejected are now run again on their own, unpiped.
- The named-test run had been piped through `tail`. Its rerun also includes the new rerun test, so it is cited as it now ran.
- The cited lint command's first run failed on one long line and three nested `if`s in `_land_readiness()`. After fixing them, its passing run was joined to the editing script, so it didn't count; it has now run on its own and passes.

**`plan.md`:** written before the code, and the build follows it with no departures. Nothing was added to `notes.md`, and there is no `checks.md`: every outcome is covered by a test in the suite.

## Evidence

$ uv run --group dev pytest -q tests/test_land.py::test_only_a_persons_accept_is_a_stop tests/test_land.py::test_a_persons_rerun_after_a_refused_commit_asks_for_accept tests/test_land.py::test_a_precheck_attempt_is_no_accept_stop tests/test_modules.py::test_the_ready_wait_records_names_stay_pinned tests/test_modules.py::test_every_shared_name_is_the_factorys
$ uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_modules.py tests/test_retro.py
$ uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_modules.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py scripts/factory_records.py tests/test_land.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py scripts/factory_records.py tests/test_land.py tests/test_modules.py

The gate's one failure is fixed; the build is otherwise as round 1 left it.

**Gate fix:** the gate failed on `tests/test_registry.py::test_each_command_sits_beside_its_handler[factory]`. That test requires a command's adapter (`cli_accept`) to be the next function after its handler (`cmd_accept`), and my new helper `_accept_by()` sat between them. I moved `_accept_by()` above `cmd_accept()`, with no other edit. The registry tests and `test_only_a_persons_accept_is_a_stop` now pass (18 passed), and lint and format are clean on `factory.py`.

**The change, unchanged from round 1:**
- **Only a person's `accept` counts as a stop.** `cmd_accept()` writes `By: train` on an attempt the train loop runs and `By: autopilot` on one autopilot runs; a person's run writes no `By:` line. `landing_accepts()` in `scripts/factory_records.py` counts only attempts with none of the three `By:` lines (`precheck`, train, autopilot). The two new names are tied to `factory.py`'s values in `tests/test_modules.py`, and `docs/REFERENCE.md` says which attempts count. Autopilot's own `accept` runs weren't in the intent, but they stop nobody either, so they are marked too.
- **A person's rerun after a refused commit asks for `accept` first.** `_land_readiness()` and `cmd_land()`'s rerun path ask for `accept` on a shipped change whose commit was refused, as at `stage: test`. The refusal wording is one constant, `ACCEPT_FIRST`.
- **Tests:** `test_a_persons_rerun_after_a_refused_commit_asks_for_accept` and `test_only_a_persons_accept_is_a_stop` in `tests/test_land.py`. Each failed before its fix: the first because `before` came back `[]` instead of `["accept"]`, the second on the missing `TRAIN_BY`.

`plan.md` is unchanged, since the move doesn't change it, and nothing is in `notes.md`.

## Evidence

$ uv run --group dev pytest -q tests/test_registry.py tests/test_land.py::test_only_a_persons_accept_is_a_stop
$ uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py
