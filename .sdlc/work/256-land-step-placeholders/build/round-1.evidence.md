# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d1a1789b-3509-46bf-b4d4-8a2650c11866
Task: build

### Call 1

Command:
    ls .sdlc/work/256-land-step-placeholders && cat .sdlc/work/256-land-step-placeholders/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    When a landing stops, it writes `runs/land-step.md` in the change's folder, and that folder is committed with the change. Each problem goes on its own `- PROBLEM:` line, and `land_step_text()` copies the problem text exactly as it came, wit

    The factory already has a way to keep this machine's paths out of the records it commits: `_placeholders()` in `factory.py`. The gate record, the check record and the stored replies all go through it, but `_record_land()` never calls it.

    ## Outcome

    `runs/land-step.md` never holds an absolute path from this machine. In each `- PROBLEM:` line, the main checkout, the given root, the home directory and the temp directory become the same marks (`<path-to-clone>`, `<home>`, the temp mark) t

    ## Approach

    In `plugins/factory/scripts/factory.py`, `_record_land()` passes each problem through `_placeholders(p, root)` before it hands them to `land_step_text()`. This is one place, and every caller goes through it: the stops, ejections and train s

    Add a test in the factory's tests:
    - Call `_record_land()` with a `stop` whose problem names a path under the repo root and one under `Path.home()`.
    - Assert that the written `runs/land-step.md` holds the marks and no absolute path.
    - Assert that the `forbidden()` patterns of `tests/test_nothing_local.py` find nothing in it.
    ?? .sdlc/work/256-land-step-placeholders/
    ada30d5 File 2026-12-04-31
    5b06617 File 2026-12-04-29, 2026-12-04-30
    4f994f6 Update 2026-12-04-10, 2026-12-04-12, 2026-12-04-13, 2026-12-04-14, 2026-12-04-15, 2026-12-04-16, 2026-12-04-17

### Call 2

Command:
    grep -n "_record_land\|def _placeholders\|def _defused\|def land_step_text\|def read_land_step" -r plugins/factory/scripts/ | head -30; ls plugins/factory/tests | head -50
