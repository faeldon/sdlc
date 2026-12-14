# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0998b9a3-5799-408f-81e4-7c1bf8def394
Task: review

### Call 1

Command:
    ls .sdlc/work/370-gates-share-the-turn .sdlc/work/370-gates-share-the-turn/build .sdlc/work/370-gates-share-the-turn/reviews/* && git log --oneline | head -8 && echo $SDLC_CPUS
Exit: 0
Output:
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

    .sdlc/work/370-gates-share-the-turn/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    test.md
    verified.md
    149c7b8d Close 368-undone-wrapped-lines
    78d04383 Read a wrapped `- UNDONE:` line's disposition, as a wrapped `- RECOVER:` is read
    735c44c0 Close 366-admit-by-measured-fit
    3cdc5f90 Admit heavy factory steps by measured fit instead of fixed weights
    20633a1f Update 2026-12-11-14, 2026-12-11-15, 2026-12-11-16, 2026-12-12-2, 2026-12-12-3, 2026-12-12-5, 2026-12-12-13, 2026-12-12-14, 2026-12-12-15, 2026-12-12-16, 2026-12-13-11, 2026-12-13-13, 2026-12-13-15, 2026-12-13-16, 2026-12-13-17, 20
    5202a6f3 Close 367-base-from-main-checkout
    b1ae4f62 Read the base branch's name from the main checkout, never the change's
    c7387072 Close 363-agent-command-slots
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/370-gates-share-the-turn/.sdlc/work/370-gates-share-the-turn && cat intent.md spec.md checks.md decisions.md build/round-2.gate.md build/round-2.md reviews/round-1/behaviour.md
Exit: 0
Output:
    while the cores sit under their target. 366 left this as an undone note (its D2, decided "land as
    built and file the gate turn"), and its spec's Verification step 2, "Gates sometimes run two at
    once", can't hold until this lands.

    The turn was the fixed weights' guard against two gates overloading the machine. Under measured
    fit the CPU reading already guards that, so for a gate admitted by fit the turn is a second bound
    that only serialises.

    ## Outcome

    - A gate admitted by measured fit no longer waits for a gate turn: two gates whose measured cores
      fit together under the target run at once, with the default `gate_jobs = 1`.
    - A gate admitted by its fixed weight (no measured history, no CPU reading, or a reading that
      failed) still takes a turn exactly as today, so a machine with no reading behaves as it does now.
    - A check inside an agent's session still always finds room: `slot_range()`'s reserve for a
      nested check is kept.
    - Queue order holds: a gate admitted by fit never overtakes a step ahead of it in line.
    - The board's machine strip and `status` still say how each held slot was admitted.
    ...
    </persisted-output>

### Call 3

Command:
    git status --short | head; git log --oneline -1; git diff 149c7b8d --stat; git diff 149c7b8d -- plugins scripts tests README.md docs AGENTS.md
Exit: 0
Output:
     7 files changed, 377 insertions(+), 45 deletions(-)
    diff --git a/docs/REFERENCE.md b/docs/REFERENCE.md
    index 1af363f6..ef699c9d 100644
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    @@ -316,8 +316,10 @@ Those weights are a ceiling and a fallback. A step whose kind has history is adm
     `sdlc-factory-machine-history.jsonl` in the git common dir, and a step with 5 runs of its step and
     level there takes only the slots the 90th percentile of its last 20 needs (never more than its
     fixed weight), and starts once those cores fit under the usable cores beside the other live
    -steps, reading the load average (and on Linux CPU pressure) with no subprocess. With no history,
    -no reading or a reading that fails, it falls back to its fixed weight. `[machine] slots` stays
    +steps, reading the load average (and on Linux CPU pressure) with no subprocess. A gate admitted
    +by fit takes no turn, so two gates whose cores fit together run at once; a gate on its fixed
    +weight still holds one of the first `gate_jobs` slots, its turn. With no history, no reading or a
    +reading that fails, it falls back to its fixed weight. `[machine] slots` stays
     the bound, and no key is added. A step admitted by fit is still told its fixed weight's share in
     `SDLC_CPUS`, below: its share never shrinks with what it measured.

    ...
    </persisted-output>

### Call 4

Command:
    ls /tmp/b370.ROFBSl /tmp/sdlc-370 2>&1; cat /tmp/b370.ROFBSl/e2e.py; cd <path-to-clone>/.claude/worktrees/370-gates-share-the-turn && sed -n 5540,5760p plugins/factory/scripts/factory.py && grep -n "def _fit_pool" -A30 tests/test_machine.py && grep -n "def _seed\b\|def _seed(\|def _readings" -A20 tests/test_machine.py
Exit: 0
Output:
    2461-    """Stand `cpu_reading()` in with `values` in turn, the last kept; a load, None, an exception
    2462-    (raised) or a whole reading. What was read, one item a reading."""
    2463-    read: list = []
    2464-    queue = list(values)
    2465-
    2466-    def reading():
    2467-        value = queue.pop(0) if len(queue) > 1 else queue[0]
    2468-        read.append(value)
    2469-        if isinstance(value, Exception):
    2470-            raise value
    2471-        if isinstance(value, int | float):
    2472-            return {"load": float(value), "stalled": False}
    2473-        return value
    2474-
    2475-    monkeypatch.setattr(factory, "cpu_reading", reading)
    2476-    return read
    2477-
    2478-
    2479-def _fit_pool(tmp_path: Path, monkeypatch) -> tuple[Path, dict]:
    2480-    """A pool of 10 slots on 10 cores, its waits short, and nothing measured yet."""

### Call 5

Command:
    S=/tmp/b370-r2; mkdir -p $S && cd $S && /usr/bin/python3 -I - <<'EOF'
    t = open('/tmp/b370.ROFBSl/e2e.py').read()
    head, tail = t.split('if sys.argv[2:3] == ["child"]:')
    tail = '''if sys.argv[2:3] == ["child"]:
        child(*sys.argv[3:])
    else:
        scenario("two fit gates, both fit", [("001-a", "normal", 3, 30, 0), ("002-b", "normal", 3, 30, 1)],
                 [("normal", 2.0)], 0.0)
        scenario("two gates with no history (fixed weight)", [("001-a", "normal", 3, 30, 0), ("002-b", "normal", 1, 30, 1)],
                 [], 0.0)
        scenario("a fit gate held, then a fixed gate takes the free turn", [("001-fit", "land", 3, 30, 0), ("002-fixed", "normal", 1, 30, 1)],
                 [("land", 2.0)], 0.0)
        scenario("D1: fit gate runs, fit landing gate waits for cores, then a fixed gate arrives",
                 [("001-run", "land", 6, 30, 0), ("002-land", "land", 2, 30, 1), ("003-fixed", "normal", 1, 30, 1.5)],
                 [("land", 2.0)], 9.0)
    '''
    open('e2e.py','w').write(head + tail)
    EOF
    ls $S
Exit: 0
Output:
    e2e.py
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/370-gates-share-the-turn

### Call 6

Command:
    uv run --group dev python /tmp/b370-r2/e2e.py "$PWD"
Exit: 0
Output:
    001-a DONE t=864.8
    002-b STARTED t=864.8 waited=2.1 slots=[0, 1, 2, 3, 4, 5, 6] admitted=weight
    002-b DONE t=865.8
    --- a fit gate held, then a fixed gate takes the free turn
    001-fit STARTED t=866.0 waited=0.0 slots=[1, 2] admitted=fit
    002-fixed STARTED t=867.0 waited=0.0 slots=[0, 3, 4, 5, 6, 7, 8] admitted=weight
    002-fixed DONE t=868.0
    001-fit DONE t=869.0
    --- D1: fit gate runs, fit landing gate waits for cores, then a fixed gate arrives
    001-run STARTED t=869.1 waited=0.0 slots=[1, 2] admitted=fit
    002-land: waiting for cores (9.0 of 10 in use, this step needs 2.0)
    002-land: waiting for 2 gate slots (10 of 10 in use)
    002-land: place 1 in line for 2 gate slots (land; 0 open changes wait on it; waited 1s)
    003-fixed: waiting for 7 gate slots (2 of 10 in use)
    003-fixed: place 2 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    001-run DONE t=875.1
    002-land STARTED t=875.1 waited=5.1 slots=[1, 2] admitted=fit
    003-fixed STARTED t=875.2 waited=3.6 slots=[0, 3, 4, 5, 6, 7, 8] admitted=weight
    003-fixed DONE t=876.2
    002-land DONE t=877.2

### Call 7

Command:
    grep -n "def _take_place" -A40 plugins/factory/scripts/factory.py; grep -n "def _note_cause\|def _use_text\|def _free_slots\|SLOT_POLL =\|CPU_POLL =\|SLOT_GRACE =\|SLOT_GRACE_POLL =" -A14 plugins/factory/scripts/factory.py
Exit: 0
Output:
    5504-def _place_line(change: str, place: int, ticket: dict, waited: float, what: str) -> str:
    5505-    """What a waiting step says of its place in line (309 R13), counted from 1."""
    5506-    return (
    5507-        f"{change}: place {place + 1} in line for {what} ({ticket['effective']}; "
    --
    6007:CPU_POLL = 5.0
    6008-NO_CPU_READING = "SDLC_NO_CPU_READING"
    6009-
    6010-
    6011-def cpu_of(text: str) -> bool | None:
    6012-    """Whether `/proc/pressure/cpu`'s `text` says CPU is stalled: its `some avg10` of `CPU_PSI` or
    6013-    more. None for text that won't parse. Pure."""
    6014-    for line in text.splitlines():
    6015-        if line.startswith("some "):
    6016-            fields = dict(f.split("=", 1) for f in line.split()[1:] if "=" in f)
    6017-            try:
    6018-                return float(fields["avg10"]) >= CPU_PSI
    6019-            except (KeyError, ValueError):
    6020-                return None
    6021-    return None

### Call 8

Command:
    cd /tmp/b370-r2 && /usr/bin/python3 -I - <<'EOF'
    t = open('e2e.py').read()
    head = t.split('if sys.argv[2:3] == ["child"]:')[0]
    # poll interval from the environment; unset, the plugin's own constants stay as shipped
    head = head.replace('m.CPU_POLL = 0.1', 'import os\n    if os.environ.get("FAST"): m.CPU_POLL = 0.1')
    head = head.replace('p.wait(timeout=60)', 'p.wait(timeout=200)')
    tail = '''if sys.argv[2:3] == ["child"]:
        child(*sys.argv[3:])
    else:
        n = int(sys.argv[2]); hold = float(sys.argv[3])
        behind = [(f"{3+i:03d}-fixed", "normal", 1, hold - 15, 1 if i == 0 else 0) for i in range(n)]
        scenario(f"fit gate runs {hold}s, fit landing gate waits for cores, {n} fixed gate(s) behind it",
                 [("001-run", "land", hold, 30, 0), ("002-land", "land", 1, hold - 8, 1)] + behind,
                 [("land", 1.0)], 9.5)
    '''
    open('d1.py','w').write(head + tail)
    EOF
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/370-gates-share-the-turn

### Call 9

Command:
    uv run --group dev python /tmp/b370-r2/d1.py "$PWD" 3 100
Exit: 0
Output:
    --- fit gate runs 100.0s, fit landing gate waits for cores, 3 fixed gate(s) behind it
    001-run STARTED t=910.3 waited=0.0 slots=[1] admitted=fit
    002-land: waiting for cores (9.5 of 10 in use, this step needs 1.0)
    005-fixed: waiting for 7 gate slots (1 of 10 in use)
    003-fixed: waiting for 7 gate slots (10 of 10 in use)
    003-fixed: place 4 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    005-fixed: place 3 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    004-fixed: waiting for 7 gate slots (10 of 10 in use)
    004-fixed: place 2 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    004-fixed EXPIRED after 85.0
    003-fixed: place 3 in line for 7 gate slots (normal; 0 open changes wait on it; waited 85s)
    003-fixed EXPIRED after 85.2
    005-fixed: place 2 in line for 7 gate slots (normal; 0 open changes wait on it; waited 85s)
    005-fixed EXPIRED after 85.2
    002-land EXPIRED after 95.1
    001-run DONE t=10.4

### Call 10

Command:
    FAST=1 uv run --group dev python /tmp/b370-r2/d1.py "$PWD" 3 60
Exit: 0
Output:
    --- fit gate runs 60.0s, fit landing gate waits for cores, 3 fixed gate(s) behind it
    001-run STARTED t=13.0 waited=0.0 slots=[1] admitted=fit
    002-land: waiting for cores (9.5 of 10 in use, this step needs 1.0)
    004-fixed: waiting for 7 gate slots (1 of 10 in use)
    004-fixed: place 2 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    003-fixed: waiting for 7 gate slots (1 of 10 in use)
    003-fixed: place 3 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    005-fixed: waiting for 7 gate slots (1 of 10 in use)
    005-fixed: place 4 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    003-fixed EXPIRED after 45.1
    004-fixed EXPIRED after 45.1
    005-fixed: place 2 in line for 7 gate slots (normal; 0 open changes wait on it; waited 45s)
    005-fixed EXPIRED after 45.1
    002-land EXPIRED after 52.0
    001-run DONE t=73.0

### Call 11

Command:
    uv run --group dev pytest -q -n 1 tests/test_machine.py -k "only_a_gate_admitted or with_the_turn_held_still or waiting_on_cores_keeps_the_turn or fixed_gate_never_starts_ahead or run_at_once or fixed_weight_still or falls_back_needs or keeps_its_turn or no_room_gives_up or show_as_fit"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ............                                                             [100%]
    12 passed in 3.57s

