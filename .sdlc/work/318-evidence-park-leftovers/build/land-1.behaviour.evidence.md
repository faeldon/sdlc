# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 308bf0e9-2aeb-4fcf-bf0d-a74b10a81674
Task: land-review

### Call 1

Command:
    ls .sdlc/work/318-evidence-park-leftovers .sdlc/work/318-evidence-park-leftovers/build .sdlc/work/318-evidence-park-leftovers/reviews/* ; git log --oneline 27fe2a726f41329f47f3a901d989f871ce34cc1f..HEAD; git diff --stat 27fe2a726f41329f47f3a901d989f871ce34cc1f...HEAD; git status --short
Exit: 0
Output:
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../318-evidence-park-leftovers/runs/costs.jsonl   |   5 +
     .../318-evidence-park-leftovers/runs/land-step.md  |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../work/318-evidence-park-leftovers/runs/step.md  |   6 +
     plugins/factory/scripts/factory.py                 |  24 +-
     plugins/factory/scripts/parking.py                 |   7 +-
     scripts/factory_records.py                         |  30 +-
     tests/test_evidence_record.py                      |  23 +
     tests/test_hand_gate.py                            |  24 ++
     tests/test_modules.py                              |   6 +-
     28 files changed, 1249 insertions(+), 23 deletions(-)
     M .sdlc/work/318-evidence-park-leftovers/runs/land-step.md
     M .sdlc/work/318-evidence-park-leftovers/runs/land-times.jsonl
     M .sdlc/work/318-evidence-park-leftovers/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/318-evidence-park-leftovers/build/land-1.gate.md

### Call 2

Command:
    git diff 27fe2a726f41329f47f3a901d989f871ce34cc1f...HEAD -- plugins scripts tests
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
    cd .sdlc/work/318-evidence-park-leftovers; ls checks.md decisions.md 2>&1; cat findings.md decision.md entries.md reviews/round-1/behaviour.md
Exit: 0
Output:
    **checks.md:** the change has none, so there is no acceptance check to predict. There is no `decisions.md` either.

    **Suite:** I did not run it again. `build/round-1.gate.md` records `./check.sh` as PASS, exit 0, with the tree unchanged.

    My scratch directories were made with `mktemp` and `tempfile`, outside the worktree. `git status` afterwards showed only the build's own changes and the change folder.

    ## Evidence

    $ uv run --quiet --group dev python <tmp>/tmp.VRWkzJ3qMG/e2e.py "$PWD"
    $ uv run --quiet --group dev python <tmp>/tmp.VRWkzJ3qMG/e2e.py <tmp>/tmp.VRWkzJ3qMG/base
    $ uv run --group dev pytest -q -p no:cacheprovider tests/test_hand_gate.py::test_a_linked_path_to_an_in_checkout_symlink_is_marked tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked tests/test_modules.py::test_a_park_
    $ M=$(mktemp -d) && cp -R plugins scripts tests pyproject.toml uv.lock .claude-plugin "$M"/ && python3 -I -c "
    import sys, pathlib
    p = pathlib.Path(sys.argv[1]) / 'plugins/factory/scripts/evidence.py'
    t = p.read_text()
    assert '(bool(old) and not lines)' in t
    p.write_text(t.replace('(bool(old) and not lines)', 'bool(old)'))
    " "$M" && uv run --quiet --project "$M" --group dev pytest -q -p no:cacheprovider --rootdir "$M" "$M/tests/test_evidence_record.py::test_a_two_line_note_with_one_line_deleted_stays_unvouched"
    $ git status --short

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/318-evidence-park-leftovers && grep -n "def _placeholders" -A45 plugins/factory/scripts/factory.py; grep -n "def evidence_problems\|def _record_evidence\|def _problems\|def unrecorded" -A40 plugins/factory/scripts/evidence.py | head -170; grep -n "def placeholders" -A10 scripts/factory_records.py; grep -n "def _change\b" -A25 tests/test_evidence_record.py; grep -n "^CITES" -A8 tests/test_evidence_record.py
Exit: 0
Output:
    1474:def placeholders(text: str, root: Path, main: Path) -> str:
    1475-    """`text` with the main checkout's root (`main`, which the caller reads from git), then
    1476-    `root` when it lies elsewhere, written as `CLONE_MARK`, then the home directory as `HOME_MARK`
    1477-    and the temp directory as `TMP_MARK`: in that order, so a checkout under the home directory
    1478-    reads `<path-to-clone>/…`, never `<home>/…`, and a home under the temp directory `<home>/…`.
    1479-    Each path is matched as given and resolved (macOS prints `/private/var` for `/var`), and in
    1480-    its POSIX form too, only as a whole path: never inside a longer one. Then the login name,
    1481-    where no letter or digit borders it inside a path a mark begins, is `USER_MARK`, and never in
    1482-    prose. Last, each shape the repo's scan refuses is its placeholder (`DEFUSE`), and each local
    1483-    term `TERM_MARK`. Git names `main` resolved, so right after it, before `root`, each other
    1484-    absolute path that resolves under it, through a symlink, is marked too (`_through_links()`,
    163:CITES = "Built slice 1.\n\n## Evidence\n\n$ ./check.sh\n"
    164-
    165-
    166-def _rows(root: Path) -> list[dict]:
    167-    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    168-    path = common / factory.RECORDS_LEDGER
    169-    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    170-    return [json.loads(line) for line in lines]
    171-

### Call 5

Command:
    S=$(mktemp -d) && echo "$S" && mkdir "$S/base" && git archive 27fe2a726f41329f47f3a901d989f871ce34cc1f plugins scripts | tar -x -C "$S/base" && cat > "$S/e2e.py" <<'EOF'
    import importlib.util, subprocess, sys, tempfile
    from pathlib import Path

    src = Path(sys.argv[1]).resolve()

    def load(name, path):
        spec = importlib.util.spec_from_file_location(name, path)
        m = importlib.util.module_from_spec(spec)
        sys.modules[name] = m
        spec.loader.exec_module(m)
        return m

    f = load("f", src / "plugins/factory/scripts/factory.py")
    r = load("r", src / "scripts/factory_records.py")
    t = Path(tempfile.mkdtemp()).resolve()
    repo = t / "repo"
    repo.mkdir()

    def git(*a, cwd=repo):
        subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True)

    git("init", "-qb", "main")
    git("-c", "user.name=a", "-c", "user.email=a@b", "commit", "-qm", "i", "--allow-empty")
    git("worktree", "add", "-q", ".claude/worktrees/001-x", "-b", "001-x")
    tree = repo / ".claude/worktrees/001-x"
    (t / "out/bin").mkdir(parents=True)
    (t / "out/bin/python").write_text("")
    (t / "link").symlink_to(t, target_is_directory=True)
    (t / "sub").symlink_to(tree, target_is_directory=True)
    n = 0
    for label, root, linked in (("main", repo, t / "link/repo"), ("worktree", tree, t / "link/repo/.claude/worktrees/001-x"), ("link-into-subfolder", tree, t / "sub")):
        if not (root / ".venv").is_symlink():
            (root / ".venv").symlink_to(t / "out", target_is_directory=True)
        folder = root / ".sdlc/work/001-x"
        (folder / "build").mkdir(parents=True, exist_ok=True)
        forms = {"direct": f"{root}/.venv/bin/python -V", "linked": f"{linked}/.venv/bin/python -V"}
        for ran in forms:
            for cited in [*forms, "never-run"]:
                n += 1
                reply = folder / "build" / f"round-{n}.md"
                c = forms["linked"].replace("-V", "-h") if cited == "never-run" else forms[cited]
                reply.write_text(f"x\n\n## Evidence\n\n$ {c}\n")
                f.evidence._record_evidence(root, folder, reply, "s", "build", [{"command": forms[ran], "exit": 0, "why": None, "output": ""}])
                p = f.evidence.evidence_problems(root, folder, reply, "builder")
                print(label, "ran", ran, "cited", cited, "->", "accepted" if not p else "refused: " + p[0].split(": ", 1)[1][:90])
        for shape in (f"{linked}/.venv/bin/python", f"{linked}/.venv/", f"{linked}/../out/bin", f"{t}/link/out/bin", "/usr/bin/env", f"{linked}"):
            a, b = f._placeholders(shape, root), r.placeholders(shape, root, repo)
            print("  ", shape.replace(str(t), "T"), "=>", a.replace(str(t), "T"), "| copies agree" if a == b else f"| core: {b}")
    park = ("PARKED: gate\nROUND: 1\nRESOURCE: db\x1b\nHOLDER: h\x07\nSINCE: 2026-11-21T15:00:00Z\nRETRY: 2026-11-21T15:05:00Z\n"
            "DEADLINE: 2026-11-21T16:00:00Z\nATTEMPTS: 1\n\n- NOTE: busy\x1b[2J \x07until\x9b noon\n- NOTE: plain note\n")
    print("factory notes", repr(f.parking.read_park(park)["notes"]))
    print("core notes", repr(r.read_park(park)["notes"]))
    EOF
    uv run --quiet --group dev python "$S/e2e.py" "$PWD"
Exit: 0
Output:
       T/link/repo/.claude/worktrees/001-x/.venv/bin/python => <path-to-clone>/.claude/worktrees/001-x/.venv/bin/python | copies agree
       T/link/repo/.claude/worktrees/001-x/.venv/ => <path-to-clone>/.claude/worktrees/001-x/.venv/ | copies agree
       T/link/repo/.claude/worktrees/001-x/../out/bin => <path-to-clone>/.claude/worktrees/out/bin | copies agree
       T/link/out/bin => <tmp>/tmpaf5mvw76/link/out/bin | copies agree
       /usr/bin/env => /usr/bin/env | copies agree
       T/link/repo/.claude/worktrees/001-x => <path-to-clone>/.claude/worktrees/001-x | copies agree
    link-into-subfolder ran direct cited direct -> accepted
    link-into-subfolder ran direct cited linked -> accepted
    link-into-subfolder ran direct cited never-run -> refused: `<path-to-clone>/.claude/worktrees/001-x/.venv/bin/python -h`: the session never ran it; i
    link-into-subfolder ran linked cited direct -> accepted
    link-into-subfolder ran linked cited linked -> accepted
    link-into-subfolder ran linked cited never-run -> refused: `<path-to-clone>/.claude/worktrees/001-x/.venv/bin/python -h`: the session never ran it; i
       T/sub/.venv/bin/python => <path-to-clone>/.claude/worktrees/001-x/.venv/bin/python | copies agree
       T/sub/.venv/ => <path-to-clone>/.claude/worktrees/001-x/.venv/ | copies agree
       T/sub/../out/bin => <path-to-clone>/.claude/worktrees/out/bin | copies agree
       T/link/out/bin => <tmp>/tmpaf5mvw76/link/out/bin | copies agree
       /usr/bin/env => /usr/bin/env | copies agree
       T/sub => <path-to-clone>/.claude/worktrees/001-x | copies agree
    factory notes ['busy[2J until noon', 'plain note']
    core notes ['busy[2J until noon', 'plain note']

### Call 6

Command:
    uv run --quiet --group dev python <tmp>/tmp.llZ3f5ulQu/e2e.py <tmp>/tmp.llZ3f5ulQu/base
Exit: 0
Output:
       T/link/repo/.claude/worktrees/001-x/.venv/bin/python => <tmp>/tmpm7timhcu/link/repo/.claude/worktrees/001-x/.venv/bin/python | copies agree
       T/link/repo/.claude/worktrees/001-x/.venv/ => <tmp>/tmpm7timhcu/link/repo/.claude/worktrees/001-x/.venv/ | copies agree
       T/link/repo/.claude/worktrees/001-x/../out/bin => <path-to-clone>/.claude/worktrees/out/bin | copies agree
       T/link/out/bin => <tmp>/tmpm7timhcu/link/out/bin | copies agree
       /usr/bin/env => /usr/bin/env | copies agree
       T/link/repo/.claude/worktrees/001-x => <path-to-clone>/.claude/worktrees/001-x | copies agree
    link-into-subfolder ran direct cited direct -> accepted
    link-into-subfolder ran direct cited linked -> refused: `<tmp>/tmpm7timhcu/sub/.venv/bin/python -V`: the session never ran it
    link-into-subfolder ran direct cited never-run -> refused: `<tmp>/tmpm7timhcu/sub/.venv/bin/python -h`: the session never ran it
    link-into-subfolder ran linked cited direct -> refused: `<path-to-clone>/.claude/worktrees/001-x/.venv/bin/python -V`: the session never ran it
    link-into-subfolder ran linked cited linked -> accepted
    link-into-subfolder ran linked cited never-run -> refused: `<tmp>/tmpm7timhcu/sub/.venv/bin/python -h`: the session never ran it; it ran `<tmp>/tmpm7
       T/sub/.venv/bin/python => <tmp>/tmpm7timhcu/sub/.venv/bin/python | copies agree
       T/sub/.venv/ => <tmp>/tmpm7timhcu/sub/.venv/ | copies agree
       T/sub/../out/bin => <path-to-clone>/.claude/worktrees/out/bin | copies agree
       T/link/out/bin => <tmp>/tmpm7timhcu/link/out/bin | copies agree
       /usr/bin/env => /usr/bin/env | copies agree
       T/sub => <path-to-clone>/.claude/worktrees/001-x | copies agree
    factory notes ['busy\x1b[2J \x07until\x9b noon', 'plain note']
    core notes ['busy\x1b[2J \x07until\x9b noon', 'plain note']

### Call 7

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_hand_gate.py::test_a_linked_path_to_an_in_checkout_symlink_is_marked tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked tests/test_modules.py::test_a_park_s_control_characters_reach_no_reader tests/test_evidence_record.py::test_a_two_line_note_with_one_line_deleted_stays_unvouched tests/test_evidence_record.py::test_a_tampered_note_stays_a_stop_after_another_replys_run
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .....                                                                    [100%]
    5 passed in 2.64s

### Call 8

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
    E        +  where True = <function vouched at 0x107899d00>(PosixPath('<tmp>/pytest-of-<user>/pytest-3756/test_a_two_line_note_with_one_0/repo'), PosixPath('/private/var/folders/77/7hp7dy
    E        +    where <function vouched at 0x107899d00> = factory.vouched

    <tmp>/tmp.2wwnuVBK9o/tests/test_evidence_record.py:491: AssertionError
    =========================== short test summary info ============================
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.2wwnuVBK9o/tests/test_evidence_record.py::test_a_two_line_note_with_one_line_deleted_stays_unvouched
    1 failed in 4.65s

### Call 9

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/work/318-evidence-park-leftovers/runs/land-step.md
     M .sdlc/work/318-evidence-park-leftovers/runs/land-times.jsonl
     M .sdlc/work/318-evidence-park-leftovers/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/318-evidence-park-leftovers/build/land-1.gate.md

### Call 10

Command:
    uv run --quiet --group dev python <tmp>/tmp.llZ3f5ulQu/e2e.py "$PWD"
Exit: 0
Output:
       T/link/repo/.claude/worktrees/001-x/.venv/bin/python => <path-to-clone>/.claude/worktrees/001-x/.venv/bin/python | copies agree
       T/link/repo/.claude/worktrees/001-x/.venv/ => <path-to-clone>/.claude/worktrees/001-x/.venv/ | copies agree
       T/link/repo/.claude/worktrees/001-x/../out/bin => <path-to-clone>/.claude/worktrees/out/bin | copies agree
       T/link/out/bin => <tmp>/tmp1rb0x1we/link/out/bin | copies agree
       /usr/bin/env => /usr/bin/env | copies agree
       T/link/repo/.claude/worktrees/001-x => <path-to-clone>/.claude/worktrees/001-x | copies agree
    link-into-subfolder ran direct cited direct -> accepted
    link-into-subfolder ran direct cited linked -> accepted
    link-into-subfolder ran direct cited never-run -> refused: `<path-to-clone>/.claude/worktrees/001-x/.venv/bin/python -h`: the session never ran it; i
    link-into-subfolder ran linked cited direct -> accepted
    link-into-subfolder ran linked cited linked -> accepted
    link-into-subfolder ran linked cited never-run -> refused: `<path-to-clone>/.claude/worktrees/001-x/.venv/bin/python -h`: the session never ran it; i
       T/sub/.venv/bin/python => <path-to-clone>/.claude/worktrees/001-x/.venv/bin/python | copies agree
       T/sub/.venv/ => <path-to-clone>/.claude/worktrees/001-x/.venv/ | copies agree
       T/sub/../out/bin => <path-to-clone>/.claude/worktrees/out/bin | copies agree
       T/link/out/bin => <tmp>/tmp1rb0x1we/link/out/bin | copies agree
       /usr/bin/env => /usr/bin/env | copies agree
       T/sub => <path-to-clone>/.claude/worktrees/001-x | copies agree
    factory notes ['busy[2J until noon', 'plain note']
    core notes ['busy[2J until noon', 'plain note']

