GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh
Build: 5b50fe400929b90c
Exit: 1
Seconds: 260.3
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    ........................................................................ [ 66%]
    ........................................................................ [ 67%]
    ........................................................................ [ 69%]
    ........................................................................ [ 70%]
    ........................................................................ [ 72%]
    ........................................................................ [ 74%]
    ........................................................................ [ 75%]
    ........................................................................ [ 77%]
    ........................................................................ [ 78%]
    ........................................................................ [ 80%]
    ........................................................................ [ 81%]
    ........................................................................ [ 83%]
    ........................................................................ [ 84%]
    ........................................................................ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 91%]
    ...........s...........................................F................ [ 92%]
    ........................................................................ [ 94%]
    ........................................................................ [ 95%]
    ........................................................................ [ 97%]
    ........................................................................ [ 98%]
    .........................................................                [100%]
    =================================== FAILURES ===================================
    _________________ test_a_landing_round_reasks_once_then_stops __________________
    [gw6] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/280-evidence-cleanup/.venv/bin/python
    
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-1967/popen-gw6/test_a_landing_round_reasks_on0')
    capsys = <_pytest.capture.CaptureFixture object at 0x10fe5ee40>
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10fdb50a0>
    
        @needs_uv
        def test_a_landing_round_reasks_once_then_stops(tmp_path, capsys, monkeypatch) -> None:
            """264 R8: a landing reply still unread after its one mend is `reask`, counted apart from every
            build round's; `land-reask` runs that role in a fresh session, writes over its reply under
            `reviews/land-<n>/`, records the landing step `mend`, and is refused out of turn, a second
            time, or under autopilot; after it, the round stops naming `/sdlc:ship`."""
            root, tree = _landing(tmp_path, capsys)
            folder = _folder(tree)
            reply = folder / "reviews" / "land-1" / "behaviour.md"
            reply.write_text(NO_EXIT, encoding="utf-8")
            (folder / "runs").mkdir(exist_ok=True)
            mended = folder / "runs" / "mended"
            mended.write_text("behaviour 1\nbehaviour 1 reask\n", encoding="utf-8")
            calls = _replies(monkeypatch, NO_EXIT)
            code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
            assert code == 1 and "not a reask for behaviour" in out["refusals"][0], "its mend is left"
            code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
            assert (out["next"], out["mend"], out["reask"]) == ("mend", ["behaviour"], []), out
            with mended.open("a", encoding="utf-8", newline="\n") as f:
                f.write("behaviour land-1\n")
            code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
            assert (out["next"], out["mend"], out["reask"]) == ("reask", [], ["behaviour"]), out
            monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
            code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
            assert code == 1 and "autopilot never asks one" in out["refusals"][0] and not calls
            monkeypatch.setattr(factory, "autopilot_running", lambda r: False)
            sessions = folder / "runs" / "reviewer-behaviour.sessions"
            before = sessions.read_text(encoding="utf-8") if sessions.is_file() else None
            code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
            assert (code, out["to"]) == (0, f".sdlc/work/{tree.name}/reviews/land-1/behaviour.md"), out
            [argv] = calls
            assert "--session-id" in argv and "--resume" not in argv
            assert "Review landing round 1" in argv[argv.index("-p") + 1]
            step = factory.read_land_step((folder / factory.LAND_STEP).read_text(encoding="utf-8"))
            assert step["step"] == "mend", step
            assert mended.read_text(encoding="utf-8").splitlines()[-1] == "behaviour land-1 reask"
            assert (sessions.read_text(encoding="utf-8") if sessions.is_file() else None) == before
            code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    >       assert (out["next"], out["mend"], out["reask"]) == ("stop", [], []), out
    E       AssertionError: {'change': '001-mended', 'round': 1, 'reviews': {'behaviour': {'verdict': 'PASS', 'changes': []}}, 'missing': [], ...}
    E       assert ('pass', [], []) == ('stop', [], [])
    E         
    E         At index 0 diff: 'pass' != 'stop'
    E         Use -v to get more diff
    
    tests/test_land.py:2993: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_landing_round_reasks_once_then_stops - Asse...
    1 failed, 4634 passed, 30 skipped in 260.03s (0:04:20)
