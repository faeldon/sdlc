# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f148fc23-136f-43e7-8f2c-0c55501366bf
Task: build

### Call 1

Command:
    ls .sdlc/work/378-mid-run-findings && cat .sdlc/work/378-mid-run-findings/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **A finding as a `- DECISION: [finding]` tag.** `RAISED_RE`'s readers, `reraise_of()` and the answer machinery all assume a decision asks for an answer. A line of its own keeps every one of them unchanged.
    - **A finding that stops the run, or names `decide`.** The intent's constraint is that only blocking decisions stop.
    - **An amendment that also rewrites a requirement.** That is an edit of what was approved, not an addition to it, and it has no record shape that `move`'s pattern covers. Left as a blocking decision, then a restart.
    - **The supervisor amending on its own reading of a direction.** The constraint says never.
    - **A board card change to show findings.** Not needed: the need text already reaches the card.

    ## Verification

    - `./check.sh`: ruff, the format check and pytest all pass, and `claude plugin validate --strict` is clean.
    - `uv run --group dev pytest -q tests/test_factory_edits.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_factory_agent.py tests/test_sdlc.py tests/test_board.py tests/test_factory_docs.py tes
    - `uv run --quiet --script scripts/sdlc.py accept NNN`: the `checks.md` sections for R17 and R18 pass.
    - The person's checks, each a paid run:
      - A real `/sdlc-factory:build` of a small Tier 2 change, with a direction given while a review round is running. Healthy: no stop, no `runs/edited.md`, and the builder's next step reports the direction.
      - A builder or reviewer writes a `- FINDING:` line. Healthy: the supervisor reports it at once, the card moves to Needs you, and `tell --to D<n>` clears it.
      - An `add a requirement:` answer. Healthy: `amend` adds one numbered line, and the next review names it.

    ?? .sdlc/work/378-mid-run-findings/
    c6a9a57e Retire 2026-12-12-13
    9a3dd56b Close 376-bash-rules-keep-holds
    0186b5bb Let per-command holds reach hosts whose Bash rules the wrapper can't change

### Call 2

Command:
    ls .sdlc/work/378-mid-run-findings/runs && cat .sdlc/work/378-mid-run-findings/runs/* 2>/dev/null | head -50; wc -l plugins/factory/scripts/*.py scripts/factory_records.py scripts/sdlc.py; ls plugins/factory/prompts plugins/factory/agents plugins/factory/skills; echo $SDLC_CPUS
Exit: 0
Output:
    land-checks.md
    land-fix.md
    land-review.md
    mend.md
    reask.md
    resolve.md
    review.md
    rework.md
    spec.md
    train-resolve.md

    plugins/factory/skills:
    autopilot
    build
    decide
    eval
    land
    review
    spec
    1

### Call 3

Command:
    grep -n "DIRECTION_RE\|def read_directions\|def session_edits\|^WATCHED\|def raised_decisions\|RAISED_RE\b\|def question_lines\|def unwrapped\|^LEDGER_RE\|def read_ledger\|MOVE_ANSWER_RE\|def move_answers\|def move_spec\|def cmd_move\|def child_env\|^STEPS\|def cmd_answer\|def _vouch\b\|def vouched\b\|def vouched_text\|def recorded_closes\|RECORDS_LEDGER\b =\|def cmd_decisions\|def reraise_of\|def requirement_items\|AUTOPILOT_RUN_ENV =\|def cmd_ask\|def cmd_verdicts\|def loop_state\|^@command\|def command(" plugins/factory/scripts/factory.py | head -150
Exit: 0
Output:
    9100:@command(
    9336:@command(
    9352:@command(
    9535:@command(
    9613:@command(
    9688:@command(
    9995:@command(
    10438:@command(
    11069:@command(
    11368:@command(
    11390:@command(
    11457:@command(
    11516:@command(
    11608:@command(
    11632:@command(
    11641:@command(
    11656:@command(
    11670:@command(
    11706:@command(
    11716:@command(

### Call 4

Command:
    sed -n 370,450p plugins/factory/scripts/factory.py && sed -n 2640,2760p plugins/factory/scripts/factory.py
Exit: 0
Output:
        found.sort()
        problems = []
        if len(found) > 1:
            names = ", ".join(f"build/{p.name}" for _, p in found)
            problems.append(f"{names}: a change is upgraded once, and these are {len(found)} records")
        n, path = found[0]
        where = f"build/{path.name}"
        lines = path.read_text(encoding="utf-8").splitlines()
        m = UPGRADED_RE.match(lines[0]) if lines else None
        if not m:
            return None, [*problems, f"{where} doesn't open with UPGRADED: D<n>"]
        entry = next((d for d in read_ledger(folder) if d["id"] == m.group(1)), None)
        if entry is None or upgrade_answer([entry]) is None:
            return None, [*problems, (
                f"{where} names {m.group(1)}, which isn't a decided blocking line in decisions.md "
                "answered `upgrade to Tier 2`"
            )]  # fmt: skip
        return {
            "round": n, "decision": entry["id"], "question": entry["text"], "answer": entry["answer"],
            "record": where,

### Call 5

Command:
    sed -n 2840,3320p plugins/factory/scripts/factory.py
Exit: 0
Output:
                    ticked = "- [x]" + line.rstrip("\r\n")[len("- [ ]") :]
                    line = f"{ticked}{marks[m.group(2)]}\n"
                lines.append(line)
                if m and m.group(2) in fills:
                    lines += fills[m.group(2)]
            path.write_text("".join(lines), encoding="utf-8", newline="\n")
        pending = [d["id"] for d in ledger if d["kind"] == "blocking" and d["open"]]
        assumed = [d["id"] for d in ledger if d["kind"] == "default" and d["open"]]
        bare = [d for d in assumed if len(next(e for e in ledger if e["id"] == d)["options"]) < 2]
        superseded = [k for k, v in marks.items() if v.startswith(SUPERSEDED)]
        return emit(
            {"change": folder.name, "decisions": ledger, "added": added}
            | {"pending": pending, "assumed": assumed, "superseded": superseded, "unmarked": unmarked}
            | {"settled": settled, "unsettled": unsettled, "bare": bare, "reraised": reraised}
        )


    @command(
        "decisions",
        "the agents' decisions into decisions.md",

### Call 6

Command:
    sed -n 4270,4500p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def recorded_closes(folder: Path) -> list[str]:
        """Every `closes:` value the ledger recorded for change `folder`, oldest first; [] without a
        ledger. A line that won't parse is skipped. It reads the whole ledger on every call, with no
        cache: an `agent` run calls it twice (its reading's `intent_closes()` and `record_closes()`),
        and each such run starts a whole agent session, so a cache inside one process would save one
        read of a small file (228 R7, pinned by `test_an_agent_run_reads_the_closes_once`)."""
        where = _slot_dir(folder)
        try:
            lines = (where / RECORDS_LEDGER).read_text(encoding="utf-8").splitlines() if where else []
        except (OSError, UnicodeDecodeError):
            return []
        found = []
        for line in lines:
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if isinstance(row, dict) and row.get("change") == folder.name and "closes" in row:
                found.append(str(row["closes"]))

### Call 7

Command:
    sed -n 1,140p plugins/factory/scripts/run_state.py && grep -n "def \|moving\|_moves\|directing\|\"move\"" plugins/factory/scripts/run_state.py | sed -n 1,200p
Exit: 0
Output:
    191:        out["moving"] = moving
    207:    out["directing"] = [d["id"] for d in out["directions"]] + [a["id"] for a in out["again"]]
    279:    def key(role: str) -> tuple[str, int]:
    307:    elif out["moving"]:
    308:        out["next"] = "move"
    333:    elif unreviewed and out["directing"] and not (gate and gate["current"] == "FAIL"):
    358:    elif out["directing"]:
    383:def _docs_at(docs: dict | None, n: int | None) -> dict | None:
    388:def _reanswered(root: Path, folder: Path, ledger: list[dict], built: int) -> list[dict]:
    410:def _moves(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
    416:    moving, problems = None, []
    426:        elif not found[0]["moved"] and moving is None:
    427:            moving = {"decision": d["id"], "requirement": req}
    428:    return moving, problems
    431:def park_problem(park: dict) -> str:
    439:def _park_state(
    465:def early_stop(folder: Path, rounds: list[dict], first: int) -> tuple[list[str], list[str]]:
    492:def cheap_nits(r: dict) -> list[tuple[str, str]]:
    503:def read_gate(folder: Path, n: int) -> dict | None:
    509:def _gate_state(root: Path, folder: Path, built: int) -> tuple[dict | None, str | None]:

### Call 8

Command:
    sed -n 144,430p plugins/factory/scripts/run_state.py
Exit: 0
Output:
    def _moves(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
        """The first move the person answered whose requirement still stands unmoved in `spec.md`, as
        `{"decision", "requirement"}` (241 R9), and a problem for each move the spec can't place: a
        requirement its `## Requirements` doesn't hold, or holds twice (R10)."""
        spec = folder / "spec.md"
        items = factory.requirement_items(spec.read_text(encoding="utf-8") if spec.is_file() else "")
        moving, problems = None, []
        for d in factory.move_answers(ledger):
            req = factory.MOVE_ANSWER_RE.match(d["answer"]).group(1).upper()
            found = [x for x in items if x["id"] == req]
            if len(found) != 1:
                held = f"holds {req} {len(found)} times" if found else f"holds no {req}"
                problems.append(
                    f"{d['id']} moves {req} to Verification, but spec.md's ## Requirements {held}: "
                    "edit spec.md by hand, then rerun"
                )
            elif not found[0]["moved"] and moving is None:
                moving = {"decision": d["id"], "requirement": req}
        return moving, problems

### Call 9

