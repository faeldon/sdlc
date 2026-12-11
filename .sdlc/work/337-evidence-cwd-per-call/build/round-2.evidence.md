# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 14e78afb-d7fe-4518-b1bb-a925cefefa82
Task: rework

### Call 1

Command:
    grep -n "def test_a_failed_call_s_move\|def test_327_s\|def test_a_reply_is_copied_only\|today(\[ran, (\"s-1\", \"mend\"\|for into in (tree, \".claude/worktrees/x\")\|\"cd \`pwd\`/x && false\"\|assert not \[p for p in found" tests/test_evidence_record.py; sed -n 46,56p plugins/factory/scripts/evidence.py; grep -n "def _inside" -A25 plugins/factory/scripts/evidence.py | grep -n "words = \|path = \|startswith" 
Exit: 0
Output:
    1642:def test_a_failed_call_s_move_away_still_leaves(tmp_path) -> None:
    1652:                   "cd `pwd`/x && false", "cd /opt/x && false"):  # fmt: skip
    1660:    for into in (tree, ".claude/worktrees/x"):
    1669:def test_327_s_behaviour_check_reads_as_run(tmp_path) -> None:
    1694:        assert not [p for p in found if f"`{shown}`" in p], (command, found)

    A move inside the checkout (337, D1). A call that exited non-zero, made at home, whose every move
    is home or plainly inside the checkout (`_inside()`: a path under it, or a relative one with no
    `..`, `~`, `-`, `$`, backtick, or another checkout's `.claude/worktrees/`), leaves the session at
    home: every committed record shows such a call's move never carrying into the next, as 327's
    `cd <own>/.sdlc/work/<name> && cat …; ls spec.md` didn't. The call itself still didn't run at
    home. The same move in a call that exited 0, or with no exit, takes the session away as before:
    the records show it carrying as often as not, and a failed move outside the checkout is read as
    before too.

    A copied reply (337). A mending session (`mend`, `reask`, `land-mend`, `land-reask`) writes its
    8:476-        words = shlex.split(arg)
    13:481-    path = words[0].rstrip("/")
    14:482-    if path.startswith(f"{own}/"):
    16:484-    elif path and not path.startswith(("/", "~", "-", "<")):

### Call 2

Command:
    sed -n 1619,1700p tests/test_evidence_record.py
Exit: 0
Output:
        folder = tree / ".sdlc" / "work" / REAL
        reply = folder / "reviews" / "round-1" / "behaviour.md"
        record = folder / "build" / "round-1.behaviour.evidence.md"
        for path, name in ((reply, "evidence-327-behaviour.md"),
                           (record, "evidence-327-behaviour.evidence.md")):  # fmt: skip
            path.parent.mkdir(parents=True, exist_ok=True)
            text = (FIXTURES / name).read_text(encoding="utf-8")
            if path == record:
                factory._vouch(tree, folder, path, text)
            path.write_text(text, encoding="utf-8", newline="\n")
        own = f"cd <path-to-clone>/.claude/worktrees/{REAL} && "
        calls = factory.evidence.read_evidence_record(record.read_text(encoding="utf-8"))
        bare = {" ".join(c["command"].split()) for c in calls}
        cited = factory.evidence.cited_commands(reply.read_text(encoding="utf-8"))
        ran = [c for c in cited if " ".join(c.removeprefix(own).split()) in bare]
        assert len(ran) >= 2, ran
        found = factory.evidence.evidence_problems(tree, folder, reply, "behaviour")
        for command in ran:
            shown = " ".join(command.split())
            assert not [p for p in found if f"`{shown}`" in p], (command, found)

### Call 3

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_evidence_record.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    # KEPT test 1 (R7/R8 parts and cd home)
    rep('''    today([ran, ("s-1", "mend", [_call(READ, 1)])], cited)
    ''', '''    today([ran, ("s-1", "mend", [_call(READ, 1)])], cited)
        # Round 1, test: the session ran a cited command only as a part of a chain, or only bare
        # where the reply cites it led by a `cd` home: it ran it, so the reply isn't copied.
        for cites, reasked in (
            (cited, f"{PYTEST} && git status"),
            ([f"cd <path-to-clone> && {PYTEST}", cited[1]], PYTEST),
        ):
            reask = ("s-2", "reask", [_call(READ, 1), _call(reasked, 0)])
            found = _replied(tmp_path, cites, [review, reask], cites)
            assert len(found) == 1 and never in found[0], (reasked, found)
            assert factory.evidence.CITED_COPIED not in found[0], (reasked, found)
    ''')
    # KEPT code 1 + test 2: echoed exit, and no exit
    rep('''    moving = f"cd {tree}/.sdlc/work/{NAME} && cat intent.md; ls spec.md"
        found = _tree_runs(tmp_path, "cd <path-to-clone> && cat intent.md", [_call(moving, 1)])''',
    '''    # Round 1, code: an echoed exit is the command's, the shell call itself exited 0, so the
        # move carried; round 1, test: a call with no exit is read as one that moved.
        echoed = 'cd plugins/factory && false; echo "exit: $?"'
        for ran in (_call(echoed, 1, "exit: 1"),
                    _call(f"cd plugins/factory && {ABSENT}", None, why="it ran in the background")):  # fmt: skip
            found = _tree_runs(tmp_path, home, [ran, _call(PYTEST, 0)])
            assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (ran, found)
        moving = f"cd {tree}/.sdlc/work/{NAME} && cat intent.md; ls spec.md"
        found = _tree_runs(tmp_path, "cd <path-to-clone> && cat intent.md", [_call(moving, 1)])''')
    # KEPT code 2: PowerShell shapes
    rep('''                   "cd `pwd`/x && false", "cd /opt/x && false"):  # fmt: skip''',
    '''                   "cd `pwd`/x && false", "cd /opt/x && false",
                       "cd ..\\\\.. && false", "cd ..\\\\..\\\\x && false", "cd sub\\\\x && false",
                       "cd C:/other && false", "cd C:\\\\other && false",
                       "cd Env:/x && false"):  # fmt: skip''')
    # nit: the 327 test
    rep('''        assert not [p for p in found if f"`{shown}`" in p], (command, found)''',
    '''        assert not [p for p in found if f"`{shown}`" in p], (command, found)
        assert not [p for p in found if factory.evidence.EVIDENCE_NO_RECORD in p], found''')
    p.write_text(t, newline="\n")
    EOF
    grep -n 'cd \.\.\\' tests/test_evidence_record.py; uv run --group dev ruff format tests/test_evidence_record.py && uv run --group dev pytest -q tests/test_evidence_record.py -k "failed_call or copied or 327" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | head -20
Exit: 0
Output:
    1670:                   "cd ..\\.. && false", "cd ..\\..\\x && false", "cd sub\\x && false",
    1 file left unchanged
    _________ test_a_failed_call_s_move_inside_the_checkout_moves_nothing __________
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4585/test_a_failed_call_s_move_insi0')
        def test_a_failed_call_s_move_inside_the_checkout_moves_nothing(tmp_path) -> None:
    E           AssertionError: ({'command': 'cd plugins/factory && false; echo "exit: $?"', 'exit': 1, 'why': None, 'output': 'exit: 1'}, [])
    E           assert (0 == 1)
    E            +  where 0 = len([])
    _________________ test_a_failed_call_s_move_away_still_leaves __________________
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4585/test_a_failed_call_s_move_away0')
        def test_a_failed_call_s_move_away_still_leaves(tmp_path) -> None:
            """337 R3 (D1): a failed call's move that isn't plainly inside the checkout still takes the
    E           AssertionError: ('cd ..\\.. && false', [])
    E           assert (0 == 1)
    E            +  where 0 = len([])
    FAILED tests/test_evidence_record.py::test_a_failed_call_s_move_inside_the_checkout_moves_nothing
    FAILED tests/test_evidence_record.py::test_a_failed_call_s_move_away_still_leaves
    2 failed, 4 passed, 56 deselected in 3.45s
    [This command modified 1 file you've previously read: tests/test_evidence_record.py. Call Read before editing.]

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('''        failed = call["exit"] not in (None, 0)''',
    '''        # An echoed exit is the command's: the shell call itself exited 0, so its move carried.
            failed = call["exit"] not in (None, 0) and not ECHO_EXIT_RE.search(call["command"])''')
    rep('''    or `<`, and no `$` or backtick, neither ever under another checkout's `.claude/worktrees/`. A
        bare move, or one `shlex` can't split, is never inside."""''',
    '''    or `<`, and no `$` or backtick, neither ever under another checkout's `.claude/worktrees/`. A
        bare move, one `shlex` can't split, and a `PowerShell` path (a backslash, which POSIX `shlex`
        reads away, or a `:` drive or provider outside `own/`) are never inside."""
        if "\\\\" in arg:
            return False''')
    rep('''    elif path and not path.startswith(("/", "~", "-", "<")):''',
    '''    elif path and not path.startswith(("/", "~", "-", "<")) and ":" not in path:''')
    rep('''`..`, `~`, `-`, `$`, backtick, or another checkout's `.claude/worktrees/`), leaves the session at
    home: every committed record shows such a call's move never carrying into the next, as 327's
    `cd <own>/.sdlc/work/<name> && cat …; ls spec.md` didn't. The call itself still didn't run at
    home. The same move in a call that exited 0, or with no exit, takes the session away as before:''',
    '''`..` part, no leading `~` or `-`, no `$`, backtick, backslash or `:` drive, and no other
    checkout's `.claude/worktrees/`), leaves the session at home: every committed record shows such a
    call's move never carrying into the next, as 327's `cd <own>/.sdlc/work/<name> && cat …; ls
    spec.md` didn't. The call itself still didn't run at home. The same move in a call that exited 0,
    or with no exit, or whose non-zero exit is only an echoed one (`; echo "exit: $?"`, the shell call
    itself exiting 0), takes the session away as before:''')
    p.write_text(t, newline="\n")
    EOF
    grep -n 'if "\\\\' plugins/factory/scripts/evidence.py; uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | tail -2
Exit: 0
Output:
    478:    if "\\" in arg:
    ..............................................................           [100%]
    62 passed in 14.92s

### Call 5

Command:
    for f in plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py; do tr '\n' ' ' < "$f" | tr -s ' ' | grep -q 'copied reply' || exit 1; done && for f in plugins/factory/README.md plugins/factory/scripts/evidence.py; do tr '\n' ' ' < "$f" | tr -s ' ' | grep -q 'inside the checkout' || exit 1; done
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    E501 Line too long (109 > 100)
        --> tests/test_evidence_record.py:1646:101
         |
    1644 |     echoed = 'cd plugins/factory && false; echo "exit: $?"'
    1645 |     for ran in (_call(echoed, 1, "exit: 1"),
    1646 |                 _call(f"cd plugins/factory && {ABSENT}", None, why="it ran in the background")):  # fmt: skip
         |                                                                                                     ^^^^^^^^^
    1647 |         found = _tree_runs(tmp_path, home, [ran, _call(PYTEST, 0)])
    1648 |         assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (ran, found)
         |

    Found 1 error.

### Call 7

Command:
    uv run --group dev pytest -q -n auto tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_land.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 13%]
    ........................................................................ [ 26%]
    ........................................................................ [ 40%]
    ........................................................................ [ 53%]
    ........................................................................ [ 66%]
    ........................................................................ [ 80%]
    ........................................................................ [ 93%]
    ...................................                                      [100%]
    539 passed in 42.87s

### Call 8

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_evidence_record.py"); t = p.read_text()
    old = '''    for ran in (_call(echoed, 1, "exit: 1"),
                    _call(f"cd plugins/factory && {ABSENT}", None, why="it ran in the background")):  # fmt: skip
    '''
    new = '''    background = _call(f"cd plugins/factory && {ABSENT}", None, why="it ran in the background")
        for ran in (_call(echoed, 1, "exit: 1"), background):
    '''
    assert old in t
    p.write_text(t.replace(old, new), newline="\n")
    EOF
    uv run --group dev ruff format tests/test_evidence_record.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    1 file left unchanged
    All checks passed!
    407 files already formatted
    [This command modified 1 file you've previously read: tests/test_evidence_record.py. Call Read before editing.]

### Call 9

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py
Exit: 0
Output:
    ..............................................................           [100%]
    62 passed in 15.77s

### Call 10

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/337-evidence-cwd-per-call/plan.md"); t = p.read_text()
    old = '- R11: `grep -n "copied reply" plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py`.'
    assert old in t
    p.write_text(t.replace(old, "- R11: `checks.md`'s one check, each file on its own for `copied reply`, and the README and\n  `evidence.py` for `inside the checkout`."), newline="\n")
    EOF
    grep -n "R11" .sdlc/work/337-evidence-cwd-per-call/plan.md
Exit: 0
Output:
    34:- `plugins/factory/README.md`, `docs/REFERENCE.md`: R11.
    52:4. **R11 (copied half)**: docstring, README, REFERENCE.
    70:- R11: `checks.md`'s one check, each file on its own for `copied reply`, and the README and

## Run 2

Session: 14e78afb-d7fe-4518-b1bb-a925cefefa82
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "failed_call or copied or 327"
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 56 deselected in 10.61s

### Call 2

Command:
    uv run --group dev ruff format tests/test_evidence_record.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    1 file left unchanged
    All checks passed!
    410 files already formatted

### Call 3

Command:
    for f in plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py; do tr '\n' ' ' < "$f" | tr -s ' ' | grep -q 'copied reply' || exit 1; done && for f in plugins/factory/README.md plugins/factory/scripts/evidence.py; do tr '\n' ' ' < "$f" | tr -s ' ' | grep -q 'inside the checkout' || exit 1; done
Exit: 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    uv run --group dev pytest -q -n auto tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_land.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 13%]
    ........................................................................ [ 26%]
    ........................................................................ [ 40%]
    ........................................................................ [ 53%]
    ........................................................................ [ 66%]
    ........................................................................ [ 80%]
    ........................................................................ [ 93%]
    ...................................                                      [100%]
    539 passed in 85.97s (0:01:25)