Exit: 0
Output:
    plugins/factory/scripts/landing.py:2645:            factory._record_land(tree, folder, "stop", [f"the train stopped: {reason}"])
    plugins/factory/scripts/landing.py:2916:            factory._record_land(tree, folder, "stop", [stopped["reason"], stopped["way_on"]])
    plugins/factory/scripts/landing.py:3130:            factory._record_land(root, folder, "stack")
    plugins/factory/scripts/landing.py:3134:        factory._record_land(root, folder, "stack")
    plugins/factory/scripts/landing.py:3291:        factory._record_land(root, folder, "stop", out["problems"])
    plugins/factory/scripts/factory.py:56:they take to `runs/land-step.md` (`_record_land()`), for the board's landing track; `land --close`
    plugins/factory/scripts/factory.py:3281:def read_land_step(text: str) -> dict | None:
    plugins/factory/scripts/factory.py:3325:def land_step_text(
    plugins/factory/scripts/factory.py:3346:def _record_land(
    plugins/factory/scripts/factory.py:4078:def _placeholders(text: str, root: Path) -> str:
    plugins/factory/scripts/factory.py:4145:def _defused(text: str, root: Path | None = None) -> str:
    plugins/factory/scripts/factory.py:4832:        _record_land(root, folder, "gate")
    plugins/factory/scripts/factory.py:5271:# (`_record_land()`), read by the board (with its own copies, pinned by a test), never by the
    plugins/factory/scripts/factory.py:5282:# Each landing step's time, a row as the next step replaces it (`_record_land()`), amended into the
    plugins/factory/scripts/factory.py:6526:        _record_land(root, folder, LAND_TASK_STEP[task])
    plugins/factory/scripts/factory.py:7109:    the landing's commit it records the landing step `checks` (`_record_land()`), for the board;
    plugins/factory/scripts/factory.py:7118:    _record_land(root, folder, "checks" if _before_commit(folder) else "recheck")
    plugins/factory/scripts/factory.py:7197:    commit it records the landing step `cases` (`_record_land()`), for the board."""
    plugins/factory/scripts/factory.py:7209:            _record_land(root, folder, "cases")
    ls: plugins/factory/tests: No such file or directory

### Call 3

Command:
    sed -n 3275,3400p plugins/factory/scripts/factory.py; sed -n 4070,4175p plugins/factory/scripts/factory.py; ls tests | grep -i factory; grep -rln "_record_land\|land_step_text" tests
Exit: 0
Output:
            rel = path.relative_to(folder).as_posix()
            found += [f"{rel}:{n}" for n, line in enumerate(lines, 1) if pattern.search(line)]
        return found


    def cmd_defuse(root: Path, ident: str) -> int:
        """Rewrite each line in the change's folder that `forbidden_lines()` names, through
    factory_helpers.py
    test_factory_agent.py
    test_factory_decisions.py
    test_factory_depth.py
    test_factory_docs.py
    test_factory_eval.py
    test_factory_gate.py
    test_factory_loop.py
    test_factory_park.py
    test_factory_ui.py
    tests/test_board.py
    tests/test_land.py
    tests/test_archive.py

### Call 4

Command:
    grep -n "_record_land\|^def test.*land_step\|^from\|^import\|^factory\|forbidden\|_placeholders" tests/test_land.py | head -40; grep -n "def forbidden\|^PATTERNS\|def _terms\|def test_nothing_in_the_repo" tests/test_nothing_local.py; grep -n "_placeholders\|forbidden(" tests/*.py | head -20
Exit: 0
Output:
    3645:    factory._record_land(root, folder, "gate")
    27:PATTERNS = [
    87:def forbidden(root: Path, local: Path | None = None) -> list[str]:
    111:def test_nothing_in_the_repo_is_forbidden() -> None:
    tests/test_modules.py:539:    "factory_reading", "_gate_attempts", "_hand_placeholders", "_hand_login", "_hand_terms",
    tests/test_evidence_record.py:310:    """R4: the record is written through `_own_folder()` and `_placeholders()`, so the repo's
    tests/test_nothing_local.py:87:def forbidden(root: Path, local: Path | None = None) -> list[str]:
    tests/test_nothing_local.py:111:def test_nothing_in_the_repo_is_forbidden() -> None:
    tests/test_nothing_local.py:112:    assert forbidden(ROOT, main_checkout() / LOCAL) == []
    tests/test_nothing_local.py:122:    assert forbidden(tmp_path) == ["work/001-x/intent.md:1: See work/<046>."]
    tests/test_nothing_local.py:128:    assert forbidden(tmp_path) == ["README.md:1: Moved here by work/<046>."]
    tests/test_nothing_local.py:140:    assert forbidden(tmp_path) == [
    tests/test_nothing_local.py:152:    assert forbidden(tmp_path) == ["README.md:1: It began with reopen drafts."]
    tests/test_nothing_local.py:159:    assert forbidden(tmp_path) == ["README.md:2: Cloned to ~/<dir>/x."]
    tests/test_nothing_local.py:171:    assert forbidden(tmp_path) == ["new.md:1: Cloned to /Users/<name>/x."]
    tests/test_factory_gate.py:184:    filed = factory._placeholders(text, root)
    tests/test_factory_gate.py:199:    filed = factory._placeholders(text, root)
    tests/test_hand_gate.py:283:def test_the_placeholders_are_the_factorys(repo, monkeypatch) -> None:
    tests/test_hand_gate.py:310:    assert ours == factory._placeholders(text, tree)
    tests/test_sdlc.py:2057:def test_the_default_issue_template_uses_only_known_placeholders() -> None:

### Call 5

Command:
    sed -n 20,60p tests/test_land.py; sed -n 3600,3670p tests/test_land.py; sed -n 80,115p tests/test_nothing_local.py; sed -n 300,340p tests/test_evidence_record.py; grep -n "^def repo\|^@pytest.fixture" tests/test_land.py tests/conftest.py | head
Exit: 0
Output:
        assert f"<path-to-clone>/.sdlc/work/{NAME} <home>/x" in text


    def test_an_edited_record_is_not_read(tmp_path, capsys, monkeypatch) -> None:
        """R5: a record edited after the script wrote it is no record: its exits aren't believed, the
        reply is judged by the old rules, and `land` names it as forged."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _session(monkeypatch, CITES, _stream(("./check.sh", "Exit code 1\nFAILED", True)))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0, out
        record = folder / "build" / "round-1.evidence.md"
        reply = folder / "build" / "round-1.md"
        red = factory.evidence_problems(root, folder, reply, "builder")
        assert red == ["build/round-1.md: `./check.sh`: its last run exited 1"], red
        record.write_text(record.read_text(encoding="utf-8").replace("Exit: 1", "Exit: 0"), "utf-8")
    tests/conftest.py:14:@pytest.fixture(autouse=True)
    tests/conftest.py:33:@pytest.fixture(autouse=True)
    tests/conftest.py:227:@pytest.fixture
    tests/conftest.py:292:@pytest.fixture

### Call 6

Command:
    sed -n 60,86p tests/test_nothing_local.py; grep -rn "test_nothing_local" tests/*.py | grep -v "^tests/test_nothing_local" | head -5; grep -n "^def _repo" -A12 tests/test_land.py
Exit: 0
Output:
    tests/test_board.py:2795:GATE_WHY = "- ESCALATED: gate: tests/test_nothing_local.py fails on the behaviour record\n"
    tests/test_factory_gate.py:168:    """`tests/test_nothing_local.py`'s `PATTERNS`, the shapes the gate refuses in any record."""
    tests/test_factory_gate.py:169:    scan = _load("nothing_local_for_factory", ROOT / "tests" / "test_nothing_local.py")
    tests/test_factory_gate.py:270:    """`DEFUSE` holds `tests/test_nothing_local.py`'s `PATTERNS`, in order: a shape the scan
    tests/test_factory_gate.py:272:    scan = _load("nothing_local_for_defuse", ROOT / "tests" / "test_nothing_local.py")
    141:def _repo(tmp_path: Path) -> Path:
    142-    root = tmp_path / "host"
    143-    root.mkdir()
    144-    (root / "README.md").write_text("one\ntwo\nthree\n", encoding="utf-8")
    145-    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    146-    _git(root, "init", "-q", "-b", "main")
    147-    _git(root, "add", "-A")
    148-    _git(root, "commit", "-q", "-m", "init")
    149-    return root
    150-
    151-
    152-def _ready(
    153-    root: Path, slug: str, first_line: str, impact: str = "minor", reviewed: bool = True

### Call 7

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    anchor='@needs_uv\ndef test_nothing_rewrites_decision_md('
    new='''def test_a_stop_record_holds_no_path_of_this_machine(tmp_path) -> None:
        """256: a stop's problems pass through `_placeholders()` before `runs/land-step.md` is
        written, so a refusal naming the checkout or the home directory leaves the marks, and the
        repo's scan (`tests/test_nothing_local.py`'s `forbidden()`) finds nothing in the record."""
        root = _repo(tmp_path)
        folder = root / ".sdlc" / "work" / "001-stopped"
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text("---\\nid: 001\\nstage: test\\n---\\n", encoding="utf-8")
        home = Path.home().as_posix()
        problems = [
            f"ran the change's own code: {root.as_posix()}/scripts/sdlc.py",
            f"see {home}/notes/why.md",
        ]
        factory._record_land(root, folder, "stop", problems)
        text = (folder / factory.LAND_STEP).read_text(encoding="utf-8")
        assert root.as_posix() not in text and f"{home}/" not in text, text
        assert "- PROBLEM: ran the change's own code: <path-to-clone>/scripts/sdlc.py" in text, text
        assert "- PROBLEM: see <home>/notes/why.md" in text, text
        scan = _load("nothing_local_for_land", ROOT / "tests" / "test_nothing_local.py")
        assert scan.forbidden(root) == []
        assert factory.read_land_step(text)["problems"] == [
            "ran the change's own code: <path-to-clone>/scripts/sdlc.py",
            "see <home>/notes/why.md",
        ]


    '''
    assert anchor in s
    s=s.replace(anchor,new+anchor,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_a_stop_record_holds_no_path_of_this_machine
Exit: 1
Output:
            text = (folder / factory.LAND_STEP).read_text(encoding="utf-8")
    >       assert root.as_posix() not in text and f"{home}/" not in text, text
    E       AssertionError: STEP: stop
    E         ROUND:
    E         MOVES: 0
    E         LIMIT: 3
    E         SINCE: 2026-12-04T08:08:07Z
    E         - PROBLEM: ran the change's own code: <tmp>/pytest-of-<user>/pytest-1234/test_a_stop_record_holds_no_pa0/host/scripts/sdlc.py
    E         - PROBLEM: see <home>/notes/why.md
    E
    E       assert ('/private/va..._no_pa0/host' not in 'STEP: stop\...tes/why.md\n'
    E
    E         '/private/var/folde...d_holds_no_pa0/host' is contained here:
    E           wn code: <tmp>/pytest-of-<user>/pytest-1234/test_a_stop_record_holds_no_pa0/host/scripts/sdlc.py
    E           - PROBLEM: see <home>/notes/why.md)

    tests/test_land.py:3674: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_stop_record_holds_no_path_of_this_machine
    1 failed in 2.30s

### Call 8

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='    path.write_text(land_step_text(out, since, after, problems), encoding="utf-8", newline="\\n")\n'
    new='''    problems = [_placeholders(p, root) for p in problems]
        path.write_text(land_step_text(out, since, after, problems), encoding="utf-8", newline="\\n")
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    old2='''    typical times and `sdlc`'s close, which times the landing from the earliest."""
        path = folder / LAND_STEP'''
    new2='''    typical times and `sdlc`'s close, which times the landing from the earliest. Each problem
        is written through `_placeholders()`, as the other records the change commits, so a refusal
        naming this machine's paths never fails the repo's scan."""
        path = folder / LAND_STEP'''
    assert s.count(old2)==1
    s=s.replace(old2,new2)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_a_stop_record_holds_no_path_of_this_machine tests/test_land.py::test_each_landing_step_change_writes_a_times_row
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 1.90s

### Call 9

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

### Call 10

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 256
Exit: 0
Output:
    256-land-step-placeholders: waiting for a gate slot (1 of 1 in use)
    Command did not complete within its 600s timeout and was moved to the background (ID: bvy5c7gmu). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-256-land-step-placeholders/d1a17

### Call 11

Command:
    ls tests | grep -E "train|land"
Exit: 0
Output:
    test_land.py
    test_register_lands.py
    test_train.py
    train_driver.py

### Call 12

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 24%]
    ........................................................................ [ 48%]
    ........................................................................ [ 73%]
    ........................................................................ [ 97%]
    .s....                                                                   [100%]
    293 passed, 1 skipped in 519.75s (0:08:39)

### Call 13

Command:
    tail -5 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-256-land-step-placeholders/d1a1789b-3509-46bf-b4d4-8a2650c11866/tasks/bvy5c7gmu.output; cd <path-to-clone>/.claude/worktrees/256-land-step-placeholders && git status --short
Exit: 0
Output:
    .................s...s...s.....s...s......s..ss......................... [  6%]
    ........................................................................ [  8%]
    ........................................................................ [  9%]
    ........................................................................ [ 11%]
    ............................................................ M plugins/factory/scripts/factory.py
     M tests/test_land.py
    ?? .sdlc/work/256-land-step-placeholders/

## Run 2

Session: d1a1789b-3509-46bf-b4d4-8a2650c11866
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_stop_record_holds_no_path_of_this_machine tests/test_land.py::test_each_landing_step_change_writes_a_times_row
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 1.17s

