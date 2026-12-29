# 670, round 1: build report

The build is done and uncommitted. All eight acceptance checks pass, and the full gate run through `factory.py check 670` passed on the remote mirror (run 52427288397). No file under `scripts/`, `plugins/factory/scripts/`, `tests/conftest.py` or `check.sh` changed. `plan.md` is still the unfilled scaffold: I didn't use one.

## Slices built

1. **Seed and spike files run in-process (R1–R3, R8).** `tests/test_factory_seed.py` and `tests/test_factory_spike.py` now turn on the in-process mode in every test except the five R2 names. Those five carry `real_processes` and are listed in `REAL_PROCESS_TESTS`. `test_the_boundary_set_is_named` now reads every test file that names the marker and requires a marked test from each of the two files. I updated the docs that said which files run in-process: `in_process.py`'s docstring and the comment above the list, the marker text in `pyproject.toml`, the paragraph in `docs/CONTRIBUTING.md`, the two files' docstrings, and two test docstrings. The setup-timeout test now uses a 2 s limit and builds its expected message from that limit.
2. **Named tests run in-process (R4–R7).**
   - The tests named in `test_patch_round`, `test_factory_gate` (3), `test_autopilot` (3), `test_factory_loop` (7) and `test_factory_decisions` (6) now turn the mode on for themselves.
   - `_no_core_run` in `test_factory_tune` sends every call except `tune` to `sdlc_stand_in`.
   - New `in_process.run_main()`. Four launches use it instead of a real process: `vet --strict`, `readiness` and `preflight 001` in `test_evals`, and the verifier test's three `factory.py agent` runs.
   - `test_every_module_cache_is_reset_or_named` now calls `_module_empties()` once.
3. **Each script parsed once (R9–R13).**
   - `test_skills.py`: one cached table of function bodies.
   - `test_modules.py`: `_tree()` and its helpers are cached. The file went from 35.2 s to 7.5 s.
   - `test_windows.py`: each file is parsed once, and `_function` returns a deep copy before anything edits a node.
   - `test_factory_sweep.py` and `test_hand_gate.py`: `ast.get_source_segment` replaced by slicing the file's lines.
   - `lifecycles.py`: each script parsed once, and `all_functions()` returns a fresh dict each call. `test_stage_lifecycle.py` and `test_pull_request.py` use it.
4. **A meeting point for the stand-in `claude` (R14).** The stand-in `claude` in `train_driver.py` gained a `meet` entry: each session leaves a marker and waits, up to 30 s, until the expected number have arrived. The reviewers test in `test_train.py` uses it, and so does the pair test.
5. **Signals instead of clocks (R15–R19).**
   - The killed-slot tests (two gate tests, the check test and the hand-gate test) now assert `waited <= lived`.
   - The two-gates test now compares the second gate's wait with the first gate's own run.
   - `_busy_for` releases the pool once a ticket shows a `cause`.
   - The place test counts polls of `_take_place`, and the `time.sleep(0.8)` is gone.
   - In `test_remote_gate.py`, the fixed bound became `red < slow`.
   - In `test_factory_park.py`, the bound became a cap on the poll count.
   - The probe and scope tests dropped their 10 s bound.
   - `test_retro.py`'s child measures `time.process_time()`; the static budget measures the child's CPU through `os.times()`.
   - The Windows lock test waits on an event the fake `msvcrt` sets.
   - In the stop tests, the child writes its own stop request after its first line.
   - In `test_machine.py`, every test that expects a slot wait to expire uses `SLOT_POLL` 0.02 and `SLOT_WAIT` 0.26 (32 places), and the dependent `pool >=` bounds moved with them.
   - The ticket-cause test ends its wait through a clock shim.
   - The 1.5 s pair in `test_a_failed_or_timed_out_step_is_measured` now waits for a `burnt` marker, then times out at once.
6. **Shorter real limits only where a check is meant to run out (R20).**
   - The acceptance tests either assert the limits `_limits()` records or wrap `_communicate_whole` so that only the `sleep 30` check is cut to 0.2 s.
   - The whole-tree and text-output tests start their real limit only after a ready marker.
   - In `test_land.py`, the out-of-time test uses the same wrapper, and the probe test shortens its limit only in its timeout case.
   - In `test_pr_reading.py`, the limits are 0.5 s, with the expected message built from the limit. The shared-limit test now rests on the view count instead of the clock.
