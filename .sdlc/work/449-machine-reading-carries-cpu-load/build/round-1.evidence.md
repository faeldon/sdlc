# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 58125907-33a0-474b-8d1c-113bf3f960bb
Task: build

### Call 1

Command:
    ls .sdlc/work/449-machine-reading-carries-cpu-load && cat .sdlc/work/449-machine-reading-carries-cpu-load/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    449-machine-reading-carries-cpu-load: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 2

Command:
    git status --short && git log --oneline -3
Exit: 0
Output:
    ?? .sdlc/work/449-machine-reading-carries-cpu-load/
    324a348e File 2026-12-18-19
    4689c952 File 2026-12-18-18
    c434d591 File 2026-12-18-17

### Call 3

Command:
    grep -n "_read_memory\|def _read_cpu\|def usable_cores\|MACHINE_READING\|SDLC_NO_CPU_READING\|def _record_write" plugins/factory/scripts/factory.py | head -50; grep -n "read_reading\|def read_hold" -A0 scripts/factory_records.py scripts/sdlc.py scripts/board.py; grep -n "machineLine" scripts/board.html
Exit: 0
Output:
    5819:# is kept in `MACHINE_READING` (R5), and a step that waited appends its wait to its change's
    5826:MACHINE_READING = "sdlc-factory-machine-reading.json"
    5874:def _record_write(path: Path, text: str, append: bool = False) -> None:
    5915:# The raw reading `_short_of_memory()` made last (True, False or None), for `MACHINE_READING`; a
    5920:def _read_memory(where: Path) -> bool:
    5921:    """`_short_of_memory()`, with its reading kept in `MACHINE_READING` (359 R5)."""
    5926:        _record_write(where / MACHINE_READING, json.dumps({"pressure": pressure, "at": _utc_now()}))
    6428:            if (taken is not None or mine) and _read_memory(where):
    6542:def _read_cpu() -> dict | None:
    6618:def usable_cores() -> int:
    6799:NO_CPU_READING = "SDLC_NO_CPU_READING"
    scripts/factory_records.py:2245:def read_hold(text: str) -> dict | None:
    scripts/factory_records.py:2282:def read_reading(text: str) -> dict | None:
    scripts/sdlc.py:4477:    (`factory_records.read_reading()`), or None; and `rules`, the note for a `claude` newer than
    scripts/sdlc.py:4504:        out["reading"] = records.read_reading(
    755:function machineLine(m) {
    772:  const line = m && (m.used || waiting) ? machineLine(m) : null;

### Call 4

Command:
    grep -n "def cpu_reading" -A40 plugins/factory/scripts/factory.py | head -60; sed -n 6790,6815p plugins/factory/scripts/factory.py; grep -n "_read_memory\|_READING\b\|_READING\[" plugins/factory/scripts/factory.py tests/*.py | head -40
Exit: 0
Output:
    tests/conftest.py:163:    return [s for s in _scripts_that_read_memory() if hasattr(s, "COMMAND_SLOTS_FROM")]
    tests/conftest.py:178:def _scripts_that_read_memory() -> list[ModuleType]:
    tests/conftest.py:193:    gives no reading, and `SDLC_NO_MEMORY_READING=1` (the scripts' `NO_MEMORY_READING`) turns it off
    tests/conftest.py:197:        monkeypatch.delenv("SDLC_NO_MEMORY_READING", raising=False)
    tests/conftest.py:199:    monkeypatch.setenv("SDLC_NO_MEMORY_READING", "1")
    tests/conftest.py:200:    for script in _scripts_that_read_memory():
    tests/conftest.py:206:    """A step in a test never reads this machine's CPU (366 R15): `SDLC_NO_CPU_READING=1` (the
    tests/conftest.py:207:    factory's `NO_CPU_READING`) makes `cpu_reading()` give none, in this process and every child,
    tests/conftest.py:211:        monkeypatch.delenv("SDLC_NO_CPU_READING", raising=False)
    tests/conftest.py:213:    monkeypatch.setenv("SDLC_NO_CPU_READING", "1")
    tests/in_process.py:64:    "_READING": "cleared by `_read_memory()` before each memory reading it keeps",
    tests/test_factory_gate.py:1320:    """239: with `SDLC_NO_MEMORY_READING=1`, the suite's own switch, the reading is None even where
    tests/test_factory_gate.py:1327:    monkeypatch.delenv(factory.NO_MEMORY_READING, raising=False)
    tests/test_factory_gate.py:1329:    monkeypatch.setenv(factory.NO_MEMORY_READING, "0")
    tests/test_factory_gate.py:1331:    monkeypatch.setenv(factory.NO_MEMORY_READING, "1")
    tests/test_factory_gate.py:1353:    assert os.environ.get(factory.NO_MEMORY_READING) == "1"
    tests/test_factory_gate.py:1364:    unset = {k: v for k, v in os.environ.items() if k != factory.NO_MEMORY_READING}
    tests/test_gate_queue.py:825:    assert factory.MACHINE_READING in names and "machine-waits.jsonl" in names
    tests/test_hand_gate.py:1238:             "NO_MEMORY_READING")  # fmt: skip
    tests/test_hand_gate.py:1255:    """239: the hand gate's copy reads nothing while `SDLC_NO_MEMORY_READING` is `1`, as the

### Call 5

Command:
    sed -n 4465,4530p scripts/sdlc.py; grep -n "■ Machine\|Machine\b.*reading\|\"reading\"\]\|reading\.get\|\[\"reading\"\]" scripts/sdlc.py | head; sed -n 745,790p scripts/board.html
Exit: 0
Output:
      const waiting = Boolean(q && q.length);
      const line = m && (m.used || waiting) ? machineLine(m) : null;
      if (!waiting && !line) return null;
      return h("div", { class: "queue-strip" }, line,
        waiting ? h("strong", {}, `gate queue: ${q.length}`) : null,
        ...(q || []).map((g, i) => h("span", {},
          `${i + 1}. ${g.change} · ${g.kind} (${plural(g.weight, "slot")}) · ${g.level} · ${plural(g.dependents, "change")} waiting on it · waited ${dur(g.waited)} · ${CAUSE_WORDS[g.cause] || CAUSE_WORDS.unknown}`)));
    }

    // The person's open instructions about the queue (434 R9), from `st.instructions` alone: each
    // line's id, words, what it names, its condition and any pointer. Every node by h().
    function instructionsBand(lines) {
      if (!lines || !lines.length) return null;
      return h("div", { class: "queue-strip" }, h("strong", {}, `your instructions: ${lines.length}`),
        ...lines.map((i) => h("span", {},
          `${i.id} · ${i.words} · names ${i.names.join(", ")} · until ${i.until}${(i.points || []).map((p) => ` → ${p}`).join("")}${i.stale ? " · stale" : ""}`)));
    }

    let last = "";
    let lastBand = "";

### Call 6

Command:
    sed -n 13665,13700p scripts/sdlc.py; grep -n "read_reading\|MACHINE_READING\|machineLine\|\"pressure\"" tests/*.py | head -40
Exit: 75
Output:
    449-machine-reading-carries-cpu-load: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 7

Command:
    sed -n 13665,13700p scripts/sdlc.py; grep -n "read_reading\|MACHINE_READING\|machineLine\|\"pressure\"" tests/*.py | head -40
Exit: 75
Output:
    449-machine-reading-carries-cpu-load: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 8

Command:
    grep -n "read_reading\|MACHINE_READING\|machineLine\|\"pressure\"\|■ Machine" tests/*.py | head -50
Exit: 75
Output:
    449-machine-reading-carries-cpu-load: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 9

Command:
    grep -n "read_reading\|MACHINE_READING\|machineLine\|\"pressure\"\|■ Machine" tests/*.py | head -50
Exit: 0
Output:
    tests/test_board.py:4625:    assert got["reading"]["pressure"] is None and got["reading"]["at"], got
    tests/test_board.py:4712:    assert re.search(r"function machineLine\(m\) \{", script)
    tests/test_factory_gate.py:1280:@pytest.mark.parametrize(("system", "text", "pressure"), PRESSURE_SAMPLES)
    tests/test_gate_queue.py:825:    assert factory.MACHINE_READING in names and "machine-waits.jsonl" in names
    tests/test_gate_queue.py:953:    line = re.search(r"function machineLine\(m\) \{(.*?)\n\}", page, re.S).group(1)
    tests/test_gate_queue.py:967:    [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
    tests/test_gate_queue.py:969:    assert line == (f"■ Machine: 3 of {slots} slots in use (gate 2, agent 1); "
    tests/test_gate_queue.py:987:    [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
    tests/test_gate_queue.py:991:    strip = line.removeprefix("■ Machine: ") + " · memory: no pressure at …"
    tests/test_gate_queue.py:1038:    at = lines.index("■ Machine")
    tests/test_gate_queue.py:1046:    [at] = [i for i, ln in enumerate(lines) if ln.startswith("■ Machine:")]
    tests/test_machine.py:1131:    """359 R5: each memory reading `machine_slots()` makes is kept in `MACHINE_READING`: the
    tests/test_machine.py:1142:    data = json.loads((_common(root) / factory.MACHINE_READING).read_text(encoding="utf-8"))
    tests/test_machine.py:1143:    assert data["pressure"] is kept
    tests/test_modules.py:1909:    machine = {"HOLD_NAME", "HOLD_LOCK", "HOLD_GLOB", "MACHINE_READING", "MACHINE_WAITS",

### Call 10

Command:
    grep -n "shutil.which(\"node\")\|\"node\"\|def _run_js\|def _node" tests/test_board.py | head; grep -n "machine-reading\|MACHINE_READING\|memory reading\|last memory" docs/REFERENCE.md plugins/factory/README.md plugins/factory/MACHINE.md | head -20
Exit: 0
Output:
    2319:        ["node", "-e", program],
    2328:def _nodes(tree, tag: str | None = None) -> list[dict]:
    2347:    not shutil.which("node"), reason="needs node to run the page's script"
    3032:        ["node", "-e", program],
    plugins/factory/README.md:469:  and its lock, held as a ticket's is) until it ends, and each memory reading is kept in
    plugins/factory/README.md:470:  `sdlc-factory-machine-reading.json`, both in the git common dir: the board's strip shows from
    plugins/factory/MACHINE.md:47:   lets the slots go again and waits. A machine that gives no memory reading never waits here.
    plugins/factory/MACHINE.md:109:- `memory: …` is the last memory reading a waiting step took, and when it was taken. Before the
    plugins/factory/MACHINE.md:110:  first reading it says `no memory reading yet`.

### Call 11

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "carries_the_cpu_reading or holds_no_cpu_figures" -p no:randomly
Exit: 1
Output:
        def test_a_memory_reading_carries_the_cpu_reading(tmp_path, monkeypatch, stalled) -> None:
            """449: with a CPU reading, the kept reading holds, beside `pressure` and `at`, the 1-minute
            load, the usable cores and whether PSI said stalled, as the factory read them."""
            root = _repo(tmp_path)
            monkeypatch.setattr(factory, "memory_pressure", lambda: False)
            monkeypatch.setattr(factory, "cpu_reading", lambda: {"load": 11.7, "stalled": stalled})
            monkeypatch.setattr(factory, "usable_cores", lambda: 10)
            with factory.machine_slots(root, factory.machine_of(4), "008-x", "agent"):
                pass
            data = json.loads((_common(root) / factory.MACHINE_READING).read_text(encoding="utf-8"))
    >       assert {k: data[k] for k in ("pressure", "load", "cores", "stalled")} == {
                       ^^^^^^^
                "pressure": False, "load": 11.7, "cores": 10, "stalled": stalled}  # fmt: skip
    E       KeyError: 'load'

    tests/test_machine.py:1158: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_memory_reading_carries_the_cpu_reading[False]
    FAILED tests/test_machine.py::test_a_memory_reading_carries_the_cpu_reading[True]
    2 failed, 3 passed, 398 deselected in 1.38s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "carries_the_cpu_reading or holds_no_cpu_figures or each_memory_reading_is_kept" -p no:randomly
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 395 deselected in 0.77s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py -k "cpu_figures_when_well_formed" -p no:randomly
Exit: 1
Output:
    E
    E         Omitting 2 identical items, use -vv to show
    E         Right contains 3 more items:
    E         {'cores': 10, 'load': 11.7, 'stalled': None}
    E         Use -v to get more diff

    tests/test_gate_queue.py:1040: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_cpu_figures_when_well_formed[written0-got0]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_cpu_figures_when_well_formed[written1-got1]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_cpu_figures_when_well_formed[written2-got2]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_cpu_figures_when_well_formed[written3-got3]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_cpu_figures_when_well_formed[written4-got4]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_cpu_figures_when_well_formed[written5-got5]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_cpu_figures_when_well_formed[written6-got6]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_cpu_figures_when_well_formed[written7-got7]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_cpu_figures_when_well_formed[written8-got8]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_cpu_figures_when_well_formed[written9-got9]
    FAILED tests/test_gate_queue.py::test_the_reading_gives_its_cpu_figures_when_well_formed[written10-got10]
    11 failed, 65 deselected in 0.30s

### Call 14

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py -k "cpu_figures_when_well_formed" -p no:randomly
Exit: 0
Output:
    ...........                                                              [100%]
    11 passed, 65 deselected in 0.21s

### Call 15

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py -k "cpu_reading_beside_the_slots" -p no:randomly
Exit: 1
Output:
            finally:
                for fd in fds:
                    os.close(fd)
            assert got == records.read_reading(json.dumps(reading)), got
            [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
            slots = sdlc.machine_use(root)["slots"]
    >       assert line == (f"■ Machine: 3 of {slots} slots in use (gate 2, agent 1); "
                            f"slots by measured fit 2, by fixed weight 1{said}"), line  # fmt: skip
    E       AssertionError: ■ Machine: 3 of 10 slots in use (gate 2, agent 1); slots by measured fit 2, by fixed weight 1
    E       assert '■ Machine: 3...ixed weight 1' == '■ Machine: 3....0/8, stalled'
    E
    E         Skipping 82 identical leading characters in diff, use -v to show
    E         - ed weight 1 · cpu 3.0/8, stalled
    E         + ed weight 1

    <path-to-clone>/.claude/worktrees/449-machine-reading-carries-cpu-load/tests/test_gate_queue.py:1074: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_gate_queue.py::test_status_says_the_cpu_reading_beside_the_slots[written0- \xb7 cpu 11.7/10]
    FAILED tests/test_gate_queue.py::test_status_says_the_cpu_reading_beside_the_slots[written1- \xb7 cpu 3.0/8, stalled]
    2 failed, 2 passed, 76 deselected in 1.05s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py -k "cpu_reading_beside_the_slots or newer_claude_beside or machine_doc_quotes or held_step_was_admitted" -p no:randomly
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 73 deselected in 2.03s

### Call 17

Command:
    uv run --group dev pytest -q tests/test_board.py -k "cpu_reading_beside_memory" -p no:randomly
Exit: 1
Output:
                got = board.state(repo)["machine"]
    >       assert _machine_line(got) == (
                "1 of 10 slots in use (agent 1); slots by measured fit 0, by fixed weight 1"
                f" · memory: no pressure at 2026-12-18T12:07:00Z{said}"
            )
    E       AssertionError: assert '1 of 10 slot...-18T12:34:09Z' == '1 of 10 slot...-18T12:07:00Z'
    E
    E         Skipping 78 identical leading characters in diff, use -v to show
    E         - emory: no pressure at 2026-12-18T12:07:00Z
    E         ?           -  ^^^^^                  ^^  ^
    E         + emory: no reading at 2026-12-18T12:34:09Z
    E         ?             ^^^^^                  ^^  ^

    tests/test_board.py:4769: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_strip_says_the_cpu_reading_beside_memory[figures0- \xb7 cpu 11.7/10]
    FAILED tests/test_board.py::test_the_strip_says_the_cpu_reading_beside_memory[figures1- \xb7 cpu 3.0/8, stalled]
    FAILED tests/test_board.py::test_the_strip_says_the_cpu_reading_beside_memory[figures2-]
    FAILED tests/test_board.py::test_the_strip_says_the_cpu_reading_beside_memory[figures3-]
    4 failed, 534 deselected in 2.15s

### Call 18

Command:
    uv run --group dev pytest -q tests/test_board.py -k "cpu_reading_beside_memory" -p no:randomly
Exit: 1
Output:
            with factory.machine_slots(repo, machine, "001-reopen-drafts", "agent", step="agent"):
                # Written once the step holds its slots: taking them keeps a reading of its own.
                path = _common(repo) / factory.MACHINE_READING
                path.write_text(json.dumps(reading), encoding="utf-8")
                got = board.state(repo)["machine"]
    >       assert _machine_line(got) == (
                "1 of 10 slots in use (agent 1); slots by measured fit 0, by fixed weight 1"
                f" · memory: no pressure at 2026-12-18T12:07:00Z{said}"
            )
    E       AssertionError: assert '1 of 10 slot...-18T12:07:00Z' == '1 of 10 slot....0/8, stalled'
    E
    E         Skipping 109 identical leading characters in diff, use -v to show
    E         - 8T12:07:00Z · cpu 3.0/8, stalled
    E         + 8T12:07:00Z

    tests/test_board.py:4771: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_strip_says_the_cpu_reading_beside_memory[figures0- \xb7 cpu 11.7/10]
    FAILED tests/test_board.py::test_the_strip_says_the_cpu_reading_beside_memory[figures1- \xb7 cpu 3.0/8, stalled]
    2 failed, 2 passed, 534 deselected in 1.82s

### Call 19

Command:
    uv run --group dev pytest -q tests/test_board.py tests/test_gate_queue.py -k "cpu_reading_beside_memory or machine_lines_are_built_as_text or band_shows_the_slots or board_counts_holds or machine_doc_quotes" -p no:randomly
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 610 deselected in 2.11s

### Call 20

Command:
    grep -n "memory reading\|last reading\|Machine\` line\|slots in use" docs/REFERENCE.md docs/*.md plugins/factory/README.md | head -20
Exit: 0
Output:
    docs/REFERENCE.md:1174:slots, `status` also prints `Machine: <used> of <slots> slots in use (…); slots by measured fit <n>,
    docs/REFERENCE.md:1176:strip above its columns, headed by the pool in use: `8 of 10 slots in use (gate 7, agent 1);
    docs/REFERENCE.md:1989:`share`, full over both; a run never lightens, so its last reading is its deepest, and a run from
    docs/REFERENCE.md:1174:slots, `status` also prints `Machine: <used> of <slots> slots in use (…); slots by measured fit <n>,
    docs/REFERENCE.md:1176:strip above its columns, headed by the pool in use: `8 of 10 slots in use (gate 7, agent 1);
    docs/REFERENCE.md:1989:`share`, full over both; a run never lightens, so its last reading is its deepest, and a run from
    plugins/factory/README.md:469:  and its lock, held as a ticket's is) until it ends, and each memory reading is kept in
    plugins/factory/README.md:473:  the same as its `Machine` line while any step holds slots), and the last reading. Only the
    plugins/factory/README.md:942:  runs/step.md                  the step the supervisor's last reading named, for the board's

### Call 21

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
    SDLC_CPUS=1

### Call 22

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_modules.py
Exit: 1
Output:
                [hold] = [h for h in _holds(root) if h["step"] == "check"]
            assert waited == 0.0 and hold["admitted"] == "fit", hold
            assert hold["weight"] == factory.fit_weight(3.0, 10, 7) - 1 == 2, hold
    >       assert len(read) == 1, "it read CPU past its entry"
    E       AssertionError: it read CPU past its entry
    E       assert 2 == 1
    E        +  where 2 = len([9.5, 9.5])

    tests/test_machine.py:3518: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_without_a_measure_or_a_reading_a_step_admits_by_fixed_weight[no history]
    FAILED tests/test_machine.py::test_without_a_measure_or_a_reading_a_step_admits_by_fixed_weight[too little]
    FAILED tests/test_machine.py::test_without_a_measure_or_a_reading_a_step_admits_by_fixed_weight[no reading]
    FAILED tests/test_machine.py::test_without_a_measure_or_a_reading_a_step_admits_by_fixed_weight[raises]
    FAILED tests/test_machine.py::test_a_step_waits_while_its_cores_dont_fit - As...
    FAILED tests/test_machine.py::test_a_reading_that_fails_mid_wait_falls_back_to_the_fixed_weight
    FAILED tests/test_machine.py::test_a_fallback_mid_wait_is_announced_once - As...
    FAILED tests/test_machine.py::test_a_check_inside_an_agent_never_waits_on_cpu[False]
    FAILED tests/test_machine.py::test_a_check_inside_an_agent_never_waits_on_cpu[True]
    9 failed, 628 passed in 123.31s (0:02:03)

### Call 23

Command:
    grep -n "_read_cpu()\|_read_memory(where)\|def machine_slots\|cpu = \|reading = " plugins/factory/scripts/factory.py | sed -n 1,40p
Exit: 0
Output:
    2820:    reading = docs_round(folder, cfg, rounds, n, first, docs) if run["depth"] == "light" else None
    2826:        reading = None
    2860:        reading = answer_round(root, folder, cfg, run, rounds, n, first, listed, docs)
    5922:    with a CPU reading (`_read_cpu()`), the 1-minute `load`, the usable `cores` and whether PSI
    5928:    if (cpu := _read_cpu()) is not None:
    6020:        cpu = round(max(0.0, after[0] - before[0]), 3)
    6265:        reading = memory_pressure()
    6267:        reading = None
    6313:def machine_slots(
    6374:        if cores is not None and _read_cpu() is None:
    6433:            if (taken is not None or mine) and _read_memory(where):
    6454:                reading = _read_cpu()
    6547:def _read_cpu() -> dict | None:
    6551:        reading = cpu_reading()

### Call 24

Command:
    sed -n 40,100p tests/in_process.py; grep -n "def _fit_pool\|def _seed\|def _readings\|def _mine\|def _declared\|def _held_by" tests/test_machine.py
Exit: 0
Output:
        names = [Path(os.fsdecode(a)).name for a in argv]
        if not names or Path(names[0]).stem == "git":
            return False
        uv = Path(names[0]).stem == "uv" and "--script" in [os.fsdecode(a) for a in argv]
        return uv or any(n in SCRIPTS for n in names)


    class _Guarded(_REAL_POPEN):
        """`subprocess.Popen`, refusing a script process outside the boundary set (R7): `run`,
        `check_output` and `Popen` itself all start through it."""

        def __init__(self, args, *rest, **kwargs) -> None:
            if _script_argv(args):
                raise InProcessRefused(
    3169:def _seed(root: Path, step: str, level: str, cores: float, n: int = 6) -> None:
    3176:def _readings(monkeypatch, *values) -> list:
    3195:def _fit_pool(tmp_path: Path, monkeypatch) -> tuple[Path, dict]:
    3204:def _mine(root: Path, change: str) -> dict:
    3452:def _declared(root: Path, holds: dict[str, dict]):
    3469:def _held_by(change: str, cores: float, kind: str = "gate", weight: int = 1) -> dict:

### Call 25

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "carries_the_cpu_reading or holds_no_cpu_figures or each_memory_reading_is_kept or admits_by_fixed_weight or cores_dont_fit or fails_mid_wait or announced_once or never_waits_on_cpu" -p no:randomly
Exit: 0
Output:
    ....................                                                     [100%]
    20 passed, 385 deselected in 2.11s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "carries_the_cpu_reading" -p no:randomly
Exit: 1
Output:
            _seed(root, "gate", "normal", 2.0)
            _readings(monkeypatch, 3.0, 11.7, 11.7, 3.0)
            with (
                _declared(root, {"1-other": _held_by("009-y", 4.0, "agent")}),
                factory.machine_slots(root, machine, "008-x", "gate") as (_, waited),
            ):
                pass
            assert waited > 0, "it waited for cores"
    >       assert _kept(root)["load"] == 11.7, _kept(root)
                   ^^^^^^^^^^^^^^^^^^^
    E       KeyError: 'load'

    tests/test_machine.py:1185: KeyError
    ----------------------------- Captured stderr call -----------------------------
    008-x: waiting for cores (11.7 of 10 in use, this step needs 2.0)
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_memory_reading_carries_the_cpu_reading_it_entered_on[False]
    FAILED tests/test_machine.py::test_a_memory_reading_carries_the_cpu_reading_it_entered_on[True]
    FAILED tests/test_machine.py::test_a_memory_reading_carries_the_cpu_reading_a_wait_decided_on
    3 failed, 402 deselected in 1.96s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_modules.py tests/test_feature_map.py
Exit: 0
Output:
    ........................................................................ [ 11%]
    ........................................................................ [ 22%]
    ........................................................................ [ 33%]
    ........................................................................ [ 44%]
    ........................................................................ [ 55%]
    ........................................................................ [ 66%]
    ........................................................................ [ 77%]
    ........................................................................ [ 88%]
    ........................................................................ [ 99%]
    ....                                                                     [100%]
    652 passed in 123.20s (0:02:03)

### Call 28

Command:
    uv run --group dev pytest -q tests/test_board.py -k "machine or strip or band or cpu"
Exit: 0
Output:
    .........................                                                [100%]
    25 passed, 513 deselected in 7.90s

### Call 29

Command:
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
        --> tests/test_machine.py:1170:69
         |
    1169 |
         - def test_a_memory_reading_carries_the_cpu_reading_a_wait_decided_on(
         -     tmp_path, monkeypatch
         - ) -> None:
    1170 + def test_a_memory_reading_carries_the_cpu_reading_a_wait_decided_on(tmp_path, monkeypatch) -> None:
    1171 |     """449: a step waiting for cores keeps, with each memory reading, the CPU reading its last
         |

    1 file would be reformatted, 225 files already formatted

### Call 30

Command:
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
Exit: 0
Output:
    All checks passed!
    226 files already formatted

### Call 31

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_board.py -k "carries_the_cpu_reading or holds_no_cpu_figures or cpu_figures_when_well_formed or cpu_reading_beside_the_slots or cpu_reading_beside_memory or admits_by_fixed_weight or machine_doc_quotes"
Exit: 0
Output:
    ...............................                                          [100%]
    31 passed, 992 deselected in 3.44s

### Call 32

Command:
    git status --short
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/MACHINE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/board.html
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_gate_queue.py
     M tests/test_machine.py
    ?? .sdlc/work/449-machine-reading-carries-cpu-load/

