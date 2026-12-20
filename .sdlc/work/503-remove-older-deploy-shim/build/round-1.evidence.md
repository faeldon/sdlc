# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6793e177-2a88-489c-8635-859b7da79bf7
Task: build

### Call 1

Command:
    ls .sdlc/work/503-remove-older-deploy-shim && cat .sdlc/work/503-remove-older-deploy-shim/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Keep the shim one more release** by moving its `remove_in` past the first release that carries 488. This was offered at intent, and the person chose to remove it now. Keeping it would ship a shim whose only readers are hosts that update
    - **Migrate the record once**, rewriting an old entry into the new shape on read or on the next write. That is a shim under another name, needing its own registry entry. A write on the read path would also break "status and the board write
    - **A special line for an old state** in `status` and the board ("written by an earlier plugin: `sdlc.py deployed NNN` clears it"). That is a new reader that knows the old states by name, so it is a shim with its own `remove_in`. The generi
    - **Drop entries in a state `deploy_record()` doesn't know**. That would silently forget a deploy the person still owes, and let the next close go ahead past it, against the intent's constraint that an old entry still blocks.
    - **Make `_open_deploys()` skip an unknown state**. Same reason, and it would mean editing a sensitive path for no gain.
    - **The further subtraction: delete `.sdlc/deprecations.toml` now that it is empty.** Rejected because the repo keeps the registry it asks hosts to keep (`test_this_repos_shims_are_well_formed_and_not_overdue` asserts `exists`), and the nex
    - **Teach the board's `deployView()` to word an unknown state better than "its close stopped"**. It is cosmetic. The page's JavaScript is not run by the suite, and nothing in the intent asks for it.

    ## Verification

    - `./check.sh` from the worktree: ruff, the format check, pytest and `claude plugin validate --strict` all pass. Healthy output ends with pytest's `passed` line, no failures, and the validator's success.
    - `uv run --group dev pytest -q tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_deprecations.py`: all pass. Among them are `test_an_entry_in_a_state_no_reader_knows_is_shown_as_written`, `test_a_rerun_with_no_deploy
    - `checks.md` *The shim is gone* and *REFERENCE.md says what an old entry does* each exit 0, run through `sdlc.py accept` at ship or `factory.py accept` at the landing.
    - The person's, after this lands, at `/sdlc:release` from the main checkout: `uv run --quiet --script scripts/sdlc.py release --check --version 2.1.0` lists no refusal starting `shim older-deploy-record is due by`. It reads `.sdlc/deprecati

    ?? .sdlc/work/503-remove-older-deploy-shim/
    10e8e2eb Close 495-one-record-reader
    8d152d13 One reader of a factory run's records, loaded by both scripts, in place of pinned copies
    eae79e9b Update 2026-12-20-30

### Call 2

Command:
    grep -rn "older_deploy\|older-deploy\|earlier plugin" scripts tests docs AGENTS.md .sdlc/deprecations.toml plugins README.md; cat .sdlc/deprecations.toml; grep -n "DEPLOY_RECORD\b" scripts/sdlc.py | head
Exit: 0
Output:
    # carry one, and `/sdlc:status` lists those due. A path kept for good is not a shim and has no
    # entry here: the no-manifest drift, and whatever reads what history holds, which never migrates.
    # A RETIRED_KEYS entry is a shim, its drift note removed with the rest.
    #
    # [[shim]]
    # name = "old-flag"                       # unique
    # remove_in = "2.0.0"                     # quoted X.Y.Z: the release that no longer carries it
    # where = "scripts/sdlc.py load_config"   # where the shim is
    # test = "tests/test_sdlc.py::test_old_flag_still_reads"   # optional: the test that goes with it

    [[shim]]
    name = "older-deploy-record"
    remove_in = "2.1.0"
    where = "scripts/sdlc.py older_deploy"
    test = "tests/test_deploy.py::test_a_deploy_record_from_before_reads_as_deploying_or_stopped"
    4768:DEPLOY_RECORD = "sdlc-deploy.json"
    4787:        data = json.loads((where / DEPLOY_RECORD).read_text(encoding="utf-8")) if where else {}
    4837:    path = where / DEPLOY_RECORD
    4842:        tmp = path.with_name(f"{DEPLOY_RECORD}.{os.getpid()}.tmp")
    4926:    `DEPLOY_RECORD`, in either state, under `_main_lock()` so it never races a close's write. It

