# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bd36c781-4a5d-4e88-9088-f32767d29415
Task: build

### Call 1

Command:
    ls .sdlc/work/280-evidence-cleanup && cat .sdlc/work/280-evidence-cleanup/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - In `plugins/factory/scripts/factory.py`, remove the fallback path and its helpers, and make
      `evidence_problems()` name a missing or unwritable record.
    - Record a failed record write in `runs/` where `agent` writes it.
    - Narrow the redaction pattern to value-shaped secrets and known secret key names.
    - Tests in `tests/test_evidence_record.py`.

    ## Constraints

    - No run in flight may depend on the fallback: every open change was built after 244.
    - 263's citation reading stays as it is.

    ## Open questions

    - Is any open change's record from before 244? (The builder checks the worktrees before
      removing the fallback.)
    ?? .sdlc/work/280-evidence-cleanup/
    dca251e Close 276-stop-on-agent-ledger-edit
    78227d5 A factory run stops when an agent edits decisions.md or spec.md
    191b1c4 Close 274-decision-records-version

### Call 2

Command:
    F=plugins/factory/scripts/factory.py; wc -l $F; grep -n "read_evidence\|is_read\|evidence_problems\|session_calls\|evidence.md\|redact\|REDACT\|_SECRET\|def write_evidence\|evidence_record\|EVIDENCE" $F | head -80; grep -rln "read_evidence\|is_read\b\|is_read(" --include=*.py --include=*.md . | grep -v "^./.claude"