7. **Acceptance checks.** `checks.md` has eight sections, all in shapes the read-only list accepts. Two of them name `"$SDLC_BASE"`: *Every test is still there* and *No script changes*.

## Proof each requirement can fail

- **R1:** I replaced the seed file's fixture body with `pass`. The *Seed and spike run in-process* check went red.
- **R2:** `test_the_boundary_set_is_named` goes red when a mark is dropped. The two CLI tests also fail on `InProcessRefused` when unmarked. The other three don't (see the finding).
- **R3:** I made the boundary test read only the two fixed files. It went red on its set mismatch.
- **R4, R5, R7:** I deleted `test_no_second_upgrade`'s `in_process.in_process(...)` call, and separately put a second `_module_empties()` call back. The *Named tests run in-process* check went red.
- **R6:** I made `run_main` return `1 - code`. `test_in_process_sdlc_answers_as_the_script_does` went red on its assertion.
- **R8:** I put the boundary test's old "in the two files" docstring back. *The docs name the in-process files* went red.
- **R9:** I added `body.rstrip()` in the body table. `test_only_the_named_steps_push` went red on `_msvcrt_lock`.
- **R10:** I used `_parsed.__wrapped__`, which skips the cache. The nearly-ready test's `is` assertion went red.
- **R11:** I removed the deep copy. The Windows shell test went red on the cached `_sh` losing its docstring.
- **R12:** I put `ast.get_source_segment` back in the sweep test. *Each file parses a script once* went red.
- **R13:** I made `all_functions()` return the cached dict itself. The "fresh dict" assertion went red.
- **R14:** I set the meeting to need `> count` arrivals. Both rendezvous tests went red on "together".
- **R15:**
  - I made `_busy_for` release at once. Three tests went red: two on `waited 0.0` and one on a missing `machine-waits.jsonl`.
  - I added a `monotonic()` bound to the hand-gate test. *No clock bound in the named tests* went red.
- **R16:** *No clock bound in the named tests* covers the probe and scope tests and the budget test. The CPU-time, setup and Windows-lock tests pass.
- **R17:** I stopped `_stops` writing the request. The test went red on `1 != 130`.
- **R18:** I put `SLOT_WAIT 0.3` back in `test_one_turn_bounds_the_gates_at_once`. *Slot waits keep their grace* went red.
- **R19:** No broken run shows this one. The requirement is that the wait ends early, and a slower wait still passes. The positive-wait assertions (`raised[0].waited > 0`, `wall > 0`) are kept, and both tests pass.
- **R20:** I recorded 0.2 as the limit. The acceptance tests went red: `[0.2] == [1]`, plus the either-direction test.
- **R21:** I renamed `test_status_json_gives_the_open_outcomes`. *Every test is still there* went red.
- **R22:** The *No script changes* check proves it.

With all of those breaks in place, `accept 670` failed seven sections and passed *No script changes*. With them restored, all eight pass.

## Kept as they were

- `test_accept_times_out` asserts nothing that needs its child to have started.
- `test_status_asks_once_an_interval` sets no limit.

## Left in notes.md

- The scope test needs a seam in the script before only its limit can be shortened.
- Tune's other `REAL_SDLC` callers could also go in-process.
- The R2 guard gap (below).

## Decisions and findings

- DECISION: [default: spec] The `checks.md` sections read the tests with `grep` (counts of each call, absences) rather than through `ast` as R4, R8 and R15 word it. Going ahead with grep unless told otherwise.
  - OPTION: grep counts — the read-only list accepts them, so the factory runs them unattended; a call moved inside the wrong test with the count unchanged would pass
  - OPTION: `ast` reads via `python -c` — reads each test by name; the list refuses them, so the person runs every check behind a prompt
  - WHY: the builder brief asks for shapes the read-only list accepts
- DECISION: [default: spec] `test_a_timed_out_scope_takes_its_children_with_it` keeps its real 3 s limit and its command unchanged; only the 10 s bound is gone. Going ahead unless told otherwise.
  - OPTION: leave it — R22 holds; the test stays about 3 s
  - OPTION: add a `_communicate_whole`-style seam in `sdlc.py` — the test could shorten only the scope's limit; breaks R22
  - WHY: R22 forbids script changes, and `sdlc.py` calls `proc.communicate()` there with nothing a test could wrap
