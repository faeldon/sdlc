# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 029a782e-955b-4a01-8d4d-8c66c2425400
Task: build

### Call 1

Command:
    ls .sdlc/work/417-machine-sharing-explained && cat .sdlc/work/417-machine-sharing-explained/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    417-machine-sharing-explained: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/417-machine-sharing-explained && git status --short && git log --oneline -3
Exit: 0
Output:
    intent.md
    runs
    ?? .sdlc/work/417-machine-sharing-explained/
    355f91bc File 2026-12-17-4
    317d1296 Retire 2026-12-17-3
    52c23a8e Close 407-train-reading-asks-git-less

### Call 3

Command:
    ls -R .sdlc/work/417-machine-sharing-explained/runs; cat .sdlc/work/417-machine-sharing-explained/runs/* 2>/dev/null | head -50
Exit: 0
Output:
    builder.sessions
    machine-use.jsonl
    machine-waits.jsonl
    029a782e-955b-4a01-8d4d-8c66c2425400
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-16T23:14:07Z", "until": "2026-12-16T23:14:07Z", "wall": 0.055, "cpu": 0.044, "peak_kb": 5920}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:07:37Z", "until": "2026-12-16T23:12:39Z", "pool": 301.4, "memory": 0.0, "took": false}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:12:41Z", "until": "2026-12-16T23:14:07Z", "pool": 85.5, "memory": 0.0, "took": true}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:14:10Z", "until": "2026-12-16T23:15:05Z", "pool": 55.5, "memory": 0.0, "took": true}

### Call 4

Command:
    grep -n "^#\|One machine budget\|Per-command\|gate queue\|SDLC_CPUS" plugins/factory/README.md | head -80; grep -n "^#" docs/REFERENCE.md | grep -n -i "machine\|SDLC_CPUS"
Exit: 75
Output:
    417-machine-sharing-explained: the machine's slots stayed short for 301.8s, so the command didn't run

### Call 5

Command:
    grep -n "machine's share\|SDLC_CPUS" docs/REFERENCE.md | head; grep -n "CAUSE_WORDS\|def _cpu_busy\|def _waiting_cores\|def queue_order\|def step_weight\|def machine_slots\|SLOT_WAIT =\|waiting for cores\|waiting for memory\|place {\|in line for" plugins/factory/scripts/factory.py | head -40; grep -n "def machine_use\|CAUSE_WORDS\|slots in use\|cores busy\|memory pressure\|slots full" scripts/sdlc.py scripts/board.py | head -30
Exit: 0
Output:
    5221:def queue_order(tickets: list[dict], urgent: set[str], now: float) -> list[dict]:
    5291:    may wait for. A fit gate ahead waiting for cores (`turn` False, `cause` `cpu`) also keeps a
    5803:        f"{change}: place {place + 1} in line for {what} ({ticket['effective']}; "
    5823:def machine_slots(
    5858:    else it lets them go, says `cpu` and its cores on its ticket and `waiting for cores` once, and
    5949:                    print(f"{change}: waiting for memory (the machine reports memory pressure)",
    5975:                # A step waiting for cores ahead in line is owed them first: its declared cores
    5980:                    # no step ahead waiting for cores: the first of those has none ahead of it,
    5995:                        print(f"{change}: waiting for cores ({busy:.1f} of {usable_cores()} in "
    6071:def _cpu_busy(where: Path, reading: dict, slots: int) -> float | None:
    6075:    step ahead in line waiting for cores (`_waiting_cores()`)."""
    6098:def _waiting_cores(where: Path, ahead: list[dict]) -> float:
    scripts/sdlc.py:3544:    """This machine's memory pressure (`pressure_of()`), None where it has no reading or reading
    scripts/sdlc.py:3585:    """Whether the machine reports memory pressure now: a reading that is missing, or that fails
    scripts/sdlc.py:3890:def machine_use(home: Path, trunk: str | None = None) -> dict:
    scripts/sdlc.py:4037:    reports memory pressure are let go and memory read again every `MEMORY_POLL`, behind the head
    scripts/sdlc.py:4085:                    print(f"{change}: waiting for memory (the machine reports memory pressure), "
    scripts/sdlc.py:6526:CAUSE_WORDS = {"slots": "slots full", "memory": "memory pressure", "cpu": "cores busy",
    scripts/sdlc.py:12468:                  f"{CAUSE_WORDS.get(q.get('cause'), CAUSE_WORDS['unknown'])}")  # fmt: skip
    scripts/sdlc.py:12476:            f"\n■ Machine: {m['used']} of {m['slots']} slots in use ({kinds}); "

### Call 6

Command:
    sed -n 6520,6530p scripts/sdlc.py; sed -n 1120,1160p plugins/factory/scripts/factory.py; grep -n "def _place_line\|def _slots_text\|def _use_text\|COMMAND_WAIT =\|GATE_TIMEOUT =\|CPU_POLL =\|SLOT_GRACE =\|URGENT_AFTER\|def fit_weight\|def measured_cores" plugins/factory/scripts/factory.py; grep -n "slots in use\|in use\|cores busy\|machine\b\|strip\|reading" scripts/board.py | head -40
Exit: 75
Output:
    417-machine-sharing-explained: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 7

Command:
    grep -n "def _place_line\|def _slots_text\|def _use_text\|COMMAND_WAIT =\|GATE_TIMEOUT =\|CPU_POLL =\|def fit_weight\|def measured_cores" plugins/factory/scripts/factory.py; grep -n "in use\|cores busy\|reading\|by measured" scripts/board.py | head -40
Exit: 0
Output:
    406:GATE_TIMEOUT = 30 * 60
    5782:def _slots_text(kind: str, need: int) -> str:
    5789:def _use_text(kind: str, free: list[int], slots: int, gate_jobs: int) -> str:
    5800:def _place_line(change: str, place: int, ticket: dict, waited: float, what: str) -> str:
    6187:def measured_cores(rows: list, step: str, level: str) -> float | None:
    6205:def fit_weight(cores: float, slots: int, fixed: int) -> int:
    6310:CPU_POLL = 5.0
    7866:COMMAND_WAIT = 5 * 60
    17:supervisor's last reading named (`runs/step.md`), timed against the median of that step in closed
    66:import threading
    69:from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    140:_HISTORY_LOCK = threading.Lock()
    249:    `train_running()` tries it. Anything that stops the reading reads as not held: the board
    470:        entry.update(sdlc.factory_records.card_reading(folder, problems))
    514:    # the track already read, so the card and its column come from one reading of the record.
    602:    hint, from the supervisor's last reading (`runs/step.md`) and the run's files: None for a
    1153:        self.lock = threading.Lock()
    1167:class _Server(ThreadingHTTPServer):
    1214:def serve(root: Path, port: int) -> ThreadingHTTPServer:
    1250:            refusal = f"port {port} is in use by something other than a board: pass --port <N>"

### Call 8

Command:
    sed -n 5782,5815p plugins/factory/scripts/factory.py; sed -n 6187,6220p plugins/factory/scripts/factory.py; grep -rln "slots in use\|of .* slots" scripts/ --include=*.html --include=*.js; ls scripts
Exit: 75
Output:
    417-machine-sharing-explained: the machine's slots stayed short for 301s, so the command didn't run

### Call 9

Command:
    ls scripts; grep -rln "slots in use" scripts plugins/factory/scripts
Exit: 75
Output:
    417-machine-sharing-explained: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 10

Command:
    grep -rn "slots in use\|of the pool\|memory reading\|in use (" scripts/board* | head -20
Exit: 75
Output:
    417-machine-sharing-explained: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 11

Command:
    test -f plugins/factory/MACHINE.md && grep -q '](MACHINE.md)' plugins/factory/README.md && grep -q '](../plugins/factory/MACHINE.md)' docs/REFERENCE.md
Exit: 75
Output:
    417-machine-sharing-explained: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 12

Command:
    test -f plugins/factory/MACHINE.md && grep -q '](MACHINE.md)' plugins/factory/README.md && grep -q '](../plugins/factory/MACHINE.md)' docs/REFERENCE.md
Exit: 75
Output:
    417-machine-sharing-explained: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 13

Command:
    test -f plugins/factory/MACHINE.md && grep -q '](MACHINE.md)' plugins/factory/README.md && grep -q '](../plugins/factory/MACHINE.md)' docs/REFERENCE.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 14

Command:
    for f in $(grep -o '`[A-Za-z_][A-Za-z0-9_]*()`' plugins/factory/MACHINE.md | tr -d '`()' | sort -u); do grep -q "def $f(" plugins/factory/scripts/factory.py scripts/sdlc.py || { echo "missing: $f()"; exit 1; }; done && for c in SLOT_WAIT COMMAND_WAIT; do grep -q "^$c = " plugins/factory/scripts/factory.py || { echo "missing: $c"; exit 1; }; done && grep -q '^CAUSE_WORDS = ' scripts/sdlc.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 15

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 417
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/417-machine-sharing-explained/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

