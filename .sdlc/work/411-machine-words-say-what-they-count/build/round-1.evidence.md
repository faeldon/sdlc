# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 40d95796-efad-4d00-a5b5-93b327b0f974
Task: build

### Call 1

Command:
    ls .sdlc/work/411-machine-words-say-what-they-count && cat .sdlc/work/411-machine-words-say-what-they-count/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    411-machine-words-say-what-they-count: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/411-machine-words-say-what-they-count && cat .sdlc/work/411-machine-words-say-what-they-count/*.md
Exit: 75
Output:
    411-machine-words-say-what-they-count: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 3

Command:
    grep -n "No reading now" plugins/factory/scripts/factory.py; grep -n "by measured fit\|by fixed weight" scripts/sdlc.py scripts/board.py tests/*.py plugins/factory/README.md plugins/factory/scripts/*.py; grep -n "never starts ahead" plugins/factory/README.md
Exit: 75
Output:
    411-machine-words-say-what-they-count: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 4

Command:
    grep -rn "by measured fit\|admitted=\"weight\"\|never starts ahead\|def _slots_text" scripts plugins tests | head -30
Exit: 0
Output:
    scripts/board.html:753:  const admitted = by && m.used ? `; by measured fit ${by.fit}, by fixed weight ${by.weight}` : "";
    plugins/factory/README.md:370:  on its fixed weight never starts ahead of it. With no history, too little, no reading
    plugins/factory/README.md:431:  `cpu` while they are but, admitted by measured fit, its cores don't fit (`cores busy`). A step
    plugins/factory/README.md:439:  them how many of the pool's slots are in use, by kind of step and by measured fit or fixed
    plugins/factory/README.md:445:  slots or, admitted by measured fit, for cores (`pool`, the two together) and for memory
    scripts/sdlc.py:12477:            f"by measured fit {by['fit']}, by fixed weight {by['weight']}"
    plugins/factory/scripts/factory.py:1132:    one. The fixed weight: a step admitted by measured fit takes `fit_weight()`, never more than
    plugins/factory/scripts/factory.py:5781:def _slots_text(kind: str, need: int) -> str:
    plugins/factory/scripts/factory.py:5852:    Admitted by measured fit (366): as it enters, with `measured_cores()` of its step and level
    plugins/factory/scripts/factory.py:5969:                    used.update(weight=need, admitted="weight")
    plugins/factory/scripts/factory.py:6152:# Admission by measured fit (366): what a step's `(step, level)` has used, from the history every
    tests/test_gate_queue.py:942:    assert "by_admission" in line and "by measured fit" in line and "by fixed weight" in line
    tests/test_gate_queue.py:947:    were admitted by measured fit and by fixed weight."""
    tests/test_gate_queue.py:958:                    "by measured fit 2, by fixed weight 1"), line  # fmt: skip
    tests/test_machine.py:2788:# ---------------------------------------------------------------- 366: admission by measured fit

### Call 5

Command:
    sed -n 5775,5800p plugins/factory/scripts/factory.py; sed -n 12460,12485p scripts/sdlc.py; sed -n 745,760p scripts/board.html; sed -n 930,962p tests/test_gate_queue.py; sed -n 364,372p plugins/factory/README.md; grep -n "R8\|no reading\|_read_cpu" tests/test_machine.py | head -30
Exit: 0
Output:
    668:    """R4, R8: autopilot's planner and a seed's spec-writer take an agent's weight too: with the
    887:# ---------------------------------------------------------------- each kind (R4, R8, R9, R11)
    958:    """R4, R8: with the pool full, no step starts its command, session or checks; past the wait
    1011:    """R8: `accept` and `precheck` past the wait refuse, with no attempt, landing step or ready
    1132:    pressure (`null` for no reading) and when, as a UTC stamp."""
    1523:    """360 R8: a use row written mid-rebase is staged by `resolve --continue`."""
    2193:    """376 R8: this repo's own `.claude/settings.json`, as it is, keeps holds per command under
    2463:# ---------------------------------------------------------------- 374 R7, R8: a call's own timeout
    2483:    """374 R7, R8: a per-command session is started with `--settings` holding one `PreToolUse`
    2544:    """374 R8: a Bash call's positive `timeout` is raised by `COMMAND_WAIT`, capped at the
    2570:    """374 R8: no positive timeout, input it can't read, or a tool but Bash: nothing printed, exit
    2576:    """374 R8: whatever it prints carries no `permissionDecision`, so a host's rules and the
    2584:# ---------------------------------------------------------------- R8: a gate and a session
    2590:    """R8: a pool of 4, the gate weighing 3 and the agents' room slots 2 and 3, slot 3 held by
    2858:    """366 R3: no reading under the suite's switch, with no `getloadavg` (Windows), when reading
    3059:@pytest.mark.parametrize("case", ["no history", "too little", "no reading", "raises"])
    3069:    value = {"no reading": None, "raises": OSError("no reading")}.get(case, 9.0)
    3076:    assert len(read) == (1 if case in ("no reading", "raises") else 0), read
    3133:    """366 R8: a step admitted by fit whose reading fails while it waits rewrites its ticket to
    3545:    """370 R8: with the pool full, a fit gate waits on the same `SLOT_WAIT` clock and past it

### Call 6

Command:
    sed -n 3125,3185p tests/test_machine.py
Exit: 0
Output:
            stack.enter_context(factory.machine_slots(root, machine, "001-other", "agent"))  # slot 9
            fds = [os.open(where / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT)
                   for k in range(4, 9)]  # fmt: skip
            for fd in fds:
                stack.callback(os.close, fd)
                assert factory._try_lock(fd)
            head = factory._take_ticket(where, "002-head", "land", 0, "gate", 7)
            stack.callback(factory._drop_ticket, where, *head)
            noted, real = [], factory._note_cause
            monkeypatch.setattr(factory, "_note_cause",
                                lambda w, t, c: noted.append(c) or real(w, t, c))  # fmt: skip
            # The head, a landing's gate of 7, is owed slots 0 to 3, the only ones free: this one
            # takes none of them, though its cores fit, and though they don't.
            for load, cause in ((0.0, "slots"), (9.5, "cpu")):
                noted.clear()
                read = _readings(monkeypatch, 0.0, load)
                with (
                    pytest.raises(factory.SlotWaitExpired),
                    factory.machine_slots(root, machine, "008-x"),
                ):

### Call 7

Command:
    uv run --group dev pytest tests/test_machine.py::test_a_fallback_mid_wait_is_announced_once -q
Exit: 1
Output:
            with (
                factory.machine_slots(root, machine, "001-other", "agent"),
                factory.machine_slots(root, machine, "008-x", "gate"),
            ):
                pass
            err = capsys.readouterr().err
            said = [ln for ln in err.splitlines() if "fixed weight" in ln]
    >       assert said == ["008-x: no CPU reading now, so this step waits on its fixed weight: "
                            "7 gate slots"], err  # fmt: skip
    E       AssertionError: 008-x: waiting for cores (9.5 of 10 in use, this step needs 2.0)
    E
    E       assert [] == ['008-x: no C...7 gate slots']
    E
    E         Right contains one more item: '008-x: no CPU reading now, so this step waits on its fixed weight: 7 gate slots'
    E         Use -v to get more diff

    tests/test_machine.py:3171: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_fallback_mid_wait_is_announced_once - As...
    1 failed in 1.09s

### Call 8

Command:
    uv run --group dev pytest tests/test_machine.py::test_a_fallback_mid_wait_is_announced_once tests/test_machine.py::test_a_reading_that_fails_mid_wait_falls_back_to_the_fixed_weight -q
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.45s

### Call 9

Command:
    sed -n 925,930p tests/test_gate_queue.py | grep -n "def "; grep -n "def test.*admi" tests/test_gate_queue.py
Exit: 0
Output:
    4:def test_the_board_counts_holds_by_admission(tmp_path) -> None:
    928:def test_the_board_counts_holds_by_admission(tmp_path) -> None:
    945:def test_status_says_how_each_held_step_was_admitted(tmp_path, capsys, monkeypatch) -> None:

### Call 10

Command:
    uv run --group dev pytest tests/test_gate_queue.py::test_the_board_counts_holds_by_admission tests/test_gate_queue.py::test_status_says_how_each_held_step_was_admitted -q
Exit: 1
Output:
            finally:
                for fd in fds:
                    os.close(fd)
            [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
            slots = sdlc.machine_use(root)["slots"]
    >       assert line == (f"■ Machine: 3 of {slots} slots in use (gate 2, agent 1); "
                            "slots by measured fit 2, by fixed weight 1"), line  # fmt: skip
    E       AssertionError: ■ Machine: 3 of 10 slots in use (gate 2, agent 1); by measured fit 2, by fixed weight 1
    E       assert '■ Machine: 3...ixed weight 1' == '■ Machine: 3...ixed weight 1'
    E
    E         Skipping 41 identical leading characters in diff, use -v to show
    E         - agent 1); slots by measured fit 2, by fixed weight 1
    E         ?           ------
    E         + agent 1); by measured fit 2, by fixed weight 1

    <path-to-clone>/.claude/worktrees/411-machine-words-say-what-they-count/tests/test_gate_queue.py:957: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_gate_queue.py::test_the_board_counts_holds_by_admission - a...
    FAILED tests/test_gate_queue.py::test_status_says_how_each_held_step_was_admitted
    2 failed in 0.48s

### Call 11

Command:
    uv run --group dev pytest tests/test_gate_queue.py::test_the_board_counts_holds_by_admission tests/test_gate_queue.py::test_status_says_how_each_held_step_was_admitted tests/test_machine.py::test_a_fallback_mid_wait_is_announced_once tests/test_machine.py::test_a_reading_that_fails_mid_wait_falls_back_to_the_fixed_weight -q
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 0.77s

### Call 12

Command:
    grep -rn "by measured fit [0-9]\|by measured fit {" docs README.md guide skills plugins 2>/dev/null | head
Exit: 0
Output:
    docs/REFERENCE.md:1130:by measured fit 0, by fixed weight 8 · memory: no pressure at <time>`, from the holds the running steps keep, a hand gate's among them, and the memory

### Call 13

Command:
    uv run --group dev ruff check scripts/sdlc.py plugins/factory/scripts/factory.py tests/test_machine.py tests/test_gate_queue.py && uv run --group dev ruff format --check scripts/sdlc.py plugins/factory/scripts/factory.py tests/test_machine.py tests/test_gate_queue.py
Exit: 0
Output:
    All checks passed!
    4 files already formatted

### Call 14

Command:
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it'
Exit: 0
Output:
    (Bash completed with no output)

### Call 15

Command:
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'slots by measured fit <n>, by fixed weight <n>' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'slots by measured fit 0, by fixed weight 8'
Exit: 75
Output:
    411-machine-words-say-what-they-count: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 16

Command:
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'slots by measured fit <n>, by fixed weight <n>' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'slots by measured fit 0, by fixed weight 8'
Exit: 0
Output:
    (Bash completed with no output)

### Call 17

Command:
    uv run --group dev pytest -q -n 2 tests/test_feature_map.py tests/test_nothing_local.py tests/test_gate_queue.py
Exit: 75
Output:
    411-machine-words-say-what-they-count: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 18

Command:
    uv run --group dev pytest -q -n 2 tests/test_feature_map.py tests/test_nothing_local.py tests/test_gate_queue.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 87%]
    ..........                                                               [100%]
    82 passed in 53.44s