- DECISION: [default: spec] Two bounds became relative signals rather than being removed: `red < slow` in `test_remote_gate.py`, and a poll cap of `SLOT_GRACE/SLOT_GRACE_POLL + SLOT_WAIT/SLOT_POLL + 2` in `test_factory_park.py`. Going ahead unless told otherwise.
  - OPTION: relative signals — no clock ceiling; a wait that never ends still fails
  - OPTION: marker files written by the step — more machinery for the same proof
  - WHY: R15 says a bound is never just removed
- FINDING: R2's claim that "the guard … fails each of them unmarked" doesn't hold for three of its five tests: `test_open_seed_writes_the_approved_intent`, `test_spike_check_holds_the_pool_and_writes_no_record` and `test_spike_runs_only_git_and_sdlc`. Their children start through `sh -c`, the stand-in, or their own `Popen`, so they pass unmarked. Only `test_the_boundary_set_is_named` holds their mark. The two CLI tests do fail unmarked.
- FINDING: The gate warned that the remote mirror's Actions budget runs out in about 0.9 days, before the month resets on 2027-01-01. After that, round gates fall back to running on this machine.
- PERSON: re-measure on a quiet machine with `-p spawnprof` against `.sdlc/reports/test-speed-2026-12-29/data` (uv children, the seed, spike, modules and windows seconds, the three named slow tests), the maintainer
- PERSON: run the touched tests several times beside a full `-n auto` suite and see none red, the maintainer
- PERSON: plant the spec's seeded faults (a wrong heading from `open-seed`; `[machine] slots = 1` for the rendezvous) and see each converted file fail, the maintainer
- PERSON: after the next full remote run, compare per-file seconds with the baseline's `data/files.tsv`, the maintainer
- PERSON: after landing, rebuild the impact map (`uv run --group dev --with coverage python tests/impact_map.py build`), the maintainer

## Evidence

**Gate:** `factory.py check 670` exited 0, and the remote gate passed (run 52427288397).

**Acceptance checks:**
- `SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 670`: `passed: True`, all eight sections, after the last edit.
- With one break planted per section, seven failed and *No script changes* passed.
- `sdlc.py checks 670` reported no problems or warnings.

**Named test runs:**

| Run | Result |
|---|---|
| `test_factory_seed.py` | 134 passed (37.6 s) |
| `test_factory_spike.py` | 46 passed |
| `test_factory_tune.py` | 26 passed |
| `test_evals.py` | 65 passed |
| `test_skills.py` | 709 passed |
| `test_modules.py` | 211 passed (7.5 s, from 35.2 s) |
| `test_windows.py` | 394 passed |
| `test_stage_lifecycle.py`, `test_pull_request.py`, the lifecycles and sweep-owed tests | 626 passed, 1 skipped |
| `test_machine.py` + `test_gate_queue.py` | 843 passed |
| The two rendezvous tests | 2 passed |
| Marshal test | passed |
| Fresh, autopilot, loop, decisions and verifier tests (named) | 3, 3, 8, 6 and 3 passed |
| Stop tests | 2 passed |
| `test_acceptance.py` | 12 passed |
| `test_land.py` limit tests | 6 passed, about 1.2 s each (from 10.8 s) |
| `test_pr_reading.py` limit tests | 3 passed |
| Static budget test | passed |

After restoring the breaks I reran the tests they touched: 7 passed (`-k` over decisions, land, autopilot and machine), 1 hand-gate killed test passed, and 15 sweep `owed` tests passed.

**Lint:** `uv run --group dev ruff check .` gave "All checks passed!", and `ruff format --check .` gave "526 files already formatted".

**Tree:** `find . -name '*-E'` found nothing stray. `git diff --stat -- scripts plugins/factory/scripts tests/conftest.py check.sh` was empty.

**Docs search:** `git grep -n -e 'test_train.py and test_land' -e 'real_processes' -e 'REAL_PROCESS_TESTS' -e 'in_process' -- README.md docs plugins/factory/README.md AGENTS.md pyproject.toml .sdlc/*.md` found only the updated `CONTRIBUTING.md` paragraph (which I also rewrapped) and the `pyproject.toml` marker. A second search for `static.*budget`, `wall.clock` and `BUDGET_S` found only `tests/static_gate.py`, whose docstring and comment now say CPU time.
