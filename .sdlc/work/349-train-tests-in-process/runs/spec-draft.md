---
id: 349
slug: train-tests-in-process
kind: spec
created: 2026-12-12
updated: 2026-12-12
---

# 349 — The train and landing tests run their steps in-process · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Every check below runs with no person present. The two timing outcomes (half the test time, no test over 20s alone) are in **Verification**, as the person's measurement. The reason is given there.

1. R1. With the in-process mode on, `factory._sdlc(args, cwd, pinned=...)` runs the `sdlc` module the test file loaded, through its own `main()`, in the test's process. The call gets `sys.argv`, the working directory and `os.environ` exactly as the real call gives them to its child. That means `host_env()` without `UNSET_FOR_SDLC`, plus `OWN_SCRIPT_ENV=factory` when `pinned`, an empty stdin, and stdout and stderr captured. It returns the same `(exit, JSON or None, stdout + stderr)` triple as the real call, and a `SystemExit` (argparse's `ap.error`) becomes its code. Two tests fail if this drifts:
   - `test_in_process_sdlc_answers_as_the_script_does` runs `config` and a refused `ship` both ways in one scratch repo and compares exit and JSON. It is in the boundary set.
   - `test_in_process_sdlc_gets_the_env_the_script_would` compares, for `pinned` True and False, the env the real `_sdlc` hands to `subprocess.run` (stubbed, no process) with the `os.environ` the in-process call ran under.
