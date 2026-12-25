# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6c1d3098-680b-4906-bdf7-190db8db5005
Task: build

### Call 1

Command:
    ls .sdlc/work/566-size-commands-by-kind/ && cat .sdlc/work/566-size-commands-by-kind/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    566-size-commands-by-kind: the machine's slots stayed short for 303.5s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/566-size-commands-by-kind/
Exit: 0
Output:
    intent.md
    runs

### Call 3

Command:
    cat .sdlc/work/566-size-commands-by-kind/intent.md; ls -R .sdlc/work/566-size-commands-by-kind/runs; git status --short; git log --oneline -3
Exit: 0
Output:
    `cmd_command_run()` classifies the Bash tool's command before `command_hold()`: a pure function,
    `command_kind(script) -> "suite" | "small"`, reading its words (`shlex` with a fallback to plain
    splitting) for `./check.sh`, `factory.py check`, or `pytest` with no path argument or `-n` greater
    than 1. `command_hold()` passes the kind through to `machine_pool`'s admission, whose
    `measured_cores()` reads the rows of that kind; the full-suite kind also reads today's untagged
    `command` rows, the small kind only rows tagged small. `_use_end()` writes the kind on each history
    row it adds, and `_append_history()` trims by the kind's key. `CAUSE_WORDS["cpu"]` becomes `cores
    reserved`, and the `waiting for cores` line says `reserved` and the load. Tests: the classifier
    over its shapes; admission with a small command's history low and a suite's high, a small command
    starting beside a running suite where today it waits; old untagged rows counted for the suite;
    the wording in `status`. The README's *Per-command slots* and `MACHINE.md` say the two kinds.
    builder.sessions
    machine-use.jsonl
    machine-waits.jsonl
    session-start.jsonl
    ?? .sdlc/work/566-size-commands-by-kind/
    9b2febdf File 2026-12-25-11
    1f166fb4 File 2026-12-25-8
    123c6b65 Close 562-comment-hides-no-command

### Call 4

Command:
    cd plugins/factory/scripts; grep -n "def command_hold\|def cmd_command_run\|def measured_cores\|HISTORY_ROWS\|HISTORY_PERCENTILE\|def _use_end\|def _append_history\|waiting for cores\|def _cpu_busy\|MACHINE_HISTORY" factory.py machine_pool.py; grep -n "CAUSE_WORDS" ../../../scripts/*.py ../../../plugins/factory/scripts/*.py
Exit: 0
Output:
    machine_pool.py:349:def _append_history(where: Path, row: dict) -> None:
    machine_pool.py:350:    """Add `row` to `MACHINE_HISTORY` in `where` (366 R4), and past `HISTORY_BYTES` rewrite it,
    machine_pool.py:351:    atomically, keeping the last `HISTORY_ROWS` rows of each `(step, level)` in order. A trim that
    machine_pool.py:354:    path = where / factory.MACHINE_HISTORY
    machine_pool.py:365:            if counts[key] <= factory.HISTORY_ROWS:
    machine_pool.py:373:    """`MACHINE_HISTORY`'s rows in `where`, each line a JSON object; a line that won't read is
    machine_pool.py:376:        text = (where / factory.MACHINE_HISTORY).read_text(encoding="utf-8")
    machine_pool.py:504:    from `MACHINE_HISTORY` and a CPU reading (`cpu_reading()`), its weight is `fit_weight()` of
    machine_pool.py:508:    else it lets them go, says `cpu` and its cores on its ticket and `waiting for cores` once, and
    machine_pool.py:631:                # A step waiting for cores ahead in line is owed them first: its declared cores
    machine_pool.py:636:                    # no step ahead waiting for cores: the first of those has none ahead of it,
    machine_pool.py:651:                        print(f"{change}: waiting for cores ({busy:.1f} of {usable_cores()} in "
    machine_pool.py:728:def _cpu_busy(where: Path, reading: dict, slots: int) -> float | None:
    machine_pool.py:732:    step ahead in line waiting for cores (`_waiting_cores()`)."""
    machine_pool.py:816:def measured_cores(rows: list, step: str, level: str) -> float | None:
    machine_pool.py:818:    whose cores read (`_row_cores()`), the last `HISTORY_ROWS`, and their `HISTORY_PERCENTILE`th
    machine_pool.py:826:    found = found[-factory.HISTORY_ROWS :]
    machine_pool.py:830:    rank = -(-factory.HISTORY_PERCENTILE * len(ranked) // 100)  # the ceiling, so nearest rank
    ../../../scripts/sdlc.py:8257:CAUSE_WORDS = {"slots": "slots full", "memory": "memory pressure", "cpu": "cores busy",
    ../../../scripts/sdlc.py:15365:                  f"{CAUSE_WORDS.get(q.get('cause'), CAUSE_WORDS['unknown'])}")  # fmt: skip

### Call 5

Command:
    cd plugins/factory/scripts 2>/dev/null; pwd; sed -n 9180,9330p factory.py
Exit: 0
Output:
        or `- DROPPED:` line, the builder's `## Evidence`, or the spec-writer's draft (a bare `---`,
        its frontmatter's opening, as `split_draft()` finds it). It only picks which of a session's
        replies `agent` files, never what the reply says: `verdicts` and `land-verdicts` still read
        the file."""
        lines = reply.splitlines()
        if role in run_records.REVIEWERS:
            return any(map(run_records.VERDICT_RE.match, lines)) or unrun_said(reply)
        if role == "approver":
            return any(
                map(CHECKS_RE.match if task == "land-checks" else run_records.DECISION_RE.match, lines)
            )
        if role == "arbiter":
            return any(
                run_records.KEPT_RE.match(line) or run_records.DROPPED_RE.match(line) for line in lines
            )
        if role in ("spec-writer", "intent-writer"):
            return any(line.rstrip("\r\n") == "---" for line in lines)
        if role == "autopilot-planner":
            return any(re.match(r"^\s*(- WAVE:|NONE\s*$)", line) for line in lines)
        return evidence.EVIDENCE in [line.strip() for line in lines]

### Call 6

Command:
    sed -n 1,60p machine_pool.py; sed -n 300,400p machine_pool.py
Exit: 0
Output:
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if isinstance(row, dict):
                rows.append(row)
        return rows


    def _live_tickets(where: Path, mine: str | None = None) -> list[dict]:
        """Every live ticket in line, each with its `token`; a dead one is removed, json first
        (309 R9). `mine` is this gate's own, never tried."""
        head, tail = factory.run_records.TICKET_NAME.split("{}")
        out = []
        for path in sorted(where.glob(factory.run_records.TICKET_GLOB)):
            token = <redacted> : -len(tail)]
            if token != mine and not factory._ticket_alive(
                where / factory.run_records.TICKET_LOCK.format(token)
            ):
                _drop_ticket(where, token, None)

### Call 7

Command:
    sed -n 490,860p machine_pool.py
Exit: 0
Output:
    def pressure_of(system: str, text: str) -> bool | None:
        """Whether `text`, a platform's raw reading, says the machine is short of memory: `system` is
        `darwin` (the `sysctl` level), `linux-psi` (`/proc/pressure/memory`), `linux-meminfo`
        (`/proc/meminfo`) or `win32` (the memory load, as text). None for anything that won't parse,
        and for any other `system`."""
        try:
            if system == "darwin":
                return int(text.strip()) >= 2
            if system == "win32":
                return int(text.strip()) >= factory.MEMORY_LOAD
            if system == "linux-psi":
                for line in text.splitlines():
                    if line.startswith("some "):
                        fields = dict(f.split("=", 1) for f in line.split()[1:] if "=" in f)
                        return float(fields["avg10"]) >= factory.MEMORY_PSI
                return None
            if system == "linux-meminfo":
                kb = {}
                for line in text.splitlines():

### Call 8

Command:
    cd ../../..; git grep -n "MACHINE_HISTORY\|machine-history\|measured_cores\|command_hold\|_append_history" -- ':!*.md' | grep -v "^plugins/factory/scripts/machine_pool.py" | head -40; git grep -n "cores busy" | head
