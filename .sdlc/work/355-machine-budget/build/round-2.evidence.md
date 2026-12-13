# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4da979a8-ef95-487b-96a3-4658c96dc6ad
Task: rework

### Call 1

Command:
    grep -n "def slot_range\|def take_plan\|def _take_place\|def machine_slots\|def _slots_text\|def _place_line\|def _agent_wait_problem\|def agent_hold\|def _sdlc\b\|def _sdlc(" plugins/factory/scripts/factory.py scripts/factory_records.py scripts/sdlc.py && git status --short && git log --oneline -1
Exit: 0
Output:
     M plugins/factory/skills/build/SKILL.md
     M scripts/board.html
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/in_process.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_agent.py
     M tests/test_factory_gate.py
     M tests/test_factory_loop.py
     M tests/test_factory_park.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_round_tests.py
     M tests/test_train.py
    ?? .sdlc/work/355-machine-budget/
    ?? tests/test_machine.py
    d9f37a6a Close 354-evidence-redact-host-patterns

### Call 2

Command:
    sed -n 4880,4990p plugins/factory/scripts/factory.py && echo ------ && sed -n 5130,5260p plugins/factory/scripts/factory.py
Exit: 0
Output:
                yield taken[0], waited
            finally:
                for k in taken:
                    _unlock(fds[k])
        finally:
            if token is not None:
                _drop_ticket(where, token, ticket_fd)
            for fd in fds:
                os.close(fd)


    # The machine's share each step is given (237, 355 R11), by `child_env()`: `SDLC_CPUS`, the
    # usable cores times the step's weight over the pool (`machine_share()`), so the steps holding the
    # pool, each running one worker per core it is given, fill the machine once. A host's check may
    # read it (`pytest -n "${SDLC_CPUS:-auto}"`) or ignore it; an agent is asked to keep within it.
    # Set by the script over any value already in the environment. `sdlc.py`'s hand gate keeps
    # copies, pinned by `tests/test_hand_gate.py`.
    SDLC_CPUS = "SDLC_CPUS"
    # The weight an agent session holds (355 R7), in its environment alone: a `factory.py check` it
    # runs waits only for the gate's weight less this. A scheduling hint, not a boundary: an agent

### Call 3

