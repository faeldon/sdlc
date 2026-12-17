# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 05fb3ad9-9606-42e8-8879-82133f99abfa
Task: build

### Call 1

Command:
    ls .sdlc/work/426-*/ && cat .sdlc/work/426-*/intent.md .sdlc/work/426-*/spec.md .sdlc/work/426-*/plan.md; ls .sdlc/work/426-*/*
Exit: 0
Output:
    intent.md
    runs
    (eval):1: no matches found: .sdlc/work/426-*/spec.md
    .sdlc/work/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews/intent.md

    .sdlc/work/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews/runs:
    builder.sessions

### Call 2

Command:
    cat .sdlc/work/426-*/intent.md; git log --oneline -3; git status --short
Exit: 0
Output:
    ## Constraints

    - The fixture never hides the refusal: a test of `tell` inside an agent session still sees it.

    ## Open questions

    - None.

    ## Approach

    Add an autouse-free fixture that `monkeypatch.delenv`s `SDLC_FACTORY_AGENT_SESSION` and apply it
    to the `tell` tests that act as the person; add the post-`land` stop test beside 422's; add the
    one clause to both reviewer briefs and pin it with the others.

    Nits taken in: 2026-12-17-18, 2026-12-17-19.
    3ad16418 Retire 2026-12-10-6
    3cc8fadf Retire 2026-11-10-2
    2f1c57e7 Retire 2026-10-26-13
    ?? .sdlc/work/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews/

### Call 3

