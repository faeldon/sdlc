# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 405afe10-1e8a-4671-beab-5d7cf45dcf57
Task: build

### Call 1

Command:
    ls .sdlc/work/643-failed-build-resumes-its-session/ && cat .sdlc/work/643-failed-build-resumes-its-session/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      through the train, keeping only the resume choice.

    ## Open questions

    - Is the failed session told by its costs row (a failure recorded for its session id and round),
      or by a mark the failure writes? Whichever a vouched record already holds.

    ## Approach

    In `cmd_agent()`, where `resumed` is decided, add: `task == "build"` and the last session in
    `runs/builder.sessions` was started for this round, failed, filed no `build/round-<N>.md`, and
    wasn't itself such a resume. Then resume it, with a new prompt part (`build`, `report-again`) saying
    its session ended before its report was filed, and to give the round report again from what it
    did, checking the worktree as it stands. Record the resume so a second failure falls back to a
    fresh session. Say so in the factory README's account of a failed session. Test both paths with
    the `_claude()` stand-in the agent tests already use.
    ?? .sdlc/work/643-failed-build-resumes-its-session/
    67d8b7ca Close 642-evidence-informs-never-stops
    5104ffdf The evidence check informs the reviewers and never stops a build
    632b4be7 File 2026-12-28-5

### Call 2

Command:
    ls -R .sdlc/work/643-failed-build-resumes-its-session/runs; F=plugins/factory/scripts/factory.py; wc -l $F; grep -n "RESUMES\|def cmd_agent\|resumed\b\|resumed =\|builder.sessions\|def _claude\|costs.jsonl\|def _record_cost\|def record_cost" $F | head -80
Exit: 0
Stages: 0 0
Output:
    12124:        if not resumed:
    12133:        if not resumed and task not in (REASK, "land-reask"):
    13395:    Path("runs") / "builder.sessions", Path("runs") / "resolver.sessions",
    14201:    """The seed's spec-writer prompt: a revision's or a recheck's part to the session resumed,
    14225:    the draft and its questions, `runs/spec-writer.sessions` and `runs/costs.jsonl`. `--revise`
    14247:    resumed = bool(revise or recheck)
    14249:    if resumed and not refusals and not ids:
    14251:    scaffold = None if refusals or resumed else seed_scaffold(main, meta.get("slug") or "", title)
    14252:    if not refusals and not resumed and scaffold is None:
    14262:    session = ids[-1] if resumed else str(uuid.uuid4())
    14263:    model, effort, model_from = started_as(main, folder, session, resumed, role, cfg, 2, "full",
    14268:    if not resumed and (
    14280:        how = "--resume" if resumed else "--session-id"
    14281:        if not resumed:
    14291:        if not resumed:
    15171:def _spike_brief(main: Path, seed: str, state: dict, resumed: bool) -> dict:
    15177:        "seed": seed, "state": "open", "resumed": resumed,
    15191:    rerun while it is open makes nothing and says `resumed`."""
    15200:    resumed = state is not None
    15231:    return emit(_spike_brief(main, seed, state, resumed))

### Call 3

Command:
    sed -n 11886,12260p plugins/factory/scripts/factory.py
Exit: 0
Output:
            try:
                _vouch(root, folder, target, text)
            except OSError as e:
                return emit({**out, "problem": f"couldn't vouch for the marshal's reply: {e}"}, 1)
        target.write_text(text, encoding="utf-8", newline="\n")
        # The run's first report sets its light panel (569 R2): recorded once, by this task alone.
        if task == "build":
            record_panel(root, folder, target)
        # The reply counts only for the build its session read, as written here (581 R6).
        if reading and (why := patch_round.record_review_build(root, folder, target, reading)):
            return emit({**out, "problem": why}, 1)
        # A round only answers wrote is recorded, so its review reads what they changed (257).
        if task == "decided":
            out["answered"] = record_answer(root, folder, target, decided, before)
        # The directions and answers the prompt carried, recorded for the round the reply went to,
        # so the session is never sent them again (273 R3); words written mid-session wait.
        sent = state.get("directing") or []
        m = re.fullmatch(r"round-(\d+)\.md", target.name) if sent and _builds(task, role) else None
        if m and record_directed(root, folder, int(m.group(1)), sent):
            out["directed"] = sent

### Call 4

Command:
    cat .sdlc/work/643-failed-build-resumes-its-session/runs/builder.sessions .sdlc/work/643-failed-build-resumes-its-session/runs/session-start.jsonl; sed -n 11040,11130p plugins/factory/scripts/factory.py
Exit: 0
Output:
            f.write(line + "\n")


    def run_cost(folder: Path) -> dict:
        """What the change's agent runs cost so far, from `runs/costs.jsonl`: `usd`, each session's
        last reported total summed (Claude Code's API-equivalent figure, not a bill), split `by_role`
        and `by_model`; `tokens`, every run's own usage summed; `runs`, the lines read; and `unknown`,
        the sessions that reported no cost and the lines that don't parse, which are skipped. Read as
        bytes, so a line holding a byte that won't decode is one that doesn't parse (401)."""
        path = folder / run_records.COSTS
        last: dict[str, dict] = {}
        tokens = dict.fromkeys(USAGE_FIELDS, 0)
        runs = unknown = 0
        for line in path.read_bytes().splitlines() if path.is_file() else []:
            try:
                row = json.loads(line)
            except ValueError:
                row = None
            if not isinstance(row, dict) or not isinstance(row.get("session"), str):
                unknown += 1 if line.strip() else 0

### Call 5

