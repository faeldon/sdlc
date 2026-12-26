GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --failed --remote
Scope: bisect
Bisects: 608-grilling-marks-a-spike/build/land-1.gate.md attempt 1
Remote: bisect_remote
Build: 436fc1c2669a684f
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 305.5
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    Pushed the scratch commit to the gate mirror (20261226T125643Z-87e3ab70)
    Remote gate run 51950869841 dispatched
    SDLC-REMOTE-CHECK: 14.0
    ##[group]Run uv run --group dev python tests/remote_gate.py shard "$SHARD" 4
    ^[[36;1muv run --group dev python tests/remote_gate.py shard "$SHARD" 4^[[0m
    shell: /usr/bin/bash -e {0}
    env:
      REF: 19dd267df20a5423fed9e4c2a01015aa4ea4680f
      SHARD: 1
      CHANGED:
      CHANGED_SET: false
      UV_CACHE_DIR: /home/<name>/work/_temp/setup-uv-cache
    ##[endgroup]
    bringing up nodes...
    bringing up nodes...
    
    F                                                                        [100%]
    =================================== FAILURES ===================================
    ______________________ test_the_step_memos_change_no_step ______________________
    [gw1] linux -- Python 3.14.4 /home/<name>/work/<checkout>/.venv/bin/python
    
    tmp_path = PosixPath('/tmp/pytest-of-runner/pytest-0/popen-gw1/test_the_step_memos_change_no_0')
    capsys = <_pytest.capture.CaptureFixture object at 0x7f00f9c01be0>
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x7f00f9c8ce20>
    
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
    E        +  where 539 = len([('-C', '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_the_step_memos_change_no_0/on/host', 'worktree', 'list', '--por...the_step_memos_change_no_0/on/host/.claude/worktrees/001-aa', 'ls-files', '-z', '--others', '--exclude-standard'), ...])
    
    tests/test_train.py:6622: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionError: 539 git processes
    assert 539 <= 532
     +  where 539 = len([('-C', '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_the_step_memos_change_no_0/on/host', 'worktree', 'list', '--por...the_step_memos_change_no_0/on/host/.claude/worktrees/001-aa', 'ls-files', '-z', '--others', '--exclude-standard'), ...])
    1 failed in 12.18s
    remote-gate-time 3.995 tests/test_train.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionError: 539 git processes
    Remote gate red (red at gate (1): pytest): run 51950869841
    check.sh --failed: running pytest alone, on the 1 test id attempt 1 of the red gate names
