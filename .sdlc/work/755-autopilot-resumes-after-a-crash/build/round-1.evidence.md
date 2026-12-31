# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c6ab4901-e8e5-4e30-9533-e34917550b2e
Task: build

### Call 1

Command:
    ls .sdlc/work/755-autopilot-resumes-after-a-crash/ && cat .sdlc/work/755-autopilot-resumes-after-a-crash/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    The person's own checks, which nothing unattended can run (a paid run and the desktop app):

    - Begin a small real run here (a low `--usd` and `--hours`).
    - Set the Desktop scheduled task from the skill's lines.
    - End the loop's process by hand and see the next tick append a line to `loop.log`, with `--summary` showing `running: true`.
    - Close the session that started the loop and see it keep running.
    - `--cancel`, and see the next tick answer `ended`.
    - On a Windows machine, the same detached start.

    **Boundaries.**

    - **Always:** `--resume` answers in one `said` line and exits 0 whenever it has nothing to do. It reads the state, the run lock and the busy locks without changing them. The only process it starts is `factory.py autopilot --run`.
    - **Asks first:** nothing. `--resume` has no WAIT of its own, because the run's yes already covers what it carries on, and only the person's own scheduled task or hand runs it.
    - **Never:** begins a run, reopens one that has ended, writes the run's state, starts a loop while a step of the stopped one still works, creates or edits a scheduled task, proposes an allow rule, or writes outside the repo and its git comm

    ?? .sdlc/work/
    6b13a098 Close 777-three-repeated-pieces-said-once
    baea49d2 The held-entry rename and the cost rows are each read by one function, and a check that can't matter is gone
    90926044 Close 778-tests-catch-what-they-miss-today

### Call 2

