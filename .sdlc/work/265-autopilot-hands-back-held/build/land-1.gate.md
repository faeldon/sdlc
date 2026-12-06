GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh
Build: 817814d5ace20cf1
Exit: 1
Seconds: 291.1
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    ........................................................................ [ 47%]
    ........................................................................ [ 48%]
    ........................................................................ [ 50%]
    ........................................................................ [ 51%]
    ........................................................................ [ 53%]
    ........................................................................ [ 54%]
    ........................................................................ [ 56%]
    ........................................................................ [ 57%]
    ........................................................................ [ 59%]
    ........................................................................ [ 60%]
    ........................................................................ [ 62%]
    ........................................................................ [ 63%]
    ........................................................................ [ 65%]
    ........................................................................ [ 66%]
    ........................................................................ [ 68%]
    ........................................................................ [ 69%]
    ........................................................................ [ 71%]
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
    .......................................................s................ [ 92%]
    ........................................................................ [ 94%]
    ........................................................................ [ 95%]
    ........................................................................ [ 97%]
    ........................................................................ [ 98%]
    ..................................................................       [100%]
    =================================== FAILURES ===================================
    ____________ test_a_held_ready_change_is_handed_back_at_stage_test _____________
    [gw4] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/265-autopilot-hands-back-held/.venv/bin/python
    
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2146/popen-gw4/test_a_held_ready_change_is_ha0')
    capsys = <_pytest.capture.CaptureFixture object at 0x10e8fb050>
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10e8fa960>
    
        def test_a_held_ready_change_is_handed_back_at_stage_test(tmp_path, capsys, monkeypatch) -> None:
            """265: a change held with its decision in moves to `stage: test`, as the supervisor's own
            step 3 does, so `land-check` (through `ready()`) lists it; it is still held, never landed."""
            root, steps, out = _held_change(tmp_path, capsys, monkeypatch, list(HAPPY))
            name, mine, folder = _only(root)
            assert mine["place"] == "held" and "touches guarded paths" in mine["why"]
            assert _stage_of(folder) == "test"
            assert [r["change"] for r in factory.ready(root)] == [name]
            assert not steps.ran("train", "--begin") and not out["landed"]
            # The landing sees the hold: a signal, so its WAIT never approves itself (`land.auto`).
    >       code, got, _ = _quiet(factory.landing.cmd_land_check, root, [])
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    
    tests/test_autopilot.py:1429: 
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
    tests/test_autopilot.py:637: in _quiet
        code = fn(*args, **kwargs)
               ^^^^^^^^^^^^^^^^^^^
    plugins/factory/scripts/landing.py:933: in cmd_land_check
        pre, said = _preflight(folder, worktree)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
    
    folder = PosixPath('<tmp>/pytest-of-<user>/pytest-2146/popen-gw4/test_a_held_ready_change_is_ha0/main/.claude/worktrees/001-keep-drafts/.sdlc/work/001-keep-drafts')
    worktree = PosixPath('<tmp>/pytest-of-<user>/pytest-2146/popen-gw4/test_a_held_ready_change_is_ha0/main/.claude/worktrees/001-keep-drafts')
    
        def _preflight(folder: Path, worktree: Path) -> tuple[dict | None, str]:
            """`sdlc.py preflight` on the change, from its worktree: its JSON, or None and what it said."""
    >       _, pre, out = factory._sdlc(["preflight", folder.name], worktree, pinned=True)
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       TypeError: Steps.sdlc() got an unexpected keyword argument 'pinned'
    
    plugins/factory/scripts/landing.py:309: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_a_held_ready_change_is_handed_back_at_stage_test
    1 failed, 4715 passed, 30 skipped in 290.86s (0:04:50)
