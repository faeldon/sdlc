GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --remote
Remote: land_remote
Build: 67324b6f91f3041f
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 562.0
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    ........................................................................ [ 77%]
    ........................sssssssssssssssssssssssssssssss.......s......... [ 80%]
    ................................................s....................... [ 83%]
    ........................................................................ [ 86%]
    ........................................................................ [ 89%]
    ........................................................................ [ 93%]
    ..........F............................................................. [ 96%]
    ........................................................................ [ 99%]
    .................                                                        [100%]
    =================================== FAILURES ===================================
    ___________ test_a_term_in_a_pushed_file_is_a_red_landing_gate[term] ___________
    [gw0] linux -- Python 3.14.4 /home/<name>/work/<checkout>/.venv/bin/python
    
    tmp_path = PosixPath('/tmp/pytest-of-runner/pytest-0/popen-gw0/test_a_term_in_a_pushed_file_i0')
    capsys = <_pytest.capture.CaptureFixture object at 0x7f4f955b9150>
    held = 'term'
    
        @needs_uv
        @pytest.mark.parametrize("held", ["term", "clean"])
        def test_a_term_in_a_pushed_file_is_a_red_landing_gate(tmp_path, capsys, held) -> None:
            """594: a term of the main checkout's `.sdlc/terms.local` in a doc the change edits, outside
            its folder, makes its landing gate red with nothing run, though the remote gate stand-in
            would pass where the terms aren't: the record names `<path>:<line>`, never the text, says the
            line is in the change's code or docs and offers no `defuse` for it, and the change is
            ejected. Without the term, it lands through the remote."""
            root = _repo(tmp_path)
            config = '[commands]\ncheck = "true"\nland_remote = "echo remote-said"\n'
            ignore = ".claude/worktrees/\n.sdlc/terms.local\n"
            _commit(root, {".sdlc/config.toml": config, ".gitignore": ignore}, "the gates")
            (root / ".sdlc" / "terms.local").write_text(f"{TERM}\n", encoding="utf-8", newline="\n")
            line = f"Seen at {TERM} first.\n" if held == "term" else "Seen first.\n"
            tree = _ready(root, "aa", {"docs/guide.md": f"# Guide\n{line}"})
            _begin(root, capsys)
            readings = drive_train(factory, root, capsys)
            if held == "clean":
                assert readings[-1]["landed"] == [tree.name], readings[-1]
                assert "Remote: land_remote" in _landed_gate_text(root, tree.name)
                return
            ejects = [r for r in readings if r["next"] == "eject"]
            assert [r["change"] for r in ejects] == [tree.name], readings
    >       assert "(exit leak)" in ejects[0]["reason"], ejects
    E       AssertionError: [{'under_way': True, 'next': 'eject', 'change': '001-aa', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_a_term_in_a_pushed_file_i0/host/.claude/worktrees/001-aa', ...}]
    E       assert '(exit leak)' in "001-aa's patch round 2 changed nothing for a red, as patch round 1 did, and its prefix was gated again: 2 patch rounds in this train (patch-1, patch-2)"
    
    tests/test_train.py:5581: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate[term] - AssertionError: [{'under_way': True, 'next': 'eject', 'change': '001-aa', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_a_term_in_a_pushed_file_i0/host/.claude/worktrees/001-aa', ...}]
    assert '(exit leak)' in "001-aa's patch round 2 changed nothing for a red, as patch round 1 did, and its prefix was gated again: 2 patch rounds in this train (patch-1, patch-2)"
    1 failed, 2287 passed, 33 skipped in 488.31s (0:08:08)
    remote-gate-time 2.752 tests/test_base_ci.py
    remote-gate-time 1.048 tests/test_comment_health.py
    remote-gate-time 2.340 tests/test_config_resolution.py
    remote-gate-time 14.495 tests/test_deploy.py
    remote-gate-time 20.336 tests/test_factory_agent.py
    remote-gate-time 1.693 tests/test_factory_edits.py
    remote-gate-time 0.156 tests/test_failed_gate.py
    remote-gate-time 24.487 tests/test_hand_gate.py
    remote-gate-time 1.294 tests/test_harness.py
    remote-gate-time 0.485 tests/test_inbox.py
    remote-gate-time 67.816 tests/test_machine.py
    remote-gate-time 3.386 tests/test_metrics.py
    remote-gate-time 1.292 tests/test_output_checks.py
    remote-gate-time 9.569 tests/test_patch_round.py
    remote-gate-time 9.246 tests/test_prompt_paths.py
    remote-gate-time 39.598 tests/test_proposal_lifecycle.py
    remote-gate-time 56.213 tests/test_pull_review.py
    remote-gate-time 6.245 tests/test_register_lands.py
    remote-gate-time 26.871 tests/test_remote_gate.py
    remote-gate-time 22.480 tests/test_retro_hosts.py
    remote-gate-time 7.361 tests/test_setup_lifecycle.py
    remote-gate-time 1.442 tests/test_spawn_git.py
    remote-gate-time 4.641 tests/test_status.py
    remote-gate-time 6.643 tests/test_suite_shape.py
    remote-gate-time 581.158 tests/test_train.py
    remote-gate-time 19.604 tests/test_train_lifecycle.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:land's SKILL.md is 33019 bytes, past its 33000
    FAILED tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate[term] - AssertionError: [{'under_way': True, 'next': 'eject', 'change': '001-aa', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_a_term_in_a_pushed_file_i0/host/.claude/worktrees/001-aa', ...}]
    Remote gate red (red at gate (4): pytest, gate (1): pytest): run 51907230339
