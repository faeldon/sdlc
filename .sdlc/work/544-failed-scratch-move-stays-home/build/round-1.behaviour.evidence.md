# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1fdb9888-fddc-45e6-9f21-01ba415703ac
Task: review

### Call 1

Command:
    cd .sdlc/work/544-failed-scratch-move-stays-home; ls -R . ; cat intent.md spec.md checks.md decisions.md; cat build/round-1.gate.md
Exit: 75
Output:
    544-failed-scratch-move-stays-home: the machine's slots stayed short for 303.2s, so the command didn't run

### Call 2

Command:
    git log --oneline -8; git status --short; git diff main...HEAD --stat; git diff main...HEAD -- . ':!.sdlc'
Exit: 75
Output:
    544-failed-scratch-move-stays-home: the machine's slots stayed short for 303.2s, so the command didn't run

### Call 3

Command:
    cd .sdlc/work/544-failed-scratch-move-stays-home; ls -R . ; cat intent.md spec.md checks.md decisions.md; cat build/round-1.gate.md
Exit: 75
Output:
    544-failed-scratch-move-stays-home: the machine's slots stayed short for 303s, so the command didn't run

### Call 4

Command:
    git diff main...HEAD -- plugins tests
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    git status --short; git log --oneline -4; git diff main --stat
Exit: 0
Output:
     .sdlc/work/inbox.md                      |  70 +++++++--------
     docs/FEATURES.md                         |   2 +-
     docs/REFERENCE.md                        |  14 ++-
     guide/process.md                         |   6 +-
     plugins/factory/README.md                |  18 ++--
     plugins/factory/scripts/evidence.py      |  41 +++++++--
     plugins/factory/scripts/factory.py       | 112 ++++++------------------
     plugins/factory/skills/build/answers.md  |   3 +-
     plugins/factory/skills/instruct/SKILL.md |  13 ++-
     scripts/board.py                         |  14 +--
     scripts/sdlc.py                          |  19 ++---
     tests/test_board.py                      |  22 +----
     tests/test_evidence_record.py            |  41 +++++++++
     tests/test_factory_loop.py               | 141 -------------------------------
     tests/test_modules.py                    |   8 +-
     tests/test_next_up.py                    |   3 +-
     tests/test_sdlc.py                       |  75 ----------------
     tests/test_skills.py                     |  16 +---
     tests/test_supervisor.py                 |  81 ++----------------
     20 files changed, 189 insertions(+), 512 deletions(-)

### Call 6

Command:
    git diff HEAD
Exit: 0
Output:
    +    "BARE_TMP", "_scratch",
         "_home", "_own_checkout", "_home_cd", "CWD_RESET", "_home_calls", "_home_walk",
         "_home_run", "HEREDOC_RE", "_still_open",
         "cited_commands",
    @@ -2747,11 +2748,12 @@ def test_preview_cut_keeps_forty_lines(script: Path) -> None:
         assert cut == forty + "\n… 2 more lines, shown above"


    -def test_the_evidence_clone_mark_is_the_factorys() -> None:
    -    """305: the bare mark the evidence check reads a session's own checkout by is the one
    -    `_placeholders()` writes."""
    +def test_the_evidence_marks_are_the_factorys() -> None:
    +    """305, 544: the marks the evidence check reads a session's own checkout and a scratch
    +    directory by are the ones `_placeholders()` writes."""
         factory = _load("factory_clone_mark", FACTORY_PY)
         assert factory.evidence.BARE_CLONE == factory.run_records.CLONE_MARK
    +    assert factory.evidence.BARE_TMP == factory.run_records.TMP_MARK


     def test_the_bands_figures_are_autopilots(tmp_path) -> None:

### Call 7

Command:
    uv run --group dev pytest -q -n 1 tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing tests/test_evidence_record.py::test_a_scratch_move_that_may_have_carried_still_leaves tests/test_evidence_record.py::test_a_failed_call_s_move_away_still_leaves tests/test_modules.py::test_the_evidence_marks_are_the_factorys
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 75.02s (0:01:15)

### Call 8

Command:
    git log --all --format='%h %s' -- '.sdlc/work/540-*/build/round-1.behaviour.evidence.md' | head; grep -n "TMP_MARK\|def _placeholders" -A0 scripts/run_records.py plugins/factory/scripts/factory.py; grep -n "def _placeholders" -A45 plugins/factory/scripts/factory.py; grep -n "def _tree_runs" -B5 -A40 tests/test_evidence_record.py