Command:
    grep -n "MENDED\|REASKED\|^WATCHED\|SESSION_STARTS =" scripts/run_records.py | head -30; grep -n "def mended\|def _record_mend\|def _unrecord_mend\|def _append_line\|def _drop_line\|def reasked\|def _unvouched_refusal\|def _vouch\b\|def vouched\|def record_session_start\|def _session_files\|def _builds\|def holds\b" plugins/factory/scripts/factory.py
Exit: 0
Output:
    84:# Each citation a mend refused as never ran (490): one JSON line, `mend` its `MENDED` line and
    2524:    by its mark, and the mends (`MENDED`), a build's apart from a landing's; and those mends by
    2614:    # Each never-run mend's `MENDED` line, and its role (490).
    2616:    for line in (show(MENDED.as_posix()) or "").splitlines():
    2660:    """`autonomy_counts()`'s `never_ran` (490 R12), from `never`, each never-run mend's `MENDED`
    2944:SESSION_STARTS = Path("runs") / "session-start.jsonl"
    4999:def _record_mend(folder: Path, rnd: int, role: str) -> str | None:
    5020:def _unrecord_mend(folder: Path, before: str | None) -> None:
    5712:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    5777:def vouched(root: Path, folder: Path, path: Path) -> bool:
    5788:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    6342:def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
    6358:def record_session_start(root: Path, folder: Path, row: dict) -> None:
    7048:def _session_files(root: Path, folder: Path, row: dict) -> tuple[Path | None, Path | None]:
    9697:def mended(folder: Path) -> set[tuple[str, int]]:
    9710:def reasked(folder: Path) -> set[tuple[str, int]]:
    9755:def _append_line(path: Path, line: str) -> None:
    9761:def _drop_line(path: Path, line: str) -> None:
    10984:def holds(role: str, reply: str, task: str | None = None) -> bool:
    11185:def _builds(task: str, role: str | None) -> bool:

### Call 6

Command:
    F=plugins/factory/scripts/factory.py; sed -n 5700,5800p $F; sed -n 6330,6380p $F; sed -n 9690,9770p $F; grep -n "^WATCHED\|WATCHED =" $F scripts/run_records.py
Exit: 0
Output:
        return outside_unrun(why) and (role, rnd) not in outside_reruns(folder)


    def _append_line(path: Path, line: str) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8", newline="\n") as f:
            f.write(line + "\n")


    def _drop_line(path: Path, line: str) -> None:
        """Remove the last `line` from `path`, every other line as it was."""
        with suppress(OSError):
            lines = path.read_text(encoding="utf-8").splitlines()
            if line in lines:
                del lines[len(lines) - 1 - lines[::-1].index(line)]
                path.write_text("".join(f"{x}\n" for x in lines), encoding="utf-8", newline="\n")


    def verdict_mend(folder: Path, state: dict, role: str | None) -> bool:
    plugins/factory/scripts/factory.py:5844:WATCHED = (

### Call 7

Command:
    F=plugins/factory/scripts/factory.py; grep -n "def part\b\|def _part\|prompts/\|PROMPT_PARTS\|def prompt_part" $F | head; ls plugins/factory/; sed -n 5844,5860p $F
Exit: 0
Output:
    README.md
    scripts
    skills
    WATCHED = (
        "decisions.md",
        "spec.md",
        EDITED.as_posix(),
        "runs/unrecorded",
        run_records.UNRUN.as_posix(),
    )


    # The marker of an agent's own session (378 R4): `_claude()` gives it to every session, an agent's
    # own commands keep it (`session_marker()`), and `child_env()` strips it from every host command.
    # `tell`, the person's write, refuses while it is set. Like `AUTOPILOT_RUN_ENV`, a guard against
    # an agent running `tell` by accident, not a boundary against one that unsets it on purpose.
    AGENT_SESSION_ENV = "SDLC_FACTORY_AGENT_SESSION"
    # The ledger's third row (378 R2): the person's write of `decisions.md` through `tell`, from the
    # text it read (`from`, its `_record_digest()`, or `PERSON_FROM_MISSING`) to the text it wrote
    # (`sha256`). With `from`, it never equals a `_ledger_line()` row, so it vouches for no record.

### Call 8

Command:
    F=plugins/factory/scripts/factory.py; sed -n 9420,9600p $F; ls plugins/factory/prompts; cat plugins/factory/prompts/build.md | head -80
Exit: 0
Stages: 0 0
Output:
    ## restart

    The approver escalated this change after round ${before}, and the person sent it back for another build: read ${rel}/${archive} and build round ${round} to answer it, test first.

    ## skip

    This is the run's first report, so it may lay out the light review: while the diff touches no sensitive path, any of ${skippable} whose review it doesn't need can be left out, one line each, `- SKIP REVIEW: <reviewer>: <why>`, the why sayin

    ## restart-words

    The person adds: ${words}

    ## upgraded

    ${decision} is decided in decisions.md: ${answer}. So this change is now Tier 2, upgraded before round ${round}, and ${rel}/spec.md is its approved spec. Build round ${round} to the spec, test first. Every other ticked line in decisions.md

    ## autopilot

    This run is autopilot's, while the person is away: no one reads it before it lands. If the change can only be built by breaking a contract, a hard rule or a guard (in ${policy}, AGENTS.md or the invariant tests), say so on its own line, `-

### Call 9

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^def _task" $F; sed -n "$(grep -n '^def _task' $F | cut -d: -f1),+20p" $F; sed -n 11280,11340p $F; ls tests | grep -i factory | head -30
Exit: 0
Output:
                prompt += " " + prompt_part("review", "upgraded", decision=upgrade["decision"])
            before = [r for r in state["rounds"] if r["round"] < rnd and role in r["reviews"]]
            answered = state.get("answered") or {}
            if answered.get("narrowed"):
    factory_helpers.py
    test_factory_agent.py
    test_factory_decisions.py
    test_factory_depth.py
    test_factory_docs.py
    test_factory_edits.py
    test_factory_eval.py
    test_factory_gate.py
    test_factory_loop.py
    test_factory_park.py
    test_factory_seed.py
    test_factory_spike.py
    test_factory_stop.py
    test_factory_sweep.py
    test_factory_tune.py
    test_factory_ui.py

### Call 10

Command:
    grep -n "^def \|_claude" tests/test_factory_agent.py | head -80; grep -n "^def " tests/factory_helpers.py | head -60
Exit: 0
Stages: 0 0
Output:
    251:def _verdicts(root, capsys, head=None) -> dict:
    258:def _record(root, capsys, head: str) -> tuple[int, dict]:
    262:def _head(root: Path) -> str:
    272:def _touch(root: Path, path: str) -> None:
    277:def _report(root: Path, n: int, text: str) -> None:
    287:def _from_main(tmp_path: Path, stage: str = "design") -> tuple[Path, Path]:
    302:def _on_main(root: Path, factory_toml: str) -> None:
    312:def _on_base(root: Path, factory_toml: str) -> None:
    325:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    337:def _gate(root, capsys) -> tuple[int, dict]:
    341:def _fixed(root: Path, n: int = 1) -> None:
    351:def _step(root: Path) -> Path:
    355:def _fields(root: Path) -> dict:
    369:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    379:def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    389:def _commit_on_main(root: Path, name: str, text: str) -> None:
    395:def _files(folder: Path) -> dict[str, bytes]:
    418:def _tier1_run(
    433:def _upgraded(root: Path, folder: Path, n: int = 2) -> None:
    490:def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:

### Call 11

Command:
    sed -n 1,50p tests/test_factory_agent.py; sed -n 296,345p tests/test_factory_agent.py; sed -n 1096,1210p tests/test_factory_agent.py; sed -n 104,155p tests/factory_helpers.py
Exit: 0
Output:
            (root / ".sdlc").mkdir()
            (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        _git(root, "checkout", "-q", "-b", branch)
        folder = root / ".sdlc" / "work" / NAME
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(INTENT.format(tier=tier, stage=stage), encoding="utf-8")
        # Each as its writer leaves it, so the output checks (428) pass: a spec holds a requirement.
        (folder / "spec.md").write_text(
            "# 008 — spec.md\n\nWritten.\n\n## Requirements\n\nR1. It holds.\n", encoding="utf-8"
        )
        (folder / "plan.md").write_text("# 008 — plan.md\n\nWritten.\n", encoding="utf-8")
        return root


    def _run(capsys, fn, *args) -> tuple[int, dict]:
        code = fn(*args)
        return code, json.loads(capsys.readouterr().out)

### Call 12

Command:
    grep -n "FAKE_CLAUDE" -r tests/conftest.py | head; grep -n "def claude" -A40 tests/conftest.py | head -70
Exit: 0
Stages: 0 0
Output:
    tests/conftest.py:838:replies = replies or [os.environ.get("FAKE_CLAUDE_REPLY", "")]
    tests/conftest.py:839:figures = json.loads(os.environ.get("FAKE_CLAUDE_FIGURES", "{}"))
    tests/conftest.py:857:    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    tests/conftest.py:861:    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    tests/conftest.py:862:    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    tests/conftest.py:863:    monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
    853:def claude(tmp_path: Path, monkeypatch):
    854-    """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
    855-    bin_dir = tmp_path / "claude-bin"
    856-    bin_dir.mkdir()
    857-    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    858-    (bin_dir / "claude").chmod(0o755)
    859-    log = tmp_path / "claude.jsonl"
    860-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    861-    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    862-    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    863-    monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
    864-    monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
    865-    monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
    866-    return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 13

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "failed_build" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            assert code == 1
            failed = out["session"]
            monkeypatch.delenv("FAKE_CLAUDE_EXIT")
            code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    >       assert code == 0 and out["session"] == failed and claude()[-1]["argv"][-2] == "--resume"
    E       AssertionError: assert (0 == 0 and '10096ad5-bb3...-ef19f16c8538' == 'ff775977-c30...-60c32880a6a9'
    E
    E         - ff775977-c300-4b36-bae3-60c32880a6a9
    E         + 10096ad5-bb30-4a35-ac6c-ef19f16c8538)

    tests/test_factory_agent.py:1203: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_a_failed_build_resumes_its_session_once_for_the_report
    FAILED tests/test_factory_agent.py::test_a_failed_build_s_resume_files_its_clean_reply
    2 failed, 169 deselected in 1.57s