Exit: 0
Output:
    tests/test_machine.py:3285:    factory.machine_pool._append_history(where, _hist("agent", "normal", [9.0])[0])
    tests/test_machine.py:3307:        if Path(path).name == factory.MACHINE_HISTORY:
    tests/test_machine.py:3354:    path = _common(root) / factory.MACHINE_HISTORY
    tests/test_machine.py:4064:        stack.enter_context(factory.command_hold(root, machine, "470-x"))
    tests/test_machine.py:4093:    with factory.command_hold(root, machine, "470-x"):
    tests/test_modules.py:372:    "_append_wait", "_children_usage", "_use_start", "_use_end", "_append_history",
    tests/test_modules.py:374:    "usable_cores", "machine_share", "held_weight", "_row_cores", "measured_cores", "fit_weight",
    tests/test_modules.py:384:    "_busy", "SlotWaitExpired", "MemoryWaitExpired", "agent_hold", "command_hold",
    tests/test_modules.py:1132:    rules = ("[machine] slots", "step_weight()", "fit_weight()", "MACHINE_HISTORY",
    tests/test_modules.py:1143:    "machine_slots", "step_weight", "measured_cores", "queue_order", "take_plan",
    .sdlc/work/inbox.md:325:so 565's builder's command waited as "cores busy" (10.1 + 10.1 over 18 cores) while the load was
    .sdlc/work/inbox.md:330:board's "cores busy" should also say when the wait is a reservation rather than load. 560 takes
    docs/REFERENCE.md:1592:full`, `memory pressure`, `cores busy`, or `cause unknown` for a step that doesn't say), while
    plugins/factory/MACHINE.md:166:- `cores busy`: its slots are free, but it was admitted by measured fit and its cores don't fit
    plugins/factory/MACHINE.md:194:wait with `cores busy`. This is correct. The commands were admitted by measured fit, so each needs
    plugins/factory/MACHINE.md:245:  Long `cores busy` waits with low slot use point to load the factory doesn't book.
    plugins/factory/README.md:540:  `cpu` while they are but, admitted by measured fit, its cores don't fit (`cores busy`). A step
    scripts/board.html:1403:const CAUSE_WORDS = { slots: "slots full", memory: "memory pressure", cpu: "cores busy", unknown: "cause unknown" };
    scripts/sdlc.py:8257:CAUSE_WORDS = {"slots": "slots full", "memory": "memory pressure", "cpu": "cores busy",
    tests/test_gate_queue.py:1302:    """366 R13: a ticket waiting on the cores reads `cpu`, and `status` says `cores busy`."""

### Call 9

Command:
    git grep -n "CAUSE_WORDS" -- tests scripts plugins | grep -v "^scripts/sdlc.py:8257\|board.html:1403"; sed -n 1295,1330p tests/test_gate_queue.py; sed -n 3080,3130p tests/test_machine.py
Exit: 0
Output:
        rows += [{"step": "gate", "level": "normal", "cpu": 9.0, "wall": 0}, {"step": "gate"}, "x"]
        # 1..20: the 90th percentile by nearest rank is the 18th, 18.0.
        assert factory.machine_pool.measured_cores(rows, "gate", "normal") == 18.0
        assert factory.machine_pool.measured_cores(rows, "gate", "land") == 50.0
        by_wall = [{"step": "agent", "level": "land", "cpu": 3.0 * n, "wall": 3.0} for n in range(5)]
        assert factory.machine_pool.measured_cores(by_wall, "agent", "land") == 4.0


    @pytest.mark.portable
    def test_too_little_history_measures_nothing() -> None:
        """366 R1: fewer than `HISTORY_MIN` rows that count measure nothing."""
        rows = _hist("gate", "normal", [2.0] * 4) + _hist("gate", "land", [2.0] * 9)
        rows += [{"step": "gate", "level": "normal", "cpu": 1.0, "wall": 0.0}] * 3
        assert factory.machine_pool.measured_cores(rows, "gate", "normal") is None
        assert factory.machine_pool.measured_cores([], "gate", "normal") is None


    @pytest.mark.portable
    @pytest.mark.parametrize(("cores", "fixed", "want"), [
        (0.0, 7, 1),  # nothing measured still takes a slot

### Call 10

Command:
    git grep -n "MACHINE_USE" scripts/run_records.py | head; grep -n "def machine_slots" -A6 plugins/factory/scripts/machine_pool.py; grep -n "BASH_TOOL_RE\s*=" -A8 plugins/factory/scripts/factory.py
Exit: 0
Output:
    scripts/run_records.py:2556:        "machine_use": machine_use(show(MACHINE_USE.as_posix()) or ""),
    scripts/run_records.py:3365:# `MACHINE_WAITS` (R10), and, once it held its block, what it used in `MACHINE_USE` (360 R1).
    scripts/run_records.py:3372:MACHINE_USE = Path("runs") / "machine-use.jsonl"
    scripts/run_records.py:3567:    """`MACHINE_USE`'s rows, in order (360 R9): each with its `step` (`unknown` when it names
    473:def machine_slots(
    474-    root: Path, machine: dict, change: str, kind: str = "gate", level: str = "normal",
    475-    held: int = 0, *, step: str | None = None, record: Path | None = None,
    476-    wait: float | None = None,
    477-) -> Iterator[tuple[int | None, float]]:  # fmt: skip
    478-    """Hold a step's weight in the machine's pool for the `with` block (355 R4), waiting its turn
    479-    in the queue (309) and until the machine reports no memory pressure, and yield the first slot
    8763:BASH_TOOL_RE = re.compile(r"\beval .* (?:< /dev/null )?&& pwd -P >\| \S+\s*$", re.S)
    8764-
    8765-
    8766-def rules_finding(capture: dict) -> str | None:
    8767-    """What a permission capture (376 R1) shows Bash rules match with a prefix set: `"command"`
    8768-    when, under `default`, the allowed command ran and the plain one was refused, and, under
    8769-    `bypassPermissions`, the denied one was refused and the plain one ran; `"wrapper"` when the
    8770-    allowed one was refused under `default` and the denied one ran under `bypassPermissions`;
    8771-    None for anything else, a missing mode or command included. Pure."""

### Call 11

Command:
    grep -n "eval " tests/test_machine.py | head -20; grep -n "def _bash_script\|def _tool_script\|BASH_SCRIPT" -A10 tests/test_machine.py | head -30
Exit: 0
Output:
    1734:    return f"eval {shlex.quote(command)}{stdin} && pwd -P >| {cwd_file}"

### Call 12

Command:
    sed -n 1720,1790p tests/test_machine.py; cat .sdlc/work/566-size-commands-by-kind/runs/builder.sessions | head -3; git grep -n "eval '" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    @pytest.mark.parametrize("code", [0, 3])
    def test_a_command_run_passes_its_exit_through(tmp_path, monkeypatch, code) -> None:
        """R5: `command-run` exits with the command's own exit code."""
        root = _pool(tmp_path, monkeypatch)
        assert _command_run(root, f"exit {code}") == code


    def test_a_signalled_command_exits_128_and_the_signal(tmp_path, monkeypatch) -> None:
        """R5: a command killed by a signal exits `128 + n`, as a shell reports it."""
        root = _pool(tmp_path, monkeypatch)
        assert _command_run(root, "kill -TERM $$") == 128 + 15


    def test_a_command_is_told_its_share(tmp_path, monkeypatch) -> None:
        """R5: the command's `SDLC_CPUS` is an agent's share, over any value set, and
        `SDLC_MACHINE_HELD` its weight, so a `check` it runs counts it."""
        root = _pool(tmp_path, monkeypatch, 6)
        monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
    6c1d3098-680b-4906-bdf7-190db8db5005

### Call 13

Command:
    git grep -n "waiting for cores" -- tests docs plugins README.md | grep -v "machine_pool.py"; sed -n 150,200p plugins/factory/MACHINE.md; grep -n "Per-command slots" -A30 plugins/factory/README.md | head -50
Exit: 0
Output:
    472-  `allow` rules leave holds per command, and nothing is newly allowed or refused in what that
    473-  capture shows. A newer `claude` holds per command on the same reading, and the session audit
    474-  (`sdlc-factory-command-slots-off.json`, below) is the guard should a later version bind
    475-  otherwise. Nothing checks the reading on a newer `claude` by itself, so the factory says so:
    476-  each per-command session records the `claude` it ran under in
    477-  `sdlc-factory-claude-seen.json` in the git common dir, from the version it already read, and
    478-  while that is newer than the newest one rechecked (`RULES_MATCH_CONFIRMED`, 2.1.346), `start`'s
    479-  `warnings` and `status`, under `■ Machine`, each say so in one line, and `agent`'s `note` says it
    480-  once a version, at the first exit under it (the file's `told`). The holds
    481-  behave as before and nothing is refused. Rechecking is a person's step: in an empty scratch
    482-  folder, run a nested `claude -p --output-format stream-json --verbose --setting-sources ''
    483-  --strict-mcp-config --permission-prompts none --permission-mode <mode>` session, once under
    484-  `default` and once under `bypassPermissions`, its `--settings` holding allow
    485-  `Bash(touch sdlc-allowed:*)`, deny `Bash(touch sdlc-denied:*)` and ask
    486-  `Bash(touch sdlc-asked:*)`, and `CLAUDE_CODE_SHELL_PREFIX` naming a script that appends its
    487-  argument to a log and then runs it; ask it to run `touch sdlc-allowed`, `touch sdlc-denied`,
    488-  `touch sdlc-asked` and `touch sdlc-plain`, one Bash call each. Record, for each mode and
    489-  command, whether its script reached the log (`ran`) and whether the result event's
    490-  `permission_denials` listed it (`refused`), in `tests/fixtures/shell-prefix/permissions.json`
    491-  with the `claude` version and the date. Where the plugin's tests still read it as matching the

### Call 14

Command:
    grep -n "measured fit\|90th\|percentile" plugins/factory/README.md plugins/factory/MACHINE.md docs/*.md README.md | head -30; sed -n 6480,6505p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # Admission by measured fit (366): what a step's `(step, level)` has used, from the history every
    # measured block adds to (`MACHINE_HISTORY`, in the git common dir, R4): the 90th percentile by
    # nearest rank of its last `HISTORY_ROWS` runs, once `HISTORY_MIN` exist (R1). High on purpose:
    # 360's CPU figure is a lower bound. A measure, never a verdict: it is not vouched, and a fit weight
    # never exceeds the fixed one (R2), so a forged history buys no more slots than today.
    HISTORY_ROWS = 20
    HISTORY_MIN = 5
    # A held block shorter than this, in seconds, adds no history row (375): a command that never
    # started or failed at once would pull its step's measure, and so its fit weight, down to 1.
    HISTORY_MIN_WALL = 2.0
    HISTORY_PERCENTILE = 90
    # Past this size the history is rewritten keeping the last `HISTORY_ROWS` rows of each key (R4).
    HISTORY_BYTES = 256 * 1024
    MACHINE_HISTORY = "sdlc-factory-machine-history.jsonl"


    # Memory pressure, which a gate waits out before it takes a free slot (237 R6, R8): read every
    # `MEMORY_POLL` seconds while a slot is free and the machine reports pressure. Pressure is macOS's

### Call 15

Command:
    f="$(git rev-parse --git-common-dir)/sdlc-factory-machine-history.jsonl"; wc -l "$f"; grep '"command"' "$f" | python3 -c "
    import sys,json
    c=sorted(json.loads(l)['cores'] for l in sys.stdin)
    print(len(c), c)"
Exit: 0
Output:
         188 <path-to-clone>/.git/sdlc-factory-machine-history.jsonl
    97 [0.002, 0.388, 0.433, 0.451, 0.485, 0.556, 0.573, 0.601, 0.624, 0.637, 0.639, 0.641, 0.645, 0.678, 0.691, 0.699, 0.704, 0.752, 0.755, 0.769, 0.794, 0.83, 0.83, 0.841, 0.841, 0.842, 0.844, 0.847, 0.859, 0.868, 0.872, 0.872, 0.874, 0.875,

### Call 16

Command:
    f="$(git rev-parse --git-common-dir)/sdlc-factory-machine-history.jsonl"; grep '"command"' "$f" | python3 -c "
    import sys,json
    r=[json.loads(l) for l in sys.stdin]
    print(set((x['level']) for x in r)); c=[x['cores'] for x in r]
    print(c[-30:]); s=[x for x in c if x<8][-20:]; print(sorted(s)[17]); print(r[0]['at'], r[-1]['at'])"
Exit: 0
Output:
    {'normal', 'land'}
    [0.995, 0.987, 0.975, 0.485, 0.556, 0.704, 8.843, 10.292, 0.885, 0.844, 0.83, 10.613, 10.11, 0.872, 0.917, 0.901, 0.936, 0.841, 0.996, 0.995, 0.966, 0.875, 1.005, 1.558, 1.774, 0.601, 1.755, 0.573, 0.388, 0.433]
    1.558
    2026-12-24T22:57:15Z 2026-12-25T04:10:53Z

### Call 17

Command:
    sed -n 3560,3600p scripts/run_records.py
Exit: 0
Output:
                "kind": row["kind"] if isinstance(row.get("kind"), str) else None,
                "level": row["level"] if isinstance(row.get("level"), str) else None,
                "since": since, "until": until, "wall": wall, "cpu": cpu,
                **{k: _whole_or_none(row.get(k)) for k in ("peak_kb", "share", "weight", "nested",
                                                           "pool")},
            })  # fmt: skip
        return out


    def use_by_step(rows: list[dict]) -> dict[str, dict]:
        """`machine_use()`' rows summed by step, in the order each step first appears (360 R10), the
        one sum close's `Sdlc-Use` and the retrospective build on: `runs`; `wall` and `cpu`, summed;
        `share_s`, core-seconds given (`share` times `wall`), and `slots_s`, slot-seconds held
        (`weight` times `wall`), each over the rows that name it; and `peak_kb`, the largest known,
        else None. Never adds one step into another: a check inside an agent's session is in both
        rows, and summing them would count its seconds twice."""
        out: dict[str, dict] = {}
        for row in rows:
            s = out.setdefault(row["step"], {"runs": 0, "wall": 0.0, "cpu": 0.0, "share_s": 0.0,
                                             "slots_s": 0.0, "peak_kb": None})  # fmt: skip

### Call 18

Command:
    grep -n "_cpu_busy" -r plugins scripts tests | grep -v "def _cpu_busy"; sed -n 3420,3452p tests/test_machine.py; sed -n 3660,3690p tests/test_machine.py
Exit: 0
Output:
        holds = {"1-a": _held_by("001-a", 5.0), "1-b": _held_by("002-b", second),
                 "dead-c": _held_by("003-c", 100.0)}  # fmt: skip
        with _declared(root, holds):
            if waits:
                with (
                    pytest.raises(factory.SlotWaitExpired),
                    factory.machine_pool.machine_slots(root, machine, "008-x"),
                ):
                    raise AssertionError("it started past the cores")
            else:
                with factory.machine_pool.machine_slots(root, machine, "008-x") as (_, waited):
                    assert waited == 0.0
        err = capsys.readouterr().err
        assert ("008-x: waiting for cores (9.0 of 10 in use, this step needs 2.0)" in err) is waits


    @pytest.mark.parametrize("others", [False, True])
    def test_a_check_inside_an_agent_never_waits_on_cpu(tmp_path, monkeypatch, capsys, others):
        """366 R6, R7: a check inside an agent's session (`held > 0`) admitted by fit takes its fit
        weight less what its session holds and starts at once, whatever the reading, beside its own

### Call 19

Command:
    ls templates/; cat templates/plan.md 2>/dev/null | head -40
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>

### Call 20

Command:
    sed -n 1,40p tests/test_machine.py; grep -n "^def _fit_pool\|^def _seed\|^def _readings\|^def _held_by\|^def _declared\|^def _pool\|^def _history\|^def _mine\|^def _holds" -A14 tests/test_machine.py | head -140; tail -5 tests/test_machine.py
Exit: 0
Output:
    3657:def _held_by(change: str, cores: float, kind: str = "gate", weight: int = 1) -> dict:
    3658-    return {"change": change, "kind": kind, "step": kind, "weight": weight, "slots": [5],
    3659-            "since": 1.0, "admitted": "fit", "cores": cores}  # fmt: skip
    3660-
    3661-
    3662-@pytest.mark.parametrize(("second", "waits"), [(4.0, True), (3.0, False)])
    3663-def test_declared_cores_count_above_the_load(tmp_path, monkeypatch, capsys, second, waits):
    3664-    """366 R6, R7: the cores in use are the larger of the load and the sum the live holds
    3665-    declare: with 5 and 4 declared on a load of 0, a step measured at 2 waits, saying `9.0 of 10
    3666-    in use`; with 5 and 3 it fits exactly and starts; a dead hold declaring 100 counts nothing."""
    3667-    root, machine = _fit_pool(tmp_path, monkeypatch)
    3668-    monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
    3669-    _seed(root, "gate", "normal", 2.0)
    3670-    _readings(monkeypatch, 0.0)
    3671-    holds = {"1-a": _held_by("001-a", 5.0), "1-b": _held_by("002-b", second),
            factory.subprocess,
            "run",
            lambda argv, **kw: subprocess.CompletedProcess(argv, 1, LINUX_PS, ""),
        )
        assert factory.machine_pool.process_list() is None, "a non-zero exit is no list"

### Call 21

Command:
    cat >> tests/test_machine.py <<'EOF'


    # ---------------------------------------------------------------- 566: commands sized by kind


    @pytest.mark.portable
    @pytest.mark.parametrize(("command", "kind"), [
        ("./check.sh", "suite"),
        ("cd /x && bash check.sh 2>&1 | tail -5", "suite"),
        ("uv run --quiet --script /p/plugins/factory/scripts/factory.py check 566", "suite"),
        ("uv run --group dev pytest -q", "suite"),
        ("uv run --group dev pytest -q -n auto --dist worksteal", "suite"),
        ("uv run --group dev pytest tests/test_x.py -nauto", "suite"),
        ("python -m pytest -k drafts", "suite"),
        ("uv run --group dev pytest -q -m portable", "suite"),
        ("uv run --group dev pytest tests/test_x.py -q -n 1", "small"),
        ("uv run --group dev pytest tests/test_x.py::test_y -q", "small"),
        ("uv run --group dev pytest -n 0 tests/test_x.py", "small"),
        ("uv run --group dev ruff check .", "small"),
        ("git status --short", "small"),
        ("uv run --quiet --script /p/plugins/factory/scripts/factory.py checks 566", "small"),
        ("echo 'unclosed", "small"),
    ])  # fmt: skip
    def test_command_kind_sorts_a_suite_from_a_small_command(command, kind) -> None:
        """566: a command that runs the whole suite (`check.sh`, `factory.py check`, or `pytest` given
        no test path or more than one worker by `-n`) is a `suite`, every other a `small` one, read
        as the Bash tool hands it (`eval`'d) and bare."""
        assert factory.command_kind(command) == kind
        assert factory.command_kind(_tool(command)) == kind
    EOF
    uv run --group dev pytest tests/test_machine.py -q -k command_kind 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_machine.py::test_command_kind_sorts_a_suite_from_a_small_command[uv run --quiet --script /p/plugins/factory/scripts/factory.py checks 566-small]
    FAILED tests/test_machine.py::test_command_kind_sorts_a_suite_from_a_small_command[echo 'unclosed-small]
    15 failed, 404 deselected in 1.87s

### Call 22

Command:
    uv run --group dev pytest tests/test_machine.py -q -k command_kind 2>&1 | tail -8
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed, 404 deselected in 0.28s

### Call 23

Command:
    uv run --group dev pytest tests/test_machine.py -q -k command_kind 2>&1 | tail -2
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed, 404 deselected in 0.34s

### Call 24

Command:
    sed -n 3275,3300p tests/test_machine.py; sed -n 3210,3240p tests/test_machine.py
Exit: 0
Output:
        monkeypatch.setattr(factory.machine_pool, "_use_start",
                            lambda: (factory.machine_pool._children_usage(), next(clock),
                                     factory._utc_now()))  # fmt: skip
        monkeypatch.setattr(factory.time, "monotonic", lambda: real())
        machine = factory.machine_pool.machine_of(4)
        with factory.machine_pool.machine_slots(root, machine, "008-x", "gate", "land",
                                   record=record if recorded else None):  # fmt: skip
            monkeypatch.setattr(factory.time, "monotonic", lambda: next(clock))
        monkeypatch.setattr(factory.time, "monotonic", real)
        [row] = _history(root)
        assert set(row) == {"step", "level", "cores", "at"}, row
        assert (row["step"], row["level"], row["cores"]) == ("gate", "land", 2.0), row
        datetime.strptime(row["at"], "%Y-%m-%dT%H:%M:%SZ")
        assert len(_use_rows(record)) == (1 if recorded else 0)


    def _end_block(monkeypatch, root: Path, record: Path, step: str, wall: float, cpu: float) -> None:
        """Run `_use_end()` on a block of `step` that held for `wall` seconds and used `cpu`."""
        monkeypatch.setattr(factory.machine_pool, "_children_usage", lambda: (10.0 + cpu, 1))
        monkeypatch.setattr(factory.time, "monotonic", lambda: 1000.0)

### Call 25

Command:
    sed -n 3240,3262p tests/test_machine.py
Exit: 0
Output:
        fields = {"step": step, "level": "normal", "kind": step, "share": 1, "weight": 1}
        factory.machine_pool._use_end(record, ((10.0, 1), 1000.0 - wall, factory._utc_now()), fields,
                         _common(root))  # fmt: skip


    def test_a_block_under_the_floor_adds_no_history_row(tmp_path, monkeypatch) -> None:
        """375: a held block whose `wall` is under `HISTORY_MIN_WALL` adds no row to the machine's
        history, so a step that barely ran (a command that never started) can't pull its measure
        down; its use still reaches the change's `MACHINE_USE`. A block at the floor or past it adds
        its row as before."""
        assert factory.HISTORY_MIN_WALL == 2.0
        root = _repo(tmp_path)
        record = tmp_path / "change"
        (record / "runs").mkdir(parents=True)
        _end_block(monkeypatch, root, record, "gate", 0.05, 0.01)
        assert _history(root) == []
        _end_block(monkeypatch, root, record, "gate", factory.HISTORY_MIN_WALL, 4.0)
        _end_block(monkeypatch, root, record, "gate", 60.0, 240.0)
        assert [r["cores"] for r in _history(root)] == [2.0, 4.0]
        assert [r["wall"] for r in _use_rows(record)] == [0.05, 2.0, 60.0]

### Call 26

Command:
    cat >> tests/test_machine.py <<'EOF'


    def _sized(level: str, size: str | None, cores: list[float]) -> list[dict]:
        """`command` history rows at `level`, each tagged `size` unless it is None, as today's are."""
        rows = _hist("command", level, cores)
        return [{**r, "size": size} if size else r for r in rows]


    @pytest.mark.portable
    def test_measured_cores_counts_by_size() -> None:
        """566: a command's measure reads its own kind's rows: a `small` one only rows tagged small,
        a `suite` its own and the untagged `command` rows written before sizes, so it keeps the
        conservative estimate from its first run; a kind with too few rows measures nothing, and so
        takes the fixed weight. Unsized, a step reads only untagged rows, as before."""
        pool = factory.machine_pool
        rows = _sized("normal", None, [10.0] * 6) + _sized("normal", "small", [1.0] * 6)
        assert pool.measured_cores(rows, "command", "normal", "small") == 1.0
        assert pool.measured_cores(rows, "command", "normal", "suite") == 10.0
        assert pool.measured_cores(rows, "command", "normal") == 10.0
        assert pool.measured_cores(_sized("normal", None, [10.0] * 6), "command", "normal",
                                   "small") is None  # fmt: skip
        rows += _sized("normal", "suite", [8.0] * 20)
        assert pool.measured_cores(rows, "command", "normal", "suite") == 8.0
        assert pool.measured_cores(rows, "command", "normal") == 10.0


    # The last 30 `command` rows of the machine's history on 2026-12-25, in order (the intent's day).
    DAY = [0.995, 0.987, 0.975, 0.485, 0.556, 0.704, 8.843, 10.292, 0.885, 0.844, 0.83, 10.613,
           10.11, 0.872, 0.917, 0.901, 0.936, 0.841, 0.996, 0.995, 0.966, 0.875, 1.005, 1.558, 1.774,
           0.601, 1.755, 0.573, 0.388, 0.433]  # fmt: skip


    @pytest.mark.portable
    def test_replaying_the_days_history_by_size() -> None:
        """566: the day's history as it was, untagged, then replayed with each row of 8 cores or more
        read as a full suite and the rest as small: a small command reserves about 1 core, the suite
        about 10, where the one shared key gave every command 10."""
        pool = factory.machine_pool
        rows = _sized("normal", None, DAY)
        assert pool.measured_cores(rows, "command", "normal") > 10.0
        for cores in DAY:
            rows += _sized("normal", "suite" if cores >= 8 else "small", [cores])
        small = pool.measured_cores(rows, "command", "normal", "small")
        suite = pool.measured_cores(rows, "command", "normal", "suite")
        assert small < 2.0 and 9.0 < suite < 11.0, (small, suite)


    def test_a_sized_block_adds_its_size_to_the_history(tmp_path, monkeypatch) -> None:
        """566: a block held with a size writes it on its history row beside `step`, which stays
        `command`, so the readers of `MACHINE_USE` and `MACHINE_WAITS` are unchanged; an unsized
        block writes the row as before."""
        root = _repo(tmp_path)
        monkeypatch.setattr(factory.machine_pool, "_children_usage", lambda: (14.0, 1))
        monkeypatch.setattr(factory.time, "monotonic", lambda: 1000.0)
        fields = {"step": "command", "level": "normal", "kind": "agent", "share": 1, "weight": 1}
        start = ((10.0, 1), 998.0, factory._utc_now())
        factory.machine_pool._use_end(None, start, fields, _common(root), "small")
        factory.machine_pool._use_end(None, start, fields, _common(root))
        sized, bare = _history(root)
        assert (sized["step"], sized["size"], sized["cores"]) == ("command", "small", 2.0), sized
        assert "size" not in bare, bare


    def test_the_history_trims_by_size(tmp_path, monkeypatch) -> None:
        """566: past `HISTORY_BYTES` the trim keeps the last `HISTORY_ROWS` of each size apart, so
        a run of small commands never trims the suite's rows away."""
        root = _repo(tmp_path)
        where = _common(root)
        rows = _sized("normal", "suite", [10.0] * 5) + _sized("normal", "small", [1.0] * 30)
        (where / factory.MACHINE_HISTORY).write_text("".join(json.dumps(r) + "\n" for r in rows))
        monkeypatch.setattr(factory, "HISTORY_BYTES", 100)
        factory.machine_pool._append_history(where, _sized("normal", "small", [1.0])[0])
        sizes = [r.get("size") for r in _history(root)]
        assert (sizes.count("suite"), sizes.count("small")) == (5, 20), sizes
    EOF
    uv run --group dev pytest tests/test_machine.py -q -k "by_size or replaying or sized_block or trims_by" 2>&1 | tail -6
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_measured_cores_counts_by_size - TypeError:...
    FAILED tests/test_machine.py::test_replaying_the_days_history_by_size - Asser...
    FAILED tests/test_machine.py::test_a_sized_block_adds_its_size_to_the_history
    FAILED tests/test_machine.py::test_the_history_trims_by_size - AssertionError...
    4 failed, 419 deselected in 0.82s

### Call 27

Command:
    python3 -c "
    D=[0.995, 0.987, 0.975, 0.485, 0.556, 0.704, 8.843, 10.292, 0.885, 0.844, 0.83, 10.613,10.11, 0.872, 0.917, 0.901, 0.936, 0.841, 0.996, 0.995, 0.966, 0.875, 1.005, 1.558, 1.774,0.601, 1.755, 0.573, 0.388, 0.433]
    for k in range(0,11): print(k, sorted(D[k:k+20])[17])"
Exit: 0
Output:
    0 10.11
    1 10.11
    2 10.11
    3 10.11
    4 10.11
    5 10.11
    6 10.11
    7 10.11
    8 1.774
    9 1.774
    10 1.774

### Call 28

Command:
    python3 - <<'EOF'
    p='tests/test_machine.py'
    s=open(p).read()
    s=s.replace("""# The last 30 `command` rows of the machine's history on 2026-12-25, in order (the intent's day).
    DAY = [0.995, 0.987, 0.975, 0.485, 0.556, 0.704, 8.843, 10.292, 0.885, 0.844, 0.83, 10.613,
           10.11, 0.872, 0.917, 0.901, 0.936, 0.841, 0.996, 0.995, 0.966, 0.875, 1.005, 1.558, 1.774,
           0.601, 1.755, 0.573, 0.388, 0.433]  # fmt: skip""","""# 26 `command` rows in a row of the machine's history on 2026-12-25, the intent's day, in order:
    # the shared key's last 20 then gave every command 10.11 cores.
    DAY = [0.995, 0.987, 0.975, 0.485, 0.556, 0.704, 8.843, 10.292, 0.885, 0.844, 0.83, 10.613,
           10.11, 0.872, 0.917, 0.901, 0.936, 0.841, 0.996, 0.995, 0.966, 0.875, 1.005, 1.558, 1.774,
           0.601]  # fmt: skip""")
    s=s.replace("""    assert pool.measured_cores(rows, "command", "normal") > 10.0
    ""","""    assert pool.measured_cores(rows, "command", "normal") == 10.11
    """)
    s=s.replace("""about 10, where the one shared key gave every command 10.\"\"\"""","""about 10, where the one shared key gave every command 10.11.\"\"\"""")
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 29

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/machine_pool.py'
    s=open(p).read()
    old_mc='''def measured_cores(rows: list, step: str, level: str) -> float | None:
        """The cores a step of `step` at `level` has used (366 R1): of the rows of that step and level
        whose cores read (`_row_cores()`), the last `HISTORY_ROWS`, and their `HISTORY_PERCENTILE`th
        percentile by nearest rank; None with fewer than `HISTORY_MIN`. Pure."""
        found = []
        for row in rows:
            if isinstance(row, dict) and row.get("step") == step and row.get("level") == level:'''
    new_mc='''def measured_cores(rows: list, step: str, level: str, size: str | None = None) -> float | None:
        """The cores a step of `step` at `level` has used (366 R1): of the rows of that step and level
        whose cores read (`_row_cores()`), the last `HISTORY_ROWS`, and their `HISTORY_PERCENTILE`th
        percentile by nearest rank; None with fewer than `HISTORY_MIN`. Pure. An agent's command of a
        `size` (566) reads only rows of that size, but a `suite` also reads the rows with none, the
        ones written before commands had sizes, so it keeps their conservative measure."""
        sizes = {size, None} if size in (None, "suite") else {size}
        found = []
        for row in rows:
            if (isinstance(row, dict) and row.get("step") == step and row.get("level") == level
                    and row.get("size") in sizes):  # fmt: skip'''
    assert old_mc in s; s=s.replace(old_mc,new_mc)

    old_ue='''def _use_end(record: Path | None, start: tuple, fields: dict, where: Path | None = None) -> None:'''
    new_ue='''def _use_end(
        record: Path | None, start: tuple, fields: dict, where: Path | None = None,
        size: str | None = None,
    ) -> None:  # fmt: skip'''
    assert old_ue in s; s=s.replace(old_ue,new_ue)
    old_doc='''    block that held `HISTORY_MIN_WALL` or longer (375)."""'''
    new_doc='''    block that held `HISTORY_MIN_WALL` or longer (375), its `size` beside `step` when given (566)."""'''
    assert old_doc in s; s=s.replace(old_doc,new_doc)
    old_row='''            _append_history(where, {"step": fields["step"], "level": fields["level"],
                                        "cores": round(cpu / wall, 3),
                                        "at": factory._utc_now()})  # fmt: skip'''
    new_row='''            _append_history(where, {"step": fields["step"], "level": fields["level"],
                                        **({"size": size} if size else {}),
                                        "cores": round(cpu / wall, 3),
                                        "at": factory._utc_now()})  # fmt: skip'''
    assert old_row in s; s=s.replace(old_row,new_row)
    old_tr='''    atomically, keeping the last `HISTORY_ROWS` rows of each `(step, level)` in order. A trim that'''
    new_tr='''    atomically, keeping the last `HISTORY_ROWS` rows of each `(step, level, size)` in order (566:
        a row with no size is its own key, so the old rows a suite reads are kept apart). A trim that'''
    assert old_tr in s; s=s.replace(old_tr,new_tr)
    old_k='''            key = (old.get("step"), old.get("level"))'''
    new_k='''            key = (old.get("step"), old.get("level"), old.get("size"))'''
    assert old_k in s; s=s.replace(old_k,new_k)
    open(p,'w').write(s)
    EOF
    grep -n "def _use_end" -A12 plugins/factory/scripts/machine_pool.py | grep -n "366 R4\|575\|size" ; uv run --group dev pytest tests/test_machine.py -q -k "by_size or replaying or sized_block or trims_by" 2>&1 | tail -4
Exit: 0
Output:
    3:314-    size: str | None = None,
    12:323-    or without a `record` (366 R4), so a `check` by hand teaches the history too, but only for a
    13:324-    block that held `HISTORY_MIN_WALL` or longer (375), its `size` beside `step` when given (566)."""
    ....                                                                     [100%]
    4 passed, 419 deselected in 2.51s

### Call 30

Command:
    cat >> tests/test_machine.py <<'EOF'


    @pytest.mark.parametrize(("command", "runs"), [("git status --short", True), ("./check.sh", False)])
    def test_a_small_command_starts_beside_a_running_suite(tmp_path, monkeypatch, command, runs):
        """566: with a suite running that declares 10.1 of 18 cores, a small command measured at its
        own kind's 0.9 starts at once, where a full suite, measured on the old shared rows at 10.1,
        waits on the cores reserved and is refused past `COMMAND_WAIT`, never run."""
        root = _pool(tmp_path, monkeypatch, 18)
        monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
        monkeypatch.setattr(factory, "COMMAND_WAIT", 0.4)
        monkeypatch.setattr(factory, "CPU_POLL", 0.05)
        _readings(monkeypatch, 1.0)
        path = _common(root) / factory.MACHINE_HISTORY
        rows = _sized("normal", None, [10.1] * 6) + _sized("normal", "small", [0.9] * 6)
        path.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
        with _declared(root, {"1-suite": _held_by("001-a", 10.1, "agent")}):
            got = _command_run(root, command)
        assert (got == 0) is runs, got
        assert (got == factory.COMMAND_BUSY_EXIT) is not runs, got
    EOF
    uv run --group dev pytest tests/test_machine.py -q -k "starts_beside" 2>&1 | tail -4
Exit: 0
Output:
    008-reopen-drafts: the machine's slots stayed short for 0.4s, so the command didn't run
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_small_command_starts_beside_a_running_suite[git status --short-True]
    1 failed, 1 passed, 423 deselected in 1.30s

### Call 31

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/machine_pool.py'
    s=open(p).read()
    old='''    held: int = 0, *, step: str | None = None, record: Path | None = None,
        wait: float | None = None,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip
        """Hold a step's weight'''
    new='''    held: int = 0, *, step: str | None = None, record: Path | None = None,
        wait: float | None = None, size: str | None = None,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip
        """Hold a step's weight'''
    assert old in s; s=s.replace(old,new)
    old='''        cores = measured_cores(_history_rows(where), used["step"], level)'''
    new='''        cores = measured_cores(_history_rows(where), used["step"], level, size)'''
    assert old in s; s=s.replace(old,new)
    assert s.count('_use_end(record, measured, used, where)')==2
    s=s.replace('_use_end(record, measured, used, where)','_use_end(record, measured, used, where, size)')
    old='''    Admitted by measured fit (366): as it enters, with `measured_cores()` of its step and level
        from `MACHINE_HISTORY`'''
    new='''    Admitted by measured fit (366): as it enters, with `measured_cores()` of its step and level
        (and `size`, an agent's command's kind, 566, which its history row keeps) from `MACHINE_HISTORY`'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''    wait: float | None = None,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip
        """`machine_slots()` for one of an agent's commands (R5): an agent's weight, kind `agent`,
        step `command`, at the session's `level`, its wait and use recorded in `record`, the change
        folder, when there is one; past `wait` (`COMMAND_WAIT` when not given), `SlotWaitExpired`."""
        with machine_pool.machine_slots(
            root, machine, change, "agent", level, step="command", record=record,
            wait=COMMAND_WAIT if wait is None else wait,
        ) as got:  # fmt: skip'''
    new='''    wait: float | None = None, size: str | None = None,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip
        """`machine_slots()` for one of an agent's commands (R5): an agent's weight, kind `agent`,
        step `command`, at the session's `level`, its wait and use recorded in `record`, the change
        folder, when there is one; past `wait` (`COMMAND_WAIT` when not given), `SlotWaitExpired`.
        Measured by its `size`, `command_kind()`'s, when given (566)."""
        with machine_pool.machine_slots(
            root, machine, change, "agent", level, step="command", record=record,
            wait=COMMAND_WAIT if wait is None else wait, size=size,
        ) as got:  # fmt: skip'''
    assert old in s; s=s.replace(old,new)
    old='''                    stack.enter_context(command_hold(root, machine, change, level, record))'''
    new='''                    size = command_kind(command)
                        stack.enter_context(command_hold(root, machine, change, level, record,
                                                         size=size))  # fmt: skip'''
    assert old in s; s=s.replace(old,new)
    old='''    machine's pool: in this process's working directory,'''
    new='''    machine's pool, measured by its kind (`command_kind()`, 566): in this process's working directory,'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_machine.py -q -k "starts_beside" 2>&1 | tail -2
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 423 deselected in 0.82s

### Call 32

Command:
    grep -n "def cmd_command_run" -A12 plugins/factory/scripts/factory.py; grep -n "size = command_kind" -A3 plugins/factory/scripts/factory.py
Exit: 0
Output:
    9312:def cmd_command_run(
    9313-    root: Path, change: str, level: str, record: Path | None, command: str,
    9314-    log: Path | None = None,
    9315-) -> int:  # fmt: skip
    9316-    """Run a script a per-command session's prefix hands over (R5). The Bash tool's script
    9317-    (`BASH_TOOL_RE`) is noted in the session's `log` and run holding an agent's weight of the
    9318-    machine's pool, measured by its kind (`command_kind()`, 566): in this process's working directory, with its stdin, stdout and stderr,
    9319-    through `_agent_shell()`, its environment `child_env()` with `SDLC_CPUS` its share and
    9320-    `MACHINE_HELD` its weight, and exits with its exit (`128 + n` for a signal). Nothing of the
    9321-    wait is printed (R6). Past `COMMAND_WAIT` the command never runs: one line on stderr, and
    9322-    `COMMAND_BUSY_EXIT` (R7). Any other script runs unheld (`_run_unheld()`)."""
    9323-    try:
    9324-        if not BASH_TOOL_RE.search(command):
    9338:                    size = command_kind(command)
    9339-                    stack.enter_context(command_hold(root, machine, change, level, record,
    9340-                                                     size=size))  # fmt: skip
    9341-                finally:

### Call 33

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''    machine's pool, measured by its kind (`command_kind()`, 566): in this process's working directory, with its stdin, stdout and stderr,
        through `_agent_shell()`, its environment `child_env()` with `SDLC_CPUS` its share and
        `MACHINE_HELD` its weight, and exits with its exit (`128 + n` for a signal). Nothing of the
        wait is printed (R6).'''
    new='''    machine's pool, measured by its kind (`command_kind()`, 566): in this process's working
        directory, with its stdin, stdout and stderr, through `_agent_shell()`, its environment
        `child_env()` with `SDLC_CPUS` its share and `MACHINE_HELD` its weight, and exits with its
        exit (`128 + n` for a signal). Nothing of the wait is printed (R6).'''
    assert old in s; s=s.replace(old,new)
    old='''                    size = command_kind(command)
                        stack.enter_context(command_hold(root, machine, change, level, record,
                                                         size=size))  # fmt: skip'''
    new='''                    stack.enter_context(command_hold(
                            root, machine, change, level, record, size=command_kind(command)
                        ))  # fmt: skip'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_machine.py -q -k "starts_beside" 2>&1 | tail -1
Exit: 0
Output:
    2 passed, 423 deselected in 0.82s

### Call 34

Command:
    python3 - <<'EOF'
    p='tests/test_machine.py'
    s=open(p).read()
    old='''    assert err.count("008-x: waiting for cores (9.5 of 10 in use, this step needs 2.0)") == 1, err'''
    new='''    said = "008-x: waiting for cores (1.0 of 10 reserved, load 9.5; this step needs 2.0)"
        assert err.count(said) == 1, err'''
    assert old in s; s=s.replace(old,new)
    old='''    assert ("008-x: waiting for cores (9.0 of 10 in use, this step needs 2.0)" in err) is waits'''
    new='''    assert ("008-x: waiting for cores (9.0 of 10 reserved, load 0.0; this step needs 2.0)"
                in err) is waits  # fmt: skip'''
    assert old in s; s=s.replace(old,new)
    old='''    declare: with 5 and 4 declared on a load of 0, a step measured at 2 waits, saying `9.0 of 10
        in use`;'''
    new='''    declare: with 5 and 4 declared on a load of 0, a step measured at 2 waits, saying `9.0 of 10
        reserved, load 0.0` (566);'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    p='tests/test_gate_queue.py'
    s=open(p).read()
    old='''    """366 R13: a ticket waiting on the cores reads `cpu`, and `status` says `cores busy`."""'''
    new='''    """366 R13: a ticket waiting on the cores reads `cpu`, and `status` says `cores reserved`
        (566), not load the person could look for in `top`."""'''
    assert old in s; s=s.replace(old,new)
    old='''    assert line.endswith("cores busy"), line'''
    new='''    assert line.endswith("cores reserved"), line'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "_cpu_busy" -B8 -A3 tests/test_machine.py | sed -n 1,20p
Exit: 0
Output:
    3604-    odd = RECORDS.read_hold(json.dumps({**old, "admitted": "x", "cores": "2"}))
    3605-    assert (odd["admitted"], odd["cores"]) == ("weight", None), odd
    3606-    where = _common(root)
    3607-    (where / factory.run_records.HOLD_NAME.format("1-old")).write_text(json.dumps(old))
    3608-    fd = os.open(where / factory.run_records.HOLD_LOCK.format("1-old"), os.O_RDWR | os.O_CREAT)
    3609-    try:
    3610-        assert factory._try_lock(fd)
    3611-        # 10 cores times 4 of 10 slots: 4.0, over a load of 1.0.
    3612:        assert factory.machine_pool._cpu_busy(where, {"load": 1.0, "stalled": False}, 10) == 4.0
    3613-    finally:
    3614-        os.close(fd)
    3615-

### Call 35

Command:
    uv run --group dev pytest tests/test_machine.py tests/test_gate_queue.py -q -k "cores_dont_fit or count_above_the_load or names_a_cpu_wait or cause_words" 2>&1 | tail -6
Exit: 0
Output:
    <path-to-clone>/.claude/worktrees/566-size-commands-by-kind/tests/test_gate_queue.py:1315: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_step_waits_while_its_cores_dont_fit - As...
    FAILED tests/test_machine.py::test_declared_cores_count_above_the_load[4.0-True]
    FAILED tests/test_gate_queue.py::test_status_names_a_cpu_wait - AssertionErro...
    3 failed, 2 passed, 511 deselected in 1.64s

### Call 36

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/machine_pool.py'
    s=open(p).read()
    old='''def _cpu_busy(where: Path, reading: dict, slots: int) -> float | None:
        """The cores in use now, for a step admitted by fit (366 R6, R7): the larger of the load and
        the cores every other live hold declares (`read_hold()`'s, an older writer's estimated from
        its weight, R12). None while no other live hold exists: a lone step waits on CPU only behind a
        step ahead in line waiting for cores (`_waiting_cores()`)."""'''
    new='''def _reserved_cores(where: Path, slots: int) -> float | None:
        """The cores every other live hold declares, for a step admitted by fit (366 R6, R7):
        `read_hold()`'s, an older writer's estimated from its weight (R12). The cores in use are the
        larger of these and the load; the wait's line names the two apart (566). None while no other
        live hold exists: a lone step waits on CPU only behind a step ahead in line waiting for cores
        (`_waiting_cores()`)."""'''
    assert old in s; s=s.replace(old,new)
    old='''    return max(reading["load"], total) if found else None'''
    new='''    return total if found else None'''
    assert old in s; s=s.replace(old,new)
    old='''                busy = _cpu_busy(where, reading, slots)
                    # A step waiting for cores ahead in line is owed them first: its declared cores
                    # count as in use, so a lighter step behind never overtakes it on CPU (R9).
                    owed = _waiting_cores(where, queue[:place])
                    if busy is None:'''
    new='''                reserved = _reserved_cores(where, slots)
                    # A step waiting for cores ahead in line is owed them first: its declared cores
                    # count as in use, so a lighter step behind never overtakes it on CPU (R9).
                    owed = _waiting_cores(where, queue[:place])
                    if reserved is None:'''
    assert old in s; s=s.replace(old,new)
    old='''                else:
                        busy, stalled = busy + owed, reading["stalled"]'''
    new='''                else:
                        busy, stalled = max(reading["load"], reserved) + owed, reading["stalled"]'''
    assert old in s; s=s.replace(old,new)
    old='''                        print(f"{change}: waiting for cores ({busy:.1f} of {usable_cores()} in "
                                  f"use, this step needs {cores:.1f}{stall})", file=sys.stderr,
                                  flush=True)  # fmt: skip'''
    new='''                        booked = (reserved or 0.0) + owed
                            print(f"{change}: waiting for cores ({booked:.1f} of {usable_cores()} "
                                  f"reserved, load {reading['load']:.1f}; this step needs "
                                  f"{cores:.1f}{stall})", file=sys.stderr, flush=True)  # fmt: skip'''
    assert old in s; s=s.replace(old,new)
    old='''not stalled and the cores in use (`_cpu_busy()`, with'''
    new='''not stalled and the cores in use (the larger of the load and `_reserved_cores()`, with'''
    assert old in s; s=s.replace(old,new)
    old='''else it lets them go, says `cpu` and its cores on its ticket and `waiting for cores` once, and'''
    new='''else it lets them go, says `cpu` and its cores on its ticket and `waiting for cores` once (the
        cores reserved and the load, 566), and'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    p='tests/test_machine.py'
    s=open(p).read()
    old='''        # 10 cores times 4 of 10 slots: 4.0, over a load of 1.0.
            assert factory.machine_pool._cpu_busy(where, {"load": 1.0, "stalled": False}, 10) == 4.0'''
    new='''        # 10 cores times 4 of 10 slots: 4.0.
            assert factory.machine_pool._reserved_cores(where, 10) == 4.0'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    p='tests/test_modules.py'
    s=open(p).read()
    assert s.count('"_cpu_busy"')==1
    s=s.replace('"_cpu_busy"','"_reserved_cores"')
    open(p,'w').write(s)
    p='scripts/sdlc.py'
    s=open(p).read()
    assert s.count('"cpu": "cores busy"')==1
    s=s.replace('"cpu": "cores busy"','"cpu": "cores reserved"')
    open(p,'w').write(s)
    p='scripts/board.html'
    s=open(p).read()
    assert s.count('cpu: "cores busy"')==1
    s=s.replace('cpu: "cores busy"','cpu: "cores reserved"')
    open(p,'w').write(s)
    EOF
    sed -n 500,515p plugins/factory/scripts/machine_pool.py; sed -n 8255,8260p scripts/sdlc.py
Exit: 0
Output:
        What it publishes (359), none of which changes when the step starts: its ticket's `cause`
        each time the reason it waits changes (R2), each memory reading (R5), a hold for as long as
        it holds its slots (R4), and, for `step` (the command, `kind` when not given) with a change
        folder `record`, the wait's row once it waited past the grace, taken or run out (R10).
        And, with a `record`, what the block used once it held it, on every way out of it (360 R1,
        R3), by `_use_end()`: a wait that ran out held nothing and writes none (R4). Measuring adds
        no wait and no lock, and changes no weight, share or slot taken (R6).

        Admitted by measured fit (366): as it enters, with `measured_cores()` of its step and level
        (and `size`, an agent's command's kind, 566, which its history row keeps) from `MACHINE_HISTORY` and a CPU reading (`cpu_reading()`), its weight is `fit_weight()` of
        them, never above the fixed one, and once its slots are free it starts only while the CPU is
        not stalled and the cores in use (the larger of the load and `_reserved_cores()`, with those the steps ahead of it in line wait
        for on CPU, `_waiting_cores()`, so it never overtakes them) plus its own fit `usable_cores()`;
        else it lets them go, says `cpu` and its cores on its ticket and `waiting for cores` once (the
        cores reserved and the load, 566), and
        reads again every `CPU_POLL`, on the same clock, past which it is a `SlotWaitExpired`. Alone in

    # Why a step waits for the machine (359 R6, R8), in the words `status` and the board's card say.
    CAUSE_WORDS = {"slots": "slots full", "memory": "memory pressure", "cpu": "cores reserved",
                   "unknown": "cause unknown"}  # fmt: skip

### Call 37

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/machine_pool.py'
    s=open(p).read()
    old='''    Admitted by measured fit (366): as it enters, with `measured_cores()` of its step and level
        (and `size`, an agent's command's kind, 566, which its history row keeps) from `MACHINE_HISTORY` and a CPU reading (`cpu_reading()`), its weight is `fit_weight()` of
        them, never above the fixed one, and once its slots are free it starts only while the CPU is
        not stalled and the cores in use (the larger of the load and `_reserved_cores()`, with those the steps ahead of it in line wait
        for on CPU, `_waiting_cores()`, so it never overtakes them) plus its own fit `usable_cores()`;
        else it lets them go, says `cpu` and its cores on its ticket and `waiting for cores` once (the
        cores reserved and the load, 566), and
        reads again every `CPU_POLL`,'''
    new='''    Admitted by measured fit (366): as it enters, with `measured_cores()` of its step and level
        (and `size`, an agent's command's kind, 566, which its history row keeps) from
        `MACHINE_HISTORY` and a CPU reading (`cpu_reading()`), its weight is `fit_weight()` of them,
        never above the fixed one, and once its slots are free it starts only while the CPU is not
        stalled and the cores in use (the larger of the load and `_reserved_cores()`, with those the
        steps ahead of it in line wait for on CPU, `_waiting_cores()`, so it never overtakes them)
        plus its own fit `usable_cores()`; else it lets them go, says `cpu` and its cores on its
        ticket and `waiting for cores` once (the cores reserved and the load, 566), and reads again
        every `CPU_POLL`,'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_machine.py tests/test_gate_queue.py tests/test_modules.py -q -n 4 2>&1 | tail -4; uv run --group dev ruff check plugins/factory/scripts scripts tests 2>&1 | tail -5; uv run --group dev ruff format --check plugins/factory/scripts scripts tests | tail -3
Exit: 0
Output:
    ........................................................................ [ 81%]
    ........................................................................ [ 91%]
    ...........................................................              [100%]
    707 passed in 36.78s
    3668 |     root, machine = _fit_pool(tmp_path, monkeypatch)
    3669 |     monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
         |

    Found 3 errors.
    217 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/machine_pool.py. Call Read before editing.]

### Call 38

Command:
    uv run --group dev ruff check plugins/factory/scripts scripts tests --output-format concise 2>&1 | tail -5; git diff --stat
Exit: 0
Output:
    plugins/factory/scripts/factory.py:9321:101: E501 Line too long (139 > 100)
    plugins/factory/scripts/machine_pool.py:324:101: E501 Line too long (101 > 100)
    tests/test_machine.py:3667:101: E501 Line too long (116 > 100)
    Found 3 errors.
     plugins/factory/scripts/factory.py      |  90 +++++++++++++++++++--
     plugins/factory/scripts/machine_pool.py |  71 ++++++++++-------
     scripts/board.html                      |   2 +-
     scripts/sdlc.py                         |   2 +-
     tests/test_gate_queue.py                |   5 +-
     tests/test_machine.py                   | 135 ++++++++++++++++++++++++++++++--
     tests/test_modules.py                   |   2 +-
     7 files changed, 260 insertions(+), 47 deletions(-)

### Call 39

Command:
    sed -n 9319,9323p plugins/factory/scripts/factory.py; sed -n 322,325p plugins/factory/scripts/machine_pool.py; sed -n 3665,3668p tests/test_machine.py
Exit: 0
Output:
        directory, with its stdin, stdout and stderr, through `_agent_shell()`, its environment
        `child_env()` with `SDLC_CPUS` its share and `MACHINE_HELD` its weight, and exits with its
        exit (`128 + n` for a signal). Nothing of the wait is printed (R6). Past `COMMAND_WAIT` the command never runs: one line on stderr, and
        `COMMAND_BUSY_EXIT` (R7). Any other script runs unheld (`_run_unheld()`)."""
        try:
        was. And, with `where`, the git common dir, its cores added to `MACHINE_HISTORY` first, with
        or without a `record` (366 R4), so a `check` by hand teaches the history too, but only for a
        block that held `HISTORY_MIN_WALL` or longer (375), its `size` beside `step` when given (566)."""
        keep = record is not None and (record / factory.run_records.MACHINE_USE).parent.is_dir()
        """366 R6, R7: the cores in use are the larger of the load and the sum the live holds
        declare: with 5 and 4 declared on a load of 0, a step measured at 2 waits, saying `9.0 of 10
        reserved, load 0.0` (566); with 5 and 3 it fits exactly and starts; a dead hold declaring 100 counts nothing."""
        root, machine = _fit_pool(tmp_path, monkeypatch)

### Call 40

Command:
    python3 - <<'EOF'
    for p,old,new in [
    ('plugins/factory/scripts/factory.py','''    exit (`128 + n` for a signal). Nothing of the wait is printed (R6). Past `COMMAND_WAIT` the command never runs: one line on stderr, and
        `COMMAND_BUSY_EXIT` (R7).''','''    exit (`128 + n` for a signal). Nothing of the wait is printed (R6). Past `COMMAND_WAIT` the
        command never runs: one line on stderr, and `COMMAND_BUSY_EXIT` (R7).'''),
    ('plugins/factory/scripts/machine_pool.py','''    block that held `HISTORY_MIN_WALL` or longer (375), its `size` beside `step` when given (566)."""''','''    block that held `HISTORY_MIN_WALL` or longer (375), its `size` beside `step` when given
        (566)."""'''),
    ('tests/test_machine.py','''    reserved, load 0.0` (566); with 5 and 3 it fits exactly and starts; a dead hold declaring 100 counts nothing."""''','''    reserved, load 0.0` (566); with 5 and 3 it fits exactly and starts; a dead hold declaring
        100 counts nothing."""'''),
    ]:
        s=open(p).read(); assert old in s, p; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts scripts tests --output-format concise 2>&1 | tail -2
Exit: 0
Output:
    plugins/factory/scripts/factory.py:9322:101: E501 Line too long (124 > 100)
    Found 1 error.

### Call 41

Command:
    sed -n 9316,9324p plugins/factory/scripts/factory.py
Exit: 0
Output:
        """Run a script a per-command session's prefix hands over (R5). The Bash tool's script
        (`BASH_TOOL_RE`) is noted in the session's `log` and run holding an agent's weight of the
        machine's pool, measured by its kind (`command_kind()`, 566): in this process's working
        directory, with its stdin, stdout and stderr, through `_agent_shell()`, its environment
        `child_env()` with `SDLC_CPUS` its share and `MACHINE_HELD` its weight, and exits with its
        exit (`128 + n` for a signal). Nothing of the wait is printed (R6). Past `COMMAND_WAIT` the
        command never runs: one line on stderr, and `COMMAND_BUSY_EXIT` (R7). Any other script runs unheld (`_run_unheld()`)."""
        try:
            if not BASH_TOOL_RE.search(command):

### Call 42

Command:
    uv run --group dev ruff check plugins/factory/scripts scripts tests --output-format concise 2>&1 | tail -2; uv run --group dev ruff format --check . | tail -2
Exit: 0
Output:
    All checks passed!
    459 files already formatted

### Call 43

Command:
    uv run --group dev pytest tests/test_machine.py -q -k command_kind 2>&1 | grep -E "FAILED|passed|failed|assert" | head -5
Exit: 0
Output:
    >       assert factory.command_kind(command) == kind
    E       AssertionError: assert 'small' == 'suite'
    FAILED tests/test_machine.py::test_command_kind_sorts_a_suite_from_a_small_command[uv run --group dev pytest tests/test_x.py -nauto-suite]
    1 failed, 14 passed, 410 deselected in 0.44s

### Call 44

Command:
    uv run --group dev pytest tests/test_machine.py -q -k "command_kind or counts_by_size or replaying or starts_beside" 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -8
Exit: 0
Output:
    Command did not complete within its 420s timeout and was moved to the background (ID: bwpchqnkj). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-566-size-commands-by-kind/6c1d30

### Call 45

Command:
    for i in $(seq 80); do test -s /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-566-size-commands-by-kind/6c1d3098-680b-4906-bdf7-190db8db5005/tasks/bwpchqnkj.output && break; sleep 5; done; cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-566-size-commands-by-kind/6c1d3098-680b-4906-bdf7-190db8db5005/tasks/bwpchqnkj.output
Exit: 0
Output:
    [killed]

### Call 46

Command:
    ps -ax -o pid,ppid,etime,command | grep -E "566-size-commands-by-kind.*(check.sh|pytest)|check.sh" | grep -v grep | head
Exit: 75
Output:
    566-size-commands-by-kind: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 47

Command:
    ps -ax -o pid,ppid,etime,command | grep -E "check.sh|pytest" | grep -v grep | head -20
Exit: 0
Output:
    (Bash completed with no output)

### Call 48

Command:
    timeout 300 uv run --group dev pytest tests/test_machine.py -q -p no:cacheprovider -k "command_kind or counts_by_size or replaying or starts_beside" 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: assert None == 10.0
    E        +  where None = <function measured_cores at 0x10563ede0>([{'step': 'command', 'level': 'normal', 'cores': 10.0, 'at': '2026-12-14T00:00:00Z'}, {'step': 'command', 'level': 'no...at': '2026-12-14T00:00:00Z'}, {'step': 'command', 'le
    E        +    where <function measured_cores at 0x10563ede0> = <module 'factory_machine_pool' from '<path-to-clone>/.claude/worktrees/566-size-commands-by-kind/plugins/factory/scripts/machine_pool.py'>.measured_cores
    E       TypeError: '<' not supported between instances of 'float' and 'NoneType'
    E       AssertionError: 128
    E       assert (128 == 0) is True
    E       AssertionError: 127
    E       assert (127 == 75) is not False

### Call 49

Command:
    timeout 300 uv run --group dev pytest tests/test_machine.py -q -p no:cacheprovider -k "command_kind or counts_by_size or replaying or starts_beside" 2>&1 | tail -1
Exit: 0
Output:
    19 passed, 406 deselected in 56.96s

### Call 50

Command:
    timeout 300 uv run --group dev pytest tests/test_machine.py -q -p no:cacheprovider -k "starts_beside" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: 75
    E       assert (75 == 0) is True
    1 failed, 1 passed, 423 deselected in 1.54s

### Call 51

Command:
    timeout 300 uv run --group dev pytest tests/test_machine.py -q -p no:cacheprovider -k "trims_by or starts_beside" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: ['small', 'small', 'small', 'small', 'small', 'small', ...]
    E       assert (0, 20) == (5, 20)
    E
    E         At index 0 diff: 0 != 5

### Call 52

Command:
    timeout 300 uv run --group dev pytest tests/test_machine.py -q -p no:cacheprovider -k "sized_block" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       KeyError: 'size'
    1 failed, 424 deselected in 0.18s

### Call 53

Command:
    timeout 300 uv run --group dev pytest tests/test_machine.py -q -p no:cacheprovider -k "sized_block" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'step': 'command', 'level': 'normal', 'cores': 2.0, 'at': '2026-12-25T04:41:04Z'}
    E       assert ('command', None, 2.0) == ('command', 'small', 2.0)
    E

### Call 54

Command:
    timeout 300 uv run --group dev pytest tests/test_gate_queue.py -q -p no:cacheprovider -k "names_a_cpu_wait" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError:     1. 010-x  gate (1)  normal  0 open changes wait on it  waited 0s  cores busy
    E       assert False
    E        +  where False = <built-in method endswith of str object at 0x106327ab0>('cores reserved')

### Call 55

Command:
    timeout 300 uv run --group dev pytest tests/test_machine.py -q -p no:cacheprovider -k "cores_dont_fit or count_above_the_load" 2>&1 | grep -E "^E   *Assert|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: 008-x: waiting for cores (1.0 of 10 reserved; this step needs 2.0)
    E       AssertionError: assert ('008-x: waiting for cores (9.0 of 10 reserved, load 0.0; this step needs 2.0)' in '008-x: waiting for cores (9.0 of 10 reserved; this step needs 2.0)\n') is True
    2 failed, 1 passed, 422 deselected in 1.22s

### Call 56

Command:
    sed -n 45,70p plugins/factory/MACHINE.md; echo ----; sed -n 236,250p plugins/factory/MACHINE.md; echo ----; sed -n 430,446p plugins/factory/README.md; echo ---; sed -n 536,544p plugins/factory/README.md; echo ---; sed -n 576,590p docs/REFERENCE.md; echo; sed -n 1588,1596p docs/REFERENCE.md
Exit: 0
Output:
    `sdlc-factory-machine-history.jsonl` in the git common dir, and a step with 5 runs of its step and
    level there takes only the slots the 90th percentile of its last 20 needs (never more than its
    fixed weight), and starts once those cores fit under the usable cores beside the other live
    steps, reading the load average (and on Linux CPU pressure) with no subprocess. A gate admitted
    by fit takes no turn, so two gates whose cores fit together run at once; a gate on its fixed
    weight holds slot 0, the one gate turn, so one such gate runs at a time. With no history, no reading or a
    reading that fails, it falls back to its fixed weight. `[machine] slots` stays
    the bound, and no key is added. Each reading also records memory wanted and has, in bytes, for
    the board and `status` alone: nothing waits on them, since a step waits on memory only while the
    kernel reports pressure. A step admitted by fit is still told its fixed weight's share in

    `normal` gate, ranked by the open changes waiting on its change and by how long it has waited,
    behind any landing's gate. It prints its place after its waiting line (`NNN-slug: place 2 in line
    for 7 gate slots (normal; 0 open changes wait on it; waited 12s)`), and `/sdlc:status` lists the
    whole line under `Gate queue`, each step's kind and weight with it, and why it waits (`slots
    full`, `memory pressure`, `cores busy`, or `cause unknown` for a step that doesn't say), while
    any step waits (`plugins/factory/README.md`, *The gate queue*). While any step holds
    slots, `status` also prints `Machine: <used> of <slots> slots in use (…); slots by measured fit <n>,
    by fixed weight <n>`, ending with the last reading's figures, each only when read, then its age:
    `· cpu 1.2× (11.7 on 10 cores) · mem 1.1× (36.0 GB of 32) · 3m ago`, with `, stalled`,

### Call 57

Command:
    python3 - <<'EOF'
    edits = {
    'plugins/factory/MACHINE.md': [
    ('''   `sdlc-factory-machine-history.jsonl` in the git common dir, by step and level. A round's gate
       and a landing's gate are kept apart.''',
    '''   `sdlc-factory-machine-history.jsonl` in the git common dir, by step and level. A round's gate
       and a landing's gate are kept apart. An agent's commands are kept apart by their size, too
       (`command_kind()`): a `suite` runs the whole suite (`check.sh`, `factory.py check`, or `pytest`
       given no test path or more than one worker by `-n`), and every other command is `small`. So a
       quick `ruff check` books what small commands have used, about a core, and a full run what full
       runs have used. A suite also counts the history's `command` rows written before commands had a
       size, so it keeps the conservative estimate from its first run; a small command with too
       little history of its own falls back to its fixed weight.'''),
    ('''other live holds declare (`_cpu_busy()`).''', '''other live holds declare (`_reserved_cores()`).'''),
    ('''- `cores busy`: its slots are free, but it was admitted by measured fit and its cores don't fit
      beside the load (or beside the other holds' declared cores, or cores owed to steps ahead).''',
    '''- `cores reserved`: its slots are free, but it was admitted by measured fit and its cores don't
      fit beside the cores the other holds reserve, or beside the load, or cores owed to steps ahead.
      It says *reserved* because the reservation, not load you could find in `top`, is what usually
      holds it.'''),
    ('''- `NNN-slug: waiting for cores (9.5 of 10 in use, this step needs 2.0)`: cores. Here
      `in use` means busy as the admission path computes it, including owed cores, not booked slots.
      On Linux,''',
    '''- `NNN-slug: waiting for cores (1.0 of 10 reserved, load 9.5; this step needs 2.0)`: cores.
      `reserved` is the cores the other live holds declare plus those owed to steps ahead in line,
      and `load` the load average; the step waits while the larger of the two, plus what it needs,
      is over the usable cores. On Linux,'''),
    ('''wait with `cores busy`.''', '''wait with `cores reserved`.'''),
    ('''  Long `cores busy` waits with low slot use''', '''  Long `cores reserved` waits with low slot use'''),
    ],
    'plugins/factory/README.md': [
    ('''  and a landing's apart), whether or not the change has a `runs/`;''',
    '''  and a landing's apart, and an agent's commands by size, a `suite` that runs the whole suite apart
      from a `small` one, `command_kind()`), whether or not the change has a `runs/`;'''),
    ('''  for cores (9.5 of 10 in use, this step needs 2.0)` once,''',
    '''  for cores (1.0 of 10 reserved, load 9.5; this step needs 2.0)` once,'''),
    ('''its cores don't fit (`cores busy`).''', '''its cores don't fit (`cores reserved`).'''),
    ],
    'docs/REFERENCE.md': [
    ('''`slots
    full`, `memory pressure`, `cores busy`, or''', '''`slots
    full`, `memory pressure`, `cores reserved`, or'''),
    ],
    }
    for p, pairs in edits.items():
        s = open(p).read()
        for old, new in pairs:
            assert s.count(old) == 1, (p, old[:50])
            s = s.replace(old, new)
        open(p, 'w', newline='\n').write(s)
    EOF
    grep -n "Per-command slots" -A8 plugins/factory/README.md | sed -n 1,4p