Command:
    echo "SESSION=$SDLC_FACTORY_AGENT_SESSION CPUS=$SDLC_CPUS"; grep -n "AGENT_SESSION" -r tests plugins/factory/scripts/factory.py | head -30; grep -n "def test.*tell\|tell" tests/test_factory_edits.py | head -40
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6638:        AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV, *ROUND_ENV, MACHINE_HELD, AGENT_SESSION_ENV,
    plugins/factory/scripts/factory.py:7273:    an agent's session (`AGENT_SESSION_ENV`, R4), at any stage but `build`, with no words, words
    plugins/factory/scripts/factory.py:7276:    if os.environ.get(AGENT_SESSION_ENV):
    plugins/factory/scripts/factory.py:7277:        why = f"tell is the person's write, never an agent's: {AGENT_SESSION_ENV} is set"
    plugins/factory/scripts/factory.py:8037:    told[AGENT_SESSION_ENV] = "1"
    209:def _tell(root: Path, capsys, words: str) -> None:
    211:    then `tell`, which must take it."""
    212:    path = _folder(root) / "runs" / "tell.md"
    215:    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    221:    """378 R2: `tell` appends a row with `from` and `sha256` for `decisions.md`, before its write;
    225:    _tell(root, capsys, "Keep the screen.")
    239:    """378 R3: a builder session during which the person's direction is told (`tell`, run where
    245:    _session(monkeypatch, lambda: _tell(root, capsys, "Keep the screen."))
    263:    _tell(root, capsys, "Keep the screen.")
    278:    _tell(root, capsys, "Keep the screen.")
    293:    _tell(root, capsys, "Keep the screen.")
    294:    _tell(root, capsys, "Build it in mock mode.")
    316:        _tell(root, capsys, "Keep the screen.")
    338:    _tell(root, capsys, "Keep the screen.")
    342:    _tell(root, capsys, "Build it in mock mode.")

### Call 4

Command:
    sed -n 1,80p tests/test_factory_edits.py; echo ----; sed -n 195,460p tests/test_factory_edits.py; grep -n "tell" tests/*.py | grep -v test_factory_edits | grep -i "cmd_tell\|\"tell\"" | head
Exit: 0
Output:
        assert _verdicts(root, capsys)["next"] != "stop"
        inbox = root / ".sdlc" / "work" / "inbox.md"
        inbox.write_text("# Inbox\n", encoding="utf-8", newline="\n")
        if committed:
            _git(root, "commit", "-q", "-m", "the builder retires the nit", "--", str(inbox))
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"]) == ("stop", "rerun"), out
        [problem] = [p for p in out["problems"] if ".sdlc/work/inbox.md" in p]
        assert "entries.md" in problem, problem
        assert inbox.read_text(encoding="utf-8") == "# Inbox\n", "the check never restores it"
    tests/test_factory_agent.py:2104:    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    tests/test_factory_decisions.py:2118:    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    tests/test_factory_decisions.py:2131:    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    tests/test_factory_decisions.py:2148:    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    tests/test_factory_decisions.py:2156:        code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    tests/test_factory_decisions.py:2159:    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    tests/test_factory_decisions.py:2164:    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    tests/test_factory_decisions.py:2225:    code, out = _run(capsys, factory.cmd_tell, root, "008", "D2")
    tests/test_factory_decisions.py:2237:        code, out = _run(capsys, factory.cmd_tell, root, "008", target)
    tests/test_factory_loop.py:2460:    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")

### Call 5

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_edits.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_factory_agent.py -k "tell or direction or told" 2>&1 | tail -25
Exit: 0
Output:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(words, encoding="utf-8")
            code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    >       assert code == 0, out
    E       AssertionError: {'refusals': ["tell is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert 1 == 0

    tests/test_factory_loop.py:2461: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_edits.py::test_a_direction_told_mid_session_is_no_agent_edit
    FAILED tests/test_factory_edits.py::test_an_agent_edit_before_a_told_direction_still_stops
    FAILED tests/test_factory_edits.py::test_an_agent_edit_after_a_told_direction_still_stops
    FAILED tests/test_factory_edits.py::test_two_told_lines_in_one_session_chain
    FAILED tests/test_factory_edits.py::test_a_builder_that_removes_a_direction_told_mid_session_stops
    FAILED tests/test_factory_edits.py::test_a_direction_left_in_place_or_told_before_stops_nothing
    FAILED tests/test_factory_decisions.py::test_tell_appends_a_direction_and_removes_the_words_file
    FAILED tests/test_factory_decisions.py::test_tell_refuses_outside_build - Ass...
    FAILED tests/test_factory_decisions.py::test_tell_ticks_an_open_finding_and_refuses_any_other_line
    FAILED tests/test_factory_loop.py::test_a_direction_told_during_a_review_reads_as_direct_not_stop
    10 failed, 12 passed, 469 deselected in 43.91s

### Call 6

Command:
    grep -rn "cmd_tell\|AGENT_SESSION_ENV)\|SDLC_FACTORY_AGENT_SESSION" plugins scripts tests | grep -v "^tests/.*_run(capsys, factory.cmd_tell" ; sed -n 2095,2110p tests/test_factory_agent.py; cat tests/conftest.py | head -80
Exit: 0
Output:
            and args
            and args[0] == "git"
            and type(args[0]) is str
            and _FORKS.isdisjoint(kwargs)
        ):
            env = kwargs.get("env")
            path = (os.environ if env is None else env).get("PATH")
            git = _find_git(path) if isinstance(path, str) else None
            if git:
                kwargs = {**kwargs, "executable": git, "close_fds": False}
        _REAL_INIT(self, args, *rest, **kwargs)


    _spawn_git.__wrapped__ = _REAL_INIT


    def _install(platform: str, environ) -> None:
        """Wrap `Popen.__init__` on macOS unless `SDLC_TESTS_FORK_GIT=1`, once however often the
        module is imported; anywhere else it stays the interpreter's own."""
        if platform != "darwin" or environ.get("SDLC_TESTS_FORK_GIT") == "1":

### Call 7

Command:
    sed -n 2100,2245p tests/test_factory_decisions.py; echo ----; sed -n 2445,2500p tests/test_factory_loop.py; sed -n 80,200p tests/conftest.py | grep -n "def \|fixture"
