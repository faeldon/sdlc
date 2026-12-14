# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6b8af4ca-9f37-47e9-aae2-0600d23b49e0
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/370-gates-share-the-turn/.sdlc/work/370-gates-share-the-turn && ls -R . && cat intent.md spec.md checks.md decisions.md 2>/dev/null; echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
    ! j "$R" | grep -qF 'the most gates at once inside the pool' &&
    j "$R" | grep -qF '(one gate on its fixed weight at a time by default)' &&
    ! j "$R" | grep -qF '(one gate at a time by default)' &&
    j docs/REFERENCE.md | grep -qF 'A gate admitted by fit takes no turn' &&
    j "$F" | grep -qF 'gate_jobs still bounds the gates admitted by fixed weight at once' &&
    ! j "$F" | grep -qF 'gate_jobs still bounds the gates at once' &&
    j "$F" | grep -qF 'one of which every gate on its fixed weight holds' &&
    j "$F" | grep -qF 'admitted by fit, which takes no turn' &&
    j "$C" | grep -qF 'every gate on its fixed weight holds' &&
    j "$C" | grep -qF 'admitted by fit, takes no turn'
    ```
    # Decisions

    - [x] D1 (behaviour round 1, blocking): A gate on its fixed weight can now start ahead of a fit gate that is earlier in line and waiting for cores, including a landing's gate. Should it? Recommend no. → decided: keep a free turn from ticket
      - OPTION: keep a free turn from tickets behind a fit gate that is waiting on cores — queue order holds as it did before. It needs `take_plan()` and its pinned copy to read the ticket's `cause`, and the fixed gate waits as it does today.
      - OPTION: accept it — no code change, and accepts and agents can already pass such a gate. But fixed or hand gates can then take the machine one after another while a landing's gate waits, until `SLOT_WAIT` expires and stops the train.
      - WHY: the intent says queue order holds and the landing's gate keeps its place at the head. The spec's R7 covers only a fit gate behind other tickets, not this direction.
    - [ ] D2 (approver round 2, look): `plugins/factory/README.md:350-351` — the "never starts ahead of it" claim is false with `gate_jobs = 2`, which is deprecated but still read. The suggested fix is to begin that clause "so under the default
    - [ ] D3 (approver round 2, look): reconsider the approach — The approach holds and another build round isn't worth running: all that is left is to qualify one README sentence with "under the default `gate_jobs`", or to land as built and ca
    SDLC_CPUS=1

### Call 2

Command:
    git diff f870aba5c04c67647ad0cf20b2cabcbb4bc08c4a...HEAD --stat && git log --oneline f870aba5c04c67647ad0cf20b2cabcbb4bc08c4a..HEAD
Exit: 0
Output:
     .../work/370-gates-share-the-turn/runs/mend-causes |    1 +
     .sdlc/work/370-gates-share-the-turn/runs/mended    |    1 +
     .../runs/reviewer-behaviour.sessions               |    3 +
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../370-gates-share-the-turn/runs/spec-draft.md    |  140 +++
     .../runs/spec-questions.md                         |    8 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/370-gates-share-the-turn/runs/step.md   |    6 +
     .sdlc/work/370-gates-share-the-turn/spec.md        |  140 +++
     docs/REFERENCE.md                                  |    6 +-
     plugins/factory/README.md                          |   24 +-
     plugins/factory/scripts/factory.py                 |   62 +-
     scripts/factory_records.py                         |   29 +-
     tests/test_gate_queue.py                           |   19 +
     tests/test_hand_gate.py                            |    1 +
     tests/test_machine.py                              |  281 ++++-
     55 files changed, 4276 insertions(+), 45 deletions(-)
    a4ea6564 Let gates admitted by measured fit share or skip the gate turn

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/370-gates-share-the-turn && git diff f870aba5c04c67647ad0cf20b2cabcbb4bc08c4a...HEAD -- plugins scripts docs tests
Exit: 0
Output:
    -no reading or a reading that fails, it falls back to its fixed weight. `[machine] slots` stays
    +steps, reading the load average (and on Linux CPU pressure) with no subprocess. A gate admitted
    +by fit takes no turn, so two gates whose cores fit together run at once; a gate on its fixed
    +weight still holds one of the first `gate_jobs` slots, its turn. With no history, no reading or a
    +reading that fails, it falls back to its fixed weight. `[machine] slots` stays
     the bound, and no key is added. A step admitted by fit is still told its fixed weight's share in
     `SDLC_CPUS`, below: its share never shrinks with what it measured.

    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index 01a709c9..ce2f0179 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -303,15 +303,15 @@ spec.
     - **One machine budget.** Every heavy step the factory starts, from every worktree, takes a weight
       from one pool of machine slots, the base branch's `[machine] slots` (unset, the usable cores),
       before it starts: a gate (a build round's, a landing's, with or without `--build`) and a `check`
    -  three quarters of the pool, divided by `gate_jobs` when the base branch still sets it (one gate at
    -  a time by default); a `precheck` or `accept` the same; an agent session one slot, held for its
    ...
    </persisted-output>

### Call 4

Command:
    cat build/land-1.gate.md | head -60; cat build/land-accept.md findings.md decision.md entries.md reviews/round-2/behaviour.md
Exit: none (The server-side auto mode classifier gave no verdict for Bash: auto mode reviewed this call without its leading cd, and the shell has moved since, so the review does not cover what would run. This is not a judgment that the action is unsafe)
Output:
    The server-side auto mode classifier gave no verdict for Bash: auto mode reviewed this call without its leading cd, and the shell has moved since, so the review does not cover what would run. This is not a judgment that the action is unsafe

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/370-gates-share-the-turn/.sdlc/work/370-gates-share-the-turn && cat build/land-1.gate.md | head -60; cat build/land-accept.md findings.md decision.md entries.md reviews/round-2/behaviour.md
Exit: 0
Output:
    **Suite.** For the suite's result I rely on the gate record `build/round-2.gate.md`: PASS, with `Scope: round`.

    **Observed, not a CHANGE: D1's protection depends on a ticket cause that can briefly change.**
    - In my first scenario, the landing gate waiting for cores also printed `waiting for 2 gate slots (10 of 10 in use)` while only 2 slots were held. My reading of the code is that another waiter was probing the slot locks at that moment.
    - When that happens, the ticket's `cause` reads `slots` for about 0.25 s. `take_plan()` then stops keeping the free turn, so a fixed gate polling in that window could start ahead, if enough slots remain.
    - I did not get a start-ahead in either run built to allow one (three fixed gates behind, with the shipped 5 s CPU poll and with a 0.1 s poll). With the shipped poll it needs a rare collision.

    **Not run.** The spec's two real-run steps (two measured factory builds, and a hand gate beside a fit gate) are left to the person.

    **Scratch.** My scripts are in `/tmp/b370-r2`. `e2e.py` there is adapted from round 1's scratch script.

    ## Evidence

    $ uv run --group dev python /tmp/b370-r2/e2e.py "$PWD"

    $ uv run --group dev python /tmp/b370-r2/d1.py "$PWD" 3 100

    $ FAST=1 uv run --group dev python /tmp/b370-r2/d1.py "$PWD" 3 60

    $ uv run --group dev pytest -q -n 1 tests/test_machine.py -k "only_a_gate_admitted or with_the_turn_held_still or waiting_on_cores_keeps_the_turn or fixed_gate_never_starts_ahead or run_at_once or fixed_weight_still or falls_back_needs or k

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/370-gates-share-the-turn && git diff f870aba5c04c67647ad0cf20b2cabcbb4bc08c4a...HEAD -- plugins scripts
Exit: 0
Output:
    @@ -1892,15 +1901,19 @@ def slot_pick(kind: str, weight: int, left: set[int], slots: int, gate_jobs: int
     def take_plan(
         queue: list[dict], mine: str, free: set[int], slots: int, gate_jobs: int, strict: bool = False
     ) -> list[int] | None:
    -    """`factory.py`'s `take_plan()`: the slots ticket `mine` takes now, or None while it waits."""
    +    """`factory.py`'s `take_plan()`: the slots ticket `mine` takes now, or None while it waits;
    +    a fit gate ahead waiting for cores keeps a free turn from those behind it."""
         left = set(free)
         for ticket in queue:
    -        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs)
    +        turn = ticket.get("turn", True)
    +        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs, turn=turn)
             if ticket["token"] == mine:
                 return avail if len(avail) >= ticket["weight"] else None
             if strict and len(avail) < ticket["weight"]:
                 continue
             left -= set(avail)
    +        if ticket["kind"] == "gate" and not turn and ticket.get("cause") == "cpu":
    +            left -= set(slot_pick("gate", 1, left, slots, gate_jobs))
         return None

### Call 7

Command:
    grep -rnE "slot_pick\(|take_plan\(|_take_ticket\(|_note_ticket\(|gate_turns\(" scripts plugins/factory/scripts; grep -rnE "gates? (runs? )?at a time|gates at once|one gate at|holds (one of|a) .*turn|gate.s turn" README.md docs/REFERENCE.md plugins/factory/README.md plugins/factory/scripts scripts; ls /tmp/b370-r2; git log --oneline -6 f870aba5c04c67647ad0cf20b2cabcbb4bc08c4a
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5693:                        _note_ticket(where, token, cores=cores)
    docs/REFERENCE.md:321:weight still holds one of the first `gate_jobs` slots, its turn. With no history, no reading or a
    plugins/factory/scripts/factory.py:4889:    never takes a ticket out of the queue. `turn`, whether it needs a gate's turn (370 R1), is
    plugins/factory/scripts/factory.py:4962:    any, a gate's turn among them (`gate_turns()`). Pure; `factory_records.py` keeps a copy,
    plugins/factory/scripts/factory.py:4974:    slots that are no turn before another gate's turn; an accept the same order, with no turn of
    scripts/retro.py:3431:    """Whether a statement holds a `return`, `raise`, `break` or `continue`, nested definitions
    d1.py
    e2e.py
    tmp20b2zmwo
    tmp8_4kfpxm
    tmp8laxq0hi
    tmpgt2zs0nv
    tmpofndkfke
    tmpwaoqih23
    f870aba5 File 2026-12-14-21
    a2c0b9a4 File 2026-12-14-20
    1f01bc76 Retire 2026-12-10-7
    149c7b8d Close 368-undone-wrapped-lines
    78d04383 Read a wrapped `- UNDONE:` line's disposition, as a wrapped `- RECOVER:` is read
    735c44c0 Close 366-admit-by-measured-fit

### Call 8

Command:
    cat /tmp/b370-r2/e2e.py /tmp/b370-r2/d1.py
Exit: 0
Output:
                    f.write(json.dumps({"step": "gate", "level": level, "cores": cores, "at": "2026-12-14T00:00:00Z"}) + "\n")
        loadfile = d / "load"
        loadfile.write_text(str(load_value))
        print(f"--- {name}", flush=True)
        procs = []
        for change, level, hold, wait, delay in steps:
            time.sleep(delay)
            procs.append(subprocess.Popen([sys.executable, __file__, str(SRC), "child", str(root), change,
                                           level, str(hold), str(wait), str(loadfile)]))
        for p in procs:
            p.wait(timeout=200)

    if sys.argv[2:3] == ["child"]:
        child(*sys.argv[3:])
    else:
        n = int(sys.argv[2]); hold = float(sys.argv[3])
        behind = [(f"{3+i:03d}-fixed", "normal", 1, hold - 15, 1 if i == 0 else 0) for i in range(n)]
        scenario(f"fit gate runs {hold}s, fit landing gate waits for cores, {n} fixed gate(s) behind it",
                 [("001-run", "land", hold, 30, 0), ("002-land", "land", 1, hold - 8, 1)] + behind,
                 [("land", 1.0)], 9.5)

### Call 9

Command:
    mkdir -p /tmp/b370-land1 && cp /tmp/b370-r2/e2e.py /tmp/b370-r2/d1.py /tmp/b370-land1/ && ls /tmp/b370-land1
Exit: 0
Output:
    d1.py
    e2e.py

### Call 10

Command:
    uv run --group dev python /tmp/b370-land1/e2e.py "$PWD"
Exit: 0
Output:
    002-b: waiting for 7 gate slots (7 of 10 in use)
    002-b: place 1 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    001-a DONE t=442.8
    002-b STARTED t=442.9 waited=2.1 slots=[0, 1, 2, 3, 4, 5, 6] admitted=weight
    002-b DONE t=443.9
    --- a fit gate held, then a fixed gate takes the free turn
    001-fit STARTED t=444.0 waited=0.0 slots=[1, 2] admitted=fit
    002-fixed STARTED t=445.0 waited=0.0 slots=[0, 3, 4, 5, 6, 7, 8] admitted=weight
    002-fixed DONE t=446.1
    001-fit DONE t=447.0
    --- D1: fit gate runs, fit landing gate waits for cores, then a fixed gate arrives
    001-run STARTED t=447.2 waited=0.0 slots=[1, 2] admitted=fit
    002-land: waiting for cores (9.0 of 10 in use, this step needs 2.0)
    003-fixed: waiting for 7 gate slots (2 of 10 in use)
    003-fixed: place 2 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    001-run DONE t=453.2
    002-land STARTED t=453.3 waited=5.1 slots=[1, 2] admitted=fit
    003-fixed STARTED t=453.3 waited=3.6 slots=[0, 3, 4, 5, 6, 7, 8] admitted=weight
    003-fixed DONE t=454.3
    002-land DONE t=455.3

### Call 11

Command:
    uv run --group dev pytest -q -n 1 tests/test_machine.py -k "only_a_gate_admitted or with_the_turn_held_still or waiting_on_cores_keeps_the_turn or fixed_gate_never_starts_ahead or run_at_once or fixed_weight_still or falls_back_needs or keeps_its_turn or no_room_gives_up or show_as_fit"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ............                                                             [100%]
    12 passed in 29.15s