Command:
    grep -n "\[\"open\"\]\|\[\"kind\"\] != \"default\"\|\[\"kind\"\] == \"look\"\|!= \"look\"" plugins/factory/scripts/*.py scripts/factory_records.py scripts/sdlc.py scripts/board.py
Exit: 0
Output:
    scripts/sdlc.py:5334:    unanswered = found["open"] + found["fix"]
    scripts/sdlc.py:6855:        unfiled = any(r["kind"] == "look" and not r.get("filed") for r in reasons)
    scripts/sdlc.py:7834:        open_ids = [f"{r['id']}-{r['slug']}" for r in analyze(home)["open"]]
    scripts/sdlc.py:7835:    out["open"] = open_ids
    scripts/sdlc.py:12036:    for rec in analyze(home)["open"]:
    scripts/sdlc.py:12313:    for rec in a["open"]:
    scripts/sdlc.py:12456:    if bugs and bugs["open"]:
    scripts/sdlc.py:12579:        found = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    scripts/sdlc.py:12606:    for rec in a["open"] + a["ready"]:
    scripts/sdlc.py:12611:    for rec in a["open"]:
    scripts/sdlc.py:12672:    alive = [f"{r['id']}-{r['slug']}" for r in a["open"]] + [
    scripts/sdlc.py:12675:    for rec in a["open"]:
    scripts/sdlc.py:12683:    open_ids = [f"{r['id']}-{r['slug']}" for r in a["open"]]
    scripts/sdlc.py:12691:    a["next_up"] = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    scripts/sdlc.py:12693:    fixing = {f for r in a["open"] for f in r.get("fixes") or []}
    plugins/factory/scripts/landing.py:669:                    if d["open"] and d["kind"] == "default"],
    plugins/factory/scripts/landing.py:723:        said = "acknowledged" if d["kind"] == "look" else "decided"
    plugins/factory/scripts/landing.py:1142:    if [d for d in ledger if d["open"]]:
    plugins/factory/scripts/landing.py:1144:    assumed = [d["id"] for d in ledger if d["open"] and d["kind"] == "default"]
    scripts/board.py:204:        found = sdlc.next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))

### Call 10

Command:
    sed -n 3320,3560p plugins/factory/scripts/factory.py && sed -n 1130,1160p plugins/factory/scripts/landing.py && sed -n 800,900p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    # ---------------------------------------------------------------- opening seeds (R11, R12)


    def plan_wave(main: Path, state: dict, items: list[dict], room: int) -> dict:
        """The planner's next plan (231 R8) toward the run's goal: every candidate placed, at most
        `room` of them in its WAVE lines, which are the wave, in order. The script refuses a reply
        `read_plan()` won't read and asks once more with the refusal (the planner's mend); a second
        refusal ends the planning."""
        found = candidates(items, state["bounds"], state, state.get("goal"))
        if not found:
            return {"wave": [], "why": "no candidate is left within the bounds"}
        problem, results = None, []
        level = state["bounds"]["level"]
        for _ in range(2):
            write_brief(main, state, "wave", wave_brief(state, found, room, problem))
            result = run_step(main, commands("wave")[0], main)
            results.append(result)
            if why := _failed(result):
                return {"wave": [], "why": f"the planner failed: {why}", "results": results}

### Call 11

Command:
    sed -n 3800,3960p plugins/factory/scripts/factory.py && sed -n 6580,6680p plugins/factory/scripts/factory.py && sed -n 6830,6880p plugins/factory/scripts/factory.py && sed -n 6040,6080p plugins/factory/scripts/factory.py
Exit: 0
Output:
        `SDLC_CPUS` set to it over any value already set (237 R3, 355 R11), and without, `SDLC_CPUS`
        as this process has it. `take_markers()` still guards what
        this doesn't reach: git and its hooks, which get `git_env()` (333), and `sdlc.py`. Never
        `ROUND_ENV` either, which only `_run_check()` sets, for a round check (321 R5). It starts
        from `host_env()`, so none of them finds the plugin's own virtual environment on `PATH`
        (332). Nor a session's own `CLAUDE_CODE_SHELL_PREFIX` (363): a wrapper `_claude()` wrote is
        taken out, a host's own kept."""
        markers = (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV, *ROUND_ENV, MACHINE_HELD)
        env = {k: v for k, v in host_env().items() if k not in markers}
        # A session's own command wrapper (363) reaches nothing it runs; a host's own prefix does.
        if COMMAND_PREFIX_RE.match(PurePosixPath(env.get(SHELL_PREFIX_ENV, "")).name):
            del env[SHELL_PREFIX_ENV]
        if cpus is not None:
            env[SDLC_CPUS] = str(cpus)
        return env


    def _run_check(
        root: Path, command: str, capture: bool, cpus: int, extra: dict[str, str] | None = None
    ) -> subprocess.CompletedProcess:

### Call 12

Command:
    grep -n "def _claude\|child_env(\|def cmd_command_run\|MACHINE_HELD =\|SHELL_PREFIX_ENV =\|def take_markers\|def loop_env" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5832:MACHINE_HELD = "SDLC_MACHINE_HELD"
    plugins/factory/scripts/factory.py:6055:def child_env(cpus: int | None = None) -> dict[str, str]:
    plugins/factory/scripts/factory.py:6087:    `[ui] shoot`. A check's environment is `child_env(cpus)`, with `extra` over it: a round check's
    plugins/factory/scripts/factory.py:6095:            env={**child_env(cpus), **(extra or {})},
    plugins/factory/scripts/factory.py:6099:        env={**child_env(cpus), **(extra or {})},
    plugins/factory/scripts/factory.py:6309:    python = _placeholders(python_found(child_env()), root)
    plugins/factory/scripts/factory.py:7277:def _claude(
    plugins/factory/scripts/factory.py:7289:    weight for as long as it runs; its environment is `child_env()` with an agent's share, no
    plugins/factory/scripts/factory.py:7295:    environment is `child_env()` with the share of the weight `agent_hold()` holds for it for
    plugins/factory/scripts/factory.py:7330:            env={**child_env(machine_share(weight, slots)), **told},
    plugins/factory/scripts/factory.py:7393:SHELL_PREFIX_ENV = "CLAUDE_CODE_SHELL_PREFIX"
    plugins/factory/scripts/factory.py:7443:def _claude_version() -> tuple[int, ...] | None:
    plugins/factory/scripts/factory.py:7449:            stdin=subprocess.DEVNULL, timeout=30, env=child_env(),
    plugins/factory/scripts/factory.py:7826:    done = subprocess.run(_agent_shell(command), env=child_env())
    plugins/factory/scripts/factory.py:7830:def cmd_command_run(
    plugins/factory/scripts/factory.py:7837:    through `_agent_shell()`, its environment `child_env()` with `SDLC_CPUS` its share and
    plugins/factory/scripts/factory.py:7864:                    env={**child_env(machine_share(weight, machine["slots"])),
    plugins/factory/scripts/factory.py:10916:            stdin=subprocess.DEVNULL, timeout=SETUP_TIMEOUT, env=child_env(),
    plugins/factory/scripts/factory.py:11278:                stderr=subprocess.STDOUT, env=child_env(), **group,
    plugins/factory/scripts/factory.py:11332:                        env=child_env(),

### Call 13

Command:
    sed -n 7277,7345p plugins/factory/scripts/factory.py && sed -n 7810,7875p plugins/factory/scripts/factory.py && sed -n 5395,5440p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def loop_marker(name: str) -> str | None:
        """A loop's marker as this process was started with it (or, in process, as it is set now)."""
        return LOOP_MARKERS.get(name) or os.environ.get(name)


    def loop_env() -> dict[str, str]:
        """The environment for a loop's own `factory.py` child: this one with the markers this process
        was started with put back, to which the loop adds its own."""
        return {**os.environ, **LOOP_MARKERS}


    def autopilot_running(root: Path) -> bool:
        """Whether this process is one of a live `autopilot --run`'s children in this repo: the env
        names this repo's lock file, and another descriptor holds that lock now. A lock file that
        isn't there, or an env naming any other path, is never a run."""
        said, where = loop_marker(AUTOPILOT_RUN_ENV), _slot_dir(root)
        if not said or where is None:
            return False
        lock = where / AUTOPILOT_RUN_LOCK

### Call 14

Command:
    grep -n "LEDGER_RE\|def reading\|def card_reading\|def open_ledger\|RECORDS_LEDGER\|json.loads" scripts/factory_records.py | head -40; grep -n "def needs_of\|def answered\b\|def answered(" scripts/sdlc.py
Exit: 0
Output:
    701:        for m in map(LEDGER_RE.match, text.splitlines())
    707:def card_reading(folder: Path, problems: list[str]) -> dict:
    751:        m = LEDGER_RE.match(line)
    851:            row = json.loads(line)
    876:            row = json.loads(line)
    947:    entries = [e for e in map(LEDGER_RE.match, ledger.splitlines()) if e]
    1000:    for e in filter(None, map(LEDGER_RE.match, (show(LEDGER_FILE) or "").splitlines())):
    1256:            row = json.loads(line)
    1293:            row = json.loads(line)
    1605:# `factory.py`'s `RECORDS_LEDGER`, `RECORDS_LOCK`, `_record_digest()` and `_ledger_line()`,
    1608:RECORDS_LEDGER = "sdlc-factory-records.jsonl"
    1628:    want = json.loads(ledger_line(change, record, text))
    1636:            if json.loads(line) == want:
    1830:        data = json.loads(text)
    1923:        data = json.loads(text)
    1985:        data = json.loads(text)
    2018:        data = json.loads(text)
    2201:        state = json.loads(text)
    6796:def needs_of(rec: dict) -> list[str]:
    6906:def answered(rec: dict) -> bool:

### Call 15

Command:
    sed -n 570,790p scripts/factory_records.py && sed -n 935,1010p scripts/factory_records.py && sed -n 1600,1645p scripts/factory_records.py
Exit: 0
Output:
        `vouched()` reads it: a missing or unreadable ledger vouches nothing, a garbled line is
        skipped."""
        want = json.loads(ledger_line(change, record, text))
        # Strict, not `_text_or_empty()`: an undecodable ledger vouches nothing here as in `vouched()`.
        try:
            lines = ledger.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError):
            return False
        for line in lines:
            try:
                if json.loads(line) == want:
                    return True
            except ValueError:
                continue
        return False


    def gate_attempts(path: Path) -> list[dict]:
        """A gate record's attempts on disk (`read_gate_attempts()`), [] without the file."""
        try:

### Call 16

Command:
    sed -n 840,885p scripts/factory_records.py; sed -n 1245,1300p scripts/factory_records.py; sed -n 6796,6920p scripts/sdlc.py
Exit: 0
Output:
        if rec.get("stage") != "test" or not any(n.startswith(asks) for n in needs):
            return None
        return f"/sdlc-factory:decide {rec['id']}"


    def answered(rec: dict) -> bool:
        """An escalation the person has answered: an ESCALATE at `test` that needs nothing more, which
        `needs_of()` allows only with a ledger line or a reason, every line ticked, every gate reason
        cleared by a current green hand gate, and any `Reconsider` section's look acknowledged."""
        # A ship under way holds back the escalation's needs, which answers none of them.
        unshipped = {**rec, "shipping": None}
        return (
            rec.get("stage") == "test" and rec.get("decision") == "ESCALATE" and not needs_of(unshipped)
        )


    # The board's columns, by the state of the work, the same for a change built by hand or by the
    # factory (`board.html`'s `COLUMNS`, keyed as these): a stage's own column by its `stage:` line, or
    # by `seen_stage()` for a change built by hand. `status` prints its sections by them too.
    BY_STAGE = {"plan": "planned", "design": "designing", "build": "building", "ready": "ready"}

### Call 17

Command:
    grep -n "\"looks\"\|\[\"looks\"\]\|looks=" scripts/sdlc.py scripts/board.py | head -20; grep -n "^def column" -A40 scripts/sdlc.py | head -60
Exit: 0
Output:
    6944-        return "ready" if ready else "building"
    6945-    if stage == "plan" and entry["mode"] == "factory" and entry.get("specifying"):
    6946-        return "designing"
    6947-    return BY_STAGE.get(entry.get("seen") or stage or "", "needs-you")
    6948-
    6949-
    6950-def seen_stage(entry: dict, folder: Path, home: Path, trunk: str | None) -> str | None:
    6951-    """How far a change built by hand has got, past what its `stage:` says: nothing moves that line
    6952-    between `plan` (or a Tier 2's `design`) and `shipped`, so the board and `status` read it.
    6953-    `ready` once ship's review has written `findings.md`, or once a gate run by hand passed on the
    6954-    build as it stands (`sdlc.py gate`'s record, current), and never while that record is current
    6955-    and red; `build` once the change touches a path outside the change folders and the plugin's
    6956-    own state, in its branch's commits or, in a worktree of its own, its uncommitted edits. None
    6957-    when neither says more, and always for a factory run, whose stage line the factory moves
    6958-    itself."""
    6959-    stage = entry["stage"]
    6960-    # A Tier 2 at `plan` has no spec yet: what it touches isn't its build.
    6961-    moving = ("plan", "design", "build") if entry["tier"] == 1 else ("design", "build")
    6962-    if entry["mode"] != "manual" or stage not in moving:
    6963-        return None

### Call 18

Command:
    grep -n "factory_records.reading(\|card_reading(\|\.reading(folder\|reading(" scripts/sdlc.py scripts/board.py scripts/closing.py | head; 
Exit: 0
Output:
    scripts/board.py:461:        entry.update(sdlc.factory_records.card_reading(folder, problems))
    scripts/sdlc.py:3862:    (`factory_records.read_reading()`), or None. Read-only: each hold's lock is opened read-only
    scripts/sdlc.py:3888:        out["reading"] = records.read_reading(
    scripts/sdlc.py:8570:def _load_ci_reading():
    scripts/sdlc.py:8582:ci_reading = _load_ci_reading()
    scripts/sdlc.py:12635:        seen = factory_records.reading(folder) if (folder / "runs").is_dir() else {"problems": []}

### Call 19

Command:
    sed -n 12625,12670p scripts/sdlc.py; sed -n 450,480p scripts/board.py
Exit: 0
Output:
            entry.update(sdlc.factory_records.card_reading(folder, problems))
            # A stopped run sits at `build`; past it the record is history, and read past.
            entry["stopped"] = (
                read(sdlc.factory_records.STOPPED.as_posix(), lambda: _stopped(folder), None)
                if rec["stage"] == "build"
                else None
            )
            # The mend its supervisor started on that stop (233), which keeps it off Needs you.
            entry["mending"] = (
                read(sdlc.factory_records.STEP.as_posix(),
                     lambda: sdlc.factory_records.mending(folder), None)
                if entry["stopped"]
                else None
            )  # fmt: skip
            # A park the run left at `build` (222 R16): its track's gate, and past its deadline, cut
            # by the base branch's `[park] deadline` as `verdicts` cuts it (229), a need.
            entry["parked"] = (
                read(sdlc.factory_records.PARKED.as_posix(),
                     lambda: sdlc.factory_records.park(folder, sdlc._park_deadline_at(home, trunk)),
                     None)

### Call 20

Command:
    grep -n "Words for a running change" -A30 plugins/factory/skills/build/SKILL.md | head -60; grep -n "move\b\|factory.py\" move\|allowed-tools" plugins/factory/skills/build/SKILL.md | head -20
Exit: 0
Output:
    886-on; a line marked `→ superseded by D<m>` is no assumption, shown as one line beside D<m>, the
    887-default that replaced it, never counted as open), the defaults the approver settled, apart from
    888-those still assumed, each with its reason (the approver's calls, never the person's), and with any
    889-still open, that `/sdlc-factory:decide <NNN>` asks them one at a time (on a READY, the defaults the
    890-approver carried to the landing, which the landing's yes confirms as shown, or `decide` takes
    891-first); what `carry` added to `notes.md`, the files changed (`git diff --stat` in its worktree), and
    892-what the run cost: the `cost` that `stage <NNN> test` printed, its `usd` total and the split
    893-`by_role` and `by_model`, called the API-equivalent cost Claude Code reported (on a subscription,
    5:allowed-tools:
    28:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move *)'
    286:already written by `upgrade`; `spec.md`, edited by `move` on your answer, when a builder asks to
    287:move a requirement the factory can't check to Verification and you say so;
    712:     requirement the factory can't check goes to Verification (a builder offers it as `move R<n>
    713:     to Verification`), write their answer starting with exactly those words, `→ decided: move
    715:     names `move`. Only the person's answer moves a requirement, never an agent's question or your
    729:   - **`move`**: the person's answer to `moving`'s `decision` moves its `requirement` to the
    732:     `## Verification`. It commits nothing, and a rerun finds nothing left to move. Then the
    736:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
    817:     Hand it back, then ask the script again (step 2), which names `done` once the move is made:
    843:     Never write the evidence or the verdict yourself, and never move a verdict to the first line.

### Call 21

Command:
    sed -n 1,60p plugins/factory/skills/build/SKILL.md; sed -n 640,760p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
         own `sdlc.py upgrade`, which sets `tier: 2` and `stage: plan` and scaffolds `spec.md` and
         `plan.md` where they are missing, keeping a `plan.md` the builder wrote. It commits nothing,
         and a rerun finishes one cut short. A refusal is a stop for the change, reported. It happens
         once: there is no second upgrade, and no downgrade.

         ```bash
         uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py upgrade <NNN>
         ```

       - **`spec`**: an upgraded change owes its spec before round `round` builds. Go back to Step 1:
         `start` reports `upgraded`, and the spec-writer drafts it, told the upgrade, the person's
         answer and that the build so far is in the worktree; then ask Step 2's question, `start`'s
         `question` in its upgraded form, and on a yes run Step 3's `write-spec` and stages, only the
         moves still owed when `written` is true. Nothing builds on the spec before that yes. Then come
         back here: `verdicts` names `build` at round `round`.

       - **`review`**: start every reviewer in `missing` **in one message**, so they run in parallel,
         each with:

         ```bash

### Call 22

Command:
    ls tests | head -80; sed -n 1,80p tests/test_factory_edits.py
Exit: 0
Output:
    def test_a_builder_session_that_writes_the_spec_stops_the_run(tmp_path, capsys, monkeypatch):
        """spec.md, written where none was (a Tier 1 change), is an edit too: its record says it was
        missing, and keeps no copy of what wasn't there."""
        root = _change(tmp_path, tier=1)
        folder = _folder(root)
        (folder / "spec.md").unlink()
        edit = lambda: (folder / "spec.md").write_text("# a spec\n", encoding="utf-8")  # noqa: E731
        _session(monkeypatch, edit)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 1 and "spec.md" in out["problem"], out
        text = (folder / factory.EDITED).read_text(encoding="utf-8")
        assert "EDITED: spec.md" in text and "WAS: missing" in text, text
        assert not list((folder / "runs").glob("spec.md*.before")), "nothing was there to keep"


    @pytest.mark.portable
    def test_a_reviewer_is_not_watched(tmp_path, capsys, monkeypatch):
        """A role with no Edit isn't watched, so the supervisor's `decisions` beside a reviewer that
        still runs never stops the run (the Approach's constraint: this guards the builder and the
        resolver)."""

### Call 23

Command:
    sed -n 1,200p tests/factory_helpers.py | grep -n "^def \|^NAME\|^[A-Z_]* =" ; grep -n "session_edits(\|watched_texts(\|EDITS_ROLES" plugins/factory/scripts/factory.py
Exit: 0
Output:
    58:def git_calls(monkeypatch) -> list[tuple[str, ...]]:
    77:def _change(
    102:def _run(capsys, fn, *args) -> tuple[int, dict]:
    107:def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
    121:EVIDENCE = "\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n"
    122:FULL = ["code", "security", "test", "behaviour"]
    125:def _build_report(root: Path, n: int, *lines: str) -> None:
    133:def said_calls(text: str) -> list[dict]:
    150:def _recorded(reply: Path, text: str | None = None) -> None:
    166:def _verified(root: Path, n: int, kept: list[str] = (), dropped: list[str] = ()) -> None:
    176:def _round(root: Path, n: int, **verdicts: str) -> None:
    189:def _main_moves(root: Path, *names: str) -> None:
    4368:EDITS_ROLES = ("builder", "resolver")
    4378:def watched_texts(folder: Path) -> dict[str, bytes | None]:
    4389:def session_edits(
    4400:    now = watched_texts(folder)
    8714:    reported, never retried. A session of a role that edits (`EDITS_ROLES`) that changed a
    8716:    (`session_edits()`)."""
    8904:        watched = watched_texts(folder) if role in EDITS_ROLES else None
    8910:    edited = session_edits(root, folder, role, task, session, watched) if watched else None

### Call 24

Command:
    sed -n 60,200p tests/factory_helpers.py; sed -n 8890,8915p plugins/factory/scripts/factory.py
Exit: 0
Output:
            else:
                where = {"round": state["round"]}
            first = state.get("first") or 1
            rnd, land = where.get("round"), where.get("land")
            purpose = purpose_of(task, role, rnd, first, land, cost_rows(folder))
            tagged = {"purpose": purpose, "task": task, **where}
            # What the person and the script alone write, as the session finds it, for an agent that
            # can edit: read again the moment it ends, before the script writes anything (276).
            watched = watched_texts(folder) if role in EDITS_ROLES else None
            started = _utc_now()
            # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
            code, replies, problem, figures, *streamed = _claude(argv, root)
            # What the audit of the session's commands found (363 R11): a note, never a problem.
            note = AGENT_HOLD.get("note")
        edited = session_edits(root, folder, role, task, session, watched) if watched else None
        calls = streamed[0] if streamed else None
        if figures:
            record_cost(folder, session, role, model, figures, started, _utc_now(), tagged)
        out = {"change": folder.name, "task": task, "role": role, "model": model, "session": session}
        out.update(to=target.relative_to(root).as_posix() if target else None, exit=code)

### Call 25

Command:
    grep -n "MACHINE_HELD\|kwargs\[\"env\"\]\|env=\|def test_child_env" tests/test_factory_agent.py tests/test_factory.py 2>/dev/null | head -20; ls tests/test_factory.py; grep -rn "def test_child_env" tests | head
Exit: 0
Output:
    ls: tests/test_factory.py: No such file or directory
    tests/test_autopilot.py:1861:def test_child_env_drops_the_markers_and_sets_the_share(monkeypatch) -> None:
    tests/test_autopilot.py:1891:def test_child_env_leaves_out_the_plugins_environment(monkeypatch, tmp_path) -> None:

### Call 26

Command:
    sed -n 1,40p tests/test_suite_shape.py | head -40; sed -n 1855,1895p tests/test_autopilot.py; grep -n "def test.*claude.*env\|def test.*session.*env\|_claude(\[" tests/test_factory_agent.py tests/test_machine.py | head
Exit: 0
Output:
        monkeypatch.setenv("PATH", os.pathsep.join([own, str(person)]))
        monkeypatch.setenv("VIRTUAL_ENV", str(env))
        return own, str(person)


    def test_child_env_leaves_out_the_plugins_environment(monkeypatch, tmp_path) -> None:
        """332 R6: `child_env()` starts from `host_env()`: neither it nor `child_env(2)` holds the
        running environment's `bin` or its `VIRTUAL_ENV`, while the person's `PATH` entry, and what
        `test_child_env_drops_the_markers_and_sets_the_share` asserts, still hold."""
        own, person = _fake_env(monkeypatch, tmp_path)
    tests/test_factory_agent.py:286:    code, replies, problem, *_ = factory._claude(["claude"], tmp_path)
    tests/test_factory_agent.py:291:    assert factory._claude(["claude"], tmp_path)[1] == ["one", "one\ntwo"]
    tests/test_factory_agent.py:301:    code, replies, problem, figures, _ = factory._claude(["claude"], tmp_path)
    tests/test_factory_agent.py:330:        code, replies, problem, got, _ = factory._claude(["claude"], tmp_path)
    tests/test_machine.py:883:        factory._claude(["claude"], root)
    tests/test_machine.py:1006:            factory._claude(["claude"], root)
    tests/test_machine.py:2374:        factory._claude(["claude", "-p", "x"], root)
    tests/test_machine.py:2389:        factory._claude(["claude", "-p", "x", "--session-id", "s-9"], root)
    tests/test_machine.py:2412:        factory._claude(["claude", "-p", "x"], root)
    tests/test_machine.py:2467:        factory._claude(["claude", "-p", "x"], root)

### Call 27

Command:
    sed -n 270,300p tests/test_factory_agent.py; grep -n "PREVIEW_LINES\|SHELL_UNKNOWN\|def build_preview" plugins/factory/scripts/factory.py | head; grep -n "build_preview\|SHELL_UNKNOWN" tests/test_factory_agent.py | head
Exit: 0
Output:
        """140 R3: a real session's stream (`tests/fixtures/stream-two-replies.jsonl`): a reviewer
        that started a background task, replied with its verdict, and was woken by the task's notice
        to reply again. The verdict is among the replies, and it is the one a reviewer's holds."""
        text = (Path(__file__).parent / "fixtures" / "stream-two-replies.jsonl").read_text("utf-8")
        _stream(monkeypatch, text)
    1805:PREVIEW_LINES = 40
    1809:    """A WAIT's preview cut to `PREVIEW_LINES`: past it, the first lines and a closing line saying
    1813:    more = len(lines) - PREVIEW_LINES
    1818:    return "\n".join([*lines[:PREVIEW_LINES], closing])
    1823:SHELL_UNKNOWN = (
    1831:    """`SHELL_UNKNOWN` on Windows (`win32`), else None: which shell a session gets is Claude Code's
    1833:    return SHELL_UNKNOWN if platform == "win32" else None
    1967:def build_preview(
    1976:    list; with a hold, a `Waits on:` line first for each of `waits`. Cut to `PREVIEW_LINES`: the
    8689:    """`text`'s `## Requirements` section, heading and all, cut to `PREVIEW_LINES` against `path`;
    1649:    assert factory.SHELL_UNKNOWN not in plain["warnings"]
    1650:    assert factory.SHELL_UNKNOWN not in plain["preview"]
    1653:    assert code == 0 and out["warnings"].count(factory.SHELL_UNKNOWN) == 1, out
    1654:    assert out["preview"].splitlines()[-1] == factory.SHELL_UNKNOWN
    1657:        assert words in factory.SHELL_UNKNOWN, words

### Call 28

Command:
    sed -n 1960,2030p plugins/factory/scripts/factory.py; sed -n 1625,1660p tests/test_factory_agent.py; grep -n "def _stream" -A15 tests/test_factory_agent.py | head -20
Exit: 0
Output:
            assert words in factory.SHELL_UNKNOWN, words
        assert not ran.exists(), "start ran claude"


    261:def _stream(monkeypatch, stdout: str, returncode: int = 0) -> None:
    262-    monkeypatch.setattr(factory.subprocess, "run", lambda *a, **k: _Done(stdout, returncode))
    263-
    264-
    265-def _event(kind: str, text: str | None = None, **fields) -> str:
    266-    if kind == "assistant":
    267-        message = {"role": "assistant", "content": [{"type": "text", "text": text}]}
    268-        return json.dumps({"type": "assistant", "message": message})
    269-    return json.dumps({"type": "result", "is_error": False, "result": text, **fields})
    270-
    271-
    272-@pytest.mark.portable
    273-def test_claude_returns_every_reply_in_order(tmp_path, monkeypatch) -> None:
    274-    """140 R1: each assistant event's text and each result's, a result that repeats the reply
    275-    before it counted once, in the order the session gave them."""
    276-    lines = [

### Call 29

Command:
    grep -n "^## \|direction" plugins/factory/prompts/common.md | head -60; grep -ln "DECISION:" plugins/factory/prompts/*.md plugins/factory/agents/*.md
Exit: 0
Output:
    8:## head
    12:## check
    16:## land-diff
    20:## weigh
    24:## weigh-no-confirm
    28:## weigh-bare
    32:## versions
    36:## direction
    38:The person directed this change in decisions.md (${ids}), in their own words:${words}Build to each from now on, the later word where two differ. A direction inside the spec, or a Tier 1's Approach, is built to. One that contradicts a num
    plugins/factory/prompts/common.md
    plugins/factory/prompts/mend.md
    plugins/factory/agents/approver.md
    plugins/factory/agents/builder.md
    plugins/factory/agents/reviewer-behaviour.md
    plugins/factory/agents/reviewer-code.md
    plugins/factory/agents/reviewer-docs.md
    plugins/factory/agents/reviewer-security.md
    plugins/factory/agents/reviewer-test.md
    plugins/factory/agents/reviewer-ui.md
    plugins/factory/agents/reviewer-ux.md

### Call 30

Command:
    sed -n 1,80p plugins/factory/prompts/common.md; grep -n "DECISION" plugins/factory/agents/reviewer-code.md plugins/factory/agents/reviewer-behaviour.md plugins/factory/agents/arbiter.md plugins/factory/prompts/review.md plugins/factory/prompts/build.md plugins/factory/prompts/arbitrate.md
Exit: 0
Output:
    ## weigh-no-confirm

    Weigh each open default in decisions.md, ${ids}, with exactly one line each: `- SETTLED: D<n>: <the reason, naming where the spec, the code or a round answers it>`, or `- ESCALATED: D<n>: <why only the person can decide>`. None may be carri

    ## weigh-bare

    These have no options yet: ${ids}. Under the ESCALATED line of each you escalate, give two to four indented `  - OPTION: <option> — <pros and cons>` lines, the default first, then one `  - WHY: <why the default was chosen>`.

    ## versions

    The person approved these versions in decisions.md: ${versions}. Build from each, and name each in your report on its own line, `- VERSION: D<n>: <the version you built from>`.

    ## direction

    The person directed this change in decisions.md (${ids}), in their own words:${words}Build to each from now on, the later word where two differ. A direction inside the spec, or a Tier 1's Approach, is built to. One that contradicts a number
    plugins/factory/agents/reviewer-behaviour.md:100:not a CHANGE: raise it as `- DECISION: [blocking] ...` with the options and your recommendation.
    plugins/factory/agents/reviewer-behaviour.md:108:- DECISION: [blocking] Should a draft reopened twice keep both edits? Recommend the newest.
    plugins/factory/agents/reviewer-code.md:114:`- DECISION: [blocking] <question>, options, your recommendation` when the change can't be judged
    plugins/factory/agents/reviewer-code.md:117:of yours or another agent's names it: `- DECISION: [default] (supersedes D<n>) <the new default>`,
    plugins/factory/agents/reviewer-code.md:132:- DECISION: [default] Log the draft id? Assuming no.

### Call 31

Command:
    grep -n "move" docs/FEATURES.md docs/PROCESS.md | head; grep -n "\`move\`" plugins/factory/README.md | head; grep -n "def test.*STEPS\|def test.*table\|README" tests/test_factory_park.py | head
Exit: 0
Output:
    docs/PROCESS.md:23:  uninstall["/sdlc:uninstall<br/>calls: config, uninstall<br/>removes what setup wrote"] --> wuninstall["WAIT: /sdlc:uninstall"]
    docs/FEATURES.md:50:- **`gate`**: the host's commands a change must pass before it moves on, judged by their exit and never by a person: `[commands] check`, and the slow gate when the diff calls for it, run by `/sdlc:ship`, `sdlc.py gate` a
    docs/FEATURES.md:73:- **`parked`**: a factory change waiting on a host resource its check said is held (the base branch's `[park] exit`), with what is held, by whom, its next retry and a deadline the host can't move; past the deadline it st
    docs/FEATURES.md:82:- **`/sdlc:close`**: lands a shipped change on the base branch, mirrors it to the tracker, removes its folder in a `Close` commit with its measured trailers, and cleans up. Specified: `skills/close/SKILL.md`. Depends on:
    docs/FEATURES.md:169:- **`checks.md`**: a change's acceptance checks, each a block ship reruns before it commits, and the factory landing reruns through `factory.py accept`, before its commit unless the build's `precheck` already passed it
    524:  If your answer starts `move R<n> to Verification`, `verdicts` names `move`, and `factory.py move`
    540:  the train loop ever runs one. A Tier 2's first-round `move`/`keep` question still comes first.
    612:| `move` | `build` | `factory.py move`, run on your `move R<n> to Verification` answer | you |
    184:    root = _busy_change(tmp_path, f"printf more >> README.md; {BUSY}")
    188:    assert out["exit"] == "75" and out["tree"] == "changed: README.md", out
    190:    assert text.startswith("GATE: FAIL\n") and "Tree: changed: README.md" in text, text
    368:    """R17: every `next` the reading names is in `STEPS`, and the README's table has a row for
    374:    readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")

### Call 32

Command:
    sed -n 1,60p tests/test_feature_map.py | grep -n "def \|COMMAND\|FEATURES\|PROCESS" ; grep -n "factory.py\|\`restart\`\|upgrade" docs/FEATURES.md | head -20; grep -n "upgrade\|restart" docs/PROCESS.md | head
Exit: 0
Output:
    1:"""The two maps (179): `docs/FEATURES.md`, every feature a host gets with its definition, where it
    2:is specified and what it depends on, and `docs/PROCESS.md`, the change, release and retro loops.
    18:FEATURES = ROOT / "docs" / "FEATURES.md"
    19:PROCESS = ROOT / "docs" / "PROCESS.md"
    23:def _load():
    43:def _text(path: Path) -> str:
    47:def _entries() -> dict[str, str]:
    50:    for line in _text(FEATURES).splitlines():
    58:def _skills() -> dict[str, Path]:
    169:- **`checks.md`**: a change's acceptance checks, each a block ship reruns before it commits, and the factory landing reruns through `factory.py accept`, before its commit unless the build's `precheck` already passed it on the change as
    20:  wupdate -->|restart Claude Code| setup

### Call 33

Command:
    sed -n 60,200p tests/test_feature_map.py
Exit: 0
Output:
        r"prompts/(land-)?verify\.md",
    )
    # The one paragraph that names the old command on purpose, to say it is gone: REFERENCE.md's
    # *After an update*, which a host reads to move its CI. Every line of it is exempt, and it must
    # still be there, so the exemption never outlives it.
    RENAME_NOTE = ("docs/REFERENCE.md", "**`sdlc.py check` is now `sdlc.py vet`.**")
    # What history holds is left as it was written: the change folders, the retrospectives and the
    # direction doc they keep.
    PROSE = (
        "AGENTS.md",
        "README.md",
        "docs/*.md",
        "guide/*.md",
        "defaults/*.md",
        "templates/*.md",
        "skills/**/*.md",
        "agents/*.md",
        ".sdlc/SDLC.md",
        ".sdlc/REVIEW.md",
        ".sdlc/PRODUCT.md",

### Call 34

Command:
    ls tests/prompts | head; grep -rln "contradicts a numbered requirement" tests | head; grep -n "^WRAPPED_RE" -B3 plugins/factory/scripts/factory.py; grep -rn "blocking|default|look" --include=*.py . | grep -v "^./.claude" | head
Exit: 0
Output:
    approve-autopilot.txt
    approve-defaults-bare.txt
    approve-defaults-closes.txt
    approve-defaults-sensitive.txt
    approve-defaults.txt
    approve-directed.txt
    approve-exhausted.txt
    approve-irreversible.txt
    approve-person.txt
    approve-stuck.txt
    tests/prompts/direct.txt
    466-# A line in one pair of backticks, round all of it past its indent or round what follows its
    467-# bullet: an approver that wraps its `- ESCALATED:` line still gives it (246). Nothing else
    468-# before the bullet is read, so a quoted example in prose is never a reason.
    469:WRAPPED_RE = re.compile(r"^(\s*)(?:`(- .*)`|(- )`(.*)`)\s*$")
    plugins/factory/scripts/factory.py:437:LEDGER_RE = re.compile(r"^- \[( |x)\] (D\d+) \(([^,)]+), (blocking|default|look)\): (.+?)\s*$")
    scripts/factory_records.py:85:LEDGER_RE = re.compile(r"^- \[( |x)\] (D\d+) \(([^,)]+), (blocking|default|look)\): (.+?)\s*$")

### Call 35

Command:
    grep -n "def test" tests/test_prompts.py | head -20; grep -n "direct.txt\|UPDATE\|regen" tests/test_prompts.py | head; grep -rn "direction\b" plugins/factory/scripts/factory.py | grep "prompt_part" 
