# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9436feea-029f-4c0f-964d-dc0630e6a7a7
Task: build

### Call 1

Command:
    ls .sdlc/work/366-admit-by-measured-fit && cat .sdlc/work/366-admit-by-measured-fit/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    Run unattended, by the gate:

    - `./check.sh`: ruff, the format check, the whole suite and `claude plugin validate --strict` all pass.
    - `uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_modules.py tests/test_windows.py tests/test_metrics.py`: every test R1–R16 names passes, and every test already in these files

    The person's (a real factory run on a real machine, which is paid and reads live load):

    1. **Seed the history.** On a machine with `[machine] slots` unset, run at least five builds through the factory. Healthy: `sdlc-factory-machine-history.jsonl` exists in the git common dir, with rows by `gate`/`normal`, `gate`/`land` and `a
    2. **Then run a batch of several builds and a landing.** Watch `sdlc.py status` and the board. Healthy:
       - The `■ Machine:` line shows steps `by measured fit`.
       - Gates sometimes run two at once where they used to queue.
       - A step waiting with `cores busy` does so only while another step runs.
       - `uptime`'s 1-minute load stays near the core count, nowhere near the intent's 82 on 10.
    3. **Compare the waits.** Healthy: in the run's `runs/machine-waits.jsonl`, the `gate` rows' `pool` seconds are lower than in an equal run before the change, and the round gates' wall time hasn't grown by more than that.
    4. **Check the fallback.** Delete `sdlc-factory-machine-history.jsonl` and run one build. Healthy: every hold says `by fixed weight`, and the build runs as it did before this change.

    ?? .sdlc/work/366-admit-by-measured-fit/
    5202a6f3 Close 367-base-from-main-checkout
    b1ae4f62 Read the base branch's name from the main checkout, never the change's
    c7387072 Close 363-agent-command-slots

### Call 2

Command:
    wc -l plugins/factory/scripts/factory.py scripts/sdlc.py scripts/factory_records.py tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py tests/conftest.py && grep -n "def machine_slots\|def step_weight\|def memory_pressure\|def _read_memory\|def take_plan\|def queue_order\|def slot_pick\|def slot_range\|def machine_share\|def _use_end\|def _use_start\|def usable_cores\|def read_hold\|TICKET_CAUSES\|HOLD_NAME\|MEMORY_POLL\|SLOT_WAIT\b\|class SlotWaitExpired\|def _note_cause\|NO_MEMORY\|def memory_of\|MACHINE_READING\|def _write_hold\|def machine_use\|def _ticket\|def write_ticket\|def read_ticket" plugins/factory/scripts/factory.py
Exit: 0
Output:
    5332:    """`machine_slots()` waited `SLOT_WAIT` seconds without its weight free: `waited`, the
    5342:    `SLOT_WAIT` (237 R9): a `SlotWaitExpired`, so every handler of one catches it, naming
    5402:def machine_slots(
    5415:    under pressure are let go at once and memory read again every `MEMORY_POLL` (237 R8, R10), by
    5418:    changes; the waits share one clock of at most `wait` seconds (`SLOT_WAIT` when not given; an
    5432:    limit = SLOT_WAIT if wait is None else wait
    5504:                time.sleep(MEMORY_POLL)
    5540:                _drop_pair(where / HOLD_NAME.format(hold_token),
    5565:def usable_cores() -> int:
    5575:def machine_share(weight: int, slots: int) -> int:
    5589:# `MEMORY_POLL` seconds while a slot is free and the machine reports pressure. Pressure is macOS's
    5594:MEMORY_POLL = 5.0
    5602:NO_MEMORY_READING = "SDLC_NO_MEMORY_READING"
    5636:def memory_pressure() -> bool | None:
    5639:    while `NO_MEMORY_READING` is `1`, the test suite's switch."""
    5641:        if os.environ.get(NO_MEMORY_READING) == "1":
    5726:# first, as a gate record is), on a build round's busy answer or a slot wait past `SLOT_WAIT`, and
    5747:# What a slot wait past `SLOT_WAIT` parks on, with or without `[park] exit` (R12).
    5749:# What a memory wait past `SLOT_WAIT` parks on, which a landing's gate names in its `problem`
    5776:    `busy:` line on stderr (222 R14). A wait for a slot past `SLOT_WAIT` exits 1 (R12)."""

### Call 3

Command:
    sed -n 1000,1080p plugins/factory/scripts/factory.py && echo ------- && sed -n 4860,5720p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def machine_of(slots: int, gate_jobs: int = 1) -> dict:
        """The machine's budget a step reads: `slots`, `gate_jobs` and a gate's weight in the pool."""
        slots = max(1, slots)
        return {"slots": slots, "gate_jobs": gate_jobs,
                "gate_weight": step_weight("gate", slots, gate_jobs)}  # fmt: skip


    # What a gate (or an accept) weighs: three quarters of the pool, shared by `gate_jobs` (355 R2).
    GATE_SHARE = (3, 4)
    STEP_KINDS = ("gate", "accept", "agent", "ui-agent")


    def step_weight(kind: str, slots: int, gate_jobs: int) -> int:
        """The slots a step of `kind` takes from a pool of `slots` (355 R3): a gate and an accept the
        pool's `GATE_SHARE` divided by `gate_jobs`, an agent 1, taken by each command its session runs
        (`command-run`, 363) or, under the fallback, by the whole session, a UI reviewer's (whose hold
    ...
    </persisted-output>

### Call 4

Command:
    sed -n 4770,4860p plugins/factory/scripts/factory.py && grep -n "machine_slots(\|_use_start()\|_use_end(" plugins/factory/scripts/*.py | head -40
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5187:def _use_start() -> tuple[tuple[float, int] | None, float, str]:
    plugins/factory/scripts/factory.py:5188:    """What `_use_end()` measures a block from: the children's usage, the clock and the stamp."""
    plugins/factory/scripts/factory.py:5192:def _use_end(record: Path | None, start: tuple, fields: dict) -> None:
    plugins/factory/scripts/factory.py:5332:    """`machine_slots()` waited `SLOT_WAIT` seconds without its weight free: `waited`, the
    plugins/factory/scripts/factory.py:5341:    """`machine_slots()` found its weight free but the machine still short of memory at
    plugins/factory/scripts/factory.py:5402:def machine_slots(
    plugins/factory/scripts/factory.py:5429:    R3), by `_use_end()`: a wait that ran out held nothing and writes none (R4). Measuring adds
    plugins/factory/scripts/factory.py:5442:        measured = _use_start()
    plugins/factory/scripts/factory.py:5446:            _use_end(record, measured, used)
    plugins/factory/scripts/factory.py:5534:        measured = _use_start()
    plugins/factory/scripts/factory.py:5538:            _use_end(record, measured, used)
    plugins/factory/scripts/factory.py:5792:        with machine_slots(
    plugins/factory/scripts/factory.py:5884:        with machine_slots(
    plugins/factory/scripts/factory.py:7195:    """`machine_slots()` for an agent session (355 R4), its wait recorded in `record`, the change
    plugins/factory/scripts/factory.py:7205:    with machine_slots(
    plugins/factory/scripts/factory.py:7240:    """`machine_slots()` for one of an agent's commands (R5): an agent's weight, kind `agent`,
    plugins/factory/scripts/factory.py:7243:    with machine_slots(
    plugins/factory/scripts/factory.py:8263:                    machine_slots(
    plugins/factory/scripts/factory.py:8942:        with machine_slots(
    plugins/factory/scripts/landing.py:1674:        with factory.machine_slots(

### Call 5

Command:
    grep -n "read_hold\|TICKET_CAUSES\|HOLD_NAME\|def machine_use\|MACHINE_READING\|HOLD_GLOB\|HOLD_LOCK" scripts/factory_records.py scripts/sdlc.py scripts/board.py scripts/board.html tests/*.py | head -60; grep -n "CAUSE_WORDS\|machineLine\|by_kind" scripts/sdlc.py scripts/board.py scripts/board.html tests/*.py | head -40
Exit: 0
Output:
    tests/test_board.py:4523:def test_the_band_shows_the_slots_in_use_by_kind(repo) -> None:
    tests/test_board.py:4534:    assert got["by_kind"] == {"gate": 7, "agent": 1}, got
    tests/test_board.py:4536:    assert sdlc.machine_use(repo) == {**got, "used": 0, "by_kind": {}}
    tests/test_board.py:4565:    assert used["used"] == 1 and used["by_kind"] == {"agent": 1}, used
    tests/test_board.py:4620:    assert re.search(r"function machineLine\(m\) \{", script)
    tests/test_gate_queue.py:851:        assert sdlc.machine_use(root)["by_kind"] == {"agent": 1}
    tests/test_gate_queue.py:852:    assert sdlc.machine_use(root)["by_kind"] == {}
    tests/test_indicators.py:66:def test_a_changes_size_is_split_by_kind() -> None:
    tests/test_indicators.py:75:    assert size["by_kind"] == {
    tests/test_indicators.py:92:    assert size["1"]["by_kind"]["code"]["added"] == 20
    tests/test_indicators.py:93:    assert size["1"]["by_kind"]["tests"]["files"] == 0
    tests/test_next_up.py:598:def test_themes_count_every_open_entry_by_kind_best_ranked_first(
    tests/test_retro.py:2058:def test_each_change_is_sized_by_kind(tmp_path: Path) -> None:
    tests/test_retro.py:2064:    assert rec["by_kind"]["code"] == {"files": 1, "added": 1, "deleted": 0}
    tests/test_retro.py:2065:    assert rec["by_kind"]["tests"]["files"] == 1
    tests/test_retro.py:2066:    assert rec["by_kind"]["docs"]["files"] == 2
    tests/test_retro.py:2074:    by_kind = out["changes"][0]["by_kind"]
    tests/test_retro.py:2075:    assert by_kind["tests"]["files"] == 1
    tests/test_retro.py:2076:    assert by_kind["docs"]["files"] == 1
    tests/test_retro.py:2078:    assert by_kind["code"]["files"] == 3

### Call 6

Command:
    sed -n 1935,2000p scripts/factory_records.py; sed -n 3840,3890p scripts/sdlc.py; sed -n 12300,12350p scripts/sdlc.py; sed -n 725,775p scripts/board.html; sed -n 1740,1800p tests/test_modules.py
Exit: 0
Output:
        factory = _load("factory_wait_pins_theirs", FACTORY_PY)
        for name in ("TRAIN_LOG", "READY_WAITS", "PRECHECK_BY", "TRAIN_BY", "AUTOPILOT_BY"):
            assert _shape(getattr(records, name)) == _shape(getattr(factory, name)), name


    # Decisions as an approver writes them: one with the section, one without, and one where the
    # section is followed by another `## ` heading.
    DECISIONS = [
        "DECISION: ESCALATE\n\n- ESCALATED: gate: R7 is untestable\n\n## Reconsider the approach\n\n"
        "R7 needs a person.\n  Split it.\n",
        "DECISION: READY\n\nThe build holds.\n",
        "DECISION: ESCALATE\n\n  ## Reconsider the approach  \nDrop R3.\n\n## Notes\n\nR9 too.\n",
    ]


    # A ledger line's indented alternatives: in order with a why, a why first, none, and a run a
    # line that is neither ends.
    SUB_LINES = [
        ["  - OPTION: 50 — one screen", "  - OPTION: 100 — fewer pages", "  - WHY: the spec"],
        ["  - WHY: first", "  - WHY: second", "  - OPTION: a — b"],

### Call 7

Command:
    grep -n "def _comparable\|def test_every_shared_name_is_the_factorys\|def _shape\|def _source\|getsource" tests/test_modules.py | head; grep -n "def _comparable" -A25 tests/test_modules.py; grep -n "def test_every_shared_name_is_the_factorys" -A40 tests/test_modules.py
Exit: 0
Output:
    1717-    """293 R4: the park record's names stay among those `test_every_shared_name_is_the_factorys`
    1718-    compares, so none of `factory_records.py`'s copies drops out of the pin."""
    1719-    records = _load("factory_records_park_pins", RECORDS_PY)
    1720-    factory = _load("factory_park_pins_theirs", FACTORY_PY)
    1721-    shared = {
    1722-        name
    1723-        for name in set(vars(records)) & set(vars(factory))
    1724-        if not name.startswith("__") and _comparable(getattr(records, name))
    1725-    }
    1726-    park = {"PARKED", "PARKED_RE", "RESOURCE_RE", "HOLDER_RE", "RETRY_RE", "DEADLINE_RE",
    1727-            "ATTEMPTS_RE", "NOTE_RE", "CONTROL_RE"}  # fmt: skip
    1728-    assert park <= shared, f"no longer pinned: {sorted(park - shared)}"
    1729-
    1730-
    1731-def test_the_hold_records_names_stay_pinned() -> None:
    1732-    """338 R4: the hold record's names stay among those `test_every_shared_name_is_the_factorys`
    1733-    compares, so none of `factory_records.py`'s copies drops out of its pin."""
    1734-    records = _load("factory_records_hold_pins", RECORDS_PY)
    1735-    factory = _load("factory_hold_pins_theirs", FACTORY_PY)
    1736-    shared = {

### Call 8

Command:
    sed -n 1940,2020p tests/test_modules.py; grep -n "PINNED_FUNCTIONS\|_source_of(" tests/test_modules.py | head -20
Exit: 0
Output:
            "040-a": {"place": "landed", "signals": [["sensitive", "a"], ["impact", "impact: major"]],
                      "pushed": True, "stacked": True},
            "041-b": {"place": "landed", "signals": [["impact", "impact: minor"], ["issue", "#3"],
                                                     ["unknown", "x"]]},
            "042-c": {"place": "ready", "signals": [["sensitive", "a"]]},
        }  # fmt: skip
        return [
            {"config": config, "calls": [], "changes": {}},
            {"config": config, "calls": calls, "changes": changes},
            {"config": {**config, "debt": 1, "risk": 2}, "calls": calls[:2], "changes": changes},
        ]


    @pytest.mark.parametrize("n", range(3))
    def test_the_bands_figures_are_autopilots(tmp_path, n) -> None:
        """245 R13: the board's budgets and dollars are autopilot's own: `factory_records`' copies of
        `review_debt()` and `change_risk()` give what `autopilot.py`'s give on the same state, and
        `cost()` summed over the run's folder and its changes' is `run_usd()`."""
    1953:def _source_of(path: Path, name: str) -> str:
    1968:        assert _source_of(SDLC_PY, name) == _source_of(FACTORY_PY, name), name

### Call 9

Command:
    cat tests/conftest.py | sed -n 1,80p; grep -n "real_memory\|NO_MEMORY" tests/conftest.py pyproject.toml tests/test_machine.py | head; grep -n "^def \|^@pytest\|^def _" tests/test_machine.py | head -150
Exit: 0
Output:
    1480:def _pool(tmp_path: Path, monkeypatch, slots: int = 4, mode: str | None = None) -> Path:
    1491:def _hold_slots(stack: ExitStack, root: Path, ks) -> list[int]:
    1502:def _tool(command: str, cwd_file: str = "/dev/null") -> str:
    1508:def _command_run(root: Path, command: str, record: bool = True, log: Path | None = None) -> int:
    1518:def test_a_command_holds_its_slot_while_it_runs(tmp_path, monkeypatch) -> None:
    1533:@pytest.mark.parametrize("code", [0, 3])
    1534:def test_a_command_run_passes_its_exit_through(tmp_path, monkeypatch, code) -> None:
    1540:def test_a_signalled_command_exits_128_and_the_signal(tmp_path, monkeypatch) -> None:
    1546:def test_a_command_is_told_its_share(tmp_path, monkeypatch) -> None:
    1558:def test_a_command_runs_where_it_is_started(tmp_path, monkeypatch) -> None:
    1569:def test_a_commands_use_is_recorded_as_a_command(tmp_path, monkeypatch) -> None:
    1588:@pytest.mark.parametrize(("env", "shell"), SHELLS)
    1589:def test_a_script_runs_in_the_bash_tools_shell(monkeypatch, env, shell) -> None:
    1599:def test_a_fish_users_command_still_runs_in_bash(tmp_path, monkeypatch) -> None:
    1610:def test_a_script_that_is_no_bash_call_runs_unheld(tmp_path, monkeypatch) -> None:
    1626:def test_a_held_command_prints_what_the_bare_command_prints(tmp_path, capfd, monkeypatch) -> None:
    1647:def test_a_command_past_its_wait_never_runs(tmp_path, capfd, monkeypatch) -> None:
    1663:def test_a_command_past_a_memory_wait_says_memory(tmp_path, capfd, monkeypatch) -> None:
    1674:def test_a_command_with_no_pool_runs_unlimited(tmp_path, monkeypatch) -> None:
    1684:def test_a_check_inside_a_held_command_counts_its_hold(tmp_path, capfd, monkeypatch) -> None:

### Call 10

Command:
    sed -n 1,44p tests/test_machine.py; sed -n 351,470p tests/test_machine.py; sed -n 1026,1160p tests/test_machine.py
Exit: 0
Output:
        STEPS["check"](root)
        assert not (folder / factory.MACHINE_WAITS).exists()
        machine = factory.machine_of(6)
        with _busy_for(root, 6, 0.6), factory.machine_slots(root, machine, "seed-1", "agent",
                                                            step="agent") as (_, waited):  # fmt: skip
            assert waited > 0
        assert not list(root.rglob("machine-waits.jsonl"))


    def test_an_expired_wait_is_recorded(tmp_path, monkeypatch) -> None:
        """359 R10: a wait that ran out is recorded too, `took: false`, and the step still fails as
        before."""
        root, _, _ = _step_change(tmp_path, monkeypatch, "check")
        folder = root / ".sdlc" / "work" / NAME
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.4)
        with ExitStack() as stack:
            _hold_all(stack, root, 6)
            assert STEPS["check"](root) == 1
        [row] = _rows(folder)
        assert row["took"] is False and row["step"] == "check" and row["pool"] >= 0.3, row

