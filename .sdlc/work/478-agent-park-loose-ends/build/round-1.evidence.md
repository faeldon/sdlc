# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 56478075-b8da-4a41-a2e7-6eeb6c85be53
Task: build

### Call 1

Command:
    ls .sdlc/work/478-agent-park-loose-ends/ && cat .sdlc/work/478-agent-park-loose-ends/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      session starts, and `verdicts --record` removes one that has gone stale.
    - No new command in autopilot's step list beyond what the step already runs.

    ## Open questions

    - Does `agent`'s JSON already say it parked (so autopilot can skip the snapshot from it), or does
      the step read `runs/parked.md` after the agent call?

    ## Approach

    In autopilot, run a step's `snapshot` only when its `agent` call didn't park (from `agent`'s
    output, or `runs/parked.md` read after it). In `drop_agent_park()`, take the starting session's
    step and role, and remove an agent park only when it stands in front of that session's own step
    (a review park names its role); when an agent parks again on the same step and round, write
    `ATTEMPTS` one past the record it replaces. Test each with the existing park and autopilot
    fixtures.
    ?? .sdlc/work/478-agent-park-loose-ends/
    4339791b File 2026-12-19-36
    ed293950 Close 473-unsplit-citation-says-why
    90403783 A citation inside a call the evidence check can't split says so, and what to run instead

### Call 2

Command:
    ls .sdlc/work/478-agent-park-loose-ends/runs && grep -n "snapshot\|AUTOPILOT_STEPS\|parked\|PARKED" plugins/factory/scripts/autopilot.py | head -80; grep -n "def \|ATTEMPTS" plugins/factory/scripts/parking.py | head -80
Exit: 0
Output:
    110:def busy_of(code: int | None, output: str, cfg: dict, root: Path | None = None) -> dict | None:
    122:    def clean(value: str) -> str:
    135:def _until(text: str | None, now: datetime) -> datetime | None:
    147:def park_fields(
    177:def park_text(fields: dict, notes: list[str]) -> str:
    183:        f"DEADLINE: {fields['deadline']}", f"ATTEMPTS: {fields['attempts']}",
    189:def read_park(text: str) -> dict | None:
    200:    def field(regex: re.Pattern) -> str | None:
    206:            "deadline": factory.DEADLINE_RE, "attempts": factory.ATTEMPTS_RE}  # fmt: skip
    219:def capped_park(park: dict, cfg: dict) -> dict:
    228:def park_now(root: Path, folder: Path, cfg: dict, now: datetime) -> dict | None:
    245:def busy_line(busy: dict) -> str:
    250:def _gate_busy(root: Path, folder: Path, n: int, busy: dict, cfg: dict, land: bool) -> int:
    279:def _agent_busy(root: Path, folder: Path, n: int, cfg: dict, out: dict) -> int:
    306:def drop_agent_park(folder: Path) -> None:
    318:def _pause(seconds: float) -> None:
    325:def cmd_park(root: Path, ident: str, wait: bool = False, clear: bool = False) -> int:
    369:def _waits(change: dict, names: list[str]) -> bool:
    375:def cmd_ready(root: Path) -> int:
    386:def ready(root: Path) -> list[dict]:

### Call 3

Command:
    sed -n 1,320p plugins/factory/scripts/parking.py
