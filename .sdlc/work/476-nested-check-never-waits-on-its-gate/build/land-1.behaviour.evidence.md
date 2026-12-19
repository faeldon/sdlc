# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5d2c3fb0-b94a-4875-bbfb-de80d94796e7
Task: land-review

### Call 1

Command:
    ls .sdlc/work/476-*/ .sdlc/work/476-*/build; git diff 983bbd0317997d768c26c28467f7bc0f0c94ce80...HEAD --stat
Exit: 0
Output:
     .../reviews/round-1/code.md                        |  28 +
     .../reviews/round-1/docs.md                        |   7 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   6 +
     .../runs/land-step.md                              |   9 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  52 ++
     .../runs/machine-waits.jsonl                       |  20 +
     .../runs/owed.md                                   |   5 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .../runs/step.md                                   |   6 +
     plugins/factory/README.md                          |   4 +-
     plugins/factory/scripts/factory.py                 |   9 +-
     scripts/factory_records.py                         |   5 +-
     tests/test_machine.py                              |  89 +++
     37 files changed, 1592 insertions(+), 7 deletions(-)

### Call 2

Command:
    git diff 983bbd0317997d768c26c28467f7bc0f0c94ce80...HEAD -- plugins scripts tests; ls .sdlc/work/476-nested-check-never-waits-on-its-gate/checks.md
Exit: 1
Output:
    +    declared cores (its own session's command among them) and its own pass the machine: it never
    +    counts its session's hold as cores in use, nor waits on a cores check at all."""
    +    root, machine = _fit_pool(tmp_path, monkeypatch)
    +    _seed(root, "command", "normal", 5.8)
    +    _seed(root, "check", "normal", 5.0)
    +    read = _readings(monkeypatch, 4.0)
    +    with factory.command_hold(root, machine, "470-x"):
    +        before = len(read)
    +        check = factory.machine_slots(root, machine, "470-x", "gate", held=1, step="check")
    +        with check as (_, w):
    +            hold = [h for h in _holds(root) if h["step"] == "check"]
    +    assert w == 0.0 and hold and hold[0]["admitted"] == "fit", hold
    +    assert len(read) == before + 1, "one reading as it entered; none for a cores check"
    +    assert "waiting for cores" not in capsys.readouterr().err
    +
    +
     def test_a_fixed_gate_never_starts_ahead_of_a_fit_gate_waiting_on_cores(
         tmp_path, monkeypatch
     ) -> None:
    (eval):1: no matches found: .sdlc/work/476-nested-check-never-waits-on-its-gate/checks.md

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests/test_machine.py -k "nested_check or fit_gate_waiting_on_cores or fixed_gate_never_starts" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........                                                                [100%]
    9 passed in 23.14s

