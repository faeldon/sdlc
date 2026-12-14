# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1e1fbfa1-b093-4dd2-8fb1-a9d0241f7b37
Task: review

### Call 1

Command:
    ls -R .sdlc/work/366-admit-by-measured-fit && git log --oneline -8 && git status --short && echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
    9ccef93a Let a host check a change before the landing's gate
    dba60dc4 Close 364-ci-machine-free-tests
    ef6e1321 Make the two Linux-only test failures pass on any machine
     M AGENTS.md
     M docs/CONTRIBUTING.md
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
    cpus=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/366-admit-by-measured-fit/.sdlc/work/366-admit-by-measured-fit && cat intent.md spec.md checks.md decisions.md
Exit: 0
Output:
    reads no CPU at all: the only live reading is memory pressure (`memory_pressure()`: macOS's
    level, Linux's PSI or meminfo). So a machine can be far past its cores while the pool says there
    is room (load reached 82 on 10 cores with nothing queued), and far under them while a gate waits
    for slots that steps doing nothing hold.

    360 now measures what each step actually uses: each heavy step writes a row of the cores and
    memory it used to `runs/machine-use.jsonl`, by kind, and the `Close` commit carries the totals.
    Admission doesn't read any of it yet.

    ## Outcome

    - A heavy step starts when the cores in use now plus what its kind has measured fit under a
      target near the machine's core count, with no memory pressure, and waits otherwise, in the gate
      queue's order as today.
    - CPU is read live: Linux's `/proc/pressure/cpu` where it exists, else the load average, beside
      the memory reading `machine_slots()` already makes.
    - `[machine] slots` stays an upper bound, and fixed weights stay the fallback for a kind with no
      measured history, a platform with no reading, or a reading that fails, so nothing waits
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/366-admit-by-measured-fit/.sdlc/work/366-admit-by-measured-fit && cat reviews/round-1/behaviour.md build/round-2.gate.md build/round-2.answered.md build/round-2.md notes.md; cat build/round-2.files
Exit: 0
Output:
      Consider skipping rows under a minimum wall time (code review's nit).
    - [ ] A reading that fails mid-wait switches to the fixed weight without announcing the new slot
      count (UX review's nit 2).
    - [ ] `by measured fit 1, by fixed weight 7` counts slots and could be read as counts of steps.
      `slots by measured fit …` would be clearer, but R13 fixes the words (UX review's nit 3).
    07dd51fbef94cb4900804c6b486b51235bc601819e46dd96f796707e21e56dd8  AGENTS.md
    0f832ae71232d36c53e3ed56ae382ae58688d2c84a02831401630de47358d6ef  docs/CONTRIBUTING.md
    4c76fb647fb961e277cb8b1a300e05ccd3b4d53bbfb7653ec443bc1cad5809a6  docs/REFERENCE.md
    4a04ea52507a445abed105ce26cb36f6e861e7e7e9211bf05106af72e43a84bf  plugins/factory/README.md
    e5581542f83957c9e0442292996ba478f94510da32cfd87f65945f01cdfec068  plugins/factory/scripts/factory.py
    3a9f9305303f7255341e06e015319fa1ad4dfa6370574f34e5f0fcae07a53939  pyproject.toml
    53b2ade8ac0ce7c3b8034bbc604ca7dd42ae848139a1639468fe0464451d2214  scripts/board.html
    012945372ef5c1752b958ca46084b21ef0664ccb2d2043f6466ebac4e1483958  scripts/factory_records.py
    9d5da93daaefc67a68ba4baaf81f106609f2df0253ad14136e9bf503a897788d  scripts/sdlc.py
    0c88cfb5afbb7d40bc40a8dcd04b7c4900797b9b51e0c0a41402e570e293d081  tests/conftest.py
    0fc611cc521771a8ffdaa8de897af10c0c40af0d1fcc1894dd43398b543aad10  tests/test_board.py
    beca8c8d3926cb13c3239e04928112aa4c10581f43d2069f8e9659c6796d84d1  tests/test_gate_queue.py
    31acecd8e79659a916f09351e6dd15ba6892e8f5d3bf689cebaf9f78feebdaca  tests/test_hand_gate.py
    f1fe7d661295f68f544c51f656da77f726964397bf576567405a4d63310bd141  tests/test_machine.py
    72e3c4dbedfc368978214eb726f4f300594f077cd0cf09874bc4a57c559ab4ef  tests/test_modules.py

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/366-admit-by-measured-fit && ls /tmp/b366.TKYwzY/ 2>/dev/null; git diff plugins/factory/scripts/factory.py
Exit: 0
Output:
    +        if loadavg is None:
    +            return None
    +        load = float(loadavg()[0])
    +        if load != load or load in (float("inf"), float("-inf")):
    +            return None
    +        stalled = False
    +        if sys.platform.startswith("linux"):
    +            try:
    +                text = CPU_PSI_FILE.read_text(encoding="utf-8")
    +            except OSError:
    +                text = ""
    +            stalled = cpu_of(text) is True
    +        return {"load": load, "stalled": stalled}
    +    except Exception:  # any failure to read is no reading, never a failed step
    +        return None
    +
    +
     def child_env(cpus: int | None = None) -> dict[str, str]:
         """The environment for every host command and agent session the factory starts (293): the
         check and the build, the worktree setup, the UI server, the screenshot command and `claude`.

### Call 5

Command:
    cat /tmp/b366.TKYwzY/drive.py /tmp/b366.TKYwzY/drive2.py; sysctl -n hw.ncpu; uptime
Exit: 0
Output:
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
    print("\n".join((trees["002"] / ".sdlc/work/002-two/runs/machine-waits.jsonl").read_text().splitlines()))
    10
     8:42  up 4 days,  2:41, 2 users, load averages: 7.74 13.85 14.18

### Call 6

Command:
    grep -n "MACHINE_HELD\|^def held_weight" -A3 plugins/factory/scripts/factory.py | head -40; grep -n "^def test_\(on_linux\|declared_cores\|a_check_inside\|a_later_step\|a_step_waiting_for\|the_docs_name\)" tests/test_machine.py
Exit: 0
Output:
    7253-    Once it ends, its stream is audited (`command_audit()`, R11), the note left in
    7254-    `AGENT_HOLD["note"]`, and its wrapper and log are removed. Under the fallback, its
    7255-    environment is `child_env()` with the share of the weight `agent_hold()` holds for it for
    --
    7257:    that weight in `MACHINE_HELD` (R7), so a `check` it runs counts it. Either way `--by
    7258-    autopilot` and a train's in-loop steps stay the loops' alone, whatever a session runs with
    7259-    its `Bash`."""
    7260-    slots = load_config(cwd)[0]["machine"]["slots"]
    --
    7277:        told = {MACHINE_HELD: str(weight)}
    7278-    done = None
    705:def test_a_check_inside_an_agent_counts_the_agents_hold(tmp_path, capfd, monkeypatch) -> None:
    724:def test_a_check_inside_an_agent_starts_past_a_gate_that_cannot(tmp_path, capfd, monkeypatch):
    1276:def test_a_check_inside_an_agent_names_what_its_caller_held(tmp_path, monkeypatch) -> None:
    1684:def test_a_check_inside_a_held_command_counts_its_hold(tmp_path, capfd, monkeypatch) -> None:
    2656:def test_on_linux_cpu_pressure_says_stalled(tmp_path, monkeypatch, avg10, stalled) -> None:
    2688:def test_declared_cores_count_above_the_load(tmp_path, monkeypatch, capsys, second, waits):
    2713:def test_a_check_inside_an_agent_never_waits_on_cpu(tmp_path, monkeypatch, capsys, others):
    2735:def test_a_later_step_never_overtakes_a_head_waiting_for_cores(tmp_path, monkeypatch) -> None:
    2760:def test_a_step_waiting_for_cores_puts_them_in_its_ticket(tmp_path, monkeypatch) -> None:

### Call 7

Command:
    S=$(mktemp -d /tmp/b366r2.XXXXXX) && echo "$S" && cat > "$S/drive.py" <<'EOF'
    import glob, json, os, subprocess, sys, tempfile, time
    from pathlib import Path

    clone = Path(sys.argv[1])
    factory = str(clone / "plugins/factory/scripts/factory.py")
    sdlc = str(clone / "scripts/sdlc.py")
    repo = Path(tempfile.mkdtemp(prefix="repo.", dir=Path(__file__).parent))
    drop = ("SDLC_MACHINE_HELD", "SDLC_CPUS", "CLAUDE_CODE_SHELL_PREFIX", "SDLC_NO_CPU_READING", "VIRTUAL_ENV", "HOLD")
    env = {k: v for k, v in os.environ.items() if k not in drop}

    def git(*a, cwd=repo):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *a], cwd=cwd, check=True, capture_output=True)

    git("init", "-b", "main")
    (repo / ".sdlc").mkdir()
    (repo / ".sdlc/config.toml").write_text('[git]\nbase = "main"\n[commands]\ncheck = "python3 check.py"\n')
    (repo / ".sdlc/factory.toml").write_text("gate_jobs = 2\n")
    (repo / ".gitignore").write_text(".claude/\n")
    (repo / "check.py").write_text("import os, time\nh = os.environ.get('HOLD')\nif h:\n    time.sleep(float(h))\nelse:\n    end = time.process_time() + 1.5\n    while time.process_time() < end:\n        pass\nprint('SDLC_CPUS=' + os.environ.get('SDLC_CPUS', '?'))\n")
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
    def start(n, **extra):
        return subprocess.Popen(cmd(n), cwd=trees[n], env={**env, **extra}, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    def finish(p, n):
        out, err = p.communicate(timeout=300)
        print(f"  check {n}: exit {p.returncode} | {out.strip()} | {err.strip()}", flush=True)
    def load_json(pattern):
        out = []
        for f in glob.glob(str(common / pattern)):
            try:
                out.append(json.loads(Path(f).read_text()))
            except (OSError, ValueError):
                pass
        return out
    holds = lambda: load_json("sdlc-factory-gate-hold-*.json")
    tickets = lambda: load_json("sdlc-factory-gate-ticket-*.json")
    def await_(what):
        for _ in range(300):
            if what():
                return True
            time.sleep(0.2)
        print("  (timed out waiting)")
        return False
    def status(label):
        r = subprocess.run(["uv", "run", "--quiet", "--script", sdlc, "status"], cwd=repo, env=env, capture_output=True, text=True, timeout=100)
        keep, on = [], False
        for line in r.stdout.splitlines():
            if line.startswith("■"):
                on = "Machine" in line or "Gate queue" in line
            if on and line.strip():
                keep.append(line)
        print(f"  status ({label}): exit {r.returncode} {r.stderr.strip()[-600:]}")
        for line in keep or ["(no Machine or Gate queue lines)"]:
            print("    " + line)
    def brief():
        return [{k: h.get(k) for k in ("change", "weight", "admitted", "cores")} for h in holds()]
    def pair(label, seconds="20", **extra):
        a = start("001", HOLD=seconds, **extra)
        await_(holds)
        print("  load", os.getloadavg(), "first hold", brief())
        b = start("002", HOLD="1", **extra)
        await_(lambda: len(holds()) > 1 or any(t.get("cause") == "cpu" for t in tickets()) or b.poll() is not None)
        print("  second: holds", brief(), "tickets", [{k: t.get(k) for k in ("change", "weight", "cause", "cores")} for t in tickets()])
        status(label)
        finish(b, "002"); finish(a, "001")

    print("repo", repo, "load", os.getloadavg(), "cores", os.cpu_count())
    status("nothing held")
    print("A. five runs with no history")
    for i in range(5):
        finish(start("001"), "001")
    print(history.read_text().strip())
    print("B. with history: second change while the first holds")
    pair("B")
    print("C. both as checks inside an agent's session (SDLC_MACHINE_HELD=1)")
    pair("C", "12", SDLC_MACHINE_HELD="1")
    print("D. SDLC_NO_CPU_READING=1 with history")
    a = start("001", HOLD="6", SDLC_NO_CPU_READING="1")
    await_(holds); print("  ", brief()); status("no reading"); finish(a, "001")
    print("E. history deleted")
    history.unlink()
    a = start("001", HOLD="6")
    await_(holds); print("  ", brief()); status("no history"); finish(a, "001")
    for n, name in (("001", "001-one"), ("002", "002-two")):
        for f in ("machine-use.jsonl", "machine-waits.jsonl"):
            p = trees[n] / ".sdlc/work" / name / "runs" / f
            if p.exists():
                print(name, f); print("\n".join(p.read_text().splitlines()[-4:]))
    EOF
    echo written
Exit: 0
Output:
    /tmp/b366r2.SHWiwu
    written

### Call 8

Command:
    python3 /tmp/b366r2.SHWiwu/drive.py "$PWD"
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
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 1, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-14T00:43:20Z", "until": "2026-12-14T00:43:40Z", "wall": 20.059, "cpu": 0.025, "peak_kb": 9632}
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 0, "nested": 1, "pool": 10, "admitted": "fit", "since": "2026-12-14T00:43:40Z", "until": "2026-12-14T00:43:52Z", "wall": 12.034, "cpu": 0.025, "peak_kb": 9888}
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 3, "nested": 0, "pool": 10, "admitted": "weight", "since": "2026-12-14T00:44:44Z", "until": "2026-12-14T00:44:50Z", "wall": 6.088, "cpu": 0.025, "peak_kb": 9616}
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 3, "nested": 0, "pool": 10, "admitted": "weight", "since": "2026-12-14T00:44:50Z", "until": "2026-12-14T00:44:56Z", "wall": 6.06, "cpu": 0.029, "peak_kb": 9968}
    002-two machine-use.jsonl
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 1, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-14T00:43:20Z", "until": "2026-12-14T00:43:21Z", "wall": 1.096, "cpu": 0.027, "peak_kb": 9968}
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 0, "nested": 1, "pool": 10, "admitted": "fit", "since": "2026-12-14T00:44:42Z", "until": "2026-12-14T00:44:43Z", "wall": 1.076, "cpu": 0.026, "peak_kb": 9680}