Exit: 0
Output:
    2613:    (`evidence_record()`, `vouched()`), each command its `## Evidence` cites is checked against
    2621:    negated (`_expected_run()`, 255). With no record it can trust, `read_evidence()`'s rules apply
    2625:    record = evidence_record(folder, reply)
    2627:        return read_evidence(text, where)
    2628:    calls = read_evidence_record(record.read_text(encoding="utf-8"))
    2631:        return [f"{where} has no `{EVIDENCE}` section: each command your claims rest on, as "
    2672:        problems.append(f"{where}'s `{EVIDENCE}` cites no command (`$ <command>`)")
    2676:def write_evidence_record(
    2680:    and `_placeholders()`, each credential redacted (`redacted_calls()`), vouched for before it is
    2684:    path = evidence_record(folder, target)
    2692:        before = f"# Evidence: {name}\n\n{EVIDENCE_NOTE}\n\n"
    2694:    told = evidence_run_text(k, session, task, redacted_calls(calls))
    4373:    "build/*.evidence.md",
    6368:def session_calls(stdout: str) -> list[dict] | None:
    6413:    """Fill `call`'s exit, why and output from its `tool_result` block, as `session_calls()`
    6452:    it ran (`session_calls()`, None with no stream). A session fails on a non-zero exit, no
    6466:    calls = session_calls(done.stdout or "")
    6492:    return EVIDENCE in [line.strip() for line in lines]
    7130:    figures in `runs/costs.jsonl`, and, for a reply that owes evidence (`EVIDENCE_ROLES`), its
    (eval):1: no matches found: --include=*.py

### Call 3

Command:
    F=plugins/factory/scripts/factory.py; sed -n 340,375p $F; echo ----; sed -n 2120,2300p $F; echo ----; sed -n 2600,2720p $F
Exit: 0
Output:
    NO_DECISION = (
        "decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the "
        "only answer it gives)"
    )


    def read_decision(folder: Path, exhausted: bool = False) -> tuple[str | None, str | None]:
        """The approver's decision, or what's wrong with it. After a run whose rounds ran out with
        changes still kept, or that stopped early (`early_stop()`), only an ESCALATE that asks the
        person to reconsider the approach will do."""
        path = folder / "decision.md"
        if not path.is_file():
            return None, None
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        found = opening(lines, DECISION_RE)
        if not found:
            return None, NO_DECISION

### Call 4

Command:
    grep -rn "read_evidence\b\|read_evidence(\|is_read\|_simple_read\|\bREADS\b\|EXIT_RE\b\|_record_evidence\|\"problem\"\]\|\[.problem.\]" --include='*.py' --include='*.md' plugins scripts tests docs AGENTS.md README.md | grep -v "read_evidence_record" | grep -v "^plugins/factory/scripts/factory.py:21[3-9][0-9]\|factory.py:22[0-1]"
Exit: 0
Output:
    tests/test_config_resolution.py:204:def test_a_review_in_work_is_read_in_the_checkout_it_runs_in(tmp_path: Path, capsys):
    tests/test_factory_gate.py:164:    assert factory.is_read("ls <tmp>/pytest-of-<user>/x")
    tests/test_factory_gate.py:345:    assert code == 1 and "notes.md:1" in out["problem"], out
    tests/test_factory_gate.py:346:    assert "factory.py defuse 008" in out["problem"] and "046" not in out["problem"]
    tests/test_factory_gate.py:1058:def test_pressure_is_read_from_each_platforms_text(system, text, pressure) -> None:
    tests/test_modules.py:939:    """244 R11: core's `EVIDENCE_EXIT_RE` and the factory's `EXIT_RE` are one pattern, the code
    tests/test_modules.py:942:    assert _pattern(FACTORY_PY, "EXIT_RE") == want
    tests/test_modules.py:943:    assert _pattern(SDLC_PY, "EVIDENCE_EXIT_RE") == want
    tests/test_evidence_headings.py:42:    assert factory.read_evidence(REPORT, "r") == []
    tests/test_evidence_headings.py:48:    assert factory.read_evidence(text, "r") == ["r: `./check.sh` has no `exit:` line"]
    tests/test_evidence_headings.py:54:    assert factory.read_evidence(text, "r") == []
    tests/test_evidence_headings.py:63:    assert factory.read_evidence(text, "r") == ["r: `./later.sh` has no `exit:` line"]
    tests/test_evidence_headings.py:69:    assert factory.read_evidence(text, "r") == ["r: `cmp a b` has no `exit:` line"]
    tests/test_evidence_headings.py:78:    assert factory.read_evidence(text, "r") == ["r: `./check.sh` has no `exit:` line"]
    tests/test_evidence_headings.py:86:    assert factory.read_evidence(text, "r") == []
    tests/test_land.py:347:    assert "staging db held by 219-other until unknown" in out["problem"], out
    tests/test_land.py:1325:def test_the_nits_taken_in_line_is_read_in_its_forms(tmp_path) -> None:
    tests/test_land.py:2640:    assert factory.read_evidence(NO_EXIT, "r") == ["r: `uv run pytest -q` has no `exit:` line"]
    AGENTS.md:373:never the reply's own `exit:` lines; with no record it can trust, `read_evidence()`'s old rules
    AGENTS.md:374:apply (`is_read()`); a reply whose evidence fails, holding verdict or decision lines that disagree,

### Call 5

Command:
    F=plugins/factory/scripts/factory.py; grep -n "evidence_problems\|evidence_record(\|session_edits\|runs/mended\|\"runs\" /\|/ \"runs\"" $F | head -40; sed -n 7255,7330p $F
Exit: 0
Output:
    @command(
        "agent",
        "run one agent session for a step, and file its reply",
        arg("id", nargs="?", help="the change; none for autopilot's wave and intent"),
        arg("--task", choices=[*TASKS, *AUTOPILOT_TASKS], required=True),
        arg("--seed", help="the seed an intent is drafted for, for --task intent"),
        arg("--role", choices=[*REVIEWERS, "builder", "approver", "arbiter", "resolver"]),
        arg("--decision", help="the decided ledger id, for --task decided"),
        arg("--revise", help="the person's revision in decisions.md (R1), for spec"),
        arg("--recheck", action="store_true", help="send a spec draft back once"),
    )
    def cli_agent(root: Path, args) -> int:
        if args.task in AUTOPILOT_TASKS:
            if args.id:
                raise UsageError(f"--task {args.task} is autopilot's, about no change: drop the id")
            return cmd_autopilot_agent(root, args.task, args.seed)
        if not args.id:
            raise UsageError(f"--task {args.task} needs the change's id")
        if ENTRY_ID_RE.match(args.id):

### Call 6

Command:
    grep -rn "evidence_problems\|evidence_record\b\|\.evidence\.md\|vouched(" plugins/factory/scripts/*.py | grep -v "^plugins/factory/scripts/factory.py:2[0-9][0-9][0-9]:" | head -30
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4651:    read, or that the script didn't write (`vouched()`), is never green."""
    plugins/factory/scripts/factory.py:4672:        and vouched(root, folder, path)
    plugins/factory/scripts/factory.py:5325:    park["vouched"] = vouched(root, folder, path)
    plugins/factory/scripts/factory.py:5400:    if path.is_file() and vouched(root, folder, path):
    plugins/factory/scripts/factory.py:7131:    evidence record (`write_evidence_record()`), with the records ledger's line. A failed session
    plugins/factory/scripts/factory.py:7291:    if role in EVIDENCE_ROLES and evidence_record(folder, target) is not None:
    plugins/factory/scripts/run_state.py:208:        mendable["builder"] = factory.evidence_problems(root, folder, report, "builder")
    plugins/factory/scripts/run_state.py:213:                found = factory.evidence_problems(root, folder, reply, role)
    plugins/factory/scripts/run_state.py:378:    if park is None or not factory.vouched(root, folder, path):
    plugins/factory/scripts/landing.py:147:    (`factory.vouched()`), as paths from the folder, sorted: what `land` refuses (199)."""
    plugins/factory/scripts/landing.py:150:        p.relative_to(folder).as_posix() for p in found if not factory.vouched(root, folder, p)
    plugins/factory/scripts/landing.py:1995:    `evidence_problems()`; empty when the builder says, with its evidence, that the fix was already
    plugins/factory/scripts/landing.py:2007:    if problems := factory.evidence_problems(root, folder, path, "builder"):
    plugins/factory/scripts/landing.py:2589:    each file the script didn't write (`factory.vouched()`), as `<change>/<record>`, copied from
    plugins/factory/scripts/landing.py:2598:        if path.is_file() and not factory.vouched(tree, folder, path):
    plugins/factory/scripts/landing.py:2619:    didn't write (`factory.vouched()`), as `<change>/<record>`, copied from never."""
    plugins/factory/scripts/landing.py:2626:        if path.is_file() and not factory.vouched(tree, folder, path):
    plugins/factory/scripts/landing.py:3308:    record = factory.evidence_record(folder, folder / report).relative_to(folder)
    plugins/factory/scripts/landing.py:3432:            found = factory.evidence_problems(root, folder, file, role)
    plugins/factory/scripts/landing.py:3449:        if record.is_file() and not factory.vouched(root, folder, record):

### Call 7

Command:
    sed -n 190,225p plugins/factory/scripts/run_state.py; echo ----; sed -n 1990,2015p plugins/factory/scripts/landing.py; echo ----; sed -n 3295,3320p plugins/factory/scripts/landing.py; echo -----; sed -n 3415,3460p plugins/factory/scripts/landing.py
Exit: 0
Output:
            mendable["arbiter"] = wrong
        # Each role is mended once a landing round: one already mended is a stop like any other.
        for role in land_mended(folder, n) & set(mendable):
            del mendable[role]
        every = {p for found in mendable.values() for p in found}
        # A gate or accept record the script didn't write is never read as a verdict (199): a stop,
        # never mended, whatever the round has settled.
        for record in (factory.land_gate_path(folder, n), factory.accept_path(folder)):
            if record.is_file() and not factory.vouched(root, folder, record):
                problems.append(
                    f"{record.relative_to(folder).as_posix()} isn't a record the script wrote: ship "
                    "it by hand"
                )
        # An agent's edit of the person's ledger or the spec, in a build or a landing session (276).
        problems += factory.edit_problems(root, folder)
        # The rebased change is gated by the script before any reviewer reads it, as each build was.
        # Red is a stop, never a fix: the landing has no builder round, so the person ships it.
        gate = _land_gate_state(root, folder, n, settled)
        if gate and gate["current"] == "FAIL":
            problems.append(

### Call 8

Command:
    sed -n 4355,4445p plugins/factory/scripts/factory.py; grep -n "^MENDED\|^RESOLVE_RECORDS\|EDITED =" plugins/factory/scripts/factory.py
Exit: 0
Output:
            want = json.loads(_ledger_line(folder.name, path.relative_to(folder).as_posix(),
                                           path.read_text(encoding="utf-8")))  # fmt: skip
            lines = (where / RECORDS_LEDGER).read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError, ValueError):
            return False
        for line in lines:
            try:
                if json.loads(line) == want:
                    return True
            except ValueError:
                continue
        return False


    # The roles whose agents can edit the change's worktree, its folder included: those `agent` watches.
    EDITS_ROLES = ("builder", "resolver")
    # The record of an agent's edit to a file that is the person's or the script's alone (276).
    4446:EDITED = Path("runs") / "edited.md"
    6000:MENDED = Path("runs") / "mended"
    8096:RESOLVE_RECORDS = (

### Call 9

Command:
    git worktree list | head -40; for w in $(git worktree list --porcelain | awk '/^worktree/{print $2}'); do for d in $w/.sdlc/work/[0-9]*/; do [ -d "$d/build" -o -d "$d/reviews" ] || continue; for r in $d/build/round-*.md $d/build/land-*.md; do case $r in *.gate.md|*.evidence.md|*.answered.md|*.restart.md|*.build.md|*accept.md|*'*'*) continue;; esac; [ -f "${r%.md}.evidence.md" ] || echo "NO RECORD: $r"; done; done; done 2>/dev/null | sort -u
Exit: 0
Output:
    <path-to-clone>                                                         dca251e [main]
    <path-to-clone>/.claude/worktrees/264-mend-spent-way-on                 3a0763a [264-mend-spent-way-on]
    <path-to-clone>/.claude/worktrees/265-autopilot-hands-back-held         69797a0 [265-autopilot-hands-back-held]
    <path-to-clone>/.claude/worktrees/269-landing-ship-args-agree           3a0763a [269-landing-ship-args-agree]
    <path-to-clone>/.claude/worktrees/270-register-moves-no-regate          6d1ba9f [270-register-moves-no-regate]
    <path-to-clone>/.claude/worktrees/272-handback-step-verdicts-names      df83cb5 [272-handback-step-verdicts-names]
    <path-to-clone>/.claude/worktrees/273-direction-reaches-running-build   9de354e [273-direction-reaches-running-build]
    <path-to-clone>/.claude/worktrees/275-landing-question-sets-impact      3a0763a [275-landing-question-sets-impact]
    <path-to-clone>/.claude/worktrees/277-landing-rerun-keeps-changed-since a0c20c6 [277-landing-rerun-keeps-changed-since]
    <path-to-clone>/.claude/worktrees/278-behaviour-cites-what-ran          3a0763a [278-behaviour-cites-what-ran]
    <path-to-clone>/.claude/worktrees/279-train-resolver-fixes              3a0763a [279-train-resolver-fixes]
    <path-to-clone>/.claude/worktrees/280-evidence-cleanup                  dca251e [280-evidence-cleanup]
    <path-to-clone>/.claude/worktrees/281-land-first-wording                dca251e [281-land-first-wording]
    <path-to-clone>/.claude/worktrees/282-spec-writer-unwrapped-draft       3a0763a [282-spec-writer-unwrapped-draft]
    <path-to-clone>/.claude/worktrees/283-board-stop-lines-fold             dca251e [283-board-stop-lines-fold]

### Call 10

Command:
    cd <path-to-clone>/.claude/worktrees && ls */.sdlc/work/*/build/ 2>/dev/null; ls -d */.sdlc/work/*/reviews/*/ 2>/dev/null
Exit: 0
Output:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

    282-spec-writer-unwrapped-draft/.sdlc/work/282-spec-writer-unwrapped-draft/build/:
    round-1.evidence.md
    round-1.files
    round-1.md
    265-autopilot-hands-back-held/.sdlc/work/265-autopilot-hands-back-held/reviews/round-1/
    272-handback-step-verdicts-names/.sdlc/work/272-handback-step-verdicts-names/reviews/land-1/
    272-handback-step-verdicts-names/.sdlc/work/272-handback-step-verdicts-names/reviews/round-1/
    273-direction-reaches-running-build/.sdlc/work/272-handback-step-verdicts-names/reviews/round-1/
    273-direction-reaches-running-build/.sdlc/work/273-direction-reaches-running-build/reviews/land-1/
    273-direction-reaches-running-build/.sdlc/work/273-direction-reaches-running-build/reviews/round-1/
    277-landing-rerun-keeps-changed-since/.sdlc/work/272-handback-step-verdicts-names/reviews/round-1/
    277-landing-rerun-keeps-changed-since/.sdlc/work/273-direction-reaches-running-build/reviews/round-1/
    277-landing-rerun-keeps-changed-since/.sdlc/work/277-landing-rerun-keeps-changed-since/reviews/land-1/
    277-landing-rerun-keeps-changed-since/.sdlc/work/277-landing-rerun-keeps-changed-since/reviews/round-1/
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/280-evidence-cleanup

### Call 11

Command:
    cd <path-to-clone>/.claude/worktrees && ls 272-handback-step-verdicts-names/.sdlc/work/272-handback-step-verdicts-names/reviews/land-1/ 273-direction-reaches-running-build/.sdlc/work/273-direction-reaches-running-build/reviews/land-1/ 277-landing-rerun-keeps-changed-since/.sdlc/work/277-landing-rerun-keeps-changed-since/reviews/land-1/; grep -n "RUNS_THE_CHANGE =" 280-evidence-cleanup/plugins/factory/scripts/factory.py
Exit: 0
Output:
    272-handback-step-verdicts-names/.sdlc/work/272-handback-step-verdicts-names/reviews/land-1/:

    273-direction-reaches-running-build/.sdlc/work/273-direction-reaches-running-build/reviews/land-1/:

    277-landing-rerun-keeps-changed-since/.sdlc/work/277-landing-rerun-keeps-changed-since/reviews/land-1/:
    394:RUNS_THE_CHANGE = ("behaviour",)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/280-evidence-cleanup

### Call 12

Command:
    sed -n 1,120p tests/test_evidence_record.py; echo ------; sed -n 290,620p tests/test_evidence_record.py
Exit: 0
Output:
    AGENTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "agents"


    @pytest.mark.portable
    def test_the_evidence_prompts_ask_for_citations() -> None:
        """R12: the builder, the resolver and the behaviour check cite each command as they ran it,
        with no `exit:` line and no copied output, told the script reads both from the session and
        to run a cited command unpiped; none asks for an echoed exit. The builder and the resolver
        run each cited command as its own call, or join them with `&&`, never `;` (259)."""
        for name in ("builder.md", "resolver.md", "reviewer-behaviour.md"):
            text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
            assert 'echo "exit: $?"' not in text and "exit: <n>" not in text, name
            assert "\nexit: 0" not in (AGENTS / name).read_text(encoding="utf-8"), name
            for said in ("exactly as you ran it", "no `exit:` line and no copied output",
                         "from your session itself", "unpiped",
                         "every line of it", "put the script in a file"):  # 263  # fmt: skip
                assert said in text, (name, said)
            if name != "reviewer-behaviour.md":
                assert "whose success is a non-zero exit" in text, name  # 255
                assert '`! git grep -n "<old name>" -- docs`' in text, name

### Call 13

Command:
    sed -n 200,290p tests/test_evidence_record.py; grep -n "evidence_problems\|read_evidence\|is_read" tests/test_land.py tests/test_factory_gate.py | head; sed -n 2625,2650p tests/test_land.py
Exit: 0
Output:
    # read showing its output now passes, so 109's tests still test a real missing exit.
    NO_EXIT = "VERDICT: PASS\n\nIt reopens.\n\n## Evidence\n\n$ uv run pytest -q\n3 passed\n"
    PASSED = "VERDICT: PASS\n\nIt reopens.\n\n## Evidence\n\n$ head -5 intent.md\n---\nexit: 0\n"


    @pytest.mark.portable
    def test_no_exit_is_not_a_read() -> None:
        """123 R7: `NO_EXIT` keeps 109's landing tests on a real missing exit; were it a read again,
        they would pass for the wrong reason."""
        assert factory.read_evidence(NO_EXIT, "r") == ["r: `uv run pytest -q` has no `exit:` line"]


    # 119-ui-review-folders' two landing behaviour replies, as bug 2026-11-17-90 quotes their commands,
    # rebuilt with the elided arguments filled in: every command a read, its output shown, no exit.
    W119 = ".sdlc/work/119-ui-review-folders"
    CHAIN_119 = (
        f'grep -n "^VERDICT" {W119}/build/round-1.gate.md ; '
        f'grep -n "^VERDICT" {W119}/build/land-1.gate.md ; '
        f"cmp {W119}/build/round-1.gate.md {W119}/build/land-1.gate.md"
    )

### Call 14

Command:
    grep -n "def _build_report" -A30 tests/factory_helpers.py; grep -rln "## Evidence" tests | wc -l; grep -rn "write_evidence_record\|evidence_run_text" tests/*.py | grep -v test_evidence_record | head -20
Exit: 0
Output:
    113-        f"- DROPPED: {d} — not in the code\n" for d in dropped
    114-    ]
    115-    (folder / "verified.md").write_text("".join(lines), encoding="utf-8")
    116-
    117-
    118-def _round(root: Path, n: int, **verdicts: str) -> None:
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
    131-def _main_moves(root: Path, *names: str) -> None:
          40

### Call 15

Command:
    grep -n "^EVIDENCE\|^def _review\b\|^def _review(" -A14 tests/factory_helpers.py | head -50; grep -n "^def _change" -A25 tests/factory_helpers.py | head -40
Exit: 0
Output:
    63-) -> Path:
    64-    root = tmp_path / "repo"
    65-    root.mkdir(parents=True)
    66-    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    67-    if config is not None:
    68-        (root / ".sdlc").mkdir()
    69-        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    70-    _git(root, "init", "-q", "-b", "main")
    71-    _git(root, "add", "-A")
    72-    _git(root, "commit", "-q", "-m", "init")
    73-    _git(root, "checkout", "-q", "-b", branch)
    74-    folder = root / ".sdlc" / "work" / NAME
    75-    folder.mkdir(parents=True)
    76-    (folder / "intent.md").write_text(INTENT.format(tier=tier, stage=stage), encoding="utf-8")
    77-    for artifact in ("spec.md", "plan.md"):
    78-        (folder / artifact).write_text(f"# 008 — {artifact}\n\nWritten.\n", encoding="utf-8")
    79-    return root
    80-
    81-
    82-def _run(capsys, fn, *args) -> tuple[int, dict]:

### Call 16

Command:
    python3 - <<'EOF'
    p='tests/test_evidence_record.py'
    s=open(p).read()
    anchor='''def test_the_record_holds_no_refused_line('''
    new='''@pytest.mark.portable
    def test_redaction_keeps_a_key_that_only_holds_a_secrets_word() -> None:
        """280: a key that holds a secret's word without ending in one (`max_tokens`, `num_tokens`,
        a `"private": <redacted> is kept; a key that ends in one is still redacted, its value gone."""
        kept = ["max_tokens: <redacted>, "num_tokens=<redacted>, '"private": <redacted>, "tokenizer: <redacted>,
                "password_hash_rounds: <redacted>  # fmt: skip
        for line in kept:
            assert factory._redacted(line) == line, line
        key = "sk-" + "ant-" + "api03-" + "Zz9" * 10
        for line, value in (
            (f"api_key: <redacted>, key),
            ("x-api-key: plainvalue123", "plainvalue123"),
            ("access_token=<redacted>, "abc123"),
            ("CLIENT_SECRET = <redacted>, "hush"),
            ("AWS_SECRET_ACCESS_KEY=<redacted>, "zzz"),
            ("credentials: <redacted>, "hidden"),
            ("DB_PASSWORD: <redacted>, "hunter2"),
        ):
            got = factory._redacted(line)
            assert value not in got and factory.REDACTED in got, (line, got)


    '''
    s=s.replace(anchor,new+anchor,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k redaction_keeps
Exit: 1
Output:
    __________ test_redaction_keeps_a_key_that_only_holds_a_secrets_word ___________

        @pytest.mark.portable
        def test_redaction_keeps_a_key_that_only_holds_a_secrets_word() -> None:
            """280: a key that holds a secret's word without ending in one (`max_tokens`, `num_tokens`,
            a `"private": <redacted> is kept; a key that ends in one is still redacted, its value gone."""
            kept = ["max_tokens: <redacted>, "num_tokens=<redacted>, '"private": <redacted>, "tokenizer: <redacted>,
                    "password_hash_rounds: <redacted>  # fmt: skip
            for line in kept:
    >           assert factory._redacted(line) == line, line
    E           AssertionError: max_tokens: <redacted>
    E           assert 'max_tokens: <redacted> == 'max_tokens: <redacted>
    E
    E             - max_tokens: <redacted>
    E             + max_tokens: <redacted>

    tests/test_evidence_record.py:316: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_redaction_keeps_a_key_that_only_holds_a_secrets_word
    1 failed, 31 deselected in 0.62s

### Call 17

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''# history for good. Conservative: an ordinary word that fits a shape is redacted too.
    REDACTED = "<redacted>"
    SECRET_NAME = <redacted>
    '''
    new='''# history for good. A name is a secret's when it ends in a secret's word (`GH_TOKEN`,
    # `client_secret`, `x-api-key`), never when it only holds one: `max_tokens: <redacted> is kept (280).
    REDACTED = "<redacted>"
    SECRET_NAME = <redacted>
        r"[A-Za-z0-9_-]*?(?:token|secret|password|passwd|passphrase|api[-_]?key|access[-_]?key"
        r"|secret[-_]?key|private[-_]?key|credentials?)(?![A-Za-z0-9_])"
    )
    '''
    assert old in s
    s=s.replace(old,new)
    old2='''            rf"""(\\b{SECRET_NAME}[A-Za-z0-9_]*["']?\\s*[=:]\\s*)("[^"\\n]*"|'[^'\\n]*'|[^\\s,;]+)""",'''
    assert old2 in s, "no old2"
    s=s.replace(old2,'''            rf"""(\\b{SECRET_NAME}["']?\\s*[=:]\\s*)("[^"\\n]*"|'[^'\\n]*'|[^\\s,;]+)""",''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "redaction_keeps or no_secret"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed, 30 deselected in 0.13s

### Call 18

Command:
    python3 - <<'EOF'
    p='tests/test_evidence_record.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert old in s, old[:80]
        s=s.replace(old,new,1)
    rep('''records ledger, and `evidence_problems()` checks the commands a reply cites against it, falling
    back to `read_evidence()` when there is no record it can trust.''','''records ledger, and `evidence_problems()` checks the commands a reply cites against it. A reply
    with no record it can trust is a stop naming the record, never judged on its own lines (280).''')
    rep('''    """R5: a record edited after the script wrote it is no record: its exits aren't believed, the
        reply is judged by the old rules, and `land` names it as forged."""''','''    """R5: a record edited after the script wrote it is no record: its exits aren't believed, the
        reply is a stop naming the record (280), and `land` names it as forged."""''')
    rep('''    found = factory.evidence_problems(root, folder, reply, "builder")
        assert found == factory.read_evidence(CITES, "build/round-1.md"), found
        assert "build/round-1.evidence.md" in " ".join(factory.landing.forged_records(root, folder))''','''    found = factory.evidence_problems(root, folder, reply, "builder")
        assert found == [
            "build/round-1.md: its evidence record, build/round-1.evidence.md, isn't one the script "
            "wrote: no command it cites can be checked"
        ], found
        assert "build/round-1.evidence.md" in " ".join(factory.landing.forged_records(root, folder))''')
    old_start=s.index('def test_a_failed_record_files_the_reply_and_falls_back')
    old_end=s.index('@pytest.mark.portable\ndef test_a_reply_that_owes_no_evidence_has_no_record')
    s=s[:old_start]+'''def test_a_failed_record_files_the_reply_and_is_named(tmp_path, capsys, monkeypatch) -> None:
        """R6, 280: when the record can't be vouched for, or the session gave no stream, the reply is
        still filed and `agent` exits 0 naming why in `evidence`; the failure is kept in
        `runs/unrecorded` and `evidence_problems()` names it, even beside an earlier run's record. A
        later run whose record is written clears it."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        reply = folder / "build" / "round-1.md"
        unrecorded = folder / factory.UNRECORDED

        def refuse(*args, **kwargs):
            raise OSError("the ledger is locked")

        monkeypatch.setattr(factory, "_vouch", refuse)
        _session(monkeypatch, CITES, _stream(("./check.sh", "ok", False)))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and reply.read_text(encoding="utf-8") == CITES, out
        assert (
            out["evidence"]["record"] is None and "the ledger is locked" in out["evidence"]["problem"]
        )
        assert not (folder / "build" / "round-1.evidence.md").exists()
        assert "build/round-1.md: no evidence record: the ledger is locked" in unrecorded.read_text(
            encoding="utf-8"
        )
        found = factory.evidence_problems(root, folder, reply, "builder")
        assert found == [
            "build/round-1.md: its session's evidence record wasn't written (no evidence record: the "
            "ledger is locked): no command it cites can be checked"
        ], found
        monkeypatch.undo()
        # A run whose record is written clears the failure; a later run with no stream is named
        # again, though the earlier run's record is there and vouched.
        _session(monkeypatch, CITES, _stream(("./check.sh", "ok", False)))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and out["evidence"]["problem"] is None, out
        assert "round-1.md" not in unrecorded.read_text(encoding="utf-8")
        assert factory.evidence_problems(root, folder, reply, "builder") == []
        reply.unlink()
        _session(monkeypatch, CITES, None)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and reply.is_file(), out
        assert out["evidence"]["record"] is None and "stream" in out["evidence"]["problem"]
        found = factory.evidence_problems(root, folder, reply, "builder")
        assert len(found) == 1 and "wasn't written (the session gave no stream" in found[0], found


    '''+s[old_end:]
    old_start=s.index('def test_read_evidence_has_one_caller')
    old_end=s.index('TYPED = ')
    s=s[:old_start]+'''@pytest.mark.portable
    def test_no_old_rules_remain() -> None:
        """280: the old rules' judge and its read allowlist are gone from every factory script, and
        nothing names them."""
        for path in sorted(SCRIPTS.glob("*.py")):
            text = path.read_text(encoding="utf-8")
            for name in ("read_evidence(", "is_read(", "_simple_read("):
                assert name not in text, (path.name, name)
        for name in ("read_evidence", "is_read", "READS"):
            assert not hasattr(factory, name), name


    '''+s[old_end:]
    rep('''    assert want in state["problems"] and state["mend"] == ["builder"], state
        assert factory.read_evidence(TYPED, "build/round-1.md") == [], "the old rules would pass it"
    ''','''    assert want in state["problems"] and state["mend"] == ["builder"], state
    ''')
    old_start=s.index('OLD = [\n')
    old_end=s.index('# ---------------------------------------------------------------- R12')
    s=s[:old_start]+'''OLD = [
        TYPED,
        "Built.\\n",
        "Built.\\n\\n## Evidence\\n\\n$ ./check.sh\\n12 passed\\n",
        "Built.\\n\\n## Evidence\\n\\n$ cat a.md\\n# A\\n",
        "Built.\\n\\n## Evidence\\n\\nNothing.\\n",
    ]


    def test_without_a_record_the_reply_is_a_stop(tmp_path) -> None:
        """280: a reply with no record is one problem naming the record it lacks, whatever its role
        and whatever it types: a typed `exit: 0` never passes."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        replies = (
            ("build/round-1.md", "builder", "build/round-1.evidence.md"),
            ("reviews/round-2/behaviour.md", "behaviour", "build/round-2.behaviour.evidence.md"),
            ("build/land-1.md", "builder", "build/land-1.evidence.md"),
            ("reviews/land-1/behaviour.md", "behaviour", "build/land-1.behaviour.evidence.md"),
        )
        for rel, role, record in replies:
            path = folder / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            for text in OLD:
                path.write_text(text, encoding="utf-8")
                assert factory.evidence_problems(root, folder, path, role) == [
                    f"{rel}: it has no evidence record, {record}: no command it cites can be checked"
                ], (rel, text)
        # A directory where the record goes is no record either.
        path = folder / "build" / "round-1.md"
        path.write_text(TYPED, encoding="utf-8")
        (folder / "build" / "round-1.evidence.md").mkdir()
        found = factory.evidence_problems(root, folder, path, "builder")
        assert found == ["build/round-1.md: it has no evidence record, build/round-1.evidence.md: no "
                         "command it cites can be checked"], found  # fmt: skip


    '''+s[old_end:]
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | tail -12
Exit: 0
Output:
    E               assert [] == ['build/round...n be checked']
    E
    E                 Right contains one more item: 'build/round-1.md: it has no evidence record, build/round-1.evidence.md: no command it cites can be checked'
    E                 Use -v to get more diff

    tests/test_evidence_record.py:629: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_an_edited_record_is_not_read - Ass...
    FAILED tests/test_evidence_record.py::test_a_failed_record_files_the_reply_and_is_named
    FAILED tests/test_evidence_record.py::test_no_old_rules_remain - AssertionErr...
    FAILED tests/test_evidence_record.py::test_without_a_record_the_reply_is_a_stop
    4 failed, 28 passed in 5.41s

### Call 19

Command:
    F=plugins/factory/scripts/factory.py; sed -n 360,395p $F; grep -n "^def \|^[A-Z_]* = " $F | awk -F: '$1>2000 && $1<2135'
Exit: 0
Output:
    # abbreviation git takes: a diff driver (`--ext-diff`), a textconv filter (`--textc` is
    # `--textconv`, `--text` a read), and gpg (`--show-signature`, which git takes whole). A pretty
    # format with a `%G` placeholder (`--format=%G?`) runs gpg too (`GIT_FORMATS`). What git config
    # turns on with no option, `log.showSignature` or a `diff.<driver>.textconv`, a command can't
    # show, so it is not covered; `-c` before the subcommand is never a read.
    GIT_RUNS = (
        ("--ext-diff", len("--ext")),
        ("--textconv", len("--textc")),
        ("--show-signature", len("--show-signature")),
    )
    GIT_FORMATS = ("--format", "--pretty")
    FIND_REFUSED = ("-exec", "-execdir", "-ok", "-okdir", "-delete", "-fprint", "-fls")
    # The reviewers whose replies owe evidence too: the ones that run the change.
    RUNS_THE_CHANGE = ("behaviour",)
    # The gate, the base branch's `[commands] check`, which this script runs on each build before any
    2020:def _awk_reads(args: list[str]) -> bool:
    2047:def _sed_reads(args: list[str]) -> bool:
    2071:def _git_reads(args: list[str]) -> bool:
    2099:def _simple_read(words: list[str]) -> bool:
    2130:def is_read(command: str) -> bool:

### Call 20

Command:
    F=plugins/factory/scripts/factory.py; sed -n 1985,2022p $F; for n in READS SEPARATORS REDIRECTS ASSIGNMENT_RE AWK_PRINT_RE AWK_RUNS_RE SED_ADDR SED_PRINT_RE GIT_READS GIT_RUNS GIT_FORMATS FIND_REFUSED _substitutes _awk_reads _sed_reads _git_reads _simple_read; do echo "$n: $(grep -rnw "$n" plugins scripts tests --include=*.py | grep -v 'def ' | wc -l)  $(grep -rlw "$n" plugins scripts tests --include=*.py | tr '\n' ' ')"; done
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py
    GIT_FORMATS:        0
    (eval):1: no matches found: --include=*.py
    (eval):1: no matches found: --include=*.py
    FIND_REFUSED:        0
    (eval):1: no matches found: --include=*.py
    (eval):1: no matches found: --include=*.py
    _substitutes:        0
    (eval):1: no matches found: --include=*.py
    (eval):1: no matches found: --include=*.py
    _awk_reads:        0
    (eval):1: no matches found: --include=*.py
    (eval):1: no matches found: --include=*.py
    _sed_reads:        0
    (eval):1: no matches found: --include=*.py
    (eval):1: no matches found: --include=*.py
    _git_reads:        0
    (eval):1: no matches found: --include=*.py
    (eval):1: no matches found: --include=*.py
    _simple_read:        0

### Call 21

Command:
    for n in READS SEPARATORS REDIRECTS ASSIGNMENT_RE AWK_PRINT_RE AWK_RUNS_RE SED_ADDR SED_PRINT_RE GIT_READS GIT_RUNS GIT_FORMATS FIND_REFUSED _substitutes _awk_reads _sed_reads _git_reads _simple_read; do echo "$n: $(grep -rnw "$n" plugins scripts tests --include='*.py' | grep -v "def $n" | awk -F: '{print $1":"$2}' | tr '\n' ' ')"; done
Exit: 0
Output:
    READS: plugins/factory/scripts/factory.py:364 plugins/factory/scripts/factory.py:2104 tests/test_factory_depth.py:285 tests/test_factory_depth.py:358 tests/test_evidence_record.py:511
    SEPARATORS: plugins/factory/scripts/factory.py:368 plugins/factory/scripts/factory.py:2152 scripts/metrics.py:670 scripts/metrics.py:729 scripts/sdlc.py:7460 scripts/sdlc.py:7617
    REDIRECTS: plugins/factory/scripts/factory.py:369 plugins/factory/scripts/factory.py:2154
    ASSIGNMENT_RE: plugins/factory/scripts/factory.py:370 plugins/factory/scripts/factory.py:2101
    AWK_PRINT_RE: plugins/factory/scripts/factory.py:371 plugins/factory/scripts/factory.py:2044
    AWK_RUNS_RE: plugins/factory/scripts/factory.py:373 plugins/factory/scripts/factory.py:2042
    SED_ADDR: plugins/factory/scripts/factory.py:374 plugins/factory/scripts/factory.py:375
    SED_PRINT_RE: plugins/factory/scripts/factory.py:375 plugins/factory/scripts/factory.py:2068
    GIT_READS: plugins/factory/scripts/factory.py:376 plugins/factory/scripts/factory.py:2082
    GIT_RUNS: plugins/factory/scripts/factory.py:386 plugins/factory/scripts/factory.py:2073 plugins/factory/scripts/factory.py:2089
    GIT_FORMATS: plugins/factory/scripts/factory.py:383 plugins/factory/scripts/factory.py:391 plugins/factory/scripts/factory.py:2073 plugins/factory/scripts/factory.py:2092
    FIND_REFUSED: plugins/factory/scripts/factory.py:392 plugins/factory/scripts/factory.py:2126
    _substitutes: plugins/factory/scripts/factory.py:2135
    _awk_reads: plugins/factory/scripts/factory.py:2107
    _sed_reads: plugins/factory/scripts/factory.py:2109
    _git_reads: plugins/factory/scripts/factory.py:2111
    _simple_read: plugins/factory/scripts/factory.py:2169 tests/test_evidence_record.py:509

### Call 22

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    def cut(start, end):
        global s
        i=s.index(start); j=s.index(end, i)
        s=s[:i]+s[j:]
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    cut('# The one judge of a read, a command the script can tell changes nothing', '# The reviewers whose replies owe evidence too')
    cut('def _substitutes(command: str) -> bool:', '# The evidence record (244 R4)')
    rep('''# (`$ <command>`), checked against the session's own record of it (`evidence_problems()`, 244).
    # Without a record the script can trust, the old rules: each command, the tail of its output, and
    # `exit: <n>`, a result claimed without one a stop, never taken on trust. A note may follow the
    # code after a space (`exit: 2 (hook refusal)`), since agents annotate by habit; an `exit:` with
    # no code (`exit: nonzero`, `exit: not run`) is still no exit (232).
    EVIDENCE = "## Evidence"
    # The one exit rule: `sdlc.py`'s `EVIDENCE_EXIT_RE` is the same pattern, pinned by
    # `tests/test_modules.py` (244 R11).''','''# (`$ <command>`), checked against the session's own record of it (`evidence_problems()`, 244),
    # never against the reply's own `exit:` lines: with no record the script can trust, the reply is a
    # stop naming the record (280).
    EVIDENCE = "## Evidence"
    # An `exit: <n>` line, as an echoed exit prints it (`ECHO_EXIT_RE`): a note may follow the code
    # after a space, and an `exit:` with no code is no exit (232). `sdlc.py`'s `EVIDENCE_EXIT_RE` is
    # the same pattern, pinned by `tests/test_modules.py` (244 R11).''')
    open(p,'w').write(s)
    EOF
    grep -n "shlex" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    115:import shlex
    6349:    script = shlex.quote(FACTORY_SCRIPT.as_posix())

### Call 23

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    rep('''EVIDENCE_ROLES = ("builder", "resolver", *RUNS_THE_CHANGE)
    ''','''EVIDENCE_ROLES = ("builder", "resolver", *RUNS_THE_CHANGE)
    # Each reply whose session's run the record couldn't be given, with why, one `<reply>: <why>` line
    # from the change's folder, the latest run's outcome alone: a run written drops its reply's line
    # (`_note_unrecorded()`). Its run's calls are in no record, so the reply is a stop (280).
    UNRECORDED = Path("runs") / "unrecorded"
    ''')
    rep('''    """`write_evidence_record()` for one agent run, as `agent` reports it: the record's path, or
        why there is none, never raising."""
        if calls is None:
            return {"record": None, "problem": "the session gave no stream to read its calls from"}
        try:
            path = write_evidence_record(root, folder, target, session, task, calls)
        except OSError as e:
            return {"record": None, "problem": f"no evidence record: {e}"}
        return {"record": path.relative_to(root).as_posix(), "problem": None}
    ''','''    """`write_evidence_record()` for one agent run, as `agent` reports it: the record's path, or
        why there is none, never raising. Either way `UNRECORDED` is told (`_note_unrecorded()`)."""
        problem = "the session gave no stream to read its calls from"
        if calls is not None:
            try:
                path = write_evidence_record(root, folder, target, session, task, calls)
            except OSError as e:
                problem = f"no evidence record: {e}"
            else:
                _note_unrecorded(root, folder, target, None)
                return {"record": path.relative_to(root).as_posix(), "problem": None}
        _note_unrecorded(root, folder, target, problem)
        return {"record": None, "problem": problem}


    def _note_unrecorded(root: Path, folder: Path, target: Path, why: str | None) -> None:
        """`UNRECORDED` with the reply at `target`'s line dropped, and, when `why` is given, its line
        for this run added, through `_own_folder()` and `_placeholders()`: an OSError's why names a
        path. A note that can't be written is left: a reply with no record is a stop without it."""
        path = folder / UNRECORDED
        rel = target.relative_to(folder).as_posix()
        try:
            lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
            lines = [line for line in lines if not line.startswith(f"{rel}: ")]
            if why is not None:
                lines.append(_placeholders(_own_folder(f"{rel}: {' '.join(why.split())}",
                                                       folder.name), root))  # fmt: skip
            if lines or path.is_file():
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("".join(f"{line}\\n" for line in lines), encoding="utf-8", newline="\\n")
        except (OSError, UnicodeDecodeError):
            pass


    def unrecorded(folder: Path, reply: Path) -> str | None:
        """Why the latest run of the reply at `reply` has no record (`UNRECORDED`), or None."""
        path, rel = folder / UNRECORDED, reply.relative_to(folder).as_posix()
        try:
            lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        except (OSError, UnicodeDecodeError):
            return None
        found = [line.removeprefix(f"{rel}: ") for line in lines if line.startswith(f"{rel}: ")]
        return found[-1] if found else None
    ''')
    rep('''    """What's wrong with the evidence of the reply at `reply`, by `role` (244 R7): the one judge,
        and the only caller of `read_evidence()`. With the reply's record there and vouched for''','''    """What's wrong with the evidence of the reply at `reply`, by `role` (244 R7): the one judge.
        With the reply's record there and vouched for''')
    rep('''    negated (`_expected_run()`, 255). With no record it can trust, `read_evidence()`'s rules apply
        as before (R9). Each problem starts with the reply's path."""
        where = reply.relative_to(folder).as_posix()
        text = reply.read_text(encoding="utf-8")
        record = evidence_record(folder, reply)
        if record is None or not record.is_file() or not vouched(root, folder, record):
            return read_evidence(text, where)
    ''','''    negated (`_expected_run()`, 255). With no record it can trust, or with its latest run's write
        failed (`unrecorded()`), the reply is one problem naming the record, its own lines never read
        (280). Each problem starts with the reply's path."""
        where = reply.relative_to(folder).as_posix()
        text = reply.read_text(encoding="utf-8")
        record = evidence_record(folder, reply)
        unchecked = "no command it cites can be checked"
        if (why := unrecorded(folder, reply)) is not None:
            return [f"{where}: its session's evidence record wasn't written ({why}): {unchecked}"]
        named = f", {record.relative_to(folder).as_posix()}" if record else ""
        if record is None or not record.is_file():
            return [f"{where}: it has no evidence record{named}: {unchecked}"]
        if not vouched(root, folder, record):
            return [f"{where}: its evidence record{named}, isn't one the script wrote: {unchecked}"]
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | tail -12
Exit: 0
Output:
            # A run whose record is written clears the failure; a later run with no stream is named
            # again, though the earlier run's record is there and vouched.
            _session(monkeypatch, CITES, _stream(("./check.sh", "ok", False)))
            code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    >       assert code == 0 and out["evidence"]["problem"] is None, out
    E       AssertionError: {'refusals': ["verdicts says 'stop', not 'build'"]}
    E       assert (1 == 0)

    tests/test_evidence_record.py:407: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_failed_record_files_the_reply_and_is_named
    1 failed, 31 passed in 53.46s

### Call 24

Command:
    python3 - <<'EOF'
    p='tests/test_evidence_record.py'
    s=open(p).read()
    old='''    # again, though the earlier run's record is there and vouched.
        _session(monkeypatch, CITES, _stream(("./check.sh", "ok", False)))'''
    assert old in s
    s=s.replace(old,'''    # again, though the earlier run's record is there and vouched.
        reply.unlink()
        _session(monkeypatch, CITES, _stream(("./check.sh", "ok", False)))''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "failed_record or without_a_record or edited_record or no_old_rules or typed_exit" 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .....                                                                    [100%]
    5 passed, 27 deselected in 6.49s

### Call 25

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    # the script's own (244 R4).
        n = factory.land_round(folder)
        marker = folder / "runs" / "land-resolved"
        report = Path("build") / f"land-{n}.md"
        record = factory.evidence_record(folder, folder / report).relative_to(folder)
        own = (*factory.RESOLVE_RECORDS, marker.relative_to(folder), report, record)'''
    assert old in s
    s=s.replace(old,'''    # the script's own (244 R4), as is the note of a record it couldn't write (280).
        n = factory.land_round(folder)
        marker = folder / "runs" / "land-resolved"
        report = Path("build") / f"land-{n}.md"
        record = factory.evidence_record(folder, folder / report).relative_to(folder)
        own = (*factory.RESOLVE_RECORDS, marker.relative_to(folder), report, record, factory.UNRECORDED)''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 4 -x --co -q 2>/dev/null | tail -1
Exit: 0
Output:
    (Bash completed with no output)

### Call 26

Command:
    uv run --group dev pytest -q -n 4 -p no:randomly tests/test_factory_*.py tests/test_land.py tests/test_train.py tests/test_evidence_*.py tests/test_prompts.py tests/test_autopilot.py tests/test_modules.py 2>&1 | grep -E "^FAILED|passed|failed" | sed 's/ - .*//' | sort | uniq -c | sort -rn | head -70
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: b6rmrigcl). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-280-evidence-cleanup/bd36c781-4a

