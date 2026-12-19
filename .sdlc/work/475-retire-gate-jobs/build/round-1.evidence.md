# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2695afeb-bc5d-46b3-b72c-c7d0b576467d
Task: build

### Call 1

Command:
    ls .sdlc/work/475-retire-gate-jobs && cat .sdlc/work/475-retire-gate-jobs/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `./check.sh` runs ruff, the format check, the full suite and `claude plugin validate --strict`,
      and exits 0. Its pytest summary shows `passed` with no failures and more than zero collected.
    - `uv run --group dev pytest -q tests/test_machine.py tests/test_hand_gate.py
      tests/test_factory_park.py tests/test_setup_lifecycle.py tests/test_factory_agent.py
      tests/test_factory_gate.py tests/test_factory_loop.py tests/test_factory_ui.py` runs the touched
      files alone, all green.
    - `uv run --quiet --script scripts/sdlc.py release --check`, from the main checkout after landing,
      has no `shim gate-jobs` refusal. Other refusals (none expected) are the release's own business.
    - `uv run --quiet --script plugins/factory/scripts/factory.py config`, in this repo, which sets no
      `gate_jobs`, shows no `gate_jobs` warning and `"machine": {..., "gate_jobs": 1, ...}`.
    - `checks.md`'s two sections (R5, R6) exit 0 through `sdlc.py accept`.
    - The person's, after the release: on a host whose base branch sets `gate_jobs`, `/sdlc:setup`
      shows the factory key as `breaking` and proposes removing the line. Run once by hand on a real
      host; it is not a requirement's check.

    ?? .sdlc/work/475-retire-gate-jobs/
    4339791b File 2026-12-19-36
    ed293950 Close 473-unsplit-citation-says-why
    90403783 A citation inside a call the evidence check can't split says so, and what to run instead

### Call 2

Command:
    git grep -n "gate_jobs\|GATE_JOBS\|DEPRECATED_KEYS\|gate-jobs" -- scripts plugins .sdlc/deprecations.toml docs AGENTS.md | grep -v "^tests/" | head -150
Exit: 0
Output:
    scripts/factory_records.py:2685:    return range(0, min(slots, max(1, gate_jobs)))
    scripts/factory_records.py:2688:def slot_range(kind: str, slots: int, gate_jobs: int) -> range:
    scripts/factory_records.py:2691:        return range(step_weight("gate", slots, gate_jobs) - 1, slots)
    scripts/factory_records.py:2696:    kind: str, weight: int, left: set[int], slots: int, gate_jobs: int, *, turn: bool = True
    scripts/factory_records.py:2701:        return [k for k in reversed(slot_range(kind, slots, gate_jobs)) if k in left][:weight]
    scripts/factory_records.py:2702:    turns = gate_turns(slots, gate_jobs)
    scripts/factory_records.py:2714:    queue: list[dict], mine: str, free: set[int], slots: int, gate_jobs: int, strict: bool = False
    scripts/factory_records.py:2721:        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs, turn=turn)
    scripts/factory_records.py:2728:            left -= set(slot_pick("gate", 1, left, slots, gate_jobs))
    scripts/sdlc.py:3983:# (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `DEFAULTS["gate_jobs"]`, `_try_lock()`,
    scripts/sdlc.py:3984:# `_gate_jobs()` and `_machine()`, `machine_slots()`, and for the machine's share `SDLC_CPUS`,
    scripts/sdlc.py:3996:GATE_JOBS_DEFAULT = 1
    scripts/sdlc.py:4127:    cores; `gate_jobs`; and `gate_weight`. A change can't give its own gate more room. Anything the
    scripts/sdlc.py:4135:    jobs = data.get("gate_jobs", GATE_JOBS_DEFAULT)
    scripts/sdlc.py:4137:        jobs = GATE_JOBS_DEFAULT
    scripts/sdlc.py:4144:    return {"slots": slots, "gate_jobs": jobs, "gate_weight": weight}
    scripts/sdlc.py:4629:    plan = factory_records.take_plan(queue, mine, set(free), machine["slots"], machine["gate_jobs"])
    scripts/sdlc.py:4685:            mine = factory_records.slot_pick("gate", need, set(free), slots, machine["gate_jobs"])
    scripts/sdlc.py:12558:# no-op. Core's copy of the factory's `DEPRECATED_KEYS`, which it may outlive: an entry stays here
    scripts/sdlc.py:12563:    "gate_jobs": {"now": "[machine] slots", "until": "1.16.0", "default": 1},

### Call 3

Command:
    git grep -n "gate_jobs\|GATE_JOBS\|DEPRECATED_KEYS\|gate-jobs" -- tests | head -150
Exit: 0
Output:
    tests/test_machine.py:419:def test_gate_jobs_still_bounds_the_gates_at_once(tmp_path, monkeypatch, slots, jobs) -> None:
    tests/test_machine.py:420:    """R2: `gate_jobs` gates run side by side in the pool, each on its turn, and one more waits,
    tests/test_machine.py:875:    def place(fds, queue, mine, slots, gate_jobs, strict):
    tests/test_machine.py:876:        return real(fds, queue, mine, slots, gate_jobs, False)
    tests/test_machine.py:3711:    """370 R3: under `gate_jobs = 1`, two gates admitted by fit whose cores fit together both
    tests/test_machine.py:3728:    """370 R4: in a pool of 10 under `gate_jobs = 3` (turns 0 to 2, a fixed gate 2 slots), a
    tests/test_modules.py:1008:    `gate_jobs`, one argument; the setup and the UI commands pass none, so they are never given an
    tests/test_setup_lifecycle.py:368:FACTORY_TEXT = "# the budget\ngate_jobs = 3   # two gates swapped\n\n[machine]\nslots = 8\n"
    tests/test_setup_lifecycle.py:395:    assert entry["class"] == "deprecated" and entry["where"] == f"{FACTORY}: gate_jobs"
    tests/test_setup_lifecycle.py:396:    assert (entry["line"], entry["text"]) == (2, "gate_jobs = 3   # two gates swapped")
    tests/test_setup_lifecycle.py:400:    _factory_on_main(repo, "gate_jobs = 1\n")
    tests/test_setup_lifecycle.py:406:    """357 R2: on the setup case's fixture, which `readiness` calls complete, `gate_jobs`
    tests/test_setup_lifecycle.py:442:    _factory_on_main(repo, "[machine]\nslots = 8\n# gate_jobs = 3\n")
    tests/test_setup_lifecycle.py:444:    _factory_on_main(repo, "gate_jobs = = 3\n")
    tests/test_setup_lifecycle.py:446:    _factory_on_main(repo, "gate_jobs = 3\n")
    tests/test_setup_lifecycle.py:450:    (other / FACTORY).write_text("gate_jobs = 3\n", encoding="utf-8")
    tests/test_setup_lifecycle.py:462:    (tree / FACTORY).write_text("gate_jobs = 3\n", encoding="utf-8")
    tests/test_setup_lifecycle.py:468:    _git(tree, "commit", "-q", "-m", "no gate_jobs on the change")
    tests/test_setup_lifecycle.py:469:    _factory_on_main(repo, "gate_jobs = 3\n")
    tests/test_setup_lifecycle.py:490:    _factory_on_main(repo, '"gate_jobs" = 3\n')

### Call 4

Command:
    sed -n 270,320p plugins/factory/scripts/factory.py && echo ---- && sed -n 1000,1110p plugins/factory/scripts/factory.py && echo ---- && sed -n 1180,1320p plugins/factory/scripts/factory.py
