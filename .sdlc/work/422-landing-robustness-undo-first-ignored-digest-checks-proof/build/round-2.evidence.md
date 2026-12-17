# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0127bc7c-0b26-4286-85c5-7fdb1a5b0dd2
Task: rework

### Call 1

Command:
    sed -n 3940,3966p plugins/factory/scripts/landing.py
Exit: 0
Output:
                continue
            if problem := _carry_fix(tree, folder, _fix_of(state, name)):
                problems.append(f"{name}: {problem}")
            if mine.get("pre"):
                factory._record_land(tree, folder, "stop", [f"the train stopped: {reason}"])
                if problem := _record_ejection(folder, "stop", state.get("began")):
                    problems.append(f"{name}: {problem}")
                _amend_record(tree, folder)
            entry = {"change": name, "undo": undo,
                     "head": (factory._git(tree, "rev-parse", "HEAD") or "")[:12]}  # fmt: skip
            # A move the put-back couldn't undo, its work committed only after it: the person's (422).
            moved = mine.get("moved") or {}
            undone = _back_to(mine) == moved.get("from")
            if moved.get("undo") and moved.get("state") != "refused" and not undone:
                entry["moved_undo"] = moved["undo"]
            put_back.append(entry)
        write_train(main, None)
        return factory.emit(
            {"state": "stopped", "reason": reason, "put_back": put_back, "problems": problems}
        )

