VERDICT: CHANGES

- CHANGE: tests/test_train.py: R6 has no test for this file's `_in_process` fixture. If it were deleted or its condition inverted, every test would still pass as child processes, as they did before the change, and the speed-up would be lost without any failure. `test_the_boundary_set_is_named` only compares markers, and the R7 and R8 tests in `test_land.py` only exercise that file's fixture. Add an unmarked test in `test_train.py` asserting that a script process is refused (`InProcessRefused`), or that `factory._sdlc` and `factory.landing._run_one` and `_run_group` are the stand-ins.
- CHANGE: tests/test_land.py: `test_an_in_process_step_answers_in_the_loops_shapes` and the marker test don't pin what R3 says a step gets and returns. `_run_one`'s third value is only checked with `isinstance(said, str)`, so returning `out` alone or `err` alone passes. Every step there runs with `cwd == main == root`, so a stand-in that used `main` in place of the member's `cwd` passes both tests. `sys.argv`, the empty stdin and the full `os.environ` are never asserted. Stub `factory.main` to record `sys.argv`, `os.getcwd()`, `dict(os.environ)` and `sys.stdin.read()`. Call it with a `cwd` other than `main`, including two group members with different ones, and assert `argv == [str(factory.FACTORY_SCRIPT), *argv]` and the env equals `landing._run_env(main)` without the markers `take_markers()` removes, if the stub calls it. Also assert that `said` is stderr when there is some and stdout when there is none.
- CHANGE: .sdlc/work/349-train-tests-in-process/checks.md: R12 has no test or check that would fail without it, and there is no `checks.md`. Add a section that greps `real_processes` in `docs/CONTRIBUTING.md`, `pyproject.toml` and `tests/in_process.py` one file at a time, because one `grep` over all three exits 0 when any one matches. It should also join the lines of `tests/train_driver.py` and squeeze its spaces before asserting that the old "can't reach the agents" sentence is gone. Add R10's and R11's two Verification commands as sections too, asserting empty output.

## Notes

**Requirement map**

| Requirement | Test | State |
|---|---|---|
| R1 | parity test and env test | covered |
| R2 | own-version test | covered |
| R3 | step-shape test | partial, second CHANGE |
| R4 | marker and state test | covered, see the nit on `LOOP_MARKERS` |
| R5 | cache scan and held-lock test | covered |
| R6 | boundary-set test | `test_train.py` fixture unproven, first CHANGE |
| R7 | guard test (`portable`) | covered |
| R8 | `git_calls` test and the two unchanged bound tests | covered; the builder reports seeing it red first |
| R9 | added assertion in `test_train_run_records_each_step` | covered; `calls() and` stops it passing on an empty list |
| R10, R11 | the builder's cited commands only | third CHANGE |
| R12 | none | third CHANGE |

**Run**
- The gate record is `Verdict: PASS`, `Scope: round`, `Exit: 0`, `./round-check.sh`, 650.3s. Its last 80 lines hold only the plugin validation, so it shows no test count.
- I ran `uv run --group dev pytest -q tests/test_land.py -k "in_process or held_lock or module_cache or script_process or git_calls_leaves or boundary_set"`: `10 passed, 183 deselected in 32.19s`.
- I did not rerun the boundary set or either whole file.

**Checks:** `checks.md` does not exist.

**Well covered:** the env parity between the real `_sdlc` and the stand-in, the restore of process state when a step raises, the refusals under a held lock or open memo, and the script-process guard.

**Nits**
- NIT: tests/test_land.py:352: `LOOP_MARKERS` is empty before the step, so dropping `factory.LOOP_MARKERS.update(markers)` from `_as_a_child` still passes; seed one entry first {tests S low}
- NIT: tests/test_land.py:303: the cache scan matches names without their module, so a new `_READERS` or `_TRUNKS` in another script counts as reset when it isn't; compare `(file, name)` pairs {tests S low}
- NIT: tests/in_process.py:48: `("board", "_HISTORY")` is never reached, because `sdlc` has no `board` attribute and `_load_board()` builds a fresh module each time; `_bound` skips it silently {tests S low}