### Call 3

Command:
    sed -n 4750,4960p scripts/sdlc.py; sed -n 175,195p docs/REFERENCE.md
Exit: 0
Output:
    Exit 0 removes the entry, and close reports `deploy: {state: done}`. Either way the change has
    landed and close exits 0. A deploy past thirty minutes is killed with its whole process group,
    never its shell alone, and is stopped. A host's `SDLC-OWED:` lines are no longer read; they show as printed, like any other line.

    Close never retries a deploy, a rerun of close included: a deploy has effects outside the repo.
    Close writes `started` just before it starts the command, and a rerun runs the deploy only when
    it takes the lock itself and finds the entry `deploying` with no `started`. An entry with
    `started` and its lock free is a close that ended mid-deploy: the rerun records it as stopped,
    with why, and runs nothing, since it may have run. A rerun beside a close still running it runs
    nothing and writes nothing. An entry an earlier plugin wrote reads as one of the two states, an
    unfinished one as already started.

    While any entry is there for another change, in either state, a running one included, close
    refuses the next change (and `--check` says so), with the entry's line, which says only what
    happened. `status` shows a running deploy under Landing, with its command and since when, and
    every other entry under Needs you, a stopped one followed by its kept lines, stdout's then
    stderr's. Once the person has done what a stopped deploy's output says, `sdlc.py deployed <NNN>`,
    their word that it is done, removes the entry and runs nothing; it refuses while the deploy
    runs. `/sdlc-factory:land` follows it in the line while a landing train holds the change. On the

### Call 4

Command:
    sed -n 1,80p tests/test_deploy.py; grep -n "^def test\|^@pytest" tests/test_deploy.py
