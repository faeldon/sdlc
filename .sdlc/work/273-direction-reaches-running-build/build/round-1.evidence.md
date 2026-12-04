# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 87553fd7-a731-4093-a2ee-7fe13b098a25
Task: build

### Call 1

Command:
    ls .sdlc/work/273-direction-reaches-running-build && cat .sdlc/work/273-direction-reaches-running-build/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ./check.sh
    uv run --group dev pytest -q -n auto tests/test_factory_decisions.py tests/test_factory_agent.py tests/test_factory_loop.py tests/test_factory_park.py tests/test_factory_docs.py tests/test_autopilot.py tests/test_board.py tests/test_skills.
    uv run --quiet --script plugins/factory/scripts/factory.py verdicts <NNN> --head <head>
    ```

    Healthy: `check.sh` exits 0 (ruff, format, the suite, `claude plugin validate --strict`); the
    named files pass; `verdicts` on a change with an undelivered direction at a would-be `approve`
    prints `"next": "direct"`; `checks.md`'s *The docs name the direction step* exits 0 and leaves the
    tree unchanged.

    The person's: a real factory run in a host, a paid run. Give a direction mid-review (for
    example, "keep the screen in this change"), and check that:

    - the next `rework` prompt in `runs/` and the builder's report show it was followed;
    - `build/round-<N>.directed.md` names it;
    - the `decide` dialog never asks a question the ledger already answers.
    ?? .sdlc/work/273-direction-reaches-running-build/
    69797a0 Close 260-card-stop-one-line
    3e13c7b A board card says in one line what a stop needs, and keeps the raw problems folded
    5e48a3d Close 259-evidence-citable-commands

### Call 2

Command:
    ls plugins/factory plugins/factory/scripts plugins/factory/prompts 2>/dev/null; wc -l plugins/factory/scripts/*.py; ls plugins/factory/*/; ls .sdlc/work/273-direction-reaches-running-build/runs
Exit: 0
Output:
    plugins/factory/scripts/:
    autopilot.py
    factory.py
    landing.py
    run_state.py

    plugins/factory/skills/:
    autopilot
    build
    decide
    eval
    land
    review
    spec
    builder.sessions
    costs.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/273-direction-reaches-running-build/plugins/factory && grep -n "REVISION_RE\|RESTART_WORDS_RE\|def read_ledger\|LEDGER_RE\|def record_answer\|def _vouch\|RECORD_GLOBS\|def cmd_decisions\|by_alts\|PROMPT_PARTS\|TASK_PROMPTS\|TASK_STEP\|RESUMES\|ROUND_PURPOSE\|def _task\|check_line\|def restart_state\|^STEPS\|def answered\|answered.md\|def _prompt_file\|def cmd_agent" scripts/factory.py | head -120
Exit: 0
Output:
    5723:    for name in (*TASK_PROMPTS.get(task, ()), "common"):
    5738:    if values.keys() != PROMPT_PARTS[name][key]:
    5745:REVISION_RE = re.compile(r"^- \[x\] (R\d+) \(person, revise\): (.+?)\s*$")
    5752:        m = REVISION_RE.match(line)
    6075:    `ROUND_PURPOSE`'s tasks, `build` in the run's `first` round (a restart's or an upgrade's) and
    6085:    if task in ROUND_PURPOSE:
    6161:def check_line(folder: Path) -> str:
    6169:def _task(
    6186:    Every prompt the builder is sent ends with `check_line()`; the landing's add their own."""
    6195:    return f"{prompt}\n\n{check_line(folder)}", target, append
    6198:def _task_prompt(
    6210:    step = TASK_STEP.get(task)
    6474:            f"{prompt}\n\n{check_line(folder)}",
    6522:            head + main + "\n" + "\n".join(listed) + f"\n\n{check_line(folder)}",
    6550:            head + prompt_part("land-fix", "main", ask=ask) + f"\n\n{check_line(folder)}",
    6664:def cmd_agent(
    6741:    resumed = (role == "builder" and task in RESUMES) or bool(
    6774:    if task in LAND_TASK_STEP:
    6775:        _record_land(root, folder, LAND_TASK_STEP[task])
    7025:# This script, as the builder and the resolver are told to run its `check` (`check_line()`), and

### Call 4

Command:
    sed -n 1215,1300p scripts/factory.py && echo ------- && sed -n 2690,2770p scripts/factory.py
Exit: 0
Output:
        found = []
        lines = path.read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines):
            m = LEDGER_RE.match(line)
            if m:
                text, _, settled = m.group(5).partition(SETTLED)
                text, robot, answer = text.partition(DECIDED_AUTOPILOT)
                if not robot:
                    text, _, answer = text.partition(DECIDED)
                text, _, by = text.partition(SUPERSEDED)
                ticked, by, settled = m.group(1) == "x", by.strip() or None, settled.strip() or None
                options, why = sub_lines(lines[i + 1 :])
                look = m.group(4) == "look"
                current = look_current(folder, m.group(3), text.strip()) if look else True
                found.append(
                    {"id": m.group(2), "source": m.group(3), "kind": m.group(4), "text": text.strip()}
                    | {
                        "decided": ticked and not by and not settled,
                        "open": not ticked and current,
                        "answer": answer.strip() or None,

### Call 5

Command:
    sed -n 2770,2790p scripts/factory.py && echo ----- && sed -n 2950,3140p scripts/factory.py
Exit: 0
Output:
            if entry is not None:
                fill(entry, said["options"], said["chose"])
        # Each look reason of the current decision, once for its round: a restart's new decision files
        # its own, whatever its words, so an old acknowledgement never answers a new build.
        source = f"approver round {newest_round(folder)}"
        filed = {(d["source"], d["text"]) for d in ledger if d["kind"] == "look"}
        for reason in escalation_reasons(folder):
            if reason["kind"] != "look" or (source, reason["text"]) in filed:
                continue
            filed.add((source, reason["text"]))
            added.append(f"D{len(ledger) + 1}")
            ledger.append(
                {"id": added[-1], "source": source, "kind": "look", "text": reason["text"]}
                | {"decided": False, "open": True, "answer": None, "current": True}
                | {"superseded_by": None, "settled": None, "options": [], "why": None}
            )
            new_lines.append(f"- [ ] {added[-1]} ({source}, look): {reason['text']}\n")
        if new_lines or marks or fills:
            path = folder / "decisions.md"
            body = path.read_text(encoding="utf-8") if path.is_file() else "# Decisions\n\n"

### Call 6

Command:
    sed -n 3140,3200p scripts/factory.py && grep -n "def raised_decisions" -A40 scripts/factory.py | head -60
Exit: 0
Output:
    2845-            if m:
    2846-                more, taken = question_lines(line, lines[i + 1 :])
    2847-                text, rest = " ".join([m.group(2), *more]), lines[i + 1 + taken :]
    2848-                found.append((source, m.group(1), text, *sub_lines(rest), m.group(2)))
    2849-    return found
    2850-
    2851-
    2852-def unwrapped(line: str) -> str:
    2853-    """`line` with the one pair of backticks `WRAPPED_RE` finds taken off, the backticks inside it
    2854-    kept; else `line` as it is. `factory_records.py` holds a copy, pinned by a test."""
    2855-    m = WRAPPED_RE.match(line)
    2856-    if not m:
    2857-        return line
    2858-    return m.group(1) + (m.group(2) if m.group(2) is not None else m.group(3) + m.group(4))
    2859-
    2860-
    2861-def approver_weighing(
    2862-    folder: Path,
    2863-) -> tuple[list[tuple[str, str]], dict[str, dict], dict[str, str]]:
    2864-    """What the current `decision.md` says of the open defaults, never an archived one: each

### Call 7

Command:
    cat scripts/run_state.py
Exit: 0
Output:
    def read_gate(folder: Path, n: int) -> dict | None:
        """`build/round-<N>.gate.md` as its attempts, oldest first, each its verdict and the build it
        ran on, or None when the gate never ran on round `n`."""
        return factory.read_gate_file(factory.gate_path(folder, n))


    def _gate_state(root: Path, folder: Path, built: int) -> tuple[dict | None, str | None]:
        """The gate as it stands for round `built`'s build, or None and why there is no gate: the
        command, its fails so far this round, and the last attempt's verdict when it ran on this
        build exactly (`current`), else None, which calls for a fresh attempt."""
        base = factory._base(root)
        command = factory._base_check(root, base) if base else None
        if command is None:
            return None, "the base branch's .sdlc/config.toml has no [commands] check"
        record = read_gate(folder, built) or {"attempts": [], "fails": 0}
        last = record["attempts"][-1] if record["attempts"] else None
        now = factory.build_hash(folder, built)
        current = last["verdict"] if last and last["build"] == now else None
        out = {"command": command, "round": built, "fails": record["fails"], "current": current}
        return out | {"exit": last["exit"] if last else None}, None

### Call 8

Command:
    sed -n 5520,5760p scripts/factory.py
Exit: 0
Output:
    # The person's words for a revised spec draft, written to `decisions.md` before the run's gate:
    # the only way free text reaches an agent session, never through a shell argument.
    REVISION_RE = re.compile(r"^- \[x\] (R\d+) \(person, revise\): (.+?)\s*$")


    def read_revision(folder: Path, ident: str) -> str | None:
        """The person's words for revision `ident` (`R1`) in `decisions.md`, or None."""
        path = folder / "decisions.md"
        for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
            m = REVISION_RE.match(line)
            if m and m.group(1) == ident:
                return m.group(2)
        return None


    # Where a spec-writer's reply is filed: the draft, cut from its questions, each whole.
    SPEC_DRAFT = Path("runs") / "spec-draft.md"
    SPEC_QUESTIONS = Path("runs") / "spec-questions.md"

### Call 9

Command:
    sed -n 6060,6480p scripts/factory.py
Exit: 0
Output:
            files = _conflicted(root)
            if not files:
                return "no conflicted file: run resolve first"
            prompt = prompt_part("resolve", "main", files=", ".join(files))
            if INBOX.as_posix() in files:
                text = (folder / "intent.md").read_text(encoding="utf-8")
                ids = [*frontmatter_ids(text, "idea"), *frontmatter_ids(text, "fixes")]
                gone = [*ids, *named_nits(root, folder)]
                if gone:
                    prompt += " " + prompt_part(
                        "resolve", "gone", gone=", ".join(dict.fromkeys(gone)), inbox=INBOX.as_posix()
                    )
            return (
                f"{prompt}\n\n{check_line(folder)}",
                folder / "build" / f"land-{n}.md",
                False,
            )
        if task == "train-resolve":
            files = _conflicted(root)
            if not files:

### Call 10

Command:
    sed -n 6660,7030p scripts/factory.py
Exit: 0
Output:
    # ---------------------------------------------------------------- landing, through sdlc's own code
    #
    # `/sdlc-factory:land` lands a batch of ready changes as a train: each one shipped and committed,
    # stacked on the one before it, gated once at the tip, and closed, by `sdlc.py`'s own `ship` and
    # `close`, never a copy of them (the train's own rebase stacks; `base` is `fresh`'s, before a run).
    # The two plugins always release as one version, so the `sdlc.py` this runs is the one of
    # its own version, beside it: the clone's, read in place, or the marketplace cache's. It is run,
    # never imported, and only for landing. The batch's one gate passes itself when no change in it
    # carries a risk signal (`land-check`), recorded on each change's commit as `Sdlc-Landed: by=auto`.

    FACTORY_ROOT = Path(__file__).resolve().parents[1]
    # Where every agent's prompt is read from (`_prompt_file()`): the plugin's own, never a host's.
    PROMPTS_DIR = FACTORY_ROOT / "prompts"
    # This script, as the builder and the resolver are told to run its `check` (`check_line()`), and
    # as the train runs each step (`landing.py`'s `_run_one()`).
    FACTORY_SCRIPT = Path(__file__).resolve()
    SDLC_TIMEOUT = 3600
    # The environment a landing step runs `sdlc.py` in: without a flag that would stop close handing
    # itself to the main checkout's script, or ship to the change's own, and without this session's

### Call 11

Command:
    sed -n 4070,4160p scripts/factory.py; grep -n "def _rounds_at_depth" -A80 scripts/factory.py | grep -n "answered\|restart\|upgrade" ; grep -rn "RECORD_GLOBS\|answered.md" ../../scripts/*.py ../../tests/*.py | head -20
Exit: 0
Output:
    29:1814-    restart = run["restart"]
    30:1815-    first = max(restart["round"] if restart else 1, upgrade["round"] if upgrade else 1)
    32:1817-    run["answered"] = {}
    36:1821-            run["answered"][n] = reading
    68:1853-    run's first round (the newer of the newest restart's and the upgrade's, as
    71:1856-    restarts, upgrade = read_restarts(folder)[0], read_upgrade(folder)[0]
    72:1857-    first = max([1] + [r["round"] for r in restarts[-1:]] + ([upgrade["round"]] if upgrade else []))
    ../../tests/test_factory_agent.py:1187:    record = folder / "build" / "round-2.answered.md"
    ../../tests/test_factory_agent.py:1211:    assert factory.vouched(root, folder, folder / "build" / "round-2.answered.md")
    ../../tests/test_factory_agent.py:1222:    assert not (folder / "build" / "round-2.answered.md").exists()
    ../../tests/test_factory_agent.py:1227:    record = folder / "build" / "round-2.answered.md"
    ../../tests/test_factory_agent.py:1284:    record = folder / "build" / "round-2.answered.md"
    ../../tests/test_factory_agent.py:1287:    kept = [x for x in ledger.read_text(encoding="utf-8").splitlines() if ".answered.md" not in x]
    ../../tests/test_evidence_record.py:345:    assert "build/*.evidence.md" in factory.RECORD_GLOBS
    ../../tests/test_evidence_record.py:787:    assert "build/round-*.answered.md" in factory.RECORD_GLOBS
    ../../tests/test_evidence_record.py:794:    record = folder / "build" / "round-2.answered.md"
    ../../tests/test_evidence_record.py:796:    assert factory.landing.forged_records(root, folder) == ["build/round-2.answered.md"]
    ../../tests/test_factory_depth.py:769:    (folder / "build" / "round-2.answered.md").unlink()
    ../../tests/test_factory_loop.py:1927:    record = folder / "build" / "round-2.answered.md"
    ../../tests/test_factory_loop.py:2081:    assert "round-<N>.answered.md" in text and "ANSWER_DELTA_PATHS" in text

### Call 12

Command:
    cd <path-to-clone>/.claude/worktrees/273-direction-reaches-running-build && sed -n 1,140p tests/test_factory_agent.py
Exit: 0
Output:
        (root / ".sdlc" / "factory.toml").write_text('mode = "acceptEdits"\n', encoding="utf-8")
        assert factory.load_config(root)[1] == []


    def test_models_are_the_base_branch_s_even_for_an_older_worktree(tmp_path, capsys, claude) -> None:
        """Bug 2026-11-18-41: a `[models]` entry committed on the base branch after a change's
        worktree was made reaches that change's `start` and its agents; one in the change's own
        checkout changes nothing, and says so."""
        root, tree = _from_main(tmp_path)
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "factory.toml").write_text(
            '[models]\nbuilder = "fable"\ndesigner = "opus"\n', encoding="utf-8"
        )
        _git(root, "add", ".sdlc/factory.toml")
        _git(root, "commit", "-q", "-m", "models")
        cfg, warnings = factory.load_config(tree)
        assert any("unknown role 'designer'" in w for w in warnings), "the base's entries are checked"
        assert not (tree / ".sdlc" / "factory.toml").exists(), "the worktree predates it"
        _, out = _run(capsys, factory.cmd_start, tree, "008", "build")
        assert {out["models_at"][d]["builder"] for d in ("light", "full")} == {"fable"}

### Call 13

Command:
    sed -n 1140,1300p tests/test_factory_agent.py; grep -n "^def \|^    def " tests/factory_helpers.py
Exit: 0
Output:
    144:def _verdicts(root, capsys, head=None) -> dict:
    151:def _record(root, capsys, head: str) -> tuple[int, dict]:
    155:def _head(root: Path) -> str:
    165:def _touch(root: Path, path: str) -> None:
    170:def _report(root: Path, n: int, text: str) -> None:
    180:def _from_main(tmp_path: Path, stage: str = "design") -> tuple[Path, Path]:
    195:def _on_main(root: Path, factory_toml: str) -> None:
    208:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    220:def _gate(root, capsys) -> tuple[int, dict]:
    224:def _fixed(root: Path, n: int = 1) -> None:
    233:def _step(root: Path) -> Path:
    237:def _fields(root: Path) -> dict:
    251:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    261:def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    271:def _commit_on_main(root: Path, name: str, text: str) -> None:
    277:def _files(folder: Path) -> dict[str, bytes]:
    300:def _tier1_run(
    315:def _upgraded(root: Path, folder: Path, n: int = 2) -> None:
    372:def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:
    386:    def session(argv, cwd):

### Call 14

Command:
    sed -n 50,400p tests/factory_helpers.py
Exit: 0
Output:
        _touch(root, "src/a.py")
        _build_report(root, 1)
        _run(capsys, factory.cmd_snapshot, root, "008", 1)
        for role in _verdicts(root, capsys)["missing"]:
            _review(root, 1, role, "VERDICT: PASS")
        (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")

        def session(argv, cwd):
            for p in paths:
                (root / p).parent.mkdir(parents=True, exist_ok=True)
                (root / p).write_text("answered\n", encoding="utf-8")
            return 0, ["Answered it.\n" + EVIDENCE], None, None

        monkeypatch.setattr(factory, "_claude", session)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
        assert code == 0 and out["answered"], out
        _run(capsys, factory.cmd_snapshot, root, "008", 2)
        return folder

### Call 15

Command:
    grep -n "\"decided\"\|'decided'\|\bAT\b = \|^AT\b" scripts/board.py scripts/factory_records.py scripts/sdlc.py | head -30; grep -n "can't take the step\|def _step_for\|\"decided\"\|STEPS" plugins/factory/scripts/autopilot.py | head -30; grep -n "def answer_round" -A60 plugins/factory/scripts/factory.py | grep -n "report\|digest"
Exit: 0
Output:
    scripts/board.py:77:AT = {
    13:only the commands `AUTOPILOT_STEPS` names, through `run_step()`, which the tests stand in for. It
    82:# The commands the loop runs for each step `verdicts` names, and no others (R14), as `RUN_STEPS`
    87:AUTOPILOT_STEPS = {
    103:    "decided": (("agent", "{num}", "--task", "decided", "--decision", "{decision}"),),
    680:    """`AUTOPILOT_STEPS[step]` filled, one argv a template; a `{role}` template once a role."""
    682:    for template in AUTOPILOT_STEPS[step]:
    739:    names in `AUTOPILOT_STEPS`; a `decide` answered as autopilot (R17), a `done` finished at
    771:    if nxt not in AUTOPILOT_STEPS:
    772:        return {**out, "hold": f"the loop can't take the step {nxt!r}"}
    804:            results += run_all(main, commands("decided", num=num, decision=ident), tree)
    16:1301-    list, the first rule that fails its `why`: the record vouched and bearing out the report as it
    29:1314-    report = folder / "build" / f"round-{n}.md"
    30:1315-    text = report.read_text(encoding="utf-8") if report.is_file() else None
    38:1323-    borne = bool(record) and text is not None and record["report"] == _record_digest(text)
    40:1325-        why = f"round {n}'s report holds work besides the answer"

### Call 16

Command:
    sed -n 60,110p scripts/board.py; sed -n 735,800p plugins/factory/scripts/autopilot.py; grep -n "def test_autopilot_holds\|can't take the step" tests/test_autopilot.py | head; grep -n "def test_.*AT\b\|board.AT\|def test_a_.*sits" tests/test_board.py | head
Exit: 0
Output:
        main: Path, name: str, tree: Path, num: str, ids: list[str], carry_on: bool
    ) -> dict:
        """Each open ledger line in `ids` answered as autopilot (`answer --by autopilot`), each a call
        with its text, options and why, then, for a blocking line (`carry_on`), the builder told the
        answer (`agent --task decided`). A line the script won't answer holds the change."""
        folder = tree / factory.work_rel(tree) / name
        by_id = {d["id"]: d for d in factory.read_ledger(folder)}
        results, calls = [], []
        for ident in ids:
            result = run_step(main, commands("answer", num=num, decision=ident)[0], tree)
            results.append(result)
            if why := _failed(result):
                return {"results": results, "calls": calls, "hold": f"{ident}: {why}"}
            d = by_id.get(ident) or {}
            calls.append({"kind": d.get("kind"), "change": name, "id": ident, "text": d.get("text"),
    311:def test_autopilot_holds_a_change_with_a_person_step(tmp_path, monkeypatch) -> None:
    2018:def test_a_column_subtitle_sits_under_its_heading() -> None:
    3078:def test_a_recheck_after_the_commit_sits_after_the_gate(repo) -> None:
    3476:def test_a_parked_card_sits_at_the_gate_and_moves_to_needs_you_past_its_deadline(repo) -> None:
    3654:def test_a_ship_under_way_sits_under_landing(repo, monkeypatch, capsys) -> None:

### Call 17

Command:
    grep -n "AT\[\|AT.get\|LABEL\b\|_LABEL\|\"fixing\"\|parked.*label\|label" scripts/board.py | head -30; grep -n "def build_step\|build_step(" tests/test_autopilot.py | head -5; sed -n 280,340p tests/test_autopilot.py
Exit: 0
Output:
        ]  # fmt: skip
        outs = {"land-check": {"batch": batch}, "train": {"landed": [plain]}}
        calls: list[list[str]] = []

        def step(main, argv, cwd):
            calls.append(list(argv))
            return {"argv": list(argv), "code": 0, "out": outs.get(argv[0], {}), "said": ""}

        monkeypatch.setattr(ap, "run_step", step)
        got = ap.land_batch(tmp_path, state, [stepped, plain])
        assert got["held"] == {
            stepped: "a person's step is in it: only the person runs or confirms it"
        }, got["held"]
        begun = next(c for c in calls if c[:2] == ["train", "--begin"])
        assert "008" not in begun and "009" in begun, begun
        assert got["landed"] == [plain]


    def test_change_risk_weighs_pushed_and_stacked() -> None:
        """R26: each landed change's kinds at their weights, each kind once, `impact` at 3 only for a

### Call 18

Command:
    grep -n "build_step" tests/test_autopilot.py | head -5; sed -n 545,600p scripts/board.py; grep -n "test_a_parked_card\|def repo\b\|def _factory_card\|AT\b" tests/test_board.py | head
Exit: 0
Output:
        found = (history or {}).get(f"{key}/{entry['tier']}") if running else None
        typical = found["seconds"] if found else None
        fraction = None
        if typical and elapsed is not None:
            fraction = round(min(elapsed / typical, CAP), 3)
        return {
            "kind": "build", "steps": steps, "round": rnd, "limit": rec["limit"], "step": step,
            "paused": paused, "stopped": False, "problems": [], "moves": None, "early": early,
            "elapsed": elapsed, "typical": typical if fraction is not None else None,
            "fraction": fraction, "samples": found["samples"] if fraction is not None else None,
            "plan": None,
        }  # fmt: skip
    88:def repo(tmp_path: Path) -> Path:
    2413:    assert set(board.LAND_AT) == set(factory.LAND_STEPS)
    2473:    fd = os.open(_run_lock_path(root), os.O_RDWR | os.O_CREAT, 0o644)
    3074:    assert set(board.LAND_AT) == set(factory.LAND_STEPS)
    3139:    assert set(sdlc.factory_records.LAND_STEPS) == set(board.LAND_AT)
    3391:    assert "arbitrate" in board.LAND_TIMED and "verify" not in board.LAND_AT
    3476:def test_a_parked_card_sits_at_the_gate_and_moves_to_needs_you_past_its_deadline(repo) -> None:
    3733:    fd = os.open(_common(root) / factory.AUTOPILOT_RUN_LOCK, os.O_RDWR | os.O_CREAT, 0o644)

### Call 19

Command:
    sed -n 3476,3520p tests/test_board.py; sed -n 1009,1060p tests/test_autopilot.py
Exit: 0
Output:
    def test_landing_waits_for_a_nearly_ready_change() -> None:
        """R15: a batch doesn't begin while a change still building sits at `approve` inside the
        wait, unless the ready ones already fill `land.batch`; with nothing nearly ready it begins."""
        assert ap.landing_due(_landing_state(60), 5) == [], "waits for 009"
        assert ap.landing_due(_landing_state(None), 5) == ["001-r"]
        assert ap.landing_due(_landing_state(60, ready=2), 2) == ["001-r", "002-r"], "a full batch"
        far = _landing_state(None)
        far["changes"]["009-b"] = {"place": "building", "reading": {"next": "build", "round": 1,
                                                                    "limit": 3}}  # fmt: skip
        assert ap.landing_due(far, 5) == ["001-r"], "a change far from ready isn't waited for"


    def test_landing_does_not_wait_past_the_wait() -> None:
        """R15: once the nearly ready change has been so for longer than `[autopilot] wait`, the
        batch begins without it."""
        assert ap.landing_due(_landing_state(31 * 60), 5) == ["001-r"]
        assert ap.landing_due(_landing_state(29 * 60), 5) == []


    def test_cancel_stops_between_steps_and_a_rerun_resumes(tmp_path, capsys, monkeypatch) -> None:

### Call 20

Command:
    sed -n 1,60p tests/test_factory_decisions.py; grep -n "^def test" tests/test_factory_decisions.py | head -50; grep -n "by_alts\|reworded\|same options" tests/test_factory_decisions.py | head
Exit: 0
Output:
    902:def test_start_refuses_a_ready_or_unreadable_test_change(tmp_path, capsys) -> None:
    922:def test_restart_keeps_the_decision_as_history(tmp_path, capsys) -> None:
    938:def test_restart_numbers_archives_from_one_and_never_overwrites(tmp_path, capsys) -> None:
    960:def test_restart_refuses_to_overwrite_an_archive(tmp_path, capsys, monkeypatch) -> None:
    971:def test_restart_moves_no_head(tmp_path, capsys) -> None:
    983:def test_restart_refuses_what_start_refuses(tmp_path, capsys) -> None:
    996:def test_a_restart_cut_short_finishes_on_rerun(tmp_path, capsys) -> None:
    1012:def test_restart_then_verdicts_builds_round_r(tmp_path, capsys, claude) -> None:
    1029:def test_the_restart_prompt_carries_the_escalation(tmp_path, capsys, claude) -> None:
    1060:def test_the_restart_prompt_carries_the_persons_words(tmp_path, capsys, claude) -> None:
    1081:def test_the_round_limit_counts_from_the_restart(tmp_path, capsys) -> None:
    1097:def test_a_restarted_light_run_stays_light_and_a_full_one_stays_full(tmp_path, capsys) -> None:
    1123:def test_a_restart_round_gets_its_own_gate_fixes(tmp_path, capsys) -> None:
    1146:def test_a_bad_restart_record_stops_the_run(tmp_path, capsys, record, problem) -> None:
    1157:def test_a_restarted_change_is_not_ready(tmp_path, capsys) -> None:
    278:    "- DECISION: [default] I reworded more than R7 and R9 list:\n"
    289:    'I reworded more than R7 and R9 list: "gate" meaning a yes became approval; NOTICE lists '
    319:    first = "- [ ] D1 (builder round 1, default): I reworded more than R7 and R9 list:\n"
    329:def test_a_decision_reworded_with_the_same_alternatives_lands_once(tmp_path, capsys) -> None:
    350:    """193 (nit 2026-11-20-1; nit 2026-11-20-10, one case a test): reworded, from another round,

### Call 21

Command:
    sed -n 325,360p tests/test_factory_decisions.py
Exit: 0
Output:
        "rnd, again",
        [
            (2, PAGING.replace("at 50?", "at 50, one screen?")),
            (1, PAGING.replace("at 50?", "at 50 again?").replace("100 —", "25 —")),
            (1, PAGING.replace("[default] Page", "[blocking] Page").replace("at 50?", "at 50 or not?")),
        ],
        ids=["another-source", "other-alternatives", "another-kind"],
    )
    def test_a_decision_raised_again_otherwise_is_another(tmp_path, capsys, rnd, again) -> None:
        """193 (nit 2026-11-20-1; nit 2026-11-20-10, one case a test): reworded, from another round,
        with other alternatives or as another kind, it is another decision."""
        root = _change(tmp_path)
        _build_report(root, 1, PAGING)
        assert _run(capsys, factory.cmd_decisions, root, "008")[1]["added"] == ["D1"]
        _build_report(root, rnd, again)
        assert _run(capsys, factory.cmd_decisions, root, "008")[1]["added"] == ["D2"]


    def test_options_fill_a_bare_line_once(tmp_path, capsys) -> None:
        """137 R3: a later raise of the same text with options fills a bare line; a line that has

### Call 22

Command:
    grep -n "^PAGING\|^def _ledger_text" -A8 tests/test_factory_decisions.py | head -30
Exit: 0
Output:
    226-    "  - OPTION: 100 — fewer pages; a slower first paint\n"
    227-    "  - WHY: the spec's list view shows 50\n"
    228-)
    229:PAGING_LEDGER = (
    230-    "- [ ] D1 (builder round 1, default): Page the drafts list at 50?\n"
    231-    "  - OPTION: 50 — one screen's worth; long lists need a second page\n"
    232-    "  - OPTION: 100 — fewer pages; a slower first paint\n"
    233-    "  - WHY: the spec's list view shows 50\n"
    234-)
    235-
    236-
    237:def _ledger_text(root: Path) -> str:
    238-    return (root / ".sdlc" / "work" / NAME / "decisions.md").read_text(encoding="utf-8")
    239-
    240-
    241-def test_a_defaults_alternatives_reach_the_ledger_under_its_line(tmp_path, capsys) -> None:
    242-    """137 R1: the OPTION and WHY lines after a DECISION line are filed under its ledger line,
    243-    indented two spaces, in the reply's order; the line after them is no part of it."""
    244-    root = _change(tmp_path)
    245-    _build_report(root, 1, PAGING, "Then the next slice.\n  - OPTION: stray — not a decision's\n")

### Call 23

Command:
    cat >> tests/test_factory_decisions.py <<'EOF'


    # ---------------------------------------------------------------- a person's direction (273)


    DIRECTED_LEDGER = (
        "# Decisions\n\n"
        "- [x] R1 (person, revise): tighten the spec's R2\n"
        "- [x] D1 (builder round 1, blocking): Keep drafts? → decided: 30 days\n"
        "- [x] R2 (person, direction): keep the screen in this change, build it in mock mode\n"
        "- [x] R3 (person, direction): name the flag `mock`\n"
    )


    @pytest.mark.portable
    def test_a_direction_line_is_read_and_never_a_ledger_entry(tmp_path, capsys) -> None:
        """273 R1: a `(person, direction)` line is read by `read_directions()`, in order, and is no
        ledger entry: `read_ledger()` lists none, and `decisions` writes no `D` line for one."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decisions.md").write_text(DIRECTED_LEDGER, encoding="utf-8")
        assert factory.read_directions(folder) == [
            {"id": "R2", "words": "keep the screen in this change, build it in mock mode"},
            {"id": "R3", "words": "name the flag `mock`"},
        ]
        assert [d["id"] for d in factory.read_ledger(folder)] == ["D1"]
        _build_report(root, 1)
        code, out = _run(capsys, factory.cmd_decisions, root, "008")
        assert code == 0 and out["added"] == [] and out["pending"] == []
        assert _ledger_text(root) == DIRECTED_LEDGER
        assert factory.read_directions(root / "nowhere") == []


    DECIDED_PAGING = (
        "# Decisions\n\n"
        + PAGING_LEDGER.replace("- [ ] D1", "- [x] D1").replace("at 50?", "at 50? → decided: 50")
    )


    @pytest.mark.portable
    def test_an_answered_decision_raised_again_is_not_filed(tmp_path, capsys) -> None:
        """273 R5: a builder's round-2 raise, reworded, with the same options and why as a decided
        round-1 builder line, files nothing and is named in `reraised`; the line that raised it is
        never a re-raise of itself."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _build_report(root, 1, PAGING)
        (folder / "decisions.md").write_text(DECIDED_PAGING, encoding="utf-8")
        _round(root, 1)
        code, out = _run(capsys, factory.cmd_decisions, root, "008")
        assert code == 0 and out["reraised"] == [], "round 1's own raise is the line itself"
        again = PAGING.replace("[default] Page the drafts list at 50?", "[blocking] Page at 50?")
        _build_report(root, 2, again.replace("[blocking]", "[default]"))
        code, out = _run(capsys, factory.cmd_decisions, root, "008")
        assert code == 0 and out["added"] == [], out
        assert out["reraised"] == [{"id": "D1", "source": "builder round 2"}]
        assert out["pending"] == [] and out["assumed"] == []
        assert _ledger_text(root) == DECIDED_PAGING
        # The same words again, word for word, are a re-raise too.
        _build_report(root, 2, PAGING)
        _, out = _run(capsys, factory.cmd_decisions, root, "008")
        assert out["reraised"] == [{"id": "D1", "source": "builder round 2"}]
        # As another kind it is another decision: the person is asked.
        _build_report(root, 2, again)
        _, out = _run(capsys, factory.cmd_decisions, root, "008")
        assert out["added"] == ["D2"] and out["reraised"] == []


    @pytest.mark.portable
    def test_a_reraise_matches_only_its_own_raiser(tmp_path, capsys) -> None:
        """273 R5: a reviewer's raise with a builder's decided line's options is its own question."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _build_report(root, 1, PAGING)
        (folder / "decisions.md").write_text(DECIDED_PAGING, encoding="utf-8")
        _round(root, 1)
        review = folder / "reviews" / "round-1" / "code.md"
        reworded = PAGING.replace("at 50?", "at 50, one screen?")
        review.write_text(review.read_text(encoding="utf-8") + reworded, encoding="utf-8")
        code, out = _run(capsys, factory.cmd_decisions, root, "008")
        assert code == 0 and out["added"] == ["D2"] and out["reraised"] == []
        # An open line is no answer: a builder's later raise of it is matched as before, by source.
        assert factory.reraise_of(
            factory.read_ledger(folder), "builder round 3", "default", "Other?", "Other?",
            [{"option": "a", "notes": "x"}, {"option": "b", "notes": "y"}], None,
        ) is None  # fmt: skip
    EOF
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "direction_line or raised_again_is_not or own_raiser" 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_a_direction_line_is_read_and_never_a_ledger_entry
    FAILED tests/test_factory_decisions.py::test_an_answered_decision_raised_again_is_not_filed
    FAILED tests/test_factory_decisions.py::test_a_reraise_matches_only_its_own_raiser
    3 failed, 112 deselected in 3.13s

### Call 24

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "direction_line" 2>&1 | grep -m3 "Error"
Exit: 0
Output:
    E       AttributeError: module 'factory_under_test' has no attribute 'read_directions'. Did you mean: 'read_decision'?
    tests/test_factory_decisions.py:1748: AttributeError

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''# Where a spec-writer's reply is filed: the draft, cut from its questions, each whole.'''
    new = '''# The person's direction for a running build (273 R1), written to `decisions.md` by the build
    # skill from their own words, in the `R` id space `revise`, `restart` and `fix` share: never a
    # ledger entry (`LEDGER_RE` reads `D` lines alone), and never on a command line.
    DIRECTION_RE = re.compile(r"^- \\[x\\] (R\\d+) \\(person, direction\\): (.+?)\\s*$")


    def read_directions(folder: Path) -> list[dict]:
        """The person's directions in `decisions.md`, in the file's order, each `{"id", "words"}`."""
        path = folder / "decisions.md"
        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        return [{"id": m.group(1), "words": m.group(2)} for m in map(DIRECTION_RE.match, lines) if m]


    # Where a spec-writer's reply is filed: the draft, cut from its questions, each whole.'''
    assert s.count(old) == 1
    s = s.replace(old, new)

    old = '''def cmd_decisions(root: Path, ident: str) -> int:'''
    new = '''def raiser(source: str) -> str:
        """The role a ledger line's `source` names, its round dropped: `builder round 3` is
        `builder`, `approver round 2` `approver`."""
        return source.rsplit(" round ", 1)[0]


    def reraise_of(
        ledger: list[dict], source: str, kind: str, text: str, first: str,
        options: list[dict], why: str | None,
    ) -> dict | None:  # fmt: skip
        """The decided line (the person's or autopilot's) a raise asks again (273 R5), or None: one
        from the same raiser role (`raiser()`), of the same kind, holding the raise's text or first
        line, or, with two options or more, its options and why. The raise that filed the line, its
        own source and text, is never one."""
        alts = tuple((o["option"], o["notes"]) for o in options)
        for d in ledger:
            if not d["decided"] or d["kind"] != kind or raiser(d["source"]) != raiser(source):
                continue
            worded = d["text"] in (text, first)
            if worded and d["source"] == source:
                continue
            same = len(options) >= 2 and alts == tuple((o["option"], o["notes"]) for o in d["options"])
            if worded or (same and why == d["why"]):
                return d
        return None


    def cmd_decisions(root: Path, ident: str) -> int:'''
    assert s.count(old) == 1
    s = s.replace(old, new)

    old = '''    added, new_lines, marks, unmarked, fills = [], [], {}, [], {}
    '''
    new = '''    added, new_lines, marks, unmarked, fills, reraised = [], [], {}, [], {}, []
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)

    old = '''        alone = SUPERSEDES_RE.match(first) if named else None
            known = by_text.get(text) or by_text.get(alone.group(2) if alone else first)
    '''
    new = '''        alone = SUPERSEDES_RE.match(first) if named else None
            # A question the person already answered, asked again by its raiser: filed as nothing,
            # and the builder told the answer (273 R5, R6).
            again = reraise_of(ledger, source, kind, text, alone.group(2) if alone else first,
                               options, why)  # fmt: skip
            if again is not None:
                reraised.append({"id": again["id"], "source": source})
                continue
            known = by_text.get(text) or by_text.get(alone.group(2) if alone else first)
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)

    old = '''        | {"settled": settled, "unsettled": unsettled, "bare": bare}
        )


    @command(
        "decisions",'''
    new = '''        | {"settled": settled, "unsettled": unsettled, "bare": bare, "reraised": reraised}
        )


    @command(
        "decisions",'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "direction_line or raised_again_is_not or own_raiser" 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 112 deselected in 0.54s

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''    whose earlier reply is gone. A raise's alternatives (`sub_lines()`) are filed under its new
        line.'''
    new = '''    whose earlier reply is gone. A raise asking again a line the person or autopilot decided
        (`reraise_of()`: the same raiser role in any round) is filed as nothing and listed in
        `reraised`, `{"id", "source"}` (273 R5). A raise's alternatives (`sub_lines()`) are filed
        under its new line.'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_factory_decisions.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 62%]
    ...........................................                              [100%]
    115 passed in 28.29s

### Call 27

Command:
    cd <path-to-clone>/.claude/worktrees/273-direction-reaches-running-build/plugins/factory/prompts && cat common.md decided.md; grep -n "^## " review.md arbitrate.md approve.md
Exit: 0
Output:
    Round ${round}'s reviews are in ${rel}/reviews/round-${round}/.
    review.md:8:## main
    review.md:12:## upgraded
    review.md:16:## reworked
    review.md:20:## raise-again
    review.md:24:## handed
    review.md:28:## earlier
    review.md:32:## answered
    approve.md:8:## main
    approve.md:12:## upgraded
    approve.md:16:## stuck
    approve.md:20:## untestable
    approve.md:24:## person
    approve.md:28:## next-step
    approve.md:32:## exhausted
    approve.md:36:## undone
    approve.md:40:## irreversible
    approve.md:44:## autopilot
    arbitrate.md:8:## main
    arbitrate.md:12:## counts

### Call 28

Command:
    cd <path-to-clone>/.claude/worktrees/273-direction-reaches-running-build && grep -rn "one line\|splitlines()) == 1\|never wrapped" tests/test_factory_prompts*.py tests/*.py 2>/dev/null | grep -i prompt | head
Exit: 0
Output:
    (eval):1: no matches found: tests/test_factory_prompts*.py

### Call 29

Command:
    sed -n 1012,1080p tests/test_factory_decisions.py; grep -n "^def claude\|def claude" -A30 tests/conftest.py | head -50
Exit: 0
Output:
        assert factory.read_ledger(folder) == [], "a restart's words are no decision the loop waits on"
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        told = claude()[-1]["argv"][1]
        assert code == 0 and told.endswith(f"The person adds: {words}\n\n{factory.check_line(folder)}")


    293:def claude(tmp_path: Path, monkeypatch):
    294-    """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
    295-    bin_dir = tmp_path / "claude-bin"
    296-    bin_dir.mkdir()
    297-    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    298-    (bin_dir / "claude").chmod(0o755)
    299-    log = tmp_path / "claude.jsonl"
    300-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    301-    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    302-    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    303-    monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
    304-    monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
    305-    monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
    306-    return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_agent.py")
    s = p.read_text()
    old = """    _change,
        _files,"""
    new = """    _change,
        _escalated,
        _files,"""
    assert s.count(old) == 1
    s = s.replace(old, new, 1)
    old = """    _report,
        _review,
        _round,
        _run,
        _verdicts,"""
    new = """    _report,
        _restart,
        _review,
        _round,
        _run,
        _verdicts,
        _verified,"""
    assert s.count(old) == 1
    s = s.replace(old, new, 1)
    s += '''

    # ---------------------------------------------------------------- a person's direction (273)


    WORDS = "keep the screen in this change, build it in mock mode"


    def _direct(folder: Path, n: int, words: str = WORDS) -> None:
        """The person's direction `R<n>`, as the build skill writes it: a line added to the ledger."""
        path = folder / "decisions.md"
        text = path.read_text(encoding="utf-8") if path.is_file() else "# Decisions\\n\\n"
        path.write_text(text + f"- [x] R{n} (person, direction): {words}\\n", encoding="utf-8")


    def _prompts(monkeypatch, reply: str = "Built it.\\n") -> list[str]:
        """A stand-in builder session that keeps each prompt it is sent."""
        seen: list[str] = []

        def session(argv, cwd):
            seen.append(argv[argv.index("-p") + 1])
            return 0, [reply + EVIDENCE], None, None

        monkeypatch.setattr(factory, "_claude", session)
        return seen


    def _kept(root: Path, n: int) -> None:
        """Round `n` reviewed, one change asked for and kept: the next step is a rework."""
        _round(root, n, code="CHANGES")
        _verified(root, n, kept=[f"code: code fix {n}"])


    @pytest.mark.portable
    def test_a_direction_written_mid_run_is_in_the_next_builder_prompt(tmp_path, capsys, monkeypatch):
        """273 R2: a direction written after round 1's report reaches the round-1 rework's prompt,
        word for word, and the prompt after that one, to the same session, never repeats it."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _kept(root, 1)
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-b\\n", encoding="utf-8")
        _direct(folder, 1)
        seen = _prompts(monkeypatch)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
        assert code == 0, out
        assert f"R1: {WORDS}" in seen[-1] and seen[-1].endswith(factory.check_line(folder))
        assert out["directed"] == ["R1"]
        _kept(root, 2)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
        assert code == 0, out
        assert WORDS not in seen[-1] and "directed" not in out


    @pytest.mark.portable
    def test_a_restarts_fresh_builder_is_told_every_direction(tmp_path, capsys, monkeypatch):
        """273 R2: a restart's fresh builder is told a direction the old session was given."""
        root = _change(tmp_path, 2, "test")
        folder = _escalated(root)
        _direct(folder, 1)
        assert factory.record_directed(root, folder, 2, ["R1"])
        _restart(root, capsys)
        seen = _prompts(monkeypatch)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and f"R1: {WORDS}" in seen[-1], seen
        assert factory.read_directed(folder, 4) == ["R1"]


    @pytest.mark.portable
    def test_a_delivered_direction_is_recorded_and_vouched(tmp_path, capsys, monkeypatch) -> None:
        """273 R3: the round the reply went to gets `build/round-<N>.directed.md`, one `DIRECTED:`
        line for each id the prompt carried, vouched; a later delivery in the round adds to it."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _kept(root, 1)
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-b\\n", encoding="utf-8")
        _direct(folder, 1)
        seen = _prompts(monkeypatch)
        _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
        record = folder / "build" / "round-2.directed.md"
        assert record.read_text(encoding="utf-8") == "DIRECTED: R1\\n"
        assert factory.vouched(root, folder, record)
        assert "build/round-*.directed.md" in factory.RECORD_GLOBS
        assert factory.record_directed(root, folder, 2, ["R2"])
        assert record.read_text(encoding="utf-8") == "DIRECTED: R1\\nDIRECTED: R2\\n"
        assert factory.vouched(root, folder, record)
        assert all("R2" not in p for p in seen), "the record names only what a prompt carried"


    @pytest.mark.portable
    def test_an_unvouched_directed_record_delivers_nothing(tmp_path, capsys, monkeypatch) -> None:
        """273 R3: a record written by hand is no delivery: the words are sent again."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _kept(root, 1)
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-b\\n", encoding="utf-8")
        _direct(folder, 1)
        (folder / "build" / "round-1.directed.md").write_text("DIRECTED: R1\\n", encoding="utf-8")
        assert _verdicts(root, capsys)["directions"] == [{"id": "R1", "words": WORDS}]
        seen = _prompts(monkeypatch)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
        assert code == 0 and WORDS in seen[-1], out


    def test_the_decided_prompt_says_every_answer_stands(tmp_path, capsys, monkeypatch) -> None:
        """273 R7: a builder resumed on an answer is told every other ticked line is settled."""
        root = _change(tmp_path)
        _answering(root, monkeypatch)
        seen = _prompts(monkeypatch)
        _decide(root, capsys, "D1")
        assert "Every other ticked line in decisions.md is settled" in seen[-1]
        assert "never raise it again." in seen[-1]
    '''
    p.write_text(s)
    EOF
    grep -n "^from factory_helpers\|EVIDENCE" tests/test_factory_agent.py | head -5
Exit: 0
Output:
    18:from factory_helpers import (
    1317:        return 0, [reply + EVIDENCE], None, None

### Call 31

Command:
    sed -i '' 's/^    FACTORY_PY,$/    EVIDENCE,\n    FACTORY_PY,/' tests/test_factory_agent.py && sed -n 18,24p tests/test_factory_agent.py && uv run --group dev pytest -q tests/test_factory_agent.py -k "direction or directed or every_answer_stands" 2>&1 | grep -E "Error|passed|failed" | head
Exit: 0
Output:
    from factory_helpers import (
        EVIDENCE,
        FACTORY_PY,
        FULL,
        NAME,
        _answered_round,
        _build_report,
    tests/test_factory_agent.py:1343: AssertionError
    E       AttributeError: module 'factory_under_test' has no attribute 'record_directed'. Did you mean: '_record_digest'?
    tests/test_factory_agent.py:1357: AttributeError
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-1664/test_a_delivered_direction_is_0/repo/.sdlc/work/008-reopen-drafts/build/round-2.direct
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    E       KeyError: 'directions'
    tests/test_factory_agent.py:1397: KeyError
    tests/test_factory_agent.py:1409: AssertionError
    5 failed, 109 deselected in 20.51s

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)

    rep('''# The reviewers who always review a round only answers wrote; the docs and UI reviewers join it''',
    '''# A round a person's direction, or a decided line's answer, was sent to (273 R3):
    # `build/round-<N>.directed.md`, one `DIRECTED: <id>` line for each, `R<k>` or `D<k>`, `N` the
    # round of the report the builder's reply went to. Written by `agent` after the reply is filed,
    # vouched by the records ledger before it is written; it proves only that the prompt was sent.
    DIRECTED_RE = re.compile(r"^DIRECTED: ([RD]\\d+)\\s*$")


    def directed_path(folder: Path, n: int) -> Path:
        return folder / "build" / f"round-{n}.directed.md"


    def read_directed(folder: Path, n: int) -> list[str] | None:
        """Round `n`'s directed record as its ids in order, or None when it is missing, empty, or a
        line of it won't read."""
        try:
            text = directed_path(folder, n).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return None
        ids = [m.group(1) if (m := DIRECTED_RE.match(x)) else None for x in text.splitlines() if x]
        return ids if ids and None not in ids else None


    def directed_ids(root: Path, folder: Path, lo: int, hi: int | None = None) -> list[str]:
        """Every id a vouched directed record of a round from `lo` to `hi` (no bound when None)
        names, each once, by round: what the builder session started at round `lo` was sent."""
        found: list[str] = []
        rounds = []
        for path in (folder / "build").glob("round-*.directed.md"):
            if (n := path.name[len("round-") : -len(".directed.md")]).isdigit():
                rounds.append(int(n))
        for n in sorted(rounds):
            if n < lo or (hi is not None and n > hi):
                continue
            ids = read_directed(folder, n)
            if ids and vouched(root, folder, directed_path(folder, n)):
                found += ids
        return list(dict.fromkeys(found))


    def record_directed(root: Path, folder: Path, n: int, ids: list[str]) -> bool:
        """Add `ids` to round `n`'s directed record, after the ledger vouches for it, and say whether
        it was written. A record the ledger doesn't vouch for is no record: it is written anew."""
        path = directed_path(folder, n)
        old = (read_directed(folder, n) or []) if vouched(root, folder, path) else []
        text = "".join(f"DIRECTED: {i}\\n" for i in dict.fromkeys([*old, *ids]))
        try:
            _vouch(root, folder, path, text)
        except OSError:
            return False
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\\n")
        return True


    # The reviewers who always review a round only answers wrote; the docs and UI reviewers join it''')

    rep('''    "build/round-*.answered.md",
        "runs/parked.md",''', '''    "build/round-*.answered.md",
        "build/round-*.directed.md",
        "runs/parked.md",''')

    rep('''        "common": {"head": "rel root", "check": "script ident", "land-diff": "fork base",''',
    '''        "common": {"head": "rel root", "check": "script ident", "land-diff": "fork base",
                       "direction": "ids words",''')
    rep('''        "decided": {"main": "decided answer", "reviews": "round rel"},''',
    '''        "decided": {"main": "decided answer", "reviews": "round rel", "again": "decided answer"},''')

    rep('''def _task(
        root: Path,''', '''def direction_text(state: dict) -> str:
        """What a builder prompt adds for the person's directions its session hasn't been sent
        (`state["directions"]`, 273 R2) and each decided line it raised again (`state["again"]`,
        R6): the `common.direction` part, then a `decided.again` part each; empty with neither."""
        told = []
        if directions := state.get("directions") or []:
            words = "".join(f"\\n{d['id']}: {d['words']}" for d in directions) + "\\n"
            ids = ", ".join(d["id"] for d in directions)
            told.append(prompt_part("common", "direction", ids=ids, words=words))
        for again in state.get("again") or []:
            told.append(prompt_part("decided", "again", decided=again["id"], answer=again["answer"]))
        return " ".join(told)


    def _builds(task: str, role: str | None) -> bool:
        """Whether `task` run as `role` is a builder step of the build's loop, never the landing's:
        the steps that carry the person's directions (273 R2)."""
        builder = TASK_ROLE.get(task) == "builder" or (task == "mend" and role == "builder")
        return builder and task not in LAND_TASKS


    def _task(
        root: Path,''')

    rep('''    Every prompt the builder is sent ends with `check_line()`; the landing's add their own."""
        refusal = prompt_refusal(task)
        if refusal:
            return refusal
        planned = _task_prompt(root, folder, state, task, role, decided, revise, recheck)
        builder = TASK_ROLE.get(task) == "builder" or (task == "mend" and role == "builder")
        if isinstance(planned, str) or task in LAND_TASKS or not builder:
            return planned
        prompt, target, append = planned
        return f"{prompt}\\n\\n{check_line(folder)}", target, append''',
    '''    Every prompt the builder is sent ends with the person's directions it hasn't been sent and
        the answers to what it raised again (`direction_text()`), then `check_line()`; the landing's
        add their own."""
        refusal = prompt_refusal(task) or (state.get("again") and prompt_refusal("decided"))
        if refusal:
            return refusal
        planned = _task_prompt(root, folder, state, task, role, decided, revise, recheck)
        if isinstance(planned, str) or not _builds(task, role):
            return planned
        prompt, target, append = planned
        if told := direction_text(state):
            prompt = f"{prompt}\\n\\n{told}" if prompt else told
        return f"{prompt}\\n\\n{check_line(folder)}", target, append''')

    rep('''    if task == "decided":
            out["answered"] = record_answer(root, folder, target, decided, before)
    ''', '''    if task == "decided":
            out["answered"] = record_answer(root, folder, target, decided, before)
        # The directions and answers the prompt carried, recorded for the round the reply went to,
        # so the session is never sent them again (273 R3); words written mid-session wait.
        sent = state.get("directing") or []
        if sent and _builds(task, role) and (m := re.fullmatch(r"round-(\\d+)\\.md", target.name)):
            if record_directed(root, folder, int(m.group(1)), sent):
                out["directed"] = sent
    ''')
    p.write_text(s)
    EOF
    cat >> plugins/factory/prompts/common.md <<'EOF'

    ## direction

    The person directed this change in decisions.md (${ids}), in their own words:${words}Build to each from now on, the later word where two differ. A direction inside the spec, or a Tier 1's Approach, is built to. One that contradicts a numbered requirement is never built over it, and never edits spec.md: raise a `- DECISION: [blocking]` naming both ids, its first option `follow R<k> over R<n>`, and stop where the tree still works.
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/prompts/decided.md")
    s = p.read_text()
    s = s.replace("${decided} is decided in decisions.md: ${answer}. Continue.",
     "${decided} is decided in decisions.md: ${answer}. Continue. Every other ticked line in decisions.md is settled: build on it, never raise it again.")
    s += "\n## again\n\n${decided} is decided in decisions.md: ${answer}. Build on it; never raise it again.\n"
    p.write_text(s)
    p = Path("plugins/factory/scripts/run_state.py")
    s = p.read_text()
    old = '''    gate, out["gate_why"] = _gate_state(root, folder, built) if built else (None, None)
        out["gate"] = gate
    '''
    new = '''    gate, out["gate_why"] = _gate_state(root, folder, built) if built else (None, None)
        out["gate"] = gate
        # The person's directions the builder's session hasn't been sent (273 R2, R3): a restart
        # starts a fresh session, an upgrade resumes the same one.
        session = restart["round"] if restart else 1
        sent = set(factory.directed_ids(root, folder, session))
        out["directions"] = [d for d in factory.read_directions(folder) if d["id"] not in sent]
        out["again"] = []
        out["directing"] = [d["id"] for d in out["directions"]] + [a["id"] for a in out["again"]]
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_agent.py -k "direction or directed or every_answer_stands" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    5 passed, 109 deselected in 8.58s

### Call 33

Command:
    grep -n "def test_every_step_has_a_row" -A30 tests/test_factory_park.py; grep -n "loop's states" -A30 plugins/factory/README.md | head -45
Exit: 0
Output:
    372-
    373-An agent that reaches a call that is yours (a trade-off the spec leaves open, a policy, scope)
    374-raises it instead of guessing: `- DECISION: [blocking] ...` or `- DECISION: [default] ...`, with the
    375-options and its recommendation, each option under its line with its pros and cons and why the
    376-agent chose its own:
    377-
    --
    768:`done` or `stop`, each a row of *The loop's states*); a busy host's park, waited out (`park --wait`)
    769-or cleared past its deadline (`park --clear`); a Tier 1 change upgraded to Tier 2 on your answer (`upgrade`, through `sdlc`'s own
    770-`upgrade`); the gate itself, the base branch's check run on each build and recorded attempt by
    771-attempt (`gate`), its `[commands] build` once at a landing train's tip (`gate --land --build`, into
    772-`build/land-<n>.build.md`), and an agent's full run of the check that records nothing (`check`),
    773-through one function (`_run_check()`), the only places it runs a host's command, each holding one of `gate_jobs` slots,
    774-an OS lock on `sdlc-factory-gate-<k>.lock` in the git common dir that the OS frees however the gate
    775-ends, and that `sdlc.py gate`, the gate run by hand, takes too, through pinned copies; the change
    776-brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and `resolve`); each agent
    777-session, its prompt, model and reply's file, and the session ids under `runs/` that measuring reads
    778-(`agent`, the one place it runs `claude`); an approved spec draft copied into `spec.md` byte for
    779-byte (`write-spec`); the screenshots a UI review reads, from `[ui]`'s own commands (`shots`, which
    780-`agent` runs first); the changes ready to ship and their order (`ready`); the landing's batch, its

### Call 34

Command:
    sed -n 1,50p tests/test_factory_loop.py | grep -n "import\|^    _\|^)" 
Exit: 0
Output:
    26:    _escalated,
    27:    _fields,
    28:    _fixed,
    29:    _gate,
    30:    _gate_config,
    31:    _git,
    32:    _head,
    33:    _main_moves,
    34:    _on_main,
    35:    _record,
    36:    _report,
    37:    _restart,
    38:    _review,
    39:    _round,
    40:    _run,
    41:    _step,
    42:    _touch,
    43:    _verdicts,
    44:    _verified,
    47:)

### Call 35

Command:
    sed -n 16,23p tests/test_factory_loop.py && cat >> tests/test_factory_loop.py <<'EOF'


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
            seen.append(argv[argv.index("-p") + 1])
            _touch(root, f"src/directed-{len(seen)}.py")
            return 0, [reply + EVIDENCE], None, None

        monkeypatch.setattr(factory, "_claude", session)
        return seen


    def test_verdicts_names_direct_for_an_undelivered_direction(tmp_path, capsys, monkeypatch):
        """273 R4: an undelivered direction names `direct` over the gate of a build no review has
        started on and over `approve`; a review or an arbitration in flight finishes first. A direct
        round is gated again, then reviewed by the run's whole list."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _gate_config(root, "true")
        _build_report(root, 1)
        _direct(folder)
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"], out["directing"]) == ("direct", 1, ["R1"]), out
        seen = _session(root, monkeypatch)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "direct", None, None)
        assert code == 0 and out["to"].endswith("build/round-1.md") and out["directed"] == ["R1"]
        assert "R1: keep the screen in this change" in seen[-1]
        assert (folder / "build" / "round-1.md").read_text(encoding="utf-8").count("Followed it.") == 1
        assert _verdicts(root, capsys)["next"] == "gate", "the direct round is gated"
        _gate(root, capsys)
        out = _verdicts(root, capsys)
        assert (out["next"], out["missing"]) == ("review", FULL), "the whole list reads it"
        # A review in flight, then an arbitration, finish before a new direction is sent.
        _review(root, 1, "code", "VERDICT: CHANGES", "code fix 1")
        _direct(folder, DIRECTION.replace("R1", "R2"))
        assert _verdicts(root, capsys)["next"] == "review"
        for role in ("security", "test", "behaviour"):
            _review(root, 1, role, "VERDICT: PASS")
        assert _verdicts(root, capsys)["next"] == "arbitrate"
        # A round that passed: R2 is sent before the approver reads the build.
        _verified(root, 1, dropped=["code: code fix 1"])
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"], out["directing"]) == ("direct", 1, ["R2"]), out
        code, out = _run(capsys, factory.cmd_agent, root, "008", "direct", None, None)
        assert code == 0 and out["to"].endswith("build/round-2.md"), out
        assert _verdicts(root, capsys)["next"] == "gate"
        _gate(root, capsys)
        assert (_verdicts(root, capsys)["next"], _verdicts(root, capsys)["round"]) == ("review", 2)


    REASKED = (
        "- DECISION: [blocking] Page the drafts list at 50?\n"
        "  - OPTION: 50 — one screen's worth\n"
        "  - OPTION: 100 — fewer pages\n"
        "  - WHY: the spec's list view shows 50\n"
    )


    def test_a_blocking_reraise_resumes_the_builder_with_the_answer(tmp_path, capsys, monkeypatch):
        """273 R6: a decided line the builder raised again in an unreviewed round is never asked of
        the person: `direct` tells the builder the answer, once a round, then the gate."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _gate_config(root, "true")
        _build_report(root, 1, REASKED)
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
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_loop.py")
    s = p.read_text()
    print([l for l in s.splitlines()[15:23]])
    EOF
Exit: 0
Output:
    from factory_helpers import (
        ANSWER_LEDGER,
        EVIDENCE,
        FULL,
        NAME,
        RECONSIDERED,
        ROOT,
        _answered_round,
    ['from factory_helpers import (', '    ANSWER_LEDGER,', '    EVIDENCE,', '    FULL,', '    NAME,', '    RECONSIDERED,', '    ROOT,', '    _answered_round,']

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    rep('''STEPS = (
        "build", "gate", "fix", "review", "arbitrate", "rework", "approve", "decide", "move",
        "upgrade", "spec", "parked", "done", "stop",
    )  # fmt: skip''', '''STEPS = (
        "build", "gate", "fix", "review", "arbitrate", "rework", "approve", "decide", "move",
        "upgrade", "spec", "parked", "direct", "done", "stop",
    )  # fmt: skip''')
    rep('''TASKS = (
        "spec", "build", "fix", "review", "arbitrate", "rework", "decided", "mend", "approve",''',
    '''TASKS = (
        "spec", "build", "fix", "review", "arbitrate", "rework", "decided", "direct", "mend", "approve",''')
    rep('''    "rework": "builder", "decided": "builder", "approve": "approver", "resolve": "builder",''',
    '''    "rework": "builder", "decided": "builder", "direct": "builder", "approve": "approver",
        "resolve": "builder",''')
    rep('''ROUND_PURPOSE = ("build", "review", "arbitrate", "decided")''',
    '''ROUND_PURPOSE = ("build", "review", "arbitrate", "decided", "direct")''')
    rep('''TASK_STEP = {"build": "build", "fix": "fix", "review": "review", "arbitrate": "arbitrate",
                 "rework": "rework", "approve": "approve"}  # fmt: skip''',
    '''TASK_STEP = {"build": "build", "fix": "fix", "review": "review", "arbitrate": "arbitrate",
                 "rework": "rework", "approve": "approve", "direct": "direct"}  # fmt: skip''')
    rep('''RESUMES = ("fix", "rework", "decided", "mend", "resolve", "land-fix")''',
    '''RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "land-fix")''')
    rep('''    "land-mend": ("mend", "land-review"), "mend": ("mend", "review"),''',
    '''    "land-mend": ("mend", "land-review"), "mend": ("mend", "review"), "direct": ("decided",),''')
    rep('''        target = folder / "build" / f"round-{reviewed + 1}.md"
            return prompt, target, target.is_file() and state["built"] == reviewed + 1
    ''', '''        target = folder / "build" / f"round-{reviewed + 1}.md"
            return prompt, target, target.is_file() and state["built"] == reviewed + 1
        if task == "direct":
            # The person's words, or an answer asked again, and nothing else (`direction_text()`,
            # which `_task()` adds): filed as a `decided` reply is (273 R4).
            target = folder / "build" / f"round-{reviewed + 1}.md"
            return "", target, target.is_file() and state["built"] == reviewed + 1
    ''')
    rep('''    elif task == "decided":
            where = {"round": state["round"] or state["built"]}''',
    '''    elif task in ("decided", "direct"):
            where = {"round": state["round"] or state["built"]}''')
    p.write_text(s)

    p = Path("plugins/factory/scripts/run_state.py")
    s = p.read_text()
    rep('''    out["again"] = []
    ''', '''    out["again"] = _reanswered(root, folder, ledger, built) if unreviewed else []
    ''')
    rep('''    elif waiting and park and now < factory._stamp_time(park["retry"]):''',
    '''    elif unreviewed and out["directing"] and not (gate and gate["current"] == "FAIL"):
            # A build no review has started on is sent the person's words first; a red gate's fix
            # carries them itself (273 R4, R6).
            out["next"], out["round"] = "direct", built
        elif waiting and park and now < factory._stamp_time(park["retry"]):''')
    rep('''    elif kept and not stuck and not untestable and last["round"] - first + 1 < run["rounds"]:
            out["next"], out["round"] = "rework", last["round"]
        else:''', '''    elif kept and not stuck and not untestable and last["round"] - first + 1 < run["rounds"]:
            out["next"], out["round"] = "rework", last["round"]
        elif out["directing"]:
            # The approver reads a build that followed every direction (273 R4).
            out["next"], out["round"] = "direct", last["round"]
        else:''')
    rep('''def _moves(folder: Path, ledger: list[dict])''', '''def _reanswered(root: Path, folder: Path, ledger: list[dict], built: int) -> list[dict]:
        """Each decided line the builder raised again in round `built`'s report (273 R6), as
        `{"id", "answer"}`, once each: none a vouched directed record of the round already names, so
        the builder is told an answer once a round and a third raise moves the run on."""
        record = factory.directed_path(folder, built)
        told = set(factory.read_directed(folder, built) or [])
        told = told if told and factory.vouched(root, folder, record) else set()
        source, found = f"builder round {built}", {}
        for where, kind, text, options, why, first in factory.raised_decisions(folder):
            if where != source:
                continue
            named = factory.SUPERSEDES_RE.match(text) if kind == "default" else None
            alone = factory.SUPERSEDES_RE.match(first) if named else None
            text, first = (named.group(2), alone.group(2) if alone else first) if named else (text, first)
            d = factory.reraise_of(ledger, source, kind, text, first, options, why)
            if d is not None and d["id"] not in told:
                found.setdefault(d["id"], {"id": d["id"], "answer": d["answer"]})
        return list(found.values())


    def _moves(folder: Path, ledger: list[dict])''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py -k "direct or reraise" 2>&1 | grep -E "^E |passed|failed|Error" | head
Exit: 0
Output:
    E       AssertionError: the whole list reads it
    E       assert ('review', ['...our', 'docs']) == ('review', ['... 'behaviour'])
    E
    E         At index 1 diff: ['code', 'security', 'test', 'behaviour', 'docs'] != ['code', 'security', 'test', 'behaviour']
    E         Use -v to get more diff
    tests/test_factory_loop.py:2181: AssertionError
    1 failed, 1 passed, 138 deselected in 3.58s

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_loop.py")
    s = p.read_text()
    old = '''    assert (out["next"], out["missing"]) == ("review", FULL), "the whole list reads it"
        # A review in flight, then an arbitration, finish before a new direction is sent.
        _review(root, 1, "code", "VERDICT: CHANGES", "code fix 1")
        _direct(folder, DIRECTION.replace("R1", "R2"))
        assert _verdicts(root, capsys)["next"] == "review"
        for role in ("security", "test", "behaviour"):'''
    new = '''    assert out["next"] == "review" and out["missing"] == out["reviewers"], "the whole list"
        assert FULL[0] in out["missing"] and "security" in out["missing"]
        # A review in flight, then an arbitration, finish before a new direction is sent.
        _review(root, 1, "code", "VERDICT: CHANGES", "code fix 1")
        _direct(folder, DIRECTION.replace("R1", "R2"))
        assert _verdicts(root, capsys)["next"] == "review"
        for role in out["missing"][1:]:'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py -k "direct or reraise" 2>&1 | grep -E "^E |passed|failed|Error" | head
Exit: 0
Output:
    2 passed, 138 deselected in 5.49s

### Call 38

Command:
    uv run --group dev pytest -q -n 6 tests/test_factory_loop.py tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_factory_park.py tests/test_factory_depth.py tests/test_modules.py tests/test_evidence_record.py 2>&1 | grep -E "^FAILED|passed|failed" | head -20
Exit: 0
Output:
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[run_state]
    FAILED tests/test_factory_park.py::test_every_step_has_a_row_and_a_bound - As...
    2 failed, 555 passed in 34.32s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "line_between" 2>&1 | grep -E "^E " | head
Exit: 0
Output:
    E       AssertionError: only run_state.py calls these; they should move: ['directed_ids', 'read_directions']
    E       assert not ['directed_ids', 'read_directions']

### Call 40

Command:
    cat >> tests/test_factory_agent.py <<'EOF'


    def test_reviewers_arbiter_and_approver_are_told_the_directions(tmp_path, capsys, monkeypatch):
        """273 R8: a review and an arbitration of round 1 are told each direction a vouched record of
        the round names, never one still to be sent; the approver every one the run sent."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _build_report(root, 1)
        _direct(folder, 1)
        assert factory.record_directed(root, folder, 1, ["R1"])
        _review(root, 1, "code", "VERDICT: CHANGES", "code fix 1")
        later = "name the flag mock"
        _direct(folder, 2, later)
        told = f"R1: {WORDS}"

        def prompt_for(task: str, role: str | None, reply: str) -> str:
            seen: list[str] = []
            monkeypatch.setattr(
                factory, "_claude",
                lambda argv, cwd: seen.append(argv[argv.index("-p") + 1]) or (0, [reply], None, None),
            )  # fmt: skip
            code, out = _run(capsys, factory.cmd_agent, root, "008", task, role, None)
            assert code == 0, out
            return seen[-1]

        prompt = prompt_for("review", "security", "VERDICT: PASS\n")
        assert told in prompt and later not in prompt and "not a finding" in prompt
        for role in ("test", "behaviour"):
            _review(root, 1, role, "VERDICT: PASS")
        prompt = prompt_for("arbitrate", None, "- DROPPED: code: code fix 1 — not in the code\n")
        assert told in prompt and later not in prompt
        assert factory.record_directed(root, folder, 1, ["R2"])
        prompt = prompt_for("approve", None, "DECISION: READY\n")
        assert told in prompt and f"R2: {later}" in prompt
    EOF
    uv run --group dev pytest -q tests/test_factory_agent.py -k "told_the_directions" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: assert ('R1: keep the screen in this change, build it in mock mode' in 'Change folder: .sdlc/work/008-reopen-drafts. Worktree: <tmp>/pytest-of-<user>/pytest-1671/
    1 failed, 114 deselected in 6.62s

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    rep('''        "review": {"main": "round", "upgraded": "decision", "reworked": "reworked kept settled",''',
    '''        "review": {"main": "round", "upgraded": "decision", "reworked": "reworked kept settled",
                       "directed": "directions",''')
    rep('''        "arbitrate": {"main": "round", "counts": "untouched repeats settled"},''',
    '''        "arbitrate": {"main": "round", "counts": "untouched repeats settled",
                          "directed": "directions"},''')
    rep('''                    "undone": "", "irreversible": "base touched", "autopilot": "policy"},''',
    '''                    "undone": "", "irreversible": "base touched", "autopilot": "policy",
                        "directed": "directions"},''')
    rep('''def _builds(task: str, role: str | None) -> bool:''', '''def followed(root: Path, folder: Path, state: dict, upto: int | None = None) -> str:
        """The person's directions the builder's session was sent by round `upto` (every round when
        None), as `R<k>: <words>` joined by `; `, for a reviewer, the arbiter or the approver (273
        R8): what a vouched directed record names, from the session's first round, a restart's or
        1; empty with none."""
        restart = state.get("restart")
        sent = set(directed_ids(root, folder, restart["round"] if restart else 1, upto))
        return "; ".join(f"{d['id']}: {d['words']}" for d in read_directions(folder) if d["id"] in sent)


    def _builds(task: str, role: str | None) -> bool:''')
    # review
    rep('''        handed = [h["text"] for h in state.get("handed") or [] if h["role"] == role]
            if handed:
                prompt += " " + prompt_part("review", "handed", handed="; ".join(handed))''',
    '''        handed = [h["text"] for h in state.get("handed") or [] if h["role"] == role]
            if handed:
                prompt += " " + prompt_part("review", "handed", handed="; ".join(handed))
            if directions := followed(root, folder, state, rnd):
                prompt += " " + prompt_part("review", "directed", directions=directions)''')
    rep('''        counts = prompt_part(
                "arbitrate", "counts",
                untouched="; ".join(state["untouched"]) or "none",
                repeats="; ".join(state["repeats"]) or "none",
                settled="; ".join(state["settled"]) or "none",
            )  # fmt: skip''', '''        counts = prompt_part(
                "arbitrate", "counts",
                untouched="; ".join(state["untouched"]) or "none",
                repeats="; ".join(state["repeats"]) or "none",
                settled="; ".join(state["settled"]) or "none",
            )  # fmt: skip
            if directions := followed(root, folder, state, rnd):
                counts += " " + prompt_part("arbitrate", "directed", directions=directions)''')
    rep('''        if person := state.get("person") or []:
                prompt += " " + prompt_part("approve", "person", person="; ".join(person))''',
    '''        if person := state.get("person") or []:
                prompt += " " + prompt_part("approve", "person", person="; ".join(person))
            if directions := followed(root, folder, state):
                prompt += " " + prompt_part("approve", "directed", directions=directions)''')
    p.write_text(s)
    EOF
    cat >> plugins/factory/prompts/review.md <<'EOF'

    ## directed

    The person directed this build, in their own words: ${directions}. Each is the person's word, not a finding: judge the build as one that follows it, and never ask to undo what it asked for.
    EOF
    cat >> plugins/factory/prompts/arbitrate.md <<'EOF'

    ## directed

    The person directed this build, in their own words: ${directions}. Each is the person's word, not a finding: drop a change that asks to undo what one asked for.
    EOF
    cat >> plugins/factory/prompts/approve.md <<'EOF'

    ## directed

    The person directed this build, in their own words: ${directions}. Each is the person's word, not a finding: weigh the build as one that follows it, never against it.
    EOF
    uv run --group dev pytest -q tests/test_factory_agent.py tests/test_modules.py -k "told_the_directions or line_between" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    5 passed, 173 deselected in 10.61s

### Call 42

Command:
    grep -n "^def run_all\|^def run_step\|\"read\":" -A4 plugins/factory/scripts/autopilot.py | head -20; grep -n "^from\|^import\|^ap = \|^L = " tests/test_autopilot.py | head; grep -n "^def _cards\|^def repo\|^def _write\|^def _parked_at" -A12 tests/test_board.py | head -60
Exit: 0
Output:
    136-    assert list(cards) == ["001-reopen-drafts", "002-draft-history", "003-draft-export",
    137-                           "004-draft-purge"], "a shipped change is not open"  # fmt: skip
    138-    one, two = cards["001-reopen-drafts"], cards["002-draft-history"]
    139-    assert (one["tier"], one["stage"], one["mode"], one["column"]) == (
    140-        1,
    141-        "plan",
    --
    3459:def _parked_at(root: Path, deadline: str, since: str = PARK_SINCE) -> Path:
    3460-    """A factory run its supervisor last read as `parked`, its park written by `factory.py`'s own
    3461-    writer, `deadline` its deadline."""
    3462-    folder = _run_at(root, "parked")
    3463-    fields = {"step": "gate", "round": 1, "resource": "staging db", "holder": "219-other",
    3464-              "since": since, "retry": "2998-12-31T23:35:00Z",
    3465-              "deadline": deadline, "attempts": 2}  # fmt: skip
    3466-    _write(folder / factory.PARKED, factory.park_text(fields, []))
    3467-    return folder
    3468-
    3469-
    3470-PARK_LINE = (
    3471-    "parked on staging db, held by 219-other; retry 2998-12-31T23:35:00Z, deadline {deadline}"

### Call 43

Command:
    grep -n "^def _run_at" -A20 tests/test_board.py; grep -n "STEP_WORDS" -A20 scripts/board.html | head -25
Exit: 0
Output:
    468-    : p.round ? `B${p.round}${p.limit ? ` of ${p.limit}` : ""}` : null;
    469-  const steps = p.steps.map((s) => h("span", { class: `step ${s.state}` },
    470:    `${STEP_WORDS[s.state] || ""}${s.label}`));
    471-  const parts = [h("div", { class: "track" }, round ? h("span", { class: "r" }, round) : null, steps)];
    472-  if (p.fraction !== null && p.fraction !== undefined) {
    473-    // Inside the card's button a role would be dropped: the line under it says the same in text.
    474-    parts.push(h("div", { class: "bar", "aria-hidden": "true" },
    475-      h("div", { class: "fill", style: `width: ${Math.round(p.fraction * 100)}%` })));
    476-    parts.push(h("div", { class: "meta" },
    477-      `${dur(p.elapsed)} · ~${dur(p.typical)} typical · estimate (${p.samples} runs)`));
    478-  } else if (p.elapsed !== null && p.elapsed !== undefined) {
    479-    // No typical time to draw against (an open-ended step, or none in history): no bar, never a guess.
    480-    parts.push(h("div", { class: "meta" }, `${dur(p.elapsed)} so far${p.running ? " · running" : ""}`));
    481-  }
    482-  if (p.plan) parts.push(h("div", { class: "meta" }, `plan: ${p.plan.touched} of ${p.plan.named} files touched`));
    483-  if (land && p.train) parts.push(h("div", { class: "meta" }, `${p.train} in a train`));
    484-  if (land && p.unattended) parts.push(h("div", { class: "meta" }, "running unattended: train --run takes each step"));
    485-  if (land && p.wait) parts.push(h("div", { class: "meta" }, p.wait));
    486-  if (land && p.moves) parts.push(h("div", { class: "meta" }, `base moved ${p.moves} of ${p.limit || "?"} times`));
    487-  // A run stopped early goes to the approver with rounds left: each reason, in plain words.

### Call 44

Command:
    cat >> tests/test_board.py <<'EOF'


    def test_a_direct_step_sits_at_rework(repo) -> None:
        """273 R12: a run sending the person's direction to its builder keeps its track, at the
        rework's position, labelled `directed`."""
        _run_at(repo, "direct")
        card = _cards(repo)["016-draft-tags"]
        assert card["column"] == "building", card
        steps = card["progress"]["steps"]
        at = board.TRACK.index("rework")
        assert steps[at] == {"name": "rework", "state": "current", "label": "directed"}, steps
        assert [s["state"] for s in steps[:at]] == ["done"] * at
    EOF
    cat >> tests/test_autopilot.py <<'EOF'


    def test_autopilot_holds_a_change_at_direct(tmp_path, monkeypatch) -> None:
        """273 R11: a `direct` reading holds the change for the person: the loop runs no command but
        its reading's own."""
        calls: list[list[str]] = []
        readings = {"decisions": {}, "verdicts": {"next": "direct", "round": 2}}

        def step(main, argv, cwd):
            calls.append(list(argv))
            return {"argv": list(argv), "code": 0, "out": readings.get(argv[0], {}), "said": ""}

        monkeypatch.setattr(ap, "run_step", step)
        got = ap.build_step(tmp_path, NAME, {"head": "abc"}, tmp_path, "008")
        assert got["hold"] == "the loop can't take the step 'direct'", got
        assert [c[0] for c in calls] == ["decisions", "verdicts"], calls
    EOF
    grep -n "    NAME,\|^    NAME" tests/test_autopilot.py | head -2; uv run --group dev pytest -q tests/test_board.py tests/test_autopilot.py -k "direct_step_sits or holds_a_change_at_direct" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    20:    NAME,
    E       TypeError: 'NoneType' object is not subscriptable
    1 failed, 1 passed, 494 deselected in 1.17s

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    rep('''# A factory card's step track: the six positions of a round, and where each step the record names
    # sits on it (`fix` is the gate, fixing; `parked` the gate, waiting on a host resource; a step''',
    '''# A factory card's step track: the six positions of a round, and where each step the record names
    # sits on it (`fix` is the gate, fixing; `parked` the gate, waiting on a host resource; `direct`
    # the rework, the builder sent the person's direction (273); a step''')
    rep('''    "build": 0, "gate": 1, "fix": 1, "parked": 1, "review": 2, "arbitrate": 3, "rework": 4,
        "approve": 5,''', '''    "build": 0, "gate": 1, "fix": 1, "parked": 1, "review": 2, "arbitrate": 3, "rework": 4,
        "direct": 4, "approve": 5,''')
    rep('''        if name == "gate" and step == "fix":
                label = "fixing"''', '''        if name == "gate" and step == "fix":
                label = "fixing"
            if name == "rework" and step == "direct":
                label = "directed"''')
    rep('''    key = "rework" if step == "fix" else step''', '''    key = "rework" if step in ("fix", "direct") else step''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "direct_step_sits" 2>&1 | tail -1
Exit: 0
Output:
    1 passed, 395 deselected in 48.78s

### Call 46

Command:
    sed -n 1,40p plugins/factory/skills/build/SKILL.md; grep -n "decided\|^## \|^### " plugins/factory/skills/build/SKILL.md | head -60
Exit: 0
Output:
    weighs each change they ask for against the code, the builder reworks what it keeps, and the
    approver recommends. One approval starts it; after that it runs without the person until it
    reaches a decision, runs out of rounds, or hits a problem.

    **This session is the supervisor.** It is the person's own session, usually a long-running one in
    the main checkout, and each `/sdlc-factory:build NNN` adds one change to it. It never builds,
    76:## Step 0 — The change and the run (mechanical, no confirmation needed)
    165:## Step 1 — Show it
    236:## Step 2 — WAIT for explicit approval
    280:## Step 3 — Run it
    400:     ` → decided: <their answer>` at the end. Then the builder carries on with it, the round's
    404:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D1>
    411:     starting with exactly those words, `→ decided: upgrade to Tier 2: <their words, if any>`, and
    412:     run no `decided` for it, nor for any other line answered in the same dialog: the next
    413:     `verdicts` names `upgrade`, and the builder resumed after the spec is told every decided line.
    418:     to Verification`), write their answer starting with exactly those words, `→ decided: move
    419:     R<n> to Verification: <their words, if any>`, and run no `decided` yet: the next `verdicts`
    430:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
    534:## Step 4 — Report it ready to land
    568:## Out of scope