### Call 11

Command:
    sed -n 5780,5800p plugins/factory/scripts/factory.py; sed -n 7190,7260p plugins/factory/scripts/factory.py; sed -n 1221,1260p tests/test_machine.py; sed -n 1293,1335p tests/test_machine.py; sed -n 1414,1450p tests/test_machine.py
Exit: 0
Output:
        held = 0 if pooled else machine["gate_weight"]
        with (
            pytest.raises(RuntimeError, match="the step failed"),
            factory.machine_slots(root, machine, "008-x", "gate", held=held, record=record) as got,
        ):
            assert (got[0] is not None) is pooled
            raise RuntimeError("the step failed")
        [row] = _use_rows(record)
        assert (row["cpu"], row["weight"], row["nested"]) == (2.0, 3 if pooled else 0, held), row


    def _refusing(real):
        """`_record_write()`, refusing the use record alone."""

        def write(path, text, append=False):
            if path.name == factory.MACHINE_USE.name:
                raise PermissionError(path)
            return real(path, text, append)

        return write

### Call 12

Command:
    sed -n 760,880p tests/test_gate_queue.py; grep -n "gate_queue\b\|\"gate_queue\"\|'gate_queue'\|def gate_queue" scripts/sdlc.py | head
Exit: 0
Output:
                    done.append("gave up")

            thread = threading.Thread(target=waiter)
            thread.start()
            _until(lambda: sdlc.gate_queue(root))
            assert [(q["change"], q["kind"], q["weight"]) for q in sdlc.gate_queue(root)] == [
                ("010-build", "agent", 1)
            ]
            for fd in fds:
                factory._unlock(fd)
            thread.join(30)
            assert done == ["held"] and sdlc.gate_queue(root) == []
        finally:
            for fd in fds:
                os.close(fd)
    3458:# (`tests/test_gate_queue.py`), and `gate_queue()` shows that queue to `status` and the board.
    3831:def gate_queue(home: Path) -> list[dict]:
    3854:    and never created, as `gate_queue()` tries a ticket's; no slot lock is opened, and no file is
    12334:    if queue := a.get("gate_queue"):
    12612:    a["gate_queue"] = gate_queue(home)

### Call 13