Exit: 0
Output:
    1845-    tree = tmp_path / "repo" / ".claude" / "worktrees" / NAME
    1846-    main = tmp_path / "repo"
    1847-    trip = f"cd /opt/scratch/host && {ABSENT}"
    1848-    home = f"cd <path-to-clone> && {PYTEST}"
    1849-    spelled = f"cd <path-to-clone>/.claude/worktrees/{NAME} && {PYTEST}"
    1850-    reset = f"some output\nShell cwd was reset to {tree}"
    1851-    # (a)
    1852-    for cited in (home, spelled):
    1853-        found = _tree_runs(tmp_path, cited, [_call(trip, 0, reset), _call(PYTEST, 0)])
    1854-        assert found == [], (cited, found)
    1855-    # (b), (c)
    1856-    for output in ("some output", f"some output\nShell cwd was reset to {main}",
    1857-                   f"Shell cwd was reset to {tree}\nsome output"):  # fmt: skip
    1858-        found = _tree_runs(tmp_path, home, [_call(trip, 0, output), _call(PYTEST, 0)])
    1859-        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (output, found)
    1860-    # (d)
    1861-    found = _tree_runs(tmp_path, home, [_call(trip, 0)], [_call(PYTEST, 0)])
    1862-    assert found == [], found
    1863-    # (e)
    1864-    calls = [_call(PYTEST, 0), _call(trip, 0), _call(PYTEST, 1)]

### Call 9

Command:
    S=$(mktemp -d); echo $S; git show '8dade6a3^:.sdlc/work/540-fenced-prompts-arent-a-scaffold/build/round-1.behaviour.evidence.md' > $S/rec.md; grep -n "" $S/rec.md | cut -c1-260; grep -n "def evidence_problems\|def read_evidence_record\|def _home_cd\|def cited_commands" -A40 plugins/factory/scripts/evidence.py
Exit: 0
Output:
    26:    21eb7825 Close 537-review-a-teammates-pull-request
    27:    a56b3822 The plugin's reviewers draft a review of a teammate's pull request, posted on the person's yes
    28:     M AGENTS.md
    29:     M docs/REFERENCE.md
    30:     M plugins/factory/scripts/factory.py
    31:     M scripts/sdlc.py
    32:     M tests/test_factory_agent.py
    33:     M tests/test_sdlc.py
    34:    ?? .sdlc/work/540-fenced-prompts-arent-a-scaffold/
    35:    1
    36:
    37:### Call 2
    38:
    39:Command:
    40:    cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/.sdlc/work/540-fenced-prompts-arent-a-scaffold; cat intent.md decisions.md plan.md build/round-1.gate.md build/round-1.md; ls runs
    41:Exit: 0
    42:Output:
    43:      - OPTION: add a second prompt outside the fence in `templates/checks.md` — no special case; a host's own copy of the old template would read as written
    ...
    </persisted-output>

### Call 10

