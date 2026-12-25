# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 568a87b5-6160-4572-88bc-7e1bc06a4535
Task: build

### Call 1

Command:
    ls .sdlc/work/577-remote-check-books-remote-cores && cat .sdlc/work/577-remote-check-books-remote-cores/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Approach

    Give `command_kind()` a `remote` flag (the base branch names `round_remote`), and return `remote`
    for a `check.sh` with `--remote` in its arguments, and for `factory.py check` when the flag is set;
    everything else stays as it is. `cmd_command_run()` reads `round_remote` from the base branch's
    config as the factory already does for `check` (`_base_command()`) and passes the flag in.
    `measured_cores()` reads, for `remote`, only rows of that size, and for `suite`, its own rows and
    those with none, as today, so no `remote` row enters the suite's measure. `factory.py check`'s
    fallback keeps its own `machine_slots(... "gate" ...)` hold under the session's held weight, so the
    local run is booked at the gate's share while it runs; a test pins that the fallback's hold
    declares its cores, so `_reserved_cores()` counts it. Tests: `command_kind()` gives `remote` for
    `./check.sh --round --remote` and for `factory.py check 123` with the flag, `suite` for the same
    check without it and for `./check.sh --round`; `measured_cores()` for `suite` ignores `remote` rows
    and for `remote` ignores the rest; a `remote` command with fewer than `HISTORY_MIN` rows books by
    its fixed weight; a command run under the prefix writes its row with `size: remote`. The README's
    *Per-command slots* names the new kind.
    ?? .sdlc/work/577-remote-check-books-remote-cores/
    e142f00b Close 574-short-runs-teach-history
    16562ca5 A short run that ran teaches the machine history
    b9458e17 Close 572-landing-gate-runs-remote

### Call 2