Exit: 0
Output:
    355:@pytest.mark.parametrize("how", ["cannot start", "config unreadable", "record unwritable"])
    356:def test_a_deploy_that_cannot_start_is_stopped_with_why(tmp_path, capsys, monkeypatch, how) -> None:
    421:def test_the_lock_is_held_for_the_deploys_life(tmp_path, capsys, monkeypatch) -> None:
    448:def test_a_rerun_after_a_stop_before_the_deploy_runs_it_once(tmp_path, capsys, monkeypatch) -> None:
    464:def test_a_rerun_never_runs_a_started_deploy(tmp_path, capsys, monkeypatch) -> None:
    485:def test_a_deploy_another_close_started_in_the_gap_is_never_run(
    525:def test_a_rerun_beside_a_running_deploy_runs_nothing(tmp_path, capsys, monkeypatch) -> None:
    547:@pytest.mark.parametrize("entry", [None, {"state": "stopped", "exit": 4, "line": "x", "at": "t"}])
    548:def test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing(
    569:def test_a_dropped_change_runs_no_deploy_and_is_never_refused(
    596:@pytest.mark.portable
    597:@pytest.mark.parametrize(
    616:def test_each_deploy_line_says_only_what_happened(entry, running, said) -> None:
    630:def test_deploys_of_tries_the_lock_and_never_makes_one(tmp_path) -> None:
    661:def test_a_deploy_record_from_before_reads_as_deploying_or_stopped(
    715:@pytest.mark.parametrize("kind", ["running", "crashed", "stopped"])
    716:def test_close_refuses_while_another_deploy_is_open(tmp_path, capsys, monkeypatch, kind) -> None:
    739:def test_the_merge_checks_again_under_the_lock(tmp_path, capsys, monkeypatch) -> None:
    757:def test_deployed_removes_the_entry_and_refuses_none(tmp_path, capsys, monkeypatch) -> None:
    781:def test_deployed_refuses_a_running_deploy(tmp_path, capsys, monkeypatch) -> None:

### Call 5

Command:
    sed -n 80,105p tests/test_deploy.py; sed -n 540,800p tests/test_deploy.py
Exit: 0
Output:
    def test_deployed_refuses_a_running_deploy(tmp_path, capsys, monkeypatch) -> None:
        """488 R12: while a close holds the change's deploy lock, `deployed` refuses, saying its
        deploy is running, and writes nothing; once it is free, it removes the entry."""
        root = _repo(tmp_path, "")
        _owe(root, "009-other", DEPLOYING)
        before = (sdlc.git_common_dir(root) / sdlc.DEPLOY_RECORD).read_bytes()
        monkeypatch.chdir(root)
        capsys.readouterr()
        fd = _held(root, "009-other")
        try:
            assert sdlc.cmd_deployed(root, "009") == 1
        finally:
            os.close(fd)
        [why] = json.loads(capsys.readouterr().out)["refusals"]
        assert "009-other" in why and "running" in why, why
        assert (sdlc.git_common_dir(root) / sdlc.DEPLOY_RECORD).read_bytes() == before
        assert sdlc.cmd_deployed(root, "009") == 0
        assert _record(root) == {}

### Call 6

Command:
    grep -n "def _owe\|def _held\|def _lock_file" -A10 tests/test_deploy.py | head -40; grep -n "test_a_running_deploy_is_landing_not_needs_you" -A60 tests/test_status.py; grep -n "test_the_state_and_page_carry_each_open_deploy" -A50 tests/test_board.py
Exit: 0
Output:
    5193-
    5194-def _epoch(text: str) -> float:
    5195-    return datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC).timestamp()
    5196-
    5197-
    5198-def _cost_row(role: str, started: str, ended: str) -> str:
    5199-    row = {"session": f"s-{role}-{started}", "role": role, "model": "m", "cost_usd": 0.5,
    5200-           "started": started, "ended": ended}  # fmt: skip
    5201-    return json.dumps(row) + "\n"
    5202-
    5203-
    5204-@pytest.mark.portable
    5205-def test_a_factory_card_times_its_run(repo) -> None:
    5206-    """450 R1: a factory card's `run` starts at its first timed costs row, else at the builder's
    5207-    first session; ends, once decided at `test`, at the last approver row that began before the
    5208-    landing did; and counts `elapsed` to the end, or to the state's clock while it runs. A card
    5209-    built by hand, and a run with neither source, has none."""
    5210-    records = sdlc.run_records
    5211-    folder = repo / ".sdlc" / "work" / "003-draft-export"
    5212-    bare = repo / "bare"

### Call 7

Command:
    grep -n "def _deploys\|^TAIL\|def _common\|def _hold\b" -A16 tests/test_status.py | head -60; grep -n "_step_deploy" -A50 scripts/closing.py | sed -n 1,80p | grep -n "deploying\|holds no deploy" 
Exit: 0
Output:
    261:def _hold(root: Path, change: str) -> int:
    262-    """`change`'s deploy lock, held as its close would hold it, until the descriptor is closed."""
    263-    fd = os.open(root / ".git" / sdlc.DEPLOY_LOCK.format(change), os.O_RDWR | os.O_CREAT, 0o644)
    264-    assert sdlc._try_lock(fd)
    265-    return fd
    266-
    267-
    268-def _section(out: str, name: str) -> list[str]:
    269-    """The lines of `status`'s section `name`, its heading included, up to the next one."""
    270-    lines = out.split(f"\n■ {name}", 1)[1].split("\n■ ", 1)[0]
    271-    return f"■ {name}{lines}".splitlines()
    272-
    273-
    274-def test_a_running_deploy_is_landing_not_needs_you(tmp_path, capsys, monkeypatch) -> None:
    275-    """488 R9: a deploy whose close holds its lock prints under Landing, counted there and never
    276-    in Needs you; with its lock free, the same entry is a close that stopped, under Needs you;
    277-    `--json` carries each with `running`, [] with none; status writes nothing."""
    56:1711-    # entry is `deploying` and no close has started it.
    76:1731-    if not entry or entry.get("state") != "deploying":
    78:1733-        report["deploy"] = {**plan, "ran": False, "why": "its record holds no deploy to run"}

### Call 8

Command:
    sed -n 1700,1745p scripts/closing.py; grep -n "def _open_deploys" -A25 scripts/closing.py; grep -n "deploys_of\|d\[\"running\"\]\|\"running\"" scripts/sdlc.py | head -20
Exit: 0
Output:
    1135-    return entry.get("state") == "deploying" and sdlc.deploy_running(c.main, name)
    1136-
    1137-
    1138-def _carries_others(main: Path, branch: str, trunk: str) -> list[str]:
    1139-    """The other changes whose folders a commit in `<trunk>..<branch>` adds or changes: a branch
    1140-    stacked on another change's commit by a landing train that didn't finish."""
    1141-    names = sdlc._git(main, "log", "--format=", "--name-only", f"{trunk}..{branch}") or ""
    1142-    prefix = sdlc.work_rel(main) + "/"
    1143-    found = set()
    1144-    for line in names.splitlines():
    1145-        if not line.startswith(prefix):
    1146-            continue
    4896:def deploys_of(home: Path) -> list[dict]:
    4914:                 "since": entry.get("at"), "running": running, "train": train}  # fmt: skip
    7839:        if (unbuilt := rec.get("unbuilt")) and patch.get("state") != "running":
    7964:        if (entry.get("patch") or {}).get("state") == "running":
    14037:    running = [d for d in a.get("deploys") or [] if d.get("running")]
    14257:    deploys = [d for d in a.get("deploys") or [] if not d.get("running")]
    14342:                          "deploys": deploys_of(home)}))  # fmt: skip
    14345:    a["deploys"] = deploys_of(home)

