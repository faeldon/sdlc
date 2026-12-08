# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 68acb6f4-ca56-4a3c-920d-c5c81bf8cb0a
Task: build

### Call 1

Command:
    ls .sdlc/work/322-evidence-false-stops && cat .sdlc/work/322-evidence-false-stops/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Tell agents not to write `cd <path-to-clone> &&`.** AGENTS.md asks for the placeholder in place of any home path, and the placeholder was never the fault.
    - **Let a citation with only refused runs pass.** Then it would have no run in the record and no evidence behind it.

    ## Verification

    Run by the factory, with no person present:

    - `uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py`: all pass, including the new R1–R8 tests and 305's two `cd` tests unchanged.
    - `./check.sh`: ruff, the format check, the full pytest run and `claude plugin validate --strict`, all green.
    - `uv run --group dev pytest -q -m portable`: green. These are the tests CI's Windows job runs.

    For the person:

    - On the next factory run whose behaviour reviewer works in a scratch folder and cites its own worktree commands as `cd <path-to-clone> && …`, `verdicts` names no evidence problem for those citations. The board shows no `hand` or reask for
    - On the next run in auto mode, check the builder's evidence record: commands it cites appear as single calls in their own response. A refusal there shows up as a `refused` mend cause in `runs/mend-causes`, never as `never-run` or `no-exit`

    ?? .sdlc/work/322-evidence-false-stops/
    23e893be File 2026-12-08-19
    93faea67 File 2026-12-08-18
    431b017c Close 312-split-sdlc-py

### Call 2

Command:
    ls .sdlc/work/322-evidence-false-stops/runs; wc -l plugins/factory/scripts/evidence.py tests/test_evidence_record.py; cat plugins/factory/scripts/evidence.py
