The build is done and the gate is green: 7330 passed, 69 skipped, ruff clean, and both plugins pass `claude plugin validate --strict`. The work is uncommitted on the change's branch.

**What it does now.** `scripts/factory_records.py` is now `scripts/run_records.py` (a `git mv`; git reads it as an 88% rename). `factory.py` loads it from beside the `sdlc.py` that `sdlc_path()` names, before anything else runs. If that `sdlc` isn't there, every factory command stops: it prints one line, `factory.py can't read a run's records: <why>`, and exits 1. I deleted 214 duplicated definitions from the factory's scripts, and every read of them now goes through `run_records.` or `factory.run_records.`. Nine same-named pairs differ and stay apart, each listed in `KEPT_APART` with how the two differ. No record format and no reader's output changed.

**Slices**
1. **The rename.** The old name is replaced everywhere outside `.sdlc/` history and `tests/fixtures/`.
2. **The loader and its refusal.** `FACTORY_ROOT`, `_plugin()` and `sdlc_path()` moved to the top of `factory.py`, with `_load_run_records()` beside them.
3. **The move.** A script deleted the duplicates and rewrote each read, checking scope so a local variable of the same name was left alone. I then fixed the long lines by hand. Five names whose value was equal but written another way moved too: `BEFORE_BUILD_ANSWERS`, `SEED_ENTRY`, `SEED_OPENED`, `URGENT_AFTER` and `newest_round()`.
4. **Docs and docstrings.** AGENTS.md, `docs/REFERENCE.md`, the factory README, the module docstrings and `tests/round_gate.py`. I searched the docs for each list and count the diff changes: R1's and R7's checks are those searches, cited negated below.

**Tests added, and each shown to fail**
- **R2:** I added `import subprocess` to `run_records.py`; `test_run_records_is_pure_and_loaded_twice` went red on "the module runs no process".
- **R3:** I bound `mod.factory` into the module in `_load_run_records()`; the same test went red on "factory binds ['factory'] into the module".
- **R4:** I removed the refusal's `raise SystemExit(1)`; `test_the_factory_refuses_without_its_own_sdlc` went red on `assert 9 == 1` (a traceback instead of one stderr line). The test is portable.
- **R5:** I put `SEED_OPENED = "opened"` back in `factory.py`; `test_no_record_reader_is_defined_twice` went red naming `('factory.py', 'SEED_OPENED')`.
- **R6:** I changed one read in `landing.py` back to `factory.EJECTIONS`; `test_every_bound_record_name_exists` went red naming it.
- **R1, R7, R9, R10** are `checks.md` checks, each run and passing. **R8** rests on the existing suites, inside the full gate.

Each break was put back with Edit, and the named tests reran green: 2 passed, then 3 passed.

**Test changes beyond the spec**
- The six R7 pin tests are gone.
- My rewrite turned other pins into the module compared with itself. I removed those comparisons in nine test files and kept any behaviour each test also checked.
- Tests parametrized over both copies now run on the module alone (`tests/test_gate_queue.py`, `tests/test_machine.py`).
- `test_landed_tip_is_the_factorys` became the behaviour test `test_landed_tip_reads_a_put_back_tip`.

**Where `plan.md` changed:** it now has a section on where the build went past the plan:
- Where the module had no comment for a moved name, or only a "copy, pinned" line, the factory's comment moved onto it (56 names).
- Nine names that stay in `factory.py` got their own comments back, and the supervisor ledger's section header was restored.
- `BEFORE_BUILD_OPTIONS` is now built from `run_records.BEFORE_BUILD_ANSWERS`, so the two can't drift.
- In `landing.py`'s ledger tick, `factory.run_records` is held in a local, so the expression stays on the one line `tests/test_ship_ledger.py` reads from the source.

**Left in `notes.md`:** some test docstrings still call a moved name "core's copy", and the nine kept pairs are candidates to merge, each its own change.

The spec's `git log --follow` check can only run once the change is committed; it printed nothing today because `HEAD` has no `run_records.py` yet.

- UNTESTABLE: none

No decisions raised.

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 495
$ uv run --group dev pytest -q -n 1 tests/test_modules.py -k "loaded_twice or refuses_without"
$ uv run --group dev pytest -q -n 1 tests/test_modules.py -k "defined_twice or bound_record_name or loaded_twice"
$ ! git grep -n factory_records -- scripts plugins tests ':!tests/fixtures' docs AGENTS.md README.md
$ ! git grep -n -E "test_every_shared_name_is_the_factorys|test_the_park_records_names_stay_pinned|test_the_hold_records_names_stay_pinned|test_the_stall_records_names_stay_pinned|test_the_machine_records_names_stay_pinned|test_the_ready_wait_records_names_stay_pinned" -- tests
$ grep -q sdlc_path scripts/run_records.py && grep -q run_records plugins/factory/scripts/factory.py && ! git grep -n -E "run_records[^\n]*(keeps a copy|keeps copies|copies)" -- plugins/factory/scripts
$ grep -l "run_records.py" AGENTS.md docs/REFERENCE.md plugins/factory/README.md
$ grep -c sdlc_path AGENTS.md
$ uv run --quiet --script plugins/factory/scripts/factory.py config
$ git diff -M HEAD --name-status -- scripts/factory_records.py scripts/run_records.py
```