Exit: 0
Output:
    541:def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
    551:def test_every_recorded_copy_is_a_case() -> None:
    599:def test_no_prompt_prose_in_the_script() -> None:
    606:def test_every_prompt_part_is_rendered(tmp_path, monkeypatch) -> None:
    675:def test_a_prompt_file_that_doesnt_match_is_refused(
    697:def test_land_mend_is_refused_on_either_of_its_files(tmp_path, monkeypatch, name) -> None:
    708:def test_a_missing_prompt_file_is_a_refusal(tmp_path, monkeypatch) -> None:
    717:def test_filled_text_is_never_read_as_a_placeholder(tmp_path, monkeypatch) -> None:
    733:def test_the_land_fix_prompt_tells_a_fix_already_made(tmp_path, monkeypatch) -> None:
    745:def test_a_crlf_prompt_file_gives_the_same_prompt(tmp_path, monkeypatch) -> None:
    759:def test_prompts_are_read_from_the_plugin_alone(tmp_path, monkeypatch) -> None:
    772:def test_prompt_files_hold_no_path() -> None:
    783:def test_the_factory_readme_names_the_prompts_folder() -> None:
    793:def test_a_decided_version_reaches_the_builders_prompt(tmp_path, monkeypatch) -> None:
    817:def test_every_builder_prompt_names_the_approved_versions(tmp_path, monkeypatch) -> None:
    834:def test_a_ledger_with_no_version_sends_todays_prompt(tmp_path, monkeypatch) -> None:
    848:def test_a_version_mismatch_reaches_one_reviewer_as_a_change(tmp_path, monkeypatch) -> None:
    868:def test_an_answered_round_tells_the_mismatch_to_its_own_reviewers(tmp_path, monkeypatch) -> None:
    plugins/factory/scripts/factory.py:8024:        told.append(prompt_part("common", "direction", ids=ids, words=words))

### Call 36

Command:
    sed -n 520,560p tests/test_prompts.py; sed -n 8005,8035p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def direction_text(state: dict) -> str:
        """What a builder prompt adds for the person's directions its session hasn't been sent
        (`state["directions"]`, 273 R2) and each decided line it raised again (`state["again"]`,
        R6): the `common.direction` part, then a `decided.again` part each; empty with neither."""
        told = []
        if directions := state.get("directions") or []:
            words = "".join(f"\n{d['id']}: {d['words']}" for d in directions) + "\n"
            ids = ", ".join(d["id"] for d in directions)
            told.append(prompt_part("common", "direction", ids=ids, words=words))
        for again in state.get("again") or []:
            told.append(prompt_part("decided", "again", decided=again["id"], answer=again["answer"]))
        return " ".join(told)


    def followed(root: Path, folder: Path, state: dict, upto: int | None = None) -> str:
        """The person's directions the builder's session was sent by round `upto` (every round when
        None), as `R<k>: <words>` joined by `; `, for a reviewer, the arbiter or the approver (273
        R8): what a vouched directed record names, from the session's first round, a restart's or
        1; empty with none."""
        restart = state.get("restart")

### Call 37

Command:
    grep -n "look\|kind" plugins/factory/skills/decide/SKILL.md | head -30; grep -n "2.1.346" docs/REFERENCE.md
Exit: 0
Output:
    22:escalates the rest, with any other reason it escalates for: a `look`, filed in the
    51:`items`, each open line in id order (`id`, `kind`, `source`, `reply`, `question`, `options`, `why`,
    61:away (`id`, `kind`, `question`, `answer`), its calls and never theirs. Whenever it holds any, show
    88:- A `look` item (`kind: look`, the approver's reason in `question`, its `reply` `decision.md`): read
    89:  the decision around it, and ask whether they have looked. The question names what to look at:
    94:  what they checked, as text. A look is never answered for them, and never by an agent. The
    135:A look's answer is `→ decided: seen`, or the words they gave for what they checked.
    307:rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346, so a host's
    314:`claude` older than 2.1.346, with a Bash `allow` rule falling back too below that version, which

### Call 38

Command:
    sed -n 1,40p tests/test_factory_decisions.py; grep -n "^def test" tests/test_factory_decisions.py | head -5; wc -l tests/test_factory_decisions.py tests/test_factory_edits.py tests/test_factory_loop.py; grep -n "def _slot_dir" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
    87:def test_a_default_decision_lets_the_run_go_on_as_assumed(tmp_path, capsys) -> None:
    102:def test_a_default_supersedes_an_earlier_one_once(tmp_path, capsys) -> None:
    135:def test_a_default_can_supersede_one_raised_in_the_same_pass(tmp_path, capsys) -> None:
        2094 tests/test_factory_decisions.py
         203 tests/test_factory_edits.py
        2366 tests/test_factory_loop.py
        4663 total
    4817:def _slot_dir(root: Path) -> Path | None:
    4818-    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    4819-    return Path(common) if common else None
    4820-
    4821-
    4822-def _try_lock(fd: int) -> bool:
    4823-    """Take an exclusive lock on `fd` without waiting: True when taken, False when another holds
    4824-    it. Each platform's module is imported here only, never at the top: neither exists on both."""
    4825-    if os.name == "nt":
    4826-        import errno
    4827-        import msvcrt
    4828-
    4829-        os.lseek(fd, 0, os.SEEK_SET)

### Call 39

Command:
    sed -n 40,100p tests/test_factory_decisions.py; sed -n 80,203p tests/test_factory_edits.py
Exit: 0
Output:
        one an agent placed under the session's own name, or one left from an earlier stop, is never
        cited, and the stop says the digest to restore to instead."""
        root = _change(tmp_path)
        folder = _folder(root)
        ledger = folder / "decisions.md"
        ledger.write_text(LEDGER, encoding="utf-8")
        ticked = LEDGER.replace("- [ ] D1", "- [x] D1").rstrip("\n") + " → decided: 50\n"
        before = factory.watched_texts(folder)
        (folder / "runs").mkdir()
        for name in ("decisions.md.before", "decisions.md.s-1.before"):
            (folder / "runs" / name).write_text(ticked, encoding="utf-8")
        ledger.write_text(ticked, encoding="utf-8")
        assert factory.session_edits(root, folder, "builder", "fix", "s-1", before)
        copy = folder / "runs" / "decisions.md.s-1.before"
        assert copy.read_text(encoding="utf-8") == LEDGER, "the script's copy replaces the agent's"
        [problem] = factory.edit_problems(root, folder)
        assert "decisions.md.s-1.before" in problem and "decisions.md.before" not in problem, problem
        copy.write_text(ticked, encoding="utf-8")
        [problem] = factory.edit_problems(root, folder)
        assert ".before" not in problem and "WAS" in problem, problem

### Call 40

Command:
    cat >> tests/test_factory_decisions.py <<'EOF'


    # ---------------------------------------------------------------- the person's words mid-run (378)


    def _tell(root: Path, words: str) -> Path:
        """The words file the build skill writes with `Write` before it runs `tell`."""
        path = root / ".sdlc" / "work" / NAME / "runs" / "tell.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(words, encoding="utf-8")
        return path


    @pytest.mark.portable
    def test_tell_appends_a_direction_and_removes_the_words_file(tmp_path, capsys) -> None:
        """378 R1: `tell --to direction` writes a `# Decisions` heading where there is no ledger, then
        `- [x] R<n> (person, direction): <words>`, `<n>` one past the highest `R`, and removes
        `runs/tell.md`; the direction is one `read_directions()` reads."""
        root = _change(tmp_path, stage="build")
        folder = root / ".sdlc" / "work" / NAME
        words = _tell(root, "Keep the screen in this change.\n")
        code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
        assert code == 0 and out["id"] == "R1", out
        assert not words.exists()
        ledger = (folder / "decisions.md").read_text(encoding="utf-8")
        assert ledger == "# Decisions\n\n- [x] R1 (person, direction): Keep the screen in this change.\n"
        (folder / "decisions.md").write_text(
            ledger + "- [ ] D1 (builder round 1, default): Page at 50?\n"
            "- [x] R4 (person, restart): Build it in mock mode.",
            encoding="utf-8",
        )
        _tell(root, "Build it in mock mode.")
        code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
        assert code == 0 and out["id"] == "R5", out
        lines = (folder / "decisions.md").read_text(encoding="utf-8").splitlines()
        assert lines[-2:] == [
            "- [x] R4 (person, restart): Build it in mock mode.",
            "- [x] R5 (person, direction): Build it in mock mode.",
        ], lines
        assert [d["id"] for d in factory.read_directions(folder)] == ["R1", "R5"]


    @pytest.mark.portable
    def test_tell_refuses_outside_build(tmp_path, capsys) -> None:
        """378 R1: refused, writing nothing and keeping the words file, at any stage but `build`, with
        no words file or an empty one, with words over two lines, and where the next `R` id is taken."""
        root = _change(tmp_path, stage="test")
        folder = root / ".sdlc" / "work" / NAME
        words = _tell(root, "Keep the screen.\n")
        code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
        assert code == 1 and "stage: test" in out["refusals"][0], out
        assert words.exists() and not (folder / "decisions.md").exists()
        intent = folder / "intent.md"
        intent.write_text(intent.read_text().replace("stage: test", "stage: build"), encoding="utf-8")
        for text, said in (("  \n", "empty"), ("One.\nTwo.\n", "one line")):
            _tell(root, text)
            code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
            assert code == 1 and said in out["refusals"][0], out
        words.unlink()
        code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
        assert code == 1 and "runs/tell.md" in out["refusals"][0], out
        clash = "# Decisions\n\n- [x] R1 (person, direction): One.\n  R2 (person, direction): Two.\n"
        (folder / "decisions.md").write_text(clash, encoding="utf-8")
        _tell(root, "Three.")
        code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
        assert code == 1 and "R2" in out["refusals"][0], out
        assert (folder / "decisions.md").read_text(encoding="utf-8") == clash
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 41

Command:
    cat >> tests/test_factory_edits.py <<'EOF'


    # ---------------------------------------------------------------- the person's write (378)


    def _tell(root: Path, capsys, words: str) -> None:
        """The person's direction, as the build skill gives it while a session runs: the words file,
        then `tell`, which must take it."""
        path = _folder(root) / "runs" / "tell.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(words, encoding="utf-8")
        code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
        assert code == 0, out


    @pytest.mark.portable
    def test_a_persons_write_row_vouches_no_record(tmp_path, capsys):
        """378 R2: `tell` appends a row with `from` and `sha256` for `decisions.md`, before its write;
        the row vouches for no record, the ledger as written included, and reads as no closes."""
        root = _change(tmp_path, stage="build")
        folder = _folder(root)
        _tell(root, capsys, "Keep the screen.")
        ledger = factory._slot_dir(root) / factory.RECORDS_LEDGER
        rows = [factory.json.loads(x) for x in ledger.read_text(encoding="utf-8").splitlines()]
        [row] = [r for r in rows if r.get("record") == "decisions.md"]
        text = (folder / "decisions.md").read_text(encoding="utf-8")
        assert row == {"change": NAME, "record": "decisions.md", "from": "missing",
                       "sha256": factory._record_digest(text)}  # fmt: skip
        assert not factory.vouched(root, folder, folder / "decisions.md")
        assert not factory.vouched_text(root, folder, "decisions.md", text)
        assert factory.recorded_closes(folder) == []


    @pytest.mark.portable
    def test_a_direction_told_mid_session_is_no_agent_edit(tmp_path, capsys, monkeypatch):
        """378 R3: a builder session during which the person's direction is told (`tell`, run where
        the stand-in session runs) changes `decisions.md` by a chain of person's-write rows alone: no
        stop, no `runs/edited.md`."""
        root = _change(tmp_path, stage="build")
        folder = _folder(root)
        (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
        _session(monkeypatch, lambda: _tell(root, capsys, "Keep the screen."))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and "problem" not in out, out
        assert not (folder / factory.EDITED).exists()
        assert "R1 (person, direction): Keep the screen." in (folder / "decisions.md").read_text()


    @pytest.mark.portable
    def test_an_agent_edit_before_a_told_direction_still_stops(tmp_path, capsys):
        """378 R3: the agent ticks D1 itself, then the person's direction is told: the told row's
        `from` is the agent's text, which the session's own `before` can't reach, so it stops."""
        root = _change(tmp_path, stage="build")
        folder = _folder(root)
        ledger = folder / "decisions.md"
        ledger.write_text(LEDGER, encoding="utf-8")
        before = factory.watched_texts(folder)
        ledger.write_text(LEDGER.replace("- [ ] D1", "- [x] D1"), encoding="utf-8")
        _tell(root, capsys, "Keep the screen.")
        problem = factory.session_edits(root, folder, "builder", "build", "s-1", before)
        assert problem and "decisions.md" in problem, problem
        assert "EDITED: decisions.md" in (folder / factory.EDITED).read_text(encoding="utf-8")


    @pytest.mark.portable
    def test_an_agent_edit_after_a_told_direction_still_stops(tmp_path, capsys):
        """378 R3: the person's direction is told, then the agent edits the ledger: no row's `sha256`
        is the text now, so it stops."""
        root = _change(tmp_path, stage="build")
        folder = _folder(root)
        ledger = folder / "decisions.md"
        ledger.write_text(LEDGER, encoding="utf-8")
        before = factory.watched_texts(folder)
        _tell(root, capsys, "Keep the screen.")
        ledger.write_text(ledger.read_text(encoding="utf-8") + "- [x] R2 (person, direction): Ship it.\n")
        problem = factory.session_edits(root, folder, "builder", "build", "s-1", before)
        assert problem and "decisions.md" in problem, problem


    @pytest.mark.portable
    def test_two_told_lines_in_one_session_chain(tmp_path, capsys):
        """378 R3: two directions told in one session, from no ledger at all, chain from `missing`
        through both rows to the text now; spec.md changed in the same session is still a stop, and
        names spec.md alone."""
        root = _change(tmp_path, stage="build")
        folder = _folder(root)
        before = factory.watched_texts(folder)
        _tell(root, capsys, "Keep the screen.")
        _tell(root, capsys, "Build it in mock mode.")
        assert factory.session_edits(root, folder, "builder", "build", "s-1", before) is None
        assert not (folder / factory.EDITED).exists()
        (folder / "spec.md").write_text("# rewritten\n", encoding="utf-8")
        problem = factory.session_edits(root, folder, "builder", "build", "s-2", before)
        assert problem and "spec.md" in problem and "decisions.md" not in problem, problem
    EOF
    grep -n "^import\|^from" tests/test_factory_edits.py
Exit: 0
Output:
    8:from __future__ import annotations
    10:from pathlib import Path
    12:import pytest
    13:from factory_helpers import NAME, _change, _round, _run, _verdicts, factory

### Call 42

Command:
    sed -n 1,40p tests/test_factory_agent.py | grep -n "import\|from"; sed -n 240,262p tests/test_factory_agent.py; grep -n "^MARKERS" -A3 tests/test_autopilot.py
Exit: 0
Output:
        # A line that doesn't parse is skipped and counted, never raised.
        with (folder / "runs" / "costs.jsonl").open("a", encoding="utf-8") as f:
            f.write("not json\n")
        assert factory.run_cost(folder)["unknown"] == 2


    class _Done:
        """What `subprocess.run` returns, for `_claude()` read without a process."""

        def __init__(self, stdout: str, returncode: int = 0, stderr: str = "") -> None:
            self.stdout, self.returncode, self.stderr = stdout, returncode, stderr


    def _stream(monkeypatch, stdout: str, returncode: int = 0) -> None:
        monkeypatch.setattr(factory.subprocess, "run", lambda *a, **k: _Done(stdout, returncode))
    1832:MARKERS = (factory.AUTOPILOT_RUN_ENV, factory.landing.TRAIN_RUN_ENV)
    1833-
    1834-
    1835-@pytest.mark.portable

### Call 43

Command:
    cat >> tests/test_factory_agent.py <<'EOF'


    @pytest.mark.portable
    def test_an_agent_session_is_marked_and_tell_refuses_inside_one(tmp_path, capsys, monkeypatch):
        """378 R4: every `claude` session `_claude()` starts is given `AGENT_SESSION_ENV`, and an
        agent's own commands keep it (`_run_unheld()`, as `command-run` runs them); `tell` run with it
        set refuses, writing nothing and keeping the words file."""
        seen = []

        def run(argv, *args, **kwargs):
            seen.append(kwargs.get("env") or {})
            return _Done(_event("result", "Built it."))

        monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)
        monkeypatch.setattr(factory.subprocess, "run", run)
        factory._claude(["claude"], tmp_path)
        assert seen[-1].get(factory.AGENT_SESSION_ENV), seen[-1].keys()
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
        factory._run_unheld("true")
        assert seen[-1].get(factory.AGENT_SESSION_ENV) == "1"
        monkeypatch.undo()
        root = _change(tmp_path / "x", stage="build")
        folder = root / ".sdlc" / "work" / NAME
        words = folder / "runs" / "tell.md"
        words.parent.mkdir(parents=True)
        words.write_text("Keep the screen.\n", encoding="utf-8")
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
        code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
        assert code == 1 and "agent" in out["refusals"][0], out
        assert words.exists() and not (folder / "decisions.md").exists()


    def test_the_shell_note_follows_the_cut_of_a_long_upgraded_preview() -> None:
        """378 R19 (nit 2026-12-10-14): an upgraded `start` whose spec runs past `PREVIEW_LINES` is
        cut, and the shell note is still the preview's last line, after the cut's closing line."""
        start = {
            "light": {"rounds": 1, "reviewers": ["code"]}, "rounds": 3, "reviewers": ["code", "test"],
            "max_runs": 12, "models_at": {"full": {"builder": "opus"}, "light": {"builder": "sonnet"}},
            "upgraded": {"round": 2, "decision": "D1", "answer": "upgrade to Tier 2"},
        }  # fmt: skip
        spec = "\n".join(f"R{n}. It holds {n}." for n in range(1, factory.PREVIEW_LINES + 10))
        text = factory.build_preview(start, "./check.sh", spec, note=factory.SHELL_UNKNOWN)
        lines = text.splitlines()
        assert lines[-1] == factory.SHELL_UNKNOWN, lines[-3:]
        assert len(lines) == factory.PREVIEW_LINES + 2, "the cut, its closing line, then the note"
        assert f"R{factory.PREVIEW_LINES + 9}." not in text, "the spec's tail is past the cut"
    EOF
    cat >> tests/test_autopilot.py <<'EOF'


    @pytest.mark.portable
    def test_child_env_strips_the_agent_session_marker(monkeypatch) -> None:
        """378 R4: no host command the factory starts is given `AGENT_SESSION_ENV`, even while it is
        set here, as a session's own `factory.py check` would have it."""
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
        assert factory.AGENT_SESSION_ENV not in factory.child_env()
        assert factory.AGENT_SESSION_ENV not in factory.child_env(2)
        assert factory.os.environ[factory.AGENT_SESSION_ENV] == "1", "it never edits this environment"
    EOF
    grep -n "import" tests/test_factory_agent.py | sed -n 1,30p | grep -n "NAME\|_change\|_run\b" 
Exit: 0
Output:
    (Bash completed with no output)

### Call 44

Command:
    sed -n 19,40p tests/test_factory_agent.py; sed -n 1800,1822p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # The most lines a WAIT's dialog preview shows before it is cut (210).
    PREVIEW_LINES = 40


    def _preview_cut(text: str, path: str | None) -> str:
        """A WAIT's preview cut to `PREVIEW_LINES`: past it, the first lines and a closing line saying
        how many more there are, in `path`, or `shown above` when no file holds them yet. `sdlc.py`
        and `factory.py` each hold this text, since neither imports the other, pinned by a test."""
        lines = text.splitlines()
        more = len(lines) - PREVIEW_LINES
        if more <= 0:
            return text
        where = f" in {path}" if path else ", shown above"
        closing = f"… {more} more line{'s' if more > 1 else ''}{where}"
        return "\n".join([*lines[:PREVIEW_LINES], closing])


    # What `start --for build` says on Windows (330 R8), where Claude Code may give a headless session
    # `PowerShell` and no `Bash`: a warning and the preview's last line, never a refusal.

### Call 45

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_decisions.py -k "tell" tests/test_factory_edits.py tests/test_factory_agent.py::test_an_agent_session_is_marked_and_tell_refuses_inside_one tests/test_factory_agent.py::test_the_shell_note_follows_the_cut_of_a_long_upgraded_preview tests/test_autopilot.py::test_child_env_strips_the_agent_session_marker 2>&1 | tail -15
Exit: 0
Output:
            def run(argv, *args, **kwargs):
                seen.append(kwargs.get("env") or {})
                return _Done(_event("result", "Built it."))

    >       monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)
                               ^^^^^^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_under_test' has no attribute 'AGENT_SESSION_ENV'

    tests/test_factory_agent.py:2040: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_tell_appends_a_direction_and_removes_the_words_file
    FAILED tests/test_factory_decisions.py::test_tell_refuses_outside_build - Att...
    FAILED tests/test_factory_agent.py::test_an_agent_session_is_marked_and_tell_refuses_inside_one
    3 failed, 146 deselected in 1.36s

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    reps = [
    ("    markers = (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV, *ROUND_ENV, MACHINE_HELD)\n",
     "    markers = (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV, *ROUND_ENV, MACHINE_HELD, AGENT_SESSION_ENV)\n"),
    ("        weight, told = 1, {SHELL_PREFIX_ENV: str(prefix), **timeouts}\n    else:\n        weight = AGENT_HOLD[\"weight\"] or 1\n        told = {MACHINE_HELD: str(weight)}\n",
     "        weight, told = 1, {SHELL_PREFIX_ENV: str(prefix), **timeouts}\n    else:\n        weight = AGENT_HOLD[\"weight\"] or 1\n        told = {MACHINE_HELD: str(weight)}\n    told[AGENT_SESSION_ENV] = \"1\"\n"),
    ("    done = subprocess.run(_agent_shell(command), env=child_env())\n",
     "    done = subprocess.run(_agent_shell(command), env={**child_env(), **session_marker()})\n"),
    ("                    env={**child_env(machine_share(weight, machine[\"slots\"])),\n                         MACHINE_HELD: str(weight)},\n",
     "                    env={**child_env(machine_share(weight, machine[\"slots\"])),\n                         MACHINE_HELD: str(weight), **session_marker()},\n"),
    ]
    for a,b in reps:
        assert s.count(a)==1, a
        s = s.replace(a,b)
    p.write_text(s)
    EOF
    grep -n "own hint (355 R7)" plugins/factory/scripts/factory.py
Exit: 0
Output:
    6129:    own children (216 R2), nor `MACHINE_HELD`, an agent's own hint (355 R7); with `cpus`,

### Call 47

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    a = "    own children (216 R2), nor `MACHINE_HELD`, an agent's own hint (355 R7); with `cpus`,\n"
    b = ("    own children (216 R2), nor `MACHINE_HELD`, an agent's own hint (355 R7), nor\n"
         "    `AGENT_SESSION_ENV`, which an agent's own commands get back (`session_marker()`, 378 R4); with `cpus`,\n")
    assert s.count(a)==1
    s = s.replace(a,b)
    p.write_text(s)
    EOF
    grep -n "^def cmd_move" plugins/factory/scripts/factory.py
Exit: 0
Output:
    6664:def cmd_move(root: Path, ident: str) -> int:

### Call 48

Command:
    grep -n "^def arg\b\|^def arg(" -A8 plugins/factory/scripts/factory.py | head -12
Exit: 0
Output:
    183:def arg(*names: str, **kwargs) -> tuple:
    184-    """One `add_argument` call, recorded for `_parser()` to make."""
    185-    return ("arg", names, kwargs)
    186-
    187-
    188-def exclusive(*args: tuple, required: bool = False) -> tuple:
    189-    """A mutually exclusive group of `arg()`s, recorded for `_parser()` to make."""
    190-    return ("group", required, args)
    191-

### Call 49

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_decisions.py::test_tell_appends_a_direction_and_removes_the_words_file tests/test_factory_decisions.py::test_tell_refuses_outside_build tests/test_factory_edits.py tests/test_factory_agent.py::test_an_agent_session_is_marked_and_tell_refuses_inside_one tests/test_factory_agent.py::test_the_shell_note_follows_the_cut_of_a_long_upgraded_preview tests/test_autopilot.py::test_child_env_strips_the_agent_session_marker 2>&1 | tail -15
Exit: 0
Output:
    ..................                                                       [100%]
    18 passed in 4.11s

### Call 50

Command:
    cp plugins/factory/scripts/factory.py /tmp/f378.bak && python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); s=p.read_text()
    s=s.replace('    if "decisions.md" in changed and person_chain(','    if False and "decisions.md" in changed and person_chain(',1); p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_factory_edits.py 2>&1 | tail -4; cp /tmp/f378.bak plugins/factory/scripts/factory.py && grep -c 'if False and' plugins/factory/scripts/factory.py
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_factory_edits.py::test_a_direction_told_mid_session_is_no_agent_edit
    FAILED tests/test_factory_edits.py::test_two_told_lines_in_one_session_chain
    2 failed, 11 passed in 3.84s
    0

### Call 51

Command:
    sed -n 1,60p tests/test_factory_loop.py | grep -v "^$"; grep -n "def test.*direct" tests/test_factory_loop.py tests/test_factory_decisions.py | head
Exit: 0
Output:
        _run,
        _step,
        _tier1_run,
        _touch,
        _upgraded,
        _verdicts,
        _verified,
        factory,
        said_calls,
        sdlc,
    )
    from test_evidence_record import HOST_PATTERN, base_redacts
    # ---------------------------------------------------------------- config
    def test_config_defaults_and_its_warnings(tmp_path: Path, monkeypatch) -> None:
        monkeypatch.setattr(factory, "usable_cores", lambda: 8)
        cfg, warnings = factory.load_config(tmp_path)
        assert cfg == {
    tests/test_factory_loop.py:2293:def test_verdicts_names_direct_for_an_undelivered_direction(tmp_path, capsys, monkeypatch):
    tests/test_factory_decisions.py:1957:def test_a_direction_line_is_read_and_never_a_ledger_entry(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:2109:def test_tell_appends_a_direction_and_removes_the_words_file(tmp_path, capsys) -> None:

### Call 52

Command:
    sed -n 2285,2366p tests/test_factory_loop.py
Exit: 0
Output:
        _run(capsys, factory.cmd_decisions, root, "008")
        ledger = folder / "decisions.md"
        text = ledger.read_text(encoding="utf-8").replace("- [ ] D1", "- [x] D1")
        ledger.write_text(text.replace("at 50?\n", "at 50? → decided: 50\n", 1), encoding="utf-8")
        _gate(root, capsys)
        _round(root, 1, code="CHANGES")
        _verified(root, 1, kept=["code: code fix 1"])
        _build_report(root, 2, REASKED.replace("at 50?", "at 50 or 100, as before?"))
        _, out = _run(capsys, factory.cmd_decisions, root, "008")
        assert out["reraised"] == [{"id": "D1", "source": "builder round 2"}] and out["pending"] == []
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"]) == ("direct", 2), out
        assert out["again"] == [{"id": "D1", "answer": "50"}]
        seen = _session(root, monkeypatch, reply=REASKED.replace("at 50?", "at fifty?"))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "direct", None, None)
        assert code == 0 and out["directed"] == ["D1"], out
        assert "D1 is decided in decisions.md: 50. Build on it; never raise it again." in seen[-1]
        _, out = _run(capsys, factory.cmd_decisions, root, "008")
        assert out["added"] == [] and out["pending"] == []
        assert _verdicts(root, capsys)["next"] == "gate", "a third raise moves the run on"

### Call 53

Command:
    sed -n 2262,2284p tests/test_factory_loop.py
Exit: 0
Output:
    # ---------------------------------------------------------------- a person's direction (273)


    DIRECTION = "- [x] R1 (person, direction): keep the screen in this change\n"


    def _direct(folder: Path, line: str = DIRECTION) -> None:
        path = folder / "decisions.md"
        text = path.read_text(encoding="utf-8") if path.is_file() else "# Decisions\n\n"
        path.write_text(text + line, encoding="utf-8")


    def _session(root: Path, monkeypatch, reply: str = "Followed it.\n") -> list[str]:
        """The builder's session on record, and a stand-in that keeps each prompt and writes a file."""
        folder = root / ".sdlc" / "work" / NAME
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
        seen: list[str] = []

        def session(argv, cwd):

### Call 54

Command:
    cat >> tests/test_factory_loop.py <<'EOF'


    # ---------------------------------------------------------------- the person's words mid-run (378)


    def _told(root: Path, capsys, words: str) -> None:
        """The person's direction as the build skill gives it: the words file, then `tell`."""
        path = root / ".sdlc" / "work" / NAME / "runs" / "tell.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(words, encoding="utf-8")
        code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
        assert code == 0, out


    def test_a_direction_told_during_a_review_reads_as_direct_not_stop(tmp_path, capsys, monkeypatch):
        """378 R5: a direction told while the builder's session runs, and another told while a round's
        reviews are in flight, each reach `directing` once the session ends; `next` is `direct`,
        never `stop`, and the builder's `direct` prompt carries the words."""
        root = _change(tmp_path, stage="build")
        folder = root / ".sdlc" / "work" / NAME
        reply = "Built it.\n" + EVIDENCE

        def builder(argv, cwd):
            _told(root, capsys, "keep the screen in this change")
            _touch(root, "src/drafts.py")
            return 0, [reply], None, None, said_calls(reply)

        monkeypatch.setattr(factory, "_claude", builder)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and "problem" not in out, out
        out = _verdicts(root, capsys)
        assert (out["next"], out["directing"]) == ("direct", ["R1"]), out
        seen = _session(root, monkeypatch)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "direct", None, None)
        assert code == 0 and out["directed"] == ["R1"], out
        assert "R1: keep the screen in this change" in seen[-1]
        out = _verdicts(root, capsys)
        _review(root, 1, out["missing"][0], "VERDICT: PASS")
        _told(root, capsys, "build it in mock mode")
        for role in out["missing"][1:]:
            _review(root, 1, role, "VERDICT: PASS")
        out = _verdicts(root, capsys)
        assert (out["next"], out["directing"], out["problems"]) == ("direct", ["R2"], []), out
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_factory_loop.py::test_a_direction_told_during_a_review_reads_as_direct_not_stop 2>&1 | tail -15
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 1.94s

