# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c9801e7a-6bac-40d3-b8ef-bdf53382be57
Task: rework

### Call 1

Command:
    cat .sdlc/work/276-stop-on-agent-ledger-edit/reviews/round-1/verified.md; grep -n "before\b\|\.before" tests/test_factory_edits.py
Exit: 0
Output:
    - KEPT: security: C1: plugins/factory/scripts/factory.py:4198: `runs/<name>.before` is neither watched nor vouched, and `session_edits()` skips writing it when the file exists. A builder can pre-place a copy holding its own tick, and a stal

    ## Notes
    I read `session_edits()` and `edit_problems()` in `plugins/factory/scripts/factory.py` (lines 4150–4290) and ran nothing. The copy is written only when `not copy.exists()`, and `edit_problems()` cites it whenever the file exists, without co
    53:    assert (folder / "runs" / "decisions.md.before").read_text(encoding="utf-8") == LEDGER
    72:    assert not (folder / "runs" / "spec.md.before").exists(), "nothing was there to keep"
    121:    before = factory.watched_texts(folder)
    123:    problem = factory.session_edits(root, folder, "builder", "fix", "s-2", before)
    128:    assert (folder / "runs" / "decisions.md.before").read_text(encoding="utf-8") == LEDGER
    149:    before = factory.watched_texts(folder)
    151:    assert factory.session_edits(root, folder, "builder", "land-fix", "s-1", before)

### Call 2

Command:
    python3 - <<'EOF'
    p='tests/test_factory_edits.py'
    s=open(p).read()
    def rep(old,new):
        global s; assert s.count(old)==1,old; s=s.replace(old,new)
    rep('''    assert (folder / "runs" / "decisions.md.before").read_text(encoding="utf-8") == LEDGER
        out = _verdicts(root, capsys)''','''    [copy] = (folder / "runs").glob("decisions.md.*.before")
        assert copy.read_text(encoding="utf-8") == LEDGER
        out = _verdicts(root, capsys)''')
    rep('''    assert not (folder / "runs" / "spec.md.before").exists(), "nothing was there to keep"''',
    '''    assert not list((folder / "runs").glob("spec.md*.before")), "nothing was there to keep"''')
    rep('''    assert (folder / "runs" / "decisions.md.before").read_text(encoding="utf-8") == LEDGER
    ''','''    copy = folder / "runs" / "decisions.md.s-2.before"
        assert not copy.exists(), "decisions.md was left alone in s-2"
    ''')
    s += '''

    @pytest.mark.portable
    def test_a_copy_the_agent_placed_is_never_the_restore_source(tmp_path, capsys):
        """A copy is the person's to restore from only when it holds what the record's `WAS:` names:
        one an agent placed under the session's own name, or one left from an earlier stop, is never
        cited, and the stop says the digest to restore to instead."""
        root = _change(tmp_path)
        folder = _folder(root)
        ledger = folder / "decisions.md"
        ledger.write_text(LEDGER, encoding="utf-8")
        ticked = LEDGER.replace("- [ ] D1", "- [x] D1").rstrip("\\n") + " → decided: 50\\n"
        before = factory.watched_texts(folder)
        (folder / "runs").mkdir()
        for name in ("decisions.md.before", "decisions.md.s-1.before"):
            (folder / "runs" / name).write_text(ticked, encoding="utf-8")
        ledger.write_text(ticked, encoding="utf-8")
        assert factory.session_edits(root, folder, "builder", "fix", "s-1", before)
        copy = folder / "runs" / "decisions.md.s-1.before"
        assert copy.read_text(encoding="utf-8") == LEDGER, "the script's copy replaces the agent's"
        [problem] = factory.edit_problems(root, folder)
        assert "decisions.md.s-1.before" in problem and "decisions.md.before" not in problem, problem
        copy.write_text(ticked, encoding="utf-8")
        [problem] = factory.edit_problems(root, folder)
        assert ".before" not in problem and "WAS" in problem, problem
    '''
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_edits.py 2>&1 | grep -E "^(FAILED|E )|passed|failed"
Exit: 0
Output:
    E       ValueError: not enough values to unpack (expected 1, got 0)
    E       AssertionError: the script's copy replaces the agent's
    E       assert '# Decisions\...decided: 50\n' == '# Decisions\...ad with 50.\n'
    E
    E           # Decisions
    E
    E         - - [ ] D1 (builder round 1, default): Page at 50? Going ahead with 50.
    E         ?    ^
    E         + - [x] D1 (builder round 1, default): Page at 50? Going ahead with 50. → decided: 50
    E         ?    ^                                                                 ++++++++++++++
    FAILED tests/test_factory_edits.py::test_a_builder_session_that_edits_the_ledger_stops_the_run
    FAILED tests/test_factory_edits.py::test_a_copy_the_agent_placed_is_never_the_restore_source
    2 failed, 5 passed in 4.37s

