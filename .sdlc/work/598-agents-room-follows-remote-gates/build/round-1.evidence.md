# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c46be65c-b25f-4a2c-acdd-3050190c7196
Task: build

### Call 1

Command:
    ls .sdlc/work/598-agents-room-follows-remote-gates/ && cat .sdlc/work/598-agents-room-follows-remote-gates/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **A fourth cause, `turn`, worded "waiting its turn" (the design notes' first reading).** The notes' own correction withdrew it: the waits were real, because the agents' room was full, not because steps were queued behind the head.
    - **New wait words, `agent slots full` or `gate turn busy` (the intent's fourth question).** `status`'s queue line and the board card already name the ticket's kind beside `slots full`. With the room figures on the machine line, a `slots fu
    - **A `[machine]` key for the room.** The intent adds none unless one is needed, and none is: the room follows `round_remote`, which the host already sets.
    - **Let `land_remote` widen the room too.** A landing's gates aren't checks inside a session; they rank `land`, ahead of every agent command, and a host with `land_remote` but no `round_remote` still runs its round gates here, where the res

    ## Verification

    - `uv run --group dev pytest tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py -q -n auto --dist worksteal`: all pass, including the new tests named in R1–R9.
    - `uv run --group dev pytest -q -m portable`: passes. R1's and R5's pure tests are marked `portable`.
    - `./check.sh`: ruff, the format check, the suite and `claude plugin validate --strict` all pass (R11).
    - The change's `checks.md`, run through `sdlc.py accept` at ship: `## The docs name the wide room` exits 0 (R10).
    - The person's own checks, which spend real runs:
      - During a factory run with remote round gates and several reviewers starting together, `sdlc.py status` shows `agents 6 of 6, small commands <n> of 17` while reviewers' commands run.
      - Each change's `runs/machine-waits.jsonl` afterwards shows no `step: command` row with seconds on the pool while `small commands` was under 17.
      - During a fallback (no `gate.mirror`, so `round_remote` exits 75), a round's local `check` starts once the commands then running end, and its `Waited:` is close to what it was before this change.

    ?? .sdlc/work/598-agents-room-follows-remote-gates/
    13d6dfd6 Close 594-landing-scans-every-pushed-file
    d6f43f69 The landing's leak scan reads every file it would push
    d93f58fc Close 590-retro-reads-the-issue-register

### Call 2

Command:
    grep -n "def slot_range\|def slot_pick\|def take_plan\|def read_ticket\|def step_weight\|GATE_SHARE\|def machine_of\|def read_hold\|def command_kind\|wide" scripts/run_records.py | head -60
Exit: 0
Output:
    3386:GATE_SHARE = (3, 4)
    3390:def read_ticket(text: str) -> dict | None:
    3427:def step_weight(kind: str, slots: int) -> int:
    3429:    pool's `GATE_SHARE`, an agent 1, taken by each command its session runs but a slot-free read
    3435:        weight = max(1, slots * GATE_SHARE[0] // GATE_SHARE[1])
    3452:def slot_range(kind: str, slots: int) -> range:
    3461:def slot_pick(
    3482:def take_plan(
    3583:def read_hold(text: str) -> dict | None:

### Call 3

Command:
    sed -n 3330,3640p scripts/run_records.py
Exit: 0
Output:
        stamp; None when it won't read. And the CPU reading taken with it (449), each None unless
        well-formed, as an older factory's file has none: `load`, a finite number of 0 or more, as
        `read_hold()` checks `cores`; `cores`, a whole number of 1 or more; `stalled`, a bool. And
        memory wanted and has (464 R4), each None unless well formed, as an older factory's file has
        none: `mem_wanted`, a whole number of 0 or more; `mem_has`, of 1 or more; `mem_parts`, an
        object of which only `MEMORY_PARTS` are kept, each a whole number of 0 or more; and
        `mem_critical`, a bool. And whose memory it is (468 R14), each None unless well formed:
        `mem_own`, a whole number of 0 or more; `mem_outside`, `{name, bytes}`, its name a non-empty
        string once its C0 and C1 control characters are dropped, cut to `PROCESS_NAME_CUT`, its
        bytes a whole number of 0 or more."""
        try:
            data = json.loads(text)
        except ValueError:
            return None
        if not isinstance(data, dict) or _run_time(data.get("at")) is None:
            return None
        pressure, load, cores, stalled = (data.get(k) for k in ("pressure", "load", "cores", "stalled"))
        if isinstance(load, bool) or not isinstance(load, int | float) or not 0 <= load < 1e9:
            load = None
        wanted, has, parts, critical = (

### Call 4

Command:
    wc -l plugins/factory/scripts/machine_pool.py && grep -n "^def \|slot_pick\|take_plan\|slot_range\|machine_of\|_take_ticket\|_use_text\|_round_remote\|command_kind\|\"turn\"" plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
    755:def _reserved_cores(where: Path, slots: int) -> float | None:
    783:def _waiting_cores(where: Path, ahead: list[dict]) -> float:
    803:def usable_cores() -> int:
    813:def machine_share(weight: int, slots: int) -> int:
    819:def held_weight() -> int:
    826:def _row_cores(row: object) -> float | None:
    844:def measured_cores(rows: list, step: str, level: str, size: str | None = None) -> float | None:
    868:def fit_weight(cores: float, slots: int, fixed: int) -> int:
    871:    `slot_range()`'s room for a check inside an agent still holds."""
    876:def pressure_of(system: str, text: str) -> bool | None:
    907:def memory_pressure() -> bool | None:
    948:def figures_of(system: str, *texts: str) -> dict | None:
    1004:def memory_figures() -> dict | None:
    1047:def processes_of(text: str) -> list[dict] | None:
    1067:def memory_split(processes: list[dict], roots: set[int]) -> dict:
    1089:def outside_pressure(reading: dict | None) -> bool:
    1106:def process_list() -> list[dict] | None:
    1124:def _factory_roots(where: Path) -> set[int]:
    1150:def cpu_of(text: str) -> bool | None:
    1163:def cpu_reading() -> dict | None:

### Call 5

Command:
    grep -n "def _round_remote\|def machine_of\|def _machine\b\|def _machine(\|def command_kind\|def cmd_command_run\|def _base_command" plugins/factory/scripts/*.py scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:1700:def _base_command(root: Path, base: str, key: str) -> str | None:
    plugins/factory/scripts/factory.py:1718:def _round_remote(root: Path) -> bool:
    plugins/factory/scripts/factory.py:10199:def command_kind(script: str, remote: bool = False) -> str:
    plugins/factory/scripts/factory.py:10238:def cmd_command_run(
    plugins/factory/scripts/machine_pool.py:79:def _machine(root: Path) -> tuple[dict, list[str]]:
    plugins/factory/scripts/machine_pool.py:103:def machine_of(slots: int) -> dict:

### Call 6

Command:
    sed -n 1,160p plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
            where / factory.run_records.TICKET_LOCK.format(token), os.O_RDWR | os.O_CREAT, 0o644
        )
        try:
            factory._try_lock(fd)
            ticket = {"change": change, "level": level, "dependents": dependents,
                      "pid": os.getpid(), "since": time.time(), "kind": kind,
                      "weight": weight, "turn": turn}  # fmt: skip
            factory._write_atomic(
                where / factory.run_records.TICKET_NAME.format(token), json.dumps(ticket)
            )
        except BaseException:
            os.close(fd)
            (where / factory.run_records.TICKET_LOCK.format(token)).unlink(missing_ok=True)
            raise
        return token, fd


    def _drop_ticket(where: Path, token: <redacted>, fd: int | None) -> None:
        """Take a ticket out of line: its content first, then its lock let go and its file removed.
        `fd` None for a dead ticket's, whose lock the caller holds no descriptor of."""

### Call 7

Command:
    sed -n 1690,1740p plugins/factory/scripts/factory.py && sed -n 10190,10340p plugins/factory/scripts/factory.py
Exit: 0
Output:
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


    # A reviewer's first line saying what couldn't run for the machine's room (419 R15): no verdict,

### Call 8

Command:
    grep -n "def command_hold\|_machine(\|machine_of(" plugins/factory/scripts/*.py scripts/*.py | head -30
Exit: 0
Output:
    plugins/factory/scripts/factory.py:346:    # The machine's budget (355), the base branch's alone (`_machine()`): `slots`, the pool every
    plugins/factory/scripts/factory.py:1041:    cfg["machine"], machine_warnings = machine_pool._machine(root)
    plugins/factory/scripts/factory.py:10063:def command_hold(
    plugins/factory/scripts/machine_pool.py:7:the step ends (`_machine()`, `machine_slots()`).
    plugins/factory/scripts/machine_pool.py:79:def _machine(root: Path) -> tuple[dict, list[str]]:
    plugins/factory/scripts/machine_pool.py:80:    """The machine's budget as the base branch holds it (355 R1, 475 R1): `machine_of()` its
    plugins/factory/scripts/machine_pool.py:100:    return machine_of(slots or usable_cores()), warnings
    plugins/factory/scripts/machine_pool.py:103:def machine_of(slots: int) -> dict:
    plugins/factory/scripts/machine_pool.py:499:    held (`k`) and how many seconds the wait took (0.0 for none). `machine` is `_machine()`'s;
    scripts/retro.py:1880:def _machine_of(rec: dict | None) -> dict:
    scripts/retro.py:1888:    cls = _machine_of(rec).get("class")
    scripts/retro.py:1894:    cores = _machine_of(rec).get("cores")
    scripts/retro.py:1907:            m = _machine_of(rec)
    scripts/sdlc.py:4716:# (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `_try_lock()`, `_machine()`,
    scripts/sdlc.py:4858:    `machine_pool.py`'s `_machine()` reads it (355 R14): `slots`, `[machine] slots` else the usable

### Call 9

Command:
    sed -n 10063,10130p plugins/factory/scripts/factory.py; grep -n "machine_of\|\"machine\"\]\|\[\"machine\"\] =\|machine=" plugins/factory/scripts/*.py tests/*.py | head -60
Exit: 0
Output:
    tests/test_factory_park.py:564:    with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME) as (
    tests/test_factory_park.py:592:        root, factory.machine_pool.machine_of(1), "009-other"
    tests/test_factory_park.py:608:        factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME),
    tests/test_factory_park.py:625:        root, factory.machine_pool.machine_of(1), "009-other"
    tests/test_gate_queue.py:195:one = factory.machine_pool.machine_of(1)
    tests/test_gate_queue.py:210:one = factory.machine_pool.machine_of(1)
    tests/test_gate_queue.py:302:            factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME),
    tests/test_gate_queue.py:313:        factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME),
    tests/test_gate_queue.py:324:        factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME),
    tests/test_gate_queue.py:444:    with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME) as (
    tests/test_gate_queue.py:458:        root, factory.machine_pool.machine_of(1), NAME, "gate", "land"
    tests/test_gate_queue.py:481:                root, factory.machine_pool.machine_of(1), NAME, "gate", "land"
    tests/test_gate_queue.py:502:    with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME) as (
    tests/test_gate_queue.py:510:        with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(2), NAME) as (
    tests/test_gate_queue.py:542:        with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(2), NAME) as (
    tests/test_gate_queue.py:571:            factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME),
    tests/test_gate_queue.py:581:                factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME),
    tests/test_gate_queue.py:610:            root, factory.machine_pool.machine_of(1), NAME
    tests/test_gate_queue.py:837:            with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME):
    tests/test_gate_queue.py:871:        root, factory.machine_pool.machine_of(1), NAME, step="gate", record=folder

### Call 10

Command:
    sed -n 405,740p plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
                yield taken[0], waited
                ended = True
            finally:
                _use_end(record, measured, used, where, size, ended and _ran(done), done)
                if hold_token is not None:
                    records = factory.run_records
                    _drop_pair(where / records.HOLD_NAME.format(hold_token),
                               where / records.HOLD_LOCK.format(hold_token), hold_fd)  # fmt: skip
                for k in taken:
                    factory._unlock(fds[k])
        finally:
            if token is not None:
                _drop_ticket(where, token, ticket_fd)
            for fd in fds:
                os.close(fd)


    def _read_cpu() -> dict | None:
        """`cpu_reading()`, with a stand-in's or a failing reading's answer checked: a dict with a
        finite number `load` and a bool `stalled`, else None (366 R3, R5, R8)."""

### Call 11

Command:
    grep -n "def _machine_at\|def machine_use\|Machine: \|def _config_at\|slots by measured fit" scripts/sdlc.py scripts/closing.py scripts/board.py scripts/board.html; ls tests | grep -i "machine\|hand_gate\|gate_queue\|board"
Exit: 0
Output:
    scripts/sdlc.py:782:def _config_at(home: Path, ref: str) -> dict | None:
    scripts/sdlc.py:4856:def _machine_at(home: Path, trunk: str) -> dict:
    scripts/sdlc.py:5248:def machine_use(home: Path, trunk: str | None = None) -> dict:
    scripts/sdlc.py:16316:            f"\n■ Machine: {m['used']} of {m['slots']} slots in use ({kinds}); "
    scripts/sdlc.py:16317:            f"slots by measured fit {by['fit']}, by fixed weight {by['weight']}{cpu}"
    scripts/board.html:1529:        title: by ? `slots by measured fit ${by.fit}, by fixed weight ${by.weight}` : null }, cells),
    test_board_browser.py
    test_board.py
    test_gate_queue.py
    test_hand_gate.py
    test_machine.py

### Call 12

Command:
    sed -n 775,815p scripts/sdlc.py; sed -n 4850,4890p scripts/sdlc.py; sed -n 5240,5340p scripts/sdlc.py; sed -n 16290,16330p scripts/sdlc.py
Exit: 0
Output:
                cpu += f" · mem {wanted / has:.1f}× ({_gb(wanted)} GB of {_gb(has, True)}{note})"
            # The culprit's line too is dated by it, so an old one never reads as current (468).
            if (cpu or culprit) and (taken := run_records._run_time(r.get("at"))):
                cpu += f" · {_ago(time.time() - taken.timestamp())} ago"
            print(
                f"\n■ Machine: {m['used']} of {m['slots']} slots in use ({kinds}); "
                f"slots by measured fit {by['fit']}, by fixed weight {by['weight']}{cpu}"
                if m["used"]
                else f"\n■ Machine{cpu}"
            )
            if culprit:
                print(f"    {culprit}")
            if m.get("rules"):
                print(f"    ⚠  {m['rules']}")

        # Left out where releasing isn't set up and nothing has landed: most repos, most of the time.
        rel = a.get("release")
        shims = rel.get("deprecations", {}) if rel else {}
        said = a.get("release_said")
        if rel and (rel["changes"] or not rel["configure"] or any(shims.values()) or said):

### Call 13

Command:
    grep -n "round_remote\|round_check" scripts/sdlc.py | head -20; grep -n "^def _base(" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
    278:        # `round_check` run somewhere else, tried first where `round_check` would run: told the
    279:        # same, holding one agent slot; its exit 75 (it couldn't run) runs `round_check` here, on
    281:        "round_remote": None,
    289:        # What `round_check` leaves out of `check` on the same tree and `SDLC_CHANGED`: a landing
    1573:def _base(root: Path) -> str | None:
    1574-    """The branch a change lands on: `[git] base` in the main checkout's `.sdlc/config.toml`
    1575-    (`main_checkout()`), never a change's worktree's, which would let a change pick whose policy
    1576-    governs it (367); else `main` when it exists. None when neither is a branch here."""
    1577-    return _base_tip(root)[0]
    1578-
    1579-
    1580-def _base_tip(root: Path) -> tuple[str | None, str | None]:
    1581-    """`_base()`'s branch and its tip's commit id, which the same `rev-parse --verify` prints
    1582-    (388 R5); `(None, None)` when there is no base branch."""
    1583-    try:
    1584-        data = tomllib.loads((main_checkout(root) / SDLC_CONFIG).read_text(encoding="utf-8"))
    1585-    except (OSError, tomllib.TOMLDecodeError):
    1586-        data = {}
    1587-    git = data.get("git")
    1588-    named = git.get("base") if isinstance(git, dict) else None

### Call 14

Command:
    grep -n "_machine_at\|def test_" tests/test_hand_gate.py | head -60
Exit: 0
Output:
    990:def test_a_hand_gate_on_a_factory_run_is_counted_in_no_factory_figure(repo, capsys) -> None:
    1006:def test_the_factorys_hand_build_is_sdlcs(repo) -> None:
    1031:def test_the_factorys_hand_digests_are_sdlcs_word_for_word(name: str) -> None:
    1041:def test_a_path_no_line_can_hold_is_hashed_by_its_bytes(tmp_path: Path, mod) -> None:
    1054:def test_a_failed_hash_object_falls_back_to_the_bytes(tmp_path: Path, monkeypatch, mod) -> None:
    1078:def test_the_hand_gate_vouches_for_its_record(repo, capsys) -> None:
    1090:def test_the_hand_gate_refuses_an_unvouched_record(repo, capsys, tmp_path) -> None:
    1105:def test_a_hand_written_hand_gate_clears_nothing(repo, capsys) -> None:
    1125:def test_a_hand_gate_record_forged_while_it_ran_is_never_appended_to(repo, capsys, tmp_path):
    1151:def test_the_hand_gate_gives_its_check_the_share(repo, capsys, monkeypatch, tmp_path, factory_on):
    1168:def test_the_share_copies_are_the_factorys(monkeypatch) -> None:
    1205:def test_a_hand_gate_waits_while_memory_is_short(repo, capsys, monkeypatch, tmp_path, factory_on):
    1229:def test_a_hand_gate_past_its_memory_wait_refuses(repo, capsys, monkeypatch, tmp_path) -> None:
    1250:def test_the_memory_copies_are_the_factorys() -> None:
    1275:def test_the_hand_gates_reading_follows_the_suites_switch(monkeypatch) -> None:
    1320:def test_the_hand_gate_waits_its_turn(repo, tmp_path) -> None:
    1366:def test_the_hand_gate_counts_its_dependents(repo) -> None:
    1387:def test_the_hand_gate_honours_the_urgent_file(repo) -> None:
    1418:def test_the_hand_gate_takes_its_ticket_away_on_every_way_out(repo, tmp_path, monkeypatch):
    1438:def test_the_hand_gates_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait(

### Call 15

Command:
    sed -n 1,112p tests/test_hand_gate.py | head -112; sed -n 720,860p tests/test_hand_gate.py
Exit: 0
Output:
            assert "gate_jobs" not in ours, text
            seen.append((ours["slots"], ours["gate_weight"]))
        assert seen == [*[(12, 9)] * 9, (4, 3), (20, 15), *[(12, 9)] * 5]  # fmt: skip


    def test_the_park_deadline_is_read_as_the_factory_does(repo) -> None:
        """229: `[park] deadline` from the base branch, never the checkout, a value the factory
        refuses giving 60, so `needs_of()` cuts a park where `verdicts` does."""
        seen = []
        for text in [None, "[park]\ndeadline = 10\n", "[park]\ndeadline = 0\n",
                     "[park]\ndeadline = 1441\n", '[park]\ndeadline = "5"\n',
                     "[park]\ndeadline = true\n", "[park]\nexit = 75\n", "park = 3\n",
                     "[park\n"]:  # fmt: skip
            (repo / ".sdlc" / "factory.toml").unlink(missing_ok=True)
            _on_main(repo, text)
            _write(repo / ".sdlc" / "factory.toml", "[park]\ndeadline = 900\n")
            ours = sdlc._park_deadline_at(repo, "main")
            assert ours == factory.parking._park(repo)[0]["deadline"], text
            seen.append(ours)
        assert seen == [60, 10, 60, 60, 60, 60, 60, 60, 60]

### Call 16

Command:
    grep -n "def _on_main\|def _factory_on\|def _common" -A16 tests/test_hand_gate.py | head -60
Exit: 0
Output:
    668-    _git(root, "checkout", "-q", NAME)
    669-
    670-
    671:def _common(root: Path) -> Path:
    672-    return Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    673-
    674-
    675-def _hold(script: str, *args: str) -> subprocess.Popen:
    676-    child = subprocess.Popen(
    677-        [sys.executable, "-c", script, *args], stdout=subprocess.PIPE, encoding="utf-8"
    678-    )
    679-    assert child.stdout.readline().strip() == "held 0"
    680-    return child
    681-
    682-
    683-def _stamp_check(root: Path, log: Path) -> None:
    684-    """A check that writes when it started, as a float, to `log`."""
    685-    py = Path(sys.executable).as_posix()
    686-    stamp = f"import time, pathlib; pathlib.Path(r'{log.as_posix()}').write_text(repr(time.time()))"
    687-    _base_check(root, f'"{py}" -c "{stamp}"')

### Call 17

Command:
    grep -rn "def test_the_slot_ranges_keep_room_for_a_check\|def test_agents_never_fill_the_room_a_check_needs\|def test_status_says_how_each_held_step_was_admitted\|def test_the_board_counts_holds_by_admission\|def test_the_machine_doc_quotes_what_the_code_prints\|read_ticket(" tests/ | head -30
Exit: 0
Output:
    tests/test_gate_queue.py:166:    assert (records.read_ticket(text) is not None) is reads
    tests/test_gate_queue.py:182:    assert records.read_ticket(text)["turn"] is turn
    tests/test_gate_queue.py:286:        ticket = factory.run_records.read_ticket(path.read_text(encoding="utf-8"))
    tests/test_gate_queue.py:782:        assert records.read_ticket(json.dumps({**TICKET, "cause": cause}))["cause"] == cause
    tests/test_gate_queue.py:783:    assert records.read_ticket(json.dumps(TICKET))["cause"] is None
    tests/test_gate_queue.py:785:        found = records.read_ticket(json.dumps({**TICKET, "cause": odd}))
    tests/test_gate_queue.py:1000:def test_the_board_counts_holds_by_admission(tmp_path) -> None:
    tests/test_gate_queue.py:1018:def test_status_says_how_each_held_step_was_admitted(tmp_path, capsys, monkeypatch) -> None:
    tests/test_gate_queue.py:1034:def test_the_machine_doc_quotes_what_the_code_prints(tmp_path, capsys, monkeypatch) -> None:
    tests/test_machine.py:226:    assert RECORDS.read_ticket(OLD_TICKET) == {
    tests/test_machine.py:231:    assert (RECORDS.read_ticket(new)["kind"], RECORDS.read_ticket(new)["weight"]) == ("agent", 2)
    tests/test_machine.py:242:    assert RECORDS.read_ticket(OLD_TICKET[:-1] + f", {extra}}}") is None
    tests/test_machine.py:326:def test_the_slot_ranges_keep_room_for_a_check(slots) -> None:
    tests/test_machine.py:430:def test_agents_never_fill_the_room_a_check_needs(tmp_path, monkeypatch, slots) -> None:
    tests/test_hand_gate.py:1335:        ticket = sdlc.run_records.read_ticket(path.read_text(encoding="utf-8"))
    tests/test_hand_gate.py:1601:    through `factory.run_records.read_ticket()` with that cause, every other field kept."""
    tests/test_hand_gate.py:1637:            assert factory.run_records.read_ticket(text)["cause"] == cause

### Call 18

Command:
    sed -n 1,120p tests/test_machine.py
Exit: 0
Output:
        cfg, _ = factory.load_config(root)
        assert cfg["machine"] == {"slots": 12, "gate_weight": 9}, base
        assert "gate_jobs" not in cfg, "the factory reads no top-level gate_jobs"
        code, out = _run(capsys, factory.cmd_start, root, "008", "build")
        assert "gate_jobs" not in out and "gate_jobs" not in out["machine"], out


    REMOVED = "gate_jobs is no longer read"


    def _removed(root: Path) -> list[str]:
        warnings = factory.load_config(root)[1]
        assert not [w for w in warnings if w == "unknown key gate_jobs"], warnings
        return [w for w in warnings if "gate_jobs" in w]


    def test_a_removed_gate_jobs_is_named_once(tmp_path, monkeypatch) -> None:
        """475 R3: a `gate_jobs` the base branch still sets gives one warning naming the base
        branch's file and the line as written, `[machine] slots`, and to remove the line; one only
        this checkout sets gives the same one warning, naming this checkout's file; both, one; unset,

### Call 19

Command:
    sed -n 215,250p tests/test_machine.py; sed -n 318,560p tests/test_machine.py
Exit: 0
Output:
        machine = factory.machine_pool.machine_of(4)
        if pressure:
            with (
                pytest.raises(factory.MemoryWaitExpired),
                factory.machine_pool.machine_slots(root, machine, "008-x"),
            ):
                raise AssertionError("it ran under memory pressure")
        else:
            with factory.machine_pool.machine_slots(root, machine, "008-x") as (_, waited):
                assert waited == 0.0, "the ratio held a step"
        assert _kept(root)["mem_wanted"] == _figures(ratio)["wanted"], "the figures were read"


    def test_a_gate_with_no_turn_free_never_reads_memory(tmp_path, monkeypatch, capsys) -> None:
        """R10: a second gate, while the first holds the only turn, finds slots free that it can't
        take; it waits on the slot and gives up on it (`SlotWaitExpired`), never reading memory."""
        root = _repo(tmp_path)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
        machine = factory.machine_pool.machine_of(10)

### Call 20

Command:
    sed -n 150,200p tests/test_gate_queue.py; sed -n 960,1100p tests/test_gate_queue.py
Exit: 0
Output:
    def _span(tree, cls: str) -> dict:
        """The one span of `tree` whose class starts `cls`."""
        [found] = [n for n in _nodes(tree, "span") if n["attrs"].get("class", "").startswith(cls)]
        return found


    @needs_node
    def test_the_machine_doc_quotes_the_strip_as_the_board_builds_it() -> None:
        """443, 455 R30, 464 R11: each piece of the board's Machine strip that
        `plugins/factory/MACHINE.md` quotes is the text the page builds, rendered from its cards
        section under node on the doc's own numbers (a pool of 10, 8 used, gate 7), never fragments of
        its source (502 R9)."""
        page = " ".join((ROOT / "plugins" / "factory" / "MACHINE.md").read_text("utf-8").split())
        reading = MACHINE["reading"]
        states = {
            "loaded": {**reading, "load": 11.66, "cores": 10, "pressure": True, **MEM},
            "binds": {**reading, **_cpu(0.5), **MEM},
            "busy": {**reading, "load": 42.7, "cores": 10},
            "none": dict(reading),
        }

### Call 21

Command:
    grep -n "function machineLine" scripts/board.html; sed -n "$(grep -n 'function machineLine' scripts/board.html | cut -d: -f1),+75p" scripts/board.html
Exit: 0
Output:
    function gateQueue(q, m, now) {
      const waiting = q || [];
      if (!m && !waiting.length) return null;
      const rows = waiting.map((g, i) => h("li", { class: "row",
        title: `${plural(g.weight, "slot")} · ${g.level} · ${plural(g.dependents, "change")} waiting on it · ${g.change}` },
        h("span", { class: "place" }, `${i + 1}.`), " ", h("span", { class: "num" }, changeNumber(g.change)), " ",
        h("strong", {}, `${g.kind}`), " · ",
        h("span", { class: "why" }, CAUSE_WORDS[g.cause] || CAUSE_WORDS.unknown), " · ",
        h("span", { class: "waited" }, `waited ${dur(g.waited)}`)));
      return h("div", { class: "strip" }, machineLine(m, now),
        h("div", { class: "m-part" },
          h("h2", { class: "m-head", title: "the order a freed slot goes to: landings, then urgent, then the most waited on" },
            `Gate queue · ${waiting.length}`),
          rows.length ? h("ol", { class: "rows" }, rows) : h("div", { class: "empty" }, "no step waits for a slot")));
    }

    // Why a change waits on others, in plain words (455 R32): a hold whose yes approved the run starts
    // when they land, any other hold asks then, and a change kept only by its `depends_on:` lands after.
    function waitWords(c) {
      if (!(c.held && c.held.length)) return "lands after";

### Call 22

Command:
    grep -n "_machine_line\|by_kind\|MACHINE = \|legend" tests/test_board.py tests/test_board_browser.py tests/test_gate_queue.py | head -50
Exit: 0
Output:
    tests/test_board.py:5694:    assert got["by_kind"] == {"gate": 7, "agent": 1}, got
    tests/test_board.py:5697:    nothing = {"used": 0, "by_kind": {}, "by_admission": {"fit": 0, "weight": 0}}
    tests/test_board.py:5729:    assert used["used"] == 1 and used["by_kind"] == {"agent": 1}, used
    tests/test_board.py:5784:def test_the_machine_lines_are_built_as_text() -> None:
    tests/test_board.py:5789:    `test_the_strip_draws_its_meter_legend_and_queue`."""
    tests/test_board.py:5804:def _machine_line(machine: dict, now: float) -> str:
    tests/test_board.py:5833:    # 455 R4: the heading line says the cpu reading, then the memory figure, then the legend;
    tests/test_board.py:5836:    assert _machine_line(st["machine"], served) == f"Machine{said}mem –agent 1"
    tests/test_board.py:6235:MACHINE = {"slots": 10, "used": 8, "by_kind": {"gate": 7, "agent": 1},
    tests/test_board.py:6467:def test_the_strip_draws_its_meter_legend_and_queue() -> None:
    tests/test_board.py:6469:    title; a legend of the kinds holding slots; each queued step one line by change number."""
    tests/test_board.py:6472:        "slots": 0, "used": 0, "by_kind": {}, "by_admission": {"fit": 0, "weight": 0},
    tests/test_board.py:6483:    legend = [(n["attrs"]["class"], _text(n)) for n in _nodes(got[0], "li")]
    tests/test_board.py:6484:    assert legend == [("k-gate", "gate 7"), ("k-agent", "agent 1")], legend
    tests/test_board.py:6485:    assert not _nodes(got[2], "ul"), "no legend with no holds"
    tests/test_board.py:6486:    # The legend follows the gauge, beside it in the part, never inside it.
    tests/test_board.py:7993:def test_machine_line_names_the_culprit() -> None:
    tests/test_gate_queue.py:941:        assert sdlc.machine_use(root)["by_kind"] == {"agent": 1}
    tests/test_gate_queue.py:942:    assert sdlc.machine_use(root)["by_kind"] == {}
    tests/test_gate_queue.py:1264:def test_status_prints_no_machine_line_with_nothing_held(tmp_path, capsys, monkeypatch) -> None:

### Call 23

Command:
    grep -rn "\"gate_weight\"" tests/ plugins/factory/scripts/ scripts/ | grep -v "^tests/.*\[\"gate_weight\"\]" | head -30
Exit: 0
Output:
    tests/test_machine.py:102:    assert cfg["machine"] == {"slots": 12, "gate_weight": 9}, base
    tests/test_machine.py:189:    assert factory.machine_pool.machine_of(12) == {"slots": 12, "gate_weight": 9}
    tests/test_hand_gate.py:615:HAND_ONE = {"slots": 1, "gate_weight": 1}
    tests/test_hand_gate.py:616:HAND_TWO = {"slots": 2, "gate_weight": 1}
    tests/test_hand_gate.py:638:one = {"slots": 1, "gate_weight": 1}
    tests/test_hand_gate.py:1298:    one = {"slots": 1, "gate_weight": 1}
    tests/test_hand_gate.py:1472:    machine = {"slots": 10, "gate_weight": 7}
    tests/test_hand_gate.py:1519:HAND_FOUR = {"slots": 4, "gate_weight": 3}
    tests/test_factory_gate.py:1814:one = {"slots": 1, "gate_weight": 1}
    tests/test_factory_loop.py:71:        "machine": {"slots": 8, "gate_weight": 6},
    plugins/factory/scripts/machine_pool.py:107:    return {"slots": slots, "gate_weight": factory.run_records.step_weight("gate", slots)}
    plugins/factory/scripts/factory.py:7272:    cpus = machine_pool.machine_share(machine["gate_weight"], machine["slots"])
    plugins/factory/scripts/factory.py:7613:    cpus = machine_pool.machine_share(machine["gate_weight"], machine["slots"])
    plugins/factory/scripts/factory.py:14382:    cpus = machine_pool.machine_share(machine["gate_weight"], machine["slots"])
    scripts/sdlc.py:4873:    return {"slots": slots, "gate_weight": weight}
    scripts/sdlc.py:5413:    slots, need = machine["slots"], machine["gate_weight"]
    scripts/sdlc.py:6079:        cpus = machine_share(machine["gate_weight"], machine["slots"])
    scripts/sdlc.py:6114:        slots, need = machine["slots"], machine["gate_weight"]

### Call 24

Command:
    grep -n "memory_pressure\|cpu_reading\|_short_of_memory\|SLOT_GRACE\|def _common\|def _until" tests/conftest.py tests/factory_helpers.py tests/test_machine.py | head -20; grep -n "def _try_lock" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
    tests/test_machine.py:1254:def test_a_memory_reading_carries_the_cpu_reading_it_entered_on(
    tests/test_machine.py:1261:    monkeypatch.setattr(factory.machine_pool, "memory_pressure", lambda: False)
    tests/test_machine.py:1272:def test_a_memory_reading_carries_the_cpu_reading_a_wait_decided_on(tmp_path, monkeypatch) -> None:
    tests/test_machine.py:1276:    monkeypatch.setattr(factory.machine_pool, "memory_pressure", lambda: False)
    tests/test_machine.py:1289:def test_a_memory_reading_with_no_cpu_reading_holds_no_cpu_figures(
    tests/test_machine.py:1296:    monkeypatch.setattr(factory.machine_pool, "memory_pressure", lambda: False)
    tests/test_machine.py:1646:    assert factory.machine_pool.memory_pressure() is None, "the memory stub outlived the first half"
    6722:def _try_lock(fd: int, forget: bool = True) -> bool:
    6723-    """Take an exclusive lock on `fd` without waiting: True when taken, False when another holds
    6724-    it. Each platform's module is imported here only, never at the top: neither exists on both.
    6725-    A lock taken empties the memo (`_git_forget()`, 385 R3): another process may have moved a
    6726-    ref while this one waited for it. Not with `forget` false, for a probe alone that lets the
    6727-    lock go at once, reading nothing under it (`landing.train_running()`)."""
    6728-    if os.name == "nt":
    6729-        import errno
    6730-        import msvcrt
    6731-
    6732-        os.lseek(fd, 0, os.SEEK_SET)
    6733-        try:
    6734-            msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)

### Call 25

Command:
    grep -n "threading.Thread\|def _until\|def _queue_len\|gate_queue_at" tests/test_machine.py | head; grep -n "^def \|^RECORDS\|^@" tests/test_machine.py | sed -n 1,400p | awk -F: '$1>560 && $1<760'
Exit: 0
Output:
    3907:    monkeypatch.setattr(factory.machine_pool, "gate_queue_at", queue)
    4294:    turns, real = [], factory.machine_pool.gate_queue_at
    4301:    monkeypatch.setattr(factory.machine_pool, "gate_queue_at", queue)
    4491:    thread = threading.Thread(target=run_gate)
    4499:            queue = factory.machine_pool.gate_queue_at(where)
    575:def _common(root: Path) -> Path:
    586:def _hold_all(stack: ExitStack, root: Path, slots: int) -> None:
    595:def _files(folder: Path) -> dict[str, bytes]:
    603:def _but_the_wait(folder: Path, before: dict[str, bytes]) -> list[dict]:
    615:def _agent_change(tmp_path: Path, monkeypatch, slots: int = 4) -> Path:
    628:def _agent_task(root: Path, monkeypatch, task: str) -> tuple[str, str | None]:
    646:def _spy(records: list, name: str, real):
    656:@pytest.mark.parametrize("task", ["build", "land-review", "mend"])
    657:def test_an_agent_past_the_wait_leaves_the_folder_as_it_was(tmp_path, capsys, monkeypatch, task):
    685:def test_an_agent_past_a_memory_wait_names_the_memory(tmp_path, capsys, monkeypatch) -> None:
    708:def _entry(tmp_path: Path, monkeypatch, which: str, slots: int = 6) -> tuple[Path, list, Path]:
    739:@pytest.mark.parametrize("which", list(ENTRIES))
    740:def test_sessions_outside_a_change_wait_for_their_weight(tmp_path, capsys, monkeypatch, which):
    757:@pytest.mark.parametrize("which", list(ENTRIES))
    758:def test_sessions_outside_a_change_are_told_their_share(tmp_path, capsys, monkeypatch, which):

### Call 26

Command:
    sed -n 4470,4530p tests/test_machine.py; sed -n 575,595p tests/test_machine.py
Exit: 0
Output:
        out = subprocess.run(
            ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=root,
            capture_output=True, encoding="utf-8", check=True,
        )  # fmt: skip
        return Path(out.stdout.strip())


    # ---------------------------------------------------------------- agents (R4, R7, R8, R9, R11)


    def _hold_all(stack: ExitStack, root: Path, slots: int) -> None:
        """Hold every slot of a pool of `slots` from this process, as steps elsewhere would."""
        for k in range(slots):
            fd = os.open(_common(root) / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT)
            stack.callback(os.close, fd)
            assert factory._try_lock(fd)
            stack.callback(factory._unlock, fd)


    def _files(folder: Path) -> dict[str, bytes]:

### Call 27

Command:
    grep -n "^def _change\|^def _on_main\|^def _gate_config" -A28 tests/factory_helpers.py | head -110
Exit: 0
Output:
    315-    _git(root, "checkout", "-q", NAME)
    316-
    317-
    318-def _gate(root, capsys) -> tuple[int, dict]:
    319-    return _run(capsys, factory.cmd_gate, root, "008")
    320-
    321-
    322-def _fixed(root: Path, n: int = 1) -> None:
    323-    """What a fix does to the round's report: added to, so `build_hash()`, over the report and the
    324-    snapshot together, reads the build as a new one."""
    325-    report = root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md"
    326-    report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")
    327-
    328-
    329-# ---------------------------------------------------------------- the step record (088)
    330-
    331-
    332-def _step(root: Path) -> Path:
    333-    return root / ".sdlc" / "work" / NAME / factory.run_records.STEP
    334-

### Call 28

Command:
    grep -n "One machine budget\|Per-command slots\|slots - \|agents' room\|top of the pool\|slots in use" plugins/factory/README.md plugins/factory/MACHINE.md docs/REFERENCE.md | head -40
Exit: 0
Output:
    plugins/factory/README.md:511:- **One machine budget.** New to how parallel changes share the machine? [MACHINE.md](MACHINE.md)
    plugins/factory/README.md:521:  it thinks (*Per-command slots*, below); only where that can't be relied on does the session hold its slot whole. The weights are the plugin's; no key sets one. A gate on its fixed weight holds
    plugins/factory/README.md:579:- **Per-command slots.** Agents hold per command by default: `factory.py agent` starts each
    plugins/factory/README.md:1912:*One machine budget* and `MACHINE.md` say what a person sees of them. Its constants stay in
    plugins/factory/MACHINE.md:5:(the *One machine budget*, *Per-command slots* and *The gate queue* bullets) and in
    plugins/factory/MACHINE.md:23:exact shares are in `step_weight()` and the README's *One machine budget*.
    plugins/factory/MACHINE.md:33:run. The README's *Per-command slots* lists those cases, and says exactly what a slot-free read
    plugins/factory/MACHINE.md:80:the step: README, *One machine budget*. The code is `machine_slots()` in
    plugins/factory/MACHINE.md:166:■ Machine: 1 of 10 slots in use (agent 1); slots by measured fit 1, by fixed weight 0
    plugins/factory/MACHINE.md:167:■ Machine: 1 of 10 slots in use (agent 1); slots by measured fit 1, by fixed weight 0 · cpu 1.2× (11.7 on 10 cores) · mem 1.1× (36.0 GB of 32) · 3m ago
    plugins/factory/MACHINE.md:233:machine's slots. README, *One machine budget*, has the full list. A wait that long usually means
    docs/REFERENCE.md:658:(`plugins/factory/README.md`, *Per-command slots*). A gate run by hand (`sdlc.py gate`) keeps a
    docs/REFERENCE.md:1906:slots, `status` also prints `Machine: <used> of <slots> slots in use (…); slots by measured fit <n>,

### Call 29

Command:
    sed -n 511,600p plugins/factory/README.md; sed -n 1,90p plugins/factory/MACHINE.md; sed -n 150,240p plugins/factory/MACHINE.md; sed -n 1900,1915p docs/REFERENCE.md
Exit: 0
Output:
    ## Tuning

    - **`[machine] slots`** on the base branch is the pool's size, and the one bound. Raising it lets
      more start at once, and each step's `SDLC_CPUS` shrinks to match. Lowering it does the
    `normal` gate, ranked by the open changes waiting on its change and by how long it has waited,
    behind any landing's gate. It prints its place after its waiting line (`NNN-slug: place 2 in line
    for 7 gate slots (normal; 0 open changes wait on it; waited 12s)`), and `/sdlc:status` lists the
    whole line under `Gate queue`, each step's kind and weight with it, and why it waits (`slots
    full`, `memory pressure`, `cores reserved`, or `cause unknown` for a step that doesn't say), while
    any step waits (`plugins/factory/README.md`, *The gate queue*). While any step holds
    slots, `status` also prints `Machine: <used> of <slots> slots in use (…); slots by measured fit <n>,
    by fixed weight <n>`, ending with the last reading's figures, each only when read, then its age:
    `· cpu 1.2× (11.7 on 10 cores) · mem 1.1× (36.0 GB of 32) · 3m ago`, with `, stalled`,
    `, pressure` or `, critical` inside the brackets while the reading says so. While the last reading
    says pressure and names the largest process outside the factory, `status` prints `Machine`, its
    age included, even with no slot held, and under it `memory held by <name>, <x> GB; the factory's
    own steps hold <y> GB`; the board's strip says the same on a line of its own under the meter and
    bar, muted once the reading is stale (`plugins/factory/README.md`, *Parked under memory held
    outside the factory*). The board's Machine
    strip, one row under its header, shows three parts. Machine is one heading line, `Machine cpu

### Call 30

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py::test_the_wide_room_is_every_slot_but_the_turn tests/test_machine.py::test_a_waiting_gate_keeps_small_commands_in_the_agents_room tests/test_gate_queue.py::test_a_ticket_is_wide_only_when_it_says_true 2>&1 | tail -8
Exit: 0
Output:
    FAILED tests/test_machine.py::test_the_wide_room_is_every_slot_but_the_turn[64]
    FAILED tests/test_machine.py::test_a_waiting_gate_keeps_small_commands_in_the_agents_room
    FAILED tests/test_gate_queue.py::test_a_ticket_is_wide_only_when_it_says_true[-False]
    FAILED tests/test_gate_queue.py::test_a_ticket_is_wide_only_when_it_says_true[, "wide": true-True]
    FAILED tests/test_gate_queue.py::test_a_ticket_is_wide_only_when_it_says_true[, "wide": false-False]
    FAILED tests/test_gate_queue.py::test_a_ticket_is_wide_only_when_it_says_true[, "wide": "yes"-False]
    FAILED tests/test_gate_queue.py::test_a_ticket_is_wide_only_when_it_says_true[, "wide": 1-False]
    12 failed in 3.87s

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py")
    s = p.read_text()
    old_rt_doc = """    never takes a ticket out of the queue. `turn`, whether it needs a gate's turn (370 R1), is
        False only for the JSON boolean `false`, so an older writer's ticket and the hand gate's need
        one.\"\"\""""
    new_rt_doc = """    never takes a ticket out of the queue. `turn`, whether it needs a gate's turn (370 R1), is
        False only for the JSON boolean `false`, so an older writer's ticket and the hand gate's need
        one. `wide`, whether it waits in the wide room (598 R4), is True only for the JSON boolean
        `true`, so an older writer's ticket and the hand gate's keep the agents' room.\"\"\""""
    assert old_rt_doc in s
    s = s.replace(old_rt_doc, new_rt_doc)
    old = """        "turn": data.get("turn") is not False,
        }"""
    new = """        "turn": data.get("turn") is not False,
            "wide": data.get("wide") is True,
        }"""
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 32

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py::test_the_wide_room_is_every_slot_but_the_turn tests/test_machine.py::test_a_waiting_gate_keeps_small_commands_in_the_agents_room tests/test_gate_queue.py::test_a_ticket_is_wide_only_when_it_says_true tests/test_machine.py::test_a_ticket_without_a_weight_reads_as_one_gate_slot tests/test_machine.py::test_the_slot_ranges_keep_room_for_a_check 2>&1 | tail -8
Exit: 0
Output:
    E         Left contains 1 more item:
    E         {'wide': False}
    E         Use -v to get more diff

    tests/test_machine.py:226: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_ticket_without_a_weight_reads_as_one_gate_slot
    1 failed, 17 passed in 1.40s

### Call 33

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py::test_a_ticket_without_a_weight_reads_as_one_gate_slot 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 2.38s

### Call 34

Command:
    grep -n "^SLOT_GRACE\|^SLOT_POLL\|^COMMAND_WAIT\|^SLOT_GRACE_POLL" plugins/factory/scripts/factory.py; grep -n "SLOT_GRACE" tests/conftest.py | head
Exit: 0
Output:
    6695:SLOT_POLL = 0.25
    6699:SLOT_GRACE = 0.25
    6700:SLOT_GRACE_POLL = 0.01
    9637:COMMAND_WAIT = 5 * 60

### Call 35

Command:
    grep -n "^def _holds" -A8 tests/test_machine.py; grep -n "^from contextlib" tests/test_machine.py
Exit: 0
Output:
    1365:def _holds(root: Path) -> list[dict]:
    1366-    return [json.loads(p.read_text(encoding="utf-8"))
    1367-            for p in sorted(_common(root).glob(factory.run_records.HOLD_GLOB))]  # fmt: skip
    1368-
    1369-
    1370-def test_a_step_holding_slots_says_so_and_clears_it(tmp_path) -> None:
    1371-    """359 R4: while a step holds its slots it keeps a hold in the git common dir (its change,
    1372-    kind, step, weight, slots and since) whose lock is held; the hold goes however the step
    1373-    ends."""
    17:from contextlib import ExitStack, contextmanager, suppress

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    start = s.index('@pytest.mark.parametrize(\n    ("base", "checkout"),\n    [(None, None)')
    end = s.index('KINDS = ["gate", "accept", "agent", "ui-agent"]')
    new = '''@pytest.mark.parametrize(
        ("base", "checkout"),
        [
            ("", None),
            ('round_remote = "gh workflow run gate"\\n', None),
            ("", f'[commands]\\ncheck = "echo ok"\\n{REMOTE_FIRST}'),
        ],
        ids=["no-keys", "remote-alone", "checkout-alone"],
    )
    def test_a_host_without_a_remote_round_gate_keeps_the_agents_room(
        tmp_path, monkeypatch, base, checkout
    ) -> None:
        """598 R3: where the base branch doesn't name both `round_check` and `round_remote` (neither,
        `round_remote` alone, or both named only in the change's own checkout), a `small` command
        waits once the agents' room is full, as before: a change can't widen its own room."""
        root, machine = _pool_of_18(tmp_path, monkeypatch, base, checkout)
        assert machine["wide"] is False
        with ExitStack() as stack:
            _room_full(stack, root, machine)
            _gives_up(factory.command_hold(root, machine, "040-cmd", wait=0.3, size="small"))
        assert _below(root) == []


    def test_a_check_inside_a_session_starts_once_the_small_commands_end(
        tmp_path, monkeypatch
    ) -> None:
        """598 R6: with the agents' room full of `suite` commands and every other slot but the turn
        held by `small` commands, a check inside a session (`gate`, `held=1`) waits; while it waits a
        new `small` command can't take a freed slot below the room; once the small commands end, the
        check starts."""
        root, machine = _pool_of_18(tmp_path, monkeypatch, REMOTE_FIRST)
        monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
        where = _common(root)
        check: dict = {}

        def run_check() -> None:
            try:
                hold = factory.machine_pool.machine_slots(
                    root, machine, "060-suite", "gate", held=1, step="check", wait=20
                )
                with hold as (slot, waited):
                    check.update(slot=slot, waited=waited)
            except Exception as e:  # the assertions below say what went wrong
                check["error"] = e

        thread = threading.Thread(target=run_check)
        with ExitStack() as suites:
            for n in range(6):
                suites.enter_context(
                    factory.command_hold(root, machine, f"06{n}-suite", wait=0.3, size="suite")
                )
            smalls = [ExitStack() for _ in range(11)]
            try:
                for n, small in enumerate(smalls):
                    slot, _ = small.enter_context(
                        factory.command_hold(root, machine, f"07{n:02}-cmd", wait=0.3, size="small")
                    )
                    assert 0 < slot < 12, slot
                thread.start()
                for _ in range(500):
                    if any(t["change"] == "060-suite" for t in factory.machine_pool.gate_queue_at(where)):
                        break
                    threading.Event().wait(0.01)
                else:
                    raise AssertionError("the check never waited")
                assert "slot" not in check, "the check started beside the small commands"
                # One small command ends: the slot it frees below the room waits for the check,
                # never for a new small command.
                smalls[0].close()
                _gives_up(factory.command_hold(root, machine, "080-cmd", wait=0.3, size="small"))
                assert "slot" not in check, "the check started with a small command still running"
            finally:
                for small in smalls:
                    small.close()
            thread.join(15)
        assert "error" not in check and check.get("slot") == 0, check


    '''
    s = s[:start] + new + s[end:]
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k "wide_room or agents_room or small_commands_end" 2>&1 | tail -12
Exit: 0
Output:
    plugins/factory/scripts/machine_pool.py:704: SlotWaitExpired
    ----------------------------- Captured stderr call -----------------------------
    0700-cmd: waiting for an agent slot (6 of the 6 slots agents may hold in use; 6 of 18 in the pool)
    0700-cmd: place 1 in line for an agent slot (normal; 0 open changes wait on it; waited 0s)
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_only_a_small_command_takes_the_wide_room
    FAILED tests/test_machine.py::test_a_host_without_a_remote_round_gate_keeps_the_agents_room[no-keys]
    FAILED tests/test_machine.py::test_a_host_without_a_remote_round_gate_keeps_the_agents_room[remote-alone]
    FAILED tests/test_machine.py::test_a_host_without_a_remote_round_gate_keeps_the_agents_room[checkout-alone]
    FAILED tests/test_machine.py::test_a_check_inside_a_session_starts_once_the_small_commands_end
    5 failed, 8 passed, 549 deselected in 3.42s

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/machine_pool.py")
    s = p.read_text()
    reps = [
    ("""    return machine_of(slots or usable_cores()), warnings


    def machine_of(slots: int) -> dict:
        \"\"\"The machine's budget a step reads: `slots` and a gate's weight in the pool. The gates'
        turns are one, which no config sets (475), so no key holds them (481).\"\"\"
        slots = max(1, slots)
        return {"slots": slots, "gate_weight": factory.run_records.step_weight("gate", slots)}
    """,
    """    return machine_of(slots or usable_cores(), factory._round_remote(root)), warnings


    def machine_of(slots: int, wide: bool = False) -> dict:
        \"\"\"The machine's budget a step reads: `slots`, a gate's weight in the pool, and `wide`,
        whether an agent's `small` command may take the wide room (598 R7): `_machine()` sets it where
        the base branch's round gates run remotely first (`factory._round_remote()`), never from the
        checkout. The gates' turns are one, which no config sets (475), so no key holds them (481).\"\"\"
        slots = max(1, slots)
        return {
            "slots": slots, "gate_weight": factory.run_records.step_weight("gate", slots),
            "wide": wide,
        }  # fmt: skip
    """),
    ("""    \"\"\"The machine's budget as the base branch holds it (355 R1, 475 R1): `machine_of()` its
        `[machine] slots`, else the usable cores, the gates' turns fixed at one. A change can't give
        its own steps more of the machine. A bad value or key is a warning that leaves the default.\"\"\"""",
    """    \"\"\"The machine's budget as the base branch holds it (355 R1, 475 R1): `machine_of()` its
        `[machine] slots`, else the usable cores, the gates' turns fixed at one, and the wide room
        open where its round gates run remotely first (598 R7). A change can't give its own steps more
        of the machine. A bad value or key is a warning that leaves the default.\"\"\""""),
    ("""    where: Path, change: str, level: str, dependents: int, kind: str = "gate", weight: int = 1,
        turn: bool = True,
    ) -> tuple[str, int]:  # fmt: skip
        \"\"\"Put a ticket in line: its lock taken first, then its content written, so a ticket is never
        readable without a live holder. `turn` False for a gate that needs no turn (370 R1). Returns
        its token and the lock's descriptor.\"\"\"""",
    """    where: Path, change: str, level: str, dependents: int, kind: str = "gate", weight: int = 1,
        turn: bool = True, wide: bool = False,
    ) -> tuple[str, int]:  # fmt: skip
        \"\"\"Put a ticket in line: its lock taken first, then its content written, so a ticket is never
        readable without a live holder. `turn` False for a gate that needs no turn (370 R1); `wide`
        for an agent's `small` command that may take the wide room (598 R2). Returns its token and
        the lock's descriptor.\"\"\""""),
    ("""                  "weight": weight, "turn": turn}  # fmt: skip""",
    """                  "weight": weight, "turn": turn, "wide": wide}  # fmt: skip"""),
    ("""def _use_text(kind: str, free: list[int], slots: int) -> str:
        \"\"\"How full the pool is, for a waiting step of `kind`: an agent's own room told first, since
        its room can be full with the pool half free.\"\"\"
        if kind != "agent":
            return f"{slots - len(free)} of {slots} in use"
        room = factory.run_records.slot_range(kind, slots)
        busy = sum(k not in free for k in room)
        pool = f"{slots - len(free)} of {slots} in the pool"
        return f"{busy} of the {len(room)} slots agents may hold in use; {pool}\"""",
    """def _use_text(kind: str, free: list[int], slots: int, wide: bool = False) -> str:
        \"\"\"How full the pool is, for a waiting step of `kind`: an agent's own room told first, since
        its room can be full with the pool half free; the wide room for one that waits in it (598).\"\"\"
        if kind != "agent":
            return f"{slots - len(free)} of {slots} in use"
        room = factory.run_records.slot_range(kind, slots, wide)
        busy = sum(k not in free for k in room)
        pool = f"{slots - len(free)} of {slots} in the pool"
        who = "small commands" if wide else "agents"
        return f"{busy} of the {len(room)} slots {who} may hold in use; {pool}\""""),
    ("""    wait: float | None = None, size: str | None = None, done: dict | None = None,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip
        \"\"\"Hold a step's weight""",
    """    wait: float | None = None, size: str | None = None, done: dict | None = None,
        wide: bool = False,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip
        \"\"\"Hold a step's weight"""),
    ("""    to the fixed weight, which takes one again (370 R1, R5).\"\"\"
        where = factory._slot_dir(root)""",
    """    to the fixed weight, which takes one again (370 R1, R5).

        With `wide`, an agent's `small` command on a remote-first base branch (`command_hold()`), its
        ticket says so and it may take the wide room while no gate or accept waits (598 R2, R5); no
        other caller passes it, so every hold that may wait on a check inside its session keeps the
        agents' room.\"\"\"
        where = factory._slot_dir(root)"""),
    ("""        token, ticket_fd = _take_ticket(where, change, level, dependents, kind, need, turn)""",
    """        token, ticket_fd = _take_ticket(
                where, change, level, dependents, kind, need, turn, wide
            )"""),
    ("""            mine = factory.run_records.slot_pick(kind, need, set(free), slots, turn=turn)""",
    """            mine = factory.run_records.slot_pick(
                    kind, need, set(free), slots, turn=turn, wide=wide
                )"""),
    ("""                    print(f"{change}: waiting for {what} ({_use_text(kind, free, slots)})",
                              file=sys.stderr, flush=True)  # fmt: skip""",
    """                    use = _use_text(kind, free, slots, wide)
                        print(f"{change}: waiting for {what} ({use})", file=sys.stderr, flush=True)"""),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:80]
        s = s.replace(a, b)
    p.write_text(s)

    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    a = """    Measured by its `size`, `command_kind()`'s, when given (566).\"\"\"
        with machine_pool.machine_slots(
            root, machine, change, "agent", level, step="command", record=record,
            wait=COMMAND_WAIT if wait is None else wait, size=size,
        ) as got:  # fmt: skip"""
    b = """    Measured by its `size`, `command_kind()`'s, when given (566). A `small` one takes the wide
        room where `machine` says `wide`, the base branch's round gates running remotely first: it
        never waits on a check inside its session, so the agents' room needn't bound it (598 R2).\"\"\"
        with machine_pool.machine_slots(
            root, machine, change, "agent", level, step="command", record=record,
            wait=COMMAND_WAIT if wait is None else wait, size=size,
            wide=bool(machine.get("wide")) and size == "small",
        ) as got:  # fmt: skip"""
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k "wide_room or agents_room or small_commands_end or gate_jobs_changes or machine_of" 2>&1 | tail -12
Exit: 0
Output:
    E         Omitting 2 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'wide': False}
    E         Use -v to get more diff

    tests/test_machine.py:102: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_set_gate_jobs_changes_no_budget[None] - ...
    FAILED tests/test_machine.py::test_a_set_gate_jobs_changes_no_budget[gate_jobs = 3\n]
    FAILED tests/test_machine.py::test_a_set_gate_jobs_changes_no_budget[gate_jobs = 0\n]
    FAILED tests/test_machine.py::test_a_set_gate_jobs_changes_no_budget[gate_jobs = "two"\n]
    4 failed, 13 passed, 545 deselected in 7.46s

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    for a, b in [
     ('assert cfg["machine"] == {"slots": 12, "gate_weight": 9}, base', 'assert cfg["machine"] == {"slots": 12, "gate_weight": 9, "wide": False}, base'),
     ('assert factory.machine_pool.machine_of(12) == {"slots": 12, "gate_weight": 9}', 'assert factory.machine_pool.machine_of(12) == {"slots": 12, "gate_weight": 9, "wide": False}'),
    ]:
        assert s.count(a) == 1; s = s.replace(a, b)
    p.write_text(s)
    EOF
    sed -n 185,192p tests/test_machine.py; uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k "gate_jobs_changes or machine_of or budget" 2>&1 | tail -3
Exit: 0
Output:
        for name in ("_use_text", "_take_place", "machine_of"):
            assert (
                "gate_jobs" not in inspect.signature(getattr(factory.machine_pool, name)).parameters
            ), name
        assert factory.machine_pool.machine_of(12) == {"slots": 12, "gate_weight": 9, "wide": False}
        assert list(factory.run_records.gate_turns(12)) == [0] and list(
            factory.run_records.gate_turns(1)
        ) == [0]
    ....                                                                     [100%]
    4 passed, 558 deselected in 1.23s

### Call 39

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_hand_gate.py::test_the_hand_gate_reads_the_machine_as_the_factory_does 2>&1 | tail -6
Exit: 0
Output:
    E             Use -v to get more diff

    tests/test_hand_gate.py:839: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_hand_gate.py::test_the_hand_gate_reads_the_machine_as_the_factory_does
    1 failed in 0.46s

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_hand_gate.py")
    s = p.read_text()
    a = """    ]:  # fmt: skip
            _git(repo, "checkout", "-q", "main")
            text = f'[git]"""
    b = """    ]:  # fmt: skip
            (repo / ".sdlc" / "factory.toml").unlink(missing_ok=True)
            _git(repo, "checkout", "-q", "--", ".sdlc/config.toml")
            _git(repo, "checkout", "-q", "main")
            text = f'[git]"""
    assert s.count(a) == 1; s = s.replace(a, b); p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_hand_gate.py::test_the_hand_gate_reads_the_machine_as_the_factory_does 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Output:
    E           AssertionError: None
    E           assert {'slots': 12,...te_weight': 9} == {'slots': 12,...'wide': False}
    E
    E             Omitting 2 identical items, use -vv to show
    E             Right contains 1 more item:
    E             {'wide': False}
    E             Use -v to get more diff
    1 failed in 0.39s

### Call 41

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_hand_gate.py::test_the_hand_gate_reads_the_machine_as_the_factory_does tests/test_hand_gate.py::test_the_machine_copies_are_the_factorys 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Output:
    2 passed in 2.30s

### Call 42

Command:
    grep -n "^def _status\|^def _run_cards\|^def _nodes\|^def _text\|^needs_node\|^from\|^import" tests/test_gate_queue.py; sed -n "$(grep -n '^def _status' tests/test_gate_queue.py | cut -d: -f1),+14p" tests/test_gate_queue.py
Exit: 0
Output:
    202:import importlib.util, sys, time
    203:from pathlib import Path
    216:import importlib.util, sys, time
    217:from pathlib import Path
    742:def _status(root: Path, capsys, monkeypatch) -> list[str]:
    def _status(root: Path, capsys, monkeypatch) -> list[str]:
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
        capsys.readouterr()
        sdlc.main()
        return capsys.readouterr().out.splitlines()


    def test_status_shows_each_kind_waiting(tmp_path, capsys, monkeypatch) -> None:
        """R15, R9, 355 R15: `status` lists each live ticket in order, with its kind and weight,
        effective level, dependents and wait; no section with none; a dead ticket is left out and
        left in place, and no file is made or removed."""
        root = _change(tmp_path)
        assert not any("Gate queue" in line for line in _status(root, capsys, monkeypatch))
        where = _common(root)

### Call 43

Command:
    sed -n 21,32p tests/test_gate_queue.py
Exit: 0
Output:
    from factory_helpers import (
        FACTORY_PY,
        NAME,
        ROOT,
        _build_report,
        _change,
        _gate_config,
        _git,
        factory,
        sdlc,
    )
    from test_board import MACHINE, QUEUED, READ_AT, _cpu, _nodes, _run_cards, _text, needs_node

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_gate_queue.py")
    s = p.read_text()
    a = '''    """366 R13: while a hold is live, `status` prints the slots in use, by kind, and how many
        were admitted by measured fit and by fixed weight, named as slots (411), never steps."""
        root = _change(tmp_path)
        fds = _live_holds(root, HELD)
        try:
            lines = _status(root, capsys, monkeypatch)
        finally:
            for fd in fds:
                os.close(fd)
        [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
        slots = sdlc.machine_use(root)["slots"]
        assert line == (f"■ Machine: 3 of {slots} slots in use (gate 2, agent 1); "
                        "slots by measured fit 2, by fixed weight 1"), line  # fmt: skip
    '''
    b = '''    """366 R13: while a hold is live, `status` prints the slots in use, by kind, and how many
        were admitted by measured fit and by fixed weight, named as slots (411), never steps; and
        the agents' room after the kinds (598 R8): on 4 slots, slots 2 and 3, the agent's on 3."""
        root = _change(tmp_path)
        monkeypatch.setattr(sdlc, "usable_cores", lambda: 4)
        fds = _live_holds(root, HELD)
        try:
            lines = _status(root, capsys, monkeypatch)
        finally:
            for fd in fds:
                os.close(fd)
        [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
        assert line == ("■ Machine: 3 of 4 slots in use (gate 2, agent 1); agents 1 of 2; "
                        "slots by measured fit 2, by fixed weight 1"), line  # fmt: skip


    REMOTE_FIRST = 'round_check = "pytest -q tests"\\nround_remote = "gh workflow run gate"\\n'


    def _agent_holds(slots: list[int]) -> dict[str, dict]:
        """An agent hold of one slot on each of `slots`, by fixed weight."""
        return {f"9-{k}": {"change": f"0{k:02}-x", "kind": "agent", "step": "command", "weight": 1,
                           "slots": [k], "since": 1.0} for k in slots}  # fmt: skip


    def _rooms(tmp_path: Path, monkeypatch, remote: bool) -> Path:
        """A change on 18 slots whose base branch runs its round gates remotely first, or doesn't."""
        root = _change(tmp_path)
        monkeypatch.setattr(sdlc, "usable_cores", lambda: 18)
        _gate_config(root, "echo ok", REMOTE_FIRST if remote else "")
        return root


    ROOM_LINES = {
        False: ("■ Machine: 6 of 18 slots in use (agent 6); agents 6 of 6; "
                "slots by measured fit 0, by fixed weight 6"),
        True: ("■ Machine: 9 of 18 slots in use (agent 9); agents 6 of 6, small commands 9 of 17; "
               "slots by measured fit 0, by fixed weight 9"),
    }  # fmt: skip
    # The slots each case's agent holds take: the agents' room, 12 to 17 of 18, and on a remote-first
    # base branch three small commands below it.
    ROOM_HOLDS = {False: list(range(12, 18)), True: list(range(9, 18))}


    @pytest.mark.parametrize("remote", [False, True])
    def test_status_names_the_agents_room(tmp_path, capsys, monkeypatch, remote) -> None:
        """598 R8: `status`'s machine line names the agents' room after the kinds, on one line, and
        on a remote-first base branch the small commands' room beside it, each counted from the live
        agent holds' slots."""
        root = _rooms(tmp_path, monkeypatch, remote)
        fds = _live_holds(root, _agent_holds(ROOM_HOLDS[remote]))
        try:
            lines = _status(root, capsys, monkeypatch)
        finally:
            for fd in fds:
                os.close(fd)
        [line] = [ln for ln in lines if ln.startswith("■ Machine")]
        assert line == ROOM_LINES[remote], line


    @needs_node
    @pytest.mark.parametrize("remote", [False, True])
    def test_the_board_names_the_agents_room(tmp_path, monkeypatch, remote) -> None:
        """598 R9: `machine_use()` gives the agents' room and, on a remote-first base branch, the
        small commands', and the board's strip, built from that reading under node, names them in its
        legend as `status` words them."""
        root = _rooms(tmp_path, monkeypatch, remote)
        fds = _live_holds(root, _agent_holds(ROOM_HOLDS[remote]))
        try:
            used = sdlc.machine_use(root)
        finally:
            for fd in fds:
                os.close(fd)
        assert used["agents"] == {"used": 6, "size": 6}, used
        assert used["small"] == ({"used": 9, "size": 17} if remote else None), used
        strip = _run_cards("machineLine(input, 0)", used)
        legend = [_text(n) for n in _nodes(strip, "li")]
        said = ROOM_LINES[remote].split("); ")[1].split("; slots by")[0]
        assert legend == ["agent " + str(len(ROOM_HOLDS[remote])), said], legend
    '''
    assert s.count(a) == 1; s = s.replace(a, b); p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py -k "agents_room or held_step_was_admitted" 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: ■ Machine: 3 of 4 slots in use (gate 2, agent 1); slots by measured fit 2, by fixed weight 1
    E       assert '■ Machine: 3...ixed weight 1' == '■ Machine: 3...ixed weight 1'
    E
    E         Skipping 40 identical leading characters in diff, use -v to show
    E         - agent 1); agents 1 of 2; slots by measured fit 2, by fixed weight 1
    E         ?          ---------------
    E         + agent 1); slots by measured fit 2, by fixed weight 1
    E       AssertionError: ■ Machine: 6 of 18 slots in use (agent 6); slots by measured fit 0, by fixed weight 6
    E       assert '■ Machine: 6...ixed weight 6' == '■ Machine: 6...ixed weight 6'
    E
    E         Skipping 33 identical leading characters in diff, use -v to show
    E         - agent 6); agents 6 of 6; slots by measured fit 0, by fixed weight 6

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    reps = [
    ("""    the one whose Bash rule matching was rechecked, as the newest per-command session recorded it
        (`run_records.seen_note()`, 425), or None. Read-only:""",
    """    the one whose Bash rule matching was rechecked, as the newest per-command session recorded it
        (`run_records.seen_note()`, 425), or None. And the rooms agents hold (598 R9): `agents`,
        `{used, size}`, the slots live agent holds take inside the agents' room
        (`run_records.slot_range()`) and its size; and `small`, the same over the wide room, which an
        agent's `small` command may take where the base branch's round gates run remotely first
        (`_machine_at()`'s `wide`), else None. Read-only:"""),
    ("""    out = {"slots": _machine_at(home, trunk)["slots"], "used": 0, "by_kind": {},
               "by_admission": {"fit": 0, "weight": 0}, "reading": None, "rules": None}  # fmt: skip
    """,
    """    machine = _machine_at(home, trunk)
        room = records.slot_range("agent", machine["slots"])
        wide = records.slot_range("agent", machine["slots"], wide=True)
        out = {"slots": machine["slots"], "used": 0, "by_kind": {},
               "by_admission": {"fit": 0, "weight": 0}, "reading": None, "rules": None,
               "agents": {"used": 0, "size": len(room)},
               "small": {"used": 0, "size": len(wide)} if machine["wide"] else None}  # fmt: skip
    """),
    ("""            out["by_admission"][hold["admitted"]] += hold["weight"]
    """,
    """            out["by_admission"][hold["admitted"]] += hold["weight"]
                if hold["kind"] == "agent":
                    out["agents"]["used"] += sum(k in room for k in hold["slots"])
                    if out["small"] is not None:
                        out["small"]["used"] += sum(k in wide for k in hold["slots"])
    """),
    ("""        if (cpu or culprit) and (taken := run_records._run_time(r.get("at"))):
                cpu += f" · {_ago(time.time() - taken.timestamp())} ago"
            print(
                f"\\n■ Machine: {m['used']} of {m['slots']} slots in use ({kinds}); "
                f"slots by measured fit {by['fit']}, by fixed weight {by['weight']}{cpu}\"""",
    """        if (cpu or culprit) and (taken := run_records._run_time(r.get("at"))):
                cpu += f" · {_ago(time.time() - taken.timestamp())} ago"
            # 598 R8: the agents' room after the kinds, and the small commands' where it is open, so
            # an agent's `slots full` wait can be checked against it.
            rooms = ""
            if agents := m.get("agents"):
                rooms = f"agents {agents['used']} of {agents['size']}"
                if small := m.get("small"):
                    rooms += f", small commands {small['used']} of {small['size']}"
                rooms += "; "
            print(
                f"\\n■ Machine: {m['used']} of {m['slots']} slots in use ({kinds}); {rooms}"
                f"slots by measured fit {by['fit']}, by fixed weight {by['weight']}{cpu}\""""),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:70]
        s = s.replace(a, b)
    p.write_text(s)

    p = Path("scripts/board.html")
    s = p.read_text()
    a = """    kinds.length ? h("ul", { class: "legend", "aria-label": "slots by kind" },
          kinds.map(([k, n]) => h("li", { class: `k-${k}` }, `${k} ${n}`))) : null);
    }"""
    b = """    kinds.length ? h("ul", { class: "legend", "aria-label": "slots by kind" },
          kinds.map(([k, n]) => h("li", { class: `k-${k}` }, `${k} ${n}`)),
          roomWords(m) ? h("li", { class: "room" }, roomWords(m)) : null) : null);
    }

    // The rooms agents hold (598 R9), worded as `status` words them: the agents' room, and the small
    // commands' where the base branch's round gates run remotely first; null for a reading without.
    function roomWords(m) {
      const a = m.agents;
      if (!a || !Number.isInteger(a.used) || !Number.isInteger(a.size)) return null;
      const s = m.small;
      const small = s && Number.isInteger(s.used) && Number.isInteger(s.size)
        ? `, small commands ${s.used} of ${s.size}` : "";
      return `agents ${a.used} of ${a.size}${small}`;
    }"""
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s)
    EOF
    grep -n "^function h(\|^const h\b\|function h (" scripts/board.html | head -3
Exit: 0
Output:
    560:function h(tag, attrs, ...children) {

### Call 46

Command:
    sed -n 555,585p scripts/board.html; uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py -k "agents_room or held_step_was_admitted or counts_holds_by_admission" 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Output:
      for (const c of children.flat()) {
        if (c === null || c === undefined || c === false) continue;
        el.append(c instanceof Node ? c : document.createTextNode(String(c)));
      }
      return el;
    }

    // The one maker of SVG nodes (455 R14): each by name in the SVG namespace, each attribute set
    // alone. It parses no markup; its children are nodes it made.
    const SVG_NS = "http://www.w3.org/2000/svg";
    function svgEl(tag, attrs, ...children) {
      const el = document.createElementNS(SVG_NS, tag);
      for (const [k, v] of Object.entries(attrs || {})) {
        if (v === null || v === undefined || v === false) continue;
        el.setAttribute(k, String(v));
      }
      for (const c of children.flat()) {
        if (c) el.append(c);
      }
    6 passed, 94 deselected in 1.41s

### Call 47

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py -k "machine_doc" tests/test_board.py -k "machine or strip or band or machine_doc" 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: ■ Machine: 1 of 10 slots in use (agent 1); agents 0 of 6; slots by measured fit 1, by fixed weight 0
    E       assert '\n■ Machine: 1 of 10 slots in use (agent 1); agents 0 of 6; slots by measured fit 1, by fixed weight 0\n' in "# How the factory shares the machine\n\nThis page explains how parallel changes share one machine, for someone new
    E       AssertionError: assert {'slots': 10,...ght': 0}, ...} == {'slots': 10,...ght': 0}, ...}
    E
    E         Omitting 7 identical items, use -vv to show
    E         Differing items:
    E         {'agents': {'used': 0, 'size': 4}} != {'agents': {'used': 1, 'size': 4}}
    E         Use -v to get more diff
    E       AssertionError: assert 'Machinecpu 1...agents 1 of 4' == 'Machinecpu 1... mem –agent 1'
    E
    E         - Machinecpu 1.2× · mem –agent 1
    E         + Machinecpu 1.2× · mem –agent 1agents 1 of 4

### Call 48

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py -k "machine_doc" tests/test_board.py -k "machine or strip or band or machine_doc" 2>&1 | grep -E "^(FAILED|ERROR)"; sed -n 5676,5740p tests/test_board.py; sed -n 5800,5840p tests/test_board.py
Exit: 0
Output:
        """449, 455 R4, 464 R5: the board's strip shows `cpu <r>×` before its memory figure, from
        `/state.json`'s `machine.reading` as `machine_use()` reads it; with no CPU figures, no `cpu`
        words, and with no memory figures, `mem –`."""
        machine = _pool_of(repo, 10)
        reading = {"pressure": False, "at": "2026-12-18T12:07:00Z", **figures}
        with factory.machine_pool.machine_slots(
            repo, machine, "001-reopen-drafts", "agent", step="agent"
        ):
            # Written once the step holds its slots: taking them keeps a reading of its own.
            path = _common(repo) / factory.run_records.MACHINE_READING
            path.write_text(json.dumps(reading), encoding="utf-8")
            st = board.state(repo)
        # 455 R4: the heading line says the cpu reading, then the memory figure, then the legend;
        # 464 R6: a fresh reading, 3 minutes old by the state's served time, `at`, shows no age.
        served = datetime(2026, 12, 18, 12, 10, tzinfo=UTC).timestamp()
        assert _machine_line(st["machine"], served) == f"Machine{said}mem –agent 1"
        assert isinstance(st["at"], float), "the state says when it was served"


    @pytest.mark.portable

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    reps = [
    ("""    assert got["by_admission"] == {"fit": 0, "weight": 8}, got
        nothing = {"used": 0, "by_kind": {}, "by_admission": {"fit": 0, "weight": 0}}
        assert sdlc.machine_use(repo) == {**got, **nothing}""",
    """    assert got["by_admission"] == {"fit": 0, "weight": 8}, got
        # 598 R9: the agent's slot is in the agents' room, 7 to 9 of 10; no remote gates, no wide one.
        assert got["agents"] == {"used": 1, "size": 4} and got["small"] is None, got
        nothing = {"used": 0, "by_kind": {}, "by_admission": {"fit": 0, "weight": 0},
                   "agents": {"used": 0, "size": 4}}  # fmt: skip
        assert sdlc.machine_use(repo) == {**got, **nothing}"""),
    ("""    # 455 R4: the heading line says the cpu reading, then the memory figure, then the legend;
        # 464 R6: a fresh reading, 3 minutes old by the state's served time, `at`, shows no age.
        served = datetime(2026, 12, 18, 12, 10, tzinfo=UTC).timestamp()
        assert _machine_line(st["machine"], served) == f"Machine{said}mem –agent 1\"""",
    """    # 455 R4: the heading line says the cpu reading, then the memory figure, then the legend,
        # the agents' room last in it (598 R9);
        # 464 R6: a fresh reading, 3 minutes old by the state's served time, `at`, shows no age.
        served = datetime(2026, 12, 18, 12, 10, tzinfo=UTC).timestamp()
        assert _machine_line(st["machine"], served) == f"Machine{said}mem –agent 1agents 1 of 4\""""),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:60]; s = s.replace(a, b)
    p.write_text(s)

    p = Path("tests/test_gate_queue.py")
    s = p.read_text()
    a = """    page's own numbers (a pool of 10, agents' room of 4).\"\"\"
        page = (ROOT / "plugins" / "factory" / "MACHINE.md").read_text(encoding="utf-8")
        root = _change(tmp_path)
        held = {"1-a": {"change": "008-x", "kind": "agent", "step": "agent", "weight": 1,
                        "slots": [0], "since": 1.0, "admitted": "fit", "cores": 1.0}}  # fmt: skip
        fds = _live_holds(root, held)
        try:
            lines = _status(root, capsys, monkeypatch)
        finally:
            for fd in fds:
                os.close(fd)
        [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
        slots = sdlc.machine_use(root)["slots"]
        line = line.replace(f" of {slots} slots", " of 10 slots")
        assert f"\\n{line}\\n" in page, line"""
    b = """    page's own numbers (a pool of 10, agents' room of 4, the agent's slot in it, 598 R10).\"\"\"
        page = (ROOT / "plugins" / "factory" / "MACHINE.md").read_text(encoding="utf-8")
        root = _change(tmp_path)
        monkeypatch.setattr(sdlc, "usable_cores", lambda: 10)
        held = {"1-a": {"change": "008-x", "kind": "agent", "step": "agent", "weight": 1,
                        "slots": [9], "since": 1.0, "admitted": "fit", "cores": 1.0}}  # fmt: skip
        fds = _live_holds(root, held)
        try:
            lines = _status(root, capsys, monkeypatch)
        finally:
            for fd in fds:
                os.close(fd)
        [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
        assert " of 10 slots" in line and "agents 1 of 4" in line, line
        assert f"\\n{line}\\n" in page, line"""
    assert s.count(a) == 1; s = s.replace(a, b)
    p.write_text(s)

    p = Path("plugins/factory/MACHINE.md")
    s = p.read_text()
    for old in ["■ Machine: 1 of 10 slots in use (agent 1); slots by measured fit 1, by fixed weight 0\n",
                "■ Machine: 1 of 10 slots in use (agent 1); slots by measured fit 1, by fixed weight 0 · cpu"]:
        assert s.count(old) == 1
        s = s.replace(old, old.replace("(agent 1); slots", "(agent 1); agents 1 of 4; slots"))
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py -k "machine_doc" tests/test_board.py -k "machine or strip or band or machine_doc" 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -12
Exit: 0
Output:
    39 passed, 800 deselected in 9.53s

### Call 50

Command:
    sed -n 645,665p docs/REFERENCE.md; git grep -n "agents may hold\|pool less a gate\|top .slots - \|agents' room\|slots agents" -- docs README.md plugins/factory/README.md plugins/factory/MACHINE.md plugins/factory/scripts scripts AGENTS.md | grep -v "^scripts/board.html"
Exit: 0
Output:
    (`plugins/factory/README.md`, *Per-command slots*). A gate run by hand (`sdlc.py gate`) keeps a
    hold in the factory's shape while it runs, so the hand gate's hold counts on the board's machine
    strip, and its ticket says why it waits.

    Those weights are a ceiling and a fallback. A step whose kind has history is admitted by
    **measured fit**: every measured block that held 2 seconds or more adds the cores it used to
    `sdlc-factory-machine-history.jsonl` in the git common dir (so does a shorter `accept` or
    `precheck` whose every check ran and gave an exit; a gate's row also keeps its command's own
    plugins/factory/MACHINE.md:184:- `NNN-slug: waiting for an agent slot (4 of the 4 slots agents may hold in use; 4 of 10 in the
    plugins/factory/README.md:523:  waits, and an agent left anywhere in the pool never holds a gate back from the rest of it. Agents together never hold more than the pool less a gate's weight plus one, so a
    plugins/factory/README.md:527:  `waiting for an agent slot (4 of the 4 slots agents may hold in use; 4 of 10 in the pool)`), and
    plugins/factory/scripts/factory.py:10072:    never waits on a check inside its session, so the agents' room needn't bound it (598 R2)."""
    plugins/factory/scripts/machine_pool.py:555:    agents' room."""
    scripts/run_records.py:3399:    `true`, so an older writer's ticket and the hand gate's keep the agents' room."""
    scripts/run_records.py:3456:    `slots - gate_weight + 1`, the agents' room, so a check inside one always finds the rest; a
    scripts/run_records.py:3458:    the wide room, every slot but the gates' turn, never narrower than the agents' room (598 R1):
    scripts/run_records.py:3472:    the highest of its range, the wide room's with `wide` (598 R1), so it fills the agents' room
    scripts/run_records.py:3506:    ticket to the agents' room, so no new small command takes a slot it waits for (598 R5).
    scripts/sdlc.py:5266:    `{used, size}`, the slots live agent holds take inside the agents' room
    scripts/sdlc.py:16336:        # 598 R8: the agents' room after the kinds, and the small commands' where it is open, so

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    a = """  waits, and an agent left anywhere in the pool never holds a gate back from the rest of it. Agents together never hold more than the pool less a gate's weight plus one, so a
      `check` an agent runs, which counts the slot its session (or, per command, the command that runs
      it) holds, always finds room. A full pool"""
    b = """  waits, and an agent left anywhere in the pool never holds a gate back from the rest of it. Agents
      hold only the top of the pool, the **agents' room**, the pool less a gate's weight plus one, so a
      `check` an agent runs, which counts the slot its session (or, per command, the command that runs
      it) holds, always finds room. The one exception is the **wide room**, every slot but the gate
      turn (17 of 18): where the base branch names both `[commands] round_check` and `round_remote`,
      so round gates run remotely first and the slots below the agents' room mostly sit idle, an
      agent's `small` command may take it. A `small` command never runs a check inside it, so it never
      waits on one while holding its slot; every other agent hold (a whole session, a `suite` or
      `remote` command, a remote gate, a UI reviewer's screenshots) keeps the agents' room, and the
      guarantee holds for each hold that may wait. While a gate or an accept waits in the queue, no
      `small` command takes a slot below the agents' room, so a local gate (a fallback, an accept, a
      hand gate) waits only for the commands already running there. `status` and the board's
      legend name both rooms: `agents 6 of 6, small commands 9 of 17`. A full pool"""
    assert s.count(a) == 1; s = s.replace(a, b)
    a = """  never the suite's, any other command what small ones used, about a core. A `remote` check that
      falls back runs here under a gate's hold of its own, which declares the cores it uses."""
    b = """  never the suite's, any other command what small ones used, about a core. A `remote` check that
      falls back runs here under a gate's hold of its own, which declares the cores it uses. Where
      the base branch's round gates run remotely first, a `small` command, and no other, may take the
      wide room (*One machine budget*, above)."""
    assert s.count(a) == 1; s = s.replace(a, b)
    p.write_text(s)
    EOF
    sed -n 586,600p plugins/factory/README.md
Exit: 0
Output:
      count, where it said it was waiting. Either way it is told its fixed weight's share in `SDLC_CPUS`, so a check
      given fewer slots never measures itself lighter and lighter. `[machine] slots` stays the bound,
      and the hand gate always takes a gate's fixed weight.
    - **Per-command slots.** Agents hold per command by default: `factory.py agent` starts each
      session with `CLAUDE_CODE_SHELL_PREFIX` naming a wrapper of its own in the git common dir
      (`sdlc-factory-command-run-<key>.sh`), so Claude Code hands every shell command the session runs
      to `factory.py command-run`. A Bash call takes the agent's slot for as long as it runs: it prints
      nothing of its wait, its output and exit pass through unchanged, and it runs in the shell the
      Bash tool uses, so a `cd` still carries to the next call. A **slot-free read** is the exception: it
      runs at once, taking no slot and waiting on neither slots nor memory (`slot_free()`). It is a
      call whose every simple command is on the read-only list a landing keeps for acceptance checks
      (`grep`, `cat`, `head`, `tail`, `wc`, `test`, `git log`, `git show`, `git diff` and the rest of
      `read_only_command()`'s), or `sed -n` printing lines by number (`sed -n '10,40p' <file>`), or
      `ls`, run in the session's checkout and naming no path outside the folder it runs in. One command
      off the list, a redirect, a substitution, an unquoted glob, or a word starting `#`, and the whole

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/MACHINE.md")
    s = p.read_text()
    a = """**Each step is told its share.**"""
    b = """**Agents keep to the top of the pool.** Agents may book only the top slots, the *agents' room*:
    the pool less a gate's weight, plus one (6 of 18 slots). An agent can run a `check` from inside
    its session, and that check waits for its slots while the agent's own slot is still booked. If
    agents could book the whole pool, a few such checks could each wait on the others forever, so
    the rest of the pool is kept for them. Where the base branch's round gates run on another machine
    first (`[commands] round_check` and `round_remote` both set), those kept slots mostly sit idle,
    so an agent's `small` command (a lint, one test) may also book them: the *wide room*, every slot
    but the gate turn (17 of 18). A small command never runs a check inside it, so it can't wait on
    one. While a gate or an accept waits in the queue, no new small command books below the agents'
    room, so a gate that does run here waits only for the small commands already running. The
    README's *One machine budget* states the rule.

    **Each step is told its share.**"""
    assert s.count(a) == 1; s = s.replace(a, b)
    a = """and a `Machine` line while any step holds slots. The line ends with the last reading's figures,"""
    b = """and a `Machine` line while any step holds slots. After the slots by kind it names the agents'
    room, `agents <used> of <size>`, and where the wide room is open, `small commands <used> of
    <size>` beside it, so an agent's `slots full` wait can be checked against it; the board's legend
    says the same. The line ends with the last reading's figures,"""
    assert s.count(a) == 1; s = s.replace(a, b)
    p.write_text(s)

    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    a = """slots, `status` also prints `Machine: <used> of <slots> slots in use (…); slots by measured fit <n>,
    by fixed weight <n>`, ending"""
    b = """slots, `status` also prints `Machine: <used> of <slots> slots in use (…); agents <n> of <n>; slots by
    measured fit <n>, by fixed weight <n>`, the agents' room (the slots agent holds take inside it, and
    its size), with `, small commands <n> of <n>` after it where the base branch names both
    `[commands] round_check` and `round_remote`, so an agent's `small` command may take the wide room,
    every slot but the gate turn (`plugins/factory/README.md`, *One machine budget*); ending"""
    assert s.count(a) == 1; s = s.replace(a, b)
    p.write_text(s)
    EOF
    sed -n 1900,1916p docs/REFERENCE.md
Exit: 0
Output:
    `normal` gate, ranked by the open changes waiting on its change and by how long it has waited,
    behind any landing's gate. It prints its place after its waiting line (`NNN-slug: place 2 in line
    for 7 gate slots (normal; 0 open changes wait on it; waited 12s)`), and `/sdlc:status` lists the
    whole line under `Gate queue`, each step's kind and weight with it, and why it waits (`slots
    full`, `memory pressure`, `cores reserved`, or `cause unknown` for a step that doesn't say), while
    any step waits (`plugins/factory/README.md`, *The gate queue*). While any step holds
    slots, `status` also prints `Machine: <used> of <slots> slots in use (…); agents <n> of <n>; slots by
    measured fit <n>, by fixed weight <n>`, the agents' room (the slots agent holds take inside it, and
    its size), with `, small commands <n> of <n>` after it where the base branch names both
    `[commands] round_check` and `round_remote`, so an agent's `small` command may take the wide room,
    every slot but the gate turn (`plugins/factory/README.md`, *One machine budget*); ending with the last reading's figures, each only when read, then its age:
    `· cpu 1.2× (11.7 on 10 cores) · mem 1.1× (36.0 GB of 32) · 3m ago`, with `, stalled`,
    `, pressure` or `, critical` inside the brackets while the reading says so. While the last reading
    says pressure and names the largest process outside the factory, `status` prints `Machine`, its
    age included, even with no slot held, and under it `memory held by <name>, <x> GB; the factory's
    own steps hold <y> GB`; the board's strip says the same on a line of its own under the meter and
    bar, muted once the reading is stale (`plugins/factory/README.md`, *Parked under memory held

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    a = """    the round gate off this machine first (`cmd_check()`, 571): what `command_kind()` is told for
        a `factory.py check` (577). False with no base branch.\"\"\""""
    b = """    the round gate off this machine first (`cmd_check()`, 571): what `command_kind()` is told for
        a `factory.py check` (577), and what opens the wide room to an agent's `small` command
        (`machine_pool._machine()`, 598). False with no base branch.\"\"\""""
    assert s.count(a) == 1; s = s.replace(a, b); p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 54

Command:
    sh -c "$(sed -n '/^```sh$/,/^```$/p' .sdlc/work/598-agents-room-follows-remote-gates/checks.md | sed '1d;$d')"; echo "exit=$?"
Exit: 0
Output:
    exit=0

### Call 55

Command:
    echo "cpus=${SDLC_CPUS:-unset}"; uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" --dist worksteal tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_board.py 2>&1 | tail -8
Exit: 0
Output:
    cpus=1
    FAILED tests/test_gate_queue.py::test_status_says_the_cpu_reading_beside_the_slots[written0- \xb7 cpu 1.2\xd7 (11.7 on 10 cores) \xb7 mem 1.1\xd7 (36.0 GB of 32) \xb7 3m ago]
    FAILED tests/test_gate_queue.py::test_status_says_the_cpu_reading_beside_the_slots[written1- \xb7 cpu 0.4\xd7 (3.0 on 8 cores, stalled) \xb7 3m ago]
    FAILED tests/test_gate_queue.py::test_status_says_the_cpu_reading_beside_the_slots[written2- \xb7 mem 1.1\xd7 (36.0 GB of 32, pressure) \xb7 3m ago]
    FAILED tests/test_gate_queue.py::test_status_says_the_cpu_reading_beside_the_slots[written3- \xb7 cpu 1.2\xd7 (11.7 on 10 cores) \xb7 mem 1.1\xd7 (36.0 GB of 32, critical) \xb7 3m ago]
    FAILED tests/test_gate_queue.py::test_status_says_the_cpu_reading_beside_the_slots[written4-]
    FAILED tests/test_gate_queue.py::test_status_says_the_cpu_reading_beside_the_slots[written5-]
    FAILED tests/test_gate_queue.py::test_status_says_the_cpu_reading_beside_the_slots[written6-]
    7 failed, 1397 passed, 87 skipped in 386.96s (0:06:26)

### Call 56

Command:
    n=$(grep -n "def test_status_says_the_cpu_reading_beside_the_slots" tests/test_gate_queue.py | cut -d: -f1); sed -n "$((n-20)),$((n+30))p" tests/test_gate_queue.py
Exit: 0
Output:
        reading = {"pressure": False, "at": at, **written}
        (_common(root) / factory.run_records.MACHINE_READING).write_text(
            json.dumps(reading), encoding="utf-8"
        )
        fds = _live_holds(root, HELD)
        try:
            got = sdlc.machine_use(root)["reading"]
            lines = _status(root, capsys, monkeypatch)
        finally:
            for fd in fds:
                os.close(fd)
        assert got == records.read_reading(json.dumps(reading)), got
        [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
        slots = sdlc.machine_use(root)["slots"]
        assert line == (f"■ Machine: 3 of {slots} slots in use (gate 2, agent 1); "
                        f"slots by measured fit 2, by fixed weight 1{said}"), line  # fmt: skip


    def test_status_prints_no_machine_line_with_nothing_held(tmp_path, capsys, monkeypatch) -> None:
        """366 R13: with no live hold, `status` prints no machine line; a dead hold is no hold."""

### Call 57

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_gate_queue.py")
    s = p.read_text()
    a = """    reading, or one that won't read), no words and no age.\"\"\"
        root = _change(tmp_path)
    """
    b = """    reading, or one that won't read), no words and no age; the agents' room before the
        admissions (598 R8), on 4 slots slots 2 and 3."""
    b = b + '"""\n    root = _change(tmp_path)\n    monkeypatch.setattr(sdlc, "usable_cores", lambda: 4)\n'
    assert s.count(a) == 1; s = s.replace(a, b)
    a = """    [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
        slots = sdlc.machine_use(root)["slots"]
        assert line == (f"■ Machine: 3 of {slots} slots in use (gate 2, agent 1); "
                        f"slots by measured fit 2, by fixed weight 1{said}"), line  # fmt: skip
    """
    b = """    [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
        assert line == ("■ Machine: 3 of 4 slots in use (gate 2, agent 1); agents 1 of 2; "
                        f"slots by measured fit 2, by fixed weight 1{said}"), line  # fmt: skip
    """
    assert s.count(a) == 1; s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_gate_queue.py -k "cpu_reading_beside_the_slots" 2>&1 | tail -2
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 93 deselected in 42.03s

### Call 58

Command:
    grep -rln "slots in use (\|machine_use(\|machine_of(\|\"gate_weight\": \|_machine_at(" tests/ | sort
Exit: 0
Output:
    tests/test_board.py
    tests/test_factory_gate.py
    tests/test_factory_loop.py
    tests/test_factory_park.py
    tests/test_gate_queue.py
    tests/test_hand_gate.py
    tests/test_machine.py
    tests/test_metrics.py
    tests/test_retro.py
    tests/test_unrun.py

### Call 59

Command:
    grep -n "slots in use (\|machine_use(\|machine_of(\|\"gate_weight\": \|_machine_at(" tests/test_metrics.py tests/test_retro.py tests/test_unrun.py tests/test_factory_loop.py | head
Exit: 0
Output:
    tests/test_metrics.py:2825:    """360 R9: `machine_use()` keeps good rows in order, reads a missing peak, share, weight or
    tests/test_metrics.py:2842:    found = records.machine_use(text)
    tests/test_metrics.py:2856:        assert records.machine_use(bad) == []
    tests/test_metrics.py:2864:    rows = records.machine_use("\n".join([
    tests/test_retro.py:7906:    step = sdlc.retro._machine_use(found)["steps"]["check"]
    tests/test_retro.py:7908:    assert sdlc.retro._machine_use([])["steps"] == {}
    tests/test_unrun.py:507:        factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(4), NAME, "agent"),
    tests/test_factory_loop.py:71:        "machine": {"slots": 8, "gate_weight": 6},

### Call 60

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_the_wide_room_is_every_slot_but_the_turn 2>&1 | grep -E "^E  .*assert|passed|failed" | head -4
Exit: 0
Output:
    E       assert range(2, 4) == range(1, 4)
    E       assert range(6, 10) == range(1, 10)
    E       assert range(12, 18) == range(1, 18)
    E       assert range(47, 64) == range(1, 64)

### Call 61

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_the_wide_room_is_every_slot_but_the_turn 2>&1 | tail -1; uv run --group dev pytest -q tests/test_gate_queue.py::test_a_ticket_is_wide_only_when_it_says_true 2>&1 | grep -E "^E  .*assert|passed|failed" | head -4
Exit: 0
Output:
    6 passed in 4.45s
    E       assert True is False
    E       assert True is False
    2 failed, 3 passed in 0.21s

### Call 62

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_a_ticket_is_wide_only_when_it_says_true 2>&1 | tail -1; uv run --group dev pytest -q tests/test_machine.py::test_a_waiting_gate_keeps_small_commands_in_the_agents_room tests/test_machine.py::test_a_check_inside_a_session_starts_once_the_small_commands_end 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -6
Exit: 75
Output:
    598-agents-room-follows-remote-gates: the machine's slots stayed short for 302s, so the command didn't run

### Call 63

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_a_ticket_is_wide_only_when_it_says_true 2>&1 | tail -1; uv run --group dev pytest -q tests/test_machine.py::test_a_waiting_gate_keeps_small_commands_in_the_agents_room tests/test_machine.py::test_a_check_inside_a_session_starts_once_the_small_commands_end 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -6
Exit: 75
Output:
    598-agents-room-follows-remote-gates: the machine's slots stayed short for 302.1s, so the command didn't run

### Call 64

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_a_ticket_is_wide_only_when_it_says_true 2>&1 | tail -1; uv run --group dev pytest -q tests/test_machine.py::test_a_waiting_gate_keeps_small_commands_in_the_agents_room tests/test_machine.py::test_a_check_inside_a_session_starts_once_the_small_commands_end 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -6
Exit: 0
Output:
    5 passed in 0.47s
    E           AssertionError: gate
    E           assert [5] is None
    1 failed, 1 passed in 1.36s

### Call 65

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_a_check_inside_a_session_starts_once_the_small_commands_end 2>&1 | grep -E "^E  .*(assert|Error|Failed)|passed|failed" | head -6
Exit: 0
Output:
    E           AssertionError: it took a slot below the agents' room
    1 failed in 41.89s

### Call 66

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_a_waiting_gate_keeps_small_commands_in_the_agents_room tests/test_machine.py::test_a_check_inside_a_session_starts_once_the_small_commands_end 2>&1 | tail -1
Exit: 0
Output:
    2 passed in 0.59s

### Call 67

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_only_a_small_command_takes_the_wide_room 2>&1 | grep -E "^E  .*(assert|Error|Failed)|passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: it took a slot below the agents' room
    1 failed in 0.37s

### Call 68

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_only_a_small_command_takes_the_wide_room 2>&1 | tail -1; uv run --group dev pytest -q tests/test_machine.py::test_a_host_without_a_remote_round_gate_keeps_the_agents_room 2>&1 | grep -E "^E  .*(assert|Error|Failed)|passed|failed" | head -4
Exit: 0
Output:
    1 passed in 3.42s
    E       assert True is False
    E       assert True is False
    E       assert True is False
    3 failed in 0.38s

### Call 69

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_a_host_without_a_remote_round_gate_keeps_the_agents_room 2>&1 | tail -1; uv run --group dev pytest -q tests/test_hand_gate.py::test_the_hand_gate_reads_the_machine_as_the_factory_does 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -4
Exit: 0
Output:
    3 passed in 2.08s
    E           AssertionError: ('round_check = "c"
    E           assert {'slots': 12,... 'wide': True} == {'slots': 12,...'wide': False}
    1 failed in 1.22s

### Call 70

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_the_hand_gate_reads_the_machine_as_the_factory_does 2>&1 | tail -1; uv run --group dev pytest -q tests/test_gate_queue.py::test_status_names_the_agents_room 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -4
Exit: 0
Output:
    1 passed in 1.59s
    E       AssertionError: ■ Machine: 9 of 18 slots in use (agent 9); agents 6 of 6; slots by measured fit 0, by fixed weight 9
    E       assert '■ Machine: 9...ixed weight 9' == '■ Machine: 9...ixed weight 9'
    1 failed, 1 passed in 0.49s

### Call 71

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_status_names_the_agents_room 2>&1 | tail -1; uv run --group dev pytest -q tests/test_gate_queue.py::test_the_board_names_the_agents_room 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed|skipped" | head -4
Exit: 0
Output:
    2 passed in 0.68s
    E       AssertionError: ['agent 6']
    E       assert ['agent 6'] == ['agent 6', 'agents 6 of 6']
    E       AssertionError: ['agent 9']
    E       assert ['agent 9'] == ['agent 9', '...ands 9 of 17']

### Call 72

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_the_board_names_the_agents_room 2>&1 | tail -1; git status --short; git diff --stat
Exit: 0
Output:
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_machine.py
    ?? .sdlc/work/598-agents-room-follows-remote-gates/
     docs/REFERENCE.md                       |   7 +-
     plugins/factory/MACHINE.md              |  21 +++-
     plugins/factory/README.md               |  18 ++-
     plugins/factory/scripts/factory.py      |   8 +-
     plugins/factory/scripts/machine_pool.py |  67 +++++++----
     scripts/board.html                      |  14 ++-
     scripts/run_records.py                  |  33 +++--
     scripts/sdlc.py                         |  45 +++++--
     tests/test_board.py                     |  10 +-
     tests/test_gate_queue.py                |  99 +++++++++++++--
     tests/test_hand_gate.py                 |  23 ++++
     tests/test_machine.py                   | 205 +++++++++++++++++++++++++++++++-
     12 files changed, 482 insertions(+), 68 deletions(-)

### Call 73

Command:
    git grep -n "turn: false\|\`turn\`\|by_admission\|gate_weight" -- README.md docs plugins/factory/README.md plugins/factory/MACHINE.md | head; git grep -n "slots by measured fit" -- README.md docs plugins | grep -v "agents" | head
Exit: 0
Output:
    plugins/factory/MACHINE.md:150:(`slots by measured fit 0, by fixed weight 8`). Under the meter, one thin bar, exactly as wide as
    plugins/factory/MACHINE.md:259:  a lighter round check soon books fewer slots by measured fit and starts sooner.

### Call 74

Command:
    sed -n 140,160p plugins/factory/MACHINE.md; git grep -n "legend" -- docs/REFERENCE.md plugins/factory/README.md | head
Exit: 0
Output:
    minutes the figures read `cpu stale · mem stale · 2h 0m ago`, muted and slanted, with no ratio and
    no bar, so an old reading never passes for a live one.

    Under the line is a meter of the pool's slots, one cell a slot, each booked cell coloured by the
    kind of step holding it. Assistive tech reads it as `8 of 10 slots used`: **booked** slots, the
    weights of the live holds, not the CPU in use, so a machine can be fully busy with one slot
    booked (see the worked cases). Hovering it gives the same slots by how each step was admitted
    (`slots by measured fit 0, by fixed weight 8`). Under the meter, one thin bar, exactly as wide as
    the meter at any slot count, fills to the higher of the two ratios, full at 1×, coloured by the
    resource that binds (memory on a tie); its hover names it, as in `memory binds at 1.1×: the meter
    is what the factory handed out to its steps, by weight; this bar is what the machine carries,
    every process included`. The two disagreeing is the signal: 6 of 10 slots booked under a full bar
    is load the factory didn't book. A legend then names each kind holding slots in its meter colour,
    `gate 7`, `agent 1`.

    The second part, `Gate queue · N`, has one line per waiting step, in the order freed slots go to
    them: its place, its change's number, its kind, why it waits and how long it has waited, like
    `1. 003 gate · memory pressure · waited 2m`. Its weight, level, the open changes waiting on it
    docs/REFERENCE.md:1933:the machine carries; and a legend of the kinds holding slots (`gate 7`, `agent 1`). Gate queue is one line per waiting step, `1. 003 gate · memory pressure · waited 2m`:
    plugins/factory/README.md:535:  legend name both rooms: `agents 6 of 6, small commands 9 of 17`. A full pool never fails a step: it waits its turn, printing

### Call 75

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/MACHINE.md")
    s = p.read_text()
    a = """is load the factory didn't book. A legend then names each kind holding slots in its meter colour,
    `gate 7`, `agent 1`."""
    b = """is load the factory didn't book. A legend then names each kind holding slots in its meter colour,
    `gate 7`, `agent 1`, and last the agents' room as `status` words it, `agents 1 of 4` (with
    `, small commands 1 of 9` where the wide room is open)."""
    assert s.count(a) == 1; s = s.replace(a, b); p.write_text(s)
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    a = "the machine carries; and a legend of the kinds holding slots (`gate 7`, `agent 1`)."
    b = "the machine carries; and a legend of the kinds holding slots (`gate 7`, `agent 1`), then the agents' room as `status` words it (`agents 1 of 4`)."
    assert s.count(a) == 1; s = s.replace(a, b); p.write_text(s)
    EOF
    git grep -n "agents 1 of 4\|agents <n> of <n>\|agents 6 of 6" -- docs plugins/factory/README.md plugins/factory/MACHINE.md README.md
Exit: 0
Output:
    docs/REFERENCE.md:1906:slots, `status` also prints `Machine: <used> of <slots> slots in use (…); agents <n> of <n>; slots by
    docs/REFERENCE.md:1933:the machine carries; and a legend of the kinds holding slots (`gate 7`, `agent 1`), then the agents' room as `status` words it (`agents 1 of 4`). Gate queue is one line per waiting step, `1. 003 gate · memory pressure
    plugins/factory/MACHINE.md:156:`gate 7`, `agent 1`, and last the agents' room as `status` words it, `agents 1 of 4` (with
    plugins/factory/MACHINE.md:182:■ Machine: 1 of 10 slots in use (agent 1); agents 1 of 4; slots by measured fit 1, by fixed weight 0
    plugins/factory/MACHINE.md:183:■ Machine: 1 of 10 slots in use (agent 1); agents 1 of 4; slots by measured fit 1, by fixed weight 0 · cpu 1.2× (11.7 on 10 cores) · mem 1.1× (36.0 GB of 32) · 3m ago
    plugins/factory/README.md:535:  legend name both rooms: `agents 6 of 6, small commands 9 of 17`. A full pool never fails a step: it waits its turn, printing

### Call 76

Command:
    uv run --group dev ruff check scripts/run_records.py scripts/sdlc.py plugins/factory/scripts/machine_pool.py plugins/factory/scripts/factory.py tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_board.py && uv run --group dev ruff format --check scripts/run_records.py scripts/sdlc.py plugins/factory/scripts/machine_pool.py plugins/factory/scripts/factory.py tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_board.py
Exit: 1
Output:
    E501 Line too long (102 > 100)
       --> tests/test_machine.py:629:101
        |
    627 |             thread.start()
    628 |             for _ in range(500):
    629 |                 if any(t["change"] == "060-suite" for t in factory.machine_pool.gate_queue_at(where)):
        |                                                                                                     ^^
    630 |                     break
    631 |                 threading.Event().wait(0.01)
        |

    Found 1 error.

### Call 77

Command:
    uv run --group dev ruff check scripts/run_records.py scripts/sdlc.py plugins/factory/scripts/machine_pool.py plugins/factory/scripts/factory.py tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_board.py && uv run --group dev ruff format --check scripts/run_records.py scripts/sdlc.py plugins/factory/scripts/machine_pool.py plugins/factory/scripts/factory.py tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_board.py
Exit: 1
Output:
    635 |             # memory. A gate with no turn free could take none, so it waits on the slot.
        -             mine = factory.run_records.slot_pick(
        -                 kind, need, set(free), slots, turn=turn, wide=wide
        -             )
    636 +             mine = factory.run_records.slot_pick(kind, need, set(free), slots, turn=turn, wide=wide)
    637 |             if (taken is not None or mine) and _read_memory(where, seen):
        |

    unformatted: File would be reformatted
       --> tests/test_machine.py:592:70
        |
    591 |
        - def test_a_check_inside_a_session_starts_once_the_small_commands_end(
        -     tmp_path, monkeypatch
        - ) -> None:
    592 + def test_a_check_inside_a_session_starts_once_the_small_commands_end(tmp_path, monkeypatch) -> None:
    593 |     """598 R6: with the agents' room full of `suite` commands and every other slot but the turn
        |

    2 files would be reformatted, 6 files already formatted

### Call 78

Command:
    uv run --group dev ruff format plugins/factory/scripts/machine_pool.py tests/test_machine.py && uv run --group dev ruff check plugins/factory/scripts/machine_pool.py tests/test_machine.py && git diff --stat -- plugins/factory/scripts/machine_pool.py tests/test_machine.py
Exit: 0
Output:
    2 files reformatted
    All checks passed!
     plugins/factory/scripts/machine_pool.py |  63 ++++++----
     tests/test_machine.py                   | 204 +++++++++++++++++++++++++++++++-
     2 files changed, 241 insertions(+), 26 deletions(-)
    [This command modified 2 files you've previously read: tests/test_machine.py, plugins/factory/scripts/machine_pool.py. Call Read before editing.]

### Call 79

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/598-agents-room-follows-remote-gates/plan.md")
    s = p.read_text()
    reps = [
    ("""- Docs: `plugins/factory/README.md` (*One machine budget*, *Per-command slots*),
      `plugins/factory/MACHINE.md` (the model and its quoted `status` line), `docs/REFERENCE.md`'s
      `Machine:` line.""",
    """- Docs: `plugins/factory/README.md` (*One machine budget*, *Per-command slots*),
      `plugins/factory/MACHINE.md` (the model, the strip's legend, the `status` explanation and its
      quoted line), `docs/REFERENCE.md`'s `Machine:` line and its board legend; the module docstring
      of `machine_pool.py` and `_round_remote()`'s.
    - `tests/test_board.py`: `test_the_band_shows_the_slots_in_use_by_kind` and
      `test_the_strip_says_the_cpu_reading_beside_memory` read the new figures and legend item;
      `tests/test_gate_queue.py`'s `test_status_says_the_cpu_reading_beside_the_slots` the new line."""),
    ("""- R6: `test_a_check_inside_a_session_starts_once_the_small_commands_end`, a threaded check;
      `test_agents_never_fill_the_room_a_check_needs` unchanged.""",
    """- R6: `test_a_check_inside_a_session_starts_once_the_small_commands_end`, a threaded check;
      the new small command it tries while the check waits is a landing's (`level="land"`), which
      ranks ahead of the check: a `normal` one behind it is kept out by the check's own claim in
      `take_plan()`, so only a ticket ahead shows R5's rule at work.
      `test_agents_never_fill_the_room_a_check_needs` unchanged."""),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:50]; s = s.replace(a, b)
    p.write_text(s)
    EOF
    echo done
Exit: 0
Output:
    done

### Call 80

Command:
    sh -c 'for f in plugins/factory/README.md plugins/factory/MACHINE.md docs/REFERENCE.md; do tr -s "[:space:]" " " < "$f" | grep -qF "wide room" || exit 1; done && tr -s "[:space:]" " " < plugins/factory/README.md | grep -qF "agents 6 of 6, small commands 9 of 17" && tr -s "[:space:]" " " < plugins/factory/MACHINE.md | grep -qF "agents <used> of <size>" && tr -s "[:space:]" " " < docs/REFERENCE.md | grep -qF "agents <n> of <n>" && ! tr -s "[:space:]" " " < plugins/factory/README.md | grep -qF "Agents together never hold more than the pool less"'
Exit: 0
Output:
    (Bash completed with no output)

### Call 81

Command:
    git grep -n "agents may hold\|slots agents\|legend of the kinds\|names each kind holding slots\|Machine: <used>" -- README.md docs plugins/factory/README.md plugins/factory/MACHINE.md
Exit: 0
Output:
    docs/FEATURES.md:182:- **`Machine strip`**: one row under the board's header: a `Machine cpu … mem …` heading over the pool's slots as a meter, the CPU load and a legend of the kinds holding slots; the gate queue, a line a waiting step; and
    docs/REFERENCE.md:1906:slots, `status` also prints `Machine: <used> of <slots> slots in use (…); agents <n> of <n>; slots by
    docs/REFERENCE.md:1933:the machine carries; and a legend of the kinds holding slots (`gate 7`, `agent 1`), then the agents' room as `status` words it (`agents 1 of 4`). Gate queue is one line per waiting step, `1. 003 gate · memory pressure
    plugins/factory/MACHINE.md:155:is load the factory didn't book. A legend then names each kind holding slots in its meter colour,
    plugins/factory/MACHINE.md:200:- `NNN-slug: waiting for an agent slot (4 of the 4 slots agents may hold in use; 4 of 10 in the
    plugins/factory/README.md:537:  `waiting for an agent slot (4 of the 4 slots agents may hold in use; 4 of 10 in the pool)`), and

### Call 82

Command:
    ! git grep -n "Agents together never hold more than the pool less" -- README.md docs plugins
Exit: 0
Output:
    (Bash completed with no output)

### Call 83

Command:
    uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | tail -1
Exit: 0
Output:
    15 passed in 1.48s

### Call 84

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 598 2>&1 | tail -25
Exit: 0
Output:
    remote-gate-time 6.964 tests/test_patch_lifecycle.py
    remote-gate-time 1.412 tests/test_prompts.py
    remote-gate-time 118.706 tests/test_record_pull_request.py
    remote-gate-time 0.862 tests/test_records_ledger.py
    remote-gate-time 4.169 tests/test_register_edits.py
    remote-gate-time 124.002 tests/test_register_github.py
    remote-gate-time 3.645 tests/test_registry.py
    remote-gate-time 14.385 tests/test_release_lifecycle.py
    remote-gate-time 12.492 tests/test_retro_hosts.py
    remote-gate-time 0.321 tests/test_risk.py
    remote-gate-time 5.454 tests/test_setup_lifecycle.py
    remote-gate-time 32.261 tests/test_skills.py
    remote-gate-time 0.416 tests/test_spawn_git.py
    remote-gate-time 3.196 tests/test_stalled.py
    remote-gate-time 3.188 tests/test_status.py
    remote-gate-time 1.680 tests/test_upstream.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_factory_loop.py::test_config_defaults_and_its_warnings - AssertionError: assert {'reviewers':...els': {}, ...} == {'reviewers':...els': {}, ...}
    Remote gate red (red at gate (3): pytest): run 51946084558

### Call 85

Command:
    n=$(grep -n "def test_config_defaults_and_its_warnings" tests/test_factory_loop.py | cut -d: -f1); sed -n "$((n-5)),$((n+25))p" tests/test_factory_loop.py; sed -n 60,80p tests/test_factory_loop.py
Exit: 0
Output:
        cfg, warnings = factory.load_config(tmp_path)
        assert cfg == {
            "reviewers": FULL,
            "rounds": 3,
            "light": {"reviewers": ["code"], "rounds": 2, "chosen": False},
            "models": {},
            "effort": factory.EFFORT_DEFAULTS,
            "mode": "auto",
            "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20, "probe": None},
            "ui": factory.DEFAULTS["ui"],
            "machine": {"slots": 8, "gate_weight": 6},
            "park": {"exit": None, "deadline": 60, "retry": 5},
            "evidence": {"redact": []},
            "patch": {"review_lines": 200},  # 456 R13
        }
        assert warnings == []
        (tmp_path / ".sdlc").mkdir(exist_ok=True)
        (tmp_path / ".sdlc" / "factory.toml").write_text(
            'reviewers = ["code", "secruity"]\nrounds = 9\nloops = 1\n'
            '[models]\nbuilder = "sonnet"\ndesigner = "opus"\n',

### Call 86

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_config_defaults_and_its_warnings 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 0.39s

### Call 87

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 598 2>&1 | tail -6
Exit: 0
Output:
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 88

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 598
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/598-agents-room-follows-remote-gates/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 89

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_the_wide_room_is_every_slot_but_the_turn tests/test_machine.py::test_a_waiting_gate_keeps_small_commands_in_the_agents_room tests/test_machine.py::test_only_a_small_command_takes_the_wide_room tests/test_machine.py::test_a_host_without_a_remote_round_gate_keeps_the_agents_room tests/test_machine.py::test_a_check_inside_a_session_starts_once_the_small_commands_end tests/test_machine.py::test_the_slot_ranges_keep_room_for_a_check tests/test_machine.py::test_agents_never_fill_the_room_a_check_needs tests/test_gate_queue.py::test_a_ticket_is_wide_only_when_it_says_true tests/test_gate_queue.py::test_status_names_the_agents_room tests/test_gate_queue.py::test_the_board_names_the_agents_room tests/test_gate_queue.py::test_status_says_how_each_held_step_was_admitted tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints tests/test_hand_gate.py::test_the_hand_gate_reads_the_machine_as_the_factory_does tests/test_factory_loop.py::test_config_defaults_and_its_warnings
Exit: 0
Output:
    ..................................                                       [100%]
    34 passed in 16.39s