### Call 9

Command:
    S=/tmp/b366r2.SHWiwu && python3 - <<'EOF'
    p = "/tmp/b366r2.SHWiwu/drive.py"
    s = open(p).read()
    head = s[:s.index('print("repo", repo')]
    body = '''
    history.write_text("".join(json.dumps({"step": "check", "level": "normal", "cores": 9.0}) + "\\n" for _ in range(5)))
    print("load", os.getloadavg(), "cores", os.cpu_count())
    print("F. heavy history, two top-level checks")
    pair("F", "15")
    print("G. heavy history, two checks each inside an agent's session (SDLC_MACHINE_HELD=1)")
    history.write_text("".join(json.dumps({"step": "check", "level": "normal", "cores": 9.0}) + "\\n" for _ in range(5)))
    pair("G", "15", SDLC_MACHINE_HELD="1")
    for n, name in (("001", "001-one"), ("002", "002-two")):
        for f in ("machine-use.jsonl", "machine-waits.jsonl"):
            p = trees[n] / ".sdlc/work" / name / "runs" / f
            if p.exists():
                print(name, f); print(p.read_text().strip())
    '''
    open("/tmp/b366r2.SHWiwu/drive2.py", "w").write(head + body)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 10

Command:
    python3 /tmp/b366r2.SHWiwu/drive2.py "$PWD"
