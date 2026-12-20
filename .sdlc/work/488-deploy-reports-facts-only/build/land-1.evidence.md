# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d4a62f7c-0182-4786-8008-7c6dd24a1951
Task: train-resolve

### Call 1

Command:
    git diff --name-only --diff-filter=U; grep -n '^<<<<<<<\|^=======\|^>>>>>>>' scripts/board.py tests/test_status.py
Exit: 0
Output:
    scripts/board.py
    tests/test_status.py
    scripts/board.py:43:<<<<<<< HEAD
    scripts/board.py:48:=======
    scripts/board.py:54:>>>>>>> 0f793efc (The landing's deploy reports facts only: deploying, or stopped with its exit and last lines)
    tests/test_status.py:130:<<<<<<< HEAD
    tests/test_status.py:181:=======
    tests/test_status.py:185:>>>>>>> 0f793efc (The landing's deploy reports facts only: deploying, or stopped with its exit and last lines)

### Call 2

Command:
    grep -n 'STEPS' tests/test_status.py | head; git show 0f793efc -- tests/test_status.py | grep -n 'STEPS' | head
Exit: 0
Output:
    180:STEPS = ["./setup.sh 292", "./admin.sh 292", "./mark-done.sh"]
    37:-STEPS = ["./setup.sh 292", "./admin.sh 292", "./mark-done.sh"]
    51:-        "292-open-four": {"state": "owed", "steps": STEPS, "command": STEPS[0], "exit": 77,
    107:-    assert got["292-open-four"]["steps"] == STEPS
    122:-    at = [steps.index(s) for s in [*STEPS, "sdlc.py deployed 292"]]

### Call 3

Command:
    python3 - <<'E'
    import re
    p='tests/test_status.py'
    s=open(p).read()
    s=s.replace("<<<<<<< HEAD\n","",1)
    s=s.replace('\n\nSTEPS = ["./setup.sh 292", "./admin.sh 292", "./mark-done.sh"]\n=======\n','\n\n',1)
    s=re.sub(r">>>>>>> 0f793efc[^\n]*\n","",s,1)
    open(p,'w',newline="\n").write(s)
    p='scripts/board.py'
    s=open(p).read()
    a=s.index("<<<<<<< HEAD");b=s.index(">>>>>>> 0f793efc");e=s.index("\n",b)+1
    new='''lists them (`sdlc.instructions()`, 434), ranked first, each with its `rank` and `check` (485):
    the supervisor ledger read, never locked or written.
    `deploys` is each landed change's open deploy, as `status` lists them (`sdlc.deploys_of()`, 448,
    488): the deploy record read, never written, and each deploy's lock tried read-only, never made;
    each a card, never a change, the page puts in Landing while its close runs it and in the attention
    band otherwise.
    '''
    s=s[:a]+new+s[e:]
    open(p,'w',newline="\n").write(s)
    E
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' scripts/board.py tests/test_status.py; sed -n 176,186p tests/test_status.py
    uv run --group dev pytest -q tests/test_status.py
Exit: 0
Output:
        assert _common(root) == before


    AT = "2026-12-20T04:41:00+00:00"
    TAIL = {"stdout": ["set up", "<b>bold</b>  spaced", "SDLC-OWED: ./admin.sh 291"],
            "stderr": ["warned", '{"run": "./admin.sh 291"}']}  # fmt: skip


    def _deploys(root: Path) -> None:
        """Three open deploys in the record: 290's deploying (its lock as the test leaves it),
        291's stopped with its tail, 292's stopped before it ran."""
    .......                                                                  [100%]
    7 passed in 1.99s

### Call 4

Command:
    uv run --group dev pytest -q tests/test_board.py
Exit: 0
Output:
    ........................................................................ [ 11%]
    .....sss.........ss..................................s.sssssssss..s..... [ 22%]
    ..................s......................................ss.........ss.. [ 34%]
    ...s.........ss..............ss......sssssssss..s................sssss.s [ 45%]
    s..s......sss..s.....sss..s....sss..s...sss..s..sss..s..ss..s..s........ [ 57%]
    ........................................................................ [ 68%]
    ........................................................................ [ 80%]
    ........................................................................ [ 91%]
    .....................................................                    [100%]
    561 passed, 68 skipped in 99.75s (0:01:39)

