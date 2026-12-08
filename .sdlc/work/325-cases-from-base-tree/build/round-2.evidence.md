# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0be05c07-603a-4185-be65-163f4c94d622
Task: rework

### Call 1

Command:
    grep -n "def _kill_group" -A 30 scripts/sdlc.py; grep -n "proc.communicate(timeout=CASE_SCOPE_TIMEOUT)" -B2 -A4 scripts/sdlc.py; grep -n "change's checkout, so code" -B4 -A4 scripts/sdlc.py
Exit: 0
Output:
    4525-def _host_scope(tree: Path, checkout: Path, merge_base: str, command: str) -> dict:
    4526-    """Run a host's `scope` once, from the base branch's `tree` (`_base_tree()`, 325 R1),
    4527-    `{base}` the merge base and `{checkout}` the change's checkout, in a process group of its own
    4528-    that a timeout kills whole (`_kill_group()`) after `CASE_SCOPE_TIMEOUT`, and read what it
    4548-        return unread(f"didn't run: {e}")
    4549-    try:
    4550:        stdout, stderr = proc.communicate(timeout=CASE_SCOPE_TIMEOUT)
    4551-    except subprocess.TimeoutExpired:
    4552-        _kill_group(proc)
    4553-        return unread(f"timed out after {CASE_SCOPE_TIMEOUT}s")
    4554-    if proc.returncode != 0:
    10540-# is here: new, ship and close keep asking, and so does accept, which runs a change's own checks.
    10541-# A state cache in the git common dir, in no checkout, is not a write here: `status` and
    10542-# `preflight` keep the base's CI reading in `CI_CACHE`. One host command runs under them:
    10543-# `preflight` runs a host's `[cases] scope` (313), offline and free by the host's contract, from
    10544:# the change's checkout, so code the change can edit runs with no prompt; its paid `run` runs only
    10545-# in `run-cases`, which keeps asking.
    10546-READ_ONLY = (
    10547-    "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
    10548-    "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    old = '''  system's temp folder for that one run and removed after it, with nothing installed in it: a
      runner uses only what is on `PATH`, and reaches the change through `{checkout}`, as
      `git -C {checkout} diff --name-only {base}`.'''
    new = '''  system's temp folder for that one run and removed after it, with nothing installed in it: a
      runner uses only what is on `PATH`, and reaches the change through `{checkout}`: its diff is
      `git -C {checkout} diff --name-only {base}` together with the untracked files,
      `git -C {checkout} ls-files --others --exclude-standard`, since `scope` runs before the change
      is committed.'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    grep -n "^def test_the_base_tree_is_removed_after" -A 16 tests/test_host_cases.py; grep -n "^def test_a_host_run_removes_its_tree_too" -A 8 tests/test_host_cases.py; grep -n "def _state" -A 4 tests/test_host_cases.py
Exit: 0
Output:
    427-
    428-        monkeypatch.setattr(sdlc, "_sh", refuse)
    429-    for k, v in OUTCOMES.get(outcome, {}).items():
    430-        monkeypatch.setenv(k, v)
    431-    report = _report(h)
    432-    assert ("unread" in report) is (outcome not in ("success", "writes into its cwd")), report
    441:def test_a_host_run_removes_its_tree_too(tmp_path, monkeypatch, capsys) -> None:
    442-    """R5: `run-cases` makes one tree for the scope and one for the run, and removes both."""
    443-    h = _host(tmp_path, monkeypatch)
    444-    made = _spy_trees(monkeypatch)
    445-    before = _state(h)
    446-    monkeypatch.setenv("FAKE_WRITE", "left.txt")
    447-    code, out = _run(h, capsys, monkeypatch, "Skill evals: ran, 2 of 2\n")
    448-    assert code == 0 and out["passed"] is True
    449-    assert len(made) == 2 and not any(t.exists() for t in made)
    380:def _state(h: Host) -> list[str]:
    381-    return [
    382-        _git(h.root, "worktree", "list", "--porcelain"),
    383-        _git(h.root, "status", "--porcelain"),
    384-        _git(h.tree, "status", "--porcelain"),

### Call 3

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_host_cases.py")
    s = p.read_text()
    def rep(old, new, n=1):
        global s
        assert s.count(old) == n, (s.count(old), old[:70])
        s = s.replace(old, new)
    rep('''def _state(h: Host) -> list[str]:
    ''', '''def _stage(h: Host) -> None:
        """A file staged in the main checkout, so a base tree read into its real index would show."""
        (h.root / "staged.txt").write_text("staged\\n", encoding="utf-8")
        _git(h.root, "add", "staged.txt")
        assert "A  staged.txt" in _git(h.root, "status", "--porcelain")


    def _state(h: Host) -> list[str]:
    ''')
    rep('''    h = _host(tmp_path, monkeypatch)
        made = _spy_trees(monkeypatch)
        before = _state(h)
        monkeypatch.setattr(sdlc, "CASE_SCOPE_TIMEOUT", 0.5)
    ''', '''    h = _host(tmp_path, monkeypatch)
        made = _spy_trees(monkeypatch)
        _stage(h)
        before = _state(h)
        if outcome == "timeout":
            monkeypatch.setattr(sdlc, "CASE_SCOPE_TIMEOUT", 0.5)
    ''')
    rep('''    made = _spy_trees(monkeypatch)
        before = _state(h)
        monkeypatch.setenv("FAKE_WRITE", "left.txt")''', '''    made = _spy_trees(monkeypatch)
        _stage(h)
        before = _state(h)
        monkeypatch.setenv("FAKE_WRITE", "left.txt")''')
    rep('''    monkeypatch.setenv("FAKE_SCOPE_SLEEP", "30")
        monkeypatch.setattr(sdlc, "CASE_SCOPE_TIMEOUT", 0.5)''', '''    monkeypatch.setenv("FAKE_SCOPE_SLEEP", "30")
        monkeypatch.setattr(sdlc, "CASE_SCOPE_TIMEOUT", 3)''')
    # Windows test: give the fake Proc pipe objects that must never be closed.
    rep('''    class Proc:
            pid = 4321
            returncode = None
            stdout = stderr = None

            def __init__(self, argv, **kw):
                started.append(kw)
    ''', '''    closed: list[str] = []

        class Pipe:
            def __init__(self, name):
                self.name = name

            def close(self):
                closed.append(self.name)

        class Proc:
            pid = 4321
            returncode = None

            def __init__(self, argv, **kw):
                started.append(kw)
                self.stdout, self.stderr = Pipe("stdout"), Pipe("stderr")
    ''')
    rep('''    assert waits == [sdlc.CASE_SCOPE_TIMEOUT, sdlc.CASE_KILL_GRACE]
    ''', '''    assert waits == [sdlc.CASE_SCOPE_TIMEOUT, sdlc.CASE_KILL_GRACE]
        # A pipe a reader thread holds would block its close until the holder exits: never closed.
        assert closed == []


    @pytest.mark.portable
    def test_an_interrupted_scope_is_killed_with_its_group(tmp_path, monkeypatch) -> None:
        """R8: a scope in a session of its own never sees a Ctrl-C, so an interrupt while it runs
        kills its group, as `subprocess.run` would kill its child, and is raised on."""
        killed: list[object] = []

        class Proc:
            pid = 4321
            returncode = None
            stdout = stderr = None

            def __init__(self, argv, **kw):
                pass

            def communicate(self, timeout=None):
                raise KeyboardInterrupt

        monkeypatch.setattr(sdlc, "_sh", lambda command: ["sh", "-c", command])
        monkeypatch.setattr(sdlc.subprocess, "Popen", Proc)
        monkeypatch.setattr(sdlc, "_kill_group", killed.append)
        with pytest.raises(KeyboardInterrupt):
            sdlc._host_scope(tmp_path, tmp_path, "abc123", "./cases scope {base} {checkout}")
        assert len(killed) == 1 and isinstance(killed[0], Proc)
    ''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_host_cases.py scripts/sdlc.py && uv run --group dev ruff check tests/test_host_cases.py scripts/sdlc.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    [This command modified 1 file you've previously read: tests/test_host_cases.py. Call Read before editing.]

### Call 4

Command:
    cp scripts/sdlc.py /tmp/325-sdlc.py.bak && python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    s = s.replace('''        if os.name == "nt":
                return
            for pipe''', '''        for pipe''')
    s = s.replace('''    except BaseException:
            # In a session''', '''    except ZeroDivisionError:
            # In a session''')
    s = s.replace('''env = {"GIT_INDEX_FILE": str(tmp / "index"), "GIT_LFS_SKIP_SMUDGE": "1"}''', '''env = {"GIT_LFS_SKIP_SMUDGE": "1"}''')
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_host_cases.py -q -n auto -k "windows or interrupted or removed_after or removes_its_tree" 2>&1 | grep -E "FAILED|passed|failed"; cp /tmp/325-sdlc.py.bak scripts/sdlc.py && git diff --stat scripts/sdlc.py
Exit: 0
Output:
            assert code == 0 and out["passed"] is True
    FAILED tests/test_host_cases.py::test_an_interrupted_scope_is_killed_with_its_group
    FAILED tests/test_host_cases.py::test_a_timed_out_scope_on_windows_kills_the_tree
    FAILED tests/test_host_cases.py::test_the_base_tree_is_removed_after[oserror]
    FAILED tests/test_host_cases.py::test_the_base_tree_is_removed_after[writes into its cwd]
    FAILED tests/test_host_cases.py::test_the_base_tree_is_removed_after[not json]
    FAILED tests/test_host_cases.py::test_the_base_tree_is_removed_after[success]
    FAILED tests/test_host_cases.py::test_the_base_tree_is_removed_after[exit] - ...
    FAILED tests/test_host_cases.py::test_a_host_run_removes_its_tree_too - Asser...
    FAILED tests/test_host_cases.py::test_the_base_tree_is_removed_after[timeout]
    9 failed in 3.25s
     scripts/sdlc.py | 220 ++++++++++++++++++++++++++++++++++++++------------------
     1 file changed, 152 insertions(+), 68 deletions(-)

### Call 5

Command:
    grep -c "except BaseException" scripts/sdlc.py && uv run --group dev pytest tests/test_host_cases.py -q -n auto
Exit: 0
Output:
    3
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ....................................................................     [100%]
    68 passed in 7.49s

### Call 6

Command:
    uv run --group dev pytest tests/test_windows.py tests/test_host_cases.py -q -m portable -n auto
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 30%]
    ........................................................................ [ 60%]
    ........................................................................ [ 90%]
    ........................                                                 [100%]
    240 passed in 3.58s

### Call 7

Command:
    uv run --group dev ruff check scripts/sdlc.py tests/test_host_cases.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_host_cases.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

