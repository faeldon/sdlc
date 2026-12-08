# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 695fcd66-c6ef-41ce-8277-3db4be9cfdfc
Task: land-review

### Call 1

Command:
    ls .sdlc/work/322-evidence-false-stops .sdlc/work/322-evidence-false-stops/build .sdlc/work/322-evidence-false-stops/reviews/* && git log --oneline -8 && git diff --stat ebb8b628c9e437673768a7d1ea204c97304b47c9...HEAD
Exit: 0
Output:
     .../322-evidence-false-stops/runs/land-times.jsonl |    4 +
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../322-evidence-false-stops/runs/spec-draft.md    |  172 ++++
     .../runs/spec-questions.md                         |   14 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/322-evidence-false-stops/runs/step.md   |    6 +
     .sdlc/work/322-evidence-false-stops/spec.md        |  172 ++++
     plugins/factory/README.md                          |    3 +-
     plugins/factory/agents/builder.md                  |   16 +-
     plugins/factory/agents/reviewer-behaviour.md       |   12 +-
     plugins/factory/scripts/evidence.py                |  111 ++-
     plugins/factory/scripts/factory.py                 |    9 +-
     scripts/factory_records.py                         |    3 +-
     tests/test_evidence_record.py                      |  190 +++-
     tests/test_factory_agent.py                        |   10 +
     tests/test_modules.py                              |    4 +-
     48 files changed, 3153 insertions(+), 41 deletions(-)

### Call 2

Command:
    git diff ebb8b628c9e437673768a7d1ea204c97304b47c9...HEAD -- plugins scripts tests; ls .sdlc/work/322-evidence-false-stops/checks.md .sdlc/work/322-evidence-false-stops/decisions.md
Exit: 1
Output:
    +@pytest.mark.portable
    +def test_the_evidence_prompts_ask_for_a_response_of_its_own() -> None:
    +    """322 R8: the builder's and the behaviour check's prompts each say to run a command they
    +    will cite in a response of its own, and to run a refused one again that way."""
    +    for name in ("builder.md", "reviewer-behaviour.md"):
    +        text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
    +        assert "in a response of its own" in text, name
    +        assert "refused before it started" in text, name
    diff --git a/tests/test_factory_agent.py b/tests/test_factory_agent.py
    index a04985c8..f2ccfed3 100644
    --- a/tests/test_factory_agent.py
    +++ b/tests/test_factory_agent.py
    @@ -1821,6 +1821,11 @@ def _stop(folder: Path, cause: str) -> tuple[str, list[str]]:
         if cause == "no-exit":
             _cited(folder, report, "./check.sh", [_call("./check.sh", None)])
             return "builder", judged(report, "builder")
    +    if cause == "refused":
    +        # 322 R7: every run of it refused by the harness before it started (2026-12-08-19).
    +        why = "The server-side auto mode classifier gave no verdict for Bash: another call"
    +        _cited(folder, report, "./c

### Call 3

Command:
    git diff ebb8b628c9e437673768a7d1ea204c97304b47c9...HEAD -- plugins/factory/scripts scripts
Exit: 0
Output:
    +    (evidence.READ_NOT_RUN, "read-cited"), (evidence.CITED_REFUSED, "refused"),
    +    (evidence.CITED_NEVER_RAN, "never-run"), (evidence.CITED_NO_EXIT, "no-exit"),
    +    (evidence.CITED_PART_RUN, "part-run"), (evidence.CITED_RED_RUN, "red-run"),
     )  # fmt: skip


    diff --git a/scripts/factory_records.py b/scripts/factory_records.py
    index fdc83d32..713ed091 100644
    --- a/scripts/factory_records.py
    +++ b/scripts/factory_records.py
    @@ -60,7 +60,8 @@ MENDED = Path("runs") / "mended"
     MEND_CAUSES = Path("runs") / "mend-causes"
     MEND_CAUSE_NAMES = (
         "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",
    -    "verdict-lines", "decision-lines", "uncarried-default", "no-reason", "arbiter-answers", "other",
    +    "verdict-lines", "decision-lines", "uncarried-default", "no-reason", "arbiter-answers",
    +    "refused", "other",
     )  # fmt: skip
     BUILDER_SESSIONS = Path("runs") / "builder.sessions"
     SESSIONS = ".sessions"

### Call 4

Command:
    ls .sdlc/work/322-evidence-false-stops; git status --short; git rev-parse HEAD
Exit: 0
Output:
    build
    decision.md
    findings.md
    intent.md
    plan.md
    reviews
    runs
    spec.md
     M .sdlc/work/322-evidence-false-stops/runs/land-step.md
     M .sdlc/work/322-evidence-false-stops/runs/land-times.jsonl
     M .sdlc/work/322-evidence-false-stops/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/322-evidence-false-stops/build/land-2.gate.md
    8f120367998cdc000d3562d72488a79ea2f7d942

### Call 5

Command:
    git log --all --format='%h %s' -- '.sdlc/work/313-host-skill-cases/build/round-3.behaviour.evidence.md' | head; git show --stat --format='%h %s' c97a9847 | grep -E 'round-3|behaviour|reask|mend'
Exit: 0
Output:
    ae1d52d6 Close 313-host-skill-cases
    c97a9847 A host declares its own skills' cases, and ship and the landing run them
     .../build/round-1.behaviour.evidence.md            |  545 +++++
     .../build/round-2.behaviour.evidence.md            |  746 +++++++
     .../build/round-3.behaviour.evidence.md            |  694 +++++++
     .../313-host-skill-cases/build/round-3.evidence.md |  132 ++
     .../work/313-host-skill-cases/build/round-3.files  |   15 +
     .../313-host-skill-cases/build/round-3.gate.md     |   94 +
     .sdlc/work/313-host-skill-cases/build/round-3.md   |   19 +
     .../reviews/round-1/behaviour.md                   |   43 +
     .../reviews/round-2/behaviour.md                   |   38 +
     .../reviews/round-3/behaviour.md                   |   32 +
     .../313-host-skill-cases/reviews/round-3/code.md   |   22 +
     .../313-host-skill-cases/reviews/round-3/docs.md   |   17 +
     .../reviews/round-3/security.md                    |   17 +
     .../313-host-skill-cases/reviews/round-3/test.md   |   19 +
     .sdlc/work/313-host-skill-cases/runs/mend-causes   |    4 +
     .sdlc/work/313-host-skill-cases/runs/mended        |    4 +
     .../runs/reviewer-behaviour.sessions               |    5 +

### Call 6

Command:
    grep -n "def read_evidence_record\|def write_evidence_record\|def session_calls\|def evidence_record\|def _own_checkout\|def cited_commands" -A25 plugins/factory/scripts/evidence.py | head -150; grep -n "def _call\b" -A14 tests/test_evidence_record.py; sed -n 1,60p tests/test_evidence_record.py
Exit: 0
Output:
        assert BEHAVIOUR in told and BUILDER not in told and OTHER not in told, told

        case = Case(tmp_path / "land", monkeypatch)
        landed = [
            "reviews/land-1/behaviour.md: `npm test` has no `exit:` line",
            "reviews/land-1/behaviour.md: `npm run e2e` has no `exit:` line",
            "reviews/land-1/verified.md: C1 answered twice",
        ]
        case.verdict = {"next": "mend", "mend": ["behaviour"], "problems": landed}
        told = case.land("land-mend", "behaviour")
        assert landed[0] in told and landed[1] in told and landed[2] not in told, told
        assert "; ".join(landed[:2]) in told
        assert prompted.PROMPT_PARTS["mend"]["evidence"] == frozenset({"problems"})


    # ---------------------------------------------------------------- R2, R3: the session's calls


    def _stream(*calls: tuple[str, object, object]) -> str:
        """A stream-json session in the recorded shape, one Bash call for each `(command, content,

### Call 7

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py -n 4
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
    636 passed in 208.20s (0:03:28)

### Call 8

Command:
    git show c97a9847:.sdlc/work/313-host-skill-cases/reviews/round-3/behaviour.md; git show c97a9847:.sdlc/work/313-host-skill-cases/runs/mend-causes; git show c97a9847:.sdlc/work/313-host-skill-cases/build/round-3.behaviour.evidence.md | grep -n "^## Run\|^### Call\|^Exit\|Shell cwd\|    cd " 
Exit: 0
Output:
    515:### Call 5
    519:Exit: 0
    542:### Call 6
    546:Exit: 0
    569:### Call 7
    573:Exit: 0
    578:### Call 8
    582:Exit: 0
    587:### Call 9
    590:    cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py cases 001
    591:Exit: 1
    614:### Call 10
    618:Exit: 1
    641:### Call 11
    644:    cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py land-check
    645:Exit: 0
    666:    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases
    668:### Call 12
    672:Exit: 0
    693:    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 9

Command:
    mkdir -p /tmp/beh322l2 && cat > /tmp/beh322l2/replay.py <<'EOF'
    """Replay 313's round-3 behaviour reply and a 2026-12-08-19-shaped stream through the judge."""
    import importlib.util, json, subprocess, sys, tempfile
    from pathlib import Path

    src = Path.cwd()
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("factory", src / "plugins/factory/scripts/factory.py")
    factory = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = factory
    spec.loader.exec_module(factory)
    ev = factory.evidence


    def git(at, *a):
        return subprocess.run(["git", "-C", str(at), *a], check=True, capture_output=True,
                              encoding="utf-8").stdout


    NAME = "313-host-skill-cases"
    main = Path(tempfile.mkdtemp(dir="/tmp/beh322l2")).resolve() / "repo"
    main.mkdir()
    git(main, "init", "-q", "-b", "main")
    git(main, "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q",
        "--allow-empty", "-m", "i")
    tree = main / ".claude/worktrees" / NAME
    git(main, "worktree", "add", "-q", str(tree), "-b", NAME)
    folder = tree / ".sdlc/work" / NAME

    old = lambda rel: git(src, "show", f"c97a9847:.sdlc/work/{NAME}/{rel}")
    reply = folder / "reviews/round-3/behaviour.md"
    reply.parent.mkdir(parents=True)
    reply.write_text(old("reviews/round-3/behaviour.md"), encoding="utf-8")
    record = ev.evidence_record(folder, reply)
    record.parent.mkdir(parents=True)
    text = old("build/round-3.behaviour.evidence.md")
    factory._vouch(tree, folder, record, text)
    record.write_text(text, encoding="utf-8", newline="\n")
    print("313 round-3 behaviour:", ev.evidence_problems(tree, folder, reply, "behaviour"))


    def stream(*calls):
        out = []
        for i, (cmd, content, err) in enumerate(calls):
            out.append({"type": "assistant", "parent_tool_use_id": None, "message": {"content": [
                {"type": "tool_use", "id": f"t{i}", "name": "Bash", "input": {"command": cmd}}]}})
            out.append({"type": "user", "parent_tool_use_id": None, "message": {"content": [
                {"type": "tool_result", "tool_use_id": f"t{i}", "content": content, "is_error": err}]}})
        return "\n".join(json.dumps(e) for e in out)


    CMD = "uv run pytest -q tests/test_drafts.py"
    NO = ("The server-side auto mode classifier gave no verdict for Bash: another call in this "
          "response was changed after auto mode reviewed it, or could not be confirmed unchanged")


    def judge(n, *runs, cited=CMD, role="builder"):
        rep = folder / (f"build/round-{n}.md" if role == "builder"
                        else f"reviews/round-{n}/behaviour.md")
        rep.parent.mkdir(parents=True, exist_ok=True)
        rep.write_text(f"VERDICT: PASS\n\n## Evidence\n\n$ {cited}\n", encoding="utf-8")
        for k, r in enumerate(runs, 1):
            path = ev.write_evidence_record(tree, folder, rep, f"s{k}", "build",
                                            ev.session_calls(stream(*r)))
        before = path.read_bytes()
        found = ev.evidence_problems(tree, folder, rep, role)
        assert path.read_bytes() == before
        return found


    green, refused = (CMD, "58 passed", False), (CMD, NO, True)
    red = (CMD, "Exit code 1\n1 failed", True)
    print("green, refused, refused:", judge(1, [green, refused], [refused]))
    print("red, refused, builder:", judge(2, [red, refused], [refused]))
    print("red, refused, behaviour:", judge(2, [red, refused], [refused], role="behaviour"))
    found = judge(3, [refused])
    print("only refused:", found, factory.mend_causes("builder", found))
    print("green then timeout:", judge(4, [green, (CMD, "Command timed out after 2m", True)]))
    print("never ran:", judge(5, [("ls", "", False)]))
    away = (f"cd /opt/scratch/host && ls", "", False)
    print("ran only away:", judge(6, [away, green], cited=f"cd <path-to-clone> && {CMD}"))
    EOF
    uv run --group dev python /tmp/beh322l2/replay.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    313 round-3 behaviour: []
    green, refused, refused: []
    red, refused, builder: ['build/round-2.md: `uv run pytest -q tests/test_drafts.py`: its last run exited 1']
    red, refused, behaviour: []
    only refused: ['build/round-3.md: `uv run pytest -q tests/test_drafts.py`: the harness refused every run of it before it started (The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after
    green then timeout: ['build/round-4.md: `uv run pytest -q tests/test_drafts.py`: its last run has no exit (Command timed out after 2m)']
    never ran: ['build/round-5.md: `uv run pytest -q tests/test_drafts.py`: the session never ran it']
    ran only away: ['build/round-6.md: `cd <path-to-clone> && uv run pytest -q tests/test_drafts.py`: the session never ran it; it ran `cd /opt/scratch/host && ls`']

### Call 10

Command:
    uv run --group dev python /tmp/beh322l2/replay.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    313 round-3 behaviour: []
    green, refused, refused: []
    red, refused, builder: ['build/round-2.md: `uv run pytest -q tests/test_drafts.py`: its last run exited 1']
    red, refused, behaviour: []
    only refused: ['build/round-3.md: `uv run pytest -q tests/test_drafts.py`: the harness refused every run of it before it started (The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after
    green then timeout: ['build/round-4.md: `uv run pytest -q tests/test_drafts.py`: its last run has no exit (Command timed out after 2m)']
    never ran: ['build/round-5.md: `uv run pytest -q tests/test_drafts.py`: the session never ran it']
    ran only away: ['build/round-6.md: `cd <path-to-clone> && uv run pytest -q tests/test_drafts.py`: the session never ran it; it ran `cd /opt/scratch/host && ls`']

