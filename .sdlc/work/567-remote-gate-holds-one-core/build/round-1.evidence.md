# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c3045ea8-b5d9-432c-ae00-efe9a57a8a5b
Task: build

### Call 1

Command:
    ls .sdlc/work/567-remote-gate-holds-one-core && cat .sdlc/work/567-remote-gate-holds-one-core/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `uv run --quiet --script scripts/sdlc.py drift`: reports nothing (`commands.round_remote` is
      recorded).
    - `uv run --quiet --script scripts/sdlc.py config`: `commands.round_check` is
      `./check.sh --round` and `commands.round_remote` is `./check.sh --round --remote`.
    - `checks.md`, run through `factory.py accept` at landing: *This repo's round gate runs remote
      first* and *The docs name round_remote* exit 0.
    - The person's, since each spends the mirror's runner minutes (`.sdlc/SDLC.md`, *Checks only a
      person runs*):
      1. With `gate.mirror` set, start a factory round on a change. While its gate waits on the
         mirror, `sdlc.py status` (or the board's band) shows that change holding one agent slot, and
         a second change's gate starts beside it without `waiting for cores`.
      2. With `gate.mirror` unset (`git config --unset gate.mirror`, then set it again), a round
         gate's record shows the helper's couldn't-run line followed by the local `--round` run's
         output. Its `Command:` is `./check.sh --round`, and while it ran the band showed a gate's
         share.

    ?? .sdlc/work/567-remote-gate-holds-one-core/
    c87d4217 File 2026-12-25-15
    10420a6b Close 565-remote-round-gate
    97f27ac7 Run the build-round gate on GitHub Actions, off this machine

### Call 2

Command:
    ls -R .sdlc/work/567-remote-gate-holds-one-core/runs; cat .sdlc/work/567-remote-gate-holds-one-core/runs/* 2>/dev/null | head -50; echo $SDLC_CPUS; cat .sdlc/config.toml
Exit: 0
Output:
    # already in retro's own metrics.
    evidence = ["uv run --quiet --script .sdlc/evidence.py"]
    # Function-level hotspots for the architecture pass: each top-level function in the scripts
    # `function-heat.py`'s `FILES` lists, with the commits since the last retrospective that rewrote
    # some of it and its size, read from the base branch. Then comment health for the Quality pillar,
    # Cost its guardrail: each script's comment density and the files outside 0.10-0.40, docstring
    # coverage of long and hot functions, the share of comments that narrate their line, and
    # comments' share of the scripts' bytes.
    indicators = [
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
    ]
    # Per-test run times for the pruning pass: the suite run once, scheduled as the gate runs it, its
    # JUnit report printed alone on stdout. The report goes to a temp file, so the tree stays clean for
    # `retro-commit`; pytest's own output goes to /dev/null, and `;` lets a red suite still print its
    # times.
    test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --dist worksteal --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    test_paths = ["tests/"]

### Call 3

Command:
    wc -l plugins/factory/scripts/*.py scripts/run_records.py check.sh tests/remote_gate.py tests/test_factory_gate.py tests/test_round_gate.py tests/test_remote_gate.py tests/test_train.py && grep -n "def _gate_step\|def _round_command\|def _patch_command\|def _run_check\|def _base_command\|def cmd_gate\|ROUND_ENV\|def machine_share\|def _landing_hashes\|def busy_of\|def _git_forget\|GATE_TIMEOUT =\|COMMAND_BUSY_EXIT" plugins/factory/scripts/factory.py | head -60
Exit: 75
Output:
    567-remote-gate-holds-one-core: the machine's slots stayed short for 303.9s, so the command didn't run

### Call 4

Command:
    grep -n "def _gate_step\|def _round_command\|def _patch_command\|def _run_check\|def _base_command\|def cmd_gate\|ROUND_ENV\|def machine_share\|def _landing_hashes\|def busy_of\|def _git_forget\|GATE_TIMEOUT =\|COMMAND_BUSY_EXIT" plugins/factory/scripts/factory.py | head -60
Exit: 75
Output:
    567-remote-gate-holds-one-core: the machine's slots stayed short for 303.6s, so the command didn't run

### Call 5

Command:
    echo hi
Exit: 0
Output:
    hi

### Call 6

Command:
    grep -n "def _gate_step\|def _round_command\|def _patch_command\|def _run_check\|def _base_command\|def cmd_gate\|^ROUND_ENV\|def machine_share\|def _landing_hashes\|def busy_of\|def _git_forget\|^GATE_TIMEOUT\|^COMMAND_BUSY_EXIT" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:514:GATE_TIMEOUT = 30 * 60
    plugins/factory/scripts/factory.py:524:ROUND_ENV = ("SDLC_CHANGED", "SDLC_FORK")
    plugins/factory/scripts/factory.py:795:def _git_forget() -> None:
    plugins/factory/scripts/factory.py:1638:def _base_command(root: Path, base: str, key: str) -> str | None:
    plugins/factory/scripts/factory.py:1679:def _round_command(root: Path, base: str, check: str) -> tuple[str, str, str | None, dict | None]:
    plugins/factory/scripts/factory.py:1701:def _patch_command(
    plugins/factory/scripts/factory.py:5261:def _landing_hashes(root: Path, base: str) -> dict[str, str]:
    plugins/factory/scripts/factory.py:6661:def _run_check(
    plugins/factory/scripts/factory.py:6779:def _gate_step(root: Path, ident: str, land: bool, build: bool, patch: bool = False) -> int:
    plugins/factory/scripts/factory.py:6988:def cmd_gate(
    plugins/factory/scripts/factory.py:8818:COMMAND_BUSY_EXIT = 75
    plugins/factory/scripts/machine_pool.py:797:def machine_share(weight: int, slots: int) -> int:
    plugins/factory/scripts/parking.py:115:def busy_of(code: int | None, output: str, cfg: dict, root: Path | None = None) -> dict | None:

### Call 7

Command:
    grep -n "^def \|^@pytest\|round_check" tests/test_factory_gate.py | head -150; wc -l tests/test_factory_gate.py
Exit: 0
Output:
    1512:def test_a_failed_reading_is_none(monkeypatch) -> None:
    1525:@pytest.mark.real_memory
    1526:@pytest.mark.skipif(
    1530:def test_this_machine_reads_without_an_error() -> None:
    1537:@pytest.mark.portable
    1538:def test_a_test_never_reads_this_machines_memory() -> None:
    1545:@pytest.mark.real_memory
    1546:@pytest.mark.portable
    1547:def test_the_variable_turns_the_reading_off(monkeypatch) -> None:
    1629:@pytest.mark.portable
    1630:@pytest.mark.parametrize(("system", "texts", "figures"), FIGURE_SAMPLES)
    1631:def test_memory_figures_parse_each_platforms_text(system, texts, figures) -> None:
    1643:@pytest.mark.real_memory
    1644:@pytest.mark.portable
    1645:def test_memory_figures_never_fail_a_reading(monkeypatch) -> None:
    1680:@pytest.mark.real_memory
    1681:@pytest.mark.portable
    1682:def test_this_machine_gives_memory_figures() -> None:
    1705:def test_a_child_gate_never_reads_memory_in_the_suite(tmp_path) -> None:
        1726 tests/test_factory_gate.py

### Call 8

Command:
    grep -n "^def \|^class \|^[A-Z_]* = " plugins/factory/scripts/machine_pool.py | head -120
Exit: 0
Output:
    722:def _read_cpu() -> dict | None:
    739:def _reserved_cores(where: Path, slots: int) -> float | None:
    767:def _waiting_cores(where: Path, ahead: list[dict]) -> float:
    787:def usable_cores() -> int:
    797:def machine_share(weight: int, slots: int) -> int:
    803:def held_weight() -> int:
    810:def _row_cores(row: object) -> float | None:
    828:def measured_cores(rows: list, step: str, level: str, size: str | None = None) -> float | None:
    850:def fit_weight(cores: float, slots: int, fixed: int) -> int:
    858:def pressure_of(system: str, text: str) -> bool | None:
    889:def memory_pressure() -> bool | None:
    930:def figures_of(system: str, *texts: str) -> dict | None:
    986:def memory_figures() -> dict | None:
    1029:def processes_of(text: str) -> list[dict] | None:
    1049:def memory_split(processes: list[dict], roots: set[int]) -> dict:
    1071:def outside_pressure(reading: dict | None) -> bool:
    1088:def process_list() -> list[dict] | None:
    1106:def _factory_roots(where: Path) -> set[int]:
    1132:def cpu_of(text: str) -> bool | None:
    1145:def cpu_reading() -> dict | None:

### Call 9

Command:
    grep -rn "HOLD_GLOB\|HOLD_NAME" tests/*.py | head -20; grep -n "HOLD_GLOB =\|HOLD_NAME =\|def read_hold\|def step_weight\|GATE_SHARE =\|def slot_range" scripts/run_records.py; grep -n "def _slot_dir\|^SLOT_WAIT\|^HISTORY_MIN_WALL\|^MACHINE_HISTORY\|^SLOT_NAME" plugins/factory/scripts/factory.py
Exit: 0
Output:
    tests/test_machine.py:1204:        common / factory.run_records.HOLD_NAME.format("1-dead"),
    tests/test_machine.py:1753:    glob = shlex.quote(str(_common(root))) + "/" + factory.run_records.HOLD_GLOB
    tests/test_machine.py:2953:    glob = shlex.quote(str(_common(root))) + "/" + factory.run_records.HOLD_GLOB
    tests/test_machine.py:3922:    (where / factory.run_records.HOLD_NAME.format("1-old")).write_text(json.dumps(old))
    tests/test_machine.py:3960:            (where / factory.run_records.HOLD_NAME.format(token)).write_text(json.dumps(hold))
    tests/test_machine.py:4676:    (where / factory.run_records.HOLD_NAME.format("4242-deadbeef")).write_text(json.dumps(hold))
    tests/test_machine.py:4725:            assert (where / factory.run_records.HOLD_NAME.format(token)).is_file(), name
    tests/test_modules.py:1234:             "queue_order()", "take_plan()", "URGENT_AFTER", "HOLD_NAME", "MACHINE_READING",
    tests/test_modules.py:2960:             "TRAIN_LOG", "SUPERVISOR_LEDGER", "CLAUDE_SEEN", "HOLD_NAME", "MACHINE_READING",
    3196:GATE_SHARE = (3, 4)
    3237:def step_weight(kind: str, slots: int) -> int:
    3262:def slot_range(kind: str, slots: int) -> range:
    3366:HOLD_NAME = "sdlc-factory-gate-hold-{}.json"
    3368:HOLD_GLOB = "sdlc-factory-gate-hold-*.json"
    3393:def read_hold(text: str) -> dict | None:
    520:SLOT_WAIT = 2 * GATE_TIMEOUT
    6222:SLOT_NAME = "sdlc-factory-gate-{}.lock"
    6237:def _slot_dir(root: Path) -> Path | None:
    6509:HISTORY_MIN_WALL = 2.0
    6513:MACHINE_HISTORY = "sdlc-factory-machine-history.jsonl"

### Call 10

Command:
    grep -n "^def _gate_config\|^def _on_main\|^def _gate\b\|^def _gate(" -A 22 tests/factory_helpers.py | head -90
Exit: 0
Output:
    311-
    312-def _fixed(root: Path, n: int = 1) -> None:
    313-    """What a fix does to the round's report: added to, so `build_hash()`, over the report and the
    314-    snapshot together, reads the build as a new one."""
    315-    report = root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md"
    316-    report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")
    317-
    318-
    319-# ---------------------------------------------------------------- the step record (088)
    320-
    321-
    322-def _step(root: Path) -> Path:
    323-    return root / ".sdlc" / "work" / NAME / factory.run_records.STEP
    324-
    325-
    326-def _fields(root: Path) -> dict:
    327-    return factory.run_records.read_step(_step(root).read_text(encoding="utf-8"))
    328-
    329-
    330-# ---------------------------------------------------------------- an escalated change sent back

### Call 11

Command:
    grep -rln "_gate_busy\|SLOT_BUSY\|parked.md\|PARKED" tests/ | head; grep -n "def test.*park\|def test.*slot_wait\|SLOT_WAIT" tests/test_park*.py tests/test_gate_queue.py 2>/dev/null | head -30
Exit: 0
Output:
    tests/test_factory_park.py
    tests/test_board.py
    tests/test_stalled.py
    tests/test_modules.py
    tests/test_land.py
    (eval):1: no matches found: tests/test_park*.py

### Call 12

Command:
    grep -n "^def \|SLOT_WAIT\|_park_config\|park\] *\\\\nexit\|exit = 75" tests/test_factory_park.py | head -60
Exit: 0
Output:
    503:def test_park_clear_removes_an_unvouched_record(tmp_path, capsys, monkeypatch) -> None:
    518:def test_start_reports_the_park(tmp_path, capsys, monkeypatch) -> None:
    541:def _readings(monkeypatch, *values) -> list[float]:
    559:def test_no_memory_reading_never_waits(tmp_path, capfd, monkeypatch, reading) -> None:
    572:def test_a_gate_waits_while_memory_is_short(tmp_path, capfd, monkeypatch) -> None:
    597:def test_a_memory_wait_past_its_bound_parks_on_memory(tmp_path, capfd, monkeypatch) -> None:
    598:    """237 R9: a memory wait still under pressure at `SLOT_WAIT` raises `MemoryWaitExpired`, a
    602:    monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
    630:def test_a_landing_gate_past_its_memory_wait_names_memory(tmp_path, capfd, monkeypatch) -> None:
    635:    monkeypatch.setattr(factory, "SLOT_WAIT", 0.2)
    662:def _memory(monkeypatch, pressure, procs=OUTSIDE_PROCS) -> None:
    672:def _sessions(monkeypatch) -> list[list[str]]:
    686:def _agent(root, capsys, task="build", role=None) -> tuple[int, dict]:
    690:def test_agent_parks_under_outside_pressure(tmp_path, capsys, monkeypatch) -> None:
    717:def test_a_re_park_keeps_its_since_and_deadline(tmp_path, capsys, monkeypatch) -> None:
    736:def test_agent_starts_as_today_otherwise(tmp_path, capsys, monkeypatch, case) -> None:
    757:def test_agent_removes_its_own_park_as_a_session_starts(tmp_path, capsys, monkeypatch) -> None:
    772:def test_a_sibling_reviewer_leaves_the_park_and_it_counts_on(tmp_path, capsys, monkeypatch):
    819:def test_agent_never_removes_a_gate_park(tmp_path, capsys, monkeypatch) -> None:
    835:def test_a_gate_that_isnt_busy_leaves_an_agent_park(tmp_path, capsys, monkeypatch) -> None:

### Call 13

Command:
    grep -n "def reusable_gate" -A 60 plugins/factory/scripts/train.py | head -90
Exit: 0
Output:
    1206-    change's own folder, with its `from` and `attempt` and its tree as `tree`; None with none.
    1207-    The newest on the tree that lands decides: an older PASS never overrules it (484 R2 d)."""
    1208-    register, own = factory.INBOX.as_posix(), f"{factory.work_rel(tree)}/{name}/"
    1209-    for origin, path in _round_sources(folder):
    1210-        attempts = (factory.read_gate_file(path) or {"attempts": []})["attempts"]
    1211-        if not any(a["worktree"] for a in attempts) or not factory.vouched(tree, folder, path):
    1212-            continue
    1213-        for i in range(len(attempts), 0, -1):
    1214-            attempt = attempts[i - 1]
    1215-            if not attempt["worktree"]:
    1216-                continue
    1217-            paths = factory._git_z(tree, "diff-tree", "-r", "--name-only", "-z", "--no-renames",
    1218-                                   attempt["worktree"], stacked)  # fmt: skip
    1219-            if paths is None or any(p != register and not p.startswith(own) for p in paths):
    1220-                continue
    1221-            return {**attempt, "from": origin, "attempt": i, "tree": attempt["worktree"]}
    1222-    return None
    1223-
    1224-
    1225-def land_rest_for(tree: Path, base: str, found: dict | None) -> tuple[str, dict] | None:

### Call 14

Command:
    grep -n "reusable_gate\|land_rest" tests/test_train.py | head -40
Exit: 0
Output:
    5154:def test_reusable_gate_refuses(tmp_path, capsys, case) -> None:
    5184:    assert factory.train.reusable_gate(state, tree.name) is None
    5189:def test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict(
    5202:    found = factory.train.reusable_gate(state, tree.name)
    5208:        assert factory.train.reusable_gate(changed, tree.name) is None, key
    5211:    assert factory.train.reusable_gate(state, tree.name) is None, "runs/land-resolved"
    5258:    assert factory.train.reusable_gate(state, bb.name) is None
    5262:    """A host whose base branch names `check`, `round_check` and, with `rest`, `land_rest`."""
    5264:    extra = "" if rest is None else f"land_rest = {json.dumps(rest)}\n"
    5282:def test_a_round_scope_reuse_runs_land_rest(tmp_path, capsys) -> None:
    5284:    changed paths' digest the landing's own list matches, with `land_rest` set: the train names
    5285:    `gate` with `rest`, `gate --land` runs `land_rest` in `check`'s place, told the same paths,
    5286:    its attempt `Scope: land_rest` with a `Reused:` line, the reading says `gate_reused` with what
    5300:    assert f"Command: {rest}\nScope: land_rest\n" in text, text
    5314:    """484 R4: with `land_rest` unset, or the round's `Changed:` digest not the landing's own
    5335:def test_a_red_land_rest_ejects_the_change(tmp_path, capsys) -> None:
    5336:    """484 R4: a red `land_rest` is a red gate, read as one: the change at fault, here the train's
    5360:@pytest.mark.parametrize("ran", ["reused", "land_rest", "check"])
    5363:    makes its landing gate red whatever it would have run (a reused PASS, `land_rest`, or
    5366:    if ran == "land_rest":

### Call 15

Command:
    grep -n "def test_check_remote\|def _check\|def _fake\|remote" tests/test_round_gate.py | head -40; grep -n "^def \|BUDGET\|GATE_TIMEOUT\|runs here instead\|GH_HOST\|args\[:2\]" tests/test_remote_gate.py | head -80
Exit: 0
Output:
    579:    views = [args for _, args in seen if args[:2] == ["run", "view"]]
    589:def test_the_verdict_by_how_the_run_ended() -> None:
    618:def test_a_run_that_never_reaches_its_tests_falls_back(world, capsys, fake_time, how) -> None:
    641:def _log_line(job: str, step: str, text: str) -> str:
    645:def test_a_red_run_ends_with_its_failures(world, capsys, fake_time) -> None:
    682:def test_the_summary_keeps_every_failure_it_can() -> None:
    702:def test_the_redactor_replaces_every_mention() -> None:
    715:def test_output_never_names_the_mirror(world, capsys, fake_time) -> None:
    752:def test_a_spent_budget_cancels_and_falls_back(world, capsys, fake_time) -> None:
    753:    """R14: a run still going when `BUDGET` is spent is cancelled, its ref deleted, and `run`
    758:    assert remote_gate.BUDGET <= fake_time.now - 1000 < remote_gate.BUDGET + 2 * remote_gate.POLL
    763:def test_the_budget_leaves_room_for_the_local_gate() -> None:
    764:    """R14: `BUDGET` and then 15 minutes of local round gate fit in the factory's `GATE_TIMEOUT`,
    765:    and no job of `gate.yml` may run longer than `BUDGET`."""
    766:    assert remote_gate.BUDGET + 15 * 60 <= _factory().GATE_TIMEOUT
    769:        assert 0 < job["timeout-minutes"] * 60 <= remote_gate.BUDGET, name
    775:def _pushed_refs(bare: Path) -> set[str]:
    780:def test_a_signal_cancels_and_removes_the_ref(world, sig) -> None:
    808:def test_stale_own_refs_are_swept_and_no_other(world, capsys, fake_time) -> None:
    836:def test_the_gate_workflow_is_read_only_and_dispatch_only() -> None:

### Call 16

Command:
    grep -n "round_check\|bisect_check" scripts/sdlc.py | head -30; grep -n "round_check\|bisect_check" tests/test_config_resolution.py tests/test_surface.py | head; grep -rn "bisect_check" .sdlc/setup.json | head -3
Exit: 0
Output:
    276:        "round_check": None,
    277:        # What `round_check` leaves out of `check` on the same tree and `SDLC_CHANGED`: a landing
    283:        "bisect_check": None,
    tests/test_config_resolution.py:320:def test_round_check_is_a_commands_key(tmp_path: Path, capsys):
    tests/test_config_resolution.py:321:    """321 R1: `[commands] round_check` is null unset, the string set, and never a warning."""
    tests/test_config_resolution.py:322:    assert sdlc.CONFIG_KEYS["commands"]["round_check"] is None
    tests/test_config_resolution.py:324:    assert out["commands"]["round_check"] is None
    tests/test_config_resolution.py:327:        '[commands]\ncheck = "make check"\nround_check = "make quick"\n', encoding="utf-8"
    tests/test_config_resolution.py:330:    assert code == 0 and out["commands"]["round_check"] == "make quick"
    tests/test_config_resolution.py:331:    assert not [w for w in out["warnings"] if "round_check" in w], out["warnings"]
    tests/test_config_resolution.py:334:def test_bisect_check_is_a_commands_key(tmp_path: Path, capsys):
    tests/test_config_resolution.py:335:    """564 R1: `[commands] bisect_check` is null by default and unset, the string set, and never
    tests/test_config_resolution.py:337:    assert "bisect_check" in sdlc.CONFIG_KEYS["commands"]
    .sdlc/setup.json:9:    "commands.bisect_check",

### Call 17

Command:
    grep -n "def test_every.*key\|reader" tests/test_surface.py | head -20; git grep -n "bisect_check" -- docs README.md plugins/factory/README.md .sdlc/SDLC.md AGENTS.md defaults guide | head -30
Exit: 0
Output:
    406:        assert {("command", "sdlc.py:ship"), ("command", "sdlc.py:status")} <= readers[key], key
    407:    assert ("command", "sdlc.py:close") in readers["metrics.idle_minutes"], "a section handed on"
    408:    assert ("skill", "sdlc:ship") in readers["commands.build"]
    409:    assert ("skill", "sdlc:close") in readers["commands.close_list"]
    412:def test_every_key_has_a_reader() -> None:
    415:    readers = sdlc.retro._key_readers(True)
    417:    assert sorted(k for k in keys if not readers.get(k)) == []
    420:def test_a_key_is_used_when_a_reader_of_it_ran(tmp_path: Path) -> None:
    422:    unused when a reader a record could show didn't; unmeasured, with why, when no reader's use
    554:    """345 R6: a key whose only reader is an idle command takes the idle why, a window's, so the
    560:    readers = {"made.up": {("command", "sdlc.py:mark-spec")}}
    561:    [row] = sdlc.retro._states(items, changes, set(), sdlc.retro._callers(False), readers)
    638:def test_a_key_its_readers_use_is_never_a_retire_candidate(tmp_path: Path, monkeypatch) -> None:
    .sdlc/SDLC.md:77:A red tip's bisected prefixes run `./check.sh --failed`, the landing's `bisect_check`: only the
    docs/CONTRIBUTING.md:146:repo's `[commands] bisect_check` (564): `tests/failed_gate.py` reads the red attempt the factory
    docs/REFERENCE.md:33:bisect_check = "make failed"                # a red landing train's bisected prefixes, told the red
    docs/REFERENCE.md:725:nothing run (`Exit: leak`). `commands.bisect_check`, when you set it beside `check`, narrows a
    docs/REFERENCE.md:2641:apart (a reused gate ran nothing and adds none, and a bisected prefix's `bisect_check` counts in
    plugins/factory/README.md:374:  by prefix; with `[commands] bisect_check` on the base branch, each prefix below the red tip that
    plugins/factory/README.md:378:  the change at fault, its reason naming `bisect_check`; a bisect's pass only settles the bisect,

### Call 18

Command:
    grep -n "def _key_readers" -A 45 scripts/retro.py | head -70
Exit: 0
Output:
    4344-            found.setdefault(key, set()).add(("command", f"sdlc.py:{cmd}"))
    4345-            if read_on.get(key) != "every run":
    4346-                read_on[key] = label
    4347-    names = [f"{s}.{k}" for s, keys in sdlc.CONFIG_KEYS.items() for k in keys]
    4348-    named = re.compile(r"(?<![\w.])(" + "|".join(map(re.escape, names)) + r")(?![\w])")
    4349-    for skill, folder in _skill_dirs(factory):
    4350-        for path in sorted(folder.glob("*.md")):
    4351-            for key in named.findall(path.read_text(encoding="utf-8")):
    4352-                found.setdefault(key, set()).add(("skill", skill))
    4353-    _READERS[cache] = found, read_on
    4354-    return _READERS[cache]
    4355-
    4356-
    4357-def _keys_set(home: Path, ref: str | None) -> set[str] | None:
    4358-    """The `section.key`s the config at `ref` sets itself, read raw, never merged over the
    4359-    defaults; None with no ref to read."""
    4360-    if not ref:
    4361-        return None
    4362-    text = sdlc._git(home, "show", f"{ref}:{sdlc.HOST_DIR}/config.toml")
    4363-    try:

### Call 19

Command:
    grep -rn "round_check\|land_rest\|bisect_check" skills plugins/factory/skills scripts/*.py | grep -v "^scripts/sdlc.py:2[78]" | head -20
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:302:  A red tip is bisected by prefix to the change at fault, by `commands.bisect_check` where set
    plugins/factory/skills/land/SKILL.md:306:  reading says `gate_reused`, or, where the round ran `round_check`, names `gate` with `rest`,
    plugins/factory/skills/land/SKILL.md:307:  and `gate <NNN> --land` runs the base branch's `commands.land_rest`, what the round left out,
    plugins/factory/skills/land/SKILL.md:308:  in `check`'s place (`Scope: land_rest`). The change's commit then says how it was gated,
    plugins/factory/skills/build/SKILL.md:358:   - **`gate`**: the base branch's `commands.round_check`, else its `commands.check`, runs on the
    scripts/run_records.py:2940:# A round check's attempt (321), a landing's run of `land_rest` (484 R10), or a bisected train
    scripts/run_records.py:2941:# prefix's run of `bisect_check` (564 R6): the line after `Command:`; an attempt without it is full.
    scripts/run_records.py:2942:SCOPE_RE = re.compile(r"^Scope: (round|land_rest|bisect)\s*$")
    scripts/run_records.py:3022:    attempt, `land_rest` for a landing's remainder, else `full`), the acceptance checks that ran
    scripts/retro.py:1507:        return [g["kind"]] + (["round_check"] if g["kind"] == "round" == g["scope"] else [])
    scripts/retro.py:1524:    their seconds and slot waits, and `round_check`, the round attempts that ran a round check
    scripts/retro.py:1530:    for kind in ("round", "land", "round_check"):
    scripts/retro.py:1546:        for kind in ("round", "land", "round_check")
    scripts/retro.py:1707:    `check`'s and `land_rest`'s apart, a bisect's in neither (564 R10); `saved_s`, an estimate:
    scripts/retro.py:1708:    `reused` times `check`'s median, plus `rest` times `check`'s less `land_rest`'s, null when a
    scripts/retro.py:1722:    # A bisected prefix's `bisect_check` runs a part of `check`, so it is neither (564 R10).
    scripts/retro.py:1723:    check = [g["seconds"] for g in ran if g["scope"] not in ("land_rest", "bisect")]
    scripts/retro.py:1724:    rest = [g["seconds"] for g in ran if g["scope"] == "land_rest"]
    scripts/retro.py:1742:        "seconds": {"check": _figure(check), "land_rest": _figure(rest)},
    scripts/retro.py:1754:    the share of runs at full depth; the landings with paths no review read; and `round_check`

### Call 20

Command:
    git grep -n "round_check" -- docs README.md plugins/factory/README.md .sdlc/SDLC.md AGENTS.md; git grep -n "SDLC_CPUS" -- docs/REFERENCE.md
Exit: 0
Output:
    docs/REFERENCE.md:708:is it correct, pass or fail. `commands.round_check`, when you set it beside `check`, is the factory
    docs/REFERENCE.md:718:reused and nothing runs, or, where the round ran `round_check`, `commands.land_rest` runs in
    docs/REFERENCE.md:720:your contract that `round_check` and `land_rest` together check what `check` does, on the same tree
    docs/REFERENCE.md:722:`round_check` and `land_rest`, passed on its tree as it lands. Every factory landing gate, a
    docs/REFERENCE.md:2600:and nearest-rank `p85`, and `round_check` the same over the round attempts that ran
    docs/REFERENCE.md:2601:`commands.round_check` (their `Scope: round` line); an attempt from before `Waited:` counts in
    docs/REFERENCE.md:2616:`round_check`, over the landed
    docs/REFERENCE.md:3111:build round, `round_check` when set) from the base branch's `.sdlc/config.toml` on each build
    plugins/factory/README.md:361:  records each attempt in `build/round-<N>.gate.md`. With `[commands] round_check` set beside
    plugins/factory/README.md:371:  naming the round attempt, and nothing runs, or, where that round ran `round_check`, the base
    plugins/factory/README.md:837:branch's `round_check` gates the round's own paths, the run's full-depth reviewers read its diff
    docs/REFERENCE.md:555:### The machine's share: `SDLC_CPUS`
    docs/REFERENCE.md:594:`SDLC_CPUS`, below: its share never shrinks with what it measured.
    docs/REFERENCE.md:599:command such a session runs, and the hand gate's check (`sdlc.py gate`) run with `SDLC_CPUS` set
    docs/REFERENCE.md:607:`SDLC_CPUS` only as the factory's own environment has it), and not ship's commands, a hand
    docs/REFERENCE.md:614:pytest -n "${SDLC_CPUS:-auto}"
    docs/REFERENCE.md:615:make -j"${SDLC_CPUS:-$(nproc)}"
    docs/REFERENCE.md:616:cargo build --jobs "${SDLC_CPUS:-0}"      # or a tool's own --jobs, -j or -n
    docs/REFERENCE.md:1638:was. Its check runs with `SDLC_CPUS`, a gate's share of the machine. Without the factory it takes
    docs/REFERENCE.md:3211:null when the step didn't raise it), its `share` (`SDLC_CPUS`), the `weight` it took, the weight

### Call 21

Command:
    cat .sdlc/factory.toml 2>/dev/null | head -30; git grep -n "USE_STEPS\|remote-gate" -- scripts docs plugins | head; grep -n "round gate off this machine" -A 40 docs/CONTRIBUTING.md | head -60
Exit: 0
Output:
    189-What still runs here: the validates, every landing's `./check.sh` and a bisect's
    190-`./check.sh --failed`, the builder's and reviewers' own commands, acceptance checks and ship by
    191-hand. CI's `check.yml` is unchanged. Nothing the helper prints names the mirror, since a gate
    192-record's tail is committed with the change and reaches the public repo at close.
    193-
    194-To set it up, once per clone (the setting is shared by every worktree and never committed):
    195-
    196-1. **Give the mirror this tree's `gate.yml`.** A dispatch runs the workflow file on the mirror's
    197-   `main`, never the scratch commit's, so the helper falls back while the two differ, saying so;
    198-   a change that edits `gate.yml` gates locally until the copy is updated. To update it, from a
    199-   checkout of the mirror: `cp <path-to-clone>/.github/workflows/gate.yml .github/workflows/ &&
    200-   git commit -am "Update gate.yml" && git push origin main`.
    201-2. **Protect the mirror's `main`:** a branch rule that refuses force pushes and deletions, so the
    202-   workflow every gate runs changes only by that step.
    203-3. **Name the mirror:** `git config gate.mirror <owner>/<name>`, with `gh auth login` done for an
    204-   account that can push to it. The mirror must be a private repo: the scratch commit carries the
    205-   change's uncommitted folder, run records included, and the gate asks GitHub first
    206-   (`gh api repos/<owner>/<name> --jq .private`) and refuses, falling back, a mirror that isn't
    207-   private or that it can't read. Unset it (`git config --unset gate.mirror`) and the round gate
    208-   runs here.

### Call 22

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_config_resolution.py::test_round_remote_is_a_commands_key 2>&1 | tail -5
Exit: 0
Output:
    tests/test_config_resolution.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_config_resolution.py::test_round_remote_is_a_commands_key
    1 failed in 0.71s

### Call 23

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_config_resolution.py::test_round_remote_is_a_commands_key "tests/test_surface.py::test_every_key_has_a_reader" 2>&1 | tail -5; uv run --quiet --script scripts/sdlc.py drift 2>&1 | head -30
Exit: 0
Output:
          "what": "config",
          "where": "commands.round_remote",
          "class": "new",
          "default": null,
          "detail": "new since 2.2.0; docs/REFERENCE.md says what it does"
        }
      ],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/567-remote-gate-holds-one-core/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/567-remote-gate-holds-one-core/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",

### Call 24

Command:
    uv run --quiet --script scripts/sdlc.py record --help 2>&1 | head -20
Exit: 0
Output:
    usage: sdlc.py record [-h] [--created [CREATED ...]] [--gitignore-line]

    options:
      -h, --help            show this help message and exit
      --created [CREATED ...]
                            the paths setup created
      --gitignore-line      setup added .claude/worktrees/ to .gitignore

### Call 25

Command:
    uv run --quiet --script scripts/sdlc.py record >/dev/null && git diff --stat -- .sdlc/setup.json && git diff -- .sdlc/setup.json | head -30 && uv run --quiet --script scripts/sdlc.py drift | python3 -c 'import json,sys; print(json.load(sys.stdin)["report"])'
Exit: 0
Output:
     .sdlc/setup.json | 1 +
     1 file changed, 1 insertion(+)
    diff --git a/.sdlc/setup.json b/.sdlc/setup.json
    index 6b3c843e..a4238dfc 100644
    --- a/.sdlc/setup.json
    +++ b/.sdlc/setup.json
    @@ -17,6 +17,7 @@
         "commands.land_deploy_handover",
         "commands.land_rest",
         "commands.round_check",
    +    "commands.round_remote",
         "commands.scan",
         "commands.worktree_setup",
         "docs.context",
    []

### Call 26

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "remote" 2>&1 | grep -E "^(FAILED|ERROR|[0-9]+ (passed|failed))|Error|assert" | head -40
Exit: 0
Output:
            assert code == 0 and out["verdict"] == "PASS", out
    >       assert "round_remote" in out["why"] and "75" in out["why"] and "round_check" in out["why"]
    E       KeyError: 'why'
    tests/test_factory_gate.py:514: KeyError
    >       assert code == 1 and out["verdict"] == "FAIL" and out["exit"] == "75", out
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'PASS', ...}
    E       assert (0 == 1)
    tests/test_factory_gate.py:567: AssertionError
                assert slot == 0, "the gates' turn held by another gate"
    >       assert remote.exists(), "the remote ran on its agent slot"
    E       AssertionError: the remote ran on its agent slot
    E       assert False
    tests/test_factory_gate.py:588: AssertionError
            assert _gate(root, capsys)[0] == 0
    >       assert steps() == (["remote-gate"], ["remote-gate"])
    E       AssertionError: assert (['gate'], ['gate']) == (['remote-gat...remote-gate'])
    tests/test_factory_gate.py:613: AssertionError
    FAILED tests/test_factory_gate.py::test_a_remote_round_gate_holds_one_agent_slot
    FAILED tests/test_factory_gate.py::test_a_remote_round_gate_decides_on_its_own_exit[0]
    FAILED tests/test_factory_gate.py::test_a_remote_round_gate_decides_on_its_own_exit[1]

### Call 27

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "remote" 2>&1 | grep -E "^(FAILED|ERROR)|[0-9]+ (passed|failed)|Error|^E " | head -40
Exit: 0
Output:
    12 passed, 125 deselected in 5.82s

### Call 28

Command:
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_factory_gate.py tests/test_factory_park.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 39%]
    ........................................................................ [ 79%]
    .....................................                                    [100%]
    181 passed in 51.16s

### Call 29

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_factory_gate.py::test_a_remote_round_gate_holds_one_agent_slot tests/test_factory_gate.py::test_a_remote_round_gate_never_teaches_the_gate_history 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: [{'change': '008-reopen-drafts', 'kind': 'gate', 'step': 'gate', 'weight': 4, ...}]
    E       assert [('gate', 'gate', 4)] == [('agent', 'remote-gate', 1)]
    E
    E         At index 0 diff: ('gate', 'gate', 4) != ('agent', 'remote-gate', 1)
    E         Use -v to get more diff
    E       AssertionError: assert (['gate'], ['gate']) == (['remote-gat...remote-gate'])
    E
    E         At index 0 diff: ['gate'] != ['remote-gate']

### Call 30

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_factory_gate.py::test_a_remote_round_gate_holds_one_agent_slot 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: an agent's share of 18 cores in a pool of 6, never a gate's 12
    E       assert '12' == '3'
    E
    E         - 3

### Call 31

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "decides_on_its_own_exit or edits_the_tree" 2>&1 | grep -E "^E  .*Error|passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: round_check ran after a remote that decided
    E       AssertionError: assert (0, 'PASS', '0') == (1, 'FAIL', '1')
    E       AssertionError: assert (0, 'PASS', '0') == (1, 'FAIL', '3')
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'FAIL', ...}
    4 failed, 133 deselected in 1.64s

### Call 32

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "decides_on_its_own_exit or edits_the_tree" 2>&1 | grep -E "^E  .*Error|passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'FAIL', ...}
    1 failed, 3 passed, 133 deselected in 1.33s

### Call 33

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_factory_gate.py::test_a_remote_fallback_runs_the_round_check_on_a_gates_share 2>&1 | grep -E "^E  .*Error|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: a gate's share, never an agent's
    1 failed in 0.54s

### Call 34

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_factory_gate.py::test_a_remote_fallback_that_waits_past_the_slot_wait_parks 2>&1 | grep -E "^E  .*Error|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'FAIL', ...}
    1 failed in 0.87s

### Call 35

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_factory_gate.py::test_a_remote_fallback_is_one_attempt 2>&1 | grep -E "^E  .*Error|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'PASS', ...}
    1 failed in 1.62s

### Call 36

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_factory_gate.py::test_a_remote_75_falls_back_even_where_75_is_busy 2>&1 | grep -E "^E  .*Error|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'verdict': 'BUSY', 'busy': {'resource': 'staging db', 'holder': 'unknown', 'until': None}, ...}
    1 failed in 0.67s

### Call 37

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k test_round_remote_never_runs_outside_a_round_check 2>&1 | grep -E "^E  .*Error|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert not True
    E       AssertionError: assert not True
    2 failed, 135 deselected in 0.84s

### Call 38

Command:
    git diff -U0 -- plugins/factory/scripts/factory.py | grep -n "if True\|runs\[-1:\]\|runs\[0\]\[\"code\"\], runs\|\"kind\": \"gate\", \"step\": \"gate\"}$" ; uv run --quiet --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "remote" 2>&1 | tail -1
Exit: 0
Output:
    111:+                    held = {**pool, "kind": "gate", "step": "gate"}
    12 passed, 125 deselected in 5.79s

### Call 39

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_train.py::test_a_remote_round_pass_is_reusable 2>&1 | grep -E "^E  .*Error|^E  .*assert|passed|failed" | head -6
Exit: 0
Output:
            """567 R11: a round attempt that passed on the base branch's `round_remote` stands for the
    E       AssertionError: {'under_way': True, 'next': 'gate', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-1371/test_a_remote_round_pass_is_re0/host/.claude/worktrees/001
    E       assert None == 'echo rest-ran "$SDLC_CHANGED"'
    1 failed in 2.99s

### Call 40

Command:
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train.py -k "remote_round_pass or reusable_gate or round_scope" 2>&1 | tail -2
Exit: 0
Output:
    .............                                                            [100%]
    13 passed in 22.55s

### Call 41

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_train.py::test_a_remote_round_pass_is_reusable 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Output:
            """567 R11: a round attempt that passed on the base branch's `round_remote` stands for the
    E       assert None == 'echo rest-ran "$SDLC_CHANGED"'
    1 failed in 2.42s

### Call 42

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_train.py::test_a_remote_round_pass_is_reusable 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 2.39s

### Call 43

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_round_gate.py::test_check_remote_hands_75_back 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Output:
    E       assert 0 == 75
    1 failed in 1.00s

### Call 44

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_remote_gate.py -k "no_mirror_falls_back or budget_fits or names_github_com" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: The remote gate couldn't run: no gate mirror is set (`git config gate.mirror <owner>/<name>` sets one). The round gate runs here instead.
    E       assert ('./check.sh --round' in "The remote gate couldn't run: no gate mirror is set (`git config gate.mirror <owner>/<name>` sets one). The round gate runs here instead.\n")
    E       AssertionError: The remote gate couldn't run: no gate mirror is set (`git config gate.mirror <owner>/<name>` sets one). The round gate runs here instead.
    E       assert ('./check.sh --round' in "The remote gate couldn't run: no gate mirror is set (`git config gate.mirror <owner>/<name>` sets one). The round gate runs here instead.\n")
    E       AssertionError: The remote gate couldn't run: no gate mirror is set (`git config gate.mirror <owner>/<name>` sets one). The round gate runs here instead.
    E       assert ('./check.sh --round' in "The remote gate couldn't run: no gate mirror is set (`git config gate.mirror <owner>/<name>` sets one). The round gate runs here instead.\n")
    E       AssertionError: The remote gate couldn't run: no gate mirror is set (`git config gate.mirror <owner>/<name>` sets one). The round gate runs here instead.
    E       assert ('./check.sh --round' in "The remote gate couldn't run: no gate mirror is set (`git config gate.mirror <owner>/<name>` sets one). The round gate runs here instead.\n")

### Call 45

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_remote_gate.py -k "names_github_com or budget_fits" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: [['api', 'repos/gate-owner/gate-mirror', '--jq', '.private'], ['api', 'user', '--jq', '.login'], ['api', 'repos/gate-owner/gate-mirror/contents/.github/workflows/gate.yml?ref=main', '--jq', '.sha']]
    E       assert (3 == 3 and False)
    1 failed, 1 passed, 35 deselected in 0.88s

### Call 46

Command:
    grep -rn "runs here instead\|round gate runs here" tests/ check.sh docs .sdlc/SDLC.md plugins/factory/README.md | grep -v "^tests/test_remote_gate.py:33[78]" ; uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_remote_gate.py tests/test_round_gate.py 2>&1 | tail -2; uv run --quiet --group dev ruff check tests/remote_gate.py check.sh tests/test_remote_gate.py tests/test_factory_gate.py tests/test_train.py tests/test_round_gate.py plugins/factory/scripts/factory.py plugins/factory/scripts/train.py scripts/sdlc.py tests/test_config_resolution.py 2>&1 | tail -15
Exit: 0
Output:
    tests/test_remote_gate.py:340:    assert "./check.sh --round" in out and "runs here instead" not in out, out
    FAILED tests/test_remote_gate.py::test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed[unreadable]
    3 failed, 86 passed in 35.25s
    296 |         self.mirror = self.url = self.ref = ""
        |

    E501 Line too long (101 > 100)
       --> tests/test_factory_gate.py:403:101
        |
    401 |     weighs 4 of them and is told 12 of 18 cores, an agent 1 and 3 (with `_cores(18)`)."""
    402 |     _gate_config(
    403 |         root, check, extra=f"round_check = {json.dumps(fast)}\nround_remote = {json.dumps(remote)}\n"
        |                                                                                                     ^
    404 |     )
    405 |     _on_main(root, "[machine]\nslots = 6\n")
        |

    Found 145 errors.

### Call 47

Command:
    uv run --quiet --group dev ruff check . 2>&1 | grep -E "^[A-Z]+[0-9]+ |-->" | head -20; uv run --quiet --group dev pytest -q -p no:randomly tests/test_remote_gate.py 2>&1 | grep -E "^FAILED|^E  .*(assert|Error)" | head -12
Exit: 0
Output:
    E501 Line too long (101 > 100)
       --> tests/remote_gate.py:294:101
    E501 Line too long (101 > 100)
       --> tests/test_factory_gate.py:403:101
    E       AssertionError: [['api', 'repos/gate-owner/gate-mirror', '--jq', '.private', '--hostname', 'github.com']]
    E       assert ([['api', 'repos/gate-owner/gate-mirror', '--jq', '.private', '--hostname', 'github.com']] and ['--jq', '.pr... 'github.com'] == ['--jq', '.private']
    E       AssertionError: [['api', 'repos/gate-owner/gate-mirror', '--jq', '.private', '--hostname', 'github.com']]
    E       assert ([['api', 'repos/gate-owner/gate-mirror', '--jq', '.private', '--hostname', 'github.com']] and ['--jq', '.pr... 'github.com'] == ['--jq', '.private']
    E       AssertionError: [['api', 'repos/gate-owner/gate-mirror', '--jq', '.private', '--hostname', 'github.com']]
    E       assert ([['api', 'repos/gate-owner/gate-mirror', '--jq', '.private', '--hostname', 'github.com']] and ['--jq', '.pr... 'github.com'] == ['--jq', '.private']
    FAILED tests/test_remote_gate.py::test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed[public]
    FAILED tests/test_remote_gate.py::test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed[unknown]
    FAILED tests/test_remote_gate.py::test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed[unreadable]

### Call 48

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check . ; uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_remote_gate.py tests/test_round_gate.py 2>&1 | tail -1
Exit: 0
Output:
    All checks passed!
    unformatted: File would be reformatted
       --> tests/test_factory_gate.py:438:69
        |
    437 |     holds, cpus = _read_holds(seen)
        -     assert [(h["kind"], h["step"], h["weight"]) for h in holds] == [
        -         ("agent", "remote-gate", 1)
        -     ], holds
    438 +     assert [(h["kind"], h["step"], h["weight"]) for h in holds] == [("agent", "remote-gate", 1)], (
    439 +         holds
    440 +     )
    441 |     assert cpus == "3", "an agent's share of 18 cores in a pool of 6, never a gate's 12"
        |

    1 file would be reformatted, 472 files already formatted
    89 passed in 33.32s

### Call 49

Command:
    uv run --quiet --group dev ruff format --check . | tail -1
Exit: 0
Output:
    473 files already formatted

### Call 50

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_round_gate.py::test_check_remote_hands_75_back tests/test_remote_gate.py::test_the_budget_fits_the_gate_timeout tests/test_remote_gate.py::test_every_gh_call_names_github_com 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -10
Exit: 0
Output:
    E       assert 0 == 75
    E       AssertionError: assert (1560 + (5 * 60)) <= 1800
    E       assert (7 == 7 and {'ghe.example.invalid'} == {'github.com'}
    FAILED tests/test_round_gate.py::test_check_remote_hands_75_back - AssertionE...
    FAILED tests/test_remote_gate.py::test_the_budget_fits_the_gate_timeout - Ass...
    FAILED tests/test_remote_gate.py::test_every_gh_call_names_github_com - Asser...
    3 failed in 1.36s

### Call 51

Command:
    grep -n "GH_HOSTX\|26 \* 60\|75) ;;" check.sh tests/remote_gate.py; uv run --quiet --group dev pytest -q -p no:randomly tests/test_round_gate.py::test_check_remote_hands_75_back tests/test_remote_gate.py::test_the_budget_fits_the_gate_timeout tests/test_remote_gate.py::test_every_gh_call_names_github_com 2>&1 | tail -1
Exit: 0
Output:
    3 passed in 1.17s

### Call 52

Command:
    grep -n "^## \|^### \|remote\|round" .sdlc/SDLC.md | sed -n '1,60p'
Exit: 0
Output:
    10:## The point of the process
    12:### The failure it stops
    22:## Tiers: the overhead control
    24:### Always Tier 2, whatever the size of the diff
    43:## Where a change is worked: one worktree per change
    45:### What a worktree needs
    51:## Running the stages
    53:### Stage 1 — Plan → `/sdlc:intent`
    61:### Stage 4 — Test
    69:service. Ship's gate and CI's are `./check.sh` in full. A factory build round's gate is
    70:`./check.sh --round --remote`: `./check.sh --round`, which leaves out the slow scratch-repo tests
    71:of the landing and the retrospective unless the round touches their code (`tests/round_gate.py`),
    74:skipped: with no mirror set, or a remote that can't reach its gate steps, the round gate runs
    75:here (docs/CONTRIBUTING.md, *The round gate off this machine*). Every landing's gate is
    85:only at the person's prompt. So is any run of the remote round gate against the real mirror
    86:(`./check.sh --round --remote` with `gate.mirror` set), which spends its runner minutes, and the
    90:### Stage 5 — Ship → `/sdlc:ship`
    102:### Stage 6 — Maintain → `/sdlc:health`

### Call 53

Command:
    git status --porcelain > /tmp/567-before.txt; uv run --quiet --script scripts/sdlc.py accept 567 2>&1 | tail -20; git status --porcelain | diff /tmp/567-before.txt - && echo tree-unchanged; rm -f /tmp/567-before.txt
Exit: 0
Output:
        {
          "name": "The docs name round_remote",
          "command": "grep -q '^round_remote = ' docs/REFERENCE.md || exit 1\nfor f in docs/REFERENCE.md plugins/factory/README.md docs/CONTRIBUTING.md .sdlc/SDLC.md; do\n  for token in 'round_remote' '75' \"gate's share\"; do\n    tr -s '[:spa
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
      "passed": false,
      "timed_out": false,
      "base": "c87d4217933c719e32eade72447946232d413b47",
      "problems": [],
      "warnings": []
    }
    tree-unchanged

### Call 54

Command:
    uv run --quiet --script scripts/sdlc.py accept 567 2>&1 | python3 -c 'import json,sys; d=json.load(sys.stdin); [print(c["name"], c["exit"], c["passed"], repr(c["output"][:300])) for c in d["checks"]]'
Exit: 0
Output:
    This repo's round gate runs remote first 1 False ''
    The docs name round_remote 0 True ''

### Call 55

Command:
    uv run --quiet --script scripts/sdlc.py accept 567 2>&1 | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["passed"]); [print(c["name"], c["exit"], c["passed"], c["left"]) for c in d["checks"]]'
Exit: 0
Output:
    True
    This repo's round gate runs remote first 0 True []
    The docs name round_remote 0 True []

### Call 56

Command:
    git grep -n "land_rest\|bisect_check" -- README.md AGENTS.md docs/FEATURES.md docs/PROCESS.md defaults guide templates skills plugins/factory/skills | head; echo ---; git grep -n "Sdlc-Use" -- docs README.md plugins/factory/README.md | head; echo ---; git grep -n '"step": "check"\|step` (gate\|`gate`, `build`, `check`, `precheck`' -- docs plugins/factory/README.md | head
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:302:  A red tip is bisected by prefix to the change at fault, by `commands.bisect_check` where set
    plugins/factory/skills/land/SKILL.md:307:  and `gate <NNN> --land` runs the base branch's `commands.land_rest`, what the round left out,
    plugins/factory/skills/land/SKILL.md:308:  in `check`'s place (`Scope: land_rest`). The change's commit then says how it was gated,
    ---
    docs/FEATURES.md:217:- **`Sdlc-Use`**: what each kind of heavy factory step used of the machine: its runs, wall and CPU seconds, the share it was given, the slots it held and its peak memory. Specified: `scripts/metrics.py`. Depends on: `fa
    docs/REFERENCE.md:3213:commit (never a dropped one's or one built by hand): `Sdlc-Use: <step> runs=<n> wall=<s>
    docs/REFERENCE.md:3227:slot-free read adds a `command` row (`Sdlc-Use: command`) and a UI review's screenshots a `shots` row, and the session's own `agent`
    plugins/factory/README.md:608:  sums the rows by step into `Sdlc-Use` lines, and the retrospective reports, by step, the cores
    plugins/factory/README.md:1263:                                them go, which close reads into its Sdlc-Use lines
    ---

### Call 57

Command:
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_feature_map.py tests/test_defaults.py tests/test_surface.py tests/test_config_resolution.py tests/test_nothing_local.py tests/test_modules.py tests/test_skills.py tests/test_windows.py 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    1 failed, 1426 passed in 82.42s (0:01:22)

### Call 58

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets 2>&1 | grep -E "^E |BUDGET|budget" | head -10; grep -n "BUDGET\|budget" tests/test_skills.py | head
Exit: 0
Output:
    _______ test_the_factory_build_and_land_skills_stay_under_their_budgets ________
        def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
            for name, ceiling in FACTORY_BUDGETS.items():
    E           AssertionError: sdlc-factory:build's SKILL.md is 31547 bytes, past its 31500
    E           assert 31547 <= 31500
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    252:    # Each is a budget or a gate, and letting the model trigger one on its own defeats the point
    1524:def test_setup_s_skill_stays_under_its_budget() -> None:
    1678:def test_ship_s_skill_stays_under_its_budget() -> None:
    1680:    210's preview clause and `--preview` call bind every run, so they stay: the budget rose by 5.
    1689:FACTORY_BUDGETS = {"sdlc-factory:build": 31_500, "sdlc-factory:land": 33_000}
    1692:def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    1697:    for name, ceiling in FACTORY_BUDGETS.items():
    1703:ORIENTING_BUDGET = 6_000
    1704:BUILD_SKILL_BUDGET = 62_500
    1707:def test_the_supervisor_s_prose_stays_under_its_budgets() -> None:

### Call 59

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets tests/test_surface.py::test_every_key_has_a_reader 2>&1 | tail -1
Exit: 0
Output:
    2 passed in 1.20s

### Call 60

Command:
    sed -n '3118,3126p' docs/REFERENCE.md; grep -n "round_check" docs/REFERENCE.md | sed -n '1,40p'
Exit: 0
Output:
    factory agent or a landing from before the patch round fixed counts none there; `Sdlc-Spec` measures that from git. Exploration
    you mean to throw
    31:round_check = "make quick"                  # the factory's build-round gate, in check's place
    32:round_remote = "make quick-remote"          # round_check run elsewhere, tried first; exit 75 runs round_check here
    33:land_rest = "make rest"                     # what round_check leaves out, for a reused landing gate
    598:`round_check` in a build round, `factory.py check`, a landing's `[commands] build`), a build
    600:`round_check` runs here on a gate's share), the
    711:is it correct, pass or fail. `commands.round_check`, when you set it beside `check`, is the factory
    715:`commands.round_remote`, when you set it beside `round_check`, is that round check run somewhere
    716:else, on CI say, and runs first wherever `round_check` would, told the same: it holds one agent
    718:the attempt, but for exit 75, which says it couldn't run. Then `round_check` runs here in the same
    720:`Exit:` are `round_check`'s, its time and wait the two runs' together, its output both. It is your
    721:contract that `round_remote` checks what `round_check` does, and never exits 75 having judged the
    728:reused and nothing runs, or, where the round ran `round_check` (or passed on `round_remote`),
    731:your contract that `round_check` and `land_rest` together check what `check` does, on the same tree
    733:`round_check` and `land_rest`, passed on its tree as it lands. Every factory landing gate, a
    2611:and nearest-rank `p85`, and `round_check` the same over the round attempts that ran
    2612:`commands.round_check` (their `Scope: round` line); an attempt from before `Waited:` counts in
    2627:`round_check`, over the landed
    3122:build round, `round_check` when set) from the base branch's `.sdlc/config.toml` on each build

### Call 61

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 567 > /tmp/567-check.log 2>&1; echo "exit $?"; tail -15 /tmp/567-check.log
Exit: 0
Output:
    exit 0
    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/567-remote-gate-holds-one-core/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 62

Command:
    grep -E "passed|failed|skipped" /tmp/567-check.log | grep -E "[0-9]+ passed" | tail -2; rm -f /tmp/567-check.log
Exit: 0
Output:
    9660 passed, 89 skipped in 618.50s (0:10:18)

### Call 63

Command:
    git status --short && git log --oneline -1 && uv run --quiet --script scripts/sdlc.py drift | python3 -c 'import json,sys; print(json.load(sys.stdin)["report"])'
Exit: 0
Output:
     M .sdlc/SDLC.md
     M .sdlc/config.toml
     M .sdlc/setup.json
     M check.sh
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/sdlc.py
     M tests/remote_gate.py
     M tests/test_config_resolution.py
     M tests/test_factory_gate.py
     M tests/test_remote_gate.py
     M tests/test_round_gate.py
     M tests/test_train.py
    ?? .sdlc/work/567-remote-gate-holds-one-core/
    c87d4217 File 2026-12-25-15
    []

### Call 64

Command:
    git grep -c "round_remote" -- docs/REFERENCE.md plugins/factory/README.md docs/CONTRIBUTING.md .sdlc/SDLC.md .sdlc/config.toml plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    .sdlc/SDLC.md:1
    .sdlc/config.toml:2
    docs/CONTRIBUTING.md:3
    docs/REFERENCE.md:8
    plugins/factory/README.md:3
    plugins/factory/skills/build/SKILL.md:1

### Call 65

Command:
    ! git grep -n "runs here instead" -- tests/remote_gate.py check.sh docs README.md plugins/factory/README.md .sdlc
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is un)
Output:
    The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is unsafe. The hook produced th

### Call 66

Command:
    ! git grep -n "runs here instead" -- tests/remote_gate.py check.sh docs README.md plugins/factory/README.md .sdlc
Exit: 0
Output:
    (Bash completed with no output)

### Call 67

Command:
    uv run --quiet --script scripts/sdlc.py accept 567 > /dev/null
Exit: 0
Output:
    (Bash completed with no output)

### Call 68

Command:
    uv run --quiet --group dev ruff check .
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is un)
Output:
    The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is unsafe. The hook produced th

### Call 69

Command:
    uv run --quiet --group dev ruff format --check .
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is un)
Output:
    The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is unsafe. The hook produced th

### Call 70

Command:
    uv run --quiet --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 71

Command:
    uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    475 files already formatted

## Run 2

Session: c3045ea8-b5d9-432c-ae00-efe9a57a8a5b
Task: mend
Replaced: e116fd17fc102983

### Call 1

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_config_resolution.py::test_round_remote_is_a_commands_key "tests/test_surface.py::test_every_key_has_a_reader"
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 1.54s

### Call 2

Command:
    uv run --quiet --group dev pytest -q -p no:randomly tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets tests/test_surface.py::test_every_key_has_a_reader
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 1.46s

### Call 3

Command:
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_factory_gate.py tests/test_factory_park.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 39%]
    ........................................................................ [ 79%]
    .....................................                                    [100%]
    181 passed in 59.01s

### Call 4

Command:
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train.py -k "remote_round_pass or reusable_gate or round_scope"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 27.11s

### Call 5

Command:
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_remote_gate.py tests/test_round_gate.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 80%]
    .................                                                        [100%]
    89 passed in 37.48s