### Call 47

Command:
    grep -n "^## \|^### \|never raise\|supersedes" plugins/factory/agents/builder.md | head -30
Exit: 0
Output:
    18:## What you're given
    26:## First: the plan (Tier 2)
    47:## Then: build it, one slice at a time
    88:## <What the check proves, as its name>
    100:## Decisions that aren't yours
    132:differently later) names it with `(supersedes D<n>)` after `[default]`, so the two never stand side
    136:- DECISION: [default] (supersedes D2) Keep the `was ESCALATE` badge on a shipped card. Going ahead unless told otherwise.
    158:## Rework rounds
    166:## A red gate
    175:## What you return
    229:## Evidence

### Call 48

Command:
    sed -n 124,158p plugins/factory/agents/builder.md; echo =====; sed -n 280,440p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
         reading of it, and you never edit `spec.md` yourself.

       - **`move`**: the person's answer to `moving`'s `decision` moves its `requirement` to the
         spec's Verification. The script makes one fixed edit to `spec.md`: the requirement's text
         becomes `Moved to Verification by D<k>`, its number kept, and its words go to the end of
         `## Verification`. It commits nothing, and a rerun finds nothing left to move. Then the
         builder carries on with the answer. A refusal from either is a stop for the change, reported.

         ```bash
         uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
         ```

       - **`upgrade`**: the person's answer to `upgrading` makes this Tier 1 change a Tier 2. The script
         writes `build/round-<P>.upgraded.md`, `P` the upgraded run's first round, then runs `sdlc`'s
         own `sdlc.py upgrade`, which sets `tier: 2` and `stage: plan` and scaffolds `spec.md` and
         `plan.md` where they are missing, keeping a `plan.md` the builder wrote. It commits nothing,
         and a rerun finishes one cut short. A refusal is a stop for the change, reported. It happens
         once: there is no second upgrade, and no downgrade.

         ```bash

### Call 49

Command:
    sed -n 500,536p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
         **A stop whose `way` is `parked`** is a park past its deadline: report it, naming the
         resource and its holder, and leave it. The person frees the resource and reruns
         `/sdlc-factory:build NNN`, which clears the expired park after its yes.

         The reading that stopped wrote `runs/stopped.md`: its problems word for word, and the way on
         (`way`: `ship` after a commit, `mend` for evidence the script can't accept or an answer not
         in its shape, `parked` for a park past its deadline, `rerun` otherwise) with its
         sentence, which the board and `/sdlc:status` show the person. Name that sentence in your
         report. Never write, edit or delete `runs/stopped.md` yourself: only a reading that finds the
         cause gone removes it, when the person reruns `/sdlc-factory:build NNN`.
    3. **Hand it back.**

       ```bash
       uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> test
       ```

    ## Step 4 — Report it ready to land

    Say `NNN-slug is ready to land (READY|ESCALATE)`, leading with ESCALATE when that is the decision,

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    rep('''     names `move`. Only the person's answer moves a requirement, never an agent's question or your
         reading of it, and you never edit `spec.md` yourself.

    ''', '''     names `move`. Only the person's answer moves a requirement, never an agent's question or your
         reading of it, and you never edit `spec.md` yourself.

       - **`direct`**: the builder has a direction of the person's it hasn't been sent (`directing`'s
         `R` ids), or raised again a line the person already answered (its `D` ids, `again`): never
         ask the person that one again. The builder is resumed, told the words or the answer, and
         its report goes where a `decided` one's goes; snapshot that round after it, and the script
         gates it again before any reviewer reads it. A review or an arbitration in flight finishes
         first, and the next rework carries the words.

         ```bash
         uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task direct
         ```

    ''')
    rep('''3. **Hand it back.**

       ```bash
       uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> test
       ```
    ''', '''3. **Hand it back.**

       ```bash
       uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> test
       ```

    ### Words for a running change

    When the person gives words for a change at `stage: build` that answer no question you asked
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
    restart's `yes, <words>`.
    ''')
    p.write_text(s)

    p = Path("plugins/factory/agents/builder.md")
    s = p.read_text()
    rep('''**A Tier 1 change that needs a spec.**''', '''**The person's direction.** A prompt may carry the person's own words for this build, given while
    it runs: `- [x] R<n> (person, direction): ...` lines in `decisions.md`. Build to each from then on,
    the later word where two differ. A direction inside the spec (or a Tier 1's Approach) is built
    to. One that contradicts a numbered requirement is not yours to settle and never edits `spec.md`:
    stop where the tree still works and raise a `[blocking]` decision naming both ids, its first
    option `follow R<k> over R<n>`. A prompt telling you a line you raised again is decided gives you
    its answer: build on it, and never raise it a third time.

    **A Tier 1 change that needs a spec.**''')
    p.write_text(s)
    EOF
    grep -n "def test" tests/test_factory_docs.py | head -5; sed -n 1,30p tests/test_factory_docs.py | grep -n "import\|ROOT\|^SKILL\|^README"
Exit: 0
Output:
    56:def test_docs_is_a_reviewer_on_sonnet() -> None:
    68:def test_an_untagged_docs_finding_is_context() -> None:
    73:def test_docs_is_never_chosen_in_a_reviewers_list(tmp_path) -> None:
    86:def test_a_light_run_that_ran_docs_stays_light(tmp_path, capsys) -> None:
    106:def test_with_nothing_set_the_list_is_today_s_context_default(tmp_path) -> None:
    8:from __future__ import annotations
    10:from pathlib import Path
    12:import pytest
    13:from factory_helpers import (
    17:    ROOT,

### Call 51

Command:
    sed -n 13,20p tests/test_factory_docs.py && cat >> tests/test_factory_docs.py <<'EOF'


    # ---------------------------------------------------------------- a person's direction (273)


    def test_the_direction_part_says_a_departure_is_a_blocking_decision() -> None:
        """273 R9: the `direction` part and the builder's own file both say a direction that departs
        from a numbered requirement is a blocking decision, `follow R<k> over R<n>` first, never an
        edit of `spec.md`."""
        part = factory._prompt_file("common")["direction"]
        builder = (ROOT / "plugins" / "factory" / "agents" / "builder.md").read_text(encoding="utf-8")
        section = builder.split("## Decisions that aren't yours", 1)[1].split("\n## ", 1)[0]
        for text in (part, section):
            assert "`follow R<k> over R<n>`" in text
            assert "[blocking]" in text and "never edits `spec.md`" in text.replace("spec.md:", "`spec.md`:").replace("edits spec.md", "edits `spec.md`")
            assert "Tier 1's Approach" in text


    def test_the_build_skill_writes_directions_as_the_persons_line() -> None:
        """273 R10: the build skill writes the person's words as their direction line and runs the
        step that sends them."""
        skill = (ROOT / "plugins" / "factory" / "skills" / "build" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        assert "- [x] R<n> (person, direction): <their words, as they gave" in skill
        assert "factory.py agent <NNN> --task direct\n" in skill
        assert "### Words for a running change" in skill and "/sdlc-factory:decide" in skill
    EOF
    uv run --group dev pytest -q tests/test_factory_docs.py -k "direction" 2>&1 | grep -E "^E |passed|failed"
Exit: 0
Output:
    from factory_helpers import (
        FULL,
        LISTED,
        NAME,
        ROOT,
        _build_report,
        _change,
        _git,
    2 passed, 27 deselected in 0.12s

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_docs.py")
    s = p.read_text()
    old = '''        assert "[blocking]" in text and "never edits `spec.md`" in text.replace("spec.md:", "`spec.md`:").replace("edits spec.md", "edits `spec.md`")'''
    new = '''        assert "[blocking]" in text and "never edits spec.md" in text.replace("`", "")'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_factory_docs.py -k "direction" 2>&1 | tail -1