### Call 55

Command:
    grep -n "def _escalated" -A25 tests/factory_helpers.py | head -40; grep -n "def test_ask" tests/test_factory_decisions.py | head -3
Exit: 0
Output:
    319-
    320-def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    321-    return _run(capsys, factory.cmd_restart, root, "008", words)
    322-
    323-
    324-# ---------------------------------------------------------------- a build starts current (101)
    325-
    326-
    327-needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    328-
    329-
    330-def _commit_on_main(root: Path, name: str, text: str) -> None:
    331-    (root / name).write_text(text, encoding="utf-8")
    332-    _git(root, "add", name)
    333-    _git(root, "commit", "-q", "-m", f"main changes {name}")
    334-
    335-
    723:def test_ask_lists_open_items_with_their_background_and_writes_nothing(tmp_path, capsys) -> None:
    755:def test_ask_refuses_a_change_not_at_test(tmp_path, capsys, stage) -> None:
    772:def test_ask_says_rebuild_when_an_answer_overturns_a_default(tmp_path, capsys) -> None:

### Call 56

Command:
    sed -n 723,800p tests/test_factory_decisions.py
Exit: 0
Output:
        assert out["next"] == "rebuild" and out["then"] == "/sdlc-factory:build 008", out
        path = root / ".sdlc" / "work" / NAME / "decision.md"
        path.write_text(path.read_text().replace("DECISION: ESCALATE", "DECISION: READY"))
        out = _run(capsys, factory.cmd_ask, root, "008", "D1,D3")[1]
        assert out["next"] == "rebuild" and out["then"] == "/sdlc:ship 008", out


    def test_ask_says_ship_when_every_default_is_kept(tmp_path, capsys) -> None:
        """137 R14: every answer keeps the default: ship. An id that isn't a decided line is refused."""
        root = _change(tmp_path, stage="test")
        _build_report(root, 1, PAGING)
        _run(capsys, factory.cmd_decisions, root, "008")
        _decision(root, "- ESCALATED: D1: the product's call\n")
        code, out = _run(capsys, factory.cmd_ask, root, "008", "D1")
        assert code == 1 and "D1 isn't a decided line" in out["refusals"][0], out
        _answer(root, "D1", factory.KEPT_ANSWER)
        code, out = _run(capsys, factory.cmd_ask, root, "008", "D1")
        assert code == 0 and out["items"] == [] and out["next"] == "ship", out
        code, out = _run(capsys, factory.cmd_ask, root, "008", "D1,D7")
        assert code == 1 and "D7 isn't a decided line" in out["refusals"][0], out

### Call 57

Command:
    grep -n "^def _decision" -A8 tests/test_factory_decisions.py; cat >> tests/test_factory_decisions.py <<'EOF'


    # ---------------------------------------------------------------- findings (378)

    # A finding in each shape an agent writes one: bare, continued, backticked, indented.
    FINDINGS = (
        "- FINDING: The spec's R2 assumes one draft per user; the code allows many.\n"
        "- FINDING: The scope is wrong: the list view\n"
        "  also needs the archive page.\n"
        "`- FINDING: The approach misses the import path.`\n"
        "  - FINDING: R4 names a table that doesn't exist.\n"
    )
    FOUND = [
        "The spec's R2 assumes one draft per user; the code allows many.",
        "The scope is wrong: the list view also needs the archive page.",
        "The approach misses the import path.",
        "R4 names a table that doesn't exist.",
    ]


    def test_findings_are_filed_once_in_every_shape(tmp_path, capsys) -> None:
        """378 R6: a `- FINDING:` line, bare, continued, backticked or indented, in a builder report
        and in a review, is filed once by its text as `(<source>, finding)`, after the decisions the
        same pass files; never a re-raise, and the same text from a later round files nothing."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _build_report(root, 1, "- DECISION: [default] Page at 50? Going ahead with 50.\n", FINDINGS)
        _review(root, 1, "code", "VERDICT: PASS")
        review = folder / "reviews" / "round-1" / "code.md"
        review.write_text(review.read_text() + FINDINGS.replace("R4", "R5").replace("R2", "R3"))
        code, out = _run(capsys, factory.cmd_decisions, root, "008")
        assert code == 0 and out["added"] == [f"D{n}" for n in range(1, 10)], out
        assert (out["pending"], out["assumed"], out["reraised"]) == ([], ["D1"], []), out
        ledger = factory.read_ledger(folder)
        findings = [d for d in ledger if d["kind"] == "finding"]
        assert [d["text"] for d in findings[:4]] == FOUND
        assert {d["source"] for d in findings} == {"builder round 1", "code round 1"}
        assert all(d["open"] and not d["decided"] for d in findings)
        lines = (folder / "decisions.md").read_text(encoding="utf-8").splitlines()
        assert f"- [ ] D2 (builder round 1, finding): {FOUND[0]}" in lines
        _build_report(root, 2, FINDINGS)
        assert _run(capsys, factory.cmd_decisions, root, "008")[1]["added"] == [], "once, by text"
        _answer(root, "D2", "seen")
        _build_report(root, 3, FINDINGS)
        _, out = _run(capsys, factory.cmd_decisions, root, "008")
        assert (out["added"], out["reraised"]) == ([], []), out


    def test_tell_ticks_an_open_finding_and_refuses_any_other_line(tmp_path, capsys) -> None:
        """378 R10: `tell --to D<n>` ticks that open finding with the person's words, under a
        person's-write row; a default, a blocking line, a ticked finding or no line at all is refused,
        writing nothing."""
        root = _change(tmp_path, stage="build")
        folder = root / ".sdlc" / "work" / NAME
        _build_report(root, 1, "- DECISION: [default] Page at 50? Going ahead with 50.\n", FINDINGS)
        _run(capsys, factory.cmd_decisions, root, "008")
        _tell(root, "Seen: one draft per user is right.")
        code, out = _run(capsys, factory.cmd_tell, root, "008", "D2")
        assert code == 0 and out["id"] == "D2", out
        d2 = next(d for d in factory.read_ledger(folder) if d["id"] == "D2")
        assert (d2["decided"], d2["answer"], d2["decided_by"]) == (
            True, "Seen: one draft per user is right.", "person"
        )  # fmt: skip
        ledger = (folder / "decisions.md").read_text(encoding="utf-8")
        for target in ("D1", "D2", "D9"):
            words = _tell(root, "Seen.")
            code, out = _run(capsys, factory.cmd_tell, root, "008", target)
            assert code == 1 and "isn't an open finding" in out["refusals"][0], out
            assert words.exists()
        assert (folder / "decisions.md").read_text(encoding="utf-8") == ledger


    def test_ask_lists_open_findings(tmp_path, capsys) -> None:
        """378 R10: at `stage: test`, `ask` lists each open finding as an item, `kind: finding`, its
        reply the report that raised it; one answered with words reads as a look does, no rebuild."""
        root = _change(tmp_path, stage="test")
        _build_report(root, 1, FINDINGS.splitlines(keepends=True)[0])
        _run(capsys, factory.cmd_decisions, root, "008")
        _decision(root, "")
        code, out = _run(capsys, factory.cmd_ask, root, "008", None)
        assert code == 0 and out["items"] == [
            {"id": "D1", "kind": "finding", "source": "builder round 1",
             "reply": "build/round-1.md", "question": FOUND[0], "options": [], "why": None,
             "escalated": None, "confirm": None},
        ], out  # fmt: skip
        _answer(root, "D1", "seen, and it is right")
        code, out = _run(capsys, factory.cmd_ask, root, "008", "D1")
        assert code == 0 and out["items"] == [] and out["next"] == "ship", out
    EOF
Exit: 0
Output:
    379:def _decision(root: Path, *lines: str, head: str = "DECISION: ESCALATE") -> None:
    380-    path = root / ".sdlc" / "work" / NAME / "decision.md"
    381-    path.write_text(head + "\n\nWhy.\n\n" + "".join(lines), encoding="utf-8")
    382-
    383-
    384-def test_the_approver_settles_one_default_and_escalates_another(tmp_path, capsys) -> None:
    385-    """137 R6: a SETTLED default is ticked as the approver's, its sub-lines kept; an ESCALATED one
    386-    stays open, its options filed from the approver's reply; `decision.md` is never edited."""
    387-    root = _change(tmp_path)

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_factory_decisions.py"); s=p.read_text()
    a='out["added"] == [f"D{n}" for n in range(1, 10)], out'
    assert s.count(a)==1
    s=s.replace(a,'out["added"] == [f"D{n}" for n in range(1, 8)], out')
    p.write_text(s)
    EOF
    cat >> tests/test_autopilot.py <<'EOF'


    @pytest.mark.portable
    def test_autopilot_never_answers_a_finding(tmp_path) -> None:
        """378 R10: a finding is the person's to read: `autopilot_answer()` gives no answer for one,
        and says why."""
        entry = {"id": "D4", "kind": "finding", "options": [], "text": "The scope is wrong."}
        answer, why = factory.autopilot_answer(entry)
        assert answer is None and why and "person" in why, why
    EOF
    grep -n "def test.*answer.*refus\|cmd_answer" tests/test_autopilot.py | head -5
Exit: 0
Output:
    85:        ("answer", lambda: factory.cmd_answer(root, "008", "D1", "autopilot")),
    152:        code, out = _run(capsys, factory.cmd_answer, root, "008", ident, "autopilot")
    154:    code, out = _run(capsys, factory.cmd_answer, root, "008", "D4", "autopilot")
    156:    code, out = _run(capsys, factory.cmd_answer, root, "008", "D5", "autopilot")
    158:    code, out = _run(capsys, factory.cmd_answer, root, "008", "D6", "autopilot")

### Call 59

Command:
    sed -n 120,165p tests/test_autopilot.py
