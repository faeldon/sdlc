# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9e6b51d5-10be-4a1f-9f79-2870974e76cd
Task: land-review

### Call 1

Command:
    cd .sdlc/work/359-board-machine-waits && ls -R . && cat intent.md spec.md decisions.md checks.md build/round-*.gate.md; echo CPUS=$SDLC_CPUS
Exit: 0
Output:
    serves: [O4, O6]
    origin: self
    ---

    # 359 — Show on the board when and why a change waits for the machine

    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    Show on the board when and why a change is waiting for the machine, and keep it for the
    retrospective. While several changes build at once I want to watch contention as it happens. Since
    355, every heavy step (a gate, `check`, `precheck`, `accept`, an agent session) takes its weight of
    the base branch's `[machine] slots` through `machine_slots()` in `plugins/factory/scripts/factory.py`,
    and waits for memory when the machine reports pressure; but what the person can see of it is thin:

    - The board's gate-queue strip (`gateQueue()` in `scripts/board.html`, from `sdlc.gate_queue()`)
    ...
    </persisted-output>

### Call 2

Command:
    git status --short; git log --oneline b62352df4d1c06678b949186612c23e22778ee2a..HEAD; git diff --stat b62352df4d1c06678b949186612c23e22778ee2a...HEAD
Exit: 0
Output:
     plugins/factory/README.md                          |   17 +-
     plugins/factory/scripts/factory.py                 |  218 +-
     plugins/factory/scripts/landing.py                 |    8 +-
     scripts/board.html                                 |   47 +-
     scripts/board.py                                   |   17 +-
     scripts/closing.py                                 |   15 +-
     scripts/factory_records.py                         |  134 +-
     scripts/metrics.py                                 |   81 +-
     scripts/retro.py                                   |   80 +-
     scripts/sdlc.py                                    |   61 +-
     tests/in_process.py                                |    1 +
     tests/test_archive.py                              |   45 +-
     tests/test_board.py                                |  144 +-
     tests/test_board_browser.py                        |   31 +
     tests/test_gate_queue.py                           |  145 +-
     tests/test_machine.py                              |  224 +-
     tests/test_metrics.py                              |  183 +-
     tests/test_modules.py                              |   34 +-
     tests/test_retro.py                                |  102 +
     73 files changed, 8965 insertions(+), 147 deletions(-)

### Call 3

Command:
    cat decisions.md checks.md; ls checks.md; cat build/land-1.gate.md | head -60; cat reviews/round-2/behaviour.md findings.md | head -150
Exit: 0
Output:
    Evidence: tests/test_board_browser.py:328
    Class: test review, round 1
    Disposition: minor
    Reason: weighed low value: below the factory's filing bar
    By: test

    ## F11. [nit] [correctness] the static page test passes if `card()` stops calling `machineWait(c.machine_wait)` or `render()` stops passing `st.machine`, and the browser test skips without Chromium; assert both call sites

    tests/test_board.py:4593: the static page test passes if `card()` stops calling `machineWait(c.machine_wait)` or `render()` stops passing `st.machine`, and the browser test skips without Chromium; assert both call sites

    Evidence: tests/test_board.py:4593
    Class: test review, round 1
    Disposition: fixed
    Reason: not raised again by a later round of its review
    By: test

    ## F12. [nit] [correctness] only `dominant` values `slots` and `none` are tested, so the `memory` value and its "memory dominates" text could be wrong unnoticed

    tests/test_retro.py:6867: only `dominant` values `slots` and `none` are tested, so the `memory` value and its "memory dominates" text could be wrong unnoticed

### Call 4

Command:
    ls -la /tmp/b359r2.PoQXmZ /tmp/b359* 2>&1 | head -30; echo "CPUS=$SDLC_CPUS"; cd <path-to-clone>/.claude/worktrees/359-board-machine-waits; git diff b62352df4d1c06678b949186612c23e22778ee2a...HEAD -- plugins/factory/scripts scripts/board.py scripts/board.html scripts/sdlc.py