### Call 9

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_deploy.py")
    s = p.read_text()
    start = s.index("def test_a_deploy_record_from_before_reads_as_deploying_or_stopped(")
    end = s.index('@pytest.mark.parametrize("kind", ["running", "crashed", "stopped"])')
    s = s[:start] + s[end:]
    p.write_text(s)
    EOF
    grep -n "older_deploy" tests/test_deploy.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_deploy.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''@pytest.mark.parametrize("entry", [None, {"state": "stopped", "exit": 4, "line": "x", "at": "t"}])
    def test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing(
        tmp_path, capsys, monkeypatch, entry
    ) -> None:
        """452 R14 (nit 2026-12-18-23): a close that stopped before its deploy left it `deploying`;
        with that entry since removed or stopped, the rerun reports `ran: false` with why, and runs
        nothing."""''',
    '''@pytest.mark.parametrize(
        "entry",
        [
            None,
            {"state": "stopped", "exit": 4, "line": "x", "at": "t"},
            # 503 R5: an earlier plugin's unfinished entry, in a state close never writes.
            {"state": "pending", "command": "make deploy 1", "at": "t"},
        ],
    )
    def test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing(
        tmp_path, capsys, monkeypatch, entry
    ) -> None:
        """452 R14 (nit 2026-12-18-23): a close that stopped before its deploy left it `deploying`;
        with that entry since removed or stopped, or in a state close never writes (503 R5), the
        rerun reports `ran: false` with why, runs nothing, and leaves the entry as written."""''')
    rep('''    assert "deploy" not in out["done"] and _log(tmp_path) == []


    def test_a_dropped_change''', '''    assert "deploy" not in out["done"] and _log(tmp_path) == []
        assert _record(root).get(branch) == entry


    def test_a_dropped_change''')
    rep('''@pytest.mark.parametrize("kind", ["running", "crashed", "stopped"])
    def test_close_refuses_while_another_deploy_is_open(tmp_path, capsys, monkeypatch, kind) -> None:
        """488 R11: another change's open deploy, in either state, running included, refuses the
        close, in `--check` and in the close, with `deploy_line()`'s line and `; no other change
        closes until then`, before anything is written."""
        root = _repo(tmp_path, _script(tmp_path, ""))
        entry = STOPPED if kind == "stopped" else DEPLOYING''',
    '''@pytest.mark.parametrize("kind", ["running", "crashed", "stopped", "old"])
    def test_close_refuses_while_another_deploy_is_open(tmp_path, capsys, monkeypatch, kind) -> None:
        """488 R11: another change's open deploy, in either state, running included, refuses the
        close, in `--check` and in the close, with `deploy_line()`'s line and `; no other change
        closes until then`, before anything is written; so does an earlier plugin's `owed` entry, read
        as written (503 R6)."""
        root = _repo(tmp_path, _script(tmp_path, ""))
        entry = {"stopped": STOPPED, "old": OWED}.get(kind, DEPLOYING)''')
    rep('''def test_deployed_removes_the_entry_and_refuses_none(tmp_path, capsys, monkeypatch) -> None:
        """448 R10, 488 R12: `deployed <NNN>` removes that change's entry, in either state, matched
        as a person types it; with none it refuses and writes nothing. It writes, so it is in neither
        read-only list."""
        root = _repo(tmp_path, "")
        _owe(root, "009-other", STOPPED)
        _owe(root, "010-more", DEPLOYING)
        _owe(root, "011-last", STOPPED)
        monkeypatch.chdir(root)
        capsys.readouterr()
        assert sdlc.cmd_deployed(root, "9") == 0
        assert json.loads(capsys.readouterr().out)["removed"] == "009-other"
        assert sdlc.cmd_deployed(root, "010") == 0
        assert json.loads(capsys.readouterr().out)["removed"] == "010-more"
    ''', '''def test_deployed_removes_the_entry_and_refuses_none(tmp_path, capsys, monkeypatch) -> None:
        """448 R10, 488 R12: `deployed <NNN>` removes that change's entry, in either state, or in one
        only an earlier plugin wrote (503 R7), matched as a person types it; with none it refuses and
        writes nothing. It writes, so it is in neither read-only list."""
        root = _repo(tmp_path, "")
        _owe(root, "009-other", STOPPED)
        _owe(root, "010-more", DEPLOYING)
        _owe(root, "011-last", STOPPED)
        _owe(root, "012-old", PENDING)
        monkeypatch.chdir(root)
        capsys.readouterr()
        assert sdlc.cmd_deployed(root, "9") == 0
        assert json.loads(capsys.readouterr().out)["removed"] == "009-other"
        assert sdlc.cmd_deployed(root, "010") == 0
        assert json.loads(capsys.readouterr().out)["removed"] == "010-more"
        assert sdlc.cmd_deployed(root, "12") == 0
        out = json.loads(capsys.readouterr().out)
        assert (out["removed"], out["was"]) == ("012-old", PENDING), out
    ''')
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_deploy.py::test_an_entry_in_a_state_no_reader_knows_is_shown_as_written tests/test_deploy.py::test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing tests/test_deploy.py::test_close_refuses_while_another_deploy_is_open tests/test_deploy.py::test_deployed_removes_the_entry_and_refuses_none tests/test_status.py::test_an_entry_in_a_state_status_never_writes_is_needs_you tests/test_board.py::test_the_state_and_page_carry_each_open_deploy 2>&1 | grep -E "^(FAILED|ERROR|E  )|passed|failed" | head -40
Exit: 0
Output:
    E                 + 009-other's deploy stopped (exit 77): ./b; once you've done what it says, sdlc.py deployed 009; no other change closes until then
    E                 ?                                     +++++
    E       AssertionError: {'removed': '012-old', 'was': {'state': 'deploying', 'command': 'make deploy 9', 'steps': ['make deploy 9'], 'deploy_command': 'make deploy 9', ...}}
    E       assert ('012-old', {...ploy 9', ...}) == ('012-old', {...ploy 9', ...})
    E
    E         At index 1 diff: {'state': 'deploying', 'command': 'make deploy 9', 'steps': ['make deploy 9'], 'deploy_command': 'make deploy 9', 'at': '2026-12-20T04:41:00+00:00', 'started': '2026-12-20T04:41:00+00:00'} != {'state': 'pending',
    E         Use -v to get more diff
    E       AssertionError: {'change': '293-open-five', 'state': 'deploying', 'command': 'make deploy 293', 'since': '2026-12-20T04:41:00+00:00', ...}
    E       assert ('deploying',...lc:close 293') == ('pending', F...deployed 293')
    E
    E         At index 0 diff: 'deploying' != 'pending'
    E         Use -v to get more diff
    E       AssertionError: assert ('291-open-ol...y 291', False) == ('291-open-ol...y 291', False)
    E
    E         At index 1 diff: 'deploying' != 'pending'
    E         Use -v to get more diff
    FAILED tests/test_deploy.py::test_an_entry_in_a_state_no_reader_knows_is_shown_as_written
    FAILED tests/test_deploy.py::test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing[entry2]
    FAILED tests/test_deploy.py::test_close_refuses_while_another_deploy_is_open[old]
    FAILED tests/test_deploy.py::test_deployed_removes_the_entry_and_refuses_none

### Call 12

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''# entry an older plugin wrote is read through `older_deploy()`.
    ''', '''# entry in any other state, which only an earlier plugin wrote, is read as written (503).
    ''')
    rep('''    """Every open deploy, by change folder name, each read through `older_deploy()`; {} when
        there is none or it won't read. Writes nothing, so `status` and the board read it freely."""''',
    '''    """Every open deploy, by change folder name, each entry as it is written; {} when there is
        none or it won't read. Writes nothing, so `status` and the board read it freely."""''')
    rep('''    return {
            k: older_deploy(v) for k, v in data.items() if isinstance(v, dict) and isinstance(k, str)
        }
    ''', '''    return {k: v for k, v in data.items() if isinstance(v, dict) and isinstance(k, str)}
    ''')
    a = s.index("def older_deploy(entry: dict) -> dict:")
    b = s.index("def _write_deploy_record(")
    s = s[:a] + s[b:]
    p.write_text(s)
    p = Path(".sdlc/deprecations.toml")
    t = p.read_text()
    i = t.index("\n[[shim]]\nname = \"older-deploy-record\"")
    p.write_text(t[:i + 1].rstrip("\n") + "\n")
    EOF
    sed -n 4760,4800p scripts/sdlc.py; cat .sdlc/deprecations.toml
