I built all 16 requirements and the tree is uncommitted. The full gate is green: `factory.py check 669` recorded the pass, and the remote run ended "✔ Validation passed". The three acceptance checks pass through `sdlc.py accept 669`.

## Slices

1. **One fake, two ways to reach it (R1, R2, R6, R7).** The fake `gh` now lives in a new `tests/fake_gh.py` as one function, `answer(args, read_stdin, env, hang)`, which returns `(code, out, err)`. The `gh` fixture still writes `<tmp>/bin/gh`, now a short script that loads that file by path and calls `answer()`. One name clash had to change: the script reused `said` as a variable in the branch-protection reviews branch, so that variable is now `reviews`. Each in-process answer runs under `_LOCK`, and the temporary file it saves through carries the process and thread ids. A crash inside the fake becomes exit 1 with its traceback, and nothing is saved.
2. **The stand-in (R3, R4, R5, R8, R9).** `fake_gh.stand_in()` wraps `_tracker_module` on every loaded copy of `sdlc.py`. It sets `Tracker._gh` only while `_gh` is still the module's own function. `in_process_gh()` answers in-process only when `shutil.which("gh")` finds the fixture's script, and checks arguments the way `subprocess.run` would. Calls that would wait record a refusal, which fails the test at teardown. Input is passed through untranslated: a first version translated `\r\n` and R1 caught it, because the script's `sys.stdin` keeps it on POSIX. The fixture imports `fake_gh` inside itself, not at the top of `conftest.py`. The first remote gate went red because `test_spawn_git.py` loads `conftest.py` by path in a child process, where `tests/` isn't importable.
3. **R10–R11.** The `real_gh` marker is in `pyproject.toml`, `REAL_GH_TESTS` names the 12 tests, and each carries the mark. `readiness()` now calls `self._gh("auth", "token")`.
4. **R12, the remote gate.** In `tests/test_remote_gate.py` only, `GH_STUB` is now a `stub()` function plus a `__main__` block, compiled once for in-process use. The `world` fixture stands `_gate_gh` in for `Gate.gh`. The stub binds `json.dumps` and `json.loads` when it loads, because `test_a_failed_impact_carry_leaves_the_tree_as_added` replaces `json.dumps` for the whole process.
5. **R13–R16.** `tests/fake_gh.py` is added to `REACHES_ALL`, the offline sentence in `docs/CONTRIBUTING.md` is updated, and `checks.md` has the three checks.

## Proving each test can fail (each break undone, each test green again)

- **R1:** I made the in-process input go through `mod._text`; `test_both_transports_answer_alike` failed on the state comparison for `issue create`.
- **R2:** I added a `read_stdin()` call to `issue view`; the same test failed at the `issue view` call.
- **R3:** I made the loader never stand in; `test_a_tracker_call_starts_no_gh_process` failed because a `gh` process started.
- **R4:** I removed the `which` check; `test_the_stand_in_answers_only_for_the_fixtures_gh` failed on `"failed:" in why`.
- **R5:** I stopped converting arguments; `test_a_bad_argument_is_refused_as_a_process_would` failed with DID NOT RAISE TypeError.
- **R6:** I removed the catch-all `except`; `test_a_fault_in_the_fake_is_an_exit` raised a `TypeError`.
- **R7:** I removed `_LOCK`; `test_threads_share_one_state` ended with 53 issues where 100 were expected.
- **R8:** I stopped recording refusals; `test_a_hang_knob_in_process_names_the_marker` failed with DID NOT RAISE AssertionError.
- **R9:** I replaced the own-`_gh` condition with `own is not None`; `test_the_stand_in_is_undone_and_loads_nothing` failed because the stand-in had replaced the test's own `_gh`.
- **R10:** I removed the mark from `test_a_hanging_gh_is_unknown`; `test_the_real_gh_set_is_named` failed, and that test's teardown failed naming the marker.
- **R11:** I put back the direct `subprocess.run`; `test_readiness_asks_through_gh_alone` failed because a `gh` process started, and `test_every_gh_process_the_tracker_starts_is_gh_s` failed with `['_gh', 'readiness']`.
- **R12:** I dropped the newline translation, and `test_the_gate_stub_answers_alike_both_ways` failed. I removed the `world` fixture's stand-in, and `test_a_gate_run_starts_no_gh_process` failed with exit 75 because a `gh` process started.
- **R13:** before I added the line, `test_every_gate_module_reaches_all` failed with `['tests/fake_gh.py']`.
- **R14:** I renamed `test_a_hanging_gh_is_unknown`; the check failed with `gone: tests/test_base_ci.py::test_a_hanging_gh_is_unknown`.
- **R15:** I removed `Tracker._gh` from the doc sentence; the check failed.
- **R16:** not broken on purpose, to avoid editing a sensitive file even briefly. The check is `git diff --quiet` and passes.

- FINDING: The spec's Verification says the `real_gh` set "collects to 16 items". It collects to 18: `test_a_failed_reading_is_said_and_kept` has four cases, the signal test three, and the merged pull request adoption test two. The tests and the set are right; only that figure is off.
- PERSON: re-run the full suite under the 2026-12-29 spawn profiler and compare with that run (fake-`gh` starts down from 16,484, git starts unchanged), the maintainer
- FINDING: The remote gate warned twice that the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets; raising it by about $90 would carry it there.

No `- SKIP REVIEW:` line: the diff touches `scripts/trackers/`, a sensitive path, so every reviewer runs. No decisions raised. `notes.md` has nothing. `plan.md` is still the unfilled scaffold; I wrote no plan.

## Evidence

- `uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py`: 9 failed and 2 passed before the stand-in, as expected; 11 passed once built.
- `uv run --group dev pytest -q -p no:randomly -n 1 tests/test_fake_gh.py tests/test_remote_gate.py tests/test_readiness.py`: 2 failed (the `json.dumps` stand-in), then `tests/test_remote_gate.py` alone gave 141 passed.
- `uv run --group dev pytest -q -p no:randomly tests/test_register_github.py tests/test_upstream.py tests/test_readiness.py tests/test_base_ci.py tests/test_pr_reading.py tests/test_archive.py`: 477 passed in 190 s.
- `tests/test_windows.py`, `tests/test_nothing_local.py`, `tests/test_round_gate.py`, `tests/test_static_gate.py` and the two `test_sdlc.py` tracker tests: 495 passed.
- `factory.py check 669` (first run): remote gate red on the two `test_spawn_git.py` cases. Reproduced locally (2 failed, 37 passed); after the fix, `tests/test_spawn_git.py tests/test_fake_gh.py tests/test_impact_gate.py::test_every_gate_module_reaches_all` gave 51 passed.
- `factory.py check 669` (second run): ended "✔ Validation passed". A third call printed "this code already passed an earlier check (2026-12-29T01:40:09Z) … nothing ran" and exited 0.
- `uv run --group dev ruff check .`: all checks passed. `ruff format --check .`: 528 files already formatted.
- `uv run --quiet --script scripts/sdlc.py accept 669`: all three checks passed; it failed as described under R14 and R15 while those were broken.
- `uv run --group dev pytest --collect-only -q -m real_gh`: 18 items.
- Doc lists: `git grep` for the `real_*` markers, `REACHES_ALL` and `fake_gh`/`FAKE_GH` across `docs`, `README.md`, `AGENTS.md`, `.sdlc/*.md` and the factory README. Nothing else restates the marker set or `REACHES_ALL`; CONTRIBUTING's sentence about the fake is the one place that needed changing.