Exit: 0
Output:
        ■ Gate queue: 1
            1. 002-two  gate (3)  normal  0 open changes wait on it  waited 0s  cores busy
        ■ Machine: 3 of 10 slots in use (gate 3); by measured fit 3, by fixed weight 0
      check 002: exit 0 | SDLC_CPUS=3 | 002-two: waiting for cores (9.0 of 10 in use, this step needs 9.0)
      check 001: exit 0 | SDLC_CPUS=3 |
    G. heavy history, two checks each inside an agent's session (SDLC_MACHINE_HELD=1)
      load (7.3037109375, 11.26025390625, 13.06201171875) first hold [{'change': '001-one', 'weight': 2, 'admitted': 'fit', 'cores': 9.0}]
      second: holds [{'change': '002-two', 'weight': 2, 'admitted': 'fit', 'cores': 9.0}, {'change': '001-one', 'weight': 2, 'admitted': 'fit', 'cores': 9.0}] tickets []
      status (G): exit 0
        ■ Machine: 4 of 10 slots in use (gate 4); by measured fit 4, by fixed weight 0
      check 002: exit 0 | SDLC_CPUS=3 |
      check 001: exit 0 | SDLC_CPUS=3 |
    001-one machine-use.jsonl
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 3, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-14T00:45:08Z", "until": "2026-12-14T00:45:23Z", "wall": 15.098, "cpu": 0.025, "peak_kb": 9216}
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 2, "nested": 1, "pool": 10, "admitted": "fit", "since": "2026-12-14T00:45:25Z", "until": "2026-12-14T00:45:40Z", "wall": 15.044, "cpu": 0.025, "peak_kb": 9712}
    002-two machine-use.jsonl
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 3, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-14T00:45:23Z", "until": "2026-12-14T00:45:25Z", "wall": 1.082, "cpu": 0.024, "peak_kb": 9280}
    {"step": "check", "kind": "gate", "level": "normal", "share": 3, "weight": 2, "nested": 1, "pool": 10, "admitted": "fit", "since": "2026-12-14T00:45:25Z", "until": "2026-12-14T00:45:26Z", "wall": 1.052, "cpu": 0.025, "peak_kb": 9696}
    002-two machine-waits.jsonl
    {"step": "check", "kind": "gate", "since": "2026-12-14T00:45:08Z", "until": "2026-12-14T00:45:23Z", "pool": 15.1, "memory": 0.0, "took": true}