Exit: 0
Output:
    462:- **Per-command slots.** Agents hold per command by default: `factory.py agent` starts each
    463-  session with `CLAUDE_CODE_SHELL_PREFIX` naming a wrapper of its own in the git common dir
    464-  (`sdlc-factory-command-run-<key>.sh`), so Claude Code hands every shell command the session runs
    465-  to `factory.py command-run`. A Bash call takes the agent's slot for as long as it runs: it prints

### Call 58

Command:
    git grep -n "cores busy\|_cpu_busy\|in use, this step needs" -- . ':!.sdlc/work/inbox.md' ':!.sdlc/work/566-size-commands-by-kind'; git grep -n "by step and level\|(step, level)" -- docs plugins/factory/*.md README.md | head
Exit: 0
Output:
    .sdlc/retros/2026-12-24.md:445:| plugins/factory/scripts/machine_pool.py::_cpu_busy | commits | 2 | — | — |
    .sdlc/retros/2026-12-24.md:446:| plugins/factory/scripts/machine_pool.py::_cpu_busy | lines | 25 | — | — |
    plugins/factory/MACHINE.md:52:   `sdlc-factory-machine-history.jsonl` in the git common dir, by step and level. A round's gate
    plugins/factory/README.md:435:  `sdlc-factory-machine-history.jsonl` in the git common dir, by step and level (a round's gate

### Call 59

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/machine_pool.py'
    s=open(p).read()
    old="""share of the pool from the 90th percentile of its step and level's last runs in `MACHINE_HISTORY`
    (`measured_cores()`),"""
    assert old in s
    s=s.replace(old,"""share of the pool from the 90th percentile of its step and level's last runs in `MACHINE_HISTORY`
    (an agent's command's of its size, 566; `measured_cores()`),""")
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev ruff check . --output-format concise | tail -3; uv run --group dev ruff format --check . | tail -1
Exit: 0
Output:
    plugins/factory/scripts/machine_pool.py:12:101: E501 Line too long (133 > 100)
    Found 1 error.
    459 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/machine_pool.py. Call Read before editing.]

### Call 60

Command:
    uv run --group dev ruff check . --output-format concise | tail -1; timeout 900 uv run --group dev pytest tests/test_machine.py tests/test_gate_queue.py tests/test_modules.py tests/test_hand_gate.py tests/test_feature_map.py -q -p no:cacheprovider -n 4 2>&1 | tail -3
Exit: 0
Output:
    Found 1 error.
    ........................................................................ [ 97%]
    ....................                                                     [100%]
    812 passed in 50.88s

### Call 61

Command:
    uv run --group dev ruff check . --output-format concise | head -3
Exit: 0
Output:
    plugins/factory/scripts/machine_pool.py:13:101: E501 Line too long (126 > 100)
    Found 1 error.

### Call 62

Command:
    uv run --group dev ruff check . --output-format concise | tail -1; git status --short
Exit: 0
Output:
    Found 1 error.
     M docs/REFERENCE.md
     M plugins/factory/MACHINE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/machine_pool.py
     M scripts/board.html
     M scripts/sdlc.py
     M tests/test_gate_queue.py
     M tests/test_machine.py
     M tests/test_modules.py
    ?? .sdlc/work/566-size-commands-by-kind/

### Call 63

Command:
    uv run --group dev ruff check . --output-format concise | head -2; sed -n 12,17p plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
    plugins/factory/scripts/machine_pool.py:15:101: E501 Line too long (134 > 100)
    Found 1 error.
    (an agent's command's of its size, 566; `measured_cores()`), never above its fixed weight, and
    falls back to the fixed weight with no history or no CPU reading. A gate on its fixed weight
    holds the gates' one turn, slot 0 (`gate_turns()`); an agent locks only the top of the pool
    (`slot_range()`), so a check inside its session always finds the rest. Each step is told its share in `SDLC_CPUS` (`machine_share()`).

    **The queue.** A step that waits leaves a ticket beside the slots, its lock taken before its

### Call 64

Command:
    uv run --group dev ruff check . --output-format concise | tail -1; uv run --group dev ruff format --check . | tail -1
Exit: 0
Output:
    All checks passed!
    459 files already formatted

### Call 65

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 566 2>&1 | tail -15
Exit: 0
Output:
    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/566-size-commands-by-kind/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 66

Command:
    ls .sdlc/work/566-size-commands-by-kind/; ls .sdlc/work/566-size-commands-by-kind/build 2>/dev/null; git status --short | head
Exit: 0
Output:
    intent.md
    plan.md
    runs
     M docs/REFERENCE.md
     M plugins/factory/MACHINE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/machine_pool.py
     M scripts/board.html
     M scripts/sdlc.py
     M tests/test_gate_queue.py
     M tests/test_machine.py
     M tests/test_modules.py

### Call 67

Command:
    head -20 check.sh
Exit: 0
Output:
    #!/usr/bin/env bash
    # Everything that says whether this plugin is correct. Fail-fast: a step that fails stops the rest,
    # so a green finish means every step ran and passed.
    set -euo pipefail
    cd "$(dirname "$0")"

    # `--round` is a factory build round's gate, this repo's `[commands] round_check` (445): the same
    # steps, with pytest told `--round`, which leaves out the slow scratch-repo tests
    # `tests/round_gate.py` names unless the round's changed paths (`SDLC_CHANGED`) hold one of their
    # triggers. `--rest` is this repo's `[commands] land_rest` (484): pytest alone, told `--rest`,
    # which runs exactly what `--round` left out for the same `SDLC_CHANGED`, for a landing that
    # reuses the round's gate on the tree it passed. The lint, the format check and the validates
    # already ran there. Run plainly, as CI, ship and every other landing run it, nothing is left out.
    # Any other argument is refused before a step runs.
    round=()
    rest=false
    case "$#:${1-}" in
      0:) ;;
      1:--round) round=(--round) ;;
      1:--rest) rest=true ;;

### Call 68

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_machine.py -k "command_kind or counts_by_size or replaying or sized_block or trims_by or starts_beside or cores_dont_fit or count_above_the_load or cpu_busy or reserved_cores or old_writer" tests/test_gate_queue.py::test_status_names_a_cpu_wait tests/test_gate_queue.py::test_the_boards_cause_words_are_statuss
Exit: 0
Output:
    ........................                                                 [100%]
    24 passed, 403 deselected in 2.37s

### Call 69

Command:
    ! git grep -n "cores busy\|_cpu_busy\|in use, this step needs" -- scripts plugins docs tests README.md
Exit: 75
Output:
    566-size-commands-by-kind: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 70

Command:
    ! git grep -n "cores busy\|_cpu_busy\|in use, this step needs" -- scripts plugins docs tests README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 71

Command:
    grep -n "_reserved_cores(where, 10)" -B14 tests/test_machine.py | grep "def test"
Exit: 0
Output:
    (Bash completed with no output)

### Call 72

Command:
    awk 'NR<=3612 && /^def test/ {l=$0} NR==3612 {print l}' tests/test_machine.py
Exit: 0
Output:
    def test_a_hold_says_how_it_was_admitted(tmp_path, monkeypatch) -> None:

## Run 2

Session: 6c1d3098-680b-4906-bdf7-190db8db5005
Task: mend
Replaced: f1f0b5bbd0c48bf0

### Call 1

Command:
    uv run --group dev ruff check . --output-format concise
Exit: 0
Output:
    All checks passed!

### Call 2

Command:
    uv run --group dev ruff format --check .
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is un)
Output:
    The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is unsafe. The hook produced th

### Call 3

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 566 > /tmp/566-check.log 2>&1
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 4

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    464 files already formatted

### Call 5

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 566 > /tmp/566-check.log 2>&1
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    tail -3 /tmp/566-check.log; grep -E "passed|failed" /tmp/566-check.log | tail -2; git status --short
Exit: 0
Output:
    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    ✔ Validation passed
    ✔ Validation passed
     M docs/REFERENCE.md
     M plugins/factory/MACHINE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/machine_pool.py
     M scripts/board.html
     M scripts/sdlc.py
     M tests/test_gate_queue.py
     M tests/test_machine.py
     M tests/test_modules.py
    ?? .sdlc/work/566-size-commands-by-kind/

