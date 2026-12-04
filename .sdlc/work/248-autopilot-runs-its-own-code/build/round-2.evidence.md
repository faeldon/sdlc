# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bf3b0948-1451-4d6b-9c28-6816926cb8d5
Task: rework

### Call 1

Command:
    cat .sdlc/work/248-autopilot-runs-its-own-code/reviews/round-1/verified.md | head -40; sed -n '/^def land_batch/,/^def pushed/p' plugins/factory/scripts/autopilot.py; grep -n "TRAIN_COMMANDS = {" -A8 plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        if stopped:
            results.append(run_step(main, list(TRAIN_COMMANDS["stop"]), main))
            for name in batch:
                if name not in landed and name not in held:
                    held[name] = f"the train stopped at {stopped.get('next')}: {stopped.get('reason')}"
        return {"held": held, "landed": landed, "results": results, "kinds": kinds,
                "stacked": len(batch) > 1,
                "cancelled": (stopped or {}).get("next") == "cancel"}  # fmt: skip


    def pushed(main: Path, name: str) -> bool:
    111:TRAIN_COMMANDS = {
    112-    "check": ("land-check", "{ids}"),
    113-    "begin": ("train", "--begin", "{ids}", "--by", "autopilot"),
    114-    "run": ("train", "--run"),
    115-    "stop": ("train", "--stop"),
    116-    "cancel": ("train", "--cancel"),
    117-}
    118-
    119-

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py"); s = p.read_text()
    old = '''def _a_change_editing(tmp_path, monkeypatch, edit: str) -> list[str]:
        root = _change(tmp_path)
        _git(root, "checkout", "-q", "main")
        _own_root(root, monkeypatch)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "the factory")
        _git(root, "checkout", "-q", NAME)
        _git(root, "merge", "-q", "main")
        (root / edit).write_text("# changed\\n", encoding="utf-8")
    '''
    new = '''def _a_change_editing(tmp_path, monkeypatch, *edits: str) -> list[str]:
        root = _change(tmp_path)
        _git(root, "checkout", "-q", "main")
        _own_root(root, monkeypatch)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "the factory")
        _git(root, "checkout", "-q", NAME)
        _git(root, "merge", "-q", "main")
        for edit in edits:
            (root / edit).write_text("# changed\\n", encoding="utf-8")
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    s += '''

    SIX = [f"plugins/factory/scripts/m{n}.py" for n in range(6)]


    def test_the_running_code_cause_names_five_paths_at_most(tmp_path, monkeypatch) -> None:
        """248 R2: six paths of the running code touched, five named in the cause."""
        causes = _a_change_editing(tmp_path, monkeypatch, *SIX)
        (mine,) = [c for c in causes if c.startswith(RUNS_IT)]
        named = [p for p in SIX if p in mine]
        assert named == SIX[:5], mine


    def test_the_code_changed_reason_names_five_files_at_most(tmp_path, monkeypatch) -> None:
        """248 R5: six files of the running code added under a run, all six read as changed, five
        named in the run's end reason."""
        own = _own_root(tmp_path, monkeypatch)
        state = {"code": ap.code_digests()}
        for path in SIX:
            (tmp_path / path).write_text("# new\\n", encoding="utf-8")
        moved = ap.code_changed(state)
        assert moved == [f"factory/scripts/m{n}.py" for n in range(6)], moved
        reason = ap.end_reason({"code_changed": moved})
        assert reason == f"{ap.CODE_CHANGED}: {', '.join(moved[:5])}", reason
        assert (own / "scripts" / "factory.py").is_file()


    def test_a_train_in_flight_is_cancelled_once_when_the_code_changes(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """248 R5: the code changes while a train runs: the loop runs `train --cancel` exactly once,
        and nothing starts after it but the train's own end."""
        root, own = _own_repo(tmp_path, monkeypatch)
        steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
        steps.items = SEEDS[:1]
        told = threading.Event()
        real_wait = ap.wait
        # The loop wakes often, as it would when another change's step ends beside the train.
        monkeypatch.setattr(ap, "wait", lambda fs, timeout=None, return_when=None: real_wait(
            fs, timeout=0.05, return_when=return_when))  # fmt: skip

        def train(argv, cwd):
            if argv[1] == "--run":
                (own / "scripts" / "factory.py").write_text("# landed by hand\\n", encoding="utf-8")
                assert told.wait(10), "the loop never cancelled the train"
            if argv[1] == "--cancel":
                told.set()

        steps.hooks["train"] = train
        real_reply = steps.reply

        def reply(argv, cwd):
            if argv[:2] == ["train", "--run"]:
                return {"landed": [], "ejected": [], "stopped": {"next": "cancel", "reason": "x"}}
            return real_reply(argv, cwd)

        steps.reply = reply
        _begin(root, capsys)
        code, out = _loop(root, capsys)
        assert out["reason"].startswith(ap.CODE_CHANGED), out
        cancels = [i for i, (_, a) in enumerate(steps.log) if a == ["train", "--cancel"]]
        assert len(cancels) == 1, steps.log
        after = [a for _, a in steps.log[cancels[0] + 1 :]]
        assert all(a[0] == "train" and a[1] != "--begin" for a in after), after
        assert not out["landed"], out
    '''
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file left unchanged
    [This command modified 1 file you've previously read: tests/test_autopilot.py. Call Read before editing.]

### Call 3

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "five_paths_at_most or five_files_at_most or cancelled_once_when_the_code_changes"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 90 deselected in 1.35s

### Call 4

Command:
    F=plugins/factory/scripts/autopilot.py && cp $F /tmp/248-autopilot.bak && python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/autopilot.py"); s = p.read_text()
    for old, new in [("', '.join(runs[:5])", "', '.join(runs)"), ("', '.join(moved[:5])", "', '.join(moved)"),
                     ('                if "train" in running:\n                    run_step(main, list(TRAIN_COMMANDS["cancel"]), main)\n',
                      '                if "train" in running and not state.get("code_changed"):\n                    run_step(main, list(TRAIN_COMMANDS["cancel"]), main)\n')]:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "five_paths_at_most or five_files_at_most or cancelled_once_when_the_code_changes" 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed"; cp /tmp/248-autopilot.bak $F && git diff --stat
Exit: 0
Output:
    FAILED tests/test_autopilot.py::test_the_running_code_cause_names_five_paths_at_most
    FAILED tests/test_autopilot.py::test_the_code_changed_reason_names_five_files_at_most
    FAILED tests/test_autopilot.py::test_a_train_in_flight_is_cancelled_once_when_the_code_changes
    3 failed, 90 deselected in 11.25s
     AGENTS.md                                 |   4 +-
     plugins/factory/README.md                 |  14 +-
     plugins/factory/scripts/autopilot.py      | 104 +++++++++++-
     plugins/factory/skills/autopilot/SKILL.md |   6 +-
     tests/test_autopilot.py                   | 253 +++++++++++++++++++++++++++++-
     5 files changed, 366 insertions(+), 15 deletions(-)

### Call 5

Command:
    uv run --group dev pytest -q -n 4 tests/test_autopilot.py tests/test_modules.py tests/test_windows.py tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 28%]
    ........................................................................ [ 37%]
    ........................................................................ [ 46%]
    ........................................................................ [ 56%]
    ........................................................................ [ 65%]
    ........................................................................ [ 74%]
    ........................................................................ [ 84%]
    ........................................................................ [ 93%]
    ..................................................                       [100%]
    770 passed in 40.42s

### Call 6

Command:
    uv run --group dev ruff check plugins/factory/scripts/autopilot.py tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 7

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

