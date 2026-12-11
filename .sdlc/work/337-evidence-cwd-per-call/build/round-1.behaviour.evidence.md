# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 32628571-35c8-4278-95c0-ebf22751b205
Task: review

### Call 1

Command:
    ls -R .sdlc/work/337-evidence-cwd-per-call && git log --oneline -8 && git status --short && git diff --stat main...HEAD
Exit: 0
Output:
    6fb91754 Retrospective 2026-12-11
    b31696f4 Close 335-change-folder-paths-ignored
    33c9facc A host ignore rule can't silently drop part of a change's folder
    df76acfd Close 334-pin-git-call-overrides
    db487956 A git call that drops the value it sets over `git_env()` fails a test
    0646c0dc File 2026-12-11-4
    fe3548bb Release 1.14.1
    d6a9a742 Close 333-git-hooks-without-plugin-env
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M scripts/factory_records.py
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_land.py
     M tests/test_modules.py
    ?? .sdlc/work/337-evidence-cwd-per-call/
    ?? tests/fixtures/evidence-327-behaviour.evidence.md
    ?? tests/fixtures/evidence-327-behaviour.md

### Call 2

Command:
    git diff HEAD -- plugins scripts docs
Exit: 0
Output:
    -        out["evidence"] = evidence._record_evidence(root, folder, target, session, task, calls)
    +        out["evidence"] = evidence._record_evidence(
    +            root, folder, target, session, task, calls, replaced
    +        )
         if mending:
             landed = task in LAND_TASKS
             rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
    diff --git a/scripts/factory_records.py b/scripts/factory_records.py
    index d035f31f..5de0703e 100644
    --- a/scripts/factory_records.py
    +++ b/scripts/factory_records.py
    @@ -61,7 +61,7 @@ MEND_CAUSES = Path("runs") / "mend-causes"
     MEND_CAUSE_NAMES = (
         "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",
         "verdict-lines", "decision-lines", "uncarried-default", "no-reason", "arbiter-answers",
    -    "refused", "other",
    +    "refused", "copied", "other",
     )  # fmt: skip
     BUILDER_SESSIONS = Path("runs") / "builder.sessions"
     SESSIONS = ".sessions"

### Call 3

Command:
    git diff HEAD -- tests; ls tests/fixtures; ls .sdlc/work/337-evidence-cwd-per-call/checks.md 2>&1
Exit: 1
Output:
    +    "CITED_REFUSED", "CITED_COPIED", "REFUSED_BEFORE_RUN", "_refused", "_refused_why",
    +    "_ran_in", "_copied",
         "FILE_READERS", "READ_NOT_RUN", "_reads_a_file", "evidence_problems",
         "EXIT_CODE_RE", "ECHO_EXIT_RE", "_result_text", "session_calls", "_read_result",
     }  # fmt: skip
    board
    close-output.json
    eval-trace-no-git.jsonl
    evidence-327-behaviour.evidence.md
    evidence-327-behaviour.md
    evidence-part-behaviour.evidence.md
    evidence-part-behaviour.md
    land-record-cases.json
    opening-cases.json
    plugin-list.json
    stream-bash-calls.jsonl
    stream-powershell-calls.jsonl
    stream-two-replies.jsonl
    verified-in-own-words
    ls: .sdlc/work/337-evidence-cwd-per-call/checks.md: No such file or directory

### Call 4

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_327_s_behaviour_check_reads_as_run tests/test_evidence_record.py::test_a_failed_call_s_move_inside_the_checkout_moves_nothing tests/test_evidence_record.py::test_a_failed_call_s_move_away_still_leaves tests/test_evidence_record.py::test_a_copied_reply_is_named_copied tests/test_evidence_record.py::test_a_reply_is_copied_only_when_its_session_ran_none_of_it tests/test_evidence_record.py::test_a_copied_reply_keeps_every_problem tests/test_evidence_record.py::test_a_replaced_line_changes_no_call_read tests/test_factory_agent.py::test_a_mending_session_records_what_it_replaced tests/test_factory_agent.py::test_each_mend_cause_comes_from_its_own_stop
Exit: 0
Output:
    ......................                                                   [100%]
    22 passed in 4.68s

### Call 5

Command:
    grep -n "copied reply" plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py
