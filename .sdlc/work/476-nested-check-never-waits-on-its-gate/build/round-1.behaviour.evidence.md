# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9876d872-6b9f-452c-b55c-21b388484dbe
Task: review

### Call 1

Command:
    cd .sdlc/work/476-nested-check-never-waits-on-its-gate && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; git log --oneline -3; git diff --stat $(git merge-base HEAD main)..HEAD | tail -15
Exit: 0
Output:
    - A step not inside an agent's session sees no change in how it is admitted.
    - `MACHINE_HELD` stays a scheduling hint: an agent forging it only jumps its own check's wait.

    ## Open questions

    - How does a nested check know which live hold is its own session's command (a token in its
      environment beside `MACHINE_HELD`, or its parent process), so it leaves out that hold alone?

    ## Approach

    In `take_plan()`, skip the `cause` `cpu` gate's kept turn when `strict` (and in the
    `factory_records.py` copy). In the nested check's fit (`_take_place()` and `_slot_wait()`'s cores
    logic), leave out of `_cpu_busy()` the hold of the agent command the check runs inside, found from
    what `command-run` gives the session's environment, and leave out of `_waiting_cores()` the
    tickets ahead that `strict` already lets it pass. Test each piece with pure tests on `take_plan()`
    and the cores functions, and one test that rebuilds the 2026-12-19 deadlock and shows the check
    admitted.
    4339791b File 2026-12-19-36
    ed293950 Close 473-unsplit-citation-says-why
    90403783 A citation inside a call the evidence check can't split says so, and what to run instead

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/476-nested-check-never-waits-on-its-gate && cat .sdlc/work/476-nested-check-never-waits-on-its-gate/build/round-1.gate.md | head -20; git status --short | head; git diff --stat HEAD~1 | tail; git log --oneline -3; grep -n "nested\|strict" tests/test_gate_queue.py tests/test_machine.py | head -40
Exit: 0
Output:
    tests/test_machine.py:278:def test_a_nested_check_counts_only_what_could_start(mod) -> None:
    tests/test_machine.py:279:    """A check inside an agent (`strict`) leaves out a ticket ahead whose whole weight doesn't fit
    tests/test_machine.py:284:    assert mod.take_plan(queue, "c", free, 10, 1, strict=True) == list(range(6))
    tests/test_machine.py:330:        assert factory.take_plan([_t("c", "gate", need)], "c", free, slots, jobs, strict=True)
    tests/test_machine.py:867:        monkeypatch.setattr(factory, "_take_place", _not_strict(factory._take_place))
    tests/test_machine.py:872:def _not_strict(real):
    tests/test_machine.py:875:    def place(fds, queue, mine, slots, gate_jobs, strict):
    tests/test_machine.py:1451:    assert row["share"] == int(SHARES[kind]) and row["pool"] == 6 and row["nested"] == 0, row
    tests/test_machine.py:1466:    assert (row["step"], row["weight"], row["nested"]) == ("check", 3, 1), row
    tests/test_machine.py:1624:    assert (row["cpu"], row["weight"], row["nested"]) == (2.0, 3 if pooled else 0, held), row
    tests/test_machine.py:2051:    command's 1, with the strict plan: with the agents' room full (the command's own slot and
    tests/test_machine.py:2577:    named = dict(zip(words[7:-2:2], words[8:-2:2], strict=True))
    tests/test_machine.py:3905:def test_a_nested_check_passes_a_gate_waiting_on_cores(mod) -> None:
    tests/test_machine.py:3906:    """476: a check inside an agent's session (`strict`) behind a fit gate waiting for cores
    tests/test_machine.py:3908:    session waiting on the check holds cores the gate waits for. A step that isn't nested waits
    tests/test_machine.py:3914:    assert mod.take_plan([ahead, check], "c", free, 10, 1, strict=True) == list(range(6))
    tests/test_machine.py:3915:    assert mod.take_plan([ahead, check], "c", free, 10, 1) is None, "370 D1, not nested"
    tests/test_machine.py:3919:        assert mod.take_plan([waiting, check], "c", free, 10, 1, strict=True) is None, cause
    tests/test_machine.py:3922:def test_the_nested_check_deadlock_of_2026_12_19_clears(tmp_path, monkeypatch) -> None:
    tests/test_machine.py:3967:def test_a_nested_check_never_waits_on_cores(tmp_path, monkeypatch, capsys) -> None:

### Call 3

Command:
    git diff -- plugins scripts; sed -n 3900,4040p tests/test_machine.py
Exit: 0
Output:
    def _mended_stream() -> str:
        """A session that ran `git diff` and replied with a verdict, as `claude` streams it."""
        use = {"type": "tool_use", "id": "toolu_1", "name": "Bash", "input": {"command": "git diff"}}
        done = {"type": "tool_result", "tool_use_id": "toolu_1", "content": "diff", "is_error": False}
        text = {"type": "text", "text": "VERDICT: PASS\n\nThe diff holds each requirement."}
        events = [
            {"type": "assistant", "message": {"content": [use]}, "parent_tool_use_id": None},
            {"type": "user", "message": {"content": [done]}, "parent_tool_use_id": None},
            {"type": "assistant", "message": {"content": [text]}, "parent_tool_use_id": None},
            {"type": "result", "subtype": "success", "is_error": False, "result": "x"},
        ]
        return "\n".join(json.dumps(e) for e in events) + "\n"


    def test_an_unrun_mend_holds_its_session_whole(tmp_path, capsys, monkeypatch, slots_on) -> None:
        """419 R11: with per-command holds on, the mend of a reply whose commands were refused for
        room holds an agent's weight for its whole session: its env names no
        `CLAUDE_CODE_SHELL_PREFIX` and carries `SDLC_MACHINE_HELD`, so none of its commands can exit
        75 for room; it is told the `unrun` part, resumes its own session, and records `unrun` as its
        cause. Its session ran its commands, so its line leaves `runs/unrun`."""

### Call 4

Command:
    uv run --group dev pytest tests/test_machine.py -q -n 2 -k "nested or deadlock" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 0.38s

### Call 5

Command:
    uv run --group dev pytest tests/test_modules.py tests/test_gate_queue.py -q -n 2 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 53%]
    ........................................................................ [ 79%]
    .......................................................                  [100%]
    271 passed in 25.00s