Exit: 0
Output:
    2 passed, 27 deselected in 0.10s

### Call 53

Command:
    grep -n "person, restart\|person, revise\|answered.md\|^## \|^### " plugins/factory/README.md | head -50
Exit: 0
Output:
    16:## Where it sits
    171:## Rounds that converge
    252:  round's report itself, it records `build/round-<N>.answered.md` (each answer's id and the
    347:### The loop's states
    371:## Decisions that are yours
    407:## The agents
    458:## What it leaves in the change's folder
    469:  build/round-<N>.answered.md   ANSWERED: lines and the report's REPORT: hash, for a round only
    539:## Configuration: `.sdlc/factory.toml`
    642:## Autopilot
    735:### Why these defaults
    762:## Mechanism
    807:## License

### Call 54

Command:
    sed -n 371,407p plugins/factory/README.md; sed -n 458,500p plugins/factory/README.md
Exit: 0
Output:
      decision-<n>.md               an escalated run's decision, kept as it was when it was sent back
      build/round-<N>.restart.md    RESTART: decision-<n>.md, and WORDS: R<k> with your words: round N
                                    starts the run again
      build/round-<N>.upgraded.md   UPGRADED: D<k>, the decision your answer upgraded to Tier 2 by:
                                    round N is the upgraded run's first
      notes.md                      - [ ] lines for what the last round still kept, and pre-existing ones
      findings.md                   every agent finding of every complete round, the landing's too,
                                    once, By: its role, as fixed, recorded, wrong (the arbiter's
                                    drop) or a nit, a nit to file with its Theme:, Cost: and Value::
                                    the same record ship writes, counted apart from ship's own
      runs/spec-draft.md            the spec-writer's draft, whole, which write-spec copies into
                                    spec.md after your yes
      runs/spec-questions.md        the open questions it resolved and left, after the draft's ---
      runs/<agent>.sessions         each agent session's id, one a line, which close's measuring reads
      runs/costs.jsonl              each agent run's reported cost, duration and tokens, with its role
                                    and model, its task, its round (or landing round, land), and its
                                    purpose: spec, build, rework, gate-fix, mend, rerun or land
      runs/ejections.jsonl          each time a landing train put the change back: when (at), its
                                    landing round (land), why (cause: gate, review, refusal or
                                    stop) and which train (train, when it began), so the

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    rep('''| `parked` | `build` | its retry, when the gate runs again; its deadline, a `stop` | `[park] deadline` (60 minutes, at most a day) |
    ''', '''| `parked` | `build` | its retry, when the gate runs again; its deadline, a `stop` | `[park] deadline` (60 minutes, at most a day) |
    | `direct` | `build` | the builder's report on your direction, or on an answer it asked again, filed where a `decided` one goes and gated again | `AGENT_TIMEOUT` |
    ''')
    rep('''  by D4`: no longer assumed, shown beside the default that replaced it. A decided line can't be
      superseded.
    ''', '''  by D4`: no longer assumed, shown beside the default that replaced it. A decided line can't be
      superseded.

    A question you already answered is never asked again: a raise from the same role, of the same
    kind, with the answered line's words or its options and why, is filed as nothing (`decisions`
    lists it in `reraised`), and the builder that raised it is told the answer by the `direct` step.

    **Your direction for a running build.** Words you give the supervisor for a change at `stage:
    build` that answer no question it asked (*keep the screen in this change*) go into the ledger as
    `- [x] R<n> (person, direction): <your words>`, in the `R` ids a revision and a restart's words
    use, never a `D` line. The builder's next step carries every direction its session hasn't been
    sent (a rework, a fix, an answer, a mend), and when no builder step is ahead (a build waiting
    for its gate, or one ready for the approver) `verdicts` names `direct`, which resumes it with
    them; a review or an arbitration in flight finishes first. The round it went to records it in
    `build/round-<N>.directed.md`, and the reviewers, the arbiter and the approver are told each
    direction the build followed, as your word and not a finding. A direction that contradicts a
    numbered requirement comes back to you as a blocking decision; nothing in the run edits the
    approved spec. Autopilot holds a change at `direct` for you.
    ''')
    rep('''  build/round-<N>.gate.md       opens GATE: PASS or GATE: FAIL, then each attempt of the gate;''',
    '''  build/round-<N>.directed.md   DIRECTED: lines, each direction (R<k>) or answer asked again
                                    (D<k>) sent to the builder in round N; read only while the
                                    records ledger vouches for it
      build/round-<N>.gate.md       opens GATE: PASS or GATE: FAIL, then each attempt of the gate;''')
    p.write_text(s)

    p = Path("AGENTS.md")
    s = p.read_text()
    rep('''`verdicts` decides from the rounds alone and reads no state file but `runs/mended` and the vouched
    `runs/parked.md`, and the clock only for a park''', '''`verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
    `runs/parked.md` and the vouched answered and directed round records (`build/round-<N>.answered.md`,
    `build/round-<N>.directed.md`), and the clock only for a park''')
    p.write_text(s)

    p = Path("plugins/factory/scripts/run_state.py")
    s = p.read_text()
    rep('''the vouched `runs/parked.md` and the vouched answered records (`build/round-<N>.answered.md`),
    and the clock only for a park''', '''the vouched `runs/parked.md`, the vouched answered records (`build/round-<N>.answered.md`) and
    the vouched directed records (`build/round-<N>.directed.md`, which the person's directions and the
    answers a builder asked again were sent in), and the clock only for a park''')
    p.write_text(s)
    EOF
    grep -n "verdicts\` decides" AGENTS.md
