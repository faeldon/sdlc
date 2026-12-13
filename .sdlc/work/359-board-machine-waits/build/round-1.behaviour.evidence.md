# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 844bfc4d-a4d6-4ab1-89e4-b2aacb0cfc42
Task: review

### Call 1

Command:
    git status --short && git log --oneline -8 && ls .sdlc/work/359-board-machine-waits .sdlc/work/359-board-machine-waits/* && echo $SDLC_CPUS
Exit: 0
Output:
    spec.md

    .sdlc/work/359-board-machine-waits/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

    .sdlc/work/359-board-machine-waits/runs:
    builder.sessions
    costs.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/359-board-machine-waits/.sdlc/work/359-board-machine-waits && cat intent.md spec.md decisions.md build/round-1.gate.md
Exit: 0
Output:
    Show on the board when and why a change is waiting for the machine, and keep it for the
    retrospective. While several changes build at once I want to watch contention as it happens. Since
    355, every heavy step (a gate, `check`, `precheck`, `accept`, an agent session) takes its weight of
    the base branch's `[machine] slots` through `machine_slots()` in `plugins/factory/scripts/factory.py`,
    and waits for memory when the machine reports pressure; but what the person can see of it is thin:

    - The board's gate-queue strip (`gateQueue()` in `scripts/board.html`, from `sdlc.gate_queue()`)
      lists each waiting step's kind, weight, level and wait, but a change's own card says nothing of
      it, and nothing says *why* it waits: its slots full, or its slots free and memory short (the
      `MemoryWaitExpired` path). That reason is only printed to the waiting step's own output.
    - Nothing shows the budget in use: how many of the slots are taken, by which kind of step, or the
      memory reading the last wait decided on.
    - A park on a host resource (`runs/parked.md`) and a wait for the machine look alike from the
      board, though one is the host's and the other the plugin's.
    - Only a gate records its slot wait (`Waited:` in `build/round-<N>.gate.md` and the hand gate's
      record). An agent session's, `precheck`'s and `accept`'s waits are lost, and none records its
      cause, so close's `ready_wait` and `idle` splits (`_ready_split()`, `_idle_split()` in
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/359-board-machine-waits/.sdlc/work/359-board-machine-waits && cat plan.md build/round-1.md notes.md; ls checks.md 2>/dev/null
Exit: 1
Output:
    Neither fix touches the change's code, and `plan.md` is unchanged. Ruff check and format are clean.

    ## Evidence

    $ uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named tests/test_suite_shape.py tests/test_machine.py -k "module_cache or fixture or records_its_wait or never_waited or expired_wait_is"
    $ uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_suite_shape.py
    $ uv run --group dev ruff check scripts plugins tests
    $ uv run --group dev ruff format --check scripts plugins tests
    # Notes

    - [ ] The hand gate (`sdlc.py`'s `_hand_slot()`) still takes slots with no hold and writes no
      cause into its ticket (D-default in the round's report), so the board's strip leaves its slots
      out of `used` and shows its wait as `cause unknown`. Giving it a hold and a cause would mean
      copies of `_take_hold()`/`_note_cause()` in core, pinned to the factory's.
    - [ ] `machine_slots()` writes `MACHINE_READING` on every memory read (every `SLOT_POLL` for a step
      behind the head with a slot of its own free), as R5 asks. If that write ever shows up as load,
      writing only when the reading changes or once per `MEMORY_POLL` would do the board as well.
    - [ ] A row of `runs/machine-waits.jsonl` keeps seconds per cause, not spans; close lays a row's
      span out as the slots' wait first, then memory's (`machine_spans()`). Recording each cause's own
      spans would make the splits exact where a wait alternates.

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/359-board-machine-waits && git diff plugins/factory/scripts scripts/sdlc.py scripts/board.py scripts/board.html scripts/factory_records.py
Exit: 0
Output:
    +    `cause`, why it waits (359 R1), is one of `TICKET_CAUSES` as written, else None: a cause
    +    never takes a ticket out of the queue."""
         try:
             data = json.loads(text)
         except ValueError:
    @@ -4848,7 +4852,9 @@ def read_ticket(text: str) -> dict | None:
             or not isinstance(data.get("since"), int | float)
         ):
             return None
    -    return {k: data[k] for k in ("change", "level", "dependents", "pid", "since", "kind", "weight")}
    +    fields = ("change", "level", "dependents", "pid", "since", "kind", "weight")
    +    cause = data.get("cause")
    +    return {**{k: data[k] for k in fields}, "cause": cause if cause in TICKET_CAUSES else None}


     def read_urgent(text: str) -> set[str]:
    @@ -4997,19 +5003,115 @@ def _take_ticket(
     def _drop_ticket(where: Path, token: <redacted>, fd: int | None) -> None:
    ...
    </persisted-output>

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/359-board-machine-waits && git diff scripts/closing.py scripts/metrics.py scripts/retro.py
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
    sed -n 1,140p tests/test_machine.py; grep -n "def _machine_at" -A50 scripts/sdlc.py | head -80; grep -n "NO_MEMORY_READING\|def memory_pressure\|SLOT_POLL =\|MEMORY_POLL =\|SLOT_WAIT =\|^def machine_share\|def step_weight" -A3 plugins/factory/scripts/factory.py; grep -n "def cmd_check" -A50 plugins/factory/scripts/factory.py; grep -n "\"board\"\|--port\|--no-open" scripts/sdlc.py | head -20
Exit: 0
Output:
    5677-            sys.stdout.flush()
    5678-            try:
    5679-                done = _run_check(root, command, catch, cpus)
    5680-            except subprocess.TimeoutExpired:
    5681-                print(f"{folder.name}: timed out after {GATE_TIMEOUT}s", file=sys.stderr,
    5682-                      flush=True)  # fmt: skip
    5683-                return 1
    5684-            except OSError as e:
    5685-                print(f"{folder.name}: didn't run: {e}", file=sys.stderr, flush=True)
    5686-                return 1
    5687-    except SlotWaitExpired as e:
    5688-        print(f"{folder.name}: {e}, so the check didn't run", file=sys.stderr, flush=True)
    5689-        return 1
    5690-    if catch:
    5691-        sys.stdout.write(done.stdout or "")
    5692-        sys.stdout.flush()
    5693-        sys.stderr.write(done.stderr or "")
    141:    "uninstall", "context", "unreleased", "release", "publish", "retro", "retro-commit", "board",
    8577:    "board",
    8579:    arg("--port", type=int, default=5170),

### Call 7

Command:
    sed -n 8570,8595p scripts/sdlc.py; grep -n "def cmd_board" -A50 scripts/sdlc.py; grep -n "def find_change" -A30 plugins/factory/scripts/factory.py; grep -n "playwright\|chromium" pyproject.toml tests/test_board_browser.py | head; python3 -c "import playwright" ; which chromium
Exit: 1
Output:
    1215-    each round's reviewers, arbiter, builder resume and the builder's fixes of a red gate. An
    1216-    upper bound to show before a person approves the cost, whatever depth the diff turns out to
    1217-    need. The docs reviewer is counted in every round, and with `[ui]` complete the UI reviewers
    1218-    too, since any round's diff can call them in."""
    1219-    ui = len(UI_REVIEWERS) if ui_complete(cfg.get("ui", {})) else 0
    1220-    return 2 + cfg["rounds"] * (len(cfg["reviewers"]) + ui + 1 + 2 + GATE_FIXES)
    tests/test_board_browser.py:21:INSTALL = "uv run --group dev playwright install --only-shell chromium"
    tests/test_board_browser.py:31:def test_no_plugin_script_names_playwright() -> None:
    tests/test_board_browser.py:35:    named = [p for p in scripts if re.search("playwright", p.read_text("utf-8"), re.IGNORECASE)]
    tests/test_board_browser.py:62:def chromium():
    tests/test_board_browser.py:64:        "playwright.sync_api", reason="playwright isn't installed: uv sync --group dev"
    tests/test_board_browser.py:66:    with sync_api.sync_playwright() as p:
    tests/test_board_browser.py:68:            browser = p.chromium.launch()
    tests/test_board_browser.py:92:def test_the_drawer_holds_focus_and_returns_it_to_its_card(board_url, chromium) -> None:
    tests/test_board_browser.py:94:    page = chromium.new_page()
    tests/test_board_browser.py:152:def test_a_stop_is_one_line_and_its_problems_fold(board_url, chromium) -> None:
    Traceback (most recent call last):
      File "<string>", line 1, in <module>
    ModuleNotFoundError: No module named 'playwright'
    chromium not found

### Call 8

Command:
    grep -n "^MACHINE_HELD\|def held_weight" -A6 plugins/factory/scripts/factory.py; env | grep -o '^SDLC[A-Z_]*\|^VIRTUAL_ENV'; grep -n "def cmd_board" -A40 scripts/board.py
Exit: 0
Output:
    1212-        url = f"http://{HOST}:{server.server_address[1]}/"  # port 0's is the one the OS picked
    1213-    except OSError:
    1214-        found = _board_on(port)
    1215-        if found is not None and found.get("board") == MARKER:
    1216-            if found.get("repo_id") == _repo_id(sdlc.main_root(root)):
    1217-                print(json.dumps({"url": url, "serving": "already"}, indent=2))
    1218-                return 0
    1219-            refusal = f"port {port} holds another repo's board: pass --port <N>"
    1220-        else:
    1221-            refusal = f"port {port} is in use by something other than a board: pass --port <N>"
    1222-        print(json.dumps({"refusals": [refusal]}, indent=2))
    1223-        return 1
    1224-    print(json.dumps({"url": url, "serving": True}, indent=2), flush=True)
    1225-    try:
    1226-        server.serve_forever()
    1227-    except KeyboardInterrupt:
    1228-        pass
    1229-    finally:
    1230-        server.server_close()
    1231-    return 0

### Call 9

Command:
    grep -n "LAND_TIMES\|land-times\|READY_WAITS\|ready-waits\|RESOLVE_RECORDS\|MACHINE_WAITS" plugins/factory/scripts/*.py scripts/sdlc.py scripts/closing.py scripts/factory_records.py; grep -rn "def _land_records\|def _records_only\|dirty\b" plugins/factory/scripts/landing.py | head -40
Exit: 0
Output:
    plugins/factory/scripts/factory.py:8729:RESOLVE_RECORDS = (
    plugins/factory/scripts/factory.py:8730:    COSTS, LAND_STEP, LAND_TIMES, Path("runs") / "builder.sessions",
    plugins/factory/scripts/factory.py:8731:    Path("runs") / "resolver.sessions", MACHINE_WAITS,
    plugins/factory/scripts/landing.py:1442:    (355), adding the run's `since` and `until` to `runs/ready-waits.jsonl`
    plugins/factory/scripts/landing.py:1443:    (`factory.READY_WAITS`, the `checks` cause close splits `ready_wait` by). Otherwise run
    plugins/factory/scripts/landing.py:1497:    (folder / factory.READY_WAITS).parent.mkdir(parents=True, exist_ok=True)
    plugins/factory/scripts/landing.py:1498:    with (folder / factory.READY_WAITS).open("a", encoding="utf-8", newline="\n") as f:
    plugins/factory/scripts/landing.py:3880:    (`RESOLVE_RECORDS`), and continues, so the rebased commit holds them and the worktree is
    plugins/factory/scripts/landing.py:4044:    own = (*factory.RESOLVE_RECORDS, marker.relative_to(folder), report, record,
    scripts/closing.py:333:        times = sdlc._git(main, "show", f"{branch}:{folder}/{records.LAND_TIMES.as_posix()}")
    scripts/closing.py:408:        "checks": records.ready_waits(show(records.READY_WAITS)).get("checks", []),
    scripts/closing.py:411:        **records.machine_spans(records.machine_waits(show(records.MACHINE_WAITS))),
    plugins/factory/scripts/landing.py:1959:def _dirty(root: Path) -> list[str] | None:
    plugins/factory/scripts/landing.py:2037:    dirty outside the change's folder is not the landing's, and is refused, but the paths `also`
    plugins/factory/scripts/landing.py:2039:    dirty = _dirty(root)
    plugins/factory/scripts/landing.py:2040:    if dirty is None:
    plugins/factory/scripts/landing.py:2043:    stray = [p for p in dirty if not p.startswith(rel) and p not in also]
    plugins/factory/scripts/landing.py:2046:    if dirty:
    plugins/factory/scripts/landing.py:2704:    _amend_record(tree, folder)  # dirty records into the stacked commit, so the reset is clean
    plugins/factory/scripts/landing.py:3862:    tip, its dirty records amended in first, a landing round opened when it moves: `current`

### Call 10

Command:
    sed -n 1959,2075p plugins/factory/scripts/landing.py; grep -n "def _amend_record" -A35 plugins/factory/scripts/landing.py; sed -n 2685,2715p plugins/factory/scripts/landing.py
Exit: 0
Output:
        """A change's branch back at its pre-train commit, `git reset --keep`, its records from the
        train's attempt (the gate files, its landing round, its steps) checked out into its folder
        for the caller to record over and amend in: the undo, and why it couldn't."""
        if factory._rebasing(tree):
            factory._git(tree, "rebase", "--abort")
        head = factory._git(tree, "rev-parse", "HEAD") or ""
        if not mine.get("pre") or head == mine["pre"]:
            return None, None
        _amend_record(tree, folder)  # dirty records into the stacked commit, so the reset is clean
        kept = factory._git(tree, "rev-parse", "HEAD") or head
        done = _git_run(tree, ["reset", "-q", "--keep", mine["pre"]])
        if done.returncode:
            return None, f"git reset --keep {mine['pre'][:12]} refused: {done.stderr.strip()[-300:]}"
        factory._git(tree, "checkout", "-q", kept, "--", folder.relative_to(tree).as_posix())
        marker = folder / "runs" / "land-resolved"
        if marker.is_file():
            first = marker.read_text(encoding="utf-8").splitlines()[:1]
            if first == [f"land-{factory.land_round(folder)}"]:
                marker.unlink()  # the resolution it names went with the stacked commit
        return f"git reset --keep {kept}", None

### Call 11

Command:
    S=$(mktemp -d /tmp/b359.XXXXXX); echo $S; cat > $S/e2e.py <<'EOF'
    import json, os, subprocess, sys, time, urllib.request, tempfile
    from pathlib import Path
    W = Path(sys.argv[1]); S = Path(sys.argv[2])
    repo = S / "host"; repo.mkdir()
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
    def run(tool, *a, cwd=repo):
        return ["uv", "run", "--quiet", "--script", str(W / tool), *a]
    fac = "plugins/factory/scripts/factory.py"
    def dump():
        st = subprocess.run(run("scripts/sdlc.py", "status"), cwd=repo, env=env, capture_output=True, text=True)
        print("--- status (exit %s)" % st.returncode); print("\n".join(l for l in st.stdout.splitlines() if "queue" in l.lower() or "slots" in l or "waited" in l)); print(st.stderr[-1500:])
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
        shot = subprocess.run(["uv", "run", "--group", "dev", "python", str(S / "shot.py"), url], cwd=W, env=env, capture_output=True, text=True, timeout=60)
        print("--- page\n" + shot.stdout + shot.stderr[-1500:])
        for p in procs:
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
    EOF
    cat > $S/shot.py <<'EOF'
    import sys
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(sys.argv[1]); pg.wait_for_selector(".queue-strip", timeout=15000)
        print("strip:", pg.inner_text(".queue-strip"))
        print("card lines:", pg.locator(".machine-wait").all_inner_texts())
        print("page errors:", errs); b.close()
    EOF
    echo ok
Exit: 0
Output:
    /tmp/b359.VFqD7x
    ok

### Call 12

Command:
    python3 "$S/e2e.py" "$PWD" "$S"
Exit: 2
Output:
    python3: can't open file '/e2e.py': [Errno 2] No such file or directory

### Call 13

Command:
    python3 /tmp/b359.VFqD7x/e2e.py "$PWD" /tmp/b359.VFqD7x
Exit: 0
Output:
    ║                                                            ║
    ║     playwright install                                     ║
    ║                                                            ║
    ║ <3 Playwright Team                                         ║
    ╚════════════════════════════════════════════════════════════╝

    check exit 0 stderr:
    check exit 0 stderr: 002-list-drafts: waiting for a gate slot (1 of 1 in use)
    002-list-drafts: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    === after
    --- status (exit 0)


    --- state.machine {'slots': 1, 'used': 0, 'by_kind': {}, 'reading': {'pressure': False, 'at': '2026-12-13T11:58:14Z'}}
    --- state.gate_queue []
    card 001-reopen-drafts None
    card 002-list-drafts None
    left in git dir: ['sdlc-factory-gate-0.lock', 'sdlc-factory-machine-reading.json']
    001-reopen-drafts rows: None
    002-list-drafts rows: {"step": "check", "kind": "gate", "since": "2026-12-13T11:57:54Z", "until": "2026-12-13T11:58:14Z", "pool": 20.1, "memory": 0.0, "took": true}

### Call 14

Command:
    ls -d "/Applications/Google Chrome.app" ~/<dir>/Caches/ms-playwright/* 2>&1
Exit: 0
Output:
    /Applications/Google Chrome.app
    <home>/Library/Caches/ms-playwright/chromium_headless_shell-1259
    <home>/Library/Caches/ms-playwright/chromium-1259
    <home>/Library/Caches/ms-playwright/ffmpeg-1013

### Call 15

Command:
    S=$(mktemp -d /tmp/b359b.XXXXXX); echo $S; cp /tmp/b359.VFqD7x/e2e.py $S/; sed 's/p.chromium.launch()/p.chromium.launch(channel="chrome")/' /tmp/b359.VFqD7x/shot.py > $S/shot.py; sed -i '' 's|    print("page errors:", errs); b.close()|    pg.screenshot(path=sys.argv[0].replace("shot.py", "board.png"), full_page=True); print("page errors:", errs); b.close()|' $S/shot.py
Exit: 0
Output:
    /tmp/b359b.YSd59b

### Call 16

Command:
    python3 /tmp/b359b.YSd59b/e2e.py "$PWD" /tmp/b359b.YSd59b
Exit: 0
Output:
    strip: 1 of 1 slots in use (gate 1) · memory: no pressure at 2026-12-13T11:58:48Z
    gate queue: 1
    1. 002-list-drafts · gate (1 slot) · normal · 0 changes waiting on it · waited 7s · slots full
    card lines: ['waiting for the machine: place 1 · gate · 7s · slots full']
    page errors: []

    check exit 0 stderr:
    check exit 0 stderr: 002-list-drafts: waiting for a gate slot (1 of 1 in use)
    002-list-drafts: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    === after
    --- status (exit 0)


    --- state.machine {'slots': 1, 'used': 0, 'by_kind': {}, 'reading': {'pressure': False, 'at': '2026-12-13T11:59:13Z'}}
    --- state.gate_queue []
    card 001-reopen-drafts None
    card 002-list-drafts None
    left in git dir: ['sdlc-factory-gate-0.lock', 'sdlc-factory-machine-reading.json']
    001-reopen-drafts rows: None
    002-list-drafts rows: {"step": "check", "kind": "gate", "since": "2026-12-13T11:58:53Z", "until": "2026-12-13T11:59:13Z", "pool": 20.1, "memory": 0.0, "took": true}

### Call 17

Command:
    sed -n 5340,5400p plugins/factory/scripts/factory.py
Exit: 0
Output:
                        short_said = True
                    if time.monotonic() - start >= SLOT_WAIT:
                        charge(None)
                        row(False)
                        raise MemoryWaitExpired(round(time.monotonic() - start, 1))
                    time.sleep(MEMORY_POLL)
                    continue
                if taken is None:
                    charge("slots")
                    if not said:
                        print(f"{change}: waiting for {what} ({_use_text(kind, free, slots, jobs)})",
                              file=sys.stderr, flush=True)  # fmt: skip
                        said = True
                    if (place, queue[place]["effective"]) != told:
                        told = (place, queue[place]["effective"])
                        waited = time.monotonic() - start
                        line = _place_line(change, place, queue[place], waited, what)
                        print(line, file=sys.stderr, flush=True)
                    if time.monotonic() - start >= SLOT_WAIT:
                        charge(None)

### Call 18

Command:
    uv run --group dev pytest -q -n 1 tests/test_metrics.py::test_machine_waits_split_ready_wait_and_idle tests/test_metrics.py::test_the_causes_still_add_up_with_machine_waits tests/test_metrics.py::test_a_wait_recorded_twice_counts_once tests/test_retro.py::test_the_retro_counts_machine_waits_by_step_and_cause tests/test_retro.py::test_a_line_without_machine_fields_is_still_split tests/test_board.py::test_a_park_on_the_machine_reads_apart_from_a_host_park tests/test_board.py::test_reading_the_machine_writes_nothing tests/test_gate_queue.py::test_a_waiting_ticket_names_its_cause tests/test_gate_queue.py::test_a_wait_that_cant_be_recorded_still_runs_its_step tests/test_machine.py::test_each_heavy_step_records_its_wait
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 43.27s

### Call 19

Command:
    pgrep -fl "sdlc.py board --port 0"; git -C <path-to-clone>/.claude/worktrees/359-board-machine-waits status --short | grep -v '^ M'; grep -n "Writes$\|Writes nothing and proves\|nothing to the script\|check.*writes nothing" plugins/factory/README.md plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    ?? .sdlc/work/359-board-machine-waits/
    plugins/factory/scripts/factory.py:77:`check`, an agent's full run of the same command, which writes nothing; `sdlc.py gate`,
    plugins/factory/scripts/factory.py:1435:    round whose build left the docs, makes the run full before any reviewer has read it. Writes
    plugins/factory/scripts/factory.py:5647:    the command's: an agent's full run of the suite, waiting its turn with the gates. Writes
    plugins/factory/scripts/factory.py:5648:    nothing and proves nothing to the script: the gate's record stays the one proof of a build.
    plugins/factory/scripts/factory.py:6044:    decision said so: refused unless `verdicts` names `upgrade`. Writes

