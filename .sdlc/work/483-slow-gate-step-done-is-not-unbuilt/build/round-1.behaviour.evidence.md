# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: de418019-c126-4ff1-8d34-fbdddde1bcee
Task: review

### Call 1

Command:
    cd .sdlc/work/483-slow-gate-step-done-is-not-unbuilt && ls . build reviews 2>/dev/null; cat intent.md; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat HEAD~1 | tail -15
Exit: 75
Output:
    483-slow-gate-step-done-is-not-unbuilt: the machine's slots stayed short for 300.7s, so the command didn't run

### Call 2

Command:
    cd .sdlc/work/483-slow-gate-step-done-is-not-unbuilt && ls . build reviews 2>/dev/null; cat intent.md; cat checks.md 2>/dev/null; head -30 build/round-1.gate.md; git log --oneline -3; git diff --stat HEAD~1 | tail -15
Exit: 75
Output:
    483-slow-gate-step-done-is-not-unbuilt: the machine's slots stayed short for 300.1s, so the command didn't run

## Run 2

Session: de418019-c126-4ff1-8d34-fbdddde1bcee
Task: mend

### Call 1

Command:
    cd .sdlc/work/483-slow-gate-step-done-is-not-unbuilt && ls . build reviews 2>/dev/null; cat intent.md; cat checks.md 2>/dev/null; head -30 build/round-1.gate.md; git log --oneline -3; git diff --stat HEAD~1 | tail -15
Exit: 0
Output:
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
    a163a36e File 2026-12-20-6
    393a2b25 Close 479-findings-never-hold-a-change
    cb91beb3 An informational finding never holds a change in Needs you; the landing lists it and its yes records it as seen
     .sdlc/work/inbox.md                | 11 +++++++++++
     plugins/factory/README.md          |  4 +++-
     plugins/factory/scripts/factory.py | 29 ++++++++++++++++++++++++-----
     scripts/factory_records.py         | 12 ++++++++++--
     tests/test_factory_decisions.py    | 38 ++++++++++++++++++++++++++++++++++++++
     tests/test_modules.py              | 17 +++++++++++++++++
     6 files changed, 103 insertions(+), 8 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/483-slow-gate-step-done-is-not-unbuilt && git diff HEAD~1 -- plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_modules.py
Exit: 0
Output:
    +def test_core_reads_a_slow_gate_step_as_the_factory_does(tmp_path, capsys) -> None:
    +    """483: core's `unbuilt()` reads a `Before the slow gate:` line answered `done` or `not needed`
    +    as no answer the build doesn't follow, as `factory.py`'s `unbuilt_answers()` does, and one in
    +    the person's own words as changed, with the records ledger and without; the prefix and the
    +    options are copies pinned to the factory's by name."""
    +    import test_factory_decisions as decisions
    +    from factory_helpers import factory
    +
    +    records = _load("factory_records_slow_gate_pin", RECORDS_PY)
    +    root, folder = decisions._slow_gate_fixture(tmp_path, capsys)
    +    ledger = Path(factory._slot_dir(root)) / factory.RECORDS_LEDGER
    +    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    +    assert [u["id"] for u in records.unbuilt(folder)] == ["D1", "D4"]
    +    assert records.BEFORE_BUILD_TEXT == factory.BEFORE_BUILD_TEXT
    +    assert records.BEFORE_BUILD_ANSWERS == factory.BEFORE_BUILD_ANSWERS
    +
    +
     def test_answer_tasks_are_the_factorys() -> None:
         """343 R3: every task core reads as a run started by an answer is one of `factory.py`'s."""
         records = _load("factory_records_answer_tasks", RECORDS_PY)

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py::test_core_reads_a_slow_gate_step_as_the_factory_does tests/test_factory_decisions.py -k "slow_gate or unbuilt" 2>&1 | tail -15
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 187 deselected in 0.47s