### Call 14

Command:
    sed -n 13385,13405p plugins/factory/scripts/factory.py; grep -n "STOPPED_EXIT =\|PERSON_STOPPED =" plugins/factory/scripts/factory.py
Exit: 0
Output:
    # The change's own records a resolve run writes mid-rebase, the builder's or the resolver's (its
    # cost line, its step and the time of the step it left, `_record_land()`'s `LAND_TIMES`, a fresh
    # session's id, its session's wait for the machine, 359, and what it used, 360): staged by
    # `--continue`, so they go into the rebased commit and the rebase never refuses on them.
    RESOLVE_RECORDS = (
        run_records.COSTS, run_records.LAND_STEP, run_records.LAND_TIMES,
        Path("runs") / "builder.sessions", Path("runs") / "resolver.sessions",
        Path("runs") / "marshal.sessions", run_records.MACHINE_WAITS, run_records.MACHINE_USE,
        run_records.SESSION_STARTS,
    )  # fmt: skip


    COUNTER = ".sdlc/last-id"
    # The most commits `resolve` carries past a conflict in the counter alone, so it never spins.
    RESOLVE_STEPS = 20


    9882:STOPPED_EXIT = 130
    9883:PERSON_STOPPED = "stopped by the person"

### Call 15

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    s=s.replace('''"build": {"first": "", "restart": "before rel archive round", "restart-words": "words",
                      "upgraded": "decision answer round rel", "autopilot": "policy",
                      "skip": "skippable"},''','''"build": {"first": "", "restart": "before rel archive round", "restart-words": "words",
                      "upgraded": "decision answer round rel", "autopilot": "policy",
                      "skip": "skippable", "report-again": "round"},''')
    open(p,'w').write(s)
    EOF
    grep -n '"report-again": "round"' plugins/factory/scripts/factory.py
