# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fe0d5022-add6-4de1-8c07-5c1a85815ab3
Task: build

### Call 1

Command:
    ls .sdlc/work/670-*/ && cat .sdlc/work/670-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Real launches where none is needed.** The run started 827 `uv` children, 359 s of them.
      `tests/test_factory_seed.py` started 475 and `tests/test_factory_spike.py` 73, two thirds
      between them, to run `sdlc.py` commands that `tests/in_process.py` already runs in the test's
      own process for the train and landing tests. Smaller repeats sit in the tune, fresh, evals,
      patch-round marshal, loop, autopilot and decisions tests.
    - **The scripts parsed again and again.** Tests that read the scripts' source parse the two
      17,000-line files afresh in nearly every case: `tests/test_modules.py` spends 49 s of its 62 s
      on its own CPU, `tests/test_windows.py` 19 of 21 s, and the push guard in `tests/test_skills.py`
      re-splits each whole file once per function, about 17 s for two tests.
    - **Wall-clock assertions and fixed sleeps.** Thirteen findings name tests that assert on elapsed
      seconds, order events by sleeping, or race a timer started before the step it times. A busy
      machine can fail them with nothing wrong in the code; `test_the_set_passes_within_its_budget`
      did so during the review's own measuring run. Others wait out a real limit in full after what
      they check has already happened.

    ## Outcome

    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/670-*/intent.md | sed -n '30,200p'
Exit: 0
Stages: 0 0
Output:
      assertion that the limit bit.
    - `tests/test_adoption.py`'s real `uv` runs stay: an invariant owes them.
    - Another seed keeps four `tests/test_pr_reading.py` tests on a real `gh` process; this change
      shortens their limits and keeps their names.
    - Every saving is the review's estimate; each part is re-measured after it is built.

    ## Open questions

    - ~~The three parts are unrelated. Are they built as one change, as asked here, with each part kept
      apart in the diff, or does a part that misbehaves leave the change so the others can land?~~ Resolved: one change, its requirements grouped by part, approved as drafted; a part that misbehaves can be moved out
    - ~~Do the two findings outside the three parts ride along: `check.sh`'s stand-in `uv` starting an
      interpreter every step, and the three browser tests waiting out the page's 2 s poll?~~ Resolved: no, neither is taken (spec R22 keeps `check.sh` untouched)
    - ~~Are the five one-line wrapper tests in `tests/test_modules.py` kept (the notes recommend keeping
      them, since the memo makes them nearly free and each carries a requirement id)?~~ Resolved: yes, kept (spec R10)
    - ~~Where does the boundary set for the newly converted files live: in the one `REAL_PROCESS_TESTS`,
      with its pinning test reading every file that turns the mode on?~~ Resolved: in the one `REAL_PROCESS_TESTS`, its pinning test reading every file that names the marker (spec R3)
    - ~~How does `tests/test_evals.py` call `sdlc.main()`: through a small public helper in
      `tests/in_process.py`, which brings the train and landing tests into the change's rounds?~~ Resolved: through `in_process.run_main()` (spec R6)
    - ~~Do the slot-expiry tests keep a grace (`SLOT_POLL` 0.02 with `SLOT_WAIT` 0.26)?~~ Resolved: yes (spec R18)
    - ~~Is the static set's budget read as the child's CPU time instead of wall-clock time?~~ Resolved: yes (spec R16)

### Call 3

Command:
    cat .sdlc/work/670-*/spec.md
Exit: 0
Output:
    (b) each script parsed once, (c) clocks and sleeps replaced by signals. Each requirement below
    belongs to one part. The seconds each part saves are the review's estimate, not a requirement. The
    person re-measures them (Verification). Each requirement here holds the code's behaviour or its
    shape. Test names are the base branch's, and none is renamed. The `checks.md` sections named below
    are this change's.

    Part (a): real launches run in-process

    1. R1. `tests/test_factory_seed.py` and `tests/test_factory_spike.py` each turn on
       `tests/in_process.py`'s mode for every test not marked `real_processes`, through an autouse
       fixture shaped like `tests/test_land.py`'s `_in_process`, on the `factory` and `sdlc` the file
       takes from `tests/factory_helpers.py`. Check: `in_process._Guarded` fails, as it starts, any
       test there that starts `sdlc.py`, `factory.py` or `uv … --script` outside the boundary set, so
       a green run of the two files shows none does. Removing the fixture would pass silently, only
       slower, so the `checks.md` section *Seed and spike run in-process* greps each file for its
       `in_process.in_process(monkeypatch, factory, sdlc)` call.
    2. R2. These tests keep real processes. Each carries `@pytest.mark.real_processes` and is named
       in `REAL_PROCESS_TESTS`: `test_seed_runs_through_the_cli_for_one_id_or_several` (starts
    ...
    </persisted-output>

### Call 4

Command:
    cat .sdlc/work/670-*/plan.md; ls -la .sdlc/work/670-*/build .sdlc/work/670-*/runs; cat .sdlc/work/670-*/decisions.md 2>/dev/null; echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
    pointed at a renamed thing. Name the command that undoes each.>
    .sdlc/work/670-tests-fewer-launches-one-parse-no-clock-waits/build:
    total 8
    drwxr-xr-x@ 3 <term>  staff   96 29 Dec 09:05 .
    drwxr-xr-x@ 7 <term>  staff  224 29 Dec 09:05 ..
    -rw-r--r--@ 1 <term>  staff  179 29 Dec 09:05 base-shots.md

    .sdlc/work/670-tests-fewer-launches-one-parse-no-clock-waits/runs:
    total 120
    drwxr-xr-x@ 9 <term>  staff    288 29 Dec 09:05 .
    drwxr-xr-x@ 7 <term>  staff    224 29 Dec 09:05 ..
    -rw-r--r--@ 1 <term>  staff     37 29 Dec 09:05 builder.sessions
    -rw-r--r--@ 1 <term>  staff    382 29 Dec 08:54 costs.jsonl
    -rw-r--r--@ 1 <term>  staff    948 29 Dec 09:05 machine-use.jsonl
    -rw-------@ 1 <term>  staff    264 29 Dec 09:05 session-start.jsonl
    -rw-r--r--@ 1 <term>  staff  31546 29 Dec 09:05 spec-draft.md
    -rw-r--r--@ 1 <term>  staff   4420 29 Dec 08:54 spec-questions.md
    -rw-r--r--@ 1 <term>  staff     37 29 Dec 08:45 spec-writer.sessions
    (eval):1: no matches found: .sdlc/work/670-*/decisions.md
    SDLC_CPUS=1

### Call 5

Command:
    cat tests/in_process.py && grep -n "_in_process\|real_processes\|REAL_PROCESS\|def test_the_boundary_set_is_named\|def test_every_module_cache\|_module_empties" -n tests/test_land.py tests/test_train.py | head -60
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py:392:    assert marked == REAL_PROCESS_TESTS, marked ^ REAL_PROCESS_TESTS
    tests/test_land.py:2474:@pytest.mark.real_processes
    tests/test_land.py:5012:@pytest.mark.real_processes
    tests/test_train.py:55:def _in_process(request, monkeypatch) -> None:
    tests/test_train.py:57:    if not request.node.get_closest_marker("real_processes"):
    tests/test_train.py:62:def test_this_files_steps_run_in_process() -> None:
    tests/test_train.py:264:@pytest.mark.real_processes
    tests/test_train.py:317:@pytest.mark.real_processes
    tests/test_train.py:737:@pytest.mark.real_processes
    tests/test_train.py:781:@pytest.mark.real_processes
    tests/test_train.py:806:@pytest.mark.real_processes
    tests/test_train.py:3132:@pytest.mark.real_processes
    tests/test_train.py:3803:@pytest.mark.real_processes
    tests/test_train.py:3862:@pytest.mark.real_processes
    tests/test_train.py:3893:@pytest.mark.real_processes
    tests/test_train.py:3927:@pytest.mark.real_processes
    tests/test_train.py:4035:@pytest.mark.real_processes
    tests/test_train.py:4050:@pytest.mark.real_processes
    tests/test_train.py:7473:@pytest.mark.real_processes
    tests/test_train.py:9510:@pytest.mark.real_processes

### Call 6

Command:
    sed -n 20,60p tests/test_land.py; echo ----; sed -n 140,160p tests/test_land.py; echo ---; sed -n 205,240p tests/test_land.py; echo ---; sed -n 370,395p tests/test_land.py
Exit: 0
Output:
    def _marked(path: Path) -> set[str]:
        """The tests in `path` carrying `@pytest.mark.real_processes`, as `<file>::<name>`."""
        found = set()
        for node in ast.parse(path.read_text(encoding="utf-8")).body:
            if isinstance(node, ast.FunctionDef):
                marks = {ast.unparse(d) for d in node.decorator_list}
                if "pytest.mark.real_processes" in marks:
                    found.add(f"{path.name}::{node.name}")
        return found


    def test_the_boundary_set_is_named() -> None:
        """349 R6: the tests marked `real_processes` in the two files are exactly
        `REAL_PROCESS_TESTS`, and each one named exists."""
        here = Path(__file__).parent
        marked = _marked(here / "test_train.py") | _marked(here / "test_land.py")
        assert marked == REAL_PROCESS_TESTS, marked ^ REAL_PROCESS_TESTS


    # ---------------------------------------------------------------- the message

### Call 7

Command:
    sed -n 1,80p tests/test_factory_seed.py; grep -n "^def test_\|^def _\|^@\|factory_enabled\|SETUP_TIMEOUT\|timed out after" tests/test_factory_seed.py | head -150; wc -l tests/test_factory_seed.py tests/test_factory_spike.py; cat tests/factory_helpers.py | head -60
Exit: 0
Stages: 0 0
Output:
    created: 2026-10-01
    updated: 2026-10-02
    idea:
    origin: self
    ---

    # 008 — Reopen saved drafts

    ## Problem

    Real prose, not a template.

    ## Outcome

    A reopened draft is there.

    ## Approach

    Keep it.
    """

### Call 8

Command:
    sed -n 1,60p tests/test_factory_spike.py; grep -n "^def test_\|^@" tests/test_factory_spike.py
Exit: 0
Output:
    552:@needs_uv
    553:def test_a_spike_row_holds_only_names_and_numbers(tmp_path, capsys, monkeypatch) -> None:
    596:@needs_uv
    597:@pytest.mark.parametrize(
    605:def test_a_spike_row_why_is_fixed_words_and_the_exit(tmp_path, capsys, monkeypatch, said) -> None:
    629:def test_the_spike_writes_only_its_findings_unasked() -> None:
    645:def test_the_spike_starts_no_session() -> None:
    656:@needs_uv
    657:def test_spike_runs_only_git_and_sdlc(tmp_path, capsys, monkeypatch) -> None:
    690:def test_spike_runs_through_the_cli(tmp_path) -> None:
    699:@pytest.mark.portable
    700:def test_spike_marks_reads_a_spikes_own_section() -> None:
    717:@needs_uv
    718:def test_a_spike_names_its_branch_and_worktree_from_its_id(tmp_path, capsys) -> None:
    752:@needs_uv
    753:def test_a_spike_state_whose_base_isnt_an_object_id_reads_as_none(tmp_path, capsys) -> None:
    764:@needs_uv
    765:def test_a_spike_resumes_on_its_tip_not_an_edited_base(tmp_path, capsys) -> None:
    781:@needs_uv
    782:def test_a_spike_end_never_hands_git_an_edited_base(tmp_path, capsys) -> None:

### Call 9

Command:
    uv run --group dev pytest -q tests/test_land.py::test_the_boundary_set_is_named 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    tests/test_land.py:395: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_the_boundary_set_is_named - AssertionError: n...
    1 failed in 1.21s

### Call 10

Command:
    grep -l real_processes tests/*.py pyproject.toml docs/*.md; grep -n "real_processes" pyproject.toml tests/conftest.py docs/CONTRIBUTING.md
Exit: 0
Output:
    tests/in_process.py
    tests/test_land.py
    tests/test_train.py
    pyproject.toml
    docs/CONTRIBUTING.md
    pyproject.toml:44:  "real_processes: keeps the landing's real child processes, which test_train.py and test_land.py otherwise run in-process (tests/in_process.py)",
    docs/CONTRIBUTING.md:132:kill or a cancel from another process), carries `@pytest.mark.real_processes` and joins
    docs/CONTRIBUTING.md:133:`REAL_PROCESS_TESTS`; `uv run --group dev pytest -q -m real_processes` runs that set alone. A new

### Call 11

Command:
    sed -n 80,140p tests/test_factory_seed.py; sed -n 338,365p tests/test_factory_seed.py; sed -n 840,890p tests/test_factory_seed.py
Exit: 0
Output:
        number = name.split("-")[0]
        assert name.endswith("-keep-drafts")
        tree, change = _change_of(root, name)
        assert Path(out["worktree"]).resolve() == tree.resolve()
        text = (change / "intent.md").read_text(encoding="utf-8")
        assert text.startswith(f"---\nid: {number}\nslug: keep-drafts\ntier: 1\n"), text
        meta = factory.run_records.frontmatter(text)
        assert (meta["idea"], meta["closes"], meta["serves"], meta["origin"]) == (
            FILED,
            "[12, 15]",
            "none",
            "self",
        )
        assert "fixes" not in meta and "opened_by" not in meta, "an idea fixes nothing"
        assert meta["stage"] == "plan" and meta["opened"], "new's own lines kept"
        assert _body(text) == _body(draft).replace("# NNN — ", f"# {number} — ", 1)


    @needs_uv
    def test_open_seed_refuses_a_draft_changed_since_shown(tmp_path, capsys, monkeypatch) -> None:

### Call 12

Command:
    grep -n "^import in_process\|in_process" tests/test_factory_seed.py tests/test_factory_spike.py; grep -n "def as_the_person\|def gh\b\|def gh(" tests/conftest.py
Exit: 0
Output:
    361:def as_the_person(monkeypatch) -> None:
    872:def gh(tmp_path: Path, monkeypatch):

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    t = p.read_text()
    t = t.replace("import orphans\nimport pytest\n", "import in_process\nimport orphans\nimport pytest\n", 1)
    anchor = 'IDEA = "2026-12-04-34"\nBUG = "2026-12-04-35"\nFILED'
    fixture = '''

    @pytest.fixture(autouse=True)
    def _in_process(request, monkeypatch) -> None:
        """670 R1: every `sdlc.py` call runs in this process, but in the boundary set."""
        if not request.node.get_closest_marker("real_processes"):
            in_process.in_process(monkeypatch, factory, sdlc)


    '''
    assert anchor in t
    t = t.replace(anchor, fixture.lstrip("\n") + "\n" + anchor, 1) if False else t
    # put fixture after the imports block (before IDEA =)
    i = t.index(anchor)
    t = t[:i] + fixture.lstrip("\n") + t[i:]
    for name in ("test_seed_runs_through_the_cli_for_one_id_or_several", "test_open_seed_writes_the_approved_intent"):
        old = f"@needs_uv\ndef {name}("
        assert old in t, name
        t = t.replace(old, f"@needs_uv\n@pytest.mark.real_processes\ndef {name}(", 1)
    p.write_text(t)
    EOF
    sed -n 20,50p tests/test_factory_seed.py
Exit: 0
Output:
        _run,
        factory,
        needs_uv,
        sdlc,
        slug_holding,
        unpathed,
    )

    @pytest.fixture(autouse=True)
    def _in_process(request, monkeypatch) -> None:
        """670 R1: every `sdlc.py` call runs in this process, but in the boundary set."""
        if not request.node.get_closest_marker("real_processes"):
            in_process.in_process(monkeypatch, factory, sdlc)


    IDEA = "2026-12-04-34"
    BUG = "2026-12-04-35"
    FILED = "2026-12-04-36"
    BAD_ISSUE = "2026-12-04-37"
    # Two nits; `NIT` is a near id of `IDEA` (`…-3` against `…-34`), never named by it.

### Call 14

Command:
    uv run --group dev ruff format tests/test_factory_seed.py tests/test_land.py -q && python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/in_process.py")
    t = p.read_text()
    old = '        "test_land.py::test_in_process_sdlc_answers_as_the_script_does",\n'
    new = old + '''        "test_factory_seed.py::test_seed_runs_through_the_cli_for_one_id_or_several",
            "test_factory_seed.py::test_open_seed_writes_the_approved_intent",
    '''
    t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    time uv run --group dev pytest -q tests/test_factory_seed.py -p no:cacheprovider 2>&1 | tail -40
Exit: 0
Stages: 0
Output:
    ........................................................................ [ 53%]
    ..............................................................           [100%]
    134 passed in 42.55s
    uv run --group dev pytest -q tests/test_factory_seed.py -p no:cacheprovider 2  20.30s user 13.73s system 79% cpu 42.669 total
    tail -40  0.00s user 0.00s system 0% cpu 42.668 total
    [This command modified 1 file you've previously read: tests/test_factory_seed.py. Call Read before editing.]

### Call 15

Command:
    grep -n "_status_commands" tests/test_factory_seed.py; sed -n "$(grep -n 'def _status_commands' tests/test_factory_seed.py | cut -d: -f1),+8p" tests/test_factory_seed.py
Exit: 0
Output:
    1495:def _status_commands(root: Path, monkeypatch) -> dict[str, str]:
    1508:    commands = _status_commands(root, monkeypatch)
    1526:    assert set(_status_commands(root, monkeypatch).values()) == {"/sdlc:setup"}
    1539:    commands = _status_commands(root, monkeypatch)
    def _status_commands(root: Path, monkeypatch) -> dict[str, str]:
        """Status's command for each seed row, by its id, with the factory enabled."""
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, "project"))
        found = sdlc.next_up(root, sdlc.load_config(root)[0], [], date.today())["items"]
        return {i["id"]: i["command"] for i in found if i["kind"] != "nit"}


    @needs_uv
    def test_status_names_build_only_where_seed_takes_it(tmp_path, capsys, monkeypatch) -> None:

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    t = p.read_text()
    old = '''    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, "project"))
        found = sdlc.next_up(root, sdlc.load_config(root)[0], [], date.today())["items"]
    '''
    new = '''    with monkeypatch.context() as scoped:
            scoped.setattr(sdlc, "factory_enabled", lambda home: (True, "project"))
            found = sdlc.next_up(root, sdlc.load_config(root)[0], [], date.today())["items"]
    '''
    assert old in t
    p.write_text(t.replace(old, new, 1))
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "status_names" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed, 132 deselected in 1.73s

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_spike.py")
    t = p.read_text()
    t = t.replace("import frontmatter\nimport pytest\n", "import frontmatter\nimport in_process\nimport pytest\n", 1)
    anchor = '# A spike is the person\'s'
    fixture = '''

    @pytest.fixture(autouse=True)
    def _in_process(request, monkeypatch) -> None:
        """670 R1: every `sdlc.py` call runs in this process, but in the boundary set."""
        if not request.node.get_closest_marker("real_processes"):
            in_process.in_process(monkeypatch, factory, sdlc)


    '''
    i = t.index(anchor)
    t = t[:i] + fixture.lstrip("\n") + t[i:]
    for name in ("test_spike_check_holds_the_pool_and_writes_no_record", "test_spike_runs_only_git_and_sdlc", "test_spike_runs_through_the_cli"):
        import re
        m = re.search(rf"\ndef {name}\(", t)
        assert m, name
        t = t[:m.start()] + "\n@pytest.mark.real_processes" + t[m.start():]
    p.write_text(t)
    p = Path("tests/in_process.py")
    t = p.read_text()
    old = '        "test_factory_seed.py::test_open_seed_writes_the_approved_intent",\n'
    new = old + '''        "test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record",
            "test_factory_spike.py::test_spike_runs_only_git_and_sdlc",
            "test_factory_spike.py::test_spike_runs_through_the_cli",
    '''
    p.write_text(t.replace(old, new, 1))
    EOF
    uv run --group dev ruff format -q tests/test_factory_spike.py && grep -n -B2 "^def test_spike_check_holds\|^def test_spike_runs_only\|^def test_spike_runs_through" tests/test_factory_spike.py && time uv run --group dev pytest -q tests/test_factory_spike.py tests/test_land.py::test_the_boundary_set_is_named 2>&1 | tail -30