Exit: 0
Output:
              f"{fields['deadline']}, no session started", file=sys.stderr, flush=True)  # fmt: skip
        out.update(parked=fields | {"notes": notes}, to=path.relative_to(root).as_posix())
        return factory.emit(out)


    def drop_agent_park(folder: Path) -> None:
        """Remove an `agent` park as its step's session starts (468 R9); a gate's park, or a record
        that won't read, is left as it is."""
        path = folder / factory.PARKED
        try:
            park = read_park(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            return
        if park is not None and park["step"] == "agent":
            path.unlink(missing_ok=True)


    def _pause(seconds: float) -> None:
        """Sleep `seconds`: `park --wait`'s one pause, which the tests stand in for; the memo is
        emptied after it (385 R3)."""

### Call 4

Command:
    sed -n 80,110p plugins/factory/scripts/autopilot.py && sed -n 690,830p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        by_id = {d["id"]: d for d in factory.read_ledger(folder)}
        results, calls = [], []
        for ident in ids:
            result = run_step(main, commands("answer", num=num, decision=ident)[0], tree)
            results.append(result)
            if why := _failed(result):
                return {"results": results, "calls": calls, "hold": f"{ident}: {why}"}
            d = by_id.get(ident) or {}
            calls.append({"kind": d.get("kind"), "change": name, "id": ident, "text": d.get("text"),
                          "options": d.get("options") or [], "why": d.get("why"),
                          "answer": (result["out"] or {}).get("answer")})  # fmt: skip
            if carry_on:
                results += run_all(main, commands("decided", num=num, decision=ident), tree)
                if why := _failed(results[-1]):
                    return {"results": results, "calls": calls, "hold": f"decided {ident}: {why}"}
        return {"results": results, "calls": calls}


    def finish(main: Path, name: str, mine: dict, tree: Path, num: str) -> dict:
        """A change whose decision is in: held for any cause `hold_causes()` finds, and handed back at

### Call 5

Command:
    grep -n "drop_agent_park\|_agent_busy\|_read_agent_park\|outside_pressure(" plugins/factory/scripts/*.py | grep -v "^.*:.*\"\"\"" 
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6628:# (`mem_outside`), a name that stays in the git common dir, never in a tree. `outside_pressure()`
    plugins/factory/scripts/factory.py:6729:# The last reading `_read_memory()` kept, as it wrote it (468), for `outside_pressure()` alone:
    plugins/factory/scripts/factory.py:7761:# and the board, never in a committed file. `outside_pressure()` is the one rule that reads it.
    plugins/factory/scripts/factory.py:7806:def outside_pressure(reading: dict | None) -> bool:
    plugins/factory/scripts/factory.py:8046:# outside the factory (468), which `agent` writes (`parking._agent_busy()`).
    plugins/factory/scripts/factory.py:8068:# What an agent step parks on when `outside_pressure()` reads its one reading as pressure from
    plugins/factory/scripts/factory.py:10562:# is `outside_pressure()`: a running session can't be parked, but its reply can say why, and
    plugins/factory/scripts/factory.py:11044:            what = ROOM_WHAT[2] if outside_pressure(e.reading) else ROOM_WHAT[1]
    plugins/factory/scripts/factory.py:12102:    if task in TASK_STEP and outside_pressure(_agent_reading(root)):
    plugins/factory/scripts/factory.py:12104:        return parking._agent_busy(root, folder, state["round"], cfg, out)
    plugins/factory/scripts/factory.py:12206:        parking.drop_agent_park(folder)
    plugins/factory/scripts/parking.py:34:its hold, and when `outside_pressure()` reads that as memory held outside the factory (more
    plugins/factory/scripts/parking.py:37:round `verdicts` named, on `OUTSIDE_BUSY` (`_agent_busy()`), by the same fields, deadline and
    plugins/factory/scripts/parking.py:41:for its round (`run_state._read_agent_park()`): `parked` until the retry, the step from then on,
    plugins/factory/scripts/parking.py:43:round, it is stale. `agent` removes it as its session starts (`drop_agent_park()`), and never a
    plugins/factory/scripts/parking.py:279:def _agent_busy(root: Path, folder: Path, n: int, cfg: dict, out: dict) -> int:
    plugins/factory/scripts/parking.py:306:def drop_agent_park(folder: Path) -> None:
    plugins/factory/scripts/run_state.py:12:`_read_agent_park()`). A reviewer reply unrun by memory held outside the factory gets one fresh
    plugins/factory/scripts/run_state.py:454:        _read_agent_park(out, agent_park, problems, now)
    plugins/factory/scripts/run_state.py:595:def _read_agent_park(out: dict, park: dict, problems: list[str], now: datetime) -> None:

### Call 6

Command:
    sed -n 12060,12215p plugins/factory/scripts/factory.py; grep -n "TASK_STEP *=" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
    9803-# board keeps a copy, pinned.
    9804-PAUSES = ("decide", "move", "amend", "upgrade", "spec")
    9805-# What moves a stopped run on, by its way: the record's `NEXT:` line, the command and a few words,
    9806-# so it reads in two lines of a card at phone width (the board's `next:`, `status`'s `→` line).
    9807-WAYS = {
    9808-    "ship": "read the commit, then /sdlc:ship {id}",
    --
    9913:TASK_STEP = {"build": "build", "fix": "fix", "review": "review", "arbitrate": "arbitrate",
    9914-             "rework": "rework", "approve": "approve", "direct": "direct"}  # fmt: skip
    9915-# What the builder resumes on when a task carries on its own session. Never `train-resolve`: the
    9916-# resolver is a session of its own, with every change in the train, not one change's builder.
    9917-RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "patch", "patch-fix")
    9918-# The mends `agent` has filed, `<role> <round>` a line: the record that holds each to once a round;
    9919-# and its reasks (264), `<role> <round> reask` (`<role> land-<n> reask` at landing), once a round
    9920-# too, which the mends' readers skip.
    9921-MENDED = Path("runs") / "mended"
    9922-REASK = "reask"
    9923-# Each mend's and reask's cause (290), its `runs/mended` line then the causes, `,`-joined in
    9924-# `MEND_CAUSE_NAMES` order: `builder 2 never-run,no-exit`. Written by `agent` alone, just before
    9925-# its `runs/mended` line, and read only by the retrospective (`factory_records.py`'s copy): no

### Call 7

Command:
    sed -n 430,470p plugins/factory/scripts/run_state.py; sed -n 590,640p plugins/factory/scripts/run_state.py
Exit: 0
Output:
        if not last or not last["complete"] or (changes and last["verified"] is None):
            return [], []
        prev = next((r for r in rounds if r["round"] == last["round"] - 1), None)
        before = set()
        if prev and prev["round"] >= first and prev["verified"]:
            before = {(k["role"], k["change"]) for k in prev["verified"]["kept"]}
        kept = (last["verified"] or {"kept": []})["kept"]
        stuck = [f"{k['role']}: {k['change']}" for k in kept if (k["role"], k["change"]) in before]
        report = folder / "build" / f"round-{last['round']}.md"
        lines = report.read_text(encoding="utf-8").splitlines() if report.is_file() else []
        untestable = [m.group(1) for m in map(factory.UNTESTABLE_RE.match, lines) if m]
        # A requirement the person already moved to Verification stops nothing (241 R16).
        spec = folder / "spec.md"
        text = spec.read_text(encoding="utf-8") if spec.is_file() else ""
        moved = {item["id"] for item in factory.requirement_items(text) if item["moved"]}
        untestable = [u for u in untestable if (u.split(":", 1)[0].split() or [""])[0] not in moved]
        return stuck, untestable


    def cheap_nits(r: dict) -> list[tuple[str, str]]:

### Call 8

Command:
    grep -n "PARKED\|ATTEMPTS_RE\|park_stale\|read_park\|park_text" plugins/factory/scripts/*.py scripts/*.py | grep -v "^plugins/factory/scripts/parking.py" | head -50
Exit: 0
Output:
    plugins/factory/scripts/run_state.py:282:    park, park_why, out["park_stale"] = _park_state(root, folder, cfg, built, waiting, now)
    plugins/factory/scripts/run_state.py:560:    path = folder / factory.PARKED
    plugins/factory/scripts/run_state.py:563:    rel = factory.PARKED.as_posix()
    plugins/factory/scripts/run_state.py:565:        park = factory.parking.read_park(path.read_text(encoding="utf-8"))
    plugins/factory/scripts/run_state.py:585:    path = folder / factory.PARKED
    plugins/factory/scripts/run_state.py:587:        park = factory.parking.read_park(path.read_text(encoding="utf-8"))
    plugins/factory/scripts/run_state.py:603:        out["park_stale"] = True
    scripts/board.py:559:            read(sdlc.factory_records.PARKED.as_posix(),
    scripts/factory_records.py:182:PARKED = Path("runs") / "parked.md"
    scripts/factory_records.py:183:PARKED_RE = re.compile(r"^PARKED: (gate|agent)\s*$")
    scripts/factory_records.py:188:ATTEMPTS_RE = re.compile(r"^ATTEMPTS: (\d+)\s*$")
    scripts/factory_records.py:190:# What `read_park()` drops from a park's resource and holder: every C0 and C1 control character.
    scripts/factory_records.py:325:def read_park(text: str) -> dict | None:
    scripts/factory_records.py:326:    """`runs/parked.md`'s fields, or None when it doesn't open with `PARKED:` or lacks any key
    scripts/factory_records.py:329:    character dropped (299, 318). A copy of `parking.py`'s `read_park()`, pinned to it."""
    scripts/factory_records.py:331:    step = PARKED_RE.match(lines[0]) if lines else None
    scripts/factory_records.py:340:            "retry": RETRY_RE, "deadline": DEADLINE_RE, "attempts": ATTEMPTS_RE}  # fmt: skip
    scripts/factory_records.py:370:    """The park a factory run left in `folder` (`read_park()`), its deadline cut by the base
    scripts/factory_records.py:375:        text = (folder / PARKED).read_text(encoding="utf-8", errors="replace")
    scripts/factory_records.py:378:    found = read_park(text)

### Call 9

Command:
    grep -rn "read_park\|ROUND_RE\|HOLDER_RE" tests/*.py | head -30; sed -n 175,195p scripts/factory_records.py; sed -n 320,390p scripts/factory_records.py; sed -n 8040,8075p plugins/factory/scripts/factory.py
Exit: 0
Output:
    BUSY_RE = re.compile(r"^SDLC-BUSY-(RESOURCE|HOLDER|UNTIL):[ \t]*(.*?)[ \t\r]*$", re.M)
    BUSY_CUT = 200
    # What a busy line drops once its whitespace is folded: every C0 and C1 control character.
    CONTROL_RE = re.compile(r"[\x00-\x1f\x7f-\x9f]")
    UNTIL_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
    STAMP_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
    # What a slot wait past `SLOT_WAIT` parks on, with or without `[park] exit` (R12).
    SLOT_BUSY = {"resource": "gate slot", "holder": "another gate", "until": None}
    # What a memory wait past `SLOT_WAIT` parks on, which a landing's gate names in its `problem`
    # (237 R9). A gate parks on it after its wait, whoever holds the memory; an agent session doesn't
    # start into pressure from outside the factory, and parks on `OUTSIDE_BUSY` instead (468).
    MEMORY_BUSY = {"resource": "memory", "holder": "other processes", "until": None}
    # What an agent step parks on when `outside_pressure()` reads its one reading as pressure from
    # outside the factory (468 R6): fixed words, since `runs/parked.md` reaches history with the
    # change, so the process's own name stays in the reading, `status` and the board.
    OUTSIDE_BUSY = {"resource": "memory", "holder": "a process outside the factory", "until": None}


    def _clock() -> datetime:
        """Now, to the second, in UTC: the one clock a park reads, which the tests stand in for."""

### Call 10

Command:
    grep -n "^ROLE_RE\|^ROUND_RE\|^SINCE_RE" plugins/factory/scripts/factory.py scripts/factory_records.py; sed -n 1900,1915p tests/test_modules.py; sed -n 2080,2130p tests/test_modules.py
Exit: 0
Output:
                  "since": "2026-11-21T15:00:00Z", "retry": "2026-11-21T15:05:00Z",
                  "deadline": "2026-11-21T16:00:00Z", "attempts": 4}  # fmt: skip
        assert records.read_park(factory.parking.park_text(fields, ["n"])) == {**fields, "notes": ["n"]}


    @pytest.mark.parametrize("minutes", [1, 30, 60, 1440])
    def test_both_park_caps_cut_a_record_alike(minutes) -> None:
        """229: core's `capped_park()` cuts a park's deadline and retry as `parking.py`'s does, given
        the base branch's `[park] deadline`."""
        records = _load("factory_records_cap", RECORDS_PY)
        factory = _load("factory_cap_theirs", FACTORY_PY)
        for text in PARK_RECORDS:
            park = records.read_park(text)
            if park is None:
                continue
            for deadline in ("2026-11-21T15:10:00Z", "2026-11-21T16:00:00Z", "2999-01-01T00:00:00Z"):
                given = {**park, "deadline": deadline}
                ours = records.capped_park(given, minutes)
                theirs = factory.parking.capped_park(given, {"park": {"deadline": minutes}})
                assert ours == theirs, given

