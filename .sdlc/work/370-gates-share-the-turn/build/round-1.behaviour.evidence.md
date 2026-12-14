# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e0dedc5b-3b22-4a93-a0c8-2c2e1dc6bf8f
Task: review

### Call 1

Command:
    ls .sdlc/work/370-gates-share-the-turn .sdlc/work/370-gates-share-the-turn/build; cat .sdlc/work/370-gates-share-the-turn/intent.md; git log --oneline -8; git diff --stat main...HEAD; echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
    - No new config key unless its default keeps today's behaviour for a gate admitted by fixed
      weight.
    - The landing's gate (`level: land`) keeps its place at the head of the queue.

    ## Open questions

    - ~~Share or skip? A gate admitted by fit could skip the turn altogether, or the turns could be
      shared (more turns while the CPU reading has room). Which is simpler and keeps every wait
      ending?~~ Resolved: skip; a gate admitted by fit takes no turn and picks like an accept (spec R2, Design).
    - ~~Does a fit gate still count against `gate_jobs` for the hand gate, which may not have a CPU
      reading of its own?~~ Resolved: the hand gate never admits by fit and still takes a turn; a fit gate holds one only when the pool past the turns is full (spec R9).
    149c7b8d Close 368-undone-wrapped-lines
    78d04383 Read a wrapped `- UNDONE:` line's disposition, as a wrapped `- RECOVER:` is read
    735c44c0 Close 366-admit-by-measured-fit
    3cdc5f90 Admit heavy factory steps by measured fit instead of fixed weights
    20633a1f Update 2026-12-11-14, 2026-12-11-15, 2026-12-11-16, 2026-12-12-2, 2026-12-12-3, 2026-12-12-5, 2026-12-12-13, 2026-12-12-14, 2026-12-12-15, 2026-12-12-16, 2026-12-13-11, 2026-12-13-13, 2026-12-13-15, 2026-12-13-16, 2026-12-13-17, 20
    5202a6f3 Close 367-base-from-main-checkout
    b1ae4f62 Read the base branch's name from the main checkout, never the change's
    c7387072 Close 363-agent-command-slots
    cpus=1

### Call 2

Command:
    cat .sdlc/work/370-gates-share-the-turn/spec.md .sdlc/work/370-gates-share-the-turn/checks.md .sdlc/work/370-gates-share-the-turn/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/370-gates-share-the-turn/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 3

Command:
    ls .sdlc/work/370-gates-share-the-turn/runs; cat .sdlc/work/370-gates-share-the-turn/decisions.md; cat .sdlc/work/370-gates-share-the-turn/build/round-1.md; git diff main...HEAD -- plugins scripts tests docs AGENTS.md README.md CHANGELOG.md
Exit: 0
Output:
    ## Where I departed from the spec
    - **R4's test.** The spec describes a fit gate held, then a fixed gate with no history that waits. That can't isolate the turn: under `gate_jobs = 1` a fixed gate weighs three quarters of the pool, so it waits on slot count as much as on th
    - **Two 366 tests changed.** `test_a_step_starts_when_its_cores_fit` and `test_a_step_waits_while_its_cores_dont_fit` expected a fit gate's first slot to be 0. Under R2 a fit gate takes the slots past the turn first, so they now expect slot
    - **One formatting marker.** `_take_ticket()`'s signature carries `# fmt: skip`, as its body already did.

    ## The full gate
    - The run through `factory.py check 370` was moved to the background after 600s, because the machine was loaded by another build. The background task later reported exit 0, but it has no foreground exit, so I don't cite it. The factory's ow

    `plan.md` is as written, plus that note on the R4 test. Nothing is left in `notes.md`.

    - UNTESTABLE: none
    - PERSON: 366 Verification step 2, "Gates sometimes run two at once": on a real run with two measured gates and a CPU reading, check that the second gate starts with no `waiting for a gate slot` line and that `status`'s `Machine:` line show

    ## Evidence

    $ uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py
    $ uv run --group dev pytest -q tests/test_machine.py::test_a_step_starts_when_its_cores_fit tests/test_machine.py::test_a_step_waits_while_its_cores_dont_fit
    $ uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py && uv run --group dev ruff check plugins/factory/scripts/factory.p
    $ sh /tmp/sdlc-370/check-r11.sh

