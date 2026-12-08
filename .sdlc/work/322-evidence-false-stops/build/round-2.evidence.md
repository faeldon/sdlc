# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 68acb6f4-ca56-4a3c-920d-c5c81bf8cb0a
Task: rework

### Call 1

Command:
    grep -n "in printed" -B3 -A10 plugins/factory/scripts/evidence.py
Exit: 0
Output:
    779-            found = _expected_run(_home_calls(calls, own), rest, folder.name)
    780-            if found[0] is not None or found[1] is not None:
    781-                key, (call, part, flip) = rest, found
    782:        if call is None and part is None and _command_key(f"$ {command}") in printed:
    783-            continue
    784-        citing += 1
    785-        shown = " ".join(command.split())
    786-        if (
    787-            call is None
    788-            and part is None
    789-            and (why := _refused_why(refusals, key, rest, folder.name))
    790-        ):
    791-            problems.append(f"{where}: `{shown}`: {CITED_REFUSED} ({why}): run it again in a "
    792-                            "response of its own, with no other call beside it")  # fmt: skip

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_evidence_record.py"); t = p.read_text()
    old = '''        for other in (factory.evidence.CITED_NEVER_RAN, factory.evidence.CITED_NO_EXIT):
                assert other not in problem, problem
    '''
    new = old + '''    # Round 1, code: a call printing the citation's `$ ` line never hides a refusal-only one.
        both = f"Built.\\n\\n## Evidence\\n\\n$ {PYTEST}\\n$ ./check.sh\\n"
        printed = _stream(
            ("cat build/round-0.md", f"## Evidence\\n\\n$ {PYTEST}", False),
            ("./check.sh", "ok", False),
            (PYTEST, NO_VERDICT, True),
        )
        found, _ = _streamed(tmp_path, both, printed)
        assert len(found) == 1 and factory.evidence.CITED_REFUSED in found[0], found
        assert f"`{PYTEST}`" in found[0], found
    '''
    assert t.count(old) == 1; t = t.replace(old, new)
    old = '''    assert _tree_runs(tmp_path, PYTEST, calls) == [
            f"build/round-1.md: `{PYTEST}`: its last run exited 1"
        ], "a bare citation by its latest run anywhere"
    '''
    new = old + '''    # Round 1, test: a move only home brings the session back.
        back = [_call(trip, 0), _call(f"cd {tree} && ls", 0), _call(PYTEST, 0)]
        assert _tree_runs(tmp_path, home, back) == [], "a cd home after a trip"
        # Round 1, test: refused calls are skipped, a refused trip moving nothing.
        refused = [_call(PYTEST, 0), _call(PYTEST, None, why=NO_VERDICT),
                   _call(trip, None, why=NO_VERDICT)]  # fmt: skip
        assert _tree_runs(tmp_path, home, refused) == [], "refusals left out of the walk"
        after = [_call(trip, None, why=NO_VERDICT), _call(PYTEST, 0)]
        assert _tree_runs(tmp_path, home, after) == [], "a refused trip never left home"
        # Round 1, test: R3 for a citation led by a `cd` home.
        found = _tree_runs(tmp_path, home, [_call(PYTEST, None, why=NO_VERDICT)])
        assert len(found) == 1 and factory.evidence.CITED_REFUSED in found[0], found
        assert factory.evidence.CITED_NEVER_RAN not in found[0], found
    '''
    assert t.count(old) == 1; t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "only_refused or trip_elsewhere" 2>&1 | tail -6
Exit: 0
Output:
    E        +  where 0 = len([])

    tests/test_evidence_record.py:1355: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_citation_only_refused_says_to_rerun_it_alone
    1 failed, 1 passed, 51 deselected in 4.10s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .....................................................                    [100%]
    53 passed in 30.39s

### Call 4

Command:
    cp plugins/factory/scripts/evidence.py /tmp/ev322.bak && python3 - <<'EOF'
    import subprocess, shutil
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py"); orig = p.read_text()
    mutants = {
     "move home never brings back": ("        elif moves:\n            at_home = all(moves)", "        elif moves and not all(moves):\n            at_home = False"),
     "recorded to _home_calls": ("_home_calls(calls, own)", "_home_calls(recorded, own)"),
     "no rest lookup": ("    for cited in (key, rest):", "    for cited in (key,):"),
    }
    try:
        for name, (o, n) in mutants.items():
            assert orig.count(o) == 1, name
            p.write_text(orig.replace(o, n))
            r = subprocess.run(["uv", "run", "--group", "dev", "pytest", "-q", "tests/test_evidence_record.py", "-k", "trip_elsewhere or only_refused"], capture_output=True, text=True)
            print(name, "->", r.stdout.strip().splitlines()[-1])
    finally:
        p.write_text(orig)
    EOF
    cmp plugins/factory/scripts/evidence.py /tmp/ev322.bak && echo restored
Exit: 0
Output:
    move home never brings back -> 1 failed, 1 passed, 51 deselected in 3.21s
    recorded to _home_calls -> 1 failed, 1 passed, 51 deselected in 3.33s
    no rest lookup -> 1 failed, 1 passed, 51 deselected in 3.82s
    restored

### Call 5

Command:
    uv run --group dev ruff format --check . && uv run --group dev ruff check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    393 files already formatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 6

Command:
    uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 21%]
    ........................................................................ [ 43%]
    ........................................................................ [ 65%]
    ........................................................................ [ 87%]
    .........................................                                [100%]
    329 passed in 41.23s