Exit: 0
Output:
    plugins/factory/README.md:436:  after a trip elsewhere, a failed call's move inside the checkout, a copied reply, a record never
    plugins/factory/scripts/evidence.py:56:A copied reply (337). A mending session (`mend`, `reask`, `land-mend`, `land-reask`) writes its
    plugins/factory/scripts/evidence.py:783:# A never-ran citation of a copied reply (337 R7, `_copied()`), said in words of its own.
    docs/REFERENCE.md:1643:`runs/mend-causes` (a missing `## Evidence`, a citation never run, a copied reply, `copied`,

### Call 6

Command:
    git rev-parse c8015fc5:.sdlc/work/327-round-check-by-reach/build/round-1.behaviour.evidence.md c8015fc5:.sdlc/work/327-round-check-by-reach/reviews/round-1/behaviour.md; git hash-object tests/fixtures/evidence-327-behaviour.evidence.md tests/fixtures/evidence-327-behaviour.md; git ls-tree -r --name-only c8015fc5 .sdlc/work | grep behaviour
Exit: 0
Output:
    fatal: path '.sdlc/work/327-round-check-by-reach/build/round-1.behaviour.evidence.md' does not exist in 'c8015fc5'
    c8015fc5:.sdlc/work/327-round-check-by-reach/build/round-1.behaviour.evidence.md
    5db98a23ca76981a717e3c9542eca10acabcd766
    85e1347206ffc44a281463a7c3261de2bddf2062
    .sdlc/work/327-round-selector-runs-script/build/round-1.behaviour.evidence.md
    .sdlc/work/327-round-selector-runs-script/reviews/round-1/behaviour.md
    .sdlc/work/327-round-selector-runs-script/runs/reviewer-behaviour.sessions

### Call 7

Command:
    git rev-parse c8015fc5:.sdlc/work/327-round-selector-runs-script/build/round-1.behaviour.evidence.md c8015fc5:.sdlc/work/327-round-selector-runs-script/reviews/round-1/behaviour.md && grep -n -B3 -A45 "def test_327_s_behaviour_check_reads_as_run" tests/test_evidence_record.py; grep -n -A25 "^def _change\b\|^def _change(" tests/test_evidence_record.py
Exit: 0
Output:
    1675-    folder = tree / ".sdlc" / "work" / REAL
    1676-    reply = folder / "reviews" / "round-1" / "behaviour.md"
    1677-    record = folder / "build" / "round-1.behaviour.evidence.md"
    1678-    for path, name in ((reply, "evidence-327-behaviour.md"),
    1679-                       (record, "evidence-327-behaviour.evidence.md")):  # fmt: skip
    1680-        path.parent.mkdir(parents=True, exist_ok=True)
    1681-        text = (FIXTURES / name).read_text(encoding="utf-8")
    1682-        if path == record:
    1683-            factory._vouch(tree, folder, path, text)
    1684-        path.write_text(text, encoding="utf-8", newline="\n")
    1685-    own = f"cd <path-to-clone>/.claude/worktrees/{REAL} && "
    1686-    calls = factory.evidence.read_evidence_record(record.read_text(encoding="utf-8"))
    1687-    bare = {" ".join(c["command"].split()) for c in calls}
    1688-    cited = factory.evidence.cited_commands(reply.read_text(encoding="utf-8"))
    1689-    ran = [c for c in cited if " ".join(c.removeprefix(own).split()) in bare]
    1690-    assert len(ran) >= 2, ran
    1691-    found = factory.evidence.evidence_problems(tree, folder, reply, "behaviour")
    1692-    for command in ran:
    1693-        shown = " ".join(command.split())
    1694-        assert not [p for p in found if f"`{shown}`" in p], (command, found)

### Call 8

Command:
    S=$(mktemp -d) && echo $S && mkdir $S/base && git -C <path-to-clone>/.claude/worktrees/337-evidence-cwd-per-call archive HEAD plugins/factory scripts templates | tar -x -C $S/base && cat > $S/probe.py <<'EOF'
    import importlib.util, subprocess, sys, tempfile
    from pathlib import Path

    src, fixtures = Path(sys.argv[1]), Path(sys.argv[2])
    spec = importlib.util.spec_from_file_location("factory", src / "plugins/factory/scripts/factory.py")
    factory = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = factory
    spec.loader.exec_module(factory)
    NAME = "327-round-selector-runs-script"
    root = Path(tempfile.mkdtemp()).resolve() / "repo"
    root.mkdir()
    git = lambda *a: subprocess.run(["git", "-C", str(root), *a], check=True, capture_output=True)
    git("init", "-q", "-b", "main")
    git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "--allow-empty", "-m", "i")
    tree = root / ".claude/worktrees" / NAME
    git("worktree", "add", "-q", "-b", NAME, str(tree), "main")
    folder = tree / ".sdlc/work" / NAME
    reply = folder / "reviews/round-1/behaviour.md"
    record = folder / "build/round-1.behaviour.evidence.md"
    for path, name in ((reply, "evidence-327-behaviour.md"), (record, "evidence-327-behaviour.evidence.md")):
        path.parent.mkdir(parents=True, exist_ok=True)
        text = (fixtures / name).read_text(encoding="utf-8")
        if path == record:
            factory._vouch(tree, folder, path, text)
        path.write_text(text, encoding="utf-8")
    cited = factory.evidence.cited_commands(reply.read_text(encoding="utf-8"))
    found = factory.evidence.evidence_problems(tree, folder, reply, "behaviour")
    print("cited:", len(cited), "problems:", len(found))
    for p in found:
        print(" -", p[:420])
    EOF