Exit: 0
Output:
    cited as `$ <command>`, exactly as it ran it (`cited_commands()`). The agent never copies an exit
    or output, and the reply's own `exit:` lines and copied output are never read (244).

    The record. After each run, `agent` reads every Bash call the session ran itself from its own
    `stream-json` stream (`session_calls()`, the only reader of its `tool_use` and `tool_result`
    entries; a sub-agent's calls left out) into the reply's evidence record,
    `build/<kind>-<n>.evidence.md` or `build/<kind>-<n>.<role>.evidence.md` (`evidence_record()`): one
    `## Run <k>` section a run,
    appended, never rewritten, each call's command, its real exit (`Exit: none (<why>)` when it has
    none: run in the background, refused, no result) and its output's last `EVIDENCE_TAIL` (20) lines.
    Each credential shape it holds (a private key block, a token, an `Authorization:<redacted>
    a `NAME=value` whose name holds a secret's word) is written as `<redacted>` (`SECRET_SHAPES`), in
    the command and in all of the output before the tail is cut; a record is committed, so a secret in
    it would be in history for good. Each version of the record is vouched for in the records ledger
    before it is written (`factory._vouch()`), and a record the script didn't write is never added to.

    The judgement (`evidence_problems()`, the one judge). Each citation is checked against the
    record's latest run of that exact command, runs of whitespace aside, an echoed exit
    ...
    </persisted-output>

### Call 3

Command:
    grep -n "def test_\|^def \|^[A-Z_]* = " tests/test_evidence_record.py | head -150
Exit: 0
Output:
    878:def test_a_negated_citation_expects_a_non_zero_exit(tmp_path) -> None:
    910:def test_a_negated_citation_of_a_part(tmp_path) -> None:
    929:def test_an_answer_record_is_a_vouched_record(tmp_path) -> None:
    946:PROBE = "python3 -I -c \"\nimport json\nprint(json.dumps({1: 2}))\nprint('done')\n\""
    949:def test_a_multi_line_citation_reads_as_it_ran(tmp_path) -> None:
    984:def test_the_latest_run_wins_whole_or_part(tmp_path) -> None:
    1005:def test_a_piped_part_says_how_to_cite_it(tmp_path) -> None:
    1034:def test_a_placeholder_citation_matches_its_checkouts_run(tmp_path) -> None:
    1066:def test_a_worktree_citation_borrows_no_other_checkouts_run(tmp_path) -> None:
    1094:PYTEST = "uv run --group dev pytest -q tests/test_a.py"
    1097:def test_a_cd_into_the_session_s_own_checkout_is_satisfied(tmp_path) -> None:
    1115:def _in_tree(tmp_path, cited: str, calls: list[dict]) -> list[str]:
    1134:def test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied(tmp_path) -> None:
    1154:def test_a_cd_elsewhere_still_has_to_have_run(tmp_path) -> None:
    1178:def test_a_negated_pipefail_red_tells_only_the_last_stage(tmp_path) -> None:
    1198:READ_WITH_READ = (
    1203:def test_a_cited_file_read_never_run_says_so(tmp_path) -> None:
    1224:def test_the_behaviour_brief_cites_only_what_ran_in_a_shell() -> None:
    1242:def test_the_behaviour_brief_names_the_placeholder_form() -> None:
    1254:def test_the_mend_markers_are_the_evidence_wordings() -> None:

### Call 4

Command:
    grep -n "def \|CITED_\|_stayed\|_home\|CD_MOVES_RE" plugins/factory/scripts/evidence.py | sed -n '1,200p'
Exit: 0
Output:
    640:        return None if exit else f"{CITED_RED_RUN} 0, where `!` expects a non-zero exit"
    641:    return f"{CITED_RED_RUN} {exit}" if exit else None
    649:CITED_NEVER_RAN = "the session never ran it"
    650:CITED_NO_EXIT = "its last run has no exit"
    651:CITED_PART_RUN = "it ran only as part of"
    652:CITED_RED_RUN = "its last run exited"
    661:def _reads_a_file(command: str) -> bool:
    676:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    712:    problems, citing, cited_home = [], 0, {own, BARE_CLONE}
    716:        rest = _home_cd(key, cited_home) if call is None and part is None else None
    717:        if rest is not None and _stayed(calls, own):
    729:                problems.append(f"{where}: `{shown}`: {CITED_NO_EXIT} ({call['why']})")
    733:                problems.append(f"{where}: `{shown}`: {CITED_PART_RUN} `{whole}`, whose "
    739:                problems.append(f"{where}: `{shown}`: {CITED_PART_RUN} `{whole}`, whose "
    750:            problems.append(f"{where}: `{shown}`: {CITED_NEVER_RAN}{ran}{read}")
    752:            problems.append(f"{where}: `{shown}`: {CITED_NO_EXIT} ({call['why']})")
    760:def write_evidence_record(
    795:def _result_text(content: object) -> str:
    808:def session_calls(stdout: str) -> list[dict] | None:
    852:def _read_result(call: dict, block: dict) -> None:

### Call 5

Command:
    git log --all --oneline -- '*313-host-skill-cases/build/round-3.behaviour.evidence.md' | head -3; f=$(git log --all --format=%H -1 -- '*313-host-skill-cases/build/round-3.behaviour.evidence.md'); p=$(git show --name-only --format= $f | grep round-3.behaviour.evidence); echo $p; git show $f:$p | grep -n -B3 -A3 "Shell cwd" | head -30
Exit: 0
Output:
    fatal: ambiguous argument ':': unknown revision or path not in the working tree.
    Use '--' to separate paths from revisions, like this:
    'git <command> [<revision>...] -- [<file>...]'

### Call 6

Command:
    cd <path-to-clone> && ls .claude/worktrees/ | head -30; ls .claude/worktrees/313-host-skill-cases/.sdlc/work/313-host-skill-cases/build 2>/dev/null | head
Exit: 0
Output:
    310-gate-faster
    311-kept-change-back-to-factory
    313-host-skill-cases
    315-encoding-on-windows
    316-accept-stops-counted-right
    319-designing-card-spec-step
    320-ugrep-o-ext
    321-fast-round-gate
    322-evidence-false-stops
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/322-evidence-false-stops

### Call 7

Command:
    grep -n -B12 -A2 "Shell cwd" <path-to-clone>/.claude/worktrees/313-host-skill-cases/.sdlc/work/313-host-skill-cases/build/round-3.behaviour.evidence.md | head -60
Exit: 0
Output:
    353-      "auto": true,
    354-      "limit": 5,
    355-      "warnings": []
    356-    }
    357:    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases
    358-
    359-### Call 7
    --
    480-    IN
    481-    uv run --group dev python "$S/make.py" "$S"
    482-    === make.py
    483-    import sys
    484-    from pathlib import Path
    485-    sys.path.insert(0, str(Path.cwd() / "tests"))
    486-    import test_land as t
    487-    base = Path(sys.argv[1]).resolve()
    488-    root = t._repo(base)
    489-    t._config(root, f'[cases]\nscope = "sh {base}/scope.sh {{base}}"\nrun = "sh {base}/run.sh {{base}} {{out}}"\n')
    490-    tree = t._ready(root, "reopen-drafts", "reopened")
    491-    print(tree)

### Call 8

Command:
    grep -n "def _own_folder\|def _placeholders\|MEND_CAUSE_NAMES\|MEND_MARKERS\|def mend_causes" -A6 plugins/factory/scripts/factory.py | head -120
Exit: 0
Output:
    7431-    (evidence.CITED_RED_RUN, "red-run"),
    --
    7435:def mend_causes(role: str, problems: list[str]) -> list[str]:
    7436-    """The causes of a mend or reask of `role` answering `problems` (290 R3): each problem's
    7437:    `MEND_MARKERS` cause, every arbiter problem `arbiter-answers`, one of no known shape `other`,
    7438:    and `other` alone when no problem names the reply. Each cause once, in `MEND_CAUSE_NAMES`
    7439-    order. Pure: `agent` records it in `runs/mend-causes`, which nothing in the run reads."""
    7440-    found = {
    7441-        "arbiter-answers"
    7442-        if role == "arbiter"
    7443:        else next((cause for marker, cause in MEND_MARKERS if marker in p), "other")
    7444-        for p in problems
    7445-    } or {"other"}
    7446:    return [c for c in MEND_CAUSE_NAMES if c in found]
    7447-
    7448-
    7449-def mend_problems(
    7450-    root: Path, folder: Path, cfg: dict, state: dict, task: str, target: Path
    7451-) -> list[str]:
    7452-    """The problems a mend or reask of the reply at `target` answers: those of the verdict state

### Call 9

Command:
    grep -rn "MEND_CAUSE_NAMES\|arbiter-answers\", \"other\|EVIDENCE_NAMES\|_stayed" --include=*.py . | grep -v "^./.claude" | head -30
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py

### Call 10

Command:
    git grep -n "MEND_CAUSE_NAMES\|EVIDENCE_NAMES\|_stayed\|\"arbiter-answers\", \"other\"" -- '*.py'
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6515:MEND_CAUSE_NAMES = (
    plugins/factory/scripts/factory.py:6517:    "verdict-lines", "decision-lines", "uncarried-default", "no-reason", "arbiter-answers", "other",
    plugins/factory/scripts/factory.py:7438:    and `other` alone when no problem names the reply. Each cause once, in `MEND_CAUSE_NAMES`
    plugins/factory/scripts/factory.py:7446:    return [c for c in MEND_CAUSE_NAMES if c in found]
    scripts/factory_records.py:61:MEND_CAUSE_NAMES = (
    scripts/factory_records.py:63:    "verdict-lines", "decision-lines", "uncarried-default", "no-reason", "arbiter-answers", "other",
    scripts/factory_records.py:994:            c if c in MEND_CAUSE_NAMES else "other" for c in named
    scripts/retro.py:1099:            "by_cause": _stop_order(causes, sdlc.factory_records.MEND_CAUSE_NAMES),
    tests/test_factory_agent.py:1849:@pytest.mark.parametrize("cause", [c for c in factory.MEND_CAUSE_NAMES if c != "other"])
    tests/test_factory_agent.py:1862:    causes come once each, in `MEND_CAUSE_NAMES` order."""
    tests/test_factory_agent.py:1899:    assert not set(factory.MEND_CAUSE_NAMES) & set(mended.read_text(encoding="utf-8").split())
    tests/test_modules.py:213:EVIDENCE_NAMES = {
    tests/test_modules.py:221:    "_home", "_own_checkout", "_home_cd", "_stayed", "HEREDOC_RE", "_still_open", "cited_commands",
    tests/test_modules.py:308:        EVIDENCE_NAMES,
    tests/test_modules.py:387:        pytest.param(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES, id="evidence"),
    tests/test_modules.py:521:    test_the_named_code_lives_in_its_module(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES)
    tests/test_modules.py:941:    "MEND_CAUSES", "MEND_CAUSE_NAMES",
    tests/test_modules.py:1255:            "TAIL_RE", "MEND_CAUSES", "MEND_CAUSE_NAMES"} <= shared, shared  # fmt: skip
    tests/test_retro.py:3468:    assert fr.MEND_CAUSES.as_posix() == "runs/mend-causes" and "unknown" not in fr.MEND_CAUSE_NAMES
    tests/test_retro.py:3800:    first, ties in `MEND_CAUSE_NAMES` order and `unknown` last; its other figures are as before."""

### Call 11

Command:
    sed -n 1840,1900p tests/test_factory_agent.py; sed -n 205,230p tests/test_modules.py
Exit: 0
Output:
    # 292 R1: the evidence check: the session's calls read from its stream, the record `agent` writes,
    # its redaction, a reply's citations, the refusals' words and `evidence_problems()`'s judgement.
    EVIDENCE_NAMES = {
        "EVIDENCE", "EXIT_RE", "RUNS_THE_CHANGE", "EVIDENCE_ROLES", "UNRECORDED",
        "EVIDENCE_TAIL", "EVIDENCE_WIDTH", "EVIDENCE_INDENT", "EVIDENCE_NOTE",
        "REPLY_RE", "RECORD_EXIT_RE", "REDACTED", "SECRET_NAME", "SECRET_SHAPES",
        "_redacted", "redacted_calls", "_record_evidence", "_note_unrecorded", "unrecorded",
        "evidence_record", "_indented", "evidence_run_text", "read_evidence_record",
        "write_evidence_record",
        "_command_key", "BARE_CLONE", "BARE_CLONE_RE", "_cloned", "LEADING_CD_RE", "CD_MOVES_RE",
        "_home", "_own_checkout", "_home_cd", "_stayed", "HEREDOC_RE", "_still_open", "cited_commands",
        "command_parts",
        "_pipefail", "_piped", "_part_exit", "_part_run", "NEGATED", "_expected_run", "_flipped",
        "EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
        "CITED_NEVER_RAN", "CITED_NO_EXIT", "CITED_PART_RUN", "CITED_RED_RUN",
        "FILE_READERS", "READ_NOT_RUN", "_reads_a_file", "evidence_problems",
        "EXIT_CODE_RE", "ECHO_EXIT_RE", "_result_text", "session_calls", "_read_result",
    }  # fmt: skip

    # 293 R1: the park (the host's busy answer, the record and its two moves) and readiness.

### Call 12

Command:
    grep -n "def _stop" -A45 tests/test_factory_agent.py | head -80
Exit: 0
Output:
    1823-        return "builder", judged(report, "builder")
    1824-    if cause == "red-run":
    1825-        _cited(folder, report, "./check.sh", [_call("./check.sh", 1)])
    1826-        return "builder", judged(report, "builder")
    1827-    if cause == "part-run":
    1828-        _cited(folder, report, "./check.sh", [_call("./check.sh | tail -3")])
    1829-        return "builder", judged(report, "builder")
    1830-    if cause == "verdict-lines":
    1831-        return "code", [factory._no_verdict(1, "code")]
    1832-    if cause == "decision-lines":
    1833-        (folder / "decision.md").write_text("So:\n\nDECISION: ESCALATE\nDECISION: READY\n", "utf-8")
    1834-        return "approver", [factory.read_decision(folder)[1]]
    1835-    if cause == "uncarried-default":
    1836-        return "approver", [factory.run_state.uncarried_text("D1", "no CONFIRM line names it")]
    1837-    if cause == "no-reason":
    1838-        (folder / "decision.md").write_text("DECISION: ESCALATE\n\nIt's hard.\n", "utf-8")
    1839-        return "approver", factory.run_state.unreasoned(folder, [], "ESCALATE")
    1840-    assert cause == "arbiter-answers", cause
    1841-    path = folder / "reviews" / "round-1" / "verified.md"
    1842-    path.parent.mkdir(parents=True, exist_ok=True)

### Call 13

Command:
    grep -n "def _call\|def _cited" -A12 tests/test_factory_agent.py | head -40; grep -n "own call\|refused\|unpiped\|never ran" plugins/factory/agents/builder.md plugins/factory/agents/reviewer-behaviour.md
Exit: 0
Output:
    1793-    return {"command": command, "exit": exit, "why": None if exit is not None else "backgrounded",
    1794-            "output": ""}  # fmt: skip
    1795-
    1796-
    1797-def _stop(folder: Path, cause: str) -> tuple[str, list[str]]:
    1798-    """The role and the problems a stop of `cause` is, each made by the function that makes it."""
    1799-    root = folder.parents[2]
    1800-    report, check = "build/round-1.md", "reviews/round-1/behaviour.md"
    1801-
    1802-    def judged(rel: str, role: str) -> list[str]:
    1803-        return factory.evidence.evidence_problems(root, folder, folder / rel, role)
    1804-
    plugins/factory/agents/builder.md:242:keeps its output's tail beside your report, so run a cited command unpiped: a pipe's exit is its
    plugins/factory/agents/builder.md:243:last stage's. Run each command you'll cite as its own call, or join them with `&&`, never `;`
    plugins/factory/agents/builder.md:257:stops the run on one you never ran, one whose last run has no exit (run in the background, or
    plugins/factory/agents/builder.md:258:refused) and one whose last run failed; so cite what your claims rest on, and say a failure you
    plugins/factory/agents/builder.md:262:remains. A command a hook refused never ran, so it is no `$ ` line: say so in the report above,
    plugins/factory/agents/reviewer-behaviour.md:105:one's exit and output from your session itself, so run a cited command unpiped (a pipe's exit is
    plugins/factory/agents/reviewer-behaviour.md:108:is your evidence for a CHANGE, never a stop; one you never ran, or whose last run has no exit, is. A
    plugins/factory/agents/reviewer-behaviour.md:109:command a hook refused never ran, so it is no `$ ` line: list it under `## Notes`, as one you

### Call 14

Command:
    cat >> tests/test_evidence_record.py <<'EOF'


    # ---------------------------------------------------------------- 322: a run refused before it ran

    NO_VERDICT = (
        "The server-side auto mode classifier gave no verdict for Bash: another call in this response "
        "was changed after auto mode reviewed it, or could not be confirmed unchanged"
    )
    DENIED = "Permission for this action was denied by the Claude Code auto mode classifier. Reason: x"
    TIMED_OUT = "Command timed out after 2m 0.0s"


    @pytest.mark.portable
    def test_a_refusal_is_only_the_harness_s_words() -> None:
        """322 R1: a call with no exit whose why starts with one of the harness's refusal wordings is
        refused before it ran; any other call with no exit, and any call with an exit whatever it
        printed, is not."""
        refused = factory.evidence._refused
        for why in (NO_VERDICT, DENIED):
            assert refused(_call(PYTEST, None, why=why)), why
        for why in ("no result came", "it ran in the background", "its echoed exit isn't in its output",
                    "its result didn't say whether it failed", TIMED_OUT, "Error: boom", None):  # fmt: skip
            assert not refused(_call(PYTEST, None, why=why)), why
        for exit in (0, 1):
            assert not refused(_call(PYTEST, exit, output=f"{NO_VERDICT}\n{DENIED}", why=NO_VERDICT))


    def _streamed(tmp_path, reply: str, *streams: str, role: str = "builder") -> tuple[list, Path]:
        """`evidence_problems()` on `reply` as `role`'s, its record written from each stream in turn
        through `session_calls()`, one `## Run` each; and the record's path."""
        root = tmp_path / "repo"
        if not root.exists():
            root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        rel = "build/round-1.md" if role == "builder" else "reviews/round-1/behaviour.md"
        path = folder / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(reply, encoding="utf-8")
        record = factory.evidence.evidence_record(folder, path)
        if record.exists():
            record.unlink()
        for k, stream in enumerate(streams, 1):
            calls = factory.evidence.session_calls(stream)
            factory.evidence.write_evidence_record(root, folder, path, f"s-{k}", "build", calls)
        return factory.evidence.evidence_problems(root, folder, path, role), record


    def test_a_refused_run_is_no_run_for_judging(tmp_path) -> None:
        """322 R2: 2026-12-08-19's shape: the cited command ran green, then the harness refused it
        in the same run and again in the mend's run; it is judged by the green run. Red, it is red
        for the builder and no stop for the behaviour check."""
        reply = f"Built.\n\n## Evidence\n\n$ {PYTEST}\n"
        for exit, want in ((0, []), (1, [f"build/round-1.md: `{PYTEST}`: its last run exited 1"])):
            ran = ("58 passed", False) if exit == 0 else ("Exit code 1\n1 failed", True)
            first = _stream(("git status", "", False), (PYTEST, *ran), (PYTEST, NO_VERDICT, True))
            mend = _stream((PYTEST, NO_VERDICT, True), ("ls", "a", False))
            found, _ = _streamed(tmp_path, reply, first, mend)
            assert found == want, (exit, found)
            found, _ = _streamed(tmp_path, reply, first, mend, role="behaviour")
            assert found == [], (exit, found)


    def test_a_citation_only_refused_says_to_rerun_it_alone(tmp_path) -> None:
        """322 R3: a citation whose every run the harness refused is still a problem, in its own
        words: the latest refusal's why, and to run it again in a response of its own."""
        reply = f"Built.\n\n## Evidence\n\n$ {PYTEST}\n"
        for role in ("builder", "behaviour"):
            found, _ = _streamed(
                tmp_path,
                reply,
                _stream((PYTEST, DENIED, True)),
                _stream((PYTEST, NO_VERDICT, True)),
                role=role,
            )
            assert len(found) == 1, found
            [problem] = found
            assert factory.evidence.CITED_REFUSED in problem, problem
            assert NO_VERDICT[:60] in problem and DENIED[:40] not in problem, "the latest refusal"
            assert "in a response of its own" in problem, problem
            for other in (factory.evidence.CITED_NEVER_RAN, factory.evidence.CITED_NO_EXIT):
                assert other not in problem, problem


    def test_a_run_that_started_with_no_exit_still_counts(tmp_path) -> None:
        """322 R4: a run that started and gave no exit (no result came, a timeout) is still the
        latest run, and its citation still has no exit."""
        reply = f"Built.\n\n## Evidence\n\n$ {PYTEST}\n"
        for after in (_stream((PYTEST, None, None)), _stream((PYTEST, TIMED_OUT, True))):
            found, _ = _streamed(tmp_path, reply, _stream((PYTEST, "58 passed", False)), after)
            assert len(found) == 1 and factory.evidence.CITED_NO_EXIT in found[0], found


    def test_judging_never_rewrites_a_record(tmp_path) -> None:
        """322 R5: judging a record that holds refused calls leaves its bytes as they were, and a
        refusal is written as `Exit: none (<its first line>)`, as before."""
        reply = f"Built.\n\n## Evidence\n\n$ {PYTEST}\n"
        stream = _stream((PYTEST, "58 passed", False), (PYTEST, f"{NO_VERDICT}\nmore", True))
        _, record = _streamed(tmp_path, reply, stream)
        before = record.read_bytes()
        assert f"Exit: none ({NO_VERDICT})\n" in before.decode("utf-8")
        folder = record.parents[1]
        root = folder.parents[2]
        found = factory.evidence.evidence_problems(root, folder, folder / "build/round-1.md", "builder")
        assert found == [] and record.read_bytes() == before, found
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "refus or rewrites or started_with" 2>&1 | tail -15
Exit: 0
Output:
            found = factory.evidence.evidence_problems(root, folder, folder / "build/round-1.md", "builder")
    >       assert found == [] and record.read_bytes() == before, found
    E       AssertionError: ['build/round-1.md: `uv run --group dev pytest -q tests/test_a.py`: its last run has no exit (The server-side auto mod...for Bash: another call in this response was changed after auto mode reviewed it, or could not b
    E       assert (['build/round...d unchanged)'] == []
    E
    E         Left contains one more item: 'build/round-1.md: `uv run --group dev pytest -q tests/test_a.py`: its last run has no exit (The server-side auto mode... for Bash: another call in this response was changed after auto mode reviewed it
    E         Use -v to get more diff)

    tests/test_evidence_record.py:1368: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_refusal_is_only_the_harness_s_words
    FAILED tests/test_evidence_record.py::test_a_refused_run_is_no_run_for_judging
    FAILED tests/test_evidence_record.py::test_a_citation_only_refused_says_to_rerun_it_alone
    FAILED tests/test_evidence_record.py::test_judging_never_rewrites_a_record - ...
    4 failed, 2 passed, 45 deselected in 9.62s

### Call 15

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "refus or rewrites or started_with" 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed, 45 deselected in 4.91s

### Call 16

Command:
    cat >> tests/test_evidence_record.py <<'EOF'


    # ---------------------------------------------------------------- 322: a `cd` home after a trip


    def _tree_runs(tmp_path, cited: str, *runs: list[dict]) -> list[str]:
        """`evidence_problems()` on a builder reply citing `cited`, filed in a real worktree of the
        repo, its record holding one `## Run` per `runs`, each run's calls made there."""
        _in_tree(tmp_path, "true", [_call("true", 0)])
        tree = tmp_path / "repo" / ".claude" / "worktrees" / NAME
        folder = tree / ".sdlc" / "work" / NAME
        path = folder / "build" / "round-1.md"
        path.write_text(f"Done.\n\n## Evidence\n\n$ {cited}\n", encoding="utf-8")
        record = factory.evidence.evidence_record(folder, path)
        record.unlink()
        for k, calls in enumerate(runs, 1):
            factory.evidence.write_evidence_record(tree, folder, path, f"s-{k}", "build", calls)
        return factory.evidence.evidence_problems(tree, folder, path, "builder")


    def test_a_cd_home_after_a_trip_elsewhere(tmp_path) -> None:
        """322 R6: 313's round-3 shape. A call that moved to a scratch folder and whose output ends
        with the harness's `Shell cwd was reset to <own>` brings the session home, so a home-led
        citation of a command run bare after it is satisfied; with no reset line, a reset to any other
        directory, or the line anywhere but last, the session stayed away. A later `## Run` starts at
        home, and a home-led citation is judged by its run at home, a bare one by its latest run."""
        tree = tmp_path / "repo" / ".claude" / "worktrees" / NAME
        main = tmp_path / "repo"
        trip = f"cd /opt/scratch/host && {ABSENT}"
        home = f"cd <path-to-clone> && {PYTEST}"
        spelled = f"cd <path-to-clone>/.claude/worktrees/{NAME} && {PYTEST}"
        reset = f"some output\nShell cwd was reset to {tree}"
        # (a)
        for cited in (home, spelled):
            found = _tree_runs(tmp_path, cited, [_call(trip, 0, reset), _call(PYTEST, 0)])
            assert found == [], (cited, found)
        # (b), (c)
        for output in ("some output", f"some output\nShell cwd was reset to {main}",
                       f"Shell cwd was reset to {tree}\nsome output"):  # fmt: skip
            found = _tree_runs(tmp_path, home, [_call(trip, 0, output), _call(PYTEST, 0)])
            assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (output, found)
        # (d)
        found = _tree_runs(tmp_path, home, [_call(trip, 0)], [_call(PYTEST, 0)])
        assert found == [], found
        # (e)
        calls = [_call(PYTEST, 0), _call(trip, 0), _call(PYTEST, 1)]
        assert _tree_runs(tmp_path, home, calls) == [], "judged by its run at home"
        assert _tree_runs(tmp_path, PYTEST, calls) == [
            f"build/round-1.md: `{PYTEST}`: its last run exited 1"
        ], "a bare citation by its latest run anywhere"
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "trip_elsewhere" 2>&1 | tail -8
Exit: 0
Output:
    E
    E             Left contains one more item: 'build/round-1.md: `cd <path-to-clone> && uv run --group dev pytest -q tests/test_a.py`: the session never ran it; it ran `cd /opt/scratch/host && git grep -n "old-name" -- docs`'
    E             Use -v to get more diff

    tests/test_evidence_record.py:1404: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_cd_home_after_a_trip_elsewhere
    1 failed, 51 deselected in 3.01s

### Call 17

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....................................................                     [100%]
    52 passed in 58.42s

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_agent.py")
    t = p.read_text()
    old = '''    if cause == "red-run":'''
    new = '''    if cause == "refused":
            # 322 R7: every run of it refused by the harness before it started (2026-12-08-19).
            why = "The server-side auto mode classifier gave no verdict for Bash: another call"
            _cited(folder, report, "./check.sh", [{**_call("./check.sh", None), "why": why}])
            return "builder", judged(report, "builder")
        if cause == "red-run":'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old2 = '''    assert factory.mend_causes("builder", [exit_, never, exit_]) == ["never-run", "no-exit"]
    '''
    new2 = old2 + '''    refused = (
            f"build/round-1.md: `c`: {factory.evidence.CITED_REFUSED} (Permission for this action was "
            "denied): run it again in a response of its own, with no other call beside it"
        )
        assert factory.mend_causes("builder", [refused]) == ["refused"], "322 R7"
    '''
    assert t.count(old2) == 1
    t = t.replace(old2, new2)
    p.write_text(t)
    p = Path("tests/test_evidence_record.py")
    t = p.read_text()
    old3 = '''             "CITED_RED_RUN")  # fmt: skip'''
    assert t.count(old3) == 1
    p.write_text(t.replace(old3, '''             "CITED_RED_RUN", "CITED_REFUSED")  # fmt: skip'''))
    EOF
    uv run --group dev pytest -q tests/test_factory_agent.py -k "mend_cause" tests/test_evidence_record.py::test_the_mend_markers_are_the_evidence_wordings 2>&1 | tail -8
Exit: 0
Output:
    E
    E         At index 0 diff: 'other' != 'refused'
    E         Use -v to get more diff

    tests/test_factory_agent.py:1878: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_a_mend_cause_of_no_known_shape_is_other
    1 failed, 13 passed, 140 deselected in 6.85s

### Call 19

Command:
    sed -n 58,66p scripts/factory_records.py && sed -n 7425,7434p plugins/factory/scripts/factory.py
Exit: 0
Output:
    MENDED = Path("runs") / "mended"
    # Each mend's cause (290): its `MENDED` line, a space, then its causes `,`-joined.
    MEND_CAUSES = Path("runs") / "mend-causes"
    MEND_CAUSE_NAMES = (
        "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",
        "verdict-lines", "decision-lines", "uncarried-default", "no-reason", "arbiter-answers", "other",
    )  # fmt: skip
    BUILDER_SESSIONS = Path("runs") / "builder.sessions"
    SESSIONS = ".sessions"
    MEND_MARKERS = (
        (NO_DECISION, "decision-lines"), (UNCARRIED, "uncarried-default"), (NO_REASON, "no-reason"),
        ("holds no VERDICT", "verdict-lines"), (evidence.EVIDENCE_NO_SECTION, "no-evidence"),
        (evidence.EVIDENCE_CITES_NOTHING, "no-evidence"), (evidence.EVIDENCE_NO_RECORD, "no-record"),
        (evidence.READ_NOT_RUN, "read-cited"), (evidence.CITED_NEVER_RAN, "never-run"),
        (evidence.CITED_NO_EXIT, "no-exit"), (evidence.CITED_PART_RUN, "part-run"),
        (evidence.CITED_RED_RUN, "red-run"),
    )  # fmt: skip

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    old = '"no-reason", "arbiter-answers", "other",'
    new = '"no-reason", "arbiter-answers", "refused",\n    "other",'
    for f in ("scripts/factory_records.py", "plugins/factory/scripts/factory.py"):
        p = Path(f); t = p.read_text(); assert t.count(old) == 1, f
        p.write_text(t.replace(old, new))
    p = Path("plugins/factory/scripts/factory.py"); t = p.read_text()
    old = '''    (evidence.READ_NOT_RUN, "read-cited"), (evidence.CITED_NEVER_RAN, "never-run"),
        (evidence.CITED_NO_EXIT, "no-exit"),'''
    new = '''    (evidence.READ_NOT_RUN, "read-cited"), (evidence.CITED_REFUSED, "refused"),
        (evidence.CITED_NEVER_RAN, "never-run"), (evidence.CITED_NO_EXIT, "no-exit"),'''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))
    EOF
    git diff --stat; uv run --group dev pytest -q tests/test_factory_agent.py -k "mend_cause" tests/test_evidence_record.py::test_the_mend_markers_are_the_evidence_wordings 2>&1 | tail -3
