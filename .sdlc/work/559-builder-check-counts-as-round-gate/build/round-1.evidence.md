# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fe803416-7c07-42bf-9cd9-ae9df4f50995
Task: build

### Call 1

Command:
    cd .sdlc/work/559-builder-check-counts-as-round-gate && ls -R . && cat intent.md spec.md plan.md; cat notes.md decisions.md 2>/dev/null; git status --short; git log --oneline -3
Exit: 0
Output:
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
    ?? ./
    ccb47a13 File 2026-12-24-27, 2026-12-24-28, 2026-12-24-29, 2026-12-24-30
    55ddb6e0 Close 556-task-box-closing-reference
    066cc788 A closing keyword before a task-list box still has its reference quoted

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py scripts/run_records.py; grep -n "def \|_run_check(" plugins/factory/scripts/factory.py | grep -n -i "gate\|check\|tree\|vouch\|ledger" ; cat .sdlc/config.toml
Exit: 1
Output:
    (eval):1: no matches found: plugins/factory/scripts/*.py
    ugrep: warning: plugins/factory/scripts/factory.py: No such file or directory
    cat: .sdlc/config.toml: No such file or directory

### Call 3

Command:
    cat runs/spec-questions.md; tail -40 runs/spec-draft.md; cd <path-to-clone>/.claude/worktrees/559-builder-check-counts-as-round-gate; wc -l plugins/factory/scripts/*.py scripts/run_records.py; grep -nE "^def .*(gate|check|tree|vouch|ledger|hash|snapshot)" plugins/factory/scripts/*.py scripts/run_records.py; cat .sdlc/config.toml; grep -rnE "records nothing|recording nothing|record nothing" plugins docs scripts tests AGENTS.md | head -30
Exit: 0
Output:
    # Per-test run times for the pruning pass: the suite run once, scheduled as the gate runs it, its
    # JUnit report printed alone on stdout. The report goes to a temp file, so the tree stays clean for
    # `retro-commit`; pytest's own output goes to /dev/null, and `;` lets a red suite still print its
    # times.
    test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --dist worksteal --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    test_paths = ["tests/"]
    plugins/factory/README.md:421:  the machine's slots, and a `precheck` or `accept` refuses, these three recording nothing. An
    plugins/factory/README.md:627:  agent's own session (or, per command, the command that runs it) holds, its output and exit the command's. It records nothing, so it never
    plugins/factory/README.md:1279:                                a run with no such record nothing has touched that long
    plugins/factory/README.md:1642:`build/land-<n>.build.md`), and an agent's full run of the check that records nothing (`check`),
    plugins/factory/skills/decide/SKILL.md:123:open, and said so. These dialogs collect answers and record nothing.
    plugins/factory/skills/decide/SKILL.md:141:`no`, record nothing and stop.
    plugins/factory/skills/build/words.md:44:record nothing until a record option is chosen. A dismissed or empty answer records nothing; say
    plugins/factory/scripts/factory.py:6759:    "the base branch's check, in a gate slot, recording nothing",
    docs/REFERENCE.md:2623:edits code, so a change since counts none there). A stop before any change was committed records nothing. Each count is
    plugins/factory/skills/build/answers.md:16:A typed correction is shown again first, and a dismissed or empty answer records nothing. On
    tests/test_train.py:1008:    change the train never moved records nothing. One walk to the first close serves all four
    tests/test_machine.py:2388:    which `seen_note()` reads back; a fallback records nothing. No other `claude` call is made."""

### Call 4

Command:
    sed -n 1640,1800p plugins/factory/scripts/factory.py; sed -n 5235,5490p plugins/factory/scripts/factory.py; sed -n 5760,5790p plugins/factory/scripts/factory.py
Exit: 0
Output:
        if not path.is_file() or vouched(root, folder, path):
            return None
        rel = path.relative_to(folder).as_posix()
        return (f"{rel} isn't a record the script wrote: remove it, then run this again; nothing "
                "was run")  # fmt: skip


    # The person's word that a run's new builder sessions run on Fable (454 R11): `FABLE: <round>`, the
    # first round of the run, a line each, written by `fable` alone and vouched.
    FABLE_RECORD = Path("runs") / "fable.md"
    FABLE_LINE_RE = re.compile(r"^FABLE: (\d+)\s*$")


    def record_session_start(root: Path, folder: Path, row: dict) -> None:
        """Append `row` to `folder`'s `SESSION_STARTS`, vouched as the whole file it makes. Raises
        OSError when the ledger can't take it, writing nothing, which the callers let pass: that
        session then resumes as one with no row. The caller refuses an unvouched file first
        (`_unvouched_refusal()`), so an edited row is never vouched by the next."""
        path = folder / run_records.SESSION_STARTS
        before = path.read_text(encoding="utf-8") if path.is_file() else ""

### Call 5

Command:
    sed -n 6640,7010p plugins/factory/scripts/factory.py; sed -n 7990,8020p plugins/factory/scripts/factory.py; sed -n 295,320p plugins/factory/scripts/parking.py; sed -n 690,738p plugins/factory/scripts/run_state.py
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

### Call 6

Command:
    sed -n 2600,2660p scripts/run_records.py; sed -n 2880,3075p scripts/run_records.py; sed -n 1725,1756p scripts/run_records.py; sed -n 1880,1935p scripts/run_records.py; grep -n "idle_waits\|person_rows\|recorded_closes\|\"closes\"" -r scripts plugins/factory/scripts tests | head -40
Exit: 0
Output:
    scripts/sdlc.py:2909:        "open": [r for r in changes if r["stage"] not in run_records.STAGE_LIFECYCLE["closes"]],
    scripts/sdlc.py:3866:        closes = set(load_change(path, home).get("closes") or [])
    scripts/sdlc.py:10643:    found: dict = {"remote": remote, "branch": trunk, "ahead": [], "changes": 0, "closes": []}
    scripts/sdlc.py:10655:                found["closes"] += closed_by(body) if closed_by else []
    scripts/sdlc.py:10656:    found["closes"].sort()
    scripts/sdlc.py:10668:    if up["closes"]:
    scripts/sdlc.py:10669:        line += "; a push closes " + ", ".join(f"#{i}" for i in up["closes"])
    scripts/sdlc.py:12572:        if rec["stage"] == "dropped" or not rec.get("closes"):
    scripts/sdlc.py:12575:        for n in rec["closes"]:
    scripts/sdlc.py:12620:             "closes": r.get("closes") or [], "intent": str(path / "intent.md")}
    scripts/sdlc.py:12827:    "closes.md": lambda parts, path: bool(parts["closes"]["closes"]),
    scripts/sdlc.py:12871:        "closes": _closes_report(root, path),
    scripts/sdlc.py:13100:        f"{rel}/{path.name}", load_change(path, home).get("closes") or [],
    scripts/sdlc.py:13282:    "closes",
    scripts/sdlc.py:13295:    numbers = load_change(path, home).get("closes") or []
    scripts/sdlc.py:13296:    out: dict = {"change": path.name, "closes": [{"number": n} for n in numbers]}
    scripts/sdlc.py:13299:        out["closes"] = found.titles(numbers)
    scripts/sdlc.py:13611:    "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",
    plugins/factory/scripts/factory.py:3880:    value = run_records.frontmatter(text).get("closes", "").strip()
    plugins/factory/scripts/factory.py:3892:    intent's `closes:` (`recorded_closes()`) and the working copy's, so a build can add an issue

### Call 7

Command:
    sed -n 5490,5760p plugins/factory/scripts/factory.py; grep -n "RECORDS_LEDGER" -r scripts plugins tests | head -60
Exit: 0
Output:
    tests/test_factory_edits.py:250:    ledger = factory._slot_dir(root) / factory.run_records.RECORDS_LEDGER
    tests/test_records_ledger.py:34:        factory.run_records.RECORDS_LEDGER
    tests/test_factory_decisions.py:842:    ledger = factory._slot_dir(root) / factory.run_records.RECORDS_LEDGER
    tests/test_factory_decisions.py:2528:    ledger = factory._slot_dir(root) / factory.run_records.RECORDS_LEDGER
    tests/test_factory_decisions.py:2975:    ledger = factory._slot_dir(root) / factory.run_records.RECORDS_LEDGER
    tests/test_factory_decisions.py:3041:    records = factory._slot_dir(root) / factory.run_records.RECORDS_LEDGER
    tests/test_board.py:5876:    ledger = repo / ".git" / records.RECORDS_LEDGER
    tests/test_board.py:6443:    (repo / ".git" / records.RECORDS_LEDGER).write_text("".join(vouched), encoding="utf-8")
    tests/test_board.py:7313:    with (repo / ".git" / records.RECORDS_LEDGER).open("a", encoding="utf-8", newline="\n") as f:
    tests/test_hand_gate.py:1071:    path = _common(root) / factory.run_records.RECORDS_LEDGER
    tests/test_patch_lifecycle.py:54:    return Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    tests/test_modules.py:2479:    ledger = tmp_path / records.RECORDS_LEDGER
    tests/test_modules.py:3120:    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    tests/test_modules.py:3137:    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    tests/test_modules.py:3176:    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    tests/test_modules.py:3208:    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    tests/test_modules.py:3216:    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    tests/test_modules.py:3226:    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    tests/test_land.py:2107:    ledger = (where if where.is_absolute() else root / where) / factory.run_records.RECORDS_LEDGER
    tests/test_land.py:3427:    path = common / factory.run_records.RECORDS_LEDGER

### Call 8

Command:
    sed -n 240,342p plugins/factory/scripts/train.py; sed -n 1143,1345p plugins/factory/scripts/train.py; grep -n "def untracked_outside" -A45 plugins/factory/scripts/landing.py; grep -n "def _status_entries" -A25 plugins/factory/scripts/landing.py; grep -n "^WORKTREE_RE\|^CHANGED_RE\|^UNTRACKED_RE\|^REUSED_LINE_RE" -B6 plugins/factory/scripts/factory.py
Exit: 0
Output:
    3016-    return found
    3017-
    3018-
    3019-def _z_listing(root: Path, *args: str) -> list[str] | None:
    3020-    """The `\\0`-separated fields a git listing prints in `root`, read as git printed them: never
    3021-    through `_git()`, whose strip takes a leading space. None when git fails."""
    3022-    return factory._git_z(root, *args)
    525-# The most bytes of joined paths a round check is told; past it, the round runs `check`.
    526-CHANGED_MAX = 16384
    527-# What a build or patch round's attempt ran on (484 R1): `worktree_tree()` of the checkout, taken
    528-# in the slot before the check ran, and, for a round-scope attempt, the sha256 of the exact
    529-# `SDLC_CHANGED` it was told. A landing may reuse the attempt on a tree that matches
    530-# (`landing.reusable_gate()`). A landing's attempt that stands on one names it on `Reused:`.
    531:WORKTREE_RE = re.compile(r"^Worktree: ([0-9a-f]+)\s*$")
    532-# How many paths outside the change folders were untracked when it ran (484): a check reading
    533-# git's index (`git ls-files`) saw none of them, and sees them once `land` commits them, so a
    534-# landing never stands on such an attempt (217 R2). No line is none.
    535:UNTRACKED_RE = re.compile(r"^Untracked: (\d+)\s*$")
    536:CHANGED_RE = re.compile(r"^Changed: ([0-9a-f]{64})\s*$")
    537:REUSED_LINE_RE = re.compile(r"^Reused: (.+?)\s*$")

### Call 9

Command:
    grep -n "gate_seconds\|\"waited\"\|'waited'\|read_gate_attempts\|gate_attempts(\|round_gate\|land_rest" scripts/*.py plugins/factory/scripts/*.py | grep -v "^scripts/run_records.py:\(30\|26\)"; sed -n 2790,2895p scripts/run_records.py
Exit: 0
Output:
            r["round"]
            for _, e, r in rows
            if r.get("role") == "approver" and e <= ready
            and isinstance(r.get("round"), int) and not isinstance(r.get("round"), bool)
        ]  # fmt: skip
        gate = slot = 0.0
        last = max(rounds, default=0)
        for path in (listing("build") or "").splitlines():
            name = path.rpartition("/")[2]
            number = name[len("round-") : -len(".gate.md")]
            if gate_kind(name) != "round" or not number.isdigit() or int(number) > last:
                continue
            for attempt in read_gate_attempts(show(path) or ""):
                gate += attempt["seconds"] or 0
                slot += attempt["waited"] or 0
        rows = show(MACHINE_WAITS.as_posix())
        spans = machine_spans(machine_waits(rows or ""))
        if rows is not None:
            slot = 0.0
        return {"decide": sorted(decide), "gate": gate, "slot": slot, **spans}

### Call 10

Command:
    grep -n "^def \|^@pytest" tests/test_factory_gate.py; sed -n 1,140p tests/test_factory_gate.py
Exit: 0
Output:
        )
        _build_report(root, 1)
        code, out = _gate(root, capsys)
        assert code == 0 and (out["verdict"], out["scope"]) == ("PASS", "round"), out
        lines = _attempt_lines(root / ".sdlc" / "work" / NAME)
        assert "Command: echo fast-ran" in lines and "    fast-ran" in lines, lines
        assert not [x for x in lines if "mine" in x or "my-fast" in x or "full-ran" in x], lines


    def test_without_round_check_the_round_gate_is_unchanged(tmp_path, capsys) -> None:
        """321 R3: no `round_check` on the base branch (the checkout's own is never read): the gate
        runs `check`, its record has no `Scope:` line, and its output says `full` with no `why`."""
        root = _change(tmp_path)
        _round_config(root, "echo full-ran", None)
        (root / ".sdlc" / "config.toml").write_text(
            '[commands]\ncheck = "echo mine"\nround_check = "echo my-fast"\n', encoding="utf-8"
        )
        _build_report(root, 1)
        code, out = _gate(root, capsys)
        assert code == 0 and out["scope"] == "full" and "why" not in out, out

### Call 11

Command:
    sed -n 1120,1155p tests/test_factory_gate.py; sed -n 1213,1260p tests/test_factory_gate.py;  sed -n 1320,1376p tests/test_factory_gate.py; sed -n 1420,1462p tests/test_factory_gate.py; sed -n 282,356p tests/test_factory_gate.py
Exit: 0
Output:
            path.write_text("x\n", encoding="utf-8")
        assert _git(root, "status", "--porcelain", "--", ".sdlc/last-id").startswith("??")
        assert _gate(root, capsys)[0] == 0
        [attempt] = factory.read_gate_file(folder / "build" / "round-1.gate.md")["attempts"]
        assert attempt["untracked"] == 1, attempt
        assert "Untracked: 1" in _attempt_lines(folder)


    def test_a_round_attempt_without_a_tree_still_records_its_verdict(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """484 R1: when git can't write the tree, the `Worktree:` line is left out and the verdict
        stands."""
        root = _change(tmp_path)
        _gate_config(root, "true")
        _build_report(root, 1)
        monkeypatch.setattr(factory, "worktree_tree", lambda root: None)
        code, out = _gate(root, capsys)
        assert code == 0 and out["verdict"] == "PASS", out
        assert "Worktree:" not in "\n".join(_attempt_lines(root / ".sdlc" / "work" / NAME))

### Call 12

Command:
    sed -n 2495,2535p scripts/run_records.py; sed -n 1395,1640p scripts/retro.py; grep -n "round gate\|gates\b.*round\|\"round\"\]\|window\"\]\[" scripts/retro.py | head -40
Exit: 0
Output:
            if mine:
                steps[step] = figure([r for _, r in mine])
                split = _by_class(mine, figure)
                if split:
                    steps[step]["by_class"] = split
        seconds = {cause: round(sum(r[cause] for r in rows), 1) for cause in ("pool", "memory",
                                                                             "unknown")}  # fmt: skip
        dominant = (
            "none" if not seconds["pool"] and not seconds["memory"]
            else "slots" if seconds["pool"] >= seconds["memory"] else "memory"
        )  # fmt: skip
        total = sum(seconds.values())
        return {
            "steps": steps, "seconds": seconds, "dominant": dominant,
            "changes": sum(1 for c in found if c["machine_waits"]), "n": len(found),
            "per_change": _share(total, len(found)) if found else None,
        }  # fmt: skip
    1753:    (321), over the landed changes whose round gate ran a round check, those a landing's gate
    2916:    if not process["window"]["closed"]:
    3031:    """Speed's pipeline part: the gates' seconds and slot waits (the round checks' apart, 321),

### Call 13

Command:
    grep -rn "cmd_snapshot\|\"snapshot\"\|factory.py\" snapshot\|snapshot --round\|snapshot <" plugins scripts tests --include=* | grep -v "\.pyc" | head -60; cat plugins/factory/agents/builder.md | grep -n -i "check\b" | head -40
Exit: 0
Output:
    80:`[commands] check` or the test runner with no test named.
    84:that. The whole check runs only through the `check` command your prompt names.
    106:proved by an acceptance check, not a test in the suite. Write it as a `## ` section of
    117:> it commits. A factory landing runs the ones its build's `precheck` already passed only as
    119:> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    121:> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    124:## <What the check proves, as its name>
    129:<the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, or joins lines first (tr -s '[:space:]' ' ' < <file> | grep -qF '…'), so a rewrap can't fail it>
    133:A check that compares the change with where it began (a section unchanged, only docstrings
    135:every check to the commit the change's own work sits on: its merge base in its worktree, and the
    137:change underneath and takes in its diff too, so the check fails as stacked. For example:
    138:`git diff --quiet "$SDLC_BASE" -- <file>`. To try a check by hand, set the value first:
    214:requirement covers is added scope the reviewers can't check: stop where the tree still works and
    232:- DECISION: [blocking] Upgrade to Tier 2? Drafts need a retention policy the Approach doesn't settle. Options: upgrade to Tier 2; stay Tier 1 without retention. Recommend upgrade to Tier 2: the policy needs requirements to check against
    253:branch's `[commands] check` (or its `[commands] round_check` when set, the attempt marked
    256:check along the way. When it is red, the supervisor resumes you naming that file: fix what its
    293:`- PERSON: <what, who runs it>` (`- PERSON: R4: run the paid eval suite and check it passes, the
    321:  - WHY: it is judged by eye, and the repo has no screenshot check
    326:check whose success is a non-zero exit is cited negated: `! git grep -n "<old name>" -- docs`.
    333:$ uv run ruff check src/drafts.py

### Call 14

Command:
    sed -n 405,435p plugins/factory/README.md; sed -n 600,660p plugins/factory/README.md; sed -n 1630,1655p plugins/factory/README.md; sed -n 1735,1770p plugins/factory/README.md; grep -n "round.gate\|round's gate\|Waited:\|Seconds:\|window.round\|previous.round" docs/*.md plugins/factory/README.md AGENTS.md README.md; ls docs
Exit: 0
Output:
    docs/REFERENCE.md:2549:`commands.round_check` (their `Scope: round` line); an attempt from before `Waited:` counts in
    docs/REFERENCE.md:2565:changes whose round gate ran a round check (`changes`, `n`): those a landing's gate then ejected
    docs/REFERENCE.md:2568:`red_gate`: the round gate files (`builds`), those with any
    docs/REFERENCE.md:2878:that covered the change: `full` (`check` ran on its own stacked commit), `reused` (its round gate
    docs/REFERENCE.md:3104:running, its `Seconds:` lines), `wait_slot` (the hand gate's wait for a slot, its `Waited:` lines),
    docs/REFERENCE.md:3129:`runs/machine-waits.jsonl`), `idle_gate` (the round gates running, the `Seconds:` lines of
    docs/REFERENCE.md:3131:`Waited:` lines, for a change whose branch has no `runs/machine-waits.jsonl`: with it, those waits
    plugins/factory/README.md:367:  for a change alone on the base whose round gate passed on the tree that lands, but for the
    plugins/factory/README.md:391:  on it, the train stops before copying from it, reuses no round gate or build from it, a hand
    plugins/factory/README.md:416:  its wait is not in its time: a gate's `Seconds:` leaves it out and records it apart as `Waited:`,
    plugins/factory/README.md:418:  once it holds its slots. A step waits at most `SLOT_WAIT` (an hour): past it, a build round's gate
    plugins/factory/README.md:431:  same `SLOT_WAIT` clock, which `Waited:` counts: past it, a build round's gate parks on `memory`
    plugins/factory/README.md:435:  `sdlc-factory-machine-history.jsonl` in the git common dir, by step and level (a round's gate
    plugins/factory/README.md:811:preview name each answer with your words for it, each kept line, a carried fix and the round's gate
    plugins/factory/README.md:1136:  build/gate.md                 the gate run by hand (sdlc.py gate), in a round gate's shape, its
    CONTRIBUTING.md
    FEATURES.md
    PROCESS.md
    REFERENCE.md
    RETRO-SCORECARD.md

### Call 15

Command:
    sed -n 3025,3095p scripts/retro.py; sed -n 2535,2575p docs/REFERENCE.md; sed -n 700,725p docs/REFERENCE.md; sed -n 3120,3135p docs/REFERENCE.md; grep -n "_gate_spreads\|_gate_figure" scripts/*.py tests/*.py; sed -n 925,977p plugins/factory/scripts/autopilot.py; sed -n 470,495p plugins/factory/skills/build/SKILL.md
Exit: 75
Output:
    559-builder-check-counts-as-round-gate: the machine's slots stayed short for 303.2s, so the command didn't run

### Call 16

Command:
    grep -n "Waited: \|\"wait\"\|round_check" tests/test_retro.py | head -50; grep -n "def test_both_gate_readers_read_the_command_and_tail_alike" -A75 tests/test_modules.py; grep -n "idle_waits" tests/*.py; grep -n "KEPT_APART" -A25 tests/test_modules.py | head -50; grep -n "def test_a_train_of_one_reuses_its_round_gate" -B25 -A50 tests/test_train.py
Exit: 75
Output:
    559-builder-check-counts-as-round-gate: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 17

Command:
    sed -n 240,275p plugins/factory/agents/builder.md; sed -n 68,86p plugins/factory/agents/builder.md; grep -n -i "gated by the script" -A40 plugins/factory/README.md | head -70; grep -n "whole suite\|check_line\|records nothing\|check <NNN>\|\`check\`" plugins/factory/README.md plugins/factory/prompts/*.md plugins/factory/skills/*/*.md AGENTS.md docs/*.md| head -60; sed -n 9470,9490p plugins/factory/scripts/factory.py
Exit: 75
Output:
    559-builder-check-counts-as-round-gate: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 18

Command:
    sed -n 1,140p plugins/factory/scripts/factory.py; grep -n "def _build_report\|def _gate_config\|def _gate\b\|def _verdicts\|def _change\|def _round\b\|def _run\b" -A28 tests/factory_helpers.py; grep -n "ledger" tests/test_records_ledger.py | head -30; cat tests/round_gate.py | head -80
Exit: 75
Output:
    559-builder-check-counts-as-round-gate: the machine's slots stayed short for 303.4s, so the command didn't run

### Call 19

Command:
    sed -n 3025,3095p scripts/retro.py; echo =====; grep -n "_gate_spreads\|_gate_figure" scripts/*.py tests/*.py; echo =====; sed -n 925,977p plugins/factory/scripts/autopilot.py; echo =====; grep -n "Waited: \|\"wait\"\|round_check" tests/test_retro.py | head -40; echo =====; grep -n "def test_both_gate_readers_read_the_command_and_tail_alike" -A75 tests/test_modules.py; grep -n "idle_waits" tests/*.py; grep -n "KEPT_APART" -A12 tests/test_modules.py | head -40; echo =====; grep -n "def test_a_train_of_one_reuses_its_round_gate" -B25 -A50 tests/test_train.py
Exit: 0
Output:
    5203-
    5204-@needs_uv
    5205-def test_a_train_of_two_never_reuses_the_tips_round_gate(tmp_path, capsys) -> None:
    5206-    """484 R5: in a train of two, the tip's stack holds the first change's code and folder, so
    5207-    its own round gate, green on its own tree, never stands for the landing gate."""
    5208-    root = _repo(tmp_path, check="true")
    5209-    _gated(root, capsys, "aa")
    5210-    bb = _gated(root, capsys, "bb")
    5211-    _file_an_idea(root, capsys, 1)
    5212-    _begin(root, capsys)
    5213-    readings, state = _gate_named(root, capsys)
    5214-    assert (readings[-1]["next"], readings[-1]["change"]) == ("gate", bb.name), readings[-1]
    5215-    assert factory.train.reusable_gate(state, bb.name) is None
    5216-
    5217-
    5218-def _round_scoped(tmp_path: Path, rest: str | None) -> Path:
    5219-    """A host whose base branch names `check`, `round_check` and, with `rest`, `land_rest`."""
    5220-    root = _repo(tmp_path)
    5221-    extra = "" if rest is None else f"land_rest = {json.dumps(rest)}\n"
    5222-    config = f'[commands]\ncheck = "echo full-ran"\nround_check = "echo round-ran"\n{extra}'

### Call 20

Command:
    sed -n 60,150p tests/factory_helpers.py; echo ===== ; grep -n "^def build_round" -A14 plugins/factory/scripts/factory.py; grep -n "def busy_of" -A22 plugins/factory/scripts/parking.py; echo =====; grep -n "^def _gated\b" -A32 tests/test_train.py; grep -n "^def _round_tree" -A10 tests/test_train.py; echo =====; sed -n 5835,5935p tests/test_retro.py; echo =====; sed -n 2575,2636p tests/test_modules.py; sed -n 3015,3110p tests/test_modules.py; echo =====; grep -n "cmd_gate" -B3 -A12 tests/test_patch_round.py | head -150; sed -n 1,110p tests/test_patch_round.py; echo =====; grep -n -i "gated by the script" -A32 plugins/factory/README.md; echo =====; grep -rn "factory.py check\|check_line\|full run of the" plugins docs AGENTS.md scripts README.md | grep -v pyc; sed -n 9465,9495p plugins/factory/scripts/factory.py; grep -n "Any\|gates\b" tests/test_retro.py | sed -n 1,5p; sed -n 1700,1740p plugins/factory/README.md; git status --short
Exit: 0
Output:
        the prompt's own words, none from the worktree's name (443)."""
        return prompt.replace(shlex.quote(factory.FACTORY_SCRIPT.as_posix()), "<factory.py>")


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
    ...
    </persisted-output>

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_modules.py"); s=p.read_text()
    old='''    "ACCEPT: FAIL\\n\\n## Attempt 1\\n\\nVerdict: FAIL\\nBuild: abc\\nBy: train\\n"
    '''
    assert s.count("    # 529: a check out of time, named in the attempt's header")==1
    s=s.replace("    # 529: a check out of time, named in the attempt's header",'''    # 559: an attempt taken from a `check`; the same line in a gate's own tail is never read.
        "GATE: PASS\\n\\n## Attempt 1\\n\\nVerdict: FAIL\\nCommand: ./check.sh\\nBuild: abc\\nExit: 1\\n"
        "Seconds: 3.0\\nWaited: 0\\n\\nLast 80 lines of its output:\\n\\n"
        "    From: check, 9.0s, ended 2026-12-24T10:00:00Z\\n\\n## Attempt 2\\n\\nVerdict: PASS\\n"
        "Command: ./check.sh\\nBuild: abd\\nExit: 0\\nPython: python3\\n"
        "From: check, 571.3s, ended 2026-12-24T10:09:31Z\\nTree: unchanged\\n\\n"
        "Last 80 lines of its output:\\n\\n    in the session that ran the check\\n",
        # 529: a check out of time, named in the attempt's header''',1)
    s=s.replace('''    """187 R19: `read_gate_attempts()` reads each attempt's command, scope (321 R7), the checks
        that ran out of time (529 R9) and output tail as `factory.py`'s `read_gate_file()` does, so
        the board's badge says what the factory would."""''','''    """187 R19: `read_gate_attempts()` reads each attempt's command, scope (321 R7), the checks
        that ran out of time (529 R9), its `source` (559 R16) and output tail as `factory.py`'s
        `read_gate_file()` does, so the board's badge says what the factory would."""''')
    s=s.replace('''    keys = ("verdict", "build", "exit", "command", "scope", "timed_out", "tail")
    ''','''    keys = ("verdict", "build", "exit", "command", "scope", "timed_out", "source", "tail")
    ''')
    s=s.replace('''        assert set(named) == {None}, named


    def test_land_ask_re''','''        assert set(named) == {None}, named
        sources = [a["source"] for a in ours]
        assert sources == ([None, "check"] if "571.3s" in text else [None] * len(ours)), sources


    def test_land_ask_re''')
    anchor='''    # Ready before any approver row ended: no round, no gate.
        got = records.idle_waits(*_branch(files), _at("10:00"))
        assert (got["gate"], got["slot"]) == (0.0, 0.0)
    '''
    assert s.count(anchor)==1
    s=s.replace(anchor,anchor+'''

    def test_a_gate_from_a_check_adds_no_idle_time() -> None:
        """559 R17: an attempt taken from a `check` ran inside the builder's own time, so
        `idle_waits()` adds none of it, while the gate attempt beside it still counts."""
        records = _load("run_records_from_check", RECORDS_PY)
        head = "# Gate\\n\\n## Attempt 1\\n\\nVerdict: FAIL\\nSeconds: 120\\nWaited: 60\\n"
        taken = (
            "\\n## Attempt 2\\n\\nVerdict: PASS\\nExit: 0\\n"
            "From: check, 570.0s, ended 2026-10-01T10:20:00Z\\nTree: unchanged\\n"
        )
        assert records.read_gate_attempts(head + taken)[1]["source"] == "check"
        costs = _cost("approve", "approver", "10:30", "10:35", 1)
        for text in (head, head + taken):
            files = {"runs/costs.jsonl": costs, "build/round-1.gate.md": text}
            got = records.idle_waits(*_branch(files), _at("11:00"))
            assert (got["gate"], got["slot"]) == (120.0, 60.0), text
    ''')
    p.write_text(s,newline="\n")

    p=Path("scripts/run_records.py"); s=p.read_text()
    def r(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    RED=True
    r('''# The record, in the change's folder: beside the factory's round files, and matched by none of
    ''','''# A round's attempt taken from a `factory.py check` run on the same tree (559), where a gate's
    # `Seconds:` and `Waited:` stand: how long that run took and when it ended. Those two lines are
    # left out, since its time is already the builder's own and its wait `MACHINE_WAITS`' row.
    FROM_CHECK_RE = re.compile(r"^From: (check), \\d+(?:\\.\\d+)?s, ended \\S+\\s*$")
    # The record, in the change's folder: beside the factory's round files, and matched by none of
    ''')
    r('''    out of time (`timed_out`, as `TIMED_OUT_RE` reads them, else None) and its output's tail,
        unindented (`tail`, [] for none), read by line as''','''    out of time (`timed_out`, as `TIMED_OUT_RE` reads them, else None), its `source` (`check` for
        one taken from a `factory.py check`, 559, else None) and its output's tail,
        unindented (`tail`, [] for none), read by line as''')
    r('''                 "command": None, "scope": "full", "timed_out": None, "tail": []}
    ''','''                 "command": None, "scope": "full", "timed_out": None, "source": None, "tail": []}
    ''')
    r('''            attempts[-1]["timed_out"] = m.group(1)
            elif attempts and TAIL_RE.match(line):
    ''','''            attempts[-1]["timed_out"] = m.group(1)
            elif attempts and (m := FROM_CHECK_RE.match(line)):
                attempts[-1]["source"] = m.group(1)
            elif attempts and TAIL_RE.match(line):
    ''')
    p.write_text(s,newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_modules.py -k "both_gate_readers or from_check" 2>&1 | tail -30
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 54, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'
    Using CPython 3.14.11
    Creating virtual environment at: .venv
    Installed 12 packages in 66ms
    .....                                                                    [100%]
    5 passed, 186 deselected in 0.56s

### Call 22

Command:
    cat > "$TMPDIR/ed.py" <<'EOF'
    """Exact, single-occurrence replacements: ed(path, (old, new), ...)."""
    from pathlib import Path
    def ed(path, *pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a[:200]); s=s.replace(a,b)
        p.write_text(s,encoding="utf-8",newline="\n")
    EOF
    cat > "$TMPDIR/s1t.py" <<'EOF'
    from ed import ed
    ed("tests/test_modules.py",
    ("    # 529: a check out of time, named in the attempt's header",'''    # 559: an attempt taken from a `check`; the same line in a gate's own tail is never read.
        "GATE: PASS\\n\\n## Attempt 1\\n\\nVerdict: FAIL\\nCommand: ./check.sh\\nBuild: abc\\nExit: 1\\n"
        "Seconds: 3.0\\nWaited: 0\\n\\nLast 80 lines of its output:\\n\\n"
        "    From: check, 9.0s, ended 2026-12-24T10:00:00Z\\n\\n## Attempt 2\\n\\nVerdict: PASS\\n"
        "Command: ./check.sh\\nBuild: abd\\nExit: 0\\nPython: python3\\n"
        "From: check, 571.3s, ended 2026-12-24T10:09:31Z\\nTree: unchanged\\n\\n"
        "Last 80 lines of its output:\\n\\n    in the session that ran the check\\n",
        # 529: a check out of time, named in the attempt's header'''),
    ('''    """187 R19: `read_gate_attempts()` reads each attempt's command, scope (321 R7), the checks
        that ran out of time (529 R9) and output tail as `factory.py`'s `read_gate_file()` does, so
        the board's badge says what the factory would."""''','''    """187 R19: `read_gate_attempts()` reads each attempt's command, scope (321 R7), the checks
        that ran out of time (529 R9), its `source` (559 R16) and output tail as `factory.py`'s
        `read_gate_file()` does, so the board's badge says what the factory would."""'''),
    ('''    keys = ("verdict", "build", "exit", "command", "scope", "timed_out", "tail")
    ''','''    keys = ("verdict", "build", "exit", "command", "scope", "timed_out", "source", "tail")
    '''),
    ('''        assert set(named) == {None}, named


    def test_land_ask_re''','''        assert set(named) == {None}, named
        sources = [a["source"] for a in ours]
        assert sources == ([None, "check"] if "571.3s" in text else [None] * len(ours)), sources


    def test_land_ask_re'''),
    ('''    # Ready before any approver row ended: no round, no gate.
        got = records.idle_waits(*_branch(files), _at("10:00"))
        assert (got["gate"], got["slot"]) == (0.0, 0.0)
    ''','''    # Ready before any approver row ended: no round, no gate.
        got = records.idle_waits(*_branch(files), _at("10:00"))
        assert (got["gate"], got["slot"]) == (0.0, 0.0)


    def test_a_gate_from_a_check_adds_no_idle_time() -> None:
        """559 R17: an attempt taken from a `check` ran inside the builder's own time, so
        `idle_waits()` adds none of it, while the gate attempt beside it still counts."""
        records = _load("run_records_from_check", RECORDS_PY)
        head = "# Gate\\n\\n## Attempt 1\\n\\nVerdict: FAIL\\nSeconds: 120\\nWaited: 60\\n"
        taken = (
            "\\n## Attempt 2\\n\\nVerdict: PASS\\nExit: 0\\n"
            "From: check, 570.0s, ended 2026-10-01T10:20:00Z\\nTree: unchanged\\n"
        )
        assert records.read_gate_attempts(head + taken)[1]["source"] == "check"
        costs = _cost("approve", "approver", "10:30", "10:35", 1)
        for text in (head, head + taken):
            files = {"runs/costs.jsonl": costs, "build/round-1.gate.md": text}
            got = records.idle_waits(*_branch(files), _at("11:00"))
            assert (got["gate"], got["slot"]) == (120.0, 60.0), text
    '''))
    EOF
    cat > "$TMPDIR/s1c.py" <<'EOF'
    from ed import ed
    ed("scripts/run_records.py",
    ('''# The record, in the change's folder: beside the factory's round files, and matched by none of
    ''','''# A round's attempt taken from a `factory.py check` run on the same tree (559), where a gate's
    # `Seconds:` and `Waited:` stand: how long that run took and when it ended. Those two lines are
    # left out, since its time is already the builder's own and its wait `MACHINE_WAITS`' row.
    FROM_CHECK_RE = re.compile(r"^From: (check), \\d+(?:\\.\\d+)?s, ended \\S+\\s*$")
    # The record, in the change's folder: beside the factory's round files, and matched by none of
    '''),
    ('''    out of time (`timed_out`, as `TIMED_OUT_RE` reads them, else None) and its output's tail,
        unindented (`tail`, [] for none), read by line as''','''    out of time (`timed_out`, as `TIMED_OUT_RE` reads them, else None), its `source` (`check` for
        one taken from a `factory.py check`, 559, else None) and its output's tail,
        unindented (`tail`, [] for none), read by line as'''),
    ('''                 "command": None, "scope": "full", "timed_out": None, "tail": []}
    ''','''                 "command": None, "scope": "full", "timed_out": None, "source": None, "tail": []}
    '''),
    ('''            attempts[-1]["timed_out"] = m.group(1)
            elif attempts and TAIL_RE.match(line):
    ''','''            attempts[-1]["timed_out"] = m.group(1)
            elif attempts and (m := FROM_CHECK_RE.match(line)):
                attempts[-1]["source"] = m.group(1)
            elif attempts and TAIL_RE.match(line):
    '''))
    ed("plugins/factory/scripts/factory.py",
    ('''    (`untracked`, 0 when absent), the acceptance checks that ran out of time (`timed_out`, None
        when absent, 529), and its output's tail, unindented ([] for none)."""''','''    (`untracked`, 0 when absent), the acceptance checks that ran out of time (`timed_out`, None
        when absent, 529), its `source` (`check` for a round's attempt taken from a `check`,
        `take_check()`, 559, else None), and its output's tail, unindented ([] for none)."""'''),
    ('''                             "untracked": 0, "reused": None, "timed_out": None,
                                 "tail": []})  # fmt: skip
    ''','''                             "untracked": 0, "reused": None, "timed_out": None,
                                 "source": None, "tail": []})  # fmt: skip
    '''),
    ('''            attempts[-1]["timed_out"] = m.group(1)
            elif attempts and run_records.TAIL_RE.match(line):
    ''','''            attempts[-1]["timed_out"] = m.group(1)
            elif attempts and (m := run_records.FROM_CHECK_RE.match(line)):
                attempts[-1]["source"] = m.group(1)
            elif attempts and run_records.TAIL_RE.match(line):
    '''))
    EOF
    T='uv run --group dev pytest -q tests/test_modules.py'
    P="uv run --group dev python"
    $P "$TMPDIR/s1t.py" && $T -k "both_gate_readers or from_a_check" 2>&1 | tail -12; echo; echo GREEN; $P "$TMPDIR/s1c.py" && $T 2>&1 | tail -12
Exit: 127
Output:
    (eval):107: command not found: uv run --group dev python

    GREEN
    (eval):107: command not found: uv run --group dev python

### Call 23

Command:
    uv run --group dev python "$TMPDIR/s1t.py" && uv run --group dev pytest -q tests/test_modules.py -k "both_gate_readers or from_a_check" 2>&1 | tail -12; echo; echo GREEN; uv run --group dev python "$TMPDIR/s1c.py" && uv run --group dev pytest -q tests/test_modules.py 2>&1 | tail -12
Exit: 0
Output:
    E       KeyError: 'source'

    tests/test_modules.py:3129: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike[GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: abc\nExit: 0\n]
    FAILED tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike[GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: ./check.sh\nBuild: abc\nExit: 1\nSeconds: 3.0\n\nLast 80 lines of its output:\n\n    3 failed, 9 pass
    FAILED tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike[GATE: PASS\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: make check\nExit: timeout\n\nLast 80 lines of its output:\n\n    (no output)\n\n## Attempt 2\n\nVerdi
    FAILED tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike[GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nCommand: ./round-check.sh\nScope: round\nExit: 0\n\nLast 80 lines of its output:\n\n    Scope: full\n\n## Atte
    FAILED tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike[GATE: PASS\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: ./check.sh\nBuild: abc\nExit: 1\nSeconds: 3.0\nWaited: 0\n\nLast 80 lines of its output:\n\n    From:
    FAILED tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike[ACCEPT: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nBuild: abc\nBy: train\nTimed out: The tables match (300s), It builds (5s)\n\n- The tables match: timed out a
    FAILED tests/test_modules.py::test_a_gate_from_a_check_adds_no_idle_time - Ke...
    7 failed, 186 deselected in 0.76s

    GREEN
    ........................................................................ [ 37%]
    ........................................................................ [ 74%]
    .................................................                        [100%]
    193 passed in 85.36s (0:01:25)

### Call 24

Command:
    cat > "$TMPDIR/s2t.py" <<'EOF'
    from pathlib import Path
    p=Path("tests/test_factory_gate.py"); s=p.read_text(encoding="utf-8")
    a=s.index("@pytest.mark.portable\ndef test_a_green_check_writes_nothing_and_never_clears_the_gate")
    b=s.index("def test_the_builders_prompts_name_the_check_command")
    new='''# ---------------------------------------------------- a check stands for the round's gate (559)


    def _counted(tmp_path: Path, then: str = "true") -> tuple[str, Path]:
        """A check command that adds a line to a file outside the repo each time it runs, and `then`
        after it; and that file."""
        ran = tmp_path / "ran"
        return f'echo ran >> "{ran.as_posix()}"; {then}', ran


    def _times(ran: Path) -> int:
        return len(ran.read_text(encoding="utf-8").splitlines()) if ran.exists() else 0


    def _checked(root: Path, capfd, code: int = 0) -> None:
        assert factory.cmd_check(root, "008") == code, capfd.readouterr()
        capfd.readouterr()


    def _snapped(root: Path, capfd, n: int = 1) -> dict:
        code, out = _run(capfd, factory.cmd_snapshot, root, "008", n)
        assert code == 0 and (root / out["snapshot"]).is_file(), out
        return out


    def _ledger(root: Path) -> Path:
        return Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER


    def _check_rows(root: Path) -> list[dict]:
        path = _ledger(root)
        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        return [row for row in map(json.loads, lines) if "check" in row]


    def _attempts(root: Path, name: str = "round-1.gate.md") -> list[dict]:
        path = root / ".sdlc" / "work" / NAME / "build" / name
        return (factory.read_gate_file(path) or {"attempts": []})["attempts"]


    def test_a_check_records_what_it_ran_in_the_ledger(tmp_path, capfd) -> None:
        """559 R1: a green and a red `check` each append one ledger row, with what it ran, on which
        tree and for how long, that vouches for no record and is no person's or `closes:` row."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        red = tmp_path / "red"
        command = f'test ! -e "{red.as_posix()}"'
        _gate_config(root, command)
        (root / "new.txt").write_text("new\\n", encoding="utf-8")
        _checked(root, capfd)
        tree = factory.worktree_tree(root)
        red.touch()
        _checked(root, capfd, 1)
        green, failed = rows = _check_rows(root)
        keys = {"change", "check", "exit", "command", "tree", "untracked", "seconds", "python", "at"}
        for row, verdict, code in ((green, "PASS", "0"), (failed, "FAIL", "1")):
            assert set(row) == keys, row
            assert (row["change"], row["check"], row["exit"]) == (NAME, verdict, code), row
            assert (row["command"], row["untracked"]) == (command, 1), row
            assert row["seconds"] >= 0 and row["python"], row
            assert re.fullmatch(r"\\d{4}-\\d\\d-\\d\\dT\\d\\d:\\d\\d:\\d\\dZ", row["at"]), row
        moved = _git(root, "diff-tree", "-r", "--name-only", green["tree"], tree).splitlines()
        assert all(p.startswith(f".sdlc/work/{NAME}/runs/") for p in moved), moved
        assert "new.txt" in _git(root, "ls-tree", "-r", "--name-only", green["tree"]).splitlines()
        record = folder / "build" / "round-1.gate.md"
        record.parent.mkdir()
        for row in rows:
            record.write_text(json.dumps(row) + "\\n", encoding="utf-8")
            assert not factory.vouched(root, folder, record)
        assert factory.person_rows(root, folder) == [] and factory.recorded_closes(folder) == []


    @pytest.mark.parametrize("case", ["exit", "timeout", "edits"])
    def test_only_a_pass_by_the_gates_rule_counts(tmp_path, capfd, monkeypatch, case) -> None:
        """559 R2: a check that exits non-zero, runs past `GATE_TIMEOUT` or edits a tracked file is a
        `FAIL` row, and the round's gate is still owed after the report and its snapshot."""
        root = _change(tmp_path)
        command = {"exit": "exit 3", "timeout": "exec sleep 5", "edits": "echo more >> README.md"}
        _gate_config(root, command[case])
        if case == "timeout":
            monkeypatch.setattr(factory, "GATE_TIMEOUT", 0.5)
        _checked(root, capfd, {"exit": 3, "timeout": 1, "edits": 0}[case])
        [row] = _check_rows(root)
        said = {"exit": "3", "timeout": "timeout", "edits": "0"}[case]
        assert (row["check"], row["exit"]) == ("FAIL", said), row
        _build_report(root, 1)
        gate = _snapped(root, capfd)["gate"]
        assert gate["taken"] is False and "fail" in gate["why"], gate
        assert _verdicts(root, capfd)["next"] == "gate" and _attempts(root) == []


    def test_a_check_whose_row_cant_be_written_says_so_and_counts_for_nothing(tmp_path, capfd) -> None:
        """559 R3: with a ledger nothing can append to, `check` keeps its code and its output, says so
        in one stderr line, and nothing counts."""
        root = _change(tmp_path)
        _gate_config(root, "echo base-ran")
        _ledger(root).mkdir()
        assert factory.cmd_check(root, "008") == 0
        said = capfd.readouterr()
        assert said.out == "base-ran\\n", said
        [line] = [x for x in said.err.splitlines() if "counts for nothing" in x]
        assert line.startswith(f"{NAME}: "), line
        _ledger(root).rmdir()
        _build_report(root, 1)
        assert "gate" not in _snapped(root, capfd)
        assert _verdicts(root, capfd)["next"] == "gate"


    @pytest.mark.portable
    def test_a_green_check_is_taken_as_the_rounds_gate(tmp_path, capfd) -> None:
        """559 R3, R4, R5, R6: a green `check` writes no gate record; once the builder has reported,
        the round's snapshot takes it as a vouched `PASS` in the gate's shape, `From: check` in the
        place of `Seconds:` and `Waited:`, and the round goes to review, the command run once."""
        root = _change(tmp_path)
        command, ran = _counted(tmp_path)
        _gate_config(root, command)
        folder = root / ".sdlc" / "work" / NAME
        (root / "README.md").write_text("built\\n", encoding="utf-8")
        (root / "new.txt").write_text("new\\n", encoding="utf-8")
        before = {k: v for k, v in _files(folder).items() if not k.startswith("runs/")}
        _checked(root, capfd)
        after = {k: v for k, v in _files(folder).items() if not k.startswith("runs/")}
        assert after == before, "only the machine's own rows"
        _build_report(root, 1)
        assert _verdicts(root, capfd)["next"] == "gate", "nothing counts until the snapshot"
        out = _snapped(root, capfd)
        record = folder / "build" / "round-1.gate.md"
        assert out["gate"] == {"taken": True, "attempt": 1, "to": record.relative_to(root).as_posix()}
        assert _verdicts(root, capfd)["next"] == "review"
        assert _times(ran) == 1, "the check ran once, and no gate ran it again"
        assert factory.vouched(root, folder, record)

        [row] = _check_rows(root)
        [attempt] = _attempts(root)
        assert (attempt["verdict"], attempt["exit"], attempt["command"]) == ("PASS", "0", command)
        assert attempt["build"] == factory.build_hash(folder, 1)
        assert (attempt["scope"], attempt["worktree"]) == ("full", row["tree"])
        assert (attempt["untracked"], attempt["source"]) == (1, "check")
        text = record.read_text(encoding="utf-8")
        assert text.startswith("GATE: PASS\\n\\n## Attempt 1\\n\\nVerdict: PASS\\n"), text
        assert f"\\nFrom: check, {row['seconds']}s, ended {row['at']}\\n" in text, text
        assert "Seconds:" not in text and "Waited:" not in text, text
        assert len(attempt["tail"]) == 1 and "the session that ran the check" in attempt["tail"][0]


    def test_a_check_is_never_added_to_a_record_the_script_didnt_write(tmp_path, capfd) -> None:
        """559 R6: over a hand-written gate record nothing is taken, and the file is left as it is."""
        root = _change(tmp_path)
        _gate_config(root, "true")
        _checked(root, capfd)
        _build_report(root, 1)
        record = root / ".sdlc" / "work" / NAME / "build" / "round-1.gate.md"
        mine = "GATE: FAIL\\n\\n## Attempt 1\\n\\nVerdict: FAIL\\nExit: 1\\n"
        record.write_text(mine, encoding="utf-8")
        gate = _snapped(root, capfd)["gate"]
        assert gate["taken"] is False and "round-1.gate.md" in gate["why"], gate
        assert record.read_text(encoding="utf-8") == mine


    def _edit(root: Path, path: str) -> None:
        file = root / path
        before = file.read_text(encoding="utf-8") if file.is_file() else ""
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(before + "edited\\n", encoding="utf-8")


    OWN = f".sdlc/work/{NAME}"


    @pytest.mark.parametrize(
        "path",
        ["README.md", "-README.md", "new.txt", f"{OWN}/plan.md", f"{OWN}/notes.md", f"{OWN}/checks.md"],
    )
    def test_an_edit_after_the_check_voids_it(tmp_path, capfd, path) -> None:
        """559 R7, R13: a tracked file edited or deleted, a new untracked file, or an edit to the
        change's own notes after the check, and the gate runs: the snapshot names what differs."""
        root = _change(tmp_path)
        _gate_config(root, "true")
        _checked(root, capfd)
        if path.startswith("-"):
            path = path[1:]
            (root / path).unlink()
        else:
            _edit(root, path)
        _build_report(root, 1)
        gate = _snapped(root, capfd)["gate"]
        assert set(gate) == {"taken", "why"} and gate["taken"] is False, gate
        assert path in gate["why"], gate
        assert _verdicts(root, capfd)["next"] == "gate" and _attempts(root) == []


    def test_what_the_script_writes_since_leaves_it_good(tmp_path, capfd) -> None:
        """559 R7: the change's `build/` and `runs/` and its `decisions.md`, which the script and the
        person write between the check and the snapshot, leave the check good."""
        root = _change(tmp_path)
        _gate_config(root, "true")
        _checked(root, capfd)
        for path in ("build/extra.md", "runs/costs.jsonl", "decisions.md"):
            _edit(root, f"{OWN}/{path}")
        _build_report(root, 1)
        assert _snapped(root, capfd)["gate"]["taken"] is True


    def test_a_file_staged_since_the_check_voids_it(tmp_path, capfd) -> None:
        """559 R8: a check reading git's index never saw a file untracked as it ran, so staging it
        since voids the check, though the tree is the same."""
        root = _change(tmp_path)
        _gate_config(root, "true")
        (root / "new.txt").write_text("new\\n", encoding="utf-8")
        _checked(root, capfd)
        _git(root, "add", "new.txt")
        _build_report(root, 1)
        gate = _snapped(root, capfd)["gate"]
        assert gate["taken"] is False and "untracked" in gate["why"], gate
        assert _verdicts(root, capfd)["next"] == "gate"


    @pytest.mark.parametrize("since", ["red check", "red gate", "green gate"])
    def test_only_the_newest_run_counts(tmp_path, capfd, since) -> None:
        """559 R9: a green check is never taken after a later red one on the same tree, nor after the
        round's gate has run since, whichever way it went."""
        root = _change(tmp_path)
        red = tmp_path / "red"
        _gate_config(root, f'test ! -e "{red.as_posix()}"')
        _checked(root, capfd)
        _build_report(root, 1)
        if since.startswith("red"):
            red.touch()
        if since == "red check":
            _checked(root, capfd, 1)
        else:
            assert _gate(root, capfd)[0] == (1 if since == "red gate" else 0)
        ran = [a["verdict"] for a in _attempts(root)]
        assert _snapped(root, capfd)["gate"]["taken"] is False
        assert [a["verdict"] for a in _attempts(root)] == ran, "no attempt was added"
        if since == "red check":
            assert _verdicts(root, capfd)["next"] == "gate"


    def test_a_check_is_taken_once(tmp_path, capfd) -> None:
        """559 R9: a check already taken is spent: a report added to since, a new build, is gated."""
        root = _change(tmp_path)
        _gate_config(root, "true")
        _checked(root, capfd)
        _build_report(root, 1)
        assert _snapped(root, capfd)["gate"]["taken"] is True
        _fixed(root)
        assert _snapped(root, capfd)["gate"]["taken"] is False
        assert len(_attempts(root)) == 1 and _verdicts(root, capfd)["next"] == "gate"


    def test_a_check_after_a_red_gate_is_the_next_attempt(tmp_path, capfd) -> None:
        """559 R4, R9: a check run after the round's red gate, on the fix, is the round's second
        attempt, the first left as it was."""
        root = _change(tmp_path)
        red = tmp_path / "red"
        red.touch()
        _gate_config(root, f'test ! -e "{red.as_posix()}"')
        _build_report(root, 1)
        assert _gate(root, capfd)[0] == 1
        red.unlink()
        _checked(root, capfd)
        _fixed(root)
        assert _snapped(root, capfd)["gate"]["attempt"] == 2
        assert [(a["verdict"], a["source"]) for a in _attempts(root)] == [
            ("FAIL", None), ("PASS", "check")]  # fmt: skip
        assert _verdicts(root, capfd)["next"] == "review"


    def test_a_check_of_another_command_is_not_taken(tmp_path, capfd) -> None:
        """559 R10: the base branch's `[commands] check` changed since, so what ran isn't the gate."""
        root = _change(tmp_path)
        _gate_config(root, "true")
        _checked(root, capfd)
        _gate_config(root, "true && true")
        _build_report(root, 1)
        gate = _snapped(root, capfd)["gate"]
        assert gate["taken"] is False and "[commands] check" in gate["why"], gate
        assert _verdicts(root, capfd)["next"] == "gate"


    def test_a_whole_check_satisfies_a_round_check_round(tmp_path, capfd) -> None:
        """559 R11: with `round_check` set, a green whole `check` is taken as a full attempt, naming
        `check`'s command, and `round_check` never runs."""
        root = _change(tmp_path)
        fast = tmp_path / "fast-ran"
        _round_config(root, "true", f'touch "{fast.as_posix()}"')
        _checked(root, capfd)
        _build_report(root, 1)
        assert _snapped(root, capfd)["gate"]["taken"] is True
        lines = _attempt_lines(root / ".sdlc" / "work" / NAME)
        assert "Command: true" in lines and not [x for x in lines if x.startswith("Scope:")], lines
        assert _verdicts(root, capfd)["next"] == "review" and not fast.exists()


    def test_a_report_that_claims_a_check_counts_for_nothing(tmp_path, capfd) -> None:
        """559 R12: a report saying the check passed, and citing it, with no check the script ran."""
        root = _change(tmp_path)
        _gate_config(root, "true")
        line = f"uv run --quiet --script {factory.FACTORY_SCRIPT.as_posix()} check 008"
        folder = root / ".sdlc" / "work" / NAME / "build"
        folder.mkdir()
        text = f"The whole check passed.\\nFrom: check, 9.0s, ended now\\n\\n## Evidence\\n\\n$ {line}\\n"
        (folder / "round-1.md").write_text(text, encoding="utf-8")
        _recorded(folder / "round-1.md")
        assert "gate" not in _snapped(root, capfd), "R13: no check row, no key"
        assert _verdicts(root, capfd)["next"] == "gate"


    def test_a_landing_gate_and_a_reviewed_round_take_no_check(tmp_path, capfd) -> None:
        """559 R14: after a green check on the same tree, `gate --land` still runs its command, and a
        snapshot of a round that has a review, or of an older round, takes nothing."""
        root = _change(tmp_path)
        command, ran = _counted(tmp_path)
        _gate_config(root, command)
        _build_report(root, 1)
        _checked(root, capfd)
        (root / OWN / "reviews" / "land-1").mkdir(parents=True)
        assert _run(capfd, factory.cmd_gate, root, "008", True)[0] == 0
        assert _times(ran) == 2 and _attempts(root, "land-1.gate.md")[0]["source"] is None
        _checked(root, capfd)
        _build_report(root, 2)
        assert "newest" in _snapped(root, capfd, 1)["gate"]["why"]
        _round(root, 2)
        _checked(root, capfd)
        assert "review" in _snapped(root, capfd, 2)["gate"]["why"]
        assert _attempts(root) == [] and _attempts(root, "round-2.gate.md") == []


    '''
    s=s[:a]+new+s[b:]
    s=s.replace("    _on_main,\n    _round,\n","    _on_main,\n    _recorded,\n    _round,\n",1)
    p.write_text(s,encoding="utf-8",newline="\n")
    EOF
    uv run --group dev python "$TMPDIR/s2t.py" && uv run --group dev pytest -q tests/test_factory_gate.py -k "check" 2>&1 | grep -E "^E  |FAILED|passed|failed" | cut -c1-200 | tail -60; grep -n "^def _utc_now\|^GATE_TAIL\|^def python_found\|^def _git_z" plugins/factory/scripts/factory.py
Exit: 0
Output:
    FAILED tests/test_factory_gate.py::test_a_green_check_is_taken_as_the_rounds_gate
    FAILED tests/test_factory_gate.py::test_a_check_is_never_added_to_a_record_the_script_didnt_write
    FAILED tests/test_factory_gate.py::test_an_edit_after_the_check_voids_it[README.md]
    FAILED tests/test_factory_gate.py::test_an_edit_after_the_check_voids_it[-README.md]
    FAILED tests/test_factory_gate.py::test_an_edit_after_the_check_voids_it[new.txt]
    FAILED tests/test_factory_gate.py::test_an_edit_after_the_check_voids_it[.sdlc/work/008-reopen-drafts/plan.md]
    FAILED tests/test_factory_gate.py::test_an_edit_after_the_check_voids_it[.sdlc/work/008-reopen-drafts/notes.md]
    FAILED tests/test_factory_gate.py::test_an_edit_after_the_check_voids_it[.sdlc/work/008-reopen-drafts/checks.md]
    FAILED tests/test_factory_gate.py::test_a_file_staged_since_the_check_voids_it
    FAILED tests/test_factory_gate.py::test_only_the_newest_run_counts[red check]
    FAILED tests/test_factory_gate.py::test_a_check_is_taken_once - KeyError: 'gate'
    FAILED tests/test_factory_gate.py::test_a_check_after_a_red_gate_is_the_next_attempt
    FAILED tests/test_factory_gate.py::test_a_check_of_another_command_is_not_taken
    FAILED tests/test_factory_gate.py::test_a_whole_check_satisfies_a_round_check_round
    FAILED tests/test_factory_gate.py::test_a_landing_gate_and_a_reviewed_round_take_no_check
    17 failed, 25 passed, 104 deselected in 15.50s
    541:GATE_TAIL = 80
    834:def _git_z(root: Path, *args: str) -> list[str] | None:
    911:def python_found(env: dict[str, str]) -> str:
    4674:def _utc_now() -> str:

### Call 25

Command:
    cat > "$TMPDIR/s2c.py" <<'EOF'
    from ed import ed
    F="plugins/factory/scripts/factory.py"
    ed(F,
    # ---- the row's reader, the attempt's writer and the taking
    ('''def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
    ''','''# The ledger's fourth row (559): what `check` ran, once its command ended (`_record_check()`), as
    # `{"change", "check": "PASS"|"FAIL", "exit", "command", "tree", "untracked", "seconds",
    # "python", "at"}`. With no `record` or `sha256` it vouches for nothing, and is no verdict of its
    # own: `take_check()` alone reads it, for the round's gate attempt. The factory's alone.
    ROUND_GATE_RE = re.compile(r"^build/round-\\d+\\.gate\\.md$")


    def newest_check(root: Path, folder: Path) -> tuple[dict | None, bool]:
        """Change `folder`'s newest check row, None without one, and whether the ledger vouched for a
        round's gate record of the change after it. The ledger's order is the only clock: an older
        pass never overrules a newer gate, and a check taken once, which vouches for a record too, is
        spent. A line that won't parse is skipped."""
        where = _slot_dir(root)
        try:
            lines = (
                (where / run_records.RECORDS_LEDGER).read_text(encoding="utf-8").splitlines()
                if where
                else []
            )
        except (OSError, UnicodeDecodeError):
            return None, False
        newest, gated = None, False
        for line in lines:
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if not isinstance(row, dict) or row.get("change") != folder.name:
                continue
            if "check" in row:
                newest, gated = row, False
            elif ROUND_GATE_RE.match(str(row.get("record"))):
                gated = True
        return newest, gated


    def _untracked_count(root: Path) -> int | None:
        """How many paths outside the change folders are untracked, which a check reading git's index
        can't see until they are committed (484), by the landing's own reader, every change folder
        exempt (515 R2); None when git can't say."""
        entries = landing._status_entries(root)
        if entries is None:
            return None
        return len(landing.untracked_outside(entries, root, root / work_rel(root)))


    def _check_stale(root: Path, folder: Path, n: int, base: str, row: dict, gated: bool) -> str | None:
        """Why the check `row` can't stand for round `n`'s gate, or None when it can (559): the round
        is the newest build round, unreviewed; the check passed, by the base branch's `[commands]
        check` as it is now, with no round gate recorded since; and the worktree is as it was, but for
        what the script and the person write between a check and the snapshot (the change's own
        `build/` and `runs/`, and its `decisions.md`), nothing untracked then being staged now."""
        if n != build_round(folder):
            return f"round {n} isn't the newest build round"
        if any((folder / "reviews" / f"round-{n}").glob("*.md")):
            return f"round {n} has a review already"
        if row["check"] != "PASS":
            return f"the newest check failed (exit {row.get('exit')})"
        if gated:
            return "a round's gate was recorded after the check"
        if row.get("command") != _base_check(root, base):
            return "the base branch's [commands] check isn't the command the check ran"
        path = gate_path(folder, n)
        if _unvouched_refusal(root, folder, path):
            return f"{path.relative_to(folder).as_posix()} isn't a record the script wrote"
        then, now = row.get("tree"), worktree_tree(root)
        moved = None
        if then and now:
            moved = _git_z(root, "diff-tree", "-r", "--name-only", "-z", "--no-renames", then, now)
        if moved is None:
            return "git can't compare the worktree with the tree the check ran on"
        own = f"{work_rel(root)}/{folder.name}/"
        written = (f"{own}build/", f"{own}runs/")
        moved = [p for p in moved if not p.startswith(written) and p != f"{own}decisions.md"]
        if moved:
            more = f" and {len(moved) - 5} more" if len(moved) > 5 else ""
            return f"changed since the check: {', '.join(moved[:5])}{more}"
        unseen = _untracked_count(root)
        if unseen is None or unseen != row.get("untracked"):
            return "what is untracked isn't what was as the check ran"
        return None


    def take_check(root: Path, folder: Path, n: int, base: str) -> dict | None:
        """Take change `folder`'s newest `check` as round `n`'s gate attempt when it can stand for it
        (`_check_stale()`, 559), so the gate doesn't run the same command on the same tree again:
        `{taken, attempt, to}`, or `{taken: False, why}`; None with no check on record. Read from the
        script's own row, never from a reply. The attempt is the gate's, with a `From: check` line in
        the place of `Seconds:` and `Waited:`, which would count the builder's own time twice, and no
        output: `check` prints its own to the session that ran it."""
        row, gated = newest_check(root, folder)
        if row is None:
            return None
        if why := _check_stale(root, folder, n, base, row, gated):
            return {"taken": False, "why": why}
        unseen = f"Untracked: {row['untracked']}\\n" if row["untracked"] else ""
        lines = (
            f"Command: {row['command']}\\nWorktree: {row['tree']}\\n{unseen}"
            f"Build: {build_hash(folder, n)}\\nExit: {row['exit']}\\nPython: {row['python']}\\n"
            f"From: check, {row['seconds']}s, ended {row['at']}\\nTree: unchanged\\n"
        )
        tail = "    its output went to the session that ran the check\\n"
        path = gate_path(folder, n)
        try:
            attempt, why = _add_attempt(root, folder, path, "GATE", "PASS", lines, tail)
        except OSError as e:
            why = f"couldn't write {path.relative_to(folder).as_posix()}: {e}"
        if why:
            return {"taken": False, "why": why}
        parking.drop_gate_park(folder)
        return {"taken": True, "attempt": attempt, "to": path.relative_to(root).as_posix()}


    def _add_attempt(
        root: Path, folder: Path, path: Path, head: str, verdict: str, lines: str, tail: str
    ) -> tuple[int, str | None]:
        """Add an attempt to the gate record at `path`, `lines` its fields after the verdict and
        `tail` its output, indented: the one writer of an attempt, for `gate` and `take_check()`. Its
        number, and why the ledger couldn't vouch for it, with nothing written, or None. The caller
        has refused a record the script didn't write (`_unvouched_refusal()`)."""
        attempt = len((read_gate_file(path) or {"attempts": []})["attempts"]) + 1
        section = (
            f"## Attempt {attempt}\\n\\nVerdict: {verdict}\\n{lines}\\n"
            f"Last {GATE_TAIL} lines of its output:\\n\\n{tail}"
        )
        # The first line is the latest verdict; the attempts before it stay as they were.
        earlier = path.read_text(encoding="utf-8").partition("\\n")[2] if path.is_file() else ""
        earlier = earlier.rstrip("\\n") + "\\n" if earlier.strip() else ""
        path.parent.mkdir(parents=True, exist_ok=True)
        text = f"{head}: {verdict}\\n{earlier}\\n{section}"
        # Vouched before it is written: a stop between the two leaves a hash no file holds, never a
        # record the ledger doesn't.
        try:
            _vouch(root, folder, path, text)
        except OSError as e:
            rel = path.relative_to(folder).as_posix()
            return attempt, f"couldn't vouch for {rel}, so wrote nothing: {e}"
        path.write_text(text, encoding="utf-8", newline="\\n")
        return attempt, None


    def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
    '''),
    # ---- snapshot
    ('''    land (`landing._unlanded()`, 415), a gate's output the base ignores. A file in the change's
        folder, never a commit, a stash or anything under `.git/`."""
    ''','''    land (`landing._unlanded()`, 415), a gate's output the base ignores. A file in the change's
        folder, never a commit, a stash or anything under `.git/`. The build is whole once this is
        written, so a green `check` that ran on it is then taken as the round's gate attempt, `gate`
        in what it prints saying so, or why not (`take_check()`, 559)."""
    '''),
    ('''    rel = path.relative_to(root).as_posix()
        return emit({"change": folder.name, "snapshot": rel, "paths": len(lines)})
    ''','''    out = {"change": folder.name, "snapshot": path.relative_to(root).as_posix(),
               "paths": len(lines)}  # fmt: skip
        if (gate := take_check(root, folder, n, base)) is not None:
            out["gate"] = gate
        return emit(out)
    '''),
    # ---- check
    ('''    already holds (`MACHINE_HELD`, 355 R7), its output straight through and its exit code
        the command's: an agent's full run of the suite, waiting its turn with the gates. Writes
        only the machine's own records (its wait's and use's rows, 359, 360, into a factory run's
        `runs/`) and proves nothing to the script: the gate's record stays the one proof of a build.
    ''','''    already holds (`MACHINE_HELD`, 355 R7), its output straight through and its exit code
        the command's: an agent's full run of the suite, waiting its turn with the gates. Writes
        the machine's own records (its wait's and use's rows, 359, 360, into a factory run's
        `runs/`) and, once the command ends, one row in the records ledger: its verdict by the gate's
        own rule, and the tree it ran on (`_record_check()`, 559). No gate record: `snapshot` takes a
        green one as the round's gate attempt, only while nothing has changed since (`take_check()`).
    '''),
    ('''            sys.stdout.flush()
                try:
                    done = _run_check(root, command, catch, cpus)
                except subprocess.TimeoutExpired:
                    print(f"{folder.name}: timed out after {GATE_TIMEOUT}s", file=sys.stderr,
                          flush=True)  # fmt: skip
                    return 1
                except OSError as e:
                    print(f"{folder.name}: didn't run: {e}", file=sys.stderr, flush=True)
                    return 1
        except SlotWaitExpired as e:
            print(f"{folder.name}: {e}, so the check didn't run", file=sys.stderr, flush=True)
            return 1
        if catch:
    ''','''            sys.stdout.flush()
                # What the gate reads of the tree, before and after. A file that goes away as it is
                # read leaves a None, which never counts, and never costs the caller the exit code.
                _git_forget()
                tree = unseen = before = after = None
                with suppress(OSError):
                    tree, unseen = worktree_tree(root), _untracked_count(root)
                    before = _landing_hashes(root, base)
                start, done = time.monotonic(), None
                try:
                    done = _run_check(root, command, catch, cpus)
                except subprocess.TimeoutExpired:
                    print(f"{folder.name}: timed out after {GATE_TIMEOUT}s", file=sys.stderr,
                          flush=True)  # fmt: skip
                except OSError as e:
                    print(f"{folder.name}: didn't run: {e}", file=sys.stderr, flush=True)
                    return 1
                seconds = round(time.monotonic() - start, 1)
                with suppress(OSError):
                    after = _landing_hashes(root, base)
        except SlotWaitExpired as e:
            print(f"{folder.name}: {e}, so the check didn't run", file=sys.stderr, flush=True)
            return 1
        passed = done is not None and done.returncode == 0 and before is not None and after == before
        _record_check(root, folder, {
            "check": "PASS" if passed else "FAIL",
            "exit": "timeout" if done is None else str(done.returncode), "command": command,
            "tree": tree, "untracked": unseen, "seconds": seconds,
        })  # fmt: skip
        if done is None:
            return 1
        if catch:
    '''),
    ('''@command(
        "check",
        "the base branch's check, in a gate slot, recording nothing",
    ''','''def _record_check(root: Path, folder: Path, ran: dict) -> None:
        """Append `check`'s ledger row for change `folder`: what it `ran`, the `python` its command
        found and when it ended (559 R1). A ledger that can't take it is one line on stderr, and the
        check then counts for nothing."""
        row = {"change": folder.name, **ran,
               "python": _placeholders(python_found(child_env()), root), "at": _utc_now()}  # fmt: skip
        try:
            _append_ledger(root, json.dumps(row) + "\\n")
        except OSError as e:
            print(f"{folder.name}: this check couldn't be recorded, so it counts for nothing: {e}",
                  file=sys.stderr, flush=True)  # fmt: skip


    @command(
        "check",
        "the base branch's check, in a gate slot, which a round's gate may stand on",
    '''),
    # ---- the gate
    ('''                # What a check reading git's index can't see until it is committed (484), by the
                    # landing's own reader, every change folder exempt (515 R2); 0 when git can't say.
                    unseen = 0 if land else len(landing.untracked_outside(
                        landing._status_entries(root) or [], root, root / work_rel(root)
                    ))  # fmt: skip
    ''','''                unseen = 0 if land else _untracked_count(root) or 0
    '''),
    ('''    attempt = len((read_gate_file(path) or {"attempts": []})["attempts"]) + 1
        output = _placeholders(output, root)
    ''','''    output = _placeholders(output, root)
    '''),
    ('''    section = (
            f"## Attempt {attempt}\\n\\nVerdict: {verdict}\\nCommand: {command}\\n{said}"
            f"Build: {built}\\nExit: {exit_text}\\nPython: {python}\\nSeconds: {seconds}\\n"
            f"Waited: {waited}\\n"
            f"Tree: {tree}\\n\\n"
            f"Last {GATE_TAIL} lines of its output:\\n\\n{tail}"
        )
        # The first line is the latest verdict; the attempts before it stay as they were.
        earlier = path.read_text(encoding="utf-8").partition("\\n")[2] if path.is_file() else ""
        earlier = earlier.rstrip("\\n") + "\\n" if earlier.strip() else ""
        path.parent.mkdir(parents=True, exist_ok=True)
        head = "BUILD" if build else "GATE"
        text = f"{head}: {verdict}\\n{earlier}\\n{section}"
        # Vouched before it is written: a stop between the two leaves a hash no file holds, never a
        # record the ledger doesn't.
        try:
            _vouch(root, folder, path, text)
        except OSError as e:
            why = f"couldn't vouch for {path.relative_to(folder).as_posix()}, so wrote nothing: {e}"
            return emit({"change": folder.name, "refusals": [why]}, 1)
        path.write_text(text, encoding="utf-8", newline="\\n")
    ''','''    lines = (
            f"Command: {command}\\n{said}Build: {built}\\nExit: {exit_text}\\nPython: {python}\\n"
            f"Seconds: {seconds}\\nWaited: {waited}\\nTree: {tree}\\n"
        )
        head = "BUILD" if build else "GATE"
        attempt, why = _add_attempt(root, folder, path, head, verdict, lines, tail)
        if why:
            return emit({"change": folder.name, "refusals": [why]}, 1)
    '''),
    # ---- the module's docstring
    ('''`gate` its attempt to `build/round-<N>.gate.md` (with its `Seconds:` and its slot wait, `Waited:`),
    ''','''`gate` its attempt to `build/round-<N>.gate.md` (with its `Seconds:` and its slot wait, `Waited:`),
    `snapshot` a hash of the build to `build/round-<N>.files`, and a green `check` of that same tree to
    the round's gate record (`From: check`, `take_check()`),
    '''),
    ('''`check`, an agent's full run of the same command, which writes nothing; `sdlc.py gate`,
    ''','''`check`, an agent's full run of the same command, which writes no file of the change's but the
    machine's rows, and one row in the records ledger there, which `snapshot` reads; `sdlc.py gate`,
    '''))
    EOF
    uv run --group dev python "$TMPDIR/s2c.py" && uv run --group dev ruff format . && uv run --group dev ruff check . ; uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_factory_gate.py tests/test_hand_gate.py tests/test_records_ledger.py tests/test_modules.py 2>&1 | tail -30; git diff --stat
Exit: 0
Output:
            """500 R7: neither new module defines a top-level name `factory.py`, `landing.py` or the other
            new module defines, the binding aside, so no alias keeps an old reach working while the code
            calls another copy."""
            for module, other in ((TRAIN_PY, PATCH_PY), (PATCH_PY, TRAIN_PY)):
                elsewhere = set().union(*(_defined(_tree(p)) for p in (FACTORY_PY, LANDING_PY, other)))
                both = (_defined(_tree(module)) & elsewhere) - {"factory"}
    >           assert not both, f"{module.name} defines these again: {sorted(both)}"
    E           AssertionError: train.py defines these again: ['ROUND_GATE_RE']
    E           assert not {'ROUND_GATE_RE'}

    tests/test_modules.py:795: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_no_name_is_defined_twice_across_the_split
    1 failed, 436 passed in 109.75s (0:01:49)
     plugins/factory/scripts/factory.py | 235 ++++++++++++++++++++++----
     scripts/run_records.py             |  11 +-
     tests/test_factory_gate.py         | 332 +++++++++++++++++++++++++++++++++++--
     tests/test_modules.py              |  32 +++-
     4 files changed, 561 insertions(+), 49 deletions(-)
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 26

Command:
    cat > "$TMPDIR/s3.py" <<'EOF'
    from ed import ed
    ed("plugins/factory/scripts/factory.py",
    ('''own: `take_check()` alone reads it, for the round's gate attempt. The factory's alone.
    ROUND_GATE_RE = re.compile(r"^build/round-\\d+\\.gate\\.md$")


    ''','''own: `take_check()` alone reads it, for the round's gate attempt. The factory's alone.


    '''),
    ('''        elif ROUND_GATE_RE.match(str(row.get("record"))):
    ''','''        elif run_records.gate_kind(str(row.get("record")).removeprefix("build/")) == "round":
    '''))
    ed("tests/test_patch_round.py",
    ('''# ---------------------------------------------------------------- R13: when it is reviewed
    ''','''def test_a_patch_gate_runs_after_a_green_check(tmp_path, capfd) -> None:
        """559 R14: a green `check` on the same tree stands for no patch round's gate: `verdicts` asks
        for it, the snapshot of the build round takes nothing, and `gate --patch` runs its command."""
        ran = tmp_path / "ran"
        root = _ready(tmp_path, check=f'echo ran >> "{ran.as_posix()}"')
        assert _patch(root, capfd)[0] == 0
        _report(root, 1, "D1")
        assert factory.cmd_check(root, "008") == 0
        capfd.readouterr()
        code, out = _run(capfd, factory.cmd_snapshot, root, "008", 1)
        assert code == 0 and out["gate"]["taken"] is False, out
        assert _verdicts(root, capfd)["next"] == "gate"
        assert _run(capfd, factory.cmd_gate, root, "008", False, False, True)[0] == 0
        assert ran.read_text(encoding="utf-8").splitlines() == ["ran", "ran"]
        [attempt] = factory.read_gate_file(factory.patch_path(_folder(root), 1, "gate"))["attempts"]
        assert attempt["source"] is None and attempt["exit"] == "0", attempt


    # ---------------------------------------------------------------- R13: when it is reviewed
    '''))
    ed("tests/test_train.py",
    ('''@needs_uv
    def test_a_train_of_two_never_reuses_the_tips_round_gate(tmp_path, capsys) -> None:
    ''','''@needs_uv
    def test_a_train_of_one_reuses_a_round_gate_taken_from_a_check(tmp_path, capfd) -> None:
        """559 R15: a lone change whose round gate was taken from a `check` lands on it as on any
        green round attempt: its landing record a reused PASS, the host's command run once in all."""
        ran = tmp_path / "ran"
        root = _repo(tmp_path, check=f'echo ran >> "{ran.as_posix()}"')
        _commit(root, {"aa.txt": "before\\n"}, "aa.txt on the base")
        tree = _ready(root, "aa", {"aa.txt": "aa\\n"})
        folder, num = _folder(tree), tree.name.split("-")[0]
        # The round as it was before its reviews: a check counts only for an unreviewed one.
        reviews = folder / "reviews"
        reviews.rename(tmp_path / "reviews")
        assert factory.cmd_check(tree, num) == 0
        capfd.readouterr()
        code, out = _run(capfd, factory.cmd_snapshot, tree, num, 1)
        assert code == 0 and out["gate"]["taken"] is True, out
        (tmp_path / "reviews").rename(reviews)
        _file_an_idea(root, capfd, 1)
        _begin(root, capfd)
        readings = drive_train(factory, root, capfd)
        last = readings[-1]
        assert last["next"] == "done" and last["landed"] == [tree.name], last
        assert "gate" not in [r["next"] for r in readings], [r["next"] for r in readings]
        text = _git(root, "show", f"{_closes(root)[tree.name]}:.sdlc/work/{tree.name}/"
                                  "build/land-1.gate.md")  # fmt: skip
        assert "Exit: reused\\n" in text and "Reused: round-1 attempt 1, tree " in text, text
        assert ran.read_text(encoding="utf-8").splitlines() == ["ran"]


    @needs_uv
    def test_a_train_of_two_never_reuses_the_tips_round_gate(tmp_path, capsys) -> None:
    '''))
    ed("tests/test_retro.py",
    ('''def test_pipeline_red_gate_rate(tmp_path: Path) -> None:
    ''','''def _from_check(i: int) -> str:
        """Attempt `i` as `factory.py snapshot` takes one from a `check` (559)."""
        return (
            f"\\n## Attempt {i}\\n\\nVerdict: PASS\\nCommand: true\\nBuild: abc124\\nExit: 0\\n"
            "Python: python3\\nFrom: check, 570.0s, ended 2026-10-06T10:00:00Z\\nTree: unchanged\\n\\n"
            "Last 80 lines of its output:\\n\\n    in the session that ran the check\\n"
        )


    def test_a_gate_from_a_check_is_told_apart(tmp_path: Path) -> None:
        """559 R17: a round attempt taken from a `check` moves `from_check` alone, in this window and
        the last: the gates' seconds and waits are what they are without it, and the report's round
        line names the count only when there is one."""
        found, texts = [], []
        for taken in ("", _from_check(2)):
            root = _repo(tmp_path / ("with" if taken else "without"))
            gate = _gate_file(("FAIL", 10.0, 1.0)) + taken
            _factory(root, "001-old-run", {"decision.md": READY, "build/round-1.gate.md": gate})
            _retrospective(root, "2026-10-05", "# Direction\\n")
            _factory(root, "002-reopen-drafts", {
                "decision.md": READY, "build/round-1.gate.md": gate,
                "build/land-1.gate.md": _gate_file(("PASS", 50.0, 5.0)),
            }, closed="2026-10-06")  # fmt: skip
            out = _retro(root)
            found.append(out["pipeline"]["gates"])
            texts.append(sdlc.retro._pipeline_speed_text(out["pipeline"], out["window"]))
        for side in ("window", "previous"):
            without, with_one = (dict(g[side]["round"]) for g in found)
            assert (without.pop("from_check"), with_one.pop("from_check")) == (0, 1), side
            assert with_one == without and without["seconds"]["n"] == 1, side
            assert "from_check" not in found[1][side]["land"]
        assert [t.count("taken from a check") for t in texts] == [0, 2], texts
        [line] = [x for x in texts[1].splitlines() if x.startswith("- Round gates, this window")]
        assert "1 more taken from a check" in line, line


    def test_pipeline_red_gate_rate(tmp_path: Path) -> None:
    '''))
    EOF
    uv run --group dev python "$TMPDIR/s3.py" && uv run --group dev ruff format --quiet . ; grep -n "^def _repo\|^def _retro\b\|^sdlc =\|sdlc\.retro\._" tests/test_retro.py | head; uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_patch_round.py::test_a_patch_gate_runs_after_a_green_check tests/test_train.py::test_a_train_of_one_reuses_a_round_gate_taken_from_a_check tests/test_retro.py::test_a_gate_from_a_check_is_told_apart tests/test_modules.py::test_no_name_is_defined_twice_across_the_split 2>&1 | grep -E "^E  |FAILED|passed|failed" | cut -c1-300
Exit: 0
Output:
    34:sdlc = _load()
    76:def _repo(tmp_path: Path) -> Path:
    164:def _retro(root: Path) -> dict:
    224:    assert sdlc.retro.__file__ == str(ROOT / "scripts" / "retro.py")
    1932:    rows = sdlc.retro._evidence(
    2006:    times = sdlc.retro._times(tmp_path, ["sleep 0.5; cat junit.xml"])
    2010:    (row,) = sdlc.retro._evidence(tmp_path, ["sleep 0.5; cat junit.xml"])
    2017:    assert sdlc.retro._times(tmp_path, []) == {"state": "unset", "commands": []}
    2020:    failed = sdlc.retro._times(tmp_path, ["exit 4", "cat bad.xml"])
    2023:    ok = sdlc.retro._times(tmp_path, ["exit 4", "cat junit.xml"])
    E       AssertionError: assert 'mend' == 'gate'
    E
    E         - gate
    E         + mend
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-5541/popen-gw0/test_a_gate_from_a_check_is_to0/without/repo'
    FAILED tests/test_patch_round.py::test_a_patch_gate_runs_after_a_green_check
    FAILED tests/test_retro.py::test_a_gate_from_a_check_is_told_apart - FileNotF...
    2 failed, 2 passed in 5.26s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 27

Command:
    cat > "$TMPDIR/s4t.py" <<'EOF'
    from ed import ed
    ed("tests/test_patch_round.py",("def test_a_patch_gate_runs_after_a_green_check(tmp_path, capfd) -> None:","def test_a_patch_gate_runs_after_a_green_check(tmp_path, capfd, no_evidence_check) -> None:"))
    ed("tests/test_retro.py",('''        root = _repo(tmp_path / ("with" if taken else "without"))
    ''','''        where = tmp_path / ("with" if taken else "without")
            where.mkdir()
            root = _repo(where)
    '''))
    EOF
    cat > "$TMPDIR/s4c.py" <<'EOF'
    from ed import ed
    ed("scripts/run_records.py",
    ('''             "scope": a["scope"]}
                for a in attempts
    ''','''             "scope": a["scope"], "source": a["source"]}
                for a in attempts
    '''),
    ('''    landing's, never the hand gate's) as its `kind`, `seconds`, `waited`, `verdict` and `scope`
        (321); `scoped`,''','''    landing's, never the hand gate's) as its `kind`, `seconds`, `waited`, `verdict`, `scope`
        (321) and `source` (559); `scoped`,'''))
    ed("scripts/retro.py",
    ('''    machine class when the attempts span two or more (R10)."""
        out = {}
    ''','''    machine class when the attempts span two or more (R10). The round gates' `from_check` is how
        many attempts were taken from a `factory.py check` (559), whose time is the builder's own and
        in neither spread."""
        out = {}
    '''),
    ('''        out[kind] = {**_gate_figure([a for _, a in attempts]), "core_seconds": _spread(core)}
    ''','''        out[kind] = {**_gate_figure([a for _, a in attempts]), "core_seconds": _spread(core)}
            if kind == "round":
                out[kind]["from_check"] = sum(1 for _, (g, _) in attempts if g["source"] == "check")
    '''),
    ('''            per_core = f"; core-seconds {_spread_text(core, '')}" if core and core["n"] else ""
                lines.append(
                    f"- {said.capitalize()} gates, {side}: {_spread_text(g['seconds'])}{per_core}; "
                    f"slot wait {_spread_text(g['wait'])}."
                )
    ''','''            per_core = f"; core-seconds {_spread_text(core, '')}" if core and core["n"] else ""
                taken = g.get("from_check")
                more = f"; {taken} more taken from a check the builder ran" if taken else ""
                lines.append(
                    f"- {said.capitalize()} gates, {side}: {_spread_text(g['seconds'])}{per_core}; "
                    f"slot wait {_spread_text(g['wait'])}{more}."
                )
    '''))
    EOF
    uv run --group dev python "$TMPDIR/s4t.py"; uv run --group dev pytest -q tests/test_patch_round.py::test_a_patch_gate_runs_after_a_green_check tests/test_retro.py::test_a_gate_from_a_check_is_told_apart 2>&1 | grep -E "^E  |FAILED|passed|failed" | cut -c1-300; echo CODE; uv run --group dev python "$TMPDIR/s4c.py"; uv run --group dev ruff format . ; uv run --group dev ruff check .; uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_patch_round.py tests/test_retro.py -k "patch or pipeline or gate or round_check" 2>&1 | tail -15; grep -n "retro.*Speed\|core_seconds" docs/*.md scripts/retro.py | head -20
Exit: 0
Output:
                _retrospective(root, "2026-10-05", "# Direction\n")
                _factory(root, "002-reopen-drafts", {
                    "decision.md": READY, "build/round-1.gate.md": gate,
                    "build/land-1.gate.md": _gate_file(("PASS", 50.0, 5.0)),
                }, closed="2026-10-06")  # fmt: skip
                out = _retro(root)
                found.append(out["pipeline"]["gates"])
    >           texts.append(sdlc.retro._pipeline_speed_text(out["pipeline"], out["window"]))
                                                                              ^^^^^^^^^^^^^
    E           KeyError: 'window'

    tests/test_retro.py:5960: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_a_gate_from_a_check_is_told_apart - KeyError...
    1 failed, 32 passed in 38.27s
    docs/REFERENCE.md:2556:only in part), never folded into a class. Each gate kind gains `core_seconds`, its attempts'
    docs/REFERENCE.md:2714:`sdlc.py retro`'s `scorecard` is that table: `rows`, each with its `pillar` (Speed, Quality,
    scripts/retro.py:1526:    each change's record, `core_seconds` is each attempt's seconds times its change's cores,
    scripts/retro.py:1536:        out[kind] = {**_gate_figure([a for _, a in attempts]), "core_seconds": _spread(core)}
    scripts/retro.py:3052:            core = g.get("core_seconds")

### Call 28

Command:
    cat > "$TMPDIR/s5.py" <<'EOF'
    from ed import ed
    ed("tests/test_retro.py",('_pipeline_speed_text(out["pipeline"], out["window"])','_pipeline_speed_text(out["pipeline"], {})'))
    ed("scripts/retro.py",('more taken from a check the builder ran"','more taken from a check"'))
    ed("plugins/factory/agents/builder.md",
    ('''[commands] check`, the whole suite, or its `[commands] round_check`'''.replace("[commands] check`, the","[commands] check`, the"),'''[commands] check`, the whole suite, or its `[commands] round_check`'''),
    ('''already holds. Run it in the foreground with your shell tool's longest timeout; never a bare
    `[commands] check` or the test runner with no test named.
    ''','''already holds. Run it in the foreground with your shell tool's longest timeout; never a bare
    `[commands] check` or the test runner with no test named.

    A green `check` with no edit after it is taken as the round's gate: once you have reported, the
    script records it in `build/round-N.gate.md` (`From: check`) and the gate doesn't run again. Any
    edit after it voids it, `plan.md`, `notes.md` and `checks.md` included, as does staging a file, and
    the gate then runs as it would have; a red `check` counts for nothing. So when you want a full run,
    run it last, once everything but your report is written.
    '''),
    ('''`.sdlc/work/NNN-slug/build/round-N.gate.md`. That file is the gate's record; your own run of it is a
    check along the way. When it is red,''','''`.sdlc/work/NNN-slug/build/round-N.gate.md`. That file is the gate's record. A green run of the
    `check` command, with nothing edited since, is recorded there in the gate's place (`From: check`);
    any other run of yours is a check along the way. When it is red,'''))
    ed("plugins/factory/README.md",
    ('''  (`Changed:`). `factory.py check` always runs `check`, and so does the landing's tip gate, but
    ''','''  (`Changed:`). A green `factory.py check` stands for the round's gate when nothing has changed
      since: `factory.py snapshot`, run after every builder report, takes it as the attempt, vouched as
      any is, with a `From: check, <seconds>s, ended <UTC time>` line where a gate's `Seconds:` and
      `Waited:` stand, so its time, already the builder's, is counted once. It satisfies a
      `round_check` round too, as a full attempt. Any path that differs since voids it, but for the
      change's own `build/`, `runs/` and `decisions.md`, which the script and you write in between; so
      does a file staged since, a later red `check`, a gate run since, or a new `[commands] check` on
      the base branch, and the gate then runs as it would have. What `snapshot` prints says which
      (`gate`). No landing or patch round's gate is ever taken from one. The check ran in the session
      that called it, so a variable that session set reached the host's command; the `From:` line says
      where the pass came from. `factory.py check` always runs `check`, and so does the landing's tip gate, but
    '''),
    ('''  the machine's slots, and a `precheck` or `accept` refuses, these three recording nothing. An
    ''','''  the machine's slots, and a `precheck` or `accept` refuses, these three leaving no record. An
    '''),
    ('''  agent's own session (or, per command, the command that runs it) holds, its output and exit the command's. It records nothing, so it never
      stands in for the gate.
    ''','''  agent's own session (or, per command, the command that runs it) holds, its output and exit the
      command's. Once it ends, the script adds one row to the records ledger: its verdict by the gate's
      own rule, and the tree it ran on. A green one with nothing edited since is taken as the round's
      gate (`From: check`, above), so a run made last costs no second one.
    '''),
    ('''`build/land-<n>.build.md`), and an agent's full run of the check that records nothing (`check`),
    ''','''`build/land-<n>.build.md`), and an agent's full run of the check, one row in the records ledger,
    which `snapshot` may take as the round's attempt (`check`, `take_check()`),
    '''))
    ed("docs/REFERENCE.md",
    ('''`commands.round_check` (their `Scope: round` line); an attempt from before `Waited:` counts in
    `seconds` alone, and the hand gate's `build/gate.md` is in neither.''','''`commands.round_check` (their `Scope: round` line); an attempt from before `Waited:` counts in
    `seconds` alone, and the hand gate's `build/gate.md` is in neither. The round gates' `from_check`
    counts the attempts taken from a `factory.py check` (their `From: check` line, *Configuration*),
    which are in neither `seconds` nor `wait`: that run's time is the builder's own.'''),
    ('''is read from the base branch alone, and ship, the hand gate and `factory.py check` still run
    `check`. So does''','''is read from the base branch alone, and ship, the hand gate and `factory.py check` still run
    `check`. A green `factory.py check` with nothing edited since stands for the round's gate, whichever
    of the two it would run, its attempt marked `From: check`. So does'''))
    from pathlib import Path
    Path(".sdlc/work/559-builder-check-counts-as-round-gate/checks.md").write_text('''# Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The docs say a check can stand for the round's gate

    Only a revert of the words could fail it: the builder's prompt, the factory's README and the
    reference each name the attempt's `From: check` line, and neither the README nor `factory.py` still
    says a check records nothing.

    ```sh
    for f in plugins/factory/agents/builder.md plugins/factory/README.md docs/REFERENCE.md; do
      tr -s '[:space:]' ' ' < "$f" | grep -qF 'From: check' || { echo "$f: no From: check"; exit 1; }
    done
    for f in plugins/factory/README.md plugins/factory/scripts/factory.py; do
      if tr -s '[:space:]' ' ' < "$f" | grep -qE 'records nothing|recording nothing'; then
        echo "$f: still says a check records nothing"
        exit 1
      fi
    done
    ```
    ''',encoding="utf-8",newline="\n")
    EOF
    sed -i.bak '/^(.*commands\] round_check.*replace(/d' "$TMPDIR/s5.py"; uv run --group dev python "$TMPDIR/s5.py"; grep -n "^\*\*Three commands\|^## Configuration\|^## Metrics" docs/REFERENCE.md; grep -n "So does" -B3 -A4 docs/REFERENCE.md | sed -n 1,14p; sed -n 105,140p docs/CONTRIBUTING.md; sh -c "$(awk '/^```sh/{f=1;next}/^```/{f=0}f' .sdlc/work/559-builder-check-counts-as-round-gate/checks.md)"; echo "checks exit $?"; git grep -n "gate's record\|one proof\|records nothing\|recording nothing\|proves nothing" -- plugins docs AGENTS.md README.md scripts | head -30; grep -n "factory.py snapshot\|snapshot <NNN>" -A6 plugins/factory/skills/build/SKILL.md | head -40; uv run --group dev pytest -q tests/test_retro.py -k "told_apart or pipeline" 2>&1 | tail -4
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:197:from the same output, never running `land-check` again; it writes and approves nothing. An answer
    scripts/sdlc.py:5744:    """Whether the hand gate's record at `path` is one a script wrote, by the factory's ledger
    19:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py snapshot *)'
    20-  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py gate *)'
    21-  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py park *)'
    22-  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py write-spec *)'
    23-  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage *)'
    24-  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py precheck *)'
    25-  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold *)'
    --
    481:   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py snapshot <NNN> --round <N>
    482-   ```
    483-2. **Ask the script what's next**, after every step from here on: gather the decisions raised so
    484-   far into the ledger, then read the loop's state.
    485-
    486-   ```bash
    487-   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py decisions <NNN> && \
    ...........                                                              [100%]
    11 passed, 404 deselected in 19.08s
    [This command modified 2 files you've previously read: docs/REFERENCE.md, plugins/factory/agents/builder.md. Call Read before editing.]

### Call 29

Command:
    cat > "$TMPDIR/s6.py" <<'EOF'
    from ed import ed
    ed("docs/REFERENCE.md",('''of the two it would run, its attempt marked `From: check`. So does a factory landing's gate, but for a change alone on the base whose round gate
    passed on''','''of the two it would run, its attempt marked `From: check`. A factory landing's gate runs `check`
    too, but for a change alone on the base whose round gate passed on'''))
    ed("scripts/run_records.py",('''# for a record it wrote itself. A record is read as a verdict only while `vouched()`. Lines are
    ''','''# for a record it wrote itself. A record is read as a verdict only while `vouched()`. The factory
    # keeps three rows of its own there that vouch for nothing, which core never reads: a person's
    # write of `decisions.md` (`from`), what an intent `closes`, and what a `check` ran (`check`, 559),
    # which `factory.py snapshot` may take as a round's attempt, vouched then as any is. Lines are
    '''))
    EOF
    uv run --group dev python "$TMPDIR/s6.py"; sed -n 704,722p docs/REFERENCE.md; sed -n 28,36p plugins/factory/agents/reviewer-test.md; sed -n 84,92p plugins/factory/agents/reviewer-test.md; sed -n 28,36p plugins/factory/agents/reviewer-behaviour.md; grep -n "round-<N>.gate.md" plugins/factory/README.md docs/*.md plugins/factory/skills/build/*.md plugins/factory/prompts/*.md; git diff plugins/factory/scripts/factory.py
Exit: 0
Output:
         )
    -    # The first line is the latest verdict; the attempts before it stay as they were.
    -    earlier = path.read_text(encoding="utf-8").partition("\n")[2] if path.is_file() else ""
    -    earlier = earlier.rstrip("\n") + "\n" if earlier.strip() else ""
    -    path.parent.mkdir(parents=True, exist_ok=True)
         head = "BUILD" if build else "GATE"
    -    text = f"{head}: {verdict}\n{earlier}\n{section}"
    -    # Vouched before it is written: a stop between the two leaves a hash no file holds, never a
    -    # record the ledger doesn't.
    -    try:
    -        _vouch(root, folder, path, text)
    -    except OSError as e:
    -        why = f"couldn't vouch for {path.relative_to(folder).as_posix()}, so wrote nothing: {e}"
    +    attempt, why = _add_attempt(root, folder, path, head, verdict, lines, tail)
    +    if why:
             return emit({"change": folder.name, "refusals": [why]}, 1)
    -    path.write_text(text, encoding="utf-8", newline="\n")
         if not land and not patch:
             # An attempt that wasn't busy ends a build round's park (R5), never an agent's (475 R7).
             parking.drop_gate_park(folder)

### Call 30

Command:
    cat > "$TMPDIR/s7.py" <<'EOF'
    from ed import ed
    F="plugins/factory/scripts/factory.py"
    ed(F,
    ('''    if why := _check_stale(root, folder, n, base, row, gated):
            return {"taken": False, "why": why}
        unseen = f"Untracked: {row['untracked']}\\n" if row["untracked"] else ""
    ''','''    try:
            why = _check_stale(root, folder, n, base, row, gated)
        except OSError as e:
            why = f"the worktree couldn't be compared with the check's: {e}"
        if why:
            return {"taken": False, "why": why}
        unseen = f"Untracked: {row['untracked']}\\n" if row["untracked"] else ""
    '''),
    ('''    passed = done is not None and done.returncode == 0 and before is not None and after == before
        _record_check(root, folder, {
            "check": "PASS" if passed else "FAIL",
            "exit": "timeout" if done is None else str(done.returncode), "command": command,
            "tree": tree, "untracked": unseen, "seconds": seconds,
        })  # fmt: skip
        if done is None:
            return 1
        if catch:
    ''','''    if catch and done is not None:
    '''),
    ('''            print(f"{folder.name}: {parking.busy_line(busy)}", file=sys.stderr, flush=True)
        return done.returncode
    ''','''            print(f"{folder.name}: {parking.busy_line(busy)}", file=sys.stderr, flush=True)
        passed = done is not None and done.returncode == 0 and before is not None and after == before
        _record_check(root, folder, {
            "check": "PASS" if passed else "FAIL",
            "exit": "timeout" if done is None else str(done.returncode), "command": command,
            "tree": tree, "untracked": unseen, "seconds": seconds,
        })  # fmt: skip
        return 1 if done is None else done.returncode
    '''))
    ed("docs/REFERENCE.md",('''too, but for a change alone on the base whose round gate passed on the tree that lands, but for the register and its own folder (the base moved by the
    register alone, no conflict resolved while stacking, no `[commands] build` due, and no path
    outside the change folders untracked as the round ran, since a check reading `git ls-files`
    never saw it): that gate is
    reused and nothing runs,''','''too, but for a change alone on the base whose round gate passed on the tree that lands, but for
    the register and its own folder (the base moved by the register alone, no conflict resolved while
    stacking, no `[commands] build` due, and no path outside the change folders untracked as the round
    ran, since a check reading `git ls-files` never saw it): that gate is
    reused and nothing runs,'''))
    EOF
    uv run --group dev python "$TMPDIR/s7.py" && uv run --group dev ruff format . && uv run --group dev ruff check .
    cat > "$TMPDIR/prove.py" <<'EOF'
    """Break one thing, run its test, put the exact bytes back. Each must fail on an assertion."""
    import re, subprocess
    from pathlib import Path
    F="plugins/factory/scripts/factory.py"; R="scripts/run_records.py"; T="scripts/retro.py"
    G="tests/test_factory_gate.py::"
    cases=[
    ("R1",F,'        _append_ledger(root, json.dumps(row) + "\\n")\n    except OSError as e:\n        print(f"{folder.name}: this check','        pass\n    except OSError as e:\n        print(f"{folder.name}: this check',G+"test_a_check_records_what_it_ran_in_the_ledger"),
    ("R2 exit",F,'passed = done is not None and done.returncode == 0 and before','passed = done is not None and before',G+"test_only_a_pass_by_the_gates_rule_counts"),
    ("R2 edits",F,' and before is not None and after == before\n    _record',' and before is not None\n    _record',G+"test_only_a_pass_by_the_gates_rule_counts"),
    ("R3 stderr",F,"so it counts for nothing: {e}\"","so: {e}\"",G+"test_a_check_whose_row_cant_be_written_says_so_and_counts_for_nothing"),
    ("R3 code",F,"    return 1 if done is None else done.returncode","    return 0",G+"test_check_runs_the_base_branchs_command_and_exits_with_its_code"),
    ("R4 R13",F,"    if (gate := take_check(root, folder, n, base)) is not None:","    if (gate := None) is not None:",G+"test_a_green_check_is_taken_as_the_rounds_gate"),
    ("R5",F,"        f\"From: check, {row['seconds']}s, ended {row['at']}\\nTree","        f\"Seconds: {row['seconds']}\\nTree",G+"test_a_green_check_is_taken_as_the_rounds_gate"),
    ("R6 vouch",F,"        _vouch(root, folder, path, text)\n    except OSError as e:\n        rel","        pass\n    except OSError as e:\n        rel",G+"test_a_green_check_is_taken_as_the_rounds_gate"),
    ("R6 forged",F,"    if _unvouched_refusal(root, folder, path):\n        return f\"{path","    if False:\n        return f\"{path",G+"test_a_check_is_never_added_to_a_record_the_script_didnt_write"),
    ("R7 any",F,"    if moved:\n        more","    if False:\n        more",G+"test_an_edit_after_the_check_voids_it"),
    ("R7 folder",F,'written = (f"{own}build/", f"{own}runs/")','written = (own,)',G+"test_an_edit_after_the_check_voids_it"),
    ("R7 exempt",F,'written = (f"{own}build/", f"{own}runs/")','written = (f"{own}build/",)',G+"test_what_the_script_writes_since_leaves_it_good"),
    ("R7 decisions",F,' and p != f"{own}decisions.md"]',"]",G+"test_what_the_script_writes_since_leaves_it_good"),
    ("R8",F,'if unseen is None or unseen != row.get("untracked"):',"if unseen is None:",G+"test_a_file_staged_since_the_check_voids_it"),
    ("R9 newest",F,'            newest, gated = row, False','            newest, gated = newest or row, False',G+"test_only_the_newest_run_counts"),
    ("R9 gated",F,'    if gated:\n        return "a round','    if False:\n        return "a round',G+"test_only_the_newest_run_counts"),
    ("R9 once",F,'    if gated:\n        return "a round','    if False:\n        return "a round',G+"test_a_check_is_taken_once"),
    ("R10",F,'if row.get("command") != _base_check(root, base):','if False:',G+"test_a_check_of_another_command_is_not_taken"),
    ("R11",F,'if row.get("command") != _base_check(root, base):','if row.get("command") != _round_command(root, base, row["command"])[0]:',G+"test_a_whole_check_satisfies_a_round_check_round"),
    ("R12",F,"    if row is None:\n        return None\n    try:",'    if row is None and "From: check" in (folder / "build" / f"round-{n}.md").read_text():\n        row = {"check": "PASS", "command": _base_check(root, base), "tree": worktree_tree(root), "untracked": 0, "exit": 0, "python": "p", "seconds": 1, "at": "x"}\n    if row is None:\n        return None\n    try:',G+"test_a_report_that_claims_a_check_counts_for_nothing"),
    ("R14 review",F,'    if any((folder / "reviews" / f"round-{n}").glob("*.md")):','    if False:',G+"test_a_landing_gate_and_a_reviewed_round_take_no_check"),
    ("R14 newest",F,'    if n != build_round(folder):\n        return f','    if False:\n        return f',G+"test_a_landing_gate_and_a_reviewed_round_take_no_check"),
    ("R14 patch",F,'        if built is None:\n            return emit({"refusals": ["git couldn\'t read the patch round\'s diff"]}, 1)\n','        if newest_check(root, folder)[0]:\n            return emit({"verdict": "PASS"}, 0)\n',"tests/test_patch_round.py::test_a_patch_gate_runs_after_a_green_check"),
    ("R15",F,"\\nWorktree: {row['tree']}\\n{unseen}","\\n{unseen}","tests/test_train.py::test_a_train_of_one_reuses_a_round_gate_taken_from_a_check"),
    ("R16",R,'        elif attempts and (m := FROM_CHECK_RE.match(line)):','        elif False and (m := FROM_CHECK_RE.match(line)):',"tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike"),
    ("R17 count",T,'if g["source"] == "check")','if False)',"tests/test_retro.py::test_a_gate_from_a_check_is_told_apart"),
    ("R17 idle",R,'        elif attempts and (m := FROM_CHECK_RE.match(line)):\n            attempts[-1]["source"] = m.group(1)','        elif attempts and (m := FROM_CHECK_RE.match(line)):\n            attempts[-1]["source"] = m.group(1)\n            attempts[-1]["seconds"] = 570.0',"tests/test_modules.py::test_a_gate_from_a_check_adds_no_idle_time"),
    ]
    for name,path,old,new,test in cases:
        p=Path(path); was=p.read_bytes(); s=was.decode()
        if s.count(old)!=1: print(name,"NO SINGLE MATCH",s.count(old)); continue
        try:
            p.write_bytes(s.replace(old,new).encode())
            out=subprocess.run(["uv","run","--group","dev","pytest","-q",test],capture_output=True,text=True).stdout
        finally: p.write_bytes(was)
        errs=[l for l in out.splitlines() if l.startswith("E  ")][:1]
        print(f"{name:12} {out.strip().splitlines()[-1]} | {errs[0][:120] if errs else 'STILL PASSES'}",flush=True)
    EOF
    git diff | shasum; uv run --group dev python "$TMPDIR/prove.py"; git diff | shasum
Exit: 0
Output:
    R7 any       6 failed in 2.15s | E       AssertionError: {'taken': True, 'attempt': 1, 'to': '.sdlc/work/008-reopen-drafts/build/round-1.gate.md'}
    R7 folder    3 failed, 3 passed in 2.19s | E       AssertionError: {'taken': True, 'attempt': 1, 'to': '.sdlc/work/008-reopen-drafts/build/round-1.gate.md'}
    R7 exempt    1 failed in 0.51s | E       assert False is True
    R7 decisions 1 failed in 0.53s | E       assert False is True
    R8           1 failed in 0.60s | E       AssertionError: {'taken': True, 'attempt': 1, 'to': '.sdlc/work/008-reopen-drafts/build/round-1.gate.md'}
    R9 newest    1 failed, 2 passed in 1.35s | E       assert True is False
    R9 gated     2 failed, 1 passed in 1.54s | E       assert True is False
    R9 once      1 failed in 0.62s | E       assert True is False
    R10          1 failed in 0.56s | E       AssertionError: {'taken': True, 'attempt': 1, 'to': '.sdlc/work/008-reopen-drafts/build/round-1.gate.md'}
    R11          1 failed in 0.48s | E       assert False is True
    R12          1 failed in 0.42s | E       AssertionError: R13: no check row, no key
    R14 review   1 failed in 0.90s | E       KeyError: 'why'
    R14 newest   1 failed in 0.72s | E       KeyError: 'why'
    R14 patch    1 failed in 0.57s | E       AssertionError: assert ['ran'] == ['ran', 'ran']
    R15          1 failed in 3.02s | E       AssertionError: ['commit', 'stack', 'gate', 'review', 'close', 'done']
    R16          1 failed, 5 passed in 0.28s | E       AssertionError: assert [{'verdict': ...eck.sh', ...}] == [{'verdict': ...eck.sh', ...}]
    R17 count    1 failed in 2.91s | E           AssertionError: window
    R17 idle     1 failed in 0.12s | E           AssertionError: # Gate
    e703497c1c4809939d1ff07c52a66e69c26689b6  -
    [This command modified 2 files you've previously read: docs/REFERENCE.md, plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 31

Command:
    cat > "$TMPDIR/s8.py" <<'EOF'
    from ed import ed
    ed("tests/test_factory_gate.py",
    ('''    green, failed = rows = _check_rows(root)
    ''','''    rows = _check_rows(root)
        assert len(rows) == 2, rows
        green, failed = rows
    '''),
    ('''    [line] = [x for x in said.err.splitlines() if "counts for nothing" in x]
        assert line.startswith(f"{NAME}: "), line
    ''','''    lines = [x for x in said.err.splitlines() if "counts for nothing" in x]
        assert len(lines) == 1 and lines[0].startswith(f"{NAME}: "), said.err
    '''),
    ('''    assert out["gate"] == {"taken": True, "attempt": 1, "to": record.relative_to(root).as_posix()}
    ''','''    taken = {"taken": True, "attempt": 1, "to": record.relative_to(root).as_posix()}
        assert out.get("gate") == taken, out
    '''),
    ('''    assert "newest" in _snapped(root, capfd, 1)["gate"]["why"]
    ''','''    assert "newest" in _snapped(root, capfd, 1)["gate"].get("why", "")
    '''),
    ('''    assert "review" in _snapped(root, capfd, 2)["gate"]["why"]
    ''','''    assert "review" in _snapped(root, capfd, 2)["gate"].get("why", "")
    '''))
    EOF
    uv run --group dev python "$TMPDIR/s8.py"; uv run --group dev ruff format . ; uv run --group dev ruff check .; sed -i.bak 's/^for name,path,old,new,test in cases:/for name,path,old,new,test in [c for c in cases if c[0] in ("R1","R3 stderr","R4 R13","R14 review","R14 newest")]:/' "$TMPDIR/prove.py"; git diff | shasum; uv run --group dev python "$TMPDIR/prove.py"; git diff | shasum; git status --short; echo; uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" --dist worksteal tests/test_factory_gate.py tests/test_modules.py tests/test_patch_round.py tests/test_retro.py tests/test_train.py tests/test_autopilot.py 2>&1 | tail -15
Exit: 0
Output:
    ee42bd68882827899c3c993a214d6b83ba6de889  -
    R1           1 failed in 0.83s | E       AssertionError: []
    R3 stderr    1 failed in 0.40s | E       AssertionError: 008-reopen-drafts: this check couldn't be recorded, so: [Errno 21] Is a directory: '/private/var
    R4 R13       1 failed in 0.60s | E       AssertionError: {'change': '008-reopen-drafts', 'snapshot': '.sdlc/work/008-reopen-drafts/build/round-1.files',
    R14 review   1 failed in 0.87s | E       AssertionError: assert 'review' in ''
    R14 newest   1 failed in 0.73s | E       AssertionError: assert 'newest' in ''
    ee42bd68882827899c3c993a214d6b83ba6de889  -
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/scripts/factory.py
     M scripts/retro.py
     M scripts/run_records.py
     M tests/test_factory_gate.py
     M tests/test_modules.py
     M tests/test_patch_round.py
     M tests/test_retro.py
     M tests/test_train.py
    ?? .sdlc/work/559-builder-check-counts-as-round-gate/
    Command did not complete within its 900s timeout and was moved to the background (ID: bitopeaxu). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-559-builder-check-counts-as-roun

### Call 32

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" --dist worksteal tests/test_factory_loop.py tests/test_factory_depth.py tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_factory_edits.py tests/test_hand_gate.py tests/test_records_ledger.py tests/test_machine.py tests/test_board.py tests/test_metrics.py tests/test_skills.py tests/test_windows.py tests/test_defaults.py tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -15; uv run --quiet --script scripts/sdlc.py drift 2>&1 | head -c 600
Exit: 0
Output:
      "base": "manifest",
      "version": {
        "manifest": "2.2.0",
        "plugin": "2.2.0"
      },
      "breaking": [],
      "refresh": [],
      "report": [],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/559-builder-check-counts-as-round-gate/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/559-builder-check-counts-as-round-gate/guide/review.md"
        },
        "product": {

### Call 33

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py tests/test_patch_round.py::test_a_patch_gate_runs_after_a_green_check tests/test_train.py::test_a_train_of_one_reuses_a_round_gate_taken_from_a_check tests/test_retro.py::test_a_gate_from_a_check_is_told_apart tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 21%]
    ........................................................................ [ 42%]
    ........................................................................ [ 63%]
    ........................................................................ [ 84%]
    ......................................................                   [100%]
    342 passed in 81.60s (0:01:21)

### Call 34

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    463 files already formatted

### Call 35

Command:
    uv run --quiet --script scripts/sdlc.py accept 559
Exit: 0
Output:
      "checks": [
        {
          "name": "The docs say a check can stand for the round's gate",
          "command": "for f in plugins/factory/agents/builder.md plugins/factory/README.md docs/REFERENCE.md; do\n  tr -s '[:space:]' ' ' < \"$f\" | grep -qF 'From: check' || { echo \"$f: no From: check\"; exit 1; }\ndone\nfor f in plugins/fact
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "ccb47a13123e05c956b475f5c84ea46d585cb91f",
      "problems": [],
      "warnings": []
    }

### Call 36

Command:
    ! git grep -nE "records nothing|recording nothing" -- plugins/factory/README.md plugins/factory/scripts/factory.py plugins/factory/agents
Exit: 0
Output:
    (Bash completed with no output)

### Call 37

Command:
    git grep -n "factory.py check" -- docs README.md AGENTS.md plugins/factory && git status --short && git log --oneline -1
Exit: 0
Output:
    plugins/factory/MACHINE.md:21:`factory.py check`, a `precheck` and an `accept` weigh a large share of the pool. An agent weighs
    plugins/factory/README.md:366:  (`Changed:`). A green `factory.py check` stands for the round's gate when nothing has changed
    plugins/factory/README.md:376:  where the pass came from. `factory.py check` always runs `check`, and so does the landing's tip gate, but
    plugins/factory/README.md:635:  wants goes through `factory.py check NNN`, which its prompt names: the base branch's `[commands]
    plugins/factory/agents/reviewer-docs.md:33:run the gate yourself, the whole suite, `factory.py check`, or anything that writes; a command
    plugins/factory/scripts/factory.py:33:    uv run --script factory.py check 008
    plugins/factory/scripts/factory.py:6636:# The weight an agent session holds (355 R7), in its environment alone: a `factory.py check` it
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/scripts/factory.py
     M scripts/retro.py
     M scripts/run_records.py
     M tests/test_factory_gate.py
     M tests/test_modules.py
     M tests/test_patch_round.py
     M tests/test_retro.py
     M tests/test_train.py
    ?? .sdlc/work/559-builder-check-counts-as-round-gate/
    ccb47a13 File 2026-12-24-27, 2026-12-24-28, 2026-12-24-29, 2026-12-24-30

## Run 2

Session: fe803416-7c07-42bf-9cd9-ae9df4f50995
Task: fix

### Call 1

Command:
    cat > "$TMPDIR/move.py" <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); s=p.read_text(encoding="utf-8")
    a=s.index("def _record_check("); b=s.index('@command(\n    "check",\n')
    assert a<b
    fn=s[a:b]; s=s[:a]+s[b:]
    at="@memo_call\ndef cmd_check("
    assert s.count(at)==1 and fn.count("\ndef ")==0
    p.write_text(s.replace(at,fn+at),encoding="utf-8",newline="\n")
    EOF
    uv run --group dev python "$TMPDIR/move.py" && uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 75
Output:
    559-builder-check-counts-as-round-gate: the machine's slots stayed short for 303.5s, so the command didn't run

### Call 2

Command:
    uv run --group dev pytest -q tests/test_registry.py tests/test_factory_gate.py tests/test_modules.py
Exit: 75
Output:
    559-builder-check-counts-as-round-gate: the machine's slots stayed short for 303.2s, so the command didn't run

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py accept 559
Exit: 75
Output:
    559-builder-check-counts-as-round-gate: memory held outside the factory stayed short for 303.1s, so the command didn't run

### Call 4

Command:
    grep -n "^def cmd_check\|^def _record_check\|^def cli_check" plugins/factory/scripts/factory.py
Exit: 75
Output:
    559-builder-check-counts-as-round-gate: memory held outside the factory stayed short for 302.1s, so the command didn't run

### Call 5

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev pytest -q tests/test_registry.py tests/test_factory_gate.py tests/test_modules.py && uv run --quiet --script scripts/sdlc.py accept 559
Exit: 75
Output:
    559-builder-check-counts-as-round-gate: memory held outside the factory stayed short for 302.2s, so the command didn't run

### Call 6

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev pytest -q tests/test_registry.py tests/test_factory_gate.py tests/test_modules.py && uv run --quiet --script scripts/sdlc.py accept 559
Exit: 75
Output:
    559-builder-check-counts-as-round-gate: memory held outside the factory stayed short for 301.9s, so the command didn't run

### Call 7

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev pytest -q tests/test_registry.py tests/test_factory_gate.py tests/test_modules.py && uv run --quiet --script scripts/sdlc.py accept 559
Exit: 75
Output:
    559-builder-check-counts-as-round-gate: memory held outside the factory stayed short for 301.8s, so the command didn't run

### Call 8

Command:
    uv run --group dev pytest -q tests/test_registry.py tests/test_factory_gate.py tests/test_modules.py
Exit: 75
Output:
    559-builder-check-counts-as-round-gate: memory held outside the factory stayed short for 302.9s, so the command didn't run

### Call 9

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 75
Output:
    559-builder-check-counts-as-round-gate: memory held outside the factory stayed short for 300.8s, so the command didn't run

### Call 10

Command:
    uv run --group dev pytest -q tests/test_registry.py tests/test_factory_gate.py tests/test_modules.py
Exit: 75
Output:
    559-builder-check-counts-as-round-gate: memory held outside the factory stayed short for 304.6s, so the command didn't run

### Call 11

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    469 files already formatted

### Call 12

Command:
    uv run --group dev pytest -q tests/test_registry.py tests/test_factory_gate.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 20%]
    ........................................................................ [ 40%]
    ........................................................................ [ 60%]
    ........................................................................ [ 80%]
    ....................................................................     [100%]
    356 passed in 85.84s (0:01:25)

### Call 13

Command:
    uv run --quiet --script scripts/sdlc.py accept 559
Exit: 0
Output:
      "checks": [
        {
          "name": "The docs say a check can stand for the round's gate",
          "command": "for f in plugins/factory/agents/builder.md plugins/factory/README.md docs/REFERENCE.md; do\n  tr -s '[:space:]' ' ' < \"$f\" | grep -qF 'From: check' || { echo \"$f: no From: check\"; exit 1; }\ndone\nfor f in plugins/fact
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "ccb47a13123e05c956b475f5c84ea46d585cb91f",
      "problems": [],
      "warnings": []
    }