Exit: 0
Output:
    def test_an_open_finding_stops_nothing(tmp_path, capsys) -> None:
        """378 R7: an open finding is never `pending` or `assumed`, never a reason, and the loop goes
        on past it: a build with one reads `review`, its reviewed round `approve`."""
        root = _change(tmp_path)
    10:@pytest.fixture(scope="session", autouse=True)
    11:def git_identity(tmp_path_factory):
    41:def _said(output) -> str:
    49:def pytest_runtest_makereport(item, call):
    64:@pytest.fixture(autouse=True)
    65:def no_machine_hold(monkeypatch) -> None:
    72:def _factory_scripts() -> list[ModuleType]:
    78:@pytest.fixture(autouse=True)
    79:def no_command_slots(monkeypatch) -> None:
    90:def _scripts_that_read_memory() -> list[ModuleType]:
    101:@pytest.fixture(autouse=True)
    102:def no_memory_reading(request, monkeypatch) -> None:
    116:@pytest.fixture(autouse=True)
    117:def no_cpu_reading(request, monkeypatch) -> None:

### Call 8

Command:
    grep -n "def test_a_stop_offers_no_undo" tests/test_land.py; sed -n 4600,4720p tests/test_land.py; grep -n "def _train_stop" -A60 plugins/factory/scripts/landing.py | grep -n "committed\|_landing_commit\|pre\|moved_undo"
Exit: 0
Output:
            encoding="utf-8",
        )
        capsys.readouterr()
        code = sdlc.cmd_accept(tree, "001")
        out = json.loads(capsys.readouterr().out)
        passed = {c["name"]: c["passed"] for c in out["checks"]}
        assert passed == {"Joined": True, "One line": False}, out
        assert code == 1


    def _pass_behaviour(folder: Path, n: int) -> None:
        (folder / "reviews" / f"land-{n}" / "behaviour.md").write_text(
            _verdict("behaviour"), encoding="utf-8"
        )
        _recorded(folder / "reviews" / f"land-{n}" / "behaviour.md")
    17:3950-        if mine.get("pre"):
    25:3958-        # uncommitted (422): once a landing commit holds it, a reset to before the move would
    29:3962-        committed = mine.get("pre") or _landing_commit(tree, name) is not None
    30:3963-        if moved.get("undo") and moved.get("state") != "refused" and not undone and not committed:
    31:3964-            entry["moved_undo"] = moved["undo"]

### Call 9

