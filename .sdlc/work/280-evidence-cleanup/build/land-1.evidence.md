# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 90701aee-a07e-45b9-9633-4c9d4936f44d
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' AGENTS.md plugins/factory/scripts/factory.py; git show 401bc263a611a3989b4b313525cb2f5aecae872c --stat | head -30
Exit: 0
Output:
        - `EXIT_RE` now serves only `session_calls()`'s echoed exit and `sdlc.py`'s behaviour-finding → 2026-12-05-6

        Refs #280
        Sdlc-Landed: by=person

     .../build/round-1.behaviour.evidence.md            |  125 +
     .../280-evidence-cleanup/build/round-1.evidence.md | 2811 ++++++++++++++++++++
     .../work/280-evidence-cleanup/build/round-1.files  |   14 +
     .../280-evidence-cleanup/build/round-1.gate.md     |   94 +
     .sdlc/work/280-evidence-cleanup/build/round-1.md   |   34 +
     .../build/round-2.behaviour.evidence.md            |   62 +
     .../280-evidence-cleanup/build/round-2.evidence.md |  230 ++
     .../work/280-evidence-cleanup/build/round-2.files  |   14 +
     .../280-evidence-cleanup/build/round-2.gate.md     |   94 +
     .sdlc/work/280-evidence-cleanup/build/round-2.md   |   22 +
     .sdlc/work/280-evidence-cleanup/decision.md        |   23 +
     .sdlc/work/280-evidence-cleanup/entries.md         |   13 +
     .sdlc/work/280-evidence-cleanup/findings.md        |   89 +
     .sdlc/work/280-evidence-cleanup/intent.md          |   64 +
     .sdlc/work/280-evidence-cleanup/notes.md           |    8 +

### Call 2

Command:
    sed -n 2455,2495p plugins/factory/scripts/factory.py; git show 401bc263 -- plugins/factory/scripts/factory.py | head -150
Exit: 0
Output:
    -            scripts.append(arg)
    -            take = False
    -        elif arg in ("-e", "--expression"):
    -            take = True
    -        elif arg.startswith("--expression="):
    -            scripts.append(arg.split("=", 1)[1])
    -        elif arg in ("-n", "-E", "-r", "--quiet", "--silent"):
    -            continue
    -        elif arg.startswith("-") and arg != "-":
    -            return False
    -        else:
    -            files.append(arg)
    -    if not scripts and files:
    -        scripts.append(files.pop(0))
    -    if take or not scripts:
    -        return False
    -    return all(SED_PRINT_RE.match(part) for s in scripts for part in s.split(";"))
    -
    -
    -def _git_reads(args: list[str]) -> bool:

### Call 3

Command:
    git show 401bc263 -- AGENTS.md; git log --oneline -8
