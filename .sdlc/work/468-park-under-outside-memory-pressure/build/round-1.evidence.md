# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a858d9a2-e764-41f3-afa3-727f45f03f69
Task: build

### Call 1

Command:
    ls .sdlc/work/468-park-under-outside-memory-pressure/ && cat .sdlc/work/468-park-under-outside-memory-pressure/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    468-park-under-outside-memory-pressure: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 2

Command:
    git status --short && git log --oneline -3 && ls .sdlc/work/468-park-under-outside-memory-pressure/ && echo $SDLC_CPUS
Exit: 0
Output:
    ?? .sdlc/work/468-park-under-outside-memory-pressure/
    b737bd66 Close 464-machine-strip-reads-cpu-and-memory-alike
    7ff2a887 The Machine strip reads CPU and memory alike, on one line, with one bar as wide as its meter
    fbf28cf5 Close 463-owed-deploy-steps-and-card
    intent.md
    plan.md
    runs
    spec.md
    1

### Call 3

Command:
    wc -l plugins/factory/scripts/*.py scripts/sdlc.py scripts/factory_records.py scripts/board.html tests/test_machine.py tests/test_factory_park.py tests/test_unrun.py tests/test_modules.py tests/test_autopilot.py tests/test_metrics.py tests/test_board.py 2>&1; grep -n "_read_memory\|def memory_figures\|def memory_pressure\|MACHINE_READING\b =\|def _short_of_memory\|COMMAND_BUSY_EXIT =\|ROOM_LINE\|ROOM_WHAT\|ROOM_RE\|def _refused_for_room\|def unrun_reply\|def _take_hold\|def _busy\b\|BUSY_GLOB\|def _ticket_alive\|TASK_STEP =\|def cmd_agent\|def agent_hold\|PARKED_RE\|MEMORY_BUSY\|def _park_state\|FIGURES_TIMEOUT\|NO_MEMORY_READING\|def cmd_command_run\|def _claude\b\|def mended\|def reasked\|HOLD_NAME =\|def _hold_files\|def machine_slots" plugins/factory/scripts/factory.py
Exit: 0
Output:
    9895:def mended(folder: Path) -> set[tuple[str, int]]:
    9908:def reasked(folder: Path) -> set[tuple[str, int]]:
    10001:def _claude(
    10190:COMMAND_BUSY_EXIT = 75
    10191:# The one line `command-run` prints on stderr past that wait (R7), `what` one of `ROOM_WHAT`, and
    10194:ROOM_LINE = "{change}: {what} stayed short for {waited}s, so the command didn't run"
    10195:ROOM_WHAT = ("the machine's slots", "memory")
    10196:ROOM_RE = re.compile(
    10198:    + re.escape(ROOM_LINE)
    10200:    .replace(re.escape("{what}"), "(?:" + "|".join(map(re.escape, ROOM_WHAT)) + ")")
    10545:def agent_hold(
    10617:def cmd_command_run(
    10659:        what = ROOM_WHAT[1] if isinstance(e, MemoryWaitExpired) else ROOM_WHAT[0]
    10660:        print(ROOM_LINE.format(change=change, what=what, waited=f"{e.waited:g}"),
    10715:def _refused_for_room(call: dict) -> bool:
    10716:    """Whether a shell call exited `COMMAND_BUSY_EXIT` with `command-run`'s line (`ROOM_RE`):
    10718:    return call.get("exit") == COMMAND_BUSY_EXIT and bool(ROOM_RE.search(call.get("output") or ""))
    10721:def unrun_reply(calls: list[dict] | None, reply: str) -> str | None:
    11542:def cmd_agent(
    12036:    return any(_ticket_alive(p) for p in where.glob(BUSY_GLOB.format(change)))

### Call 4

Command:
    grep -n "def _try_lock\|def _unlock" -A22 plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    6208-    left to the descriptor's close."""
    6209-    if os.name == "nt":
    6210-        import msvcrt
    6211-
    6212-        os.lseek(fd, 0, os.SEEK_SET)
    6213-        msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
    6214-        return
    6215-    import fcntl
    6216-
    6217-    fcntl.flock(fd, fcntl.LOCK_UN)
    6218-
    6219-
    6220-# The queue for the slots (309). A step that waits leaves a ticket beside the slot locks: its
    6221-# content in `TICKET_NAME` (change, level, dependents, pid, since, and its `kind` and `weight`, the
    6222-# slots it waits to take, 355 R13) and its liveness in
    6223-# `TICKET_LOCK`, a lock held on an open descriptor as a slot is, taken before the content is
    6224-# written, so a ticket whose lock no process holds is a gate gone. A freed slot goes to the best
    6225-# live ticket by `queue_order()`: level (`QUEUE_LEVELS`), then dependents, then the longest wait.
    6226-# `urgent` is the person's alone, in `URGENT_FILE`, which only `factory.py urgent` writes; a
    6227-# `normal` ticket waiting `URGENT_AFTER` counts as urgent. `sdlc.py`'s hand gate, `status` and the

### Call 5

Command:
    grep -n "TASK_STEP\b\|TASK_STEP\[\|TASK_STEP)" plugins/factory/scripts/*.py | head -30; sed -n 9590,9600p plugins/factory/scripts/factory.py; grep -n "_busy(" plugins/factory/scripts/*.py | head; grep -n "park_stale\|park_now\|PARKED\b" plugins/factory/scripts/*.py scripts/*.py | grep -v "^.*#" | head -40
Exit: 0
Output:
    plugins/factory/scripts/factory.py:8048:        arg("--clear", action="store_true", help=f"remove an expired {PARKED.as_posix()}"),
    plugins/factory/scripts/parking.py:42:constant, regex and path this code reads (`factory_records.py`'s copies of `PARKED` and its regexes
    plugins/factory/scripts/parking.py:167:        f"PARKED: {fields['step']}", f"ROUND: {fields['round']}",
    plugins/factory/scripts/parking.py:177:    """`runs/parked.md`'s fields, or None when it doesn't open with `PARKED:` or lacks any key
    plugins/factory/scripts/parking.py:215:def park_now(root: Path, folder: Path, cfg: dict, now: datetime) -> dict | None:
    plugins/factory/scripts/parking.py:219:    path = folder / factory.PARKED
    plugins/factory/scripts/parking.py:247:    path = folder / factory.PARKED
    plugins/factory/scripts/parking.py:256:        why = f"couldn't vouch for {factory.PARKED.as_posix()}, so wrote nothing: {e}"
    plugins/factory/scripts/parking.py:284:    path = folder / factory.PARKED
    plugins/factory/scripts/parking.py:289:        park = park_now(root, folder, cfg, factory._clock())
    plugins/factory/scripts/parking.py:291:            why = f"{factory.PARKED.as_posix()} won't read: remove it by hand, then rerun"
    plugins/factory/scripts/parking.py:302:        park = park_now(root, folder, cfg, now)
    plugins/factory/scripts/run_state.py:258:    park, park_why, out["park_stale"] = _park_state(root, folder, cfg, built, waiting, now)
    plugins/factory/scripts/run_state.py:525:    path = folder / factory.PARKED
    plugins/factory/scripts/run_state.py:528:    rel = factory.PARKED.as_posix()
    scripts/board.py:557:            read(sdlc.factory_records.PARKED.as_posix(),
    scripts/factory_records.py:171:PARKED = Path("runs") / "parked.md"
    scripts/factory_records.py:172:PARKED_RE = re.compile(r"^PARKED: (gate)\s*$")
    scripts/factory_records.py:315:    """`runs/parked.md`'s fields, or None when it doesn't open with `PARKED:` or lacks any key
    scripts/factory_records.py:364:        text = (folder / PARKED).read_text(encoding="utf-8", errors="replace")

### Call 6

Command:
    sed -n 10930,10960p plugins/factory/scripts/factory.py; echo ----; sed -n 7985,8000p plugins/factory/scripts/factory.py; echo ---; sed -n 4840,4870p plugins/factory/scripts/factory.py; echo ---; sed -n 2560,2580p plugins/factory/scripts/factory.py
Exit: 75
Output:
    468-park-under-outside-memory-pressure: the machine's slots stayed short for 302.1s, so the command didn't run

### Call 7

Command:
    grep -n "def park_line\|park_line(" scripts/*.py scripts/board.html | head; grep -n "def machine_use\|def read_reading\|mem_wanted\|def _gb\|Machine" scripts/sdlc.py scripts/factory_records.py | head -40
Exit: 0
Output:
    scripts/board.py:935:            label = sdlc.park_line(entry["parked"]) if entry.get("parked") else "parked"
    scripts/sdlc.py:7327:def park_line(park: dict) -> str:
    scripts/sdlc.py:13854:        held, _, when = park_line(rec["parked"]).partition("; ")
    scripts/sdlc.py:4494:def machine_use(home: Path, trunk: str | None = None) -> dict:
    scripts/sdlc.py:6838:def _gb(size: int, whole: bool = False) -> str:
    scripts/sdlc.py:13912:        if r.get("mem_wanted") is not None and r.get("mem_has") is not None:
    scripts/sdlc.py:13913:            wanted, has = r["mem_wanted"], r["mem_has"]
    scripts/sdlc.py:13920:            f"\n■ Machine: {m['used']} of {m['slots']} slots in use ({kinds}); "
    scripts/sdlc.py:13923:            else f"\n■ Machine{cpu}"
    scripts/factory_records.py:2670:def read_reading(text: str) -> dict | None:
    scripts/factory_records.py:2676:    none: `mem_wanted`, a whole number of 0 or more; `mem_has`, of 1 or more; `mem_parts`, an
    scripts/factory_records.py:2689:        data.get(k) for k in ("mem_wanted", "mem_has", "mem_parts", "mem_critical")
    scripts/factory_records.py:2699:        "mem_wanted": wanted if _whole(wanted) and wanted >= 0 else None,
    scripts/factory_records.py:2783:def machine_use(text: str) -> list[dict]:

### Call 8

Command:
    grep -n "def _note_unrun\|def unrun_replies\|def unrun_problem\|def _record_mend\|def _unrecord_mend\|^MENDED\|^MEND_CAUSES\|def mend_round\|def verdict_mend\|def mend_problems\|def autonomy_counts\|def _failed\|UNRUN = \|^REASK\b\|^REASK =" plugins/factory/scripts/*.py scripts/factory_records.py scripts/metrics.py
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:704:def _failed(result: dict) -> str | None:
    plugins/factory/scripts/factory.py:2802:UNRUN = Path("runs") / "unrun"
    plugins/factory/scripts/factory.py:2818:def unrun_problem(rel: str, why: str) -> str:
    plugins/factory/scripts/factory.py:2839:def unrun_replies(root: Path, folder: Path) -> tuple[dict[str, str], str | None]:
    plugins/factory/scripts/factory.py:2859:def _note_unrun(root: Path, folder: Path, target: Path, why: str | None) -> None:
    plugins/factory/scripts/factory.py:4553:def _record_mend(folder: Path, rnd: int, role: str) -> str | None:
    plugins/factory/scripts/factory.py:4573:def _unrecord_mend(folder: Path, before: str | None) -> None:
    plugins/factory/scripts/factory.py:9602:MENDED = Path("runs") / "mended"
    plugins/factory/scripts/factory.py:9603:REASK = "reask"
    plugins/factory/scripts/factory.py:9608:MEND_CAUSES = Path("runs") / "mend-causes"
    plugins/factory/scripts/factory.py:9888:def mend_round(state: dict, role: str) -> int:
    plugins/factory/scripts/factory.py:9921:def verdict_mend(folder: Path, state: dict, role: str | None) -> bool:
    plugins/factory/scripts/factory.py:11290:def mend_problems(
    scripts/factory_records.py:69:MENDED = Path("runs") / "mended"
    scripts/factory_records.py:71:MEND_CAUSES = Path("runs") / "mend-causes"
    scripts/factory_records.py:191:UNRUN = Path("runs") / "unrun"
    scripts/factory_records.py:1562:def autonomy_counts(show, listing) -> dict | None:

### Call 9

Command:
    grep -n "MENDED\|reask\b\|== REASK\|\"reask\"" scripts/factory_records.py | head -20; grep -n "MENDED\|REASK" plugins/factory/scripts/*.py | grep -v "^.*:.*#" | head -40
Exit: 0
Output:
    plugins/factory/scripts/factory.py:10870:    builder = TASK_ROLE.get(task) == "builder" or (task in ("mend", REASK) and role == "builder")
    plugins/factory/scripts/factory.py:10951:    if task == REASK:
    plugins/factory/scripts/factory.py:11221:    if state["next"] != "stop" or state.get("way") != REASK or role not in state.get(REASK, []):
    plugins/factory/scripts/factory.py:11434:        if state["next"] != REASK or role not in state.get(REASK, []):
    plugins/factory/scripts/factory.py:11594:    if task in (REASK, "land-reask"):
    plugins/factory/scripts/factory.py:11595:        named = "verdicts" if task == REASK else "land-verdicts"
    plugins/factory/scripts/factory.py:11601:    if task == REASK and (role, mend_round(state, role)) in reasked(folder):
    plugins/factory/scripts/factory.py:11622:    mending = task in ("mend", "land-mend", REASK, "land-reask", "patch-mend")
    plugins/factory/scripts/factory.py:11643:    shooting = role in UI_REVIEWERS and task in ("review", "land-review", REASK, "land-reask")
    plugins/factory/scripts/factory.py:11647:    reviewing = ("review", "land-review", REASK, "land-reask")
    plugins/factory/scripts/factory.py:11682:    elif task in ("mend", REASK):
    plugins/factory/scripts/factory.py:11772:        if not resumed and task not in (REASK, "land-reask"):
    plugins/factory/scripts/factory.py:11779:        elif task in ("mend", REASK):
    plugins/factory/scripts/factory.py:11815:        if task in ("mend", REASK):
    plugins/factory/scripts/factory.py:11867:        kind = f" {REASK}" if task in (REASK, "land-reask") else ""
    plugins/factory/scripts/factory.py:11870:        with (folder / MENDED).open("a", encoding="utf-8", newline="\n") as f:
    plugins/factory/scripts/holding.py:649:    if start.get("restart") or start.get("upgraded") or start.get(factory.REASK):
    plugins/factory/scripts/landing.py:203:    path = folder / factory.MENDED
    plugins/factory/scripts/landing.py:212:    path = folder / factory.MENDED
    plugins/factory/scripts/landing.py:214:    want = [f"land-{n}", factory.REASK]

### Call 10

Command:
    sed -n 4553,4590p plugins/factory/scripts/factory.py; echo ----; grep -n 'task == "review"' plugins/factory/scripts/factory.py | head; echo ---; grep -n "flag\b\|\.flag\|machineLine\|m-mem\|m-age\|class: \"flag\"" scripts/board.html | head -30
Exit: 75
Output:
    468-park-under-outside-memory-pressure: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 11

Command:
    grep -n "memory_figures\|def test_.*read_memory\|MACHINE_READING\|_slot_dir" tests/test_machine.py | head -30
Exit: 0
Output:
    493:    return json.loads((_common(root) / factory.MACHINE_READING).read_text(encoding="utf-8"))
    496:def test_the_reading_keeps_the_memory_figures(tmp_path, monkeypatch) -> None:
    500:    monkeypatch.setattr(factory, "memory_figures", lambda: given)
    508:    monkeypatch.setattr(factory, "memory_figures", lambda: {**given, "critical": None})
    522:        monkeypatch.setattr(factory, "memory_figures", stand_in)
    537:    monkeypatch.setattr(factory, "memory_figures", lambda: _figures(ratio))
    1198:    """359 R5: each memory reading `machine_slots()` makes is kept in `MACHINE_READING`: the
    1209:    data = json.loads((_common(root) / factory.MACHINE_READING).read_text(encoding="utf-8"))
    1215:    return json.loads((_common(root) / factory.MACHINE_READING).read_text(encoding="utf-8"))
    2042:    monkeypatch.setattr(factory, "_slot_dir", lambda root: None)
    2172:        monkeypatch.setattr(factory, "_slot_dir", lambda root: None)

### Call 12

Command:
    grep -n "^def _repo\|^def _common\|^def _full\|portable" tests/test_machine.py | head; tail -30 tests/test_machine.py
Exit: 0
Output:
        assert (folder / factory.UNRUN).read_text(encoding="utf-8") == ""


    def test_an_unrun_mend_past_its_wait_spends_nothing(
        tmp_path, capsys, monkeypatch, slots_on
    ) -> None:
        """419 R11: with every slot held past `SLOT_WAIT`, the unrun mend runs no session and records
        no mend and no cause, so the next run of the same step waits again."""
        root = _pool(tmp_path, monkeypatch)
        folder = _unrun_round(root)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        calls = _real_session(monkeypatch, _mended_stream())
        with ExitStack() as stack:
            _hold_slots(stack, root, range(4))
            code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)
        assert code == 1 and "no agent session ran" in out["problem"], out
        assert calls == []
        assert not (folder / factory.MENDED).exists() and not (folder / factory.MEND_CAUSES).exists()
        out = _run(capsys, factory.cmd_verdicts, root, "008", None)[1]
        assert (out["way"], out["mend"]) == ("mend", ["code"]), out

### Call 13

Command:
    grep -n "def _repo\|def _common\|def _pool\b\|def _pool(" tests/*.py | head
Exit: 0
Output:
    tests/factory_helpers.py:258:def _report(root: Path, n: int, text: str) -> None:
    tests/test_archive.py:58:def _repo(tmp_path: Path, github: bool = True, trunk: str = "main") -> Path:
    tests/test_autopilot.py:38:def _common(root: Path) -> Path:
    tests/test_autopilot.py:883:def _repo(tmp_path: Path, toml: str = ENABLED) -> Path:
    tests/test_base_ci.py:41:def _repo(tmp_path: Path, config: str = '[archive]\ntarget = "github"\n[git]\npush = []\n',
    tests/test_board.py:4113:def _common(root: Path) -> Path:
    tests/test_bugs.py:68:def _repo(tmp_path: Path, *entries: str) -> Path:
    tests/test_cleanup.py:35:def _repo(tmp_path: Path, config: str) -> Path:
    tests/test_config_resolution.py:394:def _repo_on(root: Path, branch: str) -> Path:
    tests/test_decision_alternatives.py:42:def _report(root: Path, n: int, text: str) -> None:

### Call 14

Command:
    grep -n "^_repo\|^_common\|^def _repo\|^def _common\|_repo =\|_common =\|^from\|^import" tests/test_machine.py | head -20; sed -n 85,130p tests/test_machine.py
Exit: 0
Output:
        (warning,) = [w for w in factory.load_config(root)[1] if "gate_jobs is deprecated" in w]
        assert ".sdlc/factory.toml on main" in warning, warning
        assert "line 2: gate_jobs = 3   # two gates swapped" in warning, warning
        assert "[machine] slots" in warning and "1.16.0" in warning, warning
        _on_main(root, "\ngate_jobs = 1\n")
        (warning,) = [w for w in factory.load_config(root)[1] if "gate_jobs is deprecated" in w]
        assert "line 2: gate_jobs = 1" in warning, "a leading blank line still counts"
        assert "remove the line: 1 is the default" in warning, warning


    SDLC = _load("sdlc_machine_keys", ROOT / "scripts" / "sdlc.py")


    def test_factory_keys_match_the_factorys() -> None:
        """357 R1: core's `FACTORY_KEYS` holds each of the factory's `DEPRECATED_KEYS` as it is, keeps
        one the factory dropped only once its `until` has passed, and `gate_jobs` ends with its
        shim."""
        for key, entry in factory.DEPRECATED_KEYS.items():
            assert SDLC.FACTORY_KEYS.get(key) == entry, key
        manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))

### Call 15

Command:
    grep -n "^def \|^NAME\|^ROOT" tests/factory_helpers.py | head -40; grep -n "def _change" -A25 tests/factory_helpers.py | head -40
Exit: 0
Output:
    110-) -> Path:
    111-    root = tmp_path / "repo"
    112-    root.mkdir(parents=True)
    113-    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    114-    if config is not None:
    115-        (root / ".sdlc").mkdir()
    116-        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    117-    _git(root, "init", "-q", "-b", "main")
    118-    _git(root, "add", "-A")
    119-    _git(root, "commit", "-q", "-m", "init")
    120-    _git(root, "checkout", "-q", "-b", branch)
    121-    folder = root / ".sdlc" / "work" / NAME
    122-    folder.mkdir(parents=True)
    123-    (folder / "intent.md").write_text(INTENT.format(tier=tier, stage=stage), encoding="utf-8")
    124-    # Each as its writer leaves it, so the output checks (428) pass: a spec holds a requirement.
    125-    (folder / "spec.md").write_text(
    126-        "# 008 — spec.md\n\nWritten.\n\n## Requirements\n\nR1. It holds.\n", encoding="utf-8"
    127-    )
    128-    (folder / "plan.md").write_text("# 008 — plan.md\n\nWritten.\n", encoding="utf-8")
    129-    return root

### Call 16

Command:
    cat >> tests/test_machine.py <<'EOF'


    # ---------------------------------------------------------------- 468: the factory's own share


    MACOS_PS = """\
        0     0      0 kernel_task
        1     0  20480 /sbin/launchd
      300     1 8388608 /usr/sbin/examplecached
      301     1   4096 /Applications/Example App.app/Contents/MacOS/Example App Helper
      400     1   2048 /usr/bin/python3
      401   400 153600 /opt/bin/claude
      402   401   1024 /bin/zsh
    """
    LINUX_PS = """\
          1       0  10240 systemd
        900       1 524288 examplecached
       1000       1   4096 python3
       1001    1000  65536 claude
    """


    @pytest.mark.portable
    def test_processes_of_reads_a_macos_list() -> None:
        """468 R1: each line's pid, ppid, rss in bytes and the last part of `comm`, spaces kept."""
        found = factory.processes_of(MACOS_PS)
        assert len(found) == 7, found
        by_pid = {p["pid"]: p for p in found}
        assert by_pid[300] == {"pid": 300, "ppid": 1, "bytes": 8388608 * 1024, "name": "examplecached"}
        assert by_pid[301]["name"] == "Example App Helper", by_pid[301]
        assert by_pid[402] == {"pid": 402, "ppid": 401, "bytes": 1024 * 1024, "name": "zsh"}


    @pytest.mark.portable
    def test_processes_of_reads_a_linux_list() -> None:
        """468 R1: Linux's short names read as they are."""
        found = factory.processes_of(LINUX_PS)
        assert [(p["pid"], p["ppid"], p["name"]) for p in found] == [
            (1, 0, "systemd"), (900, 1, "examplecached"), (1000, 1, "python3"), (1001, 1000, "claude"),
        ]  # fmt: skip
        assert found[1]["bytes"] == 524288 * 1024


    @pytest.mark.portable
    def test_processes_of_skips_what_wont_parse() -> None:
        """468 R1: a bad line is skipped, never raised; text with no line that parses is None; a
        name loses its control characters and is cut to `PROCESS_NAME_CUT`."""
        text = "garbage\n  12  x  40 bad\n  13 1 -\n" + "  14 1 8 /bin/ok\n"
        assert [p["pid"] for p in factory.processes_of(text)] == [14]
        for none in ("", "garbage\nmore garbage\n", "  12 1\n", "PID PPID RSS COMM\n"):
            assert factory.processes_of(none) is None, none
        long = "  15 1 8 /bin/" + "e\x1b[31mx\x85" + "a" * 100 + "\n"
        (p,) = factory.processes_of(long)
        assert factory.PROCESS_NAME_CUT == 64 and len(p["name"]) == 64, p
        assert p["name"].startswith("e[31mx") and not factory.CONTROL_RE.search(p["name"]), p


    @pytest.mark.portable
    def test_memory_split_counts_a_roots_descendants_as_own() -> None:
        """468 R2: a root and every process under it are own, a grandchild included; the largest of
        the rest is outside, by name and bytes."""
        found = factory.processes_of(MACOS_PS)
        split = factory.memory_split(found, {400})
        assert split["own"] == (2048 + 153600 + 1024) * 1024, split
        assert split["outside"] == {"name": "examplecached", "bytes": 8388608 * 1024}, split
        # A root missing from the list adds nothing.
        assert factory.memory_split(found, {400, 99999})["own"] == split["own"]
        assert factory.memory_split(found, set())["own"] == 0


    @pytest.mark.portable
    def test_memory_split_never_names_pid_0_and_ties_go_to_the_lowest_pid() -> None:
        """468 R2: pid 0 is never outside, however large; a tie goes to the lowest pid; nothing left
        is None."""
        procs = [
            {"pid": 0, "ppid": 0, "bytes": 10**12, "name": "kernel_task"},
            {"pid": 9, "ppid": 1, "bytes": 500, "name": "second"},
            {"pid": 7, "ppid": 1, "bytes": 500, "name": "first"},
        ]
        assert factory.memory_split(procs, set())["outside"] == {"name": "first", "bytes": 500}
        assert factory.memory_split(procs[:1], set())["outside"] is None


    @pytest.mark.portable
    def test_memory_split_ends_on_a_ppid_cycle() -> None:
        """468 R2: a `ppid` cycle still ends, each process counted once."""
        procs = [
            {"pid": 5, "ppid": 6, "bytes": 100, "name": "a"},
            {"pid": 6, "ppid": 5, "bytes": 200, "name": "b"},
            {"pid": 7, "ppid": 7, "bytes": 50, "name": "c"},
        ]
        assert factory.memory_split(procs, {5, 7}) == {"own": 350, "outside": None}


    GB = 2**30


    def _reading(**over) -> dict:
        """A reading under pressure on a 16 GB machine, 8 GB outside, 1 GB the factory's own."""
        out = {"pressure": True, "mem_wanted": 18 * GB, "mem_has": 16 * GB, "mem_own": GB,
               "mem_outside": {"name": "examplecached", "bytes": 8 * GB}}  # fmt: skip
        return {**out, **over}


    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("over", "outside"),
        [
            ({}, True),
            ({"pressure": False}, False),
            ({"pressure": None}, False),
            # The factory's own gates hold most of it: freeing them would clear it.
            ({"mem_own": 10 * GB, "mem_outside": {"name": "x", "bytes": 3 * GB}}, False),
            # Freeing the factory's own leaves wanted under has.
            ({"mem_own": 3 * GB}, False),
            # One process outside holds no more than the whole factory.
            ({"mem_own": 3 * GB, "mem_wanted": 30 * GB, "mem_outside": {"name": "x", "bytes": 3 * GB}},
             False),
            # Linux PSI pressure with wanted under has.
            ({"mem_wanted": 12 * GB, "mem_own": 0}, False),
            ({"mem_wanted": None}, False),
            ({"mem_has": None}, False),
            ({"mem_own": None}, False),
            ({"mem_outside": None}, False),
            ({"mem_outside": {"name": "x"}}, False),
            ({"mem_own": True}, False),
        ],
    )
    def test_outside_pressure_table(over, outside) -> None:
        """468 R5: outside only under pressure, every figure read, wanted past has with the factory's
        own freed, and one outside process holding more than the factory."""
        assert factory.outside_pressure(_reading(**over)) is outside
        assert factory.outside_pressure(None) is False


    def test_factory_roots_are_the_live_holds_and_busy_locks(tmp_path) -> None:
        """468 R3: each live hold's token pid and each live busy lock's pid are roots; a dead one of
        either adds none."""
        root = _change(tmp_path)
        where = _common(root)
        hold = {"change": NAME, "kind": "gate", "step": "gate", "weight": 1, "slots": [0], "since": 1}
        token, fd = factory._take_hold(where, hold)
        assert token and token.split("-")[0] == str(os.getpid())
        (where / factory.HOLD_NAME.format("4242-deadbeef")).write_text(json.dumps(hold))
        (where / factory.HOLD_LOCK.format("4242-deadbeef")).write_text("")
        (where / factory.BUSY_NAME.format(NAME, "dead")).write_text("4343")
        try:
            assert factory._factory_roots(where) == {os.getpid()}
            os.close(fd)
            (where / factory.HOLD_LOCK.format(token)).unlink()
            assert factory._factory_roots(where) == set()
            with factory._busy(root, "008"):
                (lock,) = [p for p in where.glob(factory.BUSY_GLOB.format(NAME)) if p.read_text()
                           != "4343"]  # fmt: skip
                assert lock.read_text(encoding="utf-8") == str(os.getpid())
                assert factory._factory_roots(where) == {os.getpid()}
            assert factory._factory_roots(where) == set()
        finally:
            with __import__("contextlib").suppress(OSError):
                os.close(fd)


    def test_a_failed_pid_write_leaves_the_busy_lock_held(tmp_path, monkeypatch) -> None:
        """468 R3: a write that fails leaves the busy lock held, its file as it was."""
        root = _change(tmp_path)
        where = _common(root)
        real = os.write

        def fails(fd, data):
            raise OSError("disk full")

        monkeypatch.setattr(factory.os, "write", fails)
        with factory._busy(root, "008"):
            (lock,) = where.glob(factory.BUSY_GLOB.format(NAME))
            assert lock.read_text(encoding="utf-8") == "" and factory._ticket_alive(lock)
        monkeypatch.setattr(factory.os, "write", real)


    def test_both_take_holds_write_a_pid_token(tmp_path) -> None:
        """468 R3: `factory.py`'s and `sdlc.py`'s `_take_hold()` each name a hold `<pid>-<hex>`."""
        import inspect

        for source in (inspect.getsource(factory._take_hold), inspect.getsource(SDLC._take_hold)):
            assert 'token = <redacted> in source, source


    def _pressured(monkeypatch, pressure, procs) -> list[int]:
        """Stand-ins for the reading: `pressure`, the figures of `_reading()`, and `procs` as the
        process list, counting its calls."""
        calls = []
        monkeypatch.setattr(factory, "memory_pressure", lambda: pressure)
        figures = {"wanted": 18 * GB, "has": 16 * GB, "parts": {}, "critical": False}
        monkeypatch.setattr(factory, "memory_figures", lambda: figures)

        def listed():
            calls.append(1)
            if isinstance(procs, Exception):
                raise procs
            return procs

        monkeypatch.setattr(factory, "process_list", listed)
        return calls


    def test_the_reading_reads_no_processes_without_pressure(tmp_path, monkeypatch) -> None:
        """468 R4: with no pressure, `ps` never runs and the reading has no `mem_own`."""
        root = _repo(tmp_path)
        for pressure in (False, None):
            calls = _pressured(monkeypatch, pressure, factory.processes_of(MACOS_PS))
            assert factory._read_memory(_common(root)) is False
            assert calls == [] and "mem_own" not in _kept(root) and "mem_outside" not in _kept(root)


    def test_the_reading_keeps_the_split_under_pressure(tmp_path, monkeypatch) -> None:
        """468 R4: under pressure, with a list, `mem_own` and `mem_outside` are kept, the roots the
        factory's live steps; the kept dict is the caller's too."""
        root = _repo(tmp_path)
        procs = factory.processes_of(MACOS_PS)
        _pressured(monkeypatch, True, procs)
        monkeypatch.setattr(factory, "_factory_roots", lambda where: {400})
        assert factory._read_memory(_common(root)) is True
        kept = _kept(root)
        assert kept["mem_own"] == (2048 + 153600 + 1024) * 1024, kept
        assert kept["mem_outside"] == {"name": "examplecached", "bytes": 8388608 * 1024}, kept
        assert factory._LAST_READING["reading"] == kept


    def test_a_failed_process_list_changes_nothing_else(tmp_path, monkeypatch) -> None:
        """468 R4: a list that raises or reads None leaves the two fields out and the rest of the
        reading as it was, the step admitted all the same."""
        root = _repo(tmp_path)
        for procs in (None, OSError("no ps")):
            _pressured(monkeypatch, True, procs)
            assert factory._read_memory(_common(root)) is True
            kept = _kept(root)
            assert "mem_own" not in kept and "mem_outside" not in kept, kept
            assert kept["pressure"] is True and kept["mem_wanted"] == 18 * GB


    def test_process_list_runs_nothing_on_windows_or_under_the_switch(monkeypatch) -> None:
        """468 R4: on `win32`, or while `NO_MEMORY_READING` is `1`, `process_list()` runs nothing
        and gives None; a failing `ps` gives None, never a raise."""
        ran = []
        monkeypatch.setattr(factory.subprocess, "run", lambda *a, **k: ran.append(a) or 1 / 0)
        monkeypatch.delenv(factory.NO_MEMORY_READING, raising=False)
        monkeypatch.setattr(factory.sys, "platform", "win32")
        assert factory.process_list() is None and ran == []
        monkeypatch.setenv(factory.NO_MEMORY_READING, "1")
        monkeypatch.setattr(factory.sys, "platform", "darwin")
        assert factory.process_list() is None and ran == []
        monkeypatch.delenv(factory.NO_MEMORY_READING)
        assert factory.process_list() is None and len(ran) == 1, "a raise is no list"
        assert ran[0][0][0] == list(factory.PROCESS_LIST), ran


    def test_process_list_reads_ps(monkeypatch) -> None:
        """468 R4: on macOS and Linux, one `ps` with no shell and no stdin, in `FIGURES_TIMEOUT`."""
        seen = {}

        def run(argv, **kw):
            seen.update(argv=argv, **kw)
            return subprocess.CompletedProcess(argv, 0, LINUX_PS, "")

        monkeypatch.setattr(factory.subprocess, "run", run)
        monkeypatch.delenv(factory.NO_MEMORY_READING, raising=False)
        monkeypatch.setattr(factory.sys, "platform", "linux")
        assert [p["pid"] for p in factory.process_list()] == [1, 900, 1000, 1001]
        assert seen["argv"] == ["ps", "-A", "-o", "pid=,ppid=,rss=,comm="]
        assert seen["stdin"] is subprocess.DEVNULL and seen["timeout"] == factory.FIGURES_TIMEOUT
        assert "shell" not in seen and seen["encoding"] == "utf-8"
        monkeypatch.setattr(factory.subprocess, "run",
                            lambda argv, **kw: subprocess.CompletedProcess(argv, 1, LINUX_PS, ""))
        assert factory.process_list() is None, "a non-zero exit is no list"
    EOF
    grep -n "^SDLC\|^from factory_helpers\|    _change,\|NAME,$" tests/test_machine.py | head
Exit: 0
Output:
    21:from factory_helpers import (
    22:    NAME,
    25:    _change,
    121:SDLC = _load("sdlc_machine_keys", ROOT / "scripts" / "sdlc.py")

### Call 17

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "processes_of or memory_split or outside_pressure or factory_roots or pid_write or take_holds or reads_no_processes or keeps_the_split or failed_process_list or process_list" -p no:cacheprovider 2>&1 | tail -30
Exit: 0
Output:
            monkeypatch.setattr(factory.subprocess, "run", lambda *a, **k: ran.append(a) or 1 / 0)
            monkeypatch.delenv(factory.NO_MEMORY_READING, raising=False)
            monkeypatch.setattr(factory.sys, "platform", "win32")
            assert factory.process_list() is None and ran == []
            monkeypatch.setenv(factory.NO_MEMORY_READING, "1")
            monkeypatch.setattr(factory.sys, "platform", "darwin")
            assert factory.process_list() is None and ran == []
            monkeypatch.delenv(factory.NO_MEMORY_READING)
            assert factory.process_list() is None and len(ran) == 1, "a raise is no list"
    >       assert ran[0][0][0] == list(factory.PROCESS_LIST), ran
    E       AssertionError: [(['ps', '-A', '-o', 'pid=,ppid=,rss=,comm='],)]
    E       assert 'ps' == ['ps', '-A', '-o', 'pid=,ppid=,rss=,comm=']
    E        +  where ['ps', '-A', '-o', 'pid=,ppid=,rss=,comm='] = list(('ps', '-A', '-o', 'pid=,ppid=,rss=,comm='))
    E        +    where ('ps', '-A', '-o', 'pid=,ppid=,rss=,comm=') = factory.PROCESS_LIST

    tests/test_machine.py:4248: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_processes_of_skips_what_wont_parse - Asser...
    FAILED tests/test_machine.py::test_process_list_runs_nothing_on_windows_or_under_the_switch
    2 failed, 25 passed, 410 deselected in 1.83s

### Call 18

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "processes_of_skips" -p no:cacheprovider 2>&1 | grep -E "^E|Error" | head -20
Exit: 0
Output:
    E       AssertionError: {'pid': 15, 'ppid': 1, 'bytes': 8192, 'name': 'e[31mx'}
    E       assert (64 == 64 and 6 == 64)
    E        +  where 64 = factory.PROCESS_NAME_CUT
    E        +  and   6 = len('e[31mx')
    tests/test_machine.py:4050: AssertionError

### Call 19

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "processes_of or memory_split or outside_pressure or factory_roots or pid_write or take_holds or reads_no_processes or keeps_the_split or failed_process_list or process_list" -p no:cacheprovider 2>&1 | tail -3
Exit: 0
Output:
    ...........................                                              [100%]
    27 passed, 410 deselected in 18.95s

### Call 20

Command:
    grep -rn "setattr(factory, \"_claude\"" tests/*.py | head -5; grep -n "def _stand_in\|def _claude_stub\|def _fake_claude\|def _session" tests/factory_helpers.py tests/test_factory.py | head
Exit: 0
Output:
    tests/factory_helpers.py:482:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_autopilot.py:1907:    monkeypatch.setattr(factory, "_claude", claude)
    tests/test_autopilot.py:2037:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: started.append(argv))
    tests/test_autopilot.py:2113:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Done.\n"], None, None))
    tests/test_autopilot.py:3343:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [reply], None, None))
    ugrep: warning: tests/test_factory.py: No such file or directory

### Call 21

Command:
    cat >> tests/test_factory_park.py <<'EOF'


    # ---------------------------------------------------------------- 468: the agent park (R6–R9)


    GB = 2**30
    FIGURES = {"wanted": 18 * GB, "has": 16 * GB, "parts": {}, "critical": False}
    # Outside pressure: 8 GB in one process outside, the factory's own (pid 400) 1 GB.
    OUTSIDE_PROCS = [
        {"pid": 300, "ppid": 1, "bytes": 8 * GB, "name": "examplecached"},
        {"pid": 400, "ppid": 1, "bytes": GB, "name": "python3"},
    ]
    # The factory's own: its steps hold 10 GB, the largest outside 1 GB.
    OWN_PROCS = [
        {"pid": 300, "ppid": 1, "bytes": GB, "name": "examplecached"},
        {"pid": 400, "ppid": 1, "bytes": 10 * GB, "name": "python3"},
    ]


    def _memory(monkeypatch, pressure, procs=OUTSIDE_PROCS) -> None:
        """The agent's one reading: `pressure` the first time memory is read, then none, so a
        session that starts isn't held by a stand-in that never clears."""
        answers = iter([pressure])
        monkeypatch.setattr(factory, "memory_pressure", lambda: next(answers, None))
        monkeypatch.setattr(factory, "memory_figures", lambda: dict(FIGURES))
        monkeypatch.setattr(factory, "process_list", lambda: [dict(p) for p in procs])
        monkeypatch.setattr(factory, "_factory_roots", lambda where: {400})


    def _sessions(monkeypatch) -> list[list[str]]:
        """A stand-in `_claude()` whose builder reply passes, recording each argv it was given."""
        started = []

        def claude(argv, cwd):
            started.append(argv)
            reply = "Built it.\n\n## Evidence\n\n```\n$ ./check.sh\n```\n"
            return 0, [reply], None, None, [{"command": "./check.sh", "exit": 0, "why": None,
                                             "output": ""}]  # fmt: skip

        monkeypatch.setattr(factory, "_claude", claude)
        return started


    def _agent(root, capsys, task="build", role=None) -> tuple[int, dict]:
        return _run(capsys, factory.cmd_agent, root, "008", task, role, None)


    def test_agent_parks_under_outside_pressure(tmp_path, capsys, monkeypatch) -> None:
        """468 R6: under outside pressure `agent --task build` starts no session and writes nothing
        but the park: `PARKED: agent`, round 1, `OUTSIDE_BUSY`, vouched, the base branch's retry and
        deadline; it prints `parked` and exits 0."""
        root = _change(tmp_path, stage="build")
        folder = root / ".sdlc" / "work" / NAME
        _at(monkeypatch, T0)
        _memory(monkeypatch, True)
        started = _sessions(monkeypatch)
        monkeypatch.setattr(factory, "record_closes", lambda *a: (_ for _ in ()).throw(AssertionError))
        code, out = _agent(root, capsys)
        assert code == 0 and started == [], out
        park = out["parked"]
        assert (park["step"], park["round"]) == ("agent", 1), park
        assert (park["resource"], park["holder"]) == (
            factory.OUTSIDE_BUSY["resource"], factory.OUTSIDE_BUSY["holder"],
        ) == ("memory", "a process outside the factory")  # fmt: skip
        assert park["retry"] == _stamp(T0 + timedelta(minutes=5)), park
        assert park["deadline"] == _stamp(T0 + timedelta(minutes=60)), park
        path = _parked(root)
        text = path.read_text(encoding="utf-8")
        assert text.startswith("PARKED: agent\nROUND: 1\n") and factory.vouched(root, folder, path)
        assert "examplecached" not in text, "the process's name stays out of the record"
        for written in ("runs/builder.sessions", "runs/costs.jsonl", "runs/mended", "build/round-1.md"):
            assert not (folder / written).exists(), written


    def test_a_re_park_keeps_its_since_and_deadline(tmp_path, capsys, monkeypatch) -> None:
        """468 R6: a second agent park of the same round keeps the first's `SINCE` and deadline and
        counts the attempt."""
        root = _change(tmp_path, stage="build")
        _sessions(monkeypatch)
        _at(monkeypatch, T0)
        _memory(monkeypatch, True)
        first = _agent(root, capsys)[1]["parked"]
        _at(monkeypatch, T0 + timedelta(minutes=7))
        _memory(monkeypatch, True)
        again = _agent(root, capsys)[1]["parked"]
        assert (again["since"], again["deadline"]) == (first["since"], first["deadline"]), again
        assert again["attempts"] == 2 and again["retry"] == _stamp(T0 + timedelta(minutes=12))


    @pytest.mark.parametrize(
        "case", ["own", "none", "unread", "no-git", "spec"],
    )
    def test_agent_starts_as_today_otherwise(tmp_path, capsys, monkeypatch, case) -> None:
        """468 R7: pressure the factory's own steps account for, no pressure, no reading, no git
        common dir, or a task outside `TASK_STEP`: the session starts, and no park is written."""
        root = _change(tmp_path, stage="build" if case != "spec" else "design")
        started = _sessions(monkeypatch)
        if case == "own":
            _memory(monkeypatch, True, OWN_PROCS)
        elif case == "none":
            _memory(monkeypatch, False)
        elif case == "unread":
            _memory(monkeypatch, None)
        else:
            _memory(monkeypatch, True)
        if case == "no-git":
            monkeypatch.setattr(factory, "_slot_dir", lambda root: None)
        task = "spec" if case == "spec" else "build"
        _agent(root, capsys, task)
        assert len(started) == 1, f"{case}: no session started"
        assert not _parked(root).exists(), case


    def test_agent_removes_its_own_park_as_a_session_starts(tmp_path, capsys, monkeypatch) -> None:
        """468 R9: the session that starts once the pressure clears removes the agent park."""
        root = _change(tmp_path, stage="build")
        started = _sessions(monkeypatch)
        _at(monkeypatch, T0)
        _memory(monkeypatch, True)
        _agent(root, capsys)
        assert _parked(root).is_file()
        _at(monkeypatch, T0 + timedelta(minutes=6))
        _memory(monkeypatch, False)
        code, out = _agent(root, capsys)
        assert code == 0 and len(started) == 1, out
        assert not _parked(root).exists(), "a session that started left its park"


    def test_agent_never_removes_a_gate_park(tmp_path, capsys, monkeypatch) -> None:
        """468 R9: a gate's park (here a stale one, another round's) is the gate's to remove."""
        root = _change(tmp_path, stage="build")
        folder = root / ".sdlc" / "work" / NAME
        started = _sessions(monkeypatch)
        _at(monkeypatch, T0)
        cfg = factory.load_config(root)[0]
        busy = dict(factory.MEMORY_BUSY)
        factory.parking._gate_busy(root, folder, 5, busy, cfg, False)
        capsys.readouterr()
        _memory(monkeypatch, False)
        code, out = _agent(root, capsys)
        assert code == 0 and len(started) == 1, out
        assert _parked(root).read_text(encoding="utf-8").startswith("PARKED: gate\n")


    def test_verdicts_reads_an_agent_park_until_its_retry(tmp_path, capsys, monkeypatch) -> None:
        """468 R8: in front of round 1's build, the park names `parked` until its retry, then the
        build; past its deadline a stop whose way is `parked`."""
        root = _change(tmp_path, stage="build")
        _sessions(monkeypatch)
        _at(monkeypatch, T0)
        _memory(monkeypatch, True)
        _agent(root, capsys)
        out = _verdicts(root, capsys, T0 + timedelta(minutes=2))
        assert (out["next"], out["round"]) == ("parked", 1), out
        assert out["parked"]["step"] == "agent" and not out["park_stale"], out
        out = _verdicts(root, capsys, T0 + timedelta(minutes=5))
        assert (out["next"], out["round"]) == ("build", 1), out
        out = _verdicts(root, capsys, T0 + timedelta(minutes=61))
        assert (out["next"], out["way"]) == ("stop", "parked"), out
        assert any("parked past its deadline" in p for p in out["problems"]), out


    def test_an_agent_park_for_another_round_is_stale(tmp_path, capsys, monkeypatch) -> None:
        """468 R8: an agent park for another round, or in front of a step that starts no session, is
        passed over, and `verdicts --record` removes it."""
        root = _change(tmp_path, stage="build")
        folder = root / ".sdlc" / "work" / NAME
        _sessions(monkeypatch)
        _at(monkeypatch, T0)
        _memory(monkeypatch, True)
        _agent(root, capsys)
        text = _parked(root).read_text(encoding="utf-8").replace("ROUND: 1\n", "ROUND: 3\n")
        factory._vouch(root, folder, _parked(root), text)
        _parked(root).write_text(text, encoding="utf-8")
        out = _verdicts(root, capsys, T0 + timedelta(minutes=1))
        assert (out["next"], out["park_stale"]) == ("build", True), out
        # In front of the gate, which starts no session, round 1's park is stale too.
        _build_report(root, 1)
        _gate_config(root, "true")
        text = text.replace("ROUND: 3\n", "ROUND: 1\n")
        factory._vouch(root, folder, _parked(root), text)
        _parked(root).write_text(text, encoding="utf-8")
        out = _verdicts(root, capsys, T0 + timedelta(minutes=1), _head(root), record=True)
        assert (out["next"], out["park_stale"]) == ("gate", True), out
        assert not _parked(root).exists(), "verdicts --record left a stale agent park"


    def _head(root: Path) -> str:
        return _git(root, "rev-parse", "--short", "HEAD")
    EOF
    uv run --group dev pytest -q tests/test_factory_park.py -k "agent" -p no:cacheprovider 2>&1 | tail -15
Exit: 0
Output:
            the built-in open() function does.
            """
            if "b" not in mode:
                encoding = io.text_encoding(encoding)
    >       return io.open(self, mode, buffering, encoding, errors, newline)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-2657/test_an_agent_park_for_another0/repo/.sdlc/work/008-reopen-drafts/runs/parked.md'

    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_factory_park.py::test_agent_parks_under_outside_pressure - ...
    FAILED tests/test_factory_park.py::test_agent_removes_its_own_park_as_a_session_starts
    FAILED tests/test_factory_park.py::test_verdicts_reads_an_agent_park_until_its_retry
    FAILED tests/test_factory_park.py::test_an_agent_park_for_another_round_is_stale
    4 failed, 6 passed, 32 deselected in 31.84s

### Call 22

Command:
    grep -n "def _write_atomic" -A16 plugins/factory/scripts/factory.py; grep -n "^def emit" -A3 plugins/factory/scripts/factory.py
Exit: 0
Output:
    6400-    """Write `text` to `path` through a temp file in its directory and `os.replace()`, so a reader
    6401-    never meets it half written."""
    6402-    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".sdlc-factory-tmp-")
    6403-    os.close(fd)
    6404-    try:
    6405-        Path(tmp).write_text(text, encoding="utf-8", newline="\n")
    6406-        os.replace(tmp, path)
    6407-    except BaseException:
    6408-        Path(tmp).unlink(missing_ok=True)
    6409-        raise
    6410-
    6411-
    6412-def _take_ticket(
    6413-    where: Path, change: str, level: str, dependents: int, kind: str = "gate", weight: int = 1,
    6414-    turn: bool = True,
    6415-) -> tuple[str, int]:  # fmt: skip
    2095:def emit(out: dict, code: int = 0) -> int:
    2096-    print(json.dumps(out, indent=2, ensure_ascii=False))
    2097-    return code
    2098-

### Call 23

Command:
    uv run --group dev pytest -q tests/test_factory_park.py -p no:cacheprovider 2>&1 | tail -15
Exit: 0
Output:
    ..........................................                               [100%]
    42 passed in 16.97s

### Call 24

Command:
    cat >> tests/test_unrun.py <<'EOF'


    # ---------------------------------------------------------------- 468: memory held outside


    OUTSIDE = f"{NAME}: memory held outside the factory stayed short for 300s, so the command didn't run"
    OUTSIDE_CALL = ("uv run pytest -q", f"Exit code 75\n{OUTSIDE}", True)
    GB = 2**30
    OUTSIDE_READING = {
        "pressure": True, "mem_wanted": 18 * GB, "mem_has": 16 * GB, "mem_own": GB,
        "mem_outside": {"name": "examplecached", "bytes": 8 * GB},
    }  # fmt: skip


    @pytest.mark.parametrize(
        "reading, what",
        [
            (OUTSIDE_READING, "memory held outside the factory"),
            ({**OUTSIDE_READING, "mem_own": 10 * GB}, "memory"),
            (None, "memory"),
        ],
    )
    def test_command_run_names_memory_held_outside(tmp_path, capfd, monkeypatch, reading, what) -> None:
        """468 R11: a memory wait that runs out with its last reading outside the factory's own names
        it, `ROOM_WHAT`'s third value; otherwise `memory`, as before. The exit stays 75 and
        `ROOM_RE` reads every one."""
        root = _change(tmp_path)

        @contextmanager
        def full(*a, **k):
            raise factory.MemoryWaitExpired(300, reading)
            yield  # pragma: no cover

        monkeypatch.setattr(factory, "machine_slots", full)
        code = factory.cmd_command_run(root, NAME, "normal", None, "eval 'true'")
        assert code == factory.COMMAND_BUSY_EXIT
        err = capfd.readouterr().err.strip()
        assert err == f"{NAME}: {what} stayed short for 300s, so the command didn't run", err
        assert factory.ROOM_RE.search(err) and factory._refused_for_room({"exit": 75, "output": err})
        assert factory.ROOM_WHAT == ("the machine's slots", "memory", "memory held outside the factory")


    def test_the_wait_keeps_its_last_reading_for_the_line(tmp_path, monkeypatch) -> None:
        """468 R11: `machine_slots()`' memory wait gives up carrying the last reading it took."""
        root = _change(tmp_path)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.2)
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
        monkeypatch.setattr(factory, "memory_pressure", lambda: True)
        monkeypatch.setattr(factory, "memory_figures", lambda: {"wanted": 18 * GB, "has": 16 * GB,
                                                                 "parts": {}, "critical": False})
        monkeypatch.setattr(factory, "process_list", lambda: [
            {"pid": 300, "ppid": 1, "bytes": 8 * GB, "name": "examplecached"}])
        with pytest.raises(factory.MemoryWaitExpired) as e, factory.machine_slots(
            root, factory.machine_of(4), NAME, "agent"
        ):
            raise AssertionError("it ran under memory pressure")
        assert e.value.reading["mem_outside"]["name"] == "examplecached", e.value.reading
        assert factory.outside_pressure(e.value.reading)


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "results, marked",
        [
            ([OUTSIDE_CALL, OUTSIDE_CALL], True),
            ([OUTSIDE_CALL, REFUSED], False),
            ([OUTSIDE_CALL, STARVED], False),
            ([OUTSIDE_CALL, BARE_75], False),
        ],
    )
    def test_unrun_reply_marks_memory_held_outside(results, marked) -> None:
        """468 R12: every call refused for room carrying the outside line marks the reason
        (`OUTSIDE_MARK`); any other mix is today's reason, word for word."""
        got = factory.unrun_reply(_calls(*results), "UNRUN: tests\n")
        n = sum(1 for r in results if r is not BARE_75)
        want = f"{n} of {len(results)} commands refused for room"
        assert got == (f"{want}, {factory.OUTSIDE_MARK}" if marked else want), got
        assert factory.OUTSIDE_MARK == "memory held outside the factory"


    def _outside_session(monkeypatch, reply: str, *results) -> list[list[str]]:
        return _session(monkeypatch, reply, *results)


    def test_an_outside_unrun_reply_gets_one_fresh_review(tmp_path, capsys, monkeypatch) -> None:
        """468 R13: a reviewer unrun by memory held outside spends no mend: `verdicts` names `review`
        with the role missing, the review appends `<role> 1 outside` to `runs/mended` and files its
        reply over the unrun one; a second outside-unrun reply is today's mend. No reader counts the
        line as a mend or a reask."""
        root = _change(tmp_path)
        folder = root / FOLDER
        _build_report(root, 1)
        _review_all(root, capsys, monkeypatch, PASS, RAN, roles=FULL[1:])
        _session(monkeypatch, PASS, OUTSIDE_CALL)
        assert _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)[0] == 0
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"], out["missing"]) == ("review", 1, ["code"]), out
        assert out["problems"] == [] and out["mend"] == [], out
        # The fresh review is unrun by the same pressure again: the line is there, and it is a mend.
        _session(monkeypatch, PASS, OUTSIDE_CALL)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
        assert code == 0, out
        mended = folder / factory.MENDED
        assert mended.read_text(encoding="utf-8") == "code 1 outside\n"
        assert factory.mended(folder) == set() and factory.reasked(folder) == set()
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["code"]), out
        # The mend runs: its commands run, and the round reads.
        _session(monkeypatch, PASS, RAN)
        assert _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)[0] == 0
        assert mended.read_text(encoding="utf-8") == "code 1 outside\ncode 1\n"
        assert _verdicts(root, capsys)["next"] == "approve"


    def test_a_failed_fresh_review_takes_its_line_back(tmp_path, capsys, monkeypatch) -> None:
        """468 R13: a fresh review whose session fails removes its `outside` line again, so the rerun
        is still owed."""
        root = _change(tmp_path)
        folder = root / FOLDER
        _build_report(root, 1)
        _review_all(root, capsys, monkeypatch, PASS, RAN, roles=FULL[1:])
        _session(monkeypatch, PASS, OUTSIDE_CALL)
        _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "claude exited 1", None))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
        assert code == 1, out
        assert (folder / factory.MENDED).read_text(encoding="utf-8") == ""
        assert _verdicts(root, capsys)["missing"] == ["code"]


    def test_an_unrun_reply_not_outside_is_still_a_mend(tmp_path, capsys, monkeypatch) -> None:
        """468 R13: a reply unrun for slots, or for memory the factory holds, is today's mend."""
        root = _change(tmp_path)
        _build_report(root, 1)
        _review_all(root, capsys, monkeypatch, PASS, RAN, roles=FULL[1:])
        _session(monkeypatch, PASS, OUTSIDE_CALL, REFUSED)
        _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["code"]), out
    EOF
    uv run --group dev pytest -q tests/test_unrun.py -k "outside or keeps_its_last" -p no:cacheprovider 2>&1 | tail -12
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_unrun.py::test_command_run_names_memory_held_outside[reading0-memory held outside the factory]
    FAILED tests/test_unrun.py::test_command_run_names_memory_held_outside[reading1-memory]
    FAILED tests/test_unrun.py::test_command_run_names_memory_held_outside[None-memory]
    FAILED tests/test_unrun.py::test_the_wait_keeps_its_last_reading_for_the_line
    FAILED tests/test_unrun.py::test_unrun_reply_marks_memory_held_outside[results0-True]
    FAILED tests/test_unrun.py::test_unrun_reply_marks_memory_held_outside[results1-False]
    FAILED tests/test_unrun.py::test_unrun_reply_marks_memory_held_outside[results2-False]
    FAILED tests/test_unrun.py::test_unrun_reply_marks_memory_held_outside[results3-False]
    FAILED tests/test_unrun.py::test_an_outside_unrun_reply_gets_one_fresh_review
    FAILED tests/test_unrun.py::test_an_unrun_reply_not_outside_is_still_a_mend
    10 failed, 29 deselected in 4.29s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_unrun.py -p no:cacheprovider 2>&1 | tail -15
Exit: 0
Output:
            """
            if "b" not in mode:
                encoding = io.text_encoding(encoding)
    >       return io.open(self, mode, buffering, encoding, errors, newline)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-2660/test_a_failed_fresh_review_tak0/repo/.sdlc/work/008-reopen-drafts/runs/mended'

    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_unrun.py::test_command_run_names_memory_held_outside[reading0-memory held outside the factory]
    FAILED tests/test_unrun.py::test_command_run_names_memory_held_outside[reading1-memory]
    FAILED tests/test_unrun.py::test_command_run_names_memory_held_outside[None-memory]
    FAILED tests/test_unrun.py::test_an_outside_unrun_reply_gets_one_fresh_review
    FAILED tests/test_unrun.py::test_a_failed_fresh_review_takes_its_line_back - ...
    5 failed, 34 passed in 7.33s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_unrun.py -p no:cacheprovider -k "names_memory_held_outside or gets_one_fresh" 2>&1 | grep -E "^E |test_unrun.py:[0-9]+" | head -20
Exit: 0
Output:
    E       assert 0 == 75
    E        +  where 75 = factory.COMMAND_BUSY_EXIT
    tests/test_unrun.py:475: AssertionError
    E       assert 0 == 75
    E        +  where 75 = factory.COMMAND_BUSY_EXIT
    tests/test_unrun.py:475: AssertionError
    E       assert 0 == 75
    E        +  where 75 = factory.COMMAND_BUSY_EXIT
    tests/test_unrun.py:475: AssertionError
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'security': {'verdict': 'PASS', '...S', 'changes': [], 'preexisting': [], 'nits': []}}, 'complete': False, ...}], 'decision': None,
    E       assert ('stop', None, []) == ('review', 1, ['code'])
    E
    E         At index 0 diff: 'stop' != 'review'
    E         Use -v to get more diff
    tests/test_unrun.py:535: AssertionError

### Call 27

Command:
    cat > /tmp/468-probe.py <<'EOF'
    import sys
    sys.path.insert(0, "tests")
    EOF
    uv run --group dev pytest -q tests/test_unrun.py -p no:cacheprovider -k "gets_one_fresh" 2>&1 | grep -oE "'problems': \[[^]]*\]" | head -3
Exit: 0
Output:
    (Bash completed with no output)

### Call 28

Command:
    uv run --group dev pytest -q tests/test_unrun.py -p no:cacheprovider -k "gets_one_fresh" 2>&1 | grep -E "^E " | head -5
Exit: 0
Output:
    E       AssertionError: ["reviews/round-1/code.md: 1 of 1 commands refused for room, memory held outside the factory: its commands were refused for the machine's room, so its verdict isn't read"]
    E       assert ('stop', None, []) == ('review', 1, ['code'])
    E
    E         At index 0 diff: 'stop' != 'review'
    E         Use -v to get more diff

### Call 29

Command:
    grep -n "unrun_problem\|run\[\"unrun\"\]\|\"unrun\":" plugins/factory/scripts/*.py | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py:2724:                problems.append(unrun_problem(rel, unrun[rel]))
    plugins/factory/scripts/factory.py:2818:def unrun_problem(rel: str, why: str) -> str:
    plugins/factory/scripts/factory.py:3074:    run["unrun"] = unrun
    plugins/factory/scripts/factory.py:9794:                 "unrun": "", "decision": "",
    plugins/factory/scripts/landing.py:5032:            problem = factory.unrun_problem(rel, unrun[rel])
    plugins/factory/scripts/run_state.py:295:        if rel in run["unrun"] and reply.is_file():
    plugins/factory/scripts/run_state.py:296:            if factory.outside_unrun(run["unrun"][rel]) and (role, last["round"]) not in reruns:
    plugins/factory/scripts/run_state.py:298:            problem = factory.unrun_problem(rel, run["unrun"][rel])

### Call 30

Command:
    uv run --group dev pytest -q tests/test_unrun.py -p no:cacheprovider 2>&1 | grep -E "^E |passed|failed" | head -12
Exit: 0
Output:
    39 passed in 6.96s

### Call 31

Command:
    grep -n "autonomy_counts\|reask\b.*mended\|MENDED" tests/test_metrics.py | head -20
Exit: 0
Output:
    (Bash completed with no output)

### Call 32

Command:
    grep -rln "autonomy_counts" tests/ | head; grep -rn "def test.*reask.*count\|land-1 reask\|1 reask" tests/*.py | head -5
Exit: 0
Output:
    tests/test_ship_ledger.py
    tests/test_retro.py
    tests/test_factory_decisions.py
    tests/test_autopilot.py
    tests/test_modules.py
    tests/test_factory_agent.py:1844:        f.write(f"{role} 1 reask\n")
    tests/test_factory_agent.py:1889:def test_mend_and_reask_lines_are_counted_apart(tmp_path) -> None:
    tests/test_factory_agent.py:1894:    lines = ["builder 1", "code 2 reask", "behaviour land-1", "arbiter land-1 reask",
    tests/test_factory_agent.py:1942:    assert lines == ["builder 1", "builder 1 reask"]
    tests/test_factory_agent.py:1973:        f.write("builder 1 reask\n")

### Call 33

Command:
    sed -n 1,60p tests/test_metrics.py | grep -n "import\|_load\|^[A-Z_]* =" ; grep -n "def test_.*measure\|cmd_measure\|\"measure\"" tests/test_metrics.py | head -10
Exit: 0
Output:
    8:from __future__ import annotations
    10:import hashlib
    11:import importlib.util
    12:import json
    13:import re
    14:import subprocess
    15:from datetime import UTC, datetime, timedelta
    16:from pathlib import Path
    18:import pytest
    20:ROOT = Path(__file__).resolve().parents[1]
    21:_spec = importlib.util.spec_from_file_location("sdlc_metrics_test", ROOT / "scripts" / "metrics.py")
    22:metrics = importlib.util.module_from_spec(_spec)
    25:BRANCH = "012-reopen-drafts"
    26:OTHER = "013-draft-titles"
    27:SENTINEL = "words only the person typed"
    29:CFG = {"idle_minutes": 30, "stop_allowance": 1}
    1524:def test_a_cleared_escalation_still_measures_as_escalate(tmp_path: Path) -> None:

### Call 34

Command:
    grep -n "def _sdlc\|sdlc_mod\|_load_sdlc\|\.measure(\|def measure\|cmd_measure\|_step_measure" tests/test_metrics.py scripts/sdlc.py scripts/closing.py | head -20
Exit: 0
Output:
    tests/test_metrics.py:2669:    sdlc = _sdlc_module("sdlc_use_order")
    tests/test_metrics.py:2684:def _sdlc_module(name: str):
    tests/test_metrics.py:2736:    sdlc = _sdlc_module("sdlc_use_close")
    tests/test_metrics.py:2741:    def measured(case: str, files: dict) -> list[str]:
    scripts/closing.py:658:def measure_change(main: Path, branch: str, cfg: dict) -> tuple[dict, list[str]]:
    scripts/closing.py:1462:        landing = [("verify", _step_verify), ("measure", _step_measure), ("archive", _step_archive)]
    scripts/closing.py:1465:        landing = [("merge", _step_merge), ("verify", _step_verify), ("measure", _step_measure)]
    scripts/closing.py:1556:def _step_measure(c: _Close) -> str | None:

### Call 35

Command:
    grep -n "^def _change\|^INTENT\b\|^INTENT =" tests/factory_helpers.py; grep -n "conftest\|sys.path" tests/conftest.py | head -5; grep -n "^DECISION_FILE\|^LEDGER_FILE" scripts/factory_records.py
Exit: 0
Output:
    32:INTENT = """\
    104:def _change(
    59:DECISION_FILE = "decision.md"
    60:LEDGER_FILE = "decisions.md"

### Call 36

Command:
    cat >> tests/test_metrics.py <<'EOF'


    # ---------------------------------------------------------------- 468: memory held outside


    @pytest.mark.portable
    def test_an_outside_rerun_line_counts_as_no_mend_or_reask() -> None:
        """468 R13: `<role> <round> outside` in `runs/mended` is neither a mend nor a reask to the
        retrospective's counts."""
        sdlc = _sdlc_module("sdlc_outside_counts")
        records = sdlc.factory_records
        files = {
            records.DECISION_FILE: "DECISION: READY\n",
            records.MENDED.as_posix(): "code 1 outside\ncode 1\nbuilder 2 reask\n",
        }
        counts = records.autonomy_counts(files.get, lambda rel: "")
        assert counts["mends"] == {"build": 1, "landing": 0}, counts
        assert counts["roles"] == {"code": 1}, counts


    def test_process_names_stay_out_of_the_commit(tmp_path: Path, monkeypatch, capsys) -> None:
        """468 R16: an agent park and an outside-unrun record made under a stand-in process named
        `examplecached` leave that name in no file of the change's folder, nor in a trailer close's
        `measure` writes; the machine's reading, in the git common dir, alone holds it."""
        from factory_helpers import NAME, _change, _git, _run, factory

        name = "examplecached"
        gb = 2**30
        root = _change(tmp_path, stage="build")
        folder = root / ".sdlc" / "work" / NAME
        answers = iter([True])
        monkeypatch.setattr(factory, "memory_pressure", lambda: next(answers, None))
        monkeypatch.setattr(factory, "memory_figures", lambda: {"wanted": 18 * gb, "has": 16 * gb,
                                                                 "parts": {}, "critical": False})
        monkeypatch.setattr(factory, "process_list", lambda: [
            {"pid": 300, "ppid": 1, "bytes": 8 * gb, "name": name},
            {"pid": 400, "ppid": 1, "bytes": gb, "name": "python3"}])  # fmt: skip
        monkeypatch.setattr(factory, "_factory_roots", lambda where: {400})
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and out["parked"]["step"] == "agent", out
        reading = (factory._slot_dir(root) / factory.MACHINE_READING).read_text(encoding="utf-8")
        assert name in reading, "the reading names it, outside the tree"
        target = folder / "reviews" / "round-1" / "code.md"
        target.parent.mkdir(parents=True)
        target.write_text("UNRUN: tests\n", encoding="utf-8")
        factory._note_unrun(root, folder, target,
                            f"1 of 1 commands refused for room, {factory.OUTSIDE_MARK}")  # fmt: skip
        (folder / factory.MENDED).write_text("code 1 outside\n", encoding="utf-8")
        (folder / "decision.md").write_text("DECISION: READY\n", encoding="utf-8")
        for path in folder.rglob("*"):
            if path.is_file():
                assert name not in path.read_text(encoding="utf-8", errors="replace"), path
        _git(root, "add", "-A")
        _git(root, "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", "x")
        sdlc = _sdlc_module("sdlc_outside_names")
        cfg = sdlc.load_config(root)[0]
        cfg["metrics"]["transcripts"] = False
        lines = sdlc.closing.measure_change(root, NAME, cfg)[1]
        assert lines and not [ln for ln in lines if name in ln], lines
    EOF
    uv run --group dev pytest -q tests/test_metrics.py -k "outside_rerun_line or process_names" -p no:cacheprovider 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    2 passed, 262 deselected in 0.52s

### Call 37

Command:
    grep -n "MEMORY_BUSY\|PARKED_RE\|read_reading\|SLOT_BUSY\|ROOM_RE\|ROOM_WHAT" tests/test_modules.py scripts/factory_records.py scripts/sdlc.py plugins/factory/scripts/evidence.py | head -30
Exit: 0
Output:
    tests/test_modules.py:1418:    "PARKED", "PARKED_RE", "RESOURCE_RE", "HOLDER_RE", "RETRY_RE", "DEADLINE_RE", "ATTEMPTS_RE",
    tests/test_modules.py:1900:    park = {"PARKED", "PARKED_RE", "RESOURCE_RE", "HOLDER_RE", "RETRY_RE", "DEADLINE_RE",
    tests/test_modules.py:1972:    for name in ("SLOT_BUSY", "MEMORY_BUSY"):
    scripts/factory_records.py:172:PARKED_RE = re.compile(r"^PARKED: (gate)\s*$")
    scripts/factory_records.py:320:    step = PARKED_RE.match(lines[0]) if lines else None
    scripts/factory_records.py:2613:# on `SLOT_BUSY` or `MEMORY_BUSY`.
    scripts/factory_records.py:2622:SLOT_BUSY = {"resource": "gate slot", "holder": "another gate", "until": None}
    scripts/factory_records.py:2623:MEMORY_BUSY = {"resource": "memory", "holder": "other processes", "until": None}
    scripts/factory_records.py:2670:def read_reading(text: str) -> dict | None:
    scripts/sdlc.py:4501:    (`factory_records.read_reading()`), or None; and `rules`, the note for a `claude` newer than
    scripts/sdlc.py:4528:        out["reading"] = records.read_reading(
    scripts/sdlc.py:7330:    (`factory_records.SLOT_BUSY` or `MEMORY_BUSY`) says so in its own words (359 R9), so it never
    scripts/sdlc.py:7333:    for what, busy in (("slots", factory_records.SLOT_BUSY),
    scripts/sdlc.py:7334:                       ("memory", factory_records.MEMORY_BUSY)):  # fmt: skip

### Call 38

Command:
    grep -rn "read_reading\|mem_wanted" tests/test_sdlc.py tests/test_board.py tests/test_modules.py | head -20
Exit: 0
Output:
    tests/test_board.py:5230:MEM = {"mem_wanted": 38651612365, "mem_has": 32 * GiB, "mem_parts": PARTS}
    tests/test_board.py:5235:    return {"mem_wanted": round(32 * GiB * ratio), "mem_has": 32 * GiB, "mem_parts": {}, **more}

### Call 39

Command:
    grep -rln "mem_wanted\|read_reading" tests/ ; grep -n "def test.*mem\|def test.*Machine\|def test.*machine" tests/test_board.py | head -30
Exit: 0
Output:
    tests/test_unrun.py
    tests/test_board.py
    tests/test_machine.py
    tests/test_gate_queue.py
    2730:def test_a_train_member_shows_its_place_and_an_ejection(repo) -> None:
    4759:def test_reading_the_machine_writes_nothing(repo) -> None:
    4789:def test_reading_the_machine_opens_no_slot_lock(repo, monkeypatch) -> None:
    4812:def test_a_card_says_its_step_waits_for_the_machine(repo) -> None:
    4838:def test_the_machine_lines_are_built_as_text() -> None:
    4872:def test_the_strip_says_the_cpu_reading_beside_memory(repo, figures, said) -> None:
    4891:def test_a_park_on_the_machine_reads_apart_from_a_host_park(repo) -> None:
    5309:def test_the_strip_reads_cpu_and_memory_alike() -> None:
    6189:def test_a_machine_wait_is_one_line() -> None:

### Call 40

Command:
    grep -n "function machineLine" scripts/board.html; grep -n '\.flag\b\|"flag"\|flag"' scripts/board.html
Exit: 0
Output:
    1366:function machineLine(m, now) {
    230:.flag { font-size: 12px; color: var(--stop); margin-top: 6px; overflow-wrap: anywhere; }
    1176:  if (d.state === "failed") out.push(h("p", { class: "flag" }, d.line || "it failed"), h("p", {}, OWED_HINT));
    1234:  if (reg.problem) return [h("p", { class: "flag" }, reg.problem)];

### Call 41

Command:
    grep -rn "■ Machine" tests/*.py | head -8
Exit: 0
Output:
    tests/test_gate_queue.py:967:    [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
    tests/test_gate_queue.py:969:    assert line == (f"■ Machine: 3 of {slots} slots in use (gate 2, agent 1); "
    tests/test_gate_queue.py:987:    [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
    tests/test_gate_queue.py:1159:    [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
    tests/test_gate_queue.py:1161:    assert line == (f"■ Machine: 3 of {slots} slots in use (gate 2, agent 1); "
    tests/test_gate_queue.py:1190:    at = lines.index("■ Machine")
    tests/test_gate_queue.py:1198:    [at] = [i for i, ln in enumerate(lines) if ln.startswith("■ Machine:")]

### Call 42

Command:
    grep -n "^def _status\|^def _common\|^from\|^import\|^records\|^sdlc\b\|^sdlc =" -A6 tests/test_gate_queue.py | head -60; grep -n "^def _status\|^sdlc = \|^SDLC = \|^from factory_helpers" tests/test_sdlc.py | head
Exit: 0
Output:
    190-spec.loader.exec_module(factory)
    191-factory.gate_dependents = lambda root, change: int(sys.argv[5])
    192-one = factory.machine_of(1, 1)
    193-with factory.machine_slots(Path(sys.argv[2]), one, sys.argv[3], "gate", sys.argv[4]) as (slot, _):
    --
    206:def _common(root: Path) -> Path:
    207-    return Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    208-
    209-
    210-def _tickets(root: Path) -> list[Path]:
    211-    return sorted(_common(root).glob("sdlc-factory-gate-ticket-*"))
    212-
    --
    681:def _status(root: Path, capsys, monkeypatch) -> list[str]:
    682-    monkeypatch.chdir(root)
    683-    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    684-    capsys.readouterr()
    685-    sdlc.main()
    51:sdlc = _load()
    3675:def _status_text(root: Path, capsys, monkeypatch) -> str:

### Call 43

Command:
    grep -n "^def _repo" -A12 tests/test_sdlc.py | head -16
Exit: 0
Output:
    761:def _repo(tmp_path: Path, trunk: str = "main") -> Path:
    762-    """A real repo on `trunk` that ignores its change worktrees and commits work/. Any other
    763-    trunk is named in its config, since a repo with no `main` and no remote has no base."""
    764-    root = tmp_path / "repo"
    765-    root.mkdir()
    766-    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    767-    (root / "README.md").write_text("a repo\n", encoding="utf-8", newline="\n")
    768-    if trunk != "main":
    769-        (root / ".sdlc").mkdir(exist_ok=True)
    770-        (root / ".sdlc" / "config.toml").write_text(
    771-            f'[git]\nbase = "{trunk}"\n', "utf-8", newline="\n"
    772-        )
    773-    _git(root, "init", "-q", "-b", trunk)

### Call 44

Command:
    cat >> tests/test_sdlc.py <<'EOF'


    # ---------------------------------------------------------------- 468: the cause named


    GIB = 2**30
    CULPRIT = {"name": "examplecached", "bytes": round(8.1 * GIB)}


    def _machine_reading(root: Path, **fields) -> None:
        """The factory's last memory reading in `root`'s git common dir, read a minute ago."""
        common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir").strip())
        at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 60))
        reading = {"pressure": True, "at": at, "mem_wanted": 18 * GIB, "mem_has": 16 * GIB, **fields}
        path = common / sdlc.factory_records.MACHINE_READING
        path.write_text(json.dumps(reading), encoding="utf-8")


    @pytest.mark.portable
    def test_read_reading_keeps_the_factorys_own_and_the_culprit() -> None:
        """468 R14: `mem_own` a whole number of 0 or more, `mem_outside` a cleaned, cut name and a
        whole number of bytes; anything else None."""
        read = sdlc.factory_records.read_reading
        base = {"pressure": True, "at": "2026-12-19T10:00:00Z"}
        got = read(json.dumps({**base, "mem_own": GIB, "mem_outside": CULPRIT}))
        assert (got["mem_own"], got["mem_outside"]) == (GIB, CULPRIT), got
        dirty = {"name": "ex\x1bample\x85" + "c" * 100, "bytes": 5}
        got = read(json.dumps({**base, "mem_own": 0, "mem_outside": dirty}))
        assert got["mem_outside"] == {"name": ("example" + "c" * 100)[:64], "bytes": 5}, got
        for own, outside in ((-1, {"name": "", "bytes": 1}), (True, {"name": "x", "bytes": -1}),
                             (1.5, {"name": 3, "bytes": 1}), ("1", "examplecached"),
                             (None, {"name": "x"})):  # fmt: skip
            got = read(json.dumps({**base, "mem_own": own, "mem_outside": outside}))
            assert (got["mem_own"], got["mem_outside"]) == (None, None), (own, outside, got)
        got = read(json.dumps(base))
        assert (got["mem_own"], got["mem_outside"]) == (None, None)


    def test_status_names_the_culprit_under_pressure(tmp_path: Path, capsys, monkeypatch) -> None:
        """468 R14: while the last reading says pressure and names `mem_outside`, `status` prints its
        Machine section with nothing held, and under it the process and the factory's own share."""
        root = _repo(tmp_path)
        _machine_reading(root, mem_own=round(1.4 * GIB), mem_outside=CULPRIT)
        lines = _status_text(root, capsys, monkeypatch).splitlines()
        at = next(i for i, ln in enumerate(lines) if ln.startswith("■ Machine"))
        assert lines[at + 1] == (
            "    memory held by examplecached, 8.1 GB; the factory's own steps hold 1.4 GB"
        ), lines[at : at + 2]


    @pytest.mark.parametrize("reading", [
        {"pressure": False, "mem_own": GIB, "mem_outside": CULPRIT},
        {"pressure": True},
    ])  # fmt: skip
    def test_status_names_no_culprit_without_it(tmp_path: Path, capsys, monkeypatch, reading) -> None:
        """468 R14: no pressure, or no `mem_outside`, and the line isn't printed."""
        root = _repo(tmp_path)
        _machine_reading(root, **reading)
        text = _status_text(root, capsys, monkeypatch)
        assert "memory held by" not in text and "■ Machine" not in text, text


    def test_status_prints_no_control_character_of_a_name(tmp_path: Path, capsys, monkeypatch) -> None:
        """468 R14: a stand-in name carrying control characters reaches the terminal without them."""
        root = _repo(tmp_path)
        _machine_reading(root, mem_own=0, mem_outside={"name": "exa\x1b[2Jmple\x07", "bytes": GIB})
        text = _status_text(root, capsys, monkeypatch)
        assert "memory held by exa[2Jmple, 1.0 GB" in text, text
        assert "\x1b" not in text and "\x07" not in text
    EOF
    grep -n "^PARK_LINE\|^def _run_cards\|^def _text\|^def _nodes\|^MACHINE = " tests/test_board.py
Exit: 0
Output:
    2397:def _nodes(tree, tag: str | None = None) -> list[dict]:
    2407:def _text(tree) -> str:
    3864:PARK_LINE = (
    5166:def _run_cards(call: str, given: object) -> object:
    5217:MACHINE = {"slots": 10, "used": 8, "by_kind": {"gate": 7, "agent": 1},

### Call 45

Command:
    cat >> tests/test_board.py <<'EOF'


    # ---------------------------------------------------------------- 468: the cause named


    CULPRIT = {"name": "examplecached", "bytes": round(8.1 * GiB)}


    def _culprits(tree) -> list[dict]:
        return [n for n in _nodes(tree, "span") if n["attrs"].get("class") == "m-culprit"]


    @needs_node
    def test_machine_line_names_the_culprit() -> None:
        """468 R15: under pressure with `mem_outside`, the strip says who holds the memory in an
        `m-culprit` span after the memory figure, fresh or stale; without pressure, or without the
        culprit, no span. Built with `h()`, never from a string of HTML."""
        said = "memory held by examplecached, 8.1 GB; the factory's own steps hold 1.4 GB"
        culprit = {**_mem(1.1), "mem_own": round(1.4 * GiB), "mem_outside": CULPRIT}
        fresh, stale = _run_cards(
            "input.ages.map(a => machineLine(input.m, input.at + a))",
            {"m": {**MACHINE, "reading": {**MACHINE["reading"], **culprit, "pressure": True}},
             "at": READ_AT, "ages": [60, 7200]},
        )  # fmt: skip
        for tree in (fresh, stale):
            [span] = _culprits(tree)
            assert _text(span) == said, _text(span)
        assert _headline(fresh).endswith(f"mem 1.1× · {said}"), _headline(fresh)
        none = _strips([{**culprit, "pressure": False}, {**_mem(1.1), "pressure": True}])
        assert not any(_culprits(t) for t in none), "a span with no pressure or no culprit"
        body = re.search(r"function machineLine\(m, now\) \{(.*?)\n\}", _page_parts()[1], re.S)
        assert '"m-culprit"' in body.group(1) and "innerHTML" not in body.group(1)


    @pytest.mark.portable
    def test_an_agent_park_reads_as_memory_held_outside(repo) -> None:
        """468 R10: an agent's park says `memory held outside the factory` on the card and in
        `status`, never a host's resource nor a gate's wait."""
        when = {"retry": "2998-12-31T23:35:00Z", "deadline": "2999-01-01T00:00:00Z"}
        outside = {**sdlc.factory_records.OUTSIDE_BUSY, **when}
        assert sdlc.park_line(outside) == (
            "memory held outside the factory; retry 2998-12-31T23:35:00Z, deadline 2999-01-01T00:00:00Z"
        )
        assert sdlc.factory_records.PARKED_RE.match("PARKED: agent")
        folder = _run_at(repo, "parked")
        fields = {"step": "agent", "round": 1, "since": PARK_SINCE, "attempts": 1,
                  "resource": "memory", "holder": "a process outside the factory", **when}  # fmt: skip
        _write(folder / factory.PARKED, factory.parking.park_text(fields, []))
        card = _cards(repo)["016-draft-tags"]
        labels = [s.get("label") or "" for s in card["progress"]["steps"]]
        assert any(lb.startswith("memory held outside the factory;") for lb in labels), labels
    EOF
    uv run --group dev pytest -q tests/test_board.py tests/test_sdlc.py tests/test_modules.py -k "culprit or agent_park_reads or read_reading_keeps or machine_records_names" -p no:cacheprovider 2>&1 | grep -E "^E |passed|failed|FAILED" | head -20
Exit: 0
Output:
    E           ValueError: not enough values to unpack (expected 1, got 0)
    E       AttributeError: module 'sdlc_factory_records' has no attribute 'OUTSIDE_BUSY'
    E       KeyError: 'mem_own'
    E       StopIteration
    E           AttributeError: module 'factory_records_machine_pins' has no attribute 'OUTSIDE_BUSY'
    FAILED tests/test_board.py::test_machine_line_names_the_culprit - ValueError:...
    FAILED tests/test_board.py::test_an_agent_park_reads_as_memory_held_outside
    FAILED tests/test_sdlc.py::test_read_reading_keeps_the_factorys_own_and_the_culprit
    FAILED tests/test_sdlc.py::test_status_names_the_culprit_under_pressure - Sto...
    FAILED tests/test_modules.py::test_the_machine_records_names_stay_pinned - At...
    5 failed, 2 passed, 1127 deselected in 2.56s

### Call 46

Command:
    perl -0pi -e 's/OUTSIDE_NAME_CUT/PROCESS_NAME_CUT/g' scripts/factory_records.py && grep -n "PROCESS_NAME_CUT\|OUTSIDE_NAME_CUT" scripts/factory_records.py
Exit: 0
Output:
    2682:    string once its C0 and C1 control characters are dropped, cut to `PROCESS_NAME_CUT`, its
    2713:# The longest process name a reading keeps (468): `factory.py`'s `PROCESS_NAME_CUT`.
    2714:PROCESS_NAME_CUT = 64
    2721:    name = CONTROL_RE.sub("", value["name"])[:PROCESS_NAME_CUT]

### Call 47

Command:
    uv run --group dev pytest -q tests/test_board.py tests/test_sdlc.py tests/test_modules.py -k "culprit or agent_park_reads or read_reading_keeps or machine_records_names or every_shared_name" -p no:cacheprovider 2>&1 | grep -E "^E |passed|failed|FAILED" | head -20
Exit: 0
Output:
    8 passed, 1126 deselected in 1.93s

### Call 48

Command:
    uv run --quiet --script <path-to-clone>/scripts/sdlc.py accept --help 2>&1 | head -5; for s in 1 2; do awk -v n=$s 'BEGIN{c=0} /^```sh/{c++; if(c==n){f=1; next}} /^```/{f=0} f' .sdlc/work/468-park-under-outside-memory-pressure/checks.md > /tmp/468-check-$s.sh; sh /tmp/468-check-$s.sh; echo "check $s exit $?"; done
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] id

    positional arguments:
      id          the 3-digit id, e.g. 025

    missing in plugins/factory/README.md
    check 1 exit 1
    230:.flag { font-size: 12px; color: var(--stop); margin-top: 6px; overflow-wrap: anywhere; }
    1176:  if (d.state === "failed") out.push(h("p", { class: "flag" }, d.line || "it failed"), h("p", {}, OWED_HINT));
    1234:  if (reg.problem) return [h("p", { class: "flag" }, reg.problem)];
    check 2 exit 1

### Call 49

Command:
    grep -rn '"flag"\|\.flag\b\|flag\b' tests/test_board.py | head
Exit: 0
Output:
    tests/test_board.py:119:           "- [ ] D2 (builder round 2, default): keep the old flag\n")  # fmt: skip
    tests/test_board.py:917:    assert '"flag"' not in row, "283: no early-stop line is a red flag"
    tests/test_board.py:2226:    """457 R9: the card says what it waits on in its one row alone: no `needs you:`, `flag`,
    tests/test_board.py:2233:    for gone in ("needs you:", 'class: "flag"', 'class: "needs"', "stalled at", '"next: "',
    tests/test_board.py:3949:    assert '"mending" : "stopped"' not in page, "260: a mend is a state line, never a flag"
    tests/test_board.py:6452:     "flag", "Escalated · answer D2, D3 · confirm 2 defaults"),
    tests/test_board.py:6454:     "flag", "Escalated · read the escalation"),
    tests/test_board.py:6458:     "flag-check", "Escalated, answered · land it"),
    tests/test_board.py:6512:    an open escalation is the flag row, and once answered the flag-check row."""
    tests/test_board.py:6521:        "054-esc-row": ("flag", "Escalated · answer D3"),

### Call 50

Command:
    perl -pi -e 's/^\.flag \{ font-size: 12px;/.reg-problem, .deploy-failed { font-size: 12px;/; s/h\("p", \{ class: "flag" \}, d\.line/h("p", { class: "deploy-failed" }, d.line/; s/h\("p", \{ class: "flag" \}, reg\.problem\)/h("p", { class: "reg-problem" }, reg.problem)/' scripts/board.html && grep -n 'reg-problem\|deploy-failed' scripts/board.html
Exit: 0
Output:
    230:.reg-problem, .deploy-failed { font-size: 12px; color: var(--stop); margin-top: 6px; overflow-wrap: anywhere; }
    1176:  if (d.state === "failed") out.push(h("p", { class: "deploy-failed" }, d.line || "it failed"), h("p", {}, OWED_HINT));
    1234:  if (reg.problem) return [h("p", { class: "reg-problem" }, reg.problem)];

### Call 51

Command:
    grep -n -i "park" plugins/factory/README.md | head -20; grep -n "parks the change\|\[park\] exit\` parks\|parks the change on" AGENTS.md
Exit: 75
Output:
    468-park-under-outside-memory-pressure: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 52

Command:
    grep -n -i "park" plugins/factory/README.md | head -20; grep -n "parks the change" AGENTS.md
Exit: 0
Output:
    370:  same `SLOT_WAIT` clock, which `Waited:` counts: past it, a build round's gate parks on `memory`
    535:- **Parked on a host resource, with a deadline.** A host whose check needs something one change
    536:  at a time may use (a shared deployment, a database object) can say so: set `[park] exit` on the
    539:  minutes). The gate then records no attempt and **parks** the change in `runs/parked.md` until
    540:  a retry, with a deadline `[park] deadline` minutes after the first busy answer. `verdicts` names
    541:  `parked` until the retry, `gate` from it, and a `stop` whose way is `parked` from the deadline,
    542:  naming the holder; the supervisor waits with `factory.py park NNN --wait` in the background, and
    544:  changed the tree is a red attempt (`Tree: changed`), never a park. Which resources exist and how
    546:  `[park] exit` sees no change. The retry, the deadline, what ends a park and a busy landing gate
    547:  are `scripts/parking.py`'s docstring.
    683:| `gate` | `build` | the gate's attempt, green, red, or a busy answer that parks it | `GATE_TIMEOUT` (30 minutes) plus `SLOT_WAIT` (an hour) |
    694:| `parked` | `build` | its retry, when the gate runs again; its deadline, a `stop` | `[park] deadline` (60 minutes, at most a day) |
    699:| `stop` | `build` | its way: `ship` after an agent's commit, read it and ship it by hand; `mend`, the run's own `agent --task mend`, shown as `mending` and kept off Needs you until it replies; `reask` once that mend is used, your rerun
    971:  runs/parked.md                PARKED: gate, then what is held, by whom, since, the retry, the
    972:                                deadline and the attempts: a busy host's park, vouched as a gate
    1064:                                parked or rerun, the NEXT: step in a few words, a longer
    1077:                                restart, park and verdicts --record as it ends; advisory, never
    1156:[park]                                     # a host resource the check waits on, read from the
    1159:                                           # parks; 75 (EX_TEMPFAIL) is the one to use; 2-255,
    477:`[park] exit` parks the change on the resource it names until a retry,

### Call 53

Command:
    for s in 1 2; do awk -v n=$s 'BEGIN{c=0} /^```sh/{c++; if(c==n){f=1; next}} /^```/{f=0} f' .sdlc/work/468-park-under-outside-memory-pressure/checks.md > /tmp/468-check-$s.sh; sh /tmp/468-check-$s.sh; echo "check $s exit $?"; done
Exit: 0
Output:
    check 1 exit 1
    check 2 exit 0

### Call 54

Command:
    for s in 1 2; do awk -v n=$s 'BEGIN{c=0} /^```sh/{c++; if(c==n){f=1; next}} /^```/{f=0} f' .sdlc/work/468-park-under-outside-memory-pressure/checks.md > /tmp/468-check-$s.sh; sh /tmp/468-check-$s.sh; echo "check $s exit $?"; done; git status --short
Exit: 0
Output:
    check 1 exit 0
    check 2 exit 0
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/parking.py
     M plugins/factory/scripts/run_state.py
     M scripts/board.html
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_factory_park.py
     M tests/test_machine.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_sdlc.py
     M tests/test_unrun.py
    ?? .sdlc/work/468-park-under-outside-memory-pressure/

### Call 55

Command:
    grep -n -i "busy\|parked" plugins/factory/skills/build/SKILL.md | head -20; ls plugins/factory/skills/build/
Exit: 0
Output:
    171:`parked`: the park a host's busy answer left (`runs/parked.md`: its `resource`, `holder`, `retry`
    733:`parked` with `expired` true,** clear that park after the yes and before the first `verdicts`, so
    836:     A gate the host answered busy (the base branch's `[park] exit`), or that waited longer than
    837:     its bound for a slot, prints `verdict` `BUSY` and records no attempt: it parks the change
    838:     instead, and the next `verdicts` names `parked`.
    839:   - **`parked`**: the host's check said a resource it needs is held (`parked`: the `resource`,
    849:     Past the deadline, `verdicts` names a `stop` whose `way` is `parked`.
    1055:     **A stop whose `way` is `parked`** is a park past its deadline: report it, naming the
    1061:     in its shape, `reask` when that mend is used, `hand` when the reask is too, `parked` for a
    SKILL.md

### Call 56

Command:
    grep -n "def test.*_failed\|_failed(" tests/test_autopilot.py | head -10
Exit: 0
Output:
    (Bash completed with no output)

### Call 57

Command:
    grep -n "autopilot\._\|factory.autopilot\.\|^autopilot\b\|^def _load\|_failed" tests/test_autopilot.py | head -15
Exit: 0
Output:
    (Bash completed with no output)

### Call 58

Command:
    grep -n "autopilot" tests/test_autopilot.py | grep -v "^.*#" | grep -E "\.(run_step|run_all|_failed|_step)\b|\bAP\b|import|_load" | head -10; grep -n "run_all\|run_step" tests/test_autopilot.py | head -5
Exit: 0
Output:
    6:loop's steps go through `autopilot.run_step()`, which a test stands in for, as the train's own
    6:loop's steps go through `autopilot.run_step()`, which a test stands in for, as the train's own
    360:    monkeypatch.setattr(ap, "run_step", step)
    388:    monkeypatch.setattr(ap, "run_step", step)
    418:    monkeypatch.setattr(ap, "run_step", step)
    451:    monkeypatch.setattr(ap, "run_step", step)

### Call 59

Command:
    grep -n "_failed(\|def step_change\|def _build_step\|def advance\|\"parked\"" plugins/factory/scripts/autopilot.py | head -20
Exit: 0
Output:
    704:def _failed(result: dict) -> str | None:
    724:        if _failed(results[-1]):
    742:        failed = next((w for r in results if (w := _failed(r))), None)
    763:        "next", "round", "limit", "built", "decision", "way", "problems", "parked")}}  # fmt: skip
    764:    if nxt == "parked":
    766:        return {**out, "parked": reading.get("parked") or {}}
    796:        if _failed(results[-1]):
    814:        if why := _failed(result):
    822:            if why := _failed(results[-1]):
    843:    if why := _failed(results[-1]):
    950:        if why := _failed(result):
    1129:    if why := _failed(result):
    1329:            if _failed(result) or (result["out"] or {}).get("verdict") not in (None, "PASS"):
    1368:    if why := _failed(begin):
    1506:        if reading.get("next") not in ("decide", "handback", "done", "parked") and key == mine.get(
    1515:        park = got.get("parked") if reading.get("next") == "parked" else None
    1525:    failed = next((w for r in got.get("results") or [] if (w := _failed(r))), None)
    1715:        if why := _failed(result):

### Call 60

Command:
    grep -n "AUTOPILOT_STEPS\s*=\|^AUTOPILOT_STEPS\|\"build\": \[\|\"rework\": \[\|snapshot" plugins/factory/scripts/autopilot.py | head -20
Exit: 0
Output:
    90:AUTOPILOT_STEPS = {
    97:    "build": (("agent", "{num}", "--task", "build"), ("snapshot", "{num}", "--round", "{round}")),
    98:    "fix": (("agent", "{num}", "--task", "fix"), ("snapshot", "{num}", "--round", "{round}")),
    102:    "rework": (("agent", "{num}", "--task", "rework"), ("snapshot", "{num}", "--round", "{round}")),
    792:        if argv[0] == "snapshot":

### Call 61

Command:
    grep -n "def cmd_snapshot" -A40 plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    5176-@command(
    5177-    "snapshot",
    5178-    "hash what a round's build left, for the next",
    5179-    arg("id"),
    5180-    arg("--round", dest="round", type=int, required=True),
    5181-)
    5182-def cli_snapshot(root: Path, args) -> int:
    5183-    return cmd_snapshot(root, args.id, args.round)
    5184-
    5185-
    5186-def gate_path(folder: Path, n: int) -> Path:
    5187-    return folder / "build" / f"round-{n}.gate.md"
    5188-
    5189-
    5190-def build_hash(folder: Path, n: int) -> str:
    5191-    """Round `n`'s build as the gate judges it: its report and its snapshot together. A fix adds
    5192-    to the report and is snapshotted again, so it is always a new build, gated again."""
    5193-    digest = hashlib.sha256()
    5194-    for path in (folder / "build" / f"round-{n}.md", snapshot_path(folder, n)):
    5195-        digest.update(path.read_bytes() if path.is_file() else b"")

### Call 62

Command:
    grep -n "^ap = \|^ap=\|^    ap\b\|^from factory_helpers\|^ap\b" tests/test_autopilot.py | head -5; grep -n "def test.*parked\|\"parked\"" tests/test_autopilot.py | head -5
Exit: 0
Output:
    20:from factory_helpers import (
    35:ap = factory.autopilot
    3157:    ap.write_state(root, state)
    3432:    ap.apply_landing(tmp_path, state, got)
    2284:        ["build", {"next": "parked", "parked": park}, "gate", "review", "approve", "done"],
    2312:            {"next": "parked", "parked": soon},
    2313:            {"next": "stop", "way": "parked", "problems": [problem]},

### Call 63

Command:
    grep -n "^ap\b\|ap = factory\|= factory.autopilot" tests/test_autopilot.py | head -3
Exit: 0
Output:
    35:ap = factory.autopilot

### Call 64

Command:
    cat >> tests/test_autopilot.py <<'EOF'


    # ---------------------------------------------------------------- 468: an agent that parked


    def test_autopilot_reads_a_parked_agent_as_no_failure(tmp_path, monkeypatch) -> None:
        """468 R17: an `agent` that exited 0 printing `parked` started no session and is no failed
        step: `_failed()` gives None, the change isn't held, and its next reading is `verdicts`'."""
        park = {"step": "agent", "round": 1, "resource": "memory",
                "holder": "a process outside the factory", "retry": "2999-01-01T00:05:00Z",
                "deadline": "2999-01-01T01:00:00Z", "attempts": 1, "notes": []}  # fmt: skip
        parked = {"argv": ["agent", "008", "--task", "build"], "code": 0,
                  "out": {"change": "008-x", "task": "build", "round": 1, "parked": park}, "said": ""}
        assert ap._failed(parked) is None
        reading = {"next": "build", "round": 1, "built": 0, "decision": None}
        ran: list[list[str]] = []

        def step(main, argv, cwd):
            ran.append(list(argv))
            out = {"verdicts": reading, "agent": parked["out"]}.get(argv[0], {})
            return {"argv": list(argv), "code": 0, "out": out, "said": ""}

        monkeypatch.setattr(ap, "run_step", step)
        name = "008-x"
        state = {"changes": {name: {"worktree": str(tmp_path), "place": "building", "head": "abc"}}}
        got = ap.build_step(tmp_path, name, state["changes"][name], tmp_path, "008")
        assert any(a[:1] == ["agent"] for a in ran) and "hold" not in got, got
        held = []
        monkeypatch.setattr(ap, "hold", lambda main, st, n, why: held.append(why))
        monkeypatch.setattr(ap, "record_calls", lambda *a: None)
        ap.apply_change(tmp_path, state, name, got)
        assert held == [], held
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "parked_agent" -p no:cacheprovider 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    1 passed, 134 deselected in 29.41s

### Call 65

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py plugins/factory/scripts/parking.py plugins/factory/scripts/run_state.py scripts/sdlc.py scripts/factory_records.py tests/test_board.py tests/test_factory_park.py tests/test_machine.py tests/test_metrics.py tests/test_modules.py tests/test_sdlc.py tests/test_unrun.py tests/test_autopilot.py && uv run --group dev ruff check plugins/factory/scripts scripts tests
Exit: 1
Output:
    5 files reformatted, 8 files left unchanged
    E501 Line too long (158 > 100)
      --> plugins/factory/scripts/run_state.py:13:101
       |
    11 | …gent_park()`,
    12 | …tside the factory gets one fresh
    13 | …, before it spends its mend. What a round changed (`reworked()`) and a round only answers wrote
       |                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    14 | … It decides from the rounds alone,
    15 | …ed.md`, the vouched
       |

    Found 1 error.

### Call 66

Command:
    uv run --group dev ruff check plugins/factory/scripts scripts tests && uv run --group dev ruff format --check . && git diff --stat tests/test_unrun.py
Exit: 0
Output:
    E501 Line too long (159 > 100)
      --> plugins/factory/scripts/run_state.py:14:101
       |
    12 | …tside the factory gets one fresh
    13 | …, before it spends its mend. What
    14 | …`answer_round()`) are `factory.py`'s, since it reads them too. It decides from the rounds alone,
       |                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    15 | …ed.md`, the vouched
    16 | …
       |

    Found 1 error.

### Call 67

Command:
    uv run --group dev ruff check plugins/factory/scripts scripts tests && uv run --group dev ruff format --check .
Exit: 1
Output:
    E501 Line too long (157 > 100)
      --> plugins/factory/scripts/run_state.py:15:101
       |
    13 | …`, before it spends its mend. What
    14 | …(`answer_round()`) are
    15 | …ounds alone, reading no state file but `runs/mended`, the vouched `runs/parked.md`, the vouched
       |                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    16 | …
    17 | … whose session couldn't run its
       |

    Found 1 error.

### Call 68

Command:
    uv run --group dev ruff check plugins/factory/scripts scripts tests && uv run --group dev ruff format --check .
Exit: 1
Output:
    E501 Line too long (111 > 100)
      --> plugins/factory/scripts/run_state.py:17:101
       |
    15 | `factory.py`'s, since it reads them too. It decides from the rounds alone, reading no state file
    16 | but `runs/mended`, the vouched `runs/parked.md`, the vouched `runs/edited.md` (an agent's edit of
    17 | `decisions.md` or `spec.md`, a stop), the vouched `runs/unrun` (a reviewer reply whose session couldn't run its
       |                                                                                                     ^^^^^^^^^^^
    18 | commands for the machine's room, never counted, 419), the vouched `build/land-accept.md` and
    19 | whether `checks.md` exists (whether
       |

    Found 1 error.

### Call 69

Command:
    uv run --group dev ruff check plugins/factory/scripts scripts tests && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    427 files already formatted

### Call 70

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 468 > /tmp/468-check.log 2>&1; echo "exit $?"; tail -30 /tmp/468-check.log
Exit: 0
Output:
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_cpu_figures_when_well_formed[written8-got8]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_cpu_figures_when_well_formed[written9-got9]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_cpu_figures_when_well_formed[written10-got10]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_memory_figures_when_well_formed[written0-got0]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_memory_figures_when_well_formed[written1-got1]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_memory_figures_when_well_formed[written2-got2]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_memory_figures_when_well_formed[written3-got3]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_memory_figures_when_well_formed[written4-got4]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_memory_figures_when_well_formed[written5-got5]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_memory_figures_when_well_formed[written6-got6]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_memory_figures_when_well_formed[written7-got7]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_memory_figures_when_well_formed[written8-got8]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_memory_figures_when_well_formed[written9-got9]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_memory_figures_when_well_formed[written10-got10]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_memory_figures_when_well_formed[written11-got11]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_memory_figures_when_well_formed[written12-got12]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_memory_figures_when_well_formed[written13-got13]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_memory_figures_when_well_formed[written14-got14]
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - A...
    31 failed, 7220 passed, 69 skipped in 412.96s (0:06:52)

### Call 71

Command:
    grep -E "^FAILED" /tmp/468-check.log | head -5; grep -n -B2 -A25 "test_the_line_between_script_and_module_holds.parking. _" /tmp/468-check.log | grep -E "^[0-9]+-E " | head -10; grep -n -A30 "_ test_every_host_command_gets_child_env _" /tmp/468-check.log | grep -E "^[0-9]+-E " | head; grep -n -A40 "_ test_every_child_process_empties_the_memo _" /tmp/468-check.log | grep -E "^[0-9]+-E " | head
Exit: 0
Output:
    FAILED tests/test_land.py::test_every_module_cache_is_reset_or_named - Assert...
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[parking]
    FAILED tests/test_modules.py::test_every_host_command_gets_child_env - Assert...
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_cpu_figures_when_well_formed[written0-got0]
    166-E       AssertionError: factory.py calls these in parking.py; they should stay: ['_agent_busy', 'drop_agent_park']
    167-E       assert not ['_agent_busy', 'drop_agent_park']
    189-E       AssertionError: these start a child without child_env(): ['factory.py:7668 in process_list']
    190-E       assert not ['factory.py:7668 in process_list']
    1348-E       AssertionError: a child process the memo isn't emptied for: ['factory.py:process_list']
    1349-E       assert ['factory.py:process_list'] == []
    1350-E
    1351-E         Left contains one more item: 'factory.py:process_list'
    1352-E         Use -v to get more diff

### Call 72

Command:
    grep -n "_gate_busy\|memory_figures\|figures_of\|MACHINE_FIGURES\|_READING" tests/test_modules.py tests/test_git_reads.py tests/test_land.py | head -20; grep -n -A12 "_ test_no_test_takes_a_fixture_it_never_uses _" /tmp/468-check.log | grep -E "^[0-9]+-E " | head -5; grep -n -A20 "_ test_every_module_cache_is_reset_or_named _" /tmp/468-check.log | grep -E "^[0-9]+-E " | head -5
Exit: 0
Output:
    tests/test_modules.py:97:CI_READING_NAMES = {
    tests/test_modules.py:121:    "ci_reading": CI_READING_PY,
    tests/test_modules.py:252:    "park_now", "_gate_busy", "cmd_park",
    tests/test_modules.py:303:        CI_READING_PY,
    tests/test_modules.py:306:        CI_READING_NAMES,
    tests/test_modules.py:428:        pytest.param(SDLC_PY, CI_READING_PY, CI_READING_NAMES, id="ci_reading"),
    tests/test_modules.py:499:    doc = _module_doc(CI_READING_PY)
    tests/test_modules.py:523:    for modvar, path in (("updates", UPDATES_PY), ("ci_reading", CI_READING_PY),
    tests/test_modules.py:858:        pytest.param(CI_READING_PY, "sdlc", id="ci_reading"),
    tests/test_modules.py:938:# `memory_figures` runs `vm_stat` and `sysctl`, as `memory_pressure` runs `sysctl` (464).
    tests/test_modules.py:940:    "memory_pressure", "memory_figures", "_stop", "_sdlc", "run_step", "_run_one", "_run_group",
    tests/test_modules.py:1962:    machine = {"HOLD_NAME", "HOLD_LOCK", "HOLD_GLOB", "MACHINE_READING", "MACHINE_WAITS",
    tests/test_git_reads.py:207:    ("factory.py", "memory_figures"): "the platform's memory figures (464), no git",
    138-E       AssertionError: drop the argument:
    139-E         test_machine.py: test_both_take_holds_write_a_pid_token: <redacted>
    120-E       AssertionError: reset it in in_process.RESET, or name why not in EXEMPT
    121-E       assert [('factory.py...AST_READING')] == []
    122-E
    123-E         Left contains one more item: ('factory.py', '_LAST_READING')
    124-E         Use -v to get more diff

### Call 73

Command:
    grep -n "_READING\|EXEMPT = \|RESET = " tests/test_land.py tests/in_process.py 2>/dev/null | head
Exit: 0
Output:
    tests/in_process.py:50:RESET = (
    tests/in_process.py:62:EXEMPT = {
    tests/in_process.py:68:    "_READING": "cleared by `_read_memory()` before each memory reading it keeps",

### Call 74

Command:
    grep -n "def test_the_reading_gives_its_cpu_figures_when_well_formed\|def test_the_reading_gives_its_memory_figures_when_well_formed" -B40 tests/test_gate_queue.py | grep -n "mem_critical\|got\b\|NO_MEM\|= {" | head -20
Exit: 0
Output:
    20:1048-CPU = {"load": 11.7, "cores": 10, "stalled": False}
    24:1052-    ("written", "got"),
    41:1069:def test_the_reading_gives_its_cpu_figures_when_well_formed(written, got) -> None:
    43:1074-    assert records.read_reading(text) == {"pressure": False, "at": AT, **got, **NO_MEM}
    50:1081-NO_MEM = {"mem_wanted": None, "mem_has": None, "mem_parts": None, "mem_critical": None}
    51:1082-PARTS = {"in_use": 17711104000, "compressed": 20725760000, "compressor": 11272192000,
    53:1084-MEM = {"mem_wanted": 38651612365, "mem_has": 34359738368, "mem_parts": PARTS,
    54:1085-       "mem_critical": False}  # fmt: skip
    58:1089-    ("written", "got"),
    61:1092-        ({**MEM, "mem_wanted": 0, "mem_has": 1, "mem_critical": True},
    62:1093-         {**MEM, "mem_wanted": 0, "mem_has": 1, "mem_critical": True}),
    64:1095-        ({}, NO_MEM),
    79:1110-        ({**MEM, "mem_critical": "yes"}, {**MEM, "mem_critical": None}),
    80:1111-        ({**MEM, "mem_critical": 1}, {**MEM, "mem_critical": None}),
    83:1114:def test_the_reading_gives_its_memory_figures_when_well_formed(written, got) -> None:

### Call 75

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" -p no:cacheprovider tests/test_gate_queue.py tests/test_modules.py tests/test_git_reads.py tests/test_land.py tests/test_suite_shape.py tests/test_machine.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 86%]
    ........................................................................ [ 93%]
    ................................................................         [100%]
    1000 passed in 313.82s (0:05:13)

### Call 76

Command:
    uv run --group dev ruff format --check . && uv run --group dev ruff check .
Exit: 0
Output:
    428 files already formatted
    All checks passed!

### Call 77

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 468
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/468-park-under-outside-memory-pressure/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it run

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 78

Command:
    sh /tmp/468-check-1.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 79

Command:
    sh /tmp/468-check-2.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 80

Command:
    git log --oneline -1 && git status --short
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/parking.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/board.html
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/in_process.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_park.py
     M tests/test_gate_queue.py
     M tests/test_git_reads.py
     M tests/test_machine.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_sdlc.py
     M tests/test_unrun.py
    ?? .sdlc/work/468-park-under-outside-memory-pressure/

### Call 81

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_park.py tests/test_unrun.py
Exit: 0
Output:
    ........................................................................ [ 88%]
    .........                                                                [100%]
    81 passed in 22.81s

### Call 82

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_machine.py tests/test_sdlc.py tests/test_board.py tests/test_metrics.py tests/test_autopilot.py -k "processes_of or memory_split or outside_pressure or factory_roots or pid_write or take_holds or reads_no_processes or keeps_the_split or failed_process_list or process_list or culprit or agent_park_reads or read_reading_keeps or outside_rerun_line or process_names or parked_agent"
Exit: 0
Output:
    ....................................                                     [100%]
    36 passed, 1766 deselected in 1.96s

