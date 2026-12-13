# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3d4a9487-198e-4f37-b8df-6f0eeceea1a7
Task: build

### Call 1

Command:
    ls .sdlc/work/359-board-machine-waits && cat .sdlc/work/359-board-machine-waits/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Fold the new waits into `wait_slot`/`idle_slot`.** That would redefine fields older `Close` commits already carry, so the retro would mix two meanings under one name.
    - **Put `pool`/`memory` ahead of `train` in the claim order.** A machine wait inside a train would count as the machine's, which is more precise, but `wait_train` would then mean less than it did. The retro's per-step figures (R15) read the

    ## Verification

    - `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict` all pass. Healthy output ends with pytest's `passed` line (Chromium-dependent tests may show `skipped`) and the validator reporting no errors.
    - `uv run --group dev pytest -q tests/test_gate_queue.py tests/test_machine.py tests/test_board.py tests/test_metrics.py tests/test_retro.py tests/test_modules.py`: all pass.
    - `uv run --group dev pytest -q -m portable`: passes. Run it so the new files' writes are covered by the Windows set.
    - **The person's look**, which no unattended check gives:
      1. Start two factory builds at once with `[machine] slots` small, and run `sdlc.py board`.
      2. A waiting change's card should show `waiting for the machine: place N · <kind> · <time> · slots full`.
      3. The band should show `K of S slots in use` by kind, plus the last memory reading and its time.
      4. Under real memory pressure, the cause should read `memory pressure`.
      5. A gate parked on a host's `[park] exit` should still read `parked on <resource>, held by …`.
    - After closing such a change: `git log -1 --format=%B` on its `Close` commit should show `wait_pool=`/`wait_memory=` and `idle_pool=`/`idle_memory=` among the `Sdlc-Lead` fields, and the next `/sdlc:retro` should report the machine figures

    ?? .sdlc/work/359-board-machine-waits/
    667805c6 Close 355-machine-budget
    7ba33d9e One machine budget for the factory instead of separate contention knobs
    8e44abdb File 2026-12-13-12

### Call 2

