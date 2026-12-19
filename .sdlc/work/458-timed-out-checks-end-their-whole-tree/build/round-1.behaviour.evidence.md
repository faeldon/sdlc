# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d3646972-7e43-4e7e-b20d-d30c75342ccc
Task: review

### Call 1

Command:
    cd .sdlc/work/458-timed-out-checks-end-their-whole-tree && ls -R . | head -50 && cat intent.md && cat checks.md 2>/dev/null; cat build/round-1.gate.md 2>/dev/null | head -30
Exit: 0
Output:
    Seconds: 368.6
    Waited: 15.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/458-timed-out-checks-end-their-whole-tree && git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || git merge-base HEAD main) | tail -15; grep -n "_kill_group\|start_new_session\|_run_group" plugins/factory/scripts/factory.py scripts/sdlc.py | head -40
Exit: 0
Output:
     tests/test_machine.py              | 22 +++++----
     tests/test_suite_shape.py          | 14 ++++++
     tests/test_windows.py              | 23 +++++++++
     12 files changed, 304 insertions(+), 46 deletions(-)
    plugins/factory/scripts/factory.py:7524:def _kill_group(proc: subprocess.Popen) -> tuple | None:
    plugins/factory/scripts/factory.py:7556:    `_kill_group()` can end everything it starts: a new session on POSIX, a new process group on
    plugins/factory/scripts/factory.py:7560:    return {"start_new_session": True}
    plugins/factory/scripts/factory.py:7566:    (`_kill_group()`), not only the `sh` (458), and the exception raised on, a timeout carrying the
    plugins/factory/scripts/factory.py:7572:        read = _kill_group(proc)
    plugins/factory/scripts/factory.py:7577:        _kill_group(proc)
    plugins/factory/scripts/factory.py:14238:        else {"start_new_session": True}
    scripts/sdlc.py:5545:def _kill_group(proc: subprocess.Popen) -> tuple | None:
    scripts/sdlc.py:5580:    `_kill_group()` can end everything it starts: a new session on POSIX, a new process group on
    scripts/sdlc.py:5584:    return {"start_new_session": True}
    scripts/sdlc.py:5590:    (`_kill_group()`), not only the `sh` (458), and the exception raised on, a timeout carrying the
    scripts/sdlc.py:5596:        read = _kill_group(proc)
    scripts/sdlc.py:5601:        _kill_group(proc)
    scripts/sdlc.py:5608:    that a timeout kills whole (`_kill_group()`) after `CASE_SCOPE_TIMEOUT`, and read what it
    scripts/sdlc.py:5628:        _kill_group(proc)
    scripts/sdlc.py:5633:        _kill_group(proc)

### Call 3

Command:
    git diff $(git merge-base HEAD main) --stat -- tests | head -0; git diff $(git merge-base HEAD main) -U0 -- tests | grep '^+def test' 
Exit: 0
Output:
    head: illegal line count -- 0
    +def test_accept_timing_out_ends_its_whole_tree(repo: Path, capsys, monkeypatch) -> None:
    +def test_a_timed_out_check_ends_its_whole_tree(tmp_path, capfd, monkeypatch, capture) -> None:
    +def test_a_timed_out_gate_records_its_tail_and_frees_its_slots(tmp_path, capsys, monkeypatch):
    +def test_a_ctrl_c_ends_the_whole_tree(tmp_path) -> None:
    +def test_a_timed_out_setup_ends_its_whole_tree(tmp_path, monkeypatch) -> None:
    +def test_a_timed_out_hand_gate_ends_its_whole_tree(repo, capsys, monkeypatch) -> None:
    +def test_a_tests_own_undo_keeps_the_memory_reading_off(monkeypatch) -> None:
    +def test_the_factory_s_group_kill_is_sdlc_s() -> None:

### Call 4

Command:
    uv run --group dev pytest -q -n 2 tests/test_acceptance.py tests/test_factory_gate.py tests/test_factory_seed.py tests/test_hand_gate.py tests/test_machine.py tests/test_suite_shape.py tests/test_windows.py -k "ends_its_whole_tree or ctrl_c or records_its_tail or own_undo or group_kill or measuring_never" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...........                                                              [100%]
    11 passed in 4.08s

### Call 5

Command:
    cat > /tmp/e2e458.py <<'EOF'
    import importlib.util, sys, os, subprocess, time
    spec = importlib.util.spec_from_file_location("sdlc", "scripts/sdlc.py")
    m = importlib.util.module_from_spec(spec); sys.modules["sdlc"]=m; spec.loader.exec_module(m)
    cmd = "sleep 301 & sleep 301"
    try:
        m._run_group(m._sh(cmd), timeout=1) if hasattr(m,"_run_group") else None
    except subprocess.TimeoutExpired:
        print("timeout raised")
    time.sleep(1)
    print(subprocess.run(["pgrep","-f","sleep 301"],capture_output=True,text=True).stdout or "none left")
    EOF
    sed -n 5560,5605p scripts/sdlc.py | grep -n "^def"
Exit: 0
Output:
    19:def _own_group() -> dict:
    28:def _communicate_whole(proc: subprocess.Popen, timeout: float) -> tuple:
    46:def _host_scope(tree: Path, checkout: Path, merge_base: str, command: str) -> dict:

### Call 6

Command:
    cat > /tmp/e2e458.py <<'EOF'
    import importlib.util, sys, subprocess, time
    spec = importlib.util.spec_from_file_location("sdlc", "scripts/sdlc.py")
    m = importlib.util.module_from_spec(spec); sys.modules["sdlc"]=m; spec.loader.exec_module(m)
    p = subprocess.Popen(m._sh("sleep 301 & sleep 301"), **m._own_group())
    try:
        m._communicate_whole(p, 1)
    except subprocess.TimeoutExpired:
        print("timeout raised")
    time.sleep(1)
    print(subprocess.run(["pgrep","-f","sleep 301"],capture_output=True,text=True).stdout or "none left")
    EOF
    python3 /tmp/e2e458.py
Exit: 1
Output:
    Traceback (most recent call last):
      File "/tmp/e2e458.py", line 3, in <module>
        m = importlib.util.module_from_spec(spec); sys.modules["sdlc"]=m; spec.loader.exec_module(m)
      File "<frozen importlib._bootstrap_external>", line 850, in exec_module
      File "<frozen importlib._bootstrap>", line 228, in _call_with_frames_removed
      File "scripts/sdlc.py", line 65, in <module>
        import tomllib
    ModuleNotFoundError: No module named 'tomllib'

### Call 7

Command:
    uv run --group dev python /tmp/e2e458.py
Exit: 0
Output:
    timeout raised
    none left

