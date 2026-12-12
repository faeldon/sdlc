I've built the change, uncommitted, and every test in `test_train.py` and `test_land.py` passes. Outside the boundary set, both files pass in-process: 446 tests, run as two foreground commands (189 in `test_land.py` in 1m12s, 257 in `test_train.py` in 3m05s, 4 workers each).

My last full-gate run didn't finish: it was stopped at its background time limit after waiting about 9½ minutes for a gate slot, so I can't cite it. The full run before it failed one test only (`test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses`): two new tests took fixtures they didn't use. I fixed that and reran the test by name; it passes. The script's own gate is still to run on this build.

I didn't measure whether the change meets the timing targets, and they may not be met. The machine's load average was 29–69 the whole time, so my timings are rough. Profiled alone, `test_a_green_train_of_three_gates_once` took 9.5–12s against the intent's 11.4s. About 10s of that is roughly 1,150 `git` calls. The spec forbids script changes (R10), so this change can't reduce them. The "at most half" target is your measurement under Verification, and it may need fewer git calls in the factory's scripts.

**Slices built** (`plan.md` written first; it lists the files, the work order and the tests for each requirement):
1. **`sdlc.py` calls in-process.** New `tests/in_process.py`. The stand-in for `factory._sdlc` runs the loaded `sdlc` module's `main()` with the same argv, working directory and environment the real call gives its child. It refuses to run any other copy of `sdlc.py`. One shared context manager empties the module caches, refuses under a held `_main_lock()`, and puts all process state back even when the call raises (R1, R2, R4, R5).
2. **Loop steps in-process.** Stand-ins for `landing._run_one` and `_run_group` run `factory.main()` under `landing._run_env(main)` and return the loop's own shapes. A step is refused while the factory's git memo is open (R3, R4, R5).
3. **Guard and `git_calls()`.** A `subprocess.Popen` subclass fails any test that starts `sdlc.py`, `factory.py` or `uv … --script`; git, host checks and the stand-in `claude` still start. `git_calls()` now skips git calls made inside an in-process call (R7, R8).
4. **Switched on.** Both files have an autouse fixture that turns the mode on unless a test is marked `real_processes`. The marker is registered in `pyproject.toml` and carried by the 11 tests in `REAL_PROCESS_TESTS`. `test_train_run_records_each_step` now also asserts that no agent inherited either loop marker (R6, R9).
5. **Docs.** `docs/CONTRIBUTING.md` (*The gate*) describes the mode and the marker, and the `train_driver.py` docstring is updated (R12).

**Tests added** (in `test_land.py`): one for the parity of the two `_sdlc` calls (in the boundary set), plus env, own-version, held-lock, module-cache, step-shape, step-state, guard (`portable`), `git_calls` and boundary-set tests. Only R8's test was seen red before its fix: it recorded 5 git calls from an in-process `config`. I wrote the helper before the other tests, so I never saw them fail. No tests were deleted, and no scripts changed (R10, R11 hold).

**Runs:**
- The new tests by name: 11 passed.
- The boundary set: 10 passed, 1 skipped (the Windows-only kill test).
- `test_land.py` outside the boundary set: 189 passed.
- `test_train.py` outside the boundary set: 257 passed.
- The fixture-use shape test: passed. `ruff check` and `ruff format --check` are clean.

**Where the build departs from the spec** (recorded in `plan.md` under *Departures*):
- R5's refusal on an open git memo applies only to loop steps. `cmd_land()` calls `_sdlc` inside its own memo, so applying it to `_sdlc` would refuse every landing.
- R5's exemption list also names the per-module bindings and `RETIRED_KEYS`, which the code scan finds.

**`notes.md`:** one unticked item about the remaining git-call cost.

- DECISION: [default] Refuse an in-process call on an open `factory._GIT_MEMO` only for loop steps, not for `_sdlc`? Going ahead with steps only unless told otherwise.
  - OPTION: steps only — landings work; the `_sdlc` stand-in empties the memo as the real one does, and a `sdlc.py` child never shares the factory's memo anyway
  - OPTION: both, as R5 reads — every `land` step is refused, since `cmd_land()` calls `_sdlc` inside its own memo
  - WHY: the memo is the factory's, and only a `factory.py` step run in-process could share it
- DECISION: [default] Exempt from R5's cache list, each with a reason, the bindings in every bound module (`factory`, `sdlc`) and `RETIRED_KEYS`? Going ahead with that unless told otherwise.
  - OPTION: exempt them — the scan finds them; each is a binding or a constant no code writes
  - OPTION: only the spec's six names — the code-scan test fails on names that aren't caches
  - WHY: the spec's list named two bindings as examples; the scan finds eight more and one constant

- UNTESTABLE: none
- PERSON: run the Verification's two timing measurements, on the base branch and then this branch, on an unloaded machine — the maintainer

## Evidence

$ uv run --group dev pytest -q tests/test_land.py -k "in_process or held_lock or module_cache or script_process or git_calls_leaves or boundary_set or pinned_sdlc"
$ uv run --group dev pytest -q tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
$ uv run --group dev pytest -q -m real_processes tests/test_train.py tests/test_land.py
$ uv run --group dev pytest -q -n 4 tests/test_land.py -m "not real_processes"
$ uv run --group dev pytest -q -n 4 tests/test_train.py -m "not real_processes"
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ test -z "$(git diff --name-only main -- scripts plugins tests/test_adoption.py tests/uv_run.py)"
$ for f in tests/test_train.py tests/test_land.py; do test -z "$(comm -23 <(git show main:$f | grep -o '^def test_[a-z0-9_]*' | sort) <(grep -o '^def test_[a-z0-9_]*' $f | sort))" || exit 1; done
$ grep -n real_processes docs/CONTRIBUTING.md pyproject.toml tests/in_process.py && ! grep -n "can't reach the agents" tests/train_driver.py