Exit: 0
Output:
        return {k: v for k, v in data.items() if isinstance(v, dict) and isinstance(k, str)}


    def _write_deploy_record(home: Path, change: str, entry: dict | None) -> str | None:
        """Set `change`'s entry, or remove it with `entry` None; why not, or None. The caller holds
        `_main_lock()`, so no two writes interleave. The file goes once it holds nothing."""
        where = git_common_dir(home)
        if where is None:
            return "no git common dir to keep it in"
    # The plugin's shims: code kept working for something older, and the version that removes each.
    # `release.deprecations` names this file; `/sdlc:release` refuses to cut a version that would still
    # carry one, and `/sdlc:status` lists those due. A path kept for good is not a shim and has no
    # entry here: the no-manifest drift, and whatever reads what history holds, which never migrates.
    # A RETIRED_KEYS entry is a shim, its drift note removed with the rest.
    #
    # [[shim]]
    # name = "old-flag"                       # unique
    # remove_in = "2.0.0"                     # quoted X.Y.Z: the release that no longer carries it
    # where = "scripts/sdlc.py load_config"   # where the shim is
    # test = "tests/test_sdlc.py::test_old_flag_still_reads"   # optional: the test that goes with it

### Call 13

Command:
    uv run --group dev pytest -q tests/test_deploy.py tests/test_status.py::test_an_entry_in_a_state_status_never_writes_is_needs_you tests/test_status.py::test_a_running_deploy_is_landing_not_needs_you tests/test_board.py::test_the_state_and_page_carry_each_open_deploy tests/test_deprecations.py