Exit: 0
Output:
     plugins/factory/scripts/evidence.py |  82 +++++++++++++++----
     plugins/factory/scripts/factory.py  |   7 +-
     scripts/factory_records.py          |   3 +-
     tests/test_evidence_record.py       | 156 +++++++++++++++++++++++++++++++++++-
     tests/test_factory_agent.py         |  10 +++
     5 files changed, 239 insertions(+), 19 deletions(-)
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............                                                          [100%]
    15 passed, 140 deselected in 5.54s

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py"); t = p.read_text()
    old = '"_home", "_own_checkout", "_home_cd", "_stayed", "HEREDOC_RE",'
    new = '"_home", "_own_checkout", "_home_cd", "CWD_RESET", "_home_calls", "HEREDOC_RE",'
    assert t.count(old) == 1; t = t.replace(old, new)
    old = '"CITED_NEVER_RAN", "CITED_NO_EXIT", "CITED_PART_RUN", "CITED_RED_RUN",'
    new = old + '\n    "CITED_REFUSED", "REFUSED_BEFORE_RUN", "_refused", "_refused_why",'
    assert t.count(old) == 1; t = t.replace(old, new)
    p.write_text(t)
    EOF
    cat >> tests/test_evidence_record.py <<'EOF'


    @pytest.mark.portable
    def test_the_evidence_prompts_ask_for_a_response_of_its_own() -> None:
        """322 R8: the builder's and the behaviour check's prompts each say to run a command they
        will cite in a response of its own, and to run a refused one again that way."""
        for name in ("builder.md", "reviewer-behaviour.md"):
            text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
            assert "in a response of its own" in text, name
            assert "refused before it started" in text, name
    EOF
    uv run --group dev pytest -q tests/test_modules.py tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_a_response_of_its_own 2>&1 | tail -4