### Call 4

Command:
    git status --short; git diff HEAD -- plugins scripts docs AGENTS.md README.md
Exit: 0
Output:
    +    with `turn` False, admitted by fit, takes no turn first, as an accept."""
         if kind == "agent":
             return [k for k in reversed(slot_range(kind, slots, gate_jobs)) if k in left][:weight]
         turns = gate_turns(slots, gate_jobs)
         first = []
    -    if kind == "gate":
    +    if kind == "gate" and turn:
             first = [k for k in turns if k in left][:1]
             if not first:
                 return []
    @@ -1895,7 +1904,8 @@ def take_plan(
         """`factory.py`'s `take_plan()`: the slots ticket `mine` takes now, or None while it waits."""
         left = set(free)
         for ticket in queue:
    -        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs)
    +        turn = ticket.get("turn", True)
    +        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs, turn=turn)
             if ticket["token"] == mine:
                 return avail if len(avail) >= ticket["weight"] else None
             if strict and len(avail) < ticket["weight"]:

### Call 5

Command:
    git diff HEAD -- tests; grep -n "def slot_pick\|def take_plan\|def machine_slots\|def gate_turns\|def slot_range\|def read_ticket\|def _take_ticket" -A0 plugins/factory/scripts/factory.py; grep -n "gate_jobs\|gate turn\|gates at once\|its turn" README.md docs/*.md plugins/factory/README.md plugins/factory/skills/*/*.md plugins/factory/agents/*.md
Exit: 0
Output:
    5523:def machine_slots(
    plugins/factory/skills/autopilot/SKILL.md:34:runs them. This session starts the run and ends its turn.
    plugins/factory/README.md:177:  starts `factory.py train --run` in the background and ends its turn: the loop takes every
    plugins/factory/README.md:306:  three quarters of the pool, divided by `gate_jobs` when the base branch still sets it (one gate at
    plugins/factory/README.md:312:  one of the pool's first `gate_jobs` slots, its turn, and takes the rest of its weight from any
    plugins/factory/README.md:313:  slot, so one such gate more than `gate_jobs` waits, and an agent left anywhere in the pool never
    plugins/factory/README.md:316:  it) holds, always finds room. A full pool never fails a step: it waits its turn, printing
    plugins/factory/README.md:348:  bound it, so two gates whose cores fit together run at once under the default `gate_jobs`; it
    plugins/factory/README.md:350:  keeps its turn. With no history, too little, no reading
    plugins/factory/README.md:855:# gate_jobs = 1                            # deprecated: the most gates on their fixed weight at
    plugins/factory/README.md:934:`mode`, `gate_jobs`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[land]`, `[autopilot]` and
    docs/REFERENCE.md:301:before it starts, waiting its turn when the pool is full (`plugins/factory/README.md`, *One
    docs/REFERENCE.md:303:quarters of the pool (divided by `gate_jobs` when the base branch still sets it, a key now
    docs/REFERENCE.md:321:weight still holds one of the first `gate_jobs` slots, its turn. With no history, no reading or a
    docs/REFERENCE.md:333:the factory it is every core. This changed with the machine budget: under `gate_jobs = 1` a gate
    docs/REFERENCE.md:588:(`FACTORY_KEYS` in `sdlc.py`, the factory's `DEPRECATED_KEYS`; `gate_jobs` today). Each it sets
    docs/REFERENCE.md:1062:and `gate_jobs`, read from the base branch's `.sdlc/factory.toml`, *The machine's share*), as the
    docs/REFERENCE.md:1072:no slot, reads no memory and is told every core. With it, the hand gate waits its turn in the factory's gate queue as a
    plugins/factory/agents/builder.md:66:gate with a gate's share of the machine, waiting its turn, and counts the share your own session
    plugins/factory/agents/resolver.md:54:  waits its turn for the machine, in the foreground with your shell tool's longest timeout. Never

### Call 6

Command:
    grep -n "def _fit_pool\|def _seed\|def _readings" -A25 tests/test_machine.py | head -90; sed -n 5523,5720p plugins/factory/scripts/factory.py; sed -n 298,360p plugins/factory/README.md; sed -n 298,340p docs/REFERENCE.md; sed -n 1060,1085p docs/REFERENCE.md
Exit: 0
Output:
    (a pool of 10): nothing was judged, run it again`, exits 1, and leaves the record as it was. Like the factory's gate, it waits out
    memory pressure before it takes a free slot (*The machine's share*), printing `NNN-slug: waiting
    for memory (the machine reports memory pressure), up to 30 minutes` once, on the same 30-minute
    clock as its slot wait: still short of memory at its end, it refuses with `the machine stayed short
    of memory for 30 minutes: nothing was judged, run it again`, exits 1, and leaves the record as it
    was. Its check runs with `SDLC_CPUS`, a gate's share of the machine. Without the factory it takes
    no slot, reads no memory and is told every core. With it, the hand gate waits its turn in the factory's gate queue as a
    `normal` gate, ranked by the open changes waiting on its change and by how long it has waited,
    behind any landing's gate. It prints its place after its waiting line (`NNN-slug: place 2 in line
    for 7 gate slots (normal; 0 open changes wait on it; waited 12s)`), and `/sdlc:status` lists the
    whole line under `Gate queue`, each step's kind and weight with it, and why it waits (`slots
    full`, `memory pressure`, `cores busy`, or `cause unknown` for a step that doesn't say, a hand
    gate's), while any step waits (`plugins/factory/README.md`, *The gate queue*). While any step holds
    slots, `status` also prints `Machine: <used> of <slots> slots in use (…); by measured fit <n>, by
    fixed weight <n>`. The board shows the same line as a
    strip above its columns, headed by the pool in use: `8 of 10 slots in use (gate 7, agent 1);
    by measured fit 0, by fixed weight 8 · memory: no pressure at <time>`, from the holds the factory's running steps keep and the memory
    reading the last wait decided on. A card whose change has a step in the line says `waiting for
    the machine: place 2 · agent · 3m · slots full`. The board and `status` only read the queue, the
    holds and the reading: they make, take or remove none (a hand gate holds slots without a hold, so

### Call 7

Command:
    mktemp -d /tmp/b370.XXXXXX; grep -n "def _repo\b" -A20 <path-to-clone>/.claude/worktrees/370-gates-share-the-turn/tests/test_machine.py; grep -n "^def _hist" -A8 <path-to-clone>/.claude/worktrees/370-gates-share-the-turn/tests/test_machine.py
Exit: 0
Output:
    423-    with ExitStack() as stack:
    2271:def _hist(step: str, level: str, cores: list[float]) -> list[dict]:
    2272-    return [{"step": step, "level": level, "cores": c, "at": "2026-12-14T00:00:00Z"} for c in cores]
    2273-
    2274-
    2275-@pytest.mark.portable
    2276-def test_measured_cores_is_the_ninetieth_percentile_of_recent_rows() -> None:
    2277-    """366 R1: the 90th percentile, by nearest rank, of the last `HISTORY_ROWS` rows of the
    2278-    step and level, each row's cores its `cores` or `cpu / wall`; rows of another step or level,
    2279-    with no wall, or that won't parse are skipped."""
    --
    2376:def _history(root: Path) -> list[dict]:
    2377-    path = _common(root) / factory.MACHINE_HISTORY
    2378-    if not path.is_file():
    2379-        return []
    2380-    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines()]
    2381-
    2382-
    2383-@pytest.mark.parametrize("recorded", [True, False])
    2384-def test_a_measured_block_adds_to_the_machine_history(tmp_path, monkeypatch, recorded) -> None:

### Call 8

Command:
    cat > /tmp/b370.ROFBSl/e2e.py <<'EOF'
    """Two processes, each holding a gate through factory.machine_slots, gate_jobs = 1, pool of 10."""
    import importlib.util, json, os, subprocess, sys, tempfile, time
    from pathlib import Path

    SRC = Path(sys.argv[1])

    def load(load_value):
        spec = importlib.util.spec_from_file_location("factory", SRC / "plugins/factory/scripts/factory.py")
        m = importlib.util.module_from_spec(spec)
        sys.modules["factory"] = m
        spec.loader.exec_module(m)
        m.usable_cores = lambda: 10
        m.cpu_reading = lambda: {"load": load_value(), "stalled": False}
        m._read_memory = lambda where: False
        m.CPU_POLL = 0.1
        return m

    def child(root, change, level, hold, wait, loadfile):
        m = load(lambda: float(Path(loadfile).read_text()))
        t0 = time.time()
        try:
            with m.machine_slots(Path(root), m.machine_of(10), change, "gate", level, wait=float(wait)):
                holds = [json.loads(p.read_text()) for p in Path(root, ".git").glob("*hold*.json")]
                mine = [h for h in holds if h.get("change") == change]
                print(f"{change} STARTED t={time.time()%1000:.1f} waited={time.time()-t0:.1f} "
                      f"slots={mine[0]['slots']} admitted={mine[0]['admitted']}", flush=True)
                time.sleep(float(hold))
                print(f"{change} DONE t={time.time()%1000:.1f}", flush=True)
        except m.SlotWaitExpired as e:
            print(f"{change} EXPIRED after {time.time()-t0:.1f}", flush=True)

    def scenario(name, steps, history, load_value):
        d = Path(tempfile.mkdtemp(dir=Path(__file__).parent))
        subprocess.run(["git", "init", "-q", "-b", "main", str(d / "repo")], check=True)
        root = d / "repo"
        m = load(lambda: 0.0)
        with (root / ".git" / m.MACHINE_HISTORY).open("w") as f:
            for level, cores in history:
                for _ in range(6):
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
            p.wait(timeout=60)

    if sys.argv[2:3] == ["child"]:
        child(*sys.argv[3:])
    else:
        scenario("two fit gates, both fit", [("001-a", "normal", 3, 30, 0), ("002-b", "normal", 3, 30, 1)],
                 [("normal", 2.0)], 0.0)
        scenario("two gates with no history (fixed weight)", [("001-a", "normal", 3, 30, 0), ("002-b", "normal", 1, 30, 1)],
                 [], 0.0)
        # Load 9 of 10: a landing's fit gate waits for cores while another gate runs; then a fixed gate arrives.
        scenario("running fit gate, fit landing gate waiting for cores, then a fixed (no history) gate",
                 [("001-run", "normal", 8, 30, 0), ("002-land", "land", 1, 5, 1), ("003-fixed", "normal", 6, 30, 1.5)],
                 [("land", 2.0)], 9.0)
    EOF
    cd <path-to-clone>/.claude/worktrees/370-gates-share-the-turn && uv run --group dev python /tmp/b370.ROFBSl/e2e.py "$PWD"
Exit: 0
Output:
    002-b DONE t=252.6
    --- two gates with no history (fixed weight)
    001-a STARTED t=252.7 waited=0.0 slots=[0, 1, 2, 3, 4, 5, 6] admitted=weight
    002-b: waiting for 7 gate slots (7 of 10 in use)
    002-b: place 1 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    001-a DONE t=255.7
    002-b STARTED t=255.7 waited=2.0 slots=[0, 1, 2, 3, 4, 5, 6] admitted=weight
    002-b DONE t=256.8
    --- running fit gate, fit landing gate waiting for cores, then a fixed (no history) gate
    001-run STARTED t=256.9 waited=0.0 slots=[0, 1, 2, 3, 4, 5, 6] admitted=weight
    002-land: waiting for cores (9.0 of 10 in use, this step needs 2.0)
    003-fixed: waiting for 7 gate slots (7 of 10 in use)
    003-fixed: place 2 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    002-land: waiting for 2 gate slots (10 of 10 in use)
    002-land: place 1 in line for 2 gate slots (land; 0 open changes wait on it; waited 3s)
    002-land EXPIRED after 5.1
    003-fixed: place 1 in line for 7 gate slots (normal; 0 open changes wait on it; waited 3s)
    001-run DONE t=264.9
    003-fixed STARTED t=265.0 waited=5.7 slots=[0, 1, 2, 3, 4, 5, 6] admitted=weight
    003-fixed DONE t=271.0

### Call 9

Command:
    cd /tmp/b370.ROFBSl && python3 - <<'EOF'
    s = open("e2e.py").read()
    head = s.split('if sys.argv[2:3] == ["child"]:')[0]
    tail = '''if sys.argv[2:3] == ["child"]:
        child(*sys.argv[3:])
    elif sys.argv[2:3] == ["agent"]:
        m = load(lambda: 0.0)
        with m.machine_slots(Path(sys.argv[3]), m.machine_of(10), "009-agent", "agent"):
            time.sleep(9)
    else:
        _P = subprocess.Popen
        def scen():
            d = Path(tempfile.mkdtemp(dir=Path(__file__).parent))
            subprocess.run(["git", "init", "-q", "-b", "main", str(d / "repo")], check=True)
            root = d / "repo"
            m = load(lambda: 0.0)
            with (root / ".git" / m.MACHINE_HISTORY).open("w") as f:
                for _ in range(6):
                    f.write(json.dumps({"step": "gate", "level": "land", "cores": 2.0, "at": "2026-12-14T00:00:00Z"}) + "\\n")
            (d / "load").write_text("9.0")
            a = _P([sys.executable, __file__, str(SRC), "agent", str(root)])
            time.sleep(1)
            land = _P([sys.executable, __file__, str(SRC), "child", str(root), "002-land", "land", "1", "6", str(d / "load")])
            time.sleep(1.5)
            fixed = _P([sys.executable, __file__, str(SRC), "child", str(root), "003-fixed", "normal", "2", "30", str(d / "load")])
            for p in (a, land, fixed):
                p.wait(timeout=60)
        print("--- an agent running, load 9/10: fit landing gate waits for cores, then a fixed (no history) gate arrives:", SRC, flush=True)
        scen()
    '''
    open("over.py", "w").write(head + tail)
    EOF
    mkdir base && git -C <path-to-clone>/.claude/worktrees/370-gates-share-the-turn archive HEAD plugins scripts | tar -x -C base && cd <path-to-clone>/.claude/worktrees/370-gates-share-the-turn && uv run --group dev python /tmp/b370.ROFBSl/over.py /tmp/b370.ROFBSl/base && uv run --group dev python /tmp/b370.ROFBSl/over.py "$PWD"
Exit: 0
Output:
    --- an agent running, load 9/10: fit landing gate waits for cores, then a fixed (no history) gate arrives: /tmp/b370.ROFBSl/base
    002-land: waiting for cores (9.0 of 10 in use, this step needs 2.0)
    002-land: waiting for 2 gate slots (10 of 10 in use)
    002-land: place 1 in line for 2 gate slots (land; 0 open changes wait on it; waited 1s)
    003-fixed: waiting for 7 gate slots (1 of 10 in use)
    003-fixed: place 2 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    002-land EXPIRED after 6.1
    003-fixed STARTED t=292.0 waited=4.6 slots=[0, 1, 2, 3, 4, 5, 6] admitted=weight
    003-fixed DONE t=294.0
    --- an agent running, load 9/10: fit landing gate waits for cores, then a fixed (no history) gate arrives: <path-to-clone>/.claude/worktrees/370-gates-share-the-turn
    002-land: waiting for cores (9.0 of 10 in use, this step needs 2.0)
    003-fixed STARTED t=296.7 waited=0.0 slots=[0, 3, 4, 5, 6, 7, 8] admitted=weight
    003-fixed DONE t=298.7
    002-land EXPIRED after 6.1

### Call 10

Command:
    grep -rnI "gate at a time\|one gate runs\|gates one at a time\|one at a time by default" README.md docs plugins scripts defaults templates guide skills agents
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    uv run --group dev pytest -q -n 1 tests/test_machine.py::test_two_gates_admitted_by_fit_run_at_once tests/test_machine.py::test_a_gate_on_its_fixed_weight_still_waits_for_a_turn tests/test_machine.py::test_a_fit_gate_that_falls_back_needs_a_turn_again tests/test_machine.py::test_a_check_inside_an_agent_keeps_its_turn tests/test_machine.py::test_two_fit_gates_show_as_fit_on_the_machine_line tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 7.54s

### Call 12

Command:
    uv run --group dev python /tmp/b370.ROFBSl/over.py /tmp/b370.ROFBSl/base
Exit: 0
Output:
    --- an agent running, load 9/10: fit landing gate waits for cores, then a fixed (no history) gate arrives: /tmp/b370.ROFBSl/base
    002-land: waiting for cores (9.0 of 10 in use, this step needs 2.0)
    003-fixed: waiting for 7 gate slots (1 of 10 in use)
    003-fixed: place 2 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    002-land EXPIRED after 6.1
    003-fixed STARTED t=334.6 waited=4.7 slots=[0, 1, 2, 3, 4, 5, 6] admitted=weight
    003-fixed DONE t=336.6

### Call 13

Command:
    uv run --group dev python /tmp/b370.ROFBSl/over.py "$PWD"
Exit: 0
Output:
    --- an agent running, load 9/10: fit landing gate waits for cores, then a fixed (no history) gate arrives: <path-to-clone>/.claude/worktrees/370-gates-share-the-turn
    002-land: waiting for cores (9.0 of 10 in use, this step needs 2.0)
    003-fixed STARTED t=341.8 waited=0.0 slots=[0, 3, 4, 5, 6, 7, 8] admitted=weight
    003-fixed DONE t=343.8
    002-land EXPIRED after 6.0

## Run 2

Session: aaf54fbb-69c8-475f-9278-f92135b8fbf5
Task: mend
Replaced: 492170879f285a22

### Call 1

Command:
    ls .sdlc/work/370-gates-share-the-turn .sdlc/work/370-gates-share-the-turn/reviews/round-1 .sdlc/work/370-gates-share-the-turn/build /tmp/b370.ROFBSl; git log --oneline main..HEAD; git diff main...HEAD --stat
Exit: 0
Output:
    round-1.gate.md
    round-1.md

    .sdlc/work/370-gates-share-the-turn/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    test.md

    /tmp/b370.ROFBSl:
    base
    e2e.py
    over.py
    tmp8o2lt0h5
    tmpcuixey5y
    tmpeyoez6_1
    tmphu35ofgt
    tmphxap1r_4
    tmppvqhy9jr
    tmpvs6smcs0

### Call 2

Command:
    W=.sdlc/work/370-gates-share-the-turn; cat $W/intent.md $W/spec.md
Exit: 0
Output:
    - **Drop the turn for every gate.** The fixed-weight path has no cores check, so this would let two gates of three quarters of the pool each pile onto a machine with no reading (Windows). That is the overload the turn exists to stop.
    - **Let a check inside an agent's session skip the turn too.** The cores check never runs for it (`held > 0`, 366), so its only bound would be the slots. Keeping the turn there costs little: the agent already holds slots, and a fit check's
    - **Mark the ticket `admitted: fit` instead of `turn`.** A check inside an agent's session is admitted by fit but keeps its turn. Naming the field after what `slot_pick()` reads avoids a reader re-deriving the rule.
    - **Make a fixed gate waiting on a turn claim the non-turn slots against those behind.** That would hold up accepts and agents behind a gate that can't start, reversing 355 R5.

    ## Verification

    Run unattended:
    - `./check.sh` is green: ruff check, `ruff format --check`, pytest across the machine's cores, and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py -n auto` passes. This includes the new tests in R1–R10 and the unchanged R4, R6, R7 and R9 tests.
    - `uv run --group dev pytest -q -m portable` passes. The pure `slot_pick` / `take_plan` / `read_ticket` tests are marked `portable`.
    - The `checks.md` section for R11 passes through `sdlc.py accept`.

    The person's, on a real run:
    1. Start two factory builds whose gates have at least 5 measured runs each, on a machine with a CPU reading, with the default `gate_jobs`. Healthy:
       - the second gate starts while the first runs, with no `waiting for a gate slot` line (a `waiting for cores` line is fine);
       - `status`'s `Machine:` line shows both under `by measured fit`.

       This is 366's Verification step 2, "Gates sometimes run two at once".
    2. While a factory gate admitted by fit runs, start `sdlc.py gate` by hand. Healthy: it takes its turn and the rest of its fixed weight once those slots are free, and never waits past its 30 minutes while slots are free.

### Call 3

Command:
    W=.sdlc/work/370-gates-share-the-turn; cat $W/checks.md $W/decisions.md $W/build/round-1.gate.md; cat $W/reviews/round-1/behaviour.md; git log --oneline -4; git status --short
Exit: 0
Output:
    $ cd <path-to-clone> && uv run --group dev python /tmp/b370.ROFBSl/e2e.py "$PWD"

    $ uv run --group dev python /tmp/b370.ROFBSl/over.py /tmp/b370.ROFBSl/base

    $ uv run --group dev python /tmp/b370.ROFBSl/over.py "$PWD"

    $ cd <path-to-clone> && uv run --group dev pytest -q -n 1 tests/test_machine.py::test_two_gates_admitted_by_fit_run_at_once tests/test_machine.py::test_a_gate_on_its_fixed_weight_still_waits_for_a_turn tests/test_machine.py::test_a_fit_gate
    149c7b8d Close 368-undone-wrapped-lines
    78d04383 Read a wrapped `- UNDONE:` line's disposition, as a wrapped `- RECOVER:` is read
    735c44c0 Close 366-admit-by-measured-fit
    3cdc5f90 Admit heavy factory steps by measured fit instead of fixed weights
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/factory_records.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_machine.py
    ?? .sdlc/work/370-gates-share-the-turn/

### Call 4

Command:
    cat /tmp/b370.ROFBSl/e2e.py; echo ------; cat /tmp/b370.ROFBSl/over.py | tail -45; ls -R /tmp/b370.ROFBSl/base | head
Exit: 0
Output:
            (d / "load").write_text("9.0")
            a = _P([sys.executable, __file__, str(SRC), "agent", str(root)])
            time.sleep(1)
            land = _P([sys.executable, __file__, str(SRC), "child", str(root), "002-land", "land", "1", "6", str(d / "load")])
            time.sleep(1.5)
            fixed = _P([sys.executable, __file__, str(SRC), "child", str(root), "003-fixed", "normal", "2", "30", str(d / "load")])
            for p in (a, land, fixed):
                p.wait(timeout=60)
        print("--- an agent running, load 9/10: fit landing gate waits for cores, then a fixed (no history) gate arrives:", SRC, flush=True)
        scen()
    plugins
    scripts

    /tmp/b370.ROFBSl/base/plugins:
    factory

    /tmp/b370.ROFBSl/base/plugins/factory:
    agents
    NOTICE
    prompts

### Call 5

Command:
    git diff HEAD -- plugins scripts docs; grep -rnE "one gate at a time|gates at once|gate turn|its turn" plugins/factory/README.md docs/REFERENCE.md
Exit: 0
Output:
             first = [k for k in turns if k in left][:1]
             if not first:
                 return []
    @@ -1895,7 +1904,8 @@ def take_plan(
         """`factory.py`'s `take_plan()`: the slots ticket `mine` takes now, or None while it waits."""
         left = set(free)
         for ticket in queue:
    -        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs)
    +        turn = ticket.get("turn", True)
    +        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs, turn=turn)
             if ticket["token"] == mine:
                 return avail if len(avail) >= ticket["weight"] else None
             if strict and len(avail) < ticket["weight"]:
    plugins/factory/README.md:177:  starts `factory.py train --run` in the background and ends its turn: the loop takes every
    plugins/factory/README.md:312:  one of the pool's first `gate_jobs` slots, its turn, and takes the rest of its weight from any
    plugins/factory/README.md:316:  it) holds, always finds room. A full pool never fails a step: it waits its turn, printing
    plugins/factory/README.md:350:  keeps its turn. With no history, too little, no reading
    docs/REFERENCE.md:301:before it starts, waiting its turn when the pool is full (`plugins/factory/README.md`, *One
    docs/REFERENCE.md:321:weight still holds one of the first `gate_jobs` slots, its turn. With no history, no reading or a
    docs/REFERENCE.md:1072:no slot, reads no memory and is told every core. With it, the hand gate waits its turn in the factory's gate queue as a

### Call 6

Command:
    grep -nE "gate at a|at a time|at once" plugins/factory/README.md; sed -n 298,312p plugins/factory/README.md
Exit: 0
Output:
    446:  at a time may use (a shared deployment, a database object) can say so: set `[park] exit` on the
    640:  open one, one at a time, with the alternatives, carried ones included; `/sdlc:ship` shows every
    896:parallel = 3                               # the most changes taking a step at once
    939:committed on the base branch reaches every open change at once, its worktree made before it or not.
    978:budgets; takes one step for each change in flight, at most `parallel` at once, each as a
      a run starts, before any agent runs, and what a change closes is that record and the intent's
      `closes:` together: a build can add an issue to it, never drop one, so it can't lift the bar on
      carrying a default or the landing's `issue` signal. The ledger protects against an agent's Edit
      and Write tools, which work in the change's worktree; it does not protect against a shell
      command that can reach the git common dir, which could append to the ledger itself.
    - **One machine budget.** Every heavy step the factory starts, from every worktree, takes a weight
      from one pool of machine slots, the base branch's `[machine] slots` (unset, the usable cores),
      before it starts: a gate (a build round's, a landing's, with or without `--build`) and a `check`
      three quarters of the pool, divided by `gate_jobs` when the base branch still sets it (one gate at
      a time by default); a `precheck` or `accept` the same; an agent session one slot, held for its
      whole session (a UI reviewer two, its screenshots included). As a trial, which the person turns
      on by starting the factory with `SDLC_FACTORY_COMMAND_SLOTS=1` until a real run confirms it, an
      agent's slot is taken by each Bash call its session runs, not by the session (*Per-command
      slots*, below). The weights are the plugin's; no key sets one. A gate on its fixed weight holds
      one of the pool's first `gate_jobs` slots, its turn, and takes the rest of its weight from any

### Call 7

Command:
    uv run --group dev python /tmp/b370.ROFBSl/e2e.py "$PWD"
Exit: 0
Output:
    002-b DONE t=397.2
    --- two gates with no history (fixed weight)
    001-a STARTED t=397.2 waited=0.0 slots=[0, 1, 2, 3, 4, 5, 6] admitted=weight
    002-b: waiting for 7 gate slots (7 of 10 in use)
    002-b: place 1 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    001-a DONE t=400.2
    002-b STARTED t=400.3 waited=2.0 slots=[0, 1, 2, 3, 4, 5, 6] admitted=weight
    002-b DONE t=401.3
    --- running fit gate, fit landing gate waiting for cores, then a fixed (no history) gate
    001-run STARTED t=401.4 waited=0.0 slots=[0, 1, 2, 3, 4, 5, 6] admitted=weight
    002-land: waiting for cores (9.0 of 10 in use, this step needs 2.0)
    003-fixed: waiting for 7 gate slots (7 of 10 in use)
    003-fixed: place 2 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    002-land: waiting for 2 gate slots (10 of 10 in use)
    002-land: place 1 in line for 2 gate slots (land; 0 open changes wait on it; waited 4s)
    002-land EXPIRED after 5.1
    003-fixed: place 1 in line for 7 gate slots (normal; 0 open changes wait on it; waited 3s)
    001-run DONE t=409.4
    003-fixed STARTED t=409.5 waited=5.6 slots=[0, 1, 2, 3, 4, 5, 6] admitted=weight
    003-fixed DONE t=415.5

### Call 8

Command:
    uv run --group dev python /tmp/b370.ROFBSl/over.py /tmp/b370.ROFBSl/base
Exit: 0
Output:
    --- an agent running, load 9/10: fit landing gate waits for cores, then a fixed (no history) gate arrives: /tmp/b370.ROFBSl/base
    002-land: waiting for cores (9.0 of 10 in use, this step needs 2.0)
    003-fixed: waiting for 7 gate slots (1 of 10 in use)
    003-fixed: place 2 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    002-land EXPIRED after 6.1
    003-fixed STARTED t=425.7 waited=4.9 slots=[0, 1, 2, 3, 4, 5, 6] admitted=weight
    003-fixed DONE t=427.7

### Call 9

Command:
    uv run --group dev python /tmp/b370.ROFBSl/over.py "$PWD"
Exit: 0
Output:
    --- an agent running, load 9/10: fit landing gate waits for cores, then a fixed (no history) gate arrives: <path-to-clone>/.claude/worktrees/370-gates-share-the-turn
    002-land: waiting for cores (9.0 of 10 in use, this step needs 2.0)
    003-fixed STARTED t=432.5 waited=0.0 slots=[0, 3, 4, 5, 6, 7, 8] admitted=weight
    003-fixed DONE t=434.5
    002-land EXPIRED after 6.1

### Call 10

Command:
    uv run --group dev pytest -q -n 1 tests/test_machine.py::test_two_gates_admitted_by_fit_run_at_once tests/test_machine.py::test_a_gate_on_its_fixed_weight_still_waits_for_a_turn tests/test_machine.py::test_a_fit_gate_that_falls_back_needs_a_turn_again tests/test_machine.py::test_a_check_inside_an_agent_keeps_its_turn tests/test_machine.py::test_two_fit_gates_show_as_fit_on_the_machine_line tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 5.27s

