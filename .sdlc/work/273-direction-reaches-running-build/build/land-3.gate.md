GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh
Build: 1df4c1e9428e98a4
Exit: 1
Seconds: 316.9
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    E       assert 'stop' == 'gate'
    E         
    E         - gate
    E         + stop
    
    tests/test_factory_loop.py:2234: AssertionError
    _________ test_a_blocking_reraise_resumes_the_builder_with_the_answer __________
    [gw13] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/273-direction-reaches-running-build/.venv/bin/python
    
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2097/popen-gw13/test_a_blocking_reraise_resume0')
    capsys = <_pytest.capture.CaptureFixture object at 0x10e623710>
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10e620b90>
    
        def test_a_blocking_reraise_resumes_the_builder_with_the_answer(tmp_path, capsys, monkeypatch):
            """273 R6: a decided line the builder raised again in an unreviewed round is never asked of
            the person: `direct` tells the builder the answer, once a round, then the gate."""
            root = _change(tmp_path)
            folder = root / ".sdlc" / "work" / NAME
            _gate_config(root, "true")
            _build_report(root, 1, REASKED)
            _run(capsys, factory.cmd_decisions, root, "008")
            ledger = folder / "decisions.md"
            text = ledger.read_text(encoding="utf-8").replace("- [ ] D1", "- [x] D1")
            ledger.write_text(text.replace("at 50?\n", "at 50? → decided: 50\n", 1), encoding="utf-8")
            _gate(root, capsys)
            _round(root, 1, code="CHANGES")
            _verified(root, 1, kept=["code: code fix 1"])
            _build_report(root, 2, REASKED.replace("at 50?", "at 50 or 100, as before?"))
            _, out = _run(capsys, factory.cmd_decisions, root, "008")
            assert out["reraised"] == [{"id": "D1", "source": "builder round 2"}] and out["pending"] == []
            out = _verdicts(root, capsys)
            assert (out["next"], out["round"]) == ("direct", 2), out
            assert out["again"] == [{"id": "D1", "answer": "50"}]
            seen = _session(root, monkeypatch, reply=REASKED.replace("at 50?", "at fifty?"))
            code, out = _run(capsys, factory.cmd_agent, root, "008", "direct", None, None)
            assert code == 0 and out["directed"] == ["D1"], out
            assert "D1 is decided in decisions.md: 50. Build on it; never raise it again." in seen[-1]
            _, out = _run(capsys, factory.cmd_decisions, root, "008")
            assert out["added"] == [] and out["pending"] == []
    >       assert _verdicts(root, capsys)["next"] == "gate", "a third raise moves the run on"
    E       AssertionError: a third raise moves the run on
    E       assert 'stop' == 'gate'
    E         
    E         - gate
    E         + stop
    
    tests/test_factory_loop.py:2291: AssertionError
    _________ test_every_prompt_matches_its_recorded_copy[decided-version] _________
    [gw16] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/273-direction-reaches-running-build/.venv/bin/python
    
    name = 'decided-version'
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2097/popen-gw16/test_every_prompt_matches_its_25')
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10d5ddb50>
    
        @pytest.mark.parametrize("name", sorted(CASES))
        def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
            """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
            told = _render(name, tmp_path, monkeypatch)
            path = RECORDED / f"{name}.txt"
            if os.environ.get("SDLC_RECORD_PROMPTS"):
                path.parent.mkdir(exist_ok=True)
                path.write_text(told, encoding="utf-8", newline="\n")
    >       assert told == path.read_text(encoding="utf-8")
    E       AssertionError: assert 'D1 is decide... a gate slot.' == 'D1 is decide... a gate slot.'
    E         
    E         Skipping 51 identical leading characters in diff, use -v to show
    E         - Continue. D1 approved version fig-v12: build from that version, and name it in your report on a line `- VERSION: D1: <the version you built from>`.
    E         + Continue. Every other ticked line in decisions.md is settled: build on it, never raise it again. D1 approved version fig-v12: build from that version, and name it in your report on a line `- VERSION: D1: <the version you built from>`.
    E         ?          +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
    E           
    E           The person approved these...
    E         
    E         ...Full output truncated (3 lines hidden), use '-vv' to show
    
    tests/test_prompts.py:512: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_verdicts_names_direct_for_an_undelivered_direction
    FAILED tests/test_factory_loop.py::test_a_blocking_reraise_resumes_the_builder_with_the_answer
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[decided-version]
    3 failed, 4709 passed, 30 skipped in 316.60s (0:05:16)
