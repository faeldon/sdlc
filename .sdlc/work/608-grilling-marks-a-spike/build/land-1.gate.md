GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --remote
Remote: land_remote
Build: 8e2b3feeb9bc8c4e
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 558.0
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    tmp_path = PosixPath('/tmp/pytest-of-runner/pytest-0/popen-gw0/test_the_step_memos_change_no_0')
    capsys = <_pytest.capture.CaptureFixture object at 0x7f3e524dac50>
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x7f3e519ec1a0>
    
        @needs_uv
        @pytest.mark.usefixtures("ejecting")
        def test_the_step_memos_change_no_step(tmp_path, capsys, monkeypatch) -> None:
            """326 R5: a train that stacks, gates, bisects and ejects, driven to `done` once with
            `git_memo` stood out and once as shipped, in two scratch repos, prints the same readings and
            the same `state`, `verdict` and `refusals` from every step. Two changes take every one of
            those steps: the tip is red, `aa` alone is green, and `bb` is ejected (339).
    
            385 R11: the memo-on train of two, begun and driven to `done`, starts at most
            `TRAIN_GIT_BOUND` git processes, every in-process step's and `sdlc.py` call's counted."""
            real_emit, memo = factory.emit, factory.git_memo
            runs: dict[str, list] = {}
            calls: list = []
            for name, opened in (("off", contextlib.nullcontext), ("on", memo)):
                (tmp_path / name).mkdir()
                root, _ = _three(tmp_path / name, check="test ! -f bb.txt", n=2)
                if name == "on":
                    calls = git_calls(monkeypatch, children=True)
                seen: list = []
    
                def emit(out: dict, code: int = 0, seen=seen, root=root) -> int:
                    text = json.dumps({k: out.get(k) for k in COMPARED})
                    for where in (str(root.resolve()), str(root)):
                        text = text.replace(where, "<root>")
                    seen.append(json.loads(text))
                    return real_emit(out, code)
    
                monkeypatch.setattr(factory, "emit", emit)
                monkeypatch.setattr(factory, "git_memo", opened)
                _begin(root, capsys)
                readings = drive_train(factory, root, capsys)
                assert readings[-1]["next"] == "done", readings[-1]
                assert any(r.get("next") == "eject" for r in readings), "the train ejects bb"
                runs[name] = seen
    >       assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"
    E       AssertionError: 539 git processes
    E       assert 539 <= 532
    E        +  where 539 = len([('-C', '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_the_step_memos_change_no_0/on/host', 'worktree', 'list', '--por...the_step_memos_change_no_0/on/host/.claude/worktrees/001-aa', 'ls-files', '-z', '--others', '--exclude-standard'), ...])
    
    tests/test_train.py:6622: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionError: 539 git processes
    assert 539 <= 532
     +  where 539 = len([('-C', '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_the_step_memos_change_no_0/on/host', 'worktree', 'list', '--por...the_step_memos_change_no_0/on/host/.claude/worktrees/001-aa', 'ls-files', '-z', '--others', '--exclude-standard'), ...])
    1 failed, 2560 passed, 57 skipped in 385.32s (0:06:25)
    remote-gate-time 0.021 tests/test_ci.py
    remote-gate-time 14.419 tests/test_evidence_record.py
    remote-gate-time 17.683 tests/test_factory_decisions.py
    remote-gate-time 1.070 tests/test_factory_eval.py
    remote-gate-time 0.141 tests/test_failed_gate.py
    remote-gate-time 23.684 tests/test_gate_queue.py
    remote-gate-time 10.966 tests/test_holding.py
    remote-gate-time 0.395 tests/test_inbox.py
    remote-gate-time 2.140 tests/test_intake.py
    remote-gate-time 73.801 tests/test_land_pr.py
    remote-gate-time 67.503 tests/test_machine.py
    remote-gate-time 3.163 tests/test_metrics.py
    remote-gate-time 3.713 tests/test_next_up.py
    remote-gate-time 0.910 tests/test_nothing_local.py
    remote-gate-time 6.652 tests/test_preflight.py
    remote-gate-time 29.844 tests/test_proposal_lifecycle.py
    remote-gate-time 2.683 tests/test_push.py
    remote-gate-time 0.761 tests/test_readiness.py
    remote-gate-time 2.619 tests/test_register_edits.py
    remote-gate-time 3.444 tests/test_register_lands.py
    remote-gate-time 8.303 tests/test_resolve.py
    remote-gate-time 21.621 tests/test_round_gate.py
    remote-gate-time 0.072 tests/test_run_records.py
    remote-gate-time 0.416 tests/test_spawn_git.py
    remote-gate-time 25.164 tests/test_stage_lifecycle.py
    remote-gate-time 419.156 tests/test_train.py
    remote-gate-time 2.939 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionError: 539 git processes
    Remote gate red (red at gate (1): pytest): run 51949710385