Command:
    ls -la .sdlc/work/359-board-machine-waits/runs && cat .sdlc/work/359-board-machine-waits/runs/* 2>/dev/null | head -50; echo $SDLC_CPUS; wc -l plugins/factory/scripts/factory.py scripts/*.py scripts/board.html plugins/factory/scripts/*.py
Exit: 0
Output:
       10365 plugins/factory/scripts/factory.py
        1216 scripts/board.py
         142 scripts/ci_reading.py
        1474 scripts/closing.py
        2132 scripts/factory_records.py
         691 scripts/indicators.py
        2111 scripts/metrics.py
        5669 scripts/retro.py
       12480 scripts/sdlc.py
         267 scripts/updates.py
         500 scripts/upstream.py
         958 scripts/board.html
        1945 plugins/factory/scripts/autopilot.py
        1166 plugins/factory/scripts/evidence.py
       10365 plugins/factory/scripts/factory.py
         844 plugins/factory/scripts/holding.py
        4331 plugins/factory/scripts/landing.py
         360 plugins/factory/scripts/parking.py
         522 plugins/factory/scripts/run_state.py
       57538 total

### Call 3

Command:
    grep -n "def machine_slots\|def _take_ticket\|def _drop_ticket\|def read_ticket\|def _live_tickets\|def _ticket_alive\|def take_plan\|def queue_order\|def _short_of_memory\|MemoryWaitExpired\|SLOT_BUSY\|MEMORY_BUSY\|TICKET_\|def agent_hold\|def _write_atomic\|def _try_lock\|def _unlock\|SLOT_WAIT\b\|SLOT_POLL\|NO_MEMORY_READING\|def _gate_step\|def cmd_check\|def cmd_accept\|machine_slots(" plugins/factory/scripts/factory.py | head -80
Exit: 0
Output:
    5334:NO_MEMORY_READING = "SDLC_NO_MEMORY_READING"
    5371:    while `NO_MEMORY_READING` is `1`, the test suite's switch."""
    5373:        if os.environ.get(NO_MEMORY_READING) == "1":
    5454:# first, as a gate record is), on a build round's busy answer or a slot wait past `SLOT_WAIT`, and
    5475:# What a slot wait past `SLOT_WAIT` parks on, with or without `[park] exit` (R12).
    5476:SLOT_BUSY = {"resource": "gate slot", "holder": "another gate", "until": None}
    5477:# What a memory wait past `SLOT_WAIT` parks on, which a landing's gate names in its `problem`
    5479:MEMORY_BUSY = {"resource": "memory", "holder": "other processes", "until": None}
    5495:def cmd_check(root: Path, ident: str) -> int:
    5503:    `busy:` line on stderr (222 R14). A wait for a slot past `SLOT_WAIT` exits 1 (R12)."""
    5519:        with machine_slots(root, machine, folder.name, "gate", "normal", held_weight()):
    5554:def _gate_step(root: Path, ident: str, land: bool, build: bool) -> int:
    5602:        with machine_slots(root, machine, folder.name, "gate", level) as (slot, waited):
    5624:        busy = dict(MEMORY_BUSY if isinstance(e, MemoryWaitExpired) else SLOT_BUSY)
    6648:def agent_hold(
    6651:    """`machine_slots()` for an agent session (355 R4): `kind` `agent`, or `ui-agent` for a UI
    6653:    with machine_slots(root, machine, change, kind, level) as got:
    6663:    what = "memory" if isinstance(e, MemoryWaitExpired) else "the machine's slots"
    8230:def cmd_accept(root: Path, ident: str) -> int:
    8251:        with machine_slots(root, machine, folder.name, "accept", "land"):

### Call 4

Command:
    sed -n 4740,5480p plugins/factory/scripts/factory.py
Exit: 0
Output:
    SLOT_GRACE = 0.25
    SLOT_GRACE_POLL = 0.01


    def _slot_dir(root: Path) -> Path | None:
        common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
        return Path(common) if common else None


    def _try_lock(fd: int) -> bool:
        """Take an exclusive lock on `fd` without waiting: True when taken, False when another holds
        it. Each platform's module is imported here only, never at the top: neither exists on both."""
        if os.name == "nt":
            import errno
            import msvcrt

            os.lseek(fd, 0, os.SEEK_SET)
            try:
    ...
    </persisted-output>

### Call 5

Command:
    sed -n 5495,5640p plugins/factory/scripts/factory.py; sed -n 6640,6680p plugins/factory/scripts/factory.py; sed -n 8230,8275p plugins/factory/scripts/factory.py; grep -n "machine_slots\|agent_hold" plugins/factory/scripts/*.py | grep -v "def "
Exit: 0
Output:
    def accept_share(machine: dict) -> int:
        """An accept's share of the machine, for its acceptance checks' `SDLC_CPUS` (355 R11)."""
        weight = step_weight("accept", machine["slots"], machine["gate_jobs"])
        return machine_share(weight, machine["slots"])

    plugins/factory/scripts/landing.py:1486:        with factory.machine_slots(root, machine, folder.name, "accept", "normal"):
    plugins/factory/scripts/factory.py:417:# How long it waited for its slots first (`machine_slots()`'s `waited`, 0.0 for none), for the
    plugins/factory/scripts/factory.py:5128:    """`machine_slots()` waited `SLOT_WAIT` seconds without its weight free: `waited`, the
    plugins/factory/scripts/factory.py:5137:    """`machine_slots()` found its weight free but the machine still short of memory at
    plugins/factory/scripts/factory.py:5519:        with machine_slots(root, machine, folder.name, "gate", "normal", held_weight()):
    plugins/factory/scripts/factory.py:5602:        with machine_slots(root, machine, folder.name, "gate", level) as (slot, waited):
    plugins/factory/scripts/factory.py:6616:    environment is `child_env()` with the share of the weight `agent_hold()` holds for it in the
    plugins/factory/scripts/factory.py:6642:# The weight this process's agent session holds in the machine's pool while `agent_hold()`'s block
    plugins/factory/scripts/factory.py:6651:    """`machine_slots()` for an agent session (355 R4): `kind` `agent`, or `ui-agent` for a UI
    plugins/factory/scripts/factory.py:6653:    with machine_slots(root, machine, change, kind, level) as got:
    plugins/factory/scripts/factory.py:7584:            agent_hold(
    plugins/factory/scripts/factory.py:7807:        with agent_hold(main, cfg["machine"], f"autopilot-{task}"):
    plugins/factory/scripts/factory.py:8251:        with machine_slots(root, machine, folder.name, "accept", "land"):
    plugins/factory/scripts/factory.py:9191:        hold.enter_context(agent_hold(main, cfg["machine"], f"seed-{seed}"))

### Call 6

Command:
    sed -n 7570,7600p plugins/factory/scripts/factory.py; sed -n 1470,1500p plugins/factory/scripts/landing.py; ls tests | head -100; grep -n "def test" tests/test_machine.py | head -60
Exit: 0
Output:
    326:def test_agents_never_fill_the_room_a_check_needs(tmp_path, monkeypatch, slots, jobs) -> None:
    345:def test_memory_pressure_holds_every_kind(tmp_path, monkeypatch, capsys, kind) -> None:
    373:def test_a_gate_with_no_turn_free_never_reads_memory(tmp_path, monkeypatch, capsys) -> None:
    460:def test_an_agent_past_the_wait_leaves_the_folder_as_it_was(tmp_path, capsys, monkeypatch, task):
    486:def test_an_agent_past_a_memory_wait_names_the_memory(tmp_path, capsys, monkeypatch) -> None:
    537:def test_sessions_outside_a_change_wait_for_their_weight(tmp_path, capsys, monkeypatch, which):
    555:def test_sessions_outside_a_change_are_told_their_share(tmp_path, capsys, monkeypatch, which):
    568:def test_a_ui_review_holds_two_slots_before_its_screenshots(tmp_path, capsys, monkeypatch) -> None:
    594:def test_an_agents_wait_is_not_in_its_time(tmp_path, capsys, monkeypatch) -> None:
    631:def test_a_check_inside_an_agent_counts_the_agents_hold(tmp_path, capfd, monkeypatch) -> None:
    650:def test_a_check_inside_an_agent_starts_past_a_gate_that_cannot(tmp_path, capfd, monkeypatch):
    684:def test_the_acceptance_checks_are_told_their_share(tmp_path, monkeypatch) -> None:
    708:def test_each_heavy_step_asks_its_level(tmp_path, monkeypatch, step) -> None:
    733:def test_no_host_command_sees_the_agents_hold(tmp_path, monkeypatch) -> None:
    827:def test_each_kind_of_step_waits_for_its_weight(tmp_path, capfd, monkeypatch, kind) -> None:
    848:def test_each_step_is_told_its_share(tmp_path, capfd, monkeypatch, kind) -> None:
    859:def test_the_agents_session_is_told_its_share(tmp_path, monkeypatch) -> None:
    880:def test_an_accept_past_the_wait_records_nothing(tmp_path, capfd, monkeypatch) -> None:
    897:def test_a_prechecks_wait_is_not_in_its_ready_wait(tmp_path, capfd, monkeypatch) -> None:
    932:def test_agents_that_run_commands_are_asked_to_keep_their_share() -> None:

### Call 7

Command:
    sed -n 1,40p tests/test_machine.py; sed -n 300,460p tests/test_machine.py; sed -n 690,935p tests/test_machine.py
Exit: 0
Output:
    # ---------------------------------------------------------------- R12: the agents' words

    AGENTS = ROOT / "plugins" / "factory" / "agents"
    SHARE_WORDS = "`SDLC_CPUS`"
    CHECK_WORDS = "the `check` command your prompt names"


    def _runs_commands(path: Path) -> bool:
        """Whether an agent's frontmatter gives it `Bash`."""
        front = path.read_text(encoding="utf-8").split("---", 2)[1]
        tools = next((ln for ln in front.splitlines() if ln.startswith("tools:")), "")
        return "Bash" in [t.strip() for t in tools[len("tools:") :].split(",")]


    @pytest.mark.portable
    def test_agents_that_run_commands_are_asked_to_keep_their_share() -> None:
        """R12: every agent with `Bash` is asked in plain words to keep what it runs within
        `SDLC_CPUS` and to run the whole check only through its prompt's `check` command; none is
        handed a test runner's flag for it."""

### Call 8

Command:
    grep -n "TICKET\|def read_ticket\|def idle_waits\|READY_WAITS\|SLOT_NAME\|def park_line\|def read_park\|PARKED\|^def \|^[A-Z_]* = " scripts/factory_records.py | head -150
Exit: 0
Output:
    844:def read_land_times(text: str) -> list[dict]:
    865:def cost(folder: Path) -> dict | None:
    909:def run_counts(show, listing) -> dict | None:
    969:def autonomy_counts(show, listing) -> dict | None:
    1055:def _autopilot_calls(notes: str, by_id: dict) -> dict:
    1076:def reconsider_section(text: str) -> str | None:
    1087:def reconsider_look(text: str) -> str | None:
    1100:def spec_counts(show, listing) -> dict | None:
    1166:def resolved_files(text: str) -> list[str]:
    1173:def pipeline_counts(show, listing) -> dict | None:
    1228:def session_roles(show, listing) -> dict[str, str]:
    1245:def session_models(show) -> dict[str, str]:
    1261:def gate_kind(name: str) -> str | None:
    1269:def gate_seconds(text: str) -> list[float]:
    1275:RUN_TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
    1278:def _run_time(value: object) -> datetime | None:
    1285:def _json_rows(text: str) -> list[dict]:
    1297:def timed_rows(text: str) -> list[tuple[datetime, datetime, str]]:
    1309:def ejections(show) -> list[dict]:
    1316:def land_asks(listing) -> int:

### Call 9

Command:
    grep -n "^def \|^[A-Z_]* = \|^[A-Z_]*: " scripts/factory_records.py | sed -n 150,400p
Exit: 0
Output:
    1927:AUTOPILOT_STATE = "sdlc-factory-autopilot.json"
    1928:REPORTS = Path(".sdlc") / "reports"
    1930:AUTOPILOT_FILES = ("escalations", "summary")
    1932:RISK_OTHER = 1
    1933:AUTOPILOT_TIME = "%Y-%m-%dT%H:%M:%SZ"
    1936:def review_debt(state: dict) -> dict:
    1950:def change_risk(state: dict) -> dict:
    1975:def _stamp_ok(value: object) -> bool:
    1985:def autopilot_state(text: str) -> tuple[dict | None, str | None]:
    2039:SEEDS = REPORTS / "seeds"
    2040:SEED_ENTRY = "entry.md"
    2041:SEED_OPENED = "opened"
    2042:ENTRY_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2}-\d+)\]\s*\[[^\]]+\]")
    2043:DRAFT_TITLE_RE = re.compile(r"^# NNN — (.+?)\s*$", re.M)
    2044:ENTRY_TITLE_RE = re.compile(r"^##\s*\[[^\]]+\]\s*\[[^\]]+\]\s*(.*?)\s*$", re.M)
    2045:SEED_STATES = ("intent", "specifying", "waits", "undrafted")
    2048:def seed_entries(text: str) -> list[tuple[str, str]]:
    2060:def _draft_tier(text: str) -> str | None:
    2075:def seed_draft(folder: Path, now: float) -> dict | None:
    2125:def seed_drafts(home: Path, now: float) -> list[dict]:

### Call 10

Command:
    sed -n 1173,1230p scripts/factory_records.py; sed -n 1269,1310p scripts/factory_records.py; sed -n 1457,1560p scripts/factory_records.py; sed -n 1790,1840p scripts/factory_records.py
Exit: 0
Output:
        whole = [data.get(k) for k in ("dependents", "pid", "weight")]
        if (
            not isinstance(data.get("change"), str)
            or data.get("level") not in ("land", "normal")
            or any(isinstance(v, bool) or not isinstance(v, int) for v in whole)
            or data["dependents"] < 0
            or data["weight"] < 1
            or data["kind"] not in TICKET_KINDS
            or isinstance(data.get("since"), bool)
            or not isinstance(data.get("since"), int | float)
        ):
            return None
        return {k: data[k] for k in ("change", "level", "dependents", "pid", "since", "kind", "weight")}


    def step_weight(kind: str, slots: int, gate_jobs: int) -> int:
        """`factory.py`'s `step_weight()`: the slots a step of `kind` takes from a pool of `slots`."""
        if kind in ("gate", "accept"):
            weight = max(1, (slots * GATE_SHARE[0] // GATE_SHARE[1]) // max(1, gate_jobs))
        elif kind == "agent":

### Call 11

Command:
    grep -n "def gate_queue\|def park_line\|def _machine_at\|def _ticket_alive\|gate_queue(\|park_line(\|def _hand_slot\|def _common_dir\|def _git_common" scripts/*.py | head -40
Exit: 0
Output:
    scripts/factory_records.py:1798:# `tests/test_machine.py`. `sdlc.py` tries the ticket locks itself (`gate_queue()`,
    scripts/board.py:35:(`sdlc.gate_queue()`): each ticket lock opened read-only, and no ticket made or removed (309).
    scripts/board.py:168:        "gate_queue": sdlc.gate_queue(home),
    scripts/board.py:217:def _common_dir(home: Path) -> Path | None:
    scripts/board.py:639:            label = sdlc.park_line(entry["parked"]) if entry.get("parked") else "parked"
    scripts/sdlc.py:3457:# (`tests/test_gate_queue.py`), and `gate_queue()` shows that queue to `status` and the board.
    scripts/sdlc.py:3591:def _machine_at(home: Path, trunk: str) -> dict:
    scripts/sdlc.py:3763:def _ticket_alive(lock: Path) -> bool:
    scripts/sdlc.py:3830:def gate_queue(home: Path) -> list[dict]:
    scripts/sdlc.py:3905:def _hand_slot(
    scripts/sdlc.py:6370:def park_line(park: dict) -> str:
    scripts/sdlc.py:12122:        held, _, when = park_line(rec["parked"]).partition("; ")
    scripts/sdlc.py:12436:    a["gate_queue"] = gate_queue(home)

### Call 12

Command:
    grep -n "def test" tests/test_gate_queue.py tests/test_board.py | head -150; grep -n "queue\|park" scripts/board.py | head -60
Exit: 0
Output:
    tests/test_board.py:3207:def test_a_train_of_three_shows_its_step_place_and_wait(repo) -> None:
    tests/test_board.py:3241:def test_the_land_record_readers_are_pinned_copies() -> None:
    tests/test_board.py:3263:def test_a_recheck_after_the_commit_sits_after_the_gate(repo) -> None:
    tests/test_board.py:3305:def test_the_column_rule_is_sdlcs_alone(repo) -> None:
    tests/test_board.py:3322:def test_factory_land_steps_match_the_boards_track() -> None:
    tests/test_board.py:3343:def test_the_stops_status_reads_are_the_ones_the_factory_writes() -> None:
    33:opened read-only, never created, and the lock tried only when the state exists. `gate_queue` is
    35:(`sdlc.gate_queue()`): each ticket lock opened read-only, and no ticket made or removed (309).
    82:# sits on it (`fix` is the gate, fixing; `parked` the gate, waiting on a host resource; `direct`
    90:    "build": 0, "gate": 1, "fix": 1, "parked": 1, "review": 2, "arbitrate": 3, "rework": 4,
    168:        "gate_queue": sdlc.gate_queue(home),
    292:    the wave under way, what it opened, built, landed and parked, and the calls it made."""
    316:            "parked": sum(m["place"] == "building" and bool(m.get("retry"))
    460:        # A park the run left at `build` (222 R16): its track's gate, and past its deadline, cut
    461:        # by the base branch's `[park] deadline` as `verdicts` cuts it (229), a need.
    462:        entry["parked"] = (
    464:                 lambda: sdlc.factory_records.park(folder, sdlc._park_deadline_at(home, trunk)),
    637:        if name == "gate" and step == "parked":
    638:            state = "parked"
    639:            label = sdlc.park_line(entry["parked"]) if entry.get("parked") else "parked"

### Call 13

Command:
    sed -n 3450,3470p scripts/sdlc.py; sed -n 3585,3620p scripts/sdlc.py; sed -n 3755,3905p scripts/sdlc.py; sed -n 6360,6395p scripts/sdlc.py; sed -n 12100,12140p scripts/sdlc.py; sed -n 12425,12445p scripts/sdlc.py
Exit: 0
Output:
        a["unpushed"] = _nudge(home, cfg)
        a["cases_nudge"] = cases_nudge(_cases_report(home, None))
        # Here, not in `analyze()`: `vet` never reads the registers for what comes next.
        a["next_up"] = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
        words = severities(home, cfg)
        fixing = {f for r in a["open"] for f in r.get("fixes") or []}
        bugs = [b for b in bug_entries(home, words)[0] if b["id"] not in fixing]
        a["bugs"] = bugs_summary(bugs, words, date.fromisoformat(a["today"]))
        a["setup"] = setup_nudge(root)
        a["update"] = updates.update_nudge(root)
        a["gate_queue"] = gate_queue(home)
        print_status(a)
        return 0


    @command(
        "vet",
        "vet the change folders against each one's tier and stage",
        arg("--strict", action="store_true", help="exit 1 if any problem is found"),
    )

### Call 14

Command:
    grep -n "gate_queue" scripts/sdlc.py | head; grep -n "def _queue_lines\|queue" scripts/sdlc.py | sed -n 1,200p | grep -n "def \|print\|f\"" | head -30
Exit: 0
Output:
    3457:# (`tests/test_gate_queue.py`), and `gate_queue()` shows that queue to `status` and the board.
    3830:def gate_queue(home: Path) -> list[dict]:
    12159:    if queue := a.get("gate_queue"):
    12436:    a["gate_queue"] = gate_queue(home)
    3:3798:def _queue_tickets(common: Path, mine: str | None = None, clear: bool = False) -> list[dict]:
    4:3820:def _queue_at(common: Path, mine: str | None = None, clear: bool = False) -> list[dict]:
    7:3830:def gate_queue(home: Path) -> list[dict]:
    18:12160:        print(f"\n■ Gate queue: {len(queue)}")

### Call 15

Command:
    sed -n 12150,12180p scripts/sdlc.py; sed -n 130,240p tests/test_gate_queue.py; sed -n 1,80p tests/test_gate_queue.py; sed -n 660,720p tests/test_gate_queue.py
Exit: 0
Output:
            before = sorted(p.name for p in where.glob("sdlc-factory-gate-*"))
            assert [(q["change"], q["level"], q["dependents"]) for q in sdlc.gate_queue(root)] == [
                (NAME, "land", 2),
                ("010-build", "normal", 0),
            ]
            lines = _status(root, capsys, monkeypatch)
            at = lines.index("■ Gate queue: 2")
            assert lines[at + 1].split()[:5] == ["1.", NAME, "gate", "(7)", "land"], lines[at + 1]
            assert "2 open changes wait on it" in lines[at + 1] and re.search(
                r"waited \d+s", lines[at + 1]
            )
            assert lines[at + 2].split()[:5] == ["2.", "010-build", "agent", "(1)", "normal"]
            assert [(q["kind"], q["weight"]) for q in sdlc.gate_queue(root)] == [
                ("gate", 7), ("agent", 1)
            ]  # fmt: skip
            assert sorted(p.name for p in where.glob("sdlc-factory-gate-*")) == before
            assert all(p.exists() for p in dead), "status removed a dead ticket"
        finally:
            for token, fd in tickets:
                factory._drop_ticket(where, token, fd)

### Call 16

Command:
    sed -n 150,240p scripts/board.py; grep -n "_mark_waits\|def _mark" scripts/board.py; grep -n "gateQueue\|function h(\|gate_queue" scripts/board.html
Exit: 0
Output:
        if common is None:
            return False
        try:
            fd = os.open(common / name, os.O_RDONLY)
        except OSError:
            return False
        try:
            if not sdlc._try_lock(fd):
                return True
            _release(fd)
            return False
        except OSError:
            return False
    162:    _mark_waits(changes)
    172:def _mark_waits(changes: list[dict]) -> None:
    199:def _mark_unattended(home: Path, changes: list[dict]) -> None:
    267:function h(tag, attrs, ...children) {
    729:// The gate queue's strip (309, 355), from `st.gate_queue` alone: each step waiting for the
    732:function gateQueue(q) {
    759:  const strip = gateQueue(st.gate_queue);

### Call 17

Command:
    sed -n 700,800p scripts/board.html; grep -n "waits_on\|parked\|function card\|function cardNode\|unattended" scripts/board.html | head -30
Exit: 0
Output:
        const seeds = col.key === "designing" ? drafts : [];
        const n = cards.length + seeds.length;
        return h("section", { class: `col ${col.key}`, "aria-label": col.label },
          h("div", { class: "col-head" }, h("h2", {}, col.label), h("span", { class: "who" }, col.who),
            h("span", { class: "count" }, n || "")),
          n ? [...seeds.map(seedCard), ...cards.map(card)] : h("div", { class: "empty" }, "nothing waiting here"));
      });
      $("board").replaceChildren(...cols);
      for (const d of $("board").querySelectorAll("details.fold")) d.open = unfolded.has(d.dataset.fold);
      if (heldFold && !open) {
        const back = document.querySelector(`details.fold[data-fold="${CSS.escape(heldFold.dataset.fold)}"] summary`);
        if (back) back.focus();
      }
    79:/* An autopilot run (245): a border while it runs unattended, and its band above the columns. */
    133:.step.parked { border-style: dashed; }
    484:const STEP_WORDS = { done: "✓ ", current: "now: ", paused: "waiting on you: ", parked: "⏸ ", stopped: "stopped: ", todo: "" };
    514:  if (land && p.unattended) parts.push(h("div", { class: "meta" }, "running unattended: train --run takes each step"));
    557:function card(c) {
    718:    h("strong", {}, "autopilot running unattended"),
    724:    h("span", {}, `opened ${a.counts.opened} · built ${a.counts.built} · landed ${a.counts.landed} · parked ${a.counts.parked}`),

### Call 18

Command:
    sed -n 557,620p scripts/board.html; grep -n "_ready_split\|_idle_split" scripts/closing.py | head
Exit: 0
Output:
            `${c.gate.command}: ${c.gate.summary ? c.gate.summary + ", " : ""}exit ${c.gate.exit}`) : null,
          c.rebasing ? h("span", { class: "badge rebasing" }, "rebasing") : null,
          c.answered ? h("span", { class: "badge answered" }, "escalated: answered") : null,
          c.opened_by === "autopilot" ? h("span", { class: "badge autopilot" }, "autopilot") : null,
          chip ? h("span", { class: "badge" }, chip) : null),
        h("div", { class: "title" }, c.title.replace(/^\d+\s*—\s*/, "") || c.slug),
        h("div", { class: "meta" }, meta),
        // A ship run by hand under way (245), only from its marker's reading.
        c.shipping ? h("div", { class: "meta" }, `shipping: ${c.shipping.step}`) : null,
        factory && c.rounds.length ? h("div", { class: "rounds" }, c.rounds.map(roundRow)) : null,
        factory && c.progress ? progressRow(c.progress) : null,
        factory && c.assumed.length ? h("div", { class: "meta" }, `${c.assumed.length} default(s) assumed`) : null,
        factory ? h("div", { class: "meta" }, money(c.cost)) : null,
        state ? h("div", { class: "state" }, state) : null,
        flags,
    382:def _ready_split(
    417:def _idle_split(
    429:    `_ready_split()` reads it."""
    467:            split = _ready_split(main, branch, folder, events, ready, landing or closed, closed)
    474:                idle = _idle_split(main, branch, folder, events, start, ready, intervals)

### Call 19

Command:
    sed -n 360,490p scripts/closing.py; grep -n "READY_CAUSES\|IDLE_CAUSES\|def _claim\|def ready_split\|def idle_split\|wait_slot\|idle_slot" scripts/metrics.py | head -40
Exit: 0
Output:
        A day the platform can't place falls back to UTC midnight."""
    145:`READY_CAUSES`), as six fields right after it: `wait_checks` (its acceptance checks run before
    147:under way), `wait_gate` (the hand gate running, its `Seconds:`, from 343), `wait_slot` (the hand
    154:by cause (343, `IDLE_CAUSES`), as five fields right after `idle=`: `idle_decide` (a `decided`,
    157:round that made it ready), `idle_slot` (their `Waited:`) and `idle_rest`, the minutes the others
    1784:READY_CAUSES = ("checks", "asked", "train", "gate", "slot", "rest")
    1802:def _claim(
    1823:def ready_split(
    1830:    """`ready_wait`, `ready` to `end`, in seconds by cause (`READY_CAUSES`): each of `timed`'s
    1834:    out = dict.fromkeys(READY_CAUSES, 0.0)
    1835:    out.update(_claim(ready, end, timed, READY_CAUSES[:3], []))
    1836:    left = max(0.0, (end - ready).total_seconds()) - sum(out[c] for c in READY_CAUSES[:3])
    1847:IDLE_CAUSES = ("decide", "asked", "gate", "slot", "rest")
    1850:def idle_split(
    1859:    (`IDLE_CAUSES`): `timed`'s `decide` and `asked` intervals clipped to `first`..`ready` with the
    1864:    out = dict.fromkeys(IDLE_CAUSES, 0.0)
    1866:    out.update(_claim(first, ready, timed, IDLE_CAUSES[:2], agents))
    1867:    left -= sum(out[c] for c in IDLE_CAUSES[:2])
    1898:        ("idle", idle, "idle_", IDLE_CAUSES),
    1899:        ("ready_wait", split, "wait_", READY_CAUSES),

### Call 20

Command:
    sed -n 130,170p scripts/metrics.py; sed -n 1775,1930p scripts/metrics.py
Exit: 0
Output:
    RUNTIME_CAP = 64


    def runtime_trailer(events: list[dict], role_models, plugin: str | None) -> str | None:
        """What the change ran on as the `Sdlc-Runtime` line: the Claude Code versions and models of
        its `runtime` events, the factory roles' models (`role_models`, from `runs/costs.jsonl`) and
        the plugin's version, each part sorted, deduplicated and a word; a part not known is left out,
        and None when none is. Every value is `_model_word()`: a `,` would split it, a `:` make it a
        pair; and each is cut at `RUNTIME_CAP` characters, so an odd transcript value makes no very
        long line."""

        def words(values) -> str:
            found = {_model_word(v.strip())[:RUNTIME_CAP] for v in values if str(v).strip()}
            return ",".join(sorted(found))

        ran = [e for e in events if e.get("kind") == "runtime"]
        parts = {
            "claude": words(str(e["claude"]) for e in ran if "claude" in e),
            "models": words([*(str(e["model"]) for e in ran if "model" in e),
                             *(str(m) for m in role_models or () if m)]),

### Call 21

Command:
    grep -n "READY_SPLIT\|IDLE_SPLIT\|READY_NAMES\|IDLE_NAMES\|def _pipeline\|pipeline_counts\|READY_CAUSES\|IDLE_CAUSES" scripts/retro.py | head -40
Exit: 0
Output:
    1388:def _pipeline(home: Path, changes: list[dict], previous: list[dict] | None) -> dict:
    1390:    left in its change's commit (`factory_records.pipeline_counts()`) and its `Sdlc-Landed`: the
    1401:    counts = sdlc.factory_records.pipeline_counts
    1641:# What a ready change waited on (`metrics.READY_CAUSES`, 308, 343), as the report names each.
    1642:READY_NAMES = {
    1649:READY_SPLIT = ("checks", "asked", "train", "slot", "rest")
    1651:# What a factory change's idle time went on (`metrics.IDLE_CAUSES`, 343), as the report names
    1653:IDLE_NAMES = {
    1683:    `ready_causes`, each of `metrics.READY_CAUSES`' share of `ready_wait` over the changes whose
    1684:    line carries 308's five `wait_*` fields (`READY_SPLIT`), `gate`'s over those of them that
    1718:             and all(isinstance(lead.get(f"wait_{c}"), int) for c in READY_SPLIT)]  # fmt: skip
    1720:        _cause_shares(split, "ready_wait", "wait_", sdlc.metrics.READY_CAUSES)
    1728:                     for c in sdlc.metrics.IDLE_CAUSES)]  # fmt: skip
    1729:    idle_causes = _cause_shares(idled, "idle", "idle_", sdlc.metrics.IDLE_CAUSES)
    1750:        ("Ready and waiting by cause", "ready_causes", READY_NAMES),
    1751:        ("Idle by cause", "idle_causes", IDLE_NAMES),
    2433:def _pipeline_speed_text(pipeline: dict | None, window: dict) -> str:
    2477:def _pipeline_quality_text(pipeline: dict | None) -> str:

### Call 22

Command:
    sed -n 1388,1520p scripts/retro.py; sed -n 1636,1760p scripts/retro.py
Exit: 0
Output:
            ["Tier", "Way", "Changes", "Median lead", "85th percentile"],
            [[r["tier"], r["way"], r["n"], _hm(r["median"]), _hm(r["p85"])] for r in lead["groups"]],
        )
        said = [
            f"{LEAD_NAMES[k]} {round(v['share'] * 100)}% (of {v['changes']})"
            for k, v in lead["shares"].items()
        ]
        text = f"\n\nLead time's shares: {', '.join(said)}." if said else ""
        for title, key, names in (
            ("Ready and waiting by cause", "ready_causes", READY_NAMES),
            ("Idle by cause", "idle_causes", IDLE_NAMES),
        ):
            causes = lead.get(key) or {}
            if causes:
                # The count most causes share heads the sentence; a cause counted over fewer says so.
                n = Counter(v["changes"] for v in causes.values()).most_common(1)[0][0]
                by = ", ".join(
                    f"{names[k]} {round(v['share'] * 100)}%"
                    + (f" (of {v['changes']})" if v["changes"] != n else "")
                    for k, v in causes.items()

### Call 23

Command:
    grep -n "def _record_land\|def _before_commit\|LAND_TIMES\b" plugins/factory/scripts/*.py | head -20; grep -n "def _utc_now" -A4 plugins/factory/scripts/factory.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:3706:def _record_land(
    plugins/factory/scripts/factory.py:3747:        with (folder / LAND_TIMES).open("a", encoding="utf-8", newline="\n") as f:
    plugins/factory/scripts/factory.py:6086:LAND_TIMES = Path("runs") / "land-times.jsonl"
    plugins/factory/scripts/factory.py:8349:def _before_commit(folder: Path) -> bool:
    plugins/factory/scripts/factory.py:8558:# cost line, its step and the time of the step it left, `_record_land()`'s `LAND_TIMES`, a fresh
    plugins/factory/scripts/factory.py:8562:    COSTS, LAND_STEP, LAND_TIMES, Path("runs") / "builder.sessions",
    3546:def _utc_now() -> str:
    3547-    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    3548-
    3549-
    3550-def read_step(text: str) -> dict | None:

### Call 24

Command:
    sed -n 8545,8600p plugins/factory/scripts/factory.py; grep -n "LAND_RECORDS\|RUN_RECORDS" plugins/factory/scripts/*.py | head -20
Exit: 0
Output:
    BUG_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2})-(\d+)\]\s*\[bug\]\s*(.+)$")
    NIT_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2}-\d+)\]\s*\[nit\]")
    FIELD_RE = re.compile(r"^(Severity|Paths|Introduced by):\s*(.+)$")
    FENCE_RE = re.compile(r"^\s*(```|~~~)")
    TRAILER_RE = re.compile(r"^Sdlc-(Fixes|Base):\s*(.*)$")
    CLOSE_PREFIX = "Close "
    # Where the eval and the review write, uncommitted: a folder that ignores itself, so a run never
    # dirties a checkout and needs nothing of setup.
    REPORTS = Path(".sdlc") / "reports"
    REPORT_KINDS = ("eval", "review")
    SCORE_RE = re.compile(r"^- ([a-z]+): (\d+) of (\d+) caught")


    def _words(rest: str) -> tuple[str | None, dict[str, str]]:
        """An `Sdlc-*` line's value: its leading name, when the first word isn't `key=value`, and its
        `key=value` words. Copied from `metrics.parse_trailers`, values kept as text."""
        words = rest.split()
        name = words[0] if words and "=" not in words[0] else None
        fields = {}
        for word in words[1:] if name else words:

### Call 25

Command:
    grep -n "amend\|dirty\|uncommitted\|status --porcelain" plugins/factory/scripts/landing.py | head -40
Exit: 0
Output:
    2044:    if dirty:
    2048:            return "HEAD isn't the landing's commit, so its record has nothing to be amended into"
    2050:        if factory._git(root, "commit", "-q", "--amend", "--no-edit") is None:
    2057:    board) over the raw `why`, then amended in with the round it stopped on, as `_amend_record()`
    2059:    rebase it. Nothing has landed yet, so the commit is still the branch's own; an amend that
    2060:    can't be made leaves the record uncommitted, as before."""
    2062:    _amend_record(root, folder)
    2084:    if why := _amend_record(root, folder):
    2085:        return _close_stopped(root, folder, why, _amend_plain(why, folder.name.split("-")[0]))
    2100:    its `runs/land-train.md` and record amended in, and after the close the train records it
    2114:    # Before the amend, so the step is in the commit close merges.
    2117:    # passed: the script's rule, never only the skill's. Read before the amend moves `HEAD`. Only
    2148:    # recorded before the amend so the commit it was found on carries it.
    2150:    # The landing's review rounds join carry's record before it is amended in, every rerun
    2167:        if why := _amend_record(root, folder):
    2168:            return _close_stopped(root, folder, why, _amend_plain(why, num))
    2184:        if why := _amend_record(root, folder):
    2185:            return _close_stopped(root, folder, why, _amend_plain(why, num))
    2232:        _amend_record(root, folder)
    2289:    land-fix`) and then every reviewer at the run's depth. `commit`: amend what the builder

### Call 26

Command:
    grep -n "def build_hash\|def _tree_hashes\|def accept_build\|def landed_build" -A22 plugins/factory/scripts/factory.py | grep -n "work\|exclude\|runs\|folder\|:(exclude\|def " | head -30
Exit: 0
Output:
    25:4153:def build_hash(folder: Path, n: int) -> str:
    29:4157-    for path in (folder / "build" / f"round-{n}.md", snapshot_path(folder, n)):
    35:4163-def land_gate_path(folder: Path, n: int) -> Path:
    38:4166-    return folder / "build" / f"land-{n}.gate.md"
    41:4169-def land_build_path(folder: Path, n: int) -> Path:
    44:4172-    return folder / "build" / f"land-{n}.build.md"
    47:4175-def land_checks_path(folder: Path, n: int) -> Path:
    49:4469:def landed_build(root: Path) -> str:
    54:4474-# The gate a person runs by hand, `sdlc.py gate NNN`, and its record `build/gate.md`: on a factory
    62:4482-def _hand_paths(checkout: Path, base: str) -> tuple[str | None, list[str]]:
    67:4487-    untracked = _git(checkout, "ls-files", "-z", "--others", "--exclude-standard") or ""
    68:4488-    own = (f"{work_rel(checkout)}/", COUNTER)
    73:8198:def accept_build(root: Path, folder: Path) -> str:
    75:8200-    where `precheck` runs, and `stage: test`, the same digest at both, 308 R6), a digest of every
    76:8201-    path it touches outside its folder and of its `checks.md`, so the record, in the folder, never
    79:8204-    folder, so a rerun matches the `PASS` it shipped on, and an edit since doesn't (308 R12)."""
    80:8205-    meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    82:8207-    uncommitted = stage == "shipped" and _commit_failed(root, folder)
    89:8214-    checks = folder / "checks.md"
    94:8219-def _accept_by() -> str | None:

### Call 27

Command:
    sed -n 4455,4475p plugins/factory/scripts/factory.py
Exit: 0
Output:
            _append_ledger(root, _closes_line(folder.name, value))


    def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
        """Why a writer won't append to the record at `path`: it exists and isn't `vouched()`, so a
        genuine attempt written after a forged one would vouch for both. None to go ahead."""
        if not path.is_file() or vouched(root, folder, path):
            return None
        rel = path.relative_to(folder).as_posix()
        return (f"{rel} isn't a record the script wrote: remove it, then run this again; nothing "
                "was run")  # fmt: skip


    def landed_build(root: Path) -> str:
        """The change as a landing gates it: its commit, rebased onto the base branch."""
        return (_git(root, "rev-parse", "HEAD") or "")[:16]


    # The gate a person runs by hand, `sdlc.py gate NNN`, and its record `build/gate.md`: on a factory
    # run at `stage: test` it clears the approver's `gate` reasons, while its last attempt is a PASS on

### Call 28

Command:
    grep -n "def _gate_spreads\|def _spread" -A25 scripts/retro.py | head -60; sed -n 2433,2480p scripts/retro.py
Exit: 0
Output:
            f"- Ejections: {e['total']} ({causes}), in {e['changes']} of {n} landings.",
            f"- Bisections: {land['bisections']['total']} "
            f"({_num(land['bisections']['per_change'])} per change), over {n}.",
            f"- Base moves: {land['base_moves']['total']} "
            f"({_num(land['base_moves']['per_change'])} per change), in "
            f"{land['base_moves']['changes']} of {n}.",
            f"- Accept stops: {land['accept_stops']['total']} "
            f"({_num(land['accept_stops']['per_change'])} per change), in "
            f"{land['accept_stops']['changes']} of {n}.",
            f"- Conflicts: {land['conflicts']['landing']} at landing, {land['conflicts']['ship']} at "
            "ship.",
            _coverage_line("landing", land),
        ]
        return "Pipeline:\n\n" + "\n".join(lines)


    def _pipeline_quality_text(pipeline: dict | None) -> str:
        """Quality's pipeline part: the red-gate rate per build, the round check's misses (321), the
        share of runs at full depth, and the landings with paths no review read, each with its `n`;
        nothing with no factory change, which the escapes' part already says."""

### Call 29

Command:
    sed -n 112,132p tests/test_gate_queue.py; sed -n 640,665p tests/test_gate_queue.py; sed -n 720,760p tests/test_gate_queue.py
Exit: 0
Output:
    def _dead_ticket(root: Path, token: <redacted> = "1-deadbeef") -> list[Path]:
        """A ticket whose lock no process holds, as a gate killed mid-wait leaves it."""
        common = _common(root)
        paths = [common / factory.TICKET_NAME.format(token), common / factory.TICKET_LOCK.format(token)]
        paths[0].write_text(json.dumps({"change": "009-gone", "level": "land", "dependents": 9,
                                        "pid": 1, "since": 1.0}), encoding="utf-8")  # fmt: skip
        paths[1].write_text("", encoding="utf-8")
        return paths


    def _status(root: Path, capsys, monkeypatch) -> list[str]:
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
        capsys.readouterr()
        sdlc.main()
        return capsys.readouterr().out.splitlines()


    def test_status_shows_each_kind_waiting(tmp_path, capsys, monkeypatch) -> None:

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_gate_queue.py")
    t = p.read_text()
    old = """        '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7}',
            "[1, 2]",
    """
    new = """        '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7}',
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, '
            '"cause": "memory"}',
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, '
            '"cause": "slots"}',
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, '
            '"cause": 3}',
            "[1, 2]",
    """
    assert old in t
    t = t.replace(old, new, 1)
    t += '''

    # ---------------------------------------------------------------- 359: why a step waits


    TICKET = {"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1.0}


    @pytest.mark.portable
    @pytest.mark.parametrize("mod", [factory, records], ids=["factory", "records"])
    def test_a_ticket_without_a_cause_still_reads(mod) -> None:
        """359 R1: a ticket's `cause` reads as written when it is `slots` or `memory`; without one,
        or with any other value, the ticket still reads, its cause None."""
        for cause in ("slots", "memory"):
            assert mod.read_ticket(json.dumps({**TICKET, "cause": cause}))["cause"] == cause
        assert mod.read_ticket(json.dumps(TICKET))["cause"] is None
        for odd in ("pool", 1, None, ["slots"]):
            found = mod.read_ticket(json.dumps({**TICKET, "cause": odd}))
            assert found is not None and found["cause"] is None, odd


    def test_status_names_each_waits_cause(tmp_path, capsys, monkeypatch) -> None:
        """359 R6: `gate_queue()` gives each ticket's cause as `slots`, `memory` or `unknown`, and
        `status` prints it on the ticket's line."""
        root = _change(tmp_path)
        where = _common(root)
        tickets = [factory._take_ticket(where, f"01{n}-x", "normal", 0, "gate", 1) for n in range(3)]
        try:
            for (token, _), cause in zip(tickets, ("slots", "memory"), strict=False):
                path = where / factory.TICKET_NAME.format(token)
                path.write_text(json.dumps({**json.loads(path.read_text()), "cause": cause}))
            causes = {q["change"]: q["cause"] for q in sdlc.gate_queue(root)}
            assert causes == {"010-x": "slots", "011-x": "memory", "012-x": "unknown"}
            lines = _status(root, capsys, monkeypatch)
            at = lines.index("■ Gate queue: 3")
            said = {ln.split()[1]: ln for ln in lines[at + 1 : at + 4]}
            assert "slots full" in said["010-x"] and "memory pressure" in said["011-x"]
            assert "cause unknown" in said["012-x"]
        finally:
            for token, fd in tickets:
                factory._drop_ticket(where, token, fd)
    '''
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_gate_queue.py -k "cause or copies_are" -p no:randomly 2>&1 | tail -15
Exit: 0
Output:
            tickets = [factory._take_ticket(where, f"01{n}-x", "normal", 0, "gate", 1) for n in range(3)]
            try:
                for (token, _), cause in zip(tickets, ("slots", "memory"), strict=False):
                    path = where / factory.TICKET_NAME.format(token)
                    path.write_text(json.dumps({**json.loads(path.read_text()), "cause": cause}))
    >           causes = {q["change"]: q["cause"] for q in sdlc.gate_queue(root)}
                                       ^^^^^^^^^^
    E           KeyError: 'cause'

    tests/test_gate_queue.py:733: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_gate_queue.py::test_a_ticket_without_a_cause_still_reads[factory]
    FAILED tests/test_gate_queue.py::test_a_ticket_without_a_cause_still_reads[records]
    FAILED tests/test_gate_queue.py::test_status_names_each_waits_cause - KeyErro...
    3 failed, 13 passed, 24 deselected in 2.02s

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for f, docold in (("plugins/factory/scripts/factory.py", None), ("scripts/factory_records.py", None)):
        p = Path(f)
        t = p.read_text()
        old = '    return {k: data[k] for k in ("change", "level", "dependents", "pid", "since", "kind", "weight")}\n'
        new = ('    fields = ("change", "level", "dependents", "pid", "since", "kind", "weight")\n'
               '    cause = data.get("cause")\n'
               '    return {**{k: data[k] for k in fields}, "cause": cause if cause in TICKET_CAUSES else None}\n')
        assert t.count(old) == 1, f
        t = t.replace(old, new)
        old2 = 'TICKET_KINDS = ("gate", "accept", "agent")\n'
        assert t.count(old2) == 1
        t = t.replace(old2, old2 + ('# Why a waiting step waits (359 R2): its slots not free, or free with the machine short of memory.\n'
                                    'TICKET_CAUSES = ("slots", "memory")\n'), 1)
        p.write_text(t)
    EOF
    grep -n "more; a ticket without the last two" plugins/factory/scripts/factory.py
Exit: 0
Output:
    4833:    more; a ticket without the last two, an older writer's, is `kind: gate` with `weight: 1`."""

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = "    more; a ticket without the last two, an older writer's, is `kind: gate` with `weight: 1`.\"\"\""
    new = ("    more; a ticket without the last two, an older writer's, is `kind: gate` with `weight: 1`.\n"
           "    `cause`, why it waits (359 R1), is one of `TICKET_CAUSES` as written, else None: a cause\n"
           "    never takes a ticket out of the queue.\"\"\"")
    t = t.replace(old, new)
    p.write_text(t)
    p = Path("scripts/factory_records.py")
    t = p.read_text()
    old = "    without `kind` and `weight` is one gate slot.\"\"\""
    assert old in t
    t = t.replace(old, "    without `kind` and `weight` is one gate slot, and its `cause` None unless `TICKET_CAUSES`.\"\"\"")
    p.write_text(t)
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    old = '''         "waited": max(0, int(now - t["since"])), "kind": t["kind"], "weight": t["weight"]}'''
    new = '''         "waited": max(0, int(now - t["since"])), "kind": t["kind"], "weight": t["weight"],
             "cause": t["cause"] or "unknown"}'''
    assert old in t
    t = t.replace(old, new)
    old = '''    step and the `weight` it waits to take. Read-only: each ticket lock is opened read-only and
        none is created or removed. Empty outside git."""'''
    new = '''    step and the `weight` it waits to take, and its `cause` (359 R6): `slots`, `memory`, or
        `unknown` for a ticket that names none. Read-only: each ticket lock is opened read-only and
        none is created or removed. Empty outside git."""'''
    assert old in t
    t = t.replace(old, new)
    old = '''            print(f"    {i}. {q['change']}  {q['kind']} ({q['weight']})  {q['level']}  "
                      f"{q['dependents']} open changes wait on it  waited {q['waited']}s")  # fmt: skip'''
    new = '''            print(f"    {i}. {q['change']}  {q['kind']} ({q['weight']})  {q['level']}  "
                      f"{q['dependents']} open changes wait on it  waited {q['waited']}s  "
                      f"{CAUSE_WORDS.get(q.get('cause'), CAUSE_WORDS['unknown'])}")  # fmt: skip'''
    assert old in t
    t = t.replace(old, new)
    old = "def park_line(park: dict) -> str:"
    new = '''# Why a step waits for the machine (359 R6, R8), in the words `status` and the board's card say.
    CAUSE_WORDS = {"slots": "slots full", "memory": "memory pressure", "unknown": "cause unknown"}


    def park_line(park: dict) -> str:'''
    t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_gate_queue.py -p no:randomly 2>&1 | tail -3
Exit: 0
Output:
    ........................................                                 [100%]
    40 passed in 16.70s

### Call 33

Command:
    sed -n 404,445p tests/test_gate_queue.py; sed -n 100,130p tests/test_machine.py; grep -n "^def _repo" -A8 tests/test_machine.py
Exit: 0
Output:
        (2, 1, 1, 1, 2),
        (2, 2, 1, 1, 2),
        (10, 1, 7, 1, 2),
        (10, 2, 3, 1, 2),
        (64, 1, 48, 1, 2),
        (64, 2, 24, 1, 2),
    ]


    @pytest.mark.portable
    @pytest.mark.parametrize(("slots", "jobs", "gate", "agent", "ui"), WEIGHTS)
    293:def _repo(tmp_path: Path) -> Path:
    294-    root = tmp_path / "repo"
    295-    root.mkdir()
    296-    subprocess.run(["git", "init", "-q", "-b", "main", str(root)], check=True)
    297-    return root
    298-
    299-
    300-def _full(root: Path, machine: dict, kind: str, change: str) -> None:
    301-    """Assert that a step of `kind` finds no room now: it gives up at the (short) `SLOT_WAIT`."""

### Call 34

Command:
    cat >> tests/test_gate_queue.py <<'EOF'


    def _ticket_causes(root: Path) -> list:
        out = []
        for path in _common(root).glob(factory.TICKET_GLOB):
            try:
                out.append(json.loads(path.read_text(encoding="utf-8")).get("cause"))
            except (OSError, ValueError):
                continue  # caught mid-replace
        return out


    @pytest.mark.parametrize("cause", ["slots", "memory"])
    def test_a_waiting_ticket_names_its_cause(tmp_path, monkeypatch, cause) -> None:
        """359 R2: a step that waits rewrites its own ticket with why: `slots` while the slots it
        needs aren't free, `memory` while it could take them but the machine reports pressure."""
        root = _repo(tmp_path)
        monkeypatch.setattr(factory, "SLOT_WAIT", 3.0)
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
        monkeypatch.setattr(factory, "_short_of_memory", lambda: cause == "memory")
        holder = _holder(root, tmp_path) if cause == "slots" else None
        raised = []

        def wait() -> None:
            try:
                with factory.machine_slots(root, factory.machine_of(1, 1), NAME):
                    pass
            except factory.SlotWaitExpired as e:
                raised.append(e)

        thread = threading.Thread(target=wait)
        thread.start()
        try:
            _until(lambda: cause in _ticket_causes(root))
        finally:
            thread.join(timeout=30)
            if holder:
                _kill(holder)
        assert raised, "it ran while it should have waited"


    def test_a_wait_that_cant_be_recorded_still_runs_its_step(tmp_path, monkeypatch) -> None:
        """359 R3: with every recording write raising (the ticket's cause, the hold, the memory
        reading, the wait's row), a step that waited still takes its slot, runs and returns as
        before."""
        root = _repo(tmp_path)
        folder = root / "folder"
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
        reads = iter([True, True, True])
        monkeypatch.setattr(factory, "_short_of_memory", lambda: next(reads, False))
        tried = []

        def refuse(*a, **k):
            tried.append(a[0])
            raise OSError("read-only")

        monkeypatch.setattr(factory, "_record_write", refuse)
        with factory.machine_slots(
            root, factory.machine_of(1, 1), NAME, step="gate", record=folder
        ) as (slot, waited):
            ran = (slot, waited)
        assert ran[0] == 0 and ran[1] > 0, ran
        names = {Path(p).name for p in tried}
        assert factory.MACHINE_READING in names and "machine-waits.jsonl" in names
        assert any(n.startswith("sdlc-factory-gate-ticket-") for n in names)
        assert any(n.startswith("sdlc-factory-gate-hold-") for n in names)
        assert not folder.exists() and _tickets(root) == []
        assert not list(_common(root).glob("sdlc-factory-gate-hold-*"))
    EOF
    uv run --group dev pytest -q tests/test_gate_queue.py -k "names_its_cause or cant_be_recorded" -p no:randomly 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_gate_queue.py::test_a_waiting_ticket_names_its_cause[slots]
    FAILED tests/test_gate_queue.py::test_a_waiting_ticket_names_its_cause[memory]
    FAILED tests/test_gate_queue.py::test_a_wait_that_cant_be_recorded_still_runs_its_step
    3 failed, 40 deselected in 40.31s

### Call 35

Command:
    cat >> tests/test_machine.py <<'EOF'


    # ---------------------------------------------------------------- 359: what a step publishes

    RECORDS = _load("factory_records_machine", ROOT / "scripts" / "factory_records.py")


    def _holds(root: Path) -> list[dict]:
        return [json.loads(p.read_text(encoding="utf-8"))
                for p in sorted(_common(root).glob(factory.HOLD_GLOB))]  # fmt: skip


    def test_a_step_holding_slots_says_so_and_clears_it(tmp_path) -> None:
        """359 R4: while a step holds its slots it keeps a hold in the git common dir (its change,
        kind, step, weight, slots and since) whose lock is held; the hold goes however the step
        ends."""
        root = _repo(tmp_path)
        machine = factory.machine_of(10)
        with factory.machine_slots(root, machine, "008-x", "ui-agent", step="agent") as (slot, _):
            [hold] = _holds(root)
            assert hold["change"] == "008-x" and hold["kind"] == "agent" and hold["step"] == "agent"
            assert hold["weight"] == 2 and len(hold["slots"]) == 2 and slot in hold["slots"]
            assert isinstance(hold["since"], int | float)
            [lock] = _common(root).glob("sdlc-factory-gate-hold-*.lock")
            assert factory._ticket_alive(lock), "the hold's lock isn't held"
        assert not list(_common(root).glob("sdlc-factory-gate-hold-*"))
        with pytest.raises(RuntimeError), factory.machine_slots(root, machine, "008-x", "gate"):
            assert _holds(root)[0]["step"] == "gate", "a hold's step defaults to its kind"
            raise RuntimeError("the step failed")
        assert not list(_common(root).glob("sdlc-factory-gate-hold-*"))


    def _dead_hold(root: Path) -> list[Path]:
        common = _common(root)
        paths = [common / factory.HOLD_NAME.format("1-dead"), common / factory.HOLD_LOCK.format("1-dead")]
        paths[0].write_text(json.dumps({"change": "009-gone", "kind": "gate", "step": "gate",
                                        "weight": 3, "slots": [0, 1, 2], "since": 1.0}))  # fmt: skip
        paths[1].write_text("")
        return paths


    def test_a_dead_hold_is_cleared_by_the_factory_alone(tmp_path) -> None:
        """359 R4: a hold whose lock no process holds is a step gone; the next step to hold slots
        removes it, json first."""
        root = _repo(tmp_path)
        dead = _dead_hold(root)
        with factory.machine_slots(root, factory.machine_of(4), "008-x", "agent"):
            assert [h["change"] for h in _holds(root)] == ["008-x"]
        assert not any(p.exists() for p in dead)


    @pytest.mark.parametrize(("raw", "kept"), [(None, None), (False, False), (True, True)])
    def test_each_memory_reading_is_kept_for_the_board(tmp_path, monkeypatch, raw, kept) -> None:
        """359 R5: each memory reading `machine_slots()` makes is kept in `MACHINE_READING`: the
        pressure (`null` for no reading) and when, as a UTC stamp."""
        root = _repo(tmp_path)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.2)
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
        monkeypatch.setattr(factory, "memory_pressure", lambda: raw)
        try:
            with factory.machine_slots(root, factory.machine_of(4), "008-x", "agent"):
                pass
        except factory.MemoryWaitExpired:
            assert raw is True
        data = json.loads((_common(root) / factory.MACHINE_READING).read_text(encoding="utf-8"))
        assert data["pressure"] is kept
        datetime.strptime(data["at"], "%Y-%m-%dT%H:%M:%SZ")


    def _rows(folder: Path) -> list[dict]:
        path = folder / factory.MACHINE_WAITS
        return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines()]


    @contextmanager
    def _busy_for(root: Path, slots: int, seconds: float):
        """Hold every slot of the pool from this process, letting them go after `seconds`."""
        import threading

        stack = ExitStack()
        _hold_all(stack, root, slots)
        timer = threading.Timer(seconds, stack.close)
        timer.start()
        try:
            yield
        finally:
            timer.cancel()
            stack.close()


    WAIT_STEPS = {"gate": "gate", "check": "check", "accept": "accept", "precheck": "precheck",
                  "agent": "agent"}  # fmt: skip


    @pytest.mark.parametrize("kind", list(WAIT_STEPS))
    def test_each_heavy_step_records_its_wait(tmp_path, capfd, monkeypatch, kind) -> None:
        """359 R10: a step that waited past the grace appends one row to its change's
        `runs/machine-waits.jsonl`: its step and kind, since and until, the seconds under each cause,
        and that it took its slots."""
        root, _, _ = _step_change(tmp_path, monkeypatch, kind)
        folder = root / ".sdlc" / "work" / NAME
        monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
        with _busy_for(root, 6, 0.8):
            STEPS[kind](root)
        [row] = _rows(folder)
        assert row["step"] == WAIT_STEPS[kind] and row["took"] is True, row
        assert row["kind"] == ("agent" if kind == "agent" else "accept" if kind in ("accept", "precheck")
                               else "gate")  # fmt: skip
        assert row["pool"] >= 0.5 and row["memory"] == 0, row
        since = datetime.strptime(row["since"], "%Y-%m-%dT%H:%M:%SZ")
        assert since <= datetime.strptime(row["until"], "%Y-%m-%dT%H:%M:%SZ")


    def test_a_step_that_never_waited_records_nothing(tmp_path, capfd, monkeypatch) -> None:
        """359 R10: a step that took its slots at once writes no row; a step with no change folder
        (a seed's or autopilot's own session) writes none even when it waited."""
        root, _, _ = _step_change(tmp_path, monkeypatch, "check")
        folder = root / ".sdlc" / "work" / NAME
        STEPS["check"](root)
        assert not (folder / factory.MACHINE_WAITS).exists()
        machine = factory.machine_of(6)
        with _busy_for(root, 6, 0.6), factory.machine_slots(root, machine, "seed-1", "agent",
                                                            step="agent") as (_, waited):  # fmt: skip
            assert waited > 0
        assert not list(root.rglob("machine-waits.jsonl"))


    def test_an_expired_wait_is_recorded(tmp_path, capfd, monkeypatch) -> None:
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


    def test_machine_wait_rows_read_old_and_odd_shapes() -> None:
        """359 R11: `machine_waits()` reads each row; one with neither `pool` nor `memory` is its
        whole span `unknown`; one without both times, or out of order, is passed over; it never
        raises. `machine_spans()` lays each row's span out by cause."""
        rows = "\n".join([
            json.dumps({"step": "gate", "kind": "gate", "since": "2026-12-13T10:00:00Z",
                        "until": "2026-12-13T10:01:40Z", "pool": 60, "memory": 40, "took": True}),
            json.dumps({"step": "agent", "since": "2026-12-13T11:00:00Z",
                        "until": "2026-12-13T11:00:30Z"}),
            json.dumps({"step": "gate", "since": "2026-12-13T12:00:00Z"}),
            json.dumps({"step": "gate", "since": "2026-12-13T12:00:10Z",
                        "until": "2026-12-13T12:00:00Z", "pool": 3}),
            json.dumps({"step": 7, "kind": None, "since": "2026-12-13T13:00:00Z",
                        "until": "2026-12-13T13:00:10Z", "pool": "x", "memory": -4, "took": "y"}),
            "not json", "[1]", "",
        ])  # fmt: skip
        found = RECORDS.machine_waits(rows)
        assert [(r["step"], r["pool"], r["memory"], r["unknown"]) for r in found] == [
            ("gate", 60.0, 40.0, 0.0),
            ("agent", 0.0, 0.0, 30.0),
            ("unknown", 0.0, 0.0, 10.0),
        ]
        assert found[0]["took"] is True and found[1]["took"] is None and found[0]["kind"] == "gate"
        spans = RECORDS.machine_spans(found)
        at = datetime(2026, 12, 13, 10, tzinfo=spans["pool"][0][0].tzinfo)
        assert spans["pool"] == [(at, at + timedelta(seconds=60))]
        assert spans["memory"] == [(at + timedelta(seconds=60), at + timedelta(seconds=100))]
        for text in ("", "{", "\x00"):
            assert RECORDS.machine_waits(text) == []
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "holding_slots or dead_hold or memory_reading_is_kept or records_its_wait or never_waited or expired_wait_is or odd_shapes" -p no:randomly -x 2>&1 | tail -5
Exit: 0
Output:
    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/contextlib.py:105: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_step_holding_slots_says_so_and_clears_it
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 117 deselected in 0.18s

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()

    # 1. _drop_ticket generalized + hold helpers, after _drop_ticket
    old = '''def _drop_ticket(where: Path, token: <redacted>, fd: int | None) -> None:
        """Take a ticket out of line: its content first, then its lock let go and its file removed.
        `fd` None for a dead ticket's, whose lock the caller holds no descriptor of."""
        for step in ("json", "fd", "lock"):
            try:
                if step == "json":
                    (where / TICKET_NAME.format(token)).unlink(missing_ok=True)
                elif step == "fd" and fd is not None:
                    _unlock(fd)
                    os.close(fd)
                elif step == "lock":
                    (where / TICKET_LOCK.format(token)).unlink(missing_ok=True)
            except OSError:
                pass  # another reader cleared it first, or Windows holds it open a moment longer
    '''
    new = '''def _drop_ticket(where: Path, token: <redacted>, fd: int | None) -> None:
        """Take a ticket out of line: its content first, then its lock let go and its file removed.
        `fd` None for a dead ticket's, whose lock the caller holds no descriptor of."""
        _drop_pair(where / TICKET_NAME.format(token), where / TICKET_LOCK.format(token), fd)


    def _drop_pair(content: Path, lock: Path, fd: int | None) -> None:
        """Remove a ticket's or a hold's `content`, then let its `lock` go (`fd`, when this process
        holds it) and remove it, each step on its own: a step that fails never stops the next."""
        for step in ("json", "fd", "lock"):
            try:
                if step == "json":
                    content.unlink(missing_ok=True)
                elif step == "fd" and fd is not None:
                    _unlock(fd)
                    os.close(fd)
                elif step == "lock":
                    lock.unlink(missing_ok=True)
            except OSError:
                pass  # another reader cleared it first, or Windows holds it open a moment longer


    # What the machine's pool shows the board (359): each recording write goes through
    # `_record_write()`, and an `OSError` from any of them is dropped, so recording never stops a step
    # nor changes when it starts (R3). A step holding its slots keeps a hold beside them, its content
    # in `HOLD_NAME` (change, kind, step, weight, the slots held, since) and its liveness in
    # `HOLD_LOCK`, held on an open descriptor and taken before the content is written, as a ticket's
    # is (R4); only `machine_slots()` removes a dead one (`_clear_dead_holds()`). Each memory reading
    # is kept in `MACHINE_READING` (R5), and a step that waited appends its wait to its change's
    # `MACHINE_WAITS` (R10). `sdlc`'s `factory_records.py` keeps copies of these names, pinned by
    # `tests/test_modules.py`; `sdlc.py`'s `machine_use()` reads them for the board.
    HOLD_NAME = "sdlc-factory-gate-hold-{}.json"
    HOLD_LOCK = "sdlc-factory-gate-hold-{}.lock"
    HOLD_GLOB = "sdlc-factory-gate-hold-*.json"
    MACHINE_READING = "sdlc-factory-machine-reading.json"
    MACHINE_WAITS = Path("runs") / "machine-waits.jsonl"


    def _record_write(path: Path, text: str, append: bool = False) -> None:
        """Write one of the machine's records: replaced atomically, or with `append` added to the end
        of `path`, its folder made first. Raises what the write raises; every caller drops `OSError`."""
        if not append:
            _write_atomic(path, text)
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8", newline="\\n") as f:
            f.write(text)


    def _note_cause(where: Path, token: <redacted>, cause: str) -> None:
        """Rewrite ticket `token` with why it waits (359 R2), everything else as written."""
        path = where / TICKET_NAME.format(token)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                _record_write(path, json.dumps({**data, "cause": cause}))
        except (OSError, ValueError):
            pass


    # The raw reading `_short_of_memory()` made last (True, False or None), for `MACHINE_READING`; a
    # stand-in for it sets none, and its answer is kept instead.
    _READING: dict[str, bool | None] = {}


    def _read_memory(where: Path) -> bool:
        """`_short_of_memory()`, with its reading kept in `MACHINE_READING` (359 R5)."""
        _READING.clear()
        short = _short_of_memory()
        pressure = _READING.pop("pressure", short)
        try:
            _record_write(where / MACHINE_READING, json.dumps({"pressure": pressure, "at": _utc_now()}))
        except OSError:
            pass
        return short


    def _take_hold(where: Path, hold: dict) -> tuple[str | None, int | None]:
        """Keep `hold` beside the slots (359 R4): its lock taken first, then its content written.
        Its token and the lock's descriptor, or `(None, None)` when it couldn't be kept."""
        token = <redacted>
        lock = where / HOLD_LOCK.format(token)
        try:
            fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
        except OSError:
            return None, None
        try:
            _try_lock(fd)
            _record_write(where / HOLD_NAME.format(token), json.dumps(hold))
        except OSError:
            _drop_pair(where / HOLD_NAME.format(token), lock, fd)
            return None, None
        return token, fd


    def _clear_dead_holds(where: Path) -> None:
        """Remove every hold whose lock no process holds, json first: the factory's alone."""
        head, tail = HOLD_NAME.split("{}")
        try:
            found = sorted(where.glob(HOLD_GLOB))
        except OSError:
            return
        for path in found:
            lock = where / HOLD_LOCK.format(path.name[len(head) : -len(tail)])
            if not _ticket_alive(lock):
                _drop_pair(path, lock, None)


    def _append_wait(record: Path, row: dict) -> None:
        """Add a step's wait to its change's `MACHINE_WAITS` (359 R10)."""
        try:
            _record_write(record / MACHINE_WAITS, json.dumps(row) + "\\n", append=True)
        except OSError:
            pass
    '''
    assert old in t
    t = t.replace(old, new)

    old = '''def _short_of_memory() -> bool:
        """Whether the machine reports memory pressure now: a reading that is missing, or that fails
        in any way, is no pressure (237 R7)."""
        try:
            return memory_pressure() is True
        except Exception:  # any failure to read is no reading, never a failed gate
            return False
    '''
    new = '''def _short_of_memory() -> bool:
        """Whether the machine reports memory pressure now: a reading that is missing, or that fails
        in any way, is no pressure (237 R7). The raw reading is left in `_READING` (359 R5)."""
        try:
            reading = memory_pressure()
        except Exception:  # any failure to read is no reading, never a failed gate
            reading = None
        _READING["pressure"] = reading if isinstance(reading, bool) else None
        return reading is True
    '''
    assert old in t
    t = t.replace(old, new)
    p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    start = t.index("@contextmanager\ndef machine_slots(")
    end = t.index("# The machine's share each step is given (237, 355 R11)")
    old = t[start:end]
    new = '''@contextmanager
    def machine_slots(
        root: Path, machine: dict, change: str, kind: str = "gate", level: str = "normal",
        held: int = 0, *, step: str | None = None, record: Path | None = None,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip
        """Hold a step's weight in the machine's pool for the `with` block (355 R4), waiting its turn
        in the queue (309) and until the machine reports no memory pressure, and yield the first slot
        held (`k`) and how many seconds the wait took (0.0 for none). `machine` is `_machine()`'s;
        the weight `step_weight(kind, ...)`, less `held`, what the step's caller already holds (an
        agent's, for a check inside its session, R7): a need of 0 takes nothing and doesn't wait.
        While it waits it keeps a ticket at `level` (`land` or `normal`), of its kind and need, with
        the dependents `gate_dependents()` counts once, and takes its slots only when `take_plan()`
        gives them; the ticket goes once it holds them, and on every other way out. Slots found free
        under pressure are let go at once and memory read again every `MEMORY_POLL` (237 R8, R10), by
        the head and by a step behind it alike (317): with none of its slots free, memory is not read.
        Each wait says so once, on stderr, and the place line again when the place or the level
        changes; the waits share one clock of at most `SLOT_WAIT` seconds: past it, `SlotWaitExpired`
        (`MemoryWaitExpired` when its slots were free but memory short) is raised as the block is
        entered, holding nothing. Outside a git repo there is no pool: `(None, 0.0)`, and the step
        runs unlimited, with no memory wait.

        What it publishes (359), none of which changes when the step starts: its ticket's `cause`
        each time the reason it waits changes (R2), each memory reading (R5), a hold for as long as
        it holds its slots (R4), and, for `step` (the command, `kind` when not given) with a change
        folder `record`, the wait's row once it waited past the grace, taken or run out (R10)."""
        where = _slot_dir(root)
        slots, jobs = machine["slots"], machine["gate_jobs"]
        need = max(0, step_weight(kind, slots, jobs) - held)
        if where is None or need == 0:
            yield None, 0.0
            return
        kind = "agent" if kind == "ui-agent" else kind
        what = _slots_text(kind, need)
        start, fds, taken, token, ticket_fd = time.monotonic(), [], None, None, None
        hold_token, hold_fd, since = None, None, _utc_now()
        # The seconds waited under each cause, each poll's time charged to the cause it decided.
        spent, cause, mark = {"slots": 0.0, "memory": 0.0}, None, start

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
                    "pool": round(spent["slots"], 1), "memory": round(spent["memory"], 1),
                    "took": took,
                })  # fmt: skip

        try:
            for k in range(slots):
                fds.append(os.open(where / SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT, 0o644))
            dependents = gate_dependents(root, change)
            token, ticket_fd = _take_ticket(where, change, level, dependents, kind, need)
            said = short_said = False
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
                        row(False)
                        bare = what.split(" ", 1)[1] if need == 1 else what
                        raise SlotWaitExpired(round(time.monotonic() - start, 1), bare)
                    time.sleep(SLOT_POLL)
            _drop_ticket(where, token, ticket_fd)
            token = <redacted>
            charge(None)
            waited = round(time.monotonic() - start, 1) if said or short_said else 0.0
            if waited:
                row(True)
            _clear_dead_holds(where)
            hold_token, hold_fd = _take_hold(where, {
                "change": change, "kind": kind, "step": step or kind, "weight": need,
                "slots": taken, "since": time.time(),
            })  # fmt: skip
            try:
                yield taken[0], waited
            finally:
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


    '''
    t = t[:start] + new + t[end:]
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "holding_slots or dead_hold or memory_reading_is_kept or odd_shapes" -p no:randomly 2>&1 | tail -8
Exit: 0
Output:
    >       found = RECORDS.machine_waits(rows)
                    ^^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_records_machine' has no attribute 'machine_waits'

    tests/test_machine.py:1099: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_machine_wait_rows_read_old_and_odd_shapes
    1 failed, 5 passed, 124 deselected in 0.74s

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    reps = [
     ('with machine_slots(root, machine, folder.name, "gate", "normal", held_weight()):',
      'with machine_slots(\n            root, machine, folder.name, "gate", "normal", held_weight(), step="check",\n            record=folder,\n        ):'),
     ('with machine_slots(root, machine, folder.name, "gate", level) as (slot, waited):',
      'with machine_slots(\n            root, machine, folder.name, "gate", level, step="gate", record=folder\n        ) as (slot, waited):'),
     ('with machine_slots(root, machine, folder.name, "accept", "land"):',
      'with machine_slots(\n            root, machine, folder.name, "accept", "land", step="accept", record=folder\n        ):'),
     ('''def agent_hold(
        root: Path, machine: dict, change: str, kind: str = "agent", level: str = "normal"
    ) -> Iterator[tuple[int | None, float]]:
        """`machine_slots()` for an agent session (355 R4): `kind` `agent`, or `ui-agent` for a UI
        reviewer whose hold covers its screenshots, its weight in `AGENT_HOLD` for the block."""
        with machine_slots(root, machine, change, kind, level) as got:''',
      '''def agent_hold(
        root: Path, machine: dict, change: str, kind: str = "agent", level: str = "normal",
        record: Path | None = None,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip
        """`machine_slots()` for an agent session (355 R4): `kind` `agent`, or `ui-agent` for a UI
        reviewer whose hold covers its screenshots, its weight in `AGENT_HOLD` for the block; its
        wait recorded in `record`, the change folder, when there is one (359 R10)."""
        with machine_slots(root, machine, change, kind, level, step="agent", record=record) as got:'''),
     ('''            agent_hold(
                    root, cfg["machine"], folder.name, "ui-agent" if shooting else "agent", level
                )''',
      '''            agent_hold(
                    root, cfg["machine"], folder.name, "ui-agent" if shooting else "agent", level,
                    record=folder,
                )'''),
     ('''RESOLVE_RECORDS = (
        COSTS, LAND_STEP, LAND_TIMES, Path("runs") / "builder.sessions",
        Path("runs") / "resolver.sessions",
    )  # fmt: skip''',
      '''RESOLVE_RECORDS = (
        COSTS, LAND_STEP, LAND_TIMES, Path("runs") / "builder.sessions",
        Path("runs") / "resolver.sessions", MACHINE_WAITS,
    )  # fmt: skip'''),
     ("# The change's own records a resolve run writes mid-rebase, the builder's or the resolver's (its\n# cost line, its step and the time of the step it left, `_record_land()`'s `LAND_TIMES`, a fresh\n# session's id)",
      "# The change's own records a resolve run writes mid-rebase, the builder's or the resolver's (its\n# cost line, its step and the time of the step it left, `_record_land()`'s `LAND_TIMES`, a fresh\n# session's id, its session's wait for the machine, 359)"),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    a = 'with factory.machine_slots(root, machine, folder.name, "accept", "normal"):'
    b = 'with factory.machine_slots(\n            root, machine, folder.name, "accept", "normal", step="precheck", record=folder\n        ):'
    assert t.count(a) == 1
    t = t.replace(a, b)
    p.write_text(t)
    EOF
    grep -n "RESOLVE_RECORDS\|^MACHINE_WAITS\|^COSTS\|^LAND_TIMES" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    5038:MACHINE_WAITS = Path("runs") / "machine-waits.jsonl"
    6186:COSTS = Path("runs") / "costs.jsonl"
    6243:LAND_TIMES = Path("runs") / "land-times.jsonl"
    8723:RESOLVE_RECORDS = (

### Call 39

Command:
    grep -n "^from\|^import" scripts/factory_records.py | head; sed -n 1918,1935p scripts/factory_records.py
Exit: 0
Output:
    50:from datetime import UTC, datetime, timedelta
    51:from fractions import Fraction
            ranked,
            key=lambda t: (QUEUE_LEVELS.index(t["effective"]), -t["dependents"], t["since"],
                           t["token"]),
        )  # fmt: skip


    # ---------------------------------------------------------------- an autopilot run (245)
    #
    # The board's band reads autopilot's state in the git common dir (`AUTOPILOT_STATE`), tries its
    # run lock there (`AUTOPILOT_RUN_LOCK`) and sums the run's costs from its report folder
    # (`REPORTS`/autopilot/<id>), all under `factory.py`'s names, pinned. Its budgets are copies of
    # `autopilot.py`'s `review_debt()` and `change_risk()`, pinned by `tests/test_modules.py`.
    AUTOPILOT_RUN_LOCK = "sdlc-factory-autopilot-run.lock"
    AUTOPILOT_STATE = "sdlc-factory-autopilot.json"
    REPORTS = Path(".sdlc") / "reports"
    # The two files of a run's report folder the board serves, by the names its route takes.
    AUTOPILOT_FILES = ("escalations", "summary")
    # `autopilot.py`'s weight for a signal kind its weights don't name.

### Call 40

Command:
    sed -n 1,56p scripts/factory_records.py | head -60
Exit: 0
Output:
    records can't say is `unattributed`, never dropped or folded into a cause, and every share is in
    whole units with leftovers by largest remainder, so a run's shares sum to it exactly.
    """

    from __future__ import annotations

    import getpass
    import hashlib
    import json
    import re
    import tempfile
    import time
    from collections import Counter
    from datetime import UTC, datetime, timedelta
    from fractions import Fraction
    from pathlib import Path

    # ---------------------------------------------------------------- the run's records
    #
    # The files, by name: the approver's decision and the ledger in the folder, a builder's sessions.

### Call 41

Command:
    grep -n "def test_every_shared_name_is_the_factorys" -A40 tests/test_modules.py
Exit: 0
Output:
    1705-    """293 R4: the park record's names stay among those `test_every_shared_name_is_the_factorys`
    1706-    compares, so none of `factory_records.py`'s copies drops out of the pin."""
    1707-    records = _load("factory_records_park_pins", RECORDS_PY)
    1708-    factory = _load("factory_park_pins_theirs", FACTORY_PY)
    1709-    shared = {
    1710-        name
    1711-        for name in set(vars(records)) & set(vars(factory))
    1712-        if not name.startswith("__") and _comparable(getattr(records, name))
    1713-    }
    1714-    park = {"PARKED", "PARKED_RE", "RESOURCE_RE", "HOLDER_RE", "RETRY_RE", "DEADLINE_RE",
    1715-            "ATTEMPTS_RE", "NOTE_RE", "CONTROL_RE"}  # fmt: skip
    1716-    assert park <= shared, f"no longer pinned: {sorted(park - shared)}"
    1717-
    1718-
    1719-def test_the_hold_records_names_stay_pinned() -> None:
    1720-    """338 R4: the hold record's names stay among those `test_every_shared_name_is_the_factorys`
    1721-    compares, so none of `factory_records.py`'s copies drops out of its pin."""
    1722-    records = _load("factory_records_hold_pins", RECORDS_PY)
    1723-    factory = _load("factory_hold_pins_theirs", FACTORY_PY)
    1724-    shared = {

### Call 42

Command:
    grep -n "def _comparable" -A10 tests/test_modules.py; sed -n 1719,1740p tests/test_modules.py
Exit: 0
Output:
        compares, so none of `factory_records.py`'s copies drops out of its pin."""
        records = _load("factory_records_hold_pins", RECORDS_PY)
        factory = _load("factory_hold_pins_theirs", FACTORY_PY)
        shared = {
            name
            for name in set(vars(records)) & set(vars(factory))
            if not name.startswith("__") and _comparable(getattr(records, name))
        }
        hold = {"HELD", "HELD_RE", "APPROVES_RE", "RELEASED_RE"}
        assert hold <= shared, f"no longer pinned: {sorted(hold - shared)}"


    def test_the_ready_wait_records_names_stay_pinned() -> None:
        """308 R4: the train log's and `precheck`'s rows' names are among those
        `test_every_shared_name_is_the_factorys` compares, so core reads them under the factory's
        names and values."""
        records = _load("factory_records_wait_pins", RECORDS_PY)
        factory = _load("factory_wait_pins_theirs", FACTORY_PY)
        for name in ("TRAIN_LOG", "READY_WAITS", "PRECHECK_BY", "TRAIN_BY", "AUTOPILOT_BY"):
            assert _shape(getattr(records, name)) == _shape(getattr(factory, name)), name

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    t = p.read_text()
    anchor = "def test_the_ready_wait_records_names_stay_pinned() -> None:"
    new = '''def test_the_machine_records_names_stay_pinned(tmp_path) -> None:
        """359 R4, R5, R9, R11: the names of what the machine's pool publishes (the holds, the memory
        reading, a change's wait rows, why a ticket waits) are among those
        `test_every_shared_name_is_the_factorys` compares; the two parks on the machine, which hold a
        `None` it skips, are equal here; and `read_hold()` reads a hold as `machine_slots()` writes
        it."""
        records = _load("factory_records_machine_pins", RECORDS_PY)
        factory = _load("factory_machine_pins_theirs", FACTORY_PY)
        shared = {
            name
            for name in set(vars(records)) & set(vars(factory))
            if not name.startswith("__") and _comparable(getattr(records, name))
        }
        machine = {"HOLD_NAME", "HOLD_LOCK", "HOLD_GLOB", "MACHINE_READING", "MACHINE_WAITS",
                   "TICKET_CAUSES"}  # fmt: skip
        assert machine <= shared, f"no longer pinned: {sorted(machine - shared)}"
        for name in ("SLOT_BUSY", "MEMORY_BUSY"):
            assert getattr(records, name) == getattr(factory, name), name
        root = tmp_path / "repo"
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        with factory.machine_slots(root, factory.machine_of(4), "008-x", "agent", step="agent"):
            common = Path(subprocess.run(
                ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=root,
                capture_output=True, encoding="utf-8", check=True,
            ).stdout.strip())  # fmt: skip
            [path] = common.glob(factory.HOLD_GLOB)
            hold = records.read_hold(path.read_text(encoding="utf-8"))
        assert hold is not None and hold["change"] == "008-x" and hold["kind"] == "agent", hold
        assert hold["weight"] == 1 and hold["slots"] == [3] and hold["step"] == "agent", hold


    '''
    assert anchor in t
    t = t.replace(anchor, new + anchor, 1)
    if "\nimport subprocess\n" not in t:
        t = t.replace("\nimport re\n", "\nimport re\nimport subprocess\n", 1)
    p.write_text(t)
    EOF
    grep -n "^import" tests/test_modules.py
Exit: 0
Output:
    9:import ast
    10:import importlib.util
    11:import json
    12:import re
    13:import subprocess
    16:import pytest

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    t = p.read_text()
    anchor = "# ---------------------------------------------------------------- an autopilot run (245)\n"
    new = '''# ---------------------------------------------------------------- the machine's pool (359)
    #
    # What a step in the machine's pool publishes, under `factory.py`'s names, pinned by
    # `tests/test_modules.py`: a hold in the git common dir for as long as it holds its slots (its
    # content in `HOLD_NAME`, its liveness in `HOLD_LOCK`, which `sdlc.py`'s `machine_use()` tries as
    # `gate_queue()` tries a ticket's, never removing one), the last memory reading
    # (`MACHINE_READING`), and each wait a change's steps made, in its folder (`MACHINE_WAITS`). A
    # park on the machine is a park on `SLOT_BUSY` or `MEMORY_BUSY`.
    HOLD_NAME = "sdlc-factory-gate-hold-{}.json"
    HOLD_LOCK = "sdlc-factory-gate-hold-{}.lock"
    HOLD_GLOB = "sdlc-factory-gate-hold-*.json"
    MACHINE_READING = "sdlc-factory-machine-reading.json"
    MACHINE_WAITS = Path("runs") / "machine-waits.jsonl"
    SLOT_BUSY = {"resource": "gate slot", "holder": "another gate", "until": None}
    MEMORY_BUSY = {"resource": "memory", "holder": "other processes", "until": None}
    # Why a wait went on, as `machine_waits()` gives a row's seconds: the pool's slots, memory, or a
    # row that names neither.
    WAIT_CAUSES = ("pool", "memory", "unknown")


    def _whole(value: object) -> bool:
        return isinstance(value, int) and not isinstance(value, bool)


    def read_hold(text: str) -> dict | None:
        """A hold's fields from its JSON, or None for one that won't read: `change` and `step`
        strings, `kind` one of `TICKET_KINDS`, `weight` a whole number of 1 or more, `slots` a list
        of whole numbers and `since` a number of seconds."""
        try:
            data = json.loads(text)
        except ValueError:
            return None
        if not isinstance(data, dict):
            return None
        slots = data.get("slots")
        if (
            not isinstance(data.get("change"), str)
            or not isinstance(data.get("step"), str)
            or data.get("kind") not in TICKET_KINDS
            or not _whole(data.get("weight"))
            or data["weight"] < 1
            or not isinstance(slots, list)
            or not all(_whole(k) for k in slots)
            or isinstance(data.get("since"), bool)
            or not isinstance(data.get("since"), int | float)
        ):
            return None
        return {k: data[k] for k in ("change", "kind", "step", "weight", "slots", "since")}


    def read_reading(text: str) -> dict | None:
        """`MACHINE_READING`'s `pressure` (True, False, or None for no reading) and `at`, its UTC
        stamp; None when it won't read."""
        try:
            data = json.loads(text)
        except ValueError:
            return None
        if not isinstance(data, dict) or _run_time(data.get("at")) is None:
            return None
        pressure = data.get("pressure")
        return {"pressure": pressure if isinstance(pressure, bool) else None, "at": data["at"]}


    def _seconds_of(value: object) -> float:
        if isinstance(value, bool) or not isinstance(value, int | float) or value < 0:
            return 0.0
        return float(value)


    def machine_waits(text: str) -> list[dict]:
        """`MACHINE_WAITS`' rows, in order (359 R11): each with its `step` (`unknown` when it names
        none), `kind` (None when it names none), `since` and `until` as datetimes, the seconds under
        each of `WAIT_CAUSES`, and `took` (None when it says neither). A row whose `pool` and
        `memory` are both missing or no number counts its whole span as `unknown`; one without both
        times, or with them out of order, is passed over. Never raises."""
        out = []
        for row in _json_rows(text):
            since, until = _run_time(row.get("since")), _run_time(row.get("until"))
            if not (since and until and since <= until):
                continue
            pool, memory = _seconds_of(row.get("pool")), _seconds_of(row.get("memory"))
            span = (until - since).total_seconds()
            out.append({
                "step": row["step"] if isinstance(row.get("step"), str) else "unknown",
                "kind": row["kind"] if isinstance(row.get("kind"), str) else None,
                "since": since, "until": until, "pool": pool, "memory": memory,
                "unknown": 0.0 if pool or memory else span,
                "took": row["took"] if isinstance(row.get("took"), bool) else None,
            })  # fmt: skip
        return out


    def machine_spans(rows: list[dict]) -> dict[str, list[tuple[datetime, datetime]]]:
        """`machine_waits()`' rows as spans by cause, for close's splits: each row's span laid out as
        `pool` first, then `memory`, each its share of the span by its seconds. A row with neither is
        no span: its time is no cause's."""
        out: dict[str, list[tuple[datetime, datetime]]] = {"pool": [], "memory": []}
        for row in rows:
            total = row["pool"] + row["memory"]
            if not total:
                continue
            cut = row["since"] + (row["until"] - row["since"]) * (row["pool"] / total)
            if row["pool"]:
                out["pool"].append((row["since"], cut))
            if row["memory"]:
                out["memory"].append((cut, row["until"]))
        return out


    '''
    assert t.count(anchor) == 1
    t = t.replace(anchor, new + anchor)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py -k "holding_slots or dead_hold or memory_reading_is_kept or odd_shapes or records_its_wait or never_waited or expired_wait_is or names_its_cause or cant_be_recorded" -p no:randomly 2>&1 | tail -8; uv run --group dev pytest -q tests/test_modules.py -k "machine_records or shared_name" 2>&1 | tail -3
Exit: 0
Output:
    ................                                                         [100%]
    16 passed, 157 deselected in 47.12s
    ..                                                                       [100%]
    2 passed, 142 deselected in 0.24s

### Call 45

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py -n 1 2>&1 | tail -8
Exit: 0
Output:
    FAILED tests/test_machine.py::test_each_heavy_step_asks_its_level[build] - Ty...
    FAILED tests/test_machine.py::test_each_heavy_step_asks_its_level[land-review]
    FAILED tests/test_machine.py::test_an_accept_past_the_wait_records_nothing - ...
    FAILED tests/test_gate_queue.py::test_each_gate_asks_its_level[gate-normal]
    FAILED tests/test_gate_queue.py::test_each_gate_asks_its_level[check-normal]
    FAILED tests/test_gate_queue.py::test_each_gate_asks_its_level[land-land] - T...
    FAILED tests/test_gate_queue.py::test_each_gate_asks_its_level[land-build-land]
    15 failed, 158 passed in 70.70s (0:01:10)

### Call 46

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py -n 1 2>&1 | grep FAILED; sed -n 318,345p tests/test_gate_queue.py; grep -n "def slot\|def gate_slot\|lambda root, machine" tests/*.py | head -20
Exit: 0
Output:
        root = _change(tmp_path)
        _gate_config(root, "true", 'build = "true"\n')
        _build_report(root, 1)
        asked = []

        def slot(root, machine, change, kind="gate", level="normal", held=0):
            asked.append((kind, level))
            raise _Asked

        monkeypatch.setattr(factory, "machine_slots", slot)
        if how.startswith("land"):
            monkeypatch.setattr(factory, "land_round", lambda folder: 1)
            monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
            monkeypatch.setattr(factory, "_record_land", lambda *a: None)
        with pytest.raises(_Asked):
    tests/test_gate_queue.py:336:    def slot(root, machine, change, kind="gate", level="normal", held=0):
    tests/test_machine.py:602:    def slots(*a, **k):
    tests/test_machine.py:723:    def slot(root, machine, change, kind="gate", level="normal", held=0):
    tests/test_machine.py:905:    def slots(*a, **k):
    tests/test_train.py:4466:    def slot(*args, **kwargs):

### Call 47

Command:
    sed -n 145,180p tests/test_machine.py; sed -n 455,530p tests/test_machine.py
Exit: 0
Output:
        root = _agent_change(tmp_path, monkeypatch, slots)
        told: list = []
        monkeypatch.setattr(factory, "_claude", _claude_told(told))
        if which == "autopilot":
            monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
            (_common(root) / factory.AUTOPILOT_STATE).write_text('{"id": "run-1"}', encoding="utf-8")
            folder = root / factory.REPORTS / "autopilot" / "run-1"
            (folder / "briefs").mkdir(parents=True)
            (folder / "briefs" / "wave.md").write_text("Plan a wave.\n", encoding="utf-8")
        else:
            folder = factory.seed_folder(root, IDEA)
            folder.mkdir(parents=True)
            draft = ("---\nid: NNN\nslug: keep-drafts\ntier: 2\nstage: plan\ndepends_on:\n"
                     f"serves: none\norigin: self\nidea: {IDEA}\n---\n\n# NNN — Keep drafts\n\n"
                     "## Problem\n\nThey vanish.\n\n## Outcome\n\n- They don't.\n")  # fmt: skip
            (folder / "intent.md").write_text(draft, encoding="utf-8")
        return root, told, folder


    ENTRIES = {

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    t = p.read_text()
    reps = [
    ('''        "change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 12,
            "kind": "gate", "weight": 1,
        }  # fmt: skip''',
    '''        "change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 12,
            "kind": "gate", "weight": 1, "cause": None,
        }  # fmt: skip'''),
    ('''def _files(folder: Path) -> dict[str, bytes]:
        return {p.relative_to(folder).as_posix(): p.read_bytes() for p in sorted(folder.rglob("*"))
                if p.is_file()}  # fmt: skip
    ''',
    '''def _files(folder: Path) -> dict[str, bytes]:
        return {p.relative_to(folder).as_posix(): p.read_bytes() for p in sorted(folder.rglob("*"))
                if p.is_file()}  # fmt: skip


    WAITS_ROW = "runs/machine-waits.jsonl"


    def _but_the_wait(folder: Path, before: dict[str, bytes]) -> list[dict]:
        """Assert the folder is as `before` but for the wait's row a step past its wait adds (359
        R10), and give that file's rows."""
        now = _files(folder)
        rows = [json.loads(ln) for ln in now.pop(WAITS_ROW, b"").decode().splitlines()]
        assert now == before
        return rows
    '''),
    ('''    assert not ran and not records and _files(folder) == before
        _run(capsys, factory.cmd_agent, root, "008", task, role, None)''',
    '''    assert not ran and not records
        [row] = _but_the_wait(folder, before)
        assert row["step"] == "agent" and row["took"] is False, row
        _run(capsys, factory.cmd_agent, root, "008", task, role, None)'''),
    ('''    assert "slots" not in out["problem"] and not ran and _files(folder) == before''',
    '''    assert "slots" not in out["problem"] and not ran
        [row] = _but_the_wait(folder, before)
        assert row["memory"] > 0 and row["pool"] == 0 and row["took"] is False, row'''),
    ('''    def slot(root, machine, change, kind="gate", level="normal", held=0):
            asked.append((kind, level))''',
    '''    def slot(root, machine, change, kind="gate", level="normal", held=0, **_):
            asked.append((kind, level))'''),
    ('''        assert "nothing was recorded" in out["refusals"][0], out
            assert _files(folder) == before and not told''',
    '''        assert "nothing was recorded" in out["refusals"][0], out
            assert not told
            [row] = _but_the_wait(folder, before)
            assert row["step"] == kind and row["took"] is False, row'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    p = Path("tests/test_gate_queue.py")
    t = p.read_text()
    a = '''    def slot(root, machine, change, kind="gate", level="normal", held=0):'''
    assert t.count(a) == 1
    t = t.replace(a, a[:-2] + ", **_):")
    p.write_text(t)
    EOF
    sed -n 920,935p tests/test_machine.py
    uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py -n 1 2>&1 | tail -4
Exit: 0
Output:
        real = factory.machine_slots

        @contextmanager
        def slots(*a, **k):
            with real(*a, **k) as got:
                taken.append(factory._utc_now())
                yield got

        monkeypatch.setattr(factory, "machine_slots", slots)
        monkeypatch.setattr(factory, "_utc_now", _ticking(factory._utc_now))
        assert factory.landing.cmd_precheck(root, "008") == 0, capfd.readouterr()
        [row] = [json.loads(line) for line in (folder / factory.READY_WAITS).read_text().splitlines()]
        assert row["since"] >= taken[0], (row, taken)


    # ---------------------------------------------------------------- R12: the agents' words
    ........................................................................ [ 41%]
    ........................................................................ [ 83%]
    .............................                                            [100%]
    173 passed in 86.55s (0:01:26)

### Call 49

Command:
    sed -n 1,133p tests/test_board.py; sed -n 634,670p tests/test_board.py
Exit: 0
Output:
        def held() -> dict[str, tuple[bytes, float]]:
            return {p.relative_to(reports).as_posix(): (p.read_bytes(), p.stat().st_mtime)
                    for p in reports.rglob("*") if p.is_file()}  # fmt: skip

        kept = held()
        for path in ("/", "/state.json", "/file?change=003-draft-export&path=decision.md"):
            _get(url + path)
        st = json.loads(_get(url + "/state.json")[1])
        assert {c["change"]: c for c in st["changes"]}["016-draft-tags"]["progress"]["step"] == "review"
        assert st["register"]["count"] == 5 and len(st["seed_drafts"]) == 2
        _get(url + "/state.json", "POST")
        assert _git(root, "status", "--porcelain", "--ignored") == before
        assert held() == kept, "the seed folders are as they were"
        assert sorted(p.name for p in common.iterdir()) == listed, "nothing new in the git common dir"


    @pytest.mark.portable
    def test_a_second_board_reports_the_first_and_anything_else_is_refused(served, capsys) -> None:
        root, url, port = served

### Call 50

Command:
    grep -n "parked\|PARKED" tests/test_board.py | head -20; sed -n 2150,2170p tests/test_board.py; grep -n "function shownAs" -A15 scripts/board.html
Exit: 0
Output:
    def test_a_rebuild_puts_focus_back() -> None:
        """R14: the card that held focus gets it back after a rebuild, unless the drawer is open."""
        _, script = _page_parts()
        render = re.search(r"function render\(st\) \{(.*?)\n\}", script, re.S).group(1)
    693:function shownAs(k, v) {
    694-  if (k === "touched_ago") return ago(v);
    695-  if (k === "elapsed") return v === null || v === undefined ? v : dur(v);
    696-  if (k === "fraction") return v === null || v === undefined ? v : Math.round(v * 100);
    697-  return v;
    698-}
    699-
    700-// An autopilot run's band (245), from `st.autopilot` alone: its figures while it runs, how it
    701-// ended and where its summary is, that it was interrupted, or a quiet line for a state that won't
    702-// read. Every node by h(), so nothing in the state becomes markup.
    703-function autopilotBand(a) {
    704-  if (!a) return null;
    705-  if (a.problem) return h("div", { class: "autopilot-band quiet" }, `autopilot: ${a.problem}`);
    706-  if (a.interrupted) {
    707-    return h("div", { class: "autopilot-band" }, h("strong", {}, "autopilot stopped"),
    708-      h("span", {}, "its loop ended with no summary: interrupted"));

### Call 51

Command:
    sed -n 3636,3700p tests/test_board.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_a_park_past_the_base_branchs_deadline_needs_you(repo, monkeypatch, capsys) -> None:
        """229: the board and `status` read a park's deadline cut to `SINCE` plus the base branch's
        `[park] deadline`, as `verdicts` does, so a record whose own deadline is far off still needs
        you once the cut one has passed."""
        _parked_at(repo, "2999-01-01T00:00:00Z", since="2020-01-01T00:00:00Z")
        card = _cards(repo)["016-draft-tags"]
        assert card["parked"]["deadline"] == "2020-01-01T01:00:00Z", card["parked"]
        assert card["column"] == "needs-you", card
        assert "parked past its deadline: free staging db" in card["needs"], card["needs"]
        out, _ = _status(repo, monkeypatch, capsys)
        assert "016" in "\n".join(_sections(out)["Needs you"]), out


    def test_status_shows_a_parked_change_under_building(repo, monkeypatch, capsys) -> None:
        """222 R16: `status` lists a parked change under Building with its park's line, and one past
        its deadline under Needs you, as the board does."""
        later = "2999-01-01T00:00:00Z"
        _parked_at(repo, later)

### Call 52

Command:
    cat >> tests/test_board.py <<'EOF'


    # ---------------------------------------------------------------- 359: waits for the machine


    def _common_of(root: Path) -> Path:
        return Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))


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
        ):
            got = board.state(repo)["machine"]
        assert got["slots"] == 10 and got["used"] == 8, got
        assert got["by_kind"] == {"gate": 7, "agent": 1}, got
        assert got["reading"]["pressure"] is None and got["reading"]["at"], got
        assert sdlc.machine_use(repo) == {**got, "used": 0, "by_kind": {}}


    def test_reading_the_machine_writes_nothing(repo) -> None:
        """359 R7, R16: reading the machine opens each hold's lock read-only and creates, removes
        and rewrites nothing in the git common dir: a dead hold is left where it is, and not
        counted."""
        machine = _pool_of(repo, 4)
        common = _common_of(repo)
        dead = [common / factory.HOLD_NAME.format("1-dead"), common / factory.HOLD_LOCK.format("1-dead")]
        _write(dead[0], json.dumps({"change": "009-gone", "kind": "gate", "step": "gate", "weight": 3,
                                    "slots": [0, 1, 2], "since": 1.0}))  # fmt: skip
        _write(dead[1], "")
        with factory.machine_slots(repo, machine, "003-draft-export", "agent", step="agent"):

            def seen() -> dict[str, float]:
                return {p.name: p.stat().st_mtime_ns for p in common.iterdir() if p.is_file()}

            before = seen()
            used = sdlc.machine_use(repo)
            board.state(repo)
            assert seen() == before
        assert used["used"] == 1 and used["by_kind"] == {"agent": 1}, used
        assert all(p.exists() for p in dead), "the board removed a dead hold"


    def test_a_card_says_its_step_waits_for_the_machine(repo) -> None:
        """359 R8: a card whose change has a live ticket carries `machine_wait`: its place in the
        queue from 1, its kind, its wait and its cause; a card with none carries none."""
        common = _common_of(repo)
        tickets = [factory._take_ticket(common, "003-draft-export", "land", 0, "gate", 3),
                   factory._take_ticket(common, "001-reopen-drafts", "normal", 0, "agent", 1),
                   factory._take_ticket(common, "099-not-on-board", "normal", 0, "gate", 1)]  # fmt: skip
        try:
            factory._note_cause(common, tickets[0][0], "memory")
            cards = _cards(repo)
        finally:
            for token, fd in tickets:
                factory._drop_ticket(common, token, fd)
        wait = cards["003-draft-export"]["machine_wait"]
        assert (wait["place"], wait["kind"], wait["cause"]) == (1, "gate", "memory"), wait
        assert isinstance(wait["waited"], int) and wait["waited"] >= 0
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


    @pytest.mark.portable
    def test_a_park_on_the_machine_reads_apart_from_a_host_park(repo) -> None:
        """359 R9: a gate parked past its wait on the machine's slots or on memory says so in its own
        words; a park on a host resource keeps its words. The card and `status` share the line."""
        when = {"retry": "2998-12-31T23:35:00Z", "deadline": "2999-01-01T00:00:00Z"}
        slots = {**sdlc.factory_records.SLOT_BUSY, **when}
        memory = {**sdlc.factory_records.MEMORY_BUSY, **when}
        tail = "; retry 2998-12-31T23:35:00Z, deadline 2999-01-01T00:00:00Z"
        assert sdlc.park_line(slots) == "waited past the limit for the machine: slots" + tail
        assert sdlc.park_line(memory) == "waited past the limit for the machine: memory" + tail
        host = {"resource": "staging db", "holder": "219-other", **when}
        assert sdlc.park_line(host) == PARK_LINE.format(deadline=when["deadline"])
        folder = _run_at(repo, "parked")
        fields = {"step": "gate", "round": 1, "since": PARK_SINCE, "attempts": 1,
                  "resource": "gate slot", "holder": "another gate", **when}  # fmt: skip
        _write(folder / factory.PARKED, factory.parking.park_text(fields, []))
        gate = _cards(repo)["016-draft-tags"]["progress"]["steps"][board.TRACK.index("gate")]
        assert gate["label"].startswith("waited past the limit for the machine: slots;"), gate
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "band_shows or reading_the_machine or waits_for_the_machine or machine_lines or park_on_the_machine" -p no:randomly 2>&1 | tail -8
Exit: 0
Output:
    tests/test_board.py:4608: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_band_shows_the_slots_in_use_by_kind - Ke...
    FAILED tests/test_board.py::test_reading_the_machine_writes_nothing - Attribu...
    FAILED tests/test_board.py::test_a_card_says_its_step_waits_for_the_machine
    FAILED tests/test_board.py::test_the_machine_lines_are_built_as_text - assert...
    FAILED tests/test_board.py::test_a_park_on_the_machine_reads_apart_from_a_host_park
    5 failed, 1 passed, 473 deselected in 5.86s

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    anchor = "def _hand_dependents(home: Path, change: str) -> int:"
    new = '''def machine_use(home: Path, trunk: str | None = None) -> dict:
        """The machine's pool as the board's band shows it (359 R7): `slots`, the pool's size from the
        base branch's `[machine]` (`_machine_at()`); `used`, the slots the live holds take, and
        `by_kind`, those slots by kind of step; and `reading`, the last memory reading
        (`factory_records.read_reading()`), or None. Read-only: each hold's lock is opened read-only
        and never created, as `gate_queue()` tries a ticket's; no slot lock is opened, and no file is
        removed or written. A dead hold is left for the factory to clear, and not counted."""
        records = factory_records
        if trunk is None:
            trunk = load_config(home)[0]["git"]["base"]
        out = {"slots": _machine_at(home, trunk)["slots"], "used": 0, "by_kind": {}, "reading": None}
        common = _git(home, "rev-parse", "--path-format=absolute", "--git-common-dir")
        if not common:
            return out
        where = Path(common)
        head, tail = records.HOLD_NAME.split("{}")
        for path in sorted(where.glob(records.HOLD_GLOB)):
            token = <redacted> : -len(tail)]
            if not _ticket_alive(where / records.HOLD_LOCK.format(token)):
                continue
            try:
                hold = records.read_hold(path.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError):
                hold = None
            if hold is not None:
                out["used"] += hold["weight"]
                out["by_kind"][hold["kind"]] = out["by_kind"].get(hold["kind"], 0) + hold["weight"]
        try:
            out["reading"] = records.read_reading(
                (where / records.MACHINE_READING).read_text(encoding="utf-8")
            )
        except (OSError, UnicodeDecodeError):
            pass
        return out


    '''
    assert t.count(anchor) == 1
    t = t.replace(anchor, new + anchor)
    old = '''def park_line(park: dict) -> str:
        """A parked run's one line (222 R16), the same on the board's card and in `status`: what is
        held, by whom, the next retry and the deadline."""
        return (
            f"parked on {park['resource']}, held by {park['holder']}; retry {park['retry']}, "
            f"deadline {park['deadline']}"
        )'''
    new = '''def park_line(park: dict) -> str:
        """A parked run's one line (222 R16), the same on the board's card and in `status`: what is
        held, by whom, the next retry and the deadline. A gate parked past its wait on the machine
        (`factory_records.SLOT_BUSY` or `MEMORY_BUSY`) says so in its own words (359 R9), so it never
        reads as a host's resource."""
        when = f"retry {park['retry']}, deadline {park['deadline']}"
        for what, busy in (("slots", factory_records.SLOT_BUSY),
                           ("memory", factory_records.MEMORY_BUSY)):  # fmt: skip
            if (park.get("resource"), park.get("holder")) == (busy["resource"], busy["holder"]):
                return f"waited past the limit for the machine: {what}; {when}"
        return f"parked on {park['resource']}, held by {park['holder']}; {when}"'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)

    p = Path("scripts/board.py")
    t = p.read_text()
    old = '''    _mark_unattended(home, changes)
        _mark_waits(changes)
        return {
            "board": MARKER, "repo": home.name, "repo_id": _repo_id(home), "trunk": trunk, "at": now,
            "changes": changes, "autopilot": autopilot_band(home, now),
            "register": register(root, home, cfg),
            "seed_drafts": sdlc.factory_records.seed_drafts(home, now),
            "gate_queue": sdlc.gate_queue(home),
        }  # fmt: skip
    '''
    new = '''    _mark_unattended(home, changes)
        _mark_waits(changes)
        queue = sdlc.gate_queue(home)
        _mark_machine_waits(changes, queue)
        return {
            "board": MARKER, "repo": home.name, "repo_id": _repo_id(home), "trunk": trunk, "at": now,
            "changes": changes, "autopilot": autopilot_band(home, now),
            "register": register(root, home, cfg),
            "seed_drafts": sdlc.factory_records.seed_drafts(home, now),
            "gate_queue": queue, "machine": sdlc.machine_use(home, trunk),
        }  # fmt: skip


    def _mark_machine_waits(changes: list[dict], queue: list[dict]) -> None:
        """Set `machine_wait` on each card whose folder name is a live ticket's `change` (359 R8):
        its first ticket's place in `queue`'s order, counted from 1, its `kind`, `waited` seconds and
        `cause`. A card with no ticket gets none."""
        for place, ticket in enumerate(queue, 1):
            for card in changes:
                if card["change"] == ticket["change"] and "machine_wait" not in card:
                    card["machine_wait"] = {"place": place, "kind": ticket["kind"],
                                            "waited": ticket["waited"], "cause": ticket["cause"]}  # fmt: skip
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "band_shows or reading_the_machine or waits_for_the_machine or machine_lines or park_on_the_machine" -p no:randomly 2>&1 | tail -8
Exit: 0
Output:
    E        +  where None = <function search at 0x1059ce0c0>('function machineWait\\(w\\) \\{', '\n"use strict";\nconst POLL_MS = 2000;\nconst COLUMNS = [\n  { key: "planned", label: "Planned", who: "intent, nothin...(e.key === "Tab") trapTab(
    E        +    where <function search at 0x1059ce0c0> = re.search

    tests/test_board.py:4591: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_reading_the_machine_writes_nothing - Asserti...
    FAILED tests/test_board.py::test_the_machine_lines_are_built_as_text - assert...
    2 failed, 4 passed, 473 deselected in 11.80s

### Call 54

Command:
    uv run --group dev pytest -q tests/test_board.py -k "reading_the_machine" -p no:randomly 2>&1 | grep -E "^E" | head -20
Exit: 0
Output:
    E           AssertionError: assert {'sdlc-factor...20319490, ...} == {'sdlc-factor...20319490, ...}
    E
    E             Omitting 11 identical items, use -vv to show
    E             Differing items:
    E             {'index': 1797157959864222487} != {'index': 1797157959488989293}
    E             Use -v to get more diff

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    t = p.read_text()
    old = '''        def seen() -> dict[str, float]:
                return {p.name: p.stat().st_mtime_ns for p in common.iterdir() if p.is_file()}
    '''
    new = '''        def seen() -> dict[str, float | None]:
                # Every name in the common dir, and the plugin's own files' times: git refreshes its
                # own `index` on a read, which is git's, not the board's.
                return {p.name: p.stat().st_mtime_ns if p.name.startswith("sdlc-") else None
                        for p in common.iterdir()}  # fmt: skip
    '''
    assert old in t
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "reading_the_machine" -p no:randomly 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_board.py::test_reading_the_machine_writes_nothing - Asserti...
    1 failed, 478 deselected in 1.25s

### Call 56

Command:
    uv run --group dev pytest -q tests/test_board.py -k "reading_the_machine" -p no:randomly -vv 2>&1 | grep -E "^E" | head -20
Exit: 0
Output:
    E       AssertionError: the board removed a dead hold
    E       assert False
    E        +  where False = all(<generator object test_reading_the_machine_writes_nothing.<locals>.<genexpr> at 0x10952edc0>)

### Call 57

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    t = p.read_text()
    old = '''    _write(dead[0], json.dumps({"change": "009-gone", "kind": "gate", "step": "gate", "weight": 3,
                                    "slots": [0, 1, 2], "since": 1.0}))  # fmt: skip
        _write(dead[1], "")
        with factory.machine_slots(repo, machine, "003-draft-export", "agent", step="agent"):
    '''
    new = '''    with factory.machine_slots(repo, machine, "003-draft-export", "agent", step="agent"):
            # Made once the live step holds its slots: taking them clears a dead hold (R4).
            _write(dead[0], json.dumps({"change": "009-gone", "kind": "gate", "step": "gate",
                                        "weight": 3, "slots": [0, 1, 2], "since": 1.0}))  # fmt: skip
            _write(dead[1], "")
    '''
    assert old in t
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "reading_the_machine" -p no:randomly 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 478 deselected in 1.14s

### Call 58

Command:
    sed -n 260,290p scripts/board.html; grep -n "function dur\|queue-strip\|id=\"gate-queue\"" scripts/board.html
Exit: 0
Output:
        el.append(c instanceof Node ? c : document.createTextNode(String(c)));
      }
      return el;
    }

    // ---- markdown: a change's .md file, as the drawer shows it. Every node is made by h(), its text
    // a text node: a tag in the file shows as the text it is, and a link is followed only to the web
    // (in a new tab) or to another file of the change (in the drawer); any other is its words alone.

    // A relative link from the file at `base`, as a path in the change's folder, or null for one with
    // a scheme, an absolute path, or a way out of the folder.
    function mdResolve(base, url) {
      const path = url.split(/[?#]/)[0];
      if (!path || /^[a-z][\w+.-]*:/i.test(path) || path.startsWith("/") || path.startsWith("\\")) return null;
      const parts = base.split("/").slice(0, -1);
    89:.queue-strip { display: flex; flex-wrap: wrap; gap: 12px; padding: 6px 16px; color: var(--muted); }
    90:.queue-strip strong { color: inherit; }
    228:<div id="gate-queue" class="queue-strip" aria-label="Gate queue" hidden></div>
    473:function dur(seconds) {
    734:  return h("div", { class: "queue-strip" }, h("strong", {}, `gate queue: ${q.length}`),

### Call 59

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    t = p.read_text()
    old = '''// The gate queue's strip (309, 355), from `st.gate_queue` alone: each step waiting for the
    // machine's slots in the order freed slots go to it, its kind and weight, its level, the open
    // changes waiting on it, and its wait. Every node by h().
    function gateQueue(q) {
      if (!q || !q.length) return null;
      return h("div", { class: "queue-strip" }, h("strong", {}, `gate queue: ${q.length}`),
        ...q.map((g, i) => h("span", {},
          `${i + 1}. ${g.change} · ${g.kind} (${plural(g.weight, "slot")}) · ${g.level} · ${plural(g.dependents, "change")} waiting on it · waited ${dur(g.waited)}`)));
    }
    '''
    new = '''// Why a step waits for the machine (359), in the words `status` says (`sdlc.py`'s `CAUSE_WORDS`).
    const CAUSE_WORDS = { slots: "slots full", memory: "memory pressure", unknown: "cause unknown" };

    // A card's wait for the machine (359 R8), from `c.machine_wait` alone: its place in the gate
    // queue, the kind of step, how long and why. Built by h().
    function machineWait(w) {
      if (!w) return null;
      return h("div", { class: "meta machine-wait" },
        `waiting for the machine: place ${w.place} · ${w.kind} · ${dur(w.waited)} · ${CAUSE_WORDS[w.cause] || CAUSE_WORDS.unknown}`);
    }

    // The band's line (359 R8), from `st.machine` alone: the slots the live holds take out of the
    // pool, by kind of step, and the last memory reading a wait decided on, with when it was taken.
    function machineLine(m) {
      if (!m) return null;
      const kinds = Object.entries(m.by_kind || {}).map(([k, n]) => `${k} ${n}`).join(", ");
      const r = m.reading;
      const memory = !r ? "no memory reading yet"
        : `memory: ${r.pressure === true ? "under pressure" : r.pressure === false ? "no pressure" : "no reading"} at ${r.at}`;
      return h("span", {}, `${m.used} of ${m.slots} slots in use${kinds ? ` (${kinds})` : ""} · ${memory}`);
    }

    // The gate queue's strip (309, 355), from `st.gate_queue` and `st.machine` alone: the pool in use
    // (359), while any of it is or any step waits, then each step waiting for the machine's slots in
    // the order freed slots go to it, its kind and weight, its level, the open changes waiting on it,
    // its wait and why. Every node by h().
    function gateQueue(q, m) {
      const waiting = Boolean(q && q.length);
      const line = m && (m.used || waiting) ? machineLine(m) : null;
      if (!waiting && !line) return null;
      return h("div", { class: "queue-strip" }, line,
        waiting ? h("strong", {}, `gate queue: ${q.length}`) : null,
        ...(q || []).map((g, i) => h("span", {},
          `${i + 1}. ${g.change} · ${g.kind} (${plural(g.weight, "slot")}) · ${g.level} · ${plural(g.dependents, "change")} waiting on it · waited ${dur(g.waited)} · ${CAUSE_WORDS[g.cause] || CAUSE_WORDS.unknown}`)));
    }
    '''
    assert old in t
    t = t.replace(old, new)
    old = "  const strip = gateQueue(st.gate_queue);\n"
    assert old in t
    t = t.replace(old, "  const strip = gateQueue(st.gate_queue, st.machine);\n")
    old = '''    c.shipping ? h("div", { class: "meta" }, `shipping: ${c.shipping.step}`) : null,
    '''
    new = '''    c.shipping ? h("div", { class: "meta" }, `shipping: ${c.shipping.step}`) : null,
        // A step of the change waiting for the machine's slots (359 R8), by either tool.
        machineWait(c.machine_wait),
    '''
    assert old in t
    t = t.replace(old, new)
    old = '''  if (k === "fraction") return v === null || v === undefined ? v : Math.round(v * 100);
    '''
    new = old + '''  if (k === "waited") return v === null || v === undefined ? v : dur(v);
    '''
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_board.py -p no:randomly -n 1 2>&1 | tail -4
Exit: 0
Output:
    Command did not complete within its 120s timeout and was moved to the background (ID: bb0hplf8q). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-359-board-machine-waits/3d4a9487

### Call 60

Command:
    sed -n 1,80p tests/test_board_browser.py; grep -n "^def test\|^def _" tests/test_board_browser.py | head -30
Exit: 0
Output:
                # Headless runs its own build, so only a launch says whether the one it needs is here.
                if "Executable doesn't exist" not in str(e):
                    raise
                pytest.skip(f"Chromium isn't installed: {INSTALL}")
            try:
                yield browser
            finally:
                browser.close()


    IN_DRAWER = "() => document.getElementById('drawer').contains(document.activeElement)"
    24:def _load(name: str, path: Path):
    31:def test_no_plugin_script_names_playwright() -> None:
    92:def test_the_drawer_holds_focus_and_returns_it_to_its_card(board_url, chromium) -> None:
    145:def _problems(root: Path, name: str) -> list[str]:
    152:def test_a_stop_is_one_line_and_its_problems_fold(board_url, chromium) -> None:
    187:def test_an_open_fold_stays_open_across_a_poll(board_url, chromium) -> None:
    208:def test_a_stop_early_is_a_state_line_and_folds(board_url, chromium) -> None:
    241:def test_a_cards_problems_fold_under_it(board_url, chromium) -> None:
    269:def test_the_register_count_opens_the_seeds_view(board_url, chromium) -> None:

### Call 61

Command:
    sed -n 145,210p tests/test_board_browser.py; ls tests/fixtures/board/changes | head -30
Exit: 0
Output:
    001-draft-labels
    002-draft-history
    003-draft-export
    004-draft-search
    005-draft-sharing
    006-draft-purge
    007-draft-tags
    008-draft-import
    009-draft-merge
    010-draft-archive
    011-draft-preview
    012-draft-publish
    013-draft-rename
    014-draft-notify
    015-draft-filters
    016-draft-folders
    gates
    inbox.md
    seed-entry.md
    seed-intent.md

### Call 62

Command:
    cat >> tests/test_board_browser.py <<'EOF'


    @pytest.mark.browser
    def test_a_machine_wait_shows_on_its_card(board_url, chromium) -> None:
        """359 R8: a card whose change waits for the machine's slots says so on one line, with its
        place, kind, wait and cause; the band above the columns says the slots in use."""
        root, url = board_url
        factory = _load("factory_board_browser", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
        common = Path(subprocess.run(
            ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=root,
            capture_output=True, encoding="utf-8", check=True,
        ).stdout.strip())  # fmt: skip
        token, fd = factory._take_ticket(common, "001-draft-labels", "normal", 0, "gate", 3)
        try:
            factory._note_cause(common, token, "memory")
            page = chromium.new_page()
            page.set_default_timeout(PATIENT)
            page.goto(url)
            line = page.locator('.card[data-change="001-draft-labels"] .machine-wait')
            line.wait_for()
            assert re.fullmatch(
                r"waiting for the machine: place 1 · gate · .+ · memory pressure", line.inner_text()
            ), line.inner_text()
            assert page.locator(".machine-wait").count() == 1
            strip = page.locator("#gate-queue")
            assert re.search(r"\d+ of \d+ slots in use", strip.inner_text()), strip.inner_text()
            assert "memory pressure" in strip.inner_text()
        finally:
            factory._drop_ticket(common, token, fd)
    EOF
    grep -n "^PATIENT\|^RED_LINES" tests/test_board_browser.py; cat /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-359-board-machine-waits/3d4a9487-198e-4f37-b8df-6f0eeceea1a7/tasks/bb0hplf8q.output | tail -5
Exit: 0
Output:
    88:PATIENT = 120_000
    125:RED_LINES = """(name) => {

### Call 63

Command:
    grep -n "^def test.*split\|^def test.*idle\|^def test.*ready_wait\|^def _.*split\|_idle_split\|_ready_split" tests/test_metrics.py | head -40
Exit: 0
Output:
    258:def test_a_turn_longer_than_its_stage_is_split_across_the_segments(tmp_path: Path) -> None:
    1947:def test_without_a_landing_ready_waits_until_close() -> None:
    2002:def test_ready_split_parts_sum_to_ready_wait() -> None:
    2036:def test_lead_trailer_writes_the_split_after_ready_wait() -> None:
    2068:def test_idle_split_parts_sum_to_idle() -> None:
    2097:def test_lead_trailer_writes_the_idle_split_after_idle() -> None:

### Call 64

Command:
    sed -n 2000,2130p tests/test_metrics.py; grep -n "idle_slot\|wait_slot\|idle_waits\|ready-waits\|READY_WAITS" tests/test_metrics.py | head -30
Exit: 0
Output:
            parts, "runs", split, None
        )
        assert metrics.lead_trailer(parts, "runs") == (
            "Sdlc-Lead: lead=150 queued=10 agents=60 idle=30 ready_wait=30 landing=20 source=runs"
        )
        # 31 seconds four times in a 2-minute idle: each alone rounds up to 1, cumulatively 1, 0, 1, 0.
        short = metrics.lead_trailer(
            {"lead": 600, "idle": 124}, "runs", None,
            {"decide": 31, "asked": 31, "gate": 31, "slot": 31, "rest": 0},
        )  # fmt: skip
        read = metrics.parse_trailers(short)["lead"]
        assert sum(read[f"idle_{c}"] for c in metrics.IDLE_CAUSES) == read["idle"] == 2, short
        assert [read[f"idle_{c}"] for c in metrics.IDLE_CAUSES] == [1, 0, 1, 0, 0], short
        # No `idle` part, no idle fields.
        assert "idle_" not in metrics.lead_trailer({"lead": 600}, "runs", None, idle)

    2038:    `wait_train` and `wait_slot`, whole minutes, `wait_rest` the minutes left so the six add up to
    2047:        "wait_asked=5 wait_train=10 wait_gate=2 wait_slot=0 wait_rest=8 landing=20 source=runs"
    2108:        "idle_slot=1 idle_rest=10 ready_wait=30 wait_checks=5 wait_asked=5 wait_train=10 "
    2109:        "wait_gate=2 wait_slot=0 wait_rest=8 landing=20 source=runs"

### Call 65

Command:
    cat /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-359-board-machine-waits/3d4a9487-198e-4f37-b8df-6f0eeceea1a7/tasks/bb0hplf8q.output | tail -5
Exit: 0
Output:
    (Bash completed with no output)

### Call 66

Command:
    grep -n "^def _t\b\|^def _t(" -A3 tests/test_metrics.py; grep -n "^records\|factory_records\|^RECORDS" tests/test_metrics.py | head -5; grep -n "idle_waits" tests/*.py | head
Exit: 0
Output:
    1930:def _t(minutes: float) -> datetime:
    1931-    return T0 + timedelta(minutes=minutes)
    1932-
    1933-
    1300:        assert getattr(sdlc.factory_records, name).pattern == getattr(factory, name).pattern, name
    1301:    assert sdlc.factory_records.STOPPED == factory.STOPPED
    1302:    assert sdlc.factory_records.STEP == factory.STEP
    1303:    assert sdlc.factory_records.AGENT_TIMEOUT == factory.AGENT_TIMEOUT
    1304:    assert sdlc.factory_records.RECONSIDER == factory.RECONSIDER
    tests/test_archive.py:2668:    monkeypatch.setattr(sdlc.factory_records, "idle_waits", boom)
    tests/test_modules.py:1390:    "ANSWER_TASKS", "idle_waits",
    tests/test_modules.py:2266:    got = records.idle_waits(show, listing, _at("12:40"))
    tests/test_modules.py:2269:    empty = records.idle_waits(*_branch({}), _at("12:40"))
    tests/test_modules.py:2301:    got = records.idle_waits(*_branch(files), _at("11:40"))
    tests/test_modules.py:2304:    got = records.idle_waits(*_branch(files), _at("10:00"))

### Call 67

Command:
    sed -n 2225,2310p tests/test_modules.py
Exit: 0
Output:
        files = {
            "runs/costs.jsonl": costs,
            "build/round-1.gate.md": gate("Seconds: 120\nWaited: 60\n", "Seconds: 30\n"),
            "build/round-2.gate.md": gate("Seconds: 60\n", "Exit: 1\n"),
            "build/round-3.gate.md": gate("Seconds: 600\nWaited: 600\n"),
            "build/round-5.gate.md": gate("Seconds: 700\n"),
            "build/land-1.gate.md": gate("Seconds: 999\nWaited: 999\n"),
            "build/gate.md": gate("Seconds: 50\nWaited: 50\n"),
            "build/round-2.md": "Seconds: 400\n",
        }
        got = records.idle_waits(*_branch(files), _at("11:40"))
        assert (got["gate"], got["slot"]) == (210.0, 60.0)
        # Ready before any approver row ended: no round, no gate.
        got = records.idle_waits(*_branch(files), _at("10:00"))
        assert (got["gate"], got["slot"]) == (0.0, 0.0)


    def test_answer_tasks_are_the_factorys() -> None:
        """343 R3: every task core reads as a run started by an answer is one of `factory.py`'s."""
        records = _load("factory_records_answer_tasks", RECORDS_PY)

### Call 68

Command:
    cat >> tests/test_metrics.py <<'EOF'


    # ---------------------------------------------------------------- 359: waits for the machine


    @pytest.mark.portable
    def test_machine_waits_split_ready_wait_and_idle() -> None:
        """359 R12: `pool` and `memory` are timed causes after the ones before them, so a train
        keeps an instant it holds; `rest` stays last, and the trailer gains `wait_pool`,
        `wait_memory`, `idle_pool` and `idle_memory` in that order."""
        assert metrics.READY_CAUSES == ("checks", "asked", "train", "pool", "memory", "gate", "slot",
                                        "rest")  # fmt: skip
        assert metrics.IDLE_CAUSES == ("decide", "asked", "pool", "memory", "gate", "slot", "rest")
        # Ready 0 to 100: a train 0 to 20 holds its instants; the pool's wait 10 to 30 keeps 20 to 30;
        # memory 30 to 40; then the gate's 5 untimed minutes, and the rest.
        timed = {"train": [(_t(0), _t(20))], "pool": [(_t(10), _t(30))], "memory": [(_t(30), _t(40))]}
        got = metrics.ready_split(_t(0), _t(100), timed, 0, 5 * 60)
        assert got == {"checks": 0, "asked": 0, "train": 1200, "pool": 600, "memory": 600,
                       "gate": 300, "slot": 0, "rest": 3300}, got  # fmt: skip
        # Idle 0 to 100 with an agent 0 to 50: the pool's wait 40 to 60 keeps only 50 to 60; a
        # decision 55 to 70 came first and holds 55 to 70, so the pool keeps 50 to 55.
        timed = {"decide": [(_t(55), _t(70))], "pool": [(_t(40), _t(60))], "memory": [(_t(80), _t(90))]}
        got = metrics.idle_split(_t(0), _t(100), [(_t(0), _t(50))], timed, 0, 0)
        assert got == {"decide": 900, "asked": 0, "pool": 300, "memory": 600, "gate": 0, "slot": 0,
                       "rest": 1200}, got  # fmt: skip
        parts = {"lead": 9000, "idle": 3000, "ready_wait": 6000}
        line = metrics.lead_trailer(parts, "runs", metrics.ready_split(
            _t(0), _t(100), {"pool": [(_t(10), _t(30))]}, 0), got)  # fmt: skip
        assert "idle_asked=0 idle_pool=5 idle_memory=10 idle_gate=0" in line, line
        assert "wait_train=0 wait_pool=20 wait_memory=0 wait_gate=0" in line, line


    @pytest.mark.portable
    def test_the_causes_still_add_up_with_machine_waits() -> None:
        """359 R12: with machine waits, the fields of each split still add up to their part, read
        back from the trailer; a split with no machine waits writes `wait_pool=0`."""
        timed = {"checks": [(_t(5), _t(25))], "asked": [(_t(20), _t(33))],
                 "pool": [(_t(0), _t(17)), (_t(60), _t(61))], "memory": [(_t(15), _t(47))]}  # fmt: skip
        split = metrics.ready_split(_t(0), _t(97), timed, 600, 120)
        assert sum(split.values()) == 97 * 60 and min(split.values()) >= 0
        agents = [(_t(0), _t(11)), (_t(70), _t(80))]
        idle = metrics.idle_split(_t(0), _t(97), agents, {**timed, "decide": timed["checks"]}, 60, 60)
        total = metrics.lead_time(_t(-1), _t(200), _t(0), _t(97), None, agents)["idle"]
        assert sum(idle.values()) == total and min(idle.values()) >= 0
        line = metrics.lead_trailer({"lead": 9000, "idle": total, "ready_wait": 97 * 60}, "runs",
                                    split, idle)  # fmt: skip
        read = metrics.parse_trailers(line)["lead"]
        assert sum(read[f"wait_{c}"] for c in metrics.READY_CAUSES) == read["ready_wait"]
        assert sum(read[f"idle_{c}"] for c in metrics.IDLE_CAUSES) == read["idle"]
        plain = metrics.lead_trailer({"lead": 600, "ready_wait": 60}, "runs",
                                     metrics.ready_split(_t(0), _t(1), {}, 0))  # fmt: skip
        assert "wait_pool=0 wait_memory=0" in plain, plain


    def _branch_of(files: dict):
        def show(rel: str) -> str | None:
            return files.get(rel)

        def listing(rel: str) -> str:
            return "\n".join(k for k in sorted(files) if k.startswith(f"{rel}/"))

        return show, listing


    @pytest.mark.portable
    def test_a_wait_recorded_twice_counts_once() -> None:
        """359 R13: a round gate's `Waited:` is `idle_slot` only while the branch has no
        `runs/machine-waits.jsonl`; with it, the gate's wait is the rows' `pool` and `memory`, never
        both."""
        records = sdlc.factory_records
        cost = json.dumps({"role": "approver", "task": "approve", "round": 1,
                           "started": "2026-10-01T11:00:00Z", "ended": "2026-10-01T11:05:00Z"})
        gate = "# Gate\n\n## Attempt 1\n\nVerdict: PASS\nSeconds: 120\nWaited: 90\n"
        row = json.dumps({"step": "gate", "kind": "gate", "since": "2026-10-01T10:00:00Z",
                          "until": "2026-10-01T10:01:30Z", "pool": 60, "memory": 30, "took": True})
        files = {"runs/costs.jsonl": cost + "\n", "build/round-1.gate.md": gate}
        ready = datetime(2026, 10, 1, 12, tzinfo=UTC)
        old = records.idle_waits(*_branch_of(files), ready)
        assert (old["slot"], old["pool"], old["memory"]) == (90.0, [], [])
        new = records.idle_waits(*_branch_of({**files, "runs/machine-waits.jsonl": row + "\n"}), ready)
        at = datetime(2026, 10, 1, 10, tzinfo=UTC)
        assert new["slot"] == 0.0 and new["gate"] == 120.0
        assert new["pool"] == [(at, at + timedelta(seconds=60))]
        assert new["memory"] == [(at + timedelta(seconds=60), at + timedelta(seconds=90))]
        timed = {"pool": new["pool"], "memory": new["memory"]}
        split = metrics.idle_split(at, ready, [], timed, new["gate"], new["slot"])
        assert (split["pool"], split["memory"], split["slot"]) == (60, 30, 0), split
    EOF
    grep -n "^from datetime\|^import json\|^sdlc =\|^metrics =" tests/test_metrics.py | head
Exit: 0
Output:
    11:import json
    14:from datetime import UTC, datetime, timedelta
    21:metrics = importlib.util.module_from_spec(_spec)

### Call 69

Command:
    sed -n 15,40p tests/test_metrics.py; grep -n "sdlc\b" tests/test_metrics.py | head -5; cat /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-359-board-machine-waits/3d4a9487-198e-4f37-b8df-6f0eeceea1a7/tasks/bb0hplf8q.output | tail -5
Exit: 0
Output:
    SENTINEL = "words only the person typed"
    T0 = datetime(2026, 10, 1, 9, 0, tzinfo=UTC)
    CFG = {"idle_minutes": 30, "stop_allowance": 1}


    def _at(minutes: float) -> str:
        return (T0 + timedelta(minutes=minutes)).isoformat().replace("+00:00", "Z")


    def user(t: float, text: object, branch: str = BRANCH, **kw) -> dict:
        return {"type": "user", "timestamp": _at(t), "gitBranch": branch, "message": {"content": text},
                **kw}  # fmt: skip


    def cmd(t: float, name: str, args: str = "", branch: str = BRANCH) -> dict:
    91:        cmd(0, "sdlc:status", "", "main"),  # before the intent: another matter
    93:        cmd(2, "sdlc:intent", "reopen drafts", "main"),
    98:    other_work = [cmd(3, "sdlc:spec", "", OTHER), turn(5, 2, OTHER), user(7, "yes", OTHER)]
    100:        cmd(100, "sdlc:intent", "titles", "main"),  # another change's intent, on main
    102:        cmd(110, "sdlc:close", "12", "main"),

### Call 70

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_metrics.py")
    t = p.read_text()
    old = '''    records = sdlc.factory_records
        cost = json.dumps({"role": "approver"'''
    new = '''    spec = importlib.util.spec_from_file_location(
            "factory_records_twice", ROOT / "scripts" / "factory_records.py"
        )
        records = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(records)
        cost = json.dumps({"role": "approver"'''
    assert old in t
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py -k "machine_waits_split or still_add_up_with or recorded_twice" -p no:randomly 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_metrics.py::test_machine_waits_split_ready_wait_and_idle - ...
    FAILED tests/test_metrics.py::test_the_causes_still_add_up_with_machine_waits
    FAILED tests/test_metrics.py::test_a_wait_recorded_twice_counts_once - KeyErr...
    3 failed, 220 deselected in 0.34s

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/metrics.py")
    t = p.read_text()
    reps = [
    ('''# What a ready change waits on (308, 343), in the order an instant two of the timed ones hold is
    # given: its acceptance checks run before ready, the person asked, a train under way; then the
    # hand gate running and its slot wait (untimed); and the rest.
    READY_CAUSES = ("checks", "asked", "train", "gate", "slot", "rest")
    ''',
    '''# What a ready change waits on (308, 343, 359), in the order an instant two of the timed ones hold
    # is given: its acceptance checks run before ready, the person asked, a train under way, a step
    # waiting for the machine's slots (`pool`) and for memory (`memory`); then the hand gate running
    # and its slot wait (untimed); and the rest. The machine's two come after the causes before them,
    # so those keep every instant they claimed before 359.
    READY_CAUSES = ("checks", "asked", "train", "pool", "memory", "gate", "slot", "rest")
    READY_TIMED = ("checks", "asked", "train", "pool", "memory")
    '''),
    ('''    """`ready_wait`, `ready` to `end`, in seconds by cause (`READY_CAUSES`): each of `timed`'s
        `checks`, `asked` and `train` intervals clipped to the window, an instant counted once, for
        the first cause that holds it; `gate` and then `slot`, untimed seconds, each capped at what is
        left; and `rest`, the remainder, so the six add up to `end - ready` exactly."""
        out = dict.fromkeys(READY_CAUSES, 0.0)
        out.update(_claim(ready, end, timed, READY_CAUSES[:3], []))
        left = max(0.0, (end - ready).total_seconds()) - sum(out[c] for c in READY_CAUSES[:3])''',
    '''    """`ready_wait`, `ready` to `end`, in seconds by cause (`READY_CAUSES`): each of `timed`'s
        `READY_TIMED` intervals clipped to the window, an instant counted once, for the first cause
        that holds it; `gate` and then `slot`, untimed seconds, each capped at what is left; and
        `rest`, the remainder, so they add up to `end - ready` exactly."""
        out = dict.fromkeys(READY_CAUSES, 0.0)
        out.update(_claim(ready, end, timed, READY_TIMED, []))
        left = max(0.0, (end - ready).total_seconds()) - sum(out[c] for c in READY_TIMED)'''),
    ('''# What a factory change's idle time went on (343), in the order an instant two of the timed ones
    # hold is given: the run waiting on an answer (a blocking decision, a direction, a reask's yes),
    # the person in a dialog; then a round's gate running and its slot wait (untimed); and the rest.
    IDLE_CAUSES = ("decide", "asked", "gate", "slot", "rest")
    ''',
    '''# What a factory change's idle time went on (343, 359), in the order an instant two of the timed
    # ones hold is given: the run waiting on an answer (a blocking decision, a direction, a reask's
    # yes), the person in a dialog, a step waiting for the machine's slots and for memory; then a
    # round's gate running and its slot wait (untimed); and the rest.
    IDLE_CAUSES = ("decide", "asked", "pool", "memory", "gate", "slot", "rest")
    IDLE_TIMED = ("decide", "asked", "pool", "memory")
    '''),
    ('''    """`lead_time()`'s `idle`, for the same `first`, `ready` and `intervals`, in seconds by cause
        (`IDLE_CAUSES`): `timed`'s `decide` and `asked` intervals clipped to `first`..`ready` with the
        agents' union taken out, an instant counted once, for the first cause that holds it; `gate`
        and then `slot`, untimed seconds, each capped at what is left; and `rest`, the remainder, so
        the five add up to `idle` exactly."""
        agents = _union((max(s, first), min(e, ready)) for s, e in intervals)
        out = dict.fromkeys(IDLE_CAUSES, 0.0)
        left = max(0.0, (ready - first).total_seconds() - _length(agents))
        out.update(_claim(first, ready, timed, IDLE_CAUSES[:2], agents))
        left -= sum(out[c] for c in IDLE_CAUSES[:2])''',
    '''    """`lead_time()`'s `idle`, for the same `first`, `ready` and `intervals`, in seconds by cause
        (`IDLE_CAUSES`): `timed`'s `IDLE_TIMED` intervals clipped to `first`..`ready` with the
        agents' union taken out, an instant counted once, for the first cause that holds it; `gate`
        and then `slot`, untimed seconds, each capped at what is left; and `rest`, the remainder, so
        they add up to `idle` exactly."""
        agents = _union((max(s, first), min(e, ready)) for s, e in intervals)
        out = dict.fromkeys(IDLE_CAUSES, 0.0)
        left = max(0.0, (ready - first).total_seconds() - _length(agents))
        out.update(_claim(first, ready, timed, IDLE_TIMED, agents))
        left -= sum(out[c] for c in IDLE_TIMED)'''),
    ('''    """`split`'s seconds as whole-minute fields `<prefix><cause>`, rounded cumulatively, each the
        minutes its running total adds, so rounding each on its own can never make them overrun
        `total`; the last cause gets the minutes the others leave, so they add up to `total`."""
        fields, running, before = {}, 0.0, 0
        for c in causes[:-1]:
    ''',
    '''    """`split`'s seconds as whole-minute fields `<prefix><cause>`, rounded cumulatively, each the
        minutes its running total adds, so rounding each on its own can never make them overrun
        `total`; the last cause gets the minutes the others leave, so they add up to `total`. A cause
        `split` doesn't hold, a split made before it was one (359's `pool` and `memory`), has no
        field."""
        fields, running, before = {}, 0.0, 0
        for c in causes[:-1]:
            if c not in split:
                continue
    '''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:80]
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py -k "machine_waits_split or still_add_up_with or split or trailer" -p no:randomly 2>&1 | tail -8
Exit: 0
Output:
    tests/test_metrics.py:2112: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_metrics.py::test_ready_split_parts_sum_to_ready_wait - Asse...
    FAILED tests/test_metrics.py::test_lead_trailer_writes_the_split_after_ready_wait
    FAILED tests/test_metrics.py::test_idle_split_parts_sum_to_idle - AssertionEr...
    FAILED tests/test_metrics.py::test_lead_trailer_writes_the_idle_split_after_idle
    4 failed, 10 passed, 209 deselected in 0.26s

### Call 72

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    p = Path("tests/test_metrics.py")
    t = p.read_text()
    start = t.index("def test_ready_split_parts_sum_to_ready_wait")
    end = t.index("# ---------------------------------------------------------------- 359: waits for the machine")
    seg = t[start:end]
    seg = seg.replace('''    assert metrics.READY_CAUSES == ("checks", "asked", "train", "gate", "slot", "rest")\n''',
                      '''    assert metrics.READY_CAUSES == ("checks", "asked", "train", "pool", "memory", "gate", "slot",
                                        "rest")  # fmt: skip\n''')
    seg = seg.replace('''    assert metrics.IDLE_CAUSES == ("decide", "asked", "gate", "slot", "rest")\n''',
                      '''    assert metrics.IDLE_CAUSES == ("decide", "asked", "pool", "memory", "gate", "slot", "rest")\n''')
    # exact dicts returned by ready_split / idle_split gain pool and memory at 0
    seg = re.sub(r'(== \{"checks": [^}]*?"train": \d+, )("gate")', r'\1"pool": 0, "memory": 0, \2', seg)
    seg = re.sub(r'(== \{"decide": [^}]*?"asked": \d+, )("gate")', r'\1"pool": 0, "memory": 0, \2', seg)
    # sums over fields a line carries
    seg = seg.replace('sum(read[f"wait_{c}"] for c in metrics.READY_CAUSES)',
                      'sum(read.get(f"wait_{c}", 0) for c in metrics.READY_CAUSES)')
    seg = seg.replace('sum(read[f"idle_{c}"] for c in metrics.IDLE_CAUSES)',
                      'sum(read.get(f"idle_{c}", 0) for c in metrics.IDLE_CAUSES)')
    seg = seg.replace('[read[f"idle_{c}"] for c in metrics.IDLE_CAUSES]',
                      '[read[f"idle_{c}"] for c in metrics.IDLE_CAUSES if f"idle_{c}" in read]')
    t = t[:start] + seg + t[end:]
    p.write_text(t)
    EOF
    git diff --stat tests/test_metrics.py; uv run --group dev pytest -q tests/test_metrics.py -p no:randomly -n 1 2>&1 | tail -8
Exit: 0
Output:
     tests/test_metrics.py | 120 ++++++++++++++++++++++++++++++++++++++++++++------
     1 file changed, 106 insertions(+), 14 deletions(-)
                                 ^^^^^^^^^^^
    E       KeyError: 'pool'

    tests/test_metrics.py:2435: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_metrics.py::test_every_lead_cause_field_is_documented - Ass...
    FAILED tests/test_metrics.py::test_a_wait_recorded_twice_counts_once - KeyErr...
    2 failed, 221 passed in 1.77s

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    t = p.read_text()
    old = '''    never idle time. A row without times, and an attempt without the line, add nothing."""'''
    new = '''    never idle time. A row without times, and an attempt without the line, add nothing. And
        `pool` and `memory`, the spans of the branch's `MACHINE_WAITS` rows (`machine_spans()`, 359
        R13): with that file on the branch, the round gates' `Waited:` is the rows' and never `slot`,
        so no wait counts twice."""'''
    assert old in t
    t = t.replace(old, new)
    old = '''    return {"decide": sorted(decide), "gate": gate, "slot": slot}'''
    new = '''    rows = show(MACHINE_WAITS.as_posix())
        spans = machine_spans(machine_waits(rows or ""))
        if rows is not None:
            slot = 0.0
        return {"decide": sorted(decide), "gate": gate, "slot": slot, **spans}'''
    assert old in t
    t = t.replace(old, new)
    p.write_text(t)

    p = Path("scripts/closing.py")
    t = p.read_text()
    old = '''    under way open until `closed`; and, on the branch, `gate`, the hand gate's `Seconds:` (343
        R7), and `slot`, its `Waited:`."""'''
    new = '''    under way open until `closed`; `pool` and `memory`, the branch's waits for the machine
        (`factory_records.machine_spans()`, 359 R13); and, on the branch, `gate`, the hand gate's
        `Seconds:` (343 R7), and `slot`, its `Waited:`."""'''
    assert old in t
    t = t.replace(old, new)
    old = '''        "train": records.train_spans(trains, closed),
        }'''
    new = '''        "train": records.train_spans(trains, closed),
            **records.machine_spans(records.machine_waits(show(records.MACHINE_WAITS))),
        }'''
    assert old in t
    t = t.replace(old, new)
    old = '''    (`metrics.idle_split()`, 343 R4), each from its record: `decide`, `gate` and `slot` from its
        branch (`factory_records.idle_waits()`), and `asked`, each dialog naming the change, as
        `_ready_split()` reads it."""
        waits = sdlc.factory_records.idle_waits(*_branch_files(main, branch, folder), ready)
        timed = {"decide": waits["decide"], "asked": _asked(events)}'''
    new = '''    (`metrics.idle_split()`, 343 R4), each from its record: `decide`, `gate` and `slot`, and the
        machine's `pool` and `memory` (359 R13), from its branch (`factory_records.idle_waits()`), and
        `asked`, each dialog naming the change, as `_ready_split()` reads it."""
        waits = sdlc.factory_records.idle_waits(*_branch_files(main, branch, folder), ready)
        timed = {"decide": waits["decide"], "asked": _asked(events), "pool": waits["pool"],
                 "memory": waits["memory"]}  # fmt: skip'''
    assert old in t
    t = t.replace(old, new)
    p.write_text(t)

    p = Path("tests/test_modules.py")
    t = p.read_text()
    old = '''    assert empty == {"decide": [], "gate": 0.0, "slot": 0.0}'''
    assert old in t
    t = t.replace(old, '''    assert empty == {"decide": [], "gate": 0.0, "slot": 0.0, "pool": [], "memory": []}''')
    p.write_text(t)
    EOF
    grep -n "def show" -A3 scripts/closing.py | head; uv run --group dev pytest -q tests/test_metrics.py tests/test_modules.py -k "recorded_twice or decide_waits or round_gates" -p no:randomly 2>&1 | tail -3
Exit: 0
Output:
    260:    def show(rel: str) -> str | None:
    261-        return sdlc._git(main, "show", f"{branch}:{folder}/{rel}")
    262-
    263-    def listing(rel: str) -> str:
    --
    400:    def show(rel) -> str:
    401-        return sdlc._git(main, "show", f"{branch}:{folder}/{rel.as_posix()}") or ""
    402-
    403-    asked = _asked(events)
    ...                                                                      [100%]
    3 passed, 364 deselected in 0.16s

### Call 74

Command:
    cat /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-359-board-machine-waits/3d4a9487-198e-4f37-b8df-6f0eeceea1a7/tasks/bb0hplf8q.output | tail -8
Exit: 0
Output:
    (Bash completed with no output)

### Call 75

Command:
    grep -n "def test.*pipeline\|def test.*idle\|def test.*cause\|_pipeline(\|pipeline_counts\|lead_view(" tests/test_retro.py | head -30
Exit: 0
Output:
    4927:def test_rework_causes_change_no_other_cost_figure(tmp_path: Path) -> None:
    4981:def test_rework_causes_count_rounds_sent_back_and_add_up_exactly(tmp_path: Path) -> None:
    5046:def test_the_report_shows_rework_by_cause(tmp_path: Path) -> None:
    5063:def test_the_cost_bundle_carries_rework_causes(tmp_path: Path) -> None:
    5329:def _pipeline(root: Path) -> dict:
    5345:def test_pipeline_is_null_with_no_factory_change(tmp_path: Path) -> None:
    5351:    out = _pipeline(root)
    5363:def test_pipeline_gates_by_window(tmp_path: Path) -> None:
    5382:    gates = _pipeline(root)["gates"]
    5391:def test_pipeline_red_gate_rate(tmp_path: Path) -> None:
    5400:    assert _pipeline(root)["red_gate"] == {"builds": 2, "red": 1, "rate": 0.5, "n": 2}
    5409:def test_pipeline_landing_train_figures(tmp_path: Path) -> None:
    5436:    landing = _pipeline(root)["landing"]
    5478:    out = _pipeline(root)
    5492:    never 0, and `pipeline_counts()` says the change wasn't scoped."""
    5499:    out = _pipeline(root)
    5502:    counts = sdlc.factory_records.pipeline_counts(
    5512:def test_pipeline_depth_share(tmp_path: Path) -> None:
    5521:    depth = _pipeline(root)["depth"]
    5527:def test_pipeline_unreviewed_landings(tmp_path: Path) -> None:

### Call 76

Command:
    tail -5 /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-359-board-machine-waits/3d4a9487-198e-4f37-b8df-6f0eeceea1a7/tasks/bb0hplf8q.output
Exit: 0
Output:
    FAILED tests/test_board.py::test_the_board_shows_the_gate_queue - AssertionEr...
    FAILED tests/test_board.py::test_the_board_strip_names_each_kind - AttributeE...
    2 failed, 423 passed, 54 skipped in 236.03s (0:03:56)

    [exited with code 0]

### Call 77

Command:
    grep -n "def test_the_board_shows_the_gate_queue\|def test_the_board_strip_names_each_kind" -A40 tests/test_board.py | head -90
Exit: 0
Output:
    4512-# ---------------------------------------------------------------- 359: waits for the machine
    4513-
    4514-
    4515-def _common_of(root: Path) -> Path:
    4516-    return Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    4517-
    4518-
    4519-def _pool_of(root: Path, slots: int) -> dict:
    4520-    """The base branch's `[machine] slots`, committed, and the factory's machine for it."""
    4521-    _write(root / ".sdlc" / "factory.toml", f"[machine]\nslots = {slots}\n")
    4522-    _git(root, "add", ".sdlc/factory.toml")
    4523-    _git(root, "commit", "-q", "-m", "the pool")
    4524-    return factory.machine_of(slots)
    4525-
    4526-
    4527-def test_the_band_shows_the_slots_in_use_by_kind(repo) -> None:
    4528-    """359 R7: `machine` in the board's state is the base branch's pool, the slots live holds
    4529-    take, in total and by kind of step, and the last memory reading."""
    4530-    machine = _pool_of(repo, 10)
    4531-    assert board.state(repo)["machine"]["used"] == 0

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    t = p.read_text()
    assert t.count(r'r"function gateQueue\(q\) \{(.*?)\n\}"') == 2
    t = t.replace(r'r"function gateQueue\(q\) \{(.*?)\n\}"', r'r"function gateQueue\(q, m\) \{(.*?)\n\}"')
    t = t.replace('''def _common_of(root: Path) -> Path:
        return Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))


    ''', "")
    t = t.replace("_common_of(", "_common(")
    p.write_text(t)
    EOF
    grep -n "^def _common" tests/test_board.py; uv run --group dev pytest -q tests/test_board.py -k "gate_queue or strip_names or band_shows or reading_the_machine or waits_for_the_machine or machine_lines or park_on_the_machine or render_key or writes_nothing" -p no:randomly 2>&1 | tail -3
Exit: 0
Output:
    3903:def _common(root: Path) -> Path:
    ..........                                                               [100%]
    10 passed, 469 deselected in 8.28s

### Call 79

Command:
    uv run --group dev pytest -q tests/test_board_browser.py -k machine_wait -rs -p no:randomly 2>&1 | tail -4
Exit: 0
Output:
    s                                                                        [100%]
    =========================== short test summary info ============================
    SKIPPED [1] tests/test_board_browser.py:302: Chromium isn't installed: uv run --group dev playwright install --only-shell chromium
    1 skipped, 7 deselected in 5.84s

### Call 80

Command:
    sed -n 3012,3100p tests/test_retro.py; sed -n 5300,5390p tests/test_retro.py
Exit: 0
Output:
                 "build/round-1.gate.md": _gate_file(("PASS", 5.0, 0.0))})  # fmt: skip
        _retrospective(root, "2026-10-05", "# Direction\n")
        _factory(root, "002-reopen-drafts", {
            "decision.md": READY,
            "build/round-1.gate.md": _gate_file(("FAIL", 10.0, 1.0), ("PASS", 20.0, 2.0)),
            "build/land-1.gate.md": _gate_file(("PASS", 50.0, 5.0)),
            "build/gate.md": _gate_file(("PASS", 999.0, 999.0)),
        }, closed="2026-10-06")  # fmt: skip
        _factory(root, "003-draft-titles", {
            "decision.md": READY,
            "build/round-1.gate.md": _gate_file(("PASS", 30.0, 3.0)),
            "build/round-2.gate.md": _gate_file(("PASS", 40.0, None)),
        }, closed="2026-10-07")  # fmt: skip
        gates = _pipeline(root)["gates"]
        assert gates["window"]["round"]["seconds"] == {"n": 4, "median": 25.0, "p85": 40.0}
        assert gates["window"]["round"]["wait"] == {"n": 3, "median": 2.0, "p85": 3.0}
        assert gates["window"]["land"]["seconds"] == {"n": 1, "median": 50.0, "p85": 50.0}
        assert gates["window"]["land"]["wait"] == {"n": 1, "median": 5.0, "p85": 5.0}
        assert gates["previous"]["round"]["seconds"] == {"n": 1, "median": 5.0, "p85": 5.0}
        assert gates["previous"]["land"]["seconds"] == {"n": 0, "median": None, "p85": None}

### Call 81

Command:
    grep -n "^def _factory\|^def _led\|^def _views\|^READY =" -A6 tests/test_retro.py | head -40
Exit: 0
Output:
    3694-def _run(files: dict[str, str]):
    3695-    """`show` and `listing` over a change folder held as `{rel: text}`, as retro's are at a
    3696-    change's own commit."""
    --
    4019:def _factory(root: Path, name: str, files: dict[str, str], **kw) -> None:
    4020-    """A factory change closed with `files` in its folder, `{rel: text}`, as its run left them."""
    4021-    _close(root, name, tier=2, texts={f".sdlc/work/{name}/{r}": t for r, t in files.items()}, **kw)
    4022-
    4023-
    4024-def _autonomy(root: Path) -> dict:
    4025-    return _retro(root)["autonomy"]
    --
    5688:def _factory_texts(name: str, rows: list[dict], asks: int = 0, garbled: bool = False) -> dict:
    5689-    """A factory change's records as its own commit holds them: a decision, its ejection rows and
    5690-    `asks` fixes asked at landing."""
    5691-    folder = f".sdlc/work/{name}"
    5692-    lines = [json.dumps(r) for r in rows] + (["not a row"] if garbled else [])
    5693-    texts = {f"{folder}/decision.md": "DECISION: READY\n"}
    5694-    if lines:
    --

### Call 82

Command:
    cat >> tests/test_retro.py <<'EOF'


    # ---------------------------------------------------------------- 359: waits for the machine


    def test_a_line_without_machine_fields_is_still_split() -> None:
        """359 R14: a `Close` line from before 359 (343's five `idle_*`, 308's `wait_*`) is still
        split; `pool` and `memory` are shared over the lines that carry them, by their report
        names."""
        old = {"lead": 100, "idle": 30, "idle_decide": 10, "idle_asked": 5, "idle_gate": 4,
               "idle_slot": 1, "idle_rest": 10, "ready_wait": 40, "wait_checks": 10, "wait_asked": 10,
               "wait_train": 0, "wait_slot": 10, "wait_rest": 10}  # fmt: skip
        new = {"lead": 100, "idle": 20, "idle_decide": 2, "idle_asked": 2, "idle_pool": 6,
               "idle_memory": 4, "idle_gate": 2, "idle_slot": 0, "idle_rest": 4, "ready_wait": 10,
               "wait_checks": 0, "wait_asked": 0, "wait_train": 0, "wait_pool": 5, "wait_memory": 0,
               "wait_gate": 0, "wait_slot": 0, "wait_rest": 5}  # fmt: skip
        changes = [_led("001-a", 2, "factory", old), _led("002-b", 2, "factory", new)]
        lead = _views(changes)["lead"]
        assert lead["idle_causes"]["decide"] == {"share": 0.24, "changes": 2}
        assert lead["idle_causes"]["pool"] == {"share": 0.3, "changes": 1}
        assert lead["idle_causes"]["memory"] == {"share": 0.2, "changes": 1}
        assert lead["ready_causes"]["pool"] == {"share": 0.5, "changes": 1}
        assert lead["ready_causes"]["checks"] == {"share": 0.2, "changes": 2}
        alone = _views(changes[:1])["lead"]
        assert "pool" not in alone["idle_causes"] and alone["idle_causes"]["decide"]["changes"] == 1
        assert sdlc.retro.READY_NAMES["pool"] == sdlc.retro.IDLE_NAMES["pool"] == "the machine's slots"
        assert sdlc.retro.READY_NAMES["memory"] == sdlc.retro.IDLE_NAMES["memory"] == "memory"
        template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
        text = sdlc.retro.render_report(template, {"process": _views(changes)})
        assert "the machine's slots 30% (of 1), memory 20% (of 1)" in text, text


    def _wait_row(step: str, since: str, until: str, pool: float, memory: float, **kw) -> str:
        return json.dumps({"step": step, "kind": kw.get("kind", "gate"), "since": since,
                           "until": until, "pool": pool, "memory": memory, "took": True}) + "\n"


    def test_the_retro_counts_machine_waits_by_step_and_cause(tmp_path: Path) -> None:
        """359 R15: the pipeline's `machine` reads each factory change's committed wait rows: per
        step the waits and the spread of their seconds, the seconds by cause, which cause dominates,
        and the changes; a change built by hand counts in none, and with nothing to divide by the
        per-change figure is null."""
        root = _repo(tmp_path)
        rows = (_wait_row("gate", "2026-10-01T10:00:00Z", "2026-10-01T10:01:40Z", 60, 40)
                + _wait_row("agent", "2026-10-01T11:00:00Z", "2026-10-01T11:00:30Z", 30, 0,
                            kind="agent")
                + json.dumps({"step": "gate", "since": "2026-10-01T12:00:00Z",
                              "until": "2026-10-01T12:00:10Z"}) + "\n")  # fmt: skip
        _factory(root, "001-reopen-drafts", {"decision.md": READY,
                                             "runs/machine-waits.jsonl": rows})  # fmt: skip
        _factory(root, "002-draft-titles", {"decision.md": READY})
        _close(root, "003-by-hand")
        machine = _pipeline(root)["machine"]
        assert machine["steps"]["gate"] == {"waits": 2, "seconds": {"n": 2, "median": 55.0,
                                                                    "p85": 100.0}}  # fmt: skip
        assert machine["steps"]["agent"] == {"waits": 1, "seconds": {"n": 1, "median": 30.0,
                                                                     "p85": 30.0}}  # fmt: skip
        assert machine["seconds"] == {"pool": 90.0, "memory": 40.0, "unknown": 10.0}
        assert machine["dominant"] == "slots"
        assert (machine["changes"], machine["n"], machine["per_change"]) == (1, 2, 70.0)
        by_change = {c["name"]: c["machine_wait"] for c in _pipeline(root)["changes"]}
        assert by_change == {"001-reopen-drafts": 140.0, "002-draft-titles": 0.0}
        text = sdlc.retro._pipeline_speed_text(_pipeline(root), {})
        assert "Waits for the machine: 3 over 1 of 2 factory changes" in text, text
        assert "slots dominate" in text and "- gate: 2 waits" in text, text


    def test_no_machine_wait_reads_as_none(tmp_path: Path) -> None:
        """359 R15: with no rows, nothing dominates, the seconds are 0 and the steps none; with no
        factory change, the per-change figure is null."""
        root = _repo(tmp_path)
        _factory(root, "001-reopen-drafts", {"decision.md": READY})
        machine = _pipeline(root)["machine"]
        assert machine["dominant"] == "none" and machine["steps"] == {}
        assert machine["seconds"] == {"pool": 0.0, "memory": 0.0, "unknown": 0.0}
        root = _repo(tmp_path / "hand")
        _close(root, "001-by-hand")
        machine = _pipeline(root)["machine"]
        assert (machine["n"], machine["per_change"], machine["dominant"]) == (0, None, "none")
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "machine_fields or machine_waits_by or no_machine_wait" -p no:randomly 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_a_line_without_machine_fields_is_still_split
    FAILED tests/test_retro.py::test_the_retro_counts_machine_waits_by_step_and_cause
    FAILED tests/test_retro.py::test_no_machine_wait_reads_as_none - KeyError: 'm...
    3 failed, 342 deselected in 4.19s

### Call 83

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    t = p.read_text()
    old = '''    `STEP`'s `DEPTH:`. A figure no record holds is None or empty, never a zero made up. None for
        a change built by hand (no `decision.md`). Never raises."""'''
    new = '''    `STEP`'s `DEPTH:`; and `machine_waits`, its steps' waits for the machine
        (`machine_waits()`, 359 R15). A figure no record holds is None or empty, never a zero made
        up. None for a change built by hand (no `decision.md`). Never raises."""'''
    assert old in t
    t = t.replace(old, new)
    old = '''        "depth": step["depth"] if step else None,
        }  # fmt: skip'''
    new = '''        "depth": step["depth"] if step else None,
            "machine_waits": machine_waits(show(MACHINE_WAITS.as_posix()) or ""),
        }  # fmt: skip'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)

    p = Path("scripts/retro.py")
    t = p.read_text()
    reps = [
    ('''READY_NAMES = {
        "checks": "its checks", "asked": "the person asked", "train": "a train",
        "gate": "the gate running", "slot": "a gate slot", "rest": "the rest",
    }  # fmt: skip''',
    '''READY_NAMES = {
        "checks": "its checks", "asked": "the person asked", "train": "a train",
        "pool": "the machine's slots", "memory": "memory", "gate": "the gate running",
        "slot": "a gate slot", "rest": "the rest",
    }  # fmt: skip'''),
    ('''IDLE_NAMES = {
        "decide": "a decision", "asked": "the person asked", "gate": "the gate running",
        "slot": "a gate slot", "rest": "the rest",
    }  # fmt: skip''',
    '''IDLE_NAMES = {
        "decide": "a decision", "asked": "the person asked", "pool": "the machine's slots",
        "memory": "memory", "gate": "the gate running", "slot": "a gate slot", "rest": "the rest",
    }  # fmt: skip

    # The fields that make a line's `idle` split (343's five): `idle_pool` and `idle_memory` (359)
    # came later, so a line without them is still split, and their shares are taken over the lines
    # that carry them.
    IDLE_SPLIT = ("decide", "asked", "gate", "slot", "rest")'''),
    ('''    # 343 R9: `idle` by cause, over the changes whose line carries all five `idle_*` fields.
        idled = [lead for _, lead in led
                 if isinstance(lead.get("idle"), int)
                 and all(isinstance(lead.get(f"idle_{c}"), int)
                         for c in sdlc.metrics.IDLE_CAUSES)]  # fmt: skip''',
    '''    # 343 R9, 359 R14: `idle` by cause, over the changes whose line carries 343's five `idle_*`
        # fields, a cause added later over the split lines that carry it.
        idled = [lead for _, lead in led
                 if isinstance(lead.get("idle"), int)
                 and all(isinstance(lead.get(f"idle_{c}"), int) for c in IDLE_SPLIT)]  # fmt: skip'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:60]
        t = t.replace(a, b)

    # pipeline machine figures
    old = '''    scoped = [c for c in lands if c["scoped"]]
        missed = [c for c in scoped if c["gate_ejections"]]'''
    new = '''    scoped = [c for c in lands if c["scoped"]]
        missed = [c for c in scoped if c["gate_ejections"]]
        machine = _machine_waits(found)'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''        "red_gate": {
                "builds": len(builds),'''
    new = '''        "machine": machine,
            "red_gate": {
                "builds": len(builds),'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''                "unreviewed": (c["rec"].get("landed") or {}).get("unreviewed"),
                }
                for c in window
                if c["counts"] is not None'''
    new = '''                "unreviewed": (c["rec"].get("landed") or {}).get("unreviewed"),
                    "machine_wait": round(sum(_wait_seconds(r) for r in c["counts"]["machine_waits"]),
                                          1),  # fmt: skip
                }
                for c in window
                if c["counts"] is not None'''
    assert t.count(old) == 1, "changes"
    t = t.replace(old, new)

    old = '''def _pipeline(home: Path, changes: list[dict], previous: list[dict] | None) -> dict:'''
    new = '''# The steps that wait for the machine (359 R10), in the order the report names them; a step a row
    # names that isn't one of them is told after them.
    WAIT_STEPS = ("gate", "check", "precheck", "accept", "agent")


    def _wait_seconds(row: dict) -> float:
        return row["pool"] + row["memory"] + row["unknown"]


    def _machine_waits(found: list[dict]) -> dict:
        """The factory changes' waits for the machine (359 R15), from the rows each committed
        (`pipeline_counts()`' `machine_waits`): `steps`, per step that waited, its waits and the
        spread of their seconds; `seconds`, the seconds by cause (`pool`, `memory`, `unknown`);
        `dominant`, `slots` or `memory`, whichever held the more, or `none` when neither did;
        `changes`, the changes that waited, of `n`, the factory changes; and `per_change`, the
        seconds over them, null with none."""
        rows = [r for c in found for r in c["machine_waits"]]
        named = {r["step"] for r in rows}
        steps = {}
        for step in [*WAIT_STEPS, *sorted(named - set(WAIT_STEPS))]:
            mine = [_wait_seconds(r) for r in rows if r["step"] == step]
            if mine:
                steps[step] = {"waits": len(mine), "seconds": _spread(mine)}
        seconds = {cause: round(sum(r[cause] for r in rows), 1) for cause in ("pool", "memory",
                                                                             "unknown")}  # fmt: skip
        dominant = (
            "none" if not seconds["pool"] and not seconds["memory"]
            else "slots" if seconds["pool"] >= seconds["memory"] else "memory"
        )  # fmt: skip
        total = sum(seconds.values())
        return {
            "steps": steps, "seconds": seconds, "dominant": dominant,
            "changes": sum(1 for c in found if c["machine_waits"]), "n": len(found),
            "per_change": _share(total, len(found)) if found else None,
        }  # fmt: skip


    def _pipeline(home: Path, changes: list[dict], previous: list[dict] | None) -> dict:'''
    assert t.count(old) == 1
    t = t.replace(old, new)

    old = '''        _coverage_line("landing", land),
        ]
        return "Pipeline:\\n\\n" + "\\n".join(lines)'''
    new = '''        _coverage_line("landing", land),
            *_machine_text(pipeline.get("machine")),
        ]
        return "Pipeline:\\n\\n" + "\\n".join(lines)


    def _machine_text(machine: dict | None) -> list[str]:
        """The pipeline's lines on the waits for the machine (359 R15): how many, over how many
        changes, the seconds by cause and which dominates, then each step's waits."""
        if not machine:
            return []
        waits = sum(s["waits"] for s in machine["steps"].values())
        s = machine["seconds"]
        said = {"slots": "slots dominate", "memory": "memory dominates", "none": "nothing waited"}
        lines = [
            f"- Waits for the machine: {waits} over {machine['changes']} of {machine['n']} factory "
            f"changes ({_num(machine['per_change'])}s per change); slots {_num(s['pool'])}s, memory "
            f"{_num(s['memory'])}s, cause unknown {_num(s['unknown'])}s: "
            f"{said[machine['dominant']]}."
        ]
        for step, figures in machine["steps"].items():
            lines.append(f"  - {step}: {figures['waits']} waits, {_spread_text(figures['seconds'])}.")
        return lines'''
    assert t.count(old) == 1, "text"
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    grep -n "def _share" -A8 scripts/retro.py | head -12; uv run --group dev pytest -q tests/test_retro.py -k "machine_fields or machine_waits_by or no_machine_wait" -p no:randomly 2>&1 | tail -15
Exit: 0
Output:
    949-
    950-def _cost_why(c: dict, waste: bool = False) -> str:
    951-    """Why a change's cost (174 R8), or with `waste` its waste (R9), isn't measured: no rows (by
    952-    hand, or a factory run that recorded none), rows from before purposes, or rows with no
    953-    dollars, which are never read as $0."""
    self = PosixPath('<tmp>/pytest-of-<user>/pytest-427/test_no_machine_wait_reads_as_0/hand/repo')
    mode = 511, parents = False, exist_ok = False

        def mkdir(self, mode=0o777, parents=False, exist_ok=False):
            """
            Create a new directory at this given path.
            """
            try:
    >           os.mkdir(self, mode)
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-427/test_no_machine_wait_reads_as_0/hand/repo'

    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py:1311: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_no_machine_wait_reads_as_none - FileNotFound...
    1 failed, 2 passed, 342 deselected in 58.73s

### Call 84

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    t = p.read_text()
    old = '''    root = _repo(tmp_path / "hand")
        _close(root, "001-by-hand")'''
    new = '''    (tmp_path / "hand").mkdir()
        root = _repo(tmp_path / "hand")
        _close(root, "001-by-hand")'''
    assert old in t
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "no_machine_wait" -p no:randomly 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 344 deselected in 4.15s

### Call 85

Command:
    grep -n "def test_every_lead_cause_field_is_documented" -A25 tests/test_metrics.py; grep -n "wait_slot\|idle_slot" docs/REFERENCE.md docs/*.md plugins/factory/README.md AGENTS.md | head
Exit: 0
Output:
    2144-
    2145-
    2146-# ---------------------------------------------------------------- what ran underneath (170)
    2147-
    2148-
    2149-def _ran(entry: dict, version: str | None, model: str | None = None) -> dict:
    2150-    """An entry as Claude Code writes it: `version` on every entry, `message.model` on an
    2151-    assistant's. The values are made up; the shape is a real transcript's."""
    2152-    if version is not None:
    2153-        entry["version"] = version
    2154-    if model is not None:
    2155-        entry["message"]["model"] = model
    2156-    return entry
    2157-
    2158-
    2159-def test_runtime_is_read_from_each_entrys_version_and_model(tmp_path: Path) -> None:
    docs/REFERENCE.md:2106:`wait_slot` (the hand gate's wait for a slot, its `Waited:` lines) and `wait_rest`, the minutes
    docs/REFERENCE.md:2120:one that made it ready), `idle_slot` (their `Waited:` lines) and `idle_rest`, the minutes the
    docs/REFERENCE.md:2106:`wait_slot` (the hand gate's wait for a slot, its `Waited:` lines) and `wait_rest`, the minutes
    docs/REFERENCE.md:2120:one that made it ready), `idle_slot` (their `Waited:` lines) and `idle_rest`, the minutes the

### Call 86

Command:
    sed -n 2095,2130p docs/REFERENCE.md; grep -n "gate queue\|Gate queue\|gate_queue" docs/REFERENCE.md | head; grep -n "ticket\|machine\]\|slot" plugins/factory/README.md | head -30
Exit: 0
Output:
    304:  the slot that session holds, always finds room. A full pool never fails a step: it waits its turn,
    305:  printing `NNN-slug: waiting for 7 gate slots (9 of 10 in use)` (an agent names its own room first:
    306:  `waiting for an agent slot (4 of the 4 slots agents may hold in use; 4 of 10 in the pool)`), and
    309:  once it holds its slots. A step waits at most `SLOT_WAIT` (an hour): past it, a build round's gate
    310:  records no attempt and parks the change on `gate slot` (below), and a landing's gate stops the
    311:  train; a `check` exits 1, an agent reports a problem naming the machine's slots, and a `precheck`
    317:  its slots, printing `NNN-slug: waiting for memory (the machine reports memory pressure)` once, on
    321:- **The gate queue.** Freed slots go to the waiting step first in line, never to whichever poller
    323:  ticket beside the slot locks in the git common dir, naming its kind and the slots it waits for,
    326:  gate, a `check`, a `precheck`, an agent, a hand gate). Each step ahead claims the free slots it
    332:  a step already running, a step gone (its ticket's lock free) is skipped and cleared, and memory
    333:  pressure holds the head of the line as it holds any step; a step behind the head that finds a slot
    334:  of its own free reads memory too, and waits on memory, not on a slot, while the machine reports
    336:  level changes: `NNN-slug: place 2 in line for an agent slot (normal; 1 open changes wait on it;
    763:                                           # still read, a top-level key, kept above [machine]
    764:[machine]                                  # the machine's budget, read from the base branch
    765:# slots = 10                               # the pool every heavy step takes its weight from:
    767:                                           # cores * weight / slots in SDLC_CPUS
    836:`mode`, `gate_jobs`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[land]`, `[autopilot]` and
    1007:`[machine] slots` (`machine_slots()`), OS locks on `sdlc-factory-gate-<k>.lock` in the git common

### Call 87

Command:
    sed -n 321,345p plugins/factory/README.md; sed -n 1000,1040p docs/REFERENCE.md; grep -n "the board\b.*band\|autopilot band\|gate-queue strip\|queue strip" docs/REFERENCE.md | head
Exit: 0
Output:
    the hand gate takes a gate's weight from the factory's pool of machine slots (`[machine] slots`
    and `gate_jobs`, read from the base branch's `.sdlc/factory.toml`, *The machine's share*), as the
    factory's own gate does. A hand gate that finds too few slots free prints `NNN-slug: waiting for 7
    gate slots (9 of 10 in use), up to 30 minutes`, and its wait is not in its `Seconds:`; when its
    weight doesn't come free in 30 minutes it refuses with `no 7 gate slots came free in 30 minutes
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
    whole line under `Gate queue`, each step's kind and weight with it, while any step waits (`plugins/factory/README.md`, *The gate queue*).

    A change may keep its **acceptance checks** in `.sdlc/work/NNN-slug/checks.md`: proof that only a
    deliberate revert could break, which the suite shouldn't carry forever. Each `## ` section is one
    check holding one `sh` block, which passes when it exits 0 within 300 seconds and leaves the

### Call 88

Command:
    grep -n "strip\|parked on" docs/REFERENCE.md | head; grep -n "gate_queue()\|status\` and the board\|reads the queue's tickets" AGENTS.md
Exit: 0
Output:
    813:factory run parked on a host resource (`runs/parked.md`, the factory's `[park]`, above) stays under
    814:Building with a `⏸ parked on
    314:to read, and reads the queue's tickets and the person's urgent marks, for the hand gate, `status`
    315:and the board (`gate_queue()`), and, at ship's yes alone, ticks a run's open defaults in

### Call 89

Command:
    sed -n 800,830p docs/REFERENCE.md; grep -n "Gate queue\|gate queue" docs/REFERENCE.md | head
Exit: 0
Output:
    Building with a `⏸ parked on
    <resource>, held by <holder>;` line and, under it, its next retry and its deadline.

    `status` groups the open changes by the board's columns (below), in its order, by the same rule
    (`column()` in `sdlc.py`, which the board calls): `■ Planned`, `■ Designing`, `■ Building`, `■
    Ready` and `■ Landing`, each with its count, and one with nothing under it printed alone. `Landing`
    lists each shipped or dropped change waiting on close, a stopped rebase's included, on a `→
    /sdlc:close NNN` line, and a factory landing in flight on its change's line.

    `status` ends with `■ Needs you`, the board's sixth column: each change waiting on the person, its
    line, and under it a `needs you:` line saying what it waits for, or `nothing` when none is. The
    texts are the board's (below), read by the same rules: `fix:` and
    each problem, at any stage; at `build`, a stop's way on in plain words (`stopped: fix its cause and
    rerun`, `stopped: rerun to ask an agent again` for a mend whose reply still has to be read,
    `stopped: rerun to ask an agent afresh` once that mend is used, the rerun whose yes starts one
    fresh paid session of the role, `stopped: ship it by hand` once that is used too, `stopped:
    review an agent's commit`, or `stopped:
    333:reads again every 5 seconds. A step behind the head of the gate queue that finds a slot of its own
    1032:no slot, reads no memory and is told every core. With it, the hand gate waits its turn in the factory's gate queue as a
    1036:whole line under `Gate queue`, each step's kind and weight with it, while any step waits (`plugins/factory/README.md`, *The gate queue*).

### Call 90

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text()
    reps = [
    ('''`sdlc-factory-trains.jsonl`), `wait_gate` (the hand gate running, its `Seconds:` lines),
    `wait_slot` (the hand gate's wait for a slot, its `Waited:` lines) and `wait_rest`, the minutes
    the others leave, so the six add up to `ready_wait`.''',
    '''`sdlc-factory-trains.jsonl`), `wait_pool` and `wait_memory` (a factory step waiting for the
    machine's slots, or for memory, from its `runs/machine-waits.jsonl`), `wait_gate` (the hand gate
    running, its `Seconds:` lines), `wait_slot` (the hand gate's wait for a slot, its `Waited:` lines)
    and `wait_rest`, the minutes the others leave, so they add up to `ready_wait`.'''),
    ('''later, so its share is taken only over the lines that carry it, with its own count.''',
    '''later, and `wait_pool` and `wait_memory` later still, so each of their shares is taken only over
    the lines that carry it, with its own count.'''),
    ('''`idle_asked` (a question naming the change, while it waited for your answer), `idle_gate` (the
    round gates running, the `Seconds:` lines of `build/round-<N>.gate.md` for the rounds up to the
    one that made it ready), `idle_slot` (their `Waited:` lines) and `idle_rest`, the minutes the
    others leave, so the five add up to `idle`.''',
    '''`idle_asked` (a question naming the change, while it waited for your answer), `idle_pool` and
    `idle_memory` (a step waiting for the machine's slots, or for memory, from the branch's
    `runs/machine-waits.jsonl`), `idle_gate` (the round gates running, the `Seconds:` lines of
    `build/round-<N>.gate.md` for the rounds up to the one that made it ready), `idle_slot` (their
    `Waited:` lines, for a change whose branch has no `runs/machine-waits.jsonl`: with it, those waits
    are the rows', so none counts twice) and `idle_rest`, the minutes the others leave, so they add up
    to `idle`.'''),
    ('''`Sdlc-Coverage` gains `idle_split=failed`. The retrospective gives each cause's share of `idle`
    over the changes whose line carries all five (`process.lead.idle_causes`), and the report names
    them after the ready wait's.''',
    '''`Sdlc-Coverage` gains `idle_split=failed`. The retrospective gives each cause's share of `idle`
    over the changes whose line carries the five every idle split has had (`process.lead.idle_causes`),
    `idle_pool`'s and `idle_memory`'s over the lines that carry them, and the report names them after
    the ready wait's. A row of `runs/machine-waits.jsonl` holds the seconds its step waited under each
    cause, not when: close lays its span out as the slots' wait first, then memory's, in proportion.
    The retrospective's pipeline also reads those rows as recorded (`pipeline.machine`): each step's
    waits and the spread of their seconds, the seconds by cause, whether the slots or memory dominate,
    and the seconds per factory change, the evidence for sizing `[machine] slots`.'''),
    ('''A
    factory run parked on a host resource (`runs/parked.md`, the factory's `[park]`, above) stays under
    Building with a `⏸ parked on
    <resource>, held by <holder>;` line and, under it, its next retry and its deadline.''',
    '''A
    factory run parked on a host resource (`runs/parked.md`, the factory's `[park]`, above) stays under
    Building with a `⏸ parked on
    <resource>, held by <holder>;` line and, under it, its next retry and its deadline. A gate parked
    because its own wait for the machine ran out says so apart, `⏸ waited past the limit for the
    machine: slots;` (or `memory;`), the same on the board's card.'''),
    ('''whole line under `Gate queue`, each step's kind and weight with it, while any step waits (`plugins/factory/README.md`, *The gate queue*).''',
    '''whole line under `Gate queue`, each step's kind and weight with it, and why it waits (`slots
    full`, `memory pressure`, or `cause unknown` for a step that doesn't say, a hand gate's), while
    any step waits (`plugins/factory/README.md`, *The gate queue*). The board shows the same line as a
    strip above its columns, headed by the pool in use: `8 of 10 slots in use (gate 7, agent 1) ·
    memory: no pressure at <time>`, from the holds the factory's running steps keep and the memory
    reading the last wait decided on. A card whose change has a step in the line says `waiting for
    the machine: place 2 · agent · 3m · slots full`. The board and `status` only read the queue, the
    holds and the reading: they make, take or remove none (a hand gate holds slots without a hold, so
    the strip's count leaves it out).'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:70]
        t = t.replace(a, b)
    p.write_text(t)

    p = Path("plugins/factory/README.md")
    t = p.read_text()
    old = '''  waited 40s)`. `sdlc.py status` lists the line under `Gate queue`, each step's kind and weight with
      it, and the board shows it as a strip.'''
    new = '''  waited 40s)`. A waiting step writes why into its ticket each time the reason changes: `slots`
      while the slots it needs aren't free, `memory` while they are but the machine reports pressure.
      `sdlc.py status` lists the line under `Gate queue`, each step's kind, weight and cause with it,
      and the board shows it as a strip, and on each waiting change's card.
      Once a step holds its slots it keeps a hold beside them (`sdlc-factory-gate-hold-<token>.json`
      and its lock, held as a ticket's is) until it ends, and each memory reading is kept in
      `sdlc-factory-machine-reading.json`, both in the git common dir: the board's strip shows from
      them how many of the pool's slots are in use, by kind of step, and the last reading. Only the
      factory removes a dead hold. A step with a change folder that waited (a gate, a `check`, a
      `precheck`, an `accept`, an agent session) adds a row to the change's
      `runs/machine-waits.jsonl`: its step and kind, when it began and ended, its seconds waiting for
      slots (`pool`) and for memory (`memory`), and whether it took its slots (`took`, `false` for a
      wait that ran out). Close reads the rows into `Sdlc-Lead`'s `wait_pool`, `wait_memory`,
      `idle_pool` and `idle_memory`, and the retrospective reports them by step and by cause. None of
      this changes when a step starts: a record that can't be written is left unwritten.'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)

    p = Path("AGENTS.md")
    t = p.read_text()
    old = '''to read, and reads the queue's tickets and the person's urgent marks, for the hand gate, `status`
    and the board (`gate_queue()`), and,'''
    new = '''to read, and reads the queue's tickets and the person's urgent marks, for the hand gate, `status`
    and the board (`gate_queue()`), and the holds of the steps holding slots and the last memory
    reading (`HOLD_NAME`, `MACHINE_READING`), for the board's strip (`machine_use()`, 359), never
    removing one, and,'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)

    p = Path("scripts/metrics.py")
    t = p.read_text()
    reps = [
    ('''A factory change with a ready mark and events also splits `ready_wait` by cause (308,
    `READY_CAUSES`), as six fields right after it: `wait_checks` (its acceptance checks run before
    ready, `factory.py precheck`), `wait_asked` (a dialog naming the change), `wait_train` (a train
    under way), `wait_gate` (the hand gate running, its `Seconds:`, from 343), `wait_slot` (the hand
    gate's slot wait) and `wait_rest`, the minutes the others leave, so they add up to `ready_wait`.''',
    '''A factory change with a ready mark and events also splits `ready_wait` by cause (308,
    `READY_CAUSES`), as fields right after it: `wait_checks` (its acceptance checks run before
    ready, `factory.py precheck`), `wait_asked` (a dialog naming the change), `wait_train` (a train
    under way), `wait_pool` and `wait_memory` (a factory step waiting for the machine's slots, or for
    memory, from its `runs/machine-waits.jsonl`, from 359), `wait_gate` (the hand gate running, its
    `Seconds:`, from 343), `wait_slot` (the hand gate's slot wait) and `wait_rest`, the minutes the
    others leave, so they add up to `ready_wait`.'''),
    ('''from before 343 carries the five but `wait_gate`, and is still split; `gate`'s share is read only
    from the lines that carry it.''',
    '''from before 343 carries the five but `wait_gate`, and one from before 359 none of `wait_pool` and
    `wait_memory`, and each is still split; a later cause's share is read only from the lines that
    carry it.'''),
    ('''by cause (343, `IDLE_CAUSES`), as five fields right after `idle=`: `idle_decide` (a `decided`,
    `direct` or `reask` run waiting on its answer, from the latest earlier run's end to its start),
    `idle_asked` (a dialog naming the change), `idle_gate` (the round gates' `Seconds:` up to the
    round that made it ready), `idle_slot` (their `Waited:`) and `idle_rest`, the minutes the others
    leave, so the five add up to `idle`. Close writes all five or none; a `Close` commit without them
    is unsplit, never an idle of 0.''',
    '''by cause (343, `IDLE_CAUSES`), as fields right after `idle=`: `idle_decide` (a `decided`,
    `direct` or `reask` run waiting on its answer, from the latest earlier run's end to its start),
    `idle_asked` (a dialog naming the change), `idle_pool` and `idle_memory` (a step waiting for the
    machine, from 359), `idle_gate` (the round gates' `Seconds:` up to the round that made it ready),
    `idle_slot` (their `Waited:`, only while the branch has no `runs/machine-waits.jsonl`, whose rows
    hold those waits) and `idle_rest`, the minutes the others leave, so they add up to `idle`. Close
    writes all of them or none; a `Close` commit without them is unsplit, never an idle of 0, and one
    from before 359 carries the five but `idle_pool` and `idle_memory`.'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:70]
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py -k documented -p no:randomly 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 222 deselected in 1.26s

### Call 91

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/metrics.py")
    t = p.read_text()
    old = '''    `idle_split()`'s `idle` and an `idle` part, its five `idle_<cause>` fields follow `idle=`
        (343); with `ready_split()`'s `split` and a `ready_wait`, its six `wait_<cause>` fields follow
        `ready_wait=`.'''
    new = '''    `idle_split()`'s `idle` and an `idle` part, its `idle_<cause>` fields follow `idle=` (343,
        359); with `ready_split()`'s `split` and a `ready_wait`, its `wait_<cause>` fields follow
        `ready_wait=`.'''
    assert old in t, "doc"
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
Exit: 1
Output:
    2089 |     got = metrics.idle_split(first, ready, intervals, both, 0, 0)
    2090 |     assert got == {"decide": 1800, "asked": 0, "pool": 0, "memory": 0, "gate": 0, "slot": 0, "rest": 600}
         |                                                                                                     ^^^^^
    2091 |     # Idle of 0: five zeros that add up to it.
    2092 |     full = [(_t(0), _t(100))]
         |

    E501 Line too long (108 > 100)
        --> tests/test_metrics.py:2128:101
         |
    2126 |     read = metrics.parse_trailers(short)["lead"]
    2127 |     assert sum(read.get(f"idle_{c}", 0) for c in metrics.IDLE_CAUSES) == read["idle"] == 2, short
    2128 |     assert [read[f"idle_{c}"] for c in metrics.IDLE_CAUSES if f"idle_{c}" in read] == [1, 0, 1, 0, 0], short
         |                                                                                                     ^^^^^^^^
    2129 |     # No `idle` part, no idle fields.
    2130 |     assert "idle_" not in metrics.lead_trailer({"lead": 600}, "runs", None, idle)
         |

    Found 20 errors.
    3 unsafe fixes available with `--fix --unsafe-fixes`.

### Call 92

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py scripts tests/test_metrics.py tests/test_board.py tests/test_machine.py tests/test_gate_queue.py tests/test_retro.py tests/test_modules.py tests/test_board_browser.py && uv run --group dev ruff check scripts plugins tests --output-format concise
Exit: 1
Output:
    8 files reformatted, 13 files left unchanged
    plugins/factory/scripts/factory.py:5073:5: SIM105 Use `contextlib.suppress(OSError)` instead of `try`-`except`-`pass`
    plugins/factory/scripts/factory.py:5113:5: SIM105 Use `contextlib.suppress(OSError)` instead of `try`-`except`-`pass`
    plugins/factory/scripts/factory.py:8731:101: E501 Line too long (137 > 100)
    scripts/board.py:182:101: E501 Line too long (106 > 100)
    scripts/metrics.py:164:101: E501 Line too long (134 > 100)
    scripts/sdlc.py:3875:5: SIM105 Use `contextlib.suppress(OSError, UnicodeDecodeError)` instead of `try`-`except`-`pass`
    tests/test_board.py:4575:101: E501 Line too long (101 > 100)
    tests/test_machine.py:1070:101: E501 Line too long (101 > 100)
    tests/test_metrics.py:2016:101: E501 Line too long (115 > 100)
    tests/test_metrics.py:2020:101: E501 Line too long (109 > 100)
    tests/test_metrics.py:2040:101: E501 Line too long (109 > 100)
    Found 11 errors.
    3 unsafe fixes available with `--fix --unsafe-fixes`.

### Call 93

Command:
    grep -n "^from contextlib" plugins/factory/scripts/factory.py scripts/sdlc.py; sed -n 8728,8733p plugins/factory/scripts/factory.py; sed -n 160,166p scripts/metrics.py; sed -n 4573,4577p tests/test_board.py; sed -n 1068,1072p tests/test_machine.py; sed -n 2014,2022p tests/test_metrics.py; sed -n 2038,2042p tests/test_metrics.py
Exit: 0
Output:
            factory._note_cause(common, tickets[0][0], "memory")
        [row] = _rows(folder)
        assert row["step"] == WAIT_STEPS[kind] and row["took"] is True, row
        assert row["kind"] == ("agent" if kind == "agent" else "accept" if kind in ("accept", "precheck")
                               else "gate")  # fmt: skip
        assert row["pool"] >= 0.5 and row["memory"] == 0, row
        assert metrics.READY_CAUSES == ("checks", "asked", "train", "pool", "memory", "gate", "slot",
                                        "rest")  # fmt: skip
        assert got == {"checks": 1200, "asked": 600, "train": 1200, "pool": 0, "memory": 0, "gate": 1200, "slot": 1800,
                       "rest": 0}  # fmt: skip
        assert sum(got.values()) == 6000
        small = metrics.ready_split(_t(0), _t(100), {"asked": [(_t(10), _t(20))]}, 300, 120)
        assert small == {"checks": 0, "asked": 600, "train": 0, "pool": 0, "memory": 0, "gate": 120, "slot": 300,
                         "rest": 4980}  # fmt: skip
        # The gate alone larger than what is left: capped, and the slot gets nothing.
        timed = {"checks": [(_t(10), _t(30))], "asked": [(_t(20), _t(40))], "train": [(_t(0), _t(50))]}
        got = metrics.ready_split(_t(0), _t(100), timed, 0)
        assert got == {"checks": 1200, "asked": 600, "train": 1200, "pool": 0, "memory": 0, "gate": 0, "slot": 0,
                       "rest": 3000}  # fmt: skip
        assert metrics.ready_split(_t(0), _t(0), {}, 60, 60) == dict.fromkeys(metrics.READY_CAUSES, 0)

### Call 94

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(f, pairs):
        p = Path(f); t = p.read_text()
        for a, b in pairs:
            assert t.count(a) == 1, (f, a[:60])
            t = t.replace(a, b)
        p.write_text(t)

    rep("plugins/factory/scripts/factory.py", [
    ('''    try:
            _record_write(where / MACHINE_READING, json.dumps({"pressure": pressure, "at": _utc_now()}))
        except OSError:
            pass
        return short''',
    '''    with suppress(OSError):
            _record_write(where / MACHINE_READING, json.dumps({"pressure": pressure, "at": _utc_now()}))
        return short'''),
    ('''    try:
            _record_write(record / MACHINE_WAITS, json.dumps(row) + "\\n", append=True)
        except OSError:
            pass''',
    '''    with suppress(OSError):
            _record_write(record / MACHINE_WAITS, json.dumps(row) + "\\n", append=True)'''),
    ('''# session's id, its session's wait for the machine, 359): staged by `--continue`, so they go into the rebased commit and the rebase never
    # refuses on them.''',
    '''# session's id, its session's wait for the machine, 359): staged by `--continue`, so they go into
    # the rebased commit and the rebase never refuses on them.'''),
    ])
    rep("scripts/sdlc.py", [
    ('''    try:
            out["reading"] = records.read_reading(
                (where / records.MACHINE_READING).read_text(encoding="utf-8")
            )
        except (OSError, UnicodeDecodeError):
            pass
        return out''',
    '''    with suppress(OSError, UnicodeDecodeError):
            out["reading"] = records.read_reading(
                (where / records.MACHINE_READING).read_text(encoding="utf-8")
            )
        return out'''),
    ])
    rep("scripts/board.py", [
    ('''                card["machine_wait"] = {"place": place, "kind": ticket["kind"],
                                            "waited": ticket["waited"], "cause": ticket["cause"]}  # fmt: skip''',
    '''                card["machine_wait"] = {
                        "place": place, "kind": ticket["kind"], "waited": ticket["waited"],
                        "cause": ticket["cause"],
                    }  # fmt: skip'''),
    ])
    rep("scripts/metrics.py", [
    ('''writes all of them or none; a `Close` commit without them is unsplit, never an idle of 0, and one
    from before 359 carries the five but `idle_pool` and `idle_memory`. When reading the records for it fails, the line is written without
    them and `Sdlc-Coverage` gains `idle_split=failed`.''',
    '''writes all of them or none; a `Close` commit without them is unsplit, never an idle of 0, and one
    from before 359 carries the five but `idle_pool` and `idle_memory`. When reading the records for
    it fails, the line is written without them and `Sdlc-Coverage` gains `idle_split=failed`.'''),
    ])
    rep("tests/test_board.py", [
    ('''    tickets = [factory._take_ticket(common, "003-draft-export", "land", 0, "gate", 3),
                   factory._take_ticket(common, "001-reopen-drafts", "normal", 0, "agent", 1),
                   factory._take_ticket(common, "099-not-on-board", "normal", 0, "gate", 1)]  # fmt: skip''',
    '''    tickets = [
            factory._take_ticket(common, "003-draft-export", "land", 0, "gate", 3),
            factory._take_ticket(common, "001-reopen-drafts", "normal", 0, "agent", 1),
            factory._take_ticket(common, "099-not-on-board", "normal", 0, "gate", 1),
        ]'''),
    ])
    rep("tests/test_machine.py", [
    ('''    assert row["kind"] == ("agent" if kind == "agent" else "accept" if kind in ("accept", "precheck")
                               else "gate")  # fmt: skip''',
    '''    kinds = {"agent": "agent", "accept": "accept", "precheck": "accept"}
        assert row["kind"] == kinds.get(kind, "gate"), row'''),
    ])
    rep("tests/test_metrics.py", [
    ('''    assert got == {"checks": 1200, "asked": 600, "train": 1200, "pool": 0, "memory": 0, "gate": 1200, "slot": 1800,
                       "rest": 0}  # fmt: skip''',
    '''    assert got == {"checks": 1200, "asked": 600, "train": 1200, "pool": 0, "memory": 0,
                       "gate": 1200, "slot": 1800, "rest": 0}  # fmt: skip'''),
    ('''    assert small == {"checks": 0, "asked": 600, "train": 0, "pool": 0, "memory": 0, "gate": 120, "slot": 300,
                         "rest": 4980}  # fmt: skip''',
    '''    assert small == {"checks": 0, "asked": 600, "train": 0, "pool": 0, "memory": 0, "gate": 120,
                         "slot": 300, "rest": 4980}  # fmt: skip'''),
    ('''    assert got == {"checks": 1200, "asked": 600, "train": 1200, "pool": 0, "memory": 0, "gate": 0, "slot": 0,
                       "rest": 3000}  # fmt: skip''',
    '''    assert got == {"checks": 1200, "asked": 600, "train": 1200, "pool": 0, "memory": 0, "gate": 0,
                       "slot": 0, "rest": 3000}  # fmt: skip'''),
    ])
    EOF
    uv run --group dev ruff format scripts plugins tests && uv run --group dev ruff check scripts plugins tests --output-format concise
Exit: 1
Output:
    211 files left unchanged
    scripts/metrics.py:165:101: E501 Line too long (134 > 100)
    Found 1 error.

### Call 95

Command:
    sed -n 155,170p scripts/metrics.py
Exit: 0
Output:
    A factory change whose marks are its run files (`source=runs`), with events, also splits `idle`
    by cause (343, `IDLE_CAUSES`), as fields right after `idle=`: `idle_decide` (a `decided`,
    `direct` or `reask` run waiting on its answer, from the latest earlier run's end to its start),
    `idle_asked` (a dialog naming the change), `idle_pool` and `idle_memory` (a step waiting for the
    machine, from 359), `idle_gate` (the round gates' `Seconds:` up to the round that made it ready),
    `idle_slot` (their `Waited:`, only while the branch has no `runs/machine-waits.jsonl`, whose rows
    hold those waits) and `idle_rest`, the minutes the others leave, so they add up to `idle`. Close
    writes all of them or none; a `Close` commit without them is unsplit, never an idle of 0, and one
    from before 359 carries the five but `idle_pool` and `idle_memory`. When reading the records for
    it fails, the line is written without them and `Sdlc-Coverage` gains `idle_split=failed`. Rounded cumulatively, each field the minutes
    its running total adds. `LEAD_PARTS` never holds a cause field, so the shares count `idle` and
    `ready_wait` once.

    What a change ran on, on a line of its own:

### Call 96

Command:
    sed -n 140,154p scripts/metrics.py; git diff scripts/metrics.py | head -60
Exit: 0
Output:
    +from before 359 carries the five but `idle_pool` and `idle_memory`. When reading the records for
    +it fails, the line is written without them and `Sdlc-Coverage` gains `idle_split=failed`. Rounded cumulatively, each field the minutes
     its running total adds. `LEAD_PARTS` never holds a cause field, so the shares count `idle` and
     `ready_wait` once.

    @@ -1778,10 +1783,13 @@ def lead_time(
         return out


    -# What a ready change waits on (308, 343), in the order an instant two of the timed ones hold is
    -# given: its acceptance checks run before ready, the person asked, a train under way; then the
    -# hand gate running and its slot wait (untimed); and the rest.
    -READY_CAUSES = ("checks", "asked", "train", "gate", "slot", "rest")
    +# What a ready change waits on (308, 343, 359), in the order an instant two of the timed ones hold
    +# is given: its acceptance checks run before ready, the person asked, a train under way, a step
    +# waiting for the machine's slots (`pool`) and for memory (`memory`); then the hand gate running
    +# and its slot wait (untimed); and the rest. The machine's two come after the causes before them,
    +# so those keep every instant they claimed before 359.
    +READY_CAUSES = ("checks", "asked", "train", "pool", "memory", "gate", "slot", "rest")
    +READY_TIMED = ("checks", "asked", "train", "pool", "memory")

### Call 97

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/metrics.py"); t = p.read_text()
    a = '''others leave, so they add up to `ready_wait`.
    Close writes all of them or none: a `Close` commit without them is unsplit, never a wait of 0. One
    from before 343 carries the five but `wait_gate`, and one from before 359 none of `wait_pool` and
    `wait_memory`, and each is still split; a later cause's share is read only from the lines that
    carry it.'''
    b = '''others leave, so they add up to `ready_wait`. Close writes all of them or none: a `Close` commit
    without them is unsplit, never a wait of 0. One from before 343 carries the five but `wait_gate`,
    and one from before 359 none of `wait_pool` and `wait_memory`, and each is still split; a later
    cause's share is read only from the lines that carry it.'''
    assert a in t; t = t.replace(a, b)
    a = '''from before 359 carries the five but `idle_pool` and `idle_memory`. When reading the records for
    it fails, the line is written without them and `Sdlc-Coverage` gains `idle_split=failed`. Rounded cumulatively, each field the minutes
    its running total adds.'''
    b = '''from before 359 carries the five but `idle_pool` and `idle_memory`. When reading the records for
    it fails, the line is written without them and `Sdlc-Coverage` gains `idle_split=failed`. Rounded
    cumulatively, each field the minutes its running total adds.'''
    assert a in t; t = t.replace(a, b)
    p.write_text(t)
    EOF
    uv run --group dev ruff check scripts plugins tests --output-format concise && uv run --group dev ruff format --check scripts plugins tests
Exit: 1
Output:
    scripts/metrics.py:165:101: E501 Line too long (131 > 100)
    Found 1 error.

### Call 98

Command:
    sed -n 163,167p scripts/metrics.py | cat -A | cut -c1-160
Exit: 0
Output:
    cat: illegal option -- A
    usage: cat [-belnstuv] [file ...]

### Call 99

Command:
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
Exit: 0
Output:
    All checks passed!
    211 files already formatted

### Call 100

Command:
    grep -ln "wait_slot\|idle_slot\|READY_CAUSES\|IDLE_CAUSES\|wait_rest\|idle_rest\|machine_slots\|read_ticket\|gateQueue\|park_line" tests/*.py
Exit: 0
Output:
    tests/test_archive.py
    tests/test_board.py
    tests/test_factory_gate.py
    tests/test_factory_park.py
    tests/test_gate_queue.py
    tests/test_hand_gate.py
    tests/test_machine.py
    tests/test_metrics.py
    tests/test_modules.py
    tests/test_retro.py
    tests/test_train.py

### Call 101

Command:
    uv run --group dev pytest -q -n 1 tests/test_archive.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_hand_gate.py tests/test_modules.py tests/test_metrics.py tests/test_feature_map.py 2>&1 | tail -8
Exit: 0
Output:
      staged .sdlc/work/001-thing/runs/approver.sessions
      staged .sdlc/work/001-thing/runs/builder.sessions
      staged .sdlc/work/001-thing/runs/costs.jsonl
    =========================== short test summary info ============================
    FAILED tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait
    FAILED tests/test_archive.py::test_close_splits_a_factory_changes_idle - Asse...
    FAILED tests/test_archive.py::test_a_factory_change_from_before_the_times_reads_its_sessions
    3 failed, 776 passed in 392.47s (0:06:32)

### Call 102

Command:
    grep -n "def test_close_splits_a_factory_changes_ready_wait\|def test_close_splits_a_factory_changes_idle\|def test_a_factory_change_from_before_the_times_reads_its_sessions" tests/test_archive.py
Exit: 0
Output:
    2519:def test_close_splits_a_factory_changes_ready_wait(tmp_path, gh, monkeypatch) -> None:
    2601:def test_close_splits_a_factory_changes_idle(tmp_path, gh, monkeypatch) -> None:
    2702:def test_a_factory_change_from_before_the_times_reads_its_sessions(tmp_path, gh, monkeypatch):

### Call 103

Command:
    sed -n 2575,2600p tests/test_archive.py; sed -n 2670,2700p tests/test_archive.py; sed -n 2702,2760p tests/test_archive.py | grep -n "assert\|Sdlc-Lead" 
Exit: 0
Output:
        home = tmp_path / "home"
        monkeypatch.setenv("HOME", str(home))
        monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
        root = _repo(tmp_path)
        name = _lead_shipped(root, monkeypatch, "2026-10-01T08:50Z")
        _transcript(home, root, name, SESSION)
        assert _lead(_measure(root, name)[1]) == {
            "lead": 250, "queued": 10, "agents": 6, "idle": 174, "ready_wait": 60,
            "source": "transcripts",
        }  # fmt: skip

    18:    assert {k: v for k, v in lead.items() if not k.startswith("wait_")} == {
    23:    assert {k: v for k, v in lead.items() if k.startswith("wait_")} == {
    40:    assert code == 0 and not _on_main(root, name), out
    42:    assert "Sdlc-Lead" not in body and "Sdlc-Totals:" in body
    43:    assert sdlc.metrics.parse_trailers(body)["coverage"].endswith(f" {word}")
    54:    assert sdlc.closing.opened_at(intent) > CLOSED_AT, "a time that parses, not a malformed one"
    56:    assert code == 0 and not _on_main(root, name), out
    58:    assert "Sdlc-Lead" not in body and "Sdlc-Totals:" in body and "Sdlc-Happy:" in body
    59:    assert sdlc.metrics.parse_trailers(body)["coverage"].endswith(" lead=bad-opened")

### Call 104

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "splits_a_factory_changes or before_the_times_reads" -p no:randomly 2>&1 | grep -E "^E  " | head -30
Exit: 0
Output:
    E       AssertionError: assert {'wait_checks...pool': 0, ...} == {'wait_checks...gate': 1, ...}
    E
    E         Omitting 6 identical items, use -vv to show
    E         Left contains 2 more items:
    E         {'wait_memory': 0, 'wait_pool': 0}
    E         Use -v to get more diff
    E       AssertionError: assert {'idle_decide...mory': 0, ...} == {'idle_decide...slot': 1, ...}
    E
    E         Omitting 5 identical items, use -vv to show
    E         Left contains 2 more items:
    E         {'idle_memory': 0, 'idle_pool': 0}
    E         Use -v to get more diff
    E       AssertionError: assert {'wait_checks...pool': 0, ...} == {'wait_checks...gate': 0, ...}
    E
    E         Omitting 6 identical items, use -vv to show
    E         Left contains 2 more items:
    E         {'wait_memory': 0, 'wait_pool': 0}
    E         Use -v to get more diff

### Call 105

Command:
    grep -n '"wait_checks"\|"idle_decide"' tests/test_archive.py
Exit: 0
Output:
    2531:        "wait_checks": 5, "wait_asked": 2, "wait_train": 3, "wait_gate": 1, "wait_slot": 4,
    2538:        "idle_decide": 0, "idle_asked": 0, "idle_gate": 0, "idle_slot": 0, "idle_rest": 15,
    2615:        "idle_decide": 5, "idle_asked": 3, "idle_gate": 2, "idle_slot": 1, "idle_rest": 4,
    2620:        "wait_checks": 0, "wait_asked": 2, "wait_train": 0, "wait_gate": 0, "wait_slot": 0,
    2632:        "idle_decide": 5, "idle_asked": 0, "idle_gate": 2, "idle_slot": 1, "idle_rest": 2,
    2725:        "wait_checks": 0, "wait_asked": 0, "wait_train": 0, "wait_gate": 0, "wait_slot": 0,

### Call 106

Command:
    sed -n 2525,2545p tests/test_archive.py; sed -n 2610,2640p tests/test_archive.py; sed -n 2720,2730p tests/test_archive.py
Exit: 0
Output:
            "idle_decide": 5, "idle_asked": 0, "idle_gate": 2, "idle_slot": 1, "idle_rest": 2,
        }, line  # fmt: skip


    def test_no_idle_split_without_run_times_events_or_by_hand(tmp_path, gh, monkeypatch) -> None:
        """343 R5: a change built by hand, a factory change with no events, and one whose marks come
        from transcripts or git write no `idle_*` field; the rest of the line is as before."""
        monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
        monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
            "lead": 250, "queued": 10, "agents": 6, "idle": 9, "ready_wait": 165, "landing": 60,
            "source": "transcripts",
        }  # fmt: skip
        # 308 R3: with events and a ready mark, the wait is split too, all of it the rest here.
        assert {k: v for k, v in lead.items() if k.startswith("wait_")} == {
            "wait_checks": 0, "wait_asked": 0, "wait_train": 0, "wait_gate": 0, "wait_slot": 0,
            "wait_rest": 165,
        }  # fmt: skip


    @pytest.mark.parametrize(

### Call 107

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_archive.py"); t = p.read_text()
    reps = [
    ('''        "wait_checks": 5, "wait_asked": 2, "wait_train": 3, "wait_gate": 1, "wait_slot": 4,
            "wait_rest": 5,
        }  # fmt: skip''',
    '''        "wait_checks": 5, "wait_asked": 2, "wait_train": 3, "wait_gate": 1, "wait_slot": 4,
            "wait_rest": 5,
            # 359 R12: no machine waits on the branch, so the machine's two fields are 0.
            "wait_pool": 0, "wait_memory": 0,
        }  # fmt: skip'''),
    ('''        "idle_decide": 0, "idle_asked": 0, "idle_gate": 0, "idle_slot": 0, "idle_rest": 15,
        }  # fmt: skip''',
    '''        "idle_decide": 0, "idle_asked": 0, "idle_gate": 0, "idle_slot": 0, "idle_rest": 15,
            "idle_pool": 0, "idle_memory": 0,
        }  # fmt: skip'''),
    ('''        "idle_decide": 5, "idle_asked": 3, "idle_gate": 2, "idle_slot": 1, "idle_rest": 4,
        }  # fmt: skip''',
    '''        "idle_decide": 5, "idle_asked": 3, "idle_gate": 2, "idle_slot": 1, "idle_rest": 4,
            "idle_pool": 0, "idle_memory": 0,
        }  # fmt: skip'''),
    ('''        "wait_checks": 0, "wait_asked": 2, "wait_train": 0, "wait_gate": 0, "wait_slot": 0,
            "wait_rest": 18, "source": "runs",
        }  # fmt: skip''',
    '''        "wait_checks": 0, "wait_asked": 2, "wait_train": 0, "wait_gate": 0, "wait_slot": 0,
            "wait_rest": 18, "wait_pool": 0, "wait_memory": 0, "source": "runs",
        }  # fmt: skip'''),
    ('''        "idle_decide": 5, "idle_asked": 0, "idle_gate": 2, "idle_slot": 1, "idle_rest": 2,
        }, line  # fmt: skip''',
    '''        "idle_decide": 5, "idle_asked": 0, "idle_gate": 2, "idle_slot": 1, "idle_rest": 2,
            "idle_pool": 0, "idle_memory": 0,
        }, line  # fmt: skip'''),
    ('''        "wait_checks": 0, "wait_asked": 0, "wait_train": 0, "wait_gate": 0, "wait_slot": 0,
            "wait_rest": 165,
        }  # fmt: skip''',
    '''        "wait_checks": 0, "wait_asked": 0, "wait_train": 0, "wait_gate": 0, "wait_slot": 0,
            "wait_rest": 165, "wait_pool": 0, "wait_memory": 0,
        }  # fmt: skip'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:70]
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_archive.py -k "splits_a_factory_changes or before_the_times_reads or idle_split" -p no:randomly 2>&1 | tail -3
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 184 deselected in 28.52s

### Call 108

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 359 > /tmp/claude-501/check-359.log 2>&1; echo "exit $?"; tail -15 /tmp/claude-501/check-359.log
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: bmyeb77pl). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-359-board-machine-waits/3d4a9487

### Call 109

Command:
    tail -c 600 /tmp/claude-501/check-359.log
Exit: 0
Output:
    359-board-machine-waits: waiting for 6 gate slots (10 of 10 in use)
    359-board-machine-waits: place 2 in line for 6 gate slots (normal; 0 open changes wait on it; waited 0s)
    359-board-machine-waits: place 1 in line for 6 gate slots (normal; 0 open changes wait on it; waited 11s)
    359-board-machine-waits: place 2 in line for 6 gate slots (normal; 0 open changes wait on it; waited 272s)

### Call 110

Command:
    cat >> tests/test_machine.py <<'EOF'


    @pytest.mark.portable
    def test_a_wait_row_written_mid_rebase_is_staged() -> None:
        """359 R10: a resolver's or builder's session during a landing's rebase may add a wait row; it
        is one of the records `resolve --continue` stages, as `LAND_TIMES` is, so the rebase never
        refuses on it."""
        assert factory.MACHINE_WAITS in factory.RESOLVE_RECORDS
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "mid_rebase" -p no:randomly 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 130 deselected in 0.15s

### Call 111

Command:
    tail -c 400 /tmp/claude-501/check-359.log
Exit: 0
Output:
    359-board-machine-waits: waiting for 6 gate slots (10 of 10 in use)
    359-board-machine-waits: place 2 in line for 6 gate slots (normal; 0 open changes wait on it; waited 0s)
    359-board-machine-waits: place 1 in line for 6 gate slots (normal; 0 open changes wait on it; waited 11s)
    359-board-machine-waits: place 2 in line for 6 gate slots (normal; 0 open changes wait on it; waited 272s)

### Call 112

Command:
    tail -c 1500 /tmp/claude-501/check-359.log
Exit: 0
Output:
    359-board-machine-waits: waiting for 6 gate slots (10 of 10 in use)
    359-board-machine-waits: place 2 in line for 6 gate slots (normal; 0 open changes wait on it; waited 0s)
    359-board-machine-waits: place 1 in line for 6 gate slots (normal; 0 open changes wait on it; waited 11s)
    359-board-machine-waits: place 2 in line for 6 gate slots (normal; 0 open changes wait on it; waited 272s)
    359-board-machine-waits: place 1 in line for 6 gate slots (normal; 0 open changes wait on it; waited 699s)

### Call 113

Command:
    uv run --group dev pytest -q -n 1 tests/test_machine.py tests/test_gate_queue.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 41%]
    ........................................................................ [ 82%]
    ..............................                                           [100%]
    174 passed in 69.24s (0:01:09)

### Call 114

Command:
    uv run --group dev pytest -q -n 1 tests/test_metrics.py tests/test_modules.py tests/test_archive.py tests/test_feature_map.py tests/test_hand_gate.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 11%]
    ........................................................................ [ 22%]
    ........................................................................ [ 33%]
    ........................................................................ [ 44%]
    ........................................................................ [ 55%]
    ........................................................................ [ 66%]
    ........................................................................ [ 77%]
    ........................................................................ [ 88%]
    ........................................................................ [ 99%]
    ...                                                                      [100%]
    651 passed in 325.04s (0:05:25)

### Call 115

Command:
    uv run --group dev pytest -q tests/test_board.py tests/test_board_browser.py -k "gate_queue or strip_names or band_shows or reading_the_machine or waits_for_the_machine or machine_lines or park_on_the_machine or parked or render_key or writes_nothing or machine_wait_shows"
Exit: 0
Output:
    ............s                                                            [100%]
    12 passed, 1 skipped, 474 deselected in 14.06s

### Call 116

Command:
    uv run --group dev pytest -q -n 1 tests/test_retro.py -k "machine or cause or split or pipeline"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............................                                          [100%]
    31 passed in 61.67s (0:01:01)

### Call 117

Command:
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
Exit: 0
Output:
    All checks passed!
    211 files already formatted

## Run 2

Session: 3d4a9487-198e-4f37-b8df-6f0eeceea1a7
Task: fix

### Call 1

Command:
    grep -n "FAILED\|Error\|^Verdict\|^Exit\|Scope" .sdlc/work/359-board-machine-waits/build/round-1.gate.md | head -40
Exit: 0
Output:
    5:Verdict: FAIL
    7:Scope: round
    9:Exit: 1
    65:    E       AssertionError: reset it in in_process.RESET, or name why not in EXEMPT
    71:    tests/test_land.py:243: AssertionError
    83:    E       AssertionError: drop the argument:
    92:    tests/test_suite_shape.py:57: AssertionError
    94:    FAILED tests/test_land.py::test_every_module_cache_is_reset_or_named - Assert...
    95:    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses

### Call 2

Command:
    sed -n 50,95p .sdlc/work/359-board-machine-waits/build/round-1.gate.md
Exit: 0
Output:
            def test_no_test_takes_a_fixture_it_never_uses() -> None:
                found = [
                    f"{path.name}: {each}"
                    for path in sorted(TESTS.glob("test_*.py"))
                    for each in unused_fixtures(path.read_text(encoding="utf-8"))
                ]
        >       assert found == [], "drop the argument:\n" + "\n".join(found)
        E       AssertionError: drop the argument:
        E         test_machine.py: test_each_heavy_step_records_its_wait: capfd
        E         test_machine.py: test_a_step_that_never_waited_records_nothing: capfd
        E         test_machine.py: test_an_expired_wait_is_recorded: capfd
        E       assert ['test_machin...orded: capfd'] == []
        E
        E         Left contains 3 more items, first extra item: 'test_machine.py: test_each_heavy_step_records_its_wait: capfd'
        E         Use -v to get more diff

        tests/test_suite_shape.py:57: AssertionError
        =========================== short test summary info ============================
        FAILED tests/test_land.py::test_every_module_cache_is_reset_or_named - Assert...
        FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses

### Call 3

Command:
    grep -n "RESET\|EXEMPT" -A12 tests/in_process.py | head -60
Exit: 0
Output:
    112-    put back in a `finally`, an exception included, which propagates."""
    113-    depth = sdlc.closing._lock_depth()
    114-    if any(depth.values()):
    115-        held = ", ".join(k for k, v in depth.items() if v)
    116-        raise InProcessRefused(f"an in-process call under a held _main_lock() ({held})")
    117-    if step and factory._GIT_MEMO is not None:
    118-        raise InProcessRefused("an in-process step while factory._GIT_MEMO is open")
    119:    for module, name in RESET:
    120-        found = _bound(sdlc, module)
    121-        if found is not None and hasattr(found, name):
    122-            getattr(found, name).clear()
    123-    saved = (list(sys.argv), os.getcwd(), dict(os.environ), sys.stdin, sys.stdout, sys.stderr)
    124-    markers = dict(factory.LOOP_MARKERS)
    125-    held_before = dict(depth)
    126-    out, err = io.StringIO(), io.StringIO()
    127-    _DEPTH[0] += 1
    128-    try:
    129-        sys.argv = list(argv)
    130-        os.chdir(cwd)
    131-        os.environ.clear()

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/in_process.py"); t = p.read_text()
    a = '''    "RETIRED_KEYS": "a constant table no code writes",\n'''
    assert a in t
    t = t.replace(a, a + '''    "_READING": "cleared by `_read_memory()` before each memory reading it keeps",\n''')
    p.write_text(t)
    p = Path("tests/test_machine.py"); t = p.read_text()
    for a, b in [
     ("def test_each_heavy_step_records_its_wait(tmp_path, capfd, monkeypatch, kind)", "def test_each_heavy_step_records_its_wait(tmp_path, monkeypatch, kind)"),
     ("def test_a_step_that_never_waited_records_nothing(tmp_path, capfd, monkeypatch)", "def test_a_step_that_never_waited_records_nothing(tmp_path, monkeypatch)"),
     ("def test_an_expired_wait_is_recorded(tmp_path, capfd, monkeypatch)", "def test_an_expired_wait_is_recorded(tmp_path, monkeypatch)"),
    ]:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    uv run --group dev ruff format tests/test_machine.py tests/in_process.py
Exit: 0
Output:
    2 files left unchanged

### Call 5

Command:
    uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named tests/test_suite_shape.py tests/test_machine.py -k "module_cache or fixture or records_its_wait or never_waited or expired_wait_is"
Exit: 0
Output:
    ..........                                                               [100%]
    10 passed, 126 deselected in 36.00s

### Call 6

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_suite_shape.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 36%]
    ........................................................................ [ 72%]
    .......................................................                  [100%]
    199 passed in 243.18s (0:04:03)

### Call 7

Command:
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
Exit: 0
Output:
    All checks passed!
    211 files already formatted