### Call 27

Command:
    sed -n 270,460p tests/test_factory_depth.py; echo -----; sed -n 1,30p tests/test_evidence_headings.py; echo ----; sed -n 150,170p tests/test_factory_gate.py
Exit: 0
Output:
        root = _change(tmp_path)
        _gate_config(
            root,
            'echo "tmp_path = PosixPath(\'$FAKE_TMP_PATH\')"; echo "drafter said hi"; exit 1',
        )
        _build_report(root, 1)
        code, out = _gate(root, capsys)
        assert code == 1 and out["verdict"] == "FAIL"
        record = (root / ".sdlc" / "work" / NAME / "build" / "round-1.gate.md").read_text("utf-8")
        assert "    tmp_path = PosixPath('<tmp>/pytest-of-<user>/popen-gw4/test_x0')" in record
        assert "    drafter said hi" in record
        for path in {str(temp), str(temp.resolve()), "pytest-of-drafter"}:
            assert path not in record, path
        assert factory.is_read("ls <tmp>/pytest-of-<user>/x")


    def _forbidden_shapes() -> re.Pattern:
        """`tests/test_nothing_local.py`'s `PATTERNS`, the shapes the gate refuses in any record."""
        scan = _load("nothing_local_for_factory", ROOT / "tests" / "test_nothing_local.py")
        return re.compile("|".join(scan.PATTERNS), re.IGNORECASE)

### Call 28

Command:
    sed -n 1,60p tests/test_factory_depth.py | grep -n "import\|^def\|^from" ; sed -n 225,272p tests/test_factory_depth.py; grep -n "def _report" -A8 tests/test_factory_depth.py
