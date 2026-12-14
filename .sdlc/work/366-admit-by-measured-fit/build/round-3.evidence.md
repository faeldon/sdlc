# Evidence: build/round-3.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b65b78dd-d683-4496-be7c-e8025e43c722
Task: build

### Call 1

Command:
    ls .sdlc/work/366-admit-by-measured-fit .sdlc/work/366-admit-by-measured-fit/build && git status --short && git log --oneline -3 && cat .sdlc/work/366-admit-by-measured-fit/decisions.md && grep -n "R6\|R7\|R9" .sdlc/work/366-admit-by-measured-fit/spec.md
Exit: 0
Output:
    - [x] D1 (builder round 1, default): A check run inside an agent's session (`held > 0`) leaves its own change's holds out of the cores check: out of "is any other hold live" and out of the declared-cores sum. Going ahead with this unless to
      - OPTION: leave own change's holds out — the nested check can't wait on CPU behind the session that is waiting on it; the load average still counts that session
      - OPTION: count every live hold, as R7 reads literally — a nested check can wait until `SLOT_WAIT` runs out behind its own parent session
      - WHY: R7 promises every CPU wait ends when the holds it waits behind end, and a nested check's parent hold can't end before the check does
    - [x] D2 (behaviour round 1, blocking): With the default `gate_jobs = 1`, two gates still can't run at once under measured fit (`plugins/factory/scripts/factory.py:4946`, `gate_turns()`). The spec's Verification step 2 expects "Gates someti
      - OPTION: land as built and file the gate turn — follows the approved R6 and R9; gates stay one at a time, so most of the hoped-for extra concurrency waits for the follow-up
      - OPTION: let gates admitted by fit share or skip the turn in this change — meets the intent's Outcome; contradicts R9, changes `slot_pick()` or `gate_turns()` and their pinned copies, and needs the spec changed
      - WHY: the turn is a separate bound on the pool that the approved spec leaves alone, and lifting it deserves its own design
    - [x] D3 (builder round 2, default): A check inside an agent's session (`held > 0`) never waits on cores; it takes its fit weight less what its session holds and starts once those slots are free. Going ahead unless told otherwise. → decided
      - OPTION: exempt every nested check from the CPU wait — no two sessions can block each other's checks; the slots the session holds already bound it
      - OPTION: count only gate and accept holds for a nested check — keeps some CPU limit on nested checks; more rules, and any wait between two gates' checks still could run to `SLOT_WAIT`
      - WHY: the code review showed two builders' nested checks waiting on each other's sessions until `SLOT_WAIT`, which breaks R7's promise that a CPU wait ends
    - [x] D4 (approver round 2, look): plugins/factory/scripts/factory.py: machine_slots() — the code review's Important finding (F18) is still open. The reviewer reproduced a later agent starting at once ahead of a landing gate waiting for cor
    - [x] D5 (approver round 2, look): reconsider the approach — Amend the spec's R7 before another build, so that a lone step starts whatever the reading says only when no step ahead of it in line is waiting for cores. → decided: seen
    51:R6. **Admission by fit.** In `fit` mode:
    58:R7. **A lone step never waits on CPU.** While no other live hold exists in the pool, a `fit` step whose slots are free starts whatever the reading says. Load from outside the factory can't hold it back, and any CPU wait ends when the hol
    62:R9. **The queue's order holds.** A CPU wait happens after `take_plan()`, as a memory wait does.
    140:- **The gate queue's order.** `queue_order()`, `take_plan()`, `slot_pick()`, `slot_range()` and their copies are untouched (R9). The CPU wait sits where the memory wait sits.
    142:- **Measuring never stops a step, and no wait comes from a missing record** (360 R6). A missing history or a failed reading means `weight` mode, never "no room" (R5, R8). A write to the history is dropped on failure (R4). The one new wa

### Call 2

Command:
    cat .sdlc/work/366-admit-by-measured-fit/build/round-3.restart.md; sed -n 45,70p .sdlc/work/366-admit-by-measured-fit/spec.md; grep -n "_cpu_busy\|_waiting_cores\|def machine_slots\|lone" plugins/factory/scripts/factory.py | head -50