Exit: 0
Output:
    ........................................................................ [ 88%]
    .........                                                                [100%]
    81 passed in 53.78s

### Call 14

Command:
    ! grep -rn "older_deploy" scripts tests docs AGENTS.md && ! grep -n "test_a_deploy_record_from_before_reads_as_deploying_or_stopped" tests/test_deploy.py && ! grep -nE '^\[\[shim\]\]|older-deploy-record' .sdlc/deprecations.toml && test -f .sdlc/deprecations.toml
Exit: 0
Output:
    (Bash completed with no output)

### Call 15

Command:
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "An entry in any other state, which only an earlier plugin wrote, is read as it was written" && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "An entry an earlier plugin wrote reads as one of the two states"
Exit: 0
Output:
    (Bash completed with no output)

### Call 16

Command:
    git show HEAD:docs/REFERENCE.md | tr -s '[:space:]' ' ' | grep -cF "An entry an earlier plugin wrote reads as one of the two states"; git grep -c "older_deploy" HEAD -- scripts tests; git show HEAD:.sdlc/deprecations.toml | grep -c '^\[\[shim\]\]'
Exit: 0
Output:
    1
    HEAD:scripts/sdlc.py:4
    HEAD:tests/test_deploy.py:3
    1

### Call 17

Command:
    ! git grep -n -e "older_deploy" -e "older-deploy-record" -e "reads as one of the two states" -- . ':!.sdlc/work'