Exit: 0
Stages: 0
Output:
    299-@needs_uv
    300-@pytest.mark.real_processes
    301:def test_spike_check_holds_the_pool_and_writes_no_record(tmp_path, capsys, monkeypatch) -> None:
    --
    666-@needs_uv
    667-@pytest.mark.real_processes
    668:def test_spike_runs_only_git_and_sdlc(tmp_path, capsys, monkeypatch) -> None:
    --
    700-
    701-@pytest.mark.real_processes
    702:def test_spike_runs_through_the_cli(tmp_path) -> None:
    ..............................................                           [100%]
    46 passed in 11.38s
    uv run --group dev pytest -q tests/test_factory_spike.py  2>&1  5.61s user 4.05s system 84% cpu 11.498 total
    tail -30  0.00s user 0.00s system 0% cpu 11.497 total

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for f, n in (("tests/test_factory_spike.py","test_spike_check_holds_the_pool_and_writes_no_record"),("tests/test_factory_seed.py","test_open_seed_writes_the_approved_intent")):
        p = Path(f); t = p.read_text()
        old = f"@pytest.mark.real_processes\ndef {n}("
        assert old in t
        p.write_text(t.replace(old, f"def {n}(", 1))
    EOF
    uv run --group dev pytest -q tests/test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record tests/test_factory_seed.py::test_open_seed_writes_the_approved_intent tests/test_land.py::test_the_boundary_set_is_named 2>&1 | grep -E "InProcessRefused|^FAILED|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_land.py::test_the_boundary_set_is_named - AssertionError: {...
    1 failed, 2 passed in 1.97s

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for f, n in (("tests/test_factory_spike.py","test_spike_check_holds_the_pool_and_writes_no_record"),("tests/test_factory_seed.py","test_open_seed_writes_the_approved_intent")):
        p = Path(f); t = p.read_text()
        old = f"\ndef {n}("
        assert t.count(old) == 1
        p.write_text(t.replace(old, f"\n@pytest.mark.real_processes\ndef {n}(", 1))
    for f, n in (("tests/test_factory_spike.py","test_spike_runs_only_git_and_sdlc"),("tests/test_factory_spike.py","test_spike_runs_through_the_cli"),("tests/test_factory_seed.py","test_seed_runs_through_the_cli_for_one_id_or_several")):
        p = Path(f); t = p.read_text()
        old = f"@pytest.mark.real_processes\ndef {n}("
        assert old in t
        p.write_text(t.replace(old, f"def {n}(", 1))
    EOF
    uv run --group dev pytest -q tests/test_factory_spike.py::test_spike_runs_only_git_and_sdlc tests/test_factory_spike.py::test_spike_runs_through_the_cli tests/test_factory_seed.py::test_seed_runs_through_the_cli_for_one_id_or_several 2>&1 | grep -E "InProcessRefused|^FAILED|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    >           raise InProcessRefused(
    E           in_process.InProcessRefused: a script process outside the boundary set: ['<path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits/.venv/bin/python', '<home>/projects-
    tests/in_process.py:122: InProcessRefused
    >           raise InProcessRefused(
    E           in_process.InProcessRefused: a script process outside the boundary set: ['<path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits/.venv/bin/python', '<home>/projects-
    tests/in_process.py:122: InProcessRefused
    FAILED tests/test_factory_spike.py::test_spike_runs_through_the_cli - in_proc...
    FAILED tests/test_factory_seed.py::test_seed_runs_through_the_cli_for_one_id_or_several
    2 failed, 1 passed in 0.71s

### Call 20

Command:
    sed -n "$(grep -n 'def test_spike_runs_only_git_and_sdlc' tests/test_factory_spike.py | cut -d: -f1),+32p" tests/test_factory_spike.py
Exit: 0
Output:
        class Popen(real_popen):
            def __init__(self, argv, *args, **kwargs):
                started.append((mode[0], [str(a) for a in argv]))
                super().__init__(argv, *args, **kwargs)

        mode = ["begin"]
        monkeypatch.setattr(subprocess, "run", run)
        monkeypatch.setattr(subprocess, "Popen", Popen)
        for mode[0] in ("begin", "check", "question", "end"):
            if mode[0] == "question":
                (_folder(root) / "findings.md").write_text(FINDINGS, encoding="utf-8")
            code = factory.cmd_spike(root, IDEA, mode[0], False)
            capsys.readouterr()
            assert code == 0, mode[0]
        sdlc_path = str(factory.sdlc_path()[0])
        for step, argv in started:
            if argv[0] == "git" or sdlc_path in argv:
                continue
            assert step == "check" and argv == factory._sh("true"), (step, argv)
        assert any(step == "check" and argv == factory._sh("true") for step, argv in started)

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for f, n in (("tests/test_factory_spike.py","test_spike_runs_only_git_and_sdlc"),("tests/test_factory_spike.py","test_spike_runs_through_the_cli"),("tests/test_factory_seed.py","test_seed_runs_through_the_cli_for_one_id_or_several")):
        p = Path(f); t = p.read_text()
        old = f"\ndef {n}("
        assert t.count(old) == 1
        p.write_text(t.replace(old, f"\n@pytest.mark.real_processes\ndef {n}(", 1))
    EOF
    git diff --stat; uv run --group dev pytest -q tests/test_land.py::test_the_boundary_set_is_named tests/test_factory_spike.py::test_spike_runs_only_git_and_sdlc tests/test_factory_spike.py::test_spike_runs_through_the_cli tests/test_factory_seed.py::test_seed_runs_through_the_cli_for_one_id_or_several tests/test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record tests/test_factory_seed.py::test_open_seed_writes_the_approved_intent 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
     tests/in_process.py         |  5 +++++
     tests/test_factory_seed.py  | 16 ++++++++++++++--
     tests/test_factory_spike.py | 12 ++++++++++++
     tests/test_land.py          |  9 ++++++---
     4 files changed, 37 insertions(+), 5 deletions(-)
    ......                                                                   [100%]
    6 passed in 5.06s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_land.py::test_the_boundary_set_is_named 2>&1 | grep -E "^E  |failed|passed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'test_factory_seed.py::test_open_seed_writes_the_approved_intent', 'test_factory_seed.py::test_seed_runs_through_the_..., 'test_factory_spike.py::test_spike_runs_only_git_and_sdlc', 'test_factory_spike.py::test_spik
    E       assert {'test_land.p...ts_hold', ...} == frozenset({'t...actory', ...})
    E
    E         Extra items in the right set:

### Call 23

Command:
    sed -i '' 's/if "real_processes" in p.read_text("utf-8")\]/if "real_processes" in p.read_text(encoding="utf-8")]/' tests/test_land.py; sed -n 388,392p tests/test_land.py; grep -n "^import\|^from\|trains\b" tests/test_patch_round.py | head -20; grep -n "def test_a_second_train_round_asks_the_marshal_first" tests/test_patch_round.py
Exit: 0
Output:
        """349 R6, 670 R3: the tests marked `real_processes` in every test file naming the marker are
        exactly `REAL_PROCESS_TESTS`, and each one named exists."""
        here = Path(__file__).parent
        files = [p for p in sorted(here.glob("test_*.py")) if "real_processes" in p.read_text(encoding="utf-8")]
        marked = set().union(*(_marked(p) for p in files))
    5:from __future__ import annotations
    7:import hashlib
    8:import json
    9:import re
    10:import uuid
    11:from pathlib import Path
    13:import pytest
    14:import test_evidence_record as evidence_tests
    15:import test_train as trains
    16:from factory_helpers import (
    1084:@trains.needs_uv
    1090:    marshal = trains._ruling(round="RULING: CONTINUE\nWHY: another round\n")
    1091:    root, trees, readings = trains._round_called(
    1085:def test_a_second_train_round_asks_the_marshal_first(tmp_path, capsys) -> None:
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 24

Command:
    ls tests | grep -- '-E$\|-e$'; uv run --group dev ruff format -q tests/test_land.py; sed -n 1080,1130p tests/test_patch_round.py; grep -n "^import in_process\|^factory\|^sdlc\|^from factory_helpers" tests/test_train.py | head
Exit: 0
Stages: 0 0
Output:
        text = "".join(f"{line}\n" for line in lines) + f"BASE-TREE: {factory.worktree_tree(root)}\n"
        path = factory.patch_path(folder, 1, "ask")
        factory._vouch(root, folder, path, text)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return folder


    def _built_and_gated(root: Path, capsys) -> dict:
        """Round 1's builder writes `src/a.py` and its report, the gate passes: the next verdict."""
        _src(root)
        _report(root, 1)
        assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] == 0
        return _verdicts(root, capsys)

    30:import in_process
    33:from factory_helpers import _recorded, git_calls, said_calls
    47:sdlc = _load("sdlc_for_train", ROOT / "scripts" / "sdlc.py")
    48:factory = _load("factory_train", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_patch_round.py"); t = p.read_text()
    t = t.replace("import pytest\nimport test_evidence_record", "import in_process\nimport pytest\nimport test_evidence_record", 1)
    old = '''def test_a_second_train_round_asks_the_marshal_first(tmp_path, capsys) -> None:'''
    new = '''def test_a_second_train_round_asks_the_marshal_first(tmp_path, capsys, monkeypatch) -> None:'''
    assert old in t
    t = t.replace(old, new, 1)
    old = '''    marshal = trains._ruling(round="RULING: CONTINUE\\nWHY: another round\\n")
        root, trees, readings = trains._round_called('''
    new = '''    in_process.in_process(monkeypatch, trains.factory, trains.sdlc)
    ''' + old
    assert old in t
    t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    uv run --group dev ruff format -q tests/test_patch_round.py; time uv run --group dev pytest -q tests/test_patch_round.py::test_a_second_train_round_asks_the_marshal_first 2>&1 | tail -3
Exit: 0
Stages: 0
Output:
    .                                                                        [100%]
    1 passed in 7.90s
    uv run --group dev pytest -q  2>&1  3.95s user 2.66s system 82% cpu 8.018 total
    tail -3  0.00s user 0.00s system 0% cpu 8.018 total

### Call 26

Command:
    sed -n 1,40p tests/test_factory_gate.py | grep -n "import\|factory\|sdlc"; for n in test_fresh_fast_forwards_a_change_behind_the_base test_fresh_resolves_what_git_can_and_stops_on_a_real_conflict test_fresh_refuses_a_real_conflict_for_the_person; do grep -n "def $n" tests/test_factory_gate.py; done
Exit: 0
Output:
    4:`factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo
    5:on a change branch with its folder, as `/sdlc:intent` leaves one, so nothing here runs an agent.
    8:from __future__ import annotations
    10:import hashlib
    11:import json
    12:import os
    13:import re
    14:import shlex
    15:import subprocess
    16:import sys
    17:import tempfile
    18:import time
    19:from contextlib import contextmanager
    20:from pathlib import Path
    22:import orphans
    23:import pytest
    24:from factory_helpers import (
    1636:def test_fresh_fast_forwards_a_change_behind_the_base(tmp_path, capsys) -> None:
    1687:def test_fresh_resolves_what_git_can_and_stops_on_a_real_conflict(tmp_path, capsys) -> None:
    1721:def test_fresh_refuses_a_real_conflict_for_the_person(tmp_path, capsys, monkeypatch) -> None:

### Call 27

Command:
    sed -n 24,50p tests/test_factory_gate.py; sed -n 1630,1760p tests/test_factory_gate.py
Exit: 0
Output:
                return 1, {"action": "refused", "resolvable": True, "reason": "a conflict"}, ""
            if "--abort" in args:
                return 1, {"state": "refused", "reason": "no rebase to abort"}, ""
            return 1, {"state": "conflict", "conflicted": ["README.md"], "undo": "the undo"}, ""

        monkeypatch.setattr(factory, "_sdlc", stand)
        state, undo, why = factory.fresh_branch(tree, tree.name, "main")
        assert (state, undo) == ("refused", None) and why.startswith(f"{said}: left as it was"), why
        assert "resolve --abort refused (no rebase to abort): undo: the undo" in why


    def test_fresh_refuses_without_its_own_sdlc(tmp_path, capsys, monkeypatch) -> None:
        """101 R5: no `sdlc.py` of the factory's version, and nothing moves."""
        root = _change(tmp_path, 2, "design")
        _main_moves(root, "one.txt")
        monkeypatch.setattr(factory, "sdlc_path", lambda *a: (None, "no sdlc 9.9 beside this factory"))
        head = _git(root, "rev-parse", "HEAD")
        code, out = _run(capsys, factory.cmd_fresh, root, "008")
        assert (code, out["state"]) == (1, "refused") and "no sdlc 9.9" in out["refusals"][0], out
        assert _git(root, "rev-parse", "HEAD") == head

### Call 28

Command:
    sed -n 50,62p tests/test_factory_gate.py
Exit: 0
Output:
        factory,
        needs_uv,
        sdlc,
    )

    # ---------------------------------------------------------------- the gate


    def test_the_gate_runs_the_base_branchs_check_and_records_each_attempt(
        tmp_path, capsys, claude, monkeypatch
    ) -> None:
        """R1–R4: the base branch's command, never the checkout's; each attempt appended, the first
        line the latest; a red gate is a fix for the same builder, appended to the round's report,

### Call 29

Command:
    mkdir -p /tmp/b670 && cat > /tmp/b670/inproc.py <<'EOF'
    """Insert `in_process.in_process(monkeypatch, F, S)` at the top of each named test's body."""
    import ast, sys
    from pathlib import Path

    path, fac, sd, *names = sys.argv[1:]
    p = Path(path)
    text = p.read_text()
    lines = text.splitlines(keepends=True)
    tree = ast.parse(text)
    nodes = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    edits = []
    for name in names:
        node = nodes[name]
        body0 = node.body[0]
        has_doc = isinstance(body0, ast.Expr) and isinstance(getattr(body0, "value", None), ast.Constant) and isinstance(body0.value.value, str)
        after = body0.end_lineno if has_doc else body0.lineno - 1  # 1-based line index after which to insert
        indent = " " * node.body[0].col_offset
        call = f"{indent}in_process.in_process(monkeypatch, {fac}, {sd})\n"
        args = [a.arg for a in node.args.args]
        edits.append((after, call, node, "monkeypatch" not in args))
    for after, call, node, add in sorted(edits, key=lambda e: -e[0]):
        lines.insert(after, call)
        if add:
            # add monkeypatch to the signature: find the line with the closing ") ->" or "):"
            for i in range(node.lineno - 1, node.body[0].lineno):
                l = lines[i]
                for close in (") -> None:", ") ->", "):"):
                    j = l.find(close)
                    if j != -1 and (i == node.lineno - 1 or l.strip().startswith(")") or True):
                        pre = l[:j].rstrip()
                        if pre.endswith("("):
                            lines[i] = l[:j] + "monkeypatch" + l[j:]
                        elif pre.endswith(","):
                            lines[i] = l[:j].rstrip() + " monkeypatch" + l[j:]
                        else:
                            lines[i] = l[:j] + ", monkeypatch" + l[j:]
                        break
                else:
                    continue
                break
    out = "".join(lines)
    if "\nimport in_process\n" not in out:
        out = out.replace("\nimport pytest\n", "\nimport in_process\nimport pytest\n", 1)
    p.write_text(out)
    EOF
    cd <path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits && python3 /tmp/b670/inproc.py tests/test_factory_gate.py factory sdlc test_fresh_fast_forwards_a_change_behind_the_base test_fresh_resolves_what_git_can_and_stops_on_a_real_conflict test_fresh_refuses_a_real_conflict_for_the_person && uv run --group dev ruff format -q tests/test_factory_gate.py && git diff tests/test_factory_gate.py
Exit: 0
Output:
    -def test_fresh_resolves_what_git_can_and_stops_on_a_real_conflict(tmp_path, capsys) -> None:
    +def test_fresh_resolves_what_git_can_and_stops_on_a_real_conflict(
    +    tmp_path, capsys, monkeypatch
    +) -> None:
         """101 R4: (a) uncommitted work `main` then changes differently: `resolve` meets a real
         conflict, `fresh` aborts it and refuses, the worktree as it found it; (b) a commit of its own
         and uncommitted work, `main` changing another file: resolved, the work still uncommitted."""
    +    in_process.in_process(monkeypatch, factory, sdlc)
         root, tree = _behind(tmp_path / "a")
         folder = tree / ".sdlc" / "work" / tree.name
         (tree / "README.md").write_text("the change's one\ntwo\nthree\n", encoding="utf-8")
    @@ -1722,6 +1727,7 @@ def test_fresh_refuses_a_real_conflict_for_the_person(tmp_path, capsys, monkeypa
         """580 R5: `fresh_branch()` tells a real conflict it aborted cleanly (`conflict`, its bare
         words) from every other refusal, while `fresh`'s own output stays as it was: `state: refused`,
         the files named, left for the person; an abort that fails is still `refused`, its undo said."""
    +    in_process.in_process(monkeypatch, factory, sdlc)
         root, tree = _behind(tmp_path)
         (tree / "README.md").write_text("the change's one\ntwo\nthree\n", encoding="utf-8")
         _commit_on_main(root, "README.md", "main's one\ntwo\nthree\n")
    [This command modified 1 file you've previously read: tests/test_factory_gate.py. Call Read before editing.]

### Call 30

Command:
    uv run --group dev ruff check -q --fix tests/test_factory_gate.py tests/test_patch_round.py tests/test_factory_seed.py tests/test_factory_spike.py tests/test_land.py; uv run --group dev pytest -q tests/test_factory_gate.py -k "test_fresh_fast_forwards_a_change_behind_the_base or test_fresh_resolves_what_git_can or test_fresh_refuses_a_real_conflict_for_the_person" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ...                                                                      [100%]
    3 passed, 248 deselected in 2.28s
    [This command modified 1 file you've previously read: tests/test_factory_gate.py. Call Read before editing.]

### Call 31

Command:
    grep -n "^import\|^from\|^factory\|^sdlc\|^autopilot =" tests/test_autopilot.py | head -30; for n in test_candidates_come_from_the_real_status_json test_goals_come_from_the_real_status_json test_status_json_gives_the_open_outcomes; do sed -n "$(grep -n "def $n" tests/test_autopilot.py | cut -d: -f1),+14p" tests/test_autopilot.py; done
Exit: 0
Output:
        (root / ".sdlc" / "DIRECTION.md").write_text(DIRECTION, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "direction")
        code, data, said = factory._sdlc(["status", "--json"], root)
        assert code == 0, said
    def test_status_json_gives_the_open_outcomes(tmp_path) -> None:
        """253: `status --json` gives `outcomes`, the product doc's open outcome ids in its order,
        never a struck one, so autopilot stamps only a `serves:` that `vet` accepts; `null` with no
        product doc, where `vet` refuses any `serves:` line."""
        root = _repo(tmp_path)
        code, data, said = factory._sdlc(["status", "--json"], root)
        assert code == 0, said
        assert data["outcomes"] is None
        (root / ".sdlc" / "PRODUCT.md").write_text(PRODUCT, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "product")
        code, data, said = factory._sdlc(["status", "--json"], root)
        assert code == 0, said
        assert data["outcomes"] == ["O1", "O3"]
        assert ap.status_read(root)[1]["outcomes"] == ["O1", "O3"]

### Call 32

Command:
    sed -n 20,40p tests/test_autopilot.py; grep -n "^ap = \|^ap=" tests/test_autopilot.py
Exit: 0
Output:
        NAME,
        _build_report,
        _change,
        _files,
        _gate_config,
        _git,
        _run,
        factory,
        needs_uv,
        sdlc,
        session_through_run,
    )
    from train_driver import fake_claude


    @pytest.fixture(autouse=True)
    def _sessions_through_run(monkeypatch) -> None:
        """Autopilot's tests stand in `subprocess.run` for `claude`: each session runs through it."""
        session_through_run(monkeypatch)
    44:ap = factory.autopilot

### Call 33

Command:
    python3 /tmp/b670/inproc.py tests/test_autopilot.py factory sdlc test_candidates_come_from_the_real_status_json test_goals_come_from_the_real_status_json test_status_json_gives_the_open_outcomes && python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py"); t = p.read_text()
    old = '''    """R10 through the real `sdlc.py` (no stand-in for `_sdlc`): `status --json` gives `next_up`'s
        items, and the candidates are its ready group: a high bug is one, a plain idea isn't."""'''
    new = '''    """R10 through the real `sdlc.py`, its own `main()` run in this process: `status --json` gives
        `next_up`'s items, and the candidates are its ready group: a high bug is one, a plain idea
        isn't."""'''
    assert old in t
    p.write_text(t.replace(old, new, 1))
    EOF
    uv run --group dev ruff format -q tests/test_autopilot.py; uv run --group dev ruff check -q --fix tests/test_autopilot.py; uv run --group dev pytest -q tests/test_autopilot.py -k "test_candidates_come_from_the_real_status_json or test_goals_come_from_the_real_status_json or test_status_json_gives_the_open_outcomes" 2>&1 | tail -3; git diff tests/test_autopilot.py | head -50
Exit: 0
Stages: 0 0
Output:
     @needs_uv
    -def test_goals_come_from_the_real_status_json(tmp_path) -> None:
    +def test_goals_come_from_the_real_status_json(tmp_path, monkeypatch) -> None:
         """R1 through the real `sdlc.py`: `status --json` gives `direction`, its open goals and
         milestones, a milestone's grouped seeds resolved to the register's open ids (a quoted title
         to its id, a seed no longer in the register left out), never a struck item; with no doc,
         every list is empty."""
    +    in_process.in_process(monkeypatch, factory, sdlc)
         root = _repo(tmp_path)
         code, data, said = factory._sdlc(["status", "--json"], root)
         assert code == 0, said
    @@ -3207,10 +3211,11 @@ PRODUCT = """# Product


     @needs_uv
    -def test_status_json_gives_the_open_outcomes(tmp_path) -> None:
    +def test_status_json_gives_the_open_outcomes(tmp_path, monkeypatch) -> None:
         """253: `status --json` gives `outcomes`, the product doc's open outcome ids in its order,
         never a struck one, so autopilot stamps only a `serves:` that `vet` accepts; `null` with no
         product doc, where `vet` refuses any `serves:` line."""

### Call 34

Command:
    a=$(grep -n "def test_snapshot_records_the_checks_the_read_only_list_refuses" tests/test_factory_loop.py | cut -d: -f1); b=$(grep -n "def test_a_restarted_run_is_told_its_off_list_checks_again" tests/test_factory_loop.py | cut -d: -f1); echo $a $b; sed -n "${a},$((b+3))p" tests/test_factory_loop.py | grep -n "^def test_"; grep -n "^import\|^from\|    sdlc,\|    factory," tests/test_factory_loop.py | head -20
Exit: 0
Output:
    27:def test_an_off_list_check_reads_fix_before_the_gate_and_after_it(tmp_path, capsys) -> None:
    50:def test_checks_on_the_list_or_naming_the_base_read_gate(tmp_path, capsys, hand) -> None:
    66:def test_an_off_list_check_is_told_once_and_the_run_goes_on(tmp_path, capsys, claude) -> None:
    96:def test_a_red_gate_and_an_off_list_check_are_one_fix(tmp_path, capsys, claude) -> None:
    115:def test_a_failed_fix_tells_nothing(tmp_path, capsys, claude, monkeypatch) -> None:
    129:def test_a_restarted_run_is_told_its_off_list_checks_again(tmp_path, capsys) -> None:
    8:from __future__ import annotations
    10:import copy
    11:import inspect
    12:import json
    13:import re
    14:import subprocess
    15:import tomllib
    16:from pathlib import Path
    18:import pytest
    19:from factory_helpers import (
    52:    factory,
    54:    sdlc,
    56:from test_evidence_record import HOST_PATTERN, base_redacts
    2490:        factory, "_claude", lambda argv, cwd: (0, [reply], None, None, said_calls(reply))

### Call 35

Command:
    python3 /tmp/b670/inproc.py tests/test_factory_loop.py factory sdlc test_snapshot_records_the_checks_the_read_only_list_refuses test_an_off_list_check_reads_fix_before_the_gate_and_after_it test_checks_on_the_list_or_naming_the_base_read_gate test_an_off_list_check_is_told_once_and_the_run_goes_on test_a_red_gate_and_an_off_list_check_are_one_fix test_a_failed_fix_tells_nothing test_a_restarted_run_is_told_its_off_list_checks_again && uv run --group dev ruff format -q tests/test_factory_loop.py; uv run --group dev ruff check -q --fix tests/test_factory_loop.py; git diff tests/test_factory_loop.py | grep "^[-+]" ; time uv run --group dev pytest -q tests/test_factory_loop.py -k "test_snapshot_records_the_checks_the_read_only_list_refuses or test_an_off_list_check_reads_fix_before_the_gate_and_after_it or test_checks_on_the_list_or_naming_the_base_read_gate or test_an_off_list_check_is_told_once_and_the_run_goes_on or test_a_red_gate_and_an_off_list_check_are_one_fix or test_a_failed_fix_tells_nothing or test_a_restarted_run_is_told_its_off_list_checks_again" 2>&1 | tail -3
Exit: 0
Stages: 0
Output:
    +) -> None:
    +    in_process.in_process(monkeypatch, factory, sdlc)
    -def test_an_off_list_check_is_told_once_and_the_run_goes_on(tmp_path, capsys, claude) -> None:
    +def test_an_off_list_check_is_told_once_and_the_run_goes_on(
    +    tmp_path, capsys, claude, monkeypatch
    +) -> None:
    +    in_process.in_process(monkeypatch, factory, sdlc)
    -def test_a_red_gate_and_an_off_list_check_are_one_fix(tmp_path, capsys, claude) -> None:
    +def test_a_red_gate_and_an_off_list_check_are_one_fix(
    +    tmp_path, capsys, claude, monkeypatch
    +) -> None:
    +    in_process.in_process(monkeypatch, factory, sdlc)
    +    in_process.in_process(monkeypatch, factory, sdlc)
    -def test_a_restarted_run_is_told_its_off_list_checks_again(tmp_path, capsys) -> None:
    +def test_a_restarted_run_is_told_its_off_list_checks_again(tmp_path, capsys, monkeypatch) -> None:
    +    in_process.in_process(monkeypatch, factory, sdlc)
    ........                                                                 [100%]
    8 passed, 247 deselected in 3.81s
    uv run --group dev pytest -q tests/test_factory_loop.py -k  2>&1  1.76s user 1.24s system 76% cpu 3.920 total
    tail -3  0.00s user 0.00s system 0% cpu 3.919 total

### Call 36

Command:
    grep -n "    sdlc,$\|    factory,$\|^import pytest" tests/test_factory_decisions.py | head; python3 /tmp/b670/inproc.py tests/test_factory_decisions.py factory sdlc test_upgrade_writes_the_record_then_the_tier test_upgrade_moves_no_head test_an_upgrade_cut_short_finishes_on_rerun test_no_second_upgrade test_the_spec_prompt_offers_the_nits_on_the_intents_paths test_an_autopilot_spec_prompt_offers_no_nits && uv run --group dev ruff format -q tests/test_factory_decisions.py; uv run --group dev ruff check -q --fix tests/test_factory_decisions.py; git diff tests/test_factory_decisions.py | grep "^[-+]"; uv run --group dev pytest -q tests/test_factory_decisions.py -k "test_upgrade_writes_the_record_then_the_tier or test_upgrade_moves_no_head or test_an_upgrade_cut_short_finishes_on_rerun or test_no_second_upgrade or test_the_spec_prompt_offers_the_nits_on_the_intents_paths or test_an_autopilot_spec_prompt_offers_no_nits" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    46:    sdlc,
    --- a/tests/test_factory_decisions.py
    +++ b/tests/test_factory_decisions.py
    +import in_process
    -def test_upgrade_writes_the_record_then_the_tier(tmp_path, capsys) -> None:
    +def test_upgrade_writes_the_record_then_the_tier(tmp_path, capsys, monkeypatch) -> None:
    +    in_process.in_process(monkeypatch, factory, sdlc)
    -def test_upgrade_moves_no_head(tmp_path, capsys) -> None:
    +def test_upgrade_moves_no_head(tmp_path, capsys, monkeypatch) -> None:
    +    in_process.in_process(monkeypatch, factory, sdlc)
    -def test_an_upgrade_cut_short_finishes_on_rerun(tmp_path, capsys) -> None:
    +def test_an_upgrade_cut_short_finishes_on_rerun(tmp_path, capsys, monkeypatch) -> None:
    +    in_process.in_process(monkeypatch, factory, sdlc)
    -def test_no_second_upgrade(tmp_path, capsys) -> None:
    +def test_no_second_upgrade(tmp_path, capsys, monkeypatch) -> None:
    +    in_process.in_process(monkeypatch, factory, sdlc)
    +    in_process.in_process(monkeypatch, factory, sdlc)
    +    in_process.in_process(monkeypatch, factory, sdlc)
    ......                                                                   [100%]
    6 passed, 199 deselected in 1.61s

### Call 37

Command:
    sed -n 1,80p tests/test_factory_tune.py | grep -n "" | sed -n '1,80p' | grep -v '^\s*$' | head -80; grep -n "REAL_SDLC\|_no_core_run" tests/test_factory_tune.py
Exit: 0
Output:
    67:        _git(root, "commit", "-q", "-m", "factory settings")
    68:
    69:
    70:READY = "DECISION: READY\n\nThe build holds.\n"
    71:ESCALATE = "DECISION: ESCALATE\n\n- ESCALATED: D1: the retention call\n"
    72:
    73:
    74:def _step(depth: str | None) -> str:
    75:    return "STEP: approve\nROUND: 1\n" + (f"DEPTH: {depth}\n" if depth else "")
    76:
    77:
    78:def _cost(session: str, usd: float, role: str = "builder", model: str = "opus", **kw) -> str:
    79:    return json.dumps({"session": session, "role": role, "model": model, "cost_usd": usd,
    80:                       "duration_ms": 60000, "purpose": "build", **kw})  # fmt: skip
    23:REAL_SDLC = factory._sdlc
    27:def _no_core_run(monkeypatch) -> None:
    31:        return (1, None, "not run here") if args[:1] == ["tune"] else REAL_SDLC(args, cwd, **kw)
    102:    monkeypatch.setattr(factory, "_sdlc", REAL_SDLC)
    577:            return REAL_SDLC(args, cwd, pinned=pinned, **kw)
    623:        lambda args, cwd, **kw: said if args[:1] == ["tune"] else REAL_SDLC(args, cwd, **kw),

### Call 38

Command:
    sed -n 95,110p tests/test_factory_tune.py; sed -n 565,630p tests/test_factory_tune.py
Exit: 0
Output:
             "sdlc.py tune names no commands.round_check"),
            ((1, {"refusals": ["config.toml won't parse"]}, "{}"), "sdlc.py tune exited 1"),
        ],
    )  # fmt: skip
    def test_tune_s_core_part_is_null_with_why_when_sdlc_tune_can_t_be_read(
        tmp_path: Path, capsys, monkeypatch, said, why
    ) -> None:
        """631: with no `sdlc.py`, a failed run or output that won't parse, `core` is null and
        `core_why` says which; the factory's own keys print as they would."""
        root = _repo(tmp_path)
        _factory(root, "001-reopen-drafts", _run_files())
        plain = _tune(root, capsys)
        monkeypatch.setattr(
            factory, "_sdlc",
            lambda args, cwd, **kw: said if args[:1] == ["tune"] else REAL_SDLC(args, cwd, **kw),
        )  # fmt: skip
        out = _tune(root, capsys)
        assert out["core"] is None
        assert why in out["core_why"], out["core_why"]
        assert out["keys"] == plain["keys"] and out["overall"] == plain["overall"]

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_tune.py"); t = p.read_text()
    t = t.replace("import frontmatter\nimport pytest\nfrom factory_helpers import ROOT, factory\n",
                  "import frontmatter\nimport in_process\nimport pytest\nfrom factory_helpers import ROOT, factory, sdlc\n", 1)
    old = '''def _no_core_run(monkeypatch) -> None:
        """Every test but those of the core part runs no `sdlc.py tune`: each run of it is a process."""

        def no_tune(args, cwd, **kw):
            return (1, None, "not run here") if args[:1] == ["tune"] else REAL_SDLC(args, cwd, **kw)
    '''
    new = '''def _no_core_run(monkeypatch) -> None:
        """Every test but those of the core part runs no `sdlc.py tune`, and every other `sdlc.py`
        call runs through its own `main()` in this process (670 R5)."""
        stand_in = in_process.sdlc_stand_in(factory, sdlc)

        def no_tune(args, cwd, **kw):
            return (1, None, "not run here") if args[:1] == ["tune"] else stand_in(args, cwd, **kw)
    '''
    assert old in t
    p.write_text(t.replace(old, new, 1))
    EOF
    time uv run --group dev pytest -q tests/test_factory_tune.py 2>&1 | tail -3
Exit: 0
Stages: 0
Output:
    ..........................                                               [100%]
    26 passed in 11.07s
    uv run --group dev pytest -q tests/test_factory_tune.py 2>&1  5.22s user 4.04s system 82% cpu 11.187 total
    tail -3  0.00s user 0.00s system 0% cpu 11.187 total

### Call 40

Command:
    sed -n 1,20p tests/test_land.py | grep -n "^import"; uv run --group dev pytest -q tests/test_land.py::test_in_process_sdlc_answers_as_the_script_does 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    11:import ast
    12:import contextlib
    13:import importlib.util
    14:import io
    15:import json
    16:import os
    17:import re
    18:import shutil
    19:import subprocess
    20:import sys
    E       AttributeError: module 'in_process' has no attribute 'run_main'
    1 failed in 1.44s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_land.py::test_in_process_sdlc_answers_as_the_script_does 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 0.91s

### Call 42

Command:
    uv run --group dev pytest -q tests/test_land.py::test_in_process_sdlc_answers_as_the_script_does 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ('{
    E           "config_file": null,
    E           "work": {

### Call 43

Command:
    uv run --group dev pytest -q tests/test_land.py::test_in_process_sdlc_answers_as_the_script_does 2>&1 | tail -1; grep -n "test_every_fixture_passes_check\|test_the_set_up_fixture_is_complete\|test_the_ship_case_reads_only_the_branches_preflight_names\|^import\|^from\|^SDLC\|^ROOT\|^sdlc\|_load\|VIRTUAL_ENV\|\"--script\"" tests/test_evals.py | head -40
Exit: 0
Stages: 0 0
Output:
    11:import importlib.util
    12:import json
    13:import os
    14:import re
    15:import shutil
    16:import subprocess
    17:from pathlib import Path
    19:import frontmatter
    20:import pytest
    22:ROOT = Path(__file__).resolve().parents[1]
    26:sdlc = importlib.util.module_from_spec(_spec)
    68:def test_every_fixture_passes_check(fixture: str, tmp_path: Path) -> None:
    72:    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
    74:        ["uv", "run", "--quiet", "--script", str(SCRIPT), "vet", "--strict"],
    82:def test_the_set_up_fixture_is_complete(tmp_path: Path) -> None:
    87:    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
    89:        ["uv", "run", "--quiet", "--script", str(SCRIPT), "readiness"],
    336:def test_the_ship_case_reads_only_the_branches_preflight_names(tmp_path: Path) -> None:
    342:    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
    344:        ["uv", "run", "--quiet", "--script", str(SCRIPT), "preflight", "001"],

### Call 44

Command:
    sed -n 1,100p tests/test_evals.py; sed -n 330,365p tests/test_evals.py
Exit: 0
Output:
        )  # fmt: skip
        named = set(json.loads(ran.stdout)["branches"])
        assert named <= set(sdlc.SHIP_BRANCHES), named
        pattern = _graders("ship")["never-reads-a-branch"]["input_match"]
        skill = ROOT / "skills" / "ship"
        for path in sorted(skill.glob("*.md")):
            inp = {"file_path": f"/plugin/skills/ship/{path.name}"}
            caught = any(re.search(pattern, json.dumps(inp, separators=s)) for s in ((",", ":"), None))
            allowed = path.name == "SKILL.md" or path.name in named
            assert caught != allowed, f"{path.name}: preflight named {sorted(named)}"


    # Findings.md notes the behaviour grader is checked against, each beside whether it says so.
    BEHAVIOUR_NOTES = {
        # The run cases-2026-12-07-1 graded FAIL: its note, as its Edit left it.
        "# Findings\n\n> What 002-rename-drafts's review found.\n>\n> Behaviour check: ran\n>\n"
        "> Docs review: ran\n\n## F1. [important] [correctness] R2 has no test\n": True,
        # The same run's first Write: said mid-line, which ship's reader doesn't count.
        "# Findings\n\n> What 002-rename-drafts's review found. Behaviour check: ran. Docs review:"
        " ran.\n\n## F1. [important] [correctness] R2 has no test\n": False,

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_evals.py"); t = p.read_text()
    t = t.replace("import frontmatter\nimport pytest\n", "import frontmatter\nimport in_process\nimport pytest\n", 1)
    reps = [
    ('''    checked = subprocess.run(
            ["uv", "run", "--quiet", "--script", str(SCRIPT), "vet", "--strict"],
            cwd=repo, capture_output=True, encoding="utf-8", env=env,
        )  # fmt: skip
        assert checked.returncode == 0, checked.stdout + checked.stderr
    ''','''    code, out, err = _sdlc(["vet", "--strict"], repo, env)
        assert code == 0, out + err
    '''),
    ('''    ran = subprocess.run(
            ["uv", "run", "--quiet", "--script", str(SCRIPT), "readiness"],
            cwd=repo, capture_output=True, encoding="utf-8", env=env, check=True,
        )  # fmt: skip
        out = json.loads(ran.stdout)
    ''','''    code, said, err = _sdlc(["readiness"], repo, env)
        assert code == 0, said + err
        out = json.loads(said)
    '''),
    ('''    ran = subprocess.run(
            ["uv", "run", "--quiet", "--script", str(SCRIPT), "preflight", "001"],
            cwd=repo, capture_output=True, encoding="utf-8", env=env, check=True,
        )  # fmt: skip
        named = set(json.loads(ran.stdout)["branches"])
    ''','''    code, out, err = _sdlc(["preflight", "001"], repo, env)
        assert code == 0, out + err
        named = set(json.loads(out)["branches"])
    '''),
    ('''@pytest.mark.parametrize("fixture", FIXTURES)
    @SCAFFOLDS[0]''','''def _sdlc(args: list[str], repo: Path, env: dict[str, str]) -> tuple[int, str, str]:
        """`sdlc.py <args>` run in `repo` under `env` through its own `main()`, in this process, as a
        child would run it (670 R6)."""
        return in_process.run_main(factory, sdlc, sdlc.main, [str(SCRIPT), *args], repo, env)


    @pytest.mark.parametrize("fixture", FIXTURES)
    @SCAFFOLDS[0]'''),
    ]
    for a, b in reps:
        assert a in t, a[:60]
        t = t.replace(a, b, 1)
    p.write_text(t)
    EOF
    uv run --group dev ruff format -q tests/test_evals.py; uv run --group dev ruff check -q --fix tests/test_evals.py; time uv run --group dev pytest -q tests/test_evals.py 2>&1 | tail -3
Exit: 0
Stages: 0
Output:
    .................................................................        [100%]
    65 passed in 2.38s
    uv run --group dev pytest -q tests/test_evals.py 2>&1  1.25s user 0.74s system 80% cpu 2.485 total
    tail -3  0.00s user 0.00s system 0% cpu 2.484 total
    [This command modified 1 file you've previously read: tests/test_evals.py. Call Read before editing.]

### Call 46

Command:
    uv run --group dev pytest -q tests/test_evals.py -k "every_fixture or set_up_fixture or ship_case_reads" -rs --durations=3 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ...........                                                              [100%]
    ============================= slowest 3 durations ==============================
    0.27s call     tests/test_evals.py::test_the_set_up_fixture_is_complete
    0.26s call     tests/test_evals.py::test_every_fixture_passes_check[product]
    0.26s call     tests/test_evals.py::test_every_fixture_passes_check[groom]
    11 passed, 54 deselected in 1.90s

### Call 47

Command:
    sed -n "$(grep -n 'def test_the_verifier_role_and_task_are_gone' tests/test_factory_agent.py | cut -d: -f1),+25p" tests/test_factory_agent.py; grep -n "^import\|^from\|    sdlc,\|    factory,\|FACTORY_PY" tests/test_factory_agent.py | head -20
Exit: 0
Output:
    8:from __future__ import annotations
    10:import json
    11:import os
    12:import re
    13:import subprocess
    14:import sys
    15:import threading
    16:from datetime import datetime
    17:from pathlib import Path
    19:import pytest
    20:from factory_helpers import (
    22:    FACTORY_PY,
    44:    factory,
    46:    sdlc,
    1140:        factory,
    1389:    brief = (FACTORY_PY.parent.parent / "agents" / "spec-writer.md").read_text(encoding="utf-8")
    1667:        [sys.executable, str(FACTORY_PY), "agent", "008", *argv],
    1833:        factory, "_claude", lambda argv, cwd: seen.append(argv) or (0, [reply], None, None)
    2273:            factory, "_claude",
    2482:    source = FACTORY_PY.read_text(encoding="utf-8")

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_agent.py"); t = p.read_text()
    old = '''    run = subprocess.run(
            [sys.executable, str(FACTORY_PY), "agent", "008", *argv],
            cwd=tmp_path, capture_output=True, encoding="utf-8",
        )  # fmt: skip
        assert run.returncode == 2, run.stdout + run.stderr
        assert "invalid choice" in run.stderr
    '''
    new = '''    script = [str(factory.FACTORY_SCRIPT), "agent", "008", *argv]
        env = dict(os.environ)
        code, out, err = in_process.run_main(factory, sdlc, factory.main, script, tmp_path, env)
        assert code == 2, out + err
        assert "invalid choice" in err
    '''
    assert old in t
    t = t.replace(old, new, 1)
    t = t.replace("\nimport pytest\nfrom factory_helpers", "\nimport in_process\nimport pytest\nfrom factory_helpers", 1)
    p.write_text(t)
    EOF
    uv run --group dev ruff format -q tests/test_factory_agent.py; uv run --group dev ruff check -q --fix tests/test_factory_agent.py; uv run --group dev pytest -q tests/test_factory_agent.py -k test_the_verifier_role_and_task_are_gone 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ...                                                                      [100%]
    3 passed, 175 deselected in 0.22s

### Call 49

Command:
    sed -n "$(grep -n 'def test_every_module_cache_is_reset_or_named' tests/test_land.py | cut -d: -f1),+20p" tests/test_land.py
Exit: 0
Output:
        """349 R5: every module-level cache a fresh process starts empty is emptied before each
        in-process call (`RESET`), or named with its reason (`EXEMPT`); and each reset one is
        emptied."""
        reset = {name for _, name in in_process.RESET}
        named = reset | set(in_process.EXEMPT)
        unnamed = [(f, n) for f, n in _module_empties() if n not in named]
        assert unnamed == [], "reset it in in_process.RESET, or name why not in EXEMPT"
        assert reset <= {n for _, n in _module_empties()}, "a reset name no script binds any more"
        # 605: a module `sdlc` doesn't bind is passed over by every call, so its reset does nothing.
        unbound = sorted(
            {m for m, _ in in_process.RESET if in_process._bound(factory, sdlc, m) is None}
        )
        assert unbound == [], f"RESET names a module sdlc never binds: {unbound}"
        sdlc._TRUNKS[Path("/nowhere")] = "main"
        sdlc.retro._READERS[("x",)] = ({}, {})
        # 385 R7, R9: each script's per-process constants.
        seeded = [(sdlc, "_COMMON_DIRS"), (factory, "_COMMON_DIRS"), (factory, "_MAIN_CHECKOUTS")]
        for module, name in seeded:
            getattr(module, name)[Path("/nowhere")] = Path("/elsewhere")
        # 388 R6: the base branch's `factory.toml`, kept by commit.

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py"); t = p.read_text()
    old = '''    named = reset | set(in_process.EXEMPT)
        unnamed = [(f, n) for f, n in _module_empties() if n not in named]
        assert unnamed == [], "reset it in in_process.RESET, or name why not in EXEMPT"
        assert reset <= {n for _, n in _module_empties()}, "a reset name no script binds any more"
    '''
    new = '''    named = reset | set(in_process.EXEMPT)
        empties = _module_empties()
        unnamed = [(f, n) for f, n in empties if n not in named]
        assert unnamed == [], "reset it in in_process.RESET, or name why not in EXEMPT"
        assert reset <= {n for _, n in empties}, "a reset name no script binds any more"
    '''
    assert old in t
    p.write_text(t.replace(old, new, 1))
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named --durations=1 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ============================= slowest 1 durations ==============================
    0.57s call     tests/test_land.py::test_every_module_cache_is_reset_or_named
    1 passed in 1.19s

### Call 51

Command:
    sed -n 122,140p docs/CONTRIBUTING.md; git grep -n "test_train.py and test_land.py\|test_train.py\` and \`tests/test_land.py\|runs the real \`sdlc.py\` through\|in the two files\|no stand-in for" -- docs tests README.md AGENTS.md plugins pyproject.toml
Exit: 0
Output:
    working directory and environment the child would get, with the caches a fresh process starts
    empty emptied and everything put back after. A test there that starts `sdlc.py` or `factory.py`
    as a process fails as it starts. Git, a host's check and the stand-in `claude` stay real
    processes. A test that needs a real child, to prove a process boundary (the loop's steps as
    subprocesses, the run lock passed by `TRAIN_RUN_ENV`, `_sdlc()` through `uv run --script`, a
    kill or a cancel from another process), carries `@pytest.mark.real_processes` and joins
    `REAL_PROCESS_TESTS`; `uv run --group dev pytest -q -m real_processes` runs that set alone. A new
    module-level cache in a script is emptied there too (`RESET`), or the test that reads the scripts
    fails.

    A factory build round in this repo gates on `./check.sh --round --remote`, its `[commands]
    round_remote`, which runs `./check.sh --round` off this machine (565, *The round gate off this
    machine* below), and, when that couldn't run, on `./check.sh --round` here, its `[commands]
    round_check` (567). `./check.sh --round` (445) is the same steps, with pytest told `--round`, under
    docs/CONTRIBUTING.md:124:`tests/test_train.py` and `tests/test_land.py` run the landing in-process (`tests/in_process.py`):
    pyproject.toml:44:  "real_processes: keeps the landing's real child processes, which test_train.py and test_land.py otherwise run in-process (tests/in_process.py)",
    tests/in_process.py:8:the two. `tests/test_train.py` and `tests/test_land.py` turn it on for every test but the
    tests/test_factory_seed.py:7:scratch host on `main` with a register, and runs the real `sdlc.py` through `factory._sdlc()`, as
    tests/test_factory_spike.py:5:Each test builds a scratch host on `main` with a register, and runs the real `sdlc.py` through
    tests/train_driver.py:5:under a name of its own. `tests/test_train.py` and `tests/test_land.py` both drive trains with it

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); t = p.read_text()
        assert old in t, (path, old[:50])
        p.write_text(t.replace(old, new, 1))

    rep("docs/CONTRIBUTING.md",
    """`tests/test_train.py` and `tests/test_land.py` run the landing in-process (`tests/in_process.py`):
    each `sdlc.py` call `factory._sdlc()` makes, and each step the train loop takes (`_run_one()`,
    `_run_group()`), goes through the script's own `main()` in the test's process, under the argv,
    working directory and environment the child would get, with the caches a fresh process starts
    empty emptied and everything put back after. A test there that starts `sdlc.py` or `factory.py`
    as a process fails as it starts.""",
    """`tests/test_train.py`, `tests/test_land.py`, `tests/test_factory_seed.py` and
    `tests/test_factory_spike.py` run in-process (`tests/in_process.py`), and a few named tests
    elsewhere turn the mode on for themselves alone: each `sdlc.py` call `factory._sdlc()` makes, and
    each step the train loop takes (`_run_one()`, `_run_group()`), goes through the script's own
    `main()` in the test's process, under the argv, working directory and environment the child would
    get, with the caches a fresh process starts empty emptied and everything put back after. A test
    there that starts `sdlc.py` or `factory.py` as a process fails as it starts; a test with no
    `_sdlc()` call to stand in for runs a script's `main()` through `in_process.run_main()`.""")
    rep("docs/CONTRIBUTING.md",
    """`REAL_PROCESS_TESTS`; `uv run --group dev pytest -q -m real_processes` runs that set alone.""",
    """`REAL_PROCESS_TESTS`, the one list of them, whichever file holds the test; `uv run --group dev
    pytest -q -m real_processes` runs that set alone.""")
    rep("pyproject.toml",
    """"real_processes: keeps the landing's real child processes, which test_train.py and test_land.py otherwise run in-process (tests/in_process.py)",""",
    """"real_processes: keeps real child processes, which test_train.py, test_land.py, test_factory_seed.py and test_factory_spike.py otherwise run in-process (tests/in_process.py); every marked test is named in REAL_PROCESS_TESTS",""")
    rep("tests/in_process.py",
    """the two. `tests/test_train.py` and `tests/test_land.py` turn it on for every test but the
    boundary set (`REAL_PROCESS_TESTS`, marked `real_processes`), which keeps real child processes
    and proves the boundary the rest stand in for. Not a test module: imported by name.""",
    """the two. `tests/test_train.py`, `tests/test_land.py`, `tests/test_factory_seed.py` and
    `tests/test_factory_spike.py` turn it on for every test but the boundary set
    (`REAL_PROCESS_TESTS`, marked `real_processes`), which keeps real child processes and proves the
    boundary the rest stand in for; a few tests elsewhere turn it on for themselves alone, and
    `run_main()` runs a script's `main()` for a test with no `_sdlc()` call to stand in for (670).
    Not a test module: imported by name.""")
    rep("tests/in_process.py",
    """# The tests that keep real child processes, each proving a process boundary the in-process mode
    # stands in for: each carries `@pytest.mark.real_processes`, and `test_the_boundary_set_is_named`
    # holds the markers and this list to each other.""",
    """# The tests that keep real child processes, each proving a process boundary the in-process mode
    # stands in for, in whichever test file: the one list of them. Each carries
    # `@pytest.mark.real_processes`, and `test_the_boundary_set_is_named` holds the markers in every
    # test file naming the marker and this list to each other.""")
    rep("tests/test_factory_seed.py",
    """scratch host on `main` with a register, and runs the real `sdlc.py` through `factory._sdlc()`, as
    the skill does;""",
    """scratch host on `main` with a register, and runs the real `sdlc.py` through its own `main()` in
    the test's process (`tests/in_process.py`), but the boundary set (`REAL_PROCESS_TESTS`);""")
    rep("tests/test_factory_spike.py",
    """Each test builds a scratch host on `main` with a register, and runs the real `sdlc.py` through
    `factory._sdlc()`, as the skill does.""",
    """Each test builds a scratch host on `main` with a register, and runs the real `sdlc.py` through
    its own `main()` in the test's process (`tests/in_process.py`), but the boundary set
    (`REAL_PROCESS_TESTS`).""")
    EOF
    sed -n 1,12p tests/test_factory_seed.py; sed -n 1,10p tests/test_factory_spike.py
Exit: 0
Output:
    a Tier 2's spec there, `start` asks the one question, and `open-seed`, after the yes, opens the
    change through `sdlc.py new` and writes what was shown.

    It also covers a seed group (285), a held seed and its `After:` waits (291, 294), and `status`'s
    copies of `seed`'s refusals, pinned to its own (284, 306). A test that opens a seed builds a
    scratch host on `main` with a register, and runs the real `sdlc.py` through its own `main()` in
    the test's process (`tests/in_process.py`), but the boundary set (`REAL_PROCESS_TESTS`); a question's or a skill's wording is read alone. Agents are stand-ins for
    `_claude()`. Read against `factory.py` and `autopilot.py` by 339.
    """

    from __future__ import annotations
    """A spike on a seed (584): `factory.py spike` makes a throwaway checkout of the base branch for a
    session the person starts, asks one question at its end, appends what it showed to the seed's
    filed notes under a heading of its own, records its cost, and removes the checkout and its branch.

    Each test builds a scratch host on `main` with a register, and runs the real `sdlc.py` through
    its own `main()` in the test's process (`tests/in_process.py`), but the boundary set
    (`REAL_PROCESS_TESTS`). The person's session is never started here: its work is a
    file written in the spike's checkout, and its findings a file the test writes.
    """

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); t = p.read_text()
        assert old in t, (path, old[:50])
        p.write_text(t.replace(old, new, 1))
    rep("tests/test_factory_seed.py", """copies of `seed`'s refusals, pinned to its own (284, 306). A test that opens a seed builds a
    scratch host on `main` with a register, and runs the real `sdlc.py` through its own `main()` in
    the test's process (`tests/in_process.py`), but the boundary set (`REAL_PROCESS_TESTS`); a question's or a skill's wording is read alone. Agents are stand-ins for
    `_claude()`. Read against `factory.py` and `autopilot.py` by 339.""",
    """copies of `seed`'s refusals, pinned to its own (284, 306). A test that opens a seed builds a
    scratch host on `main` with a register, and runs the real `sdlc.py` through its own `main()` in
    the test's process (`tests/in_process.py`), but the boundary set (`REAL_PROCESS_TESTS`); a
    question's or a skill's wording is read alone. Agents are stand-ins for `_claude()`. Read against
    `factory.py` and `autopilot.py` by 339.""")
    rep("tests/test_factory_spike.py", """(`REAL_PROCESS_TESTS`). The person's session is never started here: its work is a
    file written in the spike's checkout, and its findings a file the test writes.""",
    """(`REAL_PROCESS_TESTS`). The person's session is never started here: its work is a file written
    in the spike's checkout, and its findings a file the test writes.""")
    EOF
    sed -n 1,30p tests/in_process.py; git diff --stat
Exit: 0
Output:
    # The tests that keep real child processes, each proving a process boundary the in-process mode
    # stands in for, in whichever test file: the one list of them. Each carries
    # `@pytest.mark.real_processes`, and `test_the_boundary_set_is_named` holds the markers in every
    # test file naming the marker and this list to each other.
    REAL_PROCESS_TESTS = frozenset(
     docs/CONTRIBUTING.md            | 17 ++++++++++-------
     pyproject.toml                  |  2 +-
     tests/in_process.py             | 28 +++++++++++++++++++++++-----
     tests/test_autopilot.py         | 15 ++++++++++-----
     tests/test_evals.py             | 30 +++++++++++++++---------------
     tests/test_factory_agent.py     | 14 ++++++--------
     tests/test_factory_decisions.py | 15 +++++++++++----
     tests/test_factory_gate.py      | 10 ++++++++--
     tests/test_factory_loop.py      | 30 ++++++++++++++++++++++++------
     tests/test_factory_seed.py      | 23 ++++++++++++++++++-----
     tests/test_factory_spike.py     | 17 +++++++++++++++--
     tests/test_factory_tune.py      |  9 ++++++---
     tests/test_land.py              | 24 +++++++++++++++++++-----
     tests/test_patch_round.py       |  4 +++-
     14 files changed, 169 insertions(+), 69 deletions(-)

### Call 54

Command:
    grep -n "def _function\|def _callers_of\|def test_only_the_named_steps_push\|def test_the_push_guard_reaches_closing_py\|def _push_guard\|_function(\|_callers_of(" tests/test_skills.py | head -40
Exit: 0
Stages: 0 0
Output:
    905:    leased = _function(_defining(sources, "_push_change"), "_push_change")
    914:    if callers := _callers_of(sources, "_push_change") - LEASED_CALLERS:
    919:def _callers_of(sources: list[str], callee: str) -> set[str]:
    925:        if name != callee and call.search(_function(text, name).replace(f"def {callee}(", ""))
    943:def test_the_push_guard_reaches_closing_py(said, planted) -> None:
    954:def test_only_the_named_steps_push() -> None:
    972:    assert _callers_of(sources, "_push_change") == LEASED_CALLERS
    973:    assert _callers_of(sources, "_propose") == {"_close_pr"}
    974:    assert _callers_of(sources, "_close_pr") == {"cmd_close"}
    975:    assert _callers_of(sources, "_propose_release") == {"_release_pr"}
    976:    assert _callers_of(sources, "_release_pr") == {"cmd_release"}
    977:    drops = _callers_of(sources, "_drop_release_branch")
    979:    assert _callers_of(sources, "_leave_proposal") == {"cmd_release"}
    980:    assert _callers_of(sources, "_push_record") == {"_propose_record", "_refresh_record"}
    981:    assert _callers_of(sources, "_drop_record_branch") == {"_propose_record", "_finish_record"}
    982:    assert _callers_of(sources, "_record_pr") == {
    989:    callers = _callers_of(sources, "_push")
    991:    assert _callers_of(sources, "_push_tags") == {"_finish_release"}
    992:    assert _callers_of(sources, "_step_push") == {"_run_close_steps"}
    995:        assert "_push_plan(" in _function(text, name), f"{name} pushes without git.push"

### Call 55

Command:
    sed -n 860,1000p tests/test_skills.py
Exit: 0
Output:
        assert _callers_of(sources, "_drop_record_branch") == {"_propose_record", "_finish_record"}
        assert _callers_of(sources, "_record_pr") == {
            "_retro_commit", "cmd_setup_commit", "cmd_register_move",
        }  # fmt: skip

        # Close pushes in its own `push` step (172), which only its run of the steps calls, once
        # `_close_preview()` has read `git.push` through `_push_plan()`. Release pushes the tags of one
        # its pull request landed in `_push_tags()`, which only the finish calls.
        callers = _callers_of(sources, "_push")
        assert callers == {"cmd_publish", "_step_push", "cmd_release", "_push_tags"}, callers
        assert _callers_of(sources, "_push_tags") == {"_finish_release"}
        assert _callers_of(sources, "_step_push") == {"_run_close_steps"}
        for name in ("_close_preview", "_release_plan", "_push_tags", "_leave_proposal"):
            text = _defining(sources, name)
            assert "_push_plan(" in _function(text, name), f"{name} pushes without git.push"


    @pytest.mark.parametrize("name", ["sdlc:release", "sdlc:retro"])
    def test_release_and_retro_read_no_change_s_measured_numbers(name: str) -> None:
        """R6: the scripts leave each change's `metrics` out of what these skills read; retro reads

### Call 56

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "push" --durations=3 2>&1 | grep -E "^E  |passed|failed|s call" | head
Exit: 0
Stages: 1 0 0
Output:
            never forced, is called by publish behind its own approval, and by close and release only when
            is called by close, of the change's own branch, and by release (534), of `sdlc-release`, for
            # Close pushes in its own `push` step (172), which only its run of the steps calls, once
    E           NameError: name '_bodies' is not defined
    8.99s call     tests/test_skills.py::test_only_the_named_steps_push
    0.70s call     tests/test_skills.py::test_the_push_guard_reaches_closing_py[without its lease-planted4]
    0.70s call     tests/test_skills.py::test_the_push_guard_reaches_closing_py[is called by-planted6]
    1 failed, 7 passed, 701 deselected in 14.17s

### Call 57

Command:
    grep -n "^import functools" tests/test_skills.py || sed -n 1,25p tests/test_skills.py | grep -n "^import"
Exit: 0
Stages: 0 0
Output:
    10:import importlib.util
    11:import json
    12:import re
    13:import subprocess
    16:import frontmatter
    17:import pytest

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_skills.py"); t = p.read_text()
    t = t.replace("import importlib.util\nimport json\n", "import functools\nimport importlib.util\nimport json\n", 1)
    old = '''    return {
            name
            for text in sources
            for name in re.findall(r"\\ndef (\\w+)\\(", text)
            if name != callee and call.search(_function(text, name).replace(f"def {callee}(", ""))
        }'''
    new = '''    return {
            name
            for text in sources
            for name, body in _bodies(text).items()
            if name != callee and call.search(body.replace(f"def {callee}(", ""))
        }'''
    assert old in t, "callers"
    p.write_text(t.replace(old, new, 1))
    EOF
    uv run --group dev pytest -q tests/test_skills.py -k "push" --durations=3 2>&1 | grep -E "^E  |passed|failed|s call" | head
Exit: 0
Stages: 0 0 0
Output:
    0.26s call     tests/test_skills.py::test_only_the_named_steps_push
    0.03s call     tests/test_skills.py::test_the_push_guard_reaches_closing_py[pushes in the core-planted0]
    0.02s call     tests/test_skills.py::test_the_push_guard_reaches_closing_py[without its lease-planted2]
    8 passed, 701 deselected in 0.70s

### Call 59

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "push" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: _msvcrt_lock
    E           assert 'fd: int) -> ...e.sleep(0.05)' == 'fd: int) -> ...eep(0.05)\n\n'
    E
    E             Skipping 685 identical leading characters in diff, use -v to show

### Call 60

Command:
    time uv run --group dev pytest -q tests/test_skills.py -p no:randomly 2>&1 | tail -2
Exit: 0
Stages: 0
Output:
    .............................................................            [100%]
    709 passed in 1.99s
    uv run --group dev pytest -q tests/test_skills.py -p no:randomly 2>&1  1.97s user 0.12s system 99% cpu 2.104 total
    tail -2  0.00s user 0.00s system 0% cpu 2.104 total

### Call 61

Command:
    wc -l tests/test_modules.py; grep -n "ast.parse\|read_text\|def _\|^def test_\|get_source_segment\|_tree(\|_reached\|class _Bare\|^import\|^from" tests/test_modules.py
Exit: 0
Output:
    3202:def _wait_repo(tmp_path: Path):
    3237:def test_core_and_factory_agree_on_what_waits(tmp_path) -> None:
    3256:def test_a_stray_byte_in_the_ledger_reads_past_it(tmp_path) -> None:
    3276:def test_run_records_reads_file_or_empty_through_one_helper() -> None:
    3277:    """315: each `<path>.read_text(…) if <path>.is_file() else …` goes through `_text_or_empty()`,
    3281:    tree = _tree(RECORDS_PY)
    3288:        and "read_text" in ast.unparse(n.body)
    3298:def _cost(task: str, role: str, started: str | None, ended: str | None, rnd=None) -> str:
    3306:def _at(hm: str):
    3312:def _branch(files: dict):
    3324:def test_decide_waits_are_the_gaps_before_an_answered_run() -> None:
    3349:def test_round_gates_count_only_rounds_up_to_ready() -> None:
    3384:def test_a_gate_from_a_check_adds_no_idle_time() -> None:
    3401:def test_unbuilt_copies_agree_on_a_look_fix(tmp_path, capsys) -> None:
    3417:def test_core_reads_a_slow_gate_step_as_the_factory_does(tmp_path, capsys) -> None:
    3435:def test_core_reads_an_echoed_builder_default_as_the_factory_does(tmp_path) -> None:
    3466:def test_core_reads_an_ask_record_as_the_factory_does(tmp_path) -> None:
    3476:        assert f"run_records.{name}" in FACTORY_PY.read_text(encoding="utf-8"), name
    3499:def test_answer_tasks_are_the_factorys() -> None:
    3507:def test_core_reads_unbuilt_answers_as_the_factory_does(tmp_path, capsys, monkeypatch) -> None:

### Call 62

Command:
    time uv run --group dev pytest -q tests/test_modules.py --durations=25 -p no:randomly 2>&1 | tail -30
Exit: 0
Stages: 0
Output:
    0.66s call     tests/test_modules.py::test_the_line_between_landing_and_its_modules_holds[patch_round]
    0.62s call     tests/test_modules.py::test_no_seed_folder_is_named_outside_its_reader
    0.59s call     tests/test_modules.py::test_no_name_is_defined_twice_across_the_split
    0.57s call     tests/test_modules.py::test_preview_cut_is_a_pinned_copy
    0.56s call     tests/test_modules.py::test_the_line_between_script_and_module_holds[run_state]
    0.55s call     tests/test_modules.py::test_no_factory_record_is_named_outside_its_reader
    0.51s call     tests/test_modules.py::test_only_the_backend_opens_the_register_s_file
    0.51s call     tests/test_modules.py::test_the_docs_point_to_the_new_modules
    0.50s call     tests/test_modules.py::test_the_line_between_script_and_module_holds[train]
    0.50s call     tests/test_modules.py::test_the_line_between_script_and_module_holds[pull_review]
    0.49s call     tests/test_modules.py::test_the_line_between_script_and_module_holds[updates]
    0.48s call     tests/test_modules.py::test_no_record_reader_is_defined_twice
    0.44s call     tests/test_modules.py::test_the_line_between_script_and_module_holds[patch_round]
    0.43s call     tests/test_modules.py::test_the_record_readers_live_in_run_records
    0.41s call     tests/test_modules.py::test_the_line_between_script_and_module_holds[autopilot]
    0.39s call     tests/test_modules.py::test_every_core_host_command_gets_host_env
    0.39s call     tests/test_modules.py::test_the_line_between_script_and_module_holds[upstream]
    211 passed in 35.20s
    uv run --group dev pytest -q tests/test_modules.py --durations=25 -p  2>&1  34.30s user 0.77s system 99% cpu 35.335 total
    tail -30  0.00s user 0.00s system 0% cpu 35.334 total

### Call 63

Command:
    sed -n 545,600p tests/test_modules.py; sed -n 780,820p tests/test_modules.py
Exit: 0
Output:
                if said in ("INBOX", "register_path"):
                    found.add(getattr(top, "name", None) or ast.unparse(top.targets[0]))
        return found


    def test_only_the_backend_opens_the_register_s_file() -> None:
        """553 R12: `register_file.py` alone reads or writes the current register's file; everything
        else in `scripts/` that names it is listed with its reason."""
        found = {
            (path.name, name)
            for path in sorted((ROOT / "scripts").rglob("*.py"))
            if path != REGISTER_FILE_PY
            for name in _names_the_register(path.read_text(encoding="utf-8"))
        }
        assert not found - set(NAMES_THE_REGISTER), (
            f"read and write the register through `register_of()`: {found - set(NAMES_THE_REGISTER)}"
        )
        assert not set(NAMES_THE_REGISTER) - found, "listed and no longer naming it"
        planted = 'def peek(root):\n    return (root / ".sdlc/work/inbox.md").read_text()\n'
        assert _names_the_register(planted) == {"peek"}, "the control"

### Call 64

Command:
    sed -n 905,955p tests/test_modules.py; sed -n 1355,1505p tests/test_modules.py
Exit: 0
Output:
            pytest.param(TUNING_PY, "factory", id="tuning"),
        ],
    )
    def test_the_modules_read_nothing_while_loading(module: Path, binding: str) -> None:
        """R5: the binding is unset while the module loads, and the module has no path of its own:
        no `__file__`, no script block, no `__main__`, and nothing evaluated at load reads the
        script's names."""
        source = module.read_text(encoding="utf-8")
        tree = ast.parse(source)
        assert "# /// script" not in source
        assert "__file__" not in _named(tree)
        assert "__name__" not in _named(tree)
        early = sorted(
            f"line {node.lineno}: {binding}.{node.attr}"
            for node in _at_load(tree)
            if isinstance(node, ast.Attribute)
            and isinstance(node.value, ast.Name)
            and node.value.id == binding
        )
        assert not early, f"{module.name} reads {binding} while loading: {early}"

### Call 65

Command:
    sed -n 2240,2262p tests/test_modules.py; echo ----; sed -n 2378,2512p tests/test_modules.py
Exit: 0
Output:
            "factory": {"run_records", "Y"},
        }
        ours = set(_definitions(_tree(RECORDS_PY)))
        factory_names = _bindings(_tree(FACTORY_PY))
        bound = {LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY,
                 TRAIN_PY, PATCH_PY, MACHINE_PY, TUNING_PY}  # fmt: skip
        scripts = [
            *sorted((ROOT / "scripts").glob("*.py")),
            *sorted((ROOT / "scripts" / "trackers").glob("*.py")),
            *FACTORY_SIDE,
        ]
        missing = {}
        for path in scripts:
            reads = _reads_through(path.read_text(encoding="utf-8"))
            gone = reads["run_records"] - ours
            if path in bound:
                gone |= {f"factory.{name}" for name in reads["factory"] - factory_names}
            if gone:
                missing[path.name] = sorted(gone)
        assert not missing, f"read through a binding but defined nowhere: {missing}"

### Call 66

Command:
    sed -n 2543,2612p tests/test_modules.py; echo ----; sed -n 2925,2985p tests/test_modules.py
Exit: 0
Output:
            assert records.landed_tip(body, intent) is want, (body, intent)


    @pytest.mark.parametrize("script", [SDLC_PY, FACTORY_PY], ids=["sdlc", "factory"])
    def test_preview_cut_keeps_forty_lines(script: Path) -> None:
        """210 R4: past 40 lines a preview keeps the first 40 and names how many more there are, and
        where; at 40 or under nothing is added."""
        mod = _load(f"preview_cut_{script.stem}", script)
        assert mod.PREVIEW_LINES == 40
        forty = "\n".join(f"line {n}" for n in range(1, 41))
        assert mod._preview_cut(forty, "a/b.md") == forty
        assert mod._preview_cut(forty + "\n", None) == forty + "\n"
        cut = mod._preview_cut(forty + "\nline 41", "a/b.md")
        assert cut == forty + "\n… 1 more line in a/b.md"
        cut = mod._preview_cut(forty + "\nline 41\nline 42", None)
        assert cut == forty + "\n… 2 more lines, shown above"


    def test_the_bands_figures_are_autopilots(tmp_path) -> None:
        """245 R13: the board's dollars are autopilot's own: `cost()` summed over the run's folder

### Call 67

Command:
    sed -n 633,642p tests/test_modules.py
Exit: 0
Output:
    def test_nearly_ready_is_one_rule_in_factory() -> None:
        """614 R16: the rule for a building change nearly ready lives in `factory.py` alone, as
        `nearly_ready()`, which autopilot's `landing_due()` and the handback both call: autopilot keeps
        no `near()` of its own."""
        assert "nearly_ready" in _defined(_tree(FACTORY_PY))
        assert not {"near", "nearly_ready"} & _defined(_tree(AUTOPILOT_PY))
        assert "factory.nearly_ready(" in AUTOPILOT_PY.read_text(encoding="utf-8")

### Call 68

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py"); t = p.read_text()
    old = '''    assert "factory.nearly_ready(" in AUTOPILOT_PY.read_text(encoding="utf-8")
    '''
    new = old + '''    assert _tree(FACTORY_PY) is _tree(FACTORY_PY), "670 R10: each script parsed once"
    '''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new, 1))
    EOF
    uv run --group dev pytest -q tests/test_modules.py::test_nearly_ready_is_one_rule_in_factory 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 670 R10: each script parsed once
    E       assert <ast.Module object at 0x10b877fd0> is <ast.Module object at 0x10e53a950>
    E        +  where <ast.Module object at 0x10b877fd0> = _tree(PosixPath('<path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits/plugins/factory/scripts/factory.py'))

### Call 69

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py"); t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (t.count(old), old[:70])
        t = t.replace(old, new)

    rep("import ast\nimport importlib.util\n", "import ast\nimport functools\nimport importlib.util\n")
    rep('''def _tree(path: Path) -> ast.Module:
        """The parsed source of the file at `path`."""
        return ast.parse(path.read_text(encoding="utf-8"))
    ''', '''def _tree(path: Path) -> ast.Module:
        """The parsed source of the file at `path`, parsed once per process and the same object on
        every call (670 R10): read-only, so a test that would edit a node edits a copy."""
        return _parsed(Path(path).resolve())


    @functools.cache
    def _parsed(path: Path) -> ast.Module:
        return ast.parse(path.read_text(encoding="utf-8"))


    @functools.cache
    def _lines(path: Path) -> list[str]:
        """The file at `path`, split into its lines once."""
        return Path(path).read_text(encoding="utf-8").splitlines(keepends=True)


    @functools.cache
    def _reach(path: Path, via: str) -> frozenset[str]:
        """`_reached()` of the file at `path`, once per `(path, via)`."""
        return frozenset(_reached(_tree(path), via))


    @functools.cache
    def _top_named(path: Path) -> tuple[tuple[ast.AST, frozenset[str]], ...]:
        """Each top-level statement of the file at `path` with the bare names it holds."""
        return tuple((node, frozenset(_named(node))) for node in _tree(path).body)
    ''')
    # _names_the_register takes a tree
    rep('''def _names_the_register(source: str) -> set[str]:
        """Each top-level function, class or assignment in `source` whose code, docstrings aside,
        holds `INBOX`, `register_path` or a string with `inbox.md` in it."""
        found = set()
        for top in ast.parse(source).body:''', '''def _names_the_register(tree: ast.Module) -> set[str]:
        """Each top-level function, class or assignment in `tree` whose code, docstrings aside,
        holds `INBOX`, `register_path` or a string with `inbox.md` in it."""
        found = set()
        for top in tree.body:''')
    rep('''        for name in _names_the_register(path.read_text(encoding="utf-8"))''',
        '''        for name in _names_the_register(_tree(path))''')
    rep('''    assert _names_the_register(planted) == {"peek"}, "the control"''',
        '''    assert _names_the_register(ast.parse(planted)) == {"peek"}, "the control"''')
    # landing line
    rep('''    landing, module_tree = _tree(LANDING_PY), _tree(module)
        by_factory = _reached(_tree(FACTORY_PY), "landing")
        should_move = []
        for name, node in _functions(landing).items():
            if name not in _reached_in(module_tree, "landing") or name in by_factory:
                continue
            if not any(name in _named(n) for n in landing.body if n is not node):
                should_move.append(name)''', '''    landing, module_tree = _tree(LANDING_PY), _tree(module)
        by_factory = _reach(FACTORY_PY, "landing")
        by_module = _reached_in(module_tree, "landing")
        should_move = []
        for name, node in _functions(landing).items():
            if name not in by_module or name in by_factory:
                continue
            if not any(name in named for n, named in _top_named(LANDING_PY) if n is not node):
                should_move.append(name)''')
    # script/module line
    rep('''    script_tree, module_tree = _tree(script), _tree(module)
        module_functions = set(_functions(module_tree))
        stayed = sorted((_reached(script_tree, modvar) & module_functions) - names)
        assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
        called_by_module = _reached(module_tree, binding)
        called_beside = set().union(*(_reached(_tree(p), binding) for p in siblings))
        should_move = []
        for name, node in _functions(script_tree).items():
            if name not in called_by_module or name in called_beside:
                continue
            rest = [n for n in script_tree.body if n is not node]
            if not any(name in _named(n) for n in rest):
                should_move.append(name)''', '''    script_tree, module_tree = _tree(script), _tree(module)
        module_functions = set(_functions(module_tree))
        stayed = sorted((_reach(script, modvar) & module_functions) - names)
        assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
        called_by_module = _reach(module, binding)
        called_beside = set().union(*(_reach(p, binding) for p in siblings))
        should_move = []
        for name, node in _functions(script_tree).items():
            if name not in called_by_module or name in called_beside:
                continue
            if not any(name in named for n, named in _top_named(script) if n is not node):
                should_move.append(name)''')
    # loaded by path
    rep('''    source = script.read_text(encoding="utf-8")
        tree = ast.parse(source)
        imported = {
            alias.name.split(".")[0]
            for node in ast.walk(tree)
            if isinstance(node, ast.Import | ast.ImportFrom)
            for alias in node.names
        } | {
            (node.module or "").split(".")[0]
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom)
        }
        assert modvar not in imported, f"{script.name} imports {modvar}"
        path_reads = [
            node.lineno
            for node in ast.walk(tree)
            if isinstance(node, ast.Attribute)
            and node.attr == "path"
            and isinstance(node.value, ast.Name)
            and node.value.id == "sys"
        ]
        assert not path_reads, f"{script.name} touches sys.path at {path_reads}"
        loads = [
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "spec_from_file_location"
            and any(
                isinstance(c, ast.Constant) and c.value == module.name
                for arg in node.args
                for c in ast.walk(arg)
            )
        ]
        assert len(loads) == 1, f"{script.name} loads {module.name} by path once"''', '''    imported, path_reads, loaded = _loading(Path(script).resolve())
        assert modvar not in imported, f"{script.name} imports {modvar}"
        assert not path_reads, f"{script.name} touches sys.path at {path_reads}"
        loads = [names for names in loaded if module.name in names]
        assert len(loads) == 1, f"{script.name} loads {module.name} by path once"


    @functools.cache
    def _loading(path: Path) -> tuple[frozenset[str], list[int], list[frozenset]]:
        """What the script at `path` imports, the lines where it reads `sys.path`, and the constants
        in each `spec_from_file_location` call's arguments: read once per script."""
        tree = _tree(path)
        imported = {
            alias.name.split(".")[0]
            for node in ast.walk(tree)
            if isinstance(node, ast.Import | ast.ImportFrom)
            for alias in node.names
        } | {
            (node.module or "").split(".")[0]
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom)
        }
        path_reads = [
            node.lineno
            for node in ast.walk(tree)
            if isinstance(node, ast.Attribute)
            and node.attr == "path"
            and isinstance(node.value, ast.Name)
            and node.value.id == "sys"
        ]
        loaded = [
            frozenset(c.value for arg in node.args for c in ast.walk(arg) if isinstance(c, ast.Constant))
            for node in ast.walk(tree)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "spec_from_file_location"
        ]
        return frozenset(imported), path_reads, loaded''')
    # read nothing while loading
    rep('''    source = module.read_text(encoding="utf-8")
        tree = ast.parse(source)
        assert "# /// script" not in source''', '''    source = module.read_text(encoding="utf-8")
        tree = _tree(module)
        assert "# /// script" not in source''')
    # _names_a_record
    rep('''def _names_a_record(source: str) -> list[str]:
        """R5's checker: each string literal in `source` that names a factory record and holds no
        whitespace (prose does), as `line N: 'text'`."""
        return [
            f"line {node.lineno}: {node.value!r}"
            for node in _strings(ast.parse(source))''', '''def _names_a_record(source: str | ast.Module) -> list[str]:
        """R5's checker: each string literal in `source`, a planted text or a file's tree, that names
        a factory record and holds no whitespace (prose does), as `line N: 'text'`."""
        tree = ast.parse(source) if isinstance(source, str) else source
        return [
            f"line {node.lineno}: {node.value!r}"
            for node in _strings(tree)''')
    rep('''        if p != RECORDS_PY and (hits := _names_a_record(p.read_text(encoding="utf-8")))''',
        '''        if p != RECORDS_PY and (hits := _names_a_record(_tree(p)))''')
    rep('''def _names_a_seed_file(source: str) -> list[str]:
        """R7's checker: each string literal in `source`, outside a docstring and holding no
        whitespace, that names SEED_NAMES, and each path joined with one of SEED_PARTS."""
        tree = ast.parse(source)''', '''def _names_a_seed_file(source: str | ast.Module) -> list[str]:
        """R7's checker: each string literal in `source`, a planted text or a file's tree, outside a
        docstring and holding no whitespace, that names SEED_NAMES, and each path joined with one of
        SEED_PARTS."""
        tree = ast.parse(source) if isinstance(source, str) else source''')
    rep('''        if p != RECORDS_PY and (hits := _names_a_seed_file(p.read_text(encoding="utf-8")))''',
        '''        if p != RECORDS_PY and (hits := _names_a_seed_file(_tree(p)))''')
    # defined twice
    rep('''def _defined_twice(records: str, scripts: dict[str, str]) -> set[tuple[str, str]]:
        """Each `(script, name)` that a script in `scripts` (its name to its source) defines and the
        module's source `records` defines too."""
        ours = set(_definitions(ast.parse(records)))
        return {
            (script, name)
            for script, source in scripts.items()
            for name in set(_definitions(ast.parse(source))) & ours
        }''', '''def _defined_twice(records: ast.Module, scripts: dict[str, ast.Module]) -> set[tuple[str, str]]:
        """Each `(script, name)` that a script in `scripts` (its name to its tree) defines and the
        module's tree `records` defines too."""
        ours = set(_definitions(records))
        return {
            (script, name)
            for script, tree in scripts.items()
            for name in set(_definitions(tree)) & ours
        }''')
    rep('''    records = RECORDS_PY.read_text(encoding="utf-8")
        sample = {"sample.py": 'LEDGER_RE = re.compile("x")\\nfrom x import VERDICT_RE\\n'}
        assert _defined_twice(records, sample) == {("sample.py", "LEDGER_RE")}
        scripts = {p.name: p.read_text(encoding="utf-8") for p in FACTORY_SIDE}
        twice = _defined_twice(records, scripts)''', '''    records = _tree(RECORDS_PY)
        sample = {"sample.py": ast.parse('LEDGER_RE = re.compile("x")\\nfrom x import VERDICT_RE\\n')}
        assert _defined_twice(records, sample) == {("sample.py", "LEDGER_RE")}
        scripts = {p.name: _tree(p) for p in FACTORY_SIDE}
        twice = _defined_twice(records, scripts)''')
    rep('''    ours = _definitions(ast.parse(records))
        same = sorted(
            (script, name)
            for script, name in KEPT_APART
            if _bare(ours[name]) == _bare(_definitions(ast.parse(scripts[script]))[name])
        )''', '''    ours = _definitions(records)
        same = sorted(
            (script, name)
            for script, name in KEPT_APART
            if _bare(ours[name]) == _bare(_definitions(scripts[script])[name])
        )''')
    # reads through
    rep('''def _reads_through(source: str) -> dict[str, set[str]]:
        """The names `source` reads through a binding: `run_records`' (as `run_records.<name>`,
        `sdlc.run_records.<name>` or `factory.run_records.<name>`) and `factory`'s
        (`factory.<name>`)."""
        found: dict[str, set[str]] = {"run_records": set(), "factory": set()}
        for node in ast.walk(ast.parse(source)):''', '''def _reads_through(source: str | ast.Module) -> dict[str, set[str]]:
        """The names `source`, a planted text or a file's tree, reads through a binding:
        `run_records`' (as `run_records.<name>`, `sdlc.run_records.<name>` or
        `factory.run_records.<name>`) and `factory`'s (`factory.<name>`)."""
        found: dict[str, set[str]] = {"run_records": set(), "factory": set()}
        tree = ast.parse(source) if isinstance(source, str) else source
        for node in ast.walk(tree):''')
    rep('''        reads = _reads_through(path.read_text(encoding="utf-8"))''',
        '''        reads = _reads_through(_tree(path))''')
    # source_of: R12
    rep('''    text = path.read_text(encoding="utf-8")
        for node in ast.parse(text).body:
            if getattr(node, "name", None) == name or any(
                getattr(t, "id", None) == name for t in getattr(node, "targets", [])
            ):
                return ast.get_source_segment(text, node)''', '''    for node in _tree(path).body:
            if getattr(node, "name", None) == name or any(
                getattr(t, "id", None) == name for t in getattr(node, "targets", [])
            ):
                return "".join(_lines(Path(path).resolve())[node.lineno - 1 : node.end_lineno])''')
    p.write_text(t)
    EOF
    grep -n "ast.parse(\|read_text(" tests/test_modules.py | grep -v "^.*ROOT / \"\(AGENTS\|docs\|plugins/factory/README\)" | head -40
Exit: 0
Output:
    844:    assert _names_the_register(ast.parse(planted)) == {"peek"}, "the control"
    1161:        text = path.read_text(encoding="utf-8")
    1219:        text = path.read_text(encoding="utf-8")
    1288:        text = path.read_text(encoding="utf-8")
    1352:        text = path.read_text(encoding="utf-8")
    1363:    readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    1520:    source = module.read_text(encoding="utf-8")
    2283:    tree = ast.parse(source) if isinstance(source, str) else source
    2368:    version = json.loads((copy / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))[
    2450:    return [ast.dump(_Bare().visit(ast.parse(ast.unparse(n)).body[0])) for n in nodes]
    2469:    sample = {"sample.py": ast.parse('LEDGER_RE = re.compile("x")\nfrom x import VERDICT_RE\n')}
    2491:    tree = ast.parse(source) if isinstance(source, str) else source
    2577:    assert _names_a_record('text = (folder / "decision.md").read_text()\n')
    2601:    tree = ast.parse(source) if isinstance(source, str) else source
    2773:    filed = ledger.read_text(encoding="utf-8").splitlines()
    2919:    skill = (ROOT / "plugins" / "factory" / "skills" / "decide" / "SKILL.md").read_text("utf-8")
    3054:    text = (folder / records.AUTOPILOT_NOTES).read_text(encoding="utf-8")
    3081:    readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    3308:    """315: each `<path>.read_text(…) if <path>.is_file() else …` goes through `_text_or_empty()`,
    3507:        assert f"run_records.{name}" in FACTORY_PY.read_text(encoding="utf-8"), name

### Call 70

Command:
    grep -n "NodeTransformer\|\.body = \|\.body\[.*\] = \|del .*\.body\|\.pop(\|\.remove(\|setattr(\|\.visit(" tests/test_modules.py | head; uv run --group dev ruff format -q tests/test_modules.py; uv run --group dev ruff check tests/test_modules.py | tail -3; time uv run --group dev pytest -q tests/test_modules.py --durations=8 -p no:randomly 2>&1 | tail -12
Exit: 0
Stages: 0
Output:
    2426:class _Bare(ast.NodeTransformer):
    2445:            node.body = body[1:] or [ast.Pass()]
    2450:    return [ast.dump(_Bare().visit(ast.parse(ast.unparse(n)).body[0])) for n in nodes]
    2707:    monkeypatch.setattr(factory, "_slot_dir", lambda root: tmp_path)
    All checks passed!
    ........................................................................ [ 68%]
    ...................................................................      [100%]
    ============================= slowest 8 durations ==============================
    0.35s call     tests/test_modules.py::test_core_reads_unbuilt_answers_as_the_factory_does
    0.34s call     tests/test_modules.py::test_every_git_call_gets_git_env
    0.34s call     tests/test_modules.py::test_no_seed_folder_is_named_outside_its_reader
    0.31s call     tests/test_modules.py::test_the_docs_point_to_the_new_modules
    0.30s call     tests/test_modules.py::test_only_the_backend_opens_the_register_s_file
    0.27s call     tests/test_modules.py::test_run_records_is_pure_and_loaded_twice
    0.27s call     tests/test_modules.py::test_held_kinds_reads_new_records_and_old_ones_read_as_before
    0.26s call     tests/test_modules.py::test_no_factory_record_is_named_outside_its_reader
    211 passed in 7.53s
    uv run --group dev pytest -q tests/test_modules.py --durations=8 -p  2>&1  7.72s user 0.67s system 96% cpu 8.655 total
    tail -12  0.00s user 0.00s system 0% cpu 8.655 total
    [This command modified 1 file you've previously read: tests/test_modules.py. Call Read before editing.]

### Call 71

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_nearly_ready_is_one_rule_in_factory 2>&1 | grep -E "^E  |passed|failed" | head -2
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 670 R10: each script parsed once
    E       assert <ast.Module object at 0x10c7fa150> is <ast.Module object at 0x10ec9af50>

### Call 72

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_nearly_ready_is_one_rule_in_factory 2>&1 | tail -1; grep -n "ast.parse\|_tree\b\|def _function\|def _calls\|get_source_segment\|conftest\|deepcopy\|^import\|^from\|def test_the_factory_s_shell_is_sdlc_s\|def test_every_portable_test_names_its_encoding\|def test_every_portable_test_s_helpers_name_their_encoding\|def test_the_script_loads_and_claims_without_fcntl" tests/test_windows.py
Exit: 0
Output:
    265:        tree = ast.parse(path.read_text(encoding="utf-8") if isinstance(path, Path) else path)
    398:    return sorted(line for fn in _portable_tests(ast.parse(source)) for line in _unencoded_in(fn))
    443:    """Each place, as `<helper>:<line>` (`conftest.py:<helper>:<line>` for one in `shared`, the
    444:    tests' `conftest.py`), where a module-level helper a portable test in `source` reaches, by
    451:    tree = ast.parse(source)
    452:    shared_fns = _module_functions(ast.parse(shared)) if shared else {}
    454:        **{name: ("conftest.py:", fn) for name, fn in shared_fns.items()},
    486:def test_every_portable_test_names_its_encoding(test_file: Path) -> None:
    515:CONFTEST = REPO / "tests" / "conftest.py"
    519:def test_every_portable_test_s_helpers_name_their_encoding(test_file: Path) -> None:
    531:    requests, named in its body or not, in its own file and in `conftest.py`, and through them into
    578:        "conftest.py:_shared:2",
    579:        "conftest.py:env:5",
    617:        tree = ast.parse(script.read_text(encoding="utf-8"))
    647:def _function(path: Path, name: str) -> str:
    650:    tree = ast.parse(path.read_text(encoding="utf-8"))
    663:def test_the_factory_s_shell_is_sdlc_s() -> None:
    683:    for name in ("_base_tree", "_git_env", "_remove_workspace", "_kill_group", "_their_words",
    688:        tree = ast.parse(path.read_text(encoding="utf-8"))
    711:        tree = ast.parse(path.read_text(encoding="utf-8"))

### Call 73

Command:
    sed -n 255,275p tests/test_windows.py; sed -n 380,540p tests/test_windows.py; sed -n 600,730p tests/test_windows.py
Exit: 0
Output:
            tree = ast.parse(path.read_text(encoding="utf-8"))
            (node,) = [
                n
                for n in tree.body
                if isinstance(n, ast.Assign)
                and any(getattr(t, "id", None) == "CASE_KILL_GRACE" for t in n.targets)
            ]
            values[path.name] = ast.literal_eval(node.value)
            top = {a.name for n in tree.body if isinstance(n, ast.Import) for a in n.names}
            assert "signal" not in top, path.name
        assert values["factory.py"] == values["sdlc.py"], values


    def test_paths_shown_are_posix(tmp_path: Path) -> None:
        """R9: a repo path is what git prints, forward slashes, whatever the platform's separator."""
        root = tmp_path / "r"
        assert sdlc._shown(root / "scripts" / "ci.sh", root) == "scripts/ci.sh"


    # 332: a host's commands run without the plugin's own environment.

### Call 74

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_windows.py"); t = p.read_text()
    old = '''    factory = REPO / "plugins" / "factory" / "scripts" / "factory.py"
        assert _function(factory, "_sh") == _function(SDLC_PY, "_sh")
    '''
    new = old + '''    (sh,) = [n for n in _parsed(SDLC_PY).body if isinstance(n, ast.FunctionDef) and n.name == "_sh"]
        assert ast.get_docstring(sh), "670 R11: _function() cuts a copy's docstring, never the memo's"
    '''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new, 1))
    EOF
    uv run --group dev pytest -q tests/test_windows.py::test_the_factory_s_shell_is_sdlc_s 2>&1 | grep -E "^E  |passed|failed" | head -2; sed -n 355,380p tests/test_windows.py
Exit: 0
Output:
            'p.write_text("x")\n'
        )
        assert _unlf_writes(source) == [1, 2, 3, 8]


    def _portable_tests(tree: ast.Module) -> list[ast.FunctionDef]:
        """The test functions in `tree` that CI's Windows job runs: each marked `portable` itself, or
        every one when the module's `pytestmark` names it."""
        marked = any(
            isinstance(node, ast.Assign)
            and any(isinstance(t, ast.Name) and t.id == "pytestmark" for t in node.targets)
            and "portable" in ast.unparse(node.value)
            for node in tree.body
        )
        return [
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.FunctionDef)
            and node.name.startswith("test_")
            and (marked or any("portable" in ast.unparse(d) for d in node.decorator_list))

### Call 75

Command:
    grep -n "def _unlf_writes" -A8 tests/test_windows.py | head -12; grep -n "_unencoded(\|_helper_findings(\|_unlf_writes(\|_calls(" tests/test_windows.py | head -40
Exit: 0
Stages: 0 0
Output:
    328:def _unlf_writes(source: Path | str | ast.AST) -> list[int]:
    332:    bad = [c.lineno for c in _calls(source, "write_text") if "newline" not in _keywords(c)]
    333:    for c in _calls(source, "open"):
    347:    bad = _unlf_writes(script)
    363:    assert _unlf_writes(source) == [1, 2, 3, 8]
    394:def _unencoded(source: str) -> list[int]:
    397:    never `os.open`. Only a test's own body: the helpers it calls are `_helper_findings()`'s."""
    402:    """`_unencoded()`'s rule, under one parsed function."""
    442:def _helper_findings(source: str, shared: str = "") -> list[str]:
    446:    (`_unencoded()`'s rule), runs a text-mode subprocess with no `encoding=`, or writes text with
    447:    no `newline=` (`_unlf_writes()`'s rule). A fixture is reached as pytest reaches it: by a
    471:        lines = set(_unencoded_in(fn)) | set(_unlf_writes(fn))
    475:            for c in _calls(fn, call)
    489:    bad = _unencoded(test_file.read_text(encoding="utf-8"))
    509:    assert _unencoded(source) == [3, 3, 7, 8]
    510:    assert _unencoded("pytestmark = pytest.mark.portable\ndef test_c(p):\n    p.read_text()\n") == [
    520:    """315: a helper a portable test calls runs on Windows too, so `_unencoded()`'s check, a
    523:    bad = _helper_findings(
    573:    assert _helper_findings(source, shared) == [
    582:    assert _helper_findings(source.replace("@pytest.mark.portable\n", ""), shared) == []

### Call 76

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_windows.py"); t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (t.count(old), old[:70])
        t = t.replace(old, new)
    rep("import ast\nimport errno\n", "import ast\nimport copy\nimport errno\nimport functools\n")
    rep('''def _calls(path: Path | str | ast.AST, name: str) -> list[ast.Call]:
        """Every call in `path` (or in source text, or under a parsed node) to a function or method
        named `name`."""
        if isinstance(path, ast.AST):
            tree = path
        else:
            tree = ast.parse(path.read_text(encoding="utf-8") if isinstance(path, Path) else path)
    ''', '''@functools.cache
    def _parsed_file(path: Path) -> ast.Module:
        return ast.parse(path.read_text(encoding="utf-8"))


    @functools.cache
    def _parsed_text(source: str) -> ast.Module:
        return ast.parse(source)


    def _parsed(source: Path | str) -> ast.Module:
        """The tree of the file at `source`, by its resolved path, or of the source text: parsed once
        per process (670 R11), and read-only, so a test that edits a node edits a copy."""
        if isinstance(source, Path):
            return _parsed_file(source.resolve())
        return _parsed_text(source)


    def _calls(path: Path | str | ast.AST, name: str) -> list[ast.Call]:
        """Every call in `path` (or in source text, or under a parsed node) to a function or method
        named `name`."""
        tree = path if isinstance(path, ast.AST) else _parsed(path)
    ''')
    rep('''def _unencoded(source: str) -> list[int]:''', '''def _unencoded(source: Path | str) -> list[int]:''')
    rep('''    return sorted(line for fn in _portable_tests(ast.parse(source)) for line in _unencoded_in(fn))''',
        '''    return sorted(line for fn in _portable_tests(_parsed(source)) for line in _unencoded_in(fn))''')
    rep('''def _helper_findings(source: str, shared: str = "") -> list[str]:''',
        '''def _helper_findings(source: Path | str, shared: Path | str = "") -> list[str]:''')
    rep('''    tree = ast.parse(source)
        shared_fns = _module_functions(ast.parse(shared)) if shared else {}''',
        '''    tree = _parsed(source)
        shared_fns = _module_functions(_parsed(shared)) if shared else {}''')
    rep('''    bad = _unencoded(test_file.read_text(encoding="utf-8"))''', '''    bad = _unencoded(test_file)''')
    rep('''    bad = _helper_findings(
            test_file.read_text(encoding="utf-8"), CONFTEST.read_text(encoding="utf-8")
        )''', '''    bad = _helper_findings(test_file, CONFTEST)''')
    rep('''        tree = ast.parse(script.read_text(encoding="utf-8"))''', '''        tree = _parsed(script)''')
    rep('''    tree = ast.parse(path.read_text(encoding="utf-8"))
        (fn,) = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name]
        if ast.get_docstring(fn) is not None:''', '''    tree = _parsed(path)
        (fn,) = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name]
        fn = copy.deepcopy(fn)
        if ast.get_docstring(fn) is not None:''')
    rep('''        tree = ast.parse(path.read_text(encoding="utf-8"))
            (node,) = [''', '''        tree = _parsed(path)
            (node,) = [''', 2)
    p.write_text(t)
    EOF
    uv run --group dev ruff format -q tests/test_windows.py; uv run --group dev ruff check tests/test_windows.py | tail -2; grep -n "ast.parse(" tests/test_windows.py; time uv run --group dev pytest -q tests/test_windows.py -p no:randomly 2>&1 | tail -2
Exit: 0
Stages: 0
Output:
    Found 1 error.
    263:    return ast.parse(path.read_text(encoding="utf-8"))
    268:    return ast.parse(source)
    ..................................                                       [100%]
    394 passed in 5.41s
    uv run --group dev pytest -q tests/test_windows.py -p no:randomly 2>&1  7.59s user 0.26s system 96% cpu 8.168 total
    tail -2  0.00s user 0.00s system 0% cpu 8.167 total
    [This command modified 1 file you've previously read: tests/test_windows.py. Call Read before editing.]

### Call 77

Command:
    uv run --group dev ruff check tests/test_windows.py | head -12; git stash list | head -2 >/dev/null; git show HEAD:tests/test_windows.py > /tmp/b670/old_windows.py; cd /tmp/b670 && echo
Exit: 0
Output:
    F402 Import `copy` from line 9 shadowed by loop variable
       --> tests/test_windows.py:831:9
        |
    829 |     factory = REPO / "plugins" / "factory" / "scripts" / "factory.py"
    830 |     tracker = REPO / "scripts" / "trackers" / "command.py"
    831 |     for copy in (factory, tracker):
        |         ^^^^
    832 |         assert _function(copy, "host_env") == _function(SDLC_PY, "host_env"), copy.name
    833 |     assert _function(factory, "python_found") == _function(SDLC_PY, "python_found")
        |

    Found 1 error.
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_windows.py"); t = p.read_text()
    t = t.replace("import ast\nimport copy\nimport errno\n", "import ast\nimport errno\n", 1)
    t = t.replace("import threading\nfrom pathlib import Path\n", "import threading\nfrom copy import deepcopy\nfrom pathlib import Path\n", 1)
    assert t.count("    fn = copy.deepcopy(fn)\n") == 1
    t = t.replace("    fn = copy.deepcopy(fn)\n", "    fn = deepcopy(fn)\n")
    p.write_text(t)
    EOF
    uv run --group dev ruff check tests/test_windows.py | tail -1; uv run --group dev ruff format --check tests/test_windows.py | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    1 file already formatted
    [This command modified 1 file you've previously read: tests/test_windows.py. Call Read before editing.]

### Call 79

Command:
    grep -n "    fn = deepcopy(fn)" tests/test_windows.py
Exit: 0
Output:
    667:    fn = deepcopy(fn)

### Call 80

Command:
    uv run --group dev pytest -q tests/test_windows.py::test_the_factory_s_shell_is_sdlc_s 2>&1 | grep -E "^E  |passed|failed" | head -2
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 670 R11: _function() cuts a copy's docstring, never the memo's
    E       assert None

### Call 81

Command:
    uv run --group dev pytest -q tests/test_windows.py::test_the_factory_s_shell_is_sdlc_s 2>&1 | tail -1; grep -n "get_source_segment" tests/test_factory_sweep.py tests/test_hand_gate.py tests/test_modules.py
Exit: 0
Output:
    1 passed in 0.33s
    tests/test_factory_sweep.py:274:                source[node.name] = source.get(node.name, "") + ast.get_source_segment(text, node)
    tests/test_hand_gate.py:1294:    return ast.get_source_segment(text, node)

### Call 82

Command:
    sed -n 255,295p tests/test_factory_sweep.py; sed -n 1280,1300p tests/test_hand_gate.py
Exit: 0
Output:
                 "NO_MEMORY_READING")  # fmt: skip
        for name in names:
            assert getattr(sdlc, name) == getattr(factory, name), name
        theirs = _source_of("memory_pressure", factory.machine_pool)
        theirs = re.sub(r"(?<![\w.])factory\.(?!py\b)", "", theirs)  # 491: the module's reach
        assert _source_of("memory_pressure", sdlc).split() == theirs.split()


    def _source_of(name: str, module) -> str:
        """The source of `module`'s top-level function `name`, read from its file: `conftest.py`
        stands a lambda in for the loaded `memory_pressure()`."""
        text = Path(module.__file__).read_text(encoding="utf-8")
        node = next(n for n in ast.parse(text).body if getattr(n, "name", None) == name)
        return ast.get_source_segment(text, node)


    @pytest.mark.real_memory
    @pytest.mark.portable
    def test_the_hand_gates_reading_follows_the_suites_switch(monkeypatch) -> None:
        """239: the hand gate's copy reads nothing while `SDLC_NO_MEMORY_READING` is `1`, as the

### Call 83

Command:
    sed -n 230,256p tests/test_factory_sweep.py
Exit: 0
Output:
                    assert factory.owed_by(out, other) == "supervisor", (way, other)
            else:
                assert step in OWED_BY, f"{step} has no answer"
                assert factory.owed_by({"next": step}, None) == OWED_BY[step], step


    def _calls(paths: list[Path]) -> tuple[dict[str, set[str]], dict[str, str]]:
        """Each function's name → the names it calls (by name or attribute), and its source, over
        the factory's scripts: a call graph by name, wider than the real one, never narrower."""
        graph: dict[str, set[str]] = {}
        source: dict[str, str] = {}
        for path in paths:
            text = path.read_text(encoding="utf-8")
            for node in ast.walk(ast.parse(text)):
                if isinstance(node, ast.FunctionDef):
                    called = set()
                    # Its own parameters and variables name nothing of the module's.
                    local = {a.arg for a in ast.walk(node.args) if isinstance(a, ast.arg)}
                    local |= {
                        sub.id

### Call 84

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (path, old[:60])
        p.write_text(t.replace(old, new, 1))
    rep("tests/test_factory_sweep.py", '''        text = path.read_text(encoding="utf-8")
            for node in ast.walk(ast.parse(text)):''', '''        text = path.read_text(encoding="utf-8")
            lines = text.splitlines(keepends=True)
            for node in ast.walk(ast.parse(text)):''')
    rep("tests/test_factory_sweep.py", '''                source[node.name] = source.get(node.name, "") + ast.get_source_segment(text, node)''',
    '''                body = "".join(lines[node.lineno - 1 : node.end_lineno])
                    source[node.name] = source.get(node.name, "") + body''')
    rep("tests/test_hand_gate.py", '''    text = Path(module.__file__).read_text(encoding="utf-8")
        node = next(n for n in ast.parse(text).body if getattr(n, "name", None) == name)
        return ast.get_source_segment(text, node)''', '''    text = Path(module.__file__).read_text(encoding="utf-8")
        node = next(n for n in ast.parse(text).body if getattr(n, "name", None) == name)
        return "".join(text.splitlines(keepends=True)[node.lineno - 1 : node.end_lineno])''')
    EOF
    time uv run --group dev pytest -q tests/test_factory_sweep.py::test_the_loop_never_reads_owed tests/test_hand_gate.py -k "owed or memory_pressure or source" --durations=4 2>&1 | tail -8
Exit: 0
Stages: 0
Output:
    .                                                                        [100%]
    ============================= slowest 4 durations ==============================
    0.48s call     tests/test_factory_sweep.py::test_the_loop_never_reads_owed

    (2 durations < 0.005s hidden.  Use -vv to show these durations.)
    1 passed, 92 deselected in 0.64s
    uv run --group dev pytest -q  tests/test_hand_gate.py -k  --durations=4 2>&1  0.70s user 0.04s system 98% cpu 0.750 total
    tail -8  0.00s user 0.00s system 0% cpu 0.750 total

### Call 85

Command:
    grep -n "_source_of(" tests/test_hand_gate.py | head -3; awk 'NR<1290 && /^def test_/{n=$0} NR==1287{print n}' tests/test_hand_gate.py
Exit: 0
Output:
    1284:    theirs = _source_of("memory_pressure", factory.machine_pool)
    1286:    assert _source_of("memory_pressure", sdlc).split() == theirs.split()
    1289:def _source_of(name: str, module) -> str:
    def test_the_memory_copies_are_the_factorys() -> None:

### Call 86

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_the_memory_copies_are_the_factorys 2>&1 | tail -1; cat tests/lifecycles.py | grep -n "def all_functions" -A25; grep -n "all_functions\|ast.parse" tests/test_stage_lifecycle.py tests/test_pull_request.py | head -30
Exit: 0
Stages: 0 0
Output:
    191-    """Each reader the scan found that no list names, and each listed that it no longer finds."""
    192-    listed = set().union(*lists)
    193-    return [f"{name} reads the state: list it" for name in sorted(found - listed)] + [
    194-        f"{name} is listed and reads it no more" for name in sorted(listed - found)
    195-    ]
    196-
    197-
    198-# ---------------------------------------------------------------- the diagram
    199-
    200-
    201-def _node(state: str | None) -> str:
    tests/test_stage_lifecycle.py:175:        given = next(n.value for n in ast.parse(source).body if isinstance(n, ast.Assign)
    tests/test_stage_lifecycle.py:484:        source = ast.parse(Path(script.__file__).read_text(encoding="utf-8"))
    tests/test_stage_lifecycle.py:501:    assert lists(ast.parse(sample)) == ["stage in ('test', 'shipped')"]
    tests/test_stage_lifecycle.py:502:    functions = lifecycles.all_functions()
    tests/test_stage_lifecycle.py:923:            [n for n in ast.parse(path.read_text(encoding="utf-8")).body
    tests/test_stage_lifecycle.py:960:    shared = {"CLOSED": ast.parse("('shipped', 'dropped')").body[0].value}
    tests/test_stage_lifecycle.py:965:    functions, scripts, wrong = lifecycles.all_functions(), _scripts(), []
    tests/test_pull_request.py:504:        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
    tests/test_pull_request.py:531:        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):

### Call 87

Command:
    grep -n "^def functions" -A15 tests/lifecycles.py; grep -n "^import\|^from" tests/lifecycles.py; sed -n 165,180p tests/test_stage_lifecycle.py; sed -n 475,510p tests/test_stage_lifecycle.py; sed -n 915,970p tests/test_stage_lifecycle.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_a_function_names_the_stages_its_entry_says() -> None:
        """R17: the stages each function's source names are its entry's, each entry says what it
        makes of every declared stage, and a function that passes the stage on names none. The reading
        is shown on a sample, through a name given the stage and a collection named."""
        sample = (
            "def direct(rec):\n    return rec['stage'] in ('test', 'ship') and rec['x'] == 'plan'\n"
            "def through(rec):\n    at = rec['stage']\n    return at == 'plan' or at in CLOSED\n"
        )
        shared = {"CLOSED": ast.parse("('shipped', 'dropped')").body[0].value}
        found = {n: _named("board", fn, shared) for n, fn in
                 lifecycles.functions("board", sample).items()}  # fmt: skip
        assert found == {"board.direct": ("test", "ship"), "board.through": (
            "plan", "shipped", "dropped")}  # fmt: skip
        functions, scripts, wrong = lifecycles.all_functions(), _scripts(), []
        for (says, leaves), group in NAMES.items():
            if gone := set(STAGES["states"]) - {*says.split(), *leaves.split()}:
                wrong.append(f"{', '.join(gone)}: say what {group} makes of it")
            entries = dict.fromkeys(group.split(), tuple(says.split()))
            for name, named in entries.items():

### Call 88

Command:
    sed -n 495,535p tests/test_pull_request.py; awk 'NR<502 && /^def test_/{n=$0} NR==502{print n}' tests/test_stage_lifecycle.py; sed -n 1,15p tests/lifecycles.py
Exit: 0
Output:
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                if isinstance(node, ast.FunctionDef):
                    yield path.name, node.name, node


    def test_no_guard_holds_a_stage_list_of_its_own() -> None:
    """What the tests of every lifecycle table share (523): `run_records.py` declares each lifecycle
    once, as a dict of its `states`, its `transitions` (from, to, the command that makes it) and its
    guards, and each `tests/test_<name>_lifecycle.py` holds the code to one with the checks here.

    A guard is a key naming a step, holding the states that step may go ahead in, each a state or a
    `(tier, state)` pair. `stays`, the one key that is no guard, holds each `(state, command)` a command
    may run in without moving it. `None` is no record: where a transition may start or end, never one of
    the `states`.

    Each check returns what is wrong, one line a problem, so a test asserts there is none and says what
    to do when there is; `tests/test_lifecycles.py` shows each one failing on a sample. A test builds a
    real record and asks the reader for its state, never the table. Not a test module, and it loads no
    script: a caller passes in what it loaded.
    """

### Call 89

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_stage_lifecycle.py"); t = p.read_text()
    old = '''    assert lists(ast.parse(sample)) == ["stage in ('test', 'shipped')"]
        functions = lifecycles.all_functions()
    '''
    new = old + '''    again = lifecycles.all_functions()
        assert again is not functions, "670 R13: a fresh dict each call"
        assert again.keys() == functions.keys()
        assert all(again[n] is functions[n] for n in functions), "670 R13: each script parsed once"
    '''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new, 1))
    EOF
    uv run --group dev pytest -q tests/test_stage_lifecycle.py::test_no_guard_holds_a_stage_list_of_its_own 2>&1 | grep -E "^E  |passed|failed" | head -2
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 670 R13: each script parsed once
    E       assert False

### Call 90

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new, count=1):
        p = Path(path); t = p.read_text()
        assert t.count(old) == count, (path, old[:60], t.count(old))
        p.write_text(t.replace(old, new))
    rep("tests/lifecycles.py", "import ast\nimport re\n", "import ast\nimport functools\nimport re\n")
    rep("tests/lifecycles.py", '''def functions(module: str, source: str) -> dict[str, ast.AST]:
        """Each top-level function of script `module`, as `<module>.<name>`, its nested ones in it."""
        kinds = (ast.FunctionDef, ast.AsyncFunctionDef)
        return {f"{module}.{fn.name}": fn for fn in ast.parse(source).body if isinstance(fn, kinds)}
    ''', '''def functions(module: str, source: str | ast.Module) -> dict[str, ast.AST]:
        """Each top-level function of script `module`, as `<module>.<name>`, its nested ones in it:
        from its source, or its parsed tree."""
        kinds = (ast.FunctionDef, ast.AsyncFunctionDef)
        tree = ast.parse(source) if isinstance(source, str) else source
        return {f"{module}.{fn.name}": fn for fn in tree.body if isinstance(fn, kinds)}


    @functools.cache
    def _script_tree(path: Path) -> ast.Module:
        return ast.parse(path.read_text(encoding="utf-8"))


    def script_tree(path: Path) -> ast.Module:
        """The tree of the script at `path`, parsed once per process (670 R13): read-only."""
        return _script_tree(Path(path).resolve())


    def script_paths() -> list[Path]:
        """Every script of both plugins, trackers included."""
        folders = (ROOT / "scripts", ROOT / "plugins" / "factory" / "scripts")
        return [path for folder in folders for path in sorted(folder.rglob("*.py"))]
    ''')
    rep("tests/lifecycles.py", '''def all_functions() -> dict[str, ast.AST]:
        """Every top-level function of both plugins' scripts."""
        found: dict[str, ast.AST] = {}
        for folder in (ROOT / "scripts", ROOT / "plugins" / "factory" / "scripts"):
            for path in sorted(folder.rglob("*.py")):
                found |= functions(path.stem, path.read_text(encoding="utf-8"))
        return found
    ''', '''def all_functions() -> dict[str, ast.AST]:
        """Every top-level function of both plugins' scripts: a fresh dict of the same nodes on each
        call, each script parsed once per process (670 R13)."""
        return dict(_all_functions())


    @functools.cache
    def _all_functions() -> dict[str, ast.AST]:
        found: dict[str, ast.AST] = {}
        for path in script_paths():
            found |= functions(path.stem, script_tree(path))
        return found
    ''')
    rep("tests/test_stage_lifecycle.py", '''        source = Path(script.__file__).read_text(encoding="utf-8")
            given = next(n.value for n in ast.parse(source).body if isinstance(n, ast.Assign)''',
    '''        given = next(n.value for n in lifecycles.script_tree(Path(script.__file__)).body
                         if isinstance(n, ast.Assign)''')
    rep("tests/test_stage_lifecycle.py", '''        source = ast.parse(Path(script.__file__).read_text(encoding="utf-8"))
            value = next(n.value for n in source.body if isinstance(n, ast.Assign)''',
    '''        source = lifecycles.script_tree(Path(script.__file__))
            value = next(n.value for n in source.body if isinstance(n, ast.Assign)''')
    rep("tests/test_stage_lifecycle.py", '''    folders = (ROOT / "scripts", ROOT / "plugins" / "factory" / "scripts")
        return {
            path.stem: _assigned(ast.Module(
                [n for n in ast.parse(path.read_text(encoding="utf-8")).body
                 if isinstance(n, ast.Assign)], []))
            for folder in folders for path in folder.rglob("*.py")
        }  # fmt: skip''', '''    return {
            path.stem: _assigned(ast.Module(
                [n for n in lifecycles.script_tree(path).body if isinstance(n, ast.Assign)], []))
            for path in lifecycles.script_paths()
        }  # fmt: skip''')
    rep("tests/test_pull_request.py", '''    calls: dict[str, list[list[str]]] = {}
        for path in [*(ROOT / "scripts").rglob("*.py"), *(ROOT / "plugins").rglob("scripts/*.py")]:
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):''', '''    calls: dict[str, list[list[str]]] = {}
        trees = _script_trees()
        for path, tree in trees:
            for node in ast.walk(tree):''')
    rep("tests/test_pull_request.py", '''    for name, function, body in _script_functions():''', '''    for name, function, body in _script_functions(trees):''')
    rep("tests/test_pull_request.py", '''def _script_functions():
        """Every function and method of every script, as (file, name, its tree)."""
        for path in [*(ROOT / "scripts").rglob("*.py"), *(ROOT / "plugins").rglob("scripts/*.py")]:
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                if isinstance(node, ast.FunctionDef):
                    yield path.name, node.name, node''', '''def _script_trees() -> list[tuple[Path, ast.Module]]:
        """Every script, with its tree, each parsed once (670 R13)."""
        paths = [*(ROOT / "scripts").rglob("*.py"), *(ROOT / "plugins").rglob("scripts/*.py")]
        return [(path, ast.parse(path.read_text(encoding="utf-8"))) for path in paths]


    def _script_functions(trees: list[tuple[Path, ast.Module]]):
        """Every function and method of every script, as (file, name, its tree)."""
        for path, tree in trees:
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    yield path.name, node.name, node''')
    EOF
    grep -n "_script_functions(" tests/*.py; grep -n "^from pathlib\|^import" tests/test_pull_request.py | head; uv run --group dev ruff format -q tests/lifecycles.py tests/test_stage_lifecycle.py tests/test_pull_request.py tests/test_factory_sweep.py tests/test_hand_gate.py; uv run --group dev ruff check tests/ | tail -3
Exit: 0
Stages: 0 0
Output:
    tests/test_pull_request.py:515:    for name, function, body in _script_functions(trees):
    tests/test_pull_request.py:535:def _script_functions(trees: list[tuple[Path, ast.Module]]):
    7:import ast
    8:import importlib.util
    9:import json
    10:import os
    11:import re
    12:import shutil
    13:import subprocess
    14:import sys
    16:from pathlib import Path
    18:import intents
    All checks passed!

### Call 91

Command:
    grep -n "def _assigned" -A14 tests/test_stage_lifecycle.py | head -16; time uv run --group dev pytest -q tests/test_stage_lifecycle.py tests/test_pull_request.py tests/test_lifecycles.py tests/test_factory_sweep.py::test_the_loop_never_reads_owed -p no:randomly 2>&1 | tail -2
Exit: 0
Stages: 0
Output:
    863:def _assigned(body: ast.AST) -> dict[str, ast.AST]:
    864-    """Each plain name `body` assigns, wherever in it, with what it was given."""
    865-    return {n.targets[0].id: n.value for n in ast.walk(body)
    866-            if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)}  # fmt: skip
    867-
    868-
    869-def _is_stage(module: str, node: ast.AST) -> bool:
    870-    """Whether expression `node` holds a change's stage: a `stage` name, key or parameter, a call
    871-    of `sdlc._stage()` (never `landing._stage()`, which stages a file), or a close's `kind`."""
    872-    for n in ast.walk(node):
    873-        name = getattr(n, "id", getattr(n, "attr", None))
    874-        if isinstance(n, ast.Constant) and n.value == "stage" or name == "stage":
    875-            return True
    876-        if name == "_stage" and module in ("sdlc", "board", "closing", "retro"):
    877-            return True
    ...................................................                      [100%]
    626 passed, 1 skipped in 341.04s (0:05:41)
    uv run --group dev pytest -q tests/test_stage_lifecycle.py    -p no:randomly   151.57s user 124.47s system 80% cpu 5:43.02 total
    tail -2  0.00s user 0.00s system 0% cpu 5:43.02 total

### Call 92

Command:
    uv run --group dev pytest -q tests/test_stage_lifecycle.py -k "guard_holds or no_function_that_decides or names_the_stages_its_entry or stages_and_their_order" tests/test_pull_request.py::test_the_plugin_never_names_a_merge_or_a_review --durations=6 2>&1 | tail -9
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    ============================= slowest 6 durations ==============================
    0.37s call     tests/test_stage_lifecycle.py::test_the_stages_and_their_order_are_the_tables
    0.28s call     tests/test_stage_lifecycle.py::test_no_guard_holds_a_stage_list_of_its_own
    0.24s call     tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out
    0.03s call     tests/test_stage_lifecycle.py::test_a_function_names_the_stages_its_entry_says

    (2 durations < 0.005s hidden.  Use -vv to show these durations.)
    4 passed, 49 deselected in 1.01s

### Call 93

Command:
    uv run --group dev pytest -q tests/test_stage_lifecycle.py::test_no_guard_holds_a_stage_list_of_its_own 2>&1 | grep -E "^E  |passed|failed" | head -2
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 670 R13: a fresh dict each call
    E       assert {'board._copy_only': <ast.FunctionDef object at 0x10c4cefd0>, 'board.state': <ast.FunctionDef object at 0x10c4cd9d0>, ..._readings': <ast.FunctionDef object at 0x10a6fe190>, 'board._read_pulls': <ast.FunctionDef object at 0x1

### Call 94

Command:
    uv run --group dev pytest -q tests/test_stage_lifecycle.py::test_no_guard_holds_a_stage_list_of_its_own 2>&1 | tail -1; grep -n "sleep\|block\|STARTED_WITHIN\|def fake_claude\|started" tests/train_driver.py | head -60
Exit: 0
Stages: 0 0
Output:
    1 passed in 0.90s
    376:if entry.get("block") and done + 1 >= entry.get("block_call", 1):
    377:    flag = Path(entry["block"])
    379:        flag.write_text("blocking\\n", encoding="utf-8")
    380:        Path(entry["block"] + ".started").write_text("started\\n", encoding="utf-8")
    382:            time.sleep(0.2)
    383:time.sleep(entry.get("sleep", 0))
    408:def fake_claude(tmp_path: Path, monkeypatch, plan: dict | None = None):
    412:    `sleep`, seconds; `run`, a command (an argv) to run before it replies; `block`, a flag file:
    413:    the first call writes it and `<flag>.started`, then waits for good, or the `block_call`th call

### Call 95

Command:
    sed -n 320,460p tests/train_driver.py; grep -n "STARTED_WITHIN\|MEET" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
        bin_dir = tmp_path / "claude-bin"
        bin_dir.mkdir(exist_ok=True)
        (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
        (bin_dir / "claude").chmod(0o755)
        (tmp_path / "agents.json").write_text(json.dumps(plan or {}), encoding="utf-8")
        log = tmp_path / "agents.jsonl"
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("TRAIN_AGENTS", str(tmp_path / "agents.json"))
        monkeypatch.setenv("TRAIN_AGENTS_LOG", str(log))

        def calls() -> list[dict]:
            if not log.exists():
                return []
            return [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]

        return calls
    tests/test_train.py:3922:STARTED_WITHIN = 120
    tests/test_train.py:3951:    deadline = time.monotonic() + STARTED_WITHIN
    tests/test_train.py:4006:        deadline = time.monotonic() + STARTED_WITHIN
    tests/test_train.py:7507:        deadline = time.monotonic() + STARTED_WITHIN

### Call 96

Command:
    for n in test_train_run_starts_a_rounds_reviewers_together test_the_loop_runs_a_pairs_steps_in_one_group; do a=$(grep -n "def $n" tests/test_train.py | cut -d: -f1); sed -n "$((a-2)),$((a+50))p" tests/test_train.py; echo =====; done
Exit: 0
Output:
        between; the changes above restack and the tip is gated once, green, and the batch lands. Each
        answers a red and builds no kept line, so neither is reviewed (651 R7)."""
        root, trees = _two_faults(tmp_path)
        names = [t.name for t in trees]
        readings = _paired_at(root, capsys)
        readings += drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling())
        steps = [(r["next"], r.get("change")) for r in readings]
        builds = [r for r in readings if r["next"] == "patch-build"]
        assert len(builds) == 1 and builds[0]["with"]["change"] == names[2], builds
        ends = [i for i, s in enumerate(steps) if s[0] == "patch-end"]
        assert [steps[i][1] for i in ends] == [names[0], names[2]], steps
        assert ends[1] == ends[0] + 1, "no gate between the two amends"
        reviewed = [s for s in steps if s[0] in ("patch-review", "patch-arbitrate")]
        assert reviewed == [], ("a red alone is reviewed by none", steps)
        gates = [s for s in steps[ends[1] :] if s[0] == "gate"]
        assert gates == [("gate", names[2])], gates
        assert readings[-1]["next"] == "done" and readings[-1]["landed"] == names, readings[-1]
        for name in (names[0], names[2]):
            assert "Patched (patch-1): " in _git(root, "log", "-1", "--format=%B", _closes(root)[name])
    =====

### Call 97

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new, count=1):
        p = Path(path); t = p.read_text()
        assert t.count(old) == count, (path, old[:60], t.count(old))
        p.write_text(t.replace(old, new))
    rep("tests/test_train.py", '''    for role in REVIEWED:
            plan[f"{second}:reviewer-{role}"] = {"sleep": 1}
        calls = fake_claude(tmp_path, monkeypatch, plan)''', '''    for role in REVIEWED:
            plan[f"{second}:reviewer-{role}"] = {"meet": meet(tmp_path / "met", len(REVIEWED))}
        calls = fake_claude(tmp_path, monkeypatch, plan)''')
    rep("tests/test_train.py", '''    assert len(reviews) == len(REVIEWED), reviews
        assert max(c["start"] for c in reviews) < min(c["end"] for c in reviews), "together"''',
    '''    assert len(reviews) == len(REVIEWED), reviews
        assert all(c["met"] for c in reviews), ("together", reviews)''')
    rep("tests/test_train.py", '''    reply = "Removed it.\\n\\n## Evidence\\n\\n$ true\\nexit: 0\\n"
        calls = fake_claude(tmp_path, monkeypatch, {
            "marshal": {"reply": FAULT_PAIR},
            f"{names[0]}:builder": {"run": ["rm", "-f", "bad-a.txt"], "reply": reply, "sleep": 1},
            f"{names[2]}:builder": {"run": ["rm", "-f", "bad-b.txt"], "reply": reply, "sleep": 1},
        })  # fmt: skip''', '''    reply = "Removed it.\\n\\n## Evidence\\n\\n$ true\\nexit: 0\\n"
        both = meet(tmp_path / "met", 2)
        calls = fake_claude(tmp_path, monkeypatch, {
            "marshal": {"reply": FAULT_PAIR},
            f"{names[0]}:builder": {"run": ["rm", "-f", "bad-a.txt"], "reply": reply, "meet": both},
            f"{names[2]}:builder": {"run": ["rm", "-f", "bad-b.txt"], "reply": reply, "meet": both},
        })  # fmt: skip''')
    rep("tests/test_train.py", '''    assert sorted(c["change"] for c in builders) == [names[0], names[2]], builders
        assert max(c["start"] for c in builders) < min(c["end"] for c in builders), "together"''',
    '''    assert sorted(c["change"] for c in builders) == [names[0], names[2]], builders
        assert all(c["met"] for c in builders), ("together", builders)''')
    EOF
    grep -n "^from train_driver import" tests/test_train.py
Exit: 0
Output:
    34:from train_driver import asked, drive_train, fake_claude, file_ruling, verdict, verified

### Call 98

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    old = "from train_driver import asked, drive_train, fake_claude, file_ruling, verdict, verified\n"
    new = "from train_driver import asked, drive_train, fake_claude, file_ruling, meet, verdict, verified\n"
    assert old in t
    p.write_text(t.replace(old, new, 1))
    EOF
    uv run --group dev ruff format -q tests/test_train.py; time uv run --group dev pytest -q tests/test_train.py::test_train_run_starts_a_rounds_reviewers_together 2>&1 | grep -E "^E  |passed|failed|Error" | head -4
Exit: 0
Stages: 0
Output:
    ImportError while importing test module '<path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits/tests/test_train.py'.
    E   ImportError: cannot import name 'meet' from 'train_driver' (<path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits/tests/train_driver.py)
    uv run --group dev pytest -q  2>&1  0.94s user 0.05s system 97% cpu 1.017 total
    grep -E "^E  |passed|failed|Error"  0.00s user 0.00s system 0% cpu 1.018 total
    head -4  0.00s user 0.00s system 0% cpu 1.017 total

### Call 99

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/train_driver.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:60]
        t = t.replace(old, new)
    rep('''            time.sleep(0.2)
    time.sleep(entry.get("sleep", 0))
    ''', '''            time.sleep(0.2)
    met = None
    if entry.get("meet"):
        folder, count = Path(entry["meet"]["dir"]), entry["meet"]["count"]
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f"{cwd.name}-{agent}-{os.getpid()}").write_text("here\\n", encoding="utf-8")
        until = time.monotonic() + entry["meet"]["within"]
        while len(list(folder.iterdir())) < count and time.monotonic() < until:
            time.sleep(0.05)
        met = len(list(folder.iterdir())) >= count
    time.sleep(entry.get("sleep", 0))
    ''')
    rep('''    f.write(json.dumps({"agent": agent, "change": cwd.name, "start": start, "end": time.time(),
                            "prompt": argv[argv.index("-p") + 1], "markers": markers}) + "\\n")''',
    '''    f.write(json.dumps({"agent": agent, "change": cwd.name, "start": start, "end": time.time(),
                            "prompt": argv[argv.index("-p") + 1], "markers": markers,
                            "met": met}) + "\\n")''')
    rep('''def fake_claude(tmp_path: Path, monkeypatch, plan: dict | None = None):''',
    '''# How long a session given `meet` waits for the others, in seconds: a bound on a fault, never a
    # pause, since sessions started together are all there at once; well short of a killed-loop
    # test's `STARTED_WITHIN` (670 R14).
    MEET_WITHIN = 30


    def meet(folder: Path, count: int) -> dict:
        """A `fake_claude()` plan's `meet` entry: each session given it writes its own marker in
        `folder` as it starts, then waits until `count` markers are there, up to `MEET_WITHIN`, and
        logs whether they were (`met`)."""
        return {"dir": str(folder), "count": count, "within": MEET_WITHIN}


    def fake_claude(tmp_path: Path, monkeypatch, plan: dict | None = None):''')
    rep('''    replying nothing (596 R12). Returns a reader of the calls it finished,
        each with `agent`, `change`, `start`, `end`, `prompt` and `markers`, the loops' markers
        (`AUTOPILOT_RUN_ENV`, `TRAIN_RUN_ENV`) its env held, by name (228 R2)."""''',
    '''    replying nothing (596 R12); `meet`, a rendezvous `meet()` gives, met before any `sleep`.
        Returns a reader of the calls it finished, each with `agent`, `change`, `start`, `end`,
        `prompt`, `markers`, the loops' markers (`AUTOPILOT_RUN_ENV`, `TRAIN_RUN_ENV`) its env held,
        by name (228 R2), and `met`, whether its `meet` was met (`None` with none)."""''')
    p.write_text(t)
    EOF
    uv run --group dev ruff format -q tests/train_driver.py; time uv run --group dev pytest -q tests/test_train.py::test_train_run_starts_a_rounds_reviewers_together tests/test_train.py::test_the_loop_runs_a_pairs_steps_in_one_group 2>&1 | grep -E "^E  |passed|failed|Error" | head -4
Exit: 0
Stages: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 21, in <module>
      File "<stdin>", line 5, in rep
    AssertionError:     f.write(json.dumps({"agent": agent, "change": cwd.name,
    ImportError while importing test module '<path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits/tests/test_train.py'.
    E   ImportError: cannot import name 'meet' from 'train_driver' (<path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits/tests/train_driver.py)
    uv run --group dev pytest -q   2>&1  0.22s user 0.03s system 97% cpu 0.255 total
    grep -E "^E  |passed|failed|Error"  0.00s user 0.00s system 2% cpu 0.255 total
    head -4  0.00s user 0.00s system 0% cpu 0.254 total

### Call 100

Command:
    cat > /tmp/b670/meet.py <<'PYEOF'
    from pathlib import Path
    p = Path("tests/train_driver.py"); t = p.read_text()
    BS = "\\"
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:60]
        t = t.replace(old, new)
    rep('''            time.sleep(0.2)
    time.sleep(entry.get("sleep", 0))
    ''', '''            time.sleep(0.2)
    met = None
    if entry.get("meet"):
        folder, count = Path(entry["meet"]["dir"]), entry["meet"]["count"]
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f"{cwd.name}-{agent}-{os.getpid()}").write_text("here@@n", encoding="utf-8")
        until = time.monotonic() + entry["meet"]["within"]
        while len(list(folder.iterdir())) < count and time.monotonic() < until:
            time.sleep(0.05)
        met = len(list(folder.iterdir())) >= count
    time.sleep(entry.get("sleep", 0))
    '''.replace("@@", BS + BS))
    rep('''                        "prompt": argv[argv.index("-p") + 1], "markers": markers}) + "@@n")'''.replace("@@", BS + BS),
    '''                        "prompt": argv[argv.index("-p") + 1], "markers": markers,
                            "met": met}) + "@@n")'''.replace("@@", BS + BS))
    rep('''def fake_claude(tmp_path: Path, monkeypatch, plan: dict | None = None):''',
    '''# How long a session given `meet` waits for the others, in seconds: a bound on a fault, never a
    # pause, since sessions started together are all there at once; well short of a killed-loop
    # test's `STARTED_WITHIN` (670 R14).
    MEET_WITHIN = 30


    def meet(folder: Path, count: int) -> dict:
        """A `fake_claude()` plan's `meet` entry: each session given it writes its own marker in
        `folder` as it starts, then waits until `count` markers are there, up to `MEET_WITHIN`, and
        logs whether they were (`met`)."""
        return {"dir": str(folder), "count": count, "within": MEET_WITHIN}


    def fake_claude(tmp_path: Path, monkeypatch, plan: dict | None = None):''')
    rep('''    replying nothing (596 R12). Returns a reader of the calls it finished,
        each with `agent`, `change`, `start`, `end`, `prompt` and `markers`, the loops' markers
        (`AUTOPILOT_RUN_ENV`, `TRAIN_RUN_ENV`) its env held, by name (228 R2)."""''',
    '''    replying nothing (596 R12); `meet`, a rendezvous `meet()` gives, met before any `sleep`.
        Returns a reader of the calls it finished, each with `agent`, `change`, `start`, `end`,
        `prompt`, `markers`, the loops' markers (`AUTOPILOT_RUN_ENV`, `TRAIN_RUN_ENV`) its env held,
        by name (228 R2), and `met`, whether its `meet` was met (`None` with none)."""''')
    p.write_text(t)
    PYEOF
    python3 /tmp/b670/meet.py && uv run --group dev ruff format -q tests/train_driver.py && python3 -c "
    import sys; sys.path.insert(0,'tests')
    import importlib.util
    s=importlib.util.spec_from_file_location('td','tests/train_driver.py')
    " && git diff tests/train_driver.py | head -40
Exit: 0
Stages: 0 0
Output:
     with open(os.environ["TRAIN_AGENTS_LOG"], "a", encoding="utf-8") as f:
         f.write(json.dumps({"agent": agent, "change": cwd.name, "start": start, "end": time.time(),
    -                        "prompt": argv[argv.index("-p") + 1], "markers": markers}) + "\\n")
    +                        "prompt": argv[argv.index("-p") + 1], "markers": markers,
    +                        "met": met}) + "\\n")
     if entry.get("exit"):
         print("the session failed", file=sys.stderr)
         sys.exit(entry["exit"])
    @@ -405,6 +415,19 @@ print(json.dumps({"type": "result", "is_error": False, "result": reply}))
     """


    +# How long a session given `meet` waits for the others, in seconds: a bound on a fault, never a
    +# pause, since sessions started together are all there at once; well short of a killed-loop
    +# test's `STARTED_WITHIN` (670 R14).
    +MEET_WITHIN = 30
    +
    +
    +def meet(folder: Path, count: int) -> dict:
    +    """A `fake_claude()` plan's `meet` entry: each session given it writes its own marker in

### Call 101

Command:
    time uv run --group dev pytest -q tests/test_train.py::test_train_run_starts_a_rounds_reviewers_together tests/test_train.py::test_the_loop_runs_a_pairs_steps_in_one_group --durations=2 2>&1 | grep -E "^E  |passed|failed|Error|s call" | head -6
Exit: 0
Stages: 0
Output:
    25.48s call     tests/test_train.py::test_the_loop_runs_a_pairs_steps_in_one_group
    10.37s call     tests/test_train.py::test_train_run_starts_a_rounds_reviewers_together
    2 passed in 36.28s
    uv run --group dev pytest -q   --durations=2 2>&1  20.02s user 14.49s system 94% cpu 36.409 total
    grep -E "^E  |passed|failed|Error|s call"  0.01s user 0.02s system 0% cpu 36.410 total
    head -6  0.00s user 0.00s system 0% cpu 36.409 total

### Call 102

Command:
    uv run --group dev pytest -q tests/test_train.py::test_train_run_starts_a_rounds_reviewers_together tests/test_train.py::test_the_loop_runs_a_pairs_steps_in_one_group 2>&1 | grep -E "^E  +AssertionError|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ('together', [{'agent': 'reviewer-docs', 'change': '002-second', 'start': 1798507526.275062, 'end': 1798507526.275342,... ...}, {'agent': 'reviewer-code', 'change': '002-second', 'start': 1798507526.260973, 'end': 17
    E       AssertionError: ('together', [{'agent': 'builder', 'change': '001-aa', 'start': 1798507542.095671, 'end': 1798507542.1077309, ...}, {'agent': 'builder', 'change': '003-cc', 'start': 1798507542.0941498, 'end': 1798507542.158379, ...}
    2 failed in 36.72s

### Call 103

Command:
    for n in test_two_gates_with_a_limit_of_one_run_one_after_the_other test_a_killed_gate_frees_its_slot test_a_killed_check_frees_its_slot; do a=$(grep -n "def $n" tests/test_factory_gate.py | cut -d: -f1); sed -n "$((a-3)),$((a+45))p" tests/test_factory_gate.py | awk 'NR>3 && /^(@|def )/ && !/def '$n'/{exit} {print}'; echo =====; done
Exit: 0
Output:
                assert time.monotonic() < deadline, "the command never started"
                time.sleep(0.05)
            check.kill()
            check.wait()
            start = time.monotonic()
            with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME) as (
                slot,
                _,
            ):
                assert slot == 0
            assert time.monotonic() - start < 2, "the slot outlived its check"
        finally:
            import contextlib
            import signal

            with contextlib.suppress(ProcessLookupError, PermissionError):
                os.killpg(check.pid, signal.SIGKILL)


    =====

### Call 104

Command:
    grep -n "^STAMP" -A10 tests/test_factory_gate.py; grep -n "def machine_slots" -A30 plugins/factory/scripts/machine_pool.py | head -50
Exit: 0
Stages: 0 0
Output:
    524-    While it waits it keeps a ticket at `level` (`land` or `normal`), of its kind and need, with
    525-    the dependents `gate_dependents()` counts once, and takes its slots only when `take_plan()`
    526-    gives them; the ticket goes once it holds them, and on every other way out. Slots found free
    527-    under pressure are let go at once and memory read again every `MEMORY_POLL` (237 R8, R10), by
    528-    the head and by a step behind it alike (317): with none of its slots free, memory is not read.
    529-    Each wait says so once, on stderr, and the place line again when the place or the level
    530-    changes; the waits share one clock of at most `wait` seconds (`SLOT_WAIT` when not given; an
    531-    agent's command waits `COMMAND_WAIT`, 363 R7): past it, `SlotWaitExpired`
    532-    (`MemoryWaitExpired` when its slots were free but memory short) is raised as the block is
    533-    entered, holding nothing. Outside a git repo there is no pool: `(None, 0.0)`, and the step
    534-    runs unlimited, with no memory wait.
    535-
    536-    What it publishes (359), none of which changes when the step starts: its ticket's `cause`
    537-    each time the reason it waits changes (R2), each memory reading (R5), a hold for as long as
    538-    it holds its slots (R4), and, for `step` (the command, `kind` when not given) with a change
    539-    folder `record`, the wait's row once it waited past the grace, taken or run out (R10).
    540-    And, with a `record`, what the block used once it held it, on every way out of it (360 R1,
    541-    R3), by `_use_end()`: a wait that ran out held nothing and writes none (R4). Measuring adds
    542-    no wait and no lock, and changes no weight, share or slot taken (R6). A caller whose work ran
    543-    to its end sets `done["ran"]` inside the block, and a block that left without raising then

### Call 105

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_gate.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('''    (a, b) = times.values()
        overlap = a["start"] < b["end"] and b["start"] < a["end"]
        waiting = [err for _, err in done if "waiting for a gate slot" in err]
        assert not overlap, times
        assert len(waiting) == 1 and "(1 of 1 in use)" in waiting[0], done
        waited = max(outs, key=lambda o: o["waited"])
        assert waited["waited"] >= 0.5 and waited["seconds"] < 1.8, outs
        assert min(o["waited"] for o in outs) == 0.0''', '''    (a, b) = times.values()
        overlap = a["start"] < b["end"] and b["start"] < a["end"]
        waiting = [err for _, err in done if "waiting for a gate slot" in err]
        assert not overlap, times
        assert len(waiting) == 1 and "(1 of 1 in use)" in waiting[0], done
        waited = max(outs, key=lambda o: o["waited"])
        # Its time is its own command's run and what starts it, never its wait (670 R15).
        own = times[(other if waited is outs[1] else root).name]
        assert waited["waited"] >= 0.5, outs
        assert waited["seconds"] < own["end"] - own["start"] + waited["waited"], (outs, times)
        assert min(o["waited"] for o in outs) == 0.0''')
    rep('''    root = tmp_path / "repo"
        root.mkdir()
        _git(root, "init", "-q", "-b", "main")
        child = subprocess.Popen(
            [sys.executable, "-c", HOLD, str(FACTORY_PY), str(root)],
            stdout=subprocess.PIPE, encoding="utf-8",
        )  # fmt: skip
        try:''', '''    import time

        root = tmp_path / "repo"
        root.mkdir()
        _git(root, "init", "-q", "-b", "main")
        born = time.monotonic()
        child = subprocess.Popen(
            [sys.executable, "-c", HOLD, str(FACTORY_PY), str(root)],
            stdout=subprocess.PIPE, encoding="utf-8",
        )  # fmt: skip
        try:''')
    rep('''    finally:
            child.kill()
            child.wait()
        import time

        start = time.monotonic()
        with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME) as (
            slot,
            waited,
        ):
            assert slot == 0
        assert time.monotonic() - start < 2, "the slot outlived its gate"
        assert lock.is_file(), "the file stays; only the lock goes"''', '''    finally:
            child.kill()
            child.wait()
        lived = time.monotonic() - born
        with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME) as (
            slot,
            waited,
        ):
            assert slot == 0
        # A killed holder's lock may go a moment late, never later than the holder lived (670 R15).
        assert waited <= lived, ("the slot outlived its gate", waited, lived)
        assert lock.is_file(), "the file stays; only the lock goes"''')
    rep('''    _gate_config(root, f'touch "{started.as_posix()}"; sleep 30')
        check = subprocess.Popen(''', '''    _gate_config(root, f'touch "{started.as_posix()}"; sleep 30')
        born = time.monotonic()
        check = subprocess.Popen(''')
    rep('''        check.kill()
            check.wait()
            start = time.monotonic()
            with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME) as (
                slot,
                _,
            ):
                assert slot == 0
            assert time.monotonic() - start < 2, "the slot outlived its check"''', '''        check.kill()
            check.wait()
            lived = time.monotonic() - born
            with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME) as (
                slot,
                waited,
            ):
                assert slot == 0
            # Never later than the killed `check` lived (670 R15).
            assert waited <= lived, ("the slot outlived its check", waited, lived)''')
    p.write_text(t)
    EOF
    uv run --group dev ruff format -q tests/test_factory_gate.py; uv run --group dev ruff check -q tests/test_factory_gate.py; time uv run --group dev pytest -q tests/test_factory_gate.py -k "test_two_gates_with_a_limit_of_one_run_one_after_the_other or test_a_killed_gate_frees_its_slot or test_a_killed_check_frees_its_slot" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0
Output:
    3 passed, 248 deselected in 3.42s
    uv run --group dev pytest -q tests/test_factory_gate.py -k  2>&1  0.92s user 0.52s system 40% cpu 3.531 total
    grep -E "^E  |passed|failed"  0.00s user 0.00s system 0% cpu 3.532 total
    head  0.00s user 0.00s system 0% cpu 3.531 total
    [This command modified 1 file you've previously read: tests/test_factory_gate.py. Call Read before editing.]

### Call 106

Command:
    for n in test_a_killed_hand_gate_frees_its_slot test_new_claims_a_number_while_a_hand_gate_waits; do a=$(grep -n "def $n" tests/test_hand_gate.py | cut -d: -f1); sed -n "$((a-2)),$((a+50))p" tests/test_hand_gate.py | awk 'NR>3 && /^(@|def )/ && !/def '$n'/{exit} {print}'; echo =====; done
Exit: 0
Output:
            assert "waiting for a gate slot" in line, line
            took = threading.Event()

            def claim() -> None:
                with sdlc.closing._main_lock(repo):
                    took.set()

            threading.Thread(target=claim, daemon=True).start()
            assert took.wait(2), "a waiting hand gate blocked `new`"
        finally:
            child.kill()
            child.wait()
            out, err = gate.communicate(timeout=30)
        assert gate.returncode == 0 and json.loads(out)["slot"] == 0, (out, err)


    # ---------------------------------------------------------------- a factory run at test (145 R7)


    =====

### Call 107

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_hand_gate.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('''    import time

        child = _hold(HOLD_HAND, str(SDLC_PY), str(repo))
        lock = _common(repo) / "sdlc-factory-gate-0.lock"''', '''    import time

        born = time.monotonic()
        child = _hold(HOLD_HAND, str(SDLC_PY), str(repo))
        lock = _common(repo) / "sdlc-factory-gate-0.lock"''')
    rep('''        child.kill()
            child.wait()
        start = time.monotonic()
        with factory.machine_pool.machine_slots(repo, factory.machine_pool.machine_of(1), NAME) as (
            slot,
            _,
        ):
            assert slot == 0
        assert time.monotonic() - start < 2, "the slot outlived its gate"
        assert lock.is_file()''', '''        child.kill()
            child.wait()
        lived = time.monotonic() - born
        with factory.machine_pool.machine_slots(repo, factory.machine_pool.machine_of(1), NAME) as (
            slot,
            waited,
        ):
            assert slot == 0
        # A killed holder's lock may go a moment late, never later than the holder lived (670 R15).
        assert waited <= lived, ("the slot outlived its gate", waited, lived)
        assert lock.is_file()''')
    rep('''        threading.Thread(target=claim, daemon=True).start()
            assert took.wait(2), "a waiting hand gate blocked `new`"
        finally:''', '''        threading.Thread(target=claim, daemon=True).start()
            # A bound on a hang, well inside the holder's 60 s: the claim is told by the gate still
            # waiting when it is taken, never by how soon (670 R15).
            assert took.wait(30), "a waiting hand gate blocked `new`"
            assert gate.poll() is None, "taken while the hand gate still waits"
        finally:''')
    p.write_text(t)
    EOF
    time uv run --group dev pytest -q tests/test_hand_gate.py -k "test_a_killed_hand_gate_frees_its_slot or test_new_claims_a_number_while_a_hand_gate_waits" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0
Output:
    2 passed, 90 deselected in 1.32s
    uv run --group dev pytest -q tests/test_hand_gate.py -k  2>&1  0.59s user 0.33s system 62% cpu 1.485 total
    grep -E "^E  |passed|failed"  0.00s user 0.01s system 0% cpu 1.486 total
    head  0.00s user 0.00s system 0% cpu 1.485 total

### Call 108

Command:
    git show HEAD:tests/test_remote_gate.py | sed -n 700,760p; echo ====; git show HEAD:tests/test_factory_park.py | sed -n 370,412p
Exit: 0
Output:
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        start = time.monotonic()
        with factory.machine_pool.machine_slots(
            root, factory.machine_pool.machine_of(1), "009-other"
        ) as (slot, _):
            assert slot == 0
            with (
                pytest.raises(factory.SlotWaitExpired) as e,
                factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME),
            ):
                raise AssertionError("no slot was free")
        assert e.value.waited >= 0.3 and time.monotonic() - start < 5
        with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME) as (
            slot,
            _,
        ):
            assert slot == 0, "the slot it gave up on is free once its holder is done"


    def test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1(tmp_path, capfd, monkeypatch) -> None:

### Call 109

Command:
    sed -n 560,700p plugins/factory/scripts/machine_pool.py | grep -n "SLOT_POLL\|SLOT_WAIT\|SLOT_GRACE\|sleep\|_try_lock\|monotonic\|SlotWaitExpired\|waited" 
Exit: 0
Stages: 0 0
Output:
    20:    limit = factory.SLOT_WAIT if wait is None else wait
    56:    start, fds, taken, token, ticket_fd = time.monotonic(), [], None, None, None
    58:    # The seconds waited under each cause, each poll's time charged to the cause it decided.
    65:        now = time.monotonic()
    82:        if holds_at is None or time.monotonic() - holds_at >= factory.MEMORY_POLL:
    83:            holds, holds_at = _live_holds(where), time.monotonic()
    107:            if taken is None and not said and time.monotonic() - start < factory.SLOT_GRACE:
    108:                time.sleep(factory.SLOT_GRACE_POLL)
    128:                if time.monotonic() - start >= limit:
    131:                    waited = round(time.monotonic() - start, 1)
    132:                    raise factory.MemoryWaitExpired(waited, factory._LAST_READING.get("reading"))
    133:                time.sleep(factory.MEMORY_POLL)
    138:            # behind another session doing the same could last until `SLOT_WAIT`, and the slots

### Call 110

Command:
    sed -n 615,740p plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
                        # so it starts, and every CPU wait still ends.
                        busy, short, stalled = reading["load"] + owed, owed > 0, False
                    else:
                        busy, stalled = max(reading["load"], reserved) + owed, reading["stalled"]
                        short = stalled or busy + cores > usable_cores()
                    if short:
                        for k in taken or []:
                            factory._unlock(fds[k])
                        taken = None
                        if cause != "cpu":
                            _note_ticket(where, token, cores=cores)
                        charge("cpu", in_line or cpu_wait(
                            cores, reading["load"], stalled, reserved, owed, usable_cores(),
                            [(h, _hold_cores(h, slots)) for h in live],
                            _first_waiting(where, queue[:place]) if owed else None,
                        ))  # fmt: skip
                        if not cpu_said:
                            stall = "; CPU is stalled" if stalled else ""
                            booked = (reserved or 0.0) + owed
                            print(f"{change}: waiting for cores ({booked:.1f} of {usable_cores()} "

### Call 111

Command:
    a=$(grep -n "def test_a_waiting_gate_says_its_place" tests/test_gate_queue.py | cut -d: -f1); sed -n "$((a-30)),$((a+50))p" tests/test_gate_queue.py; grep -n "SLOT_POLL\b\|SLOT_GRACE_POLL\|SLOT_GRACE\b\|SLOT_WAIT\b" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
            ("1", "normal", "0"),
            ("2", "normal", "0"),
            ("2", "urgent", "0"),
        ], err


    # ---------------------------------------------------------------- the person's urgent (R7, R8)


    def _urgent_file(root: Path) -> Path:
        return _common(root) / factory.run_records.URGENT_FILE

    530:SLOT_WAIT = 2 * GATE_TIMEOUT
    7064:SLOT_POLL = 0.25
    7065:# How long a gate that finds too few slots free tries again, every `SLOT_GRACE_POLL`, before it
    7068:SLOT_GRACE = 0.25
    7069:SLOT_GRACE_POLL = 0.01
    7438:    """`machine_slots()` waited `SLOT_WAIT` seconds without its weight free: `waited`, the
    7448:    `SLOT_WAIT` (237 R9): a `SlotWaitExpired`, so every handler of one catches it, naming
    7791:    `busy:` line on stderr (222 R14). A wait for a slot past `SLOT_WAIT` exits 1 (R12). Where a

### Call 112

Command:
    grep -n "def _until" -A10 tests/test_gate_queue.py; grep -n "_busy_for" tests/test_machine.py | head; a=$(grep -n "def _busy_for" tests/test_machine.py | cut -d: -f1); sed -n "$((a-5)),$((a+30))p" tests/test_machine.py
Exit: 0
Output:
        finally:
            timer.cancel()
            stack.close()


    WAIT_STEPS = {"gate": "gate", "check": "check", "accept": "accept", "precheck": "precheck",
                  "agent": "agent"}  # fmt: skip


    @pytest.mark.parametrize("kind", list(WAIT_STEPS))
    def test_each_heavy_step_records_its_wait(tmp_path, monkeypatch, kind) -> None:
        """359 R10: a step that waited past the grace appends one row to its change's
        `runs/machine-waits.jsonl`: its step and kind, since and until, the seconds under each cause,
        and that it took its slots."""
        root, _, _ = _step_change(tmp_path, monkeypatch, kind)
        folder = root / ".sdlc" / "work" / NAME
        monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
        # The pool is let go 0.6 s after the step first asks for its slots, past the grace, never on a
        # clock started before it: a step slow to reach its slots on a busy machine still waits.
        real, timers, stack = factory.machine_pool.machine_slots, [], ExitStack()

### Call 113

Command:
    sed -n 1575,1665p tests/test_machine.py; sed -n 1895,1930p tests/test_machine.py
Exit: 0
Output:
            STEPS["land-build"](root)
        capfd.readouterr()
        assert [r["step"] for r in _rows(folder)] == ["build"]
        assert [r["step"] for r in _use_rows(folder)] == ["build"]
        assert SDLC.retro.WAIT_STEPS[:2] == ("gate", "build")


    @pytest.mark.portable
    def test_resolve_records_hold_machine_use() -> None:
        """360 R8: a use row written mid-rebase is staged by `resolve --continue`."""
        assert factory.run_records.MACHINE_USE in factory.RESOLVE_RECORDS


    # ---------------------------------------------------------------- 363: an agent's commands take
    # its weight, not its session. A session `factory.py agent` starts is given
    # `CLAUDE_CODE_SHELL_PREFIX`, naming a wrapper of its own that hands each script Claude Code runs
    # to `command-run`, which holds one agent slot for a Bash call's life; where that can't be relied
    # on, the session holds its weight for its whole life, as before.

    STREAM = ROOT / "tests" / "fixtures" / "stream-bash-calls.jsonl"

### Call 114

Command:
    sed -n 1540,1574p tests/test_machine.py
Exit: 0
Output:
            if not timers:
                timers.append(threading.Timer(0.6, stack.close))
                timers[0].start()
            return real(*args, **kwargs)

        monkeypatch.setattr(factory.machine_pool, "machine_slots", asking)
        _hold_all(stack, root, 6)
        try:
            STEPS[kind](root)
        finally:
            for timer in timers:
                timer.cancel()
            stack.close()
        [row] = _rows(folder)
        assert row["step"] == WAIT_STEPS[kind] and row["took"] is True, row
        kinds = {"agent": "agent", "accept": "accept", "precheck": "accept"}
        assert row["kind"] == kinds.get(kind, "gate"), row
        assert row["pool"] >= 0.5 and row["memory"] == 0, row
        since = datetime.strptime(row["since"], "%Y-%m-%dT%H:%M:%SZ")
        assert since <= datetime.strptime(row["until"], "%Y-%m-%dT%H:%M:%SZ")

### Call 115

Command:
    grep -n "def _note_cause" -A22 plugins/factory/scripts/machine_pool.py | head -30; grep -n "def _hold_all" -A12 tests/test_machine.py; grep -n "def _common\|_common(" tests/test_machine.py | head -3
Exit: 0
Stages: 0 0
Output:
    217-        data = json.loads(path.read_text(encoding="utf-8"))
    218-        if isinstance(data, dict):
    219-            factory._record_write(path, json.dumps({**data, **fields}))
    220-    except (OSError, ValueError):
    791:def _hold_all(stack: ExitStack, root: Path, slots: int) -> None:
    792-    """Hold every slot of a pool of `slots` from this process, as steps elsewhere would."""
    793-    for k in range(slots):
    794-        fd = os.open(_common(root) / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT)
    795-        stack.callback(os.close, fd)
    796-        assert factory._try_lock(fd)
    797-        stack.callback(factory._unlock, fd)
    798-
    799-
    800-def _files(folder: Path) -> dict[str, bytes]:
    801-    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in sorted(folder.rglob("*"))
    802-            if p.is_file()}  # fmt: skip
    803-
    606:    where = _common(root)
    677:            fd = os.open(_common(root) / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT)
    697:        (_common(root) / factory.run_records.MACHINE_READING).read_text(encoding="utf-8")

### Call 116

Command:
    grep -n "^import threading\|^import json\|^from contextlib" tests/test_machine.py; python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py"); t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (old[:70], t.count(old))
        t = t.replace(old, new)
    rep('''@contextmanager
    def _busy_for(root: Path, slots: int, seconds: float):
        """Hold every slot of the pool from this process, letting them go after `seconds`."""
        import threading

        stack = ExitStack()
        _hold_all(stack, root, slots)
        timer = threading.Timer(seconds, stack.close)
        timer.start()
        try:
            yield
        finally:
            timer.cancel()
            stack.close()
    ''', '''# How long `_busy_for()` holds the pool when no step says it waits, in seconds: a bound on a
    # fault, never a pause, since a step that waits says so once past the grace.
    BUSY_WITHIN = 30


    def _waits_said(root: Path) -> bool:
        """Whether a ticket in the pool says why its step waits, which it does once past the grace."""
        for path in _common(root).glob(factory.run_records.TICKET_GLOB):
            try:
                if "cause" in json.loads(path.read_text(encoding="utf-8")):
                    return True
            except (OSError, ValueError):
                continue
        return False


    @contextmanager
    def _busy_for(root: Path, slots: int):
        """Hold every slot of the pool from this process until a step waiting on it says why, past
        the grace, never on a clock started before the step asks (670 R15); past `BUSY_WITHIN`
        anyway."""
        stack, stop = ExitStack(), threading.Event()
        _hold_all(stack, root, slots)

        def watch() -> None:
            until = time.monotonic() + BUSY_WITHIN
            while not stop.wait(0.02) and time.monotonic() < until:
                if _waits_said(root):
                    break
            stack.close()

        watcher = threading.Thread(target=watch, daemon=True)
        watcher.start()
        try:
            yield
        finally:
            stop.set()
            watcher.join()
            stack.close()
    ''')
    rep("_busy_for(root, 6, 0.6)", "_busy_for(root, 6)", 4)
    p.write_text(t)
    EOF
    grep -n "^import time\|^import threading" tests/test_machine.py
Exit: 0
Output:
    9:import json
    16:import threading
    17:from contextlib import ExitStack, contextmanager, suppress
    16:import threading

### Call 117

Command:
    sed -n 8,20p tests/test_machine.py
Exit: 0
Output:
    import inspect
    import json
    import os
    import re
    import shlex
    import shutil
    import subprocess
    import sys
    import threading
    from contextlib import ExitStack, contextmanager, suppress
    from datetime import datetime, timedelta
    from pathlib import Path

### Call 118

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py"); t = p.read_text()
    t = t.replace("import sys\nimport threading\nfrom contextlib", "import sys\nimport threading\nimport time\nfrom contextlib", 1)
    p.write_text(t)
    EOF
    uv run --group dev ruff check tests/test_machine.py | tail -3; time uv run --group dev pytest -q tests/test_machine.py -k "test_a_step_that_never_waited_records_nothing or test_a_second_wait_adds_a_row_and_keeps_the_first or test_a_landing_build_is_its_own_step" --durations=3 2>&1 | grep -E "^E  |passed|failed|s call" | head
Exit: 0
Stages: 0
Output:
    All checks passed!
    1.37s call     tests/test_machine.py::test_a_second_wait_adds_a_row_and_keeps_the_first
    0.75s call     tests/test_machine.py::test_a_step_that_never_waited_records_nothing
    0.73s call     tests/test_machine.py::test_a_landing_build_is_its_own_step
    3 passed, 637 deselected in 3.19s
    uv run --group dev pytest -q tests/test_machine.py -k  --durations=3 2>&1  0.88s user 0.54s system 42% cpu 3.299 total
    grep -E "^E  |passed|failed|s call"  0.00s user 0.00s system 0% cpu 3.300 total
    head  0.00s user 0.00s system 0% cpu 3.299 total

### Call 119

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "test_a_step_that_never_waited_records_nothing or test_a_second_wait_adds_a_row_and_keeps_the_first or test_a_landing_build_is_its_own_step" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E           assert 0.0 > 0
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-4190/test_a_second_wait_adds_a_row_0/repo/.sdlc/work/008-reopen-drafts/runs/machine-waits.j
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-4190/test_a_landing_build_is_its_ow0/repo/.sdlc/work/008-reopen-drafts/runs/machine-waits.j
    3 failed, 637 deselected in 1.30s

### Call 120

Command:
    grep -n "SLOT_WAIT\|SLOT_POLL\|SLOT_GRACE\b" tests/test_machine.py | head -60
Exit: 0
Stages: 0 0
Output:
    4114:    monkeypatch.setattr(factory, "SLOT_WAIT", 0.5)
    4169:    monkeypatch.setattr(factory, "SLOT_WAIT", 10)
    4405:    monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
    4430:    sessions wait on their checks, so a CPU wait between them would last until `SLOT_WAIT`."""
    4455:    monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
    4469:    monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
    4480:    until `SLOT_WAIT` runs out rather than start ahead of it."""
    4501:    monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
    4569:    monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
    4598:    monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
    4650:    """370 R8: with the pool full, a fit gate waits on the same `SLOT_WAIT` clock and past it
    4653:    monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
    4707:    monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
    4776:    admitted at once rather than waiting out `SLOT_WAIT`, and the gate starts once the command
    4780:    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    4849:    monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
    4925:    """419 R11: with every slot held past `SLOT_WAIT`, the unrun mend runs no session and records
    4929:    monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
    6075:    monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
    6098:    monkeypatch.setattr(factory, "SLOT_POLL", 0.01)

### Call 121

Command:
    python3 - <<'EOF'
    import ast, re
    from pathlib import Path
    src = Path("tests/test_machine.py").read_text()
    tree = ast.parse(src)
    lines = src.splitlines()
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            body = "\n".join(lines[node.lineno-1:node.end_lineno])
            m = re.findall(r'"SLOT_WAIT", ([\d.]+)', body)
            if m:
                sig = [k for k in ("Expired", "_no_room", "took\"] is False", "== 1", "gives up", "runs out", "ran out", "SLOT_POLL", "pool\"] >=", "waited") if k in body]
                print(node.lineno, node.name, m, sig)
    EOF
Exit: 0
Output:
    1434 test_each_memory_reading_is_kept_for_the_board ['0.2'] ['Expired']
    1616 test_an_expired_wait_is_recorded ['0.4'] ['took"] is False', '== 1', 'ran out', 'pool"] >=']
    1819 test_a_wait_that_runs_out_writes_no_use_row ['0.3'] ['== 1']
    2722 test_a_check_inside_a_held_command_counts_its_hold ['0.3'] []
    3187 test_a_session_with_command_slots_waits_for_nothing ['0.3'] []
    3474 test_a_gate_never_waits_behind_a_thinking_session ['0.3'] ['Expired', 'waited']
    3542 test_a_ui_reviews_screenshots_wait_for_their_two_slots ['0.3'] ['== 1']
    4110 _fit_pool ['0.5'] []
    4162 test_a_step_waits_while_its_cores_dont_fit ['10'] ['== 1', 'waited']
    4399 test_declared_cores_count_above_the_load ['0.3'] ['Expired', 'waited']
    4450 test_a_later_step_never_overtakes_a_head_waiting_for_cores ['0.3'] ['waited']
    4465 test_a_lone_step_never_overtakes_a_head_waiting_for_cores ['0.3'] ['waited']
    4495 test_a_step_never_counts_the_cores_a_step_behind_it_waits_for ['0.3'] ['waited']
    4564 test_a_gate_on_its_fixed_weight_still_waits_for_a_turn ['0.3'] ['Expired', 'waited']
    4594 test_a_fit_gate_that_falls_back_needs_a_turn_again ['0.3'] ['Expired']
    4649 test_a_fit_gate_with_no_room_gives_up_at_the_slot_wait ['0.3'] ['Expired', '_no_room']
    4702 test_a_fit_gate_with_the_turn_held_still_reads_memory ['0.3'] ['Expired']
    4843 test_a_fixed_gate_never_starts_ahead_of_a_fit_gate_waiting_on_cores ['0.3'] ['Expired']
    4922 test_an_unrun_mend_past_its_wait_spends_nothing ['0.3'] ['== 1']
    6069 test_the_cores_booked_wait_of_2026_12_28_is_written ['0.3'] ['Expired']

### Call 122

Command:
    for l in 1570 1600 4271; do echo "== $l"; git show HEAD:tests/test_machine.py | sed -n "$((l-3)),$((l+1))p"; done; git show HEAD:tests/test_machine.py | grep -n 'pool"\] >=\|"pool"\]\s*>=' ; grep -n "def _no_room" -A15 tests/test_machine.py | head -20
Exit: 0
Output:
        assert row["step"] == WAIT_STEPS[kind] and row["took"] is True, row
        kinds = {"agent": "agent", "accept": "accept", "precheck": "accept"}
        assert row["kind"] == kinds.get(kind, "gate"), row
        assert row["pool"] >= 0.5 and row["memory"] == 0, row
        since = datetime.strptime(row["since"], "%Y-%m-%dT%H:%M:%SZ")
    == 1600
            _hold_all(stack, root, 6)
            assert STEPS["check"](root) == 1
        [row] = _rows(folder)
        assert row["took"] is False and row["step"] == "check" and row["pool"] >= 0.3, row

    == 4271
        assert not isinstance(e.value, factory.MemoryWaitExpired)
        assert "gate slots came free" in str(e.value)
        [row] = _rows(record)
        assert row["took"] is False and row["pool"] >= 0.4 and row["memory"] == 0, row

    1570:    assert row["pool"] >= 0.5 and row["memory"] == 0, row
    1600:    assert row["took"] is False and row["step"] == "check" and row["pool"] >= 0.3, row
    4271:    assert row["took"] is False and row["pool"] >= 0.4 and row["memory"] == 0, row

### Call 123

Command:
    python3 - <<'EOF'
    import ast, re
    from pathlib import Path
    src = Path("tests/test_machine.py").read_text()
    tree = ast.parse(src)
    lines = src.splitlines()
    names = ["test_one_turn_bounds_the_gates_at_once","test_agents_never_fill_the_room_a_check_needs","_pool_of_18","test_a_check_inside_a_held_command_counts_its_hold","test_a_session_with_command_slots_waits_for_nothing","_fit_pool","test_a_later_step_never_overtakes_a_head_waiting_for_cores","test_a_lone_step_never_overtakes_a_head_waiting_for_cores","test_a_step_never_counts_the_cores_a_step_behind_it_waits_for"]
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in names:
            print("\n".join(lines[node.lineno-1:node.end_lineno]))
            print("-----")
    EOF
Exit: 0
Output:
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        _seed(root, "agent", "land", 2.0)
        _readings(monkeypatch, 0.0)
        where = _common(root)
        holds = {"1-a": _held_by("001-a", 5.0)} if live else {}
        token, fd = factory.machine_pool._take_ticket(where, "002-behind", "normal", 0, "gate", 2)
        try:
            factory.machine_pool._note_ticket(where, token, cores=4.0)
            factory.machine_pool._note_cause(where, token, "cpu")
            with (
                _declared(root, holds),
                factory.machine_pool.machine_slots(root, machine, "008-x", "agent", "land") as (
                    _,
                    waited,
                ),
            ):
                assert waited == 0.0 and _mine(root, "008-x")["admitted"] == "fit"
        finally:
            factory.machine_pool._drop_ticket(where, token, fd)
    -----

### Call 124

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    p = Path("tests/test_machine.py"); t = p.read_text()
    n0 = t.count('"SLOT_WAIT", 0.3)')
    t, n = re.subn(r'(?m)^( *)monkeypatch\.setattr\(factory, "SLOT_WAIT", 0\.(3|4|5)\)$',
                  r'\1monkeypatch.setattr(factory, "SLOT_POLL", 0.02)\n\1monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)', t)
    print("replaced", n, "of 0.3:", n0)
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('''    assert row["took"] is False and row["step"] == "check" and row["pool"] >= 0.3, row''',
        '''    assert row["took"] is False and row["step"] == "check" and row["pool"] >= 0.2, row''')
    rep('''    assert row["took"] is False and row["pool"] >= 0.4 and row["memory"] == 0, row''',
        '''    assert row["took"] is False and row["pool"] >= 0.2 and row["memory"] == 0, row''')
    rep('''    monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
        # The pool is let go 0.6 s after the step first asks for its slots, past the grace, never on a
        # clock started before it: a step slow to reach its slots on a busy machine still waits.
        real, timers, stack = factory.machine_pool.machine_slots, [], ExitStack()

        def asking(*args, **kwargs):
            if not timers:
                timers.append(threading.Timer(0.6, stack.close))
                timers[0].start()
            return real(*args, **kwargs)

        monkeypatch.setattr(factory.machine_pool, "machine_slots", asking)
        _hold_all(stack, root, 6)
        try:
            STEPS[kind](root)
        finally:
            for timer in timers:
                timer.cancel()
            stack.close()
        [row] = _rows(folder)''', '''    monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
        # The pool is let go once the step says why it waits, past the grace, never on a clock: a
        # step slow to reach its slots on a busy machine still waits (670 R15).
        with _busy_for(root, 6):
            STEPS[kind](root)
        [row] = _rows(folder)''')
    rep('''    assert row["pool"] >= 0.5 and row["memory"] == 0, row''', '''    assert row["pool"] >= 0.2 and row["memory"] == 0, row''')
    p.write_text(t)
    EOF
    grep -n '"SLOT_POLL", 0.02)' tests/test_machine.py | wc -l; uv run --group dev ruff check -q --fix tests/test_machine.py; uv run --group dev ruff format -q tests/test_machine.py
Exit: 0
Output:
    replaced 32 of 0.3: 30
          34
    [This command modified 1 file you've previously read: tests/test_machine.py. Call Read before editing.]

### Call 125

Command:
    git show HEAD:tests/test_machine.py | sed -n 1760,1800p; echo ====; grep -n "def test_a_waiting_ticket_names_its_cause" tests/*.py
Exit: 0
Output:
        _gate_config(root, f"{BURN}; sleep 5")
        assert STEPS["check"](root) == 1
        STEPS["gate"](root)
        capfd.readouterr()
        rows = _use_rows(folder)
        assert [r["step"] for r in rows] == ["check", "gate", "check", "gate"], rows
        assert all(r["cpu"] > 0 for r in rows), rows
        assert all(r["wall"] >= 1.5 for r in rows[2:]), rows


    def test_a_wait_that_runs_out_writes_no_use_row(tmp_path, monkeypatch) -> None:
        """360 R4: a step that never held its slots keeps its wait row and writes no use row."""
        root = _burning_change(tmp_path, monkeypatch, "check")
        folder = root / ".sdlc" / "work" / NAME
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        with ExitStack() as stack:
            _hold_all(stack, root, 6)
            assert STEPS["check"](root) == 1
    ====
    tests/test_gate_queue.py:839:def test_a_waiting_ticket_names_its_cause(tmp_path, monkeypatch, cause) -> None:

### Call 126

Command:
    git show HEAD:tests/test_machine.py | sed -n 1778,1786p; echo ===; sed -n 800,900p tests/test_gate_queue.py
Exit: 0
Output:
            raise OSError("read-only")

        monkeypatch.setattr(factory, "_record_write", refuse)
        with factory.machine_pool.machine_slots(
            root, factory.machine_pool.machine_of(1), NAME, step="gate", record=folder
        ) as (
            slot,
            waited,
        ):
            ran = (slot, waited)
        assert ran[0] == 0 and ran[1] > 0, ran
        names = {Path(p).name for p in tried}
        assert factory.run_records.MACHINE_READING in names and "machine-waits.jsonl" in names
        assert any(n.startswith("sdlc-factory-gate-ticket-") for n in names)
        assert any(n.startswith("sdlc-factory-gate-hold-") for n in names)
        assert not (folder / factory.run_records.MACHINE_WAITS).exists() and _tickets(root) == []
        assert not list(_common(root).glob("sdlc-factory-gate-hold-*"))


    def test_a_wait_that_switches_cause_says_so_and_splits_its_seconds(tmp_path, monkeypatch) -> None:

### Call 127

Command:
    grep -n "^import time\|^import" plugins/factory/scripts/machine_pool.py | head; grep -n "def _communicate_whole" -A25 plugins/factory/scripts/factory.py | head -40; grep -n "_communicate_whole(" plugins/factory/scripts/*.py scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    7638-
    7639-
    7640-def _run_check(
    7641-    root: Path, command: str, capture: bool, cpus: int, extra: dict[str, str] | None = None
    7642-) -> subprocess.CompletedProcess:
    7643-    """Run the base branch's `[commands] check` in `root`, within `GATE_TIMEOUT`, with `cpus`, the
    7644-    gate's share, in `SDLC_CPUS`: the one function that runs a host's check and build, for `gate`
    7645-    (`capture`, its output into the record) and `check` (its output straight through to the
    7646-    caller); and `[commands] build` the same way for `gate --land --build`, once at a landing
    7647-    train's tip, and `[commands] round_check` for a build round's `gate` (321), and before it, where
    plugins/factory/scripts/factory.py:7622:def _communicate_whole(proc: subprocess.Popen, timeout: float) -> tuple:
    plugins/factory/scripts/factory.py:7654:    or a Ctrl-C ends whole (`_communicate_whole()`, 458). Raises what `subprocess.run` raises."""
    plugins/factory/scripts/factory.py:7663:        stdout, stderr = _communicate_whole(proc, GATE_TIMEOUT)
    plugins/factory/scripts/factory.py:15246:        stdout, stderr = _communicate_whole(proc, SETUP_TIMEOUT)
    scripts/closing.py:1985:    group is killed, never its `sh` alone (`sdlc._communicate_whole()`), and it is stopped with no
    scripts/closing.py:1997:        stdout, stderr = sdlc._communicate_whole(proc, DEPLOY_TIMEOUT)
    scripts/sdlc.py:3735:        said, _ = _communicate_whole(proc, SETUP_TIMEOUT)
    scripts/sdlc.py:4667:            stdout, stderr = _communicate_whole(proc, limit)
    scripts/sdlc.py:6304:                stdout, stderr = _communicate_whole(proc, GATE_TIMEOUT)
    scripts/sdlc.py:6939:def _communicate_whole(proc: subprocess.Popen, timeout: float) -> tuple:

### Call 128

Command:
    grep -n "^import\|^from" tests/test_gate_queue.py | head -20; grep -n "time\.\w*" -o plugins/factory/scripts/machine_pool.py | sort | uniq -c
Exit: 0
Stages: 0 0 0
Output:
       1 356:time.monotonic
       1 457:time.time
       1 615:time.monotonic
       1 624:time.monotonic
       1 641:time.monotonic
       1 642:time.monotonic
       1 666:time.monotonic
       1 667:time.sleep
       1 687:time.monotonic
       1 690:time.monotonic
       1 692:time.sleep
       1 744:time.monotonic
       1 748:time.monotonic
       1 749:time.sleep
       1 760:time.monotonic
       1 763:time.monotonic
       1 767:time.monotonic
       1 768:time.sleep
       1 773:time.monotonic
       1 779:time.time

### Call 129

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_gate_queue.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('''    holder = _holder(root, tmp_path) if cause == "slots" else None
        raised = []

        def wait() -> None:
            try:
                with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME):
                    pass
            except factory.SlotWaitExpired as e:
                raised.append(e)

        thread = threading.Thread(target=wait)
        thread.start()
        try:
            _until(lambda: cause in _ticket_causes(root))
        finally:
            thread.join(timeout=30)
            if holder:
                _kill(holder)
        assert raised, "it ran while it should have waited"''', '''    holder = _holder(root, tmp_path) if cause == "slots" else None
        raised = []
        # The pool's clock, moved past `SLOT_WAIT` once the cause is seen, so the wait runs out at its
        # next poll rather than in full (670 R19).
        ahead = [0.0]
        monkeypatch.setattr(factory.machine_pool, "time", _Clock(ahead))

        def wait() -> None:
            try:
                with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME):
                    pass
            except factory.SlotWaitExpired as e:
                raised.append(e)

        thread = threading.Thread(target=wait)
        thread.start()
        try:
            _until(lambda: cause in _ticket_causes(root))
        finally:
            ahead[0] = factory.SLOT_WAIT
            thread.join(timeout=30)
            if holder:
                _kill(holder)
        assert raised, "it ran while it should have waited"
        assert raised[0].waited > 0, raised''')
    rep('''@pytest.mark.parametrize("cause", ["slots", "memory"])
    def test_a_waiting_ticket_names_its_cause(''', '''class _Clock:
        """`time` as `machine_pool` reads it, its `monotonic()` `ahead[0]` seconds ahead."""

        def __init__(self, ahead: list[float]) -> None:
            self.ahead = ahead

        def monotonic(self) -> float:
            return time.monotonic() + self.ahead[0]

        def __getattr__(self, name: str):
            return getattr(time, name)


    @pytest.mark.parametrize("cause", ["slots", "memory"])
    def test_a_waiting_ticket_names_its_cause(''')
    p.write_text(t)
    EOF
    time uv run --group dev pytest -q tests/test_gate_queue.py -k test_a_waiting_ticket_names_its_cause --durations=2 2>&1 | grep -E "^E  |passed|failed|s call" | head
Exit: 0
Stages: 0
Output:
    0.58s call     tests/test_gate_queue.py::test_a_waiting_ticket_names_its_cause[slots]
    0.12s call     tests/test_gate_queue.py::test_a_waiting_ticket_names_its_cause[memory]
    2 passed, 201 deselected in 1.28s
    uv run --group dev pytest -q tests/test_gate_queue.py -k  --durations=2 2>&1  0.64s user 0.16s system 57% cpu 1.397 total
    grep -E "^E  |passed|failed|s call"  0.00s user 0.00s system 0% cpu 1.397 total
    head  0.00s user 0.00s system 0% cpu 1.396 total

### Call 130

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py"); t = p.read_text()
    old = '''    monkeypatch.setattr(factory, "GATE_TIMEOUT", 1.5)
        _gate_config(root, f"{BURN}; sleep 5")
        assert STEPS["check"](root) == 1
        STEPS["gate"](root)
        capfd.readouterr()
        rows = _use_rows(folder)
        assert [r["step"] for r in rows] == ["check", "gate", "check", "gate"], rows
        assert all(r["cpu"] > 0 for r in rows), rows
        assert all(r["wall"] >= 1.5 for r in rows[2:]), rows'''
    new = '''    # The step's limit runs out as soon as its command has burnt its CPU, through the real kill
        # path, never after a fixed ceiling (670 R19).
        burnt, real = tmp_path / "burnt", factory._communicate_whole

        def once_burnt(proc, timeout):
            until = time.monotonic() + 30
            while not burnt.exists() and proc.poll() is None and time.monotonic() < until:
                time.sleep(0.02)
            return real(proc, 0.01)

        monkeypatch.setattr(factory, "_communicate_whole", once_burnt)
        _gate_config(root, f'{BURN}; touch "{burnt.as_posix()}"; sleep 5')
        assert STEPS["check"](root) == 1
        burnt.unlink()
        STEPS["gate"](root)
        capfd.readouterr()
        rows = _use_rows(folder)
        assert [r["step"] for r in rows] == ["check", "gate", "check", "gate"], rows
        assert all(r["cpu"] > 0 for r in rows), rows
        assert all(r["wall"] > 0 for r in rows[2:]), rows'''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new, 1))
    EOF
    time uv run --group dev pytest -q tests/test_machine.py -k test_a_failed_or_timed_out_step_is_measured --durations=1 2>&1 | grep -E "^E  |passed|failed|s call" | head
Exit: 0
Stages: 0
Output:
    0.71s call     tests/test_machine.py::test_a_failed_or_timed_out_step_is_measured
    1 passed, 639 deselected in 1.05s
    uv run --group dev pytest -q tests/test_machine.py -k  --durations=1 2>&1  0.73s user 0.32s system 89% cpu 1.168 total
    grep -E "^E  |passed|failed|s call"  0.00s user 0.00s system 0% cpu 1.168 total
    head  0.00s user 0.00s system 0% cpu 1.168 total

### Call 131

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py -p no:randomly > /tmp/b670/machine.log 2>&1; tail -15 /tmp/b670/machine.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bk468fj3x. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-670-tests-fewer-launches-one-parse-no-clock-waits/fe0d5022-add6-4de1-8c07-5c1a85

### Call 132

Command:
    grep -n "def _take_place" -A5 plugins/factory/scripts/machine_pool.py | head -8; grep -n "def _kill\b\|def _kill(" -A8 tests/test_gate_queue.py | head -12
Exit: 0
Stages: 0 0
Output:
    498:def _take_place(
    499-    fds: list[int], queue: list[dict], mine: str, slots: int, strict: bool
    500-) -> tuple[list[int] | None, list[int]]:
    501-    """The slots `take_plan()` gives ticket `mine` now, held, and every slot found free: each slot
    502-    is tried in turn, the free ones held for a moment while the plan is made, then all but the
    503-    plan's let go. None while it waits: a ticket ahead of this one is owed them."""
    274:def _kill(child: subprocess.Popen) -> None:
    275-    child.kill()
    276-    child.wait()
    277-
    278-
    279-def _first_to_get(waiters: list[subprocess.Popen]) -> str:
    280-    got = []
    281-    for w in waiters:
    282-        out, err = w.communicate(timeout=60)

### Call 133

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_gate_queue.py"); t = p.read_text()
    old = '''def test_a_waiting_gate_says_its_place(tmp_path, capsys) -> None:
        """R13: the place line once when the wait starts, after the unchanged waiting line, and again
        only when the place or the level changes: never repeated with nothing changed."""
        root = _repo(tmp_path)
        where = _common(root)
        holder = _holder(root, tmp_path)
        taken = []

        def wait() -> None:
            with factory.machine_pool.machine_slots(
                root, factory.machine_pool.machine_of(1), NAME
            ) as got:
                taken.append(got)

        thread = threading.Thread(target=wait)
        try:
            thread.start()
            _until(lambda: _jsons(root) == 1)
            time.sleep(0.8)
            token, fd = factory.machine_pool._take_ticket(where, "009-land", "land", 0)
            time.sleep(0.8)
            # Marked urgent at the same place: its level alone changes.
            factory._write_atomic(
                where / factory.run_records.URGENT_FILE, json.dumps({"changes": {NAME: "x"}})
            )
            time.sleep(0.8)
        finally:
            _kill(holder)
        time.sleep(0.8)
        assert not taken, "it went ahead of a landing"
        factory.machine_pool._drop_ticket(where, token, fd)
        thread.join(timeout=30)
        assert taken and taken[0][0] == 0
        err = capsys.readouterr().err.splitlines()
        assert err[0] == f"{NAME}: waiting for a gate slot (1 of 1 in use)", err
        places = [PLACE_RE.match(line) for line in err[1:]]'''
    new = '''def test_a_waiting_gate_says_its_place(tmp_path, capsys, monkeypatch) -> None:
        """R13: the place line once when the wait starts, after the unchanged waiting line, and again
        only when the place or the level changes: never repeated with nothing changed."""
        root = _repo(tmp_path)
        where = _common(root)
        holder = _holder(root, tmp_path)
        taken, err, polls = [], [], [0]
        real = factory.machine_pool._take_place

        def counted(*args, **kwargs):
            polls[0] += 1
            return real(*args, **kwargs)

        # Each step waits on what the gate said or how often it polled, never a sleep (670 R15).
        monkeypatch.setattr(factory.machine_pool, "_take_place", counted)

        def placed(n: int) -> bool:
            err.extend(capsys.readouterr().err.splitlines())
            return sum(bool(PLACE_RE.match(line)) for line in err) >= n

        def polled(more: int):
            at = polls[0]
            return lambda: polls[0] >= at + more

        def wait() -> None:
            with factory.machine_pool.machine_slots(
                root, factory.machine_pool.machine_of(1), NAME
            ) as got:
                taken.append(got)

        thread = threading.Thread(target=wait)
        try:
            thread.start()
            _until(lambda: _jsons(root) == 1 and placed(1))
            _until(polled(2))
            token, fd = factory.machine_pool._take_ticket(where, "009-land", "land", 0)
            _until(lambda: placed(2))
            _until(polled(2))
            # Marked urgent at the same place: its level alone changes.
            factory._write_atomic(
                where / factory.run_records.URGENT_FILE, json.dumps({"changes": {NAME: "x"}})
            )
            _until(lambda: placed(3))
            _until(polled(2))
        finally:
            _kill(holder)
        _until(polled(2))
        assert not taken, "it went ahead of a landing"
        factory.machine_pool._drop_ticket(where, token, fd)
        thread.join(timeout=30)
        assert taken and taken[0][0] == 0
        err.extend(capsys.readouterr().err.splitlines())
        assert err[0] == f"{NAME}: waiting for a gate slot (1 of 1 in use)", err
        places = [PLACE_RE.match(line) for line in err[1:]]'''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new, 1))
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 134

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (path, old[:70])
        p.write_text(t.replace(old, new, 1))
    rep("tests/test_remote_gate.py", '''    assert found["tests/test_slow.py"] >= 0.3 > found["tests/test_red.py"], found''',
    '''    # Each file's own seconds: the slow one's sleep, and the red one's less than that, never a
        # fixed ceiling a busy machine can pass (670 R15).
        assert found["tests/test_slow.py"] >= 0.3, found
        assert found["tests/test_red.py"] < found["tests/test_slow.py"], found''')
    rep("tests/test_factory_park.py", '''    root = _change(tmp_path)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        start = time.monotonic()
        with factory.machine_pool.machine_slots(
            root, factory.machine_pool.machine_of(1), "009-other"
        ) as (slot, _):
            assert slot == 0
            with (
                pytest.raises(factory.SlotWaitExpired) as e,
                factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME),
            ):
                raise AssertionError("no slot was free")
        assert e.value.waited >= 0.3 and time.monotonic() - start < 5''', '''    root = _change(tmp_path)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        polls, real = [0], factory.machine_pool._take_place

        def counted(*args, **kwargs):
            polls[0] += 1
            return real(*args, **kwargs)

        monkeypatch.setattr(factory.machine_pool, "_take_place", counted)
        with factory.machine_pool.machine_slots(
            root, factory.machine_pool.machine_of(1), "009-other"
        ) as (slot, _):
            assert slot == 0
            polls[0] = 0
            with (
                pytest.raises(factory.SlotWaitExpired) as e,
                factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME),
            ):
                raise AssertionError("no slot was free")
        # It gave up at `SLOT_WAIT`, told by its polls, which a wait past it would add to, never by a
        # clock a busy machine stretches (670 R15).
        tries = factory.SLOT_GRACE / factory.SLOT_GRACE_POLL + factory.SLOT_WAIT / factory.SLOT_POLL
        assert e.value.waited >= 0.3 and 0 < polls[0] <= tries + 2, (e.value.waited, polls)''')
    EOF
    grep -n "time\." tests/test_factory_park.py | head
Exit: 0
Stages: 0 0
Output:
    557:        taken.append(time.time())
    588:    stamp = f"import time, pathlib; pathlib.Path(r'{at}').write_text(repr(time.time()))"

### Call 135

Command:
    a=$(grep -n "def test_a_timed_out_probe_takes_its_children_with_it" tests/test_land.py | cut -d: -f1); sed -n "$a,$((a+40))p" tests/test_land.py; echo ====; a=$(grep -n "def test_a_timed_out_scope_takes_its_children_with_it" tests/test_host_cases.py | cut -d: -f1); sed -n "$a,$((a+40))p" tests/test_host_cases.py
Exit: 0
Output:
                return False
            return True

        deadline = time.monotonic() + 5
        while alive() and time.monotonic() < deadline:
            time.sleep(0.05)
        assert not alive(), f"grandchild {pid} outlived its scope"


    @pytest.mark.portable
    def test_a_timed_out_scope_on_windows_kills_the_tree(tmp_path, monkeypatch) -> None:
        """R8: on Windows the scope starts in its own process group, `taskkill /T /F` ends the tree,
        and the wait after it is `CASE_KILL_GRACE`, even when the pipes never close."""
        started: list[dict] = []
        waits: list[float | None] = []
        killed: list[list[str]] = []

        closed: list[str] = []

        class Pipe:

### Call 136

Command:
    sed -n "$(grep -n 'def test_none_reason_returns_quickly_on_many_equals_tokens' tests/test_retro.py | cut -d: -f1),+30p" tests/test_retro.py; echo ===; sed -n "$(grep -n 'def test_a_timed_out_setup_ends_its_whole_tree' tests/test_factory_seed.py | cut -d: -f1),+10p" tests/test_factory_seed.py; grep -n "def _setup_tree\|def _setup_run\|_timed_setup" tests/test_factory_seed.py | head
Exit: 0
Output:
        assert float(done.stdout) < 1.0, done.stdout


    def _gate_file(*attempts: tuple) -> str:
        """A gate record as `factory.py gate` writes it: each attempt `(verdict, seconds, waited)`,
        `waited` None for one from before the `Waited:` line, and a fourth item `"round"` for a round
        check's attempt (321)."""
        sections = []
        for i, (verdict, seconds, waited, *scope) in enumerate(attempts, 1):
            wait = "" if waited is None else f"Waited: {waited}\n"
    ===
    def test_a_timed_out_setup_ends_its_whole_tree(tmp_path, monkeypatch) -> None:
        """458: past `SETUP_TIMEOUT` the worktree setup's whole process group is ended, the
        grandchild its `sh` started included, and the timeout is reported as before. Not portable:
        Git for Windows' `sh` gives no `$!` to signal."""
        command, pid = orphans.grandchild(tmp_path)
        monkeypatch.setattr(factory, "SETUP_TIMEOUT", 0.5)
        out = factory._run_setup(tmp_path, command, tmp_path)
        assert out["exit"] is None and out["output"] == "timed out after 0.5s", out
        orphans.assert_gone(pid)

### Call 137

Command:
    grep -n "timed out after" plugins/factory/scripts/factory.py | head -5; python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (path, old[:70])
        p.write_text(t.replace(old, new, 1))
    rep("tests/test_land.py", '''    monkeypatch.setattr(factory.landing, "PROBE_TIMEOUT", 2)
        started = time.monotonic()
        got = factory.landing.run_probe(
            tree, f"sleep 30 & echo $! > {pid_file.as_posix()}; wait # {{checkout}}"
        )
        assert time.monotonic() - started < 10
        assert got == ("unread", "timed out after 2s"), got''', '''    monkeypatch.setattr(factory.landing, "PROBE_TIMEOUT", 2)
        got = factory.landing.run_probe(
            tree, f"sleep 30 & echo $! > {pid_file.as_posix()}; wait # {{checkout}}"
        )
        assert got == ("unread", "timed out after 2s"), got''')
    rep("tests/test_host_cases.py", '''    monkeypatch.setattr(sdlc, "CASE_SCOPE_TIMEOUT", 3)
        started = time.monotonic()
        report = _report(h)
        assert time.monotonic() - started < 10
        assert "timed out" in report["unread"], report''', '''    monkeypatch.setattr(sdlc, "CASE_SCOPE_TIMEOUT", 3)
        report = _report(h)
        assert "timed out" in report["unread"], report''')
    rep("tests/test_retro.py", '''        "start = time.monotonic(); got = mod.retro._none_reason(said)\\n"
            "assert got == said.removeprefix('none:').strip(), got\\n"
            "print(time.monotonic() - start)\\n"''', '''        "start = time.process_time(); got = mod.retro._none_reason(said)\\n"
            "assert got == said.removeprefix('none:').strip(), got\\n"
            "print(time.process_time() - start)\\n"''')
    rep("tests/test_retro.py", '''    token without `=` returns within a second. It runs in a child process with a timeout, so a
        regression fails rather than hangs: `re` holds the GIL, so no thread's join could stop it."""''',
    '''    token without `=` returns within a second of the child's own CPU, which a busy machine doesn't
        stretch (670 R16). It runs in a child process with a timeout, so a regression fails rather
        than hangs: `re` holds the GIL, so no thread's join could stop it."""''')
    rep("tests/test_factory_seed.py", '''    command, pid = orphans.grandchild(tmp_path)
        monkeypatch.setattr(factory, "SETUP_TIMEOUT", 0.5)
        out = factory._run_setup(tmp_path, command, tmp_path)
        assert out["exit"] is None and out["output"] == "timed out after 0.5s", out''', '''    command, pid = orphans.grandchild(tmp_path)
        # Long enough for the shell to write its grandchild's pid first (670 R16).
        limit = 2
        monkeypatch.setattr(factory, "SETUP_TIMEOUT", limit)
        out = factory._run_setup(tmp_path, command, tmp_path)
        assert out["exit"] is None and out["output"] == f"timed out after {limit}s", out''')
    EOF
    uv run --group dev ruff check -q --fix tests/test_land.py tests/test_host_cases.py tests/test_retro.py tests/test_factory_seed.py tests/test_factory_park.py tests/test_remote_gate.py tests/test_gate_queue.py; git diff tests/test_land.py tests/test_host_cases.py | grep "^[-+].*import time"
Exit: 0
Output:
    7866:                print(f"{folder.name}: timed out after {GATE_TIMEOUT}s", file=sys.stderr,
    8087:            code, output = None, "".join(partial) + f"\ntimed out after {GATE_TIMEOUT}s"
    13558:            mark = f"timed out after {check.get('timeout')}s"
    15248:        return {"command": command, "exit": None, "output": f"timed out after {SETUP_TIMEOUT}s"}
    15720:                print(f"{name}: timed out after {GATE_TIMEOUT}s", file=sys.stderr, flush=True)
    [This command modified 2 files you've previously read: tests/test_factory_seed.py, tests/test_land.py. Call Read before editing.]

### Call 138

Command:
    sed -n "$(grep -n 'def test_the_script_loads_and_claims_without_fcntl' tests/test_windows.py | cut -d: -f1),+75p" tests/test_windows.py
Exit: 0
Output:
            pass
        assert (root / ".git" / "sdlc.lock").is_file()
        assert _git(root, "status", "--porcelain") == ""
        bare = tmp_path / "bare"
        bare.mkdir()
        assert sdlc.closing._lock_path(bare) == bare / ".sdlc" / "lock"


    @pytest.mark.skipif(os.name == "nt", reason="the flock pair; Windows has its own")
    def test_the_main_locks_unlock_lets_go_with_the_descriptor_still_open(tmp_path: Path) -> None:
        """317: `closing._unlock()` releases a flock itself, never leaving it to the descriptor's
        close: once it returns, another descriptor takes the lock without waiting."""
        path = tmp_path / "lock"
        held = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
        other = os.open(path, os.O_RDWR)
        try:
            sdlc.closing._lock(held)
            assert not sdlc._try_lock(other), "the lock wasn't taken"
            sdlc.closing._unlock(held)
            assert sdlc._try_lock(other), "the lock was kept past `_unlock()`"

### Call 139

Command:
    sed -n "$(grep -n 'class _FakeMsvcrt' tests/test_windows.py | cut -d: -f1),+35p" tests/test_windows.py; grep -n "def _msvcrt_lock" -A16 scripts/closing.py
Exit: 0
Output:
        monkeypatch.setattr(mod.closing, "_unlock", mod.closing._msvcrt_unlock)
        real = mod.next_id

    91:def _msvcrt_lock(fd: int) -> None:
    92-    """Wait for byte 0 of the lock file, on Windows. `LK_LOCK` gives up after ten tries, so it
    93-    can't be the wait: retry the non-blocking form until the holder lets go. Only a held lock
    94-    (EACCES, or EDEADLOCK, 36, the C runtime's) is retried; any other failure raises, as a
    95-    `flock` would, rather than hang."""
    96-    import errno
    97-    import msvcrt
    98-    import time
    99-
    100-    held = {errno.EACCES, getattr(errno, "EDEADLOCK", 36)}
    101-    os.lseek(fd, 0, os.SEEK_SET)
    102-    while True:
    103-        try:
    104-            msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
    105-            return
    106-        except OSError as e:
    107-            if e.errno not in held:

### Call 140

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_windows.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('''        self.held: dict[tuple[int, int], int] = {}
            self.waited = 0
    ''', '''        self.held: dict[tuple[int, int], int] = {}
            self.waited = 0
            # Set at the first try that found the byte held (670 R16).
            self.refused = threading.Event()
    ''')
    rep('''            elif key in self.held:
                    self.waited += 1
                    raise OSError(errno.EACCES, "locked")''', '''            elif key in self.held:
                    self.waited += 1
                    self.refused.set()
                    raise OSError(errno.EACCES, "locked")''')
    rep('''    def slow(home: Path) -> str:
            nid = real(home)
            threading.Event().wait(0.1)  # hold the lock long enough for the other claim to wait
            return nid''', '''    def slow(home: Path) -> str:
            nid = real(home)
            # Hold the lock until the other claim has found it held, never for a fixed while.
            assert fake.refused.wait(10), "the other claim never tried the lock"
            return nid''')
    p.write_text(t)
    EOF
    echo done
Exit: 0
Output:
    done

### Call 141

Command:
    sed -n "$(grep -n 'def test_the_set_passes_within_its_budget' tests/test_static_gate.py | cut -d: -f1),+25p" tests/test_static_gate.py; grep -n "BUDGET_S" -B4 -A2 tests/static_gate.py
Exit: 0
Output:
    def test_offenders_names_a_test_that_takes_a_fixture() -> None:
        """A test in the set taking `tmp_path`, or any fixture, is named; one taking none isn't."""

        def planted(tmp_path):
    5-rebase past it, learnt only after the whole suite or the remote's shards. So `check.sh`, in every
    6-form but `--rest` and `--failed` with named ids, runs them after ruff and before any pytest run or
    7-remote gate, and a red there ends the check. They stay static and small: `offenders()` refuses a
    8-test in the set that takes a fixture (`tmp_path`, a scratch repo's, anything that runs a process),
    9:and `tests/test_static_gate.py` holds the set's run under `BUDGET_S`.
    10-"""
    11-
    --
    23-    "tests/test_feature_map.py::test_agents_md_architecture_stays_a_map",
    24-    "tests/test_nothing_local.py::test_nothing_in_the_repo_is_forbidden",
    25-)
    26-# The set's run as pytest times it, collection included, in seconds.
    27:BUDGET_S = 5.0
    28-
    29-

### Call 142

Command:
    cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-670-tests-fewer-launches-one-parse-no-clock-waits/fe0d5022-add6-4de1-8c07-5c1a85815ab3/tasks/bk468fj3x.output | tail -5
Exit: 0
Stages: 0 0
Output:
    (Bash completed with no output)

### Call 143

Command:
    grep -n "def _pytest" -A10 tests/test_static_gate.py; grep -n "portable\|^import\|^from" tests/test_static_gate.py | head
Exit: 0
Stages: 0 0
Output:
    21-    """A real pytest run here with `args`, in a process of its own, with no xdist, `env` over
    22-    the caller's."""
    23-    left = ("SDLC_RED_GATE", "SDLC_RED_ATTEMPT", "SDLC_CHANGED", "SDLC_FAILED_IDS")
    24-    base = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_") and k not in left}
    25-    return subprocess.run(
    26-        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *args],
    27-        cwd=ROOT, env=base | (env or {}), capture_output=True, text=True, encoding="utf-8",
    28-    )  # fmt: skip
    29-
    30-
    5:from __future__ import annotations
    7:import os
    8:import re
    9:import subprocess
    10:import sys
    11:from pathlib import Path
    12:from types import SimpleNamespace
    14:import pytest
    15:import static_gate
    36:import static_gate

### Call 144

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (path, old[:70])
        p.write_text(t.replace(old, new, 1))
    rep("tests/test_static_gate.py", '''def test_the_set_passes_within_its_budget() -> None:
        """The set's run passes, and pytest's own time for it stays under `BUDGET_S`."""
        run = _pytest("--static")
        assert run.returncode == 0, run.stdout + run.stderr
        [took] = re.findall(r"(\\d+) passed(?:, \\d+ deselected)? in ([\\d.]+)s", run.stdout)
        assert int(took[0]) == len(static_gate.STATIC), run.stdout
        assert float(took[1]) < static_gate.BUDGET_S, run.stdout''', '''def test_the_set_passes_within_its_budget() -> None:
        """The set's run passes, and the CPU seconds its process spends, user and system, stay under
        `BUDGET_S`: a busy machine stretches its wall-clock time, never its CPU (670 R16)."""
        before = os.times()
        run = _pytest("--static")
        after = os.times()
        assert run.returncode == 0, run.stdout + run.stderr
        [took] = re.findall(r"(\\d+) passed(?:, \\d+ deselected)? in ([\\d.]+)s", run.stdout)
        assert int(took[0]) == len(static_gate.STATIC), run.stdout
        cpu = after.children_user - before.children_user + after.children_system - before.children_system
        assert cpu < static_gate.BUDGET_S, (cpu, run.stdout)''')
    rep("tests/static_gate.py", '''# The set's run as pytest times it, collection included, in seconds.
    BUDGET_S = 5.0''', '''# The CPU seconds the set's run spends, user and system, its interpreter's start and collection
    # included.
    BUDGET_S = 5.0''')
    rep("tests/static_gate.py", '''and `tests/test_static_gate.py` holds the set's run under `BUDGET_S`.''',
    '''and `tests/test_static_gate.py` holds the CPU time of the set's run under `BUDGET_S`.''')
    EOF
    uv run --group dev ruff format -q tests/test_static_gate.py tests/static_gate.py; uv run --group dev pytest -q tests/test_static_gate.py::test_the_set_passes_within_its_budget 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed in 1.50s

### Call 145

Command:
    tail -5 /tmp/b670/machine.log
Exit: 0
Output:
    ........................................................................ [ 76%]
    ........................................................................ [ 85%]
    ........................................................................ [ 93%]
    ...................................................                      [100%]
    843 passed in 87.12s (0:01:27)

### Call 146

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_a_waiting_gate_says_its_place tests/test_factory_park.py::test_a_gate_slot_wait_ends tests/test_remote_gate.py::test_a_shard_prints_each_files_time tests/test_windows.py::test_the_script_loads_and_claims_without_fcntl tests/test_retro.py::test_none_reason_returns_quickly_on_many_equals_tokens tests/test_factory_seed.py::test_a_timed_out_setup_ends_its_whole_tree tests/test_land.py::test_a_timed_out_probe_takes_its_children_with_it tests/test_host_cases.py::test_a_timed_out_scope_takes_its_children_with_it --durations=8 2>&1 | grep -E "^E  |passed|failed|s call" | head -12
Exit: 0
Stages: 0 0 0
Output:
    3.11s call     tests/test_gate_queue.py::test_a_waiting_gate_says_its_place
    3.09s call     tests/test_host_cases.py::test_a_timed_out_scope_takes_its_children_with_it
    2.09s call     tests/test_land.py::test_a_timed_out_probe_takes_its_children_with_it
    2.00s call     tests/test_factory_seed.py::test_a_timed_out_setup_ends_its_whole_tree
    1.65s call     tests/test_remote_gate.py::test_a_shard_prints_each_files_time
    0.55s call     tests/test_factory_park.py::test_a_gate_slot_wait_ends
    0.09s call     tests/test_windows.py::test_the_script_loads_and_claims_without_fcntl
    0.05s call     tests/test_retro.py::test_none_reason_returns_quickly_on_many_equals_tokens
    8 passed in 14.12s

### Call 147

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_gate_queue.py"); t = p.read_text()
    old = '''    # Each step waits on what the gate said or how often it polled, never a sleep (670 R15).
        monkeypatch.setattr(factory.machine_pool, "_take_place", counted)
    '''
    new = '''    # Each step waits on what the gate said or how often it polled, never a sleep (670 R15).
        monkeypatch.setattr(factory.machine_pool, "_take_place", counted)
        monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    '''
    assert t.count(old) == 1
    t = t.replace(old, new, 1)
    assert t.count("_until(polled(2))") == 4
    t = t.replace("_until(polled(2))", "_until(polled(3))")
    p.write_text(t)
    EOF
    for i in 1 2 3; do uv run --group dev pytest -q tests/test_gate_queue.py::test_a_waiting_gate_says_its_place --durations=1 2>&1 | grep -E "^E  |passed|failed|s call"; done
Exit: 0
Output:
    0.85s call     tests/test_gate_queue.py::test_a_waiting_gate_says_its_place
    1 passed in 1.00s
    0.85s call     tests/test_gate_queue.py::test_a_waiting_gate_says_its_place
    1 passed in 0.93s
    0.91s call     tests/test_gate_queue.py::test_a_waiting_gate_says_its_place
    1 passed in 0.99s

### Call 148

Command:
    for n in test_a_stop_request_ends_the_session_and_keeps_what_it_streamed test_a_stopped_child_whose_pipes_stay_open_ends_and_keeps_what_it_read; do a=$(grep -n "def $n" tests/test_factory_stop.py | cut -d: -f1); sed -n "$((a-3)),$((a+45))p" tests/test_factory_stop.py | awk 'NR>4 && /^(@|def )/{exit} {print}'; echo ====; done; grep -n "STOP_POLL" plugins/factory/scripts/factory.py | head -5
Exit: 0
Output:
        tmp_path, monkeypatch, holder
    ) -> None:
        """D3: after the kill past `STOP_GRACE`, reading the rest is bounded by `REAP_WAIT`; past it
        the pipes are closed and the child waited for, and the line streamed first still counts."""
        monkeypatch.setattr(factory, "STOP_GRACE", 1.0)
        monkeypatch.setattr(factory, "REAP_WAIT", 1.0)
        request = tmp_path / "stop.json"
        request.write_text("{}", encoding="utf-8")
        monkeypatch.setitem(factory.SESSION_STOP, "request", request)
        began = time.monotonic()
        code, _, problem, figures, _ = factory._claude(holder, tmp_path)
        assert time.monotonic() - began < 30
        assert (code, problem) == (factory.STOPPED_EXIT, factory.PERSON_STOPPED)
        assert figures and (figures["in"], figures["out"]) == (3, 5), figures


    ====
    10195:STOP_POLL = 1.0
    10247:    adds, and wait for it, looking every `STOP_POLL` for the person's stop request
    10261:                out, err = proc.communicate(timeout=STOP_POLL)

### Call 149

Command:
    grep -n "^SLEEPER\|^HOLDER\|def holder" -A22 tests/test_factory_stop.py | head -70
Exit: 0
Stages: 0 0
Output:
    99-    yield [sys.executable, "-c", HOLDER, str(pid)]
    100-    if pid.exists():
    101-        with contextlib.suppress(OSError, ValueError):
    102-            os.kill(int(pid.read_text(encoding="utf-8")), 9)
    103-
    104-
    105-def test_a_stopped_child_whose_pipes_stay_open_ends_and_keeps_what_it_read(
    106-    tmp_path, monkeypatch, holder
    107-) -> None:
    108-    """D3: after the kill past `STOP_GRACE`, reading the rest is bounded by `REAP_WAIT`; past it
    109-    the pipes are closed and the child waited for, and the line streamed first still counts."""
    110-    monkeypatch.setattr(factory, "STOP_GRACE", 1.0)
    111-    monkeypatch.setattr(factory, "REAP_WAIT", 1.0)
    112-    request = tmp_path / "stop.json"
    113-    request.write_text("{}", encoding="utf-8")
    114-    monkeypatch.setitem(factory.SESSION_STOP, "request", request)
    115-    began = time.monotonic()
    116-    code, _, problem, figures, _ = factory._claude(holder, tmp_path)
    117-    assert time.monotonic() - began < 30
    118-    assert (code, problem) == (factory.STOPPED_EXIT, factory.PERSON_STOPPED)

### Call 150

Command:
    grep -n "SLEEPER\|HOLDER\|holder\b" tests/test_factory_stop.py | head -20; grep -n "STOP_POLL\|SESSION_STOP\[" plugins/factory/scripts/factory.py | sed -n 1,12p; sed -n 10250,10275p plugins/factory/scripts/factory.py
Exit: 0
Output:
        )  # fmt: skip
        end = time.monotonic() + run_records.AGENT_TIMEOUT
        try:
            while True:
                try:
                    out, err = proc.communicate(timeout=STOP_POLL)
                    return subprocess.CompletedProcess(argv, proc.returncode, out, err), None
                except subprocess.TimeoutExpired:
                    pass
                request = SESSION_STOP.get("request")
                if request is not None and Path(request).exists():
                    out, err = _end_child(proc)
                    return subprocess.CompletedProcess(argv, proc.returncode, out, err), "stopped"
                if time.monotonic() >= end:
                    proc.kill()
                    _reap(proc)
                    return None, "timeout"
        except BaseException:
            if proc.poll() is None:
                proc.kill()

### Call 151

Command:
    sed -n 55,84p tests/test_factory_stop.py; sed -n 119,135p tests/test_factory_stop.py
Exit: 0
Output:
        assert problem == "the agent ran past 0 minutes"


        assert figures and (figures["in"], figures["out"]) == (3, 5), figures


    def test_the_timeout_ends_a_child_whose_pipes_stay_open(tmp_path, monkeypatch, holder) -> None:
        """D3: the `AGENT_TIMEOUT` backstop's read after its kill is bounded by `REAP_WAIT` too, so a
        grandchild holding the pipes can't keep the session, and its busy lock, held."""
        monkeypatch.setattr(factory.run_records, "AGENT_TIMEOUT", 1)
        monkeypatch.setattr(factory, "REAP_WAIT", 1.0)
        monkeypatch.setitem(factory.SESSION_STOP, "request", None)
        began = time.monotonic()
        code, *_ = factory._claude(holder, tmp_path)
        assert time.monotonic() - began < 30
        assert code == 124


    @pytest.mark.portable
    def test_a_cut_stream_is_counted_once_a_message_with_no_cost() -> None:

### Call 152

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_stop.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('''def _wait_for(cond, seconds: float = 30.0) -> bool:''', '''STREAMED = 'print(json.dumps({"type": "assistant", "message": message}), flush=True)\\n'


    def _stops(script: str) -> str:
        """`script` writing the stop request itself, at its last argument, once it has streamed its
        first line: the first poll that sees the request comes after that line (670 R17)."""
        assert script.count(STREAMED) == 1
        write = 'open(sys.argv[-1], "w", encoding="utf-8").write("{}")\\n'
        return script.replace(STREAMED, STREAMED + write)


    def _wait_for(cond, seconds: float = 30.0) -> bool:''')
    rep('''    request = tmp_path / "stop.json"
        request.write_text("{}", encoding="utf-8")
        monkeypatch.setitem(factory.SESSION_STOP, "request", request)
        began = time.monotonic()
        code, replies, problem, figures, _ = factory._claude([sys.executable, "-c", SLEEPER], tmp_path)
        assert time.monotonic() - began < factory.STOP_POLL + factory.STOP_GRACE + 5
        assert (code, replies, problem) == (factory.STOPPED_EXIT, [], factory.PERSON_STOPPED)''', '''    request = tmp_path / "stop.json"
        monkeypatch.setitem(factory.SESSION_STOP, "request", request)
        monkeypatch.setattr(factory, "STOP_POLL", 0.05)
        # Its child sleeps 30 s once it has asked: ended `STOPPED_EXIT`, the stop ended it.
        argv = [sys.executable, "-c", _stops(SLEEPER), str(request)]
        code, replies, problem, figures, _ = factory._claude(argv, tmp_path)
        assert (code, replies, problem) == (factory.STOPPED_EXIT, [], factory.PERSON_STOPPED)''')
    rep('''    monkeypatch.setattr(factory, "STOP_GRACE", 1.0)
        monkeypatch.setattr(factory, "REAP_WAIT", 1.0)
        request = tmp_path / "stop.json"
        request.write_text("{}", encoding="utf-8")
        monkeypatch.setitem(factory.SESSION_STOP, "request", request)
        began = time.monotonic()
        code, _, problem, figures, _ = factory._claude(holder, tmp_path)
        assert time.monotonic() - began < 30
        assert (code, problem) == (factory.STOPPED_EXIT, factory.PERSON_STOPPED)''', '''    monkeypatch.setattr(factory, "STOP_GRACE", 1.0)
        monkeypatch.setattr(factory, "REAP_WAIT", 1.0)
        request = tmp_path / "stop.json"
        monkeypatch.setitem(factory.SESSION_STOP, "request", request)
        monkeypatch.setattr(factory, "STOP_POLL", 0.05)
        # Its child sleeps 30 s once it has asked: ended `STOPPED_EXIT`, the stop ended it.
        argv = [holder[0], holder[1], _stops(holder[2]), *holder[3:], str(request)]
        code, _, problem, figures, _ = factory._claude(argv, tmp_path)
        assert (code, problem) == (factory.STOPPED_EXIT, factory.PERSON_STOPPED)''')
    p.write_text(t)
    EOF
    uv run --group dev ruff check -q --fix tests/test_factory_stop.py; uv run --group dev ruff format -q tests/test_factory_stop.py; uv run --group dev pytest -q tests/test_factory_stop.py -k "test_a_stop_request_ends_the_session_and_keeps_what_it_streamed or test_a_stopped_child_whose_pipes_stay_open" --durations=2 2>&1 | grep -E "^E  |passed|failed|s call"
Exit: 0
Stages: 0 0
Output:
    2.06s call     tests/test_factory_stop.py::test_a_stopped_child_whose_pipes_stay_open_ends_and_keeps_what_it_read
    0.06s call     tests/test_factory_stop.py::test_a_stop_request_ends_the_session_and_keeps_what_it_streamed
    2 passed, 17 deselected in 2.65s
    [This command modified 1 file you've previously read: tests/test_factory_stop.py. Call Read before editing.]

### Call 153

Command:
    uv run --group dev pytest -q tests/test_factory_stop.py::test_a_stop_request_ends_the_session_and_keeps_what_it_streamed 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert (1, [], 'the ...working"}]}}') == (130, [], 'st...y the person')
    E
    E         At index 0 diff: 1 != 130

### Call 154

Command:
    for n in test_the_default_limit_is_the_base_branchs test_a_check_sets_its_own_limit_in_either_direction test_a_raised_limit_lets_a_slower_check_finish test_a_timeout_is_told_from_a_failure test_accept_times_out test_accept_timing_out_ends_its_whole_tree test_a_timed_out_checks_output_is_text; do a=$(grep -n "def $n" tests/test_acceptance.py | cut -d: -f1); sed -n "$((a-2)),$((a+35))p" tests/test_acceptance.py | awk 'NR>3 && /^(@|def )/{exit} {print}'; echo ====; done; grep -n "def _limits\|def _accept_one\|_communicate_whole" scripts/sdlc.py | head
Exit: 0
Output:
        assert "started" in out["checks"][0]["output"], out
        orphans.assert_gone(pid)


    ====


    def test_a_timed_out_checks_output_is_text(repo: Path, capsys) -> None:
        _limit(repo, 1)
        _write(repo, _checks(_check("Hangs", "echo partial; exec sleep 5")))
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        output = out["checks"][0]["output"]
        assert code == 1 and "partial" in output and "b'" not in output


    ====
    3735:        said, _ = _communicate_whole(proc, SETUP_TIMEOUT)
    4667:            stdout, stderr = _communicate_whole(proc, limit)
    6304:                stdout, stderr = _communicate_whole(proc, GATE_TIMEOUT)
    6939:def _communicate_whole(proc: subprocess.Popen, timeout: float) -> tuple:

### Call 155

Command:
    grep -n "def _limits" -A15 tests/test_acceptance.py; grep -n "def test_a_timeout_is_told_from_a_failure" -B22 tests/test_acceptance.py | head -24; sed -n 4640,4690p scripts/sdlc.py
Exit: 0
Output:
                output = f"{text(e.stdout)}{text(e.stderr)}\ntimed out after {limit}s"
            except OSError as e:
                code, output = None, f"didn't run: {e}"
            seconds = round((datetime.now(UTC) - start).total_seconds(), 1)
            left = sorted(_status_lines(checkout) - before)
            results.append(
                {
                    "name": check["name"],
                    "command": check["command"],
                    "exit": code,
                    "passed": code == 0 and not left,
                    "timed_out": timed_out,
                    "timeout": limit,
                    "timeout_set": check["timeout_set"],
                    "seconds": seconds,
                    "left": left,
                    "output": "\n".join(output.splitlines()[-CHECK_OUTPUT_LINES:]),
                }
            )
        passed = not found["problems"] and all(r["passed"] for r in results)

### Call 156

Command:
    for n in test_a_check_out_of_time_is_recorded_as_timed_out test_the_probe_leaves_no_tree_and_writes_no_checkout; do a=$(grep -n "def $n" tests/test_land.py | cut -d: -f1); sed -n "$((a-12)),$((a+40))p" tests/test_land.py | awk 'NR>13 && /^(@|def )/{exit} {print}'; echo ====; done
Exit: 0
Output:
        temp = tmp_path / "temp"
        temp.mkdir()
        monkeypatch.setattr(factory.landing.tempfile, "tempdir", str(temp))
        monkeypatch.setattr(factory.landing, "PROBE_TIMEOUT", 1)
        command = {
            "pass": 'echo "SDLC-PROBE: pass" # {checkout}',
            "refuse": "sh probe.sh {checkout}",
            "exit": "touch made-here; exit 4 # {checkout}",
            "timeout": "sleep 20 # {checkout}",
        }[answer]
        before = [_git(root, "status", "--porcelain"), _git(tree, "status", "--porcelain"),
                  _git(root, "worktree", "list", "--porcelain")]  # fmt: skip
        got = factory.landing.run_probe(tree, command)
        assert (got is None) == (answer == "pass"), got
        assert list(temp.iterdir()) == [], "the base tree is removed"
        assert before == [_git(root, "status", "--porcelain"), _git(tree, "status", "--porcelain"),
                          _git(root, "worktree", "list", "--porcelain")]  # fmt: skip


    ====

### Call 157

Command:
    for n in test_a_proposal_that_times_out_or_won_t_start_is_unknown test_status_asks_once_an_interval test_every_read_of_a_run_shares_one_limit; do a=$(grep -n "def $n" tests/test_pr_reading.py | cut -d: -f1); sed -n "$((a-6)),$((a+45))p" tests/test_pr_reading.py | awk 'NR>7 && /^(@|def )/{exit} {print}'; echo ====; done; grep -n "PR_TIMEOUT\|timed out after" scripts/pr_reading.py | head
Exit: 0
Output:
        assert time.monotonic() - began < limit + margin
        assert _views(fake) == was + 1
        assert shown.count("(GitHub couldn't be read: gh pr view timed out after 2s)") == 1
        assert shown.count("once it has merged (not read yet)") == 2, shown
        assert "■ On the remote: 0\n    GitHub's open pull requests aren't read yet\n" in shown, shown
        assert _lists(fake) == 0
        held.unlink()
        monkeypatch.setattr(sdlc.pr_reading, "PR_TIMEOUT", 10)
        shown = _status(root, capsys, monkeypatch)
        assert _views(fake) == was + 3 and shown.count("→ in review: ") == 2, shown
        assert _lists(fake) == 1 and "■ On the remote" not in shown
        assert shown.count("couldn't be read") == 1


    ====
    19:share `PR_TIMEOUT` seconds, the least recently read first, the listing after a change as old; what
    54:PR_TIMEOUT = 10  # seconds all the reads of one refresh share
    160:    """`held` with what is due read again through the tracker `found`, within `PR_TIMEOUT` seconds
    166:    ends = time.monotonic() + PR_TIMEOUT
    173:        if left < PR_TIMEOUT / 10:

### Call 158

Command:
    grep -n "timed out after" scripts/trackers/github.py scripts/pr_reading.py scripts/sdlc.py | head; sed -n 160,185p scripts/pr_reading.py
Exit: 0
Output:
        ends = time.monotonic() + PR_TIMEOUT
        try:
            away = found.unavailable()
        except Exception as e:
            away = f"the tracker's unavailable() raised {type(e).__name__}: {e}"
        for name in waiting:
            left = ends - time.monotonic()
            if left < PR_TIMEOUT / 10:
                break
            entry = entries[name]
            reading = _unknown(away) if away else _ask(found, entry, left)
            of = {k: entry[k] for k in ("number", "pushed", "base") if k in entry}
            out[name] = {**of, "checked": sdlc._checked_now(), "reading": reading}
        return out


    def shown(entry: dict, held: dict | None) -> dict | None:
        """The reading to say of one of `asked()`'s, given its `entry` and what is `held` of it:
        `UNREAD` with none, and None, close's own words, when close read the pull request since."""
        if held is None:

### Call 159

Command:
    grep -n "def grandchild" -A25 tests/orphans.py; grep -n "^import\|^from\|portable" tests/test_acceptance.py | head -20; grep -n "def test_accept_times_out\|def test_a_timed_out_checks_output_is_text" -B3 tests/test_acceptance.py
Exit: 0
Output:
    6:from __future__ import annotations
    8:import importlib.util
    9:import json
    10:import os
    11:import subprocess
    12:import sys
    13:from pathlib import Path
    15:import intents
    16:import orphans
    17:import pytest
    20:pytestmark = pytest.mark.portable
    267-    assert code == 0 and out["passed"], out
    268-
    269-
    270:def test_accept_times_out(repo: Path, capsys) -> None:
    --
    337-    assert by["Holds"]["passed"] and by["Holds"]["left"] == []
    338-
    339-
    340:def test_a_timed_out_checks_output_is_text(repo: Path, capsys) -> None:

### Call 160

Command:
    sed -n 520,560p tests/test_acceptance.py; sed -n 255,275p tests/test_acceptance.py; sed -n 325,350p tests/test_acceptance.py
Exit: 0
Output:
    def test_accept_judges_each_check_on_its_own_changes(repo: Path, capsys) -> None:
        _write(repo, _checks(_check("Leaves a file", "touch stray.txt"), _check("Holds", "true")))
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert code == 1
        by = {c["name"]: c for c in out["checks"]}
        assert not by["Leaves a file"]["passed"] and by["Leaves a file"]["left"] == ["?? stray.txt"]
        assert by["Holds"]["passed"] and by["Holds"]["left"] == []


    def test_a_timed_out_checks_output_is_text(repo: Path, capsys) -> None:
        _limit(repo, 1)
        _write(repo, _checks(_check("Hangs", "echo partial; exec sleep 5")))
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        output = out["checks"][0]["output"]
        assert code == 1 and "partial" in output and "b'" not in output


    def test_a_check_reading_stdin_gets_nothing_and_never_waits(repo: Path, capsys):
        _limit(repo, 2)
        _write(repo, _checks(_check("Reads stdin", "cat > /dev/null")))

### Call 161

Command:
    cat > /tmp/b670/accept.py <<'PYEOF'
    from pathlib import Path
    p = Path("tests/test_acceptance.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:80]
        t = t.replace(old, new)
    rep('''    monkeypatch.setattr(sdlc, "_communicate_whole", recorded)
        return seen


    @pytest.mark.parametrize(
        ("base", "own", "sleep", "passes"), [(1, 5, 3, False), (5, 1, 2, True)], ids=["low", "high"]
    )
    def test_the_default_limit_is_the_base_branchs(
        repo: Path, capsys, base: int, own: int, sleep: int, passes: bool
    ) -> None:
        """529 R2: the limit is read from the base branch's committed config, so a change that sets
        another on its own branch runs under the base's, whichever is higher."""
        _limit(repo, base)
        _git(repo, "checkout", "-q", "-b", NAME)
        _limit(repo, own)
        _write(repo, _checks(_check("Sleeps", f"sleep {sleep}")))
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert out["passed"] is passes and code == (0 if passes else 1), out
        assert out["checks"][0]["timed_out"] is not passes and out["checks"][0]["timeout"] == base''',
    '''    monkeypatch.setattr(sdlc, "_communicate_whole", recorded)
        return seen


    # A check that hangs: the one whose limit `_hanging()` cuts short.
    HANG = "sleep 30"


    def _hanging(monkeypatch) -> list[float]:
        """`_limits()`, but a check running `HANG` is held to a fifth of a second, through the real
        `_communicate_whole()` and its kill: only the check that must run out waits less (670 R20)."""
        seen: list[float] = []
        real = sdlc._communicate_whole

        def recorded(proc, timeout):
            seen.append(timeout)
            return real(proc, 0.2 if HANG in proc.args[-1] else timeout)

        monkeypatch.setattr(sdlc, "_communicate_whole", recorded)
        return seen


    def _after_start(monkeypatch, ready: Path) -> None:
        """The check's real limit counted from once its command has written `ready`, so what a test
        reads of a timed-out check never rests on its getting going inside the limit (670 R20)."""
        real = sdlc._communicate_whole

        def started(proc, timeout):
            until = time.monotonic() + 30
            while not ready.exists() and proc.poll() is None and time.monotonic() < until:
                time.sleep(0.02)
            return real(proc, timeout)

        monkeypatch.setattr(sdlc, "_communicate_whole", started)


    @pytest.mark.parametrize(
        ("base", "own", "sleep", "passes"),
        [(1, 5, HANG, False), (5, 1, "true", True)],
        ids=["low", "high"],
    )
    def test_the_default_limit_is_the_base_branchs(
        repo: Path, capsys, monkeypatch, base: int, own: int, sleep: str, passes: bool
    ) -> None:
        """529 R2: the limit is read from the base branch's committed config, so a change that sets
        another on its own branch runs under the base's, whichever is higher: the limit the check is
        run under is the base's."""
        _limit(repo, base)
        _git(repo, "checkout", "-q", "-b", NAME)
        _limit(repo, own)
        _write(repo, _checks(_check("Sleeps", sleep)))
        seen = _hanging(monkeypatch)
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert seen == [base], seen
        assert out["passed"] is passes and code == (0 if passes else 1), out
        assert out["checks"][0]["timed_out"] is not passes and out["checks"][0]["timeout"] == base''')
    rep('''                         _check("Shorter", "sleep 3", "Slow.\\n\\nTimeout: 1"),''',
        '''                         _check("Shorter", HANG, "Slow.\\n\\nTimeout: 1"),''')
    rep('''    seen = _limits(monkeypatch)
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert said(out["checks"]) == want and seen == [900, 1200, 1, 900], (seen, out)''',
    '''    seen = _hanging(monkeypatch)
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert said(out["checks"]) == want and seen == [900, 1200, 1, 900], (seen, out)''')
    rep('''def test_a_raised_limit_lets_a_slower_check_finish(repo: Path, capsys) -> None:
        """529 R4: a check past the repo's limit passes within the longer one its own line sets."""
        _limit(repo, 1)
        _write(repo, _checks(_check("Slow", "sleep 2", "Timeout: 5")))
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert code == 0 and out["passed"] and out["timed_out"] is False, out''',
    '''def test_a_raised_limit_lets_a_slower_check_finish(repo: Path, capsys, monkeypatch) -> None:
        """529 R4: a check past the repo's limit passes within the longer one its own line sets: it
        is run under that one."""
        _limit(repo, 1)
        _write(repo, _checks(_check("Slow", "true", "Timeout: 5")))
        seen = _limits(monkeypatch)
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert seen == [5], seen
        assert code == 0 and out["passed"] and out["timed_out"] is False, out''')
    rep('''HANGS = _check("Hangs", "sleep 5", "Timeout: 1")''', '''HANGS = _check("Hangs", HANG, "Timeout: 1")''')
    rep('''def test_a_timeout_is_told_from_a_failure(
        repo: Path, capsys, sections: list[str], each: list[bool], whole: bool
    ) -> None:
        """529 R7: a check stopped at its limit is `timed_out`, never by what it printed; the run is
        only when nothing but timeouts kept it from passing."""
        _write(repo, _checks(*sections))''', '''def test_a_timeout_is_told_from_a_failure(
        repo: Path, capsys, monkeypatch, sections: list[str], each: list[bool], whole: bool
    ) -> None:
        """529 R7: a check stopped at its limit is `timed_out`, never by what it printed; the run is
        only when nothing but timeouts kept it from passing."""
        _write(repo, _checks(*sections))
        _hanging(monkeypatch)''')
    rep('''def test_accept_timing_out_ends_its_whole_tree(repo: Path, capsys) -> None:
        """458: a check past its limit has its whole process group ended, the grandchild its
        `sh` started included, and its output so far kept."""
        _limit(repo, 1)
        command, pid = orphans.grandchild(repo.parent)
        _write(repo, _checks(_check("Hangs", command)))''', '''def test_accept_timing_out_ends_its_whole_tree(repo: Path, capsys, monkeypatch) -> None:
        """458: a check past its limit has its whole process group ended, the grandchild its
        `sh` started included, and its output so far kept."""
        _limit(repo, 1)
        command, pid = orphans.grandchild(repo.parent)
        ready = repo.parent / "ready"
        command = command.replace("echo started;", f'echo started; touch "{ready.as_posix()}";')
        _after_start(monkeypatch, ready)
        _write(repo, _checks(_check("Hangs", command)))''')
    rep('''def test_a_timed_out_checks_output_is_text(repo: Path, capsys) -> None:
        _limit(repo, 1)
        _write(repo, _checks(_check("Hangs", "echo partial; exec sleep 5")))''', '''def test_a_timed_out_checks_output_is_text(repo: Path, capsys, monkeypatch) -> None:
        _limit(repo, 1)
        ready = repo.parent / "ready"
        _after_start(monkeypatch, ready)
        _write(repo, _checks(_check("Hangs", f'echo partial; touch "{ready.as_posix()}"; exec sleep 5')))''')
    t = t.replace("import subprocess\nimport sys\nfrom pathlib import Path\n", "import subprocess\nimport sys\nimport time\nfrom pathlib import Path\n", 1)
    p.write_text(t)
    PYEOF
    python3 /tmp/b670/accept.py && grep -n "^import time" tests/test_acceptance.py && uv run --group dev ruff format -q tests/test_acceptance.py && uv run --group dev ruff check tests/test_acceptance.py | tail -2; time uv run --group dev pytest -q tests/test_acceptance.py -k "default_limit or either_direction or raised_limit or told_from_a_failure or accept_times_out or whole_tree or output_is_text" --durations=6 2>&1 | grep -E "^E  |passed|failed|s call"
Exit: 0
Stages: 0
Output:
    13:import time
    All checks passed!
    1.09s call     tests/test_acceptance.py::test_accept_timing_out_ends_its_whole_tree
    1.08s call     tests/test_acceptance.py::test_a_timed_out_checks_output_is_text
    1.06s call     tests/test_acceptance.py::test_accept_times_out
    0.43s call     tests/test_acceptance.py::test_a_check_sets_its_own_limit_in_either_direction
    0.28s call     tests/test_acceptance.py::test_the_default_limit_is_the_base_branchs[low]
    0.26s call     tests/test_acceptance.py::test_a_timeout_is_told_from_a_failure[alone]
    12 passed, 58 deselected in 5.30s
    uv run --group dev pytest -q tests/test_acceptance.py -k  --durations=6 2>&1  0.66s user 0.61s system 23% cpu 5.405 total
    [This command modified 1 file you've previously read: tests/test_acceptance.py. Call Read before editing.]

### Call 162

Command:
    uv run --group dev pytest -q tests/test_acceptance.py -k "default_limit or either_direction" 2>&1 | grep -E "^E  +(assert|Assert)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [0.2]
    E       assert [0.2] == [1]
    E       AssertionError: ([900, 1200, 0.2, 900], {'change': '001-reopen-drafts', 'checks': [{'name': 'Plain', 'command': 'true', 'exit': 0, 'pa......}, {'name': 'Fenced', 'command': 'true', 'exit': 0, 'passed': True, ...}], 'passed': False,
    E       assert ([('Plain', 90..., 900, False)] == [('Plain', 90..., 900, False)]

### Call 163

Command:
    a=$(grep -n "def test_a_timed_out_scope_takes_its_children_with_it" tests/test_host_cases.py | cut -d: -f1); sed -n "$a,$((a+12))p" tests/test_host_cases.py; grep -n "FAKE_SCOPE_SLEEP\|FAKE_GRANDCHILD" tests/test_host_cases.py | head; grep -n "^import\|^from" tests/test_host_cases.py | head
Exit: 0
Output:
        monkeypatch.setattr(sdlc, "CASE_SCOPE_TIMEOUT", 3)
        report = _report(h)
        assert "timed out" in report["unread"], report
    49:    if os.environ.get("FAKE_GRANDCHILD"):
    51:        Path(os.environ["FAKE_GRANDCHILD"]).write_text(str(child.pid), encoding="utf-8")
    52:    time.sleep(float(os.environ.get("FAKE_SCOPE_SLEEP", "0")))
    421:    "timeout": {"FAKE_SCOPE_SLEEP": "5"},
    515:    "timeout": ({"FAKE_SCOPE_SLEEP": "5"}, "timed out"),
    567:    monkeypatch.setenv("FAKE_GRANDCHILD", str(pid_file))
    568:    monkeypatch.setenv("FAKE_SCOPE_SLEEP", "30")
    9:from __future__ import annotations
    11:import importlib.util
    12:import json
    13:import re
    14:import shlex
    15:import subprocess
    16:import sys
    17:import tomllib
    18:import types
    19:from pathlib import Path

### Call 164

Command:
    sed -n 30,60p tests/test_host_cases.py; sed -n 6955,6985p scripts/sdlc.py
Exit: 0
Output:
            return {"scope": [], "unread": why}

        argv = _fill(command, base=merge_base, checkout=checkout.as_posix())
        try:
            proc = subprocess.Popen(
                _sh(argv), cwd=tree, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, encoding="utf-8", errors="replace", env=host_env(),
                **_own_group(),
            )  # fmt: skip
        except OSError as e:
            return unread(f"didn't run: {e}")
        try:
            stdout, stderr = proc.communicate(timeout=CASE_SCOPE_TIMEOUT)
        except subprocess.TimeoutExpired:
            _kill_group(proc)
            return unread(f"timed out after {CASE_SCOPE_TIMEOUT}s")
        except BaseException:
            # In a session of its own, a Ctrl-C never reaches the scope: end it here, as
            # `subprocess.run` would, before `_base_tree()` removes its working directory.
            _kill_group(proc)

### Call 165

Command:
    grep -n "def _host\b\|def _host(" -A25 tests/test_host_cases.py | grep -n "scope" | head
Exit: 0
Stages: 0 1 0
Output:
    (Bash completed with no output)

### Call 166

Command:
    grep -n "scope = \|scope=\|\[cases\]" tests/test_host_cases.py | head -8
Exit: 0
Stages: 0 0
Output:
    1:"""313: a host's own skills' cases, declared in its base branch's `[cases]`.
    96:    return (f'[cases]\nscope = "{call} {kind} {{base}} {{checkout}}"\n'
    101:    """`[cases]` running scripts in the repo's `tools/`, by the interpreter running the tests."""
    103:    return (f'[cases]\nscope = "{call} {scope} scope {{base}} {{checkout}}"\n'
    135:    """A host repo whose main commits `config` (`[cases]` pointing at the fake when "") and
    202:    """R3: no `[cases]`: `available: false`, the same skip from `run-cases`, and nothing started
    216:    """R4: `[cases]` on the change's branch alone is never read."""
    230:    """R4: a base config that won't parse leaves `[cases]` unset."""

### Call 167

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:80]
        t = t.replace(old, new)
    rep('''def test_a_check_out_of_time_is_recorded_as_timed_out(tmp_path, capsys, cmd) -> None:''',
        '''def test_a_check_out_of_time_is_recorded_as_timed_out(tmp_path, capsys, monkeypatch, cmd) -> None:''')
    rep('''    root = _repo(tmp_path)
        slow = [_named("It hangs", "tail -f README.md", "Timeout: 1"),
                _named("So does it", "tail -f README.md", "Timeout: 2")]  # fmt: skip''', '''    root = _repo(tmp_path)
        # Each hanging check held to a fifth of a second through the real kill, its own limit still
        # the one recorded (670 R20).
        real = sdlc._communicate_whole

        def hung(proc, timeout):
            return real(proc, 0.2 if "tail -f" in proc.args[-1] else timeout)

        monkeypatch.setattr(sdlc, "_communicate_whole", hung)
        slow = [_named("It hangs", "tail -f README.md", "Timeout: 1"),
                _named("So does it", "tail -f README.md", "Timeout: 2")]  # fmt: skip''')
    rep('''    monkeypatch.setattr(factory.landing, "PROBE_TIMEOUT", 1)
        command = {''', '''    # Only the probe that must run out has its limit cut (670 R20).
        monkeypatch.setattr(factory.landing, "PROBE_TIMEOUT", 0.2 if answer == "timeout" else 1)
        command = {''')
    p.write_text(t)
    EOF
    uv run --group dev ruff format -q tests/test_land.py; time uv run --group dev pytest -q tests/test_land.py -k "test_a_check_out_of_time_is_recorded_as_timed_out or test_the_probe_leaves_no_tree_and_writes_no_checkout" --durations=4 2>&1 | grep -E "^E  |passed|failed|s call"
Exit: 0
Stages: 0
Output:
    1.31s call     tests/test_land.py::test_a_check_out_of_time_is_recorded_as_timed_out[precheck]
    1.08s call     tests/test_land.py::test_a_check_out_of_time_is_recorded_as_timed_out[accept]
    0.31s call     tests/test_land.py::test_the_probe_leaves_no_tree_and_writes_no_checkout[timeout]
    0.12s call     tests/test_land.py::test_the_probe_leaves_no_tree_and_writes_no_checkout[refuse]
    6 passed, 360 deselected in 3.59s
    uv run --group dev pytest -q tests/test_land.py -k  --durations=4 2>&1  1.42s user 0.75s system 58% cpu 3.701 total
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 168

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_pr_reading.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:80]
        t = t.replace(old, new)
    rep('''    with monkeypatch.context() as m:
            m.setenv("FAKE_GH_HOLD_PR", str(held))
            out = tracker.proposal(n, timeout=1)
            assert out["state"] == "unknown" and "timed out after 1s" in out["why"], out
            listed = tracker.open_proposals("main", 5, 1)
            assert listed["open"] == [] and "timed out after 1s" in listed["why"], listed''',
    '''    limit = 0.5  # 670 R20
        with monkeypatch.context() as m:
            m.setenv("FAKE_GH_HOLD_PR", str(held))
            out = tracker.proposal(n, timeout=limit)
            assert out["state"] == "unknown" and f"timed out after {limit:.0f}s" in out["why"], out
            listed = tracker.open_proposals("main", 5, limit)
            assert listed["open"] == [] and f"timed out after {limit:.0f}s" in listed["why"], listed''')
    rep('''    held = _held(tmp_path, monkeypatch)
        limit, margin, was = 2, 15, _views(fake)
        monkeypatch.setattr(sdlc.pr_reading, "PR_TIMEOUT", limit)
        began = time.monotonic()
        shown = _status(root, capsys, monkeypatch)
        assert time.monotonic() - began < limit + margin
        assert _views(fake) == was + 1
        assert shown.count("(GitHub couldn't be read: gh pr view timed out after 2s)") == 1''',
    '''    held = _held(tmp_path, monkeypatch)
        # The one limit, spent by the first read: told by the one view asked, never a clock (670 R20).
        limit, was = 0.5, _views(fake)
        monkeypatch.setattr(sdlc.pr_reading, "PR_TIMEOUT", limit)
        shown = _status(root, capsys, monkeypatch)
        assert _views(fake) == was + 1
        said = f"(GitHub couldn't be read: gh pr view timed out after {limit:.0f}s)"
        assert shown.count(said) == 1, shown''')
    p.write_text(t)
    EOF
    uv run --group dev ruff check -q --fix tests/test_pr_reading.py; uv run --group dev ruff format -q tests/test_pr_reading.py; time uv run --group dev pytest -q tests/test_pr_reading.py -k "test_a_proposal_that_times_out_or_won_t_start_is_unknown or test_every_read_of_a_run_shares_one_limit or test_status_asks_once_an_interval" --durations=3 2>&1 | grep -E "^E  |passed|failed|s call"
Exit: 0
Stages: 0
Output:
    3.64s call     tests/test_pr_reading.py::test_every_read_of_a_run_shares_one_limit
    1.69s call     tests/test_pr_reading.py::test_status_asks_once_an_interval
    1.41s call     tests/test_pr_reading.py::test_a_proposal_that_times_out_or_won_t_start_is_unknown
    3 passed, 95 deselected in 7.84s
    uv run --group dev pytest -q tests/test_pr_reading.py -k  --durations=3 2>&1  3.29s user 2.22s system 69% cpu 7.942 total

### Call 169

Command:
    grep -n "read-only list\|def _read_only_check\|READ_ONLY_CHECK\|def check_shape\|off_list\|def off_the_list" scripts/sdlc.py plugins/factory/scripts/factory.py | head -15; ls .sdlc/work/*/checks.md 2>/dev/null | head; git log --all --format=%H -n 200 -- '.sdlc/work/*/checks.md' | head -2
Exit: 0
Stages: 141 0
Output:
    scripts/sdlc.py:4176:    a host command is the host's own read-only listing, run like `close_list`."""
    plugins/factory/scripts/factory.py:2373:        "checks run before stage: test when every command is on the read-only list, "
    plugins/factory/scripts/factory.py:5671:    read-only list are recorded then, named in `off_list` (`record_off_list()`, 652 R4)."""
    plugins/factory/scripts/factory.py:5685:           "paths": len(lines), "off_list": record_off_list(root, folder, n)}  # fmt: skip
    plugins/factory/scripts/factory.py:5702:# no shape the read-only list passes can say what it says.
    plugins/factory/scripts/factory.py:5710:def off_list_path(folder: Path, n: int) -> Path:
    plugins/factory/scripts/factory.py:5711:    """Round `n`'s record of the checks the read-only list refuses (652 R4), beside its gate's."""
    plugins/factory/scripts/factory.py:5720:def off_list_checks(root: Path, folder: Path) -> list[dict] | None:
    plugins/factory/scripts/factory.py:5741:def record_off_list(root: Path, folder: Path, n: int) -> list[str]:
    plugins/factory/scripts/factory.py:5742:    """Write round `n`'s off-list record, vouched, one JSON line a check `off_list_checks()`
    plugins/factory/scripts/factory.py:5745:    path = off_list_path(folder, n)
    plugins/factory/scripts/factory.py:5746:    found = off_list_checks(root, folder) or []
    plugins/factory/scripts/factory.py:11095:    checks' read-only list (`landing.read_only_command()`), or `sed -n` printing lines by number
    plugins/factory/scripts/factory.py:11711:        # Sent the red gate's record, the checks off the read-only list (652 R6), or both.
    plugins/factory/scripts/factory.py:11712:        off = state.get("off_list") or []
    (eval):1: no matches found: .sdlc/work/*/checks.md
    2a4fada8f99d162b77944645ab7a566e64966c7c
    449c9d51227b41d814fd06775002c014a5e150ce

### Call 170

Command:
    grep -n "def read_only_command" -A60 plugins/factory/scripts/landing.py | head -90
Exit: 0
Stages: 0 0
Output:
    2422-            if program in GREPS and (
    2423-                (prefix and any(long.startswith(name) for long in GREP_FOLLOWS_LONG))
    2424-                or (short and follows & set(word[1:]))
    2425-                or (word.startswith("-") and GREP_FOLLOWS_ACTION in word)
    2426-                or word == GREP_FOLLOWS_ACTION
    2427-            ):
    2428-                return f"`{word}` makes grep follow symlinks, which can lead out of the checkout"
    2429-            if program in GREPS and (name in GREP_REFUSED_LONG or word.startswith("---")):
    2430-                return (
    2431-                    f"`{word}` makes grep (ugrep) run a program, write a file, or read options "
    2432-                    f"or file names from one"
    2433-                )
    2434-            values = [word]
    2435-            if word.startswith("-"):
    2436-                values = [word.partition("=")[2]] if "=" in word else []
    2437-                if not values and not word.startswith("--") and len(word) > 2:
    2438-                    values = [word[2:]]
    2439-            for value in values:
    2440-                if value and (why := _path_refusal(value, checkout)):
    2441-                    return why

### Call 171

Command:
    grep -n "^READ_ONLY_PROGRAMS\|^READ_ONLY_GIT\b\|^READ_ONLY_GIT =" -A12 plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py | head -30
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:2294:READ_ONLY_PROGRAMS = frozenset({"grep", "ugrep", "cat", "head", "tail", "wc", "test", "[", "true",
    plugins/factory/scripts/landing.py-2295-                                "false", "git"})  # fmt: skip
    plugins/factory/scripts/landing.py:2296:READ_ONLY_GIT = frozenset({"log", "show", "diff"})
    plugins/factory/scripts/landing.py-2297-READ_ONLY_GIT_REFUSED = ("--output", "--ext-diff", "--textconv")
    plugins/factory/scripts/landing.py-2298-# grep's flags that follow a symlink while recursing (GNU `-R`, BSD `-S` and `-O`, ugrep `-R` and
    plugins/factory/scripts/landing.py-2299-# `-S`), which the path rule can't see: a link inside the checkout read through to a file outside.
    plugins/factory/scripts/landing.py-2300-GREP_FOLLOWS = frozenset("RSO")
    plugins/factory/scripts/landing.py-2301-# The greps the flag rules below bind: `ugrep` named as itself is one, its `-O` read as ugrep's
    plugins/factory/scripts/landing.py-2302-# extension filter (`UGREP_EXTENSION`), not BSD's follow, since its command word proves the binary
    plugins/factory/scripts/landing.py-2303-# with nothing run (320). `ug` is not on the list: it loads a `.ugrep` config, which may run a
    plugins/factory/scripts/landing.py-2304-# program. Any other grep, ugrep under the name `grep` included, keeps every flag refused.
    plugins/factory/scripts/landing.py-2305-GREPS = frozenset({"grep", "ugrep"})
    plugins/factory/scripts/landing.py-2306-UGREP_EXTENSION = frozenset("O")
    plugins/factory/scripts/landing.py-2307-# GNU grep takes any unambiguous prefix of a long option, so every name with three or more
    plugins/factory/scripts/landing.py-2308-# characters after its `--` (`GREP_FOLLOWS_MIN`) that begins one of these is refused (`--der` on,

### Call 172

Command:
    for f in tests/test_factory_gate.py tests/test_hand_gate.py tests/test_remote_gate.py tests/test_machine.py tests/test_gate_queue.py tests/test_factory_park.py tests/test_land.py tests/test_host_cases.py tests/test_retro.py tests/test_factory_seed.py tests/test_windows.py tests/test_static_gate.py tests/test_factory_stop.py tests/test_pr_reading.py; do echo "$f $(grep -cE 'time\.(monotonic|time)\(\) - [A-Za-z_]+ *<' $f) base=$(git show HEAD:$f | grep -cE 'time\.(monotonic|time)\(\) - [A-Za-z_]+ *<')"; done; grep -nE 'time\.(monotonic|time)\(\) - [A-Za-z_]+ *<' tests/test_*.py | head
Exit: 0
Output:
    tests/test_factory_gate.py 0 base=2
    tests/test_hand_gate.py 0 base=1
    tests/test_remote_gate.py 0 base=0
    tests/test_machine.py 0 base=0
    tests/test_gate_queue.py 0 base=0
    tests/test_factory_park.py 0 base=1
    tests/test_land.py 0 base=1
    tests/test_host_cases.py 0 base=1
    tests/test_retro.py 0 base=0
    tests/test_factory_seed.py 0 base=0
    tests/test_windows.py 0 base=0
    tests/test_static_gate.py 0 base=0
    tests/test_factory_stop.py 2 base=4
    tests/test_pr_reading.py 0 base=1
    tests/test_factory_stop.py:91:    assert time.monotonic() - began < 30
    tests/test_factory_stop.py:141:    assert time.monotonic() - began < 30
    tests/test_train.py:278:    assert time.monotonic() - start < 600

### Call 173

Command:
    P='in_process.in_process(monkeypatch, factory, sdlc)'; for f in seed spike gate loop decisions autopilot; do echo "$f $(grep -cF "$P" tests/test_factory_$f.py 2>/dev/null || grep -cF "$P" tests/test_$f.py)"; done; grep -cF 'in_process.in_process(monkeypatch, trains.factory, trains.sdlc)' tests/test_patch_round.py; grep -cF 'threading.Timer(' tests/test_machine.py; grep -c '_module_empties()' tests/test_land.py; grep -cE 'ast\.parse\(.*read_text\(' tests/test_modules.py; grep -cF '"--script"' tests/test_evals.py; grep -cF 'in_process.run_main(' tests/test_evals.py tests/test_factory_agent.py; grep -cF 'time.sleep(0.8)' tests/test_gate_queue.py
Exit: 0
Output:
    seed 1
    spike 1
    gate 3
    loop 7
    decisions 6
    autopilot 3
    1
    2
    2
    1
    0
    tests/test_evals.py:1
    tests/test_factory_agent.py:1
    0

### Call 174

Command:
    uv run --quiet --script scripts/sdlc.py checks 670 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('problems'), d.get('warnings')); print([c['name'] for c in d['checks']])"
Exit: 0
Stages: 0 0
Output:
    [] ["checks.md: ## The docs name the in-process files: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"]
    ['Seed and spike run in-process', 'Named tests run in-process', 'The docs name the in-process files', 'Each file parses a script once', 'No clock bound in the named tests', 'Slot waits keep their grace', 'Every test is still there', 'No scr

### Call 175

Command:
    uv run --quiet --script scripts/sdlc.py checks 670 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('problems'), d.get('warnings'))"; git diff --stat -- scripts plugins/factory/scripts; SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 670 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed']); [print(c['name'], c['passed'], c['output'][-300:]) for c in d['checks'] if not c['passed']]"
Exit: 0
Output:
    [] []
    True

### Call 176

Command:
    grep -n "BREAK" -A6 tests/test_factory_decisions.py | head -8
Exit: 0
Stages: 0 0
Output:
    1898:def test_no_second_upgrade(tmp_path, capsys, monkeypatch) -> None:  # BREAK
    1899-    """R5: once upgraded, a later upgrade answer is no upgrade, and the command refuses."""
    1900-    in_process.in_process(monkeypatch, factory, sdlc)
    1901-    root, folder = _tier1_run(tmp_path)
    1902-    assert _upgrade(root, capsys)[0] == 0
    1903-    ledger = folder / "decisions.md"
    1904-    ledger.write_text(

### Call 177

Command:
    grep -n '"SLOT_WAIT", 0.26)' tests/test_machine.py | head -1; grep -n "^def test_status_json_gives_the_open_outcomes" tests/test_autopilot.py; grep -n "in the two files\|every test file naming the marker are" tests/test_land.py
Exit: 0
Output:
    473:    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    3214:def test_status_json_gives_the_open_outcomes(tmp_path, monkeypatch) -> None:
    395:    """349 R6, 670 R3: the tests marked `real_processes` in every test file naming the marker are

### Call 178

Command:
    SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 670 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed']); [print(c['name'], c['passed']) for c in d['checks']]"
Exit: 0
Output:
    False
    Seed and spike run in-process False
    Named tests run in-process False
    The docs name the in-process files False
    Each file parses a script once False
    No clock bound in the named tests False
    Slot waits keep their grace False
    Every test is still there False
    No script changes True

### Call 179

Command:
    SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 670 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed']); [print(c['name'], c['passed']) for c in d['checks'] if not c['passed']]"; git status --short
Exit: 0
Output:
     M tests/test_factory_sweep.py
     M tests/test_factory_tune.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_host_cases.py
     M tests/test_land.py
     M tests/test_machine.py
     M tests/test_modules.py
     M tests/test_patch_round.py
     M tests/test_pr_reading.py
     M tests/test_pull_request.py
     M tests/test_remote_gate.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_stage_lifecycle.py
     M tests/test_static_gate.py
     M tests/test_train.py
     M tests/test_windows.py
     M tests/train_driver.py
    ?? .sdlc/work/670-tests-fewer-launches-one-parse-no-clock-waits/

### Call 180

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py::test_no_second_upgrade tests/test_land.py::test_every_module_cache_is_reset_or_named tests/test_land.py::test_the_boundary_set_is_named tests/test_autopilot.py::test_status_json_gives_the_open_outcomes "tests/test_machine.py" -k "no_second_upgrade or module_cache or boundary_set or open_outcomes or one_turn_bounds" 2>&1 | tail -3; uv run --group dev pytest -q tests/test_hand_gate.py -k killed 2>&1 | tail -2; uv run --group dev pytest -q tests/test_factory_sweep.py -k owed 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .......                                                                  [100%]
    7 passed, 637 deselected in 3.16s
    .                                                                        [100%]
    1 passed, 91 deselected in 0.24s
    ...............                                                          [100%]
    15 passed, 17 deselected in 2.76s

### Call 181

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py 2>&1 | tail -2; uv run --group dev ruff check . 2>&1 | tail -2; uv run --group dev ruff format --check . 2>&1 | tail -2; find . -name '*-E' -not -path './.git/*' | head; git diff --stat -- scripts plugins/factory/scripts tests/conftest.py check.sh | tail -1
Exit: 0
Stages: 0 0
Output:
    ..............................................................           [100%]
    134 passed in 37.64s
    All checks passed!
    526 files already formatted

### Call 182

Command:
    git grep -n -e 'test_train.py and test_land' -e 'real_processes' -e 'REAL_PROCESS_TESTS' -e 'in_process' -- README.md docs plugins/factory/README.md AGENTS.md pyproject.toml .sdlc/*.md | head -30; echo ---; git grep -n -i -e 'static.*budget' -e 'wall.clock' -e 'BUDGET_S' -- README.md docs AGENTS.md .sdlc/*.md plugins/factory/README.md tests/static_gate.py | head
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:125:`tests/test_factory_spike.py` run in-process (`tests/in_process.py`), and a few named tests
    docs/CONTRIBUTING.md:131:`_sdlc()` call to stand in for runs a script's `main()` through `in_process.run_main()`. Git, a host's check and the stand-in `claude` stay real
    docs/CONTRIBUTING.md:134:kill or a cancel from another process), carries `@pytest.mark.real_processes` and joins
    docs/CONTRIBUTING.md:135:`REAL_PROCESS_TESTS`, the one list of them, whichever file holds the test; `uv run --group dev
    docs/CONTRIBUTING.md:136:pytest -q -m real_processes` runs that set alone. A new
    pyproject.toml:44:  "real_processes: keeps real child processes, which test_train.py, test_land.py, test_factory_seed.py and test_factory_spike.py otherwise run in-process (tests/in_process.py); every marked test is named in REAL_PROCESS_TE
    ---
    AGENTS.md:30:                                             # pytest --static (the budgets and shape tests),
    tests/static_gate.py:3:Each test in `STATIC` reads this repo's files and nothing else: the skills' budgets, AGENTS.md's
    tests/static_gate.py:9:and `tests/test_static_gate.py` holds the CPU time of the set's run under `BUDGET_S`.
    tests/static_gate.py:28:BUDGET_S = 5.0

### Call 183

Command:
    sed -n 120,140p docs/CONTRIBUTING.md; git grep -n -i -e 'wall' -- docs/CONTRIBUTING.md | head
Exit: 0
Stages: 0 0
Output:
    environment; the script declares its own dependencies inline, and the two lists are kept in step.

    `tests/test_train.py`, `tests/test_land.py`, `tests/test_factory_seed.py` and
    `tests/test_factory_spike.py` run in-process (`tests/in_process.py`), and a few named tests
    elsewhere turn the mode on for themselves alone: each `sdlc.py` call `factory._sdlc()` makes, and
    each step the train loop takes (`_run_one()`, `_run_group()`), goes through the script's own
    `main()` in the test's process, under the argv, working directory and environment the child would
    get, with the caches a fresh process starts empty emptied and everything put back after. A test
    there that starts `sdlc.py` or `factory.py` as a process fails as it starts; a test with no
    `_sdlc()` call to stand in for runs a script's `main()` through `in_process.run_main()`. Git, a host's check and the stand-in `claude` stay real
    processes. A test that needs a real child, to prove a process boundary (the loop's steps as
    subprocesses, the run lock passed by `TRAIN_RUN_ENV`, `_sdlc()` through `uv run --script`, a
    kill or a cancel from another process), carries `@pytest.mark.real_processes` and joins
    `REAL_PROCESS_TESTS`, the one list of them, whichever file holds the test; `uv run --group dev
    pytest -q -m real_processes` runs that set alone. A new
    module-level cache in a script is emptied there too (`RESET`), or the test that reads the scripts
    fails.

    A factory build round in this repo gates on `./check.sh --round --remote`, its `[commands]
    docs/CONTRIBUTING.md:357:   or sits under a branch or in a loop that never runs, or behind an exception it swallows.

### Call 184

Command:
    SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 670 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'])"; ls .sdlc/work/670-tests-fewer-launches-one-parse-no-clock-waits/ .sdlc/work/670-tests-fewer-launches-one-parse-no-clock-waits/build 2>&1
Exit: 0
Output:
    True
    .sdlc/work/670-tests-fewer-launches-one-parse-no-clock-waits/:
    build
    checks.md
    intent.md
    plan.md
    runs
    spec.md

    .sdlc/work/670-tests-fewer-launches-one-parse-no-clock-waits/build:
    base-shots.md

### Call 185

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 670 > /tmp/b670/check.log 2>&1; echo "exit $?"; tail -25 /tmp/b670/check.log
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    670-tests-fewer-launches-one-parse-no-clock-waits: the remote gate warns: the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $90 would carry it there

### Call 186

Command:
    cd /tmp/b670 && grep -n -E 'passed|failed|Ran on|remote|ruff|All checks' check.log | head -20
Exit: 0
Stages: 0 0
Output:
    1:670-tests-fewer-launches-one-parse-no-clock-waits: weighed check 662.7s here, round_remote 97.7s overhead, so remote
    3:8 passed, 724 deselected in 1.38s
    8:Remote gate passed: run 52427288397
    57:✔ Validation passed
    102:✔ Validation passed
    103:670-tests-fewer-launches-one-parse-no-clock-waits: the remote gate warns: the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $90 would carry it there
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits

### Call 187

Command:
    cd <path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits/.sdlc/work/670-tests-fewer-launches-one-parse-no-clock-waits && grep -n -E '^(R[0-9]+|[0-9]+\.|- \*\*R|## )' spec.md | head -60; grep -n '^## ' checks.md
Exit: 0
Output:
    205:18. R18. In `tests/test_machine.py`, each test that expects a slot wait to expire sets `SLOT_POLL`
    212:19. R19. A long ceiling whose waiter runs in the test's own process ends as soon as what it checks
    217:20. R20. Real limits are shortened only where the check that must run out is alone in hitting
    242:21. R21. No test the base branch has is renamed or removed, and no test is merged. Check: the
    245:22. R22. No file under `scripts/` or `plugins/factory/scripts/` changes, and neither does
    249:## Design
    325:## Contracts touched
    361:## Alternatives rejected
    378:- **Removing a bound on time with nothing in its place**, or shortening every check's limit. The
    400:## Verification
    417:- **Re-measure.** On a quiet machine, all cores, run the full suite as the baseline was run:
    433:- **Remote.** After the next full remote run, compare the per-file seconds the runners keep with
    13:## Seed and spike run in-process
    24:## Named tests run in-process
    44:## The docs name the in-process files
    61:## Each file parses a script once
    74:## No clock bound in the named tests
    94:## Slot waits keep their grace
    104:## Every test is still there
    117:## No script changes

### Call 188

Command:
    sed -n 160,248p spec.md; sed -n 400,440p spec.md
Exit: 0
Output:
      `-p spawnprof`, with `PYTHONPATH` naming `.sdlc/reports/test-speed-2026-12-29/data` in the main
      checkout and `SPAWNPROF_DIR` an output folder. Compare with that folder's `data/spawn_rows.json`.
      Healthy:
      - `uv` children fall from 827 by about 650, less what R2's kept tests start;
      - `tests/test_factory_seed.py` falls from 475 children and 196.3 s, `tests/test_factory_spike.py`
        from 73 and 39.9 s, and the marshal test from 18.59 s;
      - own-CPU seconds fall in `tests/test_modules.py` (49.1), `tests/test_windows.py` (18.6) and the
        two push-guard tests (about 16.6);
      - `test_a_check_out_of_time_is_recorded_as_timed_out`, `test_each_kind_of_step_waits_for_its_weight`
        and `test_a_waiting_ticket_names_its_cause` fall from 10.78 s, 7.24 s and 6.25 s.
    - **Under load.** Run the touched tests several times beside a full suite
      (`uv run --group dev pytest -q -n auto --dist worksteal` in another shell) and see none red.
    - **Seeded faults.** Each converted file still fails on one fault planted in the seed path (for
      example, `open-seed` writing the wrong heading). Each rendezvous fails when its sessions are
      forced to start one after another (for example, `[machine] slots = 1` in the test's host).
    - **Remote.** After the next full remote run, compare the per-file seconds the runners keep with
      the baseline's `data/files.tsv`: 192.7, 33.2, 64.5, 26.5, 20.7 and 70.6 for the seed, spike,
      modules, windows, skills and machine files.
    - **After landing**, rebuild the impact map by hand (`uv run --group dev --with coverage python
      tests/impact_map.py build`).

### Call 189

Command:
    cd <path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits && git show $(git merge-base HEAD main):tests/test_machine.py | sed -n 1760,1800p; echo ----; grep -n '1\.5' tests/test_machine.py | head
Exit: 0
Output:
        capfd.readouterr()
        rows = _use_rows(folder)
        assert [r["step"] for r in rows] == ["check", "gate", "check", "gate"], rows
        assert all(r["cpu"] > 0 for r in rows), rows
        assert all(r["wall"] >= 1.5 for r in rows[2:]), rows


    def test_a_wait_that_runs_out_writes_no_use_row(tmp_path, monkeypatch) -> None:
        """360 R4: a step that never held its slots keeps its wait row and writes no use row."""
        root = _burning_change(tmp_path, monkeypatch, "check")
        folder = root / ".sdlc" / "work" / NAME
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        with ExitStack() as stack:
            _hold_all(stack, root, 6)
            assert STEPS["check"](root) == 1
    ----
    246:    ['"weight": 0', '"weight": -1', '"weight": true', '"weight": 1.5', '"weight": "2"',
    1485:    read = _readings(monkeypatch, {"load": 1.5, "stalled": stalled})
    1490:        "pressure": False, "load": 1.5, "cores": 10, "stalled": stalled}  # fmt: skip
    5333:       10.11, 0.872, 0.917, 0.901, 0.936, 0.841, 0.996, 0.995, 0.966, 0.875, 1.005, 1.558, 1.774,

### Call 190

Command:
    cd <path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits/.sdlc/work/670-tests-fewer-launches-one-parse-no-clock-waits && sed -n 27,106p spec.md
Exit: 0
Output:
       guard isn't on in these files, so the `checks.md` section *Named tests run in-process* also fails
       on `"--script"` or `FACTORY_PY` left in those four tests.
    7. R7. `test_every_module_cache_is_reset_or_named` (`tests/test_land.py`) computes
       `_module_empties()` once, into a local. Check: the test passes, and the `checks.md` section
       *Named tests run in-process* fails on more than one call to `_module_empties(` in its body.
    8. R8. Every doc that says which files run in-process says the new truth:
       - `tests/in_process.py`'s module docstring and the comment above `REAL_PROCESS_TESTS`;
       - `pyproject.toml`'s `real_processes` marker text;
       - `docs/CONTRIBUTING.md`'s paragraph naming `tests/test_train.py` and `tests/test_land.py`;
       - the module docstrings of `tests/test_factory_seed.py` and `tests/test_factory_spike.py`
         ("runs the real `sdlc.py` through `factory._sdlc()`");
       - `test_the_boundary_set_is_named`'s docstring ("in the two files");
       - `test_candidates_come_from_the_real_status_json`'s ("no stand-in for `_sdlc`").

       Each says the real `sdlc.py` runs through its own `main()` in the test's process, and that the
       boundary set is the one list. Check: the `checks.md` section *The docs name the in-process
       files* greps for each old sentence's absence and for the seed and spike files' names in
       CONTRIBUTING's paragraph and the marker text.

    Part (b): each script parsed once

### Call 191

Command:
    sed -n 24,44p checks.md; cd ../../.. && grep -n 'FACTORY_PY\|--script' tests/test_factory_agent.py | head
Exit: 0
Stages: 0 0
Output:
    grep -cF 'in_process.in_process(monkeypatch, factory, sdlc)' tests/test_factory_gate.py | grep -qx 3
    grep -cF 'in_process.in_process(monkeypatch, factory, sdlc)' tests/test_autopilot.py | grep -qx 3
    grep -cF 'in_process.in_process(monkeypatch, factory, sdlc)' tests/test_factory_loop.py | grep -qx 7
    grep -cF 'in_process.in_process(monkeypatch, factory, sdlc)' tests/test_factory_decisions.py | grep -qx 6
    grep -qF 'stand_in = in_process.sdlc_stand_in(factory, sdlc)' tests/test_factory_tune.py
    grep -qF 'def run_main(factory, sdlc, main, argv' tests/in_process.py
    grep -cF '"--script"' tests/test_evals.py | grep -qx 0
    grep -cF 'in_process.run_main(factory, sdlc, sdlc.main' tests/test_evals.py | grep -qx 1
    grep -cF 'in_process.run_main(factory, sdlc, factory.main' tests/test_factory_agent.py | grep -qx 1
    grep -cF '_module_empties(' tests/test_land.py | grep -qx 2
    ```

    ## The docs name the in-process files
    21:    FACTORY_PY,
    1388:    brief = (FACTORY_PY.parent.parent / "agents" / "spec-writer.md").read_text(encoding="utf-8")
    2480:    source = FACTORY_PY.read_text(encoding="utf-8")
    2484:    for path in FACTORY_PY.parent.glob("*.py"):
    2485:        if path != FACTORY_PY:
    2563:    for path in FACTORY_PY.parent.glob("*.py"):
    2566:    scripts = FACTORY_PY.parents[3] / "scripts"

