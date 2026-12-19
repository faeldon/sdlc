# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 37883e54-ced7-4e17-9112-0cd86c48d65e
Task: build

### Call 1

Command:
    ls .sdlc/work/476-nested-check-never-waits-on-its-gate && cat .sdlc/work/476-nested-check-never-waits-on-its-gate/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `MACHINE_HELD` stays a scheduling hint: an agent forging it only jumps its own check's wait.

    ## Open questions

    - How does a nested check know which live hold is its own session's command (a token in its
      environment beside `MACHINE_HELD`, or its parent process), so it leaves out that hold alone?

    ## Approach

    In `take_plan()`, skip the `cause` `cpu` gate's kept turn when `strict` (and in the
    `factory_records.py` copy). In the nested check's fit (`_take_place()` and `_slot_wait()`'s cores
    logic), leave out of `_cpu_busy()` the hold of the agent command the check runs inside, found from
    what `command-run` gives the session's environment, and leave out of `_waiting_cores()` the
    tickets ahead that `strict` already lets it pass. Test each piece with pure tests on `take_plan()`
    and the cores functions, and one test that rebuilds the 2026-12-19 deadlock and shows the check
    admitted.
    ?? .sdlc/work/476-nested-check-never-waits-on-its-gate/
    4339791b File 2026-12-19-36
    ed293950 Close 473-unsplit-citation-says-why
    90403783 A citation inside a call the evidence check can't split says so, and what to run instead

### Call 2

Command:
    grep -n "def take_plan\|def _take_place\|def _slot_wait\|def _cpu_busy\|def _waiting_cores\|MACHINE_HELD\|strict" plugins/factory/scripts/factory.py | head -80; grep -n "def take_plan\|strict\|cpu" scripts/factory_records.py | head -40