Exit: 0
Output:
    +ESCALATED:` line in one pair of backticks is read unwrapped, `unwrapped()`, copied in
    +`factory_records.py` and pinned), or a `verified.md` the script can't read, is the one stop a run
    +mends, once a round for each role, a landing round counting as its own (`agent --task mend` or
    +`--task land-mend`, recorded in `runs/mended`). No agent but the builder runs `checks.md`
    +(`test_no_agent_but_the_builder_runs_checks`). Only the current `decision.md` is ever a run's
    +decision: an ESCALATE sent back for another build (`restart_state()`, `cmd_restart()`) is kept as
    +`decision-<n>.md`, never written over, and its new run counts its rounds from the round its
    +`build/round-<R>.restart.md` names. The eval and the review write only under `.sdlc/reports/`, and
    +never the register.

     ## Invariants the tests enforce

    824e151 A train's resolver leaves no stray files, and a fixed refusal lets the train go on
    5ebc5da The behaviour check cites only commands it ran in a shell, never a file it read
    7a33336 A landing and the change's own ship agree on ship's arguments
    5e3349c A stop whose one mend is spent offers a way on that moves the run
    71fc8c2 Close 277-landing-rerun-keeps-changed-since
    ab865e7 A landing rerun after a failed commit keeps "Changed since its last review"
    98a9a27 Close 272-handback-step-verdicts-names
    9543eef The build's hand-back is a step verdicts names

### Call 4

Command:
    python3 - <<'E'
    import re
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    a=s.index('<<<<<<< HEAD\n    negated');b=s.index('>>>>>>> d31e854',a);b=s.index('\n',b)+1
    new='''    negated (`_expected_run()`, 255). A file read never run (`_reads_a_file()`) is refused
        in words saying a file read with the Read tool is no command (278). With no record it can
        trust, or with its latest run's write failed (`unrecorded()`), the reply is one problem naming
        the record, its own lines never read (280). Each problem starts with the reply's path."""
    '''
    open(p,'w').write(s[:a]+new+s[b:])
    p='AGENTS.md'
    s=open(p).read()
    a=s.index('<<<<<<< HEAD');b=s.index('>>>>>>> d31e854',a);b=s.index('\n',b)+1
    new='''never the reply's own `exit:` lines; with no record it can trust, or one whose latest run couldn't
    be written (`runs/unrecorded`, `unrecorded()`), its evidence fails; a reply whose evidence fails,
    holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
    `decision_preamble()`), a READY decision that leaves an open default it may not carry to the landing
    (`uncarried()`), an ESCALATE with no reason the script reads (`NO_REASON`, `unreasoned()`; a `-
    ESCALATED:` line in one pair of backticks is read unwrapped, `unwrapped()`, copied in
    `factory_records.py` and pinned), or a `verified.md` the script can't read, is the one stop a run
    mends, once a round for each role, a landing round counting as its own (`agent --task mend` or
    `--task land-mend`, recorded in `runs/mended`); a reply still unread after its mend is a `reask`
    stop, one fresh session of that role a round, the landing's counted apart, run only behind the
    person's yes (`--task reask` or `--task land-reask`, recorded there too, `reasked()`), and after it
    `hand`, shipped by hand. No agent but the builder runs `checks.md`
    (`test_no_agent_but_the_builder_runs_checks`). Only the current `decision.md` is ever a run's
    decision: an ESCALATE sent back for another build (`restart_state()`, `cmd_restart()`) is kept as
    `decision-<n>.md`, never written over, and its new run counts its rounds from the round its
    `build/round-<R>.restart.md` names. The eval and the review write only under `.sdlc/reports/`, and
    never the register.
    '''
    open(p,'w').write(s[:a]+new+s[b:])
    E
    grep -n '^<<<<<<<\|^>>>>>>>' AGENTS.md plugins/factory/scripts/factory.py; grep -n "read_evidence(\|is_read(\|_reads_a_file" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    2445:def _reads_a_file(command: str) -> bool:
    2471:    negated (`_expected_run()`, 255). A file read never run (`_reads_a_file()`) is refused
    2524:            read = f"; {READ_NOT_RUN}" if _reads_a_file(command) else ""

### Call 5

Command:
    sed -n 2435,2460p plugins/factory/scripts/factory.py; grep -n "READS\b\|SEPARATORS\|REDIRECTS\|GIT_READS" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
        "if you read it with Read, it is no command: cite what you ran, or name the file in prose"
    )


    def _reads_a_file(command: str) -> bool:
        """Whether `command` is one `cat`, `head`, `tail` or `sed -n` of a file, alone: the shape a
        file read with the Read tool takes when it is cited as if it ran (278)."""
        if len(command_parts(command)) != 1:
            return False
        try:
            words = shlex.split(command)
        except ValueError:
            return False
        if not words or (words[0] not in FILE_READERS and words[:2] != ["sed", "-n"]):
            return False
        operands = [w for w in words[1:] if not w.startswith("-") and not w.isdigit()]
        return len(operands) > (words[0] == "sed")


    def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:

### Call 6

Command:
    grep -n "def command_parts\|def unrecorded" plugins/factory/scripts/factory.py; uv run --group dev pytest -q -n auto tests -k "evidence or modules or mend or reask" 2>&1 | tail -8
Exit: 0
Output:
    2118:def unrecorded(folder: Path, reply: Path) -> str | None:
    2268:def command_parts(command: str) -> list[tuple[str, str]]:
    E
    E         At index 0 diff: 'pass' != 'stop'
    E         Use -v to get more diff

    tests/test_land.py:2993: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_landing_round_reasks_once_then_stops - Asse...
    1 failed, 200 passed in 30.57s

### Call 7

Command:
    sed -n 2940,3000p tests/test_land.py
Exit: 0
Output:
        sessions = folder / "runs" / "reviewer-behaviour.sessions"
        before = sessions.read_text(encoding="utf-8") if sessions.is_file() else None
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
        assert (code, out["to"]) == (0, f".sdlc/work/{tree.name}/reviews/land-1/behaviour.md"), out
        [argv] = calls
        assert "--session-id" in argv and "--resume" not in argv
        assert "Review landing round 1" in argv[argv.index("-p") + 1]
        step = factory.read_land_step((folder / factory.LAND_STEP).read_text(encoding="utf-8"))
        assert step["step"] == "mend", step
        assert mended.read_text(encoding="utf-8").splitlines()[-1] == "behaviour land-1 reask"
        assert (sessions.read_text(encoding="utf-8") if sessions.is_file() else None) == before
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert (out["next"], out["mend"], out["reask"]) == ("stop", [], []), out
        assert "/sdlc:ship 001" in out["problems"][-1], out["problems"]
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
        assert code == 1 and "not a reask for behaviour" in out["refusals"][0] and len(calls) == 1


    def test_the_landing_loop_names_its_mend() -> None:
        """109 R14, 147: the landing's loop runs `land-mend` for each role `land-verdicts` names."""

### Call 8

Command:
    grep -n "^NO_EXIT" -A8 tests/test_land.py | head -20; git diff 401bc263~1 401bc263 --stat -- tests | tail -15
Exit: 0
Output:
    2758:NO_EXIT = "VERDICT: PASS\n\nIt reopens.\n\n## Evidence\n\n$ uv run pytest -q\n3 passed\n"
    2759-PASSED = "VERDICT: PASS\n\nIt reopens.\n\n## Evidence\n\n$ head -5 intent.md\n---\nexit: 0\n"
    2760-
    2761-
    2762-def _landing(tmp_path: Path, capsys, config: str | None = None) -> tuple[Path, Path]:
    2763-    """A ready change whose landing stacked it onto a base branch that moved, through a train of
    2764-    one: round `land-1` open, its behaviour check to run (and the gate first, when `config` names
    2765-    one)."""
    2766-    root = _repo(tmp_path)
     tests/factory_helpers.py        |  38 ++++++-
     tests/test_evidence_headings.py |  86 ----------------
     tests/test_evidence_record.py   | 119 +++++++++++++++-------
     tests/test_factory_depth.py     | 213 ++--------------------------------------
     tests/test_factory_gate.py      |   1 -
     tests/test_factory_loop.py      |  11 ++-
     tests/test_land.py              |  98 +++++++-----------
     tests/test_records_ledger.py    |   5 +-
     tests/test_train.py             |   9 +-
     tests/train_driver.py           |   4 +
     10 files changed, 185 insertions(+), 399 deletions(-)

### Call 9

Command:
    git show 401bc263 -- tests/test_land.py | grep -n "NO_EXIT" ; git show 401bc263 -- tests/factory_helpers.py | head -80
Exit: 0
Output:
    +    if record is None:
    +        return
    +    root = folder.parents[2]
    +    if record.is_file():
    +        record.unlink()
    +    text = reply.read_text(encoding="utf-8") if text is None else text
    +    factory.write_evidence_record(root, folder, reply, "s-test", "build", said_calls(text))


     def _verified(root: Path, n: int, kept: list[str] = (), dropped: list[str] = ()) -> None:
    @@ -387,7 +422,8 @@ def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:
             for p in paths:
                 (root / p).parent.mkdir(parents=True, exist_ok=True)
                 (root / p).write_text("answered\n", encoding="utf-8")
    -        return 0, ["Answered it.\n" + EVIDENCE], None, None
    +        reply = "Answered it.\n" + EVIDENCE
    +        return 0, [reply], None, None, said_calls(reply)

         monkeypatch.setattr(factory, "_claude", session)
         code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")

