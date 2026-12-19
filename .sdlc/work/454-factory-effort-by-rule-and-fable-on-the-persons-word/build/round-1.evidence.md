# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bda0658c-9073-4848-a994-58f0791b26da
Task: build

### Call 1

Command:
    ls .sdlc/work/454-*/ && cat .sdlc/work/454-*/intent.md .sdlc/work/454-*/spec.md && cat .sdlc/work/454-*/plan.md; ls .sdlc/work/454-*/*; git status --short; git log --oneline -3
Exit: 0
Output:
    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    .sdlc/work/454-factory-effort-by-rule-and-fable-on-the-persons-word/intent.md
    .sdlc/work/454-factory-effort-by-rule-and-fable-on-the-persons-word/plan.md
    .sdlc/work/454-factory-effort-by-rule-and-fable-on-the-persons-word/spec.md

    .sdlc/work/454-factory-effort-by-rule-and-fable-on-the-persons-word/runs:
    builder.sessions
    costs.jsonl
    machine-waits.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/454-factory-effort-by-rule-and-fable-on-the-persons-word/
    05256d36 File 2026-12-19-2
    113676c9 Close 452-train-questions-name-the-host-commands-a-batch-sets
    b2e26b5a A landing's question names the host commands its changes set

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_holding.py tests/test_autopilot.py && echo $SDLC_CPUS && ls .sdlc/ && cat .sdlc/factory.toml
Exit: 0
Output:
    [autopilot]
    # M25, from the retrospective of 2026-11-22: one bounded run, read beside the supervised factory's.
    enabled = true

    [ui]
    # The board over a scratch repo built from the fixture's copy, with a change in every state a card
    # can show, served by this checkout's own scripts/sdlc.py (tests/fixtures/board/serve.sh).
    serve = "sh tests/fixtures/board/serve.sh {fixture} {port}"
    fixture = "tests/fixtures/board/changes"
    paths = ["scripts/board.html", "scripts/board.py", "tests/fixtures/board/"]
    # The board fills in from /state.json after it loads: wait for its columns before the shot.
    shoot = "uvx --from playwright playwright screenshot --wait-for-selector '.col' --viewport-size '{width}, {height}' {url} {out}"

    [models]
    # A one-window trial, from the retrospective of 2026-11-20: the approver reads and decides without
    # editing, and on opus it cost $16.07 over 43 runs. One `approver` entry covers both depths. The
    # next retrospective judges it by the READY changes that escaped (a bug filed against a change the
    # approver passed) and the ESCALATEs the person found empty (answered with no change asked for):
    # no worse than this window's, and it stays; worse, and this table goes.
    approver = "sonnet"

### Call 3

Command:
    grep -n "^def \|^[A-Z_]* = \|^@command" plugins/factory/scripts/factory.py | grep -n -i "model\|effort\|child_env\|_claude\|cmd_agent\|seed_spec\|autopilot_agent\|record_cost\|cmd_start\|build_question\|build_preview\|run_clauses\|_run_fields\|RUN_KEYS\|run_digest\|restart\|_vouch\|vouched\|DEFAULTS\|load_config\|ROLES\|_base_factory\|_agent_refusal\|newest_round\|SEED_MOVES\|RESUMES\|cmd_seed_start\|_changed_paths\|risk_paths\|cmd_tell\|session" 
Exit: 0
Output:
    415:5002:AGENT_SESSION_ENV = "SDLC_FACTORY_AGENT_SESSION"
    417:5009:def session_marker() -> dict[str, str]:
    423:5086:def session_edits(
    428:5243:def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
    557:6907:def child_env(cpus: int | None = None) -> dict[str, str]:
    613:7550:def cmd_tell(root: Path, ident: str, to: str) -> int:
    632:7806:def _agent_refusal(what: str) -> str | None:
    639:7942:def cmd_restart(root: Path, ident: str, words: str | None) -> int:
    641:7989:def cli_restart(root: Path, args) -> int:
    695:8208:RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "land-fix")
    703:8296:AUTOPILOT_MODEL = "opus"
    726:8607:def _claude(
    753:8828:def _claude_version() -> tuple[int, ...] | None:
    786:9379:def record_cost(
    807:10150:def cmd_agent(
    814:10509:def cmd_autopilot_agent(root: Path, task: str, seed: str | None) -> int:
    919:11587:SEED_MOVES = (Path("runs") / "spec-writer.sessions", COSTS, SPEC_QUESTIONS, Path("decisions.md"))
    955:12052:def seed_spec_prompt(main: Path, folder: Path, words: str | None, recheck: bool) -> str:
    956:12070:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    970:12326:def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:

### Call 4

Command:
    sed -n 240,340p plugins/factory/scripts/factory.py && sed -n 940,1110p plugins/factory/scripts/factory.py
Exit: 0
Output:
        return mode, []


    def _land(root: Path) -> tuple[dict, list[str]]:
        """`[land]` as the base branch holds it: `auto`, whether a batch with no risk signal lands
        without asking, `batch`, the most changes one landing takes, `moves`, the most times a
        landing follows the base branch moving under a change before it closes, and `behind`, how
        many commits behind the base branch a change is before `land-check` signals it (289 R1), and
        `probe`, the host's command `land-check` runs for each change (`landing.run_probe()`, 365 R1),
        a non-blank string. A change can't turn any of them for itself."""
        table = _base_factory(root).get("land", {})
        out, warnings = dict(DEFAULTS["land"]), []
        if not isinstance(table, dict):
            return out, ["land must be a table of auto, batch, moves, behind and probe"]
        for key, value in table.items():
            if key == "auto" and isinstance(value, bool):
                out["auto"] = value
            elif (
                key in ("batch", "moves", "behind")
                and isinstance(value, int)

### Call 5

Command:
    sed -n 1325,1370p plugins/factory/scripts/factory.py && sed -n 1600,1660p plugins/factory/scripts/factory.py && sed -n 2020,2320p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # The words `holding.release_state()` opens a `why` with when an approving hold's changes are still
    # open: its own condition, never a reason to spend its yes (421).
    STILL_WAITS = "still waits on "


    def only_waiting(why: list[str]) -> bool:
        """Whether an approving hold's `why` (`holding.release_state()`) says only that it still
        waits on its changes (`STILL_WAITS`): no other reason, so its yes still stands (421)."""
        return bool(why) and all(w.startswith(STILL_WAITS) for w in why)


    @memo_call
    def cmd_start(root: Path, ident: str, purpose: str) -> int:
        """Whether a factory step may start on this change now, and what it will run with
        (`_start_out()`); with none refused, what the change closes, recorded in the ledger. An
        approving hold that doesn't start (`released.starts` false) leads to the question, so its yes
        is spent first (`spend_hold()`, 303 D5), its stamp `released.voided`: whatever the person
        answers now is the answer, and a cause that clears later starts nothing. A hold whose only
        reason is that it still waits on its changes (`only_waiting()`) is left unspent, so

### Call 6

Command:
    sed -n 2320,2560p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # The words a bare CHANGES problem holds, its mend's cause marker (`MEND_MARKERS`).
    NO_CHANGE_LINE = "lists no - CHANGE: line"


    def bare_changes(path: Path) -> bool:
        """Whether a reply's verdict `opening()` reads is CHANGES with no `- CHANGE:` line after it
        (419 R1): nothing to arbitrate or rework, which a mend may ask the reviewer to give again."""
        if not path.is_file():
            return False
        lines = path.read_text(encoding="utf-8").splitlines()
        answer = opening(lines, VERDICT_RE)
        if not answer or answer[1].group(1) != "CHANGES":
            return False
        return not any(map(CHANGE_RE.match, lines[answer[0] + 1 :]))


    def unread_problem(n: int, role: str, kind: str, path: Path) -> str:
        """The problem a reply `verdict_unread()` names is, word for word as the round's reading
        says it, so a stop's mendable problem and the round's are one string: a bare CHANGES's
        (`_bare_changes()`), else `_no_verdict()`'s."""

### Call 7

Command:
    sed -n 8200,8320p plugins/factory/scripts/factory.py && sed -n 8600,8700p plugins/factory/scripts/factory.py
Exit: 75
Output:
    454-factory-effort-by-rule-and-fable-on-the-persons-word: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 8

Command:
    grep -n "def record_cost\|def cmd_agent\|def cmd_autopilot_agent\|def cmd_seed_spec\|def child_env\|def _agent_refusal\|def cmd_seed_start\|\"--model\"\|--resume\|SESSIONS\b\|\.sessions\|def autopilot_running\|def cmd_tell\|def session_ids\|def _sessions" plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    9379:def record_cost(
    10150:def cmd_agent(
    10163:    one that did the work. Writes only in the change's folder: the reply, `runs/<agent>.sessions`,
    10246:    sessions = folder / "runs" / f"{agent_name(role)}.sessions"
    10261:        if not sessions.is_file() and old and (sessions.parent / f"{old[0]}.sessions").is_file():
    10262:            sessions = sessions.parent / f"{old[0]}.sessions"
    10268:        session, how = ids[-1], "--resume"
    10350:        argv += ["--model", model, "--permission-mode", cfg["mode"]]
    10509:def cmd_autopilot_agent(root: Path, task: str, seed: str | None) -> int:
    10547:            sessions = run / "runs" / f"{role}.sessions"
    10552:            argv += ["--model", AUTOPILOT_MODEL, "--permission-mode", cfg["mode"]]
    11388:    COSTS, LAND_STEP, LAND_TIMES, Path("runs") / "builder.sessions",
    11389:    Path("runs") / "resolver.sessions", MACHINE_WAITS, MACHINE_USE,
    11587:SEED_MOVES = (Path("runs") / "spec-writer.sessions", COSTS, SPEC_QUESTIONS, Path("decisions.md"))
    12070:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    12074:    the draft and its questions, `runs/spec-writer.sessions` and `runs/costs.jsonl`. `--revise`
    12095:    sessions = folder / "runs" / "spec-writer.sessions"
    12119:            session, how = ids[-1], "--resume"
    12126:        argv += ["--agent", f"sdlc-factory:{role}", "--model", model]
    12326:def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:

### Call 9

Command:
    grep -n "exhausted\|stuck\|untestable\|def \|\"first\"" plugins/factory/scripts/run_state.py | head -80
Exit: 0
Output:
    209:    out["first"] = first
    332:    def key(role: str) -> tuple[str, int]:
    410:        kept and not stuck and not untestable and (last["round"] - first + 1 < run["rounds"] or due)
    417:        out["next"], out["round"], out["exhausted"] = "approve", last["round"], exhausted
    438:def _docs_at(docs: dict | None, n: int | None) -> dict | None:
    443:def _reanswered(root: Path, folder: Path, ledger: list[dict], built: int) -> list[dict]:
    465:def _moves(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
    486:def _amends(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
    506:def park_problem(park: dict) -> str:
    514:def _park_state(
    540:def early_stop(folder: Path, rounds: list[dict], first: int) -> tuple[list[str], list[str]]:
    542:    `stuck`, each `role: change` its arbiter kept that it kept in the round before too, when that
    544:    `untestable`, its builder report's `- UNTESTABLE:` lines. Each only once the round is complete
    555:    stuck = [f"{k['role']}: {k['change']}" for k in kept if (k["role"], k["change"]) in before]
    558:    untestable = [m.group(1) for m in map(factory.UNTESTABLE_RE.match, lines) if m]
    563:    untestable = [u for u in untestable if (u.split(":", 1)[0].split() or [""])[0] not in moved]
    564:    return stuck, untestable
    567:def cheap_nits(r: dict) -> list[tuple[str, str]]:
    578:def read_gate(folder: Path, n: int) -> dict | None:
    584:def _gate_state(root: Path, folder: Path, built: int) -> tuple[dict | None, str | None]:

### Call 10

Command:
    grep -n "^def named_paths\|^def change_texts\|^def _tracked\|^def release_state\|_run_fields\|run_digest" plugins/factory/scripts/holding.py && grep -n "def begin_refusals" -A40 plugins/factory/scripts/autopilot.py | head -60
Exit: 0
Output:
    1967-        refusals.append("an autopilot run is under way: --run resumes it, or --cancel ends it")
    1968-    return refusals
    1969-
    1970-
    1971-def cmd_autopilot(
    1972-    root: Path, mode: str, seeds: list[str] | None = None, themes: list[str] | None = None,
    1973-    usd: float | None = None, hours: float | None = None, level: int | None = None,
    1974-    goal: str | None = None,
    1975-) -> int:  # fmt: skip
    1976-    """`autopilot --preview|--begin|--run|--cancel|--summary`: the one WAIT's words, the run's
    1977-    state fixed after the yes, the loop under its lock, its off switch, and what it did."""
    1978-    main = _main(root)
    1979-    if mode == "preview":
    1980-        out = preview(main, bounds_of(seeds, themes, usd, hours, level), goal)
    1981-        return factory.emit(out, 1 if out.get("refusals") else 0)
    1982-    if mode == "begin":
    1983-        bounds = bounds_of(seeds, themes, usd, hours, level)
    1984-        cfg, warnings = autopilot_config(main)
    1985-        fixed, refused = begin_goal(main, goal)
    1986-        refusals = begin_refusals(main, bounds, cfg) + ([refused] if refused else [])

### Call 11

Command:
    sed -n 255,300p plugins/factory/scripts/holding.py && sed -n 485,500p plugins/factory/scripts/holding.py && sed -n 563,620p plugins/factory/scripts/holding.py && sed -n 780,800p plugins/factory/scripts/holding.py
Exit: 0
Output:
            )
        ids = factory.DEP_ID_RE.findall(on or "")
        base = factory._base(root)
        if not ids:
            out["refusals"].append("--on names no change to wait on")
        elif base is None:
            out["refusals"].append("no base branch: set [git] base in .sdlc/config.toml")
        if out["refusals"]:
            return factory.emit(out, 1)
        if run and run != factory.run_digest(
            factory._run_fields(root, tier), factory._base_check(root, base),
            factory._sensitive(root, base), factory._base_command(root, base, "round_check"),
        ):  # fmt: skip
            out["refusals"].append(f"the run changed since it was shown: run start {ident} again")
            return factory.emit(out, 1)
        waited = []
        for each, state, name in dep_states(root, base, ids, folder.name):
            if state == "waits":
                waited.append(factory.DIR_RE.match(name).group(1))
            elif state == "self":

### Call 12

Command:
    ls plugins/factory/skills/build/ && wc -l plugins/factory/skills/build/*.md && sed -n 1,40p plugins/factory/skills/build/SKILL.md && grep -n "^#\|restart\|hold\b\|write-spec\|open-seed\|Step 0\|Step 2\|Step 3" plugins/factory/skills/build/SKILL.md | head -80
Exit: 0
Output:
    473:Step 3's hold, and nothing after it but its wait. `hold.plain` (`hold until 288 land, then ask
    474:me`), typed, holds without approving the run: the next `/sdlc-factory:build NNN` asks again. An answer in `hold.typed` is left out of the dialog, and is still taken when
    475:typed in Other. `hold.answer`, when offered, is a yes option and carries the same preview as
    477:has no plain `yes`: its answers are `hold.answer`, `draft the spec now`, `edit the intent` and
    478:`change the tier`, and `hold.answer`, its one yes, carries `start`'s `preview`.
    506:## Step 3 — Run it
    508:**On the hold's answer** (`hold.answer`, chosen or typed, or `hold.plain`, typed), open and hold
    509:the change, and start no agent yet. For a seed, run `open-seed` first, as below. With a spec draft,
    510:run `write-spec` and `stage <NNN> design`, as below, and never `stage <NNN> build`. For a seed
    511:asked with `hold_only`, run `open-seed` and `hold` only, with no `write-spec` and no `stage`: the
    512:change stays a Tier 2 at `stage: plan`, and its spec is drafted once the hold is released. Then,
    513:on `hold.answer`:
    516:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on> --approves <hold.approves> --run <hold.run>
    519:or, on `hold.plain`:
    522:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on>
    525:`--on` takes `hold.on`'s numbers joined by commas. `hold` adds them to the change's
    532:After `hold.plain`, report `NNN-slug: held until <numbers> land`, and that `/sdlc:status` and the
    534:this change. After `hold.answer`, report `NNN-slug: held until <numbers> land, then its run
    541:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --wait
    544:It reads what the hold waits on every half minute and writes nothing. It returns once none is

### Call 13

Command:
    sed -n 1,120p tests/test_factory_agent.py && grep -n "^def \|^@pytest" tests/test_factory_agent.py | head -100
Exit: 0
Output:
    1171:def test_a_second_run_of_a_step_is_a_rerun() -> None:
    1189:def test_a_row_names_its_purpose_task_and_round(tmp_path, capsys, claude, monkeypatch) -> None:
    1212:def test_a_run_with_no_figures_leaves_the_next_try_its_own_purpose(
    1235:@pytest.mark.parametrize(
    1239:def test_the_verifier_role_and_task_are_gone(tmp_path, argv) -> None:
    1252:def test_models_verifier_is_an_unknown_role() -> None:
    1264:def test_the_arbiter_writes_verified_md(tmp_path, capsys, claude, monkeypatch) -> None:
    1282:def test_an_old_verifier_mend_counts_for_its_round(tmp_path, capsys) -> None:
    1303:def test_an_old_verifier_session_is_resumed_as_the_arbiter(tmp_path, capsys, claude, monkeypatch):
    1330:def _answering(root: Path, monkeypatch) -> Path:
    1342:def _decide(root: Path, capsys, decision: str) -> dict:
    1348:@pytest.mark.portable
    1349:def test_a_decided_round_records_its_answer(tmp_path, capsys, monkeypatch) -> None:
    1365:@pytest.mark.portable
    1366:def test_a_second_answer_adds_to_the_record(tmp_path, capsys, monkeypatch) -> None:
    1382:@pytest.mark.portable
    1383:def test_a_decided_append_to_other_work_records_nothing(tmp_path, capsys, monkeypatch) -> None:
    1403:def _review_prompt(root: Path, capsys, monkeypatch, role: str) -> tuple[int, dict, list]:
    1414:def test_a_narrowed_review_is_told_the_answer(tmp_path, capsys, monkeypatch) -> None:
    1436:def test_a_narrowed_review_refuses_security(tmp_path, capsys, monkeypatch) -> None:

### Call 14

Command:
    sed -n 131,165p tests/test_factory_agent.py && sed -n 187,260p tests/test_factory_agent.py && grep -n "def claude\b\|def claude(" -A30 tests/conftest.py tests/factory_helpers.py | head -60
Exit: 0
Output:
        """What `subprocess.run` returns, for `_claude()` read without a process."""

        def __init__(self, stdout: str, returncode: int = 0, stderr: str = "") -> None:
            self.stdout, self.returncode, self.stderr = stdout, returncode, stderr


    tests/conftest.py:489:def claude(tmp_path: Path, monkeypatch):
    tests/conftest.py-490-    """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
    tests/conftest.py-491-    bin_dir = tmp_path / "claude-bin"
    tests/conftest.py-492-    bin_dir.mkdir()
    tests/conftest.py-493-    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    tests/conftest.py-494-    (bin_dir / "claude").chmod(0o755)
    tests/conftest.py-495-    log = tmp_path / "claude.jsonl"
    tests/conftest.py-496-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    tests/conftest.py-497-    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    tests/conftest.py-498-    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    tests/conftest.py-499-    monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
    tests/conftest.py-500-    monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
    tests/conftest.py-501-    monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
    tests/conftest.py-502-    return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 15

Command:
    grep -rn "Models, \|\"--permission-mode\"\|argv ==\|\"model\": \"opus\"\|RUN_KEYS\|_run_fields\|child_env\b" tests/*.py | grep -v "^tests/test_factory_agent.py:2[0-9][0-9]:" | head -40
Exit: 0
Output:
    tests/test_holding.py:1316:def test_the_run_fields_are_the_run_start_names(tmp_path, capsys) -> None:
    tests/test_holding.py:1317:    """303 R2: on a host whose base branch sets every part of the run, `_run_fields()` gives the
    tests/test_holding.py:1330:    fields = factory._run_fields(tree, 2)
    tests/test_holding.py:1331:    for key in factory.RUN_KEYS:
    tests/test_holding.py:1360:    fields = factory._run_fields(tree, 2)
    tests/test_machine.py:864:    """R7: the agent's session is told the weight it holds; `child_env()`, every host command's
    tests/test_machine.py:868:    assert factory.MACHINE_HELD not in factory.child_env()
    tests/test_machine.py:869:    assert factory.MACHINE_HELD not in factory.child_env(3)
    tests/test_machine.py:1651:    """378 R4: `child_env()` strips the agent-session marker, and `command-run` gives it back to
    tests/test_machine.py:2588:    """R3: `child_env()` takes a session's own wrapper out of every child's environment, so a
    tests/test_machine.py:2592:    assert factory.SHELL_PREFIX_ENV not in factory.child_env()
    tests/test_machine.py:2594:    assert factory.child_env()[factory.SHELL_PREFIX_ENV] == "/usr/local/bin/audit-log"
    tests/test_land.py:5992:    run = factory.run_digest(factory._run_fields(held["held"], 1), None, [])
    tests/test_land.py:6812:    """365 R11: the probe gets `child_env()`, so neither loop's marker reaches it, and an empty
    tests/test_modules.py:658:    """293 R12, 332 R10, 333 R9: the factory README and AGENTS.md name `parking.py`, `child_env()`
    tests/test_modules.py:665:        assert "child_env()" in text, f"{path.name} doesn't name child_env()"
    tests/test_modules.py:928:# marker on purpose. Every other child is git's, or is given `child_env()`.
    tests/test_modules.py:936:# The host's commands and `claude`, each of which must take `child_env()`: the check, the build
    tests/test_modules.py:960:def _given_child_env(call: ast.Call) -> ast.Call | None:
    tests/test_modules.py:961:    """The `child_env()` call `call` passes as `env=`, bare or as `factory.child_env()`, or as the

### Call 16

Command:
    sed -n 1316,1370p tests/test_holding.py && sed -n 520,560p tests/test_factory_depth.py && sed -n 1215,1230p tests/test_factory_seed.py
Exit: 0
Output:
    def test_start_previews_a_restart(tmp_path, capsys) -> None:
        root = _change(tmp_path, 1, "test")
        _escalated(root)
        lines = _preview(root, capsys)["preview"].splitlines()
            "---\nid: 007\nslug: other-drafts\ntier: 1\nstage: build\n---\n\n# 007 — Other\n",
            encoding="utf-8", newline="\n",
        )  # fmt: skip
        draft = (folder / "intent.md").read_text(encoding="utf-8")
        (folder / "intent.md").write_text(draft.replace("depends_on:\n", "depends_on: [007]\n"),
                                          encoding="utf-8", newline="\n")  # fmt: skip
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0 and out["hold"]["on"] == ["007"], out
        fields = factory._run_fields(root, 1)
        assert out["hold"]["run"] == factory.run_digest(fields, "make check", [], "make quick")
        assert out["hold"]["run"] != factory.run_digest(fields, "make check", [])


    # ---------------------------------------------------------------- R6: nothing public before the yes

### Call 17

Command:
    sed -n 11375,11400p plugins/factory/scripts/factory.py && grep -n "RECORD_GLOBS" plugins/factory/scripts/*.py scripts/*.py tests/*.py | head && sed -n 11580,11600p plugins/factory/scripts/factory.py && grep -n "def _sensitive" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
    NNN_HEADING_RE = re.compile(r"^# NNN\b", re.M)
    DRAFT_TITLE_RE = re.compile(r"^# NNN — (.+?)\s*$", re.M)
    # An entry's `Origin:` and `Issue:` lines, read as `/sdlc:intent` reads them.
    ORIGIN_LINE_RE = re.compile(r"^Origin:\s*(\S+)", re.M)
    ISSUE_LINE_RE = re.compile(r"^Issue:\s*(.*?)\s*$", re.M)
    ENTRY_TAG_RE = re.compile(r"^##\s*\[[^\]]+\]\s*\[([^\]]+)\]")
    SEED_INTENT = "/sdlc:intent {seed} and its `yes, for the factory`"
    1571:def _sensitive(root: Path, base: str) -> list[str]:
    1572-    return _review_list(root, base, "sensitive")
    1573-
    1574-
    1575-def _irreversible(root: Path, base: str) -> list[str]:
    1576-    return _review_list(root, base, "irreversible")
    1577-
    1578-
    1579-def _base_command(root: Path, base: str, key: str) -> str | None:
    1580-    """`[commands] <key>` as the base branch holds it (`check`, `build`, `build_when`), never this
    1581-    checkout's: a change can't edit the gate it is judged by. None when the base branch names
    1582-    none, or only blanks."""
    1583-    try:

### Call 18

Command:
    grep -n "^def memo_call" -A15 plugins/factory/scripts/factory.py && grep -n "^def build_round" -A10 plugins/factory/scripts/factory.py && grep -n "_start_out(\|cmd_start(" plugins/factory/scripts/*.py && grep -n "^LAND_TASKS\|^TASK_ROLE" -A6 plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    plugins/factory/scripts/holding.py:565:    reading of the change (`_start_out()`): `approves`, `on`, `since`, `starts` and `why`, each
    plugins/factory/scripts/holding.py:659:    start, folder = factory._start_out(root, ident, "build")
    plugins/factory/scripts/holding.py:716:    start, _ = factory._start_out(root, ident, "build")
    plugins/factory/scripts/landing.py:2749:    `starts` and `why` from `release_state()` on `start`'s reading of it (`_start_out()`); and
    plugins/factory/scripts/landing.py:2773:            start, _ = factory._start_out(t["tree"], ident, "build")
    8179:TASK_ROLE = {
    8180-    "spec": "spec-writer", "build": "builder", "fix": "builder", "arbitrate": "arbiter",
    8181-    "rework": "builder", "decided": "builder", "direct": "builder", "approve": "approver",
    8182-    "resolve": "builder",
    8183-    "train-resolve": "resolver", "land-fix": "builder", "land-arbitrate": "arbiter",
    8184-    "land-checks": "approver",
    8185-}  # fmt: skip
    --
    8199:LAND_TASKS = (
    8200-    "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
    8201-    "land-checks", "land-reask",
    8202-)  # fmt: skip
    8203-# The step `verdicts` must name for a task to run, so no step is taken out of turn.
    8204-TASK_STEP = {"build": "build", "fix": "fix", "review": "review", "arbitrate": "arbitrate",
    8205-             "rework": "rework", "approve": "approve", "direct": "direct"}  # fmt: skip

### Call 19

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "effort" 2>&1 | tail -5
Exit: 0
Output:
    tests/test_factory_agent.py:204: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_effort_is_the_base_branchs_and_checked
    FAILED tests/test_factory_agent.py::test_effort_defaults_put_depth_where_misses_cost_and_never_max
    2 failed, 163 deselected in 38.52s

### Call 20

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "effort" 2>&1 | tail -5
Exit: 75
Output:
    454-factory-effort-by-rule-and-fable-on-the-persons-word: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 21

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "effort" 2>&1 | tail -5
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 163 deselected in 0.59s

### Call 22

Command:
    grep -n "^def _change\b\|^def _change(" -A45 tests/factory_helpers.py | head -70; grep -n "^NAME\|^FULL" tests/factory_helpers.py
Exit: 0
Output:
    132-def _run(capsys, fn, *args) -> tuple[int, dict]:
    133-    code = fn(*args)
    134-    return code, json.loads(capsys.readouterr().out)
    135-
    136-
    137-def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
    138-    folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
    139-    folder.mkdir(parents=True, exist_ok=True)
    140-    body = "".join(f"- CHANGE: {c}\n" for c in changes)
    141-    tail = EVIDENCE if role == "behaviour" else ""
    142-    text = f"{verdict}\n{body}\n## Notes\n\nFine.\n{tail}"
    143-    (folder / f"{role}.md").write_text(text, encoding="utf-8")
    144-    if role == "behaviour":
    145-        _recorded(folder / f"{role}.md")
    146-
    147-
    148-# What a builder report and a behaviour check end with: each command it cites, on a `$ ` line.
    149-# The output and `exit:` after it are a reply's old form, never read (evidence.py, 244): the
    31:NAME = "008-reopen-drafts"
    152:FULL = ["code", "security", "test", "behaviour"]

### Call 23

Command:
    grep -n "^INTENT" -A22 tests/factory_helpers.py; uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "sensitive_tier_two" 2>&1 | tail -3
Exit: 0
Output:
    38-stage: {stage}
    39-created: 2026-10-01
    40-updated: 2026-10-02
    41-idea:
    42-origin: self
    43----
    44-
    45-# 008 — Reopen saved drafts
    46-
    47-## Problem
    48-
    49-Real prose, not a template.
    50-
    51-## Outcome
    52-
    53-A reopened draft is there.
    54-
    FAILED tests/test_factory_agent.py::test_the_builder_of_a_sensitive_tier_two_gets_its_case_effort[tier-2-diff-touches]
    FAILED tests/test_factory_agent.py::test_the_builder_of_a_sensitive_tier_two_gets_its_case_effort[no-list]
    5 failed, 165 deselected in 1.11s

### Call 24

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "sensitive_tier_two" 2>&1 | tail -15
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 165 deselected in 42.68s

### Call 25

Command:
    grep -ln "train-resolve" tests/*.py; grep -n "cmd_seed_spec" tests/*.py | head -5; grep -n "cmd_autopilot_agent" tests/*.py | head -5; grep -n "\"land-fix\"\|'land-fix'" tests/*.py | head -5
Exit: 0
Output:
    tests/test_factory_agent.py
    tests/test_prompts.py
    tests/test_train.py
    tests/test_factory_seed.py:428:    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    tests/test_factory_seed.py:451:    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R1", False)
    tests/test_factory_seed.py:456:    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, True)
    tests/test_factory_seed.py:458:    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R2", False)
    tests/test_factory_seed.py:463:    code, out = _run(capsys, factory.cmd_seed_spec, root, BUG, None, False)
    tests/test_autopilot.py:3247:        code, out = _run(capsys, factory.cmd_autopilot_agent, root, task, seed)
    tests/test_machine.py:661:    "autopilot": lambda root: factory.cmd_autopilot_agent(root, "wave", None),
    tests/test_factory_agent.py:1259:        ("land-fix", "builder", None, 1, "land"), ("land-review", "code", None, 1, "land"),
    tests/test_factory_edits.py:176:    assert factory.session_edits(root, folder, "builder", "land-fix", "s-1", before)
    tests/test_land.py:5095:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-fix", None, None)
    tests/test_land.py:5123:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-fix", None, None)
    tests/test_land.py:5184:    assert _run(capsys, factory.cmd_agent, tree, "001", "land-fix", None, None)[0] == 0

### Call 26

Command:
    grep -n "train-resolve" tests/test_factory_agent.py tests/test_train.py | head -8; sed -n 405,435p tests/test_factory_seed.py; sed -n 3220,3260p tests/test_autopilot.py; sed -n 5070,5100p tests/test_land.py
Exit: 0
Output:
        folder = tree / ".sdlc" / "work" / tree.name
        assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[0] == 0
        assert _run(capsys, factory.landing.cmd_land_fix, tree, "001", _asked(folder), False)[0] == 0
        intent = folder / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace("\nid:", "\ncloses: [12]\nid:"))
        (folder / "runs" / "builder.sessions").write_text("a-builder-session\n", encoding="utf-8")
        step, sessions = folder / factory.LAND_STEP, folder / "runs" / "builder.sessions"
        before = {p: p.read_bytes() if p.is_file() else None for p in (step, sessions)}

        def refuse(root: Path, line: str) -> None:
            raise OSError("the ledger is locked")

        started: list = []
        monkeypatch.setattr(factory, "_append_ledger", refuse)
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: started.append(argv))
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-fix", None, None)
        assert code == 1, out
        assert out["refusals"][0].startswith("couldn't record the intent's closes: in the ledger:")
        assert {p: p.read_bytes() if p.is_file() else None for p in (step, sessions)} == before
        assert started == [], "no session started"

### Call 27

Command:
    sed -n 1770,1830p tests/test_train.py; grep -n "^def _seeded" -A25 tests/test_factory_seed.py; grep -n "^def _repo\b\|^def _repo(\|^def _under_lock\|^def _common\|^ENABLED\|^S1 " -A12 tests/test_autopilot.py | head -60
Exit: 0
Output:
    575-    assert [i["id"] for i in ap.candidates(ITEMS, every)] == ["2026-11-21-1", "2026-11-21-2"]
    576-    themed = ap.bounds_of(None, ["drafts"], 5, 1, None)
    577-    assert [i["id"] for i in ap.candidates(ITEMS, themed)] == ["2026-11-21-1"]
    578-    named = ap.bounds_of(["2026-11-21-2", "2026-11-21-3"], None, 5, 1, None)
    579-    assert [i["id"] for i in ap.candidates(ITEMS, named)] == ["2026-11-21-2"], "never decide"
    580-    state = {"seeds": {"2026-11-21-1": {"change": "009-x"}}}
    --
    823:def _repo(tmp_path: Path, toml: str = ENABLED) -> Path:
    824-    root = tmp_path / "main"
    825-    root.mkdir(parents=True)
    826-    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    827-    (root / ".sdlc" / "work").mkdir(parents=True)
    828-    (root / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8")
    829-    (root / ".sdlc" / "factory.toml").write_text(toml, encoding="utf-8")
    830-    _git(root, "init", "-q", "-b", "main")
    831-    _git(root, "add", "-A")
    832-    _git(root, "commit", "-q", "-m", "init")
    833-    return root
    834-
    835-

### Call 28

Command:
    grep -n "^def " tests/factory_helpers.py | head -60; grep -n "\"fix\", None\|'fix', None\|\"fix\", \"builder\"" tests/*.py | head -5
Exit: 0
Output:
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
    tests/test_factory_agent.py:1256:        ("rework", "builder", 1, 1, "rework"), ("fix", "builder", 1, 1, "gate-fix"),
    tests/test_factory_agent.py:1278:    assert factory.purpose_of("fix", "builder", 2, 1, None, [fix]) == "gate-fix"
    tests/test_factory_gate.py:76:    code, out = _run(capsys, factory.cmd_agent, root, "008", "fix", None, None)
    tests/test_factory_gate.py:646:    code, out = _run(capsys, factory.cmd_agent, root, "008", "fix", None, None)
    tests/test_factory_gate.py:1172:    assert line in prompt({**state, "next": "fix", "round": 1}, "fix", "builder")

### Call 29

Command:
    sed -n 50,85p tests/test_factory_gate.py; sed -n 268,360p tests/factory_helpers.py
Exit: 0
Output:
        """A run whose rounds ran out with a change kept every round, escalated by the approver."""
        for n in range(1, rounds + 1):
            _round(root, n, code="CHANGES")
            _verified(root, n, kept=[f"code: code fix {n}"])
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decision.md").write_text(decision, encoding="utf-8")
        return folder


    def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
        return _run(capsys, factory.cmd_restart, root, "008", words)


    # ---------------------------------------------------------------- a build starts current (101)


    needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")


    def _commit_on_main(root: Path, name: str, text: str) -> None:

### Call 30

Command:
    sed -n 5103,5135p tests/test_land.py; grep -n "^def _gated\|^def _ready\|^def _asked" -A6 tests/test_land.py | head -40
Exit: 0
Output:
    456-    """A change made by `sdlc.py new`, built (its README's first line), at `stage: test` with the
    457-    approver's READY and its proposed impact, as a factory run leaves one: with `reviewed`, one
    458-    build round, snapshotted, that every reviewer at the full depth passed."""
    459-    code, _, said = factory._sdlc(["new", slug, "--tier", "1", "--worktree"], root)
    --
    2103:def _gated(tmp_path: Path) -> Path:
    2104-    """A scratch repo whose base branch names a check, `true`."""
    2105-    root = _repo(tmp_path)
    2106-    (root / ".sdlc").mkdir()
    2107-    (root / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "true"\n', encoding="utf-8")
    2108-    _git(root, "add", "-A")
    2109-    _git(root, "commit", "-q", "-m", "a gate")
    --
    5049:def _asked(folder: Path, words: str = FIX_WORDS, ident: str = "R1", kind: str = "fix") -> str:
    5050-    """The person's words for a fix, as the land skill writes them: a ticked line at the end of
    5051-    the change's `decisions.md`, whose id, never the words, reaches the command line."""
    5052-    path = folder / "decisions.md"
    5053-    head = path.read_text(encoding="utf-8") if path.is_file() else "# Decisions\n\n"
    5054-    line = f"- [x] {ident} (person, {kind}): {words}\n"
    5055-    if line not in head:

### Call 31

Command:
    grep -n "^WATCHED\|^def watched_texts" -A14 plugins/factory/scripts/factory.py | head -50
Exit: 0
Output:
    5098-PERSON_FROM_MISSING = "missing"
    5099-
    5100-
    5101-def session_marker() -> dict[str, str]:
    --
    5167:def watched_texts(folder: Path) -> dict[str, bytes | None]:
    5168-    """Each of `WATCHED` as it stands in change `folder`, its bytes, or None when it isn't there."""
    5169-    out: dict[str, bytes | None] = {}
    5170-    for rel in WATCHED:
    5171-        try:
    5172-            out[rel] = (folder / rel).read_bytes()
    5173-        except OSError:
    5174-            out[rel] = None
    5175-    return out
    5176-
    5177-
    5178-def session_edits(
    5179-    root: Path,
    5180-    folder: Path,
    5181-    role: str,

### Call 32

Command:
    grep -n "def _unvouched_refusal" -A16 plugins/factory/scripts/factory.py; grep -n "_unvouched_refusal(" plugins/factory/scripts/*.py | head
Exit: 0
Output:
    5339-        return None
    5340-    rel = path.relative_to(folder).as_posix()
    5341-    return (f"{rel} isn't a record the script wrote: remove it, then run this again; nothing "
    5342-            "was run")  # fmt: skip
    5343-
    5344-
    5345-def landed_build(root: Path) -> str:
    5346-    """The change as a landing gates it: its commit, rebased onto the base branch."""
    5347-    return (_git(root, "rev-parse", "HEAD") or "")[:16]
    5348-
    5349-
    5350-# The gate a person runs by hand, `sdlc.py gate NNN`, and its record `build/gate.md`: on a factory
    5351-# run at `stage: test` it clears the approver's `gate` reasons, while its last attempt is a PASS on
    plugins/factory/scripts/factory.py:5335:def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
    plugins/factory/scripts/factory.py:7193:        if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:7203:        if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:7252:    if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:11161:    if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:11208:    if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/landing.py:1947:        why = factory._unvouched_refusal(root, folder, path)

### Call 33

Command:
    grep -n "SEED_MOVES" -B3 -A12 plugins/factory/scripts/factory.py | sed -n 1,80p | grep -v "^--$" | tail -40
Exit: 0
Output:
    12695-    if not folder.is_dir():
    12696-        out["refusals"].append(f"no seed folder for {seed}: run seed {seed} first")
    12697-        return emit(out, 1)
    12698-    text, meta, title = _seed_draft(folder)
    12758-        moved = seeded_spec(scaffold, draft.read_text(encoding="utf-8"), number)
    12759-        target.write_text(moved, encoding="utf-8", newline="\n")
    12760-        draft.unlink()
    12761:    for rel in SEED_MOVES:
    12762-        if (folder / rel).is_file():
    12763-            (change / rel).parent.mkdir(parents=True, exist_ok=True)
    12764-            shutil.move(folder / rel, change / rel)
    12765-    try:
    12766-        record_closes(main, change)
    12767-    except OSError as e:
    12768-        out["refusals"].append(f"couldn't record the intent's closes: in the ledger: {e}; rerun")
    12769-        return emit(out, 1)
    12770-    code, data, said = _sdlc(["sync", number], main)
    12771-    out["sync"] = data if data is not None else {"error": said.strip()[-300:] or f"exit {code}"}
    12772-    out["synced"] = code == 0
    12773-    out.update(worktree=str(tree), head=_git(tree, "rev-parse", "--short", "HEAD"))

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old1 = '''SEED_MOVES = (Path("runs") / "spec-writer.sessions", COSTS, SPEC_QUESTIONS, Path("decisions.md"))'''
    new1 = '''SEED_MOVES = (
        Path("runs") / "spec-writer.sessions", COSTS, SPEC_QUESTIONS, Path("decisions.md"),
        SESSION_STARTS,
    )'''
    old2 = '''    for rel in SEED_MOVES:
            if (folder / rel).is_file():
                (change / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.move(folder / rel, change / rel)
    '''
    new2 = '''    # The sessions' start rows, vouched under the seed's folder, are vouched again under the
        # change's, so its first new session can add to them (454 R5).
        starts = folder / SESSION_STARTS
        trusted = starts.read_text(encoding="utf-8") if vouched(main, folder, starts) else None
        for rel in SEED_MOVES:
            if (folder / rel).is_file():
                (change / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.move(folder / rel, change / rel)
        if trusted is not None:
            with suppress(OSError):
                _vouch(main, change, change / SESSION_STARTS, trusted)
    '''
    old3 = '''    Path("runs") / "resolver.sessions", MACHINE_WAITS, MACHINE_USE,
    )  # fmt: skip'''
    new3 = '''    Path("runs") / "resolver.sessions", MACHINE_WAITS, MACHINE_USE, SESSION_STARTS,
    )  # fmt: skip'''
    for o, n in ((old1, new1), (old2, new2), (old3, new3)):
        assert s.count(o) == 1, o
        s = s.replace(o, n)
    p.write_text(s)
    EOF
    grep -n "^SEED_MOVES\|^RESOLVE_RECORDS\|^SESSION_STARTS" plugins/factory/scripts/factory.py
Exit: 0
Output:
    5348:SESSION_STARTS = Path("runs") / "session-start.jsonl"
    11602:RESOLVE_RECORDS = (
    11802:SEED_MOVES = (

### Call 35

Command:
    grep -n "def test_an_agent_runs_as_its_own_session" -A32 tests/test_factory_agent.py
Exit: 0
Output:
    621-    assert argv[0] == "-p" and argv[1].startswith("Change folder: .sdlc/work/")
    622-    assert argv.count("--verbose") == 1, "stream-json needs it in print mode"
    623-    flags = [a for a in argv[2:] if a != "--verbose"]
    624-    pairs = dict(zip(flags[::2], flags[1::2], strict=True))
    625-    assert pairs["--agent"] == "sdlc-factory:builder" and pairs["--model"] == "opus"
    626-    assert pairs["--permission-mode"] == "auto" and pairs["--output-format"] == "stream-json"
    627-    assert pairs["--session-id"] == session[0] == out["session"]
    628-
    629-    # A mend resumes the same builder, with its context, and writes over the report it mends:
    630-    # one `verdicts` names, here a report without its evidence.
    631-    (folder / "build" / "round-1.md").write_text("Built, no evidence.\n", encoding="utf-8")
    632-    code, out = _run(capsys, factory.cmd_agent, worktree, "008", "mend", "builder", None)
    633-    assert code == 0 and claude()[-1]["argv"][-2:] == ["--resume", session[0]]
    634-    assert (folder / "runs" / "builder.sessions").read_text().split() == session
    635-
    636-
    637-DISAGREEING = "Both kept changes are in the code.\n\nVERDICT: CHANGES\n\nVERDICT: PASS\n"
    638-
    639-
    640-def test_a_reviewer_s_disagreeing_verdicts_are_mended_by_the_same_reviewer(

### Call 36

Command:
    grep -n "^def _review_prompt" -A12 tests/test_factory_agent.py; grep -n "^def _answering" -A12 tests/test_factory_agent.py
Exit: 0
Output:
    1508-    )
    1509-    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", role, None)
    1510-    return code, out, seen
    1511-
    1512-
    1513-def test_a_narrowed_review_is_told_the_answer(tmp_path, capsys, monkeypatch) -> None:
    1514-    """257 R10: a narrowed round's reviewer is told the answer, the round before and the delta,
    1429:def _answering(root: Path, monkeypatch) -> Path:
    1430-    """Round 1 reviewed and passed, two of its reviewer's decisions answered, the builder's session
    1431-    on record, and a stand-in builder that answers with a short report."""
    1432-    folder = root / ".sdlc" / "work" / NAME
    1433-    _round(root, 1)
    1434-    (folder / "decisions.md").write_text(ANSWERS, encoding="utf-8", newline="\n")
    1435-    (folder / "runs").mkdir(exist_ok=True)
    1436-    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8", newline="\n")
    1437-    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered it."], None, None))
    1438-    return folder
    1439-
    1440-
    1441-def _decide(root: Path, capsys, decision: str) -> dict:

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_agent.py")
    s = p.read_text()
    old = "    _files,\n    _from_main,\n    _git,\n    _on_main,\n"
    new = "    _files,\n    _fixed,\n    _from_main,\n    _gate,\n    _gate_config,\n    _git,\n    _on_main,\n"
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = '''        "session": session, "role": "builder", "model": "opus", "cost_usd": 0.5,'''
    new2 = '''        "session": session, "role": "builder", "model": "opus", "effort": "medium",
            "model_from": "config", "cost_usd": 0.5,'''
    assert s.count(old2) == 1
    s = s.replace(old2, new2)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "effort or cost_row or resumed_session or records_its_figures" 2>&1 | tail -30
Exit: 0
Output:
            """454 R6: every `costs.jsonl` row names the effort passed (null with no flag) and whose
            choice the model was: `config` from the config, `person` for Fable by the person's word."""
            root = _change(tmp_path)
            folder = root / ".sdlc" / "work" / NAME
            figures = {"cost_usd": 0.5}
            monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Built."], None, figures))
            assert _run(capsys, factory.cmd_agent, root, "008", "build", None, None)[0] == 0
            _build_report(root, 1)
            _on_main(root, '[effort]\ncode = "default"\n')
            monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["VERDICT: PASS\n"], None,
                                                                       figures))  # fmt: skip
    >       assert _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)[0] == 0
    E       assert 1 == 0

    tests/test_factory_agent.py:355: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_every_session_the_factory_starts_gets_its_effort
    FAILED tests/test_factory_agent.py::test_a_resumed_session_keeps_its_model_and_effort
    FAILED tests/test_factory_agent.py::test_each_cost_row_names_its_effort_and_whose_model
    3 failed, 8 passed, 162 deselected in 3.97s

### Call 38

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "every_session_the_factory" 2>&1 | grep -E "^E|Error" | head -20; sed -n 155,165p tests/factory_helpers.py
Exit: 0
Output:
    E           AssertionError: ('security', {'refusals': ["verdicts says 'stop', not 'review'"]})
    E           assert (1 == 0)
    tests/test_factory_agent.py:294: AssertionError
    def _build_report(root: Path, n: int, *lines: str) -> None:
        folder = root / ".sdlc" / "work" / NAME / "build"
        folder.mkdir(parents=True, exist_ok=True)
        text = "Built slice 1.\n" + "".join(lines) + EVIDENCE
        (folder / f"round-{n}.md").write_text(text, encoding="utf-8")
        _recorded(folder / f"round-{n}.md")


    def said_calls(text: str) -> list[dict]:
        """The calls a reply's `## Evidence` says its session ran: each `$ ` line, exiting 0 unless an
        `exit:` line typed after it says otherwise. The code never reads that line (evidence.py, 244);

### Call 39

Command:
    cat > /tmp/probe454.py <<'EOF'
    import sys, json
    sys.path.insert(0, "tests")
    from factory_helpers import _change, _run, _build_report, factory, _verdicts
    import pytest
    EOF
    uv run --group dev python - <<'EOF'
    import sys, json, tempfile
    from pathlib import Path
    sys.path.insert(0, "tests")
    from factory_helpers import _change, _build_report, factory, NAME
    import io, contextlib
    tmp = Path(tempfile.mkdtemp())
    root = _change(tmp)
    factory._claude = lambda argv, cwd: (0, ["Built it.\n"], None, None)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        factory.cmd_agent(root, "008", "build", None, None)
    _build_report(root, 1)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        factory.cmd_verdicts(root, "008", None) if hasattr(factory, "cmd_verdicts") else None
    out = json.loads(buf.getvalue())
    print(out.get("next"), out.get("way"), out.get("problems"))
    EOF
Exit: 0
Output:
    stop mend ["build/round-1.md: its session's evidence record wasn't written (the session gave no stream to read its calls from): no command it cites can be checked"]

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_agent.py")
    s = p.read_text()
    old = '''def test_every_session_the_factory_starts_gets_its_effort(tmp_path, capsys, monkeypatch) -> None:
        """454 R4: `agent` passes each new session `--effort` from `effort_for()`: the builder its
        key, the security reviewer `high`, the code reviewer `medium`; a role set to `default` gets no
        flag. (The resolver's is pinned in `tests/test_train.py`, the seed spec-writer's in
        `tests/test_factory_seed.py`, autopilot's in `tests/test_autopilot.py`.)"""
        root = _change(tmp_path)
        seen = _sessions(monkeypatch, "Built it.\\n")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and _flag(seen[-1], "--effort") == "medium" and out["effort"] == "medium"
        assert seen[-1].index("--effort") == seen[-1].index("--model") + 2, "beside the model"
        _build_report(root, 1)
        seen = _sessions(monkeypatch)
        for role, effort in (("security", "high"), ("code", "medium")):
            code, out = _run(capsys, factory.cmd_agent, root, "008", "review", role, None)
            assert code == 0 and _flag(seen[-1], "--effort") == effort, (role, out)
        _on_main(root, '[effort]\\ntest = "default"\\n')
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "test", None)
        assert code == 0 and "--effort" not in seen[-1] and out["effort"] is None, out
    '''
    new = '''def test_every_session_the_factory_starts_gets_its_effort(
        tmp_path, capsys, claude, monkeypatch
    ) -> None:
        """454 R4: `agent` passes each new session `--effort` from `effort_for()`: the builder its
        key, the security reviewer `high`, the code reviewer `medium`; a role set to `default` gets no
        flag. (The resolver's is pinned in `tests/test_train.py`, the seed spec-writer's in
        `tests/test_factory_seed.py`, autopilot's in `tests/test_autopilot.py`.)"""
        root = _change(tmp_path)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        argv = claude()[-1]["argv"]
        assert code == 0 and _flag(argv, "--effort") == "medium" and out["effort"] == "medium"
        assert argv.index("--effort") == argv.index("--model") + 2, "beside the model"
        _build_report(root, 1)
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", "VERDICT: PASS")
        for role, effort in (("security", "high"), ("code", "medium")):
            code, out = _run(capsys, factory.cmd_agent, root, "008", "review", role, None)
            assert code == 0 and _flag(claude()[-1]["argv"], "--effort") == effort, (role, out)
        _on_main(root, '[effort]\\ntest = "default"\\n')
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "test", None)
        assert code == 0 and "--effort" not in claude()[-1]["argv"] and out["effort"] is None, out
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)

    old = '''    # Nor does a new session add to a record the script didn't write.
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    '''
    new = '''    # Nor does a new session add to a record the script didn't write.
        _gate_config(root, "true")
        _fixed(root)
        assert _gate(root, capsys)[0] == 0 and _verdicts(root, capsys)["next"] == "review"
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)

    old = '''def test_each_cost_row_names_its_effort_and_whose_model(tmp_path, capsys, monkeypatch) -> None:
        """454 R6: every `costs.jsonl` row names the effort passed (null with no flag) and whose
        choice the model was: `config` from the config, `person` for Fable by the person's word."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        figures = {"cost_usd": 0.5}
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Built."], None, figures))
        assert _run(capsys, factory.cmd_agent, root, "008", "build", None, None)[0] == 0
        _build_report(root, 1)
        _on_main(root, '[effort]\\ncode = "default"\\n')
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["VERDICT: PASS\\n"], None,
                                                                   figures))  # fmt: skip
        assert _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)[0] == 0
    '''
    new = '''def test_each_cost_row_names_its_effort_and_whose_model(
        tmp_path, capsys, claude, monkeypatch
    ) -> None:
        """454 R6: every `costs.jsonl` row names the effort passed (null with no flag) and whose
        choice the model was: `config` from the config, `person` for Fable by the person's word."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        figures = {"cost_usd": 0.5}
        monkeypatch.setenv("FAKE_CLAUDE_FIGURES", _figures(0.5))
        assert _run(capsys, factory.cmd_agent, root, "008", "build", None, None)[0] == 0
        _build_report(root, 1)
        _on_main(root, '[effort]\\ncode = "default"\\n')
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", "VERDICT: PASS")
        assert _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)[0] == 0
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "^def _sessions" tests/test_factory_agent.py
Exit: 0
Output:
    271:def _sessions(monkeypatch, reply: str = "VERDICT: PASS\n") -> list[list[str]]:

### Call 41

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "effort or cost_row or resumed_session or records_its_figures" 2>&1 | grep -E "^E |passed|failed|Error" | head -20
Exit: 0
Output:
    11 passed, 162 deselected in 4.57s

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    old = '''    assert argv[argv.index("--model") + 1] == "sonnet", argv
        session = out["session"]
        assert (runs / "resolver.sessions").read_text(encoding="utf-8").split() == [session]'''
    new = '''    assert argv[argv.index("--model") + 1] == "sonnet", argv
        assert argv[argv.index("--effort") + 1] == "medium", "454 R4: the resolver's own effort"
        session = out["session"]
        assert (runs / "resolver.sessions").read_text(encoding="utf-8").split() == [session]'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 436,470p tests/test_factory_seed.py
Exit: 0
Output:
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R1", False)
        assert code == 0, out
        argv = session.calls[-1]["argv"]
        assert argv[2] == factory.prompt_part("spec", "revise", words="drop the table")
        assert argv[-2:] == ["--resume", sessions[0]]
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, True)
        assert code == 0 and session.calls[-1]["argv"][2] == factory.prompt_part("spec", "recheck")
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R2", False)
        assert code == 1 and "R2" in out["refusals"][0]

        calls = len(session.calls)
        _run(capsys, factory.cmd_seed, root, BUG)
        code, out = _run(capsys, factory.cmd_seed_spec, root, BUG, None, False)
        assert code == 1 and "intent.md" in out["refusals"][0], out
        (root / SEEDS / BUG / "intent.md").write_text(_draft(1), encoding="utf-8")
        code, out = _run(capsys, factory.cmd_seed_spec, root, BUG, None, False)
        assert code == 1 and "Tier 2" in out["refusals"][0], out
        code, out = _run(capsys, factory.cmd_seed_spec, root, FILED, None, False)
        assert code == 1 and "seed " + FILED in out["refusals"][0], out
        assert len(session.calls) == calls, "a refusal runs no agent"

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    s = p.read_text()
    old = '''    sessions = (folder / "runs" / "spec-writer.sessions").read_text(encoding="utf-8").split()
        assert len(sessions) == 1
        [row] = factory.cost_rows(folder)'''
    new = '''    sessions = (folder / "runs" / "spec-writer.sessions").read_text(encoding="utf-8").split()
        assert len(sessions) == 1
        # 454 R4, R5: the spec-writer's own effort, and the start a resume keeps.
        assert argv[argv.index("--effort") + 1] == "high", argv
        assert factory.session_start(root, folder, sessions[0])["effort"] == "high"
        [row] = factory.cost_rows(folder)'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    assert argv[-2:] == ["--resume", sessions[0]]
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, True)'''
    new = '''    assert argv[-2:] == ["--resume", sessions[0]]
        assert argv[argv.index("--effort") + 1] == "high", "a resume keeps its start's effort"
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, True)'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)

    p = Path("tests/test_autopilot.py")
    s = p.read_text()
    old = '''# ---------------------------------------------------------------- 448. the host's deploy
    '''
    new = '''@pytest.mark.parametrize("task", ["wave", "intent"])
    def test_autopilots_sessions_get_their_effort(tmp_path, capsys, monkeypatch, task) -> None:
        """454 R4, R5: the planner and the intent-writer start at their own `[effort]` key, the
        base branch's, each start a vouched row in the run's folder; `default` passes no flag."""
        seen: list[list[str]] = []
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: seen.append(argv) or (0, ["Done."],
                                                                                        None, None))
        key = "autopilot-planner" if task == "wave" else "intent-writer"
        for effort in ("low", "default"):
            root = _repo(tmp_path / effort, ENABLED + f'[effort]\\n{key} = "{effort}"\\n')
            (_common(root) / factory.AUTOPILOT_STATE).write_text('{"id": "run-1"}', encoding="utf-8")
            run = root / factory.REPORTS / "autopilot" / "run-1"
            (run / "briefs").mkdir(parents=True)
            brief = "wave.md" if task == "wave" else f"intent-{S1}.md"
            (run / "briefs" / brief).write_text("Do it.\\n", encoding="utf-8")
            with _under_lock(root, monkeypatch) as held:
                assert held
                seed = None if task == "wave" else S1
                code, out = _run(capsys, factory.cmd_autopilot_agent, root, task, seed)
            assert code == 0, out
            argv = seen[-1]
            if effort == "default":
                assert "--effort" not in argv, argv
            else:
                assert argv[argv.index("--effort") + 1] == "low", argv
            row = factory.session_start(root, run, out["session"])
            assert row is not None and (row["role"], row["effort"]) == (key, effort), row


    # ---------------------------------------------------------------- 448. the host's deploy
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py -k "sessions_get_their_effort" tests/test_factory_seed.py::test_seed_spec_runs_in_the_main_checkout_and_files_in_the_seed_folder 2>&1 | grep -E "^E |passed|failed|Error" | head -20
Exit: 0
Output:
    2 passed, 129 deselected in 0.92s

### Call 44

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_seed.py::test_seed_spec_runs_in_the_main_checkout_and_files_in_the_seed_folder tests/test_train.py::test_a_train_conflict_goes_to_the_resolver_with_every_change 2>&1 | grep -E "^E |passed|failed|Error|skipped" | head -20
Exit: 0
Output:
    2 passed in 7.51s

### Call 45

Command:
    grep -n "^def _builder_edits" -A16 tests/test_land.py; grep -n "^from\|^import\|^    factory,\|^)" tests/test_land.py | head -20
Exit: 0
Output:
    9:from __future__ import annotations
    11:import ast
    12:import contextlib
    13:import importlib.util
    14:import io
    15:import json
    16:import os
    17:import re
    18:import shutil
    19:import subprocess
    20:import sys
    21:from pathlib import Path
    23:import in_process
    24:import intents
    25:import pytest
    26:from factory_helpers import _recorded, git_calls, said_calls
    27:from in_process import REAL_PROCESS_TESTS, InProcessRefused
    28:from train_driver import drive_train
    61:)
    455:) -> Path:

### Call 46

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_a_landing_fix_resumes_the_builder_as_it_started 2>&1 | grep -E "^E |passed|failed|Error|skipped" | head -20
Exit: 0
Output:
    1 passed in 1.87s

### Call 47

Command:
    sed -n 1945,1965p tests/test_autopilot.py
Exit: 0
Output:
        monkeypatch.setenv("VIRTUAL_ENV", str(env))
        return own, str(person)


    def test_child_env_leaves_out_the_plugins_environment(monkeypatch, tmp_path) -> None:
        """332 R6: `child_env()` starts from `host_env()`: neither it nor `child_env(2)` holds the
        running environment's `bin` or its `VIRTUAL_ENV`, while the person's `PATH` entry, and what
        `test_child_env_drops_the_markers_and_sets_the_share` asserts, still hold."""
        own, person = _fake_env(monkeypatch, tmp_path)
        for name in MARKERS:
            monkeypatch.setenv(name, f"{name}-value")
        for env in (factory.child_env(), factory.child_env(9)):
            assert env["PATH"] == person and "VIRTUAL_ENV" not in env, env
            assert not [n for n in MARKERS if n in env], env
        assert factory.child_env(9)["SDLC_CPUS"] == "9"


    @pytest.mark.parametrize("pinned", [False, True])
    def test_sdlc_runs_without_the_factorys_environment(monkeypatch, tmp_path, pinned) -> None:
        """332 R7: `_sdlc()` starts from `host_env()`, then drops `UNSET_FOR_SDLC`: `sdlc.py` sees no

### Call 48

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py -k disables_workflows 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E           AssertionError: assert '0' == '1'
    E
    E             - 1
    E             + 0
    1 failed, 130 deselected in 0.41s

### Call 49

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py -k "child_env" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    4 passed, 127 deselected in 0.25s

### Call 50

Command:
    grep -n "^    _escalated,\|^    _restart,\|^    _files," tests/test_factory_agent.py; grep -n "^def _files" -A12 tests/factory_helpers.py; uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "fable" 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    27:    _escalated,
    28:    _files,
    36:    _restart,
    366:def _files(folder: Path) -> dict[str, bytes]:
    367-    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*")
    368-            if p.is_file()}  # fmt: skip
    369-
    370-
    371-# ---------------------------------------------------------------- gates share the machine (101)
    372-
    373-
    374-FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    375-
    376-
    377-# ---------------------------------------------------------------- a run upgraded to Tier 2 (112)
    378-
    E           TypeError: cmd_start() takes 3 positional arguments but 4 were given
    E       AttributeError: module 'factory_under_test' has no attribute 'cmd_fable'
    E       AttributeError: module 'factory_under_test' has no attribute 'cmd_fable'
    3 failed, 173 deselected in 0.87s

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    reps = [
    ('''def cmd_start(root: Path, ident: str, purpose: str) -> int:''',
     '''def cmd_start(root: Path, ident: str, purpose: str, model: str | None = None) -> int:'''),
    ('''    it still starts by itself once they land (421). Never under autopilot, which asks nothing."""
        out, folder = _start_out(root, ident, purpose)''',
     '''    it still starts by itself once they land (421). Never under autopilot, which asks nothing.
        `model` `fable` shows the run with the builder on Fable (454 R8), recorded by `fable` after the
        yes, never here."""
        out, folder = _start_out(root, ident, purpose, fable=model == FABLE)'''),
    ('''def _start_out(root: Path, ident: str, purpose: str) -> tuple[dict, Path | None]:
        """`start`'s reading, and the change folder, writing nothing: `hold --release`, `hold --wait`
        and the landing's `released_by()` read a change as `start` would."""''',
     '''def _start_out(
        root: Path, ident: str, purpose: str, fable: bool = False
    ) -> tuple[dict, Path | None]:
        """`start`'s reading, and the change folder, writing nothing: `hold --release`, `hold --wait`
        and the landing's `released_by()` read a change as `start` would. With `fable`, the run
        `--model fable` names, or why it can't (`fable_refusals()`, 454 R8); `fable` (the command)
        reads it the same way."""'''),
    ('''    out["instructions"] = []
        # A `claude` newer''',
     '''    out["instructions"] = []
        out["fable"] = None
        # A `claude` newer'''),
    ('''    # Each role's model, at either depth, so the gate shows the run's cost before it starts.
        # The light depth's reviewers for this change's tier, as `depth()` will expect them.
        out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}
        out["models_at"] = {
            level: {role: model_for(role, cfg, tier, level) for role in ROLES}
            for level in ("light", "full")
        }
        # A park''',
     '''    # The light depth's reviewers for this change's tier, as `depth()` will expect them.
        out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}
        # A park'''),
    ('''        if purpose == "spec" and tier == 1:
                out["refusals"].append("a Tier 1 change has no spec: its intent's Approach is the spec")
        # Each gate's question''',
     '''        if purpose == "spec" and tier == 1:
                out["refusals"].append("a Tier 1 change has no spec: its intent's Approach is the spec")
        if fable:
            out["refusals"] += fable_refusals(root, purpose, stage, out)
        # Each role's model and effort, at either depth, so the gate shows the run's cost before it
        # starts: the builder on Fable by `--model fable`, or by the person's record for the run
        # (454 R8, R11), so a rerun inside a Fable run shows it too.
        restart = out.get("restart")
        first = restart["round"] if restart else next_first(folder)
        chosen = fable or (purpose == "build" and fable_recorded(root, folder, first))
        out["models_at"], out["efforts_at"] = run_models(root, folder, cfg, tier, chosen)
        if fable:
            rnd = restart["round"] if restart else newest_round(folder) + 1
            out["fable"] = fable_offer(True, rnd)
        elif restart and purpose == "build":
            offered = not chosen and not is_fable(model_for("builder", cfg, tier, "full"))
            why = fable_reasons(root, ident, folder, restart) if offered else []
            out["fable"] = fable_offer(False, restart["round"], offered, why)
        # Each gate's question'''),
    ('''        out["preview"] = build_preview(
                out, check, spec, _sensitive(root, base), waits=waits, note=note
            )''',
     '''        out["preview"] = build_preview(
                out, check, spec, _sensitive(root, base), waits=waits, note=note
            )
            # The preview the Fable answer carries (454 R8, R10): the run as shown, or, offered on a
            # restart, the run with the builder on Fable.
            if offer := out["fable"]:
                if offer["chosen"]:
                    offer["preview"] = out["preview"]
                elif offer["offered"]:
                    models, efforts = run_models(root, folder, cfg, tier, True)
                    offer["preview"] = build_preview(
                        {**out, "models_at": models, "efforts_at": efforts}, check, spec,
                        _sensitive(root, base), waits=waits, note=note,
                    )  # fmt: skip'''),
    ('''    arg("--for", dest="purpose", choices=sorted(STARTS), required=True),
    )
    def cli_start(root: Path, args) -> int:
        if ENTRY_ID_RE.match(args.id):
            # A register id: the seed form, which opens no change before the yes (261 R4).
            return cmd_seed_start(root, args.id, args.purpose)
        return cmd_start(root, args.id, args.purpose)''',
     '''    arg("--for", dest="purpose", choices=sorted(STARTS), required=True),
        arg("--model", choices=[FABLE], help="show the run with its builder on Fable (454)"),
    )
    def cli_start(root: Path, args) -> int:
        if ENTRY_ID_RE.match(args.id):
            # A register id: the seed form, which opens no change before the yes (261 R4).
            return cmd_seed_start(root, args.id, args.purpose, args.model)
        return cmd_start(root, args.id, args.purpose, args.model)'''),
    ]
    for o, n in reps:
        assert s.count(o) == 1, o[:80]
        s = s.replace(o, n)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 52

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "fable" 2>&1 | grep -E "^E |passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: {'refusals': ["fable is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert (1 == 0)
    1 failed, 2 passed, 173 deselected in 1.37s

### Call 53

Command:
    grep -rn "AGENT_SESSION" tests/conftest.py tests/factory_helpers.py | head; grep -rn "delenv(factory.AGENT_SESSION_ENV" tests/*.py | head -3
Exit: 0
Output:
    tests/conftest.py:178:    `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
    tests/conftest.py:181:    monkeypatch.delenv("SDLC_FACTORY_AGENT_SESSION", raising=False)
    tests/test_factory_agent.py:419:    monkeypatch.delenv(factory.AGENT_SESSION_ENV)
    tests/test_factory_agent.py:2399:    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)

### Call 54

Command:
    sed -n 170,185p tests/conftest.py; uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "fable" 2>&1 | grep -E "^tests.*Error|^E  |test_.*FAILED|^FAILED" | head
Exit: 0
Output:
        agent it starts `SDLC_MACHINE_HELD`, and a `check` a test runs would count it. A test that
        needs it sets it itself."""
        monkeypatch.delenv("SDLC_MACHINE_HELD", raising=False)


    @pytest.fixture
    def as_the_person(monkeypatch) -> None:
        """A test that runs `tell` as the person, never an agent (426): a factory agent's session sets
        `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
        running the suite would see the person's write refused. Named, never autouse: a test of that
        refusal sets the variable itself and still sees it."""
        monkeypatch.delenv("SDLC_FACTORY_AGENT_SESSION", raising=False)


    def _factory_scripts() -> list[ModuleType]:
        """Every copy of `factory.py` the test modules loaded by path: those with a
    E       AssertionError: {'refusals': ["fable is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert (1 == 0)
    tests/test_factory_agent.py:464: AssertionError
    FAILED tests/test_factory_agent.py::test_a_restart_on_fable_records_the_new_runs_first_round

### Call 55

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "fable" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    3 passed, 173 deselected in 1.49s

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    reps = [
    ('''RUN_KEYS = ("tier", "reviewers", "rounds", "light", "models_at", "max_runs", "mode", "ui")''',
     '''RUN_KEYS = (
        "tier", "reviewers", "rounds", "light", "models_at", "max_runs", "mode", "ui", "efforts_at",
        "fable",
    )  # fmt: skip'''),
    ('''def _run_fields(root: Path, tier: int | None) -> dict:
        """The run's `RUN_KEYS` for a change of `tier`, from the base branch's `factory.toml` alone,
        so a change and the seed it opened as read the same run, and a run approved before a fresh
        reads the base branch's config as a run started after it would."""
        base = _base(root)
        text = (_git(root, "show", f"{base}:{CONFIG_FILE.as_posix()}") if base else None) or ""
        cfg, _ = load_config(root, text=text)
        return {
            "tier": tier, "reviewers": cfg["reviewers"], "rounds": cfg["rounds"],
            "light": {**cfg["light"], "reviewers": light_reviewers(cfg, tier)},
            "models_at": {
                level: {role: model_for(role, cfg, tier, level) for role in ROLES}
                for level in ("light", "full")
            },
            "max_runs": max_runs(cfg), "mode": cfg["mode"], "ui": cfg["ui"],
        }  # fmt: skip''',
     '''def _run_fields(
        root: Path, tier: int | None, folder: Path | None = None, fable: bool = False
    ) -> dict:
        """The run's `RUN_KEYS` for a change of `tier`, from the base branch's `factory.toml` alone,
        so a change and the seed it opened as read the same run, and a run approved before a fresh
        reads the base branch's config as a run started after it would. With the change's or seed's
        `folder`, each role's effort and the builder's Fable as `start` reads them (454 R12): on Fable
        when `fable` (`--model fable`, shown before its record) or the folder's record names the run,
        `fable` then its `chosen`, `round` and `roles`, else None."""
        base = _base(root)
        text = (_git(root, "show", f"{base}:{CONFIG_FILE.as_posix()}") if base else None) or ""
        cfg, _ = load_config(root, text=text)
        first = next_first(folder)
        chosen = fable or (folder is not None and fable_recorded(root, folder, first))
        models_at, efforts_at = run_models(root, folder, cfg, tier, chosen)
        offer = {"chosen": True, "round": first, "roles": list(FABLE_ROLES)} if chosen else None
        return {
            "tier": tier, "reviewers": cfg["reviewers"], "rounds": cfg["rounds"],
            "light": {**cfg["light"], "reviewers": light_reviewers(cfg, tier)},
            "models_at": models_at, "max_runs": max_runs(cfg), "mode": cfg["mode"], "ui": cfg["ui"],
            "efforts_at": efforts_at, "fable": offer,
        }  # fmt: skip'''),
    ('''        if out["waits_on"] and fresh and not out.get(REASK):
                run = run_digest(_run_fields(root, tier), check, _sensitive(root, base),
                                 _base_command(root, base, "round_check"))  # fmt: skip''',
     '''        if out["waits_on"] and fresh and not out.get(REASK):
                run = run_digest(_run_fields(root, tier, folder, fable), check,
                                 _sensitive(root, base), _base_command(root, base, "round_check"))  # fmt: skip'''),
    ('''def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:''',
     '''def cmd_seed_start(root: Path, seed: str, purpose: str, model: str | None = None) -> int:'''),
    ('''    held at `stage: plan`, and its spec is drafted when the hold is released."""
        main = main_checkout(root)''',
     '''    held at `stage: plan`, and its spec is drafted when the hold is released. `model` `fable`
        shows the run with its builder on Fable, as `start` does for a change (454 R8), refused under
        autopilot."""
        main = main_checkout(root)
        fable = model == FABLE'''),
    ('''    out["ids"] = ids
        # A nit the drafts take in beyond the group must be free''',
     '''    if fable:
            refusals += fable_refusals(main, purpose, None, out)
        out["ids"] = ids
        # A nit the drafts take in beyond the group must be free'''),
    ('''    out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}
        out["models_at"] = {
            level: {role: model_for(role, cfg, tier, level) for role in ROLES}
            for level in ("light", "full")
        }
        base = out["base"]''',
     '''    out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}
        out["models_at"], out["efforts_at"] = run_models(main, folder, cfg, tier, fable)
        out["fable"] = fable_offer(True, 1) if fable else None
        base = out["base"]'''),
    ('''    if out["waits_on"]:
            run = run_digest(_run_fields(main, tier), check, _sensitive(main, base),
                             _base_command(main, base, "round_check"))  # fmt: skip''',
     '''    if out["waits_on"]:
            run = run_digest(_run_fields(main, tier, folder, fable), check, _sensitive(main, base),
                             _base_command(main, base, "round_check"))  # fmt: skip'''),
    ('''    out["preview"] = seed_preview(text, spec, out, check, setup=setup, waits=waits or None)
    ''',
     '''    out["preview"] = seed_preview(text, spec, out, check, setup=setup, waits=waits or None)
        if out["fable"]:
            out["fable"]["preview"] = out["preview"]
    '''),
    ]
    for o, n in reps:
        assert s.count(o) == 1, o[:90]
        s = s.replace(o, n)
    p.write_text(s)

    h = Path("plugins/factory/scripts/holding.py")
    t = h.read_text()
    o1 = '''    if base is None or factory.run_digest(
            factory._run_fields(root, tier), factory._base_check(root, base),'''
    n1 = '''    if base is None or factory.run_digest(
            factory._run_fields(root, tier, folder), factory._base_check(root, base),'''
    o2 = '''    if run and run != factory.run_digest(
            factory._run_fields(root, tier), factory._base_check(root, base),'''
    n2 = '''    if run and run != factory.run_digest(
            factory._run_fields(root, tier, folder), factory._base_check(root, base),'''
    for o, n in ((o1, n1), (o2, n2)):
        assert t.count(o) == 1, o
        t = t.replace(o, n)
    h.write_text(t)
    EOF
    grep -n "_run_fields" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:969:    that is the file's text, read in place of this checkout's (`_run_fields()`). The base
    plugins/factory/scripts/factory.py:2142:def _run_fields(
    plugins/factory/scripts/factory.py:2539:            run = run_digest(_run_fields(root, tier, folder, fable), check,
    plugins/factory/scripts/factory.py:12813:        run = run_digest(_run_fields(main, tier, folder, fable), check, _sensitive(main, base),
    plugins/factory/scripts/holding.py:602:        factory._run_fields(root, tier, folder), factory._base_check(root, base),
    plugins/factory/scripts/holding.py:791:        factory._run_fields(root, tier, folder), factory._base_check(root, base),

### Call 57

Command:
    sed -n 755,790p plugins/factory/scripts/holding.py | grep -n "folder" | head
Exit: 0
Output:
    2:    intent = folder / "intent.md"
    7:    out: dict = {"change": folder.name, "refusals": []}
    11:            f"a hold is for {allowed}, before any builder; {folder.name} is tier {tier} at "
    21:            f"is released; {folder.name} is tier {tier} at stage: {stage}"
    25:            f"--approves build needs the spec written first: {folder.name} is a Tier 2 at "

### Call 58

Command:
    sed -n 1,40p tests/test_factory_depth.py; sed -n 555,600p tests/test_factory_depth.py; grep -n "^def _round\b\|^def _round(" -A14 tests/factory_helpers.py; grep -n "untestable\|UNTESTABLE" tests/factory_helpers.py | head -3
Exit: 0
Output:
    )  # fmt: skip
    def test_the_build_question_lists_reviewers_as_a_sentence(names, said) -> None:
        assert factory._listed(names) == said


    206:def _round(root: Path, n: int, **verdicts: str) -> None:
    207-    """Review round `n`, as the loop makes one: after the builder's report for that round."""
    208-    if not (root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md").exists():
    209-        _build_report(root, n)
    210-    for role in FULL:
    211-        verdict = verdicts.get(role, "PASS")
    212-        changes = (f"{role} fix {n}",) if verdict == "CHANGES" else ()
    213-        _review(root, n, role, f"VERDICT: {verdict}", *changes)
    214-
    215-
    216-# ---------------------------------------------------------------- start
    217-
    218-
    219-def _main_moves(root: Path, *names: str) -> None:
    220-    """A commit on `main` for each name, adding that file, then back on the change's branch."""

### Call 59

Command:
    sed -n 196,206p tests/factory_helpers.py; sed -n 540,566p plugins/factory/scripts/run_state.py
Exit: 0
Output:
        and verified, or passed with nothing to verify; empty otherwise."""
        last = rounds[-1] if rounds else None
        changes = last and any(v["verdict"] == "CHANGES" for v in last["reviews"].values())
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

### Call 60

Command:
    grep -n "^def _commit_on_main" -A8 tests/factory_helpers.py; python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    s = p.read_text()
    old = '''    for at, level in ((2, "full"), (3, "light")):
            models = out["models_at"][level]
            assert lines[at] == f"Models, {level}: " + ", ".join(f"{r} {m}" for r, m in models.items())'''
    new = '''    for at, level in ((2, "full"), (3, "light")):
            assert lines[at] == _models_line(level, out)'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
Exit: 0
Output:
    360:def _commit_on_main(root: Path, name: str, text: str) -> None:
    361-    (root / name).write_text(text, encoding="utf-8")
    362-    _git(root, "add", name)
    363-    _git(root, "commit", "-q", "-m", f"main changes {name}")
    364-
    365-
    366-def _files(folder: Path) -> dict[str, bytes]:
    367-    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*")
    368-            if p.is_file()}  # fmt: skip

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    s = p.read_text()
    a = '''    _commit_on_main(root, ".sdlc/factory.toml", '[models]\\nsecurity = "claude-fable-5-2"\\n')'''
    b = '''    _on_main(root, '[models]\\nsecurity = "claude-fable-5-2"\\n')'''
    c = '''    _commit_on_main(root, ".sdlc/factory.toml", '[models]\\nbuilder = "fable"\\n')'''
    d = '''    _on_main(root, '[models]\\nbuilder = "fable"\\n')'''
    for o, n in ((a, b), (c, d)):
        assert s.count(o) == 1, o
        s = s.replace(o, n)
    o = "    _git,\n    _report,\n"
    assert s.count(o) == 1
    s = s.replace(o, "    _git,\n    _on_main,\n    _report,\n")
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_depth.py -k "fable or effort or previews_the_run" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    E           AssertionError: assert 'Models, full...solver sonnet' == 'Models, full...sonnet medium'
    E
    E             - Models, full: spec-writer opus high, builder opus medium, code sonnet medium, security opus high, test sonnet medium, behaviour sonnet medium, ui sonnet medium, ux sonnet medium, docs sonnet medium, arbiter sonnet medium, ap
    E             ?                               -----              -------             -------               -----             -------                  -------           -------           -------             -------                -------
    E             + Models, full: spec-writer opus, builde...
    E
    E             ...Full output truncated (1 line hidden), use '-vv' to show
    E       AssertionError: assert ('Models, full...solver sonnet' == 'Models, full...sonnet medium'
    E
    E         - Models, full: spec-writer opus high, builder opus medium, code sonnet medium, security opus high, test sonnet medium, behaviour sonnet medium, ui sonnet medium, ux sonnet medium, docs sonnet medium, arbiter sonnet medium, approv

### Call 62

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    reps = [
    # build_preview
    ('''    lines = [*holding.wait_lines(waits), gate, rounds]
        for level in ("full", "light"):
            models = start["models_at"][level]
            lines.append(f"Models, {level}: " + ", ".join(f"{r} {m}" for r, m in models.items()))
    ''',
    '''    lines = [*holding.wait_lines(waits), gate, rounds]
        for level in ("full", "light"):
            models, efforts = start["models_at"][level], (start.get("efforts_at") or {}).get(level, {})
            lines.append(f"Models, {level}: " + ", ".join(
                " ".join([r, m, *([efforts[r]] if r in efforts else [])]) for r, m in models.items()
            ))  # fmt: skip
        if on := on_fable(start):
            lines.append(f"Fable: {', '.join(on)}; {FABLE_SPEND}")
    '''),
    # run_clauses
    ('''    again = " again" if restart else ""
        runs = f"at most {start['max_runs']}{' more' if upgraded else ''} agent runs"''',
    '''    # 454 R9: each role on Fable at the full depth, and what Fable spends.
        if on := on_fable(start):
            review += f", {_listed([role_name(r) for r in on])} on Fable ({FABLE_SPEND})"
        again = " again" if restart else ""
        runs = f"at most {start['max_runs']}{' more' if upgraded else ''} agent runs"'''),
    # build_question
    ('''    revise = "revise a requirement / " if upgraded or start.get("spec") else ""
        clauses = run_clauses(start, check, sensitive)
        return f"{opening}{clauses} (yes / {revise}change the reviewers or rounds / no)"''',
    '''    revise = "revise a requirement / " if upgraded or start.get("spec") else ""
        clauses = run_clauses(start, check, sensitive)
        rest = f"{revise}change the reviewers or rounds / no"
        # A restart's Fable answer (454 R10): first, with its reasons, when recommended.
        offer = start.get("fable") or {}
        if restart and offer.get("offered"):
            if offer["recommended"]:
                return (
                    f"{opening}{clauses} Recommended: yes, on Fable, the builder on Fable, since "
                    f"{_listed(offer['why'])} ({FABLE_SPEND}). (yes, on Fable / yes / {rest})"
                )
            return (
                f"{opening}{clauses} Or yes, on Fable, the builder on Fable ({FABLE_SPEND}). "
                f"(yes / yes, on Fable / {rest})"
            )
        return f"{opening}{clauses} (yes / {rest})"'''),
    ('''def reask_roles(reask: dict) -> list[str]:''',
    '''def on_fable(start: dict) -> list[str]:
        """Each role the run puts on Fable at the full depth (454 R9), by the person's word or the
        base branch's `[models]`."""
        return [r for r, m in start["models_at"]["full"].items() if is_fable(m)]


    def role_name(role: str) -> str:
        """A role as a question names it: `the code reviewer`, `the builder`."""
        return f"the {role} reviewer" if role in REVIEWERS else f"the {role}"


    def reask_roles(reask: dict) -> list[str]:'''),
    ('''    return [f"the {r} reviewer" if r in REVIEWERS else f"the {r}" for r in reask["roles"]]''',
    '''    return [role_name(r) for r in reask["roles"]]'''),
    ]
    for o, n in reps:
        assert s.count(o) == 1, o[:90]
        s = s.replace(o, n)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_depth.py -k "fable or effort or previews_the_run" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    E           AssertionError: {'chosen': False, 'round': 4, 'roles': ['builder'], 'offered': True, ...}
    E           assert (False)
    1 failed, 8 passed, 66 deselected in 2.63s

### Call 63

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/run_state.py")
    s = p.read_text()
    reps = [
    ('''    exhausted = exhausted and not due
        stuck, untestable = early_stop(folder, rounds, first)''',
    '''    exhausted = exhausted and not due
        # The round limit's reading alone, before a stuck or untestable stop is folded in (454 R10).
        ran_out = exhausted
        stuck, untestable = early_stop(folder, rounds, first)'''),
    ('''    out.update(exhausted=False, stuck=stuck, untestable=untestable)''',
    '''    out.update(exhausted=False, stuck=stuck, untestable=untestable, ran_out=ran_out)'''),
    ]
    for o, n in reps:
        assert s.count(o) == 1, o
        s = s.replace(o, n)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_depth.py -k "fable or effort or previews_the_run" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    9 passed, 66 deselected in 2.60s

### Call 64

Command:
    grep -n "^def _waits\|^def _host\|^def _open\|^def _close" -A6 tests/test_holding.py | head -40; sed -n 1,40p tests/test_holding.py | grep -n "import\|from"
Exit: 0
Output:
    78:def _close(root: Path, name: str) -> None:
    79-    _git(root, "commit", "-q", "--allow-empty", "-m", f"Close {name}")
    80-
    81-
    82-# ---------------------------------------------------------------- R1, R9: depends_on
    83-
    84-
    --
    90:def _waits(capsys, tree: Path, ident: str = "008") -> dict:
    91-    code, out = _run(capsys, factory.cmd_start, tree, ident, "build")
    92-    assert code == 0, out
    93-    return out
    94-
    95-
    96-def test_start_reports_what_a_change_waits_on(tmp_path, capsys) -> None:
    9:from __future__ import annotations
    11:from datetime import timedelta
    12:from pathlib import Path
    14:import pytest
    15:from factory_helpers import _git, _run, factory

### Call 65

Command:
    cat >> tests/test_holding.py <<'EOF'


    def test_an_approving_hold_on_fable_releases_its_run(tmp_path, capsys, as_the_person) -> None:
        """454 R12: the digest a hold approves holds each role's effort and the builder's Fable, so a
        hold whose question showed Fable (`start --model fable`) is refused until the person's `fable`
        records it, then taken, and once its wait closes it starts its run on Fable with no question.
        """
        root = _host(tmp_path)
        _open(root, "288-open-one")
        tree = _open(root, "008-reopen-drafts", "design", 2, depends="[288]")
        code, out = _run(capsys, factory.cmd_start, tree, "008", "build", "fable")
        assert code == 0 and out["models_at"]["full"]["builder"] == "fable", out
        run = out["hold"]["run"]
        fields = factory._run_fields(tree, 2, tree / ".sdlc" / "work" / "008-reopen-drafts", True)
        assert fields["fable"] == {"chosen": True, "round": 1, "roles": ["builder"]}
        assert fields["efforts_at"]["full"]["builder"] == "high"
        assert run == factory.run_digest(fields, None, [])
        assert run != _waits(capsys, tree)["hold"]["run"], "a run without Fable is another run"
        code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288", "build", run)
        assert code == 1 and "the run changed since it was shown" in out["refusals"][0], out
        assert _run(capsys, factory.cmd_fable, tree, "008")[0] == 0
        code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288", "build", run)
        assert code == 0 and out["approves"] == "build", out
        _close(root, "288-open-one")
        out = _waits(capsys, tree)
        assert out["released"]["starts"] is True and out["released"]["why"] == [], out["released"]
        assert out["models_at"]["full"]["builder"] == "fable"
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_holding.py -k "fable or run_fields or round_check_on_the_base" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    3 passed, 77 deselected in 1.89s

### Call 66

Command:
    grep -n "begin_refusals" tests/test_autopilot.py | head -5; sed -n 1,37p tests/test_autopilot.py | grep -n "import\|from\|^    _"
Exit: 0
Output:
    653:def test_autopilot_begin_refusals(tmp_path, capsys, fake_sdlc, no_env, case, why) -> None:
    1:"""216: autopilot, the factory running from seed to landing while the person is away. Its calls
    10:from __future__ import annotations
    12:import json
    13:import os
    14:import re
    15:import shlex
    16:import subprocess
    17:from pathlib import Path
    19:import pytest
    20:from factory_helpers import (
    22:    _build_report,
    23:    _change,
    24:    _files,
    25:    _gate_config,
    26:    _git,
    27:    _run,
    32:from train_driver import fake_claude

### Call 67

Command:
    sed -n 625,680p tests/test_autopilot.py
Exit: 0
Output:
        }.get(case, ENABLED)
        if toml:
            _on_main(root, toml)
        usd = None if case == "no dollars" else 10.0
        hours = None if case == "no hours" else 2.0
        state = _common(root) / factory.AUTOPILOT_STATE
        if case == "a run is begun":
            state.write_text(json.dumps({"id": "x", "started": "2026-11-21T00:00:00Z"}), "utf-8")
        before = _tree_state(root)
        lock = {"a train runs": factory.landing.run_lock, "an autopilot runs": ap.autopilot_lock}
        goal = {"no goal": None, "a closed milestone": "M2"}.get(case, "Keep drafts")
        args = (ap.cmd_autopilot, root, "begin", None, None, usd, hours, None, goal)
        if case in lock:
            with lock[case](root) as held:
                assert held
                code, out = _run(capsys, *args)
        else:
            code, out = _run(capsys, *args)
        assert code == 1 and any(why in r for r in out["refusals"]), out
        assert _tree_state(root) == before, "nothing written"

### Call 68

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py")
    s = p.read_text()
    old = '''@pytest.mark.portable
    def test_child_env_disables_workflows_and_drops_the_persons_effort(monkeypatch) -> None:'''
    new = '''def test_autopilot_never_runs_fable(tmp_path, capsys, monkeypatch, no_env) -> None:
        """454 R13: `--begin` refuses while the base branch's `[models]` puts any role on Fable, and
        `agent` under autopilot refuses to start or resume a session on Fable, naming its role, with
        no session started."""
        root = _change(tmp_path)
        cfg, _ = ap.autopilot_config(root)
        bounds = ap.bounds_of(None, None, 10.0, 2.0, None)
        assert not [r for r in ap.begin_refusals(root, bounds, cfg) if "Fable" in r]
        _on_main(root, ENABLED + '\\n[models]\\nsecurity = "claude-fable-5-2"\\n')
        cfg, _ = ap.autopilot_config(root)
        refusals = ap.begin_refusals(root, bounds, cfg)
        assert any("security" in r and "Fable" in r for r in refusals), refusals

        started: list = []
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: started.append(argv))
        monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 or "Fable" not in str(out), "the builder isn't on Fable"
        _build_report(root, 1)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "security", None)
        assert code == 1 and "autopilot never runs a session on Fable: the security" in out["problem"]
        assert len(started) == 1, "only the builder's session started"


    @pytest.mark.portable
    def test_child_env_disables_workflows_and_drops_the_persons_effort(monkeypatch) -> None:'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "^    _on_main" tests/test_autopilot.py | head -2; uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py -k "never_runs_fable" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    602:    _on_main(root, ENABLED)
    684:    _on_main(root, ENABLED)
    E       AssertionError: []
    E       assert False
    E        +  where False = any(<generator object test_autopilot_never_runs_fable.<locals>.<genexpr> at 0x10a1702b0>)
    1 failed, 131 deselected in 1.07s

### Call 69

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py")
    s = p.read_text()
    old = '''    monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 or "Fable" not in str(out), "the builder isn't on Fable"
        _build_report(root, 1)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "security", None)
        assert code == 1 and "autopilot never runs a session on Fable: the security" in out["problem"]
        assert len(started) == 1, "only the builder's session started"
    '''
    new = '''    monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
        _build_report(root, 1)
        folder = root / ".sdlc" / "work" / NAME
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "security", None)
        assert code == 1 and "autopilot never runs a session on Fable: the security" in out["problem"]
        assert started == [] and not (folder / factory.SESSION_STARTS).exists(), "nothing started"
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)

    p = Path("plugins/factory/scripts/autopilot.py")
    s = p.read_text()
    old = '''    if factory.landing.train_running(main):
            refusals.append(factory.landing.RUN_UNDER_WAY)
        with autopilot_lock(main) as held:'''
    new = '''    # 454 R13: autopilot never runs a session on Fable, which only the person's word starts.
        models = factory.load_config(main)[0]["models"]
        if fable := sorted(r for r, m in models.items() if factory.is_fable(m)):
            refusals.append(
                f"the base branch's [models] puts {', '.join(fable)} on Fable, which autopilot never "
                "runs: only the person's word starts a session on Fable"
            )
        if factory.landing.train_running(main):
            refusals.append(factory.landing.RUN_UNDER_WAY)
        with autopilot_lock(main) as held:'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "^    NAME,\|^    _on_main," tests/test_autopilot.py | head; uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py -k "never_runs_fable or begin_refusals" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    21:    NAME,
    11 passed, 121 deselected in 2.49s

### Call 70

Command:
    uv run --group dev pytest -q -x -p no:randomly tests/test_factory_agent.py tests/test_factory_depth.py tests/test_holding.py tests/test_factory_seed.py tests/test_modules.py tests/test_windows.py tests/test_factory_gate.py 2>&1 | tail -15
Exit: 0
Output:
    start = {'reviewers': ['code'], 'rounds': 3, 'ui': {}, 'max_runs': 9, ...}

        def on_fable(start: dict) -> list[str]:
            """Each role the run puts on Fable at the full depth (454 R9), by the person's word or the
            base branch's `[models]`."""
    >       return [r for r, m in start["models_at"]["full"].items() if is_fable(m)]
                                  ^^^^^^^^^^^^^^^^^^
    E       KeyError: 'models_at'

    plugins/factory/scripts/factory.py:2318: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_factory_depth.py::test_build_question_names_the_precheck - ...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 202 passed in 38.80s

### Call 71

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py tests/test_factory_depth.py tests/test_holding.py tests/test_factory_seed.py tests/test_modules.py tests/test_windows.py tests/test_factory_gate.py 2>&1 | tail -8
Exit: 0
Output:
                                                                   ^^^^^^^^^^
    E           AttributeError: 'Namespace' object has no attribute 'model'

    plugins/factory/scripts/factory.py:2610: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_depth.py::test_the_build_question_sends_an_escalated_change_back
    FAILED tests/test_factory_seed.py::test_start_routes_a_seed_to_its_form - Att...
    2 failed, 941 passed in 244.76s (0:04:04)

### Call 72

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_depth.py::test_the_build_question_sends_an_escalated_change_back 2>&1 | grep -E "^E  " | head -8; grep -n "def test_start_routes_a_seed_to_its_form" -A16 tests/test_factory_seed.py | grep -n "Namespace\|args" 
Exit: 0
Output:
    E       AssertionError: assert 'Send 008-reo... rounds / no)' == 'Send 008-reo... rounds / no)'
    E
    E         Skipping 461 identical leading characters in diff, use -v to show
    E         - ge: test? (yes / change the reviewers or rounds / no)
    E         + ge: test? Recommended: yes, on Fable, the builder on Fable, since the approver wrote ## Reconsider the approach and the run's rounds ran out (Fable draws on your plan's Fable share, then on usage credits, which a headless sessio
    4:722-    args = factory.argparse.Namespace(id=IDEA, purpose="build")
    5:723-    assert factory.cli_start(tmp_path, args) == 0 and seen == [(tmp_path, IDEA, "build")]

### Call 73

Command:
    grep -n "def test_the_build_question_sends_an_escalated_change_back" -A22 tests/test_factory_depth.py; sed -n 712,730p tests/test_factory_seed.py
Exit: 0
Output:
    489-        "diff touches no sensitive path), an arbiter weighs each round's "
    490-        "findings, the approver decides, its acceptance checks run before stage: test when "
        write(f"Nits taken in: {NIT}, {NIT_2}.")
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0 and out["ids"] == [IDEA, NIT, NIT_2], out
        assert json.loads((folder / "shown").read_text(encoding="utf-8"))["ids"] == [IDEA, NIT, NIT_2]
        assert out["question"].startswith(f"Open {IDEA}, {NIT} and {NIT_2} as Tier {tier}")


    def test_start_routes_a_seed_to_its_form(tmp_path, monkeypatch) -> None:
        seen = []
        monkeypatch.setattr(factory, "cmd_seed_start", lambda *a: seen.append(a) or 0)
        args = factory.argparse.Namespace(id=IDEA, purpose="build")
        assert factory.cli_start(tmp_path, args) == 0 and seen == [(tmp_path, IDEA, "build")]


    def test_start_by_number_has_no_seed_clause(tmp_path, capsys) -> None:
        """R13: a change by number starts exactly as before: no `seed` key, `build_question()`'s
        question."""
        from factory_helpers import _change

### Call 74

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    s = p.read_text()
    old = '''        "command is on the read-only list, at most 29 agent runs, agents in auto, all left "
            "uncommitted at stage: test? (yes / change the reviewers or rounds / no)"
        )


    def test_the_build_question_carries_on_an_upgraded_run'''
    new = '''        "command is on the read-only list, at most 29 agent runs, agents in auto, all left "
            "uncommitted at stage: test? Recommended: yes, on Fable, the builder on Fable, since the "
            "approver wrote ## Reconsider the approach and the run's rounds ran out (Fable draws on "
            "your plan's Fable share, then on usage credits, which a headless session spends without "
            "asking). (yes, on Fable / yes / change the reviewers or rounds / no)"
        )


    def test_the_build_question_carries_on_an_upgraded_run'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    p = Path("tests/test_factory_seed.py")
    s = p.read_text()
    old = '''    args = factory.argparse.Namespace(id=IDEA, purpose="build")
        assert factory.cli_start(tmp_path, args) == 0 and seen == [(tmp_path, IDEA, "build")]'''
    new = '''    args = factory.argparse.Namespace(id=IDEA, purpose="build", model=None)
        assert factory.cli_start(tmp_path, args) == 0 and seen == [(tmp_path, IDEA, "build", None)]
        args = factory.argparse.Namespace(id=IDEA, purpose="build", model="fable")
        assert factory.cli_start(tmp_path, args) == 0 and seen[-1] == (tmp_path, IDEA, "build", "fable")'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_depth.py::test_the_build_question_sends_an_escalated_change_back tests/test_factory_seed.py::test_start_routes_a_seed_to_its_form 2>&1 | tail -2
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 1.46s

### Call 75

Command:
    grep -n "cmd_seed_start, root, IDEA, \"build\")" tests/test_factory_seed.py | head -3; grep -n "def test_seed_start_asks_one_question\|def test_a_tier_one_seed" -A14 tests/test_factory_seed.py | head -30
Exit: 0
Output:
    639:    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    644:    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    675:    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")

### Call 76

Command:
    sed -n 620,650p tests/test_factory_seed.py
Exit: 0
Output:
    @needs_uv
    def test_seed_start_writes_only_shown(tmp_path, capsys) -> None:
        """R5: `start` in the seed form writes only `shown`, the hashes of what it showed; R4: its
        JSON holds the run's fields, the seed's, and the question and preview the script words."""
        root, folder = _seeded(tmp_path, capsys)
        (folder / "runs").mkdir()
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 1 and "--task spec" in out["refusals"][0], "a Tier 2 needs its spec draft"
        assert not (folder / "shown").exists()
        (folder / "runs" / "spec-draft.md").write_text(DRAFTED_SPEC, encoding="utf-8", newline="\n")
        git, files = _git_state(root), _tree(root)
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0 and out["refusals"] == [], out
        after = _tree(root)
        assert {k for k in after if files.get(k) != after[k]} == {f"{SEEDS}/{IDEA}/shown"}
        assert set(files) <= set(after) and _git_state(root) == git
        shown = json.loads((folder / "shown").read_text(encoding="utf-8"))
        sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()  # noqa: E731

### Call 77

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    s = p.read_text()
    old = '''@needs_uv
    def test_seed_start_writes_only_shown(tmp_path, capsys) -> None:'''
    new = '''@needs_uv
    def test_seed_start_takes_model_fable_as_start_does(tmp_path, capsys, monkeypatch) -> None:
        """454 R8, R9: the seed form's `--model fable` shows the builder on Fable at its effort, in
        its question and preview, writing only `shown`; refused under autopilot."""
        root, folder = _seeded(tmp_path, capsys, tier=1)
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build", "fable")
        assert code == 0, out
        assert (out["fable"]["chosen"], out["fable"]["round"]) == (True, 1)
        assert out["models_at"]["full"]["builder"] == "fable"
        assert out["efforts_at"]["light"]["builder"] == "high"
        assert f"the builder on Fable ({factory.FABLE_SPEND})" in out["question"]
        assert f"Fable: builder; {factory.FABLE_SPEND}" in out["preview"].splitlines()
        assert out["fable"]["preview"] == out["preview"]
        assert not (folder / factory.FABLE_RECORD).exists()
        monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build", "fable")
        assert code == 1 and any("autopilot" in r for r in out["refusals"]), out


    @needs_uv
    def test_seed_start_writes_only_shown(tmp_path, capsys) -> None:'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_seed.py -k "model_fable" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    1 passed, 74 deselected in 4.73s

### Call 78

Command:
    sed -n 93,130p plugins/factory/skills/build/SKILL.md; grep -n "start <NNN>\|start <id\|--for build\|factory.py restart\|factory.py write-spec\|factory.py open-seed" plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    runs, `agent` starts the declared server, screenshots each page at each width under
    `.sdlc/reports/shots/`, and stops the server; a shot that fails refuses that review, so neither
    ever judges a page it couldn't see. Without `[ui]` they never run. So does `docs`, which joins on
    its own whatever the reviewer lists say, in a round whose diff could make a doc false
    (`docs_review()`): a doc the base branch's `[docs] context` or `[docs] reviewed` lists, a path one
    names, a path under a `CLAUDE.md` or `AGENTS.md`, any path outside `tests/`, or a run that already
    ran it.

    **The depth is set by the diff, after the first build.** With no `[review] sensitive` list in
    the base branch's `.sdlc/config.toml`, every run is full, as it always was. With one, a diff that
    touches none of its paths runs light; one that touches any, or that a round already reviewed at
    the full depth, runs full, and a run never lightens. `verdicts` reports it each time (`depth`,
    13:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed *)'
    22:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py write-spec *)'
    26:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py restart *)'
    97:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <NNN> --for build
    391:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <id> --for build
    557:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed <id>
    583:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py write-spec <NNN> && \
    603:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py restart <NNN> --words <R1>

### Call 79

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    s = p.read_text()
    reps = [
    ('''argument-hint: "[NNN — the change to add, or one or more register ids (YYYY-MM-DD-N …) — the seeds to open and build as one change]"''',
     '''argument-hint: "[NNN — the change to add, or one or more register ids (YYYY-MM-DD-N …) — the seeds to open and build as one change] [--model fable — its builder on Fable, on your word]"'''),
    ('''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py restart *)'
    ''',
     '''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py restart *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fable *)'
    '''),
    ('''the resolver, and for the other reviewers sonnet at either depth), the base
    branch's `[ui]`''',
     '''the resolver, and for the other reviewers sonnet at either depth), each role's effort at either
    depth (`efforts_at`: the base branch's `[effort]`, by default `high` for the spec-writer, the
    security reviewer, the builder of a Tier 2 touching a sensitive path and any session on Fable,
    `medium` for the rest), the base
    branch's `[ui]`'''),
    ('''**The UI reviewers join on their own.**''',
     '''**Fable, on the person's word alone.** With `--model fable` among the arguments, run `start` with
    it, here and in a seed's Step S4 (`start <id> --for build --model fable`):

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <NNN> --for build --model fable
    ```

    `start` then shows the run with its builder on Fable at both depths, at the `[effort] fable` effort,
    and gives `fable`: `chosen` true, the `round` its record names, its `roles` and the `preview` its yes
    carries. It writes nothing for it: `fable` records it after the yes (Step 3). It refuses, writing
    nothing, under autopilot, for a spec, and when the run's next builder session would be resumed
    rather than new (a change at `stage: build`, an upgraded run, a reask), since Fable starts only
    with a new session: show the refusal and stop. On a `restart`, `start` gives `fable` without the
    flag too, with `offered` (false only while the base branch's `[models]` already puts the builder on
    Fable), `recommended` and its reasons, `why`, for Step 2's `yes, on Fable`. Never pass the flag
    unasked, and never under autopilot.

    **The UI reviewers join on their own.**'''),
    ('''A typed `yes, <words>` to it is a yes with the person's direction for the builder.
    ''',
     '''A typed `yes, <words>` to it is a yes with the person's direction for the builder.

    **When a role runs on Fable** (`--model fable`, or the base branch's `[models]`), the question names
    each such role and what Fable spends (`, the builder on Fable (Fable draws on your plan's Fable
    share, then on usage credits, which a headless session spends without asking)`), and the preview's
    `Models` lines say `builder fable high` and add a `Fable:` line. **On a `restart` with
    `fable.offered`,** the question offers `yes, on Fable` as well: first, after `Recommended:` and its
    reasons, when `fable.recommended`; second, with no recommendation, otherwise. It carries
    `fable.preview`, the run with its builder on Fable, as its preview; `yes` carries `start`'s
    `preview`. `yes, on Fable`, chosen or typed, and a typed `yes, on Fable, <words>`, are a yes on
    Fable, the words after it the direction: never read `on Fable` as direction words.
    '''),
    ('''## Step 3 — Run it

    ''',
     '''## Step 3 — Run it

    **After a yes that named Fable** (a question asked with `--model fable`, or `yes, on Fable` on a
    restart), record it first, before `restart`, `write-spec`, `stage` or `hold`; for a seed, right
    after `open-seed`, with the change's number:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fable <NNN>
    ```

    It appends `FABLE: <round>` to the change's `runs/fable.md`, vouched, the round `start` showed, and
    writes nothing else; from then on, each new builder session of that run starts on Fable, and a
    resumed one keeps the model it started with. It refuses, writing nothing, in an agent's session,
    under autopilot, and wherever `start --model fable` refuses: show the refusal and stop. A plain
    `yes` runs no `fable`, and the run's builder stays on its configured model.

    '''),
    ]
    for o, n in reps:
        assert s.count(o) == 1, o[:80]
        s = s.replace(o, n)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_skills.py 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 62%]
    ........................................................................ [ 75%]
    ........................................................................ [ 88%]
    ....................................................................     [100%]
    572 passed in 3.41s

### Call 80

Command:
    grep -n "^#\|\[models\]\|costs.jsonl\|child_env\|never upgrades" plugins/factory/README.md | head -80
Exit: 0
Output:
    1054:# slots = 10                               # the pool every heavy step takes its weight from:
    1060:# exit = 75                                # the check's exit code meaning busy: unset, nothing
    1070:# redact = ['(?i)\bwidget-\d+\b']          # each match written as <redacted> in a record's
    1075:[models]                                   # override a role's model (else the rule above),
    1077:# code = "haiku"
    1085:# probe = "sh scripts/can-land.sh {checkout} {base}"  # your check of each change before the
    1090:# enabled = true                           # off until set: autopilot refuses to begin
    1095:# guards = [".sdlc/SDLC.md"]               # paths it never lands a change touching; unset, the
    1119:# serve = "npm run dev -- --port {port}"   # the dev server, on the port shots picks
    1122:# paths = ["web/", "src/components/"]      # the paths that count as UI
    1123:# shoot = "npx playwright screenshot --viewport-size '{width}, {height}' {url} {out}"
    1126:# fixture = "fixtures/demo"                # data in the checkout serve is given, as {fixture}
    1129:`mode`, `gate_jobs`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[land]`, `[autopilot]` and
    1164:## Autopilot
    1264:### Why these defaults
    1268:`runs/costs.jsonl` for the models, its `reviews/` for what each round and each landing round kept):
    1280:- **Every scaled reviewer runs on sonnet**, haiku nowhere unless `[models]` names it: 124's ui and
    1291:## Mechanism
    1366:`child_env()`: this one without the loops' markers or an agent's `SDLC_MACHINE_HELD`, and with
    1380:## License

### Call 81

Command:
    sed -n 945,960p plugins/factory/README.md; sed -n 1005,1020p plugins/factory/README.md; sed -n 1070,1084p plugins/factory/README.md; sed -n 1127,1140p plugins/factory/README.md; sed -n 1164,1200p plugins/factory/README.md | grep -n "never" | head; sed -n 1360,1372p plugins/factory/README.md
Exit: 0
Output:
    off, pick its own agents' models, or choose the command a UI review starts, and a setting
    committed on the base branch reaches every open change at once, its worktree made before it or not.
    `[evidence] redact` is for a host whose `[commands] check` refuses a pattern in its tracked text: a
    builder that greps for that pattern would otherwise leave it in its evidence record, which the
    change commits and no one may edit, and the landing's gate would go red on it. A citation of the
    command as it ran still matches its redacted run. A pattern that isn't a regular expression, or
    that matches the empty string, is a warning naming it in `config` and `start`, and is left out.
    The reply the record sits beside is filed with each match written the same way, as are

    The person's writes mid-run, `tell` into a change's `decisions.md` and `instruct` into the
    supervisor ledger (`cmd_instruct()`), stay in `factory.py`, each refused in an agent's session.

    Every host command and agent session the factory starts (the check and the build, the worktree
    setup, the UI server, the screenshot command, the landing's probe, and `claude`) gets its environment from one helper,
    `child_env()`: this one without the loops' markers or an agent's `SDLC_MACHINE_HELD`, and with
    `SDLC_CPUS` for the check, the build and `claude` alone, and for each Bash call `command-run`
    runs, which is also told the weight it holds in `SDLC_MACHINE_HELD`; a session's own
    `CLAUDE_CODE_SHELL_PREFIX` is left out of it too, a host's own kept. It starts from `host_env()`, which leaves out the plugin's own virtual
    environment (its `VIRTUAL_ENV` and its `PATH` entries), so a bare `python` in a host's command is
    the person's; each gate attempt's `Python:` line names the one its `PATH` finds first.

### Call 82

Command:
    sed -n 827,877p plugins/factory/README.md; sed -n 1164,1264p plugins/factory/README.md | grep -n "never\|Fable\|upgrade" | head -20
Exit: 0
Output:
    started, and gives the reviewer the images and the changed paths. A shot that fails refuses that
    review, with what the commands printed, so neither judges a page it couldn't see. The images go
    under `.sdlc/reports/shots/<change>/round-<N>/<role>/` with a `shots.json` of what ran, a folder
    that ignores itself, so none is committed. Each reviewer has its own folder, fixture copy and
    server, so a round's two start together.

    **The docs reviewer** joins on its own too, at either depth, whatever `reviewers` and `[light]
    reviewers` say, so a host whose list names `code` alone still has its docs read: in a round whose
    diff touches a doc the base branch's `[docs] context` or `[docs] reviewed` lists, a path one of
    them names, a path with a `CLAUDE.md` or `AGENTS.md` above it, or any path outside `tests/`, and
    in every round after one that ran it. Its prompt names the docs and their lines that name a path
    the diff deletes or renames. It never makes a run's depth full, and `max_runs` counts it in every
    round.

    44:The goal only narrows what the run takes, never the bounds, the guards or what it holds.
    53:never retires, files or edits it, and never offers it again; the register and the direction doc
    79:call with no recommendation, or one recommending `upgrade to Tier 2`. A change held once its decision is in, READY or ESCALATE,
    84:**The budgets** are the script's, never a model's: review debt sums its calls' weights
    91:one differs (a landing by hand, an edit, a `claude plugin update`): one run never mixes versions.
    99:fixed forward, by a revert or a new seed; autopilot never edits a landed change.

### Call 83

Command:
    sed -n 1236,1250p plugins/factory/README.md; grep -n "approving hold\|RUN:" plugins/factory/README.md | head -5
Exit: 0
Output:
    excludes or the train stops on; one with an acceptance check the read-only list refuses, or with
    skills' cases in scope, since neither runs unattended; one your `[land] probe` refuses or can't
    read, which only you weigh; one whose own diff sets what a close runs (a `commands` signal), held
    as `it sets what a close runs: only the person's yes lands it`; an open finding (`- FINDING:`), which no person has seen, held as `a
    finding no person has seen: D<n>`; a blocking line autopilot itself answered `add a requirement:`,
    held as `a requirement only the person adds: D<n>`, and a run that names `amend`; and a blocking
    call with no recommendation, or one recommending `upgrade to Tier 2`. A change held once its decision is in, READY or ESCALATE,
    is still handed back at `stage: test`, as the supervisor's own run leaves one, so
    `/sdlc-factory:land` takes it for your landing, its hold a signal there, so the landing always asks;
    a move the hold couldn't make is retried as the run ends.

    **The budgets** are the script's, never a model's: review debt sums its calls' weights
    (`[autopilot.debt_weights]`), and change risk sums each landed change's signal kinds' weights
    (`[autopilot.risk_weights]`, from `land-check`'s `signal_kinds`), times `pushed` and `stacked`.
    Once either reaches its limit nothing new starts (no wave, no intent, no train) and what is in
    59:with `APPROVES:` and `RUN:`, the digest of that run (`run_digest()`), vouched by the records
    74:once the last of those has closed: for an approving hold, as starting its approved run with no
    440:  command exited so, or one that did and whose reply opens `UNRUN:`, gave no verdict on the
    901:                                whose yes approved the run, APPROVES: build or spec, RUN: its

### Call 84

Command:
    sed -n 55,66p plugins/factory/README.md; sed -n 1250,1262p plugins/factory/README.md
Exit: 0
Output:
    ledger, and starts no agent yet. The supervisor then runs `hold <NNN> --wait` in the background,
    which writes nothing and returns once none of those changes is open. `start` then gives
    `released`, and with `released.starts` the skill runs `hold <NNN> --release` (its `RELEASED:`
    line: one yes, one run), `fresh`, and the builder, asking nothing. A seed held with no spec
    (`yes, draft the spec once <numbers> land`) approves only its spec-writer, and its draft is still
    shown and asked. A released hold stops and asks instead, naming why, when `fresh` refuses, when
    the base branch's factory config or gate changed since the yes (the digest differs), when a change
    Once either reaches its limit nothing new starts (no wave, no intent, no train) and what is in
    flight is taken on to `stage: test` and left there unlanded; once the dollar cap or the hours are
    spent, no agent session starts at all. `--begin` keeps a digest of every file of the code the
    run runs, wherever the plugin is read from, and the loop ends the run, starting nothing more, once
    one differs (a landing by hand, an edit, a `claude plugin update`): one run never mixes versions.
    The run ends then, or when no candidate is left, or on a
    cancel, and writes `.sdlc/reports/autopilot/<started>/summary.md` beside `escalations.md`: how long
    it ran and what it cost, the register's count at the start and the end with what was filed and
    drained (and "The register grew faster than this run drained it" when more was filed), its goal,
    each wave's plan and what waits, what landed, what is mid-build and where, what is held and why,
    the seeds left for you as already fixed or wrong, every call it made, each budget and what spent
    it, and the risks to weigh. A call you disagree with is
    fixed forward, by a revert or a new seed; autopilot never edits a landed change.

### Call 85

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    reps = [
    # hold digest
    ('''the base branch's factory config or gate changed since the yes (the digest differs), when a change''',
     '''the base branch's factory config or gate changed since the yes (the digest differs, and since
    454 it also covers each role's effort and the builder's Fable, so a hold approved before that
    asks once again instead of starting by itself), when a change'''),
    # agents section: new subsection before "## What it leaves"
    ('''## What it leaves in the change's folder
    ''',
     '''### Each agent's effort, and Fable on your word

    **Effort by rule.** Every session the factory starts (each `agent` task, the train's resolver,
    a seed's spec-writer, autopilot's planner and intent-writer) gets `claude --effort <level>` from
    the base branch's `[effort]` (below), fixed when the session starts: a resumed session keeps the
    model and effort it started with, whatever `[models]` or `[effort]` say later, since changing
    either clears its cache. The defaults put depth where a miss costs most: `high` for the
    spec-writer, the security reviewer, the builder of a Tier 2 change touching `[review] sensitive`
    (its diff, or a path its intent or spec names: the `sensitive-builder` key) and any session on
    Fable (the `fable` key); `medium`, the models' own default, for every other role,
    `autopilot-planner` and `intent-writer`; never `max` unless you set it. A key set to `default`
    passes no flag, for a model that takes none. The run's question and preview name each role's
    model and effort (`builder opus medium`).

    **Fable, only on your word.** Fable draws on your plan's Fable share, then on usage credits,
    which a headless session spends without asking, so no factory session runs on it unless you said
    so in a question that named it: `/sdlc-factory:build NNN --model fable` (the question and preview
    show the builder on Fable), or `yes, on Fable` on a restart's question, which the script
    recommends, naming why, when the approver wrote `## Reconsider the approach`, the rounds ran out,
    the run stopped as stuck or untestable, or it would be a second restart, and offers without a
    recommendation otherwise. After that yes, the person-only `factory.py fable NNN` (refused in an
    agent's session and under autopilot) records it, and only that run's new builder sessions start on
    Fable; a resumed builder never switches. Only the builder runs on Fable by your word; a role the
    base branch's `[models]` puts on Fable is yours too, and the question names it and what it spends
    the same way. Autopilot never runs a session on Fable: `--begin` refuses while `[models]` names
    it, and `agent` refuses one under autopilot.

    **Nothing of yours fans out.** Every session's environment comes from `child_env()`, which sets
    `CLAUDE_CODE_DISABLE_WORKFLOWS=1`, so an ultracode setting of yours starts no workflow agents the
    factory neither sees nor counts, and leaves out your `CLAUDE_CODE_EFFORT_LEVEL`, so the flag alone
    sets a session's effort.

    ## What it leaves in the change's folder
    '''),
    # records
    ('''  runs/<agent>.sessions         each agent session's id, one a line, which close's measuring reads
    ''',
     '''  runs/<agent>.sessions         each agent session's id, one a line, which close's measuring reads
      runs/session-start.jsonl      each new session's id, role, model, effort and model_from, a row
                                    before it runs, vouched by the records ledger: what a resume of
                                    it passes, whatever the config says now; an edited file is read
                                    as none, and no new row is added to it until you remove it
      runs/fable.md                 FABLE: <round>, the first round of a run you put on Fable, written
                                    by factory.py fable alone, vouched; its new builder sessions run
                                    on Fable
    '''),
    ('''  runs/costs.jsonl              each agent run's reported cost, duration and tokens, with its role
                                    and model, its task, its round (or landing round, land), and its
                                    purpose: spec, build, rework, gate-fix, mend, rerun or land''',
     '''  runs/costs.jsonl              each agent run's reported cost, duration and tokens, with its role
                                    and model, its effort (null with no flag), model_from (person for
                                    Fable on your word, else config), its task, its round (or landing
                                    round, land), and its purpose: spec, build, rework, gate-fix,
                                    mend, rerun or land'''),
    # config block
    ('''[models]                                   # override a role's model (else the rule above),
                                               # read from the base branch
    # code = "haiku"
    ''',
     '''[models]                                   # override a role's model (else the rule above),
                                               # read from the base branch
    # code = "haiku"

    [effort]                                   # each session's --effort: low, medium, high, xhigh,
                                               # max or default (no flag), read from the base branch
    # builder = "high"                         # keys: every role, autopilot-planner, intent-writer,
    # sensitive-builder = "xhigh"              # sensitive-builder (a Tier 2 on [review] sensitive)
    # fable = "high"                           # and fable (any session on Fable)
    '''),
    ('''`mode`, `gate_jobs`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[land]`, `[autopilot]` and
    `[ui]` are read from the base branch's copy of the file, never a change's own, so a change can't
    widen what its agents may do unasked, give its own steps more of the machine, give its own park a
    longer deadline, turn its own records' redaction
    off, pick its own agents' models, or choose the command a UI review starts,''',
     '''`mode`, `gate_jobs`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[effort]`, `[land]`,
    `[autopilot]` and `[ui]` are read from the base branch's copy of the file, never a change's own, so
    a change can't widen what its agents may do unasked, give its own steps more of the machine, give
    its own park a longer deadline, turn its own records' redaction
    off, pick its own agents' models or effort, or choose the command a UI review starts,'''),
    # autopilot
    ('''fixed forward, by a revert or a new seed; autopilot never edits a landed change.''',
     '''fixed forward, by a revert or a new seed; autopilot never edits a landed change, and never runs
    a session on Fable: `--begin` refuses while the base branch's `[models]` names it.'''),
    # mechanism child_env
    ('''`CLAUDE_CODE_SHELL_PREFIX` is left out of it too, a host's own kept. It starts''',
     '''`CLAUDE_CODE_SHELL_PREFIX` is left out of it too, a host's own kept, as is the person's
    `CLAUDE_CODE_EFFORT_LEVEL`, and it sets `CLAUDE_CODE_DISABLE_WORKFLOWS=1`. It starts'''),
    ]
    for o, n in reps:
        assert s.count(o) == 1, o[:80]
        s = s.replace(o, n)
    p.write_text(s)

    a = Path("AGENTS.md")
    t = a.read_text()
    o = '''`opened_by: autopilot` on an intent; it never upgrades a
    change, moves a requirement, runs cases, reasks an agent,'''
    n = '''`opened_by: autopilot` on an intent; it never upgrades a
    change, moves a requirement, runs cases, reasks an agent, starts a session on Fable,'''
    assert t.count(o) == 1
    t = t.replace(o, n)
    a.write_text(t)
    EOF
    git diff --stat
Exit: 0
Output:
     AGENTS.md                             |   2 +-
     plugins/factory/README.md             |  71 ++++-
     plugins/factory/scripts/autopilot.py  |   7 +
     plugins/factory/scripts/factory.py    | 560 ++++++++++++++++++++++++++++++----
     plugins/factory/scripts/holding.py    |   4 +-
     plugins/factory/scripts/run_state.py  |   4 +-
     plugins/factory/skills/build/SKILL.md |  49 ++-
     tests/test_autopilot.py               |  66 ++++
     tests/test_factory_agent.py           | 312 ++++++++++++++++++-
     tests/test_factory_depth.py           | 128 +++++++-
     tests/test_factory_seed.py            |  29 +-
     tests/test_holding.py                 |  27 ++
     tests/test_land.py                    |  30 ++
     tests/test_train.py                   |   1 +
     14 files changed, 1205 insertions(+), 85 deletions(-)

### Call 86

Command:
    grep -rn "\[models\]" docs/ README.md | head
Exit: 0
Output:
    docs/REFERENCE.md:706:`[models] verifier` is now `[models] arbiter`, with no shim: the old line is an unknown role,
    docs/REFERENCE.md:707:warned about, and the arbiter runs on `[models] arbiter` or its default, `sonnet`.

### Call 87

Command:
    f=plugins/factory/skills/build/SKILL.md && grep -q '^argument-hint: .*--model fable' "$f" && grep -qF "'Bash(uv run --quiet --script \"\${CLAUDE_PLUGIN_ROOT}\"/scripts/factory.py fable *)'" "$f" && grep -qF 'factory.py start <NNN> --for build --model fable' "$f" && grep -qF 'factory.py fable <NNN>' "$f" && tr -s '[:space:]' ' ' < "$f" | grep -qF 'record it first, before `restart`, `write-spec`, `stage` or `hold`' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'never read `on Fable` as direction words' && grep -qF 'yes, on Fable' "$f"
Exit: 0
Output:
    (Bash completed with no output)

### Call 88

Command:
    r=plugins/factory/README.md && grep -qF '[effort]' "$r" && grep -qF 'sensitive-builder' "$r" && grep -qF 'runs/session-start.jsonl' "$r" && grep -qF 'runs/fable.md' "$r" && grep -qF 'CLAUDE_CODE_DISABLE_WORKFLOWS=1' "$r" && grep -qF -- '--model fable' "$r" && grep -qF 'yes, on Fable' "$r" && grep -qF 'factory.py fable NNN' "$r" && tr -s '[:space:]' ' ' < "$r" | grep -qF 'then on usage credits, which a headless session spends without asking' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'reasks an agent, starts a session on Fable,'
Exit: 0
Output:
    (Bash completed with no output)

### Call 89

Command:
    uv run --group dev ruff format plugins/factory/scripts tests && uv run --group dev ruff check plugins/factory/scripts tests 2>&1 | tail -20
Exit: 0
Output:
    3 files reformatted, 180 files left unchanged
    E501 Line too long (107 > 100)
        --> plugins/factory/scripts/factory.py:2572:101
         |
    2570 |         if out["waits_on"] and fresh and not out.get(REASK):
    2571 |             run = run_digest(_run_fields(root, tier, folder, fable), check,
    2572 |                              _sensitive(root, base), _base_command(root, base, "round_check"))  # fmt: skip
         |                                                                                                     ^^^^^^^
    2573 |             out["question"], out["hold"] = holding.held_question(
    2574 |                 out["question"], out["waits_on"], folder.name, seed=False, run=run
         |

    Found 1 error.
    [This command modified 3 files you've previously read: plugins/factory/scripts/factory.py, tests/test_autopilot.py, tests/test_factory_agent.py. Call Read before editing.]

### Call 90

Command:
    uv run --group dev ruff format plugins/factory/scripts tests && uv run --group dev ruff check plugins/factory/scripts tests && git diff --stat -- plugins/factory/scripts tests | tail -2
Exit: 0
Output:
    183 files left unchanged
    All checks passed!
     tests/test_train.py                  |   1 +
     11 files changed, 1104 insertions(+), 72 deletions(-)

### Call 91

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_feature_map.py tests/test_modules.py tests/test_records_ledger.py tests/test_factory_edits.py 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -20
Exit: 0
Output:
    E       assert [454] == []
    E
    E         Left contains one more item: 454
    E         Use -v to get more diff
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [4...
    1 failed, 194 passed in 29.09s

### Call 92

Command:
    sed -n 450,458p AGENTS.md
Exit: 0
Output:
    tell from its child.
    Its calls are always its own: `Sdlc-Landed: by=autopilot`, a third value beside `auto` and
    `person` that no reader folds into either, `→ decided by autopilot:` on the ledger
    (`DECIDED_AUTOPILOT`, never `DECIDED`), `opened_by: autopilot` on an intent; it never upgrades a
    change, moves a requirement, runs cases, reasks an agent, starts a session on Fable, marks a change urgent in the gate queue
    (`cmd_urgent()`), or runs a check the read-only list refuses, and it holds
    (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review] irreversible`
    and `sensitive`), the running plugin's own code whatever `guards` says (`own_paths()`), or a
    reply's `- CONTRACT:`/`- RELAX:` line, ends a run whose own code changes under it

### Call 93

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 454 2>&1 | tail -40
Exit: 0
Output:
            elif why == "no version":
                monkeypatch.setattr(factory, "_claude_version", lambda: None)
            elif why == "an old version":
                monkeypatch.setattr(factory, "_claude_version", lambda: (*NEW[:-1], NEW[-1] - 1))
            elif why == "turned off":
                off = {"version": factory._version_text(NEW), "missed": 1, "at": "2026-12-13T00:00:00Z"}
                (_common(root) / factory.COMMAND_SLOTS_OFF).write_text(json.dumps(off), encoding="utf-8")
            seen = _seen_in_session(root, monkeypatch)
            code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    >       assert code == 0, out
    E       AssertionError: {'refusals': ["couldn't record the session's start in the ledger: no git common dir to keep the records ledger in"]}
    E       assert 1 == 0

    tests/test_machine.py:2123: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_config_defaults_and_its_warnings - As...
    FAILED tests/test_evidence_record.py::test_a_failed_record_files_the_reply_and_is_named
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [4...
    FAILED tests/test_machine.py::test_command_slots_fall_back_to_the_whole_session_hold[no pool-None]
    4 failed, 7032 passed, 69 skipped in 569.55s (0:09:29)

### Call 94

Command:
    awk 'length > 100 {print FILENAME": "FNR": "length}' AGENTS.md; grep -n "def test_config_defaults_and_its_warnings" -A30 tests/test_factory_loop.py | grep -n "models\|keys\|==" | head; grep -n "def test_a_failed_record_files_the_reply_and_is_named" -A25 tests/test_evidence_record.py | head -30
Exit: 0
Output:
    464-    folder = root / ".sdlc" / "work" / NAME
    465-    reply = folder / "build" / "round-1.md"
    466-    unrecorded = folder / factory.evidence.UNRECORDED
    467-
    468-    def refuse(*args, **kwargs):
    469-        raise OSError("the ledger is locked")
    470-
    471-    monkeypatch.setattr(factory, "_vouch", refuse)
    472-    _session(monkeypatch, CITES, _stream(("./check.sh", "ok", False)))
    473-    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    474-    assert code == 0 and reply.read_text(encoding="utf-8") == CITES, out
    475-    assert (
    476-        out["evidence"]["record"] is None and "the ledger is locked" in out["evidence"]["problem"]
    477-    )
    478-    assert not (folder / "build" / "round-1.evidence.md").exists()
    479-    assert "build/round-1.md: no evidence record: the ledger is locked" in unrecorded.read_text(
    480-        encoding="utf-8"
    481-    )
    482-    found = factory.evidence.evidence_problems(root, folder, reply, "builder")
    483-    assert found == [

### Call 95

Command:
    sed -n 453,456p AGENTS.md; sed -n 12p AGENTS.md; git diff AGENTS.md
Exit: 0
Output:
    (`DECIDED_AUTOPILOT`, never `DECIDED`), `opened_by: autopilot` on an intent; it never upgrades a
    change, moves a requirement, runs cases, reasks an agent, starts a session on Fable,
    marks a change urgent in the gate queue (`cmd_urgent()`), or runs a check the read-only list refuses, and it holds
    (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review] irreversible`
    stages (intent → spec → plan → build → ship → close), with a person's approval at every stage
    diff --git a/AGENTS.md b/AGENTS.md
    index 284ebebd..02356e89 100644
    --- a/AGENTS.md
    +++ b/AGENTS.md
    @@ -451,8 +451,8 @@ tell from its child.
     Its calls are always its own: `Sdlc-Landed: by=autopilot`, a third value beside `auto` and
     `person` that no reader folds into either, `→ decided by autopilot:` on the ledger
     (`DECIDED_AUTOPILOT`, never `DECIDED`), `opened_by: autopilot` on an intent; it never upgrades a
    -change, moves a requirement, runs cases, reasks an agent, marks a change urgent in the gate queue
    -(`cmd_urgent()`), or runs a check the read-only list refuses, and it holds
    +change, moves a requirement, runs cases, reasks an agent, starts a session on Fable,
    +marks a change urgent in the gate queue (`cmd_urgent()`), or runs a check the read-only list refuses, and it holds
     (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review] irreversible`
     and `sensitive`), the running plugin's own code whatever `guards` says (`own_paths()`), or a
     reply's `- CONTRACT:`/`- RELAX:` line, ends a run whose own code changes under it

### Call 96

Command:
    python3 -c "
    for i, l in enumerate(open('AGENTS.md', encoding='utf-8').read().splitlines(), 1):
        if len(l) > 100: print(i, len(l), l)
    "
Exit: 0
Output:
    458 103 (`own_paths()`), or a reply's `- CONTRACT:`/`- RELAX:` line, ends a run whose own code changes under it

### Call 97

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    pat = re.compile(
        r'''( +)try:\n\1    record_session_start\((\w+), (\w+), row\)\n\1except OSError as e:\n\1    why = f"couldn't record the session's start in the ledger: \{e\}"\n\1    return emit\(\{[^\n]*"refusals": \[why\]\}, 1\)\n''')
    found = pat.findall(s)
    print(len(found))
    def rep(m):
        ind, root, folder = m.group(1), m.group(2), m.group(3)
        return (f"{ind}# A row the ledger can't take is left out: its resume then runs as one with no\n"
                f"{ind}# row, on `model_for()`'s model and no effort (R5), never a stop.\n"
                f"{ind}with suppress(OSError):\n"
                f"{ind}    record_session_start({root}, {folder}, row)\n")
    s = pat.sub(rep, s)
    p.write_text(s)
    EOF
    grep -n "record_session_start(" plugins/factory/scripts/factory.py
Exit: 0
Output:
    3
    5428:def record_session_start(root: Path, folder: Path, row: dict) -> None:
    5441:    """The row `session` started with (`record_session_start()`), or None: no row, a file the
    10735:                record_session_start(root, folder, row)
    10949:                record_session_start(main, run, row)
    12541:                record_session_start(main, folder, row)

### Call 98

Command:
    sed -n 57,75p tests/test_factory_loop.py
Exit: 0
Output:
    def test_config_defaults_and_its_warnings(tmp_path: Path, monkeypatch) -> None:
        monkeypatch.setattr(factory, "usable_cores", lambda: 8)
        cfg, warnings = factory.load_config(tmp_path)
        assert cfg == {
            "reviewers": FULL,
            "rounds": 3,
            "light": {"reviewers": ["code"], "rounds": 2, "chosen": False},
            "models": {},
            "mode": "auto",
            "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20, "probe": None},
            "ui": factory.DEFAULTS["ui"],
            "gate_jobs": 1,
            "machine": {"slots": 8, "gate_jobs": 1, "gate_weight": 6},
            "park": {"exit": None, "deadline": 60, "retry": 5},
            "evidence": {"redact": []},
        }
        assert warnings == []
        (tmp_path / ".sdlc").mkdir(exist_ok=True)
        (tmp_path / ".sdlc" / "factory.toml").write_text(

### Call 99

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_loop.py")
    s = p.read_text()
    o = '''        "models": {},
            "mode": "auto",
            "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20, "probe": None},'''
    n = '''        "models": {},
            "effort": factory.EFFORT_DEFAULTS,
            "mode": "auto",
            "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20, "probe": None},'''
    assert s.count(o) == 1
    s = s.replace(o, n)
    p.write_text(s)
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    o = '''    """Append `row` to `folder`'s `SESSION_STARTS`, vouched as the whole file it makes. Raises
        OSError when the ledger can't take it, writing nothing; the caller refuses an unvouched file
        first (`_unvouched_refusal()`), so an edited row is never vouched by the next."""'''
    n = '''    """Append `row` to `folder`'s `SESSION_STARTS`, vouched as the whole file it makes. Raises
        OSError when the ledger can't take it, writing nothing, which the callers let pass: that
        session then resumes as one with no row. The caller refuses an unvouched file first
        (`_unvouched_refusal()`), so an edited row is never vouched by the next."""'''
    assert s.count(o) == 1
    s = s.replace(o, n)
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts tests && uv run --group dev ruff check plugins/factory/scripts tests && uv run --group dev pytest -q -p no:randomly tests/test_factory_loop.py::test_config_defaults_and_its_warnings tests/test_evidence_record.py::test_a_failed_record_files_the_reply_and_is_named "tests/test_machine.py::test_command_slots_fall_back_to_the_whole_session_hold" tests/test_feature_map.py::test_agents_md_fits_100_columns 2>&1 | tail -3
Exit: 0
Output:
    183 files left unchanged
    All checks passed!
    .................                                                        [100%]
    17 passed in 3.87s
    [This command modified 2 files you've previously read: plugins/factory/scripts/factory.py, tests/test_factory_loop.py. Call Read before editing.]

### Call 100

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py tests/test_factory_depth.py tests/test_holding.py tests/test_autopilot.py tests/test_factory_seed.py -k "effort or fable or cost_row or resumed_session or child_env or previews_the_run or escalated_change_back or routes_a_seed or seed_spec_runs" 2>&1 | tail -3
Exit: 0
Output:
    ..................................                                       [100%]
    34 passed, 504 deselected in 12.50s

### Call 101

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 454 2>&1 | tail -8
Exit: 0
Output:
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 102

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py tests/test_factory_depth.py tests/test_holding.py tests/test_autopilot.py tests/test_factory_seed.py tests/test_land.py tests/test_train.py tests/test_factory_loop.py tests/test_evidence_record.py tests/test_feature_map.py -k "effort or fable or cost_row or resumed_session or records_its_figures or child_env or previews_the_run or escalated_change_back or routes_a_seed or seed_spec_runs or landing_fix_resumes or resolver_with_every_change or config_defaults_and_its_warnings or failed_record_files_the_reply or agents_md_fits or run_fields or round_check_on_the_base or begin_refusals"
Exit: 0
Output:
    ....................................................                     [100%]
    52 passed, 1360 deselected in 22.19s

### Call 103

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_machine.py::test_command_slots_fall_back_to_the_whole_session_hold" tests/test_skills.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [  9%]
    ........................................................................ [ 19%]
    ........................................................................ [ 29%]
    ........................................................................ [ 38%]
    ........................................................................ [ 48%]
    ........................................................................ [ 58%]
    ........................................................................ [ 67%]
    ........................................................................ [ 77%]
    ........................................................................ [ 87%]
    ........................................................................ [ 97%]
    ......................                                                   [100%]
    742 passed in 29.88s

### Call 104

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    425 files already formatted

### Call 105

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/holding.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M tests/test_autopilot.py
     M tests/test_factory_agent.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_factory_seed.py
     M tests/test_holding.py
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/454-factory-effort-by-rule-and-fable-on-the-persons-word/
    05256d36 File 2026-12-19-2

