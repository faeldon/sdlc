# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 06cdcbde-31bd-4503-8d1d-eceeb7a451ad
Task: land-review

### Call 1

Command:
    ls .sdlc/work/324-test-gaps-gate-popen .sdlc/work/324-test-gaps-gate-popen/build .sdlc/work/324-test-gaps-gate-popen/reviews/* && git status --short && git log --oneline 4aad122a2df72e29c53f6cd134bc5e0bfc9ea3f5..HEAD && git diff --stat 4aad122a2df72e29c53f6cd134bc5e0bfc9ea3f5...HEAD
Exit: 0
Output:
     .sdlc/work/324-test-gaps-gate-popen/findings.md    |  28 ++
     .sdlc/work/324-test-gaps-gate-popen/intent.md      |  71 +++++
     .../reviews/round-1/behaviour.md                   |  39 +++
     .../reviews/round-1/code.md                        |  22 ++
     .../reviews/round-1/docs.md                        |  13 +
     .../runs/approver.sessions                         |   1 +
     .../324-test-gaps-gate-popen/runs/builder.sessions |   1 +
     .../work/324-test-gaps-gate-popen/runs/costs.jsonl |   7 +
     .../324-test-gaps-gate-popen/runs/land-resolution  |   2 +
     .../324-test-gaps-gate-popen/runs/land-resolved    |   2 +
     .../324-test-gaps-gate-popen/runs/land-step.md     |   6 +
     .../324-test-gaps-gate-popen/runs/land-times.jsonl |   7 +
     .../runs/resolver.sessions                         |   2 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .sdlc/work/324-test-gaps-gate-popen/runs/step.md   |   6 +
     tests/test_land.py                                 |  25 ++
     tests/test_windows.py                              |  43 ++-
     30 files changed, 1495 insertions(+), 7 deletions(-)

### Call 2

Command:
    git diff 4aad122a2df72e29c53f6cd134bc5e0bfc9ea3f5...HEAD -- tests
Exit: 0
Output:
         assert bad == [], f"{script.name}: shell= at {bad}"


    +def test_a_popen_breaking_a_rule_is_caught() -> None:
    +    """Seed 2026-12-08-21: the encoding and `shell=` scans read `subprocess.Popen` as they read
    +    `subprocess.run`, so a new `Popen` in text mode with no encoding, or with `shell=`, fails."""
    +    source = (
    +        "subprocess.Popen(argv, text=True)\n"
    +        'subprocess.Popen(argv, text=True, encoding="utf-8")\n'
    +        "subprocess.Popen(argv, stdout=out_f)\n"
    +        'subprocess.Popen("echo hi", shell=True)\n'
    +        "Popen(argv, universal_newlines=True)\n"
    +    )
    +    assert _unencoded_text_calls(source) == [1, 5]
    +    assert _shell_calls(source) == [4]
    +
    +
     def _unlf_writes(source: Path | str) -> list[int]:
         """The lines of each text write that names no `newline=`: a `write_text`, or an `open` in a
         text mode that writes (`w`, `a`, `x` or `+`, no `b`), builtin or `Path.open`. `os.open` takes

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write tests/test_land.py::test_an_unvouched_pass_is_not_passed
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 14.50s

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_windows.py -m portable -k "popen or encoding or shell_true"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 59%]
    ..................................................                       [100%]
    122 passed, 38 deselected in 1.94s

### Call 5

Command:
    grep -n -B4 -A4 "_unvouched_refusal(" plugins/factory/scripts/factory.py; grep -rn "Popen(" scripts plugins/factory/scripts .sdlc/round-tests.py; grep -n "pytestmark\|^SCRIPTS" -A3 tests/test_windows.py
Exit: 0
Output:
    21-
    22-REPO = Path(__file__).resolve().parents[1]
    23-SDLC_PY = REPO / "scripts" / "sdlc.py"
    24:SCRIPTS = [
    25-    SDLC_PY,
    26-    REPO / "scripts" / "retro.py",
    27-    REPO / "scripts" / "closing.py",
    --
    312:    every one when the module's `pytestmark` names it."""
    313-    marked = any(
    314-        isinstance(node, ast.Assign)
    315:        and any(isinstance(t, ast.Name) and t.id == "pytestmark" for t in node.targets)
    316-        and "portable" in ast.unparse(node.value)
    317-        for node in tree.body
    318-    )
    --
    387:    assert _unencoded("pytestmark = pytest.mark.portable\ndef test_c(p):\n    p.read_text()\n") == [
    388-        3
    389-    ]
    390-

### Call 6

Command:
    S=$(mktemp -d) && git archive HEAD | tar -x -C "$S" && python3 -I - "$S" <<'EOF'
    import sys, pathlib
    p = pathlib.Path(sys.argv[1]) / "plugins/factory/scripts/factory.py"
    s = p.read_text(encoding="utf-8")
    old = '''        path = (land_build_path if build else land_gate_path)(folder, n)
            if why := _unvouched_refusal(root, folder, path):'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, '''        path = (land_build_path if build else land_gate_path)(folder, n)
            if why := None:'''), encoding="utf-8", newline="\n")
    EOF
    cd "$S" && uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write
Exit: 1
Output:
            _git(root, "add", "elsewhere.txt")
            _git(root, "commit", "-q", "-m", "main moves on")
            out = _stack(root, tree, capsys)
            assert (out["state"], out["round"]) == ("stacked", 1), out
            record = factory.land_gate_path(_folder(tree), 1)
            _forge(record, "GATE", factory.landed_build(tree))
            forged = record.read_bytes()
            code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
            assert code == 1, out
            assert "build/land-1.gate.md isn't a record the script wrote" in out["refusals"][0], out
    >       assert not marker.exists(), "the check never ran"
    E       AssertionError: the check never ran
    E       assert not True
    E        +  where True = exists()
    E        +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-4050/test_gate_land_refuses_a_landi0/ran').exists

    tests/test_land.py:2314: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write
    1 failed in 2.42s

## Run 2

Session: 21667b12-4424-47e2-9e28-768242ba955d
Task: land-mend

### Call 1

Command:
    ls -R .sdlc/work/324-test-gaps-gate-popen; git status --short; git log --oneline -3; git diff --stat 4aad122a2df72e29c53f6cd134bc5e0bfc9ea3f5...HEAD
Exit: 0
Output:
     .sdlc/work/324-test-gaps-gate-popen/findings.md    |  28 ++
     .sdlc/work/324-test-gaps-gate-popen/intent.md      |  71 +++++
     .../reviews/round-1/behaviour.md                   |  39 +++
     .../reviews/round-1/code.md                        |  22 ++
     .../reviews/round-1/docs.md                        |  13 +
     .../runs/approver.sessions                         |   1 +
     .../324-test-gaps-gate-popen/runs/builder.sessions |   1 +
     .../work/324-test-gaps-gate-popen/runs/costs.jsonl |   7 +
     .../324-test-gaps-gate-popen/runs/land-resolution  |   2 +
     .../324-test-gaps-gate-popen/runs/land-resolved    |   2 +
     .../324-test-gaps-gate-popen/runs/land-step.md     |   6 +
     .../324-test-gaps-gate-popen/runs/land-times.jsonl |   7 +
     .../runs/resolver.sessions                         |   2 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .sdlc/work/324-test-gaps-gate-popen/runs/step.md   |   6 +
     tests/test_land.py                                 |  25 ++
     tests/test_windows.py                              |  43 ++-
     30 files changed, 1495 insertions(+), 7 deletions(-)

### Call 2

Command:
    git diff 4aad122a2df72e29c53f6cd134bc5e0bfc9ea3f5...HEAD -- tests
Exit: 0
Output:
         assert bad == [], f"{script.name}: shell= at {bad}"


    +def test_a_popen_breaking_a_rule_is_caught() -> None:
    +    """Seed 2026-12-08-21: the encoding and `shell=` scans read `subprocess.Popen` as they read
    +    `subprocess.run`, so a new `Popen` in text mode with no encoding, or with `shell=`, fails."""
    +    source = (
    +        "subprocess.Popen(argv, text=True)\n"
    +        'subprocess.Popen(argv, text=True, encoding="utf-8")\n'
    +        "subprocess.Popen(argv, stdout=out_f)\n"
    +        'subprocess.Popen("echo hi", shell=True)\n'
    +        "Popen(argv, universal_newlines=True)\n"
    +    )
    +    assert _unencoded_text_calls(source) == [1, 5]
    +    assert _shell_calls(source) == [4]
    +
    +
     def _unlf_writes(source: Path | str) -> list[int]:
         """The lines of each text write that names no `newline=`: a `write_text`, or an `open` in a
         text mode that writes (`w`, `a`, `x` or `+`, no `b`), builtin or `Path.open`. `os.open` takes

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write tests/test_land.py::test_an_unvouched_pass_is_not_passed
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 2.69s

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_windows.py -m portable -k "popen or encoding or shell_true"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 59%]
    ..................................................                       [100%]
    122 passed, 38 deselected in 1.95s

### Call 5

Command:
    D=$(mktemp -d) && cat > "$D/mutate.sh" <<'OUTER'
    set -e -o pipefail
    S=$(mktemp -d)
    git archive HEAD | tar -x -C "$S"
    python3 -I - "$S" <<'EOF'
    import sys, pathlib
    p = pathlib.Path(sys.argv[1]) / "plugins/factory/scripts/factory.py"
    s = p.read_text(encoding="utf-8")
    old = '''        path = (land_build_path if build else land_gate_path)(folder, n)
            if why := _unvouched_refusal(root, folder, path):'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, '''        path = (land_build_path if build else land_gate_path)(folder, n)
            if why := None:'''), encoding="utf-8", newline="\n")
    EOF
    echo "mutated: early landing refusal removed"
    cd "$S"
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write
    OUTER
    echo "$D/mutate.sh"
Exit: 0
Output:
    <tmp>/tmp.JHKyKvs4Hb/mutate.sh

### Call 6

Command:
    bash <tmp>/tmp.JHKyKvs4Hb/mutate.sh
Exit: 1
Output:
            _git(root, "add", "elsewhere.txt")
            _git(root, "commit", "-q", "-m", "main moves on")
            out = _stack(root, tree, capsys)
            assert (out["state"], out["round"]) == ("stacked", 1), out
            record = factory.land_gate_path(_folder(tree), 1)
            _forge(record, "GATE", factory.landed_build(tree))
            forged = record.read_bytes()
            code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
            assert code == 1, out
            assert "build/land-1.gate.md isn't a record the script wrote" in out["refusals"][0], out
    >       assert not marker.exists(), "the check never ran"
    E       AssertionError: the check never ran
    E       assert not True
    E        +  where True = exists()
    E        +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-4052/test_gate_land_refuses_a_landi0/ran').exists

    tests/test_land.py:2314: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write
    1 failed in 2.40s

