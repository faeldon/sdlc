# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 79583e11-5110-4e5e-a2b3-88e8f1a0e0a1
Task: land-review

### Call 1

Command:
    cd .sdlc/work/458-timed-out-checks-end-their-whole-tree && ls . build; cat intent.md | head -60; cat checks.md 2>/dev/null; git diff bd9fe1fe6312f5ad739533f278cb7c87b0b39c16...HEAD --stat
Exit: 0
Output:
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    6 +
     .../runs/step.md                                   |    6 +
     plugins/factory/scripts/factory.py                 |   99 +-
     plugins/factory/scripts/landing.py                 |    7 +-
     scripts/sdlc.py                                    |   68 +-
     tests/conftest.py                                  |   13 +
     tests/orphans.py                                   |   41 +
     tests/test_acceptance.py                           |   14 +
     tests/test_factory_gate.py                         |   63 +
     tests/test_factory_seed.py                         |   12 +
     tests/test_git_reads.py                            |    1 +
     tests/test_hand_gate.py                            |   14 +
     tests/test_machine.py                              |   22 +-
     tests/test_suite_shape.py                          |   14 +
     tests/test_windows.py                              |   23 +
     43 files changed, 2578 insertions(+), 46 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/458-timed-out-checks-end-their-whole-tree && sed -n 60,102p .sdlc/work/458-*/intent.md; git diff bd9fe1fe6312f5ad739533f278cb7c87b0b39c16...HEAD -- scripts plugins tests/test_factory_gate.py tests/test_machine.py tests/conftest.py | head -500
Exit: 0
Output:
    -    assert "Verdict: PASS" in (folder / "build" / "round-1.gate.md").read_text(encoding="utf-8")
    -    assert not (folder / factory.MACHINE_USE).exists()
    -    _every_slot_free(root, 6)
    -    monkeypatch.undo()
    +    step's exit, its gate record nor the slots it took and let go. The first half's patches are
    +    its own (`monkeypatch.context()`), never an `undo()`, which would take conftest's memory stub
    +    away too and let the second half wait on this machine's memory (458)."""
    +    with monkeypatch.context() as first:
    +        root = _burning_change(tmp_path, first, "gate")
    +        folder = root / ".sdlc" / "work" / NAME
    +        first.setattr(factory, "_record_write", _refusing(factory._record_write))
    +        assert STEPS["gate"](root) == 0
    +        record = folder / "build" / "round-1.gate.md"
    +        assert "Verdict: PASS" in record.read_text(encoding="utf-8")
    +        assert not (folder / factory.MACHINE_USE).exists()
    +        _every_slot_free(root, 6)
    +    assert factory.memory_pressure() is None, "the memory stub outlived the first half"
         root = _burning_change(tmp_path / "raising", monkeypatch, "check")
         _fake_resource(monkeypatch, [OSError("no accounting"), RuntimeError("odd")])
         assert STEPS["check"](root) == 0

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_gate.py -k "whole_tree or timed_out or ctrl_c or past_the_timeout" tests/test_machine.py::test_measuring_never_changes_a_step tests/test_acceptance.py tests/test_hand_gate.py tests/test_suite_shape.py tests/test_modules.py 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 38.53s

### Call 4

Command:
    uv run --group dev pytest -q -n 2 tests/test_acceptance.py tests/test_hand_gate.py tests/test_suite_shape.py tests/test_modules.py tests/test_windows.py tests/test_git_reads.py -k "tree or timeout or timed or kill or group or copy or pinned or undo" 2>&1 | tail -6
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........................                                                [100%]
    25 passed in 4.81s