Exit: 0
Output:
    (Bash completed with no output)

### Call 18

Command:
    uv run --group dev ruff check scripts/sdlc.py tests/test_deploy.py tests/test_status.py tests/test_board.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_deploy.py tests/test_status.py tests/test_board.py
Exit: 1
Output:
    E501 Line too long (101 > 100)
       --> tests/test_status.py:303:101
        |
    303 | def test_an_entry_in_a_state_status_never_writes_is_needs_you(tmp_path, capsys, monkeypatch) -> None:
        |                                                                                                     ^
    304 |     """503 R4: an entry only an earlier plugin wrote (`pending`, with its `steps` and
    305 |     `deploy_command`) is in `--json`'s `deploys` as `deploys_of()` gives it, and printed by its
        |

    Found 1 error.

### Call 19

Command:
    uv run --group dev ruff check scripts/sdlc.py tests/test_deploy.py tests/test_status.py tests/test_board.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_deploy.py tests/test_status.py tests/test_board.py
Exit: 0
Output:
    All checks passed!
    4 files already formatted

### Call 20

Command:
    uv run --group dev pytest -q tests/test_deploy.py::test_an_entry_in_a_state_no_reader_knows_is_shown_as_written tests/test_deploy.py::test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing tests/test_deploy.py::test_close_refuses_while_another_deploy_is_open tests/test_deploy.py::test_deployed_removes_the_entry_and_refuses_none tests/test_status.py tests/test_board.py::test_the_state_and_page_carry_each_open_deploy tests/test_deprecations.py
Exit: 0
Output:
    ................................................                         [100%]
    48 passed in 9.99s

### Call 21

Command:
    git status --short && git diff --stat
Exit: 0
Output:
     M .sdlc/deprecations.toml
     M docs/REFERENCE.md
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_deploy.py
     M tests/test_status.py
    ?? .sdlc/work/503-remove-older-deploy-shim/
     .sdlc/deprecations.toml |   6 ---
     docs/REFERENCE.md       |   5 ++-
     scripts/sdlc.py         |  39 ++---------------
     tests/test_board.py     |  11 ++++-
     tests/test_deploy.py    | 110 +++++++++++++++++++++---------------------------
     tests/test_status.py    |  25 +++++++++++
     6 files changed, 90 insertions(+), 106 deletions(-)

