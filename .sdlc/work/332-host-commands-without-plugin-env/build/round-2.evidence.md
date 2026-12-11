# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 77f6901c-55e4-44a3-9220-d8cc4ed90b34
Task: rework

### Call 1

Command:
    sed -n 984,994p docs/REFERENCE.md; grep -n "def test_the_record_names_the_python" -A25 tests/test_hand_gate.py
Exit: 0
Output:
    279-    fake.write_text("#!/bin/sh\n", encoding="utf-8")
    280-    fake.chmod(0o755)
    281-    monkeypatch.setenv("PATH", os.pathsep.join([str(bin_dir), os.environ["PATH"]]))
    282-    _base_check(repo, "echo ran")
    283-    _write(_folder(repo) / "build" / "round-1.md", "Built slice 1.\n")
    284-    assert factory.cmd_gate(repo, "008") == 0
    285-    assert sdlc.cmd_gate(repo, "008") == 0
    286-    capsys.readouterr()
    287-    shown = factory._placeholders(f"Python: {fake}", repo)
    288-    for record in (_record(repo), (_folder(repo) / "build" / "round-1.gate.md").read_text("utf-8")):
    289-        lines = record.splitlines()
    290-        assert shown in lines, record
    291-        assert lines[lines.index(shown) - 1].startswith("Exit: "), record
    292-
    293-
    294-@pytest.mark.portable
    295-def test_a_path_with_no_python_says_so(tmp_path) -> None:
    296-    """332 R9: with no `python` or `python3` on the check's `PATH`, the line says so."""
    297-    for copy in (sdlc, factory):
    298-        assert copy.python_found({"PATH": str(tmp_path)}) == "none on PATH"

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_hand_gate.py"); t = p.read_text()
    old = '''    """332 R9: each attempt, the factory's and the hand gate's, says after `Exit:` which `python`
        the check's `PATH` finds first, written as the record's other paths are."""
        bin_dir = tmp_path / "fakebin"
        bin_dir.mkdir()
        fake = bin_dir / ("python.exe" if os.name == "nt" else "python")
        fake.write_text("#!/bin/sh\\n", encoding="utf-8")
        fake.chmod(0o755)
        monkeypatch.setenv("PATH", os.pathsep.join([str(bin_dir), os.environ["PATH"]]))
    '''
    new = '''    """332 R9: each attempt, the factory's and the hand gate's, says after `Exit:` which `python`
        the check's `PATH` finds first, written as the record's other paths are: from the environment
        given to the check, so with this process as if started in a plugin environment whose `python`
        is first on `PATH`, the person's, behind it, is the one named."""
        exe = "python.exe" if os.name == "nt" else "python"
        env = tmp_path / "env"
        own = env / ("Scripts" if os.name == "nt" else "bin")
        bin_dir = tmp_path / "fakebin"
        for folder in (own, bin_dir):
            folder.mkdir(parents=True)
            (folder / exe).write_text("#!/bin/sh\\n", encoding="utf-8")
            (folder / exe).chmod(0o755)
        fake = bin_dir / exe
        monkeypatch.setattr(sys, "prefix", str(env))
        monkeypatch.setattr(sys, "base_prefix", str(tmp_path / "base"))
        monkeypatch.setenv("VIRTUAL_ENV", str(env))
        monkeypatch.setenv("PATH", os.pathsep.join([str(own), str(bin_dir), os.environ["PATH"]]))
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)
    anchor = "@pytest.mark.portable\ndef test_a_path_with_no_python_says_so("
    add = '''@pytest.mark.portable
    def test_a_path_with_only_python3_names_it(tmp_path) -> None:
        """332 R9: with no `python` on the check's `PATH`, the first `python3` is the one named."""
        found = tmp_path / ("python3.exe" if os.name == "nt" else "python3")
        found.write_text("#!/bin/sh\\n", encoding="utf-8")
        found.chmod(0o755)
        for copy in (sdlc, factory):
            assert Path(copy.python_found({"PATH": str(tmp_path)})) == found, copy.__name__


    '''
    t = t.replace(anchor, add + anchor, 1)
    p.write_text(t)
    EOF
    sed -i.bak "" /dev/null 2>/dev/null; rm -f tests/test_hand_gate.py.bak
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    cp scripts/sdlc.py /tmp/s332.py && cp plugins/factory/scripts/factory.py /tmp/f332.py && python3 - <<'EOF'
    from pathlib import Path
    for f, old in (("scripts/sdlc.py", "python_found(host_env())"), ("plugins/factory/scripts/factory.py", "python_found(child_env())")):
        p = Path(f); t = p.read_text(); assert t.count(old) == 1
        t = t.replace(old, "python_found(dict(os.environ))")
        t = t.replace(' or shutil.which("python3", path=path)', "")
        p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_hand_gate.py -k "python" 2>&1 | grep -E "^FAILED|passed|failed"; cp /tmp/s332.py scripts/sdlc.py && cp /tmp/f332.py plugins/factory/scripts/factory.py && git diff --stat -- scripts/sdlc.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    FAILED tests/test_hand_gate.py::test_the_record_names_the_python_the_check_finds
    FAILED tests/test_hand_gate.py::test_a_path_with_only_python3_names_it - Asse...
    2 failed, 1 passed, 79 deselected in 0.62s
     plugins/factory/scripts/factory.py | 70 +++++++++++++++++++++++++++++++----
     scripts/sdlc.py                    | 75 +++++++++++++++++++++++++++++++++++---
     2 files changed, 132 insertions(+), 13 deletions(-)

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md"); t = p.read_text()
    old = """`## Attempt <k>` section each with its `Verdict:`, `Command:`, `Build:`, `Exit:`, `Seconds:` and
    `Tree:` lines"""
    new = """`## Attempt <k>` section each with its `Verdict:`, `Command:`, `Build:`, `Exit:`, `Python:`,
    `Seconds:`, `Waited:` and `Tree:` lines"""
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))
    EOF
    uv run --group dev ruff format tests/test_hand_gate.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file left unchanged

### Call 5

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py tests/test_nothing_local.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 80%]
    ..................                                                       [100%]
    90 passed in 28.06s

### Call 6

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    402 files already formatted

