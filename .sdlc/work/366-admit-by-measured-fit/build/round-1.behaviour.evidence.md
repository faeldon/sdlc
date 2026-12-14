# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 82a2c936-0587-446d-8e88-6017b39d9c4e
Task: review

### Call 1

Command:
    ls .sdlc/work/366-admit-by-measured-fit .sdlc/work/366-admit-by-measured-fit/* && git log --oneline -8 && echo cpus=$SDLC_CPUS
Exit: 0
Output:
    costs.jsonl
    held.md
    machine-use.jsonl
    machine-waits.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    5202a6f3 Close 367-base-from-main-checkout
    b1ae4f62 Read the base branch's name from the main checkout, never the change's
    c7387072 Close 363-agent-command-slots
    38af0d95 Charge machine slots for an agent's commands, not its whole session
    f7e0d12c Close 365-land-probe
    9ccef93a Let a host check a change before the landing's gate
    dba60dc4 Close 364-ci-machine-free-tests
    ef6e1321 Make the two Linux-only test failures pass on any machine
    cpus=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/366-admit-by-measured-fit/.sdlc/work/366-admit-by-measured-fit && cat intent.md spec.md checks.md decisions.md
Exit: 0
Output:
    R16: the policy text the spec's *Contracts touched* changes; only a revert puts the old words back.

    ```sh
    tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'holds its measured fit weight, capped by its plugin-defined weight' && grep -qF 'sdlc-factory-machine-history.jsonl' AGENTS.md
    ```

    ## The weight's and the pool's docstrings name admission by measured fit

    R16: `step_weight()` and `machine_slots()` say how a step is admitted; only a revert drops it.

    ```sh
    tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'The fixed weight: a step admitted by measured fit takes `fit_weight()`' && tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'Admitted by measured fi
    ```
    # Decisions

    - [ ] D1 (builder round 1, default): A check run inside an agent's session (`held > 0`) leaves its own change's holds out of the cores check: out of "is any other hold live" and out of the declared-cores sum. Going ahead with this unless to
      - OPTION: leave own change's holds out — the nested check can't wait on CPU behind the session that is waiting on it; the load average still counts that session
      - OPTION: count every live hold, as R7 reads literally — a nested check can wait until `SLOT_WAIT` runs out behind its own parent session
      - WHY: R7 promises every CPU wait ends when the holds it waits behind end, and a nested check's parent hold can't end before the check does

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/366-admit-by-measured-fit/.sdlc/work/366-admit-by-measured-fit && cat build/round-1.gate.md build/round-1.md notes.md; cat build/round-1.files; git -C ../../.. status --short
Exit: 0
Output:
    0fc611cc521771a8ffdaa8de897af10c0c40af0d1fcc1894dd43398b543aad10  tests/test_board.py
    beca8c8d3926cb13c3239e04928112aa4c10581f43d2069f8e9659c6796d84d1  tests/test_gate_queue.py
    31acecd8e79659a916f09351e6dd15ba6892e8f5d3bf689cebaf9f78feebdaca  tests/test_hand_gate.py
    d10ed6f92db05a8c30643590e17c83a7143adc7534cba6998e39227879d4cb46  tests/test_machine.py
    72e3c4dbedfc368978214eb726f4f300594f077cd0cf09874bc4a57c559ab4ef  tests/test_modules.py
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M pyproject.toml
     M scripts/board.html
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/conftest.py
     M tests/test_board.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_machine.py
     M tests/test_modules.py
    ?? .sdlc/work/366-admit-by-measured-fit/

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/366-admit-by-measured-fit && git diff plugins/factory/scripts/factory.py scripts/
Exit: 0
Output:
     # What a ticket waits for: a UI reviewer's is an `agent` ticket, its weight 2.
     TICKET_KINDS = ("gate", "accept", "agent")
    -# Why a waiting step waits (359 R2): its slots not free, or free with the machine short of memory.
    -TICKET_CAUSES = ("slots", "memory")
    +# Why a waiting step waits (359 R2): its slots not free, or free with the machine short of memory,
    +# or, for a step admitted by fit, free with its cores not fitting (366 R6).
    +TICKET_CAUSES = ("slots", "memory", "cpu")


     def read_ticket(text: str) -> dict | None:
    @@ -5089,6 +5092,49 @@ HOLD_GLOB = "sdlc-factory-gate-hold-*.json"
     MACHINE_READING = "sdlc-factory-machine-reading.json"
     MACHINE_WAITS = Path("runs") / "machine-waits.jsonl"
     MACHINE_USE = Path("runs") / "machine-use.jsonl"
    +# How a hold was admitted (366 R12): by its measured fit, or by its fixed weight.
    +ADMISSIONS = ("fit", "weight")
    +
    +
    ...
    </persisted-output>

### Call 5

Command:
    grep -n -A14 "^def usable_cores\|^def machine_share\|^def _slot_dir\|^def cmd_check\|^def _run_check\|^def machine_of\|^def read_machine" plugins/factory/scripts/factory.py | head -150; grep -n '"check"' plugins/factory/scripts/factory.py; uptime; env | grep -i '^SDLC' 
Exit: 0
Output:
    6085-    `runs/`) and proves nothing to the script: the gate's record stays the one proof of a build.
    6086-    With the base branch's `[park] exit` set, the output is caught and printed once the command
    6087-    ends, so a busy answer's lines can be read: its code is returned unchanged, with one
    6088-    `busy:` line on stderr (222 R14). A wait for a slot past `SLOT_WAIT` exits 1 (R12)."""
    6089-    folder, refusal = find_change(root, ident)
    6090-    if refusal:
    6091-        return emit({"refusals": [refusal]}, 1)
    6092-    base = _base(root)
    6093-    if base is None:
    226:    "defuse", "snapshot", "gate", "check", "park", "shots", "write-spec", "stage", "hold",
    1415:    return _base_command(root, base, "check")
    1860:    row = {k: start.get(k) for k in RUN_KEYS} | {"check": check, "sensitive": list(sensitive)}
    6111:            step="check",
    6140:    "check",
    6159:    key = "build" if build else "check"
    6846:        "common": {"head": "rel root", "check": "script ident", "land-diff": "fork base",
    7754:    return prompt_part("common", "check", script=script, ident=folder.name.split("-", 1)[0])
     8:03  up 4 days,  2:01, 2 users, load averages: 14.47 15.69 16.46
    SDLC_CPUS=1
    SDLC_MACHINE_HELD=1

### Call 6

Command:
    sed -n 6079,6140p plugins/factory/scripts/factory.py; sed -n 5500,5530p plugins/factory/scripts/factory.py; grep -n -B3 -A25 "^def find_change" plugins/factory/scripts/factory.py | head -60; grep -n -A25 "^def machine_config\|^def _machine(" plugins/factory/scripts/factory.py | head -50
Exit: 0
Output:
    968-    table, warnings = base.get("machine", {}), []
    969-    slots = None
    970-    if not isinstance(table, dict):
    971-        warnings.append("machine must be a table holding slots, a whole number of 1 or more")
    972-        table = {}
    973-    warnings += [f"unknown key machine.{key}" for key in table if key not in DEFAULTS["machine"]]
    974-    if "slots" in table:
    975-        value = table["slots"]
    976-        if isinstance(value, int) and not isinstance(value, bool) and value >= 1:
    977-            slots = value
    978-        else:
    979-            warnings.append(
    980-                "machine.slots must be a whole number of 1 or more, so the usable cores run"
    981-            )
    982-    if "gate_jobs" in base:
    983-        warnings.append(_gate_jobs_warning(root, base["gate_jobs"]))
    984-    return machine_of(slots or usable_cores(), gate_jobs), warnings
    985-
    986-
    987-def key_line(text: str, key: str) -> int | None:

### Call 7

Command:
    git diff plugins/factory/README.md docs/REFERENCE.md AGENTS.md; git diff plugins/factory/scripts/factory.py | grep -n 'Admitted by measured\|The fixed weight'; S=$(mktemp -d /tmp/b366.XXXXXX); echo $S
Exit: 0
Output:
    -  while the slots it needs aren't free, `memory` while they are but the machine reports pressure.
    +  while the slots it needs aren't free, `memory` while they are but the machine reports pressure,
    +  `cpu` while they are but, admitted by measured fit, its cores don't fit (`cores busy`). A step
    +  admitted by fit waits in line at its fit weight; a reading that fails rewrites its ticket to its
    +  fixed weight. The order is never changed: a step reads the cores where it reads memory.
       `sdlc.py status` lists the line under `Gate queue`, each step's kind, weight and cause with it,
       and the board shows it as a strip, and on each waiting change's card.
       Once a step holds its slots it keeps a hold beside them (`sdlc-factory-gate-hold-<token>.json`
       and its lock, held as a ticket's is) until it ends, and each memory reading is kept in
       `sdlc-factory-machine-reading.json`, both in the git common dir: the board's strip shows from
    -  them how many of the pool's slots are in use, by kind of step, and the last reading. Only the
    +  them how many of the pool's slots are in use, by kind of step and by measured fit or fixed
    +  weight (each hold says how it was admitted, and the cores it declares; `sdlc.py status` prints
    +  the same as its `Machine` line while any step holds slots), and the last reading. Only the
       factory removes a dead hold. A step with a change folder that waited (a gate, a `check`, a
       `precheck`, an `accept`, an agent session or, per command, an agent's command, a UI review's
       screenshots) adds a row to the change's
    10:+    one. The fixed weight: a step admitted by measured fit takes `fit_weight()`, never more than
    195:+    Admitted by measured fit (366): as it enters, with `measured_cores()` of its step and level
    /tmp/b366.TKYwzY

### Call 8

Command:
    cat > /tmp/b366.TKYwzY/drive.py <<'EOF'
    import glob, json, os, subprocess, sys, tempfile, time
    from pathlib import Path

    clone = Path(sys.argv[1])
    factory = str(clone / "plugins/factory/scripts/factory.py")
    sdlc = str(clone / "scripts/sdlc.py")
    repo = Path(tempfile.mkdtemp(prefix="b366repo."))
    env = {k: v for k, v in os.environ.items() if k not in ("SDLC_MACHINE_HELD", "SDLC_CPUS", "CLAUDE_CODE_SHELL_PREFIX", "SDLC_NO_CPU_READING", "VIRTUAL_ENV", "HOLD")}

    def git(*a, cwd=repo):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *a], cwd=cwd, check=True, capture_output=True)

    git("init", "-b", "main")
    (repo / ".sdlc").mkdir()
    (repo / ".sdlc/config.toml").write_text('[git]\nbase = "main"\n[commands]\ncheck = "python3 check.py"\n[machine]\nslots = 10\n')
    (repo / ".gitignore").write_text(".claude/\n")
    (repo / "check.py").write_text("import os, time\nh = os.environ.get('HOLD')\nif h:\n    time.sleep(float(h))\nelse:\n    end = time.process_time() + 1.5\n    while time.process_time() < end:\n        pass\nprint('check ran, SDLC_CPUS=' + os.environ.get('SDLC_CPUS', '?'))\n")
    git("add", "-A"); git("commit", "-m", "init")
    trees = {}
    for n, name in (("001", "001-one"), ("002", "002-two")):
        wt = repo / ".claude/worktrees" / name
        git("worktree", "add", "-b", name, str(wt))
        folder = wt / ".sdlc/work" / name
        (folder / "runs").mkdir(parents=True)
        (folder / "intent.md").write_text(f"---\nid: {n}\nslug: {name[4:]}\ntier: 1\nstage: build\n---\n# {n}\n")
        git("add", "-A", cwd=wt); git("commit", "-m", name, cwd=wt)
        trees[n] = wt

    common = repo / ".git"
    history = common / "sdlc-factory-machine-history.jsonl"
    def cmd(n):
        return ["uv", "run", "--quiet", "--script", factory, "check", n]
    def check(n, **extra):
        r = subprocess.run(cmd(n), cwd=trees[n], env={**env, **extra}, capture_output=True, text=True, timeout=200)
        print(f"  check {n}: exit {r.returncode} | {r.stdout.strip()} | {r.stderr.strip()}")
    def start(n, **extra):
        return subprocess.Popen(cmd(n), cwd=trees[n], env={**env, **extra}, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    def finish(p, n):
        out, err = p.communicate(timeout=300)
        print(f"  check {n}: exit {p.returncode} | {out.strip()} | {err.strip()}")
    def holds():
        out = []
        for f in glob.glob(str(common / "sdlc-factory-gate-hold-*.json")):
            try:
                out.append(json.loads(Path(f).read_text()))
            except OSError:
                pass
        return out
    def await_(what):
        for _ in range(300):
            if what():
                return True
            time.sleep(0.2)
        print("  (timed out waiting)")
        return False
    def status(label):
        r = subprocess.run(["uv", "run", "--quiet", "--script", sdlc, "status"], cwd=repo, env=env, capture_output=True, text=True, timeout=100)
        lines = r.stdout.splitlines()
        keep, on = [], False
        for line in lines:
            if line.startswith("■"):
                on = "Machine" in line or "Gate queue" in line
            if on and line.strip():
                keep.append(line)
        print(f"  status ({label}): exit {r.returncode} {r.stderr.strip()[-600:]}")
        for line in keep:
            print("    " + line)
        if not keep:
            print("    (no Machine or Gate queue lines)")

    print("repo", repo, "load", os.getloadavg(), "cores", os.cpu_count())
    status("nothing held")
    print("A. five runs with no history")
    for i in range(5):
        check("001")
    print("history:"); print(history.read_text())
    print("B. sixth run, held open, with history")
    a = start("001", HOLD="25")
    await_(holds)
    print("  holds:", holds())
    status("one held")
    print("C. second change while the first holds, load", os.getloadavg())
    b = start("002", HOLD="1")
    await_(lambda: len(holds()) > 1 or any(json.loads(Path(f).read_text()).get("cause") == "cpu" for f in glob.glob(str(common / "sdlc-factory-gate-ticket-*.json"))))
    status("second arrived")
    print("  holds:", holds())
    finish(a, "001"); finish(b, "002")
    print("D. SDLC_NO_CPU_READING=1 with history")
    a = start("001", HOLD="6", SDLC_NO_CPU_READING="1")
    await_(holds); status("no reading"); finish(a, "001")
    print("E. history deleted")
    history.unlink()
    a = start("001", HOLD="6")
    await_(holds); status("no history"); finish(a, "001")
    for n, name in (("001", "001-one"), ("002", "002-two")):
        for f in ("machine-use.jsonl", "machine-waits.jsonl"):
            p = trees[n] / ".sdlc/work" / name / "runs" / f
            if p.exists():
                print(name, f); print("\n".join(p.read_text().splitlines()[-4:]))
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 9

Command:
    python3 /tmp/b366.TKYwzY/drive.py "$PWD"
Exit: 0
Output:
      check 001: exit 0 | check ran, SDLC_CPUS=7 |
      check 002: exit 0 | check ran, SDLC_CPUS=7 | 002-two: waiting for a gate slot (1 of 10 in use)
    002-two: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    D. SDLC_NO_CPU_READING=1 with history
      status (no reading): exit 0
        ■ Machine: 7 of 10 slots in use (gate 7); by measured fit 0, by fixed weight 7
      check 001: exit 0 | check ran, SDLC_CPUS=7 |
    E. history deleted
      status (no history): exit 0
        ■ Machine: 7 of 10 slots in use (gate 7); by measured fit 0, by fixed weight 7
      check 001: exit 0 | check ran, SDLC_CPUS=7 |
    001-one machine-use.jsonl
    {"step": "check", "kind": "gate", "level": "normal", "share": 7, "weight": 7, "nested": 0, "pool": 10, "admitted": "weight", "since": "2026-12-14T00:03:57Z", "until": "2026-12-14T00:04:00Z", "wall": 2.086, "cpu": 1.537, "peak_kb": 10016}
    {"step": "check", "kind": "gate", "level": "normal", "share": 7, "weight": 1, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-14T00:04:00Z", "until": "2026-12-14T00:04:25Z", "wall": 25.06, "cpu": 0.038, "peak_kb": 10608}
    {"step": "check", "kind": "gate", "level": "normal", "share": 7, "weight": 7, "nested": 0, "pool": 10, "admitted": "weight", "since": "2026-12-14T00:05:03Z", "until": "2026-12-14T00:05:09Z", "wall": 6.065, "cpu": 0.03, "peak_kb": 9504}
    {"step": "check", "kind": "gate", "level": "normal", "share": 7, "weight": 7, "nested": 0, "pool": 10, "admitted": "weight", "since": "2026-12-14T00:05:09Z", "until": "2026-12-14T00:05:15Z", "wall": 6.095, "cpu": 0.031, "peak_kb": 10000}
    002-two machine-use.jsonl
    {"step": "check", "kind": "gate", "level": "normal", "share": 7, "weight": 1, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-14T00:04:25Z", "until": "2026-12-14T00:04:26Z", "wall": 1.05, "cpu": 0.03, "peak_kb": 10304}
    002-two machine-waits.jsonl
    {"step": "check", "kind": "gate", "since": "2026-12-14T00:04:01Z", "until": "2026-12-14T00:04:25Z", "pool": 24.0, "memory": 0.0, "took": true}

### Call 10

Command:
    grep -n -A28 "^def slot_range\|^def slot_pick\|^def take_plan" plugins/factory/scripts/factory.py; sed -n 5604,5700p plugins/factory/scripts/factory.py
Exit: 0
Output:
                    time.sleep(SLOT_POLL)
            _drop_ticket(where, token, ticket_fd)
            token = <redacted>
            charge(None)
            waited = round(time.monotonic() - start, 1) if said or short_said or cpu_said else 0.0
            if waited:
                row(True)
            _clear_dead_holds(where)
            hold_token, hold_fd = _take_hold(where, {
                "change": change, "kind": kind, "step": step or kind, "weight": need,
                "slots": taken, "since": time.time(), "admitted": used["admitted"],
                "cores": cores if cores is not None else used["share"],
            })  # fmt: skip
            measured = _use_start()
            try:
                yield taken[0], waited
            finally:
                _use_end(record, measured, used, where)
                if hold_token is not None:
                    _drop_pair(where / HOLD_NAME.format(hold_token),

### Call 11

Command:
    grep -n -B2 -A14 "^def gate_turns" plugins/factory/scripts/factory.py; grep -n -A14 "^def _gate_jobs\b\|^def _gate_jobs(" plugins/factory/scripts/factory.py; grep -n 'gate_jobs\|turn' plugins/factory/README.md | head -20
Exit: 0
Output:
    963-    """The machine's budget as the base branch holds it (355 R1, R2): `machine_of()` its
    964-    `[machine] slots`, else the usable cores, with `gate_jobs`, read by `_gate_jobs()`. A change
    965-    can't give its own steps more of the machine. A bad value or key is a warning that leaves the
    966-    default; a `gate_jobs` the base branch sets is warned of as deprecated."""
    61:which writes nothing and returns once none of those changes is open. `start` then gives
    177:  starts `factory.py train --run` in the background and ends its turn: the loop takes every
    306:  three quarters of the pool, divided by `gate_jobs` when the base branch still sets it (one gate at
    308:  whole session (a UI reviewer two, its screenshots included). As a trial, which the person turns
    312:  first `gate_jobs` slots, its turn, and takes the rest of its weight from any slot, so one gate
    313:  more than `gate_jobs` waits, and an agent left anywhere in the pool never holds a gate back from
    316:  it) holds, always finds room. A full pool never fails a step: it waits its turn, printing
    481:  returns, its `why` in `verdicts`' `answered`, whenever the record is missing, unvouched or no
    568:  keeps a change. A docs round that strays past the docs turns the run full, and the full depth
    674:return text, and the skill writes it to the change's folder.
    829:`CHANGES` verdicts, the changes the arbiter dropped, an `ESCALATE`, a default you overturned at
    848:# gate_jobs = 1                            # deprecated: the most gates at once inside the pool,
    927:`mode`, `gate_jobs`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[land]`, `[autopilot]` and
    930:longer deadline, turn its own records' redaction
    957:it, whatever depth the diff turns out to need.
    1005:the code it points at, and returns groups, each a `## <the risk it lowers for the goal>` heading

### Call 12

Command:
    grep -n -A16 "^def _base_factory" plugins/factory/scripts/factory.py
    python3 - <<'EOF'
    s = open('/tmp/b366.TKYwzY/drive.py').read()
    head = s[:s.index('print("repo"')]
    head = head.replace("git(\"add\", \"-A\"); git(\"commit\", \"-m\", \"init\")", "(repo / \".sdlc/factory.toml\").write_text('gate_jobs = 2\\n')\ngit(\"add\", \"-A\"); git(\"commit\", \"-m\", \"init\")")
    body = '''
    print("load", os.getloadavg(), "cores", os.cpu_count())
    for i in range(5):
        check("001")
    print("second gate turn: hold 001 for 25s, then start 002")
    a = start("001", HOLD="25")
    await_(holds)
    b = start("002", HOLD="1")
    tickets = lambda: [json.loads(Path(f).read_text()) for f in glob.glob(str(common / "sdlc-factory-gate-ticket-*.json"))]
    def cpu_ticket():
        try:
            return any(t.get("cause") == "cpu" for t in tickets())
        except (OSError, ValueError):
            return False
    await_(cpu_ticket)
    status("002 waiting")
    finish(a, "001"); finish(b, "002")
    print("\\n".join((trees["002"] / ".sdlc/work/002-two/runs/machine-waits.jsonl").read_text().splitlines()))
    '''
    open('/tmp/b366.TKYwzY/drive2.py','w').write(head + body)
    EOF
Exit: 0
Output:
    881:def _base_factory(root: Path) -> dict:
    882-    """The base branch's `factory.toml`, never this checkout's: what a change may do unasked is
    883-    set where the change can't edit it. Empty when there is none, or it won't parse."""
    884-    base = _base(root)
    885-    if not base:
    886-        return {}
    887-    try:
    888-        return tomllib.loads(_git(root, "show", f"{base}:{CONFIG_FILE.as_posix()}") or "")
    889-    except tomllib.TOMLDecodeError:
    890-        return {}
    891-
    892-
    893-def _models(table: object) -> tuple[dict, list[str]]:
    894-    """`[models]`, the base branch's (`load_config()`): a change can't pick its own agents'
    895-    models, and a setting committed on the base branch reaches a change whose worktree predates
    896-    it. Each bad entry is a warning that leaves the role's rule (`model_for()`)."""
    897-    if not isinstance(table, dict):

### Call 13

Command:
    grep -n '^CONFIG_FILE' plugins/factory/scripts/factory.py
Exit: 0
Output:
    529:CONFIG_FILE = Path(".sdlc") / "factory.toml"

### Call 14

Command:
    python3 /tmp/b366.TKYwzY/drive2.py "$PWD"
Exit: 0
Output:
    load (15.8564453125, 16.802734375, 16.8525390625) cores 10
      check 001: exit 0 | check ran, SDLC_CPUS=3 |
      check 001: exit 0 | check ran, SDLC_CPUS=3 |
      check 001: exit 0 | check ran, SDLC_CPUS=3 |
      check 001: exit 0 | check ran, SDLC_CPUS=3 |
      check 001: exit 0 | check ran, SDLC_CPUS=3 |
    second gate turn: hold 001 for 25s, then start 002
      status (002 waiting): exit 0
        ■ Gate queue: 1
            1. 002-two  gate (1)  normal  0 open changes wait on it  waited 0s  cores busy
        ■ Machine: 1 of 10 slots in use (gate 1); by measured fit 1, by fixed weight 0
      check 001: exit 0 | check ran, SDLC_CPUS=3 |
      check 002: exit 0 | check ran, SDLC_CPUS=3 | 002-two: waiting for cores (16.0 of 10 in use, this step needs 1.0)
    {"step": "check", "kind": "gate", "since": "2026-12-14T00:05:58Z", "until": "2026-12-14T00:06:23Z", "pool": 25.1, "memory": 0.0, "took": true}

