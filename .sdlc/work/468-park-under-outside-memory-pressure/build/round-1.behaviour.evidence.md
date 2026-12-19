# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4c79e4ea-d8d7-45ee-a34c-21b3a57d521d
Task: review

### Call 1

Command:
    cd .sdlc/work/468-park-under-outside-memory-pressure && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -120
Exit: 0
Output:
    - **Not counting the mend at all for an outside-unrun reply.** Each mend is a paid session, so pressure that keeps coming back would mean unbounded sessions. One rerun per role per round is the bound.
    - **The subtraction: dropping `COMMAND_WAIT`, or the memory wait altogether.** That loses the common case the intent keeps, pressure the factory's own gates cause that clears as they finish.
    - **Parking a gate at once on outside pressure.** The intent doesn't ask for it, and a gate already parks on `MEMORY_BUSY` after its wait.
    - **Parking `mend`, `decided`, `reask`, landing and patch tasks.** `verdicts` doesn't name `mend` or `decided` as a `TASK_STEP` step, so a park couldn't stand in front of them and the supervisor would loop on the refusal. A reask follows th
    - **Naming the process in `HOLDER:`.** `runs/parked.md` reaches history with the change.
    - **Windows through `tasklist`.** It gives no parent pid, so the factory's own share can't be read, and `wmic` is retired. PowerShell's process query takes seconds a reading. Windows keeps today's behaviour, and the per-command holds that c
    - **macOS's physical footprint (`top`, `footprint`) instead of rss.** One is slow and the other needs privileges. rss on both sides of the comparison undercounts both alike.
    - **Leaving `.flag` on the deploy's failed line while renaming the register's.** The misleading name the nit retires would then live on in the other use.

    ## Verification

    Run `./check.sh`. It is healthy when ruff, the formatter check and `claude plugin validate --strict` are clean and pytest is green with no test collected as zero.

    Run `uv run --group dev pytest -q tests/test_machine.py tests/test_factory_park.py tests/test_unrun.py tests/test_board.py tests/test_modules.py tests/test_autopilot.py tests/test_metrics.py tests/test_sdlc.py -n auto --dist worksteal`. It

    Run `uv run --group dev pytest -q -m portable`. The pure readers (R1, R2, R5, R12) and the Windows `process_list()` case are marked `portable` and pass.

    The `checks.md` sections *The agent park is in the docs* and *The board's .flag rule is retired* exit 0, through `factory.py precheck` and `accept`.

    The person's check, on a real machine (no paid run): hold memory from outside the factory (a large `bytearray` in a separate `python`) until `sysctl kern.memorystatus_vm_pressure_level` reads 2 or more. Then run a factory build to a review

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/468-park-under-outside-memory-pressure && cat .sdlc/work/468-*/checks.md; head -30 .sdlc/work/468-*/build/round-1.gate.md; git status --short | head -30
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/parking.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/board.html
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/in_process.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_park.py
     M tests/test_gate_queue.py
     M tests/test_git_reads.py
     M tests/test_machine.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_sdlc.py
     M tests/test_unrun.py
    ?? .sdlc/work/468-park-under-outside-memory-pressure/

### Call 3

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_factory_park.py tests/test_unrun.py tests/test_board.py tests/test_modules.py tests/test_autopilot.py tests/test_metrics.py -n "${SDLC_CPUS:-2}" --dist worksteal 2>&1 | tail -15
Exit: 0
Output:
    s.........ss.....s.........ss..............ss......sssssssss..s......... [ 46%]
    .......sssss.ss..s......sss..s.....sss..s....sss..s...sss..s..sss..s..ss [ 50%]
    ..s..s.................................................................. [ 54%]
    ........................................................................ [ 59%]
    ........................................................................ [ 63%]
    ........................................................................ [ 67%]
    ........................................................................ [ 71%]
    ........................................................................ [ 75%]
    ........................................................................ [ 80%]
    ........................................................................ [ 84%]
    ........................................................................ [ 88%]
    ........................................................................ [ 92%]
    ........................................................................ [ 97%]
    ..................................................                       [100%]
    1638 passed, 68 skipped in 270.89s (0:04:30)

### Call 4

Command:
    grep -c "outside the factory" AGENTS.md plugins/factory/README.md plugins/factory/scripts/parking.py plugins/factory/scripts/run_state.py plugins/factory/scripts/factory.py; grep -n "under pressure with whose memory it is\|start into pressure from outside the factory, and parks\|third .what. names memory held outside" plugins/factory/scripts/factory.py; grep -nE 'flag|reg-problem|deploy-failed' scripts/board.html | head
Exit: 75
Output:
    468-park-under-outside-memory-pressure: the machine's slots stayed short for 303s, so the command didn't run

### Call 5

Command:
    grep -c "outside the factory" AGENTS.md plugins/factory/README.md plugins/factory/scripts/parking.py plugins/factory/scripts/run_state.py plugins/factory/scripts/factory.py; grep -n "under pressure with whose memory it is\|start into pressure from outside the factory, and parks\|names memory held outside" plugins/factory/scripts/factory.py; grep -nE 'flag|reg-problem|deploy-failed' scripts/board.html | head
Exit: 0
Output:
    AGENTS.md:0
    plugins/factory/README.md:2
    plugins/factory/scripts/parking.py:2
    plugins/factory/scripts/run_state.py:3
    plugins/factory/scripts/factory.py:12
    6462:# is kept in `MACHINE_READING` (R5), under pressure with whose memory it is (468): the bytes the
    7902:# start into pressure from outside the factory, and parks on `OUTSIDE_BUSY` instead (468).
    10384:# Its third `what` names memory held outside the factory (468 R11), when the wait's last reading
    10951:    """Whether a call refused for room (`_refused_for_room()`) names memory held outside the
    230:.reg-problem, .deploy-failed { font-size: 12px; color: var(--stop); margin-top: 6px; overflow-wrap: anywhere; }
    763:  flag: [["path", { d: "M3.5 14.5V2M3.5 2.5h8.5l-2 3 2 3H3.5" }]],
    764:  "flag-check": [["path", { d: "M3.5 14.5V2M3.5 2.5h8.5l-2 3 2 3H3.5M8.5 12.5l1.5 1.5 3-3.5" }]],
    1000:const YOURS_ICONS = { stop: "landing stopped", flag: "escalated", wrench: "answers not built",
    1001:  "flag-check": "escalation answered", check: "approved" };
    1176:  if (d.state === "failed") out.push(h("p", { class: "deploy-failed" }, d.line || "it failed"), h("p", {}, OWED_HINT));
    1234:  if (reg.problem) return [h("p", { class: "reg-problem" }, reg.problem)];

### Call 6

Command:
    tr -s '[:space:]' ' ' < AGENTS.md | grep -oE 'PARKED: agent|outside the factory' | head -3; grep -nE '\.flag\b|class: "flag"' scripts/board.html | head -3
Exit: 0
Output:
    PARKED: agent
    outside the factory

### Call 7

Command:
    uv run --group dev pytest -q tests/test_sdlc.py -k "machine or outside or reading" -n "${SDLC_CPUS:-2}" 2>&1 | tail -4
Exit: 0
Output:
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 1.73s

