# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a777c86a-4c28-46c5-851c-29f47f6415b9
Task: rework

### Call 1

Command:
    grep -n "accepts\|LAND_ACCEPT" scripts/factory_records.py | head; grep -n "accept_stops\|accepts" scripts/retro.py tests/*.py | head; sed -n 1570,1582p docs/REFERENCE.md; sed -n 778,786p docs/REFERENCE.md; sed -n 928,938p docs/REFERENCE.md
Exit: 0
Output:
    `share`, full over both; a run never lightens, so its last reading is its deepest, and a run from
    `.sdlc/work/`, to Ready once ship's review has written its `findings.md` or its gate run by hand is
    green on the build as it stands (below), never while that record is current and red, with a
    `gate green` or `gate red` badge while it is current, and beside it what the gate ran and how it
    ended, from the record: its command, the last line of its output holding a test runner's count (on
    red with none, its last line), and its exit, as `./check.sh: 3309 passed, exit 0`. A card with
    acceptance checks says how many (`acceptance: 2`), and once a factory landing has run them, how its
    last run went (`acceptance: 2, passed`).
    A change `/sdlc:ship` is working on sits under Landing, its card saying `shipping: <step>`
    (`rebase`, `gate` or `review`), and moves to Needs you only while ship's question is open

    A change may keep its **acceptance checks** in `.sdlc/work/NNN-slug/checks.md`: proof that only a
    deliberate revert could break, which the suite shouldn't carry forever. Each `## ` section is one
    check holding one `sh` block, which passes when it exits 0 within 300 seconds and leaves the
    working tree as it found it. `sdlc.py checks NNN` lists them and runs nothing; `sdlc.py accept NNN`
    runs each from the change's checkout root. `/sdlc:ship` lists them after the gate, shows each
    command, then runs `accept`, which no skill and no setup allow rule ever pre-approves: an agent may
    have written them, so a person sees them and answers the prompt. A failing check stops ship like a
    failing gate. The file reaches history and the change's issue with the folder; a check that can't
    run (looking at a rendered page) is written in `notes.md` instead.

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py")
    t = f.read_text()
    reps = [
    ('''READY_WAITS = Path("runs") / "ready-waits.jsonl"
    TRAIN_LOG = "sdlc-factory-trains.jsonl"''',
    '''READY_WAITS = Path("runs") / "ready-waits.jsonl"
    TRAIN_LOG = "sdlc-factory-trains.jsonl"
    # The line a `precheck` attempt carries in `build/land-accept.md` under its `Build:`, so the
    # retrospective's count of the landing's accept stops leaves it out: it stopped nobody.
    PRECHECK_BY = "By: precheck"'''),
    ('''def _accept_attempt(root: Path, folder: Path, build: str) -> tuple[dict, str | None]:''',
    '''def _accept_attempt(
        root: Path, folder: Path, build: str, by: str | None = None
    ) -> tuple[dict, str | None]:'''),
    ('''    attempt, why = _write_accept(root, folder, verdict, f"Verdict: {verdict}", build, lines)''',
    '''    attempt, why = _write_accept(root, folder, verdict, f"Verdict: {verdict}", build, lines, by)'''),
    ('''def _write_accept(
        root: Path, folder: Path, head: str, mark: str, build: str, lines: list[str]
    ) -> tuple[int, str | None]:''',
    '''def _write_accept(
        root: Path,
        folder: Path,
        head: str,
        mark: str,
        build: str,
        lines: list[str],
        by: str | None = None,
    ) -> tuple[int, str | None]:'''),
    ('''    takes for a verdict), its `Build:` and `lines`. The attempt's number, or why nothing was
        written."""''',
    '''    takes for a verdict), its `Build:`, `by` (`PRECHECK_BY` for `precheck`'s) when given, and
        `lines`. The attempt's number, or why nothing was written."""'''),
    ('''    section = f"## Attempt {attempt}\\n\\n{mark}\\nBuild: {build}\\n\\n" + (''',
    '''    by_line = f"{by}\\n" if by else ""
        section = f"## Attempt {attempt}\\n\\n{mark}\\nBuild: {build}\\n{by_line}\\n" + ('''),
    ]
    for a, b in reps:
        assert a in t, a[:60]
        t = t.replace(a, b, 1)
    f.write_text(t)

    l = Path("plugins/factory/scripts/landing.py")
    t = l.read_text()
    reps = [
    ('''        attempt, why = factory._write_accept(root, folder, "HELD", f"Held: {held}", build,
                                         [f"- held: {held}\\n"])  # fmt: skip''',
    '''        attempt, why = factory._write_accept(root, folder, "HELD", f"Held: {held}", build,
                                                 [f"- held: {held}\\n"], factory.PRECHECK_BY)  # fmt: skip'''),
    ('''    found, why = factory._accept_attempt(root, folder, build)
        if why:
            return factory.emit({**out, "refusals": [why]}, 1)
        row = {"cause": "checks"''',
    '''    found, why = factory._accept_attempt(root, folder, build, factory.PRECHECK_BY)
        if why:
            return factory.emit({**out, "refusals": [why]}, 1)
        row = {"cause": "checks"'''),
    ]
    for a, b in reps:
        assert a in t, a[:60]
        t = t.replace(a, b, 1)
    l.write_text(t)

    r = Path("scripts/factory_records.py")
    t = r.read_text()
    reps = [
    ('''READY_WAITS = Path("runs") / "ready-waits.jsonl"
    TRAIN_LOG = "sdlc-factory-trains.jsonl"''',
    '''READY_WAITS = Path("runs") / "ready-waits.jsonl"
    TRAIN_LOG = "sdlc-factory-trains.jsonl"
    # A `precheck` attempt's line in `LAND_ACCEPT`: run during the build, a stop for nobody.
    PRECHECK_BY = "By: precheck"'''),
    ('''        "accepts": len(read_gate_attempts(show(LAND_ACCEPT.as_posix()) or "")),''',
    '''        "accepts": landing_accepts(show(LAND_ACCEPT.as_posix()) or ""),'''),
    ('''    `GATE:` line of `LAND_TRAIN` as `(prefix, verdict, commit, file)`; `accepts`, the attempts in
        `LAND_ACCEPT`;''',
    '''    `GATE:` line of `LAND_TRAIN` as `(prefix, verdict, commit, file)`; `accepts`, the landing's
        attempts in `LAND_ACCEPT` (`landing_accepts()`, never `precheck`'s);'''),
    ('''def ready_waits(text: str)''',
    '''def landing_accepts(text: str) -> int:
        """How many attempts in `LAND_ACCEPT`'s `text` the landing ran, each a stop for the person:
        every `## Attempt` section but those carrying `PRECHECK_BY` (308), which the build's `precheck`
        ran, or held, with no one asked. The output under an attempt is indented, so a line of it never
        reads as the marker."""
        sections = re.split(r"(?m)^## Attempt ", text)[1:]
        return sum(1 for s in sections if PRECHECK_BY not in s.splitlines())


    def ready_waits(text: str)'''),
    ]
    for a, b in reps:
        assert a in t, a[:60]
        t = t.replace(a, b, 1)
    r.write_text(t)

    m = Path("tests/test_modules.py")
    t = m.read_text()
    a = '''    "READY_WAITS", "TRAIN_LOG", "ready_waits", "train_spans",'''
    t = t.replace(a, '''    "READY_WAITS", "TRAIN_LOG", "ready_waits", "train_spans", "PRECHECK_BY", "landing_accepts",''', 1)
    a = '''    for name in ("TRAIN_LOG", "READY_WAITS"):'''
    t = t.replace(a, '''    for name in ("TRAIN_LOG", "READY_WAITS", "PRECHECK_BY"):''', 1)
    m.write_text(t)
    EOF
    uv run --group dev ruff format plugins scripts tests >/dev/null 2>&1; uv run --group dev ruff check plugins scripts tests 2>&1 | tail -3
Exit: 0
Output:
         |

    Found 2 errors.
    [This command modified 4 files you've previously read: tests/test_modules.py, scripts/factory_records.py, plugins/factory/scripts/landing.py, plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 3

Command:
    uv run --group dev ruff check plugins scripts tests 2>&1 | grep -A3 "^E\|-->"
Exit: 0
Output:
    E501 Line too long (101 > 100)
        --> plugins/factory/scripts/landing.py:1356:101
         |
    1354 |         held = factory._placeholders(" ".join(held.split()), root)
    1355 |         attempt, why = factory._write_accept(root, folder, "HELD", f"Held: {held}", build,
    --
    E501 Line too long (143 > 100)
        --> scripts/factory_records.py:1078:101
         |
    1076 | …ONS`' rows by cause; `train_gates`, each
    1077 | …ommit, file)`; `accepts`, the landing's

### Call 4

Command:
    sed -n 1074,1082p scripts/factory_records.py; sed -n 1353,1358p plugins/factory/scripts/landing.py
Exit: 0
Output:
        landing's, never the hand gate's) as its `kind`, `seconds`, `waited` and `verdict`; `builds`,
        each round gate file with attempts, whether any failed; `landed`, whether `LAND_STEP` exists,
        and `moves`, its last `MOVES:`; `ejections`, `EJECTIONS`' rows by cause; `train_gates`, each
        `GATE:` line of `LAND_TRAIN` as `(prefix, verdict, commit, file)`; `accepts`, the landing's
        attempts in `LAND_ACCEPT` (`landing_accepts()`, never `precheck`'s); `resolves`, the `resolve` rows of `LAND_TIMES`; `conflicts`, the files
        `CONFLICTS` names; and `depth`, `STEP`'s `DEPTH:`. A figure no record holds is None or empty,
        never a zero made up. None for a change built by hand (no `decision.md`). Never raises."""
        if show(DECISION_FILE) is None:
            return None
        if held:
            held = factory._placeholders(" ".join(held.split()), root)
            attempt, why = factory._write_accept(root, folder, "HELD", f"Held: {held}", build,
                                                 [f"- held: {held}\n"], factory.PRECHECK_BY)  # fmt: skip
            if why:
                return factory.emit({**out, "refusals": [why]}, 1)

### Call 5

Command:
    python3 - <<'EOF'
    from pathlib import Path
    r = Path("scripts/factory_records.py")
    t = r.read_text()
    t = t.replace('''    attempts in `LAND_ACCEPT` (`landing_accepts()`, never `precheck`'s); `resolves`, the `resolve` rows of `LAND_TIMES`; `conflicts`, the files
        `CONFLICTS` names;''', '''    attempts in `LAND_ACCEPT` (`landing_accepts()`, never `precheck`'s); `resolves`, the
        `resolve` rows of `LAND_TIMES`; `conflicts`, the files `CONFLICTS` names;''', 1)
    r.write_text(t)
    l = Path("plugins/factory/scripts/landing.py")
    t = l.read_text()
    t = t.replace('''        attempt, why = factory._write_accept(root, folder, "HELD", f"Held: {held}", build,
                                                 [f"- held: {held}\\n"], factory.PRECHECK_BY)  # fmt: skip''',
    '''        lines = [f"- held: {held}\\n"]
            attempt, why = factory._write_accept(
                root, folder, "HELD", f"Held: {held}", build, lines, factory.PRECHECK_BY
            )''', 1)
    l.write_text(t)
    EOF
    uv run --group dev ruff check plugins scripts tests 2>&1 | tail -1
Exit: 0
Output:
    Found 1 error.

### Call 6

Command:
    uv run --group dev ruff check plugins scripts tests 2>&1 | grep -A6 "^E"; uv run --group dev ruff format plugins scripts tests >/dev/null 2>&1
Exit: 0
Output:
    E501 Line too long (152 > 100)
        --> scripts/factory_records.py:1079:101
         |
    1077 | …, file)`; `accepts`, the landing's
    1078 | …echeck`'s); `resolves`, the
    1079 | …ONFLICTS` names; and `depth`, `STEP`'s `DEPTH:`. A figure no record holds is None or empty,
         |                                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

### Call 7

Command:
    python3 - <<'EOF'
    from pathlib import Path
    r = Path("scripts/factory_records.py")
    t = r.read_text()
    a = '''    `resolve` rows of `LAND_TIMES`; `conflicts`, the files `CONFLICTS` names; and `depth`, `STEP`'s `DEPTH:`. A figure no record holds is None or empty,
        never a zero made up.'''
    assert a in t
    t = t.replace(a, '''    `resolve` rows of `LAND_TIMES`; `conflicts`, the files `CONFLICTS` names; and `depth`,
        `STEP`'s `DEPTH:`. A figure no record holds is None or empty, never a zero made up.''', 1)
    r.write_text(t)
    EOF
    uv run --group dev ruff check plugins scripts tests 2>&1 | tail -1
Exit: 0
Output:
    Found 1 error.

### Call 8

Command:
    sed -n 1070,1084p scripts/factory_records.py
Exit: 0
Output:
    def pipeline_counts(show, listing) -> dict | None:
        """The pipeline's raw figures from what a run left in the change's commit, for the
        retrospective's `pipeline` (175): `gates`, each gate attempt (`gate_kind()`: a round's or a
        landing's, never the hand gate's) as its `kind`, `seconds`, `waited` and `verdict`; `builds`,
        each round gate file with attempts, whether any failed; `landed`, whether `LAND_STEP` exists,
        and `moves`, its last `MOVES:`; `ejections`, `EJECTIONS`' rows by cause; `train_gates`, each
        `GATE:` line of `LAND_TRAIN` as `(prefix, verdict, commit, file)`; `accepts`, the landing's
        attempts in `LAND_ACCEPT` (`landing_accepts()`, never `precheck`'s); `resolves`, the
        `resolve` rows of `LAND_TIMES`; `conflicts`, the files `CONFLICTS` names; and `depth`,
        `STEP`'s `DEPTH:`. A figure no record holds is None or empty, never a zero made up. None for a change built by hand (no `decision.md`). Never raises."""
        if show(DECISION_FILE) is None:
            return None
        gates, builds = [], []
        for path in sorted((listing("build") or "").splitlines()):

### Call 9

Command:
    python3 - <<'EOF'
    from pathlib import Path
    r = Path("scripts/factory_records.py")
    t = r.read_text()
    a = '''    `STEP`'s `DEPTH:`. A figure no record holds is None or empty, never a zero made up. None for a change built by hand (no `decision.md`). Never raises."""'''
    assert a in t
    t = t.replace(a, '''    `STEP`'s `DEPTH:`. A figure no record holds is None or empty, never a zero made up. None for
        a change built by hand (no `decision.md`). Never raises."""''', 1)
    r.write_text(t)
    EOF
    uv run --group dev ruff check plugins scripts tests 2>&1 | tail -1
Exit: 0
Output:
    All checks passed!

### Call 10

Command:
    grep -n "pipeline_counts\|\"accepts\"\|accept_stops" tests/*.py | head
Exit: 0
Output:
    tests/test_modules.py:764:    "read_gate_attempts", "resolved_files", "pipeline_counts", "specifying",
    tests/test_retro.py:4440:    assert landing["accept_stops"] == {"total": 2, "changes": 1, "per_change": 1.0}
    tests/test_retro.py:4679:def test_bisections_and_accept_stops_carry_per_change_null_over_none(tmp_path: Path) -> None:
    tests/test_retro.py:4685:    assert landing["accept_stops"] == {"total": 0, "changes": 0, "per_change": None}

### Call 11

Command:
    sed -n 4370,4445p tests/test_retro.py
Exit: 0
Output:
            "build/land-2.gate.md": _gate_file(("PASS", 1, 0)),
            "runs/ejections.jsonl": ejected,
        })  # fmt: skip
        _factory(root, "003-shipped-by-hand", {"decision.md": READY})
        _close(root, "004-by-hand")
        landing = _pipeline(root)["landing"]
        assert landing["n"] == 2
        assert landing["coverage"] == {"measured": 2, "of": 4, "greyed": False}
        assert landing["missing_because"] == {"built by hand": 1, "no landing record": 1}
        assert landing["gates"] == {"total": 3, "per_change": 1.5}
        assert landing["ejections"]["gate"] == 1 and landing["ejections"]["review"] == 0
        assert (landing["ejections"]["total"], landing["ejections"]["changes"]) == (1, 1)
        assert landing["bisections"] == {"total": 1, "per_change": 0.5}
        assert landing["base_moves"] == {"total": 4, "per_change": 2.0, "changes": 2}
        assert landing["accept_stops"] == {"total": 2, "changes": 1, "per_change": 1.0}
        assert landing["conflicts"] == {"landing": 1, "ship": 2}
        assert sdlc.CONFLICTS == sdlc.factory_records.CONFLICTS, "one name for the record"


    def test_pipeline_depth_share(tmp_path: Path) -> None:

### Call 12

Command:
    uv run --group dev pytest -q tests/test_land.py -k "no_accept_stop or precheck" -n 4 2>&1 | tail -2
Exit: 0
Output:
    .........                                                                [100%]
    9 passed in 14.44s

### Call 13

Command:
    cp scripts/factory_records.py /tmp/fr308.bak && python3 - <<'EOF'
    from pathlib import Path
    r = Path("scripts/factory_records.py")
    t = r.read_text()
    t = t.replace("return sum(1 for s in sections if PRECHECK_BY not in s.splitlines())", "return len(sections)", 1)
    r.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "no_accept_stop" -n 2 2>&1 | tail -1; cp /tmp/fr308.bak scripts/factory_records.py && git diff --stat scripts/factory_records.py
Exit: 0
Output:
    2 failed in 3.30s
     scripts/factory_records.py | 59 ++++++++++++++++++++++++++++++++++++++++++----
     1 file changed, 54 insertions(+), 5 deletions(-)

### Call 14

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "writes_the_split" 2>&1 | tail -1
Exit: 0
Output:
    1 failed, 215 deselected in 0.32s

### Call 15

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "writes_the_split or ready_split" 2>&1 | tail -1
Exit: 0
Output:
    2 passed, 214 deselected in 0.08s

### Call 16

Command:
    grep -n "^LAND_SKILL\|LAND_SKILL =" tests/test_land.py | head -3; python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    old = '''    record = folder / "build" / "land-accept.md"
        _staged(folder, "test")
        code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
        assert code == 1 and "stage: build" in out["refusals"][0], out
        _staged(folder, "build")
        (folder / "decision.md").rename(folder / "held-decision.md")
        code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
        assert code == 1 and "decision" in out["refusals"][0], out
        (folder / "held-decision.md").rename(folder / "decision.md")
        (folder / "checks.md").unlink()
        code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
        assert code == 1 and "checks.md" in out["refusals"][0], out
        (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
        record.parent.mkdir(exist_ok=True)
        record.write_text("ACCEPT: PASS\\n\\n## Attempt 1\\n\\nVerdict: PASS\\nBuild: abc\\n", "utf-8")
        code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
        assert code == 1 and "isn't a record the script wrote" in out["refusals"][0], out
        record.unlink()
        assert not record.exists() and not (folder / factory.READY_WAITS).exists()'''
    new = '''    record = folder / "build" / "land-accept.md"
        _staged(folder, "test")
        code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
        assert code == 1 and "stage: build" in out["refusals"][0], out
        assert not record.exists()
        _staged(folder, "build")
        (folder / "decision.md").rename(folder / "held-decision.md")
        code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
        assert code == 1 and "decision" in out["refusals"][0], out
        assert not record.exists()
        (folder / "held-decision.md").rename(folder / "decision.md")
        (folder / "checks.md").unlink()
        code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
        assert code == 1 and "checks.md" in out["refusals"][0], out
        assert not record.exists()
        (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
        record.parent.mkdir(exist_ok=True)
        forged = "ACCEPT: PASS\\n\\n## Attempt 1\\n\\nVerdict: PASS\\nBuild: abc\\n"
        record.write_text(forged, encoding="utf-8", newline="\\n")
        code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
        assert code == 1 and "isn't a record the script wrote" in out["refusals"][0], out
        assert record.read_text(encoding="utf-8") == forged, "never appended to"
        assert not (folder / factory.READY_WAITS).exists()'''
    assert old in t
    t = t.replace(old, new, 1)

    old = '''@needs_uv
    def test_precheck_refuses_outside_stage_build(tmp_path, capsys) -> None:'''
    new = '''@needs_uv
    def test_precheck_holds_every_check_not_just_the_first(tmp_path, capsys) -> None:
        """308 R7: every check is judged: a read-only one first and an off-list one second is held,
        naming the second, and neither runs."""
        root = _repo(tmp_path)
        marker = tmp_path / "ran"
        two = CHECKS + f"\\n## It writes\\n\\n```sh\\ntouch {marker}\\n```\\n"
        tree, folder = _at_build(root, "twochecks", two)
        code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
        assert code == 0 and out["verdict"] is None, out
        assert out["held"].startswith("It writes:") and "touch" in out["held"], out
        assert not marker.exists(), "nothing ran"
        assert not (folder / factory.READY_WAITS).exists()


    @needs_uv
    def test_precheck_holds_checks_it_cant_read(tmp_path, capsys) -> None:
        """308 R7: checks preflight can't read (a section with no command block) run nothing: a held
        attempt with the problem, exit 0, no wait row."""
        root = _repo(tmp_path)
        broken = CHECKS + "\\n## No command\\n\\nJust words.\\n"
        tree, folder = _at_build(root, "unread", broken)
        pre, _ = factory.landing._preflight(folder, tree)
        problems = (pre.get("checks") or {}).get("problems")
        assert problems, pre.get("checks")
        code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
        assert code == 0 and out["verdict"] is None and out["held"], out
        assert " ".join(problems[0].split())[:30] in out["held"], (problems, out["held"])
        [attempt] = factory.read_gate_file(folder / "build" / "land-accept.md")["attempts"]
        assert attempt["verdict"] is None
        assert not (folder / factory.READY_WAITS).exists()


    @needs_uv
    def test_precheck_refuses_outside_stage_build(tmp_path, capsys) -> None:'''
    assert old in t
    t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "precheck" -n 4 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    1156:LAND_SKILL = ROOT / "plugins" / "factory" / "skills" / "land" / "SKILL.md"
    11 passed in 10.29s

### Call 17

Command:
    cp plugins/factory/scripts/landing.py /tmp/l308.bak && sed -n '/def cmd_precheck/,/def _note_says/p' plugins/factory/scripts/landing.py | grep -n "held = unread\|for check in checks" && python3 - <<'EOF'
    from pathlib import Path
    l = Path("plugins/factory/scripts/landing.py")
    t = l.read_text()
    t = t.replace("    for check in checks if not held else []:", "    for check in checks[:1] if not held else []:", 1)
    l.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "every_check_not_just" 2>&1 | tail -1; cp /tmp/l308.bak plugins/factory/scripts/landing.py && python3 - <<'EOF'
    from pathlib import Path
    l = Path("plugins/factory/scripts/landing.py")
    t = l.read_text()
    t = t.replace("    held = unread\n", "    held = None\n", 1)
    l.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "cant_read" 2>&1 | tail -1; cp /tmp/l308.bak plugins/factory/scripts/landing.py; git diff --quiet /tmp/l308.bak plugins/factory/scripts/landing.py; cmp /tmp/l308.bak plugins/factory/scripts/landing.py && echo restored
Exit: 0
Output:
    29:    held = unread
    30:    for check in checks if not held else []:
    1 failed, 150 deselected in 2.04s
    1 failed, 1 passed, 149 deselected in 7.22s
    restored

### Call 18

Command:
    uv run --group dev pytest -q tests/test_land.py -k "runs_accept_only_for" 2>&1 | tail -1 && git stash list | head -0; git show HEAD:plugins/factory/skills/land/SKILL.md > /tmp/land-old.md && python3 -c "
    t=open('/tmp/land-old.md').read(); s=' '.join(t.split('## Step 3',1)[1].split('\n## ',1)[0].split()); print('for a change with \`checks\` not \`passed\`' in s.split('factory.py accept <NNN>',1)[0])"
Exit: 0
Output:
    1 passed, 151 deselected in 0.50s
    head: illegal line count -- 0
    False

### Call 19

Command:
    sed -n 140,144p plugins/factory/README.md; sed -n 170,175p plugins/factory/README.md
Exit: 0
Output:
      no new gate or review and nothing counted against `[land] moves`. A rerun resumes a train under
      way, and the board shows each change's place in it. After
      your yes the skill runs each change's acceptance checks and cases behind their own prompts, then
      starts `factory.py train --run` in the background and ends its turn: the loop takes every
      step itself and starts the landing's agents, ejects a change the gate found at fault as your
      recorded as `Sdlc-Landed: by=auto` on the change's commit and never as your review. Otherwise
      its one question shows what your yes approves, for each change: each acceptance check's name
      and command, run then through `factory.py accept` behind the harness's own prompt (a failure
      stops that change and those after it, and a rebased change runs its acceptance checks again, by the loop
      itself: unattended only for the commands your yes showed, or, for one changed since, when every
      added or edited command passes the read-only list and the approver judges it harmless, its

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    t = p.read_text()
    reps = [
    ("""  your yes the skill runs each change's acceptance checks and cases behind their own prompts, then""",
    """  your yes the skill runs the acceptance checks not already passed on the build as it stands (the
      build's `precheck`), and any cases still unnoted, behind their own prompts, then"""),
    ("""  and command, run then through `factory.py accept` behind the harness's own prompt (a failure""",
    """  and command, each one not already passed (shown as passed otherwise) run then through
      `factory.py accept` behind the harness's own prompt (a failure"""),
    ]
    for a, b in reps:
        assert a in t, a[:50]
        t = t.replace(a, b, 1)
    p.write_text(t)

    r = Path("docs/REFERENCE.md")
    t = r.read_text()
    reps = [
    ("""acceptance checks says how many (`acceptance: 2`), and once a factory landing has run them, how its
    last run went (`acceptance: 2, passed`).""",
    """acceptance checks says how many (`acceptance: 2`), and once the factory has run them (its build's
    `precheck` or its landing), how its last run went (`acceptance: 2, passed`); a held `precheck`,
    which ran nothing, has no verdict, so the card shows the count alone."""),
    ("""any; `accept_stops`, the attempts in `build/land-accept.md`, each a stop for the person, with
    `per_change` and the changes with any; and""",
    """any; `accept_stops`, the landing's attempts in `build/land-accept.md`, each a stop for the person,
    with `per_change` and the changes with any (an attempt the build's `precheck` ran or held, marked
    `By: precheck`, asked no one and isn't counted); and"""),
    ("""have written them, so a person sees them and answers the prompt. A failing check stops ship like a
    failing gate.""",
    """have written them, so a person sees them and answers the prompt. A factory build differs: its
    `precheck` runs a change's checks under the build's yes, only when every command is on the
    read-only list, and holds them for the landing otherwise (`plugins/factory/README.md`). A failing
    check stops ship like a failing gate."""),
    ]
    for a, b in reps:
        assert a in t, a[:50]
        t = t.replace(a, b, 1)
    r.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    t = p.read_text()
    old = '''    assert all(s <= e for s, e in spans)
    '''
    new = '''    assert all(s <= e for s, e in spans)
        # A begin whose end was lost is ended by the next train's begin: only one is ever under way.
        lost = (
            '{"began": "2026-10-01T09:00:00Z"}\\n'
            '{"began": "2026-10-01T10:00:00Z"}\\n'
            '{"began": "2026-10-01T10:00:00Z", "ended": "2026-10-01T10:30:00Z"}\\n'
        )
        spans = sdlc.factory_records.train_spans(lost, closed)
        assert [(s.hour, s.minute, e.hour, e.minute) for s, e in spans] == [
            (9, 0, 10, 0), (10, 0, 10, 30),
        ]  # fmt: skip
    '''
    assert old in t
    p.write_text(t.replace(old, new, 1))
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_train_begin_and_end_are_logged 2>&1 | tail -1
Exit: 0
Output:
    1 failed in 2.88s

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    r = Path("scripts/factory_records.py")
    t = r.read_text()
    old = '''        ended = _run_time(row.get("ended"))
            if ended is None:
                spans.append([began, None])
                continue'''
    new = '''        ended = _run_time(row.get("ended"))
            if ended is None:
                # Only one train is ever under way: a begin whose end was lost ends at the next.
                for s in spans:
                    if s[1] is None and s[0] != began:
                        s[1] = max(s[0], began)
                spans.append([began, None])
                continue'''
    assert old in t
    t = t.replace(old, new, 1)
    t = t.replace('''    """Every train's span in the train log (`TRAIN_LOG`): each `began` to the `ended` logged with
        it, or to `closed` while none is, a train still under way."""''', '''    """Every train's span in the train log (`TRAIN_LOG`): each `began` to the `ended` logged with
        it, or to `closed` while none is, a train still under way; a begin whose end was lost is
        ended by the next train's begin, since only one is ever under way."""''', 1)
    r.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_train_begin_and_end_are_logged 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 2.28s

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/308-ready-wait-cleared/plan.md")
    t = p.read_text()
    a = "  `_write_accept()` (which also writes a held attempt, `Held: <why>`), shared with `precheck`;"
    assert a in t
    t = t.replace(a, "  `_write_accept()` (which also writes a held attempt, `Held: <why>`, and `precheck`'s\n  `PRECHECK_BY` line, so `factory_records.landing_accepts()` leaves its attempts out of the\n  retrospective's accept stops), shared with `precheck`;", 1)
    p.write_text(t)
    EOF
    uv run --group dev ruff format . >/dev/null 2>&1; git status --short | grep -v "^ M\|^??"; echo ---
Exit: 0
Output:
    ---
    [This command modified 1 file you've previously read: .sdlc/work/308-ready-wait-cleared/plan.md. Call Read before editing.]

### Call 24

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    391 files already formatted
    [This command modified 1 file you've previously read: .sdlc/work/308-ready-wait-cleared/plan.md. Call Read before editing.]

### Call 25

Command:
    uv run --group dev pytest -q -n 4 tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_modules.py tests/test_feature_map.py tests/test_factory_docs.py tests/test_train.py::test_train_begin_and_end_are_logged
Exit: 1
Output:
                "Its own checks.",
            ]
            code = "Not prose: `the verifier`, `Sdlc-AfterGate`.\n\n```sh\nits checks\n```\n"
            (tmp_path / "docs").mkdir()
            (tmp_path / "docs" / "fixture.md").write_text(
                "\n".join(lines) + "\n" + code, encoding="utf-8", newline="\n"
            )
            found = _retired_phrasings(_prose(tmp_path))
            assert len(found) == len(lines), found
            assert [int(f.split(":")[1]) for f in found] == list(range(1, len(lines) + 1))
    >       assert _retired_phrasings(_prose(ROOT)) == []
    E       assert ['docs/REFERE...r acceptance'] == []
    E
    E         Left contains one more item: 'docs/REFERENCE.md:937: "a change\'s checks", write acceptance checks, or acceptance'
    E         Use -v to get more diff

    tests/test_feature_map.py:310: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing - asser...
    1 failed, 831 passed in 223.24s (0:03:43)

### Call 26

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_autopilot.py tests/test_factory_loop.py tests/test_skills.py tests/test_registry.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  7%]
    ........................................................................ [ 15%]
    ........................................................................ [ 23%]
    ........................................................................ [ 30%]
    ........................................................................ [ 38%]
    ........................................................................ [ 46%]
    ........................................................................ [ 53%]
    ........................................................................ [ 61%]
    ........................................................................ [ 69%]
    ........................................................................ [ 77%]
    ........................................................................ [ 84%]
    ........................................................................ [ 92%]
    ......................................................................   [100%]
    934 passed in 213.36s (0:03:33)

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    r = Path("docs/REFERENCE.md")
    t = r.read_text()
    a = "`precheck` runs a change's checks under the build's yes,"
    assert a in t
    r.write_text(t.replace(a, "`precheck` runs a change's acceptance checks under the build's yes,", 1))
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | tail -1
Exit: 0
Output:
    10 passed in 43.12s

### Call 28

Command:
    uv run --group dev pytest -q -n 4 tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_modules.py tests/test_feature_map.py tests/test_factory_docs.py tests/test_train.py::test_train_begin_and_end_are_logged
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 17%]
    ........................................................................ [ 25%]
    ........................................................................ [ 34%]
    ........................................................................ [ 43%]
    ........................................................................ [ 51%]
    ........................................................................ [ 60%]
    ........................................................................ [ 69%]
    ........................................................................ [ 77%]
    ........................................................................ [ 86%]
    ........................................................................ [ 95%]
    ........................................                                 [100%]
    832 passed in 223.61s (0:03:43)