### Call 11

Command:
    git diff plugins/factory/README.md AGENTS.md docs/REFERENCE.md
Exit: 0
Output:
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
       `runs/machine-waits.jsonl`: its step and kind, when it began and ended, its seconds waiting for
    -  slots (`pool`) and for memory (`memory`), and whether it took its slots (`took`, `false` for a
    +  slots or, admitted by measured fit, for cores (`pool`, the two together) and for memory
    +  (`memory`), and whether it took its slots (`took`, `false` for a
       wait that ran out). Close reads the rows into `Sdlc-Lead`'s `wait_pool`, `wait_memory`,
       `idle_pool` and `idle_memory`, and the retrospective reports them by step and by cause. None of
       this changes when a step starts: a record that can't be written is left unwritten.

### Call 12

Command:
    SDLC_CPUS=1 uv run --group dev pytest -q tests/test_machine.py -k "linux_cpu or declared_cores or inside_an_agent_never or never_overtakes or puts_them or lone_step or cpu_wait"
Exit: 0
Output:
    ............                                                             [100%]
    12 passed, 255 deselected in 3.44s

### Call 13

Command:
    SDLC_CPUS=1 uv run --group dev pytest -q tests/test_machine.py -k "linux_cpu or declared_cores or inside_an_agent_never or never_overtakes or puts_them or lone_step or cpu_wait"
Exit: 0
Output:
    ............                                                             [100%]
    12 passed, 255 deselected in 30.75s

