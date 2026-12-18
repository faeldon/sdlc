# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f5eb3ef1-aa97-4177-b7da-d86127ff3f13
Task: build

### Call 1

Command:
    ls .sdlc/work/450-board-redesign/ && cat .sdlc/work/450-board-redesign/intent.md .sdlc/work/450-board-redesign/spec.md && git status --short && git log --oneline -3
Exit: 75
Output:
    450-board-redesign: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 2

Command:
    ls -la .sdlc/work/450-board-redesign/ .sdlc/reports/design/board-redesign/ 2>&1; git status --short; git log --oneline -3; wc -l scripts/board.html scripts/board.py scripts/factory_records.py tests/test_board.py tests/test_board_browser.py; echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
    .sdlc/work/450-board-redesign/:
    total 88
    drwxr-xr-x@ 6 jafaeldon  staff    192 Dec 18 20:19 .
    drwxr-xr-x@ 4 jafaeldon  staff    128 Dec 18 20:19 ..
    -rw-r--r--@ 1 jafaeldon  staff  10345 Dec 18 20:20 intent.md
    -rw-r--r--@ 1 jafaeldon  staff   1311 Dec 18 20:19 plan.md
    drwxr-xr-x@ 8 jafaeldon  staff    256 Dec 18 20:25 runs
    -rw-r--r--@ 1 jafaeldon  staff  26225 Dec 18 20:19 spec.md
    ?? .sdlc/work/450-board-redesign/
    324a348e File 2026-12-18-19
    4689c952 File 2026-12-18-18
    c434d591 File 2026-12-18-17
        1016 scripts/board.html
        1286 scripts/board.py
        2641 scripts/factory_records.py
        4796 tests/test_board.py
         330 tests/test_board_browser.py
       10069 total
    SDLC_CPUS=1

### Call 3