Exit: 0
Output:
    <tmp>/tmp.fmkcn2yBxT

### Call 9

Command:
    uv run --group dev python -B <tmp>/tmp.fmkcn2yBxT/probe.py <tmp>/tmp.fmkcn2yBxT/base tests/fixtures
Exit: 0
Output:
    cited: 6 problems: 6
     - reviews/round-1/behaviour.md: `cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && python3 -c ' import importlib.util, pathlib, re s=importlib.util.spec_from_file_location("r", ".sdlc/round-tests.py"); r=importlib.util
     - reviews/round-1/behaviour.md: `cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && grep -n "str(factory.FACTORY_SCRIPT)" tests/test_autopilot.py`: the session never ran it; it ran `cd <path-to-clone>/.claude/worktrees/
     - reviews/round-1/behaviour.md: `cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && grep -nE -B14 -A6 "str\(factory\.FACTORY_SCRIPT\)" tests/test_autopilot.py; grep -nE "^FACTORY_SCRIPT|^ FACTORY_SCRIPT|FACTORY_SCRIPT =
     - reviews/round-1/behaviour.md: `cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && SDLC_CHANGED=plugins/factory/scripts/factory.py SDLC_FORK=HEAD python3 .sdlc/round-tests.py`: the session never ran it; it ran `cd <pat
     - reviews/round-1/behaviour.md: `cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && git status --short; grep -nE "\.(__file__|FACTORY_SCRIPT|SCRIPT)\b" tests/test_*.py`: the session never ran it; it ran `cd <path-to-clo
     - reviews/round-1/behaviour.md: `cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && uv run --quiet --group dev pytest -q tests/test_round_tests.py`: the session never ran it; it ran `cd <path-to-clone>/.claude/worktrees

### Call 10

Command:
    uv run --group dev python -B <tmp>/tmp.fmkcn2yBxT/probe.py "$PWD" tests/fixtures
Exit: 0
Output:
    cited: 6 problems: 0

### Call 11

Command:
    git hash-object tests/fixtures/evidence-327-behaviour.evidence.md tests/fixtures/evidence-327-behaviour.md
Exit: 0
Output:
    5db98a23ca76981a717e3c9542eca10acabcd766
    85e1347206ffc44a281463a7c3261de2bddf2062

### Call 12

Command:
    git rev-parse c8015fc5:.sdlc/work/327-round-selector-runs-script/build/round-1.behaviour.evidence.md c8015fc5:.sdlc/work/327-round-selector-runs-script/reviews/round-1/behaviour.md
Exit: 0
Output:
    5db98a23ca76981a717e3c9542eca10acabcd766
    85e1347206ffc44a281463a7c3261de2bddf2062

### Call 13

Command:
    git diff --numstat HEAD -- tests/test_evidence_record.py
Exit: 0
Output:
    199	0	tests/test_evidence_record.py

### Call 14

Command:
    rm -rf <tmp>/tmp.fmkcn2yBxT
Exit: 0
Output:
    (Bash completed with no output)