Exit: 0
Output:
    359:`verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched

### Call 56

Command:
    cat > .sdlc/work/273-direction-reaches-running-build/checks.md <<'EOF'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
    > found it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The docs name the direction step

    The README, AGENTS.md's factory paragraph and `run_state.py`'s docstring say what the code now does
    (R13); only a deliberate edit of those lines could fail it.

    ```sh
    grep -q '(person, direction)' plugins/factory/README.md &&
    grep -q '| `direct` |' plugins/factory/README.md &&
    grep -q 'build/round-<N>.directed.md' plugins/factory/README.md &&
    grep -q 'build/round-<N>.directed.md`), and the clock only for a park' AGENTS.md &&
    grep -q 'vouched directed records (`build/round-<N>.directed.md`' plugins/factory/scripts/run_state.py
    ```
    EOF
    sh -c "$(sed -n '/^```sh$/,/^```$/p' .sdlc/work/273-direction-reaches-running-build/checks.md | sed '1d;$d')" && echo CHECK-OK
Exit: 0
Output:
    CHECK-OK

### Call 57

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py scripts/board.py tests/test_factory_agent.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_factory_docs.py tests/test_board.py tests/test_autopilot.py && uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py scripts/board.py tests/test_factory_agent.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_factory_docs.py tests/test_board.py tests/test_autopilot.py && git diff --stat
Exit: 0
Output:
    6988 | |         if record_directed(root, folder, int(m.group(1)), sent):
         | |________________________________________________________________^
    6989 |               out["directed"] = sent
    6990 |       # What the session ran, from its own stream, beside the reply that owes evidence for it: a
         |
    help: Combine `if` statements using `and`

    E501 Line too long (140 > 100)
      --> plugins/factory/scripts/run_state.py:14:101
       |
    12 | …ords (`build/round-<N>.answered.md`) and
    13 | …d.md`, which the person's directions and the
    14 | …lock only for a park, as `now`, which its caller may give (222 R7); it writes nothing,
       |                                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    15 | … makes for it: never `claude`, never a
    16 | …
       |

    Found 3 errors.
    [This command modified 2 files you've previously read: plugins/factory/scripts/run_state.py, tests/test_factory_decisions.py. Call Read before editing.]

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    rep('''    `reraised`, `{"id", "source"}` (273 R5). A raise's alternatives (`sub_lines()`) are filed
        under its new line. A line with no options is filled once, by the first that `decisions` reads of a later
        raise of the same text''', '''    `reraised`, `{"id", "source"}` (273 R5). A raise's alternatives (`sub_lines()`) are filed
        under its new line. A line with no options is filled once, by the first that `decisions` reads
        of a later raise of the same text''')
    rep('''    if sent and _builds(task, role) and (m := re.fullmatch(r"round-(\\d+)\\.md", target.name)):
            if record_directed(root, folder, int(m.group(1)), sent):
                out["directed"] = sent''', '''    m = re.fullmatch(r"round-(\\d+)\\.md", target.name) if sent and _builds(task, role) else None
        if m and record_directed(root, folder, int(m.group(1)), sent):
            out["directed"] = sent''')
    p.write_text(s)
    EOF
    sed -n 8,20p plugins/factory/scripts/run_state.py
Exit: 0
Output:
    an ESCALATE with no reason the script reads (`unreasoned()`), and the gate as it stands
    (`_gate_state()`, `read_gate()`) and the park in front of it (`_park_state()`). What a round
    changed (`reworked()`) and a round only answers wrote (`answer_round()`) are `factory.py`'s, since
    it reads them too. It decides from the rounds alone, reading no state file but `runs/mended`,
    the vouched `runs/parked.md`, the vouched answered records (`build/round-<N>.answered.md`) and
    the vouched directed records (`build/round-<N>.directed.md`, which the person's directions and the
    answers a builder asked again were sent in), and the clock only for a park, as `now`, which its caller may give (222 R7); it writes nothing,
    and runs no process but the `git` calls `factory._git` makes for it: never `claude`, never a
    host's command.

    The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
    here when it is `loop_state` or only code here calls it; anything `factory.py` or `landing.py`
    also calls stays there. So `factory.py` keeps every constant, regex and path this code reads

### Call 59

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/run_state.py")
    s = p.read_text()
    old = '''it reads them too. It decides from the rounds alone, reading no state file but `runs/mended`,
    the vouched `runs/parked.md`, the vouched answered records (`build/round-<N>.answered.md`) and
    the vouched directed records (`build/round-<N>.directed.md`, which the person's directions and the
    answers a builder asked again were sent in), and the clock only for a park, as `now`, which its caller may give (222 R7); it writes nothing,
    and runs no process'''
    new = '''it reads them too. It decides from the rounds alone, reading no state file but `runs/mended`,
    the vouched `runs/parked.md`, the vouched answered records (`build/round-<N>.answered.md`) and
    the vouched directed records (`build/round-<N>.directed.md`, each direction of the person's and
    each answer a builder asked again, as sent), and the clock only for a park, as `now`, which its
    caller may give (222 R7); it writes nothing, and runs no process'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py && uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py scripts/board.py tests/test_factory_agent.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_factory_docs.py tests/test_board.py tests/test_autopilot.py
Exit: 1
Output:
         |
    3121 |     `reraised`, `{"id", "source"}` (273 R5). A raise's alternatives (`sub_lines()`) are filed
    3122 |     under its new line. A line with no options is filled once, by the first that `decisions` reads
    3123 |     of a later raise of the same text with options or the approver's `- ESCALATED:` line for it with options,
         |                                                                                                     ^^^^^^^^^
    3124 |     and never again (`bare` lists the open defaults still short of two). The approver's `- SETTLED:
    3125 |     D<n>: <reason>`, read from the current `decision.md` alone, ticks an open default with ` →
         |

    E501 Line too long (137 > 100)
      --> plugins/factory/scripts/run_state.py:15:101
       |
    13 | …ted.md`, each direction of the person's and
    14 | … clock only for a park, as `now`, which its
    15 | …s no process but the `git` calls `factory._git` makes for it: never `claude`, never a
       |                                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    16 | …
       |

    Found 2 errors.

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import textwrap
    def rewrap(path, start_marker, end_marker, indent):
        p = Path(path); s = p.read_text()
        i = s.index(start_marker); j = s.index(end_marker, i) + len(end_marker)
        block = s[i:j]
        words = " ".join(block.split())
        new = textwrap.fill(words, width=100, initial_indent=indent, subsequent_indent=indent, break_on_hyphens=False, break_long_words=False)
        s = s[:i] + new.lstrip() + s[j:]
        p.write_text(s)
    rewrap("plugins/factory/scripts/factory.py", "A raise asking again a line", "and never again (`bare` lists the open defaults still short of two).", "    ")
    rewrap("plugins/factory/scripts/run_state.py", "it reads them too. It decides", "never `claude`, never a\nhost's command.", "")
    EOF
    sed -n 3115,3130p plugins/factory/scripts/factory.py; sed -n 8,20p plugins/factory/scripts/run_state.py; uv run --group dev ruff format plugins/factory/scripts/ && uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py scripts/board.py tests/test_factory_agent.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_factory_docs.py tests/test_board.py tests/test_autopilot.py
Exit: 1
Output:
    for it: never `claude`, never a host's command.

    The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
    here when it is `loop_state` or only code here calls it; anything `factory.py` or `landing.py`
    also calls stays there. So `factory.py` keeps every constant, regex and path this code reads
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    4 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (125 > 100)
        --> plugins/factory/scripts/factory.py:3119:101
         |
    3117 |     before a question's continuation was read, `raised_decisions()`), or, when it has two options or
    3118 |     more, the same source, kind, options and why: a resumed agent rewording a decision it raised,
    3119 |     whose earlier reply is gone. A raise asking again a line the person or autopilot decided (`reraise_of()`: the same raiser
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^
    3120 |     role in any round) is filed as nothing and listed in `reraised`, `{"id", "source"}` (273 R5). A
    3121 |     raise's alternatives (`sub_lines()`) are filed under its new line. A line with no options is
         |

    Found 1 error.

### Call 61

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (106 > 100)
        --> plugins/factory/scripts/factory.py:3125:101
         |
    3123 |     later raise of the same text with options or the approver's `- ESCALATED:` line for it with
    3124 |     options, and never again (`bare` lists the open defaults still short of two). The approver's
    3125 |     `- SETTLED: D<n>: <reason>`, read from the current `decision.md` alone, ticks an open default with ` →
         |                                                                                                     ^^^^^^
    3126 |     settled by the approver: <reason>`, never the person's mark; one naming any other line, or an id
    3127 |     named twice, marks nothing and is listed in `unsettled` with why. Each `look` reason of the
         |

    Found 1 error.

### Call 62

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (109 > 100)
        --> plugins/factory/scripts/factory.py:3126:101
         |
    3124 |     options, and never again (`bare` lists the open defaults still short of two). The approver's
    3125 |     `- SETTLED: D<n>: <reason>`, read from the current `decision.md` alone, ticks an open default
    3126 |     with ` → settled by the approver: <reason>`, never the person's mark; one naming any other line, or an id
         |                                                                                                     ^^^^^^^^^
    3127 |     named twice, marks nothing and is listed in `unsettled` with why. Each `look` reason of the
    3128 |     current decision (`escalation_reasons()`) is filed once for the newest round, `(approver round
         |

    Found 1 error.

### Call 63

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && sed -n 3110,3140p plugins/factory/scripts/factory.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (112 > 100)
        --> plugins/factory/scripts/factory.py:3128:101
         |
    3126 |     with ` → settled by the approver: <reason>`, never the person's mark; one naming any other
    3127 |     line, or an id named twice, marks nothing and is listed in `unsettled` with why. Each `look`
    3128 |     reason of the current decision (`escalation_reasons()`) is filed once for the newest round, `(approver round
         |                                                                                                     ^^^^^^^^^^^^
    3129 |     <R>, look)`, for the person to acknowledge. A rerun writes nothing. Like `cmd_answer()`, it
    3130 |     rewrites the ledger with no lock, safe only while no other writer of the same change's ledger
         |

    Found 1 error.

### Call 64

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import textwrap
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    start = s.index("    `- SETTLED: D<n>: <reason>`, read from the current")
    end = s.index('"""', start)
    block = s[start:end]
    assert "which autopilot's loop keeps (228 R5)." in block, block
    words = " ".join(block.split())
    new = textwrap.fill(words, width=100, initial_indent="    ", subsequent_indent="    ", break_on_hyphens=False, break_long_words=False)
    s = s[:start] + new + s[end:]
    p.write_text(s)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && sed -n 3120,3135p plugins/factory/scripts/factory.py
Exit: 0
Output:
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    361 files already formatted
        (`reraise_of()`: the same raiser role in any round) is filed as nothing and listed in
        `reraised`, `{"id", "source"}` (273 R5). A raise's alternatives (`sub_lines()`) are filed under
        its new line. A line with no options is filled once, by the first that `decisions` reads of a
        later raise of the same text with options or the approver's `- ESCALATED:` line for it with
        options, and never again (`bare` lists the open defaults still short of two). The approver's
        `- SETTLED: D<n>: <reason>`, read from the current `decision.md` alone, ticks an open default
        with ` → settled by the approver: <reason>`, never the person's mark; one naming any other line,
        or an id named twice, marks nothing and is listed in `unsettled` with why. Each `look` reason of
        the current decision (`escalation_reasons()`) is filed once for the newest round, `(approver
        round <R>, look)`, for the person to acknowledge. A rerun writes nothing. Like `cmd_answer()`,
        it rewrites the ledger with no lock, safe only while no other writer of the same change's ledger
        runs beside it, which autopilot's loop keeps (228 R5)."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        ledger = read_ledger(folder)
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 65

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 273 2>&1 | tail -30
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: b139ipsh2). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-273-direction-reaches-running-bu

### Call 66

Command:
    for i in $(seq 60); do test -s /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-273-direction-reaches-running-build/87553fd7-a731-4093-a2ee-7fe13b098a25/tasks/b139ipsh2.output && break; sleep 10; done; cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-273-direction-reaches-running-build/87553fd7-a731-4093-a2ee-7fe13b098a25/tasks/b139ipsh2.output | tail -30
Exit: 0
Output:
    [killed]

### Call 67

Command:
    ls tests/ | grep -E "factory|board|autopilot|skills|modules|evidence|records|feature|landing|train" | tr '\n' ' '
Exit: 0
Output:
    factory_helpers.py test_autopilot.py test_board_browser.py test_board.py test_evidence_headings.py test_evidence_record.py test_evidence.py test_factory_agent.py test_factory_decisions.py test_factory_depth.py test_factory_docs.py test_fact

### Call 68

Command:
    uv run --group dev pytest -q -n 6 tests/test_autopilot.py tests/test_board.py tests/test_evidence_headings.py tests/test_evidence_record.py tests/test_evidence.py tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_factory_depth.py tests/test_factory_docs.py tests/test_factory_gate.py tests/test_factory_loop.py tests/test_factory_park.py tests/test_factory_ui.py tests/test_feature_map.py tests/test_modules.py tests/test_records_ledger.py tests/test_skills.py
Exit: 1
Output:
    ........................................................................ [ 91%]
    ........................................................................ [ 96%]
    .....................................................................    [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________
    [gw2] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/273-direction-reaches-running-build/.venv/bin/python

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [361] == []
    E
    E         Left contains one more item: 361
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 1695 passed, 29 skipped in 143.65s (0:02:23)

### Call 69

Command:
    sed -n 357,364p AGENTS.md
Exit: 0
Output:
    and `enabled` are the base branch's `[autopilot]`, fixed at `--begin`; it runs `sdlc.py`'s own
    `new`, `status --json` and `config` beside `fresh`, `upgrade` and the landing.
    `verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
    `runs/parked.md` and the vouched answered and directed round records (`build/round-<N>.answered.md`,
    `build/round-<N>.directed.md`), and the clock only for a park (`now`, which its caller may give): a host's check
    exiting the base branch's `[park] exit` parks the change on the resource it names until a retry,
    with a deadline from the base branch alone, past which it stops; `STEPS` and the factory README's
    table bound every step. A builder report and a behaviour check end with `## Evidence`, citing

### Call 70

Command:
    uv run --group dev pytest -q tests/test_feature_map.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........                                                               [100%]
    10 passed in 3.38s

### Call 71

Command:
    uv run --group dev pytest -q -n 6 tests/test_autopilot.py tests/test_board.py tests/test_evidence_headings.py tests/test_evidence_record.py tests/test_evidence.py tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_factory_depth.py tests/test_factory_docs.py tests/test_factory_gate.py tests/test_factory_loop.py tests/test_factory_park.py tests/test_factory_ui.py tests/test_feature_map.py tests/test_modules.py tests/test_records_ledger.py tests/test_skills.py
Exit: 0
Output:
    ........................................................................ [ 25%]
    ........................................................................ [ 29%]
    ........................................................................ [ 33%]
    ........................................................................ [ 37%]
    ........................................................................ [ 41%]
    ........................................................................ [ 45%]
    ........................................................................ [ 50%]
    ........................................................................ [ 54%]
    ........................................................................ [ 58%]
    ........................................................................ [ 62%]
    ........................................................................ [ 66%]
    ........................................................................ [ 70%]
    ........................................................................ [ 75%]
    ........................................................................ [ 79%]
    ........................................................................ [ 83%]
    ........................................................................ [ 87%]
    ........................................................................ [ 91%]
    ........................................................................ [ 96%]
    .....................................................................    [100%]
    1696 passed, 29 skipped in 139.83s (0:02:19)

### Call 72

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    362 files already formatted

### Call 73

Command:
    grep -q '(person, direction)' plugins/factory/README.md && grep -q '| `direct` |' plugins/factory/README.md && grep -q 'build/round-<N>.directed.md' plugins/factory/README.md && grep -q 'build/round-<N>.directed.md`), and the clock only for a park' AGENTS.md && grep -q 'vouched directed records (`build/round-<N>.directed.md`' plugins/factory/scripts/run_state.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 74

Command:
    git log --oneline -1 && git status --short
Exit: 0
Output:
    69797a0 Close 260-card-stop-one-line
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/prompts/approve.md
     M plugins/factory/prompts/arbitrate.md
     M plugins/factory/prompts/common.md
     M plugins/factory/prompts/decided.md
     M plugins/factory/prompts/review.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/board.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_agent.py
     M tests/test_factory_decisions.py
     M tests/test_factory_docs.py
     M tests/test_factory_loop.py
    ?? .sdlc/work/273-direction-reaches-running-build/

## Run 2

Session: 87553fd7-a731-4093-a2ee-7fe13b098a25
Task: fix

### Call 1

Command:
    grep -E "FAILED|Error|^E " .sdlc/work/273-direction-reaches-running-build/build/round-1.gate.md | head -30
Exit: 0
Output:
        E       AssertionError: assert 'D1 is decide... a gate slot.' == 'D1 is decide... a gate slot.'
        tests/test_prompts.py:425: AssertionError
        E       AssertionError: assert 'D1 is decide... a gate slot.' == 'D1 is decide... a gate slot.'
        tests/test_prompts.py:425: AssertionError
        E       AssertionError: assert {('approve', ..., 'directed')} == set()
        tests/test_prompts.py:492: AssertionError
        FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[decided-builder]
        FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[decided-other]
        FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - AssertionE...

### Call 2

Command:
    sed -n 1,60p tests/test_prompts.py; sed -n 380,500p tests/test_prompts.py; ls tests/prompts* tests/fixtures 2>/dev/null | head
Exit: 0
Output:
        declared = {(f, p) for f, parts in factory.PROMPT_PARTS.items() for p in parts}
        assert declared - seen == set()
        assert sorted(p.stem for p in PROMPTS.glob("*.md")) == sorted(factory.PROMPT_PARTS)
        for name in factory.PROMPT_PARTS:
            assert not isinstance(factory._prompt_file(name), str), name


    def _doctored(tmp_path: Path, monkeypatch, name: str, old: str, new: str) -> None:
        """A copy of the prompts folder with `old` in `name`'s file replaced by `new`, read in place
        of the plugin's own."""
    tests/fixtures:
    board
    close-output.json
    eval-trace-no-git.jsonl
    evidence-part-behaviour.evidence.md
    evidence-part-behaviour.md
    land-record-cases.json
    opening-cases.json
    plugin-list.json
    stream-bash-calls.jsonl

### Call 3

Command:
    sed -n 60,380p tests/test_prompts.py
Exit: 0
Output:
        "approve-defaults": lambda c: _approve_defaults(c, bare=False),
        "approve-defaults-bare": lambda c: _approve_defaults(c, bare=True),
        "approve-defaults-sensitive": lambda c: _approve_defaults(
            c, bare=False, sensitive=["src/auth.py"]
        ),
        "approve-defaults-closes": _approve_defaults_closes,
        "approve-irreversible": _approve_irreversible,
        "decided-builder": lambda c: _decided(c, "builder round 1"),
        "decided-other": lambda c: _decided(c, "code round 1"),
        "mend-approver": lambda c: _mend(c, "approver"),
        "mend-confirm": _mend_confirm,
        "mend-reason": _mend_reason,
        "mend-arbiter": lambda c: _mend(c, "arbiter"),
        "mend-verdict": lambda c: _mend(c, "code"),
        "mend-builder": lambda c: _mend(c, "builder"),
        "mend-behaviour": lambda c: _mend(c, "behaviour"),
        "resolve": lambda c: _resolve(c, gone=False),
        "resolve-inbox": lambda c: _resolve(c, gone=True),
        "train-resolve": lambda c: c.land("train-resolve", "resolver"),
        "train-resolve-deleted": _train_resolve_deleted,

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py")
    s = p.read_text()
    old = '''BRIEF = ".sdlc/reports/autopilot/20261121T000000Z/briefs/"
    '''
    new = '''DIRECTIONS = (
        "# Decisions\\n\\n- [x] R1 (person, direction): keep the screen in this change, in mock mode\\n"
        "- [x] R2 (person, direction): name the flag `mock`\\n"
    )


    def _direct(c: Case) -> str:
        """273 R2, R6: the builder resumed with two directions and an answer it asked again."""
        c.write("decisions.md", DIRECTIONS)
        directions = factory.read_directions(c.folder)
        state = _reviewed(1, next="direct", built=1, directions=directions)
        state["again"] = [{"id": "D1", "answer": "50"}]
        return c.task(state, "direct", "builder")


    def _directed(c: Case, task: str, state: dict, role: str) -> str:
        """273 R8: a reviewer, the arbiter or the approver told the direction the build was sent (R1,
        a vouched record names it), never the one still to send (R2)."""
        c.write("decisions.md", DIRECTIONS)
        c.mp.setattr(factory, "directed_ids", lambda root, folder, lo, hi=None: ["R1"])
        return c.task(state, task, role)


    BRIEF = ".sdlc/reports/autopilot/20261121T000000Z/briefs/"
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    "decided-builder": lambda c: _decided(c, "builder round 1"),'''
    new = '''    "direct": _direct,
        "review-directed": lambda c: _directed(
            c, "review", _state(next="review", missing=["code"]), "code"
        ),
        "arbitrate-directed": lambda c: _directed(
            c, "arbitrate", _reviewed(1, next="arbitrate"), "arbiter"
        ),
        "approve-directed": lambda c: _directed(c, "approve", _reviewed(2, next="approve"), "approver"),
        "decided-builder": lambda c: _decided(c, "builder round 1"),'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "recorded_copy and (direct or directed or decided)" 2>&1 | tail -1; git status --short tests/prompts; for f in direct review-directed arbitrate-directed approve-directed; do echo "== $f"; cat tests/prompts/$f.txt; echo; done; git diff tests/prompts
Exit: 0
Output:
    diff --git a/tests/prompts/decided-builder.txt b/tests/prompts/decided-builder.txt
    index 5285fc7..4ce4afc 100644
    --- a/tests/prompts/decided-builder.txt
    +++ b/tests/prompts/decided-builder.txt
    @@ -1,3 +1,3 @@
    -D1 is decided in decisions.md: 50. Continue.
    +D1 is decided in decisions.md: 50. Continue. Every other ticked line in decisions.md is settled: build on it, never raise it again.

     A full run of the suite, when you want one, is `uv run --quiet --script <factory-script> check 008`: it waits for a gate slot.
    \ No newline at end of file
    diff --git a/tests/prompts/decided-other.txt b/tests/prompts/decided-other.txt
    index 678fa59..36d4eb7 100644
    --- a/tests/prompts/decided-other.txt
    +++ b/tests/prompts/decided-other.txt
    @@ -1,3 +1,3 @@
    -D1 is decided in decisions.md: 50. Continue. Round 1's reviews are in .sdlc/work/008-reopen-drafts/reviews/round-1/.
    +D1 is decided in decisions.md: 50. Continue. Every other ticked line in decisions.md is settled: build on it, never raise it again. Round 1's reviews are in .sdlc/work/008-reopen-drafts/reviews/round-1/.

     A full run of the suite, when you want one, is `uv run --quiet --script <factory-script> check 008`: it waits for a gate slot.
    \ No newline at end of file

### Call 5

Command:
    uv run --group dev pytest -q -n 6 tests/test_prompts.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 90%]
    ........                                                                 [100%]
    80 passed in 1.77s

### Call 6

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    366 files already formatted

### Call 7

Command:
    grep -nE "passed|failed|error" .sdlc/work/273-direction-reaches-running-build/build/round-1.gate.md | tail -5
Exit: 0
Output:
    94:    3 failed, 4541 passed, 30 skipped in 252.35s (0:04:12)