Exit: 0
Output:
    10381:    `MACHINE_HELD`, and the Bash tool's timeouts raised by `COMMAND_WAIT` (`bash_timeouts()`); a
    10388:    that weight in `MACHINE_HELD` (R7), so a `check` it runs counts it. Either way `--by
    10415:        told = {MACHINE_HELD: str(weight)}
    11008:    `MACHINE_HELD` its weight, and exits with its exit (`128 + n` for a signal). Nothing of the
    11036:                         MACHINE_HELD: str(weight), **session_marker()},
    12534:UNSET_FOR_SDLC = ("SDLC_CLOSE_RAN", OWN_SCRIPT_ENV, "VIRTUAL_ENV", MACHINE_HELD)
    681:    undecodable file (`open_ledger()`) or agree with a strict copy in `factory.py` keeps its own
    2632:TICKET_CAUSES = ("slots", "memory", "cpu")
    2713:def take_plan(
    2714:    queue: list[dict], mine: str, free: set[int], slots: int, gate_jobs: int, strict: bool = False
    2724:        if strict and len(avail) < ticket["weight"]:
    2727:        if ticket["kind"] == "gate" and not turn and ticket.get("cause") == "cpu":
    2964:    and `cpu` seconds, and `peak_kb`, `share`, `weight`, `nested` and `pool`, each a whole number
    2966:    `wall` or `cpu` is missing, negative or no number, is passed over. A measure, never a
    2971:        wall, cpu = _number(row.get("wall")), _number(row.get("cpu"))
    2972:        if not (since and until and since <= until) or wall is None or cpu is None:
    2978:            "since": since, "until": until, "wall": wall, "cpu": cpu,
    2987:    one sum close's `Sdlc-Use` and the retrospective build on: `runs`; `wall` and `cpu`, summed;
    2994:        s = out.setdefault(row["step"], {"runs": 0, "wall": 0.0, "cpu": 0.0, "share_s": 0.0,
    2998:        s["cpu"] += row["cpu"]

### Call 3

Command:
    sed -n 6500,6570p plugins/factory/scripts/factory.py; echo ----; sed -n 2705,2745p scripts/factory_records.py
Exit: 0
Output:
                continue
            left -= set(avail)
            if ticket["kind"] == "gate" and not turn and ticket.get("cause") == "cpu":
                left -= set(slot_pick("gate", 1, left, slots, gate_jobs))
        return None


    def read_urgent(text: str) -> set[str]:
        """`factory.py`'s `read_urgent()`: the changes marked urgent; none when it won't read."""
        try:
            data = json.loads(text)
        except ValueError:
            return set()
        marks = data.get("changes") if isinstance(data, dict) else None
        return set(marks) if isinstance(marks, dict) else set()


    def queue_order(tickets: list[dict], urgent: set[str], now: float) -> list[dict]:
        """`factory.py`'s `queue_order()`: the tickets in the order a freed slot goes to them, each a
        copy with `effective`, the level it ranks at."""

### Call 4

Command:
    sed -n 7130,7520p plugins/factory/scripts/factory.py
Exit: 0
Output:
    HISTORY_ROWS = 20
    HISTORY_MIN = 5
    # A held block shorter than this, in seconds, adds no history row (375): a command that never
    # started or failed at once would pull its step's measure, and so its fit weight, down to 1.
    HISTORY_MIN_WALL = 2.0
    HISTORY_PERCENTILE = 90
    # Past this size the history is rewritten keeping the last `HISTORY_ROWS` rows of each key (R4).
    HISTORY_BYTES = 256 * 1024
    MACHINE_HISTORY = "sdlc-factory-machine-history.jsonl"


    def _row_cores(row: object) -> float | None:
        """A history row's cores: its `cores`, else its `cpu / wall` with `wall` above 0; None for a
        row that gives neither as a finite number of 0 or more."""
        if not isinstance(row, dict):
            return None
        value = row.get("cores")
        if value is None:
            cpu, wall = row.get("cpu"), row.get("wall")
            numbers = all(isinstance(v, int | float) and not isinstance(v, bool) for v in (cpu, wall))

### Call 5

Command:
    sed -n 6460,6500p plugins/factory/scripts/factory.py; grep -n "def gate_turns" -A15 plugins/factory/scripts/factory.py; sed -n 10990,11060p plugins/factory/scripts/factory.py; grep -n "held_weight()" plugins/factory/scripts/factory.py
Exit: 0
Output:
            if isinstance(e, MemoryWaitExpired):
                what = ROOM_WHAT[2] if outside_pressure(e.reading) else ROOM_WHAT[1]
            print(ROOM_LINE.format(change=change, what=what, waited=f"{e.waited:g}"),
                  file=sys.stderr, flush=True)  # fmt: skip
            return COMMAND_BUSY_EXIT
        return 128 - done.returncode if done.returncode < 0 else done.returncode


    @command(
        "command-run",
        "run a factory session's shell command, a Bash call holding its slot in the machine's pool",
        arg("--root", required=True, help="the session's checkout"),
        arg("--change", required=True, help="the change or step the session is for"),
        arg("--level", choices=["land", "normal"], default="normal"),
        arg("--record", help="the change folder its wait and use are recorded in"),
        arg("--log", help="the session's log of held calls, which the audit reads"),
        arg("command", nargs="+", help="the script Claude Code hands its shell prefix"),
    )
    7489:def held_weight() -> int:
    8119:            held_weight(),

### Call 6

Command:
    grep -n "machine" -A6 .sdlc/config.toml | head -20; grep -n "def step_weight" -A20 plugins/factory/scripts/factory.py; sed -n 6491,6500p plugins/factory/scripts/factory.py; grep -n "def fit_weight" -A15 plugins/factory/scripts/factory.py; grep -n "def command_hold" -A40 plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    10996-    return 128 - done.returncode if done.returncode < 0 else done.returncode
    10997-
    10998-
    10999-@memo_call
    11000-def cmd_command_run(
    11001-    root: Path, change: str, level: str, record: Path | None, command: str,
    11002-    log: Path | None = None,
    11003-) -> int:  # fmt: skip
    11004-    """Run a script a per-command session's prefix hands over (R5). The Bash tool's script
    11005-    (`BASH_TOOL_RE`) is noted in the session's `log` and run holding an agent's weight of the
    11006-    machine's pool: in this process's working directory, with its stdin, stdout and stderr,
    11007-    through `_agent_shell()`, its environment `child_env()` with `SDLC_CPUS` its share and
    11008-    `MACHINE_HELD` its weight, and exits with its exit (`128 + n` for a signal). Nothing of the
    11009-    wait is printed (R6). Past `COMMAND_WAIT` the command never runs: one line on stderr, and
    11010-    `COMMAND_BUSY_EXIT` (R7). Any other script runs unheld (`_run_unheld()`)."""
    11011-    try:
    11012-        if not BASH_TOOL_RE.search(command):
    11013-            return _run_unheld(command)
    11014-    except OSError as e:
    11015-        print(f"{change}: the command couldn't be run: {e}", file=sys.stderr, flush=True)

### Call 7

Command:
    grep -n "^GATE_SHARE\|^SLOT_WAIT\|^COMMAND_WAIT" plugins/factory/scripts/factory.py; grep -rn "slots\|gate_jobs" .sdlc/config.toml; grep -n "D1\|370" .sdlc/work/*/decisions.md 2>/dev/null | head; git log --oneline -S"strict and len(avail)" -- plugins/factory/scripts/factory.py | cat; git log --oneline -S'cores is not None and held == 0' -- plugins/factory/scripts/factory.py | cat
Exit: 0
Output:
    448:SLOT_WAIT = 2 * GATE_TIMEOUT
    1298:GATE_SHARE = (3, 4)
    10556:COMMAND_WAIT = 5 * 60
    (eval):1: no matches found: .sdlc/work/*/decisions.md
    7ba33d9e One machine budget for the factory instead of separate contention knobs
    e0c17982 Let gates admitted by measured fit share or skip the gate turn
    3cdc5f90 Admit heavy factory steps by measured fit instead of fixed weights

### Call 8

Command:
    sed -n 8085,8140p plugins/factory/scripts/factory.py; grep -n "def _run_check" -A5 plugins/factory/scripts/factory.py | head; grep -n "machine_slots(" plugins/factory/scripts/factory.py
Exit: 0
Output:
    8010:def _run_check(
    8011-    root: Path, command: str, capture: bool, cpus: int, extra: dict[str, str] | None = None
    8012-) -> subprocess.CompletedProcess:
    8013-    """Run the base branch's `[commands] check` in `root`, within `GATE_TIMEOUT`, with `cpus`, the
    8014-    gate's share, in `SDLC_CPUS`: the one function that runs a host's check and build, for `gate`
    8015-    (`capture`, its output into the record) and `check` (its output straight through to the
    472:# How long it waited for its slots first (`machine_slots()`'s `waited`, 0.0 for none), for the
    6625:# is (R4); only `machine_slots()` removes a dead one (`_clear_dead_holds()`). Each memory reading
    7088:    """`machine_slots()` waited `SLOT_WAIT` seconds without its weight free: `waited`, the
    7097:    """`machine_slots()` found its weight free but the machine still short of memory at
    7160:def machine_slots(
    7809:    `command-run` gives up; `machine_slots()`' admission never reads it. True only under
    8113:        with machine_slots(
    8225:        with machine_slots(
    10920:    """`machine_slots()` for an agent session (355 R4), its wait recorded in `record`, the change
    10932:    with machine_slots(
    10979:    """`machine_slots()` for one of an agent's commands (R5): an agent's weight, kind `agent`,
    10982:    with machine_slots(
    12135:                    machine_slots(
    12945:        with machine_slots(

### Call 9

Command:
    grep -n "take_plan" -r tests scripts | head -30; grep -n "def _machine\b\|\"gate_jobs\"" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    tests/test_machine.py:390:        assert mod.take_plan([ahead, fit], "f", {0, 1, 2, 3}, 10, 1) is None, ahead
    tests/test_machine.py:391:    assert mod.take_plan([fit], "f", {0, 1, 2, 3}, 10, 1) == [1, 2]
    tests/test_machine.py:393:    assert mod.take_plan([_t("a", "agent", 1), fit], "f", {8, 9}, 10, 1) is None
    tests/test_machine.py:394:    assert mod.take_plan([_t("a", "agent", 1), fit], "f", {7, 8, 9}, 10, 1) == [7, 8]
    tests/test_machine.py:398:    assert mod.take_plan(queue, "g", {0, 8, 9}, 10, 1) == [0, 8, 9]
    tests/test_machine.py:399:    assert mod.take_plan(queue, "f", {0, 8, 9}, 10, 1) is None
    tests/test_machine.py:3892:        plan = mod.take_plan([ahead, fixed], "g", every, 10, 1)
    tests/test_machine.py:3896:    assert mod.take_plan([ahead, _t("c", "accept", 7)], "c", every, 10, 1) == list(range(3, 10))
    tests/test_machine.py:3897:    assert mod.take_plan([ahead, _t("c", "accept", 8)], "c", every, 10, 1) is None
    tests/test_machine.py:3900:    assert mod.take_plan([held, _t("c", "accept", 8)], "c", every, 10, 1) == list(range(2, 10))
    287:    "gate_jobs": 1,
    305:    "gate_jobs": {"now": "[machine] slots", "until": "1.16.0", "default": 1},
    1027:    cfg["gate_jobs"], jobs_warnings = _gate_jobs(root)
    1029:    cfg["machine"], machine_warnings = _machine(root, cfg["gate_jobs"])
    1075:    if "gate_jobs" in data and data.get("gate_jobs") != cfg["gate_jobs"]:
    1218:    jobs = _base_factory(root).get("gate_jobs", DEFAULTS["gate_jobs"])
    1220:        return DEFAULTS["gate_jobs"], [
    1226:def _machine(root: Path, gate_jobs: int) -> tuple[dict, list[str]]:
    1246:    if "gate_jobs" in base:
    1247:        warnings.append(_gate_jobs_warning(root, base["gate_jobs"]))

### Call 10

Command:
    sed -n 1,40p tests/test_machine.py | grep -n "import\|def \|mod\b\|factory =" ; sed -n 225,300p tests/test_machine.py; sed -n 375,405p tests/test_machine.py; sed -n 3870,3905p tests/test_machine.py; grep -n "take_plan\|pinned\|PINNED" tests/test_modules.py tests/test_hand_gate.py | head
Exit: 0
Output:
        assert mod.take_plan([ahead, _t("c", "accept", 7)], "c", every, 10, 1) == list(range(3, 10))
        assert mod.take_plan([ahead, _t("c", "accept", 8)], "c", every, 10, 1) is None
        # A gate needing a turn ahead of it is untouched: it already holds the turn back.
        held = {**_tt("h", "gate", 2, True), "cause": "cpu"}
        assert mod.take_plan([held, _t("c", "accept", 8)], "c", every, 10, 1) == list(range(2, 10))


    def test_a_fixed_gate_never_starts_ahead_of_a_fit_gate_waiting_on_cores(
        tmp_path, monkeypatch
    ) -> None:
    tests/test_modules.py:560:    and the records it writes, which the board's copies are pinned to, stay in `factory.py`."""
    tests/test_modules.py:1202:    # 365: the landing probe's copy of `sdlc.py`'s, pinned in `tests/test_windows.py`.
    tests/test_modules.py:1718:def test_the_seed_reader_is_a_pinned_copy(tmp_path) -> None:
    tests/test_modules.py:1880:    factory's value, so a copy added later under the factory's name is pinned with no new test."""
    tests/test_modules.py:1898:def test_the_park_records_names_stay_pinned() -> None:
    tests/test_modules.py:1910:    assert park <= shared, f"no longer pinned: {sorted(park - shared)}"
    tests/test_modules.py:1913:def test_the_hold_records_names_stay_pinned() -> None:
    tests/test_modules.py:1924:    assert hold <= shared, f"no longer pinned: {sorted(hold - shared)}"
    tests/test_modules.py:1927:def test_the_stall_records_names_stay_pinned() -> None:
    tests/test_modules.py:1940:    assert stall <= shared, f"no longer pinned: {sorted(stall - shared)}"

### Call 11

Command:
    sed -n 316,345p tests/test_machine.py; sed -n 3903,3990p tests/test_machine.py; grep -n "^def _tt\|^def _machine_cfg\|^def _fit\|def _history\|^def _holds\|^def _repo" -A6 tests/test_machine.py | head -60
Exit: 0
Output:
    1152-
    1153-
    1154-def test_a_step_holding_slots_says_so_and_clears_it(tmp_path) -> None:
    1155-    """359 R4: while a step holds its slots it keeps a hold in the git common dir (its change,
    --
    3118:def _history(root: Path) -> list[dict]:
    3119-    path = _common(root) / factory.MACHINE_HISTORY
    3120-    if not path.is_file():
    3121-        return []
    3122-    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines()]
    3123-
    3124-
    --
    3289:def _fit_pool(tmp_path: Path, monkeypatch) -> tuple[Path, dict]:
    3290-    """A pool of 10 slots on 10 cores, its waits short, and nothing measured yet."""
    3291-    root = _repo(tmp_path)
    3292-    monkeypatch.setattr(factory, "usable_cores", lambda: 10)
    3293-    monkeypatch.setattr(factory, "SLOT_WAIT", 0.5)
    3294-    monkeypatch.setattr(factory, "CPU_POLL", 0.05)
    3295-    return root, factory.machine_of(10)

### Call 12

Command:
    sed -n 3296,3420p tests/test_machine.py
Exit: 0
Output:
    def test_a_fallback_mid_wait_is_announced_once(tmp_path, monkeypatch, capsys) -> None:
        """411: a step that falls back to its fixed weight while it waits says so once, with its new
        slot count, on the channel its first wait line went to."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        _seed(root, "gate", "normal", 2.0)
        _readings(monkeypatch, 1.0, 9.5, None, 1.0)
        with (
            factory.machine_slots(root, machine, "001-other", "agent"),
            factory.machine_slots(root, machine, "008-x", "gate"),
        ):
            pass
        err = capsys.readouterr().err
        said = [ln for ln in err.splitlines() if "fixed weight" in ln]
        assert said == ["008-x: no CPU reading now, so this step waits on its fixed weight: "
                        "7 gate slots"], err  # fmt: skip


    def test_a_cpu_wait_keeps_the_queue_order(tmp_path, monkeypatch) -> None:
        """366 R9: a step behind the head reads CPU while it could take a free slot, as it reads

### Call 13

Command:
    grep -n "^def _seed\|^def _readings\|^def _common" -A16 tests/test_machine.py | head -60; ls .sdlc/templates 2>/dev/null; ls templates | head -30
Exit: 0
Output:
    3278-        read.append(value)
    3279-        if isinstance(value, Exception):
    3280-            raise value
    3281-        if isinstance(value, int | float):
    3282-            return {"load": float(value), "stalled": False}
    3283-        return value
    3284-
    3285-    monkeypatch.setattr(factory, "cpu_reading", reading)
    3286-    return read
    changelog.md
    checks.md
    direction.md
    findings.md
    inbox.md
    intent.md
    issue.md
    notes.md
    plan.md
    retro.md
    spec.md

### Call 14

Command:
    cat templates/plan.md; ls .sdlc/work/476-nested-check-never-waits-on-its-gate/runs
Exit: 0
Output:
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
    builder.sessions
    machine-use.jsonl
    session-start.jsonl

### Call 15

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_a_nested_check_passes_a_gate_waiting_on_cores
Exit: 1
Output:
            """476: a check inside an agent's session (`strict`) behind a fit gate waiting for cores
            takes the turn and the slots the gate would claim: the gate can't start before it, since the
            session waiting on the check holds cores the gate waits for. A step that isn't nested waits
            behind the same gate, as 370 D1 says."""
            # The 2026-12-19 pool: 10 slots, the agent's command on slot 9, a fit gate of 6 ahead.
            free = set(range(9))
            ahead = {**_tt("f", "gate", 6, False), "cause": "cpu"}
            check = _t("c", "gate", 6)
    >       assert mod.take_plan([ahead, check], "c", free, 10, 1, strict=True) == list(range(6))
    E       AssertionError: assert None == [0, 1, 2, 3, 4, 5]
    E        +  where None = <function take_plan at 0x108820fe0>([{'token': <redacted>, 'change': '00f-x', 'kind': 'gate', 'weight': 6, ...}, {'token': <redacted>, 'change': '00c-x', 'kind': 'gate', 'weight': 6}], 'c', {0, 1, 2, 3, 4, 5, ...},
    E        +    where <function take_plan at 0x108820fe0> = <module 'factory_records_machine' from '<path-to-clone>/.claude/worktrees/476-nested-check-never-waits-on-its-gate/scripts/factory_records.py'>.take_plan
    E        +  and   [0, 1, 2, 3, 4, 5] = list(range(0, 6))
    E        +    where range(0, 6) = range(6)

    tests/test_machine.py:3914: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_nested_check_passes_a_gate_waiting_on_cores[factory]
    FAILED tests/test_machine.py::test_a_nested_check_passes_a_gate_waiting_on_cores[records]
    2 failed in 1.15s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_a_nested_check_passes_a_gate_waiting_on_cores
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.28s

### Call 17

Command:
    grep -n "^SLOT_POLL\|^SLOT_GRACE\|^CPU_POLL\|^MEMORY_POLL" plugins/factory/scripts/factory.py; grep -n "threading.Thread" tests/test_machine.py | head -3; grep -n "def gate_queue_at" -A3 plugins/factory/scripts/factory.py; grep -n "_read_memory" tests/test_machine.py | head -3; grep -n "def _hist" -A8 tests/test_machine.py
Exit: 0
Output:
    509:    factory._read_memory(_common(root))
    3013:def _hist(step: str, level: str, cores: list[float]) -> list[dict]:
    3014-    return [{"step": step, "level": level, "cores": c, "at": "2026-12-14T00:00:00Z"} for c in cores]
    3015-
    3016-
    3017-@pytest.mark.portable
    3018-def test_measured_cores_is_the_ninetieth_percentile_of_recent_rows() -> None:
    3019-    """366 R1: the 90th percentile, by nearest rank, of the last `HISTORY_ROWS` rows of the
    3020-    step and level, each row's cores its `cores` or `cpu / wall`; rows of another step or level,
    3021-    with no wall, or that won't parse are skipped."""
    --
    3118:def _history(root: Path) -> list[dict]:
    3119-    path = _common(root) / factory.MACHINE_HISTORY
    3120-    if not path.is_file():
    3121-        return []
    3122-    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines()]
    3123-
    3124-
    3125-@pytest.mark.parametrize("recorded", [True, False])
    3126-def test_a_measured_block_adds_to_the_machine_history(tmp_path, monkeypatch, recorded) -> None:

### Call 18

Command:
    grep -n "autouse" -A8 tests/test_machine.py tests/conftest.py | head -40
Exit: 0
Output:
    tests/conftest.py:161:@pytest.fixture(scope="session", autouse=True)
    tests/conftest.py-162-def no_memory_reading_beneath():
    tests/conftest.py-163-    """The suite's memory switch, `SDLC_NO_MEMORY_READING=1`, set once a session on a
    tests/conftest.py-164-    `MonkeyPatch` of its own, as `git_identity` sets git's config (458): a test's own
    tests/conftest.py-165-    `monkeypatch.undo()` takes `no_memory_reading`'s stub away, and with it the switch, so a gate
    tests/conftest.py-166-    it runs after would read this machine's memory and wait in `machine_slots()` under pressure.
    tests/conftest.py-167-    Beneath the test's patches, `memory_pressure()` still gives no reading; a `real_memory` test
    tests/conftest.py-168-    still removes it on its own monkeypatch."""
    tests/conftest.py-169-    with pytest.MonkeyPatch.context() as patched:
    --
    tests/conftest.py:197:@pytest.fixture(autouse=True)
    tests/conftest.py-198-def no_machine_hold(monkeypatch) -> None:
    tests/conftest.py-199-    """A test never inherits the weight an agent session holds (355 R7): the factory tells every
    tests/conftest.py-200-    agent it starts `SDLC_MACHINE_HELD`, and a `check` a test runs would count it. A test that
    tests/conftest.py-201-    needs it sets it itself."""
    tests/conftest.py-202-    monkeypatch.delenv("SDLC_MACHINE_HELD", raising=False)
    tests/conftest.py-203-
    tests/conftest.py-204-
    tests/conftest.py-205-@pytest.fixture
    --

### Call 19

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_the_nested_check_deadlock_of_2026_12_19_clears tests/test_machine.py::test_a_nested_check_never_waits_on_cores
Exit: 1
Output:
            root, machine = _fit_pool(tmp_path, monkeypatch)
            _seed(root, "command", "normal", 5.8)
            _seed(root, "check", "normal", 5.0)
            read = _readings(monkeypatch, 4.0)
            with (
                factory.command_hold(root, machine, "470-x"),
                factory.machine_slots(root, machine, "470-x", "gate", held=1, step="check") as (_, w),
            ):
                hold = [h for h in _holds(root) if h["step"] == "check"]
            assert w == 0.0 and hold and hold[0]["admitted"] == "fit", hold
    >       assert len(read) == 2, "one reading as each entered; none for the check's cores"
    E       AssertionError: one reading as each entered; none for the check's cores
    E       assert 3 == 2
    E        +  where 3 = len([4.0, 4.0, 4.0])

    tests/test_machine.py:3980: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_the_nested_check_deadlock_of_2026_12_19_clears
    FAILED tests/test_machine.py::test_a_nested_check_never_waits_on_cores - Asse...
    2 failed in 10.56s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_the_nested_check_deadlock_of_2026_12_19_clears tests/test_machine.py::test_a_nested_check_never_waits_on_cores
Exit: 1
Output:
                        break
                    threading.Event().wait(0.01)
                else:
                    raise AssertionError("the gate never waited on cores")
                check = factory.machine_slots(root, machine, "470-x", "gate", held=1, step="check")
                with check as (slot, waited):
                    assert slot == 0 and waited == 0.0, (slot, waited)
                assert "waited" not in gate, "the gate started while the command still held its cores"
                command_on.clear()
                stack.close()
    >       assert "error" not in gate and gate["waited"] > 0 and gate["command_on"] is False, gate
    E       AssertionError: {'waited': 0.0, 'command_on': False}
    E       assert ('error' not in {'waited': 0.0, 'command_on': False} and 0.0 > 0)

    tests/test_machine.py:3964: AssertionError
    ----------------------------- Captured stderr call -----------------------------
    471-x: waiting for cores (5.8 of 10 in use, this step needs 5.7)
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_the_nested_check_deadlock_of_2026_12_19_clears
    1 failed, 1 passed in 0.60s

### Call 21

Command:
    git stash list >/dev/null; git diff --stat; uv run --group dev pytest -q tests/test_machine.py::test_the_nested_check_deadlock_of_2026_12_19_clears tests/test_machine.py::test_a_nested_check_never_waits_on_cores
Exit: 0
Output:
     plugins/factory/scripts/factory.py |  9 +++--
     scripts/factory_records.py         |  5 ++-
     tests/test_machine.py              | 82 ++++++++++++++++++++++++++++++++++++++
     3 files changed, 90 insertions(+), 6 deletions(-)
    ..                                                                       [100%]
    2 passed in 0.50s

### Call 22

Command:
    ! uv run --group dev pytest -q tests/test_machine.py::test_the_nested_check_deadlock_of_2026_12_19_clears
Exit: 0
Output:
                        if (place, queue[place]["effective"]) != told:
                            told = (place, queue[place]["effective"])
                            waited = time.monotonic() - start
                            line = _place_line(change, place, queue[place], waited, what)
                            print(line, file=sys.stderr, flush=True)
                        if time.monotonic() - start >= limit:
                            charge(None)
                            row(False)
                            bare = what.split(" ", 1)[1] if need == 1 else what
    >                       raise SlotWaitExpired(round(time.monotonic() - start, 1), bare)
    E                       factory_under_test.SlotWaitExpired: no 6 gate slots came free in 0.5s

    plugins/factory/scripts/factory.py:7366: SlotWaitExpired
    ----------------------------- Captured stderr call -----------------------------
    471-x: waiting for cores (5.8 of 10 in use, this step needs 5.7)
    470-x: waiting for 6 gate slots (1 of 10 in use)
    470-x: place 2 in line for 6 gate slots (normal; 0 open changes wait on it; waited 0s)
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_the_nested_check_deadlock_of_2026_12_19_clears
    1 failed in 1.12s

### Call 23

Command:
    grep -rn "waiting for cores\|keeps a free turn\|whole weight fits" --include=*.md . | grep -v "^./.sdlc/work" | head
Exit: 0
Output:
    plugins/factory/MACHINE.md:175:- `NNN-slug: waiting for cores (9.5 of 10 in use, this step needs 2.0)`: cores. Here
    plugins/factory/README.md:396:  keeps its turn. While it waits for cores it keeps a free turn from the steps behind it, so under
    .sdlc/work/inbox.md:27:## [2026-12-19-31] [bug] A gate waiting for cores and a builder's own check wait on each other until both time out
    .sdlc/work/inbox.md:35:SLOT_WAIT, and every other agent command queued behind them waiting for cores, so every change
    .sdlc/work/476-nested-check-never-waits-on-its-gate/intent.md:24:**A gate waiting for cores and a builder's own `factory.py check` wait on each other until both
    .sdlc/work/476-nested-check-never-waits-on-its-gate/intent.md:34:behind them waiting for cores, so every change looked stalled. Stopping 471's gate freed them at
    .sdlc/work/476-nested-check-never-waits-on-its-gate/intent.md:38:environment): a ticket ahead claims slots for it only when its whole weight fits now, because
    .sdlc/work/476-nested-check-never-waits-on-its-gate/intent.md:40:waiting for cores keeps is taken even under `strict`, and a nested check admitted by fit counts
    .sdlc/work/476-nested-check-never-waits-on-its-gate/intent.md:47:- Under `strict`, a fit gate ahead waiting for cores keeps no turn from the nested check: the

### Call 24

Command:
    sed -n 385,405p plugins/factory/README.md; grep -n "inside an agent\|nested\|MACHINE_HELD\|SDLC_MACHINE_HELD" plugins/factory/MACHINE.md plugins/factory/README.md | head
Exit: 0
Output:
      bound it, so two gates whose cores fit together run at once under the default `gate_jobs`; it
      takes the slots past the turns first, as an accept does, and a check inside an agent's session
      keeps its turn. While it waits for cores it keeps a free turn from the steps behind it, so under
      the default `gate_jobs` a gate on its fixed weight never starts ahead of it. With no history, too
      little, no reading (Windows has none) or a reading that fails, even mid-wait, it falls back to
      its fixed weight exactly as before; one that falls back mid-wait says so once, with its new slot
      count, where it said it was waiting. Either way it is told its fixed weight's share in `SDLC_CPUS`, so a check
      given fewer slots never measures itself lighter and lighter. `[machine] slots` stays the bound,
      and the hand gate always takes a gate's fixed weight.
    - **Per-command slots.** Agents hold per command by default: `factory.py agent` starts each
      session with `CLAUDE_CODE_SHELL_PREFIX` naming a wrapper of its own in the git common dir
      (`sdlc-factory-command-run-<key>.sh`), so Claude Code hands every shell command the session runs
    plugins/factory/MACHINE.md:66:   a check run from inside an agent's session, since the agent's slot already covers it.
    plugins/factory/README.md:390:  for them, nor does a check inside an agent's session (its session, or per command the command that runs
    plugins/factory/README.md:395:  takes the slots past the turns first, as an accept does, and a check inside an agent's session
    plugins/factory/README.md:423:  folder, run a nested `claude -p --output-format stream-json --verbose --setting-sources ''
    plugins/factory/README.md:828:the run. `tell` refuses inside an agent's own session (`SDLC_FACTORY_AGENT_SESSION`, which every
    plugins/factory/README.md:854:`instruct` refuses inside an agent's own session, as `tell` does, and never takes your words on
    plugins/factory/README.md:1502:`child_env()`: this one without the loops' markers or an agent's `SDLC_MACHINE_HELD`, and with
    plugins/factory/README.md:1504:runs, which is also told the weight it holds in `SDLC_MACHINE_HELD`; a session's own

### Call 25

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_machine.py tests/test_modules.py tests/test_hand_gate.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 20%]
    ........................................................................ [ 30%]
    ........................................................................ [ 40%]
    ........................................................................ [ 50%]
    ........................................................................ [ 61%]
    ........................................................................ [ 71%]
    ........................................................................ [ 81%]
    ........................................................................ [ 91%]
    ..........................................................               [100%]
    706 passed in 135.49s (0:02:15)

### Call 26

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_machine.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_machine.py
Exit: 0
Output:
    All checks passed!
    3 files already formatted

### Call 27

Command:
    grep -ln "factory.*README\|README.md" tests/*.py | tr '\n' ' '
Exit: 0
Output:
    tests/factory_helpers.py tests/test_acceptance.py tests/test_adoption.py tests/test_archive.py tests/test_autopilot.py tests/test_board.py tests/test_bugs.py tests/test_config_resolution.py tests/test_decision_alternatives.py tests/test_def

### Call 28

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_factory_docs.py tests/test_nothing_local.py tests/test_feature_map.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........................................................                [100%]
    57 passed in 7.12s