Exit: 0
Output:
    3228:        known = by_text.get(text) or by_text.get(alone.group(2) if alone else first)
    4087:    names. Read from the rounds alone."""
    4369:# The record of an agent's edit to a file that is the person's or the script's alone (276).
    4474:# The factory's alone: core never reads it.
    4629:    that order, so a checkout under the home directory reads `<path-to-clone>/…`, never
    4867:# `urgent` is the person's alone, in `URGENT_FILE`, which only `factory.py urgent` writes; a
    5208:    """Remove every hold whose lock no process holds, json first: the factory's alone."""
    5230:    None where there is none (`resource` is POSIX only, imported here alone, R5) or reading it
    5375:BY_AUTOPILOT_REFUSED = "--by autopilot is autopilot's alone: no autopilot --run holds its lock"
    5509:def machine_slots(
    5542:    not stalled and the cores in use (`_cpu_busy()`, with those the steps ahead of it in line wait
    5543:    for on CPU, `_waiting_cores()`, so it never overtakes them) plus its own fit `usable_cores()`;
    5545:    reads again every `CPU_POLL`, on the same clock, past which it is a `SlotWaitExpired`. Alone in
    5652:                busy = _cpu_busy(where, reading, slots)
    5656:                    busy += _waiting_cores(where, queue[:place])
    5740:def _cpu_busy(where: Path, reading: dict, slots: int) -> float | None:
    5743:    its weight, R12). None while no other live hold exists: a lone step never waits on CPU."""
    5766:def _waiting_cores(where: Path, ahead: list[dict]) -> float:
    5791:# The weight an agent session holds (355 R7), in its environment alone: a `factory.py check` it
    6051:    `ROUND_ENV`, given by `gate` alone. An open memo is emptied first: the host's command, or a

### Call 3

Command:
    sed -n 5509,5790p plugins/factory/scripts/factory.py
Exit: 0
Output:
        for ticket in ahead:
            if ticket.get("cause") != "cpu":
                continue
            try:
                data = json.loads((where / TICKET_NAME.format(ticket["token"])).read_text("utf-8"))
            except (OSError, ValueError, UnicodeDecodeError):
                continue
            value = data.get("cores") if isinstance(data, dict) else None
            if isinstance(value, int | float) and not isinstance(value, bool) and 0 <= value < 1e9:
                total += value
        return total


    # The machine's share each step is given (237, 355 R11), by `child_env()`: `SDLC_CPUS`, the
    # usable cores times the step's weight over the pool (`machine_share()`), so the steps holding the
    # pool, each running one worker per core it is given, fill the machine once. A host's check may
    # read it (`pytest -n "${SDLC_CPUS:-auto}"`) or ignore it; an agent is asked to keep within it.
    # Set by the script over any value already in the environment. `sdlc.py`'s hand gate keeps
    # copies, pinned by `tests/test_hand_gate.py`.
    SDLC_CPUS = "SDLC_CPUS"

### Call 4

Command:
    grep -n "F20\|F18" -A4 .sdlc/work/366-admit-by-measured-fit/reviews/round-2/*.md | head -60; grep -n "def test_a_later_step_never_overtakes\|def test_a_lone_step_never_waits\|def test_a_cpu_wait_keeps" tests/test_machine.py
Exit: 0
Output:
    2500:def test_a_lone_step_never_waits_on_cpu(tmp_path, monkeypatch) -> None:
    2539:def test_a_cpu_wait_keeps_the_queue_order(tmp_path, monkeypatch) -> None:
    2735:def test_a_later_step_never_overtakes_a_head_waiting_for_cores(tmp_path, monkeypatch) -> None:

### Call 5

Command:
    ls .sdlc/work/366-admit-by-measured-fit/reviews/round-2/; grep -rn "F20" .sdlc/work/366-admit-by-measured-fit/ | head; sed -n 2380,2540p tests/test_machine.py
Exit: 0
Output:
        def queue(where, mine=None):
            got = real(where, mine)
            weights.extend(t["weight"] for t in got if t["change"] == "008-x")
            return got

        monkeypatch.setattr(factory, "gate_queue_at", queue)
        with (
            factory.machine_slots(root, machine, "001-other", "agent"),
            factory.machine_slots(root, machine, "008-x", "gate") as (_, waited),
        ):
            hold = _mine(root, "008-x")
        assert waited > 0
        assert (hold["weight"], hold["admitted"]) == (7, "weight"), hold
        assert hold["cores"] == factory.machine_share(7, 10), hold
        assert weights[0] == 2 and weights[-1] == 7, weights
        assert read == [1.0, 9.5, None], read


    def test_a_cpu_wait_keeps_the_queue_order(tmp_path, monkeypatch) -> None:
        """366 R9: a step behind the head reads CPU while it could take a free slot, as it reads

