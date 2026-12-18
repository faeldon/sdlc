# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2ccb6bcb-31f0-4ab7-8862-5a050e6a5df7
Task: build

### Call 1

Command:
    ls .sdlc/work/435-flag-a-factory-change-idle-at-a-supervisor-step && cat .sdlc/work/435-flag-a-factory-change-idle-at-a-supervisor-step/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Subtraction: remove the supervisor's need to remember the exit**, for example by having each background process run the next step itself. That would turn every `agent` and `gate` into a loop driver, which is `train --run`'s and autopilo

    ## Verification

    Run by the factory, with no person present:

    - `uv run --group dev pytest -q tests/test_factory_sweep.py tests/test_stalled.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_windows.py`: every test passes.
    - `uv run --group dev pytest -q -m portable`: passes, `test_busy_lock_roundtrip` included.
    - `./check.sh`: ruff check, ruff format --check, the full suite and `claude plugin validate --strict` all pass.
    - The `checks.md` sections *Skills read the sweep* and *Docs name the stalled reading* each exit 0.

    The person's, since each needs a live factory run (paid agent sessions):

    - Start `/sdlc-factory:build` on a small Tier 1 change, and once a reviewer has exited, end the supervisor session without letting it read `verdicts`. After ten minutes, `/sdlc:status` shows the change under **Stalled** at `arbitrate` (or `
    - While a builder session is mid-run, `/sdlc:status` shows the change under Building, never Stalled.
    - After a context summary in a supervisor session, the build skill runs `factory.py sweep` before answering "what's next".
    ?? .sdlc/work/435-flag-a-factory-change-idle-at-a-supervisor-step/
    cc3f2944 Close 431-harness-snapshot-and-built-ins-evaluated-before-adopted
    13136a5e The retrospective notices what Claude Code added, and each overlap is evaluated before sdlc adopts it
    3b7d00c8 File 2026-12-18-4, 2026-12-18-5; Triage #369, #379, #380, #382, #383, #395, #397

### Call 2

Command:
    ls -la .sdlc/work/435-*/runs && head -50 .sdlc/work/435-*/runs/* ; grep -n "2026-12-18-2" -A8 .sdlc/work/inbox.md | head -30
Exit: 0
Output:
    ==> .sdlc/work/435-flag-a-factory-change-idle-at-a-supervisor-step/runs/spec-questions.md <==
    - Resolved, "How does the reading tell a running agent session from one that ended?": with a busy lock each `agent`, `gate`, `check` and `precheck` process holds for its life, as the train's run lock is (`landing.run_lock()`). The stream fi
    - Resolved, "A new `factory.py sweep`, a field on `ready` or `status`, or both?": both. `factory.py sweep` is the supervisor's live reading, and `status --json`'s `stalled` field (and the board) reads the record each factory process leaves.
    - Resolved, "Does core compute `next` itself, or only read a record the factory leaves?": it only reads `runs/owed.md`, which every factory process ending on the change writes from `loop_state()`. A pinned copy of `loop_state()` would be a
    - Resolved, with a choice the person may overturn, "How many idle minutes make a change stalled, and is it a config key?": a fixed 10 minutes (`STALL_MINUTES`), following `QUIET_HOURS`. A config key is the other choice: a host could tune it
    - Left for the person: should a change autopilot opened be exempt only while autopilot's run lock is held (R10, as drafted), or should Stalled also list autopilot's changes once its loop has stopped? As drafted, they show once the lock is f
    - Left for the person: `tell` writes the owed record, but a hand edit of `decisions.md` doesn't. Is that limit acceptable? A hand-answered `decide` then shows nothing until the next factory process runs.
    - Nit left: 2026-12-18-2 (reword the *Output checks* pointer in `docs/REFERENCE.md`), at the person's request, because change 434 takes it in. No nit is taken in, so the Requirements section has no `Nits taken in:` line.

    ==> .sdlc/work/435-flag-a-factory-change-idle-at-a-supervisor-step/runs/spec-writer.sessions <==
    04f9e551-d1c7-4f7f-bb6e-58dd7bf5ce51
    145:## [2026-12-18-2] [nit] reword "*Output checks*, below, say why" to "see *Output checks*, below"
    146-
    147-Left undone by 428-output-checks-replace-the-user-only-guard, filed as a nit when it landed: pre-existing: [context] docs/REFERENCE.md:~550: the added sentence "No hook runs before a shell call; *Output checks*, below, say why" is loose
    148-See .sdlc/work/428-output-checks-replace-the-user-only-guard/notes.md in its commit.
    149-
    150-Theme: docs
    151-Paths: docs/REFERENCE.md
    152-Cost: S
    153-Value: low

### Call 3

Command:
    wc -l plugins/factory/scripts/*.py scripts/sdlc.py scripts/board.py scripts/factory_records.py && ls tests | head -100 && echo $SDLC_CPUS
Exit: 0
Output:
    test_retro.py
    test_risk.py
    test_sdlc.py
    test_setup_lifecycle.py
    test_ship_ledger.py
    test_ship_marker.py
    test_ship_rounds.py
    test_skills.py
    test_spawn_git.py
    test_suite_shape.py
    test_surface.py
    test_train.py
    test_unrun.py
    test_update.py
    test_upstream.py
    test_windows.py
    test_work_folder.py
    train_driver.py
    uv_run.py
    1

### Call 4

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^def \|^@command\|^[A-Z_]* = " $F | grep -n "" | awk 'NR<=2000' | grep -E "record_step|_record_mend|cmd_verdicts|cmd_agent|cmd_gate|cmd_check|cmd_tell|cmd_move|cmd_amend|cmd_upgrade|cmd_restart|cmd_park|_slot_dir|_try_lock|_unlock|_ticket_alive|HELP_ORDER|STEPS|^.*command\(|STEP|def command|def problem|_stage_of|run_lock|HOLD_NAME|TICKET|def _lock|stage_of|change_folder|def folder|resolve_change|def find_change|open_changes"
Exit: 0
Output:
    788:10205:@command(
    791:10222:@command(
    811:10407:@command(
    816:10485:@command(
    821:10561:@command(
    834:10715:RESOLVE_STEPS = 20
    851:10869:@command(
    888:11339:@command(
    920:12001:@command(
    940:12308:@command(
    943:12331:@command(
    947:12399:@command(
    951:12459:@command(
    958:12556:@command(
    960:12580:@command(
    962:12589:@command(
    964:12604:@command(
    966:12618:@command(
    968:12654:@command(
    970:12664:@command(

### Call 5

Command:
    F=plugins/factory/scripts/factory.py; sed -n 150,330p $F
Exit: 0
Output:
    SCALED = ("code", "test", "behaviour", "ui", "ux", "docs")
    # The stages a factory step moves a change between. `shipped` stays `sdlc ship`'s alone.
    STAGES = ("plan", "design", "build", "test")
    # What each step may start from. A build left at `stage: build` by a run that stopped resumes; a
    # Tier 2 at `plan` starts with the spec-writer's draft, shown before the run's one gate.
    STARTS = {
        "spec": {(2, "plan")},
        "build": {(2, "plan"), (2, "design"), (2, "build"), (1, "plan"), (1, "build")},
    }
    # First lines the loop reads, and each required change a reviewer lists below its verdict.
    VERDICT_RE = re.compile(r"^VERDICT: (PASS|CHANGES)\s*$")
    # The land-fix builder's answer, any `FIX:` line, so two that disagree are no answer; only
    # `FIX_MADE` goes on, when the fix it was asked for already holds and it edited nothing.
    FIX_RE = re.compile(r"^FIX: (\S.*?)\s*$")
    FIX_MADE = "ALREADY MADE"
    # The approver's answer on a `checks.md` changed since the person's yes (`--task land-checks`).
    CHECKS_RE = re.compile(r"^CHECKS: (HARMLESS|ESCALATE)\s*$")
    DECISION_RE = re.compile(r"^DECISION: (READY|ESCALATE)\s*$")
    CHANGE_RE = re.compile(r"^\s*- CHANGE:\s*(.+?)\s*$")
    # A problem in code the change didn't touch: filed for later, never reworked.

### Call 6

Command:
    F=plugins/factory/scripts/factory.py; sed -n 3900,4320p $F
Exit: 0
Output:
        notes = folder / "notes.md"
        text = notes.read_text(encoding="utf-8") if notes.is_file() else ""
        added = [item for item in wanted if item not in text]
        if added:
            if not text:
                text = NOTES_HEAD
            if not text.endswith("\n"):
                text += "\n"
            text += "\n" + "".join(f"- [ ] {item}\n" for item in added)
            notes.write_text(text, encoding="utf-8", newline="\n")
        findings = write_findings(folder, rounds)
        return emit({"change": folder.name, "notes": str(notes), "added": added, "findings": findings})


    @command(
        "carry",
        "unresolved changes to notes.md as `- [ ]` items",
        arg("id"),
    )
    def cli_carry(root: Path, args) -> int:

### Call 7

Command:
    F=plugins/factory/scripts/factory.py; sed -n 7425,7600p $F; grep -n "^WAYS\b\|^WAYS =\|^PAUSES" $F
Exit: 0
Output:
        "land-checks", "land-reask",
    )  # fmt: skip
    # The step `verdicts` must name for a task to run, so no step is taken out of turn.
    TASK_STEP = {"build": "build", "fix": "fix", "review": "review", "arbitrate": "arbitrate",
                 "rework": "rework", "approve": "approve", "direct": "direct"}  # fmt: skip
    # What the builder resumes on when a task carries on its own session. Never `train-resolve`: the
    # resolver is a session of its own, with every change in the train, not one change's builder.
    RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "land-fix")
    # The mends `agent` has filed, `<role> <round>` a line: the record that holds each to once a round;
    # and its reasks (264), `<role> <round> reask` (`<role> land-<n> reask` at landing), once a round
    # too, which the mends' readers skip.
    MENDED = Path("runs") / "mended"
    REASK = "reask"
    # Each mend's and reask's cause (290), its `runs/mended` line then the causes, `,`-joined in
    # `MEND_CAUSE_NAMES` order: `builder 2 never-run,no-exit`. Written by `agent` alone, just before
    # its `runs/mended` line, and read only by the retrospective (`factory_records.py`'s copy): no
    # step of the run reads it. `mend_causes()` names each cause from the stop's problems.
    MEND_CAUSES = Path("runs") / "mend-causes"
    7499:PAUSES = ("decide", "move", "amend", "upgrade", "spec")
    7502:WAYS = {

### Call 8

Command:
    R=plugins/factory/scripts/run_state.py; sed -n 1,60p $R; grep -n "def \|\"written\"\|'written'\|written" $R | head -60
Exit: 0
Output:
    78:def uncarried_text(ident: str, why: str) -> str:
    83:def uncarried(
    117:def unreasoned(folder: Path, ledger: list[dict], decision: str | None) -> list[str]:
    132:def prechecked(root: Path, folder: Path) -> bool:
    147:def register_problems(root: Path, folder: Path) -> list[str]:
    170:def loop_state(
    211:    out.update(upgraded=upgrade, upgrading=None, written=None, moving=None, amending=None)
    238:            f"build/round-{built}.md was written after decision.md, with no gate or reviewer "
    332:    def key(role: str) -> tuple[str, int]:
    371:        out["written"] = spec.is_file() and not factory._scaffold(spec.read_text(encoding="utf-8"))
    438:def _docs_at(docs: dict | None, n: int | None) -> dict | None:
    443:def _reanswered(root: Path, folder: Path, ledger: list[dict], built: int) -> list[dict]:
    465:def _moves(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
    486:def _amends(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
    506:def park_problem(park: dict) -> str:
    514:def _park_state(
    540:def early_stop(folder: Path, rounds: list[dict], first: int) -> tuple[list[str], list[str]]:
    567:def cheap_nits(r: dict) -> list[tuple[str, str]]:
    578:def read_gate(folder: Path, n: int) -> dict | None:
    584:def _gate_state(root: Path, folder: Path, built: int) -> tuple[dict | None, str | None]:

### Call 9

Command:
    R=plugins/factory/scripts/run_state.py; sed -n 170,440p $R
Exit: 0
Output:
        # after it reviews: none when it starts a restarted or upgraded run, which starts fresh.
        # The docs round's rework, and its review, hand no nits: its builder edits the kept docs alone.
        out["handed"] = []
        rnd = out["round"]
        prev = next((r for r in rounds if r["round"] == (rnd or 0) - 1), None)
        fresh = {(restart or {}).get("round"), (upgrade or {}).get("round")}
        out["docs_round"] = out["next"] == "rework" and due
        if docs:
            fresh.add(docs["round"])
        if out["next"] == "rework" and not out["docs_round"]:
            out["handed"] = [{"role": a, "text": b} for a, b in cheap_nits(last)]
        elif out["next"] == "review" and prev and prev["complete"] and rnd not in fresh:
            kept_before = (prev["verified"] or {}).get("kept")
            out["handed"] = [{"role": a, "text": b} for a, b in cheap_nits(prev)] if kept_before else []
        return out, None


    def _docs_at(docs: dict | None, n: int | None) -> dict | None:
        """The docs round's reading (`factory.docs_round()`) when round `n` is it, else None."""
        return docs if docs and docs["built"] and docs["round"] == n else None

### Call 10

Command:
    F=plugins/factory/scripts/factory.py; sed -n 5340,5420p $F; sed -n 5895,5935p $F; grep -n "def run_lock" -A45 plugins/factory/scripts/landing.py
Exit: 0
Output:
    4200-def _train_cancel(main: Path) -> int:
    4201-    """Ask the running loop to stop after the step in flight (R7): it reads the file between
    4202-    steps, removes it and exits `cancel`, the train still under way."""
    4203-    where = factory._slot_dir(main)
    4204-    if where is None or not train_running(main):
    4205-        return factory.emit({"refusals": ["no train --run is under way: nothing to cancel"]}, 1)
    4206-    (where / TRAIN_CANCEL).write_text("cancel\n", encoding="utf-8", newline="\n")
    4207-    return factory.emit({"state": "cancelling", "after": "the step in flight"})
    4208-
    4209-
    4210-def _train_run(main: Path) -> int:
    4211-    if factory.read_train(main) is None:
    4212-        return factory.emit({"refusals": ["no train is under way: run train --begin first"]}, 1)
    4213-    with run_lock(main) as held:
    4214-        if not held:
    4215-            return factory.emit({"refusals": [RUN_UNDER_WAY]}, 1)
    4216-        return _run_loop(main)
    4217-
    4218-
    4219-def _run_env(main: Path) -> dict[str, str]:

### Call 11

Command:
    F=plugins/factory/scripts/factory.py; sed -n 6700,6960p $F
Exit: 0
Output:
    )
    def cli_gate(root: Path, args) -> int:
        return cmd_gate(root, args.id, args.land, args.build)


    # How often `park --wait` reads the record again, in seconds.
    PARK_POLL = 5


    @command(
        "park",
        "wait out a parked change's retry, or clear a park past its deadline",
        arg("id"),
        exclusive(
            arg("--wait", action="store_true", help="until its retry or deadline; writes nothing"),
            arg("--clear", action="store_true", help=f"remove an expired {PARKED.as_posix()}"),
            required=True,
        ),
    )
    def cli_park(root: Path, args) -> int:

### Call 12

Command:
    F=plugins/factory/scripts/factory.py; sed -n 6960,7010p $F; sed -n 7110,7130p $F; sed -n 7155,7175p $F; sed -n 7200,7216p $F; sed -n 7245,7270p $F; sed -n 7330,7425p $F
Exit: 0
Output:
    # What each row of `COSTS` was for (`purpose_of()`), fixed when it is written; the parts of a run's
    # spend that bought nothing (`WASTE`), which `ejected` and `dropped` join when the retrospective
    # reads what later became of the change; the steps whose second run in a round is a `rerun`; and
    # the record an ejection or a train's stop leaves in each change it put back, a JSON object a line.
    # `sdlc`'s `factory_records.py` keeps copies, pinned by a test.
    PURPOSES = ("spec", "build", "rework", "gate-fix", "mend", "rerun", "land")
    WASTE = ("rework", "gate-fix", "mend", "rerun", "ejected", "dropped")
    RERUNNABLE = (
        "build", "rework", "review", "arbitrate", "approve", "mend", "land-review", "land-arbitrate",
        "land-mend",
    )  # fmt: skip
    EJECTIONS = Path("runs") / "ejections.jsonl"
    # A train change's place in its train and every gate it took part in (`landing.train_record()`),
    # each `GATE: <prefix> <verdict> <commit> <file>`; and the acceptance checks a landing ran
    # (`cmd_accept()`), in the gate file's shape. `sdlc`'s `factory_records.py` keeps copies, pinned.
    LAND_TRAIN = Path("runs") / "land-train.md"
    TRAIN_GATE_RE = re.compile(r"^GATE: (\d+) (PASS|FAIL) ([0-9a-f]+) (\S+)\s*$")
    LAND_ACCEPT = Path("build") / "land-accept.md"
    # A stopped run's record, written and removed only by `verdicts --record`, read by the board and
    # `sdlc.py status` (each with its own copies of these, pinned by tests), never by the loop.

### Call 13

Command:
    F=plugins/factory/scripts/factory.py; sed -n 9532,9600p $F; sed -n 9830,9960p $F; grep -n "precheck" $F | grep -n "command\|cli_\|def " ; grep -n "def cmd_precheck" -A40 plugins/factory/scripts/landing.py | head -60
Exit: 0
Output:
    1779-        why = f"{folder.name} has no decision the script reads yet"
    1780-    elif not (folder / "checks.md").is_file():
    1781-        why = f"{folder.name} has no checks.md: nothing to run"
    1782-    else:
    1783-        why = factory._unvouched_refusal(root, folder, path)
    1784-    if why:
    1785-        return factory.emit({**out, "refusals": [why]}, 1)
    1786-    checks, unread = _checks_now(folder, root)
    1787-    held = unread
    1788-    for check in checks if not held else []:
    1789-        if off := read_only_command(check["command"], root):
    1790-            held = f"{check['name']}: `{check['command']}` isn't read-only: {off}"
    1791-            break
    1792-    build = factory.accept_build(root, folder)
    1793-    if held:
    1794-        held = factory._placeholders(" ".join(held.split()), root)
    1795-        lines = [f"- held: {held}\n"]
    1796-        attempt, why = factory._write_accept(
    1797-            root, folder, "HELD", f"Held: {held}", build, lines, factory.PRECHECK_BY
    1798-        )

### Call 14

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^def main" -A60 $F | head -90; sed -n 1,80p tests/factory_helpers.py
Exit: 0
Output:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
        )
        return out.stdout.strip()


    def git_calls(monkeypatch, children: bool = False) -> list[tuple[str, ...]]:
        """Every git subprocess started from now on, in this process, as its argv after `git` (the
        `-C` root first, as the factory passes it): `subprocess.run` wrapped where `factory.py` and
        `landing.py` reach it, each call still run. A test slices the list to count one stretch.
        A call made inside an in-process `sdlc.py` call or loop step (`in_process.inside()`) is left
        out, as the child process it stands in for was never seen (349 R8); with `children`, it is
        counted too, every git process the stretch starts (385 R11)."""
        calls: list[tuple[str, ...]] = []
        real = subprocess.run

        def run(argv, *args, **kwargs):
            mine = children or not in_process.inside()
            if mine and isinstance(argv, (list, tuple)) and argv and argv[0] == "git":
                calls.append(tuple(str(a) for a in argv[1:]))

### Call 15

Command:
    sed -n 1,60p tests/in_process.py; grep -n "^def " tests/factory_helpers.py tests/in_process.py
Exit: 0
Output:
    tests/factory_helpers.py:295:def _fixed(root: Path, n: int = 1) -> None:
    tests/factory_helpers.py:305:def _step(root: Path) -> Path:
    tests/factory_helpers.py:309:def _fields(root: Path) -> dict:
    tests/factory_helpers.py:323:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    tests/factory_helpers.py:333:def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    tests/factory_helpers.py:343:def _commit_on_main(root: Path, name: str, text: str) -> None:
    tests/factory_helpers.py:349:def _files(folder: Path) -> dict[str, bytes]:
    tests/factory_helpers.py:372:def _tier1_run(
    tests/factory_helpers.py:387:def _upgraded(root: Path, folder: Path, n: int = 2) -> None:
    tests/factory_helpers.py:444:def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:
    tests/in_process.py:78:def inside() -> bool:
    tests/in_process.py:83:def _script_argv(args) -> bool:
    tests/in_process.py:107:def _bound(factory, sdlc, name: str):
    tests/in_process.py:114:def _as_a_child(factory, sdlc, argv: list[str], cwd: Path, env: dict[str, str], step: bool):
    tests/in_process.py:163:def _exit(main) -> int:
    tests/in_process.py:178:def _json(text: str) -> dict | None:
    tests/in_process.py:186:def sdlc_stand_in(factory, sdlc):
    tests/in_process.py:219:def _step(factory, sdlc, main: Path, argv: list[str], cwd: Path) -> tuple[int, str, str]:
    tests/in_process.py:227:def step_stand_ins(factory, sdlc):
    tests/in_process.py:246:def in_process(monkeypatch, factory, sdlc) -> None:

### Call 16

Command:
    F=plugins/factory/scripts/factory.py; grep -n "def build_hash" -A40 $F; grep -n "^RECORDS\b\|^RECORDS =\|RECORD_PATHS\|_record_paths\|def _excluded\|UNHASHED\|NOT_BUILT" $F | head
Exit: 0
Output:
    4599-
    4600-def land_checks_path(folder: Path, n: int) -> Path:
    4601-    """The approver's judgement of a `checks.md` changed since the person's yes, landing round
    4602-    `n` (`agent --task land-checks`): never under `reviews/land-<n>/`, read there as a review."""
    4603-    return folder / "build" / f"land-{n}.checks.md"
    4604-
    4605-
    4606-def read_gate_file(path: Path) -> dict | None:
    4607-    """A gate file's attempts, oldest first, or None when there is none: each its verdict, build,
    4608-    exit, the command it ran (None before the `Command:` line), its `scope` (`round` for a round
    4609-    check's attempt, else `full`) and its output's tail, unindented ([] for none)."""
    4610-    if not path.is_file():
    4611-        return None
    4612-    attempts: list[dict] = []
    4613-    in_tail = False
    4614-    for line in path.read_text(encoding="utf-8").splitlines():
    4615-        # The gate's output is indented, so a line of it never reads as a record's.
    4616-        if line.startswith("## Attempt "):
    4617-            attempts.append({"verdict": None, "build": None, "exit": None, "command": None,
    4618-                             "scope": "full", "tail": []})  # fmt: skip

### Call 17

Command:
    F=plugins/factory/scripts/factory.py; grep -n "def accept_build" -A30 $F; grep -n "def _landing_hashes" -A25 $F; grep -n "def snapshot\b\|def _snapshot\|def write_snapshot\|SKIP_IN_SNAPSHOT\|def snapshot_" $F
Exit: 0
Output:
    4539-    return {p: digest for p, digest in hashes.items() if p not in never}
    4540-
    4541-
    4542-@memo_call
    4543-def cmd_snapshot(root: Path, ident: str, n: int) -> int:
    4544-    """Write `build/round-<N>.files`: a hash of every path the change touches as round `n`'s build
    4545-    left it, so the next round's reviewers read what the rework changed, but a path that can never
    4546-    land (`landing._unlanded()`, 415), a gate's output the base ignores. A file in the change's
    4547-    folder, never a commit, a stash or anything under `.git/`."""
    4548-    folder, refusal = find_change(root, ident)
    4549-    if refusal:
    4550-        return emit({"refusals": [refusal]}, 1)
    4551-    if n < 1:
    4552-        return emit({"refusals": ["a round is 1 or more"]}, 1)
    4553-    base = _base(root)
    4554-    if base is None:
    4555-        return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
    4556-    lines = [f"{digest}  {p}\n" for p, digest in _landing_hashes(root, base).items()]
    4557-    path = snapshot_path(folder, n)
    1617:def snapshot_path(folder: Path, n: int) -> Path:

### Call 18

Command:
    F=plugins/factory/scripts/factory.py; grep -n "def _tree_hashes" -A30 $F
Exit: 0
Output:
    4532-def _landing_hashes(root: Path, base: str) -> dict[str, str]:
    4533-    """`_tree_hashes()` less every path that can never land (`landing._unlanded()`, 415), a
    4534-    gate's output the base ignores: the one rule a round's snapshot, the gate's before/after
    4535-    compare and `accept_build()`'s digest share, so ignored output never moves any of them (422).
    4536-    Nothing is deleted: such a path is only not counted."""
    4537-    hashes = _tree_hashes(root, base)
    4538-    never = landing._unlanded(root, base, list(hashes))
    4539-    return {p: digest for p, digest in hashes.items() if p not in never}
    4540-
    4541-
    4542-@memo_call
    4543-def cmd_snapshot(root: Path, ident: str, n: int) -> int:
    4544-    """Write `build/round-<N>.files`: a hash of every path the change touches as round `n`'s build
    4545-    left it, so the next round's reviewers read what the rework changed, but a path that can never
    4546-    land (`landing._unlanded()`, 415), a gate's output the base ignores. A file in the change's
    4547-    folder, never a commit, a stash or anything under `.git/`."""
    4548-    folder, refusal = find_change(root, ident)
    4549-    if refusal:
    4550-        return emit({"refusals": [refusal]}, 1)
    4551-    if n < 1:

### Call 19

Command:
    F=plugins/factory/scripts/factory.py; grep -n "def _changed_paths" -A30 $F
Exit: 0
Output:
    1537-    fast = _base_command(root, base, "round_check")
    1538-    if fast is None:
    1539-        return check, "full", None, None
    1540-    fork, paths = _changed_with_fork(root, base)
    1541-    joined = "\n".join(paths)
    1542-    if fork is None:
    1543-        why = "no merge base with the base branch"
    1544-    elif any("\n" in p for p in paths):
    1545-        why = "a changed path holds a newline"
    1546-    elif len(joined.encode("utf-8")) > CHANGED_MAX:
    1547-        why = f"the changed paths are longer than {CHANGED_MAX} bytes"
    1548-    else:
    1549-        return fast, "round", None, dict(zip(ROUND_ENV, (joined, fork), strict=True))
    1550-    return check, "full", f"ran [commands] check: {why}", None
    1551-
    1552-
    1553-def risk_paths(paths: list[str], patterns: list[str]) -> list[str]:
    1554-    """The `paths` any of `patterns` names, in order: an entry ending in `/` names every path under
    1555-    it, any other is an fnmatch glob over the repo-relative path, its `*` crossing `/`. Copied
    1556-    from `sdlc.py`, and pinned to it by a test."""

### Call 20

Command:
    F=plugins/factory/scripts/factory.py; grep -n "def _changed_with_fork" -A40 $F | head -60
Exit: 0
Output:
    1535-    which rule sent it back when a path holds a newline, the list is over `CHANGED_MAX` bytes or
    1536-    there is no merge base."""
    1537-    fast = _base_command(root, base, "round_check")
    1538-    if fast is None:
    1539-        return check, "full", None, None
    1540-    fork, paths = _changed_with_fork(root, base)
    1541-    joined = "\n".join(paths)
    1542-    if fork is None:
    1543-        why = "no merge base with the base branch"
    1544-    elif any("\n" in p for p in paths):
    1545-        why = "a changed path holds a newline"
    1546-    elif len(joined.encode("utf-8")) > CHANGED_MAX:
    1547-        why = f"the changed paths are longer than {CHANGED_MAX} bytes"
    1548-    else:
    1549-        return fast, "round", None, dict(zip(ROUND_ENV, (joined, fork), strict=True))
    1550-    return check, "full", f"ran [commands] check: {why}", None
    1551-
    1552-
    1553-def risk_paths(paths: list[str], patterns: list[str]) -> list[str]:
    1554-    """The `paths` any of `patterns` names, in order: an entry ending in `/` names every path under

### Call 21

Command:
    S=scripts/sdlc.py; grep -n "def needs_of\|def column\|def cmd_status\|def _loop_reading\|def train_run_held\|def _ticket_alive\|def _lock_held\|def machine_use\|AUTOPILOT_RUN_LOCK\|def _status_reading\|def status_reading\|def _reading\|QUIET_HOURS\|def last_touched\|def _held\b\|def lock_held" $S
Exit: 0
Output:
    4055:def _ticket_alive(lock: Path) -> bool:
    4073:def train_run_held(home: Path) -> bool:
    4082:def _loop_reading(home: Path):
    4172:def machine_use(home: Path, trunk: str | None = None) -> dict:
    6312:QUIET_HOURS = 24
    6315:def last_touched(root: Path, rec: dict, trunk: str | None) -> float | None:
    7137:def needs_of(rec: dict) -> list[str]:
    7274:def column(entry: dict) -> str:
    13013:        rec["quiet"] = touched is None or now - touched > QUIET_HOURS * 3600

### Call 22

Command:
    S=scripts/sdlc.py; sed -n 4030,4175p $S
Exit: 0
Output:
        in order, its `change`, effective `level`, `dependents`, `waited` seconds, and the `kind` of
        step and the `weight` it waits to take, and its `cause` (359 R6): `slots`, `memory`, or
        `unknown` for a ticket that names none. Read-only: each ticket lock is opened read-only and
        none is created or removed. Empty outside git."""
        common = git_common_dir(home)
        if not common:
            return []
        now = time.time()
        return [
            {"change": t["change"], "level": t["effective"], "dependents": t["dependents"],
             "waited": max(0, int(now - t["since"])), "kind": t["kind"], "weight": t["weight"],
             "cause": t["cause"] or "unknown"}
            for t in _queue_at(common)
        ]  # fmt: skip


    def machine_use(home: Path, trunk: str | None = None) -> dict:
        """The machine's pool as the board's band shows it (359 R7): `slots`, the pool's size from the
        base branch's `[machine]` (`_machine_at()`); `used`, the slots the live holds take, and
        `by_kind`, those slots by kind of step, and `by_admission`, by how each was admitted (`fit`

### Call 23

Command:
    S=scripts/sdlc.py; sed -n 7137,7320p $S
Exit: 0
Output:
    def seen_stage(entry: dict, folder: Path, home: Path, trunk: str | None) -> str | None:
        """How far a change built by hand has got, past what its `stage:` says: nothing moves that line
        between `plan` (or a Tier 2's `design`) and `shipped`, so the board and `status` read it.
        `ready` once ship's review has written `findings.md`, or once a gate run by hand passed on the
        build as it stands (`sdlc.py gate`'s record, current), and never while that record is current
        and red; `build` once the change touches a path outside the change folders and the plugin's
        own state, in its branch's commits or, in a worktree of its own, its uncommitted edits. None
        when neither says more, and always for a factory run, whose stage line the factory moves
        itself."""
        stage = entry["stage"]
        # A Tier 2 at `plan` has no spec yet: what it touches isn't its build.
        moving = ("plan", "design", "build") if entry["tier"] == 1 else ("design", "build")
        if entry["mode"] != "manual" or stage not in moving:
            return None
        gate = entry.get("gate") or {}
        red = gate.get("current") and gate.get("verdict") == "FAIL"
        green = gate.get("current") and gate.get("verdict") == "PASS"
        if not red and ((folder / "findings.md").is_file() or green):
            return "ready"
        if stage == "build":

### Call 24

Command:
    S=scripts/sdlc.py; sed -n 12930,13146p $S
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

### Call 25

Command:
    sed -n 1,80p scripts/factory_records.py; grep -n "^def \|^[A-Z_]* = " scripts/factory_records.py | head -150
Exit: 0
Output:
    784:def _unrun(folder: Path, ledger: Path | None, problems: list[str]) -> dict[str, str]:
    806:def card_reading(folder: Path, problems: list[str], ledger: Path | None = None) -> dict:
    881:def accept_verdict(folder: Path) -> str | None:
    891:def reviewed(folder: Path, n: int) -> int:
    903:def read_step(text: str) -> dict | None:
    927:def read_land_step(text: str) -> dict | None:
    951:def read_land_times(text: str) -> list[dict]:
    972:def cost(folder: Path) -> dict | None:
    1017:def run_counts(show, listing) -> dict | None:
    1077:def autonomy_counts(show, listing) -> dict | None:
    1165:def _autopilot_calls(notes: str, by_id: dict) -> dict:
    1186:def reconsider_section(text: str) -> str | None:
    1197:def reconsider_look(text: str) -> str | None:
    1210:def spec_counts(show, listing) -> dict | None:
    1276:def resolved_files(text: str) -> list[str]:
    1283:def pipeline_counts(show, listing) -> dict | None:
    1342:def session_roles(show, listing) -> dict[str, str]:
    1359:def session_models(show) -> dict[str, str]:
    1375:def gate_kind(name: str) -> str | None:
    1383:def gate_seconds(text: str) -> list[float]:

### Call 26

Command:
    grep -n "def test_every_shared_name_is_the_factorys" -A40 tests/test_modules.py; grep -n "AUTOPILOT_RUN_LOCK\|HOLD_NAME\|def train_run_held" scripts/factory_records.py scripts/sdlc.py | head
Exit: 0
Output:
    1781-            "ATTEMPTS_RE", "NOTE_RE", "CONTROL_RE"}  # fmt: skip
    1782-    assert park <= shared, f"no longer pinned: {sorted(park - shared)}"
    1783-
    1784-
    1785-def test_the_hold_records_names_stay_pinned() -> None:
    1786-    """338 R4: the hold record's names stay among those `test_every_shared_name_is_the_factorys`
    1787-    compares, so none of `factory_records.py`'s copies drops out of its pin."""
    1788-    records = _load("factory_records_hold_pins", RECORDS_PY)
    1789-    factory = _load("factory_hold_pins_theirs", FACTORY_PY)
    1790-    shared = {
    scripts/factory_records.py:2063:# content in `HOLD_NAME`, its liveness in `HOLD_LOCK`, which `sdlc.py`'s `machine_use()` tries as
    scripts/factory_records.py:2068:HOLD_NAME = "sdlc-factory-gate-hold-{}.json"
    scripts/factory_records.py:2274:# run lock there (`AUTOPILOT_RUN_LOCK`) and sums the run's costs from its report folder
    scripts/factory_records.py:2277:AUTOPILOT_RUN_LOCK = "sdlc-factory-autopilot-run.lock"
    scripts/sdlc.py:4073:def train_run_held(home: Path) -> bool:
    scripts/sdlc.py:4191:    head, tail = records.HOLD_NAME.split("{}")
    scripts/sdlc.py:4280:    its content (`HOLD_NAME`) written. Its token and the lock's descriptor, or `(None, None)`,
    scripts/sdlc.py:4293:        _replace_json(common, common / records.HOLD_NAME.format(token), hold)
    scripts/sdlc.py:4295:        _drop_pair(common / records.HOLD_NAME.format(token), lock, fd)
    scripts/sdlc.py:4404:                _drop_pair(where / records.HOLD_NAME.format(hold_token),

### Call 27

Command:
    grep -n "AUTOPILOT_RUN_LOCK\|AUTOPILOT_STATE" scripts/*.py plugins/factory/scripts/factory.py | head; grep -n "def autopilot_band" -A40 scripts/board.py | head -60
Exit: 0
Output:
    306-            return None
    307-        summary = records.REPORTS / "autopilot" / state["id"] / "summary.md"
    308-        return {"running": False, "ended": {"at": end["at"], "reason": end.get("reason")},
    309-                "summary": summary.as_posix()}  # fmt: skip
    310-    return {"running": False, "interrupted": True}
    311-
    312-
    313-def _autopilot_running(home: Path, state: dict, now: float) -> dict:
    314-    """A live run's figures: its time against `bounds.hours`, its cost against `bounds.usd` (the
    315-    run's own sessions and each change it opened, as `run_usd()` sums them), its two budgets,
    316-    the wave under way, what it opened, built, landed and parked, and the calls it made."""
    317-    records = sdlc.factory_records
    318-    bounds, changes = state["bounds"], state["changes"]
    319-    used = max(0.0, (now - _since(state["started"])) / 3600)
    320-    limit = bounds.get("hours") if isinstance(bounds.get("hours"), int | float) else None
    321-    folders = [home / records.REPORTS / "autopilot" / state["id"]]
    322-    for mine in changes.values():
    323-        tree = Path(mine["worktree"])
    324-        folders.append(tree / sdlc.work_rel(tree) / mine["name"])
    325-    usd = sum((records.cost(f) or {"usd": 0.0})["usd"] for f in folders if f.is_dir())

### Call 28

Command:
    grep -n "column(\|needs_of(\|_loop_reading\|loop_idle\|def _lock_held\|def _card\|def state\b\|def _state\|def card" scripts/board.py | head -30; ls scripts/ ; grep -rn "COLUMNS" scripts/*.html scripts/board* 2>/dev/null | head
Exit: 0
Output:
    965:    # A problem is the card's column at any stage (`column()`), so it is the next step too.
    990:    if landing.get("kind") == "land" and entry.get("loop_idle"):
    board.html
    board.py
    ci_reading.py
    closing.py
    factory_records.py
    indicators.py
    metrics.py
    retro.py
    sdlc.py
    trackers
    updates.py
    upstream.py
    scripts/board.html:247:const COLUMNS = [
    scripts/board.html:263:    ? [...COLUMNS.filter((c) => c.key === "needs-you"), ...COLUMNS.filter((c) => c.key !== "needs-you")]
    scripts/board.html:264:    : COLUMNS;
    scripts/board.html:247:const COLUMNS = [
    scripts/board.html:263:    ? [...COLUMNS.filter((c) => c.key === "needs-you"), ...COLUMNS.filter((c) => c.key !== "needs-you")]
    scripts/board.html:264:    : COLUMNS;

### Call 29

Command:
    sed -n 146,260p scripts/board.py; sed -n 440,560p scripts/board.py
Exit: 0
Output:
        entry["next"] = next_action(entry)
        entry["column"] = sdlc.column(entry)
        return entry


    def _plan_named(text: str) -> list[str]:
        """The paths `plan.md`'s `## Files to change` names: each list item's first backtick-quoted
        span, else its first word, less a trailing `:`, `,` or ` (new)`; only one holding a `/` or a
        `.` and no `<`, so a prompt, a line of prose or an item's wrapped line names nothing."""
        named = []
        for line in sdlc._section(sdlc._body_of(text), "Files to change").splitlines():
            item = re.match(r"^(?:[-*+]|\d+[.)])\s+", line)
            if not item:
                continue
            line = line[item.end() :].strip()
            quoted = re.search(r"`([^`]+)`", line)
            token = <redacted> if quoted else (line.split() or [""])[0]
            token = <redacted>
            token = <redacted> (new)").rstrip(":,").strip()
            if token and ("/" in token or "." in token) and "<" not in token:

### Call 30

Command:
    grep -n "opened_by" scripts/sdlc.py | head; sed -n 240,280p scripts/board.html; grep -n "loop_idle\|next_action" scripts/board.html | head; grep -n "def next_action" -A80 scripts/board.py | head -100
Exit: 0
Output:
    980-    # close or ship, until it stops, when the person takes it on.
    981-    # A change already shipped, as a landing that stopped at its close is, is closed by hand, not
    982-    # shipped again.
    983-    if landing.get("kind") == "land" and landing.get("stopped"):
    984-        ident = entry["id"]
    985-        hand = f"/sdlc:close {ident}" if stage in CLOSED else f"/sdlc:ship {ident}"
    986-        return (
    987-            f"the landing stopped at {landing.get('after') or 'a step'}: fix what it names, then "
    988-            f"/sdlc-factory:land {ident}, or {hand} by hand"
    989-        )
    990-    if landing.get("kind") == "land" and entry.get("loop_idle"):
    991-        # A train landing no loop runs (401): the person reruns it, from the step it took last.
    992-        return (
    993-            f"the landing loop isn't running: /sdlc-factory:land {entry['id']} takes it from its "
    994-            "last step"
    995-        )
    996-    if landing.get("kind") == "land" and landing.get("wait"):
    997-        # A change in a train waiting its turn: what it waits on, never the step it last finished.
    998-        return (
    999-            f"{landing['wait']}: wait for it, or /sdlc-factory:land {entry['id']} if its session "

### Call 31

Command:
    grep -n "COLUMNS\|BY_STAGE\|\"needs-you\", \"landing\"\|column_keys\|STATUS_ORDER\|states\[" tests/*.py scripts/sdlc.py | head -30
Exit: 0
Output:
    tests/test_board.py:1371:    assert re.search(r":\s*COLUMNS;", body), "stage order otherwise"
    tests/test_board.py:1373:    assert "columnOrder().map(" in script and "COLUMNS.map(" not in script
    tests/test_board.py:3399:    assert not re.search(r"^BY_STAGE\b", source, re.M)
    tests/test_board.py:3401:    for name in ("column", "seen_stage", "touched_paths", "rebasing_branches", "BY_STAGE"):
    tests/test_modules.py:1432:    "needs_of", "column", "seen_stage", "answered", "decide_step", "touched_paths", "BY_STAGE",
    scripts/sdlc.py:7269:# factory (`board.html`'s `COLUMNS`, keyed as these): a stage's own column by its `stage:` line, or
    scripts/sdlc.py:7271:BY_STAGE = {"plan": "planned", "design": "designing", "build": "building", "ready": "ready"}
    scripts/sdlc.py:7298:    return BY_STAGE.get(entry.get("seen") or stage or "", "needs-you")
    scripts/sdlc.py:9508:    every = sorted((e for e in ideas if states[e["title"]] == "ready"), key=lambda e: e["date"])
    scripts/sdlc.py:9616:    pending = [e for e in ideas if states[e["title"]] == "waiting"]
    scripts/sdlc.py:9639:    waiting = {e["title"]: e["after"] for e in ideas if states[e["title"]] == "waiting"}
    scripts/sdlc.py:9644:        1 for e in ideas if states[e["title"]] in ("ready", "waiting") and not entry_theme(e)
    scripts/sdlc.py:9651:        if states[e["title"]] == "building"
    scripts/sdlc.py:9678:            "state": states[e["title"]],
    scripts/sdlc.py:12791:        recs, closing = states[key]
    scripts/sdlc.py:12942:    recs, closing = states["needs-you"]

### Call 32

Command:
    sed -n 12700,12830p scripts/sdlc.py
Exit: 0
Output:
        # `claude`'s rule matching (425): left out while nothing holds any and the note is unset,
        # which is most of the time.
        if (m := a.get("machine")) and (m["used"] or m.get("rules")):
            kinds = ", ".join(f"{k} {n}" for k, n in m["by_kind"].items())
            by = m["by_admission"]
            print(
                f"\n■ Machine: {m['used']} of {m['slots']} slots in use ({kinds}); "
                f"slots by measured fit {by['fit']}, by fixed weight {by['weight']}"
                if m["used"]
                else "\n■ Machine"
            )
            if m.get("rules"):
                print(f"    ⚠  {m['rules']}")

        # Left out where releasing isn't set up and nothing has landed: most repos, most of the time.
        rel = a.get("release")
        shims = rel.get("deprecations", {}) if rel else {}
        if rel and (rel["changes"] or not rel["configure"] or any(shims.values())):
            print(f"\n■ Unreleased: {len(rel['changes'])}")
            if rel["configure"]:

### Call 33

Command:
    grep -n "^STATUS_STATES" -A10 scripts/sdlc.py; grep -rn "STATUS_STATES" tests/*.py | head
Exit: 0
Output:
    12692:STATUS_STATES = (
    12693-    ("planned", "Planned"), ("designing", "Designing"), ("building", "Building"),
    12694-    ("ready", "Ready"), ("landing", "Landing"),
    12695-)  # fmt: skip
    12696-STATUS_TILDE = "    ~ = scaffolded from the template, not written yet"
    12697-
    12698-
    12699-def _by_state(a: dict) -> dict[str, tuple[list[dict], list[dict]]]:
    12700-    """Each state's open changes and its changes waiting on close, by each record's `column`, in
    12701-    `analyze()`'s order. A record read without one (a caller printing `analyze()` alone) sits
    12702-    where `column()` places it with nothing more to read than its stage and its errors."""

### Call 34

Command:
    grep -n "def _fake_claude\|def fake_claude\|claude_stub\|def _claude_stub\|FAKE_CLAUDE\|def _stand_in" tests/*.py | head; grep -n "def test_\w*" tests/test_factory_agent.py | head -20
Exit: 0
Output:
    47:def test_a_change_is_found_in_its_worktree_from_the_main_checkout(tmp_path, capsys) -> None:
    56:def test_the_worktree_lister_is_sdlc_s_own(tmp_path) -> None:
    61:def test_a_tier_two_at_plan_starts_with_a_spec_draft_and_shows_its_models(tmp_path, capsys):
    79:def test_each_role_runs_on_its_model(role, tier, level, model) -> None:
    90:def test_the_resolver_has_a_model_of_its_own(tmp_path, capsys) -> None:
    115:def test_the_agents_mode_is_the_base_branchs(tmp_path) -> None:
    131:def test_models_are_the_base_branch_s_even_for_an_older_worktree(tmp_path, capsys, claude) -> None:
    165:def test_gate_jobs_is_read_from_the_base_branch_and_checked(tmp_path, capsys, bad) -> None:
    196:def test_each_agent_run_records_its_figures_and_a_resume_is_not_counted_twice(
    231:def test_a_run_reporting_no_cost_or_failing_still_counts(tmp_path, capsys, claude, monkeypatch):
    273:def test_claude_returns_every_reply_in_order(tmp_path, monkeypatch) -> None:
    295:def test_a_recorded_stream_with_two_replies_reads_both(tmp_path, monkeypatch) -> None:
    311:def test_a_stream_without_a_result_or_with_an_error_fails(tmp_path, monkeypatch) -> None:
    337:def test_figures_sum_a_session_s_turns_and_take_its_last_cost() -> None:
    352:def test_a_second_reply_never_replaces_the_verdict(tmp_path, capsys, claude, monkeypatch):
    392:def test_holds_picks_each_role_s_answer() -> None:
    407:def test_no_reviewer_runs_the_gate_or_waits_in_the_background() -> None:
    430:def test_opening_reads_the_answer_line(case) -> None:
    440:def test_a_verdict_after_prose_is_read(tmp_path, capsys) -> None:
    468:def test_a_cost_line_written_mid_rebase_goes_into_the_resolved_commit(tmp_path, capsys) -> None:

### Call 35

Command:
    sed -n 410,490p tests/conftest.py; sed -n 85,120p tests/factory_helpers.py; sed -n 205,300p tests/factory_helpers.py
Exit: 0
Output:
        """Commit `[commands] check` on `main`, the base branch, and go back to the change's branch,
        whose own checkout then has no config of its own."""
        _git(root, "checkout", "-q", "main")
        (root / ".sdlc").mkdir(exist_ok=True)
        text = f"[commands]\ncheck = {json.dumps(command)}\n{extra}"
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
        _git(root, "add", ".sdlc/config.toml")
        _git(root, "commit", "-q", "-m", "gate")
        _git(root, "checkout", "-q", NAME)


    def _gate(root, capsys) -> tuple[int, dict]:
        return _run(capsys, factory.cmd_gate, root, "008")


    def _fixed(root: Path, n: int = 1) -> None:
        """What a fix does to the round's report: added to, so `build_hash()`, over the report and the
        snapshot together, reads the build as a new one."""
        report = root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md"
        report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")

### Call 36

Command:
    grep -n "def cmd_ready" -A50 plugins/factory/scripts/parking.py | head -70
Exit: 0
Output:
    343-        decision, _ = factory.read_decision(folder)
    344-        # `shipped` with its worktree still open: a landing stopped after its commit, to finish.
    345-        if meta.get("stage") not in ("test", "shipped") or decision is None:
    346-            continue
    347-        ready.append({
    348-            "change": branch, "worktree": str(path), "decision": decision,
    349-            "depends_on": re.findall(r"\d{3,}", meta.get("depends_on", "")),
    350-            "cost": factory.run_cost(folder),
    351-            "paths": set(factory._changed_paths(path, base)) if base else set(),
    352-        })  # fmt: skip
    353-    for r in ready:
    354-        r["overlaps"] = sorted(o["change"] for o in ready if o is not r and r["paths"] & o["paths"])
    355-    order, left = [], sorted(ready, key=lambda r: r["change"])
    356-    while left:
    357-        names = [o["change"] for o in left]
    358-        free = [r for r in left if not _waits(r, names)]
    359-        pick = free[0] if free else left[0]  # a cycle: by id, and the overlaps say why
    360-        order.append(pick)
    361-        left.remove(pick)
    362-    return order

### Call 37

Command:
    wc -l plugins/factory/skills/build/*.md plugins/factory/skills/land/*.md; sed -n 1,40p plugins/factory/skills/build/SKILL.md; grep -n "summar\|what's next\|Step 0\|^## \|^### " plugins/factory/skills/build/SKILL.md | head -60
Exit: 0
Output:
    disable-model-invocation: true
    ---

    # Factory build — the supervisor runs a change's agents

    Stages 2 to 4 of the change loop, handed to the factory's agents: the spec-writer drafts a Tier 2's
    spec, the builder plans and implements, the script runs the repo's gate on each build before any
    reviewer sees it, specialist reviewers check the work in rounds, an arbiter
    85:## Step 0 — The change and the run (mechanical, no confirmation needed)
    235:## Step 1 — Show it
    238:the run, open with the change's own words, quoted from its `intent.md`, never summarised or
    308:## A seed — opened and built behind the one question
    421:## Step 2 — WAIT for explicit approval
    498:## Step 3 — Run it
    540:`hold <NNN> --wait` again, the same way, with no Step 0, no `fresh` and no question. Otherwise
    541:run Step 0 again for this change: its `released` says whether the run starts with no question,
    642:2. **Ask the script what's next**, after every step from here on: gather the decisions raised so
    916:### Words for a running change
    939:## Step 4 — Report it ready to land
    975:## Out of scope

### Call 38

Command:
    sed -n 498,560p plugins/factory/skills/build/SKILL.md; sed -n 636,680p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
       ```bash
       uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to <D>
       ```

       It ticks the finding with their words, and refuses any line that isn't an open finding. Show
       the person the `words` it reports it wrote, exactly. A
       finding still open at `stage: test` is asked by `/sdlc-factory:decide`.

       - **`build`**: no builder report exists yet (a run that stopped before the first), or a
         restart's or an upgrade's round has none: go back to step 1. At an upgrade's round the
         builder is resumed, told the decision, its answer and the approved spec, rewrites `plan.md`
         against it first, and reports to `build/round-<P>.md`, gated and reviewed like any round,
         the round limit counted from `P`. At a restart's round the builder is a fresh
         session, told `decision-<n>.md` and its `## Reconsider the approach` section (and the
         person's words, with `--words`), and its report is `build/round-<R>.md`, gated and reviewed
         like any round.
       - **`gate`**: the round's build hasn't been gated as it stands. The script runs the base
         branch's check on it, adding the attempt to `.sdlc/work/NNN-slug/build/round-<round>.gate.md`;
         start no reviewer until `verdicts` says `review`.

### Call 39

Command:
    sed -n 1,40p plugins/factory/skills/land/SKILL.md | grep -n "Bash\|allowed"; grep -n "loop_idle\|isn't running\|not running\|^## " plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    5:allowed-tools:
    10:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
    11:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sdlc-path *)'
    12:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check *)'
    13:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'
    45:## Step 0 — The batch (mechanical, no confirmation needed)
    87:## Step 1 — Show it
    148:## Step 2 — WAIT for explicit approval
    185:## Step 3 — The train, unattended
    393:## Step 4 — Report and stop
    413:## Out of scope

### Call 40

Command:
    sed -n 1,90p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    the cases that `failed`, each with its failing `graders`, those that hit the `environment`, why
    they were `skipped`, whether a host's run was `inconclusive`, and the `run`), `undone` (each unticked `notes.md` item, with the `seed` title, the
    `dropped` reason or, for a `pre-existing:` item, the `bug` its approver proposed, with its
    `shown` line), `assumed` (each assumed decision, by `id`), `recover` (the `How to recover:`
    lines its commit will carry) and `nits` (each agent nit `carry` recorded to file, at most five a
    change, with its `title`, `text`, `theme`, `paths`, `cost`, `value`, `pass`, `role`, `round` and
    `shown` line), each empty when it has none, and `probe`, its host probe's signal, there only
    when it has one; `excluded`, the changes only
    `/sdlc:ship` can land, and why (an irreversible path with no `- RECOVER:` line in `decision.md`,
    or a bug proposed on a severity that isn't the process doc's, with no paths, or on an item that
    isn't `pre-existing:`); `over_limit`, those past `batch`; `question`, the batch's question, worded
    by the script; `shown`, what that question calls `as shown`, rendered by the script for the dialog
    (each change by its title, then its acceptance checks, `Person's steps`, cases, undone notes with their dispositions, assumed
    decisions, `How to recover:` lines and agents' nits to file); and `clear`, true when no change in the batch has a
    signal.

    ## Step 1 — Show it

    Show the batch in its order. Open each change with what it is, its `intent` quoted as the script
    gives it, never summarised: its name and `title`, then its Problem and its Outcome. Then its

### Call 41

Command:
    grep -n "ready\b\|\`ready\`" docs/FEATURES.md | head; grep -n "Needs you\|loop_idle\|status --json\|Building" docs/REFERENCE.md | head -20; grep -n "^#\|\`ready\`\|step.md" plugins/factory/README.md | head -60
Exit: 0
Output:
    975:# gate_jobs = 1                            # deprecated: the most gates on their fixed weight at
    986:# slots = 10                               # the pool every heavy step takes its weight from:
    992:# exit = 75                                # the check's exit code meaning busy: unset, nothing
    1002:# redact = ['(?i)\bwidget-\d+\b']          # each match written as <redacted> in a record's
    1009:# code = "haiku"
    1017:# probe = "sh scripts/can-land.sh {checkout} {base}"  # your check of each change before the
    1022:# enabled = true                           # off until set: autopilot refuses to begin
    1027:# guards = [".sdlc/SDLC.md"]               # paths it never lands a change touching; unset, the
    1051:# serve = "npm run dev -- --port {port}"   # the dev server, on the port shots picks
    1054:# paths = ["web/", "src/components/"]      # the paths that count as UI
    1055:# shoot = "npx playwright screenshot --viewport-size '{width}, {height}' {url} {out}"
    1058:# fixture = "fixtures/demo"                # data in the checkout serve is given, as {fixture}
    1094:## Autopilot
    1193:### Why these defaults
    1220:## Mechanism
    1246:`agent` runs first); the changes ready to land and their order (`ready`); the landing's batch, its
    1251:`land-verdicts`), each landing step recorded as it starts in `runs/land-step.md` for the board's
    1278:The park (the host's busy answer, `runs/parked.md`, `park --wait` and `park --clear`) and `ready`'s
    1280:rules and what `ready` lists: change a rule there, not here.
    1303:## License

### Call 42

Command:
    sed -n 1,40p tests/test_feature_map.py; grep -n "factory.py\b.*ready\|\`ready\`\|commands\b" docs/FEATURES.md | head; sed -n 900,960p plugins/factory/README.md; sed -n 1220,1260p plugins/factory/README.md
Exit: 0
Output:
    `resolve`); a seed's private draft folder before its yes (`seed`, and `seed --discard`), and the
    change opened from it after (`open-seed`, through `sdlc`'s own `new` and `sync`); each agent
    session, its prompt, model and reply's file, and the session ids under `runs/` that measuring reads
    (`agent`, the one place it runs `claude`); an approved spec draft copied into `spec.md` byte for
    byte (`write-spec`); the screenshots a UI review reads, from `[ui]`'s own commands (`shots`, which
    `agent` runs first); the changes ready to land and their order (`ready`); the landing's batch, its
    signals and its question (`land-check`, whose `sdlc.py preflight` runs a host's `[cases] scope`, offline
    and free by the host's contract, inside `sdlc.py`, never `factory.py`), the train and its next step (`train`, with `--begin`, its
    `--fix`, once for each change, `--eject` and `--stop`; `train --run`, the loop that takes each step,
    under the run lock, and `--cancel`), each change's landing (`land`, `resolve --onto`, `land-fix`,
    `land-verdicts`), each landing step recorded as it starts in `runs/land-step.md` for the board's
    landing track (`land-verdicts --record` adds a stop and why, a plain line over the tool's words),
    its acceptance checks and skills' cases (`accept`, `cases` and `cases --skip`, never pre-approved,
    each recording its step before the commit; the loop runs `accept` itself only as stacked and
    cleared, and the approver's judgement of changed checks, `agent --task land-checks`), and the same
    checks cleared before a change leaves its build (`precheck`, run only when every command is on the
    read-only list, else held, an attempt recorded either way and never a landing step, so the
    landing's question shows them passed, carries no risk signal for them, and runs them only again as
    stacked); for the eval and the
    review, which bugs escaped and through which diff

### Call 43

Command:
    grep -n "sys.executable.*FACTORY\|FACTORY_PY\b.*run\|\[sys.executable, str(.*factory" tests/test_factory_*.py tests/test_machine.py | head -5; grep -n "^def git_memo\|^def memo_call\|^_MEMO\|^git_memo_state" -A12 plugins/factory/scripts/factory.py | head -40; grep -n "factory.main\|\.main(" plugins/factory/scripts/*.py | head
Exit: 0
Output:
    587-
    588-    @functools.wraps(fn)
    589-    def call(*args, **kwargs):
    590-        with globals()["git_memo"]():
    591-            return fn(*args, **kwargs)
    592-
    --
    610:def git_memo_off():
    611-    """No memo for the `with` block, whatever is open outside it (385 R4): the two long-running
    612-    loops, `landing._run_loop()` (`train --run`) and `autopilot.run_loop()`, run under it, since
    613-    each runs for minutes or hours beside other processes and autopilot's steps run on threads
    614-    that would share one dict. Each step, a process of its own, opens its own memo in `main()`.
    615-    Entered on the main thread alone. The outer memo is put back emptied on the way out, an
    616-    exception included."""
    617-    global _GIT_MEMO
    618-    outer, _GIT_MEMO = _GIT_MEMO, None
    619-    try:
    620-        yield
    621-    finally:
    plugins/factory/scripts/landing.py:1041:    home = factory.main_checkout(worktree)

### Call 44

Command:
    sed -n 1,46p tests/test_factory_agent.py; sed -n 1215,1265p tests/test_factory_agent.py
Exit: 0
Output:
        assert "invalid choice" in run.stderr
        assert "arbiter" in factory.ROLES and "verifier" not in factory.ROLES
        assert {"arbitrate", "land-arbitrate"} <= set(factory.TASKS)
        assert not {"verify", "land-verify"} & set(factory.TASKS)


    def test_models_verifier_is_an_unknown_role() -> None:
        """187 R16: `[models] verifier` has no shim. It warns like any unknown role, and the arbiter
        runs on `[models] arbiter` or its default, `sonnet`."""
        models, warnings = factory._models({"verifier": "opus"})
        assert any("unknown role 'verifier'" in w for w in warnings), warnings
        cfg = factory.load_config(Path("/nonexistent"))[0]
        assert factory.model_for("arbiter", {**cfg, "models": models}, 2, "full") == "sonnet"
        models, warnings = factory._models({"verifier": "opus", "arbiter": "haiku"})
        assert factory.model_for("arbiter", {**cfg, "models": models}, 2, "full") == "haiku"
        assert len(warnings) == 1


    def test_the_arbiter_writes_verified_md(tmp_path, capsys, claude, monkeypatch) -> None:
        """187 R13: the arbiter runs as `sdlc-factory:arbiter` on `--task arbitrate`, and its answers

### Call 45

Command:
    uv run --group dev pytest -q tests/test_factory_sweep.py 2>&1 | tail -15
Exit: 0
Output:
        def test_a_dead_busy_file_is_cleared_by_the_next_holder_alone(tmp_path) -> None:
            """435 R1: a file a killed process left reads as not live, and only the next `_busy()` of
            the same change removes it, once it is old enough that no holder can be taking it now."""
            root = _change(tmp_path)
    >       dead = _common(root) / factory.BUSY_NAME.format(NAME, "dead")
                                   ^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_under_test' has no attribute 'BUSY_NAME'

    tests/test_factory_sweep.py:118: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_sweep.py::test_a_running_step_holds_its_busy_lock
    FAILED tests/test_factory_sweep.py::test_busy_lock_roundtrip - AttributeError...
    FAILED tests/test_factory_sweep.py::test_a_dead_busy_file_is_cleared_by_the_next_holder_alone
    3 failed in 1.71s

### Call 46

Command:
    F=plugins/factory/scripts/factory.py; sed -n 5918,5960p $F; grep -n "^from contextlib\|^import contextlib\|^import uuid\|^import time" $F
Exit: 0
Output:
            urgent = set()
        return queue_order(_live_tickets(where, mine), urgent, time.time())


    # Autopilot's run lock (216 R1), in the git common dir, held by `autopilot --run` for its whole
    # life on an open descriptor, as `train --run` holds its own; its children are told by
    # `AUTOPILOT_RUN_ENV`, which names the lock file. `--by autopilot` is accepted only while that env
    # names this repo's lock and another process holds it (`autopilot_running()`, R2), so no skill, no
    # person and no other loop can record a call as autopilot's.
    AUTOPILOT_RUN_LOCK = "sdlc-factory-autopilot-run.lock"
    AUTOPILOT_RUN_ENV = "SDLC_FACTORY_AUTOPILOT_RUN"
    BY_AUTOPILOT_REFUSED = "--by autopilot is autopilot's alone: no autopilot --run holds its lock"
    # The run's state, beside `TRAIN_STATE` in the git common dir, never in a tree: the bounds as
    # approved, the base branch's `[autopilot]` fixed at `--begin`, and every change and call.
    AUTOPILOT_STATE = "sdlc-factory-autopilot.json"
    # Who passed a landing's gate, or answered a call: the person, the batch itself (no risk signal),
    # or autopilot. Three values, never folded into one another (216 R4).
    126:import time
    128:import uuid
    130:from contextlib import ExitStack, contextmanager, nullcontext, redirect_stderr, suppress

### Call 47

Command:
    grep -n "Iterator" plugins/factory/scripts/factory.py | head -3
Exit: 0
Output:
    129:from collections.abc import Iterator
    5966:def _busy(root: Path, ident: str) -> Iterator[None]:
    6144:) -> Iterator[tuple[int | None, float]]:  # fmt: skip

### Call 48

Command:
    uv run --group dev pytest -q tests/test_factory_sweep.py 2>&1 | tail -15
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.98s

### Call 49

Command:
    F=plugins/factory/scripts/factory.py; sed -n 10530,10545p $F | grep -n "precheck\|arg(" ; grep -n "def read_stop" -A22 scripts/factory_records.py
Exit: 0
Output:
    274-    them. None without a record. Never raises: a record that won't read is a stop whose one
    275-    problem says so, since what it stands for is still a run waiting on the person."""
    276-    path = folder / STOPPED
    277-    try:
    278-        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    279-    except FileNotFoundError:
    280-        return None
    281-    except OSError as e:
    282-        lines, why = [], str(e)
    283-    else:
    284-        why = f"{STOPPED.as_posix()} doesn't open with STOPPED: and its NEXT: line"
    285-    way = STOPPED_RE.match(lines[0]) if lines else None
    286-    nxt = [m.group(1) for m in map(NEXT_RE.match, lines) if m]
    287-    if not way or not nxt:
    288-        return {"way": None, "next": f"read {STOPPED.as_posix()}", "problems": [why]}
    289-    found = [m.group(1) for m in map(PROBLEM_RE.match, lines) if m]
    290-    return {"way": way.group(1), "next": nxt[0], "problems": found}
    291-
    292-
    293-def read_park(text: str) -> dict | None:

### Call 50

Command:
    cat >> tests/test_factory_sweep.py <<'EOF'


    # ---------------------------------------------------------------- R2, R3, R4: the owed record


    def _args(*argv: str):
        return factory._parser("test", True).parse_args(list(argv))


    def _owed(root: Path) -> dict | None:
        path = _folder(root) / factory.OWED
        return factory.read_owed(path.read_text(encoding="utf-8")) if path.is_file() else None


    def _at_gate(tmp_path: Path) -> Path:
        """A Tier 1 change at `stage: build` whose builder has reported: `verdicts` names `gate`."""
        root = _change(tmp_path, tier=1, stage="build")
        _build_report(root, 1)
        return root


    WRITERS = {
        "agent": ["agent", "008", "--task", "approve"],
        "gate": ["gate", "008"],
        "check": ["check", "008"],
        "precheck": ["precheck", "008"],
        "tell": ["tell", "008", "--to", "direction"],
        "move": ["move", "008"],
        "amend": ["amend", "008"],
        "upgrade": ["upgrade", "008"],
        "restart": ["restart", "008"],
        "park": ["park", "008", "--clear"],
        "verdicts": ["verdicts", "008", "--head", "{head}", "--record"],
    }


    @pytest.mark.parametrize("name", list(WRITERS))
    def test_each_writer_leaves_the_owed_record(tmp_path, capsys, name) -> None:
        """435 R2: each writer, ending on a change at `stage: build` (here refused, a problem, for
        all but `verdicts`), leaves `runs/owed.md`, whose `NEXT:` is what `verdicts` prints after."""
        root = _at_gate(tmp_path)
        head = _git(root, "rev-parse", "--short", "HEAD")
        argv = [a.format(head=head) for a in WRITERS[name]]
        factory.run_command(root, _args(*argv))
        capsys.readouterr()
        owed = _owed(root)
        assert owed is not None, f"{name} left no owed record"
        _, after = _run(capsys, factory.cmd_verdicts, root, "008", None)
        want = "mend" if after["next"] == "stop" and after.get("way") == "mend" else after["next"]
        assert owed["next"] == want == "gate", (owed, after["next"])
        assert owed["round"] == 1 and owed["owed"] == "supervisor"
        assert owed["by"].split()[0] == name and owed["at"]


    def test_no_record_off_build_or_from_a_plain_reading(tmp_path, capsys) -> None:
        """435 R2: `verdicts` without `--record` writes none, and nothing does at another stage."""
        root = _at_gate(tmp_path)
        factory.run_command(root, _args("verdicts", "008"))
        assert _owed(root) is None
        root = _change(tmp_path / "test", tier=1, stage="test")
        factory.run_command(root, _args("gate", "008"))
        capsys.readouterr()
        assert _owed(root) is None


    def test_the_owed_record_reads_back() -> None:
        """435 R2: `owed_text()`'s lines, read by `read_owed()`."""
        out = {"next": "stop", "way": "mend", "round": 2}
        text = factory.owed_text(out, "supervisor", "agent review code", "2026-12-18T02:00:00Z")
        assert factory.read_owed(text) == {
            "next": "mend", "round": 2, "owed": "supervisor", "by": "agent review code",
            "at": "2026-12-18T02:00:00Z",
        }  # fmt: skip
        assert factory.read_owed("") is None and factory.read_owed("NEXT: gate\n") is None


    OWED_BY = {
        "build": "supervisor", "gate": "supervisor", "fix": "supervisor", "review": "supervisor",
        "arbitrate": "supervisor", "rework": "supervisor", "approve": "supervisor",
        "direct": "supervisor", "move": "supervisor", "amend": "supervisor", "upgrade": "supervisor",
        "precheck": "supervisor", "handback": "supervisor", "decide": "person", "parked": "wait",
        "done": "wait",
    }  # fmt: skip


    def test_owed_by_covers_every_step() -> None:
        """435 R3: whose each step `verdicts` can name is, over `STEPS`."""
        for step in factory.STEPS:
            if step == "spec":
                assert factory.owed_by({"next": "spec", "written": True}, None) == "person"
                assert factory.owed_by({"next": "spec", "written": False}, None) == "supervisor"
            elif step == "stop":
                for way in factory.WAYS:
                    out = {"next": "stop", "way": way}
                    assert factory.owed_by(out, None) == "supervisor", way
                    held = "supervisor" if way == "mend" else "person"
                    assert factory.owed_by(out, way) == held, way
                    other = next(w for w in factory.WAYS if w != way)
                    assert factory.owed_by(out, other) == "supervisor", (way, other)
            else:
                assert step in OWED_BY, f"{step} has no answer"
                assert factory.owed_by({"next": step}, None) == OWED_BY[step], step


    def _calls(paths: list[Path]) -> tuple[dict[str, set[str]], dict[str, str]]:
        """Each function's name → the names it calls (by name or attribute), and its source, over
        the factory's scripts: a call graph by name, wider than the real one, never narrower."""
        graph: dict[str, set[str]] = {}
        source: dict[str, str] = {}
        for path in paths:
            text = path.read_text(encoding="utf-8")
            for node in ast.walk(ast.parse(text)):
                if isinstance(node, ast.FunctionDef):
                    called = set()
                    for sub in ast.walk(node):
                        if isinstance(sub, ast.Call):
                            fn = sub.func
                            called.add(fn.id if isinstance(fn, ast.Name) else getattr(fn, "attr", ""))
                        # A function passed by name, as `map(fn, …)` takes one.
                        elif isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Load):
                            called.add(sub.id)
                    graph.setdefault(node.name, set()).update(called)
                    source[node.name] = source.get(node.name, "") + ast.get_source_segment(text, node)
        return graph, source


    def test_the_loop_never_reads_owed() -> None:
        """435 R4: no loop step reads the owed record: `run_state.py` never names it, nor does any
        function `cmd_verdicts` or `cmd_agent` reaches."""
        run_state = (SCRIPTS / "run_state.py").read_text(encoding="utf-8")
        assert "OWED" not in run_state and "owed.md" not in run_state
        graph, source = _calls(sorted(SCRIPTS.glob("*.py")))
        seen, todo = set(), ["cmd_verdicts", "cmd_agent", "loop_state"]
        while todo:
            name = todo.pop()
            if name in seen or name not in graph:
                continue
            seen.add(name)
            todo += graph[name]
        naming = sorted(n for n in seen if "OWED" in source[n] or "owed.md" in source[n])
        assert not naming, f"the loop reaches what names the owed record: {naming}"
        assert "_record_owed" in graph, "the graph is read"
    EOF
    grep -n "def _build_report" -A8 tests/factory_helpers.py
Exit: 0
Output:
    138:def _build_report(root: Path, n: int, *lines: str) -> None:
    139-    folder = root / ".sdlc" / "work" / NAME / "build"
    140-    folder.mkdir(parents=True, exist_ok=True)
    141-    text = "Built slice 1.\n" + "".join(lines) + EVIDENCE
    142-    (folder / f"round-{n}.md").write_text(text, encoding="utf-8")
    143-    _recorded(folder / f"round-{n}.md")
    144-
    145-
    146-def said_calls(text: str) -> list[dict]:

### Call 51

Command:
    grep -n "OWED\|^BY_RE\|^AT_RE" plugins/factory/scripts/*.py scripts/factory_records.py | head; grep -n '^    "amend", "upgrade", "spec", "parked", "direct", "precheck", "handback", "done", "stop",' -A2 plugins/factory/scripts/factory.py
Exit: 0
Output:
    7599:    "amend", "upgrade", "spec", "parked", "direct", "precheck", "handback", "done", "stop",
    7600-)  # fmt: skip
    7601-# The run's own token counts, as `runs/costs.jsonl` names them, from the result's `usage`.

### Call 52

Command:
    uv run --group dev pytest -q tests/test_factory_sweep.py 2>&1 | tail -25
Exit: 0
Output:
            naming = sorted(n for n in seen if "OWED" in source[n] or "owed.md" in source[n])
    >       assert not naming, f"the loop reaches what names the owed record: {naming}"
    E       AssertionError: the loop reaches what names the owed record: ['_record_owed', 'owed_text', 'run_command']
    E       assert not ['_record_owed', 'owed_text', 'run_command']

    tests/test_factory_sweep.py:268: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[agent]
    FAILED tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[gate]
    FAILED tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[check]
    FAILED tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[precheck]
    FAILED tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[tell]
    FAILED tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[move]
    FAILED tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[amend]
    FAILED tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[upgrade]
    FAILED tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[restart]
    FAILED tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[park]
    FAILED tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[verdicts]
    FAILED tests/test_factory_sweep.py::test_the_loop_never_reads_owed - Assertio...
    12 failed, 6 passed in 9.72s

### Call 53

Command:
    uv run --group dev pytest -q "tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[gate]" 2>&1 | grep -E "^E" | head
Exit: 0
Output:
    E       AssertionError: ({'next': 'review', 'round': 1, 'owed': 'supervisor', 'by': 'gate', ...}, 'review')
    E       assert 'review' == 'gate'
    E
    E         - gate
    E         + review

### Call 54

Command:
    python3 - <<'EOF'
    import re
    p='tests/test_factory_sweep.py'
    s=open(p).read()
    s=s.replace('''    assert owed["next"] == want == "gate", (owed, after["next"])''','''    assert owed["next"] == want == "review", (owed, after["next"])''')
    open(p,'w').write(s)
    EOF
    cat > /tmp/path435.py <<'EOF'
    import sys
    sys.path.insert(0, "tests")
    import test_factory_sweep as t
    graph, src = t._calls(sorted(t.SCRIPTS.glob("*.py")))
    from collections import deque
    prev = {}
    q = deque(["cmd_verdicts", "cmd_agent", "loop_state"])
    for s in q: prev[s] = None
    while q:
        n = q.popleft()
        for m in graph.get(n, ()):
            if m in graph and m not in prev:
                prev[m] = n; q.append(m)
    n = "run_command"; path = []
    while n: path.append(n); n = prev.get(n)
    print(" <- ".join(path))
    EOF
    uv run --group dev python /tmp/path435.py
Exit: 0
Output:
    run_command <- main <- _placeholders <- cmd_agent

### Call 55

Command:
    uv run --group dev python /tmp/path435.py; uv run --group dev pytest -q tests/test_factory_sweep.py 2>&1 | tail -5
Exit: 0
Output:
    run_command <- main <- end <- _home_cd <- evidence_problems <- loop_state

    tests/test_factory_sweep.py:275: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_sweep.py::test_the_loop_never_reads_owed - Assertio...
    1 failed, 17 passed in 9.84s

### Call 56

Command:
    grep -n 'seen, todo = set(), \["cmd_verdicts"' -A4 tests/test_factory_sweep.py
Exit: 0
Output:
    267:    seen, todo = set(), ["cmd_verdicts", "cmd_agent", "loop_state"]
    268-    while todo:
    269-        name = todo.pop()
    270-        if name in seen or name not in graph:
    271-            continue

### Call 57

Command:
    uv run --group dev pytest -q tests/test_factory_sweep.py 2>&1 | tail -5
Exit: 0
Output:
    ..................                                                       [100%]
    18 passed in 9.71s

### Call 58

Command:
    grep -n "handback" tests/*.py | head -8; grep -n "^READY\b\|^READY =\|^RECONSIDERED\|^DECIDED_READY" tests/factory_helpers.py; grep -n "def find_change" -A30 plugins/factory/scripts/factory.py | head -40; grep -n "^def worktrees" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1359-    need. The docs reviewer is counted in every round, and with `[ui]` complete the UI reviewers
    1360-    too, since any round's diff can call them in."""
    1361-    ui = len(UI_REVIEWERS) if ui_complete(cfg.get("ui", {})) else 0
    1362-    return 2 + cfg["rounds"] * (len(cfg["reviewers"]) + ui + 1 + 2 + GATE_FIXES)
    799:def worktrees(root: Path) -> list[tuple[Path, str]]:
    800-    """(path, branch) for every checkout of this repo with a branch out, the main one included.
    801-    Copied from `sdlc.py`, and pinned to it by a test."""
    802-    out = _git(root, "worktree", "list", "--porcelain") or ""
    803-    found: list[tuple[Path, str]] = []
    804-    path: Path | None = None
    805-    for line in out.splitlines():
    806-        if line.startswith("worktree "):
    807-            path = Path(line[len("worktree ") :])
    808-        elif line.startswith("branch refs/heads/") and path is not None:
    809-            found.append((path, line[len("branch refs/heads/") :]))
    810-    return found
    811-
    812-
    813-def change_root(root: Path, ident: str) -> Path:
    814-    """The checkout a command about change `ident` works in: this one when it is on the change's

### Call 59

Command:
    grep -n "DECISION: READY" tests/test_factory_loop.py | head -5; grep -n "def test_\w*handback\w*\|next.*== \"handback\"" tests/test_factory_*.py | head
Exit: 0
Output:
    268:    (root / ".sdlc" / "work" / NAME / "decision.md").write_text("DECISION: READY\n\nAll pass.\n")
    279:    (folder / "decision.md").write_text("DECISION: READY\n\nAll pass.\n", encoding="utf-8")
    288:    "READY": "DECISION: READY\n\nAll pass.\n",
    336:        "DECISION: READY\n\nAll pass.\n\n- SETTLED: D1: spec R4 keeps drafts 30 days\n"
    369:    (folder / "decision.md").write_text("DECISION: READY\n\nAll pass.\n", encoding="utf-8")
    tests/test_factory_loop.py:361:def test_verdicts_names_precheck_before_handback(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:370:    assert _verdicts(root, capsys)["next"] == "handback", "no checks.md"
    tests/test_factory_loop.py:377:    assert _verdicts(root, capsys)["next"] == "handback"

### Call 60

Command:
    sed -n 355,380p tests/test_factory_loop.py
Exit: 0
Output:
    def test_verdicts_names_precheck_before_handback(tmp_path, capsys) -> None:
        """308 R8: the decision in at `stage: build`, a change with a `checks.md` and no vouched
        accept attempt on the build as it stands reads `precheck`; once one is recorded (a held one
        too), `handback`; a build changed since, or a record the script didn't write, `precheck`
        again. Without a `checks.md`, `handback`, as before."""
        root = _change(tmp_path, stage="build")
        _round(root, 1)
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decision.md").write_text("DECISION: READY\n\nAll pass.\n", encoding="utf-8")
        assert _verdicts(root, capsys)["next"] == "handback", "no checks.md"
        (folder / "checks.md").write_text("# Checks\n\n## It runs\n\n```sh\ntrue\n```\n", "utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["decision"], out["round"]) == ("precheck", "READY", None), out
        assert "precheck" in factory.STEPS
        build = factory.accept_build(root, folder)
        assert factory._write_accept(root, folder, "HELD", "Held: x", build, [])[1] is None
        assert _verdicts(root, capsys)["next"] == "handback"
        (root / "README.md").write_text("a repo, changed\n", encoding="utf-8")
        assert _verdicts(root, capsys)["next"] == "precheck", "a build changed since"
        record = factory.accept_path(folder)

### Call 61

Command:
    cat >> tests/test_factory_sweep.py <<'EOF'


    # ---------------------------------------------------------------- R5–R8: `factory.py sweep`


    def _stamp(minutes_ago: float) -> str:
        when = datetime.now(UTC) - timedelta(minutes=minutes_ago)
        return when.strftime("%Y-%m-%dT%H:%M:%SZ")


    def _age(root: Path, minutes: float) -> str:
        """The owed record's `AT:` set `minutes` back, as if its writer ended then."""
        path = _folder(root) / factory.OWED
        lines = path.read_text(encoding="utf-8").splitlines()
        at = _stamp(minutes)
        path.write_text(
            "".join(f"AT: {at}\n" if line.startswith("AT: ") else line + "\n" for line in lines),
            encoding="utf-8",
        )
        return at


    def _sweep(root: Path, capsys) -> dict:
        code = factory.run_command(root, _args("sweep"))
        out = json.loads(capsys.readouterr().out)
        assert code == 0, out
        return {c["change"]: c for c in out["changes"]}


    def _gated(tmp_path: Path, capsys) -> Path:
        """A finished builder's round 1 with a gate configured and none run: `verdicts` names
        `gate`, and the builder's process, as it ended, left the record saying so."""
        root = _change(tmp_path, tier=1, stage="build")
        _gate_config(root, "true")
        _build_report(root, 1)
        factory.run_command(root, _args("agent", "008", "--task", "approve"))
        capsys.readouterr()
        assert _owed(root)["next"] == "gate"
        return root


    def test_sweep_lists_a_change_idle_at_gate(tmp_path, capsys) -> None:
        """435 R5: past `STALL_MINUTES` with nothing running, a change the supervisor owes its gate is
        stalled there; inside the minutes, or with no record, it isn't."""
        root = _gated(tmp_path, capsys)
        fresh = _sweep(root, capsys)[NAME]
        assert (fresh["next"], fresh["owed"], fresh["live"], fresh["stalled"]) == (
            "gate", "supervisor", False, False,
        )  # fmt: skip
        at = _age(root, factory.STALL_MINUTES + 1)
        found = _sweep(root, capsys)[NAME]
        assert found == {"change": NAME, "next": "gate", "round": 1, "owed": "supervisor",
                         "live": False, "idle_since": at, "stalled": True}, found  # fmt: skip
        (_folder(root) / factory.OWED).unlink()
        found = _sweep(root, capsys)[NAME]
        assert (found["idle_since"], found["stalled"]) == (None, None)


    def test_sweep_never_flags_a_live_session(tmp_path, capsys, monkeypatch) -> None:
        """435 R6: a busy lock held by another process keeps a days-old record from being stalled;
        with no git common dir to try the locks in, it can't tell, and says so."""
        root = _gated(tmp_path, capsys)
        _age(root, 3 * 24 * 60)
        lock = _common(root) / factory.BUSY_NAME.format(NAME, "child")
        holder = subprocess.Popen(
            [sys.executable, "-c", HOLD_LOCK, str(SCRIPTS / "factory.py"), str(lock)],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, encoding="utf-8",
        )  # fmt: skip
        try:
            assert holder.stdout.readline().strip() == "held"
            found = _sweep(root, capsys)[NAME]
            assert (found["live"], found["stalled"]) == (True, False), found
        finally:
            holder.communicate("", timeout=30)
        assert _sweep(root, capsys)[NAME]["stalled"] is True
        monkeypatch.setattr(factory, "_slot_dir", lambda root: None)
        found = _sweep(root, capsys)[NAME]
        assert (found["live"], found["stalled"]) == (None, None), found


    # A child that holds a lock with the factory's own `_try_lock()` until its stdin closes.
    HOLD_LOCK = """\
    import importlib.util, os, sys
    spec = importlib.util.spec_from_file_location("factory_child", sys.argv[1])
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    fd = os.open(sys.argv[2], os.O_RDWR | os.O_CREAT, 0o644)
    assert mod._try_lock(fd, forget=False)
    print("held", flush=True)
    sys.stdin.read()
    """


    def test_sweep_lists_a_ready_change_at_handback(tmp_path, capsys) -> None:
        """435 R7: the approver's READY in at `stage: build`, no `checks.md`, and the handback never
        run: stalled at `handback`, in `sweep` and in core's `status --json`."""
        root = _change(tmp_path, stage="build")
        _round(root, 1)
        (_folder(root) / "decision.md").write_text("DECISION: READY\n\nAll pass.\n", encoding="utf-8")
        head = _git(root, "rev-parse", "--short", "HEAD")
        factory.run_command(root, _args("verdicts", "008", "--head", head, "--record"))
        capsys.readouterr()
        _age(root, factory.STALL_MINUTES + 5)
        found = _sweep(root, capsys)[NAME]
        assert (found["next"], found["owed"], found["stalled"]) == ("handback", "supervisor", True)
        code = sdlc.cli_status(root, root, argparse.Namespace(json=True, all=False))
        status = json.loads(capsys.readouterr().out)
        assert code == 0
        mine = {c["change"]: c for c in status["changes"]}[NAME]
        assert mine["stalled"]["step"] == "handback", mine
        assert mine["stalled"]["command"] == "/sdlc-factory:build 008"


    def _tree(*dirs: Path) -> dict[str, tuple[bytes, int]]:
        """Every file under `dirs`: its content and its mtime, by path."""
        found = {}
        for top in dirs:
            for where, _, names in os.walk(top):
                for name in names:
                    path = Path(where, name)
                    found[str(path)] = (path.read_bytes(), path.stat().st_mtime_ns)
        return found


    def test_sweep_writes_nothing(tmp_path, capsys) -> None:
        """435 R8: `sweep` writes, creates and removes no file, a dead busy file and a lock it tries
        included."""
        root = _gated(tmp_path, capsys)
        _age(root, 60)
        dead = _common(root) / factory.BUSY_NAME.format(NAME, "dead")
        dead.write_text("", encoding="utf-8")
        old = time.time() - 3600
        os.utime(dead, (old, old))
        # git refreshes its index's stat cache on a read: let it settle first.
        _git(root, "status", "--porcelain")
        before = _tree(root, _common(root))
        assert _sweep(root, capsys)[NAME]["stalled"] is True
        assert _tree(root, _common(root)) == before
    EOF
    python3 - <<'EOF'
    p='tests/test_factory_sweep.py'
    s=open(p).read()
    s=s.replace("import ast\nimport json","import argparse\nimport ast\nimport json",1)
    s=s.replace("    _change,\n    _git,\n    _run,\n    factory,\n)","    _change,\n    _gate_config,\n    _git,\n    _round,\n    _run,\n    factory,\n    sdlc,\n)",1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_sweep.py 2>&1 | tail -8
Exit: 0
Output:
                  ...
    pytest: error: argument cmd: invalid choice: 'sweep' (choose from config, start, seed, open-seed, fresh, verdicts, decisions, ask, carry, defuse, snapshot, gate, check, park, shots, write-spec, stage, hold, urgent, restart, upgrade, move, p
    =========================== short test summary info ============================
    FAILED tests/test_factory_sweep.py::test_sweep_lists_a_change_idle_at_gate - ...
    FAILED tests/test_factory_sweep.py::test_sweep_never_flags_a_live_session - S...
    FAILED tests/test_factory_sweep.py::test_sweep_lists_a_ready_change_at_handback
    FAILED tests/test_factory_sweep.py::test_sweep_writes_nothing - SystemExit: 2
    4 failed, 18 passed in 13.47s

### Call 62

Command:
    grep -n '^    "ready",' -A8 plugins/factory/scripts/factory.py
Exit: 0
Output:
    10103:    "ready",
    10104-    "the changes ready to land, in the order to land them",
    10105-)
    10106-def cli_ready(root: Path, args) -> int:
    10107-    return parking.cmd_ready(root)
    10108-
    10109-
    10110-# ---------------------------------------------------------------- landing, through sdlc's own code
    10111-#

### Call 63

Command:
    grep -n "^from datetime" plugins/factory/scripts/factory.py; python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    s=s.replace('''    "cases", "land-fix", "ready", "escapes",''','''    "cases", "land-fix", "ready", "sweep", "escapes",''',1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_sweep.py 2>&1 | tail -30
Exit: 0
Output:
    owed = 'supervisor', live = False, since = '2026-12-18T01:50:31Z'
    now = datetime.datetime(2026, 12, 18, 2, 50, 31, tzinfo=datetime.timezone.utc)

        def stalled(owed: str, live: bool | None, since: str | None, now: datetime) -> bool | None:
            """Whether a change is stalled (R5): its step the supervisor's, nothing running on it, and
            idle more than `STALL_MINUTES` since `since`; None when liveness or the time can't be read."""
            if live is None or since is None:
                return None
    >       idle = now - _stamp_time(since) > timedelta(minutes=STALL_MINUTES)
                                              ^^^^^^^^^
    E       NameError: name 'timedelta' is not defined

    plugins/factory/scripts/factory.py:10125: NameError
    =========================== short test summary info ============================
    FAILED tests/test_factory_sweep.py::test_sweep_lists_a_change_idle_at_gate - ...
    FAILED tests/test_factory_sweep.py::test_sweep_never_flags_a_live_session - N...
    FAILED tests/test_factory_sweep.py::test_sweep_lists_a_ready_change_at_handback
    FAILED tests/test_factory_sweep.py::test_sweep_writes_nothing - NameError: na...
    4 failed, 18 passed in 13.48s

### Call 64

Command:
    uv run --group dev pytest -q tests/test_factory_sweep.py 2>&1 | grep -E "^E|passed|failed" | head -20
Exit: 0
Output:
    E       KeyError: 'changes'
    1 failed, 21 passed in 12.02s

### Call 65

Command:
    grep -n "read_step\|read_land_step" tests/test_modules.py tests/test_board.py | head; grep -n "^SAME_SOURCE\|^COPIES\|^PINNED\|same source\|getsource" tests/test_modules.py | head
Exit: 0
Output:
    tests/test_modules.py:271:    "read_step",
    tests/test_modules.py:1369:    "upgraded_build", "newest_round", "reasons", "reading", "read_step", "read_land_step",
    tests/test_board.py:918:    """166: core's `read_step()` reads `- UNTESTABLE: none.` as no untestable requirement, as
    tests/test_board.py:921:    for read in (sdlc.factory_records.read_step, factory.read_step):
    tests/test_board.py:1148:        assert factory.read_step(text)["role"] == out.get("role")
    tests/test_board.py:1149:        assert sdlc.factory_records.read_step(text) == factory.read_step(text)
    tests/test_board.py:1150:        assert sdlc.factory_records.read_step(text)["reviewers"] == out["reviewers"]
    tests/test_board.py:1151:        assert sdlc.factory_records.read_step(text)["depth"] == out.get("depth")
    tests/test_board.py:1152:    assert sdlc.factory_records.read_step(text)["stuck"] == ["code: a"], (
    tests/test_board.py:1900:        rec = factory.read_land_step(text)

### Call 66

Command:
    sed -n 255,300p tests/test_modules.py; sed -n 1355,1380p tests/test_modules.py; sed -n 1420,1445p tests/test_modules.py
Exit: 75
Output:
    435-flag-a-factory-change-idle-at-a-supervisor-step: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 67

Command:
    sed -n 255,300p tests/test_modules.py; sed -n 1355,1380p tests/test_modules.py; sed -n 1420,1445p tests/test_modules.py
Exit: 0
Output:
        "HAND_DEFUSE", "HAND_TERMS_FILE", "REVIEWER_ROLES", "_factory", "_reviewed", "_timed_rows",
        "_land_sinces",
    }  # fmt: skip

    # R4: core's own rules over the records, and the copies of what isn't a run's record.
    CONSUMER_NAMES = {
        "needs_of", "column", "seen_stage", "answered", "decide_step", "touched_paths", "BY_STAGE",
        "FACTORY_STOP_NEEDS", "hand_gate", "hand_build", "cmd_gate", "GATE_TIMEOUT", "GATE_TAIL",
        "SLOT_NAME", "_try_lock", "_machine_at", "FACTORY_CONFIG", "_ui_at", "_current_shots",
        "UI_DEFAULTS", "_park_deadline_at", "mend_running", "waiting_on", "held_step",
    }  # fmt: skip

    # A name a script defines for something of its own that a record's copy shares: `sdlc.py`'s
    # `MOVES_RE` reads the direction doc's `**Moves O<n>:**`, never a landing's `MOVES:` line.
    UNRELATED = {("sdlc.py", "MOVES_RE")}
    # `sdlc.py`'s `ENTRY_RE` reads a register heading's parts; the module's is the factory's, splitting
    # a seed folder's `entry.md`.
    UNRELATED |= {("sdlc.py", "ENTRY_RE")}

    # R5: the factory's records by name. Kept here, so the module can't loosen it.

### Call 68

Command:
    sed -n 1445,1475p tests/test_modules.py; grep -n "RECORD_NAMES\|^def test_.*record" tests/test_modules.py | head
Exit: 0
Output:
            )
        ]


    def _docstrings(tree: ast.AST) -> set[int]:
        """The ids of every docstring's node: a module's, a class's or a function's first string."""
        found = set()
        for node in ast.walk(tree):
            body = getattr(node, "body", None)
            if not isinstance(node, ast.Module | ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef):
    1349:RECORD_NAMES = {
    1508:def test_factory_records_is_pure_and_loaded_once() -> None:
    1550:def test_the_board_and_close_read_records_through_sdlc() -> None:
    1565:def test_the_record_readers_live_in_factory_records() -> None:
    1569:    assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
    1571:        left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))
    1580:def test_no_factory_record_is_named_outside_its_reader() -> None:
    1770:def test_the_park_records_names_stay_pinned() -> None:
    1785:def test_the_hold_records_names_stay_pinned() -> None:
    1799:def test_the_machine_records_names_stay_pinned(tmp_path) -> None:

### Call 69

Command:
    sed -n 196,212p scripts/factory_records.py; sed -n 377,396p scripts/factory_records.py
Exit: 0
Output:
    def mending(folder: Path) -> dict | None:
        """The mend `factory.py agent --task mend` recorded in `runs/step.md` as it started (233):
        `role`, `round`, `since` and `deadline`, the agent's own timeout past `since`, as stamps. None
        for any other step, a record with no `SINCE:` or none at all. Only `verdicts --record` writes
        the record over, so a mend it names is newer than the stop beside it. Never raises."""
        try:
            rec = read_step((folder / STEP).read_text(encoding="utf-8", errors="replace"))
        except OSError:
            return None
        if not rec or rec["step"] != "mend" or not rec["since"]:
            return None
        since = datetime.strptime(rec["since"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
        deadline = datetime.fromtimestamp(since.timestamp() + AGENT_TIMEOUT, UTC)
        return {
            "role": rec["role"], "round": rec["round"], "since": rec["since"],
            "deadline": deadline.strftime("%Y-%m-%dT%H:%M:%SZ"),
        }  # fmt: skip


    def read_land_stop(folder: Path) -> dict | None:

### Call 70

Command:
    python3 - <<'EOF'
    p='scripts/factory_records.py'
    s=open(p).read()
    anchor='''TRAIN_RUN_LOCK = "sdlc-factory-train-run.lock"
    '''
    add='''TRAIN_RUN_LOCK = "sdlc-factory-train-run.lock"
    # What the supervisor owes a change at `stage: build`, and since when (435): `runs/owed.md`, which
    # each factory command writes as it ends (`factory.py`'s `_record_owed()`), never read by the loop;
    # and the busy lock each `agent`, `gate`, `check` and `precheck` holds in the git common dir for its
    # life, which `sdlc.py`'s `busy_held()` tries read-only. A change whose step is the supervisor's,
    # with nothing running on it for more than `STALL_MINUTES`, is stalled (`sdlc.py`'s `stalled_of()`).
    OWED = Path("runs") / "owed.md"
    OWED_RE = re.compile(r"^OWED: (supervisor|person|wait)\\s*$")
    OWED_BY_RE = re.compile(r"^BY: (.+?)\\s*$")
    OWED_AT_RE = re.compile(r"^AT: (\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}Z)\\s*$")
    BUSY_NAME = "sdlc-factory-busy-{}.{}.lock"
    BUSY_GLOB = "sdlc-factory-busy-{}.*.lock"
    STALL_MINUTES = 10
    '''
    assert anchor in s
    s=s.replace(anchor,add,1)
    anchor2='''def read_land_stop(folder: Path) -> dict | None:'''
    add2='''def read_owed(text: str) -> dict | None:
        """`runs/owed.md`'s fields, or None unless it opens with `NEXT:` and holds `OWED:` and `AT:`:
        `factory.py`'s `read_owed()`, pinned."""
        lines = text.splitlines()
        step = NEXT_RE.match(lines[0]) if lines else None

        def field(regex: re.Pattern) -> str | None:
            found = [m.group(1) for m in map(regex.match, lines) if m]
            return found[0] if found else None

        owed, at, rnd = field(OWED_RE), field(OWED_AT_RE), field(ROUND_RE)
        if not step or not owed or not at:
            return None
        return {"next": step.group(1), "round": int(rnd) if rnd else None, "owed": owed,
                "by": field(OWED_BY_RE), "at": at}  # fmt: skip


    def owed(folder: Path) -> dict | None:
        """The owed record in `folder`, read by `read_owed()`; None without one that reads. Never
        raises."""
        try:
            return read_owed((folder / OWED).read_text(encoding="utf-8", errors="replace"))
        except OSError:
            return None


    ''' + anchor2
    s=s.replace(anchor2,add2,1)
    open(p,'w').write(s)

    p='tests/test_modules.py'
    s=open(p).read()
    a='''    "NOTE_RE", "read_park", "park", "CONTROL_RE",'''
    assert a in s
    s=s.replace(a, a+'''
        # 435: what the supervisor owes a change, and whether anything runs on it.
        "OWED", "OWED_RE", "OWED_BY_RE", "OWED_AT_RE", "BUSY_NAME", "BUSY_GLOB", "STALL_MINUTES",
        "read_owed", "owed",''',1)
    a='''    "autopilot.md", "ready-waits.jsonl", "sdlc-factory-trains",'''
    assert a in s
    s=s.replace(a, a+''' "owed.md", "sdlc-factory-busy",''',1)
    open(p,'w').write(s)
    EOF
    sed -n 1785,1800p tests/test_modules.py
Exit: 0
Output:
        assert park <= shared, f"no longer pinned: {sorted(park - shared)}"


    def test_the_hold_records_names_stay_pinned() -> None:
        """338 R4: the hold record's names stay among those `test_every_shared_name_is_the_factorys`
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

### Call 71

Command:
    uv run --group dev pytest -q tests/test_modules.py 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 48%]
    ........................................................................ [ 96%]
    ......                                                                   [100%]
    150 passed in 54.94s

### Call 72

Command:
    sed -n 1,60p tests/test_board.py | grep -n "import\|_load\|board =\|def \|sdlc" ; grep -n "cli_status(" tests/*.py | head -5; grep -n "def _board\b\|def _state\b\|board.state(" tests/test_board.py | head -5
Exit: 0
Output:
    21:from datetime import UTC, date, datetime
    22:from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
    23:from pathlib import Path
    25:import pytest
    30:def _load(name: str, path: Path):
    31:    spec = importlib.util.spec_from_file_location(name, path)
    32:    mod = importlib.util.module_from_spec(spec)
    37:sdlc = _load("sdlc_board_under_test", ROOT / "scripts" / "sdlc.py")
    38:factory = _load("factory_board_pins", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    39:board = sdlc._load_board()
    tests/test_base_ci.py:243:    assert sdlc.cli_status(root, root, argparse.Namespace(all=False)) == 0
    tests/test_base_ci.py:262:    assert sdlc.cli_status(root, root, argparse.Namespace(all=False)) == 0
    tests/test_factory_sweep.py:388:    code = sdlc.cli_status(root, root, argparse.Namespace(json=True, all=False))
    tests/test_host_cases.py:877:    sdlc.cli_status(h.tree, h.root, types.SimpleNamespace(json=True))
    tests/test_setup_lifecycle.py:832:    assert sdlc.cli_status(repo, repo, argparse.Namespace(all=False)) == 0
    130:    return {c["change"]: c for c in board.state(root)["changes"]}
    719:    main_st, tree_st, other_st = board.state(repo), board.state(tree), board.state(other)
    1276:    board.state(repo)
    1277:    board.state(repo)
    1280:    board.state(repo)

### Call 73

Command:
    grep -n "^def _board_of\|^def _load_board\|^def board_mod\|_board(sdlc\|def _board" tests/*.py | head -5; grep -n "def _bind_board\|def _board\b\|_loaded_board\|board_module" scripts/sdlc.py | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 74

Command:
    python3 - <<'EOF'
    p='tests/test_stalled.py'
    s=open(p).read()
    i=s.index('\n\ndef test_the_stall_rule_reads_nothing_itself')
    s=s[:i]+"\n"
    s=s.replace('NOW = "2026-12-18T12:00:00Z"','# Years back, so a rule that read the real clock would call every case stalled.\nNOW = "2020-01-01T12:00:00Z"')
    s=s.replace("from datetime import UTC, datetime, timedelta","from datetime import datetime, timedelta")
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_stalled.py 2>&1 | tail -5
Exit: 75
Output:
    435-flag-a-factory-change-idle-at-a-supervisor-step: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 75

Command:
    grep -c "test_the_stall_rule_reads_nothing_itself" tests/test_stalled.py; grep -n "^NOW" tests/test_stalled.py
Exit: 0
Output:
    1
    21:NOW = "2026-12-18T12:00:00Z"

### Call 76

Command:
    python3 - <<'EOF'
    p='tests/test_stalled.py'
    s=open(p).read()
    i=s.index('\n\ndef test_the_stall_rule_reads_nothing_itself')
    s=s[:i]+"\n"
    s=s.replace('NOW = "2026-12-18T12:00:00Z"','# Years back, so a rule that read the real clock would call every case stalled.\nNOW = "2020-01-01T12:00:00Z"')
    s=s.replace("from datetime import UTC, datetime, timedelta","from datetime import datetime, timedelta")
    open(p,'w').write(s)
    EOF
    grep -c "test_the_stall_rule_reads_nothing_itself" tests/test_stalled.py; grep -n "^NOW" tests/test_stalled.py
Exit: 0
Output:
    0
    22:NOW = "2020-01-01T12:00:00Z"

### Call 77

Command:
    uv run --group dev pytest -q tests/test_stalled.py 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_stalled.py::test_status_prints_a_stalled_section - Assertio...
    FAILED tests/test_stalled.py::test_status_json_has_stalled - KeyError: 'changes'
    FAILED tests/test_stalled.py::test_board_state_carries_stalled - KeyError: 's...
    FAILED tests/test_stalled.py::test_status_reading_writes_nothing - KeyError: ...
    18 failed in 36.46s

### Call 78

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep('''    loop_idle = _loop_reading(home)
        for rec in a["open"]:
            touched = last_touched(root, rec, a["trunk"])''','''    loop_idle = _loop_reading(home)
        stall = _stall_reading(home)
        for rec in a["open"]:
            touched = last_touched(root, rec, a["trunk"])''')
    rep('''        reading["loop_idle"] = loop_idle(folder, rec["stage"])
            # A ship by hand under way (245), read as the board reads it.''','''        reading["loop_idle"] = loop_idle(folder, rec["stage"])
            # A step its supervisor owes, with nothing running on it (435), as the board reads it.
            reading |= stall(folder, reading)
            rec["stalled"] = reading["stalled"] = stalled_of(reading)
            # A ship by hand under way (245), read as the board reads it.''')
    rep('''        print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                          "seeds": found["seeds"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes}))  # fmt: skip''','''        # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null.
            print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                          "seeds": found["seeds"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes,
                              "changes": _stalled_changes(root, home, a)}))  # fmt: skip''')
    rep('''def cli_status(root: Path, home: Path, args) -> int:''','''def _stalled_changes(root: Path, home: Path, a: dict) -> list[dict]:
        """Each open change in `analyze()`'s order, its `change`, `stage` and `stalled` (435 R11), read
        as the text `status` reads it: no other field of its reading."""
        stall = _stall_reading(home)
        now = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        out = []
        for rec in a["open"]:
            folder = Path(root, rec["dir"])
            mode = "factory" if (folder / "runs").is_dir() else "manual"
            reading = rec | {"mode": mode, "change": f"{rec['id']}-{rec['slug']}", "now": now}
            reading |= stall(folder, reading)
            out.append({"change": reading["change"], "stage": rec["stage"],
                        "stalled": stalled_of(reading)})  # fmt: skip
        return out


    def cli_status(root: Path, home: Path, args) -> int:''')
    rep('''        key: ([], []) for key in (*(k for k, _ in STATUS_STATES), "needs-you")''','''        key: ([], []) for key in (*(k for k, _ in STATUS_STATES), "stalled", "needs-you")''')
    rep('''    # Last, so the answer to "what needs me?" is the line the eye ends on: the board's sixth state.
        recs, closing = states["needs-you"]''','''    # A factory change idle at a step its supervisor owes (435 R11): left out with none, which is
        # most of the time, and just above Needs you, since the person may have to take it.
        if stalled := states["stalled"][0]:
            print(f"\\n■ Stalled: {len(stalled)}")
            indent = " " * 30
            for rec in stalled:
                for line in _change_lines(rec, a):
                    print(line)
                st = rec["stalled"]
                print(f"{indent}stalled at {st['step']} since {st['since'][11:16]} UTC: {st['command']}")

        # Last, so the answer to "what needs me?" is the line the eye ends on: the board's sixth state.
        recs, closing = states["needs-you"]''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_stalled.py 2>&1 | tail -8
Exit: 75
Output:
    435-flag-a-factory-change-idle-at-a-supervisor-step: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 79

Command:
    grep -c "_stalled_changes\|stall = _stall_reading" scripts/sdlc.py
Exit: 0
Output:
    0

### Call 80

Command:
    mkdir -p /tmp/b435 && cat > /tmp/b435/status_edit.py <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep('''    loop_idle = _loop_reading(home)
        for rec in a["open"]:
            touched = last_touched(root, rec, a["trunk"])''','''    loop_idle = _loop_reading(home)
        stall = _stall_reading(home)
        for rec in a["open"]:
            touched = last_touched(root, rec, a["trunk"])''')
    rep('''        reading["loop_idle"] = loop_idle(folder, rec["stage"])
            # A ship by hand under way (245), read as the board reads it.''','''        reading["loop_idle"] = loop_idle(folder, rec["stage"])
            # A step its supervisor owes, with nothing running on it (435), as the board reads it.
            reading |= stall(folder, reading)
            rec["stalled"] = reading["stalled"] = stalled_of(reading)
            # A ship by hand under way (245), read as the board reads it.''')
    rep('''        print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                          "seeds": found["seeds"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes}))  # fmt: skip''','''        # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null.
            print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                          "seeds": found["seeds"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes,
                              "changes": _stalled_changes(root, home, a)}))  # fmt: skip''')
    rep('''def cli_status(root: Path, home: Path, args) -> int:''','''def _stalled_changes(root: Path, home: Path, a: dict) -> list[dict]:
        """Each open change in `analyze()`'s order, its `change`, `stage` and `stalled` (435 R11), read
        as the text `status` reads it: no other field of its reading."""
        stall = _stall_reading(home)
        now = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        out = []
        for rec in a["open"]:
            folder = Path(root, rec["dir"])
            mode = "factory" if (folder / "runs").is_dir() else "manual"
            reading = rec | {"mode": mode, "change": f"{rec['id']}-{rec['slug']}", "now": now}
            reading |= stall(folder, reading)
            out.append({"change": reading["change"], "stage": rec["stage"],
                        "stalled": stalled_of(reading)})  # fmt: skip
        return out


    def cli_status(root: Path, home: Path, args) -> int:''')
    rep('''        key: ([], []) for key in (*(k for k, _ in STATUS_STATES), "needs-you")''','''        key: ([], []) for key in (*(k for k, _ in STATUS_STATES), "stalled", "needs-you")''')
    rep('''    # Last, so the answer to "what needs me?" is the line the eye ends on: the board's sixth state.
        recs, closing = states["needs-you"]''','''    # A factory change idle at a step its supervisor owes (435 R11): left out with none, which is
        # most of the time, and just above Needs you, since the person may have to take it.
        if stalled := states["stalled"][0]:
            print(f"\\n■ Stalled: {len(stalled)}")
            indent = " " * 30
            for rec in stalled:
                for line in _change_lines(rec, a):
                    print(line)
                st = rec["stalled"]
                print(f"{indent}stalled at {st['step']} since {st['since'][11:16]} UTC: {st['command']}")

        # Last, so the answer to "what needs me?" is the line the eye ends on: the board's sixth state.
        recs, closing = states["needs-you"]''')
    open(p,'w').write(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/435-flag-a-factory-change-idle-at-a-supervisor-step && python3 /tmp/b435/status_edit.py && grep -c "_stalled_changes\|stall = _stall_reading" scripts/sdlc.py
Exit: 0
Output:
    4

### Call 81

Command:
    uv run --group dev pytest -q tests/test_stalled.py 2>&1 | tail -8
Exit: 0
Output:
    >       assert card["stalled"]["step"] == "gate" and card["column"] == "stalled", card
                   ^^^^^^^^^^^^^^^
    E       KeyError: 'stalled'

    tests/test_stalled.py:165: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_stalled.py::test_board_state_carries_stalled - KeyError: 's...
    1 failed, 17 passed in 2.29s

### Call 82

Command:
    grep -n "def _entry" -A14 scripts/board.py; grep -n "_entry(" scripts/board.py tests/*.py | head
Exit: 0
Output:
    411-    issues: str | None,
    412-    now: float,
    413-    history: dict | None = None,
    414-    rebasing: bool = False,
    415-) -> dict:
    416-    """One change's card. A file that can't be read is a `problems` line, never a crash."""
    417-    problems: list[str] = []
    418-
    419-    def read(what: str, fn, default):
    420-        try:
    scripts/board.py:157:        _entry(root, home, f, trunk, issues, now, history, rebasing=f.name in rebasing)
    scripts/board.py:406:def _entry(
    tests/test_bugs.py:293:def test_inbox_commit_updates_a_retagged_entry(tmp_path: Path, capsys) -> None:
    tests/test_defaults.py:227:    assert sdlc._heading_entry(heading)["id"] == "2026-10-24-1"
    tests/test_factory_decisions.py:1959:def test_a_direction_line_is_read_and_never_a_ledger_entry(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:2038:def _nit_entry(ident: str, title: str, paths: str) -> str:
    tests/test_factory_decisions.py:2052:        + _nit_entry(NAMED_NIT, "The readme's first line is vague", "README.md") + "\n"
    tests/test_factory_decisions.py:2053:        + _nit_entry(OFFERED_NIT, "The readme has no title", "README.md") + "\n"
    tests/test_factory_decisions.py:2054:        + _nit_entry(ELSEWHERE_NIT, "The changelog is terse", "CHANGELOG.md"),
    tests/test_feature_map.py:79:def test_every_fixed_term_has_an_entry() -> None:

### Call 83

Command:
    cat > /tmp/b435/board_edit.py <<'EOF'
    p='scripts/board.py'
    s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep('''    rebasing = sdlc.rebasing_branches(home)
        changes = [
            _entry(root, home, f, trunk, issues, now, history, rebasing=f.name in rebasing)
            for f in _on_board(root, rebasing)
        ]''','''    rebasing = sdlc.rebasing_branches(home)
        # Autopilot's run lock tried once a state read, at the first change it opened (435 R10).
        stall = sdlc._stall_reading(home)
        changes = [
            _entry(root, home, f, trunk, issues, now, history, rebasing=f.name in rebasing,
                   stall=stall)
            for f in _on_board(root, rebasing)
        ]  # fmt: skip''')
    rep('''    history: dict | None = None,
        rebasing: bool = False,
    ) -> dict:
        """One change's card. A file that can't be read is a `problems` line, never a crash."""''','''    history: dict | None = None,
        rebasing: bool = False,
        stall=None,
    ) -> dict:
        """One change's card. A file that can't be read is a `problems` line, never a crash. `stall`
        is the state read's `sdlc._stall_reading()`, one of its own when none is given."""''')
    rep('''    entry["spec_filled"] = "spec.md" in entry["artifacts"] and "spec.md" not in entry["unfilled"]
        # What it needs from the person''','''    entry["spec_filled"] = "spec.md" in entry["artifacts"] and "spec.md" not in entry["unfilled"]
        # A step its supervisor owes, with nothing running on it (435 R11), as `status` reads it.
        if entry["mode"] == "factory":
            entry["now"] = datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        fields = read(
            sdlc.factory_records.OWED.as_posix(),
            lambda: (stall or sdlc._stall_reading(home))(folder, entry),
            {"owed": None, "live": None, "autopilot_held": False},
        )
        entry.update(fields)
        entry["stalled"] = sdlc.stalled_of(entry)
        # What it needs from the person''')
    open(p,'w').write(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/435-flag-a-factory-change-idle-at-a-supervisor-step && python3 /tmp/b435/board_edit.py && grep -n '"change": name' scripts/board.py | head -2
Exit: 0
Output:
    445:        "change": name, "id": rec["id"], "slug": rec["slug"], "title": rec["title"],

### Call 84

Command:
    grep -n "function card\|c\.next\b\|c\.next)\|\"next\"\|class: \"next\"\|opened_by\|waits_on" scripts/board.html | head -20
Exit: 0
Output:
    561:function card(c) {
    613:      c.opened_by === "autopilot" ? h("span", { class: "badge autopilot" }, "autopilot") : null,
    628:    h("div", { class: "next" }, "next: ", h("code", {}, c.next)));
    673:    r.command ? h("div", { class: "next" }, h("code", {}, r.command)) : null);
    690:      g.command ? h("div", { class: "next" }, "as one change: ", h("code", {}, g.command)) : null,

### Call 85

Command:
    sed -n 600,632p scripts/board.html
Exit: 0
Output:
          c.opened_by === "autopilot" ? h("span", { class: "badge autopilot" }, "autopilot") : null,
          chip ? h("span", { class: "badge" }, chip) : null),
        h("div", { class: "title" }, c.title.replace(/^\d+\s*—\s*/, "") || c.slug),
        h("div", { class: "meta" }, meta),
        // A ship run by hand under way (245), only from its marker's reading.
        c.shipping ? h("div", { class: "meta" }, `shipping: ${c.shipping.step}`) : null,
        // A step of the change waiting for the machine's slots (359 R8), by either tool.
        machineWait(c.machine_wait),
        factory && c.rounds.length ? h("div", { class: "rounds" }, c.rounds.map(roundRow)) : null,
        factory && c.progress ? progressRow(c.progress) : null,
        factory && c.assumed.length ? h("div", { class: "meta" }, `${c.assumed.length} default(s) assumed`) : null,
        factory ? h("div", { class: "meta" }, money(c.cost)) : null,
        state ? h("div", { class: "state" }, state) : null,
        flags,
        needs.length ? h("div", { class: "needs" }, `needs you: ${needs.join(" · ")}`) : null,
        h("div", { class: "next" }, "next: ", h("code", {}, c.next)));
      const folds = [
        folded.length ? fold(c.change, plural(folded.length, "problem"), folded) : null,
        reasons.length > 1 ? fold(`${c.change} early`, `${plural(reasons.length, "reason")} it stopped early`, reasons) : null,
      ].filter(Boolean);

