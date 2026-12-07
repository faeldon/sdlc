# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 47daeb37-dc38-416f-9d77-9a06e9c25be1
Task: rework

### Call 1

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k tampered_note 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: a tampered note is never vouched again
    E       assert not True
    E        +  where True = <function vouched at 0x1074545e0>(PosixPath('<tmp>/pytest-of-<user>/pytest-3068/test_a_tampered_note_stays_a_s0/repo'), PosixPath('/private/var/folders/77/7hp7dy
    E        +    where <function vouched at 0x1074545e0> = factory.vouched
    1 failed, 41 deselected in 0.55s

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    s = p.read_text()
    a = """    path. Each version is vouched in the records ledger before it is written, and written
        unvouched when the ledger can't take it, since an unvouched note is a stop and silence isn't
        (298 R4). A note that can't be written is left: a reply with no record is a stop without it.\"\"\"
        path = folder / UNRECORDED
        rel = target.relative_to(folder).as_posix()
        try:
            lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
            lines = [line for line in lines if not line.startswith(f"{rel}: ")]
            if why is not None:
                said = factory._own_folder(f"{rel}: {' '.join(why.split())}", folder.name)
                lines.append(factory._placeholders(said, root))
            if lines or path.is_file():
                text = "".join(f"{line}\\n" for line in lines)
                with contextlib.suppress(OSError):
                    factory._vouch(root, folder, path, text)
    """
    b = """    path. Each version is vouched in the records ledger before it is written, and written
        unvouched when the ledger can't take it, since an unvouched note is a stop and silence isn't
        (298 R4). A note there that the ledger doesn't vouch for stays unvouched when rewritten, so
        the stop it is survives another reply's run, but for one whose every line was this reply's
        own (its vouch failed): this run's outcome replaces all of it. A note that can't be written
        is left: a reply with no record is a stop without it.\"\"\"
        path = folder / UNRECORDED
        rel = target.relative_to(folder).as_posix()
        try:
            old = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
            lines = [line for line in old if not line.startswith(f"{rel}: ")]
            trusted = (
                not path.exists()
                or factory.vouched(root, folder, path)
                or (bool(old) and not lines)
            )
            if why is not None:
                said = factory._own_folder(f"{rel}: {' '.join(why.split())}", folder.name)
                lines.append(factory._placeholders(said, root))
            if lines or path.is_file():
                text = "".join(f"{line}\\n" for line in lines)
                if trusted:
                    with contextlib.suppress(OSError):
                        factory._vouch(root, folder, path, text)
    """
    assert s.count(a) == 1
    p.write_text(s.replace(a, b))
    EOF
    uv run --group dev ruff format plugins/factory/scripts/evidence.py && uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_edits.py 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted
    50 passed in 30.50s

### Call 3

Command:
    grep -n "onto=\"main\"\|onto=\"main\")\|outside a train\|no train" tests/test_train.py tests/test_land.py tests/*.py | head -15
Exit: 0
Output:
    tests/test_train.py:2110:    code, out = _run(capsys, factory.landing.cmd_resolve, tree, "001", False, onto="main")
    tests/test_train.py:2377:    readings = iter([_step("stack", onto="main"), {"next": "done"}])
    tests/test_train.py:2660:    assert code == 1 and "no train --run is under way" in out["refusals"][0], out
    tests/test_train.py:3615:    assert code == 1 and "no train under way names" in out["refusals"][0], out
    tests/test_land.py:2927:    code, out = _run(capsys, factory.landing.cmd_resolve, tree, "001", False, onto="main")
    tests/test_land.py:2996:    """147 R13: outside a train, `--onto` takes the base branch alone, by name or by its tip, and
    tests/test_land.py:2998:    no train state and opens no landing round; any other commit is refused."""
    tests/test_land.py:3010:    code, out = _run(capsys, factory.landing.cmd_resolve, tree, "001", False, onto="main")
    tests/test_land.py:3015:    assert factory.read_train(root) is None, "no train state written"
    tests/test_land.py:3089:    _git(tree, "rebase", "-q", "main")  # by hand, outside a train
    tests/test_land.py:3616:    """270 R8: outside a train, a base that moved by the register alone still stops the close:
    tests/test_autopilot.py:121:    assert not (common / factory.landing.TRAIN_STATE).exists(), "no train begun"
    tests/test_board.py:2565:    `unattended`; an ejected train card and a landing outside a train never do."""
    tests/test_board.py:2614:    """167 R10: with no train card under way, the board never tries the run lock."""
    tests/test_board.py:2620:    assert calls == [], "the lock was tried with no train under way"

### Call 4

Command:
    sed -n 2905,2945p tests/test_land.py
Exit: 0
Output:
        (_folder(tree) / "reviews" / "land-1").mkdir(parents=True)
        code, out = _run(capsys, factory.landing.cmd_resolve, tree, "001", False, onto="main")
        assert out["state"] == "conflict" and ".sdlc/work/inbox.md" in out["conflicted"], out
        (tree / ".sdlc" / "work" / "inbox.md").write_text(OWN.replace(*edit), encoding="utf-8")
        return root, tree


    @needs_uv
    def test_a_landing_resolution_never_keeps_the_change_s_own_seeds(tmp_path, capsys) -> None:
        """109 R13, the 104 case: the base branch tagged the change's seed `[building]` while its ship
        deleted it, and the builder's resolution kept it. `resolve --continue` deletes every entry the
        change's `idea:` and `fixes:` name, by id, and leaves the rest byte for byte."""
        edit = ("[2026-11-17-6] [idea]", "[2026-11-17-6] [building]")
        root, tree = _resolving(tmp_path, capsys, edit)
        code, out = _run(capsys, factory.landing.cmd_resolve, tree, "001", True)
        assert (code, out["state"]) == (0, "resolved"), out
        assert out["dropped"] == ["2026-11-17-5", "2026-11-17-6", "2026-11-17-7"], out
        landed = _git(tree, "show", "HEAD:.sdlc/work/inbox.md") + "\n"
        assert (
            landed == "# Ideas\n\n> The register.\n\n## [2026-11-17-8] [nit] A nit no change "

### Call 5

Command:
    uv run --group dev pytest -q -n 3 tests/test_land.py tests/test_train.py -k "cant_be_vouched or outside_a_train_keep or status_cant_be_read" 2>&1 | grep -E "^E  |passed|failed" | head -10
Exit: 0
Output:
    3 passed in 24.17s

### Call 6

Command:
    cp plugins/factory/scripts/landing.py /tmp/landing298.bak && python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); s = p.read_text()
    s = s.replace("""    entries = _status_entries(root)
        if entries is None:
            return _land_refused(root, folder, {}, "git status failed in the change's worktree")
    """, """    entries = _status_entries(root) or []
    """, 1)
    s = s.replace("            if named is not None\n            else f\"worktree, then sdlc.py", "            if True\n            else f\"worktree, then sdlc.py", 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 2 tests/test_land.py tests/test_train.py -k "outside_a_train_keep or status_cant_be_read" 2>&1 | tail -3; cp /tmp/landing298.bak plugins/factory/scripts/landing.py && git diff --stat plugins/factory/scripts/landing.py
Exit: 0
Output:
    FAILED tests/test_land.py::test_conflict_markers_outside_a_train_keep_their_words
    FAILED tests/test_train.py::test_resolve_continue_refuses_when_status_cant_be_read
    2 failed in 18.88s
     plugins/factory/scripts/landing.py | 144 ++++++++++++++++++++++++-------------
     1 file changed, 94 insertions(+), 50 deletions(-)

### Call 7

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    390 files already formatted

### Call 8

Command:
    uv run --group dev pytest -q -n auto tests/test_land.py tests/test_train.py tests/test_evidence_record.py tests/test_factory_edits.py tests/test_modules.py tests/test_records_ledger.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 13%]
    ........................................................................ [ 27%]
    ........................................................................ [ 41%]
    ....................................................s................... [ 55%]
    ........................................................................ [ 69%]
    ........................................................................ [ 83%]
    ........................................................................ [ 96%]
    ................                                                         [100%]
    519 passed, 1 skipped in 395.19s (0:06:35)