Command:
    grep -n "def evidence_problems\|def read_evidence_record\|def _home_cd\|def cited_commands\|def _home_run\|def _home_walk" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    442:def read_evidence_record(text: str) -> list[dict]:
    695:def _home_cd(key: str, own: set[str]) -> str | None:
    761:def _home_walk(calls: list[dict], own: str) -> tuple[list[dict], list[dict]]:
    799:def _home_run(
    861:def cited_commands(text: str) -> list[str] | None:
    1352:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:

### Call 11

Command:
    S=<tmp>/tmp.U7N2TWayK9; grep -n "^## Run\|^### Call\|^Exit\|^    cd <tmp>\|cwd was reset\|pytest" $S/rec.md | cut -c1-300; git show '8dade6a3^:.sdlc/work/540-fenced-prompts-arent-a-scaffold/reviews/round-1/behaviour.md' | grep -n '^\$ ' | cut -c1-300; sed -n 440,480p plugins/factory/scripts/evidence.py
Exit: 0
Output:
                field = None
            elif field and (line.startswith(EVIDENCE_INDENT) or not line):
                call[field].append(line[len(EVIDENCE_INDENT) :])
            else:
                field = None
        for call in calls:
            for key in ("command", "output"):
                call[key] = "\n".join(call[key]).strip("\n")
        return calls


    # A run's header line naming the reply it wrote over by its citations' digest (337 R6): written
    # only by a mending task over a reply that had `## Evidence`. `read_evidence_record()` skips it, as
    # every line before a run's first call.
    REPLACED = "Replaced: "
    RUN_FIELD_RE = re.compile(r"^(Session|Task|Replaced): (.*)$")


    def record_runs(text: str) -> list[dict]:
        """Each `## Run` of an evidence record, oldest first, as `{"run", "session", "task",

### Call 12

Command:
    S=<tmp>/tmp.U7N2TWayK9; git show '8dade6a3^:.sdlc/work/540-fenced-prompts-arent-a-scaffold/reviews/round-1/behaviour.md' > $S/reply.md; cat > $S/replay.py <<'EOF'
    import re, sys, pathlib, tempfile
    sys.path.insert(0, sys.argv[1])
    import test_evidence_record as t

    S = pathlib.Path(__file__).parent
    old = "540-fenced-prompts-arent-a-scaffold"
    record = (S / "rec.md").read_text().replace(old, t.NAME)
    reply = (S / "reply.md").read_text().replace(old, t.NAME)
    evidence = reply[reply.index("## Evidence"):]
    ev = t.factory.evidence
    new = ev._scratch
    for label, fn in (("without 544", lambda a: False), ("with 544", new)):
        ev._scratch = fn
        tmp = pathlib.Path(tempfile.mkdtemp(dir=S))
        t._tree_runs(tmp, "true", [t._call("true", 0)])
        folder = tmp / "repo/.claude/worktrees" / t.NAME / ".sdlc/work" / t.NAME
        path = folder / "build/round-1.md"
        path.write_text("Done.\n\n" + evidence)
        ev.evidence_record(folder, path).write_text(record)
        found = ev.evidence_problems(folder.parents[2], folder, path, "behaviour")
        print(label, "->", len(found), "problem(s)")
        for f in found:
            print("  ", f[:120], "...", f[-200:])
    EOF
    uv run --group dev python $S/replay.py "$PWD/tests"
Exit: 0
Output:
    without 544 -> 1 problem(s)
       build/round-1.md: its evidence record, build/round-1.evidence.md, isn't one the script wrote: no command it cites can be ... build/round-1.md: its evidence record, build/round-1.evidence.md, isn't one the script wrote: no command it cite
    with 544 -> 1 problem(s)
       build/round-1.md: its evidence record, build/round-1.evidence.md, isn't one the script wrote: no command it cites can be ... build/round-1.md: its evidence record, build/round-1.evidence.md, isn't one the script wrote: no command it cite

### Call 13

Command:
    grep -n "isn't one the script wrote" -B14 plugins/factory/scripts/evidence.py
Exit: 0
Output:
    1422-    in words saying a file read with the Read tool is no command (278). With no record it can
    1423-    trust, or with its latest run's write failed (`unrecorded()`), the reply is one problem naming
    1424-    the record, its own lines never read (280). Each problem starts with the reply's path."""
    1425-    where = reply.relative_to(folder).as_posix()
    1426-    text = reply.read_text(encoding="utf-8")
    1427-    record = evidence_record(folder, reply)
    1428-    unchecked = "no command it cites can be checked"
    1429-    if (why := unrecorded(root, folder, reply)) is not None:
    1430-        return [_problem(f"{where}: its session's {EVIDENCE_NO_RECORD} wasn't written ({why}): "
    1431-                         f"{unchecked}")]  # fmt: skip
    1432-    named = f", {record.relative_to(folder).as_posix()}" if record else ""
    1433-    if record is None or not record.is_file():
    1434-        return [_problem(f"{where}: it has no {EVIDENCE_NO_RECORD}{named}: {unchecked}")]
    1435-    if not factory.vouched(root, folder, record):
    1436:        return [_problem(f"{where}: its {EVIDENCE_NO_RECORD}{named}, isn't one the script wrote: "

### Call 14

Command:
    S=<tmp>/tmp.U7N2TWayK9; cat > $S/replay2.py <<'EOF'
    import pathlib, runpy, sys
    S = pathlib.Path(__file__).parent
    src = (S / "replay.py").read_text()
    src = src.replace("new = ev._scratch\n", "new = ev._scratch\nt.factory.vouched = lambda *a: True\n")
    src = src.replace("f[:120], \"...\", f[-200:]", "f[-600:]")
    (S / "replay3.py").write_text(src)
    runpy.run_path(str(S / "replay3.py"), run_name="__main__")
    EOF
    uv run --group dev python $S/replay2.py "$PWD/tests"
Exit: 0
Output:
    without 544 -> 1 problem(s)
       -to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py vet --strict`, `cd <tmp>/tmp.oeIegz9wyM/host && printf '# Findings\n\nBehaviour check: skipped, scratch repo\nDocs review: skipped, scratch repo\n' > .sdlc/work/001-reopen-dr
    with 544 -> 0 problem(s)

### Call 15

Command:
    S=<tmp>/tmp.U7N2TWayK9; cat > $S/without.py <<'EOF'
    import pathlib, sys, tempfile
    sys.path.insert(0, sys.argv[1])
    import test_evidence_record as t

    t.factory.evidence._scratch = lambda a: False
    tmp = pathlib.Path(tempfile.mkdtemp(dir=pathlib.Path(__file__).parent))
    try:
        t.test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing(tmp)
    except AssertionError as e:
        print("fails without the change:", str(e)[:300])
    else:
        print("passes without the change")
    EOF
    uv run --group dev python $S/without.py "$PWD/tests"
Exit: 0
Output:
    fails without the change: <tmp>/tmp.a1/host

### Call 16

Command:
    uv run --group dev python <tmp>/tmp.U7N2TWayK9/replay2.py "$PWD/tests"
Exit: 0
Output:
    without 544 -> 1 problem(s)
       -to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py vet --strict`, `cd <tmp>/tmp.oeIegz9wyM/host && printf '# Findings\n\nBehaviour check: skipped, scratch repo\nDocs review: skipped, scratch repo\n' > .sdlc/work/001-reopen-dr
    with 544 -> 0 problem(s)

### Call 17

Command:
    uv run --group dev python <tmp>/tmp.U7N2TWayK9/without.py "$PWD/tests"
Exit: 0
Output:
    fails without the change: <tmp>/tmp.a1/host

