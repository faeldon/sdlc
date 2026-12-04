# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 575f7c5b-2f9d-4562-adfe-3ba79bbad035
Task: build

### Call 1

Command:
    ls .sdlc/work/246-own-files-and-readable-escalations/ && cat .sdlc/work/246-own-files-and-readable-escalations/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ```

    Healthy: all pass. Run against today's code, R2's, R9's and R12's tests fail the way the bugs
    describe: the stray file is staged, the reason list is empty, and `verdicts` says `done`.

    The person's own checks, none of them a requirement's check:

    - Run the ship skill's cases with `uv run --quiet --script scripts/sdlc.py run-cases`. It is a paid
      run, and its result goes on `findings.md`'s `Skill evals:` line.
    - A manual pass: in a scratch change's worktree, write `tool.lock` and run `/sdlc:ship`. Step 0
      should name `tool.lock`. Answering that it is set apart passes `--leave tool.lock`, and
      `git status --short` afterwards shows it unstaged, as `?? tool.lock`.
    - A manual pass on a factory change: write a stray file after its last build, land the change, and
      check that `left` in the landing's output names the file and the commit's file list doesn't hold
      it.

    ?? .sdlc/work/246-own-files-and-readable-escalations/
    5741041 Drop 247-guard-factory-code-for-autopilot
    62e29f4 Record why 247-guard-factory-code-for-autopilot was dropped
    d570c77 File 2026-12-04-23

### Call 2

Command:
    ls .sdlc/work/246-own-files-and-readable-escalations/runs; grep -n "_stage_change\|STATE_FILES\|def _status_entries\|def cmd_ship\|def cmd_preflight\|\"--leave\"\|args.leave" scripts/sdlc.py scripts/*.py plugins/factory/scripts/*.py | head -60
Exit: 0
Output:
    scripts/sdlc.py:4678:def _status_entries(tree: Path) -> list[tuple[str, str]]:
    scripts/sdlc.py:4761:    owned = {f".sdlc/{f}" for f in STATE_FILES}
    scripts/sdlc.py:5597:    own = (f"{work_rel(home)}/", *(f".sdlc/{name}" for name in STATE_FILES))
    scripts/sdlc.py:8558:def cmd_preflight(root: Path, ident: str) -> int:
    scripts/sdlc.py:8742:def cmd_ship_question(root: Path, ident: str, context: bool, nits: bool,
    scripts/sdlc.py:8799:def cmd_ship_preview(root: Path, ident: str) -> int:
    scripts/sdlc.py:3104:    own = (f"{work_rel(checkout)}/", *(f"{HOST_DIR}/{name}" for name in STATE_FILES))
    scripts/sdlc.py:4294:def cmd_ship(
    scripts/sdlc.py:4501:    paths, err = _stage_change(tree, leave)
    scripts/sdlc.py:4517:        "--leave", action="append", default=[], metavar="PATH",
    scripts/sdlc.py:4529:    return cmd_ship(root, args.id, args.leave, fixed, args.through)
    scripts/sdlc.py:4649:def _stage_change(tree: Path, leave: list[str] | tuple[str, ...]) -> tuple[list[str], str | None]:
    scripts/sdlc.py:4664:STATE_FILES = (LAST_ID,)
    scripts/sdlc.py:4678:def _status_entries(tree: Path) -> list[tuple[str, str]]:
    scripts/sdlc.py:4761:    owned = {f".sdlc/{f}" for f in STATE_FILES}
    scripts/sdlc.py:5597:    own = (f"{work_rel(home)}/", *(f".sdlc/{name}" for name in STATE_FILES))
    scripts/sdlc.py:8558:def cmd_preflight(root: Path, ident: str) -> int:
    scripts/sdlc.py:8742:def cmd_ship_question(root: Path, ident: str, context: bool, nits: bool,
    scripts/sdlc.py:8799:def cmd_ship_preview(root: Path, ident: str) -> int:
    plugins/factory/scripts/landing.py:1542:def _status_entries(root: Path) -> list[tuple[str, str]] | None:

### Call 3

Command:
    sed -n 4294,4800p scripts/sdlc.py
Exit: 0
Output:
        adds = [rel, *(p for p in owned if (tree / p).exists())]
        for args in (["add", "--", *adds], ["commit", "-q", "-m", f"Record why {name} was dropped"]):
            if args[0] == "commit" and _git(tree, "diff", "--cached", "--quiet") is not None:
                break  # committed by an earlier run
            err = _git_err(tree, *args)
            if err:
                report["refusals"].append(f"git {args[0]} failed: {err}")
                return emit(1)
            report["done"].append(args[0])
        return emit(0)


    @command(
        "drop",
        "stamp the change dropped and commit its folder on its branch, for close",
        arg("id", nargs="?", help="the change, e.g. 023 (default: this checkout's)"),
        arg("--check", action="store_true", help="preconditions only, write nothing"),
    )
    def cli_drop(root: Path, home: Path, args) -> int:
        return cmd_drop(root, args.id, args.check)

### Call 4

Command:
    sed -n 3090,3120p scripts/sdlc.py; echo ----; sed -n 5585,5610p scripts/sdlc.py; echo ---; sed -n 8558,8745p scripts/sdlc.py
Exit: 0
Output:
        if bugs:
            clauses.append(f"the bugs shown filed in {register}")
        issues = []
        if closing:
            issues.append(f"closing {_issues(closing)} when it lands")
        if split:
            seeds = "a seed" if len(set(split)) == 1 else "seeds"
            issues.append(f"splitting {_issues(split)} off as {seeds}")
        if issues:
            clauses.append(" and ".join(issues))
        stamped = f"{folder}/ stamped shipped"
        body = f", {', '.join(clauses)}, and {stamped}" if clauses else f", with {stamped}"
        then = "" if target == "none" else ", then update its issue"
        return f"{lead}{body}{then}? ({' / '.join(options)})", None


    def cmd_ship_question(root: Path, ident: str, context: bool, nits: bool,
                          closing: list[int], split: list[int], bugs: bool = False) -> int:  # fmt: skip
        """Print ship's WAIT question for a change, from what its Step 4 decided, its findings.md, and
        what its diff touches and CI on the base's tip (`base_ci()`), which the script reads itself so

### Call 5

Command:
    grep -n '"ship"\|_status_entries\|read_snapshot\|build_round\|_land_refused\|_commit_failed\|STATE_FILES\|\["left"\]\|"left"' plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    plugins/factory/scripts/landing.py:3056:            return _land_refused(root, folder, {}, why, _amend_plain(why, num))
    plugins/factory/scripts/landing.py:3078:            return _land_refused(root, folder, {}, why, plain)
    plugins/factory/scripts/landing.py:3096:        return _land_refused(root, folder, {}, why, plain)
    plugins/factory/scripts/landing.py:3107:        return _land_refused(root, folder, {}, why)
    plugins/factory/scripts/landing.py:3114:        p for xy, p in _status_entries(root) or []
    plugins/factory/scripts/landing.py:3129:        return _land_refused(root, folder, {}, why, plain)
    plugins/factory/scripts/landing.py:3143:        return _land_refused(root, folder, {}, why, plain)
    plugins/factory/scripts/landing.py:3157:        return _land_refused(root, folder, {}, "git status failed in the change's worktree")
    plugins/factory/scripts/landing.py:3171:        return _land_refused(root, folder, {}, why, plain)
    plugins/factory/scripts/landing.py:3208:        return _land_refused(root, folder, {}, why, plain)
    plugins/factory/scripts/factory.py:1170:def read_snapshot(folder: Path, n: int) -> dict[str, str] | None:
    plugins/factory/scripts/factory.py:1662:def build_round(folder: Path) -> int:
    plugins/factory/scripts/factory.py:2334:    return max([build_round(folder), *reviewed])
    plugins/factory/scripts/factory.py:2922:            out["next"] = "ship"
    plugins/factory/scripts/factory.py:4049:    return emit({"change": folder.name, "changed": changed, "left": left}, 1 if left else 0)
    plugins/factory/scripts/factory.py:4692:        n = build_round(folder)
    plugins/factory/scripts/factory.py:5150:    "checks", "cases", "ship", "rebase", "stack", "wait", "resolve", "fix", "gate", "recheck",
    plugins/factory/scripts/factory.py:5165:    "ship": "read the commit, then /sdlc:ship {id}",
    plugins/factory/scripts/factory.py:5173:    "ship": "An agent committed, which no agent may: read the commit, then ship it by hand with"
    plugins/factory/scripts/factory.py:6989:        left = f", left {', '.join(check['left'])}" if check.get("left") else ""

### Call 6

Command:
    sed -n 1370,1600p plugins/factory/scripts/landing.py; echo ----; sed -n 1150,1200p plugins/factory/scripts/factory.py; sed -n 1655,1680p plugins/factory/scripts/factory.py; sed -n 90,130p plugins/factory/scripts/landing.py
Exit: 0
Output:
            p.relative_to(folder).as_posix() for p in found if not factory.vouched(root, folder, p)
        )


    def _land_gate_state(root: Path, folder: Path, n: int, settled: bool = False) -> dict | None:
        """The gate on landing round `n`'s rebased change, as `_gate_state` reads a build's: None when
        the base branch names no check. `settled` reads a round already reviewed: its last attempt's
        verdict stands whatever `HEAD` is now, which the landing's own record and later rebases move.
        In a train, the tip's PASS covers every change stacked under it (`train_names()`)."""
        base = factory._base(root)
        command = factory._base_check(root, base) if base else None
        if command is None:
            return None
        # In a train the tip's gate stands in for each change's own: a PASS on a commit that has the
        # change's stacked commit as an ancestor gated this change as it stands in the stack.
        named = train_names(root, folder)
        if named is not None:
            state, mine = named
            stacked = mine.get("stacked")
            for g in reversed(state["gates"]):

### Call 7

Command:
    grep -n "def write_snapshot\|def _snapshot\|snapshot_path(" plugins/factory/scripts/*.py | head; grep -n "^LAST_ID\|^HOST_DIR" scripts/sdlc.py; grep -n "REASON_RE\|ESCALATED_RE\|def escalation_reasons\|def approver_weighing\|NO_DECISION\b\|UNCARRIED\|def uncarried" plugins/factory/scripts/*.py scripts/factory_records.py | head -50
Exit: 0
Output:
    917:LAST_ID = "last-id"
    plugins/factory/scripts/run_state.py:81:def uncarried_text(ident: str, why: str) -> str:
    plugins/factory/scripts/run_state.py:83:    return f"{factory.UNCARRIED}: {ident}: {why}"
    plugins/factory/scripts/run_state.py:86:def uncarried(
    plugins/factory/scripts/run_state.py:216:        mendable["approver"] = [factory.NO_DECISION]
    plugins/factory/scripts/factory.py:431:ESCALATED_RE = re.compile(r"^\s*- ESCALATED:\s*(D\d+):\s*(.+?)\s*$")
    plugins/factory/scripts/factory.py:436:REASON_RE = re.compile(r"^\s*- ESCALATED:\s*([^\s:]+):\s*(.+?)\s*$")
    plugins/factory/scripts/factory.py:2140:NO_DECISION = (
    plugins/factory/scripts/factory.py:2157:        return None, NO_DECISION
    plugins/factory/scripts/factory.py:2504:def approver_weighing(
    plugins/factory/scripts/factory.py:2522:        elif (m := ESCALATED_RE.match(line)) and m.group(1) not in escalated:
    plugins/factory/scripts/factory.py:2528:def escalation_reasons(folder: Path) -> list[dict]:
    plugins/factory/scripts/factory.py:2537:        m = REASON_RE.match(line)
    plugins/factory/scripts/factory.py:2607:UNCARRIED = "decision.md is READY on an open default it may not carry to the landing"
    plugins/factory/scripts/factory.py:6008:        carried = [p[len(UNCARRIED) + 2 :] for p in state["problems"] if p.startswith(UNCARRIED)]
    scripts/factory_records.py:69:REASON_RE = re.compile(r"^\s*- ESCALATED:\s*([^\s:]+):\s*(.+?)\s*$")
    scripts/factory_records.py:96:# and `NO_DECISION` word it.
    scripts/factory_records.py:97:NO_DECISION = (
    scripts/factory_records.py:435:        m = REASON_RE.match(line)
    scripts/factory_records.py:549:            problems.append(NO_DECISION)

### Call 8

Command:
    sed -n 420,440p plugins/factory/scripts/factory.py; sed -n 2130,2160p plugins/factory/scripts/factory.py; sed -n 2495,2615p plugins/factory/scripts/factory.py; sed -n 3605,3625p plugins/factory/scripts/factory.py
Exit: 0
Output:
        folder, never a commit, a stash or anything under `.git/`."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        if n < 1:
            return emit({"refusals": ["a round is 1 or more"]}, 1)
        base = _base(root)
        if base is None:
            return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
        lines = [f"{digest}  {p}\n" for p, digest in _tree_hashes(root, base).items()]
        path = snapshot_path(folder, n)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(lines), encoding="utf-8", newline="\n")
        rel = path.relative_to(root).as_posix()
        return emit({"change": folder.name, "snapshot": rel, "paths": len(lines)})


    @command(
        "snapshot",
        "hash what a round's build left, for the next",

### Call 9

Command:
    sed -n 1,330p plugins/factory/scripts/run_state.py
Exit: 0
Output:
                    f"{d['id']} moves {req} to Verification, but spec.md's ## Requirements {held}: "
                    "edit spec.md by hand, then rerun"
                )
            elif not found[0]["moved"] and moving is None:
                moving = {"decision": d["id"], "requirement": req}
        return moving, problems


    def park_problem(park: dict) -> str:
        """The problem a park past its deadline is, naming what it waited on and who held it."""
        return (
            f"parked past its deadline {park['deadline']}: {park['resource']} is still held by "
            f"{park['holder']} after {park['attempts']} attempts"
        )


    def _park_state(
        root: Path, folder: Path, cfg: dict, built: int, waiting: bool, now: datetime
    ) -> tuple[dict | None, str | None, bool]:
        """The park in front of round `built`'s gate (222 R6, R8), as `(park, problem, stale)`: no

### Call 10

Command:
    sed -n 5985,6040p plugins/factory/scripts/factory.py; grep -n "RECONSIDER =" plugins/factory/scripts/factory.py; ls plugins/factory/prompts 2>/dev/null || ls plugins/factory
Exit: 0
Output:
            f"only the builder and {', '.join(RUNS_THE_CHANGE)} owe evidence; a reviewer, the approver "
            "and the arbiter are mended to answer in their shape"
    306:RECONSIDER = "## Reconsider the approach"
    approve.md
    arbitrate.md
    autopilot.md
    build.md
    common.md
    decided.md
    fix.md
    land-arbitrate.md
    land-checks.md
    land-fix.md
    land-review.md
    mend.md
    resolve.md
    review.md
    rework.md
    spec.md
    train-resolve.md

### Call 11

Command:
    cat plugins/factory/prompts/mend.md; grep -n "def prompt_part" -A25 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    5361-    if isinstance(parts, str):
    5362-        raise ValueError(parts)
    5363-    if values.keys() != PROMPT_PARTS[name][key]:
    5364-        raise ValueError(f"prompts/{name}.md, part {key}: filled with {sorted(values)}")
    5365-    return Template(parts[key]).substitute({k: str(v) for k, v in values.items()})
    5366-
    5367-
    5368-# The person's words for a revised spec draft, written to `decisions.md` before the run's gate:
    5369-# the only way free text reaches an agent session, never through a shell argument.
    5370-REVISION_RE = re.compile(r"^- \[x\] (R\d+) \(person, revise\): (.+?)\s*$")
    5371-
    5372-
    5373-def read_revision(folder: Path, ident: str) -> str | None:
    5374-    """The person's words for revision `ident` (`R1`) in `decisions.md`, or None."""
    5375-    path = folder / "decisions.md"
    5376-    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
    5377-        m = REVISION_RE.match(line)
    5378-        if m and m.group(1) == ident:
    5379-            return m.group(2)
    5380-    return None

### Call 12

Command:
    grep -n "PROMPT_PARTS" plugins/factory/scripts/factory.py | head -3; grep -n '"mend":' -A8 plugins/factory/scripts/factory.py | head -14; sed -n 60,75p scripts/factory_records.py; sed -n 420,450p scripts/factory_records.py; grep -n "REASON_RE\|def reasons" tests/*.py scripts/factory_records.py | head
Exit: 0
Output:
                continue
            word, text = m.group(1), m.group(2)
            if word in REASON_KINDS:
                found.append({"kind": word, "text": text})
            else:
                found.append({"kind": "look", "text": f"{word}: {text}"})
        return found


    def reading(folder: Path) -> dict:
        """What `needs_of()` reads from a factory run's folder, as the board reads it: the approver's
        decision, whether it asks to reconsider the approach, the ledger's open blocking (`pending`)
        and default (`assumed`) decisions, its count of decision lines (a default the approver settled
        is none: it is no answer of the person's; a `look` line is none either), and `problems`: an
    tests/test_modules.py:490:    "VERDICT_RE", "DECISION_RE", "CHANGE_RE", "LEDGER_RE", "REASON_RE", "LOOK_SOURCE_RE",
    tests/test_modules.py:529:        "VERDICT_RE", "DECISION_RE", "CHANGE_RE", "LEDGER_RE", "REASON_RE", "LOOK_SOURCE_RE",
    tests/test_metrics.py:1286:    for name in ("REASON_RE", "LOOK_SOURCE_RE"):
    scripts/factory_records.py:69:REASON_RE = re.compile(r"^\s*- ESCALATED:\s*([^\s:]+):\s*(.+?)\s*$")
    scripts/factory_records.py:430:def reasons(lines: list[str]) -> list[dict]:
    scripts/factory_records.py:435:        m = REASON_RE.match(line)

### Call 13

Command:
    sed -n 480,560p tests/test_modules.py; sed -n 1270,1320p tests/test_metrics.py
Exit: 0
Output:
    def test_a_superseded_default_is_counted_but_not_open(tmp_path: Path) -> None:
        """105 R8: `_factory_files()` reads a superseded line, ticked by `decisions`, as no open
        default, with no edit to its copy of the ledger's pattern; `defaults` still counts it."""

        def git(*args: str) -> None:
            subprocess.run(["git", "-C", str(tmp_path), *args], check=True, capture_output=True)

        spec = importlib.util.spec_from_file_location("sdlc_superseded", ROOT / "scripts" / "sdlc.py")
        sdlc = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(sdlc)
        name = "008-reopen-drafts"
        git("init", "-q", "-b", "main")
        (tmp_path / "README.md").write_text("a repo\n", encoding="utf-8")
        git("add", "-A")
        git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", "init")
        git("checkout", "-q", "-b", name)
        folder = tmp_path / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        (folder / "decision.md").write_text("DECISION: READY\n", encoding="utf-8")

### Call 14

Command:
    grep -n "RECORD_NAMES\|def test_" tests/test_modules.py | sed -n 1,200p | grep -n "RECORD_NAMES" ; grep -n "reasons\|escalation_reasons" tests/*.py | head -20
Exit: 0
Output:
    tests/test_bugs.py:271:def _commit(root: Path, capsys, *reasons: str) -> tuple[int, dict]:
    tests/test_bugs.py:272:    code = sdlc.cmd_inbox_commit(root, reasons=list(reasons))
    tests/test_bugs.py:413:    reasons = [f"2026-10-0{i}-1=stale" for i in range(1, 5)]
    tests/test_bugs.py:414:    code, out = _commit(root, capsys, *reasons)
    tests/test_bugs.py:420:    code, out = _commit(root, capsys, *reasons[2:])
    tests/test_bugs.py:497:def _file(tree: Path, capsys, *ids: str, reasons: tuple[str, ...] = ()) -> tuple[int, dict]:
    tests/test_bugs.py:498:    code = sdlc.cmd_inbox_commit(tree, list(ids), list(reasons))
    tests/test_bugs.py:524:    code, out = _file(tree, capsys, "2026-10-02-1", reasons=("2026-10-02-1=not-a-bug",))
    tests/test_factory_decisions.py:898:    assert restart["reasons"] == RECONSIDERED and out["spec"] is False
    tests/test_factory_decisions.py:1512:def _escalated_for(tmp_path: Path, capsys, *reasons: str) -> Path:
    tests/test_factory_decisions.py:1513:    """A change at `test` the approver escalated for `reasons`, round 1 built and reviewed, its
    tests/test_factory_decisions.py:1517:    _decision(root, *reasons)
    tests/test_factory_decisions.py:1522:def test_escalation_reasons_read_the_current_decision_alone(tmp_path) -> None:
    tests/test_factory_decisions.py:1537:    assert factory.escalation_reasons(folder) == [
    tests/test_factory_decisions.py:1546:    assert factory.escalation_reasons(folder) == []
    tests/test_factory_decisions.py:1642:        "reasons": [{"text": "tests/test_nothing_local.py fails on the behaviour record",
    tests/test_factory_depth.py:210:    gives and the model `model_for()` gives each scaled reviewer, and gives its reasons."""
    tests/test_factory_depth.py:633:        "from round 4 with the approver's reasons, with no gate configured, code, security, test "
    tests/test_hand_gate.py:882:    factory run at `test`, leaves the approver's `gate` reasons uncleared; one the script wrote
    tests/test_hand_gate.py:892:    assert factory.gate_reasons(repo, folder)["reasons"][0]["cleared"] is False

### Call 15

Command:
    sed -n 660,700p tests/test_modules.py; grep -rn "factory_records.reasons\|\.reasons(" tests/ | head; sed -n 1480,1560p tests/test_factory_decisions.py
Exit: 0
Output:
            {"kind": "look", "text": "the drafts page reads oddly at phone width"},
        ]
        assert factory.approver_weighing(folder)[1].keys() == {"D2"}, "ESCALATED_RE reads D<n> alone"
        for line in (GATE_REASON, LOOK_REASON):
            assert not factory.ESCALATED_RE.match(line)
        (folder / "decision.md").unlink()
        assert factory.escalation_reasons(folder) == []


    def test_a_look_reason_is_filed_once(tmp_path, capsys) -> None:
        """145 R3: a look reason becomes one `look` line, sourced by the newest round; a gate reason
        none; a rerun writes nothing."""
        root = _escalated_for(tmp_path, capsys, GATE_REASON, LOOK_REASON)
        assert _ledger_text(root) == (
            "# Decisions\n\n- [ ] D1 (approver round 1, look): the drafts page reads oddly at phone "
            "width\n"
        )
        before = _ledger_text(root)
        _, out = _run(capsys, factory.cmd_decisions, root, "008")
        assert out["added"] == [] and _ledger_text(root) == before

### Call 16

Command:
    sed -n 1505,1545p tests/test_metrics.py; grep -n "escalation_reasons(" plugins/factory/scripts/*.py
Exit: 0
Output:
        folder = tmp_path / "008-reopen-drafts"
        folder.mkdir()
        text = (
            "DECISION: ESCALATE\n\n- ESCALATED: D2: the product's call\n- ESCALATED: gate: red\n"
            "  - ESCALATED: look: odd at 390px\n- ESCALATED: taste: flat\n- ESCALATED: D3x: what\n"
            "- ESCALATED: no word here\n"
        )
        (folder / "decision.md").write_text(text, encoding="utf-8")
        assert sdlc.factory_records.reasons(text.splitlines()) == factory.escalation_reasons(folder)
        assert len(factory.escalation_reasons(folder)) == 4
        for files in ([], ["build/round-1.md"], ["reviews/round-2/code.md", "build/round-1.md"],
    plugins/factory/scripts/autopilot.py:767:        if any(r["kind"] == "gate" for r in factory.escalation_reasons(folder)):
    plugins/factory/scripts/landing.py:532:    if any(r["kind"] == "gate" for r in factory.escalation_reasons(folder)):
    plugins/factory/scripts/landing.py:535:        reasons = [r for r in factory.escalation_reasons(folder) if r["kind"] == "gate"]
    plugins/factory/scripts/factory.py:408:# (`escalation_reasons()`), filed by `decisions`, never raised by an agent.
    plugins/factory/scripts/factory.py:2528:def escalation_reasons(folder: Path) -> list[dict]:
    plugins/factory/scripts/factory.py:2555:    return any(r["kind"] == "look" and r["text"] == text for r in escalation_reasons(folder))
    plugins/factory/scripts/factory.py:2681:    current decision (`escalation_reasons()`) is filed once for the newest round, `(approver round
    plugins/factory/scripts/factory.py:2763:    for reason in escalation_reasons(folder):
    plugins/factory/scripts/factory.py:3918:    texts = [r["text"] for r in escalation_reasons(folder) if r["kind"] == "gate"]

### Call 17

Command:
    grep -n "ESCALATED" scripts/*.py plugins/factory/scripts/*.py | grep -v "^\s*#" | head -30
Exit: 0
Output:
    scripts/factory_records.py:66:# The approver's reasons beyond the ledger, `- ESCALATED: gate: …` or `look: …` (any other word
    scripts/factory_records.py:69:REASON_RE = re.compile(r"^\s*- ESCALATED:\s*([^\s:]+):\s*(.+?)\s*$")
    plugins/factory/scripts/factory.py:421:# after its `- DECISION:` line in a reply (or an approver's `- ESCALATED:` line), and after its line
    plugins/factory/scripts/factory.py:431:ESCALATED_RE = re.compile(r"^\s*- ESCALATED:\s*(D\d+):\s*(.+?)\s*$")
    plugins/factory/scripts/factory.py:436:REASON_RE = re.compile(r"^\s*- ESCALATED:\s*([^\s:]+):\s*(.+?)\s*$")
    plugins/factory/scripts/factory.py:2508:    `- SETTLED: D<n>: <reason>` as (id, reason) in its order, each `- ESCALATED: D<n>: <why>`
    plugins/factory/scripts/factory.py:2522:        elif (m := ESCALATED_RE.match(line)) and m.group(1) not in escalated:
    plugins/factory/scripts/factory.py:2612:    `CONFIRM` or `ESCALATED` line each, what it may never settle, and the options owed for each
    plugins/factory/scripts/factory.py:2676:    raise of the same text with options or the approver's `- ESCALATED:` line for it with options,
    plugins/factory/scripts/factory.py:2736:    # of SETTLED, ESCALATED and CONFIRM is named twice.
    plugins/factory/scripts/run_state.py:91:    an ESCALATED one, or both), and every CONFIRMed one when `factory.no_confirm_why()` bars it
    plugins/factory/scripts/run_state.py:104:            found.append((d["id"], "it is ESCALATED, which READY can't carry"))

### Call 18

Command:
    grep -rn "uncommitted\|--leave\|unrelated" skills/ship/*.md | head -30; echo ---; grep -rln "\-\-leave\|stages every\|stages everything" docs plugins/factory/README.md AGENTS.md README.md skills plugins/factory/skills 2>/dev/null; grep -n "def _tree_hashes" -A25 plugins/factory/scripts/factory.py | head -35
Exit: 0
Output:
    3599-        found[p] = hashlib.sha256(file.read_bytes()).hexdigest() if file.is_file() else "deleted"
    3600-    return found
    3601-
    3602-
    3603-def cmd_snapshot(root: Path, ident: str, n: int) -> int:
    3604-    """Write `build/round-<N>.files`: a hash of every path the change touches as round `n`'s build
    3605-    left it, so the next round's reviewers read what the rework changed. A file in the change's
    3606-    folder, never a commit, a stash or anything under `.git/`."""
    3607-    folder, refusal = find_change(root, ident)
    3608-    if refusal:
    3609-        return emit({"refusals": [refusal]}, 1)
    3610-    if n < 1:
    3611-        return emit({"refusals": ["a round is 1 or more"]}, 1)
    3612-    base = _base(root)
    3613-    if base is None:
    3614-        return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
    3615-    lines = [f"{digest}  {p}\n" for p, digest in _tree_hashes(root, base).items()]
    3616-    path = snapshot_path(folder, n)
    3617-    path.parent.mkdir(parents=True, exist_ok=True)
    3618-    path.write_text("".join(lines), encoding="utf-8", newline="\n")

### Call 19

Command:
    sed -n 60,80p skills/ship/SKILL.md; sed -n 115,135p skills/ship/SKILL.md; sed -n 425,465p skills/ship/SKILL.md; sed -n 25,40p skills/ship/behaviour.md; grep -n "def _changed_paths" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
    **What the path left behind.** Compare the two `git status --short` lists. Name each path the
    second shows that the first didn't, in the evidence and here. Propose removing it, or setting it
    apart: Step 6 passes a path set apart to `sdlc.py ship` as `--leave <path>`. Nothing the check wrote
    is committed unasked.
    1104:def _changed_paths(root: Path, base: str) -> list[str]:
    1105-    """Every path the change touches against where it left the base branch, uncommitted and
    1106-    untracked included, both sides of a rename, leaving out the change folders."""
    1107-    fork = _git(root, "merge-base", base, "HEAD")
    1108-    tracked = _git(root, "diff", "--name-only", "--no-renames", fork) if fork else None
    1109-    untracked = _git(root, "ls-files", "--others", "--exclude-standard")
    1110-    paths = (tracked or "").splitlines() + (untracked or "").splitlines()
    1111-    return sorted({p for p in paths if p and not p.startswith(work_rel(root) + "/")})
    1112-
    1113-
    1114-def risk_paths(paths: list[str], patterns: list[str]) -> list[str]:
    1115-    """The `paths` any of `patterns` names, in order: an entry ending in `/` names every path under
    1116-    it, any other is an fnmatch glob over the repo-relative path, its `*` crossing `/`. Copied
    1117-    from `sdlc.py`, and pinned to it by a test."""
    1118-
    1119-    def named(p: str) -> bool:

### Call 20

Command:
    grep -n "^def _decision\|^def _change\|^NAME\|^def _run\b\|^def _ledger_text\|^def _round" -A10 tests/test_factory_decisions.py | head -80
Exit: 0
Output:
    240-
    241-def test_a_defaults_alternatives_reach_the_ledger_under_its_line(tmp_path, capsys) -> None:
    242-    """137 R1: the OPTION and WHY lines after a DECISION line are filed under its ledger line,
    243-    indented two spaces, in the reply's order; the line after them is no part of it."""
    244-    root = _change(tmp_path)
    245-    _build_report(root, 1, PAGING, "Then the next slice.\n  - OPTION: stray — not a decision's\n")
    246-    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    247-    assert code == 0 and out["added"] == ["D1"] and out["bare"] == [], out
    --
    377:def _decision(root: Path, *lines: str, head: str = "DECISION: ESCALATE") -> None:
    378-    path = root / ".sdlc" / "work" / NAME / "decision.md"
    379-    path.write_text(head + "\n\nWhy.\n\n" + "".join(lines), encoding="utf-8")
    380-
    381-
    382-def test_the_approver_settles_one_default_and_escalates_another(tmp_path, capsys) -> None:
    383-    """137 R6: a SETTLED default is ticked as the approver's, its sub-lines kept; an ESCALATED one
    384-    stays open, its options filed from the approver's reply; `decision.md` is never edited."""
    385-    root = _change(tmp_path)
    386-    _build_report(root, 1, PAGING, "- DECISION: [default] Log the draft id? Assuming no.\n")
    387-    _run(capsys, factory.cmd_decisions, root, "008")

### Call 21

Command:
    sed -n 382,420p tests/test_factory_decisions.py; sed -n 1546,1560p tests/test_factory_decisions.py
Exit: 0
Output:
    @pytest.mark.parametrize("case", ["blocking", "decided", "superseded", "unknown", "twice"])
    def test_a_settle_that_cant_apply_marks_nothing(tmp_path, capsys, case) -> None:
        """137 R6: the approver never settles a blocking, decided, superseded or unknown line; the
        second of two settles for one id is refused; each refusal is listed with why."""
        root = _change(tmp_path)
        assert factory.escalation_reasons(folder) == []


    def test_a_look_reason_is_filed_once(tmp_path, capsys) -> None:
        """145 R3: a look reason becomes one `look` line, sourced by the newest round; a gate reason
        none; a rerun writes nothing."""
        root = _escalated_for(tmp_path, capsys, GATE_REASON, LOOK_REASON)
        assert _ledger_text(root) == (
            "# Decisions\n\n- [ ] D1 (approver round 1, look): the drafts page reads oddly at phone "
            "width\n"
        )
        before = _ledger_text(root)
        _, out = _run(capsys, factory.cmd_decisions, root, "008")
        assert out["added"] == [] and _ledger_text(root) == before

### Call 22

Command:
    grep -n "def sub_lines" -A20 plugins/factory/scripts/factory.py | head -25
Exit: 0
Output:
    2437-    """The run of `OPTION_RE` and `WHY_RE` lines `lines` starts with, as options in their order
    2438-    and the first why; the first line that is neither ends it."""
    2439-    options, why = [], None
    2440-    for line in lines:
    2441-        if m := OPTION_RE.match(line):
    2442-            options.append({"option": m.group(1), "notes": m.group(2)})
    2443-        elif m := WHY_RE.match(line):
    2444-            why = why or m.group(1)
    2445-        else:
    2446-            break
    2447-    return options, why
    2448-
    2449-
    2450-def sub_text(options: list[dict], why: str | None) -> list[str]:
    2451-    """The ledger's lines for a decision's alternatives, under its line: `sub_lines()` reversed."""
    2452-    lines = [f"  - OPTION: {o['option']} — {o['notes']}\n" for o in options]
    2453-    return lines + ([f"  - WHY: {why}\n"] if why else [])
    2454-
    2455-
    2456-def question_lines(line: str, lines: list[str]) -> tuple[list[str], int]:

### Call 23

Command:
    python3 - <<'EOF'
    import re
    p='tests/test_factory_decisions.py'
    s=open(p).read()
    s=s.replace('"options": [("no", "nothing to leak; harder to trace")],','"options": [{"option": "no", "notes": "nothing to leak; harder to trace"}],')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "backtick" 2>&1 | tail -8
Exit: 0
Output:
    tests/test_factory_decisions.py:1585: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_a_backticked_look_line_is_a_reason[whole-line]
    FAILED tests/test_factory_decisions.py::test_a_backticked_look_line_is_a_reason[after-bullet]
    FAILED tests/test_factory_decisions.py::test_a_backticked_escalated_default_is_weighed[whole-line]
    FAILED tests/test_factory_decisions.py::test_a_backticked_escalated_default_is_weighed[after-bullet]
    4 failed, 108 deselected in 70.38s (0:01:10)

### Call 24

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''REASON_RE = re.compile(r"^\\s*- ESCALATED:\\s*([^\\s:]+):\\s*(.+?)\\s*$")
    REASON_KINDS = ("gate", "look")
    LOOK_SOURCE_RE'''
    new='''REASON_RE = re.compile(r"^\\s*- ESCALATED:\\s*([^\\s:]+):\\s*(.+?)\\s*$")
    REASON_KINDS = ("gate", "look")
    # A line in one pair of backticks, round all of it past its indent or round what follows its
    # bullet: an approver that wraps its `- ESCALATED:` line still gives it (246). Nothing else
    # before the bullet is read, so a quoted example in prose is never a reason.
    WRAPPED_RE = re.compile(r"^(\\s*)(?:`(- .*)`|(- )`(.*)`)\\s*$")
    LOOK_SOURCE_RE'''
    assert old in s
    s=s.replace(old,new)
    old='''def approver_weighing(
    '''
    new='''def unwrapped(line: str) -> str:
        """`line` with the one pair of backticks `WRAPPED_RE` finds taken off, the backticks inside it
        kept; else `line` as it is. `factory_records.py` holds a copy, pinned by a test."""
        m = WRAPPED_RE.match(line)
        if not m:
            return line
        return m.group(1) + (m.group(2) if m.group(2) is not None else m.group(3) + m.group(4))


    def approver_weighing(
    '''
    s=s.replace(old,new,1)
    s=s.replace('''        elif (m := ESCALATED_RE.match(line)) and m.group(1) not in escalated:''','''        elif (m := ESCALATED_RE.match(unwrapped(line))) and m.group(1) not in escalated:''')
    s=s.replace('''    for line in path.read_text(encoding="utf-8").splitlines():
            m = REASON_RE.match(line)
            if not m or re.fullmatch''','''    for line in path.read_text(encoding="utf-8").splitlines():
            m = REASON_RE.match(unwrapped(line))
            if not m or re.fullmatch''')
    open(p,'w').write(s)

    p='scripts/factory_records.py'
    s=open(p).read()
    old='''REASON_RE = re.compile(r"^\\s*- ESCALATED:\\s*([^\\s:]+):\\s*(.+?)\\s*$")
    '''
    new=old+'''# A reason line in one pair of backticks, read as the line unwrapped (246): `factory.py`'s
    # `WRAPPED_RE`, pinned by a test.
    WRAPPED_RE = re.compile(r"^(\\s*)(?:`(- .*)`|(- )`(.*)`)\\s*$")
    '''
    assert old in s
    s=s.replace(old,new,1)
    old='''def reasons(lines: list[str]) -> list[dict]:'''
    new='''def unwrapped(line: str) -> str:
        """`line` with the one pair of backticks `WRAPPED_RE` finds taken off, as `factory.py`'s
        `unwrapped()` does (a test pins the two); else `line` as it is."""
        m = WRAPPED_RE.match(line)
        if not m:
            return line
        return m.group(1) + (m.group(2) if m.group(2) is not None else m.group(3) + m.group(4))


    def reasons(lines: list[str]) -> list[dict]:'''
    s=s.replace(old,new,1)
    old='''    for line in lines:
            m = REASON_RE.match(line)'''
    assert old in s
    s=s.replace(old,'''    for line in lines:
            m = REASON_RE.match(unwrapped(line))''')
    open(p,'w').write(s)
    EOF
    grep -n "unwrapped" plugins/factory/scripts/factory.py scripts/factory_records.py
Exit: 0
Output:
    scripts/factory_records.py:70:# A reason line in one pair of backticks, read as the line unwrapped (246): `factory.py`'s
    scripts/factory_records.py:433:def unwrapped(line: str) -> str:
    scripts/factory_records.py:435:    `unwrapped()` does (a test pins the two); else `line` as it is."""
    scripts/factory_records.py:447:        m = REASON_RE.match(unwrapped(line))
    plugins/factory/scripts/factory.py:2508:def unwrapped(line: str) -> str:
    plugins/factory/scripts/factory.py:2535:        elif (m := ESCALATED_RE.match(unwrapped(line))) and m.group(1) not in escalated:
    plugins/factory/scripts/factory.py:2550:        m = REASON_RE.match(unwrapped(line))

### Call 25

Command:
    python3 - <<'EOF'
    p='tests/test_metrics.py'
    s=open(p).read()
    old='''        "- ESCALATED: no word here\\n"
        )
        (folder / "decision.md").write_text(text, encoding="utf-8")
        assert sdlc.factory_records.reasons(text.splitlines()) == factory.escalation_reasons(folder)
        assert len(factory.escalation_reasons(folder)) == 4'''
    new='''        "- ESCALATED: no word here\\n"
            # 246 R11: both wrapped forms, the backticks inside kept, and a quote that is no reason.
            "`- ESCALATED: look: the `drafts` page — odd`\\n- `ESCALATED: gate: `x` red`\\n"
            "> - ESCALATED: look: quoted\\n`- ESCALATED: D4: wrapped default`\\n"
        )
        (folder / "decision.md").write_text(text, encoding="utf-8")
        assert sdlc.factory_records.reasons(text.splitlines()) == factory.escalation_reasons(folder)
        assert len(factory.escalation_reasons(folder)) == 6
        assert sdlc.factory_records.WRAPPED_RE.pattern == factory.WRAPPED_RE.pattern'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    p='tests/test_modules.py'
    s=open(p).read()
    old='''    "REVISION_RE", "RESTART_RE", "reconsider_section", "spec_counts",
    }  # fmt: skip'''
    new='''    "REVISION_RE", "RESTART_RE", "reconsider_section", "spec_counts",
        # 246: a reason line in backticks.
        "WRAPPED_RE", "unwrapped",
    }  # fmt: skip'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_factory_decisions.py tests/test_metrics.py::test_sdlcs_reasons_and_newest_round_are_the_factorys tests/test_modules.py 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 42%]
    ........................................................................ [ 84%]
    ...........................                                              [100%]
    171 passed in 22.51s

### Call 26

Command:
    grep -n "UNCARRIED\|uncarried\|def test_.*confirm\|NO_DECISION" tests/test_factory_loop.py | head -20
Exit: 0
Output:
    (Bash completed with no output)

### Call 27

Command:
    grep -ln "UNCARRIED\|NO_DECISION" tests/*.py; grep -n "^def _\|ESCALATE" tests/test_factory_loop.py | head -60
Exit: 0
Output:
    tests/test_board.py
    tests/test_factory_decisions.py
    tests/test_modules.py
    288:def _stopped(root: Path) -> Path:
    754:def _two_rounds(root: Path) -> Path:
    818:def _nits(root: Path, n: int, role: str, *nits: str) -> None:
    824:def _reworked(root: Path, *nits: str) -> Path:
    834:def _rows(folder: Path) -> list[tuple]:
    877:def _carried_rounds(root: Path) -> list[dict]:
    903:def _nit_rows(rounds: list[dict]) -> list[tuple]:
    1186:    decision.write_text("DECISION: ESCALATE\n\nStuck.\n")
    1187:    assert _verdicts(root, capsys)["next"] == "stop", "an ESCALATE without the section too"
    1188:    decision.write_text("DECISION: ESCALATE\n\nStuck.\n\n## Reconsider the approach\n\nSplit it.\n")
    1192:def _kept_again(root: Path, rounds: int = 2, change: str = "src/a.py:1: rename a") -> Path:
    1207:    and only an ESCALATE with its section will do."""
    1573:def _move_run(tmp_path: Path, ledger: str | None = MOVE_LINE, spec: str = MOVE_SPEC) -> Path:
    1584:def _move(root, capsys) -> tuple[int, dict]:

### Call 28

Command:
    sed -n 1,60p tests/test_factory_loop.py | grep -n "import\|^from\|_verdicts\|conftest" ; sed -n 1160,1192p tests/test_factory_loop.py; grep -n "UNCARRIED" tests/test_factory_decisions.py | head -5
Exit: 0
Output:
    def test_an_exhausted_run_must_escalate_and_ask_to_reconsider(tmp_path, capsys) -> None:
        root = _change(tmp_path)
        for n in (1, 2, 3):
            _round(root, n, code="CHANGES")
            _verified(root, n, kept=[f"code: code fix {n}"])
        assert _verdicts(root, capsys)["exhausted"] is True
        decision = root / ".sdlc" / "work" / NAME / "decision.md"
        decision.write_text("DECISION: READY\n\nClose enough.\n")
        out = _verdicts(root, capsys)
        assert out["next"] == "stop" and "Reconsider the approach" in out["problems"][0]
        decision.write_text("DECISION: ESCALATE\n\nStuck.\n")
        assert _verdicts(root, capsys)["next"] == "stop", "an ESCALATE without the section too"
        decision.write_text("DECISION: ESCALATE\n\nStuck.\n\n## Reconsider the approach\n\nSplit it.\n")
        assert _verdicts(root, capsys)["next"] == "done"


    def _kept_again(root: Path, rounds: int = 2, change: str = "src/a.py:1: rename a") -> Path:
    561:    [problem] = [p for p in out["problems"] if p.startswith(factory.UNCARRIED)]

### Call 29

Command:
    sed -n 530,600p tests/test_factory_decisions.py; grep -n "def _mended\|def mended\|MENDED" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    def test_closes_recorded_at_start_outlives_an_edit(tmp_path, capsys) -> None:
        """219: `start` records the intent's `closes:` in the ledger once, and what the change closes
        is the union of that and the working copy: a build that drops it still can't carry a
        default with CONFIRM, nor land without the `issue` signal; one that adds an issue adds it."""
        root = _change(tmp_path)
        folder = _closing(root, "[12]")
        assert _run(capsys, factory.cmd_start, root, "008", "build")[0] == 0
        assert _closes_rows(root) == [{"change": NAME, "closes": "[12]"}]
        assert _run(capsys, factory.cmd_start, root, "008", "build")[0] == 0
        assert len(_closes_rows(root)) == 1, "once, not once a start"
        _closing(root, None)
        assert factory.intent_closes(folder) == "[12]"
        assert "the change closes an issue (closes: [12])" in factory.no_confirm_why(
            [], factory.intent_closes(folder)
        )
    5250:MENDED = Path("runs") / "mended"
    5468:def mended(folder: Path) -> set[tuple[str, int]]:
    5472:    path = folder / MENDED
    6453:        with (folder / MENDED).open("a", encoding="utf-8", newline="\n") as f:

### Call 30

Command:
    sed -n 5468,5485p plugins/factory/scripts/factory.py; sed -n 16,50p tests/test_factory_loop.py; grep -n "^def _change\|^def _round\b\|^def _round(" -A12 tests/factory_helpers.py | head -50
Exit: 0
Output:
    64-    root = tmp_path / "repo"
    65-    root.mkdir(parents=True)
    66-    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    67-    if config is not None:
    68-        (root / ".sdlc").mkdir()
    69-        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    --
    118:def _round(root: Path, n: int, **verdicts: str) -> None:
    119-    """Review round `n`, as the loop makes one: after the builder's report for that round."""
    120-    if not (root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md").exists():
    121-        _build_report(root, n)
    122-    for role in FULL:
    123-        verdict = verdicts.get(role, "PASS")
    124-        changes = (f"{role} fix {n}",) if verdict == "CHANGES" else ()
    125-        _review(root, n, role, f"VERDICT: {verdict}", *changes)
    126-
    127-
    128-# ---------------------------------------------------------------- start
    129-
    130-

### Call 31

Command:
    grep -n "^def _escalated\|^RECONSIDERED" -A14 tests/factory_helpers.py | head -40
Exit: 0
Output:
    246-    "## Reconsider the approach\n\nSplit the writer from the format.\nThen build the CSV first.\n\n"
    247-    "## Notes\n\nNothing else.\n"
    248-)
    249-
    250-
    251:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    252-    """A run whose rounds ran out with a change kept every round, escalated by the approver."""
    253-    for n in range(1, rounds + 1):
    254-        _round(root, n, code="CHANGES")
    255-        _verified(root, n, kept=[f"code: code fix {n}"])
    256-    folder = root / ".sdlc" / "work" / NAME
    257-    (folder / "decision.md").write_text(decision, encoding="utf-8")
    258-    return folder
    259-
    260-
    261-def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    262-    return _run(capsys, factory.cmd_restart, root, "008", words)
    263-
    264-
    265-# ---------------------------------------------------------------- a build starts current (101)

### Call 32

Command:
    cat >> tests/test_factory_loop.py <<'EOF'


    # ---------------------------------------------------------------- an escalation it can read (246)


    def _approved_once(root: Path, decision: str) -> Path:
        """Round 1 built and reviewed clean, and the approver's `decision` on it."""
        _round(root, 1)
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decision.md").write_text(decision, encoding="utf-8")
        return folder


    def test_an_escalate_with_no_reason_it_reads_is_a_stop(tmp_path, capsys) -> None:
        """246 R12: an ESCALATE whose only reason sits where no reader looks is a stop, `NO_REASON`,
        the approver's to mend once a round; with that mend spent, the way is `rerun`, never
        `done`."""
        root = _change(tmp_path)
        folder = _approved_once(
            root, "DECISION: ESCALATE\n\nThe page reads oddly.\n\n> - ESCALATED: look: at 390px\n"
        )
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
        assert factory.NO_REASON in out["problems"], out["problems"]
        (folder / factory.MENDED).parent.mkdir(parents=True, exist_ok=True)
        (folder / factory.MENDED).write_text("approver 1\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"]) == ("stop", "rerun"), out


    @pytest.mark.parametrize(
        "body",
        [
            "- ESCALATED: look: the drafts page reads oddly at 390px\n",
            "`- ESCALATED: look: the drafts page reads oddly at 390px`\n",
            "## Reconsider the approach\n\nSplit it.\n",
        ],
        ids=["look", "backticked-look", "reconsider"],
    )
    def test_an_escalate_with_one_look_reason_is_done(tmp_path, capsys, body) -> None:
        """246 R12: one readable look reason, or a `## Reconsider the approach` section alone, is a
        reason: the run is done, never stopped for `NO_REASON`."""
        root = _change(tmp_path)
        _approved_once(root, f"DECISION: ESCALATE\n\nWhy.\n\n{body}")
        out = _verdicts(root, capsys)
        assert out["next"] == "done" and factory.NO_REASON not in out["problems"], out
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py -k "escalate_with" 2>&1 | tail -6
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_an_escalate_with_no_reason_it_reads_is_a_stop
    FAILED tests/test_factory_loop.py::test_an_escalate_with_one_look_reason_is_done[look]
    FAILED tests/test_factory_loop.py::test_an_escalate_with_one_look_reason_is_done[backticked-look]
    FAILED tests/test_factory_loop.py::test_an_escalate_with_one_look_reason_is_done[reconsider]
    4 failed, 108 deselected in 1.64s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "escalate_with" 2>&1 | grep -E "Error|assert" | head -10
Exit: 0
Output:
    >       assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
    E       KeyError: 'way'
    tests/test_factory_loop.py:1756: KeyError
    >       assert out["next"] == "done" and factory.NO_REASON not in out["problems"], out
    E       AttributeError: module 'factory_under_test' has no attribute 'NO_REASON'. Did you mean: 'LOW_REASON'?
    tests/test_factory_loop.py:1779: AttributeError
    >       assert out["next"] == "done" and factory.NO_REASON not in out["problems"], out
    E       AttributeError: module 'factory_under_test' has no attribute 'NO_REASON'. Did you mean: 'LOW_REASON'?
    tests/test_factory_loop.py:1779: AttributeError
    >       assert out["next"] == "done" and factory.NO_REASON not in out["problems"], out

### Call 34

Command:
    sed -n 5262,5300p plugins/factory/scripts/factory.py | grep -n "mend" 
Exit: 0
Output:
    20:        "mend": {"evidence": "problems", "verdict": "", "decision": "", "confirm": "problems",
    34:# The files each task's prompt reads beyond `common`: a mend reads a review's opening, a landing's
    35:# mend the landing review's.
    37:    "land-mend": ("mend", "land-review"), "mend": ("mend", "review"),

### Call 35

Command:
    sed -n 5278,5285p plugins/factory/scripts/factory.py
Exit: 0
Output:
                        "untestable": "untestable", "next-step": "reconsider", "exhausted": "",
                        "undone": "", "irreversible": "base touched", "autopilot": "policy"},
            "decided": {"main": "decided answer", "reviews": "round rel"},
            "mend": {"evidence": "problems", "verdict": "", "decision": "", "confirm": "problems",
                     "arbitrate": "problems"},
            "resolve": {"main": "files", "gone": "gone inbox"},
            "train-resolve": {"main": "count base change files",
                              "change": "name this title pre rel spec", "this": "",

### Call 36

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''        "mend": {"evidence": "problems", "verdict": "", "decision": "", "confirm": "problems",
                     "arbitrate": "problems"},'''
    new='''        "mend": {"evidence": "problems", "verdict": "", "decision": "", "confirm": "problems",
                     "reason": "", "arbitrate": "problems"},'''
    assert old in s; s=s.replace(old,new)
    old='''UNCARRIED = "decision.md is READY on an open default it may not carry to the landing"
    '''
    new=old+'''# An ESCALATE that gives the person nothing the script reads to decide (246 R12): no open ledger
    # line, no escalated default, no `gate` or `look` reason and no `RECONSIDER` section. A stop the
    # approver mends once a round (`mend.md`'s `reason`), never a run handed on with nothing to decide.
    NO_REASON = (
        "decision.md is ESCALATE with no reason the script reads: give each reason its own "
        "`- ESCALATED:` line with its kind, never inside backticks"
    )
    '''
    assert old in s; s=s.replace(old,new)
    old='''        if carried:
                told = prompt_part("mend", "confirm", problems="; ".join(carried))
                return told, folder / "decision.md", False
    '''
    new=old+'''        if NO_REASON in state["problems"]:
                return prompt_part("mend", "reason"), folder / "decision.md", False
    '''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)

    p='plugins/factory/scripts/run_state.py'
    s=open(p).read()
    old='''def loop_state(
    '''
    new='''def unreasoned(folder: Path, ledger: list[dict], decision: str | None) -> list[str]:
        """`[factory.NO_REASON]` when the decision is ESCALATE and gives no reason the script reads
        (246 R12): no open blocking or default line in the ledger, no escalated default
        (`approver_weighing()`), no `gate` or `look` reason (`escalation_reasons()`), and no
        `RECONSIDER` section; else []."""
        if decision != "ESCALATE":
            return []
        if any(d["open"] and d["kind"] in ("blocking", "default") for d in ledger):
            return []
        if factory.approver_weighing(folder)[1] or factory.escalation_reasons(folder):
            return []
        lines = (folder / "decision.md").read_text(encoding="utf-8").splitlines()
        return [] if factory.RECONSIDER in lines else [factory.NO_REASON]


    def loop_state(
    '''
    assert old in s; s=s.replace(old,new,1)
    old='''    if carried:
            problems += carried
            mendable.setdefault("approver", []).extend(carried)
    '''
    new=old+'''    # An ESCALATE with nothing the script reads for the person to decide: the approver's to give
        # again, each reason on its own line.
        if reasonless := unreasoned(folder, ledger, decision):
            problems += reasonless
            mendable.setdefault("approver", []).extend(reasonless)
    '''
    assert old in s; s=s.replace(old,new)
    s=s.replace('''reply disagrees with itself (`decision_preamble()`), the open defaults a READY may not carry to
    the landing (`uncarried()`)''','''reply disagrees with itself (`decision_preamble()`), the open defaults a READY may not carry to
    the landing (`uncarried()`), an ESCALATE with no reason the script reads (`unreasoned()`)''')
    open(p,'w').write(s)

    p='plugins/factory/prompts/mend.md'
    s=open(p).read()
    old='''## arbitrate'''
    new='''## reason

    Your decision is ESCALATE, but the script reads no reason in it for the person to decide. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, and each reason on its own line, as plain text and never inside backticks: `- ESCALATED: D<n>: <why>` for an open default, `- ESCALATED: gate: <what a green check would show fixed>`, `- ESCALATED: look: <what the person must see>`, or a `## Reconsider the approach` section.

    ## arbitrate'''
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "unreasoned\|uncarried()" plugins/factory/scripts/run_state.py | head; uv run --group dev pytest -q tests/test_factory_loop.py -k "escalate_with" 2>&1 | tail -3
Exit: 0
Output:
    8:the landing (`uncarried()`), an ESCALATE with no reason the script reads (`unreasoned()`) and the gate as it stands (`_gate_state()`,
    120:def unreasoned(folder: Path, ledger: list[dict], decision: str | None) -> list[str]:
    244:    if reasonless := unreasoned(folder, ledger, decision):
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed, 108 deselected in 2.15s

### Call 37

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/run_state.py'
    s=open(p).read()
    old='''reply disagrees with itself (`decision_preamble()`), the open defaults a READY may not carry to
    the landing (`uncarried()`), an ESCALATE with no reason the script reads (`unreasoned()`) and the gate as it stands (`_gate_state()`,
    `read_gate()`) and the park in front of it (`_park_state()`).'''
    assert old in s
    new='''reply disagrees with itself (`decision_preamble()`), the open defaults a READY may not carry to
    the landing (`uncarried()`), an ESCALATE with no reason the script reads (`unreasoned()`), and
    the gate as it stands (`_gate_state()`, `read_gate()`) and the park in front of it
    (`_park_state()`).'''
    s=s.replace(old,new); open(p,'w').write(s)
    EOF
    sed -n 1,14p plugins/factory/scripts/run_state.py; ls tests | grep -i "factory\|land\|board\|autopilot\|train"
Exit: 0
Output:
    `git` calls `factory._git` makes for it: never `claude`, never a host's command.

    factory_helpers.py
    test_autopilot.py
    test_board_browser.py
    test_board.py
    test_factory_agent.py
    test_factory_decisions.py
    test_factory_depth.py
    test_factory_docs.py
    test_factory_eval.py
    test_factory_gate.py
    test_factory_loop.py
    test_factory_park.py
    test_factory_ui.py
    test_land.py
    test_register_lands.py
    test_train.py
    train_driver.py
    [This command modified 1 file you've previously read: plugins/factory/scripts/run_state.py. Call Read before editing.]

### Call 38

Command:
    uv run --group dev pytest -q -n 6 tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_factory_depth.py tests/test_factory_docs.py tests/test_factory_gate.py tests/test_factory_loop.py tests/test_factory_park.py tests/test_autopilot.py tests/test_modules.py 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 21%]
    ........................................................................ [ 32%]
    ........................................................................ [ 42%]
    ........................................................................ [ 53%]
    ........................................................................ [ 64%]
    ........................................................................ [ 75%]
    ........................................................................ [ 85%]
    ........................................................................ [ 96%]
    ........................                                                 [100%]
    672 passed in 67.20s (0:01:07)

### Call 39

Command:
    grep -n "def test_ship\|cmd_ship(" tests/test_sdlc.py | head -40
Exit: 0
Output:
    703:def test_ship_refuses_while_an_item_is_undone_then_ships_once_each_is_answered(
    708:    assert sdlc.cmd_ship(tmp_path, "001") == 1
    720:    assert sdlc.cmd_ship(tmp_path, "001") == 0
    724:def test_ship_refusal_names_every_disposition(tmp_path: Path, capsys) -> None:
    728:    assert sdlc.cmd_ship(tmp_path, "001") == 1
    1023:    assert sdlc.cmd_ship(root, branch[:3]) == 0
    2518:    assert sdlc.cmd_ship(root, "001") == 1
    2527:    assert sdlc.cmd_ship(root, "001") == 1
    2542:def test_ship_leaves_the_seed_for_close_and_says_so(tmp_path: Path, capsys) -> None:
    2546:    assert sdlc.cmd_ship(root, "001") == 0
    2550:    assert sdlc.cmd_ship(root, "001") == 0, "a rerun after a refused commit"
    2554:def test_ship_with_no_idea_mentions_no_seed(tmp_path: Path, capsys) -> None:
    2556:    assert sdlc.cmd_ship(root, "001") == 0
    2628:def test_ship_stages_the_change_and_leaves_what_it_is_told_to(tmp_path: Path, capsys) -> None:
    2636:    assert sdlc.cmd_ship(root, "001", ["unrelated.txt"]) == 0
    2645:def test_ship_stages_beside_a_deletion_already_staged(tmp_path: Path, capsys) -> None:
    2656:    assert sdlc.cmd_ship(root, "001") == 0
    2671:    assert sdlc.cmd_ship(root, "001", [left]) == 1
    2683:    assert sdlc.cmd_ship(root, "001", ["unrelated.txt"]) == 1
    3214:def test_shipping_dropping_and_upgrading_keep_opened(tmp_path, capsys) -> None:

### Call 40

Command:
    sed -n 2560,2700p tests/test_sdlc.py
Exit: 0
Output:
        root, d = _seeded(tmp_path, "Reopen drafts")
        (root / "unrelated.txt").write_text("x\n", encoding="utf-8")
        _git(root, "add", "unrelated.txt")
        before = (d / "intent.md").read_text(encoding="utf-8")
        assert sdlc.cmd_ship(root, "001", ["unrelated.txt"]) == 1
        assert "already staged" in capsys.readouterr().err
        assert (d / "intent.md").read_text(encoding="utf-8") == before
        assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == IDEAS


    # 093: whether the factory is enabled, from Claude Code's own settings files and nothing else.
    def _settings(where: Path, name: str, text: str) -> None:
        (where / ".claude").mkdir(parents=True, exist_ok=True)
        (where / ".claude" / name).write_text(text, encoding="utf-8", newline="\n")


    def _plugins(**enabled: bool) -> str:
        return json.dumps(
            {"enabledPlugins": {k.replace("_", "-") + "@sdlc": v for k, v in enabled.items()}}
        )

### Call 41

Command:
    grep -n "_ship_marker_path" scripts/sdlc.py | head -3; grep -rn "_ship_marker_path\|shipping_of" tests/*.py | head -5; grep -n "^def _seeded\|^def _staged" -A12 tests/test_sdlc.py
Exit: 0
Output:
    2405-    _git(root, "add", "--", ".sdlc/work/inbox.md")
    2406-    _git(root, "commit", "-q", "-m", "a register")
    2407-    d = _change(root, "001-reopen-drafts", _fm(stage="build", impact="patch", idea=idea))
    2408-    return root, d
    2409-
    2410-
    --
    2417:def _staged(root: Path) -> list[str]:
    2418-    return sorted(_git(root, "diff", "--cached", "--name-only").splitlines())
    2419-
    2420-
    2421-@pytest.mark.parametrize(
    2422-    "idea",
    2423-    [
    2424-        "Reopen drafts",
    2425-        '"## [2026-10-02] [seed] Reopen drafts"',
    2426-        '"[2026-10-02] [seed] Reopen drafts"',
    2427-        "Reopen drafts → work/001-reopen-drafts/",
    2428-    ],
    2429-)

### Call 42

Command:
    sed -n 5385,5400p scripts/sdlc.py; sed -n 100,130p tests/test_ship_marker.py
Exit: 0
Output:
        change, monkeypatch, capsys, argv, step
    ) -> None:
        """245 R3: without `--shipping` no step writes a marker, so the factory's calls to the same
        commands write none; with it, the marker names the change, the step and when."""
        root, tree = change
        marker = _marker(root)
        _run(monkeypatch, capsys, tree, argv)
        assert not marker.exists(), "written without --shipping"
        _run(monkeypatch, capsys, tree, [*argv, "--shipping"])
        data = json.loads(marker.read_text(encoding="utf-8"))
        assert set(data) == {"change", "step", "since"}
        assert (data["change"], data["step"]) == ("001-reopen-drafts", step)
        assert sdlc.shipping_of(root, "001-reopen-drafts", "build", sdlc.time.time()) == {
            "step": step, "since": data["since"],
        }  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "argv, step", STEPS, ids=lambda v: " ".join(v) if isinstance(v, list) else v

### Call 43

Command:
    uv run --group dev pytest -q tests/test_sdlc.py -k "untracked or added_path or adds_named" 2>&1 | tail -12
Exit: 0
Output:
    tests/test_sdlc.py:2720: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_sdlc.py::test_ship_stages_an_untracked_file_only_when_added
    FAILED tests/test_sdlc.py::test_ship_refuses_an_untracked_file_nothing_claims_before_any_write
    FAILED tests/test_sdlc.py::test_an_added_path_that_is_not_an_unclaimed_untracked_file_refuses[tracked]
    FAILED tests/test_sdlc.py::test_an_added_path_that_is_not_an_unclaimed_untracked_file_refuses[folder]
    FAILED tests/test_sdlc.py::test_an_added_path_that_is_not_an_unclaimed_untracked_file_refuses[misspelt]
    FAILED tests/test_sdlc.py::test_an_added_path_that_is_not_an_unclaimed_untracked_file_refuses[directory]
    FAILED tests/test_sdlc.py::test_an_added_path_that_is_not_an_unclaimed_untracked_file_refuses[left]
    FAILED tests/test_sdlc.py::test_ship_adds_named_paths_only - TypeError: cmd_s...
    8 failed, 2 passed, 298 deselected in 1.38s

### Call 44

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(old,new,count=1):
        global s
        assert s.count(old)==count, (old, s.count(old))
        s=s.replace(old,new)

    rep('''    fixed: list[str] | tuple[str, ...] = (),
        through: str | None = None,
    ) -> int:
        """Stamp a change shipped and stage everything its checkout has uncommitted but `leave`, for
        /sdlc:ship to commit.''','''    fixed: list[str] | tuple[str, ...] = (),
        through: str | None = None,
        add: list[str] | tuple[str, ...] = (),
    ) -> int:
        """Stamp a change shipped and stage what it owns, for /sdlc:ship to commit: every tracked path
        its checkout has uncommitted, every path under its folder and each `STATE_FILES` path, untracked
        ones included, and each untracked path `add` names, but never one `leave` names. Any other
        untracked path (`_own_untracked()`'s unclaimed) refuses until `add` or `leave` names it (246).''')
    rep('''    held = [p for p in leave if p in staged]
        if held:
            print(
                f"⚠  {', '.join(held)}: left out with --leave but already staged, so it would be "
                "committed anyway: unstage it first (`git restore --staged <path>`). Not stamping.",
                file=sys.stderr,
            )
            return 1
    ''','''    held = [p for p in leave if p in staged]
        if held:
            print(
                f"⚠  {', '.join(held)}: left out with --leave but already staged, so it would be "
                "committed anyway: unstage it first (`git restore --staged <path>`). Not stamping.",
                file=sys.stderr,
            )
            return 1
        # An untracked file outside the change's own is committed only when named: a stray a tool
        # wrote never rides along unseen (246).
        unclaimed = _own_untracked(tree, path)[1]
        wrong = [p for p in add if p not in unclaimed or p in leave]
        if wrong:
            print(
                "".join(f"⚠  --add {p}: not an untracked file outside the change's folder, or named by "
                        "--leave too\\n" for p in wrong)  # fmt: skip
                + "   --add names only an untracked file `git status --porcelain` lists, from the "
                "checkout's root, that the change's folder doesn't hold. Not stamping.",
                file=sys.stderr,
            )
            return 1
        unnamed = [p for p in unclaimed if p not in add and p not in leave]
        if unnamed:
            print(
                f"⚠  untracked outside the change's folder: {', '.join(unnamed)}. Name each with "
                "--add PATH to commit it with the change, or --leave PATH to keep it out, and "
                "re-run. Not stamping.",
                file=sys.stderr,
            )
            return 1
    ''')
    rep('''    paths, err = _stage_change(tree, leave)
    ''','''    paths, err = _stage_change(tree, path, leave, add)
    ''')
    rep('''        help="a path not to stage, to commit apart; repeatable",
        ),
    ''','''        help="a path not to stage, to commit apart; repeatable",
        ),
        arg(
            "--add", action="append", default=[], metavar="PATH",
            help="an untracked file outside the change's folder to stage with it; repeatable",
        ),
    ''')
    rep('''    return cmd_ship(root, args.id, args.leave, fixed, args.through)
    ''','''    return cmd_ship(root, args.id, args.leave, fixed, args.through, args.add)
    ''')
    rep('''def _stage_change(tree: Path, leave: list[str] | tuple[str, ...]) -> tuple[list[str], str | None]:
        """Stage every path the checkout has uncommitted, untracked ones included, but `leave`, and
        never by `-A`: the paths are named after `--`. Nothing outside git. A path already staged as
        it is in the tree is listed but not added: git refuses a staged deletion's path."""
        entries = [(xy, p) for xy, p in _status_entries(tree) if p not in leave]
        add = [p for xy, p in entries if xy[1] != " "]
        paths = [p for _, p in entries]
        return paths, (_git_err(tree, "add", "--", *add) if add else None)
    ''','''def _stage_change(
        tree: Path,
        path: Path,
        leave: list[str] | tuple[str, ...],
        add: list[str] | tuple[str, ...] = (),
    ) -> tuple[list[str], str | None]:
        """Stage what change `path` owns in its checkout `tree`, but `leave`: every tracked path with
        uncommitted edits, its own untracked files (`_own_untracked()`) and the untracked paths `add`
        names; never by `-A`: the paths are named after `--`. Nothing outside git. A path already
        staged as it is in the tree is listed but not added: git refuses a staged deletion's path."""
        own = set(_own_untracked(tree, path)[0]) | set(add)
        entries = [
            (xy, p) for xy, p in _status_entries(tree)
            if p not in leave and (xy != "??" or p in own)
        ]  # fmt: skip
        staging = [p for xy, p in entries if xy[1] != " "]
        paths = [p for _, p in entries]
        return paths, (_git_err(tree, "add", "--", *staging) if staging else None)


    def _own_untracked(tree: Path, path: Path) -> tuple[list[str], list[str]]:
        """The untracked paths in checkout `tree`, as `git status --porcelain -z` names them and in its
        order, split in two: the change's own, under its folder `path` or a `STATE_FILES` path its
        `new` wrote, and the rest, unclaimed, which nothing in the change says it wrote (246)."""
        folder = path.resolve().relative_to(tree.resolve()).as_posix() + "/"
        state = {f"{HOST_DIR}/{name}" for name in STATE_FILES}
        own, unclaimed = [], []
        for xy, p in _status_entries(tree):
            if xy == "??":
                (own if p.startswith(folder) or p in state else unclaimed).append(p)
        return own, unclaimed
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_sdlc.py -k "untracked or added_path or adds_named or ship" 2>&1 | tail -12
Exit: 0
Output:
    >       assert sdlc.cmd_ship(root, "001") == 0
    E       AssertionError: assert 1 == 0
    E        +  where 1 = <function cmd_ship at 0x106f31260>(PosixPath('<tmp>/pytest-of-<user>/pytest-1096/test_ship_stages_beside_a_dele0/repo'), '001')
    E        +    where <function cmd_ship at 0x106f31260> = sdlc.cmd_ship

    tests/test_sdlc.py:2741: AssertionError
    ----------------------------- Captured stderr call -----------------------------
    ⚠  untracked outside the change's folder: drafts.py. Name each with --add PATH to commit it with the change, or --leave PATH to keep it out, and re-run. Not stamping.
    =========================== short test summary info ============================
    FAILED tests/test_sdlc.py::test_ship_stages_the_change_and_leaves_what_it_is_told_to
    FAILED tests/test_sdlc.py::test_ship_stages_beside_a_deletion_already_staged
    2 failed, 34 passed, 272 deselected in 7.40s

### Call 45

Command:
    python3 - <<'EOF'
    p='tests/test_sdlc.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''    assert "drafts.py" not in err.split("tool.lock")[0].split("⚠")[-1], "an added path is claimed"
    ''','''    assert "drafts.py" not in err, "an added path is claimed"
    ''')
    rep('''    assert sdlc.cmd_ship(root, "001", ["unrelated.txt"]) == 0
        assert _staged(root) == [''','''    assert sdlc.cmd_ship(root, "001", ["unrelated.txt"], add=["drafts.py", "with space.txt"]) == 0
        assert _staged(root) == [''')
    rep('''    (root / "drafts.py").write_text("x = 1\\n", encoding="utf-8")
        assert sdlc.cmd_ship(root, "001") == 0
        assert _staged(root) == [
            ".sdlc/work/001-reopen-drafts/intent.md", "drafts.py", "gone.txt", "half.txt",''','''    (root / "drafts.py").write_text("x = 1\\n", encoding="utf-8")
        assert sdlc.cmd_ship(root, "001", add=["drafts.py"]) == 0
        assert _staged(root) == [
            ".sdlc/work/001-reopen-drafts/intent.md", "drafts.py", "gone.txt", "half.txt",''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 6 tests/test_sdlc.py 2>&1 | tail -4; grep -rln "cmd_ship\|\"ship\"\|'ship'" tests/*.py
Exit: 0
Output:
    tests/test_evals.py
    tests/test_factory_decisions.py
    tests/test_board.py
    tests/test_factory_loop.py
    tests/test_findings.py
    tests/test_inbox.py
    tests/test_land.py
    tests/test_metrics.py
    tests/test_preflight.py
    tests/test_push.py
    tests/test_register_lands.py
    tests/test_resolve.py
    tests/test_retro.py
    tests/test_sdlc.py
    tests/test_ship_marker.py
    tests/test_train.py
    tests/test_readiness.py
    tests/test_release.py
    tests/test_skills.py
    tests/test_risk.py

### Call 46

Command:
    uv run --group dev pytest -q -n 8 tests/test_base_ci.py tests/test_adoption.py tests/test_archive.py tests/test_config_resolution.py tests/test_cleanup.py tests/test_evals.py tests/test_board.py tests/test_findings.py tests/test_inbox.py tests/test_metrics.py tests/test_preflight.py tests/test_push.py tests/test_resolve.py tests/test_retro.py tests/test_ship_marker.py tests/test_readiness.py tests/test_release.py tests/test_skills.py tests/test_risk.py 2>&1 | grep -E "FAILED|passed|failed" | head -40
Exit: 0
Output:
    FAILED tests/test_archive.py::test_a_copy_that_isnt_mains_hands_the_close_to_mains_script[False]
    FAILED tests/test_archive.py::test_a_copy_that_isnt_mains_hands_the_close_to_mains_script[True]
    FAILED tests/test_archive.py::test_mains_script_once_handed_the_close_runs_it
    FAILED tests/test_adoption.py::test_a_repo_moved_off_the_old_folder_numbers_on_from_its_history
    FAILED tests/test_archive.py::test_a_merge_that_brings_scripts_hands_the_rest_to_the_merged_code[scripts/trackers/github.py]
    FAILED tests/test_archive.py::test_a_merge_with_no_scripts_or_already_merged_code_carries_on[files0-None]
    FAILED tests/test_adoption.py::test_a_bare_repo_runs_a_change_from_new_to_close[main]
    FAILED tests/test_archive.py::test_mains_script_that_wont_start_does_nothing
    FAILED tests/test_adoption.py::test_a_bare_repo_runs_a_change_from_new_to_close[master]
    FAILED tests/test_adoption.py::test_a_bare_repo_files_a_bug_and_closes_the_change_that_fixes_it
    FAILED tests/test_archive.py::test_the_plugins_own_close_reports_what_reaches_its_sessions
    FAILED tests/test_archive.py::test_a_close_that_cant_read_the_changes_paths_says_so
    FAILED tests/test_archive.py::test_a_change_that_reaches_nothing_reports_no_reaches
    FAILED tests/test_archive.py::test_close_records_rework_and_the_happy_path_from_the_factorys_files
    FAILED tests/test_archive.py::test_measuring_reads_each_transcript_once - Ass...
    FAILED tests/test_archive.py::test_what_the_verifier_dropped_is_counted_on_each_reviewer
    FAILED tests/test_archive.py::test_the_diffs_size_is_the_same_after_the_merge
    FAILED tests/test_findings.py::test_ship_refuses_a_deep_diff_whose_note_says_nothing_of_the_fresh_review
    FAILED tests/test_adoption.py::test_the_plugins_own_close_runs_mains_code_then_the_merged_code
    22 failed, 2007 passed, 29 skipped in 218.82s (0:03:38)

### Call 47

Command:
    grep -n '"ship"\|cmd_ship' tests/test_archive.py tests/test_adoption.py tests/test_findings.py | head -30
Exit: 0
Output:
    tests/test_findings.py:472:    assert sdlc.cmd_ship(root, "001") == 0
    tests/test_findings.py:688:    assert sdlc.cmd_ship(root, "001") == 1
    tests/test_findings.py:692:    assert sdlc.cmd_ship(root, "001") == 0, capsys.readouterr().err
    tests/test_findings.py:716:    assert sdlc.cmd_ship(root, "001") == 0
    tests/test_findings.py:735:    assert sdlc.cmd_ship(root, "001") == 1
    tests/test_findings.py:744:    assert sdlc.cmd_ship(root, "001") == 0
    tests/test_findings.py:756:    assert sdlc.cmd_ship(root, "001") == 0
    tests/test_findings.py:800:    assert sdlc.cmd_ship_question(root, "001", False, False, [], []) == 0
    tests/test_adoption.py:79:    assert _run(tree, "ship", number).returncode == 0
    tests/test_adoption.py:125:    assert _run(tree, "ship", "008").returncode == 0
    tests/test_adoption.py:223:    shipped = _run(tree, "ship", "001")
    tests/test_adoption.py:325:    shipped = _run(tree, "ship", "001")
    tests/test_adoption.py:369:    assert _run(tree, "ship", "001").returncode == 0
    tests/test_adoption.py:448:    assert _run(tree, "ship", "001", path=path).returncode == 0
    tests/test_adoption.py:615:        shipped = _by(script, tree, "ship", number)
    tests/test_archive.py:98:    assert sdlc.cmd_ship(root, folder.name.split("-")[0]) == 0
    tests/test_archive.py:318:    assert sdlc.cmd_ship(root, folder.name.split("-")[0]) == 0
    tests/test_archive.py:513:    assert sdlc._run_own(script, ["ship", "001"]) == 0
    tests/test_archive.py:522:    assert sdlc._run_own(script, ["ship", "001"]) == 1
    tests/test_archive.py:535:    assert sdlc._run_own(script, ["ship", "001"]) == 1

### Call 48

Command:
    sed -n 60,130p tests/test_adoption.py; sed -n 210,230p tests/test_adoption.py; sed -n 315,330p tests/test_adoption.py; sed -n 360,372p tests/test_adoption.py; sed -n 435,450p tests/test_adoption.py; sed -n 600,620p tests/test_adoption.py
Exit: 0
Output:
        _git(root, "commit", "-q", "-m", "the plugin")
        script = root / "scripts" / "sdlc.py"

        def land(slug: str, edit, ran: str | None = None, by: Path = script) -> tuple[dict, str]:
            made = _by(script, root, "new", slug, "--worktree")
            assert made.returncode == 0, made.stderr
            tree = next((root / ".claude" / "worktrees").glob(f"*-{slug}"))
            intent = tree / ".sdlc" / "work" / tree.name / "intent.md"
            intent.write_text(
                intent.read_text(encoding="utf-8").replace("impact:\n", "impact: none\n", 1),
                encoding="utf-8",
            )
            edit(tree)
            number = tree.name.split("-")[0]
            shipped = _by(script, tree, "ship", number)
            assert shipped.returncode == 0, shipped.stderr
            # A change that edits scripts/ ships on its own code; one that doesn't, on main's.
            edits_scripts = bool(_git(tree, "status", "--porcelain", "--", "scripts"))
            assert ("ran the change's own code" in shipped.stdout) == edits_scripts, shipped.stdout
            _git(tree, "add", "-A")

### Call 49

Command:
    sed -n 200,212p tests/test_adoption.py; sed -n 620,640p tests/test_adoption.py; grep -n "def _by\|def _run" -A8 tests/test_adoption.py | head -30
Exit: 0
Output:
        assert out["ran"] == "main's code" and "Sdlc-Probe: second" in body
    36:def _run(cwd: Path, *args: str, path: str | None = None) -> subprocess.CompletedProcess:
    37-    # VIRTUAL_ENV is dropped so uv builds the script's own environment rather than reusing the one
    38-    # these tests run in, which would hide a missing dependency in the script's metadata.
    39-    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"} | GIT_ID
    40-    if path is not None:
    41-        env["PATH"] = path
    42-    return _uv(SCRIPT, cwd, args, env)
    43-
    44-
    --
    479:def _by(script: Path, cwd: Path, *args: str, ran: str | None = None, env: dict | None = None):
    480-    """`_run` with a given copy of the script, and the handoff marker set or cleared."""
    481-    dropped = ("VIRTUAL_ENV", "SDLC_CLOSE_RAN", "SDLC_OWN_SCRIPT")
    482-    extra = env or {}
    483-    env = {k: v for k, v in os.environ.items() if k not in dropped}
    484-    env |= GIT_ID | ({"SDLC_CLOSE_RAN": ran} if ran else {}) | extra
    485-    return _uv(script, cwd, args, env)
    486-
    487-

### Call 50

Command:
    python3 - <<'EOF'
    p='tests/test_adoption.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''    (tree / f"{slug}.txt").write_text("the change itself\\n", encoding="utf-8")
        assert _run(tree, "ship", number).returncode == 0''','''    (tree / f"{slug}.txt").write_text("the change itself\\n", encoding="utf-8")
        assert _run(tree, "ship", number, "--add", f"{slug}.txt").returncode == 0''')
    rep('''    shipped = _run(tree, "ship", "001")
        assert shipped.returncode == 0, shipped.stderr
        # One commit carries the code,''','''    shipped = _run(tree, "ship", "001", "--add", "feature.txt")
        assert shipped.returncode == 0, shipped.stderr
        # One commit carries the code,''')
    rep('''    shipped = _run(tree, "ship", "001")
        assert shipped.returncode == 0, shipped.stderr
        assert f"close retires bug {bug_id}" in shipped.stdout''','''    shipped = _run(tree, "ship", "001", "--add", "report.txt")
        assert shipped.returncode == 0, shipped.stderr
        assert f"close retires bug {bug_id}" in shipped.stdout''')
    rep('''        shipped = _by(script, tree, "ship", number)
            assert shipped.returncode == 0, shipped.stderr''','''        # Each new file the edit wrote is the change's own, so ship is told to add it (246).
            new = _git(tree, "ls-files", "--others", "--exclude-standard").splitlines()
            adds = [a for p in new if not p.startswith(".sdlc/") for a in ("--add", p)]
            shipped = _by(script, tree, "ship", number, *adds)
            assert shipped.returncode == 0, shipped.stderr''')
    open(p,'w').write(s)
    EOF
    sed -n 290,320p tests/test_findings.py; sed -n 85,100p tests/test_archive.py; sed -n 305,320p tests/test_archive.py; sed -n 495,540p tests/test_archive.py
Exit: 0
Output:
        )
        assert sdlc._run_own(script, ["ship", "001"]) == 1
        captured = capsys.readouterr()
        assert "■ refused" in captured.out and "⚠  no" in captured.err
        assert "running this copy instead" not in captured.err


    def test_a_refusal_said_only_on_stderr_stands(tmp_path, capsys) -> None:
        """Ship's refusals are a `⚠` on stderr and nothing on stdout: never taken for a crash, or the
        old code would run and write what the new code refused."""
        script = _script(
            tmp_path,
            "import sys\nprint('⚠  001-thing: refused. Not stamping.', file=sys.stderr)\nsys.exit(1)\n",
        )
        assert sdlc._run_own(script, ["ship", "001"]) == 1
        err = capsys.readouterr().err
        assert "Not stamping." in err and "running this copy instead" not in err


    def test_a_change_script_that_cant_start_hands_back(tmp_path, capsys) -> None:

### Call 51

Command:
    uv run --group dev pytest -q -x tests/test_archive.py::test_measuring_reads_each_transcript_once tests/test_findings.py::test_ship_refuses_a_deep_diff_whose_note_says_nothing_of_the_fresh_review 2>&1 | grep -E "⚠|Error|^E " | head -10
Exit: 0
Output:
    E       AssertionError: assert 1 == 0
    E        +  where 1 = <function cmd_ship at 0x109308180>(PosixPath('<tmp>/pytest-of-<user>/pytest-1100/test_measuring_reads_each_tran0/repo'), '001')
    E        +    where <function cmd_ship at 0x109308180> = sdlc.cmd_ship
    tests/test_archive.py:778: AssertionError
    ⚠  untracked outside the change's folder: lib.py, tests/test_lib.py. Name each with --add PATH to commit it with the change, or --leave PATH to keep it out, and re-run. Not stamping.

### Call 52

Command:
    grep -n "cmd_ship" tests/test_archive.py; sed -n 455,475p tests/test_findings.py
Exit: 0
Output:
        )
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "config")
        _git(root, "checkout", "-q", "main")
        _git(root, "merge", "-q", "--ff-only", "001-reopen-drafts")
        _git(root, "checkout", "-q", "001-reopen-drafts")
        (root / "drafts").mkdir()
        (root / "drafts" / "store.py").write_text("x = 1\n", encoding="utf-8")
        _write(folder, FINDINGS)
        assert sdlc.cmd_ship(root, "001") == 1
        assert "Fresh review" in capsys.readouterr().err
        _write(folder, FINDINGS.replace("> The note.\n", "> The note.\n> Fresh review: ran\n"))
        assert sdlc.cmd_ship(root, "001") == 1, "a deep diff gets the security review too (143)"
        assert "Security review" in capsys.readouterr().err
        note = "> The note.\n> Fresh review: ran\n> Security review: ran\n> Docs review: ran\n"
        _write(folder, FINDINGS.replace("> The note.\n", note))
        assert sdlc.cmd_ship(root, "001") == 0


    AGENTS = """\

### Call 53

Command:
    python3 - <<'EOF'
    import re
    p='tests/test_archive.py'
    s=open(p).read()
    s,n=re.subn(r'sdlc\.cmd_ship\(root, (folder\.name\.split\("-"\)\[0\]|"001")\) == 0', r'_ship_all(root, \1) == 0', s)
    print(n)
    anchor='def _shipped(\n'
    helper='''def _ship_all(root: Path, ident: str) -> int:
        """`sdlc.cmd_ship()` with every untracked file outside the change's folder named by `--add`
        (246): these tests are about close, and each such file is the change's own."""
        folder = sdlc._one_change(root, ident)
        tree = Path(sdlc._git(folder, "rev-parse", "--show-toplevel"))
        return sdlc.cmd_ship(root, ident, add=sdlc._own_untracked(tree, folder)[1])


    '''
    assert s.count(anchor)==1
    s=s.replace(anchor, helper+anchor)
    open(p,'w').write(s)
    p='tests/test_findings.py'
    s=open(p).read()
    old='''    (root / "drafts" / "store.py").write_text("x = 1\\n", encoding="utf-8")
        _write(folder, FINDINGS)
        assert sdlc.cmd_ship(root, "001") == 1
        assert "Fresh review" in capsys.readouterr().err'''
    assert s.count(old)==1
    s=s.replace(old,'''    (root / "drafts" / "store.py").write_text("x = 1\\n", encoding="utf-8")
        _git(root, "add", "--", "drafts/store.py")  # the change's own file, tracked (246)
        _write(folder, FINDINGS)
        assert sdlc.cmd_ship(root, "001") == 1
        assert "Fresh review" in capsys.readouterr().err''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 8 tests/test_archive.py tests/test_adoption.py tests/test_findings.py 2>&1 | grep -E "FAILED|passed|failed" | head
Exit: 0
Output:
    11
    259 passed in 42.68s

### Call 54

Command:
    sed -n 1,80p tests/test_preflight.py | grep -v "^$" | head -70
Exit: 0
Output:
    created: 2026-10-01
    updated: 2026-10-01
    idea:
    depends_on:
    closes: [12, 15]
    ---
    # 001 — Reopen drafts
    """
    CHECKS = """\
    # Acceptance checks
    > The note.
    ## The list reopens a draft
    ```sh
    true
    ```
    """
    FULL = (
        "Fix F2 and F4, then commit this, touching sensitive paths <a> and <b>, "
        "without the fresh review (<why>), with how to recover it shown, "
        "with the context update shown, the nits shown recorded in .sdlc/work/inbox.md, "

### Call 55

Command:
    grep -n "def _repo\|def _change\|def test_preflight\|cmd_preflight" tests/test_preflight.py | head -20
Exit: 0
Output:
    145:def test_preflight_parts_equal_the_single_commands(change, capsys) -> None:
    147:    code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    168:def test_preflight_writes_nothing(change, capsys) -> None:
    171:    sdlc.cmd_preflight(root, "001")
    177:def test_preflight_exits_1_on_a_part_s_problems_and_prints_every_part(change, capsys) -> None:
    180:    code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    186:def test_preflight_names_the_branches_that_apply(change, capsys) -> None:
    190:    _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    193:    _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    236:def test_preflight_refuses_an_unknown_id(change, capsys) -> None:
    238:    assert sdlc.cmd_preflight(root, "009") == 1
    435:def test_preflight_and_nits_are_allowed_without_a_prompt() -> None:
    490:    sdlc.cmd_preflight(root, "001")
    494:def test_preflight_passes_security(change, capsys) -> None:
    510:def test_preflight_passes_behaviour(change, capsys) -> None:
    533:def test_preflight_names_none_of_the_passes_on_a_factory_run(change, capsys) -> None:
    556:def test_preflight_passes_ui(change, capsys) -> None:
    690:def test_preflight_preview_lists_findings_paths_and_stamp(change, capsys) -> None:
    714:def test_preflight_preview_without_findings_says_none(change, capsys) -> None:
    720:def test_preflight_preview_is_cut_past_forty_lines(change, capsys) -> None:

### Call 56

Command:
    sed -n 100,200p tests/test_preflight.py
Exit: 0
Output:
        assert code == 1
        assert out["problems"] and all(p.startswith("checks: ") for p in out["problems"])
        assert {"undone", "nits", "closes", "checks", "context"} <= out.keys()


    def test_preflight_names_the_branches_that_apply(change, capsys) -> None:
        """The fixture has an undone item and two issues on `closes:`; a factory run's decision puts
        its file first."""
        root, folder = change
        _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
        assert out["branches"] == ["undone.md", "closes.md", "docs.md"], "scripts/ is outside tests/"
        (folder / "decision.md").write_text("DECISION: READY\n", encoding="utf-8")
        _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
        assert out["branches"] == ["factory.md", "undone.md", "closes.md"]


    # A plain change's parts: nothing undone, nothing to close, no risk, no cases.
    PLAIN = {
        "undone": {"items": []},
        "closes": {"closes": []},

### Call 57

Command:
    uv run --group dev pytest -q tests/test_preflight.py -k untracked_paths 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       KeyError: 'untracked'
    1 failed, 67 deselected in 0.23s

### Call 58

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''    parts["branches"] = ship_branches(parts, path)
        problems = [f"{name}: no merge base with {trunk!r}" for name, p in parts.items() if p is None]''','''    parts["branches"] = ship_branches(parts, path)
        problems = [f"{name}: no merge base with {trunk!r}" for name, p in parts.items() if p is None]
        # After the problems: an untracked file is a question for Step 0, never a refusal here.
        tree = Path(_git(path, "rev-parse", "--show-toplevel") or checkout)
        parts["untracked"] = _own_untracked(tree, path)[1]''')
    rep('''    then `branches`, the files beside ship's skill that these call for, and `ci`, CI on the base''','''    then `branches`, the files beside ship's skill that these call for, `untracked`, the untracked
        paths outside the change's own files (`_own_untracked()`), for Step 0 to ask about, and `ci`,
        CI on the base''')
    open(p,'w').write(s)
    EOF
    sed -n 8590,8602p scripts/sdlc.py; uv run --group dev pytest -q tests/test_preflight.py 2>&1 | tail -2
Exit: 0
Output:
        "closes.md": lambda parts, path: bool(parts["closes"]["closes"]),
        "recover.md": lambda parts, path: bool((parts["risk"] or {}).get("irreversible")),
        "fresh.md": lambda parts, path: bool((parts["risk"] or {}).get("deep")),
        "security.md": lambda parts, path: _pass_applies(parts, "security"),
        "behaviour.md": lambda parts, path: _pass_applies(parts, "behaviour"),
        "ui.md": lambda parts, path: _pass_applies(parts, "ui"),
        "docs.md": lambda parts, path: _pass_applies(parts, "docs"),
        "cases.md": lambda parts, path: bool(
            parts["cases"].get("available") and parts["cases"].get("scope")
        ),
        # Step 0 reads it on `base`'s `resolvable`; once a resolution is recorded, every later step.
        "conflict.md": lambda parts, path: (path / CONFLICTS).is_file(),
    }
    ....................................................................     [100%]
    68 passed in 23.13s

### Call 59

Command:
    grep -n "def cmd_preflight" -A12 scripts/sdlc.py
Exit: 0
Output:
    8610:def cmd_preflight(root: Path, ident: str) -> int:
    8611-    """Everything /sdlc:ship's Step 0 looks up about a change, as one JSON object: its undone
    8612-    items, the nits its diff touches, the issues it would close, its acceptance checks, the
    8613-    findings an earlier run of its review left, the sensitive and irreversible paths it touches,
    8614-    and the context docs its diff could have made wrong, each part as its own command gives it,
    8615-    then `branches`, the files beside ship's skill that these call for, `untracked`, the untracked
    8616-    paths outside the change's own files (`_own_untracked()`), for Step 0 to ask about, and `ci`,
    8617-    CI on the base
    8618-    branch's tip (`base_ci()`, with `CI_FRESH`, so a landing's preflights share one call), which
    8619-    never adds a problem. Writes no artifact, only the CI cache in the git common dir, so it is
    8620-    allowed without a prompt. Exits 1 when a part reports problems, after printing every part."""
    8621-    path = _one_change(root, ident)
    8622-    if path is None:

### Call 60

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''    paths outside the change's own files (`_own_untracked()`), for Step 0 to ask about, and `ci`,
        CI on the base
        branch's tip (`base_ci()`, with `CI_FRESH`, so a landing's preflights share one call), which
        never adds a problem.'''
    new='''    paths outside the change's own files (`_own_untracked()`), for Step 0 to ask about, and `ci`,
        CI on the base branch's tip (`base_ci()`, with `CI_FRESH`, so a landing's preflights share one
        call); neither of the last two ever adds a problem.'''
    assert old in s; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    grep -n "def test_.*ship.*skill\|ship/SKILL.md" tests/test_skills.py | head
Exit: 0
Output:
    1336:def test_ship_s_skill_stays_under_its_budget() -> None:

### Call 61

Command:
    sed -n 1320,1360p tests/test_skills.py; wc -l skills/ship/SKILL.md; grep -n "^SKILLS\|^def _skill\|^def _flat\|^def _text" tests/test_skills.py | head
Exit: 0
Output:
    def test_the_rule_matcher_can_fail() -> None:
        rule = _rule_regex("Bash(git diff *)")
        assert rule.match("git diff") and rule.match("git diff --stat HEAD")
        assert not rule.match("git difftool") and not rule.match("git commit -m x")


    def test_manifest_names_the_plugin_and_its_license() -> None:
        data = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        assert data["name"] == "sdlc", "the manifest name is what namespaces every skill"
        assert re.fullmatch(r"\d+\.\d+\.\d+", data["version"])
        # MIT, and the LICENSE file at the root says so in full.
        assert data["license"] == "MIT"
        assert (ROOT / "LICENSE").read_text(encoding="utf-8").startswith("MIT License")


    def test_marketplace_lists_both_plugins() -> None:
        data = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
         483 skills/ship/SKILL.md
    24:SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md")) + sorted(
    45:def _skill_text(skill: Path) -> str:

### Call 62

Command:
    uv run --group dev pytest -q tests/test_skills.py -k untracked_and_add 2>&1 | grep -E "^E |passed|failed" | head -3; grep -n "## Step" skills/ship/SKILL.md
Exit: 0
Output:
    E       AssertionError: roblems` names the part that has one; a problem in `checks` stops Step 1, and one in `nits` is said in Step 4. **Read each file `branches` names now,** at `${CLAUDE_PLUGIN_ROOT}/skills/ship/<file>`, and no other: whe
    E       assert ('`untracked`' in ' — Establish what\'s shipping (mechanical, no confirmation needed) ```bash cd "$(git rev-parse --show-toplevel)" && \...tep 6 passes to `sdlc.py ship` as `--leave <path>`, since `ship` stages everything els
    1 failed, 503 deselected in 0.26s
    44:## Step 0 — Establish what's shipping (mechanical, no confirmation needed)
    120:other: whether a branch applies is the script's call, never this skill's. A file's `## Step N`
    129:## Step 1 — Run the gate
    161:## Step 2 — If the diff calls for it, run the slow gate
    187:## Step 3 — Review the diff — all four passes
    256:## Step 4 — Present findings and the draft commit
    339:## Step 5 — WAIT for explicit approval
    392:## Step 6 — Land it
    462:## Step 7 — Report and stop

### Call 63

Command:
    sed -n 96,118p skills/ship/SKILL.md
Exit: 0
Output:
      unfixed. Step 4 proposes retiring the ones it fixed or made moot.
    - **`closes`**: the issues the intent's `closes:` line names, which Step 4 asks about one by one.
    - **`checks`**: the change's acceptance checks, which Step 1 shows and runs.
    - **`findings`**: what an earlier run of this review found, from the change's `findings.md`, which
      Step 3 builds on.
    - **`risk`**: the paths this diff touches that `config`'s `review.sensitive` and
      `review.irreversible` name, and `deep`, true when a sensitive one is touched. A deep diff gets
      the slow gate whatever `build_when` says (Step 2) and the fresh-context reviewer (Step 3); an
      irreversible one gets `How to recover:` in its commit (Step 4). Risk never changes the tier: it
      deepens the review, nothing else. The script reads `[review]` from the base branch's checkout,
      so a change can't lighten its own review by editing it.
    - **`context`**: the docs the context pass weighs in Step 3.
    - **`cases`**: in this plugin's own repo, the skills' cases this diff calls for (`scope`), which
      Step 1 runs; `available: false` everywhere else, and then nothing below mentions them.
    - **`branches`**: the files beside this skill this change calls for: `factory.md` (a change built
      by agents, with a `decision.md`), `undone.md`, `closes.md`, `recover.md`, `fresh.md`, then
      `security.md`, `behaviour.md`, `ui.md` and `docs.md` as `passes` applies, `cases.md`, `conflict.md`.

    Empty is the usual answer for the first three, and for `branches`. A non-empty `problems` names the
    part that has one; a problem in `checks` stops Step 1, and one in `nits` is said in Step 4.

### Call 64

Command:
    python3 - <<'EOF'
    p='skills/ship/SKILL.md'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        assert old.count("\n")==new.count("\n"), (old.count("\n"), new.count("\n"))
        s=s.replace(old,new)
    rep('''**Check the working tree for unrelated work.** If the diff mixes something else in with this
    change, say so plainly and ask whether to commit them separately. Do not silently bundle them — a
    large unrelated diff hiding a real change is how review gets skipped. Each path the human chooses
    to commit separately is one Step 6 passes to `sdlc.py ship` as `--leave <path>`, since `ship`
    stages everything else the checkout has uncommitted.
    ''','''**Check the working tree for unrelated work.** If the diff mixes something else in with this
    change, say so plainly and ask whether to commit them separately: never bundle them silently. Ask
    the same of each path in `preflight`'s `untracked`, an untracked file outside the change's folder
    that `ship` refuses until named. Step 6 passes `--add <path>` for each one the human keeps with
    the change, and `--leave <path>` for each path they choose to commit separately.
    ''')
    rep('''Then, with a `--leave <path>` for each path Step 0's approval set apart, and `--fixed F2,F4
    --through F5` after a yes that fixed:
    ''','''Then, with a `--leave <path>` for each path Step 0 set apart, an `--add <path>` for each
    untracked one it kept, and `--fixed F2,F4 --through F5` after a yes that fixed:
    ''')
    open(p,'w').write(s)
    EOF
    sed -n 444,456p skills/ship/SKILL.md
Exit: 0
Output:
    that `sdlc.py sync <NNN>` can be rerun; `/sdlc:close` renders the issue a last time anyway.

    `ship` stamps the folder shipped, says what close will retire (the seed `idea:` names, each bug
    `fixes:` names) and file from `entries.md`, and stages every path the checkout has uncommitted but
    the ones left out: the change's code, its folder (`entries.md` with it), the context docs it
    edited, and any `.sdlc/last-id` its `new` wrote (the counter, which reaches `main` this way). It prints each path it staged, and never commits. The
    commit message names `NNN-slug`, which is how the commit and its folder find each other.

    If `ship` refuses over an undone item, one was missed: give it the disposition the human approved.
    If there isn't one, stop and ask; never tick it to get past the refusal. The same goes for the
    impact: set the one approved, never one picked to get past it. Two seeds sharing the `idea:`'s
    title, or a left-out path that is already staged, is a refusal before anything is written: say
    which and stop.
    [This command modified 1 file you've previously read: skills/ship/SKILL.md. Call Read before editing.]

### Call 65

Command:
    python3 - <<'EOF'
    p='skills/ship/SKILL.md'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        assert old.count("\n")==new.count("\n")
        s=s.replace(old,new)
    rep('''`fixes:` names) and file from `entries.md`, and stages every path the checkout has uncommitted but
    the ones left out: the change's code, its folder (`entries.md` with it), the context docs it
    edited, and any `.sdlc/last-id` its `new` wrote (the counter, which reaches `main` this way). It prints each path it staged, and never commits. The
    ''','''`fixes:` names) and file from `entries.md`, and stages what the change owns but the paths left
    out: its tracked edits, the untracked files `--add` names, its folder (`entries.md` with it), the
    context docs it edited, and any `.sdlc/last-id` its `new` wrote (the counter, which reaches `main` this way). It prints each path it staged, and never commits. The
    ''')
    rep('''title, or a left-out path that is already staged, is a refusal before anything is written: say
    which and stop.
    ''','''title, a left-out path already staged, or an untracked file neither flag names, is a refusal
    before anything is written: say which and stop, and ask about an untracked file as Step 0 does.
    ''')
    open(p,'w').write(s)
    EOF
    wc -l skills/ship/SKILL.md; uv run --group dev pytest -q tests/test_skills.py 2>&1 | tail -2
Exit: 0
Output:
         483 skills/ship/SKILL.md
    ........................................................................ [100%]
    504 passed in 1.01s

### Call 66

Command:
    grep -rn "uncommitted" docs/*.md plugins/factory/README.md README.md | grep -i "ship\|stag" | head; grep -rn "\"untracked\"\|preflight.*parts\|\`branches\`" docs/REFERENCE.md | head -5
Exit: 0
Output:
    plugins/factory/README.md:71:  decision (naming the change), and stops at `stage: test` with everything **uncommitted**, and
    docs/REFERENCE.md:539:other text; a rerun files nothing twice. `ship` refuses while the register has uncommitted edits,
    docs/REFERENCE.md:946:`nits --change`, `closes`, `checks`, `findings` and `context` give it, then `branches`, the files

### Call 67

Command:
    sed -n 940,956p docs/REFERENCE.md; grep -n "sdlc.py ship\|\`ship\` stages\|stages" docs/REFERENCE.md | head
Exit: 0
Output:
    asked as text.

    `/sdlc:ship` reads all of this in one call, `sdlc.py preflight NNN`: the change's undone notes,
    the nits its diff touches, the issues on its `closes:` line, its acceptance checks, its earlier
    findings and the context docs its diff could have made wrong, each part as `undone`,
    `nits --change`, `closes`, `checks`, `findings` and `context` give it, then `branches`, the files
    beside ship's skill those parts call for, which ship reads and no others. It writes nothing, and
    setup's read-only rules allow it, `nits` and `findings` too.
    `preflight NNN --question` words ship's approval question from what its review decided
    (`--context`, `--nits`, and each issue on `closes:` once as `--closing N` or `--split N`), and
    refuses an issue left out. `preflight NNN --preview` prints what goes under the commit message in
    the question's dialog preview: each finding's id, rank and disposition, every path the diff touches,
    and the stamp line, cut past 40 lines. It writes nothing, and refuses a `findings.md` that won't
    read as `--question` does.

    `.claude/worktrees/` belongs in `.gitignore`, and `.sdlc/work/` must not be in it: `sdlc.py new` refuses
    576:it out while the change is open, `sdlc.py ship` deletes it with the fix, and `/sdlc:close` writes
    921:line the commit carries; `sdlc.py ship` refuses while a finding is `open` or `fix`, a deep
    931:the gate and the review, and committing only when `sdlc.py ship NNN --fixed F2,F4 --through F5`
    1702:read-only sub-agents as runs of theirs, never as the person's stages. A change `/sdlc-factory:land`

### Call 68

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''beside ship's skill those parts call for, which ship reads and no others. It writes nothing, and
    setup's read-only rules allow it, `nits` and `findings` too.
    '''
    new='''beside ship's skill those parts call for, which ship reads and no others, and `untracked`, each
    untracked file outside the change's folder and `.sdlc/last-id`. `sdlc.py ship` stages the change's
    tracked edits and its own folder, but refuses while an untracked file outside them is named by
    neither `--add PATH` (commit it with the change) nor `--leave PATH` (keep it out), so a file a tool
    left behind never rides along unseen. It writes nothing, and setup's read-only rules allow it,
    `nits` and `findings` too.
    '''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    p='skills/ship/behaviour.md'
    s=open(p).read()
    old='''apart: Step 6 passes a path set apart to `sdlc.py ship` as `--leave <path>`. Nothing the check wrote
    is committed unasked.'''
    new='''apart: Step 6 passes a path set apart to `sdlc.py ship` as `--leave <path>`, and one the person
    keeps as `--add <path>`. Nothing the check wrote is committed unasked.'''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 69

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''left behind never rides along unseen. It writes nothing, and setup's read-only rules allow it,
    `nits` and `findings` too.'''
    new='''left behind never rides along unseen. `preflight` writes nothing, and setup's read-only rules
    allow it, `nits` and `findings` too.'''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    grep -n "def test_land\|^def _" tests/test_land.py | head -60
Exit: 0
Output:
    2054:def _nit(folder: Path, role: str, *nits: str) -> None:
    2061:def test_land_check_shows_the_nits_it_would_file(tmp_path, capsys) -> None:
    2079:def test_land_question_names_the_nits() -> None:
    2202:def _train(root: Path, capsys, trees: list[Path], by: str = "auto") -> None:
    2210:def _stack(root: Path, tree: Path, capsys, by: str = "auto") -> dict:
    2301:def _resolving(tmp_path: Path, capsys, edit: tuple[str, str]) -> tuple[Path, Path]:
    2479:def _landing(tmp_path: Path, capsys, config: str | None = None) -> tuple[Path, Path]:
    2495:def _replies(monkeypatch, reply: str, figures: dict | None = None) -> list[list[str]]:
    2673:def _move(root: Path, n: int) -> None:
    2680:def _bound(root: Path, moves: int) -> None:
    2687:def _pass_behaviour(folder: Path, n: int) -> None:
    2693:def _agents_sections(text: str) -> list[str]:
    2872:def _asked(folder: Path, words: str = FIX_WORDS, ident: str = "R1", kind: str = "fix") -> str:
    2883:def _builder_edits(tree: Path, captured: dict):
    3030:def _already_made(root: Path, capsys, slug: str, by: str = "person") -> tuple[Path, Path, dict]:
    3179:def _land_step(folder: Path) -> dict | None:
    3184:def _committed_step(tree: Path, folder: Path, rev: str = "HEAD") -> dict | None:
    3374:def _landed_holding(tmp_path: Path, capsys) -> tuple[Path, Path]:
    3484:def test_land_check_shows_how_each_reason_was_cleared(tmp_path, capsys) -> None:
    3587:def _ci(state: str) -> dict:

### Call 70

Command:
    sed -n 141,300p tests/test_land.py
Exit: 0
Output:
        _git(root, "add", "elsewhere.txt")
        _git(root, "commit", "-q", "-m", "main moves on")

        out = _stack(root, tree, capsys)
        assert (out["state"], out["round"]) == ("stacked", 1), out
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "gate" and out["gate"]["command"] == "test ! -f broken.txt", out
        code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
        assert (code, out["verdict"]) == (0, "PASS") and out["to"].endswith("build/land-1.gate.md")
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert (out["next"], out["missing"]) == ("review", ["behaviour"]), out

        (tree / "broken.txt").write_text("", encoding="utf-8")
        code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
        assert (code, out["verdict"], out["attempt"]) == (1, "FAIL", 2)
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "stop" and "ship it by hand" in out["problems"][0], out


    @needs_uv

### Call 71

Command:
    grep -n "commit failed\|_commit_failed\|pre-commit\|def _hook" tests/test_land.py | head; sed -n 946,1010p tests/test_land.py
Exit: 0
Output:
        _hook(root, None)
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"], out["retired_nits"]) == (0, "committed", ["2026-11-17-11"]), out
        assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"
        message = _git(tree, "log", "-1", "--format=%B")
        assert message.splitlines()[-1] == "Sdlc-Landed: by=person", message
        assert f"Retired nits:\n- 2026-11-17-11: taken in by {tree.name}" in message, message
        assert _git(tree, "status", "--porcelain") == "", "nothing left uncommitted"
        shipped = _git(tree, "show", f"HEAD:{intent.relative_to(tree).as_posix()}")
        assert "stage: shipped" in shipped
        assert _git(tree, "show", "HEAD:.sdlc/work/inbox.md") == REGISTER.rstrip("\n"), "134 R1"
        held = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/entries.md")
        assert f"Retire 2026-11-17-11: taken in by {tree.name}" in held


    REGISTER = """# Ideas

    > The register.

    ## [2026-11-17-1] [nit] A nit no change names

### Call 72

Command:
    grep -n "reviewed=False" tests/test_land.py | head -5; grep -n "def _sdlc" -A12 plugins/factory/scripts/factory.py | head -16
Exit: 0
Output:
    1296:    tree = _ready(root, "rebuilt", "rebuilt's one", reviewed=False)
    6740:def _sdlc(args: list[str], cwd: Path) -> tuple[int, dict | None, str]:
    6741-    """Run `sdlc.py <args>` of this factory's own version from `cwd`, and return its exit, its
    6742-    JSON when it printed one, and its output. Text mode in UTF-8, no shell, nothing on stdin."""
    6743-    path, why = sdlc_path()
    6744-    if path is None:
    6745-        return 1, None, why or ""
    6746-    uv = shutil.which("uv")
    6747-    argv = [uv, "run", "--quiet", "--script"] if uv else [sys.executable]
    6748-    env = {k: v for k, v in os.environ.items() if k not in UNSET_FOR_SDLC}
    6749-    try:
    6750-        done = subprocess.run(
    6751-            [*argv, str(path), *args], cwd=cwd, capture_output=True, encoding="utf-8",
    6752-            errors="replace", stdin=subprocess.DEVNULL, env=env, timeout=SDLC_TIMEOUT,

### Call 73

Command:
    sed -n 405,416p tests/test_land.py; uv run --group dev pytest -q tests/test_land.py -k "stray or snapshot_refuses" 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
        assert "By: code" in landed and "Fresh review: skipped" in landed


    CHECKS = "# Checks\n\n> Acceptance checks.\n\n## It runs\n\n```sh\ntrue\n```\n"


    def _folder(tree: Path) -> Path:
        return tree / ".sdlc" / "work" / tree.name


    def _held(tree: Path) -> Path:
        """134: a root whose register is the change's `entries.md`, so `sdlc.py`'s own readers read
            after the snapshot is left out and named in `left`. R8: a rerun after a failed commit leaves
    E       AssertionError: {'change': '001-strays', 'state': 'refused', 'refusals': ["sdlc.py ship refused: ⚠  untracked outside the change's fol...--add PATH to commit it with the change, or --leave PATH to keep it out, and re-run. Not stampi
    E       assert (1 == 1 and 'hook says no' in "sdlc.py ship refused: ⚠  untracked outside the change's folder: drafts.py, tool.lock. Name each with --add PATH to commit it with the change, or --leave PATH to keep it out, and re-run. Not stam
    E       AssertionError: {'change': '001-unsnapped', 'state': 'refused', 'refusals': ["sdlc.py ship refused: ⚠  untracked outside the change's ...--add PATH to commit it with the change, or --leave PATH to keep it out, and re-run. Not stampi
    E       assert ('tool.lock' in "sdlc.py ship refused: ⚠  untracked outside the change's folder: tool.lock. Name each with --add PATH to commit it with the change, or --leave PATH to keep it out, and re-run. Not stamping." and 'snapshot' in
    2 failed, 106 deselected in 2.31s

### Call 74

Command:
    grep -n "^SHIP_REFUSED\|^ENTRIES\|^UNMERGED" plugins/factory/scripts/landing.py
Exit: 0
Output:
    55:SHIP_REFUSED = "sdlc.py ship refused to ship it: run /sdlc:ship {id} by hand to see why"
    889:ENTRIES = "entries.md"
    1574:UNMERGED = ("DD", "AU", "UD", "UA", "DU", "AA", "UU")

### Call 75

Command:
    sed -n 45,60p plugins/factory/scripts/landing.py; grep -n "ENTRIES\b" tests/test_modules.py | head -3; grep -n "landing.ENTRIES\|landing\.\w* == sdlc" tests/*.py | head -5
Exit: 0
Output:
    import tempfile
    from collections.abc import Iterator
    from contextlib import ExitStack, contextmanager
    from pathlib import Path

    factory = None  # factory.py's own names, bound by factory.py right after it loads this file


    # What the board shows for a stop `sdlc.py ship` caused, whose own words are its stderr.
    SHIP_REFUSED = "sdlc.py ship refused to ship it: run /sdlc:ship {id} by hand to see why"


    # The plain line for each why `_amend_record()` gives, by its opening words: what failed and what
    # to do, for the board's card; the raw words stay under it. `{id}` is the change's number,
    # `{rest}` what follows the colon (the paths, for the uncommitted one).
    tests/test_land.py:420:    source = _folder(tree) / factory.landing.ENTRIES
    tests/test_land.py:2094:    register = (folder / factory.landing.ENTRIES).read_text(encoding="utf-8")
    tests/test_land.py:2101:    assert (folder / factory.landing.ENTRIES).read_text(encoding="utf-8") == register, (
    tests/test_land.py:2228:    register = folder / factory.landing.ENTRIES
    tests/test_land.py:3488:    assert factory.landing.ENTRIES == sdlc.ENTRIES

### Call 76

Command:
    sed -n 3478,3492p tests/test_land.py
Exit: 0
Output:
        assert sorted(tags) == ["bug", "idea", "nit"], held
        register = _git(tree, "show", "HEAD:.sdlc/work/inbox.md")
        for e in sdlc.parse_entries(held):
            assert e["id"] not in register and e["title"] not in register


    @needs_uv
    def test_the_entries_factory_holds_are_the_ones_close_files(tmp_path, capsys) -> None:
        """134 R13: `sdlc.py` reads what `_dispose()` and `retire_nits()` wrote, with its own parsing,
        which the factory's copies match; and close files every entry and retires the nit."""
        assert factory.landing.ENTRIES == sdlc.ENTRIES
        assert factory.landing.RETIRE_RE.pattern == sdlc.RETIRE_LINE_RE.pattern
        root, tree = _landed_holding(tmp_path, capsys)
        folder = _folder(tree)
        held = sdlc.held_entries((folder / factory.landing.ENTRIES).read_text(encoding="utf-8"))

### Call 77

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    def rep(old,new,count=1):
        global s
        assert s.count(old)==count, (old, s.count(old))
        s=s.replace(old,new)
    rep('''# What the board shows for a stop `sdlc.py ship` caused, whose own words are its stderr.
    SHIP_REFUSED = "sdlc.py ship refused to ship it: run /sdlc:ship {id} by hand to see why"
    ''','''# What the board shows for a stop `sdlc.py ship` caused, whose own words are its stderr.
    SHIP_REFUSED = "sdlc.py ship refused to ship it: run /sdlc:ship {id} by hand to see why"
    # What `sdlc.py new` writes under `.sdlc/` beside a change's folder: `sdlc.py`'s `STATE_FILES`,
    # pinned by a test. A change's own, never an untracked file the landing has to place (246).
    STATE_FILES = ("last-id",)
    # The plain line for a landing that can't tell the build's new files from a stray (246 R8).
    UNSNAPPED = (
        "untracked files the landing can't place, with no snapshot of the build: add or remove each, "
        "then rerun the landing, or ship it by hand"
    )
    ''')
    # Compute before the first write in the stage-test path.
    rep('''        if "cases" in ready_["before"]:
                why = f"its skills' cases haven't run: run factory.py cases {num}"
                return factory.emit({**out, "refusals": [why]}, 1)
    ''','''        if "cases" in ready_["before"]:
                why = f"its skills' cases haven't run: run factory.py cases {num}"
                return factory.emit({**out, "refusals": [why]}, 1)
            flags, out["left"], why = _ship_args(root, folder)
            if why:
                return _land_refused(root, folder, out, why, UNSNAPPED)
    ''')
    rep('''        factory._record_land(root, folder, "ship")
            code, _, said = factory._sdlc(["ship", folder.name], root)
            if code:
                why = f"sdlc.py ship refused: {said.strip()[-500:]}"
                plain = SHIP_REFUSED.format(id=folder.name.split("-")[0])
                return _land_refused(root, folder, out, why, plain)
            # The nits the change took in are retired at close''','''        factory._record_land(root, folder, "ship")
            code, _, said = factory._sdlc(["ship", folder.name, *flags], root)
            if code:
                why = f"sdlc.py ship refused: {said.strip()[-500:]}"
                plain = SHIP_REFUSED.format(id=folder.name.split("-")[0])
                return _land_refused(root, folder, out, why, plain)
            # The nits the change took in are retired at close''')
    rep('''        # the first run would have. Its disposals, checks and impact ran before ship stamped it.
            factory._record_land(root, folder, "ship")
            code, _, said = factory._sdlc(["ship", folder.name], root)''','''        # the first run would have. Its disposals, checks and impact ran before ship stamped it.
            flags, out["left"], why = _ship_args(root, folder)
            if why:
                return _land_refused(root, folder, out, why, UNSNAPPED)
            factory._record_land(root, folder, "ship")
            code, _, said = factory._sdlc(["ship", folder.name, *flags], root)''')
    rep('''def _land_commit(
    ''','''def _ship_args(root: Path, folder: Path) -> tuple[list[str], list[str], str | None]:
        """What the landing passes `sdlc.py ship` for the untracked files in worktree `root` outside
        change `folder` and `STATE_FILES` (246 R7, R8): `--add` for each the newest build round's
        snapshot names, which the reviewers and the gate saw, and `--leave` for every other, a stray
        written after it, which is also returned as `left`; with such files and no snapshot, no flags
        and why the landing refuses. Read from `git status`, so a rerun after a failed commit finds
        the build's files already staged, and leaves the same strays out."""
        entries = _status_entries(root)
        if entries is None:
            return [], [], "git status failed in the change's worktree"
        own = (f"{folder.resolve().relative_to(root.resolve()).as_posix()}/",)
        state = {f".sdlc/{name}" for name in STATE_FILES}
        found = [p for xy, p in entries if xy == "??" and not p.startswith(own) and p not in state]
        if not found:
            return [], [], None
        snap = factory.read_snapshot(folder, factory.build_round(folder))
        if snap is None:
            return [], [], (
                f"untracked outside the change's folder, with no snapshot of build round "
                f"{factory.build_round(folder)} to say whether the build wrote them: {', '.join(found)}"
            )
        left = [p for p in found if p not in snap]
        flags = [f for p in found for f in (("--add", p) if p in snap else ("--leave", p))]
        return flags, left, None


    def _land_commit(
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "stray or snapshot_refuses" 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    2 passed, 106 deselected in 2.83s

### Call 78

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    old='''    assert factory.landing.ENTRIES == sdlc.ENTRIES
        assert factory.landing.RETIRE_RE.pattern == sdlc.RETIRE_LINE_RE.pattern
    '''
    new='''    assert factory.landing.ENTRIES == sdlc.ENTRIES
        assert factory.landing.RETIRE_RE.pattern == sdlc.RETIRE_LINE_RE.pattern
        assert factory.landing.STATE_FILES == sdlc.STATE_FILES, "246: what `new` writes is the change's"
    '''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 8 tests/test_land.py tests/test_train.py tests/test_register_lands.py tests/test_factory_ui.py tests/test_factory_eval.py 2>&1 | grep -E "FAILED|passed|failed" | head -30
Exit: 0
Output:
    E        +  where 1 = <function cmd_ship at 0x107e44220>(PosixPath('<tmp>/pytest-of-<user>/pytest-1110/popen-gw6/test_a_failed_close_commit_kee0/repo/.claude/worktrees/001-reopen'), '001
      created  worktree <tmp>/pytest-of-<user>/pytest-1110/popen-gw6/test_a_failed_close_commit_kee0/repo/.claude/worktrees/001-reopen  (branch 001-reopen, from main, main checkout /private/
      created  <tmp>/pytest-of-<user>/pytest-1110/popen-gw6/test_a_failed_close_commit_kee0/repo/.claude/worktrees/001-reopen/.sdlc/work/001-reopen/intent.md  (plugin template)
        next: fill in <tmp>/pytest-of-<user>/pytest-1110/popen-gw6/test_a_failed_close_commit_kee0/repo/.claude/worktrees/001-reopen/.sdlc/work/001-reopen/intent.md (Problem → Outcome → Appr
    FAILED tests/test_train.py::test_close_refuses_a_branch_carrying_another_change
    FAILED tests/test_land.py::test_a_batch_with_checks_a_note_and_an_irreversible_path_lands_through_factory_alone
    FAILED tests/test_train.py::test_the_handoff_passes_the_hold_and_the_child_takes_no_lock
    FAILED tests/test_train.py::test_close_holds_the_lock_from_its_merge_to_its_close
    FAILED tests/test_register_lands.py::test_close_files_and_retires_in_the_close_commit
    FAILED tests/test_register_lands.py::test_close_refuses_a_held_id_the_base_holds_otherwise_before_merging
    FAILED tests/test_register_lands.py::test_a_close_rerun_files_each_entry_once
    FAILED tests/test_register_lands.py::test_close_refuses_a_held_file_it_cant_read
    FAILED tests/test_register_lands.py::test_close_commits_only_its_own_register_edits
    FAILED tests/test_register_lands.py::test_two_landings_and_an_idea_never_conflict_on_the_register
    FAILED tests/test_register_lands.py::test_close_leaves_a_register_it_cannot_merge_into_and_says_why[refusals]
    FAILED tests/test_register_lands.py::test_close_leaves_a_register_it_cannot_merge_into_and_says_why[changed]
    FAILED tests/test_register_lands.py::test_a_failed_close_commit_keeps_another_sessions_register_edit
    FAILED tests/test_register_lands.py::test_close_and_inbox_commit_keep_both_entries
    FAILED tests/test_register_lands.py::test_ship_leaves_the_register_as_the_base_has_it
    15 failed, 328 passed, 1 skipped in 223.12s (0:03:43)

### Call 79

Command:
    grep -n "cmd_ship\|\"ship\"" tests/test_register_lands.py tests/test_train.py | head -20; uv run --group dev pytest -q -x tests/test_land.py::test_a_batch_with_checks_a_note_and_an_irreversible_path_lands_through_factory_alone 2>&1 | grep -E "^E |⚠" | head -5
Exit: 0
Output:
    tests/test_register_lands.py:86:    assert sdlc.cmd_ship(tree, folder.name[:3]) == 0
    tests/test_register_lands.py:117:    assert sdlc.cmd_ship(tree, folder.name[:3]) == 1
    tests/test_train.py:95:    assert sdlc.cmd_ship(tree, branch.split("-")[0]) == 0
    tests/test_train.py:224:    shipped = by(tree, "ship", "001")
    E               AssertionError: {'state': 'refused', 'refusals': ["uncommitted outside the change's folder: 002-deployed.txt, deploy/run.sh"]}

### Call 80

Command:
    sed -n 70,90p tests/test_register_lands.py; sed -n 85,98p tests/test_train.py; sed -n 210,228p tests/test_train.py; grep -n "002-deployed\|deploy/run.sh" tests/test_land.py | head
Exit: 0
Output:
            return uv_script(script, cwd, args, _close_env(), timeout=600)

        made = by(root, "new", "lock-probe", "--worktree")
        assert made.returncode == 0, made.stderr
        tree = next((root / ".claude" / "worktrees").glob("*-lock-probe"))
        intent = tree / ".sdlc" / "work" / tree.name / "intent.md"
        intent.write_text(intent.read_text("utf-8").replace("impact:\n", "impact: none\n", 1), "utf-8")
        with (tree / "scripts" / "sdlc.py").open("a", encoding="utf-8") as f:
            f.write("\n# a change to the script, so close hands itself to the merged code\n")
        shipped = by(tree, "ship", "001")
        assert shipped.returncode == 0, shipped.stderr
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", f"ship {tree.name}")
        start = time.monotonic()
    500:        "- RECOVER: deploy/: fix forward: a release without deploy/run.sh\n",
    517:    assert by[full.name]["recover"] == ["deploy/: fix forward: a release without deploy/run.sh"]
    1895:    assert "deploy/run.sh" in prompt and "- RECOVER:" in prompt and "- UNDONE:" in prompt
    1905:    assert batch["batch"] == [] and "no How to recover for deploy/run.sh" in " ".join(
    2314:        f.write("- RECOVER: deploy/: fix forward: a release without deploy/run.sh\n")
    2337:    assert "How to recover:\n- deploy/: fix forward: a release without deploy/run.sh" in bodies

### Call 81

Command:
    sed -n 2290,2330p tests/test_land.py; grep -n "uncommitted outside the change's folder" plugins/factory/scripts/*.py scripts/*.py
Exit: 0
Output:
        with (_folder(deployed) / "decision.md").open("a", encoding="utf-8") as f:
            f.write("- RECOVER: deploy/: fix forward: a release without deploy/run.sh\n")

        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert [c["change"] for c in batch["batch"]] == [checked.name, deployed.name]
        assert batch["excluded"] == [] and batch["clear"] is False
        assert [c["build"] for c in batch["batch"]] == [False] * 2, "185 R10: no build on the base"
        question = batch["question"]
        for clause in ("its acceptance checks run as shown", "undone notes carried or dropped",
                       "with how to recover shown"):  # fmt: skip
            assert clause in question, question

        # The person's yes; then the train, as the skill's Step 3 runs it: the checks first, each
        # change committed, stacked (each numbered locally conflicts on `.sdlc/last-id` alone, which
        # settles itself), reviewed as stacked, and closed in order.
        readings = drive_train(factory, root, capsys, [checked, deployed], "person", strict=True)
        assert readings[0]["next"] == "commit" and readings[0]["before"] == ["accept"], readings[0]

    plugins/factory/scripts/landing.py:74:    "uncommitted outside the change's folder": (
    plugins/factory/scripts/landing.py:1686:        return f"uncommitted outside the change's folder: {', '.join(stray)}"

### Call 82

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''def _folder(tree: Path) -> Path:
        return tree / ".sdlc" / "work" / tree.name
    ''','''def _folder(tree: Path) -> Path:
        return tree / ".sdlc" / "work" / tree.name


    def _resnap(tree: Path) -> None:
        """Build round 1's snapshot taken again, as the build left the tree: the files it wrote are
        the ones the landing adds (246)."""
        hashes = factory._tree_hashes(tree, "main")
        factory.snapshot_path(_folder(tree), 1).write_text(
            "".join(f"{digest}  {p}\\n" for p, digest in hashes.items()), encoding="utf-8"
        )
    ''')
    rep('''    (tree / "drafts.py").write_text("x = 1\\n", encoding="utf-8")
        hashes = factory._tree_hashes(tree, "main")
        factory.snapshot_path(folder, 1).write_text(
            "".join(f"{digest}  {p}\\n" for p, digest in hashes.items()), encoding="utf-8"
        )
        (tree / "tool.lock")''','''    (tree / "drafts.py").write_text("x = 1\\n", encoding="utf-8")
        _resnap(tree)
        (tree / "tool.lock")''')
    rep('''        f.write("- RECOVER: deploy/: fix forward: a release without deploy/run.sh\\n")

        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert [c["change"] for c in batch["batch"]] == [checked.name, deployed.name]
        assert batch["excluded"] == [] and batch["clear"] is False''','''        f.write("- RECOVER: deploy/: fix forward: a release without deploy/run.sh\\n")
        for tree in (checked, deployed):
            _resnap(tree)

        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert [c["change"] for c in batch["batch"]] == [checked.name, deployed.name]
        assert batch["excluded"] == [] and batch["clear"] is False''')
    open(p,'w').write(s)
    p='tests/test_register_lands.py'
    s=open(p).read()
    old='''    assert sdlc.cmd_ship(tree, folder.name[:3]) == 0
        _git(tree, "commit", "-q", "-m", f"ship {folder.name}")'''
    assert s.count(old)==1
    s=s.replace(old,'''    assert sdlc.cmd_ship(tree, folder.name[:3], add=[f"{folder.name}.txt"]) == 0
        _git(tree, "commit", "-q", "-m", f"ship {folder.name}")''')
    open(p,'w').write(s)
    p='tests/test_train.py'
    s=open(p).read()
    old='''    assert sdlc.cmd_ship(tree, branch.split("-")[0]) == 0'''
    assert s.count(old)==1
    s=s.replace(old,'''    assert sdlc.cmd_ship(tree, branch.split("-")[0], add=[f"{branch}.txt"]) == 0''')
    open(p,'w').write(s)
    EOF
    sed -n 105,125p tests/test_register_lands.py
Exit: 0
Output:
        assert INBOX not in _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
        assert _git(tree, "show", f"HEAD:{INBOX}") == REGISTER.rstrip("\n")


    def test_ship_refuses_an_uncommitted_register_edit(tmp_path, capsys) -> None:
        """R11: an entry appended the old way is refused before anything is stamped."""
        root = _repo(tmp_path)
        tree, folder = _open(root, "reopen")
        (tree / INBOX).write_text(REGISTER + "\n" + _entry("2026-10-02-1", "Old way"), "utf-8")
        before = (folder / "intent.md").read_text(encoding="utf-8")
        capsys.readouterr()
        assert sdlc.cmd_ship(tree, folder.name[:3]) == 1
        err = capsys.readouterr().err
        assert "never edits the register" in err and sdlc.ENTRIES in err and "/sdlc:idea" in err
        assert (folder / "intent.md").read_text(encoding="utf-8") == before


    def test_close_files_and_retires_in_the_close_commit(tmp_path, capsys, monkeypatch) -> None:
        """R4: the seed `idea:` names, the bug `fixes:` names and the retired nit leave, the held
        entries arrive, all in the one `Close` commit, whose parent is the change's commit."""

### Call 83

Command:
    uv run --group dev pytest -q -n 8 tests/test_register_lands.py tests/test_train.py tests/test_land.py::test_a_batch_with_checks_a_note_and_an_irreversible_path_lands_through_factory_alone tests/test_land.py::test_the_entries_factory_holds_are_the_ones_close_files tests/test_land.py::test_land_commits_the_builds_new_file_and_leaves_a_stray 2>&1 | grep -E "FAILED|passed|failed|^E " | head -20
Exit: 0
Output:
    201 passed, 1 skipped in 178.51s (0:02:58)

### Call 84

Command:
    grep -n "filed_nits\|committed\`\|sdlc.py ship\|every path" plugins/factory/skills/land/*.md plugins/factory/README.md | head -12
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:205:  `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by:` lines (its `filed_nits`, ids from the
    plugins/factory/skills/land/SKILL.md:207:  assumed decision confirmed. Then it sets the approver's impact, runs `sdlc.py ship` (stamped
    plugins/factory/skills/land/SKILL.md:208:  shipped, every path staged), adds a `Retire` line to `entries.md` for each open nit on a
    plugins/factory/README.md:33:  moves `stage:` only as far as `test`: `shipped` is `sdlc.py ship`'s alone.

### Call 85

Command:
    sed -n 200,216p plugins/factory/skills/land/SKILL.md; grep -n "lines <=\|budget" tests/test_factory_docs.py tests/test_skills.py | grep -i land | head
Exit: 0
Output:
    - **`commit`**: `land <NNN> --by`, in the change's worktree. It refuses, before writing anything,
      a change whose checks haven't passed on it as it stands or whose cases haven't run. On `--by
      person` it writes each disposition (a carried item's seed held in the change's `entries.md`,
      ticked `→ seed: <id>`; a bug held there with its `Severity:` and `Paths:`, ticked `→ bug: <id>`;
      a dropped one ticked `→ dropped: <reason>`), files each nit to file as a `[nit]` entry with its
      `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by:` lines (its `filed_nits`, ids from the
      same `next-entry` call; one already filed for the change is never filed twice), and ticks each
      assumed decision confirmed. Then it sets the approver's impact, runs `sdlc.py ship` (stamped
      shipped, every path staged), adds a `Retire` line to `entries.md` for each open nit on a
      `Nits taken in:` line in its intent's Approach or spec's Requirements (its `retired_nits`; an
      id anywhere else retires nothing), and commits with the change's composed message
      (`Retired nits:`, `Carried forward:`, `Dropped:` and `How to recover:` in it, as ship's). The
      change's branch never edits the register: close files what `entries.md` holds, and retires the
      seed, the bugs and the nits, in its `Close` commit.
    - **`stack`**: `resolve <NNN> --onto <onto>`, the change rebased onto the stacked commit of the
      change before it (the base branch's tip for the first), its records amended in first;
      `.sdlc/last-id` settles itself (the higher number).

### Call 86

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    old='''  assumed decision confirmed. Then it sets the approver's impact, runs `sdlc.py ship` (stamped
      shipped, every path staged), adds a `Retire` line to `entries.md` for each open nit on a
      `Nits taken in:` line'''
    new='''  assumed decision confirmed. Then it sets the approver's impact, runs `sdlc.py ship` (stamped
      shipped, the change's files staged; an untracked file the newest build round's snapshot doesn't
      name is left out and listed as `left`, and with no snapshot it refuses), adds a `Retire` line
      to `entries.md` for each open nit on a `Nits taken in:` line'''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_factory_docs.py tests/test_modules.py tests/test_feature_map.py 2>&1 | tail -2
Exit: 0
Output:
    .......................                                                  [100%]
    599 passed in 2.70s

### Call 87

Command:
    uv run --group dev ruff format scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py plugins/factory/scripts/run_state.py tests/test_sdlc.py tests/test_land.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_preflight.py tests/test_skills.py tests/test_archive.py tests/test_adoption.py tests/test_metrics.py tests/test_modules.py tests/test_register_lands.py tests/test_train.py tests/test_findings.py && uv run --group dev ruff check . && git status --short
Exit: 1
Output:
        --> tests/test_land.py:1040:5
         |
    1038 |     root = _repo(tmp_path)
    1039 |     tree = _ready(root, "strays", "strays' one")
    1040 |     folder = _folder(tree)
         |     ^^^^^^
    1041 |     (tree / "drafts.py").write_text("x = 1\n", encoding="utf-8")
    1042 |     _resnap(tree)
         |
    help: Remove assignment to unused variable `folder`
         |
    1039 |     tree = _ready(root, "strays", "strays' one")
         -     folder = _folder(tree)
    1040 +     _folder(tree)
    1041 |     (tree / "drafts.py").write_text("x = 1\n", encoding="utf-8")
         |
    note: This is an unsafe fix and may change runtime behavior

    Found 4 errors.
    1 unsafe fix available with `--fix --unsafe-fixes`.

### Call 88

Command:
    sed -n 4296,4312p scripts/sdlc.py; sed -n 8612,8623p scripts/sdlc.py
Exit: 0
Output:
        untracked path (`_own_untracked()`'s unclaimed) refuses until `add` or `leave` names it (246). The register is never edited here: close retires the seeds and bugs the
        change names and files what its `entries.md` holds (`register_plan()`), so ship refuses an
        uncommitted edit to it and says what close will do. Runs after
        ship's WAIT; every refusal comes before the first write, and a rerun is harmless. Never
        commits. After a yes to `Fix …, then commit`, `fixed` names the findings the yes approved
        fixing and `through` the highest id the question was asked over: it refuses unless each of
        them reads `fixed` and the rerun review raised nothing new, so a surprise asks again."""
        path = _one_change(root, ident)

    def cmd_preflight(root: Path, ident: str) -> int:
        """Everything /sdlc:ship's Step 0 looks up about a change, as one JSON object: its undone
        items, the nits its diff touches, the issues it would close, its acceptance checks, the
        findings an earlier run of its review left, the sensitive and irreversible paths it touches,
        and the context docs its diff could have made wrong, each part as its own command gives it,
        then `branches`, the files beside ship's skill that these call for, `untracked`, the untracked
        paths outside the change's own files (`_own_untracked()`), for Step 0 to ask about, and `ci`,
        CI on the base branch's tip (`base_ci()`, with `CI_FRESH`, so a landing's preflights share one
        call); neither of the last two ever adds a problem. Writes no artifact, only the CI cache in the git common dir, so it is
        allowed without a prompt. Exits 1 when a part reports problems, after printing every part."""
        path = _one_change(root, ident)

### Call 89

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''    untracked path (`_own_untracked()`'s unclaimed) refuses until `add` or `leave` names it (246). The register is never edited here: close retires the seeds and bugs the
        change names and files what its `entries.md` holds (`register_plan()`), so ship refuses an
        uncommitted edit to it and says what close will do. Runs after
        ship's WAIT; every refusal comes before the first write, and a rerun is harmless. Never
        commits.''','''    untracked path (`_own_untracked()`'s unclaimed) refuses until `add` or `leave` names it (246).
        The register is never edited here: close retires the seeds and bugs the change names and files
        what its `entries.md` holds (`register_plan()`), so ship refuses an uncommitted edit to it and
        says what close will do. Runs after ship's WAIT; every refusal comes before the first write,
        and a rerun is harmless. Never commits.''')
    rep('''    call); neither of the last two ever adds a problem. Writes no artifact, only the CI cache in the git common dir, so it is
        allowed without a prompt.''','''    call); neither of the last two ever adds a problem. Writes no artifact, only the CI cache in
        the git common dir, so it is allowed without a prompt.''')
    open(p,'w').write(s)
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''                f"untracked outside the change's folder, with no snapshot of build round "
                    f"{factory.build_round(folder)} to say whether the build wrote them: {', '.join(found)}"'''
    assert s.count(old)==1
    s=s.replace(old,'''                f"untracked outside the change's folder, with no snapshot of build round "
                    f"{factory.build_round(folder)} to say whether the build wrote them: "
                    + ", ".join(found)''')
    open(p,'w').write(s)
    p='tests/test_land.py'
    s=open(p).read()
    old='''    tree = _ready(root, "strays", "strays' one")
        folder = _folder(tree)
    '''
    assert s.count(old)==1
    s=s.replace(old,'''    tree = _ready(root, "strays", "strays' one")
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format . >/dev/null 2>&1; uv run --group dev ruff check . 2>&1 | tail -2; uv run --group dev ruff format --check . 2>&1 | tail -1; sed -n 1530,1550p plugins/factory/scripts/landing.py
Exit: 0
Output:
        own = (f"{folder.resolve().relative_to(root.resolve()).as_posix()}/",)
        state = {f".sdlc/{name}" for name in STATE_FILES}
        found = [p for xy, p in entries if xy == "??" and not p.startswith(own) and p not in state]
        if not found:
            return [], [], None
        snap = factory.read_snapshot(folder, factory.build_round(folder))
        if snap is None:
            return (
                [],
                [],
                (
                    f"untracked outside the change's folder, with no snapshot of build round "
                    f"{factory.build_round(folder)} to say whether the build wrote them: "
                    + ", ".join(found)
                ),
            )
        left = [p for p in found if p not in snap]
        flags = [f for p in found for f in (("--add", p) if p in snap else ("--leave", p))]
        return flags, left, None
    [This command modified 3 files you've previously read: plugins/factory/scripts/landing.py, scripts/sdlc.py, tests/test_land.py. Call Read before editing.]

### Call 90

Command:
    uv run --group dev ruff check . 2>&1 | grep -E "^\S+ |-->" | head
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (124 > 100)
        --> scripts/sdlc.py:4309:101
    4307 |     what its `entries.md` holds (`register_plan()`), so ship refuses an uncommitted edit to it and
    4308 |     says what close will do. Runs after ship's WAIT; every refusal comes before the first write,
    4309 |     and a rerun is harmless. Never commits. After a yes to `Fix …, then commit`, `fixed` names the findings the yes approved
    4310 |     fixing and `through` the highest id the question was asked over: it refuses unless each of
    4311 |     them reads `fixed` and the rerun review raised nothing new, so a surprise asks again."""
    E501 Line too long (126 > 100)
        --> scripts/sdlc.py:8622:101

### Call 91

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''    and a rerun is harmless. Never commits. After a yes to `Fix …, then commit`, `fixed` names the findings the yes approved
        fixing and `through` the highest id the question was asked over: it refuses unless each of
        them reads `fixed` and the rerun review raised nothing new, so a surprise asks again."""''','''    and a rerun is harmless. Never commits. After a yes to `Fix …, then commit`, `fixed` names the
        findings the yes approved fixing and `through` the highest id the question was asked over: it
        refuses unless each of them reads `fixed` and the rerun review raised nothing new, so a
        surprise asks again."""''')
    open(p,'w').write(s)
    EOF
    sed -n 8618,8625p scripts/sdlc.py
Exit: 0
Output:
        and the context docs its diff could have made wrong, each part as its own command gives it,
        then `branches`, the files beside ship's skill that these call for, `untracked`, the untracked
        paths outside the change's own files (`_own_untracked()`), for Step 0 to ask about, and `ci`,
        CI on the base branch's tip (`base_ci()`, with `CI_FRESH`, so a landing's preflights share one
        call); neither of the last two ever adds a problem. Writes no artifact, only the CI cache in
        the git common dir, so it is allowed without a prompt. Exits 1 when a part reports problems, after printing every part."""
        path = _one_change(root, ident)
        if path is None:

### Call 92

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''    the git common dir, so it is allowed without a prompt. Exits 1 when a part reports problems, after printing every part."""'''
    assert s.count(old)==1
    s=s.replace(old,'''    the git common dir, so it is allowed without a prompt. Exits 1 when a part reports problems,
        after printing every part."""''')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check . 2>&1 | tail -1; uv run --group dev ruff format --check . 2>&1 | tail -1
Exit: 0
Output:
    All checks passed!
    351 files already formatted
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 93

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 246 2>&1 | tail -30
Exit: 0
Output:
            def spy(name: str, key: str, /, **values) -> str:
                seen.add((name, key))
                return real(name, key, **values)

            monkeypatch.setattr(factory, "prompt_part", spy)
            for name in CASES:
                _render(name, tmp_path, monkeypatch)
            declared = {(f, p) for f, parts in factory.PROMPT_PARTS.items() for p in parts}
    >       assert declared - seen == set()
    E       AssertionError: assert {('mend', 'reason')} == set()
    E
    E         Extra items in the left set:
    E         ('mend', 'reason')
    E         Use -v to get more diff

    tests/test_prompts.py:469: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - AssertionE...
    1 failed, 4383 passed, 30 skipped in 236.95s (0:03:56)

### Call 94

Command:
    grep -n "confirm\|CASES = \|def _render\|mend-decision\|\"mend" tests/test_prompts.py | head -30; ls tests/prompts* tests/golden* 2>/dev/null | head
Exit: 0
Output:
    95:        self.verdict = {"next": "mend", "mend": [], "problems": []}
    151:        "untestable": [], "mend": [],
    226:def _mend_confirm(c: Case) -> str:
    233:    return c.task(state, "mend", "approver")
    241:    return c.task(state, "mend", role)
    292:    c.verdict = {"next": "mend", "mend": [role], "problems": problems}
    349:    "mend-approver": lambda c: _mend(c, "approver"),
    350:    "mend-confirm": _mend_confirm,
    351:    "mend-arbiter": lambda c: _mend(c, "arbiter"),
    352:    "mend-verdict": lambda c: _mend(c, "code"),
    353:    "mend-builder": lambda c: _mend(c, "builder"),
    354:    "mend-behaviour": lambda c: _mend(c, "behaviour"),
    390:def _render(name: str, tmp_path: Path, monkeypatch) -> str:
    545:@pytest.mark.parametrize("name", ["mend", "land-review"])
    550:    part = "## evidence\n" if name == "mend" else "## clean\n"
    (eval):1: no matches found: tests/golden*

### Call 95

Command:
    sed -n 220,245p tests/test_prompts.py; sed -n 380,420p tests/test_prompts.py; ls tests/ | grep -i prompt
Exit: 0
Output:
        assert told == path.read_text(encoding="utf-8")


    def test_every_recorded_copy_is_a_case() -> None:
        """A recorded copy no case renders is a branch the golden test no longer covers."""
        assert sorted(p.stem for p in RECORDED.glob("*.txt")) == sorted(CASES)


    # ---------------------------------------------------------------- the files themselves


    # Sentences only a prompt says: one from each file, found in the script's source only if a prompt
    # was left in code.
    PROSE = (
        "Address every KEPT line",
        "keeping what both sides meant",
        "it waits for a gate slot",
        "Draft spec.md for this change",
    prompts
    test_prompts.py

### Call 96

Command:
    python3 - <<'EOF'
    p='tests/test_prompts.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''def _mend(c: Case, role: str) -> str:
    ''','''def _mend_reason(c: Case) -> str:
        """246 R12: an ESCALATE with no reason the script reads is asked again for its reasons."""
        state = _reviewed(1, next="stop", problems=[factory.NO_REASON], mend=["approver"])
        return c.task(state, "mend", "approver")


    def _mend(c: Case, role: str) -> str:
    ''')
    rep('''    "mend-confirm": _mend_confirm,
    ''','''    "mend-confirm": _mend_confirm,
        "mend-reason": _mend_reason,
    ''')
    open(p,'w').write(s)
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "mend_reason or mend-reason" 2>&1 | tail -1; cat tests/prompts/mend-reason.txt; uv run --group dev pytest -q tests/test_prompts.py 2>&1 | tail -1
Exit: 0
Output:
    1 passed, 73 deselected in 0.12s
    Your decision is ESCALATE, but the script reads no reason in it for the person to decide. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, and each reason on its own line, as plain text and neve

### Call 97

Command:
    cat > .sdlc/work/246-own-files-and-readable-escalations/notes.md <<'EOF'
    # Notes

    - [ ] `factory.py`'s `_changed_paths()` reads `git ls-files --others` without `-z`, so a snapshot
      names a path with an odd character (a quote, a non-ASCII byte) C-quoted, while the landing's
      `_ship_args()` reads `git status -z` unquoted: such a file the build wrote would be left out of
      the landing's commit and named in `left`, never committed unseen. Reading the snapshot's paths
      with `-z` would close it.
    EOF
    uv run --group dev pytest -q -n 6 tests/test_sdlc.py tests/test_preflight.py tests/test_skills.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_modules.py tests/test_prompts.py tests/test_metrics.py tests/test_land.py
Exit: 0
Output:
    ........................................................................ [ 18%]
    ........................................................................ [ 23%]
    ........................................................................ [ 27%]
    ........................................................................ [ 32%]
    ........................................................................ [ 36%]
    ........................................................................ [ 41%]
    ........................................................................ [ 46%]
    ........................................................................ [ 50%]
    ........................................................................ [ 55%]
    ........................................................................ [ 60%]
    ........................................................................ [ 64%]
    ........................................................................ [ 69%]
    ........................................................................ [ 73%]
    ........................................................................ [ 78%]
    ........................................................................ [ 83%]
    ........................................................................ [ 87%]
    ........................................................................ [ 92%]
    ........................................................................ [ 97%]
    .............................................                            [100%]
    1557 passed in 69.52s (0:01:09)

### Call 98

Command:
    uv run --group dev pytest -q -n 8 tests/test_archive.py tests/test_adoption.py tests/test_findings.py tests/test_register_lands.py tests/test_train.py 2>&1 | tail -1
Exit: 0
Output:
    457 passed, 1 skipped in 126.77s (0:02:06)

### Call 99

Command:
    uv run --group dev pytest -q -n 8 tests/test_archive.py tests/test_adoption.py tests/test_findings.py tests/test_register_lands.py tests/test_train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 15%]
    ........................................................................ [ 31%]
    ........................................................................ [ 47%]
    ........................................................................ [ 62%]
    ........................................................................ [ 78%]
    ........................................................................ [ 94%]
    .....................s....                                               [100%]
    457 passed, 1 skipped in 184.67s (0:03:04)

### Call 100

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    352 files already formatted

### Call 101

Command:
    python3 - <<'EOF'
    p='.sdlc/work/246-own-files-and-readable-escalations/plan.md'
    s=open(p).read()
    old='''- Docs: `docs/REFERENCE.md` / the factory README only where they say ship stages everything.
    '''
    new='''- Docs: `docs/REFERENCE.md` (preflight's `untracked`, ship's `--add`/`--leave`) and
      `plugins/factory/skills/land/SKILL.md` (the landing's `left`, its refusal with no snapshot); the
      factory README says nothing of ship's staging, so it is untouched.
    - `tests/test_prompts.py` and `tests/prompts/mend-reason.txt` (new): the golden case for the new
      `mend.md` part, which `test_every_prompt_part_is_rendered` requires.
    - Fixtures that shipped a new file unnamed now pass `--add` (`tests/test_adoption.py`,
      `tests/test_archive.py`'s `_ship_all()`, `tests/test_register_lands.py`, `tests/test_train.py`;
      `tests/test_findings.py` tracks its file), and `tests/test_land.py`'s `_resnap()` snapshots a
      build after it writes its files, as a real round does.
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''5. **The landing (R7, R8).** `_ship_args()` at both ship calls; the two land tests.
    '''
    new='''5. **The landing (R7, R8).** `_ship_args()` at both ship calls; the two land tests. On the
       `stage: test` path the flags are read before `_set_impact()`, so the no-snapshot refusal comes
       before the landing's first write. A rerun after a failed commit reads `git status` again: the
       build's file is staged by then (`A `), so ship stages it as a tracked edit with no `--add`,
       and the same strays get `--leave`; the rerun test checks that, and the commit it makes.
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    git status --short
Exit: 0
Output:
     M scripts/factory_records.py
     M scripts/sdlc.py
     M skills/ship/SKILL.md
     M skills/ship/behaviour.md
     M tests/test_adoption.py
     M tests/test_archive.py
     M tests/test_factory_decisions.py
     M tests/test_factory_loop.py
     M tests/test_findings.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_preflight.py
     M tests/test_prompts.py
     M tests/test_register_lands.py
     M tests/test_sdlc.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/246-own-files-and-readable-escalations/
    ?? tests/prompts/mend-reason.txt

## Run 2

Session: 575f7c5b-2f9d-4562-adfe-3ba79bbad035
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q -n 6 tests/test_sdlc.py tests/test_preflight.py tests/test_skills.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_modules.py tests/test_prompts.py tests/test_metrics.py tests/test_land.py
Exit: 0
Output:
    ........................................................................ [ 18%]
    ........................................................................ [ 23%]
    ........................................................................ [ 27%]
    ........................................................................ [ 32%]
    ........................................................................ [ 36%]
    ........................................................................ [ 41%]
    ........................................................................ [ 46%]
    ........................................................................ [ 50%]
    ........................................................................ [ 55%]
    ........................................................................ [ 60%]
    ........................................................................ [ 64%]
    ........................................................................ [ 69%]
    ........................................................................ [ 73%]
    ........................................................................ [ 78%]
    ........................................................................ [ 83%]
    ........................................................................ [ 87%]
    ........................................................................ [ 92%]
    ........................................................................ [ 97%]
    .............................................                            [100%]
    1557 passed in 62.11s (0:01:02)