### Call 86

Command:
    cat > /tmp/b435/html_edit.py <<'EOF'
    p='scripts/board.html'
    s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep('''  { key: "landing", label: "Landing", who: "being shipped, or committed and on its way to the base" },
    ''','''  { key: "landing", label: "Landing", who: "being shipped, or committed and on its way to the base" },
      { key: "stalled", label: "Stalled", who: "a factory step its supervisor owes, with nothing running" },
    ''')
    rep('''    needs.length ? h("div", { class: "needs" }, `needs you: ${needs.join(" · ")}`) : null,
        h("div", { class: "next" }, "next: ", h("code", {}, c.next)));''','''    needs.length ? h("div", { class: "needs" }, `needs you: ${needs.join(" · ")}`) : null,
        // A step its supervisor owes, with nothing running on it (435): the step and its command.
        c.stalled ? h("div", { class: "needs" }, `stalled at ${c.stalled.step} since ${c.stalled.since.slice(11, 16)} UTC: `,
          h("code", {}, c.stalled.command)) : null,
        h("div", { class: "next" }, "next: ", h("code", {}, c.next)));''')
    open(p,'w').write(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/435-flag-a-factory-change-idle-at-a-supervisor-step && python3 /tmp/b435/html_edit.py && echo ok
Exit: 0
Output:
    ok

### Call 87

Command:
    uv run --group dev pytest -q tests/test_stalled.py tests/test_factory_sweep.py 2>&1 | tail -8
Exit: 75
Output:
    435-flag-a-factory-change-idle-at-a-supervisor-step: the machine's slots stayed short for 301.8s, so the command didn't run

### Call 88

Command:
    uv run --group dev pytest -q tests/test_stalled.py tests/test_factory_sweep.py 2>&1 | tail -8
Exit: 0
Output:
    ........................................                                 [100%]
    40 passed in 58.58s

### Call 89

Command:
    uv run --group dev pytest -q -n 1 tests/test_board.py tests/test_feature_map.py tests/test_windows.py tests/test_git_reads.py 2>&1 | tail -15
Exit: 0
Output:
    FAILED tests/test_board.py::test_the_board_and_status_read_a_landing_in_flight_alike
    FAILED tests/test_board.py::test_status_prints_the_board_states_in_order - Ty...
    FAILED tests/test_board.py::test_status_lists_a_change_closing_or_rebasing_under_landing
    FAILED tests/test_board.py::test_status_places_each_change_under_its_board_column
    FAILED tests/test_board.py::test_a_plan_change_being_specified_is_designing
    FAILED tests/test_board.py::test_status_never_loads_the_board - TypeError: 'N...
    FAILED tests/test_board.py::test_a_park_past_the_base_branchs_deadline_needs_you
    FAILED tests/test_board.py::test_status_shows_a_parked_change_under_building
    FAILED tests/test_board.py::test_status_lists_a_change_being_mended_under_building
    FAILED tests/test_board.py::test_a_ship_under_way_sits_under_landing - TypeEr...
    FAILED tests/test_board.py::test_an_approving_hold_names_its_run_on_status_and_the_board
    FAILED tests/test_feature_map.py::test_every_fixed_term_has_an_entry - Assert...
    FAILED tests/test_windows.py::test_status_prints_utf8_under_a_code_page_without_its_marks
    FAILED tests/test_git_reads.py::test_a_lock_or_a_wait_empties_the_memo - Asse...
    23 failed, 738 passed, 68 skipped in 138.42s (0:02:18)

### Call 90

Command:
    uv run --group dev pytest -q -n 1 tests/test_board.py::test_status_never_loads_the_board tests/test_git_reads.py::test_a_lock_or_a_wait_empties_the_memo 2>&1 | grep -E "^E|Error|\.py:[0-9]+" | head -30
Exit: 0
Output:
                raise AssertionError("status loaded the board")
    <path-to-clone>/.claude/worktrees/435-flag-a-factory-change-idle-at-a-supervisor-step/tests/test_board.py:3593:
    <path-to-clone>/.claude/worktrees/435-flag-a-factory-change-idle-at-a-supervisor-step/tests/test_board.py:2091: in _status
    <path-to-clone>/.claude/worktrees/435-flag-a-factory-change-idle-at-a-supervisor-step/scripts/sdlc.py:13245: in main
    E       TypeError: 'Namespace' object is not subscriptable
    <path-to-clone>/.claude/worktrees/435-flag-a-factory-change-idle-at-a-supervisor-step/scripts/sdlc.py:13057: TypeError
    E       AssertionError: a sleep with no forget right after it: ['factory.py:6061']
    E       assert ['factory.py:6061'] == []
    E
    E         Left contains one more item: 'factory.py:6061'
    E         Use -v to get more diff
    tests/test_git_reads.py:341: AssertionError
    FAILED tests/test_board.py::test_status_never_loads_the_board - TypeError: 'N...

### Call 91

Command:
    sed -n 13050,13060p scripts/sdlc.py; sed -n 6055,6064p plugins/factory/scripts/factory.py; sed -n 320,342p tests/test_git_reads.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_a_lock_or_a_wait_empties_the_memo(tmp_path) -> None:
        """385 R3: a lock taken through `_try_lock()` empties the memo, so a tip another process moved
        while it waited is read anew; and every function in the factory's scripts that sleeps empties
        it too."""
        root = _repo(tmp_path)
        fd = os.open(tmp_path / "a.lock", os.O_RDWR | os.O_CREAT, 0o644)
        try:
            with factory.git_memo():
                old = factory._git(root, "rev-parse", "HEAD")
                _git(root, "commit", "-q", "--allow-empty", "-m", "moved")
                assert factory._git(root, "rev-parse", "HEAD") == old, "the memo's, as yet"
                assert factory._try_lock(fd)
                new = factory._git(root, "rev-parse", "HEAD")
                factory._unlock(fd)
        finally:
            os.close(fd)
        assert new == _git(root, "rev-parse", "HEAD") != old
        sleeps = _unfollowed({"time.sleep"})
        assert sleeps == [], f"a sleep with no forget right after it: {sleeps}"

### Call 92

Command:
    cat > /tmp/b435/fix1.py <<'EOF'
    import re
    p='scripts/sdlc.py'
    s=open(p).read()
    start=s.index('def _stalled_changes(')
    end=s.index('def cli_status(root: Path, home: Path, args) -> int:')
    func=s[start:end]
    s=s[:start]+s[end:]
    dec=s.index('@command(\n    "status",')
    s=s[:dec]+func+s[dec:]
    open(p,'w').write(s)
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    a='''        while not (held := _try_lock(fd, forget=False)) and time.monotonic() < end:
                time.sleep(0.01)
    '''
    assert s.count(a)==1
    s=s.replace(a,'''        while not (held := _try_lock(fd, forget=False)) and time.monotonic() < end:
                time.sleep(0.01)
                _git_forget()
    ''')
    open(p,'w').write(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/435-flag-a-factory-change-idle-at-a-supervisor-step && python3 /tmp/b435/fix1.py && grep -n "def _stalled_changes" -B3 scripts/sdlc.py | head; grep -n '^@command(\n    "status"' scripts/sdlc.py; grep -n '"status",' scripts/sdlc.py | head -3
Exit: 0
Output:
    13038-        print(STATUS_TILDE)
    13039-
    13040-
    13041:def _stalled_changes(root: Path, home: Path, a: dict) -> list[dict]:
    13057:@command(
    13058|    "status",
    139:    "status", "new", "vet", "ship", "next", "undone", "bugs", "inbox-commit", "intake",
    823:_GIT_PASSED = frozenset({"status", "ls-files", "check-ignore"})
    3593:    return set((_git(checkout, "status", "--porcelain") or "").splitlines())

### Call 93

Command:
    uv run --group dev pytest -q -n 1 tests/test_feature_map.py tests/test_windows.py::test_status_prints_utf8_under_a_code_page_without_its_marks tests/test_board.py::test_the_board_and_status_read_a_landing_in_flight_alike tests/test_git_reads.py::test_a_lock_or_a_wait_empties_the_memo 2>&1 | grep -E "^E  |passed|failed" | head -30
Exit: 0
Output:
    E       AssertionError: assert ['Stalled'] == []
    E
    E         Left contains one more item: 'Stalled'
    E         Use -v to get more diff
    1 failed, 14 passed in 3.37s

### Call 94

Command:
    grep -n "\*\*\`Landing\`\|\*\*\`Needs you\`\|\*\*\`Ready\`\|factory.py\` commands\|\`land-check\`\|\*\*\`ready\`" docs/FEATURES.md | head; grep -n "def test_every_fixed_term_has_an_entry" -A40 tests/test_feature_map.py | grep -n "COMMAND\|command" | head
Exit: 0
Output:
    164:- **`Ready`**: built and checked, not yet committed. Specified: `scripts/board.html`. Depends on: `stage: test`.
    165:- **`Landing`**: committed, on its way to the base branch. Specified: `scripts/board.html`. Depends on: `stage: shipped`.
    166:- **`Needs you`**: a change waiting on the person, each card saying for what. Specified: `scripts/board.html`. Depends on: `WAIT`.

### Call 95

Command:
    sed -n 132,140p docs/FEATURES.md; grep -n "status --json\|/sdlc:status\`\*\*" docs/FEATURES.md | head -5; grep -n "def test_every_fixed_term_has_an_entry" -A30 tests/test_feature_map.py | head -40
Exit: 0
Output:
    90-    """R12: every entry's `Specified:` path exists, every `Depends on:` term is another entry's,
    91-    and the graph's nodes are the `##` sections, one each."""
    92-    entries = _entries()
    93-    for term, rest in entries.items():
    94-        spec = SPECIFIED_RE.search(rest)
    95-        assert spec, f"{term}: no Specified: path"
    96-        assert (ROOT / spec[1]).exists(), f"{term}: {spec[1]} doesn't exist"
    97-        depends = DEPENDS_RE.search(rest)
    98-        assert depends, f"{term}: no Depends on:"
    99-        if depends[1] != "nothing":
    100-            named = re.findall(r"`([^`]+)`", depends[1])
    101-            assert named, f"{term}: Depends on: names no term"
    102-            assert set(named) <= set(entries) - {term}, f"{term}: {set(named) - set(entries)}"
    103-    text = _text(FEATURES)
    104-    graph = re.search(r"```mermaid\n(graph [A-Z]{2}\n.*?)```", text, re.S)
    105-    assert graph, "one Mermaid graph"
    106-    sections = re.findall(r"^## (.+)$", text, re.M)
    107-    assert sorted(NODE_RE.findall(graph[1])) == sorted(sections)
    108-
    109-

### Call 96

Command:
    grep -n "^## \|stopped\|loop_idle\|the board\`\*\*" docs/FEATURES.md | head -40
Exit: 0
Output:
    52:## Vocabulary
    80:- **`tell`**: the person's words written into a running factory change's `decisions.md` while it builds, by `factory.py tell`: a direction (`- [x] R<n> (person, direction): …`), or their answer to a finding an agent raised (`- FINDING:`)
    85:## Skills
    115:## Stages
    126:## Tiers
    132:## Impacts
    139:## Nits
    146:## Review passes
    159:## The board
    171:## Tracking documents
    186:## Trailers
    218:## The retro's figures

### Call 97

Command:
    sed -n 76,84p docs/FEATURES.md; sed -n 159,170p docs/FEATURES.md
Exit: 0
Output:
    - **`drift`**: what a newer plugin changed in a doc setup copied, told apart from what the host changed, so setup can propose a refresh. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:setup`.
    - **`worktree`**: the checkout a change is worked in, at `.claude/worktrees/NNN-slug`, so the main checkout stays clean. Overlaps: `flag:--worktree` (unevaluated). Specified: `guide/process.md`. Depends on: `change`.
    - **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Overlaps: `tool:Workflow` (unevaluated). Specified: `plugins/factory/README.md`. Depends on: `change`
    - **`parked`**: a factory change waiting on a host resource its check said is held (the base branch's `[park] exit`), with what is held, by whom, its next retry and a deadline the host can't move; past the deadline it stops for the person.
    - **`tell`**: the person's words written into a running factory change's `decisions.md` while it builds, by `factory.py tell`: a direction (`- [x] R<n> (person, direction): …`), or their answer to a finding an agent raised (`- FINDING:`). T
    - **`amend`**: the second fixed edit of an approved Tier 2 spec, beside moving a requirement to Verification: one numbered requirement added, marked `(added by D<n>)`, by `factory.py amend`, only on the person's blocking answer starting `ad
    - **`command-run`**: the wrapper each factory session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to, since agents hold per command by default: a Bash call, a heredoc or a `<` redirect included, holds an agent's slot of the machi
    - **`command-timeout`**: the `PreToolUse` hook a per-command session is given, which raises a Bash call's own `timeout` by its wait for a slot, changing nothing else and deciding no permission. Specified: `plugins/factory/README.md`. Depend

    ## The board

    - **`Planned`**: an intent, nothing built. Specified: `scripts/board.html`. Depends on: `stage: plan`.
    - **`Designing`**: a Tier 2's spec being written. Specified: `scripts/board.html`. Depends on: `stage: design`.
    - **`Building`**: code, by hand or in a factory's rounds. Specified: `scripts/board.html`. Depends on: `stage: build`.
    - **`Ready`**: built and checked, not yet committed. Specified: `scripts/board.html`. Depends on: `stage: test`.
    - **`Landing`**: committed, on its way to the base branch. Specified: `scripts/board.html`. Depends on: `stage: shipped`.
    - **`Needs you`**: a change waiting on the person, each card saying for what. Specified: `scripts/board.html`. Depends on: `WAIT`.
    - **`card`**: one change in its column: tier, stage, next command and what it needs. Specified: `scripts/board.py`. Depends on: `change`.
    - **`step track`**: a factory run's round as a row of its steps, the current one timed. Specified: `scripts/board.html`. Depends on: `factory`.
    - **`drawer`**: the panel a card opens, showing every file in the change's folder. Specified: `scripts/board.html`. Depends on: `card`.

### Call 98

Command:
    cat > /tmp/b435/features_edit.py <<'EOF'
    p='docs/FEATURES.md'
    s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    a='''- **`command-timeout`**: the `PreToolUse` hook'''
    i=s.index(a); j=s.index('\n', i)
    s=s[:j+1]+'''- **`sweep`**: `factory.py sweep`, the read-only reading of each factory change at `stage: build`: the step its supervisor would take now, whose step that is, whether an `agent`, `gate`, `check` or `precheck` is running on it (its busy lock), and since when it has been idle (`runs/owed.md`, which each factory command writes as it ends); stalled when the step is the supervisor's, nothing runs and it has been idle more than ten minutes. The build skill reads it after a context summary. Specified: `plugins/factory/README.md`. Depends on: `factory`.
    '''+s[j+1:]
    rep('''- **`Needs you`**: a change waiting on the person''','''- **`Stalled`**: a factory change idle at a step only its supervisor takes, nothing running on it for more than ten minutes, naming the step and `/sdlc-factory:build NNN`, which takes it. Specified: `scripts/board.html`. Depends on: `sweep`, `stage: build`.
    - **`Needs you`**: a change waiting on the person''')
    open(p,'w').write(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/435-flag-a-factory-change-idle-at-a-supervisor-step && python3 /tmp/b435/features_edit.py && echo ok
Exit: 0
Output:
    ok

### Call 99

Command:
    uv run --group dev pytest -q -n 1 tests/test_board.py tests/test_feature_map.py tests/test_windows.py tests/test_git_reads.py 2>&1 | tail -6
Exit: 0
Output:
    tests/test_board.py:3212: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_status_records_only_gain_keys - AssertionErr...
    FAILED tests/test_board.py::test_the_columns_name_the_state_of_the_work - Ass...
    2 failed, 759 passed, 68 skipped in 119.76s (0:01:59)

### Call 100

Command:
    uv run --group dev pytest -q -n 1 tests/test_board.py::test_status_records_only_gain_keys tests/test_board.py::test_the_columns_name_the_state_of_the_work 2>&1 | grep -E "^E  " | head -20; grep -n "def test_status_records_only_gain_keys" -A30 tests/test_board.py | head -45
Exit: 0
Output:
    2163-        assert isinstance(rec["needs"], list) and isinstance(rec["answered"], bool)
    2164-
    2165-
    2166-@pytest.mark.portable
    2167-def test_status_reads_a_malformed_open_line_as_a_problem(repo, monkeypatch, capsys) -> None:
    2168-    """R6 in status: the escalation stays the person's."""
    2169-    folder = _escalated(repo, "041-esc-garbled", "test", commit=["src/garbled.py"])
    2170-    _write(folder / "decisions.md", TICKED + "- [ ] D3 which store, blocking?\n")
    2171-    out, a = _status(repo, monkeypatch, capsys)
    2172-    rec = next(r for r in a["open"] if r["id"] == "041")
    2173-    line = "decisions.md: an open line that doesn't read as a decision"
    2174-    assert rec["needs"] == [f"fix: {line}"] and rec["answered"] is False
    2175-    assert f"{' ' * 30}needs you: fix: {line}" in out
    2176-
    2177-
    2178-@pytest.mark.portable
    2179-def test_a_needs_card_names_what_it_needs() -> None:
    2180-    """R10: a line above `next:` names the needs, and an answered escalation is badged, as text."""
    2181-    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    2182-    _, script = _page_parts()

### Call 101

Command:
    grep -n "def test_the_columns_name_the_state_of_the_work" -A25 tests/test_board.py
Exit: 0
Output:
    3214-        ("ready", "Ready"), ("landing", "Landing"), ("needs-you", "Needs you"),
    3215-    ]  # fmt: skip
    3216-
    3217-
    3218-@pytest.mark.portable
    3219-def test_the_boards_problem_words_are_the_factorys(tmp_path) -> None:
    3220-    """145 R27: a reply or a decision with no answer the script reads is worded on the card as
    3221-    the factory words it: the board's copies, pinned."""
    3222-    assert sdlc.factory_records.NO_DECISION == factory.NO_DECISION
    3223-    assert sdlc.factory_records.no_verdict(2, "code") == factory._no_verdict(2, "code")
    3224-    assert sdlc.factory_records.no_verdict(1, "test", "land") == factory._no_verdict(
    3225-        1, "test", "land"
    3226-    )
    3227-    assert "holds no VERDICT: PASS or VERDICT: CHANGES the script reads" in factory._no_verdict(
    3228-        1, "code"
    3229-    )
    3230-    assert factory.NO_DECISION == (
    3231-        "decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or "
    3232-        "the only answer it gives)"
    3233-    )

### Call 102

Command:
    cat > /tmp/b435/tb_edit.py <<'EOF'
    p='tests/test_board.py'
    s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep('''    """145 R17: the page's columns, keyed as `column()` returns them."""''','''    """145 R17: the page's columns, keyed as `column()` returns them; 435 R11 adds Stalled."""''')
    rep('''        ("ready", "Ready"), ("landing", "Landing"), ("needs-you", "Needs you"),
        ]  # fmt: skip''','''        ("ready", "Ready"), ("landing", "Landing"), ("stalled", "Stalled"),
            ("needs-you", "Needs you"),
        ]  # fmt: skip''')
    rep('''        gained = {"needs", "answered", "column", "mend_running"}''','''        # 435 R11: whether it is stalled at a step its supervisor owes.
            gained = {"needs", "answered", "column", "mend_running", "stalled"}''')
    open(p,'w').write(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/435-flag-a-factory-change-idle-at-a-supervisor-step && python3 /tmp/b435/tb_edit.py && echo ok
Exit: 0
Output:
    ok

### Call 103

Command:
    grep -n "def _matches\|def _rule_matches\|def _covers\|fnmatch\|endswith(\" \*\")\|' \*'" tests/test_skills.py | head; grep -rn "factory.py ready" plugins/factory/skills/build/SKILL.md | head -3
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md:31:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ready *)'
    plugins/factory/skills/build/SKILL.md:964:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ready

### Call 104

Command:
    grep -n "^\*\*\|^1\. \*\*\|run_in_background" plugins/factory/skills/build/SKILL.md | sed -n 1,60p | awk -F: '$1>560 && $1<660'
Exit: 0
Output:
    619:`run_in_background`; when it exits, read its JSON (`to`, the file it wrote, or `problem`) and take
    623:1. **Build.**

### Call 105

Command:
    sed -n 604,624p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    ```

    It refuses a park still within its deadline; a refusal is reported, and the run goes on to step 2,
    which reads the park as it stands. **On a rerun whose `start` gave `reask`,** the yes approved
    asking each of its `roles` afresh: after the yes and before step 2, run one for each role, in the
    background, all together, then go to step 2 once each has exited:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task reask --role <a role in reask>
    ```

    Each is a fresh session of that role, told its own task for the round and what the script found
    in its last reply, and its reply is written over the old one. It refuses, running nothing, a role
    `verdicts` no longer names; a refusal or a `problem` is reported, and step 2 reads the run as it
    stands. Never run a reask `start` didn't show. Every `factory.py agent` call below runs with
    `run_in_background`; when it exits, read its JSON (`to`, the file it wrote, or `problem`) and take
    the next step for that change. A `note` in it is said to the person once, in its one line, and
    stops nothing. A `problem` is a stop, reported for that change alone.

    1. **Build.**

### Call 106

Command:
    cat > /tmp/b435/skill_edit.py <<'EOF'
    p='plugins/factory/skills/build/SKILL.md'
    s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep('''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ready *)'
    ''','''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ready *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep *)'
    ''')
    rep('''the next step for that change. A `note` in it is said to the person once, in its one line, and
    stops nothing. A `problem` is a stop, reported for that change alone.

    1. **Build.**''','''the next step for that change. A `note` in it is said to the person once, in its one line, and
    stops nothing. A `problem` is a stop, reported for that change alone.

    **After a context summary, and before answering "what's next",** read the sweep: an exit you
    were woken for may have been summarised away, and nothing else would take its step.

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep
    ```

    It lists each change at `stage: build` with the step its supervisor owes (`next`), whose step
    it is (`owed`), whether an agent, gate, check or precheck is running on it (`live`) and since when
    it has been idle (`idle_since`), and writes nothing. For each change it lists `stalled: true`,
    read `verdicts` for it (step 2), and take the step `verdicts` names; a change whose step is
    running, the person's, or still within its minutes is left as it is.

    1. **Build.**''')
    open(p,'w').write(s)

    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    rep('''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'
    ''','''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep *)'
    ''')
    open(p,'w').write(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/435-flag-a-factory-change-idle-at-a-supervisor-step && python3 /tmp/b435/skill_edit.py && echo ok; grep -n "Resuming" plugins/factory/skills/land/SKILL.md | head
Exit: 0
Output:
    ok
    62:*Resuming*); a second train is refused while one is under way. A reading with `running: true` is a
    347:### Resuming

### Call 107

Command:
    sed -n 347,395p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    - `reask`: a landing reply from each role in the reading's `verdict`'s `reask` still won't read
      after its one mend. Show the stop's reason, then ask the person with `AskUserQuestion`, `header`
      the skill's name, three answers in this order: `ask it afresh` (one fresh session of each role,
      a paid run), `leave <NNN> out` and `stop the train`. Nothing is written before the answer, and
      dismissed or empty runs nothing. Then run only the chosen one: `ask it afresh`, once for each
      role, in the background, all together, behind the harness's prompt (a paid run, so no rule
      grants it):
      `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task land-reask --role <a role in reask>`;
      `leave <NNN> out`, the `train --eject <NNN>` above; `stop the train`, the `train --stop` above,
      then Step 4 without the loop. A reply that still won't read after its reask stops the landing
      round, and the loop leaves the change out, naming `/sdlc:ship` as the way to land it.
    - `accept` (checks not cleared: show the person the stop's reason, which names each command), or
      a `commit` whose `before` names `accept` or `cases`: run `factory.py accept <NNN>` (or `cases
      <NNN>`) as above, behind the harness's prompt; the cases never run again once run, since each
      run is paid.
    - anything else: the loop takes it.

    Then `train --run` with `run_in_background`, as above.

    ## Step 4 — Report and stop

### Call 108

Command:
    cat > /tmp/b435/land_edit.py <<'EOF'
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    a='''- anything else: the loop takes it.

    Then `train --run` with `run_in_background`, as above.
    '''
    assert s.count(a)==1
    s=s.replace(a, a+'''
    **After a context summary, and before answering "what's next",** read the train again (Step 0's
    `train`) and the sweep: the loop's exit may have been summarised away. A train under way whose
    loop isn't running (`running` false) is resumed as above.

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep
    ```

    It lists each change still at `stage: build`, never a landing's, and writes nothing. For each
    change it lists `stalled: true`, its build's supervisor owes the step it names: say so, and that
    `/sdlc-factory:build <NNN>` reads `verdicts` for it and takes the step `verdicts` names. This
    skill takes no build step.
    ''')
    open(p,'w').write(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/435-flag-a-factory-change-idle-at-a-supervisor-step && python3 /tmp/b435/land_edit.py && echo ok
Exit: 0
Output:
    ok

### Call 109

Command:
    sed -n 822,832p docs/REFERENCE.md; sed -n 900,960p docs/REFERENCE.md
Exit: 0
Output:
    finds (a reply that isn't a review, a findings file that won't read) is on the board alone, and
    that change is under its stage's state in `status`.

    **The board.** `/sdlc:dashboard` runs `sdlc.py board [--port N]` (5170 unless named), which serves
    the same open changes as a live page on `127.0.0.1` until it is stopped, in columns that name the
    state of the work, the same for a change built by hand or by the factory: **Planned** (an intent,
    nothing built), **Designing** (a Tier 2's spec, a factory change at `stage: plan` included while
    its spec-writer runs or its draft waits for the yes, its `stage:` untouched), **Building** (code
    being written, by hand or in the factory's rounds), **Ready** (built and checked, nothing committed:
    a factory change the approver called READY or whose escalation is answered, or a change built by
    hand whose review is written or whose gate is green), **Landing** (being shipped by hand, or
    committed and on its way to the base branch: shipped or dropped and waiting on close, or a factory
    landing or train in flight), and **Needs you** for one with a file that won't read, at any stage, or
    whatever else it needs from the person, each card naming it on a `needs you:` line (the texts
    `/sdlc:status`'s `■ Needs you` gives, above): a run that stopped or a blocking decision at `build`,
    an ESCALATE at `test` while its ledger holds an unticked line, a look is unacknowledged (its
    reconsider note's among them), a gate reason isn't green, or it holds no decision at all, an open
    finding at `build` or `test` (`read finding D<n>`), a READY change's included, which is then in
    Needs you rather than Ready until the person ticks it, a landing that stopped, before its commit
    or after, and a written spec waiting on its approval. Each card's

### Call 110

Command:
    cat > /tmp/b435/ref_edit.py <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep('''lists each shipped or dropped change waiting on close, a stopped rebase's included, on a `→
    /sdlc:close NNN` line, and a factory landing in flight on its change's line.
    ''','''lists each shipped or dropped change waiting on close, a stopped rebase's included, on a `→
    /sdlc:close NNN` line, and a factory landing in flight on its change's line.

    `■ Stalled`, just above Needs you and printed only when it holds a change, lists each factory
    change at `build` left idle at a step only its supervisor takes: its line, and under it `stalled at
    <step> since HH:MM UTC: /sdlc-factory:build NNN`, the command that reads the run again and takes
    the step. A change is stalled when the last factory command to end on it (`runs/owed.md`, which
    each `agent`, `gate`, `check`, `precheck`, `tell`, `move`, `amend`, `upgrade`, `restart`, `park`
    and `verdicts --record` writes as it ends) named a step that is the supervisor's (never a decision,
    a written spec awaiting its yes, a park, or a stop already recorded for the person), no `agent`,
    `gate`, `check` or `precheck` holds its busy lock in the git common dir, and more than ten minutes
    have passed since that record. A READY decision never handed back is stalled at `handback`. A live
    step is never stalled: what can't be told (no git common dir) is left under Building. A change
    autopilot opened is its loop's while that loop runs, and never stalled then. `status --json` gives
    every open change, under `changes`, its `change`, `stage` and `stalled`: an object (`step`,
    `round`, `since`, `by`, `command`) or null. `status` reads the record and tries the locks
    read-only, writing nothing and running no `factory.py`.
    ''')
    rep('''landing or train in flight), and **Needs you** for one with a file that won't read, at any stage, or''','''landing or train in flight), **Stalled** (a factory change at `build` idle more than ten minutes at
    a step its supervisor owes, with nothing running on it, its card naming the step and
    `/sdlc-factory:build NNN`, by the rule `■ Stalled` reads, above), and **Needs you** for one with a
    file that won't read, at any stage, or''')
    open(p,'w').write(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/435-flag-a-factory-change-idle-at-a-supervisor-step && python3 /tmp/b435/ref_edit.py && echo ok
Exit: 0
Output:
    ok

### Call 111

Command:
    grep -rn "sixth\|six columns\|6 columns" docs/ scripts/ plugins/factory/README.md README.md skills/ 2>/dev/null | head
Exit: 0
Output:
    docs/REFERENCE.md:926:`status` ends with `■ Needs you`, the board's sixth column: each change waiting on the person, its
    scripts/sdlc.py:13024:    # Last, so the answer to "what needs me?" is the line the eye ends on: the board's sixth state.
    skills/status/SKILL.md:59:**`■ Needs you` is the last section**, the board's sixth state: each change waiting on the person,

### Call 112

Command:
    sed -i '' -e 's/the board.s sixth column: each change/the board'"'"'s last column: each change/' docs/REFERENCE.md && sed -i '' -e 's/the line the eye ends on: the board.s sixth state\./the line the eye ends on: the board'"'"'s last state./' scripts/sdlc.py && sed -n 55,66p skills/status/SKILL.md && rm -f docs/REFERENCE.md-e scripts/sdlc.py-e; git status --short
Exit: 0
Output:
    or `nothing`. It is the answer to "what needs me?": quote it, never re-derive it from the lines
    above. An escalated change it leaves out has had every question answered and is ready to land.

    **`■ Next up` is what comes after the open changes**, so you never need `.sdlc/work/inbox.md`, the nits
    register or the direction doc to answer "what's next". The script collects candidates from them
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.html
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_modules.py
    ?? .sdlc/work/435-flag-a-factory-change-idle-at-a-supervisor-step/
    ?? tests/test_factory_sweep.py
    ?? tests/test_stalled.py
    [This command modified 2 files you've previously read: scripts/sdlc.py, docs/REFERENCE.md. Call Read before editing.]

### Call 113

Command:
    uv run --quiet --script scripts/sdlc.py accept 435
Exit: 0
Output:
          "command": "for f in plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md; do grep -q 'scripts/factory.py sweep$' \"$f\" && tr -s '[:space:]' ' ' < \"$f\" | grep -qF 'After a context summary, and before answering
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "Docs name the stalled reading",
          "command": "grep -qF '■ Stalled' docs/REFERENCE.md && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '`status --json` gives every open change, under `changes`' && grep -qF 'runs/owed.md' plugins/factory/README.md && grep -qF 'sd
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 114

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py scripts/sdlc.py scripts/board.py scripts/factory_records.py tests/test_factory_sweep.py tests/test_stalled.py tests/test_board.py tests/test_modules.py && uv run --group dev ruff check .
Exit: 1
Output:
        |
    229 |     "urgent", "restart", "upgrade", "move", "precheck",
    230 |     "agent", "sdlc-path", "land-check", "land", "resolve", "train", "land-verdicts", "accept",
    231 |     "cases", "land-fix", "ready", "sweep", "escapes", "report-dir", "score", "slice", "answer", "autopilot",
        |                                                                                                     ^^^^^^^^
    232 | )  # fmt: skip
        |

    E501 Line too long (101 > 100)
        --> scripts/sdlc.py:7348:101
         |
    7346 |     at `build`, an escalation not yet cleared at `test`, a stopped landing, a written spec whose
    7347 |     stage never moved), since a factory signal counts only at the stage it belongs to; Stalled for
    7348 |     a factory change idle at a step its supervisor owes (`stalled`, `stalled_of()`, 435); Landing for
         |                                                                                                     ^
    7349 |     a change committed and on its way (shipped or dropped and waiting on close, whatever the
    7350 |     factory's files still say, or a factory landing in flight at `test`, `in_flight` from
         |

    Found 2 errors.

### Call 115

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    E501 Line too long (104 > 100)
        --> scripts/sdlc.py:7349:101
         |
    7347 |     stage never moved), since a factory signal counts only at the stage it belongs to; Stalled
    7348 |     for a factory change idle at a step its supervisor owes (`stalled`, `stalled_of()`, 435);
    7349 |     Landing for a change committed and on its way (shipped or dropped and waiting on close, whatever the
         |                                                                                                     ^^^^
    7350 |     factory's files still say, or a factory landing in flight at `test`, `in_flight` from
    7351 |     `factory_records.landing()`), or being shipped by hand (`shipping`, `shipping_of()`); Ready
         |

    Found 1 error.

### Call 116

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    E501 Line too long (102 > 100)
        --> scripts/sdlc.py:7350:101
         |
    7348 |     for a factory change idle at a step its supervisor owes (`stalled`, `stalled_of()`, 435);
    7349 |     Landing for a change committed and on its way (shipped or dropped and waiting on close,
    7350 |     whatever the factory's files still say, or a factory landing in flight at `test`, `in_flight` from
         |                                                                                                     ^^
    7351 |     `factory_records.landing()`), or being shipped by hand (`shipping`, `shipping_of()`); Ready
    7352 |     for a factory change at `test` the approver called READY, or whose escalation is answered,
         |

    Found 1 error.

### Call 117

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    409 files already formatted

### Call 118

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 435 > /tmp/b435/check1.log 2>&1; echo "exit $?"; tail -40 /tmp/b435/check1.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bcfc7fucs. Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-435-flag-a-factory-change-idle-at-a-supervisor-step/2ccb6bcb-31f0-4ab7-8862-5a05

### Call 119

Command:
    for i in $(seq 170); do grep -q "^exit " /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-435-flag-a-factory-change-idle-at-a-supervisor-step/2ccb6bcb-31f0-4ab7-8862-5a050e6a5df7/tasks/bcfc7fucs.output 2>/dev/null && break; sleep 5; done; tail -30 /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-435-flag-a-factory-change-idle-at-a-supervisor-step/2ccb6bcb-31f0-4ab7-8862-5a050e6a5df7/tasks/bcfc7fucs.output
Exit: 75
Output:
    435-flag-a-factory-change-idle-at-a-supervisor-step: the machine's slots stayed short for 301.6s, so the command didn't run

### Call 120

Command:
    grep -E "FAILED|passed|failed|^exit|Error" /tmp/b435/check1.log | head -20
Exit: 0
Output:
    All checks passed!
    tests/test_skills.py:1965: AssertionError
    FAILED tests/test_skills.py::test_land_runs_the_train_unattended - assert ['B...
    1 failed, 6608 passed, 76 skipped in 507.95s (0:08:27)

### Call 121

Command:
    grep -n "def test_land_runs_the_train_unattended" -A40 tests/test_skills.py | sed -n 1,50p; grep -B5 "test_skills.py:1965" /tmp/b435/check1.log | head; grep -n "^E " /tmp/b435/check1.log | head
Exit: 0
Output:
    1990-    (Step 2), and its way on is `/sdlc-factory:land <NNN>` answered `yes, with a change` (Step 3's
    1991-    *Resuming* and Step 4), `/sdlc:ship` only where the reason says `ship it by hand`. One WAIT
    1992-    still; the README says the same."""
    1993-    land = frontmatter.load(BY_ID["sdlc-factory:land"]).content
    1994-    step = {
    1995-        k: " ".join(land.split(f"## Step {k}")[1].split("\n## ")[0].split()) for k in (1, 2, 3, 4)
    1996-    }
    1997-    assert "`kept`" in step[1] and "`offer`" in step[1], step[1]
    1998-    assert "its `offer`" in step[2] and "accept as written or edit" in step[2], step[2]
    E
    E         At index 3 diff: 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep *)' != 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'
    E         Left contains one more item: 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'
    E         Use -v to get more diff

    tests/test_skills.py:1965: AssertionError
    113:E       assert ['Bash(uv run....py train *)'] == ['Bash(uv run....py train *)']
    114:E
    115:E         At index 3 diff: 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep *)' != 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'
    116:E         Left contains one more item: 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'
    117:E         Use -v to get more diff

### Call 122

Command:
    uv run --group dev pytest -q tests/test_skills.py
Exit: 0
Output:
    ........................................................................ [ 13%]
    ........................................................................ [ 26%]
    ........................................................................ [ 39%]
    ........................................................................ [ 52%]
    ........................................................................ [ 65%]
    ........................................................................ [ 78%]
    ........................................................................ [ 92%]
    ...........................................                              [100%]
    547 passed in 3.22s

### Call 123

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_sweep.py tests/test_stalled.py tests/test_modules.py tests/test_board.py tests/test_feature_map.py tests/test_windows.py tests/test_git_reads.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  7%]
    ........................................................................ [ 14%]
    ........................................................................ [ 21%]
    ...................................................sss.........ss....... [ 28%]
    ...........................s.sssssssss..s.......................s....... [ 35%]
    ...............................ss.........ss.....s.........ss........... [ 42%]
    ...ss......sssssssss..s................sssss.ss..s......sss..s.....sss.. [ 49%]
    s....sss..s...sss..s..sss..s..ss..s..s.................................. [ 56%]
    ........................................................................ [ 63%]
    ........................................................................ [ 70%]
    ........................................................................ [ 77%]
    ........................................................................ [ 84%]
    ........................................................................ [ 91%]
    ........................................................................ [ 98%]
    ...........                                                              [100%]
    951 passed, 68 skipped in 188.99s (0:03:08)

### Call 124

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
        --> tests/test_skills.py:1967:28
         |
    1966 |         # 435 R13: and `sweep`, read after a context summary.
         -         f"{prefix}{cmd} *)" for cmd in ("config", "sdlc-path", "land-check", "train", "sweep")
    1967 +         f"{prefix}{cmd} *)"
    1968 +         for cmd in ("config", "sdlc-path", "land-check", "train", "sweep")
    1969 |     )
         |

    1 file would be reformatted, 408 files already formatted

### Call 125

Command:
    uv run --quiet --script scripts/sdlc.py accept 435
Exit: 0
Output:
          "command": "for f in plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md; do grep -q 'scripts/factory.py sweep$' \"$f\" && tr -s '[:space:]' ' ' < \"$f\" | grep -qF 'After a context summary, and before answering
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "Docs name the stalled reading",
          "command": "grep -qF '■ Stalled' docs/REFERENCE.md && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '`status --json` gives every open change, under `changes`' && grep -qF 'runs/owed.md' plugins/factory/README.md && grep -qF 'sd
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 126

Command:
    uv run --group dev ruff format tests/test_skills.py
Exit: 0
Output:
    1 file reformatted
    [This command modified 1 file you've previously read: tests/test_skills.py. Call Read before editing.]

### Call 127

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    409 files already formatted

### Call 128

Command:
    uv run --group dev pytest -q tests/test_skills.py
Exit: 0
Output:
    ........................................................................ [ 13%]
    ........................................................................ [ 26%]
    ........................................................................ [ 39%]
    ........................................................................ [ 52%]
    ........................................................................ [ 65%]
    ........................................................................ [ 78%]
    ........................................................................ [ 92%]
    ...........................................                              [100%]
    547 passed in 3.21s