Exit: 0
Output:
    tests/test_evidence_record.py:1427: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_a_response_of_its_own
    1 failed, 122 passed in 78.41s (0:01:18)

### Call 22

Command:
    sed -n 236,266p plugins/factory/agents/builder.md; echo ----; sed -n 100,114p plugins/factory/agents/reviewer-behaviour.md
Exit: 0
Output:
    stops the run on one you never ran, one whose last run has no exit (run in the background, or
    refused) and one whose last run failed; so cite what your claims rest on, and say a failure you
    meant to see (a test red before its fix) in the report above. A check whose success is a non-zero
    exit, as a check that something is gone, you run and cite negated,
    `! git grep -n "<old name>" -- docs`: it passes when nothing matches and fails while a match
    remains. A command a hook refused never ran, so it is no `$ ` line: say so in the report above,
    with the hook's message. A report without this section stops the run too.
    ----
    cite only a command you ran in a shell, written exactly as you ran it. A path in it may say
    `<path-to-clone>` for the main checkout's path or your worktree's, and nothing else; cite a
    variable as you ran it (`$S`, `"$PWD"`), never the value it held. A file you read with the
    Read tool is no command: name it in prose, never as a `$ ` line (the gate record, a review, a
    source file). Write each with no `exit:` line and no copied output: the script reads each
    one's exit and output from your session itself, so run a cited command unpiped (a pipe's exit is
    its last stage's). Cite a command that spans lines (a `python3 -c "…"`, a heredoc) as it ran,
    every line of it, or put the script in a file and cite that file's run. A cited command that failed
    is your evidence for a CHANGE, never a stop; one you never ran, or whose last run has no exit, is. A
    command a hook refused never ran, so it is no `$ ` line: list it under `## Notes`, as one you
    couldn't run, with the hook's message. A result without its `$` line is a claim, and the skill's
    script stops the run on a reply without this section.