### Call 11

Command:
    grep -n "^def \|drop_agent_park\|agent_busy\|outside_pressure" tests/test_factory_park.py | head -80; ls tests | grep -i "autopilot\|agent_park\|park"; grep -rln "drop_agent_park\|PARKED: agent\|_agent_busy" tests/
Exit: 0
Output:
    552:def test_no_memory_reading_never_waits(tmp_path, capfd, monkeypatch, reading) -> None:
    562:def test_a_gate_waits_while_memory_is_short(tmp_path, capfd, monkeypatch) -> None:
    585:def test_a_memory_wait_past_its_bound_parks_on_memory(tmp_path, capfd, monkeypatch) -> None:
    616:def test_a_landing_gate_past_its_memory_wait_names_memory(tmp_path, capfd, monkeypatch) -> None:
    648:def _memory(monkeypatch, pressure, procs=OUTSIDE_PROCS) -> None:
    658:def _sessions(monkeypatch) -> list[list[str]]:
    672:def _agent(root, capsys, task="build", role=None) -> tuple[int, dict]:
    676:def test_agent_parks_under_outside_pressure(tmp_path, capsys, monkeypatch) -> None:
    703:def test_a_re_park_keeps_its_since_and_deadline(tmp_path, capsys, monkeypatch) -> None:
    722:def test_agent_starts_as_today_otherwise(tmp_path, capsys, monkeypatch, case) -> None:
    743:def test_agent_removes_its_own_park_as_a_session_starts(tmp_path, capsys, monkeypatch) -> None:
    758:def test_agent_never_removes_a_gate_park(tmp_path, capsys, monkeypatch) -> None:
    774:def test_verdicts_reads_an_agent_park_until_its_retry(tmp_path, capsys, monkeypatch) -> None:
    792:def test_an_agent_park_for_another_round_is_stale(tmp_path, capsys, monkeypatch) -> None:
    817:def _head(root: Path) -> str:
    test_autopilot.py
    test_factory_park.py
    tests/test_factory_park.py
    tests/test_board.py
    tests/test_modules.py

