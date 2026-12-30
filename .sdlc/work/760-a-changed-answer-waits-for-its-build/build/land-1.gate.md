GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --failed --remote
Scope: bisect
Bisects: 771-a-fixed-bug-keeps-its-details-on-issues/build/land-1.gate.md attempt 1
Remote: bisect_remote
Build: e303973b87b890e2
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 79.8
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    Pushed the scratch commit to the gate mirror (20261230T235859Z-3f1e6896)
    Remote gate run 52866484858 dispatched
    SDLC-REMOTE-CHECK: 15.0
    ##[group]Run uv run --group dev python tests/remote_gate.py shard "$SHARD" 4
    ^[[36;1muv run --group dev python tests/remote_gate.py shard "$SHARD" 4^[[0m
    shell: /usr/bin/bash -e {0}
    env:
      REF: c28ec8f35e70b44173adcf7540026fe9b75502d7
      SHARD: 2
      CHANGED:
      CHANGED_SET: false
      UV_PYTHON_INSTALL_DIR: /home/<name>/work/_temp/uv-python-dir
      UV_CACHE_DIR: /home/<name>/work/_temp/setup-uv-cache
    ##[endgroup]
    bringing up nodes...
    bringing up nodes...
    
    F                                                                        [100%]
    =================================== FAILURES ===================================
    _____ test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself _____
    [gw1] linux -- Python 3.14.4 /home/<name>/work/<checkout>/.venv/bin/python
    
    tmp_path = PosixPath('/tmp/pytest-of-runner/pytest-0/popen-gw1/test_an_unbuilt_answer_is_a_si0')
    capsys = <_pytest.capture.CaptureFixture object at 0x7f13e0b75400>
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x7f13e0aeebe0>
    
        def test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself(
            tmp_path, capsys, monkeypatch
        ) -> None:
            """456 R7: an answer the build doesn't follow is an `unbuilt` signal naming its id and the
            patch round, so the batch is never clear; a builder report of a later round saying `BUILT` for
            it clears it. A patch round that stopped is one too, until a later round is done."""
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
    >       assert out["batch"][0]["signals"] == [] and out["clear"] is True, out
    E       AssertionError: {'batch': [{'change': '001-kept', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_an_unbuilt_answer_is_a_si0/host', 'decision': 'READY', 'impact': 'minor', ...}], 'excluded': [], 'over_limit': [], 'clear': False, ...}
    E       assert (['answers the... builds them'] == []
    E
    E         Left contains one more item: "answers the build doesn't follow: D1: /sdlc-factory:build 001 builds them"
    E
    E         Full diff:
    E         - []
    E         + [
    E         +     "answers the build doesn't follow: D1: /sdlc-factory:build 001 builds them",
    E         + ])
    
    tests/test_land.py:1701: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself - AssertionError: {'batch': [{'change': '001-kept', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_an_unbuilt_answer_is_a_si0/host', 'decision': 'READY', 'impact': 'minor', ...}], 'excluded': [], 'over_limit': [], 'clear': False, ...}
    assert (['answers the... builds them'] == []
    
      Left contains one more item: "answers the build doesn't follow: D1: /sdlc-factory:build 001 builds them"
    
      Full diff:
      - []
      + [
      +     "answers the build doesn't follow: D1: /sdlc-factory:build 001 builds them",
      + ])
    1 failed in 13.21s
    remote-gate-time 0.049 tests/test_land.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself - AssertionError: {'batch': [{'change': '001-kept', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_an_unbuilt_answer_is_a_si0/host', 'decision': 'READY', 'impact': 'minor', ...}], 'excluded': [], 'over_limit': [], 'clear': False, ...}
    Remote gate red (red at gate (2): pytest): run 52866484858
    check.sh --failed: running pytest alone, on the 1 test id attempt 1's remote failures block names