### Call 3

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    def rep(old,new):
        global s; assert s.count(old)==1,old; s=s.replace(old,new)
    rep('''    the session started, or None when it changed none. Each changed file gets a section of the
        vouched `EDITED` record, which starts from the record as it was when the session changed it,
        and a file there before keeps its first `runs/<name>.before` copy, for the person to restore
        from. The script writes either file only between sessions, so none of its writes is read as an
        agent's. A record the ledger can't take is said in the stop, never a pass."""''',
    '''    the session started, or None when it changed none. Each changed file gets a section of the
        vouched `EDITED` record, which starts from the record as it was when the session changed it,
        and a file there before gets a copy of it as it was, `runs/<name>.<session>.before`, written
        over whatever stands there and named on the section's `COPY:` line, for the person to restore
        from (`edit_problems()` cites it only while it still holds `WAS:`). The script writes either
        file only between sessions, so none of its writes is read as an agent's. A record the ledger
        can't take is said in the stop, never a pass."""''')
    rep('''        text += f"EDITED: {rel}\\nBY: {role}, task {task}, session {session}\\nWAS: {digest}\\n"
            copy = folder / "runs" / f"{Path(rel).name}.before"
            if was is not None and rel != EDITED.as_posix() and not copy.exists():
                copy.parent.mkdir(parents=True, exist_ok=True)
                copy.write_bytes(was)''',
    '''        text += f"EDITED: {rel}\\nBY: {role}, task {task}, session {session}\\nWAS: {digest}\\n"
            if was is not None and rel != EDITED.as_posix():
                # A session id is read from `runs/<agent>.sessions`, which the agent can edit.
                tag = re.sub(r"[^A-Za-z0-9-]", "_", session)
                copy = Path("runs") / f"{Path(rel).name}.{tag}.before"
                (folder / copy).parent.mkdir(parents=True, exist_ok=True)
                (folder / copy).write_bytes(was)
                text += f"COPY: {copy.as_posix()}\\n"''')
    rep('''    record the ledger doesn't vouch for is a stop too."""''','''    record the ledger doesn't vouch for is a stop too. A section's `COPY:` is offered to restore
        from only while its hash is the section's `WAS:`: a copy the agent replaced, or wrote ahead of
        the script, is never one."""''')
    old=s[s.index('    problems, name = [], None\n    for line in path.read_text(encoding="utf-8").splitlines():'):s.index('    return problems or [f"{rel} names no edit: remove it, then rerun"]')]
    new='''    sections: list[dict[str, str]] = []
        for line in path.read_text(encoding="utf-8").splitlines():
            key, _, value = line.partition(": ")
            if key == "EDITED":
                sections.append({"EDITED": value.strip()})
            elif key in ("BY", "WAS", "COPY") and sections:
                sections[-1][key] = value.strip()
        problems = []
        for section in sections:
            name, was, copy = section["EDITED"], section.get("WAS", "missing"), section.get("COPY")
            try:
                held = hashlib.sha256((folder / copy).read_bytes()).hexdigest() if copy else None
            except OSError:
                held = None
            if held is not None and held == was:
                fix = f"restore it (as it was: {copy})"
            elif was == "missing":
                fix = "remove it (it wasn't there)"
            else:
                fix = f"restore it to the text whose sha256 is WAS {was}"
            problems.append(
                f"an agent changed {name} in its own session ({section.get('BY', 'unnamed')}): {fix}, "
                f"then remove {rel} and rerun"
            )
    '''
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_edits.py 2>&1 | grep -E "^(FAILED|E )|passed|failed"
Exit: 0
Output:
    7 passed in 4.72s

### Call 4

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    old='''  runs/edited.md                EDITED: decisions.md or spec.md, then BY: the role, task and
                                    session, and WAS: its hash before: a builder or resolver session
                                    changed a file that is yours or the script's alone, and the run
                                    stops until you restore it (runs/<name>.before holds it as it
                                    was) and remove the record; vouched as a gate record is
    '''
    new='''  runs/edited.md                EDITED: decisions.md or spec.md, then BY: the role, task and
                                    session, WAS: its hash before and COPY: the copy of it as it was,
                                    runs/<name>.<session>.before, offered only while it still holds
                                    WAS: a builder or resolver session changed a file that is yours
                                    or the script's alone, and the run stops until you restore it and
                                    remove the record; vouched as a gate record is. The files are
                                    compared before and after each session, which is no sandbox: a
                                    process the agent left running can write after the second look
    '''
    assert s.count(old)==1
    open(p,'w').write(s.replace(old,new))
    EOF
    sed -n 1,12p .sdlc/work/276-stop-on-agent-ledger-edit/plan.md >/dev/null; grep -n "before" .sdlc/work/276-stop-on-agent-ledger-edit/plan.md
