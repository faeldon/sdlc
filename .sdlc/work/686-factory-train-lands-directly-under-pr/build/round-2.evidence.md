# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1a25e510-2c7e-404f-a615-d43b4d86800e
Task: rework

### Call 1

Command:
    cat .sdlc/work/686-factory-train-lands-directly-under-pr/reviews/round-1/verified.md; grep -n "def _direct_resume" -A30 plugins/factory/scripts/landing.py; grep -n "^def \|^class " tests/test_land_direct_train.py | tail -12; git diff --stat; git status --short
Exit: 0
Output:
     plugins/factory/scripts/landing.py    | 237 +++++++++++++++++++++++++++++-----
     plugins/factory/scripts/train.py      |  80 +++++++++++-
     plugins/factory/skills/land/SKILL.md  |   3 +
     plugins/factory/skills/land/pr.md     |  16 ++-
     plugins/factory/skills/land/resume.md |   3 +-
     scripts/closing.py                    |  76 +++++++----
     11 files changed, 394 insertions(+), 85 deletions(-)
     M AGENTS.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/pr.md
     M plugins/factory/skills/land/resume.md
     M scripts/closing.py
    ?? .sdlc/work/686-factory-train-lands-directly-under-pr/
    ?? tests/test_land_direct_train.py

### Call 2

Command:
    cat >> tests/test_land_direct_train.py <<'EOF'


    def _marked(root) -> None:
        """The first change marked as handed to a direct close, with nothing recorded by close: a kill
        between the mark and close's own record."""
        path = factory.train.train_path(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state["changes"]["001-aa"]["direct"] = {"commits": 1}
        path.write_text(json.dumps(state), encoding="utf-8", newline="\n")


    def test_a_mark_close_has_no_record_of_is_cleared_and_closed_afresh(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R11: a marked change whose `close --check` shows no record has its mark cleared, and the
        step goes on as a first direct close: `--way direct` with `--check`'s key, landed."""
        root = _direct_train(tmp_path, capsys)
        reading = _at_close(root, capsys)
        _marked(root)
        calls = lp._spy(monkeypatch)
        code, out = lp._close(reading, capsys)
        assert code == 0, out
        closes = _closes(calls)
        assert len(closes) == 1 and closes[0][:5] == ["close", "001", "--way", "direct", "--approved"]
        mine = factory.read_train(root)["changes"]["001-aa"]
        assert mine["landed"] and "direct" not in mine, mine
        assert "Close 001-aa" in lp._git(remote, "log", "--format=%s", "main")


    def test_a_mark_whose_check_won_t_read_is_kept(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R11: a marked change whose `close --check` can't be read keeps its mark, closes nothing,
        and stops naming `/sdlc:close <NNN>`."""
        root = _direct_train(tmp_path, capsys)
        reading = _at_close(root, capsys)
        _marked(root)
        monkeypatch.setattr(landing, "_close_check", lambda main, num: (1, None, "no JSON here"))
        calls = lp._spy(monkeypatch)
        there = lp._git(remote, "rev-parse", "main")
        code, out = lp._close(reading, capsys)
        assert code == 1 and out["way_on"] == "/sdlc:close 001", out
        assert "no JSON here" in out["refusals"][0], out
        assert not _closes(calls) and lp._git(remote, "rev-parse", "main") == there
        assert factory.read_train(root)["changes"]["001-aa"]["direct"] == {"commits": 1}
    EOF
    uv run --group dev pytest tests/test_land_direct_train.py -q -k "afresh or won_t_read" 2>&1 | grep -E "^(FAILED|E  +[A-Z]|[0-9]+ (passed|failed))"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: {'change': '001-aa', 'refusals': ['<tmp>/pytest-of-<user>/pytest...rk_close_has_no_recor0/host/.claude/worktrees/001-aa has uncommitted or untracked files'], 'way
    FAILED tests/test_land_direct_train.py::test_a_mark_close_has_no_record_of_is_cleared_and_closed_afresh
    1 failed, 1 passed, 30 deselected in 5.59s

### Call 3

Command:
    python3 - <<'EOF'
    p='tests/test_land_direct_train.py'
    s=open(p).read()
    old='''def _marked(root) -> None:
        """The first change marked as handed to a direct close, with nothing recorded by close: a kill
        between the mark and close's own record."""
        path = factory.train.train_path(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state["changes"]["001-aa"]["direct"] = {"commits": 1}
        path.write_text(json.dumps(state), encoding="utf-8", newline="\\n")
    '''
    new='''def _marked(reading, capsys, monkeypatch) -> None:
        """The first change's direct close killed once the train has marked it, before close runs:
        the mark written, nothing recorded by close."""
        real = factory._sdlc

        def killed(args, cwd, **more):
            if args[0] == "close" and "--check" not in args:
                raise Stopped()
            return real(args, cwd, **more)

        with monkeypatch.context() as m:
            m.setattr(factory, "_sdlc", killed)
            with pytest.raises(Stopped):
                lp._close(reading, capsys)
    '''
    assert old in s; s=s.replace(old,new)
    s=s.replace('''    reading = _at_close(root, capsys)
        _marked(root)
        calls = lp._spy(monkeypatch)
        code, out = lp._close(reading, capsys)
        assert code == 0, out''','''    reading = _at_close(root, capsys)
        _marked(reading, capsys, monkeypatch)
        assert factory.read_train(root)["changes"]["001-aa"]["direct"] == {"commits": 1}
        calls = lp._spy(monkeypatch)
        code, out = lp._close(reading, capsys)
        assert code == 0, out''')
    s=s.replace('''    reading = _at_close(root, capsys)
        _marked(root)
        monkeypatch.setattr''','''    reading = _at_close(root, capsys)
        _marked(reading, capsys, monkeypatch)
        monkeypatch.setattr''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_land_direct_train.py -q -k "afresh or won_t_read" 2>&1 | grep -E "^(FAILED|E  +[A-Z]|[0-9]+ (passed|failed))"
Exit: 0
Stages: 0 0
Output:
    2 passed, 30 deselected in 7.40s

### Call 4

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -k "afresh or won_t_read" 2>&1 | grep -E "^(FAILED|E  +[A-Z]|[0-9]+ (passed|failed))"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: {'change': '001-aa', 'refusals': ['tten.\
    E         Written.\
    E         Written.\
    E         Written.\
    E         No findings recorded."
    E       AssertionError: {'change': '001-aa', 'refusals': ['time: plugin=2.3.0",
    FAILED tests/test_land_direct_train.py::test_a_mark_close_has_no_record_of_is_cleared_and_closed_afresh
    FAILED tests/test_land_direct_train.py::test_a_mark_whose_check_won_t_read_is_kept
    2 failed, 30 deselected in 6.77s

### Call 5

Command:
    git diff --quiet plugins/factory/scripts/landing.py; uv run --group dev ruff check tests/test_land_direct_train.py plugins && uv run --group dev ruff format --check tests/test_land_direct_train.py plugins | tail -1 && uv run --group dev pytest tests/test_land_direct_train.py -q 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    71 files already formatted
    32 passed in 54.89s

