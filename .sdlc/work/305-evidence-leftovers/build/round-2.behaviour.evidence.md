# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6083780b-1360-4a32-94dc-e2f71f1031e9
Task: review

### Call 1

Command:
    ls .sdlc/work/305-evidence-leftovers .sdlc/work/305-evidence-leftovers/* && git log --oneline -8 && git status --short
Exit: 0
Output:
    a85a773a File 2026-12-07-30
    9d94d805 Close 300-evidence-path-placeholder
    c097e4cb The evidence check reads a citation with the path placeholder as the command the session ran
    3efe09ad File 2026-12-07-28
     M .sdlc/setup.json
     M docs/REFERENCE.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M skills/ship/behaviour.md
     M templates/findings.md
     M tests/fixtures/board/changes/011-draft-preview/findings.md
     M tests/test_board_browser.py
     M tests/test_evidence_record.py
     M tests/test_findings.py
     M tests/test_hand_gate.py
     M tests/test_modules.py
    ?? .sdlc/work/305-evidence-leftovers/

### Call 2

Command:
    ls .sdlc/work/305-evidence-leftovers/reviews/round-1; git diff plugins/factory/scripts/factory.py scripts/factory_records.py plugins/factory/scripts/evidence.py
Exit: 0
Output:
    +    reads as the checkout it reaches. One that resolves elsewhere, or can't be resolved, is left.
    +    A copy of `factory.py`'s."""
    +    try:
    +        home = main.resolve()
    +    except (OSError, RuntimeError):
    +        return text
    +
    +    def mark(m: re.Match) -> str:
    +        try:
    +            rel = Path(m[0]).resolve().relative_to(home)
    +        except (OSError, RuntimeError, ValueError):
    +            return m[0]
    +        return CLONE_MARK + "".join(f"/{part}" for part in rel.parts)
    +
    +    return PATH_TOKEN_RE.sub(mark, text)
    +
    +
     def _terms(home: Path) -> list[str]:
         """The regexes in the main checkout's `TERMS_FILE`, one a line, blank lines and `#` comments
         skipped, and a line that isn't a regex left out. A copy of `factory.py`'s `_terms()`, pinned

### Call 3

Command:
    grep -n "_in_tree\b\|^def _in_tree\|def test_a_cd\|def test_a_main_checkout_through\|^def _record\|^def _reply\|^def _problems\|^def _session\|^def _call" -A14 tests/test_evidence_record.py | head -150; grep -n "def evidence_problems" -A60 plugins/factory/scripts/evidence.py; grep -n "def repo_root" -A8 plugins/factory/scripts/factory.py
Exit: 0
Output:
    697-            call, known, piped = part
    698-            whole = " ".join(call["command"].split())
    699-            if call["exit"] is None:
    700-                problems.append(f"{where}: `{shown}`: {CITED_NO_EXIT} ({call['why']})")
    701-            elif role in RUNS_THE_CHANGE:
    702-                continue
    703-            elif known is None and piped:
    704-                problems.append(f"{where}: `{shown}`: {CITED_PART_RUN} `{whole}`, whose "
    705-                                "exit is its pipe's last stage's: run it unpiped, or after "
    706-                                "`set -o pipefail`")  # fmt: skip
    707-            elif known is None:
    552:def repo_root() -> Path:
    553-    out = _git(Path.cwd(), "rev-parse", "--show-toplevel")
    554-    return Path(out) if out else Path.cwd()
    555-
    556-
    557-def names_change(name: str, ident: str) -> bool:
    558-    """Whether `ident`, as a person types it (`8`, `008`, `008-slug`), names `name`. Copied from
    559-    `sdlc.py`: never a string prefix, since ids run past three digits."""
    560-    m = DIR_RE.match(name)

### Call 4

Command:
    ls .sdlc/work/305-evidence-leftovers/checks.md 2>&1; cat skills/ship/behaviour.md; git diff scripts/sdlc.py templates/findings.md skills/ship/behaviour.md; grep -rn "EVIDENCE_EXIT_RE\|exit: <n>" --include=*.py --include=*.md . 2>/dev/null | grep -v "^./.sdlc/work\|^./.claude/worktrees"
Exit: 0
Output:
    -that section as evidence, never as a finding, and reports a command without its `exit:`.
    +there is a `$ ` line, then the tail of what it printed, with no `exit:` line. `sdlc.py findings`
    +reads that section as evidence, never as a finding, and reports one with no `$ ` line.

     When the spec names no path to run, or the person declines a command's prompt, the note says
     `Behaviour check: skipped, <why>`, said in Step 4 too.
    diff --git a/templates/findings.md b/templates/findings.md
    index 8041bb4a..53196aea 100644
    --- a/templates/findings.md
    +++ b/templates/findings.md
    @@ -15,7 +15,7 @@
     > line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
     > their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
     > ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
    -> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.
    +> `## Evidence` section: each command on a `$ ` line, then the tail of its output.

     ## F1. [<important|nit|pre-existing>] [<correctness|contract|cost|context>] <what's wrong>

    (eval):1: no matches found: --include=*.py

### Call 5

Command:
    sed -n 497,530p tests/test_evidence_record.py; sed -n 1036,1043p tests/test_evidence_record.py; sed -n 1,40p tests/test_evidence_record.py; grep -rn 'EVIDENCE_EXIT_RE\|exit: <n>' scripts plugins skills agents docs templates guide defaults tests; echo "S=$TMPDIR"
Exit: 0
Output:
    BEHAVIOUR = "reviews/round-1/behaviour.md's `## Evidence` shows no command run (`$ <command>`)"
    OTHER = "reviews/round-1/verified.md: C2 answered twice"


    def test_the_evidence_mend_names_each_problem(tmp_path, monkeypatch) -> None:
        """R1: a builder mend, a behaviour mend and a behaviour land-mend each name every problem
        found in that role's reply, and no other role's."""
        problems = [BUILDER, BEHAVIOUR, OTHER]
        case = Case(tmp_path / "build", monkeypatch)
        state = _reviewed(1, next="stop", problems=problems, mend=["builder"])
        told = case.task(state, "mend", "builder")
        assert BUILDER in told and BEHAVIOUR not in told and OTHER not in told, told

        case = Case(tmp_path / "behaviour", monkeypatch)
        state = _reviewed(1, next="stop", problems=problems, mend=["behaviour"])
        told = case.task(state, "mend", "behaviour")
    plugins/factory/scripts/evidence.py:90:# An `exit: <n>` line, as an echoed exit prints it (`ECHO_EXIT_RE`): a note may follow the code
    tests/test_findings.py:662:    assert not hasattr(sdlc, "EVIDENCE_EXIT_RE"), "the echoed-exit reader is gone"
    tests/test_evidence_record.py:665:        assert 'echo "exit: $?"' not in text and "exit: <n>" not in text, name
    S=<tmp>/

### Call 6

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/e2e.py" <<'EOF'
    import os, sys, tempfile
    from pathlib import Path
    W = Path(sys.argv[1]); S = Path(sys.argv[2]).resolve()
    sys.path.insert(0, str(W / "tests"))
    from factory_helpers import NAME, _change, _git, factory, sdlc

    real = S / "real"; real.mkdir()
    main = _change(real)
    tree = main / ".claude" / "worktrees" / NAME
    _git(main, "worktree", "add", "-q", "-b", "e2e-tree", str(tree), "main")
    link = S / "link"; link.symlink_to(real)
    L = link / main.name

    os.chdir(L / ".claude" / "worktrees" / NAME)
    root = factory.repo_root()
    print("root resolved:", root == tree)
    records = sdlc.factory_records
    for t in (f"{L}/x", f"{main}/x", f"{L}/.claude/worktrees/{NAME}/z", f"cd {L} && ls", f"--dir={L}/a",
              f"ls {L}/*.py", f"ls {main}/*.py", f"rsync {L}/src/ out", f"rsync {main}/src/ out", "/opt/other/x"):
        a = factory._placeholders(t, root); b = records.placeholders(t, root, main)
        print(repr(t.replace(str(S), "$S")), "->", repr(a), "copies agree" if a == b else f"COPY {b!r}")

    def judge(where, cited, calls, role="behaviour"):
        folder = where / ".sdlc" / "work" / NAME
        path = folder / "reviews" / "round-1" / "behaviour.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"VERDICT: PASS\n\n## Evidence\n\n$ {cited}\n", encoding="utf-8")
        rec = factory.evidence.evidence_record(folder, path)
        rec.unlink(missing_ok=True)
        factory.evidence.write_evidence_record(where, folder, path, "s", "review",
            [{"command": c, "exit": e, "why": None, "output": ""} for c, e in calls])
        got = factory.evidence.evidence_problems(where, folder, path, role)
        print(where == tree and "tree" or "main", repr(cited.replace(str(S), "$S")), [(c.replace(str(S), "$S"), e) for c, e in calls], "->",
              "ok" if not got else got[0].split("`: ", 1)[-1])

    P = "pytest -q"
    home = f"cd <path-to-clone>/.claude/worktrees/{NAME} && {P}"
    for where in (main, tree):
        judge(where, f"cd {where} && {P}", [(P, 0)])
        judge(where, f"cd <path-to-clone> && {P}", [(P, 0)])
        judge(where, f"cd /opt/x && {P}", [(P, 0)])
    judge(tree, home, [(P, 0)])
    judge(tree, home, [(f"cd {main} && {P}", 0)])
    judge(tree, home, [(f"cd {main}", 0), (P, 0)])
    judge(tree, f"cd {L}/.claude/worktrees/{NAME} && {P}", [(P, 0)])
    judge(tree, home, [(P, 1)], "builder")
    judge(main, "cat <path-to-clone>/a.txt", [(f"cat {L}/a.txt", 0)])
    judge(main, "ls <path-to-clone>/*.py", [(f"ls {main}/*.py", 0)])
    judge(main, "ls <path-to-clone>/*.py", [(f"ls {L}/*.py", 0)])

    f = S / "f"; f.mkdir()
    (f / "findings.md").write_text("# F\n\n> Behaviour check: ran\n\n## Evidence\n\n$ drafts reopen 3\ndraft 3\n", encoding="utf-8")
    r = sdlc.findings_entries(f); print("findings:", r["evidence"], r["problems"])
    EOF
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python "$S/e2e.py" "$PWD" "$S"
Exit: 0
Output:
    'ls $S/link/repo/*.py' -> 'ls <path-to-clone>*.py' copies agree
    'ls $S/real/repo/*.py' -> 'ls <path-to-clone>/*.py' copies agree
    'rsync $S/link/repo/src/ out' -> 'rsync <path-to-clone>/src out' copies agree
    'rsync $S/real/repo/src/ out' -> 'rsync <path-to-clone>/src/ out' copies agree
    '/opt/other/x' -> '/opt/other/x' copies agree
    main 'cd $S/real/repo && pytest -q' [('pytest -q', 0)] -> ok
    main 'cd <path-to-clone> && pytest -q' [('pytest -q', 0)] -> ok
    main 'cd /opt/x && pytest -q' [('pytest -q', 0)] -> the session never ran it
    tree 'cd $S/real/repo/.claude/worktrees/008-reopen-drafts && pytest -q' [('pytest -q', 0)] -> ok
    tree 'cd <path-to-clone> && pytest -q' [('pytest -q', 0)] -> ok
    tree 'cd /opt/x && pytest -q' [('pytest -q', 0)] -> the session never ran it
    tree 'cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && pytest -q' [('pytest -q', 0)] -> ok
    tree 'cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && pytest -q' [('cd $S/real/repo && pytest -q', 0)] -> the session never ran it; it ran `cd <path-to-clone> && pytest -q`
    tree 'cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && pytest -q' [('cd $S/real/repo', 0), ('pytest -q', 0)] -> the session never ran it; it ran `cd <path-to-clone>`
    tree 'cd $S/link/repo/.claude/worktrees/008-reopen-drafts && pytest -q' [('pytest -q', 0)] -> ok
    tree 'cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && pytest -q' [('pytest -q', 1)] -> its last run exited 1
    main 'cat <path-to-clone>/a.txt' [('cat $S/link/repo/a.txt', 0)] -> ok
    main 'ls <path-to-clone>/*.py' [('ls $S/real/repo/*.py', 0)] -> ok
    main 'ls <path-to-clone>/*.py' [('ls $S/link/repo/*.py', 0)] -> the session never ran it; it ran `ls <path-to-clone>*.py`
    findings: [{'command': 'drafts reopen 3'}] []

### Call 7

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py -k "cd_into or cd_elsewhere or through_a_symlink"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 39 deselected in 24.73s

### Call 8

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/setup.json
     M docs/REFERENCE.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M skills/ship/behaviour.md
     M templates/findings.md
     M tests/fixtures/board/changes/011-draft-preview/findings.md
     M tests/test_board_browser.py
     M tests/test_evidence_record.py
     M tests/test_findings.py
     M tests/test_hand_gate.py
     M tests/test_modules.py
    ?? .sdlc/work/305-evidence-leftovers/

### Call 9

Command:
    grep -n 'return CLONE_MARK + "".join' plugins/factory/scripts/factory.py scripts/factory_records.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4385:        return CLONE_MARK + "".join(f"/{part}" for part in rel.parts)
    scripts/factory_records.py:1425:        return CLONE_MARK + "".join(f"/{part}" for part in rel.parts)

## Run 2

Session: 4d7cb3ae-e7cb-4db8-a7e8-44da790b0203
Task: mend

### Call 1

Command:
    ls -R .sdlc/work/305-evidence-leftovers && git status --short && git log --oneline -6
Exit: 0
Output:
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M skills/ship/behaviour.md
     M templates/findings.md
     M tests/fixtures/board/changes/011-draft-preview/findings.md
     M tests/test_board_browser.py
     M tests/test_evidence_record.py
     M tests/test_findings.py
     M tests/test_hand_gate.py
     M tests/test_modules.py
    ?? .sdlc/work/305-evidence-leftovers/
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32
    7deadbbe File 2026-12-07-31
    a85a773a File 2026-12-07-30
    9d94d805 Close 300-evidence-path-placeholder

### Call 2

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/e2e.py" <<'EOF'
    import os, sys
    from pathlib import Path
    W = Path(sys.argv[1]); S = Path(sys.argv[2]).resolve()
    sys.path.insert(0, str(W / "tests"))
    from factory_helpers import NAME, _change, _git, factory, sdlc

    real = S / "real"; real.mkdir()
    main = _change(real)
    tree = main / ".claude" / "worktrees" / NAME
    _git(main, "worktree", "add", "-q", "-b", "e2e-tree", str(tree), "main")
    link = S / "link"; link.symlink_to(real)
    L = link / main.name

    os.chdir(L / ".claude" / "worktrees" / NAME)
    root = factory.repo_root()
    print("root resolved:", root == tree)
    records = sdlc.factory_records
    for t in (f"{L}/x", f"{main}/x", f"{L}/.claude/worktrees/{NAME}/z", f"cd {L} && ls", f"--dir={L}/a",
              f"ls {L}/*.py", f"ls {main}/*.py", f"rsync {L}/src/ out", f"rsync {main}/src/ out", "/opt/other/x"):
        a = factory._placeholders(t, root); b = records.placeholders(t, root, main)
        print(repr(t.replace(str(S), "$S")), "->", repr(a), "copies agree" if a == b else f"COPY {b!r}")

    def judge(where, cited, calls, role="behaviour"):
        folder = where / ".sdlc" / "work" / NAME
        path = folder / "reviews" / "round-1" / "behaviour.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"VERDICT: PASS\n\n## Evidence\n\n$ {cited}\n", encoding="utf-8")
        rec = factory.evidence.evidence_record(folder, path)
        rec.unlink(missing_ok=True)
        factory.evidence.write_evidence_record(where, folder, path, "s", "review",
            [{"command": c, "exit": e, "why": None, "output": ""} for c, e in calls])
        got = factory.evidence.evidence_problems(where, folder, path, role)
        print(where == tree and "tree" or "main", repr(cited.replace(str(S), "$S")), [(c.replace(str(S), "$S"), e) for c, e in calls], "->",
              "ok" if not got else got[0].split("`: ", 1)[-1])

    P = "pytest -q"
    home = f"cd <path-to-clone>/.claude/worktrees/{NAME} && {P}"
    for where in (main, tree):
        judge(where, f"cd {where} && {P}", [(P, 0)])
        judge(where, f"cd <path-to-clone> && {P}", [(P, 0)])
        judge(where, f"cd /opt/x && {P}", [(P, 0)])
    judge(tree, home, [(P, 0)])
    judge(tree, home, [(f"cd {main} && {P}", 0)])
    judge(tree, home, [(f"cd {main}", 0), (P, 0)])
    judge(tree, f"cd {L}/.claude/worktrees/{NAME} && {P}", [(P, 0)])
    judge(tree, home, [(P, 1)], "builder")
    judge(main, "cat <path-to-clone>/a.txt", [(f"cat {L}/a.txt", 0)])
    judge(main, "ls <path-to-clone>/*.py", [(f"ls {main}/*.py", 0)])
    judge(main, "ls <path-to-clone>/*.py", [(f"ls {L}/*.py", 0)])

    f = S / "f"; f.mkdir()
    (f / "findings.md").write_text("# F\n\n> Behaviour check: ran\n\n## Evidence\n\n$ drafts reopen 3\ndraft 3\n", encoding="utf-8")
    r = sdlc.findings_entries(f); print("findings:", r["evidence"], r["problems"])
    EOF
Exit: 0
Output:
    <tmp>/tmp.TRSZDoYsSu

### Call 3

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.TRSZDoYsSu/e2e.py "$PWD" <tmp>/tmp.TRSZDoYsSu
Exit: 0
Output:
    'ls $S/link/repo/*.py' -> 'ls <path-to-clone>*.py' copies agree
    'ls $S/real/repo/*.py' -> 'ls <path-to-clone>/*.py' copies agree
    'rsync $S/link/repo/src/ out' -> 'rsync <path-to-clone>/src out' copies agree
    'rsync $S/real/repo/src/ out' -> 'rsync <path-to-clone>/src/ out' copies agree
    '/opt/other/x' -> '/opt/other/x' copies agree
    main 'cd $S/real/repo && pytest -q' [('pytest -q', 0)] -> ok
    main 'cd <path-to-clone> && pytest -q' [('pytest -q', 0)] -> ok
    main 'cd /opt/x && pytest -q' [('pytest -q', 0)] -> the session never ran it
    tree 'cd $S/real/repo/.claude/worktrees/008-reopen-drafts && pytest -q' [('pytest -q', 0)] -> ok
    tree 'cd <path-to-clone> && pytest -q' [('pytest -q', 0)] -> ok
    tree 'cd /opt/x && pytest -q' [('pytest -q', 0)] -> the session never ran it
    tree 'cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && pytest -q' [('pytest -q', 0)] -> ok
    tree 'cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && pytest -q' [('cd $S/real/repo && pytest -q', 0)] -> the session never ran it; it ran `cd <path-to-clone> && pytest -q`
    tree 'cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && pytest -q' [('cd $S/real/repo', 0), ('pytest -q', 0)] -> the session never ran it; it ran `cd <path-to-clone>`
    tree 'cd $S/link/repo/.claude/worktrees/008-reopen-drafts && pytest -q' [('pytest -q', 0)] -> ok
    tree 'cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && pytest -q' [('pytest -q', 1)] -> its last run exited 1
    main 'cat <path-to-clone>/a.txt' [('cat $S/link/repo/a.txt', 0)] -> ok
    main 'ls <path-to-clone>/*.py' [('ls $S/real/repo/*.py', 0)] -> ok
    main 'ls <path-to-clone>/*.py' [('ls $S/link/repo/*.py', 0)] -> the session never ran it; it ran `ls <path-to-clone>*.py`
    findings: [{'command': 'drafts reopen 3'}] []

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py -k "cd_into or cd_elsewhere or through_a_symlink"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 39 deselected in 3.61s

### Call 5

Command:
    grep -n -A22 "def _through_links" plugins/factory/scripts/factory.py scripts/factory_records.py; grep -n "PATH_TOKEN_RE =<redacted> plugins/factory/scripts/factory.py scripts/factory_records.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py-4376-        home = main.resolve()
    plugins/factory/scripts/factory.py-4377-    except (OSError, RuntimeError):
    plugins/factory/scripts/factory.py-4378-        return text
    plugins/factory/scripts/factory.py-4379-
    plugins/factory/scripts/factory.py-4380-    def mark(m: re.Match) -> str:
    plugins/factory/scripts/factory.py-4381-        try:
    plugins/factory/scripts/factory.py-4382-            rel = Path(m[0]).resolve().relative_to(home)
    plugins/factory/scripts/factory.py-4383-        except (OSError, RuntimeError, ValueError):
    plugins/factory/scripts/factory.py-4384-            return m[0]
    plugins/factory/scripts/factory.py-4385-        return CLONE_MARK + "".join(f"/{part}" for part in rel.parts)
    plugins/factory/scripts/factory.py-4386-
    plugins/factory/scripts/factory.py-4387-    return PATH_TOKEN_RE.sub(mark, text)
    plugins/factory/scripts/factory.py-4388-
    plugins/factory/scripts/factory.py-4389-
    plugins/factory/scripts/factory.py-4390-# The shapes `tests/test_nothing_local.py` refuses anywhere in the repo (its `PATTERNS`, pinned
    plugins/factory/scripts/factory.py-4391-# to them by a test), each with the form a filed record writes instead: a change cited by a bare
    plugins/factory/scripts/factory.py-4392-# number as that number in `<` and `>`, and another machine's home as its placeholder. A record
    plugins/factory/scripts/factory.py-4393-# quotes test output, and the tests' fixtures hold these shapes on purpose.
    plugins/factory/scripts/factory.py:4368:PATH_TOKEN_RE = <redacted>,;:()<>|&*]+")
    scripts/factory_records.py:1407:PATH_TOKEN_RE = <redacted>,;:()<>|&*]+")

### Call 6

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/setup.json
     M docs/REFERENCE.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M skills/ship/behaviour.md
     M templates/findings.md
     M tests/fixtures/board/changes/011-draft-preview/findings.md
     M tests/test_board_browser.py
     M tests/test_evidence_record.py
     M tests/test_findings.py
     M tests/test_hand_gate.py
     M tests/test_modules.py
    ?? .sdlc/work/305-evidence-leftovers/