Command:
    wc -l plugins/factory/scripts/autopilot.py tests/test_autopilot.py plugins/factory/skills/autopilot/SKILL.md && ls .sdlc/work/755-autopilot-resumes-after-a-crash/runs && grep -n "^def \|^[A-Z_]* = " plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    2044:def cancelled(main: Path) -> bool:
    2049:def run_loop(main: Path) -> int:
    2063:def _run_loop(main: Path) -> int:
    2131:def end_reason(state: dict) -> str:
    2145:def hand_back(main: Path, state: dict) -> None:
    2168:def end_run(main: Path, state: dict, extra: dict | None = None) -> int:
    2184:TRAIN_WAYS_ON = ["/sdlc-factory:land finishes it", "train --stop puts every change not landed back"]
    2187:def end_stopped(main: Path, state: dict) -> int:
    2203:def register_moved(main: Path, state: dict) -> dict | None:
    2219:def summary(main: Path, state: dict) -> dict:
    2249:def plan_lines(plans: list[dict]) -> list[str]:
    2266:def write_summary(main: Path, state: dict) -> Path:
    2354:DEPLOY_STOPPED = "a landing's deploy stopped the run"
    2357:def preview_question(
    2397:LOCAL_LANDS = "lands the rest in batches as by=autopilot"
    2401:PR_LANDS = (
    2407:def own_line(main: Path) -> str:
    2416:def preview(main: Path, bounds: dict, goal_arg: str | None = None) -> dict:
    2508:def begin_refusals(main: Path, bounds: dict, cfg: dict) -> list[str]:
    2540:def cmd_autopilot(

### Call 3

Command:
    sed -n 1,70p plugins/factory/scripts/autopilot.py && sed -n 160,360p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        left = datetime.strptime(mine["retry"], TIME_FORMAT).replace(tzinfo=UTC) - _now()
        return left.total_seconds() if left.total_seconds() > 0 else None


    def _stamp(when: datetime | None = None) -> str:
        return (when or _now()).strftime(TIME_FORMAT)


    def _since(stamp: str) -> float:
        """Seconds since `stamp`."""
        then = datetime.strptime(stamp, TIME_FORMAT).replace(tzinfo=UTC)
        return (_now() - then).total_seconds()


    # ---------------------------------------------------------------- the register's candidates


    def status_items(main: Path) -> tuple[list[dict], str | None]:
        """`sdlc.py status --json`'s `next_up` items, through the `sdlc.py` of the factory's own
        version, or why they can't be read (`status_read()`, without the direction)."""

### Call 4

Command:
    sed -n 860,890p plugins/factory/scripts/autopilot.py && sed -n 2040,2210p plugins/factory/scripts/autopilot.py && sed -n 2500,2605p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
                if held or where is None:
                    return factory.emit({"refusals": ["no autopilot --run is under way"]}, 1)
            (where / AUTOPILOT_CANCEL).write_text("cancel\n", encoding="utf-8", newline="\n")
            return factory.emit({"state": "cancelling", "after": "the steps in flight"})
        state = read_state(main)
        if mode == "summary":
            if state is None:
                return factory.emit({"refusals": ["no autopilot run to summarise"]}, 1)
            with autopilot_lock(main) as held:
                return factory.emit({"running": not held, **summary(main, state)})
        with autopilot_lock(main) as held:
            if not held:
                return factory.emit({"refusals": [UNDER_WAY]}, 1)
            if state is None:
                return factory.emit({"refusals": ["no autopilot run: --begin it first"]}, 1)
            if state.get("ended"):
                # An ended run, a cancelled one included, is never run again (729 D5): its bounds were
                # approved for it alone, and a train it left is the person's, never its own to land.
                return factory.emit({"refusals": [ENDED_RUN]}, 1)
            return run_loop(main)

### Call 5

Command:
    F=plugins/factory/scripts/factory.py; grep -n "def busy_live\|def _busy\|BUSY_STEPS\|def loop_env\|def take_markers\|def _own_group\|TRAIN_RUN_ENV =\|AUTOPILOT_RUN_ENV =\|\"--summary\"\|\"--cancel\"\|def _ticket_alive\|FACTORY_SCRIPT =\|def child_env\|def autopilot_running" $F plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:17689:    `BUSY_STEPS` about a change holds its busy lock for its whole run (`_busy()`), so every real
    plugins/factory/scripts/factory.py:17697:    with _busy(root, ident) if about and args.cmd in BUSY_STEPS else nullcontext():
    plugins/factory/scripts/autopilot.py:134:    "cancel": ("train", "--cancel"),
    plugins/factory/scripts/factory.py:7639:def _ticket_alive(lock: Path) -> bool:
    plugins/factory/scripts/factory.py:7655:BUSY_STEPS = ("agent", "gate", "check", "precheck")
    plugins/factory/scripts/factory.py:7681:def _busy(root: Path, ident: str) -> Iterator[None]:
    plugins/factory/scripts/factory.py:7841:AUTOPILOT_RUN_ENV = "SDLC_FACTORY_AUTOPILOT_RUN"
    plugins/factory/scripts/factory.py:7856:def take_markers() -> None:
    plugins/factory/scripts/factory.py:7868:def loop_env() -> dict[str, str]:
    plugins/factory/scripts/factory.py:7874:def autopilot_running(root: Path) -> bool:
    plugins/factory/scripts/factory.py:8016:def child_env(cpus: int | None = None) -> dict[str, str]:
    plugins/factory/scripts/factory.py:8078:def _own_group() -> dict:
    plugins/factory/scripts/factory.py:13454:def busy_live(root: Path, change: str) -> bool | None:
    plugins/factory/scripts/factory.py:13605:FACTORY_SCRIPT = Path(__file__).resolve()
    plugins/factory/scripts/factory.py:17557:        arg("--cancel", dest="mode", action="store_const", const="cancel"),
    plugins/factory/scripts/factory.py:17558:        arg("--summary", dest="mode", action="store_const", const="summary"),
    plugins/factory/scripts/factory.py:17628:    arg("--cancel", action="store_true", help="stop a running loop between steps"),
    plugins/factory/scripts/factory.py:17689:    `BUSY_STEPS` about a change holds its busy lock for its whole run (`_busy()`), so every real
    plugins/factory/scripts/factory.py:17697:    with _busy(root, ident) if about and args.cmd in BUSY_STEPS else nullcontext():
    plugins/factory/scripts/train.py:3742:TRAIN_RUN_ENV = "SDLC_FACTORY_TRAIN_RUN"

### Call 6

Command:
    F=plugins/factory/scripts/factory.py; sed -n 7630,7720p $F; sed -n 7835,7885p $F; sed -n 8070,8095p $F; sed -n 13445,13480p $F; sed -n 17540,17570p $F; grep -n "cmd_autopilot\|args.mode" $F | head; grep -n "TRAIN_RUN_ENV" plugins/factory/scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    def cli_autopilot(root: Path, args) -> int:
        return autopilot.cmd_autopilot(
    2946:        return cmd_seed_start(root, args.id, args.purpose, args.model)
    2947:    return cmd_start(root, args.id, args.purpose, args.model)
    7419:    (`cmd_autopilot_agent()`) and a seed's spec draft (`cmd_seed_spec()`, which `open-seed` and
    10821:    `cmd_seed_spec()` for a seed's spec draft, `cmd_autopilot_agent()` for autopilot's sessions
    13327:        return cmd_autopilot_agent(root, args.task, args.seed)
    13368:def cmd_autopilot_agent(root: Path, task: str, seed: str | None) -> int:
    17570:    return autopilot.cmd_autopilot(
    17571:        root, args.mode, args.seeds, args.themes, args.usd, args.hours, args.level, args.goal,
    plugins/factory/scripts/factory.py:7848:# The loops' markers this process was started with (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`),
    plugins/factory/scripts/factory.py:7858:    for name in (AUTOPILOT_RUN_ENV, train.TRAIN_RUN_ENV):
    plugins/factory/scripts/factory.py:8019:    This one without the loops' markers (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`), even when
    plugins/factory/scripts/factory.py:8035:        AUTOPILOT_RUN_ENV, train.TRAIN_RUN_ENV, *ROUND_ENV, *BISECT_ENV, MACHINE_HELD,
    plugins/factory/scripts/factory.py:13998:    if loop_marker(train.TRAIN_RUN_ENV):
    plugins/factory/scripts/train.py:52:life, tells its children by `TRAIN_RUN_ENV`, ejects only a gate's fault and the marshal's put-back
    plugins/factory/scripts/train.py:799:    nothing, but in the loop's own children (`TRAIN_RUN_ENV`). Each call keeps git's answers for
    plugins/factory/scripts/train.py:825:    if (run or not factory.loop_marker(TRAIN_RUN_ENV)) and train_running(main):
    plugins/factory/scripts/train.py:3735:# frees it however the loop ends; its children are told by `TRAIN_RUN_ENV`, as `sdlc.py`'s
    plugins/factory/scripts/train.py:3742:TRAIN_RUN_ENV = "SDLC_FACTORY_TRAIN_RUN"

### Call 7

Command:
    sed -n 1,140p tests/test_autopilot.py; grep -n "^def \|^@pytest.fixture" tests/test_autopilot.py | head -80
Exit: 0
Stages: 0 0
Output:
    1380:def test_default_guards_hold_the_sensitive_paths(tmp_path, fake_sdlc, no_env) -> None:
    1402:def test_new_agents_have_no_write() -> None:
    1443:def _draft(slug: str, tier: int = 1, depends: str = "") -> str:
    1451:def _quiet(fn, *args, **kwargs) -> tuple[int, dict | None, str]:
    1464:def _repo(tmp_path: Path, toml: str = ENABLED) -> Path:
    1586:def _plan_reply(brief: str, wave: list[str], leave: dict | None = None) -> str:
    1602:def _begin(root: Path, capsys, usd: float = 50.0, **kw) -> dict:
    1619:def _loop(root: Path, capsys) -> tuple[int, dict]:
    1623:def test_autopilot_end_to_end(tmp_path, capsys, monkeypatch) -> None:
    1662:def test_a_ranked_run_leaves_the_register_as_it_was(tmp_path, capsys, monkeypatch) -> None:
    1692:def test_the_autopilot_loop_runs_with_no_memo(tmp_path, capsys, monkeypatch) -> None:
    1716:def test_a_change_waits_for_what_it_depends_on(tmp_path, capsys, monkeypatch) -> None:
    1739:def test_planner_reply_is_checked_by_the_script(tmp_path, capsys, monkeypatch) -> None:
    1769:def test_opened_intent_says_autopilot_opened_it(tmp_path, capsys, monkeypatch) -> None:
    1806:def test_opened_intent_stamps_serves_origin_and_number() -> None:
    1827:def test_opened_intent_leaves_its_own_issue_off_closes() -> None:
    1839:def test_intent_serves_prefers_the_goal_then_the_writer() -> None:
    1853:def test_seed_origin_reads_the_register(tmp_path) -> None:
    1865:def test_an_opened_intent_passes_vet_with_a_product_doc(tmp_path, capsys, monkeypatch) -> None:
    1894:def test_a_seed_with_an_issue_is_opened_with_closes(tmp_path, capsys, monkeypatch) -> None:

### Call 8

Command:
    sed -n 1430,1625p tests/test_autopilot.py; grep -n "cancel\|end_stopped\|ENDED_RUN" tests/test_autopilot.py | head -50
Exit: 0
Stages: 0 0
Output:
    4722:def test_a_budget_or_cancel_reached_mid_train_stops_it_once(
    4726:    reads the cancel file and the budgets: the dollar cap, the hours or a cancel reached mid-train
    4727:    sends one `train --cancel`; the run's reason is the real one, and a budget's stop is no
    4728:    cancel: each unlanded change names the budget."""
    4746:            (_common(root) / ap.AUTOPILOT_CANCEL).write_text("cancel\n", encoding="utf-8")
    4752:    assert len(steps.ran("train", "--cancel")) == 1, steps.log
    4753:    want = {"usd": "the run cost $80", "hours": "hours are spent", "cancel": "cancelled"}[cause]
    4758:    if cause != "cancel":
    4759:        assert state["cancel"] is False
    4763:def test_a_cancelled_train_with_a_proposal_is_left_under_way(tmp_path, monkeypatch) -> None:
    4764:    """729: where a change is already proposed, a train the loop cancelled is left under way, its
    4769:           "stopped": {"next": "cancel", "reason": "cancelled by train --cancel"}}  # fmt: skip
    4780:    assert not got["cancelled"], got
    4905:def test_cancel_ends_a_crashed_run_and_begin_then_works(tmp_path, capsys, monkeypatch) -> None:
    4906:    """729 (2026-12-30-54): with no loop holding the lock and a run with no end, `--cancel` ends
    4907:    it as cancelled, with its summary, naming the train it left and the two ways on; `--begin`
    4913:    code, out = _run(capsys, ap.cmd_autopilot, root, "cancel")
    4915:    assert out["reason"].startswith("cancelled"), out
    4920:    assert ap.read_state(root)["ended"]["reason"].startswith("cancelled")
    4928:    code, out = _run(capsys, ap.cmd_autopilot, root, "cancel")

### Call 9

Command:
    sed -n 1395,1430p tests/test_autopilot.py; sed -n 2035,2080p tests/test_autopilot.py; sed -n 3940,3980p tests/test_autopilot.py; sed -n 4880,4939p tests/test_autopilot.py; grep -n "^def _run\b\|^def _run(" -A15 tests/factory_helpers.py
Exit: 0
Output:
        _a_train(root, "person", ["009-theirs"])
        code, out = _run(capsys, ap.cmd_autopilot, root, "preview", None, ["drafts"], 20.0, 6.0, 1)
        assert code == 0, out
        assert any("009-theirs" in w and "/sdlc-factory:land" in w for w in out["warnings"]), out
    155:def _run(capsys, fn, *args) -> tuple[int, dict]:
    156-    code = fn(*args)
    157-    return code, json.loads(capsys.readouterr().out)
    158-
    159-
    160-def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
    161-    folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
    162-    folder.mkdir(parents=True, exist_ok=True)
    163-    body = "".join(f"- CHANGE: {c}\n" for c in changes)
    164-    tail = EVIDENCE if role == "behaviour" else ""
    165-    text = f"{verdict}\n{body}\n## Notes\n\nFine.\n{tail}"
    166-    (folder / f"{role}.md").write_text(text, encoding="utf-8")
    167-    if role == "behaviour":
    168-        _recorded(folder / f"{role}.md")
    169-
    170-

### Call 10

Command:
    grep -n "^NAME\|^def _change" -A25 tests/factory_helpers.py | head -60; grep -n "def _ready_state\|def _only\|def _a_train" -A20 tests/test_autopilot.py | head -70
Exit: 0
Stages: 0 0
Output:
    4800-    return {"id": "r1", "started": ap._stamp(), "planned_out": "the plan is spent",
    4801-            "bounds": {"usd": 50.0, "hours": 4.0}, "calls": [], "waves": [],
    4802-            "changes": {n: {"name": n, "place": "ready", "worktree": str(tmp_path / n)}
    4803-                        for n in names},
    4804-            "config": {**ap.CONFIG, "land_batch": 3, "debt_weights": dict(ap.DEBT_WEIGHTS),
    4805-                       "risk_weights": dict(ap.RISK_WEIGHTS)}}  # fmt: skip
    4806-
    4807-
    4808-def _resumed(tmp_path: Path, monkeypatch, check: dict) -> tuple[list[list[str]], dict, dict]:
    4809-    """The run's own train over 001 (landed before the crash) and 002 (live), resumed with
    4810-    `check` as `land-check`'s reply: the commands run, the landing got and the state."""
    4811-    root = _repo(tmp_path)
    4812-    a, b = "001-aa", "002-bb"
    4813-    _a_train(root, "autopilot", [a, b])
    4814-    state = _ready_state(tmp_path, [a, b])
    4815-    monkeypatch.setattr(factory.landing, "accept_due", lambda tree, folder, checks: True)
    4816-    monkeypatch.setattr(factory.train, "train_live", lambda train: [b])
    4817-    ran: list[list[str]] = []
    4818-
    4819-    def step(main, argv, cwd):

### Call 11

Command:
    F=plugins/factory/scripts/factory.py; grep -n "def _try_lock" -A22 $F; grep -n "BUSY_GLOB\|BUSY_NAME" plugins/factory/scripts/run_records.py; grep -n "busy_live" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    7561-    lock go at once, reading nothing under it (`landing.train_running()`)."""
    7562-    if os.name == "nt":
    7563-        import errno
    7564-        import msvcrt
    7565-
    7566-        os.lseek(fd, 0, os.SEEK_SET)
    7567-        try:
    7568-            msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
    7569-        except OSError as e:
    7570-            if e.errno in (errno.EACCES, getattr(errno, "EDEADLOCK", 36)):
    7571-                return False
    7572-            raise
    7573-    else:
    7574-        import fcntl
    7575-
    7576-        try:
    7577-            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    7578-        except BlockingIOError:
    ugrep: warning: plugins/factory/scripts/run_records.py: No such file or directory
    tests/test_factory_sweep.py:514:    monkeypatch.setattr(factory, "busy_live", lambda root, change: True)

### Call 12

Command:
    sed -n 8010,8060p plugins/factory/scripts/factory.py; grep -n "def emit" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
                subprocess.run(
                    ["taskkill", "/T", "/F", "/PID", str(proc.pid)], capture_output=True,
                    encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                    timeout=CASE_KILL_GRACE,
                )  # fmt: skip
        else:
            import signal
    2164:def emit(out: dict, code: int = 0) -> int:
    2165-    print(json.dumps(out, indent=2, ensure_ascii=False))
    2166-    return code
    2167-
    2168-
    2169-@memo_call
    2170-def cmd_config(root: Path) -> int:
    2171-    cfg, warnings = load_config(root)
    2172-    on = {"trial": field} if (field := trial.config_field(root)) else {}
    2173-    return emit({"config_file": str(CONFIG_FILE), **cfg, **on, "warnings": warnings})
    2174-
    2175-
    2176-@command(

### Call 13

Command:
    grep -n "Popen" tests/test_modules.py tests/test_factory*.py tests/test_windows.py | head -20; grep -n "autopilot" tests/test_modules.py | head -20; grep -n "start_new_session\|creationflags" tests/test_windows.py | head
Exit: 0
Stages: 1 0
Output:
    41:AUTOPILOT_PY = ROOT / "plugins" / "factory" / "scripts" / "autopilot.py"
    353:# 216: autopilot's command, its run's named state, and its loop. `factory.py` keeps the lock and
    354:# what other modules read (`autopilot_running()`, `answer`, the agent's change-less tasks).
    356:    "cmd_autopilot",
    360:    "autopilot_lock",
    361:    "autopilot_config",
    438:    "autopilot_running",
    472:    "autopilot": AUTOPILOT_PY,
    485:    "autopilot": AUTOPILOT_NAMES,
    700:        pytest.param(FACTORY_PY, AUTOPILOT_PY, AUTOPILOT_NAMES, id="autopilot"),
    723:    `nearly_ready()`, which autopilot's `landing_due()` and the handback both call: autopilot keeps
    1625:    assert factory.autopilot.factory.__dict__ is vars(factory)
    1667:        pytest.param(AUTOPILOT_PY, "factory", id="autopilot"),
    2296:    # 245: autopilot's run, as the board's band reads it.
    2298:    "autopilot_state",
    2343:    # 307: autopilot's log of its calls in a change, for the overturned figure.
    2401:    "land-accept.md", ".ask.md", "parked.md", "sdlc-factory-autopilot", "held.md",
    2402:    "autopilot.md", "ready-waits.jsonl", "sdlc-factory-trains", "sdlc-factory-supervisor",
    2565:    ("autopilot.py", "_whole"): "autopilot's is a whole number above 0, its bounds' test; the "
    3233:def test_the_bands_figures_are_autopilots(tmp_path) -> None:

### Call 14

Command:
    sed -n 350,375p tests/test_modules.py; sed -n 1770,1800p tests/test_modules.py; sed -n 1880,1920p tests/test_modules.py; sed -n 2130,2230p tests/test_modules.py
Exit: 0
Output:
                    continue
                if not (env.args or env.keywords):
                    continue
            elif name not in {*GIT_PASSED_AT, *GIT_READERS, "_git_run", "_git_bytes", "git_env"}:
                continue
            if env is not None:
                rows.append((name, env))
        return rows


    def test_each_override_is_passed_where_it_is_set() -> None:
        """334: each value `GIT_OVERRIDES` sets reaches the git call, not only `git_env()`: every
        call that passes overrides passes what `GIT_PASSED` says, so a call that passes nothing, `{}`
        or another dict fails here. A name passed is either the function's parameter (a wrapper in
        `GIT_FORWARDERS`), or a local bound once, to the dict `GIT_OVERRIDES` pins, and read only
        where it is passed, so nothing empties or edits it between."""
        paths = [
            *sorted((ROOT / "scripts").glob("*.py")),
            *sorted((ROOT / "scripts" / "trackers").glob("*.py")),
            *sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py")),

### Call 15

Command:
    grep -n "_children(\|_methods_too(\|SUBPROCESS_STARTERS" tests/*.py | head -20; sed -n 1140,1175p tests/test_modules.py
Exit: 0
Output:
        return out


    def _git_verb(argv: list[ast.expr]) -> str | None:
        """The first literal word of a git argv that is neither `git` nor an option, skipping the
        value `-C` or `-c` takes: the git command it runs."""
        skip = False
        for node in argv:
            if skip:
                skip = False
                continue
            if not (isinstance(node, ast.Constant) and isinstance(node.value, str)):
                continue
            if node.value == "git":
                continue
            if node.value.startswith("-"):
                skip = node.value in ("-C", "-c")
                continue
            return node.value
        return None

### Call 16

Command:
    sed -n 1820,1880p tests/test_modules.py; sed -n 1960,1990p tests/test_modules.py
Exit: 0
Output:
        for path in paths:
            argvs = set()
            for function, call in _methods_too(path):
                first = call.args[0] if call.args else None
                if first is None or not _git_argv(first):
                    continue
                argvs.add((first.lineno, first.col_offset))
                where = f"{path.name}:{call.lineno} in {function}"
                verb = next(
                    (e.value for e in first.elts[1:]
                     if isinstance(e, ast.Constant) and not str(e.value).startswith("-")),
                    None,
                )  # fmt: skip
                if (path.name, verb) in GIT_EXEMPT:
                    exempt.add((path.name, verb))
                    continue
                found += 1
                if not _given_git_env(call):
                    wrong.append(where)
                env = next((k.value for k in call.keywords if k.arg == "env"), None)

### Call 17

Command:
    grep -n "^OWN_ENV" -B8 -A12 tests/test_modules.py
Exit: 0
Output:
    1758-FACTORY_SCRIPTS = [
    1759-    FACTORY_PY, LANDING_PY, AUTOPILOT_PY, RUN_STATE_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY,
    1760-    TRAIN_PY, PATCH_PY, TUNING_PY, TRIAL_PY,
    1761-]  # fmt: skip
    1762-# `_kill_group` runs `taskkill` on Windows, a fixed tool, to end the landing probe's tree (365);
    1763-# `memory_figures` runs `vm_stat` and `sysctl`, as `memory_pressure` runs `sysctl` (464), and
    1764-# `process_list` runs `ps` (468).
    1765:OWN_ENV = {
    1766-    "memory_pressure", "memory_figures", "process_list", "_stop", "_sdlc", "run_step", "_run_one",
    1767-    "_run_group", "_kill_group",
    1768-}  # fmt: skip
    1769-# The host's commands and `claude`, each of which must take `child_env()`: the check, the build
    1770-# and `claude` with a step's share of `[machine] slots` (one argument), the setup and the UI
    1771-# commands with no share of the script's (none), as REFERENCE.md's *The machine's share*
    1772-# promises. An agent's own command under `command-run` (363) takes an agent's share too.
    1773-SHARED_CHILDREN = {"_run_check", "_session", "cmd_command_run"}
    1774-UNSHARED_CHILDREN = {"_run_setup", "_serve", "shots"}
    1775-HOST_CHILDREN = SHARED_CHILDREN | UNSHARED_CHILDREN
    1776-
    1777-

### Call 18

Command:
    sed -n 1745,1758p tests/test_modules.py
Exit: 0
Output:
            and node.func.attr == "spec_from_file_location"
            and any(
                isinstance(c, ast.Constant) and isinstance(c.value, str) and "sdlc" in c.value
                for arg in node.args
                for c in ast.walk(arg)
            )
        ]
        assert not loads, f"{path.name} loads sdlc.py at {loads}"


    # 293 R9: the factory's scripts, and the functions in them that start a child of their own kind:
    # a fixed tool, the plugin's own `sdlc.py`, or a loop's own `factory.py` child, which carries a
    # marker on purpose. Every other child is git's, or is given `child_env()`.
    FACTORY_SCRIPTS = [

### Call 19

Command:
    grep -n "^#\|--run\|--cancel" plugins/factory/skills/autopilot/SKILL.md | head -40; grep -n "Why autopilot runs here\|^## Autopilot\|^### " plugins/factory/README.md | head -40
Exit: 0
Stages: 0 0
Output:
    28:**The script is the scheduler, never this session.** `factory.py autopilot --run` holds the queue,
    75:## Step 0 — The repo, and a run already under way (mechanical, no confirmation needed)
    87:`train --cancel` does, and is no approval of anything. One that prints `running: false` with no
    88:`ended` is a run whose loop stopped, a crash: the same `--cancel` ends it as cancelled, writing its
    93:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --cancel
    98:`train --stop` puts every change not landed back. The run it ended is never run again: `--run`
    103:## Step 1 — The bounds and the ranking (writes only the ranking)
    150:## Step 2 — WAIT for explicit approval
    190:## Step 3 — Begin, and start the loop
    203:true`, when `land.auto` is off there, while a `train --run` or another autopilot runs, with no
    211:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --run
    225:## Out of scope
    1066:### The loop's states
    1099:### The patch round
    1431:**Why autopilot runs here, not on a schedule** (697). Claude Code's `/schedule` runs a prompt on
    1487:### Each agent's effort, and Fable on your word
    1977:### Tuning the settings
    1999:## Autopilot
    2165:### Why these defaults
    2384:### What sdlc reads and writes of the factory's

### Call 20

Command:
    sed -n 75,102p plugins/factory/skills/autopilot/SKILL.md; sed -n 186,230p plugins/factory/skills/autopilot/SKILL.md; sed -n 1425,1445p plugins/factory/README.md
Exit: 0
Output:
    several ways at once; the spike adds what the tool doesn't, around the session: the throwaway
    checkout, the check in the pool, the one question before its notes are appended, and the cleanup.
    Its recorded cost counts a workflow's agents: `sdlc.py branch-figures` reads each run's
    transcripts under a session's `subagents/workflows/`, when its launch is on the spike's branch.

    **Why autopilot runs here, not on a schedule** (697). Claude Code's `/schedule` runs a prompt on
    a timer, unattended, from a fresh clone on Anthropic's machines by default, and was weighed against
    autopilot and kept apart from it. A routine's clone holds none of what a run needs: the state, the
    lock and the records ledger in the git common dir, the changes' worktrees, the machine's pool, and
    the factory's plugins, which load from your own settings, where the docs say a routine doesn't
    look. It can't ask you anything, where autopilot's one question, naming the goal and the bounds,
    comes before the run, and it pushes to a `claude/` branch rather than landing a train. Use
    `/schedule` for a self-contained job a clone can do, and autopilot for a factory run you approve
    before you leave. A timer can't begin a run, which needs that yes; it could resume a begun one,
    since `autopilot --run` needs no session and its lock refuses a second loop, and that fits a local
    timer (a desktop scheduled task, or the machine's scheduler), never a clone. Autopilot's record so
    far: two runs on this repo, $8.72 and $23.76, opened seven changes and landed none, each held for
    touching the code it runs or a guarded path, or left mid-build when that code changed under it.

    **What each agent is told** for each step is text in `plugins/factory/prompts/`, one file per task

### Call 21

Command:
    sed -n 1999,2165p plugins/factory/README.md
Exit: 0
Output:
    run never runs it again; where a change in it is already proposed, it is left under way instead,
    never `train --stop`. A budget's stop is no cancel, so builds in flight still reach `stage: test`.
    `--cancel` with no loop running ends a run its loop left unfinished, a crash, as a cancelled one
    with its summary, and names any train it left, with `/sdlc-factory:land` and `train --stop` as the
    ways on; `--begin` then works. `--begin` keeps a digest of every file of the code the
    run runs, wherever the plugin is read from, and the loop ends the run, starting nothing more, once
    one differs (a landing by hand, an edit, a `claude plugin update`): one run never mixes versions.
    The run ends then, or when no candidate is left, or on a
    cancel, and writes `.sdlc/reports/autopilot/<started>/summary.md` beside `escalations.md`: how long
    it ran and what it cost, the register's count at the start and the end with what was filed and
    drained (and "The register grew faster than this run drained it" when more was filed), its goal,
    each wave's plan and what waits, what landed, what is mid-build and where, what is held and why,
    the seeds left for you as already fixed or wrong, every call it made, each budget and what spent
    it, and the risks to weigh. A call you disagree with is
    fixed forward, by a revert or a new seed; autopilot never edits a landed change, and never runs
    a session on Fable: `--begin` refuses while the base branch's `[models]` names it. Autopilot never
    spends a person's stop either: `factory.py rerun` refuses as its child, so a change whose session
    you stopped stays stopped for you.

    ### Why these defaults

### Call 22

Command:
    grep -rn "_own_group" tests/*.py | head; grep -n "^ALLOW_RULES" -A5 scripts/sdlc.py | head; grep -n "def main\|def build_parser\|def _parser" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_deploy.py:432:    """488 R3: the deploy is started with `_own_group()`'s arguments, and a timeout ends its
    tests/test_deploy.py:468:    want = sdlc._own_group()
    tests/test_factory_gate.py:2149:        encoding="utf-8", **factory._own_group(),
    tests/test_windows.py:737:    for name in ("_kill_group", "_own_group", "_communicate_whole"):
    16116:ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    16117-# The one Claude Code `ask` rule setup offers (428): `new` opens a change, and a public issue with
    16118-# it on a tracker, so a host that says yes is asked before each, even inside `/sdlc:intent`, whose
    16119-# grant an `ask` rule outlasts. Only on the host's yes, into `permissions.ask`; never an allow rule.
    16120-ASK_RULES = ["Bash(uv run --quiet --script */scripts/sdlc.py new *)"]
    16121-SETTINGS = ".claude/settings.json"  # as git prints it, on every platform
    280:def _parser(description: str, required: bool) -> argparse.ArgumentParser:
    14848:def main_checkout(root: Path) -> Path:
    17667:def main() -> int:

### Call 23

Command:
    sed -n 280,300p plugins/factory/scripts/factory.py; sed -n 17667,17700p plugins/factory/scripts/factory.py; grep -n "_parser(" tests/test_factory*.py tests/test_autopilot.py | head -5
Exit: 0
Stages: 0 0
Output:
                ap.error(str(e))


    def run_command(root: Path, args) -> int:
        """Run the parsed command, as `main()` does once it has the checkout (435): a step in
        `BUSY_STEPS` about a change holds its busy lock for its whole run (`_busy()`), so every real
        process does, the supervisor's, a train's and autopilot's children alike, and a test calling
        a `cmd_*` in-process takes none; and a command in `OWED_WRITERS`, or `verdicts --record`,
        writes the owed record as it ends, refused or failed included (`_record_owed()`), before the
        lock is let go, so no reading finds the lock free and the record older than the step."""
        ident = getattr(args, "id", None)
        about = isinstance(ident, str) and bool(ident) and not ENTRY_ID_RE.match(ident)
        owes = args.cmd in OWED_WRITERS or (args.cmd == "verdicts" and getattr(args, "record", False))
        with _busy(root, ident) if about and args.cmd in BUSY_STEPS else nullcontext():
            try:
                return COMMANDS[args.cmd].run(root, args)
            finally:
    tests/test_factory_stop.py:540:    return factory._parser("test", True).parse_args(list(argv))
    tests/test_factory_sweep.py:139:    return factory._parser("test", True).parse_args(list(argv))
    tests/test_factory_tune.py:673:    args = factory._parser("x", True).parse_args(["tune", "--check"])

### Call 24

Command:
    tail -5 tests/test_autopilot.py; grep -n "^ENABLED\|^DOCS" -A3 tests/test_autopilot.py | head; grep -n "portable" tests/test_autopilot.py | head -3; grep -n "def _reports" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
    759:ENABLED = "[autopilot]\nenabled = true\ndebt = 12\n"
    760-
    761-
    762-def test_candidates_are_the_ready_group_within_bounds() -> None:
    2637:@pytest.mark.portable
    2662:@pytest.mark.portable
    2731:@pytest.mark.portable
    14715:def _reports(root: Path) -> Path:
    14716-    """`.sdlc/reports/`, made with the `.gitignore` that keeps everything in it out of git."""
    14717-    reports = root / run_records.REPORTS
    14718-    reports.mkdir(parents=True, exist_ok=True)
    14719-    ignore = reports / ".gitignore"
    14720-    if not ignore.is_file():
    14721-        ignore.write_text("*\n", encoding="utf-8", newline="\n")
    14722-    return reports
    14723-
    14724-
    14725-# ---------------------------------------------------------------- a seed built in one answer (261)
    14726-#
    14727-# `/sdlc-factory:build <seed id> …` opens and builds one register seed, or a group of them as one

### Call 25

Command:
    cat >> tests/test_autopilot.py <<'EOF'


    # ---------------------------------------------------------------- 755: a run resumed after a crash
    #
    # `autopilot --resume` carries on a run whose loop's process ended, or says in a line why not and
    # exits 0; neither it nor `--run` starts a loop while a step the stopped loop started still works.
    # The loop it starts is stood in for at `subprocess.Popen`, which passes every other call through.

    import sys  # noqa: E402


    class Started:
        """The stand-in for `subprocess.Popen`: each loop `--resume` starts, recorded and never run,
        and any other process (git's) started for real. `write` is put in the log the loop is given."""

        def __init__(self, monkeypatch, write: bytes = b"", fail: OSError | None = None) -> None:
            self.calls: list[tuple[list[str], dict]] = []
            self.write, self.fail = write, fail
            real = subprocess.Popen

            def popen(argv, *args, **kwargs):
                if list(argv)[2:] != ["autopilot", "--run"]:
                    return real(argv, *args, **kwargs)
                if self.fail is not None:
                    raise self.fail
                self.calls.append((list(argv), kwargs))
                if self.write:
                    kwargs["stdout"].write(self.write)
                return self

            monkeypatch.setattr(subprocess, "Popen", popen)

        def wait(self, *args, **kwargs):
            raise AssertionError("--resume waited on the loop it started")

        communicate = poll = wait


    def _a_run(root: Path, **over) -> dict:
        """A run's state with no end, as a crashed loop leaves it, over `_ready_state()`'s."""
        state = {**_ready_state(root.parent, []), "id": "20261231T020000Z", **over}
        ap.write_state(root, state)
        return state


    def _resume(root: Path, capsys) -> tuple[int, dict]:
        return _run(capsys, ap.cmd_autopilot, root, "resume")


    def test_resume_with_no_run_says_so_and_exits_0(tmp_path, capsys, monkeypatch, no_env) -> None:
        """R1: `--resume` is a mode of `autopilot`'s exclusive group; with no run state it says so in
        one line, starts nothing, writes nothing and exits 0, outside git too."""
        args = factory._parser("test", True).parse_args(["autopilot", "--resume"])
        assert args.mode == "resume"
        with pytest.raises(SystemExit):
            factory._parser("test", True).parse_args(["autopilot", "--resume", "--run"])
        root = _change(tmp_path)
        started = Started(monkeypatch)
        common = _common(root)
        before = sorted(p.name for p in common.iterdir())
        code, out = _resume(root, capsys)
        assert code == 0 and out == {"state": "none", "said": ap.RESUME_NONE}, out
        assert sorted(p.name for p in common.iterdir()) == before, "nothing written"
        assert not (root / factory.run_records.REPORTS).exists()
        (outside := tmp_path / "outside").mkdir()
        code, out = _resume(outside, capsys)
        assert code == 0 and out["state"] == "none", out
        assert not started.calls


    def test_resume_never_reopens_an_ended_run(tmp_path, capsys, monkeypatch, no_env) -> None:
        """R2: a run that ended, a cancelled one included, is never resumed: `--resume` names its id
        and its end, leaves the state's bytes as they were, starts nothing and exits 0."""
        root = _repo(tmp_path)
        state = _a_run(root)
        capsys.readouterr()
        ap.end_stopped(root, state)
        capsys.readouterr()
        started = Started(monkeypatch)
        path = ap.state_path(root)
        before = path.read_bytes()
        code, out = _resume(root, capsys)
        assert code == 0 and out["state"] == "ended", out
        assert state["id"] in out["said"] and "cancelled by autopilot --cancel" in out["said"], out
        assert path.read_bytes() == before and not started.calls


    def test_resume_beside_a_running_loop_starts_nothing(tmp_path, capsys, monkeypatch, no_env) -> None:
        """R3: while another holder has the run lock, `--resume` says a loop runs, starts nothing and
        exits 0."""
        root = _repo(tmp_path)
        _a_run(root)
        started = Started(monkeypatch)
        with ap.autopilot_lock(root) as held:
            assert held
            code, out = _resume(root, capsys)
        assert code == 0 and out == {"state": "running", "said": ap.RESUME_RUNNING}, out
        assert not started.calls


    def test_no_loop_starts_while_a_step_of_the_stopped_one_still_works(
        tmp_path, capsys, monkeypatch, no_env
    ) -> None:
        """R4: a live busy lock on a change of the run that is neither landed nor held: `--run`
        refuses naming it and runs no step, `--resume` says so, starts nothing and exits 0. A held
        change's live lock, and a busy file no process holds, stop neither."""
        root = _change(tmp_path)
        mine = {"name": NAME, "place": "building", "worktree": str(root)}
        _a_run(root, changes={NAME: mine})
        started = Started(monkeypatch)
        loops: list[Path] = []
        monkeypatch.setattr(ap, "run_loop", lambda main: loops.append(main) or 0)

        def step(main, argv, cwd):
            raise AssertionError(f"a step ran: {argv}")

        monkeypatch.setattr(ap, "run_step", step)
        with factory._busy(root, "008"):
            code, out = _loop(root, capsys)
            assert code == 1 and out["refusals"] == [f"{ap.STILL_WORKING}: {NAME}"], out
            code, out = _resume(root, capsys)
            assert code == 0 and out["state"] == "working" and out["working"] == [NAME], out
            assert NAME in out["said"], out
            assert not loops and not started.calls
            _a_run(root, changes={NAME: {**mine, "place": "held"}})
            code, out = _loop(root, capsys)
            assert code == 0 and len(loops) == 1, "a held change never blocks the run"
        _a_run(root, changes={NAME: mine})
        dead = _common(root) / factory.run_records.BUSY_NAME.format(NAME, "deadbeef0000")
        dead.write_text("4242", encoding="utf-8")
        code, out = _loop(root, capsys)
        assert code == 0 and len(loops) == 2, "a dead busy file stops no --run"
        code, out = _resume(root, capsys)
        assert code == 0 and out["state"] == "resumed" and len(started.calls) == 1, out
        assert dead.is_file(), "the probe removes nothing"


    def test_resume_starts_the_loop_detached_and_returns(tmp_path, capsys, monkeypatch) -> None:
        """R5: `--resume` starts `factory.py autopilot --run` in the main checkout, from a worktree
        too, detached, stdin from the null device, its env without either loop's marker; it waits on
        nothing and says `resumed` with the run's id and the log's path. A start that fails exits 1."""
        root = _repo(tmp_path)
        state = _a_run(root)
        tree = tmp_path / "tree"
        _git(root, "worktree", "add", "-q", "-b", "other", str(tree))
        monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, "a-lock")
        monkeypatch.setenv(factory.train.TRAIN_RUN_ENV, "a-train")
        started = Started(monkeypatch)
        code, out = _resume(tree, capsys)
        log = f".sdlc/reports/autopilot/{state['id']}/loop.log"
        assert code == 0 and out["state"] == "resumed", out
        assert out["id"] == state["id"] and out["log"] == log and log in out["said"], out
        ((argv, kwargs),) = started.calls
        assert argv == [sys.executable, str(factory.FACTORY_SCRIPT), "autopilot", "--run"]
        assert Path(kwargs["cwd"]) == root
        assert kwargs["stdin"] == subprocess.DEVNULL and kwargs["stderr"] == subprocess.STDOUT
        for key, value in ap._detached().items():
            assert kwargs[key] == value, (key, kwargs)
        env = kwargs["env"]
        assert factory.AUTOPILOT_RUN_ENV not in env and factory.train.TRAIN_RUN_ENV not in env
        assert env.get("PATH") == os.environ["PATH"]
        assert kwargs["stdout"].closed, "its own handle let go"
        Started(monkeypatch, fail=OSError("no such interpreter"))
        code, out = _resume(root, capsys)
        assert code == 1 and "no such interpreter" in out["refusals"][0], out


    @pytest.mark.portable
    def test_the_detach_flags_by_platform(monkeypatch) -> None:
        """R5: a new session on POSIX; on Windows, off the parent's console in a group of its own,
        each constant read with `getattr`."""
        monkeypatch.setattr(ap.os, "name", "posix")
        assert ap._detached() == {"start_new_session": True}
        monkeypatch.setattr(ap.os, "name", "nt")
        monkeypatch.setattr(ap.subprocess, "DETACHED_PROCESS", 0x8, raising=False)
        monkeypatch.setattr(ap.subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200, raising=False)
        assert ap._detached() == {"creationflags": 0x8 | 0x200}


    def test_each_resume_appends_to_the_runs_loop_log(tmp_path, capsys, monkeypatch, no_env) -> None:
        """R6: each resume adds one stamped line to `loop.log` in the run's ignored folder, after
        what the loop before it wrote there, and the checkout stays clean."""
        root = _repo(tmp_path)
        state = _a_run(root)
        started = Started(monkeypatch, write=b"the first loop's output\n")
        for _ in range(2):
            code, out = _resume(root, capsys)
            assert code == 0 and out["state"] == "resumed", out
        assert len(started.calls) == 2
        text = (ap.run_path(root, state) / "loop.log").read_text(encoding="utf-8")
        lines = [x for x in text.splitlines() if x.endswith(" resumed by autopilot --resume")]
        assert len(lines) == 2, text
        assert all(re.fullmatch(r"- \d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ resumed by autopilot --resume", x)
                   for x in lines), lines  # fmt: skip
        assert text.index(lines[0]) < text.index("the first loop's output") < text.rindex(lines[1])
        assert _git(root, "status", "--porcelain") == ""


    def test_resume_keeps_the_approved_bounds(tmp_path, capsys, monkeypatch) -> None:
        """R7: `--resume` never writes the run's state: what `--begin` fixed reaches the loop it
        starts as the last loop left it."""
        root = _repo(tmp_path)
        Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
        _begin(root, capsys)
        monkeypatch.delenv(factory.AUTOPILOT_RUN_ENV)
        path = ap.state_path(root)
        before = path.read_bytes()
        state = json.loads(before)
        assert {"started", "bounds", "config", "goal", "code"} <= set(state), sorted(state)
        started = Started(monkeypatch)
        code, out = _resume(root, capsys)
        assert code == 0 and out["state"] == "resumed" and len(started.calls) == 1, out
        assert path.read_bytes() == before


    def test_a_cancel_waiting_when_a_loop_starts_ends_the_run(tmp_path, capsys, monkeypatch) -> None:
        """R8: a cancel file there as a loop starts ends the run cancelled, with its summary, before
        any step; every later `--resume` then says `ended`."""
        root = _repo(tmp_path)
        steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
        _begin(root, capsys)
        cancel = _common(root) / ap.AUTOPILOT_CANCEL
        cancel.write_text("cancel\n", encoding="utf-8")
        code, out = _loop(root, capsys)
        assert code == 0 and out["reason"] == "cancelled by autopilot --cancel", out
        assert not steps.log, steps.log
        assert (root / out["summary"]).is_file()
        assert ap.read_state(root)["ended"]["reason"].startswith("cancelled")
        monkeypatch.delenv(factory.AUTOPILOT_RUN_ENV)
        started = Started(monkeypatch)
        code, out = _resume(root, capsys)
        assert code == 0 and out["state"] == "ended" and not started.calls, out


    def test_begin_clears_a_cancel_left_from_before(tmp_path, capsys, monkeypatch) -> None:
        """R8: a cancel file left from before `--begin` never stops the new run's first step."""
        root = _repo(tmp_path)
        steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
        steps.items = SEEDS[:1]
        cancel = _common(root) / ap.AUTOPILOT_CANCEL
        cancel.write_text("cancel\n", encoding="utf-8")
        _begin(root, capsys)
        assert not cancel.exists()
        code, out = _loop(root, capsys)
        assert code == 0 and not out["reason"].startswith("cancelled"), out
        assert steps.ran("agent", "--task", "wave"), steps.log


    def test_begin_gives_the_command_a_timer_runs(tmp_path, capsys, monkeypatch) -> None:
        """R9: `--begin` prints the command a scheduled task runs, the folder it runs in, how often,
        and the prompt to paste, which holds the command."""
        root = _repo(tmp_path)
        Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
        out = _begin(root, capsys)
        resume = out["resume"]
        assert set(resume) == {"command", "folder", "every", "prompt"}, resume
        assert shlex.split(resume["command"]) == [
            "uv", "run", "--quiet", "--script", factory.FACTORY_SCRIPT.as_posix(), "autopilot",
            "--resume",
        ]  # fmt: skip
        assert resume["command"] in resume["prompt"] and resume["prompt"] != resume["command"]
        assert Path(resume["folder"]) == root and resume["every"] == "hour"


    def test_no_skill_or_allow_rule_grants_resume() -> None:
        """R10: no skill's `allowed-tools`, the factory's and `sdlc`'s, names `autopilot --resume`,
        no bash block in a skill or its side files runs it, and no `ALLOW_RULES` entry names it."""
        import frontmatter as fm

        docs = [*(ROOT / "skills").glob("*/*.md"), *(ROOT / "plugins").glob("*/skills/*/*.md")]
        assert len(docs) > 20, docs
        wrong = []
        for path in docs:
            text = path.read_text(encoding="utf-8")
            tools = fm.loads(text).get("allowed-tools") if path.name == "SKILL.md" else None
            rules = tools if isinstance(tools, list) else str(tools or "").split(",")
            wrong += [f"{path}: {r}" for r in rules if "--resume" in str(r)]
            for block in re.findall(r"```(?:bash|sh)\n(.*?)```", text, re.S):
                if re.search(r"autopilot\s+--resume", block):
                    wrong.append(f"{path}: a bash block runs it")
        wrong += [r for r in sdlc.ALLOW_RULES if "--resume" in r]
        assert not wrong, wrong
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "resume or detach or cancel_waiting or begin_clears or still_works or timer_runs" -p no:randomly 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
            Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
            out = _begin(root, capsys)
    >       resume = out["resume"]
                     ^^^^^^^^^^^^^
    E       KeyError: 'resume'

    tests/test_autopilot.py:5194: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_resume_with_no_run_says_so_and_exits_0
    FAILED tests/test_autopilot.py::test_resume_never_reopens_an_ended_run - Asse...
    FAILED tests/test_autopilot.py::test_resume_beside_a_running_loop_starts_nothing
    FAILED tests/test_autopilot.py::test_no_loop_starts_while_a_step_of_the_stopped_one_still_works
    FAILED tests/test_autopilot.py::test_resume_starts_the_loop_detached_and_returns
    FAILED tests/test_autopilot.py::test_the_detach_flags_by_platform - Attribute...
    FAILED tests/test_autopilot.py::test_each_resume_appends_to_the_runs_loop_log
    FAILED tests/test_autopilot.py::test_resume_keeps_the_approved_bounds - Asser...
    FAILED tests/test_autopilot.py::test_a_cancel_waiting_when_a_loop_starts_ends_the_run
    FAILED tests/test_autopilot.py::test_begin_clears_a_cancel_left_from_before
    FAILED tests/test_autopilot.py::test_begin_gives_the_command_a_timer_runs - K...
    11 failed, 6 passed, 208 deselected in 3.70s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "resume or detach or cancel_waiting or begin_clears or still_works or timer_runs" -p no:randomly 2>&1 | grep -E "^E  " | head -30
Exit: 0
Stages: 1 0 0
Output:
    E         - resumed
    E         + ended)
    E       AttributeError: module 'factory_autopilot' has no attribute '_detached'
    E           AssertionError: {'state': 'ended', 'reason': 'the plan is spent', 'summary': '.sdlc/reports/autopilot/20261231T020000Z/summary.md', 'id': '20261231T020000Z', ...}
    E           assert (0 == 0 and 'ended' == 'resumed'
    E
    E             - resumed
    E             + ended)
    E       AssertionError: {'state': 'ended', 'reason': 'the planner opened no seed: each candidate waits or was left', 'summary': '.sdlc/reports/autopilot/20261231T021543Z/summary.md', 'id': '20261231T021543Z', ...}
    E       assert (0 == 0 and 'ended' == 'resumed'
    E
    E         - resumed
    E         + ended)
    E       AssertionError: {'state': 'ended', 'reason': 'the planner opened no seed: each candidate waits or was left', 'summary': '.sdlc/reports/autopilot/20261231T021543Z/summary.md', 'id': '20261231T021543Z', ...}
    E       assert (0 == 0 and 'the planner ...s or was left' == 'cancelled by...ilot --cancel'
    E
    E         - cancelled by autopilot --cancel
    E         + the planner opened no seed: each candidate waits or was left)
    E       AssertionError: assert not True
    E        +  where True = exists()

### Call 27

Command:
    sed -n 2080,2150p plugins/factory/scripts/autopilot.py | grep -n "where"
Exit: 0
Output:
    (Bash completed with no output)

### Call 28

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    s=s.replace("import re\nimport subprocess\n","import re\nimport shlex\nimport subprocess\n",1)
    open(p,'w').write(s)
    EOF
    grep -n "^import shlex" plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    42:import shlex

### Call 29

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''        arg("--summary", dest="mode", action="store_const", const="summary"),
            required=True,'''
    new='''        arg("--summary", dest="mode", action="store_const", const="summary"),
            arg("--resume", dest="mode", action="store_const", const="resume"),
            required=True,'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    old='''    """`autopilot --preview|--begin|--run|--cancel|--summary`: the one WAIT's words, the run's
        state fixed after the yes, the loop under its lock, its off switch, and what it did.'''
    new='''    """`autopilot --preview|--begin|--run|--cancel|--summary|--resume`: the one WAIT's words, the
        run's state fixed after the yes, the loop under its lock, its off switch, what it did, and its
        loop started again after a crash (`resume()`, 755).'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "resume or detach or cancel_waiting or begin_clears or still_works or timer_runs or cancel" -p no:randomly 2>&1 | grep -E "^E  |passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: nothing written
    E       assert ['COMMIT_EDIT..., 'info', ...] == ['COMMIT_EDIT..., 'info', ...]
    E
    E         Left contains one more item: 'sdlc-factory-autopilot-run.lock'
    E         Use -v to get more diff
    E           json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
    2 failed, 21 passed, 202 deselected in 3.61s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "resume or detach or cancel_waiting or begin_clears or still_works or timer_runs or cancel" -p no:randomly 2>&1 | grep -E "^(FAILED|tests/test_autopilot.py:[0-9]+)" | head; 
Exit: 0
Stages: 1 0 0
Output:
    tests/test_autopilot.py:5002: AssertionError
    tests/test_autopilot.py:5065:
    tests/test_autopilot.py:1620: in _loop
    FAILED tests/test_autopilot.py::test_resume_with_no_run_says_so_and_exits_0
    FAILED tests/test_autopilot.py::test_no_loop_starts_while_a_step_of_the_stopped_one_still_works

### Call 31

Command:
    python3 - <<'EOF'
    p='tests/test_autopilot.py'
    s=open(p).read()
    old='monkeypatch.setattr(ap, "run_loop", lambda main: loops.append(main) or 0)'
    new='monkeypatch.setattr(ap, "run_loop", lambda main: loops.append(main) or factory.emit({}))'
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    old='''    """`autopilot --resume` (755): carry on a run whose loop's process ended, or say in one line
        why not and exit 0: a loop already `running`, `none` to resume, a run that `ended` (R2) or a
        step the stopped loop started still `working` (R4). It reads the state, the run lock and the
        busy locks without changing them (R7); the lock it probes can't be handed to a child, so the
        loop takes it itself, and of two resumes at once the second's loop is refused `UNDER_WAY`."""
        with autopilot_lock(main) as held:
            if not held:
                return factory.emit({"state": "running", "said": RESUME_RUNNING})
            state = read_state(main)
            if state is None:
                return factory.emit({"state": "none", "said": RESUME_NONE})
            if ended'''
    new='''    """`autopilot --resume` (755): carry on a run whose loop's process ended, or say in one line
        why not and exit 0: `none` to resume, read before the lock's probe so that answer writes
        nothing (R1), a loop already `running`, a run that `ended` (R2) or a step the stopped loop
        started still `working` (R4). It reads the state, the run lock and the busy locks without
        changing them (R7); the lock it probes can't be handed to a child, so the loop takes it
        itself, and of two resumes at once the second's loop is refused `UNDER_WAY`."""
        if read_state(main) is None:
            return factory.emit({"state": "none", "said": RESUME_NONE})
        with autopilot_lock(main) as held:
            if not held:
                return factory.emit({"state": "running", "said": RESUME_RUNNING})
            state = read_state(main)
            if state is None:
                return factory.emit({"state": "none", "said": RESUME_NONE})
            if ended'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -p no:randomly -n 4 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 96%]
    .........                                                                [100%]
    225 passed in 21.19s

### Call 32

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    old='''    if read_state(main) is None:
            return factory.emit({"state": "none", "said": RESUME_NONE})
        with autopilot_lock(main) as held:
            if not held:
                return factory.emit({"state": "running", "said": RESUME_RUNNING})
            state = read_state(main)
            if state is None:
                return factory.emit({"state": "none", "said": RESUME_NONE})
            if ended'''
    new='''    if (state := read_state(main)) is None:
            return factory.emit({"state": "none", "said": RESUME_NONE})
        with autopilot_lock(main) as held:
            if not held:
                return factory.emit({"state": "running", "said": RESUME_RUNNING})
            if ended'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -p no:randomly -k "resume or detach or cancel_waiting or begin_clears or still_works or timer_runs" 2>&1 | tail -2; uv run --group dev ruff check plugins/factory/scripts/autopilot.py tests/test_autopilot.py; uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py tests/test_autopilot.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    .................                                                        [100%]
    17 passed, 208 deselected in 1.90s
    All checks passed!
    3 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/autopilot.py. Call Read before editing.]

### Call 33

Command:
    uv run --group dev pytest -q tests/test_modules.py tests/test_windows.py -n 4 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: these start a child without child_env(): ['autopilot.py:2255 in start_loop']
    E       assert not ['autopilot.py:2255 in start_loop']
    FAILED tests/test_modules.py::test_every_host_command_gets_child_env - Assert...
    1 failed, 695 passed in 9.87s

### Call 34

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    old='''# `memory_figures` runs `vm_stat` and `sysctl`, as `memory_pressure` runs `sysctl` (464), and
    # `process_list` runs `ps` (468).
    OWN_ENV = {
        "memory_pressure", "memory_figures", "process_list", "_stop", "_sdlc", "run_step", "_run_one",
        "_run_group", "_kill_group",
    }  # fmt: skip'''
    new='''# `memory_figures` runs `vm_stat` and `sysctl`, as `memory_pressure` runs `sysctl` (464),
    # `process_list` runs `ps` (468), and `start_loop` starts autopilot's own loop, with no marker (755).
    OWN_ENV = {
        "memory_pressure", "memory_figures", "process_list", "_stop", "_sdlc", "run_step", "_run_one",
        "_run_group", "_kill_group", "start_loop",
    }  # fmt: skip'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py -n 4 2>&1 | tail -1; uv run --group dev ruff format --check tests/test_modules.py
Exit: 0
Output:
    244 passed in 6.28s
    1 file already formatted
    [This command modified 1 file you've previously read: tests/test_modules.py. Call Read before editing.]

### Call 35

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_resume_with_no_run_says_so_and_exits_0 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'state': 'none', 'said': "no autopilot run to resume: a run is begun only behind the skill's question"}
    E       assert (1 == 0)
    1 failed in 0.24s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_resume_with_no_run_says_so_and_exits_0 tests/test_autopilot.py::test_resume_never_reopens_an_ended_run tests/test_autopilot.py::test_resume_beside_a_running_loop_starts_nothing 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'state': 'resumed', 'id': '20261231T020000Z', 'log': '.sdlc/reports/autopilot/20261231T020000Z/loop.log', 'said': 'resumed run 20261231T020000Z: its loop writes to .sdlc/reports/autopilot/20261231T020000Z/loop.log'}
    E       assert (0 == 0 and 'resumed' == 'ended'
    E
    E         - ended
    E         + resumed)
    E       AssertionError: {'state': 'resumed', 'id': '20261231T020000Z', 'log': '.sdlc/reports/autopilot/20261231T020000Z/loop.log', 'said': 'resumed run 20261231T020000Z: its loop writes to .sdlc/reports/autopilot/20261231T020000Z/loop.log'}
    E       assert (0 == 0 and {'state': 're...00Z/loop.log'} == {'state': 'ru...p is running'}
    E
    E         Differing items:
    E         {'state': 'resumed'} != {'state': 'running'}
    E         {'said': 'resumed run 20261231T020000Z: its loop writes to .sdlc/reports/autopilot/20261231T020000Z/loop.log'} != {'said': "nothing resumed: the run's loop is running"}
    E         Left contains 2 more items:

### Call 37

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_resume_never_reopens_an_ended_run tests/test_autopilot.py::test_resume_beside_a_running_loop_starts_nothing tests/test_autopilot.py::test_no_loop_starts_while_a_step_of_the_stopped_one_still_works 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {}
    E           assert (0 == 1)
    1 failed, 2 passed in 0.51s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_no_loop_starts_while_a_step_of_the_stopped_one_still_works 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: a held change never blocks the run
    E           assert (1 == 0)
    1 failed in 0.40s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_no_loop_starts_while_a_step_of_the_stopped_one_still_works tests/test_autopilot.py::test_resume_starts_the_loop_detached_and_returns tests/test_autopilot.py::test_the_detach_flags_by_platform 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ('SDLC_FACTORY_AUTOPILOT_RUN' not in {'AI_AGENT': 'claude-code_2-1-352_agent', 'BASH_DEFAULT_TIMEOUT_MS': '420000', 'BASH_MAX_TIMEOUT_MS': '900000', 'CLAUDECODE': '1', ...} and 'SDLC_FACTORY_TRAIN_RUN' not in
    E        +  where 'SDLC_FACTORY_AUTOPILOT_RUN' = factory.AUTOPILOT_RUN_ENV
    E        +  and   'SDLC_FACTORY_TRAIN_RUN' = <module 'factory_train' from '<path-to-clone>/.claude/worktrees/755-autopilot-resumes-after-a-crash/plugins/factory/scripts/train.py'>.TRAIN_RUN_ENV
    E        +    where <module 'factory_train' from '<path-to-clone>/.claude/worktrees/755-autopilot-resumes-after-a-crash/plugins/factory/scripts/train.py'> = factory.train
    E       AssertionError: assert {'creationflags': 512} == {'creationflags': 520}
    E
    E         Differing items:
    E         {'creationflags': 512} != {'creationflags': 520}

### Call 40

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_resume_starts_the_loop_detached_and_returns tests/test_autopilot.py::test_the_detach_flags_by_platform tests/test_autopilot.py::test_each_resume_appends_to_the_runs_loop_log tests/test_autopilot.py::test_resume_keeps_the_approved_bounds 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: - 2026-12-31T02:22:17Z resumed by autopilot --resume
    E         the first loop's output
    E
    E       assert 1 == 2
    E        +  where 1 = len(['- 2026-12-31T02:22:17Z resumed by autopilot --resume'])
    E       assert b'{\n "id": "...02:22:17Z"\n}' == b'{\n "id": "...calls": []\n}'
    E
    E         At index 9885 diff: b',' != b'\n'

### Call 41

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_each_resume_appends_to_the_runs_loop_log tests/test_autopilot.py::test_resume_keeps_the_approved_bounds tests/test_autopilot.py::test_a_cancel_waiting_when_a_loop_starts_ends_the_run tests/test_autopilot.py::test_begin_clears_a_cancel_left_from_before 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'state': 'ended', 'reason': 'the planner opened no seed: each candidate waits or was left', 'summary': '.sdlc/reports/autopilot/20261231T022227Z/summary.md', 'id': '20261231T022227Z', ...}
    E       assert (0 == 0 and 'the planner ...s or was left' == 'cancelled by...ilot --cancel'
    E
    E         - cancelled by autopilot --cancel
    E         + the planner opened no seed: each candidate waits or was left)
    E       AssertionError: assert not True
    E        +  where True = exists()
    E        +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-7049/test_begin_clears_a_cancel_lef0/main/.git/sdlc-factory-autopilot.cancel').exists

### Call 42

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_a_cancel_waiting_when_a_loop_starts_ends_the_run tests/test_autopilot.py::test_begin_clears_a_cancel_left_from_before tests/test_autopilot.py::test_begin_gives_the_command_a_timer_runs tests/test_autopilot.py::test_no_skill_or_allow_rule_grants_resume 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert (PosixPath('<tmp>/pytest-of-<user>/pytest-7050/test_begin_gives_the_command_a0/main') == PosixPath('/private/var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/
    E        +  where PosixPath('<tmp>/pytest-of-<user>/pytest-7050/test_begin_gives_the_command_a0/main') = Path('<tmp>/pytest-of-jafaeldo
    E
    E         - hour
    E         + day)
    E       AssertionError: ['<path-to-clone>/.claude/worktrees/755-autopilot-resumes-after-a-crash/plugins/factory/skills/autopilot/SKILL.md: a bash block runs it']
    E       assert not ['<path-to-clone>/.claude/worktrees/755-autopilot-resumes-after-a-crash/plugins/factory/skills/autopilot/SKILL.md: a bash block runs it']
    2 failed, 2 passed in 10.60s

### Call 43

Command:
    git diff --stat && uv run --group dev pytest -q tests/test_autopilot.py -p no:randomly -n 4 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
     plugins/factory/scripts/autopilot.py | 120 ++++++++++++++-
     plugins/factory/scripts/factory.py   |   1 +
     tests/test_autopilot.py              | 282 +++++++++++++++++++++++++++++++++++
     tests/test_modules.py                |   6 +-
     4 files changed, 400 insertions(+), 9 deletions(-)
    225 passed in 21.94s

### Call 44

Command:
    S=$(mktemp -d) && git -C "$S" init -q -b main && git -C "$S" commit -q --allow-empty -m init && F=$PWD/plugins/factory/scripts/factory.py && (cd "$S" && uv run --quiet --script "$F" autopilot --resume; echo "exit $?"; ls .git | grep -c autopilot)
Exit: 1
Output:
    {
      "state": "none",
      "said": "no autopilot run to resume: a run is begun only behind the skill's question"
    }
    exit 0
    0

### Call 45

Command:
    S=$(mktemp -d) && git -C "$S" init -q -b main && git -C "$S" commit -q --allow-empty -m init && F=$PWD/plugins/factory/scripts/factory.py && cat > "$S/.git/sdlc-factory-autopilot.json" <<'EOF'
    {"id": "20261231T000000Z", "started": "2026-12-31T00:00:00Z", "planned_out": "the plan is spent", "bounds": {"usd": 1.0, "hours": 1.0, "seeds": [], "themes": [], "level": 1}, "calls": [], "waves": [], "plans": [], "seeds": {}, "changes": {}, "config": {"enabled": true, "parallel": 1, "wait": 30, "debt": 40, "risk": 30, "guards": [], "land_batch": 3, "debt_weights": {}, "risk_weights": {}}}
    EOF
    printf 'cancel\n' > "$S/.git/sdlc-factory-autopilot.cancel" && cd "$S" && uv run --quiet --script "$F" autopilot --resume; echo "exit $?"; for i in $(seq 60); do grep -q '"state": "ended"' .sdlc/reports/autopilot/20261231T000000Z/loop.log 2>/dev/null && break; sleep 1; done; cat .sdlc/reports/autopilot/20261231T000000Z/loop.log | head -8; uv run --quiet --script "$F" autopilot --resume; echo "exit $?"; git status --porcelain | wc -l
Exit: 0
Output:
      "log": ".sdlc/reports/autopilot/20261231T000000Z/loop.log",
      "said": "resumed run 20261231T000000Z: its loop writes to .sdlc/reports/autopilot/20261231T000000Z/loop.log"
    }
    exit 0
    - 2026-12-31T02:23:41Z resumed by autopilot --resume
    {
      "state": "ended",
      "reason": "cancelled by autopilot --cancel",
      "summary": ".sdlc/reports/autopilot/20261231T000000Z/summary.md",
      "id": "20261231T000000Z",
      "started": "2026-12-31T00:00:00Z",
      "ended": "2026-12-31T02:23:41Z",
    {
      "state": "ended",
      "id": "20261231T000000Z",
      "said": "nothing resumed: run 20261231T000000Z has ended (cancelled by autopilot --cancel); a new run is a new --begin"
    }
    exit 0
           0
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/755-autopilot-resumes-after-a-crash

### Call 46

Command:
    grep -n "autopilot" docs/FEATURES.md | head -20; git grep -n "\-\-summary\b" -- README.md docs plugins/factory/README.md | grep -i "cancel" | head
Exit: 0
Stages: 1 1 0
Output:
    59:- **`land deploy`**: a host's deploy of a landed change, `[commands] land_deploy` with `{id}`, which `sdlc.py close` runs once from the main checkout after the push and before the cleanup, never retried, and nothing read into what it pri
    89:- **`amend`**: the second fixed edit of an approved Tier 2 spec, beside moving a requirement to Verification: one numbered requirement added, marked `(added by D<n>)`, by `factory.py amend`, only on the person's blocking answer starting
    90:- **`rewrite`**: the third fixed edit of an approved Tier 2 spec, beside `amend` and moving a requirement to Verification: one requirement changed to the person's words, marked `(changed by D<n>)`, or struck through, marked `(dropped by
    94:- **`trial`**: a temporary trial of Claude Code's `/code-review` beside the factory's code reviewer, on while the base branch's `.sdlc/factory.toml` sets `[trial] code-review = true`: a change's first full review round, never autopilot's
    127:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own) and bounds: it plans the register's s
    234:- **`Sdlc-Landed`**: who gave a factory landing its approval: the person, the WAIT itself (`by=auto`, which keeps its name), or the factory's autopilot (`by=autopilot`), three values never read as one another. Specified: `plugins/factor

### Call 47

Command:
    python3 - <<'EOF'
    p='docs/FEATURES.md'
    s=open(p).read()
    old="until a budget, the dollar cap or the hours run out, then writes a summary to review. Overlaps: `command:schedule` (keep)."
    new="until a budget, the dollar cap or the hours run out, then writes a summary to review. A run whose loop's process ended is carried on by `factory.py autopilot --resume`, which a local scheduled task may call at any time: it never begins or reopens a run, and starts no loop while a step of the stopped one still works. Overlaps: `command:schedule` (keep)."
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_skills.py -n 4 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 91%]
    ...............................................................          [100%]
    783 passed in 2.34s

### Call 48

Command:
    git grep -nE "\-\-summary.*\-\-cancel|\-\-cancel.*\-\-summary|preview\|--begin|five modes|autopilot --(preview|begin|run|cancel|summary)" -- README.md docs plugins/factory/README.md AGENTS.md plugins/factory/scripts/*.py | grep -v "^plugins/factory/scripts/autopilot.py:.*TRAIN_COMMANDS" | head -20
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/README.md:2006:yes it begins the run (`factory.py autopilot --begin`, which fixes the goal, the bounds, the
    plugins/factory/README.md:2009:in the background (`autopilot --run`, under `sdlc-factory-autopilot-run.lock`). The script is the
    plugins/factory/README.md:2028:Each pass of the loop reads the off switch (`autopilot --cancel` writes
    plugins/factory/scripts/autopilot.py:61:UNDER_WAY = "an autopilot --run is under way"
    plugins/factory/scripts/autopilot.py:2156:        return "cancelled by autopilot --cancel"
    plugins/factory/scripts/autopilot.py:2245:    """`factory.py autopilot --run`, started in the main checkout as a process of its own and
    plugins/factory/scripts/autopilot.py:2647:    """`autopilot --preview|--begin|--run|--cancel|--summary|--resume`: the one WAIT's words, the
    plugins/factory/scripts/autopilot.py:2696:                return factory.emit({"refusals": ["no autopilot --run is under way"]}, 1)
    plugins/factory/scripts/factory.py:7837:# `run_records.AUTOPILOT_RUN_LOCK`, which `autopilot --run` holds for its whole life on an open
    plugins/factory/scripts/factory.py:7842:BY_AUTOPILOT_REFUSED = "--by autopilot is autopilot's alone: no autopilot --run holds its lock"
    plugins/factory/scripts/factory.py:7875:    """Whether this process is one of a live `autopilot --run`'s children in this repo: the env
    plugins/factory/scripts/factory.py:13996:    child, `AUTOPILOT_BY` for an `autopilot --run` child (each told by its loop's marker,

### Call 49

Command:
    git grep -nE "read between steps|autopilot.cancel|loop\.log|still_working|busy_live" -- README.md docs plugins/factory/README.md AGENTS.md plugins/factory/skills .sdlc/*.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:2018:returns without waiting. The loop's output goes to `loop.log` in the run's folder, after one stamped
    plugins/factory/README.md:2029:`sdlc-factory-autopilot.cancel`, read between steps and as a loop starts, so a cancel sent while a

### Call 50

Command:
    uv run --quiet --script scripts/sdlc.py accept 755 2>&1 | tail -20
Exit: 0
Stages: 0 0
Output:
          "name": "The docs name the resume",
          "command": "grep -qF '**Resuming after a crash** (755)' plugins/factory/README.md\ngrep -qF '`loop.log`' plugins/factory/README.md\ngrep -qzE 'read[[:space:]]+between[[:space:]]+steps[[:space:]]+and[[:space:]]+as[[:space:]]+a[[:space:
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "6b13a098f5eafcc1a5a108df60ed49e0c99c9c6d",
      "problems": [],
      "warnings": [
        "checks.md: ## The docs name the resume: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }

### Call 51

Command:
    python3 - <<'EOF'
    p='.sdlc/work/755-autopilot-resumes-after-a-crash/checks.md'
    s=open(p).read()
    reps={
    "grep -qF '**Resuming after a crash** (755)' plugins/factory/README.md":
    "grep -qzE '[*][*]Resuming[[:space:]]+after[[:space:]]+a[[:space:]]+crash[*][*][[:space:]]+[(]755[)]' plugins/factory/README.md",
    "grep -cF 'it could resume a begun one' plugins/factory/README.md | grep -qx 0":
    "grep -czE 'it[[:space:]]+could[[:space:]]+resume[[:space:]]+a[[:space:]]+begun' plugins/factory/README.md | grep -qx 0",
    "grep -qF 'factory.py autopilot --resume' docs/FEATURES.md":
    "grep -qzE 'factory[.]py[[:space:]]+autopilot[[:space:]]+--resume' docs/FEATURES.md",
    "grep -qF '`--resume` (`resume()`, 755)' plugins/factory/scripts/autopilot.py":
    "grep -qzE '`--resume`[[:space:]]+[(]`resume[(][)]`, 755[)]' plugins/factory/scripts/autopilot.py",
    }
    for a,b in reps.items():
        assert s.count(a)==1,a
        s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --quiet --script scripts/sdlc.py accept 755 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], d['problems'], d['warnings'], [c['passed'] for c in d['checks']])"
Exit: 0
Stages: 0 0
Output:
    True [] [] [True, True]

### Call 52

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 755 2>&1 | tail -15
Exit: 1
Stages: 1
Output:
    E501 Line too long (101 > 100)
        --> tests/test_modules.py:1764:101
         |
    1762 | # `_kill_group` runs `taskkill` on Windows, a fixed tool, to end the landing probe's tree (365);
    1763 | # `memory_figures` runs `vm_stat` and `sysctl`, as `memory_pressure` runs `sysctl` (464),
    1764 | # `process_list` runs `ps` (468), and `start_loop` starts autopilot's own loop, with no marker (755).
         |                                                                                                     ^
    1765 | OWN_ENV = {
    1766 |     "memory_pressure", "memory_figures", "process_list", "_stop", "_sdlc", "run_step", "_run_one",
         |

    Found 1 error.

### Call 53

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 755 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    All checks passed!
    556 files already formatted
    remote-gate-time 7.424 tests/test_git_reads.py
    remote-gate-time 56.441 tests/test_land_direct_train.py
    remote-gate-time 9.750 tests/test_patch_lifecycle.py
    remote-gate-time 2.254 tests/test_prompts.py
    remote-gate-time 6.474 tests/test_register_move.py
    remote-gate-time 6.962 tests/test_registry.py
    remote-gate-time 28.350 tests/test_remote_gate.py
    remote-gate-time 25.997 tests/test_sdlc.py
    remote-gate-time 5.555 tests/test_unrun.py
    remote-gate-time 2.953 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - AssertionError: a child process the memo isn't emptied for: ['autopilot.py:start_loop']
    Remote gate red (red at gate (2): pytest): run 52886175319
    755-autopilot-resumes-after-a-crash: the remote gate warns: the gate mirror's Actions budget runs out in about 0.8 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $4 would carry it there

### Call 54

Command:
    grep -n "def test_every_child_process_empties_the_memo" -A40 tests/test_git_reads.py | head -60
Exit: 0
Stages: 0 0
Output:
    326-    assert stopped == [], f"a server stopped with no forget right after: {stopped}"
    327-
    328-
    329-@pytest.mark.portable
    330-def test_a_lock_or_a_wait_empties_the_memo(tmp_path) -> None:
    331-    """385 R3: a lock taken through `_try_lock()` empties the memo, so a tip another process moved
    332-    while it waited is read anew; and every function in the factory's scripts that sleeps empties
    333-    it too."""
    334-    root = _repo(tmp_path)
    335-    fd = os.open(tmp_path / "a.lock", os.O_RDWR | os.O_CREAT, 0o644)
    336-    try:
    337-        with factory.git_memo():
    338-            old = factory._git(root, "rev-parse", "HEAD")
    339-            _git(root, "commit", "-q", "--allow-empty", "-m", "moved")
    340-            assert factory._git(root, "rev-parse", "HEAD") == old, "the memo's, as yet"
    341-            assert factory._try_lock(fd)
    342-            new = factory._git(root, "rev-parse", "HEAD")
    343-            factory._unlock(fd)
    344-    finally:
    345-        os.close(fd)

### Call 55

Command:
    uv run --group dev pytest -q tests/test_git_reads.py tests/test_autopilot.py -n 4 2>&1 | tail -1 && uv run --group dev ruff check plugins/factory/scripts/autopilot.py && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 755 2>&1 | tail -6
Exit: 0
Stages: 0 0
Output:
    269 passed in 22.81s
    All checks passed!
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    755-autopilot-resumes-after-a-crash: the remote gate warns: the gate mirror's Actions budget runs out in about 0.7 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $4 would carry it there

### Call 56

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 755 2>&1 | grep -iE "green|red|passed|failed|already" | tail -5; git status --short
Exit: 0
Output:
    755-autopilot-resumes-after-a-crash: this code already passed an earlier check (2026-12-31T02:35:08Z), which the round's snapshot takes as its gate; nothing ran
     M docs/FEATURES.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/autopilot/SKILL.md
     M tests/test_autopilot.py
     M tests/test_modules.py
    ?? .sdlc/work/

