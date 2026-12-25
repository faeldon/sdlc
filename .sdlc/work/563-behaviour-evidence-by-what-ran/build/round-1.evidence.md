# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 04ca7a6f-b817-4b2d-8051-28b2864560ff
Task: build

### Call 1

Command:
    ls .sdlc/work/563-behaviour-evidence-by-what-ran && cat .sdlc/work/563-behaviour-evidence-by-what-ran/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    563-behaviour-evidence-by-what-ran: the machine's slots stayed short for 301.8s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/563-behaviour-evidence-by-what-ran; cat .sdlc/work/563-behaviour-evidence-by-what-ran/*.md
Exit: 0
Output:
    ## Open questions

    - ~~Does the behaviour reply still need an `## Evidence` heading?~~ Resolved: the prompt still asks
      for it, as prose for readers, but the script no longer stops a reply for lacking it; the record is
      the evidence.

    ## Approach

    In `_judged()`, branch on `role in RUNS_THE_CHANGE` after the record checks (no record, unvouched,
    unrecorded, which stay): read the record's latest run, and return one problem when it holds no call
    that started and gave an exit, else none, without calling `cited_commands()`. Name the new problem's
    words once beside `EVIDENCE_CITES_NOTHING` and have `mend_causes()` read them back. Update the
    module docstring's opening and *The judgement* to say the behaviour role is judged by its record
    alone. Rewrite the `## Evidence` paragraph of `agents/reviewer-behaviour.md` and the behaviour mend's
    words. Correct the README and REFERENCE lines that say a behaviour check's citations are matched.
    Tests: a behaviour reply citing as list items with a record of runs passes; one with no `## Evidence`
    and a record of runs passes; one whose record holds only refused calls, or none, stops; a builder
    reply with the list-item shape still stops as today; and a replay of the committed behaviour replies
    in history gives no problem where the session ran a command.

### Call 3

Command:
    wc -l plugins/factory/scripts/evidence.py; grep -n "RUNS_THE_CHANGE\|EVIDENCE_CITES_NOTHING\|def \|cited_commands" plugins/factory/scripts/evidence.py | head -80
Exit: 0
Output:
    1118:    def level(start: int, closer: str, runs: bool = True) -> dict:
    1121:    def cut(end: int, sep: str = "") -> None:
    1128:    def close(end: int) -> None:
    1198:def _inside_run(calls: list[dict], text: str, name: str) -> Run | None:
    1219:def _unread_run(calls: list[dict], text: str, name: str) -> tuple[dict, str] | None:
    1235:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    1241:def never_ran_findings(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
    1259:def _never_ran_shape(calls: list[dict], text: str, name: str, inside: bool) -> str:
    1266:    def ran(command: str) -> bool:
    1290:def _wrong(text: str, run: Run, role: str) -> str | None:
    1309:    if role in RUNS_THE_CHANGE:
    1322:def _judged(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
    1349:    cited = cited_commands(factory._placeholders(factory._own_folder(text, folder.name), root))
    1392:        problems.append(_problem(f"{where}'s {EVIDENCE_CITES_NOTHING} (`$ <command>`)"))
    1396:def _problem(text: str, never_ran: dict | None = None) -> dict:
    1401:def write_evidence_record(
    1447:def _result_text(content: object) -> str:
    1460:def session_calls(stdout: str) -> list[dict] | None:
    1514:def _not_executed(events: list[dict]) -> set[str]:
    1533:def _read_result(call: dict, block: dict) -> None:

### Call 4

Command:
    sed -n 1,230p plugins/factory/scripts/evidence.py
Exit: 0
Output:
            ),
            REDACTED,
        ),  # fmt: skip
        (re.compile(r"-----END [A-Z0-9 ]*PRIVATE KEY-----"), REDACTED),
        # `NAME=value`, `NAME: value`, `"name": "value"`, a name holding a secret's word.
        (
            re.compile(
                rf"""(\b{SECRET_NAME}["']?\s*[=:]\s*)("[^"\n]*"|'[^'\n]*'|[^\s,;]+)""",
                re.I,
            ),
            rf"\g<1>{REDACTED}",
        ),  # fmt: skip
        (re.compile(r"(\bauthorization\s*:\s*)[^\n]+", re.I), rf"\g<1>{REDACTED}"),
        (re.compile(r"(\bbearer\s+)[A-Za-z0-9._~+/=-]+", re.I), rf"\g<1>{REDACTED}"),
        (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}"), REDACTED),
        (re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}"), REDACTED),
        (re.compile(r"\bsk-[A-Za-z0-9_-]{16,}"), REDACTED),
        (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), REDACTED),
        (re.compile(r"\bxox[abpr]-[A-Za-z0-9-]{10,}"), REDACTED),
    )

### Call 5

Command:
    sed -n 310,430p plugins/factory/scripts/evidence.py; sed -n 1020,1110p plugins/factory/scripts/evidence.py; sed -n 1230,1450p plugins/factory/scripts/evidence.py
Exit: 0
Output:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return path


    # The shell tools a session may be given (330): `Bash`, or `PowerShell` where it is the primary
    # shell on Windows. Each call of either is read by the same rules, and a record never says which.
    SHELL_TOOLS = ("Bash", "PowerShell")
    # A shell call's failure as Claude Code's stream gives it: its result's first line, when the
    # result is an error (`tests/fixtures/stream-bash-calls.jsonl`, `eval-trace-no-git.jsonl`).
    EXIT_CODE_RE = re.compile(r"^Exit code (-?\d+)$")
    # The habit of echoing a command's exit (`; echo "exit: $?"`, either quote, any spacing), which
    # makes the whole call exit 0: such a call's exit is the last `exit:` line it printed (244 R3).
    ECHO_EXIT_RE = re.compile(r"""\s*;\s*echo\s+(["'])exit:\s*\$\?\1\s*$""")


    def _result_text(content: object) -> str:
        """A `tool_result`'s content as text: a string as it is, a list of blocks as its text blocks
        joined by a newline, anything else empty."""
        if isinstance(content, str):

### Call 6

Command:
    grep -n "EVIDENCE_CITES_NOTHING\|EVIDENCE_NO_SECTION\|def mend_causes\|RUNS_THE_CHANGE\|behaviour" plugins/factory/scripts/factory.py | head -80
Exit: 0
Output:
    302:    "spec-writer", "builder", "code", "security", "test", "behaviour", "ui", "ux", "docs",
    316:    "reviewers": ["code", "security", "test", "behaviour"],
    372:SCALED = ("code", "test", "behaviour", "ui", "ux", "docs")
    594:> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
    595:> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
    1447:    set them, at either tier; unset, the default with the behaviour reviewer added at either tier,
    1454:    extra = {"behaviour"} | ({"test"} if tier == 2 else set())
    1933:ANSWER_REVIEWERS = ("code", "test", "behaviour")
    8540:    the approver, or the arbiter. A behaviour check owing evidence runs afresh instead."""
    9831:    # for its evidence, or a new behaviour check for its own.
    9863:    if role in evidence.RUNS_THE_CHANGE:
    9872:        f"only the builder and {', '.join(evidence.RUNS_THE_CHANGE)} owe evidence; a reviewer, "
    9914:    (evidence.EVIDENCE_NO_SECTION, "no-evidence"),
    9915:    (evidence.EVIDENCE_CITES_NOTHING, "no-evidence"), (evidence.EVIDENCE_NO_RECORD, "no-record"),
    9939:def mend_causes(role: str, problems: list[str]) -> list[str]:

### Call 7

Command:
    sed -n 9820,9990p plugins/factory/scripts/factory.py
Exit: 0
Output:
        }
        return json.dumps(row, ensure_ascii=False) + "\n"


    def mend_problems(
        root: Path, folder: Path, cfg: dict, state: dict, task: str, target: Path
    ) -> list[str]:
        """The problems a mend or reask of the reply at `target` answers: those of the verdict state
        its prompt is built from (`state`, the build loop's; `land_verdict()`'s for a landing) that
        start with its path, the rule `evidence_mend()` keeps (290 R3)."""
        if task in LAND_TASKS:
            state = landing.land_verdict(root, folder, cfg, land_round(folder))
        if task in PATCH_TASKS:
            state = patch_round.patch_verdicts(root, folder, cfg)
        where = target.relative_to(folder).as_posix()
        return [p for p in state["problems"] if p.startswith(where)]


    def evidence_mend(problems: list[str], where: str) -> str:
        """The evidence mend's prompt for the reply at `where`, naming every problem found in it

### Call 8

Command:
    sed -n 9990,10030p plugins/factory/scripts/factory.py; grep -n "MEND_CAUSE_NAMES" -A12 scripts/run_records.py | head -30; ls plugins/factory/prompts/; grep -rn "evidence\b\|Evidence" plugins/factory/prompts/mend* 2>/dev/null | head
Exit: 0
Output:
    autopilot.md
    build.md
    common.md
    decided.md
    fix.md
    land-arbitrate.md
    land-checks.md
    land-review.md
    mend.md
    orienting.md
    patch-review.md
    patch.md
    reask.md
    resolve.md
    review.md
    rework.md
    spec.md
    train-resolve.md
    plugins/factory/prompts/mend.md:8:## evidence
    plugins/factory/prompts/mend.md:10:The script can't accept your evidence: ${problems}. Run each command named again, then reply again, the whole reply, ending with ## Evidence.