### Call 6

Command:
    sed -n 2735,2800p tests/test_machine.py
Exit: 0
Output:
    def test_a_step_waiting_for_cores_puts_them_in_its_ticket(tmp_path, monkeypatch) -> None:
        """366 R6: a step that begins to wait for cores writes the cores it waits for into its
        ticket beside its `cpu` cause, for the steps behind it to count."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        _seed(root, "gate", "normal", 2.0)
        _readings(monkeypatch, 0.0, 9.5)
        seen, real = [], factory._note_cause

        def note(where, token, cause):
            real(where, token, cause)
            seen.append(json.loads((where / factory.TICKET_NAME.format(token)).read_text()))

        monkeypatch.setattr(factory, "_note_cause", note)
        with (
            _declared(root, {"1-a": _held_by("001-a", 1.0)}),
            pytest.raises(factory.SlotWaitExpired),
            factory.machine_slots(root, machine, "008-x"),
        ):
            raise AssertionError("it ran")
        assert [(t["cause"], t["cores"]) for t in seen] == [("cpu", 2.0)], seen

### Call 7

Command:
    python3 - <<'EOF'
    p='tests/test_machine.py'
    s=open(p).read()
    old='''    with _declared(root, {"1-a": _held_by("001-a", 5.0)}):
            token, fd = factory._take_ticket(where, "002-head", "land", 0, "gate", 2)
            try:
                factory._note_ticket(where, token, cores=4.0)
                factory._note_cause(where, token, "cpu")
                with (
                    pytest.raises(factory.SlotWaitExpired),
                    factory.machine_slots(root, machine, "008-x", "agent"),
                ):
                    raise AssertionError("it overtook the head waiting for its cores")
            finally:
                factory._drop_ticket(where, token, fd)
            with factory.machine_slots(root, machine, "008-x", "agent") as (_, waited):
                assert waited == 0.0 and _mine(root, "008-x")["admitted"] == "fit"
    '''
    new='''    with _declared(root, {"1-a": _held_by("001-a", 5.0)}):
            _behind_a_head_waiting_for_cores(root, machine, where)
            with factory.machine_slots(root, machine, "008-x", "agent") as (_, waited):
                assert waited == 0.0 and _mine(root, "008-x")["admitted"] == "fit"


    def test_a_lone_step_never_overtakes_a_head_waiting_for_cores(tmp_path, monkeypatch) -> None:
        """366 R7, R9: with no live hold in the pool, a step starts whatever the reading says only
        while no step ahead of it in line waits for cores: the head, about to start, goes first."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        _seed(root, "agent", "normal", 2.0)
        _readings(monkeypatch, 0.0)
        _behind_a_head_waiting_for_cores(root, machine, _common(root))
        assert _holds(root) == []
        with factory.machine_slots(root, machine, "008-x", "agent") as (_, waited):
            assert waited == 0.0 and _mine(root, "008-x")["admitted"] == "fit"


    def _behind_a_head_waiting_for_cores(root: Path, machine: dict, where: Path) -> None:
        """Assert `008-x`'s agent, behind a landing's gate whose ticket says `cpu` and 4 cores, waits
        until `SLOT_WAIT` runs out rather than start ahead of it."""
        token, fd = factory._take_ticket(where, "002-head", "land", 0, "gate", 2)
        try:
            factory._note_ticket(where, token, cores=4.0)
            factory._note_cause(where, token, "cpu")
            with (
                pytest.raises(factory.SlotWaitExpired),
                factory.machine_slots(root, machine, "008-x", "agent"),
            ):
                raise AssertionError("it overtook the head waiting for its cores")
        finally:
            factory._drop_ticket(where, token, fd)


    @pytest.mark.parametrize("live", [True, False], ids=["live hold", "no live hold"])
    def test_a_step_never_counts_the_cores_a_step_behind_it_waits_for(
        tmp_path, monkeypatch, live
    ) -> None:
        """366 R6, R7, R9: only the steps ahead of a step in line count against it: a landing's
        agent with a `cpu`-waiting ticket behind it starts at once, with a live hold or none."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        _seed(root, "agent", "land", 2.0)
        _readings(monkeypatch, 0.0)
        where = _common(root)
        holds = {"1-a": _held_by("001-a", 5.0)} if live else {}
        token, fd = factory._take_ticket(where, "002-behind", "normal", 0, "gate", 2)
        try:
            factory._note_ticket(where, token, cores=4.0)
            factory._note_cause(where, token, "cpu")
            with (
                _declared(root, holds),
                factory.machine_slots(root, machine, "008-x", "agent", "land") as (_, waited),
            ):
                assert waited == 0.0 and _mine(root, "008-x")["admitted"] == "fit"
        finally:
            factory._drop_ticket(where, token, fd)
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "def _declared" -A15 tests/test_machine.py
Exit: 0
Output:
    2665:def _declared(root: Path, holds: dict[str, dict]):
    2666-    """Each of `holds` (token: <redacted> beside the slots, its lock held unless its token starts
    2667-    `dead`, as live and gone steps leave them; no slot is taken."""
    2668-    where, fds = _common(root), []
    2669-    try:
    2670-        for token, hold in holds.items():
    2671-            (where / factory.HOLD_NAME.format(token)).write_text(json.dumps(hold))
    2672-            fd = os.open(where / factory.HOLD_LOCK.format(token), os.O_RDWR | os.O_CREAT)
    2673-            fds.append(fd)
    2674-            if not token.startswith("dead"):
    2675-                assert factory._try_lock(fd)
    2676-        yield
    2677-    finally:
    2678-        for fd in fds:
    2679-            os.close(fd)
    2680-

### Call 8

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "overtakes or behind_it"
Exit: 1
Output:
    where = PosixPath('<tmp>/pytest-of-<user>/pytest-691/test_a_lone_step_never_overtak0/repo/.git')

        def _behind_a_head_waiting_for_cores(root: Path, machine: dict, where: Path) -> None:
            """Assert `008-x`'s agent, behind a landing's gate whose ticket says `cpu` and 4 cores, waits
            until `SLOT_WAIT` runs out rather than start ahead of it."""
            token, fd = factory._take_ticket(where, "002-head", "land", 0, "gate", 2)
            try:
                factory._note_ticket(where, token, cores=4.0)
                factory._note_cause(where, token, "cpu")
                with (
                    pytest.raises(factory.SlotWaitExpired),
                    factory.machine_slots(root, machine, "008-x", "agent"),
                ):
    >               raise AssertionError("it overtook the head waiting for its cores")
    E               AssertionError: it overtook the head waiting for its cores

    tests/test_machine.py:2774: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_lone_step_never_overtakes_a_head_waiting_for_cores
    1 failed, 3 passed, 266 deselected in 0.95s

### Call 9

Command:
    grep -n 'stall = "; CPU is stalled"' plugins/factory/scripts/factory.py
Exit: 0
Output:
    5672:                        stall = "; CPU is stalled" if reading["stalled"] else ""

### Call 10

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    a='''                    busy, short = reading["load"] + owed, owed > 0
                    else:
                        busy += owed
                        short = reading["stalled"] or busy + cores > usable_cores()'''
    b='''                    busy, short, stalled = reading["load"] + owed, owed > 0, False
                    else:
                        busy, stalled = busy + owed, reading["stalled"]
                        short = stalled or busy + cores > usable_cores()'''
    assert a in s; s=s.replace(a,b)
    a='stall = "; CPU is stalled" if reading["stalled"] else ""'
    assert a in s; s=s.replace(a,'stall = "; CPU is stalled" if stalled else ""')
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "overtakes or behind_it or lone or cpu or cores or fit"
Exit: 0
Output:
    .............................................                            [100%]
    45 passed, 225 deselected in 5.19s

### Call 12

Command:
    cp plugins/factory/scripts/factory.py /tmp/f366.bak && python3 -c "
    p='plugins/factory/scripts/factory.py';s=open(p).read();s=s.replace('owed = _waiting_cores(where, queue[:place])','owed = _waiting_cores(where, queue)');open(p,'w').write(s)" && (uv run --group dev pytest -q tests/test_machine.py -k "behind_it" 2>&1 | tail -3); cp /tmp/f366.bak plugins/factory/scripts/factory.py && grep -c "queue\[:place\])" plugins/factory/scripts/factory.py
Exit: 0
Output:
    FAILED tests/test_machine.py::test_a_step_never_counts_the_cores_a_step_behind_it_waits_for[live hold]
    FAILED tests/test_machine.py::test_a_step_never_counts_the_cores_a_step_behind_it_waits_for[no live hold]
    2 failed, 268 deselected in 1.36s
    1

### Call 13

Command:
    grep -n "lone\|Alone\|alone in the pool\|never waits on c\|no other live hold\|waiting for cores" plugins/factory/README.md docs/REFERENCE.md AGENTS.md docs/CONTRIBUTING.md .sdlc/work/366-admit-by-measured-fit/plan.md | head -30
Exit: 0
Output:
    docs/CONTRIBUTING.md:48:| `scripts/` (and the factory's) | at once: every skill runs the script from the clone | nothing |
    docs/CONTRIBUTING.md:89:none may depend on running alone or in order. `check.sh` runs as many workers as `SDLC_CPUS` when
    docs/CONTRIBUTING.md:111:`REAL_PROCESS_TESTS`; `uv run --group dev pytest -q -m real_processes` runs that set alone. A new
    docs/CONTRIBUTING.md:144:`.sdlc/reports/`, never committed. In a change's scope a case that fails reruns alone, once, in the
    docs/CONTRIBUTING.md:191:retro` then reads each listed repo's history by git reads alone (never a host command, a fetch or
    AGENTS.md:36:claude --plugin-dir <path-to-clone>          # load the plugin in a session without the marketplace
    AGENTS.md:39:The plugin is read in place only when its marketplace is registered from the clone's path
    AGENTS.md:111:names it, or, the GitHub one alone, by `upstream` (`scripts/upstream.py`), to file a host's bug in
    AGENTS.md:176:they run), and its report runs `retro.indicators` alone, read back by the next one, so `retro` is
    AGENTS.md:181:checked against the code by `tests/test_feature_map.py`. In the plugin's own repo alone, with a
    AGENTS.md:182:gitignored `.sdlc/hosts.local`, it also reads the listed host repos' history, by git reads alone,
    AGENTS.md:184:never pooled with this repo's figures; `sdlc.py hosts` alone prints paths, to the terminal, and is
    AGENTS.md:189:alone, and is in neither `READ_ONLY` nor `ALLOW_RULES`: no model starts a server unasked. A change
    AGENTS.md:213:titles are read for good, but never match an entry by title alone. `inbox-commit`
    AGENTS.md:245:`readiness`'s `complete` lets a rerun read setup's `SKILL.md` alone, and errs towards false: a wrong
    AGENTS.md:300:*Your own skills' cases*). A host's run is trusted for its last line alone, the `Skill evals:` note.
    AGENTS.md:320:(`machine_use()`, 359, 366), never removing one, and, at ship's yes alone, ticks a run's open
    AGENTS.md:334:`scripts/factory_records.py` alone, under `factory.py`'s names, and no other core file names a
    AGENTS.md:344:alone, the question naming it, and never under autopilot (`_run_setup()`), and `shots`, which
    AGENTS.md:356:move of the register alone, never gated again (`register_only()`); after the yes, `train --run`

### Call 14

Command:
    grep -n -i "fit\b\|measured fit\|other step holds\|nothing else holds\|no other step" plugins/factory/README.md docs/REFERENCE.md | head -20; grep -n -i "R7\|lone\|overtake" .sdlc/work/366-admit-by-measured-fit/plan.md
Exit: 0
Output:
    plugins/factory/README.md:340:  runs needs, never more than its fixed weight, and starts once that many cores fit under the
    plugins/factory/README.md:392:  `cpu` while they are but, admitted by measured fit, its cores don't fit (`cores busy`). A step
    plugins/factory/README.md:393:  admitted by fit waits in line at its fit weight; a reading that fails rewrites its ticket to its
    plugins/factory/README.md:400:  them how many of the pool's slots are in use, by kind of step and by measured fit or fixed
    plugins/factory/README.md:407:  slots or, admitted by measured fit, for cores (`pool`, the two together) and for memory
    plugins/factory/README.md:668:| `reviewer-ui` | how the change looks: theme fit, spacing, contrast, overflow at phone width, from screenshots | no |
    docs/REFERENCE.md:315:**measured fit**: every measured block adds the cores it used to
    docs/REFERENCE.md:318:fixed weight), and starts once those cores fit under the usable cores beside the other live
    docs/REFERENCE.md:321:the bound, and no key is added. A step admitted by fit is still told its fixed weight's share in
    docs/REFERENCE.md:348:measured fit may be told more cores between them than the machine has, and the cores check on
    docs/REFERENCE.md:1077:slots, `status` also prints `Machine: <used> of <slots> slots in use (…); by measured fit <n>, by
    docs/REFERENCE.md:1080:by measured fit 0, by fixed weight 8 · memory: no pressure at <time>`, from the holds the factory's running steps keep and the memory
    docs/REFERENCE.md:2156:no line, and `Sdlc-Coverage` says ` lead=none` (` lead=bad-opened` for a value that doesn't fit,
    docs/REFERENCE.md:2165:machine's slots, or for cores when admitted by measured fit, or for memory, from its `runs/machine-waits.jsonl`), `wait_gate` (the hand gate
    docs/REFERENCE.md:2180:`idle_memory` (a step waiting for the machine's slots, or for cores when admitted by measured fit,
    docs/REFERENCE.md:2211:admitted (`admitted`, `fit` or `weight`). `cpu` is a
    25:  overtakes them), `_note_ticket()` (the R8 weight rewrite, and a CPU wait's `cores`),
    54:   check after the memory check, its `cpu` cause, its line, its fallback mid-wait, the lone-step
    72:- R7: `test_a_lone_step_never_waits_on_cpu`.
    82:- R14: `test_the_hand_gate_admits_by_fixed_weight_alone` (`tests/test_hand_gate.py`).

### Call 15

Command:
    sed -n 332,346p plugins/factory/README.md; sed -n 313,323p docs/REFERENCE.md; sed -n 20,30p .sdlc/work/366-admit-by-measured-fit/plan.md; sed -n 50,80p .sdlc/work/366-admit-by-measured-fit/plan.md
Exit: 0
Output:
    - R1: `test_measured_cores_is_the_ninetieth_percentile_of_recent_rows`,
      `test_too_little_history_measures_nothing`.
    - R2: `test_a_fit_weight_never_exceeds_the_fixed_weight`.
    - R3: `test_cpu_of_reads_psi`, `test_cpu_reading_is_none_where_it_fails`,
      `test_cpu_reading_runs_no_subprocess`.
    - R4: `test_a_measured_block_adds_to_the_machine_history`,
      `test_history_trim_keeps_recent_rows_per_step`,
      `test_a_history_that_cannot_be_written_never_stops_a_step`.
    - R5: `test_without_a_measure_or_a_reading_a_step_admits_by_fixed_weight`.
    - R6: `test_a_step_waits_while_its_cores_dont_fit`, `test_a_step_starts_when_its_cores_fit`.
    - R7: `test_a_lone_step_never_waits_on_cpu`.
    - R8: `test_a_reading_that_fails_mid_wait_falls_back_to_the_fixed_weight`.
    - R9: `test_a_cpu_wait_keeps_the_queue_order`.
    - R10: `test_a_step_admitted_by_fit_is_told_its_fixed_share`.
    - R11: `test_a_cpu_wait_past_its_limit_is_a_slot_wait`.
    - R12: `test_a_hold_says_how_it_was_admitted`, the `read_hold` pin in `tests/test_modules.py`.
    - R13: `test_status_says_how_each_held_step_was_admitted`,
      `test_status_prints_no_machine_line_with_nothing_held`,
      `test_the_board_counts_holds_by_admission`, `test_status_names_a_cpu_wait`,

### Call 16

Command:
    python3 - <<'EOF'
    def rep(p,a,b):
        s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b))
    rep('plugins/factory/README.md','''  does. A step alone in the pool never waits on cores, nor does a check inside an agent's
      session (its session holds slots for it), and the cores a step ahead in line waits for count as
      in use for every step behind it, so a light step never overtakes a heavy one on CPU.''','''  does. A step alone in the pool never waits on cores unless a step ahead of it in line is waiting
      for them, nor does a check inside an agent's session (its session holds slots for it), and the
      cores a step ahead in line waits for count as in use for every step behind it, so a light step
      never overtakes a heavy one on CPU.''')
    p='plugins/factory/scripts/factory.py'
    rep(p,'''reads again every `CPU_POLL`, on the same clock, past which it is a `SlotWaitExpired`. Alone in
        the pool it never waits on cores (R7), nor does a check inside an agent's session (`held`).''','''reads again every `CPU_POLL`, on the same clock, past which it is a `SlotWaitExpired`. Alone in
        the pool it never waits on cores (R7) but behind a step ahead of it in line waiting for them,
        which then has none ahead and starts, so every CPU wait ends; nor does a check inside an
        agent's session (`held`).''')
    rep(p,'''its weight, R12). None while no other live hold exists: a lone step never waits on CPU."""''','''its weight, R12). None while no other live hold exists: a lone step waits on CPU only behind a
        step ahead in line waiting for cores (`_waiting_cores()`)."""''')
    p='.sdlc/work/366-admit-by-measured-fit/plan.md'
    rep(p,'''overtakes them), `_note_ticket()`''','''overtakes them; round 3: alone in the pool too, a step with any such ticket ahead waits, as
      decision-1 directs for R7), `_note_ticket()`''')
    rep(p,'''- R7: `test_a_lone_step_never_waits_on_cpu`.''','''- R7: `test_a_lone_step_never_waits_on_cpu`, and (round 3) its limit, a lone step behind a
      head waiting for cores: `test_a_lone_step_never_overtakes_a_head_waiting_for_cores`.
    - R9 (round 3, F20): `test_a_step_never_counts_the_cores_a_step_behind_it_waits_for`, with a
      live hold and none.''')
    EOF
    sed -n 395,410p plugins/factory/README.md | grep -n "overtake" ; grep -n "D3\|nested" .sdlc/work/366-admit-by-measured-fit/plan.md | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 17

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 15%]
    ........................................................................ [ 31%]
    ........................................................................ [ 46%]
    ........................................................................ [ 62%]
    ........................................................................ [ 77%]
    ........................................................................ [ 93%]
    ................................                                         [100%]
    464 passed in 112.88s (0:01:52)

### Call 18

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_machine.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

