# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ffde9393-75a0-4d2d-9830-a812f09ad049
Task: train-resolve

### Call 1

Command:
    git diff --name-only --diff-filter=U; grep -n '^<<<<<<<\|^=======\|^>>>>>>>' scripts/retro.py tests/test_bugs.py tests/test_retro.py
Exit: 0
Output:
    scripts/retro.py
    tests/test_bugs.py
    tests/test_retro.py
    scripts/retro.py:3266:<<<<<<< HEAD
    scripts/retro.py:3270:=======
    scripts/retro.py:3274:>>>>>>> a2faaf09 (The retrospective's escape figures read fairly, and each change's records are read once)
    tests/test_bugs.py:770:<<<<<<< HEAD
    tests/test_bugs.py:775:=======
    tests/test_bugs.py:778:>>>>>>> a2faaf09 (The retrospective's escape figures read fairly, and each change's records are read once)
    tests/test_bugs.py:1035:<<<<<<< HEAD
    tests/test_bugs.py:1037:=======
    tests/test_bugs.py:1040:>>>>>>> a2faaf09 (The retrospective's escape figures read fairly, and each change's records are read once)
    tests/test_retro.py:7209:<<<<<<< HEAD
    tests/test_retro.py:7270:=======
    tests/test_retro.py:7448:>>>>>>> a2faaf09 (The retrospective's escape figures read fairly, and each change's records are read once)

### Call 2

Command:
    sed -n 7200,7215p tests/test_retro.py; echo ----; sed -n 7262,7275p tests/test_retro.py; echo ----; sed -n 7440,7452p tests/test_retro.py
Exit: 0
Output:
        assert "Stages run outside their skill" in report
        assert "| hand | 1 | 1 | 1 |" in report
        assert "| unrecorded | 0 | 1 | 0 |" in report
        assert "| ship | 1 |" in report
    =======
    # ---------------------------------------------------------------- each record read once (429)

    MEMO_FINDINGS = """\
    # Findings

    ----
            (tmp_path / str(n)).mkdir()
            root = _repo(tmp_path / str(n))
            _memo_window(root, n)
            with monkeypatch.context() as m:
                ran = _git_runs(m)
                _retro(root)
            counts.append(len(ran))
        assert (counts[1] - counts[0]) / 3 <= GIT_PER_CHANGE, counts
    >>>>>>> a2faaf09 (The retrospective's escape figures read fairly, and each change's records are read once)

### Call 3

Command:
    python3 - <<'E'
    p='tests/test_retro.py'
    s=open(p).read().split('\n')
    out=[]
    for l in s:
        if l.startswith('<<<<<<< HEAD') or l.startswith('>>>>>>> a2faaf09'): continue
        if l=='=======': out+=['','']; continue
        out.append(l)
    open(p,'w',newline='\n').write('\n'.join(out))
    E
    grep -c '^<<<<<<<\|^>>>>>>>' tests/test_retro.py; sed -n 7266,7276p tests/test_retro.py
    uv run --group dev ruff format --check scripts/retro.py tests/test_bugs.py tests/test_retro.py
Exit: 0
Output:
    0
        assert "| hand | 1 | 1 | 1 |" in report
        assert "| unrecorded | 0 | 1 | 0 |" in report
        assert "| ship | 1 |" in report


    # ---------------------------------------------------------------- each record read once (429)

    MEMO_FINDINGS = """\
    # Findings

    > What ship's review found.
    3 files already formatted
    [This command modified 1 file you've previously read: tests/test_retro.py. Call Read before editing.]

### Call 4

Command:
    uv run --group dev pytest -q -n 2 tests/test_bugs.py tests/test_retro.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 16%]
    ........................................................................ [ 32%]
    ........................................................................ [ 48%]
    ........................................................................ [ 64%]
    ........................................................................ [ 80%]
    ........................................................................ [ 97%]
    .............                                                            [100%]
    445 passed in 138.22s (0:02:18)

