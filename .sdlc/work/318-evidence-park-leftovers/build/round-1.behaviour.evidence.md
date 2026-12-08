# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9f314710-ab71-41ba-8f53-d6ffe3496e72
Task: review

### Call 1

Command:
    ls -R .sdlc/work/318-evidence-park-leftovers && git log --oneline -5 && git status --short && git diff --stat main...HEAD
Exit: 0
Output:
    .sdlc/work/318-evidence-park-leftovers/runs:
    builder.sessions
    costs.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md
    dd9537a6 Retire 2026-11-22-47
    d7c9a45a Retire 2026-11-20-37
    5dde159b Retire 2026-11-18-99
    c7f40854 File 2026-12-08-12
    b7b6a5cc Close 308-ready-wait-cleared
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/parking.py
     M scripts/factory_records.py
     M tests/test_evidence_record.py
     M tests/test_hand_gate.py
     M tests/test_modules.py
    ?? .sdlc/work/318-evidence-park-leftovers/

### Call 2

Command:
    git diff
Exit: 0
Output:
         "SINCE: 2026-11-21T15:00:00Z\nRETRY: 2026-11-21T15:05:00Z\nDEADLINE: 2026-11-21T16:00:00Z\n"
    -    "ATTEMPTS: 1\n",
    +    "ATTEMPTS: 1\n\n- NOTE: busy\x1b[2J \x07until\x9b noon\n",
     ]


     def test_a_park_s_control_characters_reach_no_reader() -> None:
         """299: what a hand-edited `runs/parked.md` holds reaches `status` and the board on a
    -    terminal, so neither reader keeps a C0 or C1 control character in its resource or holder."""
    +    terminal, so neither reader keeps a C0 or C1 control character in its resource or holder,
    +    nor in its notes (318, 2026-12-07-34)."""
         records = _load("factory_records_park_control", RECORDS_PY)
         factory = _load("factory_park_control", FACTORY_PY)
         for read in (records.read_park, factory.parking.read_park):
             park = read(PARK_RECORDS[-1])
             assert (park["resource"], park["holder"]) == ("db[2J", "31mh"), read.__module__
    +        assert park["notes"] == ["busy[2J until noon"], read.__module__


     @pytest.mark.parametrize("text", PARK_RECORDS)

### Call 3

Command:
    grep -n "def _placeholders\|def placeholders\|def evidence_problems\|def _record_evidence\|def _session_calls\|def _write_evidence" -A45 plugins/factory/scripts/factory.py plugins/factory/scripts/evidence.py | head -230; sed -n 440,470p tests/test_evidence_record.py; grep -n "^def _change\|^CITES\|^NAME" -A20 tests/test_evidence_record.py
Exit: 0
Output:
    164-
    165-
    166-def _rows(root: Path) -> list[dict]:
    167-    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    168-    path = common / factory.RECORDS_LEDGER
    169-    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    170-    return [json.loads(line) for line in lines]
    171-
    172-
    173-def test_each_run_appends_a_vouched_record(tmp_path, capsys, monkeypatch) -> None:
    174-    """R4: an agent run that files the builder's report appends a `## Run <k>` section to its
    175-    record, `build/round-<N>.evidence.md`, vouched before it is written; a later run appends."""
    176-    root = _change(tmp_path)
    177-    folder = root / ".sdlc" / "work" / NAME
    178-    _session(monkeypatch, CITES, _stream(("./check.sh", "Exit code 1\nFAILED t.py", True)))
    179-    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    180-    assert code == 0, out
    181-    record = folder / "build" / "round-1.evidence.md"
    182-    assert out["evidence"] == {"record": f".sdlc/work/{NAME}/build/round-1.evidence.md",
    183-                               "problem": None}  # fmt: skip

### Call 4

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/e2e.py" <<'EOF'
    import importlib.util, subprocess, sys, tempfile
    from pathlib import Path

    def load(name, path):
        spec = importlib.util.spec_from_file_location(name, path)
        m = importlib.util.module_from_spec(spec); sys.modules[name] = m; spec.loader.exec_module(m); return m

    src = Path(sys.argv[1])
    factory = load("factory_e2e", src / "plugins/factory/scripts/factory.py")
    records = load("records_e2e", src / "scripts/factory_records.py")
    base = Path(tempfile.mkdtemp()).resolve()
    main = base / "repo"; main.mkdir()
    git = lambda *a: subprocess.run(["git", "-C", str(main), "-c", "user.name=t", "-c", "user.email=t@example.com", *a], check=True, capture_output=True)
    git("init", "-q", "-b", "main"); git("commit", "-q", "--allow-empty", "-m", "i")
    tree = main / ".claude/worktrees/008-x"; git("worktree", "add", "-q", "-b", "008-x", str(tree))
    out = base / "venv-real"; (out / "bin").mkdir(parents=True); (out / "bin/python").write_text("")
    (main / ".venv").symlink_to(out); (tree / ".venv").symlink_to(out)
    (base / "link").symlink_to(base)
    linked = base / "link/repo"
    folder = tree / ".sdlc/work/008-x"; (folder / "build").mkdir(parents=True)
    for label, where in (("main", ""), ("worktree", "/.claude/worktrees/008-x")):
        d, l = f"{main}{where}/.venv/bin/python -V", f"{linked}{where}/.venv/bin/python -V"
        for n, (ran, cited) in enumerate(((d, l), (l, d), (l, l), (d, d))):
            reply = folder / "build" / f"round-{n + 1 + (4 if where else 0)}.md"
            reply.write_text(f"Done.\n\n## Evidence\n\n$ {cited}\n")
            factory.evidence._record_evidence(tree, folder, reply, f"s-{label}-{n}", "build", [{"command": ran, "exit": 0, "why": None, "output": "ok"}])
            kind = lambda s: "linked" if "/link/" in s else "direct"
            print(label, "ran", kind(ran), "cited", kind(cited), "->", factory.evidence.evidence_problems(tree, folder, reply, "builder"))
        print(label, "factory:", factory._placeholders(l, tree))
        print(label, "core:   ", records.placeholders(l, tree, main))
    # a citation that must still be refused
    reply = folder / "build/round-9.md"
    reply.write_text(f"Done.\n\n## Evidence\n\n$ {linked}/.venv/bin/python -c 1\n")
    factory.evidence._record_evidence(tree, folder, reply, "s-9", "build", [{"command": f"{main}/.venv/bin/python -V", "exit": 0, "why": None, "output": "ok"}])
    print("never ran ->", factory.evidence.evidence_problems(tree, folder, reply, "builder"))
    for p in (f"{base}/link/venv-real/bin", f"{linked}/../venv-real/bin", f"{out}/bin/python"):
        print("outside:", factory._placeholders(p, tree), "|", records.placeholders(p, tree, main))
    park = "PARKED: gate\nROUND: 1\nRESOURCE: db\nHOLDER: h\nSINCE: 2026-11-21T15:00:00Z\nRETRY: 2026-11-21T15:05:00Z\nDEADLINE: 2026-11-21T16:00:00Z\nATTEMPTS: 1\n\n- NOTE: a\x1b[2Jb\x07\n- NOTE: plain note\n"
    print("park:", factory.parking.read_park(park)["notes"], records.read_park(park)["notes"])
    EOF
    uv run --quiet --group dev python "$S/e2e.py" "$PWD"; echo "--- base"; mkdir "$S/base" && git archive main plugins scripts | tar -x -C "$S/base" && uv run --quiet --group dev python "$S/e2e.py" "$S/base"
Exit: 0
Output:
    outside: <tmp>/tmpmd37vvlw/venv-real/bin/python | <tmp>/tmpmd37vvlw/venv-real/bin/python
    park: ['a[2Jb', 'plain note'] ['a[2Jb', 'plain note']
    --- base
    main ran direct cited linked -> ['build/round-1.md: `<tmp>/tmpjr2mir01/link/repo/.venv/bin/python -V`: the session never ran it']
    main ran linked cited direct -> ['build/round-2.md: `<path-to-clone>/.venv/bin/python -V`: the session never ran it']
    main ran linked cited linked -> []
    main ran direct cited direct -> []
    main factory: <tmp>/tmpjr2mir01/link/repo/.venv/bin/python -V
    main core:    <tmp>/tmpjr2mir01/link/repo/.venv/bin/python -V
    worktree ran direct cited linked -> ['build/round-5.md: `<tmp>/tmpjr2mir01/link/repo/.claude/worktrees/008-x/.venv/bin/python -V`: the session never ran it']
    worktree ran linked cited direct -> ['build/round-6.md: `<path-to-clone>/.claude/worktrees/008-x/.venv/bin/python -V`: the session never ran it']
    worktree ran linked cited linked -> []
    worktree ran direct cited direct -> []
    worktree factory: <tmp>/tmpjr2mir01/link/repo/.claude/worktrees/008-x/.venv/bin/python -V
    worktree core:    <tmp>/tmpjr2mir01/link/repo/.claude/worktrees/008-x/.venv/bin/python -V
    never ran -> ['build/round-9.md: `<tmp>/tmpjr2mir01/link/repo/.venv/bin/python -c 1`: the session never ran it']
    outside: <tmp>/tmpjr2mir01/link/venv-real/bin | <tmp>/tmpjr2mir01/link/venv-real/bin
    outside: <tmp>/tmpjr2mir01/link/repo/../venv-real/bin | <tmp>/tmpjr2mir01/link/repo/../venv-real/bin
    outside: <tmp>/tmpjr2mir01/venv-real/bin/python | <tmp>/tmpjr2mir01/venv-real/bin/python
    park: ['a\x1b[2Jb\x07', 'plain note'] ['a\x1b[2Jb\x07', 'plain note']

### Call 5

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_hand_gate.py::test_a_linked_path_to_an_in_checkout_symlink_is_marked tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked tests/test_modules.py::test_a_park_s_control_characters_reach_no_reader tests/test_evidence_record.py::test_a_two_line_note_with_one_line_deleted_stays_unvouched tests/test_evidence_record.py::test_a_tampered_note_stays_a_stop_after_another_replys_run
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .....                                                                    [100%]
    5 passed in 49.74s

### Call 6

Command:
    M=$(mktemp -d) && cp -R plugins scripts tests pyproject.toml uv.lock .claude-plugin "$M"/ && python3 -I -c "
    import sys, pathlib
    p = pathlib.Path(sys.argv[1]) / 'plugins/factory/scripts/evidence.py'
    t = p.read_text()
    assert '(bool(old) and not lines)' in t
    p.write_text(t.replace('(bool(old) and not lines)', 'bool(old)'))
    " "$M" && uv run --quiet --project "$M" --group dev pytest -q -p no:cacheprovider --rootdir "$M" "$M/tests/test_evidence_record.py::test_a_two_line_note_with_one_line_deleted_stays_unvouched"
Exit: 1
Output:
                reply.parent.mkdir(parents=True, exist_ok=True)
                reply.write_text(CITES, encoding="utf-8")
            factory.evidence._record_evidence(root, folder, first, "s-1", "build", None)
            factory.evidence._record_evidence(root, folder, second, "s-2", "build", None)
            lines = note.read_text(encoding="utf-8").splitlines()
            assert len(lines) == 2 and factory.vouched(root, folder, note), lines
            note.write_text(f"{lines[1]}\n", encoding="utf-8", newline="\n")  # round-1's line deleted
            calls = [{"command": "./check.sh", "exit": 0, "why": None, "output": "ok"}]
            factory.evidence._record_evidence(root, folder, third, "s-3", "build", calls)
            assert note.read_text(encoding="utf-8") == f"{lines[1]}\n"
    >       assert not factory.vouched(root, folder, note), "a tampered note is never vouched again"
    E       AssertionError: a tampered note is never vouched again
    E       assert not True
    E        +  where True = <function vouched at 0x1076a1da0>(PosixPath('<tmp>/pytest-of-<user>/pytest-3679/test_a_two_line_note_with_one_0/repo'), PosixPath('/private/var/folders/77/7hp7dy
    E        +    where <function vouched at 0x1076a1da0> = factory.vouched

    <tmp>/tmp.3tIPEqskVc/tests/test_evidence_record.py:491: AssertionError
    =========================== short test summary info ============================
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.3tIPEqskVc/tests/test_evidence_record.py::test_a_two_line_note_with_one_line_deleted_stays_unvouched
    1 failed in 1.49s

### Call 7

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/parking.py
     M scripts/factory_records.py
     M tests/test_evidence_record.py
     M tests/test_hand_gate.py
     M tests/test_modules.py
    ?? .sdlc/work/318-evidence-park-leftovers/

### Call 8

Command:
    ls .sdlc/work/318-evidence-park-leftovers/checks.md .sdlc/work/318-evidence-park-leftovers/decisions.md
Exit: 1
Output:
    ls: .sdlc/work/318-evidence-park-leftovers/checks.md: No such file or directory
    ls: .sdlc/work/318-evidence-park-leftovers/decisions.md: No such file or directory

### Call 9

Command:
    uv run --quiet --group dev python <tmp>/tmp.VRWkzJ3qMG/e2e.py "$PWD"
Exit: 0
Output:
    main ran direct cited linked -> []
    main ran linked cited direct -> []
    main ran linked cited linked -> []
    main ran direct cited direct -> []
    main factory: <path-to-clone>/.venv/bin/python -V
    main core:    <path-to-clone>/.venv/bin/python -V
    worktree ran direct cited linked -> []
    worktree ran linked cited direct -> []
    worktree ran linked cited linked -> []
    worktree ran direct cited direct -> []
    worktree factory: <path-to-clone>/.claude/worktrees/008-x/.venv/bin/python -V
    worktree core:    <path-to-clone>/.claude/worktrees/008-x/.venv/bin/python -V
    never ran -> ['build/round-9.md: `<path-to-clone>/.venv/bin/python -c 1`: the session never ran it; it ran `<path-to-clone>/.venv/bin/python -V`']
    outside: <tmp>/tmpqw64weyf/link/venv-real/bin | <tmp>/tmpqw64weyf/link/venv-real/bin
    outside: <tmp>/tmpqw64weyf/link/repo/../venv-real/bin | <tmp>/tmpqw64weyf/link/repo/../venv-real/bin
    outside: <tmp>/tmpqw64weyf/venv-real/bin/python | <tmp>/tmpqw64weyf/venv-real/bin/python
    park: ['a[2Jb', 'plain note'] ['a[2Jb', 'plain note']

### Call 10

Command:
    uv run --quiet --group dev python <tmp>/tmp.VRWkzJ3qMG/e2e.py <tmp>/tmp.VRWkzJ3qMG/base
Exit: 0
Output:
    main ran direct cited linked -> ['build/round-1.md: `<tmp>/tmpjufmqmsb/link/repo/.venv/bin/python -V`: the session never ran it']
    main ran linked cited direct -> ['build/round-2.md: `<path-to-clone>/.venv/bin/python -V`: the session never ran it']
    main ran linked cited linked -> []
    main ran direct cited direct -> []
    main factory: <tmp>/tmpjufmqmsb/link/repo/.venv/bin/python -V
    main core:    <tmp>/tmpjufmqmsb/link/repo/.venv/bin/python -V
    worktree ran direct cited linked -> ['build/round-5.md: `<tmp>/tmpjufmqmsb/link/repo/.claude/worktrees/008-x/.venv/bin/python -V`: the session never ran it']
    worktree ran linked cited direct -> ['build/round-6.md: `<path-to-clone>/.claude/worktrees/008-x/.venv/bin/python -V`: the session never ran it']
    worktree ran linked cited linked -> []
    worktree ran direct cited direct -> []
    worktree factory: <tmp>/tmpjufmqmsb/link/repo/.claude/worktrees/008-x/.venv/bin/python -V
    worktree core:    <tmp>/tmpjufmqmsb/link/repo/.claude/worktrees/008-x/.venv/bin/python -V
    never ran -> ['build/round-9.md: `<tmp>/tmpjufmqmsb/link/repo/.venv/bin/python -c 1`: the session never ran it']
    outside: <tmp>/tmpjufmqmsb/link/venv-real/bin | <tmp>/tmpjufmqmsb/link/venv-real/bin
    outside: <tmp>/tmpjufmqmsb/link/repo/../venv-real/bin | <tmp>/tmpjufmqmsb/link/repo/../venv-real/bin
    outside: <tmp>/tmpjufmqmsb/venv-real/bin/python | <tmp>/tmpjufmqmsb/venv-real/bin/python
    park: ['a\x1b[2Jb\x07', 'plain note'] ['a\x1b[2Jb\x07', 'plain note']

