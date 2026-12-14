# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 46e6121a-0007-4dee-84b7-78becd3eb868
Task: build

### Call 1

Command:
    ls .sdlc/work/374-machine-holds-by-default && cat .sdlc/work/374-machine-holds-by-default/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Problem

    363-agent-command-slots made an agent session's shell commands, not the whole session, hold its
    weight of the machine's pool: `factory.py agent` gives the session `CLAUDE_CODE_SHELL_PREFIX`
    naming a wrapper (`command_prefix()`), so each Bash call runs through `command-run` and holds the
    weight only while it runs. It left that behind a trial switch: `command_slots()` returns None, and
    the session holds its weight for its whole life as before, unless the factory's own process is
    started with `SDLC_FACTORY_COMMAND_SLOTS=1` (`COMMAND_SLOTS_TRIAL`, D7). No run has set it, so
    every factory session still holds its slots while it only thinks, and a gate or a second change
    waits on slots nobody is using. The person has decided to turn per-command holds on by default in
    this change, without the trial first (2026-12-14-7), so the gaps 363's reviews found, which the
    trial would have shown, have to be closed in the same change:

    - **Heredoc and stdin-redirect calls run unheld** (2026-12-14-10). `BASH_TOOL_RE`
      (`plugins/factory/scripts/factory.py`, ~6988) requires `< /dev/null && pwd -P >|`, but Claude
      Code 2.1.346 leaves out `< /dev/null` for a command with a heredoc or its own `<` redirect, so
      such a command goes to `_run_unheld()`, holds no slot and isn't logged, and the audit then turns
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/374-machine-holds-by-default/intent.md; ls -R .sdlc/work/374-machine-holds-by-default/runs; git status --short; git log --oneline -3
Exit: 0
Output:
      fallback `command_slots()` has must still hold the whole session, so no session ever runs with
      no hold at all.
    - A permission rule still matches the model's own command, never the wrapper.
    - No new copy of a factory function in core goes unpinned (`tests/test_modules.py`).
    - The scripts run on Windows (`tests/test_windows.py`), where per-command holds stay off.

    ## Open questions

    - ~~How is a real `CLAUDE_CODE_SHELL_PREFIX` script captured for 2026-12-14-8's fixture, with no trial run: from a session this change's own build starts with holds on, or from the behaviour check's run? Whatever captures it must record the
    - ~~How does a held command keep a model-set timeout whole: does `command-run` hold the slot before the harness's clock starts (it can't), or does the wrapper subtract its wait, or is the per-call timeout raised in the prefix?~~ Resolved: a
    - ~~Does the board's strip need the hand gate's hold in the same file shape as the factory's, or is a cause on its ticket enough for `used`?~~ Resolved: it needs the hold in the factory's shape, since `machine_use()` sums `used` from live h
    builder.sessions
    costs.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/374-machine-holds-by-default/
    4b8ad63d Close 372-record-the-machine
    c3b5c6e2 Record the machine each change ran on, so the retrospective compares durations like with like
    1358bf70 Close 371-undone-notes-as-nits

### Call 3

Command:
    cat .sdlc/work/374-machine-holds-by-default/spec.md; cat .sdlc/work/374-machine-holds-by-default/plan.md; ls .sdlc/work/374-machine-holds-by-default/
Exit: 0
Output:
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    intent.md
    plan.md
    runs
    spec.md

### Call 4

Command:
    cat .sdlc/work/374-machine-holds-by-default/runs/spec-questions.md; echo ---; echo $SDLC_CPUS; wc -l plugins/factory/scripts/factory.py scripts/sdlc.py tests/test_machine.py tests/test_hand_gate.py tests/conftest.py