Exit: 0
Output:
    STEP_KINDS = ("gate", "accept", "agent", "ui-agent")


    def step_weight(kind: str, slots: int, gate_jobs: int) -> int:
        """The slots a step of `kind` takes from a pool of `slots` (355 R3): a gate and an accept the
        pool's `GATE_SHARE` divided by `gate_jobs`, an agent 1, taken by each command its session runs
        (`command-run`, 363) or, under the fallback, by the whole session, a UI reviewer's (whose hold
        covers its screenshots) 2; each between 1 and `slots`. The plugin's alone: no host key sets
        one. The fixed weight: a step admitted by measured fit takes `fit_weight()`, never more than
        this, and falls back to this with no history or CPU reading (366). Pure; `factory_records.py`
        keeps a copy, pinned."""
        if kind in ("gate", "accept"):
            weight = max(1, (slots * GATE_SHARE[0] // GATE_SHARE[1]) // max(1, gate_jobs))
        elif kind == "agent":
            weight = 1
        elif kind == "ui-agent":
            weight = 2
        else:
            raise ValueError(f"no weight for a step of kind {kind!r}: one of {', '.join(STEP_KINDS)}")
        return max(1, min(weight, slots))

### Call 5

Command:
    sed -n 3975,4000p scripts/sdlc.py && echo ---- && sed -n 4110,4150p scripts/sdlc.py && echo ---- && sed -n 12550,12575p scripts/sdlc.py && echo ---- && cat .sdlc/deprecations.toml && echo ---- && sed -n 6300,6315p plugins/factory/scripts/factory.py && sed -n 6470,6545p plugins/factory/scripts/factory.py
Exit: 0
Output:
        `factory_records.py` keeps a copy, pinned."""
        left = set(free)
        for ticket in queue:
            turn = ticket.get("turn", True)
            avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs, turn=turn)
            if ticket["token"] == mine:
                return avail if len(avail) >= ticket["weight"] else None
            if strict and len(avail) < ticket["weight"]:
                continue
            left -= set(avail)
            if ticket["kind"] == "gate" and not turn and ticket.get("cause") == "cpu":
                left -= set(slot_pick("gate", 1, left, slots, gate_jobs))
        return None


    def gate_dependents(root: Path, change: str) -> int:
        """How many open changes wait on `change` (309 R6): each change worktree's own, not `stage:
        dropped` and not `change` itself, whose `depends_on:` or `runs/held.md` names it, matched by
        `names_change()`, each counted once. A tree whose `intent.md` won't read (not UTF-8, or gone
        under a close) is skipped: an ordering hint never stops a gate. Its own reading, never

### Call 6

Command:
    sed -n 1,175p tests/test_machine.py && echo ---- && sed -n 400,460p tests/test_machine.py
Exit: 0
Output:
        root = _repo(tmp_path)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        machine = factory.machine_of(slots, jobs)
        room = slots - machine["gate_weight"] + 1
        with ExitStack() as stack:
            for n in range(room):
                stack.enter_context(factory.machine_slots(root, machine, f"0{n:02}-agent", "agent"))
            _full(root, machine, "agent", "099-agent")
            with factory.machine_slots(root, machine, "001-agent", "gate", held=1) as (_, waited):
                assert waited == 0.0, "a check inside an agent waited behind the agents"


    KINDS = ["gate", "accept", "agent", "ui-agent"]


    @pytest.mark.parametrize("kind", KINDS)
    def test_memory_pressure_holds_every_kind(tmp_path, monkeypatch, capsys, kind) -> None:
        """R10: a step of any kind that finds its weight free under pressure lets it go and waits on
        memory, past the wait `MemoryWaitExpired`, holding nothing; with nothing free, memory is
        never read, and the wait is a slot wait."""

### Call 7

Command:
    sed -n 600,730p tests/test_hand_gate.py && echo ---- && sed -n 815,900p tests/test_hand_gate.py && echo ---- && sed -n 1195,1235p tests/test_hand_gate.py
Exit: 0
Output:
        if not factory_on:
            assert not taken and "waiting" not in got.err and out["waited"] == 0.0, got
            return
        assert got.err.count(HAND_MEMORY_LINE + "30 minutes") == 1, got.err
        assert len(taken) == 4 and float(started.read_text()) >= taken[-1]
        assert out["waited"] >= 0.5, out


    def test_a_hand_gate_past_its_memory_wait_refuses(repo, capsys, monkeypatch, tmp_path) -> None:
        """237 R10: still short of memory at `SLOT_WAIT`, the hand gate refuses, runs nothing, and
        leaves the record untouched."""
        _factory_on(monkeypatch)
        _on_main(repo, "gate_jobs = 1\n")
        stamp = tmp_path / "ran"
        _base_check(repo, f'touch "{stamp.as_posix()}"')
        monkeypatch.setattr(sdlc, "SLOT_WAIT", 0.3)
        monkeypatch.setattr(sdlc, "MEMORY_POLL", 0.05)
        _readings(monkeypatch, True)
        capsys.readouterr()
        code, out = _gate(repo, capsys)

### Call 8

Command:
    sed -n 870,930p tests/test_factory_gate.py && echo ---- && sed -n 1036,1060p tests/test_factory_gate.py && echo ---- && sed -n 480,512p tests/test_factory_agent.py && echo ---- && sed -n 50,110p tests/test_factory_loop.py && echo ---- && sed -n 320,345p tests/test_factory_ui.py
Exit: 0
Output:
        _git(root, "commit", "-q", "-m", "a fixture")
        (tmp_path / "building_serve.py").write_text(BUILDING_SERVE)
        serve = f'"{sys.executable}" "{tmp_path / "building_serve.py"}" {{port}} {{fixture}}'
        ui = _ui(tmp_path, serve, fixture="fixtures/drafts", pages=["/"], widths=[[390, 844]])
        toml = "[ui]\n" + "".join(f"{k} = {json.dumps(v)}\n" for k, v in ui.items() if v is not None)
        # 364: the smallest pool whose agents' part holds both reviewers at once, pinned, so their
        # meeting never rests on the machine's cores; the pool one core gives (or a 4-core runner's)
        # holds only one.
        jobs = factory.DEFAULTS["gate_jobs"]
        slots = next(
            n
            for n in range(1, 65)
            if len(factory.slot_range("agent", n, jobs)) >= 2 * factory.step_weight("ui-agent", n, jobs)
        )
        _on_main(root, toml + f"\n[machine]\nslots = {slots}\n")
        monkeypatch.setattr(factory, "usable_cores", lambda: 1)
        _touch(root, "web/page.html")
        _build_report(root, 1)
        # Both copy their fixture before either serves, as two reviewers started together may.
        together, copy = threading.Barrier(2, timeout=20), factory._fixture_copy

### Call 9

Command:
    grep -n "\*\*cfg\|cfg\.items()\|json.dumps(cfg\|\*\*config" plugins/factory/scripts/factory.py | head; grep -n "def cmd_config\|def cmd_start" plugins/factory/scripts/factory.py
Exit: 0
Output:
    2131:    return emit({"config_file": str(CONFIG_FILE), **cfg, "warnings": warnings})
    2241:        "light": {**cfg["light"], "reviewers": light_reviewers(cfg, tier)},
    2566:    out.update(head=_git(root, "rev-parse", "--short", "HEAD"), **cfg, max_runs=max_runs(cfg))
    2597:    out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}
    14241:    out.update(**cfg, max_runs=max_runs(cfg), base=_base(main), warnings=warnings)
    14300:    out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}
    2129:def cmd_config(root: Path) -> int:
    2528:def cmd_start(root: Path, ident: str, purpose: str, model: str | None = None) -> int:

### Call 10

Command:
    git grep -n "gate_jobs" -- skills plugins/factory/skills plugins/factory/agents agents guide defaults templates evals plugins/factory/evals 2>/dev/null; git grep -ln "gate_jobs" | sort
Exit: 0
Output:
    .sdlc/deprecations.toml
    .sdlc/DIRECTION.md
    .sdlc/work/inbox.md
    AGENTS.md
    docs/REFERENCE.md
    plugins/factory/MACHINE.md
    plugins/factory/README.md
    plugins/factory/scripts/factory.py
    scripts/factory_records.py
    scripts/sdlc.py
    tests/test_factory_agent.py
    tests/test_factory_gate.py
    tests/test_factory_loop.py
    tests/test_factory_park.py
    tests/test_factory_ui.py
    tests/test_gate_queue.py
    tests/test_hand_gate.py
    tests/test_machine.py
    tests/test_modules.py
    tests/test_setup_lifecycle.py

### Call 11

Command:
    grep -n "wasn't busy ends\|def _gate_step\|drop_agent_park" plugins/factory/scripts/*.py && grep -n "def drop_agent_park" -A 25 plugins/factory/scripts/parking.py && sed -n 1,80p plugins/factory/scripts/parking.py
Exit: 0
Output:
    Every name this code shares with the rest of the script is read as `factory.<name>` when it runs,
    so a test's stand-in on the loaded `factory` module (its `_clock`) reaches it; `factory.py` calls
    `parking.<name>`, its modules `factory.parking.<name>`, and the tests `factory.parking.<name>`.
    `factory` is unbound while this file loads, so nothing evaluated at load may read it.
    """

    from __future__ import annotations

    import re
    import sys
    import time
    from datetime import datetime, timedelta
    from pathlib import Path

    factory = None  # factory.py's own names, bound by factory.py right after it loads this file


    def _park(root: Path) -> tuple[dict, list[str]]:
        """`[park]` as the base branch holds it (222 R1, R4): a change can neither turn busy on for
        itself nor give its own park a longer deadline. `exit` is a code from 2 to 255, unset by

### Call 12

Command:
    sed -n 8290,8315p plugins/factory/scripts/factory.py && grep -n "drop_agent_park\|named entries\|PARKING_ENTRIES\|parking" tests/test_modules.py | head -30 && grep -n "def test_.*park.*agent\|drop_agent_park\|def test_a_gate.*park\|def test_.*not busy\|isn't busy" tests/test_factory_park.py | head -30
Exit: 0
Output:
    359:        id="parking",
    437:        pytest.param(FACTORY_PY, PARKING_PY, PARKING_NAMES, id="parking"),
    619:def test_the_park_and_readiness_live_in_parking() -> None:
    620:    """293 R1, by its own name: every park and readiness name is `parking.py`'s, and `factory.py`
    625:def test_parking_defines_no_constant() -> None:
    656:def test_the_parking_docstring_holds_the_rules() -> None:
    662:    assert not missing, f"parking.py's docstring lacks {missing}"
    665:def test_the_docs_point_to_the_parking_module() -> None:
    666:    """293 R12, 332 R10, 333 R9: the factory README and AGENTS.md name `parking.py`, `child_env()`
    672:        assert "parking.py" in text, f"{path.name} doesn't name parking.py"
    676:        assert not named, f"{path.name} names {named}: leave them to parking.py's docstring"
    837:    assert factory.parking.factory.__dict__ is vars(factory)
    867:        pytest.param(PARKING_PY, "factory", id="parking"),
    2090:    for read in (records.read_park, factory.parking.read_park):
    2098:    """222 R16: core's `read_park()` is a copy of `parking.py`'s, reading every record alike."""
    2101:    assert records.read_park(text) == factory.parking.read_park(text)
    2111:    assert records.read_park(factory.parking.park_text(fields, ["n"])) == {**fields, "notes": ["n"]}
    2116:    """229: core's `capped_park()` cuts a park's deadline and retry as `parking.py`'s does, given
    2127:            theirs = factory.parking.capped_park(given, {"park": {"deadline": minutes}})
    405:def test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1(tmp_path, capfd, monkeypatch) -> None:

### Call 13

Command:
    sed -n 240,265p tests/test_modules.py && sed -n 640,665p tests/test_modules.py && grep -n "^def test_\|^def _" tests/test_factory_park.py | head -80
Exit: 0
Output:
    460:def test_park_wait_returns_by_its_bound(tmp_path, capsys, monkeypatch) -> None:
    481:def test_park_clear_refuses_a_live_park(tmp_path, capsys, monkeypatch) -> None:
    496:def test_park_clear_removes_an_unvouched_record(tmp_path, capsys, monkeypatch) -> None:
    511:def test_start_reports_the_park(tmp_path, capsys, monkeypatch) -> None:
    534:def _readings(monkeypatch, *values) -> list[float]:
    552:def test_no_memory_reading_never_waits(tmp_path, capfd, monkeypatch, reading) -> None:
    562:def test_a_gate_waits_while_memory_is_short(tmp_path, capfd, monkeypatch) -> None:
    585:def test_a_memory_wait_past_its_bound_parks_on_memory(tmp_path, capfd, monkeypatch) -> None:
    616:def test_a_landing_gate_past_its_memory_wait_names_memory(tmp_path, capfd, monkeypatch) -> None:
    648:def _memory(monkeypatch, pressure, procs=OUTSIDE_PROCS) -> None:
    658:def _sessions(monkeypatch) -> list[list[str]]:
    672:def _agent(root, capsys, task="build", role=None) -> tuple[int, dict]:
    676:def test_agent_parks_under_outside_pressure(tmp_path, capsys, monkeypatch) -> None:
    703:def test_a_re_park_keeps_its_since_and_deadline(tmp_path, capsys, monkeypatch) -> None:
    722:def test_agent_starts_as_today_otherwise(tmp_path, capsys, monkeypatch, case) -> None:
    743:def test_agent_removes_its_own_park_as_a_session_starts(tmp_path, capsys, monkeypatch) -> None:
    758:def test_agent_never_removes_a_gate_park(tmp_path, capsys, monkeypatch) -> None:
    774:def test_verdicts_reads_an_agent_park_until_its_retry(tmp_path, capsys, monkeypatch) -> None:
    792:def test_an_agent_park_for_another_round_is_stale(tmp_path, capsys, monkeypatch) -> None:
    817:def _head(root: Path) -> str:

### Call 14

Command:
    sed -n 1,78p tests/test_factory_park.py && sed -n 228,247p tests/test_factory_park.py && sed -n 630,775p tests/test_factory_park.py
Exit: 0
Output:
    def test_agent_never_removes_a_gate_park(tmp_path, capsys, monkeypatch) -> None:
        """468 R9: a gate's park (here a stale one, another round's) is the gate's to remove."""
        root = _change(tmp_path, stage="build")
        folder = root / ".sdlc" / "work" / NAME
        started = _sessions(monkeypatch)
        _at(monkeypatch, T0)
        cfg = factory.load_config(root)[0]
        busy = dict(factory.MEMORY_BUSY)
        factory.parking._gate_busy(root, folder, 5, busy, cfg, False)
        capsys.readouterr()
        _memory(monkeypatch, False)
        code, out = _agent(root, capsys)
        assert code == 0 and len(started) == 1, out
        assert _parked(root).read_text(encoding="utf-8").startswith("PARKED: gate\n")


    def test_verdicts_reads_an_agent_park_until_its_retry(tmp_path, capsys, monkeypatch) -> None:
        """468 R8: in front of round 1's build, the park names `parked` until its retry, then the

### Call 15

Command:
    sed -n 350,400p docs/REFERENCE.md && echo ----- && sed -n 690,712p docs/REFERENCE.md && echo ---- && sed -n 1272,1282p docs/REFERENCE.md
Exit: 0
Output:
    drafts behind its one question; from a change's worktree, or for a key that isn't a plain
    `key = value` line before the first table, its `fix` says what to do instead. Once the line is
    gone and not yet committed, `drift` reports nothing for it and `readiness`'s `uncommitted` names
    `.sdlc/factory.toml`, but only while the file is the committed one less exactly such lines. A
    repo with no `factory.toml`, or one setting none of the keys, sees nothing. The factory's own
    warning (`factory.py config`) names the file, the base branch and the line too.

    **`sdlc.py check` is now `sdlc.py vet`.** The command that checks each change folder against its
    ----
    protects against an agent's Edit and Write tools, which work in the change's worktree, not against
    a shell command that can reach the git common dir. It is the person's step after building, never
    pre-approved, since it runs a command: no skill runs it, and ship's own gate is unchanged. The board
    and `/sdlc:status` read the record (`· gate green` or `· gate red` on the change's line) only while
    it is current, and ship commits it with the change's folder. While `sdlc-factory` is enabled,
    the hand gate takes a gate's weight from the factory's pool of machine slots (`[machine] slots`
    and `gate_jobs`, read from the base branch's `.sdlc/factory.toml`, *The machine's share*), as the
    factory's own gate does. A hand gate that finds too few slots free prints `NNN-slug: waiting for 7
    gate slots (9 of 10 in use), up to 30 minutes`, and its wait is not in its `Seconds:`; when its
    weight doesn't come free in 30 minutes it refuses with `no 7 gate slots came free in 30 minutes
    (a pool of 10): nothing was judged, run it again`, exits 1, and leaves the record as it was. Like the factory's gate, it waits out

### Call 16

Command:
    sed -n 340,400p plugins/factory/README.md && echo ----- && sed -n 1150,1170p plugins/factory/README.md && echo ---- && sed -n 1252,1262p plugins/factory/README.md && echo ---- && sed -n 35,55p plugins/factory/MACHINE.md && echo ---- && sed -n 343,352p AGENTS.md
Exit: 0
Output:
       lets the slots go again and waits. A machine that gives no memory reading never waits here.
       What counts as pressure on each platform: REFERENCE.md, *The machine's share*.
    3. **Its cores fit. This check applies only to a step admitted by measured fit.** Each step that
       held its slots long enough to measure records the cores it actually used in
       `sdlc-factory-machine-history.jsonl` in the git common dir, by step and level. A round's gate
       and a landing's gate are kept apart. Once a step's step and level have enough runs there, and
       the machine gives a CPU reading (`cpu_reading()`: the load average, and on Linux CPU pressure
       too), the step is **admitted by measured fit**:
       - it books only the slots its measured cores need (`measured_cores()`, then `fit_weight()`),
    ----
    (`test_sdlc_loads_nothing_from_plugins`), and knows only whether it is enabled, from Claude Code's
    settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for intent's
    `yes, for the factory` and the hand gate. `factory.py` never imports `sdlc.py`, and `sdlc` only
    reads the files a run leaves in a change's folder, the base branch's `[machine] slots` and
    `gate_jobs` and the machine slots' lock files, for the hand gate (`_machine_at()`,
    `_hand_slot()`), the base branch's `factory.toml` for setup's drift of the keys the factory is
    dropping (`FACTORY_KEYS`, `_factory_drift()`, its copy of `DEPRECATED_KEYS` and `key_line()`
    pinned), and appends the hand gate's line to the factory's records ledger in the git common
    dir (`_vouch()`, its line `factory_records.py`'s copy, pinned), writes the hand gate's ticket in
    the gate queue there while it waits, its cause noted (`_note_cause()`), and the hand gate's hold

### Call 17

Command:
    grep -n "^def _change\|^def _on_main\|^def _gate_config" -A 25 tests/factory_helpers.py | head -100
Exit: 0
Output:
    302-    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    303-    _git(root, "add", ".sdlc/config.toml")
    304-    _git(root, "commit", "-q", "-m", "gate")
    305-    _git(root, "checkout", "-q", NAME)
    306-
    307-
    308-def _gate(root, capsys) -> tuple[int, dict]:
    309-    return _run(capsys, factory.cmd_gate, root, "008")
    310-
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

### Call 18

Command:
    cat > /tmp/475_new_r1.py <<'EOF'
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    start = s.index("# ---------------------------------------------------------------- R2: gate_jobs")
    end = s.index('SDLC = _load("sdlc_machine_keys"')
    new = '''# ---------------------------------------------------------------- R2: gate_jobs, removed (475)


    @pytest.mark.parametrize("base", [None, "gate_jobs = 3\\n", "gate_jobs = 0\\n", 'gate_jobs = "two"\\n'])
    def test_a_set_gate_jobs_changes_no_budget(tmp_path, capsys, monkeypatch, base) -> None:
        """475 R1: no `factory.toml` sets the gates' turn count: the base branch's `gate_jobs`, any
        value, or a checkout's own leaves the machine at `machine_of(slots)`, one turn, and neither
        `load_config()` nor `start` gives a top-level `gate_jobs`."""
        root = _change(tmp_path)
        monkeypatch.setattr(factory, "usable_cores", lambda: 12)
        if base is not None:
            _on_main(root, base)
        (root / ".sdlc" / "factory.toml").write_text("gate_jobs = 8\\n", encoding="utf-8")
        cfg, _ = factory.load_config(root)
        assert cfg["machine"] == {"slots": 12, "gate_jobs": 1, "gate_weight": 9}, base
        assert "gate_jobs" not in cfg, "the factory reads no top-level gate_jobs"
        code, out = _run(capsys, factory.cmd_start, root, "008", "build")
        assert "gate_jobs" not in out and out["machine"]["gate_jobs"] == 1, out


    REMOVED = "gate_jobs is no longer read"


    def _removed(root: Path) -> list[str]:
        warnings = factory.load_config(root)[1]
        assert not [w for w in warnings if w == "unknown key gate_jobs"], warnings
        return [w for w in warnings if "gate_jobs" in w]


    def test_a_removed_gate_jobs_is_named_once(tmp_path, monkeypatch) -> None:
        """475 R3: a `gate_jobs` the base branch still sets gives one warning naming the base
        branch's file and the line as written, `[machine] slots`, and to remove the line; one only
        this checkout sets gives the same one warning, naming this checkout's file; both, one; unset,
        none. Never `unknown key gate_jobs` beside it."""
        root = _change(tmp_path)
        monkeypatch.setattr(factory, "usable_cores", lambda: 12)
        here = root / ".sdlc" / "factory.toml"
        _on_main(root, "# the budget\\ngate_jobs = 3   # two gates swapped\\n\\n[machine]\\nslots = 8\\n")
        (warning,) = _removed(root)
        assert warning.startswith(REMOVED), warning
        assert ".sdlc/factory.toml on main" in warning, warning
        assert "line 2: gate_jobs = 3   # two gates swapped" in warning, warning
        assert "[machine] slots" in warning and "remove the line" in warning, warning
        here.write_text("gate_jobs = 5\\n", encoding="utf-8")
        (both,) = _removed(root)
        assert both == warning, "a key both set is named once, at the base branch's line"
        _on_main(root, "[machine]\\nslots = 8\\n")
        here.write_text("mode = 'auto'\\ngate_jobs = 5\\n", encoding="utf-8")
        (mine,) = _removed(root)
        assert mine.startswith(REMOVED) and "this checkout's .sdlc/factory.toml" in mine, mine
        assert "line 2: gate_jobs = 5" in mine and "on main" not in mine, mine
        assert "[machine] slots" in mine and "remove the line" in mine, mine
        here.unlink()
        assert _removed(root) == []


    '''
    s = s[:start] + new + s[end:]
    # factory keys test
    a = s.index("def test_factory_keys_match_the_factorys()")
    b = s.index("KEY_LINES = [")
    s = s[:a] + '''def test_factory_keys_match_the_factorys() -> None:
        """357 R1, 475 R4: core's `FACTORY_KEYS` holds exactly the factory's `REMOVED_KEYS`, each with
        the same `now`, so a key the factory stops reading is never left out of setup's drift."""
        assert set(SDLC.FACTORY_KEYS) == set(factory.REMOVED_KEYS)
        for key, entry in factory.REMOVED_KEYS.items():
            assert SDLC.FACTORY_KEYS[key]["now"] == entry["now"], key


    ''' + s[b:]
    a = s.index("def test_gate_jobs_has_a_deprecation_entry()")
    b = s.index("# ---------------------------------------------------------------- R3: the weights")
    s = s[:a] + s[b:]
    p.write_text(s)
    EOF
    grep -n "^import json\|json\.\|tomllib\." tests/test_machine.py | head
Exit: 0
Output:
    8:import json
    490:    return json.loads((_common(root) / factory.MACHINE_READING).read_text(encoding="utf-8"))
    600:    rows = [json.loads(ln) for ln in now.pop(WAITS_ROW, b"").decode().splitlines()]
    973:    _gate_config(root, write, f"build = {json.dumps(write)}\n")
    1086:        out = json.loads(capfd.readouterr().out)
    1109:    [row] = [json.loads(line) for line in (folder / factory.READY_WAITS).read_text().splitlines()]
    1147:    return [json.loads(p.read_text(encoding="utf-8"))
    1177:    paths[0].write_text(json.dumps({"change": "009-gone", "kind": "gate", "step": "gate",
    1206:    data = json.loads((_common(root) / factory.MACHINE_READING).read_text(encoding="utf-8"))
    1212:    return json.loads((_common(root) / factory.MACHINE_READING).read_text(encoding="utf-8"))

### Call 19

Command:
    sed -i '' 's/    code, out = _run(capsys, factory.cmd_start, root, "008", "build")\n    assert "gate_jobs" not in out/X/' tests/test_machine.py; grep -n "tomllib" tests/test_machine.py | head -3; uv run --group dev pytest -q tests/test_machine.py -k "changes_no_budget or named_once or factory_keys_match" 2>&1 | tail -15
Exit: 0
Output:
    15:import tomllib
            """357 R1, 475 R4: core's `FACTORY_KEYS` holds exactly the factory's `REMOVED_KEYS`, each with
            the same `now`, so a key the factory stops reading is never left out of setup's drift."""
    >       assert set(SDLC.FACTORY_KEYS) == set(factory.REMOVED_KEYS)
                                                 ^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_under_test' has no attribute 'REMOVED_KEYS'

    tests/test_machine.py:147: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_set_gate_jobs_changes_no_budget[None] - ...
    FAILED tests/test_machine.py::test_a_set_gate_jobs_changes_no_budget[gate_jobs = 3\n]
    FAILED tests/test_machine.py::test_a_set_gate_jobs_changes_no_budget[gate_jobs = 0\n]
    FAILED tests/test_machine.py::test_a_set_gate_jobs_changes_no_budget[gate_jobs = "two"\n]
    FAILED tests/test_machine.py::test_a_removed_gate_jobs_is_named_once - Assert...
    FAILED tests/test_machine.py::test_factory_keys_match_the_factorys - Attribut...
    6 failed, 433 deselected in 3.85s
    [This command modified 1 file you've previously read: tests/test_machine.py. Call Read before editing.]

### Call 20

Command:
    git status --short && uv run --group dev pytest -q tests/test_machine.py -k "changes_no_budget and None" 2>&1 | grep -E "^E " | head -5
Exit: 0
Output:
     M tests/test_machine.py
    ?? .sdlc/work/475-retire-gate-jobs/
    E       AssertionError: the factory reads no top-level gate_jobs
    E       assert 'gate_jobs' not in {'reviewers': ['code', 'security', 'test', 'behaviour'], 'rounds': 3, 'light': {'reviewers': ['code'], 'rounds': 2, 'chosen': False}, 'models': {}, ...}

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)
    rep('''    # The most `factory.py gate` runs at once, inside the pool: one by default. Deprecated in
        # favour of `[machine] slots` (`.sdlc/deprecations.toml`'s `gate-jobs`), still read.
        "gate_jobs": 1,
    ''', '')
    rep('''# A top-level key of `factory.toml` the factory still reads but is dropping (357 R1): what
    # replaces it, the release that stops reading it, and the value that makes its line a no-op. Its
    # warning is built from this (`_machine()`); core keeps a copy, `FACTORY_KEYS`, for setup's
    # drift, pinned by `tests/test_machine.py`, which outlives an entry here until its `until`.
    DEPRECATED_KEYS = {
        "gate_jobs": {"now": "[machine] slots", "until": "1.16.0", "default": 1},
    }  # fmt: skip
    ''', '''# A top-level key of `factory.toml` the factory no longer reads (475): what replaces it. A host
    # still setting one is told, once, by `config` (`_removed_warnings()`), never as an unknown key;
    # core's `FACTORY_KEYS` holds each too, for setup's drift, pinned by `tests/test_machine.py`.
    REMOVED_KEYS = {
        "gate_jobs": {"now": "[machine] slots"},
    }  # fmt: skip
    ''')
    rep('''    cfg["gate_jobs"], jobs_warnings = _gate_jobs(root)
        warnings += jobs_warnings
        cfg["machine"], machine_warnings = _machine(root, cfg["gate_jobs"])
        warnings += machine_warnings
    ''', '''    cfg["machine"], machine_warnings = _machine(root)
        warnings += machine_warnings
    ''')
    rep('''    path = root / CONFIG_FILE
        if text is None:
            if not path.is_file():
                return cfg, warnings
            text = path.read_text(encoding="utf-8")
        try:
            data = tomllib.loads(text)
        except tomllib.TOMLDecodeError as e:
            return cfg, [*warnings, f"{CONFIG_FILE} won't parse: {e}"]
        warnings += [f"unknown key {key}" for key in data if key not in DEFAULTS]
    ''', '''    removed = _removed_warnings(root, None, "")
        warnings += removed
        path = root / CONFIG_FILE
        if text is None:
            if not path.is_file():
                return cfg, warnings
            text = path.read_text(encoding="utf-8")
        try:
            data = tomllib.loads(text)
        except tomllib.TOMLDecodeError as e:
            return cfg, [*warnings, f"{CONFIG_FILE} won't parse: {e}"]
        if not removed:
            warnings += _removed_warnings(root, data, text)
        warnings += [
            f"unknown key {key}" for key in data if key not in DEFAULTS and key not in REMOVED_KEYS
        ]
    ''')
    rep('''    if "gate_jobs" in data and data.get("gate_jobs") != cfg["gate_jobs"]:
            warnings.append(
                f"gate_jobs is read from the base branch's {CONFIG_FILE.as_posix()}: this checkout's "
                f"{data.get('gate_jobs')!r} applies once it lands"
            )
    ''', '')
    rep('''def _gate_jobs(root: Path) -> tuple[int, list[str]]:
        """`gate_jobs` as the base branch holds it: a change can't give its own gate more room."""
        jobs = _base_factory(root).get("gate_jobs", DEFAULTS["gate_jobs"])
        if not isinstance(jobs, int) or isinstance(jobs, bool) or jobs < 1:
            return DEFAULTS["gate_jobs"], [
                f"gate_jobs must be a whole number of 1 or more, so {DEFAULTS['gate_jobs']} runs"
            ]
        return jobs, []


    def _machine(root: Path, gate_jobs: int) -> tuple[dict, list[str]]:
        """The machine's budget as the base branch holds it (355 R1, R2): `machine_of()` its
        `[machine] slots`, else the usable cores, with `gate_jobs`, read by `_gate_jobs()`. A change
        can't give its own steps more of the machine. A bad value or key is a warning that leaves the
        default; a `gate_jobs` the base branch sets is warned of as deprecated."""
    ''', '''def _machine(root: Path) -> tuple[dict, list[str]]:
        """The machine's budget as the base branch holds it (355 R1, 475 R1): `machine_of()` its
        `[machine] slots`, else the usable cores, the gates' turns fixed at one. A change can't give
        its own steps more of the machine. A bad value or key is a warning that leaves the default."""
    ''')
    rep('''    if "gate_jobs" in base:
            warnings.append(_gate_jobs_warning(root, base["gate_jobs"]))
        return machine_of(slots or usable_cores(), gate_jobs), warnings
    ''', '''    return machine_of(slots or usable_cores()), warnings
    ''')
    rep('''def _gate_jobs_warning(root: Path, value: object) -> str:
        """`gate_jobs`'s deprecation (357 R9), naming the base branch's file and the key's line as
        written, so a host that never runs setup knows what to edit."""
        entry, base = DEPRECATED_KEYS["gate_jobs"], _base(root)
        code, text = _git_call(root, ("show", f"{base}:{CONFIG_FILE.as_posix()}"), "text")
        text = text if code == 0 else ""
        n = key_line(text, "gate_jobs")
        where = f"{CONFIG_FILE.as_posix()} on {base}"
        if n:
            where += f", line {n}: {text.split(chr(10))[n - 1].strip()}"
        default = entry["default"]
        if type(value) is type(default) and value == default:
            then = (
                f"remove the line: {default} is the default, so it changes nothing, and "
                f"{entry['now']} sets the machine's budget"
            )
        else:
            then = (
                f"{entry['now']} sets the machine's budget, and a gate's weight in it is the "
                "plugin's; gate_jobs still bounds the gates admitted by fixed weight at once"
            )
        return f"gate_jobs is deprecated ({where}): {then}, until {entry['until']} stops reading it"


    def machine_of(slots: int, gate_jobs: int = 1) -> dict:
        """The machine's budget a step reads: `slots`, `gate_jobs` and a gate's weight in the pool."""
    ''', '''def _removed_warnings(root: Path, data: dict | None, text: str) -> list[str]:
        """One warning for each of `REMOVED_KEYS` a `factory.toml` still sets (475 R3), naming the
        file and the key's line as written, so a host that never runs setup knows what to edit. With
        `data` None, the base branch's file; else this checkout's, parsed as `data` from `text`."""
        if data is None:
            base = _base(root)
            data = _base_factory(root)
            code, text = _git_call(root, ("show", f"{base}:{CONFIG_FILE.as_posix()}"), "text")
            text, file = (text if code == 0 else ""), f"{CONFIG_FILE.as_posix()} on {base}"
        else:
            file = f"this checkout's {CONFIG_FILE.as_posix()}"
        warnings = []
        for key, entry in REMOVED_KEYS.items():
            if key not in data:
                continue
            where, n = file, key_line(text, key)
            if n:
                where += f", line {n}: {text.split(chr(10))[n - 1].strip()}"
            warnings.append(
                f"{key} is no longer read ({where}): {entry['now']} sets the machine's budget, and a "
                "gate on its fixed weight takes the plugin's share of it; remove the line"
            )
        return warnings


    def machine_of(slots: int, gate_jobs: int = 1) -> dict:
        """The machine's budget a step reads: `slots`, `gate_jobs` and a gate's weight in the pool.
        No config sets `gate_jobs` (475): it is one but where a pure test passes its own."""
    ''')
    rep('''# What a gate (or an accept) weighs: three quarters of the pool, shared by `gate_jobs` (355 R2).''',
    '''# What a gate (or an accept) weighs: three quarters of the pool (355 R2), shared by `gate_jobs`,
    # which no config sets: one (475).''')
    rep('''    pool's `GATE_SHARE` divided by `gate_jobs`, an agent 1,''', '''    pool's `GATE_SHARE` divided by `gate_jobs` (one: no config sets it, 475), an agent 1,''')
    rep('''# stay, under the names `gate_jobs` slots had, so a process of the older version shares the pool.''',
    '''# stay, under the names `gate_jobs` slots had, so a process of an older version shares the pool;
    # the gates' turns, which `gate_jobs` once counted, are fixed at one (475).''')
    rep('''    """The gates' turns (355 R2): the first `gate_jobs` slots, one of which every gate on its fixed
        weight holds, so one such gate more than `gate_jobs` never starts. A gate admitted by fit takes
        no turn (370): its cores already bound it. Pure; `factory_records.py` keeps a copy, pinned."""''',
    '''    """The gates' turns (355 R2): the first `gate_jobs` slots, one of which every gate on its fixed
        weight holds, so one such gate more than `gate_jobs` never starts; no config sets it, so the
        factory's is one turn, slot 0 (475). A gate admitted by fit takes no turn (370): its cores
        already bound it. Pure; `factory_records.py` keeps a copy, pinned."""''')
    p.write_text(s)
    EOF
    grep -n "gate_jobs" plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    6461:def gate_turns(slots: int, gate_jobs: int) -> range:
    6462:    """The gates' turns (355 R2): the first `gate_jobs` slots, one of which every gate on its fixed
    6463:    weight holds, so one such gate more than `gate_jobs` never starts; no config sets it, so the
    6466:    return range(0, min(slots, max(1, gate_jobs)))
    6469:def slot_range(kind: str, slots: int, gate_jobs: int) -> range:
    6475:        return range(step_weight("gate", slots, gate_jobs) - 1, slots)
    6480:    kind: str, weight: int, left: set[int], slots: int, gate_jobs: int, *, turn: bool = True
    6488:        return [k for k in reversed(slot_range(kind, slots, gate_jobs)) if k in left][:weight]
    6489:    turns = gate_turns(slots, gate_jobs)
    6501:    queue: list[dict], mine: str, free: set[int], slots: int, gate_jobs: int, strict: bool = False
    6517:        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs, turn=turn)
    6524:            left -= set(slot_pick("gate", 1, left, slots, gate_jobs))
    7113:def _use_text(kind: str, free: list[int], slots: int, gate_jobs: int) -> str:
    7118:    room = slot_range(kind, slots, gate_jobs)
    7133:    fds: list[int], queue: list[dict], mine: str, slots: int, gate_jobs: int, strict: bool
    7139:    plan = take_plan(queue, mine, set(free), slots, gate_jobs, strict)
    7194:    slots, jobs = machine["slots"], machine["gate_jobs"]
    10916:    weight = step_weight(kind, machine["slots"], machine["gate_jobs"])
    11008:    weight = step_weight("agent", machine["slots"], machine["gate_jobs"])
    12956:    weight = step_weight("accept", machine["slots"], machine["gate_jobs"])

### Call 22

Command:
    grep -n "def test_the_weight_copies_are_the_factorys" -A 25 tests/*.py | head -40
Exit: 0
Output:
    tests/test_machine.py-338-    assert RECORDS.gate_turns(slots, jobs) == factory.gate_turns(slots, jobs)
    tests/test_machine.py-339-    for kind in factory.TICKET_KINDS:
    tests/test_machine.py-340-        assert RECORDS.slot_range(kind, slots, jobs) == factory.slot_range(kind, slots, jobs)
    tests/test_machine.py-341-        for left in (set(range(slots)), set(range(1, slots)), set(range(0, slots, 2))):
    tests/test_machine.py-342-            for weight in (1, slots):
    tests/test_machine.py-343-                for turn in (True, False):
    tests/test_machine.py-344-                    got = RECORDS.slot_pick(kind, weight, left, slots, jobs, turn=turn)
    tests/test_machine.py-345-                    want = factory.slot_pick(kind, weight, left, slots, jobs, turn=turn)
    tests/test_machine.py-346-                    assert got == want, (kind, left, turn)
    tests/test_machine.py-347-
    tests/test_machine.py-348-
    tests/test_machine.py-349-# ---------------------------------------------------------------- 370: a fit gate takes no turn
    tests/test_machine.py-350-
    tests/test_machine.py-351-
    tests/test_machine.py-352-def _tt(token: <redacted>, kind: str, weight: int, turn: bool) -> dict:
    tests/test_machine.py-353-    return {**_t(token, kind, weight), "turn": turn}
    tests/test_machine.py-354-
    tests/test_machine.py-355-
    tests/test_machine.py-356-@pytest.mark.portable
    tests/test_machine.py-357-@pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])

### Call 23

Command:
    sed -n 1284,1296p plugins/factory/scripts/factory.py
Exit: 0
Output:
    STEP_KINDS = ("gate", "accept", "agent", "ui-agent")


    def step_weight(kind: str, slots: int, gate_jobs: int) -> int:
        """The slots a step of `kind` takes from a pool of `slots` (355 R3): a gate and an accept the
        pool's `GATE_SHARE` divided by `gate_jobs` (one, since no config sets it, 475), an agent 1,
        taken by each command its session runs
        (`command-run`, 363) or, under the fallback, by the whole session, a UI reviewer's (whose hold
        covers its screenshots) 2; each between 1 and `slots`. The plugin's alone: no host key sets
        one. The fixed weight: a step admitted by measured fit takes `fit_weight()`, never more than
        this, and falls back to this with no history or CPU reading (366). Pure; `factory_records.py`
        keeps a copy, pinned."""
        if kind in ("gate", "accept"):

### Call 24

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "changes_no_budget or named_once or factory_keys_match" 2>&1 | tail -15
Exit: 0
Output:
                retcode = process.poll()
                if check and retcode:
    >               raise CalledProcessError(retcode, process.args,
                                             output=stdout, stderr=stderr)
    E               subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/pytest-of-<user>/pytest-2738/test_a_removed_gate_jobs_is_na0/repo', 'checkout', '-q', 'main']' returned non-z

    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/subprocess.py:571: CalledProcessError
    - output of `git -C <tmp>/pytest-of-<user>/pytest-2738/test_a_removed_gate_jobs_is_na0/repo checkout -q main` -
    error: The following untracked working tree files would be overwritten by checkout:
    	.sdlc/factory.toml
    Please move or remove them before you switch branches.
    Aborting
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_removed_gate_jobs_is_named_once - subpro...
    1 failed, 5 passed, 433 deselected in 1.22s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "changes_no_budget or named_once or factory_keys_match" 2>&1 | tail -8
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 433 deselected in 1.04s

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); s = p.read_text()
        for old, new in pairs:
            assert s.count(old) == 1, (path, old[:60], s.count(old))
            s = s.replace(old, new)
        p.write_text(s)

    s = Path("tests/test_factory_agent.py").read_text()
    a = s.index('@pytest.mark.parametrize("bad", ["0", "true", \'"two"\', "1.5"])\ndef test_gate_jobs_is_read_from_the_base_branch_and_checked')
    b = s.index("# ---------------------------------------------------------------- an agent's run and its figures")
    Path("tests/test_factory_agent.py").write_text(s[:a] + s[b:])

    edit("tests/test_factory_loop.py", [('        "gate_jobs": 1,\n        "machine"', '        "machine"')])
    edit("tests/test_factory_ui.py", [('    jobs = factory.DEFAULTS["gate_jobs"]\n', '    jobs = factory.machine_of(1)["gate_jobs"]\n')])
    edit("tests/test_factory_gate.py", [
    ('''@pytest.mark.parametrize("jobs", [1, 2])
    def test_two_gates_with_a_limit_of_one_run_one_after_the_other(tmp_path, jobs) -> None:
        """101 R8, R9: two changes' gates started at once in two worktrees. With `gate_jobs = 1` the
        second waits for the first's slot, says so, and its wait isn't in its time; with 2 they run
        side by side, so the limit is what orders them."""''',
    '''def test_two_gates_with_a_limit_of_one_run_one_after_the_other(tmp_path) -> None:
        """101 R8, R9: two changes' gates started at once in two worktrees, in a pool of one slot: the
        second waits for the first's slot, says so, and its wait isn't in its time."""'''),
    ('''    _on_main(root, f"gate_jobs = {jobs}\\n[machine]\\nslots = {jobs}\\n")
        _build_report(root, 1)
        other = _second_change(root, tmp_path)''', '''    _on_main(root, "[machine]\\nslots = 1\\n")
        _build_report(root, 1)
        other = _second_change(root, tmp_path)'''),
    ('''    if jobs == 1:
            assert not overlap, times
            assert len(waiting) == 1 and "(1 of 1 in use)" in waiting[0], done
            waited = max(outs, key=lambda o: o["waited"])
            assert waited["waited"] >= 0.5 and waited["seconds"] < 1.8, outs
            assert min(o["waited"] for o in outs) == 0.0
        else:
            assert overlap, times
            assert not waiting and [o["waited"] for o in outs] == [0.0, 0.0], done
    ''', '''    assert not overlap, times
        assert len(waiting) == 1 and "(1 of 1 in use)" in waiting[0], done
        waited = max(outs, key=lambda o: o["waited"])
        assert waited["waited"] >= 0.5 and waited["seconds"] < 1.8, outs
        assert min(o["waited"] for o in outs) == 0.0
    '''),
    ('''    """155 R3: two `check` runs at once in two worktrees, with `gate_jobs = 1`: the second waits
        for the first's slot and says so."""''', '''    """155 R3: two `check` runs at once in two worktrees, in a pool of one slot: the second waits
        for the first's slot and says so."""'''),
    ('''    _on_main(root, "gate_jobs = 1\\n[machine]\\nslots = 1\\n")''', '''    _on_main(root, "[machine]\\nslots = 1\\n")'''),
    ])
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/scripts/factory.py | 121 +++++++++++++++++--------------------
     tests/test_factory_agent.py        |  20 ------
     tests/test_factory_gate.py         |  28 ++++-----
     tests/test_factory_loop.py         |   1 -
     tests/test_factory_ui.py           |   2 +-
     tests/test_machine.py              | 101 +++++++++++++++----------------
     6 files changed, 115 insertions(+), 158 deletions(-)

### Call 27

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"; uv run --group dev pytest -q -n 4 tests/test_machine.py tests/test_factory_agent.py tests/test_factory_loop.py tests/test_factory_ui.py tests/test_factory_gate.py tests/test_setup_lifecycle.py 2>&1 | tail -8
Exit: 0
Output:
    SDLC_CPUS=1
    ........................................................................ [ 63%]
    ........................................................................ [ 70%]
    ........................................................................ [ 77%]
    ........................................................................ [ 85%]
    ........................................................................ [ 92%]
    ........................................................................ [ 99%]
    ........                                                                 [100%]
    1016 passed in 56.52s

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_hand_gate.py"); s = p.read_text()
    pairs = [
    ('''    """R3, 355 R14: `[machine] slots` and `gate_jobs` from the base branch, never the checkout, a
        value the factory refuses giving its default, and the same gate weight."""''',
    '''    """R3, 355 R14, 475 R2: `[machine] slots` from the base branch, never the checkout, a value the
        factory refuses giving its default, and the same gate weight; `gate_jobs` is read by neither,
        whatever the text, so the gates' turns are always one."""'''),
    ('''    assert seen == [(12, 1, 9), (12, 3, 3), *[(12, 1, 9)] * 7, (4, 1, 3), (20, 2, 7),
                        *[(12, 1, 9)] * 5]  # fmt: skip''',
    '''    assert seen == [*[(12, 1, 9)] * 9, (4, 1, 3), (20, 1, 15), *[(12, 1, 9)] * 5]  # fmt: skip'''),
    ('''@pytest.mark.parametrize("jobs", [1, 2])
    def test_a_hand_gate_waits_for_a_factory_gates_slot(repo, capsys, monkeypatch, tmp_path, jobs):
        """R1, R3, R6: with one slot, held by a factory gate, the hand gate says it waits, runs only
        once the slot frees, and times the check alone; with two, it runs at once on the other."""
        _factory_on(monkeypatch)
        _on_main(repo, f"gate_jobs = {jobs}\\n[machine]\\nslots = {jobs}\\n")''',
    '''def test_a_hand_gate_waits_for_a_factory_gates_slot(repo, capsys, monkeypatch, tmp_path):
        """R1, R3, R6: with one slot, held by a factory gate, the hand gate says it waits, runs only
        once the slot frees, and times the check alone."""
        _factory_on(monkeypatch)
        _on_main(repo, "[machine]\\nslots = 1\\n")'''),
    ('''    if jobs == 1:
            assert start >= end, "the two gates overlapped"
            assert got.err.count(waiting) == 1, got.err
            assert out["waited"] >= 0.5 and out["seconds"] < out["waited"] and out["slot"] == 0, out
        else:
            assert start < end, "a free slot was left idle"
            assert "waiting" not in got.err and out["waited"] == 0.0 and out["slot"] == 1, out
    ''', '''    assert start >= end, "the two gates overlapped"
        assert got.err.count(waiting) == 1, got.err
        assert out["waited"] >= 0.5 and out["seconds"] < out["waited"] and out["slot"] == 0, out
    '''),
    ('''    """R8: the lock files' name, the poll, where `gate_jobs` lives and its default."""''',
    '''    """R8: the lock files' name, the poll and where the factory's config lives."""'''),
    ('''    assert factory.DEFAULTS["gate_jobs"] == sdlc.GATE_JOBS_DEFAULT
    ''', ''),
    ('''    _on_main(repo, "gate_jobs = 2\\n")
        child = _hold(''', '''    _on_main(repo, "[machine]\\nslots = 2\\n")
        child = _hold('''),
    ('''# A hand gate takes one of the factory's `gate_jobs` slots when `sdlc-factory` is enabled.''',
    '''# A hand gate takes a gate's weight of the factory's machine slots when `sdlc-factory` is enabled.'''),
    ]
    for old, new in pairs:
        assert s.count(old) == 1, (old[:70], s.count(old))
        s = s.replace(old, new)
    assert s.count('    _on_main(repo, "gate_jobs = 1\\n")\n') == 2
    s = s.replace('    _on_main(repo, "gate_jobs = 1\\n")\n', '    _on_main(repo, "[machine]\\nslots = 1\\n")\n')
    p.write_text(s)
    EOF
    grep -n "gate_jobs\|HAND_TWO" tests/test_hand_gate.py
Exit: 0
Output:
    612:HAND_ONE = {"slots": 1, "gate_jobs": 1, "gate_weight": 1}
    613:HAND_TWO = {"slots": 2, "gate_jobs": 2, "gate_weight": 1}
    635:one = {"slots": 1, "gate_jobs": 1, "gate_weight": 1}
    819:    factory refuses giving its default, and the same gate weight; `gate_jobs` is read by neither,
    824:    for text in [None, "gate_jobs = 3\n", "gate_jobs = 0\n", "gate_jobs = -1\n",
    825:                 'gate_jobs = "2"\n', "gate_jobs = true\n", "gate_jobs = 2.5\n",
    826:                 'mode = "auto"\n', "gate_jobs = [\n", "[machine]\nslots = 4\n",
    827:                 "gate_jobs = 2\n[machine]\nslots = 20\n", "[machine]\nslots = 0\n",
    832:        _write(repo / ".sdlc" / "factory.toml", "gate_jobs = 8\n[machine]\nslots = 99\n")
    835:        seen.append((ours["slots"], ours["gate_jobs"], ours["gate_weight"]))
    1297:    one = {"slots": 1, "gate_jobs": 1, "gate_weight": 1}
    1456:        with sdlc._hand_slot(repo, HAND_TWO, NAME, 60) as (slot, waited):
    1471:    machine = {"slots": 10, "gate_jobs": 1, "gate_weight": 7}
    1518:HAND_FOUR = {"slots": 4, "gate_jobs": 1, "gate_weight": 3}

### Call 29

Command:
    sed -n 1440,1466p tests/test_hand_gate.py
Exit: 0
Output:
        def drop() -> None:
            _until(lambda: _tickets_in(repo) == 2)
            factory._drop_ticket(where, token, fd)

        thread = threading.Thread(target=drop)
        try:
            assert sdlc._try_lock(taken)
            thread.start()
            with sdlc._hand_slot(repo, HAND_TWO, NAME, 60) as (slot, waited):
                assert (slot, waited) == (1, 0.0)
        finally:
            thread.join(timeout=30)
            os.close(taken)
        assert capsys.readouterr().err == ""
        assert _ticket_count(repo) == 0


    def test_a_hand_gate_with_no_turn_free_never_reads_memory(repo, capsys, monkeypatch) -> None:
        """355 R10: `_hand_slot()` as `machine_slots()`: with the only gate turn held and the rest of

### Call 30

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_the_hand_gate_reads_the_machine_as_the_factory_does 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Output:
    E           AssertionError: gate_jobs = 3
    E
    E           assert {'slots': 12,...te_weight': 3} == {'slots': 12,...te_weight': 9}
    E
    E             Omitting 1 identical items, use -vv to show
    E             Differing items:

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); s = p.read_text()
    pairs = [
    ('''# (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `DEFAULTS["gate_jobs"]`, `_try_lock()`,
    # `_gate_jobs()` and `_machine()`, `machine_slots()`, and for the machine's share `SDLC_CPUS`,''',
    '''# (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `_try_lock()`, `_machine()`,
    # `machine_slots()`, and for the machine's share `SDLC_CPUS`,'''),
    ('''FACTORY_CONFIG = Path(HOST_DIR) / "factory.toml"
    GATE_JOBS_DEFAULT = 1
    ''', '''FACTORY_CONFIG = Path(HOST_DIR) / "factory.toml"
    '''),
    ('''    `factory.py`'s `_machine()` reads it (355 R14): `slots`, `[machine] slots` else the usable
        cores; `gate_jobs`; and `gate_weight`. A change can't give its own gate more room. Anything the
        factory would refuse, a missing file or one that won't parse is the default; `factory.py
        config` is what warns of a bad value."""''',
    '''    `factory.py`'s `_machine()` reads it (355 R14): `slots`, `[machine] slots` else the usable
        cores; `gate_jobs`, the gates' turns, which no config sets (475), so 1; and `gate_weight`. A
        change can't give its own gate more room. Anything the factory would refuse, a missing file or
        one that won't parse is the default; `factory.py config` is what warns of a bad value."""'''),
    ('''    jobs = data.get("gate_jobs", GATE_JOBS_DEFAULT)
        if not isinstance(jobs, int) or isinstance(jobs, bool) or jobs < 1:
            jobs = GATE_JOBS_DEFAULT
        table''', '''    table'''),
    ('''    weight = factory_records.step_weight("gate", slots, jobs)
        return {"slots": slots, "gate_jobs": jobs, "gate_weight": weight}''',
    '''    weight = factory_records.step_weight("gate", slots, 1)
        return {"slots": slots, "gate_jobs": 1, "gate_weight": weight}'''),
    ('''# (357): what replaces it, the release that stops reading it, and the value that makes its line a
    # no-op. Core's copy of the factory's `DEPRECATED_KEYS`, which it may outlive: an entry stays here
    # past its `until`,''', '''# (357): what replaces it, the release that stops reading it, and the value that makes its line a
    # no-op. One entry per key the factory is dropping or has dropped (its `DEPRECATED_KEYS` while it
    # still reads one, its `REMOVED_KEYS` after), which it may outlive: an entry stays here past its
    # `until`,'''),
    ]
    for old, new in pairs:
        assert s.count(old) == 1, (old[:70], s.count(old))
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 3978,3992p scripts/sdlc.py; grep -n "FACTORY_KEYS: dict" -B 9 scripts/sdlc.py
Exit: 0
Output:
    # (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `_try_lock()`, `_machine()`,
    # `machine_slots()`, and for the machine's share `SDLC_CPUS`,
    # `usable_cores()` and `machine_share()`), pinned to it by `tests/test_hand_gate.py`, the lock
    # functions by behaviour; the weights and which slots a step takes are `factory_records`' copies
    # (`step_weight()`, `slot_range()`, `take_plan()`). The wait's limit is the hand gate's own: the
    # factory waits for as long as it takes. The hand gate waits its turn in the factory's gate queue
    # (309) as a `normal` ticket, through `factory_records`' copies of its names, parser and order
    # (`tests/test_gate_queue.py`), and `gate_queue()` shows that queue to `status` and the board.
    SLOT_NAME = "sdlc-factory-gate-{}.lock"
    SLOT_POLL = 0.25
    12550-# the key as one it doesn't read.
    12551-RETIRED_KEYS: dict[str, dict[str, str | None]] = {}
    12552-# A top-level key of the base branch's `.sdlc/factory.toml` the factory is dropping or has dropped
    12553-# (357): what replaces it, the release that stops reading it, and the value that makes its line a
    12554-# no-op. One entry per key the factory is dropping or has dropped (its `DEPRECATED_KEYS` while it
    12555-# still reads one, its `REMOVED_KEYS` after), which it may outlive: an entry stays here past its
    12556-# `until`, so drift reports the key as `breaking` once the factory no longer reads it
    12557-# (`_factory_drift()`), and is dropped by hand in a later release. Pinned by
    12558-# `tests/test_machine.py`.
    12559:FACTORY_KEYS: dict[str, dict] = {

### Call 32

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 79%]
    ...................                                                      [100%]
    91 passed in 30.35s

### Call 33

Command:
    grep -n "def shims_due" -A 30 scripts/sdlc.py | head -45; grep -n "shims_due(" scripts/*.py
Exit: 0
Output:
    8562-    part = max(counted, key=BUMPS.index)
    8563-    major, minor, patch = _semver(version)
    8564-    if part == "major" and major == 0:
    8565-        part = "minor"
    8566-    if part == "major":
    8567-        return part, f"{major + 1}.0.0"
    8568-    if part == "minor":
    8569-        return part, f"{major}.{minor + 1}.0"
    8570-    return part, f"{major}.{minor}.{patch + 1}"
    8571-
    8572-
    8573-def _change_record(name: str, text: str | None, sha: str, closed: bool, read: bool = True) -> dict:
    8574-    """One landed change from its intent.md's text: id, slug, title, tier, impact and created, the
    8575-    sha of the change's own commit, and under `problems` what's wrong with it. With `read` off,
    8576-    only what its name says."""
    8577-    m = DIR_RE.match(name)
    8578-    rec: dict = {"id": m.group(1), "slug": m.group(2), "name": name, "title": "", "tier": None}
    scripts/sdlc.py:8548:def shims_due(shims: list[dict], current: str | None, nxt: str | None) -> tuple[list, list]:
    scripts/sdlc.py:8789:    overdue, due = shims_due(shims, out["version"], out["next"])
    scripts/sdlc.py:9070:        overdue, due = shims_due(shims, entry["version"], new)

### Call 34

Command:
    sed -n 9040,9080p scripts/sdlc.py; grep -n "def load_shims\|def _shims" -A 12 scripts/sdlc.py | head -30
Exit: 0
Output:
                )
            else:
                new = version
        elif entry["nothing"]:
            refusals.append(
                f"nothing to release: no change since {entry['since']} has an impact other than none"
            )
        # Against the version this release cuts, so a --version past a shim's remove_in is caught too.
        if new:
            overdue, due = shims_due(shims, entry["version"], new)
            for s in overdue + due:
                test = f"; its test: {s['test']}" if s["test"] else ""
                refusals.append(
                    f"shim {s['name']} is due by {new}: remove it first ({s['where']}{test})"
                )
        if not new or refusals:
            return None, refusals
        tag, _ = _release_tag(unit, new)  # a bad template is already one of `problems`
        if tag and _git(home, "rev-parse", "-q", "--verify", f"refs/tags/{tag}") is not None:
            refusals.append(f"tag {tag} already exists")

### Call 35

Command:
    grep -n "shims = \|shims, \|def read_shims\|deprecations" scripts/sdlc.py | head -20
Exit: 0
Output:
    327:        "deprecations": ".sdlc/deprecations.toml",
    8490:# What one `[[shim]]` in `release.deprecations` holds: the first three always, `test` when a
    8498:def deprecations(home: Path, cfg: dict) -> dict:
    8502:    rel = cfg["release"]["deprecations"]
    8782:    """Fill a unit's `bump`, `next`, `nothing`, `due` and `deprecations` from its changes and its
    8789:    overdue, due = shims_due(shims, out["version"], out["next"])
    8791:    out["deprecations"] = {"overdue": overdue, "due": due, "unversioned": unversioned}
    8822:    reg = deprecations(home, cfg)
    8877:        shims = [s for s in reg["shims"] if s.get("unit") == entry["name"]]
    8880:    out["deprecations"] = {
    8881:        kind: [s for e in entries for s in e["deprecations"][kind]] for kind in SHIM_STATES
    9070:        overdue, due = shims_due(shims, entry["version"], new)
    9101:    shims = deprecations(home, cfg)["shims"]
    9156:            home, implicit, u, version, deprecations(home, cfg)["shims"], github
    12549:# `.sdlc/deprecations.toml` and removed in the release its entry names; after that, drift reports
    13965:    shims = rel.get("deprecations", {}) if rel else {}

### Call 36

Command:
    sed -n 8498,8512p scripts/sdlc.py; uv run --quiet --script scripts/sdlc.py release --check 2>&1 | tail -20
Exit: 0
Output:
          "origin": "host",
          "proposed": [],
          "findings": null,
          "landed": {
            "by": "person"
          },
          "close_sha": "ed293950",
          "close_date": "2026-12-19",
          "close_at": "2026-12-19T23:41:46+08:00"
        }
      ],
      "notes": "",
      "refusals": [
        "run it from the main checkout (<path-to-clone>), not a change's worktree",
        "shim gate-jobs is due by 2.0.0: remove it first (plugins/factory/scripts/factory.py _gate_jobs, _machine; scripts/sdlc.py _machine_at; its test: tests/test_machine.py::test_gate_jobs_is_deprecated_but_still_read)"
      ],
      "done": [],
      "skipped": [],
      "undo": null
    }

### Call 37

Command:
    grep -rn "deprecations.toml" tests/*.py | grep -v "tmp\|repo /\|root /" | head; grep -rn "DEPRECATED_KEYS" scripts plugins/factory/scripts tests | head
Exit: 0
Output:
    tests/test_config_resolution.py:307:        "deprecations": ".sdlc/deprecations.toml",
    tests/test_deprecations.py:122:    assert reg == {"path": ".sdlc/deprecations.toml", "exists": False, "shims": [], "problems": []}
    tests/test_deprecations.py:133:    assert sdlc.CONFIG_KEYS["release"]["deprecations"] == ".sdlc/deprecations.toml"
    scripts/sdlc.py:12554:# no-op. One entry per key the factory is dropping or has dropped (its `DEPRECATED_KEYS` while it

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); s = p.read_text()
    old = '''# no-op. One entry per key the factory is dropping or has dropped (its `DEPRECATED_KEYS` while it
    # still reads one, its `REMOVED_KEYS` after), which it may outlive: an entry stays here past its
    # `until`,'''
    new = '''# no-op. One entry per key the factory is dropping (a deprecation table of its own while it still
    # reads the key) or has dropped (its `REMOVED_KEYS`), which it may outlive: an entry stays here past
    # its `until`,'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    grep -n "FACTORY_KEYS: dict" -B 8 scripts/sdlc.py | awk '{ if (length($0) > 106) print "LONG: " $0 }'
Exit: 0
Output:
    (Bash completed with no output)

### Call 39

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -20
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] id

    positional arguments:
      id          the 3-digit id, e.g. 025

    options:
      -h, --help  show this help message and exit
      --shipping  a step of /sdlc:ship: mark the change as being shipped, for the
                  board

### Call 40

Command:
    uv run --quiet --script scripts/sdlc.py accept 475
Exit: 1
Output:
          "command": "! grep -q 'gate-jobs' .sdlc/deprecations.toml &&\n! grep -rnE '_gate_jobs\\(|_gate_jobs_warning|DEFAULTS\\[\"gate_jobs\"\\]|DEPRECATED_KEYS|GATE_JOBS_DEFAULT|get\\(.gate_jobs.' scripts plugins/factory/scripts &&\n! grep -r
          "exit": 1,
          "passed": false,
          "seconds": 2.9,
          "left": [],
          "output": ""
        },
        {
          "name": "No doc reads gate_jobs as live",
          "command": "for f in docs/REFERENCE.md plugins/factory/README.md plugins/factory/MACHINE.md AGENTS.md; do\n  ! tr -s '[:space:]' ' ' < \"$f\" | grep -qE 'gate_jobs[^.;]{0,80}(deprecated|still read|still bounds)|divided by .gate_jobs|f
          "exit": 1,
          "passed": false,
          "seconds": 0.0,
          "left": [],
          "output": "docs/REFERENCE.md reads gate_jobs as live"
        }
      ],
      "passed": false,
      "problems": []
    }

### Call 41

Command:
    grep -rnE '_gate_jobs\(|_gate_jobs_warning|DEFAULTS\["gate_jobs"\]|DEPRECATED_KEYS|GATE_JOBS_DEFAULT|get\(.gate_jobs.' scripts plugins/factory/scripts; echo "--- $?"; grep -rnE '\[.gate_jobs.\]' scripts plugins/factory/scripts | grep -v 'machine\["gate_jobs"\]'; echo "--- $?"
Exit: 0
Output:
    --- 1
    --- 1

### Call 42

Command:
    uv run --quiet --script scripts/sdlc.py release --check 2>&1 | grep -A4 '"refusals"'; sh -c "! grep -q 'gate-jobs' .sdlc/deprecations.toml"; echo "deprec: $?"; grep -n "gate-jobs" .sdlc/deprecations.toml
Exit: 0
Output:
      "refusals": [
        "run it from the main checkout (<path-to-clone>), not a change's worktree",
        "shim gate-jobs is due by 2.0.0: remove it first (plugins/factory/scripts/factory.py _gate_jobs, _machine; scripts/sdlc.py _machine_at; its test: tests/test_machine.py::test_gate_jobs_is_deprecated_but_still_read)"
      ],
      "done": [],
    deprec: 0

### Call 43

Command:
    grep -n "^def load_config\|^def cmd_release\b\|^def cmd_release(" scripts/sdlc.py; sed -n 9095,9105p scripts/sdlc.py
Exit: 0
Output:
    603:def load_config(root: Path) -> tuple[dict, list[str], bool]:
    9126:def cmd_release(
        """The units a release with units makes, its refusals, each prefixed with its unit's name,
        and the units it leaves out and why (`held`): the one `--unit` names, else every unit with
        something to release. A unit held by its own problem is said, never a refusal of the others
        (R5); only when no unit is left is the release refused."""
        entries = {e["name"]: e for e in u["units"]}
        units = {x["name"]: x for x in named_units(cfg)}
        shims = deprecations(home, cfg)["shims"]
        refusals = list(u["problems"])
        if unit is not None and unit not in entries:
            return [], [f"no release unit {unit}: the units are {', '.join(entries)}"], []
        if unit is None and version is not None:

### Call 44

Command:
    uv run --quiet --group dev python -B -c 'import importlib.util as u, pathlib, sys; s = u.spec_from_file_location("sdlc_check", "scripts/sdlc.py"); m = u.module_from_spec(s); s.loader.exec_module(m); here = pathlib.Path("."); reg = m.deprecations(here, m.load_config(here)[0]); overdue, due = m.shims_due(reg["shims"], "1.15.0", "99.0.0"); print(reg["exists"], reg["problems"], [x["name"] for x in overdue + due]); sys.exit(not reg["exists"] or any(x["name"] == "gate-jobs" for x in overdue + due))'; echo "exit $?"; git status --short
Exit: 0
Output:
    True [] []
    exit 0
     M .sdlc/deprecations.toml
     M plugins/factory/scripts/factory.py
     M scripts/sdlc.py
     M tests/test_factory_agent.py
     M tests/test_factory_gate.py
     M tests/test_factory_loop.py
     M tests/test_factory_ui.py
     M tests/test_hand_gate.py
     M tests/test_machine.py
    ?? .sdlc/work/475-retire-gate-jobs/

### Call 45

Command:
    rm -rf /tmp/475-old && mkdir -p /tmp/475-old/.sdlc && git show main:.sdlc/deprecations.toml > /tmp/475-old/.sdlc/deprecations.toml && uv run --quiet --group dev python -B -c 'import importlib.util as u, pathlib, sys; s = u.spec_from_file_location("sdlc_check", "scripts/sdlc.py"); m = u.module_from_spec(s); s.loader.exec_module(m); here = pathlib.Path("."); reg = m.deprecations(pathlib.Path("/tmp/475-old"), m.load_config(here)[0]); overdue, due = m.shims_due(reg["shims"], "1.15.0", "99.0.0"); print([x["name"] for x in overdue + due]); sys.exit(not reg["exists"] or any(x["name"] == "gate-jobs" for x in overdue + due))'; echo "exit $?"
Exit: 0
Output:
    ['gate-jobs']
    exit 1

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); s = p.read_text()
        for old, new in pairs:
            assert s.count(old) == 1, (path, old[:70], s.count(old))
            s = s.replace(old, new)
        p.write_text(s)

    edit("docs/REFERENCE.md", [
    ('''model, the waits and the board's strip for a newcomer). Unset, the pool is the usable cores. A gate and an acceptance run weigh three
    quarters of the pool (divided by `gate_jobs` when the base branch still sets it, a key now
    deprecated), an agent one slot, a UI reviewer two.''',
    '''model, the waits and the board's strip for a newcomer). Unset, the pool is the usable cores. A gate and an acceptance run weigh three
    quarters of the pool, an agent one slot, a UI reviewer two. The top-level `gate_jobs` key is no
    longer read: `[machine] slots` replaces it, and `factory.py config` and setup name a line that
    still sets it.'''),
    ('''by fit takes no turn, so two gates whose cores fit together run at once; a gate on its fixed
    weight still holds one of the first `gate_jobs` slots, its turn.''',
    '''by fit takes no turn, so two gates whose cores fit together run at once; a gate on its fixed
    weight holds slot 0, the one gate turn, so one such gate runs at a time.'''),
    ('''the factory it is every core. This changed with the machine budget: under `gate_jobs = 1` a gate
    and every agent session were told every core.''',
    '''the factory it is every core. This changed with the machine budget: before it, a gate and every
    agent session were told every core.'''),
    ('''**A factory key on its way out.** `drift` also reads the base branch's committed
    `.sdlc/factory.toml`, never a change's own, for the top-level keys the factory is dropping
    (`FACTORY_KEYS` in `sdlc.py`, the factory's `DEPRECATED_KEYS`; `gate_jobs` today). Each it sets''',
    '''**A factory key on its way out.** `drift` also reads the base branch's committed
    `.sdlc/factory.toml`, never a change's own, for the top-level keys the factory is dropping or has
    dropped (`FACTORY_KEYS` in `sdlc.py`; today `gate_jobs`, which the factory no longer reads, its
    `REMOVED_KEYS`: `[machine] slots` replaces it). Each it sets'''),
    ('''repo with no `factory.toml`, or one setting none of the keys, sees nothing. The factory's own
    warning (`factory.py config`) names the file, the base branch and the line too.''',
    '''repo with no `factory.toml`, or one setting none of the keys, sees nothing. The factory's own
    warning (`factory.py config`) names the file, the base branch and the line too, or this
    checkout's file when only it sets the key.'''),
    ('''the hand gate takes a gate's weight from the factory's pool of machine slots (`[machine] slots`
    and `gate_jobs`, read from the base branch's `.sdlc/factory.toml`, *The machine's share*), as the
    factory's own gate does.''',
    '''the hand gate takes a gate's weight from the factory's pool of machine slots (`[machine] slots`,
    read from the base branch's `.sdlc/factory.toml`, *The machine's share*; `gate_jobs` is no longer
    read, and `[machine] slots` replaces it), as the factory's own gate does.'''),
    ])
    EOF
    sed -n 350,358p docs/REFERENCE.md
Exit: 0
Output:
    With `sdlc-factory`, one budget covers the machine: the base branch's `[machine] slots` in
    `.sdlc/factory.toml`, a pool of slots that every heavy step the factory starts takes a weight from
    before it starts, waiting its turn when the pool is full (`plugins/factory/README.md`, *One
    machine budget*; [`plugins/factory/MACHINE.md`](../plugins/factory/MACHINE.md) explains the
    model, the waits and the board's strip for a newcomer). Unset, the pool is the usable cores. A gate and an acceptance run weigh three
    quarters of the pool, an agent one slot, a UI reviewer two. The top-level `gate_jobs` key is no
    longer read: `[machine] slots` replaces it, and `factory.py config` and setup name a line that
    still sets it. Agents hold per command by default: an

### Call 47

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); s = p.read_text()
        for old, new in pairs:
            assert s.count(old) == 1, (path, old[:70], s.count(old))
            s = s.replace(old, new)
        p.write_text(s)

    edit("plugins/factory/README.md", [
    ('''  three quarters of the pool, divided by `gate_jobs` when the base branch still sets it (one gate on
      its fixed weight at a time by default); a `precheck` or `accept` the same;''',
    '''  three quarters of the pool, one gate on its fixed weight at a time (the top-level `gate_jobs` key
      is no longer read: `[machine] slots` replaces it, and `config` names a line that still sets it); a
      `precheck` or `accept` the same;'''),
    ('''The weights are the plugin's; no key sets one. A gate on its fixed weight holds
      one of the pool's first `gate_jobs` slots, its turn, and takes the rest of its weight from any
      slot, so one such gate more than `gate_jobs` waits, and an agent left anywhere in the pool never
      holds a gate back from the rest of it.''',
    '''The weights are the plugin's; no key sets one. A gate on its fixed weight holds
      slot 0, the one gate turn, and takes the rest of its weight from any slot, so a second such gate
      waits, and an agent left anywhere in the pool never holds a gate back from the rest of it.'''),
    ('''bound it, so two gates whose cores fit together run at once under the default `gate_jobs`; it''',
    '''bound it, so two gates whose cores fit together run at once; it'''),
    ('''keeps its turn. While it waits for cores it keeps a free turn from the steps behind it, so under
      the default `gate_jobs` a gate on its fixed weight never starts ahead of it.''',
    '''keeps its turn. While it waits for cores it keeps a free turn from the steps behind it, so a gate
      on its fixed weight never starts ahead of it.'''),
    ('''# gate_jobs = 1                            # deprecated: the most gates on their fixed weight at
                                               # once inside the pool, still read until 1.16.0, a
                                               # top-level key, kept above [light]; its warning
                                               # names the line, and /sdlc:setup proposes removing it
    ''', ''),
    ('''`mode`, `gate_jobs`, `[machine]`, `[park]`,''', '''`mode`, `[machine]`, `[park]`,'''),
    ])
    edit("plugins/factory/MACHINE.md", [
    ('''   weight. A gate on its fixed weight also needs one of the pool's first `gate_jobs` slots,
       called its *turn*, so gates on their fixed weight don't pile up.''',
    '''   weight. A gate on its fixed weight also needs slot 0, called its *turn*, so gates on their
       fixed weight run one at a time and don't pile up. (`gate_jobs`, which once counted the turns,
       is no longer read: `[machine] slots` replaces it.)'''),
    ])
    edit("AGENTS.md", [
    ('''reads the files a run leaves in a change's folder, the base branch's `[machine] slots` and
    `gate_jobs` and the machine slots' lock files, for the hand gate (`_machine_at()`,
    `_hand_slot()`), the base branch's `factory.toml` for setup's drift of the keys the factory is
    dropping (`FACTORY_KEYS`, `_factory_drift()`, its copy of `DEPRECATED_KEYS` and `key_line()`
    pinned),''',
    '''reads the files a run leaves in a change's folder, the base branch's `[machine] slots` (never
    `gate_jobs`, which is no longer read: `[machine] slots` replaces it) and the machine slots' lock
    files, for the hand gate (`_machine_at()`, `_hand_slot()`), the base branch's `factory.toml` for
    setup's drift of the keys the factory is dropping or has dropped (`FACTORY_KEYS`,
    `_factory_drift()`, pinned to its `REMOVED_KEYS`, and its copy of `key_line()`, pinned),'''),
    ])
    EOF
    sed -n 343,360p plugins/factory/README.md; git grep -n "gate_jobs" -- docs plugins/factory/*.md AGENTS.md
Exit: 0
Output:
      before it starts: a gate (a build round's, a landing's, with or without `--build`) and a `check`
      three quarters of the pool, one gate on its fixed weight at a time (the top-level `gate_jobs` key
      is no longer read: `[machine] slots` replaces it, and `config` names a line that still sets it); a
      `precheck` or `accept` the same; an agent one slot
      (a UI reviewer two). Agents hold per command by default: an agent's slot is taken by each Bash
      call its session runs, for as long as it runs, not by the session while it thinks (*Per-command
      slots*, below); only where that can't be relied on does the session hold its slot whole. The weights are the plugin's; no key sets one. A gate on its fixed weight holds
      slot 0, the one gate turn, and takes the rest of its weight from any slot, so a second such gate
      waits, and an agent left anywhere in the pool never holds a gate back from the rest of it. Agents together never hold more than the pool less a gate's weight plus one, so a
      `check` an agent runs, which counts the slot its session (or, per command, the command that runs
      it) holds, always finds room. A full pool never fails a step: it waits its turn, printing
      `NNN-slug: waiting for 7 gate slots (9 of 10 in use)` (an agent names its own room first:
      `waiting for an agent slot (4 of the 4 slots agents may hold in use; 4 of 10 in the pool)`), and
      its wait is not in its time: a gate's `Seconds:` leaves it out and records it apart as `Waited:`,
    AGENTS.md:347:`gate_jobs`, which is no longer read: `[machine] slots` replaces it) and the machine slots' lock
    docs/REFERENCE.md:356:quarters of the pool, an agent one slot, a UI reviewer two. The top-level `gate_jobs` key is no
    docs/REFERENCE.md:701:dropped (`FACTORY_KEYS` in `sdlc.py`; today `gate_jobs`, which the factory no longer reads, its
    docs/REFERENCE.md:1281:read from the base branch's `.sdlc/factory.toml`, *The machine's share*; `gate_jobs` is no longer
    plugins/factory/MACHINE.md:45:   fixed weight run one at a time and don't pile up. (`gate_jobs`, which once counted the turns,
    plugins/factory/README.md:348:  three quarters of the pool, one gate on its fixed weight at a time (the top-level `gate_jobs` key

### Call 48

Command:
    sed -n 343,353p AGENTS.md | awk '{print length($0)": "$0}'
Exit: 0
Output:
    98: (`test_sdlc_loads_nothing_from_plugins`), and knows only whether it is enabled, from Claude Code's
    85: settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for intent's
    95: `yes, for the factory` and the hand gate. `factory.py` never imports `sdlc.py`, and `sdlc` only
    93: reads the files a run leaves in a change's folder, the base branch's `[machine] slots` (never
    96: `gate_jobs`, which is no longer read: `[machine] slots` replaces it) and the machine slots' lock
    96: files, for the hand gate (`_machine_at()`, `_hand_slot()`), the base branch's `factory.toml` for
    81: setup's drift of the keys the factory is dropping or has dropped (`FACTORY_KEYS`,
    171: `_factory_drift()`, pinned to its `REMOVED_KEYS`, and its copy of `key_line()`, pinned), and appends the hand gate's line to the factory's records ledger in the git common
    96: dir (`_vouch()`, its line `factory_records.py`'s copy, pinned), writes the hand gate's ticket in
    96: the gate queue there while it waits, its cause noted (`_note_cause()`), and the hand gate's hold
    95: there while it holds its slots (`_take_hold()`, `_hand_slot()`, 309, 374), the three files core

### Call 49

Command:
    uv run --quiet --script scripts/sdlc.py accept 475
Exit: 0
Output:
          "command": "! grep -q 'gate-jobs' .sdlc/deprecations.toml &&\n! grep -rnE '_gate_jobs\\(|_gate_jobs_warning|DEFAULTS\\[\"gate_jobs\"\\]|DEPRECATED_KEYS|GATE_JOBS_DEFAULT|get\\(.gate_jobs.' scripts plugins/factory/scripts &&\n! grep -r
          "exit": 0,
          "passed": true,
          "seconds": 0.6,
          "left": [],
          "output": ""
        },
        {
          "name": "No doc reads gate_jobs as live",
          "command": "for f in docs/REFERENCE.md plugins/factory/README.md plugins/factory/MACHINE.md AGENTS.md; do\n  ! tr -s '[:space:]' ' ' < \"$f\" | grep -qE 'gate_jobs[^.;]{0,80}(deprecated|still read|still bounds)|divided by .gate_jobs|f
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 50

Command:
    uv run --group dev pytest -q tests/test_factory_park.py::test_a_gate_that_isnt_busy_leaves_an_agent_park 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-2771/test_a_gate_that_isnt_busy_lea0/repo/.sdlc/work/008-reopen-drafts/runs/parked.md'
    1 failed in 0.47s

### Call 51

Command:
    uv run --group dev pytest -q tests/test_factory_park.py::test_a_gate_that_isnt_busy_leaves_an_agent_park 2>&1 | grep -E "^>|test_factory_park.py:[0-9]+" | head -5
Exit: 0
Output:
    >       before = _parked(root).read_bytes()
    tests/test_factory_park.py:785:
    >       return io.open(self, mode, buffering, encoding, errors, newline)

### Call 52

Command:
    uv run --group dev pytest -q tests/test_factory_park.py::test_a_gate_that_isnt_busy_leaves_an_agent_park 2>&1 | grep -E "^E |^>|passed|failed" | head -5
Exit: 0
Output:
    >       assert _parked(root).read_bytes() == before, "a gate removed an agent's park"
    >       return io.open(self, mode, buffering, encoding, errors, newline)
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-2773/test_a_gate_that_isnt_busy_lea0/repo/.sdlc/work/008-reopen-drafts/runs/parked.md'
    1 failed in 0.40s

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); s = p.read_text()
        for old, new in pairs:
            assert s.count(old) == 1, (path, old[:70], s.count(old))
            s = s.replace(old, new)
        p.write_text(s)
    edit("plugins/factory/scripts/factory.py", [(
    '''        # An attempt that wasn't busy ends a build round's park (R5).
            (folder / PARKED).unlink(missing_ok=True)''',
    '''        # An attempt that wasn't busy ends a build round's park (R5), never an agent's (475 R7).
            parking.drop_gate_park(folder)''')])
    edit("plugins/factory/scripts/parking.py", [
    ('''def _pause(seconds: float) -> None:''',
    '''def drop_gate_park(folder: Path) -> None:
        """Remove a gate's park at a build round's attempt that isn't busy (222 R5), or a record that
        won't read; an `agent` park is left for `verdicts --record`, which removes one gone stale
        (475 R7)."""
        path = folder / factory.PARKED
        try:
            park = read_park(path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return
        except (OSError, UnicodeDecodeError):
            park = None
        if park is None or park["step"] != "agent":
            path.unlink(missing_ok=True)


    def _pause(seconds: float) -> None:'''),
    ('''A park ends at the next attempt that isn't busy, which `gate` removes it on; by `verdicts''',
    '''A gate's park ends at the next attempt that isn't busy, which `gate` removes it on, leaving an
    agent's (`drop_gate_park()`); by `verdicts'''),
    ])
    edit("tests/test_modules.py", [(
    '''    "_agent_busy", "drop_agent_park",
    ''', '''    "_agent_busy", "drop_agent_park",
        # 475: a gate's park, removed at an attempt that isn't busy, never an agent's.
        "drop_gate_park",
    ''')])
    EOF
    sed -n 20,30p plugins/factory/scripts/parking.py
