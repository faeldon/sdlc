# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 59481219-ccec-4d89-bca2-8f552e28e7c5
Task: build

### Call 1

Command:
    ls .sdlc/work/309-gate-slot-queue && cat .sdlc/work/309-gate-slot-queue/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Ordering by dependents before level.** A landing's tip gate holds back the whole train while the base branch moves. The intent puts landings first.

    ## Verification

    Run without a person:
    - `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict`, all green.
    - `uv run --group dev pytest -q tests/test_gate_queue.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_hand_gate.py tests/test_modules.py`: all pass, and no existing test's expected stderr line had to change (R12).
    - `uv run --group dev pytest -q -m portable`: passes, the new portable tests included (CI's Windows job runs these).

    The person's check: on the next day with several builds and a train, at `gate_jobs = 1`:
    - `sdlc.py status` shows a `Gate queue` with the train's tip gate first.
    - A waiting build gate's stderr says its place.
    - `factory.py urgent <id>` moves a build ahead of other builds but not ahead of the landing.
    - The board's strip matches `status`.
    - At the next retrospective, landing gates' `Waited:` figures should be lower than the 2026-11-22 run's 28 minutes behind builds.

    ?? .sdlc/work/309-gate-slot-queue/
    57d2a31f Update 2026-11-22-26
    cc1d17bc Retire 2026-11-21-7, 2026-12-04-61
    6b28d3ba Close 301-missing-verdict-mends

### Call 2

Command:
    ls -R .sdlc/work/309-gate-slot-queue/runs; F=plugins/factory/scripts/factory.py; wc -l $F scripts/sdlc.py scripts/factory_records.py scripts/board.py; grep -n "gate_slot\|SLOT_WAIT\|SLOT_POLL\|MEMORY_POLL\|def _try_lock\|def _unlock\|SLOT_NAME\|memory_pressure\|class SlotWaitExpired\|class MemoryWaitExpired\|def autopilot_running\|def find_change\|def held\b\|def held(\|def _change_trees\|def names_change\|HELP_ORDER\|def cmd_hold\|GATE_TIMEOUT =" $F
Exit: 0
Output:
    4594:    """`gate_slot()` found a slot free but the machine still short of memory at `SLOT_WAIT`
    4606:        return memory_pressure() is True
    4612:def gate_slot(root: Path, jobs: int, change: str) -> Iterator[tuple[int | None, float]]:
    4616:    `MEMORY_POLL` (237 R8). Each wait says so once, on stderr; the two share one clock of at most
    4617:    `SLOT_WAIT` seconds: past it, `SlotWaitExpired` (`MemoryWaitExpired` when a slot was free but
    4627:            fds.append(os.open(where / SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT, 0o644))
    4638:                if time.monotonic() - start >= SLOT_WAIT:
    4640:                time.sleep(MEMORY_POLL)
    4647:                if time.monotonic() - start >= SLOT_WAIT:
    4649:                time.sleep(SLOT_POLL)
    4682:# `MEMORY_POLL` seconds while a slot is free and the machine reports pressure. Pressure is macOS's
    4687:MEMORY_POLL = 5.0
    4729:def memory_pressure() -> bool | None:
    4803:# first, as a gate record is), on a build round's busy answer or a slot wait past `SLOT_WAIT`, and
    4824:# What a slot wait past `SLOT_WAIT` parks on, with or without `[park] exit` (R12).
    4826:# What a memory wait past `SLOT_WAIT` parks on, which a landing's gate names in its `problem`
    4851:    `busy:` line on stderr (222 R14). A wait for a slot past `SLOT_WAIT` exits 1 (R12)."""
    4865:        with gate_slot(root, cfg["gate_jobs"], folder.name):
    4946:        with gate_slot(root, cfg["gate_jobs"], folder.name) as (slot, waited):
    5114:def cmd_hold(root: Path, ident: str, on: str) -> int:

### Call 3

Command:
    F=plugins/factory/scripts/factory.py; sed -n 370,410p $F; sed -n 4460,4700p $F
Exit: 0
Output:
    # Memory pressure, which a gate waits out before it takes a free slot (237 R6, R8): read every
    # `MEMORY_POLL` seconds while a slot is free and the machine reports pressure. Pressure is macOS's
    # kernel level of 2 (warn) or more, Linux's PSI `some avg10` of `MEMORY_PSI` or more (else, with no
    # PSI, `MemAvailable` under `MEMORY_FREE` of `MemTotal`), Windows' memory load of `MEMORY_LOAD` or
    # more. A reading that is missing or fails is None, which never waits. `sdlc.py`'s hand gate keeps
    # copies, pinned by `tests/test_hand_gate.py`.
    MEMORY_POLL = 5.0
    MEMORY_PSI = 10.0
    MEMORY_FREE = 0.10
    MEMORY_LOAD = 90
    MACOS_PRESSURE = ("sysctl", "-n", "kern.memorystatus_vm_pressure_level")
    # This repo's test suite's own switch (239), never a host's: `tests/conftest.py` sets it to `1` for
    # every test not marked `real_memory`, so a gate a test starts, in its process or a child, never
    # reads the machine's memory. A real gate never has it set.
    NO_MEMORY_READING = "SDLC_NO_MEMORY_READING"


    def pressure_of(system: str, text: str) -> bool | None:
        """Whether `text`, a platform's raw reading, says the machine is short of memory: `system` is
        `darwin` (the `sysctl` level), `linux-psi` (`/proc/pressure/memory`), `linux-meminfo`

### Call 4

Command:
    F=plugins/factory/scripts/factory.py; sed -n 4840,4990p $F; sed -n 5100,5180p $F; sed -n 215,260p $F; sed -n 1705,1800p $F; sed -n 550,570p $F; sed -n 920,960p $F
Exit: 0
Output:
        """The change folder, relative to the checkout: `.sdlc/work`, as `sdlc.py`'s `work_rel()` says,
        kept here because this script never imports that one."""
        return ".sdlc/work"


    def max_runs(cfg: dict) -> int:
        """The most agent runs one build can take, at the full depth: the builder, the approver, and
        each round's reviewers, arbiter, builder resume and the builder's fixes of a red gate. An
        upper bound to show before a person approves the cost, whatever depth the diff turns out to
        need. The docs reviewer is counted in every round, and with `[ui]` complete the UI reviewers
        too, since any round's diff can call them in."""
        ui = len(UI_REVIEWERS) if ui_complete(cfg.get("ui", {})) else 0
        return 2 + cfg["rounds"] * (len(cfg["reviewers"]) + ui + 1 + 2 + GATE_FIXES)


    # The base branch's review lists, read here because the factory's cached copy has no `sdlc.py`.
    SDLC_CONFIG = Path(".sdlc") / "config.toml"


    def _base(root: Path) -> str | None:

### Call 5

Command:
    grep -n "_hand_slot\|SLOT_NAME\|SLOT_POLL\|SLOT_WAIT\|def _try_lock\|def _unlock\|def _short_of_memory\|class .*WaitExpired\|factory_records\b\|def depends_on\|def change_dirs\|def cmd_status\|def _lock_held\|def train_run_held\|def autopilot_band\|def _common_dir\|def git_common" scripts/sdlc.py | head -80
Exit: 0
Output:
    7521:def _load_factory_records():
    7522:    """`scripts/factory_records.py`, the one reader of a factory run's files, by path like
    7524:    their binding, as `sdlc.factory_records`, so a test's stand-in here reaches them too."""
    7526:        "sdlc_factory_records", PLUGIN_DIR / "scripts" / "factory_records.py"
    7533:factory_records = _load_factory_records()
    8968:    if (path / factory_records.DECISION_FILE).exists():
    9050:    "factory.md": lambda parts, path: (path / factory_records.DECISION_FILE).exists(),
    9081:    `decisions`, a factory run's open ledger lines (`factory_records.open_ledger()`, 254),
    9105:        "decisions": factory_records.open_ledger(path),
    9309:    (`factory_records.open_ledger()`), which the script reads itself so the skill can't leave a
    9330:        [d["id"] for d in factory_records.open_ledger(path)["assumed"]], changed,
    9390:    assumed = factory_records.open_ledger(path)["assumed"]
    12167:            factory_records.read_stop(Path(root, rec["dir"])) if rec["stage"] == "build" else None
    12170:        rec["mending"] = factory_records.mending(Path(root, rec["dir"])) if rec["stopped"] else None
    12174:            factory_records.park(Path(root, rec["dir"]), deadline)
    12185:        seen = factory_records.reading(folder) if (folder / "runs").is_dir() else {"problems": []}
    12190:            "land_stop": factory_records.read_land_stop(folder) if rec["stage"] == "test" else None,
    12196:        reading["in_flight"], problem = factory_records.landing(folder, rec["stage"])
    12216:            "land_stop": factory_records.read_land_stop(folder),
    12228:            factory_records.held(Path(root, rec["dir"]))

### Call 6

Command:
    sed -n 3160,3180p scripts/sdlc.py; sed -n 3275,3290p scripts/sdlc.py; sed -n 3415,3500p scripts/sdlc.py; sed -n 3560,3640p scripts/sdlc.py; sed -n 920,945p scripts/sdlc.py; sed -n 1180,1200p scripts/sdlc.py
Exit: 0
Output:
    def depends_on(text: str) -> list[str]:
        """The ids on an intent's `depends_on:` line: `[003, 012]`, `003`, or a block list."""
        return frontmatter_list(text, "depends_on") or []


    def reworks(text: str) -> list[str]:
        """The ids on an intent's `reworks:` line, the earlier changes it fixes, read as
        `depends_on:` is."""
        return frontmatter_list(text, "reworks") or []


    def open_questions(body: str) -> int:
        """Bullets under `## Open questions` that aren't struck through. Closing a question means
        striking it and saying how it went (`- ~~Question?~~ Resolved: ...`), as the intent template
        prompts, so one closed in prose alone still counts: read the number as a ceiling."""
        count, inside = 0, False
        for line in body.splitlines():
            if line.startswith("## "):
                inside = line.startswith("## Open questions")

### Call 7

Command:
    grep -n "def test_\|def _\|^import\|^from\|SLOT_NAME" tests/test_hand_gate.py | head -80; grep -n "slot\|Popen\|def test_" tests/test_factory_gate.py | head -60
Exit: 0
Output:
    747:        assert slot == 0
    748:    assert time.monotonic() - start < 2, "the slot outlived its gate"
    752:# A child that holds slot 0 through `sdlc.py`'s `_hand_slot()`, the hand gate's, until killed.
    759:with sdlc._hand_slot(Path(sys.argv[2]), 1, "009-other", 60) as (slot, waited):
    760:    print(f"held {slot}", flush=True)
    765:def test_a_factory_gate_waits_for_a_hand_gates_slot(tmp_path) -> None:
    766:    """113 R2: a slot `sdlc.py gate` holds is one the factory's gate waits for, and takes once
    773:    child = subprocess.Popen(
    779:        gate = subprocess.Popen(
    784:        assert f"{NAME}: waiting for a gate slot (1 of 1 in use)" in line, line
    792:    assert got["waited"] >= 0.5 and got["slot"] == 0, got
    795:# ---------------------------------------------------- agents' full runs take a slot too (155)
    798:def test_check_runs_the_base_branchs_command_and_exits_with_its_code(tmp_path, capfd) -> None:
    810:def test_check_refuses_and_runs_nothing(tmp_path, capfd, case) -> None:
    829:def test_two_checks_with_one_slot_run_one_after_the_other(tmp_path) -> None:
    831:    for the first's slot and says so."""
    841:        subprocess.Popen([sys.executable, str(FACTORY_PY), "check", ident], cwd=tree,
    853:    waiting = [err for _, err in done if "waiting for a gate slot (1 of 1 in use)" in err]
    858:def test_a_check_waits_for_a_gates_slot(tmp_path) -> None:
    859:    """155 R3: a slot a gate holds is one `check` waits for: gates and checks share the slots."""

### Call 8

Command:
    sed -n 1,50p tests/test_factory_gate.py; sed -n 660,795p tests/test_factory_gate.py; sed -n 20,56p tests/test_hand_gate.py; sed -n 465,600p tests/test_hand_gate.py
Exit: 0
Output:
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
        _on_main(repo, text)
        _write(repo / ".sdlc" / "factory.toml", '[ui]\nserve = "x"\nshoot = "y"\npaths = ["z/"]\n')

### Call 9

Command:
    sed -n 1,80p scripts/factory_records.py; grep -n "AUTOPILOT_STATE\|^def \|^[A-Z_]* = " scripts/factory_records.py | head -120
Exit: 0
Output:
    453:def newest_round(folder: Path) -> int:
    465:def unwrapped(line: str) -> str:
    474:def reasons(lines: list[str]) -> list[dict]:
    493:def reading(folder: Path) -> dict:
    558:def sub_lines(lines: list[str]) -> tuple[list[dict], str | None]:
    572:def open_ledger(folder: Path) -> dict:
    607:def confirmed_defaults(folder: Path) -> set[str]:
    623:def card_reading(folder: Path, problems: list[str]) -> dict:
    691:def accept_verdict(folder: Path) -> str | None:
    701:def reviewed(folder: Path, n: int) -> int:
    713:def read_step(text: str) -> dict | None:
    737:def read_land_step(text: str) -> dict | None:
    761:def read_land_times(text: str) -> list[dict]:
    782:def cost(folder: Path) -> dict | None:
    826:def run_counts(show, listing) -> dict | None:
    886:def autonomy_counts(show, listing) -> dict | None:
    968:def reconsider_section(text: str) -> str | None:
    979:def reconsider_look(text: str) -> str | None:
    992:def spec_counts(show, listing) -> dict | None:
    1058:def resolved_files(text: str) -> list[str]:

### Call 10

Command:
    grep -n "AUTOPILOT\|RECORDS_LEDGER\|RECORDS_LOCK\|^def ledger_line\|^def vouched_in" scripts/factory_records.py; grep -n "def test_every_shared_name\|def test_" tests/test_modules.py | head -40; grep -n "_lock_held\|train_run_held\|def autopilot_band\|AUTOPILOT_RUN_LOCK" scripts/board.py scripts/sdlc.py | head -30
Exit: 0
Output:
    1036:def test_the_seed_reader_is_a_pinned_copy(tmp_path) -> None:
    1080:def test_every_shared_name_is_the_factorys() -> None:
    1099:def test_the_park_records_names_stay_pinned() -> None:
    1136:def test_sub_lines_is_the_factorys(lines) -> None:
    1144:def test_reconsider_section_is_the_factorys(text) -> None:
    1180:def test_both_park_readers_read_a_record_alike(text) -> None:
    1187:def test_park_records_read_back_what_the_factory_writes() -> None:
    1198:def test_both_park_caps_cut_a_record_alike(minutes) -> None:
    1215:def test_both_gate_readers_read_the_command_and_tail_alike(tmp_path, text) -> None:
    1229:def test_land_ask_re_reads_the_factorys_path(tmp_path) -> None:
    1240:def test_spec_sessions_is_the_spec_writers_file() -> None:
    1250:def test_look_seen_is_the_decide_skills_answer() -> None:
    1270:def test_preview_cut_is_a_pinned_copy() -> None:
    scripts/board.py:201:    if train and train_run_held(home):
    scripts/board.py:206:def train_run_held(home: Path) -> bool:
    scripts/board.py:207:    """Whether another process holds the train's run lock now (`_lock_held()`)."""
    scripts/board.py:208:    return _lock_held(home, TRAIN_RUN_LOCK)
    scripts/board.py:216:def _lock_held(home: Path, name: str) -> bool:
    scripts/board.py:255:def autopilot_band(home: Path, now: float) -> dict | None:
    scripts/board.py:267:    if _lock_held(home, records.AUTOPILOT_RUN_LOCK):

### Call 11

Command:
    sed -n 1425,1500p scripts/factory_records.py; sed -n 180,300p scripts/board.py; sed -n 875,1000p tests/test_modules.py; sed -n 1075,1100p tests/test_modules.py
Exit: 0
Output:
        """163 R6: each constant, regex and path the module shares with `factory.py` by name has the
        factory's value, so a copy added later under the factory's name is pinned with no new test."""
        records = _load("factory_records_pins", RECORDS_PY)
        factory = _load("factory_records_theirs", FACTORY_PY)
        shared = {
            name
            for name in set(vars(records)) & set(vars(factory))
            if not name.startswith("__") and _comparable(getattr(records, name))
        }
        assert {"LEDGER_RE", "STOPPED", "LAND_STEPS", "NO_DECISION", "REVIEWERS", "RENAMED",
                "TAIL_RE", "MEND_CAUSES", "MEND_CAUSE_NAMES"} <= shared, shared  # fmt: skip
        assert _shape(re.compile("a")) != _shape(re.compile("a", re.I)), "flags count"
        drift = sorted(
            name for name in shared if _shape(getattr(records, name)) != _shape(getattr(factory, name))
        )
        assert not drift, f"these differ from factory.py's: {drift}"


    def test_the_park_records_names_stay_pinned() -> None:
        """293 R4: the park record's names stay among those `test_every_shared_name_is_the_factorys`

### Call 12

Command:
    grep -n "def cmd_status\|def _status_text\|def print_status\|def render_status\|def status_text\|\"status\"" scripts/sdlc.py | head; grep -n "def state\|state.json\|def _state\|autopilot_band(" scripts/board.py | head
Exit: 0
Output:
    135:    "status", "new", "vet", "ship", "next", "undone", "bugs", "inbox-commit", "intake",
    709:            if i["status"] == "open"
    1607:    return {"id": f"{m.group(1)}-{m.group(2)}", "date": m.group(1), "status": m.group(3),
    1752:    return "building" in idea["status"].lower()
    1757:    return entry["status"].strip().lower() == "nit"
    1762:    return entry["status"].strip().lower() == "bug"
    2873:            elif entry["status"] == "building" and not created:
    2878:            kind = "idea" if entry["status"] == "seed" else entry["status"]
    3020:    return set((_git(checkout, "status", "--porcelain") or "").splitlines())
    4841:        ["git", "-C", str(tree), "status", "--porcelain", "-z", "--untracked-files=all"],
    7:The page (`board.html`, beside this file) polls `/state.json`, which is rebuilt from the change
    28:question. While `/sdlc-factory:autopilot` has run, `autopilot` is its band (`autopilot_band()`):
    36:`/state.json` names its repo by `repo_id`, a hash of the main checkout's path, never the path, so
    44:what the running interpreter lacks) keeps the pair the board had, whole, and `/state.json`'s
    71:# What `/state.json` carries so a second `board` knows the port is already a board's.
    142:def state(root: Path) -> dict:
    160:        "changes": changes, "autopilot": autopilot_band(home, now),
    255:def autopilot_band(home: Path, now: float) -> dict | None:
    992:    if url.path == "/state.json":
    1127:    """The `state.json` whatever holds `port` answers with, or None when it answers nothing a

### Call 13

Command:
    sed -n 1,70p scripts/board.py; sed -n 140,180p scripts/board.py; grep -n "def cmd_status\|def status(" scripts/sdlc.py; grep -n "^def _status\|Train\b\|print(\"\\\\n\|\"Ready to ship\"\|In progress" scripts/sdlc.py | head -30
Exit: 0
Output:
        }  # fmt: skip


    def _mark_waits(changes: list[dict]) -> None:
        """Set `waits_on` on each card (291): what its `depends_on` names among the cards still open
        (`sdlc.waiting_on()`, the rule `status` reads), and a held card's next step from it."""
        alive = [c["change"] for c in changes if c["stage"] != "dropped"]
        for card in changes:
            card["waits_on"] = sdlc.waiting_on(card, alive)
            if card.get("held"):
                card["next"] = next_action(card)


    def register(root: Path, home: Path, cfg: dict) -> dict:
        """The register as `status` ranks it (287): one `next_up()` call on the open changes `status`
        passes it, reshaped and never re-ranked. `count` is its themes' counts summed (every ready or
        waiting idea and bug no open change builds, and every open nit), `groups` its `all`, in order,
        and `next` its first item, or None. A register that won't read is a `problem`, never a 500."""
    3019:def _status_lines(checkout: Path) -> set[str]:
    4836:def _status_entries(tree: Path) -> list[tuple[str, str]]:

### Call 14

Command:
    grep -n '@command("status"\|def cli_status\|"status":\|subparsers.*status\|def _print_status\|def show_status\|def report(' scripts/sdlc.py | head; grep -n "^def .*status" scripts/sdlc.py
Exit: 0
Output:
    1607:    return {"id": f"{m.group(1)}-{m.group(2)}", "date": m.group(1), "status": m.group(3),
    7804:                "status": (m["status"] or "").lower() if struck else "open",
    9936:        items.append({"name": name, "status": status, "detail": detail, "required": required})
    11835:                            "status": "renamed" if st == "R" else "deleted",
    12122:def cli_status(root: Path, home: Path, args) -> int:
    3019:def _status_lines(checkout: Path) -> set[str]:
    4836:def _status_entries(tree: Path) -> list[tuple[str, str]]:
    9859:def attribution_status(root: Path, cfg: dict) -> tuple[str, str, str, dict | None]:
    9879:def permissions_status(root: Path) -> tuple[str, str, str]:
    11962:def print_status(a: dict) -> None:
    12122:def cli_status(root: Path, home: Path, args) -> int:

### Call 15

Command:
    sed -n 11962,12291p scripts/sdlc.py
Exit: 0
Output:
        # Before parsing: the change's own script may take a flag this copy doesn't know.
        if len(sys.argv) > 1 and sys.argv[1] in OWN_SCRIPT_CMDS and (own := _own_script(repo_root())):
            code = _run_own(own, sys.argv[1:])
            if code is not None:
                return code
        args = ap.parse_args()
        root = repo_root()
        # State, the lock and the worktree list belong to the main checkout; change folders are found
        # from here in every checkout (`change_dirs`). `config` reads this checkout's .sdlc/, which a
        # change's branch may be editing.
        home = main_root(root)
        run = COMMANDS[args.cmd].run if args.cmd else cli_status
        try:
            return run(root, home, args)
        except UsageError as e:
            ap.error(str(e))


    if __name__ == "__main__":
        raise SystemExit(main())

### Call 16

Command:
    cat .sdlc/work/309-gate-slot-queue/runs/spec-questions.md | head -60; ls .sdlc/work/309-gate-slot-queue/
Exit: 0
Output:
    Answered from the code:
    - **Where tickets live and how a dead one is told apart.** In the git common dir beside the slot locks. Liveness is a lock on a `.lock` file kept separate from the `.json` content, the same OS-freed lock the slots use, which also works on W
    - **What "held on it" means.** `factory.py hold` writes both the held change's `depends_on:` and its `runs/held.md` (`cmd_hold()`), and dependents counts both without double-counting.
    - **Which gates are `landing`.** Every `gate --land`, with or without `--build`: train tips, bisected prefixes and a landing of one change. A build round's `gate` and the builder's `check` are `normal`.
    - **Must the hand gate join the queue?** Yes. It takes the same slots through `_hand_slot()`, so outside the queue it would jump ahead of everyone.

    Left for you:
    1. **The AGENTS.md policy edit.** The hand gate writing a gate ticket makes it the second file core writes for the factory to read, next to the ledger line. Approve the edit, or choose the alternative: the hand gate defers to every live tic
    2. **`URGENT_AFTER`.** The proposal is 30 minutes (`GATE_TIMEOUT`, half of `SLOT_WAIT`). Shorter brings builds forward sooner; longer protects landings more.
    3. **Does an aged `normal` ticket rank as `urgent`, as the intent says, or above `land`?** As the intent says, a long train can still hold builds back until it ends. Ranking it above `land` lets builds through but slows a landing that is un
    4. **The hand gate's level.** `normal` as drafted, with the person able to mark its change urgent. Or `urgent` by default, since a person is waiting at the terminal.
    5. **Guarding `urgent` from agents.** The file is outside every tree, but a builder with Bash could still run `factory.py urgent`. Adding a marker that agent sessions carry and `urgent` refuses would need a new env name in `child_env()`. Th
    intent.md
    plan.md
    runs
    spec.md

### Call 17

Command:
    grep -n "os.replace\|def _atomic\|def write_atomic\|mkstemp" plugins/factory/scripts/factory.py | head; grep -n "def main\b\|def main(" -A40 plugins/factory/scripts/factory.py | grep -n "change_root\|root =" ; grep -n "SLOT_FILES" tests/*.py; grep -n "NO_MEMORY_READING" tests/conftest.py; ls tests | grep -i board; grep -n "def _change\b\|def _change(" -A30 tests/factory_helpers.py | head -50
Exit: 0
Output:
    68-        (root / ".sdlc").mkdir()
    69-        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    70-    _git(root, "init", "-q", "-b", "main")
    71-    _git(root, "add", "-A")
    72-    _git(root, "commit", "-q", "-m", "init")
    73-    _git(root, "checkout", "-q", "-b", branch)
    74-    folder = root / ".sdlc" / "work" / NAME
    75-    folder.mkdir(parents=True)
    76-    (folder / "intent.md").write_text(INTENT.format(tier=tier, stage=stage), encoding="utf-8")
    77-    for artifact in ("spec.md", "plan.md"):
    78-        (folder / artifact).write_text(f"# 008 — {artifact}\n\nWritten.\n", encoding="utf-8")
    79-    return root
    80-
    81-
    82-def _run(capsys, fn, *args) -> tuple[int, dict]:
    83-    code = fn(*args)
    84-    return code, json.loads(capsys.readouterr().out)
    85-
    86-
    87-def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:

### Call 18

Command:
    grep -rn "cmd_gate(.*land=True\|\"gate\", \"--land\"\|gate_slot\" *," tests/*.py | head; grep -rn "monkeypatch.setattr(factory, \"gate_slot\"" tests | head -5; sed -n 9490,9512p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def main() -> int:
        _utf8_streams()
        take_markers()
        ap = _parser("The sdlc-factory layer's mechanism.", True)
        args = ap.parse_args()
        root = repo_root()
        # A command about one change runs in its checkout; `seed`'s ids (a list) name register
        # entries, never a change, so they leave `root` as it is.
        if isinstance(ident := getattr(args, "id", None), str) and ident:
            root = change_root(root, ident)
        try:
            return COMMANDS[args.cmd].run(root, args)
        except UsageError as e:
            ap.error(str(e))


    if __name__ == "__main__":
        sys.exit(main())

### Call 19

Command:
    grep -rn "land=True" tests/*.py | head; grep -rn "cmd_gate" tests/test_train.py tests/test_land*.py 2>/dev/null | head
Exit: 0
Output:
    tests/test_train.py:3564:    code, out = _run(capsys, factory.cmd_gate, tree, "001", True, build=True)
    tests/test_train.py:3584:    code, out = _run(capsys, factory.cmd_gate, tree, "001", True, build=True)
    tests/test_train.py:3586:    code, out = _run(capsys, factory.cmd_gate, tree, "001", False, build=True)
    tests/test_train.py:3670:    code, out = _run(capsys, factory.cmd_gate, tree, "001")
    tests/test_train.py:3717:    code, out = _run(capsys, factory.cmd_gate, tree, "001")
    tests/test_land.py:325:    code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
    tests/test_land.py:331:    code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
    tests/test_land.py:353:        assert _run(capsys, factory.cmd_gate, tree, "001", True)[0] == 0
    tests/test_land.py:382:    code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
    tests/test_land.py:1795:    code, out = _run(capsys, factory.cmd_gate, tree, "001", True)

### Call 20

Command:
    sed -n 300,335p tests/test_land.py; sed -n 3540,3570p tests/test_train.py; sed -n 1,60p tests/test_land.py | grep -n "import\|from"
Exit: 0
Output:
        assert not (tree / "checkout-ran").exists(), "the checkout's build never runs"
        path = factory.land_build_path(_folder(tree), 1)
        text = path.read_text(encoding="utf-8")
        assert text.startswith("BUILD: PASS\n") and "Command: echo base-built" in text, text
    2:closed through `sdlc.py`'s own commands, which `factory.py` runs from its own version beside it.
    9:from __future__ import annotations
    11:import contextlib
    12:import importlib.util
    13:import io
    14:import json
    15:import re
    16:import shutil
    17:import subprocess
    18:import sys
    19:from pathlib import Path
    21:import pytest
    22:from factory_helpers import _recorded, said_calls
    23:from train_driver import drive_train
    29:    spec = importlib.util.spec_from_file_location(name, path)
    30:    mod = importlib.util.module_from_spec(spec)

### Call 21

Command:
    grep -n "autopilot\|function render\|innerHTML\|seed_drafts" scripts/board.html | head -40; grep -n "innerHTML\|textContent\|def test_.*autopilot_band\|def _state\|board.state(" tests/test_board.py | head -20
Exit: 0
Output:
    130:    return {c["change"]: c for c in board.state(root)["changes"]}
    702:    main_st, tree_st, other_st = board.state(repo), board.state(tree), board.state(other)
    769:    for sink in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval("):
    771:    assert "textContent" in page
    821:def _states(card: dict) -> list[str]:
    1131:    board.state(repo)
    1132:    board.state(repo)
    1135:    board.state(repo)
    1757:    st = board.state(repo)
    2023:    for sink in ("innerHTML", "outerHTML", "insertAdjacentHTML"):
    2077:    assert say and '$("status").textContent !== text' in say.group(1), "set only when it changes"
    2125:  set textContent(v) { this.kids = [new Text(v)]; }
    2600:    board.state(repo)
    2603:    board.state(repo)
    3833:    assert board.state(repo)["autopilot"] is None
    3836:    board.state(repo)
    3839:    board.state(repo)
    3856:    board.state(repo)
    3859:    board.state(repo)
    3874:        band = board.state(repo)["autopilot"]

### Call 22

Command:
    sed -n 215,235p scripts/board.html; sed -n 380,425p scripts/board.html; sed -n 690,760p scripts/board.html; sed -n 3820,3880p tests/test_board.py; sed -n 1,60p tests/test_board.py | grep -n "^def\|^import\|^from\|fixture"
Exit: 0
Output:
        assert band["hours"]["limit"] == 6.0 and 1.9 < band["hours"]["used"] < 2.1
        assert abs(band["hours"]["used"] + band["hours"]["left"] - 6.0) < 0.02
    7:from __future__ import annotations
    9:import importlib.util
    10:import json
    11:import os
    12:import re
    13:import shutil
    14:import subprocess
    15:import sys
    16:import threading
    17:import time
    18:import urllib.error
    19:import urllib.parse
    20:import urllib.request
    21:from datetime import UTC, date, datetime
    22:from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
    23:from pathlib import Path
    25:import pytest
    30:def _load(name: str, path: Path):

### Call 23

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_gate_queue.py::test_the_queue_copies_are_the_factorys[{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7}]
    FAILED tests/test_gate_queue.py::test_the_queue_copies_are_the_factorys[[1, 2]]
    FAILED tests/test_gate_queue.py::test_the_queue_copies_are_the_factorys[not json]
    FAILED tests/test_gate_queue.py::test_the_queue_copies_are_the_factorys[] - A...
    15 failed in 0.56s

### Call 24

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............                                                          [100%]
    15 passed in 0.12s

### Call 25

Command:
    sed -n 1,56p tests/factory_helpers.py; grep -n "^def _gate_config\|^def _build_report\|^def _on_main\|^def _git\b\|^def _git(" -A12 tests/factory_helpers.py | head -70
Exit: 0
Output:
    236-    _git(root, "commit", "-q", "-m", "factory")
    237-    _git(root, "checkout", "-q", NAME)
    238-
    239-
    240-# ---------------------------------------------------------------- the gate
    241-
    242-
    243:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    244-    """Commit `[commands] check` on `main`, the base branch, and go back to the change's branch,
    245-    whose own checkout then has no config of its own."""
    246-    _git(root, "checkout", "-q", "main")
    247-    (root / ".sdlc").mkdir(exist_ok=True)
    248-    text = f"[commands]\ncheck = {json.dumps(command)}\n{extra}"
    249-    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    250-    _git(root, "add", ".sdlc/config.toml")
    251-    _git(root, "commit", "-q", "-m", "gate")
    252-    _git(root, "checkout", "-q", NAME)
    253-
    254-
    255-def _gate(root, capsys) -> tuple[int, dict]:

### Call 26

Command:
    cat >> tests/test_gate_queue.py <<'EOF'


    # ---------------------------------------------------------------- the factory's wait (R1, R4–R13)

    # A child that holds slot 0 through `gate_slot()`, says so, and holds it `argv[3]` seconds (or
    # until killed), stamping when it lets go into `argv[4]`.
    HOLD = """\
    import importlib.util, sys, time
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory_child", sys.argv[1])
    factory = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(factory)
    with factory.gate_slot(Path(sys.argv[2]), 1, "001-holder") as (slot, waited):
        print(f"held {slot}", flush=True)
        time.sleep(float(sys.argv[3]))
        Path(sys.argv[4]).write_text(repr(time.time()), encoding="utf-8")
    """
    # A child that waits for one slot as change `argv[3]` at level `argv[4]`, with `argv[5]`
    # dependents, says when it got it, and holds it `argv[6]` seconds.
    WAIT = """\
    import importlib.util, sys, time
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory_child", sys.argv[1])
    factory = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(factory)
    factory.gate_dependents = lambda root, change: int(sys.argv[5])
    with factory.gate_slot(Path(sys.argv[2]), 1, sys.argv[3], sys.argv[4]) as (slot, waited):
        print(f"got {sys.argv[3]} {time.time()!r}", flush=True)
        time.sleep(float(sys.argv[6]))
    """


    def _repo(tmp_path: Path) -> Path:
        root = tmp_path / "repo"
        root.mkdir()
        _git(root, "init", "-q", "-b", "main")
        return root


    def _common(root: Path) -> Path:
        return Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))


    def _tickets(root: Path) -> list[Path]:
        return sorted(_common(root).glob("sdlc-factory-gate-ticket-*"))


    def _until(what, seconds: float = 20.0) -> None:
        """Poll `what()` until it is true, failing past `seconds`."""
        end = time.monotonic() + seconds
        while not what():
            assert time.monotonic() < end, "timed out waiting"
            time.sleep(0.05)


    def _jsons(root: Path) -> int:
        return len(list(_common(root).glob(factory.TICKET_GLOB)))


    def _holder(root: Path, tmp_path: Path, seconds: float = 120.0) -> subprocess.Popen:
        child = subprocess.Popen(
            [sys.executable, "-c", HOLD, str(FACTORY_PY), str(root), str(seconds),
             str(tmp_path / "released")],
            stdout=subprocess.PIPE, encoding="utf-8",
        )  # fmt: skip
        assert child.stdout.readline().strip() == "held 0"
        return child


    def _waiter(root: Path, change: str, level: str, dependents: int = 0) -> subprocess.Popen:
        return subprocess.Popen(
            [sys.executable, "-c", WAIT, str(FACTORY_PY), str(root), change, level, str(dependents),
             "0.3"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8",
        )  # fmt: skip


    def _kill(child: subprocess.Popen) -> None:
        child.kill()
        child.wait()


    def _first_to_get(waiters: list[subprocess.Popen]) -> str:
        got = []
        for w in waiters:
            out, err = w.communicate(timeout=60)
            assert w.returncode == 0, (out, err)
            _, change, when = out.split()
            got.append((float(when), change))
        return min(got)[1]


    def test_a_waiting_gate_leaves_a_ticket_and_takes_it_away(tmp_path, monkeypatch) -> None:
        """R1: a ticket while a gate waits, with its fields; none once it takes a slot, nor after a
        slot wait expires, a memory wait expires, or an exception."""
        root = _repo(tmp_path)
        holder = _holder(root, tmp_path)
        try:
            waiter = _waiter(root, "008-x", "land", 2)
            _until(lambda: _jsons(root) == 1)
            (path,) = _common(root).glob(factory.TICKET_GLOB)
            ticket = factory.read_ticket(path.read_text(encoding="utf-8"))
            assert ticket["change"] == "008-x" and ticket["level"] == "land", ticket
            assert ticket["dependents"] == 2 and ticket["pid"] == waiter.pid, ticket
            assert abs(ticket["since"] - time.time()) < 30, ticket
            token = <redacted> : -len(".json")]
            assert (_common(root) / factory.TICKET_LOCK.format(token)).is_file()
        finally:
            _kill(holder)
        waiter.communicate(timeout=60)
        assert waiter.returncode == 0 and _tickets(root) == [], "the ticket outlived its wait"

        monkeypatch.setattr(factory, "SLOT_WAIT", 0.5)
        holder = _holder(root, tmp_path)
        try:
            with pytest.raises(factory.SlotWaitExpired), factory.gate_slot(root, 1, NAME):
                pass
        finally:
            _kill(holder)
        assert _tickets(root) == [], "a slot wait that expired left its ticket"

        monkeypatch.setattr(factory, "MEMORY_POLL", 0.1)
        monkeypatch.setattr(factory, "memory_pressure", lambda: True)
        with pytest.raises(factory.MemoryWaitExpired), factory.gate_slot(root, 1, NAME):
            pass
        assert _tickets(root) == [], "a memory wait that expired left its ticket"

        def boom() -> bool:
            raise RuntimeError("boom")

        monkeypatch.setattr(factory, "_short_of_memory", boom)
        with pytest.raises(RuntimeError), factory.gate_slot(root, 1, NAME):
            pass
        assert _tickets(root) == [], "an exception left its ticket"


    def test_a_freed_slot_goes_to_the_landing_first(tmp_path) -> None:
        """R4: a `normal` waiter that came first and a `land` waiter that came later: the slot, once
        free, goes to the landing."""
        root = _repo(tmp_path)
        holder = _holder(root, tmp_path)
        try:
            build = _waiter(root, "001-build", "normal")
            _until(lambda: _jsons(root) == 1)
            land = _waiter(root, "002-land", "land")
            _until(lambda: _jsons(root) == 2)
        finally:
            _kill(holder)
        assert _first_to_get([build, land]) == "002-land"


    def test_a_freed_slot_goes_to_the_change_others_wait_on(tmp_path) -> None:
        """R4: two `normal` waiters; the later one has more dependents, and gets the slot first."""
        root = _repo(tmp_path)
        holder = _holder(root, tmp_path)
        try:
            lone = _waiter(root, "001-lone", "normal", 0)
            _until(lambda: _jsons(root) == 1)
            awaited = _waiter(root, "002-awaited", "normal", 2)
            _until(lambda: _jsons(root) == 2)
        finally:
            _kill(holder)
        assert _first_to_get([lone, awaited]) == "002-awaited"


    class _Asked(Exception):
        pass


    @pytest.mark.parametrize(
        "how, level",
        [("gate", "normal"), ("check", "normal"), ("land", "land"), ("land-build", "land")],
    )
    def test_each_gate_asks_its_level(tmp_path, monkeypatch, capsys, how, level) -> None:
        """R5: a landing's gate, with or without `--build`, asks for `land`; a build round's gate and
        an agent's `check` for `normal`."""
        root = _change(tmp_path)
        _gate_config(root, "true", 'build = "true"\n')
        _build_report(root, 1)
        asked = []

        def slot(root, jobs, change, level="normal"):
            asked.append(level)
            raise _Asked

        monkeypatch.setattr(factory, "gate_slot", slot)
        if how.startswith("land"):
            monkeypatch.setattr(factory, "land_round", lambda folder: 1)
            monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
            monkeypatch.setattr(factory, "_record_land", lambda *a: None)
        with pytest.raises(_Asked):
            if how == "check":
                factory.cmd_check(root, "008")
            else:
                factory.cmd_gate(root, "008", how.startswith("land"), build=how == "land-build")
        assert asked == [level]


    def _worktree(root: Path, name: str, front: str, held: str | None = None) -> None:
        """A change worktree `name`, its intent's frontmatter holding `front`, and `held` as its
        `runs/held.md`'s ids."""
        tree = root / ".claude" / "worktrees" / name
        _git(root, "worktree", "add", "-q", "-b", name, str(tree), "main")
        folder = tree / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(f"---\nid: {name[:3]}\n{front}---\n\n# {name}\n",
                                          encoding="utf-8")  # fmt: skip
        if held is not None:
            (folder / "runs").mkdir()
            (folder / "runs" / "held.md").write_text(f"HELD: {held}\nSINCE: 2026-12-07T10:00:00Z\n",
                                                     encoding="utf-8")  # fmt: skip


    def test_dependents_count_open_changes_that_wait(tmp_path) -> None:
        """R6: each open change whose `depends_on:` or `runs/held.md` names the change, once; never a
        dropped one, the change itself, or one naming a number that only shares a prefix."""
        root = _change(tmp_path)
        intent = root / ".sdlc" / "work" / NAME / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace("idea:\n", "idea:\n"
                          "depends_on: [008]\n"), encoding="utf-8")  # fmt: skip
        _worktree(root, "010-waits", "stage: build\ndepends_on: [008]\n")
        _worktree(root, "011-held", "stage: plan\n", held="8")
        _worktree(root, "012-both", "stage: plan\ndepends_on: [008-reopen-drafts]\n", held="008")
        _worktree(root, "013-dropped", "stage: dropped\ndepends_on: [008]\n")
        _worktree(root, "014-prefix", "stage: build\ndepends_on: [80, 0080]\n")
        _worktree(root, "015-block", "stage: build\ndepends_on:\n  - 8\n")
        assert factory.gate_dependents(root, NAME) == 4
        assert factory.gate_dependents(root, "010-waits") == 0


    @pytest.mark.portable
    def test_a_dead_ticket_is_ignored_and_cleared(tmp_path) -> None:
        """R9, the waiter's half: a ticket whose lock no process holds, ahead of a waiter at `land`,
        keeps no slot idle, and the waiter removes it, json and lock file both."""
        root = _repo(tmp_path)
        common = _common(root)
        dead = factory.TICKET_NAME.format("1-deadbeef")
        (common / dead).write_text(json.dumps({"change": "009-gone", "level": "land",
                                   "dependents": 9, "pid": 1, "since": 1.0}), encoding="utf-8")  # fmt: skip
        (common / factory.TICKET_LOCK.format("1-deadbeef")).write_text("", encoding="utf-8")
        with factory.gate_slot(root, 1, NAME) as (slot, waited):
            assert (slot, waited) == (0, 0.0)
        assert _tickets(root) == [], "the dead ticket was left"


    def test_nothing_preempts_a_running_gate(tmp_path) -> None:
        """R10: a `land` waiter that comes while a `normal` gate holds the only slot waits until that
        gate lets it go on its own; the holder ends as it would."""
        root = _repo(tmp_path)
        holder = _holder(root, tmp_path, seconds=1.5)
        with factory.gate_slot(root, 1, NAME, "land") as (slot, waited):
            got = time.time()
        holder.wait(timeout=30)
        assert holder.returncode == 0, "the running gate was stopped"
        assert got >= float((tmp_path / "released").read_text()) and waited >= 0.5, waited


    def test_memory_pressure_holds_the_head_of_the_queue(tmp_path, monkeypatch) -> None:
        """R11: under pressure the head of the queue lets a free slot go, and the ticket behind it,
        reading no pressure, never takes it; past `SLOT_WAIT` the head gives up as before."""
        root = _repo(tmp_path)
        monkeypatch.setattr(factory, "SLOT_WAIT", 2.0)
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.1)
        monkeypatch.setattr(factory, "memory_pressure", lambda: True)
        raised = []

        def head() -> None:
            try:
                with factory.gate_slot(root, 1, NAME, "land"):
                    pass
            except factory.MemoryWaitExpired:
                raised.append(time.time())

        thread = threading.Thread(target=head)
        thread.start()
        _until(lambda: _jsons(root) == 1)
        behind = _waiter(root, "009-behind", "normal")
        thread.join(timeout=30)
        out, err = behind.communicate(timeout=60)
        assert raised, "the head never gave up"
        assert float(out.split()[2]) >= raised[0], "a ticket behind took the head's slot"


    def test_an_uncontested_gate_starts_as_before(tmp_path, capsys) -> None:
        """R12: alone with a free slot, or with a slot to spare for every ticket ahead, a gate takes a
        slot with no wait and says nothing."""
        root = _repo(tmp_path)
        with factory.gate_slot(root, 1, NAME) as (slot, waited):
            assert (slot, waited) == (0, 0.0)
        where = _common(root)
        token, fd = factory._take_ticket(where, "009-ahead", "land", 0)
        try:
            with factory.gate_slot(root, 2, NAME) as (slot, waited):
                assert slot in (0, 1) and waited == 0.0
        finally:
            factory._drop_ticket(where, token, fd)
        assert capsys.readouterr().err == ""
        assert _tickets(root) == []


    PLACE_RE = re.compile(
        rf"^{NAME}: place (\d+) in line for a gate slot \((\w+); (\d+) open changes wait on it; "
        r"waited \d+s\)$"
    )


    def test_a_waiting_gate_says_its_place(tmp_path, capsys) -> None:
        """R13: the place line once when the wait starts, after the unchanged waiting line, and again
        only when the place changes: never repeated with nothing changed."""
        root = _repo(tmp_path)
        where = _common(root)
        holder = _holder(root, tmp_path)
        thread = threading.Thread(target=lambda: factory.gate_slot(root, 1, NAME).__enter__())
        taken = []

        def wait() -> None:
            with factory.gate_slot(root, 1, NAME) as got:
                taken.append(got)

        thread = threading.Thread(target=wait)
        try:
            thread.start()
            _until(lambda: _jsons(root) == 1)
            time.sleep(0.8)
            token, fd = factory._take_ticket(where, "009-land", "land", 0)
            time.sleep(0.8)
        finally:
            _kill(holder)
        time.sleep(0.8)
        assert not taken, "it went ahead of a landing"
        factory._drop_ticket(where, token, fd)
        thread.join(timeout=30)
        assert taken and taken[0][0] == 0
        err = capsys.readouterr().err.splitlines()
        assert err[0] == f"{NAME}: waiting for a gate slot (1 of 1 in use)", err
        places = [PLACE_RE.match(line) for line in err[1:]]
        assert all(places), err
        assert [(m.group(1), m.group(2), m.group(3)) for m in places] == [
            ("1", "normal", "0"), ("2", "normal", "0"), ("1", "normal", "0")
        ], err
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_gate_queue.py")
    t = p.read_text()
    t = t.replace("    thread = threading.Thread(target=lambda: factory.gate_slot(root, 1, NAME).__enter__())\n", "")
    t = t.replace("""import importlib.util
    from pathlib import Path

    import pytest
    from factory_helpers import ROOT, factory
    """, """import importlib.util
    import json
    import re
    import subprocess
    import sys
    import threading
    import time
    from pathlib import Path

    import pytest
    from factory_helpers import (
        FACTORY_PY,
        NAME,
        ROOT,
        _build_report,
        _change,
        _gate_config,
        _git,
        factory,
    )
    """)
    p.write_text(t)
    EOF
    grep -n "^FACTORY_PY" tests/factory_helpers.py
Exit: 0
Output:
    320:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"

### Call 28

Command:
    uv run --group dev pytest -q -x tests/test_gate_queue.py 2>&1 | tail -15
Exit: 0
Output:
        def _until(what, seconds: float = 20.0) -> None:
            """Poll `what()` until it is true, failing past `seconds`."""
            end = time.monotonic() + seconds
            while not what():
    >           assert time.monotonic() < end, "timed out waiting"
    E           AssertionError: timed out waiting
    E           assert 761676.590465875 < 761676.543885791
    E            +  where 761676.590465875 = <built-in function monotonic>()
    E            +    where <built-in function monotonic> = time.monotonic

    tests/test_gate_queue.py:180: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_gate_queue.py::test_a_waiting_gate_leaves_a_ticket_and_takes_it_away
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 15 passed in 20.31s

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old_start = t.index("def _live_tickets(")
    old_end = t.index("def gate_queue_at(")
    new = '''def _ticket_alive(lock: Path) -> bool:
        """Whether another process holds a ticket's lock now: a lock file that is gone, or that this
        process can take, is a gate gone. Opened read-only, never created."""
        try:
            fd = os.open(lock, os.O_RDONLY)
        except OSError:
            return False
        try:
            if _try_lock(fd):
                _unlock(fd)
                return False
            return True
        finally:
            os.close(fd)


    def _live_tickets(where: Path, mine: str | None = None) -> list[dict]:
        """Every live ticket in line, each with its `token`; a dead one is removed, json first
        (309 R9). `mine` is this gate's own, never tried."""
        head, tail = TICKET_NAME.split("{}")
        out = []
        for path in sorted(where.glob(TICKET_GLOB)):
            token = <redacted> : -len(tail)]
            if token != mine and not _ticket_alive(where / TICKET_LOCK.format(token)):
                _drop_ticket(where, token, None)
                continue
            try:
                ticket = read_ticket(path.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError):
                ticket = None
            if ticket is not None:
                out.append({**ticket, "token": <redacted>
        return out


    '''
    t = t[:old_start] + new + t[old_end:]
    p.write_text(t)
    EOF
    grep -n "^import tempfile\|^import json\|^import os" plugins/factory/scripts/factory.py
Exit: 0
Output:
    112:import json
    113:import os
    121:import tempfile

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    start = t.index("@contextmanager\ndef gate_slot(")
    end = t.index("# The machine's share the check, the build and each agent session are given (237)")
    new = '''def _place_line(change: str, place: int, ticket: dict, waited: float) -> str:
        """What a waiting gate says of its place in line (309 R13), counted from 1."""
        return (
            f"{change}: place {place + 1} in line for a gate slot ({ticket['effective']}; "
            f"{ticket['dependents']} open changes wait on it; waited {int(waited)}s)"
        )


    def _take_place(fds: list[int], place: int) -> int | None:
        """One slot, when at least `place + 1` are free now: the slots are tried in turn, each one
        taken held until enough are, then all but the first let go. Too few, and every one taken is
        let go: a ticket ahead of this one is owed it."""
        got = []
        for k, fd in enumerate(fds):
            if len(got) > place:
                break
            if _try_lock(fd):
                got.append(k)
        keep = got[0] if len(got) > place else None
        for k in got:
            if k != keep:
                _unlock(fds[k])
        return keep


    @contextmanager
    def gate_slot(
        root: Path, jobs: int, change: str, level: str = "normal"
    ) -> Iterator[tuple[int | None, float]]:
        """Hold one of `jobs` gate slots for the `with` block, waiting its turn in the queue (309) and
        until the machine reports no memory pressure, and yield which (`k`) and how many seconds the
        wait took (0.0 for none). While it waits it keeps a ticket at `level` (`land` or `normal`),
        with the dependents `gate_dependents()` counts once, and takes a slot only when its place in
        `gate_queue_at()`, from 0, is less than the slots it finds free; the ticket goes once it holds
        a slot, and on every other way out. A slot found free under pressure is let go at once and
        memory read again every `MEMORY_POLL` (237 R8). Each wait says so once, on stderr, and the
        place line again when the place or the level changes; the waits share one clock of at most
        `SLOT_WAIT` seconds: past it, `SlotWaitExpired` (`MemoryWaitExpired` when a slot was free but
        memory short) is raised as the block is entered, holding nothing. Outside a git repo there are
        no slots: `(None, 0.0)`, and the gate runs unlimited, with no memory wait."""
        where = _slot_dir(root)
        if where is None:
            yield None, 0.0
            return
        start, fds, held, token, ticket_fd = time.monotonic(), [], None, None, None
        try:
            for k in range(jobs):
                fds.append(os.open(where / SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT, 0o644))
            token, ticket_fd = _take_ticket(where, change, level, gate_dependents(root, change))
            said = short_said = False
            told = None
            while held is None:
                queue = gate_queue_at(where, token)
                place = next(i for i, t in enumerate(queue) if t["token"] == token)
                held = _take_place(fds, place)
                if held is not None and _short_of_memory():
                    _unlock(fds[held])
                    held = None
                    if not short_said:
                        print(f"{change}: waiting for memory (the machine reports memory pressure)",
                              file=sys.stderr, flush=True)  # fmt: skip
                        short_said = True
                    if time.monotonic() - start >= SLOT_WAIT:
                        raise MemoryWaitExpired(round(time.monotonic() - start, 1))
                    time.sleep(MEMORY_POLL)
                    continue
                if held is None:
                    if not said:
                        print(f"{change}: waiting for a gate slot ({jobs} of {jobs} in use)",
                              file=sys.stderr, flush=True)  # fmt: skip
                        said = True
                    if (place, queue[place]["effective"]) != told:
                        told = (place, queue[place]["effective"])
                        line = _place_line(change, place, queue[place], time.monotonic() - start)
                        print(line, file=sys.stderr, flush=True)
                    if time.monotonic() - start >= SLOT_WAIT:
                        raise SlotWaitExpired(round(time.monotonic() - start, 1))
                    time.sleep(SLOT_POLL)
            _drop_ticket(where, token, ticket_fd)
            token = <redacted>
            waited = round(time.monotonic() - start, 1) if said or short_said else 0.0
            try:
                yield held, waited
            finally:
                _unlock(fds[held])
        finally:
            if token is not None:
                _drop_ticket(where, token, ticket_fd)
            for fd in fds:
                os.close(fd)


    '''
    t = t[:start] + new + t[end:]
    t = t.replace("with gate_slot(root, cfg[\"gate_jobs\"], folder.name) as (slot, waited):",
                  "level = \"land\" if land else \"normal\"\n        with gate_slot(root, cfg[\"gate_jobs\"], folder.name, level) as (slot, waited):")
    t = t.replace("        with gate_slot(root, cfg[\"gate_jobs\"], folder.name):\n",
                  "        with gate_slot(root, cfg[\"gate_jobs\"], folder.name, \"normal\"):\n")
    p.write_text(t)
    EOF
    grep -n "gate_slot(root, cfg" -B1 plugins/factory/scripts/factory.py
Exit: 0
Output:
    5081-    try:
    5082:        with gate_slot(root, cfg["gate_jobs"], folder.name, "normal"):
    --
    5163-        level = "land" if land else "normal"
    5164:        with gate_slot(root, cfg["gate_jobs"], folder.name, level) as (slot, waited):

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = """    cfg = load_config(root)[0]
        try:
            level = "land" if land else "normal"
            with gate_slot"""
    new = """    cfg = load_config(root)[0]
        # A landing's gate goes ahead of every build round's (309 R5).
        level = "land" if land else "normal"
        try:
            with gate_slot"""
    assert old in t
    p.write_text(t.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_gate_queue.py 2>&1 | tail -15
Exit: 0
Output:
    Command did not complete within its 120s timeout and was moved to the background (ID: b5iz7i4sg). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-309-gate-slot-queue/59481219-cce

### Call 32

Command:
    cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-309-gate-slot-queue/59481219-ccec-4d89-bca2-8f552e28e7c5/tasks/b5iz7i4sg.output | tail -40
Exit: 0
Output:
    >       assert [(m.group(1), m.group(2), m.group(3)) for m in places] == [
                ("1", "normal", "0"), ("2", "normal", "0"), ("1", "normal", "0")
            ], err
    E       AssertionError: ['008-reopen-drafts: waiting for a gate slot (1 of 1 in use)', '008-reopen-drafts: place 1 in line for a gate slot (no...n it; waited 0s)', '008-reopen-drafts: place 2 in line for a gate slot (normal; 0 open changes
    E       assert [('1', 'norma...normal', '0')] == [('1', 'norma...normal', '0')]
    E
    E         Right contains one more item: ('1', 'normal', '0')
    E         Use -v to get more diff

    tests/test_gate_queue.py:465: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_gate_queue.py::test_a_freed_slot_goes_to_the_landing_first
    FAILED tests/test_gate_queue.py::test_a_freed_slot_goes_to_the_change_others_wait_on
    FAILED tests/test_gate_queue.py::test_a_waiting_gate_says_its_place - Asserti...
    3 failed, 25 passed in 132.49s (0:02:12)

    [exited with code 0]

### Call 33

Command:
    grep -n "Error\|assert\|^E " /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-309-gate-slot-queue/59481219-ccec-4d89-bca2-8f552e28e7c5/tasks/b5iz7i4sg.output | head -30
Exit: 0
Output:
    1:>       assert [(m.group(1), m.group(2), m.group(3)) for m in places] == [
    4:E       AssertionError: ['008-reopen-drafts: waiting for a gate slot (1 of 1 in use)', '008-reopen-drafts: place 1 in line for a gate slot (no...n it; waited 0s)', '008-reopen-drafts: place 2 in line for a gate slot (normal; 0 open change
    5:E       assert [('1', 'norma...normal', '0')] == [('1', 'norma...normal', '0')]
    6:E
    7:E         Right contains one more item: ('1', 'normal', '0')
    8:E         Use -v to get more diff
    10:tests/test_gate_queue.py:465: AssertionError

### Call 34

Command:
    timeout 200 uv run --group dev pytest -q -x tests/test_gate_queue.py -k "landing_first" 2>&1 | grep -v "^ " | tail -30
Exit: 0
Output:
    zsh: command not found: timeout

### Call 35

Command:
    uv run --group dev pytest -q -x tests/test_gate_queue.py -k "landing_first" --timeout 120 2>&1 | grep -v "^    " | tail -30
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ERROR: usage: pytest [options] [file_or_dir] [file_or_dir] [...]
    pytest: error: unrecognized arguments: --timeout
      inifile: <path-to-clone>/.claude/worktrees/309-gate-slot-queue/pyproject.toml
      rootdir: <path-to-clone>/.claude/worktrees/309-gate-slot-queue

### Call 36

Command:
    mkdir -p /tmp/q309 && cat > /tmp/q309/r4.py <<'EOF'
    import subprocess, sys, time, tempfile
    from pathlib import Path
    sys.path.insert(0, "tests")
    import test_gate_queue as t
    tmp = Path(tempfile.mkdtemp())
    root = t._repo(tmp)
    h = t._holder(root, tmp)
    b = t._waiter(root, "001-build", "normal")
    t._until(lambda: t._jsons(root) == 1)
    l = t._waiter(root, "002-land", "land")
    t._until(lambda: t._jsons(root) == 2)
    t._kill(h)
    for w in (b, l):
        try:
            print(w.communicate(timeout=8))
        except subprocess.TimeoutExpired:
            w.kill(); print("TIMEOUT", w.communicate())
    print(sorted(p.name for p in t._common(root).glob("sdlc-*")))
    EOF
    SDLC_NO_MEMORY_READING=1 uv run --group dev python /tmp/q309/r4.py 2>&1 | tail -20
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    TIMEOUT ('', '001-build: waiting for a gate slot (1 of 1 in use)\n001-build: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)\n001-build: place 2 in line for a gate slot (normal; 0 open changes wait on it; wait
    ('got 002-land 1796652467.587481\n', '002-land: waiting for a gate slot (1 of 1 in use)\n002-land: place 1 in line for a gate slot (land; 0 open changes wait on it; waited 0s)\n')
    ['sdlc-factory-gate-0.lock']

### Call 37

Command:
    cat > /tmp/q309/r4b.py <<'EOF'
    import subprocess, sys, time, tempfile
    from pathlib import Path
    sys.path.insert(0, "tests")
    import test_gate_queue as t
    t.WAIT = "import faulthandler, sys; faulthandler.dump_traceback_later(5, exit=True, file=sys.stderr)\n" + t.WAIT
    tmp = Path(tempfile.mkdtemp())
    root = t._repo(tmp)
    h = t._holder(root, tmp)
    b = t._waiter(root, "001-build", "normal")
    t._until(lambda: t._jsons(root) == 1)
    l = t._waiter(root, "002-land", "land")
    t._until(lambda: t._jsons(root) == 2)
    t._kill(h)
    for w in (b, l):
        print(w.communicate(timeout=20)[1][-3000:])
    EOF
    SDLC_NO_MEMORY_READING=1 uv run --group dev python /tmp/q309/r4b.py 2>&1 | tail -40
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    001-build: waiting for a gate slot (1 of 1 in use)
    001-build: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    001-build: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    Timeout (0:00:05)!
    Thread 0x00000001fb2f2180 (most recent call first):
      File "<path-to-clone>/.claude/worktrees/309-gate-slot-queue/plugins/factory/scripts/factory.py", line 4862 in gate_slot
      File "<home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/contextlib.py", line 137 in __enter__
      File "<string>", line 8 in <module>

    002-land: waiting for a gate slot (1 of 1 in use)
    002-land: place 1 in line for a gate slot (land; 0 open changes wait on it; waited 0s)
    Timeout (0:00:05)!
    Thread 0x00000001fb2f2180 (most recent call first):
      File "<path-to-clone>/.claude/worktrees/309-gate-slot-queue/plugins/factory/scripts/factory.py", line 4862 in gate_slot
      File "<home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/contextlib.py", line 137 in __enter__
      File "<string>", line 8 in <module>

### Call 38

Command:
    grep -n "def _unlock" -A14 scripts/closing.py; grep -rn "_unlock" tests/*.py | head
Exit: 0
Output:
    tests/test_board.py:2543:    factory._unlock(fd)
    tests/test_board.py:2607:        factory._unlock(fd)
    tests/test_board.py:3843:        factory._unlock(fd)
    tests/test_modules.py:32:    "_msvcrt_unlock",
    tests/test_modules.py:34:    "_flock_unlock",
    tests/test_modules.py:36:    "_unlock",
    tests/test_windows.py:110:    monkeypatch.setattr(mod.closing, "_unlock", mod.closing._msvcrt_unlock)

### Call 39

Command:
    grep -n "_unlock\b\|def _flock_unlock\|def _msvcrt_unlock\|_unlock =" -A6 scripts/closing.py | head -50
Exit: 0
Output:
    88:def _flock_unlock(fd: int) -> None:
    89-    pass  # closing the descriptor releases a flock
    90-
    91-
    92-# Each module is imported only where it exists: neither is at the top of the file.
    93:_lock, _unlock = (_msvcrt_lock, _msvcrt_unlock) if os.name == "nt" else (_flock_lock, _flock_unlock)
    94-
    95-
    96-def _lock_path(home: Path) -> Path:
    97-    """The file `_main_lock()` locks: `sdlc.lock` in the git common dir, which every worktree
    98-    shares and no tree or `git status` shows, or `.sdlc/lock` outside git. A file, since Windows
    99-    won't open a directory to lock it."""
    --
    146:            _unlock(fd)
    147-    finally:
    148-        os.close(fd)  # and with it a flock
    149-
    150-
    151-def _inherit_lock(home: Path, held: str | None) -> bool:
    152-    """The hold a parent process passed down: with `held` naming this repo's lock file (the

### Call 40

Command:
    sed -n 60,92p scripts/closing.py; sed -n 120,149p scripts/closing.py; grep -n "def _release" -A10 scripts/board.py
Exit: 0
Output:
            depth[key] = 1
            try:
                yield
            finally:
                depth[key] = 0
                _unlock(fd)
        finally:
            os.close(fd)  # and with it a flock

    332:def _release(fd: int) -> None:
    333-    """The factory's `_unlock()`: Windows unlocks the byte; elsewhere closing the descriptor
    334-    drops the flock."""
    335-    if os.name == "nt":
    336-        import msvcrt
    337-
    338-        os.lseek(fd, 0, os.SEEK_SET)
    339-        msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
    340-
    341-
    342-def _repo_id(home: Path) -> str:

### Call 41

Command:
    SDLC_NO_MEMORY_READING=1 uv run --group dev python /tmp/q309/r4.py 2>&1 | tail -4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ('got 001-build 1796652519.287483\n', '001-build: waiting for a gate slot (1 of 1 in use)\n001-build: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)\n001-build: place 2 in line for a gate slot (normal; 0 open
    ('got 002-land 1796652518.8647811\n', '002-land: waiting for a gate slot (1 of 1 in use)\n002-land: place 1 in line for a gate slot (land; 0 open changes wait on it; waited 0s)\n')
    ['sdlc-factory-gate-0.lock']

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_gate_queue.py")
    t = p.read_text()
    old = """    assert [(m.group(1), m.group(2), m.group(3)) for m in places] == [
            ("1", "normal", "0"), ("2", "normal", "0"), ("1", "normal", "0")
        ], err"""
    new = """    # Back at place 1 with the slot free, it takes the slot on that same poll: no wait to say.
        assert [(m.group(1), m.group(2), m.group(3)) for m in places] == [
            ("1", "normal", "0"), ("2", "normal", "0")
        ], err"""
    assert old in t
    p.write_text(t.replace(old, new))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 43

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ............................                                             [100%]
    28 passed in 13.79s

### Call 44

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_gate.py tests/test_factory_park.py tests/test_hand_gate.py tests/test_board.py 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 35%]
    .................................................s.sssssss....s......... [ 47%]
    ..................sssssss...............sssss...........s.......s......s [ 58%]
    .....s....s.......................ss.................................... [ 70%]
    .......................................s................................ [ 82%]
    ........................................................................ [ 94%]
    ...................................                                      [100%]
    582 passed, 29 skipped in 80.43s (0:01:20)

### Call 45

Command:
    grep -n '^    "hold",' -B2 -A10 plugins/factory/scripts/factory.py; grep -n "def _clock\|def _stamp_of\|STAMP_FORMAT =" plugins/factory/scripts/factory.py
Exit: 0
Output:
    5401-
    5402-@command(
    5403:    "hold",
    5404-    "hold a change until what it waits on lands: its depends_on:, and no agent",
    5405-    arg("id"),
    5406-    arg("--on", required=True, help="the changes it waits on, by number: 288,290"),
    5407-)
    5408-def cli_hold(root: Path, args) -> int:
    5409-    return cmd_hold(root, args.id, args.on)
    5410-
    5411-
    5412-# `sdlc.py`'s scaffold rule, copied (never imported) and pinned by `tests/test_factory_agent.py`:
    5413-# a file with this many lines opening a `<…>` prompt is still the template it was scaffolded from.
    5046:STAMP_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
    5054:def _clock() -> datetime:
    5063:def _stamp_of(when: datetime) -> str:

### Call 46

Command:
    cat >> tests/test_gate_queue.py <<'EOF'


    # ---------------------------------------------------------------- the person's urgent (R7, R8)


    def _urgent_file(root: Path) -> Path:
        return _common(root) / factory.URGENT_FILE


    def _main_and_tree(tmp_path: Path) -> tuple[Path, Path]:
        """The main checkout on `main` and the change's worktree, both committed clean."""
        root = _change(tmp_path)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "the change")
        _git(root, "checkout", "-q", "main")
        tree = root / ".claude" / "worktrees" / NAME
        _git(root, "worktree", "add", "-q", str(tree), NAME)
        (root / ".gitignore").write_text(".claude/\n", encoding="utf-8")
        _git(root, "add", ".gitignore")
        _git(root, "commit", "-q", "-m", "ignore worktrees")
        return root, tree


    @pytest.mark.portable
    def test_urgent_is_set_in_the_common_dir_alone(tmp_path, capsys) -> None:
        """R7: `urgent` marks the change in the git common dir, never in either tree; a ticket
        already waiting ranks `urgent` on its next read; `--clear` takes the mark away, and a clear of
        no mark changes nothing."""
        root, tree = _main_and_tree(tmp_path)
        where = _common(root)
        token, fd = factory._take_ticket(where, NAME, "normal", 0)
        try:
            assert factory.gate_queue_at(where)[0]["effective"] == "normal"
            code = factory.cmd_urgent(tree, "008")
            out = json.loads(capsys.readouterr().out)
            assert code == 0 and out == {"change": NAME, "urgent": True}, out
            assert factory.read_urgent(_urgent_file(root).read_text(encoding="utf-8")) == {NAME}
            assert factory.gate_queue_at(where)[0]["effective"] == "urgent"
            for checkout in (root, tree):
                assert _git(checkout, "status", "--porcelain") == "", checkout
            assert factory.cmd_urgent(tree, "8", clear=True) == 0
            assert json.loads(capsys.readouterr().out) == {"change": NAME, "urgent": False}
            assert factory.read_urgent(_urgent_file(root).read_text(encoding="utf-8")) == set()
            assert factory.gate_queue_at(where)[0]["effective"] == "normal"
            before = _urgent_file(root).read_bytes()
            assert factory.cmd_urgent(tree, "008", clear=True) == 0
            assert _urgent_file(root).read_bytes() == before
        finally:
            factory._drop_ticket(where, token, fd)


    @pytest.mark.portable
    def test_urgent_is_the_persons_alone(tmp_path, capsys, monkeypatch) -> None:
        """R8: refused, writing nothing, under a live autopilot run, and for an id naming no change."""
        root, tree = _main_and_tree(tmp_path)
        assert factory.cmd_urgent(tree, "008") == 0
        before = _urgent_file(root).read_bytes()
        capsys.readouterr()
        assert factory.cmd_urgent(tree, "009") == 1
        assert json.loads(capsys.readouterr().out)["refusals"], "no change was named"
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        assert factory.cmd_urgent(tree, "008", clear=True) == 1
        refusal = json.loads(capsys.readouterr().out)["refusals"][0]
        assert "autopilot" in refusal, refusal
        assert _urgent_file(root).read_bytes() == before
    EOF
    uv run --group dev pytest -q tests/test_gate_queue.py -k urgent_is 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_gate_queue.py::test_urgent_is_set_in_the_common_dir_alone
    FAILED tests/test_gate_queue.py::test_urgent_is_the_persons_alone - Attribute...
    2 failed, 28 deselected in 2.34s

### Call 47

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '"stage", "hold",\n'
    assert old in t
    p.write_text(t.replace(old, '"stage", "hold",\n    "urgent",\n', 1))
    EOF
    sed -n '/^HELP_ORDER = (/,/fmt: skip/p' plugins/factory/scripts/factory.py; uv run --group dev pytest -q tests/test_gate_queue.py -k urgent_is 2>&1 | tail -3
Exit: 0
Output:
    HELP_ORDER = (
        "config", "start", "seed", "open-seed", "fresh", "verdicts", "decisions", "ask", "carry",
        "defuse", "snapshot", "gate", "check", "park", "shots", "write-spec", "stage", "hold",
        "urgent",
        "restart", "upgrade", "move",
        "agent", "sdlc-path", "land-check", "land", "resolve", "train", "land-verdicts", "accept",
        "cases", "land-fix", "ready", "escapes", "report-dir", "score", "slice", "answer", "autopilot",
    )  # fmt: skip
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed, 28 deselected in 0.39s

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    p.write_text(t.replace('"hold",\n    "urgent",\n    "restart",', '"hold",\n    "urgent", "restart",', 1))
    EOF
    grep -rln "HELP_ORDER\|\"hold\"" tests/*.py | head
Exit: 0
Output:
    tests/test_autopilot.py
    tests/test_factory.py
    tests/test_factory_seed.py
    tests/test_registry.py
    tests/test_sdlc.py

### Call 49

Command:
    grep -n "^def names_change\|^def _stage\|^def frontmatter_list\|^import tempfile\|^import json" scripts/sdlc.py; grep -n "^def held" -A12 scripts/factory_records.py
Exit: 0
Output:
    51:import json
    59:import tempfile
    906:def names_change(name: str, ident: str) -> bool:
    1174:def frontmatter_list(text: str, key: str) -> list[str] | None:
    4784:def _stage_change(
    4973:def _stage(folder: Path) -> str | None:
    297:def held(folder: Path) -> list[str] | None:
    298-    """The ids `runs/held.md` says the change was held on, or None without a readable record. A
    299-    copy of `factory.py`'s, pinned. Never raises."""
    300-    try:
    301-        text = (folder / HELD).read_text(encoding="utf-8", errors="replace")
    302-    except OSError:
    303-        return None
    304-    for line in text.splitlines():
    305-        if m := HELD_RE.match(line):
    306-            return [i.strip() for i in m.group(1).split(",") if i.strip()]
    307-    return None
    308-
    309-

### Call 50

Command:
    cat >> tests/test_hand_gate.py <<'EOF'


    # A child waiting for one slot as `factory.gate_slot()` does at `argv[3]`'s level, or through
    # `sdlc._hand_slot()` when `argv[3]` is `hand`, saying when it got it and holding it a moment.
    WAIT_TURN = """\
    import importlib.util, sys, time
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("child", sys.argv[1])
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if sys.argv[3] == "hand":
        slot = mod._hand_slot(Path(sys.argv[2]), 1, "008-reopen-drafts", 60)
    else:
        slot = mod.gate_slot(Path(sys.argv[2]), 1, "009-landing", sys.argv[3])
    with slot:
        print(f"got {sys.argv[3]} {time.time()!r}", flush=True)
        time.sleep(0.3)
    """


    def _tickets_in(root: Path) -> int:
        return len(list(_common(root).glob(sdlc.factory_records.TICKET_GLOB)))


    def _until(what) -> None:
        end = time.monotonic() + 20
        while not what():
            assert time.monotonic() < end, "timed out waiting"
            time.sleep(0.05)


    def test_the_hand_gate_waits_its_turn(repo, tmp_path) -> None:
        """309 R14: a hand gate waiting first keeps a ticket at `normal`, and a landing's gate that
        came later takes the freed slot ahead of it; both tickets are gone after."""
        child = _hold(HOLD_FACTORY, str(FACTORY_PY), str(repo), "60", str(tmp_path / "released"))
        waiters = []
        try:
            waiters.append(subprocess.Popen(
                [sys.executable, "-c", WAIT_TURN, str(SDLC_PY), str(repo), "hand"],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8",
            ))  # fmt: skip
            _until(lambda: _tickets_in(repo) == 1)
            (path,) = _common(repo).glob(sdlc.factory_records.TICKET_GLOB)
            ticket = sdlc.factory_records.read_ticket(path.read_text(encoding="utf-8"))
            assert (ticket["change"], ticket["level"]) == (NAME, "normal"), ticket
            waiters.append(subprocess.Popen(
                [sys.executable, "-c", WAIT_TURN, str(FACTORY_PY), str(repo), "land"],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8",
            ))  # fmt: skip
            _until(lambda: _tickets_in(repo) == 2)
        finally:
            child.kill()
            child.wait()
        got = []
        for w in waiters:
            out, err = w.communicate(timeout=60)
            assert w.returncode == 0, (out, err)
            _, who, when = out.split()
            got.append((float(when), who))
        assert min(got)[1] == "land", got
        assert not list(_common(repo).glob("sdlc-factory-gate-ticket-*")), "a ticket was left"
        hand_err = waiters[0].stderr
        assert hand_err is not None


    def test_the_hand_gate_counts_its_dependents(repo) -> None:
        """309 R14: the hand gate's ticket carries the open changes waiting on its change, by their
        `depends_on:` and `runs/held.md`, each once, never a dropped one or the change itself."""
        work = repo / ".sdlc" / "work"
        for name, front, held in [
            ("010-waits", "stage: build\ndepends_on: [008]\n", None),
            ("011-held", "stage: plan\n", "8"),
            ("012-both", "stage: plan\ndepends_on: [8]\n", "008"),
            ("013-dropped", "stage: dropped\ndepends_on: [008]\n", None),
            ("014-prefix", "stage: build\ndepends_on: [80]\n", None),
        ]:
            _write(work / name / "intent.md", f"---\nid: {name[:3]}\n{front}---\n\n# {name}\n")
            if held:
                _write(work / name / "runs" / "held.md", f"HELD: {held}\n")
        assert sdlc._hand_dependents(repo, NAME) == 3
    EOF
    uv run --group dev pytest -q tests/test_hand_gate.py -k "its_turn or its_dependents" 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn - Assertion...
    FAILED tests/test_hand_gate.py::test_the_hand_gate_counts_its_dependents - At...
    2 failed, 70 deselected in 20.56s

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_hand_gate.py")
    t = p.read_text()
    t = t.replace('''    assert not list(_common(repo).glob("sdlc-factory-gate-ticket-*")), "a ticket was left"
        hand_err = waiters[0].stderr
        assert hand_err is not None
    ''', '''    assert not list(_common(repo).glob("sdlc-factory-gate-ticket-*")), "a ticket was left"
    ''')
    p.write_text(t)

    p = Path("scripts/sdlc.py")
    t = p.read_text()
    start = t.index("@contextmanager\ndef _hand_slot(")
    end = t.index("def _refused(why: str) -> int:")
    new = '''def _slot_unlock(fd: int) -> None:
        """`factory.py`'s `_unlock()`: let go of a slot or ticket lock on `fd`, which stays open, so a
        gate waiting its turn can let a slot go and try it again on the same descriptor (309)."""
        if os.name == "nt":
            closing._unlock(fd)
            return
        import fcntl

        fcntl.flock(fd, fcntl.LOCK_UN)


    def _ticket_alive(lock: Path) -> bool:
        """Whether another process holds a gate ticket's lock now (309 R9): opened read-only, never
        created; a lock file that is gone, or one this process can take, is a gate gone."""
        try:
            fd = os.open(lock, os.O_RDONLY)
        except OSError:
            return False
        try:
            if _try_lock(fd):
                _slot_unlock(fd)
                return False
            return True
        except OSError:
            return False
        finally:
            os.close(fd)


    def _drop_ticket(common: Path, token: <redacted>, fd: int | None) -> None:
        """`factory.py`'s `_drop_ticket()`: the ticket's content first, then its lock let go and its
        file removed; `fd` None for a dead ticket's."""
        records = factory_records
        for step in ("json", "fd", "lock"):
            try:
                if step == "json":
                    (common / records.TICKET_NAME.format(token)).unlink(missing_ok=True)
                elif step == "fd" and fd is not None:
                    _slot_unlock(fd)
                    os.close(fd)
                elif step == "lock":
                    (common / records.TICKET_LOCK.format(token)).unlink(missing_ok=True)
            except OSError:
                pass  # another reader cleared it first, or Windows holds it open a moment longer


    def _queue_tickets(common: Path, mine: str | None = None, clear: bool = False) -> list[dict]:
        """Every live gate ticket in the git common dir, each with its `token`, read through
        `factory_records`' parser. A dead one is left out, and removed only with `clear`, which a
        waiting hand gate passes and `status` and the board never do (309 R9)."""
        records = factory_records
        head, tail = records.TICKET_NAME.split("{}")
        out = []
        for path in sorted(common.glob(records.TICKET_GLOB)):
            token = <redacted> : -len(tail)]
            if token != mine and not _ticket_alive(common / records.TICKET_LOCK.format(token)):
                if clear:
                    _drop_ticket(common, token, None)
                continue
            try:
                ticket = records.read_ticket(path.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError):
                ticket = None
            if ticket is not None:
                out.append({**ticket, "token": <redacted>
        return out


    def _queue_at(common: Path, mine: str | None = None, clear: bool = False) -> list[dict]:
        """The gate queue now, in `factory_records.queue_order()`'s order, with the urgent marks."""
        try:
            text = (common / factory_records.URGENT_FILE).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            text = ""
        urgent = factory_records.read_urgent(text)
        return factory_records.queue_order(_queue_tickets(common, mine, clear), urgent, time.time())


    def gate_queue(home: Path) -> list[dict]:
        """The gate queue as `status` and the board show it (309 R15, R16): each live ticket in order,
        its `change`, effective `level`, `dependents` and `waited` seconds. Read-only: each ticket
        lock is opened read-only and none is created or removed. Empty outside git."""
        common = _git(home, "rev-parse", "--path-format=absolute", "--git-common-dir")
        if not common:
            return []
        now = time.time()
        return [
            {"change": t["change"], "level": t["effective"], "dependents": t["dependents"],
             "waited": max(0, int(now - t["since"]))}
            for t in _queue_at(Path(common))
        ]  # fmt: skip


    def _hand_dependents(home: Path, change: str) -> int:
        """How many open changes wait on `change` (309 R14): each change folder `change_dirs()` finds,
        not `stage: dropped` and not `change` itself, whose `depends_on:` or `runs/held.md` names it,
        matched by `names_change()`, each counted once."""
        count = 0
        for folder in change_dirs(home):
            if folder.name == change or _stage(folder) == "dropped":
                continue
            try:
                text = (folder / "intent.md").read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                continue
            ids = [*depends_on(text), *(factory_records.held(folder) or [])]
            count += any(names_change(change, i) for i in ids)
        return count


    def _take_ticket(common: Path, change: str, dependents: int) -> tuple[str, int]:
        """`factory.py`'s `_take_ticket()` at `normal`: the lock taken first, then the content written
        by temp file and `os.replace()`. Returns the token and the lock's descriptor."""
        records = factory_records
        token = <redacted>
        lock = common / records.TICKET_LOCK.format(token)
        fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
        try:
            _try_lock(fd)
            ticket = {"change": change, "level": "normal", "dependents": dependents,
                      "pid": os.getpid(), "since": time.time()}  # fmt: skip
            tmp_fd, tmp = tempfile.mkstemp(dir=common, prefix=".sdlc-factory-tmp-")
            os.close(tmp_fd)
            try:
                Path(tmp).write_text(json.dumps(ticket), encoding="utf-8", newline="\\n")
                os.replace(tmp, common / records.TICKET_NAME.format(token))
            except BaseException:
                Path(tmp).unlink(missing_ok=True)
                raise
        except BaseException:
            os.close(fd)
            lock.unlink(missing_ok=True)
            raise
        return token, fd


    def _take_place(fds: list[int], place: int) -> int | None:
        """`factory.py`'s `_take_place()`: one slot when at least `place + 1` are free now."""
        got = []
        for k, fd in enumerate(fds):
            if len(got) > place:
                break
            if _try_lock(fd):
                got.append(k)
        keep = got[0] if len(got) > place else None
        for k in got:
            if k != keep:
                _slot_unlock(fds[k])
        return keep


    @contextmanager
    def _hand_slot(
        home: Path, jobs: int, change: str, wait: float
    ) -> Iterator[tuple[int | None, float]]:
        """Hold one of `jobs` gate slots for the `with` block, as `factory.py`'s `gate_slot()` does,
        and yield which (`k`) and the seconds waited (0.0 for none). It waits its turn in the gate
        queue (309 R14): a ticket at `normal` with its dependents (`_hand_dependents()`), a slot taken
        only when its place, from 0, is less than the slots free, its ticket gone once it holds one
        and on every other way out, and a dead ticket ahead removed. A slot found free while the
        machine reports memory pressure is let go and memory read again every `MEMORY_POLL`. Each
        wait says so once on stderr, naming its limit, and its place again when it changes; the two
        share one clock: past `wait` with no slot, `SlotTimeout`, or `MemoryTimeout` when a slot was
        free but memory short, every descriptor closed. Outside a git repo there are no slots:
        `(None, 0.0)`."""
        common = _git(home, "rev-parse", "--path-format=absolute", "--git-common-dir")
        if not common:
            yield None, 0.0
            return
        where = Path(common)
        start, fds, held, token, ticket_fd = time.monotonic(), [], None, None, None
        try:
            for k in range(jobs):
                fds.append(os.open(where / SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT, 0o644))
            token, ticket_fd = _take_ticket(where, change, _hand_dependents(home, change))
            said = short_said = False
            told = None
            while held is None:
                queue = _queue_at(where, token, clear=True)
                place = next(i for i, t in enumerate(queue) if t["token"] == token)
                held = _take_place(fds, place)
                if held is not None and _short_of_memory():
                    _slot_unlock(fds[held])
                    held = None
                    if time.monotonic() - start >= wait:
                        raise MemoryTimeout
                    if not short_said:
                        print(f"{change}: waiting for memory (the machine reports memory pressure), "
                              f"up to {_wait_text(wait)}", file=sys.stderr, flush=True)  # fmt: skip
                        short_said = True
                    time.sleep(MEMORY_POLL)
                    continue
                if held is None:
                    if time.monotonic() - start >= wait:
                        raise SlotTimeout
                    if not said:
                        print(f"{change}: waiting for a gate slot ({jobs} of {jobs} in use), up to "
                              f"{_wait_text(wait)}", file=sys.stderr, flush=True)  # fmt: skip
                        said = True
                    mine = queue[place]
                    if (place, mine["effective"]) != told:
                        told = (place, mine["effective"])
                        print(f"{change}: place {place + 1} in line for a gate slot "
                              f"({mine['effective']}; {mine['dependents']} open changes wait on it; "
                              f"waited {int(time.monotonic() - start)}s)", file=sys.stderr,
                              flush=True)  # fmt: skip
                    time.sleep(SLOT_POLL)
            _drop_ticket(where, token, ticket_fd)
            token = <redacted>
            waited = round(time.monotonic() - start, 1) if said or short_said else 0.0
            try:
                yield held, waited
            finally:
                _slot_unlock(fds[held])
        finally:
            if token is not None:
                _drop_ticket(where, token, ticket_fd)
            for fd in fds:
                os.close(fd)


    '''
    t = t[:start] + new + t[end:]
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_hand_gate.py -k "its_turn or its_dependents" 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed, 70 deselected in 1.68s

### Call 52

Command:
    grep -n 'json.dumps(ticket), encoding' scripts/sdlc.py && uv run --group dev pytest -q -n 4 tests/test_hand_gate.py 2>&1 | tail -3
Exit: 0
Output:
    3574:            Path(tmp).write_text(json.dumps(ticket), encoding="utf-8", newline="\n")

    ........................................................................ [100%]
    72 passed in 7.74s

### Call 53

Command:
    sed -n 426,450p tests/test_hand_gate.py; grep -n "^def repo\|def repo(" -A15 tests/test_board.py | head -30
Exit: 0
Output:
    # ---------------------------------------------------------------- close's measure (R12)


    88:def repo(tmp_path: Path) -> Path:
    89-    """A repo on `main` with four open changes and a shipped one: a Tier 1 and a Tier 2 built by
    90-    hand, a factory run ready to ship, and a factory run with a reply that isn't a review."""
    91-    root = tmp_path / "repo"
    92-    root.mkdir()
    93-    _write(root / "README.md", "a repo\n")
    94-    _git(root, "init", "-q", "-b", "main")
    95-    _git(root, "add", "-A")
    96-    _git(root, "commit", "-q", "-m", "init")
    97-
    98-    one = _change(root, "001-reopen-drafts", 1, "plan", "Reopen drafts")
    99-    _write(one / "notes.md", "# Notes\n\n- [ ] say why a draft closes\n")
    100-
    101-    two = _change(root, "002-draft-history", 2, "design", "Draft history", "[1]")
    102-    _write(two / "spec.md", "# 002 — spec\n\n<Numbered requirements.>\n<Design.>\n<Contracts.>\n")
    103-    _write(two / "checks.md", "# Checks\n\n## lists drafts\n\n```sh\ntrue\n```\n")

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_gate_queue.py")
    t = p.read_text()
    t = t.replace("    _git,\n    factory,\n)", "    _git,\n    factory,\n    sdlc,\n)")
    t += '''

    # ---------------------------------------------------------------- status shows the queue (R15)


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


    def test_status_shows_the_gate_queue(tmp_path, capsys, monkeypatch) -> None:
        """R15, R9: `status` lists each live ticket in order, with its effective level, dependents
        and wait; no section with none; a dead ticket is left out and left in place, and no file is
        made or removed."""
        root = _change(tmp_path)
        assert not any("Gate queue" in line for line in _status(root, capsys, monkeypatch))
        where = _common(root)
        dead = _dead_ticket(root)
        tickets = [factory._take_ticket(where, "010-build", "normal", 0),
                   factory._take_ticket(where, NAME, "land", 2)]  # fmt: skip
        try:
            before = sorted(p.name for p in where.glob("sdlc-factory-gate-*"))
            assert [(q["change"], q["level"], q["dependents"]) for q in sdlc.gate_queue(root)] == [
                (NAME, "land", 2), ("010-build", "normal", 0)
            ]
            lines = _status(root, capsys, monkeypatch)
            at = lines.index("■ Gate queue: 2")
            assert lines[at + 1].split()[:3] == ["1.", NAME, "land"], lines[at + 1]
            assert "2 open changes wait on it" in lines[at + 1] and "waited 0s" in lines[at + 1]
            assert lines[at + 2].split()[:3] == ["2.", "010-build", "normal"], lines[at + 2]
            assert sorted(p.name for p in where.glob("sdlc-factory-gate-*")) == before
            assert all(p.exists() for p in dead), "status removed a dead ticket"
        finally:
            for token, fd in tickets:
                factory._drop_ticket(where, token, fd)
    '''
    p.write_text(t)

    p = Path("tests/test_board.py")
    t = p.read_text()
    t += '''

    @pytest.mark.portable
    def test_the_board_shows_the_gate_queue(repo) -> None:
        """309 R16: `/state.json`'s `gate_queue` is the queue `status` lists, in order, `[]` for
        none; the board makes and removes no ticket, a dead one included, and the page draws it with
        `h()`, which sets `textContent`."""
        assert board.state(repo)["gate_queue"] == []
        common = _common(repo)
        dead = [common / factory.TICKET_NAME.format("1-dead"), common / factory.TICKET_LOCK.format("1-dead")]
        dead[0].write_text(json.dumps({"change": "009-gone", "level": "land", "dependents": 0,
                                       "pid": 1, "since": 1.0}), encoding="utf-8")  # fmt: skip
        dead[1].write_text("", encoding="utf-8")
        tickets = [factory._take_ticket(common, "001-reopen-drafts", "normal", 1),
                   factory._take_ticket(common, "002-draft-history", "land", 0)]  # fmt: skip
        try:
            before = sorted(p.name for p in common.glob("sdlc-factory-gate-*"))
            queue = board.state(repo)["gate_queue"]
            assert [(q["change"], q["level"], q["dependents"]) for q in queue] == [
                ("002-draft-history", "land", 0), ("001-reopen-drafts", "normal", 1)
            ], queue
            assert queue == sdlc.gate_queue(repo) or [q["change"] for q in queue] == [
                q["change"] for q in sdlc.gate_queue(repo)
            ]
            assert sorted(p.name for p in common.glob("sdlc-factory-gate-*")) == before
        finally:
            for token, fd in tickets:
                factory._drop_ticket(common, token, fd)
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        strip = re.search(r"function gateQueue\\(q\\) \\{(.*?)\\n\\}", page, re.S)
        assert strip and "h(" in strip.group(1) and "HTML" not in strip.group(1), "drawn by h()"
        assert "st.gate_queue" in page
    '''
    p.write_text(t)
    EOF
    grep -n "^ROOT\|^def _common\|^factory = \|^sdlc = \|^board = " tests/test_board.py
Exit: 0
Output:
    27:ROOT = Path(__file__).resolve().parent.parent
    37:sdlc = _load("sdlc_board_under_test", ROOT / "scripts" / "sdlc.py")
    38:factory = _load("factory_board_pins", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    39:board = sdlc._load_board()
    3782:def _common(root: Path) -> Path:

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    t = p.read_text()
    old = '''        assert queue == sdlc.gate_queue(repo) or [q["change"] for q in queue] == [
                q["change"] for q in sdlc.gate_queue(repo)
            ]
    '''
    new = '''        shown = [(q["change"], q["level"]) for q in sdlc.gate_queue(repo)]
            assert [(q["change"], q["level"]) for q in queue] == shown, "the list status shows"
    '''
    assert old in t
    t = t.replace(old, new)
    t = t.replace('''    dead = [common / factory.TICKET_NAME.format("1-dead"), common / factory.TICKET_LOCK.format("1-dead")]
    ''', '''    dead = [common / name.format("1-dead") for name in (factory.TICKET_NAME, factory.TICKET_LOCK)]
    ''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_gate_queue.py::test_status_shows_the_gate_queue tests/test_board.py::test_the_board_shows_the_gate_queue 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_gate_queue.py::test_status_shows_the_gate_queue - ValueErro...
    FAILED tests/test_board.py::test_the_board_shows_the_gate_queue - KeyError: '...
    2 failed in 1.76s

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    old = '''        if tildes and tildes[-1] == key:
                print(STATUS_TILDE)

        # Left out where releasing isn't set up and nothing has landed: most repos, most of the time.
    '''
    new = '''        if tildes and tildes[-1] == key:
                print(STATUS_TILDE)

        # The gates waiting for a slot (309 R15), in the order a freed slot goes to them; left out
        # with none waiting, which is most of the time.
        if queue := a.get("gate_queue"):
            print(f"\\n■ Gate queue: {len(queue)}")
            for i, q in enumerate(queue, 1):
                print(f"    {i}. {q['change']}  {q['level']}  {q['dependents']} open changes wait on "
                      f"it  waited {q['waited']}s")  # fmt: skip

        # Left out where releasing isn't set up and nothing has landed: most repos, most of the time.
    '''
    assert old in t
    t = t.replace(old, new)
    old = '''    a["setup"] = setup_nudge(root)
        a["update"] = update_nudge(root)
        print_status(a)
    '''
    new = '''    a["setup"] = setup_nudge(root)
        a["update"] = update_nudge(root)
        a["gate_queue"] = gate_queue(home)
        print_status(a)
    '''
    assert old in t
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_gate_queue.py::test_status_shows_the_gate_queue 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 1.34s

### Call 57

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py")
    t = p.read_text()
    old = '''        "seed_drafts": sdlc.factory_records.seed_drafts(home, now),
        }  # fmt: skip
    '''
    new = '''        "seed_drafts": sdlc.factory_records.seed_drafts(home, now),
            "gate_queue": sdlc.gate_queue(home),
        }  # fmt: skip
    '''
    assert old in t
    t = t.replace(old, new)
    old = '''opened read-only, never created, and the lock tried only when the state exists.
    '''
    new = '''opened read-only, never created, and the lock tried only when the state exists. `gate_queue` is
    the gates waiting for a slot, in the order a freed slot goes to them, as `status` lists them
    (`sdlc.gate_queue()`): each ticket lock opened read-only, and no ticket made or removed (309).
    '''
    assert old in t
    t = t.replace(old, new)
    p.write_text(t)

    p = Path("scripts/board.html")
    t = p.read_text()
    old = '''.autopilot-band a { color: var(--accent); }
    '''
    new = '''.autopilot-band a { color: var(--accent); }
    /* The gates waiting for a slot (309), in the order a freed slot goes to them. */
    .queue-strip { display: flex; flex-wrap: wrap; gap: 12px; padding: 6px 16px; color: var(--muted); }
    .queue-strip strong { color: inherit; }
    '''
    assert old in t
    t = t.replace(old, new)
    old = '''<div id="autopilot" class="autopilot-band" hidden></div>
    '''
    new = '''<div id="autopilot" class="autopilot-band" hidden></div>
    <div id="gate-queue" class="queue-strip" aria-label="Gate queue" hidden></div>
    '''
    assert old in t
    t = t.replace(old, new)
    old = '''let last = "";
    let lastBand = "";
    '''
    new = '''// The gate queue's strip (309), from `st.gate_queue` alone: each waiting gate in the order a freed
    // slot goes to it, its level, the open changes waiting on it, and its wait. Every node by h().
    function gateQueue(q) {
      if (!q || !q.length) return null;
      return h("div", { class: "queue-strip" }, h("strong", {}, `gate queue: ${q.length}`),
        ...q.map((g, i) => h("span", {},
          `${i + 1}. ${g.change} · ${g.level} · ${plural(g.dependents, "change")} waiting on it · waited ${dur(g.waited)}`)));
    }

    let last = "";
    let lastBand = "";
    let lastQueue = "";
    '''
    assert old in t
    t = t.replace(old, new)
    old = '''  // The register's count, and its view while it is open, follow every poll.
    '''
    new = '''  const strip = gateQueue(st.gate_queue);
      const queued = strip ? strip.textContent : "";
      if (queued !== lastQueue) {
        lastQueue = queued;
        $("gate-queue").replaceChildren(...(strip ? strip.childNodes : []));
        $("gate-queue").hidden = !strip;
      }
      // The register's count, and its view while it is open, follow every poll.
    '''
    assert old in t
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    grep -n "^function plural\|^function dur\|const plural\|const dur" scripts/board.html
Exit: 0
Output:
    473:function dur(seconds) {
    555:const plural = (n, word) => `${n} ${word}${n === 1 ? "" : "s"}`;

### Call 58

Command:
    uv run --group dev pytest -q -n 4 tests/test_board.py tests/test_board_browser.py tests/test_gate_queue.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 93%]
    ...............................                                          [100%]
    434 passed, 29 skipped in 53.13s

### Call 59

Command:
    uv run --group dev pytest -q -n 6 tests/test_feature_map.py tests/test_modules.py tests/test_windows.py tests/test_factory.py tests/test_registry.py tests/test_nothing_local.py tests/test_autopilot.py tests/test_sdlc.py 2>&1 | grep -E "FAILED|passed|failed" | head -20
Exit: 0
Output:
    690 passed in 37.17s

### Call 60

Command:
    grep -n "\bhold\b" docs/FEATURES.md docs/PROCESS.md plugins/factory/README.md docs/REFERENCE.md | head -20; grep -n "gate_jobs\|slot" plugins/factory/README.md docs/REFERENCE.md | head -30
Exit: 0
Output:
    plugins/factory/README.md:259:  before it takes a free slot, printing `NNN-slug: waiting for memory (the machine reports memory
    plugins/factory/README.md:279:  check` in the change's worktree, in a gate slot, its output and exit the command's. It records
    plugins/factory/README.md:653:gate_jobs = 1                              # the most gates running at once across every
    plugins/factory/README.md:655:                                           # and agent gets cores / gate_jobs in SDLC_CPUS
    plugins/factory/README.md:718:`mode`, `gate_jobs`, `[park]`, `[models]`, `[land]`, `[autopilot]` and `[ui]` are read from the base branch's copy of the
    plugins/factory/README.md:878:`_run_setup()`), each gate holding one of `gate_jobs` slots,
    docs/REFERENCE.md:231:`gate_jobs` (`.sdlc/factory.toml`, 1 by default), rounded down and never below 1. With
    docs/REFERENCE.md:232:`gate_jobs = 2` on 18 cores it is 9; with `gate_jobs = 1`, and for a hand gate without the
    docs/REFERENCE.md:245:So `gate_jobs` gates at once fill the machine once, not `gate_jobs` times. Before a factory gate
    docs/REFERENCE.md:246:takes a free slot it also reads the machine's memory pressure (macOS's kernel pressure level of
    docs/REFERENCE.md:249:slot go, prints `NNN-slug: waiting for memory (the machine reports memory pressure)` once, and
    docs/REFERENCE.md:250:reads again every 5 seconds. The slot wait and the memory wait share one clock, at most
    docs/REFERENCE.md:916:the hand gate shares the factory's gate slots (`gate_jobs`, read from the base branch's
    docs/REFERENCE.md:918:at once than that. A hand gate that finds every slot taken prints `NNN-slug: waiting for a gate
    docs/REFERENCE.md:919:slot (1 of 1 in use), up to 30 minutes`, and its wait is not in its `Seconds:`; when no slot comes
    docs/REFERENCE.md:920:free in 30 minutes it refuses with `no gate slot came free in 30 minutes (…): nothing was judged,
    docs/REFERENCE.md:922:memory pressure before it takes a free slot (*The machine's share*), printing `NNN-slug: waiting
    docs/REFERENCE.md:924:clock as its slot wait: still short of memory at its end, it refuses with `the machine stayed short
    docs/REFERENCE.md:927:slot and reads no memory.
    docs/REFERENCE.md:1568:`wait` (the slot wait and any memory wait before it, each attempt's `Waited:` line) as `n`, `median` and nearest-rank `p85`; an

### Call 61

Command:
    sed -n 246,262p plugins/factory/README.md; sed -n 914,928p docs/REFERENCE.md; grep -n "the one file core writes for the factory to read\|never upgrades a\|it never upgrades" AGENTS.md
Exit: 0
Output:
      pressure)` once, on the same `SLOT_WAIT` clock, which `Waited:` counts: past it, a build round's
      gate parks on `memory` and a landing's stops the train naming memory. A machine with no reading
      never waits. `docs/REFERENCE.md`, *The machine's share*.
    and `/sdlc:status` read the record (`· gate green` or `· gate red` on the change's line) only while
    it is current, and ship commits it with the change's folder. While `sdlc-factory` is enabled,
    the hand gate shares the factory's gate slots (`gate_jobs`, read from the base branch's
    `.sdlc/factory.toml`, 1 by default), so a hand gate and the factory's gates never run more checks
    at once than that. A hand gate that finds every slot taken prints `NNN-slug: waiting for a gate
    slot (1 of 1 in use), up to 30 minutes`, and its wait is not in its `Seconds:`; when no slot comes
    free in 30 minutes it refuses with `no gate slot came free in 30 minutes (…): nothing was judged,
    run it again`, exits 1, and leaves the record as it was. Like the factory's gate, it waits out
    memory pressure before it takes a free slot (*The machine's share*), printing `NNN-slug: waiting
    for memory (the machine reports memory pressure), up to 30 minutes` once, on the same 30-minute
    clock as its slot wait: still short of memory at its end, it refuses with `the machine stayed short
    of memory for 30 minutes: nothing was judged, run it again`, exits 1, and leaves the record as it
    was. Its check runs with `SDLC_CPUS`, its share of the machine. Without the factory it takes no
    slot and reads no memory.

    300:pinned), the one file core writes for the factory to read, and, at ship's yes alone, ticks a run's
    361:(`DECIDED_AUTOPILOT`, never `DECIDED`), `opened_by: autopilot` on an intent; it never upgrades a

### Call 62

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    t = p.read_text()
    old = """  pressure)` once, on the same `SLOT_WAIT` clock, which `Waited:` counts: past it, a build round's
      gate parks on `memory` and a landing's stops the train naming memory. A machine with no reading
      never waits. `docs/REFERENCE.md`, *The machine's share*.
    """
    new = """  pressure)` once, on the same `SLOT_WAIT` clock, which `Waited:` counts: past it, a build round's
      gate parks on `memory` and a landing's stops the train naming memory. A machine with no reading
      never waits. `docs/REFERENCE.md`, *The machine's share*.
    - **The gate queue.** A freed slot goes to the waiting gate first in line, never to whichever
      poller wins it. A waiting gate leaves a ticket beside the slot locks in the git common dir, and
      the line is ordered by level first: `land` (every `gate --land`, with or without `--build`),
      then `urgent`, then `normal` (a build round's gate, a `check`, a hand gate). Within a level, the
      change more open changes wait on (by `depends_on:` or a hold) goes first, then whoever has waited
      longest. A `normal` gate that has waited 30 minutes counts as `urgent`, so landings never starve
      builds. Nothing pre-empts a gate already running, a gate gone (its ticket's lock free) is
      skipped and cleared, and memory pressure holds the head of the line as it holds any gate. A
      waiting gate prints its place after its waiting line, and again when the place or the level
      changes: `NNN-slug: place 2 in line for a gate slot (normal; 1 open changes wait on it; waited
      40s)`. `sdlc.py status` lists the line under `Gate queue`, and the board shows it as a strip.
      To put a change's gates ahead of the other build rounds', run `factory.py urgent <NNN>` from a
      terminal, and `factory.py urgent <NNN> --clear` to take the mark away. The mark is kept in the git
      common dir, never in a tree, it is the person's alone, and it is refused under autopilot.
    """
    assert old in t
    p.write_text(t.replace(old, new))

    p = Path("docs/REFERENCE.md")
    t = p.read_text()
    old = """was. Its check runs with `SDLC_CPUS`, its share of the machine. Without the factory it takes no
    slot and reads no memory.
    """
    new = """was. Its check runs with `SDLC_CPUS`, its share of the machine. Without the factory it takes no
    slot and reads no memory. With it, the hand gate waits its turn in the factory's gate queue as a
    `normal` gate, ranked by the open changes waiting on its change and by how long it has waited,
    behind any landing's gate. It prints its place after its waiting line (`NNN-slug: place 2 in line
    for a gate slot (normal; 0 open changes wait on it; waited 12s)`), and `/sdlc:status` lists the
    whole line under `Gate queue` while any gate waits (`plugins/factory/README.md`, *The gate queue*).
    """
    assert old in t
    p.write_text(t.replace(old, new))
    EOF
    sed -n 296,304p AGENTS.md; sed -n 358,366p AGENTS.md
Exit: 0
Output:
    `yes, for the factory` and the hand gate. `factory.py` never imports `sdlc.py`, and `sdlc` only
    reads the files a run leaves in a change's folder, the base branch's `gate_jobs` and the gate slots'
    lock files, for the hand gate (`_hand_slot()`), and appends the hand gate's line to the
    factory's records ledger in the git common dir (`_vouch()`, its line `factory_records.py`'s copy,
    pinned), the one file core writes for the factory to read, and, at ship's yes alone, ticks a run's
    open defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`, 254), and
    reads the train's run lock, for the board
    (`train_run_held()`), autopilot's state and run lock in the git common dir (`AUTOPILOT_STATE`,
    `AUTOPILOT_RUN_LOCK`) and its run's report folder, `.sdlc/reports/autopilot/<id>/` (its costs,
    tell from its child.
    Its calls are always its own: `Sdlc-Landed: by=autopilot`, a third value beside `auto` and
    `person` that no reader folds into either, `→ decided by autopilot:` on the ledger
    (`DECIDED_AUTOPILOT`, never `DECIDED`), `opened_by: autopilot` on an intent; it never upgrades a
    change, moves a requirement, runs cases, reasks an agent, or runs a check the read-only list
    refuses, and it holds
    (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review] irreversible`
    and `sensitive`), the running plugin's own code whatever `guards` says (`own_paths()`), or a
    reply's `- CONTRACT:`/`- RELAX:` line, ends a run whose own code changes under it

### Call 63

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md")
    t = p.read_text()
    old = """lock files, for the hand gate (`_hand_slot()`), and appends the hand gate's line to the
    factory's records ledger in the git common dir (`_vouch()`, its line `factory_records.py`'s copy,
    pinned), the one file core writes for the factory to read, and, at ship's yes alone, ticks a run's
    """
    new = """lock files, for the hand gate (`_hand_slot()`), and appends the hand gate's line to the
    factory's records ledger in the git common dir (`_vouch()`, its line `factory_records.py`'s copy,
    pinned), and writes the hand gate's ticket in the gate queue there while it waits (`_hand_slot()`,
    309), the two files core writes for the factory to read, and reads the queue's tickets and the
    person's urgent marks, for the hand gate, `status` and the board (`gate_queue()`), and, at ship's
    yes alone, ticks a run's
    """
    assert old in t
    t = t.replace(old, new)
    old = """(`DECIDED_AUTOPILOT`, never `DECIDED`), `opened_by: autopilot` on an intent; it never upgrades a
    change, moves a requirement, runs cases, reasks an agent, or runs a check the read-only list
    refuses, and it holds
    """
    new = """(`DECIDED_AUTOPILOT`, never `DECIDED`), `opened_by: autopilot` on an intent; it never upgrades a
    change, moves a requirement, runs cases, reasks an agent, marks a change urgent in the gate queue
    (`cmd_urgent()`), or runs a check the read-only list refuses, and it holds
    """
    assert old in t
    t = t.replace(old, new)
    old = "of `gate_jobs` slots, locks in the git common dir, never `sdlc.lock`;"
    if old in t:
        t = t.replace(old, "of `gate_jobs` slots, locks in the git common dir, never `sdlc.lock`, given in the order\nof the gate queue (`queue_order()`: landings, then urgent, then dependents and the longest wait);")
    else:
        print("slot sentence not found")
    p.write_text(t)
    EOF
    grep -n "gate_jobs\` slots" AGENTS.md
Exit: 0
Output:
    344:of `gate_jobs` slots, locks in the git common dir, never `sdlc.lock`, given in the order

### Call 64

Command:
    sed -n 341,348p AGENTS.md | awk '{print length": "$0}'
Exit: 0
Output:
    97: restart's (`read_upgrade()`); `move` moves a Tier 2 requirement to the spec's Verification by one
    99: fixed edit of `spec.md`, only on the person's blocking answer starting `move R<n> to Verification`,
    96: the spec itself its record (`move_spec()`), so no agent edits an approved spec; a gate holds one
    88: of `gate_jobs` slots, locks in the git common dir, never `sdlc.lock`, given in the order
    121: of the gate queue (`queue_order()`: landings, then urgent, then dependents and the longest wait); a gate, build or accept
    94: record is read as a verdict only while the records ledger in the git common dir vouches for it
    49: (`vouched()`, `RECORDS_LEDGER`), which its writer
    94: appends to before it writes, so a record written in a worktree is never one; its WAIT approves

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md")
    t = p.read_text()
    old = """of `gate_jobs` slots, locks in the git common dir, never `sdlc.lock`, given in the order
    of the gate queue (`queue_order()`: landings, then urgent, then dependents and the longest wait); a gate, build or accept
    """
    new = """of `gate_jobs` slots, locks in the git common dir, never `sdlc.lock`, given in the gate queue's
    order (`queue_order()`: landings, then urgent, then dependents and the longest wait); a gate,
    build or accept
    """
    assert old in t
    p.write_text(t.replace(old, new))
    EOF
    uv run --group dev ruff format scripts/sdlc.py scripts/factory_records.py scripts/board.py plugins/factory/scripts/factory.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_board.py && uv run --group dev ruff check scripts plugins tests
Exit: 1
Output:
         |
    1467 | def read_urgent(text: str) -> set[str]:
    1468 |     """`factory.py`'s `read_urgent()`: the changes marked urgent, none for a file that won't read."""
         |                                                                                                     ^
    1469 |     try:
    1470 |         data = json.loads(text)
         |

    E501 Line too long (104 > 100)
       --> tests/test_gate_queue.py:370:101
        |
    368 |     dead = factory.TICKET_NAME.format("1-deadbeef")
    369 |     (common / dead).write_text(json.dumps({"change": "009-gone", "level": "land",
    370 |                                "dependents": 9, "pid": 1, "since": 1.0}), encoding="utf-8")  # fmt: skip
        |                                                                                                     ^^^^
    371 |     (common / factory.TICKET_LOCK.format("1-deadbeef")).write_text("", encoding="utf-8")
    372 |     with factory.gate_slot(root, 1, NAME) as (slot, waited):
        |

    Found 2 errors.

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    t = p.read_text()
    t = t.replace('''    """`factory.py`'s `read_urgent()`: the changes marked urgent, none for a file that won't read."""''',
    '''    """`factory.py`'s `read_urgent()`: the changes marked urgent; none when it won't read."""''')
    p.write_text(t)
    p = Path("tests/test_gate_queue.py")
    t = p.read_text()
    old = '''    dead = factory.TICKET_NAME.format("1-deadbeef")
        (common / dead).write_text(json.dumps({"change": "009-gone", "level": "land",
                                   "dependents": 9, "pid": 1, "since": 1.0}), encoding="utf-8")  # fmt: skip
        (common / factory.TICKET_LOCK.format("1-deadbeef")).write_text("", encoding="utf-8")
    '''
    assert old in t
    t = t.replace(old, '''    ticket = {"change": "009-gone", "level": "land", "dependents": 9, "pid": 1, "since": 1.0}
        (common / factory.TICKET_NAME.format("1-deadbeef")).write_text(json.dumps(ticket))
        (common / factory.TICKET_LOCK.format("1-deadbeef")).write_text("", encoding="utf-8")
    ''')
    p.write_text(t)
    EOF
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    380 files already formatted
    [This command modified 2 files you've previously read: scripts/factory_records.py, tests/test_gate_queue.py. Call Read before editing.]

### Call 67

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 309 2>&1 | tail -15
Exit: 0
Output:
            """214: a portable test runs on Windows, where text with no `encoding=` is cp1252: a template's
            `—` copied that way is the byte 0x97, which the script's UTF-8 read then refuses."""
            bad = _unencoded(test_file.read_text(encoding="utf-8"))
    >       assert bad == [], f"{test_file.name}: text read or written with no encoding at {bad}"
    E       AssertionError: test_gate_queue.py: text read or written with no encoding at [369]
    E       assert [369] == []
    E
    E         Left contains one more item: 369
    E         Use -v to get more diff

    tests/test_windows.py:311: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    FAILED tests/test_windows.py::test_every_portable_test_names_its_encoding[test_gate_queue.py]
    2 failed, 4905 passed, 30 skipped in 428.94s (0:07:08)

### Call 68

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses 2>&1 | grep -E "^E " | head -5
Exit: 0
Output:
    E       AssertionError: drop the argument:
    E         test_gate_queue.py: test_each_gate_asks_its_level: capsys
    E       assert ['test_gate_q...evel: capsys'] == []
    E
    E         Left contains one more item: 'test_gate_queue.py: test_each_gate_asks_its_level: capsys'

### Call 69

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_gate_queue.py")
    t = p.read_text()
    old = "def test_each_gate_asks_its_level(tmp_path, monkeypatch, capsys, how, level) -> None:"
    assert old in t
    t = t.replace(old, "def test_each_gate_asks_its_level(tmp_path, monkeypatch, how, level) -> None:")
    old = '    (common / factory.TICKET_NAME.format("1-deadbeef")).write_text(json.dumps(ticket))\n'
    assert old in t
    t = t.replace(old, '    dead = common / factory.TICKET_NAME.format("1-deadbeef")\n    dead.write_text(json.dumps(ticket), encoding="utf-8")\n')
    p.write_text(t)
    EOF
    uv run --group dev ruff check tests/test_gate_queue.py && uv run --group dev ruff format --check tests/test_gate_queue.py && uv run --group dev pytest -q tests/test_suite_shape.py tests/test_windows.py tests/test_gate_queue.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 44%]
    ........................................................................ [ 89%]
    .................                                                        [100%]
    161 passed in 69.89s (0:01:09)
    [This command modified 1 file you've previously read: tests/test_gate_queue.py. Call Read before editing.]

### Call 70

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/309-gate-slot-queue/plan.md")
    t = p.read_text()
    old = """- `scripts/factory_records.py`: core's copies"""
    new = """- `plugins/factory/scripts/factory.py`'s `_unlock()` (found while building): on POSIX it did
      nothing, leaving a flock to the descriptor's close, so a waiter that probed a slot and "let it
      go" kept holding it, and the queue deadlocked. It now unlocks with `LOCK_UN`; every other caller
      closes the descriptor right after, so nothing else changes. The hand gate uses `_slot_unlock()`,
      a copy in `sdlc.py`, and `closing.py`'s `_unlock()` is left alone.
    - `scripts/factory_records.py`: core's copies"""
    assert old in t
    p.write_text(t.replace(old, new, 1))
    Path(".sdlc/work/309-gate-slot-queue/notes.md").write_text("""# Notes

    - [ ] `closing.py`'s `_flock_unlock()` and `board.py`'s `_release()` are no-ops on POSIX, leaving
      a flock to the descriptor's close. That is right for every caller today, since each closes at
      once, but it is the trap 309 hit in `factory.py`'s `_unlock()`. Make it a real `LOCK_UN` the next
      time `closing.py` is touched for a reason of its own.
    """, encoding="utf-8")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 71

Command:
    uv run --group dev pytest -q -n 4 tests/test_gate_queue.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_hand_gate.py tests/test_board.py tests/test_modules.py tests/test_suite_shape.py tests/test_windows.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 16%]
    ..................................................s.sssssss............. [ 24%]
    ..........s..............................s...........................sss [ 33%]
    ssss................sssss..........s.......s......s.....s....s.......... [ 41%]
    ........................................................................ [ 49%]
    ........................................................................ [ 57%]
    .........................................ss............................. [ 66%]
    ........................................................................ [ 74%]
    ........................................................................ [ 82%]
    ........................................................................ [ 91%]
    ........................................................................ [ 99%]
    .....                                                                    [100%]
    840 passed, 29 skipped in 115.18s (0:01:55)

### Call 72

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && git status --short
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    381 files already formatted
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/board.html
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_hand_gate.py
    ?? .sdlc/work/309-gate-slot-queue/
    ?? tests/test_gate_queue.py