Exit: 0
Output:
    16:  itself) and `EDITED` (`runs/edited.md`); `watched_texts()` reads them before and after a session;
    18:  `runs/<file>.before` copy of each file as it was; `edit_problems()` reads the record back as problems. `cmd_agent()`
    19:  takes the texts just before `_claude()` and again right after it, before any script write
    47:  problem, the vouched record, the `.before` copy, `verdicts`' `rerun` stop.

### Call 5

Command:
    python3 - <<'EOF'
    p='.sdlc/work/276-stop-on-agent-ledger-edit/plan.md'
    s=open(p).read()
    def rep(old,new):
        global s; assert s.count(old)==1,old; s=s.replace(old,new)
    rep('''  `session_edits()` compares them and writes the vouched record (`_vouch()`, as a park is) and a
      `runs/<file>.before` copy of each file as it was; `edit_problems()` reads the record back as problems. `cmd_agent()`''',
    '''  `session_edits()` compares them and writes the vouched record (`_vouch()`, as a park is) and a
      `runs/<file>.<session>.before` copy of each file as it was, written over anything there and named
      on the record's `COPY:` line; `edit_problems()` reads the record back as problems, offering the
      copy only while its hash is the record's `WAS:` (round 1's kept change). `cmd_agent()`''')
    rep('''- `test_a_landing_stops_on_an_agent_s_edit`: `land-verdicts`.
    ''','''- `test_a_landing_stops_on_an_agent_s_edit`: `land-verdicts`.
    - `test_a_copy_the_agent_placed_is_never_the_restore_source`: a copy planted ahead of the script,
      or rewritten after, is never offered; the stop names the `WAS` digest instead.
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    401 files already formatted
    [This command modified 1 file you've previously read: .sdlc/work/276-stop-on-agent-ledger-edit/plan.md. Call Read before editing.]

### Call 6

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py tests/test_factory_loop.py::test_move_never_trips_the_builder_s_next_session tests/test_factory_docs.py tests/test_suite_shape.py tests/test_windows.py tests/test_modules.py
Exit: 1
Output:
        @pytest.mark.portable
        def test_no_test_takes_a_fixture_it_never_uses() -> None:
            found = [
                f"{path.name}: {each}"
                for path in sorted(TESTS.glob("test_*.py"))
                for each in unused_fixtures(path.read_text(encoding="utf-8"))
            ]
    >       assert found == [], "drop the argument:\n" + "\n".join(found)
    E       AssertionError: drop the argument:
    E         test_factory_edits.py: test_a_copy_the_agent_placed_is_never_the_restore_source: capsys
    E       assert ['test_factor...urce: capsys'] == []
    E
    E         Left contains one more item: 'test_factory_edits.py: test_a_copy_the_agent_placed_is_never_the_restore_source: capsys'
    E         Use -v to get more diff

    tests/test_suite_shape.py:55: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    1 failed, 218 passed in 18.34s

### Call 7

Command:
    sed -i '' 's/def test_a_copy_the_agent_placed_is_never_the_restore_source(tmp_path, capsys):/def test_a_copy_the_agent_placed_is_never_the_restore_source(tmp_path):/' tests/test_factory_edits.py && uv run --group dev pytest -q tests/test_factory_edits.py tests/test_factory_loop.py::test_move_never_trips_the_builder_s_next_session tests/test_factory_docs.py tests/test_suite_shape.py tests/test_windows.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 32%]
    ........................................................................ [ 65%]
    ........................................................................ [ 98%]
    ...                                                                      [100%]
    219 passed in 14.31s
    [This command modified 1 file you've previously read: tests/test_factory_edits.py. Call Read before editing.]

### Call 8

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    401 files already formatted

## Run 2

Session: c9801e7a-6bac-40d3-b8ef-bdf53382be57
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py tests/test_factory_loop.py::test_move_never_trips_the_builder_s_next_session tests/test_factory_docs.py tests/test_suite_shape.py tests/test_windows.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 32%]
    ........................................................................ [ 65%]
    ........................................................................ [ 98%]
    ...                                                                      [100%]
    219 passed in 11.86s

### Call 2

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 3

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    404 files already formatted