Command:
    cat .sdlc/work/450-board-redesign/plan.md; ls -la .sdlc/work/450-board-redesign/runs; cat .sdlc/work/450-board-redesign/runs/*.md 2>/dev/null | head -50
Exit: 0
Output:
       - `decisions.md`: `<n> open` while any open line is left (pending, assumed, look or finding). Otherwise no note.
       - A gate or acceptance record (`build/round-<n>.gate.md`, `build/land-<n>.gate.md`, `build/gate.md`, `build/land-accept.md`): its attempts' verdicts joined by `→` (`FAIL→PASS`), with the tone of the last attempt. This applies only while
       - `notes.md`: `<n> undone`, from the card's `undone`.
       - `findings.md`: its count by disposition, from what the card already read.
       - Any other file gets no entry.

       The run-record notes come from a new `factory_records.file_notes()`, which reuses the module's own parsers (`opening()`, `VERDICT_RE`, `CHANGE_RE`, `KEPT_RE`, `DROPPED_RE`, `DECISION_RE`, `gate_attempts()`, `reading()`). The notes for `n
    3. R3. `register()` gives each nit row `group: "ready"`, as `status` counts nits under `READY_RULES`. It changes no other field and leaves the rows in `next_up()`'s order. Check: a `tests/test_board.py` test asserts that the rows' ids, in o
    4. R4. A factory card whose `findings` is a list renders as `<n> open finding(s)`. A card built by hand keeps `findings <n> <disposition>, …`. Neither ever prints `[object Object]`. Check: a `tests/test_board.py` node test runs the page's `
    5. R5. **Header**, in order:
       - The Seeds button (`#seeds`, still a `type="button"` in `<header>`) is first. It shows `Seeds` and its count, and its accessible name is `<n> open seed(s)`.
       - Next is the repo name, small, above `#totals`, which reads `<n> open · base <trunk>`, or `<n> open` with no trunk. Then the live dot and `#status`.
       - On the right, a link per state in the order Needs you, Stalled, Planned, Designing, Building, Ready, Landing. Each shows the label and the count of cards in that column (seed drafts count under Designing, as the column does) and goes t
       - Then the collapse-all switch and the theme switch.
       - The state links are built from `COLUMNS`, never from a new `{ key: "…", label:` literal, and none takes a column key as a bare class.

       Check: a `tests/test_board_browser.py` test reads the header's children in order, each state link's text and `href`, and the Seeds button's accessible name (`4 open seeds` on the fixture). The existing source tests on `COLUMNS` (`tests/t
    6. R6. **Attention band and flow.** At every width, `#board` holds, in DOM order:
       - the band: `section.col.needs-you`, then `section.col.stalled`, side by side on a desktop and stacked when narrow;
       - a divider reading `Workflow · <n> in flow`, where `<n>` counts the cards and seed drafts in the five flow columns;

### Call 4

Command:
    grep -n "^def \|^    def \|^[A-Z_]* = " scripts/board.py | head -120
Exit: 0
Output:
    624:def _progress(
    717:def _spec_progress(entry: dict, folder: Path, now: float) -> dict | None:
    748:def _mend_progress(entry: dict, mend: dict, now: float) -> dict:
    772:def _land_progress(
    823:def typical_times(home: Path, trunk: str | None) -> dict:
    853:def history_samples(home: Path, trunk: str) -> dict[tuple[str, int], dict[str, list[float]]]:
    891:def step_samples(
    942:def next_action(entry: dict) -> str:
    1091:def file_at(root: Path, change: str, rel: str) -> Path | None:
    1109:def route(root: Path, path: str, notice: str | None = None) -> tuple[int, bytes, str]:
    1131:_FRESH = itertools.count()
    1134:def _signature() -> tuple | None:
    1143:def _load_pair():
    1164:    def __init__(self, name: str, error: Exception) -> None:
    1177:    def __init__(self) -> None:
    1181:    def current(self) -> tuple:
    1200:def _handler(root: Path, port: int) -> type[BaseHTTPRequestHandler]:
    1240:def serve(root: Path, port: int) -> ThreadingHTTPServer:
    1249:def _board_on(port: int) -> dict | None:
    1260:def cmd_board(root: Path, port: int) -> int:

### Call 5

Command:
    grep -n "^def \|^[A-Z_]* = \|^[A-Z_]*: " scripts/factory_records.py | head -250
Exit: 0
Output:
    2144:def slot_range(kind: str, slots: int, gate_jobs: int) -> range:
    2151:def slot_pick(
    2169:def take_plan(
    2188:def read_urgent(text: str) -> set[str]:
    2198:def queue_order(tickets: list[dict], urgent: set[str], now: float) -> list[dict]:
    2226:HOLD_NAME = "sdlc-factory-gate-hold-{}.json"
    2227:HOLD_LOCK = "sdlc-factory-gate-hold-{}.lock"
    2228:HOLD_GLOB = "sdlc-factory-gate-hold-*.json"
    2229:MACHINE_READING = "sdlc-factory-machine-reading.json"
    2230:MACHINE_WAITS = Path("runs") / "machine-waits.jsonl"
    2231:MACHINE_USE = Path("runs") / "machine-use.jsonl"
    2233:ADMISSIONS = ("fit", "weight")
    2234:SLOT_BUSY = {"resource": "gate slot", "holder": "another gate", "until": None}
    2235:MEMORY_BUSY = {"resource": "memory", "holder": "other processes", "until": None}
    2238:WAIT_CAUSES = ("pool", "memory", "unknown")
    2241:def _whole(value: object) -> bool:
    2245:def read_hold(text: str) -> dict | None:
    2282:def read_reading(text: str) -> dict | None:
    2297:RULES_MATCH_CONFIRMED = (2, 1, 346)
    2298:CLAUDE_SEEN = "sdlc-factory-claude-seen.json"

### Call 6

Command:
    sed -n 265,290p scripts/factory_records.py; sed -n 625,640p scripts/factory_records.py; sed -n 730,1010p scripts/factory_records.py
Exit: 0
Output:
            "assumed": assumed, "cost": cost(folder), "reconsider": read["reconsider"],
            "ledger_lines": ledger_lines, "reasons": read["reasons"], "looks": read["looks"],
            "accept": accept_verdict(folder), "specifying": read["specifying"],
            "findings": read["findings"],
        }  # fmt: skip


    def accept_verdict(folder: Path) -> str | None:
        """The verdict of the last attempt in the landing's acceptance record (`LAND_ACCEPT`), `PASS`
        or `FAIL`; None before one ran, or when its last attempt has no verdict line."""
        try:
            attempts = gate_attempts(folder / LAND_ACCEPT)
        except OSError:
            return None
        return attempts[-1]["verdict"] if attempts else None


    def reviewed(folder: Path, n: int) -> int:
        """How many replies in `reviews/round-<n>/` hold a verdict `opening()` reads, `verified.md`
        aside."""

### Call 7

Command:
    sed -n 1547,1580p scripts/factory_records.py; sed -n 1725,1745p scripts/factory_records.py; sed -n 1840,1960p scripts/factory_records.py
Exit: 0
Output:
                attempts[-1]["scope"] = m.group(1)
            elif attempts and TAIL_RE.match(line):
                in_tail = True
            elif attempts and (m := ATTEMPT_VERDICT_RE.match(line)):
                attempts[-1]["verdict"] = m.group(1)
            elif attempts and (m := BUILD_RE.match(line)):
                attempts[-1]["build"] = m.group(1)
            elif attempts and line.startswith("Exit: "):
                attempts[-1]["exit"] = line[len("Exit: ") :].strip()
            elif attempts and (m := SECONDS_RE.match(line)):
                attempts[-1]["seconds"] = float(m.group(1))
            elif attempts and (m := WAITED_RE.match(line)):
                attempts[-1]["waited"] = float(m.group(1))
        return attempts


    def _login() -> str | None:
        """The login name, as pytest names its temp folder by it; None when the platform can't say.
        A copy of `factory.py`'s `_login()`."""
        try:

### Call 8

Command:
    grep -n "_lead_marks" -A50 scripts/closing.py | head -80
Exit: 0
Output:
    472-        if factory and events and ready is not None and "ready_wait" in parts:
    473-            split = _ready_split(main, branch, folder, events, ready, landing or closed, closed)
    474-        # 343 R4: `idle` by cause, only from the run's own times, with events for the person's.
    475-        idle, word = None, None
    476-        if factory and events and source == "runs" and "idle" in parts:
    477-            try:
    478-                # `lead_time()` starts the clock at `opened` when the first run began before it.
    479-                start = max(first, opened)
    480-                idle = _idle_split(main, branch, folder, events, start, ready, intervals)
    481-            except Exception as e:
    482-                if errors is not None:
    483-                    errors.append(f"lead: {type(e).__name__}: {str(e)[:200]}")
    484-                word = "idle_split=failed"
    485-        return sdlc.metrics.lead_trailer(parts, source, split, idle), word
    486-    except Exception as e:
    487-        if errors is not None:
    488-            errors.append(f"lead: {type(e).__name__}: {str(e)[:200]}")
    489-        return None, "lead=failed"
    490-
    491-

### Call 9

Command:
    grep -n "board.html\|PAGE\b\|def test_" tests/test_board.py | grep -n "" | awk 'length < 300' | head -400 | grep -B1 -A0 "board.html\|PAGE" | head -150
Exit: 0
Output:
    169:3828:    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    --
    175:3974:def test_the_page_says_shipping_only_from_the_marker() -> None:
    176:3977:    html = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    --
    185:4221:def test_the_band_shows_only_from_state_autopilot() -> None:
    186:4224:    html = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    187:4238:def test_a_card_autopilot_opened_carries_its_mark(repo) -> None:
    188:4250:    html = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    --
    194:4467:def test_the_seeds_view_and_seed_cards_are_built_from_the_state() -> None:
    195:4471:    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    --
    198:4549:def test_the_board_shows_the_gate_queue(repo) -> None:
    199:4574:    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    200:4581:def test_the_board_strip_names_each_kind(repo) -> None:
    201:4597:    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    --
    209:4767:def test_the_state_lists_the_persons_open_instructions(repo: Path) -> None:
    210:4792:    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")

### Call 10

Command:
    grep -n "board.html" tests/test_board.py | wc -l; grep -n "^def _\|^_[A-Z_]* = \|^[A-Z_]* = " tests/test_board.py | head -60
Exit: 0
Output:
    2282:_FAKE_DOM = r"""
    2302:def _render_markdown(text: str, base: str, files: list[str]) -> list:
    2328:def _nodes(tree, tag: str | None = None) -> list[dict]:
    2338:def _text(tree) -> str:
    2350:MARKDOWN = """\
    2525:def _landing_at(
    2547:LANDS = {
    2567:LABELS = {"resolve": ("rebase", "resolving"), "fix": ("rebase", "fixing"),
    2571:STOPS = ("eject",)
    2699:def _run_lock_path(root: Path) -> Path:
    2705:def _hold_run_lock(root: Path) -> int:
    2712:def _let_go(fd: int) -> None:
    2717:def _in_train(root: Path, step: str, k: int, name: str, after: str | None = None) -> Path:
    2798:IDLE_NEXT = "the landing loop isn't running: /sdlc-factory:land 030 takes it from its last step"
    2995:_DRAWER_RUN = r"""
    3020:def _drawer(files: dict[str, str], steps: list[tuple[str, str]]) -> dict:
    3073:GATE_WHY = "- ESCALATED: gate: tests/test_nothing_local.py fails on the behaviour record\n"
    3074:LOOK_WHY = "- ESCALATED: look: the drafts page reads oddly at phone width\n"
    3134:def _factory_at_state(root: Path, state: str, name: str | None = None) -> str:
    3149:def _hand_at_state(root: Path, state: str, name: str | None = None) -> str:

### Call 11

Command:
    sed -n 1340,1402p tests/test_board.py; sed -n 1876,1970p tests/test_board.py; sed -n 2180,2345p tests/test_board.py
Exit: 0
Output:
        )
        return json.loads(out.stdout)


    def _nodes(tree, tag: str | None = None) -> list[dict]:
        found = []
        for n in tree if isinstance(tree, list) else [tree]:
            if isinstance(n, dict):
                if tag is None or n["tag"] == tag:
                    found.append(n)
                found += _nodes(n["kids"], tag)
        return found


    def _text(tree) -> str:
        if isinstance(tree, str):
            return tree
        if isinstance(tree, list):
            return "".join(_text(n) for n in tree)
        return _text(tree["kids"])

### Call 12

Command:
    sed -n 2990,3075p tests/test_board.py; sed -n 3205,3220p tests/test_board.py; sed -n 4460,4620p tests/test_board.py
Exit: 0
Output:
    # ---------------------------------------------------------------- 359: waits for the machine


    def _pool_of(root: Path, slots: int) -> dict:
        """The base branch's `[machine] slots`, committed, and the factory's machine for it."""
        _write(root / ".sdlc" / "factory.toml", f"[machine]\nslots = {slots}\n")
        _git(root, "add", ".sdlc/factory.toml")
        _git(root, "commit", "-q", "-m", "the pool")
        return factory.machine_of(slots)


    def test_the_band_shows_the_slots_in_use_by_kind(repo) -> None:
        """359 R7: `machine` in the board's state is the base branch's pool, the slots live holds
        take, in total and by kind of step, and the last memory reading."""
        machine = _pool_of(repo, 10)
        assert board.state(repo)["machine"]["used"] == 0
        with (
            factory.machine_slots(repo, machine, "003-draft-export", "gate", step="gate"),
            factory.machine_slots(repo, machine, "001-reopen-drafts", "agent", step="agent"),

### Call 13

Command:
    sed -n 4620,4796p tests/test_board.py
Exit: 0
Output:
                    "words": f"words {ident}", "names": ["002"], "until": until,
                    "points": []}  # fmt: skip

        rows = [line("S1", "said"), line("S2", "said"), line("S3", "lands:290"),
                line("S4", "lands:003"),
                {"kind": "close", "id": "S2", "at": "2026-12-18T02:00:00Z", "by": "person",
                 "why": "said"}]  # fmt: skip
        ledger = repo / ".git" / "sdlc-factory-supervisor.jsonl"
        ledger.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
        before = ledger.read_bytes()
        st = board.state(repo)
        assert [(i["id"], i["stale"]) for i in st["instructions"]] == [("S1", False), ("S4", False)]
        assert st["instructions"][0]["words"] == "words S1"
        assert ledger.read_bytes() == before
        assert not (repo / ".git" / "sdlc-factory-supervisor.lock").exists()
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        band = page.split("function instructionsBand", 1)[1].split("\n}\n", 1)[0]
        assert "h(" in band and "innerHTML" not in band
        ledger.unlink()
        assert board.state(repo)["instructions"] == []

### Call 14

Command:
    ls tests/fixtures/board/ tests/fixtures/board/changes/; cat tests/fixtures/board/build.sh | head -120; which node; ls ~/<dir>/Caches/ms-playwright 2>/dev/null
Exit: 0
Output:
      cp -R "${src%/}" "$tree/.sdlc/work/$name"
      step="$tree/.sdlc/work/$name/runs/step.md"
      if [ -f "$step" ]; then
        sed "s/^SINCE: @NOW@\$/SINCE: $(date -u +%Y-%m-%dT%H:%M:%SZ)/" "$step" > "$step.new"
        mv "$step.new" "$step"
      fi
      verdict=$(sed -n "s/^$name //p" "$changes/gates")
      if [ "$verdict" = fail ]; then
        printf 'red\n' > "$tree/RED"
      fi
      g -C "$tree" add -A
      g -C "$tree" commit -q -m "$name"
      if [ -n "$verdict" ]; then
        (cd "$tree" && uv run --quiet --script "$sdlc" gate "$name" > /dev/null) || true
      fi
    done
    <home>/.nvm/versions/node/v20.0.0/bin/node
    chromium_headless_shell-1259
    chromium-1259
    ffmpeg-1013

### Call 15

Command:
    cd tests/fixtures/board/changes && for d in [0-9]*; do echo "== $d: $(grep -h '^stage:\|^tier:\|^depends_on:' $d/intent.md | tr '\n' ' ')"; find $d -type f | grep -v intent.md | sort | tr '\n' ' '; echo; done; cat gates inbox.md
Exit: 0
Output:
    What happens: the title is blank after a save.
    Severity: high
    Priority: high
    Theme: drafts
    Issue: #12

    ## [2026-11-03-1] [idea] Document reopening a draft

    Why it's worth doing: nobody finds the button.
    Theme: docs
    After: "Reopen saved drafts"

    ## [2026-11-04-1] [nit] Name the draft helper for what it does

    Theme: drafts
    Paths: `scripts/drafts.py`
    Cost: S
    Value: low
    Raised by: 003-draft-export (correctness)

### Call 16

Command:
    cd <path-to-clone>/.claude/worktrees/450-board-redesign && grep -n "^def stalled_of\|^def _stall_reading\|^def waiting_on\|^def column\|^def run_mode" scripts/sdlc.py
Exit: 0
Output:
    4334:def _stall_reading(home: Path):
    7513:def run_mode(folder: Path) -> str:
    7520:def stalled_of(rec: dict) -> dict | None:
    7546:def waiting_on(rec: dict, open_changes: list[str]) -> list[str]:
    7606:def column(entry: dict) -> str:

### Call 17

Command:
    sed -n 4334,4380p scripts/sdlc.py; sed -n 7513,7660p scripts/sdlc.py
Exit: 0
Output:
        build as it stands (`sdlc.py gate`'s record, current), and never while that record is current
        and red; `build` once the change touches a path outside the change folders and the plugin's
        own state, in its branch's commits or, in a worktree of its own, its uncommitted edits. None
        when neither says more, and always for a factory run, whose stage line the factory moves
        itself."""
        stage = entry["stage"]
        # A Tier 2 at `plan` has no spec yet: what it touches isn't its build.
        moving = ("plan", "design", "build") if entry["tier"] == 1 else ("design", "build")
        if entry["mode"] != "manual" or stage not in moving:
            return None
        gate = entry.get("gate") or {}
        red = gate.get("current") and gate.get("verdict") == "FAIL"
        green = gate.get("current") and gate.get("verdict") == "PASS"
        if not red and ((folder / "findings.md").is_file() or green):
            return "ready"
        if stage == "build":
            return None
        own = (f"{work_rel(home)}/", *(f".sdlc/{name}" for name in STATE_FILES))
        paths = touched_paths(entry, folder, home, trunk)
        return "build" if any(not p.startswith(own) for p in paths) else None

### Call 18

Command:
    sed -n 487,515p scripts/factory_records.py; sed -n 367,397p scripts/factory_records.py; grep -n "def owed_text\|def _owe\b\|OWED_RE\b" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
        """What an unspent hold approves (303 R9): `build` or `spec`, from its `APPROVES:` line, or
        None for a plain hold, one with no `HELD:` line, or one `hold --release` spent. A copy of
        `factory.py`'s, pinned. Never raises."""
        try:
            text = (folder / HELD).read_text(encoding="utf-8", errors="replace")
        except OSError:
            return None
        lines = text.splitlines()
        if not any(HELD_RE.match(x) for x in lines) or any(RELEASED_RE.match(x) for x in lines):
            return None
        return next((m.group(1) for m in map(APPROVES_RE.match, lines) if m), None)


    # ---------------------------------------------------------------- the supervisor ledger (434)
    #
    # The person's instructions about the factory's queue, append-only JSON lines in the git common
    # dir: `status` and the board read the open ones. Copies of `factory.py`'s, pinned.
    4150:def owed_text(out: dict, owed: str, by: str, at: str) -> str:
    4168:    owed, at, rnd = field(OWED_RE), field(OWED_AT_RE), field(ROUND_RE)
    8089:OWED_RE = re.compile(r"^OWED: (supervisor|person|wait)\s*$")

### Call 19

Command:
    sed -n 4150,4166p plugins/factory/scripts/factory.py; grep -n "^def gate_path\|^def land_gate_path\|^HAND_GATE\|^LAND_ACCEPT" plugins/factory/scripts/factory.py
Exit: 0
Output:
        """`runs/owed.md`'s text for one reading (R2)."""
        step = "mend" if out["next"] == "stop" and out.get("way") == "mend" else out["next"]
        rnd = "" if out.get("round") is None else str(out["round"])
        lines = [f"NEXT: {step}", f"ROUND: {rnd}", f"OWED: {owed}", f"BY: {by}", f"AT: {at}"]
        return "\n".join(line.rstrip() for line in lines) + "\n"


    def read_owed(text: str) -> dict | None:
        """`runs/owed.md`'s fields, or None unless it opens with `NEXT:` and holds `OWED:` and `AT:`.
        `sdlc`'s `factory_records.py` keeps a copy, pinned."""
        lines = text.splitlines()
        step = NEXT_RE.match(lines[0]) if lines else None

        def field(regex: re.Pattern) -> str | None:
            found = [m.group(1) for m in map(regex.match, lines) if m]
            return found[0] if found else None
    4738:def gate_path(folder: Path, n: int) -> Path:
    4752:def land_gate_path(folder: Path, n: int) -> Path:
    5205:HAND_GATE = Path("build") / "gate.md"
    7955:LAND_ACCEPT = Path("build") / "land-accept.md"

### Call 20

Command:
    sed -n 4738,4760p plugins/factory/scripts/factory.py; grep -n "def test_no_factory_record_is_named_outside_its_reader" -A45 tests/test_modules.py
Exit: 0
Output:
    1623-    tree = ast.parse(source)
    1624-    hits = [
    1625-        f"line {node.lineno}: {node.value!r}"
    1626-        for node in _strings(tree)
    1627-        if not any(ch.isspace() for ch in node.value)
    1628-        and any(name in node.value for name in SEED_NAMES)
    1629-    ]
    1630-    hits += [
    1631-        f"line {node.lineno}: / {node.right.value!r}"
    1632-        for node in ast.walk(tree)
    1633-        if isinstance(node, ast.BinOp)
    1634-        and isinstance(node.op, ast.Div)
    1635-        and isinstance(node.right, ast.Constant)
    1636-        and node.right.value in SEED_PARTS
    1637-    ]
    1638-    return hits
    1639-
    1640-
    1641-def test_no_seed_folder_is_named_outside_its_reader() -> None:
    1642-    """287 R7: no core script but the module spells a seed folder's names; the checker is shown

### Call 21

Command:
    grep -n "def _names_a_record" -B15 -A25 tests/test_modules.py | head -70
Exit: 0
Output:
    1520-        if not any(ch.isspace() for ch in node.value)
    1521-        and any(name in node.value for name in RECORD_FILES)
    1522-    ]
    1523-
    1524-
    1525-def test_factory_records_is_pure_and_loaded_once() -> None:
    1526-    """163 R1: `sdlc.py` loads the module by path, once, and binds nothing into it; the module
    1527-    runs no process, names no `sdlc`, loads nothing, and only defines names while it loads."""
    1528-    assert RECORDS_PY.exists(), "scripts/factory_records.py is missing"
    1529-    scripts = [
    1530-        *sorted((ROOT / "scripts").glob("*.py")),
    1531-        *(ROOT / "scripts" / "trackers").glob("*.py"),
    1532-    ]
    1533-    sites = {p.name: _loads_of(_tree(p), "factory_records.py") for p in scripts}
    1534-    sites = {k: v for k, v in sites.items() if v}
    1535-    assert list(sites) == ["sdlc.py"] and len(sites["sdlc.py"]) == 1, sites
    1536-    tree = _tree(RECORDS_PY)
    1537-    names = (
    1538-        _named(tree)
    1539-        | _reached(tree, "importlib")

### Call 22

Command:
    grep -n "^RECORD_FILES" -A25 tests/test_modules.py
Exit: 0
Output:
    1468-)  # fmt: skip
    1469-
    1470-
    1471-def _loads_of(tree: ast.AST, name: str) -> list[int]:
    1472-    """The lines of every `spec_from_file_location` call naming `name` in a constant."""
    1473-    return [
    1474-        node.lineno
    1475-        for node in ast.walk(tree)
    1476-        if isinstance(node, ast.Call)
    1477-        and isinstance(node.func, ast.Attribute)
    1478-        and node.func.attr == "spec_from_file_location"
    1479-        and any(
    1480-            isinstance(c, ast.Constant) and isinstance(c.value, str) and name in c.value
    1481-            for arg in node.args
    1482-            for c in ast.walk(arg)
    1483-        )
    1484-    ]
    1485-
    1486-
    1487-def _docstrings(tree: ast.AST) -> set[int]:

### Call 23

Command:
    grep -n "def next_up" scripts/sdlc.py; sed -n 10440,10490p scripts/sdlc.py
Exit: 0
Output:
            # never offered together.
            entries = [r for r in rows if r["id"] and r["id"] not in taken]
            seeds = [r for r in entries if r["kind"] != "nit"]
            group = command(entries) if name and seeds and len(entries) > 1 else None
            held = [{"id": e["id"], "title": e["title"], "kind": entry_kind(e),
                     "age_days": _age_days({"created": e["date"]}, today),
                     "issues": entry_issues(e), "after": list(e["after"])}
                    for e in waiting if entry_theme(e) == name]  # fmt: skip
            grouped.append({"theme": t["theme"], "items": rows, "command": group, "waiting": held})
        return themes, grouped


    def retro_due(home: Path, cfg: dict) -> dict:
        """Whether a retrospective is due, and why: `retro.after_releases` release tags since the last
        one (or since the start, with none yet), or any release in that range that raised the major
        version. Never runs one; `status` and release only say so."""
        since = last_retrospective(home, cfg["git"]["base"])
        every = _release_tags(home, cfg, None)
        in_range = _release_tags(home, cfg, since) if since else every
        regexes = {p["name"]: p["regex"] for p in release_tag_patterns(cfg)}

### Call 24

Command:
    sed -n 960,1000p tests/test_gate_queue.py; grep -n "board.html\|board\b" tests/test_stalled.py | head -20; grep -n "board" tests/test_feature_map.py | head -20
Exit: 0
Output:
        strip = line.removeprefix("■ Machine: ") + " · memory: no pressure at …"
        assert f"\n{strip}\n" in page, "the board's strip says what status does, then memory"
        gate = f"waiting for {factory._slots_text('gate', 7)} ({factory._use_text('gate', [0], 10, 1)})"
        free = list(range(6))  # the agents' room, 6 to 9, full: 4 of the pool in use
        agent = (
            f"waiting for {factory._slots_text('agent', 1)} ({factory._use_text('agent', free, 10, 1)})"
        )
        place = factory._place_line(
            "NNN-slug", 1, {"effective": "normal", "dependents": 1}, 40.0,
            factory._slots_text("agent", 1),
    4:board's card. The factory's side is `tests/test_factory_sweep.py`.
    115:# ---------------------------------------------------------------- R11: the column, status, board
    164:    board = sdlc._load_board()
    165:    card = {c["change"]: c for c in board.state(root)["changes"]}[NAME]
    167:    page = (Path(sdlc.__file__).parent / "board.html").read_text(encoding="utf-8")
    173:    """443: `status`, `status --json` and the board take a change's `mode` from one helper,
    185:        card = {c["change"]: c for c in sdlc._load_board().state(root)["changes"]}[NAME]
    194:        for path in (Path(sdlc.__file__), Path(sdlc.__file__).parent / "board.py")
    73:    terms |= set(COLUMN_RE.findall(_text(ROOT / "scripts" / "board.html")))
    80:    """R11: a stage, tier, impact, nit cost or value, review pass, skill, board column or trailer

### Call 25

Command:
    sed -n 155,200p tests/test_stalled.py; sed -n 60,100p tests/test_feature_map.py; grep -n "board" .github/workflows/check.yml | head; grep -n "shoot\|\[ui\]" -A3 .sdlc/factory.toml | head -20
Exit: 0
Output:
            assert spec, f"{term}: no Specified: path"
            assert (ROOT / spec[1]).exists(), f"{term}: {spec[1]} doesn't exist"
            depends = DEPENDS_RE.search(rest)
            assert depends, f"{term}: no Depends on:"
            if depends[1] != "nothing":
                named = re.findall(r"`([^`]+)`", depends[1])
    1:# The factory's settings for this repo (plugins/factory/README.md). Only [autopilot], [ui] and
    2-# [models] differ from the defaults. The machine's budget is the default, [machine] slots unset:
    3-# the usable cores, a gate three quarters of them, so one gate runs at a time (two at once filled
    4-# the machine's swap, the gate's round median rising from 158.5 to 261.5 seconds), beside agent
    --
    15:[ui]
    16-# The board over a scratch repo built from the fixture's copy, with a change in every state a card
    17-# can show, served by this checkout's own scripts/sdlc.py (tests/fixtures/board/serve.sh).
    18-serve = "sh tests/fixtures/board/serve.sh {fixture} {port}"
    --
    22:shoot = "uvx --from playwright playwright screenshot --wait-for-selector '.col' --viewport-size '{width}, {height}' {url} {out}"
    23-
    24-[models]
    25-# A one-window trial, from the retrospective of 2026-11-20: the approver reads and decides without

### Call 26

Command:
    cd .sdlc/reports/design/board-redesign && cat canvas.json; sed -n 1,140p Main.dc.html | cut -c1-400
Exit: 0
Output:
                <div style="display: flex; justify-content: space-between; align-items: baseline">
                  <h2 style="{{col.headStyle}}">{{col.label}}</h2>
                  <span style="font-size: 12px; color: {{t.muted}}">{{col.count}}</span>
                </div>
                <div style="font-size: 12px; color: {{t.muted}}; margin-top: 2px">{{col.who}}</div>
              </div>
              <sc-for list="{{col.cards}}" as="c" hint-placeholder-count="2"><div onClick="{{c.open}}" style="cursor: pointer"><dc-import name="Card" item="{{c}}" dark="{{dark}}" collapsed="{{collapsed}}" hint-size="100%,220px"></dc-import></di
            </div>
          </sc-for>
        </section>
      </main>
      <sc-if value="{{changeOpen}}" hint-placeholder-val="{{false}}">
        <div onClick="{{closeChange}}" style="position: absolute; inset: 0; background: {{t.scrim}}"></div>
        <aside role="dialog" aria-modal="true" aria-label="Change 442" style="position: absolute; top: 0; right: 0; bottom: 0; width: 920px; max-width: 92%; background: {{t.panel}}; border-left: 1px solid {{t.line}}; box-shadow: -12px 0 32px rg
          <div style="display: flex; flex-direction: column; gap: 6px; padding: 14px 18px; border-bottom: 1px solid {{t.line}}">
            <div style="display: flex; align-items: center; gap: 8px">
              <span style="font-family: 'JetBrains Mono', monospace; font-size: 13px; font-weight: 500">442</span>
              <span style="display: inline-flex; align-items: center; height: 20px; padding: 0 7px; border-radius: 999px; font-size: 11px; font-weight: 600; color: {{t.chipFg}}; background: {{t.chipBg}}">factory</span>
              <span style="display: inline-flex; align-items: center; height: 20px; padding: 0 7px; border-radius: 999px; font-size: 11px; font-weight: 600; color: {{t.holdFg}}; background: {{t.holdBg}}">ESCALATE</span>
              <span style="font-size: 12px; color: {{t.muted}}">T2 · stage: test · 3 rounds · 4h 40m · $14.20</span>

### Call 27

Command:
    cd <path-to-clone>/.claude/worktrees/450-board-redesign && grep -o "primaryBg[^,]*,\|stallFg[^,]*,\|stallBg[^,]*,\|slotLand[^,]*,\|slotAgent[^,]*,\|waitFg[^,]*,\|readyFg[^,]*,\|landFg[^,]*,\|landBg[^,]*,\|holdFg[^,]*,\|holdBg[^,]*,\|bg:[^,]*,\|panel:[^,]*," .sdlc/reports/design/board-redesign/Main.dc.html | sort -u | head -40; sed -n 1,80p .sdlc/reports/design/board-redesign/Card.dc.html | cut -c1-300
Exit: 0
Output:
      </sc-if>
      <sc-if value="{{hasWait}}" hint-placeholder-val="{{false}}">
        <div style="display: flex; gap: 6px; align-items: flex-start; font-size: 12px; line-height: 1.4; color: {{c.waitFg}}; background: {{c.waitBg}}; border-radius: 6px; padding: 6px 8px">
          <svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" style="flex: none; margin-top: 2px"><circle cx="12" cy="12" r="9"></circle><path d="M12 7v5l3
          <span>{{wait}}</span>
        </div>
      </sc-if>
      <sc-if value="{{hasNeeds}}" hint-placeholder-val="{{false}}">
        <div style="{{needsStyle}}">{{needs}}</div>
      </sc-if>
      <div style="display: flex; justify-content: space-between; align-items: baseline; gap: 8px; border-top: 1px solid {{c.line}}; padding-top: 8px">
        <code style="font-family: 'JetBrains Mono', monospace; font-size: 11px; color: {{c.code}}; overflow-wrap: anywhere">{{next}}</code>
        <span style="display: inline-flex; align-items: center; gap: 10px; flex: none">
          <sc-if value="{{hasAge}}" hint-placeholder-val="{{false}}"><span title="{{ageTitle}}" style="display: inline-flex; align-items: center; gap: 4px; font-size: 11px; color: {{c.muted}}; white-space: nowrap; font-variant-numeric: tabular-
          <sc-if value="{{hasCost}}" hint-placeholder-val="{{false}}"><span title="API-equivalent cost so far" style="font-size: 11px; color: {{c.muted}}; white-space: nowrap; font-variant-numeric: tabular-nums">{{cost}}</span></sc-if>
        </span>
      </div>
      </sc-if>
    </div>
    </x-dc>

### Call 28

Command:
    sed -n 780,815p tests/test_board.py; grep -n "by the factory\|API-equivalent\|totals" tests/test_board*.py | head
Exit: 0
Output:
        keys = set(re.findall(r'\{ key: "([^"]+)"', page))
        assert {"ready", "landing", "needs-you"} <= keys
        css = re.search(r"<style>(.*?)</style>", page, re.S).group(1)
        css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
        clashes = []
        for block in re.findall(r"([^{}]+)\{", css):
            for selector in block.split(","):
                if selector.strip().startswith("@"):
                    continue
                for compound in re.split(r"[\s>+~]+", selector.strip()):
                    classes = set(re.findall(r"\.([A-Za-z_][\w-]*)", compound))
                    if classes & keys and not classes & {"col", "card"}:
                        clashes.append(selector.strip())
        assert not clashes, clashes


    # ---------------------------------------------------------------- progress (088)

    tests/test_board.py:3164:    """145 R15: a change built by hand and one built by the factory, at one state of the work,
    tests/test_board.py:3522:    """151 R9: one change built by hand and one by the factory at each of the six states, each

### Call 29

Command:
    sed -n 27,200p tests/test_board.py; sed -n 816,842p tests/test_board.py
Exit: 0
Output:
        name: str = "016-draft-tags",
        tier: int = 2,
        since: str = "2026-11-17T10:00:00Z",
        after: str | None = None,
    ) -> Path:
        """A factory run at `stage: build` whose supervisor's last reading named `step`, the record
        written by `factory.py`'s own writer; `None` leaves no record."""
        folder = _change(root, name, tier, "build", "Draft tags")
        _write(folder / "runs" / "builder.sessions", "s-1\n")
        if step is not None:
            out = {"next": step, "round": rnd, "limit": 3, "reviewers": FULL}
            _write(folder / factory.STEP, factory.step_text(out, since, after))
        return folder


    def _states(card: dict) -> list[str]:
        return [s["state"] for s in card["progress"]["steps"]]


    TRACKS = {

### Call 30

Command:
    grep -n "def findings_entries" -A30 scripts/sdlc.py | head -45; grep -n "def _ledger_dir" -A10 scripts/sdlc.py; grep -n "def record_cost" -A25 plugins/factory/scripts/factory.py | grep -n "started\|ended\|role" | head
Exit: 0
Output:
    2003-        )
    2004-    return out
    4719:def _ledger_dir(root: Path) -> Path | None:
    4720-    """The git common dir, where the factory's records ledger lives; None outside a repo."""
    4721-    return git_common_dir(root)
    4722-
    4723-
    4724-def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    4725-    """Append the factory's records ledger line for `text`, about to be written to the hand
    4726-    gate's `path` in change `folder`, under the ledger's lock, as `factory.py`'s `_vouch()` does
    4727-    (pinned by `tests/test_records_ledger.py`): the factory reads a green hand gate only while the
    4728-    ledger vouches for it. Raises OSError when it can't, so no record is written unvouched."""
    4729-    where = _ledger_dir(root)
    2:9314-    folder: Path, session: str, role: str, model: str, figures: dict,
    3:9315-    started: str | None = None, ended: str | None = None, tagged: dict | None = None,
    5:9317-    """Add one run's figures to the change's `runs/costs.jsonl`, with its session, role and
    6:9318-    model, when it `started` and `ended` (`_utc_now()`'s form, taken around the `claude` call:
    12:9324-    times = {k: v for k, v in (("started", started), ("ended", ended)) if v}
    13:9325-    row = {"session": session, "role": role, "model": model, **figures, **times, **(tagged or {})}
    21:9333-    last reported total summed (Claude Code's API-equivalent figure, not a bill), split `by_role`

### Call 31

Command:
    grep -rn "Disposition\|## F1\." tests/test_board.py | head -5; grep -rln "^## F1\. " tests/ | head -3
Exit: 0
Output:
    tests/test_findings.py
    tests/test_retro.py
    tests/test_bugs.py

### Call 32

Command:
    grep -n "^## F1\. " -B3 -A8 tests/test_findings.py | head -30
Exit: 0
Output:
    29-
    30-> The note.
    31-
    32:## F1. [important] [correctness] A second save keeps two drafts
    33-
    34-The list holds both after a save.
    35-
    36-Evidence: drafts/store.py:42
    37-Class: a write that never checks for an existing row; the import path does the same
    38-Disposition: fixed
    39-
    40-## F2. [nit] [cost] A helper with one caller

### Call 33

Command:
    sed -n 2078,2095p tests/test_board.py; grep -n "^FINDINGS\|^NOTES" scripts/sdlc.py; grep -n "def test_status_json\|json=True" tests/test_board.py | head -5
Exit: 75
Output:
    450-board-redesign: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 34

Command:
    grep -n "^factory\b\|^records\b\|^sdlc\b\|^RECORDS_PY\|^[a-z_]* = _load" tests/test_modules.py | head
Exit: 0
Output:
    1352:RECORDS_PY = ROOT / "scripts" / "factory_records.py"

### Call 35

Command:
    grep -n "_load(\|def _factory\|factory_records\b =\|= sdlc.factory_records" tests/test_modules.py | head -20; grep -n "def test_the_board_and_close_read_records_through_sdlc" -A3 tests/test_modules.py
Exit: 0
Output:
    815:    sdlc = _load("sdlc_modules_test", SDLC_PY)
    820:    factory = _load("factory_modules_test", FACTORY_PY)
    829:def _at_load(tree: ast.Module):
    870:        for node in _at_load(tree)
    1562:    sdlc = _load("sdlc_records_test", SDLC_PY)
    1576:    sdlc = _load("sdlc_records_bound_test", SDLC_PY)
    1683:    records = _load("factory_records_seeds", RECORDS_PY)
    1684:    factory = _load("factory_seeds_theirs", FACTORY_PY)
    1711:    records = _load("factory_records_unrun_pin", RECORDS_PY)
    1712:    factory = _load("factory_unrun_pin_theirs", FACTORY_PY)
    1723:    records = _load("factory_records_ever_pin", RECORDS_PY)
    1724:    factory = _load("factory_ever_pin_theirs", FACTORY_PY)
    1784:    records = _load("factory_records_instructions_pin", RECORDS_PY)
    1785:    factory = _load("factory_instructions_pin_theirs", FACTORY_PY)
    1820:    records = _load("factory_records_pins", RECORDS_PY)
    1821:    factory = _load("factory_records_theirs", FACTORY_PY)
    1567:def test_the_board_and_close_read_records_through_sdlc() -> None:
    1568-    """163 R2: the board and close reach the module as `sdlc.factory_records`, never loading or
    1569-    naming it on their own, so they and `status` read through one module object; retro too (169
    1570-    R10)."""

### Call 36

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_a_factory_card_times_its_run tests/test_board.py::test_each_file_gets_its_note tests/test_board.py::test_the_register_gives_nits_the_ready_group tests/test_board.py::test_status_json_carries_no_board_fields tests/test_modules.py::test_the_gate_records_file_notes_reads_are_the_factorys 2>&1 | tail -15
Exit: 0
Output:
                factory.HAND_GATE,
                factory.LAND_ACCEPT,
            ]
            for path in theirs:
    >           assert records.gate_record(path.as_posix()), path
                       ^^^^^^^^^^^^^^^^^^^
    E           AttributeError: module 'factory_records_gate_paths' has no attribute 'gate_record'. Did you mean: 'gate_seconds'?

    tests/test_modules.py:1734: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_factory_card_times_its_run - AttributeErro...
    FAILED tests/test_board.py::test_each_file_gets_its_note - KeyError: 'file_no...
    FAILED tests/test_board.py::test_the_register_gives_nits_the_ready_group - Ke...
    FAILED tests/test_modules.py::test_the_gate_records_file_notes_reads_are_the_factorys
    4 failed, 1 passed in 2.33s

### Call 37

Command:
    grep -n '^FINDINGS\b\|^FINDINGS =\|^NOTES' scripts/sdlc.py; grep -n '"notes.md"' scripts/sdlc.py | head -3; sed -n 128,140p scripts/board.py
Exit: 0
Output:
    1931:FINDINGS = "findings.md"
    9235:NOTES_REF = "refs/notes/sdlc"
    9236:NOTES_MIRROR = "refs/notes/sdlc-remote"
    422:    "notes.md",
    1851:    path = folder / "notes.md"
    1861:            out.append({"file": "notes.md", "line": n, "text": m.group(1)})
    LAND_TIMED = ("gate", "review", "arbitrate")
    LAND_TIMES_STEPS = ("ship", "rebase", "stack", "checks", "recheck", "close")
    LAND_OPEN = ("resolve", "fix", "mend", "cases", "wait")
    # Typical times come from the newest `WINDOW` closed factory changes, and a step's figure at a tier
    # only from `MIN_CHANGES` of them or more. Read once per base-branch tip, kept in memory only.
    WINDOW = 20
    MIN_CHANGES = 3
    # How long an ended autopilot run's band stays up after it ended, saying why and where its
    # summary is (245 R14).
    AUTOPILOT_ENDED_SHOWN = 24 * 3600
    # An autopilot run's id, as `--begin` stamps it: the only one whose report folder is served.
    RUN_ID_RE = re.compile(r"^\d{8}T\d{6}Z$")
    _HISTORY: dict[tuple[str, str], tuple[str, dict]] = {}

### Call 38

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_a_factory_card_times_its_run tests/test_board.py::test_each_file_gets_its_note tests/test_board.py::test_the_register_gives_nits_the_ready_group tests/test_board.py::test_status_json_carries_no_board_fields tests/test_modules.py::test_the_gate_records_file_notes_reads_are_the_factorys 2>&1 | tail -30
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 36.18s

### Call 39

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_modules.py 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 46%]
    ........................................................................ [ 92%]
    ...........                                                              [100%]
    155 passed in 22.21s

### Call 40

Command:
    grep -n "def _stalled_repo\|def _folder\|def _change" -A22 tests/test_stalled.py | head -70; cat tests/fixtures/board/changes/006-draft-purge/intent.md
Exit: 0
Output:
    stage: build
    created: 2026-11-10
    updated: 2026-11-12
    idea:
    depends_on:
    ---

    # 006 — Purge drafts

    ## Problem

    Old drafts pile up.

    ## Outcome

    - Drafts older than a year are purged.

    ## Open questions

    - ~~Which drafts count?~~ Resolved: every saved one.

### Call 41

Command:
    cat tests/fixtures/board/changes/005-draft-sharing/intent.md | head -12; cat tests/fixtures/board/changes/014-draft-notify/runs/step.md tests/fixtures/board/changes/014-draft-notify/build/round-1.md; grep -n "def busy_held" -A14 scripts/sdlc.py | head -20
Exit: 0
Output:
    ## Evidence

    $ ./check.sh
    12 passed
    exit: 0
    4316:def busy_held(home: Path, change: str) -> bool | None:
    4317-    """Whether another process holds a busy lock for `change` now (435 R9): each
    4318-    `factory_records.BUSY_GLOB` match in the git common dir, an `agent`, `gate`, `check` or
    4319-    `precheck` running on it, tried as `_ticket_alive()` tries a lock: opened read-only, never
    4320-    created or removed. None outside git, where none can be tried."""
    4321-    common = git_common_dir(home)
    4322-    if common is None:
    4323-        return None
    4324-    return any(_ticket_alive(p) for p in common.glob(factory_records.BUSY_GLOB.format(change)))
    4325-
    4326-
    4327-def autopilot_run_held(home: Path) -> bool:
    4328-    """Whether another process holds autopilot's run lock now (`factory_records.AUTOPILOT_RUN_LOCK`,
    4329-    an `autopilot --run`'s for its whole life), tried as `train_run_held()` tries the train's."""
    4330-    common = git_common_dir(home)

### Call 42

Command:
    cd tests/fixtures/board/changes && mkdir -p 017-draft-sort/build 017-draft-sort/runs 018-draft-undo/runs && cat > 017-draft-sort/intent.md <<'EOF'
    ---
    id: 017
    slug: draft-sort
    tier: 1
    impact: minor
    stage: build
    created: 2026-11-14
    updated: 2026-11-15
    idea:
    depends_on:
    ---

    # 017 — Sort drafts by when they were saved

    ## Problem

    The drafts list keeps the order they were made in.

    ## Outcome

    - The newest saved draft is first.

    ## Approach

    Sort the list by its saved time, newest first.

    ## Open questions

    - ~~Saved or edited?~~ Resolved: saved.
    EOF
    printf 'Sorted the list.\n' > 017-draft-sort/build/round-1.md
    printf 'fixture-builder-017\n' > 017-draft-sort/runs/builder.sessions
    printf 'NEXT: gate\nROUND: 1\nOWED: supervisor\nBY: agent\nAT: 2026-11-18T09:00:00Z\n' > 017-draft-sort/runs/owed.md
    cat > 018-draft-undo/intent.md <<'EOF'
    ---
    id: 018
    slug: draft-undo
    tier: 1
    impact: minor
    stage: plan
    created: 2026-11-16
    updated: 2026-11-16
    idea:
    depends_on: [5]
    ---

    # 018 — Undo a draft's last share

    ## Problem

    A draft shared by mistake can't be unshared.

    ## Outcome

    - A share can be undone for a minute after it is made.

    ## Approach

    Keep the last share for a minute, with an undo beside it.

    ## Open questions

    - ~~How long?~~ Resolved: a minute.
    EOF
    printf 'HELD: 005\nSINCE: 2026-11-18T08:00:00Z\n' > 018-draft-undo/runs/held.md
    cat > 005-draft-sharing/plan.md <<'EOF'
    ---
    id: 005
    slug: draft-sharing
    kind: plan
    created: 2026-11-11
    updated: 2026-11-11
    ---

    # 005 — Share drafts · plan

    > How the build goes, written after reading the code.

    ## Files to change

    - `src/share.py` (new): the share link and its expiry.
    - `src/drafts.py`: a draft's share button.
    - `tests/test_share.py` (new): a link opens the draft, and expires.

    ## Work order

    1. The link, then the button.

    ## Tests

    - R1: `tests/test_share.py`.

    ## Rollback

    `git revert` undoes all of it.
    EOF
    cat > 014-draft-notify/build/round-1.gate.md <<'EOF'
    # Gate, round 1

    ## Attempt 1

    Verdict: FAIL
    Build: 3f2a9c1e7b6d4a05
    Exit: 1
    Seconds: 41.2
    Command: ./check.sh
    Last 2 lines of its output:
        FAILED tests/test_notify.py::test_sends_once
        1 failed, 11 passed

    ## Attempt 2

    Verdict: PASS
    Build: 8c1d0e2f4a6b7c93
    Exit: 0
    Seconds: 39.8
    Command: ./check.sh
    Last 1 lines of its output:
        12 passed
    EOF
    ls 017-draft-sort 018-draft-undo; head -3 005-draft-sharing/spec.md
Exit: 0
Output:
    017-draft-sort:
    build
    intent.md
    runs

    018-draft-undo:
    intent.md
    runs
    # 005 — Share drafts · spec

    ## Requirements

### Call 43

Command:
    cd <path-to-clone>/.claude/worktrees/450-board-redesign && uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_the_board_fixture_shows_every_card_state 2>&1 | tail -15
Exit: 0
Output:
            # reviews' notes, and a run's clock.
            assert any(c["waits_on"] for c in cards.values()), "a change waiting on another"
            assert any(c.get("held") for c in cards.values()), "a held change"
            assert any((c.get("progress") or {}).get("plan") for c in cards.values()), "a plan"
            notes = [n["note"] for c in cards.values() for n in c["file_notes"].values()]
            assert "FAIL→PASS" in notes and "PASS" in notes, notes
            assert any(re.fullmatch(r"CHANGES \d+", n) for n in notes), notes
    >       assert any(c["run"] for c in factory_cards), "a run's clock"
                                         ^^^^^^^^^^^^^
    E       UnboundLocalError: cannot access local variable 'factory_cards' where it is not associated with a value

    tests/test_board.py:1939: UnboundLocalError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_board_fixture_shows_every_card_state - U...
    1 failed in 5.46s

### Call 44

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_the_board_fixture_shows_every_card_state tests/test_board.py::test_the_board_fixture_stops_as_the_factory_writes tests/test_board.py::test_the_board_fixture_lands_as_the_factory_writes 2>&1 | tail -5
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 3.52s

### Call 45

Command:
    grep -rln "fixtures/board\|fixtures\" / \"board\|FIXTURE" tests/*.py | head; grep -rn "fixtures.*board" tests/*.py | grep -v "^tests/test_board" | head
Exit: 0
Output:
    tests/test_board.py
    tests/test_board_browser.py
    tests/test_evals.py
    tests/test_evidence_record.py
    tests/test_factory_ui.py
    tests/test_harness.py
    tests/test_update.py
    tests/test_factory_ui.py:94:    table, wrong = factory._ui_table({"fixture": "tests/fixtures/board/changes"})
    tests/test_factory_ui.py:95:    assert (table["fixture"], wrong) == ("tests/fixtures/board/changes", [])

### Call 46

Command:
    for n in 302 454 1751 1871 2662 2690 2835 2865 2877 3326 3761 3828 3977 4250; do echo "--- $n"; sed -n "${n},$((n+14))p" tests/test_board.py | grep -n "in html\|in page\|in script\|in body\|assert\|re.search" ; done 2>/dev/null | head -120
Exit: 0
Output:
    --- 3828
    7:    assert card["column"] == "building" and card["needs"] == [], card["needs"]
    9:    assert steps[0] == {"name": "build", "state": "current", "label": "mending builder"}
    10:    assert [s["state"] for s in steps[1:]] == ["todo"] * (len(board.TRACK) - 1)
    11:    assert card["progress"]["elapsed"] >= 60 and card["progress"]["typical"] is None
    12:    assert card["next"].startswith("the factory is mending the builder: wait for it"), card["next"]
    14:    assert 'c.progress.step === "mend"' in page and "`mending the ${mend.role" in page
    15:    assert '"mending" : "stopped"' not in page, "260: a mend is a state line, never a flag"
    --- 3977
    1:    assert "· shipping: review" in line, line
    3:    assert _cards(repo)["030-draft-ship"]["column"] == "needs-you"
    5:    assert _placed(out)["030"] == "Needs you"
    6:    assert not _cards(repo)["030-draft-ship"]["answered"], "a ship under way answers nothing"
    14:    lines = [line for line in html.splitlines() if "shipping: " in line]
    15:    assert len(lines) == 1, lines
    --- 4250
    11:    assert cards["044-ap-opened"]["opened_by"] == "autopilot"
    12:    assert cards["001-reopen-drafts"]["opened_by"] is None
    14:    lines = [line for line in html.splitlines() if "opened_by" in line]
    15:    assert len(lines) == 1, lines

### Call 47

Command:
    sed -n 1752,1760p tests/test_board.py; sed -n 2844,2856p tests/test_board.py; sed -n 3990,4000p tests/test_board.py; sed -n 4264,4270p tests/test_board.py; sed -n 454,462p tests/test_board.py
Exit: 0
Output:
        ), lines[0]
        who = "being shipped, or committed and on its way to the base"
        assert f'{{ key: "landing", label: "Landing", who: "{who}" }}' in html


    # ---------------------------------------------------------------- an autopilot run (245)
        assert len(lines) == 1, lines
        assert re.search(
            r'c\.opened_by === "autopilot" \? h\("span", \{ class: "badge autopilot" \}, "autopilot"\)',
            lines[0],
        ), lines[0]


    @pytest.mark.portable
    def test_a_long_next_step_wraps_inside_its_card() -> None:
        """120 (2026-11-17-81): a long unbroken token in `next:` breaks inside the card at any width,
        as the title, the needs line and the flags already do."""
        css, _ = _page_parts()
        rule = re.search(r"\.next code \{([^}]*)\}", css)
        assert rule and "overflow-wrap: anywhere" in rule.group(1), rule

### Call 48

Command:
    grep -n "open changes\|was ESCALATE\|const chip\|needs_node =" tests/test_board.py tests/test_board_browser.py | head
Exit: 0
Output:
    tests/test_board.py:90:    """A repo on `main` with four open changes and a shipped one: a Tier 1 and a Tier 2 built by
    tests/test_board.py:178:           "- [ ] D3 (builder round 2, default): keep was ESCALATE on a card\n")  # fmt: skip
    tests/test_board.py:1966:    ), "a card that was ESCALATE"
    tests/test_board.py:2358:needs_node = pytest.mark.skipif(

### Call 49

Command:
    grep -n "NARROW\|style\b\|R\${\|COLUMNS.map(\|HTML" scripts/board.html | grep -v "^[0-9]*:\s*\.\|<style\|</style" | head -20; grep -c "opened_by" scripts/board.html; grep -c "shipping: " scripts/board.html; grep -c 'classList.toggle("autopilot"' scripts/board.html
Exit: 0
Output:
    9:  It polls /state.json and builds every node with textContent, never by parsing a string as HTML,
    441:// Every node is made here, its text set with textContent: nothing from the state is parsed as HTML.
    685:      h("div", { class: "fill", style: `width: ${Math.round(p.fraction * 100)}%` })));
    1
    1
    1

### Call 50

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "findings_never or cpu_only or bands_keep or lead_at_every or render_key or a_needs_card or rebuild_puts or machine_lines or seeds_view or bar_is_drawn or step_s_state or self_contained or column_key or columns_name or subtitle or empty_column or aria_live or focus_trap or markdown or stale_response or empty_file or rebasing_badge or gate_badge or wont_reload or unattended or shipping_only or band_shows or autopilot_opened or gate_queue or strip_names or open_drawer or long_next" 2>&1 | tail -30
Exit: 0
Output:
    .......................................                                  [100%]
    39 passed, 502 deselected in 5.06s

### Call 51

Command:
    mkdir -p /tmp/450-red && cp scripts/board.html /tmp/450-red/new.html && git show HEAD:scripts/board.html > scripts/board.html && uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "findings_never or cpu_only or lead_at_every or render_key" 2>&1 | tail -8; cp /tmp/450-red/new.html scripts/board.html && cmp scripts/board.html /tmp/450-red/new.html && echo restored
Exit: 0
Output:
    tests/test_board.py:4982: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_needs_you_and_stalled_lead_at_every_width - ...
    FAILED tests/test_board.py::test_the_render_key_holds_what_is_shown - Asserti...
    FAILED tests/test_board.py::test_a_cards_findings_never_print_an_object - Ass...
    FAILED tests/test_board.py::test_the_strip_says_cpu_only_when_read - Assertio...
    4 failed, 537 deselected in 0.48s
    restored

### Call 52

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board_browser.py 2>&1 | tail -30
Exit: 0
Output:
    .sssssss                                                                 [100%]
    1 passed, 7 skipped in 22.13s

### Call 53

Command:
    uv run --group dev pytest -q -p no:randomly -rs tests/test_board_browser.py 2>&1 | grep SKIP | head -3
Exit: 0
Output:
    SKIPPED [1] tests/test_board_browser.py:91: Chromium isn't installed: uv run --group dev playwright install --only-shell chromium
    SKIPPED [1] tests/test_board_browser.py:151: Chromium isn't installed: uv run --group dev playwright install --only-shell chromium
    SKIPPED [1] tests/test_board_browser.py:186: Chromium isn't installed: uv run --group dev playwright install --only-shell chromium

### Call 54

Command:
    uv run --group dev playwright install --only-shell chromium 2>&1 | tail -5
Exit: 0
Output:
    |■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■                        |  70% of 100.8 MiB
    |■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■                |  80% of 100.8 MiB
    |■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■        |  90% of 100.8 MiB
    |■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■| 100% of 100.8 MiB
    Chrome Headless Shell 159.0.8154.6 (playwright chromium-headless-shell v1255) downloaded to <home>/Library/Caches/ms-playwright/chromium_headless_shell-1255

### Call 55

Command:
    uv run --group dev pytest -q -p no:randomly -rs tests/test_board_browser.py 2>&1 | tail -40
Exit: 0
Output:
        raise e from None
    .venv/lib/python3.12/site-packages/playwright/_impl/channel_owner.py:352: in finish
        result = await zone.run_async(lambda: awaitable)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <playwright._impl.utils.zones.Zone object at 0x10a204a40>
    func = <function ChannelOwner._wrap_api_call.<locals>.finish.<locals>.<lambda> at 0x10a9d4e00>

        async def run_async(self, func: Callable[[], Awaitable[R]]) -> R:
            # Python: run() of an async function. The coroutine runs when it is awaited,
            # so the zone must be current while it is awaited, not while it is created.
            token = <redacted>
            try:
    >           return await func()
                       ^^^^^^^^^^^^
    E           playwright._impl._errors.TimeoutError: Page.wait_for_function: Timeout 120000ms exceeded.

    .venv/lib/python3.12/site-packages/playwright/_impl/utils/zones.py:58: TimeoutError
    1 failed, 7 passed in 153.78s (0:02:33)

### Call 56

Command:
    cd tests/fixtures/board/changes/014-draft-notify && head -3 reviews/round-1/code.md reviews/round-2/code.md; cd <path-to-clone>/.claude/worktrees/450-board-redesign && rm -rf /tmp/450-red/fx && sh tests/fixtures/board/build.sh tests/fixtures/board/changes /tmp/450-red/fx >/dev/null 2>&1; uv run --group dev python -c "
    import importlib.util,json
    s=importlib.util.spec_from_file_location('s','scripts/sdlc.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    b=m._load_board();st=b.state(__import__('pathlib').Path('/tmp/450-red/fx'))
    print([(r['id'],r['kind'],r.get('group')) for g in st['register']['groups'] for r in g['items']])
    print([(c['change'],c['column']) for c in st['changes']])
    print(st['trunk'], st['changes'][13]['file_notes'])
    "
Exit: 0
Output:
    ==> reviews/round-1/code.md <==
    VERDICT: CHANGES
    - CHANGE: src/notify.py:8: send once per reader


    ==> reviews/round-2/code.md <==
    VERDICT: CHANGES
    - CHANGE: src/notify.py:8: send once per reader

    [('2026-11-02-1', 'bug', 'ready'), ('2026-11-01-1', 'idea', 'decide'), ('2026-11-04-1', 'nit', 'ready')]
    [('001-draft-labels', 'planned'), ('002-draft-history', 'designing'), ('003-draft-export', 'building'), ('004-draft-search', 'ready'), ('005-draft-sharing', 'building'), ('006-draft-purge', 'needs-you'), ('007-draft-tags', 'needs-you'), ('0
    main {'build/round-1.gate.md': {'note': 'FAIL→PASS', 'tone': 'pass'}, 'reviews/round-1/code.md': {'note': 'CHANGES 1', 'tone': 'changes'}, 'reviews/round-1/verified.md': {'note': 'kept 1 · dropped 0', 'tone': None}, 'reviews/round-2/code.md

### Call 57

Command:
    cat >> tests/test_board_browser.py <<'EOF'


    # ---------------------------------------------------------------- 450: the redesign

    STATE = "() => fetch('/state.json').then((r) => r.json())"
    ORDER = ["Needs you", "Stalled", "Planned", "Designing", "Building", "Ready", "Landing"]
    KEYS = ["needs-you", "stalled", "planned", "designing", "building", "ready", "landing"]


    def _loaded(page, url: str) -> dict:
        """`url` opened in `page` once its first poll has drawn the board and the register's count;
        the state it drew from."""
        page.set_default_timeout(PATIENT)
        page.goto(url)
        page.locator("#col-needs-you").wait_for()
        page.wait_for_function("() => document.getElementById('seeds').getAttribute('aria-label')")
        return page.evaluate(STATE)


    def _counts(st: dict) -> dict[str, int]:
        """Each column's cards in `st`, seed drafts counted under Designing as the column shows them."""
        counts = {key: sum(c["column"] == key for c in st["changes"]) for key in KEYS}
        counts["designing"] += len(st["seed_drafts"])
        return counts


    @pytest.mark.browser
    def test_the_header_reads_in_order(board_url, chromium) -> None:
        """450 R5: the header's Seeds button first, named by its count; the repo over its open count
        and base; a link per state, Needs you first, each with its column's count and its anchor;
        then the collapse and theme switches."""
        root, url = board_url
        page = chromium.new_page()
        st = _loaded(page, url)
        kids = page.evaluate(
            "() => [...document.querySelector('header').children].map((n) => n.id || n.className)"
        )
        assert kids == ["seeds", "where", "states", "collapse-all", "theme"], kids
        assert page.get_by_role("button", name="4 open seeds").count() == 1
        assert page.locator("#seeds").inner_text().split() == ["Seeds", "4"]
        open_count = sum(c["stage"] not in ("shipped", "dropped") for c in st["changes"])
        assert page.locator("#totals").inner_text() == f"{open_count} open · base main"
        links = page.evaluate(
            "() => [...document.querySelectorAll('#states a')].map((a) => [a.innerText, a.getAttribute('href')])"
        )
        counts = _counts(st)
        assert links == [[f"{label} {counts[key]}", f"#col-{key}"] for label, key in zip(ORDER, KEYS)]
        assert all(counts[key] for key in ("needs-you", "stalled")), counts


    @pytest.mark.browser
    def test_the_attention_band_leads_the_flow(board_url, chromium) -> None:
        """450 R6: at a desktop's width and a phone's, Needs you and Stalled lead the board's columns
        in the DOM, side by side on the desktop and stacked on the phone, over a divider counting the
        flow, then the flow's five columns, in one row on the desktop."""
        root, url = board_url
        for width in (1280, 600):
            page = chromium.new_page(viewport={"width": width, "height": 900})
            st = _loaded(page, url)
            labels = page.evaluate(
                "() => [...document.querySelectorAll('#board section.col')].map((s) => s.getAttribute('aria-label'))"
            )
            assert labels == ORDER, (width, labels)
            ids = page.evaluate("() => [...document.querySelectorAll('#board section.col')].map((s) => s.id)")
            assert ids == [f"col-{key}" for key in KEYS], ids
            flow = sum(n for key, n in _counts(st).items() if key not in ("needs-you", "stalled"))
            assert page.locator("#board .divider").inner_text().upper() == f"WORKFLOW · {flow} IN FLOW"
            boxes = {key: page.locator(f"#col-{key}").bounding_box() for key in KEYS}
            needs, stalled = boxes["needs-you"], boxes["stalled"]
            if width == 1280:
                assert needs["y"] == stalled["y"] and stalled["x"] > needs["x"], (needs, stalled)
                tops = {boxes[key]["y"] for key in KEYS[2:]}
                assert len(tops) == 1, f"the flow in one row: {tops}"
            else:
                assert stalled["y"] > needs["y"] and stalled["x"] == needs["x"], (needs, stalled)
            page.close()


    @pytest.mark.browser
    def test_the_strip_names_what_waits_on_others(board_url, chromium) -> None:
        """450 R7: the Machine strip is one row of the pool, the gate queue and, for the fixture's held
        change, a Waiting on others row naming what it waits on and why."""
        root, url = board_url
        page = chromium.new_page(viewport={"width": 1280, "height": 900})
        _loaded(page, url)
        strip = page.locator("#gate-queue")
        assert re.search(r"\d+ of \d+ slots in use", strip.inner_text()), strip.inner_text()
        row = strip.locator(".m-part", has_text="Waiting on others").locator("li")
        assert row.count() == 1 and row.inner_text().split() == ["018", "waits", "on", "005", "held"]
        assert row.get_attribute("title").startswith("next: waits on 005 to land")
        parts = strip.locator(":scope > .m-part")
        tops = {parts.nth(i).bounding_box()["y"] for i in range(parts.count())}
        assert parts.count() == 3 and len(tops) == 1, "one row"


    @pytest.mark.browser
    def test_cards_collapse_and_expand(board_url, chromium) -> None:
        """450 R8: cards render expanded; the switch collapses every card to one line, folds too; one
        chevron expands its card alone, opening no drawer; the switch's next change clears that."""
        root, url = board_url
        page = chromium.new_page()
        _loaded(page, url)
        cards = page.locator(".card-wrap")
        n = cards.count()
        assert n and page.locator(".card-body[hidden]").count() == 0, "expanded on a fresh page"
        assert page.locator(".card-line:not([hidden])").count() == 0
        assert page.locator("#collapse-all").get_attribute("aria-pressed") == "false"

        page.locator("#collapse-all").click()
        assert page.locator("#collapse-all").get_attribute("aria-pressed") == "true"
        assert page.locator(".card-body[hidden]").count() == n
        assert page.locator(".card-wrap > details.fold:not([hidden])").count() == 0
        lines = page.locator(".card-line")
        assert lines.count() == n and all(lines.nth(i).is_visible() for i in range(n))
        heights = [lines.nth(i).bounding_box()["height"] for i in range(n)]
        assert max(heights) < 30, f"one line each: {heights}"
        pill = page.locator('.card[data-change="006-draft-purge"] .card-line .pill')
        assert pill.inner_text().startswith("stopped: "), pill.inner_text()

        name = "014-draft-notify"
        chevron = page.locator(f'.chev[data-toggle="{name}"]')
        assert chevron.get_attribute("aria-expanded") == "false"
        assert chevron.get_attribute("aria-label") == f"Details of {name}"
        chevron.click()
        assert page.evaluate("() => document.getElementById('drawer').hidden"), "no drawer"
        assert chevron.get_attribute("aria-expanded") == "true"
        assert page.locator(f'.card[data-change="{name}"] .card-body').is_visible()
        assert page.locator(".card-body[hidden]").count() == n - 1, "that card alone"

        page.locator("#collapse-all").click()
        assert page.locator(".card-body[hidden]").count() == 0, "expand all"
        page.locator("#collapse-all").click()
        assert page.locator(".card-body[hidden]").count() == n, "the override was cleared"


    THEME = """() => [document.documentElement.getAttribute('data-theme'),
      getComputedStyle(document.documentElement).getPropertyValue('--bg').trim()]"""


    @pytest.mark.browser
    def test_the_theme_switch_is_remembered(board_url, chromium) -> None:
        """450 R9: with nothing stored the page follows the system; the switch sets the root's theme
        and stores it, a reload keeps it; storage that throws leaves the system's choice, no error."""
        root, url = board_url
        page = chromium.new_page(color_scheme="light")
        _loaded(page, url)
        assert page.evaluate(THEME) == [None, "#f4f5f7"]
        switch = page.locator("#theme")
        assert switch.get_attribute("aria-pressed") == "false" and switch.get_attribute("aria-label")
        switch.click()
        assert page.evaluate(THEME) == ["dark", "#111418"]
        assert page.evaluate("() => localStorage.getItem('sdlc-board-theme')") == "dark"
        assert switch.get_attribute("aria-pressed") == "true"
        page.reload()
        page.locator("#col-needs-you").wait_for()
        assert page.evaluate(THEME) == ["dark", "#111418"]

        denied = chromium.new_page(color_scheme="dark")
        errors: list[str] = []
        denied.on("pageerror", lambda e: errors.append(str(e)))
        denied.add_init_script(
            "Object.defineProperty(window, 'localStorage', { get() { throw new Error('denied'); } });"
        )
        _loaded(denied, url)
        assert denied.evaluate(THEME) == [None, "#111418"], "the system's choice"
        denied.locator("#theme").click()
        assert denied.evaluate(THEME) == ["light", "#f4f5f7"] and errors == [], errors


    @pytest.mark.browser
    def test_the_seeds_drawer_filters_from_the_left(board_url, chromium) -> None:
        """450 R10: the register opens from the left; its pills show every seed, those ready to build
        or those needing a decision, by `status`'s groups, the waiting seeds under All alone, and the
        pill chosen holds across a poll; Next up is boxed with a Copy button."""
        root, url = board_url
        page = chromium.new_page(viewport={"width": 1280, "height": 900})
        st = _loaded(page, url)
        page.locator("#seeds").click()
        drawer = page.locator("#drawer")
        assert "left" in drawer.get_attribute("class").split()
        assert drawer.bounding_box()["x"] == 0
        rows = [r for g in st["register"]["groups"] for r in g["items"]]
        for key in ("ready", "decide", "all"):
            page.locator(f'[data-filter="{key}"]').click()
            assert page.locator(f'[data-filter="{key}"]').get_attribute("aria-pressed") == "true"
            want = [r["id"] for r in rows if key == "all" or r["group"] == key]
            assert want, key
            got = page.locator("#d-doc .seed-group .seed-row .num").all_inner_texts()
            assert got == want, (key, got)
            assert page.locator("#d-doc .seed-waiting").count() == (key == "all"), key
        assert 'After: "Reopen saved drafts"' in page.locator("#d-doc .seed-waiting").inner_text()

        page.locator('[data-filter="decide"]').click()
        old = page.locator('[data-filter="decide"]').element_handle()
        name = "006-draft-purge"
        folder = next(root.glob(f".claude/worktrees/{name}/.sdlc/work/{name}"))
        (folder / "notes.md").write_text("# Notes\n", encoding="utf-8", newline="\n")
        page.wait_for_function("(el) => !el.isConnected", arg=old)
        assert page.locator('[data-filter="decide"]').get_attribute("aria-pressed") == "true"

        box = page.locator("#d-doc .next-box")
        assert st["register"]["next"]["command"] in box.inner_text()
        box.locator("button.copy").click()
        page.wait_for_function("() => /Cop(ied|y failed)/.test(document.querySelector('.copy').textContent)")


    @pytest.mark.browser
    def test_the_change_drawer_groups_its_files(board_url, chromium) -> None:
        """450 R11: a change's drawer heads with its id, mode, tier, stage, rounds and next step, and
        groups its files, the earlier review rounds folded behind one button, each file saying its
        note in words."""
        root, url = board_url
        page = chromium.new_page(viewport={"width": 1280, "height": 900})
        _loaded(page, url)
        name = "014-draft-notify"
        page.locator(f'.card[data-change="{name}"]').click()
        meta = page.locator("#d-meta").inner_text()
        for word in ("014", "factory", "T1", "stage: build", "2 rounds"):
            assert word in meta, (word, meta)
        assert "next:" in page.locator("#d-needs").inner_text()
        heads = page.evaluate(
            "() => [...document.querySelectorAll('#d-files h5, #d-files .fold-files')].map((n) => n.textContent)"
        )
        assert heads == ["Documents", "Build", "Review round 2", "▸ Earlier rounds (2)", "Runs"], heads
        early = page.locator('#d-files button[data-path="reviews/round-1/code.md"]')
        assert early.is_hidden()
        fold = page.locator("#d-files .fold-files")
        assert fold.get_attribute("aria-expanded") == "false"
        fold.click()
        assert early.is_visible() and fold.get_attribute("aria-expanded") == "true"
        assert "CHANGES 1" in early.inner_text()
        gate = page.locator('#d-files button[data-path="build/round-1.gate.md"]')
        assert "FAIL→PASS" in gate.inner_text()
        assert page.locator("#d-files .tone[aria-hidden='true']").count() == page.locator(
            "#d-files button[data-path]"
        ).count()
        gate.click()
        assert gate.get_attribute("aria-current") == "true"
        assert early.get_attribute("aria-current") == "false"
    EOF
    uv run --group dev ruff format tests/test_board_browser.py tests/test_board.py tests/test_modules.py scripts/board.py scripts/factory_records.py && uv run --group dev ruff check tests/test_board_browser.py tests/test_board.py tests/test_modules.py scripts/board.py scripts/factory_records.py
Exit: 1
Output:
    393 |         labels = page.evaluate(
    394 |             "() => [...document.querySelectorAll('#board section.col')].map((s) => s.getAttribute('aria-label'))"
        |                                                                                                     ^^^^^^^^^^^^^
    395 |         )
    396 |         assert labels == ORDER, (width, labels)
        |

    E501 Line too long (109 > 100)
       --> tests/test_board_browser.py:559:101
        |
    557 |     assert "next:" in page.locator("#d-needs").inner_text()
    558 |     heads = page.evaluate(
    559 |         "() => [...document.querySelectorAll('#d-files h5, #d-files .fold-files')].map((n) => n.textContent)"
        |                                                                                                     ^^^^^^^^^
    560 |     )
    561 |     assert heads == ["Documents", "Build", "Review round 2", "▸ Earlier rounds (2)", "Runs"], heads
        |

    Found 4 errors.
    1 unsafe fix available with `--fix --unsafe-fixes`.

### Call 58

Command:
    grep -n "querySelectorAll('#d-files h5" -B1 -A2 tests/test_board_browser.py
Exit: 0
Output:
    342-  .map((s) => [s.getAttribute('aria-label'), s.id])"""
    343:HEADS = """() => [...document.querySelectorAll('#d-files h5, #d-files .fold-files')]
    344-  .map((n) => n.textContent)"""
    345-ORDER = ["Needs you", "Stalled", "Planned", "Designing", "Building", "Ready", "Landing"]
    --
    556-    heads = page.evaluate(
    557:        "() => [...document.querySelectorAll('#d-files h5, #d-files .fold-files')].map((n) => n.textContent)"
    558-    )
    559-    assert heads == ["Documents", "Build", "Review round 2", "▸ Earlier rounds (2)", "Runs"], heads

### Call 59

Command:
    uv run --group dev ruff format tests/test_board_browser.py && uv run --group dev ruff check tests/test_board_browser.py tests/test_board.py tests/test_modules.py scripts/board.py scripts/factory_records.py && git diff --stat
Exit: 0
Output:
    1 file reformatted
    All checks passed!
     scripts/board.html            | 691 ++++++++++++++++++++++++++++++++++--------
     scripts/board.py              |  52 +++-
     scripts/factory_records.py    | 105 +++++++
     tests/fixtures/board/build.sh |  21 +-
     tests/test_board.py           | 320 ++++++++++++++++++-
     tests/test_board_browser.py   | 249 ++++++++++++++-
     tests/test_modules.py         |  22 ++
     7 files changed, 1315 insertions(+), 145 deletions(-)
    [This command modified 1 file you've previously read: tests/test_board_browser.py. Call Read before editing.]

### Call 60

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board_browser.py
Exit: 1
Output:
            assert n and page.locator(".card-body[hidden]").count() == 0, "expanded on a fresh page"
            assert page.locator(".card-line:not([hidden])").count() == 0
            assert page.locator("#collapse-all").get_attribute("aria-pressed") == "false"

            page.locator("#collapse-all").click()
            assert page.locator("#collapse-all").get_attribute("aria-pressed") == "true"
            assert page.locator(".card-body[hidden]").count() == n
            assert page.locator(".card-wrap > details.fold:not([hidden])").count() == 0
            lines = page.locator(".card-line")
    >       assert lines.count() == n and all(lines.nth(i).is_visible() for i in range(n))
    E       AssertionError: assert (18 == 18 and False)
    E        +  where 18 = count()
    E        +    where count = <Locator frame=<Frame name= url='http://127.0.0.1:49856/'> selector='.card-line'>.count
    E        +  and   False = all(<generator object test_cards_collapse_and_expand.<locals>.<genexpr> at 0x10a8ca6c0>)

    tests/test_board_browser.py:449: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board_browser.py::test_the_header_reads_in_order - Assertio...
    FAILED tests/test_board_browser.py::test_cards_collapse_and_expand - Assertio...
    2 failed, 13 passed in 74.14s (0:01:14)

### Call 61

Command:
    grep -n "state-link\|\.states\|card-line\|LINKS =" scripts/board.html tests/test_board_browser.py | head -40
Exit: 0
Output:
    scripts/board.html:67:.states { display: flex; flex-wrap: wrap; gap: 6px; margin-left: auto; }
    scripts/board.html:68:.state-link {
    scripts/board.html:73:.state-link:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
    scripts/board.html:74:.state-link .n { font-variant-numeric: tabular-nums; font-weight: 600; }
    scripts/board.html:75:.state-link[data-col="needs-you"] { color: var(--stop); background: var(--stop-bg); font-weight: 600; }
    scripts/board.html:76:.state-link[data-col="stalled"] { color: var(--stall); background: var(--stall-bg); font-weight: 600; }
    scripts/board.html:77:.state-link[data-col="ready"] { color: var(--accent); background: var(--ready-bg); }
    scripts/board.html:78:.state-link[data-col="landing"] { color: var(--land); background: var(--land-bg); }
    scripts/board.html:205:.card-line { display: flex; gap: 8px; align-items: center; min-width: 0; margin-top: 2px; }
    scripts/board.html:206:.card-line .foot-end { margin-left: auto; flex: none; }
    scripts/board.html:823:    h("div", { class: "card-line", hidden: true }, pill, h("span", { class: "foot-end" }, clock(), cost())),
    scripts/board.html:1134:  $("states").replaceChildren(...columnOrder().map((col) => h("a", { class: "state-link",
    scripts/board.html:1181:    wrap.querySelector(".card-line").hidden = !closed;
    tests/test_board_browser.py:339:LINKS = """() => [...document.querySelectorAll('#states a')]
    tests/test_board_browser.py:441:    assert page.locator(".card-line:not([hidden])").count() == 0
    tests/test_board_browser.py:448:    lines = page.locator(".card-line")
    tests/test_board_browser.py:452:    pill = page.locator('.card[data-change="006-draft-purge"] .card-line .pill')

### Call 62

Command:
    sed -n 60,80p scripts/board.html; grep -n "\[hidden\]" scripts/board.html; sed -n 1170,1190p scripts/board.html; sed -n 335,345p tests/test_board_browser.py
Exit: 0
Output:
        const chevron = wrap.querySelector(".chev");
        chevron.setAttribute("aria-expanded", String(!closed));
        chevron.textContent = closed ? "▸" : "▾";
      }
      $("collapse-all").setAttribute("aria-pressed", String(collapsedAll));
    }

    function themeNow() {
      return document.documentElement.getAttribute("data-theme") || (DARK.matches ? "dark" : "light");

    # ---------------------------------------------------------------- 450: the redesign

    STATE = "() => fetch('/state.json').then((r) => r.json())"
    LINKS = """() => [...document.querySelectorAll('#states a')]
      .map((a) => [a.innerText, a.getAttribute('href')])"""
    SECTIONS = """() => [...document.querySelectorAll('#board section.col')]
      .map((s) => [s.getAttribute('aria-label'), s.id])"""
    HEADS = """() => [...document.querySelectorAll('#d-files h5, #d-files .fold-files')]
      .map((n) => n.textContent)"""
    ORDER = ["Needs you", "Stalled", "Planned", "Designing", "Building", "Ready", "Landing"]

### Call 63

Command:
    sed -n 425,470p tests/test_board_browser.py
Exit: 0
Output:
        assert lines.count() == n and all(lines.nth(i).is_visible() for i in range(n))
        heights = [lines.nth(i).bounding_box()["height"] for i in range(n)]
        assert max(heights) < 30, f"one line each: {heights}"
        pill = page.locator('.card[data-change="006-draft-purge"] .card-line .pill')
        assert pill.inner_text().startswith("stopped: "), pill.inner_text()

        name = "014-draft-notify"
        chevron = page.locator(f'.chev[data-toggle="{name}"]')
        assert chevron.get_attribute("aria-expanded") == "false"
        assert chevron.get_attribute("aria-label") == f"Details of {name}"
        chevron.click()
        assert page.evaluate("() => document.getElementById('drawer').hidden"), "no drawer"
        assert chevron.get_attribute("aria-expanded") == "true"
        assert page.locator(f'.card[data-change="{name}"] .card-body').is_visible()
        assert page.locator(".card-body[hidden]").count() == n - 1, "that card alone"

        page.locator("#collapse-all").click()
        assert page.locator(".card-body[hidden]").count() == 0, "expand all"
        page.locator("#collapse-all").click()
        assert page.locator(".card-body[hidden]").count() == n, "the override was cleared"

### Call 64

Command:
    cat > /tmp/450-dbg.py <<'EOF'
    import sys
    sys.path.insert(0, "tests")
    EOF
    grep -n "def board_url\|def chromium\|def _loaded" -A12 tests/test_board_browser.py | head -60
Exit: 0
Output:
    69-        except sync_api.Error as e:
    70-            # Headless runs its own build, so only a launch says whether the one it needs is here.
    71-            if "Executable doesn't exist" not in str(e):
    72-                raise
    73-            pytest.skip(f"Chromium isn't installed: {INSTALL}")
    74-        try:
    --
    349:def _loaded(page, url: str) -> dict:
    350-    """`url` opened in `page` once its first poll has drawn the board and the register's count;
    351-    the state it drew from."""
    352-    page.set_default_timeout(PATIENT)
    353-    page.goto(url)
    354-    page.locator("#col-needs-you").wait_for()
    355-    page.wait_for_function("() => document.getElementById('seeds').getAttribute('aria-label')")
    356-    return page.evaluate(STATE)
    357-
    358-
    359-def _counts(st: dict) -> dict[str, int]:
    360-    """Each column's cards in `st`, seed drafts counted under Designing as the column shows them."""
    361-    counts = {key: sum(c["column"] == key for c in st["changes"]) for key in KEYS}

### Call 65

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board_browser.py::test_cards_collapse_and_expand tests/test_board_browser.py::test_the_header_reads_in_order 2>&1 | grep -E "Error|unseen|assert|passed|failed" | head -20
Exit: 0
Output:
            assert n and page.locator(".card-body[hidden]").count() == 0, "expanded on a fresh page"
            assert page.locator(".card-line:not([hidden])").count() == 0
            assert page.locator("#collapse-all").get_attribute("aria-pressed") == "false"
            assert page.locator("#collapse-all").get_attribute("aria-pressed") == "true"
            assert page.locator(".card-body[hidden]").count() == n
            assert page.locator(".card-wrap > details.fold:not([hidden])").count() == 0
            unseen = [
    >       assert lines.count() == n and not unseen, unseen
    E       AssertionError: ['001-draft-labels', '002-draft-history']
    E       assert (18 == 18 and not ['001-draft-labels', '002-draft-history'])
    tests/test_board_browser.py:454: AssertionError
    1 failed, 1 passed in 10.54s

### Call 66

Command:
    grep -n "shipped\|done-fold\|<details\|\"details\"" scripts/board.html | head -30
Exit: 0
Output:
    214:   <details> nor a second button can sit inside the card's button, so they share one wrapper. */
    426:  { key: "landing", label: "Landing", who: "being shipped, or committed and on its way to the base" },
    731:  return h("details", { class: "fold", "data-fold": key },
    836:// (shipped, dropped) it is history.
    840:    : c.stage === "shipped" || c.stage === "dropped" ? `was ${c.decision}` : null;
    1094:  // A shipped or dropped change waits on close: no longer open, though its card stays.
    1095:  const openCount = st.changes.filter((c) => c.stage !== "shipped" && c.stage !== "dropped").length;

### Call 67

Command:
    ls tests/fixtures/board/changes/; grep -n "stage\|column" tests/fixtures/board/changes/00[12]*/intent.md | head; grep -n "\.col\b\|\.col {\|\.cards {\|overflow" scripts/board.html | head -20
Exit: 0
Output:
    101:.col { min-width: 0; scroll-margin-top: 96px; }
    102:.cards { display: grid; gap: 8px; align-items: start; }
    104:.col.needs-you .cards { grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); }
    106:.col-head {
    110:.col-head h2 { margin: 0; font-size: 13px; text-transform: uppercase; letter-spacing: .04em; }
    111:.col-head .who { grid-column: 1 / -1; grid-row: 2; color: var(--muted); font-size: 12px; }
    112:.col-head .count { grid-column: 2; grid-row: 1; color: var(--muted); font-size: 12px; }
    113:.col.needs-you .col-head h2 { color: var(--stop); }
    114:.col.stalled .col-head h2 { color: var(--stall); }
    115:.col.ready .col-head h2 { color: var(--accent); }
    116:.col.landing .col-head h2 { color: var(--land); }
    136:.gate-ran { font-size: 11px; color: var(--muted); overflow-wrap: anywhere; }
    167:.m-words { color: var(--muted); overflow-wrap: anywhere; }
    178:  min-width: 0; overflow-wrap: anywhere;
    183:.title { margin: 4px 0 6px; overflow-wrap: anywhere; }
    186:.next code { font-size: 12px; overflow-wrap: anywhere; }
    188:  margin-top: 6px; font-size: 12px; font-weight: 600; color: var(--stop); overflow-wrap: anywhere;
    191:.flag { font-size: 12px; color: var(--stop); margin-top: 6px; overflow-wrap: anywhere; }
    193:.state { font-size: 12px; color: var(--muted); margin-top: 6px; overflow-wrap: anywhere; }
    209:  overflow: hidden; text-overflow: ellipsis; white-space: nowrap; min-width: 0;

### Call 68

Command:
    grep -n "R8" -A6 .sdlc/work/450-board-redesign/spec.md | head -30; sed -n 800,830p scripts/board.html
Exit: 0
Output:
        h("div", { class: "foot" },
          h("div", { class: "next" }, "next: ", h("code", {}, c.next)),
          h("span", { class: "foot-end" }, clock(), cost())));
      const button = h("button", { class: `card ${c.column}`, type: "button", "data-change": c.change },
        h("div", { class: "card-top" },
          h("span", { class: "num" }, c.id),
          h("span", { class: `badge ${c.mode}` }, factory ? "factory" : "by hand"),
          badges,
          // What the gate ran and how it ended, so the badge never claims the gate is only tests.
          c.gate && c.gate.current && c.gate.command ? h("span", { class: "gate-ran" },
            `${c.gate.command}: ${c.gate.summary ? c.gate.summary + ", " : ""}exit ${c.gate.exit}`) : null),
        h("div", { class: "title" }, c.title.replace(/^\d+\s*—\s*/, "") || c.slug),
        h("div", { class: "card-line", hidden: true }, pill, h("span", { class: "foot-end" }, clock(), cost())),
        body);
      const folds = [
        folded.length ? fold(c.change, plural(folded.length, "problem"), folded) : null,
        reasons.length > 1 ? fold(`${c.change} early`, `${plural(reasons.length, "reason")} it stopped early`, reasons) : null,
      ].filter(Boolean);
      // The chevron sits beside the card's button, never in it: a button holds no other (450 R8).
      const chevron = h("button", { class: "chev", type: "button", "data-toggle": c.change,

### Call 69

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board_browser.py::test_cards_collapse_and_expand
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 5.65s

### Call 70

Command:
    mkdir -p /tmp/450-shots && cat > /tmp/450-shots/shoot.py <<'EOF'
    import importlib.util, subprocess, sys, threading, tempfile
    from pathlib import Path
    ROOT = Path(sys.argv[1])
    FIX = ROOT / "tests/fixtures/board"
    root = Path(tempfile.mkdtemp()) / "drafts"
    subprocess.run(["sh", str(FIX / "build.sh"), str(FIX / "changes"), str(root)], check=True, capture_output=True)
    spec = importlib.util.spec_from_file_location("s", ROOT / "scripts/sdlc.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    server = m._load_board().serve(root, 0)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_address[1]}/"
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, w, scheme in [("wide-light", 1440, "light"), ("wide-dark", 1440, "dark"), ("phone", 390, "light")]:
            pg = b.new_page(viewport={"width": w, "height": 900}, color_scheme=scheme)
            pg.goto(url); pg.locator("#col-needs-you").wait_for(); pg.wait_for_timeout(500)
            pg.screenshot(path=f"/tmp/450-shots/{name}.png", full_page=(name != "phone"))
            if name == "wide-light":
                pg.locator("#collapse-all").click(); pg.screenshot(path="/tmp/450-shots/collapsed.png", full_page=True)
                pg.locator("#collapse-all").click()
                pg.locator('.card[data-change="014-draft-notify"]').click(); pg.wait_for_timeout(500)
                pg.screenshot(path="/tmp/450-shots/drawer.png")
                pg.keyboard.press("Escape"); pg.locator("#seeds").click(); pg.wait_for_timeout(500)
                pg.screenshot(path="/tmp/450-shots/seeds.png")
        b.close()
    server.shutdown()
    EOF
    uv run --group dev python /tmp/450-shots/shoot.py "$PWD" && ls /tmp/450-shots
Exit: 0
Output:
    collapsed.png
    drawer.png
    phone.png
    seeds.png
    shoot.py
    wide-dark.png
    wide-light.png

### Call 71

Command:
    grep -n "\.fname\|\.fnote\|\.files \|\.files button\|\.card-line\|^\.pill" scripts/board.html
Exit: 0
Output:
    286:.files h5, .files .fold-files {
    290:.files button {
    295:.files button.fold-files { font-family: inherit; }
    296:.files button[aria-current="true"] { background: var(--chip); color: var(--accent); }
    297:.files .fname { min-width: 0; flex: 1; }
    298:.files .fnote { flex: none; font-size: 11px; color: var(--muted); }
    299:.files .fnote.pass { color: var(--pass); }
    300:.files .fnote.changes { color: var(--changes); }
    301:.files .fnote.stop { color: var(--stop); }
    302:.files .tone { flex: none; width: 7px; height: 7px; border-radius: 50%; background: var(--line); align-self: center; }
    303:.files .tone.pass { background: var(--pass); }
    304:.files .tone.changes { background: var(--changes); }
    305:.files .tone.stop { background: var(--stop); }
    346:  .files { width: auto; max-height: 30vh; border-right: 0; border-bottom: 1px solid var(--line); }
    357:.pills { display: flex; flex-wrap: wrap; gap: 6px; margin: 0 0 12px; }
    358:.pill-btn {
    362:.pill-btn[aria-pressed="true"] { background: var(--accent); border-color: var(--accent); color: var(--accent-ink); }
    363:.pill-btn:focus-visible, .copy:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
    1181:    wrap.querySelector(".card-line").hidden = !closed;
    1244:    ? h("div", { class: "md" }, renderMarkdown(doc.text, { base: doc.path, files: open ? open.files : [] }))

### Call 72

Command:
    sed -n 205,212p scripts/board.html; sed -n 288,295p scripts/board.html
Exit: 0
Output:
    .card-line { display: flex; gap: 8px; align-items: center; min-width: 0; margin-top: 2px; }
    .card-line .foot-end { margin-left: auto; flex: none; }
    .pill {
      font-size: 11px; padding: 1px 8px; border-radius: 99px; background: var(--chip); color: var(--ink);
      overflow: hidden; text-overflow: ellipsis; white-space: nowrap; min-width: 0;
    }
    .pill.pill-needs { background: var(--stop-bg); }
    .pill.pill-stall { background: var(--stall-bg); }
      text-transform: uppercase; color: var(--muted);
    }
    .files button {
      display: flex; gap: 6px; align-items: baseline; width: 100%; text-align: left;
      font: 12px/1.4 ui-monospace, Menlo, monospace; background: none; border: 0; color: var(--ink);
      padding: 4px 12px; cursor: pointer; overflow-wrap: anywhere;
    }
    .files button.fold-files { font-family: inherit; }

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text()
    old1 = ".card-line .foot-end { margin-left: auto; flex: none; }\n"
    new1 = (".card-line .pill { flex: none; max-width: 60%; }\n"
            ".card-line .foot-end {\n  margin-left: auto; flex: 0 1 auto; min-width: 0;\n"
            "  overflow: hidden; text-overflow: ellipsis; white-space: nowrap;\n}\n")
    old2 = "  display: flex; gap: 6px; align-items: baseline; width: 100%; text-align: left;\n"
    new2 = "  display: flex; flex-wrap: wrap; gap: 0 6px; align-items: baseline; width: 100%; text-align: left;\n"
    old3 = ".files .fname { min-width: 0; flex: 1; }\n.files .fnote { flex: none; font-size: 11px; color: var(--muted); }\n"
    new3 = ".files .fname { min-width: 0; flex: 1 1 auto; }\n.files .fnote { margin-left: auto; font-size: 11px; color: var(--muted); }\n"
    for o, n in ((old1, new1), (old2, new2), (old3, new3)):
        assert s.count(o) == 1, o
        s = s.replace(o, n)
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev python /tmp/450-shots/shoot.py "$PWD"
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 15, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'

### Call 74

Command:
    cat > /tmp/450-shots/css.py <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text()
    old1 = ".card-line .foot-end { margin-left: auto; flex: none; }\n"
    new1 = (".card-line .pill { flex: none; max-width: 60%; }\n"
            ".card-line .foot-end {\n  margin-left: auto; flex: 0 1 auto; min-width: 0;\n"
            "  overflow: hidden; text-overflow: ellipsis; white-space: nowrap;\n}\n")
    old2 = "  display: flex; gap: 6px; align-items: baseline; width: 100%; text-align: left;\n"
    new2 = "  display: flex; flex-wrap: wrap; gap: 0 6px; align-items: baseline; width: 100%; text-align: left;\n"
    old3 = ".files .fname { min-width: 0; flex: 1; }\n.files .fnote { flex: none; font-size: 11px; color: var(--muted); }\n"
    new3 = ".files .fname { min-width: 0; flex: 1 1 auto; }\n.files .fnote { margin-left: auto; font-size: 11px; color: var(--muted); }\n"
    for o, n in ((old1, new1), (old2, new2), (old3, new3)):
        assert s.count(o) == 1, o
        s = s.replace(o, n)
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev python /tmp/450-shots/css.py && uv run --group dev python /tmp/450-shots/shoot.py "$PWD"
Exit: 0
Output:
    (Bash completed with no output)

### Call 75

Command:
    grep -n "^\.card-wrap {" scripts/board.html
Exit: 0
Output:
    219:.card-wrap { position: relative; margin: 0 0 8px; }

### Call 76

Command:
    uv run --group dev python /tmp/450-shots/shoot.py "$PWD"
Exit: 0
Output:
    (Bash completed with no output)

### Call 77

Command:
    sed -n '/R16/,/^## /p' .sdlc/work/450-board-redesign/spec.md; grep -n "R7\. " -A8 .sdlc/work/450-board-redesign/spec.md; grep -n "Verification" -A15 .sdlc/work/450-board-redesign/spec.md | head -30
Exit: 0
Output:
    21-   - `started` is the earliest `started` among `runs/costs.jsonl`'s timed rows (`factory_records.timed_rows()`). With none, it is `builder_started()`.
    22-   - `ended` is set only at `test`, `shipped` or `dropped` when there is a decision. It is the latest `ended` of an `approver` row that began before the run's first landing step (`land_sinces()` of `runs/land-times.jsonl`). This is the m
    23-   - `elapsed` is whole seconds from `started` to `ended`, or to the state's `at` while `ended` is null.
    24-   - `run` is null on a card built by hand, and on a factory card with neither source.
    25-   - The reader is a new `factory_records.run_span()`. It reads no clock, and `board.py` computes `elapsed`.
    26-   - Check: a new `tests/test_board.py` test writes costs rows, land times and a decision, then asserts each case: no rows, rows only, decided, decided with a landing approver row after the landing began (that row is excluded), and a car
    27-2. R2. Every card gets a `file_notes` field mapping a path in its `files` to `{note, tone}`. `tone` is `pass`, `changes`, `stop` or null. `files` keeps its shape, a sorted list of path strings. Notes by file kind:
    28-   - A review reply under `reviews/round-<n>/` or `reviews/land-<n>/`: its `VERDICT:` word (`PASS`, `CHANGES <count>`, or `UNRUN` for a reply the `runs/unrun` note lists). A reply with no verdict gets the note `no verdict` and tone `stop
    29-   - `verified.md`: `kept <k> · dropped <d>`.
    --
    164:## Verification
    165-
    166-- `./check.sh` is green. It covers ruff, the formatter, the whole suite with the R1–R15 tests, and `claude plugin validate --strict`. The browser tests run there when Chromium is installed (`uv run --group dev playwright install --only-
    167-- `uv run --group dev pytest tests/test_board.py tests/test_board_browser.py tests/test_modules.py tests/test_stalled.py tests/test_feature_map.py -q` passes, with no browser test skipped on a machine with Chromium.
    168-- `sh -c "$(sed -n '/^## Board docs/,/^## /p' checks.md | sed -n '/^```sh/,/^```/p' | sed '1d;$d')"` exits 0, or `/sdlc:ship` and the landing's `accept` rerun the section.
    169-- The person's checks, which no requirement rests on:
    170-  - The factory's `ui` and `ux` passes read the fixture's screenshots (`[ui] shoot`, waiting for `.col`). They should show the attention band with a stalled card, the strip with a Waiting on others row, a card with `plan:` and the clock
    171-  - Serve the fixture (`tests/fixtures/board/serve.sh`) and look at it in light and dark, collapsed and expanded, at desktop and phone width. Check the seeds drawer's three pills, Copy, and the change drawer's folded rounds. Record what
    172-  - Once change 449 is on the base, the strip shows `cpu <load>/<cores>`. Whichever of 448, 449 and this change lands second carries the other's `board.html` lines over.
    173-

### Call 78

Command:
    grep -n -i "board" docs/REFERENCE.md | head -40; echo ---; grep -n -i "board\|strip\|slots in use" plugins/factory/MACHINE.md plugins/factory/README.md | head -40; echo ---; grep -n -i "board" docs/FEATURES.md | head
Exit: 0
Output:
    plugins/factory/README.md:705:  the repo (a design, a board, a document), you can give the version you approved, and the line
    plugins/factory/README.md:764:instructions*, the board in a band of its own, `start` the lines naming its change or seed, and
    plugins/factory/README.md:791:sees it. Until you read it, the card sits in Needs you on the board and under `/sdlc:status`'s
    plugins/factory/README.md:877:                                written by hold, read by start, the landing, status and the board
    plugins/factory/README.md:893:                                by hand; the board shows each reply it lists as unrun
    plugins/factory/README.md:942:  runs/step.md                  the step the supervisor's last reading named, for the board's
    plugins/factory/README.md:952:                                and the board, which call the change Stalled past ten minutes
    plugins/factory/README.md:960:board only try them, read-only.
    plugins/factory/README.md:1295:`land-verdicts`), each landing step recorded as it starts in `runs/land-step.md` for the board's
    ---
    7:review pass, skill, board column or trailer the code fixes with no entry here fails it. Every
    28:  board["The board"]
    41:  board --> stages
    42:  board --> docs
    81:- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*), kept by `factory.py instruct` in the supervisor ledger, `sdlc-factory-supervisor.jsonl` in the git
    109:- **`/sdlc:dashboard`**: opens the board in a browser. Specified: `skills/dashboard/SKILL.md`. Depends on: `Planned`.
    162:## The board
    164:- **`Planned`**: an intent, nothing built. Specified: `scripts/board.html`. Depends on: `stage: plan`.
    165:- **`Designing`**: a Tier 2's spec being written. Specified: `scripts/board.html`. Depends on: `stage: design`.
    166:- **`Building`**: code, by hand or in a factory's rounds. Specified: `scripts/board.html`. Depends on: `stage: build`.

### Call 79

Command:
    sed -n 920,960p docs/REFERENCE.md; echo ----; sed -n 978,1135p docs/REFERENCE.md; echo ----; sed -n 1165,1185p docs/REFERENCE.md
Exit: 0
Output:
    was. Its check runs with `SDLC_CPUS`, a gate's share of the machine. Without the factory it takes
    no slot, reads no memory and is told every core. With it, the hand gate waits its turn in the factory's gate queue as a
    `normal` gate, ranked by the open changes waiting on its change and by how long it has waited,
    behind any landing's gate. It prints its place after its waiting line (`NNN-slug: place 2 in line
    for 7 gate slots (normal; 0 open changes wait on it; waited 12s)`), and `/sdlc:status` lists the
    whole line under `Gate queue`, each step's kind and weight with it, and why it waits (`slots
    full`, `memory pressure`, `cores busy`, or `cause unknown` for a step that doesn't say), while
    any step waits (`plugins/factory/README.md`, *The gate queue*). While any step holds
    slots, `status` also prints `Machine: <used> of <slots> slots in use (…); slots by measured fit <n>,
    by fixed weight <n>`. The board shows the same line as a
    strip above its columns, headed by the pool in use: `8 of 10 slots in use (gate 7, agent 1);
    slots by measured fit 0, by fixed weight 8 · memory: no pressure at <time>`, from the holds the running steps keep, a hand gate's among them, and the memory
    reading the last wait decided on. A card whose change has a step in the line says `waiting for
    the machine: place 2 · agent · 3m · slots full`. The board and `status` only read the queue, the
    holds and the reading: they make, take or remove none.

    A change may keep its **acceptance checks** in `.sdlc/work/NNN-slug/checks.md`: proof that only a
    deliberate revert could break, which the suite shouldn't carry forever. Each `## ` section is one
    check holding one `sh` block, which passes when it exits 0 within 300 seconds and leaves the
    working tree as it found it. `sdlc.py checks NNN` lists them and runs nothing; `sdlc.py accept NNN`

### Call 80

Command:
    sed -n 90,125p plugins/factory/MACHINE.md; echo ----; sed -n 460,475p plugins/factory/README.md; echo ----; sed -n 160,185p docs/FEATURES.md; grep -n "slots in use" tests/*.py | head
Exit: 0
Output:
    ## Tracking documents

    - **`intent.md`**: why a change is worth making, in its originator's words; every tiered change has one. Specified: `templates/intent.md`. Depends on: nothing.
    - **`spec.md`**: a Tier 2's numbered testable requirements and design. Specified: `templates/spec.md`. Depends on: `intent.md`.
    - **`plan.md`**: a Tier 2's files, work order, tests and rollback, written after reading the code. Specified: `templates/plan.md`. Depends on: `spec.md`.
    - **`notes.md`**: free-form notes; an unticked line is left undone, and ship carries or drops each. Specified: `templates/notes.md`. Depends on: `change`.
    - **`findings.md`**: what ship's review found and what was done about each. Specified: `templates/findings.md`. Depends on: `finding`.
    - **`checks.md`**: a change's acceptance checks, each a block ship reruns before it commits, and the factory landing reruns through `factory.py accept`, before its commit unless the build's `precheck` already passed it on the change as it s
    - **`decisions.md`**: a factory change's ledger of decisions, blocking and assumed, and the person's answers. Specified: `plugins/factory/README.md`. Depends on: `factory`.
    - **`inbox.md`**: the register: every seed, ranked, committed alone on the base branch. Specified: `templates/inbox.md`. Depends on: `seed`.
    - **`process doc`**: the host's answers to the process guide: its tiers, stages and gates. Specified: `guide/process.md`. Depends on: nothing.
    tests/test_board_browser.py:308:    place, kind, wait and cause; the band above the columns says the slots in use."""
    tests/test_board_browser.py:330:        assert re.search(r"\d+ of \d+ slots in use", strip.inner_text()), strip.inner_text()
    tests/test_board_browser.py:422:    assert re.search(r"\d+ of \d+ slots in use", strip.inner_text()), strip.inner_text()
    tests/test_board.py:4720:    for words in ("slots full", "memory pressure", "cause unknown", "slots in use"):
    tests/test_board.py:5046:        "Machine8 of 10 slots in use (gate 7, agent 1); slots by measured fit 0, "
    tests/test_board.py:5050:    assert texts[3] == "Machine0 of 0 slots in use · no memory reading yet", texts[3]
    tests/test_gate_queue.py:958:    """366 R13: while a hold is live, `status` prints the slots in use, by kind, and how many
    tests/test_gate_queue.py:969:    assert line == (f"■ Machine: 3 of {slots} slots in use (gate 2, agent 1); "

### Call 81

Command:
    grep -n "board\|def test_\|Specified" tests/test_feature_map.py | head -50
Exit: 0
Output:
    33:SPECIFIED_RE = re.compile(r"Specified: `([^`]+)`\.")
    73:    terms |= set(COLUMN_RE.findall(_text(ROOT / "scripts" / "board.html")))
    79:def test_every_fixed_term_has_an_entry() -> None:
    80:    """R11: a stage, tier, impact, nit cost or value, review pass, skill, board column or trailer
    89:def test_the_feature_map_points_at_real_things() -> None:
    90:    """R12: every entry's `Specified:` path exists, every `Depends on:` term is another entry's,
    95:        assert spec, f"{term}: no Specified: path"
    110:def test_every_overlap_marker_parses() -> None:
    113:    a clause not right before `Specified:`, and a built-in named twice on one entry."""
    122:    line = "- **`x`**: y. Overlaps: {}. Specified: `README.md`. Depends on: nothing."
    126:    late = "- **`x`**: y. Specified: `README.md`. Overlaps: `command:x` (keep). Depends on: z."
    135:def test_the_process_map_holds_every_stage_skill_and_wait() -> None:
    151:def test_the_maps_cite_no_change_and_hold_no_html(path: Path) -> None:
    166:def test_every_ship_pass_and_the_docs_list_have_an_entry() -> None:
    175:def test_every_vocabulary_term_has_an_entry() -> None:
    304:def test_no_doc_uses_a_retired_phrasing(tmp_path: Path) -> None:
    338:def test_no_file_names_a_retired_name(tmp_path: Path) -> None:
    359:def test_agents_md_fits_100_columns() -> None:
    365:def test_tell_and_amend_are_on_both_maps() -> None:
    376:def test_instruct_is_on_both_maps() -> None:

### Call 82

Command:
    sed -n 85,110p tests/test_feature_map.py; sed -n 300,360p tests/test_feature_map.py
Exit: 0
Output:
        names = [
            "uv run --script sdlc.py check --strict", "run `check --strict`",
            "sdlc-factory:verifier", "--task land-verify", "agent 001 --task verify",
            "agents/verifier.md", "prompts/verify.md", "prompts/land-verify.md",
        ]  # fmt: skip
        (tmp_path / "skills" / "x").mkdir(parents=True)
        (tmp_path / "skills" / "x" / "SKILL.md").write_text(
            "\n".join(names) + "\nsdlc.py checks 001\nsdlc.py vet --strict\n", encoding="utf-8"
        )
        found = _retired_names(_prose(tmp_path))
        assert sorted({int(f.split(":")[1]) for f in found}) == list(range(1, len(names) + 1)), found
        assert _retired_names(_prose(ROOT)) == []
        reference = _text(ROOT / RENAME_NOTE[0])
        assert any(line.startswith(RENAME_NOTE[1]) for line in reference.splitlines()), (
            "the note the exemption names is gone: drop the exemption"
        )


    def test_agents_md_fits_100_columns() -> None:
        """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""

### Call 83

Command:
    grep -rn -i "last column\|phone width\|narrow screen\|above its columns\|in the drawer as" docs README.md plugins/factory/*.md skills/dashboard/SKILL.md AGENTS.md | head; grep -n "SEED_FILTERS" -A5 scripts/board.html | head -8; grep -n "function money\|function dur\b\|const dur\|function clock" -A4 scripts/board.html | head -30
Exit: 0
Output:
    plugins/factory/README.md:808:| `reviewer-ui` | how the change looks: theme fit, spacing, contrast, overflow at phone width, from screenshots | no |
    887:const SEED_FILTERS = [["all", "All"], ["ready", "Ready to build"], ["decide", "Needs a decision"]];
    888-// The filter the person chose, held across polls.
    889-let seedFilter = "all";
    890-
    891-// The register as `status` ranks it, from `st.register` alone: the filters, what it recommends
    892-// next with a button that copies its command, then each theme's seeds under the filter and the
    --
    899:    SEED_FILTERS.map(([key, label]) => h("button", { type: "button", class: "pill-btn", "data-filter": key,
    633:function money(cost) {
    634-  if (!cost) return "cost —";
    635-  const mins = cost.duration_ms ? ` · ${Math.round(cost.duration_ms / 60000)} min` : "";
    636-  return `$${cost.usd.toFixed(2)} API-equivalent${mins}`;
    637-}
    --
    657:function dur(seconds) {
    658-  if (seconds < 60) return `${seconds}s`;
    659-  const m = Math.round(seconds / 60);
    660-  return m < 60 ? `${m}m` : `${Math.floor(m / 60)}h ${m % 60}m`;
    661-}

### Call 84

Command:
    grep -n "count opens the register in the drawer" -B3 -A12 docs/REFERENCE.md; grep -n "^Each card gives the change's tier" -A6 docs/REFERENCE.md; grep -n "^any file in the change's folder" -B3 -A4 docs/REFERENCE.md
Exit: 0
Output:
    1112-spec draft yet; it opens nothing, and it goes once `open-seed` opens the change, whose own card
    1113-takes its place, or `seed --discard` removes the folder. A change whose `depends_on:` names an
    1114-open change (one in `/sdlc:status`'s open or Landing lists, not dropped) carries `waits on 288,
    1115-290` on its `/sdlc:status` line and its card. A change `/sdlc-factory:build` held until those land
    1116-(its `runs/held.md`, at `plan` or `design`) stays in Planned or Designing, never Needs you. Its
    1048:Each card gives the change's tier,
    1049-artifacts, open questions, undone notes, findings, how far behind `main` it is, when it was last
    1050-touched, and the command to run next; a change the factory ran on (its folder holds `runs/`) adds
    1051-each round's verdicts, the arbiter's answers, its decisions and what its agents cost, each build
    1052-round labelled `B<n>` (a landing's `L<n>`), and a step
    1053-track of the round under way (build, gate, reviews *n/m*, arbitrate, rework, approve) read from the
    1054-`runs/step.md` its supervisor's `verdicts --record` writes (and `agent --task mend` as it starts:
    1120-290 to land, then builds on its approved run`, and then `/sdlc-factory:build NNN starts its
    1121-approved run, with no question`. A
    1122-click opens
    1123:any file in the change's folder, a markdown file rendered (its text never parsed as HTML; a link
    1124-followed only to the web, in a new tab, or to another file of the change) with a `Raw` toggle for
    1125-its exact text. It writes nothing, answers only `GET` for the page, `/state.json`,
    1126-`/file` (one file inside the folder of a change it shows) and `/autopilot` (the current run's
    1127-`escalations.md` or `summary.md`), refuses a request naming another host,

### Call 85

Command:
    cat > /tmp/450-shots/ref.py <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text(encoding="utf-8")
    edits = [
    ("""touched, and the command to run next; a change the factory ran on (its folder holds `runs/`) adds
    each round's verdicts, the arbiter's answers, its decisions and what its agents cost, each build""",
    """touched, and the command to run next; a change the factory ran on (its folder holds `runs/`) adds
    its run's clock (`run 2h 14m`: from its first agent session to the approver's decision before its
    landing, or to now while it runs), each round's verdicts, the arbiter's answers, its decisions and
    what its agents cost, each build"""),
    ("""header counts the register's open seeds (every ready or waiting idea and bug no open change
    builds, and every open nit, the total of the themes `/sdlc:status` prints), and a click on the
    count opens the register in the drawer as `status --all` ranks and groups it, never ranked
    again: each theme's seeds""",
    """header's Seeds button counts the register's open seeds (every ready or waiting idea and bug no
    open change builds, and every open nit, the total of the themes `/sdlc:status` prints), and a click
    on it opens the register in a drawer from the left as `status --all` ranks and groups it, never
    ranked again. Its filters, `All`, `Ready to build` and `Needs a decision`, each with its count,
    show the seeds of that group, a nit counted ready; the one `status` recommends next is named at
    the top with a Copy button for its command. Under them come each theme's seeds"""),
    ("""click opens
    any file in the change's folder, a markdown file rendered""",
    """click on a card opens its drawer, headed by the change's id, mode, tier, stage, rounds, run's
    clock and cost, then what it needs and its next step. Its files are grouped: Documents, Build,
    the latest review round, earlier rounds folded under `Earlier rounds (N)`, Landing, Runs. Each
    file carries a note read from it, a dot coloured by its tone: a review's verdict (`PASS`,
    `CHANGES 2`, `UNRUN`), the arbiter's `kept 1 · dropped 0`, a decision's `READY` or `ESCALATE`, a
    gate record's attempts (`FAIL→PASS`, or `unvouched` for one the records ledger doesn't vouch for),
    the open decisions, the undone notes and the findings by disposition. A click opens
    any file in the change's folder, a markdown file rendered"""),
    ]
    for old, new in edits:
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/450-shots/ref.py && sed -n 1100,1115p docs/REFERENCE.md
Exit: 0
Output:
    linked to the run's `escalations.md`. It is read from autopilot's state and run lock in the git
    common dir, opened read-only and never created, the lock tried only when the state exists. Once
    the run ends, the band says when and why, with a link to its `summary.md`, for a day; a run whose
    loop died says it was interrupted. A card autopilot opened carries an `autopilot` mark. The
    header's Seeds button counts the register's open seeds (every ready or waiting idea and bug no
    open change builds, and every open nit, the total of the themes `/sdlc:status` prints), and a click
    on it opens the register in a drawer from the left as `status --all` ranks and groups it, never
    ranked again. Its filters, `All`, `Ready to build` and `Needs a decision`, each with its count,
    show the seeds of that group, a nit counted ready; the one `status` recommends next is named at
    the top with a Copy button for its command. Under them come each theme's seeds with their kind, severity or cost, priority, age, `Issue:` and `After:`
    lines and the command that starts each, the command that takes a theme as one change, and
    the seeds still waiting on another, each under its theme; the one `status` recommends next is
    marked, and named at the top. A seed group `/sdlc-factory:build <register id>` is drafting before
    any change exists (its folder under `.sdlc/reports/seeds/`) is a card of its own in Designing, by
    its ids and title, saying whether it is drafting its intent, its spec-writer is running (and for
    how long, until the agent's 3-hour timeout), its draft waits for your yes, or a Tier 2 has no

### Call 86

Command:
    sed -n 891,940p scripts/board.html
Exit: 0
Output:
      }
      return out;
    }

    // A count of seconds as the page shows it, so the render key changes only when what a person
    // sees does: a poll that changes nothing on screen rebuilds nothing, and focus stays put.
    function shownAs(k, v) {
      if (k === "touched_ago") return ago(v);
      if (k === "elapsed") return v === null || v === undefined ? v : dur(v);
      if (k === "fraction") return v === null || v === undefined ? v : Math.round(v * 100);
      if (k === "waited") return v === null || v === undefined ? v : dur(v);
      return v;
    }

    // An autopilot run's band (245), from `st.autopilot` alone: its figures while it runs, how it
    // ended and where its summary is, that it was interrupted, or a quiet line for a state that won't
    // read. Every node by h(), so nothing in the state becomes markup.
    function autopilotBand(a) {
      if (!a) return null;
      if (a.problem) return h("div", { class: "autopilot-band quiet" }, `autopilot: ${a.problem}`);

### Call 87

Command:
    cat > /tmp/450-shots/ref2.py <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text(encoding="utf-8")
    old = """the top with a Copy button for its command. Under them come each theme's seeds with their kind, severity or cost, priority, age, `Issue:` and `After:`
    lines and the command that starts each, the command that takes a theme as one change, and
    the seeds still waiting on another, each under its theme; the one `status` recommends next is
    marked, and named at the top. A seed group"""
    new = """the top with a Copy button for its command. Under them come each theme's seeds with their kind,
    severity or cost, priority, age, `Issue:` and `After:` lines and the command that starts each,
    the one recommended marked, and the command that takes a theme as one change; under `All`, a
    `Waiting` section lists the seeds still waiting on another. A seed group"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/450-shots/ref2.py && grep -n "The board shows the same line as a" -A6 docs/REFERENCE.md
Exit: 0
Output:
    1195:by fixed weight <n>`. The board shows the same line as a
    1196-strip above its columns, headed by the pool in use: `8 of 10 slots in use (gate 7, agent 1);
    1197-slots by measured fit 0, by fixed weight 8 · memory: no pressure at <time>`, from the holds the running steps keep, a hand gate's among them, and the memory
    1198-reading the last wait decided on. A card whose change has a step in the line says `waiting for
    1199-the machine: place 2 · agent · 3m · slots full`. The board and `status` only read the queue, the
    1200-holds and the reading: they make, take or remove none.
    1201-

### Call 88

Command:
    cat > /tmp/450-shots/ref3.py <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text(encoding="utf-8")
    old = """by fixed weight <n>`. The board shows the same line as a
    strip above its columns, headed by the pool in use: `8 of 10 slots in use (gate 7, agent 1);
    slots by measured fit 0, by fixed weight 8 · memory: no pressure at <time>`, from the holds the running steps keep, a hand gate's among them, and the memory
    reading the last wait decided on. A card"""
    new = """by fixed weight <n>`. The board's Machine strip, one row under its header, shows three parts.
    Machine is a meter of the pool's slots, each filled by the kind of step holding it, beside the
    same words, `8 of 10 slots in use (gate 7, agent 1); slots by measured fit 0, by fixed weight 8 ·
    memory: no pressure at <time>`, from the holds the running steps keep, a hand gate's among them,
    and the memory reading the last wait decided on, with `cpu <load>/<cores>` only when that reading
    holds both. Gate queue is one row per waiting step: its place, change, kind, cause and wait, its
    weight, level and dependents on hover. Waiting on others, shown only while a change waits on
    another, is one row per such change: `018 waits on 005`, and `held` for a held build. A card"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/450-shots/ref3.py && echo ok
Exit: 0
Output:
    ok

### Call 89

Command:
    grep -n "MACHINE" tests/*.py | head
Exit: 0
Output:
    tests/conftest.py:146:    agent it starts `SDLC_MACHINE_HELD`, and a `check` a test runs would count it. A test that
    tests/conftest.py:148:    monkeypatch.delenv("SDLC_MACHINE_HELD", raising=False)
    tests/test_archive.py:2741:MACHINE_WAITS = (
    tests/test_archive.py:2758:             **ROUND_GATES, "runs/machine-waits.jsonl": MACHINE_WAITS}  # fmt: skip
    tests/test_archive.py:3354:MACHINE = {"cores": 8, "mem_gb": 16, "arch": "arm64"}
    tests/test_archive.py:3362:    monkeypatch.setattr(sdlc.closing, "machine_facts", lambda: dict(MACHINE))
    tests/test_archive.py:3363:    want = sdlc.metrics.machine_trailer(MACHINE)
    tests/test_archive.py:3414:    line, whole = measured(lambda: dict(MACHINE))
    tests/test_archive.py:3415:    assert line == [sdlc.metrics.machine_trailer(MACHINE)]
    tests/test_archive.py:3416:    assert "machine=" not in coverage(lambda: dict(MACHINE))

### Call 90

Command:
    grep -rn "MACHINE.md" tests/ | head; grep -n "Under that line comes" -B2 -A5 plugins/factory/MACHINE.md
Exit: 0
Output:
    tests/test_gate_queue.py:974:    """443: `plugins/factory/MACHINE.md` quotes `status`'s `Machine` line, the board's strip and
    tests/test_gate_queue.py:977:    page = (ROOT / "plugins" / "factory" / "MACHINE.md").read_text(encoding="utf-8")
    110-  first reading it says `no memory reading yet`.
    111-
    112:Under that line comes `gate queue: N` and one entry per waiting step, in the order freed slots
    113-go to them: its kind and weight, its level, the open changes waiting on it, how long it has
    114-waited, and why it waits. A waiting change's card shows the same as `waiting for the machine:
    115-place … · … · … · <cause>`.
    116-
    117-**`sdlc.py status`** prints the same two things: a `Gate queue` section while anything waits,

### Call 91

Command:
    sed -n 970,1000p tests/test_gate_queue.py
Exit: 0
Output:
        fds = _live_holds(root, held)
        try:
            lines = _status(root, capsys, monkeypatch)
        finally:
            for fd in fds:
                os.close(fd)
        [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
        slots = sdlc.machine_use(root)["slots"]
        line = line.replace(f" of {slots} slots", " of 10 slots")
        assert f"\n{line}\n" in page, line
        strip = line.removeprefix("■ Machine: ") + " · memory: no pressure at …"
        assert f"\n{strip}\n" in page, "the board's strip says what status does, then memory"
        gate = f"waiting for {factory._slots_text('gate', 7)} ({factory._use_text('gate', [0], 10, 1)})"
        free = list(range(6))  # the agents' room, 6 to 9, full: 4 of the pool in use
        agent = (
            f"waiting for {factory._slots_text('agent', 1)} ({factory._use_text('agent', free, 10, 1)})"
        )
        place = factory._place_line(
            "NNN-slug", 1, {"effective": "normal", "dependents": 1}, 40.0,
            factory._slots_text("agent", 1),

### Call 92

Command:
    cat > /tmp/450-shots/mach.py <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/MACHINE.md")
    s = p.read_text(encoding="utf-8")
    edits = [
    ("""**The board's strip** (from `machine_use()` and `gate_queue()` in `scripts/sdlc.py`, drawn by
    `scripts/board.html`) shows a line like:
    """,
    """**The board's Machine strip** (from `machine_use()` and `gate_queue()` in `scripts/sdlc.py`,
    drawn by `scripts/board.html`) is one row under the page's header, in three parts. The first,
    Machine, is a meter of the pool's slots, one cell a slot, each booked cell coloured by the kind of
    step holding it, and beside it a line like:
    """),
    ("""  first reading it says `no memory reading yet`.

    Under that line comes `gate queue: N` and one entry per waiting step, in the order freed slots
    go to them: its kind and weight, its level, the open changes waiting on it, how long it has
    waited, and why it waits. A waiting change's card shows the same as `waiting for the machine:
    place … · … · … · <cause>`.
    """,
    """  first reading it says `no memory reading yet`.
    - `cpu 11.7/10` follows the memory words only when the last reading holds the load and the cores:
      the load average against the cores. `, stalled` after it says the reading found the CPU stalled.
      With either figure missing the strip shows no `cpu` text at all, never a stand-in.

    The second part, `Gate queue · N`, has one row per waiting step, in the order freed slots go to
    them: its place, its change, its kind, why it waits and how long it has waited. Its weight, level
    and the open changes waiting on it are on the row's hover. With nothing waiting it says so. A
    waiting change's card shows the same as `waiting for the machine: place … · … · … · <cause>`.

    The third part, `Waiting on others · N`, is there only while a change waits on another: one row
    per such change, `018 waits on 005`, and `held` when its build is held until those land. Its next
    step is on the row's hover.
    """),
    ]
    for old, new in edits:
        assert s.count(old) == 1, old[:50]
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/450-shots/mach.py && echo ok; grep -n "stalled" scripts/board.html | grep -i "cpu\|reading" | head
Exit: 0
Output:
    ok
    988:    ? ` · cpu ${r.load.toFixed(1)}/${r.cores}${r.stalled === true ? ", stalled" : ""}` : "";

### Call 93

Command:
    sed -n 462,476p plugins/factory/README.md; sed -n 320,330p plugins/factory/README.md
Exit: 0
Output:
      Once a step holds its slots it keeps a hold beside them (`sdlc-factory-gate-hold-<token>.json`
      and its lock, held as a ticket's is) until it ends, and each memory reading is kept in
      `sdlc-factory-machine-reading.json`, both in the git common dir: the board's strip shows from
      them how many of the pool's slots are in use, by kind of step and by measured fit or fixed
      weight (each hold says how it was admitted, and the cores it declares; `sdlc.py status` prints
      the same as its `Machine` line while any step holds slots), and the last reading. Only the
      factory removes a dead hold. A step that waited (a gate, a `check`, a `precheck`, an `accept`,
      an agent session or, per command, an agent's command, a UI review's screenshots), in a change
      whose folder has `runs/`, adds a row to the change's `runs/machine-waits.jsonl`: its step and kind, when it began and ended, its seconds waiting for
      a run starts, before any agent runs, and what a change closes is that record and the intent's
      `closes:` together: a build can add an issue to it, never drop one, so it can't lift the bar on
      carrying a default or the landing's `issue` signal. The ledger protects against an agent's Edit
      and Write tools, which work in the change's worktree; it does not protect against a shell
      command that can reach the git common dir, which could append to the ledger itself.
    - **One machine budget.** New to how parallel changes share the machine? [MACHINE.md](MACHINE.md)
      explains the model, how to read the board's strip and the waits, and the tuning; the bullets
      here state the rules. Every heavy step the factory starts, from every worktree, takes a weight
      from one pool of machine slots, the base branch's `[machine] slots` (unset, the usable cores),
      before it starts: a gate (a build round's, a landing's, with or without `--build`) and a `check`
      three quarters of the pool, divided by `gate_jobs` when the base branch still sets it (one gate on

### Call 94

Command:
    cat > /tmp/450-shots/readme.py <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text(encoding="utf-8")
    edits = [
    ("""  and the board shows it as a strip, and on each waiting change's card.
    """,
    """  and the board shows it in the Gate queue part of its Machine strip, a row a step, and on each
      waiting change's card.
    """),
    ("""  `sdlc-factory-machine-reading.json`, both in the git common dir: the board's strip shows from
      them how many of the pool's slots are in use, by kind of step and by measured fit or fixed
      weight (each hold says how it was admitted, and the cores it declares; `sdlc.py status` prints
      the same as its `Machine` line while any step holds slots), and the last reading. Only the""",
    """  `sdlc-factory-machine-reading.json`, both in the git common dir: the Machine part of the board's
      strip shows from them a meter of the pool's slots, each booked cell coloured by the kind of step
      holding it, and how many are in use, by kind of step and by measured fit or fixed weight (each
      hold says how it was admitted, and the cores it declares; `sdlc.py status` prints the same as
      its `Machine` line while any step holds slots), and the last reading, its `cpu <load>/<cores>`
      only when the reading holds both. Its third part, Waiting on others, lists each change that waits
      on another (`018 waits on 005`, `held` for a held build). Only the"""),
    ]
    for old, new in edits:
        assert s.count(old) == 1, old[:50]
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/450-shots/readme.py && echo ok
Exit: 0
Output:
    ok

### Call 95

Command:
    grep -n "^- \*\*\`" docs/FEATURES.md | grep -i "gate queue\|slots\|machine\|seed\b\|\`seed\`\|register" | head
Exit: 0
Output:
    55:- **`seed`**: an entry in the register, tagged `[idea]`, `[bug]` or `[nit]`: a change request no change has taken up yet. Specified: `docs/REFERENCE.md`. Depends on: `inbox.md`.
    68:- **`nit`**: a finding approved unfixed, kept in the register with its cost and value, so later changes pay it down. Specified: `guide/process.md`. Depends on: `finding`, `seed`.
    71:- **`origin:`**: where a change's finding came from, on its intent: `host`, found using the plugin in another repo, or `self`, found working on this one; never which repo, and unknown with no line. Specified: `scripts/sdlc.py`. Depends o
    83:- **`command-run`**: the wrapper each factory session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to, since agents hold per command by default: a Bash call, a heredoc or a `<` redirect included, holds an agent's slot of the ma
    89:- **`/sdlc:intent`**: opens a change: interviews the person, drafts `intent.md`, and creates the change's number, branch and worktree after its WAIT. Specified: `skills/intent/SKILL.md`. Depends on: `intent.md`, `seed`.
    95:- **`/sdlc:idea`**: files, edits or retires an idea in the register (`--retire <id> <reason>` retires one straight away), committed alone on the base branch. Specified: `skills/idea/SKILL.md`. Depends on: `seed`, `inbox.md`.
    96:- **`/sdlc:bug`**: files, retags or retires a bug in the register (`--retire <id> <reason>` and `--retag <id> <tag>` do it straight away), with its severity and the change that introduced it. Specified: `skills/bug/SKILL.md`. Depends on:
    98:- **`/sdlc:triage`**: reads the issues people filed and proposes a verdict for each: an idea, a bug, an open change's `closes:`, or closed. Specified: `skills/triage/SKILL.md`. Depends on: `seed`, `Sdlc-Triaged`.
    103:- **`/sdlc:retro`**: runs the retrospective's passes over history and commits the direction doc, the register and its report. Specified: `skills/retro/SKILL.md`. Depends on: `retro`, `surface`.
    108:- **`output checks`**: what `sync`, `ship`, `close` and `inbox-commit` refuse before writing, wherever the change or entry was written: an intent without its `origin:`, its `serves:` (with a product doc), a filled Problem, Outcome or a

### Call 96

Command:
    cat > /tmp/450-shots/feat.py <<'EOF'
    from pathlib import Path
    p = Path("docs/FEATURES.md")
    s = p.read_text(encoding="utf-8")
    anchor = "- **`card`**: one change in its column"
    new = ("- **`attention band`**: Needs you and Stalled, leading the page at every width above the five columns of the flow. Specified: `scripts/board.html`. Depends on: `Needs you`, `Stalled`.\n"
           "- **`Machine strip`**: one row under the board's header: the pool's slots as a meter with the slots in use, memory and CPU; the gate queue; and the changes waiting on others. Specified: `plugins/factory/MACHINE.md`. Depends on: `factory`.\n")
    assert s.count(anchor) == 1
    s = s.replace(anchor, new + anchor)
    old_d = "- **`drawer`**: the panel a card opens, showing every file in the change's folder."
    assert s.count(old_d) == 1
    s = s.replace(old_d, "- **`drawer`**: the panel a card opens, showing every file in the change's folder, grouped, each with a note read from it.")
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/450-shots/feat.py && echo ok
Exit: 0
Output:
    ok

### Call 97

Command:
    uv run --quiet --script scripts/sdlc.py accept 450 --help >/dev/null 2>&1; uv run --quiet --script scripts/sdlc.py checks 450
Exit: 0
Output:
    {
      "change": "450-board-redesign",
      "path": "checks.md",
      "exists": true,
      "checks": [
        {
          "name": "Board docs",
          "command": "ref=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) &&\nmachine=$(tr -s '[:space:]' ' ' < plugins/factory/MACHINE.md) &&\nreadme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md) &&\nfeatures=$(tr -s '[:space:]' ' ' < docs
        }
      ],
      "problems": []
    }

### Call 98

Command:
    sh -c "$(sed -n '/^## Board docs/,/^## /p' .sdlc/work/450-board-redesign/checks.md | sed -n '/^```sh/,/^```/p' | sed '1d;$d')"
Exit: 0
Output:
    (Bash completed with no output)

### Call 99

Command:
    rm -rf /tmp/450-red-docs && mkdir -p /tmp/450-red-docs/docs /tmp/450-red-docs/plugins/factory && for f in docs/REFERENCE.md docs/FEATURES.md plugins/factory/MACHINE.md plugins/factory/README.md; do git show HEAD:$f > /tmp/450-red-docs/$f; done && sed -n '/^## Board docs/,/^## /p' .sdlc/work/450-board-redesign/checks.md | sed -n '/^```sh/,/^```/p' | sed '1d;$d' > /tmp/450-red-docs/check.sh && cd /tmp/450-red-docs && ! sh check.sh
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/450-board-redesign

### Call 100

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_feature_map.py tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints tests/test_nothing_local.py
Exit: 0
Output:
    ......................                                                   [100%]
    22 passed in 2.35s

### Call 101

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py tests/test_stalled.py
Exit: 1
Output:
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       TypeError: strptime() argument 1 must be str, not int

    tests/test_board.py:4809: TypeError
    ______ test_an_unreadable_autopilot_state_is_the_bands_problem[no bounds] ______

    repo = PosixPath('<tmp>/pytest-of-<user>/pytest-2188/test_an_unreadable_autopilot_s4/repo')
    case = 'no bounds'

        @pytest.mark.portable
        @pytest.mark.parametrize("case", BAD_STATES)
        def test_an_unreadable_autopilot_state_is_the_bands_problem(repo, case) -> None:
            """245 R15: a state that won't parse, or lacks a field the band reads, is the band's problem,
            never a crash and never a card's."""
            path = _common(repo) / factory.AUTOPILOT_STATE
    >       good = _autopilot_state(repo)
                   ^^^^^^^^^^^^^^^^^^^^^^

    tests/test_board.py:4159:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

### Call 102

Command:
    grep -n "def _stamp\|_stamp(\"" tests/test_board.py | head; grep -n "_stamp(" tests/test_board.py | awk -F: '$1>4700' | head -20
Exit: 0
Output:
    3889:def _stamp(seconds_ago: float = 0) -> str:
    4808:def _stamp(text: str) -> float:
    4835:        "started": _stamp("2026-11-17T10:00:00Z"), "ended": None,
    4843:    assert decided == {"started": _stamp("2026-11-17T10:00:00Z"),
    4844:                       "ended": _stamp("2026-11-17T11:05:00Z")}, decided  # fmt: skip
    4851:    assert records.run_span(folder, "shipped", True)["ended"] == _stamp("2026-11-17T11:05:00Z"), (
    4857:    assert run == {"started": _stamp("2026-11-17T10:00:00Z"),
    4858:                   "ended": _stamp("2026-11-17T11:05:00Z"), "elapsed": 3900}, run  # fmt: skip
    4808:def _stamp(text: str) -> float:
    4835:        "started": _stamp("2026-11-17T10:00:00Z"), "ended": None,
    4843:    assert decided == {"started": _stamp("2026-11-17T10:00:00Z"),
    4844:                       "ended": _stamp("2026-11-17T11:05:00Z")}, decided  # fmt: skip
    4851:    assert records.run_span(folder, "shipped", True)["ended"] == _stamp("2026-11-17T11:05:00Z"), (
    4857:    assert run == {"started": _stamp("2026-11-17T10:00:00Z"),
    4858:                   "ended": _stamp("2026-11-17T11:05:00Z"), "elapsed": 3900}, run  # fmt: skip

### Call 103

Command:
    cat > /tmp/450-shots/ren.py <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    lines = p.read_text(encoding="utf-8").split("\n")
    for i in range(4800, 4870):
        lines[i] = lines[i].replace("_stamp(", "_epoch(")
    p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/450-shots/ren.py && grep -n "def _stamp\|def _epoch\|_epoch(" tests/test_board.py | head; uv run --group dev ruff check tests/test_board.py && uv run --group dev ruff format --check tests/test_board.py
Exit: 0
Output:
    3889:def _stamp(seconds_ago: float = 0) -> str:
    4808:def _epoch(text: str) -> float:
    4835:        "started": _epoch("2026-11-17T10:00:00Z"), "ended": None,
    4843:    assert decided == {"started": _epoch("2026-11-17T10:00:00Z"),
    4844:                       "ended": _epoch("2026-11-17T11:05:00Z")}, decided  # fmt: skip
    4851:    assert records.run_span(folder, "shipped", True)["ended"] == _epoch("2026-11-17T11:05:00Z"), (
    4857:    assert run == {"started": _epoch("2026-11-17T10:00:00Z"),
    4858:                   "ended": _epoch("2026-11-17T11:05:00Z"), "elapsed": 3900}, run  # fmt: skip
    All checks passed!
    1 file already formatted
    [This command modified 1 file you've previously read: tests/test_board.py. Call Read before editing.]

### Call 104

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py tests/test_stalled.py
Exit: 1
Output:
            themes' counts summed, its groups `all` in order, its next the first item; a waiting seed
            shows only under its theme's `waiting`, with what it waits on."""
            monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
            _register(repo)
            reg = board.state(repo)["register"]
            found = _status_next(repo)
            assert reg["count"] == sum(sum(t["counts"].values()) for t in found["themes"]) == 5
    >       assert reg["groups"] == found["all"] and [g["theme"] for g in reg["groups"]][:2] == [
                "drafts", "docs"
            ]  # fmt: skip
    E       AssertionError: assert ([{'theme': 'd...': 45, ...}]}] == [{'theme': 'd...': 45, ...}]}]
    E
    E         At index 0 diff: {'theme': 'drafts', 'items': [{'rule': 'priority', 'label': 'priority high · bug high', 'title': 'Drafts lose their title', 'id': '2026-11-02-1', 'kind': 'bug', 'theme': 'drafts', 'issues': [12], 'age_days': 46, '
    E
    E         ...Full output truncated (2 lines hidden), use '-vv' to show)

    tests/test_board.py:4342: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_register_is_status_s_ranking - Assertion...
    1 failed, 491 passed, 68 skipped in 101.15s (0:01:41)

### Call 105

Command:
    grep -n "^3\. R3" -A6 .sdlc/work/450-board-redesign/spec.md; sed -n 4330,4360p tests/test_board.py
Exit: 0
Output:
        found = _status_next(repo)
        assert reg["count"] == sum(sum(t["counts"].values()) for t in found["themes"]) == 5
        assert reg["groups"] == found["all"] and [g["theme"] for g in reg["groups"]][:2] == [
            "drafts", "docs"
        ]  # fmt: skip
        assert reg["next"] == found["items"][0] and reg["next"]["id"] == "2026-11-02-1"
        rows = [r["id"] for g in reg["groups"] for r in g["items"]]
        held = [(g["theme"], w) for g in reg["groups"] for w in g["waiting"]]
        assert "2026-11-03-1" not in rows
        assert [(t, w["id"], w["after"]) for t, w in held] == [
            ("docs", "2026-11-03-1", ["Reopen drafts"])
        ]
        assert "command" not in held[0][1]
        assert len(rows) + len(held) == reg["count"]
        json.dumps(reg)


    @pytest.mark.portable
    def test_a_register_that_wont_read_is_a_problem_not_a_failure(repo, monkeypatch) -> None:
        """287: `next_up()` raising is the register's `problem`; the rest of the state still comes."""

### Call 106

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_the_register_is_status_s_ranking tests/test_board.py::test_the_register_gives_nits_the_ready_group
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 1.05s

### Call 107

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py -rs 2>&1 | grep SKIP | sed 's/\[[0-9]*\]//' | cut -c1-160 | sort | uniq -c | head
Exit: 0
Output:
       1 SKIPPED  tests/test_board.py:1624: acknowledge pending and factory building set different stages
       1 SKIPPED  tests/test_board.py:1624: acknowledge pending and spec running set different stages
       1 SKIPPED  tests/test_board.py:1624: acknowledge pending and spec waits set different stages
       1 SKIPPED  tests/test_board.py:1624: acknowledge pending and upgraded set different stages
       1 SKIPPED  tests/test_board.py:1624: approver decided and factory building set different stages
       1 SKIPPED  tests/test_board.py:1624: approver decided and spec running set different stages
       1 SKIPPED  tests/test_board.py:1624: approver decided and spec waits set different stages
       1 SKIPPED  tests/test_board.py:1624: approver decided and upgraded set different stages
       1 SKIPPED  tests/test_board.py:1624: closed and acknowledge pending set different stages
       1 SKIPPED  tests/test_board.py:1624: closed and approver decided set different stages

### Call 108

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board_browser.py
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed in 76.50s (0:01:16)

### Call 109

Command:
    cat .sdlc/work/450-board-redesign/plan.md; cat .sdlc/work/450-board-redesign/notes.md 2>/dev/null
Exit: 1
Output:
      `test_needs_you_and_stalled_lead_at_every_width` (source) replaces the phone-width one.
    - R7: `test_the_strip_says_cpu_only_when_read` (node over `machineLine()` and `gateQueue()`);
      the browser fixture test finds a Waiting on others row.
    - R8: `test_cards_collapse_and_expand` (browser).
    - R9: `test_the_theme_switch_is_remembered` (browser).
    - R10: `test_the_seeds_drawer_filters_from_the_left` (browser); the existing seeds test.
    - R11: `test_the_change_drawer_groups_its_files` (browser).
    - R12: the existing source tests, the render-key one edited to the new array.
    - R13: `test_the_bands_keep_their_place` (source).
    - R14: `test_status_json_carries_no_board_fields`; the existing route, method, host and
      `tests/test_stalled.py` tests unedited.
    - R15: `test_the_board_fixture_shows_every_card_state`, extended.
    - R16: `checks.md`'s `## Board docs`.

    ## Rollback

    `git revert` undoes all of it: the board writes nothing to the repo or the git common dir. What a
    revert leaves is in the person's browser: `localStorage`'s `sdlc-board-theme` and
    `sdlc-board-collapsed:<repo_id>` keys, which the reverted page never reads; clearing the site's
    data for `127.0.0.1:<port>` removes them.

### Call 110

Command:
    grep -n -i "column\|strip\|needs you\|seeds\|drawer\|header" skills/dashboard/SKILL.md
Exit: 0
Output:
    3:description: Open a live board of every open change in this repo — by hand or built by the factory — in the browser, served on localhost by sdlc.py board, each change in its stage's column with its next command, a factory run's rounds, de

### Call 111

Command:
    cat templates/notes.md; ls .sdlc/work/450-board-redesign/
Exit: 0
Output:
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.
    checks.md
    intent.md
    plan.md
    runs
    spec.md

### Call 112

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_modules.py tests/test_windows.py tests/test_hand_gate.py
Exit: 0
Output:
    ........................................................................ [ 13%]
    ........................................................................ [ 27%]
    ........................................................................ [ 41%]
    ........................................................................ [ 54%]
    ........................................................................ [ 68%]
    ........................................................................ [ 82%]
    ........................................................................ [ 96%]
    ....................                                                     [100%]
    524 passed in 67.40s (0:01:07)

### Call 113

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 450
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/450-board-redesign/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

