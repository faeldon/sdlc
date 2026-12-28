# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: aff64f25-3953-43d4-9c9c-3aee5c07dec4
Task: review

### Call 1

Command:
    cd .sdlc/work/665-gate-queue-says-which-wait && ls; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -40; git log --oneline -3; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1)..HEAD | tail -15
Exit: 0
Output:
    (`sdlc.py` `CAUSE_WORDS`, printed near 17375; `board.html` `CAUSE_WORDS`, rows near 1568, card
    `machineWait` near 1425), shows each waiting step with one of four words: "slots full", "memory
    pressure", "cores reserved" or "cause unknown". The ticket carries only `cause` (`slots`,
    `memory`, `cpu` or none; `run_records.read_ticket()`, `TICKET_CAUSES`), written by
    `machine_pool.machine_slots()` and the hand gate's copy in `sdlc.py`. Each word hides several
    waits, and the person can't tell them apart:

    - On 2026-12-28, 661 and 659 sat at "cores reserved" on an idle machine (load 3.0 of 18) behind
      660's remote check, which had declared 10.2 cores it never used (bug 2026-12-28-33, change 664).
      The person read "cores reserved" as CPU in use; it was cores *booked* by another hold.
    - `cpu` is any of: cores booked by other holds, the load itself, CPU stalled (Linux PSI), or a
      step that would fit but is behind one ahead owed cores (no overtaking).
    - `memory` is any of: pressure the factory's own steps make, pressure from a process outside it
      (which waiting won't clear; `outside_pressure()` already tells it, but only command-run and the
      agent start read it), the critical level, or pressure whose holder can't be read.
    - `slots` is any of: every slot held, a gate's share (3/4 of the pool) not free, the agents' room
      full while other slots are free, the gates' turn held by another gate, free slots owed to steps
      ahead in line, or the turn kept for a gate ahead that waits for cores.
    ...
    </persisted-output>

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/665-gate-queue-says-which-wait && sed -n 1,400p .sdlc/work/665-gate-queue-says-which-wait/spec.md | head -150; echo ====; cat .sdlc/work/665-gate-queue-says-which-wait/checks.md; echo ===; head -30 .sdlc/work/665-gate-queue-says-which-wait/build/round-1.gate.md; git status --short | head -20; git diff --stat main...HEAD 2>/dev/null | tail -12
Exit: 0
Output:
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
     M docs/REFERENCE.md
     M plugins/factory/MACHINE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/machine_pool.py
     M scripts/board.html
     M scripts/board.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_machine.py
    ?? .sdlc/work/665-gate-queue-says-which-wait/

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests/test_gate_queue.py tests/test_hand_gate.py -k "wait or deciding or step or urgent or older or slot_wait or words or hand_gate" 2>&1 | tail -8; uv run --group dev pytest -q -n 2 tests/test_machine.py -k "behind or memory_wait or cpu_wait or fallback or written_when or names_itself or names_whose" 2>&1 | tail -8; uv run --group dev pytest -q tests/test_board.py -k "queue_row or machine_wait" 2>&1 | tail -5; for f in plugins/factory/MACHINE.md docs/REFERENCE.md plugins/factory/README.md; do for w in 'cores booked' behind deciding fallback; do grep -qF "$w" $f && echo ok || echo MISSING $f $w; done; done | sort | uniq -c
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 35%]
    ........................................................................ [ 70%]
    ............................................................             [100%]
    204 passed in 22.98s
    bringing up nodes...
    bringing up nodes...

    ................................                                         [100%]
    32 passed in 3.31s
    ..                                                                       [100%]
    2 passed, 754 deselected in 0.67s
      12 ok

### Call 4

Command:
    for t in test_a_wait_that_wont_read_leaves_the_ticket test_an_older_ticket_reads_as_its_cause test_a_new_ticket_says_deciding test_slot_wait_agrees_with_take_plan test_each_slots_wait_names_itself test_a_step_behind_in_line_says_so_under_pressure test_each_memory_wait_names_whose test_each_cpu_wait_names_itself test_a_wait_is_written_when_it_changes test_each_step_names_itself test_a_fallback_says_so test_urgent_says_marked_or_aged test_each_wait_has_its_words test_status_says_which_wait test_a_queue_row_says_which_wait test_a_machine_wait_is_one_line test_the_hand_gate_says_which_wait; do printf "%s %s\n" $t $(grep -l "def $t" tests/*.py | tr '\n' ' '); done
    uv run --group dev python - <<'E'
    import importlib.util,sys
    s=importlib.util.spec_from_file_location("rr","scripts/run_records.py");m=importlib.util.module_from_spec(s);sys.modules["rr"]=m;s.loader.exec_module(m)
    for w in [{"kind":"cpu-booked","need":10.2,"reserved":10.2,"cores":18,"load":3.0,"owed":0.0,"holder":{"change":"660-x","step":"remote-check","cores":10.2},"others":0},{"kind":"pool-full","size":18,"holders":[{"change":"660-x","step":"remote-check","slots":10}],"rest":0}]:
        try: print(m.wait_words(w))
        except Exception as e: print("ERR",repr(e))
    E
Exit: 0
Output:
    test_a_wait_that_wont_read_leaves_the_ticket tests/test_gate_queue.py
    test_an_older_ticket_reads_as_its_cause tests/test_gate_queue.py
    test_a_new_ticket_says_deciding tests/test_gate_queue.py
    tests/test_hand_gate.py
    test_slot_wait_agrees_with_take_plan tests/test_gate_queue.py
    test_each_slots_wait_names_itself tests/test_gate_queue.py
    test_a_step_behind_in_line_says_so_under_pressure tests/test_machine.py
    test_each_memory_wait_names_whose tests/test_machine.py
    test_each_cpu_wait_names_itself tests/test_machine.py
    test_a_wait_is_written_when_it_changes tests/test_machine.py
    test_each_step_names_itself tests/test_gate_queue.py
    test_a_fallback_says_so tests/test_machine.py
    test_urgent_says_marked_or_aged tests/test_gate_queue.py
    test_each_wait_has_its_words tests/test_gate_queue.py
    test_status_says_which_wait tests/test_gate_queue.py
    test_a_queue_row_says_which_wait tests/test_board.py
    test_a_machine_wait_is_one_line tests/test_board.py
    test_the_hand_gate_says_which_wait tests/test_hand_gate.py
    cores booked: needs 10.2, 660's remote check holds 10.2 of 18 (load 3.0)
    ERR KeyError('others')

