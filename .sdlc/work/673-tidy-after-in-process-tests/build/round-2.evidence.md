# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6fbe4bdb-60fc-4797-a31e-41bc1e4321a4
Task: rework

### Call 1

Command:
    grep -n 'def _sdlc' -A45 plugins/factory/scripts/factory.py | grep -n 'subprocess\.\|_run_sdlc\|Popen\|def ' | head; grep -n '^import\|^from' tests/test_factory_seed.py
Exit: 0
Output:
    1:13126:def _sdlc(
    23:13148-        done = subprocess.run(
    25:13150-            errors="replace", stdin=subprocess.DEVNULL, env=env, timeout=timeout or SDLC_TIMEOUT,
    27:13152-    except (OSError, subprocess.TimeoutExpired) as e:
    44:13169-def fresh_branch(root: Path, name: str, base: str | None) -> tuple[str, str | None, str | None]:
    13:from __future__ import annotations
    15:import hashlib
    16:import json
    17:import re
    18:import subprocess
    19:import sys
    20:from datetime import date
    21:from pathlib import Path
    23:import in_process
    24:import orphans
    25:import pytest
    26:from factory_helpers import (

### Call 2

Command:
    sed -n 414,440p tests/test_land.py
Exit: 0
Output:
    @needs_uv
    def test_a_boundary_test_whose_child_runs_sdlc_through_sh_is_refused_unmarked(tmp_path) -> None:
        """673: the spike's check, whose `sh -c` child runs `sdlc.py`, fails under the in-process
        mode with its `real_processes` mark taken off, so its mark is held by the guard as well as by
        `REAL_PROCESS_TESTS`."""
        (tmp_path / "unmark673.py").write_text(UNMARK, encoding="utf-8", newline="\n")
        name = "test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record"
        env = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_")}
        env["PYTHONPATH"] = str(tmp_path)
        done = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-p", "unmark673", "-p", "no:cacheprovider",
             f"tests/{name}"],
            cwd=ROOT, env=env, capture_output=True, encoding="utf-8", errors="replace",
        )  # fmt: skip
        assert done.returncode == 1 and "1 failed" in done.stdout, done.stdout[-2000:]
        assert "InProcessRefused: a script process outside the boundary set" in done.stdout


    # ---------------------------------------------------------------- the message

### Call 3

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    start = t.index("@needs_uv\ndef test_a_boundary_test_whose_child_runs_sdlc_through_sh_is_refused_unmarked")
    end = t.index("# ---------------------------------------------------------------- the message")
    new = '''@needs_uv
    def test_the_seed_and_spike_boundary_tests_fail_unmarked(tmp_path) -> None:
        """673: each of the two boundary tests whose real child the guard couldn't see before fails
        under the in-process mode with its `real_processes` mark taken off, so its mark is held by
        more than `REAL_PROCESS_TESTS`: the spike's check, whose `sh -c` child runs `sdlc.py`, by the
        guard; open-seed's, by its own count of the `new` it starts as `sdlc.py`'s child."""
        (tmp_path / "unmark673.py").write_text(UNMARK, encoding="utf-8", newline="\\n")
        failing = {
            "test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record": (
                "InProcessRefused: a script process outside the boundary set"
            ),
            "test_factory_seed.py::test_open_seed_writes_the_approved_intent": (
                "ran in this process, not as sdlc.py's child"
            ),
        }
        env = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_")}
        env["PYTHONPATH"] = str(tmp_path)
        done = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-rf", "-p", "unmark673", "-p", "no:cacheprovider",
             *(f"tests/{name}" for name in failing)],
            cwd=ROOT, env=env, capture_output=True, encoding="utf-8", errors="replace",
        )  # fmt: skip
        assert done.returncode == 1 and "2 failed" in done.stdout, done.stdout[-3000:]
        lines = done.stdout.splitlines()
        for name, why in failing.items():
            assert any(f"FAILED tests/{name} - " in s and why in s for s in lines), (name, lines[-6:])


    '''
    p.write_text(t[:start] + new + t[end:], newline="\n")
    EOF
    uv run --group dev ruff check tests/test_land.py tests/test_factory_seed.py && uv run --group dev ruff format --check tests/test_land.py tests/test_factory_seed.py && uv run --group dev pytest -q tests/test_land.py::test_the_seed_and_spike_boundary_tests_fail_unmarked tests/test_factory_seed.py::test_open_seed_writes_the_approved_intent tests/test_land.py::test_the_boundary_set_is_named 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    All checks passed!
    2 files already formatted
                 *(f"tests/{name}" for name in failing)],
                cwd=ROOT, env=env, capture_output=True, encoding="utf-8", errors="replace",
            )  # fmt: skip
            assert done.returncode == 1 and "2 failed" in done.stdout, done.stdout[-3000:]
            lines = done.stdout.splitlines()
            for name, why in failing.items():
    >           assert any(f"FAILED tests/{name} - " in s and why in s for s in lines), (name, lines[-6:])
    E           AssertionError: ('test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record', ['', 'tests/test_factory_seed.py:893: ...rites_no_record', 'FAILED tests/test_factory_seed.py::test_open_seed_writes_the_approved_in
    E           assert False
    E            +  where False = any(<generator object test_the_seed_and_spike_boundary_tests_fail_unmarked.<locals>.<genexpr> at 0x10f5744a0>)

    tests/test_land.py:447: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_the_seed_and_spike_boundary_tests_fail_unmarked
    1 failed, 2 passed in 3.41s
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 4

Command:
    sed -i '' 's/"-q", "-rf", "-p"/"-q", "-p"/' tests/test_land.py; grep -n '"-q", "-p", "unmark673"' tests/test_land.py; uv run --group dev ruff check tests/test_land.py && uv run --group dev ruff format --check tests/test_land.py && uv run --group dev pytest -q tests/test_land.py::test_the_seed_and_spike_boundary_tests_fail_unmarked 2>&1 | tail -1; git status --short
Exit: 0
Output:
    440:        [sys.executable, "-m", "pytest", "-q", "-p", "unmark673", "-p", "no:cacheprovider",
    All checks passed!
    1 file already formatted
    1 passed in 1.61s
     M scripts/sdlc.py
     M tests/in_process.py
     M tests/test_factory_seed.py
     M tests/test_factory_tune.py
     M tests/test_host_cases.py
     M tests/test_land.py
    ?? .sdlc/work/673-tidy-after-in-process-tests/
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 5

Command:
    uv run --group dev pytest -q tests/test_land.py::test_the_seed_and_spike_boundary_tests_fail_unmarked 2>&1 | grep -E '^E |passed|failed' | head -4
Exit: 0
Stages: 1 0 0
Output:
    >       assert done.returncode == 1 and "2 failed" in done.stdout, done.stdout[-3000:]
    E       AssertionError:
    E                     events.append(("ran", Path(where).resolve()))
    E                     return real_run(where, cmd, capture, cpus, extra)

### Call 6

Command:
    uv run --group dev pytest -q tests/test_land.py::test_the_seed_and_spike_boundary_tests_fail_unmarked tests/test_land.py::test_the_boundary_set_is_named tests/test_land.py::test_a_script_process_outside_the_boundary_set_fails tests/test_factory_seed.py tests/test_factory_spike.py 2>&1 | tail -1; git status --short
Exit: 0
Output:
    182 passed in 47.48s
     M scripts/sdlc.py
     M tests/in_process.py
     M tests/test_factory_seed.py
     M tests/test_factory_tune.py
     M tests/test_host_cases.py
     M tests/test_land.py
    ?? .sdlc/work/673-tidy-after-in-process-tests/

### Call 7

Command:
    cat .sdlc/work/673-tidy-after-in-process-tests/decisions.md 2>/dev/null | head -30
Exit: 0
Stages: 0 0
Output:
    # Decisions

    - [ ] D1 (builder round 1, default): Leave `test_open_seed_writes_the_approved_intent` held by `REAL_PROCESS_TESTS` alone, as `test_spike_runs_only_git_and_sdlc` already is? Going ahead with that unless told otherwise. OPTION: leave it held
      - WHY: an assertion about the test's own mode adds nothing the boundary list doesn't already hold.
      - REASON: spec
    - [ ] D2 (builder round 1, default): The guard matches `sh -c` by either script's file name as a word in the command (alone, or at the end of a path), not by anything narrower. Going ahead with that unless told otherwise. OPTION: match by f
      - WHY: the guard is test-only, so refusing too much costs a visible failure, while refusing too little lets a test pass unmarked.
      - REASON: spec
    - [ ] D3 (builder round 1, finding): The intent says `test_open_seed_writes_the_approved_intent` starts an `sh -c` child that runs `sdlc.py`. It doesn't. Marked, its real processes are `factory._sdlc()`'s `uv run --script sdlc.py …` calls,