### Call 23

Command:
    git grep -n "as its own call\|or refused\|whose last run has no exit" -- tests plugins/factory/README.md docs
Exit: 0
Output:
    tests/test_evidence_record.py:752:    run each cited command as its own call, or join them with `&&`, never `;` (259)."""
    tests/test_evidence_record.py:764:            for said in ("as its own call", "join them with `&&`, never `;`"):  # 259
    tests/test_skills.py:267:    assert "dismissed, empty, timed out or refused is a no" in flat, name
    tests/test_skills.py:268:    assert "If the tool is unavailable or refused, ask the same text" in flat, name

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/agents/builder.md"); t = p.read_text()
    old = """(a `;` chain's exit is its last command's alone), and cite each exactly as it ran. Cite a"""
    new = """(a `;` chain's exit is its last command's alone), and cite each exactly as it ran. Send each
    command you'll cite in a response of its own, with no other tool call beside it: auto mode can
    refuse a call sent alongside others before it starts. Cite a"""
    assert t.count(old) == 1; t = t.replace(old, new)
    old = """stops the run on one you never ran, one whose last run has no exit (run in the background, or
    refused) and one whose last run failed; so cite what your claims rest on, and say a failure you"""
    new = """stops the run on one you never ran, one whose last run has no exit (run in the background, or
    no result came) and one whose last run failed. A run the harness refused before it started is no
    run: the command is judged by its last run that started, and one it refused every time is a stop
    until you run it again in a response of its own. So cite what your claims rest on, and say a failure you"""
    assert t.count(old) == 1; t = t.replace(old, new)
    p.write_text(t)
    p = Path("plugins/factory/agents/reviewer-behaviour.md"); t = p.read_text()
    old = """one's exit and output from your session itself, so run a cited command unpiped (a pipe's exit is
    its last stage's). Cite"""
    new = """one's exit and output from your session itself, so run a cited command unpiped (a pipe's exit is
    its last stage's), and in a response of its own, with no other tool call beside it: auto mode can
    refuse a call sent alongside others before it starts. Cite"""
    assert t.count(old) == 1; t = t.replace(old, new)
    old = """is your evidence for a CHANGE, never a stop; one you never ran, or whose last run has no exit, is. A"""
    new = """is your evidence for a CHANGE, never a stop; one you never ran, or whose last run has no exit, is.
    A run the harness refused before it started is no run: run that command again in a response of its
    own. A"""
    assert t.count(old) == 1; t = t.replace(old, new)
    p.write_text(t)
    EOF
    grep -n "Shown, not said" -A25 plugins/factory/README.md | head -40