Exit: 0
Output:
    9449:                  "skip": "skippable", "report-again": "round"},

### Call 16

Command:
    cat >> plugins/factory/prompts/build.md <<'EOF'

    ## report-again

    Your session ended before its report was filed, so nothing of round ${round} reached the factory. Don't build it again: check the worktree as it stands, finish what is left if anything is, and give your round report again, whole, from what you did, as your final reply: everything the report owes, its `- DECISION:` lines and `## Evidence` included.
    EOF
    uv run --group dev pytest -q tests/test_factory_agent.py -k "failed_build or failing_files_nothing or resumed_session" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    4 passed, 167 deselected in 1.96s

### Call 17

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "failed_build" 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    _________ test_a_failed_build_resumes_its_session_once_for_the_report __________
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2813/test_a_failed_build_resumes_it0')
        def test_a_failed_build_resumes_its_session_once_for_the_report(
            """643: a build session that failed and filed no report is resumed by the next `--task
            failed = out["session"]
    >       assert code == 1 and argv[-2:] == ["--resume", failed], "the failed session is resumed"
    E       AssertionError: the failed session is resumed
    E       assert (1 == 1 and ['--session-i...65fe6b6c81de'] == ['--resume', ...72aebf5bdd99']

### Call 18

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "failed_build" 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    _________ test_a_failed_build_resumes_its_session_once_for_the_report __________
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2815/test_a_failed_build_resumes_it0')
        def test_a_failed_build_resumes_its_session_once_for_the_report(
            """643: a build session that failed and filed no report is resumed by the next `--task
            failed = out["session"]
            assert code == 1 and argv[-2:] == ["--resume", failed], "the failed session is resumed"

### Call 19

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "failed_build" 2>&1 | grep -E "^E  |^>|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    _________ test_a_failed_build_resumes_its_session_once_for_the_report __________
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2816/test_a_failed_build_resumes_it0')
        def test_a_failed_build_resumes_its_session_once_for_the_report(
            """643: a build session that failed and filed no report is resumed by the next `--task
            failed = out["session"]
            assert code == 1 and argv[-2:] == ["--resume", failed], "the failed session is resumed"
    >       assert code == 0 and argv[-2] == "--session-id" and argv[-1] != failed, "resumed once a round"
    E       AssertionError: resumed once a round

### Call 20

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "failed_build" 2>&1 | tail -1; grep -n "failed session\|files no reply\|never retried\|is reported" plugins/factory/README.md | head
Exit: 0
Stages: 1 0
Output:
    2 passed, 169 deselected in 0.77s

### Call 21

Command:
    grep -n -i "fail" plugins/factory/README.md | grep -i "session\|agent\|claude" | head -20; grep -rn "builder.sessions\|RESUMES" plugins/factory/README.md docs/*.md | head
Exit: 0
Stages: 0 0
Output:
    303:  stopped, a command or agent that fails), naming
    594:  legend name both rooms: `agents 6 of 6, small commands 9 of 17`. A full pool never fails a step: it waits its turn, printing
    plugins/factory/README.md:1355:agent's session and under autopilot) records it, and only that run's new builder sessions start on
    plugins/factory/README.md:1474:                                by factory.py fable alone, vouched; its new builder sessions run
    plugins/factory/README.md:2160:  (`run_records.handbacks()`, 518), `runs/builder.sessions`, whose presence makes a Tier 2's
    docs/REFERENCE.md:1021:  is recorded (`runs/builder.sessions`), a missing or unfilled plan is no gap, and `status` and the

### Call 22

Command:
    grep -n -i "resum" plugins/factory/README.md | head -40; sed -n 1460,1500p plugins/factory/README.md
Exit: 0
Output:
                                    answered as - <stamp> decided by autopilot: D<n> (<kind>): <answer>
      runs/costs.jsonl              each agent run's reported cost, duration and tokens, with its role
                                    and model, its effort (null with no flag), model_from (person for
                                    Fable on your word, else config), its task, its round (or landing
                                    round, land), and its purpose: spec, build, rework, gate-fix,
                                    mend, rerun or land; a session you stopped is always a row,
                                    "stopped": true, its cost null when it streamed no result
      runs/ready-waits.jsonl        what the change waited on once ready, precheck's rows, and a
                                    handback row, {"mark": "handback", "at": <stamp>}, each time
                                    stage <NNN> test hands it back, for close's split of ready_wait
      runs/machine-waits.jsonl      each wait a heavy step made for the machine's slots or memory, by
                                    cause, for close's splits and the retrospective
      runs/machine-use.jsonl        what each heavy step used once it held its slots, a row as it let
                                    them go, which close reads into its Sdlc-Use lines
      runs/spike.jsonl              each spike run on the change's seeds before it existed, a row
                                    open-seed carried from .sdlc/reports/spikes/<id>/: seed, started,
                                    ended, kept, base, and figures or why, in fixed words; close
                                    reads it into Sdlc-Spike's seed keys
      runs/ejections.jsonl          each time a landing train put the change back, or its begin left
                                    it out (a refusal): when (at), its

### Call 23

Command:
    sed -n 1280,1300p plugins/factory/README.md; grep -n "exits non-zero\|no result\|session that fails\|fails, \|a failed" plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    return text, and the skill writes it to the change's folder.

    **Why each agent is a `claude -p` of the factory's own** (624). Claude Code's background sessions
    (`claude --bg`, `claude agents`, `stop`, and a session's `SendMessage`, `ListAgents`, `TaskStop`
    and `Monitor`) were weighed against `factory.py agent`, and the factory keeps its own call. A
    background session starts and resumes one as the call does, but hands back neither the reply nor
    the `stream-json` events that the evidence, the cost and the command audit are read from, nor an
    exit to wake on. A spike on claude 2.1.352 (2026-12-27) measured it: `--bg` refuses `--print`
    (`--bg and --print conflict`), and without it takes `--output-format stream-json` silently and
    prints no stream, `claude logs` giving the terminal's screen; it ignores `--session-id` and picks
    its own, so the factory couldn't choose the id it resumes; and its `cost-state` reaches the
    transcript only once `claude stop` runs, the session sitting idle or done with a live process
    until then. On a short prompt asking for a one-word reply, in the same checkout on the same model,
    a `--bg` session read 26% more input tokens and cost 7.6% more than `claude -p`, a single sample,
    in which the working directory moved the cost more than `--bg` did. The spike's session ran in the
    directory it was started in, with no worktree of its own; `claude rm` deletes a session's worktree
    when it has one. The guards around the call (the records ledger, the `HEAD` stop, the machine's
    409:  behind the same prompt; a case that then fails, hits the sandbox, is inconclusive or is skipped
    643:  little, no reading (Windows has none) or a reading that fails, even mid-wait, it falls back to
    1487:                                "stopped": true, its cost null when it streamed no result

### Call 24

Command:
    grep -rn -i "problem\b.*session\|session.*fail\|fails\b" plugins/factory/skills/build/*.md plugins/factory/prompts/orienting.md | head -15
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 25

Command:
    ls plugins/factory/skills/build/; grep -rn -i "problem" plugins/factory/skills/build/ plugins/factory/prompts/orienting.md | head -15
Exit: 0
Stages: 0 0
Output:
    answers.md
    hold.md
    park.md
    patch-round.md
    rerun.md
    seed.md
    SKILL.md
    words.md
    plugins/factory/skills/build/rerun.md:72:A refusal or a `problem` is reported, and step 2 reads the run as it stands. Never run a reask
    plugins/factory/skills/build/seed.md:40:lines included. For a group, one Problem covers every entry.
    plugins/factory/skills/build/seed.md:47:`# NNN — <title>`, `## Problem`, `## Outcome`, `## Adds or removes` (what it adds, and whether
    plugins/factory/skills/build/seed.md:52:Tier 2's Problem names each nit id. Beyond the group's, take in only those `seed`'s `offered_nits`
    plugins/factory/skills/build/SKILL.md:47:problem. A `plan.md` is the builder's choice, and approving this run accepts it unseen.
    plugins/factory/skills/build/SKILL.md:143:shortened: its `# ` title, then its `## Problem` and `## Outcome` sections as written, and for a
    plugins/factory/skills/build/SKILL.md:316:stops nothing. A `problem` or a refusal is a stop, reported for that change alone.
    plugins/factory/skills/build/SKILL.md:451:   - **`stop`**: report its `problems` for the change, with the way on that `runs/stopped.md` words,

### Call 26

Command:
    grep -rln "runs/fable.md\|FABLE_RECORD" tests scripts plugins --include=*.py | head; grep -rn "FABLE_RECORD" scripts/*.py plugins/factory/scripts/*.py | grep -v "^plugins/factory/scripts/factory.py" | head
Exit: 0
Stages: 0 1 0
Output:
    (eval):1: no matches found: --include=*.py

### Call 27

Command:
    git grep -n "fable.md\|FABLE_RECORD\b" -- '*.py' | grep -v "factory.py:" | head
Exit: 0
Stages: 0 0 0
Output:
    tests/test_factory_agent.py:390:    assert not (folder / factory.FABLE_RECORD).exists(), "start shows it; fable records it"
    tests/test_factory_agent.py:402:    assert not (folder / factory.FABLE_RECORD).exists()
    tests/test_factory_agent.py:414:    record = folder / factory.FABLE_RECORD
    tests/test_factory_agent.py:433:    assert set(_files(folder)) - {"intent.md", "spec.md", "plan.md"} == {"runs/fable.md"}
    tests/test_factory_seed.py:672:    assert not (folder / factory.FABLE_RECORD).exists()

### Call 28

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_agent.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_agent.py; uv run --group dev pytest -q -n ${SDLC_CPUS:-4} tests/test_factory_agent.py tests/test_factory_loop.py tests/test_factory_stop.py tests/test_factory_docs.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    E501 Line too long (110 > 100)
         --> plugins/factory/scripts/factory.py:11934:101
          |
    11932 |     line. A failed session files no reply, only its figures when it reported any, and is
    11933 |     reported, never retried; a failed build's, once a round, is resumed by the next build to give
    11934 |     its report again (`FAILED_BUILDS`, 643). A session the person stopped (`stop`, 629) files no reply either:
          |                                                                                                     ^^^^^^^^^^
    11935 |     its row is always recorded, marked `stopped`, and a build-loop step at `stage: build` leaves
    11936 |     the vouched `runs/stopped-by-person.md` (`person_stop()`). A session of a role that edits
          |

    Found 1 error.
    ........................................................................ [ 90%]
    ...............................................                          [100%]
    479 passed in 68.03s (0:01:08)

### Call 29

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_agent.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_agent.py; git grep -n "PROMPT_PARTS\|report-again\|\"skippable\"" -- tests | head
Exit: 0
Stages: 0 0
Output:
          |
    11934 |     its report again (`FAILED_BUILDS`, 643). A session the person stopped (`stop`, 629) files no
    11935 |     reply either: its row is always recorded, marked `stopped`, and a build-loop step at `stage:
    11936 |     build` leaves the vouched `runs/stopped-by-person.md` (`person_stop()`). A session of a role that edits
          |                                                                                                     ^^^^^^^
    11937 |     (`EDITS_ROLES`) that changed a `WATCHED` file is a `problem` naming it, its reply filed, with
    11938 |     the vouched `runs/edited.md` (`session_edits()`)."""
          |

    Found 1 error.
    tests/test_evidence_record.py:56:    assert prompted.PROMPT_PARTS["mend"]["evidence"] == frozenset({"problems"})
    tests/test_evidence_record.py:78:    assert prompted.PROMPT_PARTS["mend"]["behaviour-evidence"] == frozenset({"problems"})
    tests/test_factory_depth.py:263:            "reviewers": ["code"], "rounds": 1, "chosen": True, "skippable": []
    tests/test_factory_depth.py:1235:    assert "light" in factory.RUN_KEYS and fields["light"]["skippable"] == ["behaviour"]
    tests/test_factory_depth.py:1236:    before = {**fields, "light": {k: v for k, v in fields["light"].items() if k != "skippable"}}
    tests/test_prompts.py:836:    disk is one the script declares: an agent's (`PROMPT_PARTS`), or one a session reads and the
    tests/test_prompts.py:848:    declared = {(f, p) for f, parts in factory.PROMPT_PARTS.items() for p in parts}
    tests/test_prompts.py:850:    stems = sorted([*factory.PROMPT_PARTS, *factory.SESSION_PROMPTS])
    tests/test_prompts.py:853:    assert not set(factory.SESSION_PROMPTS) & set(factory.PROMPT_PARTS)
    tests/test_prompts.py:854:    for name in factory.PROMPT_PARTS:

### Call 30

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_agent.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_agent.py && uv run --group dev pytest -q -n ${SDLC_CPUS:-4} tests/test_prompts.py tests/test_factory_agent.py tests/test_modules.py 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    All checks passed!
    2 files already formatted
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - AssertionE...
    1 failed, 492 passed in 53.84s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_prompts.py::test_every_prompt_part_is_rendered 2>&1 | grep -E "^E " | head; grep -n "def test_every_prompt_part_is_rendered" -B5 -A30 tests/test_prompts.py | head -60
Exit: 0
Stages: 0 0
Output:
    845-    monkeypatch.setattr(factory, "prompt_part", spy)
    846-    for name in CASES:
    847-        _render(name, tmp_path, monkeypatch)
    848-    declared = {(f, p) for f, parts in factory.PROMPT_PARTS.items() for p in parts}
    849-    assert declared - seen == set()
    850-    stems = sorted([*factory.PROMPT_PARTS, *factory.SESSION_PROMPTS])
    851-    assert sorted(p.stem for p in PROMPTS.glob("*.md")) == stems
    852-    assert "orienting" in factory.SESSION_PROMPTS
    853-    assert not set(factory.SESSION_PROMPTS) & set(factory.PROMPT_PARTS)
    854-    for name in factory.PROMPT_PARTS:
    855-        assert not isinstance(factory._prompt_file(name), str), name
    856-
    857-
    858-def _doctored(tmp_path: Path, monkeypatch, name: str, old: str, new: str) -> None:
    859-    """A copy of the prompts folder with `old` in `name`'s file replaced by `new`, read in place
    860-    of the plugin's own."""
    861-    copy = tmp_path / "prompts"
    862-    shutil.copytree(PROMPTS, copy)
    863-    path = copy / f"{name}.md"
    864-    text = path.read_text(encoding="utf-8")

### Call 32

Command:
    sed -n 1,60p tests/test_prompts.py; grep -n "^CASES\|^def _render\|^def _case_\|\"build-" tests/test_prompts.py | head -60; ls tests/prompts* tests/golden* 2>/dev/null | head
Exit: 0
Stages: 1 0
Output:
    idea: 2026-11-01-3
    fixes: [2026-11-02-1]
    ---

    # 008 — Reopen saved drafts
    """

    UPGRADE = {
    603:CASES: dict[str, Callable[[Case], str]] = {
    614:    "build-restart": lambda c: _restart(c, reconsider=False, words=False),
    615:    "build-restart-reconsider": lambda c: _restart(c, reconsider=True, words=False),
    616:    "build-restart-words": lambda c: _restart(c, reconsider=False, words=True),
    617:    "build-restart-reconsider-words": lambda c: _restart(c, reconsider=True, words=True),
    618:    "build-upgraded": lambda c: c.task(_state(round=2, upgraded=UPGRADE), "build", "builder"),
    619:    "build-skip": _build_skip,
    722:    "build-autopilot": lambda c: _autopilot(c, "build", _state(), "builder"),
    740:def _render(name: str, tmp_path: Path, monkeypatch) -> str:
    971:    for name in ("build-restart-reconsider-words", "arbitrate", "train-resolve"):
    1060:    for task, name in {"build": "build", "upgraded": "build-upgraded", "fix": "fix",
    (eval):1: no matches found: tests/golden*

### Call 33

Command:
    grep -n "^def _build_skip" -A20 tests/test_prompts.py; grep -n "^class Case" -A40 tests/test_prompts.py | head -60; sed -n 600,612p tests/test_prompts.py; sed -n 740,770p tests/test_prompts.py
Exit: 0
Output:
            path.write_text(told, encoding="utf-8", newline="\n")
            pytest.fail(f"recorded {path.name}: review it in the diff, then run again unrecorded")
        assert told == path.read_text(encoding="utf-8")


    @pytest.mark.parametrize("name", sorted(CASES))
    def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
        """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
        told = _render(name, tmp_path, monkeypatch)
        record = bool(os.environ.get("SDLC_RECORD_PROMPTS"))
        _check_recorded(told, RECORDED / f"{name}.txt", record)


    def test_a_recorded_copy_fails_the_run_that_wrote_it(tmp_path) -> None:
        """502 R14: record mode writes the copy and then fails, saying so; unrecorded, a copy that
        matches passes and one that differs fails."""
        path = tmp_path / "prompts" / "case.txt"
        with pytest.raises(pytest.fail.Exception, match="recorded case.txt: review it in the diff"):
            _check_recorded("the prompt\n", path, True)
        assert path.read_text(encoding="utf-8") == "the prompt\n"

### Call 34

Command:
    sed -n "$(grep -n '^def _task(' plugins/factory/scripts/factory.py | cut -d: -f1),+75p" plugins/factory/scripts/factory.py
Exit: 0
Output:
            return patch_round._patch_task(root, folder, task, role)
        if task == REASK:
            return _reask_prompt(root, folder, state, role, head, rel)
        # The design notes in the change's checkout (486 R4): a draft and a revision end with them,
        # never a recheck.
        kept = run_records.CHANGE_NOTES
        notes = notes_part(root / kept, kept.as_posix()) if task == "spec" else ""
        if task == "spec" and revise:
            words = read_revision(folder, revise)
            if words is None:
                return f"{revise} isn't a `- [x] {revise} (person, revise): …` line in decisions.md"
            return (
                prompt_part("spec", "revise", words=words) + notes,
                folder / run_records.SPEC_DRAFT,
                False,
            )
        if task == "spec" and recheck:
            return prompt_part("spec", "recheck"), folder / run_records.SPEC_DRAFT, False
        upgrade = state.get("upgraded")
        if task == "spec":

### Call 35

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''    # A build whose last session failed and filed no report resumes it to give the report again,
        # once a round (643).
        built = folder / "runs" / "builder.sessions"
        last = (built.read_text(encoding="utf-8").split() or [None])[-1] if built.is_file() else None
        again = bool(
            task == "build" and last and not target.exists()
            and failed_build(root, folder, last, state["round"])
        )  # fmt: skip
        if again:
            prompt = prompt_part("build", "report-again", round=state["round"])
    '''
    new='''    # A build whose last session failed and filed no report resumes it, once a round (643).
        again = task == "build" and report_again(root, folder, state)
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    old2='''    restart = state.get("restart")
        if task == "build" and restart and rnd == restart["round"]:'''
    new2='''    if task == "build" and report_again(root, folder, state):
            return prompt_part("build", "report-again", round=rnd), folder / "build" / f"round-{rnd}.md", False
        restart = state.get("restart")
        if task == "build" and restart and rnd == restart["round"]:'''
    assert s.count(old2)==1
    s=s.replace(old2,new2)
    old3='''def mark_failed_build('''
    new3='''def report_again(root: Path, folder: Path, state: dict) -> bool:
        """Whether this round's build resumes the last builder session to give its report again
        (643): it failed in this round, no `build/round-<N>.md` is filed, and it wasn't resumed for
        it yet (`failed_build()`)."""
        rnd = state["round"]
        path = folder / "runs" / "builder.sessions"
        ids = path.read_text(encoding="utf-8").split() if path.is_file() else []
        return (
            bool(ids)
            and not (folder / "build" / f"round-{rnd}.md").exists()
            and failed_build(root, folder, ids[-1], rnd)
        )


    def mark_failed_build('''
    s=s.replace(old3,new3)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py && uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev pytest -q tests/test_factory_agent.py -k "failed_build" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 file reformatted
    All checks passed!
    2 passed, 169 deselected in 1.37s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 36

Command:
    git diff plugins/factory/scripts/factory.py
Exit: 0
Output:
    +        if again:
    +            try:
    +                mark_failed_build(root, folder, f"{session} {rnd} resumed")
    +            except OSError as e:
    +                return emit({"refusals": [f"couldn't record the build's resume: {e}"]}, 1)
             # What a new session starts with, before it runs (454 R5): the last check that can refuse.
             if not resumed:
                 row = {"session": session, "role": role, "model": model, "effort": effort,
    @@ -12217,6 +12276,11 @@ def cmd_agent(
             if rerun:
                 # The rerun didn't happen, so it is still owed (468 R13).
                 _drop_line(folder / run_records.MENDED, f"{role} {rnd} {OUTSIDE}")
    +        # A build that failed is resumed by the next for its report (643); one unrecorded is
    +        # built afresh, as before.
    +        if task == "build" and not stopped and not again:
    +            with suppress(OSError):
    +                mark_failed_build(root, folder, f"{session} {rnd}")
             return emit({**out, "problem": "; ".join(p for p in (problem, edited) if p)}, 1)
         target.parent.mkdir(parents=True, exist_ok=True)
         # The last reply that holds the role's answer, else the last: a background task's notice

### Call 37

Command:
    python3 - <<'EOF'
    p='tests/test_prompts.py'
    s=open(p).read()
    old='''def _state(**over) -> dict:'''
    new='''def _build_report_again(c: Case) -> str:
        """643: a build after the round's build session failed with no report: the session resumed,
        told to give its report again."""
        (c.folder / "runs").mkdir()
        (c.folder / "runs" / "builder.sessions").write_text("s-b\\n", encoding="utf-8")
        c.mp.setattr(factory, "failed_build", lambda root, folder, session, rnd: session == "s-b")
        return c.task(_state(), "build", "builder")


    def _state(**over) -> dict:'''
    assert s.count(old)==1
    s=s.replace(old,new,1)
    old2='''    "build-skip": _build_skip,
    '''
    s=s.replace(old2, old2+'''    "build-report-again": _build_report_again,
    ''',1)
    open(p,'w').write(s)
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "build-report-again" 2>&1 | tail -2; cat tests/prompts/build-report-again.txt; uv run --group dev pytest -q -n 4 tests/test_prompts.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[build-report-again]
    1 failed, 113 deselected in 0.06s
    Your session ended before its report was filed, so nothing of round 1 reached the factory. Don't build it again: check the worktree as it stands, finish what is left if anything is, and give your round report again, whole, from what you did

    A full run of the suite, when you want one, is `uv run --quiet --script <factory-script> check 008`: it waits for a gate slot...........................................                               [100%]
    114 passed in 0.51s

### Call 38

Command:
    git grep -n "restart-words\|stopped-by-person.md" -- '*.md' | grep -v "^plugins/factory/prompts/\|^.sdlc/work" | head
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/README.md:1488:  runs/stopped-by-person.md     ROLE:, TASK:, ROUND:, SESSION: and AT: of a session you stopped
    plugins/factory/README.md:2070:leaves the vouched `runs/stopped-by-person.md` (`ROLE:`, `TASK:`, `ROUND:`, `SESSION:`, `AT:`),

### Call 39

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 643 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/643-failed-build-resumes-its-session/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    643-failed-build-resumes-its-session: the remote gate warns: the gate mirror's Actions budget is spent, so remote gates fall back here until 2027-01-01: raising it by $152 would carry it there

### Call 40

Command:
    ls .sdlc/work/643-failed-build-resumes-its-session/build/ 2>/dev/null; ls -t .sdlc/work/643-failed-build-resumes-its-session/runs/ | head; git status --short
Exit: 0
Output:
    machine-use.jsonl
    owed.md
    builder.sessions
    session-start.jsonl
    held.md
     M plugins/factory/README.md
     M plugins/factory/prompts/build.md
     M plugins/factory/scripts/factory.py
     M tests/test_factory_agent.py
     M tests/test_prompts.py
    ?? .sdlc/work/643-failed-build-resumes-its-session/
    ?? tests/prompts/build-report-again.txt

### Call 41

Command:
    cat .sdlc/work/643-failed-build-resumes-its-session/runs/owed.md | head -20
Exit: 0
Stages: 0 0
Output:
    NEXT: build
    ROUND: 1
    OWED: supervisor
    BY: check
    AT: 2026-12-28T00:03:53Z

### Call 42

Command:
    head -30 check.sh
Exit: 0
Output:
    # triggers. `--rest` (484) is pytest alone, told `--rest`, which runs exactly what `--round` left
    # out for the same `SDLC_CHANGED`: a landing's `[commands] land_rest`, which this repo no longer
    # sets (565), so it runs by hand. `--failed` is this repo's `[commands] bisect_check` (564): a
    # bisected prefix of a landing train whose tip's gate was red, told that gate's record
    # (`SDLC_RED_GATE`, attempt `SDLC_RED_ATTEMPT`). When `tests/failed_gate.py` can name the test ids
    # that failed there, pytest alone runs, told `--failed`, which keeps only those ids; when it can't
    # (a failure outside pytest, an error, fewer ids than pytest's count, no record), every step runs,
    # as a plain run. Its pass settles only the bisect: the train's tip is always gated by `check`
    # (or `land_remote`). Run plainly, as CI and ship run it, and as every landing runs it when its
    # remote can't run, nothing is left out.
    # `--remote` runs a gate on GitHub Actions on the private gate mirror (565, 572), the lint, the
    # format check and pytest there; its 0 leaves only the validates to run here, and any other exit
    # is this one's, run nothing after it: 75 (the remote couldn't run) hands the gate back, which
    # the factory then runs here as the local command on a gate's share, and a person by hand. The
    # factory's gate record names the remote that decided an attempt on its `Remote:` line.
    # `--round --remote` is this repo's `[commands] round_remote` (567), `tests/remote_gate.py run`,
    # `pytest --round` there, handed back to `round_check`, `./check.sh --round`. `--remote` alone is
    # its `land_remote` (572), `run --full`, the whole of pytest across the runners' shards, handed
    # back to `check`, `./check.sh`. `--failed --remote` is its `bisect_remote` (572): it asks
    # `tests/failed_gate.py` first, as `--failed` does; with ids it runs `run --failed`, those ids

