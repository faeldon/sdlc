# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: af30bea7-1a38-4a05-bab7-1d195971a1c1
Task: review

### Call 1

Command:
    cd .sdlc/work/598-agents-room-follows-remote-gates && ls -R . | head -50 && cat intent.md && cat build/round-1.gate.md | head -40; cat checks.md; cat decisions.md 2>/dev/null | head -20; git log --oneline -5; git diff --stat $(git merge-base HEAD main) HEAD | tail -20
Exit: 0
Output:
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The docs name the wide room

    598 R10: the factory README, MACHINE.md and REFERENCE.md each name the wide room and the
    `agents <n> of <n>` figure, and the README no longer states the agents' bound without its
    exception. Prose edits are the only way these could go, so a revert alone fails it.

    ```sh
    for f in plugins/factory/README.md plugins/factory/MACHINE.md docs/REFERENCE.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'wide room' || exit 1; done && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'agents 6 of 6, small co
    ```
    13d6dfd6 Close 594-landing-scans-every-pushed-file
    d6f43f69 The landing's leak scan reads every file it would push
    d93f58fc Close 590-retro-reads-the-issue-register
    12d6cf93 Retro reads the issue register's history
    1e0e9aec Close 585-triage-adopts-the-filed-issue

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/598-agents-room-follows-remote-gates && sed -n 1,200p .sdlc/work/598-*/spec.md; git status --short | head -20
Exit: 0
Stages: 0 0
Output:
    - The person's own checks, which spend real runs:
      - During a factory run with remote round gates and several reviewers starting together, `sdlc.py status` shows `agents 6 of 6, small commands <n> of 17` while reviewers' commands run.
      - Each change's `runs/machine-waits.jsonl` afterwards shows no `step: command` row with seconds on the pool while `small commands` was under 17.
      - During a fallback (no `gate.mirror`, so `round_remote` exits 75), a round's local `check` starts once the commands then running end, and its `Waited:` is close to what it was before this change.

     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/MACHINE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/machine_pool.py
     M scripts/board.html
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_factory_loop.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_machine.py
    ?? .sdlc/work/598-agents-room-follows-remote-gates/

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_board.py -k "wide or room or admitted or hand_gate or machine_doc or ticket" 2>&1 | tail -8; uv run --quiet --script scripts/sdlc.py status 2>&1 | grep -n "Machine"; for f in plugins/factory/README.md plugins/factory/MACHINE.md docs/REFERENCE.md; do tr -s '[:space:]' ' ' < $f | grep -cF 'wide room'; done; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF 'agents 6 of 6, small commands 9 of 17'; tr -s '[:space:]' ' ' < plugins/factory/MACHINE.md | grep -cF 'agents <used> of <size>'; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF 'agents <n> of <n>'; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF 'Agents together never hold more than the pool less'
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 40%]
    ........................................................................ [ 81%]
    ................................                                         [100%]
    176 passed in 29.62s
    41:■ Machine: 5 of 18 slots in use (agent 5); agents 5 of 6, small commands 5 of 17; slots by measured fit 5, by fixed weight 0 · cpu 0.7× (12.6 on 18 cores) · mem 0.8× (29.3 GB of 36) · 0m ago
    1
    1
    1
    1
    1
    1
    0

### Call 4

Command:
    for t in test_the_wide_room_is_every_slot_but_the_turn test_only_a_small_command_takes_the_wide_room test_a_host_without_a_remote_round_gate_keeps_the_agents_room test_a_waiting_gate_keeps_small_commands_in_the_agents_room test_a_check_inside_a_session_starts_once_the_small_commands_end test_status_names_the_agents_room test_the_board_names_the_agents_room; do echo $t $(grep -rl "def $t" tests | tr '\n' ' '); done
Exit: 0
Output:
    test_the_wide_room_is_every_slot_but_the_turn tests/test_machine.py
    test_only_a_small_command_takes_the_wide_room tests/test_machine.py
    test_a_host_without_a_remote_round_gate_keeps_the_agents_room tests/test_machine.py
    test_a_waiting_gate_keeps_small_commands_in_the_agents_room tests/test_machine.py
    test_a_check_inside_a_session_starts_once_the_small_commands_end tests/test_machine.py
    test_status_names_the_agents_room tests/test_gate_queue.py
    test_the_board_names_the_agents_room tests/test_gate_queue.py