2. R2. The in-process `_sdlc` answers `(1, None, why)` exactly as the real one does when `factory.sdlc_path()` refuses. It also refuses, naming both paths, when `sdlc_path()` names a file other than the loaded module's `__file__`, so a test can never run another copy of `sdlc.py` than the factory's own version. Checked by `test_in_process_sdlc_runs_only_the_factorys_own_version`.
3. R3. With the in-process mode on, `factory.landing._run_one` and `factory.landing._run_group` run each argv through `factory.main()` in the test's process. The call gets `sys.argv = [FACTORY_SCRIPT, *argv]`, the step's working directory, `os.environ` set to `landing._run_env(main)` (the run lock's path in `TRAIN_RUN_ENV` included) and an empty stdin. `_run_one` returns `(exit, JSON or None, stderr or stdout)`. `_run_group` returns one `{"argv", "code", "said", "out"}` per member, in the group's order, running the members one after another. Checked by `test_an_in_process_step_answers_in_the_loops_shapes`.
4. R4. Each in-process call (R1, R3) puts back `sys.argv`, the working directory, `os.environ`, `sys.stdin`, `sys.stdout`, `sys.stderr` and `factory.LOOP_MARKERS` as it found them, in a `finally`, when the call raises too. An exception propagates; it is never turned into an exit code. While the step ran, `factory.loop_marker(TRAIN_RUN_ENV)` named the run lock, and `os.environ` held no marker once `take_markers()` had run, as in a real child. Checked by `test_an_in_process_step_sees_the_loops_marker_and_leaves_no_state`, which runs a step that raises and one that returns.
5. R5. Before each in-process call, every module-level cache that a fresh process starts empty is emptied:
   - `sdlc._TRUNKS`, `sdlc._MAIN_ROOTS` and `sdlc._TRACKERS`;
   - `board._HISTORY` and `retro._READERS`, when those modules are loaded.

   The call is refused, naming the holder, when `factory._GIT_MEMO` is open or `closing._LOCK_DEPTH` shows `_main_lock()` held. A child would share neither, and a reentrant hold would hide a deadlock a real child meets. Two tests check this:
   - `test_every_module_cache_is_reset_or_named` reads every `scripts/*.py` and `plugins/factory/scripts/*.py` with `ast`. It fails on a module-level name bound to `{}`, `[]`, `set()`, `None` or `threading.local()` that is neither in the reset list nor in the named exemptions, each with its reason:
     - `COMMANDS`: it is filled at import;
     - `LOOP_MARKERS`: it is put back after each call (R4);
     - `_GIT_MEMO` and `_LOCK_DEPTH`: they are checked;
     - `evidence.factory` and `holding.factory`: they are bindings.
   - `test_an_in_process_call_refuses_under_a_held_lock` holds `_main_lock()` and checks that the call is refused.
6. R6. In `tests/test_train.py` and `tests/test_land.py`, an autouse fixture turns the in-process mode on for every test not marked `real_processes`. The marker is registered in `pyproject.toml`. The tests carrying it are exactly `REAL_PROCESS_TESTS`, the boundary set named under Design. `test_the_boundary_set_is_named` fails when a test gains or loses the marker without the list changing with it.
7. R7. Outside the boundary set, a test in either file that starts a process whose argv names a file called `sdlc.py` or `factory.py`, or runs `uv` with `--script`, fails at that start, naming the argv. A `subprocess.Popen` subclass is installed by the fixture, so `run`, `Popen` and `check_output` are all caught. Git, a host's `[commands] check` and the stand-in `claude` still start. Checked by `test_a_script_process_outside_the_boundary_set_fails` (`portable`).
8. R8. `git_calls()` (`tests/factory_helpers.py`) records only the git calls this process starts outside an in-process call. So what it counted before (the factory's own calls, never `sdlc.py`'s or a loop child's) is what it counts now. `STEP_GIT_BOUND` (175) and `READING_GIT_BOUND` keep their values, and `test_a_driven_trains_steps_read_git_within_their_bound` and `test_a_driven_train_reads_git_within_its_bound` still pass. `test_git_calls_leaves_out_an_in_process_call` adds the direct check: an in-process `_sdlc(["config"])` adds no entry, while a `factory._git` call adds one.
9. R9. `test_train_run_records_each_step`, in the boundary set, also asserts that no agent session its loop started held either loop's marker (`[c for c in calls() if c["markers"]] == []`). This proves, through real child processes, that `take_markers()` and `child_env()` keep `TRAIN_RUN_ENV` from what a step starts. It fails if a step's agent inherits the marker.
10. R10. No plugin script and no other test file changes: `git diff --name-only main...HEAD -- scripts plugins tests/test_adoption.py tests/uv_run.py` prints nothing.
11. R11. No test is deleted. Every `def test_` name in `tests/test_train.py` and `tests/test_land.py` on the base branch is still in the file on the branch. The command under Verification prints nothing when that holds.
12. R12. `docs/CONTRIBUTING.md`, *The gate*, names the in-process mode and the `real_processes` marker: what it keeps real, and that a test needing a real child carries the marker and joins `REAL_PROCESS_TESTS`. The docstring of `tests/train_driver.py` no longer says a monkeypatch can't reach the loop's steps. `grep -n real_processes docs/CONTRIBUTING.md pyproject.toml tests/in_process.py` prints a line from each file, and `grep -n "can't reach the agents" tests/train_driver.py` prints nothing.

## Design

**What this design takes as given, each checked in the code.**

- `_run_loop()` (landing.py:3629) reaches each step through `_run_one()` (3652) and, via `_run_retried()`, `_run_group()` (3612, 3619). Python looks up both names in `landing`'s globals at each call.
- `factory._sdlc()` (factory.py:7661) is looked up the same way by every caller.
- Tests already replace all three. `_stubbed_loop()` replaces the first two (test_train.py:2349), and `_ship_calls()` / `Steps` replace `_sdlc` (test_land.py:1381, test_autopilot.py:792).
- So every step can be reached in-process by monkeypatching, and **no seam is added to `factory.py` or `landing.py`** (R10).
- `factory.main()` (10027) and `sdlc.main()` (12418) read only `sys.argv`, the working directory (`repo_root()`) and `os.environ`. Their output goes through `print`, which looks `sys.stdout` up at call time. `_utf8_streams()` already leaves a stream it can't reconfigure alone (sdlc.py:826).
- The run lock and gate slots use `flock` (POSIX) and `msvcrt.locking` (Windows). Both conflict between two descriptors in one process. So a step run in-process meets the loop's lock as a child does, and gets past it only by the loop's marker, as a child does (`cmd_train`'s check, landing.py:2755).

**The new helper, `tests/in_process.py`.** It is a test module, not a `test_*.py`, so `.sdlc/round-tests.py` widens any round that edits it to the whole suite. It takes the test file's loaded `factory` and `sdlc` modules as arguments, as `train_driver.py` does, and imports no script. It holds:

- `in_process(monkeypatch, factory, sdlc)`, which installs three stand-ins and the guard:
  - `factory._sdlc` (R1, R2);
  - `factory.landing._run_one` and `factory.landing._run_group` (R3).
- One context manager, `_as_a_child(argv, cwd, env)`, that all three stand-ins share. In this order, it:
  1. checks `_GIT_MEMO` and the lock depth, and refuses if either is held (R5);
  2. empties the caches (R5);
  3. snapshots `sys.argv`, the working directory, `os.environ`, the three streams and `LOOP_MARKERS`;
  4. sets them for the call: `os.environ` cleared and refilled, `sys.stdin = io.StringIO("")`, the two output streams redirected into `io.StringIO`s;
  5. raises a depth counter, which `git_calls()` reads (R8);
  6. runs the call;
  7. puts everything back in a `finally` (R4).

  `_sdlc`'s stand-in builds its env from `factory.host_env()`, `factory.UNSET_FOR_SDLC` and `factory.OWN_SCRIPT_ENV`, the same three names the real one reads. R1's env test pins the two together. The step stand-ins take their env from `landing._run_env(main)` itself, so it is never copied.
- The guard (R7): a `subprocess.Popen` subclass whose `__init__` refuses an argv naming `sdlc.py` / `factory.py` or `uv … --script`, then defers to the real one.
- `REAL_PROCESS_TESTS`: the boundary set, by name (R6).
- `inside()`: whether an in-process call is under way, for `git_calls()`.

**What a step does in-process, end to end.** `_loop()` calls `factory.landing.cmd_train(root, run=True)` as now, and the loop holds the run lock on its own descriptor. For each reading, `_run_one` runs `factory.main()` with argv `train`, under the loop's env:

1. `take_markers()` moves `TRAIN_RUN_ENV` into `LOOP_MARKERS`;
2. the reading skips the lock check, as a child's does;
3. its JSON is captured and parsed;
4. `LOOP_MARKERS` is put back.

A `land` step's `ship`, and a close's `close`, go through the in-process `_sdlc`. That runs `sdlc.main()` under `host_env()`, which no longer holds the marker, as in a real child. An `agent` step still starts the stand-in `claude` (`fake_claude()`) as a process, so agents are stood in for as today. The host's check still runs as a process too: `_run_check()` is untouched.

**The boundary set.** These tests keep real child processes, carry `real_processes`, and are listed in `REAL_PROCESS_TESTS`. All but the parity test already exist; R9 adds one assertion to `test_train_run_records_each_step`.

| Test | What it proves |
|---|---|
| `test_train.py::test_train_run_records_each_step` | the loop's `RUN_STEPS` as subprocesses of `factory.py`, the run lock passed by `TRAIN_RUN_ENV`, `take_markers()` (R9), `_sdlc()` through `uv run --script` |
| `test_train.py::test_train_run_starts_a_rounds_reviewers_together` | `_run_group()` starts a group's members together (the in-process one runs them in turn) |
| `test_train.py::test_train_run_cancels_between_steps` | a cancel from another process, while a real step runs |
| `test_train.py::test_a_killed_train_run_resumes`, `::test_a_train_run_killed_at_its_gate_resumes`, `::test_a_killed_train_run_resumes_on_windows` | `train --run` itself as a process, killed, and resumed |
| `test_train.py::test_a_close_that_hands_off_runs_under_the_parents_hold` | close's handoff and `LOCK_HELD_ENV` through `uv run --script` |
| `test_land.py::test_a_pinned_sdlc_call_stops_the_own_script_handoff` | the real `_sdlc()`'s env, on a stand-in script |
| `test_land.py::test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory` | the pin through `uv run --script` in a repo laid out as the plugin's own, where `sdlc.py`'s own-script handoff would run |
| `test_land.py::test_resolve_needs_onto_or_continue` | `factory.py`'s argparse refusal (exit 2) as a process |
| `test_land.py::test_in_process_sdlc_answers_as_the_script_does` (new, R1) | the stand-in and the real `_sdlc` give the same answer |

Every other test in the two files runs its steps and its `sdlc.py` calls in-process. That includes all the `drive_train()` tests, whose `land`, `gate` and `land --close` calls are already in-process, and the `_loop()` tests not listed above. The kill and handoff tests are the slow ones that stay real. Each one exists to prove a process boundary, so making it faster by removing that boundary would defeat the point.

**Edge cases.**

- *A test patches something its loop's child was meant not to see.* In-process, a monkeypatch reaches the step. This is how the `no_memory_reading` stub now covers steps directly, where `SDLC_NO_MEMORY_READING` covered children. If a test's assertion turns out to depend on a child *not* seeing a patch, the test moves to the boundary set, and the plan records why. It is never edited to pass.
- *A test that holds `_main_lock()` and then runs a step* is refused by R5 rather than passing through the reentrant hold a real child wouldn't share.
- *A step that crashes.* In a child, a traceback is exit 1 and the loop stops with its last 300 characters. In-process, the exception fails the test outright (R4). That is stricter, and no current test asserts on a crashed step.
- *Interpreter.* An in-process `sdlc.py` runs on the dev group's interpreter, not `uv`'s script environment. The two dependency lists are kept in step by policy, and `test_adoption.py` and the boundary set keep the `uv` route covered.
- *`needs_uv`.* Markers stay as they are. A test that no longer needs `uv` still skips without it, which changes nothing on any machine that runs the gate.

## Contracts touched

- **Modules loaded by path** (`landing.py` bound to `factory.py`'s globals, reached as `factory.<name>`). The stand-ins are set on `factory` and `factory.landing`, the bound module the loop reads from, exactly as `_stubbed_loop()` does now. The helper loads nothing by path itself: it takes the test file's modules.
- **`factory.py` never imports `sdlc.py`**. Only `tests/in_process.py` holds both modules, and the bridge lives in the tests alone. No script changes (R10), so `tests/test_modules.py`'s checks are untouched.
- **The scripts run on Windows**. The helper imports no platform module. The guard and the parity tests that need no shebang `claude` are marked `portable`. The fixture works on Windows: it only patches functions and swaps process state, all of which Windows has. Windows CI runs only `portable` tests, and those already run in-process today.
- **Nothing about a project or a workspace**. The new tests use the existing neutral fixtures (`aa`, `bb`, `reopen-drafts`), and the spec cites no host.
- **Invariants on the shipped docs** (`defaults/`, `templates/`, `guide/`). None is touched, so `sdlc.py drift` and `record` are not involved.
- **No literal `.sdlc/work` in the script**. The rule covers `sdlc.py`. The tests already build paths as literals, and this change adds no script code.
- **The gate itself.** `check.sh`, `round-check.sh` and `.sdlc/round-tests.py` are `[review] sensitive`, and none changes. `tests/test_train.py` still imports `uv_run`, and both files still start a script as a process (the boundary set), so rule (e) of `round-tests.py` keeps selecting them on a script change. A round that edits the new helper runs the whole suite.
- **`test_the_train_driver_takes_every_step_a_reading_names`** forbids a `def _drive(` or `def _land_train(` in any test file. The helper defines neither: its names are `in_process`, `_as_a_child` and `inside`.

No invariant needs to change.

## Alternatives rejected

- **A seam in `landing.py`**, such as a step runner passed to `_run_loop()`. It isn't needed, since the module globals are already the door. It would also be a change to a `[review] sensitive` file, and a new path a host's run could take, which the intent's constraint forbids.
- **A seam in `factory._sdlc()`** that runs `sdlc.py` in-process when an env var says so. That puts a test mode in the script a host runs, and a stray variable would change how a landing runs.
- **Making `_run_group`'s stand-in run members on threads, so they stay "together".** The working directory, `os.environ` and `sys.stdout` are per process. Threads would race on them, and a step's `chdir` would move its sibling. Running members in turn is safe, and the one test that checks "together" stays real.
- **Running steps by calling `cmd_*` functions directly**, as `drive_train()` does, instead of `factory.main()`. That would skip argv parsing, `change_root()` and `take_markers()`, which are exactly what a child does differently from a direct call. Going through `main()` keeps those.
- **Fewer changes per test (two instead of three) to cut time.** That changes what a test proves, and the intent asks that what each test checks stays the same. 339 already trimmed the tests where two were enough.
- **A wall-clock assertion in the suite.** On a shared machine under `-n auto`, a timing bound fails for load, not for the change, so the gate would go red for reasons outside the diff. Timing is measured in Verification instead.
- **Dropping `needs_uv` and marking the in-process tests `portable`.** That widens what Windows CI runs, which is a separate decision the intent didn't ask for.

## Verification

The gate, with every test green and the same skips as on the base branch:

```bash
./check.sh
```

R10 and R11. Both print nothing when they hold:

```bash
git diff --name-only main...HEAD -- scripts plugins tests/test_adoption.py tests/uv_run.py
for f in tests/test_train.py tests/test_land.py; do comm -23 <(git show main:$f | grep -o '^def test_[a-z0-9_]*' | sort) <(grep -o '^def test_[a-z0-9_]*' $f | sort); done
```

The boundary set alone, to see each still passes as a real process:

```bash
uv run --group dev pytest -q -m real_processes tests/test_train.py tests/test_land.py
```

**The person's measurement: the two timing outcomes.** Run each step on the base branch first and then on the change's branch, on the same machine with nothing else heavy running. This is not a requirement's check: timing under `-n auto` depends on the machine's load, so a gate could fail it for reasons outside the change.

1. *Together, at most half.* The suite's own JUnit times, as `[retro] test_times` takes them, summed per file:

   ```bash
   f=$(mktemp); uv run --group dev pytest -q -n auto --junitxml="$f" >/dev/null 2>&1; uv run --quiet python -c 'import sys, xml.etree.ElementTree as E; t={}; [t.__setitem__(c.get("classname"), t.get(c.get("classname"), 0) + float(c.get("time"))) for c in E.parse(sys.argv[1]).iter("testcase") if c.get("classname", "").endswith(("test_train", "test_land"))]; print({k: round(v) for k, v in t.items()}, round(sum(t.values())))' "$f"; rm -f "$f"
   ```

   Healthy: the branch's total is at most half the base branch's. For reference, on 2026-12-12 the base held 3,602s + 1,385s = 4,987s, so the target is 2,493s or less.

2. *No test over 20s alone.* The two files run serially (no `-n`), so no other worker competes, and the slowest are listed:

   ```bash
   f=$(mktemp); uv run --group dev pytest -q --junitxml="$f" tests/test_train.py tests/test_land.py >/dev/null 2>&1; uv run --quiet python -c 'import sys, xml.etree.ElementTree as E; r=sorted(((float(c.get("time")), c.get("name")) for c in E.parse(sys.argv[1]).iter("testcase")), reverse=True); print(*r[:10], sep="\n")' "$f"; rm -f "$f"
   ```

   Healthy: the first line is 20.0s or under. If only boundary-set tests are over, see the open question below.

3. The suite's finish time, which the intent's 21m40s was: `time ./check.sh` on both branches. It should come down, but the intent sets no number for it.