Exit: 0
Output:
    total 168
    drwx------@   6 jafaeldon  wheel    192 Dec 13 20:19 .
    drwxrwxrwt  120 root       wheel   3840 Dec 13 21:19 ..
    CPUS=1
    diff --git a/plugins/factory/scripts/factory.py b/plugins/factory/scripts/factory.py
    index 4662610e..8ea638fa 100644
    --- a/plugins/factory/scripts/factory.py
    +++ b/plugins/factory/scripts/factory.py
    @@ -4865,13 +4865,17 @@ URGENT_AFTER = GATE_TIMEOUT
     QUEUE_LEVELS = ("land", "urgent", "normal")
     # What a ticket waits for: a UI reviewer's is an `agent` ticket, its weight 2.
     TICKET_KINDS = ("gate", "accept", "agent")
    +# Why a waiting step waits (359 R2): its slots not free, or free with the machine short of memory.
    +TICKET_CAUSES = ("slots", "memory")


     def read_ticket(text: str) -> dict | None:
         """A ticket's fields from its JSON, or None for one that won't read: `change` a string,
    ...
    </persisted-output>

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/359-board-machine-waits; git diff b62352df4d1c06678b949186612c23e22778ee2a...HEAD -- scripts/closing.py scripts/factory_records.py scripts/metrics.py scripts/retro.py
Exit: 0
Output:
    +    changes, the seconds by cause and which dominates, then each step's waits."""
    +    if not machine:
    +        return []
    +    waits = sum(s["waits"] for s in machine["steps"].values())
    +    s = machine["seconds"]
    +    said = {"slots": "slots dominate", "memory": "memory dominates", "none": "nothing waited"}
    +    lines = [
    +        f"- Waits for the machine: {waits} over {machine['changes']} of {machine['n']} factory "
    +        f"changes ({_num(machine['per_change'])}s per change); slots {_num(s['pool'])}s, memory "
    +        f"{_num(s['memory'])}s, cause unknown {_num(s['unknown'])}s: "
    +        f"{said[machine['dominant']]}."
    +    ]
    +    for step, figures in machine["steps"].items():
    +        lines.append(f"  - {step}: {figures['waits']} waits, {_spread_text(figures['seconds'])}.")
    +    return lines
    +
    +
     def _pipeline_quality_text(pipeline: dict | None) -> str:
         """Quality's pipeline part: the red-gate rate per build, the round check's misses (321), the
         share of runs at full depth, and the landings with paths no review read, each with its `n`;

### Call 6

Command:
    git diff b62352df4d1c06678b949186612c23e22778ee2a...HEAD -- plugins/factory/scripts
Exit: 0
Output:
             return factory.emit({**out, "ran": False, "verdict": None, "held": held, "attempt": attempt,
                          "to": to})  # fmt: skip
         # An accept's weight in the machine's pool (355 R4), its wait never in `since` (R9); past
    -    # the wait, a refusal with nothing recorded (R8).
    +    # the wait, a refusal with no attempt recorded (R8), only the wait's own row (359 R10).
         machine = factory.load_config(root)[0]["machine"]
         try:
    -        with factory.machine_slots(root, machine, folder.name, "accept", "normal"):
    +        with factory.machine_slots(
    +            root, machine, folder.name, "accept", "normal", step="precheck", record=folder
    +        ):
                 since = factory._utc_now()
                 cpus = factory.accept_share(machine)
                 found, why = factory._accept_attempt(root, folder, build, factory.PRECHECK_BY, cpus)
         except factory.SlotWaitExpired as e:
    -        why = f"{e}, so no check ran and nothing was recorded"
    +        why = f"{e}, so no check ran and no attempt was recorded"
         if why:
             return factory.emit({**out, "refusals": [why]}, 1)
         row = {"cause": "checks", "since": since, "until": factory._utc_now()}

### Call 7

Command:
    git diff b62352df4d1c06678b949186612c23e22778ee2a...HEAD -- scripts/board.py scripts/board.html scripts/sdlc.py; cat /tmp/b359r2.PoQXmZ/e2e.py /tmp/b359r2.PoQXmZ/shot.py
Exit: 0
Output:
            o, e = p.communicate(timeout=120); print("check exit", p.returncode, "stderr:", e.strip())
        print("=== after"); dump()
        common = repo / ".git"
        print("left in git dir:", sorted(x.name for x in common.glob("sdlc-factory*")))
        for n, t in zip(names, trees):
            f = t / ".sdlc/work" / n / "runs/machine-waits.jsonl"
            print(n, "rows:", f.read_text().strip() if f.exists() else None)
    finally:
        for p in procs:
            if p.poll() is None: p.kill()
        board.terminate(); board.wait(timeout=10)
    import sys
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome"); pg = b.new_page(); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(sys.argv[1]); pg.wait_for_selector(".queue-strip", timeout=15000)
        print("strip:", pg.inner_text(".queue-strip"))
        print("card lines:", pg.locator(".machine-wait").all_inner_texts())
        pg.screenshot(path=sys.argv[0].replace("shot.py", "board.png"), full_page=True); print("page errors:", errs); b.close()

### Call 8

Command:
    S=$(mktemp -d /tmp/b359land.XXXXXX) && mkdir "$S/scripts" "$S/run" && echo "$S" && cat > "$S/scripts/shot.py" <<'EOF'
    import sys
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome"); pg = b.new_page(); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(sys.argv[1]); pg.wait_for_selector(".queue-strip", timeout=15000)
        print("strip:", pg.inner_text(".queue-strip"))
        print("card lines:", pg.locator(".machine-wait").all_inner_texts())
        print("page errors:", errs); b.close()
    EOF
    cat > "$S/scripts/e2e.py" <<'EOF'
    import json, os, subprocess, sys, time, urllib.request
    from pathlib import Path
    W = Path(sys.argv[1]); S = Path(sys.argv[2])
    repo = S / "run" / "host"; repo.mkdir()
    env = {k: v for k, v in os.environ.items() if not k.startswith("SDLC_") and k != "VIRTUAL_ENV"}
    def git(*a, cwd=repo): return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *a], cwd=cwd, check=True, capture_output=True, text=True).stdout
    git("init", "-q", "-b", "main")
    (repo / ".sdlc").mkdir()
    (repo / ".sdlc/config.toml").write_text('[commands]\ncheck = "sleep 25"\n')
    (repo / ".sdlc/factory.toml").write_text("[machine]\nslots = 1\n")
    (repo / ".gitignore").write_text(".claude/\n")
    git("add", "-A"); git("commit", "-qm", "init")
    names = ["001-reopen-drafts", "002-list-drafts"]
    trees = []
    for n in names:
        t = repo / ".claude/worktrees" / n
        git("worktree", "add", "-q", "-b", n, str(t))
        f = t / ".sdlc/work" / n; f.mkdir(parents=True)
        (f / "intent.md").write_text(f"---\nid: {n[:3]}\nslug: {n[4:]}\ntier: 1\nstage: build\ncreated: 2026-12-13\n---\n\n# {n[:3]} — x\n\n## Problem\n\nx\n")
        git("add", "-A", cwd=t); git("commit", "-qm", "intent", cwd=t)
        trees.append(t)
    def run(tool, *a): return ["uv", "run", "--quiet", "--script", str(W / tool), *a]
    fac = "plugins/factory/scripts/factory.py"
    def dump():
        st = subprocess.run(run("scripts/sdlc.py", "status"), cwd=repo, env=env, capture_output=True, text=True)
        print("--- status exit", st.returncode); print("\n".join(l for l in st.stdout.splitlines() if "queue" in l.lower() or "waited" in l)); print(st.stderr[-1500:])
        d = json.load(urllib.request.urlopen(url + "state.json"))
        print("--- state.machine", d["machine"]); print("--- state.gate_queue", d["gate_queue"])
        for c in d["changes"]: print("card", c["change"], c.get("machine_wait"))
    board = subprocess.Popen(run("scripts/sdlc.py", "board", "--port", "0"), cwd=repo, env=env, stdout=subprocess.PIPE, text=True)
    procs = []
    try:
        buf = ""
        while "}" not in buf: buf += board.stdout.readline()
        url = json.loads(buf)["url"]
        for n, t in zip(names, trees):
            procs.append(subprocess.Popen(run(fac, "check", n[:3]), cwd=t, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True))
            time.sleep(5)
        print("=== while one holds and one waits"); dump()
        shot = subprocess.run(["uv", "run", "--group", "dev", "python", str(S / "scripts" / "shot.py"), url], cwd=W, env=env, capture_output=True, text=True, timeout=60)
        print("--- page exit", shot.returncode); print(shot.stdout + shot.stderr[-1500:])
        for p in procs:
            o, e = p.communicate(timeout=120); print("check exit", p.returncode, "stderr:", e.strip())
        print("=== after"); dump()
        print("left in git dir:", sorted(x.name for x in (repo / ".git").glob("sdlc-factory*")))
        for n, t in zip(names, trees):
            f = t / ".sdlc/work" / n / "runs/machine-waits.jsonl"
            print(n, "rows:", f.read_text().strip() if f.exists() else None)
    finally:
        for p in procs:
            if p.poll() is None: p.kill()
        board.terminate(); board.wait(timeout=10)
    EOF
Exit: 0
Output:
    /tmp/b359land.cmDmDj

### Call 9

Command:
    python3 /tmp/b359land.cmDmDj/scripts/e2e.py "$PWD" /tmp/b359land.cmDmDj
Exit: 0
Output:
    strip: 1 of 1 slots in use (gate 1) · memory: no pressure at 2026-12-13T13:19:47Z
    gate queue: 1
    1. 002-list-drafts · gate (1 slot) · normal · 0 changes waiting on it · waited 7s · slots full
    card lines: ['waiting for the machine: place 1 · gate · 7s · slots full']
    page errors: []

    check exit 0 stderr:
    check exit 0 stderr: 002-list-drafts: waiting for a gate slot (1 of 1 in use)
    002-list-drafts: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    === after
    --- status exit 0


    --- state.machine {'slots': 1, 'used': 0, 'by_kind': {}, 'reading': {'pressure': False, 'at': '2026-12-13T13:20:12Z'}}
    --- state.gate_queue []
    card 001-reopen-drafts None
    card 002-list-drafts None
    left in git dir: ['sdlc-factory-gate-0.lock', 'sdlc-factory-machine-reading.json']
    001-reopen-drafts rows: None
    002-list-drafts rows: {"step": "check", "kind": "gate", "since": "2026-12-13T13:19:52Z", "until": "2026-12-13T13:20:12Z", "pool": 20.1, "memory": 0.0, "took": true}

### Call 10

Command:
    uv run --group dev pytest -q -n 1 tests/test_board.py::test_a_park_on_the_machine_reads_apart_from_a_host_park tests/test_board.py::test_reading_the_machine_writes_nothing tests/test_board.py::test_reading_the_machine_opens_no_slot_lock tests/test_archive.py::test_close_splits_the_machines_waits_from_the_branch tests/test_gate_queue.py::test_a_wait_that_cant_be_recorded_still_runs_its_step tests/test_gate_queue.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds tests/test_machine.py::test_each_heavy_step_records_its_wait tests/test_machine.py::test_an_expired_wait_is_recorded tests/test_retro.py::test_the_retro_counts_machine_waits_by_step_and_cause tests/test_retro.py::test_a_line_without_machine_fields_is_still_split
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..............                                                           [100%]
    14 passed in 15.23s

