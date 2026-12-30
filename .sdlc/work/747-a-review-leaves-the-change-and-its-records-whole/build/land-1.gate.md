GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --failed --remote
Scope: bisect
Bisects: 752-a-stopped-patch-round-says-what-it-wrote/build/land-1.gate.md attempt 1
Remote: bisect_remote
Build: 8d2c6b748d124014
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 90.3
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    tmp_path = PosixPath('/tmp/pytest-of-runner/pytest-0/popen-gw1/test_a_landing_unrun_pass_is_m0')
    capsys = <_pytest.capture.CaptureFixture object at 0x7f1b51cb9e50>
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x7f1b52bf2450>
    
        @needs_uv
        def test_a_landing_unrun_pass_is_mended_not_counted(tmp_path, capsys, monkeypatch) -> None:
            """419 R12: a landing reviewer whose every command was refused for the machine's room has its
            PASS left out of `reviews`: `land-verdicts` names `mend`, never `pass`; the `land-mend`
            resumes it, told the `unrun` part, under the whole-session hold; once its session runs its
            commands, the PASS counts."""
            root, tree = _landing(tmp_path, capsys)
            folder = _folder(tree)
            busy = f"Exit code 75\n{folder.name}: the machine's slots stayed short for 300s, so the "
            busy += "command didn't run"
            refused = [{"command": "head -5 intent.md", "exit": 75, "why": None, "output": busy}]
            monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [PASSED], None, None, refused))
            code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-review", "behaviour", None)
            assert code == 0 and out["unrun"] == "1 of 1 commands refused for room", out
            session = out["session"]
            code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
            assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
            assert "behaviour" not in out["reviews"], "an unrun PASS never counts toward pass"
            assert factory.UNRUN_MARK in out["problems"][0], out
            seen = []
    
            def mend(argv, cwd):
                seen.append((argv, factory.AGENT_HOLD.get("commands"), factory.AGENT_HOLD["weight"]))
                return 0, [PASSED], None, None, said_calls(PASSED)
    
            monkeypatch.setattr(factory, "_claude", mend)
            monkeypatch.setattr(factory, "command_slots", lambda *a: {"version": "x", "where": tmp_path})
            code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
            assert code == 0 and "unrun" not in out, out
            [(argv, commands, weight)] = seen
            assert argv[-2:] == ["--resume", session], "the reviewer keeps what it read"
    >       assert argv[argv.index("-p") + 1] == factory.prompt_part("mend", "unrun")
    E       assert "Your command...tree's index." == 'Your command...ng before it.'
    E
    E         Skipping 376 identical leading characters in diff, use -v to show
    E         -  before it.
    E         +  before it.
    E         ?            +
    E         +
    E         + To run the code from before the change, extract it into a folder of its own and run it there: `d=$(mktemp -d) && git archive cc1bc5daebfa7c7206abd2a8288e5c3754d28ba8 | tar -x -C "$d"`, or in PowerShell `$d = New-Item -ItemType Directory (Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid())); git archive --format=zip -o "$d.zip" cc1bc5daebfa7c7206abd2a8288e5c3754d28ba8; Expand-Archive "$d.zip" -DestinationPath $d`. The extracted folder has no `.git`, so no git command run in it reaches this worktree. Never copy the worktree to run the old code: the copy's `.git` file names this worktree's git folder, so a git command run in the copy writes this worktree's index.
    
    tests/test_land_base.py:1078: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land_base.py::test_a_landing_bare_changes_is_mended_never_arbitrated - assert "Your reply s...tree's index." == 'Your reply s...eds changing.'
    
      Skipping 353 identical leading characters in diff, use -v to show
      - s changing.
      + s changing.
      ?            +
      +
      + To run the code from before the change, extract it into a folder of its own and run it there: `d=$(mktemp -d) && git archive 975cacaa50dc1e1875729732e888db7de8a0fa01 | tar -x -C "$d"`, or in PowerShell `$d = New-Item -ItemType Directory (Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid())); git archive --format=zip -o "$d.zip" 975cacaa50dc1e1875729732e888db7de8a0fa01; Expand-Archive "$d.zip" -DestinationPath $d`. The extracted folder has no `.git`, so no git command run in it reaches this worktree. Never copy the worktree to run the old code: the copy's `.git` file names this worktree's git folder, so a git command run in the copy writes this worktree's index.
    FAILED tests/test_land_base.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped - assert "Your reply h...tree's index." == 'Your reply h...ng before it.'
    
      Skipping 283 identical leading characters in diff, use -v to show
      -  before it.
      +  before it.
      ?            +
      +
      + To run the code from before the change, extract it into a folder of its own and run it there: `d=$(mktemp -d) && git archive 975cacaa50dc1e1875729732e888db7de8a0fa01 | tar -x -C "$d"`, or in PowerShell `$d = New-Item -ItemType Directory (Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid())); git archive --format=zip -o "$d.zip" 975cacaa50dc1e1875729732e888db7de8a0fa01; Expand-Archive "$d.zip" -DestinationPath $d`. The extracted folder has no `.git`, so no git command run in it reaches this worktree. Never copy the worktree to run the old code: the copy's `.git` file names this worktree's git folder, so a git command run in the copy writes this worktree's index.
    FAILED tests/test_land_base.py::test_a_landing_unrun_pass_is_mended_not_counted - assert "Your command...tree's index." == 'Your command...ng before it.'
    
      Skipping 376 identical leading characters in diff, use -v to show
      -  before it.
      +  before it.
      ?            +
      +
      + To run the code from before the change, extract it into a folder of its own and run it there: `d=$(mktemp -d) && git archive cc1bc5daebfa7c7206abd2a8288e5c3754d28ba8 | tar -x -C "$d"`, or in PowerShell `$d = New-Item -ItemType Directory (Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid())); git archive --format=zip -o "$d.zip" cc1bc5daebfa7c7206abd2a8288e5c3754d28ba8; Expand-Archive "$d.zip" -DestinationPath $d`. The extracted folder has no `.git`, so no git command run in it reaches this worktree. Never copy the worktree to run the old code: the copy's `.git` file names this worktree's git folder, so a git command run in the copy writes this worktree's index.
    3 failed in 10.00s
    remote-gate-time 1.536 tests/test_land_base.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_land_base.py::test_a_landing_bare_changes_is_mended_never_arbitrated - assert "Your reply s...tree's index." == 'Your reply s...eds changing.'
    FAILED tests/test_land_base.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped - assert "Your reply h...tree's index." == 'Your reply h...ng before it.'
    FAILED tests/test_land_base.py::test_a_landing_unrun_pass_is_mended_not_counted - assert "Your command...tree's index." == 'Your command...ng before it.'
    Remote gate red (red at gate (4): pytest): run 52851341239
    check.sh --failed: running pytest alone, on the 3 test ids attempt 1's remote failures block names