Command:
    grep -n "command_kind\|def measured_cores\|HISTORY_MIN\|def cmd_command_run\|def _base_command\|round_remote\|\"suite\"\|'suite'" plugins/factory/scripts/*.py | head -80
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7302:    `check`). Where the base branch also names `[commands] round_remote`, the round check run off
    plugins/factory/scripts/factory.py:7316:    `round_remote` (`REMOTE_PAIRS`, 572), the 75 falling back to the local key's command; an
    plugins/factory/scripts/factory.py:9563:    Measured by its `size`, `command_kind()`'s, when given (566)."""
    plugins/factory/scripts/factory.py:9691:def command_kind(script: str) -> str:
    plugins/factory/scripts/factory.py:9699:            return "suite"
    plugins/factory/scripts/factory.py:9701:            return "suite"
    plugins/factory/scripts/factory.py:9709:                return "suite"
    plugins/factory/scripts/factory.py:9724:def cmd_command_run(
    plugins/factory/scripts/factory.py:9731:    machine's pool, measured by its kind (`command_kind()`, 566): in this process's working
    plugins/factory/scripts/factory.py:9755:                        root, machine, change, level, record, size=command_kind(command)
    plugins/factory/scripts/machine_pool.py:33:its block used to `MACHINE_USE` and `MACHINE_HISTORY` (a block under `HISTORY_MIN_WALL` only when
    plugins/factory/scripts/machine_pool.py:327:    block that held `HISTORY_MIN_WALL` or longer (375), or a shorter one its step says `ran` to
    plugins/factory/scripts/machine_pool.py:340:        if where is not None and (wall >= factory.HISTORY_MIN_WALL or (ran and wall > 0)):
    plugins/factory/scripts/machine_pool.py:839:def measured_cores(rows: list, step: str, level: str, size: str | None = None) -> float | None:
    plugins/factory/scripts/machine_pool.py:842:    percentile by nearest rank; None with fewer than `HISTORY_MIN`. Pure. An agent's command of a
    plugins/factory/scripts/machine_pool.py:845:    sizes = {size, None} if size in (None, "suite") else {size}
    plugins/factory/scripts/machine_pool.py:854:    if len(found) < factory.HISTORY_MIN:
    plugins/factory/scripts/train.py:1173:    branch's current `check` (scope `full`) or `round_check` or `round_remote` (scope `round`,
    plugins/factory/scripts/train.py:1194:    # 567 R11: a round attempt may have run the round check off this machine, `round_remote`.
    plugins/factory/scripts/train.py:1195:    keys = ("check",) if found["scope"] == "full" else ("round_check", "round_remote")

### Call 3

Command:
    sed -n 9550,9790p plugins/factory/scripts/factory.py && sed -n 830,870p plugins/factory/scripts/machine_pool.py && sed -n 1635,1665p plugins/factory/scripts/factory.py
Exit: 0
Output:
            data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
        except tomllib.TOMLDecodeError:
            return None
        commands = data.get("commands")
        value = commands.get(key) if isinstance(commands, dict) else None
        return value if isinstance(value, str) and value.strip() else None


    def _base_check(root: Path, base: str) -> str | None:
        """`[commands] check` as the base branch holds it (`_base_command()`)."""
        return _base_command(root, base, "check")


    def _changed_with_fork(root: Path, base: str) -> tuple[str | None, list[str]]:
        """Where the change left the base branch (`merge-base`, None with none) and every path it
        touches against it, uncommitted and untracked included, both sides of a rename, leaving out
        the change folders. Read with `-z`, so a path is as `git status -z` names it, never
        git-quoted: the landing matches the two (246)."""
        fork = _git(root, "merge-base", base, "HEAD")
        tracked = _git_z(root, "diff", "--name-only", "-z", "--no-renames", fork) if fork else None

### Call 4

Command:
    sed -n 6820,7000p plugins/factory/scripts/factory.py; grep -n "size" plugins/factory/scripts/machine_pool.py | head -40
Exit: 0
Output:
    491:    wait: float | None = None, size: str | None = None, done: dict | None = None,
    521:    (and `size`, an agent's command's kind, 566, which its history row keeps) from
    554:        cores = measured_cores(_history_rows(where), used["step"], level, size)
    567:            _use_end(record, measured, used, where, size, ended and _ran(done))
    719:            _use_end(record, measured, used, where, size, ended and _ran(done))
    800:    limits), else the affinity's size where the platform has one, else `cpu_count()`, else 1."""
    839:def measured_cores(rows: list, step: str, level: str, size: str | None = None) -> float | None:
    843:    `size` (566) reads only rows of that size, but a `suite` also reads the rows with none, the
    844:    ones written before commands had sizes, so it keeps their conservative measure."""
    845:    sizes = {size, None} if size in (None, "suite") else {size}
    849:                and row.get("size") in sizes):  # fmt: skip
    932:            status.dwLength = ctypes.sizeof(Status)
    945:    wired, anonymous and compressed pages plus swap used, over `hw.memsize`; `linux`,
    952:            page = int(re.search(r"page size of (\d+) bytes", vm).group(1))
    964:            memsize, swap, level = sysctl.strip().splitlines()
    967:            has = int(memsize.strip())
    1030:            status.dwLength = ctypes.sizeof(Status)
    1093:    size = outside.get("bytes") if isinstance(outside, dict) else None
    1094:    if not all(factory.run_records._whole(v) for v in (wanted, has, own, size)):
    1096:    return wanted - own > has and size > own

### Call 5

Command:
    sed -n 1,60p plugins/factory/scripts/machine_pool.py; sed -n 486,600p plugins/factory/scripts/machine_pool.py; grep -n "def _reserved_cores" -A30 plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
    761-        paths = []
    762-    for path in paths:
    763-        token = <redacted> : -len(tail)]
    764-        if not factory._ticket_alive(where / factory.run_records.HOLD_LOCK.format(token)):
    765-            continue
    766-        try:
    767-            hold = factory.run_records.read_hold(path.read_text(encoding="utf-8"))
    768-        except (OSError, UnicodeDecodeError):
    769-            hold = None
    770-        if hold is None:
    771-            continue
    772-        found = True
    773-        cores = hold["cores"]
    774-        total += cores if cores is not None else usable_cores() * hold["weight"] / max(1, slots)
    775-    return total if found else None
    776-
    777-
    778-def _waiting_cores(where: Path, ahead: list[dict]) -> float:
    779-    """The cores the tickets `ahead` (the queue before a step, `gate_queue_at()`'s) wait for on
    780-    CPU: each whose `cause` is `cpu`, by the `cores` its writer put in it as it began to wait.

### Call 6

Command:
    grep -n "_write_hold\|def _take_hold\|\"cores\"" plugins/factory/scripts/machine_pool.py | head; grep -n "def _write_hold\|def _take_hold" -A25 plugins/factory/scripts/machine_pool.py | head -50
Exit: 0
Output:
    253-        fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
    254-    except OSError:
    255-        return None, None
    256-    try:
    257-        factory._try_lock(fd)
    258-        factory._record_write(where / factory.run_records.HOLD_NAME.format(token), json.dumps(hold))
    259-    except OSError:
    260-        _drop_pair(where / factory.run_records.HOLD_NAME.format(token), lock, fd)
    261-        return None, None
    262-    return token, fd
    263-
    264-
    265-def _clear_dead_holds(where: Path) -> None:
    266-    """Remove every hold whose lock no process holds, json first: the factory's alone."""
    267-    head, tail = factory.run_records.HOLD_NAME.split("{}")
    268-    try:
    269-        found = sorted(where.glob(factory.run_records.HOLD_GLOB))
    270-    except OSError:
    271-        return
    272-    for path in found:

### Call 7

Command:
    sed -n 700,725p plugins/factory/scripts/machine_pool.py; grep -n "def held_weight" -A10 plugins/factory/scripts/machine_pool.py; grep -rln "command_kind\|size=\"suite\"\|\"size\": \"suite\"" tests plugins/factory/tests 2>/dev/null
Exit: 2
Output:
            finally:
                _use_end(record, measured, used, where, size, ended and _ran(done))
                if hold_token is not None:
                    records = factory.run_records
                    _drop_pair(where / records.HOLD_NAME.format(hold_token),
                               where / records.HOLD_LOCK.format(hold_token), hold_fd)  # fmt: skip
                for k in taken:
                    factory._unlock(fds[k])
    814:def held_weight() -> int:
    815-    """The weight this process's agent session holds, from `MACHINE_HELD`: 0 when unset or not a
    816-    whole number of 1 or more."""
    817-    said = os.environ.get(factory.MACHINE_HELD, "")
    818-    return int(said) if said.isdigit() and int(said) > 0 else 0
    819-
    820-
    821-def _row_cores(row: object) -> float | None:
    822-    """A history row's cores: its `cores`, else its `cpu / wall` with `wall` above 0; None for a
    823-    row that gives neither as a finite number of 0 or more."""
    824-    if not isinstance(row, dict):
    tests/test_machine.py

### Call 8

Command:
    grep -n "def _round_command" -A40 plugins/factory/scripts/factory.py; grep -n "command_kind\|def test.*suite\|size=" tests/test_machine.py | head -60
Exit: 0
Output:
    1709-    fast = _base_command(root, base, "round_check")
    1710-    if fast is None:
    1711-        return check, "full", None, None
    1712-    fork = _git(root, "merge-base", base, "HEAD")
    1713-    _, paths = patch_round._patch_diff(root, base_tree)
    1714-    joined = "\n".join(paths or [])
    1715-    if fork is None or paths is None:
    1716-        why = "no merge base with the base branch, or no diff git could read"
    1717-    elif any("\n" in p for p in paths):
    1718-        why = "a changed path holds a newline"
    1719-    elif len(joined.encode("utf-8")) > CHANGED_MAX:
    1720-        why = f"the changed paths are longer than {CHANGED_MAX} bytes"
    1721-    else:
    1722-        return fast, "round", None, dict(zip(ROUND_ENV, (joined, fork), strict=True))
    2860:def test_the_suite_never_reads_claudes_version(tmp_path, monkeypatch) -> None:
    3511:def test_the_suite_reads_no_cpu() -> None:
    4947:def test_command_kind_sorts_a_suite_from_a_small_command(command, kind) -> None:
    4951:    assert factory.command_kind(command) == kind
    4952:    assert factory.command_kind(_tool(command)) == kind
    5031:def test_a_small_command_starts_beside_a_running_suite(tmp_path, monkeypatch, command, runs):

### Call 9

Command:
    sed -n 4900,5200p tests/test_machine.py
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

### Call 10

Command:
    sed -n 5200,5320p tests/test_machine.py; grep -n "^def _command_run\|^def _pool\|^def _repo\|^def _history\b\|^def _history(\|^def _tool\|^def _declared\|^def _held_by\|^def _readings" -A14 tests/test_machine.py | head -150
Exit: 0
Output:
    4062-            if not token.startswith("dead"):
    4063-                assert factory._try_lock(fd)
    4064-        yield
    4065-    finally:
    --
    4070:def _held_by(change: str, cores: float, kind: str = "gate", weight: int = 1) -> dict:
    4071-    return {"change": change, "kind": kind, "step": kind, "weight": weight, "slots": [5],
    4072-            "since": 1.0, "admitted": "fit", "cores": cores}  # fmt: skip
    4073-
    4074-
    4075-@pytest.mark.parametrize(("second", "waits"), [(4.0, True), (3.0, False)])
    4076-def test_declared_cores_count_above_the_load(tmp_path, monkeypatch, capsys, second, waits):
    4077-    """366 R6, R7: the cores in use are the larger of the load and the sum the live holds
    4078-    declare: with 5 and 4 declared on a load of 0, a step measured at 2 waits, saying `9.0 of 10
    4079-    reserved, load 0.0` (566); with 5 and 3 it fits exactly and starts; a dead hold declaring
    4080-    100 counts nothing."""
    4081-    root, machine = _fit_pool(tmp_path, monkeypatch)
    4082-    monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
    4083-    _seed(root, "gate", "normal", 2.0)
    4084-    _readings(monkeypatch, 0.0)

### Call 11

Command:
    sed -n 312,350p plugins/factory/scripts/machine_pool.py; grep -n "^def _on_main\|^def _change\b\|^def _change(" -A16 tests/test_machine.py | head -45; grep -n "factory.check\|cmd_check\|_remote_check" tests/*.py | head -20
Exit: 0
Output:
    tests/test_acceptance.py:220:    code, out = _cmd(capsys, sdlc.cmd_checks, repo)
    tests/test_acceptance.py:425:    code, out = _cmd(capsys, sdlc.cmd_checks, repo)
    tests/test_acceptance.py:505:    code, out = _cmd(capsys, sdlc.cmd_checks, repo)
    tests/test_acceptance.py:527:    for fn in (sdlc.cmd_checks, sdlc.cmd_accept):
    tests/test_checkout.py:34:    code = sdlc.cmd_checkout(root, ident)
    tests/test_checkout.py:856:    spec = importlib.util.spec_from_file_location("factory_checkout", path)
    tests/test_factory_agent.py:2077:    assert f"R1: {WORDS}" in seen[-1] and seen[-1].endswith(factory.check_line(folder))
    tests/test_factory_decisions.py:1579:    assert code == 0 and told.endswith(f"The person adds: {words}\n\n{factory.check_line(folder)}")
    tests/test_factory_gate.py:870:        assert factory.cmd_check(root, "008") == 0, capfd.readouterr()
    tests/test_factory_gate.py:1779:    code = factory.cmd_check(root, "008")
    tests/test_factory_gate.py:1795:    code = factory.cmd_check(root, ident)
    tests/test_factory_gate.py:1903:    code = factory.cmd_check(root, "008")
    tests/test_factory_gate.py:1986:    assert factory.cmd_check(root, "008") == code, capfd.readouterr()
    tests/test_factory_gate.py:2071:    assert factory.cmd_check(root, "008") == 0
    tests/test_factory_gate.py:2322:    assert factory.cmd_check(root, "008") == 0
    tests/test_factory_gate.py:2347:    assert factory.cmd_check(root, "008") == 0
    tests/test_factory_gate.py:2369:    assert factory.cmd_check(root, "008") == {"red": 3, "edits": 75}[case]
    tests/test_factory_gate.py:2380:def test_a_remote_check_is_not_taken_on_a_changed_tree_or_command(tmp_path, capfd, since) -> None:
    tests/test_factory_gate.py:2507:        code = factory.cmd_check(root, "008")
    tests/test_factory_loop.py:1274:        + factory.check_line(folder)

### Call 12

Command:
    sed -n 2270,2380p tests/test_factory_gate.py; grep -n "^def _on_main" -A12 tests/test_machine.py
Exit: 0
Output:
    @pytest.mark.parametrize("case", ["red", "edits"])
    def test_a_check_whose_remote_decides_returns_its_exit(tmp_path, capfd, case) -> None:
        """571: a remote's exit but 75, or a 75 that changed the tree, decides: its code returned,
        a `FAIL` row, nothing run here, and the round's gate still owed."""
        root = _change(tmp_path)
        command, ran = _counted(tmp_path)
        remote = {"red": "echo remote-said; exit 3", "edits": "echo more >> README.md; exit 75"}[case]
        _remote_config(root, "true", remote, check=command)
        assert factory.cmd_check(root, "008") == {"red": 3, "edits": 75}[case]
        capfd.readouterr()
        assert _times(ran) == 0, "the check ran here after a remote that decided"
        [row] = _check_rows(root)
        assert (row["check"], row["scope"], row["command"]) == ("FAIL", "round", remote), row
        _build_report(root, 1)
        assert _snapped(root, capfd)["gate"]["taken"] is False
        assert _verdicts(root, capfd)["next"] == "gate"


    @pytest.mark.parametrize("since", ["tree", "remote", "check"])
    def test_a_remote_check_is_not_taken_on_a_changed_tree_or_command(tmp_path, capfd, since) -> None:

### Call 13

Command:
    grep -n "^def _seen_holds\|^def _read_holds\|^def _remote_config\|^def _cores\|^def _change\|^def _gate_config" -A18 tests/test_factory_gate.py | head -120
Exit: 0
Output:
    --
    2456:def _cores(monkeypatch, count: int | None) -> None:
    2457-    """Stand in `count` usable cores, whichever way the running Python would count them."""
    2458-    monkeypatch.setattr(os, "process_cpu_count", lambda: count, raising=False)
    2459-    monkeypatch.delattr(os, "sched_getaffinity", raising=False)
    2460-    monkeypatch.setattr(os, "cpu_count", lambda: count)
    2461-
    2462-
    2463-@pytest.mark.portable
    2464-@pytest.mark.parametrize(
    2465-    ("cores", "weight", "slots", "share"),
    2466-    [(18, 9, 18, 9), (18, 1, 1, 18), (18, 4, 6, 12), (3, 1, 4, 1), (None, 1, 1, 1),
    2467-     (None, 3, 4, 1)],
    2468-)  # fmt: skip
    2469-def test_the_share_divides_the_cores(monkeypatch, cores, weight, slots, share) -> None:
    2470-    """237 R1, 355 R11: the usable cores times the step's weight over the pool, rounded down,
    2471-    never below 1; an unknown count is 1."""
    2472-    _cores(monkeypatch, cores)
    2473-    assert factory.machine_pool.machine_share(weight, slots) == share
    2474-

### Call 14

Command:
    grep -n "suite" plugins/factory/README.md | head -30; git grep -n "\`small\`" -- docs README.md plugins/factory/README.md | head
Exit: 0
Output:
    473:  and a landing's apart, and an agent's commands by size, a `suite` that runs the whole suite apart
    518:  used (`command_kind()`): a `suite` (`check.sh`, `factory.py check`, or `pytest` given no test path
    676:- **Agents leave the whole suite to the gate.** The builder runs each slice's tests by name, and
    677:  the reviewers read the gate's record rather than run the suite again. A full run an agent still
    plugins/factory/README.md:474:  from a `small` one, `command_kind()`), whether or not the change has a `runs/`; a block that held under 2

### Call 15

Command:
    sed -n 468,478p plugins/factory/README.md; sed -n 510,530p plugins/factory/README.md
Exit: 0
Output:
      `ls`, run in the session's checkout and naming no path outside the folder it runs in. One command
      off the list, a redirect, a substitution, an unquoted glob, or a word starting `#`, and the whole
      call holds its slot. It changes no permission: the rules have already decided the call. Anything
      else the harness runs that way
      (a host's hook, an MCP server) runs as it would, holding nothing, as the session itself holds
      nothing while it thinks. So a gate waits only behind commands that are running, never behind a
      session thinking. Admitted by measured fit, a command reserves what commands of its own size have
      used (`command_kind()`): a `suite` (`check.sh`, `factory.py check`, or `pytest` given no test path
      or `-n` above 1) what full runs used, any other command what small ones used, about a core. Bash permission rules match the agent's own command, not the wrapper, as seen on
      Claude Code 2.1.346: a recorded capture (`tests/fixtures/shell-prefix/permissions.json`) shows
      an `allow`, `deny` and `ask` rule each binding as it would with no prefix, so a host's Bash
      `allow` rules leave holds per command, and nothing is newly allowed or refused in what that
      capture shows. A newer `claude` holds per command on the same reading, and the session audit
      (`sdlc-factory-command-slots-off.json`, below) is the guard should a later version bind
      otherwise. Nothing checks the reading on a newer `claude` by itself, so the factory says so:
      each per-command session records the `claude` it ran under in
      `sdlc-factory-claude-seen.json` in the git common dir, from the version it already read, and
      while that is newer than the newest one rechecked (`RULES_MATCH_CONFIRMED`, 2.1.346), `start`'s
      `warnings` and `status`, under `■ Machine`, each say so in one line, and `agent`'s `note` says it
      once a version, at the first exit under it (the file's `told`). The holds

### Call 16

Command:
    grep -n "^def _on_main\|^def _change\|^NAME\|^def _hist\b\|^def _hist(\|^from\|^import\|^def _gate_config\|^def _seed" -A6 tests/test_machine.py | head -80; sed -n 5000,5060p tests/test_machine.py | tail -5; wc -l tests/test_machine.py
Exit: 0
Output:
    3414-    return [{"step": step, "level": level, "cores": c, "at": "2026-12-14T00:00:00Z"} for c in cores]
    3415-
    3416-
    3417-@pytest.mark.portable
    3418-def test_measured_cores_is_the_ninetieth_percentile_of_recent_rows() -> None:
    3419-    """366 R1: the 90th percentile, by nearest rank, of the last `HISTORY_ROWS` rows of the
    --
    3764:def _seed(root: Path, step: str, level: str, cores: float, n: int = 6) -> None:
    3765-    """Give `(step, level)` `n` runs of `cores` each in the machine's history."""
    3766-    path = _common(root) / factory.MACHINE_HISTORY
    3767-    with path.open("a", encoding="utf-8", newline="\n") as f:
    3768-        f.writelines(json.dumps(r) + "\n" for r in _hist(step, level, [cores] * n))
    3769-
    3770-
        path.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
        with _declared(root, {"1-suite": _held_by("001-a", 10.1, "agent")}):
            got = _command_run(root, command)
        assert (got == 0) is runs, got
        assert (got == factory.COMMAND_BUSY_EXIT) is not runs, got
        5049 tests/test_machine.py

### Call 17

Command:
    grep -n "def _on_main\|def _gate_config" -A14 tests/factory_helpers.py
Exit: 0
Output:
    291-
    292-
    293-# ---------------------------------------------------------------- the gate
    294-
    295-
    296:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    297-    """Commit `[commands] check` on `main`, the base branch, and go back to the change's branch,
    298-    whose own checkout then has no config of its own."""
    299-    _git(root, "checkout", "-q", "main")
    300-    (root / ".sdlc").mkdir(exist_ok=True)
    301-    text = f"[commands]\ncheck = {json.dumps(command)}\n{extra}"
    302-    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    303-    _git(root, "add", ".sdlc/config.toml")
    304-    _git(root, "commit", "-q", "-m", "gate")
    305-    _git(root, "checkout", "-q", NAME)
    306-
    307-
    308-def _gate(root, capsys) -> tuple[int, dict]:
    309-    return _run(capsys, factory.cmd_gate, root, "008")
    310-

### Call 18

Command:
    cat >> tests/test_machine.py <<'EOF'


    # ------------------------------------------------- 577: a check run off this machine is `remote`


    @pytest.mark.portable
    @pytest.mark.parametrize(("command", "remote", "kind"), [
        ("./check.sh --round --remote", False, "remote"),
        ("cd /x && bash check.sh --remote 2>&1 | tail -5", False, "remote"),
        ("./check.sh --round", False, "suite"),
        ("./check.sh --round", True, "suite"),
        ("uv run --quiet --script /p/plugins/factory/scripts/factory.py check 577", True, "remote"),
        ("uv run --quiet --script /p/plugins/factory/scripts/factory.py check 577", False, "suite"),
        ("./check.sh --remote && uv run --group dev pytest -q", False, "suite"),
        ("echo --remote && ./check.sh", False, "suite"),
        ("uv run --group dev pytest tests/test_x.py -q", True, "small"),
    ])  # fmt: skip
    def test_command_kind_reads_a_remote_check(command, remote, kind) -> None:
        """577: a `check.sh` given `--remote`, and a `factory.py check` where the base branch names
        `round_remote` (`remote`), run the round gate off this machine: `remote`. The same without
        either is a `suite`, and a script that also runs a local suite stays one."""
        assert factory.command_kind(command, remote=remote) == kind
        assert factory.command_kind(_tool(command), remote=remote) == kind


    @pytest.mark.portable
    def test_measured_cores_keeps_remote_apart() -> None:
        """577: a `suite` reads no `remote` row, a `remote` reads only its own, and with fewer than
        `HISTORY_MIN` of them measures nothing, so it books by its fixed weight."""
        pool = factory.machine_pool
        rows = _sized("normal", "suite", [6.0] * 6) + _sized("normal", "remote", [0.1] * 20)
        assert pool.measured_cores(rows, "command", "normal", "suite") == 6.0
        assert pool.measured_cores(rows, "command", "normal", "remote") == 0.1
        few = _sized("normal", "suite", [6.0] * 6) + _sized("normal", None, [6.0] * 6)
        few += _sized("normal", "remote", [0.1] * (factory.HISTORY_MIN - 1))
        assert pool.measured_cores(few, "command", "normal", "remote") is None


    @pytest.mark.parametrize(("command", "remote", "kind", "admitted"), [
        ("./check.sh --round --remote", False, "remote", "weight"),
        ("./factory.py check 008", True, "remote", "weight"),
        ("./factory.py check 008", False, "suite", "fit"),
    ])  # fmt: skip
    def test_a_remote_command_books_by_its_own_rows(
        tmp_path, monkeypatch, command, remote, kind, admitted
    ) -> None:
        """577: under the prefix, a remote check finds the suite's rows at hand but none of its own,
        so it is booked by its fixed weight and writes its row as `remote`; `factory.py check` is one
        only where the base branch names `round_check` and `round_remote`, and is a `suite` admitted
        by the suite's measure where it doesn't."""
        root = _pool(tmp_path, monkeypatch, 18)
        if remote:
            _gate_config(root, "true", extra='round_check = "true"\nround_remote = "true"\n')
        else:
            _gate_config(root, "true", extra='round_check = "true"\n')
        bin_dir, out = tmp_path / "bin", tmp_path / "holds"
        bin_dir.mkdir()
        holds = shlex.quote(str(factory._slot_dir(root))) + "/" + factory.run_records.HOLD_GLOB
        for name in ("check.sh", "factory.py"):
            script = bin_dir / name
            script.write_text(f'#!/bin/sh\nfor f in {holds}; do cat "$f"; echo; done > '
                              f"{shlex.quote(str(out))}\n", encoding="utf-8")  # fmt: skip
            script.chmod(0o755)
        monkeypatch.chdir(bin_dir)
        monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
        monkeypatch.setattr(factory, "HISTORY_MIN_WALL", 0.0)
        _readings(monkeypatch, 1.0)
        path = _common(root) / factory.MACHINE_HISTORY
        path.write_text("".join(json.dumps(r) + "\n" for r in _sized("normal", "suite", [10.1] * 6)),
                        encoding="utf-8")  # fmt: skip
        assert _command_run(root, command) == 0
        [hold] = [json.loads(ln) for ln in out.read_text(encoding="utf-8").splitlines() if ln.strip()]
        assert (hold["step"], hold["admitted"]) == ("command", admitted), hold
        assert _history(root)[-1]["size"] == kind
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "remote_check or remote_apart or books_by_its_own" -p no:randomly 2>&1 | tail -15
Exit: 0
Output:
    <path-to-clone>/.claude/worktrees/577-remote-check-books-remote-cores/tests/test_machine.py:5122: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_command_kind_reads_a_remote_check[./check.sh --round --remote-False-remote]
    FAILED tests/test_machine.py::test_command_kind_reads_a_remote_check[cd /x && bash check.sh --remote 2>&1 | tail -5-False-remote]
    FAILED tests/test_machine.py::test_command_kind_reads_a_remote_check[./check.sh --round-False-suite]
    FAILED tests/test_machine.py::test_command_kind_reads_a_remote_check[./check.sh --round-True-suite]
    FAILED tests/test_machine.py::test_command_kind_reads_a_remote_check[uv run --quiet --script /p/plugins/factory/scripts/factory.py check 577-True-remote]
    FAILED tests/test_machine.py::test_command_kind_reads_a_remote_check[uv run --quiet --script /p/plugins/factory/scripts/factory.py check 577-False-suite]
    FAILED tests/test_machine.py::test_command_kind_reads_a_remote_check[./check.sh --remote && uv run --group dev pytest -q-False-suite]
    FAILED tests/test_machine.py::test_command_kind_reads_a_remote_check[echo --remote && ./check.sh-False-suite]
    FAILED tests/test_machine.py::test_command_kind_reads_a_remote_check[uv run --group dev pytest tests/test_x.py -q-True-small]
    FAILED tests/test_machine.py::test_a_remote_command_books_by_its_own_rows[./check.sh --round --remote-False-remote-weight]
    FAILED tests/test_machine.py::test_a_remote_command_books_by_its_own_rows[./factory.py check 008-True-remote-weight]
    11 failed, 2 passed, 529 deselected in 2.64s

### Call 19

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "remote_check or remote_apart or books_by_its_own or command_kind or small_command or by_size" -p no:randomly 2>&1 | tail -5
Exit: 0
Output:
    ........................................                                 [100%]
    40 passed, 502 deselected in 2.22s

### Call 20

Command:
    python3 - <<'EOF'
    p='tests/test_factory_gate.py'
    s=open(p).read()
    anchor='@pytest.mark.parametrize("case", ["red", "edits"])\ndef test_a_check_whose_remote_decides_returns_its_exit'
    new='''def test_a_checks_fallback_holds_the_gates_cores(tmp_path, capfd, monkeypatch) -> None:
        """577: a builder's `check` whose remote says a clean 75 runs here under a gate's hold of its
        own, less the session's held agent slot, and the hold declares its cores, the gate's share,
        so `_reserved_cores()` books what the local run uses while it runs."""
        root = _change(tmp_path)
        seen = tmp_path / "fallback"
        _remote_config(root, "true", "exit 75", check=_seen_holds(root, seen))
        _cores(monkeypatch, 18)
        monkeypatch.setenv(factory.MACHINE_HELD, "1")
        assert factory.cmd_check(root, "008") == 0, capfd.readouterr()
        holds, cpus = _read_holds(seen)
        assert [(h["kind"], h["step"], h["weight"], h["cores"]) for h in holds] == [
            ("gate", "check", 3, 12)
        ], holds
        assert cpus == "12", "a gate's share"


    '''
    assert anchor in s
    s=s.replace(anchor,new+anchor,1)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_gate.py -k "fallback_holds or remote_says_75" -p no:randomly 2>&1 | tail -5
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 198 deselected in 0.70s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "remote_check or books_by_its_own" -p no:randomly 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: assert 'suite' == 'remote'
    E
    E         - remote
    E         + suite
    E       AssertionError: assert 'suite' == 'remote'
    E
    E         - remote
    E         + suite
    E       AssertionError: {'change': '008-reopen-drafts', 'kind': 'agent', 'step': 'command', 'weight': 1, ...}
    E       assert ('command', 'fit') == ('command', 'weight')
    E
    E         At index 1 diff: 'fit' != 'weight'

### Call 22

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "remote_check or books_by_its_own" -p no:randomly 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'kind': 'agent', 'step': 'command', 'weight': 1, ...}
    E       assert ('command', 'fit') == ('command', 'weight')
    E
    E         At index 1 diff: 'fit' != 'weight'
    E         Use -v to get more diff
    FAILED tests/test_machine.py::test_a_remote_command_books_by_its_own_rows[./factory.py check 008-True-remote-weight]
    1 failed, 11 passed, 530 deselected in 1.42s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "remote_apart" -p no:randomly 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: assert 0.1 == 6.0
    E        +  where 0.1 = <function measured_cores at 0x10b324ae0>([{'step': 'command', 'level': 'normal', 'cores': 6.0, 'at': '2026-12-14T00:00:00Z', ...}, {'step': 'command', 'level':...6-12-14T00:00:00Z', ...}, {'step': 'command', 'level':
    E        +    where <function measured_cores at 0x10b324ae0> = <module 'factory_machine_pool' from '<path-to-clone>/.claude/worktrees/577-remote-check-books-remote-cores/plugins/factory/scripts/machine_pool.py'>.meas
    FAILED tests/test_machine.py::test_measured_cores_keeps_remote_apart - Assert...
    1 failed, 541 deselected in 0.22s

### Call 24

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "remote_apart" -p no:randomly 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert 6.0 is None
    E        +  where 6.0 = <function measured_cores at 0x10776ba60>([{'step': 'command', 'level': 'normal', 'cores': 6.0, 'at': '2026-12-14T00:00:00Z', ...}, {'step': 'command', 'level':...6-12-14T00:00:00Z', ...}, {'step': 'command', 'level':
    E        +    where <function measured_cores at 0x10776ba60> = <module 'factory_machine_pool' from '<path-to-clone>/.claude/worktrees/577-remote-check-books-remote-cores/plugins/factory/scripts/machine_pool.py'>.meas

### Call 25

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "remote_apart" -p no:randomly 2>&1 | tail -1; grep -n '"cores": cores if cores is not None else used\["share"\]' plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
    1 passed, 541 deselected in 0.09s
    712:            "cores": cores if cores is not None else used["share"],

### Call 26

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "fallback_holds" -p no:randomly 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: [{'change': '008-reopen-drafts', 'kind': 'gate', 'step': 'check', 'weight': 3, ...}]
    E       assert [('gate', 'check', 3, None)] == [('gate', 'check', 3, 12)]
    E
    E         At index 0 diff: ('gate', 'check', 3, None) != ('gate', 'check', 3, 12)

### Call 27

Command:
    git grep -n -E "\`suite\` and a \`small\`|\"small\"|suite.*small|small.*suite" -- docs README.md plugins/factory/README.md plugins/factory/scripts scripts .sdlc/*.md | grep -v "^tests"
Exit: 0
Output:
    .sdlc/DIRECTION.md:158:### ~~M19. The suite and the nits stay small~~ Done: 191, 173, 192 and 166
    plugins/factory/README.md:522:  never the suite's, any other command what small ones used, about a core. A `remote` check that
    plugins/factory/scripts/factory.py:9647:# An agent's command sized by its kind (566): what a `suite` and a `small` one have used are
    plugins/factory/scripts/factory.py:9708:    found = "small"

### Call 28

Command:
    sed -n 9647,9649p plugins/factory/scripts/factory.py; sed -n 9,15p plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
    # An agent's command sized by its kind (566): what a `suite` and a `small` one have used are
    # measured apart, so a quick command never reserves what a full run used. The words that end one
    # command in a script, and `pytest`'s short options that take the next word as their value.
    **Weights.** A step's fixed weight is the plugin's alone, a pure function of the pool
    (`step_weight()`): a gate and an accept `GATE_SHARE` of it, an agent 1, a UI reviewer 2, each
    between 1 and the pool. A step admitted by measured fit takes `fit_weight()` instead, its cores'
    share of the pool from the 90th percentile of its step and level's last runs in `MACHINE_HISTORY`
    (an agent's command's of its size, 566; `measured_cores()`), never above its fixed weight, and
    falls back to the fixed weight with no history or no CPU reading. A gate on its fixed weight
    holds the gates' one turn, slot 0 (`gate_turns()`); an agent locks only the top of the pool

### Call 29

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py plugins/factory/scripts/machine_pool.py tests/test_machine.py tests/test_factory_gate.py && uv run --group dev ruff check plugins/factory/scripts tests/test_machine.py tests/test_factory_gate.py && uv run --group dev pytest -q tests/test_machine.py tests/test_factory_gate.py tests/test_modules.py -n 4
Exit: 1
Output:
    4 files left unchanged
    E501 Line too long (110 > 100)
        --> plugins/factory/scripts/factory.py:9648:101
         |
    9647 | # An agent's command sized by its kind (566): what a `suite`, a `small` one and a `remote` one (577)
    9648 | # have used are measured apart, so a quick command never reserves what a full run used. The words that end one
         |                                                                                                     ^^^^^^^^^^
    9649 | # command in a script, and `pytest`'s short options that take the next word as their value.
    9650 | COMMAND_ENDS = frozenset({"&&", "||", ";", "|", "&", "(", ")", ";;", "|&"})
         |

    Found 1 error.

### Call 30

Command:
    uv run --group dev ruff check plugins/factory/scripts tests/test_machine.py tests/test_factory_gate.py && uv run --group dev ruff format --check plugins/factory/scripts tests && uv run --group dev pytest -q tests/test_machine.py tests/test_factory_gate.py tests/test_modules.py -n 4
Exit: 1
Output:
    E501 Line too long (104 > 100)
        --> plugins/factory/scripts/factory.py:9649:101
         |
    9647 | # An agent's command sized by its kind (566): what a `suite`, a `small` one and a `remote` one (577)
    9648 | # have used are measured apart, so a quick command never reserves what a full run used. The words
    9649 | # that end one command in a script, and `pytest`'s short options that take the next word as their value.
         |                                                                                                     ^^^^
    9650 | COMMAND_ENDS = frozenset({"&&", "||", ";", "|", "&", "(", ")", ";;", "|&"})
    9651 | PYTEST_VALUED = frozenset({"-k", "-m", "-p", "-o", "-c", "-W", "--dist", "--maxfail", "--tb",
         |

    Found 1 error.

### Call 31

Command:
    uv run --group dev ruff check plugins/factory/scripts tests/test_machine.py tests/test_factory_gate.py && uv run --group dev ruff format --check plugins/factory/scripts tests && uv run --group dev pytest -q tests/test_machine.py tests/test_factory_gate.py tests/test_modules.py -n 4
Exit: 0
Output:
    All checks passed!
    215 files already formatted
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  7%]
    ........................................................................ [ 15%]
    ........................................................................ [ 22%]
    ........................................................................ [ 30%]
    ........................................................................ [ 38%]
    ........................................................................ [ 45%]
    ........................................................................ [ 53%]
    ........................................................................ [ 61%]
    ........................................................................ [ 68%]
    ........................................................................ [ 76%]
    ........................................................................ [ 84%]
    ........................................................................ [ 91%]
    ........................................................................ [ 99%]
    .....                                                                    [100%]
    941 passed in 38.43s

### Call 32

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 577
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/577-remote-check-books-remote-cores/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

## Run 2

Session: 568a87b5-6160-4572-88bc-7e1bc06a4535
Task: mend
Replaced: 0930d2323fe0500c

### Call 1

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "remote_check or remote_apart or books_by_its_own or command_kind or small_command or by_size" -p no:randomly
Exit: 0
Output:
    ........................................                                 [100%]
    40 passed, 502 deselected in 1.94s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "fallback_holds or remote_says_75" -p no:randomly
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 198 deselected in 0.56s

### Call 3

Command:
    git grep -n -E "\`suite\` and a \`small\`|\"small\"|suite.*small|small.*suite" -- docs README.md plugins/factory/README.md plugins/factory/scripts scripts .sdlc/*.md
Exit: 0
Output:
    .sdlc/DIRECTION.md:158:### ~~M19. The suite and the nits stay small~~ Done: 191, 173, 192 and 166
    plugins/factory/README.md:522:  never the suite's, any other command what small ones used, about a core. A `remote` check that
    plugins/factory/scripts/factory.py:9647:# An agent's command sized by its kind (566): what a `suite`, a `small` one and a `remote` one (577)
    plugins/factory/scripts/factory.py:9709:    found = "small"

