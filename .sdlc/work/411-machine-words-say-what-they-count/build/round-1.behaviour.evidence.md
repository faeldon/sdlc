# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 50e5ab62-c13a-4931-9519-222e2658f323
Task: review

### Call 1

Command:
    cd .sdlc/work/411-machine-words-say-what-they-count && ls . build; cat intent.md; cat spec.md 2>/dev/null | head -120; cat build/round-1.gate.md | head -30; cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -40
Exit: 75
Output:
    411-machine-words-say-what-they-count: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 2

Command:
    git diff $(git merge-base HEAD origin/HEAD 2>/dev/null || git merge-base HEAD main) -- . ':!.sdlc'
Exit: 0
Output:
    +def test_a_fallback_mid_wait_is_announced_once(tmp_path, monkeypatch, capsys) -> None:
    +    """411: a step that falls back to its fixed weight while it waits says so once, with its new
    +    slot count, on the channel its first wait line went to."""
    +    root, machine = _fit_pool(tmp_path, monkeypatch)
    +    _seed(root, "gate", "normal", 2.0)
    +    _readings(monkeypatch, 1.0, 9.5, None, 1.0)
    +    with (
    +        factory.machine_slots(root, machine, "001-other", "agent"),
    +        factory.machine_slots(root, machine, "008-x", "gate"),
    +    ):
    +        pass
    +    err = capsys.readouterr().err
    +    said = [ln for ln in err.splitlines() if "fixed weight" in ln]
    +    assert said == ["008-x: no CPU reading now, so this step waits on its fixed weight: "
    +                    "7 gate slots"], err  # fmt: skip
    +
    +
     def test_a_cpu_wait_keeps_the_queue_order(tmp_path, monkeypatch) -> None:
         """366 R9: a step behind the head reads CPU while it could take a free slot, as it reads
         memory, and is never given the head's claim: it waits on the slots while its cores fit and on

### Call 3

Command:
    grep -n "waiting for" plugins/factory/scripts/factory.py | head; SDLC_CPUS=1 uv run --group dev pytest -q -n 0 tests/test_machine.py::test_a_fallback_mid_wait_is_announced_once tests/test_gate_queue.py::test_status_says_how_each_held_step_was_admitted tests/test_gate_queue.py::test_the_board_counts_holds_by_admission 2>&1 | tail -5
Exit: 75
Output:
    411-machine-words-say-what-they-count: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 4

Command:
    SDLC_CPUS=1 uv run --group dev pytest -q -n 0 tests/test_machine.py::test_a_fallback_mid_wait_is_announced_once tests/test_gate_queue.py::test_status_says_how_each_held_step_was_admitted tests/test_gate_queue.py::test_the_board_counts_holds_by_admission
Exit: 75
Output:
    411-machine-words-say-what-they-count: the machine's slots stayed short for 300.9s, so the command didn't run