### Call 9

Command:
    cat plugins/factory/prompts/mend.md; grep -n "" plugins/factory/agents/reviewer-behaviour.md | sed -n 1,200p | grep -n -i "evidence\|\\$ " 
Exit: 0
Output:
    ## confirm

    Your decision is READY, but it rests on open defaults it may not carry to the landing: ${problems}. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it: ESCALATE, or give each default named a line i

    ## reason

    Your decision is ESCALATE, but the script reads no reason in it for the person to decide. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, and each reason on its own line, as plain text and neve

    ## risk

    Your decision escalates a look with no risk the script reads: ${problems}. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, each `- ESCALATED: look:` line followed straight away by its risk, ind

    ## arbitrate

    The script couldn't read your answers: ${problems}. Reply again, the whole reply, answering each change exactly once as plain text with no emphasis, `- KEPT: <role>: C<n>: <why>` or `- DROPPED: <role>: C<n>: <the change> — <why>`.
    13:13:a person reads your evidence at the landing, `/sdlc-factory:land`'s question (or `/sdlc:ship`, for
    34:34:record is the suite's result for this round, and the script already holds it: where your evidence
    36:36:name it in prose, never as a `$ ` line.
    132:132:**End with `## Evidence`:** cite each command your verdict rests on, as `$ <command>`. One that
    133:133:failed is your evidence for a CHANGE, never a stop; one you never ran is a stop.

### Call 10

Command:
    sed -n 1,50p plugins/factory/agents/reviewer-behaviour.md; echo ----; sed -n 120,150p plugins/factory/agents/reviewer-behaviour.md
Exit: 0
Output:
    Never run `sleep` to wait: the harness refuses a `sleep` on its own, so each one is a spent turn.
    To wait for something, give the command its own timeout (your shell tool's `timeout`, or the
    command's own flag), or poll in one command, a loop with a bound that checks and pauses inside it:
    `for i in $(seq 30); do test -f out.log && break; sleep 2; done`. A loop with no bound is a session
    that never ends.
    ----
    sets), `scope` (whether it belongs in this change at all) or `version` (a version of something
    kept outside the repo, to approve). A reason is optional and decides nothing: `decisions` files it
    as a `- REASON:` line under the ledger line, for the retrospective, any other word as `other`.

    Something the person should know now, that stops nothing and asks them nothing (the spec's scope
    is wrong, a premise in it doesn't hold), is neither a CHANGE nor a decision: write it as one line,
    `- FINDING: <what you found, and why it matters>`. The supervisor tells the person at once, and the
    run goes on.

    Then `## Notes`: each check in `checks.md` and what you expect of it, and anything you couldn't
    run and why.

    **End with `## Evidence`:** cite each command your verdict rests on, as `$ <command>`. One that
    failed is your evidence for a CHANGE, never a stop; one you never ran is a stop.

### Call 11

Command:
    grep -rn "verdict rests on\|never as a \`\$ \` line\|reviewer-behaviour" tests/ | head -20; grep -rn "behaviour" docs/REFERENCE.md plugins/factory/README.md | grep -i "evidence\|cit" | head -20
Exit: 0
Output:
    tests/test_evidence_record.py:834:    "**End with `## Evidence`:** cite each command your verdict rests on, as `$ <command>`. One "
    tests/test_evidence_record.py:845:                       ("reviewer-behaviour.md", CITES_WHAT_RAN)):  # fmt: skip
    tests/test_evidence_record.py:1461:    text = " ".join((AGENTS / "reviewer-behaviour.md").read_text(encoding="utf-8").split())
    tests/test_train.py:3307:            f"{one}:reviewer-behaviour": {"reply": KEEPS.replace("bb.txt", "aa.txt")},
    tests/test_train.py:3754:            f"{trees[1].name}:reviewer-behaviour": {"run": cancel},
    tests/test_train.py:3816:            f"{trees[1].name}:reviewer-behaviour": {"block": str(flag)},
    tests/test_train.py:3840:    assert {c["agent"] for c in calls()} == {"reviewer-behaviour"}, "the stacked ones reviewed"
    tests/test_factory_agent.py:2423:    sessions = folder / "runs" / "reviewer-behaviour.sessions"
    tests/test_factory_depth.py:321:    assert owing == ["builder.md", "resolver.md", "reviewer-behaviour.md"], owing
    tests/test_factory_depth.py:322:    behaviour = " ".join((FACTORY / "agents" / "reviewer-behaviour.md").read_text("utf-8").split())
    tests/test_machine.py:1157:    assert {p.stem for p in runners} >= {"builder", "resolver", "reviewer-behaviour"}, runners
    tests/train_driver.py:274:    `<change>:<agent>` or `<agent>` (`reviewer-behaviour`, `arbiter`, `builder`) to what it
    tests/test_skills.py:1769:    "reviewer-behaviour": {"Read", "Grep", "Glob", *SHELLS},
    tests/test_skills.py:1995:    behaviour = (FACTORY / "agents" / "reviewer-behaviour.md").read_text(encoding="utf-8")
    tests/test_skills.py:2045:    behaviour = (FACTORY / "agents" / "reviewer-behaviour.md").read_text(encoding="utf-8")
    tests/test_skills.py:2067:    behaviour = (FACTORY / "agents" / "reviewer-behaviour.md").read_text(encoding="utf-8")
    tests/test_skills.py:2087:    for name in ("builder", "reviewer-behaviour"):
    tests/test_skills.py:2097:    "reviewer-behaviour": "**Never run them yourself**",
    tests/test_skills.py:2396:             "reviewer-test", "reviewer-behaviour")  # fmt: skip
    plugins/factory/README.md:1124:                                build/round-<N>.behaviour.evidence.md and build/land-<n>…

### Call 12

Command:
    sed -n 820,860p tests/test_evidence_record.py; sed -n 1450,1475p tests/test_evidence_record.py; sed -n 310,335p tests/test_factory_depth.py; sed -n 1990,2100p tests/test_skills.py