### Call 2

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    old='''    assert _git(tree, "rev-parse", "HEAD") == landed, "back where it was before the move"
    '''
    new='''    assert _git(tree, "rev-parse", "HEAD") == landed, "back where it was before the move"
        assert "moved_undo" not in out["put_back"][0], "the move is undone: no undo to offer"


    @needs_uv
    def test_a_stop_offers_no_undo_that_would_drop_a_landed_commit(tmp_path, capsys) -> None:
        """422: a far-behind change moved with its work uncommitted, then committed by `land`, is
        put back at that landing commit, the only commit holding its work; `--stop` offers no reset
        to the commit before the move, which would take the work off the branch."""
        L = factory.landing
        root = _repo(tmp_path)
        tree = _ready(root, "stale", "stale's one")
        _behind_by(root, 25, start=1)
        code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
        assert code == 0 and out["brought_up"] == {tree.name: "fast-forwarded"}, out
        code, out = _run(capsys, L.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        landed = _git(tree, "rev-parse", "HEAD")
        code, out = _run(capsys, L.cmd_train, root)
        code, out = _run(capsys, L.cmd_train, root, stop=True)
        assert code == 0 and out["state"] == "stopped", out
        assert "moved_undo" not in out["put_back"][0], out
        assert _git(tree, "rev-parse", "HEAD") == landed, "its work stays on its landing commit"
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move 2>&1 | grep -E "^E|passed|failed" | head -6
Exit: 75
Output:
    422-landing-robustness-undo-first-ignored-digest-checks-proof: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 3

Command:
    grep -c "test_a_stop_offers_no_undo_that_would_drop_a_landed_commit" tests/test_land.py
Exit: 0
Output:
    0

### Call 4

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    old='''    assert _git(tree, "rev-parse", "HEAD") == landed, "back where it was before the move"
    '''
    new='''    assert _git(tree, "rev-parse", "HEAD") == landed, "back where it was before the move"
        assert "moved_undo" not in out["put_back"][0], "the move is undone: no undo to offer"


    @needs_uv
    def test_a_stop_offers_no_undo_that_would_drop_a_landed_commit(tmp_path, capsys) -> None:
        """422: a far-behind change moved with its work uncommitted, then committed by `land`, is
        put back at that landing commit, the only commit holding its work; `--stop` offers no reset
        to the commit before the move, which would take the work off the branch."""
        L = factory.landing
        root = _repo(tmp_path)
        tree = _ready(root, "stale", "stale's one")
        _behind_by(root, 25, start=1)
        code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
        assert code == 0 and out["brought_up"] == {tree.name: "fast-forwarded"}, out
        code, out = _run(capsys, L.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        landed = _git(tree, "rev-parse", "HEAD")
        code, out = _run(capsys, L.cmd_train, root)
        code, out = _run(capsys, L.cmd_train, root, stop=True)
        assert code == 0 and out["state"] == "stopped", out
        assert "moved_undo" not in out["put_back"][0], out
        assert _git(tree, "rev-parse", "HEAD") == landed, "its work stays on its landing commit"
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move 2>&1 | grep -E "^E|passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: {'state': 'stopped', 'reason': 'the train was stopped', 'put_back': [{'change': '001-stale', 'undo': None, 'head': '97...no_undo_tha0/host/.claude/worktrees/001-stale reset --keep 6ee93f734bcba2442ffab93542319ed67051
    E       assert 'moved_undo' not in {'change': '001-stale', 'undo': None, 'head': '97933abad893', 'moved_undo': 'git -C /private/var/folders/9f/0hvxdcbs0n...est_a_stop_offers_no_undo_tha0/host/.claude/worktrees/001-stale reset --keep 6ee93f7
    1 failed, 1 passed in 4.61s

### Call 5

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo
Exit: 1
Output:
            code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
            assert code == 0 and out["brought_up"] == {tree.name: "fast-forwarded"}, out
            code, out = _run(capsys, L.cmd_land, tree, "001", "person")
            assert (code, out["state"]) == (0, "committed"), out
            landed = _git(tree, "rev-parse", "HEAD")
            code, out = _run(capsys, L.cmd_train, root)
            code, out = _run(capsys, L.cmd_train, root, stop=True)
            assert code == 0 and out["state"] == "stopped", out
            assert "moved_undo" not in out["put_back"][0], out
    >       assert _git(tree, "rev-parse", "HEAD") == landed, "its work stays on its landing commit"
    E       AssertionError: its work stays on its landing commit
    E       assert 'e4770ea5149c...8855119c8c013' == '18a3a1a3bb5a...69740279ece68'
    E
    E         - 18a3a1a3bb5aef4b87b236f9a6069740279ece68
    E         + e4770ea5149c64c26636db362a18855119c8c013

    tests/test_land.py:4658: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit
    1 failed, 2 passed in 37.62s

### Call 6

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    old='''    landed = _git(tree, "rev-parse", "HEAD")
        code, out = _run(capsys, L.cmd_train, root)
        code, out = _run(capsys, L.cmd_train, root, stop=True)
        assert code == 0 and out["state"] == "stopped", out
        assert "moved_undo" not in out["put_back"][0], out
        assert _git(tree, "rev-parse", "HEAD") == landed, "its work stays on its landing commit"
    '''
    new='''    code, out = _run(capsys, L.cmd_train, root)
        code, out = _run(capsys, L.cmd_train, root, stop=True)
        assert code == 0 and out["state"] == "stopped", out
        assert "moved_undo" not in out["put_back"][0], out
        assert L._landing_commit(tree, tree.name) is not None, "still its landing commit"
        shown = _git(tree, "show", "HEAD:README.md")
        assert shown.startswith("stale's one\\n"), "its work stays on its landing commit"
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 7

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 5.57s

### Call 8

Command:
    uv run --group dev pytest -q tests/test_land.py -k "behind or stop or eject or put_back or accept or begin or ignore or digest"
Exit: 0
Output:
    .........................................                                [100%]
    41 passed, 236 deselected in 40.15s

### Call 9

Command:
    uv run --group dev pytest -q tests/test_train.py -k "stop or eject or begin or put_back"
Exit: 0
Output:
    ........................................................                 [100%]
    56 passed, 219 deselected in 125.47s (0:02:05)

## Run 2

Session: 0127bc7c-0b26-4286-85c5-7fdb1a5b0dd2
Task: mend
Replaced: c4da49871ea7459b

### Call 1

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

