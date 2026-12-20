# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 15290eed-2e1f-44cf-9ba4-143d308f4a92
Task: build

### Call 1

Command:
    ls .sdlc/work/496-deploy-test-sigkill-on-windows && cat .sdlc/work/496-deploy-test-sigkill-on-windows/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - The test stays `portable`, with both cases.

    ## Open questions

    None.

    ## Approach

    In `test_the_deploy_starts_in_a_group_of_its_own`, beside the `killpg` patch, also patch
    `signal.SIGKILL` with `raising=False` (a stand-in value, such as `9`), so the `posix` case reaches
    the recorder on a platform without it. `_kill_group()` imports `signal` inside the function, so
    patching the module's attribute reaches it, and `monkeypatch.undo()` puts it back (removes it on
    Windows). Assert, in the `posix` case, that the recorded signal is that value, so the test still
    says which signal is sent. Prove it can fail on macOS by removing `SIGKILL` from `signal` in a
    throwaway run with the patch left out (`monkeypatch.delattr(signal, "SIGKILL")`), which must raise
    as Windows does; with the patch in, it passes.
    ?? .sdlc/work/496-deploy-test-sigkill-on-windows/
    7e6d92a9 File 2026-12-20-35
    6a4a0745 File 2026-12-20-33
    3fed7f5f Close 492-builder-proves-tests-and-docs

### Call 2

Command:
    grep -n "test_the_deploy_starts_in_a_group_of_its_own" -B5 -A60 tests/test_deploy.py && sed -n 5655,5685p scripts/sdlc.py
Exit: 75
Output:
    496-deploy-test-sigkill-on-windows: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 3

Command:
    grep -n "test_the_deploy_starts_in_a_group_of_its_own" -B5 -A60 tests/test_deploy.py
Exit: 0
Output:
    322-        "tail": {"stdout": ["said before the kill"], "stderr": []},
    323-    }  # fmt: skip
    324-    if name == "nt":
    325-        assert killed == [["taskkill", "/T", "/F", "/PID", "4321"]] and groups == []
    326-    else:
    327-        assert groups == [4321] and killed == []
    328-
    329-
    330-def test_a_refused_push_never_runs_the_deploy(tmp_path, capsys, monkeypatch) -> None:
    331-    """448 R6; 463 R6: the deploy is owed, its one step the deploy command, naming why, beside
    332-    `push_failed`, with no exit or tail: it never ran."""
    333-    remote = tmp_path / "remote.git"
    334-    root = _repo(tmp_path, _script(tmp_path, "") + '[git]\npush = ["close"]\n')
    335-    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(remote))
    336-    _git(root, "remote", "add", "origin", str(remote))
    337-    _git(root, "push", "-q", "origin", "main")
    338-    hook = remote / "hooks" / "pre-receive"
    339-    hook.write_text("#!/bin/sh\necho no >&2\nexit 1\n", encoding="utf-8", newline="\n")
    340-    hook.chmod(0o755)
    341-    _, branch = _shipped(root)

### Call 4

Command:
    grep -n "def _kill_group" -A14 scripts/sdlc.py && sed -n 1,30p tests/test_deploy.py | grep -n import
Exit: 0
Output:
    5655-    if os.name == "nt":
    5656-        with suppress(OSError, subprocess.SubprocessError):
    5657-            subprocess.run(
    5658-                ["taskkill", "/T", "/F", "/PID", str(proc.pid)], capture_output=True,
    5659-                encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
    5660-                timeout=CASE_KILL_GRACE,
    5661-            )  # fmt: skip
    5662-    else:
    9:from __future__ import annotations
    11:import importlib.util
    12:import json
    13:import os
    14:import subprocess
    15:import threading
    16:import time
    17:from pathlib import Path
    19:import intents
    20:import pytest
    26:    spec = importlib.util.spec_from_file_location("sdlc_deploy", ROOT / "scripts" / "sdlc.py")
    27:    mod = importlib.util.module_from_spec(spec)