### Call 12

Command:
    sed -n 1,36p tests/test_factory_park.py; sed -n 640,820p tests/test_factory_park.py
Exit: 0
Output:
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

### Call 13

Command:
    grep -n "cmd_agent, root, \"008\", \"review\"" tests/*.py | head -5; grep -n "^def " tests/factory_helpers.py | head -60
Exit: 0
Output:
    219:def _main_moves(root: Path, *names: str) -> None:
    232:def _verdicts(root, capsys, head=None) -> dict:
    239:def _record(root, capsys, head: str) -> tuple[int, dict]:
    243:def _head(root: Path) -> str:
    253:def _touch(root: Path, path: str) -> None:
    258:def _report(root: Path, n: int, text: str) -> None:
    268:def _from_main(tmp_path: Path, stage: str = "design") -> tuple[Path, Path]:
    283:def _on_main(root: Path, factory_toml: str) -> None:
    296:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    308:def _gate(root, capsys) -> tuple[int, dict]:
    312:def _fixed(root: Path, n: int = 1) -> None:
    322:def _step(root: Path) -> Path:
    326:def _fields(root: Path) -> dict:
    340:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    350:def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    360:def _commit_on_main(root: Path, name: str, text: str) -> None:
    366:def _files(folder: Path) -> dict[str, bytes]:
    389:def _tier1_run(
    404:def _upgraded(root: Path, folder: Path, n: int = 2) -> None:
    461:def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:

### Call 14

Command:
    sed -n 270,300p tests/test_factory_agent.py; sed -n 320,360p tests/test_factory_agent.py; grep -n "def _snapshot\|def test.*snapshot\|run_step\b" tests/test_autopilot.py | head -20
Exit: 0
Output:
        factory.record_cost(folder, "s-f", "builder", "fable", figures, effort="high",
                            model_from="person")  # fmt: skip
    6:loop's steps go through `autopilot.run_step()`, which a test stands in for, as the train's own
    363:    monkeypatch.setattr(ap, "run_step", step)
    391:    monkeypatch.setattr(ap, "run_step", step)
    421:    monkeypatch.setattr(ap, "run_step", step)
    454:    monkeypatch.setattr(ap, "run_step", step)
    840:# takes goes through `ap.run_step`, stood in for by `Steps`: the agents' replies are files it
    900:    """The stand-in for `run_step` and `_sdlc`, and the log of every argv the loop ran."""
    917:        monkeypatch.setattr(ap, "run_step", self)
    2127:    """R2 through the real subprocess path: `run_step` runs `factory.py answer --by autopilot` as a
    2153:    free = ap.run_step(root, argv, root)
    2166:        ok = ap.run_step(root, argv, root)
    2213:    """R2: a step the loop runs as its own child (`run_step`) holds the marker, but the host's
    2230:        gate = ap.run_step(root, ["gate", "008"], root)
    2231:        accept = ap.run_step(root, ["accept", "008"], root)
    3277:    monkeypatch.setattr(ap, "run_step", step)
    3483:    monkeypatch.setattr(ap, "run_step", step)
    3609:    monkeypatch.setattr(ap, "run_step", step)
    3642:    monkeypatch.setattr(ap, "run_step", step)

### Call 15

Command:
    sed -n 330,465p tests/test_autopilot.py
Exit: 0
Output:
        outs = {"land-check": {"batch": batch}, "train": {"landed": [passed, plain]},
                "accept": {"verdict": "PASS"}}  # fmt: skip
        calls: list[list[str]] = []

        def step(main, argv, cwd):
            calls.append(list(argv))
            return {"argv": list(argv), "code": 0, "out": outs.get(argv[0], {}), "said": ""}

        monkeypatch.setattr(ap, "run_step", step)
        got = ap.land_batch(tmp_path, state, [passed, plain])
        assert [c for c in calls if c[0] == "accept"] == [["accept", "009"]], calls
        assert got["held"] == {} and got["landed"] == [passed, plain]


    def test_autopilot_takes_precheck(tmp_path, capsys, monkeypatch) -> None:
        """308 R10: `precheck`, which `verdicts` names before `handback`, is a step autopilot takes
        with its one command, never a hold; the change then hands back and lands."""
        assert ap.AUTOPILOT_STEPS["precheck"] == (("precheck", "{num}"),)
        root = _repo(tmp_path)
        readings = {

### Call 16

Command:
    cat templates/plan.md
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

### Call 17

Command:
    sed -n 1,60p tests/test_autopilot.py; grep -n "build_step(" tests/test_autopilot.py | head
Exit: 0
Output:
        monkeypatch.delenv(factory.AUTOPILOT_RUN_ENV, raising=False)


    def _under_lock(root: Path, monkeypatch):
        """The run lock held by this process, as the loop holds it, and the env its children get."""
        monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, str(_common(root) / factory.AUTOPILOT_RUN_LOCK))
        return ap.autopilot_lock(root)


    # ---------------------------------------------------------------- A. who decided (R1–R5)


    def test_a_second_autopilot_run_is_refused_while_one_holds_the_lock(
        tmp_path, capsys, no_env
    ) -> None:
        """R1: a second `--run` while the lock is held is refused, and writes nothing."""
        root = _change(tmp_path)
    3278:    got = ap.build_step(tmp_path, NAME, {"head": "abc"}, tmp_path, "008")
    3532:def test_autopilot_never_answers_a_before_build_step(tmp_path, capsys, monkeypatch) -> None:
    3645:    got = ap.build_step(tmp_path, name, state["changes"][name], tmp_path, "008")

### Call 18

Command:
    sed -n 3255,3290p tests/test_autopilot.py
Exit: 0
Output:
        readings = {"decisions": {}, "verdicts": {"next": "direct", "round": 2}}

        def step(main, argv, cwd):
            calls.append(list(argv))
            return {"argv": list(argv), "code": 0, "out": readings.get(argv[0], {}), "said": ""}

        monkeypatch.setattr(ap, "run_step", step)
        got = ap.build_step(tmp_path, NAME, {"head": "abc"}, tmp_path, "008")
        assert got["hold"] == "the loop can't take the step 'direct'", got
        assert [c[0] for c in calls] == ["decisions", "verdicts"], calls


    @pytest.mark.portable
    def test_child_env_strips_the_agent_session_marker(monkeypatch) -> None:
        """378 R4: no host command the factory starts is given `AGENT_SESSION_ENV`, even while it is
        set here, as a session's own `factory.py check` would have it."""
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
        assert factory.AGENT_SESSION_ENV not in factory.child_env()
        assert factory.AGENT_SESSION_ENV not in factory.child_env(2)
        assert factory.os.environ[factory.AGENT_SESSION_ENV] == "1", "it never edits this environment"

### Call 19

Command:
    uv run --group dev pytest tests/test_autopilot.py::test_a_parked_build_step_takes_no_snapshot -q 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_a_parked_build_step_takes_no_snapshot[build]
    FAILED tests/test_autopilot.py::test_a_parked_build_step_takes_no_snapshot[fix]
    FAILED tests/test_autopilot.py::test_a_parked_build_step_takes_no_snapshot[rework]
    3 failed in 1.13s

### Call 20

Command:
    uv run --group dev pytest tests/test_autopilot.py::test_a_parked_build_step_takes_no_snapshot -q 2>&1 | tail -3
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.09s

### Call 21

Command:
    uv run --group dev pytest tests/test_factory_park.py::test_a_sibling_reviewer_leaves_the_park_and_it_counts_on -q 2>&1 | grep -E "Error|assert|passed|failed" | head -10
Exit: 0
Output:
    >       assert code == 0 and out["parked"]["role"] == "code", out
    E       KeyError: 'role'
    tests/test_factory_park.py:772: KeyError
    1 failed in 0.28s

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/parking.py")
    s = p.read_text()
    old_text = '''    lines = [
            f"PARKED: {fields['step']}", f"ROUND: {fields['round']}",
            f"RESOURCE: {fields['resource']}", f"HOLDER: {fields['holder']}",
            f"SINCE: {fields['since']}", f"RETRY: {fields['retry']}",
            f"DEADLINE: {fields['deadline']}", f"ATTEMPTS: {fields['attempts']}",
        ]  # fmt: skip
    '''
    new_text = '''    lines = [
            f"PARKED: {fields['step']}", f"ROUND: {fields['round']}",
            *([f"ROLE: {fields['role']}"] if fields.get("role") else []),
            f"RESOURCE: {fields['resource']}", f"HOLDER: {fields['holder']}",
            f"SINCE: {fields['since']}", f"RETRY: {fields['retry']}",
            f"DEADLINE: {fields['deadline']}", f"ATTEMPTS: {fields['attempts']}",
        ]  # fmt: skip
    '''
    assert old_text in s
    s = s.replace(old_text, new_text)
    s = s.replace('''    """`runs/parked.md`'s text: its key lines in order, then a `- NOTE:` line each."""''',
    '''    """`runs/parked.md`'s text: its key lines in order, a reviewer's agent park its `ROLE:` after
        `ROUND:` (478), then a `- NOTE:` line each."""''')
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    a = '        return parking._agent_busy(root, folder, state["round"], cfg, out)\n'
    b = ('        mine = role if task == "review" else None\n'
         '        return parking._agent_busy(root, folder, state["round"], cfg, out, mine)\n')
    c = '        parking.drop_agent_park(folder)\n'
    d = '        parking.drop_agent_park(folder, task, role, rnd)\n'
    assert s.count(a) == 1 and s.count(c) == 1
    s = s.replace(a, b).replace(c, d)
    s = s.replace("        # The session starts, so the park in front of its step is done (468 R9).\n",
     "        # The session starts, so the park in front of its step is done (468 R9), but a sibling\n"
     "        # reviewer's (478).\n")
    p.write_text(s)
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/scripts/autopilot.py |  3 +++
     plugins/factory/scripts/factory.py   |  8 +++++---
     plugins/factory/scripts/parking.py   | 34 ++++++++++++++++++++++++----------
     tests/test_autopilot.py              | 24 ++++++++++++++++++++++++
     tests/test_factory_park.py           | 29 +++++++++++++++++++++++++++++
     5 files changed, 85 insertions(+), 13 deletions(-)

### Call 24

Command:
    git diff plugins/factory/scripts/parking.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    +    `rnd` leaves a park another reviewer of that round wrote, its `ROLE:` not `role` (478): that
    +    reviewer's own session removes it, or `verdicts --record` once it is stale."""
         path = folder / factory.PARKED
         try:
    -        park = read_park(path.read_text(encoding="utf-8"))
    +        text = path.read_text(encoding="utf-8")
         except (OSError, UnicodeDecodeError):
             return
    -    if park is not None and park["step"] == "agent":
    -        path.unlink(missing_ok=True)
    +    park = read_park(text)
    +    if park is None or park["step"] != "agent":
    +        return
    +    owner = next((m.group(1) for m in map(factory.ROLE_RE.match, text.splitlines()) if m), None)
    +    if task == "review" and owner and owner != role and park["round"] == rnd:
    +        return
    +    path.unlink(missing_ok=True)


     def _pause(seconds: float) -> None:

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/parking.py")
    s = p.read_text()
    a = """round, it is stale. `agent` removes it as its session starts (`drop_agent_park()`), and never a
    gate's park. A landing"""
    b = """round, it is stale. `agent` removes it as its session starts (`drop_agent_park()`), and never a
    gate's park. A reviewer's park names its `ROLE:` (478), since reviewers start together: a sibling
    reviewer's session of the same round leaves it, and the parked reviewer's re-park counts on from
    its `ATTEMPTS`. A landing"""
    assert s.count(a) == 1
    p.write_text(s.replace(a, b))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 26

Command:
    uv run --group dev pytest tests/test_factory_park.py tests/test_autopilot.py tests/test_modules.py -q -n 4 2>&1 | tail -5; echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
    tests/test_factory_park.py:776: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_park.py::test_a_sibling_reviewer_leaves_the_park_and_it_counts_on
    1 failed, 355 passed in 53.25s
    SDLC_CPUS=1

### Call 27

Command:
    uv run --group dev pytest tests/test_factory_park.py::test_a_sibling_reviewer_leaves_the_park_and_it_counts_on -q 2>&1 | grep -E "^E|refus|problem" | head -10
Exit: 0
Output:
    E       AssertionError: the sibling's session started
    E       assert 0 == 1
    E        +  where 0 = len([])

### Call 28

Command:
    sed -i.bak 's/    _agent(root, capsys, "review", "test")\n    assert len(started) == 1/X/' tests/test_factory_park.py; rm -f tests/test_factory_park.py.bak; cat > /tmp/dbg478.py <<'EOF'
    EOF
    grep -n '_agent(root, capsys, "review", "test")' tests/test_factory_park.py
Exit: 0
Output:
    775:    _agent(root, capsys, "review", "test")
    [This command modified 1 file you've previously read: tests/test_factory_park.py. Call Read before editing.]

### Call 29

Command:
    uv run --group dev pytest tests/test_factory_park.py::test_a_sibling_reviewer_leaves_the_park_and_it_counts_on -q 2>&1 | grep -E "^E" | head -5
Exit: 0
Output:
    E       AssertionError: (1, {'refusals': ["verdicts says 'parked', not 'review'"]})
    E       assert 0 == 1
    E        +  where 0 = len([])

### Call 30

Command:
    uv run --group dev pytest tests/test_factory_park.py::test_a_sibling_reviewer_leaves_the_park_and_it_counts_on -q 2>&1 | grep -E "^E|passed|failed" | head -6
Exit: 0
Output:
    E           json.decoder.JSONDecodeError: Extra data: line 16 column 1 (char 356)
    1 failed in 0.34s

### Call 31

Command:
    uv run --group dev pytest tests/test_factory_park.py::test_a_sibling_reviewer_leaves_the_park_and_it_counts_on -q 2>&1 | grep -E "^E|passed|failed" | head -6
Exit: 0
Output:
    E       KeyError: 'parked'
    1 failed in 0.35s

### Call 32

Command:
    uv run --group dev pytest tests/test_factory_park.py::test_a_sibling_reviewer_leaves_the_park_and_it_counts_on -q 2>&1 | grep -B3 -A3 "KeyError" | head -30
Exit: 0
Output:
            code, out = _agent(root, capsys, "review", "code")
    >       again = out["parked"]
                    ^^^^^^^^^^^^^
    E       KeyError: 'parked'

    tests/test_factory_park.py:790: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_factory_park.py::test_a_sibling_reviewer_leaves_the_park_and_it_counts_on
    1 failed in 0.30s

### Call 33

Command:
    uv run --group dev pytest tests/test_factory_park.py::test_a_sibling_reviewer_leaves_the_park_and_it_counts_on -q --showlocals 2>&1 | grep -E "^out  |^code " | head
Exit: 0
Output:
    code       = 1
    out        = {'refusals': ["verdicts says 'stop', not 'review'"]}

### Call 34

Command:
    uv run --group dev pytest tests/test_factory_park.py::test_a_sibling_reviewer_leaves_the_park_and_it_counts_on -q --showlocals 2>&1 | grep -E "^E|^out  |^code |passed|failed" | head
Exit: 0
Output:
    1 passed in 0.57s

### Call 35

Command:
    uv run --group dev pytest tests/test_factory_park.py::test_a_sibling_reviewer_leaves_the_park_and_it_counts_on -q 2>&1 | grep -E "^E|passed|failed" | head -4
Exit: 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-2769/test_a_sibling_reviewer_leaves0/repo/.sdlc/work/008-reopen-drafts/runs/parked.md'
    1 failed in 0.24s

### Call 36

Command:
    uv run --group dev pytest tests/test_factory_park.py tests/test_modules.py tests/test_autopilot.py -q -n 1 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 80%]
    ....................................................................     [100%]
    356 passed in 89.51s (0:01:29)

### Call 37

Command:
    uv run --group dev ruff check plugins/factory/scripts/parking.py plugins/factory/scripts/autopilot.py plugins/factory/scripts/factory.py tests/test_factory_park.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/parking.py plugins/factory/scripts/autopilot.py plugins/factory/scripts/factory.py tests/test_factory_park.py tests/test_autopilot.py
Exit: 0
Output:
    All checks passed!
    5 files already formatted

### Call 38

Command:
    uv run --group dev pytest tests/test_board.py -q -k park
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 621 deselected in 3.11s

### Call 39

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/parking.py
     M tests/test_autopilot.py
     M tests/test_factory_park.py
    ?? .sdlc/work/478-agent-park-loose-ends/
    4339791b File 2026-12-19-36

## Run 2

Session: 56478075-b8da-4a41-a2e7-6eeb6c85be53
Task: mend
Replaced: 403686ab0dbcd539

### Call 1

Command:
    uv run --group dev pytest tests/test_factory_park.py tests/test_modules.py tests/test_autopilot.py -q -n 1
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 20%]
    ........................................................................ [ 40%]
    ........................................................................ [ 60%]
    ........................................................................ [ 80%]
    ....................................................................     [100%]
    356 passed in 114.69s (0:01:54)

