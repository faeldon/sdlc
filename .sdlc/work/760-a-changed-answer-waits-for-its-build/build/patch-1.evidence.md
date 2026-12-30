# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 394ad1fe-b2e1-4868-89c9-0ebd3072869b
Task: patch

### Call 1

Command:
    grep -vE "^remote-gate-time" .sdlc/work/760-a-changed-answer-waits-for-its-build/build/land-1.gate.md | grep -E "FAILED|ERROR|Error|assert|^E " | head -40; wc -l .sdlc/work/760-a-changed-answer-waits-for-its-build/build/land-1.gate.md
Exit: 0
Output:
                assert code == 0 and entry["signals"] == [said], entry
                assert entry["signal_kinds"] == ["unbuilt"] and out["clear"] is False, out
        >       assert out["batch"][0]["signals"] == [] and out["clear"] is True, out
        E       AssertionError: {'batch': [{'change': '001-kept', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_an_unbuilt_answer_is_a_si0/host', 'decision': 'READY', 'impact': 'minor', ...}], 'excluded': [], 'over_limit': [], 'cle
        E       assert (['answers the... builds them'] == []
        tests/test_land.py:1701: AssertionError
        FAILED tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself - AssertionError: {'batch': [{'change': '001-kept', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_an_unbuilt_answer_is_a_si0/ho
        assert (['answers the... builds them'] == []
        FAILED tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself - AssertionError: {'batch': [{'change': '001-kept', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_an_unbuilt_answer_is_a_si0/ho
          96 .sdlc/work/760-a-changed-answer-waits-for-its-build/build/land-1.gate.md

### Call 2

Command:
    grep -n "def test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself" tests/test_land.py
Exit: 0
Output:
    1680:def test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself(

### Call 3

Command:
    sed -n 1640,1705p tests/test_land.py
Exit: 0
Output:
        L = factory.landing
        root, folder = _checked_alone(tmp_path, monkeypatch)
        (folder / "decisions.md").write_text(
            "# Decisions\n\n- [x] D1 (code round 1, default): Page at 50? → decided: 100\n",
            encoding="utf-8",
            newline="\n",
        )
        code, out = _run(capsys, L.cmd_land_check, root, [])
        entry = out["batch"][0]
        said = "answers the build doesn't follow: D1: /sdlc-factory:build 001 builds them"
        assert code == 0 and entry["signals"] == [said], entry
        assert entry["signal_kinds"] == ["unbuilt"] and out["clear"] is False, out
        (folder / "build").mkdir(exist_ok=True)
        (folder / "build" / "round-2.md").write_text("- BUILT: D1: pages at 100\n", encoding="utf-8")
        code, out = _run(capsys, L.cmd_land_check, root, [])
        assert out["batch"][0]["signals"] == [] and out["clear"] is True, out

        written = set()
        for kind, text in (("ask", "BASE-TREE: " + "b" * 40 + "\n"), ("stop", "STOP\nWHY: red\n")):
            path = factory.patch_path(folder, 1, kind)

### Call 4

Command:
    sed -n 1705,1740p tests/test_land.py
Exit: 0
Output:
        `yes, with a change`."""
        import inspect

        L = factory.landing
        _verdict_alone(monkeypatch)

        def stop(folder: Path) -> str:
            out = L.land_verdict(tmp_path, folder, {}, 1)
            assert out["next"] == "stop", out
            return "; ".join(out["problems"])

        said = {}
        red = tmp_path / "001-red"
        _land_round(red, 1)
        monkeypatch.setattr(L, "_land_gate_state", lambda *a, **k: {"current": "FAIL", "exit": 2})
        said["gate"] = stop(red)
        monkeypatch.setattr(L, "_land_gate_state", lambda *a, **k: None)
        checks = tmp_path / "002-checks"
        _land_round(checks, 1)
        (checks / "checks.md").write_text("# Checks\n", encoding="utf-8")

### Call 5

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    old = '''    it clears it. A patch round that stopped is one too, until a later round is done."""
        L = factory.landing
        root, folder = _checked_alone(tmp_path, monkeypatch)
        (folder / "decisions.md").write_text(
            "# Decisions\\n\\n- [x] D1 (code round 1, default): Page at 50? → decided: 100\\n",
            encoding="utf-8",
            newline="\\n",
        )'''
    new = '''    it clears it (a kept default: a changed one waits for a build sent it, 760). A patch round
        that stopped is one too, until a later round is done."""
        L = factory.landing
        root, folder = _checked_alone(tmp_path, monkeypatch)
        kept = factory.run_records.KEPT_ANSWER
        (folder / "decisions.md").write_text(
            f"# Decisions\\n\\n- [x] D1 (code round 1, default): Page at 50? → decided: {kept}\\n",
            encoding="utf-8",
            newline="\\n",
        )'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev ruff format --check tests/test_land.py; uv run --group dev pytest -q tests/test_land.py -k "test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    1 file already formatted
    .                                                                        [100%]
    1 passed, 85 deselected in 0.46s
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 6

Command:
    grep -n 'if rounds.get(d\["id"\], 0) > (int(raised.group(1)) if raised else 0):' plugins/factory/scripts/factory.py
Exit: 0
Output:
    4819:            if rounds.get(d["id"], 0) > (int(raised.group(1)) if raised else 0):

### Call 7

Command:
    uv run --group dev pytest -q tests/test_land.py -k "test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert (['answers the... builds them'] == []
    1 failed, 85 deselected in 0.51s

### Call 8

Command:
    uv run --group dev pytest -q tests/test_land.py -k "test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed, 85 deselected in 0.24s

### Call 9

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 760 2>&1 | grep -vE "^remote-gate-time" | grep -E "passed|failed|FAILED|Validation|red|green" | tail -8
Exit: 0
Stages: 0 0 0 0
Output:
    8 passed, 783 deselected in 1.47s
    Remote gate passed: run 52866829582
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    ✔ Validation passed
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    ✔ Validation passed