Exit: 0
Output:
    `SINCE` plus the base branch's `[park] deadline`, whatever the file says (`capped_park()`), so a
    change can't give its own park a longer one. A record the ledger never vouched for is no park.

    A gate's park ends at the next attempt that isn't busy, which `gate` removes it on, leaving an
    agent's (`drop_gate_park()`); by `verdicts
    --record` once it is stale; and by `park --clear`, which removes one past its deadline, or one
    never vouched for, and refuses a live one (`cmd_park()`). `park --wait` writes nothing: it reads
    the record every `PARK_POLL` seconds until its retry, its deadline, or `[park] deadline` minutes
    from when it began, whichever comes first, or until the record is gone, then prints the reading
    `verdicts` gives. A gate that waited past `SLOT_WAIT` for a slot parks on `SLOT_BUSY`, and one
    that waited out the machine's memory on `MEMORY_BUSY`, with or without `[park] exit`. A landing's

### Call 54

Command:
    uv run --group dev pytest -q tests/test_factory_park.py tests/test_modules.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 33%]
    ........................................................................ [ 66%]
    ........................................................................ [100%]
    216 passed in 41.22s

### Call 55

Command:
    uv run --group dev ruff check scripts plugins/factory/scripts tests && uv run --group dev ruff format --check scripts plugins/factory/scripts tests
Exit: 1
Output:
       --> tests/test_hand_gate.py:605:101
        |
    603 | # ---------------------------------------------------------------- the shared gate slots (113)
    604 | #
    605 | # A hand gate takes a gate's weight of the factory's machine slots when `sdlc-factory` is enabled. Each
        |                                                                                                     ^^^
    606 | # test below holds a slot with one script's code and gates with the other's, so the lock files'
    607 | # names and the byte they lock are pinned by behaviour as well as by the copies.
        |

    E501 Line too long (101 > 100)
      --> tests/test_machine.py:87:101
       |
    87 | @pytest.mark.parametrize("base", [None, "gate_jobs = 3\n", "gate_jobs = 0\n", 'gate_jobs = "two"\n'])
       |                                                                                                     ^
    88 | def test_a_set_gate_jobs_changes_no_budget(tmp_path, capsys, monkeypatch, base) -> None:
    89 |     """475 R1: no `factory.toml` sets the gates' turn count: the base branch's `gate_jobs`, any
       |

    Found 2 errors.

### Call 56

Command:
    sed -n 603,608p tests/test_hand_gate.py
Exit: 0
Output:
    # ---------------------------------------------------------------- the shared gate slots (113)
    #
    # A hand gate takes a gate's weight of the factory's machine slots when `sdlc-factory` is
    # enabled. Each test below holds a slot with one script's code and gates with the other's, so the lock files'
    # names and the byte they lock are pinned by behaviour as well as by the copies.

### Call 57

Command:
    uv run --group dev ruff check scripts plugins/factory/scripts tests && uv run --group dev ruff format --check scripts plugins/factory/scripts tests
Exit: 0
Output:
    All checks passed!
    198 files already formatted

### Call 58

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py config | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["machine"], "gate_jobs" in d, d["warnings"])'
Exit: 0
Output:
    {'slots': 10, 'gate_jobs': 1, 'gate_weight': 7} False []

### Call 59

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 475
Exit: 1
Output:
    E       assert 268 <= 255

    tests/test_train.py:1311: AssertionError
    _______________________ test_agents_md_fits_100_columns ________________________
    [gw2] darwin -- Python 3.12.10 <path-to-clone>/.claude/worktrees/475-retire-gate-jobs/.venv/bin/python

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [351] == []
    E
    E         Left contains one more item: 351
    E         Use -v to get more diff

    tests/test_feature_map.py:362: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_green_train_of_three_gates_once - Assertio...
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    2 failed, 7305 passed, 69 skipped in 428.73s (0:07:08)

### Call 60

Command:
    sed -n 351p AGENTS.md
Exit: 0
Output:
    appends the hand gate's line to the factory's records ledger in the git common dir (`_vouch()`, its line `factory_records.py`'s copy, pinned), writes the hand gate's ticket in

### Call 61

Command:
    awk 'length($0) > 100 {print NR": "length($0)}' AGENTS.md; sed -n 343,358p AGENTS.md
Exit: 0
Output:
    12: 103
    (`test_sdlc_loads_nothing_from_plugins`), and knows only whether it is enabled, from Claude Code's
    settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for intent's
    `yes, for the factory` and the hand gate. `factory.py` never imports `sdlc.py`, and `sdlc` only
    reads the files a run leaves in a change's folder, the base branch's `[machine] slots` (never
    `gate_jobs`, which is no longer read: `[machine] slots` replaces it) and the machine slots' lock
    files, for the hand gate (`_machine_at()`, `_hand_slot()`), the base branch's `factory.toml` for
    setup's drift of the keys the factory is dropping or has dropped (`FACTORY_KEYS`,
    `_factory_drift()`, pinned to its `REMOVED_KEYS`, and its copy of `key_line()`, pinned), and
    appends the hand gate's line to the factory's records ledger in the git common dir (`_vouch()`,
    its line `factory_records.py`'s copy, pinned), writes the hand gate's ticket in the gate queue
    there while it waits, its cause noted (`_note_cause()`), and the hand gate's hold there while it
    holds its slots (`_take_hold()`, `_hand_slot()`, 309, 374), the three files core
    writes for the factory to read, its copies pinned, and reads the queue's tickets and the person's
    urgent marks, for the hand gate, `status` and the board (`gate_queue()`), and the holds of the
    steps holding slots and the last memory reading (`HOLD_NAME`, `MACHINE_READING`), for the board's
    strip and `status`'s `Machine` line (`machine_use()`, 359, 366), and the `claude` version the

### Call 62

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_green_train_of_three_gates_once tests/test_feature_map.py::test_agents_md_fits_100_columns tests/test_machine.py tests/test_factory_loop.py tests/test_hand_gate.py::test_the_hand_gate_reads_the_machine_as_the_factory_does 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 91%]
    ...................................................                      [100%]
    627 passed in 147.38s (0:02:27)

### Call 63

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 475 2>&1 | tail -6
Exit: 0
Output:
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 64

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_hand_gate.py tests/test_factory_park.py tests/test_setup_lifecycle.py tests/test_factory_agent.py tests/test_factory_gate.py tests/test_factory_loop.py tests/test_factory_ui.py tests/test_modules.py tests/test_feature_map.py tests/test_train.py::test_a_green_train_of_three_gates_once
Exit: 0
Output:
    ........................................................................ [  5%]
    ........................................................................ [ 10%]
    ........................................................................ [ 16%]
    ........................................................................ [ 21%]
    ........................................................................ [ 26%]
    ........................................................................ [ 32%]
    ........................................................................ [ 37%]
    ........................................................................ [ 43%]
    ........................................................................ [ 48%]
    ........................................................................ [ 53%]
    ........................................................................ [ 59%]
    ........................................................................ [ 64%]
    ........................................................................ [ 70%]
    ........................................................................ [ 75%]
    ........................................................................ [ 80%]
    ........................................................................ [ 86%]
    ........................................................................ [ 91%]
    ........................................................................ [ 96%]
    .........................................                                [100%]
    1337 passed in 276.59s (0:04:36)

### Call 65

Command:
    uv run --group dev ruff check scripts plugins/factory/scripts tests && uv run --group dev ruff format --check scripts plugins/factory/scripts tests
Exit: 0
Output:
    All checks passed!
    198 files already formatted

### Call 66

Command:
    uv run --quiet --script scripts/sdlc.py accept 475
Exit: 0
Output:
          "command": "! grep -q 'gate-jobs' .sdlc/deprecations.toml &&\n! grep -rnE '_gate_jobs\\(|_gate_jobs_warning|DEFAULTS\\[\"gate_jobs\"\\]|DEPRECATED_KEYS|GATE_JOBS_DEFAULT|get\\(.gate_jobs.' scripts plugins/factory/scripts &&\n! grep -r
          "exit": 0,
          "passed": true,
          "seconds": 0.5,
          "left": [],
          "output": ""
        },
        {
          "name": "No doc reads gate_jobs as live",
          "command": "for f in docs/REFERENCE.md plugins/factory/README.md plugins/factory/MACHINE.md AGENTS.md; do\n  ! tr -s '[:space:]' ' ' < \"$f\" | grep -qE 'gate_jobs[^.;]{0,80}(deprecated|still read|still bounds)|divided by .gate_jobs|f
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 67

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 475
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/475-retire-gate-jobs/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 68

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M .sdlc/deprecations.toml
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/MACHINE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/parking.py
     M scripts/sdlc.py
     M tests/test_factory_agent.py
     M tests/test_factory_gate.py
     M tests/test_factory_loop.py
     M tests/test_factory_park.py
     M tests/test_factory_ui.py
     M tests/test_hand_gate.py
     M tests/test_machine.py
     M tests/test_modules.py
    ?? .sdlc/work/475-retire-gate-jobs/
    4339791b File 2026-12-19-36

