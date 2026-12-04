# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1ac839fc-0e6a-4a37-b5e1-51ad6da24911
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' scripts/sdlc.py
Exit: 0
Output:
    9052:<<<<<<< HEAD
    9054:=======
    9057:>>>>>>> b450cf5 (A stopped factory change shipped by hand shows its assumed decisions)
    9083:<<<<<<< HEAD
    9085:=======
    9090:>>>>>>> b450cf5 (A stopped factory change shipped by hand shows its assumed decisions)
    9152:<<<<<<< HEAD
    9157:=======
    9162:>>>>>>> b450cf5 (A stopped factory change shipped by hand shows its assumed decisions)
    9180:<<<<<<< HEAD
    9182:=======
    9184:>>>>>>> b450cf5 (A stopped factory change shipped by hand shows its assumed decisions)

### Call 2

Command:
    python3 - <<'E'
    p='scripts/sdlc.py'
    s=open(p).read()
    def r(a,b):
        global s
        assert a in s; s=s.replace(a,b,1)
    r('''<<<<<<< HEAD
        rounds: dict | None = None,
    =======
        assumed: list[str] | None = None,
        changed: list[str] | None = None,
    >>>>>>> b450cf5 (A stopped factory change shipped by hand shows its assumed decisions)
    ''','''    rounds: dict | None = None,
        assumed: list[str] | None = None,
        changed: list[str] | None = None,
    ''')
    r('''<<<<<<< HEAD
        lead, options, commits = _question_head(findings or [], rounds)
    =======
        stray''','''    stray''')
    r('''    lead, options, commits = _question_head(findings or [])
    >>>>>>> b450cf5 (A stopped factory change shipped by hand shows its assumed decisions)
    ''','''    lead, options, commits = _question_head(findings or [], rounds)
    ''')
    r('''<<<<<<< HEAD
        what its diff touches, CI on the base's tip (`base_ci()`) and the review rounds in its ship
        marker (`review_rounds_of()`), which the script reads itself so the skill can't leave a
        sensitive path, a red base, a recommended fix or a round out. Writes no artifact, only the CI
        cache."""
    =======
        what its diff touches, CI on the base's tip (`base_ci()`) and a factory run's open defaults
        (`factory_records.open_ledger()`), which the script reads itself so the skill can't leave a
        sensitive path, a red base, a recommended fix or an assumed decision out; `changed` names the
        defaults the person changed. Writes no artifact, only the CI cache."""
    >>>>>>> b450cf5 (A stopped factory change shipped by hand shows its assumed decisions)
    ''','''    what its diff touches, CI on the base's tip (`base_ci()`), the review rounds in its ship
        marker (`review_rounds_of()`) and a factory run's open defaults
        (`factory_records.open_ledger()`), which the script reads itself so the skill can't leave a
        sensitive path, a red base, a recommended fix, a round or an assumed decision out; `changed`
        names the defaults the person changed. Writes no artifact, only the CI cache."""
    ''')
    r('''<<<<<<< HEAD
            question_rounds(review_rounds_of(root, path.name), found["entries"]),
    =======
            [d["id"] for d in factory_records.open_ledger(path)["assumed"]], changed,
    >>>>>>> b450cf5 (A stopped factory change shipped by hand shows its assumed decisions)
    ''','''        question_rounds(review_rounds_of(root, path.name), found["entries"]),
            [d["id"] for d in factory_records.open_ledger(path)["assumed"]], changed,
    ''')
    open(p,'w').write(s)
    E
    grep -c '^<<<<<<<\|^>>>>>>>' scripts/sdlc.py; grep -n 'ship_question(' tests/*.py | head -3; uv run --group dev pytest -q -x -k "ship_question or question" tests/test_sdlc.py 2>&1 | tail -5
Exit: 0
Output:
    0
    tests/test_base_ci.py:315:    return sdlc.ship_question(**(args | kw))
    tests/test_base_ci.py:351:    assert sdlc.cmd_ship_question(root, "001", False, False, [], []) == 0
    tests/test_findings.py:403:        question, _ = sdlc.ship_question(".sdlc/work/001-x", [], "none", False, False, [], [],
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 307 deselected in 0.57s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_base_ci.py tests/test_findings.py 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 76%]
    ......................                                                   [100%]
    94 passed in 15.15s