Exit: 0
Output:
        folder = root / ".sdlc" / "work" / NAME
        (folder / "reviews" / "land-1").mkdir(parents=True)
        (folder / "runs").mkdir()
        (folder / "runs" / "land-resolved").write_text("", encoding="utf-8")
        _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
        assert out["missing"] == ["code", "test", "behaviour", "docs"], out


    @pytest.mark.parametrize(
        "text, problem",
        [
            ("Built it. The gate passed.\n", "has no `## Evidence` section"),
            ("Built it.\n\n## Evidence\n\nAll green.\n", "shows no command run"),
            ("Built.\n\n## Evidence\n\n$ ./check.sh\n12 passed\n$ pytest\nexit: 0\n", "`./check.sh`"),
            ("Built.\n\n## Evidence\n\n$ ./check.sh\n12 passed\n\n## Notes\n\nexit: 0\n", "no `exit:`"),
            (
                "Built.\n\n## Evidence\n\n$ uv run pytest -q | grep passed\n12 passed\n",
                "`uv run pytest -q | grep passed` has no `exit:`",
            ),
        ],

### Call 29

Command:
    F=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-280-evidence-cleanup/bd36c781-4a5d-4e88-9088-f32767d29415/tasks/b6rmrigcl.output; for i in $(seq 60); do test -s $F && break; sleep 5; done; cat $F
Exit: 0
Output:
    (Bash completed with no output)

### Call 30

Command:
    grep -n "NO_EXIT\|PASSED\b\|CHAIN_119\|W119\|_119" tests/test_land.py | head -40
Exit: 0
Output:
    2645:W119 = ".sdlc/work/119-ui-review-folders"
    2646:CHAIN_119 = (
    2647:    f'grep -n "^VERDICT" {W119}/build/round-1.gate.md ; '
    2648:    f'grep -n "^VERDICT" {W119}/build/land-1.gate.md ; '
    2649:    f"cmp {W119}/build/round-1.gate.md {W119}/build/land-1.gate.md"
    2651:REPLY_119 = f"""VERDICT: PASS
    2657:$ {CHAIN_119}
    2661:MENDED_119 = f"""VERDICT: PASS
    2667:$ cat {W119}/plan.md
    2675:def test_119s_landing_replies_pass(tmp_path, capsys) -> None:
    2680:    for text in (REPLY_119, MENDED_119):
    2768:    (reviews / "behaviour.md").write_text(NO_EXIT, encoding="utf-8")
    2782:    (reviews / "behaviour.md").write_text("I ran it.\n\n" + PASSED, encoding="utf-8")
    2785:    (reviews / "behaviour.md").write_text("I ran it.\nVERDICT: CHANGES\n" + PASSED, "utf-8")
    2801:    (_folder(tree) / "reviews" / "land-1" / "behaviour.md").write_text(NO_EXIT, encoding="utf-8")
    2814:    reply.write_text(NO_EXIT, encoding="utf-8")
    2816:    calls = _replies(monkeypatch, PASSED)
    2822:    assert reply.read_text(encoding="utf-8") == PASSED
    2837:    (reviews / "behaviour.md").write_text("Ran it.\nVERDICT: CHANGES\n" + PASSED, "utf-8")
    2841:    calls = _replies(monkeypatch, "Ran it again.\nVERDICT: CHANGES\n" + PASSED)

### Call 31

Command:
    cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-280-evidence-cleanup/bd36c781-4a5d-4e88-9088-f32767d29415/tasks/b6rmrigcl.output
Exit: 0
Output:
       1 FAILED tests/test_land.py::test_a_batch_lands_in_order_and_a_conflict_is_resolved_reviewed_and_closed
       1 FAILED tests/test_land.py::test_119s_landing_replies_pass
       1 FAILED tests/test_factory_ui.py::test_without_a_complete_ui_table_no_ui_review_runs
       1 FAILED tests/test_factory_ui.py::test_the_ui_reviewers_join_on_a_ui_path_at_either_depth
       1 FAILED tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once
       1 FAILED tests/test_factory_ui.py::test_a_ui_review_never_runs_blind
       1 FAILED tests/test_factory_ui.py::test_a_missing_fixture_refuses_the_ui_review
       1 FAILED tests/test_factory_park.py::test_verdicts_reads_only_files_and_its_clock
       1 FAILED tests/test_factory_park.py::test_verdicts_parks_then_retries_then_stops
       1 FAILED tests/test_factory_park.py::test_park_wait_returns_by_its_bound
       1 FAILED tests/test_factory_park.py::test_a_stop_at_the_deadline_reads_back_as_parked
       1 FAILED tests/test_factory_park.py::test_a_stale_park_is_passed_over_and_removed
       1 FAILED tests/test_factory_park.py::test_a_forged_park_never_waits
       1 FAILED tests/test_factory_loop.py::test_work_on_an_answer_after_a_passing_round_is_reviewed
       1 FAILED tests/test_factory_loop.py::test_what_earlier_rounds_answered_is_settled_and_a_repeat_is_named
       1 FAILED tests/test_factory_loop.py::test_verdicts_lists_person_steps
       1 FAILED tests/test_factory_loop.py::test_verdicts_alone_writes_nothing
       1 FAILED tests/test_factory_loop.py::test_the_verify_prompt_numbers_each_change_once

    [exited with code 0]

### Call 32

Command:
    grep -rn "\"_claude\"\|'_claude'" tests/*.py | awk -F: '{print $1}' | sort | uniq -c; grep -n "def _claude" -A40 plugins/factory/scripts/factory.py | grep -n "return" | head
Exit: 0
Output:
       1 tests/factory_helpers.py
       2 tests/test_autopilot.py
       1 tests/test_evidence_record.py
       5 tests/test_factory_agent.py
       1 tests/test_factory_edits.py
       4 tests/test_factory_loop.py
       5 tests/test_factory_seed.py
       4 tests/test_land.py
       2 tests/test_train.py
    4:6253-    """Run one headless agent session and return its exit, its replies in order (`_stream()`),
    7:6256-    `result` event, an error on the last one, or no reply with any text, and then returns no
    15:6264-        return 124, [], f"the agent ran past {AGENT_TIMEOUT // 60} minutes", None, None
    17:6266-        return 127, [], f"claude couldn't be run: {e}", None, None
    21:6270-    if done.returncode or not results or results[-1].get("is_error") or not replies:
    24:6273-        return done.returncode or 1, [], why, figures, calls
    25:6274-    return 0, replies, None, figures, calls
    37:6286-        return any(map(VERDICT_RE.match, lines))
    39:6288-        return any(map(CHECKS_RE.match if task == "land-checks" else DECISION_RE.match, lines))
    41:6290-        return any(KEPT_RE.match(line) or DROPPED_RE.match(line) for line in lines)

### Call 33

Command:
    grep -n "_claude" -B3 -A12 tests/factory_helpers.py | head -50; grep -n "_claude\"" -B2 -A10 tests/test_train.py tests/test_land.py | head -80
Exit: 0
Output:
    tests/test_land.py-3159-    assert out["role"] == "builder", "149 R11: a fix stays the builder's, never the resolver's"
    tests/test_land.py-3160-    argv = captured["argv"]
    tests/test_land.py-3161-    prompt = argv[argv.index("-p") + 1]
    tests/test_land.py-3162-    assert FIX_WORDS in prompt and "run no git command" in prompt and "## Evidence" in prompt
    tests/test_land.py-3163-    assert argv[argv.index("--resume") + 1] == "a-builder-session", "the change's own builder"
    tests/test_land.py-3164-
    tests/test_land.py-3165-    before = _git(tree, "rev-parse", "HEAD")
    tests/test_land.py-3166-    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
    --
    tests/test_land.py-3213-    (folder / "runs").mkdir(exist_ok=True)
    tests/test_land.py-3214-    (folder / "runs" / "builder.sessions").write_text("a-builder-session\n", encoding="utf-8")
    tests/test_land.py:3215:    monkeypatch.setattr(factory, "_claude", fake)
    tests/test_land.py-3216-    assert _run(capsys, factory.cmd_agent, tree, "001", "land-fix", None, None)[0] == 0
    tests/test_land.py-3217-    head = _git(tree, "rev-parse", "HEAD")
    tests/test_land.py-3218-    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
    tests/test_land.py-3219-    assert code == 1, out
    tests/test_land.py-3220-    said = " ".join(out["refusals"])
    tests/test_land.py-3221-    assert "stray.txt" in said and "new.txt" not in said and "git add" in said, out
    tests/test_land.py-3222-    assert _git(tree, "rev-parse", "HEAD") == head, "nothing amended"
    tests/test_land.py-3223-

### Call 34

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_green_train_of_three_gates_once 2>&1 | grep -E "Error|assert|problem|evidence" | head -20
Exit: 0
Output:
    >       assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 3, readings[-1]
    E       AssertionError: {'under_way': True, 'next': 'done', 'change': None, 'worktree': None, ...}
    E       assert ('done' == 'done'
    tests/test_train.py:628: AssertionError

### Call 35

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_green_train_of_three_gates_once -vv 2>&1 | grep -iE "evidence record|stopped|reason|landed" | head -10; grep -n "def _factory_change\|def _ready\|def _approved" tests/test_train.py tests/test_land.py | head
Exit: 0
Output:
    >       assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 3, readings[-1]
    tests/test_train.py:330:def _ready(
    tests/test_land.py:152:def _ready(

### Call 36

Command:
    sed -n 140,240p tests/test_land.py
Exit: 0
Output:
        (second / "README.md").write_text(resolved, encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_resolve, second, "002", True)
        assert (code, out["state"]) == (0, "resolved"), out
        assert _git(second, "rev-parse", "HEAD^") == _git(first, "rev-parse", "HEAD"), "stacked"
        folder = second / ".sdlc" / "work" / second.name
        marker = (folder / "runs" / "land-resolved").read_text(encoding="utf-8").splitlines()
        assert marker == ["land-1", "README.md"], "the round under way, then the files"
        signals, _ = factory.landing.land_signals(
            folder, second, "READY", factory.load_config(second)[0]
        )
        assert "a conflict was resolved while landing" in signals, "the next gate is the person's"

        code, out = _run(capsys, factory.landing.cmd_train, root)
        assert (out["next"], out["change"]) == ("review", second.name), "no gate: the base names none"
        assert set(out["verdict"]["missing"]) == set(REVIEWED)
        code, out = _run(capsys, factory.landing.cmd_land_close, second, "002")
        assert code == 1 and "no landing review has passed it" in out["refusals"][0], out
        reviews = folder / "reviews" / "land-1"
        for role in REVIEWED:
            evidence = "\n\n## Evidence\n$ true\nexit: 0\n" if role == "behaviour" else "\n"

### Call 37

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 280 > /tmp/claude-280-check1.log 2>&1; echo done $?
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bdamdrzyr. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-280-evidence-cleanup/bd36c781-4a5d-4e88-9088-f32767d29415/tasks/bdamdrzyr.output

### Call 38

Command:
    sed -n 1,56p tests/factory_helpers.py; sed -n 370,392p tests/factory_helpers.py; sed -n 320,380p tests/test_train.py
Exit: 0
Output:
        (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
        hashes = factory._tree_hashes(tree, "main")
        factory.snapshot_path(folder, 1).write_text(
            "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
        )
        (folder / "reviews" / "round-1").mkdir(parents=True)
        for role in REVIEWED:
            (folder / "reviews" / "round-1" / f"{role}.md").write_text(verdict(factory, role), "utf-8")
        return tree


    def _folder(tree: Path) -> Path:
        return tree / ".sdlc" / "work" / tree.name


    def _move(root: Path, n: int) -> None:
        """The base branch moves on, touching nothing a change does."""
        (root / f"elsewhere-{n}.txt").write_text("moved on\n", encoding="utf-8")
        _git(root, "add", f"elsewhere-{n}.txt")
        _git(root, "commit", "-q", "-m", f"main moves on, {n}")

### Call 39

Command:
    python3 - <<'EOF'
    p='tests/factory_helpers.py'
    s=open(p).read()
    old='''def _build_report(root: Path, n: int, *lines: str) -> None:
        folder = root / ".sdlc" / "work" / NAME / "build"
        folder.mkdir(parents=True, exist_ok=True)
        text = "Built slice 1.\\n" + "".join(lines) + EVIDENCE
        (folder / f"round-{n}.md").write_text(text, encoding="utf-8")
    '''
    new='''def _build_report(root: Path, n: int, *lines: str) -> None:
        folder = root / ".sdlc" / "work" / NAME / "build"
        folder.mkdir(parents=True, exist_ok=True)
        text = "Built slice 1.\\n" + "".join(lines) + EVIDENCE
        (folder / f"round-{n}.md").write_text(text, encoding="utf-8")
        _recorded(folder / f"round-{n}.md")


    def said_calls(text: str) -> list[dict]:
        """The calls a reply's `## Evidence` says its session ran: each `$ ` line, with the `exit:`
        typed after it before the next one (0 when none). What a test's stand-in session ran, given
        to `agent` as its stream's calls or written as the reply's record (`_recorded()`)."""
        lines = text.splitlines()
        if "## Evidence" not in [line.strip() for line in lines]:
            return []
        calls: list[dict] = []
        for line in lines[[line.strip() for line in lines].index("## Evidence") + 1 :]:
            if line.lstrip().startswith("$ "):
                calls.append({"command": line.strip()[2:], "exit": 0, "why": None, "output": ""})
            elif calls and (m := factory.EXIT_RE.match(line)):
                calls[-1]["exit"] = int(m.group(1))
        return calls


    def _recorded(reply: Path, text: str | None = None) -> None:
        """A vouched evidence record for the reply at `reply`, in a change's folder, written by
        `write_evidence_record()` from the calls the reply says it ran (`said_calls()`), as `agent`
        writes one from a real session: a reply filed by hand is judged on its record, since 280
        judges no reply without one. A reply that owes no record is left as it is."""
        folder = next(p for p in reply.parents if p.parent.name == "work")
        record = factory.evidence_record(folder, reply)
        if record is None:
            return
        root = folder.parents[2]
        if record.is_file():
            record.unlink()
        text = reply.read_text(encoding="utf-8") if text is None else text
        factory.write_evidence_record(root, folder, reply, "s-test", "build", said_calls(text))
    '''
    assert old in s
    s=s.replace(old,new)
    old='''    tail = EVIDENCE if role == "behaviour" else ""
        text = f"{verdict}\\n{body}\\n## Notes\\n\\nFine.\\n{tail}"
        (folder / f"{role}.md").write_text(text, encoding="utf-8")
    '''
    assert old in s
    s=s.replace(old,'''    tail = EVIDENCE if role == "behaviour" else ""
        text = f"{verdict}\\n{body}\\n## Notes\\n\\nFine.\\n{tail}"
        (folder / f"{role}.md").write_text(text, encoding="utf-8")
        if role == "behaviour":
            _recorded(folder / f"{role}.md")
    ''')
    open(p,'w').write(s)
    EOF
    grep -n "def _run\b\|def _run(" tests/factory_helpers.py
Exit: 0
Output:
    82:def _run(capsys, fn, *args) -> tuple[int, dict]:

### Call 40

Command:
    F=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-280-evidence-cleanup/bd36c781-4a5d-4e88-9088-f32767d29415/tasks/bdamdrzyr.output; for i in $(seq 110); do grep -q "^done" $F 2>/dev/null && break; sleep 5; done; cat $F; grep -E "^FAILED|^ERROR|passed|failed" /tmp/claude-280-check1.log | sed 's/ - .*//' | awk -F'::' '{print $1}' | sort | uniq -c
Exit: 0
Output:
    (Bash completed with no output)

### Call 41

Command:
    F=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-280-evidence-cleanup/bd36c781-4a5d-4e88-9088-f32767d29415/tasks/bdamdrzyr.output; for i in $(seq 110); do grep -q "^done" $F 2>/dev/null && break; sleep 5; done; cat $F; tail -5 /tmp/claude-280-check1.log
Exit: 0
Output:
    280-evidence-cleanup: waiting for a gate slot (1 of 1 in use)

### Call 42

Command:
    sed -n 2628,2700p tests/test_land.py; sed -n 2755,2860p tests/test_land.py
Exit: 0
Output:
        calls = _replies(monkeypatch, "Ran it again.\nVERDICT: CHANGES\n" + PASSED)
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
        assert code == 0, "a build round's mend leaves the landing's"
        assert calls[0][-2:] == ["--resume", "s-b"], "the reviewer resumed to put its verdict first"
        assert factory.mended(folder) == {("behaviour", 1)}, "and the landing's leaves the build's"
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "stop", "still disagreeing after its one mend"
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
        assert code == 1 and "not a mend for behaviour" in out["refusals"][0], out
        assert len(calls) == 1, "refused before any session"

        (reviews / "behaviour.md").write_text(
            "VERDICT: CHANGES\n- CHANGE: README.md:1: keep both\n\n## Evidence\n$ true\nexit: 0\n",
            encoding="utf-8",
        )
        # 111: an answer naming no change of the landing round says which round: land-1, not round 1.
        (reviews / "verified.md").write_text("- KEPT: behaviour: C9: made up\n", encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert any("C9, which no change of land-1 is" in p for p in out["problems"]), out
        assert not any("round 1" in p for p in out["problems"]), out

### Call 43

Command:
    git rm -q tests/test_evidence_headings.py && python3 - <<'EOF'
    import re
    def edit(p, f):
        s=open(p).read(); s2=f(s); assert s2!=s, p; open(p,'w').write(s2)
    def cut(s, start, end):
        i=s.index(start); j=s.index(end, i); return s[:i]+s[j:]
    # test_land
    def land(s):
        s=cut(s,'@pytest.mark.portable\ndef test_no_exit_is_not_a_read','# 119-ui-review-folders')
        s=cut(s,'# 119-ui-review-folders','def _landing(')
        s=s.replace('''# A command that is not a read, with its output and no exit: 123 moved it off `head`, which a
    # read showing its output now passes, so 109's tests still test a real missing exit.
    NO_EXIT''','''# A landing behaviour check filed with no evidence record (280), and one whose record shows its
    # command run (`_recorded()`).
    NO_EXIT''')
        return s
    edit('tests/test_land.py', land)
    edit('tests/test_factory_gate.py', lambda s: s.replace('    assert factory.is_read("ls <tmp>/pytest-of-<user>/x")\n',''))
    def depth(s):
        s=cut(s,'# 123 R1: what the script can tell changes nothing','FACTORY = ROOT')
        s=cut(s,'@pytest.mark.portable\ndef test_todays_stopped_commands_with_their_exits_read_clean','\n\n\n' if False else '@@@') if False else s
        return s
    edit('tests/test_factory_depth.py', depth)
    EOF
    grep -n "^def \|^@" tests/test_factory_depth.py | sed -n '/no_agent_prompt/,$p'
Exit: 0
Output:
    634:def test_an_answer_record_never_moves_the_runs_depth(tmp_path, capsys, monkeypatch, config):
    654:def _snap(root: Path, capsys, n: int) -> None:
    659:def _reviewed_round(root: Path, capsys, n: int, kept: list[str]) -> None:
    671:def _docs_run(
    687:def _docs_rework(root: Path, capsys, *paths: str, snap: bool = True) -> None:
    700:def test_a_light_run_whose_last_round_keeps_only_a_doc_edit_gets_one_more_round(tmp_path, capsys):
    709:@pytest.mark.parametrize(
    719:def test_a_light_run_whose_last_round_keeps_a_code_edit_exhausts(tmp_path, capsys, last):
    727:def test_a_full_run_s_last_round_never_gets_a_docs_round(tmp_path, capsys) -> None:
    736:def test_no_docs_round_when_light_rounds_equal_full_rounds(tmp_path, capsys) -> None:
    744:def test_the_docs_round_is_reviewed_by_the_docs_reviewer_alone(tmp_path, capsys) -> None:
    758:def test_the_docs_round_s_own_kept_change_exhausts(tmp_path, capsys) -> None:
    768:@pytest.mark.parametrize("snap", [True, False], ids=["strays", "no-snapshot"])
    769:def test_a_docs_round_that_strays_from_the_docs_turns_the_run_full(tmp_path, capsys, snap):
    779:def test_the_docs_round_is_gated(tmp_path, capsys) -> None:
    795:def test_the_docs_round_raises_the_limit_by_one(tmp_path, capsys) -> None:
    806:def test_a_light_run_with_its_docs_round_stays_within_max_runs(tmp_path) -> None:
    819:def test_the_docs_round_rework_prompt_names_only_doc_paths(tmp_path, capsys) -> None:
    836:def test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full(tmp_path, capsys):
    849:def test_readme_names_the_docs_round() -> None:

### Call 44

Command:
    sed -n 255,390p tests/test_factory_depth.py; grep -n "def _report" -A8 tests/test_factory_depth.py
Exit: 0
Output:
            ("exit: not run (blocked by the guard hook)", True),
            ("exit: 2x", True),
        ],
    )
    def test_an_exit_with_a_note_after_its_code_is_an_exit(
        tmp_path, capsys, exit_line: str, missing: bool
    ) -> None:
        """232: a behaviour check's `exit:` with a note after its code is read; one with no code
        still names the missing exit, since the code is what the evidence proves."""
        root = _change(tmp_path)
        _round(root, 1)
        reply = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "behaviour.md"
        reply.write_text(f"VERDICT: PASS\n\n## Evidence\n\n$ ./check.sh\n{exit_line}\n")
        out = _verdicts(root, capsys)
        named = [p for p in out["problems"] if "`./check.sh` has no `exit:`" in p]
        assert bool(named) is missing, out["problems"]
        assert (out["next"] == "stop") is missing, out


    def test_a_host_s_own_reviewers_are_kept_and_behaviour_is_one_it_can_name(tmp_path) -> None:

### Call 45

Command:
    python3 - <<'EOF'
    p='tests/test_factory_depth.py'
    s=open(p).read()
    def cut(s, start, end):
        i=s.index(start); j=s.index(end, i); return s[:i]+s[j:]
    i=s.index('@pytest.mark.parametrize(\n    "text, problem",')
    j=s.index('FACTORY = ROOT', i)
    s=s[:i]+'''def test_a_builder_report_without_its_record_stops_the_run(tmp_path, capsys) -> None:
        """280: a builder report with no evidence record stops the run naming the record, whatever
        exits it types."""
        root = _change(tmp_path)
        _report(root, 1, "Built.\\n\\n## Evidence\\n\\n$ ./check.sh\\n12 passed\\nexit: 0\\n")
        out = _verdicts(root, capsys)
        assert out["next"] == "stop"
        assert "build/round-1.md: it has no evidence record, build/round-1.evidence.md: no command it "\\
            "cites can be checked" in out["problems"], out["problems"]


    '''+s[j:]
    s=cut(s,'@pytest.mark.portable\ndef test_todays_stopped_commands_with_their_exits_read_clean','def test_only_the_newest_report_owes_evidence')
    s=cut(s,'@pytest.mark.parametrize(\n    "exit_line, missing",','def test_a_host_s_own_reviewers_are_kept')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format tests/test_factory_depth.py tests/test_evidence_record.py tests/factory_helpers.py tests/test_land.py >/dev/null; uv run --group dev pytest -q tests/test_factory_depth.py 2>&1 | tail -4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    =========================== short test summary info ============================
    FAILED tests/test_factory_depth.py::test_an_answer_record_never_moves_the_runs_depth[full]
    FAILED tests/test_factory_depth.py::test_an_answer_record_never_moves_the_runs_depth[light]
    2 failed, 63 passed in 33.56s
    [This command modified 1 file you've previously read: tests/test_factory_depth.py. Call Read before editing.]

### Call 46

Command:
    python3 - <<'EOF'
    p='tests/factory_helpers.py'
    s=open(p).read()
    old='''        return 0, ["Answered it.\\n" + EVIDENCE], None, None
    '''
    assert old in s
    s=s.replace(old,'''        reply = "Answered it.\\n" + EVIDENCE
            return 0, [reply], None, None, said_calls(reply)
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_depth.py -k answer_record 2>&1 | tail -1; tail -3 /tmp/claude-280-check1.log
Exit: 0
Output:
    2 passed, 63 deselected in 1.54s
    280-evidence-cleanup: waiting for a gate slot (1 of 1 in use)

### Call 47

Command:
    pkill -f "factory.py check 280" ; sleep 1; pgrep -fl "factory.py check 280" || echo stopped
Exit: 0
Output:
    stopped

### Call 48

Command:
    grep -l "## Evidence\|cmd_agent\|cmd_verdicts\|land_verdicts\|_build_report\|_review(" tests/*.py | tr '\n' ' '
Exit: 0
Output:
    tests/factory_helpers.py tests/conftest.py tests/test_autopilot.py tests/test_board.py tests/test_decision_alternatives.py tests/test_evidence_record.py tests/test_factory_depth.py tests/test_factory_docs.py tests/test_factory_gate.py tests

### Call 49

Command:
    grep -n "Evidence\|_claude\|evidence" tests/conftest.py tests/train_driver.py | head -30
Exit: 0
Output:
    tests/conftest.py:302:    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    tests/train_driver.py:9:It also holds the stand-in `claude` the loop's tests put on `PATH` (`fake_claude()`), which
    tests/train_driver.py:37:    """A reviewer's reply: its verdict, its changes, and `## Evidence` for a role that runs the
    tests/train_driver.py:40:    evidence = "\n## Evidence\n$ true\nexit: 0\n" if role in factory.RUNS_THE_CHANGE else ""
    tests/train_driver.py:41:    return "\n".join(lines) + "\n" + evidence
    tests/train_driver.py:252:        reply = "VERDICT: PASS\\n\\n## Evidence\\n$ true\\nexit: 0\\n"
    tests/train_driver.py:256:        reply = "Done.\\n\\n## Evidence\\n\\n$ true\\nexit: 0\\n"
    tests/train_driver.py:265:def fake_claude(tmp_path: Path, monkeypatch, plan: dict | None = None):

### Call 50

Command:
    sed -n 225,300p tests/train_driver.py; sed -n 285,320p tests/conftest.py
Exit: 0
Output:
        print(json.dumps({"type": "result", "is_error": code != 0, "result": reply, **figures}))
    sys.exit(code)
    """


    @pytest.fixture
    def claude(tmp_path: Path, monkeypatch):
        """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
        bin_dir = tmp_path / "claude-bin"
        bin_dir.mkdir()
        (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
        (bin_dir / "claude").chmod(0o755)
        log = tmp_path / "claude.jsonl"
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
        monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
        monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
        monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
        return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 51

Command:
    uv run --group dev pytest -q -n 6 tests/test_autopilot.py tests/test_board.py tests/test_decision_alternatives.py tests/test_evidence_record.py tests/test_factory_depth.py tests/test_factory_docs.py tests/test_factory_gate.py tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_factory_edits.py tests/test_factory_ui.py tests/test_factory_park.py tests/test_findings.py tests/test_modules.py tests/test_land.py tests/test_prompts.py tests/test_preflight.py tests/test_records_ledger.py tests/test_setup_lifecycle.py tests/test_skills.py tests/test_ship_rounds.py tests/test_train.py tests/test_factory_seed.py tests/test_hand_gate.py > /tmp/claude-280-run2.log 2>&1; grep -E "^FAILED|^ERROR" /tmp/claude-280-run2.log | sed 's/ - .*//' | sort; tail -1 /tmp/claude-280-run2.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bdids4duh. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-280-evidence-cleanup/bd36c781-4a5d-4e88-9088-f32767d29415/tasks/bdids4duh.output

### Call 52

Command:
    sed -n 338,356p plugins/factory/README.md; grep -rn "old rules\|is_read\|read_evidence\|fall back\|falls back" plugins/factory/README.md plugins/factory/agents plugins/factory/prompts docs AGENTS.md | grep -iv "drift\|tracker" | head
Exit: 0
Output:
      is still open at a line's end reads on through the lines after it, as the shell would.
      A citation led by `! ` expects the command after it to exit non-zero, run bare or negated, so a
      check that something is gone (`! git grep -n "<old name>" -- docs`) passes when nothing matches
      and fails while a match remains; one never run still fails.
      A reply with no record the script can trust (one
      filed before this rule, or whose record couldn't be written) is judged by the old rules: each
      command with its `exit:`, but a read that shows its output (`is_read()`). A verdict or decision that
      follows prose is read where it stands (`opening()`). A reply without its evidence, or holding
      answers the script can't read (verdict or decision lines that disagree, none of them first, or
      an arbiter's answers in another shape), goes back to the agent that wrote it once a round, a
      landing round included, and its new reply is written over the old; a second stops the run.
      `agent` files the last of a session's replies that holds its answer, so a background task's
      notice answered after a verdict never replaces it. The gate
      itself is the script's, so "the gate passes" is never taken on an agent's word.
    - **Depth follows risk.** With `[review] sensitive` set in the base branch's
      `.sdlc/config.toml`, a diff touching none of those paths runs the light depth (`[light]` below);
    plugins/factory/README.md:346:  filed before this rule, or whose record couldn't be written) is judged by the old rules: each
    plugins/factory/README.md:347:  command with its `exit:`, but a read that shows its output (`is_read()`). A verdict or decision that
    AGENTS.md:373:never the reply's own `exit:` lines; with no record it can trust, `read_evidence()`'s old rules
    AGENTS.md:374:apply (`is_read()`); a reply whose evidence fails, holding verdict or decision lines that disagree,

### Call 53

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    old='''  A reply with no record the script can trust (one
      filed before this rule, or whose record couldn't be written) is judged by the old rules: each
      command with its `exit:`, but a read that shows its output (`is_read()`). A verdict or decision that
      follows prose'''
    assert old in s
    s=s.replace(old,'''  A reply with no record the script can trust (none there, one it didn't write, or one whose
      latest run couldn't be written, which `agent` notes in `runs/unrecorded`) is never judged on
      its own lines: its evidence is a problem naming the record. A verdict or decision that
      follows prose''')
    open(p,'w').write(s)
    p='AGENTS.md'
    s=open(p).read()
    old='''never the reply's own `exit:` lines; with no record it can trust, `read_evidence()`'s old rules
    apply (`is_read()`); a reply whose evidence fails,'''
    assert old in s
    s=s.replace(old,'''never the reply's own `exit:` lines; with no record it can trust, or one whose latest run couldn't
    be written (`runs/unrecorded`, `unrecorded()`), its evidence fails; a reply whose evidence fails,''')
    open(p,'w').write(s)
    EOF
    sed -n 368,380p AGENTS.md
Exit: 0
Output:
    exiting the base branch's `[park] exit` parks the change on the resource it names until a retry,
    with a deadline from the base branch alone, past which it stops; `STEPS` and the factory README's
    table bound every step. A builder report and a behaviour check end with `## Evidence`, citing
    the commands their claims rest on, which `evidence_problems()` alone judges against the record
    `agent` writes from the session's own stream (`session_calls()`, `build/*.evidence.md`, vouched),
    never the reply's own `exit:` lines; with no record it can trust, or one whose latest run couldn't
    be written (`runs/unrecorded`, `unrecorded()`), its evidence fails; a reply whose evidence fails, holding verdict or decision lines that disagree,
    none of them first (`opening()`, `preamble()`, `decision_preamble()`), a READY decision that leaves
    an open default it may not carry to the landing (`uncarried()`), an ESCALATE with no reason the
    script reads (`NO_REASON`, `unreasoned()`; a `- ESCALATED:` line in one pair of backticks is read
    unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned), or a `verified.md` the
    script can't read, is the one stop a run mends, once a round for each role, a landing round counting
    as its own (`agent --task mend` or `--task land-mend`, recorded in `runs/mended`). No agent but the

### Call 54

Command:
    python3 - <<'EOF'
    p='AGENTS.md'
    s=open(p).read()
    old='''never the reply's own `exit:` lines; with no record it can trust, or one whose latest run couldn't
    be written (`runs/unrecorded`, `unrecorded()`), its evidence fails; a reply whose evidence fails, holding verdict or decision lines that disagree,
    none of them first'''
    new='''never the reply's own `exit:` lines; with no record it can trust, or one whose latest run couldn't
    be written (`runs/unrecorded`, `unrecorded()`), its evidence fails; a reply whose evidence fails,
    holding verdict or decision lines that disagree, none of them first'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    awk 'length > 100 {print FILENAME": "FNR}' AGENTS.md plugins/factory/README.md
Exit: 0
Output:
    plugins/factory/README.md: 443
    plugins/factory/README.md: 444
    plugins/factory/README.md: 445
    plugins/factory/README.md: 446
    plugins/factory/README.md: 447
    plugins/factory/README.md: 449
    plugins/factory/README.md: 522
    plugins/factory/README.md: 672
    plugins/factory/README.md: 743
    plugins/factory/README.md: 767
    plugins/factory/README.md: 795
    plugins/factory/README.md: 797
    plugins/factory/README.md: 798
    plugins/factory/README.md: 799
    plugins/factory/README.md: 800
    plugins/factory/README.md: 823
    plugins/factory/README.md: 827
    plugins/factory/README.md: 830
    plugins/factory/README.md: 844
    plugins/factory/README.md: 849

### Call 55

Command:
    sed -n 375p AGENTS.md | wc -m; git show HEAD:AGENTS.md | awk 'length > 100 {print FNR}'
Exit: 0
Output:
         149
    12

### Call 56

Command:
    sed -n 372,378p AGENTS.md
Exit: 0
Output:
    `agent` writes from the session's own stream (`session_calls()`, `build/*.evidence.md`, vouched),
    never the reply's own `exit:` lines; with no record it can trust, or one whose latest run couldn't
    be written (`runs/unrecorded`, `unrecorded()`), its evidence fails; a reply whose evidence fails,
    holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`, `decision_preamble()`), a READY decision that leaves
    an open default it may not carry to the landing (`uncarried()`), an ESCALATE with no reason the
    script reads (`NO_REASON`, `unreasoned()`; a `- ESCALATED:` line in one pair of backticks is read
    unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned), or a `verified.md` the

### Call 57

Command:
    sed -n 374,378p AGENTS.md
Exit: 0
Output:
    be written (`runs/unrecorded`, `unrecorded()`), its evidence fails; a reply whose evidence fails,
    holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
    `decision_preamble()`), a READY decision that leaves an open default it may not carry to the landing (`uncarried()`), an ESCALATE with no reason the
    script reads (`NO_REASON`, `unreasoned()`; a `- ESCALATED:` line in one pair of backticks is read
    unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned), or a `verified.md` the

### Call 58

Command:
    sed -n 375,379p AGENTS.md; awk 'length > 100 {print FNR}' AGENTS.md
Exit: 0
Output:
    holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
    `decision_preamble()`), a READY decision that leaves an open default it may not carry to the
    landing (`uncarried()`), an ESCALATE with no reason the script reads (`NO_REASON`, `unreasoned()`; a `- ESCALATED:` line in one pair of backticks is read
    unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned), or a `verified.md` the
    script can't read, is the one stop a run mends, once a round for each role, a landing round counting
    12
    377

### Call 59

Command:
    F=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-280-evidence-cleanup/bd36c781-4a5d-4e88-9088-f32767d29415/tasks/bdids4duh.output; for i in $(seq 110); do test -s $F && break; sleep 5; done; cat $F
Exit: 0
Output:
    (Bash completed with no output)

### Call 60

Command:
    F=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-280-evidence-cleanup/bd36c781-4a5d-4e88-9088-f32767d29415/tasks/bdids4duh.output; for i in $(seq 110); do test -s $F && break; sleep 5; done; cat $F; tail -c 300 /tmp/claude-280-run2.log
Exit: 0
Output:
    FAILED tests/test_train.py::test_a_stopped_train_puts_every_unlanded_change_back
    FAILED tests/test_train.py::test_a_stopped_trains_rows_name_it
    FAILED tests/test_train.py::test_a_train_conflict_goes_to_the_resolver_with_every_change
    FAILED tests/test_train.py::test_a_train_of_three_lands_as_three_closes
    FAILED tests/test_train.py::test_a_train_resolution_is_reviewed_before_it_closes
    FAILED tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes
    FAILED tests/test_train.py::test_a_train_stacks_each_change_on_the_one_before
    FAILED tests/test_train.py::test_a_waiting_change_records_what_it_waits_on
    FAILED tests/test_train.py::test_an_ejection_is_recorded_and_amended_in
    FAILED tests/test_train.py::test_an_ejection_that_cant_be_recorded_still_ejects
    FAILED tests/test_train.py::test_each_landed_change_records_its_place_in_the_train
    FAILED tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change
    43 failed, 2371 passed, 30 skipped in 601.53s (0:10:01)

    [exited with code 0]
    ]
    FAILED tests/test_train.py::test_an_ejection_is_recorded_and_amended_in - Ass...
    FAILED tests/test_train.py::test_a_stopped_trains_rows_name_it - AssertionErr...
    FAILED tests/test_train.py::test_an_ejection_that_cant_be_recorded_still_ejects
    43 failed, 2371 passed, 30 skipped in 601.53s (0:10:01)

### Call 61

Command:
    grep -E "^FAILED|^ERROR" /tmp/claude-280-run2.log | sed 's/ - .*//' | head -12; cd <path-to-clone>/.claude/worktrees/280-evidence-cleanup && uv run --group dev pytest -q tests/test_records_ledger.py -x 2>&1 | grep -E "^E " | head -10
Exit: 0
Output:
    FAILED tests/test_land.py::test_a_batch_lands_in_order_and_a_conflict_is_resolved_reviewed_and_closed
    FAILED tests/test_factory_loop.py::test_a_rework_round_an_answer_adds_to_reviews_in_full
    FAILED tests/test_factory_loop.py::test_a_restart_round_reviews_in_full
    FAILED tests/test_factory_loop.py::test_an_answer_round_starting_a_restart_reviews_in_full
    FAILED tests/test_land.py::test_a_batch_with_checks_a_note_and_an_irreversible_path_lands_through_factory_alone
    FAILED tests/test_train.py::test_a_modify_delete_conflict_reaches_the_resolver_and_lands[DU]
    FAILED tests/test_land.py::test_a_landing_resolution_counts_until_its_review_passes
    FAILED tests/test_train.py::test_a_train_stacks_each_change_on_the_one_before
    FAILED tests/test_train.py::test_each_landed_change_records_its_place_in_the_train
    FAILED tests/test_train.py::test_a_waiting_change_records_what_it_waits_on
    FAILED tests/test_train.py::test_a_staged_modify_delete_resolution_lands[edited-UD]
    FAILED tests/test_land.py::test_a_landing_verdict_that_disagrees_is_mended
    E       AssertionError: assert [{'change': '...e4f02df592b'}] == [{'change': '...e4f02df592b'}]
    E
    E         At index 0 diff: {'change': '008-reopen-drafts', 'record': 'build/round-1.evidence.md', 'sha256': 'bc6ae56fefa184b6c290bed6bba4371b631858e5e12c3a47ea7d1bf3422f4f70'} != {'change': '008-reopen-drafts', 'record': 'build/round-1.gate
    E         Left contains one more item: {'change': '008-reopen-drafts', 'record': 'build/round-1.gate.md', 'sha256': 'e64e211d89963bac21a364626432a0d74747b349779be1b018fdee4f02df592b'}
    E         Use -v to get more diff

### Call 62

Command:
    grep -n "def test_gate_vouches_for_its_record\|def test_no_writer_appends_to_an_unvouched_record" -A30 tests/test_records_ledger.py | grep -n "ledger\|_build_report\|lines\|assert" | head -30; grep -n "def _ledger" -A8 tests/test_records_ledger.py
Exit: 0
Output:
    25:73-    another change's folder, or at another record path, are unvouched; a missing ledger, or one
    26:74-    with a garbled line, vouches nothing more than its whole lines say."""
    29:77-    _build_report(root, 1)
    35:135-    nothing runs (the marker is never left), the record is unchanged and the ledger holds no line
    40:140-    _build_report(root, 1)
    47:147-    assert (
    51:151-    assert "remove it" in out["refusals"][0]
    52:152-    assert not marker.exists(), "nothing ran"
    53:153-    assert record.read_text(encoding="utf-8") == forged
    54:154-    assert _rows(root) == []
    56:156-    assert _gate(root, capsys)[0] == 0 and marker.exists(), "once removed, it runs"
    29:def _ledger(root: Path) -> Path:
    30-    return Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")) / (
    31-        factory.RECORDS_LEDGER
    32-    )
    33-
    34-
    35-def _rows(root: Path) -> list[dict]:
    36-    path = _ledger(root)
    37-    if not path.is_file():

### Call 63

Command:
    sed -n 35,46p tests/test_records_ledger.py; grep -n "_rows(" tests/test_records_ledger.py
Exit: 0
Output:
    def _rows(root: Path) -> list[dict]:
        path = _ledger(root)
        if not path.is_file():
            return []
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


    def _digest(path: Path) -> str:
        return factory._record_digest(path.read_text(encoding="utf-8"))


    # ---------------------------------------------------------------- R1: the script vouches
    35:def _rows(root: Path) -> list[dict]:
    59:    rows = _rows(root)
    154:    assert _rows(root) == []
    168:    rows = _rows(root)
    178:    assert _rows(root) == rows, "nothing vouched"
    208:    rows = _rows(root)

### Call 64

Command:
    sed -n 1,28p tests/test_records_ledger.py
Exit: 0
Output:
    """

    from __future__ import annotations

    import json
    import subprocess
    import sys
    from pathlib import Path

    import pytest
    from factory_helpers import (
        NAME,
        _build_report,
        _change,
        _gate,
        _gate_config,
        _git,
        factory,
        sdlc,
    )

### Call 65

Command:
    python3 - <<'EOF'
    p='tests/test_records_ledger.py'
    s=open(p).read()
    old='''def _rows(root: Path) -> list[dict]:
        path = _ledger(root)
        if not path.is_file():
            return []
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    '''
    assert old in s
    s=s.replace(old,'''def _rows(root: Path) -> list[dict]:
        """The ledger's rows but for evidence records, which `_build_report()` writes for its report
        (280): what these tests count is the gate's."""
        path = _ledger(root)
        if not path.is_file():
            return []
        rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
        return [row for row in rows if not row["record"].endswith(".evidence.md")]
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_records_ledger.py 2>&1 | tail -1; uv run --group dev pytest -q tests/test_factory_loop.py -k "restart_round_reviews_in_full" 2>&1 | grep -E "^E " | head -8
Exit: 0
Output:
    7 passed in 2.39s
    E       AssertionError: assert ('stop', None) == ('review', 4)
    E
    E         At index 0 diff: 'stop' != 'review'
    E         Use -v to get more diff

### Call 66

Command:
    grep -n "def test_a_restart_round_reviews_in_full" -B2 -A30 tests/test_factory_loop.py | grep -n "write_text\|_claude\|_build_report\|round-" | head; 
Exit: 0
Output:
    9:2045-    _build_report(root, 4)
    10:2046-    (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
    11:2047-    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered."], None, None))
    13:2049-    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")

### Call 67

Command:
    grep -n "def _restart_reviewed\|def _upgraded\|def _restarted\|def test_a_restart_round_reviews_in_full" tests/test_factory_loop.py; grep -n "def test_a_restart_round_reviews_in_full" -A25 tests/test_factory_loop.py
Exit: 0
Output:
    2045-    _build_report(root, 4)
    2046-    (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
    2047-    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered."], None, None))
    2048-    (folder / "runs").mkdir(exist_ok=True)
    2049-    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    2050-    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    2051-    assert code == 0 and out["answered"] is False, out
    2052-    out = _verdicts(root, capsys)
    2053-    assert (out["next"], out["round"]) == ("review", 4)
    2054-    assert out["missing"] == out["reviewers"] and "security" in out["missing"]
    2055-
    2056-
    2057-def test_a_narrowed_round_completes_on_its_own_list(tmp_path, capsys, monkeypatch) -> None:
    2058-    """257 R7: once its narrowed reviewers filed, the round is complete: all PASS is `approve`, a
    2059-    CHANGES `arbitrate`, never a review asking security."""
    2060-    root = _change(tmp_path)
    2061-    _answered_round(root, capsys, monkeypatch, "src/b.py")
    2062-    for role in ("code", "test", "behaviour", "docs"):
    2063-        _review(root, 2, role, "VERDICT: PASS")
    2064-    out = _verdicts(root, capsys)

### Call 68

Command:
    grep -n "_claude\"" tests/test_factory_loop.py
Exit: 0
Output:
    1751:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered."], None, None))
    2030:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered."], None, None))
    2047:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered."], None, None))
    2140:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [reply], None, None))

### Call 69

Command:
    sed -i '' 's/lambda argv, cwd: (0, \["Answered."\], None, None))/lambda argv, cwd: (0, ["Answered."], None, None, []))/' tests/test_factory_loop.py && sed -n 2130,2142p tests/test_factory_loop.py && uv run --group dev pytest -q tests/test_factory_loop.py -k "restart_round_reviews_in_full or an_answer_adds_to_reviews_in_full or answer_round_starting_a_restart" 2>&1 | tail -1
Exit: 0
Output:
        `first`, so it is no settled round of this run: the whole list."""
        root = _change(tmp_path, 2, "test")
        folder = _escalated(root)
        code, out = _restart(root, capsys)
        assert code == 0, out
        _run(capsys, factory.cmd_snapshot, root, "008", 3)
        (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
        reply = "Answered it.\n" + EVIDENCE
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [reply], None, None))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
        assert code == 0 and out["answered"] is True, out
    1 failed, 2 passed, 136 deselected in 1.84s
    [This command modified 1 file you've previously read: tests/test_factory_loop.py. Call Read before editing.]

### Call 70

Command:
    sed -i '' 's/lambda argv, cwd: (0, \[reply\], None, None))/lambda argv, cwd: (0, [reply], None, None, said_calls(reply)))/' tests/test_factory_loop.py && grep -n "^from factory_helpers import" -A3 tests/test_factory_loop.py | head -5
Exit: 0
Output:
    16:from factory_helpers import (
    17-    ANSWER_LEDGER,
    18-    EVIDENCE,
    19-    FULL,
    [This command modified 1 file you've previously read: tests/test_factory_loop.py. Call Read before editing.]

### Call 71

Command:
    sed -n 16,45p tests/test_factory_loop.py | grep -n ")" | head -2
Exit: 0
Output:
    (Bash completed with no output)

### Call 72

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "restart or answer" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_land.py::test_a_landing_verdict_that_disagrees_is_mended 2>&1 | grep -E "^E " | head -5
Exit: 0
Output:
    38 passed, 101 deselected in 14.70s
    E       AssertionError: {'change': '001-mended', 'round': 1, 'reviews': {'behaviour': {'verdict': 'PASS', 'changes': []}}, 'missing': [], ...}
    E       assert ('mend' == 'pass'
    E
    E         - pass
    E         + mend)

### Call 73

Command:
    grep -n "behaviour.md\|land-[0-9].md\|f\"{role}.md\"\|_claude\"\|def _replies\|def _verdict\|round-1.md" tests/test_land.py tests/test_train.py | head -60
Exit: 0
Output:
    tests/test_land.py:2868:    (folder / "reviews" / "round-1" / "behaviour.md").write_text(
    tests/test_land.py:2883:    (land / "behaviour.md").write_text(
    tests/test_land.py:3077:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: started.append(argv))
    tests/test_land.py:3105:    monkeypatch.setattr(factory, "_claude", _builder_edits(tree, captured))
    tests/test_land.py:3107:    assert (code, out["to"]) == (0, f".sdlc/work/{tree.name}/build/land-1.md"), out
    tests/test_land.py:3132:        (folder / "reviews" / "land-1" / f"{role}.md").write_text(_verdict(role), encoding="utf-8")
    tests/test_land.py:3164:    monkeypatch.setattr(factory, "_claude", fake)
    tests/test_land.py:3212:    reply = folder / "reviews" / "land-1" / "behaviour.md"
    tests/test_land.py:3224:    report = folder / "build" / "land-1.md"
    tests/test_land.py:3255:    (folder / "build" / "land-1.md").write_text(MADE_REPORT, encoding="utf-8")
    tests/test_train.py:359:    (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
    tests/test_train.py:366:        (folder / "reviews" / "round-1" / f"{role}.md").write_text(verdict(factory, role), "utf-8")
    tests/test_train.py:455:        (folder / "reviews" / f"land-{n}" / f"{role}.md").write_text(text, encoding="utf-8")
    tests/test_train.py:794:        (folder / "reviews" / f"land-{n}" / f"{role}.md").write_text(text, encoding="utf-8")
    tests/test_train.py:797:        (folder / "reviews" / f"land-{n}" / f"{role}.md").write_text(unreadable, encoding="utf-8")
    tests/test_train.py:872:    assert target == folder / "build" / "land-1.md" and append is False
    tests/test_train.py:891:    monkeypatch.setattr(factory, "_claude", fake)
    tests/test_train.py:957:        factory, "_claude", lambda argv, cwd: calls.append(argv) or (1, "", "x", None)
    tests/test_train.py:1613:                  "reviews/land-1/behaviour.md")  # fmt: skip
    tests/test_train.py:2215:            (land / "behaviour.md").write_text(verdict(factory, "behaviour"), encoding="utf-8")

### Call 74

Command:
    grep -n "^def evidence_record" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
    2096:def evidence_record(folder: Path, target: Path) -> Path | None:
    2097-    """The evidence record of the reply at `target` in change `folder`: `build/<kind>-<n>.md`'s is
    2098-    `build/<kind>-<n>.evidence.md`, `reviews/<kind>-<n>/<role>.md`'s is
    2099-    `build/<kind>-<n>.<role>.evidence.md` for a role that runs the change, `<kind>` `round` or
    2100-    `land`. None for any other file."""
    2101-    m = REPLY_RE.match(target.relative_to(folder).as_posix())
    2102-    if not m or (m.group(1) == "build") == bool(m.group(4)):
    2103-        return None
    2104-    if m.group(4) and m.group(4) not in RUNS_THE_CHANGE:
    2105-        return None
    2106-    role = f".{m.group(4)}" if m.group(4) else ""
    2107-    return folder / "build" / f"{m.group(2)}-{m.group(3)}{role}.evidence.md"
    2108-

### Call 75

Command:
    sed -n 1,40p tests/test_land.py | grep -n "import\|^    _\|factory" ; sed -n 236,244p tests/test_land.py; sed -n 762,772p tests/test_land.py; sed -n 1440,1480p tests/test_land.py
Exit: 0
Output:
        reviews.mkdir(parents=True)
        marker = folder / "runs" / "land-resolved"
        marker.parent.mkdir(exist_ok=True)
        marker.write_text("land-1\nREADME.md\n", encoding="utf-8")
        cfg = factory.load_config(tree)[0]
        said = "a conflict was resolved while landing"

        def asks() -> bool:
            return said in factory.landing.land_signals(folder, tree, "READY", cfg)[0]

        assert asks(), "before any review"
        code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
        assert (code, out["verdict"]) == (0, "PASS"), out
        roles = factory.landing.land_verdict(tree, folder, cfg, 1)["missing"]
        assert len(roles) > 1, roles
        for role in roles[1:]:
            (reviews / f"{role}.md").write_text(_verdict(role), encoding="utf-8")
        assert asks(), f"while {roles[0]} is missing"
        (reviews / f"{roles[0]}.md").write_text(
            _verdict(roles[0], "CHANGES", ("README.md:1: keep both",)), encoding="utf-8"

### Call 76

Command:
    cat > /tmp/claude-280-insert.py <<'EOF'
    import re, sys
    TARGET = re.compile(r'(behaviour\.md"|f"\{role\}\.md"|f"\{roles\[0\]\}\.md"|"land-1\.md"|f"land-\{n\}\.md")\)?$')
    for p in sys.argv[1:]:
        lines = open(p).read().split("\n")
        out, i, n = [], 0, 0
        while i < len(lines):
            line = lines[i]
            m = re.match(r'^(\s*)(.*?)\.write_text\(', line)
            if m and not line.lstrip().startswith(("#", "def ", "return")) and "=" not in line.split(".write_text(")[0].replace("==", ""):
                expr = m.group(2)
                if TARGET.search(expr) and ("reviews" in expr or "land" in expr or "build" in expr or "reply" in expr):
                    depth, j = 0, i
                    while True:
                        depth += lines[j].count("(") - lines[j].count(")")
                        if depth <= 0:
                            break
                        j += 1
                    out.extend(lines[i:j + 1])
                    target = expr
                    if target.startswith("(") and target.endswith(")"):
                        target = target[1:-1]
                    out.append(f"{m.group(1)}_recorded({target})")
                    n += 1
                    i = j + 1
                    continue
            out.append(line)
            i += 1
        open(p, "w").write("\n".join(out))
        print(p, n)
    EOF
    python3 /tmp/claude-280-insert.py tests/test_land.py tests/test_train.py && git diff -U1 tests/test_land.py tests/test_train.py | grep "^[+-]" | grep -v "^+++\|^---" | head -80
Exit: 0
Output:
    -
    -
    +    _recorded(reviews / "behaviour.md")
    +    _recorded(reviews / "behaviour.md")
    +    _recorded(reviews / "behaviour.md")
    +    _recorded(reviews / "behaviour.md")
    +    _recorded(reviews / "behaviour.md")
    +    _recorded(_folder(tree) / "reviews" / "land-1" / "behaviour.md")
    +    _recorded(reviews / "behaviour.md")
    +    _recorded(reviews / "behaviour.md")
    +    _recorded(folder / "reviews" / f"land-{n}" / "behaviour.md")
    +    _recorded(folder / "reviews" / "round-1" / "behaviour.md")
    +    _recorded(land / "behaviour.md")
    +        _recorded(folder / "reviews" / "land-1" / f"{role}.md")
    +    _recorded(folder / "build" / "land-1.md")
    +        _recorded(folder / "reviews" / "round-1" / f"{role}.md")
    +        _recorded(folder / "reviews" / f"land-{n}" / f"{role}.md")
    +        _recorded(folder / "reviews" / f"land-{n}" / f"{role}.md")
    +        _recorded(folder / "reviews" / f"land-{n}" / f"{role}.md")
    +            _recorded(land / "behaviour.md")

### Call 77

Command:
    python3 - <<'EOF'
    import re
    p='tests/test_land.py'
    lines=open(p).read().split("\n")
    out=[]
    for i,l in enumerate(lines):
        if l.strip().startswith("_recorded(") and "NO_EXIT" in lines[i-1]:
            continue
        out.append(l)
    s="\n".join(out)
    s=s.replace("from train_driver import drive_train\n","from factory_helpers import _recorded\nfrom train_driver import drive_train\n",1)
    open(p,'w').write(s)
    EOF
    grep -n "^from\|^import" tests/test_train.py | head; grep -n "NO_EXIT" -A1 tests/test_land.py | grep _recorded
Exit: 0
Output:
    11:from __future__ import annotations
    13:import contextlib
    14:import importlib.util
    15:import inspect
    16:import json
    17:import os
    18:import re
    19:import shutil
    20:import signal
    21:import subprocess

### Call 78

Command:
    sed -n 22,40p tests/test_train.py | grep -n "^from\|^import"
Exit: 0
Output:
    1:import sys
    2:import threading
    3:import time
    4:from pathlib import Path
    6:import pytest
    7:from train_driver import DRIVER_STEPS, asked, drive_train, fake_claude, verdict, verified
    8:from uv_run import uv_script

### Call 79

Command:
    sed -i '' 's/^from train_driver import DRIVER_STEPS, asked, drive_train, fake_claude, verdict, verified$/from factory_helpers import _recorded\nfrom train_driver import DRIVER_STEPS, asked, drive_train, fake_claude, verdict, verified/' tests/test_train.py && uv run --group dev ruff check tests/test_land.py tests/test_train.py && uv run --group dev ruff format tests/test_land.py tests/test_train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files left unchanged
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 80

Command:
    grep -n "return 0, \[\|return 0, \"" tests/test_land.py tests/test_train.py; grep -n "def _builder_edits" -A16 tests/test_land.py | grep -n return
Exit: 0
Output:
    tests/test_land.py:2667:        return 0, [reply], None, figures
    tests/test_land.py:3067:        return 0, ["Kept TWO.\n\n## Evidence\n$ true\nexit: 0\n"], None, None
    tests/test_land.py:3178:        return 0, ["Kept TWO.\n\n## Evidence\n$ true\nexit: 0\n"], None, None
    tests/test_train.py:894:        return 0, "Kept both lines.\n\n## Evidence\n\n$ true\nexit: 0\n", None, figures
    7:3067-        return 0, ["Kept TWO.\n\n## Evidence\n$ true\nexit: 0\n"], None, None
    9:3069-    return fake

### Call 81

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    s=s.replace("        return 0, [reply], None, figures\n","        return 0, [reply], None, figures, said_calls(reply)\n",1)
    s=s.replace('''        return 0, ["Kept TWO.\\n\\n## Evidence\\n$ true\\nexit: 0\\n"], None, None\n''','''        reply = "Kept TWO.\\n\\n## Evidence\\n$ true\\nexit: 0\\n"\n        return 0, [reply], None, None, said_calls(reply)\n''')
    s=s.replace("from factory_helpers import _recorded\n","from factory_helpers import _recorded, said_calls\n")
    open(p,'w').write(s)
    p='tests/test_train.py'
    s=open(p).read()
    old='        return 0, "Kept both lines.\\n\\n## Evidence\\n\\n$ true\\nexit: 0\\n", None, figures\n'
    assert old in s
    s=s.replace(old,'''        reply = "Kept both lines.\\n\\n## Evidence\\n\\n$ true\\nexit: 0\\n"\n        return 0, reply, None, figures, said_calls(reply)\n''')
    s=s.replace("from factory_helpers import _recorded\n","from factory_helpers import _recorded, said_calls\n")
    open(p,'w').write(s)
    EOF
    git diff --stat tests/
Exit: 0
Output:
     tests/factory_helpers.py      |  38 +++++++-
     tests/test_evidence_record.py | 115 ++++++++++++++++-------
     tests/test_factory_depth.py   | 213 ++----------------------------------------
     tests/test_factory_gate.py    |   1 -
     tests/test_factory_loop.py    |   9 +-
     tests/test_land.py            |  82 ++++++----------
     tests/test_records_ledger.py  |   5 +-
     tests/test_train.py           |   9 +-
     8 files changed, 167 insertions(+), 305 deletions(-)

### Call 82

Command:
    grep -E "^FAILED" /tmp/claude-280-run2.log | sed 's/^FAILED //; s/ - .*//' | grep -E "test_land|test_train" | sort -u > /tmp/claude-280-ids.txt; wc -l < /tmp/claude-280-ids.txt; uv run --group dev pytest -q -n 6 $(cat /tmp/claude-280-ids.txt) tests/test_land.py -k "exit or mend or verdict" 2>&1 | grep -E "^FAILED|passed|failed" | sed 's/ - .*//'
Exit: 0
Output:
          38
    FAILED tests/test_train.py::test_an_ejection_is_recorded_and_amended_in
    1 failed, 11 passed in 70.31s (0:01:10)

### Call 83

Command:
    uv run --group dev pytest -q -n 6 $(cat /tmp/claude-280-ids.txt) 2>&1 | grep -E "^FAILED|passed|failed" | sed 's/ - .*//'
Exit: 0
Output:
    FAILED tests/test_train.py::test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh
    FAILED tests/test_train.py::test_a_staged_modify_delete_resolution_lands[edited-DU]
    FAILED tests/test_train.py::test_a_staged_modify_delete_resolution_lands[edited-UD]
    FAILED tests/test_train.py::test_a_rerun_resumes_the_train_and_a_second_refuses
    FAILED tests/test_train.py::test_a_red_tip_ejects_the_change_at_fault
    FAILED tests/test_train.py::test_a_move_mid_train_re_stacks_the_rest_and_counts_once
    FAILED tests/test_train.py::test_a_train_conflict_goes_to_the_resolver_with_every_change
    FAILED tests/test_train.py::test_a_staged_modify_delete_resolution_lands[staged-DU]
    FAILED tests/test_train.py::test_a_stopped_trains_rows_name_it
    FAILED tests/test_train.py::test_a_staged_modify_delete_resolution_lands[staged-UD]
    FAILED tests/test_train.py::test_a_stopped_train_puts_every_unlanded_change_back
    FAILED tests/test_train.py::test_a_train_of_three_lands_as_three_closes
    FAILED tests/test_train.py::test_a_train_resolution_is_reviewed_before_it_closes
    FAILED tests/test_train.py::test_a_train_stacks_each_change_on_the_one_before
    FAILED tests/test_train.py::test_a_waiting_change_records_what_it_waits_on
    FAILED tests/test_train.py::test_an_ejection_is_recorded_and_amended_in
    FAILED tests/test_train.py::test_an_ejection_that_cant_be_recorded_still_ejects
    FAILED tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change
    FAILED tests/test_train.py::test_each_landed_change_records_its_place_in_the_train
    25 failed, 13 passed in 144.56s (0:02:24)

### Call 84

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_train_stacks_each_change_on_the_one_before 2>&1 | grep -E "^E |evidence|record" | head -15
Exit: 0
Output:
    E           AssertionError: 2 on 1
    E           assert 'cc47760f9921...6d1c7411bd537' == '7f3466969d57...91aa9a8541052'
    E
    E             - 7f3466969d57fd93b0bc7f642ac91aa9a8541052
    E             + cc47760f99216e29bb6a598e9e46d1c7411bd537

### Call 85

Command:
    grep -n "def test_a_train_stacks_each_change_on_the_one_before" -A30 tests/test_train.py | head -45
Exit: 0
Output:
    497-        assert _git(trees[k], "rev-parse", "HEAD^") == heads[k - 1], f"{k + 1} on {k}"
    498-        own = _git(trees[k], "rev-list", f"main..{trees[k].name}").splitlines()
    499-        assert own == list(reversed(heads[: k + 1])), "exactly changes 1..k, one commit each"
    500-        dirty = _git(trees[k], "status", "--porcelain").splitlines()
    501-        assert all(f".sdlc/work/{trees[k].name}/" in d for d in dirty), (
    502-            "only the folder's records are uncommitted, for the close to amend in; nothing stashed"
    503-        )
    504-    stacked = readings[-1]["changes"]
    505-    assert [stacked[t.name]["stacked"] for t in trees] == heads
    506-    assert all(stacked[t.name]["pre"] != stacked[t.name]["stacked"] for t in trees[1:])
    507-    assert stacked[trees[0].name]["pre"] == heads[0], "the first change didn't move"
    508-    assert "merge" not in " ".join(_git(root, "reflog", "--format=%gs").splitlines()[:5])
    509-
    510-
    511-@needs_uv
    512-def test_a_train_of_three_lands_as_three_closes(tmp_path, capsys) -> None:
    513-    """R9: the base branch's first-parent line reads A, Close A, B, Close B, C, Close C, and
    514-    `closed_changes()` reads three records in that order, each `sha` its `Close`'s parent, each
    515-    intent shipped with its metrics from its `Close` commit."""
    516-    root, trees = _three(tmp_path)

### Call 86

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_train_stacks_each_change_on_the_one_before 2>&1 | grep -B30 "^E " | head -60
Exit: 0
Output:
    capsys = <_pytest.capture.CaptureFixture object at 0x1073d09b0>

        @needs_uv
        def test_a_train_stacks_each_change_on_the_one_before(tmp_path, capsys) -> None:
            """R1: change 1 goes onto the base branch's tip and change k onto stacked commit k−1, each
            rebased in its own worktree; `<trunk>..<k>` holds exactly changes 1..k's commits."""
            root, trees = _three(tmp_path)
            _begin(root, capsys)
            readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "close")
            assert readings[-1].get("change") == trees[0].name, readings
            heads = [_git(t, "rev-parse", "HEAD") for t in trees]
            base = _git(root, "rev-parse", "main")
            assert _git(trees[0], "rev-parse", "HEAD^") == base
            for k in (1, 2):
    >           assert _git(trees[k], "rev-parse", "HEAD^") == heads[k - 1], f"{k + 1} on {k}"
    E           AssertionError: 2 on 1
    E           assert 'f322547a9327...1fc667d59f657' == 'e524649e0828...0bf53aa905ab8'
    E
    E             - e524649e0828304c93c1762356e0bf53aa905ab8
    E             + f322547a932785ec2d168f375d51fc667d59f657

### Call 87

Command:
    cp tests/test_train.py /tmp/claude-280-train.bak && python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    s=s.replace('''    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "close")
        assert readings[-1].get("change") == trees[0].name, readings
        heads =''','''    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "close")
        import sys as _s
        for r in readings:
            print("READING", r.get("next"), r.get("change"), r.get("problems") or r.get("reason") or r.get("verdict"), file=_s.stderr)
        assert readings[-1].get("change") == trees[0].name, readings
        heads =''',1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_a_train_stacks_each_change_on_the_one_before 2>&1 | grep READING | cut -c1-400; cp /tmp/claude-280-train.bak tests/test_train.py
Exit: 0
Output:
                print("READING", r.get("next"), r.get("change"), r.get("problems") or r.get("reason") or r.get("verdict"), file=_s.stderr)
    READING commit 001-aa None
    READING commit 002-bb None
    READING commit 003-cc None
    READING stack 002-bb None
    READING stack 003-cc None
    READING review 002-bb {'change': '002-bb', 'round': 1, 'reviews': {}, 'missing': ['behaviour'], 'resolved': False, 'fixed': False, 'gate': None, 'accept': 'PASS', 'problems': [], 'mend': [], 'next': 'review'}
    READING mend 002-bb {'change': '002-bb', 'round': 1, 'reviews': {'behaviour': {'verdict': 'PASS', 'changes': []}}, 'missing': [], 'resolved': False, 'fixed': False, 'gate': None, 'accept': 'PASS', 'problems': ['reviews/land-1/behaviour.md:
    READING eject 002-bb reviews/land-1/behaviour.md: it has no evidence record, build/land-1.behaviour.evidence.md: no command it cites can be checked
    READING stack 003-cc None
    READING review 003-cc {'change': '003-cc', 'round': 2, 'reviews': {}, 'missing': ['behaviour'], 'resolved': False, 'fixed': False, 'gate': None, 'accept': 'PASS', 'problems': [], 'mend': [], 'next': 'review'}
    READING mend 003-cc {'change': '003-cc', 'round': 2, 'reviews': {'behaviour': {'verdict': 'PASS', 'changes': []}}, 'missing': [], 'resolved': False, 'fixed': False, 'gate': None, 'accept': 'PASS', 'problems': ['reviews/land-2/behaviour.md:
    READING eject 003-cc reviews/land-2/behaviour.md: it has no evidence record, build/land-2.behaviour.evidence.md: no command it cites can be checked
    READING close 001-aa None

### Call 88

Command:
    grep -n "write_text\|^from\|^import\|def drive_train\|mend" tests/train_driver.py | head -30
Exit: 0
Output:
    22:     "arbitrate", "mend", "fix", "close", "stop", "done"}
    47:    (folder / "reviews" / f"land-{n}" / factory.VERIFIED).write_text(
    60:def drive_train(
    69:    mend=None,
    80:    `mend(folder, n, role)` the role's reply again (a passing one by default), recorded in
    81:    `runs/mended` as `agent --task land-mend` records it; `fix(tree)` the builder's edit for a
    149:            path.write_text(f"Judged: {judged}\n\n{reply}", encoding="utf-8")
    157:                    reply.write_text(verdict(factory, role), encoding="utf-8")
    163:        elif nxt == "mend":
    165:            for role in out["verdict"]["mend"]:
    166:                if mend is not None:
    167:                    mend(folder, n, role)
    170:                    reply.write_text(verdict(factory, role), encoding="utf-8")
    196:import json, os, re, subprocess, sys, time
    197:from pathlib import Path
    235:    (cwd / path).write_text(text, encoding="utf-8")
    239:        flag.write_text("blocking\\n", encoding="utf-8")
    240:        Path(entry["block"] + ".started").write_text("started\\n", encoding="utf-8")
    277:    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    279:    (tmp_path / "agents.json").write_text(json.dumps(plan or {}), encoding="utf-8")

### Call 89

Command:
    sed -n 1,12p tests/train_driver.py; sed -n 140,175p tests/train_driver.py
Exit: 0
Output:
                        reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                        reply.write_text(verdict(factory, role), encoding="utf-8")
            elif nxt == "arbitrate":
                if arbitrate is not None:
                    arbitrate(folder, out["verdict"])
                else:
                    verified(factory, folder, out["verdict"]["round"], dropped=asked(out["verdict"]))
            elif nxt == "mend":
                n = out["verdict"]["round"]
                for role in out["verdict"]["mend"]:
                    if mend is not None:
                        mend(folder, n, role)
                    else:
                        reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                        reply.write_text(verdict(factory, role), encoding="utf-8")
                    with (folder / factory.MENDED).open("a", encoding="utf-8") as f:
                        f.write(f"{role} land-{n}\n")
            elif nxt == "fix":
                assert fix is not None, out
                if not out["asked"]:

### Call 90

Command:
    python3 - <<'EOF'
    p='tests/train_driver.py'
    s=open(p).read()
    old='''                    reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                        reply.write_text(verdict(factory, role), encoding="utf-8")
    '''
    assert s.count(old)==2
    s=s.replace(old,'''                    reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                        reply.write_text(verdict(factory, role), encoding="utf-8")
                        _recorded(reply)
    ''')
    s=s.replace("from pathlib import Path\n","from pathlib import Path\n\nfrom factory_helpers import _recorded\n",1)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check tests/train_driver.py && uv run --group dev pytest -q -n 6 $(cat /tmp/claude-280-ids.txt) 2>&1 | grep -E "^FAILED|passed|failed" | sed 's/ - .*//'
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
            """R8, R10: a fix is asked only of a shipped change whose landing round passed, no reviewer
            assert code == 1 and "landing round 1 hasn't passed" in out["refusals"][0], out
    FAILED tests/test_land.py::test_a_fix_commit_needs_an_ask
    1 failed, 37 passed in 165.95s (0:02:45)

### Call 91

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_fix_commit_needs_an_ask 2>&1 | grep -E "^E |^>" | head -8; grep -n "def test_a_fix_commit_needs_an_ask" -A40 tests/test_land.py | grep -n "write_text\|_recorded\|hasn't passed\|land-verdicts\|cmd_land_fix" 
Exit: 0
Output:
    >           assert said in " ".join(out["refusals"]), (text, out)
    E           AssertionError: ('FIX: ALREADY MADE
    E
    E             It holds.
    E             ', {'change': '001-asked', 'refusals': ["the builder changed nothing outside the cha...t hold:", 'build/land-1.md: it has no evidence record, build/land-1.evidence.md: no command it cites can be checked']})
    E           assert '## Evidence' in "the builder changed nothing outside the change's folder, and its report's evidence doesn't hold: build/land-1.md: it has no evidence record, build/land-1.evidence.md: no command it cites can be checked"
    E            +  where "the builder changed nothing outside the change's folder, and its report's evidence doesn't hold: build/land-1.md: it has no evidence record, build/land-1.evidence.md: no command it cites can be checked" = <built-in me
    E            +    where <built-in method join of str object at 0x103206c88> = ' '.join
    8:3217-    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", _asked(folder), False)
    13:3222-    (tree / "README.md").write_text("by hand\ntwo\nthree\n", encoding="utf-8")
    14:3223-    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
    21:3230-    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
    24:3233-    reply.write_text("VERDICT: CHANGES\n- CHANGE: README.md:1: say more\n", encoding="utf-8")
    25:3234-    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", _asked(folder), False)
    26:3235-    assert code == 1 and "landing round 1 hasn't passed" in out["refusals"][0], out
    28:3237-    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", _asked(folder), False)
    30:3239-    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)

### Call 92

Command:
    sed -n 3236,3270p tests/test_land.py
Exit: 0
Output:
            report.write_text(text, encoding="utf-8")
            code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
            assert code == 1 and "changed nothing" in out["refusals"][0], out
            assert said in " ".join(out["refusals"]), (text, out)
            # 185 R17: `FIX: ALREADY MADE` named once across the refusals, each line short.
            assert " ".join(out["refusals"]).count(ALREADY_MADE) <= 1, out["refusals"]
            assert all(len(line) < 160 for line in out["refusals"]), out["refusals"]
            assert _git(tree, "rev-parse", "HEAD") == head, "nothing amended"


    def _already_made(root: Path, capsys, slug: str, by: str = "person") -> tuple[Path, Path, dict]:
        """A change landed in a train of one `by`, a fix stored and asked (`land-1`), and the
        builder's report that the fix is already made, with its evidence and no edit."""
        tree = _ready(root, slug, f"{slug}'s one")
        folder = _folder(tree)
        _asked(folder)
        code, out = _run(
            capsys, factory.landing.cmd_train, root, begin=[tree.name], by="person", fix="1=R1"
        )
        assert code == 0 and out["state"] == "begun", out

### Call 93

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    old='''    for text, said in (
            ("Done.\\n\\n## Evidence\\n$ true\\nexit: 0\\n", "doesn't say `FIX: ALREADY MADE`"),
            (f"Hm.\\n{ALREADY_MADE}\\nFIX: NOT MADE\\n\\n## Evidence\\n$ true\\nexit: 0\\n", "first"),
            (f"{ALREADY_MADE}\\n\\nIt holds.\\n", "## Evidence"),
            (f"{ALREADY_MADE}\\n\\n## Evidence\\n$ grep -c TWO README.md\\n", "has no `exit:` line"),
        ):
            report.write_text(text, encoding="utf-8")
    '''
    assert old in s
    s=s.replace(old,'''    # Each report recorded as its session ran it (280): the last ran nothing it cites.
        for text, said, ran in (
            ("Done.\\n\\n## Evidence\\n$ true\\nexit: 0\\n", "doesn't say `FIX: ALREADY MADE`", None),
            (f"Hm.\\n{ALREADY_MADE}\\nFIX: NOT MADE\\n\\n## Evidence\\n$ true\\n", "first", None),
            (f"{ALREADY_MADE}\\n\\nIt holds.\\n", "## Evidence", None),
            (f"{ALREADY_MADE}\\n\\n## Evidence\\n$ grep -c TWO README.md\\n", "never ran it", ""),
        ):
            report.write_text(text, encoding="utf-8")
            _recorded(report, ran)
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_a_fix_commit_needs_an_ask 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 4.89s

### Call 94

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    for old,new in (
     ('''    """109 R1: a landing behaviour check whose read has no `exit:` is a mend, not a stop."""''',
      '''    """109 R1: a landing behaviour check with no evidence record (280) is a mend, not a stop."""'''),
     ('''    """109 R6: a red landing gate beside a missing exit stops the landing; a mend can't move it."""''',
      '''    """109 R6: a red landing gate beside a missing record stops the landing; a mend can't move it."""'''),
    ):
        assert old in s, old
        s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check tests/ plugins/ && uv run --group dev ruff format --check tests/ plugins/ | tail -2
Exit: 1
Output:
    2140 |     reply = "Answered it.\n" + EVIDENCE
    2141 |     monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [reply], None, None, said_calls(reply)))
         |                                                                                                     ^^^^^^
    2142 |     code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    2143 |     assert code == 0 and out["answered"] is True, out
         |

    E501 Line too long (101 > 100)
        --> tests/test_land.py:2756:101
         |
    2754 | @needs_uv
    2755 | def test_a_landing_stops_for_cause_even_beside_a_mendable_problem(tmp_path, capsys) -> None:
    2756 |     """109 R6: a red landing gate beside a missing record stops the landing; a mend can't move it."""
         |                                                                                                     ^
    2757 |     config = '[commands]\ncheck = "test ! -f broken.txt"\n'
    2758 |     root, tree = _landing(tmp_path, capsys, config)
         |

    Found 3 errors.
    [*] 1 fixable with `--fix`.

### Call 95

Command:
    sed -i '' 's/a red landing gate beside a missing record stops the landing; a mend can.t move it\./a red landing gate beside a missing record stops the landing: no mend moves it./' tests/test_land.py && sed -i '' '/^import ast$/d' tests/test_evidence_record.py && uv run --group dev ruff format tests/ plugins/ >/dev/null && uv run --group dev ruff check tests/ plugins/ scripts/ && uv run --group dev ruff format --check . | tail -1
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    359 files already formatted
    [This command modified 3 files you've previously read: tests/test_land.py, tests/test_factory_loop.py, tests/test_evidence_record.py. Call Read before editing.]

### Call 96

Command:
    ! git grep -nE "read_evidence\(|is_read\(|_simple_read|old rules" -- plugins scripts tests docs AGENTS.md README.md
Exit: 1
Output:
    tests/test_evidence_record.py:505:    """280: the old rules' judge and its read allowlist are gone from every factory script, and
    tests/test_evidence_record.py:509:        for name in ("read_evidence(", "is_read(", "_simple_read("):
    tests/test_factory_agent.py:434:def test_a_verdict_after_prose_is_read(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:1917:def test_the_version_line_is_named_where_it_is_read() -> None:

### Call 97

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 280 2>&1 | tail -15
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: b77wgjcqy). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-280-evidence-cleanup/bd36c781-4a

### Call 98

Command:
    python3 - <<'EOF'
    p='.sdlc/work/280-evidence-cleanup/plan.md'
    s=open(p).read()
    i=s.index('## Tests'); j=s.index('## Rollback')
    s=s[:i]+'''## Tests

    In `tests/test_evidence_record.py`:

    - `test_redaction_keeps_a_key_that_only_holds_a_secrets_word`: `max_tokens: <redacted> survives,
      `api_key: <redacted> and other names ending in a secret's word don't (Outcome 3).
    - `test_a_failed_record_files_the_reply_and_is_named`: a failed write goes to `runs/unrecorded`
      and is named, a later written run clears it, and a failed later run is named beside an earlier
      vouched record (Outcome 2).
    - `test_without_a_record_the_reply_is_a_stop` (replacing R9's old-rules test) and
      `test_an_edited_record_is_not_read`: no record, a directory at its path, or an edited record
      is one problem naming the record; typed exits are never read (Outcome 1).
    - `test_no_old_rules_remain`: `read_evidence`, `is_read` and `READS` are gone.

    Tests that filed replies by hand leaned on the fallback. They now give each reply its record:
    `factory_helpers.said_calls()` reads the calls a reply says it ran, and `_recorded()` writes them
    as a vouched record (`_build_report()`, `_review()`, `train_driver.drive_train()`, test_land's
    and test_train's hand-filed replies), and in-process `_claude` stand-ins return those calls as
    their stream. The old rules' own tests (`test_evidence_headings.py`, `is_read` and
    `read_evidence` cases in `test_factory_depth.py`, `test_land.py`'s 119 and `NO_EXIT` read cases)
    are removed.

    '''+s[j:]
    s=s.replace('''- `plugins/factory/scripts/landing.py`: the resolver's own records include `runs/unrecorded`, so
      a failed write is named as such, not as a stray edit.''','''- `plugins/factory/scripts/landing.py`: the resolver's own records include `runs/unrecorded`, so
      a failed write is named as such, not as a stray edit.
    - The fallback's tests' helpers: `tests/factory_helpers.py`, `tests/train_driver.py`, and the
      hand-filed replies in `test_land.py`, `test_train.py`, `test_factory_loop.py`,
      `test_records_ledger.py` (its rows count the gate's records alone).''')
    s=s.replace('''- `tests/factory_helpers.py`: a helper that writes a reply's vouched record from its typed
      `$ `/`exit:` lines, so the many tests that file a reply by hand keep judging what they judged.
    ''','')
    open(p,'w').write(s)
    EOF
    cat > .sdlc/work/280-evidence-cleanup/notes.md <<'EOF'
    # Notes

    - [ ] `runs/unrecorded` is not vouched: a later agent session could delete a line naming an
      earlier run's failed write, after which a reply whose earlier record is vouched is judged on
      that record. A record whose first run failed is missing either way and stays a stop. Vouching
      the note (or keeping it in the git common dir) would close the gap.
    - [ ] `EXIT_RE` now serves only `session_calls()`'s echoed exit and `sdlc.py`'s behaviour-finding
      reader; once no prompt asks for an echoed exit, both could go.
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 99

Command:
    python3 - <<'EOF'
    p='.sdlc/work/280-evidence-cleanup/plan.md'
    s=open(p).read()
    old="""    `private_key`, `credential(s)`, `auth`), never merely hold one, so `max_tokens` and
        `num_tokens` survive."""
    assert old in s
    s=s.replace(old,"""    `private_key`, `credential(s)`), never merely hold one, so `max_tokens` and `num_tokens`
        survive. `Authorization:<redacted>
        redacted as before.""")
    open(p,'w').write(s)
    EOF
    F=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-280-evidence-cleanup/bd36c781-4a5d-4e88-9088-f32767d29415/tasks/b77wgjcqy.output; for i in $(seq 110); do test -s $F && break; sleep 5; done; cat $F
Exit: 0
Output:
    [gw12] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/280-evidence-cleanup/.venv/bin/python

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [378] == []
    E
    E         Left contains one more item: 378
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 4595 passed, 30 skipped in 299.83s (0:04:59)

    [exited with code 0]

### Call 100

Command:
    sed -n 376,380p AGENTS.md
Exit: 0
Output:
    `decision_preamble()`), a READY decision that leaves an open default it may not carry to the
    landing (`uncarried()`), an ESCALATE with no reason the script reads (`NO_REASON`,
    `unreasoned()`; a `- ESCALATED:` line in one pair of backticks is read unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned), or a `verified.md` the
    script can't read, is the one stop a run mends, once a round for each role, a landing round counting
    as its own (`agent --task mend` or `--task land-mend`, recorded in `runs/mended`). No agent but the

### Call 101

Command:
    uv run --group dev pytest -q tests/test_feature_map.py::test_agents_md_fits_100_columns
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    F                                                                        [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [379] == []
    E
    E         Left contains one more item: 379
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed in 0.05s

### Call 102

Command:
    awk 'NR>=370 && NR<=384 {print NR": "length": "$0}' AGENTS.md
Exit: 0
Output:
    370: 93: table bound every step. A builder report and a behaviour check end with `## Evidence`, citing
    371: 94: the commands their claims rest on, which `evidence_problems()` alone judges against the record
    372: 97: `agent` writes from the session's own stream (`session_calls()`, `build/*.evidence.md`, vouched),
    373: 98: never the reply's own `exit:` lines; with no record it can trust, or one whose latest run couldn't
    374: 97: be written (`runs/unrecorded`, `unrecorded()`), its evidence fails; a reply whose evidence fails,
    375: 95: holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
    376: 92: `decision_preamble()`), a READY decision that leaves an open default it may not carry to the
    377: 82: landing (`uncarried()`), an ESCALATE with no reason the script reads (`NO_REASON`,
    378: 96: `unreasoned()`; a `- ESCALATED:` line in one pair of backticks is read unwrapped, `unwrapped()`,
    379: 167: copied in `factory_records.py` and pinned), or a `verified.md` the script can't read, is the one stop a run mends, once a round for each role, a landing round counting
    380: 99: as its own (`agent --task mend` or `--task land-mend`, recorded in `runs/mended`). No agent but the
    381: 88: builder runs `checks.md` (`test_no_agent_but_the_builder_runs_checks`). Only the current
    382: 99: `decision.md` is ever a run's decision: an ESCALATE sent back for another build (`restart_state()`,
    383: 93: `cmd_restart()`) is kept as `decision-<n>.md`, never written over, and its new run counts its
    384: 96: rounds from the round its `build/round-<R>.restart.md` names. The eval and the review write only

### Call 103

Command:
    awk 'length > 100 {print NR}' AGENTS.md; git diff AGENTS.md | head -40
Exit: 0
Output:
     `agent` writes from the session's own stream (`session_calls()`, `build/*.evidence.md`, vouched),
    -never the reply's own `exit:` lines; with no record it can trust, `read_evidence()`'s old rules
    -apply (`is_read()`); a reply whose evidence fails, holding verdict or decision lines that disagree,
    -none of them first (`opening()`, `preamble()`, `decision_preamble()`), a READY decision that leaves
    -an open default it may not carry to the landing (`uncarried()`), an ESCALATE with no reason the
    -script reads (`NO_REASON`, `unreasoned()`; a `- ESCALATED:` line in one pair of backticks is read
    -unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned), or a `verified.md` the
    -script can't read, is the one stop a run mends, once a round for each role, a landing round counting
    -as its own (`agent --task mend` or `--task land-mend`, recorded in `runs/mended`). No agent but the
    +never the reply's own `exit:` lines; with no record it can trust, or one whose latest run couldn't
    +be written (`runs/unrecorded`, `unrecorded()`), its evidence fails; a reply whose evidence fails,
    +holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
    +`decision_preamble()`), a READY decision that leaves an open default it may not carry to the
    +landing (`uncarried()`), an ESCALATE with no reason the script reads (`NO_REASON`,
    +`unreasoned()`; a `- ESCALATED:` line in one pair of backticks is read unwrapped, `unwrapped()`,
    +copied in `factory_records.py` and pinned), or a `verified.md` the script can't read, is the one
    +stop a run mends, once a round for each role, a landing round counting as its own (`agent --task mend` or `--task land-mend`, recorded in `runs/mended`). No agent but the
     builder runs `checks.md` (`test_no_agent_but_the_builder_runs_checks`). Only the current
     `decision.md` is ever a run's decision: an ESCALATE sent back for another build (`restart_state()`,
     `cmd_restart()`) is kept as `decision-<n>.md`, never written over, and its new run counts its

### Call 104

Command:
    awk 'length > 100 {print NR}' AGENTS.md
Exit: 0
Output:
    12
    381

### Call 105

Command:
    python3 - <<'EOF'
    p='AGENTS.md'
    lines=open(p).read().split("\n")
    # paragraph: from line 373 (index 372) to the first blank line after
    start=372
    end=start
    while lines[end].strip(): end+=1
    words=" ".join(lines[start:end]).split(" ")
    out=[];cur=""
    for w in words:
        if cur and len(cur)+1+len(w)>100:
            out.append(cur);cur=w
        else:
            cur=f"{cur} {w}" if cur else w
    out.append(cur)
    lines[start:end]=out
    open(p,'w').write("\n".join(lines))
    EOF
    awk 'length > 100 {print NR}' AGENTS.md; git diff --stat AGENTS.md; uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | tail -1
Exit: 0
Output:
    12
     AGENTS.md | 27 ++++++++++++++-------------
     1 file changed, 14 insertions(+), 13 deletions(-)
    10 passed in 6.98s

### Call 106

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 280
Exit: 0
Output:
    ........................................................................ [ 43%]
    ........................................................................ [ 45%]
    ........................................................................ [ 46%]
    ........................................................................ [ 48%]
    ........................................................................ [ 49%]
    ........................................................................ [ 51%]
    ........................................................................ [ 52%]
    ........................................................................ [ 54%]
    ........................................................................ [ 56%]
    ........................................................................ [ 57%]
    ........................................................................ [ 59%]
    ........................................................................ [ 60%]
    ........................................................................ [ 62%]
    ........................................................................ [ 63%]
    ........................................................................ [ 65%]
    ........................................................................ [ 66%]
    ........................................................................ [ 68%]
    ........................................................................ [ 70%]
    ...................
    Command did not complete within its 600s timeout and was moved to the background (ID: bfqvkgtl8). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-280-evidence-cleanup/bd36c781-4a

### Call 107

Command:
    F=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-280-evidence-cleanup/bd36c781-4a5d-4e88-9088-f32767d29415/tasks/bfqvkgtl8.output; for i in $(seq 110); do grep -qE "passed|failed|error" $F && grep -qE "in [0-9.]+s" $F && break; sleep 5; done; tail -5 $F
Exit: 0
Output:
    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

    [exited with code 0]

### Call 108

Command:
    grep -E "passed|failed" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-280-evidence-cleanup/bd36c781-4a5d-4e88-9088-f32767d29415/tasks/bfqvkgtl8.output | tail -2
Exit: 0
Output:
    ✔ Validation passed
    ✔ Validation passed

### Call 109

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_depth.py tests/test_records_ledger.py tests/test_feature_map.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 63%]
    ..........................................                               [100%]
    114 passed in 95.59s (0:01:35)

### Call 110

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    360 files already formatted

### Call 111

Command:
    ! git grep -nE "read_evidence\(|is_read\(|_simple_read" -- plugins scripts docs AGENTS.md README.md
Exit: 0
Output:
    (Bash completed with no output)