Exit: 0
Output:
    def test_the_agents_that_wait_never_sleep() -> None:
        """166: the builder and the behaviour check, the agents that wait on a command, are told never
        to `sleep`, which the harness refuses in the foreground, and how to wait instead: the command's
        own timeout, or a bounded poll in one command."""
        for name in ("builder", "reviewer-behaviour"):
            text = (FACTORY / "agents" / f"{name}.md").read_text(encoding="utf-8")
            flat = " ".join(text.split())
            assert "Never run `sleep` to wait" in flat, name
            assert "give the command its own timeout" in flat, name
            assert "poll in one command, a loop with a bound" in flat, name


    # What each agent that reads checks.md says instead of running it.
    NEVER_RUNS_CHECKS = {
        "reviewer-behaviour": "**Never run them yourself**",
        "reviewer-test": "**Never run a check yourself**",
        "reviewer-code": "**never run a `checks.md` section yourself**",
        "arbiter": "but never a `checks.md` section's commands",

### Call 13

Command:
    grep -n '"behaviour"\|RUNS_THE_CHANGE\|behaviour.md' tests/test_evidence_record.py | head -60; grep -n 'behaviour' tests/test_factory_agent.py | grep -in "evidence\|cite\|never ran\|cites" | head -40
Exit: 0
Output:
    1342:        assert _parted(tmp_path, cited, [by_tree], "behaviour") == [], cited
    1358:                        [_call(script.format(elsewhere), 0)], "behaviour")  # fmt: skip
    1382:        found = _parted(tmp_path, cited, [_call(script.format(other), 0)], "behaviour")
    1384:    found = _parted(tmp_path, spelled, [green], "behaviour")
    1444:        found = _parted(tmp_path, cited, [_call("git status", 0)], "behaviour")
    1446:            f"reviews/round-1/behaviour.md: `{cited}`: the session never ran it; " + READ_WITH_READ
    1448:        assert _parted(tmp_path, cited, [_call(cited, 0)], "behaviour") == [], cited
    1450:        found = _parted(tmp_path, other, [_call("git status", 0)], "behaviour")
    1451:        assert found == [f"reviews/round-1/behaviour.md: `{other}`: the session never ran it"], (
    1461:    text = " ".join((AGENTS / "reviewer-behaviour.md").read_text(encoding="utf-8").split())
    1589:    rel = "build/round-1.md" if role == "builder" else "reviews/round-1/behaviour.md"
    1613:        found, _ = _streamed(tmp_path, reply, first, mend, role="behaviour")
    1621:    for role in ("builder", "behaviour"):
    1709:    for role in ("builder", "behaviour"):
    1716:    for role in ("builder", "behaviour"):
    1742:    assert _hooked(tmp_path, f"! {RM}", doubled, role="behaviour") == []
    1760:    reply = folder / "reviews" / "round-1" / "behaviour.md"
    1762:    for path, name in ((reply, "evidence-327-behaviour.md"),
    21:2412:    """Round 1 reviewed, its behaviour check citing `cited` while its session ran only `ran`:
    31:2454:        "mend": "behaviour 1", "reply": "reviews/round-1/behaviour.md", "cited": cited,

### Call 14

Command:
    grep -rn "cited_commands\|evidence_problems\|never_ran_findings" plugins/factory/scripts/*.py scripts/*.py | grep -v "^plugins/factory/scripts/evidence.py" 
Exit: 0
Output:
    plugins/factory/scripts/landing.py:3694:            found = factory.evidence.evidence_problems(root, folder, file, role)
    plugins/factory/scripts/run_state.py:310:        mendable["builder"] = factory.evidence.evidence_problems(root, folder, report, "builder")
    plugins/factory/scripts/run_state.py:315:                found = factory.evidence.evidence_problems(root, folder, reply, role)
    plugins/factory/scripts/patch_round.py:394:    if problems := factory.evidence.evidence_problems(root, folder, report, "builder"):
    plugins/factory/scripts/patch_round.py:433:                said = factory.evidence.evidence_problems(root, folder, reply, role)
    plugins/factory/scripts/factory.py:9930:        cited = evidence.cited_commands(target.read_text(encoding="utf-8"))
    plugins/factory/scripts/factory.py:9955:    `target` its mend `mend` (its `runs/mended` line) answers (`evidence.never_ran_findings()`):
    plugins/factory/scripts/factory.py:10337:        evidence.never_ran_findings(root, folder, target, role)

### Call 15

Command:
    grep -n "^def _judged\|^def _parted\|^def _call\|^def _streamed\|^def _record\b\|^def _hooked" -A22 tests/test_evidence_record.py | head -130
Exit: 0
Output:
    1683-    stream = HOOK_STREAM.read_text(encoding="utf-8")
    1684-    found, _ = _streamed(tmp_path, reply, stream, role=role)
    1685-    return found
    1686-
    1687-
    1688-@pytest.mark.portable
    1689-def test_the_fixture_holds_a_real_hook_refusal() -> None:
    1690-    """402: the captured stream's refused call reads with no exit and the hook's own words as its
    1691-    why, which `_hook_refused()` knows and `_refused()`, the harness's own refusals, doesn't."""
    1692-    calls = factory.evidence.session_calls(HOOK_STREAM.read_text(encoding="utf-8"))
    1693-    assert [c["command"] for c in calls] == [FIND, RM], calls
    1694-    found, refused = calls
    1695-    assert found["exit"] == 0 and not factory.evidence._hook_refused(found), found
    1696-    assert refused["exit"] is None, refused
    1697-    assert refused["why"].startswith("PreToolUse:Bash hook error: "), refused
    1698-    assert factory.evidence._hook_refused(refused) and not factory.evidence._refused(refused)
    1699-    for why in ("PreToolUse:PowerShell hook error: [h.sh]: no", "PreToolUse:Bash hook error: x"):
    1700-        assert factory.evidence._hook_refused(_call(RM, None, why=why)), why
    1701-    for why in ("no result came", "Error: PreToolUse:Bash hook error: x", DENIED, None):
    1702-        assert not factory.evidence._hook_refused(_call(RM, None, why=why)), why

### Call 16

Command:
    ls <path-to-clone>/.claude/worktrees/ ; for n in 560 561; do d=$(ls -d <path-to-clone>/.claude/worktrees/$n-*/.sdlc/work/$n-* 2>/dev/null); echo "$d"; ls $d/reviews/round-1 $d/build 2>/dev/null | head -30; done
Exit: 0
Output:
    <path-to-clone>/.claude/worktrees/560-read-only-commands-hold-no-slot/.sdlc/work/560-read-only-commands-hold-no-slot/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    test.md
    <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history/.sdlc/work/561-setup-tunes-settings-from-history
    <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history/.sdlc/work/561-setup-tunes-settings-from-history/build:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

    <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history/.sdlc/work/561-setup-tunes-settings-from-history/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md

### Call 17

Command:
    W=<path-to-clone>/.claude/worktrees; wc -c $W/560-*/.sdlc/work/560-*/build/round-1.behaviour.evidence.md $W/561-*/.sdlc/work/561-*/build/round-1.behaviour.evidence.md $W/56[01]-*/.sdlc/work/56[01]-*/reviews/round-1/behaviour.md; sed -n '/## Evidence/,$p' $W/561-*/.sdlc/work/561-*/reviews/round-1/behaviour.md | head -20; ls tests/fixtures | grep -i evidence
Exit: 0
Output:
       13067 <path-to-clone>/.claude/worktrees/560-read-only-commands-hold-no-slot/.sdlc/work/560-read-only-commands-hold-no-slot/build/round-1.behaviour.evidence.md
       17125 <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history/.sdlc/work/561-setup-tunes-settings-from-history/build/round-1.behaviour.evidence.md
        1942 <path-to-clone>/.claude/worktrees/560-read-only-commands-hold-no-slot/.sdlc/work/560-read-only-commands-hold-no-slot/reviews/round-1/behaviour.md
        3722 <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history/.sdlc/work/561-setup-tunes-settings-from-history/reviews/round-1/behaviour.md
       35856 total
    ## Evidence

    - `$ uv run --quiet --script scripts/sdlc.py tune > /tmp/tune561.json` — exit 0, 31768 bytes of JSON.
    - `$ python3 -I - (reads /tmp/tune561.json)` — 28 rows, 0 malformed. 56 keys, 56 distinct. 13 keys with `guards_review`.
    - `$ uv run --group dev pytest tests/test_tune.py -q -n 2` — 13 passed.
    - `$ uv run --quiet --script scripts/sdlc.py setup-commit --help` — usage printed, so the command exists.
    - `$ git status --short` — shows the modified docs, settings, `scripts/retro.py` and `skills/setup` files.
    - `$ grep -n "colon" skills/setup/tune.md | cat -A` — shows the `colon.>Theme:` run-on at line 53.
    - `$ sed -n 112,132p skills/idea/SKILL.md` — shows `Theme:` on its own line in the register's entry shape.
    evidence-327-behaviour.evidence.md
    evidence-327-behaviour.md
    evidence-part-behaviour.evidence.md
    evidence-part-behaviour.md

### Call 18

Command:
    sed -n 1750,1800p tests/test_evidence_record.py; W=<path-to-clone>/.claude/worktrees; grep -c "/Users/\|<term>" $W/56[01]-*/.sdlc/work/56[01]-*/build/round-1.behaviour.evidence.md $W/56[01]-*/.sdlc/work/56[01]-*/reviews/round-1/behaviour.md
Exit: 0
Output:
    HOST_PATTERN = r"(?i)\bwidget-\d+\b"
    HOSTED = "grep -rn 'WIDGET-42' tests/fixtures"


    def base_redacts(root: Path, *patterns: str) -> None:
        """The base branch's `.sdlc/factory.toml` holding `[evidence] redact = [patterns]`,
        committed on `main`, the change's branch checked out again after."""
        _git(root, "checkout", "-q", "main")
        (root / ".sdlc").mkdir(exist_ok=True)
        listed = ", ".join(f"'{p}'" for p in patterns)
        path = root / ".sdlc" / "factory.toml"
        path.write_text(f"[evidence]\nredact = [{listed}]\n", encoding="utf-8")
        _git(root, "add", ".sdlc/factory.toml")
        _git(root, "commit", "-q", "-m", "redact")
        _git(root, "checkout", "-q", NAME)

    <path-to-clone>/.claude/worktrees/560-read-only-commands-hold-no-slot/.sdlc/work/560-read-only-commands-hold-no-slot/build/round-1.behaviour.evidence.md:0
    <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history/.sdlc/work/561-setup-tunes-settings-from-history/build/round-1.behaviour.evidence.md:0
    <path-to-clone>/.claude/worktrees/560-read-only-commands-hold-no-slot/.sdlc/work/560-read-only-commands-hold-no-slot/reviews/round-1/behaviour.md:0
    <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history/.sdlc/work/561-setup-tunes-settings-from-history/reviews/round-1/behaviour.md:0

### Call 19

Command:
    W=<path-to-clone>/.claude/worktrees; for n in 560 561; do cp $W/$n-*/.sdlc/work/$n-*/reviews/round-1/behaviour.md tests/fixtures/evidence-$n-behaviour.md; cp $W/$n-*/.sdlc/work/$n-*/build/round-1.behaviour.evidence.md tests/fixtures/evidence-$n-behaviour.evidence.md; done; grep -n "^## Run\|^Task" tests/fixtures/evidence-56[01]-behaviour.evidence.md; grep -n "worktrees" tests/fixtures/evidence-56[01]-*.md | head -5; grep -n "^NAME\|^def _change" -A3 tests/test_evidence_record.py | head
Exit: 0
Output:
    tests/fixtures/evidence-560-behaviour.evidence.md:5:## Run 1
    tests/fixtures/evidence-560-behaviour.evidence.md:8:Task: review
    tests/fixtures/evidence-560-behaviour.evidence.md:173:## Run 2
    tests/fixtures/evidence-560-behaviour.evidence.md:176:Task: mend
    tests/fixtures/evidence-561-behaviour.evidence.md:5:## Run 1
    tests/fixtures/evidence-561-behaviour.evidence.md:8:Task: review
    tests/fixtures/evidence-561-behaviour.evidence.md:121:## Run 2
    tests/fixtures/evidence-561-behaviour.evidence.md:124:Task: mend
    tests/fixtures/evidence-560-behaviour.evidence.md:39:    head -20 .sdlc/work/560-*/build/round-1.gate.md; for f in plugins/factory/README.md plugins/factory/MACHINE.md docs/REFERENCE.md docs/FEATURES.md; do grep -c slot-free $f; done; grep
    tests/fixtures/evidence-560-behaviour.evidence.md:61:    Shell cwd was reset to <path-to-clone>/.claude/worktrees/560-read-only-commands-hold-no-slot
    tests/fixtures/evidence-560-behaviour.evidence.md:66:    grep -n "^Verdict\|^## Attempt\|^Scope" .sdlc/work/560-*/build/round-1.gate.md; D=$(mktemp -d); cd $D; git init -q .; echo hi>a.txt; F=<path-to-clone>/.claude/worktrees/560-read-only-
    tests/fixtures/evidence-560-behaviour.evidence.md:161:    cd /tmp && D=$(mktemp -d) && cd $D && git init -q . && echo hi>a.txt && F=<path-to-clone>/.claude/worktrees/560-read-only-commands-hold-no-slot/plugins/factory/scripts/factory.py; fo
    tests/fixtures/evidence-560-behaviour.evidence.md:171:    Shell cwd was reset to <path-to-clone>/.claude/worktrees/560-read-only-commands-hold-no-slot

### Call 20

Command:
    sed -n 1,60p tests/test_evidence_record.py; sed -n 2400,2470p tests/test_factory_agent.py
Exit: 0
Output:
        ) == "behaviour 1 never-run\n"
        assert (folder / factory.run_records.MENDED).read_text(encoding="utf-8") == "behaviour 1\n"
        assert _never_ran_rows(folder) == [{
            "mend": "behaviour 1", "reply": "reviews/round-1/behaviour.md", "cited": cited,
            "shape": "pipe", "named": [ran],
        }], "the reply was written over after the line was read"  # fmt: skip
        assert problem.endswith(f"`{cited}`: {factory.evidence.CITED_NEVER_RAN}; it ran `{ran}`")
        assert reply.read_text(encoding="utf-8") == again


    @pytest.mark.portable
    def test_only_a_never_ran_refusal_is_recorded(tmp_path, capsys, monkeypatch) -> None:
        """490 R2: a mend whose causes are others writes no line, and of a stop's citations only the
        never-ran ones get one: never a file read cited (`read-cited`). A reply that repeats the one
        it replaced, its session having run none of it, is never ran like any other (550 R14)."""
        ev = factory.evidence
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _report(root, 1, "Built it.\n\n## Evidence\n\n$ ./check.sh\n")
        calls = [{"command": "./check.sh", "exit": 1, "why": None, "output": "1 failed"}]

### Call 21

Command:
    tail -30 tests/test_evidence_record.py; grep -n "DENIED =\|^NOT_EXEC\|NOT_EXECUTED" tests/test_evidence_record.py | head
Exit: 0
Output:
        """550 R9: a `$ ` line a call printed is copied output only when no reading finds a run: a red
        `X` cited as `cd <dir> && X` is red though a call printed that very line, and so is a chain's
        red command and one inside a call kept whole."""
        ev = factory.evidence
        chain = f"ruff check . ; {PYTEST}"
        red = _call(PYTEST, 1)
        for cited, ran, words in (
            (f"cd /opt/x && {PYTEST}", [red], ev.CITED_RED_RUN),
            (chain, [_call("ruff check .", 0), red], ev.CITED_RED_RUN),
            (PYTEST, [_call(f"n=$({PYTEST})", 0)], ev.CITED_PART_RUN),
        ):
            printed = _call("cat build/round-0.md", 0, f"## Evidence\n$ {cited}\nexit: 0")
            reply = f"Done.\n\n## Evidence\n\n$ {cited}\n$ cat build/round-0.md\n"
            found = _judged(tmp_path, "build/round-1.md", reply, [printed, *ran])
            assert len(found) == 1 and words in found[0], (cited, found)
            assert _judged(tmp_path, "build/round-1.md", reply, [printed]) == [], "copied, no run"
    153:    assert refused["why"].startswith(factory.evidence.NOT_EXECUTED)
    1488:DENIED = "Permission for this action was denied by the Claude Code auto mode classifier. Reason: x"
    1549:    assert call["why"] == f"{factory.evidence.NOT_EXECUTED}pwsh exited with code 1"
    1559:    as 402 reads it, the hook's words its `why`, never `NOT_EXECUTED`."""

### Call 22

Command:
    cat >> tests/test_evidence_record.py <<'EOF'


    # ---------------------------------------------------------------- 563: a behaviour check's record

    LISTED = (
        "VERDICT: PASS\n\nIt ran.\n\n## Evidence\n\n"
        "- `$ uv run --quiet --script scripts/sdlc.py tune > /tmp/tune.json` — exit 0, 31768 bytes.\n"
        "- `$ git status --short` — shows the modified docs.\n"
    )


    @pytest.mark.portable
    def test_a_behaviour_check_is_judged_by_its_record_alone(tmp_path) -> None:
        """563: a behaviour check passes on its vouched record when its latest run holds a call that
        started and gave an exit, whatever its `## Evidence` says, or with none: citations written as
        list items, one never run, or no section at all. A red run is still a finding, never a stop.
        A builder's list-item citations still stop as ever."""
        rel = "reviews/round-1/behaviour.md"
        ran = [_call("git status --short", 0), _call("npm run e2e", 1)]
        for reply in (LISTED, "VERDICT: PASS\n\nIt ran.\n",
                      "VERDICT: PASS\n\n## Evidence\n\n$ never-ran --at-all\n"):  # fmt: skip
            assert _judged(tmp_path, rel, reply, ran, role="behaviour") == [], reply
            root = tmp_path / "repo"
            folder = root / ".sdlc" / "work" / NAME
            assert factory.evidence.never_ran_findings(root, folder, folder / rel, "behaviour") == []
        # An earlier run that ran nothing, then one that ran: the latest decides.
        assert _judged(tmp_path, rel, LISTED, [], ran, role="behaviour") == []
        found = _judged(tmp_path, "build/round-1.md", LISTED, ran)
        assert found == [f"build/round-1.md's {factory.evidence.EVIDENCE_CITES_NOTHING} (`$ <command>`)"]


    @pytest.mark.portable
    def test_a_behaviour_check_that_ran_nothing_stops(tmp_path) -> None:
        """563: a behaviour check whose latest run holds no call that started and gave an exit (none,
        only the harness's refusals, only calls with no exit) stops in words saying its session ran no
        command, whatever it cites; one with no record, or one the script didn't write, still stops
        naming the record."""
        ev = factory.evidence
        rel = "reviews/round-1/behaviour.md"
        words = (f"{rel}: {ev.RAN_NOTHING}, by its {ev.EVIDENCE_NO_RECORD}, "
                 "build/round-1.behaviour.evidence.md")  # fmt: skip
        refused = _call("git status", None, why=DENIED)
        background = _call("npm run e2e", None, why="it ran in the background")
        for runs in ([[]], [[refused]], [[background]], [[_call("ls", 0)], [refused]]):
            assert _judged(tmp_path, rel, LISTED, *runs, role="behaviour") == [words], runs
        assert factory.mend_causes("behaviour", [words]) == ["no-evidence"]
        root = tmp_path / "repo"
        folder = root / ".sdlc" / "work" / NAME
        record = ev.evidence_record(folder, folder / rel)
        record.unlink()
        [missing] = ev.evidence_problems(root, folder, folder / rel, "behaviour")
        assert ev.EVIDENCE_NO_RECORD in missing and "no " in missing, missing
        record.write_text("# Evidence\n\n## Run 1\n\n### Call 1\n\nCommand:\n    ls\nExit: 0\n", "utf-8")
        [forged] = ev.evidence_problems(root, folder, folder / rel, "behaviour")
        assert "isn't one the script wrote" in forged, forged


    @pytest.mark.parametrize("change", ["560", "561"])
    def test_560_and_561_behaviour_checks_pass(tmp_path, change) -> None:
        """563: 560's and 561's round-1 behaviour replies, which cite as list items, and their
        records, read again: no evidence problem, since each session ran its commands."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        reply = folder / "reviews" / "round-1" / "behaviour.md"
        record = folder / "build" / "round-1.behaviour.evidence.md"
        for path, name in ((reply, f"evidence-{change}-behaviour.md"),
                           (record, f"evidence-{change}-behaviour.evidence.md")):  # fmt: skip
            path.parent.mkdir(parents=True, exist_ok=True)
            text = (FIXTURES / name).read_text(encoding="utf-8")
            if path == record:
                factory._vouch(root, folder, path, text)
            path.write_text(text, encoding="utf-8", newline="\n")
        assert "- `$ " in reply.read_text(encoding="utf-8"), "the list-item shape"
        assert factory.evidence.evidence_problems(root, folder, reply, "behaviour") == []
    EOF
    uv run --group dev pytest -q -n 2 tests/test_evidence_record.py -k "record_alone or ran_nothing or 560_and_561" 2>&1 | tail -15
Exit: 75
Output:
    563-behaviour-evidence-by-what-ran: the machine's slots stayed short for 302.1s, so the command didn't run

### Call 23

Command:
    grep -c "563: a behaviour check's record" tests/test_evidence_record.py
Exit: 0
Output:
    0

### Call 24

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py -k "record_alone or ran_nothing or 560_and_561" 2>&1 | tail -15
Exit: 0
Output:
                path.write_text(text, encoding="utf-8", newline="\n")
            assert "- `$ " in reply.read_text(encoding="utf-8"), "the list-item shape"
    >       assert factory.evidence.evidence_problems(root, folder, reply, "behaviour") == []
    E       assert ['reviews/rou... <command>`)'] == []
    E
    E         Left contains one more item: "reviews/round-1/behaviour.md's `## Evidence` cites no command (`$ <command>`)"
    E         Use -v to get more diff

    tests/test_evidence_record.py:2590: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_behaviour_check_is_judged_by_its_record_alone
    FAILED tests/test_evidence_record.py::test_a_behaviour_check_that_ran_nothing_stops
    FAILED tests/test_evidence_record.py::test_560_and_561_behaviour_checks_pass[560]
    FAILED tests/test_evidence_record.py::test_560_and_561_behaviour_checks_pass[561]
    4 failed, 113 deselected in 1.15s

### Call 25

Command:
    grep -n '(evidence.EVIDENCE_CITES_NOTHING, "no-evidence")' plugins/factory/scripts/factory.py
Exit: 0
Output:
    9915:    (evidence.EVIDENCE_CITES_NOTHING, "no-evidence"), (evidence.EVIDENCE_NO_RECORD, "no-record"),

### Call 26

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py -k "record_alone or ran_nothing or 560_and_561" 2>&1 | tail -15
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 113 deselected in 36.59s

### Call 27

Command:
    grep -n "evidence_mend(\|\"mend\", \"evidence\"\|def reviewer_told" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:2952:def reviewer_told(problems: list[str], folder: Path, reply: Path) -> str:
    plugins/factory/scripts/factory.py:2959:    return verdict_told(reply) if verdict_unread(reply) else evidence_mend(problems, where)
    plugins/factory/scripts/factory.py:9862:        return evidence_mend(state["problems"], where), folder / where, False
    plugins/factory/scripts/factory.py:9867:            + evidence_mend(state["problems"], where),
    plugins/factory/scripts/factory.py:9889:        told = evidence_mend(state["problems"], where)
    plugins/factory/scripts/factory.py:9981:    start with its path, the rule `evidence_mend()` keeps (290 R3)."""
    plugins/factory/scripts/factory.py:9990:def evidence_mend(problems: list[str], where: str) -> str:
    plugins/factory/scripts/factory.py:9994:        "mend", "evidence", problems="; ".join(p for p in problems if p.startswith(where))
    plugins/factory/scripts/factory.py:10119:        told = evidence_mend(state["problems"], f"reviews/land-{n}/{role}.md")
    plugins/factory/scripts/patch_round.py:549:        else factory.evidence_mend(v["problems"], reply.relative_to(folder).as_posix())

### Call 28

Command:
    sed -n 2945,2962p plugins/factory/scripts/factory.py; sed -n 10105,10125p plugins/factory/scripts/factory.py; sed -n 535,552p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
            # found: the reviewer's `land-review`, the arbiter's `land-arbitrate`.
            cfg, _ = load_config(root)
            state = landing.land_verdict(root, folder, cfg, n)
                prompt += "\n\n" + factory.prompt_part("common", "versions", versions=versions)
            return f"{prompt}\n\n{factory.check_line(folder)}", report, False
        if task == "patch-fix":
            told = factory.prompt_part("patch", "fix", round=k, rel=rel)
            return f"{told}\n\n{factory.check_line(folder)}", report, True
        if task == "patch-review":
            _, paths = _patch_diff(root, ask["base"])
            listed = ", ".join(paths or []) or "none"
            told = factory.prompt_part("patch-review", "main", round=k, base=ask["base"], paths=listed)
            return head + told, where / f"{role}.md", False
        reply = report if role == "builder" else where / f"{role}.md"
        told = (
            factory.reviewer_told(v["problems"], folder, reply)
            if role != "builder"
            else factory.evidence_mend(v["problems"], reply.relative_to(folder).as_posix())
        )
        return told, reply, False

### Call 29

Command:
    sed -n 9988,9998p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def evidence_mend(problems: list[str], where: str) -> str:
        """The evidence mend's prompt for the reply at `where`, naming every problem found in it
        (those starting with its path), joined by `; `, and no other reply's."""
        return prompt_part(
            "mend", "evidence", problems="; ".join(p for p in problems if p.startswith(where))
        )


    def _land_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:

### Call 30

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py -k "mend_says_what or mend_names_each" 2>&1 | tail -8
Exit: 0
Output:
    E       assert not True
    E        +  where True = isinstance('prompts/mend.md, part behaviour-evidence: a part the script never sends', str)

    tests/test_prompts.py:144: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_the_evidence_mend_names_each_problem
    FAILED tests/test_evidence_record.py::test_a_behaviour_mend_says_what_the_script_checks
    2 failed, 116 deselected in 16.30s

### Call 31

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py -k "mend_says_what or mend_names_each" 2>&1 | tail -8
Exit: 75
Output:
    563-behaviour-evidence-by-what-ran: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 32

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py -k "mend_says_what or mend_names_each" 2>&1 | tail -8
Exit: 75
Output:
    563-behaviour-evidence-by-what-ran: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 33

Command:
    grep -n "_wrong(" plugins/factory/scripts/*.py tests/*.py
Exit: 75
Output:
    563-behaviour-evidence-by-what-ran: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 34

Command:
    git grep -n -i "behaviour" -- docs/REFERENCE.md plugins/factory/README.md docs/FEATURES.md docs/PROCESS.md | grep -i "cit\|\$ <command>\|evidence" | head -30
Exit: 0
Output:
    plugins/factory/README.md:1124:                                build/round-<N>.behaviour.evidence.md and build/land-<n>…

### Call 35

Command:
    git grep -n -i "evidence" -- docs/REFERENCE.md plugins/factory/README.md | grep -i "cite\|cited\|citation\|never ran\|never-ran" | head -30
Exit: 0
Output:
    docs/REFERENCE.md:2460:`runs/mend-causes` (a missing `## Evidence`, a citation never run, a file read with Read cited
    plugins/factory/README.md:720:  `## Evidence`: each command its claims rest on, cited as `$ <command>`. The agent never copies an
    plugins/factory/README.md:724:  citation against that record (`evidence_problems()`), never the reply's own lines. A citation the
    plugins/factory/README.md:1693:redaction, a reply's citations, the refusals' words and `evidence_problems()`, the one judge)

### Call 36

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py tests/test_factory_depth.py tests/test_skills.py tests/test_prompts.py 2>&1 | grep -E "^FAILED|passed|failed" | head -40
Exit: 75
Output:
    563-behaviour-evidence-by-what-ran: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 37

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py tests/test_factory_depth.py tests/test_skills.py tests/test_prompts.py 2>&1 | grep -E "^FAILED|passed|failed" | head -40
Exit: 0
Output:
    FAILED tests/test_evidence_record.py::test_other_citations_read_as_before - A...
    FAILED tests/test_evidence_record.py::test_a_citation_within_a_call_counts_as_run
    FAILED tests/test_evidence_record.py::test_a_cited_chain_is_read_as_its_commands
    FAILED tests/test_evidence_record.py::test_a_command_inside_an_unsplit_call
    FAILED tests/test_factory_depth.py::test_no_agent_prompt_lets_a_read_leave_its_exit_off
    FAILED tests/test_factory_depth.py::test_the_behaviour_check_owes_evidence_too
    FAILED tests/test_skills.py::test_what_runs_the_change_shows_its_evidence_and_never_runs_checks
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[land-mend-arbiter]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[land-mend-evidence]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[land-mend-verdict]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[land-reask-evidence]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-approver]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-arbiter]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-behaviour]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-builder]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-confirm]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-no-change]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-no-decision]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-no-verdict]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-reason]

### Call 38

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py tests/test_factory_depth.py tests/test_skills.py tests/test_prompts.py > /tmp/563-t1.log 2>&1; grep -E "^FAILED|passed|failed" /tmp/563-t1.log | tail -8; grep -n "recorded copy\|RECORDED\|--update\|regenerat" tests/test_prompts.py | head
Exit: 0
Output:
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[patch-mend-builder]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[patch-mend-verdict]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[reask-builder]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[reask-verdict]
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - AssertionE...
    FAILED tests/test_prompts.py::test_land_mend_is_refused_on_either_of_its_files[mend]
    FAILED tests/test_prompts.py::test_land_mend_is_refused_on_either_of_its_files[land-review]
    43 failed, 869 passed in 44.66s
    1:"""The factory's agent prompts: every task's prompt, on fixtures, is the text in its recorded copy,
    31:RECORDED = Path(__file__).resolve().parent / "prompts"
    625:    """`told` against its recorded copy at `path`; with `record`, the copy written from `told`
    637:    """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
    640:    _check_recorded(told, RECORDED / f"{name}.txt", record)
    656:    """A recorded copy no case renders is a branch the golden test no longer covers."""
    657:    assert sorted(p.stem for p in RECORDED.glob("*.txt")) == sorted(CASES)
    850:        assert told == (RECORDED / f"{name}.txt").read_text(encoding="utf-8")
    862:    assert told == (RECORDED / "build.txt").read_text(encoding="utf-8")
    895:    assert plain == (RECORDED / "decided-builder.txt").read_text(encoding="utf-8")

### Call 39

Command:
    sed -n 600,660p tests/test_prompts.py; grep -n "A mend-verdict\|mend-approver\]" -A12 /tmp/563-t1.log | head -40
Exit: 0
Output:
    703-    def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
    704-        """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
    705->       told = _render(name, tmp_path, monkeypatch)
    706-               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    707-
    708-tests/test_prompts.py:638:
    --
    1381:FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-approver]
    1382-FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-arbiter]
    1383-FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-behaviour]
    1384-FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-builder]
    1385-FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-confirm]
    1386-FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-no-change]
    1387-FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-no-decision]
    1388-FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-no-verdict]
    1389-FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-reason]
    1390-FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-risk]
    1391-FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-unrun]
    1392-FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-verdict]
    1393-FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[patch-mend-builder]

### Call 40

Command:
    sed -n 708,760p /tmp/563-t1.log | grep -E "^E|Error" | head; grep -n "test_every_prompt_part_is_rendered" -A40 /tmp/563-t1.log | grep "^[0-9]*-E" | head
Exit: 0
Output:
    E       AssertionError: prompts/mend.md, part behaviour-evidence: a part the script never sends
    E       assert not True
    E        +  where True = isinstance('prompts/mend.md, part behaviour-evidence: a part the script never sends', str)
    tests/test_prompts.py:144: AssertionError
    1317-E       AssertionError: prompts/mend.md, part behaviour-evidence: a part the script never sends
    1318-E       assert not True
    1319-E        +  where True = isinstance('prompts/mend.md, part behaviour-evidence: a part the script never sends', str)

### Call 41

Command:
    grep -n "never sends" -B25 plugins/factory/scripts/factory.py | grep -n "re.compile\|SENT\|def \|findall" 
Exit: 0
Output:
    3:8293-def _prompt_file(name: str) -> dict[str, str] | str:

### Call 42

Command:
    sed -n 8260,8330p plugins/factory/scripts/factory.py
Exit: 0
Output:
                    return f"{shown}, part {key}: there twice"
                found[key] = []
            elif key is not None:
                found[key].append(line)
        for key in sorted(found.keys() - declared.keys()):
            return f"{shown}, part {key}: a part the script never sends"
        for key in sorted(declared.keys() - found.keys()):
            return f"{shown}, part {key}: missing, and the script sends it"
        parts = {}
        for key, lines in found.items():
            body = "\n".join(lines).strip("\n")
            template = Template(body)
            if not template.is_valid():
                return f"{shown}, part {key}: a $ that names no placeholder (write $$ for a $)"
            named = set(template.get_identifiers())
            if extra := sorted(named - declared[key]):
                shown_names = ", ".join(f"${{{n}}}" for n in extra)
                return f"{shown}, part {key}: names {shown_names}, which the script doesn't fill"
            if unnamed := sorted(declared[key] - named):
                shown_names = ", ".join(f"${{{n}}}" for n in unnamed)

### Call 43

Command:
    grep -n '"mend": {' plugins/factory/scripts/factory.py
Exit: 0
Output:
    8245:        "mend": {"evidence": "problems", "verdict": "", "no-verdict": "", "no-change": "",

### Call 44

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_prompts.py > /tmp/563-t2.log 2>&1; grep -E "^FAILED|passed|failed" /tmp/563-t2.log | tail -12
Exit: 0
Output:
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[land-mend-evidence]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[land-reask-evidence]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-behaviour]
    3 failed, 103 passed in 1.74s

### Call 45

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -p no:xdist tests/test_prompts.py -k "land-mend-evidence or land-reask-evidence or mend-behaviour" 2>&1 | tail -3; git diff tests/prompts/
Exit: 0
Output:
    +Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review landing round 1: the change was rebased onto main, with no conflict. Review its whole diff: `git diff f0f0f0f...HEAD`, from the commit this round rebased the change onto
    \ No newline at end of file
    diff --git a/tests/prompts/land-reask-evidence.txt b/tests/prompts/land-reask-evidence.txt
    index f04e8e34..7085da01 100644
    --- a/tests/prompts/land-reask-evidence.txt
    +++ b/tests/prompts/land-reask-evidence.txt
    @@ -1 +1 @@
    -Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review landing round 1: the change was rebased onto main, with no conflict. Review its whole diff: `git diff f0f0f0f...HEAD`, from the commit this round rebased the change onto
    \ No newline at end of file
    +Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review landing round 1: the change was rebased onto main, with no conflict. Review its whole diff: `git diff f0f0f0f...HEAD`, from the commit this round rebased the change onto
    \ No newline at end of file
    diff --git a/tests/prompts/mend-behaviour.txt b/tests/prompts/mend-behaviour.txt
    index ce0f1f4b..ac5c4643 100644
    --- a/tests/prompts/mend-behaviour.txt
    +++ b/tests/prompts/mend-behaviour.txt
    @@ -1 +1 @@
    -Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review round 1. The script can't accept your evidence: reviews/round-1/behaviour.md: `npm test` has no `exit:` line. Run each command named again, then reply again, the whole r
    \ No newline at end of file
    +Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review round 1. The script can't accept your evidence: reviews/round-1/behaviour.md: `npm test` has no `exit:` line. It reads none of your reply's lines for it: it checks only
    \ No newline at end of file

### Call 46

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py tests/test_factory_depth.py tests/test_skills.py tests/test_prompts.py > /tmp/563-t3.log 2>&1; grep -E "^FAILED|passed|failed" /tmp/563-t3.log | tail -25; grep -n "^tests/test_evidence_record.py:[0-9]*: \|^tests/test_factory_depth.py:[0-9]*: \|^tests/test_skills.py:[0-9]*: " /tmp/563-t3.log
Exit: 0
Output:
    FAILED tests/test_skills.py::test_what_runs_the_change_shows_its_evidence_and_never_runs_checks
    18 failed, 894 passed in 42.12s
    38:tests/test_evidence_record.py:772: AssertionError
    53:tests/test_evidence_record.py:867: AssertionError
    80:tests/test_evidence_record.py:1080: AssertionError
    107:tests/test_evidence_record.py:1278: AssertionError
    146:tests/test_evidence_record.py:1379: AssertionError
    177:tests/test_evidence_record.py:1403: AssertionError
    199:tests/test_evidence_record.py:1465: AssertionError
    215:tests/test_evidence_record.py:1485: AssertionError
    240:tests/test_evidence_record.py:1651: AssertionError
    255:tests/test_evidence_record.py:1738: AssertionError
    278:tests/test_evidence_record.py:1955: AssertionError
    298:tests/test_evidence_record.py:1970: AssertionError
    323:tests/test_evidence_record.py:2277: AssertionError
    355:tests/test_evidence_record.py:2396: AssertionError
    381:tests/test_evidence_record.py:2484: AssertionError
    401:tests/test_factory_depth.py:320: AssertionError
    419:tests/test_factory_depth.py:348: AssertionError
    442:tests/test_skills.py:2072: AssertionError

### Call 47

Command:
    grep -n "^>" /tmp/563-t3.log | head -40
Exit: 0
Output:
    28:>       assert found == [
    49:>           assert said in text, name
    71:>       assert _parted(tmp_path, "cat other.md", calls, "behaviour") == [
    102:>           assert len(found) == 1 and words in found[0], found
    141:>           assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], elsewhere
    172:>           assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], cited
    190:>           assert found == [
    210:>       assert text.count("Read tool is no command") == 1 and said in text
    234:>           assert factory.evidence.CITED_REFUSED in problem, problem
    250:>           assert len(found) == 1, (role, found)
    272:>                   assert len(found) == 1, (whole, role, found)
    290:>       assert _parted(tmp_path, "cat other.md", [kept], "behaviour") == [
    317:>           assert _never_ran(_parted(tmp_path, cited, [longer], "behaviour")), cited
    349:>                   assert _never_ran(_parted(tmp_path, cited, green[:2], role)), (cited, role)
    375:>           assert len(found) == 1 and ev.CITED_NO_EXIT in found[0], (ran, found)
    397:>               assert "as `$ <command>`" in text, path.name
    413:>       assert out["next"] == "stop"
    434:>           assert "as `$ <command>`" in " ".join(prompt.split()), "244 R12, 550 R15"

### Call 48

Command:
    sed -n 102p /tmp/563-t3.log; sed -n 80,102p /tmp/563-t3.log | grep -n "def test\|behaviour" | head
Exit: 0
Output:
    >           assert len(found) == 1 and words in found[0], found
    6:    def test_a_citation_through_its_heredoc_is_its_call_s_first_commands(tmp_path) -> None:
    8:        through that line, so the call that ran all of it holds it as its first commands: the behaviour
    15:            rel = "reviews/round-1/behaviour.md"
    16:            assert _judged(tmp_path, rel, reply, ran, role="behaviour") == [], cited
    22:            found = _parted(tmp_path, whole, [_call(whole, None, why=why)], "behaviour")

### Call 49

Command:
    grep -n "def test_a_citation_through_its_heredoc_is_its_call_s_first_commands" tests/test_evidence_record.py
Exit: 0
Output:
    1270:def test_a_citation_through_its_heredoc_is_its_call_s_first_commands(tmp_path) -> None:

### Call 50

Command:
    grep -n "def test_a_placeholder_citation_matches_its_checkouts_run\|def test_a_worktree_citation_borrows_no_other_checkouts_run\|def test_a_cited_file_read_never_run_says_so\|def test_the_behaviour_brief_names\|def test_a_citation_only_refused\|def test_a_hook_refused_call_cited_plainly\|def test_a_citation_inside_a_call_kept_whole\|def test_other_citations_read_as_before\|def test_a_citation_within_a_call_counts\|def test_a_cited_chain_is_read\|def test_a_command_inside_an_unsplit" tests/test_evidence_record.py
Exit: 75
Output:
    563-behaviour-evidence-by-what-ran: memory stayed short for 304.3s, so the command didn't run

### Call 51

Command:
    grep -n "def test_a_citation_only_refused\|def test_a_hook_refused_call_cited_plainly\|def test_a_citation_inside_a_call_kept_whole\|def test_other_citations_read_as_before\|def test_a_citation_within_a_call_counts\|def test_a_cited_chain_is_read\|def test_a_command_inside_an_unsplit" tests/test_evidence_record.py
Exit: 0
Output:
    1639:def test_a_citation_only_refused_says_to_rerun_it_alone(tmp_path) -> None:
    1735:def test_a_hook_refused_call_cited_plainly_says_a_hook_refused_it(tmp_path) -> None:
    1945:def test_a_citation_inside_a_call_kept_whole_says_so(tmp_path) -> None:
    1965:def test_other_citations_read_as_before(tmp_path) -> None:
    2265:def test_a_citation_within_a_call_counts_as_run(tmp_path) -> None:
    2377:def test_a_cited_chain_is_read_as_its_commands(tmp_path) -> None:
    2471:def test_a_command_inside_an_unsplit_call(tmp_path) -> None:

### Call 52

Command:
    grep -n "def _round" -A40 tests/factory_helpers.py | grep -n "evidence\|behaviour\|def " | head
Exit: 0
Output:
    1:206:def _round(root: Path, n: int, **verdicts: str) -> None:
    14:219-def _main_moves(root: Path, *names: str) -> None:
    27:232-def _verdicts(root, capsys, head=None) -> dict:
    34:239-def _record(root, capsys, head: str) -> tuple[int, dict]:
    38:243-def _head(root: Path) -> str:

### Call 53

Command:
    grep -n "^from\|^import" tests/test_factory_depth.py
Exit: 0
Output:
    12:from __future__ import annotations
    14:import json
    15:from pathlib import Path
    17:import pytest
    18:from factory_helpers import (

### Call 54

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py tests/test_factory_depth.py tests/test_skills.py tests/test_prompts.py > /tmp/563-t4.log 2>&1; grep -E "^FAILED|passed|failed" /tmp/563-t4.log | tail -12
Exit: 0
Output:
    912 passed in 45.15s

### Call 55

Command:
    echo "cpus=${SDLC_CPUS:-unset}"; ls tests | grep -E "factory|land|patch|train|mend|run_state" | tr '\n' ' '
Exit: 0
Output:
    cpus=1
    factory_helpers.py test_factory_agent.py test_factory_decisions.py test_factory_depth.py test_factory_docs.py test_factory_edits.py test_factory_eval.py test_factory_gate.py test_factory_loop.py test_factory_park.py test_factory_seed.py tes

### Call 56

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_agent.py tests/test_factory_loop.py tests/test_patch_round.py tests/test_land.py tests/test_factory_docs.py > /tmp/563-t5.log 2>&1; grep -E "^FAILED|passed|failed" /tmp/563-t5.log | tail -15
Exit: 0
Output:
            _report(root, 1, "Built it. The gate passed.\n")
            _report(root, 1, "Built it. The gate passed.\n")
    FAILED tests/test_factory_agent.py::test_a_spent_mend_names_reask_not_rerun[behaviour]
    FAILED tests/test_factory_agent.py::test_a_spent_reask_names_hand[behaviour]
    FAILED tests/test_factory_agent.py::test_a_mixed_stop_mends_first_then_reasks
    FAILED tests/test_factory_agent.py::test_start_names_a_reask_in_its_question
    FAILED tests/test_factory_agent.py::test_each_mend_cause_comes_from_its_own_stop[read-cited]
    FAILED tests/test_factory_agent.py::test_a_never_ran_mend_records_each_refused_citation
    FAILED tests/test_factory_agent.py::test_the_never_ran_record_is_written_as_the_evidence_record_is
    FAILED tests/test_factory_loop.py::test_a_stop_names_its_way - AssertionError...
    FAILED tests/test_land.py::test_a_landing_mend_records_its_cause_beside_its_line
    9 failed, 800 passed in 592.06s (0:09:52)

### Call 57

Command:
    grep -n "^tests/test_[a-z_]*.py:[0-9]*: " /tmp/563-t5.log; grep -n "def _stop_of\|def _behaviour_stop\|def _evidence_stop" tests/test_factory_agent.py tests/factory_helpers.py | head
Exit: 0
Output:
    31:tests/test_factory_agent.py:1832: KeyError
    51:tests/test_factory_agent.py:1845: KeyError
    75:tests/test_factory_agent.py:1857: AssertionError
    103:tests/test_factory_agent.py:1993: AssertionError
    123:tests/test_factory_agent.py:2283: AssertionError
    144:tests/test_factory_agent.py:2443: KeyError
    172:tests/test_factory_agent.py:2519: AssertionError
    207:tests/test_factory_loop.py:614: AssertionError
    242:tests/test_land.py:5089: AssertionError

### Call 58

Command:
    sed -n 1,60p tests/test_factory_agent.py | grep -n "_recorded\|from factory_helpers"; grep -n "It ran fine" tests/test_factory_agent.py tests/test_factory_loop.py tests/test_land.py
Exit: 0
Output:
    19:from factory_helpers import (
    tests/test_factory_agent.py:1804:            "VERDICT: PASS\n\nIt ran fine.\n", encoding="utf-8", newline="\n"
    tests/test_factory_agent.py:1855:    (reviews / "behaviour.md").write_text("VERDICT: PASS\n\nIt ran fine.\n", encoding="utf-8")
    tests/test_factory_loop.py:612:    behaviour.write_text("VERDICT: PASS\n\n## Notes\n\nIt ran fine.\n", encoding="utf-8")

### Call 59

Command:
    grep -n "_recorded" tests/test_factory_loop.py | head -3; grep -n "^from factory_helpers import" -A3 tests/test_factory_loop.py
Exit: 75
Output:
    563-behaviour-evidence-by-what-ran: the machine's slots stayed short for 303.7s, so the command didn't run

### Call 60

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_agent.py tests/test_factory_loop.py tests/test_land.py -k "spent or mixed_stop or names_a_reask or mend_cause or never_ran or stop_names_its_way or landing_mend_records" > /tmp/563-t6.log 2>&1; grep -E "^FAILED|passed|failed|^E " /tmp/563-t6.log | tail -15
Exit: 75
Output:
    563-behaviour-evidence-by-what-ran: the machine's slots stayed short for 304s, so the command didn't run

### Call 61

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_agent.py tests/test_factory_loop.py tests/test_land.py -k "spent or mixed_stop or names_a_reask or mend_cause or never_ran or stop_names_its_way or landing_mend_records" > /tmp/563-t6.log 2>&1; grep -E "^FAILED|passed|failed|^E " /tmp/563-t6.log | tail -15
Exit: 0
Output:
    37 passed, 714 deselected in 130.24s (0:02:10)

### Call 62

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py -k "ran_nothing_stops" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: [[{'command': 'git status', 'exit': None, 'why': 'Permission for this action was denied by the Claude Code auto mode classifier. Reason: x', 'output': ''}]]
    E           assert [] == ['reviews/rou....evidence.md']
    E
    E             Right contains one more item: 'reviews/round-1/behaviour.md: its session ran no command, by its evidence record, build/round-1.behaviour.evidence.md'

### Call 63

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py -k "ran_nothing_stops or record_alone" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: assert ['reviews/rou....evidence.md'] == []
    E
    E         Left contains one more item: 'reviews/round-1/behaviour.md: its session ran no command, by its evidence record, build/round-1.behaviour.evidence.md'
    E         Use -v to get more diff
    E           AssertionError: [[{'command': 'ls', 'exit': 0, 'why': None, 'output': ''}], [{'command': 'git status', 'exit': None, 'why': 'Permission for this action was denied by the Claude Code auto mode classifier. Reason: x', 'output': ''
    E           assert [] == ['reviews/rou....evidence.md']

### Call 64

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py -k "ran_nothing_stops" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert ['no-record'] == ['no-evidence']
    E
    E         At index 0 diff: 'no-record' != 'no-evidence'
    E         Use -v to get more diff

### Call 65

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py -k "mend_says_what" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: Change folder: .sdlc/work/008-reopen-drafts. Worktree: <tmp>/pytest-of-<user>/pytest-1127/test_a_behaviour_mend_says_wha0/behaviour/repo. Review round 1. The scri
    E       assert ('it checks only that the record it writes of your session holds a command that started' in 'Change folder: .sdlc/work/008-reopen-drafts. Worktree: <tmp>/pytes...command run
    1 failed, 117 deselected in 0.39s

### Call 66

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py -k "evidence_prompts_ask" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert '**End with `## Evidence`:** what you ran and what it showed, in prose, for the approver and the person to read. The s...sion holds a command that started and gave an exit. A command that failed is your eviden
    1 failed, 117 deselected in 0.39s

### Call 67

Command:
    grep -n "spec_from_file_location\|^factory = \|^sdlc = \|module_from_spec" tests/factory_helpers.py | head
Exit: 0
Output:
    22:    spec = importlib.util.spec_from_file_location(name, path)
    23:    mod = importlib.util.module_from_spec(spec)
    28:factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    29:sdlc = _load("sdlc_for_factory", ROOT / "scripts" / "sdlc.py")

### Call 68

Command:
    mkdir -p /tmp/563-replay && cat > /tmp/563-replay/replay.py <<'EOF'
    """563: replay every behaviour reply with a record in history through the new judge."""
    import importlib.util, subprocess, sys, tempfile
    from pathlib import Path

    repo = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("f563", repo / "plugins/factory/scripts/factory.py")
    factory = importlib.util.module_from_spec(spec); sys.modules["f563"] = factory; spec.loader.exec_module(factory)
    factory.vouched = lambda root, folder, path: True  # each was vouched when written
    ev = factory.evidence

    def git(*a):
        return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, encoding="utf-8").stdout

    paths = sorted(set(p for p in git("log", "--all", "--format=", "--name-only", "--diff-filter=A", "--",
                                       ".sdlc/work/*/build/*.behaviour.evidence.md").split() if p))
    judged = passed = ran_nothing = other = 0
    for rec in paths:
        last = git("rev-list", "-1", "--all", "--", rec).strip()
        at = last if git("cat-file", "-t", f"{last}:{rec}").strip() == "blob" else f"{last}^"
        folder_rel, name = rec.split("/build/")
        kind_n = name.removesuffix(".behaviour.evidence.md")
        reply_rel = f"{folder_rel}/reviews/{kind_n}/behaviour.md"
        record_text, reply_text = git("show", f"{at}:{rec}"), git("show", f"{at}:{reply_rel}")
        if not record_text or not reply_text:
            continue
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            folder = root / ".sdlc/work" / Path(folder_rel).name
            (folder / "build").mkdir(parents=True); (folder / "reviews" / kind_n).mkdir(parents=True)
            (folder / "build" / name).write_text(record_text, encoding="utf-8")
            reply = folder / "reviews" / kind_n / "behaviour.md"
            reply.write_text(reply_text, encoding="utf-8")
            factory.evidence_redact = lambda r: ()
            found = ev.evidence_problems(root, folder, reply, "behaviour")
            calls = ev.read_evidence_record(record_text)
            runs = sum(1 for l in record_text.splitlines() if l.startswith("## Run "))
            started = any(c["run"] == runs and c["exit"] is not None for c in calls)
        judged += 1
        if not found:
            passed += 1
        elif started:
            other += 1; print("PROBLEM WITH A RUN:", reply_rel, found)
        else:
            ran_nothing += 1; print("ran nothing:", reply_rel)
    print(f"judged {judged}: passed {passed}, ran nothing {ran_nothing}, a problem though it ran {other}")
    sys.exit(1 if other else 0)
    EOF
    uv run --quiet --group dev python -I /tmp/563-replay/replay.py "$PWD"
Exit: 75
Output:
    563-behaviour-evidence-by-what-ran: the machine's slots stayed short for 304.1s, so the command didn't run

### Call 69

Command:
    ls /tmp/563-replay/ 2>&1
Exit: 75
Output:
    563-behaviour-evidence-by-what-ran: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 70

Command:
    uv run --quiet --group dev python -I /tmp/563-replay/replay.py <path-to-clone>/.claude/worktrees/563-behaviour-evidence-by-what-ran
Exit: 0
Output:
    judged 661: passed 661, ran nothing 0, a problem though it ran 0

### Call 71

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_factory_loop.py tests/test_land.py tests/test_skills.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_factory_loop.py tests/test_land.py tests/test_skills.py
Exit: 1
Output:
    2203 |     root = folder.parents[2]
         -     report, check = "build/round-1.md", "reviews/round-1/behaviour.md"
    2204 +     report, _check = "build/round-1.md", "reviews/round-1/behaviour.md"
    2205 |
         |
    note: This is an unsafe fix and may change runtime behavior

    E501 Line too long (101 > 100)
       --> tests/test_factory_depth.py:324:101
        |
    322 |     assert owing == ["builder.md", "resolver.md", "reviewer-behaviour.md"], owing
    323 |     for name in owing[:2]:
    324 |         assert "as `$ <command>`" in " ".join((FACTORY / "agents" / name).read_text("utf-8").split())
        |                                                                                                     ^
    325 |     behaviour = " ".join((FACTORY / "agents" / "reviewer-behaviour.md").read_text("utf-8").split())
    326 |     assert "$ <command>" not in behaviour and "in prose" in behaviour
        |

    Found 4 errors.
    1 unsafe fix available with `--fix --unsafe-fixes`.

### Call 72

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_factory_loop.py tests/test_land.py tests/test_skills.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_factory_loop.py tests/test_land.py tests/test_skills.py
Exit: 0
Output:
    All checks passed!
    8 files already formatted

### Call 73

Command:
    git grep -n "verdict rests on, as\|one you never ran is a stop\|behaviour check's citation\|behaviour check cites\|no-change\b.*unrun\|\"no-verdict\"" -- README.md docs plugins skills agents .sdlc/*.md | grep -v "^plugins/factory/scripts/factory.py" | head; git status --short
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/prompts/mend.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M tests/prompts/land-mend-evidence.txt
     M tests/prompts/land-reask-evidence.txt
     M tests/prompts/mend-behaviour.txt
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_skills.py
    ?? .sdlc/work/563-behaviour-evidence-by-what-ran/
    ?? tests/fixtures/evidence-560-behaviour.evidence.md
    ?? tests/fixtures/evidence-560-behaviour.md
    ?? tests/fixtures/evidence-561-behaviour.evidence.md
    ?? tests/fixtures/evidence-561-behaviour.md

### Call 74

Command:
    git grep -n -i "behaviour" -- plugins/factory/skills docs/REFERENCE.md docs/FEATURES.md | grep -i "evidence\|cite" | head
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md:309:report and behaviour check must end with its `## Evidence` (each command its claims rest on, which

### Call 75

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_skills.py tests/test_factory_docs.py tests/test_factory_depth.py tests/test_evidence_record.py tests/test_prompts.py tests/test_nothing_local.py tests/test_feature_map.py > /tmp/563-t7.log 2>&1; grep -E "^FAILED|passed|failed" /tmp/563-t7.log | tail -8
Exit: 0
Output:
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    1 failed, 977 passed in 90.47s (0:01:30)

### Call 76

Command:
    grep -n "test_the_factory_build_and_land_skills_stay_under_their_budgets" -A40 /tmp/563-t7.log | grep "^[0-9]*-E" | head -5
Exit: 0
Output:
    26-E           AssertionError: sdlc-factory:build's SKILL.md is 51012 bytes, past its 51000
    27-E           assert 51012 <= 51000

### Call 77

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_skills.py -k "budgets or shows_its_evidence" 2>&1 | tail -2
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 613 deselected in 0.07s

### Call 78

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_skills.py tests/test_factory_docs.py 2>&1 | tail -2
Exit: 0
Output:
    ..........                                                               [100%]
    658 passed in 18.38s

### Call 79

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_train.py tests/test_patch_lifecycle.py tests/test_register_lands.py > /tmp/563-t8.log 2>&1; grep -E "^FAILED|passed|failed" /tmp/563-t8.log | tail -8
Exit: 0
Output:
    Command did not complete within its 900s timeout and was moved to the background (ID: bdvczxkjm). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-563-behaviour-evidence-by-what-r

### Call 80

Command:
    for i in $(seq 160); do grep -qE "passed|failed|error" /tmp/563-t8.log 2>/dev/null && break; sleep 5; done; grep -E "^FAILED|passed|failed" /tmp/563-t8.log | tail -8
Exit: 0
Output:
    373 passed, 1 skipped in 1114.65s (0:18:34)

### Call 81

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py tests/test_factory_depth.py tests/test_skills.py tests/test_prompts.py tests/test_factory_docs.py
Exit: 0
Output:
    ........................................................................ [  7%]
    ........................................................................ [ 15%]
    ........................................................................ [ 22%]
    ........................................................................ [ 30%]
    ........................................................................ [ 37%]
    ........................................................................ [ 45%]
    ........................................................................ [ 52%]
    ........................................................................ [ 60%]
    ........................................................................ [ 67%]
    ........................................................................ [ 75%]
    ........................................................................ [ 82%]
    ........................................................................ [ 90%]
    ........................................................................ [ 98%]
    ...................                                                      [100%]
    955 passed in 86.33s (0:01:26)

### Call 82

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_agent.py tests/test_factory_loop.py tests/test_land.py -k "spent or mixed_stop or names_a_reask or mend_cause or never_ran or stop_names_its_way or landing_mend_records"
Exit: 0
Output:
    .....................................                                    [100%]
    37 passed, 714 deselected in 5.59s

## Run 2

Session: 04ca7a6f-b817-4b2d-8051-28b2864560ff
Task: fix

### Call 1

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_windows.py tests/test_evidence_record.py
Exit: 75
Output:
    563-behaviour-evidence-by-what-ran: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 2

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_windows.py tests/test_evidence_record.py
Exit: 0
Output:
    ........................................................................ [ 15%]
    ........................................................................ [ 31%]
    ........................................................................ [ 47%]
    ........................................................................ [ 63%]
    ........................................................................ [ 79%]
    ........................................................................ [ 95%]
    .....................                                                    [100%]
    453 passed in 68.71s (0:01:08)

### Call 3

Command:
    uv run --group dev ruff check tests/test_evidence_record.py && uv run --group dev ruff format --check tests/test_evidence_record.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted

