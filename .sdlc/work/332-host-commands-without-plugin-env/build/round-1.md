Round 1 is built and left uncommitted. Host commands and agent sessions no longer get the plugin's own virtual environment: its `VIRTUAL_ENV` and its `PATH` entries are left out, so a bare `python` is the person's again. The new and touched tests pass (571), and so do lint and format.

My one full-suite run failed a single test, `test_nothing_in_the_repo_is_forbidden`: my new test paths looked like home folders (`/home/u`, `C:\Users\u`). I renamed them and that test and its file pass now, but I didn't rerun the whole suite. The gate's run is the one to read.

There is one gap from the intent, which the spec already accepts. `uv` overwrites a `VIRTUAL_ENV` the person set before the plugin's first line runs, so that value can't be given back. Their venv's folder on `PATH` is kept.

**Slices**
1. **`host_env()` in `scripts/sdlc.py`** (R1, R2): it compares whole paths, matches Windows paths in any case or slash direction, and finds `Path`/`PATH` however it is cased. It sits beside `python_found()`, which finds the line for the gate record.
2. **Core host commands** (R4, R5): all 11 call sites in `scripts/` now pass `env=host_env()`. That covers the lookup command, `accept`'s checks, the hand gate (with `SDLC_CPUS` over it), the cases' `scope` and `run`, `after_bump`, `prepare`, `release.publish`, retro's evidence, close's cleanup and `archive.command`. The script's two re-runs of itself, `_run_own()` and `_handoff()`, build their environment from it too.
3. **Factory** (R3, R6, R7): `factory.py` keeps pinned copies of `host_env()` and `python_found()`, and `trackers/command.py` one of `host_env()`. `child_env()` and `_sdlc()` now start from `host_env()`.
4. **`Python:` line** (R9): both `factory.py gate` and `sdlc.py gate` add it after `Exit:`. It goes through the same path placeholders as the rest of the record, and the two records still match line for line.
5. **Docs** (R10): a new section in `docs/REFERENCE.md`, *The environment a host's command gets*, sits before *The machine's share*. `plugins/factory/README.md` and `AGENTS.md` now name `host_env()`.

**Tests added, each seen failing first**
- **`tests/test_windows.py`** (`portable`): five `test_host_env_*` tests cover R1 and R2, and `test_the_copies_of_host_env_are_sdlc_s` covers R3.
- **`tests/test_modules.py::test_every_core_host_command_gets_host_env`** (R4, R5): an AST check that also fails if it finds fewer call sites than it expects. `test_the_docs_point_to_the_parking_module` now requires `host_env()` (R10).
- **`tests/test_autopilot.py`**: `test_child_env_leaves_out_the_plugins_environment` (R6) and `test_sdlc_runs_without_the_factorys_environment` in pinned and unpinned forms (R7).
- **`tests/test_hand_gate.py`**: `test_the_record_names_the_python_the_check_finds` and `test_a_path_with_no_python_says_so` (R9).
- **`tests/test_adoption.py::test_a_host_command_finds_the_persons_python`** (R8): `accept` runs under `uv run --script` with a fake `python` first on `PATH`. To see it fail, I made `host_env()` return a plain copy for one run, then restored it. The plugin's `python` answered (exit 0, no marker) and the test failed.

**Changes to plan.md**
- The test names now match the ones built.
- R2's Windows paths are `D:\Cache\uv\...`, not `C:\Users\u\...`, which `tests/test_nothing_local.py` refuses as a home-folder path.

Nothing was left in `notes.md`, and I raised no decisions.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_windows.py tests/test_modules.py tests/test_autopilot.py tests/test_hand_gate.py tests/test_nothing_local.py tests/test_adoption.py::test_a_host_command_finds_the_persons_python
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