Command:
    sed -n 1835,1890p scripts/factory_records.py && sed -n 3880,3910p scripts/sdlc.py && grep -n "slot_range\|take_plan" tests/*.py scripts/sdlc.py | head -50
Exit: 0
Output:
    tests/test_machine.py:176:    assert mod.take_plan(queue, "a", free, 10, 1) is None, "slot 6 is the gate's, ahead"
    tests/test_machine.py:177:    assert mod.take_plan(queue, "g", free, 10, 1) is None
    tests/test_machine.py:178:    assert mod.take_plan(queue[1:], "a", free, 10, 1) == [6]
    tests/test_machine.py:179:    assert mod.take_plan(queue, "g", set(range(10)), 10, 1) == list(range(7))
    tests/test_machine.py:182:    assert mod.take_plan(queue, "a", {7, 8, 9}, 10, 1) is None
    tests/test_machine.py:183:    assert mod.take_plan(queue[1:], "a", {7, 8, 9}, 10, 1) == [9], "agents take from the top"
    tests/test_machine.py:194:    assert mod.take_plan(queue, "g", set(range(7)), 10, 1) is None, "slot 6 is the agent's"
    tests/test_machine.py:197:    assert mod.take_plan(queue, "g", set(range(6)), 10, 1) == list(range(6))
    tests/test_machine.py:207:    assert mod.take_plan(queue, "c", free, 10, 1) is None
    tests/test_machine.py:208:    assert mod.take_plan(queue, "c", free, 10, 1, strict=True) == list(range(6))
    tests/test_machine.py:213:def test_the_slot_ranges_keep_room_for_a_check(slots, jobs) -> None:
    tests/test_machine.py:218:    gates = factory.slot_range("gate", slots, jobs)
    tests/test_machine.py:219:    agents = factory.slot_range("agent", slots, jobs)
    tests/test_machine.py:224:    assert factory.slot_range("accept", slots, jobs) == range(slots)
    tests/test_machine.py:236:        assert RECORDS.slot_range(kind, slots, jobs) == factory.slot_range(kind, slots, jobs)
    scripts/sdlc.py:3454:# (`step_weight()`, `slot_range()`, `take_plan()`). The wait's limit is the hand gate's own: the
    scripts/sdlc.py:3894:    """`factory.py`'s `_take_place()`: the slots `factory_records.take_plan()` gives ticket `mine`
    scripts/sdlc.py:3897:    plan = factory_records.take_plan(queue, mine, set(free), machine["slots"], machine["gate_jobs"])
    scripts/sdlc.py:3912:    only when `factory_records.take_plan()` gives them, its ticket gone once it holds them and on
    scripts/sdlc.py:3926:    mine = set(factory_records.slot_range("gate", slots, machine["gate_jobs"]))

### Call 4

Command:
    sed -n 150,260p tests/test_machine.py && grep -n "^def test_\|^@pytest" tests/test_machine.py
Exit: 0
Output:
    229:def test_the_weight_copies_are_the_factorys(slots, jobs) -> None:
    255:@pytest.mark.parametrize(("slots", "jobs"), [(4, 1), (8, 2), (10, 3)])
    256:def test_gate_jobs_still_bounds_the_gates_at_once(tmp_path, monkeypatch, slots, jobs) -> None:
    274:@pytest.mark.parametrize(("slots", "jobs"), [(1, 1), (4, 1), (10, 1), (10, 2), (16, 1)])
    275:def test_agents_never_fill_the_room_a_check_needs(tmp_path, monkeypatch, slots, jobs) -> None:
    293:@pytest.mark.parametrize("kind", KINDS)
    294:def test_memory_pressure_holds_every_kind(tmp_path, monkeypatch, capsys, kind) -> None:
    357:def test_an_agent_past_the_wait_leaves_the_folder_as_it_was(tmp_path, capsys, monkeypatch):
    378:def test_an_agents_wait_is_not_in_its_time(tmp_path, capsys, monkeypatch) -> None:
    415:def test_a_check_inside_an_agent_counts_the_agents_hold(tmp_path, capfd, monkeypatch) -> None:
    434:def test_no_host_command_sees_the_agents_hold(tmp_path, monkeypatch) -> None:
    527:@pytest.mark.parametrize("kind", list(STEPS))
    528:def test_each_kind_of_step_waits_for_its_weight(tmp_path, capfd, monkeypatch, kind) -> None:
    548:@pytest.mark.parametrize("kind", list(STEPS))
    549:def test_each_step_is_told_its_share(tmp_path, capfd, monkeypatch, kind) -> None:
    560:def test_the_agents_session_is_told_its_share(tmp_path, monkeypatch) -> None:
    581:def test_an_accept_past_the_wait_records_nothing(tmp_path, capfd, monkeypatch) -> None:
    598:def test_a_prechecks_wait_is_not_in_its_ready_wait(tmp_path, capfd, monkeypatch) -> None:
    632:@pytest.mark.portable
    633:def test_agents_that_run_commands_are_asked_to_keep_their_share() -> None:

### Call 5

Command:
    sed -n 1,38p tests/test_machine.py && sed -n 255,640p tests/test_machine.py
Exit: 0
Output:
    SHARE_WORDS = "`SDLC_CPUS`"
    CHECK_WORDS = "the `check` command your prompt names"


    def _runs_commands(path: Path) -> bool:
        """Whether an agent's frontmatter gives it `Bash`."""
        front = path.read_text(encoding="utf-8").split("---", 2)[1]
        tools = next((ln for ln in front.splitlines() if ln.startswith("tools:")), "")
        return "Bash" in [t.strip() for t in tools[len("tools:") :].split(",")]


    @pytest.mark.portable
    def test_agents_that_run_commands_are_asked_to_keep_their_share() -> None:
        """R12: every agent with `Bash` is asked in plain words to keep what it runs within
        `SDLC_CPUS` and to run the whole check only through its prompt's `check` command; none is
        handed a test runner's flag for it."""
        runners = [p for p in sorted(AGENTS.glob("*.md")) if _runs_commands(p)]
        assert {p.stem for p in runners} >= {"builder", "resolver", "reviewer-behaviour"}, runners
        for path in runners:
            text = " ".join(path.read_text(encoding="utf-8").split())

### Call 6

Command:
    sed -n 640,700p tests/test_machine.py && grep -n "R12\|R6\b\|may lock any slot\|lock any" .sdlc/work/355-machine-budget/spec.md && grep -n "SDLC_CPUS" plugins/factory/agents/*.md
Exit: 0
Output:
            text = " ".join(path.read_text(encoding="utf-8").split())
            assert SHARE_WORDS in text and CHECK_WORDS in text, path.name
        for path in AGENTS.glob("*.md"):
            assert '-n "${SDLC_CPUS' not in path.read_text(encoding="utf-8"), path.name
    49:R6. Agent sessions together hold at most `slots - gate_weight + 1` slots. So once no gate holds the pool, a check an agent runs from inside its session can always start: it is never deadlocked behind the sessions that started it. Test: `
    78:R12. Every agent in `plugins/factory/agents/` whose tools include `Bash` is asked, in plain words, to keep what it runs within `SDLC_CPUS`, and to run the whole check only through the `check` command its prompt names. None of them is giv
    100:R6's agents' room is kept by the lock range. An `agent` ticket may lock only slots in the top `slots - gate_weight + 1` indexes. A `gate` or `accept` ticket may lock any slot. So no count is kept in a file, and a crash leaves nothing to
    137:- **Separate pools for agents and gates.** That brings back two knobs. The agents' room inside one pool (R6) gives the same protection with one key.
    plugins/factory/agents/arbiter.md:38:your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than
    plugins/factory/agents/builder.md:71:your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than
    plugins/factory/agents/resolver.md:57:  `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than that. Other builds share
    plugins/factory/agents/reviewer-code.md:49:your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than
    plugins/factory/agents/reviewer-docs.md:37:your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than
    plugins/factory/agents/reviewer-security.md:36:your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than
    plugins/factory/agents/reviewer-behaviour.md:39:your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than
    plugins/factory/agents/reviewer-test.md:40:your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than

### Call 7

Command:
    for f in arbiter reviewer-code reviewer-docs reviewer-security reviewer-test reviewer-behaviour; do echo "== $f"; grep -n -B4 -A4 "SDLC_CPUS" plugins/factory/agents/$f.md; done
Exit: 0
Output:
    == reviewer-test
    36-not the gate's command, not the test runner with no test named, not `factory.py
    37-check`; run only the named tests a finding rests on.
    38-
    39-Other builds share this machine. Keep what you run within your share of it, the number of cores
    40:your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than
    41-that. The whole check runs only through the `check` command your prompt names, which waits its
    42-turn for the machine; never another way.
    43-
    44-Run nothing in the background. A background task's notice wakes your session after your
    == reviewer-behaviour
    35-rests on the suite, name that record in prose. A file you read with the Read tool is no command:
    36-name it in prose, never as a `$ ` line.
    37-
    38-Other builds share this machine. Keep what you run within your share of it, the number of cores
    39:your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than
    40-that. The whole check runs only through the `check` command your prompt names, which waits its
    41-turn for the machine; never another way.
    42-
    43-Run nothing in the background. A background task's notice wakes your session after your

### Call 8

Command:
    python3 - <<'EOF'
    from pathlib import Path
    old = "that. The whole check runs only through the `check` command your prompt names, which waits its\nturn for the machine; never another way.\n"
    new = "that. The whole check runs only through the `check` command your prompt names, never another\nway; that gives you no leave to run it, which this file forbids you.\n"
    for n in ["arbiter", "reviewer-code", "reviewer-docs", "reviewer-security", "reviewer-test"]:
        p = Path(f"plugins/factory/agents/{n}.md")
        t = p.read_text(encoding="utf-8")
        assert t.count(old) == 1, n
        p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    print("ok")
    EOF
Exit: 1
Output:
    Traceback (most recent call last):
      File "<stdin>", line 8, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'

### Call 9

Command:
    uv run --quiet python - <<'EOF'
    from pathlib import Path
    old = "that. The whole check runs only through the `check` command your prompt names, which waits its\nturn for the machine; never another way.\n"
    new = "that. The whole check runs only through the `check` command your prompt names, never another\nway; that gives you no leave to run it, which this file forbids you.\n"
    for n in ["arbiter", "reviewer-code", "reviewer-docs", "reviewer-security", "reviewer-test"]:
        p = Path(f"plugins/factory/agents/{n}.md")
        t = p.read_text(encoding="utf-8")
        assert t.count(old) == 1, n
        p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    print("ok")
    EOF
Exit: 0
Output:
    ok

### Call 10

Command:
    grep -rn "in use" tests/*.py scripts/sdlc.py plugins/factory/README.md docs/REFERENCE.md | head -20; grep -n "conftest" -l tests/conftest.py; sed -n 1,80p tests/conftest.py
Exit: 0
Output:
    import json, os, sys

    path = os.environ["FAKE_GH_STATE"]
    fail = os.environ.get("FAKE_GH_FAIL", "")
    start = int(os.environ.get("FAKE_GH_START", "0"))
    st = json.load(open(path)) if os.path.exists(path) else {"issues": [], "calls": []}
    args = sys.argv[1:]
    st["calls"].append(args)


    def done(code=0, out=None):
        json.dump(st, open(path, "w"))
        if out is not None:
            print(out)
        sys.exit(code)


    def find(ref):
        for i in st["issues"]:
            if ref in (i["url"], str(i["number"])):

### Call 11

Command:
    uv run --group dev pytest -q tests/test_machine.py -n auto 2>&1 | tail -20
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 70%]
    ..............................                                           [100%]
    102 passed in 4.70s

### Call 12

Command:
    grep -n "def cmd_autopilot_agent\|def cmd_seed_spec\|agent_hold(" plugins/factory/scripts/factory.py && grep -n "cmd_autopilot_agent\|cmd_seed_spec" tests/*.py | head -20
Exit: 0
Output:
    6647:def agent_hold(
    7583:            agent_hold(
    7770:def cmd_autopilot_agent(root: Path, task: str, seed: str | None) -> int:
    7806:        with agent_hold(main, cfg["machine"], f"autopilot-{task}"):
    9150:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    9190:        hold.enter_context(agent_hold(main, cfg["machine"], f"seed-{seed}"))
    tests/test_factory_seed.py:417:    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    tests/test_factory_seed.py:440:    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R1", False)
    tests/test_factory_seed.py:445:    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, True)
    tests/test_factory_seed.py:447:    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R2", False)
    tests/test_factory_seed.py:452:    code, out = _run(capsys, factory.cmd_seed_spec, root, BUG, None, False)
    tests/test_factory_seed.py:455:    code, out = _run(capsys, factory.cmd_seed_spec, root, BUG, None, False)
    tests/test_factory_seed.py:457:    code, out = _run(capsys, factory.cmd_seed_spec, root, FILED, None, False)
    tests/test_factory_seed.py:468:    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    tests/test_factory_seed.py:479:    monkeypatch.setattr(factory, "cmd_seed_spec", lambda *a: seen.append(a) or 0)
    tests/test_factory_seed.py:736:        code, out = _run(capsys, factory.cmd_seed_spec, root, seed, None, False)
    tests/test_factory_seed.py:842:    _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    tests/test_factory_seed.py:846:    _run(capsys, factory.cmd_seed_spec, root, IDEA, "R1", False)
    tests/test_factory_seed.py:1138:    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    tests/test_factory_seed.py:1186:    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)

### Call 13

Command:
    sed -n 6600,6680p plugins/factory/scripts/factory.py && sed -n 7770,7830p plugins/factory/scripts/factory.py && sed -n 9150,9215p plugins/factory/scripts/factory.py && sed -n 380,425p tests/test_factory_seed.py && grep -n "autopilot.*agent\|def _autopilot\|cmd_autopilot_agent" tests/test_autopilot.py | head
Exit: 0
Output:
    ) -> None:
        """R3: the spec-writer runs in the main checkout before any change exists, told the seed
        folder and that it isn't opened; its reply, session and figures go to the folder's `runs/`;
        `--revise` and `--recheck` resume it; a missing folder, draft or Tier 2 runs no agent."""
        root, folder = _seeded(tmp_path, capsys)
        session = Session()
        monkeypatch.setattr(factory, "_claude", session)
        git = _git_state(root)
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
        assert code == 0, out
        [call] = session.calls
        assert Path(call["cwd"]).resolve() == root.resolve()
        argv = call["argv"]
        assert argv[4] == "sdlc-factory:spec-writer" and "--session-id" in argv
        assert argv[2] == factory.seed_spec_prompt(root, folder, None, False)
        assert f"{SEEDS}/{IDEA}" in argv[2] and factory.prompt_part("spec", "seed") in argv[2]
        assert out["to"] == f"{SEEDS}/{IDEA}/runs/spec-draft.md"
    1937:def test_a_real_step_passes_by_autopilot_and_an_agents_env_never_does(
    2185:def _autopilot(root: Path, *args: str) -> subprocess.CompletedProcess:
    2250:    assert {"autopilot-planner", "intent-writer", "builder", "approver"} <= agents, agents

### Call 14

Command:
    sed -n 1,120p tests/test_factory_seed.py | grep -n "def \|needs_uv\|import\|SEEDS\|IDEA =" ; grep -n "def _host" -A25 tests/test_factory_seed.py | head -40; grep -n "def autopilot_running" -A12 plugins/factory/scripts/factory.py; grep -n "def prompt_refusal" -A10 plugins/factory/scripts/factory.py
Exit: 0
Output:
    5103-    said, where = loop_marker(AUTOPILOT_RUN_ENV), _slot_dir(root)
    5104-    if not said or where is None:
    5105-        return False
    5106-    lock = where / AUTOPILOT_RUN_LOCK
    5107-    try:
    5108-        if Path(said).resolve() != lock.resolve():
    5109-            return False
    5110-        fd = os.open(lock, os.O_RDWR)
    5111-    except OSError:
    6347:def prompt_refusal(task: str) -> str | None:
    6348-    """Why `task`'s prompt can't be sent, from the first of its files that doesn't match what the
    6349-    script fills (`_prompt_file()`), even in a part this run wouldn't send; None when all do."""
    6350-    for name in (*TASK_PROMPTS.get(task, ()), "common"):
    6351-        parts = _prompt_file(name)
    6352-        if isinstance(parts, str):
    6353-            return parts
    6354-    return None
    6355-
    6356-
    6357-def prompt_part(name: str, key: str, /, **values: object) -> str:

### Call 15

Command:
    grep -ln "^from test_" tests/*.py | head; grep -n "def _draft" -A22 tests/test_factory_seed.py; grep -n "def _change\b\|def _change(" -A30 tests/factory_helpers.py | head -45; grep -n "def _on_main" -A15 tests/factory_helpers.py
Exit: 0
Output:
    104-    return code, json.loads(capsys.readouterr().out)
    105-
    106-
    107-def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
    253:def _on_main(root: Path, factory_toml: str) -> None:
    254-    """Commit `factory_toml` as the base branch's `.sdlc/factory.toml`, back on the change after."""
    255-    _git(root, "checkout", "-q", "main")
    256-    (root / ".sdlc").mkdir(exist_ok=True)
    257-    (root / ".sdlc" / "factory.toml").write_text(factory_toml, encoding="utf-8")
    258-    _git(root, "add", ".sdlc/factory.toml")
    259-    _git(root, "commit", "-q", "-m", "factory")
    260-    _git(root, "checkout", "-q", NAME)
    261-
    262-
    263-# ---------------------------------------------------------------- the gate
    264-
    265-
    266-def _gate_config(root: Path, command: str, extra: str = "") -> None:
    267-    """Commit `[commands] check` on `main`, the base branch, and go back to the change's branch,
    268-    whose own checkout then has no config of its own."""

### Call 16

Command:
    grep -n "def cmd_agent" plugins/factory/scripts/factory.py && sed -n "$(grep -n 'def cmd_agent(' plugins/factory/scripts/factory.py | cut -d: -f1),+40p" plugins/factory/scripts/factory.py | head -5; grep -n "shooting" plugins/factory/scripts/factory.py | head -20; grep -n "def shots" -A30 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    9925-        for page in ui["pages"]
    9926-        for w, h in ui["widths"]
    9927-    ]
    9928-    paths = [p for *_, p in want]
    9929-    with suppress(OSError, ValueError):
    9930-        before = json.loads(record_path.read_text(encoding="utf-8"))
    9931-        if before.get("problem") is None and all(p.is_file() for p in paths):
    9932-            return paths, before
    9933-    where.mkdir(parents=True, exist_ok=True)
    9934-    record: dict = {"serve": None, "port": None, "shots": [], "problem": None, "retries": []}
    9935-    log = where / "serve.log"
    9936-    with log.open("wb") as sink:
    9937-        proc = None
    9938-        try:
    9939-            proc, port = _serve(root, where, ui, record, sink)
    9940-            for page, w, h, path in want if record["problem"] is None else []:
    9941-                url = _fill(ui["url"], port=port).rstrip("/") + "/" + page.lstrip("/")
    9942-                # Relative to the checkout, where the command runs: the record names no machine.
    9943-                out = path.relative_to(root).as_posix()
    9944-                command = _fill(ui["shoot"], url=url, width=w, height=h, out=out)

### Call 17

Command:
    sed -n 7464,7640p plugins/factory/scripts/factory.py; grep -n "UI_REVIEWERS =\|def ui_complete" -A6 plugins/factory/scripts/factory.py | head -20; grep -ln "ui_complete\|UI_REVIEWERS" tests/*.py
Exit: 0
Output:
                where = {"round": state["round"]}
            first = state.get("first") or 1
            rnd, land = where.get("round"), where.get("land")
    247:UI_REVIEWERS = ("ui", "ux")
    248-# The reviewers never chosen in `reviewers`, each joining a round on its own at either depth and
    249-# never making a run's depth full: the UI ones (`ui_review()`), and the docs reviewer
    250-# (`docs_review()`), on a diff that could make a doc false.
    251-JOINING = (*UI_REVIEWERS, "docs")
    252-# `reviewers` and `rounds` are the full depth; `light` the one a diff touching no path in the
    253-# base branch's `[review] sensitive` gets, once a host lists any.
    --
    1103:def ui_complete(ui: dict) -> bool:
    1104-    """Whether `[ui]` says enough for a UI review: a server, a screenshot command and its paths."""
    1105-    return bool(ui.get("serve") and ui.get("shoot") and ui.get("paths"))
    1106-
    1107-
    1108-def model_for(role: str, cfg: dict, tier: int | None, level: str) -> str:
    1109-    """The model `role` runs on: `factory.models`' entry, else `FIXED_MODELS`, the scaled
    tests/test_factory_ui.py
    tests/test_hand_gate.py

### Call 18

Command:
    grep -n "cmd_agent\|def _ui\|def _shoot\|\"shots\"\|monkeypatch.setattr(factory, \"shots\"" tests/test_factory_ui.py | head -30
Exit: 0
Output:
    144:def _ui(tmp_path: Path, serve: str | None = None, **more) -> dict:
    167:    where = root / ".sdlc" / "reports" / "shots" / NAME / "round-1" / "ui"
    173:    assert any("/drafts/" in s["command"] for s in record["shots"])
    174:    first = record["shots"][0]["command"]
    189:    assert "http://localhost:" in record["shots"][0]["command"]
    216:    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "ui", None)
    220:    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "ux", None)
    261:    copy = root / ".sdlc" / "reports" / "shots" / NAME / "round-1" / "ui" / "fixture"
    269:    stale = root / ".sdlc" / "reports" / "shots" / NAME / "round-2" / "ui" / "fixture"
    280:        root / ".sdlc" / "reports" / "shots" / NAME / "round-3" / "ui" / "fixture" / "README.md"
    298:    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "ui", None)
    345:        codes[role] = factory.cmd_agent(root, "008", "review", role, None)
    355:    shots = root / ".sdlc" / "reports" / "shots" / NAME / "round-1"

### Call 19

Command:
    sed -n 195,240p tests/test_factory_ui.py; sed -n 285,300p tests/test_factory_ui.py; sed -n 320,350p tests/test_factory_ui.py
Exit: 0
Output:
        _touch(root, "web/page.html")
        _build_report(root, 1)
        # Both copy their fixture before either serves, as two reviewers started together may.
        together, copy = threading.Barrier(2, timeout=20), factory._fixture_copy

        def held(*args):
            served = copy(*args)
            together.wait()
            return served

        monkeypatch.setattr(factory, "_fixture_copy", held)
        codes: dict = {}

        def review(role: str) -> None:
            codes[role] = factory.cmd_agent(root, "008", "review", role, None)

        threads = [threading.Thread(target=review, args=(role,)) for role in ("ui", "ux")]
        for t in threads:
            t.start()
        for t in threads:

### Call 20

Command:
    sed -n 140,165p tests/test_factory_ui.py; grep -n "def _touch" -A6 tests/test_factory_ui.py tests/factory_helpers.py
Exit: 0
Output:
        }  # fmt: skip
        return factory._ui_table(table)[0]


    def test_shots_start_the_declared_server_shoot_each_page_and_stop_it(tmp_path) -> None:
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        ui = _ui(tmp_path)
        paths, record = factory.shots(root, folder, "round-1", ui, "ui")
        assert record["problem"] is None, record
        names = sorted(p.name for p in paths)
        assert names == ["drafts-1280x800.png", "drafts-390x844.png", "index-1280x800.png",
                         "index-390x844.png"]  # fmt: skip
    tests/factory_helpers.py:223:def _touch(root: Path, path: str) -> None:
    tests/factory_helpers.py-224-    (root / path).parent.mkdir(parents=True, exist_ok=True)
    tests/factory_helpers.py-225-    (root / path).write_text("x\n")
    tests/factory_helpers.py-226-
    tests/factory_helpers.py-227-
    tests/factory_helpers.py-228-def _report(root: Path, n: int, text: str) -> None:
    tests/factory_helpers.py-229-    """A builder report written as-is, evidence or not."""

### Call 21

Command:
    grep -n "cmd_agent, root, \"008\", \"land-review\"\|cmd_agent(root, \"008\", \"land-review\"\|\"008\", \"mend\"\|\"008\", \"land-mend\"" tests/*.py | head -12; grep -n "LAND_TASK_STEP =" -A8 plugins/factory/scripts/factory.py
Exit: 0
Output:
    tests/test_factory_agent.py:533:    code, out = _run(capsys, factory.cmd_agent, worktree, "008", "mend", "builder", None)
    tests/test_factory_agent.py:559:    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)
    tests/test_factory_agent.py:569:    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "security", None)
    tests/test_factory_agent.py:577:    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)
    tests/test_factory_agent.py:597:    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "approver", None)
    tests/test_factory_agent.py:624:    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", role, None)
    tests/test_factory_agent.py:688:    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "arbiter", None)
    tests/test_factory_agent.py:698:    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "arbiter", None)
    tests/test_factory_agent.py:718:        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", role, None)
    tests/test_factory_agent.py:741:    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
    tests/test_factory_agent.py:744:    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
    6114:LAND_TASK_STEP = {
    6115-    "resolve": "resolve", "train-resolve": "resolve", "land-fix": "fix", "land-review": "review",
    6116-    "land-arbitrate": "arbitrate", "land-mend": "mend", "land-checks": "recheck",
    6117-    "land-reask": "mend",
    6118-}  # fmt: skip
    6119-# The steps that pause a run for the person, each recorded with `AFTER:`, the step it paused at: a
    6120-# decision to answer, and an upgrade with the spec it owes. The board keeps a copy, pinned.
    6121-PAUSES = ("decide", "move", "upgrade", "spec")
    6122-# What moves a stopped run on, by its way: the record's `NEXT:` line, the command and a few words,

### Call 22

Command:
    sed -n 545,600p tests/test_factory_agent.py; grep -n "land-review\|land-checks\|land-fix" tests/test_factory_agent.py tests/test_land.py | head -12
Exit: 0
Output:
        assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
        (folder / "runs").mkdir()
        (folder / "runs" / "approver.sessions").write_text("s-a\n", encoding="utf-8")
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", "DECISION: READY\n\nFine.")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "approver", None)
        assert code == 0 and out["to"] == f".sdlc/work/{NAME}/decision.md", out
        argv = claude()[-1]["argv"]
        assert argv[-2:] == ["--resume", "s-a"] and "sdlc-factory:approver" in argv
    tests/test_factory_agent.py:1125:        ("land-fix", "builder", None, 1, "land"), ("land-review", "code", None, 1, "land"),
    tests/test_factory_agent.py:1145:    land = {"task": "land-review", "role": "code", "land": 1}
    tests/test_factory_agent.py:1146:    assert factory.purpose_of("land-review", "code", None, 1, 1, [land]) == "rerun"
    tests/test_factory_agent.py:1147:    assert factory.purpose_of("land-review", "code", None, 1, 2, [land]) == "land"
    tests/test_land.py:3768:    for task, role in (("land-review", "code"), ("land-arbitrate", "arbiter")):
    tests/test_land.py:3796:    for task, role in (("land-review", "code"), ("land-arbitrate", "arbiter")):
    tests/test_land.py:4471:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-fix", None, None)
    tests/test_land.py:4499:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-fix", None, None)
    tests/test_land.py:4522:    review = factory._land_task(tree, folder, "land-review", "code")
    tests/test_land.py:4560:    assert _run(capsys, factory.cmd_agent, tree, "001", "land-fix", None, None)[0] == 0
    tests/test_land.py:4694:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-fix", None, None)
    tests/test_land.py:4955:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-review", "behaviour", None)

### Call 23

Command:
    sed -n 3755,3800p tests/test_land.py; grep -n "^def _round\b\|^def _round(" -A15 tests/factory_helpers.py tests/test_factory_agent.py | head -25
Exit: 0
Output:
            refused = factory._land_task(tree, folder, task, role)
            assert isinstance(refused, str) and "no fork point between main and HEAD" in refused


    tests/factory_helpers.py:176:def _round(root: Path, n: int, **verdicts: str) -> None:
    tests/factory_helpers.py-177-    """Review round `n`, as the loop makes one: after the builder's report for that round."""
    tests/factory_helpers.py-178-    if not (root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md").exists():
    tests/factory_helpers.py-179-        _build_report(root, n)
    tests/factory_helpers.py-180-    for role in FULL:
    tests/factory_helpers.py-181-        verdict = verdicts.get(role, "PASS")
    tests/factory_helpers.py-182-        changes = (f"{role} fix {n}",) if verdict == "CHANGES" else ()
    tests/factory_helpers.py-183-        _review(root, n, role, f"VERDICT: {verdict}", *changes)
    tests/factory_helpers.py-184-
    tests/factory_helpers.py-185-
    tests/factory_helpers.py-186-# ---------------------------------------------------------------- start
    tests/factory_helpers.py-187-
    tests/factory_helpers.py-188-
    tests/factory_helpers.py-189-def _main_moves(root: Path, *names: str) -> None:
    tests/factory_helpers.py-190-    """A commit on `main` for each name, adding that file, then back on the change's branch."""
    tests/factory_helpers.py-191-    _git(root, "checkout", "-q", "main")

### Call 24

Command:
    grep -n "^DISAGREEING" -A3 tests/test_factory_agent.py; grep -n "^def _record_mend\|^def _record_land\|^def _task(" plugins/factory/scripts/factory.py; grep -n "^def claude\|def claude(" -B3 -A25 tests/conftest.py tests/factory_helpers.py | head -40
Exit: 0
Output:
    3611:def _record_mend(folder: Path, rnd: int, role: str) -> str | None:
    3706:def _record_land(
    6818:def _task(
    tests/conftest.py-312-
    tests/conftest.py-313-
    tests/conftest.py-314-@pytest.fixture
    tests/conftest.py:315:def claude(tmp_path: Path, monkeypatch):
    tests/conftest.py-316-    """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
    tests/conftest.py-317-    bin_dir = tmp_path / "claude-bin"
    tests/conftest.py-318-    bin_dir.mkdir()
    tests/conftest.py-319-    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    tests/conftest.py-320-    (bin_dir / "claude").chmod(0o755)
    tests/conftest.py-321-    log = tmp_path / "claude.jsonl"
    tests/conftest.py-322-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    tests/conftest.py-323-    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    tests/conftest.py-324-    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    tests/conftest.py-325-    monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
    tests/conftest.py-326-    monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
    tests/conftest.py-327-    monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
    tests/conftest.py-328-    return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 25

Command:
    sed -n "$(grep -n '^def _sdlc(' plugins/factory/scripts/factory.py | cut -d: -f1),+40p" plugins/factory/scripts/factory.py; sed -n 6818,6830p plugins/factory/scripts/factory.py; grep -n "def _slot_dir" plugins/factory/scripts/factory.py
Exit: 0
Output:
        `sdlc.py base` of this factory's own version, and `sdlc.py resolve` when `base` refuses on a
        conflict it can take on: so `base`'s and `resolve`'s rules (only the change's own branch
        moves; never a stash, a merge of the base or a force) stay in one implementation. Its `state`:
        `current`, `fast-forwarded`, `rebased` or `resolved`, each with the `undo`; `held` for a run
        that stopped part way, whose rounds were gated and reviewed on the base they had; or `refused`,
        with why, the worktree as `fresh` found it. A real conflict is aborted (`resolve --abort`),
    def _task(
        root: Path,
        folder: Path,
        state: dict,
        task: str,
        role: str,
        decided: str | None,
        revise: str | None = None,
        recheck: bool = False,
    ) -> tuple[str, Path | None, bool] | str:
        """The prompt a task sends, the file its reply goes to (for the spec draft `runs/spec-draft.md`,
        never `spec.md`, which waits for the person's yes), and whether the reply is added to that
        file: or why it can't run now.
    4764:def _slot_dir(root: Path) -> Path | None:

### Call 26

Command:
    uv run --quiet python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    t = p.read_text(encoding="utf-8")
    t = t.replace("    _on_main,\n    _round,\n", "    _on_main,\n    _round,\n", 1)
    t = t.replace("    _run,\n    factory,\n)", "    _run,\n    _touch,\n    factory,\n)", 1)
    t = t.replace('''    _on_main(root, f"[machine]\\nslots = 4\\n\\n{UI}")
        monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
        _build_report(root, 1)''', '''    _on_main(root, f"[machine]\\nslots = 4\\n\\n{UI}")
        monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
        _touch(root, "web/page.html")
        _build_report(root, 1)''', 1)
    p.write_text(t, encoding="utf-8", newline="\\n" if False else "\n")
    EOF
    grep -n "_touch" tests/test_machine.py; grep -n "def test_each_gate_asks_its_level" -A30 tests/*.py | head -40
Exit: 0
Output:
    tests/test_gate_queue.py-333-
    tests/test_gate_queue.py-334-    monkeypatch.setattr(factory, "machine_slots", slot)
    tests/test_gate_queue.py-335-    if how.startswith("land"):
    tests/test_gate_queue.py-336-        monkeypatch.setattr(factory, "land_round", lambda folder: 1)
    tests/test_gate_queue.py-337-        monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
    tests/test_gate_queue.py-338-        monkeypatch.setattr(factory, "_record_land", lambda *a: None)
    tests/test_gate_queue.py-339-    with pytest.raises(_Asked):
    tests/test_gate_queue.py-340-        if how == "check":
    tests/test_gate_queue.py-341-            factory.cmd_check(root, "008")
    tests/test_gate_queue.py-342-        else:
    tests/test_gate_queue.py-343-            factory.cmd_gate(root, "008", how.startswith("land"), build=how == "land-build")
    tests/test_gate_queue.py-344-    assert asked == [("gate", level)]
    tests/test_gate_queue.py-345-
    tests/test_gate_queue.py-346-
    tests/test_gate_queue.py-347-def _worktree(root: Path, name: str, front: str, held: str | None = None) -> None:
    tests/test_gate_queue.py-348-    """A change worktree `name`, its intent's frontmatter holding `front`, and `held` as its
    tests/test_gate_queue.py-349-    `runs/held.md`'s ids."""
    tests/test_gate_queue.py-350-    tree = root / ".claude" / "worktrees" / name
    tests/test_gate_queue.py-351-    _git(root, "worktree", "add", "-q", "-b", name, str(tree), "main")
    tests/test_gate_queue.py-352-    folder = tree / ".sdlc" / "work" / name

### Call 27

Command:
    uv run --group dev pytest -q tests/test_machine.py -n auto 2>&1 | tail -40
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 62%]
    ............................................                             [100%]
    116 passed in 4.84s

### Call 28

Command:
    grep -n "taken, free = _take_place(fds, queue, token, slots, jobs, held > 0)\|env\[SDLC_CPUS\] = str(cpus)\|\"ui-agent\" if shooting else \"agent\"" plugins/factory/scripts/factory.py
Exit: 0
Output:
    5235:            taken, free = _take_place(fds, queue, token, slots, jobs, held > 0)
    5423:        env[SDLC_CPUS] = str(cpus)
    7584:                root, cfg["machine"], folder.name, "ui-agent" if shooting else "agent", level
    7971:        env[SDLC_CPUS] = str(cpus)

### Call 29

Command:
    F=plugins/factory/scripts/factory.py && cp $F /tmp/factory355.bak && uv run --quiet python - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); t = p.read_text(encoding="utf-8")
    t = t.replace("_take_place(fds, queue, token, slots, jobs, held > 0)", "_take_place(fds, queue, token, slots, jobs, False)")
    t = t.replace('        env[SDLC_CPUS] = str(cpus)\n    try:\n        done = subprocess.run(\n            [*argv, str(path)', '        pass\n    try:\n        done = subprocess.run(\n            [*argv, str(path)')
    t = t.replace('"ui-agent" if shooting else "agent", level', '"agent", level')
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "starts_past_a_gate or acceptance_checks_are_told or ui_review_holds" 2>&1 | grep -E "passed|failed|FAILED"; cp /tmp/factory355.bak $F && git diff --stat -- $F | tail -1
Exit: 0
Output:
    FAILED tests/test_machine.py::test_a_ui_review_holds_two_slots_before_its_screenshots
    FAILED tests/test_machine.py::test_a_check_inside_an_agent_starts_past_a_gate_that_cannot
    FAILED tests/test_machine.py::test_the_acceptance_checks_are_told_their_share
    3 failed, 113 deselected in 1.38s
     1 file changed, 465 insertions(+), 199 deletions(-)

### Call 30

Command:
    cmp /tmp/factory355.bak plugins/factory/scripts/factory.py && echo same; sed -n 295,340p plugins/factory/README.md; sed -n 752,770p plugins/factory/README.md
Exit: 0
Output:
      uv run --quiet --script <factory>/scripts/factory.py urgent <NNN>
    rounds = 2                                 # each when the full depth has it; set, it is used as
                                               # written at either tier

    mode = "auto"                              # the permission mode agent sessions run in, read from
                                               # the base branch; one of acceptEdits, auto,
                                               # bypassPermissions, manual, dontAsk, plan
    [machine]                                  # the machine's budget, read from the base branch
    # slots = 10                               # the pool every heavy step takes its weight from:
                                               # unset, the usable cores; each step gets
                                               # cores * weight / slots in SDLC_CPUS
    # gate_jobs = 1                            # deprecated: the most gates at once inside the pool,
                                               # still read, a top-level key above [machine]

    [park]                                     # a host resource the check waits on, read from the
                                               # base branch
    # exit = 75                                # the check's exit code meaning busy: unset, nothing
                                               # parks; 75 (EX_TEMPFAIL) is the one to use; 2-255,
                                               # since 0 is a pass and 1 any red check
    deadline = 60                              # minutes a park may last, from its first busy

### Call 31

Command:
    uv run --quiet python - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md"); t = p.read_text(encoding="utf-8")
    reps = [
    ("""  (one gate at a time by default); a `precheck` or `accept` the same; an agent session one slot
      (a UI reviewer two, its screenshots included), held for its whole session. The weights are the
      plugin's; no key sets one.""",
    """  (one gate at a time by default); a `precheck` or `accept` the same; an agent session one slot
      (a UI reviewer two, its screenshots included), held for its whole session. The weights are the
      plugin's; no key sets one. A gate holds one of the pool's first `gate_jobs` slots, its turn, and
      takes the rest of its weight from any slot, so one gate more than `gate_jobs` waits, and an agent
      left anywhere in the pool never holds a gate back from the rest of it."""),
    ("""  step waits at most `SLOT_WAIT` (an hour): past it, a gate parks the change on `gate slot`
      (below), a `check` exits 1, an agent reports a problem naming the machine's slots, and a
      `precheck` or `accept` refuses; none records anything.""",
    """  step waits at most `SLOT_WAIT` (an hour): past it, a build round's gate records no attempt and
      parks the change on `gate slot` (below), and a landing's gate stops the train; a `check` exits
      1, an agent reports a problem naming the machine's slots, and a `precheck` or `accept` refuses,
      these three recording nothing."""),
    ("""could take none of them claims nothing, so no step waits behind one that couldn't start. Within a level, the
      change more open changes wait on (by `depends_on:` or a hold) goes first, then whoever has waited
      longest. A `normal` gate that has waited 30 minutes counts as `urgent`, ahead of fresher build
      gates however many changes wait on them, and still behind every landing's gate. Nothing pre-empts a gate already running, a gate gone (its ticket's lock free) is
      skipped and cleared, and memory pressure holds the head of the line as it holds any gate; a
      step behind the head that finds a slot of its own free reads memory too, and waits on memory,
      not on a slot, while the machine reports pressure. A
      waiting gate prints its place after its waiting line, and again when the place or the level
      changes:""",
    """could take none of them claims nothing, so no step waits behind one that couldn't start. Within
      a level, the change more open changes wait on (by `depends_on:` or a hold) goes first, then
      whoever has waited longest. A `normal` step that has waited 30 minutes counts as `urgent`, ahead
      of fresher `normal` steps however many changes wait on them, and still behind every landing's
      step. Nothing pre-empts a step already running, a step gone (its ticket's lock free) is skipped
      and cleared, and memory pressure holds the head of the line as it holds any step; a step behind
      the head that finds a slot of its own free reads memory too, and waits on memory, not on a
      slot, while the machine reports pressure. A waiting step prints its place after its waiting
      line, and again when the place or the level changes:"""),
    ("""  To put a change's gates ahead of the other build rounds', run this""",
    """  To put a change's waiting steps (its gates and agent sessions) ahead of other changes' `normal`
      ones, run this"""),
    ("""[machine]                                  # the machine's budget, read from the base branch
    # slots = 10                               # the pool every heavy step takes its weight from:
                                               # unset, the usable cores; each step gets
                                               # cores * weight / slots in SDLC_CPUS
    # gate_jobs = 1                            # deprecated: the most gates at once inside the pool,
                                               # still read, a top-level key above [machine]
    """,
    """# gate_jobs = 1                            # deprecated: the most gates at once inside the pool,
                                               # still read, a top-level key, kept above [machine]
    [machine]                                  # the machine's budget, read from the base branch
    # slots = 10                               # the pool every heavy step takes its weight from:
                                               # unset, the usable cores; each step gets
                                               # cores * weight / slots in SDLC_CPUS
    """),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:60]
        t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    grep -n "waiting for an agent slot\|agent slot (" plugins/factory/README.md docs/REFERENCE.md; sed -n 336,346p plugins/factory/README.md
Exit: 0
Output:
    plugins/factory/README.md:335:  line, and again when the place or the level changes: `NNN-slug: place 2 in line for an agent slot (normal; 1 open changes wait on it; waited
      40s)`. `sdlc.py status` lists the line under `Gate queue`, each step's kind and weight with it,
      and the board shows it as a strip.
      To put a change's waiting steps (its gates and agent sessions) ahead of other changes' `normal`
      ones, run this from a terminal in the repo
      (its main checkout or the change's worktree), and the same with `--clear` added to take the mark
      away:

      ```bash
      uv run --quiet --script <factory>/scripts/factory.py urgent <NNN>
      ```

### Call 32

Command:
    uv run --quiet python - <<'EOF'
    from pathlib import Path
    import textwrap
    p = Path("plugins/factory/README.md"); lines = p.read_text(encoding="utf-8").split("\n")
    # lines are 0-indexed; file lines 300..319 (bullet tail) and 320..341 (queue bullet up to "away:")
    def flow(first_prefix, text):
        return textwrap.wrap(text, width=100, initial_indent=first_prefix, subsequent_indent="  ",
                             break_long_words=False, break_on_hyphens=False)
    a_start = 299  # file line 300
    a_end = 319    # file line 319 inclusive -> index 318
    head = lines[:a_start]
    # the first bullet: find its start (line beginning "- **") above a_start
    s = a_start
    while not lines[s].startswith("- **"):
        s -= 1
    e = 340  # file line 341 inclusive, index 340
    block1 = " ".join(l.strip() for l in lines[s:319])
    block2 = " ".join(l.strip() for l in lines[319:e + 1])
    block1 = block1.replace("printing `NNN-slug: waiting for 7 gate slots (9 of 10 in use)`,",
      "printing `NNN-slug: waiting for 7 gate slots (9 of 10 in use)` (an agent names its own room "
      "first: `waiting for an agent slot (4 of the 4 slots agents may hold in use; 4 of 10 in the "
      "pool)`),")
    block2 = block2.replace("strip. To put", "strip.\x00To put")
    b2a, b2b = block2.split("\x00")
    out = lines[:s] + flow("", block1) + flow("", b2a) + flow("  ", b2b) + lines[e + 1:]
    p.write_text("\n".join(out), encoding="utf-8", newline="\n")
    EOF
    git diff -U0 plugins/factory/README.md | sed -n 1,140p
Exit: 0
Output:
    -read from the base branch's copy of the file, never a change's own, so a change can't widen what
    -its agents may do unasked, give its own park a longer deadline, turn its own records' redaction
    +`mode`, `gate_jobs`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[land]`, `[autopilot]` and
    +`[ui]` are read from the base branch's copy of the file, never a change's own, so a change can't
    +widen what its agents may do unasked, give its own steps more of the machine, give its own park a
    +longer deadline, turn its own records' redaction
    @@ -983,4 +1006,4 @@ and never under autopilot, `_run_setup()`, and `shots`, which starts `[ui] serve
    -`[ui] shoot` for a UI reviewer's screenshots, `shots()`), each gate holding one of `gate_jobs`
    -slots, an OS lock on `sdlc-factory-gate-<k>.lock` in the git common dir that the OS frees
    -however the gate ends, and that `sdlc.py gate`, the gate run by hand, takes too, through pinned
    -copies; the change brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and
    +`[ui] shoot` for a UI reviewer's screenshots, `shots()`), each heavy step holding its weight of
    +`[machine] slots` (`machine_slots()`), OS locks on `sdlc-factory-gate-<k>.lock` in the git common
    +dir that the OS frees however the step ends, and that `sdlc.py gate`, the gate run by hand, takes
    +too, through pinned copies; the change brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and
    @@ -1035,2 +1058,2 @@ setup, the UI server, the screenshot command, and `claude`) gets its environment
    -`child_env()`: this one without the loops' markers, and with `SDLC_CPUS` for the check, the build
    -and `claude` alone. It starts from `host_env()`, which leaves out the plugin's own virtual
    +`child_env()`: this one without the loops' markers or an agent's `SDLC_MACHINE_HELD`, and with
    +`SDLC_CPUS` for the check, the build and `claude` alone. It starts from `host_env()`, which leaves out the plugin's own virtual

### Call 33

Command:
    grep -rn "gates' worth\|gates' range\|first .gate_jobs\|gate's range\|lowest slots\|beyond the gates" docs/ AGENTS.md plugins/factory/README.md scripts/sdlc.py plugins/factory/scripts/*.py .sdlc/work/355-machine-budget/plan.md | head; grep -n "urgent\|30 minutes" docs/REFERENCE.md | head
Exit: 0
Output:
    docs/REFERENCE.md:1991:as `command=`, both on `Sdlc-Totals`, and neither is a stop. Each stop beyond the gates and
    plugins/factory/README.md:300:  sets one. A gate holds one of the pool's first `gate_jobs` slots, its turn, and takes the rest of
    plugins/factory/scripts/factory.py:392:# on the slot, a check exits 1. Two gates' worth, so a wait behind one full gate never parks.
    plugins/factory/scripts/factory.py:4887:    """The gates' turns (355 R2): the first `gate_jobs` slots, one of which every gate holds, so
    996:30 minutes, and adds the attempt to `.sdlc/work/NNN-slug/build/gate.md` in the factory's gate
    1024:gate slots (9 of 10 in use), up to 30 minutes`, and its wait is not in its `Seconds:`; when its
    1025:weight doesn't come free in 30 minutes it refuses with `no 7 gate slots came free in 30 minutes
    1028:for memory (the machine reports memory pressure), up to 30 minutes` once, on the same 30-minute
    1030:of memory for 30 minutes: nothing was judged, run it again`, exits 1, and leaves the record as it

### Call 34

Command:
    grep -n "machine's share" docs/REFERENCE.md | head -3; sed -n "$(grep -n '^### The machine.s share\|^## The machine.s share' docs/REFERENCE.md | head -1 | cut -d: -f1),+40p" docs/REFERENCE.md; grep -n "slot_range\|agents' room\|lock range\|take_plan" plan.md .sdlc/work/355-machine-budget/plan.md 2>/dev/null | head
Exit: 0
Output:
    cargo build --jobs "${SDLC_CPUS:-0}"      # or a tool's own --jobs, -j or -n
    ```

    So the steps holding the pool fill the machine once, not once each. Before a factory step takes
    its free slots it also reads the machine's memory pressure (macOS's kernel pressure level of
    warn or worse, Linux's PSI `some avg10` of 10 or more, else `MemAvailable` under a tenth of
    `MemTotal`, Windows' memory load of 90% or more): while the machine reports pressure it lets the
    slots go, prints `NNN-slug: waiting for memory (the machine reports memory pressure)` once, and
    reads again every 5 seconds. A step behind the head of the gate queue that finds a slot of its own
    free reads it too, and waits on memory rather than on a slot. The slot wait and the memory wait share one clock, at most
    `SLOT_WAIT` (an hour): past it a build round's gate parks the change on `memory` (held by `other
    processes`), a landing's gate stops the train naming memory, and `factory.py check` exits 1 with
    `no memory came free in …`. A platform with no reading, or a reading that fails, never waits.
    18:  warnings), `step_weight()`, `slot_range()`, `take_plan()` (pure: which free slots a ticket takes,
    28:  `slot_range()`, `take_plan()`, `MACHINE_HELD`.
    31:  `factory_records.take_plan()`; `_hand_slot()` takes a gate's weight; `gate_queue()` adds
    47:   `_machine()`, `step_weight()`, `slot_range()`; `load_config()` puts `cfg["machine"]` beside
    50:   Ticket fields; `take_plan()`; `machine_slots()` replacing `gate_slot()`; `_gate_step()` and
    65:free slot, `take_plan()` walks the live tickets ahead in `queue_order()`, each claiming from the
    84:  reviewers no longer fit a 10-core machine's default agents' room of 4.

### Call 35

Command:
    sed -n 60,100p .sdlc/work/355-machine-budget/plan.md; cat .sdlc/work/355-machine-budget/notes.md
Exit: 0
Output:
    ## Tests

    - R1: `test_machine_slots_default_to_the_usable_cores`, `test_machine_slots_are_read_from_the_base_branch`, `test_a_bad_machine_slots_warns_and_keeps_the_default` (test_machine.py).
    - R2: `test_gate_jobs_still_bounds_the_gates_at_once`, `test_gate_jobs_has_a_deprecation_entry`.
    - R3: `test_step_weights_are_the_plugins`.
    - R4: `test_each_kind_of_step_waits_for_its_weight` (parametrized: gate, check, accept, precheck, agent).
    - R5: `test_a_heavy_step_is_not_starved_by_light_ones`, `test_a_step_does_not_wait_behind_one_that_cannot_start`; `test_a_freed_slot_goes_to_the_landing_first` still passes.
    - R6: `test_agents_never_fill_the_room_a_check_needs`.
    - R7: `test_a_check_inside_an_agent_counts_the_agents_hold`, `test_no_host_command_sees_the_agents_hold`.
    - R8: `test_an_agent_past_the_wait_leaves_the_folder_as_it_was`, `test_an_accept_past_the_wait_records_nothing`; the park tests still pass.
    - R9: `test_an_agents_wait_is_not_in_its_time`, `test_a_prechecks_wait_is_not_in_its_ready_wait`.
    - R10: `test_memory_pressure_holds_every_kind` (parametrized).
    - R11: `test_each_step_is_told_its_share`, `test_the_share_copies_are_the_factorys`.
    - R12: `test_agents_that_run_commands_are_asked_to_keep_their_share`.
    - R13: `test_a_ticket_without_a_weight_reads_as_one_gate_slot`, `test_a_ticket_with_a_bad_weight_is_refused`, `test_the_queue_copies_are_the_factorys` (extended).
    # Notes

    - [ ] `tests/test_modules.py`'s comment above `SHARED_CHILDREN` still says the check, the build and `claude` take "the share of `gate_jobs`"; it is now a step's share of `[machine] slots`. A comment only: the test it describes is unchanged
    - [ ] Agent sessions hold their slot for the whole session, so the default agents' room is small (4 on a 10-core machine): a landing round's five reviewers no longer all start at once there. Worth measuring after a few runs whether sessions

### Call 36

Command:
    uv run --quiet python - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/355-machine-budget/plan.md"); t = p.read_text(encoding="utf-8")
    old = """- `tests/test_round_tests.py`'s `_resolve_trunk` cap rose"""
    new = """- Round 1: a gate no longer locks only `[0, gate_jobs × gate_weight)`, which let one agent left on
      the lowest slot of its room hold a gate back with the pool nearly free. Each gate holds one of the
      first `gate_jobs` slots, its turn (`gate_turns()`), and takes the rest of its weight from any
      slot, non-turn slots first (`slot_pick()`), so `gate_jobs` still bounds the gates at once and a
      gate or an accept may lock any slot, as the spec's Design says. A gate with no turn free claims
      nothing ahead of others. An agent's waiting line names its own room's use before the pool's.
      New tests: `test_one_agent_on_the_lowest_agent_slot_never_holds_a_gate_back`,
      `test_gate_jobs_gates_fit_and_one_more_waits`; for the review's test gaps,
      `test_sessions_outside_a_change_wait_for_their_weight` and `..._are_told_their_share` (autopilot's
      planner, a seed's spec-writer), `test_a_ui_review_holds_two_slots_before_its_screenshots`,
      `test_an_agent_past_the_wait_leaves_the_folder_as_it_was` over build, land-review and mend,
      `test_an_agent_past_a_memory_wait_names_the_memory`,
      `test_a_check_inside_an_agent_starts_past_a_gate_that_cannot`,
      `test_the_acceptance_checks_are_told_their_share`, `test_each_heavy_step_asks_its_level`; and an
      autouse `no_machine_hold` fixture in `tests/conftest.py`.
    - `tests/test_round_tests.py`'s `_resolve_trunk` cap rose"""
    assert t.count(old) == 1
    t = t.replace(old, new)
    old2 = """How slots are taken: a pool of `slots` lock files (the same names). A gate may lock slots
    `[0, gate_jobs × gate_weight)`, so `gate_jobs` gates fit and one more never does (R2); an accept
    any slot;"""
    new2 = """How slots are taken: a pool of `slots` lock files (the same names). A gate holds one of the first
    `gate_jobs` slots, its turn, and the rest of its weight from any slot, so `gate_jobs` gates fit and
    one more never does (R2); an accept any slot;"""
    assert t.count(old2) == 1
    t = t.replace(old2, new2)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 37

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    E501 Line too long (101 > 100)
       --> tests/test_machine.py:432:101
        |
    430 |     for name in ("_record_land", "_record_mend"):
    431 |         real = getattr(factory, name)
    432 |         monkeypatch.setattr(factory, name, lambda *a, _n=name, _r=real: records.append(_n) or _r(*a))
        |                                                                                                     ^
    433 |     before = _files(folder)
    434 |     with ExitStack() as stack:
        |

    Found 1 error.

### Call 38

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    B008 Do not perform function call `getattr` in argument defaults; instead, perform the call within the function, or read the default from a module-level singleton variable
       --> tests/test_machine.py:431:38
        |
    429 |     )
    430 |     for name in ("_record_land", "_record_mend"):
    431 |         spy = lambda *a, _n=name, _r=getattr(factory, name): records.append(_n) or _r(*a)  # noqa: E731
        |                                      ^^^^^^^^^^^^^^^^^^^^^^
    432 |         monkeypatch.setattr(factory, name, spy)
    433 |     before = _files(folder)
        |

    Found 1 error.

### Call 39

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    415 files already formatted

### Call 40

Command:
    SDLC_MACHINE_HELD=1 uv run --group dev pytest -q -n auto tests/test_factory_park.py::test_a_memory_wait_past_its_bound_parks_on_memory tests/test_factory_gate.py::test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1 tests/test_factory_gate.py::test_two_checks_with_one_slot_run_one_after_the_other tests/test_gate_queue.py::test_a_check_waits_for_a_gates_slot
Exit: 5
Output:
    bringing up nodes...
    bringing up nodes...


    no tests ran in 0.84s

### Call 41

Command:
    grep -ln "def test_a_memory_wait_past_its_bound_parks_on_memory\|def test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1\|def test_two_checks_with_one_slot_run_one_after_the_other\|def test_a_check_waits_for_a_gates_slot" tests/*.py; grep -n "def test_a_memory_wait_past_its_bound_parks_on_memory\|def test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1\|def test_two_checks_with_one_slot_run_one_after_the_other\|def test_a_check_waits_for_a_gates_slot" tests/*.py
Exit: 0
Output:
    tests/test_factory_gate.py
    tests/test_factory_park.py
    tests/test_factory_gate.py:1018:def test_two_checks_with_one_slot_run_one_after_the_other(tmp_path) -> None:
    tests/test_factory_gate.py:1047:def test_a_check_waits_for_a_gates_slot(tmp_path) -> None:
    tests/test_factory_park.py:405:def test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1(tmp_path, capfd, monkeypatch) -> None:
    tests/test_factory_park.py:585:def test_a_memory_wait_past_its_bound_parks_on_memory(tmp_path, capfd, monkeypatch) -> None:

### Call 42

Command:
    SDLC_MACHINE_HELD=1 uv run --group dev pytest -q -n auto tests/test_factory_park.py::test_a_memory_wait_past_its_bound_parks_on_memory tests/test_factory_park.py::test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1 tests/test_factory_gate.py::test_two_checks_with_one_slot_run_one_after_the_other tests/test_factory_gate.py::test_a_check_waits_for_a_gates_slot
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 3.70s

### Call 43

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 355
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/355-machine-budget/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 44

Command:
    git log --oneline -1 && git status --short | wc -l
Exit: 0
Output:
    d9f37a6a Close 354-evidence-redact-host-patterns
          36

