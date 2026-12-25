# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 00af70b3-7ad2-4ead-bca4-cdcb2c8c8518
Task: build

### Call 1

Command:
    ls .sdlc/work/575-remote-runs-when-it-pays/ && cat .sdlc/work/575-remote-runs-when-it-pays/*.md && git log --oneline -3 && git status --short
Exit: 0
Output:
      the R1-R10 tests pass, and the existing 567 and 572 remote tests pass unchanged, since with no
      history their fixtures weigh nothing.
    - `uv run --group dev pytest -q -k "weighed or by_the_rule or overhead or check_time or too_few_figures"`:
      the new tests alone pass.
    - `checks.md` *No new switch* and *The docs say when a remote pays*: each grep finds what it
      names. `factory.py accept` runs them.
    - The person's, since a run against the real mirror spends its runner minutes (SDLC.md, *Checks
      only a person runs*):
      - One `./check.sh --round --remote` with `gate.mirror` set ends with a
        `SDLC-REMOTE-CHECK: <seconds>` line, and the run's `remote-gate` row in
        `sdlc-factory-machine-history.jsonl` carries `remote: round_remote` and an `overhead` of about
        60-90 s.
      - After five such runs, a factory round's gate record has
        `Weighed: round_check …s here, round_remote …s overhead, so remote`, with a local figure of
        several hundred seconds.

    e142f00b Close 574-short-runs-teach-history
    16562ca5 A short run that ran teaches the machine history
    b9458e17 Close 572-landing-gate-runs-remote
    ?? .sdlc/work/575-remote-runs-when-it-pays/

### Call 2

Command:
    ls .sdlc/work/575-remote-runs-when-it-pays/runs; wc -l plugins/factory/scripts/*.py tests/remote_gate.py tests/test_factory_gate.py tests/test_machine.py tests/test_remote_gate.py; grep -n "REMOTE_PAIRS\|def _gate_step\|def _remote_check\|def cmd_check\|def _held_run\|REMOTE_FALLBACK_EXIT\s*=\|BUSY_RE\s*=\|HISTORY_MIN\b\|HISTORY_ROWS\|HISTORY_PERCENTILE\|def machine_slots\|def _slot_dir\|PROBE_RE" plugins/factory/scripts/factory.py | head -80
Exit: 0
Output:
         646 tests/remote_gate.py
        2751 tests/test_factory_gate.py
        5049 tests/test_machine.py
        1021 tests/test_remote_gate.py
       37785 total
    6402:def _slot_dir(root: Path) -> Path | None:
    6667:# nearest rank of its last `HISTORY_ROWS` runs, once `HISTORY_MIN` exist (R1). High on purpose:
    6670:HISTORY_ROWS = 20
    6671:HISTORY_MIN = 5
    6677:HISTORY_PERCENTILE = 90
    6678:# Past this size the history is rewritten keeping the last `HISTORY_ROWS` rows of each key (R4).
    6860:BUSY_RE = re.compile(r"^SDLC-BUSY-(RESOURCE|HOLDER|UNTIL):[ \t]*(.*?)[ \t\r]*$", re.M)
    6891:def _remote_check(
    6932:def cmd_check(root: Path, ident: str) -> int:
    7030:REMOTE_FALLBACK_EXIT = 75
    7033:REMOTE_PAIRS = {
    7040:def _held_run(
    7082:def _gate_step(root: Path, ident: str, land: bool, build: bool, patch: bool = False) -> int:
    7170:    pair = REMOTE_PAIRS.get("land" if land and not build and scope == "full" else scope)
    7316:    `round_remote` (`REMOTE_PAIRS`, 572), the 75 falling back to the local key's command; an

### Call 3

Command:
    sed -n 6640,6720p plugins/factory/scripts/factory.py; echo ----; sed -n 6840,7420p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # copies, pinned by `tests/test_hand_gate.py`.
    SDLC_CPUS = "SDLC_CPUS"
    # The weight an agent session holds (355 R7), in its environment alone: a `factory.py check` it
    # runs waits only for the gate's weight less this. A scheduling hint, not a boundary: an agent
    # that forged it would only jump its own check's wait. `child_env()` strips it from every host
    # command.
    MACHINE_HELD = "SDLC_MACHINE_HELD"


    # Admission by measured fit (366): what a step's `(step, level)` has used (an agent's command's by
    # its size too, `command_kind()`, 566), from the history every
    # measured block adds to (`MACHINE_HISTORY`, in the git common dir, R4): the 90th percentile by
    # nearest rank of its last `HISTORY_ROWS` runs, once `HISTORY_MIN` exist (R1). High on purpose:
    # 360's CPU figure is a lower bound. A measure, never a verdict: it is not vouched, and a fit weight
    # never exceeds the fixed one (R2), so a forged history buys no more slots than today.
    HISTORY_ROWS = 20
    HISTORY_MIN = 5
    # A held block shorter than this, in seconds, adds no history row (375): a command that never
    ...
    </persisted-output>

### Call 4

Command:
    grep -n "^def \|^    def \|done\b\|seconds\|HISTORY" plugins/factory/scripts/machine_pool.py | head -150
Exit: 0
Output:
    857:    rank = -(-factory.HISTORY_PERCENTILE * len(ranked) // 100)  # the ceiling, so nearest rank
    861:def fit_weight(cores: float, slots: int, fixed: int) -> int:
    869:def pressure_of(system: str, text: str) -> bool | None:
    900:def memory_pressure() -> bool | None:
    908:            done = subprocess.run(
    912:            return pressure_of("darwin", done.stdout) if done.returncode == 0 else None
    941:def figures_of(system: str, *texts: str) -> dict | None:
    997:def memory_figures() -> dict | None:
    1008:                done = subprocess.run(
    1012:                if done.returncode != 0:
    1014:                texts.append(done.stdout)
    1040:def processes_of(text: str) -> list[dict] | None:
    1060:def memory_split(processes: list[dict], roots: set[int]) -> dict:
    1082:def outside_pressure(reading: dict | None) -> bool:
    1099:def process_list() -> list[dict] | None:
    1108:        done = subprocess.run(
    1112:        return processes_of(done.stdout) if done.returncode == 0 else None
    1117:def _factory_roots(where: Path) -> set[int]:
    1143:def cpu_of(text: str) -> bool | None:
    1156:def cpu_reading() -> dict | None:

### Call 5

Command:
    sed -n 1,78p plugins/factory/scripts/machine_pool.py; sed -n 305,405p plugins/factory/scripts/machine_pool.py; sed -n 488,600p plugins/factory/scripts/machine_pool.py; sed -n 700,735p plugins/factory/scripts/machine_pool.py; sed -n 815,870p plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
                if cores is not None:
                    found.append(cores)
        found = found[-factory.HISTORY_ROWS :]
        if len(found) < factory.HISTORY_MIN:
            return None
        ranked = sorted(found)
        rank = -(-factory.HISTORY_PERCENTILE * len(ranked) // 100)  # the ceiling, so nearest rank
        return ranked[max(1, rank) - 1]


    def fit_weight(cores: float, slots: int, fixed: int) -> int:
        """The slots a step measured at `cores` takes from a pool of `slots` (366 R2): its cores'
        share of the pool, rounded up, never below 1 and never above `fixed`, `step_weight()`'s, so
        `slot_range()`'s room for a check inside an agent still holds."""
        share = -(-cores * slots // usable_cores())
        return max(1, min(int(share), fixed))


    def pressure_of(system: str, text: str) -> bool | None:
        """Whether `text`, a platform's raw reading, says the machine is short of memory: `system` is

### Call 6

Command:
    grep -n 'done\["ran"\]\|done=\|"ran": ' plugins/factory/scripts/*.py | head -20; grep -n "def _patch_command\|def _round_command\|def _base_command" -A25 plugins/factory/scripts/factory.py | grep -n "scope\|return" | head -30
Exit: 0
Output:
    plugins/factory/scripts/factory.py:11406:        out: dict = {"ran": m.group(1) == "ran", "skipped": None, "run": None,
    plugins/factory/scripts/factory.py:11753:            root, machine, folder.name, "accept", "land", step="accept", record=folder, done=done
    plugins/factory/scripts/factory.py:11759:            done["ran"] = not why and accept_ran(out)
    plugins/factory/scripts/landing.py:2409:        return factory.emit({**out, "ran": False, "verdict": None, "held": held, "attempt": attempt,
    plugins/factory/scripts/landing.py:2418:            done=done,
    plugins/factory/scripts/landing.py:2426:            done["ran"] = not why and factory.accept_ran(found)
    plugins/factory/scripts/landing.py:2435:    return factory.emit({**found, **out, "ran": True, "held": None})
    plugins/factory/scripts/machine_pool.py:517:    to its end sets `done["ran"]` inside the block, and a block that left without raising then
    plugins/factory/scripts/train.py:1425:            "tree": m.group(3), "ran": ran}  # fmt: skip
    8:1648-        return None
    11:1651-    return value if isinstance(value, str) and value.strip() else None
    16:1656-    return _base_command(root, base, "check")
    36:1690-        return check, "full", None, None
    46:1700-        return fast, "round", None, dict(zip(ROUND_ENV, (joined, fork), strict=True))
    47:1701-    return check, "full", f"ran [commands] check: {why}", None
    57:1711-        return check, "full", None, None
    68:1722-        return fast, "round", None, dict(zip(ROUND_ENV, (joined, fork), strict=True))
    69:1723-    return check, "full", f"ran [commands] check: {why}", None

### Call 7

Command:
    grep -n "^def \|^@pytest\|^[A-Z_]* = " tests/test_factory_gate.py | head -200
Exit: 0
Output:
    2570:@pytest.mark.real_memory
    2571:@pytest.mark.portable
    2572:def test_the_variable_turns_the_reading_off(monkeypatch) -> None:
    2593:VM_STAT = """\
    2611:SYSCTL = "34359738368\ntotal = 2048.00M  used = 204.80M  free = 1843.20M  (encrypted)\n2\n"
    2612:MEMINFO = """\
    2620:SWAPPED = round(204.80 * 2**20)
    2621:MACOS = {
    2627:FIGURE_SAMPLES = [
    2654:@pytest.mark.portable
    2655:@pytest.mark.parametrize(("system", "texts", "figures"), FIGURE_SAMPLES)
    2656:def test_memory_figures_parse_each_platforms_text(system, texts, figures) -> None:
    2668:@pytest.mark.real_memory
    2669:@pytest.mark.portable
    2670:def test_memory_figures_never_fail_a_reading(monkeypatch) -> None:
    2705:@pytest.mark.real_memory
    2706:@pytest.mark.portable
    2707:def test_this_machine_gives_memory_figures() -> None:
    2718:PRESSED = """\
    2730:def test_a_child_gate_never_reads_memory_in_the_suite(tmp_path) -> None:

### Call 8

Command:
    sed -n 1,57p tests/test_factory_gate.py; sed -n 100,135p tests/test_factory_gate.py; sed -n 415,1004p tests/test_factory_gate.py
Exit: 0
Output:
    # ---------------------------------------------------------------- the round check (321)


    def _round_config(root: Path, check: str, fast: str | None, build: str | None = None) -> None:
        """The base branch's `check`, and its `round_check` and `build` when given."""
        extra = "" if fast is None else f"round_check = {json.dumps(fast)}\n"
        extra += "" if build is None else f"build = {json.dumps(build)}\n"
        _gate_config(root, check, extra=extra)


    def _attempt_lines(folder: Path, name: str = "round-1.gate.md") -> list[str]:
        return (folder / "build" / name).read_text(encoding="utf-8").splitlines()


    def test_a_round_gate_runs_the_base_branchs_round_check(tmp_path, capsys) -> None:
        """321 R2: with `check` and `round_check` on the base branch, a round gate runs the base
    ...
    </persisted-output>

### Call 9

Command:
    cat tests/remote_gate.py
Exit: 0
Output:
      alone, one `Failed: <id>` line each; with none named it exits 75, pushing nothing, and its 75
      falls back to `bisect_check`, `./check.sh --failed`.

    Its exit, which `check.sh` hands on:

    - 0, the remote gate passed: `check.sh` runs the two `claude plugin validate` steps alone;
    - 1, the remote gate was red: `check.sh` exits non-zero and runs nothing else;
    - 75 (`EX_TEMPFAIL`), the remote couldn't run: `check.sh` exits 75 and runs nothing else, handing
      the gate back to its caller, the line it prints naming the gate to run here: the factory then
      runs the local command on a gate's share, and a person runs that by hand;
    - 2, usage.

    The factory's gate record names the remote that decided an attempt on its `Remote: <key>` line
    (`round_remote`, `land_remote` or `bisect_remote`), and none where the local command did.

    `run` builds a throwaway commit of the worktree as it stands (a temp index outside the tree, `git
    add -A`, `write-tree`, `commit-tree`: no branch, index or `HEAD` moves), pushes it to the mirror
    the clone's `git config gate.mirror` names, only once GitHub says that repo is private, since the
    ...
    </persisted-output>

### Call 10

Command:
    grep -n "PASSED_RUN\|RED_RUN\|startedAt\|completedAt\|^def \|^[A-Z_]* = " tests/test_remote_gate.py | head -80
Exit: 0
Output:
    719:def test_output_never_names_the_mirror(world, capsys, fake_time) -> None:
    730:                "view": [{"out": RED_RUN, "err": said}],
    756:def test_a_spent_budget_cancels_and_falls_back(world, capsys, fake_time) -> None:
    767:def test_the_budget_fits_the_gate_timeout() -> None:
    777:def test_every_gh_call_names_github_com(world, capsys, fake_time) -> None:
    781:    _plan(world, view=[{"out": RED_RUN}])
    794:def _pushed_refs(bare: Path) -> set[str]:
    799:def test_a_signal_cancels_and_removes_the_ref(world, sig) -> None:
    827:def test_stale_own_refs_are_swept_and_no_other(world, capsys, fake_time) -> None:
    853:IDS = ["tests/test_a.py::test_one", "tests/test_b.py::test_two[x y]"]
    856:def _red_record(tmp: Path, ids: list[str]) -> dict[str, str]:
    873:def _dispatched(w: SimpleNamespace) -> dict[str, str]:
    878:def test_a_full_run_dispatches_with_nothing_changed(world, capsys, fake_time) -> None:
    891:def test_a_failed_run_carries_the_ids_in_the_scratch_commit(world, capsys, fake_time) -> None:
    907:def test_a_failed_run_with_no_ids_pushes_nothing(world, capsys, fake_time, record) -> None:
    921:def test_each_mode_falls_back_naming_its_local_gate(world, capsys, mode, local) -> None:
    930:def test_main_refuses_any_other_arguments(monkeypatch, capsys) -> None:
    948:def test_a_full_run_s_shards_hold_the_whole_suite() -> None:
    962:def test_a_failed_run_s_shards_run_the_named_ids_alone(tmp_path, monkeypatch) -> None:
    994:def test_the_gate_workflow_is_read_only_and_dispatch_only() -> None:

### Call 11

Command:
    sed -n 110,300p tests/test_remote_gate.py; sed -n 590,645p tests/test_remote_gate.py; sed -n 915,930p tests/test_remote_gate.py
Exit: 0
Output:
    # R12


    def _log_line(job: str, step: str, text: str) -> str:


    @pytest.mark.parametrize(
        ("mode", "local"),
        [("round", "./check.sh --round"), ("full", "./check.sh"), ("failed", "./check.sh --failed")],
    )
    def test_each_mode_falls_back_naming_its_local_gate(world, capsys, mode, local) -> None:
        """572 R11: each mode's fallback line names the gate to run here."""
        _git(world.repo, "config", "--unset", KEY)
        code = remote_gate.run(world.repo, world.env | _red_record(world.tmp, IDS), mode)
        out = capsys.readouterr().out
        assert code == 75 and out.rstrip().endswith(f"The gate to run here: {local}."), out


    @pytest.mark.portable
    def test_main_refuses_any_other_arguments(monkeypatch, capsys) -> None:

### Call 12

Command:
    sed -n 645,690p tests/test_remote_gate.py; grep -n "endswith\|splitlines()\[-1\]\|\[-1\]" tests/test_remote_gate.py; grep -n "remote" check.sh | head -30
Exit: 0
Output:
    23:# is this one's, run nothing after it: 75 (the remote couldn't run) hands the gate back, which
    25:# factory's gate record names the remote that decided an attempt on its `Remote:` line.
    26:# `--round --remote` is this repo's `[commands] round_remote` (567), `tests/remote_gate.py run`,
    27:# `pytest --round` there, handed back to `round_check`, `./check.sh --round`. `--remote` alone is
    28:# its `land_remote` (572), `run --full`, the whole of pytest across the runners' shards, handed
    29:# back to `check`, `./check.sh`. `--failed --remote` is its `bisect_remote` (572): it asks
    32:# `--remote` runs; 75 is handed back to `bisect_check`, `./check.sh --failed`. With the round
    33:# gates and the landing's remote, nothing runs the whole suite on macOS before a change lands
    34:# unless a remote can't run. Any other argument is refused before a step runs.
    38:remote=false
    44:  1:--remote:) remote=true ;;
    45:  2:--round:--remote) round=(--round); remote=true ;;
    46:  2:--failed:--remote) failed=true; remote=true ;;
    47:  *) echo "usage: ./check.sh [--round [--remote] | --remote | --rest | --failed [--remote]]" >&2
    72:  if [ "$remote" = true ]; then
    73:    exec uv run --quiet --group dev python tests/remote_gate.py run --failed
    80:if [ "$remote" = true ]; then
    85:  uv run --quiet --group dev python tests/remote_gate.py run ${mode[@]+"${mode[@]}"} || status=$?
    88:    # The remote couldn't run: handed back, so the local gate never runs inside the one slot the
    89:    # remote held (567). The factory then runs the local command: `round_check`, `check` or

### Call 13

Command:
    grep -n "def read_gate_attempts" -A45 plugins/factory/scripts/run_records.py | head -70; grep -rn "_use_end(\|_append_history(" tests/*.py | head; grep -n "MACHINE_HISTORY\|HISTORY_" scripts/sdlc.py | head
Exit: 0
Output:
    ugrep: warning: plugins/factory/scripts/run_records.py: No such file or directory
    tests/test_machine.py:3555:    """Run `_use_end()` on a block of `step` that held for `wall` seconds and used `cpu`, its
    tests/test_machine.py:3560:    factory.machine_pool._use_end(record, ((10.0, 1), 1000.0 - wall, factory._utc_now()), fields,
    tests/test_machine.py:3697:    factory.machine_pool._append_history(where, _hist("agent", "normal", [9.0])[0])
    tests/test_machine.py:5010:    factory.machine_pool._use_end(None, start, fields, _common(root), "small")
    tests/test_machine.py:5011:    factory.machine_pool._use_end(None, start, fields, _common(root))
    tests/test_machine.py:5025:    factory.machine_pool._append_history(where, _sized("normal", "small", [1.0])[0])
    1455:HISTORY_WORK = "work"
    1457:CHANGE_FOLDERS = (f"{WORK}/", f"{HISTORY_WORK}/")
    1471:    """The checkout a change folder `<checkout>/<WORK or HISTORY_WORK>/NNN-slug` sits in, read from
    3016:    paths = [f"{w}/{name}" for w in (WORK, HISTORY_WORK) for name in (INBOX, OLD_INBOX)]

### Call 14

Command:
    grep -n "def read_gate_attempts" -A45 scripts/run_records.py | head -60; sed -n 3540,3580p tests/test_machine.py; sed -n 4990,5049p tests/test_machine.py
Exit: 0
Output:
    @pytest.mark.parametrize(("command", "runs"), [("true", True), ("./check.sh", False)])
    def test_a_small_command_starts_beside_a_running_suite(tmp_path, monkeypatch, command, runs):
        """566: with a suite running that declares 10.1 of 18 cores, a small command measured at its
        own kind's 0.9 starts at once, where a full suite, measured on the old shared rows at 10.1,
        waits on the cores reserved and is refused past `COMMAND_WAIT`, never run."""
        root = _pool(tmp_path, monkeypatch, 18)
        # Run from an empty folder, so a suite admitted by mistake finds no `check.sh` to run.
        (tmp_path / "empty").mkdir()
        monkeypatch.chdir(tmp_path / "empty")
        monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
        monkeypatch.setattr(factory, "COMMAND_WAIT", 0.4)
        monkeypatch.setattr(factory, "CPU_POLL", 0.05)
        _readings(monkeypatch, 1.0)
        path = _common(root) / factory.MACHINE_HISTORY
        rows = _sized("normal", None, [10.1] * 6) + _sized("normal", "small", [0.9] * 6)
        path.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
        with _declared(root, {"1-suite": _held_by("001-a", 10.1, "agent")}):
            got = _command_run(root, command)
        assert (got == 0) is runs, got
        assert (got == factory.COMMAND_BUSY_EXIT) is not runs, got

### Call 15

Command:
    git grep -n "round_remote\|land_remote\|bisect_remote" -- docs README.md plugins/factory/README.md .sdlc/SDLC.md .sdlc/config.toml AGENTS.md | cut -c1-220
Exit: 0
Output:
    docs/REFERENCE.md:2723:`land_remote`'s, the full attempts a `land_remote` decided (their `Remote: land_remote` line,
    docs/REFERENCE.md:2726:`bisect_remote` counts in none); `saved_s`, an `estimate`: `reused` times
    docs/REFERENCE.md:3018:that covered the change: `full` (`check` ran on its own stacked commit, or `commands.land_remote`
    docs/REFERENCE.md:3019:passed in its place, its attempt `Remote: land_remote`: `gate=` says what ran, never where),
    docs/REFERENCE.md:3199:build round, `round_check` when set, `round_remote` first when set too) from the base branch's
    docs/REFERENCE.md:3201:before its review, and `check` on every change a landing gates (`land_remote` first when set),
    docs/REFERENCE.md:3307:`[commands] round_remote`, a landing's `land_remote` and a bisect's `bisect_remote` a
    plugins/factory/README.md:365:  round_remote` beside `round_check`, that round check run elsewhere runs first, told the same,
    plugins/factory/README.md:370:  decided ends its lines before `Build:` with `Remote: round_remote` (`Remote: land_remote` and
    plugins/factory/README.md:371:  `Remote: bisect_remote` at a landing, below); a fallback's has none. Each round attempt
    plugins/factory/README.md:384:  `round_remote` first, so does it, one agent slot held less its session's own, the remote's
    plugins/factory/README.md:386:  `round_remote`, with its `Changed:` digest, voided too by a new `round_remote`, and on its clean
    plugins/factory/README.md:393:  on `round_remote`), the base
    plugins/factory/README.md:396:  land_remote` on the base branch, a landing gate that would run `check` in full (no reuse, no
    plugins/factory/README.md:399:  gate's share; a `land_remote` pass covers the train as a `check` pass does, and lands
    plugins/factory/README.md:404:  `Bisects:` line naming that red from the change folders; with `[commands] bisect_remote` beside
    plugins/factory/README.md:406:  `land_remote`'s does to `check`. A bisect's red next to a green ejects
    plugins/factory/README.md:409:  `land_remote`). The loop
    plugins/factory/README.md:630:  `shots` row, a remote gate (`round_remote`, `land_remote`, `bisect_remote`) a `remote-gate`
    plugins/factory/README.md:681:  command's; where a round gate would run `[commands] round_remote` first, so does it, holding

### Call 16

Command:
    grep -n "MACHINE_NAMES\|MACHINE_STAYS\|MACHINE_DOC_NAMES\|def test_machine_pool" -A6 tests/test_modules.py | head -80
Exit: 0
Output:
    1221-    assigned = [
    1222-        ast.unparse(node)
    1223-        for node in _tree(MACHINE_PY).body
    1224-        if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
    --
    1250:MACHINE_DOC_NAMES = {
    1251-    "machine_slots", "step_weight", "measured_cores", "queue_order", "take_plan",
    1252-    "outside_pressure", "_note_cause", "_take_hold",
    1253-}  # fmt: skip
    1254-
    1255-
    1256-def test_the_docs_point_to_the_machine_pool_module() -> None:
    --
    1259:    functions = set(_functions(_tree(MACHINE_PY))) - MACHINE_DOC_NAMES
    1260-    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    1261-        text = path.read_text(encoding="utf-8")
    1262-        assert "machine_pool.py" in text, f"{path.name} doesn't name machine_pool.py"
    1263-        named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", text))
    1264-        assert not named, f"{path.name} names {named}: leave them to machine_pool.py's docstring"
    1265-

### Call 17

Command:
    grep -n "^def _repo\|^def _common\|^def _history\|^def _hist\b\|^def _hist(\|^def _sized\|^def _use_rows" -A12 tests/test_machine.py | head -90; sed -n 1,60p tests/test_machine.py | grep -n "import\|from"
Exit: 0
Output:
    3:from it, through the gate queue, and is told its share of the machine in `SDLC_CPUS`."""
    5:from __future__ import annotations
    7:import importlib.util
    8:import inspect
    9:import json
    10:import os
    11:import re
    12:import shlex
    13:import shutil
    14:import subprocess
    15:import sys
    16:import threading
    17:from contextlib import ExitStack, contextmanager, suppress
    18:from datetime import datetime, timedelta
    19:from pathlib import Path
    21:import pytest
    22:from factory_helpers import (
    38:    spec = importlib.util.spec_from_file_location(name, path)
    39:    mod = importlib.util.module_from_spec(spec)
    57:def test_machine_slots_are_read_from_the_base_branch(tmp_path, monkeypatch) -> None:

### Call 18

Command:
    sed -n 20,36p tests/test_machine.py; grep -n "^def _gate\b\|^def _gate(\|^def _change(\|^def _gate_config\|^def _build_report\|^def _on_main\|^def _run(" -A8 tests/factory_helpers.py | head -70
Exit: 0
Output:
    --
    296:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    297-    """Commit `[commands] check` on `main`, the base branch, and go back to the change's branch,
    298-    whose own checkout then has no config of its own."""
    299-    _git(root, "checkout", "-q", "main")
    300-    (root / ".sdlc").mkdir(exist_ok=True)
    301-    text = f"[commands]\ncheck = {json.dumps(command)}\n{extra}"
    302-    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    303-    _git(root, "add", ".sdlc/config.toml")
    304-    _git(root, "commit", "-q", "-m", "gate")
    --
    308:def _gate(root, capsys) -> tuple[int, dict]:
    309-    return _run(capsys, factory.cmd_gate, root, "008")
    310-
    311-
    312-def _fixed(root: Path, n: int = 1) -> None:
    313-    """What a fix does to the round's report: added to, so `build_hash()`, over the report and the
    314-    snapshot together, reads the build as a new one."""
    315-    report = root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md"
    316-    report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")

### Call 19

Command:
    tail -30 tests/test_machine.py; grep -n "capfd" tests/test_machine.py | head -3
Exit: 0
Output:
        own kind's 0.9 starts at once, where a full suite, measured on the old shared rows at 10.1,
        waits on the cores reserved and is refused past `COMMAND_WAIT`, never run."""
        root = _pool(tmp_path, monkeypatch, 18)
        # Run from an empty folder, so a suite admitted by mistake finds no `check.sh` to run.
        (tmp_path / "empty").mkdir()
        monkeypatch.chdir(tmp_path / "empty")
        monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
        monkeypatch.setattr(factory, "COMMAND_WAIT", 0.4)
        monkeypatch.setattr(factory, "CPU_POLL", 0.05)
        _readings(monkeypatch, 1.0)
        path = _common(root) / factory.MACHINE_HISTORY
        rows = _sized("normal", None, [10.1] * 6) + _sized("normal", "small", [0.9] * 6)
        path.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
        with _declared(root, {"1-suite": _held_by("001-a", 10.1, "agent")}):
            got = _command_run(root, command)
        assert (got == 0) is runs, got
        assert (got == factory.COMMAND_BUSY_EXIT) is not runs, got
    836:def test_a_check_inside_an_agent_counts_the_agents_hold(tmp_path, capfd, monkeypatch) -> None:
    851:        assert "no 3 gate slots came free" in capfd.readouterr().err
    854:        assert "checked" in capfd.readouterr().out

### Call 20

Command:
    cat >> tests/test_machine.py <<'EOF'


    # ---------------------------------------------------------------- a remote runs when it pays (575)


    def _gate_rows(root: Path, step: str) -> list[dict]:
        return [r for r in _history(root) if r["step"] == step]


    @pytest.mark.parametrize("where", ["round", "land", "check"])
    def test_a_gate_row_records_its_seconds_and_scope(tmp_path, capfd, monkeypatch, where) -> None:
        """575 R5: the history row of a held gate or check block that ran its command carries the
        command's own `seconds`, the attempt's `Seconds:` (the ledger row's, for `check`), and its
        `scope`: `round` for a round check, `full` for a landing's `check` and for `check`."""
        monkeypatch.setattr(factory, "HISTORY_MIN_WALL", 0)
        root = _change(tmp_path)
        _gate_config(root, "sleep 0.2; echo full", extra='round_check = "sleep 0.2; echo round"\n')
        folder = root / ".sdlc" / "work" / NAME
        _build_report(root, 1)
        if where == "check":
            assert factory.cmd_check(root, "008") == 0, capfd.readouterr()
            ledger = factory._slot_dir(root) / factory.run_records.RECORDS_LEDGER
            said = [json.loads(x) for x in ledger.read_text(encoding="utf-8").splitlines()]
            seconds = [r for r in said if r.get("check")][-1]["seconds"]
            step, level, scope = "check", "normal", "full"
        else:
            if where == "land":
                (folder / "reviews" / "land-1").mkdir(parents=True)
            code, out = _run(capfd, factory.cmd_gate, root, "008", where == "land")
            assert code == 0, out
            seconds = out["seconds"]
            step, level, scope = "gate", "land" if where == "land" else "normal", out["scope"]
            assert scope == ("full" if where == "land" else "round"), out
        [row] = _gate_rows(root, step)
        assert (row["level"], row["scope"], row["seconds"]) == (level, scope, seconds), row
        assert seconds >= 0.2, seconds
        assert "remote" not in row and "overhead" not in row, row


    @pytest.mark.portable
    def test_fit_admission_ignores_the_new_fields() -> None:
        """575 R5: `measured_cores()` gives the same measure from the same rows with the new fields as
        without them, whatever their scope."""
        pool = factory.machine_pool
        bare = _hist("gate", "normal", [float(n) for n in range(1, 13)])
        scoped = [{**r, "seconds": 9.0 * i, "scope": ("round", "full")[i % 2]}
                  for i, r in enumerate(bare)]  # fmt: skip
        for step, level in (("gate", "normal"), ("gate", "land")):
            assert pool.measured_cores(scoped, step, level) == pool.measured_cores(bare, step, level)
        assert pool.measured_cores(scoped, "gate", "normal") == 11.0


    def test_the_history_trims_by_scope(tmp_path, monkeypatch) -> None:
        """575 R5: past `HISTORY_BYTES` the trim keeps the last `HISTORY_ROWS` of each scope apart,
        so a run of round gates never trims a full gate's rows away."""
        root = _repo(tmp_path)
        where = _common(root)
        full = [{**r, "scope": "full", "seconds": 600.0} for r in _hist("gate", "normal", [4.0] * 5)]
        rounds = [{**r, "scope": "round", "seconds": 60.0} for r in _hist("gate", "normal", [4.0] * 30)]
        (where / factory.MACHINE_HISTORY).write_text("".join(json.dumps(r) + "\n" for r in full + rounds))
        monkeypatch.setattr(factory, "HISTORY_BYTES", 100)
        factory.machine_pool._append_history(where, rounds[0])
        scopes = [r.get("scope") for r in _history(root)]
        assert (scopes.count("full"), scopes.count("round")) == (5, 20), scopes


    def _timed(step: str, level: str, scope: str | None, seconds: list[float], **more) -> list[dict]:
        """History rows of `step` at `level`, of `scope` (none when None), each its `seconds`."""
        rows = _hist(step, level, [1.0] * len(seconds))
        return [{**r, **({"scope": scope} if scope else {}), "seconds": s, **more}
                for r, s in zip(rows, seconds, strict=True)]  # fmt: skip


    @pytest.mark.portable
    def test_the_local_figure_reads_its_own_scope_alone() -> None:
        """575 R4: the local figure reads only rows of its own step, level and scope: a `round` row
        never counts for a `full` step, nor a `check`'s for a `gate`'s, nor a row with no scope or no
        readable `seconds`."""
        rows = _timed("gate", "normal", "round", [30.0] * 9)
        rows += _timed("gate", "normal", "full", [600.0] * 5)
        rows += _timed("check", "normal", "full", [900.0] * 9)
        rows += _timed("gate", "land", "full", [700.0] * 9)
        rows += _timed("gate", "normal", None, [5.0] * 9)
        rows += [{**r, "seconds": bad} for r, bad in zip(
            _timed("gate", "normal", "full", [0.0] * 4), ["x", -1.0, float("inf"), True], strict=True
        )]  # fmt: skip
        seconds = factory.measured_seconds
        assert seconds(rows, "gate", "normal", "round") == 30.0
        assert seconds(rows, "gate", "normal", "full") == 600.0
        assert seconds(rows, "check", "normal", "full") == 900.0
        assert seconds(rows, "gate", "land", "full") == 700.0
        assert seconds(rows, "gate", "land", "bisect") is None
        assert seconds(rows[5:9] + rows[14:18], "gate", "normal", "full") is None, "4 rows of full"


    @pytest.mark.portable
    def test_the_local_figure_is_the_90th_percentile() -> None:
        """575 R4: of the last `HISTORY_ROWS` usable rows, the `HISTORY_PERCENTILE`th by nearest rank,
        once `HISTORY_MIN` exist."""
        old = _timed("gate", "normal", "round", [1000.0] * 5)  # older than the last 20: dropped
        rows = old + _timed("gate", "normal", "round", [float(n) for n in range(1, 21)])
        assert factory.measured_seconds(rows, "gate", "normal", "round") == 18.0
        five = _timed("gate", "normal", "round", [10.0, 50.0, 20.0, 40.0, 30.0])
        assert factory.measured_seconds(five, "gate", "normal", "round") == 50.0
        assert factory.measured_seconds(five[:4], "gate", "normal", "round") is None
    EOF
    grep -n "RECORDS_LEDGER\|def _ledger" tests/test_factory_gate.py | head -3; sed -n '/^def _ledger/,/^def _attempts/p' tests/test_factory_gate.py
Exit: 0
Output:
    1996:def _ledger(root: Path) -> Path:
    1997:    return Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    def _ledger(root: Path) -> Path:
        return Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER


    def _check_rows(root: Path) -> list[dict]:
        path = _ledger(root)
        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        return [row for row in map(json.loads, lines) if "check" in row]


    def _attempts(root: Path, name: str = "round-1.gate.md") -> list[dict]:

### Call 21

Command:
    echo $SDLC_CPUS; uv run --group dev pytest -q -n 2 tests/test_machine.py -k "seconds_and_scope or ignores_the_new_fields or trims_by_scope or local_figure" 2>&1 | tail -15
Exit: 0
Output:
    1
    E       AssertionError: ['round', 'round', 'round', 'round', 'round', 'round', ...]
    E       assert (0, 20) == (5, 20)
    E
    E         At index 0 diff: 0 != 5
    E         Use -v to get more diff

    tests/test_machine.py:5113: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_gate_row_records_its_seconds_and_scope[round]
    FAILED tests/test_machine.py::test_a_gate_row_records_its_seconds_and_scope[check]
    FAILED tests/test_machine.py::test_the_local_figure_reads_its_own_scope_alone
    FAILED tests/test_machine.py::test_the_local_figure_is_the_90th_percentile - ...
    FAILED tests/test_machine.py::test_a_gate_row_records_its_seconds_and_scope[land]
    FAILED tests/test_machine.py::test_the_history_trims_by_scope - AssertionErro...
    6 failed, 1 passed in 3.28s

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/machine_pool.py")
    t = p.read_text()
    old = "_use_end(record, measured, used, where, size, ended and _ran(done))"
    assert t.count(old) == 2
    t = t.replace(old, "_use_end(record, measured, used, where, size, ended and _ran(done), done)")
    p.write_text(t)
    EOF
    grep -n "_use_end(record" plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
    570:            _use_end(record, measured, used, where, size, ended and _ran(done), done)
    722:            _use_end(record, measured, used, where, size, ended and _ran(done), done)

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    def rep(old, new, n=1):
        global t
        assert t.count(old) == n, (old, t.count(old))
        t = t.replace(old, new)

    rep('''def _held_run(
        held: dict, base: str, command: str, cpus: int, extra: dict | None, land: bool
    ) -> dict:''', '''def _held_run(
        held: dict, base: str, command: str, cpus: int, extra: dict | None, land: bool,
        row: dict | None = None,
    ) -> dict:  # fmt: skip''')
    rep('''    moved while a second run waited is never read as an edit (567 R7). Raises `SlotWaitExpired`
        (or `MemoryWaitExpired`) as the block is entered, having run nothing."""
        root = held["root"]
        with machine_pool.machine_slots(**held) as (slot, waited):''', '''    moved while a second run waited is never read as an edit (567 R7). A command that started
        hands its block's history row `row` (its `scope`, and a remote's `remote` key) with its
        `seconds`, and a remote's `overhead` when `remote_overhead()` gives one (575 R5, R6). Raises
        `SlotWaitExpired` (or `MemoryWaitExpired`) as the block is entered, having run nothing."""
        root = held["root"]
        taught: dict = {}
        with machine_pool.machine_slots(**held, done=taught) as (slot, waited):''')
    rep('''        seconds = round(time.monotonic() - start, 1)
            after = _landing_hashes(root, base)
        changed = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
        return {''', '''        seconds = round(time.monotonic() - start, 1)
            after = _landing_hashes(root, base)
            changed = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
            if row is not None and exit_text != "didn't run":
                taught.update(row, seconds=seconds)
                if row.get("remote") and (
                    over := remote_overhead(code, changed, seconds, output)
                ) is not None:
                    taught["overhead"] = over
        return {''')
    p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    def rep(old, new, n=1):
        global t
        assert t.count(old) == n, (old, t.count(old))
        t = t.replace(old, new)
    rep('''        ran = _held_run(held, base, remote, share, extra, False)''',
        '''        ran = _held_run(held, base, remote, share, extra, False,
                            {"scope": "round", "remote": "round_remote"})  # fmt: skip''')
    rep('''                runs.append(_held_run(held, base, remote, share, extra, land))''',
        '''                taught = {"scope": scope, "remote": remote_key}
                    runs.append(_held_run(held, base, remote, share, extra, land, taught))''')
    rep('''                    runs.append(_held_run(held, base, command, cpus, extra, land))''',
        '''                    runs.append(_held_run(held, base, command, cpus, extra, land, {"scope": scope}))''')
    rep('''                held = {**pool, "kind": "gate", "step": "build" if build else "gate"}
                    runs.append(_held_run(held, base, command, cpus, extra, land))''',
        '''                held = {**pool, "kind": "gate", "step": "build" if build else "gate"}
                    runs.append(_held_run(held, base, command, cpus, extra, land, {"scope": scope}))''')
    # cmd_check
    rep('''    try:
            with machine_pool.machine_slots(
                root,
                machine,
                folder.name,
                "gate",
                "normal",
                machine_pool.held_weight(),
                step="check",
                record=folder,
            ):''', '''    taught: dict = {}
        try:
            with machine_pool.machine_slots(
                root,
                machine,
                folder.name,
                "gate",
                "normal",
                machine_pool.held_weight(),
                step="check",
                record=folder,
                done=taught,
            ):''')
    rep('''            seconds = round(time.monotonic() - start, 1)
                with suppress(OSError):
                    after = _landing_hashes(root, base)''', '''            seconds = round(time.monotonic() - start, 1)
                # 575 R5: its own time teaches `check`'s local figure.
                taught.update(seconds=seconds, scope="full")
                with suppress(OSError):
                    after = _landing_hashes(root, base)''')
    p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 25

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "seconds_and_scope or ignores_the_new_fields or trims_by_scope or local_figure" 2>&1 | tail -15
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 529 deselected in 1.34s

### Call 26

Command:
    sed -n 1,27p tests/test_remote_gate.py; sed -n 554,592p tests/test_remote_gate.py
Exit: 0
Output:
        monkeypatch.setattr(remote_gate.Gate, "gh", gh)
        code, out = _gate(world, capsys)
        assert code == 0, out
        for kind in (["run", "list"], ["run", "view"]):
            times = [at for at, args in seen if args[:2] == kind]
            assert len(times) >= 3, (kind, times)
            assert all(b - a >= remote_gate.POLL for a, b in zip(times, times[1:], strict=False)), (
                kind,
                times,
            )
        views = [args for _, args in seen if args[:2] == ["run", "view"]]
        assert all("--json" in args for args in views)
        assert not [args for _, args in seen if "watch" in args]
        assert remote_gate.POLL >= 30


    # R11


    @pytest.mark.portable

### Call 27

Command:
    cat >> tests/test_remote_gate.py <<'EOF'


    # 575: what a finished run reports of its check's own time


    def _check_lines(out: str) -> list[str]:
        return [line for line in out.splitlines() if line.startswith("SDLC-REMOTE-CHECK:")]


    @pytest.mark.parametrize("run", ["passed", "red"])
    def test_a_finished_run_reports_its_check_time(world, capsys, fake_time, run) -> None:
        """575 R7: after a verdict of 0 or 1 the helper prints `SDLC-REMOTE-CHECK: <seconds>` once,
        the longest job's span from its first gate step's `startedAt` to its last one's
        `completedAt`, to one decimal; a red run's last line is still its run number."""
        _plan(world, view=[{"out": {"passed": PASSED_RUN, "red": RED_RUN}[run]}])
        code, out = _gate(world, capsys)
        assert code == (0 if run == "passed" else 1), out
        assert _check_lines(out) == ["SDLC-REMOTE-CHECK: 230.0"], out
        assert str(RUN) in out.splitlines()[-1], out
        longer = _job(3)
        longer["steps"][-3]["completedAt"] = "2026-12-25T10:05:00.5Z"
        jobs = [_job(1), _job(2), longer, _job(4)]
        assert remote_gate.check_seconds(_run(jobs)) == 290.5


    def _without(field: str, value: object) -> dict:
        """The passing run, its second job's first gate step's `field` set to `value`."""
        jobs = [_job(n) for n in (1, 2, 3, 4)]
        first = next(s for s in jobs[1]["steps"] if s["name"] in remote_gate.GATE_STEPS)
        first[field] = value
        return _run(jobs)


    @pytest.mark.parametrize("how", ["missing", "empty", "bad time", "no gate steps", "fallback"])
    def test_no_check_time_without_step_times_or_on_a_fallback(world, capsys, fake_time, how) -> None:
        """575 R7: no line when a gate step's time is missing or won't parse, nor when a job has no
        gate step to time, nor on a 75."""
        no_gates = [_job(n) for n in (1, 2, 3, 4)]
        no_gates[0]["steps"] = [s for s in no_gates[0]["steps"]
                                if s["name"] not in remote_gate.GATE_STEPS]  # fmt: skip
        run = {
            "missing": _without("startedAt", None),
            "empty": _without("startedAt", ""),
            "bad time": _without("startedAt", "yesterday"),
            "no gate steps": _run(no_gates),
            "fallback": _run([_job(n) for n in (1, 2, 3, 4)], conclusion="cancelled"),
        }[how]
        if how != "no gate steps":
            assert remote_gate.check_seconds(run) is None or how == "fallback"
        _plan(world, view=[{"out": run}])
        code, out = _gate(world, capsys)
        assert code in (0, 1, 75), out
        assert code == 75 if how in ("fallback", "no gate steps") else code == 0, (how, code, out)
        assert _check_lines(out) == [], out
    EOF
    uv run --group dev pytest -q tests/test_remote_gate.py -k "check_time" 2>&1 | tail -12
Exit: 0
Output:
                       ^^^^^^^^^^^^^^^^^^^^^^^^^
    E           AttributeError: module 'remote_gate' has no attribute 'check_seconds'

    tests/test_remote_gate.py:1070: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_remote_gate.py::test_a_finished_run_reports_its_check_time[passed]
    FAILED tests/test_remote_gate.py::test_a_finished_run_reports_its_check_time[red]
    FAILED tests/test_remote_gate.py::test_no_check_time_without_step_times_or_on_a_fallback[missing]
    FAILED tests/test_remote_gate.py::test_no_check_time_without_step_times_or_on_a_fallback[empty]
    FAILED tests/test_remote_gate.py::test_no_check_time_without_step_times_or_on_a_fallback[bad time]
    FAILED tests/test_remote_gate.py::test_no_check_time_without_step_times_or_on_a_fallback[fallback]
    6 failed, 1 passed, 47 deselected in 3.35s

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_remote_gate.py")
    t = p.read_text()
    old = t[t.index('@pytest.mark.parametrize("how", ["missing", "empty", "bad time", "no gate steps", "fallback"])'):]
    new = '''@pytest.mark.parametrize("how", ["missing", "empty", "bad time", "no gate steps", "fallback"])
    def test_no_check_time_without_step_times_or_on_a_fallback(world, capsys, fake_time, how) -> None:
        """575 R7: no line when a gate step's time is missing or won't parse, nor when a job has no
        gate step to time (a red run whose other job never reached one), nor on a 75."""
        no_gates = [_job(1, "pytest"), _job(2), _job(3), _job(4)]
        no_gates[1]["steps"] = [s for s in no_gates[1]["steps"]
                                if s["name"] not in remote_gate.GATE_STEPS]  # fmt: skip
        run, code = {
            "missing": (_without("startedAt", None), 0),
            "empty": (_without("startedAt", ""), 0),
            "bad time": (_without("startedAt", "yesterday"), 0),
            "no gate steps": (_run(no_gates), 1),
            "fallback": (_run([_job(n) for n in (1, 2, 3, 4)], conclusion="cancelled"), 75),
        }[how]
        if how != "fallback":
            assert remote_gate.check_seconds(run) is None, how
        _plan(world, view=[{"out": run}])
        got, out = _gate(world, capsys)
        assert got == code and _check_lines(out) == [], (how, got, out)
    '''
    p.write_text(t.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_remote_gate.py -k "check_time" 2>&1 | tail -8
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_remote_gate.py::test_a_finished_run_reports_its_check_time[passed]
    FAILED tests/test_remote_gate.py::test_a_finished_run_reports_its_check_time[red]
    FAILED tests/test_remote_gate.py::test_no_check_time_without_step_times_or_on_a_fallback[missing]
    FAILED tests/test_remote_gate.py::test_no_check_time_without_step_times_or_on_a_fallback[empty]
    FAILED tests/test_remote_gate.py::test_no_check_time_without_step_times_or_on_a_fallback[bad time]
    FAILED tests/test_remote_gate.py::test_no_check_time_without_step_times_or_on_a_fallback[no gate steps]
    6 failed, 1 passed, 47 deselected in 3.06s

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/remote_gate.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''def failure_lines(log: str) -> list[str]:''', '''def check_seconds(run: dict) -> float | None:
        """The seconds a finished run's check took on its runners, which only the remote knows (575
        R7): the longest job's span from its first gate step's (`GATE_STEPS`) `startedAt` to its last
        gate step's `completedAt`, to one decimal; None when a job has no gate step, or one of those
        times is missing or won't parse."""
        spans = []
        for job in run.get("jobs") or []:
            steps = [s for s in job.get("steps") or [] if s.get("name") in GATE_STEPS]
            if not steps:
                return None
            try:
                start = dt.datetime.fromisoformat(steps[0]["startedAt"])
                end = dt.datetime.fromisoformat(steps[-1]["completedAt"])
            except (KeyError, TypeError, ValueError):
                return None
            spans.append((end - start).total_seconds())
        return round(max(spans), 1) if spans and max(spans) >= 0 else None


    def failure_lines(log: str) -> list[str]:''')
    rep('''                if code == FALLBACK:
                        raise Fallback(why)
                    if code == RED:''', '''                if code == FALLBACK:
                        raise Fallback(why)
                    # 575 R7: before the verdict's own lines, so a red run's last is still its number.
                    if (took := check_seconds(run)) is not None:
                        self.say(f"{CHECK_LINE} {took}")
                    if code == RED:''')
    rep('''SUMMARY_MAX = 60
    ''', '''SUMMARY_MAX = 60
    # What a finished run prints of its check's own seconds (575 R7), which the factory subtracts from
    # the remote's whole time to learn its overhead.
    CHECK_LINE = "SDLC-REMOTE-CHECK:"
    ''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_remote_gate.py -k "check_time" 2>&1 | tail -8
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 47 deselected in 5.45s

### Call 30

Command:
    sed -n 1920,1945p tests/test_factory_gate.py; sed -n 2300,2345p tests/test_factory_gate.py; grep -n "^def _cores" -A6 tests/test_factory_gate.py
Exit: 0
Output:
        assert _snapped(root, capfd)["gate"]["taken"] is True
        [attempt] = _attempts(root)
        assert (attempt["scope"], attempt["command"], attempt["source"]) == ("round", remote, "check")
        assert attempt["changed"] == row["changed"] and attempt["worktree"] == row["tree"], attempt
        assert _verdicts(root, capfd)["next"] == "review"
        assert not full.exists() and not fast.exists(), "and no gate ran after it"


    def test_a_check_whose_remote_says_75_runs_the_check_here(tmp_path, capfd) -> None:
        """571: on the remote's 75, the tree as it found it, `check` runs the base branch's `check`
        here, as it does with no remote, and says so on stderr; its row is today's full one."""
        root = _change(tmp_path)
        command, ran = _counted(tmp_path, "echo full-said")
    2456:def _cores(monkeypatch, count: int | None) -> None:
    2457-    """Stand in `count` usable cores, whichever way the running Python would count them."""
    2458-    monkeypatch.setattr(os, "process_cpu_count", lambda: count, raising=False)
    2459-    monkeypatch.delattr(os, "sched_getaffinity", raising=False)
    2460-    monkeypatch.setattr(os, "cpu_count", lambda: count)
    2461-
    2462-

### Call 31

Command:
    cat >> tests/test_factory_gate.py <<'EOF'


    # ------------------------------------------------- a remote runs only when it pays (575)


    def _history_rows(root: Path) -> list[dict]:
        return factory.machine_pool._history_rows(factory._slot_dir(root))


    def _remote_rows(root: Path) -> list[dict]:
        return [r for r in _history_rows(root) if r["step"] == "remote-gate"]


    @pytest.mark.parametrize("how", ["round", "land", "check", "last line"])
    def test_a_remote_run_records_its_overhead(tmp_path, capfd, monkeypatch, how) -> None:
        """575 R6: a remote run that decided writes `remote: <key>` and `overhead`, its seconds less
        those on its output's last `SDLC-REMOTE-CHECK:` line, on its `remote-gate` history row: a
        round's, a landing's and `factory.py check`'s alike."""
        monkeypatch.setattr(factory, "HISTORY_MIN_WALL", 0)
        root = _change(tmp_path)
        said = "echo 'SDLC-REMOTE-CHECK: 5'; " if how == "last line" else ""
        remote = f"{said}echo 'SDLC-REMOTE-CHECK: 0.1'; sleep 0.4; echo remote-ran"
        if how == "land":
            _land_remote_config(root, remote)
            code, out = _gate_landing(root, capfd)
        else:
            _remote_config(root, "echo round-ran", remote)
            _build_report(root, 1)
            if how == "check":
                code, out = factory.cmd_check(root, "008"), {}
            else:
                code, out = _gate(root, capfd)
        assert code == 0, out
        [row] = _remote_rows(root)
        key, level, scope = {"land": ("land_remote", "land", "full")}.get(
            how, ("round_remote", "normal", "round")
        )
        assert (row["remote"], row["level"], row["scope"]) == (key, level, scope), row
        assert row["seconds"] >= 0.4 and row["overhead"] == round(row["seconds"] - 0.1, 1), row


    @pytest.mark.parametrize(
        "how", ["75", "timeout", "missing", "negative", "larger", "not a number", "nan"]
    )
    def test_no_overhead_from_a_75_a_timeout_or_a_bad_line(tmp_path, capsys, monkeypatch, how):
        """575 R6: a clean 75, a run past `GATE_TIMEOUT`, no `SDLC-REMOTE-CHECK:` line, or a value
        that isn't a finite number of 0 or more no larger than the run's seconds leaves the row its
        `remote` and no `overhead`."""
        monkeypatch.setattr(factory, "HISTORY_MIN_WALL", 0)
        root = _change(tmp_path)
        line = {"negative": "-1", "larger": "999", "not a number": "soon", "nan": "nan"}.get(how, "0")
        remote = "echo remote-ran" if how == "missing" else f"echo 'SDLC-REMOTE-CHECK: {line}'"
        remote += {"75": "; exit 75", "timeout": "; sleep 3"}.get(how, "; sleep 0.1")
        if how == "timeout":
            monkeypatch.setattr(factory, "GATE_TIMEOUT", 0.5)
        _remote_config(root, "echo round-ran", remote)
        _build_report(root, 1)
        _gate(root, capsys)
        [row] = _remote_rows(root)
        assert row["remote"] == "round_remote" and "seconds" in row, row
        assert "overhead" not in row, row


    def _figures(root: Path, at: str, local: float | None, remote_key: str,
                 overhead: float | None, n: int = 5) -> None:  # fmt: skip
        """`n` history rows of the local figure `at` names (`REMOTE_LOCAL`), each `local` seconds, and
        `n` `remote-gate` rows of `remote_key`, each `overhead`; none of a side given None."""
        step, level, scope = factory.REMOTE_LOCAL[at]
        rows = []
        if local is not None:
            rows += [{"step": step, "level": level, "scope": scope, "seconds": local, "cores": 1.0}] * n
        if overhead is not None:
            rows += [{"step": "remote-gate", "level": level, "scope": scope, "remote": remote_key,
                      "seconds": overhead + 1, "overhead": overhead, "cores": 0.1}] * n  # fmt: skip
        path = Path(factory._slot_dir(root)) / factory.MACHINE_HISTORY
        with path.open("a", encoding="utf-8", newline="\n") as f:
            f.write("".join(json.dumps(r) + "\n" for r in rows))


    def _pair_gate(tmp_path: Path, capfd, monkeypatch, pair: str, remote: str, local: str,
                   figures: tuple | None) -> tuple[Path, int, dict, list[str]]:  # fmt: skip
        """Change 008's gate where `pair`'s remote (`round`, `patch`, `land` or `bisect`) would run
        first, its remote and local commands `remote` and `local`, the history holding `figures`
        (local seconds, overhead) first: its root, exit, output and record's lines."""
        root = _change(tmp_path)
        at = "round" if pair == "patch" else pair
        remote_key, _ = factory.REMOTE_PAIRS[at]
        if at == "round":
            _remote_config(root, local, remote)
        elif pair == "land":
            _land_remote_config(root, remote, local)
        else:
            _bisect_remote_config(root, remote, local)
            _in_a_train(monkeypatch, bisect=local)
        if figures is not None:
            _figures(root, at, figures[0], remote_key, figures[1])
        folder = root / ".sdlc" / "work" / NAME
        if pair == "round":
            _build_report(root, 1)
            code, out = _gate(root, capfd)
            name = "round-1.gate.md"
        elif pair == "patch":
            monkeypatch.setattr(factory, "patch_state", lambda root, folder: {"state": "running",
                                "round": 1})  # fmt: skip
            monkeypatch.setattr(factory, "patch_asks", lambda root, folder: {1: {"base": "HEAD"}})
            code, out = _run(capfd, factory.cmd_gate, root, "008", False, False, True)
            name = "patch-1.gate.md"
        else:
            code, out = _gate_landing(root, capfd)
            name = "land-1.gate.md"
        return root, code, out, _attempt_lines(folder, name)


    PAIRS = ["round", "patch", "land", "bisect"]


    @pytest.mark.parametrize("pair", PAIRS)
    def test_a_short_step_runs_here_by_the_rule(tmp_path, capfd, monkeypatch, pair) -> None:
        """575 R1: a step whose local figure is under twice its remote's overhead runs its local
        command here at once, on a gate's share (`kind: gate`, `step: gate`), the remote never
        running: no `Remote:` line, a `Weighed: … so here` line and a `why` naming the rule and both
        figures."""
        ran, seen = tmp_path / "remote-ran", tmp_path / "local"
        _cores(monkeypatch, 18)
        root = tmp_path / "repo"
        holds = f"{_seen_holds(root, seen)}; echo local-said"
        root, code, out, lines = _pair_gate(tmp_path, capfd, monkeypatch, pair, _marker(ran), holds,
                                            (30.0, 60.0))  # fmt: skip
        assert code == 0 and out["verdict"] == "PASS", out
        assert not ran.exists(), "the remote ran though the step is short"
        held, cpus = _read_holds(seen)
        assert [(h["kind"], h["step"], h["weight"]) for h in held] == [("gate", "gate", 4)], held
        assert cpus == "12", "a gate's share"
        remote_key, local_key = factory.REMOTE_PAIRS["round" if pair == "patch" else pair]
        text = f"{local_key} 30.0s here, {remote_key} 60.0s overhead, so here"
        assert f"Weighed: {text}" in lines and out["weighed"] == text, (lines, out)
        assert not [x for x in lines if x.startswith("Remote:")] and "remote" not in out, lines
        assert f"Command: {holds}" in lines, lines
        assert "30.0" in out["why"] and "60.0" in out["why"] and remote_key in out["why"], out


    @pytest.mark.parametrize(("local", "overhead"), [(200.0, 60.0), (120.0, 60.0)])
    def test_a_long_step_still_runs_remote_first(tmp_path, capfd, monkeypatch, local, overhead):
        """575 R2: with a local figure at or over twice the overhead, the remote runs first as today,
        and its 75 still falls back to the local command, the record keeping its `Weighed: … so
        remote` line and the 75's `why`."""
        order = tmp_path / "order"
        remote = f"echo remote >> {shlex.quote(str(order))}; exit 75"
        here = f"echo local >> {shlex.quote(str(order))}"
        _, code, out, lines = _pair_gate(tmp_path, capfd, monkeypatch, "round", remote, here,
                                         (local, overhead))  # fmt: skip
        assert code == 0 and out["verdict"] == "PASS", out
        assert order.read_text(encoding="utf-8").split() == ["remote", "local"]
        text = f"round_check {local:.1f}s here, round_remote {overhead:.1f}s overhead, so remote"
        assert f"Weighed: {text}" in lines and out["weighed"] == text, lines
        assert out["why"] == ("[commands] round_remote couldn't run (exit 75), so [commands] "
                              "round_check ran here"), out  # fmt: skip


    def _unusable(root: Path, at: str, remote_key: str) -> None:
        """20 history rows of each kind that counts for nothing on either side (575 R3): written
        before this change, of another step, level, scope or remote key, and a line that won't
        parse."""
        step, level, scope = factory.REMOTE_LOCAL[at]
        base = {"step": step, "level": level, "scope": scope, "seconds": 1.0, "cores": 1.0}
        far = {"step": "remote-gate", "level": level, "scope": scope, "remote": remote_key,
               "seconds": 900.0, "overhead": 800.0, "cores": 0.1}  # fmt: skip
        kinds = [
            {k: v for k, v in base.items() if k not in ("seconds", "scope")},
            {k: v for k, v in far.items() if k != "overhead"},
            {**base, "step": "check" if step == "gate" else "gate"}, {**base, "level": "elsewhere"},
            {**base, "scope": "land_rest"}, {**far, "remote": "other_remote"},
            {**far, "step": "gate"},
        ]
        path = Path(factory._slot_dir(root)) / factory.MACHINE_HISTORY
        with path.open("a", encoding="utf-8", newline="\n") as f:
            for row in kinds:
                f.write((json.dumps(row) + "\n") * 20)
            f.write("not json\n" * 20)


    @pytest.mark.parametrize("short", ["local", "overhead", "file"])
    def test_too_few_figures_run_the_remote_as_today(tmp_path, capfd, monkeypatch, short) -> None:
        """575 R3: with fewer than `HISTORY_MIN` usable rows on either side (4, among 20 unusable
        ones of each kind), or a history that won't read, the remote runs first as today and the
        record has no `Weighed:` line."""
        ran = tmp_path / "remote-ran"
        root = _change(tmp_path)
        _remote_config(root, "echo round-ran", _marker(ran))
        if short == "file":
            _figures(root, "round", 30.0, "round_remote", 60.0)
            path = Path(factory._slot_dir(root)) / factory.MACHINE_HISTORY
            path.rename(path.with_suffix(".was"))
            path.mkdir()
        else:
            _figures(root, "round", 30.0 if short == "overhead" else None, "round_remote",
                     60.0 if short == "local" else None)  # fmt: skip
            _figures(root, "round", 30.0 if short == "local" else None, "round_remote",
                     60.0 if short == "overhead" else None, n=4)  # fmt: skip
            _unusable(root, "round", "round_remote")
        _build_report(root, 1)
        code, out = _gate(root, capfd)
        assert code == 0 and ran.exists(), out
        lines = _attempt_lines(root / ".sdlc" / "work" / NAME)
        assert not [x for x in lines if x.startswith("Weighed:")] and "weighed" not in out, lines
        assert "Remote: round_remote" in lines, lines


    @pytest.mark.parametrize("pair", ["round", "land", "bisect"])
    def test_the_weighed_line_sits_before_remote(tmp_path, capfd, monkeypatch, pair) -> None:
        """575 R8: an attempt a remote decided by the rule says `Weighed: … so remote` after every
        other line it had and right before `Remote:`, still the last line before `Build:`."""
        remote = "echo remote-said"
        _, code, out, lines = _pair_gate(tmp_path, capfd, monkeypatch, pair, remote, "echo here",
                                         (500.0, 60.0))  # fmt: skip
        assert code == 0 and out["remote"] == factory.REMOTE_PAIRS[pair][0], out
        build = next(i for i, x in enumerate(lines) if x.startswith("Build: "))
        assert lines[build - 1] == f"Remote: {out['remote']}", lines
        assert lines[build - 2] == f"Weighed: {out['weighed']}", lines
        assert out["weighed"].endswith(", so remote"), out
        [attempt] = factory.run_records.read_gate_attempts("\n".join(lines))
        assert attempt["remote"] == out["remote"], attempt


    @pytest.mark.parametrize("pair", ["round", "land", "bisect"])
    def test_a_kept_here_attempt_reads_as_local(tmp_path, capfd, monkeypatch, pair) -> None:
        """575 R8: `read_gate_attempts()` reads an attempt the rule kept here as a local one: no
        `remote`, its scope as before."""
        _, code, out, lines = _pair_gate(tmp_path, capfd, monkeypatch, pair, "echo remote-said",
                                         "echo here", (30.0, 60.0))  # fmt: skip
        assert code == 0, out
        [attempt] = factory.run_records.read_gate_attempts("\n".join(lines))
        scope = {"round": "round", "land": "full", "bisect": "bisect"}[pair]
        assert (attempt["remote"], attempt["scope"]) == (None, scope), attempt
        assert attempt["command"] == "echo here", attempt


    def test_check_runs_here_by_the_rule(tmp_path, capfd) -> None:
        """575 R9: where `factory.py check` would try `round_remote`, a `check` figure under twice
        its overhead runs `check` here as with no remote, one stderr line naming the rule and both
        figures, its ledger row a local check's (`scope: full`)."""
        root = _change(tmp_path)
        ran, full = tmp_path / "remote-ran", tmp_path / "full-ran"
        _remote_config(root, "echo round-ran", _marker(ran), check=_marker(full))
        _figures(root, "check", 30.0, "round_remote", 60.0)
        assert factory.cmd_check(root, "008") == 0
        err = capfd.readouterr().err
        assert not ran.exists() and full.exists(), err
        [row] = _check_rows(root)
        assert (row["scope"], row["command"]) == ("full", _marker(full)), row
        assert "check 30.0s here, round_remote 60.0s overhead, so here" in err, err
        # At twice the overhead or more, the remote runs first, as today.
        _figures(root, "check", 900.0, "round_remote", 60.0, n=20)
        assert factory.cmd_check(root, "008") == 0
        assert ran.exists() and "so remote" in capfd.readouterr().err


    @pytest.mark.parametrize("case", ["leak", "build", "land_rest", "no key"])
    def test_nothing_is_weighed_without_a_remote_to_run(tmp_path, capfd, monkeypatch, case) -> None:
        """575 R10: a leaked landing attempt, `--build`, a `land_rest` remainder and a step with no
        remote key are never weighed, whatever the figures: no `Weighed:` line, no `weighed`."""
        root = _change(tmp_path)
        for at in ("round", "land", "bisect"):
            remote_key = factory.REMOTE_PAIRS[at][0]
            _figures(root, at, 30.0, remote_key, 60.0)
        step, level, _ = factory.REMOTE_LOCAL["land"]
        path = Path(factory._slot_dir(root)) / factory.MACHINE_HISTORY
        with path.open("a", encoding="utf-8", newline="\n") as f:
            for scope in ("land_rest", "full"):
                row = {"step": "build" if scope == "full" else step, "level": level, "scope": scope,
                       "seconds": 30.0, "cores": 1.0}  # fmt: skip
                f.write((json.dumps(row) + "\n") * 5)
        folder = root / ".sdlc" / "work" / NAME
        if case == "no key":
            _round_config(root, "echo full-ran", "echo round-ran")
            _build_report(root, 1)
            code, out = _gate(root, capfd)
            name = "round-1.gate.md"
        else:
            extra = 'build = "echo build-ran"\n' if case == "build" else ""
            _land_remote_config(root, "echo remote-ran", extra=extra)
            if case != "build":
                _in_a_train(monkeypatch, rest="echo rest-ran" if case == "land_rest" else None,
                            leaks=["a leak"] if case == "leak" else ())  # fmt: skip
            (folder / "reviews" / "land-1").mkdir(parents=True)
            code, out = _run(capfd, factory.cmd_gate, root, "008", True, case == "build")
            name = "land-1.build.md" if case == "build" else "land-1.gate.md"
        assert code == (1 if case == "leak" else 0), out
        lines = _attempt_lines(folder, name)
        assert not [x for x in lines if x.startswith("Weighed:")] and "weighed" not in out, lines
    EOF
    uv run --group dev pytest -q tests/test_factory_gate.py -k "overhead or by_the_rule or long_step or too_few or weighed or kept_here" 2>&1 | tail -40
Exit: 0
Output:
    E       assert (not True)
    E        +  where True = exists()
    E        +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-524/test_check_runs_here_by_the_ru0/remote-ran').exists

    tests/test_factory_gate.py:2999: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_gate.py::test_a_short_step_runs_here_by_the_rule[round]
    FAILED tests/test_factory_gate.py::test_a_short_step_runs_here_by_the_rule[patch]
    FAILED tests/test_factory_gate.py::test_a_short_step_runs_here_by_the_rule[land]
    FAILED tests/test_factory_gate.py::test_a_short_step_runs_here_by_the_rule[bisect]
    FAILED tests/test_factory_gate.py::test_a_long_step_still_runs_remote_first[200.0-60.0]
    FAILED tests/test_factory_gate.py::test_a_long_step_still_runs_remote_first[120.0-60.0]
    FAILED tests/test_factory_gate.py::test_the_weighed_line_sits_before_remote[round]
    FAILED tests/test_factory_gate.py::test_the_weighed_line_sits_before_remote[land]
    FAILED tests/test_factory_gate.py::test_the_weighed_line_sits_before_remote[bisect]
    FAILED tests/test_factory_gate.py::test_a_kept_here_attempt_reads_as_local[round]
    FAILED tests/test_factory_gate.py::test_a_kept_here_attempt_reads_as_local[land]
    FAILED tests/test_factory_gate.py::test_a_kept_here_attempt_reads_as_local[bisect]
    FAILED tests/test_factory_gate.py::test_check_runs_here_by_the_rule - Asserti...
    13 failed, 18 passed, 199 deselected in 8.51s

### Call 32

Command:
    grep -n "    pair = REMOTE_PAIRS.get" -A40 plugins/factory/scripts/factory.py | head -45
Exit: 0
Output:
    7302-                runs.append(_held_run(held, base, remote, share, extra, land, taught))
    7303-                # Exit 75, on time and with the tree as it found it: it couldn't run, so its local
    7304-                # command runs here on a gate's share, admitted as any gate is (R4, R7; 572 R5).
    7305-                if runs[0]["code"] == REMOTE_FALLBACK_EXIT and not runs[0]["changed"]:
    7306-                    held = {**pool, "kind": "gate", "step": "gate"}
    7307-                    runs.append(_held_run(held, base, command, cpus, extra, land, {"scope": scope}))
    7308-                    fallback = (
    7309-                        f"[commands] {remote_key} couldn't run (exit {REMOTE_FALLBACK_EXIT}), so "
    7310-                        f"[commands] {local_key} ran here"
    7311-                    )
    7312-            else:
    7313-                held = {**pool, "kind": "gate", "step": "build" if build else "gate"}
    7314-                runs.append(_held_run(held, base, command, cpus, extra, land, {"scope": scope}))
    7315-        except SlotWaitExpired as e:
    7316-            # The check never ran (or, after a remote's 75, never ran here), so it changed nothing.
    7317-            busy = dict(
    7318-                run_records.MEMORY_BUSY
    7319-                if isinstance(e, MemoryWaitExpired)
    7320-                else run_records.SLOT_BUSY
    7321-            )

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''    pair = REMOTE_PAIRS.get("land" if land and not build and scope == "full" else scope)
        remote_key, local_key = pair or (None, None)
        remote = _base_command(root, base, remote_key) if remote_key else None
    ''', '''    at = "land" if land and not build and scope == "full" else scope
        pair = REMOTE_PAIRS.get(at)
        remote_key, local_key = pair or (None, None)
        remote = _base_command(root, base, remote_key) if remote_key else None
        # 575 R1-R3, R10: where a remote would run, it runs first only when it pays: a step whose
        # own local figure is under `REMOTE_PAYS` times the remote's overhead runs here at once, on
        # a gate's share as a fallback does. Read from the history alone, once, before any run.
        weighed = None
        if remote is not None and not leaks:
            where = _slot_dir(root)
            rows = machine_pool._history_rows(where) if where is not None else []
            here, local_s, over = remote_pays(rows, at, remote_key)
            if here is not None:
                weighed = weighed_text(local_key, local_s, remote_key, over, here)
            if here:
                remote = None
                fallback = (
                    f"[commands] {local_key} ran here: its {local_s:.1f}s here is under "
                    f"{REMOTE_PAYS} times [commands] {remote_key}'s {over:.1f}s overhead"
                )
    ''')
    rep('''    if rest is not None:
            said += f"Reused: {rest['from']}\\n"
        # 572 R7''', '''    if rest is not None:
            said += f"Reused: {rest['from']}\\n"
        # 575 R8: how the rule went, with both figures, after every line before it and before
        # `Remote:`, so each line keeps its place.
        if weighed is not None:
            said += f"Weighed: {weighed}\\n"
        # 572 R7''')
    rep('''    if fallback:
            out["why"] = fallback
        if decided is not None:
            out["remote"] = decided''', '''    if fallback:
            out["why"] = fallback
        if weighed is not None:
            out["weighed"] = weighed
        if decided is not None:
            out["remote"] = decided''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_gate.py -k "overhead or by_the_rule or long_step or too_few or weighed or kept_here" 2>&1 | tail -8
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_factory_gate.py::test_a_short_step_runs_here_by_the_rule[round]
    FAILED tests/test_factory_gate.py::test_a_short_step_runs_here_by_the_rule[patch]
    FAILED tests/test_factory_gate.py::test_a_short_step_runs_here_by_the_rule[land]
    FAILED tests/test_factory_gate.py::test_a_short_step_runs_here_by_the_rule[bisect]
    FAILED tests/test_factory_gate.py::test_too_few_figures_run_the_remote_as_today[local]
    FAILED tests/test_factory_gate.py::test_check_runs_here_by_the_rule - Asserti...
    6 failed, 25 passed, 199 deselected in 8.50s

### Call 34

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "by_the_rule[round] or too_few_figures_run_the_remote_as_today[local]" 2>&1 | grep -E "^E|Error" | head -20
Exit: 0
Output:
    E       AssertionError: []
    E       assert [] == [('gate', 'gate', 4)]
    E
    E         Right contains one more item: ('gate', 'gate', 4)
    E         Use -v to get more diff
    tests/test_factory_gate.py:2883: AssertionError
    E       AssertionError: ['GATE: PASS', '', '## Attempt 1', '', 'Verdict: PASS', 'Command: touch <tmp>/pytest-of-<user>/pytest-526/test_too_few_figures_run_the_r0/remote-ran', ...]
    E       assert (not ['Weighed: round_check 900.0s here, round_remote 60.0s overhead, so remote'])
    tests/test_factory_gate.py:2956: AssertionError

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_gate.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''def _pair_gate(tmp_path: Path, capfd, monkeypatch, pair: str, remote: str, local: str,
                   figures: tuple | None) -> tuple[Path, int, dict, list[str]]:  # fmt: skip
        """Change 008's gate where `pair`'s remote (`round`, `patch`, `land` or `bisect`) would run
        first, its remote and local commands `remote` and `local`, the history holding `figures`
        (local seconds, overhead) first: its root, exit, output and record's lines."""
        root = _change(tmp_path)
    ''', '''def _pair_gate(tmp_path: Path, capfd, monkeypatch, pair: str, remote: str, local,
                   figures: tuple | None) -> tuple[Path, int, dict, list[str]]:  # fmt: skip
        """Change 008's gate where `pair`'s remote (`round`, `patch`, `land` or `bisect`) would run
        first, its remote and local commands `remote` and `local` (or `local(root)`), the history
        holding `figures` (local seconds, overhead) first: its root, exit, output and record's
        lines."""
        root = _change(tmp_path)
        local = local(root) if callable(local) else local
    ''')
    rep('''    ran, seen = tmp_path / "remote-ran", tmp_path / "local"
        _cores(monkeypatch, 18)
        root = tmp_path / "repo"
        holds = f"{_seen_holds(root, seen)}; echo local-said"
        root, code, out, lines = _pair_gate(tmp_path, capfd, monkeypatch, pair, _marker(ran), holds,
                                            (30.0, 60.0))  # fmt: skip
    ''', '''    ran, seen = tmp_path / "remote-ran", tmp_path / "local"
        _cores(monkeypatch, 18)
        root, code, out, lines = _pair_gate(
            tmp_path, capfd, monkeypatch, pair, _marker(ran),
            lambda root: f"{_seen_holds(root, seen)}; echo local-said", (30.0, 60.0),
        )  # fmt: skip
        holds = f"{_seen_holds(root, seen)}; echo local-said"
    ''')
    rep('''        {**far, "step": "gate"},''', '''        {**{k: v for k, v in far.items() if k != "seconds"}, "step": "gate"},''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_gate.py -k "overhead or by_the_rule or long_step or too_few or weighed or kept_here" 2>&1 | tail -6
Exit: 0
Output:
    E        +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-527/test_check_runs_here_by_the_ru0/remote-ran').exists

    tests/test_factory_gate.py:3002: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_gate.py::test_check_runs_here_by_the_rule - Asserti...
    1 failed, 30 passed, 199 deselected in 8.37s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "overhead or by_the_rule or long_step or too_few or weighed or kept_here" 2>&1 | tail -3; uv run --group dev ruff check plugins/factory/scripts tests/remote_gate.py tests/test_factory_gate.py tests/test_machine.py tests/test_remote_gate.py; uv run --group dev ruff format --check plugins/factory/scripts tests
Exit: 1
Output:
         -         {**base, "scope": "land_rest"}, {**far, "remote": "other_remote"},
    2925 +         {**base, "step": "check" if step == "gate" else "gate"},
    2926 +         {**base, "level": "elsewhere"},
    2927 +         {**base, "scope": "land_rest"},
    2928 +         {**far, "remote": "other_remote"},
    2929 |         {**{k: v for k, v in far.items() if k != "seconds"}, "step": "gate"},
         |

    unformatted: File would be reformatted
        --> tests/test_machine.py:5109:50
         |
    5108 |     rounds = [{**r, "scope": "round", "seconds": 60.0} for r in _hist("gate", "normal", [4.0] * 30)]
         -     (where / factory.MACHINE_HISTORY).write_text("".join(json.dumps(r) + "\n" for r in full + rounds))
    5109 +     (where / factory.MACHINE_HISTORY).write_text(
    5110 +         "".join(json.dumps(r) + "\n" for r in full + rounds)
    5111 +     )
    5112 |     monkeypatch.setattr(factory, "HISTORY_BYTES", 100)
         |

    3 files would be reformatted, 212 files already formatted

### Call 37

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_factory_gate.py tests/test_machine.py && uv run --group dev ruff check plugins/factory/scripts tests && git diff --stat
Exit: 0
Output:
    3 files reformatted
    All checks passed!
     plugins/factory/scripts/factory.py      | 170 ++++++++++++++++--
     plugins/factory/scripts/machine_pool.py |  21 ++-
     tests/remote_gate.py                    |  25 +++
     tests/test_factory_gate.py              | 295 ++++++++++++++++++++++++++++++++
     tests/test_machine.py                   | 108 ++++++++++++
     tests/test_remote_gate.py               |  52 ++++++
     6 files changed, 652 insertions(+), 19 deletions(-)
    [This command modified 3 files you've previously read: tests/test_machine.py, plugins/factory/scripts/factory.py, tests/test_factory_gate.py. Call Read before editing.]

### Call 38

Command:
    git diff plugins/factory/scripts/factory.py | grep "^@@" 
Exit: 0
Output:
    @@ -6678,6 +6678,10 @@ HISTORY_PERCENTILE = 90
    @@ -6904,7 +6908,8 @@ def _remote_check(
    @@ -6960,10 +6965,23 @@ def cmd_check(root: Path, ident: str) -> int:
    @@ -6974,6 +6992,7 @@ def cmd_check(root: Path, ident: str) -> int:
    @@ -6993,6 +7012,8 @@ def cmd_check(root: Path, ident: str) -> int:
    @@ -7035,20 +7056,116 @@ REMOTE_PAIRS = {
    @@ -7073,7 +7190,14 @@ def _held_run(
    @@ -7167,9 +7291,26 @@ def _gate_step(root: Path, ident: str, land: bool, build: bool, patch: bool = Fa
    @@ -7187,19 +7328,20 @@ def _gate_step(root: Path, ident: str, land: bool, build: bool, patch: bool = Fa
    @@ -7260,6 +7402,10 @@ def _gate_step(root: Path, ident: str, land: bool, build: bool, patch: bool = Fa
    @@ -7282,6 +7428,8 @@ def _gate_step(root: Path, ident: str, land: bool, build: bool, patch: bool = Fa

### Call 39

Command:
    cat >> tests/test_machine.py <<'EOF'


    @pytest.mark.portable
    def test_the_overhead_figure_is_the_median_of_its_own_key() -> None:
        """575 R6: the overhead figure is the median by nearest rank of the last `HISTORY_ROWS`
        `overhead` values of `remote-gate` rows naming the same remote key, at any level; a row
        with no `overhead`, of another key or another step counts for nothing."""
        def far(key: str, overhead: object, level: str = "normal", step: str = "remote-gate") -> dict:
            return {"step": step, "level": level, "remote": key, "overhead": overhead, "cores": 0.1}

        rows = [far("round_remote", 999.0)] * 5  # older than the last 20: dropped
        rows += [far("round_remote", float(n), ("normal", "land")[n % 2]) for n in range(1, 21)]
        rows += [far("land_remote", 5.0)] * 9 + [far("round_remote", 7.0, step="gate")] * 9
        rows += [{k: v for k, v in far("round_remote", 0).items() if k != "overhead"}] * 9
        rows += [far("round_remote", bad) for bad in ("x", -1.0, float("nan"), None)]
        assert factory.measured_overhead(rows, "round_remote") == 10.0
        assert factory.measured_overhead(rows, "land_remote") == 5.0
        assert factory.measured_overhead(rows, "bisect_remote") is None
        assert factory.measured_overhead([far("bisect_remote", 1.0)] * 4, "bisect_remote") is None
    EOF
    uv run --group dev ruff format tests/test_machine.py >/dev/null; uv run --group dev pytest -q tests/test_factory_gate.py tests/test_machine.py tests/test_remote_gate.py tests/test_modules.py 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 63%]
    ........................................................................ [ 70%]
    ........................................................................ [ 77%]
    ........................................................................ [ 84%]
    ........................................................................ [ 91%]
    ........................................................................ [ 98%]
    ............                                                             [100%]
    1020 passed in 185.93s (0:03:05)
    [This command modified 1 file you've previously read: tests/test_machine.py. Call Read before editing.]

### Call 40

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "test_a_short_step_runs_here_by_the_rule or test_a_long_step_still_runs_remote_first or test_check_runs_here_by_the_rule" 2>&1 | grep -E "^(FAILED|E  +(Assertion|assert))|passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: the remote ran though the step is short
    E       assert not True
    E       AssertionError: the remote ran though the step is short
    E       assert not True
    E       AssertionError: the remote ran though the step is short
    E       assert not True
    E       AssertionError: the remote ran though the step is short
    E       assert not True
    E       AssertionError: ['GATE: PASS', '', '## Attempt 1', '', 'Verdict: PASS', 'Command: echo local >> <tmp>/pytest-of-<user>/pytest-534/test_a_long_step_still_runs_re1/order', ...]
    E       assert ('Weighed: round_check 120.0s here, round_remote 60.0s overhead, so remote' in ['GATE: PASS', '', '## Attempt 1', '', 'Verdict: PASS', 'Command: echo local >> <tmp>/pytest-of
    E       AssertionError: 008-reopen-drafts: weighed check 30.0s here, round_remote 60.0s overhead, so here: [commands] check runs here, under 2 times its overhead
    E       assert (not True)
    FAILED tests/test_factory_gate.py::test_a_short_step_runs_here_by_the_rule[round]
    FAILED tests/test_factory_gate.py::test_a_short_step_runs_here_by_the_rule[patch]
    FAILED tests/test_factory_gate.py::test_a_short_step_runs_here_by_the_rule[land]
    FAILED tests/test_factory_gate.py::test_a_short_step_runs_here_by_the_rule[bisect]
    FAILED tests/test_factory_gate.py::test_a_long_step_still_runs_remote_first[120.0-60.0]
    FAILED tests/test_factory_gate.py::test_check_runs_here_by_the_rule - Asserti...
    6 failed, 1 passed, 223 deselected in 4.03s

### Call 41

Command:
    sed -n 7076,7105p plugins/factory/scripts/factory.py; grep -n "if remote is not None and not leaks\|said += f\"Weighed\|said += f\"Remote" plugins/factory/scripts/factory.py
Exit: 0
Output:
        ranked = sorted(found)
        return ranked[max(1, -(-percentile * len(ranked) // 100)) - 1]


    def measured_seconds(rows: list, step: str, level: str, scope: str) -> float | None:
        """A step's local figure (575 R4): the `HISTORY_PERCENTILE`th, by nearest rank, of the
        `seconds` of the last `HISTORY_ROWS` rows of `step`, `level` and `scope` whose `seconds`
        read; None with fewer than `HISTORY_MIN`. Pure: nothing of the diff is read."""
        found = [
            s for row in rows
            if isinstance(row, dict) and (row.get("step"), row.get("level"), row.get("scope"))
            == (step, level, scope) and (s := _history_figure(row.get("seconds"))) is not None
        ]  # fmt: skip
        return _nearest_rank(found, HISTORY_PERCENTILE)


    def measured_overhead(rows: list, remote: str) -> float | None:
    7302:    if remote is not None and not leaks:
    7408:        said += f"Weighed: {weighed}\n"
    7411:        said += f"Remote: {decided}\n"

### Call 42

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py tests/test_machine.py -k "test_too_few_figures_run_the_remote_as_today or test_the_local_figure or test_nothing_is_weighed_without_a_remote_to_run" 2>&1 | grep -E "^(FAILED|E  +(Assertion|assert))|passed|failed" | head -24
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'PASS', ...}
    E       assert (0 == 0 and False)
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'PASS', ...}
    E       assert (0 == 0 and False)
    E       AssertionError: ['GATE: FAIL', '', '## Attempt 1', '', 'Verdict: FAIL', 'Command: echo check-ran', ...]
    E       assert (not ['Weighed: check 30.0s here, land_remote 60.0s overhead, so here'])
    E       AssertionError: assert 30.0 == 600.0
    E       AssertionError: assert 10.0 == 18.0
    FAILED tests/test_factory_gate.py::test_too_few_figures_run_the_remote_as_today[local]
    FAILED tests/test_factory_gate.py::test_too_few_figures_run_the_remote_as_today[overhead]
    FAILED tests/test_factory_gate.py::test_nothing_is_weighed_without_a_remote_to_run[leak]
    FAILED tests/test_machine.py::test_the_local_figure_reads_its_own_scope_alone
    FAILED tests/test_machine.py::test_the_local_figure_is_the_90th_percentile - ...
    5 failed, 4 passed, 758 deselected in 1.91s

### Call 43

Command:
    sed -n 7120,7132p plugins/factory/scripts/factory.py; sed -n 7189,7200p plugins/factory/scripts/factory.py; sed -n 7402,7412p plugins/factory/scripts/factory.py
Exit: 0
Output:
            after = _landing_hashes(root, base)
            changed = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
            if row is not None and exit_text != "didn't run":
                taught.update(row, seconds=seconds)
                if (
                    row.get("remote")
                    and (over := remote_overhead(code, changed, seconds, output)) is not None
                ):
                    taught["overhead"] = over
            said += f"Changed: {changed_digest(extra['SDLC_CHANGED'])}\n"
        if rest is not None:
            said += f"Reused: {rest['from']}\n"
        # 575 R8: how the rule went, with both figures, after every line before it and before
        # `Remote:`, so each line keeps its place.
        if weighed is not None:
            said += f"Weighed: {weighed}\n"
        # 572 R7: where it ran, apart from what part of the check ran, the last line before `Build:`.
        if decided is not None:
            said += f"Remote: {decided}\n"
        lines = (

### Call 44

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py tests/test_machine.py tests/test_remote_gate.py -k "test_a_remote_run_records_its_overhead or test_no_overhead_from_a_75_a_timeout_or_a_bad_line or test_a_gate_row_records_its_seconds_and_scope or test_the_weighed_line_sits_before_remote or test_a_finished_run_reports_its_check_time or test_no_check_time_without_step_times_or_on_a_fallback" 2>&1 | grep -E "^(FAILED|E  +(Assertion|assert))|passed|failed" | head -40
Exit: 0
Output:
        @pytest.mark.parametrize("run", ["passed", "red"])
            _plan(world, view=[{"out": {"passed": PASSED_RUN, "red": RED_RUN}[run]}])
            assert code == (0 if run == "passed" else 1), out
    E       AssertionError: Pushed the scratch commit to the gate mirror (20261225T140828Z-d762a5f8)
    E         Remote gate passed: run 4242
    E       assert [] == ['SDLC-REMOTE-CHECK: 230.0']
        @pytest.mark.parametrize("run", ["passed", "red"])
            _plan(world, view=[{"out": {"passed": PASSED_RUN, "red": RED_RUN}[run]}])
            assert code == (0 if run == "passed" else 1), out
    E       AssertionError: Pushed the scratch commit to the gate mirror (20261225T140829Z-38da2a04)
    E       assert [] == ['SDLC-REMOTE-CHECK: 230.0']
    E       AssertionError: ('missing', 0, 'Pushed the scratch commit to the gate mirror (20261225T140829Z-f87b1109)
    E         Remote gate passed: run 4242
    E       assert (0 == 0 and ['SDLC-REMOTE-CHECK: None'] == []
    E       AssertionError: ('empty', 0, 'Pushed the scratch commit to the gate mirror (20261225T140830Z-eb9ea1ec)
    E         Remote gate passed: run 4242
    E       assert (0 == 0 and ['SDLC-REMOTE-CHECK: None'] == []
    E       AssertionError: ('bad time', 0, 'Pushed the scratch commit to the gate mirror (20261225T140831Z-8ed3993c)
    E         Remote gate passed: run 4242
    E       assert (0 == 0 and ['SDLC-REMOTE-CHECK: None'] == []

### Call 45

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py tests/test_machine.py tests/test_remote_gate.py -k "test_a_remote_run_records_its_overhead or test_no_overhead_from_a_75_a_timeout_or_a_bad_line or test_a_gate_row_records_its_seconds_and_scope or test_the_weighed_line_sits_before_remote or test_a_finished_run_reports_its_check_time or test_no_check_time_without_step_times_or_on_a_fallback" 2>&1 | grep -E "^(FAILED|PASSED)|passed|failed"; uv run --group dev pytest -q -rA tests/test_factory_gate.py -k "test_no_overhead_from_a_75_a_timeout_or_a_bad_line or test_a_remote_run_records_its_overhead" 2>&1 | grep -E "^(PASSED|FAILED)"
Exit: 0
Output:
    FAILED tests/test_machine.py::test_a_gate_row_records_its_seconds_and_scope[land]
    FAILED tests/test_machine.py::test_a_gate_row_records_its_seconds_and_scope[check]
    FAILED tests/test_remote_gate.py::test_a_finished_run_reports_its_check_time[passed]
    FAILED tests/test_remote_gate.py::test_a_finished_run_reports_its_check_time[red]
    FAILED tests/test_remote_gate.py::test_no_check_time_without_step_times_or_on_a_fallback[missing]
    FAILED tests/test_remote_gate.py::test_no_check_time_without_step_times_or_on_a_fallback[empty]
    FAILED tests/test_remote_gate.py::test_no_check_time_without_step_times_or_on_a_fallback[bad time]
    FAILED tests/test_remote_gate.py::test_no_check_time_without_step_times_or_on_a_fallback[no gate steps]
    22 failed, 2 passed, 797 deselected in 12.18s
    FAILED tests/test_factory_gate.py::test_a_remote_run_records_its_overhead[round]
    FAILED tests/test_factory_gate.py::test_a_remote_run_records_its_overhead[land]
    FAILED tests/test_factory_gate.py::test_a_remote_run_records_its_overhead[check]
    FAILED tests/test_factory_gate.py::test_a_remote_run_records_its_overhead[last line]
    FAILED tests/test_factory_gate.py::test_no_overhead_from_a_75_a_timeout_or_a_bad_line[75]
    FAILED tests/test_factory_gate.py::test_no_overhead_from_a_75_a_timeout_or_a_bad_line[timeout]
    FAILED tests/test_factory_gate.py::test_no_overhead_from_a_75_a_timeout_or_a_bad_line[missing]
    FAILED tests/test_factory_gate.py::test_no_overhead_from_a_75_a_timeout_or_a_bad_line[negative]
    FAILED tests/test_factory_gate.py::test_no_overhead_from_a_75_a_timeout_or_a_bad_line[larger]
    FAILED tests/test_factory_gate.py::test_no_overhead_from_a_75_a_timeout_or_a_bad_line[not a number]
    FAILED tests/test_factory_gate.py::test_no_overhead_from_a_75_a_timeout_or_a_bad_line[nan]

### Call 46

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "test_a_remote_run_records_its_overhead or test_no_overhead_from_a_75_a_timeout_or_a_bad_line" 2>&1 | grep -E "^(FAILED|E  +assert)|passed|failed"
Exit: 0
Output:
    E       assert 'overhead' not in {'step': 'remote-gate', 'level': 'normal', 'cores': 0.808, 'seconds': 0.0, ...}
    E       assert 'overhead' not in {'step': 'remote-gate', 'level': 'normal', 'cores': 0.264, 'seconds': 0.1, ...}
    FAILED tests/test_factory_gate.py::test_a_remote_run_records_its_overhead[last line]
    FAILED tests/test_factory_gate.py::test_no_overhead_from_a_75_a_timeout_or_a_bad_line[75]
    FAILED tests/test_factory_gate.py::test_no_overhead_from_a_75_a_timeout_or_a_bad_line[negative]
    3 failed, 8 passed, 219 deselected in 5.04s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "test_no_overhead_from_a_75_a_timeout_or_a_bad_line and timeout" 2>&1 | grep -E "^(FAILED|E  +assert)|passed|failed"
Exit: 0
Output:
    E       assert 'overhead' not in {'step': 'remote-gate', 'level': 'normal', 'cores': 0.774, 'seconds': 0.0, ...}
    E       assert 'overhead' not in {'step': 'remote-gate', 'level': 'normal', 'cores': 0.078, 'seconds': 0.5, ...}
    E       assert 'overhead' not in {'step': 'remote-gate', 'level': 'normal', 'cores': 0.259, 'seconds': 0.1, ...}
    FAILED tests/test_factory_gate.py::test_no_overhead_from_a_75_a_timeout_or_a_bad_line[75]
    FAILED tests/test_factory_gate.py::test_no_overhead_from_a_75_a_timeout_or_a_bad_line[timeout]
    FAILED tests/test_factory_gate.py::test_no_overhead_from_a_75_a_timeout_or_a_bad_line[negative]
    3 failed, 4 passed, 223 deselected in 2.74s

### Call 48

Command:
    sed -n 380,384p plugins/factory/scripts/machine_pool.py; grep -n 'row.get("size") in sizes' plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
            kept = []
            for old in reversed(rows):
                key = (old.get("step"), old.get("level"), old.get("size"), old.get("scope"))
                counts[key] = counts.get(key, 0) + 1
                if counts[key] <= factory.HISTORY_ROWS:
    854:                and row.get("size") in sizes):  # fmt: skip

### Call 49

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "test_the_history_trims_by_scope or test_fit_admission_ignores_the_new_fields" 2>&1 | grep -E "^(FAILED|E  +assert)|passed|failed"
Exit: 0
Output:
    E       assert (0, 20) == (5, 20)
    FAILED tests/test_machine.py::test_the_history_trims_by_scope - AssertionErro...
    1 failed, 1 passed, 535 deselected in 0.30s

### Call 50

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "test_fit_admission_ignores_the_new_fields" 2>&1 | grep -E "^(FAILED|E  +assert)|passed|failed"
Exit: 0
Output:
    FAILED tests/test_machine.py::test_fit_admission_ignores_the_new_fields - Ass...
    1 failed, 536 deselected in 0.36s

### Call 51

Command:
    git diff --stat; uv run --group dev pytest -q tests/test_factory_gate.py tests/test_machine.py tests/test_remote_gate.py -k "seconds_and_scope or ignores_the_new_fields or trims_by_scope or local_figure or overhead or check_time or by_the_rule or long_step or too_few or weighed or kept_here" 2>&1 | tail -2
Exit: 0
Output:
     plugins/factory/scripts/factory.py      | 170 ++++++++++++++++--
     plugins/factory/scripts/machine_pool.py |  21 ++-
     tests/remote_gate.py                    |  25 +++
     tests/test_factory_gate.py              | 295 ++++++++++++++++++++++++++++++++
     tests/test_machine.py                   | 129 ++++++++++++++
     tests/test_remote_gate.py               |  52 ++++++
     6 files changed, 673 insertions(+), 19 deletions(-)
    ..............................................                           [100%]
    46 passed, 775 deselected in 14.51s

### Call 52

Command:
    ! grep -n "False and\|said\[0\]\|is None:\n *self.say" plugins/factory/scripts/factory.py tests/remote_gate.py; sed -n 28,38p docs/REFERENCE.md; sed -n 750,800p docs/REFERENCE.md
Exit: 0
Output:
    rules don't settle runs it in `check`'s place, told the absolute path of the tip's red gate record
    in `SDLC_RED_GATE` and the red attempt's number in `SDLC_RED_ATTEMPT`, its attempt marked
    `Scope: bisect`. It is your contract to run what failed there, or all of `check` when it can't
    tell. Read from the base branch alone, a bisect's pass settles only which change is at fault and
    never lands one: the tip, and the new tip after an ejection, is gated by `check` (or the reuse
    above). `commands.land_remote` and `commands.bisect_remote` are `check` and `bisect_check` run
    somewhere else, as `round_remote` is `round_check`: where a landing's gate would run `check` in
    full (no reuse, no `land_rest`, no bisect, no leak), `land_remote` runs first, and where a prefix
    would run `bisect_check`, `bisect_remote` runs first, told the same red record; neither runs
    anywhere else, nor `round_remote` at a landing. Each holds one agent slot at the landing's place
    in line, and its exit decides, but for 75, on which its local command runs here in the same
    attempt, on a gate's share. An attempt a remote decided says so, after its `Scope:` and
    `Bisects:` lines and right before `Build:`, in a line of its own, `Remote: round_remote`,
    `Remote: land_remote` or `Remote: bisect_remote`; a fallback's says none. A `land_remote` pass is
    all of `check`, so the change lands `gate=full`. It is your contract that each checks what its
    local command does, and never exits 75 having judged the build; with all three set, nothing runs
    the whole of `check` on your own machine before a change lands, unless a remote can't run.
    `commands.build` is the slow
    gate, run when a changed path matches `build_when`. A factory landing reuses its own earlier green
    build when a patch round's paths, amended in, are all that changed since and touch no

### Call 53

Command:
    sed -n 360,412p plugins/factory/README.md; sed -n 676,686p plugins/factory/README.md
Exit: 0
Output:
      `Bisects:` line naming that red from the change folders; with `[commands] bisect_remote` beside
      it, that remote runs first, told the same, its 75 falling back to `bisect_check` here, as
      `land_remote`'s does to `check`. A bisect's red next to a green ejects
      the change at fault, its reason naming `bisect_check`; a bisect's pass only settles the bisect,
      never the tip, a `TIP GATE:` or a `gate=` kind, and the new tip is gated by `check` (or
      `land_remote`). The loop
      says `train: gate reused from round-<N> on <change>`, and the change's `runs/land-train.md` a
      `REUSED GATE:` line. Its commit's `Sdlc-Landed:` line says how it was gated,
      `gate=full|reused|rest|train|none`, for the retrospective's `gated` figures. Every landing
    - **Agents leave the whole suite to the gate.** The builder runs each slice's tests by name, and
      the reviewers read the gate's record rather than run the suite again. A full run an agent still
      wants goes through `factory.py check NNN`, which its prompt names: the base branch's `[commands]
      check` in the change's worktree, holding a gate's weight in the machine's pool less what the
      agent's own session (or, per command, the command that runs it) holds, its output and exit the
      command's; where a round gate would run `[commands] round_remote` first, so does it, holding
      an agent's weight less the same, and runs `check` here only on the remote's clean exit 75.
      Once it ends, the script adds one row to the records ledger: its verdict by the gate's own
      rule, the tree it ran on and its scope. A green one with nothing edited since is taken as the
      round's gate (`From: check`, above), so a run made last costs no second one.
    - **Proved before it is handed back.** Before each report the builder breaks the code each new

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('round_remote = "make quick-remote"          # round_check run elsewhere, tried first; exit 75 runs round_check here',
        'round_remote = "make quick-remote"          # round_check run elsewhere, first when it pays; exit 75 runs round_check here')
    rep('land_remote = "make check-remote"           # a landing\'s check run elsewhere, tried first; exit 75 runs check here',
        'land_remote = "make check-remote"           # a landing\'s check run elsewhere, first when it pays; exit 75 runs check here')
    rep('bisect_remote = "make failed-remote"        # bisect_check run elsewhere, tried first; exit 75 runs bisect_check here',
        'bisect_remote = "make failed-remote"        # bisect_check run elsewhere, first when it pays; exit 75 runs bisect_check here')
    rep('''else, on CI say, and runs first wherever `round_check` would, told the same: it holds one agent''',
        '''else, on CI say, and runs first wherever `round_check` would when it pays (below), told the
    same: it holds one agent''')
    rep('''`factory.py check`, a builder's full run, tries `round_remote` first wherever a round gate would,
    holding''', '''`factory.py check`, a builder's full run, tries `round_remote` first wherever a round gate would,
    when it pays by `check`'s own time, holding''')
    rep('''the whole of `check` on your own machine before a change lands, unless a remote can't run.
    ''', '''the whole of `check` on your own machine before a change lands, unless a remote can't run.
    Each remote runs first only when it pays, and only where its history doesn't show the step is
    short (575). The factory keeps each local gate command's own seconds, by step and scope (a round
    check, a landing's `check`, a bisect, `factory.py check`), in the machine history in the git
    common dir, and each remote's overhead: its whole time by the factory's clock, less the seconds
    its check took, which your remote command may print on a line of its own, `SDLC-REMOTE-CHECK:
    <seconds>`, the last one counting, on a run that decided (never on 75). The line is optional:
    without it the remote has no overhead figure and always runs first. Where a step's local time
    (the 90th percentile of its last 20 runs) is under twice the remote's overhead (the median of its
    last 20), the remote doesn't run: the local command runs here at once, on a gate's share, and the
    attempt says `Weighed: <local key> <seconds>s here, <remote key> <seconds>s overhead, so here`,
    after its other lines and where `Remote:` would stand, with a `why`; one the rule sent to the
    remote says `…, so remote` before its `Remote:` line. With fewer than 5 of either figure, the
    remote runs first, as it would without the rule. No key turns the rule off or sets its factor:
    the remote keys are each step's switch.
    ''')
    p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''  round_remote` beside `round_check`, that round check run elsewhere runs first, told the same,
      holding one agent slot''', '''  round_remote` beside `round_check`, that round check run elsewhere runs first when it pays (below),
      told the same, holding one agent slot''')
    rep('''  `round_remote` first, so does it, one agent slot held less its session's own, the remote's''',
        '''  `round_remote` first, so does it when it pays by `check`'s own time (saying so on stderr), one
      agent slot held less its session's own, the remote's''')
    rep('''  remainder, no bisect, no leak) runs that remote first, holding one agent slot at the landing's''',
        '''  remainder, no bisect, no leak) runs that remote first when it pays, holding one agent slot at the landing's''')
    rep('''  it, that remote runs first, told the same, its 75 falling back to `bisect_check` here, as
      `land_remote`'s does to `check`.''', '''  it, that remote runs first when it pays, told the same, its 75 falling back to `bisect_check`
      here, as `land_remote`'s does to `check`. A remote runs first only when it pays (575): where
      the step's local figure, the 90th percentile of its own command's last 20 `seconds` in the
      machine history by step, level and scope, is under `REMOTE_PAYS` (2) times its remote key's
      overhead, the median of the remote's last 20 runs' seconds less the `SDLC-REMOTE-CHECK:
      <seconds>` its output gave, the remote doesn't run and the local command runs here at once on a
      gate's share (`remote_pays()`), the attempt saying `Weighed: … so here` where `Remote:` would
      stand, with a `why`; a remote the rule chose says `Weighed: … so remote` right before its
      `Remote:` line. With fewer than 5 of either figure, the remote runs first as it would without
      the rule, and no `Weighed:` line is written.''')
    rep('''  command's; where a round gate would run `[commands] round_remote` first, so does it, holding''',
        '''  command's; where a round gate would run `[commands] round_remote` first, so does it, when it
      pays, holding''')
    p.write_text(t)
    EOF
    sed -n 186,212p docs/CONTRIBUTING.md; sed -n 64,84p .sdlc/SDLC.md; sed -n 8,30p .sdlc/config.toml
Exit: 0
Output:
    # gate mirror the clone's `git config gate.mirror` names: the lint, the format check and pytest
    # there, across four shards, and the validates here, holding one agent slot while it waits. With
    # no mirror set, or a remote that can't run, it exits 75 (tests/remote_gate.py) and the factory
    # runs its local command here, on a gate's share: `round_remote` falls back to `round_check`.
    round_check = "./check.sh --round"
    round_remote = "./check.sh --round --remote"
    # A landing's gate, tried first on the mirror (572): the whole of pytest there, nothing left out;
    # on its 75, `check` here. No `land_rest`: a round attempt may have run most of the suite on Linux
    # alone. With the landing's gate remote too, nothing runs the whole suite on macOS before a change
    # lands, unless a remote can't run.
    land_remote = "./check.sh --remote"
    # A bisected prefix of a landing train whose tip's gate was red: the tests that failed there,
    # when the red record names them, else the whole check (tests/failed_gate.py). Its pass only
    # settles the bisect: the tip, and whatever lands, is still gated by `check` or `land_remote`.
    bisect_check = "./check.sh --failed"
    # The same bisect, tried first on the mirror (572): the failed ids alone there, read from the red
    # record here, else the whole of pytest there; on its 75, `bisect_check` here.
    bisect_remote = "./check.sh --failed --remote"

    [docs]

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, old, new):
        p = Path(path)
        t = p.read_text()
        assert t.count(old) == 1, (path, old)
        p.write_text(t.replace(old, new))
    edit("docs/CONTRIBUTING.md", '''record says which remote decided an attempt on its `Remote:` line, and nothing runs the whole suite
    on macOS before a change lands unless a remote can't run.
    ''', '''record says which remote decided an attempt on its `Remote:` line, and nothing runs the whole suite
    on macOS before a change lands unless a remote can't run.

    Each remote runs first only when it pays (575). After a verdict of 0 or 1, `remote_gate.py`
    prints `SDLC-REMOTE-CHECK: <seconds>`, the longest job's span over its gate steps, and the factory
    keeps the remote's overhead, its whole time less that, beside each local gate's own time in the
    machine history. Where a step's local time is under twice its remote's overhead, the local
    command runs here instead, the attempt saying `Weighed: … so here`; with fewer than five of either
    figure, the remote runs first. This repo's gates run minutes against a minute or so of overhead,
    so they stay remote, each attempt saying `Weighed: … so remote` once the figures exist.
    ''')
    edit(".sdlc/SDLC.md", '''A gate record's `Remote:` line names the remote that decided an attempt. So nothing runs the
    whole suite on macOS before a change lands unless a remote can't run.''', '''A gate record's `Remote:` line names the remote that decided an attempt. So nothing runs the
    whole suite on macOS before a change lands unless a remote can't run. Each remote runs first only
    when it pays (575): a step whose own past runs here in under twice its remote's measured overhead
    runs here instead. These gates run minutes against about a minute of overhead, so all stay
    remote.''')
    edit(".sdlc/config.toml", '''# (tests/round_gate.py). Each `*_remote` below is tried first, on GitHub Actions on the private''',
         '''# (tests/round_gate.py). Each `*_remote` below is tried first when it pays (575: not when the
    # step's own past runs here in under twice the remote's measured overhead), on GitHub Actions on the private''')
    EOF
    sed -n 8,16p .sdlc/config.toml
Exit: 0
Output:
    # A factory build round's gate: the same steps, leaving out the slow scratch-repo tests of
    # test_train.py, test_land.py and test_retro.py unless the round touches their code
    # (tests/round_gate.py). Each `*_remote` below is tried first when it pays (575: not when the
    # step's own past runs here in under twice the remote's measured overhead), on GitHub Actions on the private
    # gate mirror the clone's `git config gate.mirror` names: the lint, the format check and pytest
    # there, across four shards, and the validates here, holding one agent slot while it waits. With
    # no mirror set, or a remote that can't run, it exits 75 (tests/remote_gate.py) and the factory
    # runs its local command here, on a gate's share: `round_remote` falls back to `round_check`.
    round_check = "./check.sh --round"

### Call 57

Command:
    sed -n 12,17p .sdlc/config.toml
Exit: 0
Output:
    # the private gate mirror the clone's `git config gate.mirror` names: the lint, the format check
    # and pytest there, across four shards, and the validates here, holding one agent slot while it
    # waits. With
    # no mirror set, or a remote that can't run, it exits 75 (tests/remote_gate.py) and the factory
    # runs its local command here, on a gate's share: `round_remote` falls back to `round_check`.
    round_check = "./check.sh --round"

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, old, new):
        p = Path(path)
        t = p.read_text()
        assert t.count(old) == 1, (path, old)
        p.write_text(t.replace(old, new))
    edit("tests/remote_gate.py", '''The factory's gate record names the remote that decided an attempt on its `Remote: <key>` line
    (`round_remote`, `land_remote` or `bisect_remote`), and none where the local command did.
    ''', '''The factory's gate record names the remote that decided an attempt on its `Remote: <key>` line
    (`round_remote`, `land_remote` or `bisect_remote`), and none where the local command did.

    After a verdict of 0 or 1 it prints `SDLC-REMOTE-CHECK: <seconds>` once, before the verdict's own
    lines (`check_seconds()`): the longest job's span over its gate steps, which only the run's jobs
    know. The factory subtracts it from the remote's whole time to learn its overhead, and runs each
    remote first only when it pays: a step whose own past runs here in under twice that overhead runs
    here instead (575). Never on 75, nor when a step's time is missing.
    ''')
    edit("plugins/factory/scripts/factory.py", '''    `SLOT_WAIT` exits 1 (R12). Where a
        round gate would run `round_check` and the base branch names `round_remote`, that runs first
        (`_remote_check()`, 571), and runs alone but on its clean `REMOTE_FALLBACK_EXIT`."""''', '''    `SLOT_WAIT` exits 1 (R12). Where a
        round gate would run `round_check` and the base branch names `round_remote`, that runs first
        when it pays (`remote_pays()` by `check`'s own figure, 575 R9, said on stderr once weighed)
        (`_remote_check()`, 571), and runs alone but on its clean `REMOTE_FALLBACK_EXIT`."""''')
    edit("plugins/factory/scripts/factory.py", '''    `round_remote` (`REMOTE_PAIRS`, 572), the 75 falling back to the local key's command; an
        attempt a remote decided ends its lines before `Build:` with `Remote: <key>`, and the output
        names it as `remote`.''', '''    `round_remote` (`REMOTE_PAIRS`, 572), the 75 falling back to the local key's command; an
        attempt a remote decided ends its lines before `Build:` with `Remote: <key>`, and the output
        names it as `remote`. Each remote runs first only when it pays (575, `remote_pays()`): a step
        whose local figure is under `REMOTE_PAYS` times its remote's overhead runs its local command
        here at once on a gate's share, and an attempt weighed with both figures says how in a
        `Weighed:` line before where `Remote:` stands (the output's `weighed`), with a `why` when kept
        here.''')
    EOF
    grep -n "SLOT_WAIT. exits 1 (R12)" plugins/factory/scripts/factory.py
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 18, in <module>
      File "<stdin>", line 5, in edit
    AssertionError: ('plugins/factory/scripts/factory.py', '    `SLOT_WAIT` exits 1 (R12). Where a\n    round gate would run `round_check` and the base branch names `round_remote`, that runs first\n    (`_remote_check()`, 571), and runs alone b
    6948:    `busy:` line on stderr (222 R14). A wait for a slot past `SLOT_WAIT` exits 1 (R12). Where a

### Call 59

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, old, new):
        p = Path(path)
        t = p.read_text()
        assert t.count(old) == 1, (path, old)
        p.write_text(t.replace(old, new))
    edit("plugins/factory/scripts/factory.py", '''    round gate would run `round_check` and the base branch names `round_remote`, that runs first
        (`_remote_check()`, 571), and runs alone but on its clean `REMOTE_FALLBACK_EXIT`."""''', '''    round gate would run `round_check` and the base branch names `round_remote`, that runs first
        (`_remote_check()`, 571), and runs alone but on its clean `REMOTE_FALLBACK_EXIT`; only when it
        pays, by `check`'s own figure (`remote_pays()`, 575 R9), said on stderr once weighed."""''')
    edit("plugins/factory/scripts/factory.py", '''    `round_remote` (`REMOTE_PAIRS`, 572), the 75 falling back to the local key's command; an
        attempt a remote decided ends its lines before `Build:` with `Remote: <key>`, and the output
        names it as `remote`.''', '''    `round_remote` (`REMOTE_PAIRS`, 572), the 75 falling back to the local key's command; an
        attempt a remote decided ends its lines before `Build:` with `Remote: <key>`, and the output
        names it as `remote`. Each remote runs first only when it pays (575, `remote_pays()`): a step
        whose local figure is under `REMOTE_PAYS` times its remote's overhead runs its local command
        here at once on a gate's share, and an attempt weighed with both figures says how in a
        `Weighed:` line before where `Remote:` stands (the output's `weighed`), with a `why` when kept
        here.''')
    EOF
    git diff --stat
Exit: 0
Output:
     .sdlc/SDLC.md                           |   5 +-
     .sdlc/config.toml                       |  12 +-
     docs/CONTRIBUTING.md                    |   8 +
     docs/REFERENCE.md                       |  25 ++-
     plugins/factory/README.md               |  24 ++-
     plugins/factory/scripts/factory.py      | 179 +++++++++++++++++--
     plugins/factory/scripts/machine_pool.py |  21 ++-
     tests/remote_gate.py                    |  31 ++++
     tests/test_factory_gate.py              | 295 ++++++++++++++++++++++++++++++++
     tests/test_machine.py                   | 129 ++++++++++++++
     tests/test_remote_gate.py               |  52 ++++++
     11 files changed, 742 insertions(+), 39 deletions(-)

### Call 60

Command:
    grep -n '"bisect_remote"' scripts/*.py plugins/factory/scripts/*.py | head; git diff --quiet "$(git merge-base HEAD main)" -- scripts defaults && echo sdlc-untouched
Exit: 0
Output:
    scripts/sdlc.py:287:        "bisect_remote": None,
    plugins/factory/scripts/factory.py:7058:    "bisect": ("bisect_remote", "bisect_check"),
    sdlc-untouched

### Call 61

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -15
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

    options:
      -h, --help   show this help message and exit
      --shipping   a step of /sdlc:ship: mark the change as being shipped, for the
                   board
      --base BASE  the commit the change's own work sits on, given to the checks
                   as SDLC_BASE; an ancestor of HEAD, else refused (default: the
                   merge base)

### Call 62

Command:
    uv run --quiet --script scripts/sdlc.py accept 575
Exit: 0
Output:
        },
        {
          "name": "The docs say when a remote pays",
          "command": "test \"$(grep -c 'first when it pays; exit 75' docs/REFERENCE.md)\" = 3 && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'runs first wherever `round_check` would when it pays' && tr -s '[:space:]' ' ' < docs/REFEREN
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "e142f00b6607f12a015c741f98d30ff4ebe22774",
      "problems": [],
      "warnings": []
    }

### Call 63

Command:
    git grep -n "Reused:.*Remote:\|Remote:.*Build:\|SDLC-PROBE:\|SDLC-BUSY-\b" -- docs README.md plugins/factory/README.md AGENTS.md | cut -c1-200; echo ---; git grep -n "machine history\|MACHINE_HISTORY\|step, level" -- docs README.md plugins/factory/README.md AGENTS.md | cut -c1-200
Exit: 0
Output:
    AGENTS.md:413:`land-check`'s `[land] probe`, whose `SDLC-PROBE:` line is a signal alone. Every child gets
    docs/REFERENCE.md:695:SDLC-BUSY-RESOURCE: staging database
    docs/REFERENCE.md:696:SDLC-BUSY-HOLDER: 219-other-change
    docs/REFERENCE.md:697:SDLC-BUSY-UNTIL: 2026-11-21T15:30:00Z     (a UTC time, or whole minutes from now: 10)
    docs/REFERENCE.md:3009:On exit 0 its last non-empty line is read: `SDLC-PROBE: pass` is no signal, and
    docs/REFERENCE.md:3010:`SDLC-PROBE: refuse: <reason>` is a `probe` signal quoting the host's reason; a non-zero exit, a
    plugins/factory/README.md:204:  quoted, within 60 seconds, and reads its last line on exit 0: `SDLC-PROBE: pass` is no signal,
    plugins/factory/README.md:205:  `SDLC-PROBE: refuse: <reason>` a signal in your words (`Host's probe:` under the change), and
    plugins/factory/README.md:663:  base branch, and have the check exit with that code, printing any of `SDLC-BUSY-RESOURCE:`,
    plugins/factory/README.md:664:  `SDLC-BUSY-HOLDER:` and `SDLC-BUSY-UNTIL:` (a UTC time, `YYYY-MM-DDTHH:MM:SSZ`, or whole
    plugins/factory/README.md:1434:                                           # SDLC-BUSY-UNTIL (1-1440)
    plugins/factory/README.md:1465:                                           # prints SDLC-PROBE: pass or SDLC-PROBE: refuse: <why>
    ---
    docs/CONTRIBUTING.md:216:machine history. Where a step's local time is under twice its remote's overhead, the local
    docs/REFERENCE.md:801:check, a landing's `check`, a bisect, `factory.py check`), in the machine history in the git
    plugins/factory/README.md:409:  machine history by step, level and scope, is under `REMOTE_PAYS` (2) times its remote key's

### Call 64

Command:
    sed -n 1425,1470p plugins/factory/README.md; git grep -n "sdlc-factory-machine-history\|history row\|its history" -- plugins/factory/README.md docs/REFERENCE.md | cut -c1-220
Exit: 0
Output:
    # builder = "high"                         # keys: every role, autopilot-planner, intent-writer,
    # sensitive-builder = "xhigh"              # sensitive-builder (a Tier 2 on [review] sensitive)
    # fable = "high"                           # and fable (any session on Fable)

    [land]                                     # /sdlc-factory:land, read from the base branch
    auto = true                                # a batch with no risk signal lands without asking
    batch = 5                                  # the most changes one landing takes
    moves = 3                                  # the most times a landing follows the base branch
    behind = 20                                # commits behind the base branch before land-check
                                               # signals a change (`behind`)
    # probe = "sh scripts/can-land.sh {checkout} {base}"  # your check of each change before the
                                               # question, run from the base branch's tree; it
                                               # prints SDLC-PROBE: pass or SDLC-PROBE: refuse: <why>

    [autopilot]                                # /sdlc-factory:autopilot, read from the base branch
    # enabled = true                           # off until set: autopilot refuses to begin
    parallel = 3                               # the most changes taking a step at once
    wait = 30                                  # minutes a batch waits for a nearly ready change
    docs/REFERENCE.md:622:`sdlc-factory-machine-history.jsonl` in the git common dir (so does a shorter `accept` or
    plugins/factory/README.md:481:  `sdlc-factory-machine-history.jsonl` in the git common dir, by step and level (a round's gate

### Call 65

Command:
    sed -n 618,632p docs/REFERENCE.md; sed -n 476,492p plugins/factory/README.md
Exit: 0
Output:
    the bound, and no key is added. Each reading also records memory wanted and has, in bytes, for
    the board and `status` alone: nothing waits on them, since a step waits on memory only while the
    kernel reports pressure. A step admitted by fit is still told its fixed weight's share in
      slots, printing `NNN-slug: waiting for memory (the machine reports memory pressure)` once, on the
      same `SLOT_WAIT` clock, which `Waited:` counts: past it, a build round's gate parks on `memory`
      and a landing's stops the train naming memory. A machine with no reading never waits.
      Those weights are the ceiling and the fallback; a step is admitted by **measured fit** where it
      can be. Every measured block appends the cores it used (its CPU seconds over its wall seconds) to
      `sdlc-factory-machine-history.jsonl` in the git common dir, by step and level (a round's gate
      and a landing's apart, and an agent's commands by size, a `suite` that runs the whole suite apart
      from a `small` one, `command_kind()`), whether or not the change has a `runs/`; a block that held under 2
      seconds (a command that never started, an instant failure) adds none, so it can't pull its
      step's measure down, but for an `accept` or `precheck` whose every check ran and gave an exit,
      passed or failed, so a host's quick checks are admitted by what they use. A step whose step and
      level have
      5 runs there, on a machine that gives a CPU reading (the load average, and on Linux CPU pressure
      from `/proc/pressure/cpu` as a veto), takes only the slots the 90th percentile of its last 20
      runs needs, never more than its fixed weight, and starts once that many cores fit under the
      usable cores beside what the other live steps use (the larger of the load and the cores their
      holds declare). Otherwise it waits on the same `SLOT_WAIT` clock, printing `NNN-slug: waiting

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, old, new):
        p = Path(path)
        t = p.read_text()
        assert t.count(old) == 1, (path, old)
        p.write_text(t.replace(old, new))
    edit("plugins/factory/README.md", '''  from a `small` one, `command_kind()`), whether or not the change has a `runs/`; a block that held under 2''',
    '''  from a `small` one, `command_kind()`), whether or not the change has a `runs/` (a gate's or
      `check`'s row also keeps its command's own `seconds` and its `scope`, and a remote's its `remote`
      key and `overhead`, which fit never reads: 575, above); a block that held under 2''')
    edit("docs/REFERENCE.md", '''`sdlc-factory-machine-history.jsonl` in the git common dir (so does a shorter `accept` or
    `precheck` whose every check ran and gave an exit), and a step''', '''`sdlc-factory-machine-history.jsonl` in the git common dir (so does a shorter `accept` or
    `precheck` whose every check ran and gave an exit; a gate's row also keeps its command's own
    seconds and scope, and a remote's its overhead, which decide only where a remote runs), and a step''')
    EOF
    uv run --group dev pytest -q tests/test_modules.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_skills.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 99%]
    .                                                                        [100%]
    865 passed in 41.12s

### Call 67

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/575-remote-runs-when-it-pays/plan.md")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''`measured_overhead()`, `remote_overhead()` (R6's rule on one run) and `remote_pays()`, which
      `_gate_step()` and `cmd_check()` call once before their remote.''', '''`measured_overhead()`, `remote_overhead()` (R6's rule on one run), `remote_pays()`, which
      `_gate_step()` and `cmd_check()` call once before their remote, and `weighed_text()`, the
      line's text both write; two small helpers, `_history_figure()` (a finite number of 0 or more)
      and `_nearest_rank()`, shared by the two readers.''')
    rep('''- Docs (R12): `docs/REFERENCE.md` (the three key comments, `commands.round_remote`'s paragraph,
      the landing's remotes, the `SDLC-REMOTE-CHECK:` contract),''', '''- Docs (R12): `docs/REFERENCE.md` (the three key comments, `commands.round_remote`'s paragraph,
      the landing's remotes, the `SDLC-REMOTE-CHECK:` contract, and measured fit's description of the
      history file, which now names the new fields),''')
    rep('''- R5 `test_a_gate_row_records_its_seconds_and_scope`, `test_fit_admission_ignores_the_new_fields`.
    - R6 `test_a_remote_run_records_its_overhead`, `test_no_overhead_from_a_75_a_timeout_or_a_bad_line`.''',
    '''- R5 `test_a_gate_row_records_its_seconds_and_scope`, `test_fit_admission_ignores_the_new_fields`,
      and `test_the_history_trims_by_scope` for the trim key.
    - R6 `test_a_remote_run_records_its_overhead`, `test_no_overhead_from_a_75_a_timeout_or_a_bad_line`,
      and the pure `test_the_overhead_figure_is_the_median_of_its_own_key`.''')
    p.write_text(t)
    EOF
    grep -n "README" .sdlc/work/575-remote-runs-when-it-pays/plan.md
Exit: 0
Output:
    41:  history file, which now names the new fields), `plugins/factory/README.md`,

### Call 68

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    488 files already formatted

### Call 69

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 575 2>&1 | tail -30
Exit: 0
Output:
    tests/test_suite_shape.py:57: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
      test_factory_gate.py: test_too_few_figures_run_the_remote_as_today: monkeypatch
    assert ['test_factor... monkeypatch'] == []

      Left contains one more item: 'test_factory_gate.py: test_too_few_figures_run_the_remote_as_today: monkeypatch'

      Full diff:
      - []
      + [
      +     'test_factory_gate.py: test_too_few_figures_run_the_remote_as_today: '
      +     'monkeypatch',
      + ]
    1 failed, 1954 passed, 120 skipped in 290.39s (0:04:50)
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
    Remote gate red (red at gate (1): pytest): run 51798002509

### Call 70

Command:
    grep -n "def test_too_few_figures_run_the_remote_as_today" tests/test_factory_gate.py
Exit: 0
Output:
    2939:def test_too_few_figures_run_the_remote_as_today(tmp_path, capfd, monkeypatch, short) -> None:

### Call 71

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py tests/test_factory_gate.py -k "suite_shape or too_few_figures" 2>&1 | tail -2
Exit: 0
Output:
    .........                                                                [100%]
    9 passed, 227 deselected in 1.93s

### Call 72

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 575 2>&1 | tail -12
Exit: 0
Output:
    Plugin directory checks for <path-to-clone>/.claude/worktrees/575-remote-runs-when-it-pays/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 73

Command:
    tail -1 "$(git rev-parse --git-common-dir)"/sdlc-factory-records.jsonl 2>/dev/null | cut -c1-400; ls "$(git rev-parse --git-common-dir)" | grep -i "record\|ledger" | head; tail -2 "$(git rev-parse --git-common-dir)"/sdlc-factory-machine-history.jsonl
Exit: 0
Output:
    {"change": "575-remote-runs-when-it-pays", "check": "PASS", "exit": "0", "command": "./check.sh --round --remote", "scope": "round", "changed": "2bf5073575e1e83cd4d73e18a6cb9fac809119b33cadc85cdadf43c53492ef87", "tree": "f9dd11a4a52ea48822c
    sdlc-factory-records.jsonl
    sdlc-factory-records.lock
    {"step": "remote-gate", "level": "normal", "cores": 0.004, "at": "2026-12-25T14:28:17Z"}
    {"step": "command", "level": "normal", "size": "suite", "cores": 0.004, "at": "2026-12-25T14:28:17Z"}

## Run 2

Session: 00af70b3-7ad2-4ead-bca4-cdcb2c8c8518
Task: mend
Replaced: abcfed8ccbe2e8fb

### Call 1

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py tests/test_machine.py tests/test_remote_gate.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [  7%]
    ........................................................................ [ 14%]
    ........................................................................ [ 21%]
    ........................................................................ [ 28%]
    ........................................................................ [ 35%]
    ........................................................................ [ 42%]
    ........................................................................ [ 49%]
    ........................................................................ [ 56%]
    ........................................................................ [ 63%]
    ........................................................................ [ 70%]
    ........................................................................ [ 77%]
    ........................................................................ [ 84%]
    ........................................................................ [ 91%]
    ........................................................................ [ 98%]
    ............                                                             [100%]
    1020 passed in 174.04s (0:02:54)

### Call 2

Command:
    uv run --group dev pytest -q tests/test_modules.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_skills.py tests/test_suite_shape.py
Exit: 0
Output:
    ........................................................................ [  8%]
    ........................................................................ [ 16%]
    ........................................................................ [ 24%]
    ........................................................................ [ 33%]
    ........................................................................ [ 41%]
    ........................................................................ [ 49%]
    ........................................................................ [ 57%]
    ........................................................................ [ 66%]
    ........................................................................ [ 74%]
    ........................................................................ [ 82%]
    ........................................................................ [ 90%]
    ........................................................................ [ 99%]
    .......                                                                  [100%]
    871 passed in 42.34s

### Call 3

Command:
    git grep -n "round_remote\|land_remote\|bisect_remote" -- docs README.md plugins/factory/README.md .sdlc/SDLC.md .sdlc/config.toml AGENTS.md
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 4

Command:
    git grep -n "machine history\|MACHINE_HISTORY\|machine-history" -- docs README.md plugins/factory/README.md AGENTS.md
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 5

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --quiet --script scripts/sdlc.py accept 575
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 6

Command:
    git grep -n "round_remote\|land_remote\|bisect_remote" -- docs README.md plugins/factory/README.md .sdlc/SDLC.md .sdlc/config.toml AGENTS.md
Exit: 0
Output:
    docs/REFERENCE.md:2739:`land_remote`'s, the full attempts a `land_remote` decided (their `Remote: land_remote` line,
    docs/REFERENCE.md:2742:`bisect_remote` counts in none); `saved_s`, an `estimate`: `reused` times
    docs/REFERENCE.md:3034:that covered the change: `full` (`check` ran on its own stacked commit, or `commands.land_remote`
    docs/REFERENCE.md:3035:passed in its place, its attempt `Remote: land_remote`: `gate=` says what ran, never where),
    docs/REFERENCE.md:3215:build round, `round_check` when set, `round_remote` first when set too) from the base branch's
    docs/REFERENCE.md:3217:before its review, and `check` on every change a landing gates (`land_remote` first when set),
    docs/REFERENCE.md:3323:`[commands] round_remote`, a landing's `land_remote` and a bisect's `bisect_remote` a
    plugins/factory/README.md:365:  round_remote` beside `round_check`, that round check run elsewhere runs first when it pays (below),
    plugins/factory/README.md:370:  decided ends its lines before `Build:` with `Remote: round_remote` (`Remote: land_remote` and
    plugins/factory/README.md:371:  `Remote: bisect_remote` at a landing, below); a fallback's has none. Each round attempt
    plugins/factory/README.md:384:  `round_remote` first, so does it when it pays by `check`'s own time (saying so on stderr), one
    plugins/factory/README.md:387:  `round_remote`, with its `Changed:` digest, voided too by a new `round_remote`, and on its clean
    plugins/factory/README.md:394:  on `round_remote`), the base
    plugins/factory/README.md:397:  land_remote` on the base branch, a landing gate that would run `check` in full (no reuse, no
    plugins/factory/README.md:400:  gate's share; a `land_remote` pass covers the train as a `check` pass does, and lands
    plugins/factory/README.md:405:  `Bisects:` line naming that red from the change folders; with `[commands] bisect_remote` beside
    plugins/factory/README.md:407:  here, as `land_remote`'s does to `check`. A remote runs first only when it pays (575): where
    plugins/factory/README.md:418:  `land_remote`). The loop
    plugins/factory/README.md:641:  `shots` row, a remote gate (`round_remote`, `land_remote`, `bisect_remote`) a `remote-gate`
    plugins/factory/README.md:692:  command's; where a round gate would run `[commands] round_remote` first, so does it, when it

### Call 7

Command:
    git grep -n "machine history\|MACHINE_HISTORY\|machine-history" -- docs README.md plugins/factory/README.md AGENTS.md
Exit: 0
Output:
    docs/CONTRIBUTING.md:216:machine history. Where a step's local time is under twice its remote's overhead, the local
    docs/REFERENCE.md:622:`sdlc-factory-machine-history.jsonl` in the git common dir (so does a shorter `accept` or
    docs/REFERENCE.md:802:check, a landing's `check`, a bisect, `factory.py check`), in the machine history in the git
    plugins/factory/README.md:409:  machine history by step, level and scope, is under `REMOTE_PAYS` (2) times its remote key's
    plugins/factory/README.md:481:  `sdlc-factory-machine-history.jsonl` in the git common dir, by step and level (a round's gate

### Call 8

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --quiet --script scripts/sdlc.py accept 575
Exit: 0
Output:
        },
        {
          "name": "The docs say when a remote pays",
          "command": "test \"$(grep -c 'first when it pays; exit 75' docs/REFERENCE.md)\" = 3 && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'runs first wherever `round_check` would when it pays' && tr -s '[:space:]' ' ' < docs/REFEREN
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "e142f00b6607f12a015c741f98d30ff4ebe22774",
      "problems": [],
      "warnings": []
    }

### Call 9

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 575
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/575-remote-runs-when-it-pays/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

