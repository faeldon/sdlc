GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --remote
Weighed: check 1070.2s here, land_remote 60.7s overhead, so remote
Remote: land_remote
Build: f1e65f82bd1f8ef5
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 492.5
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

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
    E       AssertionError: {'batch': [{'change': '001-kept', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_an_unbuilt_answer_is_a_si0/host', 'decision': 'READY', 'impact': 'minor', ...}], 'excluded': [], 'over_limit': [], 'clear': False, ...}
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
    FAILED tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself - AssertionError: {'batch': [{'change': '001-kept', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_an_unbuilt_answer_is_a_si0/host', 'decision': 'READY', 'impact': 'minor', ...}], 'excluded': [], 'over_limit': [], 'clear': False, ...}
    assert (['answers the... builds them'] == []
    
      Left contains one more item: "answers the build doesn't follow: D1: /sdlc-factory:build 001 builds them"
    
      Full diff:
      - []
      + [
      +     "answers the build doesn't follow: D1: /sdlc-factory:build 001 builds them",
      + ])
    1 failed, 2908 passed, 87 skipped in 406.68s (0:06:46)
    remote-gate-time 81.298 tests/test_board.py
    remote-gate-time 22.160 tests/test_bugs.py
    remote-gate-time 43.946 tests/test_checkout.py
    remote-gate-time 0.037 tests/test_evidence.py
    remote-gate-time 12.498 tests/test_factory_depth.py
    remote-gate-time 33.390 tests/test_factory_seed.py
    remote-gate-time 10.353 tests/test_factory_stop.py
    remote-gate-time 6.860 tests/test_factory_sweep.py
    remote-gate-time 0.190 tests/test_failed_gate.py
    remote-gate-time 1.734 tests/test_fake_gh.py
    remote-gate-time 2.332 tests/test_findings.py
    remote-gate-time 0.985 tests/test_folder_ignores.py
    remote-gate-time 6.417 tests/test_groom.py
    remote-gate-time 1.045 tests/test_harness.py
    remote-gate-time 0.379 tests/test_inbox.py
    remote-gate-time 32.475 tests/test_land.py
    remote-gate-time 3.762 tests/test_metrics.py
    remote-gate-time 25.060 tests/test_patch_round.py
    remote-gate-time 47.244 tests/test_pr_reading.py
    remote-gate-time 22.289 tests/test_proposal_lifecycle.py
    remote-gate-time 1.872 tests/test_readiness.py
    remote-gate-time 20.467 tests/test_record_lifecycle.py
    remote-gate-time 1.288 tests/test_records_ledger.py
    remote-gate-time 6.320 tests/test_register_edits.py
    remote-gate-time 95.585 tests/test_register_github.py
    remote-gate-time 6.863 tests/test_register_lands.py
    remote-gate-time 0.288 tests/test_session_temp.py
    remote-gate-time 2.847 tests/test_status.py
    remote-gate-time 5.859 tests/test_supervisor.py
    remote-gate-time 17.410 tests/test_surface.py
    remote-gate-time 214.196 tests/test_train_marshal.py
    remote-gate-time 3.781 tests/test_tune.py
    remote-gate-time 15.455 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself - AssertionError: {'batch': [{'change': '001-kept', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_an_unbuilt_answer_is_a_si0/host', 'decision': 'READY', 'impact': 'minor', ...}], 'excluded': [], 'over_limit': [], 'clear': False, ...}
    Remote gate red (red at gate (2): pytest): run 52865314137