Command:
    ls plugins/factory/agents/; grep -rln "reviewer-code.md\|reviewer-test.md\|reviewer-\*" tests | head; grep -rn "reviewer-code\|reviewer-test" tests/*.py | head -30
Exit: 0
Output:
    tests/test_factory_agent.py:557:    (folder / "runs" / "reviewer-code.sessions").write_text("s-code\n", encoding="utf-8")
    tests/test_factory_agent.py:562:    assert argv[-2:] == ["--resume", "s-code"] and "sdlc-factory:reviewer-code" in argv
    tests/test_factory_agent.py:565:    assert (folder / "runs" / "reviewer-code.sessions").read_text() == "s-code\n"
    tests/test_factory_agent.py:618:    names = {"code": ("reviewer-code", "VERDICT:", "verdict-lines"),
    tests/test_factory_agent.py:673:    (folder / "runs" / "reviewer-code.sessions").write_text("s-1\n", encoding="utf-8")
    tests/test_factory_gate.py:655:    (runs / "reviewer-code.sessions").write_text("s-3\n", encoding="utf-8")
    tests/test_factory_gate.py:661:    assert found == {"s-1": "builder", "s-2": "builder", "s-3": "reviewer-code",
    tests/test_metrics.py:124:    for agent, role, mins in (("a1", "builder", 7), ("a2", "reviewer-code", 3)):
    tests/test_machine.py:570:        (folder / "runs" / "reviewer-code.sessions").write_text("s-code\n", encoding="utf-8")
    tests/test_machine.py:3805:    (folder / "runs" / "reviewer-code.sessions").write_text("s-code\n", encoding="utf-8")
    tests/test_skills.py:491:    for agent in ("reviewer-code", "spec-writer"):
    tests/test_skills.py:1461:    "reviewer-code": {"Read", "Grep", "Glob", *SHELLS},
    tests/test_skills.py:1464:    "reviewer-test": {"Read", "Grep", "Glob", *SHELLS},
    tests/test_skills.py:1479:ADAPTED = {"spec-writer", "builder", "reviewer-code", "reviewer-security", "reviewer-test"}
    tests/test_skills.py:1799:    "reviewer-test": "**Never run a check yourself**",
    tests/test_skills.py:1800:    "reviewer-code": "**never run a `checks.md` section yourself**",
    tests/test_skills.py:2035:    for name in ("builder", "reviewer-code", "reviewer-security", "reviewer-ui", "reviewer-ux"):
    tests/test_skills.py:2054:    names = ("builder", "reviewer-code", "reviewer-security", "reviewer-ui", "reviewer-ux",
    tests/test_skills.py:2055:             "reviewer-test", "reviewer-behaviour")  # fmt: skip
    tests/test_skills.py:2158:    for agent in ("reviewer-code", "approver", "arbiter"):

### Call 10

Command:
    sed -n 2025,2080p tests/test_skills.py; sed -n 1920,1945p tests/test_factory_decisions.py; grep -n "" plugins/factory/agents/reviewer-code.md | sed -n 1,200p | cut -c1-200
Exit: 0
Output:
    147:Something the person should know now, that stops nothing and asks them nothing (the spec's scope
    148:is wrong, a premise in it doesn't hold), is neither a CHANGE nor a decision: write it as one line,
    149:`- FINDING: <what you found, and why it matters>`. The supervisor tells the person at once, and the
    150:run goes on.
    151:
    152:Then `## Notes`: Optional findings and Nits (at most five), each nit on a line of its own as
    153:`- NIT: path/to/file.py:42: what {<theme> <cost> <value>}` (they never make the verdict CHANGES,
    154:and no arbiter reads them: they are recorded in the change's `findings.md`), what is done well
    155:(at least one), and which tests and commands you ran.
    156:
    157:Weigh each nit by the Nits rubric in the repo's process doc (`docs.process` in
    158:`.sdlc/config.toml`, else the plugin's process guide) and end its line with the weights, `{<theme>
    159:<cost> <value>}`: a one-word theme (`docs`, `refactor`, `robustness`, `tests`, `style`, or one of
    160:the doc's own), cost `S`, `M` or `L`, value `high`, `med` or `low`, as in `- NIT:
    161:src/a.py:9: a long line {style S low}`. The script, never you, turns the weights into what happens
    162:to it: an `S` with `med` value goes to the builder with the round's rework when one runs (raise it
    163:again, word for word, if the rework didn't make it), any other `S` or `M` is filed as a `[nit]`
    164:entry when the change lands, on the person's yes, and an `L` (an idea) or a `high` value (never a
    165:nit) is carried to the change's notes. A nit without weights is only recorded. Say when you're
    166:unsure, and what would settle it, rather than guessing.

### Call 11

Command:
    sed -n 60,130p plugins/factory/agents/reviewer-test.md | cut -c1-200; grep -n "^## \|^[0-9]\." plugins/factory/agents/reviewer-test.md; sed -n 60,72p tests/conftest.py; grep -n "def test.*reviewer\|briefs\|shared" tests/test_skills.py | head -20
Exit: 0
Output:
    84:## Later rounds, and what isn't this change's
    97:## What you return
            and isinstance(args, (list, tuple))
            and args
            and args[0] == "git"
            and type(args[0]) is str
            and _FORKS.isdisjoint(kwargs)
        ):
            env = kwargs.get("env")
            path = (os.environ if env is None else env).get("PATH")
            git = _find_git(path) if isinstance(path, str) else None
            if git:
                kwargs = {**kwargs, "executable": git, "close_fds": False}
        _REAL_INIT(self, args, *rest, **kwargs)

    979:def test_the_factory_reviewers_weigh_their_nits() -> None:
    1543:def test_sdlc_s_reviewer_reads_and_nothing_more() -> None:
    1677:def test_the_script_gates_each_build_before_any_reviewer() -> None:
    1731:def test_the_reviewers_read_the_gate_for_the_whole_suite() -> None:
    2245:def test_a_reviewer_s_default_is_built_before_it_ships() -> None:

### Call 12

Command:
    grep -n -i -A8 "^## Acceptance\|acceptance" .sdlc/SDLC.md | head -40; sed -n 1731,1760p tests/test_skills.py
Exit: 0
Output:
            # 321: a round check's record is the picked tests', and the landing runs the whole suite.
            assert "with `Scope: round`, the tests the round check picked" in flat, role
            assert (
                "never run the whole suite another way: not the gate's command, not the test runner "
                "with no test named, not `factory.py check`" in flat
            ), role
            assert "run only the named tests a finding rests on" in flat, role
        behaviour = (FACTORY / "agents" / "reviewer-behaviour.md").read_text(encoding="utf-8")
        assert "**The end-to-end path** the spec or Approach describes" in behaviour


    def test_the_resolver_runs_the_conflicts_tests_and_check_for_a_full_run() -> None:
        """155 R9: the resolver runs the tests the conflict touched by name, a full run only through
        the `check` its prompt names, and its Evidence example is no bare `./check.sh`."""
        resolver = (FACTORY / "agents" / "resolver.md").read_text(encoding="utf-8")
        flat = " ".join(resolver.split())
        assert "Run the tests the conflict touched, by name" in flat
        assert "for a full run, the `check` command your prompt names" in flat
        commands = _evidence_commands(resolver)
        assert commands and "./check.sh" not in commands, commands

### Call 13

Command:
    sed -n 140,175p tests/conftest.py; cat .sdlc/work/426-*/../../../templates/plan.md 2>/dev/null | head -5; ls .sdlc/templates templates | head -30
