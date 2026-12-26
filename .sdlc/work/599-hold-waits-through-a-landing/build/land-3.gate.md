GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --remote
Remote: land_remote
Build: dfeb2efae8c2a11c
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 533.0
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    ......................................................ssssssssssssssssss [ 81%]
    sssssssssssss.......s................................................... [ 84%]
    .................s...................................................... [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 92%]
    ............................................................F........... [ 95%]
    ........................................................................ [ 98%]
    .................................................                        [100%]
    =================================== FAILURES ===================================
    ___________ test_a_term_in_a_pushed_file_is_a_red_landing_gate[term] ___________
    [gw0] linux -- Python 3.14.4 /home/<name>/work/<checkout>/.venv/bin/python
    
    tmp_path = PosixPath('/tmp/pytest-of-runner/pytest-0/popen-gw0/test_a_term_in_a_pushed_file_i0')
    capsys = <_pytest.capture.CaptureFixture object at 0x7f6e627c6c50>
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
    1 failed, 2606 passed, 34 skipped in 455.64s (0:07:35)
    remote-gate-time 4.285 tests/test_cleanup.py
    remote-gate-time 11.284 tests/test_deploy.py
    remote-gate-time 7.370 tests/test_evals.py
    remote-gate-time 15.788 tests/test_evidence_record.py
    remote-gate-time 9.721 tests/test_factory_depth.py
    remote-gate-time 1.018 tests/test_factory_eval.py
    remote-gate-time 48.091 tests/test_factory_gate.py
    remote-gate-time 0.082 tests/test_git_template.py
    remote-gate-time 0.367 tests/test_groups.py
    remote-gate-time 1.044 tests/test_harness.py
    remote-gate-time 0.362 tests/test_inbox.py
    remote-gate-time 61.834 tests/test_machine.py
    remote-gate-time 81.477 tests/test_modules.py
    remote-gate-time 2.983 tests/test_next_up.py
    remote-gate-time 4.525 tests/test_patch_lifecycle.py
    remote-gate-time 0.824 tests/test_prompts.py
    remote-gate-time 27.741 tests/test_record_lifecycle.py
    remote-gate-time 3.093 tests/test_register_edits.py
    remote-gate-time 11.630 tests/test_release_lifecycle.py
    remote-gate-time 103.835 tests/test_release_pull_request.py
    remote-gate-time 18.663 tests/test_round_gate.py
    remote-gate-time 4.648 tests/test_setup_lifecycle.py
    remote-gate-time 0.960 tests/test_spawn_git.py
    remote-gate-time 24.160 tests/test_stage_lifecycle.py
    remote-gate-time 430.029 tests/test_train.py
    remote-gate-time 3.532 tests/test_unrun.py
    remote-gate-time 1.600 tests/test_upstream.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:land's SKILL.md is 33019 bytes, past its 33000
    FAILED tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate[term] - AssertionError: [{'under_way': True, 'next': 'eject', 'change': '001-aa', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_a_term_in_a_pushed_file_i0/host/.claude/worktrees/001-aa', ...}]
    Remote gate red (red at gate (3): pytest, gate (1): pytest): run 51910317876