Command:
    sed -n 12590,12630p scripts/sdlc.py; grep -n "machine_use(" scripts/*.py; grep -n "def test_status\|def _status\|print_status" tests/test_gate_queue.py | head
Exit: 0
Output:
        print(f"■ Problems: {len(a['problems'])}")
        for pr in a["problems"]:
            print(f"    ⚠  {pr['dir']}: {pr['detail']}")
        if not a["problems"]:
            print("    none ✅")
        return 1 if (args.strict and a["problems"]) else 0

    scripts/board.py:170:        "gate_queue": queue, "machine": sdlc.machine_use(home, trunk),
    scripts/factory_records.py:1186:    (`machine_use()`, 360 R13). A figure no record holds is None or empty, never a zero made
    scripts/factory_records.py:1228:        "machine_use": machine_use(show(MACHINE_USE.as_posix()) or ""),
    scripts/factory_records.py:1939:# content in `HOLD_NAME`, its liveness in `HOLD_LOCK`, which `sdlc.py`'s `machine_use()` tries as
    scripts/factory_records.py:2040:def machine_use(text: str) -> list[dict]:
    scripts/factory_records.py:2065:    """`machine_use()`' rows summed by step, in the order each step first appears (360 R10), the
    scripts/sdlc.py:3849:def machine_use(home: Path, trunk: str | None = None) -> dict:
    scripts/closing.py:534:        rows = records.machine_use(sdlc._git(main, "show", f"{branch}:{rel}") or "")
    scripts/retro.py:1442:def _machine_use(found: list[dict]) -> dict:
    scripts/retro.py:1524:        "use": _machine_use(found),
    662:def _status(root: Path, capsys, monkeypatch) -> list[str]:
    670:def test_status_shows_each_kind_waiting(tmp_path, capsys, monkeypatch) -> None:
    722:def test_status_names_each_waits_cause(tmp_path, capsys, monkeypatch) -> None:

### Call 14

Command:
    sed -n 1,60p tests/test_gate_queue.py; sed -n 640,760p tests/test_gate_queue.py; sed -n 4515,4630p tests/test_board.py
Exit: 0
Output:
        other = cards["001-reopen-drafts"]["machine_wait"]
        assert (other["place"], other["kind"], other["cause"]) == (2, "agent", "unknown"), other
        assert "machine_wait" not in cards["002-draft-history"]


    @pytest.mark.portable
    def test_the_machine_lines_are_built_as_text() -> None:
        """359 R8: the card's line and the band's are built by `h()`, in the words the spec names."""
        _, script = _page_parts()
        assert re.search(r"function machineWait\(w\) \{", script)
        assert re.search(r"function machineLine\(m\) \{", script)
        assert "waiting for the machine: place " in script
        for words in ("slots full", "memory pressure", "cause unknown", "slots in use"):
            assert words in script, words
        body = re.search(r"function machineWait\(w\) \{(.*?)\n\}", script, re.S).group(1)
        assert "h(" in body and "innerHTML" not in body
        card = re.search(r"function card\(c\) \{(.*?)\n\}", script, re.S).group(1)
        assert "machineWait(c.machine_wait)" in card, "the card draws its wait"
        render = re.search(r"function render\(st\) \{(.*?)\n\}", script, re.S).group(1)
        assert "gateQueue(st.gate_queue, st.machine)" in render, "the strip is given the pool"

### Call 15

Command:
    grep -n "^import\|^from\|^def _whole\|^TICKET_KINDS" plugins/factory/scripts/factory.py scripts/factory_records.py | head -40; grep -n "^def test\|^def _" tests/test_hand_gate.py | head -60
Exit: 0
Output:
    641:def _on_main(root: Path, factory_toml: str | None) -> None:
    654:def _common(root: Path) -> Path:
    658:def _hold(script: str, *args: str) -> subprocess.Popen:
    666:def _stamp_check(root: Path, log: Path) -> None:
    674:def test_a_hand_gate_waits_for_a_factory_gates_slot(repo, capsys, monkeypatch, tmp_path, jobs):
    703:def test_the_slot_copies_are_the_factorys() -> None:
    714:def test_the_machine_copies_are_the_factorys(monkeypatch) -> None:
    726:def test_the_hand_gate_takes_a_gates_weight(repo, capsys, monkeypatch) -> None:
    768:def test_the_ui_copies_are_the_factorys(repo, text) -> None:
    783:def test_the_hand_gate_reads_the_machine_as_the_factory_does(repo, monkeypatch) -> None:
    805:def test_the_park_deadline_is_read_as_the_factory_does(repo) -> None:
    822:def test_a_hand_gate_gives_up_after_its_wait_and_records_nothing(
    847:def test_without_the_factory_the_hand_gate_takes_no_slot(repo, capsys, tmp_path) -> None:
    865:def test_a_killed_hand_gate_frees_its_slot(repo) -> None:
    887:def test_new_claims_a_number_while_a_hand_gate_waits(repo, tmp_path) -> None:
    925:def _factory_at(root: Path, stage: str) -> None:
    932:def test_the_hand_gate_gates_a_factory_run_at_test_alone(repo, capsys) -> None:
    947:def test_a_hand_gate_on_a_factory_run_is_counted_in_no_factory_figure(repo, capsys) -> None:
    963:def test_the_factorys_hand_build_is_sdlcs(repo) -> None:
    978:def _body(path: Path, name: str) -> str:

### Call 16

Command:
    sed -n 631,770p tests/test_hand_gate.py
Exit: 0
Output:
    UI_TABLES = [
        None,
        "",
        "ui = 3\n",
        "[ui]\n",
        '[ui]\nserve = "s {port}"\nshoot = "t {url} {out}"\npaths = ["web/"]\n',
        '[ui]\nserve = "s"\nshoot = "  "\npaths = ["web/"]\n',
        '[ui]\nserve = "s"\nshoot = "t"\npaths = []\npages = ["/", "/a b/"]\n',
        '[ui]\nserve = "s"\nshoot = "t"\npaths = ["web/", 3]\nwidths = [[390, 844]]\n',
        '[ui]\nserve = "s"\nshoot = "t"\npaths = ["web/"]\nwidths = [[0, 1]]\npages = "/"\n',
        '[ui]\nserve = "s"\nshoot = "t"\npaths = ["web/"]\nwidths = [[1, true]]\nurl = "u"\n',
        "[ui\n",
    ]


    @pytest.mark.portable
    @pytest.mark.parametrize("text", UI_TABLES)
    def test_the_ui_copies_are_the_factorys(repo, text) -> None:
        """143 R5: what ship's UI review reads of `[ui]` (complete, pages, widths, paths) is what
        the factory makes of the same base-branch table, and the page names its PNGs are under."""

### Call 17

Command:
    tail -40 tests/test_machine.py; sed -n 30,50p pyproject.toml; grep -n "class _Usage\|^_Usage\|def _step_change\|^STEPS\|^def _agent_change\|^def _entry" -A3 tests/test_machine.py | head -40
Exit: 0
Output:
    --
    581:def _entry(tmp_path: Path, monkeypatch, which: str, slots: int = 6) -> tuple[Path, list, Path]:
    582-    """A host ready for one of the agent sessions run outside a change: autopilot's planner, in a
    583-    live run's report folder, or the spec-writer on a seed's draft. The host, what each session
    584-    was told of its share, and the folder the session writes in."""
    --
    844:def _step_change(tmp_path: Path, monkeypatch, kind: str, slots: int = 6) -> tuple[Path, list, Path]:
    845-    """A change ready for a step of `kind`, its pool `slots`; what each run of its session or
    846-    `sdlc.py accept` told it of its share (`SDLC_CPUS`), one item a run; and the file its check
    847-    or build command adds what it was told to."""
    --
    884:STEPS = {
    885-    "gate": lambda root: factory.cmd_gate(root, "008"),
    886-    "land": lambda root: factory.cmd_gate(root, "008", True),
    887-    "land-build": lambda root: factory.cmd_gate(root, "008", True, build=True),
    --
    1288:class _Usage:
    1289-    def __init__(self, cpu: float, maxrss: int) -> None:
    1290-        self.ru_utime, self.ru_stime, self.ru_maxrss = cpu * 0.75, cpu * 0.25, maxrss
    1291-

### Call 18

Command:
    cat >> tests/test_machine.py <<'EOF'


    # ---------------------------------------------------------------- 366: admission by measured fit


    def _hist(step: str, level: str, cores: list[float]) -> list[dict]:
        return [{"step": step, "level": level, "cores": c, "at": "2026-12-14T00:00:00Z"} for c in cores]


    @pytest.mark.portable
    def test_measured_cores_is_the_ninetieth_percentile_of_recent_rows() -> None:
        """366 R1: the 90th percentile, by nearest rank, of the last `HISTORY_ROWS` rows of the
        step and level, each row's cores its `cores` or `cpu / wall`; rows of another step or level,
        with no wall, or that won't parse are skipped."""
        assert (factory.HISTORY_ROWS, factory.HISTORY_MIN) == (20, 5)
        rows = _hist("gate", "normal", [100.0] * 5)  # older than the last 20: dropped
        rows += _hist("gate", "normal", [float(n) for n in range(1, 21)])
        rows += _hist("gate", "land", [50.0] * 9) + _hist("agent", "normal", [60.0] * 9)
        rows += [{"step": "gate", "level": "normal", "cpu": 9.0, "wall": 0}, {"step": "gate"}, "x"]
        # 1..20: the 90th percentile by nearest rank is the 18th, 18.0.
        assert factory.measured_cores(rows, "gate", "normal") == 18.0
        assert factory.measured_cores(rows, "gate", "land") == 50.0
        by_wall = [{"step": "agent", "level": "land", "cpu": 3.0 * n, "wall": 3.0} for n in range(5)]
        assert factory.measured_cores(by_wall, "agent", "land") == 4.0


    @pytest.mark.portable
    def test_too_little_history_measures_nothing() -> None:
        """366 R1: fewer than `HISTORY_MIN` rows that count measure nothing."""
        rows = _hist("gate", "normal", [2.0] * 4) + _hist("gate", "land", [2.0] * 9)
        rows += [{"step": "gate", "level": "normal", "cpu": 1.0, "wall": 0.0}] * 3
        assert factory.measured_cores(rows, "gate", "normal") is None
        assert factory.measured_cores([], "gate", "normal") is None


    @pytest.mark.portable
    @pytest.mark.parametrize(("cores", "fixed", "want"), [
        (0.0, 7, 1),  # nothing measured still takes a slot
        (1.0, 7, 1),  # one slot's worth, on 10 cores and 10 slots
        (3.2, 7, 4),  # rounded up
        (500.0, 7, 7),  # more than the pool: never past the fixed weight
        (500.0, 1, 1),
    ])  # fmt: skip
    def test_a_fit_weight_never_exceeds_the_fixed_weight(monkeypatch, cores, fixed, want) -> None:
        """366 R2: `ceil(cores * slots / usable_cores())`, between 1 and the fixed weight."""
        monkeypatch.setattr(factory, "usable_cores", lambda: 10)
        assert factory.fit_weight(cores, 10, fixed) == want


    @pytest.mark.portable
    def test_cpu_of_reads_psi() -> None:
        """366 R3: `some avg10` of `CPU_PSI` or more is stalled; less is not; anything else None."""
        assert factory.CPU_PSI == 50.0
        text = "some avg10={} avg60=1.00 avg300=0.50 total=12345\nfull avg10=0.00 total=0\n"
        assert factory.cpu_of(text.format("50.00")) is True
        assert factory.cpu_of(text.format("49.99")) is False
        for bad in ("", "full avg10=90.00", "some avg10=x", "some avg60=1"):
            assert factory.cpu_of(bad) is None, bad


    def _loadavg(value):
        def read():
            if isinstance(value, Exception):
                raise value
            return (value, value, value)

        return read


    @pytest.mark.portable
    @pytest.mark.parametrize("case", ["switch", "no-getloadavg", "raises", "nan", "inf"])
    def test_cpu_reading_is_none_where_it_fails(monkeypatch, case) -> None:
        """366 R3: no reading under the suite's switch, with no `getloadavg` (Windows), when reading
        raises, or when the load is no finite number; else the load and whether CPU is stalled."""
        monkeypatch.delenv(factory.NO_CPU_READING, raising=False)
        monkeypatch.setattr(factory.os, "getloadavg", _loadavg(2.5), raising=False)
        monkeypatch.setattr(factory.sys, "platform", "darwin")
        assert factory.cpu_reading() == {"load": 2.5, "stalled": False}
        if case == "switch":
            monkeypatch.setenv(factory.NO_CPU_READING, "1")
        elif case == "no-getloadavg":
            monkeypatch.delattr(factory.os, "getloadavg")
        else:
            bad = {"raises": OSError("no"), "nan": float("nan"), "inf": float("inf")}[case]
            monkeypatch.setattr(factory.os, "getloadavg", _loadavg(bad))
        assert factory.cpu_reading() is None


    @pytest.mark.real_cpu
    def test_cpu_reading_runs_no_subprocess(monkeypatch) -> None:
        """366 R3: the reading is a syscall and, on Linux, a file: no subprocess, on this machine."""
        if not hasattr(os, "getloadavg"):
            pytest.skip("no load average on this platform")

        def refused(*a, **k):
            raise AssertionError("cpu_reading() started a subprocess")

        monkeypatch.setattr(factory.subprocess, "run", refused)
        monkeypatch.setattr(factory.subprocess, "Popen", refused)
        reading = factory.cpu_reading()
        assert reading is not None and reading["load"] >= 0 and isinstance(reading["stalled"], bool)


    def test_the_suite_reads_no_cpu() -> None:
        """366 R15: every test not marked `real_cpu` runs with `SDLC_NO_CPU_READING=1`, so no gate a
        test starts, in its process or a child, reads this machine's CPU."""
        assert os.environ.get(factory.NO_CPU_READING) == "1"
        assert factory.cpu_reading() is None
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "measured_cores or too_little or fit_weight or cpu_of or cpu_reading or reads_no_cpu" 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_machine.py::test_cpu_reading_is_none_where_it_fails[nan] - ...
    FAILED tests/test_machine.py::test_cpu_reading_is_none_where_it_fails[inf] - ...
    FAILED tests/test_machine.py::test_cpu_reading_runs_no_subprocess - Attribute...
    FAILED tests/test_machine.py::test_the_suite_reads_no_cpu - AttributeError: m...
    15 failed, 226 deselected, 1 warning in 1.49s

### Call 19

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "measured_cores or too_little or fit_weight or cpu_of or cpu_reading or reads_no_cpu" 2>&1 | tail -5
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed, 226 deselected in 0.23s

### Call 20

Command:
    cat >> tests/test_machine.py <<'EOF'


    def _history(root: Path) -> list[dict]:
        path = _common(root) / factory.MACHINE_HISTORY
        if not path.is_file():
            return []
        return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines()]


    @pytest.mark.parametrize("recorded", [True, False])
    def test_a_measured_block_adds_to_the_machine_history(tmp_path, monkeypatch, recorded) -> None:
        """366 R4: a block measured at both ends adds `{step, level, cores, at}` to the history in
        the git common dir, with or without a change `record`; the change's own use row is written
        as before."""
        root = _repo(tmp_path)
        record = tmp_path / "change"
        (record / "runs").mkdir(parents=True)
        _fake_resource(monkeypatch, [_Usage(10.0, 1), _Usage(14.0, 1)])
        clock = iter([100.0, 102.0])
        real = factory.time.monotonic
        monkeypatch.setattr(factory, "_use_start", lambda: (factory._children_usage(), next(clock),
                                                            factory._utc_now()))  # fmt: skip
        monkeypatch.setattr(factory.time, "monotonic", lambda: real())
        machine = factory.machine_of(4)
        with factory.machine_slots(root, machine, "008-x", "gate", "land",
                                   record=record if recorded else None):  # fmt: skip
            monkeypatch.setattr(factory.time, "monotonic", lambda: next(clock))
        monkeypatch.setattr(factory.time, "monotonic", real)
        [row] = _history(root)
        assert set(row) == {"step", "level", "cores", "at"}, row
        assert (row["step"], row["level"], row["cores"]) == ("gate", "land", 2.0), row
        datetime.strptime(row["at"], "%Y-%m-%dT%H:%M:%SZ")
        assert len(_use_rows(record)) == (1 if recorded else 0)


    def test_history_trim_keeps_recent_rows_per_step(tmp_path, monkeypatch) -> None:
        """366 R4: past `HISTORY_BYTES` the history is rewritten keeping the last `HISTORY_ROWS`
        rows of each `(step, level)`, in order."""
        root = _repo(tmp_path)
        where = _common(root)
        rows = _hist("gate", "normal", [float(n) for n in range(30)])
        rows += _hist("agent", "normal", [float(n) for n in range(3)])
        rows += _hist("gate", "land", [float(n) for n in range(25)])
        (where / factory.MACHINE_HISTORY).write_text("".join(json.dumps(r) + "\n" for r in rows))
        monkeypatch.setattr(factory, "HISTORY_BYTES", 100)
        factory._append_history(where, _hist("agent", "normal", [9.0])[0])
        kept = _history(root)
        by = {}
        for r in kept:
            by.setdefault((r["step"], r["level"]), []).append(r["cores"])
        assert by[("gate", "normal")] == [float(n) for n in range(10, 30)]
        assert by[("gate", "land")] == [float(n) for n in range(5, 25)]
        assert by[("agent", "normal")] == [0.0, 1.0, 2.0, 9.0]
        assert not list(where.glob(".sdlc-factory-tmp-*"))


    def test_a_history_that_cannot_be_written_never_stops_a_step(tmp_path, monkeypatch) -> None:
        """366 R4: a history write that fails writes nothing and raises nothing: the step runs and
        its change's use row is written exactly as before."""
        root = _repo(tmp_path)
        record = tmp_path / "change"
        (record / "runs").mkdir(parents=True)
        _fake_resource(monkeypatch, [_Usage(1.0, 1), _Usage(3.0, 1)])
        real = factory._record_write

        def write(path, text, append=False):
            if Path(path).name == factory.MACHINE_HISTORY:
                raise PermissionError(path)
            return real(path, text, append)

        monkeypatch.setattr(factory, "_record_write", write)
        ran = []
        with factory.machine_slots(root, factory.machine_of(4), "008-x", "gate", record=record):
            ran.append(1)
        assert ran and _history(root) == []
        [row] = _use_rows(record)
        assert row["cpu"] == 2.0 and row["step"] == "gate", row
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "machine_history or history_trim or history_that" 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_measured_block_adds_to_the_machine_history[True]
    FAILED tests/test_machine.py::test_a_measured_block_adds_to_the_machine_history[False]
    FAILED tests/test_machine.py::test_history_trim_keeps_recent_rows_per_step - ...
    3 failed, 1 passed, 241 deselected in 0.45s

### Call 21

Command:
    grep -n "_use_end(record, measured, used)" plugins/factory/scripts/factory.py
Exit: 0
Output:
    5497:            _use_end(record, measured, used)
    5589:            _use_end(record, measured, used)

### Call 22

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    s=s.replace("_use_end(record, measured, used)","_use_end(record, measured, used, where)")
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "machine_history or history_trim or history_that" 2>&1 | tail -5
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 241 deselected in 0.32s

### Call 23

Command:
    echo "cpus=$SDLC_CPUS" && uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_machine.py tests/test_gate_queue.py 2>&1 | tail -5
Exit: 0
Output:
    cpus=1
    ........................................................................ [ 49%]
    ........................................................................ [ 74%]
    ........................................................................ [ 99%]
    ..                                                                       [100%]
    290 passed in 88.84s (0:01:28)

### Call 24

Command:
    sed -n 837,955p tests/test_machine.py
Exit: 0
Output:
        root = _agent_change(tmp_path, monkeypatch, 6)
        monkeypatch.setattr(factory, "usable_cores", lambda: 18)
        monkeypatch.setenv("SDLC_CPUS", "77")
        seen, real = [], factory.subprocess.run

        def run(argv, *a, **k):
            if argv[0] != "claude":
                return real(argv, *a, **k)
            seen.append(k["env"]["SDLC_CPUS"])
            return subprocess.CompletedProcess(argv, 0, "", "")

        monkeypatch.setattr(factory.subprocess, "run", run)
        for kind in ("agent", "ui-agent"):
            with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME, kind):
                factory._claude(["claude"], root)
        assert seen == ["3", "6"]


    def test_an_accept_past_the_wait_records_nothing(tmp_path, capfd, monkeypatch) -> None:
        """R8: `accept` and `precheck` past the wait refuse, with no attempt, landing step or ready

### Call 25

Command:
    grep -n "    where = _slot_dir(root)$" plugins/factory/scripts/factory.py; grep -n "^# The machine's share each step is given" plugins/factory/scripts/factory.py
Exit: 0
Output:
    4315:    where = _slot_dir(root)
    4348:    where = _slot_dir(root)
    5482:    where = _slot_dir(root)
    6249:    where = _slot_dir(root)
    7245:    where = _slot_dir(root)
    5602:# The machine's share each step is given (237, 355 R11), by `child_env()`: `SDLC_CPUS`, the

### Call 26

Command:
    cat > /tmp/366-body.py <<'EOF'
        where = _slot_dir(root)
        limit = SLOT_WAIT if wait is None else wait
        slots, jobs = machine["slots"], machine["gate_jobs"]
        weight = step_weight(kind, slots, jobs)
        need = max(0, weight - held)
        used = {
            "step": step or ("agent" if kind == "ui-agent" else kind),
            "kind": "agent" if kind == "ui-agent" else kind, "level": level,
            "share": machine_share(weight, slots), "weight": need, "nested": held, "pool": slots,
            "admitted": "weight",
        }  # fmt: skip
        # Its mode, decided once as it enters (366 R5): `fit` only with a measure for its step and
        # level and a CPU reading now; else `weight`, today's, with no CPU read past this one.
        cores = None
        if where is not None and need > 0:
            cores = measured_cores(_history_rows(where), used["step"], level)
            if cores is not None and _read_cpu() is None:
                cores = None
        fixed_need = need
        if cores is not None:
            need = max(0, fit_weight(cores, slots, weight) - held)
            used.update(weight=need, admitted="fit")
        if where is None or need == 0:
            measured = _use_start()
            try:
                yield None, 0.0
            finally:
                _use_end(record, measured, used, where)
            return
        kind = "agent" if kind == "ui-agent" else kind
        what = _slots_text(kind, need)
        start, fds, taken, token, ticket_fd = time.monotonic(), [], None, None, None
        hold_token, hold_fd, since = None, None, _utc_now()
        # The seconds waited under each cause, each poll's time charged to the cause it decided.
        spent, cause, mark = {"slots": 0.0, "memory": 0.0, "cpu": 0.0}, None, start

        def charge(now_cause: str | None) -> None:
            nonlocal cause, mark
            now = time.monotonic()
            if now_cause or cause:
                spent[now_cause or cause] += now - mark
            mark = now
            if now_cause and now_cause != cause:
                cause = now_cause
                _note_cause(where, token, now_cause)

        def row(took: bool) -> None:
            if record is not None:
                _append_wait(record, {
                    "step": step or kind, "kind": kind, "since": since, "until": _utc_now(),
                    "pool": round(spent["slots"] + spent["cpu"], 1),
                    "memory": round(spent["memory"], 1), "took": took,
                })  # fmt: skip

        try:
            for k in range(slots):
                fds.append(os.open(where / SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT, 0o644))
            dependents = gate_dependents(root, change)
            token, ticket_fd = _take_ticket(where, change, level, dependents, kind, need)
            said = short_said = cpu_said = False
            told = None
            while taken is None:
                queue = gate_queue_at(where, token)
                place = next(i for i, t in enumerate(queue) if t["token"] == token)
                taken, free = _take_place(fds, queue, token, slots, jobs, held > 0)
                if taken is None and not said and time.monotonic() - start < SLOT_GRACE:
                    time.sleep(SLOT_GRACE_POLL)
                    continue
                # A step behind the head reads memory too while it could take a free slot (317, 355
                # R10): under pressure the head lets its slots go, and the true reason to wait is
                # memory. A gate with no turn free could take none, so it waits on the slot.
                mine = slot_pick(kind, need, set(free), slots, jobs)
                if (taken is not None or mine) and _read_memory(where):
                    for k in taken or []:
                        _unlock(fds[k])
                    taken = None
                    charge("memory")
                    if not short_said:
                        print(f"{change}: waiting for memory (the machine reports memory pressure)",
                              file=sys.stderr, flush=True)  # fmt: skip
                        short_said = True
                    if time.monotonic() - start >= limit:
                        charge(None)
                        row(False)
                        raise MemoryWaitExpired(round(time.monotonic() - start, 1))
                    time.sleep(MEMORY_POLL)
                    continue
                # Admitted by fit, its cores must fit too, read where memory is (366 R6, R9).
                if cores is not None and (taken is not None or mine):
                    reading = _read_cpu()
                    if reading is None:
                        # No reading now: the fixed weight for the rest of the wait (R8).
                        for k in taken or []:
                            _unlock(fds[k])
                        taken, cores, need = None, None, fixed_need
                        used.update(weight=need, admitted="weight")
                        what = _slots_text(kind, need)
                        _note_ticket(where, token, weight=need)
                        continue
                    busy = _cpu_busy(where, reading, slots, change if held > 0 else None)
                    if busy is not None and (reading["stalled"] or busy + cores > usable_cores()):
                        for k in taken or []:
                            _unlock(fds[k])
                        taken = None
                        charge("cpu")
                        if not cpu_said:
                            print(f"{change}: waiting for cores ({busy:.1f} of {usable_cores()} in "
                                  f"use, this step needs {cores:.1f})", file=sys.stderr,
                                  flush=True)  # fmt: skip
                            cpu_said = True
                        if time.monotonic() - start >= limit:
                            charge(None)
                            row(False)
                            bare = what.split(" ", 1)[1] if need == 1 else what
                            raise SlotWaitExpired(round(time.monotonic() - start, 1), bare)
                        time.sleep(CPU_POLL)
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
                    if time.monotonic() - start >= limit:
                        charge(None)
                        row(False)
                        bare = what.split(" ", 1)[1] if need == 1 else what
                        raise SlotWaitExpired(round(time.monotonic() - start, 1), bare)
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
                               where / HOLD_LOCK.format(hold_token), hold_fd)  # fmt: skip
                for k in taken:
                    _unlock(fds[k])
        finally:
            if token is not None:
                _drop_ticket(where, token, ticket_fd)
            for fd in fds:
                os.close(fd)


    def _read_cpu() -> dict | None:
        """`cpu_reading()`, with a stand-in's or a failing reading's answer checked: a dict with a
        finite number `load` and a bool `stalled`, else None (366 R3, R5, R8)."""
        try:
            reading = cpu_reading()
        except Exception:  # any failure to read is no reading, never a failed step
            return None
        if not isinstance(reading, dict):
            return None
        load, stalled = reading.get("load"), reading.get("stalled")
        if isinstance(load, bool) or not isinstance(load, int | float) or load != load:
            return None
        if load in (float("inf"), float("-inf")) or not isinstance(stalled, bool):
            return None
        return {"load": float(load), "stalled": stalled}


    def _cpu_busy(where: Path, reading: dict, slots: int, own: str | None) -> float | None:
        """The cores in use now, for a step admitted by fit (366 R6, R7): the larger of the load and
        the cores every other live hold declares (`read_hold()`'s, an older writer's estimated from
        its weight, R12). None while no other live hold exists: a lone step never waits on CPU.
        `own`, a change whose holds are its caller's (a check inside its agent's session), is left
        out of both."""
        head, tail = HOLD_NAME.split("{}")
        total, found = 0.0, False
        try:
            paths = sorted(where.glob(HOLD_GLOB))
        except OSError:
            paths = []
        for path in paths:
            token = <redacted> : -len(tail)]
            if not _ticket_alive(where / HOLD_LOCK.format(token)):
                continue
            try:
                hold = read_hold(path.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError):
                hold = None
            if hold is None or (own is not None and hold["change"] == own):
                continue
            found = True
            cores = hold["cores"]
            total += cores if cores is not None else usable_cores() * hold["weight"] / max(1, slots)
        return max(reading["load"], total) if found else None


    EOF
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    lines=open(p).read().split("\n")
    # lines are 1-indexed: body starts at 5482, ends before 5602 ("# The machine's share ...")
    start=5482-1; end=5602-1
    body=open('/tmp/366-body.py').read().rstrip("\n").split("\n")
    new=lines[:start]+body+["",""]+lines[end:]
    open(p,'w',newline="\n").write("\n".join(new))
    EOF
    sed -n 5475,5485p plugins/factory/scripts/factory.py; grep -n "^# The machine's share each step" -B4 plugins/factory/scripts/factory.py
Exit: 0
Output:
        What it publishes (359), none of which changes when the step starts: its ticket's `cause`
        each time the reason it waits changes (R2), each memory reading (R5), a hold for as long as
        it holds its slots (R4), and, for `step` (the command, `kind` when not given) with a change
        folder `record`, the wait's row once it waited past the grace, taken or run out (R10).
        And, with a `record`, what the block used once it held it, on every way out of it (360 R1,
        R3), by `_use_end()`: a wait that ran out held nothing and writes none (R4). Measuring adds
        no wait and no lock, and changes no weight, share or slot taken (R6)."""
        where = _slot_dir(root)
        limit = SLOT_WAIT if wait is None else wait
        slots, jobs = machine["slots"], machine["gate_jobs"]
        weight = step_weight(kind, slots, jobs)
    5686-        total += cores if cores is not None else usable_cores() * hold["weight"] / max(1, slots)
    5687-    return max(reading["load"], total) if found else None
    5688-
    5689-
    5690:# The machine's share each step is given (237, 355 R11), by `child_env()`: `SDLC_CPUS`, the

### Call 27

Command:
    grep -n "_whole\b\|_whole(" plugins/factory/scripts/factory.py | head; grep -n "_whole(" scripts/factory_records.py | head
Exit: 0
Output:
    1957:def _whole(value: object) -> bool:
    1976:        or not _whole(data.get("weight"))
    1979:        or not all(_whole(k) for k in slots)
    2037:    return value if _whole(value) and value >= 0 else None

### Call 28

Command:
    python3 - <<'EOF'
    import ast
    fp='plugins/factory/scripts/factory.py'; rp='scripts/factory_records.py'
    ft=open(fp).read(); rt=open(rp).read()
    def seg(text,name):
        for n in ast.parse(text).body:
            if getattr(n,'name',None)==name: return ast.get_source_segment(text,n)
    new=seg(ft,'read_hold'); old=seg(rt,'read_hold')
    assert old in rt
    rt=rt.replace(old,new)
    rt=rt.replace('TICKET_CAUSES = ("slots", "memory")','TICKET_CAUSES = ("slots", "memory", "cpu")')
    anchor='MACHINE_USE = Path("runs") / "machine-use.jsonl"\n'
    assert rt.count(anchor)==1
    rt=rt.replace(anchor, anchor+'# How a hold was admitted (366 R12): by its measured fit, or by its fixed weight.\nADMISSIONS = ("fit", "weight")\n')
    open(rp,'w',newline="\n").write(rt)
    EOF
    grep -n "TICKET_CAUSES = \|^ADMISSIONS" scripts/factory_records.py; sed -n 1810,1830p scripts/factory_records.py
Exit: 0
Output:
    TICKET_NAME = "sdlc-factory-gate-ticket-{}.json"
    TICKET_LOCK = "sdlc-factory-gate-ticket-{}.lock"
    TICKET_GLOB = "sdlc-factory-gate-ticket-*.json"
    URGENT_FILE = "sdlc-factory-gate-urgent.json"
    URGENT_AFTER = 30 * 60
    QUEUE_LEVELS = ("land", "urgent", "normal")
    TICKET_KINDS = ("gate", "accept", "agent")
    # Why a waiting step waits (359 R2): its slots not free, or free with the machine short of memory.
    TICKET_CAUSES = ("slots", "memory", "cpu")
    GATE_SHARE = (3, 4)
    STEP_KINDS = ("gate", "accept", "agent", "ui-agent")


    def read_ticket(text: str) -> dict | None:
        """`factory.py`'s `read_ticket()`: a ticket's fields, or None for one that won't read; one
        without `kind` and `weight` is one gate slot, and its `cause` None unless `TICKET_CAUSES`."""
        try:
            data = json.loads(text)
        except ValueError:
            return None

### Call 29

Command:
    python3 - <<'EOF'
    rp='scripts/factory_records.py'
    rt=open(rp).read()
    rt=rt.replace("# Why a waiting step waits (359 R2): its slots not free, or free with the machine short of memory.\nTICKET_CAUSES","# Why a waiting step waits (359 R2): its slots not free, free with the machine short of memory,\n# or free with its cores not fitting (366 R6).\nTICKET_CAUSES")
    open(rp,'w',newline="\n").write(rt)
    EOF
    uv run --group dev pytest -q tests/test_modules.py -k "machine or shared_name" 2>&1 | tail -3
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 142 deselected in 0.28s

### Call 30

Command:
    cat >> tests/test_machine.py <<'EOF'


    def _seed(root: Path, step: str, level: str, cores: float, n: int = 6) -> None:
        """Give `(step, level)` `n` runs of `cores` each in the machine's history."""
        path = _common(root) / factory.MACHINE_HISTORY
        with path.open("a", encoding="utf-8", newline="\n") as f:
            f.writelines(json.dumps(r) + "\n" for r in _hist(step, level, [cores] * n))


    def _readings(monkeypatch, *values) -> list:
        """Stand `cpu_reading()` in with `values` in turn, the last kept; a load, None, an exception
        (raised) or a whole reading. What was read, one item a reading."""
        read: list = []
        queue = list(values)

        def reading():
            value = queue.pop(0) if len(queue) > 1 else queue[0]
            read.append(value)
            if isinstance(value, Exception):
                raise value
            if isinstance(value, int | float):
                return {"load": float(value), "stalled": False}
            return value

        monkeypatch.setattr(factory, "cpu_reading", reading)
        return read


    def _fit_pool(tmp_path: Path, monkeypatch) -> tuple[Path, dict]:
        """A pool of 10 slots on 10 cores, its waits short, and nothing measured yet."""
        root = _repo(tmp_path)
        monkeypatch.setattr(factory, "usable_cores", lambda: 10)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.5)
        monkeypatch.setattr(factory, "CPU_POLL", 0.05)
        return root, factory.machine_of(10)


    def _mine(root: Path, change: str) -> dict:
        [hold] = [h for h in _holds(root) if h["change"] == change]
        return hold


    @pytest.mark.parametrize("case", ["no history", "too little", "no reading", "raises"])
    def test_without_a_measure_or_a_reading_a_step_admits_by_fixed_weight(
        tmp_path, monkeypatch, capsys, case
    ) -> None:
        """366 R5: with no measure for its step and level, or no CPU reading as it enters, a step
        takes its fixed weight as today, holds it `by weight`, and reads no CPU past its entry."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        if case != "no history":
            _seed(root, "gate", "normal", 2.0, 4 if case == "too little" else 6)
        _seed(root, "gate", "land", 2.0)
        value = {"no reading": None, "raises": OSError("no reading")}.get(case, 9.0)
        read = _readings(monkeypatch, value)
        with factory.machine_slots(root, machine, "008-x", "gate") as (slot, waited):
            hold = _mine(root, "008-x")
        assert (slot, waited) == (0, 0.0)
        assert hold["weight"] == 7 and hold["admitted"] == "weight", hold
        assert hold["cores"] == factory.machine_share(7, 10), hold
        assert len(read) == (1 if case in ("no reading", "raises") else 0), read
        assert "cores" not in capsys.readouterr().err


    def test_a_step_starts_when_its_cores_fit(tmp_path, monkeypatch) -> None:
        """366 R6: admitted by fit, a step's ticket and slots are its fit weight, and it starts at
        once while the load, or the cores the live holds declare, plus its own fit the cores."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        _seed(root, "gate", "normal", 2.0)
        _readings(monkeypatch, 3.0)
        with (
            factory.machine_slots(root, machine, "001-other", "agent"),
            factory.machine_slots(root, machine, "008-x", "gate") as (slot, waited),
        ):
            hold = _mine(root, "008-x")
        assert waited == 0.0 and slot == 0
        assert (hold["weight"], hold["admitted"], hold["cores"]) == (2, "fit", 2.0), hold
        assert len(hold["slots"]) == 2


    def test_a_step_waits_while_its_cores_dont_fit(tmp_path, monkeypatch, capsys) -> None:
        """366 R6: with another step holding, a step whose cores don't fit lets its slots go, says
        `cpu` on its ticket, says so once, reads again every `CPU_POLL`, and starts once they fit;
        a stalled CPU waits as a full one does."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        _seed(root, "gate", "normal", 2.0)
        stalled = {"load": 0.0, "stalled": True}
        read = _readings(monkeypatch, 1.0, 9.5, stalled, 9.5, 1.0)
        noted, real = [], factory._note_cause
        monkeypatch.setattr(factory, "_note_cause",
                            lambda w, t, c: noted.append(c) or real(w, t, c))  # fmt: skip
        with (
            factory.machine_slots(root, machine, "001-other", "agent"),
            factory.machine_slots(root, machine, "008-x", "gate") as (slot, waited),
        ):
            hold = _mine(root, "008-x")
        assert waited > 0 and slot == 0 and hold["admitted"] == "fit", hold
        assert len(read) == 5 and noted == ["cpu"], (read, noted)
        err = capsys.readouterr().err
        assert err.count("008-x: waiting for cores (9.5 of 10 in use, this step needs 2.0)") == 1, err


    def test_a_lone_step_never_waits_on_cpu(tmp_path, monkeypatch) -> None:
        """366 R7: with no other live hold in the pool, a step admitted by fit starts whatever the
        reading says: load from outside the factory never holds it back."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        _seed(root, "gate", "normal", 2.0)
        _readings(monkeypatch, {"load": 100.0, "stalled": True})
        with factory.machine_slots(root, machine, "008-x", "gate") as (_, waited):
            hold = _mine(root, "008-x")
        assert waited == 0.0 and hold["admitted"] == "fit", hold


    def test_a_reading_that_fails_mid_wait_falls_back_to_the_fixed_weight(
        tmp_path, monkeypatch
    ) -> None:
        """366 R8: a step admitted by fit whose reading fails while it waits rewrites its ticket to
        its fixed weight and takes that, by weight, and never reads CPU again."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        _seed(root, "gate", "normal", 2.0)
        read = _readings(monkeypatch, 1.0, 9.5, None, 1.0)
        weights, real = [], factory.gate_queue_at

        def queue(where, mine=None):
            got = real(where, mine)
            weights.extend(t["weight"] for t in got if t["token"] == mine)
            return got

        monkeypatch.setattr(factory, "gate_queue_at", queue)
        with (
            factory.machine_slots(root, machine, "001-other", "agent"),
            factory.machine_slots(root, machine, "008-x", "gate") as (_, waited),
        ):
            hold = _mine(root, "008-x")
        assert waited > 0
        assert (hold["weight"], hold["admitted"]) == (7, "weight"), hold
        assert hold["cores"] == factory.machine_share(7, 10), hold
        assert weights[0] == 2 and weights[-1] == 7, weights
        assert read == [1.0, 9.5, None], read


    def test_a_cpu_wait_keeps_the_queue_order(tmp_path, monkeypatch) -> None:
        """366 R9: a step behind the head reads CPU while it could take free slots of its own, and
        is never given the head's claim: with the head owed every free slot it waits on the slots,
        whatever the reading, and with slots of its own it waits on the cores."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        _seed(root, "gate", "normal", 2.0)
        where = _common(root)
        with ExitStack() as stack:
            stack.enter_context(factory.machine_slots(root, machine, "001-other", "agent"))  # slot 9
            fds = [os.open(where / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT)
                   for k in range(4, 9)]  # fmt: skip
            for fd in fds:
                stack.callback(os.close, fd)
                assert factory._try_lock(fd)
            head = factory._take_ticket(where, "002-head", "land", 0, "gate", 7)
            stack.callback(factory._drop_ticket, where, *head)
            read = _readings(monkeypatch, 0.0)
            noted, real = [], factory._note_cause
            monkeypatch.setattr(factory, "_note_cause",
                                lambda w, t, c: noted.append(c) or real(w, t, c))  # fmt: skip
            # The head, a landing's gate of 7, is owed slots 0 to 3: nothing is left for this one.
            with pytest.raises(factory.SlotWaitExpired), factory.machine_slots(root, machine, "008-x"):
                raise AssertionError("it took the head's claim")
            assert noted == ["slots"] and len(read) == 1, (noted, read)
            # A head that is an agent claims slot 3 alone: this one may take 0 to 2, so it reads CPU.
            factory._note_ticket(where, head[0], kind="agent", weight=1)
            noted.clear()
            _readings(monkeypatch, 0.0, 9.5)
            with pytest.raises(factory.SlotWaitExpired), factory.machine_slots(root, machine, "008-x"):
                raise AssertionError("its cores fitted")
            assert noted == ["cpu"], noted


    def test_a_cpu_wait_past_its_limit_is_a_slot_wait(tmp_path, monkeypatch) -> None:
        """366 R11: a CPU wait runs on the slot wait's clock; past it, `SlotWaitExpired` (never a
        memory wait), holding nothing, and its wait row counts the seconds under `pool`."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        _seed(root, "gate", "normal", 2.0)
        _readings(monkeypatch, 1.0, 9.5)
        record = tmp_path / "change"
        with factory.machine_slots(root, machine, "001-other", "agent"):
            with (
                pytest.raises(factory.SlotWaitExpired) as e,
                factory.machine_slots(root, machine, "008-x", record=record, step="gate"),
            ):
                raise AssertionError("it ran")
            assert [h["change"] for h in _holds(root)] == ["001-other"]
        assert not isinstance(e.value, factory.MemoryWaitExpired)
        assert "gate slots came free" in str(e.value)
        [row] = _rows(record)
        assert row["took"] is False and row["pool"] >= 0.4 and row["memory"] == 0, row


    @pytest.mark.parametrize("kind", ["gate", "agent"])
    def test_a_step_admitted_by_fit_is_told_its_fixed_share(tmp_path, capfd, monkeypatch, kind):
        """366 R10: a step admitted by fit is told the fixed weight's share in `SDLC_CPUS`, as one
        admitted by weight is."""
        root, told, seen = _step_change(tmp_path, monkeypatch, kind)
        monkeypatch.setattr(factory, "usable_cores", lambda: 18)
        monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
        _seed(root, kind, "normal", 1.0)
        _readings(monkeypatch, 0.0)
        holds, real = [], factory._take_hold
        monkeypatch.setattr(factory, "_take_hold", lambda w, h: holds.append(h) or real(w, h))
        STEPS[kind](root)
        assert _ran(told, seen) == [SHARES[kind]], capfd.readouterr()
        assert [h["admitted"] for h in holds] == ["fit"], holds


    def test_a_hold_says_how_it_was_admitted(tmp_path, monkeypatch) -> None:
        """366 R12: a hold carries `admitted` and `cores` (the measure under fit, the share under
        weight); a use row carries `admitted`; a hold an older writer left reads `by weight`, its
        cores estimated from its weight."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        record = tmp_path / "change"
        (record / "runs").mkdir(parents=True)
        _seed(root, "gate", "normal", 3.0)
        _readings(monkeypatch, 0.0)
        with factory.machine_slots(root, machine, "008-x", "gate", record=record):
            fit = _mine(root, "008-x")
        with factory.machine_slots(root, machine, "008-x", "agent", record=record):
            by_weight = _mine(root, "008-x")
        assert (fit["admitted"], fit["cores"], fit["weight"]) == ("fit", 3.0, 3), fit
        assert (by_weight["admitted"], by_weight["cores"]) == ("weight", 1), by_weight
        if _use_rows(record):  # no accounting on this platform writes none (360 R5)
            assert [r["admitted"] for r in _use_rows(record)] == ["fit", "weight"]
        old = {"change": "009-old", "kind": "gate", "step": "gate", "weight": 4, "slots": [0, 1, 2, 3],
               "since": 1.0}  # fmt: skip
        for mod in (factory, RECORDS):
            got = mod.read_hold(json.dumps(old))
            assert (got["admitted"], got["cores"]) == ("weight", None), got
            odd = mod.read_hold(json.dumps({**old, "admitted": "x", "cores": "2"}))
            assert (odd["admitted"], odd["cores"]) == ("weight", None), odd
        where = _common(root)
        (where / factory.HOLD_NAME.format("1-old")).write_text(json.dumps(old))
        fd = os.open(where / factory.HOLD_LOCK.format("1-old"), os.O_RDWR | os.O_CREAT)
        try:
            assert factory._try_lock(fd)
            # 10 cores times 4 of 10 slots: 4.0, over a load of 1.0.
            assert factory._cpu_busy(where, {"load": 1.0, "stalled": False}, 10, None) == 4.0
        finally:
            os.close(fd)
    EOF
    grep -n "^RECORDS" tests/test_machine.py; uv run --group dev pytest -q tests/test_machine.py -k "admits_by_fixed or cores_fit or cores_dont or lone_step or mid_wait or queue_order or past_its_limit or fixed_share or how_it_was" 2>&1 | tail -30
Exit: 0
Output:
                monkeypatch.setattr(factory, "_note_cause",
                                    lambda w, t, c: noted.append(c) or real(w, t, c))  # fmt: skip
                # The head, a landing's gate of 7, is owed slots 0 to 3: nothing is left for this one.
                with pytest.raises(factory.SlotWaitExpired), factory.machine_slots(root, machine, "008-x"):
                    raise AssertionError("it took the head's claim")
    >           assert noted == ["slots"] and len(read) == 1, (noted, read)
    E           AssertionError: (['slots'], [0.0, 0.0, 0.0])
    E           assert (['slots'] == ['slots']
    E
    E             Use -v to get more diff and 3 == 1)
    E            +  where 3 = len([0.0, 0.0, 0.0])

    tests/test_machine.py:2562: AssertionError
    ----------------------------- Captured stderr call -----------------------------
    008-x: waiting for 2 gate slots (6 of 10 in use)
    008-x: place 2 in line for 2 gate slots (normal; 0 open changes wait on it; waited 0s)
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_reading_that_fails_mid_wait_falls_back_to_the_fixed_weight
    FAILED tests/test_machine.py::test_a_cpu_wait_keeps_the_queue_order - Asserti...
    2 failed, 11 passed, 245 deselected in 2.94s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "mid_wait" 2>&1 | grep -E "Error|assert" | head -20
Exit: 0
Output:
            assert waited > 0
            assert (hold["weight"], hold["admitted"]) == (7, "weight"), hold
            assert hold["cores"] == factory.machine_share(7, 10), hold
    >       assert weights[0] == 2 and weights[-1] == 7, weights
    E       AssertionError: [1, 2, 2, 7]
    E       assert (1 == 2)
    tests/test_machine.py:2535: AssertionError

### Call 32

Command:
    python3 - <<'EOF'
    p='tests/test_machine.py'
    s=open(p).read()
    s=s.replace('''        weights.extend(t["weight"] for t in got if t["token"] == mine)''','''        weights.extend(t["weight"] for t in got if t["change"] == "008-x")''')
    old_start=s.index('        read = _readings(monkeypatch, 0.0)\n        noted, real = [], factory._note_cause\n        monkeypatch.setattr(factory, "_note_cause",\n                            lambda w, t, c: noted.append(c) or real(w, t, c))  # fmt: skip\n        # The head, a landing')
    old_end=s.index('        assert noted == ["cpu"], noted\n', old_start)+len('        assert noted == ["cpu"], noted\n')
    new='''        noted, real = [], factory._note_cause
            monkeypatch.setattr(factory, "_note_cause",
                                lambda w, t, c: noted.append(c) or real(w, t, c))  # fmt: skip
            # The head, a landing's gate of 7, is owed slots 0 to 3, the only ones free: this one
            # takes none of them, though its cores fit, and though they don't.
            for load, cause in ((0.0, "slots"), (9.5, "cpu")):
                noted.clear()
                read = _readings(monkeypatch, 0.0, load)
                with (
                    pytest.raises(factory.SlotWaitExpired),
                    factory.machine_slots(root, machine, "008-x"),
                ):
                    raise AssertionError("it took the head's claim")
                assert noted == [cause] and len(read) > 1, (noted, read)
                assert [h["change"] for h in _holds(root)] == ["001-other"]
    '''
    s=s[:old_start]+new+s[old_end:]
    s=s.replace('''    """366 R9: a step behind the head reads CPU while it could take free slots of its own, and
        is never given the head's claim: with the head owed every free slot it waits on the slots,
        whatever the reading, and with slots of its own it waits on the cores."""''','''    """366 R9: a step behind the head reads CPU while it could take a free slot, as it reads
        memory, and is never given the head's claim: it waits on the slots while its cores fit and on
        the cores while they don't, and takes nothing either way."""''')
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "admits_by_fixed or cores_fit or cores_dont or lone_step or mid_wait or queue_order or past_its_limit or fixed_share or how_it_was" 2>&1 | tail -3
Exit: 0
Output:
    .............                                                            [100%]
    13 passed, 245 deselected in 3.46s

### Call 33

Command:
    cp plugins/factory/scripts/factory.py /tmp/366-factory.bak && python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    a='if busy is not None and (reading["stalled"] or busy + cores > usable_cores()):'
    assert a in s
    s=s.replace(a,'if False:')
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "cores_dont or queue_order or past_its_limit" 2>&1 | tail -4; cp /tmp/366-factory.bak plugins/factory/scripts/factory.py && git diff --stat -- plugins/factory/scripts/factory.py
Exit: 0
Output:
    FAILED tests/test_machine.py::test_a_step_waits_while_its_cores_dont_fit - As...
    FAILED tests/test_machine.py::test_a_cpu_wait_keeps_the_queue_order - Asserti...
    FAILED tests/test_machine.py::test_a_cpu_wait_past_its_limit_is_a_slot_wait
    3 failed, 255 deselected in 1.51s
     plugins/factory/scripts/factory.py | 342 ++++++++++++++++++++++++++++++++++---
     1 file changed, 322 insertions(+), 20 deletions(-)

### Call 34

Command:
    uv run --group dev pytest -q tests/test_modules.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 50%]
    ........................................................................ [100%]
    144 passed in 18.11s

### Call 35

Command:
    grep -n "^def _common\|^def _repo\|^def _until\|^from\|^import" tests/test_gate_queue.py | head; grep -n "def _machine_at" -A25 scripts/sdlc.py | head -40
Exit: 0
Output:
    3598-    text = _git(home, "show", f"refs/heads/{trunk}:{FACTORY_CONFIG.as_posix()}") or ""
    3599-    try:
    3600-        data = tomllib.loads(text)
    3601-    except tomllib.TOMLDecodeError:
    3602-        data = {}
    3603-    jobs = data.get("gate_jobs", GATE_JOBS_DEFAULT)
    3604-    if not isinstance(jobs, int) or isinstance(jobs, bool) or jobs < 1:
    3605-        jobs = GATE_JOBS_DEFAULT
    3606-    table = data.get("machine")
    3607-    slots = table.get("slots") if isinstance(table, dict) else None
    3608-    if not isinstance(slots, int) or isinstance(slots, bool) or slots < 1:
    3609-        slots = usable_cores()
    3610-    slots = max(1, slots)
    3611-    weight = factory_records.step_weight("gate", slots, jobs)
    3612-    return {"slots": slots, "gate_jobs": jobs, "gate_weight": weight}
    3613-
    3614-
    3615-# The minutes a park may last, as `parking.py`'s `_park()` takes `[park] deadline`: its default and
    3616-# its bounds, pinned to it by `tests/test_hand_gate.py`.
    3617-PARK_DEADLINE_DEFAULT = 60

### Call 36

Command:
    grep -n "^def _common\|^def _until\|^def _repo" tests/test_gate_queue.py; cat >> tests/test_gate_queue.py <<'EOF'


    # ---------------------------------------------------------------- 366: how a held step was admitted


    def _live_holds(root: Path, holds: dict[str, dict]) -> list[int]:
        """Write each of `holds` (token: <redacted> beside the slots with its lock held, as a step
        holding its slots keeps it; the descriptors, for the caller to close."""
        where, fds = _common(root), []
        for token, hold in holds.items():
            (where / factory.HOLD_NAME.format(token)).write_text(json.dumps(hold), encoding="utf-8")
            fd = os.open(where / factory.HOLD_LOCK.format(token), os.O_RDWR | os.O_CREAT)
            fds.append(fd)
            assert factory._try_lock(fd)
        return fds


    HELD = {
        "1-a": {"change": "008-x", "kind": "gate", "step": "gate", "weight": 2, "slots": [0, 1],
                "since": 1.0, "admitted": "fit", "cores": 2.0},
        # An older writer's hold, with neither field: by weight.
        "1-b": {"change": "010-y", "kind": "agent", "step": "agent", "weight": 1, "slots": [3],
                "since": 1.0},
    }  # fmt: skip


    def test_the_board_counts_holds_by_admission(tmp_path) -> None:
        """366 R13: `machine_use()` gives the slots live holds take by how each was admitted, an
        older writer's by weight; the board's line says the same split."""
        root = _change(tmp_path)
        assert sdlc.machine_use(root)["by_admission"] == {"fit": 0, "weight": 0}
        fds = _live_holds(root, HELD)
        try:
            used = sdlc.machine_use(root)
        finally:
            for fd in fds:
                os.close(fd)
        assert used["by_admission"] == {"fit": 2, "weight": 1}, used
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        line = re.search(r"function machineLine\(m\) \{(.*?)\n\}", page, re.S).group(1)
        assert "by_admission" in line and "by measured fit" in line and "by fixed weight" in line


    def test_status_says_how_each_held_step_was_admitted(tmp_path, capsys, monkeypatch) -> None:
        """366 R13: while a hold is live, `status` prints the slots in use, by kind, and how many
        were admitted by measured fit and by fixed weight."""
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
                        "by measured fit 2, by fixed weight 1"), line  # fmt: skip


    def test_status_prints_no_machine_line_with_nothing_held(tmp_path, capsys, monkeypatch) -> None:
        """366 R13: with no live hold, `status` prints no machine line; a dead hold is no hold."""
        root = _change(tmp_path)
        where = _common(root)
        (where / factory.HOLD_NAME.format("1-dead")).write_text(json.dumps(HELD["1-a"]))
        (where / factory.HOLD_LOCK.format("1-dead")).write_text("")
        assert not [ln for ln in _status(root, capsys, monkeypatch) if "Machine" in ln]


    def test_status_names_a_cpu_wait(tmp_path, capsys, monkeypatch) -> None:
        """366 R13: a ticket waiting on the cores reads `cpu` in both copies, and `status` says
        `cores busy`."""
        assert "cpu" in factory.TICKET_CAUSES and "cpu" in records.TICKET_CAUSES
        root = _change(tmp_path)
        where = _common(root)
        token, fd = factory._take_ticket(where, "010-x", "normal", 0, "gate", 1)
        try:
            factory._note_cause(where, token, "cpu")
            assert [q["cause"] for q in sdlc.gate_queue(root)] == ["cpu"]
            lines = _status(root, capsys, monkeypatch)
        finally:
            factory._drop_ticket(where, token, fd)
        [line] = [ln for ln in lines if "010-x" in ln and "waited" in ln]
        assert line.endswith("cores busy"), line


    @pytest.mark.portable
    def test_the_boards_cause_words_are_statuss() -> None:
        """366 R13: the board's `CAUSE_WORDS` are `status`'s, key for key and word for word."""
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        body = re.search(r"const CAUSE_WORDS = \{(.*?)\};", page).group(1)
        theirs = dict(re.findall(r'(\w+): "([^"]*)"', body))
        assert theirs == sdlc.CAUSE_WORDS
        assert set(sdlc.CAUSE_WORDS) == {*factory.TICKET_CAUSES, "unknown"}
    EOF
    uv run --group dev pytest -q tests/test_gate_queue.py -k "by_admission or how_each_held or no_machine_line or cpu_wait or cause_words" 2>&1 | tail -7
Exit: 0
Output:
    180:def _repo(tmp_path: Path) -> Path:
    187:def _common(root: Path) -> Path:
    195:def _until(what, seconds: float = 20.0) -> None:
    tests/test_gate_queue.py:973: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_gate_queue.py::test_the_board_counts_holds_by_admission - K...
    FAILED tests/test_gate_queue.py::test_status_says_how_each_held_step_was_admitted
    FAILED tests/test_gate_queue.py::test_status_names_a_cpu_wait - AssertionErro...
    FAILED tests/test_gate_queue.py::test_the_boards_cause_words_are_statuss - As...
    4 failed, 1 passed, 45 deselected in 1.01s

### Call 37

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    rep('''    `by_kind`, those slots by kind of step; and `reading`, the last memory reading''','''    `by_kind`, those slots by kind of step, and `by_admission`, by how each was admitted (`fit`
        or `weight`, 366 R13; a hold with no `admitted` is an older writer's, by weight); and
        `reading`, the last memory reading''')
    rep('''    out = {"slots": _machine_at(home, trunk)["slots"], "used": 0, "by_kind": {}, "reading": None}''','''    out = {"slots": _machine_at(home, trunk)["slots"], "used": 0, "by_kind": {},
               "by_admission": {"fit": 0, "weight": 0}, "reading": None}  # fmt: skip''')
    rep('''            out["by_kind"][hold["kind"]] = out["by_kind"].get(hold["kind"], 0) + hold["weight"]
    ''','''            out["by_kind"][hold["kind"]] = out["by_kind"].get(hold["kind"], 0) + hold["weight"]
                out["by_admission"][hold["admitted"]] += hold["weight"]
    ''')
    rep('''CAUSE_WORDS = {"slots": "slots full", "memory": "memory pressure", "unknown": "cause unknown"}''','''CAUSE_WORDS = {"slots": "slots full", "memory": "memory pressure", "cpu": "cores busy",
                   "unknown": "cause unknown"}  # fmt: skip''')
    rep('''    # Left out where releasing isn't set up and nothing has landed: most repos, most of the time.
        rel = a.get("release")''','''    # The slots live holds take, by kind, and how they were admitted (366 R13): left out while
        # nothing holds any, which is most of the time.
        if (m := a.get("machine")) and m["used"]:
            kinds = ", ".join(f"{k} {n}" for k, n in m["by_kind"].items())
            by = m["by_admission"]
            print(f"\\n■ Machine: {m['used']} of {m['slots']} slots in use ({kinds}); "
                  f"by measured fit {by['fit']}, by fixed weight {by['weight']}")

        # Left out where releasing isn't set up and nothing has landed: most repos, most of the time.
        rel = a.get("release")''')
    rep('''    a["gate_queue"] = gate_queue(home)
        print_status(a)''','''    a["gate_queue"] = gate_queue(home)
        a["machine"] = machine_use(home, cfg["git"]["base"])
        print_status(a)''')
    open(p,'w',newline="\n").write(s)

    p='scripts/board.html'
    s=open(p).read()
    rep('''const CAUSE_WORDS = { slots: "slots full", memory: "memory pressure", unknown: "cause unknown" };''','''const CAUSE_WORDS = { slots: "slots full", memory: "memory pressure", cpu: "cores busy", unknown: "cause unknown" };''')
    rep('''// The band's line (359 R8), from `st.machine` alone: the slots the live holds take out of the
    // pool, by kind of step, and the last memory reading a wait decided on, with when it was taken.''','''// The band's line (359 R8), from `st.machine` alone: the slots the live holds take out of the
    // pool, by kind of step and by how each was admitted (366 R13), and the last memory reading a
    // wait decided on, with when it was taken.''')
    rep('''  return h("span", {}, `${m.used} of ${m.slots} slots in use${kinds ? ` (${kinds})` : ""} · ${memory}`);''','''  const by = m.by_admission;
      const admitted = by && m.used ? `; by measured fit ${by.fit}, by fixed weight ${by.weight}` : "";
      return h("span", {}, `${m.used} of ${m.slots} slots in use${kinds ? ` (${kinds})` : ""}${admitted} · ${memory}`);''')
    open(p,'w',newline="\n").write(s)
    EOF
    grep -n "cfg\b\|cfg =" scripts/sdlc.py | sed -n 1,3p; grep -n "def cmd_status\|def cli_status" scripts/sdlc.py
Exit: 0
Output:
    446:    cfg = {section: dict(keys) for section, keys in CONFIG_KEYS.items()}
    449:        return _resolve_docs(root, cfg, set()), [error], False
    451:        return _resolve_docs(root, cfg, set()), [], True
    12497:def cli_status(root: Path, home: Path, args) -> int:

### Call 38

Command:
    sed -n 12497,12530p scripts/sdlc.py | grep -n "cfg" ; uv run --group dev pytest -q tests/test_gate_queue.py -k "by_admission or how_each_held or no_machine_line or cpu_wait or cause_words" 2>&1 | tail -3
Exit: 0
Output:
    9:        cfg = load_config(home)[0]
    10:        found = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    11:        product = product_doc(home, cfg)
    19:                          "direction": direction_open(home, cfg),
    24:    cfg = load_config(home)[0]
    25:    a["trunk"] = cfg["git"]["base"]
    33:        ci_reading.base_ci(home, cfg, ci_reading.CI_EVERY), cfg["release"]["remote"]
    .....                                                                    [100%]
    5 passed, 45 deselected in 1.20s

### Call 39

Command:
    python3 - <<'EOF'
    p='tests/test_board.py'
    s=open(p).read()
    a='''    assert sdlc.machine_use(repo) == {**got, "used": 0, "by_kind": {}}'''
    assert s.count(a)==1
    s=s.replace(a,'''    assert got["by_admission"] == {"fit": 0, "weight": 8}, got
        nothing = {"used": 0, "by_kind": {}, "by_admission": {"fit": 0, "weight": 0}}
        assert sdlc.machine_use(repo) == {**got, **nothing}''')
    open(p,'w',newline="\n").write(s)
    p='tests/test_hand_gate.py'
    s=open(p).read()
    a='''UI_TABLES = [
    '''
    s=s.replace(a,'''def test_the_hand_gate_admits_by_fixed_weight_alone(repo, capsys, monkeypatch) -> None:
        """366 R14: with a history that measures its gate light and the factory's CPU reading
        standing in, the hand gate still needs a gate's fixed weight (3 of a pool of 4) and gives up
        on less; core reads neither the history nor the CPU."""
        _factory_on(monkeypatch)
        _on_main(repo, "[machine]\\nslots = 4\\n")
        monkeypatch.setattr(sdlc, "SLOT_WAIT", 0.3)
        monkeypatch.setattr(factory, "cpu_reading", lambda: {"load": 0.0, "stalled": False})
        common = _common(repo)
        rows = [{"step": s, "level": "normal", "cores": 0.1, "at": "2026-12-14T00:00:00Z"}
                for s in ("gate", "check") for _ in range(20)]  # fmt: skip
        (common / factory.MACHINE_HISTORY).write_text("".join(json.dumps(r) + "\\n" for r in rows))
        fds = [os.open(common / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT) for k in (1, 2)]
        try:
            assert all(factory._try_lock(fd) for fd in fds)
            code = sdlc.cmd_gate(repo, "008")
            got = capsys.readouterr()
            assert code == 1 and "no 3 gate slots came free" in got.out, got
        finally:
            for fd in fds:
                os.close(fd)
        for path in (SDLC_PY, ROOT / "scripts" / "factory_records.py"):
            text = path.read_text(encoding="utf-8")
            assert factory.MACHINE_HISTORY not in text and "getloadavg" not in text, path.name


    UI_TABLES = [
    ''',1)
    open(p,'w',newline="\n").write(s)
    EOF
    grep -n "^SDLC_PY\|^ROOT\|^from\|^import" tests/test_hand_gate.py | head
Exit: 0
Output:
    7:from __future__ import annotations
    9:import ast
    10:import hashlib
    11:import importlib.util
    12:import json
    13:import os
    14:import re
    15:import subprocess
    16:import sys
    17:import tempfile

### Call 40

Command:
    sed -n 18,40p tests/test_hand_gate.py
Exit: 0
Output:
    import pytest
    from factory_helpers import PRESSURE_SAMPLES

    ROOT = Path(__file__).resolve().parents[1]


    def _load(name: str, path: Path):
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    sdlc = _load("sdlc_hand_gate", ROOT / "scripts" / "sdlc.py")
    factory = _load("factory_hand_gate", ROOT / "plugins" / "factory" / "scripts" / "factory.py")

    NAME = "008-reopen-drafts"
    INTENT = """\
    ---

### Call 41

Command:
    python3 - <<'EOF'
    p='tests/test_hand_gate.py'
    s=open(p).read()
    s=s.replace('    for path in (SDLC_PY, ROOT / "scripts" / "factory_records.py"):','    for path in (ROOT / "scripts" / "sdlc.py", ROOT / "scripts" / "factory_records.py"):')
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_hand_gate.py -k "fixed_weight_alone or gates_weight" 2>&1 | tail -3 && uv run --group dev pytest -q tests/test_board.py -k "machine or band or cause" 2>&1 | tail -3
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 84 deselected in 1.82s
    ....................                                                     [100%]
    20 passed, 460 deselected in 11.20s

### Call 42

Command:
    grep -n "One machine budget\|The gate queue\|^##" plugins/factory/README.md | head -60; grep -n "The machine's share" docs/REFERENCE.md
Exit: 0
Output:
    16:## Where it sits
    270:## Rounds that converge
    303:- **One machine budget.** Every heavy step the factory starts, from every worktree, takes a weight
    356:- **The gate queue.** Freed slots go to the waiting step first in line, never to whichever poller
    551:### The loop's states
    578:## Decisions that are yours
    635:## The agents
    686:## What it leaves in the change's folder
    812:## Configuration: `.sdlc/factory.toml`
    939:## Autopilot
    1036:### Why these defaults
    1063:## Mechanism
    1146:## License
    297:### The machine's share: `SDLC_CPUS`
    1048:and `gate_jobs`, read from the base branch's `.sdlc/factory.toml`, *The machine's share*), as the
    1053:memory pressure before it takes a free slot (*The machine's share*), printing `NNN-slug: waiting

### Call 43

Command:
    sed -n 300,380p plugins/factory/README.md; sed -n 295,330p docs/REFERENCE.md
Exit: 0
Output:
    `bypassPermissions` nor `auto`, a Bash permission rule in any settings file the session reads, a
    `claude` older than 2.1.346, or one a session's audit found a call running without its slot under),
    the session holds its slot whole, as before (`plugins/factory/README.md`, *Per-command slots*).

    The host's check and build as the factory runs them (the gate's `[commands] check`, or
    `round_check` in a build round, `factory.py check`, a landing's `[commands] build`), the
    acceptance checks `factory.py precheck` and `accept` run, every agent session it starts and each
    command such a session runs, and the hand gate's check (`sdlc.py gate`) run with `SDLC_CPUS` set
    to their share of the machine: the
    usable cores times the step's weight over the pool, rounded down and never below 1. With the
    default pool of 18 on 18 cores a gate is told 13 and an agent session 1; for a hand gate without
    the factory it is every core. This changed with the machine budget: under `gate_jobs = 1` a gate
    and every agent session were told every core. The script sets it over any value already in the
    environment, and nothing else the plugin runs is given it: not the factory's other host commands
    (`open-seed`'s `[commands] worktree_setup`, and `shots`' `[ui] serve` and `[ui] shoot`, which see
    `SDLC_CPUS` only as the factory's own environment has it), and not ship's commands, a hand
    `sdlc.py accept`, or the retrospective's.

    A check may ignore it and behave exactly as before. One that starts a worker per core can take
    its share instead, falling back to every core when run by hand:

### Call 44

Command:
    python3 - <<'EOF'
    def rep(p,a,b):
        s=open(p).read()
        assert s.count(a)==1,(p,a)
        open(p,'w',newline="\n").write(s.replace(a,b))

    rep('plugins/factory/README.md','''  same `SLOT_WAIT` clock, which `Waited:` counts: past it, a build round's gate parks on `memory`
      and a landing's stops the train naming memory. A machine with no reading never waits.
    ''','''  same `SLOT_WAIT` clock, which `Waited:` counts: past it, a build round's gate parks on `memory`
      and a landing's stops the train naming memory. A machine with no reading never waits.
      Those weights are the ceiling and the fallback; a step is admitted by **measured fit** where it
      can be. Every measured block appends the cores it used (its CPU seconds over its wall seconds) to
      `sdlc-factory-machine-history.jsonl` in the git common dir, by step and level (a round's gate
      and a landing's apart), whether or not the change has a `runs/`. A step whose step and level have
      5 runs there, on a machine that gives a CPU reading (the load average, and on Linux CPU pressure
      from `/proc/pressure/cpu` as a veto), takes only the slots the 90th percentile of its last 20
      runs needs, never more than its fixed weight, and starts once that many cores fit under the
      usable cores beside what the other live steps use (the larger of the load and the cores their
      holds declare). Otherwise it waits on the same `SLOT_WAIT` clock, printing `NNN-slug: waiting
      for cores (9.5 of 10 in use, this step needs 2.0)` once, and past it gives up as a slot wait
      does. A step alone in the pool never waits on cores. With no history, too little, no reading
      (Windows has none) or a reading that fails, even mid-wait, it falls back to its fixed weight
      exactly as before. Either way it is told its fixed weight's share in `SDLC_CPUS`, so a check
      given fewer slots never measures itself lighter and lighter. `[machine] slots` stays the bound,
      and the hand gate always takes a gate's fixed weight.
    ''')
    rep('plugins/factory/README.md','''  while the slots it needs aren't free, `memory` while they are but the machine reports pressure.
    ''','''  while the slots it needs aren't free, `memory` while they are but the machine reports pressure,
      `cpu` while they are but, admitted by measured fit, its cores don't fit (`cores busy`). A step
      admitted by fit waits in line at its fit weight; a reading that fails rewrites its ticket to its
      fixed weight. The order is never changed: a step reads the cores where it reads memory.
    ''')
    rep('plugins/factory/README.md','''  them how many of the pool's slots are in use, by kind of step, and the last reading. Only the''','''  them how many of the pool's slots are in use, by kind of step and by measured fit or fixed
      weight (each hold says how it was admitted, and the cores it declares; `sdlc.py status` prints
      the same as its `Machine` line while any step holds slots), and the last reading. Only the''')
    rep('docs/REFERENCE.md','''the session holds its slot whole, as before (`plugins/factory/README.md`, *Per-command slots*).
    ''','''the session holds its slot whole, as before (`plugins/factory/README.md`, *Per-command slots*).

    Those weights are a ceiling and a fallback. A step whose kind has history is admitted by
    **measured fit**: every measured block adds the cores it used to
    `sdlc-factory-machine-history.jsonl` in the git common dir, and a step with 5 runs of its step and
    level there takes only the slots the 90th percentile of its last 20 needs (never more than its
    fixed weight), and starts once those cores fit under the usable cores beside the other live
    steps, reading the load average (and on Linux CPU pressure) with no subprocess. With no history,
    no reading or a reading that fails, it falls back to its fixed weight. `[machine] slots` stays
    the bound, and no key is added. A step admitted by fit is still told its fixed weight's share in
    `SDLC_CPUS`, below: its share never shrinks with what it measured.
    ''')
    rep('AGENTS.md','''`command-run`, the session whole wherever that can't be relied on, `command_slots()`, 363) holds
    its plugin-defined weight of the
    base branch's `[machine] slots` (`step_weight()`, `machine_slots()`), locks in the git common dir,''','''`command-run`, the session whole wherever that can't be relied on, `command_slots()`, 363) holds
    its measured fit weight, capped by its plugin-defined weight and falling back to that weight with
    no history or CPU reading (`sdlc-factory-machine-history.jsonl`, `measured_cores()`, 366), of the
    base branch's `[machine] slots` (`step_weight()`, `machine_slots()`), locks in the git common dir,''')
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 45

Command:
    python3 - <<'EOF'
    def rep(p,a,b):
        s=open(p).read()
        assert s.count(a)==1,(p,a)
        open(p,'w',newline="\n").write(s.replace(a,b))
    p='plugins/factory/scripts/factory.py'
    rep(p,'''    covers its screenshots) 2; each between 1 and `slots`. The plugin's alone: no host key sets
        one. Pure; `factory_records.py` keeps a copy, pinned."""''','''    covers its screenshots) 2; each between 1 and `slots`. The plugin's alone: no host key sets
        one. The fixed weight: a step admitted by measured fit takes `fit_weight()`, never more than
        this, and falls back to this with no history or CPU reading (366). Pure; `factory_records.py`
        keeps a copy, pinned."""''')
    rep(p,'''    no wait and no lock, and changes no weight, share or slot taken (R6)."""
        where = _slot_dir(root)''','''    no wait and no lock, and changes no weight, share or slot taken (R6).

        Admitted by measured fit (366): as it enters, with `measured_cores()` of its step and level
        from `MACHINE_HISTORY` and a CPU reading (`cpu_reading()`), its weight is `fit_weight()` of
        them, never above the fixed one, and once its slots are free it starts only while the CPU is
        not stalled and the cores in use (`_cpu_busy()`) plus its own fit `usable_cores()`; else it
        lets them go, says `cpu` on its ticket and `waiting for cores` once, and reads again every
        `CPU_POLL`, on the same clock, past which it is a `SlotWaitExpired`. Alone in the pool it never
        waits on cores (R7). With no measure or no reading as it enters it admits by the fixed weight
        exactly as before, and a reading that fails mid-wait falls back to it for good (R5, R8). Its
        hold and its use row say `admitted`; its share stays the fixed weight's (R10)."""
        where = _slot_dir(root)''')
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 46

Command:
    uv run --quiet --script scripts/sdlc.py accept 366 2>&1 | tail -15
Exit: 0
Output:
          "output": ""
        },
        {
          "name": "The weight's and the pool's docstrings name admission by measured fit",
          "command": "tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'The fixed weight: a step admitted by measured fit takes `fit_weight()`' && tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'Admit
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 47

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py scripts/sdlc.py scripts/factory_records.py tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_board.py tests/test_modules.py tests/conftest.py && uv run --group dev ruff check . && git diff --stat
Exit: 0
Output:
    2 files reformatted, 7 files left unchanged
    All checks passed!
     AGENTS.md                          |   3 +-
     docs/REFERENCE.md                  |  10 +
     plugins/factory/README.md          |  24 ++-
     plugins/factory/scripts/factory.py | 356 +++++++++++++++++++++++++++++--
     pyproject.toml                     |   1 +
     scripts/board.html                 |   9 +-
     scripts/factory_records.py         |  22 +-
     scripts/sdlc.py                    |  22 +-
     tests/conftest.py                  |  12 ++
     tests/test_board.py                |   4 +-
     tests/test_gate_queue.py           |  93 ++++++++
     tests/test_hand_gate.py            |  26 +++
     tests/test_machine.py              | 427 +++++++++++++++++++++++++++++++++++++
     tests/test_modules.py              |   5 +-
     14 files changed, 977 insertions(+), 37 deletions(-)
    [This command modified 2 files you've previously read: scripts/sdlc.py, plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 48

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 366 2>&1 | tail -25
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: blqitqquz). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-366-admit-by-measured-fit/9436fe

### Call 49

Command:
    ls .sdlc/work/366-admit-by-measured-fit/; test -f .sdlc/work/366-admit-by-measured-fit/notes.md && cat .sdlc/work/366-admit-by-measured-fit/notes.md
Exit: 1
Output:
    checks.md
    intent.md
    plan.md
    runs
    spec.md

### Call 50

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-366-admit-by-measured-fit/9436feea-029f-4c0f-964d-dc0630e6a7a7/tasks/blqitqquz.output; for i in $(seq 110); do test -s "$f" && break; sleep 5; done; cat "$f"
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/366-admit-by-measured-fit/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

    [exited with code 0]

### Call 51

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "measured_cores or too_little or fit_weight or cpu_of or cpu_reading or reads_no_cpu or machine_history or history_trim or history_that or admits_by_fixed or cores_fit or cores_dont or lone_step or mid_wait or queue_order or past_its_limit or fixed_share or how_it_was"
Exit: 0
Output:
    ................................                                         [100%]
    32 passed, 226 deselected in 48.35s

### Call 52

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py -k "by_admission or how_each_held or no_machine_line or cpu_wait or cause_words"
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 45 deselected in 1.44s

### Call 53

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_the_hand_gate_admits_by_fixed_weight_alone tests/test_modules.py::test_the_machine_records_names_stay_pinned tests/test_modules.py::test_every_shared_name_is_the_factorys tests/test_board.py::test_the_band_shows_the_slots_in_use_by_kind
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 2.43s

### Call 54

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    401 files already formatted

### Call 55

Command:
    uv run --quiet --script scripts/sdlc.py accept 366
Exit: 0
Output:
          "command": "tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'holds its measured fit weight, capped by its plugin-defined weight' && grep -qF 'sdlc-factory-machine-history.jsonl' AGENTS.md",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The weight's and the pool's docstrings name admission by measured fit",
          "command": "tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'The fixed weight: a step admitted by measured fit takes `fit_weight()`' && tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'Admit
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 56

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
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
    5202a6f3 Close 367-base-from-main-checkout