Exit: 0
Output:
        (folder / "build").mkdir()
        (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
        (folder / "decision.md").write_text(
            "DECISION: ESCALATE\n\n- ESCALATED: look: The board's colours changed\n", encoding="utf-8"
        )
        for ident in ("D1", "D2", "D3"):
            code, out = _run(capsys, factory.cmd_answer, root, "008", ident, "autopilot")
            assert code == 0, out
        code, out = _run(capsys, factory.cmd_answer, root, "008", "D4", "autopilot")
        assert code == 1 and "upgrade" in out["refusals"][0], out
        code, out = _run(capsys, factory.cmd_answer, root, "008", "D5", "autopilot")
        assert code == 1 and "no option" in out["refusals"][0], out
        code, out = _run(capsys, factory.cmd_answer, root, "008", "D6", "autopilot")
        assert code == 1 and "isn't open" in out["refusals"][0], out
        text = path.read_text(encoding="utf-8")
        assert f"{DEFAULT_LINE.replace('[ ]', '[x]')}{factory.DECIDED_AUTOPILOT}" in text
        assert " → decided: " not in text.replace("D6 (builder round 1, default): Log it? →", "")
        ledger = {d["id"]: d for d in factory.read_ledger(folder)}
        assert ledger["D1"]["answer"] == factory.KEPT_ANSWER
        assert ledger["D2"]["answer"] == "30 days"

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_autopilot.py"); s=p.read_text()
    a=s[s.index("@pytest.mark.portable\ndef test_autopilot_never_answers_a_finding"):]
    b='''def test_autopilot_never_answers_a_finding(tmp_path, capsys, monkeypatch) -> None:
        """378 R10: a finding is the person's to read: `answer --by autopilot` refuses its line,
        writing nothing, inside a live run's children too."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        path = _ledger(folder, "- [ ] D1 (builder round 1, finding): The scope is wrong.")
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        before = path.read_text(encoding="utf-8")
        code, out = _run(capsys, factory.cmd_answer, root, "008", "D1", "autopilot")
        assert code == 1 and "person" in out["refusals"][0], out
        assert path.read_text(encoding="utf-8") == before
    '''
    s=s.replace(a,b); p.write_text(s)
    EOF
    cat >> tests/test_factory_loop.py <<'EOF'


    FINDING_LINE = "- FINDING: The spec's R2 assumes one draft per user; the code allows many.\n"


    def test_an_open_finding_stops_nothing(tmp_path, capsys) -> None:
        """378 R7: an open finding is never `pending` or `assumed`, never a reason, and the loop goes
        on past it: a build with one reads `review`, its reviewed round `approve`."""
        root = _change(tmp_path)
        _build_report(root, 1, FINDING_LINE)
        _run(capsys, factory.cmd_decisions, root, "008")
        out = _verdicts(root, capsys)
        assert (out["next"], out["pending"], out["assumed"]) == ("review", [], []), out
        _round(root, 1)
        out = _verdicts(root, capsys)
        assert (out["next"], out["problems"]) == ("approve", []), out


    def test_verdicts_lists_open_findings_beside_any_step(tmp_path, capsys) -> None:
        """378 R8: `findings` lists each open finding as `{"id", "source", "text"}`, at a `review`, at
        a `decide` and at a `stop`; a ticked one is gone from it."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _build_report(root, 1, FINDING_LINE)
        _run(capsys, factory.cmd_decisions, root, "008")
        want = [{"id": "D1", "source": "builder round 1", "text": FINDING_LINE[11:].strip()}]
        out = _verdicts(root, capsys)
        assert (out["next"], out["findings"]) == ("review", want), out
        _review(root, 1, "code", "VERDICT: PASS")
        review = folder / "reviews" / "round-1" / "code.md"
        review.write_text(review.read_text() + "- DECISION: [blocking] Keep drafts forever?\n")
        _run(capsys, factory.cmd_decisions, root, "008")
        out = _verdicts(root, capsys)
        assert (out["next"], out["findings"]) == ("decide", want), out
        _git(root, "commit", "-q", "--allow-empty", "-m", "an agent committed")
        out = _verdicts(root, capsys, head="0000000")
        assert (out["next"], out["findings"]) == ("stop", want), out
        ledger = folder / "decisions.md"
        ledger.write_text(ledger.read_text().replace("- [ ] D1", "- [x] D1"), encoding="utf-8")
        assert _verdicts(root, capsys)["findings"] == []
    EOF
    grep -n "^def _verdicts" -A6 tests/factory_helpers.py
Exit: 0
Output:
    202:def _verdicts(root, capsys, head=None) -> dict:
    203-    return _run(capsys, factory.cmd_verdicts, root, "008", head)[1]
    204-
    205-
    206-# ---------------------------------------------------------------- the stop record (085)
    207-
    208-

### Call 61

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_decisions.py::test_findings_are_filed_once_in_every_shape tests/test_factory_decisions.py::test_tell_ticks_an_open_finding_and_refuses_any_other_line tests/test_factory_decisions.py::test_ask_lists_open_findings tests/test_autopilot.py::test_autopilot_never_answers_a_finding tests/test_factory_loop.py::test_an_open_finding_stops_nothing tests/test_factory_loop.py::test_verdicts_lists_open_findings_beside_any_step 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'decisions': [{'id': 'D1', 'source': 'builder round 1', 'kind': 'default', 'text': 'Page at 50? Going ahead with 50.', ...}], 'added': ['D1'], 'pending': [], ...}
    E       assert (0 == 0 and ['D1'] == ['D1', 'D2', ...5', 'D6', ...]
    E
    E         Right contains 6 more items, first extra item: 'D2'
    E         Use -v to get more diff)
    E       AssertionError: {'change': '008-reopen-drafts', 'to': 'D2', 'refusals': ["D2 isn't an open finding in decisions.md: tell answers a finding or directs"]}
    E       assert (1 == 0)
    E       AssertionError: {'change': '008-reopen-drafts', 'decision': 'ESCALATE', 'items': [], 'gate': None, ...}
    E       assert (0 == 0 and [] == [{'id': 'D1',...d-1.md', ...}]
    E
    E         Right contains one more item: {'id': 'D1', 'kind': 'finding', 'source': 'builder round 1', 'reply': 'build/round-1.md', ...}
    E         Use -v to get more diff)
    E       AssertionError: {'change': '008-reopen-drafts', 'refusals': ["D1 isn't open in decisions.md"]}
    E       assert (1 == 1 and 'person' in "D1 isn't open in decisions.md")
    E       KeyError: 'findings'
    FAILED tests/test_factory_decisions.py::test_findings_are_filed_once_in_every_shape
    FAILED tests/test_factory_decisions.py::test_tell_ticks_an_open_finding_and_refuses_any_other_line
    FAILED tests/test_factory_decisions.py::test_ask_lists_open_findings - Assert...
    FAILED tests/test_autopilot.py::test_autopilot_never_answers_a_finding - Asse...
    FAILED tests/test_factory_loop.py::test_verdicts_lists_open_findings_beside_any_step

### Call 62

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); s=p.read_text()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep('''# (`escalation_reasons()`), filed by `decisions`, never raised by an agent.
    LEDGER_RE = re.compile(r"^- \\[( |x)\\] (D\\d+) \\(([^,)]+), (blocking|default|look)\\): (.+?)\\s*$")
    ''','''# (`escalation_reasons()`), filed by `decisions`, never raised by an agent. A fourth, `finding`,
    # is what an agent tells the person at once and asks nothing of them (378 R6, R7): never pending,
    # assumed or a reason, so it stops nothing; open until the person ticks it.
    LEDGER_RE = re.compile(
        r"^- \\[( |x)\\] (D\\d+) \\(([^,)]+), (blocking|default|look|finding)\\): (.+?)\\s*$"
    )
    # A finding in an agent's reply, read where `- DECISION:` lines are (`raised_findings()`).
    FINDING_RE = re.compile(r"^\\s*- FINDING:\\s*(.+?)\\s*$")
    ''')
    # raised_decisions -> shared sources
    rep('''    found = []

        def rounds(base: Path, pattern: str) -> list[Path]:
            hits = [p for p in base.glob(pattern) if p.stem.split("-")[-1].isdigit()]
            return sorted(hits, key=lambda p: int(p.stem.split("-")[-1]))

        sources = [(p, f"builder round {p.stem[6:]}") for p in rounds(folder / "build", "round-*.md")]
        for path in rounds(folder / "reviews", "round-*"):
            sources += [(f, f"{f.stem} round {path.name[6:]}") for f in sorted(path.glob("*.md"))]
        for path, source in sources:
            lines = path.read_text(encoding="utf-8").splitlines()
    ''','''    found = []
        for path, source in _reply_sources(folder):
            lines = path.read_text(encoding="utf-8").splitlines()
    ''')
    rep('''def unwrapped(line: str) -> str:
    ''','''def _reply_sources(folder: Path) -> list[tuple[Path, str]]:
        """The replies an agent's raised lines are read from, oldest first, each with its source: the
        builder's reports, `build/round-<N>.md`, then each round's `reviews/round-<N>/*.md`."""

        def rounds(base: Path, pattern: str) -> list[Path]:
            hits = [p for p in base.glob(pattern) if p.stem.split("-")[-1].isdigit()]
            return sorted(hits, key=lambda p: int(p.stem.split("-")[-1]))

        sources = [(p, f"builder round {p.stem[6:]}") for p in rounds(folder / "build", "round-*.md")]
        for path in rounds(folder / "reviews", "round-*"):
            sources += [(f, f"{f.stem} round {path.name[6:]}") for f in sorted(path.glob("*.md"))]
        return sources


    def raised_findings(folder: Path) -> list[tuple[str, str]]:
        """Every `- FINDING:` line an agent's reply holds (378 R6), from the replies
        `raised_decisions()` reads, oldest first, as (source, text): a line in one pair of backticks
        read unwrapped (`unwrapped()`), its text with the lines it continues in folded in
        (`question_lines()`), up to the next raised line."""
        found = []
        for path, source in _reply_sources(folder):
            lines = [unwrapped(x) for x in path.read_text(encoding="utf-8").splitlines()]
            for i, line in enumerate(lines):
                m = FINDING_RE.match(line)
                if not m:
                    continue
                rest = lines[i + 1 :]
                stop = next(
                    (j for j, x in enumerate(rest) if FINDING_RE.match(x) or RAISED_RE.match(x)),
                    len(rest),
                )
                more, _ = question_lines(line, rest[:stop])
                found.append((source, " ".join([m.group(1), *more])))
        return found


    def unwrapped(line: str) -> str:
    ''')
    # read_ledger version: not for findings
    rep('''            version = answer_version(answer.strip())[1] if person and not look else None
    ''','''            asks = m.group(4) in ("blocking", "default")
                version = answer_version(answer.strip())[1] if person and asks else None
    ''')
    # settle refusal
    rep('''    if entry["kind"] == "look":
            return f"{target} is the person's to acknowledge"
        if entry["kind"] != "default":
            return f"{target} is blocking: only the person answers it"
    ''','''    if entry["kind"] in ("look", "finding"):
            return f"{target} is the person's to acknowledge"
        if entry["kind"] != "default":
            return f"{target} is blocking: only the person answers it"
    ''')
    # cmd_decisions by_text / by_alts
    rep('''    by_text = {d["text"]: d for d in ledger if d["kind"] != "look"}
    ''','''    asks = ("blocking", "default")
        by_text = {d["text"]: d for d in ledger if d["kind"] in asks}
    ''')
    rep('''               for d in ledger if d["kind"] != "look" and len(d["options"]) >= 2}  # fmt: skip
    ''','''               for d in ledger if d["kind"] in asks and len(d["options"]) >= 2}  # fmt: skip
    ''')
    rep('''    settles, escalated, confirms = approver_weighing(folder)
        # A CONFIRM marks nothing''','''    # Each finding once, by its text, after the decisions (378 R6): never a re-raise, since a
        # finding the person has seen is in the ledger by that text already.
        found = {d["text"] for d in ledger if d["kind"] == "finding"}
        for source, text in raised_findings(folder):
            if text in found:
                continue
            found.add(text)
            added.append(f"D{len(ledger) + 1}")
            ledger.append(
                {"id": added[-1], "source": source, "kind": "finding", "text": text}
                | {"decided": False, "open": True, "answer": None, "current": True}
                | {"superseded_by": None, "settled": None, "options": [], "why": None}
            )
            new_lines.append(f"- [ ] {added[-1]} ({source}, finding): {text}\\n")
        settles, escalated, confirms = approver_weighing(folder)
        # A CONFIRM marks nothing''')
    # autopilot_answer
    rep('''    if entry["kind"] == "look":
            return LOOK_SEEN, None
        if not entry["options"]:''','''    if entry["kind"] == "look":
            return LOOK_SEEN, None
        if entry["kind"] == "finding":
            return None, AUTOPILOT_FINDINGS
        if not entry["options"]:''')
    rep('''AUTOPILOT_MOVES = "moving a requirement to Verification is the person's"
    ''','''AUTOPILOT_MOVES = "moving a requirement to Verification is the person's"

    AUTOPILOT_FINDINGS = "a finding is the person's to read: autopilot never answers one"
    ''')
    # cmd_ask: finding answered reads like a look
    rep('''            by_id[i]["kind"] != "look" and words[i] != KEPT_ANSWER for i in ids''',
    '''            by_id[i]["kind"] in ("blocking", "default") and words[i] != KEPT_ANSWER for i in ids''')
    rep('''        | {"reply": "decision.md" if d["kind"] == "look" else reply_path(d["source"])}''',
    '''        | {"reply": "decision.md" if d["kind"] == "look" else reply_path(d["source"])}''')
    p.write_text(s)
    EOF
    grep -n "kind\"\] != \"look\"" plugins/factory/scripts/*.py
Exit: 75
Output:
    378-mid-run-findings: the machine's slots stayed short for 301s, so the command didn't run

### Call 63

Command:
    grep -c "FINDING_RE" plugins/factory/scripts/factory.py
Exit: 75
Output:
    378-mid-run-findings: the machine's slots stayed short for 301s, so the command didn't run

### Call 64

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_decisions.py::test_findings_are_filed_once_in_every_shape tests/test_factory_decisions.py::test_tell_ticks_an_open_finding_and_refuses_any_other_line tests/test_factory_decisions.py::test_ask_lists_open_findings tests/test_autopilot.py::test_autopilot_never_answers_a_finding tests/test_factory_loop.py::test_an_open_finding_stops_nothing tests/test_factory_loop.py::test_verdicts_lists_open_findings_beside_any_step 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -20
Exit: 0
Output:
    6 passed in 2.43s

### Call 65

Command:
    grep -n "^from\|^import\|factory_records\b =\|^records\|^sdlc =" tests/test_board.py | head; grep -n "def test.*needs_of\|needs_of({" tests/test_sdlc.py | head -5
Exit: 0
Output:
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
    2910:def test_needs_of_reads_nothing() -> None:
    3354:def test_needs_of_an_escalation_by_its_reasons(fields, needs) -> None:

### Call 66

Command:
    sed -n 18,60p tests/test_board.py | grep -n "sdlc\|records\|def "; sed -n 3320,3370p tests/test_sdlc.py
Exit: 0
Output:
            ({"ledger_lines": 1}, []),
        ],
        ids=["ledger", "reconsider", "look", "seen", "gate", "gate-green", "gate-stale", "gate-red",
             "all", "unfiled", "old-decision", "ticked"],
    )  # fmt: skip
    def test_needs_of_an_escalation_by_its_reasons(fields, needs) -> None:
        """145 R9: an ESCALATE at `test` needs what its ledger and its reasons still hold, a gate
        reason cleared only by a current green hand gate; one that needs nothing is answered."""
        rec = _rec(stage="test", decision="ESCALATE") | fields
        assert sdlc.needs_of(rec) == needs
        assert sdlc.answered(rec) == (needs == [])
        step = sdlc.decide_step(rec | {"id": "008", "needs": needs})
        assert (step is not None) == any(
            n.startswith(("decide ", "confirm ", "acknowledge ")) for n in needs
        )


    # ---------------------------------------------------------------- opened (162)

    OPENED_RE = r"^opened: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}Z)$"

### Call 67

Command:
    grep -n "^def _rec\|^def _d\b\|^def _d(" -A8 tests/test_sdlc.py | head -24; grep -n "def test.*open_ledger\|card_reading(\|\.reading(" tests/test_board.py | head -5
Exit: 0
Output:
    2896-    """A record as `needs_of()` reads it: an open change with nothing to say, then `fields`."""
    2897-    rec = {
    2898-        "stage": "build", "tier": 2, "problems": [], "stopped": None, "decision": None,
    2899-        "reconsider": False, "pending": [], "assumed": [], "ledger_lines": 0,
    2900-        "spec_filled": False,
    2901-    }  # fmt: skip
    2902-    return rec | fields
    2903-
    --
    2905:def _d(*ids: str) -> list[dict]:
    2906-    return [{"id": i, "by": "code round 1", "text": "which?"} for i in ids]
    2907-
    2908-
    2909-@pytest.mark.portable
    2910-def test_needs_of_reads_nothing() -> None:
    2911-    """R1: the rules are a pure function of the record, so the board and status can't disagree."""
    2912-    reads = []
    2913-
    538:    found = sdlc.factory_records.card_reading(folder, problems)
    3155:    sdlc.factory_records.card_reading(folder, problems)

### Call 68

Command:
    grep -n "open_ledger\|factory_records\." tests/test_board.py | head -8
Exit: 0
Output:
    344:    mine, theirs = sdlc.factory_records.cost(folder), factory.run_cost(folder)
    411:    assert card["stopped"] == sdlc.factory_records.read_stop(folder), "the reading status shows"
    431:        assert sdlc.factory_records.read_stop(tmp_path) == {
    498:        sdlc.factory_records.VERIFIED == factory.VERIFIED
    499:        and sdlc.factory_records.COSTS == factory.COSTS
    501:    assert sdlc.factory_records.RECONSIDER == factory.RECONSIDER
    502:    assert sdlc.factory_records.STOPPED == factory.STOPPED
    503:    assert sdlc.factory_records.SETTLED == factory.SETTLED

### Call 69

Command:
    cat >> tests/test_board.py <<'EOF'


    @pytest.mark.portable
    def test_a_finding_is_neither_pending_nor_assumed_in_any_reader(tmp_path) -> None:
        """378 R7, R9: an open finding is never `pending`, `assumed` or a ledger line in `reading()` or
        `card_reading()`, both of which give it in `findings`; `open_ledger()`, as ship reads the
        ledger, lists it nowhere and calls it no problem. A ticked finding is in none of them."""
        folder = tmp_path / "008-reopen-drafts"
        folder.mkdir()
        (folder / "decisions.md").write_text(
            "# Decisions\n\n"
            "- [ ] D1 (builder round 1, finding): The scope is wrong.\n"
            "- [x] D2 (code round 1, finding): R4 names no table. → decided: seen\n",
            encoding="utf-8",
        )
        records = sdlc.factory_records
        want = [{"id": "D1", "by": "builder round 1", "text": "The scope is wrong."}]
        problems: list[str] = []
        for found in (records.reading(folder), records.card_reading(folder, problems)):
            assert (found["pending"], found["assumed"], found["ledger_lines"]) == ([], [], 0), found
            assert found["findings"] == want, found
        assert problems == [] and records.reading(folder)["problems"] == []
        assert records.open_ledger(folder) == {"assumed": [], "blocking": [], "problems": []}
    EOF
    cat >> tests/test_sdlc.py <<'EOF'


    FINDINGS = [{"id": "D6", "by": "builder round 1", "text": "The scope is wrong."}]


    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("fields", "needs"),
        [
            ({"stage": "build"}, ["read finding D6"]),
            ({"stage": "build", "stopped": {"way": "rerun"}},
             ["stopped: rerun /sdlc-factory:build NNN", "read finding D6"]),
            ({"stage": "build", "pending": _d("D2")}, ["decide D2", "read finding D6"]),
            ({"stage": "test", "decision": "READY"}, ["read finding D6"]),
            ({"stage": "test", "decision": "ESCALATE", "ledger_lines": 1}, ["read finding D6"]),
            ({"stage": "shipped"}, []),
        ],
        ids=["build", "stopped", "pending", "ready", "escalate", "shipped"],
    )  # fmt: skip
    def test_an_open_finding_is_a_need_at_build_and_test(fields, needs) -> None:
        """378 R9: each open finding is `read finding D<n>` at `build`, stopped or not, and at `test`,
        READY or ESCALATE, so the card is in Needs you, the escalation isn't answered, and status
        names `/sdlc-factory:decide` at `test`; past `test` it is no need."""
        rec = _rec(findings=FINDINGS, mode="factory") | fields
        got = sdlc.needs_of(rec)
        assert [n for n in got if not n.startswith("stopped")] == [
            n for n in needs if not n.startswith("stopped")
        ], got
        assert ("read finding D6" in got) == (fields["stage"] != "shipped")
        if got:
            assert sdlc.column(rec | {"needs": got}) == "needs-you"
        assert not sdlc.answered(rec)
        step = sdlc.decide_step(rec | {"id": "008", "needs": got})
        assert (step is not None) == (fields["stage"] == "test"), step
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_board.py::test_a_finding_is_neither_pending_nor_assumed_in_any_reader tests/test_sdlc.py::test_an_open_finding_is_a_need_at_build_and_test 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -20
Exit: 0
Output:
    E           KeyError: 'findings'
    E       AssertionError: []
    E       assert [] == ['read finding D6']
    E
    E         Right contains one more item: 'read finding D6'
    E         Use -v to get more diff
    E       AssertionError: ['stopped: fix its cause and rerun']
    E       assert [] == ['read finding D6']
    E
    E         Right contains one more item: 'read finding D6'
    E         Use -v to get more diff
    E       AssertionError: ['decide D2']
    E       assert ['decide D2'] == ['decide D2',...d finding D6']
    E
    E         Right contains one more item: 'read finding D6'
    E         Use -v to get more diff
    E       AssertionError: []
    E       assert [] == ['read finding D6']
    E
    E         Right contains one more item: 'read finding D6'

### Call 70

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_sdlc.py"); s=p.read_text()
    a='''         ["stopped: rerun /sdlc-factory:build NNN", "read finding D6"]),'''
    b='''         ["stopped: fix its cause and rerun", "read finding D6"]),'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    assert [n for n in got if not n.startswith("stopped")] == [
            n for n in needs if not n.startswith("stopped")
        ], got
    '''
    b='''    assert got == needs, got
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    p.write_text(s)

    p=Path("scripts/factory_records.py"); s=p.read_text()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep('''LEDGER_RE = re.compile(r"^- \\[( |x)\\] (D\\d+) \\(([^,)]+), (blocking|default|look)\\): (.+?)\\s*$")''',
    '''LEDGER_RE = re.compile(
        r"^- \\[( |x)\\] (D\\d+) \\(([^,)]+), (blocking|default|look|finding)\\): (.+?)\\s*$"
    )''')
    # reading()
    rep('''    found = {"decision": None, "reconsider": False, "pending": [], "assumed": [],
                 "ledger_lines": 0, "problems": [], "reasons": [], "looks": [],
                 "specifying": False}  # fmt: skip''','''    found = {"decision": None, "reconsider": False, "pending": [], "assumed": [],
                 "ledger_lines": 0, "problems": [], "reasons": [], "looks": [],
                 "specifying": False, "findings": []}  # fmt: skip''')
    rep('''            continue
            found["ledger_lines"] += SETTLED not in line
            if m.group(1) == " ":''','''            continue
            if m.group(4) == "finding":
                # What an agent told the person (378 R7): no decision, never pending or assumed.
                if m.group(1) == " ":
                    found["findings"].append({"id": m.group(2), "by": m.group(3), "text": m.group(5)})
                continue
            found["ledger_lines"] += SETTLED not in line
            if m.group(1) == " ":''')
    rep('''    `looks` the current look lines still open, and `specifying`, whether its spec is under way
        (`specifying()`).''','''    `looks` the current look lines still open, `findings` the open finding lines (378 R9), never
        pending, assumed or a decision line, and `specifying`, whether its spec is under way
        (`specifying()`).''')
    # open_ledger
    rep('''        if not m or m.group(1) != " " or m.group(4) == "look":
                continue''','''        if not m or m.group(1) != " " or m.group(4) in ("look", "finding"):
                continue''')
    rep('''    one), or a file that won't read. A look line is never listed, open or not, nor is any ticked''','''    one), or a file that won't read. A look or finding line is never listed, open or not, nor is any ticked''')
    # card_reading
    rep('''        # A look line is the approver's reason, read with the decision (`reading()`).
            if m and m.group(4) == "look":
                continue''','''        # A look line is the approver's reason, read with the decision (`reading()`); a finding
            # asks nothing (378 R7), and `reading()` gives it.
            if m and m.group(4) in ("look", "finding"):
                continue''')
    rep('''        "accept": accept_verdict(folder), "specifying": read["specifying"],
        }  # fmt: skip''','''        "accept": accept_verdict(folder), "specifying": read["specifying"],
            "findings": read["findings"],
        }  # fmt: skip''')
    p.write_text(s)
    EOF
    grep -n "for e in filter(None, map(LEDGER_RE.match, (show(LEDGER_FILE)" -A6 scripts/factory_records.py
Exit: 0
Output:
    1010:    for e in filter(None, map(LEDGER_RE.match, (show(LEDGER_FILE) or "").splitlines())):
    1011-        by_id[e.group(2)] = e
    1012-        kind, text = e.group(4), e.group(5)
    1013-        answer = text.split(DECIDED, 1)[1].strip() if DECIDED in text else ""
    1014-        if DECIDED_AUTOPILOT in text and e.group(1) == "x":
    1015-            # Autopilot's call, never the person's answer nor an override (216 R23).
    1016-            {"default": defaults, "blocking": blocking}.get(kind, looks)["autopilot"] += 1

### Call 71

Command:
    sed -n 1016,1050p scripts/factory_records.py
Exit: 0
Output:
                blocking["open" if e.group(1) == " " else "answered"] += 1
            else:
                mark = "open" if e.group(1) == " " else "seen" if answer == LOOK_SEEN else "checked"
                looks[mark] += 1
        mends = {"build": 0, "landing": 0}
        said = {}
        for line in (show(MEND_CAUSES.as_posix()) or "").splitlines():
            head, _, names = line.rpartition(" ")
            said[head] = names.split(",")
        causes: dict[str, int] = {}
        roles: dict[str, int] = {}
        for line in (show(MENDED.as_posix()) or "").splitlines():
            if re.fullmatch(r"\S+ \d+", line):
                mends["build"] += 1
            elif re.fullmatch(r"\S+ land-\d+", line):
                mends["landing"] += 1
            else:
                continue
            role = line.split(" ", 1)[0]
            role = RENAMED.get(role, role)

### Call 72

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_board.py::test_a_finding_is_neither_pending_nor_assumed_in_any_reader tests/test_sdlc.py::test_an_open_finding_is_a_need_at_build_and_test tests/test_sdlc.py -k "needs_of or finding" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -20
Exit: 0
Output:
    20 passed, 314 deselected in 0.58s

### Call 73

Command:
    grep -n "def test.*move" tests/*.py | head; 
Exit: 0
Output:
    tests/test_base_ci.py:376:def test_the_cache_is_moved_into_place_whole(tmp_path, gh, monkeypatch) -> None:
    tests/test_autopilot.py:1496:def test_autopilot_never_moves_a_requirement(tmp_path, capsys, monkeypatch) -> None:
    tests/test_autopilot.py:1837:def test_take_markers_moves_both_markers_out_of_the_env(monkeypatch, given) -> None:
    tests/test_adoption.py:136:def test_a_repo_moved_off_the_old_folder_numbers_on_from_its_history(tmp_path: Path) -> None:
    tests/test_archive.py:231:def test_close_fills_the_changes_own_issue_then_removes_the_folder(tmp_path, gh, capsys) -> None:
    tests/test_archive.py:923:def test_a_change_already_mirrored_is_only_removed(tmp_path, gh, capsys) -> None:
    tests/test_archive.py:1282:def test_target_none_still_removes_the_folder(tmp_path, gh, capsys) -> None:
    tests/test_board.py:217:def test_a_change_built_by_hand_moves_on_as_its_branch_and_review_do(repo) -> None:
    tests/test_board.py:257:def test_a_green_gate_moves_a_hand_built_card_to_ready_until_an_edit(repo, capsys, stage) -> None:
    tests/test_board.py:3661:def test_a_parked_card_sits_at_the_gate_and_moves_to_needs_you_past_its_deadline(repo) -> None:

### Call 74

Command:
    grep -rn "cmd_move" tests/*.py | head -5; sed -n 1496,1530p tests/test_autopilot.py
Exit: 0
Output:
        assert mine["place"] == "held" and factory.AUTOPILOT_MOVES in mine["why"], mine
        assert "- [ ] D1" in (folder / "decisions.md").read_text(encoding="utf-8")
        assert not steps.ran("move") and not [a for _, a in steps.log if "move" in a]
        root2, steps2 = _one_change(tmp_path / "two", capsys, monkeypatch, ["build", "move"])
        _loop(root2, capsys)
        held = _only(root2)[1]
        assert held["place"] == "held" and factory.AUTOPILOT_MOVES in held["why"], held
        assert not steps2.ran("move")


    HOLDS = {
        "guards": ('[autopilot]\nenabled = true\nguards = ["src/**"]\n', "touches guarded paths"),
        "contract": (ENABLED, "CONTRACT: the one WAIT"),
        "relax": (ENABLED, "RELAX: narrow allowed-tools"),
        "reconsider": (ENABLED, "reconsider the approach"),
        "gate reason": (ENABLED, "escalated on the gate"),
        "stop": (ENABLED, "verdicts stopped"),
        "checks": (ENABLED, "isn't read-only"),
        "excluded": (ENABLED, "land-check excludes it"),
        "cases": (ENABLED, "skills' cases are in its scope"),

### Call 75

Command:
    grep -n '"move"\|AUTOPILOT_MOVES' plugins/factory/scripts/autopilot.py; sed -n 1690,1730p tests/test_factory_loop.py
Exit: 0
Output:
    @pytest.mark.portable
    @pytest.mark.parametrize(
        "ledger, moves",
        [
            (MOVE_LINE, ["D1"]),
            (MOVE_LINE.replace("move R2 to Verification", "Move r2 TO verification, please"), ["D1"]),
            (f"- [ ] D1 (builder round 1, blocking): {MOVE_Q}\n", []),
            (MOVE_LINE.replace("blocking", "default"), []),
            (MOVE_LINE.replace("→ decided:", "→ decided by autopilot:"), []),
            (MOVE_LINE.replace("→ decided:", "→ superseded by D2 → decided:"), []),
            (MOVE_LINE.replace("move R2 to Verification", "keep R2"), []),
            (MOVE_LINE.replace("move R2 to Verification", "move R2 to the plan"), []),
        ],
        ids=["person", "any-case", "open", "default", "autopilot", "superseded", "keep", "other"],
    )
    def test_only_the_persons_answer_moves_a_requirement(tmp_path, ledger, moves) -> None:
        """241 R8: a blocking line ticked with the person's `move R<n> to Verification` answer, and
        nothing else: never autopilot's, an open line, a default or a superseded one."""
        root = _move_run(tmp_path, ledger)
        found = factory.move_answers(factory.read_ledger(root / ".sdlc" / "work" / NAME))

### Call 76

Command:
    sed -n 1650,1690p tests/test_factory_loop.py; sed -n 1730,1800p tests/test_factory_loop.py; sed -n 750,770p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
            # A host resource is held (222 R15): no command runs; the loop waits out the retry.
            return {**out, "parked": reading.get("parked") or {}}
        if nxt == "stop" and reading.get("way") == "mend":
            out["results"] += run_all(
                main, commands("mend", num=num, roles=reading.get("mend")), tree, together=True
            )
            return out
        if nxt in ("stop", "upgrade", "spec", "move"):
            why = {"upgrade": factory.AUTOPILOT_UPGRADES, "move": factory.AUTOPILOT_MOVES,
                   "spec": "an upgraded change's spec is the person's"}.get(nxt)  # fmt: skip
            return {
                **out,
                "hold": why or "verdicts stopped: " + "; ".join(reading.get("problems") or []),
            }
        if nxt == "decide":
            return {**out, **answer_calls(main, name, tree, num, reading.get("pending") or [], True)}
        if nxt in ("handback", "done"):
            return {**out, **finish(main, name, mine, tree, num)}
        if nxt == "review":
            argvs = commands("review", num=num, roles=reading.get("missing"))

### Call 77

Command:
    grep -n "^PAUSES" -B4 -A3 plugins/factory/scripts/factory.py; cat >> tests/test_factory_loop.py <<'EOF'


    # ---------------------------------------------------------------- a requirement added (378)

    AMEND_Q = "R1 doesn't cover the archive page the person asked for. Add a requirement?"
    AMEND_WORDS = "The archive page lists drafts older than 30 days, and `test_archive` fails without."
    AMEND_LINE = (
        f"- [x] D1 (builder round 1, blocking): {AMEND_Q} → decided: add a requirement: {AMEND_WORDS}\n"
    )
    AMENDED_SPEC = MOVE_SPEC.replace(
        "`test_old_drafts` fails if one stays.\n\n## Design",
        f"`test_old_drafts` fails if one stays.\nR4. {AMEND_WORDS} (added by D1)\n\n## Design",
    )


    def _amend_run(tmp_path: Path, ledger: str | None = AMEND_LINE, spec: str = MOVE_SPEC) -> Path:
        """A Tier 2 run whose builder asked to add a requirement in round 1, with the answer."""
        root = _move_run(tmp_path, None, spec)
        if ledger is not None:
            (root / ".sdlc" / "work" / NAME / "decisions.md").write_text(
                f"# Decisions\n\n{ledger}", encoding="utf-8", newline="\n"
            )
        return root


    def _amend(root, capsys) -> tuple[int, dict]:
        return _run(capsys, factory.cmd_amend, root, "008")


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "ledger, amends",
        [
            (AMEND_LINE, ["D1"]),
            (AMEND_LINE.replace("add a requirement:", "Add A Requirement:"), ["D1"]),
            (AMEND_LINE.replace(" → decided:", " → decided:").replace(
                AMEND_WORDS, AMEND_WORDS + " @ fig-v2"), ["D1"]),
            (f"- [ ] D1 (builder round 1, blocking): {AMEND_Q}\n", []),
            (AMEND_LINE.replace("blocking", "default"), []),
            (AMEND_LINE.replace("→ decided:", "→ decided by autopilot:"), []),
            (AMEND_LINE.replace("→ decided:", "→ superseded by D2 → decided:"), []),
            (AMEND_LINE.replace("add a requirement:", "keep the scope:"), []),
            (AMEND_LINE.replace(f"add a requirement: {AMEND_WORDS}", "add a requirement:  "), []),
        ],
        ids=["person", "any-case", "version", "open", "default", "autopilot", "superseded",
             "other", "no-words"],
    )  # fmt: skip
    def test_only_the_persons_answer_amends_the_spec(tmp_path, ledger, amends) -> None:
        """378 R11: a blocking line ticked with the person's `add a requirement: <words>` answer, read
        before any ` @ <version>`, and nothing else: never autopilot's, an open line, a default, a
        superseded one or an answer with no words."""
        root = _amend_run(tmp_path, ledger)
        found = factory.amend_answers(factory.read_ledger(root / ".sdlc" / "work" / NAME))
        assert [d["id"] for d in found] == amends, found


    @pytest.mark.portable
    def test_a_decided_amendment_names_the_amend_step(tmp_path, capsys) -> None:
        """378 R11: a decided amendment the spec doesn't hold yet names `amend` before any gate or
        review, with the decision and the words; a move answered beside it goes first; once added,
        the run goes on. A spec with no requirement items is a stop; a Tier 1 never amends."""
        root = _amend_run(tmp_path)
        out = _verdicts(root, capsys)
        assert (out["next"], out["amending"]) == ("amend", {"decision": "D1", "words": AMEND_WORDS})
        assert "amend" in factory.STEPS and "amend" in factory.PAUSES
        spec = root / ".sdlc" / "work" / NAME / "spec.md"
        spec.write_text(AMENDED_SPEC, encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["amending"]) == ("review", None), out
        root = _amend_run(tmp_path / "both", AMEND_LINE + MOVE_LINE.replace("D1", "D2"))
        assert _verdicts(root, capsys)["next"] == "move"
        root = _amend_run(tmp_path / "bare", spec=MOVE_SPEC.split("R1. ")[0] + "## Design\n\nA.\n")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"]) == ("stop", "rerun"), out
        problem = next(p for p in out["problems"] if "D1" in p)
        assert "no requirement" in problem and "edit spec.md by hand" in problem, problem
        root = _amend_run(tmp_path / "tier1")
        intent = root / ".sdlc" / "work" / NAME / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace("tier: 2", "tier: 1"), "utf-8")
        assert _verdicts(root, capsys)["next"] == "review"


    @pytest.mark.portable
    def test_amend_adds_one_numbered_requirement_and_nothing_else(tmp_path, capsys) -> None:
        """378 R12: one line after the last item, its list marker, the next number and `(added by
        D<n>)`; every other byte kept. A last item with sub-bullets keeps them; a list-marked item's
        marker is the new one's."""
        root = _amend_run(tmp_path)
        spec = root / ".sdlc" / "work" / NAME / "spec.md"
        code, out = _amend(root, capsys)
        assert code == 0 and out["refusals"] == [], out
        assert (out["decision"], out["requirement"]) == ("D1", "R4"), out
        assert spec.read_bytes() == AMENDED_SPEC.encode("utf-8")
        assert _verdicts(root, capsys)["next"] == "review"
        bullets = MOVE_SPEC.replace(
            "fails if one stays.\n\n", "fails if one stays:\n- `test_old_drafts`\n- a dated draft\n\n"
        ).replace("R2. The drafts", "- **R2.** The drafts").replace("R3. A draft", "- **R3.** A draft")
        root = _amend_run(tmp_path / "bullets", spec=bullets)
        assert _amend(root, capsys)[0] == 0
        text = (root / ".sdlc" / "work" / NAME / "spec.md").read_text(encoding="utf-8")
        assert text == bullets.replace(
            "- a dated draft\n\n", f"- a dated draft\n- **R4.** {AMEND_WORDS} (added by D1)\n\n"
        ), text


    @pytest.mark.portable
    def test_amend_rerun_adds_nothing(tmp_path, capsys) -> None:
        """378 R12: a second `amend` finds the `(added by D1)` item: refused, writing nothing."""
        root = _amend_run(tmp_path)
        spec = root / ".sdlc" / "work" / NAME / "spec.md"
        assert _amend(root, capsys)[0] == 0
        code, out = _amend(root, capsys)
        assert code == 1 and "not 'amend'" in out["refusals"][0], out
        assert spec.read_bytes() == AMENDED_SPEC.encode("utf-8")


    @pytest.mark.portable
    def test_amend_refuses_autopilots_line_and_tier_1(tmp_path, capsys) -> None:
        """378 R12: refused, writing nothing, for a line autopilot decided (saying so) and for a
        Tier 1 change."""
        root = _amend_run(tmp_path, AMEND_LINE.replace("→ decided:", "→ decided by autopilot:"))
        spec = root / ".sdlc" / "work" / NAME / "spec.md"
        code, out = _amend(root, capsys)
        assert code == 1 and "autopilot" in out["refusals"][0], out
        assert spec.read_bytes() == MOVE_SPEC.encode("utf-8")
        root = _amend_run(tmp_path / "tier1")
        intent = root / ".sdlc" / "work" / NAME / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace("tier: 2", "tier: 1"), "utf-8")
        code, out = _amend(root, capsys)
        assert code == 1 and "Tier 2" in out["refusals"][0], out
    EOF
Exit: 0
Output:
    6993-    "land-reask": "mend",
    6994-}  # fmt: skip
    6995-# The steps that pause a run for the person, each recorded with `AFTER:`, the step it paused at: a
    6996-# decision to answer, and an upgrade with the spec it owes. The board keeps a copy, pinned.
    6997:PAUSES = ("decide", "move", "upgrade", "spec")
    6998-# What moves a stopped run on, by its way: the record's `NEXT:` line, the command and a few words,
    6999-# so it reads in two lines of a card at phone width (the board's `next:`, `status`'s `→` line).
    7000-WAYS = {

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_factory_loop.py"); s=p.read_text()
    a='''        (AMEND_LINE.replace(" → decided:", " → decided:").replace(
                AMEND_WORDS, AMEND_WORDS + " @ fig-v2"), ["D1"]),'''
    b='''        (AMEND_LINE.replace(AMEND_WORDS, AMEND_WORDS + " @ fig-v2"), ["D1"]),'''
    assert s.count(a)==1; s=s.replace(a,b); p.write_text(s)
    EOF
    grep -n "PAUSES" scripts/factory_records.py tests/*.py | head
Exit: 0
Output:
    scripts/factory_records.py:183:PAUSES = ("decide", "move", "upgrade", "spec")
    tests/test_board.py:860:    assert sdlc.factory_records.PAUSES == factory.PAUSES
    tests/test_factory_loop.py:1741:    assert "move" in factory.STEPS and "move" in factory.PAUSES
    tests/test_factory_loop.py:2513:    assert "amend" in factory.STEPS and "amend" in factory.PAUSES
    tests/test_modules.py:1350:    "LAND_STEPS", "AGENT_TIMEOUT", "RECONSIDER", "VERIFIED", "COSTS", "LAND_TIMES", "PAUSES",

### Call 79

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); s=p.read_text()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep('''MOVE_ANSWER_RE = re.compile(r"^move (R\\d+) to verification\\b", re.I)
    ''','''MOVE_ANSWER_RE = re.compile(r"^move (R\\d+) to verification\\b", re.I)
    # A requirement added to a Tier 2 spec (378 R11), on the person's answer to a blocking decision,
    # which starts `add a requirement:` in any case, its words after it, read before any ` @ <version>`:
    # `amend` adds one numbered item to `## Requirements` (`amend_spec()`), marked `(added by D<n>)`,
    # and the spec itself is the record of it.
    AMEND_ANSWER_RE = re.compile(r"^add a requirement:\\s*(\\S.*?)\\s*$", re.I)
    ''')
    rep('''PAUSES = ("decide", "move", "upgrade", "spec")''','''PAUSES = ("decide", "move", "amend", "upgrade", "spec")''')
    rep('''# decision to answer, and an upgrade with the spec it owes. The board keeps a copy, pinned.''',
    '''# decision to answer, a move or an amendment of the spec, and an upgrade with the spec it owes. The
    # board keeps a copy, pinned.''')
    rep('''    "build", "gate", "fix", "review", "arbitrate", "rework", "approve", "decide", "move",
        "upgrade", "spec", "parked", "direct", "precheck", "handback", "done", "stop",''',
    '''    "build", "gate", "fix", "review", "arbitrate", "rework", "approve", "decide", "move",
        "amend", "upgrade", "spec", "parked", "direct", "precheck", "handback", "done", "stop",''')
    rep('''def requirement_items(text: str) -> list[dict]:''','''def amend_answers(ledger: list[dict], by: str = "person") -> list[dict]:
        """Every ledger line that adds a requirement to the spec (378 R11): blocking, ticked and
        decided by `by`, the person unless asked otherwise (never superseded), its answer, before any
        ` @ <version>`, starting `add a requirement:` with words after it. Each with `words`, those
        words. Only the person's add a requirement; `amend` and autopilot's holds ask for autopilot's."""
        found = []
        for d in ledger:
            m = AMEND_ANSWER_RE.match(answer_version(d["answer"] or "")[0])
            if d["kind"] == "blocking" and d["decided_by"] == by and m:
                found.append(d | {"words": m.group(1)})
        return found


    def added_by(decision: str) -> str:
        """The mark that ends an item `amend` added on `decision`: its record and its rerun's guard."""
        return f"(added by {decision})"


    def amend_spec(text: str, words: str, decision: str) -> tuple[str, str] | None:
        """`text` with one requirement added by `decision` (378 R12), and its id: `R<k>. <words>
        (added by D<n>)`, `<k>` one past the highest requirement number, its prefix the last item's
        with the id changed (its list marker and bold kept), on its own line right after the last
        item's block (the item and any lines straight after it, up to a blank line or a heading, so
        its sub-bullets stay its own). None when `## Requirements` holds no item."""
        items = requirement_items(text)
        if not items:
            return None
        last, lines = items[-1], text.splitlines(keepends=True)
        k = 1 + max(int(x["id"][1:]) for x in items)
        prefix = re.sub(r"R\\d+", f"R{k}", last["prefix"], count=1)
        head = next(i for i, x in enumerate(lines) if x.rstrip() == "## Requirements")
        end = next((i for i in range(head + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
        at = last["end"]
        while at < end and lines[at].strip() and not HEADING_LINE_RE.match(lines[at]):
            at += 1
        if not lines[at - 1].endswith("\\n"):
            lines[at - 1] += "\\n"
        lines[at:at] = [f"{prefix} {words} {added_by(decision)}\\n"]
        return "".join(lines), f"R{k}"


    def requirement_items(text: str) -> list[dict]:''')
    # cmd_amend after cli_move
    rep('''def cli_move(root: Path, args) -> int:
        return cmd_move(root, args.id)
    ''','''def cli_move(root: Path, args) -> int:
        return cmd_move(root, args.id)


    def cmd_amend(root: Path, ident: str) -> int:
        """Add a requirement to a Tier 2 spec, once the person's answer to a blocking decision said
        so (378 R11, R12): refused unless `verdicts` names `amend`, and for a line autopilot decided
        or a Tier 1 change. One fixed edit of `spec.md` (`amend_spec()`), no model in it; a rerun finds
        the `(added by D<n>)` item, and `verdicts` names `amend` no more. Commits nothing, and writes
        nothing else."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        out = {"change": folder.name}
        if change_tier(folder) != 2:
            return emit({**out, "refusals": ["amend takes a Tier 2 change: a Tier 1 has no "
                                             "numbered requirements to add to"]}, 1)  # fmt: skip
        robot = [d["id"] for d in amend_answers(read_ledger(folder), "autopilot")]
        state, refusal = run_state.loop_state(root, ident, None)
        if refusal:
            return emit({**out, "refusals": [refusal]}, 1)
        if state["next"] != "amend":
            why = f"verdicts says {state['next']!r}, not 'amend'"
            if robot:
                why += (f": {', '.join(robot)} was decided by autopilot, and a requirement is the "
                        "person's to add")  # fmt: skip
            return emit({**out, "refusals": [why]}, 1)
        amending = state["amending"]
        out["decision"] = amending["decision"]
        spec = folder / "spec.md"
        done = amend_spec(spec.read_text(encoding="utf-8"), amending["words"], amending["decision"])
        if done is None:
            why = "spec.md's ## Requirements holds no requirement to add after: edit it by hand"
            return emit({**out, "refusals": [why]}, 1)
        text, out["requirement"] = done
        spec.write_text(text, encoding="utf-8", newline="\\n")
        return emit({**out, "spec": spec.relative_to(root).as_posix(), "refusals": []})


    @command(
        "amend",
        "add a requirement to a Tier 2 spec on the person's answer",
        arg("id"),
    )
    def cli_amend(root: Path, args) -> int:
        return cmd_amend(root, args.id)
    ''')
    p.write_text(s)

    p=Path("scripts/factory_records.py"); s=p.read_text()
    a='PAUSES = ("decide", "move", "upgrade", "spec")'
    assert s.count(a)==1; s=s.replace(a,'PAUSES = ("decide", "move", "amend", "upgrade", "spec")'); p.write_text(s)

    p=Path("plugins/factory/scripts/run_state.py"); s=p.read_text()
    def rep2(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep2('''    out.update(upgraded=upgrade, upgrading=None, written=None, moving=None)''',
    '''    out.update(upgraded=upgrade, upgrading=None, written=None, moving=None, amending=None)''')
    rep2('''        moving, unplaced = _moves(folder, ledger)
            out["moving"] = moving
            problems += unplaced
    ''','''        moving, unplaced = _moves(folder, ledger)
            out["moving"] = moving
            problems += unplaced
            out["amending"], unplaced = _amends(folder, ledger)
            problems += unplaced
    ''')
    rep2('''    elif out["moving"]:
            out["next"] = "move"
    ''','''    elif out["moving"]:
            out["next"] = "move"
        elif out["amending"]:
            out["next"] = "amend"
    ''')
    rep2('''def park_problem(park: dict) -> str:''','''def _amends(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
        """The first requirement the person answered to add that `spec.md` doesn't hold yet (no item
        ends `(added by D<n>)`), as `{"decision", "words"}` (378 R11), and a problem for each one the
        spec can't take: a `## Requirements` with no item to add after."""
        spec = folder / "spec.md"
        items = factory.requirement_items(spec.read_text(encoding="utf-8") if spec.is_file() else "")
        amending, problems = None, []
        for d in factory.amend_answers(ledger):
            if any(x["text"].endswith(factory.added_by(d["id"])) for x in items):
                continue
            if not items:
                problems.append(
                    f"{d['id']} adds a requirement, but spec.md's ## Requirements holds no "
                    "requirement item to add after: edit spec.md by hand, then rerun"
                )
            elif amending is None:
                amending = {"decision": d["id"], "words": d["words"]}
        return amending, problems


    def park_problem(park: dict) -> str:''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_factory_loop.py -k "amend" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -20
Exit: 0
Output:
    13 passed, 149 deselected in 4.38s

### Call 80

Command:
    grep -n "    - \`move\`" plugins/factory/scripts/factory.py | head; grep -n "def _one_change\|def _writes_ledger\|def _loop\b\|def _loop(\|def _only" tests/test_autopilot.py; grep -n "def test_.*unbuilt\|hold_causes(" tests/test_autopilot.py | head
Exit: 0
Output:
    3934:    - `move`: the person answered `moving`, a blocking decision, `move R<n> to Verification`, on
    940:def _loop(root: Path, capsys) -> tuple[int, dict]:
    1299:def _one_change(tmp_path, capsys, monkeypatch, readings, toml: str = ENABLED, draft=None) -> tuple:
    1313:def _only(root: Path) -> tuple[str, dict, Path]:
    1333:def _writes_ledger(text: str):
    1462:    reviewer's default, so `hold_causes()` still holds the change on it; the same line outside
    1469:    causes = ap.hold_causes(root, root, folder, mine)
    1472:    assert not any("no build made" in c for c in ap.hold_causes(root, root, folder, mine))
    2897:    return ap.hold_causes(root, root, folder, {"guards": []})

### Call 81

Command:
    sed -n 1450,1475p tests/test_autopilot.py; sed -n 2880,2900p tests/test_autopilot.py
Exit: 0
Output:
        monkeypatch.setattr(factory, "FACTORY_ROOT", own)
        return own


    def _a_change_editing(tmp_path, monkeypatch, *edits: str) -> list[str]:
        root = _change(tmp_path)
        _git(root, "checkout", "-q", "main")
        _own_root(root, monkeypatch)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "the factory")
        _git(root, "checkout", "-q", NAME)
        _git(root, "merge", "-q", "main")
        for edit in edits:
            (root / edit).write_text("# changed\n", encoding="utf-8")
        monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
        folder = root / ".sdlc" / "work" / NAME
        return ap.hold_causes(root, root, folder, {"guards": []})


    def test_a_change_to_the_running_code_is_held_whatever_the_guards(tmp_path, monkeypatch) -> None:

### Call 82

Command:
    cat >> tests/test_autopilot.py <<'EOF'


    def test_autopilot_holds_an_unseen_finding(tmp_path) -> None:
        """378 R14: an open finding is one no person has seen, so `hold_causes()` holds on it by id;
        once the person ticks it, it holds no more."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        path = _ledger(folder, "- [ ] D3 (code round 1, finding): The scope is wrong.")
        causes = ap.hold_causes(root, root, folder, {"guards": []})
        assert "a finding no person has seen: D3" in causes, causes
        path.write_text(path.read_text().replace("- [ ] D3", "- [x] D3").rstrip("\n")
                        + " → decided: seen\n", encoding="utf-8")  # fmt: skip
        assert not any("finding" in c for c in ap.hold_causes(root, root, folder, {"guards": []}))


    def test_autopilot_holds_its_own_amendment_answer(tmp_path) -> None:
        """378 R14: a blocking line autopilot answered `add a requirement: …` is the person's to
        make, so `hold_causes()` holds on it by id; the person's own answer holds nothing."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        line = "- [x] D2 (builder round 1, blocking): Add a requirement? → decided{}: add a requirement: X"
        path = _ledger(folder, line.format(" by autopilot"))
        causes = ap.hold_causes(root, root, folder, {"guards": []})
        assert "a requirement only the person adds: D2" in causes, causes
        path.write_text(f"# Decisions\n\n{line.format('')}\n", encoding="utf-8")
        assert not any("requirement" in c for c in ap.hold_causes(root, root, folder, {"guards": []}))
    EOF
    grep -n "^def _ledger" -A8 tests/test_autopilot.py
Exit: 0
Output:
    71:def _ledger(folder: Path, *lines: str) -> Path:
    72-    path = folder / "decisions.md"
    73-    path.write_text("# Decisions\n\n" + "".join(f"{x}\n" for x in lines), encoding="utf-8")
    74-    return path
    75-
    76-
    77-DEFAULT_LINE = "- [ ] D1 (builder round 1, default): Page the list at 50? Going ahead with 50."
    78-
    79-

### Call 83

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_autopilot.py -k "unseen_finding or own_amendment" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head
Exit: 0
Output:
    E       AssertionError: []
    E       assert 'a finding no person has seen: D3' in []
    E       AssertionError: []
    E       assert 'a requirement only the person adds: D2' in []
    FAILED tests/test_autopilot.py::test_autopilot_holds_an_unseen_finding - Asse...
    FAILED tests/test_autopilot.py::test_autopilot_holds_its_own_amendment_answer
    2 failed, 114 deselected in 1.59s

### Call 84

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/autopilot.py"); s=p.read_text()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep('''    open_lines = [d for d in factory.read_ledger(folder) if d["open"]]
        if unbuilt := factory.unbuilt_defaults(folder, open_lines):
            ids = ", ".join(d["id"] for d in unbuilt)
            causes.append(f"a reviewer's or the approver's default no build made: {ids}")
    ''','''    ledger = factory.read_ledger(folder)
        open_lines = [d for d in ledger if d["open"]]
        if unbuilt := factory.unbuilt_defaults(folder, open_lines):
            ids = ", ".join(d["id"] for d in unbuilt)
            causes.append(f"a reviewer's or the approver's default no build made: {ids}")
        # Autopilot never ticks a finding, so an open one is one no person has seen; and a requirement
        # added to the spec is the person's alone, never autopilot's answer (378 R14).
        for d in open_lines:
            if d["kind"] == "finding":
                causes.append(f"a finding no person has seen: {d['id']}")
        for d in factory.amend_answers(ledger, "autopilot"):
            causes.append(f"a requirement only the person adds: {d['id']}")
    ''')
    rep('''    `read_only_command()` refuses. Skills' cases, and what `land-check`''','''    `read_only_command()` refuses, an open finding (378 R14), which no person has seen, or a
        blocking line autopilot answered `add a requirement:`. Skills' cases, and what `land-check`''')
    rep('''    if nxt in ("stop", "upgrade", "spec", "move"):
            why = {"upgrade": factory.AUTOPILOT_UPGRADES, "move": factory.AUTOPILOT_MOVES,
                   "spec": "an upgraded change's spec is the person's"}.get(nxt)  # fmt: skip''','''    if nxt in ("stop", "upgrade", "spec", "move", "amend"):
            why = {"upgrade": factory.AUTOPILOT_UPGRADES, "move": factory.AUTOPILOT_MOVES,
                   "amend": factory.AUTOPILOT_AMENDS,
                   "spec": "an upgraded change's spec is the person's"}.get(nxt)  # fmt: skip''')
    p.write_text(s)
    p=Path("plugins/factory/scripts/factory.py"); s=p.read_text()
    rep('''AUTOPILOT_FINDINGS = "a finding is the person's to read: autopilot never answers one"
    ''','''AUTOPILOT_FINDINGS = "a finding is the person's to read: autopilot never answers one"

    AUTOPILOT_AMENDS = "adding a requirement to the spec is the person's"
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_autopilot.py 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head
Exit: 0
Output:
    116 passed in 95.70s (0:01:35)

### Call 85

Command:
    sed -n 1,40p tests/test_factory_docs.py | grep -n "import\|^[A-Z_]* =\|def "; grep -n "def prompt_part" -A12 plugins/factory/scripts/factory.py | head -16
Exit: 75
Output:
    378-mid-run-findings: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 86

Command:
    sed -n 1,35p tests/test_factory_docs.py
Exit: 75
Output:
    378-mid-run-findings: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 87

Command:
    grep -n "DECISION" plugins/factory/agents/reviewer-*.md | head -30
Exit: 75
Output:
    378-mid-run-findings: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 88

Command:
    grep -n "^## Step 2\|^## Step\|verdicts <NNN> --record" plugins/factory/skills/build/SKILL.md | head
Exit: 0
Output:
    83:## Step 0 — The change and the run (mechanical, no confirmation needed)
    225:## Step 1 — Show it
    410:## Step 2 — WAIT for explicit approval
    487:## Step 3 — Run it
    878:## Step 4 — Report it ready to land

### Call 89

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/skills/build/SKILL.md"); s=p.read_text()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep("""  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move *)'
    ""","""  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py amend *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell *)'
    """)
    rep("""   `.sdlc/work/NNN-slug/runs/step.md`, which the board's step track reads; leave both to it.
    ""","""   `.sdlc/work/NNN-slug/runs/step.md`, which the board's step track reads; leave both to it.

       **Findings.** Whatever `next` names, the reading lists `findings`: each open finding line an
       agent raised (`- FINDING:`), as `id`, `source` and `text`. A finding stops nothing and asks
       nothing. Tell the person each id the first time a reading lists it, naming the change, who
       raised it and its words, without stopping the run or asking a question. When the person answers
       one while the change is at `stage: build`, `Write` their words, as they gave them, to
       `.sdlc/work/NNN-slug/runs/tell.md` and record them on that line:

       ```bash
       uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to <D>
       ```

       It ticks the finding with their words, and refuses any line that isn't an open finding. A
       finding still open at `stage: test` is asked by `/sdlc-factory:decide`.
    """)
    rep("""     names `move`. Only the person's answer moves a requirement, never an agent's question or your
         reading of it, and you never edit `spec.md` yourself.
    ""","""     names `move`. Only the person's answer moves a requirement, never an agent's question or your
         reading of it, and you never edit `spec.md` yourself.

         **An answer that adds a requirement.** When the person chooses, or types, that a Tier 2 spec
         gains a requirement (a builder offers it as `add a requirement: <the requirement>`, for a
         direction no numbered requirement covers), write their answer starting with exactly those
         words, `→ decided: add a requirement: <the requirement, in their words or the option's>`, and
         run no `decided` yet: the next `verdicts` names `amend`. Only the person's answer adds a
         requirement, never an agent's question or your reading of it.
    """)
    rep("""   - **`upgrade`**: the person's answer to `upgrading` makes this Tier 1 change a Tier 2.""","""   - **`amend`**: the person's answer to `amending`'s `decision` adds a requirement to the spec.
         The script makes one fixed edit to `spec.md`: one line after the last item of
         `## Requirements`, `R<k>. <the words> (added by D<n>)`, `<k>` the next number. It commits
         nothing, and a rerun finds the requirement there and adds nothing. Then the builder carries on
         with the answer, and the next review checks the new requirement with the rest. A refusal from
         either is a stop for the change, reported.

         ```bash
         uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py amend <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
         ```

       - **`upgrade`**: the person's answer to `upgrading` makes this Tier 1 change a Tier 2.""")
    rep("""When the person gives words for a change at `stage: build` that answer no question you asked
    them (*keep the screen in this change, build it in mock mode*), they are a direction. Write them
    with `Edit` at the end of that change's `decisions.md` (`Write` it with a `# Decisions` heading
    first when it doesn't exist) as `- [x] R<n> (person, direction): <their words, as they gave
    them>`, `<n>` one past the highest `R` there, and say back which change they are for and that
    they reach its builder at its next builder step (a rework, a fix, an answer, a mend, or the
    `direct` step `verdicts` then names). When their words don't name the change and more than one
    is building, ask which first. Never put the words on a command line, never write words they
    didn't give, and never add your own reading of them. The builder raises a direction that
    contradicts a numbered requirement as a blocking decision, which comes to the person as any
    `decide` does. At `stage: test` write none: point them to `/sdlc-factory:decide`, or to a
    restart's `yes, <words>`.""","""When the person gives words for a change at `stage: build` that answer no question you asked
    them (*keep the screen in this change, build it in mock mode*), they are a direction. `Write`
    them, as they gave them, on one line, to that change's `.sdlc/work/NNN-slug/runs/tell.md`, then
    have the script write them into its ledger:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to direction
    ```

    It appends `- [x] R<n> (person, direction): <their words>` to `decisions.md` and removes the
    words file. It records the write as the person's, so an agent session running meanwhile is never
    stopped for it. Never `Edit` `decisions.md` for a direction. Say back which change the words are
    for and that they reach its builder at its next builder step (a rework, a fix, an answer, a mend,
    or the `direct` step `verdicts` then names). When their words don't name the change and more than
    one is building, ask which first. Never put the words on a command line, never write words they
    didn't give, and never add your own reading of them. The builder raises a direction that
    contradicts a numbered requirement as a blocking decision, and at Tier 2 one that asks for what no
    requirement covers as a blocking decision offering `add a requirement: …`; each comes to the
    person as any `decide` does. A refusal from `tell` is reported, and nothing is written. At
    `stage: test` write none: point them to `/sdlc-factory:decide`, or to a restart's `yes, <words>`.""")
    p.write_text(s)
    EOF
    grep -n "kind: look\|A look's answer\|^- A \`look\` item" plugins/factory/skills/decide/SKILL.md
Exit: 0
Output:
    88:- A `look` item (`kind: look`, the approver's reason in `question`, its `reply` `decision.md`): read
    135:A look's answer is `→ decided: seen`, or the words they gave for what they checked.

### Call 90

Command:
    cat >> tests/test_factory_docs.py <<'EOF'


    # ---------------------------------------------------------------- directions and findings (378)

    FACTORY = ROOT / "plugins" / "factory"
    BUILD_SKILL = FACTORY / "skills" / "build" / "SKILL.md"
    SCRIPT = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py'


    def _joined(path: Path) -> str:
        """A file's text with its lines joined and its spaces squeezed, so a rewrap reads alike."""
        return " ".join(path.read_text(encoding="utf-8").split())


    def test_the_direction_part_offers_a_requirement_for_added_scope() -> None:
        """378 R13: the builder's direction prompt, and its own file, raise added scope at Tier 2 as a
        blocking decision whose first option is `add a requirement:`, and keep the contradiction rule."""
        told = factory.direction_text({"directions": [{"id": "R1", "words": "add an archive page"}]})
        for text in (told, _joined(FACTORY / "agents" / "builder.md")):
            assert "Tier 2" in text and "first option is `add a requirement:" in text, text
            assert "follow R<k> over R<n>" in text


    def test_every_raising_prompt_names_the_finding_line() -> None:
        """378 R13: the builder and every reviewer, the behaviour check among them, say when to write
        a `- FINDING:` line, and that it stops nothing."""
        files = [FACTORY / "agents" / "builder.md", *sorted((FACTORY / "agents").glob("reviewer-*.md"))]
        assert FACTORY / "agents" / "reviewer-behaviour.md" in files
        for path in files:
            text = _joined(path)
            assert "`- FINDING: <what you found" in text and "stops nothing" in text, path.name


    def test_the_build_skill_tells_directions_through_the_script() -> None:
        """378 R15: a direction is `Write`n to `runs/tell.md` and written by `tell --to direction`,
        never by `Edit` on decisions.md; a finding is reported once, without a stop, and answered by
        `tell --to <D>`."""
        text = _joined(BUILD_SKILL)
        words = text.split("### Words for a running change", 1)[1].split("## Step 4", 1)[0]
        assert "runs/tell.md" in words and f"{SCRIPT} tell <NNN> --to direction" in words
        assert "Never `Edit` `decisions.md` for a direction" in words
        assert "with `Edit` at the end" not in words
        assert "**Findings.**" in text and "the first time a reading lists it" in text
        assert "without stopping the run" in text and f"{SCRIPT} tell <NNN> --to <D>" in text


    def test_the_build_skill_names_the_amend_step() -> None:
        """378 R15, R16: the `amend` step runs `amend`, then `decided`; an answer that adds a
        requirement starts with exactly `add a requirement:`; `amend` is a step of the loop."""
        text = _joined(BUILD_SKILL)
        assert "- **`amend`**:" in text
        assert f"{SCRIPT} amend <NNN> && {SCRIPT} agent <NNN> --task decided --decision <D>" in text
        assert "`→ decided: add a requirement:" in text
        assert factory.AMEND_ANSWER_RE.match("add a requirement: it lists drafts")
        assert "amend" in factory.STEPS
    EOF
    cat >> tests/test_feature_map.py <<'EOF'


    def test_tell_and_amend_are_on_both_maps() -> None:
        """378 R16: the person's write mid-run, `tell`, and the spec's second fixed edit, `amend`,
        each have an entry in the feature map and a place on the process map."""
        entries, process = _entries(), _text(PROCESS)
        for term in ("tell", "amend"):
            assert term in entries, term
            assert f"factory.py {term}" in process, term
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_factory_docs.py -k "direction_part or finding_line or tells_directions or amend_step" tests/test_feature_map.py tests/test_factory_park.py tests/test_skills.py 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -20
Exit: 0
Output:
    5 passed, 594 deselected in 0.50s

### Call 91

Command:
    uv run --group dev pytest -q -n 1 tests/test_feature_map.py tests/test_factory_park.py tests/test_skills.py tests/test_prompts.py 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -20
Exit: 0
Output:
    E           AssertionError: tell
    E           assert 'tell' in {'change': 'one piece of work with a number and a slug (`NNN-slug`), its folder under `.sdlc/work/`, its branch and it...p review whatever it says, and once at a factory train's tip. Specified: `guide/process.md
    E       AssertionError: {'amend'}
    E       assert {'approve', '..., 'done', ...} == {'amend', 'ap...'direct', ...}
    E
    E         Extra items in the right set:
    E         'amend'
    E         Use -v to get more diff
    E       AssertionError: assert 'The person d... a gate slot.' == 'The person d... a gate slot.'
    E
    E         Skipping 490 identical leading characters in diff, use -v to show
    E         - ll works. D1 is decided in decisions.md: 50. Build on it; never raise it again.
    E         + ll works. At Tier 2, one that asks for what no numbered requirement covers is added scope the reviewers can't check: raise a `- DECISION: [blocking]` whose first option is `add a requirement: <the requirement, worded to be check
    E
    E           A full run of the suite, whe...
    E
    E         ...Full output truncated (1 line hidden), use '-vv' to show
    FAILED tests/test_feature_map.py::test_tell_and_amend_are_on_both_maps - Asse...
    FAILED tests/test_factory_park.py::test_every_step_has_a_row_and_a_bound - As...
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[direct]

### Call 92

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -n 1 tests/test_prompts.py -k recorded_copy 2>&1 | tail -1 && git status --short tests/prompts && sed -n 600,630p plugins/factory/README.md
Exit: 0
Output:
    | `decide` | `build` | your answer to a blocking decision, in `decisions.md` | you |
    | `move` | `build` | `factory.py move`, run on your `move R<n> to Verification` answer | you |
    | `upgrade` | `build` | `factory.py upgrade`, run on your `upgrade to Tier 2` answer | you |
    | `spec` | `plan` or `design` | your yes to the upgraded change's spec | you |
    | `parked` | `build` | its retry, when the gate runs again; its deadline, a `stop` | `[park] deadline` (60 minutes, at most a day) |
    | `direct` | `build` | the builder's report on your direction, or on an answer it asked again, filed where a `decided` one goes and gated again | `AGENT_TIMEOUT` |
    | `precheck` | `build` | `factory.py precheck <NNN>`, which the supervisor or autopilot runs once the decision is in, for a change with a `checks.md`: its acceptance checks run when every command is on the read-only list, else held, an atte
    | `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in | the next step taken: the loop names it until it runs |
    | `done` | `test` | nothing: the run has handed the change back | terminal |
    | `stop` | `build` | its way: `ship` after an agent's commit, read it and ship it by hand; `mend`, the run's own `agent --task mend`, shown as `mending` and kept off Needs you until it replies; `reask` once that mend is used, your rerun, wh

    ## Decisions that are yours

    An agent that reaches a call that is yours (a trade-off the spec leaves open, a policy, scope)
    raises it instead of guessing: `- DECISION: [blocking] ...` or `- DECISION: [default] ...`, with the
    options and its recommendation, each option under its line with its pros and cons and why the
    agent chose its own:

    ```
    - DECISION: [default] Page the drafts list at 50?

### Call 93

Command:
    sed -n 631,700p plugins/factory/README.md; grep -n "^#" plugins/factory/README.md | sed -n 1,80p
Exit: 0
Output:
    623:## Decisions that are yours
    680:## The agents
    731:## What it leaves in the change's folder
    857:## Configuration: `.sdlc/factory.toml`
    873:# gate_jobs = 1                            # deprecated: the most gates on their fixed weight at
    878:# slots = 10                               # the pool every heavy step takes its weight from:
    884:# exit = 75                                # the check's exit code meaning busy: unset, nothing
    894:# redact = ['(?i)\bwidget-\d+\b']          # each match written as <redacted> in a record's
    900:# code = "haiku"
    908:# probe = "sh scripts/can-land.sh {checkout} {base}"  # your check of each change before the
    913:# enabled = true                           # off until set: autopilot refuses to begin
    918:# guards = [".sdlc/SDLC.md"]               # paths it never lands a change touching; unset, the
    942:# serve = "npm run dev -- --port {port}"   # the dev server, on the port shots picks
    945:# paths = ["web/", "src/components/"]      # the paths that count as UI
    946:# shoot = "npx playwright screenshot --viewport-size '{width}, {height}' {url} {out}"
    949:# fixture = "fixtures/demo"                # data in the checkout serve is given, as {fixture}
    984:## Autopilot
    1081:### Why these defaults
    1108:## Mechanism
    1191:## License

### Call 94

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/README.md"); s=p.read_text()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep("""  resumed with it. Two answers change the change before the agent resumes: `upgrade to Tier 2`
      (`factory.py upgrade`), and `move R<n> to Verification` (`factory.py move`, which moves the
      requirement to the spec's Verification as yours to check). Approving""","""  resumed with it. Three answers change the change before the agent resumes: `upgrade to Tier 2`
      (`factory.py upgrade`), `move R<n> to Verification` (`factory.py move`, which moves the
      requirement to the spec's Verification as yours to check), and `add a requirement: <words>`
      (`factory.py amend`, below). Approving""")
    rep("""**Your direction for a running build.** Words you give the supervisor for a change at `stage:
    build` that answer no question it asked (*keep the screen in this change*) go into the ledger as
    `- [x] R<n> (person, direction): <your words>`, in the `R` ids a revision and a restart's words
    use, never a `D` line.""","""**Your direction for a running build.** Words you give the supervisor for a change at `stage:
    build` that answer no question it asked (*keep the screen in this change*) go into the ledger as
    `- [x] R<n> (person, direction): <your words>`, in the `R` ids a revision and a restart's words
    use, never a `D` line. The supervisor writes your words to `runs/tell.md` and `factory.py tell
    <NNN> --to direction` appends the line. Before it writes, it records a person's-write row in the
    records ledger, from the ledger's text it read to the text it wrote. So a direction you give while
    a builder session is running never stops the change: the guard that stops a session which changed
    `decisions.md` reads a change that chains, row by row, from the text the session started with to
    the text now as yours. An agent's own edit before or after it breaks the chain and still stops
    the run. `tell` refuses inside an agent's own session (`SDLC_FACTORY_AGENT_SESSION`, which every
    session `agent` starts is given), at any stage but `build`, and with no words or words over more
    than one line.""")
    rep("""numbered requirement comes back to you as a blocking decision; nothing in the run edits the
    approved spec. Autopilot holds a change at `direct` for you.
    ""","""numbered requirement comes back to you as a blocking decision; nothing in the run edits the
    approved spec. Autopilot holds a change at `direct` for you.

    **A direction that adds scope becomes a requirement.** At Tier 2, a direction that asks for what no
    numbered requirement covers is something the reviewers can't check. The builder raises it as a
    blocking decision whose first option is `add a requirement: <the requirement, worded to be
    checkable>`. When your answer starts with those words, `verdicts` names `amend` (after a `move`,
    before an `upgrade`), and `factory.py amend` makes one fixed edit to `spec.md`. It adds one line
    after the last item of `## Requirements`, `R<k>. <your words> (added by D<n>)`, `<k>` the next
    number, and edits nothing else and commits nothing. The `(added by D<n>)` mark is both its record and
    what a rerun finds, so a rerun adds nothing. The builder is then resumed with your answer, and
    the next review checks the new requirement with the rest, since reviewers read `spec.md` as it
    stands. Only your answer amends the spec: never an agent, never the supervisor's own reading, and
    never autopilot, whose answer of that kind holds the change. It only adds; changing an approved
    requirement's words stays a blocking decision, then a restart or a new spec by hand.

    **A finding reaches you at once.** Something an agent thinks you should know now, but that stops
    nothing and asks nothing (the scope is wrong, a premise of the spec doesn't hold), is a
    `- FINDING: <what, and why it matters>` line in any reply `decisions` reads: the builder's report,
    a reviewer's or the behaviour check's reply, `verified.md`. A finding is read with its continued
    lines, indented or in one pair of backticks, as a decision is. `decisions` files each once, by its
    text, as `- [ ] D<n> (<source>, finding): <text>`, never as a raise asked again. It is never
    pending or assumed and never a reason, so it stops nothing and names no `decide`. `verdicts` lists
    the open ones in `findings` beside any step, and the supervisor tells you each the first time it
    sees it. Until you read it, the card sits in Needs you on the board and under `/sdlc:status`'s
    *Needs you* (`read finding D<n>`, at `build` and at `test`). Only you clear one: at `build`, the
    supervisor writes your words with `factory.py tell <NNN> --to D<n>`, which ticks that line alone;
    at `test`, `/sdlc-factory:decide` asks it as it asks a look, `seen` or your words, and an answer
    to one sends nothing back to the build. Autopilot never answers a finding, and holds a change
    that carries one.
    """)
    p.write_text(s)
    EOF
    sed -n 984,1080p plugins/factory/README.md | grep -n "hold\|move" | head -20
Exit: 0
Output:
    23:page that shows only what its data holds needs data holding each state a change could add. Name it
    69:run holds the lock: no check inside the run can tell that one from the loop's child. What bounds a
    81:The goal only narrows what the run takes, never the bounds, the guards or what it holds.
    85:holding `- WAVE: <seed> — tier <n> — <why this order>` and `- WAITS: <seed> — <why>` lines, with

### Call 95

Command:
    grep -n "never upgrades\|never moves\|holds it\|is held\|held for you\|unbuilt\|no build made" plugins/factory/README.md | head -20
Exit: 0
Output:
    281:  way at `stage: build` is held where it was: its rounds were reviewed on that base, and landing
    323:  once it holds its slots. A step waits at most `SLOT_WAIT` (an hour): past it, a build round's gate
    375:  is held as any other. A command whose slot doesn't come free in 5 minutes never runs: it
    384:  takes its two slots around its screenshots alone. The session holds its slot whole, as before,
    420:  Once a step holds its slots it keeps a hold beside them (`sdlc-factory-gate-hold-<token>.json`
    577:  `agent` files the last of a session's replies that holds its answer, so a background task's
    787:  runs/parked.md                PARKED: gate, then what is held, by whom, since, the retry, the
    1080:closed; one whose `Issue:` line can't be read is held before any agent runs.
    1092:outside a code fence), which answering would land unbuilt; a `verdicts` stop; one `land-check`
    1113:each wave's plan and what waits, what landed, what is mid-build and where, what is held and why,

### Call 96

Command:
    sed -n 300,325p docs/REFERENCE.md; grep -n "(person, direction)\|direction\b" docs/REFERENCE.md | head; grep -n "factory.py move\|\`move\`" docs/REFERENCE.md AGENTS.md | head
Exit: 0
Output:
    (`plugins/factory/README.md`, *Per-command slots*). A gate run by hand (`sdlc.py gate`) keeps a
    hold in the factory's shape while it runs, so the hand gate's hold counts on the board's machine
    strip, and its ticket says why it waits.

    Those weights are a ceiling and a fallback. A step whose kind has history is admitted by
    **measured fit**: every measured block adds the cores it used to
    `sdlc-factory-machine-history.jsonl` in the git common dir, and a step with 5 runs of its step and
    level there takes only the slots the 90th percentile of its last 20 needs (never more than its
    fixed weight), and starts once those cores fit under the usable cores beside the other live
    49:direction = ".sdlc/DIRECTION.md"            # the default: goals and milestones, rewritten by /sdlc:retro
    490:and so does `direction.md`, the sections `/sdlc:retro` fills. The plugin's are generic. A repo's
    777:changes are done, from the main checkout's `.sdlc/work/inbox.md` and direction doc. A
    1321:direction doc's goals and milestones: an outcome ends struck as `Done`, `Dropped: <reason>` or
    1340:doc's outcome lines as well as the direction doc; it never edits the doc's prose.
    1528:`vanished` (gone with neither); and the milestones open in its direction doc, `done` when struck
    1533:direction doc (`intents`): `done` with the `change` when a change closed in the window or open now
    1539:names each source that couldn't be read; a retrospective whose direction doc has neither a
    1783:person's or autopilot's) and its `direct` run `direction`; and a later round's `build`, `review`
    1876:`/sdlc:retro` makes five passes over that (cost, architecture, process, product, direction),
    AGENTS.md:368:restart's (`read_upgrade()`); `move` moves a Tier 2 requirement to the spec's Verification by one

### Call 97

Command:
    grep -n "2026-12-14-28" -A6 .sdlc/work/inbox.md | head -12; grep -n "COMMAND_SLOTS_FROM =" plugins/factory/scripts/factory.py
Exit: 0
Output:
    512:## [2026-12-14-28] [nit] "a `claude` older than 2.1.346, with a Bash `allow` rule falling back too below that version, which no finding covers" says nothing new, because any `claude` below `COMMAND_SLOTS_FROM` (the same 2.1.346) already
    513-
    514-Raised by the code review of 376-bash-rules-keep-holds, round 1: docs/REFERENCE.md:314: "a `claude` older than 2.1.346, with a Bash `allow` rule falling back too below that version, which no finding covers" says nothing new, because any
    515-
    516-Theme: docs
    517-Paths: docs/REFERENCE.md
    518-Cost: S
    7673:COMMAND_SLOTS_FROM = (2, 1, 346)

### Call 98

Command:
    grep -n "no finding covers\|any Bash rule does\|falling back too" plugins/factory/README.md plugins/factory/scripts/factory.py docs/*.md AGENTS.md
Exit: 0
Output:
    plugins/factory/README.md:390:  another shape); with a `claude` older than 2.1.346, which no finding covers, so a Bash `allow`
    plugins/factory/scripts/factory.py:7894:    whose rules can't be known, falls back (D1), and before it, any Bash rule does; or with a

### Call 99

Command:
    sed -n 386,394p plugins/factory/README.md; sed -n 7888,7898p plugins/factory/scripts/factory.py
Exit: 0
Output:
      its own, in the environment or in any settings file's `env`; where the base branch's `mode` is
      neither `bypassPermissions` nor `auto`; where any settings file the session reads (the user's,
      the project's, from a linked worktree the main checkout's, or a managed one) holds a Bash
      `deny` or `ask` rule, or has rules that can't be known (no JSON object, or permission lists of
      another shape); with a `claude` older than 2.1.346, which no finding covers, so a Bash `allow`
      rule would fall back there too; or once a session's audit found a Bash call that ran without its
      slot. That audit writes `sdlc-factory-command-slots-off.json` in the git common dir, naming the
      `claude` version, and `agent` says so in a `note`. A newer `claude` tries
      again; deleting the file does too. With no pool, neither way holds anything.
        a settings file's `env` (`prefix_settings()`, 374 R11); with the base branch's `mode` neither
        `bypassPermissions` nor `auto`; with a `claude` whose version won't read or is older than
        `COMMAND_SLOTS_FROM`; with a settings file the session reads whose Bash permission rules a
        prefix could change the answer to (`bash_rules()`, `rules_fall_back()`, D6, 376): Bash
        permission rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346
        (`RULES_MATCH`), so from that `claude` on only a file with a `deny` or `ask` Bash rule, or
        whose rules can't be known, falls back (D1), and before it, any Bash rule does; or with a
        `claude` `COMMAND_SLOTS_OFF` names. The plan names the session's checkout, change, level and
        change folder, the git common dir and the version."""
        if _windows() or SHELL_PREFIX_ENV in os.environ:
            return None

### Call 100

Command:
    grep -n "Verification\|decisions.md\|autopilot" docs/REFERENCE.md | head -30
Exit: 0
Output:
    1168:open `decisions.md` lines: each assumed default with its alternatives, and each blocking line,
    1711:`decisions.md` and `runs/mended`), never from a trailer, so it counts every factory change in the
    1721:`Sdlc-Landed`, `auto` (the landing's WAIT approved itself), `person`, `autopilot` (the factory's
    1722:autopilot landed it while the person was away), or `shipped` (no line: shipped by hand), with
    1723:`share`, auto over `n`; a ledger line autopilot answered (`→ decided by autopilot:`) is counted
    1724:apart as `autopilot` in each of the ledger's counts, never as asked, kept or changed.
    1736:`autopilot_overturned` counts autopilot's calls, each `D<n>` its change's `runs/autopilot.md`
    1737:records as `decided by autopilot:` (the last line for an id), by the landed ledger's line for it:
    1738:`stood` while it still reads `→ decided by autopilot:` or the person's `→ decided:` with the same
    1782:person's or autopilot's) and its `direct` run `direction`; and a later round's `build`, `review`
    1839:`By: train`; autopilot's, before its train, `By: autopilot`; a loop's attempt recorded before its
    1844:the landings `Sdlc-Landed` says were the factory's (`auto`, `person` or `autopilot`), those whose
    2049:runs it again, and autopilot holds a change it flags. The batch lands as a train: stacked
    2052:time. Its commit says who passed it, `Sdlc-Landed: by=person|auto|autopilot`; a pass
    2054:`Sdlc-Happy`, which no first-time rate counts. A landing the factory's autopilot made
    2055:(`/sdlc-factory:autopilot`, its `[autopilot]` table in `.sdlc/factory.toml`, read from the base
    2056:branch and off until `enabled = true`) is `by=autopilot`, `autopilot=1` on `Sdlc-Totals` beside
    2057:`auto=`, and its ship and close read `autopilot`: three values, never read as one another, and
    2058:an intent autopilot opened says `opened_by: autopilot`, which `vet` reads and `status` shows. A
    2199:before it to its own start: a blocking decision, a direction or a reask, yours or autopilot's),

### Call 101

Command:
    sed -n 2030,2070p docs/REFERENCE.md; sed -n 1160,1175p docs/REFERENCE.md
Exit: 0
Output:
    commit has it; no other change has the field.

    A stop is the person: an entry the harness sent (a background task's notice, a compaction summary)
    is counted as `harness=`, and a slash command other than the plugins' skills (`/reload-plugins`)
    asked as text.

    `/sdlc:ship` reads all of this in one call, `sdlc.py preflight NNN`: the change's undone notes,
    the nits its diff touches, the issues on its `closes:` line, its acceptance checks, its earlier
    findings and the context docs its diff could have made wrong, each part as `undone`,
    `nits --change`, `closes`, `checks`, `findings` and `context` give it, then `branches`, the files
    beside ship's skill those parts call for, which ship reads and no others, `untracked`, each
    untracked file outside the change's folder and `.sdlc/last-id`, and `decisions`, a factory run's
    open `decisions.md` lines: each assumed default with its alternatives, and each blocking line,
    which stops ship until the person answers it. A run that stopped before its approver can leave
    such a default, so ship shows each one, its question confirms each as shown (`--changed D<n>`
    for one the person changed), and `sdlc.py ship NNN --confirmed D2,D3` ticks the confirmed ones
    in the landing's own form, refusing while any default or blocking line is still open. `sdlc.py ship`
    stages the change's tracked edits and its own folder, but refuses while an untracked file outside
    them is named by neither `--add PATH` (commit it with the change) nor `--leave PATH` (keep it out),
    so a file a tool left behind never rides along unseen. `preflight` writes nothing, and setup's

### Call 102

Command:
    grep -n "Needs you\|acknowledge D\|/sdlc-factory:decide" docs/REFERENCE.md | head
Exit: 0
Output:
    858:wait for it`, and stays off Needs you until the agent replies or runs past its 3-hour timeout. A
    871:`status` ends with `■ Needs you`, the board's sixth column: each change waiting on the person, its
    886:filed as, `reconsider the approach — <the section's first sentence>`), `acknowledge D<n>` for each
    893:`/sdlc-factory:decide NNN`, where the person answers them one at a time, while it holds a
    911:landing or train in flight), and **Needs you** for one with a file that won't read, at any stage, or
    913:`/sdlc:status`'s `■ Needs you` gives, above): a run that stopped or a blocking decision at `build`,
    919:`/sdlc-factory:decide`, each gate reason by a current green hand gate) moves to Ready, badged
    923:decision, so a change they shipped, dropped or put back to `build` leaves Needs you for the column
    936:(`rebase`, `gate` or `review`), and moves to Needs you only while ship's question is open
    950:default to confirm makes it `/sdlc-factory:decide NNN for D2 and 1 default`, then `/sdlc:ship`; a

### Call 103

Command:
    grep -n "^- \*\*\`move\|^- \*\*\`direct\|^- \*\*\`decide\`\|^## \|^- \*\*\`stop\`" docs/FEATURES.md | head -30; grep -n "factory\|move\|direct" docs/PROCESS.md | head -30
Exit: 0
Output:
    208:## The retro's figures
    6:skill, the `sdlc.py` (or `factory.py`) commands the skill runs, what it checks, and what it writes.
    13:A Tier 1 change skips design; a Tier 0 change has no folder and is committed directly. Either way
    14:of building, by hand or by the factory, ends at the same ship and close. `/sdlc:status` and
    23:  uninstall["/sdlc:uninstall<br/>calls: config, uninstall<br/>removes what setup wrote"] --> wuninstall["WAIT: /sdlc:uninstall"]
    29:  plan -->|Tier 2, factory| fspec["/sdlc-factory:spec<br/>calls: config, start, fresh, agent, write-spec, stage"]
    31:  fspec --> wfspec["WAIT: /sdlc-factory:spec"]
    36:  build -->|factory| fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage, hold<br/>builder, reviewers, arbiter and approver in rounds"]
    37:  fbuild --> wfbuild["WAIT: /sdlc-factory:build"]
    41:  test -->|factory decisions| decide["/sdlc-factory:decide<br/>calls: config, ask<br/>writes: decisions.md"]
    42:  decide --> wdecide["WAIT: /sdlc-factory:decide"]
    46:  test -->|factory batch| land["/sdlc-factory:land<br/>calls: config, train, land-check, accept, cases, sdlc-path<br/>ships and closes each change in a train, the gate at its tip"]
    47:  land --> wland["WAIT: /sdlc-factory:land"]
    51:  intent -.->|away| autopilot["/sdlc-factory:autopilot<br/>calls: config, autopilot<br/>opens seeds, builds and lands them unattended, its calls its own"]
    52:  autopilot --> wautopilot["WAIT: /sdlc-factory:autopilot"]
    84:  retro["/sdlc:retro<br/>calls: config, retro, next-entry, retro-commit<br/>five passes: cost, architecture, process, product, direction"]
    87:  wretro --> written["writes: the direction doc, the product doc's outcomes, seeds, the insights draft and the experience draft, the report with its Insights and Experience; one Retrospective commit, never the drafts"]
    92:  feval["/sdlc-factory:eval<br/>calls: config, escapes, score, report-dir<br/>replays reviewers on escaped bugs"] --> wfeval["WAIT: /sdlc-factory:eval"]
    93:  freview["/sdlc-factory:review<br/>calls: config, slice, report-dir<br/>reviews code no change touched"] --> wfreview["WAIT: /sdlc-factory:review"]
    100:  seeds --> next["the next /sdlc:intent, or /sdlc-factory:build with the factory on"]

### Call 104

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("docs/FEATURES.md"); s=p.read_text()
    lines=s.split("\n")
    i=next(k for k,l in enumerate(lines) if l.startswith("- **`parked`**"))
    lines[i+1:i+1]=[
    "- **`tell`**: the person's words written into a running factory change's `decisions.md` while it builds, by `factory.py tell`: a direction (`- [x] R<n> (person, direction): …`), or their answer to a finding an agent raised (`- FINDING:`). The write is recorded as the person's, so an agent session running meanwhile is never stopped for it; never an agent's, which it refuses. Specified: `plugins/factory/README.md`. Depends on: `factory`.",
    "- **`amend`**: the second fixed edit of an approved Tier 2 spec, beside moving a requirement to Verification: one numbered requirement added, marked `(added by D<n>)`, by `factory.py amend`, only on the person's blocking answer starting `add a requirement:`. Never an agent's or autopilot's. Specified: `plugins/factory/README.md`. Depends on: `factory`, `Tier 2`.",
    ]
    p.write_text("\n".join(lines))
    p=Path("docs/PROCESS.md"); s=p.read_text()
    a="calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage, hold<br/>"
    assert s.count(a)==1
    s=s.replace(a,"calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage, hold, tell, move, amend<br/>")
    p.write_text(s)
    p=Path("tests/test_feature_map.py"); s=p.read_text()
    a='''    entries, process = _entries(), _text(PROCESS)
        for term in ("tell", "amend"):
            assert term in entries, term
            assert f"factory.py {term}" in process, term
    '''
    b='''    entries = _entries()
        [build] = [ln for ln in _text(PROCESS).splitlines() if 'fbuild["/sdlc-factory:build' in ln]
        calls = build.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
        for term in ("tell", "amend"):
            assert term in entries, term
            assert term in calls, term
    '''
    assert s.count(a)==1; s=s.replace(a,b); p.write_text(s)
    EOF
    grep -n '"factory"\|^- \*\*`factory`' docs/FEATURES.md | head -3; uv run --group dev pytest -q -n 1 tests/test_feature_map.py tests/test_factory_park.py tests/test_skills.py tests/test_factory_docs.py 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -20
Exit: 0
Output:
    72:- **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Specified: `plugins/factory/README.md`. Depends on: `change`, `gate`.
    E       assert [375] == []
    E
    E         Left contains one more item: 375
    E         Use -v to get more diff
    E       assert '- [x] R<n> (person, direction): <their words, as they gave' in "---\nname: build\ndescription: Add one change to the factory's supervisor, this session — the spec-writer drafts a Ti...in its own.\n- Editing a review, verific
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    FAILED tests/test_factory_docs.py::test_the_build_skill_writes_directions_as_the_persons_line
    2 failed, 597 passed in 24.86s

### Call 105

Command:
    grep -n "def test_the_build_skill_writes_directions_as_the_persons_line" -A22 tests/test_factory_docs.py; sed -n 368,377p AGENTS.md
Exit: 0
Output:
    361-    the factory README, each name `round_check`."""
    362-    text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
    363-    example = text.split("\n[commands]\n", 1)[1].split("\n\n", 1)[0]
    364-    assert "\nround_check = " in example, example
    365-    questions = text.split("**Three commands, three questions.**", 1)[1].split("\n\n", 1)[0]
    366-    assert "round_check" in questions, questions
    367-    readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    368-    assert "round_check" in readme
    369-
    370-
    restart's (`read_upgrade()`); `move` moves a Tier 2 requirement to the spec's Verification by one
    fixed edit of `spec.md`, only on the person's blocking answer starting `move R<n> to Verification`,
    the spec itself its record (`move_spec()`), and `amend`, the second fixed edit, adds one numbered
    requirement, only on the person's blocking answer starting `add a requirement:`, marked `(added by
    D<n>)` (`amend_spec()`), so no agent edits an approved spec; `tell` is the person's write of
    `decisions.md` mid-run (a direction, or a finding's answer), which records a person's-write row in
    the records ledger first, so `session_edits()` reads a change chaining through those rows as the
    person's, never the agent's, and refuses inside an agent's session (`AGENT_SESSION_ENV`); every heavy step
    (a gate, `check`, `precheck`, `accept`, or an agent's each Bash call, per command by default,
    through the `CLAUDE_CODE_SHELL_PREFIX` wrapper `agent` gives the session and `command-run`, a

### Call 106

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("AGENTS.md"); s=p.read_text()
    a="""person's, never the agent's, and refuses inside an agent's session (`AGENT_SESSION_ENV`); every heavy step
    (a gate, `check`, `precheck`, `accept`, or an agent's each Bash call, per command by default,"""
    b="""person's, never the agent's, and refuses inside an agent's session (`AGENT_SESSION_ENV`); every
    heavy step (a gate, `check`, `precheck`, `accept`, or an agent's each Bash call, per command by default,"""
    assert s.count(a)==1; s=s.replace(a,b); p.write_text(s)
    p=Path("tests/test_factory_docs.py"); s=p.read_text()
    a='''    """273 R10: the build skill writes the person's words as their direction line and runs the
        step that sends them."""'''
    b='''    """273 R10, 378 R15: the build skill has the person's words written as their direction line,
        by `tell`, and runs the step that sends them."""'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    assert "- [x] R<n> (person, direction): <their words, as they gave" in skill
    '''
    b='''    assert "- [x] R<n> (person, direction): <their words>" in skill
    '''
    assert s.count(a)==1; s=s.replace(a,b); p.write_text(s)
    EOF
    awk 'length > 100 {print FILENAME": "FNR": "length}' AGENTS.md plugins/factory/README.md docs/REFERENCE.md docs/FEATURES.md | head
Exit: 0
Output:
    AGENTS.md: 12: 103
    AGENTS.md: 376: 104
    plugins/factory/README.md: 109: 159
    plugins/factory/README.md: 110: 101
    plugins/factory/README.md: 111: 104
    plugins/factory/README.md: 113: 103
    plugins/factory/README.md: 194: 121
    plugins/factory/README.md: 313: 170
    plugins/factory/README.md: 316: 122
    plugins/factory/README.md: 331: 115

### Call 107

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path(".sdlc/work/378-mid-run-findings/checks.md"); s=p.read_text()
    start=s.index("```sh\nfor f in"); end=s.index("```\n", start+6)+4
    toks=["--to direction","- FINDING:","add a requirement:","factory.py amend","a finding no person has seen","a requirement only the person adds"]
    parts=[]
    for f in ["plugins/factory/README.md","docs/REFERENCE.md"]:
        for t in toks:
            parts.append(f"tr -s '[:space:]' ' ' < {f} | grep -qF -- '{t}'")
    parts.append("tr -s '[:space:]' ' ' < AGENTS.md | grep -qF -- '`amend`, the second fixed edit'")
    parts.append("tr -s '[:space:]' ' ' < AGENTS.md | grep -qF -- \"\\`tell\\` is the person's write\"")
    block="```sh\n"+" && \\\n".join(parts)+"\n```\n"
    s=s[:start]+block+s[end:]
    p.write_text(s)
    EOF
    sed -n '/^## Docs name/,/^## REFERENCE/p' .sdlc/work/378-mid-run-findings/checks.md | tail -18
Exit: 0
Output:
    ```sh
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- '--to direction' && \
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- '- FINDING:' && \
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'add a requirement:' && \
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'factory.py amend' && \
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'a finding no person has seen' && \
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'a requirement only the person adds' && \
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- '--to direction' && \
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- '- FINDING:' && \
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'add a requirement:' && \
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'factory.py amend' && \
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'a finding no person has seen' && \
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'a requirement only the person adds' && \
    tr -s '[:space:]' ' ' < AGENTS.md | grep -qF -- '`amend`, the second fixed edit' && \
    tr -s '[:space:]' ' ' < AGENTS.md | grep -qF -- "\`tell\` is the person's write"
    ```

    ## REFERENCE drops the redundant version clause

### Call 108

Command:
    python3 -c "
    import re,subprocess,sys
    s=open('.sdlc/work/378-mid-run-findings/checks.md').read()
    for name,block in re.findall(r'^## (.+?)\n.*?\`\`\`sh\n(.*?)\`\`\`', s, re.S|re.M):
        r=subprocess.run(['sh','-c',block]); print(name, r.returncode)
        if r.returncode: sys.exit(1)
    "
Exit: 0
Output:
    Docs name directions, findings and the amendment 0
    REFERENCE drops the redundant version clause 0

### Call 109

Command:
    uv run --group dev ruff check plugins/factory/scripts scripts tests && uv run --group dev ruff format --check plugins/factory/scripts scripts tests
Exit: 1
Output:
    F841 Local variable `folder` is assigned to but never used
        --> tests/test_factory_loop.py:2386:5
         |
    2384 |     never `stop`, and the builder's `direct` prompt carries the words."""
    2385 |     root = _change(tmp_path, stage="build")
    2386 |     folder = root / ".sdlc" / "work" / NAME
         |     ^^^^^^
    2387 |     reply = "Built it.\n" + EVIDENCE
         |
    help: Remove assignment to unused variable `folder`
         |
    2385 |     root = _change(tmp_path, stage="build")
         -     folder = root / ".sdlc" / "work" / NAME
    2386 +     root / ".sdlc" / "work" / NAME
    2387 |     reply = "Built it.\n" + EVIDENCE
         |
    note: This is an unsafe fix and may change runtime behavior

    Found 10 errors.
    1 unsafe fix available with `--fix --unsafe-fixes`.

### Call 110

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def fix(path, pairs):
        p=Path(path); s=p.read_text()
        for a,b in pairs:
            assert s.count(a)==1, (path,a)
            s=s.replace(a,b)
        p.write_text(s)
    fix("plugins/factory/scripts/factory.py",[
    ("""    ` @ <version>`, starting `add a requirement:` with words after it. Each with `words`, those
        words. Only the person's add a requirement; `amend` and autopilot's holds ask for autopilot's.\"\"\"""",
    """    ` @ <version>`, starting `add a requirement:` with words after it. Each with `words`, those
        words. Only the person's add a requirement; `amend` and autopilot's holds ask for
        autopilot's.\"\"\""""),
    ("""    own children (216 R2), nor `MACHINE_HELD`, an agent's own hint (355 R7), nor
        `AGENT_SESSION_ENV`, which an agent's own commands get back (`session_marker()`, 378 R4); with `cpus`,
    ""","""    own children (216 R2), nor `MACHINE_HELD`, an agent's own hint (355 R7), nor
        `AGENT_SESSION_ENV`, which an agent's own commands get back (`session_marker()`, 378 R4); with
        `cpus`,
    """),
    ("""    markers = (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV, *ROUND_ENV, MACHINE_HELD, AGENT_SESSION_ENV)
    ""","""    markers = (
            AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV, *ROUND_ENV, MACHINE_HELD, AGENT_SESSION_ENV,
        )  # fmt: skip
    """),
    ("""            why = f"{ident_r} is in decisions.md already, in a line tell doesn't read: fix it by hand"
    ""","""            why = f"{ident_r} is in decisions.md already, in a line tell doesn't read: fix it"
    """),
    ])
    fix("scripts/factory_records.py",[
    ("""    one), or a file that won't read. A look or finding line is never listed, open or not, nor is any ticked
        line: superseded, settled, decided or autopilot's.""","""    one), or a file that won't read. A look or finding line is never listed, open or not, nor is
        any ticked line: superseded, settled, decided or autopilot's."""),
    ])
    fix("tests/test_autopilot.py",[
    ("""    line = "- [x] D2 (builder round 1, blocking): Add a requirement? → decided{}: add a requirement: X"
    ""","""    line = "- [x] D2 (builder round 1, blocking): Add one? → decided{}: add a requirement: X"
    """),
    ])
    fix("tests/test_factory_decisions.py",[
    ("""    assert ledger == "# Decisions\\n\\n- [x] R1 (person, direction): Keep the screen in this change.\\n"
    ""","""    assert ledger == (
            "# Decisions\\n\\n- [x] R1 (person, direction): Keep the screen in this change.\\n"
        )
    """),
    ])
    fix("tests/test_factory_docs.py",[
    ("""    blocking decision whose first option is `add a requirement:`, and keep the contradiction rule.\"\"\"""",
    """    blocking decision whose first option is `add a requirement:`, and keep the contradiction
        rule.\"\"\""""),
    ])
    fix("tests/test_factory_edits.py",[
    ("""    ledger.write_text(ledger.read_text(encoding="utf-8") + "- [x] R2 (person, direction): Ship it.\\n")
    ""","""    told = ledger.read_text(encoding="utf-8")
        ledger.write_text(told + "- [x] R2 (person, direction): Ship it.\\n", encoding="utf-8")
    """),
    ])
    fix("tests/test_factory_loop.py",[
    ("""    root = _change(tmp_path, stage="build")
        folder = root / ".sdlc" / "work" / NAME
        reply = "Built it.\\n" + EVIDENCE
    ""","""    root = _change(tmp_path, stage="build")
        reply = "Built it.\\n" + EVIDENCE
    """),
    ])
    EOF
    uv run --group dev ruff check plugins/factory/scripts scripts tests && uv run --group dev ruff format plugins/factory/scripts scripts tests && git status --short
Exit: 1
Output:
    E501 Line too long (104 > 100)
       --> scripts/factory_records.py:669:101
        |
    667 |     for an open box that won't read, a line for each open blocking line (ship's yes can't answer
    668 |     one), or a file that won't read. A look or finding line is never listed, open or not, nor is
    669 |     any ticked line: superseded, settled, decided or autopilot's. Empty with no ledger. Never raises."""
        |                                                                                                     ^^^^
    670 |     found: dict = {"assumed": [], "blocking": [], "problems": []}
    671 |     path = folder / LEDGER_FILE
        |

    Found 1 error.

### Call 111

Command:
    uv run --group dev ruff check plugins/factory/scripts scripts tests && uv run --group dev ruff format plugins/factory/scripts scripts tests && git status --short
Exit: 0
Output:
     M plugins/factory/prompts/common.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/decide/SKILL.md
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/prompts/direct.txt
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_agent.py
     M tests/test_factory_decisions.py
     M tests/test_factory_docs.py
     M tests/test_factory_edits.py
     M tests/test_factory_loop.py
     M tests/test_feature_map.py
     M tests/test_sdlc.py
    ?? .sdlc/work/378-mid-run-findings/
    [This command modified 1 file you've previously read: tests/test_factory_loop.py. Call Read before editing.]

### Call 112

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 378 2>&1 | tail -40
Exit: 0
Output:
            bad = _helper_findings(
                test_file.read_text(encoding="utf-8"), CONFTEST.read_text(encoding="utf-8")
            )
    >       assert bad == [], f"{test_file.name}: a portable test's helper names no encoding at {bad}"
    E       AssertionError: test_factory_edits.py: a portable test's helper names no encoding at ['_tell:214']
    E       assert ['_tell:214'] == []
    E
    E         Left contains one more item: '_tell:214'
    E         Use -v to get more diff

    tests/test_windows.py:476: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host2-told2]
    FAILED tests/test_windows.py::test_every_portable_test_names_its_encoding[test_factory_decisions.py]
    FAILED tests/test_windows.py::test_every_portable_test_names_its_encoding[test_factory_edits.py]
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_factory_decisions.py]
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_factory_edits.py]
    7 failed, 6212 passed, 62 skipped in 844.14s (0:14:04)

### Call 113

Command:
    awk 'length > 100 {print FILENAME": "FNR": "length": "$0}' AGENTS.md | head; uv run --group dev pytest -q -p no:xdist "tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait" tests/test_windows.py -k "encoding and (decisions or edits)" 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -30
Exit: 0
Output:
    E       AssertionError: test_factory_edits.py: text read or written with no encoding at [249]
    E       assert [249] == []
    E
    E         Left contains one more item: 249
    E         Use -v to get more diff
    E       AssertionError: test_factory_decisions.py: a portable test's helper names no encoding at ['_tell:2104']
    E       assert ['_tell:2104'] == []
    E
    E         Left contains one more item: '_tell:2104'
    E         Use -v to get more diff
    E       AssertionError: test_factory_edits.py: a portable test's helper names no encoding at ['_tell:214']
    E       assert ['_tell:214'] == []
    E
    E         Left contains one more item: '_tell:214'
    E         Use -v to get more diff
    FAILED tests/test_windows.py::test_every_portable_test_names_its_encoding[test_factory_decisions.py]
    FAILED tests/test_windows.py::test_every_portable_test_names_its_encoding[test_factory_edits.py]
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_factory_decisions.py]
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_factory_edits.py]
    4 failed, 257 deselected in 0.21s

### Call 114

Command:
    sed -n 2104p tests/test_factory_decisions.py; sed -n 2150p tests/test_factory_decisions.py; sed -n 214p tests/test_factory_edits.py; sed -n 249p tests/test_factory_edits.py; uv run --group dev pytest -q -p no:xdist "tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait" 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -20
Exit: 0
Output:
        path.write_text(words, encoding="utf-8")
        intent.write_text(intent.read_text().replace("stage: test", "stage: build"), encoding="utf-8")
        path.write_text(words, encoding="utf-8")
        assert "R1 (person, direction): Keep the screen." in (folder / "decisions.md").read_text()
    E       AssertionError: assert ('720000', '1200000') == ('420000', '900000')
    E
    E         At index 0 diff: '720000' != '420000'
    E         Use -v to get more diff
    E       AssertionError: assert ('420000', '1200000') == ('420000', '900000')
    E
    E         At index 1 diff: '1200000' != '900000'
    E         Use -v to get more diff
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host2-told2]
    2 failed, 1 passed in 1.15s

### Call 115

Command:
    env | grep -o "^BASH_[A-Z_]*TIMEOUT_MS=[0-9]*"; env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q -p no:xdist "tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait" 2>&1 | tail -1
Exit: 0
Output:
    BASH_DEFAULT_TIMEOUT_MS=420000
    BASH_MAX_TIMEOUT_MS=900000
    3 passed in 27.81s

### Call 116

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def fix(path, pairs):
        p=Path(path); s=p.read_text()
        for a,b in pairs:
            assert s.count(a)>=1, (path,a)
            s=s.replace(a,b)
        p.write_text(s)
    fix("tests/test_factory_decisions.py",[
    ('    path.write_text(words, encoding="utf-8")\n','    path.write_text(words, encoding="utf-8", newline="\\n")\n'),
    ('    intent.write_text(intent.read_text().replace("stage: test", "stage: build"), encoding="utf-8")\n',
     '    text = intent.read_text(encoding="utf-8").replace("stage: test", "stage: build")\n    intent.write_text(text, encoding="utf-8", newline="\\n")\n'),
    ])
    fix("tests/test_factory_edits.py",[
    ('    path.write_text(words, encoding="utf-8")\n','    path.write_text(words, encoding="utf-8", newline="\\n")\n'),
    ('    assert "R1 (person, direction): Keep the screen." in (folder / "decisions.md").read_text()\n',
     '    ledger = (folder / "decisions.md").read_text(encoding="utf-8")\n    assert "R1 (person, direction): Keep the screen." in ledger\n'),
    ])
    EOF
    uv run --group dev pytest -q -n 1 tests/test_windows.py tests/test_feature_map.py 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -20
Exit: 75
Output:
    378-mid-run-findings: the machine's slots stayed short for 301s, so the command didn't run

### Call 117

Command:
    grep -c 'newline="\\n")' tests/test_factory_edits.py
Exit: 75
Output:
    378-mid-run-findings: the machine's slots stayed short for 301s, so the command didn't run

### Call 118

Command:
    uv run --group dev pytest -q -n 1 tests/test_windows.py tests/test_feature_map.py tests/test_factory_decisions.py tests/test_factory_edits.py 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -20
Exit: 0
Output:
    418 passed in 68.82s (0:01:08)

### Call 119

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    401 files already formatted

### Call 120

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py tests/test_factory_edits.py tests/test_factory_loop.py tests/test_factory_agent.py tests/test_autopilot.py tests/test_board.py tests/test_sdlc.py tests/test_factory_docs.py tests/test_skills.py tests/test_feature_map.py tests/test_factory_park.py tests/test_prompts.py tests/test_modules.py tests/test_windows.py tests/test_records_ledger.py
Exit: 0
Output:
    ........................................................................ [ 48%]
    ........................................................................ [ 51%]
    ........................................................................ [ 54%]
    ........................................................................ [ 57%]
    ........................................................................ [ 60%]
    ........................................................................ [ 63%]
    ........................................................................ [ 66%]
    ........................................................................ [ 68%]
    ........................................................................ [ 71%]
    ........................................................................ [ 74%]
    ........................................................................ [ 77%]
    ........................................................................ [ 80%]
    ........................................................................ [ 83%]
    ........................................................................ [ 86%]
    ........................................................................ [ 89%]
    ........................................................................ [ 91%]
    ........................................................................ [ 94%]
    ........................................................................ [ 97%]
    ..........................................................               [100%]
    2452 passed, 54 skipped in 546.94s (0:09:06)

### Call 121

Command:
    claude plugin validate --strict .
Exit: 0
Output:
    Hosts not read for: hooks (1), skills (17)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/378-mid-run-findings. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    About these checks:

      ❯ This folder also holds a marketplace manifest. The plugin directory treats such a folder as a plugin, so these checks cover only the plugin in this folder. To check another plugin that the marketplace lists, run validate on that plugin'

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 122

Command:
    python3 -c "import re,subprocess,sys; s=open('.sdlc/work/378-mid-run-findings/checks.md').read(); rs=[subprocess.run(['sh','-c',b]).returncode for b in re.findall(r'\`\`\`sh\n(.*?)\`\`\`', s, re.S)]; print(rs); sys.exit(any(rs) or len(rs) != 2)"
Exit: 0
Output:
    [0, 0]

## Run 2

Session: f148fc23-136f-43e7-8f2c-0c55501366bf
Task: mend
Replaced: 720b9597381515c8

### Call 1

Command:
    env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q -p no:xdist "tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait"
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 5.83s