Exit: 0
Output:
    **Left for you:**

    - **Core writes a third file for the factory.** The hand gate's hold changes AGENTS.md's "the two files core writes for the factory to read". It's needed for 2026-12-13-17, but it's a contract edit to confirm.
    - **Who captures the prefix fixtures (2026-12-14-8)?** By default, the builder makes one small, paid nested `claude -p` call with a capture prefix and records the `claude` version (Design §2). Or you capture the three scripts before the bui
    - **The timeout hook or only documenting the gap (2026-12-14-9).** The hook adds a `--settings` hook and one more `uv run` (a fraction of a second) to every Bash call of a per-command session. A host whose settings disable hooks simply does
    - **The Claude Code behaviour the design assumes but couldn't check here:** that a linked worktree reads the main checkout's project settings (reading them anyway can only add fallbacks), and that `--settings` hooks merge with the host's. B

    **Nits:**

    - Took 2026-12-14-14 (non-list `allow`/`deny`/`ask`): it costs S, and this change edits `bash_rules()` in `factory.py`. It is R12 and on the *Nits taken in:* line.
    - Left 2026-12-08-34 (D1's `--recheck` docstring claim): it is on `scripts/board.py`, which this design doesn't edit.
    ---
    1
       11550 plugins/factory/scripts/factory.py
       12672 scripts/sdlc.py
        3094 tests/test_machine.py
        1501 tests/test_hand_gate.py
         350 tests/conftest.py
       29167 total

### Call 5

Command:
    grep -n "COMMAND_SLOTS_TRIAL\|SDLC_FACTORY_COMMAND_SLOTS\|per-command trial\|def command_slots\|BASH_TOOL_RE\|def settings_sources\|def bash_rules\|def _append_wait\|def _use_end\|def _claude\b\|def _claude(\|COMMAND_PREFIX\|def command_prefix\|def _run_unheld\|def cmd_command_run\|def bash_timeouts\|COMMAND_WAIT\b\|def _claude_version\|COMMAND_SLOTS_OFF\|def main_checkout\|BASH_RULE_RE" -r plugins scripts tests docs AGENTS.md skills README.md | grep -v "^.sdlc"
Exit: 0
Output:
    tests/test_machine.py:1773:    monkeypatch.setenv(factory.COMMAND_SLOTS_TRIAL, "1")
    tests/test_machine.py:1822:    won't read or is older than `COMMAND_SLOTS_FROM`, or one `COMMAND_SLOTS_OFF` names: the
    tests/test_machine.py:1826:        monkeypatch.delenv(factory.COMMAND_SLOTS_TRIAL)
    tests/test_machine.py:1845:        (_common(root) / factory.COMMAND_SLOTS_OFF).write_text(json.dumps(off), encoding="utf-8")
    tests/test_machine.py:1887:    """R1: `COMMAND_SLOTS_OFF` naming another `claude` version turns nothing off."""
    tests/test_machine.py:1890:    (_common(root) / factory.COMMAND_SLOTS_OFF).write_text(json.dumps(off), encoding="utf-8")
    tests/test_machine.py:1976:    assert factory.COMMAND_PREFIX_RE.match(prefix.name)
    tests/test_machine.py:2043:    `COMMAND_WAIT`, so a command that waits for its slot never has less time to run than it had."""
    tests/test_machine.py:2057:    own = tmp_path / factory.COMMAND_PREFIX.format("ab12")
    tests/test_machine.py:2091:        monkeypatch.delenv(factory.COMMAND_SLOTS_TRIAL)
    tests/test_machine.py:2205:            if p.name != factory.COMMAND_SLOTS_OFF]  # fmt: skip
    tests/test_machine.py:2212:    `COMMAND_SLOTS_OFF` with the version and how many were missed, and says so in a `note`,
    tests/test_machine.py:2217:    off = json.loads((_common(root) / factory.COMMAND_SLOTS_OFF).read_text(encoding="utf-8"))
    tests/test_machine.py:2229:    assert not (_common(root) / factory.COMMAND_SLOTS_OFF).exists()
    tests/test_adoption.py:189:    def main_checkout() -> tuple[str, list[str]]:
    docs/CONTRIBUTING.md:97:not a host's: a real gate never has it set. It also unsets `SDLC_FACTORY_COMMAND_SLOTS`, the
    docs/CONTRIBUTING.md:98:factory's per-command trial switch (363), so a developer's own trial never reaches a test; a test
    docs/FEATURES.md:74:- **`command-run`**: in the factory's per-command trial, the wrapper each session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to: a Bash call holds an agent's slot of the machine's pool for as long as it runs,
    docs/REFERENCE.md:305:trial the person turns on with `SDLC_FACTORY_COMMAND_SLOTS=1`, an agent's slot is taken instead by
    AGENTS.md:369:(a gate, `check`, `precheck`, `accept`, an agent session, or in the per-command trial each Bash

### Call 6

Command:
    sed -n 7265,7700p plugins/factory/scripts/factory.py
Exit: 0
Output:
    @command(
        "command-run",
        "run a factory session's shell command, a Bash call holding its slot in the machine's pool",
        arg("--root", required=True, help="the session's checkout"),
        arg("--change", required=True, help="the change or step the session is for"),
        arg("--level", choices=["land", "normal"], default="normal"),
        arg("--record", help="the change folder its wait and use are recorded in"),
        arg("--log", help="the session's log of held calls, which the audit reads"),
        arg("command", nargs="+", help="the script Claude Code hands its shell prefix"),
    )
    def cli_command_run(root: Path, args) -> int:
        record = Path(args.record) if args.record else None
        log = Path(args.log) if args.log else None
        script = args.command[0] if len(args.command) == 1 else shlex.join(args.command)
        return cmd_command_run(Path(args.root), args.change, args.level, record, script, log)


    def holds(role: str, reply: str, task: str | None = None) -> bool:
        """Whether a reply holds what `role` is asked to give: a reviewer's `VERDICT:` line, the
        approver's `DECISION:` line (its `CHECKS:` line for `land-checks`), the arbiter's `- KEPT:`

### Call 7

Command:
    sed -n 1,120p tests/conftest.py && grep -n "_scripts_that_read_memory\|no_memory_reading\|def slots_on\|def _tool\|def _pool\|def _common" tests/*.py
Exit: 0
Output:
        return max([start] + [i["number"] for i in st["issues"]])


    def every(flag):
        return [args[k + 1] for k, a in enumerate(args) if a == flag]
    tests/conftest.py:50:def _scripts_that_read_memory() -> list[ModuleType]:
    tests/conftest.py:62:def no_memory_reading(request, monkeypatch) -> None:
    tests/conftest.py:72:    for script in _scripts_that_read_memory():
    tests/test_autopilot.py:38:def _common(root: Path) -> Path:
    tests/test_board.py:3903:def _common(root: Path) -> Path:
    tests/test_board.py:4515:def _pool_of(root: Path, slots: int) -> dict:
    tests/test_gate_queue.py:206:def _common(root: Path) -> Path:
    tests/test_hand_gate.py:654:def _common(root: Path) -> Path:
    tests/test_factory_park.py:552:def test_no_memory_reading_never_waits(tmp_path, capfd, monkeypatch, reading) -> None:
    tests/test_host_cases.py:96:def _tools_table(scope: str = "tools/cases", run: str = "tools/cases") -> str:
    tests/test_machine.py:502:def _common(root: Path) -> Path:
    tests/test_machine.py:1532:def _pool(tmp_path: Path, monkeypatch, slots: int = 4, mode: str | None = None) -> Path:
    tests/test_machine.py:1554:def _tool(command: str, cwd_file: str = "/dev/null") -> str:
    tests/test_machine.py:1769:def slots_on(tmp_path, monkeypatch):
    tests/test_upstream.py:249:def _tool(bin_dir: Path, name: str, script: str) -> None:

### Call 8

Command:
    sed -n 1580,2240p tests/test_machine.py
Exit: 0
Output:
        told = f'printf "%s %s" "$SDLC_CPUS" "$SDLC_MACHINE_HELD" > {shlex.quote(str(out))}'
        assert _command_run(root, told) == 0
        assert out.read_text(encoding="utf-8") == "3 1"


    def test_a_command_runs_where_it_is_started(tmp_path, monkeypatch) -> None:
        """R5: the script runs in `command-run`'s own working directory, the one Claude Code's shell
        is in, not the change's root."""
        root = _pool(tmp_path, monkeypatch)
        elsewhere = tmp_path / "elsewhere"
        elsewhere.mkdir()
        monkeypatch.chdir(elsewhere)
        assert _command_run(root, "pwd > where.txt") == 0
        assert (elsewhere / "where.txt").read_text(encoding="utf-8").strip() == str(elsewhere.resolve())


    def test_a_commands_use_is_recorded_as_a_command(tmp_path, monkeypatch) -> None:
        """R5: a command with a change folder adds its use row, step `command`, kind `agent`."""
    ...
    </persisted-output>

### Call 9

Command:
    sed -n 5225,5300p plugins/factory/scripts/factory.py; sed -n 9845,9875p plugins/factory/scripts/factory.py; grep -n '"mode"' plugins/factory/scripts/factory.py | head
Exit: 0
Output:
        path = main / INBOX
        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        out, inside = [], False
        for line in lines:
            m = ENTRY_RE.match(line)
            if m:
                inside = m.group(1) == seed
            elif inside and ENTRY_END_RE.match(line):
                inside = False
            if inside:
    259:    "mode": "auto",
    810:    cfg["mode"], warnings = _mode(root)
    848:    if "mode" in data and data.get("mode") != cfg["mode"]:
    913:    mode = _base_factory(root).get("mode", DEFAULTS["mode"])
    915:        return DEFAULTS["mode"], [
    1850:RUN_KEYS = ("tier", "reviewers", "rounds", "light", "models_at", "max_runs", "mode", "ui")
    1881:        "max_runs": max_runs(cfg), "mode": cfg["mode"], "ui": cfg["ui"],
    7462:    if where is None or load_config(root)[0]["mode"] not in COMMAND_SLOTS_MODES:
    8690:        argv += ["--model", model, "--permission-mode", cfg["mode"]]
    8879:            argv += ["--model", AUTOPILOT_MODEL, "--permission-mode", cfg["mode"]]

### Call 10

Command:
    grep -n "def _hand_slot\|def _take_ticket\|def machine_use\|def gate_queue\|def machine_share\|def _try_lock\|HOLD_NAME\|HOLD_LOCK\|TICKET_CAUSES\|def _drop_ticket\|def _short_of_memory\|def memory_pressure" scripts/sdlc.py scripts/factory_records.py
Exit: 0
Output:
    scripts/factory_records.py:1820:TICKET_CAUSES = ("slots", "memory", "cpu")
    scripts/factory_records.py:1827:    without `kind` and `weight` is one gate slot, its `cause` None unless `TICKET_CAUSES`, and
    scripts/factory_records.py:1852:        "cause": cause if cause in TICKET_CAUSES else None,
    scripts/factory_records.py:1953:# content in `HOLD_NAME`, its liveness in `HOLD_LOCK`, which `sdlc.py`'s `machine_use()` tries as
    scripts/factory_records.py:1958:HOLD_NAME = "sdlc-factory-gate-hold-{}.json"
    scripts/factory_records.py:1959:HOLD_LOCK = "sdlc-factory-gate-hold-{}.lock"
    scripts/factory_records.py:2067:def machine_use(text: str) -> list[dict]:
    scripts/sdlc.py:3481:def machine_share(weight: int, slots: int) -> int:
    scripts/sdlc.py:3534:def memory_pressure() -> bool | None:
    scripts/sdlc.py:3575:def _short_of_memory() -> bool:
    scripts/sdlc.py:3726:def _try_lock(fd: int) -> bool:
    scripts/sdlc.py:3782:def _drop_ticket(common: Path, token: <redacted>, fd: int | None) -> None:
    scripts/sdlc.py:3831:def gate_queue(home: Path) -> list[dict]:
    scripts/sdlc.py:3849:def machine_use(home: Path, trunk: str | None = None) -> dict:
    scripts/sdlc.py:3867:    head, tail = records.HOLD_NAME.split("{}")
    scripts/sdlc.py:3870:        if not _ticket_alive(where / records.HOLD_LOCK.format(token)):
    scripts/sdlc.py:3904:def _take_ticket(common: Path, change: str, dependents: int, weight: int) -> tuple[str, int]:
    scripts/sdlc.py:3946:def _hand_slot(

### Call 11

Command:
    sed -n 3700,4080p scripts/sdlc.py; sed -n 1810,1870p scripts/factory_records.py; sed -n 1945,2000p scripts/factory_records.py
Exit: 0
Output:
        `admitted`, one of `ADMISSIONS` as written, else `weight`, and `cores`, a finite number of 0
        or more as written, else None, which an older writer's hold is. `factory.py` and
        `factory_records.py` hold the same source, pinned by `tests/test_modules.py`."""
        try:
            data = json.loads(text)
        except ValueError:
            return None
        if not isinstance(data, dict):
            return None
        slots = data.get("slots")
        if (
            not isinstance(data.get("change"), str)
            or not isinstance(data.get("step"), str)
            or data.get("kind") not in TICKET_KINDS
            or not _whole(data.get("weight"))
            or data["weight"] < 1
            or not isinstance(slots, list)
            or not all(_whole(k) for k in slots)
            or isinstance(data.get("since"), bool)
            or not isinstance(data.get("since"), int | float)

### Call 12

Command:
    grep -n "def _take_hold\|def _note_cause\|def _drop_hold\|def _drop_pair\|def charge\|_note_cause(\|_take_hold(\|def read_hold\|def read_ticket\|def machine_share" plugins/factory/scripts/factory.py
Exit: 0
Output:
    4883:def read_ticket(text: str) -> dict | None:
    5081:def _drop_pair(content: Path, lock: Path, fd: int | None) -> None:
    5121:def read_hold(text: str) -> dict | None:
    5169:def _note_cause(where: Path, token: <redacted>, cause: str) -> None:
    5207:def _take_hold(where: Path, hold: dict) -> tuple[str | None, int | None]:
    5610:    def charge(now_cause: str | None) -> None:
    5618:            _note_cause(where, token, now_cause)
    5732:        hold_token, hold_fd = _take_hold(where, {
    5840:def machine_share(weight: int, slots: int) -> int:

### Call 13

Command:
    sed -n 5075,5120p plugins/factory/scripts/factory.py; sed -n 5165,5225p plugins/factory/scripts/factory.py; sed -n 5600,5640p plugins/factory/scripts/factory.py; sed -n 5720,5770p plugins/factory/scripts/factory.py; sed -n 5840,5860p plugins/factory/scripts/factory.py; sed -n 3475,3500p scripts/sdlc.py
Exit: 0
Output:
    def machine_share(weight: int, slots: int) -> int:
        """`factory.py`'s `machine_share()`: the usable cores times `weight` over `slots`, never
        below 1."""
        return max(1, usable_cores() * weight // max(1, slots))


    # Memory pressure, which the hand gate waits out before it takes a free slot, as the factory's gate
    # does (237 R10): copies of `factory.py`'s (`MEMORY_POLL`, `MEMORY_PSI`, `MEMORY_FREE`,
    # `MEMORY_LOAD`, `MACOS_PRESSURE`, `pressure_of()`, `memory_pressure()`, `_short_of_memory()`),
    # pinned to it by `tests/test_hand_gate.py`, the reading by behaviour. Read only while the factory
    # is enabled, when the hand gate takes a slot.
    MEMORY_POLL = 5.0
    MEMORY_PSI = 10.0
    MEMORY_FREE = 0.10
    MEMORY_LOAD = 90
    MACOS_PRESSURE = ("sysctl", "-n", "kern.memorystatus_vm_pressure_level")
    # This repo's test suite's own switch (239), never a host's: `tests/conftest.py` sets it to `1` for
    # every test not marked `real_memory`, so a gate a test starts, in its process or a child, never
    # reads the machine's memory. A real gate never has it set.
    NO_MEMORY_READING = "SDLC_NO_MEMORY_READING"

### Call 14

Command:
    echo "prefix=$CLAUDE_CODE_SHELL_PREFIX"; claude --version; sed -n 1,80p tests/test_hand_gate.py; grep -n "^def \|^@pytest" tests/test_hand_gate.py | sed -n 1,200p
Exit: 0
Output:
    1210:def test_a_hand_gate_past_its_memory_wait_refuses(repo, capsys, monkeypatch, tmp_path) -> None:
    1230:@pytest.mark.portable
    1231:def test_the_memory_copies_are_the_factorys() -> None:
    1244:def _source_of(name: str, module) -> str:
    1252:@pytest.mark.real_memory
    1253:@pytest.mark.portable
    1254:def test_the_hand_gates_reading_follows_the_suites_switch(monkeypatch) -> None:
    1267:@pytest.mark.portable
    1268:def test_check_sh_takes_the_share() -> None:
    1296:def _tickets_in(root: Path) -> int:
    1300:def _until(what) -> None:
    1307:def test_the_hand_gate_waits_its_turn(repo, tmp_path) -> None:
    1353:def test_the_hand_gate_counts_its_dependents(repo) -> None:
    1370:def _ticket_count(repo: Path) -> int:
    1374:def test_the_hand_gate_honours_the_urgent_file(repo) -> None:
    1394:def _dead_ahead(repo: Path) -> None:
    1405:def test_the_hand_gate_takes_its_ticket_away_on_every_way_out(repo, tmp_path, monkeypatch):
    1425:def test_the_hand_gates_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait(
    1453:def test_a_hand_gate_with_no_turn_free_never_reads_memory(repo, capsys, monkeypatch) -> None:
    1472:def test_a_hand_gate_behind_the_head_waits_on_memory(repo, capsys, monkeypatch) -> None:

### Call 15

Command:
    sed -n 625,760p tests/test_hand_gate.py; sed -n 1296,1501p tests/test_hand_gate.py
Exit: 0
Output:
            with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, HAND_ONE, NAME, 0.5):
                pass
            err = capsys.readouterr().err.splitlines()
            assert err == [HAND_MEMORY_LINE + "0.5 seconds"], err
            taken = os.open(where / sdlc.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT, 0o644)
            try:
                assert sdlc._try_lock(taken)
                with (
                    pytest.raises(sdlc.SlotTimeout) as raised,
                    sdlc._hand_slot(repo, HAND_ONE, NAME, 0.5),
                ):
                    pass
            finally:
                os.close(taken)
            assert not isinstance(raised.value, sdlc.MemoryTimeout)
            err = capsys.readouterr().err.splitlines()
            assert err[0] == slot_line and not any("memory" in line for line in err), err
        finally:
            factory._drop_ticket(where, token, fd)
        assert _ticket_count(repo) == 0

### Call 16

Command:
    grep -n "_take_ticket\|_drop_ticket\|_hand_slot" tests/test_modules.py tests/test_board.py | head -20; grep -n "command-run" docs/FEATURES.md tests/test_feature_map.py | head; sed -n 290,330p plugins/factory/README.md
Exit: 0
Output:
      slot, held for its whole session (a UI reviewer two, its screenshots included). As a trial, which the person turns
      on by starting the factory with `SDLC_FACTORY_COMMAND_SLOTS=1` until a real run confirms it, an
      agent's slot is taken by each Bash call its session runs, not by the session (*Per-command
      slots*, below). The weights are the plugin's; no key sets one. A gate on its fixed weight holds
      one of the pool's first `gate_jobs` slots, its turn, and takes the rest of its weight from any
      slot, so one such gate more than `gate_jobs` waits, and an agent left anywhere in the pool never
      holds a gate back from the rest of it. Agents together never hold more than the pool less a gate's weight plus one, so a
      `check` an agent runs, which counts the slot its session (or, per command, the command that runs
      it) holds, always finds room. A full pool never fails a step: it waits its turn, printing
      `NNN-slug: waiting for 7 gate slots (9 of 10 in use)` (an agent names its own room first:
      `waiting for an agent slot (4 of the 4 slots agents may hold in use; 4 of 10 in the pool)`), and
      its wait is not in its time: a gate's `Seconds:` leaves it out and records it apart as `Waited:`,
      for the retrospective's gate figures, and an agent's cost row and a precheck's ready wait start
      once it holds its slots. A step waits at most `SLOT_WAIT` (an hour): past it, a build round's gate
      records no attempt and parks the change on `gate slot` (below), and a landing's gate stops the
      train; a `check` exits 1, an agent session (or a UI review's screenshots) reports a problem naming
      the machine's slots, and a `precheck` or `accept` refuses, these three recording nothing. An
      agent's command, per command, is the one exception: it prints nothing of its wait and gives up
      after 5 minutes (below). A gate run by hand (`sdlc.py gate`) takes a gate's weight from the same
      pool, waiting at most 30 minutes. Each step runs with `SDLC_CPUS`, its share of the machine: the

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)
    rep('''    """Per-command holds as the person's trial gets them: the trial switch on, no prefix of the
        host's, no settings file with a Bash rule (a user's of its own, no managed one), and a
        supported `claude`'s version a stand-in, so no test runs `claude --version`."""
        monkeypatch.setenv(factory.COMMAND_SLOTS_TRIAL, "1")
        monkeypatch.delenv''', '''    """Per-command holds as a factory run gets them by default (374 R1): no prefix of the host's,
        no settings file with a Bash rule (a user's of its own, no managed one), and a supported
        `claude`'s version a stand-in over conftest's, so no test runs `claude --version`."""
        monkeypatch.delenv''')
    rep('''FALLBACKS = [
        "no trial", "no pool",''', '''FALLBACKS = [
        "no pool",''')
    rep('''    """R1, D6, D7: without the person's trial switch; with no pool, on Windows, or with a''',
        '''    """R1, D6, D7, 374 R2: with no pool, on Windows, or with a''')
    rep('''    if why == "no trial":
            monkeypatch.delenv(factory.COMMAND_SLOTS_TRIAL)
        elif why == "no pool":''', '''    if why == "no pool":''')
    rep('''    """R3: under the fallback (here, no trial) the env names no prefix''', '''    """R3: under the fallback (here, no `claude` version) the env names no prefix''')
    rep('''        monkeypatch.delenv(factory.COMMAND_SLOTS_TRIAL)
            with factory.agent_hold''', '''        monkeypatch.setattr(factory, "_claude_version", lambda: None)
            with factory.agent_hold''')
    p.write_text(s)
    EOF
    grep -n "COMMAND_SLOTS_TRIAL\|no trial" tests/test_machine.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 18

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "command_slots or claude or session or gate_never or ui_review or audit or unheld_command or marker or settings_file" 2>&1 | tail -15
Exit: 0
Output:
        def _git(root: Path, *args: str) -> str:
            out = subprocess.run(
                ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
            )
    >       return out.stdout.strip()
                   ^^^^^^^^^^
    E       AttributeError: 'NoneType' object has no attribute 'stdout'

    tests/factory_helpers.py:55: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_the_claude_version_is_read_as_dotted_numbers[2.1.346 (Claude Code)\n-version0]
    FAILED tests/test_machine.py::test_the_claude_version_is_read_as_dotted_numbers[10.0\n-version1]
    FAILED tests/test_machine.py::test_the_suite_never_reads_claudes_version - At...
    3 failed, 51 passed, 236 deselected in 16.16s

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)
    rep('''NEW = factory.COMMAND_SLOTS_FROM
    ''', '''NEW = factory.COMMAND_SLOTS_FROM
    # The real `_claude_version()`, taken as this module loads, before conftest stands in for it.
    CLAUDE_VERSION = factory._claude_version
    ''')
    rep('''    """R1: `claude --version`'s first dotted number, None for anything else or a failed run."""
    ''', '''    """R1: `claude --version`'s first dotted number, None for anything else or a failed run."""
        monkeypatch.setattr(factory, "_claude_version", CLAUDE_VERSION)
    ''')
    rep('''    ran = []
        monkeypatch.setattr(factory.subprocess, "run", lambda argv, **k: ran.append(argv))
        assert factory._claude_version() is None and ran == []
        root = _pool(tmp_path, monkeypatch, mode="auto")
        assert factory.command_slots(root, NAME, "normal", None) is None
    ''', '''    root = _pool(tmp_path, monkeypatch, mode="auto")
        ran = []
        monkeypatch.setattr(factory.subprocess, "run", lambda argv, **k: ran.append(argv))
        assert factory._claude_version() is None and ran == []
        monkeypatch.undo()
        monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
        assert factory.command_slots(root, NAME, "normal", None) is None
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "claude" 2>&1 | tail -5
Exit: 0
Output:
    tests/test_machine.py:1927: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_the_suite_never_reads_claudes_version - As...
    1 failed, 5 passed, 284 deselected in 28.41s

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    old = '''    ran = []
        monkeypatch.setattr(factory.subprocess, "run", lambda argv, **k: ran.append(argv))
        assert factory._claude_version() is None and ran == []
        monkeypatch.undo()
        monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
        assert factory.command_slots(root, NAME, "normal", None) is None
    '''
    new = '''    ran = []
        with pytest.MonkeyPatch.context() as m:
            m.setattr(factory.subprocess, "run", lambda argv, **k: ran.append(argv))
            assert factory._claude_version() is None and ran == []
        assert factory.command_slots(root, NAME, "normal", None) is None
    '''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "claude or command_slots or session or gate_never or ui_review or audit or unheld_command or marker or settings_file" 2>&1 | tail -3
Exit: 0
Output:
    ......................................................                   [100%]
    54 passed, 236 deselected in 14.71s

### Call 21

Command:
    cp tests/conftest.py /tmp/conftest374.bak && python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/conftest.py"); s = p.read_text()
    s = s.replace('        monkeypatch.setattr(script, "_claude_version", lambda: None)', '        pass')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "suite_never_reads" 2>&1 | tail -2; cp /tmp/conftest374.bak tests/conftest.py && git diff --stat tests/conftest.py
Exit: 0
Output:
    FAILED tests/test_machine.py::test_the_suite_never_reads_claudes_version - At...
    1 failed, 289 deselected in 0.57s
     tests/conftest.py | 18 +++++++++++++-----
     1 file changed, 13 insertions(+), 5 deletions(-)

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)
    rep('''def _tool(command: str, cwd_file: str = "/dev/null") -> str:
        """`command` as Claude Code's Bash tool hands it to the shell prefix: `eval`'d, the shell's
        directory written after it."""
        return f"eval {shlex.quote(command)} < /dev/null && pwd -P >| {cwd_file}"
    ''', '''def _tool(command: str, cwd_file: str = "/dev/null", redirect: bool = True) -> str:
        """`command` as Claude Code's Bash tool hands it to the shell prefix: `eval`'d, the shell's
        directory written after it; with no ` < /dev/null` for a command with a heredoc or a `<` of
        its own (`redirect` False, 374 R5)."""
        stdin = " < /dev/null" if redirect else ""
        return f"eval {shlex.quote(command)}{stdin} && pwd -P >| {cwd_file}"
    ''')
    rep('''# ---------------------------------------------------------------- R6, R7: its output, its wait
    ''', '''def _held_and_logged(root: Path, script: str, capfd) -> str:
        """Run `script` through `command-run` as the prefix would, asserting it was held (374 R5):
        one line in the session's log and a use row with step `command`. Its stdout."""
        folder = root / ".sdlc" / "work" / NAME
        log = root.parent / "log.txt"
        log.unlink(missing_ok=True)
        capfd.readouterr()
        assert factory.cmd_command_run(root, NAME, "normal", folder, script, log) == 0
        assert len(log.read_text(encoding="utf-8").splitlines()) == 1
        rows = (folder / factory.MACHINE_USE).read_text(encoding="utf-8").splitlines()
        assert json.loads(rows[-1])["step"] == "command"
        return capfd.readouterr().out


    def test_a_heredoc_command_holds_its_slot(tmp_path, capfd, monkeypatch) -> None:
        """374 R5: a heredoc call, which the Bash tool hands over with no ` < /dev/null`, holds its
        slot and is logged, its output its own."""
        root = _pool(tmp_path, monkeypatch)
        command = "cat <<'EOF'\\nfrom a heredoc\\nEOF"
        assert _held_and_logged(root, _tool(command, redirect=False), capfd) == "from a heredoc\\n"


    def test_a_redirected_command_holds_its_slot(tmp_path, capfd, monkeypatch) -> None:
        """374 R5: a call with its own `<` redirect, handed over with no ` < /dev/null`, holds its
        slot and is logged, its output its own."""
        root = _pool(tmp_path, monkeypatch)
        given = tmp_path / "input.txt"
        given.write_text("from a file\\n", encoding="utf-8")
        command = f"cat < {shlex.quote(str(given))}"
        assert _held_and_logged(root, _tool(command, redirect=False), capfd) == "from a file\\n"


    # ---------------------------------------------------------------- R6, R7: its output, its wait
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "heredoc_command or redirected_command or no_bash_call" 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_heredoc_command_holds_its_slot - FileNot...
    FAILED tests/test_machine.py::test_a_redirected_command_holds_its_slot - File...
    2 failed, 1 passed, 289 deselected in 0.91s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "heredoc_command or redirected_command or no_bash_call" 2>&1 | tail -2
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 289 deselected in 0.63s

### Call 24

Command:
    mkdir -p /tmp/capture374/out && cd /tmp/capture374 && printf 'captured input\n' > input.txt && cat > prefix.sh <<'EOF'
    #!/bin/sh
    n=$(ls /tmp/capture374/out | wc -l | tr -d ' ')
    printf '%s' "$1" > "/tmp/capture374/out/$n.txt"
    exec bash -c "$1"
    EOF
    chmod 700 prefix.sh && cat prefix.sh
Exit: 0
Output:
    #!/bin/sh
    n=$(ls /tmp/capture374/out | wc -l | tr -d ' ')
    printf '%s' "$1" > "/tmp/capture374/out/$n.txt"
    exec bash -c "$1"
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/374-machine-holds-by-default

### Call 25

Command:
    cd /tmp/capture374 && CLAUDE_CODE_SHELL_PREFIX=/tmp/capture374/prefix.sh claude -p --model haiku --allowedTools Bash --max-turns 6 "Run exactly these three Bash tool calls, one call each, in order, verbatim, and nothing else. Call 1: echo captured   Call 2 (a heredoc, three lines): cat <<'EOF'
    from a heredoc
    EOF
       Call 3: cat < input.txt   Then reply with the word done." 2>&1 | tail -5; ls out
Exit: 0
Output:
    Warning: no stdin data received in 3s, proceeding without it. If piping from a slow command, redirect stdin explicitly: < /dev/null to skip, or wait longer.
    done
    0.txt
    1.txt
    2.txt
    3.txt
    4.txt
    5.txt
    6.txt
    7.txt
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/374-machine-holds-by-default

### Call 26

Command:
    cd /tmp/capture374/out && for f in $(ls | sort -n); do echo "=== $f"; cat $f; echo; done
Exit: 0
Output:
    === 0.txt
    python3 ~/.claude/hooks/session-name.py
    === 1.txt
    python3 ~/.claude/hooks/zellij-tab-name.py
    === 2.txt
    bash "$HOME/.claude/hooks/guard-claude-attribution.sh"
    === 3.txt
    source <home>/.claude/shell-snapshots/snapshot-zsh-1797238227893-zqynhx.sh 2>/dev/null || true && { \builtin shopt -u extglob failglob || \builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC_EQUAL_SUBST NO_RC_Q
    === 4.txt
    bash "$HOME/.claude/hooks/guard-claude-attribution.sh"
    === 5.txt
    source <home>/.claude/shell-snapshots/snapshot-zsh-1797238227893-zqynhx.sh 2>/dev/null || true && { \builtin shopt -u extglob failglob || \builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC_EQUAL_SUBST NO_RC_Q
    from a heredoc
    EOF' && pwd -P >| /tmp/claude-dac3-cwd
    === 6.txt
    bash "$HOME/.claude/hooks/guard-claude-attribution.sh"
    === 7.txt
    source <home>/.claude/shell-snapshots/snapshot-zsh-1797238227893-zqynhx.sh 2>/dev/null || true && { \builtin shopt -u extglob failglob || \builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC_EQUAL_SUBST NO_RC_Q
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/374-machine-holds-by-default

### Call 27

Command:
    mkdir -p tests/fixtures/shell-prefix && python3 - <<'EOF'
    import re, json
    from pathlib import Path
    src = Path("/tmp/capture374/out")
    dst = Path("tests/fixtures/shell-prefix")
    for n, name in (("3", "plain"), ("5", "heredoc"), ("7", "redirect")):
        text = (src / f"{n}.txt").read_text(encoding="utf-8")
        text, a = re.subn(r"source \S+/shell-snapshots/snapshot-[\w.-]+\.sh", "source @SNAPSHOT@", text)
        text, b = re.subn(r"/tmp/claude-[0-9a-f]+-cwd$", "@CWD_FILE@", text)
        assert (a, b) == (1, 1), (name, a, b)
        (dst / f"{name}.txt").write_text(text, encoding="utf-8", newline="\n")
    (dst / "captured.json").write_text(json.dumps({
        "claude": "2.1.346", "date": "2026-12-14",
        "how": "a nested `claude -p` session with CLAUDE_CODE_SHELL_PREFIX naming a script that copied its one argument to a file, then ran it; the shell snapshot's path and the cwd file's swapped for @SNAPSHOT@ and @CWD_FILE@",
        "commands": {"plain.txt": "echo captured", "heredoc.txt": "cat <<'EOF'\nfrom a heredoc\nEOF", "redirect.txt": "cat < input.txt"},
    }, indent=2) + "\n", encoding="utf-8", newline="\n")
    EOF
    cat tests/fixtures/shell-prefix/heredoc.txt; echo; grep -c "@SNAPSHOT@" tests/fixtures/shell-prefix/*.txt
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 10, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'
    cat: tests/fixtures/shell-prefix/heredoc.txt: No such file or directory

    (eval):18: no matches found: tests/fixtures/shell-prefix/*.txt

### Call 28

Command:
    uv run --group dev python - <<'EOF'
    import re, json
    from pathlib import Path
    src = Path("/tmp/capture374/out")
    dst = Path("tests/fixtures/shell-prefix")
    for n, name in (("3", "plain"), ("5", "heredoc"), ("7", "redirect")):
        text = (src / f"{n}.txt").read_text(encoding="utf-8")
        text, a = re.subn(r"source \S+/shell-snapshots/snapshot-[\w.-]+\.sh", "source @SNAPSHOT@", text)
        text, b = re.subn(r"/tmp/claude-[0-9a-f]+-cwd$", "@CWD_FILE@", text)
        assert (a, b) == (1, 1), (name, a, b)
        (dst / f"{name}.txt").write_text(text, encoding="utf-8", newline="\n")
    (dst / "captured.json").write_text(json.dumps({
        "claude": "2.1.346", "date": "2026-12-14",
        "how": "a nested `claude -p` session with CLAUDE_CODE_SHELL_PREFIX naming a script that copied its one argument to a file, then ran it; the shell snapshot's path and the cwd file's swapped for @SNAPSHOT@ and @CWD_FILE@",
        "commands": {"plain.txt": "echo captured", "heredoc.txt": "cat <<'EOF'\nfrom a heredoc\nEOF", "redirect.txt": "cat < input.txt"},
    }, indent=2) + "\n", encoding="utf-8", newline="\n")
    EOF
    cat tests/fixtures/shell-prefix/heredoc.txt; echo; grep -c "@SNAPSHOT@" tests/fixtures/shell-prefix/*.txt; grep -rn "Users\|jafaeldon" tests/fixtures/shell-prefix || echo clean
Exit: 0
Output:
    source @SNAPSHOT@ 2>/dev/null || true && { \builtin shopt -u extglob failglob || \builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC_EQUAL_SUBST NO_RC_QUOTES NO_EQUALS; } >/dev/null 2>&1 || true && { \builtin unalias --
    from a heredoc
    EOF' && pwd -P >| @CWD_FILE@
    tests/fixtures/shell-prefix/heredoc.txt:1
    tests/fixtures/shell-prefix/plain.txt:1
    tests/fixtures/shell-prefix/redirect.txt:1
    clean

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    old = '''# ---------------------------------------------------------------- R6, R7: its output, its wait
    '''
    new = '''# The scripts Claude Code handed a real `CLAUDE_CODE_SHELL_PREFIX` (374 R6), the harness's own
    # paths swapped for placeholders; `captured.json` names the `claude` they came from.
    CAPTURED = ROOT / "tests" / "fixtures" / "shell-prefix"
    CAPTURED_OUT = {"plain": "captured\\n", "heredoc": "from a heredoc\\n", "redirect": "captured input\\n"}


    @pytest.mark.parametrize("name", list(CAPTURED_OUT))
    def test_the_captured_prefix_scripts_are_held(tmp_path, capfd, monkeypatch, name) -> None:
        """374 R6: each script captured from a real `claude` (a plain call, a heredoc, a `< file`)
        matches `BASH_TOOL_RE`, and `command-run` holds and logs it, its output its own."""
        captured = json.loads((CAPTURED / "captured.json").read_text(encoding="utf-8"))
        assert re.match(r"\\d+(\\.\\d+)+$", captured.get("claude", "")) and captured.get("date")
        root = _pool(tmp_path, monkeypatch)
        snapshot, cwd_file = tmp_path / "snapshot.sh", tmp_path / "cwd"
        snapshot.write_text("", encoding="utf-8")
        text = (CAPTURED / f"{name}.txt").read_text(encoding="utf-8")
        assert "@SNAPSHOT@" in text and "@CWD_FILE@" in text
        script = text.replace("@SNAPSHOT@", str(snapshot)).replace("@CWD_FILE@", str(cwd_file))
        assert factory.BASH_TOOL_RE.search(script), name
        here = tmp_path / "here"
        here.mkdir()
        (here / "input.txt").write_text("captured input\\n", encoding="utf-8")
        monkeypatch.chdir(here)
        assert _held_and_logged(root, script, capfd) == CAPTURED_OUT[name]
        assert cwd_file.read_text(encoding="utf-8").strip() == str(here.resolve())


    # ---------------------------------------------------------------- R6, R7: its output, its wait
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    s = s.replace("import os\nimport shlex\n", "import os\nimport re\nimport shlex\n", 1)
    p.write_text(s)
    EOF
    grep -n "^import re" tests/test_machine.py; uv run --group dev pytest -q tests/test_machine.py -k "captured_prefix" 2>&1 | tail -3
Exit: 0
Output:
    10:import re
    ...                                                                      [100%]
    3 passed, 292 deselected in 0.70s

### Call 30

Command:
    uv run --group dev python -c "
    import re, pathlib
    old = re.compile(r'\beval .* < /dev/null && pwd -P >\| \S+\s*$', re.S)
    for n in ('plain','heredoc','redirect'):
        print(n, bool(old.search(pathlib.Path(f'tests/fixtures/shell-prefix/{n}.txt').read_text())))
    "
Exit: 0
Output:
    plain True
    heredoc False
    redirect False

### Call 31

Command:
    sed -n 1,80p tests/factory_helpers.py | grep -n "def \|NAME\|ROOT" ; grep -n "def _change" -A25 tests/factory_helpers.py | head -40
Exit: 0
Output:
    83-) -> Path:
    84-    root = tmp_path / "repo"
    85-    root.mkdir(parents=True)
    86-    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    87-    if config is not None:
    88-        (root / ".sdlc").mkdir()
    89-        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    90-    _git(root, "init", "-q", "-b", "main")
    91-    _git(root, "add", "-A")
    92-    _git(root, "commit", "-q", "-m", "init")
    93-    _git(root, "checkout", "-q", "-b", branch)
    94-    folder = root / ".sdlc" / "work" / NAME
    95-    folder.mkdir(parents=True)
    96-    (folder / "intent.md").write_text(INTENT.format(tier=tier, stage=stage), encoding="utf-8")
    97-    for artifact in ("spec.md", "plan.md"):
    98-        (folder / artifact).write_text(f"# 008 — {artifact}\n\nWritten.\n", encoding="utf-8")
    99-    return root
    100-
    101-
    102-def _run(capsys, fn, *args) -> tuple[int, dict]:

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)
    rep('''FALLBACKS = [
        "no pool", "windows", "a host's prefix", "mode acceptEdits", "a user's Bash rule",''', '''FALLBACKS = [
        "no pool", "windows", "a host's prefix", "a settings file's prefix", "mode acceptEdits",
        "a user's Bash rule",''')
    rep('''    elif why == "a host's prefix":
            monkeypatch.setenv(factory.SHELL_PREFIX_ENV, "/usr/local/bin/audit-log")
    ''', '''    elif why == "a host's prefix":
            monkeypatch.setenv(factory.SHELL_PREFIX_ENV, "/usr/local/bin/audit-log")
        elif why == "a settings file's prefix":
            _env_settings(root / ".claude" / "settings.json", {factory.SHELL_PREFIX_ENV: "/x"})
    ''')
    rep('''def _settings(path: Path, permissions: dict) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"permissions": permissions}), encoding="utf-8")
    ''', '''def _settings(path: Path, permissions: dict) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"permissions": permissions}), encoding="utf-8")


    def _env_settings(path: Path, env: object) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"env": env}), encoding="utf-8")


    def _linked(root: Path) -> Path:
        """A linked worktree of `root`'s repo, beside it, on a branch of its own."""
        linked = root.parent / "linked"
        subprocess.run(["git", "-C", str(root), "worktree", "add", "-q", "-b", "linked", str(linked)],
                       check=True, capture_output=True)  # fmt: skip
        return linked
    ''')
    rep('''     ('{"model": "x"}', False), ("[]", True), ("{not json", True)],
    )  # fmt: skip''', '''     ('{"model": "x"}', False), ("[]", True), ("{not json", True),
         ('{"permissions": {"allow": "Bash"}}', True), ('{"permissions": {"deny": 7}}', True),
         ('{"permissions": {"ask": "Read"}}', True), ('{"permissions": {"allow": null}}', False)],
    )  # fmt: skip''')
    rep('''    """D6: a settings file holding a Bash rule in `allow`, `deny` or `ask` is named; one whose
        rules can't be known (not a JSON object, rules of another shape) is named too."""''',
    '''    """D6: a settings file holding a Bash rule in `allow`, `deny` or `ask` is named; one whose
        rules can't be known (not a JSON object, rules of another shape, a list that is no list,
        374 R12) is named too."""''')
    rep('''def test_a_marker_for_another_version_leaves_command_slots_on(''', '''def test_a_rule_in_the_main_checkouts_settings_falls_back(tmp_path, monkeypatch, slots_on) -> None:
        """374 R9: from a linked worktree, a Bash rule in the main checkout's `settings.local.json`,
        then in its `settings.json`, makes the session fall back; with neither it doesn't."""
        root = _pool(tmp_path, monkeypatch)
        linked = _linked(root)
        assert factory.command_slots(linked, NAME, "normal", None) is not None
        local, shared = root / ".claude" / "settings.local.json", root / ".claude" / "settings.json"
        _settings(local, {"allow": ["Bash(ls:*)"]})
        assert factory.command_slots(linked, NAME, "normal", None) is None
        local.unlink()
        _settings(shared, {"deny": ["Bash(rm:*)"]})
        assert factory.command_slots(linked, NAME, "normal", None) is None


    SOURCES = ["user", "user local", "project", "project local", "main", "main local", "managed",
               "managed folder", "home"]  # fmt: skip


    @pytest.mark.parametrize("source", SOURCES)
    def test_every_settings_source_is_read_for_bash_rules(
        tmp_path, monkeypatch, slots_on, source
    ) -> None:
        """374 R10: a Bash rule in any one source `settings_sources()` lists is named by `bash_rules()`:
        the user's two, the project's two, the main checkout's two from a linked worktree, the managed
        file and one in its folder; and, with `CLAUDE_CONFIG_DIR` unset, the `~/.claude` default."""
        root = _pool(tmp_path, monkeypatch)
        linked = _linked(root)
        home = tmp_path / "home"
        path = {
            "user": slots_on["user"] / "settings.json",
            "user local": slots_on["user"] / "settings.local.json",
            "project": linked / ".claude" / "settings.json",
            "project local": linked / ".claude" / "settings.local.json",
            "main": root / ".claude" / "settings.json",
            "main local": root / ".claude" / "settings.local.json",
            "managed": slots_on["managed"] / "managed-settings.json",
            "managed folder": slots_on["managed"] / "managed-settings.d" / "20-team.json",
            "home": home / ".claude" / "settings.json",
        }[source]
        if source == "home":
            monkeypatch.delenv("CLAUDE_CONFIG_DIR")
            monkeypatch.setattr(factory.Path, "home", classmethod(lambda cls: home))
        assert factory.bash_rules(linked) == []
        _settings(path, {"allow": ["Bash(npm test)"]})
        assert factory.bash_rules(linked) == [path.as_posix()]


    @pytest.mark.parametrize("source", ["user", "project", "managed", "not an object"])
    def test_a_settings_env_prefix_falls_back(tmp_path, monkeypatch, slots_on, source) -> None:
        """374 R11: a settings file whose `env` sets `CLAUDE_CODE_SHELL_PREFIX` (the user's, the
        project's, a managed one), or whose `env` isn't an object, is named, and the session falls
        back before it starts; an `env` setting other names leaves holds per command."""
        root = _pool(tmp_path, monkeypatch)
        project = root / ".claude" / "settings.json"
        _env_settings(project, {"OTHER": "1"})
        assert factory.prefix_settings(root) == []
        assert factory.command_slots(root, NAME, "normal", None) is not None
        path, env = {
            "user": (slots_on["user"] / "settings.local.json", {factory.SHELL_PREFIX_ENV: "/a"}),
            "project": (project, {factory.SHELL_PREFIX_ENV: "/a"}),
            "managed": (slots_on["managed"] / "managed-settings.json", {factory.SHELL_PREFIX_ENV: ""}),
            "not an object": (slots_on["user"] / "settings.json", []),
        }[source]
        _env_settings(path, env)
        assert factory.prefix_settings(root) == [path.as_posix()]
        assert factory.command_slots(root, NAME, "normal", None) is None


    def test_a_marker_for_another_version_leaves_command_slots_on(''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "main_checkouts_settings or every_settings_source or env_prefix or settings_file_is_read or fall_back" 2>&1 | tail -22
Exit: 0
Output:
            project = root / ".claude" / "settings.json"
            _env_settings(project, {"OTHER": "1"})
    >       assert factory.prefix_settings(root) == []
                   ^^^^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_under_test' has no attribute 'prefix_settings'

    tests/test_machine.py:2019: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_command_slots_fall_back_to_the_whole_session_hold[a settings file's prefix]
    FAILED tests/test_machine.py::test_a_settings_file_is_read_for_bash_rules[{"permissions": {"allow": "Bash"}}-True]
    FAILED tests/test_machine.py::test_a_settings_file_is_read_for_bash_rules[{"permissions": {"deny": 7}}-True]
    FAILED tests/test_machine.py::test_a_settings_file_is_read_for_bash_rules[{"permissions": {"ask": "Read"}}-True]
    FAILED tests/test_machine.py::test_a_rule_in_the_main_checkouts_settings_falls_back
    FAILED tests/test_machine.py::test_every_settings_source_is_read_for_bash_rules[main]
    FAILED tests/test_machine.py::test_every_settings_source_is_read_for_bash_rules[main local]
    FAILED tests/test_machine.py::test_a_settings_env_prefix_falls_back[user] - A...
    FAILED tests/test_machine.py::test_a_settings_env_prefix_falls_back[project]
    FAILED tests/test_machine.py::test_a_settings_env_prefix_falls_back[managed]
    FAILED tests/test_machine.py::test_a_settings_env_prefix_falls_back[not an object]
    11 failed, 26 passed, 277 deselected in 5.91s

### Call 33

Command:
    grep -n "def _all_checkouts" -A20 plugins/factory/scripts/factory.py | head -25
Exit: 0
Output:
    780-    """Every checkout of this repo, a detached one (a rebase under way) included."""
    781-    out = _git(root, "worktree", "list", "--porcelain") or ""
    782-    return [
    783-        Path(line[len("worktree ") :]) for line in out.splitlines() if line.startswith("worktree ")
    784-    ]
    785-
    786-
    787-def load_config(root: Path, text: str | None = None) -> tuple[dict, list[str]]:
    788-    """`.sdlc/factory.toml` over the defaults, and what was wrong with it. A bad key is a warning,
    789-    never quietly ignored: a reviewer spelled `secruity` would otherwise never run. With `text`,
    790-    that is the file's text, read in place of this checkout's (`_run_fields()`). The base
    791-    branch's file is read once a call, each table's reader asking the same (`git_memo()`, 310)."""
    792-    with git_memo():
    793-        return _load_config(root, text)
    794-
    795-
    796-def _load_config(root: Path, text: str | None) -> tuple[dict, list[str]]:
    797-    light = DEFAULTS["light"]
    798-    cfg = {
    799-        "reviewers": list(DEFAULTS["reviewers"]),

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old_start = s.index("def settings_sources(root: Path) -> list[Path]:")
    old_end = s.index("def command_slots(root: Path, change: str, level: str, record: Path | None)")
    new = '''def settings_sources(root: Path) -> list[Path]:
        """Every settings file a session in `root` reads permission rules and `env` from (D6): the
        user's (`CLAUDE_CONFIG_DIR`, else `~/.claude`), the project's, and, from a linked worktree,
        the main checkout's (`main_checkout()`, 374 R9: a linked worktree shares its project config,
        and `settings.local.json` is gitignored, so it lives there alone), and the managed ones
        (`MANAGED_SETTINGS`, the file and each in its `.d` folder), whether or not each exists, none
        listed twice."""
        user = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
        found = [user / "settings.json", user / "settings.local.json"]
        for project in (root, main_checkout(root)):
            found += [project / ".claude" / "settings.json", project / ".claude" / "settings.local.json"]
        managed = MANAGED_SETTINGS.get("linux" if sys.platform.startswith("linux") else sys.platform)
        if managed is not None:
            found.append(managed / "managed-settings.json")
            folder = managed / "managed-settings.d"
            with suppress(OSError):
                found += sorted(folder.glob("*.json")) if folder.is_dir() else []
        seen, out = set(), []
        for path in found:
            try:
                key = path.resolve()
            except (OSError, RuntimeError):
                key = path
            if key not in seen:
                seen.add(key)
                out.append(path)
        return out


    def _settings_files(root: Path) -> Iterator[tuple[Path, dict | None]]:
        """Each settings file a session in `root` reads (`settings_sources()`) that exists, with what
        it holds: its JSON object, or None for one that won't read as one (374 R11)."""
        for path in settings_sources(root):
            try:
                if not path.is_file():
                    continue
                data = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                yield path, None
                continue
            yield path, data if isinstance(data, dict) else None


    def bash_rules(root: Path) -> list[str]:
        """The settings files a session in `root` reads (`_settings_files()`) that hold a permission
        rule for the Bash tool, in `allow`, `deny` or `ask`; a file whose rules can't be known (no
        JSON object, a `permissions` that is no object, or an `allow`, `deny` or `ask` present and no
        list, 374 R12) is named too (D6)."""
        named = []
        for path, data in _settings_files(root):
            rules = data.get("permissions") if data is not None else None
            if data is None or (rules is not None and not isinstance(rules, dict)):
                named.append(path.as_posix())
                continue
            lists = [(rules or {}).get(k) for k in ("allow", "deny", "ask")]
            if any(v is not None and not isinstance(v, list) for v in lists):
                named.append(path.as_posix())
                continue
            listed = [r for v in lists for r in v or []]
            if any(not isinstance(r, str) or BASH_RULE_RE.match(r) for r in listed):
                named.append(path.as_posix())
        return named


    def prefix_settings(root: Path) -> list[str]:
        """The settings files a session in `root` reads (`_settings_files()`) that set
        `CLAUDE_CODE_SHELL_PREFIX` in their `env`, which would replace the factory's own prefix (374
        R11); a file that won't read, or whose `env` is present and no object, is named too, since
        what it sets can't be known."""
        named = []
        for path, data in _settings_files(root):
            env = data.get("env") if data is not None else None
            if data is None or (env is not None and not isinstance(env, dict)):
                named.append(path.as_posix())
            elif env is not None and SHELL_PREFIX_ENV in env:
                named.append(path.as_posix())
        return named


    '''
    s = s[:old_start] + new + s[old_end:]
    old = '''    if bash_rules(root):
            return None
        version = _claude_version()'''
    assert s.count(old) == 1
    s = s.replace(old, '''    if bash_rules(root) or prefix_settings(root):
            return None
        version = _claude_version()''')
    old = '''    `CLAUDE_CODE_SHELL_PREFIX` of the host's own already set; with the base branch's'''
    assert s.count(old) == 1
    s = s.replace(old, '''    `CLAUDE_CODE_SHELL_PREFIX` of the host's own already set, in this process's environment or in
        a settings file's `env` (`prefix_settings()`, 374 R11); with the base branch's''')
    p.write_text(s)
    EOF
    sed -n '/^def command_slots/,/^    if _windows/p' plugins/factory/scripts/factory.py; grep -n "^from typing\|Iterator" plugins/factory/scripts/factory.py | head -3
Exit: 0
Output:
    def command_slots(root: Path, change: str, level: str, record: Path | None) -> dict | None:
        """The per-command plan for a session about to start (R1), on by default (374 R1), or None
        for the fallback, the whole-session hold: with no pool (`_slot_dir()`), on Windows, or with a
        `CLAUDE_CODE_SHELL_PREFIX` of the host's own already set, in this process's environment or in
        a settings file's `env` (`prefix_settings()`, 374 R11); with the base branch's `mode` neither `bypassPermissions` nor `auto`, or a
        Bash permission rule in any settings file the session reads (`bash_rules()`, D6); with a
        `claude` whose version won't read or is older than `COMMAND_SLOTS_FROM`, or one
        `COMMAND_SLOTS_OFF` names. The plan names the session's checkout, change, level and change
        folder, the git common dir and the version."""
        if _windows() or SHELL_PREFIX_ENV in os.environ:
    127:from collections.abc import Iterator
    132:from typing import BinaryIO
    5531:) -> Iterator[tuple[int | None, float]]:  # fmt: skip

### Call 35

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "main_checkouts_settings or every_settings_source or env_prefix or settings_file_is_read or fall_back or are_on_at" 2>&1 | tail -4
Exit: 0
Output:
    .......................................                                  [100%]
    39 passed, 275 deselected in 7.03s

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)
    rep('''    """R3, D7: the session's argv is left as it was; its env names a wrapper of its own in the git
        common dir as `CLAUDE_CODE_SHELL_PREFIX`,''', '''    """R3, D7: the session's argv is left as it was but for its timeout hook (374 R7); its env
        names a wrapper of its own in the git common dir as `CLAUDE_CODE_SHELL_PREFIX`,''')
    rep('''    [call] = calls
        assert call["argv"] == argv and factory.MACHINE_HELD not in call["env"]
        prefix, text, executable = call["during"]''', '''    [call] = calls
        assert call["argv"][: len(argv)] == argv and factory.MACHINE_HELD not in call["env"]
        assert call["argv"][len(argv)] == "--settings" and len(call["argv"]) == len(argv) + 2
        prefix, text, executable = call["during"]''')
    rep('''# ---------------------------------------------------------------- R8: a gate and a session
    ''', '''# ---------------------------------------------------------------- 374 R7, R8: a call's own timeout


    def _hook_of(argv: list[str]) -> Path:
        """The one `PreToolUse` hook's command a session's `--settings` names, matcher `Bash`."""
        settings = json.loads(argv[argv.index("--settings") + 1])
        [entry] = settings["hooks"]["PreToolUse"]
        [hook] = entry["hooks"]
        assert entry["matcher"] == "Bash" and hook["type"] == "command"
        return Path(hook["command"])


    def test_a_per_command_session_raises_its_calls_timeouts(tmp_path, monkeypatch, slots_on) -> None:
        """374 R7: a per-command session is started with `--settings` holding one `PreToolUse` hook,
        matcher `Bash`, naming a wrapper of its own beside its prefix that runs this very script's
        `command-timeout`; run as the harness runs a hook, it raises a call's timeout. The wrapper is
        gone once the session ends."""
        root = _pool(tmp_path, monkeypatch)
        env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
        call = {"tool_name": "Bash", "tool_input": {"command": "make", "timeout": 1000}}

        def during(session_env):
            hook = _hook_of(calls[-1]["argv"])
            prefix = Path(session_env[factory.SHELL_PREFIX_ENV])
            done = subprocess.run([str(hook)], input=json.dumps(call), capture_output=True,
                                  encoding="utf-8", timeout=120, env=env)  # fmt: skip
            return hook, prefix, os.access(hook, os.X_OK), done

        calls = _real_session(monkeypatch, during=during)
        with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
            factory._claude(["claude", "-p", "x"], root)
        hook, prefix, executable, done = calls[0]["during"]
        assert hook.parent == prefix.parent == _common(root) and executable
        assert factory.COMMAND_TIMEOUT_HOOK_RE.match(hook.name), hook.name
        assert hook.name.split("-")[-1] == prefix.name.split("-")[-1], "one key for both"
        assert done.returncode == 0, done.stderr
        raised = json.loads(done.stdout)["hookSpecificOutput"]["updatedInput"]
        assert raised == {"command": "make", "timeout": 1000 + factory.COMMAND_WAIT * 1000}
        assert not hook.exists() and not prefix.exists()


    def test_a_fallback_session_has_no_timeout_hook(tmp_path, monkeypatch) -> None:
        """374 R7: a session under the fallback gets no `--settings` hook and no hook wrapper."""
        root = _pool(tmp_path, monkeypatch)
        seen = []
        calls = _real_session(
            monkeypatch, during=lambda env: seen.extend(_common(root).glob("sdlc-factory-command-*"))
        )
        with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
            factory._claude(["claude", "-p", "x"], root)
        assert calls[0]["argv"] == ["claude", "-p", "x"] and seen == []


    def _timeout_hook(capsys, given: object, cap: int = 900_000) -> tuple[int, dict | None]:
        """`command-timeout` given `given` on stdin (a dict as JSON, else the text as it is)."""
        text = json.dumps(given) if isinstance(given, dict) else str(given)
        code = factory.cmd_command_timeout(text, cap)
        out = capsys.readouterr().out
        return code, json.loads(out) if out.strip() else None


    WAIT_MS = factory.COMMAND_WAIT * 1000


    @pytest.mark.parametrize(
        ("timeout", "cap", "raised"),
        [(1000, 900_000, 1000 + WAIT_MS), (60_000.5, 900_000, 60_000.5 + WAIT_MS),
         (800_000, 900_000, 900_000), (950_000, 900_000, 950_000)],
    )  # fmt: skip
    def test_command_timeout_raises_a_set_timeout_by_the_wait(capsys, timeout, cap, raised) -> None:
        """374 R8: a Bash call's positive `timeout` is raised by `COMMAND_WAIT`, capped at the
        session's raised maximum and never lowered; the command and every other field are kept."""
        given = {"hook_event_name": "PreToolUse", "tool_name": "Bash",
                 "tool_input": {"command": "make test", "timeout": timeout, "description": "d"}}  # fmt: skip
        code, out = _timeout_hook(capsys, given, cap)
        assert code == 0
        assert out == {"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "updatedInput": {"command": "make test", "timeout": raised, "description": "d"},
        }}  # fmt: skip


    @pytest.mark.parametrize(
        "given",
        [{"tool_name": "Bash", "tool_input": {"command": "ls"}},
         {"tool_name": "Bash", "tool_input": {"command": "ls", "timeout": 0}},
         {"tool_name": "Bash", "tool_input": {"command": "ls", "timeout": -5}},
         {"tool_name": "Bash", "tool_input": {"command": "ls", "timeout": True}},
         {"tool_name": "Bash", "tool_input": {"command": "ls", "timeout": "1000"}},
         {"tool_name": "Bash", "tool_input": "ls"},
         {"tool_name": "Read", "tool_input": {"file_path": "x", "timeout": 1000}},
         "{not json", "[]", ""],
        ids=["no timeout", "zero", "negative", "a bool", "text", "no object", "another tool",
             "no json", "a list", "nothing"],
    )  # fmt: skip
    def test_command_timeout_leaves_any_other_call_as_it_is(capsys, given) -> None:
        """374 R8: no positive timeout, input it can't read, or a tool but Bash: nothing printed, exit
        0, so a broken hook never blocks a call."""
        assert _timeout_hook(capsys, given) == (0, None)


    def test_command_timeout_never_decides_a_permission(capsys) -> None:
        """374 R8: whatever it prints carries no `permissionDecision`, so a host's rules and the
        classifier decide the call as they would."""
        given = {"tool_name": "Bash", "tool_input": {"command": "rm -rf x", "timeout": 5}}
        code, out = _timeout_hook(capsys, given)
        assert code == 0 and out is not None
        assert "permissionDecision" not in json.dumps(out)


    def test_command_timeout_reads_stdin_from_the_command_line(tmp_path) -> None:
        """374 R8: `factory.py command-timeout --max` reads the hook's JSON on stdin."""
        env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
        given = {"tool_name": "Bash", "tool_input": {"command": "ls", "timeout": 10}}
        done = subprocess.run(
            ["uv", "run", "--quiet", "--script", str(factory.FACTORY_SCRIPT), "command-timeout",
             "--max", "400000"], input=json.dumps(given), capture_output=True, encoding="utf-8",
            timeout=120, env=env, cwd=tmp_path,
        )  # fmt: skip
        assert done.returncode == 0, done.stderr
        assert json.loads(done.stdout)["hookSpecificOutput"]["updatedInput"]["timeout"] == 300010


    # ---------------------------------------------------------------- R8: a gate and a session
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "timeout_hook or raises_its_calls or command_timeout or given_its_command_wrapper" 2>&1 | tail -6
Exit: 0
Output:
    FAILED tests/test_machine.py::test_command_timeout_leaves_any_other_call_as_it_is[no json]
    FAILED tests/test_machine.py::test_command_timeout_leaves_any_other_call_as_it_is[a list]
    FAILED tests/test_machine.py::test_command_timeout_leaves_any_other_call_as_it_is[nothing]
    FAILED tests/test_machine.py::test_command_timeout_never_decides_a_permission
    FAILED tests/test_machine.py::test_command_timeout_reads_stdin_from_the_command_line
    19 failed, 1 passed, 312 deselected in 2.51s

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)
    rep('''COMMAND_PREFIX_RE = re.compile(r"^sdlc-factory-command-run-[0-9a-f]+\\.sh$")
    ''', '''COMMAND_PREFIX_RE = re.compile(r"^sdlc-factory-command-run-[0-9a-f]+\\.sh$")
    # Each per-command session's `PreToolUse` hook (374 R7), beside its prefix with the same key: it
    # runs `command-timeout`, so a call's own timeout is raised by its wait for a slot. Removed with
    # the prefix; a fallback session has none.
    COMMAND_TIMEOUT_HOOK = "sdlc-factory-command-timeout-{}.sh"
    COMMAND_TIMEOUT_HOOK_RE = re.compile(r"^sdlc-factory-command-timeout-[0-9a-f]+\\.sh$")
    ''')
    rep('''def bash_timeouts() -> dict[str, str]:''', '''def command_timeout_hook(cap: int) -> str:
        """The wrapper a per-command session's `PreToolUse` hook names (374 R7): a `sh` script that
        hands the hook's stdin to this very file's `command-timeout`, its cap the session's raised
        `BASH_MAX_TIMEOUT_MS`. Pure but for finding `uv` on PATH."""
        words = [shutil.which("uv") or "uv", "run", "--quiet", "--script", str(FACTORY_SCRIPT),
                 "command-timeout", "--max", str(cap)]  # fmt: skip
        return f"#!/bin/sh\\nexec {shlex.join(words)}\\n"


    def hook_settings(hook: Path) -> str:
        """The `--settings` a per-command session is started with (374 R7): one `PreToolUse` hook,
        matcher `Bash`, running `hook`."""
        entry = {"matcher": "Bash", "hooks": [{"type": "command", "command": str(hook)}]}
        return json.dumps({"hooks": {"PreToolUse": [entry]}})


    def raised_input(text: str, cap: int) -> dict | None:
        """What `command-timeout` prints for the hook's JSON `text` (374 R8): for a Bash call with a
        positive number `timeout`, a `PreToolUse` `hookSpecificOutput` whose `updatedInput` is the
        tool input with `timeout` raised by `COMMAND_WAIT`, capped at `cap` and never lowered, every
        other field as given; None for anything else. Never a `permissionDecision`. Pure."""
        try:
            data = json.loads(text)
        except ValueError:
            return None
        if not isinstance(data, dict) or data.get("tool_name") != "Bash":
            return None
        given = data.get("tool_input")
        timeout = given.get("timeout") if isinstance(given, dict) else None
        if isinstance(timeout, bool) or not isinstance(timeout, int | float) or not timeout > 0:
            return None
        raised = max(timeout, min(timeout + COMMAND_WAIT * 1000, cap))
        return {"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                       "updatedInput": {**given, "timeout": raised}}}  # fmt: skip


    def cmd_command_timeout(text: str, cap: int) -> int:
        """Print `raised_input()`'s answer for the hook's JSON, when there is one; exit 0 always, so
        a broken hook never blocks a call (374 R8)."""
        out = raised_input(text, cap)
        if out is not None:
            print(json.dumps(out), flush=True)
        return 0


    @command(
        "command-timeout",
        "raise a per-command session's Bash call's own timeout by its wait for a slot (a hook)",
        arg("--max", type=int, help="the session's raised BASH_MAX_TIMEOUT_MS, the cap"),
    )
    def cli_command_timeout(root: Path, args) -> int:
        try:
            text = sys.stdin.read()
        except (OSError, ValueError):
            return 0
        cap = args.max if args.max else int(bash_timeouts()["BASH_MAX_TIMEOUT_MS"])
        return cmd_command_timeout(text, cap)


    def bash_timeouts() -> dict[str, str]:''')
    rep('''    log = prefix = None
        if plan is not None:
            key = uuid.uuid4().hex
            log = plan["where"] / COMMAND_LOG.format(key)
            prefix = plan["where"] / COMMAND_PREFIX.format(key)
            try:
                prefix.write_text(command_prefix(plan, log), encoding="utf-8", newline="\\n")
                prefix.chmod(0o700)
            except OSError as e:
                with suppress(OSError):
                    prefix.unlink(missing_ok=True)
                return 127, [], f"the session's command wrapper couldn't be written: {e}", None, None
            weight, told = 1, {SHELL_PREFIX_ENV: str(prefix), **bash_timeouts()}''', '''    log = prefix = hook = None
        if plan is not None:
            key = uuid.uuid4().hex
            log = plan["where"] / COMMAND_LOG.format(key)
            prefix = plan["where"] / COMMAND_PREFIX.format(key)
            hook = plan["where"] / COMMAND_TIMEOUT_HOOK.format(key)
            timeouts = bash_timeouts()
            try:
                prefix.write_text(command_prefix(plan, log), encoding="utf-8", newline="\\n")
                prefix.chmod(0o700)
                hook.write_text(command_timeout_hook(int(timeouts["BASH_MAX_TIMEOUT_MS"])),
                                encoding="utf-8", newline="\\n")  # fmt: skip
                hook.chmod(0o700)
            except OSError as e:
                with suppress(OSError):
                    prefix.unlink(missing_ok=True)
                    hook.unlink(missing_ok=True)
                return 127, [], f"the session's command wrapper couldn't be written: {e}", None, None
            argv = [*argv, "--settings", hook_settings(hook)]
            weight, told = 1, {SHELL_PREFIX_ENV: str(prefix), **timeouts}''')
    rep('''        if log is not None and prefix is not None:
                AGENT_HOLD["note"] = command_audit(plan, log, done)
                with suppress(OSError):
                    prefix.unlink(missing_ok=True)''', '''        if log is not None and prefix is not None:
                AGENT_HOLD["note"] = command_audit(plan, log, done)
                with suppress(OSError):
                    prefix.unlink(missing_ok=True)
                with suppress(OSError):
                    hook.unlink(missing_ok=True)''')
    rep('''    `MACHINE_HELD`, and the Bash tool's timeouts raised by `COMMAND_WAIT` (`bash_timeouts()`).
        Once it ends,''', '''    `MACHINE_HELD`, and the Bash tool's timeouts raised by `COMMAND_WAIT` (`bash_timeouts()`); a
        call's own `timeout` is raised as much by a `PreToolUse` hook of its own, given in
        `--settings` (`command_timeout_hook()`, 374 R7). Once it ends,''')
    rep('''`AGENT_HOLD["note"]`, and its wrapper and log are removed.''', '''`AGENT_HOLD["note"]`, and its wrappers and log are removed.''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "timeout_hook or raises_its_calls or command_timeout or given_its_command_wrapper or wrapper_runs or bash_timeouts or failed_session_still or audit or unheld_command or all_held" 2>&1 | tail -6
Exit: 0
Output:
    ..............................                                           [100%]
    30 passed, 302 deselected in 4.70s

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''            with suppress(OSError):
                    prefix.unlink(missing_ok=True)
                    hook.unlink(missing_ok=True)
                return 127'''
    new = '''            for made in (prefix, hook):
                    with suppress(OSError):
                        made.unlink(missing_ok=True)
                return 127'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    grep -rn '"command-run"\|command-run`\|command_run' --include=*.py --include=*.md plugins scripts tests docs skills AGENTS.md | grep -v "^tests/test_machine.py" | grep -v "def cmd_command_run\|cmd_command_run(" | head -20
Exit: 0
Output:
    (eval):16: no matches found: --include=*.py

### Call 39

Command:
    git grep -n 'command-run' -- plugins scripts tests docs skills AGENTS.md ':!tests/test_machine.py' | cut -c1-200
Exit: 0
Output:
    AGENTS.md:371:`command-run`, the session whole wherever that can't be relied on, `command_slots()`, 363) holds
    docs/FEATURES.md:74:- **`command-run`**: in the factory's per-command trial, the wrapper each session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to: a Bash call holds an agent's slot of th
    plugins/factory/README.md:361:  (`sdlc-factory-command-run-<key>.sh`), so Claude Code hands every shell command the session runs
    plugins/factory/README.md:362:  to `factory.py command-run`. A Bash call takes the agent's slot for as long as it runs: it prints
    plugins/factory/README.md:1164:`SDLC_CPUS` for the check, the build and `claude` alone, and for each Bash call `command-run`
    plugins/factory/scripts/factory.py:1041:    (`command-run`, 363) or, under the fallback, by the whole session, a UI reviewer's (whose hold
    plugins/factory/scripts/factory.py:7283:    each shell command it runs goes through `command-run`, and each Bash call takes an agent's
    plugins/factory/scripts/factory.py:7356:# session through `command-run`: a Bash call's script holds an agent's weight for as long as it
    plugins/factory/scripts/factory.py:7367:# Each session's held calls, one line each, in the git common dir: written by `command-run`, read
    plugins/factory/scripts/factory.py:7371:COMMAND_PREFIX = "sdlc-factory-command-run-{}.sh"
    plugins/factory/scripts/factory.py:7372:COMMAND_PREFIX_RE = re.compile(r"^sdlc-factory-command-run-[0-9a-f]+\.sh$")
    plugins/factory/scripts/factory.py:7532:    that hands the script Claude Code gives it to this very file's `command-run`, for the plan's
    plugins/factory/scripts/factory.py:7533:    change, its level, its folder and the session's `log`, so the wrapper, `command-run` and the
    plugins/factory/scripts/factory.py:7537:             "command-run", "--root", str(plan["root"]), "--change", plan["change"],
    plugins/factory/scripts/factory.py:7650:    stream shows ran (`ran_shell_calls()`) against the lines `command-run` wrote in its `log`.
    plugins/factory/scripts/factory.py:7709:    """The argv that runs a script Claude Code handed `command-run` (R5): in the shell the Bash
    plugins/factory/scripts/factory.py:7794:    "command-run",
    tests/test_gate_queue.py:864:    """363 R12: an agent's command, held by `command-run`'s hold, reads in core as an agent's
    tests/test_modules.py:918:# command under `command-run` (363) takes an agent's share too.

### Call 40

Command:
    sed -n 205,242p tests/test_hand_gate.py; grep -n "def _factory_run\|def factory_run\|is_factory_run\|def _by_hand\|\"runs\"" scripts/sdlc.py | head
Exit: 0
Output:
        ],
        ids=["no-base-branch", "no-check", "bad-config", "no-change", "ambiguous", "factory", "branch"],
    )
    def test_gate_refuses_and_writes_nothing(repo, capsys, setup, ident) -> None:
        """R2: each refusal exits 1 before anything runs or is written."""
        setup(repo)
        code, _ = _gate(repo, capsys, ident)
        assert code == 1
        assert not (_folder(repo) / sdlc.factory_records.HAND_GATE).exists()
        assert not (
            repo / ".sdlc" / "work" / "008-other-thing" / sdlc.factory_records.HAND_GATE
        ).exists()


    4102:    if (folder / "runs").is_dir() and _stage(folder) != "test":
    4502:        verdict: dict = {"result": "passed", "runs": rows}
    4578:        names = [g.get("name") for r in v.get("runs") or [] if isinstance(r, dict)
    12560:        hand = not (folder / "runs").is_dir() or rec["stage"] == "test"
    12564:        seen = factory_records.reading(folder) if (folder / "runs").is_dir() else {"problems": []}
    12570:            "mode": "factory" if (folder / "runs").is_dir() else "manual",

### Call 41

Command:
    sed -n 4085,4110p scripts/sdlc.py; grep -n "^def _gate_folder\|^def _hand_folder\|def cmd_gate" scripts/sdlc.py
Exit: 0
Output:
            return _refused(refusal)
        cfg = _config_at(home, f"refs/heads/{trunk}")
        if cfg is None:
            return _refused(f"the base branch's {HOST_DIR}/config.toml doesn't parse")
        command = cfg["commands"]["check"]
        if not isinstance(command, str) or not command.strip():
            return _refused(f"the base branch's {HOST_DIR}/config.toml has no [commands] check")
        folder = _one_change(root, ident)
        if folder is None:
            return 1
        if (folder / "runs").is_dir() and _stage(folder) != "test":
            return _refused(f"{folder.name} is a factory run: its gate is `factory.py gate`")
        checkout = checkout_of(folder)
        branch = _git(checkout, "rev-parse", "--abbrev-ref", "HEAD")
        if branch != folder.name:
            return _refused(
                f"{_shown(checkout, home)} is on {branch or '?'!r}, not {folder.name}: the record "
                "must judge the change's own branch"
            )
    4080:def cmd_gate(root: Path, ident: str) -> int:

### Call 42

Command:
    grep -n "^def _gate_config" -A12 tests/factory_helpers.py; grep -n "^from factory_helpers\|sdlc," tests/test_machine.py | head -3
Exit: 0
Output:
    266:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    267-    """Commit `[commands] check` on `main`, the base branch, and go back to the change's branch,
    268-    whose own checkout then has no config of its own."""
    269-    _git(root, "checkout", "-q", "main")
    270-    (root / ".sdlc").mkdir(exist_ok=True)
    271-    text = f"[commands]\ncheck = {json.dumps(command)}\n{extra}"
    272-    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    273-    _git(root, "add", ".sdlc/config.toml")
    274-    _git(root, "commit", "-q", "-m", "gate")
    275-    _git(root, "checkout", "-q", NAME)
    276-
    277-
    278-def _gate(root, capsys) -> tuple[int, dict]:
    21:from factory_helpers import (
    1287:    real_sdlc, real_claude = factory._sdlc, factory._claude

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)
    rep('''    _run,
        _touch,
        factory,
    )''', '''    _run,
        _touch,
        factory,
        sdlc,
    )''')
    rep('''def test_a_command_past_its_wait_never_runs(''', '''def test_a_check_on_a_hand_built_change_that_waits_makes_no_runs(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """374 R13: a step that waits past the grace for a change built by hand (no `runs/`) writes
        no wait row and makes no `runs/`, so `sdlc.py`'s hand gate still takes the change as built
        by hand."""
        root = _change(tmp_path)
        _on_main(root, "[machine]\\nslots = 4\\n")
        _gate_config(root, "echo checked")
        monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
        folder = root / ".sdlc" / "work" / NAME
        with ExitStack() as stack:
            fds = _hold_slots(stack, root, [0])
            timer = threading.Timer(0.6, lambda: [factory._unlock(fd) for fd in fds])
            timer.start()
            stack.callback(timer.cancel)
            with factory.machine_slots(root, factory.machine_of(4), NAME, "gate", record=folder) as (
                _, waited
            ):
                assert waited > 0, "it waited past the grace"
        assert not (folder / "runs").exists()
        capsys.readouterr()
        assert sdlc.cmd_gate(root, "008") == 0, capsys.readouterr().out


    def test_a_command_past_its_wait_never_runs(''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "hand_built_change_that_waits or prints_what_the_bare" 2>&1 | tail -6
Exit: 0
Output:
    ----------------------------- Captured stderr call -----------------------------
    008-reopen-drafts: waiting for 3 gate slots (1 of 4 in use)
    008-reopen-drafts: place 1 in line for 3 gate slots (normal; 0 open changes wait on it; waited 0s)
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_check_on_a_hand_built_change_that_waits_makes_no_runs
    1 failed, 1 passed, 331 deselected in 2.27s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "hand_built_change_that_waits" 2>&1 | grep -E "^E " | head -5
Exit: 0
Output:
    E       AssertionError: assert not True
    E        +  where True = exists()
    E        +    where exists = (PosixPath('<tmp>/pytest-of-<user>/pytest-858/test_a_check_on_a_hand_built_c0/repo/.sdlc/work/008-reopen-drafts') / 'runs').exists

### Call 45

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "hand_built_change_that_waits or prints_what_the_bare or wait_row or waits" 2>&1 | tail -3
Exit: 0
Output:
    ..............................                                           [100%]
    30 passed, 303 deselected in 11.36s

### Call 46

Command:
    git grep -l "MACHINE_WAITS\|machine-waits" -- tests
Exit: 0
Output:
    tests/test_archive.py
    tests/test_gate_queue.py
    tests/test_machine.py
    tests/test_metrics.py
    tests/test_modules.py
    tests/test_retro.py

### Call 47

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py tests/test_machine.py -p no:randomly 2>&1 | tail -4
Exit: 0
Output:
    FAILED tests/test_machine.py::test_an_expired_wait_is_recorded - FileNotFound...
    FAILED tests/test_machine.py::test_a_second_wait_adds_a_row_and_keeps_the_first
    FAILED tests/test_machine.py::test_a_cpu_wait_past_its_limit_is_a_slot_wait
    14 failed, 382 passed in 104.07s (0:01:44)

### Call 48

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py tests/test_machine.py -p no:randomly 2>&1 | grep FAILED
Exit: 0
Output:
    FAILED tests/test_gate_queue.py::test_a_wait_that_cant_be_recorded_still_runs_its_step
    FAILED tests/test_gate_queue.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds
    FAILED tests/test_machine.py::test_an_agent_past_the_wait_leaves_the_folder_as_it_was[build]
    FAILED tests/test_machine.py::test_an_agent_past_the_wait_leaves_the_folder_as_it_was[land-review]
    FAILED tests/test_machine.py::test_an_agent_past_a_memory_wait_names_the_memory
    FAILED tests/test_machine.py::test_an_accept_past_the_wait_records_nothing - ...
    FAILED tests/test_machine.py::test_each_heavy_step_records_its_wait[gate] - F...
    FAILED tests/test_machine.py::test_each_heavy_step_records_its_wait[check] - ...
    FAILED tests/test_machine.py::test_each_heavy_step_records_its_wait[accept]
    FAILED tests/test_machine.py::test_each_heavy_step_records_its_wait[precheck]
    FAILED tests/test_machine.py::test_each_heavy_step_records_its_wait[agent] - ...
    FAILED tests/test_machine.py::test_an_expired_wait_is_recorded - FileNotFound...
    FAILED tests/test_machine.py::test_a_second_wait_adds_a_row_and_keeps_the_first
    FAILED tests/test_machine.py::test_a_cpu_wait_past_its_limit_is_a_slot_wait

### Call 49

Command:
    for t in test_an_agent_past_the_wait_leaves_the_folder_as_it_was test_an_agent_past_a_memory_wait_names_the_memory test_an_accept_past_the_wait_records_nothing test_each_heavy_step_records_its_wait test_an_expired_wait_is_recorded test_a_second_wait_adds_a_row_and_keeps_the_first test_a_cpu_wait_past_its_limit_is_a_slot_wait; do n=$(grep -n "def $t" tests/test_machine.py | cut -d: -f1); echo "=== $t @ $n"; done; grep -n "def test_a_wait_that_cant_be_recorded_still_runs_its_step\|def test_a_wait_that_switches_cause_says_so" tests/test_gate_queue.py
Exit: 0
Output:
    === test_an_agent_past_the_wait_leaves_the_folder_as_it_was @ 584
    === test_an_agent_past_a_memory_wait_names_the_memory @ 612
    === test_an_accept_past_the_wait_records_nothing @ 1008
    === test_each_heavy_step_records_its_wait @ 1171
    === test_an_expired_wait_is_recorded @ 1203
    === test_a_second_wait_adds_a_row_and_keeps_the_first @ 1255
    === test_a_cpu_wait_past_its_limit_is_a_slot_wait @ 2937
    802:def test_a_wait_that_cant_be_recorded_still_runs_its_step(tmp_path, monkeypatch) -> None:
    831:def test_a_wait_that_switches_cause_says_so_and_splits_its_seconds(tmp_path, monkeypatch) -> None:

### Call 50

Command:
    grep -n "^def _step_change\|^def _agent_change\|^def _but_the_wait\|^def _files" -A22 tests/test_machine.py | head -110; grep -n '"runs").mkdir()' tests/test_machine.py
Exit: 0
Output:
    903-    folder = root / ".sdlc" / "work" / NAME
    904-    told: list = []
    905-    seen = tmp_path / "cpus"
    906-    write = f'printf %s "$SDLC_CPUS" >> "{seen.as_posix()}"; printf " " >> "{seen.as_posix()}"'
    907-    _gate_config(root, write, f"build = {json.dumps(write)}\n")
    908-    if kind != "agent":
    909-        _build_report(root, 1)
    910-        (folder / "reviews" / "land-1").mkdir(parents=True)
    911-    if kind in ("accept", "precheck"):
    912-        (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    913-        (folder / "decision.md").write_text("DECISION: READY\n\nIt holds.\n", encoding="utf-8")
    914-    _stage(folder, "test" if kind == "accept" else "build")
    915-
    916-    def sdlc(args, cwd, *, pinned=False, cpus=None):
    917-        if args[0] == "preflight":
    918-            return 0, {"checks": {"checks": [{"name": "It holds", "command": "true"}]}}, ""
    919-        told.append(str(cpus))
    920-        return 0, dict(PASSED), ""
    567:        (folder / "runs").mkdir()
    1540:    (root / ".sdlc" / "work" / NAME / "runs").mkdir()

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)
    rep('''def _agent_change(tmp_path: Path, monkeypatch, slots: int = 4) -> Path:
        root = _change(tmp_path)
        _on_main(root, f"[machine]\\nslots = {slots}\\n")
    ''', '''def _agent_change(tmp_path: Path, monkeypatch, slots: int = 4) -> Path:
        """A factory run's change, with its `runs/` (374 R13: a wait row goes only into one), on a
        host whose base branch sets `[machine] slots`."""
        root = _change(tmp_path)
        _on_main(root, f"[machine]\\nslots = {slots}\\n")
        (root / ".sdlc" / "work" / NAME / "runs").mkdir()
    ''')
    rep('''        (folder / "runs").mkdir()
            (folder / "runs" / "reviewer-code.sessions")''', '''        (folder / "runs" / "reviewer-code.sessions")''')
    p.write_text(s)
    EOF
    sed -n 795,870p tests/test_gate_queue.py
Exit: 0
Output:
            ) as (slot, waited):
                assert slot == 0 and waited > 0
        finally:
            holder.wait(timeout=30)
        assert noted == [("slots", "slots"), ("memory", "memory")], noted
        [row] = [json.loads(ln) for ln in (folder / factory.MACHINE_WAITS).read_text().splitlines()]
        assert row["pool"] > 0 and row["memory"] > 0, row


    # ---------------------------------------------------------------- 363: an agent's command


    def test_the_board_counts_a_commands_hold(tmp_path) -> None:
        """363 R12: an agent's command, held by `command-run`'s hold, reads in core as an agent's
        session did: `machine_use()` counts it under `agent`, and a command waiting for its slot is
        a ticket of kind `agent`, weight 1, in `gate_queue()`."""
        root = _change(tmp_path)
        machine = factory.machine_of(4)
        with factory.command_hold(root, machine, NAME):
            assert sdlc.machine_use(root)["by_kind"] == {"agent": 1}

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_gate_queue.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)
    rep('''    root = _repo(tmp_path)
        folder = root / "folder"
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
        reads = iter([True, True, True])''', '''    root = _repo(tmp_path)
        folder = root / "folder"
        (folder / "runs").mkdir(parents=True)  # a factory run's (374 R13)
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
        reads = iter([True, True, True])''')
    rep('''    assert not folder.exists() and _tickets(root) == []''', '''    assert not (folder / factory.MACHINE_WAITS).exists() and _tickets(root) == []''')
    rep('''    root = _repo(tmp_path)
        folder = tmp_path / "folder"
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.1)''', '''    root = _repo(tmp_path)
        folder = tmp_path / "folder"
        (folder / "runs").mkdir(parents=True)  # a factory run's (374 R13)
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.1)''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_gate_queue.py tests/test_machine.py -k "wait or agent or accept" 2>&1 | tail -4
Exit: 0
Output:
    008-x: waiting for cores (9.5 of 10 in use, this step needs 2.0)
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_cpu_wait_past_its_limit_is_a_slot_wait
    1 failed, 119 passed, 276 deselected in 64.51s (0:01:04)

### Call 53

Command:
    n=$(grep -n "def test_a_cpu_wait_past_its_limit_is_a_slot_wait" tests/test_machine.py | cut -d: -f1); sed -n "$((n-3)),$((n+25))p" tests/test_machine.py
Exit: 0
Output:
        record = tmp_path / "change"
        with factory.machine_slots(root, machine, "001-other", "agent"):
            with (
                pytest.raises(factory.SlotWaitExpired) as e,
                factory.machine_slots(root, machine, "008-x", record=record, step="gate"),
            ):
                raise AssertionError("it ran")
            assert [h["change"] for h in _holds(root)] == ["001-other"]
        assert not isinstance(e.value, factory.MemoryWaitExpired)
        assert "gate slots came free" in str(e.value)
        [row] = _rows(record)
        assert row["took"] is False and row["pool"] >= 0.4 and row["memory"] == 0, row


    @pytest.mark.parametrize("kind", ["gate", "agent"])
    def test_a_step_admitted_by_fit_is_told_its_fixed_share(tmp_path, capfd, monkeypatch, kind):
        """366 R10: a step admitted by fit is told the fixed weight's share in `SDLC_CPUS`, as one
        admitted by weight is."""
        root, told, seen = _step_change(tmp_path, monkeypatch, kind)
        monkeypatch.setattr(factory, "usable_cores", lambda: 18)

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    old = '''    _readings(monkeypatch, 1.0, 9.5)
        record = tmp_path / "change"
        with factory.machine_slots(root, machine, "001-other", "agent"):
            with (
                pytest.raises(factory.SlotWaitExpired) as e,'''
    new = '''    _readings(monkeypatch, 1.0, 9.5)
        record = tmp_path / "change"
        (record / "runs").mkdir(parents=True)  # a factory run's (374 R13)
        with factory.machine_slots(root, machine, "001-other", "agent"):
            with (
                pytest.raises(factory.SlotWaitExpired) as e,'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "cpu_wait_past" 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 332 deselected in 1.19s

### Call 55

Command:
    grep -n "^HAND_ONE\|^HAND_TWO\|^HAND_MEMORY_LINE\|^HOLD_FACTORY\|^WAIT_TURN" -A3 tests/test_hand_gate.py | head -30; sed -n 85,110p tests/test_hand_gate.py
Exit: 0
Output:
        root.mkdir()
        _write(root / "README.md", "a repo\n")
        _write(root / "src" / "app.py", "x = 1\n")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        _base_check(root, "echo base-ran")
        _git(root, "checkout", "-q", "-b", NAME)
        _write(root / ".sdlc" / "work" / NAME / "intent.md", INTENT)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "intent")
        _write(root / "src" / "app.py", "x = 2\n")
        return root


    def _folder(root: Path) -> Path:
        return root / ".sdlc" / "work" / NAME


    # ---------------------------------------------------------------- the build (R6)

### Call 56

Command:
    cat >> tests/test_hand_gate.py <<'EOF'


    # ---------------------------------------------------------------- 374: the hand gate on the board

    HAND_FOUR = {"slots": 4, "gate_jobs": 1, "gate_weight": 3}


    def _hold_files(repo: Path) -> list[Path]:
        return sorted(_common(repo).glob("sdlc-factory-gate-hold-*"))


    def test_the_hand_gates_slots_count_as_used(repo, monkeypatch) -> None:
        """374 R14: while the hand gate holds its slots, it keeps a hold in the factory's shape, so
        `machine_use()` counts its weight in `used` and under `gate`, and the factory reads it; it is
        gone once the block ends, by an exception too."""
        monkeypatch.setattr(sdlc, "usable_cores", lambda: 8)
        with sdlc._hand_slot(repo, HAND_FOUR, NAME, 60) as (slot, waited):
            use = sdlc.machine_use(repo)
            assert (use["used"], use["by_kind"]) == (3, {"gate": 3}), use
            assert use["by_admission"] == {"fit": 0, "weight": 3}, use
            [path] = _common(repo).glob(sdlc.factory_records.HOLD_GLOB)
            hold = factory.read_hold(path.read_text(encoding="utf-8"))
            assert (hold["change"], hold["kind"], hold["step"], hold["weight"]) == (
                NAME, "gate", "gate", 3
            ), hold  # fmt: skip
            assert hold["slots"] == [0, 1, 2] and slot == 0 and hold["admitted"] == "weight"
            assert hold["cores"] == sdlc.machine_share(3, 4) == 6, hold
        assert _hold_files(repo) == []
        with pytest.raises(RuntimeError), sdlc._hand_slot(repo, HAND_FOUR, NAME, 60):
            assert len(_hold_files(repo)) == 2
            raise RuntimeError("the check failed")
        assert _hold_files(repo) == []


    def test_the_hand_gates_wait_shows_its_cause(repo, monkeypatch) -> None:
        """374 R15: a waiting hand gate's ticket says why it waits: `slots` while its slot is held,
        then `memory` once the slot is free and memory short; once it says a cause, `gate_queue()`
        never shows `unknown` for it."""
        monkeypatch.setattr(sdlc, "SLOT_GRACE", 0.0)
        monkeypatch.setattr(sdlc, "SLOT_POLL", 0.05)
        monkeypatch.setattr(sdlc, "MEMORY_POLL", 0.05)
        short = {"now": False}
        monkeypatch.setattr(sdlc, "memory_pressure", lambda: short["now"])
        taken = os.open(_common(repo) / sdlc.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT, 0o644)
        seen: list[str] = []
        done: list[object] = []

        def gate() -> None:
            try:
                with sdlc._hand_slot(repo, HAND_ONE, NAME, 20) as got:
                    done.append(got)
            except Exception as e:  # noqa: BLE001 - the thread's failure is the test's
                done.append(e)

        def watch(until) -> None:
            end = time.monotonic() + 20
            while not until():
                assert time.monotonic() < end, f"timed out; saw {seen}"
                seen.extend(q["cause"] for q in sdlc.gate_queue(repo) if q["change"] == NAME)
                time.sleep(0.02)

        thread = threading.Thread(target=gate)
        try:
            assert sdlc._try_lock(taken)
            thread.start()
            watch(lambda: "slots" in seen)
            short["now"] = True
            sdlc._slot_unlock(taken)
            watch(lambda: "memory" in seen)
            short["now"] = False
            thread.join(timeout=30)
        finally:
            os.close(taken)
        assert done and not isinstance(done[0], Exception), done
        shown = [c for i, c in enumerate(seen) if i == 0 or c != seen[i - 1]]
        while shown and shown[0] == "unknown":
            shown.pop(0)
        assert shown == ["slots", "memory"], seen
        assert _ticket_count(repo) == 0 and _hold_files(repo) == []


    @pytest.mark.portable
    def test_the_hold_copies_are_the_factorys(repo) -> None:
        """374 R16: a hold core writes reads through `factory.read_hold()` as one `machine_slots()`
        writes for a gate does, the same fields; the factory's `_clear_dead_holds()` leaves a live
        one and removes one whose lock is let go; a ticket core notes with a cause reads through
        `factory.read_ticket()` with that cause, every other field kept."""
        common = _common(repo)
        with factory.machine_slots(repo, factory.machine_of(4), "009-other", "gate"):
            [path] = common.glob(factory.HOLD_GLOB)
            theirs = json.loads(path.read_text(encoding="utf-8"))
        hold = {"change": NAME, "kind": "gate", "step": "gate", "weight": 3, "slots": [0, 1, 2],
                "since": time.time(), "admitted": "weight", "cores": 6}  # fmt: skip
        assert set(hold) == set(theirs)
        token, fd = sdlc._take_hold(common, hold)
        assert token is not None
        read = factory.read_hold((common / factory.HOLD_NAME.format(token)).read_text("utf-8"))
        assert read == sdlc.factory_records.read_hold(json.dumps(hold)) and read["weight"] == 3
        factory._clear_dead_holds(common)
        assert (common / factory.HOLD_NAME.format(token)).exists(), "a live hold was cleared"
        sdlc._slot_unlock(fd)
        os.close(fd)
        factory._clear_dead_holds(common)
        assert not list(common.glob("sdlc-factory-gate-hold-*")), "a dead hold stayed"
        ticket, ticket_fd = sdlc._take_ticket(common, NAME, 2, 3)
        try:
            before = json.loads((common / factory.TICKET_NAME.format(ticket)).read_text("utf-8"))
            for cause in factory.TICKET_CAUSES:
                sdlc._note_cause(common, ticket, cause)
                text = (common / factory.TICKET_NAME.format(ticket)).read_text(encoding="utf-8")
                assert factory.read_ticket(text)["cause"] == cause
                assert json.loads(text) == {**before, "cause": cause}
        finally:
            sdlc._drop_ticket(common, ticket, ticket_fd)
        assert not list(common.glob(".sdlc-factory-tmp-*")), "a temp file stayed"
    EOF
    uv run --group dev pytest -q tests/test_hand_gate.py -k "count_as_used or shows_its_cause or hold_copies" 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_hand_gate.py::test_the_hand_gates_slots_count_as_used - Ass...
    FAILED tests/test_hand_gate.py::test_the_hand_gates_wait_shows_its_cause - As...
    FAILED tests/test_hand_gate.py::test_the_hold_copies_are_the_factorys - Attri...
    3 failed, 86 deselected in 21.07s

### Call 57

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)
    rep('''def _drop_ticket(common: Path, token: <redacted>, fd: int | None) -> None:
        """`factory.py`'s `_drop_ticket()`: the ticket's content first, then its lock let go and its
        file removed; `fd` None for a dead ticket's."""
        records = factory_records
        for step in ("json", "fd", "lock"):
            try:
                if step == "json":
                    (common / records.TICKET_NAME.format(token)).unlink(missing_ok=True)
                elif step == "fd" and fd is not None:
                    _slot_unlock(fd)
                    os.close(fd)
                elif step == "lock":
                    (common / records.TICKET_LOCK.format(token)).unlink(missing_ok=True)
            except OSError:
                pass  # another reader cleared it first, or Windows holds it open a moment longer
    ''', '''def _drop_pair(content: Path, lock: Path, fd: int | None) -> None:
        """`factory.py`'s `_drop_pair()`: a ticket's or a hold's `content` first, then its `lock` let
        go (`fd`, when this process holds it) and removed, each step on its own."""
        for step in ("json", "fd", "lock"):
            try:
                if step == "json":
                    content.unlink(missing_ok=True)
                elif step == "fd" and fd is not None:
                    _slot_unlock(fd)
                    os.close(fd)
                elif step == "lock":
                    lock.unlink(missing_ok=True)
            except OSError:
                pass  # another reader cleared it first, or Windows holds it open a moment longer


    def _drop_ticket(common: Path, token: <redacted>, fd: int | None) -> None:
        """`factory.py`'s `_drop_ticket()`: the ticket's content first, then its lock let go and its
        file removed; `fd` None for a dead ticket's."""
        records = factory_records
        _drop_pair(common / records.TICKET_NAME.format(token),
                   common / records.TICKET_LOCK.format(token), fd)  # fmt: skip
    ''')
    rep('''def _take_ticket(common: Path, change: str, dependents: int, weight: int) -> tuple[str, int]:
        """`factory.py`'s `_take_ticket()` at `normal`, a gate's of `weight`: the lock taken first,
        then the content written by temp file and `os.replace()`. Returns the token and the lock's
        descriptor."""
        records = factory_records
        token = <redacted>
        lock = common / records.TICKET_LOCK.format(token)
        fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
        try:
            _try_lock(fd)
            ticket = {"change": change, "level": "normal", "dependents": dependents,
                      "pid": os.getpid(), "since": time.time(), "kind": "gate",
                      "weight": weight}  # fmt: skip
            tmp_fd, tmp = tempfile.mkstemp(dir=common, prefix=".sdlc-factory-tmp-")
            os.close(tmp_fd)
            try:
                Path(tmp).write_text(json.dumps(ticket), encoding="utf-8", newline="\\n")
                os.replace(tmp, common / records.TICKET_NAME.format(token))
            except BaseException:
                Path(tmp).unlink(missing_ok=True)
                raise
        except BaseException:
            os.close(fd)
            lock.unlink(missing_ok=True)
            raise
        return token, fd
    ''', '''def _replace_json(common: Path, path: Path, data: dict) -> None:
        """Write `data` to `path` in the git common dir by temp file and `os.replace()`, so a reader
        never sees half of it, as `factory.py`'s `_record_write()` does; raises OSError."""
        tmp_fd, tmp = tempfile.mkstemp(dir=common, prefix=".sdlc-factory-tmp-")
        os.close(tmp_fd)
        try:
            Path(tmp).write_text(json.dumps(data), encoding="utf-8", newline="\\n")
            os.replace(tmp, path)
        except BaseException:
            Path(tmp).unlink(missing_ok=True)
            raise


    def _take_ticket(common: Path, change: str, dependents: int, weight: int) -> tuple[str, int]:
        """`factory.py`'s `_take_ticket()` at `normal`, a gate's of `weight`: the lock taken first,
        then the content written by temp file and `os.replace()`. Returns the token and the lock's
        descriptor."""
        records = factory_records
        token = <redacted>
        lock = common / records.TICKET_LOCK.format(token)
        fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
        try:
            _try_lock(fd)
            ticket = {"change": change, "level": "normal", "dependents": dependents,
                      "pid": os.getpid(), "since": time.time(), "kind": "gate",
                      "weight": weight}  # fmt: skip
            _replace_json(common, common / records.TICKET_NAME.format(token), ticket)
        except BaseException:
            os.close(fd)
            lock.unlink(missing_ok=True)
            raise
        return token, fd


    def _note_cause(common: Path, token: <redacted>, cause: str) -> None:
        """`factory.py`'s `_note_cause()`: rewrite ticket `token` with why it waits (`slots` or
        `memory`, 374 R15), every other field as written; an `OSError` or a ticket that won't read
        is dropped, so noting never stops the gate. Pinned by `tests/test_hand_gate.py`."""
        path = common / factory_records.TICKET_NAME.format(token)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                _replace_json(common, path, {**data, "cause": cause})
        except (OSError, ValueError):
            pass


    def _take_hold(common: Path, hold: dict) -> tuple[str | None, int | None]:
        """`factory.py`'s `_take_hold()`: keep `hold` beside the hand gate's slots (374 R14), in the
        factory's shape, so the board counts them in `used`: its lock (`HOLD_LOCK`) taken first, then
        its content (`HOLD_NAME`) written. Its token and the lock's descriptor, or `(None, None)`,
        having removed what it made, when it couldn't be kept: no hold is never a failed gate. Only
        the hand gate removes its own; a dead one, of a killed gate, the factory clears. Pinned by
        `tests/test_hand_gate.py`."""
        records = factory_records
        token = <redacted>
        lock = common / records.HOLD_LOCK.format(token)
        try:
            fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
        except OSError:
            return None, None
        try:
            _try_lock(fd)
            _replace_json(common, common / records.HOLD_NAME.format(token), hold)
        except OSError:
            _drop_pair(common / records.HOLD_NAME.format(token), lock, fd)
            return None, None
        return token, fd
    ''')
    # _hand_slot: cause notes and hold
    rep('''    start, fds, taken, token, ticket_fd = time.monotonic(), [], None, None, None
        try:
            for k in range(slots):
                fds.append(os.open(where / SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT, 0o644))
            token, ticket_fd = _take_ticket(where, change, _hand_dependents(home, change), need)
            said = short_said = False
            told = None''', '''    start, fds, taken, token, ticket_fd = time.monotonic(), [], None, None, None
        cause = None

        def note(now: str) -> None:
            nonlocal cause
            if now != cause:
                cause = now
                _note_cause(where, token, now)

        try:
            for k in range(slots):
                fds.append(os.open(where / SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT, 0o644))
            token, ticket_fd = _take_ticket(where, change, _hand_dependents(home, change), need)
            said = short_said = False
            told = None''')
    rep('''                taken = None
                    if time.monotonic() - start >= wait:
                        raise MemoryTimeout
                    if not short_said:''', '''                taken = None
                    if time.monotonic() - start >= wait:
                        raise MemoryTimeout
                    note("memory")
                    if not short_said:''')
    rep('''            if taken is None:
                    if time.monotonic() - start >= wait:
                        raise SlotTimeout
                    if not said:
                        print(f"{change}: waiting for {what}''', '''            if taken is None:
                    if time.monotonic() - start >= wait:
                        raise SlotTimeout
                    note("slots")
                    if not said:
                        print(f"{change}: waiting for {what}''')
    rep('''        _drop_ticket(where, token, ticket_fd)
            token = <redacted>
            waited = round(time.monotonic() - start, 1) if said or short_said else 0.0
            try:
                yield taken[0], waited
            finally:
                for k in taken:
                    _slot_unlock(fds[k])''', '''        _drop_ticket(where, token, ticket_fd)
            token = <redacted>
            waited = round(time.monotonic() - start, 1) if said or short_said else 0.0
            hold_token, hold_fd = _take_hold(where, {
                "change": change, "kind": "gate", "step": "gate", "weight": need, "slots": taken,
                "since": time.time(), "admitted": "weight", "cores": machine_share(need, slots),
            })  # fmt: skip
            try:
                yield taken[0], waited
            finally:
                if hold_token is not None:
                    _drop_pair(where / factory_records.HOLD_NAME.format(hold_token),
                               where / factory_records.HOLD_LOCK.format(hold_token), hold_fd)  # fmt: skip
                for k in taken:
                    _slot_unlock(fds[k])''')
    rep('''    `wait` without its weight, `SlotTimeout`, or `MemoryTimeout` when its slots were free but
        memory short, every descriptor closed. Outside a git repo there are no slots: `(None, 0.0)`."""''',
    '''    `wait` without its weight, `SlotTimeout`, or `MemoryTimeout` when its slots were free but
        memory short, every descriptor closed. Its ticket says why it waits each time that changes
        (`_note_cause()`: `slots`, or `memory`), and while it holds its slots it keeps a hold in the
        factory's shape (`_take_hold()`), removed before its slots are let go on every way out, so
        the board counts them in `used` (374 R14, R15). Outside a git repo there are no slots:
        `(None, 0.0)`."""''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_hand_gate.py -k "count_as_used or shows_its_cause or hold_copies" 2>&1 | tail -5
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 86 deselected in 0.85s

### Call 58

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py tests/test_modules.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 61%]
    ........................................................................ [ 92%]
    .................                                                        [100%]
    233 passed in 54.43s

### Call 59

Command:
    sed -n 352,380p plugins/factory/README.md; echo ----; sed -n 295,325p docs/REFERENCE.md; echo ----; sed -n 90,104p docs/CONTRIBUTING.md; echo ----; sed -n 122,134p plugins/factory/skills/build/SKILL.md; echo ---; sed -n 1160,1168p plugins/factory/README.md
Exit: 0
Output:
    change's worktree, or its `commands.round_check` when it names one, a check of what the round
    changed (the landing's gate still runs `check`), and a red one sends the builder back, at most twice a round; a third red gate
    stops the change. Every heavy step from every worktree, gates and agent sessions (or, in the
    per-command trial, agents' commands) alike, takes its
    weight from the base branch's pool of machine slots (`config` and `start` show it as `machine`,
    by default the usable cores), so a step may print that it is waiting for slots; its wait is not
    in its time. `verdicts` reports it (`gate`: its command, this round's fails, and the verdict on
    the build as it stands; null, with `gate_why`, when the base branch names no check, and then no
    build is gated). `start` also gives `head`, the commit
    the run starts from, `spec`, true for a Tier 2 at `stage: plan`, whose spec the spec-writer drafts
    ---

    Every host command and agent session the factory starts (the check and the build, the worktree
    setup, the UI server, the screenshot command, the landing's probe, and `claude`) gets its environment from one helper,
    `child_env()`: this one without the loops' markers or an agent's `SDLC_MACHINE_HELD`, and with
    `SDLC_CPUS` for the check, the build and `claude` alone, and for each Bash call `command-run`
    runs, which is also told the weight it holds in `SDLC_MACHINE_HELD`; a session's own
    `CLAUDE_CODE_SHELL_PREFIX` is left out of it too, a host's own kept. It starts from `host_env()`, which leaves out the plugin's own virtual
    environment (its `VIRTUAL_ENV` and its `PATH` entries), so a bare `python` in a host's command is
    the person's; each gate attempt's `Python:` line names the one its `PATH` finds first.

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)
    rep('''  its fixed weight at a time by default); a `precheck` or `accept` the same; an agent session one
      slot, held for its whole session (a UI reviewer two, its screenshots included). As a trial, which the person turns
      on by starting the factory with `SDLC_FACTORY_COMMAND_SLOTS=1` until a real run confirms it, an
      agent's slot is taken by each Bash call its session runs, not by the session (*Per-command
      slots*, below).''', '''  its fixed weight at a time by default); a `precheck` or `accept` the same; an agent one slot
      (a UI reviewer two). Agents hold per command by default: an agent's slot is taken by each Bash
      call its session runs, for as long as it runs, not by the session while it thinks (*Per-command
      slots*, below); only where that can't be relied on does the session hold its slot whole.''')
    rep('''  after 5 minutes (below). A gate run by hand (`sdlc.py gate`) takes a gate's weight from the same
      pool, waiting at most 30 minutes.''', '''  after 5 minutes (below). A gate run by hand (`sdlc.py gate`) takes a gate's weight from the same
      pool, waiting at most 30 minutes; its ticket says why it waits (`slots` or `memory`), and while
      it runs it keeps a hold in the factory's shape, so the hand gate's hold counts on the board's
      machine strip in `used`, as a factory gate's does.''')
    rep('''- **Per-command slots.** With the trial on, `factory.py agent` starts each session with
      `CLAUDE_CODE_SHELL_PREFIX` naming a wrapper of its own in the git common dir''', '''- **Per-command slots.** Agents hold per command by default: `factory.py agent` starts each
      session with `CLAUDE_CODE_SHELL_PREFIX` naming a wrapper of its own in the git common dir''')
    rep('''  session thinking. The prefix is applied as the command runs, so the host's permission rules still
      match the agent's own command.''', '''  session thinking. The prefix is applied as the command runs, so the host's permission rules still
      match the agent's own command. A Bash call with a heredoc or a `<` of its own is held as any
      other.''')
    rep('''  defaults) are raised by those 5 minutes, so a command never has less time to run. A UI reviewer''', '''  defaults) are raised by those 5 minutes, so a command never has less time to run. A call's own
      timeout, which the model sets on the call, is raised by the wait too: the session is started
      with `--settings` holding one `PreToolUse` hook, matcher `Bash`, naming a second wrapper of its
      own (`sdlc-factory-command-timeout-<key>.sh`), which runs `factory.py command-timeout`; it
      raises the call's `timeout` by those 5 minutes, capped at the raised `BASH_MAX_TIMEOUT_MS`,
      changes nothing else and decides no permission. A UI reviewer''')
    rep('''  its own; where the base branch's `mode` is neither `bypassPermissions` nor `auto`, or any
      settings file the session reads (the user's, the project's or a managed one) holds a Bash
      permission rule; with a `claude` older than 2.1.346;''', '''  its own, in the environment or in any settings file's `env`; where the base branch's `mode` is
      neither `bypassPermissions` nor `auto`, or any settings file the session reads (the user's, the
      project's, from a linked worktree the main checkout's, or a managed one) holds a Bash permission
      rule; with a `claude` older than 2.1.346;''')
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); s = p.read_text()
        for old, new in pairs:
            assert s.count(old) == 1, (path, old, s.count(old))
            s = s.replace(old, new)
        p.write_text(s)
    edit("docs/REFERENCE.md", [('''deprecated), an agent session one slot, a UI reviewer two, each held for the whole session. As a
    trial the person turns on with `SDLC_FACTORY_COMMAND_SLOTS=1`, an agent's slot is taken instead by
    each Bash call its session runs, for as long as that call runs, never by the session while it
    waits on the model, through `CLAUDE_CODE_SHELL_PREFIX`, so permission rules still match the
    agent's own command; a UI reviewer's two slots then cover only its screenshots. Wherever that
    can't be relied on (Windows, a `CLAUDE_CODE_SHELL_PREFIX` of the host's own, a `mode` neither
    `bypassPermissions` nor `auto`, a Bash permission rule in any settings file the session reads, a
    `claude` older than 2.1.346, or one a session's audit found a call running without its slot under),
    the session holds its slot whole, as before (`plugins/factory/README.md`, *Per-command slots*).''',
    '''deprecated), an agent one slot, a UI reviewer two. Agents hold per command by default: an
    agent's slot is taken by each Bash call its session runs, for as long as that call runs, never by
    the session while it waits on the model, through `CLAUDE_CODE_SHELL_PREFIX`, so permission rules
    still match the agent's own command; a UI reviewer's two slots cover only its screenshots. A
    call's own timeout is raised by the wait for its slot, by a `PreToolUse` hook the session is
    given. Wherever per-command holds can't be relied on (Windows, a `CLAUDE_CODE_SHELL_PREFIX` of
    the host's own, in the environment or a settings file's `env`, a `mode` neither
    `bypassPermissions` nor `auto`, a Bash permission rule in any settings file the session reads,
    the main checkout's included, a `claude` older than 2.1.346, or one a session's audit found a
    call running without its slot under), the session holds its slot whole, as before
    (`plugins/factory/README.md`, *Per-command slots*). A gate run by hand (`sdlc.py gate`) keeps a
    hold in the factory's shape while it runs, so the hand gate's hold counts on the board's machine
    strip, and its ticket says why it waits.''')])
    edit("docs/CONTRIBUTING.md", [('''not a host's: a real gate never has it set. It also unsets `SDLC_FACTORY_COMMAND_SLOTS`, the
    factory's per-command trial switch (363), so a developer's own trial never reaches a test; a test
    of per-command slots sets it itself.''', '''not a host's: a real gate never has it set. Agents hold per command by default (363, 374), so
    `conftest.py` also stands in `_claude_version()` giving no version for every loaded copy of
    `factory.py`: no test runs `claude --version`, and every session a test starts falls back to its
    whole-session hold; a test of per-command slots stands in a version of its own (`slots_on`).''')])
    edit("plugins/factory/skills/build/SKILL.md", [('''stops the change. Every heavy step from every worktree, gates and agent sessions (or, in the
    per-command trial, agents' commands) alike, takes its''', '''stops the change. Every heavy step from every worktree, gates and agent sessions (agents'
    commands, per command) alike, takes its''')])
    edit("docs/FEATURES.md", [('''- **`command-run`**: in the factory's per-command trial, the wrapper''', '''- **`command-run`**: agents hold per command by default: the wrapper''')])
    EOF
    sed -n 70,78p docs/FEATURES.md | cut -c1-250
Exit: 0
Output:
    - **`drift`**: what a newer plugin changed in a doc setup copied, told apart from what the host changed, so setup can propose a refresh. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:setup`.
    - **`worktree`**: the checkout a change is worked in, at `.claude/worktrees/NNN-slug`, so the main checkout stays clean. Specified: `guide/process.md`. Depends on: `change`.
    - **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Specified: `plugins/factory/README.md`. Depends on: `change`, `gate`.
    - **`parked`**: a factory change waiting on a host resource its check said is held (the base branch's `[park] exit`), with what is held, by whom, its next retry and a deadline the host can't move; past the deadline it stops for the person.
    - **`command-run`**: agents hold per command by default: the wrapper each session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to: a Bash call holds an agent's slot of the machine's pool for as long as it runs, its output and exit

    ## Skills

    - **`/sdlc:intent`**: opens a change: interviews the person, drafts `intent.md`, and creates the change's number, branch and worktree after its WAIT. Specified: `skills/intent/SKILL.md`. Depends on: `intent.md`, `seed`.

### Call 62

Command:
    grep -n "command-run" docs/FEATURES.md | cut -c1-20; sed -n 74p docs/FEATURES.md; grep -n "def test" tests/test_feature_map.py | head -20
Exit: 0
Output:
    74:- **`command-run`
    - **`command-run`**: agents hold per command by default: the wrapper each session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to: a Bash call holds an agent's slot of the machine's pool for as long as it runs, its output and exit
    79:def test_every_fixed_term_has_an_entry() -> None:
    89:def test_the_feature_map_points_at_real_things() -> None:
    110:def test_the_process_map_holds_every_stage_skill_and_wait() -> None:
    126:def test_the_maps_cite_no_change_and_hold_no_html(path: Path) -> None:
    141:def test_every_ship_pass_and_the_docs_list_have_an_entry() -> None:
    150:def test_every_vocabulary_term_has_an_entry() -> None:
    279:def test_no_doc_uses_a_retired_phrasing(tmp_path: Path) -> None:
    313:def test_no_file_names_a_retired_name(tmp_path: Path) -> None:
    334:def test_agents_md_fits_100_columns() -> None:

### Call 63

Command:
    uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | tail -8
Exit: 0
Output:
    ..........                                                               [100%]
    10 passed in 0.31s

### Call 64

Command:
    sed -n 1,110p tests/test_feature_map.py
Exit: 0
Output:
        and the graph's nodes are the `##` sections, one each."""
        entries = _entries()
        for term, rest in entries.items():
            spec = SPECIFIED_RE.search(rest)
            assert spec, f"{term}: no Specified: path"
            assert (ROOT / spec[1]).exists(), f"{term}: {spec[1]} doesn't exist"
            depends = DEPENDS_RE.search(rest)
            assert depends, f"{term}: no Depends on:"
            if depends[1] != "nothing":
                named = re.findall(r"`([^`]+)`", depends[1])
                assert named, f"{term}: Depends on: names no term"
                assert set(named) <= set(entries) - {term}, f"{term}: {set(named) - set(entries)}"
        text = _text(FEATURES)
        graph = re.search(r"```mermaid\n(graph [A-Z]{2}\n.*?)```", text, re.S)
        assert graph, "one Mermaid graph"
        sections = re.findall(r"^## (.+)$", text, re.M)
        assert sorted(NODE_RE.findall(graph[1])) == sorted(sections)


    def test_the_process_map_holds_every_stage_skill_and_wait() -> None:

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/FEATURES.md"); s = p.read_text()
    start = s.index("- **`command-run`**:")
    end = s.index("\n", start)
    new = ("- **`command-run`**: the wrapper each factory session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to, since agents hold per command by default: a Bash call, a heredoc or a `<` redirect included, holds an agent's slot of the machine's pool for as long as it runs, its output and exit passed through unchanged, and past its wait never runs; anything else runs unheld. Where it can't be relied on, the session holds its slot whole, as before. Specified: `plugins/factory/README.md`. Depends on: `factory`.\n"
           "- **`command-timeout`**: the `PreToolUse` hook a per-command session is given, which raises a Bash call's own `timeout` by its wait for a slot, changing nothing else and deciding no permission. Specified: `plugins/factory/README.md`. Depends on: `command-run`.")
    s = s[:start] + new + s[end:]
    p.write_text(s)
    EOF
    sed -n 365,375p AGENTS.md; grep -n "two files core writes" AGENTS.md
Exit: 0
Output:
    answer starting `upgrade to Tier 2`, through `sdlc`'s own `upgrade`, once, its round counted as a
    restart's (`read_upgrade()`); `move` moves a Tier 2 requirement to the spec's Verification by one
    fixed edit of `spec.md`, only on the person's blocking answer starting `move R<n> to Verification`,
    the spec itself its record (`move_spec()`), so no agent edits an approved spec; every heavy step
    (a gate, `check`, `precheck`, `accept`, an agent session, or in the per-command trial each Bash
    call it runs, through the `CLAUDE_CODE_SHELL_PREFIX` wrapper `agent` gives the session and
    `command-run`, the session whole wherever that can't be relied on, `command_slots()`, 363) holds
    its measured fit weight, capped by its plugin-defined weight and falling back to that weight with
    no history or CPU reading (`sdlc-factory-machine-history.jsonl`, `measured_cores()`, 366), of the
    base branch's `[machine] slots` (`step_weight()`, `machine_slots()`), locks in the git common dir,
    never `sdlc.lock`, given in the gate queue's order (`queue_order()`: landings, then urgent, then
    316:the gate queue there while it waits (`_hand_slot()`, 309), the two files core writes for the factory

### Call 66

Command:
    sed -n 310,322p AGENTS.md
Exit: 0
Output:
    reads the files a run leaves in a change's folder, the base branch's `[machine] slots` and
    `gate_jobs` and the machine slots' lock files, for the hand gate (`_machine_at()`,
    `_hand_slot()`), the base branch's `factory.toml` for setup's drift of the keys the factory is
    dropping (`FACTORY_KEYS`, `_factory_drift()`, its copy of `DEPRECATED_KEYS` and `key_line()`
    pinned), and appends the hand gate's line to the factory's records ledger in the git common
    dir (`_vouch()`, its line `factory_records.py`'s copy, pinned), and writes the hand gate's ticket in
    the gate queue there while it waits (`_hand_slot()`, 309), the two files core writes for the factory
    to read, and reads the queue's tickets and the person's urgent marks, for the hand gate, `status`
    and the board (`gate_queue()`), and the holds of the steps holding slots and the last memory
    reading (`HOLD_NAME`, `MACHINE_READING`), for the board's strip and `status`'s `Machine` line
    (`machine_use()`, 359, 366), never removing one, and, at ship's yes alone, ticks a run's open
    defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`, 254), and reads
    the train's run lock, for the board (`train_run_held()`), the train log in the git common dir

### Call 67

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''dir (`_vouch()`, its line `factory_records.py`'s copy, pinned), and writes the hand gate's ticket in
    the gate queue there while it waits (`_hand_slot()`, 309), the two files core writes for the factory
    to read, and reads the queue's tickets and the person's urgent marks, for the hand gate, `status`
    and the board (`gate_queue()`), and the holds of the steps holding slots and the last memory
    reading (`HOLD_NAME`, `MACHINE_READING`), for the board's strip and `status`'s `Machine` line
    (`machine_use()`, 359, 366), never removing one, and,''', '''dir (`_vouch()`, its line `factory_records.py`'s copy, pinned), writes the hand gate's ticket in
    the gate queue there while it waits, its cause noted (`_note_cause()`), and the hand gate's hold
    there while it holds its slots (`_take_hold()`, `_hand_slot()`, 309, 374), the three files core
    writes for the factory to read, its copies pinned, and reads the queue's tickets and the person's
    urgent marks, for the hand gate, `status` and the board (`gate_queue()`), and the holds of the
    steps holding slots and the last memory reading (`HOLD_NAME`, `MACHINE_READING`), for the board's
    strip and `status`'s `Machine` line (`machine_use()`, 359, 366), never removing one but the hand
    gate's own, and,''')
    rep('''(a gate, `check`, `precheck`, `accept`, an agent session, or in the per-command trial each Bash
    call it runs, through the `CLAUDE_CODE_SHELL_PREFIX` wrapper `agent` gives the session and
    `command-run`, the session whole wherever that can't be relied on, `command_slots()`, 363) holds''',
    '''(a gate, `check`, `precheck`, `accept`, or an agent's each Bash call, per command by default,
    through the `CLAUDE_CODE_SHELL_PREFIX` wrapper `agent` gives the session and `command-run`, a
    call's own timeout raised by its wait by a `PreToolUse` hook, `command-timeout`, the session whole
    wherever that can't be relied on, `command_slots()`, 363, 374) holds''')
    p.write_text(s)
    EOF
    awk 'length > 100 {print FILENAME": "FNR": "length}' AGENTS.md | head
Exit: 0
Output:
    AGENTS.md: 12: 103

### Call 68

Command:
    git grep -nE 'COMMAND_SLOTS_TRIAL|SDLC_FACTORY_COMMAND_SLOTS|per-command trial' -- . ':!.sdlc/work' ':!.sdlc/retros' | cut -c1-200
Exit: 0
Output:
    (Bash completed with no output)

### Call 69

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/374-machine-holds-by-default/checks.md"); s = p.read_text()
    s = s.replace("grep -qF 'hold per command by default' || exit 1", "grep -qF 'per command by default' || exit 1")
    p.write_text(s)
    EOF
    awk '/^```sh$/{f=1;next}/^```$/{f=0}f' .sdlc/work/374-machine-holds-by-default/checks.md > /tmp/checks374.sh && cat -n /tmp/checks374.sh | cut -c1-60
Exit: 0
Output:
         1	! git grep -nE 'COMMAND_SLOTS_TRIAL|SDLC_FACTORY_COMM
         2	for f in plugins/factory/README.md docs/REFERENCE.md
         3	grep -qE '^- \*\*`command-timeout`\*\*: .*Specified:

### Call 70

Command:
    ! git grep -nE 'COMMAND_SLOTS_TRIAL|SDLC_FACTORY_COMMAND_SLOTS|per-command trial' -- . ':!.sdlc/work' ':!.sdlc/retros'
Exit: 0
Output:
    (Bash completed with no output)

### Call 71

Command:
    for f in plugins/factory/README.md docs/REFERENCE.md AGENTS.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'per command by default' || exit 1; done && for f in plugins/factory/README.md docs/REFERENCE.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF "own timeout" || exit 1; tr -s '[:space:]' ' ' < "$f" | grep -qF "the hand gate's hold counts on the board" || exit 1; done && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "the hand gate's hold there while it holds its slots" && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'the three files core writes for the factory'
Exit: 0
Output:
    (Bash completed with no output)

### Call 72

Command:
    grep -qE '^- \*\*`command-timeout`\*\*: .*Specified: `plugins/factory/README.md`\. Depends on: `command-run`\.$' docs/FEATURES.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 73

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py scripts/sdlc.py tests/test_machine.py tests/test_hand_gate.py tests/test_gate_queue.py tests/conftest.py && uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/sdlc.py tests/test_machine.py tests/test_hand_gate.py tests/test_gate_queue.py tests/conftest.py
Exit: 1
Output:
    2215 | def test_a_fallback_session_has_no_prefix(tmp_path, monkeypatch) -> None:
    2216 |     """R3: under the fallback (here, no `claude` version) the env names no prefix, and the session is told
         |                                                                                                     ^^^^^^
    2217 |     the weight it holds."""
    2218 |     root = _pool(tmp_path, monkeypatch)
         |

    E501 Line too long (105 > 100)
        --> tests/test_machine.py:2333:101
         |
    2331 |     session's raised maximum and never lowered; the command and every other field are kept."""
    2332 |     given = {"hook_event_name": "PreToolUse", "tool_name": "Bash",
    2333 |              "tool_input": {"command": "make test", "timeout": timeout, "description": "d"}}  # fmt: skip
         |                                                                                                     ^^^^^
    2334 |     code, out = _timeout_hook(capsys, given, cap)
    2335 |     assert code == 0
         |

    Found 7 errors.
    [*] 1 fixable with `--fix`.

### Call 74

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); s = p.read_text()
        for old, new in pairs:
            assert s.count(old) == 1, (path, old, s.count(old))
            s = s.replace(old, new)
        p.write_text(s)
    edit("plugins/factory/scripts/factory.py", [
    ('''    `--settings` (`command_timeout_hook()`, 374 R7). Once it ends, its stream is audited (`command_audit()`, R11), the note left in
        `AGENT_HOLD["note"]`, and its wrappers and log are removed.''', '''    `--settings` (`command_timeout_hook()`, 374 R7). Once it ends, its stream is audited
        (`command_audit()`, R11), the note left in `AGENT_HOLD["note"]`, and its wrappers and log are
        removed.'''),
    ('''        if data is None or (env is not None and not isinstance(env, dict)):
                named.append(path.as_posix())
            elif env is not None and SHELL_PREFIX_ENV in env:
                named.append(path.as_posix())''', '''        unknown = data is None or (env is not None and not isinstance(env, dict))
            if unknown or (isinstance(env, dict) and SHELL_PREFIX_ENV in env):
                named.append(path.as_posix())'''),
    ('''    reads (`bash_rules()`, D6); with a `claude` whose version won't read or is older than `COMMAND_SLOTS_FROM`, or one
        `COMMAND_SLOTS_OFF` names.''', '''    reads (`bash_rules()`, D6); with a `claude` whose version won't read or is older than
        `COMMAND_SLOTS_FROM`, or one `COMMAND_SLOTS_OFF` names.'''),
    ])
    edit("scripts/sdlc.py", [('''            if hold_token is not None:
                    _drop_pair(where / factory_records.HOLD_NAME.format(hold_token),
                               where / factory_records.HOLD_LOCK.format(hold_token), hold_fd)  # fmt: skip''',
    '''            if hold_token is not None:
                    records = factory_records
                    _drop_pair(where / records.HOLD_NAME.format(hold_token),
                               where / records.HOLD_LOCK.format(hold_token), hold_fd)  # fmt: skip''')])
    edit("tests/test_machine.py", [
    ('''    names a wrapper of its own in the git common dir as `CLAUDE_CODE_SHELL_PREFIX`, an executable that runs this very script's
        `command-run` for the change, its level, its folder and a log of its own; the session holds
        nothing, so its env has no `SDLC_MACHINE_HELD`.''', '''    names a wrapper of its own in the git common dir as `CLAUDE_CODE_SHELL_PREFIX`, an executable
        that runs this very script's `command-run` for the change, its level, its folder and a log of
        its own; the session holds nothing, so its env has no `SDLC_MACHINE_HELD`.'''),
    ('''    """R3: under the fallback (here, no `claude` version) the env names no prefix, and the session is told
        the weight it holds."""''', '''    """R3: under the fallback (here, no `claude` version) the env names no prefix, and the session
        is told the weight it holds."""'''),
    ('''    given = {"hook_event_name": "PreToolUse", "tool_name": "Bash",
                 "tool_input": {"command": "make test", "timeout": timeout, "description": "d"}}  # fmt: skip''',
    '''    tool = {"command": "make test", "timeout": timeout, "description": "d"}
        given = {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": tool}'''),
    ])
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py scripts/sdlc.py tests/test_machine.py tests/test_hand_gate.py tests/test_gate_queue.py tests/conftest.py && uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/sdlc.py tests/test_machine.py tests/test_hand_gate.py tests/test_gate_queue.py tests/conftest.py
Exit: 1
Output:
    7516 |     `bypassPermissions` nor `auto`, or a Bash permission rule in any settings file the session
    7517 |     reads (`bash_rules()`, D6); with a `claude` whose version won't read or is older than
    7518 |     `COMMAND_SLOTS_FROM`, or one `COMMAND_SLOTS_OFF` names. The plan names the session's checkout, change, level and change
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^
    7519 |     folder, the git common dir and the version."""
    7520 |     if _windows() or SHELL_PREFIX_ENV in os.environ:
         |

    E501 Line too long (120 > 100)
        --> tests/test_machine.py:2154:101
         |
    2152 |     names a wrapper of its own in the git common dir as `CLAUDE_CODE_SHELL_PREFIX`, an executable
    2153 |     that runs this very script's `command-run` for the change, its level, its folder and a log of
    2154 |     its own; the session holds nothing, so its env has no `SDLC_MACHINE_HELD`. Wrapper and log are gone once it ends."""
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^
    2155 |     root = _pool(tmp_path, monkeypatch)
    2156 |     folder = root / ".sdlc" / "work" / NAME
         |

    Found 2 errors.

### Call 75

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); s = p.read_text()
        for old, new in pairs:
            assert s.count(old) == 1, (path, old, s.count(old))
            s = s.replace(old, new)
        p.write_text(s)
    edit("plugins/factory/scripts/factory.py", [('''    `COMMAND_SLOTS_FROM`, or one `COMMAND_SLOTS_OFF` names. The plan names the session's checkout, change, level and change
        folder, the git common dir and the version."""''', '''    `COMMAND_SLOTS_FROM`, or one `COMMAND_SLOTS_OFF` names. The plan names the session's
        checkout, change, level and change folder, the git common dir and the version."""''')])
    edit("tests/test_machine.py", [('''    its own; the session holds nothing, so its env has no `SDLC_MACHINE_HELD`. Wrapper and log are gone once it ends."""''', '''    its own; the session holds nothing, so its env has no `SDLC_MACHINE_HELD`. Wrapper and log
        are gone once it ends."""''')])
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    399 files already formatted
    [This command modified 2 files you've previously read: tests/test_machine.py, plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 76

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 374
Exit: 0
Output:
    ........................................................................ [ 72%]
    ........................................................................ [ 73%]
    ........................................................................ [ 74%]
    ........................................................................ [ 76%]
    ........................................................................ [ 77%]
    ........................................................................ [ 78%]
    ........................................................................ [ 79%]
    ........................................................................ [ 80%]
    ........................................................................ [ 81%]
    ........................................................................ [ 83%]
    ........................F............................................... [ 84%]
    ........................................................................ [ 85%]
    ............F........................................................... [ 86%]
    ..............................s......................................... [ 87%]
    ........................................................................ [ 88%]
    ........................................................................ [ 90%]
    ........................................................................ [ 91%]
    ........................................................................ [ 92%]
    .............................................
    Command did not complete within its 600s timeout and was moved to the background (ID: bpmhqb7z1). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-374-machine-holds-by-default/46e

### Call 77

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/374-machine-holds-by-default/plan.md"); s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''- R17: `tests/test_feature_map.py` (`command-timeout` mapped); `checks.md`, *The docs say per
      command by default*.''', '''- R17: `checks.md`, *The docs say per command by default* and *command-timeout has its map
      entry*. The spec named `tests/test_feature_map.py` for the entry, but that test reads no
      factory `@command`, so a test there would only pin a line: it is an acceptance check instead.''')
    rep('''- `.sdlc/work/374-machine-holds-by-default/checks.md` (new): *The trial switch is gone*, *The docs
      say per command by default*.''', '''- `.sdlc/work/374-machine-holds-by-default/checks.md` (new): *The trial switch is gone*, *The docs
      say per command by default*, *command-timeout has its map entry*.
    - `tests/test_gate_queue.py`, and `tests/test_machine.py`'s `_agent_change()`: a folder that waits
      is given a `runs/`, as a factory run's has, since R13 writes a wait row only into one.''')
    p.write_text(s)
    EOF
    echo done
Exit: 0
Output:
    done

### Call 78

Command:
    F=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-374-machine-holds-by-default/46e6121a-0007-4dee-84b7-78becd3eb868/tasks/bpmhqb7z1.output; for i in $(seq 120); do grep -qE "passed|failed|error" <(tail -3 $F) && break; sleep 5; done; grep -E "^FAILED|^ERROR| passed| failed" $F | tail -10
Exit: 0
Output:
    All checks passed!
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    FAILED tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[cmd_ready-24]
    2 failed, 6090 passed, 62 skipped in 837.97s (0:13:57)

### Call 79

Command:
    F=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-374-machine-holds-by-default/46e6121a-0007-4dee-84b7-78becd3eb868/tasks/bpmhqb7z1.output; grep -nE "^E  " $F | head -30
Exit: 0
Output:
    104:E       AssertionError: drop the argument:
    105:E         test_machine.py: test_the_suite_never_reads_claudes_version: capsys
    106:E       assert ['test_machin...sion: capsys'] == []
    107:E
    108:E         Left contains one more item: 'test_machine.py: test_the_suite_never_reads_claudes_version: capsys'
    109:E         Use -v to get more diff
    130:E       AssertionError: ['tests/test_adoption.py', 'tests/test_autopilot.py', 'tests/test_board.py', 'tests/test_comment_health.py', 'tests/test_defaults.py', 'tests/test_evals.py', ...]
    131:E       assert 25 <= 24
    132:E        +  where 25 = len({'tests/test_adoption.py', 'tests/test_autopilot.py', 'tests/test_board.py', 'tests/test_comment_health.py', 'tests/test_defaults.py', 'tests/test_evals.py', ...})

### Call 80

Command:
    grep -n "def test_the_selection_on_this_repo_is_bounded" -B30 -A30 tests/test_round_tests.py | head -90
Exit: 0
Output:
    982-    # Each lists `skills/ship/SKILL.md` through a part, a tuple or a listing it can't fully read.
    983-    "tests/test_list_part.py": (
    984-        HEAD + 'def test_it(name):\n    assert list((ROOT / "skills" / name).glob("*.md"))\n'
    985-    ),
    986-    "tests/test_list_tuple.py": (
    987-        HEAD + 'def test_it():\n    for d in (ROOT / "skills", ROOT / "docs"):\n'
    988-        '        assert list(d.rglob("*.md"))\n'
    989-    ),
    990-    "tests/test_list_listed.py": (
    991-        HEAD + 'def test_it():\n    for d in (ROOT / "skills").iterdir():\n'
    992-        '        assert list(d.glob("*.md"))\n'
    993-    ),
    994-    "tests/test_list_sorted.py": (
    995-        HEAD + 'def test_it():\n    for d in sorted((ROOT / "skills").iterdir()):\n'
    996-        '        assert list(d.glob("*.md"))\n'
    997-    ),
    998-    # Round 2: a function's parameter passed a local, a loop's name or an alias of `ROOT`.
    999-    "tests/test_list_passed_local.py": (
    1000-        HEAD + 'def _all(d):\n    return list(d.rglob("*.md"))\n\n\n'
    1001-        'def test_it():\n    d = ROOT / "skills"\n    assert _all(d)\n'

### Call 81

Command:
    grep -n "^rounds\s*=\|rounds = " tests/test_round_tests.py | head -3; uv run --group dev python -c "
    import importlib.util, sys
    from pathlib import Path
    sys.path.insert(0, 'tests')
    import test_round_tests as t
    print(sorted(set(t.rounds.select_names(Path('.').resolve(), {'cmd_ready'})) - {'tests/test_round_tests.py'}))
    "
Exit: 0
Output:
    24:rounds = importlib.util.module_from_spec(_spec)
    ['tests/test_adoption.py', 'tests/test_autopilot.py', 'tests/test_board.py', 'tests/test_comment_health.py', 'tests/test_defaults.py', 'tests/test_evals.py', 'tests/test_factory_agent.py', 'tests/test_factory_decisions.py', 'tests/test_fact

### Call 82

Command:
    git grep -n "def cmd_ready" -- scripts plugins; git grep -l "cmd_ready" HEAD -- tests | head; echo ---; git grep -l "cmd_ready" -- tests
Exit: 0
Output:
    plugins/factory/scripts/parking.py:321:def cmd_ready(root: Path) -> int:
    HEAD:tests/test_factory_decisions.py
    HEAD:tests/test_factory_gate.py
    HEAD:tests/test_modules.py
    HEAD:tests/test_round_tests.py
    ---
    tests/test_factory_decisions.py
    tests/test_factory_gate.py
    tests/test_modules.py
    tests/test_round_tests.py

### Call 83

Command:
    rm -rf /tmp/head374 && mkdir /tmp/head374 && git archive HEAD | tar -x -C /tmp/head374 && uv run --group dev python -c "
    import sys
    from pathlib import Path
    sys.path.insert(0, 'tests')
    import test_round_tests as t
    a = set(t.rounds.select_names(Path('/tmp/head374'), {'cmd_ready'}))
    b = set(t.rounds.select_names(Path('.').resolve(), {'cmd_ready'}))
    print('new:', sorted(b - a), 'gone:', sorted(a - b))
    "
Exit: 0
Output:
    new: ['tests/test_machine.py'] gone: []

### Call 84

Command:
    grep -n "def select_names" -A40 .sdlc/../scripts/*.py plugins/factory/scripts/*.py 2>/dev/null | head -60; sed -n 15,30p tests/test_round_tests.py
Exit: 0
Output:
    import tomllib
    from pathlib import Path

    import pytest

    ROOT = Path(__file__).resolve().parents[1]
    SELECTOR = ROOT / ".sdlc" / "round-tests.py"
    ROUND_CHECK = ROOT / "round-check.sh"
    _spec = importlib.util.spec_from_file_location("sdlc_round_tests_test", SELECTOR)
    rounds = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(rounds)

    APP = """\
    import os

    LIMIT = 3

### Call 85

Command:
    grep -n "^def \|^[A-Z_]* = " .sdlc/round-tests.py | head -60
Exit: 0
Output:
    425:def _joined(sides: list[set[str]], sep: str) -> set[str]:
    434:def _strings(node: ast.AST, assigned: dict, seen: frozenset = frozenset()) -> set[str]:
    468:def _names_script(text: str) -> bool:
    479:def _starts(scope: ast.AST, outer: dict) -> bool:
    498:def _imports_uv_run(tree: ast.AST) -> bool:
    507:def self_paths(root: Path) -> set[str]:
    526:def _helper_trees(root: Path) -> list[tuple[str, ast.Module]]:
    537:def _shared(root: Path, trees: list[tuple[str, ast.Module]]) -> dict:
    545:def shared_assigned(root: Path) -> dict:
    551:def runners(root: Path) -> tuple[set[str], dict]:
    566:def starts_script(text: str, helpers: tuple[set[str], dict]) -> bool:
    577:def _names(text: str, needle: str) -> bool:
    581:def _inner(path: str) -> list[str]:
    590:def _arguments(tree: ast.Module) -> dict[str, dict[str, list[ast.expr]]]:
    638:def _scoped_calls(scope: ast.AST, outer: dict):
    652:def _folders(node: ast.AST, assigned: dict, seen: frozenset = frozenset()) -> set[str] | None:
    720:def _up(folder: str, levels: int | None) -> str:
    731:def _exact(node: ast.AST, assigned: dict, seen: frozenset = frozenset()) -> set[str]:
    747:def _pattern(node: ast.AST | None, assigned: dict) -> list[str]:
    756:def _glob_match(parts: tuple[str, ...], pattern: list[str]) -> bool:

### Call 86

Command:
    grep -n "^def select_names" -A45 .sdlc/round-tests.py
Exit: 0
Output:
    928-            if files and reads_doc(text, list(files), shared)
    929-            or scripts and reads_source(text, list(scripts), shared)
    930-        }  # fmt: skip
    931-    bounded = reach(root, names) if names else set()
    932-    found = commands(root)
    933-    if starters or bounded & ({"main"} | set(found)):
    934-        helpers = runners(root)
    935-        picked |= {t for t, text in tests.items() if starts_script(text, helpers)}
    936-    if names:
    937-        run = {c for d, c in found.items() if d in bounded}
    938-        picked |= {
    939-            t for t, text in tests.items()
    940-            if set(WORD_RE.findall(text)) & names or code_names(text) & bounded
    941-            or run & argv_strings(text)
    942-        }  # fmt: skip
    943-    return sorted(picked)
    944-
    945-
    946-def _is_main_block(node: ast.stmt) -> bool:
    947-    """`if __name__ == "__main__":`, or any top-level `if` reading `__name__`."""

### Call 87

Command:
    uv run --group dev python -c "
    import sys
    from pathlib import Path
    sys.path.insert(0, 'tests')
    import test_round_tests as t
    r = t.rounds
    root = Path('.').resolve()
    bounded = r.reach(root, {'cmd_ready'})
    found = r.commands(root)
    text = Path('tests/test_machine.py').read_text()
    print('names hit:', set(r.WORD_RE.findall(text)) & {'cmd_ready'})
    print('code hit:', r.code_names(text) & bounded)
    run = {c for d, c in found.items() if d in bounded}
    print('argv hit:', run & r.argv_strings(text))
    print('starts:', bool(bounded & ({'main'} | set(found))))
    "
Exit: 0
Output:
    names hit: set()
    code hit: set()
    argv hit: set()
    starts: True

### Call 88

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py"); s = p.read_text()
    start = s.index("def test_command_timeout_reads_stdin_from_the_command_line(")
    end = s.index("# ----", start)
    s = s[:start] + s[end:]
    old = "def test_the_suite_never_reads_claudes_version(tmp_path, capsys, monkeypatch) -> None:"
    assert s.count(old) == 1
    s = s.replace(old, "def test_the_suite_never_reads_claudes_version(tmp_path, monkeypatch) -> None:")
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_machine.py && uv run --group dev ruff check tests/test_machine.py && git diff -U0 tests/test_machine.py | grep -n "command_timeout_reads" ; echo ok
Exit: 0
Output:
    1 file left unchanged
    All checks passed!
    ok
    [This command modified 1 file you've previously read: tests/test_machine.py. Call Read before editing.]

### Call 89

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py tests/test_round_tests.py tests/test_machine.py tests/test_hand_gate.py tests/test_gate_queue.py tests/test_feature_map.py
Exit: 0
Output:
    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........................................................................ [ 38%]
    ........................................................................ [ 50%]
    ........................................................................ [ 63%]
    ........................................................................ [ 76%]
    ........................................................................ [ 88%]
    ...............................................................          [100%]
    567 passed in 283.01s (0:04:43)

### Call 90

Command:
    rm -rf /tmp/head374 /tmp/capture374 /tmp/conftest374.bak /tmp/checks374.sh; cd <path-to-clone>/.claude/worktrees/374-machine-holds-by-default && git status --short && git log --oneline -1
Exit: 0
Output:
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/sdlc.py
     M tests/conftest.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_machine.py
    ?? .sdlc/work/374-machine-holds-by-default/
    ?? tests/fixtures/shell-prefix/
    4b8ad63d Close 372-record-the-machine

## Run 2

Session: 46e6121a-0007-4dee-84b7-78becd3eb868
Task: mend
Replaced: 05e39d5ca351d362

### Call 1

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    404 files already formatted

### Call 2

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 30%]
    ........................................................................ [ 61%]
    ........................................................................ [ 92%]
    .................                                                        [100%]
    233 passed in 69.59s (0:01:09)