Exit: 0
Output:
            for value in list(getattr(module, "__dict__", {}).values()):
                if isinstance(value, ModuleType) and hasattr(value, "MEMORY_POLL"):
    ---
    id: NNN
    slug: SLUG
    kind: plan
    created: YYYY-MM-DD
    ls: .sdlc/templates: No such file or directory
    templates:
    changelog.md
    checks.md
    direction.md
    findings.md
    inbox.md
    intent.md
    issue.md
    notes.md
    plan.md
    retro.md
    spec.md

### Call 14

Command:
    cat templates/plan.md
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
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

### Call 15

Command:
    grep -n "_tell(\|^def test\|_told(\|cmd_tell" tests/test_factory_edits.py tests/test_factory_decisions.py tests/test_factory_loop.py | grep -B1 "_tell(root\|_told(root\|cmd_tell" | grep "def test"
Exit: 0
Output:
    tests/test_factory_edits.py:182:def test_a_copy_the_agent_placed_is_never_the_restore_source(tmp_path):
    tests/test_factory_edits.py:220:def test_a_persons_write_row_vouches_no_record(tmp_path, capsys):
    tests/test_factory_edits.py:238:def test_a_direction_told_mid_session_is_no_agent_edit(tmp_path, capsys, monkeypatch):
    tests/test_factory_edits.py:254:def test_an_agent_edit_before_a_told_direction_still_stops(tmp_path, capsys):
    tests/test_factory_edits.py:270:def test_an_agent_edit_after_a_told_direction_still_stops(tmp_path, capsys):
    tests/test_factory_edits.py:286:def test_two_told_lines_in_one_session_chain(tmp_path, capsys):
    tests/test_factory_edits.py:306:def test_a_builder_that_removes_a_direction_told_mid_session_stops(tmp_path, capsys, monkeypatch):
    tests/test_factory_edits.py:332:def test_a_direction_left_in_place_or_told_before_stops_nothing(tmp_path, capsys):
    tests/test_factory_decisions.py:2088:def test_an_autopilot_spec_prompt_offers_no_nits(tmp_path, capsys, claude, monkeypatch) -> None:
    tests/test_factory_decisions.py:2111:def test_tell_appends_a_direction_and_removes_the_words_file(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:2142:def test_tell_refuses_outside_build(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:2215:def test_tell_ticks_an_open_finding_and_refuses_any_other_line(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2423:def test_a_blocking_reraise_resumes_the_builder_with_the_answer(tmp_path, capsys, monkeypatch):
    tests/test_factory_loop.py:2464:def test_a_direction_told_during_a_review_reads_as_direct_not_stop(tmp_path, capsys, monkeypatch):

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    targets = {
     "tests/test_factory_edits.py": ["test_a_persons_write_row_vouches_no_record","test_a_direction_told_mid_session_is_no_agent_edit","test_an_agent_edit_before_a_told_direction_still_stops","test_an_agent_edit_after_a_told_direction_still_stops","test_two_told_lines_in_one_session_chain","test_a_builder_that_removes_a_direction_told_mid_session_stops","test_a_direction_left_in_place_or_told_before_stops_nothing"],
     "tests/test_factory_decisions.py": ["test_tell_appends_a_direction_and_removes_the_words_file","test_tell_refuses_outside_build","test_tell_ticks_an_open_finding_and_refuses_any_other_line"],
     "tests/test_factory_loop.py": ["test_a_direction_told_during_a_review_reads_as_direct_not_stop"],
    }
    for f, names in targets.items():
        p = Path(f); lines = p.read_text(encoding="utf-8").split("\n")
        for n in names:
            i = next(k for k,l in enumerate(lines) if l.startswith(f"def {n}("))
            j = i
            while lines[j-1].startswith("@"): j -= 1
            lines.insert(j, '@pytest.mark.usefixtures("as_the_person")')
        p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    EOF
    git diff --stat
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 14, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'
     tests/conftest.py | 9 +++++++++
     1 file changed, 9 insertions(+)

### Call 17

Command:
    uv run --quiet python - <<'EOF'
    from pathlib import Path
    targets = {
     "tests/test_factory_edits.py": ["test_a_persons_write_row_vouches_no_record","test_a_direction_told_mid_session_is_no_agent_edit","test_an_agent_edit_before_a_told_direction_still_stops","test_an_agent_edit_after_a_told_direction_still_stops","test_two_told_lines_in_one_session_chain","test_a_builder_that_removes_a_direction_told_mid_session_stops","test_a_direction_left_in_place_or_told_before_stops_nothing"],
     "tests/test_factory_decisions.py": ["test_tell_appends_a_direction_and_removes_the_words_file","test_tell_refuses_outside_build","test_tell_ticks_an_open_finding_and_refuses_any_other_line"],
     "tests/test_factory_loop.py": ["test_a_direction_told_during_a_review_reads_as_direct_not_stop"],
    }
    for f, names in targets.items():
        p = Path(f); lines = p.read_text(encoding="utf-8").split("\n")
        for n in names:
            i = next(k for k,l in enumerate(lines) if l.startswith(f"def {n}("))
            j = i
            while lines[j-1].startswith("@"): j -= 1
            lines.insert(j, '@pytest.mark.usefixtures("as_the_person")')
        p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    EOF
    git diff --stat; grep -n "^import pytest" tests/test_factory_loop.py tests/test_factory_decisions.py
Exit: 0
Output:
     tests/conftest.py               | 9 +++++++++
     tests/test_factory_decisions.py | 3 +++
     tests/test_factory_edits.py     | 7 +++++++
     tests/test_factory_loop.py      | 1 +
     4 files changed, 20 insertions(+)
    tests/test_factory_loop.py:16:import pytest
    tests/test_factory_decisions.py:15:import pytest

### Call 18

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_a_stop_straight_after_land_offers_no_undo tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 4.13s

### Call 19

Command:
    grep -n 'committed = mine.get("pre") or _landing_commit(tree, name) is not None' plugins/factory/scripts/landing.py
Exit: 0
Output:
    3962:        committed = mine.get("pre") or _landing_commit(tree, name) is not None

### Call 20

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_a_stop_straight_after_land_offers_no_undo tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit 2>&1 | tail -4
Exit: 0
Output:
    tests/test_land.py:4679: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_stop_straight_after_land_offers_no_undo - A...
    1 failed, 1 passed in 3.55s

### Call 21

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "stop or put_back or train" 2>&1 | tail -6
Exit: 0
Output:
    ........................                                                 [100%]
    24 passed, 254 deselected in 23.36s

### Call 22

Command:
    grep -n '\["pre"\]\|"pre":\|get("pre")' plugins/factory/scripts/landing.py | head; grep -n "def _landing_commit" -A25 plugins/factory/scripts/landing.py; sed -n 3930,3962p plugins/factory/scripts/landing.py
Exit: 0
Output:
            folder = tree / factory.work_rel(tree) / name
            undo, why = _put_back(tree, folder, mine)
            if why:
                problems.append(f"couldn't put {name} back: {why}")
                continue
            if problem := _carry_fix(tree, folder, _fix_of(state, name)):
                problems.append(f"{name}: {problem}")
            if mine.get("pre"):
                factory._record_land(tree, folder, "stop", [f"the train stopped: {reason}"])
                if problem := _record_ejection(folder, "stop", state.get("began")):
                    problems.append(f"{name}: {problem}")
                _amend_record(tree, folder)
            entry = {"change": name, "undo": undo,
                     "head": (factory._git(tree, "rev-parse", "HEAD") or "")[:12]}  # fmt: skip
            # A move the put-back couldn't undo, offered to the person only while the work is still
            # uncommitted (422): once a landing commit holds it, a reset to before the move would
            # take the work off the branch, so only the base under it moved, and nothing is offered.
            moved = mine.get("moved") or {}
            undone = _back_to(mine) == moved.get("from")
            committed = _landing_commit(tree, name) is not None

### Call 23

Command:
    sed -n 3405,3420p plugins/factory/scripts/landing.py; sed -n 3182,3215p plugins/factory/scripts/landing.py; grep -n "def _amend_record" -A20 plugins/factory/scripts/landing.py | head -25
Exit: 0
Output:
    2370-    """The landing's own record (its gate, its review, a resolved conflict's marker, the run's
    2371-    costs), written after the change's commit, amended into that commit, so the change lands as
    2372-    one commit, and `sdlc.py base` and `close` find the worktree clean. Why not, or None: anything
    2373-    dirty outside the change's folder is not the landing's, and is refused, but the paths `also`
    2374-    names: a fix the builder made at landing (`cmd_land_fix()`), staged with the record. An
    2375-    untracked path outside the folder that the base branch ignores is not counted at all
    2376-    (`_base_ignored()`, 405): it can never land, and stays where it is. A tracked one always
    2377-    counts."""
    2378-    entries = _status_entries(root)
    2379-    if entries is None:
    2380-        return "git status couldn't be read"
    2381-    ignored = _base_ignored(root, _all_untracked_outside(entries, folder, root))
    2382-    dirty = [p for xy, p in entries if not (xy == "??" and p in ignored)]
    2383-    rel = folder.relative_to(root).as_posix() + "/"
    2384-    stray = [p for p in dirty if not p.startswith(rel) and p not in also]
    2385-    if stray:
    2386-        return f"uncommitted outside the change's folder: {', '.join(stray)}"
    2387-    if dirty:
    2388-        if f"\n{factory.LANDED}: " not in "\n" + (
    2389-            factory._git(root, "log", "-1", "--format=%B") or ""

### Call 24

Command:
    grep -n "def _carry_fix" -A30 plugins/factory/scripts/landing.py; git log -S'_landing_commit(tree, name) is not None' --oneline | head -3
Exit: 0
Output:
    3853-        path.write_text(text, encoding="utf-8", newline="\n")
    3854-    except OSError as e:
    3855-        return f"couldn't carry the fix {fix['ask']} in {LAND_FIX_CARRIED}: {e.strerror or e}"
    3856-    return None
    3857-
    3858-
    3859-def carried_fix(root: Path, folder: Path) -> dict | None:
    3860-    """The fix change `folder` carries from an earlier landing (400 R3): `{"ask": "R<n>", "words":
    3861-    …}`, its words from the person's ticked line in `decisions.md` (`read_fix_words()`), never from
    3862-    the file. None with no file, one the records ledger doesn't vouch for, or one naming no ticked
    3863-    `(person, fix)` line."""
    3864-    path = folder / LAND_FIX_CARRIED
    3865-    if not path.is_file() or not factory.vouched(root, folder, path):
    3866-        return None
    3867-    ask = path.read_text(encoding="utf-8").strip()
    3868-    words = read_fix_words(folder, ask) if ask else None
    3869-    return {"ask": ask, "words": words} if words is not None else None
    3870-
    42006ecf Close 422-landing-robustness-undo-first-ignored-digest-checks-proof
    249eaa0e The train records its undo before it moves a branch, ignored files never move a build's digest, and the arbiter counts a checks.md proof

### Call 25

Command:
    git diff --stat -- plugins/factory/scripts/
Exit: 0
Output:
    (Bash completed with no output)

### Call 26

Command:
    test "$SDLC_FACTORY_AGENT_SESSION" = 1 && uv run --group dev pytest -q -p no:randomly tests/test_factory_edits.py tests/test_factory_decisions.py::test_tell_appends_a_direction_and_removes_the_words_file tests/test_factory_decisions.py::test_tell_refuses_outside_build tests/test_factory_decisions.py::test_tell_ticks_an_open_finding_and_refuses_any_other_line tests/test_factory_loop.py::test_a_direction_told_during_a_review_reads_as_direct_not_stop tests/test_factory_agent.py::test_every_session_is_marked_and_tell_refuses_inside_one
Exit: 4
Output:
    ERROR: not found: <path-to-clone>/.claude/worktrees/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews/tests/test_factory_agent.py::test_every_session_is_marked_and_tell_refuses_inside_one
    (no match in any of [<Module test_factory_agent.py>])


    no tests ran in 0.54s

### Call 27

Command:
    sed -n 2075,2082p tests/test_factory_agent.py | grep def
Exit: 0
Output:
    def test_an_agent_session_is_marked_and_tell_refuses_inside_one(tmp_path, capsys, monkeypatch):

### Call 28

Command:
    test "$SDLC_FACTORY_AGENT_SESSION" = 1 && uv run --group dev pytest -q -p no:randomly tests/test_factory_edits.py tests/test_factory_decisions.py::test_tell_appends_a_direction_and_removes_the_words_file tests/test_factory_decisions.py::test_tell_refuses_outside_build tests/test_factory_decisions.py::test_tell_ticks_an_open_finding_and_refuses_any_other_line tests/test_factory_loop.py::test_a_direction_told_during_a_review_reads_as_direct_not_stop tests/test_factory_agent.py::test_an_agent_session_is_marked_and_tell_refuses_inside_one
Exit: 0
Output:
    ......................                                                   [100%]
    22 passed in 3.79s

### Call 29

Command:
    for f in plugins/factory/agents/reviewer-code.md plugins/factory/agents/reviewer-test.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'reader of agent-written text' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'built from real replies, several shapes of each' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'how to fix the reply in one mend' || exit 1; done
Exit: 0
Output:
    (Bash completed with no output)

### Call 30

Command:
    uv run --group dev ruff check tests/conftest.py tests/test_land.py tests/test_factory_edits.py tests/test_factory_decisions.py tests/test_factory_loop.py && uv run --group dev ruff format --check tests/conftest.py tests/test_land.py tests/test_factory_edits.py tests/test_factory_decisions.py tests/test_factory_loop.py
Exit: 0
Output:
    All checks passed!
    5 files already formatted

### Call 31

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_skills.py tests/test_factory_docs.py tests/test_nothing_local.py
Exit: 0
Output:
    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........................................................................ [ 38%]
    ........................................................................ [ 50%]
    ........................................................................ [ 63%]
    ........................................................................ [ 76%]
    ........................................................................ [ 88%]
    ...............................................................          [100%]
    567 passed in 6.74s

### Call 32

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_a_stop_straight_after_land_offers_no_undo tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 3.58s

### Call 33

Command:
    git diff --quiet -- plugins/factory/scripts scripts && git status --short
Exit: 0
Output:
     M plugins/factory/agents/reviewer-code.md
     M plugins/factory/agents/reviewer-test.md
     M tests/conftest.py
     M tests/test_factory_decisions.py
     M tests/test_factory_edits.py
     M tests/test_factory_loop.py
     M tests/test_land.py
    ?? .sdlc/work/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews/

