# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0259af00-68e5-4699-98fc-0d21a2410b3b
Task: land-review

### Call 1

Command:
    ls .sdlc/work/598-agents-room-follows-remote-gates .sdlc/work/598-agents-room-follows-remote-gates/build; git diff 093c98abe317074c6c8a874de23ab1d5037d08ef...HEAD --stat; cat .sdlc/work/598-agents-room-follows-remote-gates/intent.md
Exit: 0
Output:
      - `CAUSE_WORDS` is the same in `sdlc.py` and `board.html`;
      - Windows rules for any new subprocess.

    ## Constraints

    - No gate that runs locally waits longer than it does today because agents took its room.
    - A host with no remote gate behaves exactly as today.
    - How gates run is read from the base branch's config, as `risk_paths()` reads it, so a change
      can't widen its own agents' room.
    - The machine line stays one line.

    ## Open questions

    - ~~How large is the agents' room when gates run remotely first: the whole pool, or the pool less
      one gate's measured-fit weight kept for a fallback?~~ Resolved: only an agent's `small` commands get the wide room, every slot but the gates' turn (17 of 18), on a remote-first base branch; every other hold keeps today's agents' room (spe
    - ~~What happens to agents already holding slots when a local fallback gate needs them: does the
      gate wait for them to finish, or take the next freed ones ahead of queued agents?~~ Resolved: while a gate or accept ticket waits, `small` commands keep to the agents' room, and no running command is held back (spec R5, R6).
    - ~~Does the agents' room follow `[commands] round_remote` alone, or also whether recent remote runs
      have been falling back (a billing stop, an outage)?~~ Resolved: config alone, `round_check` and `round_remote` on the base branch (spec R3, R7).
    - ~~Should the `slots full` wait say which room is full, `agent slots full` or `gate turn busy`?~~ Resolved: no; the machine line's new `agents <n> of <n>` figures make the wait checkable, and `CAUSE_WORDS` stays shared and unchanged (spec

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/598-agents-room-follows-remote-gates/.sdlc/work/598-agents-room-follows-remote-gates && cat checks.md; sed -n 1,160p spec.md; cat build/round-1.gate.md build/land-1.gate.md | head -60
Exit: 0
Stages: 0 0
Output:
        ^[[36;1muv run --group dev python tests/remote_gate.py shard "$SHARD" 4^[[0m
        shell: /usr/bin/bash -e {0}
        env:
          REF: 19dd267df20a5423fed9e4c2a01015aa4ea4680f
          SHARD: 1
          CHANGED:
          CHANGED_SET: false
          UV_CACHE_DIR: /home/<name>/work/_temp/setup-uv-cache
        ##[endgroup]
        bringing up nodes...
        bringing up nodes...

        F                                                                        [100%]
        =================================== FAILURES ===================================
        ______________________ test_the_step_memos_change_no_step ______________________
        [gw1] linux -- Python 3.14.4 /home/<name>/work/<checkout>/.venv/bin/python

        tmp_path = PosixPath('/tmp/pytest-of-runner/pytest-0/popen-gw1/test_the_step_memos_change_no_0')
        capsys = <_pytest.capture.CaptureFixture object at 0x7f00f9c01be0>
        monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x7f00f9c8ce20>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/598-agents-room-follows-remote-gates && head -30 .sdlc/work/598-*/build/land-1.gate.md; grep -n "Attempt\|Verdict\|Scope" .sdlc/work/598-*/build/land-1.gate.md; git status --short | head; tail -30 .sdlc/work/598-*/build/land-1.gate.md
Exit: 0
Output:
                    assert readings[-1]["next"] == "done", readings[-1]
                    assert any(r.get("next") == "eject" for r in readings), "the train ejects bb"
                    runs[name] = seen
        >       assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"
        E       AssertionError: 539 git processes
        E       assert 539 <= 532
        E        +  where 539 = len([('-C', '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_the_step_memos_change_no_0/on/host', 'worktree', 'list', '--por...the_step_memos_change_no_0/on/host/.claude/worktrees/001-aa', 'ls-files', '-z', '--othe

        tests/test_train.py:6622: AssertionError
        =========================== short test summary info ============================
        FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionError: 539 git processes
        assert 539 <= 532
         +  where 539 = len([('-C', '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_the_step_memos_change_no_0/on/host', 'worktree', 'list', '--por...the_step_memos_change_no_0/on/host/.claude/worktrees/001-aa', 'ls-files', '-z', '--others', '--
        1 failed in 12.18s
        remote-gate-time 3.995 tests/test_train.py
        ##[error]Process completed with exit code 1.
        The remote gate's failures:
        FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionError: 539 git processes
        Remote gate red (red at gate (1): pytest): run 51950869841
        check.sh --failed: running pytest alone, on the 1 test id attempt 1 of the red gate names

### Call 4

Command:
    git log --oneline -3; git diff 093c98a...HEAD -- tests/test_train.py; SDLC_CPUS=${SDLC_CPUS:-2} timeout 600 uv run --group dev pytest tests/test_train.py::test_the_step_memos_change_no_step -q -n 0 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    diff --git a/tests/test_train.py b/tests/test_train.py
    index f06b53c5..824bd05e 100644
    --- a/tests/test_train.py
    +++ b/tests/test_train.py
    @@ -6581,8 +6581,11 @@ COMPARED = ("next", "change", "state", "verdict", "refusals")
     # Counted on `test_the_step_memos_change_no_step`'s memo-on run since 416. 515 on the base branch
     # before 558, at the bound; 532 with its reading of the base branch's `[register] backend`, one
     # `show` a command (`base_config()`) and the factory's own where no other reader asked, the bound
    -# that exactly (558's notes.md).
    -TRAIN_GIT_BOUND = 532
    +# that exactly (558's notes.md). 531 on the stack before 598; 539 with its reading of the base
    +# branch's `round_check` and `round_remote` in every `load_config()` (the wide room), 533 once that
    +# reading is kept a commit a process (`_base_file()`) and shown with the argv the base's other
    +# readers give, the bound that exactly.
    +TRAIN_GIT_BOUND = 533


     @needs_uv
    .                                                                        [100%]
    1 passed in 8.64s

### Call 5

Command:
    timeout 800 uv run --group dev pytest tests/test_machine.py tests/test_hand_gate.py tests/test_board.py -q -k "wide or agents_room or admitted or machine_line or checkout or read_ticket or waiting_gate or small or quotes" -n 2 2>&1 | tail -8; timeout 300 uv run --group dev pytest tests/test_gate_queue.py -q -k "wide or waiting_gate or slot_ranges or fill_the_room or ticket" -n 2 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......................................................                   [100%]
    54 passed in 6.56s
    bringing up nodes...
    bringing up nodes...

    ................................                                         [100%]
    32 passed in 6.53s

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py status 2>&1 | grep -n "Machine" ; grep -n "round_remote\|round_check" .sdlc/config.toml | head -3; grep -c "wide room" plugins/factory/README.md plugins/factory/MACHINE.md docs/REFERENCE.md; for f in plugins/factory/README.md plugins/factory/MACHINE.md docs/REFERENCE.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'wide room' || echo MISS $f; done; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF 'agents 6 of 6, small commands 9 of 17'; tr -s '[:space:]' ' ' < plugins/factory/MACHINE.md | grep -cF 'agents <used> of <size>'; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF 'agents <n> of <n>'; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF 'Agents together never hold more than the pool less'
Exit: 0
Output:
    62:■ Machine: 4 of 18 slots in use (agent 4); agents 4 of 6, small commands 4 of 17; slots by measured fit 4, by fixed weight 0 · cpu 0.4× (7.3 on 18 cores) · mem 0.7× (25.4 GB of 36) · 0m ago
    15:# the factory runs its local command here, on a gate's share: `round_remote` falls back to
    16:# `round_check`.
    17:round_check = "./check.sh --round"
    plugins/factory/README.md:2
    plugins/factory/MACHINE.md:3
    docs/REFERENCE.md:1
    1
    1
    1
    0