Exit: 0
Output:
    418-  citation the check refuses is a stop, and its mend names each one; a behaviour check's failing
    419-  command is its finding instead. The rules the check applies (a chain's parts,
    420-  `set -o pipefail`, a `! ` citation, a record never written) are `scripts/evidence.py`'s
    421-  docstring. A verdict or decision that follows prose is read where it stands (`opening()`). A reply
    422-  without its evidence, or holding answers the script can't read (verdict or decision lines that
    423-  disagree, none of them first, a reply with no verdict or decision line at all, or an arbiter's
    424-  answers in another shape), goes back to the agent that wrote it once a round, a
    425-  landing round included, and its new reply is written over the old; a second stops the run.
    426-  `agent` files the last of a session's replies that holds its answer, so a background task's
    427-  notice answered after a verdict never replaces it. The gate
    428-  itself is the script's, so "the gate passes" is never taken on an agent's word.
    429-- **Depth follows risk.** With `[review] sensitive` set in the base branch's
    430-  `.sdlc/config.toml`, a diff touching none of those paths runs the light depth (`[light]` below);
    431-  one touching any runs the full depth, and a run never lightens. With no list, every run is full.
    432-  Unless you set `[light] reviewers` yourself, the light rounds add the behaviour reviewer at
    433-  either tier, the check every landing runs first, and a Tier 2's add the test reviewer too, which
    434-  reads the tests against the spec's numbered requirements, each only when the full depth runs it:
    435-  a Tier 1's light rounds run the code and behaviour reviewers. The tier picks the reviewers,
    436-  never the depth. A light run whose last light round keeps changes only to docs (files the docs
    437-  reviewer reads, from the base branch's `[docs]`) gets one docs-only round, when

### Call 25

Command:
    sed -n 238,268p plugins/factory/agents/builder.md
Exit: 0
Output:
    script in a file and cite that file's run.

    ```
    ## Evidence

    $ uv run pytest -q tests/test_drafts.py
    $ uv run ruff check src/drafts.py
    ```

    Claim no result this section doesn't cite: "the suite passes" with no `$` line for it is a claim,
    not a result. The script checks each cited command against your session's last run of it, and
    stops the run on one you never ran, one whose last run has no exit (run in the background, or
    no result came) and one whose last run failed. A run the harness refused before it started is no
    run: the command is judged by its last run that started, and one it refused every time is a stop
    until you run it again in a response of its own. So cite what your claims rest on, and say a failure you
    meant to see (a test red before its fix) in the report above. A check whose success is a non-zero
    exit, as a check that something is gone, you run and cite negated,
    `! git grep -n "<old name>" -- docs`: it passes when nothing matches and fails while a match
    remains. A command a hook refused never ran, so it is no `$ ` line: say so in the report above,
    with the hook's message. A report without this section stops the run too.

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/agents/builder.md"); t = p.read_text()
    old = """refuse a call sent alongside others before it starts. Cite a
    command that spans lines (a `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the
    script in a file and cite that file's run."""
    new = """refuse a call sent alongside others before it starts. Cite a command that spans lines (a
    `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the script in a file and cite
    that file's run."""
    assert t.count(old) == 1; t = t.replace(old, new)
    old = """until you run it again in a response of its own. So cite what your claims rest on, and say a failure you
    meant to see (a test red before its fix) in the report above. A check whose success is a non-zero
    exit, as a check that something is gone, you run and cite negated,"""
    new = """until you run it again in a response of its own. So cite what your claims rest on, and say a
    failure you meant to see (a test red before its fix) in the report above. A check whose success
    is a non-zero exit, as a check that something is gone, you run and cite negated,"""
    assert t.count(old) == 1; t = t.replace(old, new)
    p.write_text(t)
    EOF
    sed -n 100,116p plugins/factory/agents/reviewer-behaviour.md
Exit: 0
Output:
    cite only a command you ran in a shell, written exactly as you ran it. A path in it may say
    `<path-to-clone>` for the main checkout's path or your worktree's, and nothing else; cite a
    variable as you ran it (`$S`, `"$PWD"`), never the value it held. A file you read with the
    Read tool is no command: name it in prose, never as a `$ ` line (the gate record, a review, a
    source file). Write each with no `exit:` line and no copied output: the script reads each
    one's exit and output from your session itself, so run a cited command unpiped (a pipe's exit is
    its last stage's), and in a response of its own, with no other tool call beside it: auto mode can
    refuse a call sent alongside others before it starts. Cite a command that spans lines (a `python3 -c "…"`, a heredoc) as it ran,
    every line of it, or put the script in a file and cite that file's run. A cited command that failed
    is your evidence for a CHANGE, never a stop; one you never ran, or whose last run has no exit, is.
    A run the harness refused before it started is no run: run that command again in a response of its
    own. A
    command a hook refused never ran, so it is no `$ ` line: list it under `## Notes`, as one you
    couldn't run, with the hook's message. A result without its `$` line is a claim, and the skill's
    script stops the run on a reply without this section.

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/agents/reviewer-behaviour.md"); t = p.read_text()
    old = """refuse a call sent alongside others before it starts. Cite a command that spans lines (a `python3 -c "…"`, a heredoc) as it ran,
    every line of it, or put the script in a file and cite that file's run. A cited command that failed
    is your evidence for a CHANGE, never a stop; one you never ran, or whose last run has no exit, is.
    A run the harness refused before it started is no run: run that command again in a response of its
    own. A
    command a hook refused never ran, so it is no `$ ` line: list it under `## Notes`, as one you
    couldn't run, with the hook's message."""
    new = """refuse a call sent alongside others before it starts. Cite a command that spans lines (a
    `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the script in a file and cite
    that file's run. A cited command that failed is your evidence for a CHANGE, never a stop; one you
    never ran, or whose last run has no exit, is. A run the harness refused before it started is no
    run: run that command again in a response of its own. A command a hook refused never ran, so it
    is no `$ ` line: list it under `## Notes`, as one you couldn't run, with the hook's message."""
    assert t.count(old) == 1; t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "prompts or brief" 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed, 49 deselected in 0.11s

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py"); t = p.read_text()
    old = """The judgement (`evidence_problems()`, the one judge). Each citation is checked against the
    record's latest run of that exact command, runs of whitespace aside, an echoed exit"""
    new = """The judgement (`evidence_problems()`, the one judge). Each citation is checked against the
    record's latest run that started of that exact command (refused runs below), runs of whitespace
    aside, an echoed exit"""
    assert t.count(old) == 1; t = t.replace(old, new)
    old = """A `cd` home (305). A citation no call ran as written, led by `cd <dir> && ` with `<dir>` the
    session's own checkout (`_own_checkout()`: its path as the record writes it, or a bare
    `<path-to-clone>`), is judged as the rest of its chain (`_home_cd()`), since the session already
    ran there: but only while no call it ran moved elsewhere (`_stayed()`), where a recorded bare
    `<path-to-clone>` is the main checkout alone, so a worktree's session that ran there left home.
    A `cd` into any other directory still has to have run.
    """
    new = """A `cd` home (305, 322). A citation no call ran as written, led by `cd <dir> && ` with `<dir>`
    the session's own checkout (`_own_checkout()`: its path as the record writes it, or a bare
    `<path-to-clone>`), is judged as the rest of its chain (`_home_cd()`) against the calls that ran
    at home (`_home_calls()`): each `## Run` starts there, a call that moves elsewhere leaves it, where
    a recorded bare `<path-to-clone>` is the main checkout alone, so a worktree's session that ran
    there left home, and the harness's `Shell cwd was reset to <own>` as a call's last line of output
    (`CWD_RESET`), or a move only home, brings it back. A move with no reset line keeps it away. A
    `cd` into any other directory still has to have run.

    Refused runs (322). A call the harness refused before its command started, an auto mode
    classifier's denial or its no-verdict for a call sent beside others, known only by those words
    starting its `why` (`REFUSED_BEFORE_RUN`, `_refused()`), is no run: every judgement reads the
    calls that started, so an earlier run decides. A citation whose every run was refused is still a
    problem (`CITED_REFUSED`), naming the latest refusal and saying to run it again in a response of
    its own. A run that started and gave no exit (no result, a timeout) still counts. Which calls are
    left out is decided as the record is read; the record itself is never rewritten.
    """
    assert t.count(old) == 1; t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py scripts/factory_records.py plugins/factory/scripts/factory.py && uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py scripts/factory_records.py plugins/factory/scripts/factory.py
Exit: 1
Output:
    1284 |         assert refused(_call(PYTEST, None, why=why)), why
    1285 |     for why in ("no result came", "it ran in the background", "its echoed exit isn't in its output",
    1286 |                 "its result didn't say whether it failed", TIMED_OUT, "Error: boom", None):  # fmt: skip
         |                                                                                                     ^^^^
    1287 |         assert not refused(_call(PYTEST, None, why=why)), why
    1288 |     for exit in (0, 1):
         |

    E501 Line too long (116 > 100)
       --> tests/test_modules.py:221:101
        |
    219 |     "write_evidence_record",
    220 |     "_command_key", "BARE_CLONE", "BARE_CLONE_RE", "_cloned", "LEADING_CD_RE", "CD_MOVES_RE",
    221 |     "_home", "_own_checkout", "_home_cd", "CWD_RESET", "_home_calls", "HEREDOC_RE", "_still_open", "cited_commands",
        |                                                                                                     ^^^^^^^^^^^^^^^^
    222 |     "command_parts",
    223 |     "_pipefail", "_piped", "_part_exit", "_part_run", "NEGATED", "_expected_run", "_flipped",
        |

    Found 5 errors.

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    reps = {
     "scripts/factory_records.py": [('''"no-reason", "arbiter-answers", "refused",
        "other",''', '''"no-reason", "arbiter-answers",
        "refused", "other",''')],
     "plugins/factory/scripts/factory.py": [('''"no-reason", "arbiter-answers", "refused",
        "other",''', '''"no-reason", "arbiter-answers",
        "refused", "other",'''), ('''    (evidence.CITED_NEVER_RAN, "never-run"), (evidence.CITED_NO_EXIT, "no-exit"), (evidence.CITED_PART_RUN, "part-run"),
        (evidence.CITED_RED_RUN, "red-run"),''', '''    (evidence.CITED_NEVER_RAN, "never-run"), (evidence.CITED_NO_EXIT, "no-exit"),
        (evidence.CITED_PART_RUN, "part-run"), (evidence.CITED_RED_RUN, "red-run"),''')],
     "tests/test_evidence_record.py": [('''    for why in ("no result came", "it ran in the background", "its echoed exit isn't in its output",
                    "its result didn't say whether it failed", TIMED_OUT, "Error: boom", None):  # fmt: skip''', '''    for why in ("no result came", "it ran in the background",
                    "its echoed exit isn't in its output", "its result didn't say whether it failed",
                    TIMED_OUT, "Error: boom", None):  # fmt: skip''')],
     "tests/test_modules.py": [('''    "_home", "_own_checkout", "_home_cd", "CWD_RESET", "_home_calls", "HEREDOC_RE", "_still_open", "cited_commands",''', '''    "_home", "_own_checkout", "_home_cd", "CWD_RESET", "_home_calls", "HEREDOC_RE", "_still_open",
        "cited_commands",''')],
    }
    for f, rs in reps.items():
        p = Path(f); t = p.read_text()
        for o, n in rs:
            assert t.count(o) == 1, (f, o[:40]); t = t.replace(o, n)
        p.write_text(t)
    EOF
    uv run --group dev ruff format --check . && uv run --group dev ruff check . && git diff plugins/factory/scripts/evidence.py | grep -A8 "_refused_why(refusals"
Exit: 0
Output:
    All checks passed!
    +def _refused_why(refusals: list[dict], key: str, rest: str | None, name: str) -> str | None:
    +    """The `why` of the latest refused call (`_refused()`) that ran citation `key`, or, for one
    +    led by a `cd` home, the `rest` after it (`_home_cd()`), whole or as a part, as
    +    `_expected_run()` finds it (322 R3); None when no refused call did."""
    +    for cited in (key, rest):
    +        if cited is None:
    +            continue
    +        call, part, _ = _expected_run(refusals, cited, name)
    +        if call is not None or part is not None:
    --
    +            and (why := _refused_why(refusals, key, rest, folder.name))
    +        ):
    +            problems.append(f"{where}: `{shown}`: {CITED_REFUSED} ({why}): run it again in a "
    +                            "response of its own, with no other call beside it")  # fmt: skip
    +            continue
             if part is not None:
                 call, known, piped = part
                 whole = " ".join(call["command"].split())
    [This command modified 4 files you've previously read: tests/test_evidence_record.py, tests/test_modules.py, scripts/factory_records.py, plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 30

Command:
    uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 11%]
    ........................................................................ [ 22%]
    ........................................................................ [ 33%]
    ........................................................................ [ 45%]
    ........................................................................ [ 56%]
    ........................................................................ [ 67%]
    ........................................................................ [ 79%]
    ........................................................................ [ 90%]
    ............................................................             [100%]
    636 passed in 144.56s (0:02:24)

### Call 31

Command:
    uv run --group dev ruff format --check . && uv run --group dev ruff check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    384 files already formatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 32

Command:
    uv run --group dev pytest -q -m portable tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 29%]
    ........................................................................ [ 59%]
    ........................................................................ [ 89%]
    .........................                                                [100%]
    241 passed, 88 deselected in 104.65s (0:01:44)