### Call 5

Command:
    sed -n 5662,5668p scripts/sdlc.py && grep -n "^import signal\|^    import signal" scripts/sdlc.py | head
Exit: 0
Output:
        else:
            import signal

            with suppress(OSError):
                os.killpg(proc.pid, signal.SIGKILL)
        with suppress(OSError):
            proc.kill()

### Call 6

Command:
    uv run --group dev pytest -q "tests/test_deploy.py::test_the_deploy_starts_in_a_group_of_its_own" 2>&1 | tail -8
Exit: 0
Output:
    >               os.killpg(proc.pid, signal.SIGKILL)
                                        ^^^^^^^^^^^^^^
    E               AttributeError: module 'signal' has no attribute 'SIGKILL'. Did you mean: 'SIGILL'?

    scripts/sdlc.py:5666: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_deploy.py::test_the_deploy_starts_in_a_group_of_its_own[posix]
    1 failed, 1 passed in 3.50s

### Call 7

Command:
    uv run --group dev pytest -q "tests/test_deploy.py::test_the_deploy_starts_in_a_group_of_its_own" 2>&1 | tail -3
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.14s

### Call 8

Command:
    uv run --group dev pytest -q "tests/test_deploy.py::test_the_deploy_starts_in_a_group_of_its_own" 2>&1 | grep -E "assert|passed|failed" | tail -4
Exit: 0
Output:
                assert killed == [["taskkill", "/T", "/F", "/PID", "4321"]] and groups == []
    >           assert groups == [(4321, 9)] and killed == []
    E           assert ([(4321, <Sign...SIGTERM: 15>)] == [(4321, 9)]
    1 failed, 1 passed in 0.42s

### Call 9

Command:
    git diff --stat && uv run --group dev ruff format tests/test_deploy.py
Exit: 0
Output:
     tests/test_deploy.py | 7 +++++--
     1 file changed, 5 insertions(+), 2 deletions(-)
    1 file reformatted
    [This command modified 1 file you've previously read: tests/test_deploy.py. Call Read before editing.]

### Call 10

Command:
    git diff
Exit: 0
Output:
         monkeypatch.setattr(sdlc.subprocess, "run", run)
    -    monkeypatch.setattr(sdlc.os, "killpg", lambda pid, sig: groups.append(pid), raising=False)
    +    monkeypatch.setattr(
    +        sdlc.os, "killpg", lambda pid, sig: groups.append((pid, sig)), raising=False
    +    )
    +    import signal
    +
    +    monkeypatch.setattr(signal, "SIGKILL", 9, raising=False)  # 496: Windows has no SIGKILL
         want = sdlc._own_group()
         got = sdlc.closing._run_deploy(tmp_path, "./deploy.sh 1")
         monkeypatch.undo()
    @@ -324,7 +329,7 @@ def test_the_deploy_starts_in_a_group_of_its_own(tmp_path, monkeypatch, name) ->
         if name == "nt":
             assert killed == [["taskkill", "/T", "/F", "/PID", "4321"]] and groups == []
         else:
    -        assert groups == [4321] and killed == []
    +        assert groups == [(4321, 9)] and killed == []


     def test_a_refused_push_never_runs_the_deploy(tmp_path, capsys, monkeypatch) -> None:

### Call 11

Command:
    uv run --group dev pytest -q "tests/test_deploy.py::test_the_deploy_starts_in_a_group_of_its_own"
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.28s

### Call 12

Command:
    uv run --group dev ruff check tests/test_deploy.py && uv run --group dev ruff format --check tests/test_deploy.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted

### Call 13

Command:
    uv run --group dev pytest -q -m portable tests/test_deploy.py
Exit: 0
Output:
    ...................                                                      [100%]
    19 passed, 29 deselected in 0.09s

### Call 14

Command:
    git diff --stat -- scripts/
Exit: 0
Output:
    (Bash completed with no output)

