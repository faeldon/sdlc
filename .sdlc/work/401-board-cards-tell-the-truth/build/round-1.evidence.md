# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b70c9c8f-3721-4759-ac53-3658a94ef502
Task: build

### Call 1

Command:
    ls .sdlc/work/401-board-cards-tell-the-truth/ && cat .sdlc/work/401-board-cards-tell-the-truth/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Approach

    In `scripts/sdlc.py`, give `column()` (or the entry it reads) a `loop_idle` fact: a train card
    (`progress` of kind `land` with a `train` place) whose landing is in flight while the train's run
    lock is free goes under Needs you, with a next step saying the landing loop isn't running and
    `/sdlc-factory:land` resumes it. Move the read-only lock try `board.py`'s `train_run_held()` makes
    to where `status` can share it, tried once a reading and only when such a card exists, and keep
    `_mark_unattended()` for the held case. In `next_action()`, return the factory run's step for an
    upgraded run (`factory_records.upgraded_build()`'s marker, or the `round-<P>.upgraded.md` file)
    before the plain `/sdlc:spec`. In `factory_records.cost()` and `factory.py`'s `run_cost()`, read
    with `errors="replace"` so an undecodable line is an unknown line, and keep the test that pins the
    two. Add the one sentence to `_spec_progress()`'s docstring that a recheck reads
    `waiting on you: spec draft` while it runs.

    Nits taken in: 2026-12-08-34.
    ?? .sdlc/work/401-board-cards-tell-the-truth/
    59eede6b Drop 386-cheap-tests
    72f897a7 Record why 386-cheap-tests was dropped
    2cf123da File 2026-12-16-12, 2026-12-16-13; Update 2026-12-15-9; Triage #391

### Call 2

Command:
    ls .sdlc/work/401-board-cards-tell-the-truth/runs; grep -n "2026-12-08-34" -A6 .sdlc/work/inbox.md | head -20; grep -n "train_run_held\|_mark_unattended\|def next_action\|def _spec_progress\|loop_idle\|unattended" scripts/board.py | head -50
Exit: 0
Output:
    machine-use.jsonl
    machine-waits.jsonl
    164:## [2026-12-08-34] [nit] D1's default assumes the `--recheck` gap is "stated in `_spec_progress()`'s docstring", and it isn't.
    165-
    166-Raised by the docs review of 319-designing-card-spec-step, round 2: scripts/board.py:659: D1's default assumes the `--recheck` gap is "stated in `_spec_progress()`'s docstring", and it isn't. The docstring names a first draft and a revi
    167-
    168-Theme: docs
    169-Paths: scripts/board.py
    170-Cost: S
    24:it runs unattended only while another process holds the train's run lock (`TRAIN_RUN_LOCK`, in
    133:# by a test): held by another process, a train card is being landed unattended.
    161:    _mark_unattended(home, changes)
    214:def _mark_unattended(home: Path, changes: list[dict]) -> None:
    215:    """Set `unattended` on each train card that isn't stopped while a `train --run` holds the run
    222:    if train and train_run_held(home):
    224:            p["unattended"] = True
    227:def train_run_held(home: Path) -> bool:
    678:def _spec_progress(entry: dict, folder: Path, now: float) -> dict | None:
    777:        "running": not stopped and fraction is None, "unattended": False,
    900:def next_action(entry: dict) -> str:

### Call 3

Command:
    sed -n 120,260p scripts/board.py; sed -n 670,800p scripts/board.py; sed -n 895,1060p scripts/board.py
Exit: 0
Output:
        folders = {f.name: f for f in _on_board(root)}
        folder = folders.get(change)
        if folder is None:
            return None
        target = (folder / rel).resolve()
        if not target.is_relative_to(folder.resolve()) or not target.is_file():
            return None
        return target


    # ---------------------------------------------------------------- the server


    def route(root: Path, path: str, notice: str | None = None) -> tuple[int, bytes, str]:
        """The answer to a GET of `path`, a Host already checked: (status, body, content type).
        `notice` is the server's word that this file changed and wouldn't load."""
        url = urlparse(path)
        if url.path == "/":
            return 200, PAGE.read_bytes(), "text/html"
        if url.path == "/state.json":

### Call 4

Command:
    grep -n "^def column\|^def needs_of\|def seen_stage\|def train_run_held\|TRAIN_RUN_LOCK\|upgraded" scripts/sdlc.py | head -40; grep -n "def landing\|def cost\|def upgraded_build\|STEP\b\|def train_place" scripts/factory_records.py | head
Exit: 0
Output:
    2131:                # an upgraded run's round P: a live build's scaffold is the plan being written,
    2135:                and (factory_records.first_build(folder) or factory_records.upgraded_build(folder))
    2618:        report["refusals"].append(f"{branch} is already Tier 2: a change is upgraded once")
    6814:def needs_of(rec: dict) -> list[str]:
    6947:def column(entry: dict) -> str:
    6974:def seen_stage(entry: dict, folder: Path, home: Path, trunk: str | None) -> str | None:
    147:STEP = Path("runs") / "step.md"
    148:STEP_RE = re.compile(r"^STEP: ([a-z]+)\s*$")
    191:LAND_STEP = Path("runs") / "land-step.md"
    370:        rec = read_step((folder / STEP).read_text(encoding="utf-8", errors="replace"))
    391:        lines = (folder / LAND_STEP).read_text(encoding="utf-8", errors="replace")
    405:def landing(folder: Path, stage: str | None) -> tuple[bool, str | None]:
    407:    `test` or `shipped`, a `runs/land-step.md` opening with a `STEP:` line that names a step of
    409:    with `STEP:` is the board's problem, worded as it words it; no record, or one at any other
    415:        text = (folder / LAND_STEP).read_text(encoding="utf-8", errors="replace")
    421:        return False, f"{LAND_STEP.as_posix()} doesn't open with STEP:"

### Call 5

Command:
    sed -n 6940,6975p scripts/sdlc.py; sed -n 400,430p scripts/factory_records.py; grep -n "def upgraded_build" -A15 scripts/factory_records.py; grep -n "def cost\b\|def cost(" -A40 scripts/factory_records.py | head -60
Exit: 0
Output:
    897-    usd, by_role, by_model = 0.0, {}, {}
    898-    for row in last.values():
    899-        value = row.get("cost_usd")
    900-        if not isinstance(value, int | float):
    901-            unknown += 1
    902-            continue
    903-        usd += value
    904-        for split, key in ((by_role, "role"), (by_model, "model")):
    905-            name = str(row.get(key) or "unknown")
    906-            split[name] = round(split.get(name, 0.0) + value, 4)
    907-    return {
    908-        "usd": round(usd, 4), "by_role": by_role, "by_model": by_model, "runs": runs,
    909-        "unknown": unknown, "duration_ms": duration,
    910-    }  # fmt: skip
    911-
    912-
    913-# ---------------------------------------------------------------- a run's files in history
    914-#
    915-# Close's measure step reads them on the change's branch, through the caller's `show` and
    916-# `listing` (see the docstring); the board's typical times read the gate files at a `Close`

### Call 6

Command:
    grep -n "def run_cost" -A40 plugins/factory/scripts/factory.py; grep -rn "run_cost" tests/*.py | head
Exit: 0
Output:
    8442-            continue
    8443-        usd += cost
    8444-        for split, key in ((by_role, "role"), (by_model, "model")):
    8445-            name = str(row.get(key) or "unknown")
    8446-            split[name] = round(split.get(name, 0.0) + cost, 4)
    8447-    return {
    8448-        "usd": round(usd, 4), "by_role": by_role, "by_model": by_model,
    8449-        "runs": runs, "unknown": unknown, "tokens": tokens,
    8450-    }  # fmt: skip
    8451-
    8452-
    8453-def check_line(folder: Path) -> str:
    8454-    """The sentence that tells the builder and the resolver how to run the whole suite in a gate
    8455-    slot: this factory's own `check`, by its absolute path, which is never committed (a reply
    tests/test_board.py:344:    mine, theirs = sdlc.factory_records.cost(folder), factory.run_cost(folder)
    tests/test_factory_agent.py:225:    cost = factory.run_cost(folder)
    tests/test_factory_agent.py:237:    cost = factory.run_cost(folder)
    tests/test_factory_agent.py:246:    assert factory.run_cost(folder)["usd"] == 0.2
    tests/test_factory_agent.py:251:    assert factory.run_cost(folder)["unknown"] == 2
    tests/test_factory_agent.py:490:def test_the_hand_back_says_what_the_run_cost(tmp_path, capsys) -> None:

### Call 7

Command:
    sed -n 320,360p tests/test_board.py; grep -n "unattended\|train_run_held\|TRAIN_RUN_LOCK" tests/*.py | head -30; grep -n "in_flight" scripts/sdlc.py scripts/board.py | head -20
Exit: 0
Output:
    tests/test_board.py:2697:    assert cards["031-draft-eject"]["progress"]["unattended"] is False
    tests/test_board.py:2698:    assert cards["032-draft-plain"]["progress"]["unattended"] is False
    tests/test_board.py:2700:    assert _cards(repo)["030-draft-land"]["progress"]["unattended"] is False
    tests/test_board.py:2706:    free, is not unattended: a loop that died mid-step, or steps run by hand."""
    tests/test_board.py:2709:    assert _cards(repo)["030-draft-land"]["progress"]["unattended"] is False
    tests/test_board.py:2712:    assert _cards(repo)["030-draft-land"]["progress"]["unattended"] is False
    tests/test_board.py:2737:    monkeypatch.setattr(board, "train_run_held", lambda home: calls.append(home) or True)
    tests/test_board.py:2742:    assert cards["032-draft-plain"]["progress"]["unattended"] is False
    tests/test_board.py:2744:    assert _cards(repo)["030-draft-land"]["progress"]["unattended"] is True
    tests/test_board.py:2749:def test_the_page_says_unattended_only_from_the_lock() -> None:
    tests/test_board.py:2750:    """167 R11: the page says a train runs unattended only on `p.unattended`, as text."""
    tests/test_board.py:2754:    text = "running unattended: train --run takes each step"
    tests/test_board.py:2757:    assert re.search(r"if \(land && p\.unattended\) parts\.push\(h\(", lines[0]), lines[0]
    tests/test_board.py:2758:    assert "unattended" not in row.replace(lines[0], ""), "no other condition shows it"
    tests/test_modules.py:154:    "TRAIN_RUN_LOCK",
    tests/test_skills.py:1952:def test_land_runs_the_train_unattended() -> None:
    scripts/sdlc.py:6953:    factory's files still say, or a factory landing in flight at `test`, `in_flight` from
    scripts/sdlc.py:6964:    if stage in ("shipped", "dropped") or entry.get("in_flight") or entry.get("shipping"):
    scripts/sdlc.py:12670:        reading["in_flight"], problem = factory_records.landing(folder, rec["stage"])
    scripts/board.py:500:    entry["in_flight"] = sdlc.factory_records.landing(folder, rec["stage"])[0]

### Call 8

Command:
    sed -n 2620,2750p tests/test_board.py; sed -n 12630,12700p scripts/sdlc.py; sed -n 470,560p scripts/board.py
Exit: 0
Output:
            token = <redacted> if quoted else (line.split() or [""])[0]
            token = <redacted>
            token = <redacted> (new)").rstrip(":,").strip()
            if token and ("/" in token or "." in token) and "<" not in token:
                <redacted>
        return list(dict.fromkeys(named))


    def _plan_hint(entry: dict, folder: Path, home: Path, trunk: str | None) -> dict | None:
        """`{"named", "touched"}` for a Tier 2 factory change whose filled `plan.md` names a path:
        how many of those its branch has touched so far (a named directory, by any path under it)."""
        path = folder / "plan.md"
        if entry["tier"] != 2 or not path.is_file() or sdlc.is_unfilled(path):
            return None
        named = _plan_named(path.read_text(encoding="utf-8", errors="replace"))
        if not named:
            return None
        paths = set(sdlc.touched_paths(entry, folder, home, trunk))
        hit = [
            n for n in named if n in paths or n.endswith("/") and any(p.startswith(n) for p in paths)

### Call 9

Command:
    sed -n 6814,6940p scripts/sdlc.py; grep -n "PRECEDENCE\|^BOTH\|BOTH =" tests/test_board.py | head; grep -n "_lock_held\|def _release\|_try_lock" scripts/board.py scripts/sdlc.py | head
Exit: 0
Output:
        unshipped = {**rec, "shipping": None}
        return (
            rec.get("stage") == "test" and rec.get("decision") == "ESCALATE" and not needs_of(unshipped)
        )


    1462:PRECEDENCE = [
    1531:BOTH = {
    1572:    [(PRECEDENCE[i], PRECEDENCE[j]) for i in range(len(PRECEDENCE))
    1573:     for j in range(i, len(PRECEDENCE))],
    scripts/board.py:228:    """Whether another process holds the train's run lock now (`_lock_held()`)."""
    scripts/board.py:229:    return _lock_held(home, TRAIN_RUN_LOCK)
    scripts/board.py:237:def _lock_held(home: Path, name: str) -> bool:
    scripts/board.py:250:        if not sdlc._try_lock(fd):
    scripts/board.py:288:    if _lock_held(home, records.AUTOPILOT_RUN_LOCK):
    scripts/board.py:353:def _release(fd: int) -> None:
    scripts/sdlc.py:3460:# (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `DEFAULTS["gate_jobs"]`, `_try_lock()`,
    scripts/sdlc.py:3735:def _try_lock(fd: int) -> bool:
    scripts/sdlc.py:3781:        if _try_lock(fd):
    scripts/sdlc.py:3941:        _try_lock(fd)

### Call 10

Command:
    sed -n 1440,1640p tests/test_board.py; sed -n 345,370p scripts/board.py; sed -n 3730,3760p scripts/sdlc.py; grep -n "def train_run_held" -B3 -A20 scripts/sdlc.py scripts/factory_records.py
Exit: 0
Output:
            os.lseek(fd, 0, os.SEEK_SET)
            try:
                msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
            except OSError as e:
                if e.errno in (errno.EACCES, getattr(errno, "EDEADLOCK", 36)):
                    return False
                raise
            return True
        import fcntl

        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return False
        return True


    def _wait_text(seconds: float) -> str:
        return f"{seconds / 60:g} minutes" if seconds >= 60 else f"{seconds:g} seconds"

### Call 11

Command:
    grep -n "def _unlock\|def _release\|LOCK_UN\|LK_UNLCK" scripts/sdlc.py | head; sed -n 130,175p tests/test_modules.py; grep -n "train_run_held\|_lock_held\|board\._release\|board\.TRAIN" tests/*.py scripts/*.py | grep -v "^scripts/board.py"
Exit: 0
Output:
        "RUN_STOPS",
        "RERUN",
        "PUT_BACK",
        "run_lock",
        "_run_env",
        "_run_one",
        "_run_group",
        "_run_plan",
        "_run_end",
        "_run_loop",
        "_rebase_settling",
        "cmd_resolve",
        "cmd_land_verdicts",
        "land_verdict",
        # 185: the train's clearance of a change's acceptance checks, which `agent --task
    tests/test_board.py:2680:    assert board.TRAIN_RUN_LOCK == factory.landing.TRAIN_RUN_LOCK
    tests/test_board.py:2737:    monkeypatch.setattr(board, "train_run_held", lambda home: calls.append(home) or True)
    tests/test_board.py:3958:        board._release(held)
    tests/test_board.py:3989:    real = board._lock_held
    tests/test_board.py:3991:        board, "_lock_held", lambda home, name: calls.append(name) or real(home, name)

### Call 12

Command:
    sed -n 3755,3775p scripts/sdlc.py; sed -n 3940,4000p tests/test_board.py; grep -n "copies\|_release\|_lock_held" tests/test_modules.py | head -20
Exit: 0
Output:
    @pytest.mark.portable
    83:    "_update_cache_path", "installed_check", "update_report", "latest_release", "_stale",
    251:    "release_state", "spend_hold", "hold_release", "_pause", "hold_wait", "cmd_hold",
    261:# 171 R7: `verdicts` and the records it writes, which the board's copies follow, stay.
    544:    and the records it writes, which the board's copies are pinned to, stay in `factory.py`."""
    611:    `test_every_shared_name_is_the_factorys` compares `factory_records.py`'s copies; the module's
    675:    `test_every_shared_name_is_the_factorys` compares `factory_records.py`'s copies; the module's
    732:    `test_every_shared_name_is_the_factorys` compares `factory_records.py`'s copies; the module's
    881:    it by path; the factory runs `sdlc.py` as a process (`_sdlc()`), and copies what it parses."""
    997:    "cmd_lookup", "cmd_accept", "cmd_gate", "_host_scope", "_run_host_cases", "cmd_release",
    1165:    ("updates.py", "latest_release"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    1178:    ("updates.py", "latest_release"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    1241:    ("updates.py", "latest_release"): [
    1404:# R3: the names the copies had before, in `sdlc.py`, `closing.py` and `board.py`.
    1420:# R4: core's own rules over the records, and the copies of what isn't a run's record.
    1675:    """Whether `value` is plain data, so two copies of it compare by value: no function, no
    1686:    items, so two copies loaded apart compare equal when they say the same."""
    1718:    compares, so none of `factory_records.py`'s copies drops out of the pin."""
    1733:    compares, so none of `factory_records.py`'s copies drops out of its pin."""
    2021:    """245 R13: the board's budgets and dollars are autopilot's own: `factory_records`' copies of

### Call 13

Command:
    sed -n 3775,3800p scripts/sdlc.py; grep -n "^def _common\|^def common_dir\|^def git_common\|def _git_common" scripts/sdlc.py; grep -n "def cmd_status" -A5 scripts/sdlc.py | head; grep -n "^def analyze\|^def status_report\|def _status" scripts/sdlc.py | head
Exit: 0
Output:
        except OSError:
            return False
        finally:
            os.close(fd)


    def _drop_pair(content: Path, lock: Path, fd: int | None) -> None:
        """`factory.py`'s `_drop_pair()`: a ticket's or a hold's `content` first, then its `lock` let
        go (`fd`, when this process holds it) and removed, each step on its own."""
        for step in ("json", "fd", "lock"):
            try:
                if step == "json":
                    content.unlink(missing_ok=True)
                elif step == "fd" and fd is not None:
                    _slot_unlock(fd)
                    os.close(fd)
    917:def git_common_dir(root: Path) -> Path | None:
    2063:def analyze(root: Path, today: date | None = None) -> dict:
    3310:def _status_lines(checkout: Path) -> set[str]:
    5782:def _status_entries(tree: Path) -> list[tuple[str, str]]:

### Call 14

Command:
    sed -n 917,935p scripts/sdlc.py; awk 'NR>=12560 && NR<=12632 && /^def /{print NR": "$0}' scripts/sdlc.py; sed -n 12600,12632p scripts/sdlc.py; grep -n "def read_land_step" -A12 scripts/factory_records.py
Exit: 0
Output:
            ci_reading.base_ci(home, cfg, ci_reading.CI_EVERY), cfg["release"]["remote"]
        ):
            a["problems"].append(ci)
        # Here, not in `analyze()`: a stale base is a nudge, and `vet --strict` refuses on any problem.
        for rec in a["open"] + a["ready"]:
            rec["behind"] = behind_trunk(home, f"{rec['id']}-{rec['slug']}", a["trunk"])
        now = datetime.now(UTC).timestamp()
    831:def read_land_step(text: str) -> dict | None:
    832-    """`runs/land-step.md`'s fields, as `factory.py`'s `read_land_step()` reads them (a test pins
    833-    the two), or None when it doesn't open with a `STEP:` line."""
    834-    lines = text.splitlines()
    835-    step = STEP_RE.match(lines[0]) if lines else None
    836-    if not step:
    837-        return None
    838-
    839-    def field(regex: re.Pattern) -> str | None:
    840-        found = [m.group(1) for m in map(regex.match, lines) if m]
    841-        return found[0] if found else None
    842-
    843-    rnd, moves, limit = field(ROUND_RE), field(MOVES_RE), field(LIMIT_RE)

### Call 15

Command:
    sed -n 1400,1470p tests/test_modules.py
Exit: 0
Output:
            and node.func.attr == "spec_from_file_location"
            and any(
                isinstance(c, ast.Constant) and isinstance(c.value, str) and name in c.value
                for arg in node.args
                for c in ast.walk(arg)
            )
        ]


    def _docstrings(tree: ast.AST) -> set[int]:
        """The ids of every docstring's node: a module's, a class's or a function's first string."""
        found = set()
        for node in ast.walk(tree):
            body = getattr(node, "body", None)
            if not isinstance(node, ast.Module | ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef):
                continue
            first = body[0] if body else None
            if (
                isinstance(first, ast.Expr)
                and isinstance(first.value, ast.Constant)

### Call 16

Command:
    grep -n "idle_waits\|\"landing\"\|'landing'\|upgraded_build" tests/test_modules.py | head; grep -n "^[A-Z_]* = {\|^[A-Z_]* = (" tests/test_modules.py | sed -n 1,60p | awk -F: '$1>1300 && $1<1410'
Exit: 0
Output:
    303:        "landing",
    307:        id="landing",
    417:        pytest.param(FACTORY_PY, LANDING_PY, LANDING_NAMES, id="landing"),
    847:        pytest.param(LANDING_PY, "factory", id="landing"),
    1360:    "opening", "no_verdict", "read_stop", "read_land_stop", "landing", "first_build",
    1361:    "upgraded_build", "newest_round", "reasons", "reading", "read_step", "read_land_step",
    1401:    "ANSWER_TASKS", "idle_waits",
    1414:    "factory_first_build", "factory_upgraded_build", "factory_newest_round", "factory_reasons",
    2280:    got = records.idle_waits(show, listing, _at("12:40"))
    2283:    empty = records.idle_waits(*_branch({}), _at("12:40"))
    1341:RECORD_NAMES = {
    1405:OLD_NAMES = {

### Call 17

Command:
    sed -n 1330,1360p tests/test_modules.py; grep -n "RECORD_NAMES" tests/test_modules.py
Exit: 0
Output:
        "KEPT_RE", "DROPPED_RE", "STOPPED_RE", "NEXT_RE", "PROBLEM_RE", "STEP_RE", "AFTER_RE",
        "ROUND_RE", "UPGRADED_FILE_RE", "LIMIT_RE", "REVIEWERS_RE", "SINCE_RE", "STUCK_RE",
        "UNTESTABLE_RE", "MOVES_RE", "TRAIN_RE", "WAITS_RE", "GATE_FAIL_RE", "ATTEMPT_VERDICT_RE",
        "BUILD_RE", "SECONDS_RE", "WAITED_RE", "DEPTH_RE", "TRAIN_GATE_RE", "SCOPE_RE",
        # constants and paths
        "REASON_KINDS", "DECIDED", "SETTLED", "STOPPED", "STEP", "LAND_STEP", "LAND_STOPS",
        "LAND_STEPS", "AGENT_TIMEOUT", "RECONSIDER", "VERIFIED", "COSTS", "LAND_TIMES", "PAUSES",
        "REVIEWERS", "OPEN_BOX", "NO_DECISION", "GARBLED_LEDGER", "HAND_GATE", "CLONE_MARK",
        "HOME_MARK", "TMP_MARK", "USER_MARK", "TERM_MARK", "DEFUSE", "TERMS_FILE", "DECISION_FILE",
        "LEDGER_FILE", "BUILDER_SESSIONS", "SESSIONS", "ARCHIVE_RE", "MENDED", "KEPT_ANSWER",
        "CONFIRMED", "SUPERSEDED", "LOOK_SEEN", "PURPOSES", "WASTE", "EJECTIONS", "PARTS",
        "LAND_TRAIN", "LAND_ACCEPT", "SPEC_SESSIONS", "SPEC_DRAFT",
        # 245: autopilot's run, as the board's band reads it.
        "AUTOPILOT_STATE", "AUTOPILOT_RUN_LOCK", "AUTOPILOT_FILES", "review_debt", "change_risk",
        "autopilot_state",
        # readers
        "opening", "no_verdict", "read_stop", "read_land_stop", "landing", "first_build",
    1341:RECORD_NAMES = {
    1559:    assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
    1561:        left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))

### Call 18

Command:
    grep -n "upgrade" scripts/board.py scripts/factory_records.py | head -30; sed -n 1555,1575p tests/test_modules.py
Exit: 0
Output:
        """163 R3, R4: every copy is defined in the module and nowhere else, under no old name, and
        core's own rules over the records stay in `sdlc.py`."""
        defined = _defined(_tree(RECORDS_PY))
        assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
        for path in (SDLC_PY, CLOSING_PY, BOARD_PY, RETRO_PY):
            left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))
            left -= {name for script, name in UNRELATED if script == path.name}
            assert not left, f"{path.name} still defines {sorted(left)}"
        script = _defined(_tree(SDLC_PY))
        assert not CONSUMER_NAMES - script, f"sdlc.py lacks {sorted(CONSUMER_NAMES - script)}"
        moved = CONSUMER_NAMES & defined
        assert not moved, f"the module took core's own rules: {sorted(moved)}"


    def test_no_factory_record_is_named_outside_its_reader() -> None:
        """163 R5: no string in the core's scripts but the module's names a factory record, outside a
        docstring or a line of prose; the checker is shown to catch one first."""
        assert _names_a_record('text = (folder / "decision.md").read_text()\n')
        assert _names_a_record('p = f"{branch}:{folder}/runs/costs.jsonl"\n')
        assert not _names_a_record('def f():\n    """Reads `decision.md`."""\n')

### Call 19

Command:
    sed -n 486,530p scripts/factory_records.py; grep -n "specifying" scripts/board.py scripts/sdlc.py | head
Exit: 0
Output:
        None when none runs or a file won't read. A first draft: the newest id in
        `runs/spec-writer.sessions` has no `runs/costs.jsonl` row, so it hasn't returned, and the file
        is younger than `AGENT_TIMEOUT` at `now`, timed from its mtime. A revision resumes that
        session and appends no id, so its row is already there: it runs while `decisions.md` holds a
        `(person, revise)` line (`REVISION_RE`) and is newer than `runs/spec-draft.md`, which the
        revised draft rewrites, and younger than `AGENT_TIMEOUT`, timed from its mtime."""
        try:
            path = folder / SPEC_SESSIONS
            if not path.is_file():
                return None
            ids = path.read_text(encoding="utf-8", errors="replace").split()
            mtime = path.stat().st_mtime
            text = _text_or_empty(folder / COSTS)
            ledger, draft = folder / LEDGER_FILE, folder / SPEC_DRAFT
            revised = None
            if draft.is_file() and ledger.is_file():
                lines = ledger.read_text(encoding="utf-8", errors="replace").splitlines()
                asked = ledger.stat().st_mtime
    scripts/sdlc.py:6959:    `plan` whose spec is under way, `specifying` from `factory_records.specifying()`, is
    scripts/sdlc.py:6969:    if stage == "plan" and entry["mode"] == "factory" and entry.get("specifying"):

### Call 20

Command:
    grep -n "^def _landing_at\|^def _cards\|^def _status\|^def _run_at\|^def _spec_at\|^def _factory_plan\|status.*--json\|cli_status\|def _plan_card\|stage: plan" tests/test_board.py | head -30
Exit: 0
Output:
    129:def _cards(root: Path) -> dict[str, dict]:
    802:def _run_at(
    2030:def _status(root: Path, monkeypatch, capsys) -> tuple[str, dict]:
    2476:def _landing_at(
    3490:        assert "stage: plan" in intent.read_text(encoding="utf-8"), name
    4231:def _status_next(root: Path) -> dict:

### Call 21

Command:
    sed -n 2025,2050p tests/test_board.py; sed -n 2476,2510p tests/test_board.py; sed -n 802,840p tests/test_board.py; grep -n "_spec_progress\|spec draft\|def test.*spec" tests/test_board.py | head -20
Exit: 0
Output:
        "arbitrate": ["done", "done", "done", "current", "todo", "todo"],
        "rework": ["done", "done", "done", "done", "current", "todo"],
        "approve": ["done", "done", "done", "done", "done", "current"],
        "decide": ["done", "done", "paused", "todo", "todo", "todo"],
        "done": ["done"] * 6,
    }


    @pytest.mark.portable
    @pytest.mark.parametrize("step", list(TRACKS))
    def test_a_factory_card_shows_its_step_track(repo, step) -> None:
    970:def test_a_designing_card_shows_its_spec_step(repo) -> None:
    1029:    assert waits["steps"] == [{"name": "spec", "state": "paused", "label": "spec draft"}]
    1047:        "answer the spec draft's question in the session running /sdlc-factory:spec 021 (rerun "
    1054:def test_an_upgraded_runs_spec_keeps_its_paused_track(repo, drafted) -> None:
    1519:     "answer the spec draft's question in the session running /sdlc-factory:spec 016 (rerun it "
    2010:def test_a_written_spec_at_plan_needs_the_person(repo) -> None:
    3458:def test_a_plan_change_being_specified_is_designing(repo, monkeypatch, capsys) -> None:
    4339:def test_a_seed_card_says_whether_its_spec_writer_runs_or_its_draft_waits(repo) -> None:
    4342:    file's mtime), `waits` for a Tier 1's draft or a Tier 2's spec draft, else `undrafted`; a file

### Call 22

Command:
    sed -n 1050,1085p tests/test_board.py; sed -n 3455,3500p tests/test_board.py; grep -n "^def _change\b\|^def _change(" -A25 tests/test_board.py | head -40
Exit: 0
Output:
    83-    ))  # fmt: skip
    84-    return folder
    85-
    86-
    87-@pytest.fixture
    88-def repo(tmp_path: Path) -> Path:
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

### Call 23

Command:
    grep -n "^def _placed\|^LABEL" -A12 tests/test_board.py | head -30; grep -n "def land_step_text" -A20 plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py | head -25
Exit: 0
Output:
    plugins/factory/scripts/factory.py-3931-    out: dict, since: str, after: str | None = None, problems: list[str] = ()
    plugins/factory/scripts/factory.py-3932-) -> str:
    plugins/factory/scripts/factory.py-3933-    """`runs/land-step.md`'s text: the step, the landing round, the moves followed and their
    plugins/factory/scripts/factory.py-3934-    bound, since when, the change's place in a train (`TRAIN: k of n`, when `out` has `train`),
    plugins/factory/scripts/factory.py-3935-    and on a stop the step it stopped after and why, each problem one line."""
    plugins/factory/scripts/factory.py-3936-    rnd = "" if out.get("round") is None else str(out["round"])
    plugins/factory/scripts/factory.py-3937-    lines = [
    plugins/factory/scripts/factory.py-3938-        f"STEP: {out['step']}", f"ROUND: {rnd}", f"MOVES: {out.get('moves') or 0}",
    plugins/factory/scripts/factory.py-3939-        f"LIMIT: {out.get('limit') or ''}", f"SINCE: {since}",
    plugins/factory/scripts/factory.py-3940-    ]  # fmt: skip
    plugins/factory/scripts/factory.py-3941-    if train := out.get("train"):
    plugins/factory/scripts/factory.py-3942-        lines.append(f"TRAIN: {train['k']} of {train['n']}")
    plugins/factory/scripts/factory.py-3943-    if waits := out.get("waits"):
    plugins/factory/scripts/factory.py-3944-        lines.append(f"WAITS: {waits}")
    plugins/factory/scripts/factory.py-3945-    if after:
    plugins/factory/scripts/factory.py-3946-        lines.append(f"AFTER: {after}")
    plugins/factory/scripts/factory.py-3947-    lines += [f"- PROBLEM: {' '.join(p.split())}" for p in problems]
    plugins/factory/scripts/factory.py-3948-    return "\n".join(line.rstrip() for line in lines) + "\n"
    plugins/factory/scripts/factory.py-3949-
    plugins/factory/scripts/factory.py-3950-

### Call 24

Command:
    sed -n 2749,2765p tests/test_board.py
Exit: 0
Output:
    def test_the_page_says_unattended_only_from_the_lock() -> None:
        """167 R11: the page says a train runs unattended only on `p.unattended`, as text."""
        html = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        row = html[html.index("function progressRow") :]
        row = row[: row.index("\n}\n")]
        text = "running unattended: train --run takes each step"
        lines = [line for line in row.splitlines() if text in line]
        assert len(lines) == 1 and html.count(text) == 1, "said once, in progressRow"
        assert re.search(r"if \(land && p\.unattended\) parts\.push\(h\(", lines[0]), lines[0]
        assert "unattended" not in row.replace(lines[0], ""), "no other condition shows it"


    @pytest.mark.portable
    def test_landing_typical_times_come_from_closed_factory_runs(repo) -> None:
        """133: the rows after the approver are the landing's: its reviews and arbitrations, and its
        gate from `build/land-<n>.gate.md`; a landing step is timed against them."""
        rows = [*RUN[:-2], _row("behaviour", 90), _row("arbiter", 30), _row("code", 70)]

### Call 25

Command:
    uv run --group dev pytest -q -x --no-header -p no:randomly tests/test_board.py -k "wont_decode or upgraded_run_at_plan or no_loop_running or loop_idle or upgraded-" 2>&1 | tail -30
Exit: 0
Output:
    scripts/factory_records.py:885: in cost
        for line in path.read_text(encoding="utf-8").splitlines():
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py:1028: in read_text
        return f.read()
               ^^^^^^^^
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <encodings.utf_8.IncrementalDecoder object at 0x10b1837d0>
    input = b'{"session": "s-1", "role": "builder", "cost_usd": 0.5}\n{"session": "s-\xff2", "role": "code", "cost_usd": 9}\n'
    final = True

    >   ???
    E   UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 70: invalid start byte

    <frozen codecs>:322: UnicodeDecodeError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_cost_file_with_a_byte_that_wont_decode_reads
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 526 deselected in 2.10s

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    t = p.read_text()
    old = '''    the file."""
        path = folder / COSTS
        if not path.is_file():
            return None
        last: dict[str, dict] = {}
        duration = runs = unknown = 0
        for line in path.read_text(encoding="utf-8").splitlines():
    '''
    new = '''    the file. Read as bytes, each line parsed by `json.loads()`, so a line holding a byte that
        won't decode is a `ValueError`, counted unknown like a line that won't parse (401)."""
        path = folder / COSTS
        if not path.is_file():
            return None
        last: dict[str, dict] = {}
        duration = runs = unknown = 0
        for line in path.read_bytes().splitlines():
    '''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new), newline="\n")
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''    the sessions that reported no cost and the lines that don't parse, which are skipped."""
        path = folder / COSTS
        last: dict[str, dict] = {}
        tokens = dict.fromkeys(USAGE_FIELDS, 0)
        runs = unknown = 0
        for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
    '''
    new = '''    the sessions that reported no cost and the lines that don't parse, which are skipped. Read as
        bytes, so a line holding a byte that won't decode is one that doesn't parse (401)."""
        path = folder / COSTS
        last: dict[str, dict] = {}
        tokens = dict.fromkeys(USAGE_FIELDS, 0)
        runs = unknown = 0
        for line in path.read_bytes().splitlines() if path.is_file() else []:
    '''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new), newline="\n")
    EOF
    uv run --group dev pytest -q --no-header tests/test_board.py -k "wont_decode or cost_is_summed" tests/test_factory_agent.py 2>&1 | tail -3
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 22, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_cost_file_with_a_byte_that_wont_decode_reads
    1 failed, 1 passed, 690 deselected in 33.70s

### Call 27

Command:
    uv run --group dev pytest -q --no-header tests/test_board.py tests/test_factory_agent.py -k "wont_decode or cost" -n 4 2>&1 | tail -3
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed in 2.10s

### Call 28

Command:
    uv run --group dev pytest -q --no-header tests/test_board.py -k "upgraded_run_at_plan or two_states" -n 4 2>&1 | grep -E "FAILED|passed|failed|AssertionError" | head -20
Exit: 0
Output:
    E       AssertionError: assert 'the factory ...session ended' == 'the landing ...its last step'
    tests/test_board.py:1633: AssertionError
    E       AssertionError: assert 'the factory ...session ended' == 'the landing ...its last step'
    tests/test_board.py:1633: AssertionError
    E       AssertionError: assert 'the factory ...session ended' == 'the landing ...its last step'
    tests/test_board.py:1633: AssertionError
    E       AssertionError: assert 'the factory ...session ended' == 'the landing ...its last step'
    tests/test_board.py:1633: AssertionError
    E       AssertionError: assert 'the factory ...session ended' == 'the landing ...its last step'
    tests/test_board.py:1633: AssertionError
    E       AssertionError: assert 'the factory ...session ended' == 'the landing ...its last step'
    tests/test_board.py:1633: AssertionError
    E       AssertionError: assert 'the factory ...session ended' == 'the landing ...its last step'
    tests/test_board.py:1633: AssertionError
    E       AssertionError: assert 'the factory ...session ended' == 'the landing ...its last step'
    tests/test_board.py:1633: AssertionError
    E       AssertionError: assert 'the factory ...session ended' == 'the landing ...its last step'
    tests/test_board.py:1633: AssertionError
    E       AssertionError: assert 'the factory ...session ended' == 'the landing ...its last step'
    tests/test_board.py:1633: AssertionError

### Call 29

Command:
    uv run --group dev pytest -q --no-header tests/test_board.py -k "upgraded_run_at_plan or two_states" -n 4 2>&1 | grep -E "^FAILED|passed|failed" | head -40
Exit: 0
Output:
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[landing loop idle-landing loop idle]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[landing loop idle-red gate]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[landing loop idle-closed]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[landing loop idle-held]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[landing loop idle-stopped]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[landing loop idle-upgraded]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[landing loop idle-decision pending]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[landing loop idle-its stage's step]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[landing loop idle-escalation pending]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[landing loop idle-defaults to confirm]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[upgraded-its stage's step]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[upgraded-upgraded]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[landing loop idle-acknowledge pending]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[landing loop idle-gate owed]
    FAILED tests/test_board.py::test_an_upgraded_run_at_plan_names_the_factory_build[None]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[landing loop idle-approver decided]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[landing loop idle-factory building]
    FAILED tests/test_board.py::test_an_upgraded_run_at_plan_names_the_factory_build[spec]
    18 failed, 216 passed, 68 skipped in 1.60s

### Call 30

Command:
    grep -n "^records\|records = \|^sdlc\b\|^import\|^from" scripts/board.py | head; grep -n "AUTOPILOT_RUN_LOCK" scripts/factory_records.py scripts/sdlc.py | head -5
Exit: 0
Output:
    19:records no step: a card at `plan` or `design` whose spec is still a scaffold shows a `spec` step,
    55:from __future__ import annotations
    57:import hashlib
    58:import importlib.util
    59:import itertools
    60:import json
    61:import os
    62:import re
    63:import statistics
    64:import threading
    scripts/factory_records.py:2156:# run lock there (`AUTOPILOT_RUN_LOCK`) and sums the run's costs from its report folder
    scripts/factory_records.py:2159:AUTOPILOT_RUN_LOCK = "sdlc-factory-autopilot-run.lock"

### Call 31

Command:
    sed -n 2150,2162p scripts/factory_records.py; grep -n "TRAIN_RUN_LOCK =" plugins/factory/scripts/*.py
Exit: 0
Output:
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
    plugins/factory/scripts/landing.py:3634:TRAIN_RUN_LOCK = "sdlc-factory-train-run.lock"

### Call 32

Command:
    sed -n 188,200p scripts/factory_records.py
Exit: 0
Output:
    # `_record_land()`): a `stop`, and a train's `eject`, name the step it stopped after and why.
    # `LAND_STOPS` are the steps the board and `status` read as a stop, and `LAND_STEPS` the steps the
    # board's track places (its `LAND_AT`), which are `factory.py`'s.
    LAND_STEP = Path("runs") / "land-step.md"
    LAND_STOPS = ("stop", "eject")
    LAND_STEPS = (
        "checks", "cases", "ship", "rebase", "stack", "wait", "resolve", "fix", "gate", "recheck",
        "review", "mend", "arbitrate", "close", "eject",
    )  # fmt: skip
    # A name a record from before the verifier became the arbiter holds, read as its name now: a role
    # (`costs.jsonl`'s `role`, `runs/<role>.sessions`), a build step or a landing step. `factory.py`'s.
    RENAMED = {"verifier": "arbiter", "verify": "arbitrate", "land-verify": "land-arbitrate"}
    MOVES_RE = re.compile(r"^MOVES: ?(\d*)\s*$")

### Call 33

Command:
    grep -n "^def ready_to_close" -A40 scripts/sdlc.py | grep -n '"id"\|"kind"\|"branch"' | head; sed -n 12694,12700p scripts/sdlc.py
Exit: 0
Output:
    16:5975-                {"id": m.group(1), "slug": m.group(2), "branch": branch, "worktree": str(tree),
    17:5976-                 "kind": kind}
    36:5995-                {"id": m.group(1), "slug": m.group(2), "branch": branch, "worktree": str(tree),
    37:5996-                 "kind": kind}
                "land_stop": factory_records.read_land_stop(folder) if rec["stage"] == "test" else None,
                "mode": "factory" if (folder / "runs").is_dir() else "manual",
                "change": f"{rec['id']}-{rec['slug']}",
                "now": datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
            }  # fmt: skip
            # A landing in flight, and a record that won't read, as the board reads them.
            reading["in_flight"], problem = factory_records.landing(folder, rec["stage"])

### Call 34

Command:
    grep -n "^def held_by_rebase" -A30 scripts/sdlc.py | grep -n "\"id\"\|append\|kind" | head; sed -n 12700,12712p scripts/sdlc.py
Exit: 0
Output:
    12:5992-        kind = _stage(work_dir(tree) / branch)
    13:5993-        if kind in ("shipped", "dropped"):
    14:5994-            out.append(
    15:5995-                {"id": m.group(1), "slug": m.group(2), "branch": branch, "worktree": str(tree),
    16:5996-                 "kind": kind}
            reading["in_flight"], problem = factory_records.landing(folder, rec["stage"])
            reading["problems"] += [problem] if problem else []
            # A train landing whose loop isn't running (401), as the board reads it.
            reading["loop_idle"] = loop_idle(folder, rec["stage"])
            # A ship by hand under way (245), read as the board reads it.
            rec["shipping"] = reading["shipping"] = shipping_of(
                home, reading["change"], rec["stage"], now
            )
            rec["needs"], rec["answered"] = needs_of(reading), answered(reading)
            rec["mend_running"] = mend_running(reading)
            # Its board column, by the one rule: how far a change built by hand has got, too.
            reading["needs"] = rec["needs"]
            reading["seen"] = seen_stage(reading, folder, home, a["trunk"])

### Call 35

Command:
    sed -n 18,30p scripts/board.py; grep -n "TRAIN_RUN_LOCK\|_mark_unattended" scripts/*.py tests/*.py docs/*.md AGENTS.md plugins/factory/README.md | grep -v "plugins/factory/scripts"
Exit: 0
Output:
    running while its newest spec-writer session hasn't returned, else waiting on the person once its
    draft is in (`_spec_progress()`, 319). A change landing (at
    `test` or `shipped` with a `runs/land-step.md`) shows the landing's track instead, from the step
    its last landing command recorded, a stop with its problems; a train card that isn't stopped says
    it runs unattended only while another process holds the train's run lock (`TRAIN_RUN_LOCK`, in
    the git common dir, `landing.py`'s name pinned by a test), opened read-only and never created,
    and tried only while such a card exists, so `land-step.md` alone never claims a live loop. Nothing
    here writes: four GET routes, every other method refused, `/file` serves only a file inside an
    open change's own folder, and `/autopilot` only the current autopilot run's `escalations.md` or
    `summary.md`, for a run id that is a stamp. A change `/sdlc:ship` works on carries `shipping`,
    its marker's step (`sdlc.shipping_of()`), which keeps it under Landing until ship asks its
    scripts/board.py:24:it runs unattended only while another process holds the train's run lock (`TRAIN_RUN_LOCK`, in
    scripts/factory_records.py:199:TRAIN_RUN_LOCK = "sdlc-factory-train-run.lock"
    scripts/factory_records.py:432:    (`TRAIN_RUN_LOCK`) says whether one runs (401). Never raises."""
    scripts/sdlc.py:3792:    """Whether another process holds the train's run lock now (`factory_records.TRAIN_RUN_LOCK`
    scripts/sdlc.py:3797:    return common is not None and _ticket_alive(common / factory_records.TRAIN_RUN_LOCK)
    tests/test_board.py:2700:        factory.landing.TRAIN_RUN_LOCK
    tests/test_board.py:2728:    assert board.TRAIN_RUN_LOCK == factory.landing.TRAIN_RUN_LOCK
    tests/test_modules.py:154:    "TRAIN_RUN_LOCK",
    AGENTS.md:373:lock (`TRAIN_RUN_LOCK` in the git common dir, passed to its children by `TRAIN_RUN_ENV`) that a

### Call 36

Command:
    sed -n 2722,2730p tests/test_board.py
Exit: 0
Output:
        return folder


    @pytest.mark.portable
    def test_the_run_lock_name_is_a_pinned_copy() -> None:
        """167 R12: the board's copy of the run lock's name is `landing.py`'s."""
        assert sdlc.factory_records.TRAIN_RUN_LOCK == factory.landing.TRAIN_RUN_LOCK

### Call 37

Command:
    uv run --group dev pytest -q --no-header tests/test_board.py -k "upgraded or two_states or no_loop_running or run_lock or unattended or lock_probe or live_loop or wont_decode" -n 4 2>&1 | grep -E "^FAILED|passed|failed|Error" | head -30
Exit: 0
Output:
    246 passed, 68 skipped in 3.66s

### Call 38

Command:
    grep -n "recheck" plugins/factory/skills/spec/SKILL.md plugins/factory/scripts/factory.py | grep -iv "land\|acceptance\|LAND_" | head -15
Exit: 0
Output:
    plugins/factory/skills/spec/SKILL.md:81:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task spec --recheck
    plugins/factory/scripts/factory.py:229:    "urgent", "restart", "upgrade", "move", "precheck",
    plugins/factory/scripts/factory.py:2054:    # 308 R9: `precheck`, the step the run takes once the decision is in.
    plugins/factory/scripts/factory.py:7202:PRECHECK_BY = "By: precheck"
    plugins/factory/scripts/factory.py:7216:    "checks", "cases", "ship", "rebase", "stack", "wait", "resolve", "fix", "gate", "recheck",
    plugins/factory/scripts/factory.py:7220:# changed `checks.md` is the checks' own step after the commit, `recheck`.
    plugins/factory/scripts/factory.py:7278:    "amend", "upgrade", "spec", "parked", "direct", "precheck", "handback", "done", "stop",
    plugins/factory/scripts/factory.py:7356:                 "revise": "words", "recheck": "", "autopilot": "policy", "seed": "",
    plugins/factory/scripts/factory.py:8501:    recheck: bool = False,
    plugins/factory/scripts/factory.py:8517:    planned = _task_prompt(root, folder, state, task, role, decided, revise, recheck)
    plugins/factory/scripts/factory.py:8537:    recheck: bool = False,
    plugins/factory/scripts/factory.py:8555:    if task == "spec" and recheck:
    plugins/factory/scripts/factory.py:8556:        return prompt_part("spec", "recheck"), folder / SPEC_DRAFT, False
    plugins/factory/scripts/factory.py:9151:    recheck: bool = False,
    plugins/factory/scripts/factory.py:9155:    a mend, the spec-writer for a revision or a recheck of its draft, every other agent a fresh

### Call 39

Command:
    sed -n 9148,9175p plugins/factory/scripts/factory.py; sed -n 75,90p plugins/factory/skills/spec/SKILL.md
Exit: 0
Output:
        if task == "land-checks" and role not in (None, "approver"):
            why = f"land-checks runs the approver, never the {role}: drop --role, or pass approver"
            return emit({"refusals": [why]}, 1)
        role = role or TASK_ROLE.get(task)
    and no requirement whose only check is one only a person runs (a paid run, a deploy, a manual
    pass, "review checks it", or what the process doc's *Checks only a person runs* lists): that
    check belongs in **Verification**. If one of those four is missing, send it back once, to the same spec-writer, which keeps its draft in
    context, and say so if the second draft still lacks it:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task spec --recheck
    ```

    Show the person the draft, and the questions the agent resolved and left; and how far the change
    was behind `base` (`behind`) and what `fresh` did: its state, `from` → `head` and its `undo`. A
    question left for the person is theirs to answer now, or to leave open in the intent.

    ## Step 2 — WAIT for explicit approval

    Ask `start`'s `question` literally, as printed; never word your own, nor copy the sample here.

### Call 40

Command:
    grep -n "train_run_held" AGENTS.md docs/*.md plugins/factory/README.md
Exit: 0
Output:
    AGENTS.md:334:the train's run lock, for the board (`train_run_held()`), the train log in the git common dir

### Call 41

Command:
    sed -n 333,335p AGENTS.md; grep -n "run lock" AGENTS.md | head
Exit: 0
Output:
    defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`, 254), and reads
    the train's run lock, for the board (`train_run_held()`), the train log in the git common dir
    (`TRAIN_LOG`), for
    207:holds the train's run lock, which the board opens read-only, never creating it, and tries only while
    334:the train's run lock, for the board (`train_run_held()`), the train log in the git common dir
    336:close's split of `ready_wait` by cause (`_ready_split()`, 308), autopilot's state and run lock in

### Call 42

Command:
    sed -n 204,209p AGENTS.md
Exit: 0
Output:
    change, so it enters neither `column()` nor `needs_of()`. Its `/state.json` names its repo by
    `repo_id`, a hash of the main checkout's path, so a second `board` calls a port's board its own only
    when the ids match (`cmd_board()`); a train card says it runs unattended only while another process
    holds the train's run lock, which the board opens read-only, never creating it, and tries only while
    a train is under way. Its docstring; REFERENCE.md, *`.sdlc/work/` and worktrees* (The board).

### Call 43

Command:
    cat > /tmp/401-agents.py <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md")
    t = p.read_text(encoding="utf-8")
    pairs = [
    ("""holds the train's run lock, which the board opens read-only, never creating it, and tries only while
    a train is under way. Its docstring;""",
    """holds the train's run lock, which the board opens read-only, never creating it, and tries only while
    a train is under way, and with it free the card is under Needs you, its loop not running, as
    `status` reads it (`train_run_held()`, which both ask). Its docstring;"""),
    ("""the train's run lock, for the board (`train_run_held()`), the train log""",
    """the train's run lock, for the board and `status` (`train_run_held()`), the train log"""),
    ]
    for a, b in pairs:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(t)
    EOF
    uv run --quiet python /tmp/401-agents.py && git diff --stat
Exit: 0
Output:
     AGENTS.md                          |  5 ++-
     plugins/factory/scripts/factory.py |  5 ++-
     scripts/board.py                   | 77 ++++++++++++++++++++++-----------
     scripts/factory_records.py         | 31 +++++++++++++-
     scripts/sdlc.py                    | 44 ++++++++++++++++---
     tests/test_board.py                | 87 +++++++++++++++++++++++++++++++++++++-
     6 files changed, 212 insertions(+), 37 deletions(-)

### Call 44

Command:
    grep -n "unattended" docs/*.md plugins/factory/README.md README.md | head
Exit: 0
Output:
    docs/PROCESS.md:51:  intent -.->|away| autopilot["/sdlc-factory:autopilot<br/>calls: config, autopilot<br/>opens seeds, builds and lands them unattended, its calls its own"]
    docs/REFERENCE.md:1031:a loop holds that lock, each train card not stopped says `running unattended: train --run takes
    plugins/factory/README.md:126:  agent runs it can take. Then the change runs unattended, except to ask you about a blocking
    plugins/factory/README.md:221:  it, and a rebased change runs its acceptance checks again, by the loop itself: unattended only
    plugins/factory/README.md:1055:unattended run.
    plugins/factory/README.md:1095:skills' cases in scope, since neither runs unattended; one your `[land] probe` refuses or can't

### Call 45

Command:
    sed -n 1026,1036p docs/REFERENCE.md
Exit: 0
Output:
    started in the background by `/sdlc-factory:land`, takes each step itself, ejects a change the gate
    found at fault and lands the rest, and stops at any other ejection, a train stop, checks to run
    again as stacked or a refused push, recording the stop and the way on in the change's
    `runs/land-step.md`. One loop runs at a time, under a run lock in the git common dir
    (`sdlc-factory-train-run.lock`), and `train --cancel` stops it after the step in flight. While
    a loop holds that lock, each train card not stopped says `running unattended: train --run takes
    each step`; the board reads the lock only while a train card is under way, opening it read-only
    and never creating it, and `runs/land-step.md` alone never claims a live loop. While
    `/sdlc-factory:autopilot` runs, the page has a red border and a band at the top: its time used and
    left, its cost against its cap, its review debt and change risk against their limits, the wave
    under way, the changes it opened, built, landed and parked, and its calls waiting for review,

### Call 46

Command:
    cat > /tmp/401-ref.py <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text(encoding="utf-8")
    a = """and never creating it, and `runs/land-step.md` alone never claims a live loop. While"""
    b = """and never creating it, and `runs/land-step.md` alone never claims a live loop: a train card
    whose step is in flight while no loop holds the lock is under Needs you, in `/sdlc:status` too,
    saying the landing loop isn't running and that `/sdlc-factory:land` takes it from its last step.
    While"""
    assert t.count(a) == 1
    t = t.replace(a, b)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(t)
    EOF
    uv run --quiet python /tmp/401-ref.py && uv run --group dev ruff format scripts tests plugins && uv run --group dev ruff check scripts tests plugins
Exit: 0
Output:
    214 files left unchanged
    All checks passed!
    [This command modified 1 file you've previously read: docs/REFERENCE.md. Call Read before editing.]

### Call 47

Command:
    echo $SDLC_CPUS
Exit: 0
Output:
    1

### Call 48

Command:
    uv run --group dev pytest -q tests/test_board.py tests/test_modules.py tests/test_factory_agent.py
Exit: 1
Output:
                _write(folder / factory.LAND_STEP, factory.land_step_text(out, "2000-01-01T00:00:00Z"))
            cards = _cards(repo)
            got = [
                (cards[n]["progress"]["steps"][1]["label"], cards[n]["progress"]["train"],
                 cards[n]["progress"]["wait"])
                for n in names
            ]  # fmt: skip
            assert got == [
                ("stacking", "1 of 3", None),
                ("waiting", "2 of 3", "waiting to stack on 030"),
                ("waiting", "3 of 3", "waiting to stack on 031"),
            ], got
    >       assert all(cards[n]["column"] == "landing" for n in names)
    E       assert False
    E        +  where False = all(<generator object test_a_train_of_three_shows_its_step_place_and_wait.<locals>.<genexpr> at 0x109627c60>)

    tests/test_board.py:3314: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_train_of_three_shows_its_step_place_and_wait
    1 failed, 767 passed, 68 skipped in 145.29s (0:02:25)

### Call 49

Command:
    sed -n 3300,3325p tests/test_board.py
Exit: 0
Output:
             cards[n]["progress"]["wait"])
            for n in names
        ]  # fmt: skip
        assert got == [
            ("stacking", "1 of 3", None),
            ("waiting", "2 of 3", "waiting to stack on 030"),
            ("waiting", "3 of 3", "waiting to stack on 031"),
        ], got
        assert all(cards[n]["column"] == "landing" for n in names)
        assert "the factory is landing it, at wait" not in cards[names[1]]["next"]
        assert cards[names[1]]["next"] == (
            "waiting to stack on 030: wait for it, or /sdlc-factory:land 031 if its session ended"
        )
        html = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        assert "p.wait" in html and "running" in html


    @pytest.mark.portable
    def test_the_land_record_readers_are_pinned_copies() -> None:
        """145 R24: the board reads `WAITS:` and the times rows as `factory.py` does, case for case

### Call 50

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_train_of_three_shows_its_step_place_and_wait tests/test_board.py::test_a_train_with_no_loop_running_needs_you tests/test_board.py::test_an_upgraded_run_at_plan_names_the_factory_build tests/test_board.py::test_a_cost_file_with_a_byte_that_wont_decode_reads tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step
Exit: 0
Output:
    ............sss.........ss..................................s.sssssssss. [ 23%]
    .s.......................s......................................ss...... [ 47%]
    ...ss.....s.........ss..............ss......sssssssss..s................ [ 70%]
    sssss.ss..s......sss..s.....sss..s....sss..s...sss..s..sss..s..ss..s..s. [ 94%]
    ..................                                                       [100%]
    238 passed, 68 skipped in 5.38s

### Call 51

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 401
Exit: 1
Output:
            `COMMAND_WAIT`, so a command that waits for its slot never has less time to run than it had."""
            root = _pool(tmp_path, monkeypatch)
            for name, value in host.items():
                monkeypatch.setenv(name, value)
            calls = _real_session(monkeypatch)
            with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
                factory._claude(["claude", "-p", "x"], root)
            env = calls[0]["env"]
    >       assert (env["BASH_DEFAULT_TIMEOUT_MS"], env["BASH_MAX_TIMEOUT_MS"]) == told
    E       AssertionError: assert ('420000', '1200000') == ('420000', '900000')
    E
    E         At index 1 diff: '1200000' != '900000'
    E         Use -v to get more diff

    tests/test_machine.py:2425: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [2...
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host2-told2]
    3 failed, 6329 passed, 76 skipped in 474.05s (0:07:54)

### Call 52

Command:
    sed -n 205,211p AGENTS.md; sed -n 333,337p AGENTS.md; env | grep BASH_
Exit: 0
Output:
    `repo_id`, a hash of the main checkout's path, so a second `board` calls a port's board its own only
    when the ids match (`cmd_board()`); a train card says it runs unattended only while another process
    holds the train's run lock, which the board opens read-only, never creating it, and tries only while
    a train is under way, and with it free the card is under Needs you, its loop not running, as
    `status` reads it (`train_run_held()`, which both ask). Its docstring; REFERENCE.md, *`.sdlc/work/` and worktrees* (The board).

    **The register: `inbox_entries()`.** `.sdlc/work/inbox.md` is the one register of change requests.
    gate's own, and, at ship's yes alone, ticks a run's open
    defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`, 254), and reads
    the train's run lock, for the board and `status` (`train_run_held()`), the train log in the git common dir
    (`TRAIN_LOG`), for
    close's split of `ready_wait` by cause (`_ready_split()`, 308), autopilot's state and run lock in
    BASH_DEFAULT_TIMEOUT_MS=420000
    BASH_MAX_TIMEOUT_MS=900000

### Call 53

Command:
    cat > /tmp/401-wrap.py <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md")
    t = p.read_text(encoding="utf-8")
    pairs = [
    ("""`status` reads it (`train_run_held()`, which both ask). Its docstring; REFERENCE.md, *`.sdlc/work/` and worktrees* (The board).""",
    """`status` reads it (`train_run_held()`, which both ask). Its docstring; REFERENCE.md,
    *`.sdlc/work/` and worktrees* (The board)."""),
    ("""the train's run lock, for the board and `status` (`train_run_held()`), the train log in the git common dir
    (`TRAIN_LOG`), for""",
    """the train's run lock, for the board and `status` (`train_run_held()`), the train log in the git
    common dir (`TRAIN_LOG`), for"""),
    ]
    for a, b in pairs:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(t)
    EOF
    uv run --quiet python /tmp/401-wrap.py && awk 'length > 100 {print FILENAME": "NR}' AGENTS.md docs/REFERENCE.md
Exit: 0
Output:
    docs/REFERENCE.md: 1680
    docs/REFERENCE.md: 1692
    docs/REFERENCE.md: 1696
    docs/REFERENCE.md: 1730
    docs/REFERENCE.md: 1905
    docs/REFERENCE.md: 2022
    docs/REFERENCE.md: 2328
    docs/REFERENCE.md: 2329
    docs/REFERENCE.md: 2366
    docs/REFERENCE.md: 2392
    docs/REFERENCE.md: 2393
    docs/REFERENCE.md: 2431
    docs/REFERENCE.md: 2439
    docs/REFERENCE.md: 2595
    docs/REFERENCE.md: 2735
    docs/REFERENCE.md: 2809
    docs/REFERENCE.md: 2811
    docs/REFERENCE.md: 2862
    docs/REFERENCE.md: 2894
    docs/REFERENCE.md: 2895

### Call 54

Command:
    uv run --group dev pytest -q tests/test_feature_map.py
Exit: 0
Output:
    ...........                                                              [100%]
    11 passed in 3.37s

### Call 55

Command:
    env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q tests/test_machine.py -k test_a_sessions_bash_timeouts_make_room_for_the_wait
Exit: none (The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is unsafe. The hook produced th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is unsafe. The hook produced th

### Call 56

Command:
    env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q tests/test_machine.py -k test_a_sessions_bash_timeouts_make_room_for_the_wait
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 375 deselected in 0.57s

### Call 57

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    397 files already formatted

### Call 58

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/scripts/factory.py
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
    ?? .sdlc/work/401-board-cards-tell-the-truth/
    59eede6b Drop 386-cheap-tests

