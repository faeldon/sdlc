# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 66662418-e1b1-45ba-a4c1-5f07d53d361e
Task: review

### Call 1

Command:
    git log --oneline -8 && git status --short && ls .sdlc/work/366-admit-by-measured-fit .sdlc/work/366-admit-by-measured-fit/build .sdlc/work/366-admit-by-measured-fit/reviews/*; echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
    round-3.md
    round-3.restart.md

    .sdlc/work/366-admit-by-measured-fit/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    test.md
    ui.md
    ux.md

    .sdlc/work/366-admit-by-measured-fit/reviews/round-2:
    behaviour.md
    code.md
    docs.md
    test.md
    ui.md
    ux.md
    verified.md
    cpus=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/366-admit-by-measured-fit/.sdlc/work/366-admit-by-measured-fit && cat spec.md intent.md checks.md decisions.md
Exit: 0
Output:
    ## Requirements

    Nits taken in: none.

    What this design takes as given. I checked each point in the code on the base branch:

    - 360 has landed. `_use_end()` in `plugins/factory/scripts/factory.py` writes one row per held block to the change's `runs/machine-use.jsonl`. Each row has `step`, `kind`, `level`, `wall` and `cpu` (the children's CPU seconds from `getrusag
    - `machine_slots()` is the one place a factory step takes slots. It works in this order:
      1. Weight is `step_weight(kind, …)` less `held`.
      2. It takes a ticket.
      3. `take_plan()` decides the slots in `queue_order()`'s order.
      4. It reads memory through `_read_memory()` once its slots are free, or once it could take some.
      5. It takes a hold (`HOLD_NAME`) while it runs.

      `SDLC_CPUS` is `machine_share(weight, slots)`, set by each caller from the same weight.
    - `slot_range()` keeps agents to the top `slots - gate_weight + 1` slots, where `gate_weight` is the *fixed* gate weight. That guarantees a `check` run inside an agent's session always finds room.
    - `memory_pressure()` runs a subprocess only on macOS (`sysctl`). Linux reads files, and Windows uses `ctypes`.
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/366-admit-by-measured-fit/.sdlc/work/366-admit-by-measured-fit && cat build/round-3.gate.md build/round-3.md build/round-3.restart.md reviews/round-2/behaviour.md reviews/round-2/verified.md; cat build/round-3.files
Exit: 0
Output:
    **For the builder**
    - The proposed fix still lets every CPU wait end. The first CPU-waiting ticket has none ahead of it, so it starts once no hold is live.
    - It narrows the literal wording of R7 ("while no other live hold exists … starts whatever the reading says") for steps behind a CPU-waiting head. It does so to keep R9's queue order, which `machine_slots()`'s docstring already promises ("i
    - Update the "Alone in the pool it never waits on cores" sentence in that docstring to match.
    - `test_a_lone_step_never_waits_on_cpu` has no ticket ahead, so it should still hold.
    07dd51fbef94cb4900804c6b486b51235bc601819e46dd96f796707e21e56dd8  AGENTS.md
    0f832ae71232d36c53e3ed56ae382ae58688d2c84a02831401630de47358d6ef  docs/CONTRIBUTING.md
    4c76fb647fb961e277cb8b1a300e05ccd3b4d53bbfb7653ec443bc1cad5809a6  docs/REFERENCE.md
    3a05642628c41ae915f00d6c894d4ee2b941537270886c1e9f2f8c6e0fc39448  plugins/factory/README.md
    90c8c049c5f7a57d19635bde86d400f10771696eb4ec907eda05553eaa0f1da6  plugins/factory/scripts/factory.py
    3a9f9305303f7255341e06e015319fa1ad4dfa6370574f34e5f0fcae07a53939  pyproject.toml
    53b2ade8ac0ce7c3b8034bbc604ca7dd42ae848139a1639468fe0464451d2214  scripts/board.html
    012945372ef5c1752b958ca46084b21ef0664ccb2d2043f6466ebac4e1483958  scripts/factory_records.py
    9d5da93daaefc67a68ba4baaf81f106609f2df0253ad14136e9bf503a897788d  scripts/sdlc.py
    0c88cfb5afbb7d40bc40a8dcd04b7c4900797b9b51e0c0a41402e570e293d081  tests/conftest.py
    0fc611cc521771a8ffdaa8de897af10c0c40af0d1fcc1894dd43398b543aad10  tests/test_board.py
    beca8c8d3926cb13c3239e04928112aa4c10581f43d2069f8e9659c6796d84d1  tests/test_gate_queue.py
    31acecd8e79659a916f09351e6dd15ba6892e8f5d3bf689cebaf9f78feebdaca  tests/test_hand_gate.py
    b4d177ae101573d99bd2c0a8a28e76a5771686cc1fda2eff13bc3e0be848f09b  tests/test_machine.py
    72e3c4dbedfc368978214eb726f4f300594f077cd0cf09874bc4a57c559ab4ef  tests/test_modules.py

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/366-admit-by-measured-fit && grep -n "_cpu_busy\|_waiting_cores\|def machine_slots\|def take_plan\|CPU_POLL\|SLOT_WAIT =\|def measured_cores\|def step_weight" plugins/factory/scripts/factory.py; ls /tmp/b366r2.*
Exit: 0
Output:
    402:SLOT_WAIT = 2 * GATE_TIMEOUT
    1038:def step_weight(kind: str, slots: int, gate_jobs: int) -> int:
    4980:def take_plan(
    5509:def machine_slots(
    5542:    not stalled and the cores in use (`_cpu_busy()`, with those the steps ahead of it in line wait
    5543:    for on CPU, `_waiting_cores()`, so it never overtakes them) plus its own fit `usable_cores()`;
    5545:    reads again every `CPU_POLL`, on the same clock, past which it is a `SlotWaitExpired`. Alone in
    5654:                busy = _cpu_busy(where, reading, slots)
    5657:                owed = _waiting_cores(where, queue[:place])
    5684:                    time.sleep(CPU_POLL)
    5749:def _cpu_busy(where: Path, reading: dict, slots: int) -> float | None:
    5753:    step ahead in line waiting for cores (`_waiting_cores()`)."""
    5776:def _waiting_cores(where: Path, ahead: list[dict]) -> float:
    5862:def measured_cores(rows: list, step: str, level: str) -> float | None:
    5980:# cores don't fit reads again every `CPU_POLL` (R6). None wherever there is no reading, which
    5985:CPU_POLL = 5.0
    drive.py
    drive2.py
    repo.09xowero
    repo.wh82e4z0

### Call 5

Command:
    sed -n 5509,5800p plugins/factory/scripts/factory.py; cat /tmp/b366r2.SHWiwu/drive.py /tmp/b366r2.SHWiwu/drive2.py; git diff plugins/factory/README.md | head -80; grep -n "_behind_a_head\|def test_.*overtakes\|def test_a_step_never_counts\|def test_a_lone" tests/test_machine.py
Exit: 0
Output:
        in the queue (309) and until the machine reports no memory pressure, and yield the first slot
        held (`k`) and how many seconds the wait took (0.0 for none). `machine` is `_machine()`'s;
        the weight `step_weight(kind, ...)`, less `held`, what the step's caller already holds (an
        agent's, for a check inside its session, R7): a need of 0 takes nothing and doesn't wait.
        While it waits it keeps a ticket at `level` (`land` or `normal`), of its kind and need, with
        the dependents `gate_dependents()` counts once, and takes its slots only when `take_plan()`
        gives them; the ticket goes once it holds them, and on every other way out. Slots found free
        under pressure are let go at once and memory read again every `MEMORY_POLL` (237 R8, R10), by
        the head and by a step behind it alike (317): with none of its slots free, memory is not read.
        Each wait says so once, on stderr, and the place line again when the place or the level
        changes; the waits share one clock of at most `wait` seconds (`SLOT_WAIT` when not given; an
        agent's command waits `COMMAND_WAIT`, 363 R7): past it, `SlotWaitExpired`
        (`MemoryWaitExpired` when its slots were free but memory short) is raised as the block is
        entered, holding nothing. Outside a git repo there is no pool: `(None, 0.0)`, and the step
        runs unlimited, with no memory wait.

        What it publishes (359), none of which changes when the step starts: its ticket's `cause`
        each time the reason it waits changes (R2), each memory reading (R5), a hold for as long as
    ...
    </persisted-output>

### Call 6

Command:
    sed -n 5560,5800p plugins/factory/scripts/factory.py
Exit: 0
Output:
        for ticket in ahead:
            if ticket.get("cause") != "cpu":
                continue
            try:
                data = json.loads((where / TICKET_NAME.format(ticket["token"])).read_text("utf-8"))
            except (OSError, ValueError, UnicodeDecodeError):
                continue
            value = data.get("cores") if isinstance(data, dict) else None
            if isinstance(value, int | float) and not isinstance(value, bool) and 0 <= value < 1e9:
                total += value
        return total


    # The machine's share each step is given (237, 355 R11), by `child_env()`: `SDLC_CPUS`, the
    # usable cores times the step's weight over the pool (`machine_share()`), so the steps holding the
    # pool, each running one worker per core it is given, fill the machine once. A host's check may
    # read it (`pytest -n "${SDLC_CPUS:-auto}"`) or ignore it; an agent is asked to keep within it.
    # Set by the script over any value already in the environment. `sdlc.py`'s hand gate keeps
    # copies, pinned by `tests/test_hand_gate.py`.
    SDLC_CPUS = "SDLC_CPUS"

### Call 7

Command:
    cat /tmp/b366r2.SHWiwu/drive.py /tmp/b366r2.SHWiwu/drive2.py
Exit: 0
Output:
        print("  load", os.getloadavg(), "first hold", brief())
        b = start("002", HOLD="1", **extra)
        await_(lambda: len(holds()) > 1 or any(t.get("cause") == "cpu" for t in tickets()) or b.poll() is not None)
        print("  second: holds", brief(), "tickets", [{k: t.get(k) for k in ("change", "weight", "cause", "cores")} for t in tickets()])
        status(label)
        finish(b, "002"); finish(a, "001")


    history.write_text("".join(json.dumps({"step": "check", "level": "normal", "cores": 9.0}) + "\n" for _ in range(5)))
    print("load", os.getloadavg(), "cores", os.cpu_count())
    print("F. heavy history, two top-level checks")
    pair("F", "15")
    print("G. heavy history, two checks each inside an agent's session (SDLC_MACHINE_HELD=1)")
    history.write_text("".join(json.dumps({"step": "check", "level": "normal", "cores": 9.0}) + "\n" for _ in range(5)))
    pair("G", "15", SDLC_MACHINE_HELD="1")
    for n, name in (("001", "001-one"), ("002", "002-two")):
        for f in ("machine-use.jsonl", "machine-waits.jsonl"):
            p = trees[n] / ".sdlc/work" / name / "runs" / f
            if p.exists():
                print(name, f); print(p.read_text().strip())

### Call 8

Command:
    sed -n 4970,5040p plugins/factory/scripts/factory.py; grep -n -B3 -A40 "def _behind_a_head" tests/test_machine.py; grep -n "def test_.*overtakes\|def test_a_step_never_counts\|def test_a_lone" tests/test_machine.py
Exit: 0
Output:
    2788-    _readings(monkeypatch, 0.0)
    2789-    where = _common(root)
    2790-    holds = {"1-a": _held_by("001-a", 5.0)} if live else {}
    2791-    token, fd = factory._take_ticket(where, "002-behind", "normal", 0, "gate", 2)
    2792-    try:
    2793-        factory._note_ticket(where, token, cores=4.0)
    2794-        factory._note_cause(where, token, "cpu")
    2795-        with (
    2796-            _declared(root, holds),
    2797-            factory.machine_slots(root, machine, "008-x", "agent", "land") as (_, waited),
    2798-        ):
    2799-            assert waited == 0.0 and _mine(root, "008-x")["admitted"] == "fit"
    2800-    finally:
    2801-        factory._drop_ticket(where, token, fd)
    2802-
    2803-
    2500:def test_a_lone_step_never_waits_on_cpu(tmp_path, monkeypatch) -> None:
    2735:def test_a_later_step_never_overtakes_a_head_waiting_for_cores(tmp_path, monkeypatch) -> None:
    2750:def test_a_lone_step_never_overtakes_a_head_waiting_for_cores(tmp_path, monkeypatch) -> None:
    2780:def test_a_step_never_counts_the_cores_a_step_behind_it_waits_for(

### Call 9

Command:
    git diff -U1 plugins/factory/README.md AGENTS.md; sed -n 5536,5556p plugins/factory/scripts/factory.py; grep -n "measured fit" plugins/factory/scripts/factory.py
Exit: 0
Output:
        them, never above the fixed one, and once its slots are free it starts only while the CPU is
        not stalled and the cores in use (`_cpu_busy()`, with those the steps ahead of it in line wait
        for on CPU, `_waiting_cores()`, so it never overtakes them) plus its own fit `usable_cores()`;
        else it lets them go, says `cpu` and its cores on its ticket and `waiting for cores` once, and
        reads again every `CPU_POLL`, on the same clock, past which it is a `SlotWaitExpired`. Alone in
        the pool it never waits on cores (R7) but behind a step ahead of it in line waiting for them,
        which then has none ahead and starts, so every CPU wait ends; nor does a check inside an
        agent's session (`held`).
        With no measure or no reading as it enters it admits by the fixed weight exactly as before,
        and a reading that fails mid-wait falls back to it for good (R5, R8). Its hold and its use
        row say `admitted`; its share stays the fixed weight's (R10)."""
        where = _slot_dir(root)
        limit = SLOT_WAIT if wait is None else wait
        slots, jobs = machine["slots"], machine["gate_jobs"]
        weight = step_weight(kind, slots, jobs)
        need = max(0, weight - held)
    1043:    one. The fixed weight: a step admitted by measured fit takes `fit_weight()`, never more than
    5095:# How a hold was admitted (366 R12): by its measured fit, or by its fixed weight.
    5539:    Admitted by measured fit (366): as it enters, with `measured_cores()` of its step and level
    5831:# Admission by measured fit (366): what a step's `(step, level)` has used, from the history every

### Call 10

Command:
    S=$(mktemp -d /tmp/b366r3.XXXXXX); echo $S; cp /tmp/b366r2.SHWiwu/drive.py /tmp/b366r2.SHWiwu/drive2.py $S/
    python3 - "$S" <<'EOF'
    import sys
    from pathlib import Path
    s = Path(sys.argv[1])
    head = (s / "drive2.py").read_text().split("\nhistory.write_text(")[0]
    head = head.replace('("001", "001-one"), ("002", "002-two")):\n    wt', '("001", "001-one"), ("002", "002-two"), ("003", "003-three")):\n    wt', 1)
    head = head.replace("h = os.environ.get('HOLD')\\n", "h = os.environ.get('HOLD')\\nwith open(os.environ['ORDER'], 'a') as f:\\n    f.write('%s %.1f\\\\n' % (os.environ['WHO'], time.time()))\\n")
    body = '''
    order = Path(__file__).parent / "order.log"
    history.write_text("".join(json.dumps({"step": "check", "level": "normal", "cores": 9.0}) + "\\n" for _ in range(5)))
    print("H. 001 holds, 002 waits for cores, 003 arrives just after 001's hold ends")
    a = start("001", HOLD="12", ORDER=str(order), WHO="001")
    await_(holds)
    b = start("002", HOLD="4", ORDER=str(order), WHO="002")
    await_(lambda: any(t.get("cause") == "cpu" for t in tickets()))
    print("  002 ticket", [{k: t.get(k) for k in ("change", "cause", "cores")} for t in tickets()])
    await_(lambda: not holds())
    print("  holds now", holds())
    c = start("003", HOLD="1", ORDER=str(order), WHO="003")
    finish(a, "001"); finish(b, "002"); finish(c, "003")
    print("start order:"); print(order.read_text().strip())
    '''
    (s / "drive3.py").write_text(head + body)
    EOF
Exit: 0
Output:
    /tmp/b366r3.Trhhgc

### Call 11

Command:
    python3 /tmp/b366r3.Trhhgc/drive3.py "$PWD"
Exit: 0
Output:
    H. 001 holds, 002 waits for cores, 003 arrives just after 001's hold ends
      002 ticket [{'change': '002-two', 'cause': 'cpu', 'cores': 9.0}]
      holds now []
      check 001: exit 0 | SDLC_CPUS=3 |
      check 002: exit 0 | SDLC_CPUS=3 | 002-two: waiting for cores (9.0 of 10 in use, this step needs 9.0)
      check 003: exit 0 | SDLC_CPUS=3 | 003-three: waiting for cores (14.4 of 10 in use, this step needs 9.0)
    start order:
    001 1797210490.8
    002 1797210506.1
    003 1797210513.3

### Call 12

Command:
    python3 /tmp/b366r3.Trhhgc/drive.py "$PWD"
Exit: 0
Output:
      check 002: exit 0 | SDLC_CPUS=3 |
      check 001: exit 0 | SDLC_CPUS=3 |
    D. SDLC_NO_CPU_READING=1 with history
       [{'change': '001-one', 'weight': 3, 'admitted': 'weight', 'cores': 3}]
      status (no reading): exit 0
        ■ Machine: 3 of 10 slots in use (gate 3); by measured fit 0, by fixed weight 3
      check 001: exit 0 | SDLC_CPUS=3 |
    E. history deleted
       [{'change': '001-one', 'weight': 3, 'admitted': 'weight', 'cores': 3}]
      status (no history): exit 0
        ■ Machine: 3 of 10 slots in use (gate 3); by measured fit 0, by fixed weight 3
      check 001: exit 0 | SDLC_CPUS=3 |
    001-one machine-use.jsonl
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 1, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-14T01:08:48Z", "until": "2026-12-14T01:09:08Z", "wall": 20.094, "cpu": 0.028, "peak_kb": 9696}
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 0, "nested": 1, "pool": 10, "admitted": "fit", "since": "2026-12-14T01:09:08Z", "until": "2026-12-14T01:09:20Z", "wall": 12.08, "cpu": 0.022, "peak_kb": 9296}
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 3, "nested": 0, "pool": 10, "admitted": "weight", "since": "2026-12-14T01:10:12Z", "until": "2026-12-14T01:10:18Z", "wall": 6.051, "cpu": 0.032, "peak_kb": 9696}
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 3, "nested": 0, "pool": 10, "admitted": "weight", "since": "2026-12-14T01:10:19Z", "until": "2026-12-14T01:10:25Z", "wall": 6.043, "cpu": 0.024, "peak_kb": 9648}
    002-two machine-use.jsonl
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 1, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-14T01:08:48Z", "until": "2026-12-14T01:08:49Z", "wall": 1.077, "cpu": 0.022, "peak_kb": 9696}
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 0, "nested": 1, "pool": 10, "admitted": "fit", "since": "2026-12-14T01:10:11Z", "until": "2026-12-14T01:10:12Z", "wall": 1.062, "cpu": 0.025, "peak_kb": 9696}

### Call 13

Command:
    python3 /tmp/b366r3.Trhhgc/drive2.py "$PWD"
Exit: 0
Output:
        ■ Gate queue: 1
            1. 002-two  gate (3)  normal  0 open changes wait on it  waited 0s  cores busy
        ■ Machine: 3 of 10 slots in use (gate 3); by measured fit 3, by fixed weight 0
      check 002: exit 0 | SDLC_CPUS=3 | 002-two: waiting for cores (9.0 of 10 in use, this step needs 9.0)
      check 001: exit 0 | SDLC_CPUS=3 |
    G. heavy history, two checks each inside an agent's session (SDLC_MACHINE_HELD=1)
      load (4.13134765625, 8.34228515625, 10.52197265625) first hold [{'change': '001-one', 'weight': 2, 'admitted': 'fit', 'cores': 9.0}]
      second: holds [{'change': '001-one', 'weight': 2, 'admitted': 'fit', 'cores': 9.0}, {'change': '002-two', 'weight': 2, 'admitted': 'fit', 'cores': 9.0}] tickets []
      status (G): exit 0
        ■ Machine: 4 of 10 slots in use (gate 4); by measured fit 4, by fixed weight 0
      check 002: exit 0 | SDLC_CPUS=3 |
      check 001: exit 0 | SDLC_CPUS=3 |
    001-one machine-use.jsonl
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 3, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-14T01:10:25Z", "until": "2026-12-14T01:10:40Z", "wall": 15.09, "cpu": 0.025, "peak_kb": 9904}
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 2, "nested": 1, "pool": 10, "admitted": "fit", "since": "2026-12-14T01:10:42Z", "until": "2026-12-14T01:10:57Z", "wall": 15.068, "cpu": 0.026, "peak_kb": 9776}
    002-two machine-use.jsonl
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 3, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-14T01:10:40Z", "until": "2026-12-14T01:10:42Z", "wall": 1.074, "cpu": 0.024, "peak_kb": 9952}
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 2, "nested": 1, "pool": 10, "admitted": "fit", "since": "2026-12-14T01:10:42Z", "until": "2026-12-14T01:10:43Z", "wall": 1.052, "cpu": 0.025, "peak_kb": 9840}
    002-two machine-waits.jsonl
    {"step": "check", "kind": "gate", "since": "2026-12-14T01:10:25Z", "until": "2026-12-14T01:10:40Z", "pool": 15.0, "memory": 0.0, "took": true}

### Call 14

Command:
    SDLC_CPUS=1 uv run --group dev pytest -q tests/test_machine.py -k "linux_cpu or declared_cores or inside_an_agent_never or never_overtakes or never_counts or puts_them or lone_step or cpu_wait"
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed, 255 deselected in 28.03s

