# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f22e027f-95f8-456d-af38-3de294c4e335
Task: rework

### Call 1

Command:
    cat >> tests/test_machine.py <<'EOF'


    @pytest.mark.parametrize("kind", ["accept", "agent"])
    def test_only_a_gate_admitted_by_fit_skips_its_turn(tmp_path, monkeypatch, kind) -> None:
        """370 R1: an `accept` or an agent admitted by fit writes `turn: true`; only a gate the cores
        check governs writes `false`."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        _seed(root, kind, "normal", 1.0)
        _readings(monkeypatch, 0.0)
        took, real = [], factory._take_ticket

        def take(where, *args, **kwargs):
            token, fd = real(where, *args, **kwargs)
            took.append(json.loads((where / factory.TICKET_NAME.format(token)).read_text())["turn"])
            return token, fd

        monkeypatch.setattr(factory, "_take_ticket", take)
        with factory.machine_slots(root, machine, "008-x", kind):
            assert _mine(root, "008-x")["admitted"] == "fit"
        assert took == [True], took
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k only_a_gate_admitted 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_machine.py::test_only_a_gate_admitted_by_fit_skips_its_turn[accept]
    FAILED tests/test_machine.py::test_only_a_gate_admitted_by_fit_skips_its_turn[agent]
    2 failed, 284 deselected in 0.72s

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    old = '    turn = not (cores is not None and held == 0)\n'
    new = '    turn = not (kind == "gate" and cores is not None and held == 0)\n'
    assert t.count(old) == 1
    f.write_text(t.replace(old, new))
    f = Path("plugins/factory/README.md"); t = f.read_text()
    old = "(one gate at\n  a time by default)"
    assert t.count(old) == 1, "wrap"
    f.write_text(t.replace(old, "(one gate on\n  its fixed weight at a time by default)"))
    EOF
    sed -n 303,309p plugins/factory/README.md
Exit: 0
Output:
    - **One machine budget.** Every heavy step the factory starts, from every worktree, takes a weight
      from one pool of machine slots, the base branch's `[machine] slots` (unset, the usable cores),
      before it starts: a gate (a build round's, a landing's, with or without `--build`) and a `check`
      three quarters of the pool, divided by `gate_jobs` when the base branch still sets it (one gate on
      its fixed weight at a time by default); a `precheck` or `accept` the same; an agent session one slot, held for its
      whole session (a UI reviewer two, its screenshots included). As a trial, which the person turns
      on by starting the factory with `SDLC_FACTORY_COMMAND_SLOTS=1` until a real run confirms it, an

### Call 3

Command:
    cat >> tests/test_machine.py <<'EOF'


    def test_a_fit_gate_with_the_turn_held_still_reads_memory(tmp_path, monkeypatch) -> None:
        """370 R2, 317: a fit gate, with the turn held and the slots past it free but claimed by a
        ticket ahead, could take them, so it reads memory as a step behind the head does; it waits on
        the slots and takes nothing."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        _seed(root, "gate", "normal", 2.0)
        _readings(monkeypatch, 0.0)
        reads = []
        monkeypatch.setattr(factory, "_short_of_memory", lambda: reads.append(1) or False)
        where = _common(root)
        with ExitStack() as stack:
            fd = os.open(where / factory.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT)
            stack.callback(os.close, fd)
            assert factory._try_lock(fd)
            head = factory._take_ticket(where, "002-head", "land", 0, "accept", 9)
            stack.callback(factory._drop_ticket, where, *head)
            with (
                pytest.raises(factory.SlotWaitExpired) as e,
                factory.machine_slots(root, machine, "008-x", "gate"),
            ):
                raise AssertionError("it took the head's claim")
        assert not isinstance(e.value, factory.MemoryWaitExpired)
        assert reads and _holds(root) == [], reads
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    old = "            mine = slot_pick(kind, need, set(free), slots, jobs, turn=turn)\n"
    assert t.count(old) == 1
    f.write_text(t.replace(old, "            mine = slot_pick(kind, need, set(free), slots, jobs)\n"))
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k with_the_turn_held_still 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_machine.py::test_a_fit_gate_with_the_turn_held_still_reads_memory
    1 failed, 286 deselected in 1.04s

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    old = "            mine = slot_pick(kind, need, set(free), slots, jobs)\n"
    assert t.count(old) == 1
    f.write_text(t.replace(old, "            mine = slot_pick(kind, need, set(free), slots, jobs, turn=turn)\n"))
    EOF
    git diff --stat
Exit: 0
Output:
     docs/REFERENCE.md                  |   6 +-
     plugins/factory/README.md          |  23 ++--
     plugins/factory/scripts/factory.py |  56 ++++++---
     scripts/factory_records.py         |  24 ++--
     tests/test_gate_queue.py           |  19 +++
     tests/test_hand_gate.py            |   1 +
     tests/test_machine.py              | 238 ++++++++++++++++++++++++++++++++++++-
     7 files changed, 324 insertions(+), 43 deletions(-)

### Call 5

Command:
    awk '/^```sh$/{f=1;next} /^```$/{f=0} f' .sdlc/work/370-gates-share-the-turn/checks.md > /tmp/sdlc-370/check-r11.sh && grep -c grep /tmp/sdlc-370/check-r11.sh
Exit: 0
Output:
    14

### Call 6

Command:
    sh /tmp/sdlc-370/check-r11.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "only_a_gate_admitted or with_the_turn_held_still or run_at_once or fixed_weight_still or falls_back_needs or keeps_its_turn or no_room_gives_up or show_as_fit or no_turn_free_never_reads or cores_fit or cores_dont_fit or told_its_fixed_share or hold_says_how"
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed, 272 deselected in 5.30s

### Call 8

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_machine.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py
Exit: 0
Output:
    2 files already formatted
    All checks passed!

## Run 2

Session: f22e027f-95f8-456d-af38-3de294c4e335
Task: decided

### Call 1

Command:
    cat .sdlc/work/370-gates-share-the-turn/decisions.md; ls .sdlc/work/370-gates-share-the-turn/reviews/round-1/; grep -n "D1\|turn" .sdlc/work/370-gates-share-the-turn/reviews/round-1/*.md | head -40
Exit: 0
Output:
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/code.md:14:- The copies in `factory_records.py` changed in step, and the copy test now compares both `turn` values.
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/code.md:15:- `read_ticket()` treats anything but a JSON `false` as needing a turn, so the hand gate and older writers behave as before.
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/code.md:19:- `uv run --group dev pytest -q -n 4 tests/test_machine.py -k "370 or turn or fit or gate"`: 64 passed.
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/docs.md:9:- NIT: docs/REFERENCE.md:319-320: "A gate admitted by fit takes no turn" leaves out the exception for a `check` inside an agent's session, which keeps its turn. The factory READM
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/docs.md:12:- The new text in `docs/REFERENCE.md` and the factory README's measured-fit paragraph matches the code. The turn is skipped only when the cores check applies (`cores is not None
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/docs.md:14:- `AGENTS.md`'s factory paragraph says nothing about gate turns, so leaving it alone is right, although the intent listed it as affected. `README.md` and `docs/CONTRIBUTING.md`
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/docs.md:19:- Docs: `AGENTS.md`, the machine and hand-gate sections of `docs/REFERENCE.md` and the factory README, and part of `.sdlc/factory.toml`. I searched `README.md`, `docs/CONTRIBUTI
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/verified.md:1:- KEPT: code: C1: plugins/factory/scripts/factory.py:5600: `turn` is computed without looking at `kind`, so an `accept` or agent step admitted by fit writes `turn: false`. R1
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/verified.md:7:- **C1:** I confirmed it by reading the code. `kind` is normalised at line 5597, and line 5600 is `turn = not (cores is not None and held == 0)`. `slot_pick()` reads `turn` o
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/verified.md:10:- **Outside these changes:** `decisions.md` has D1 decided as "keep a free turn from tickets behind a fit gate waiting on cores". `take_plan()` in `factory.py` still reads o
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/test.md:5:- NIT: plugins/factory/scripts/factory.py:5641: no test fails if `turn=turn` is dropped from `mine = slot_pick(...)`. The spec's Design says a fit gate that could take a slot pas
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/test.md:11:| R1 | `test_a_ticket_needs_a_turn_unless_it_says_false` (both modules), plus the three `turn` cases in the copies test |
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/test.md:12:| R2 | `test_a_gate_with_no_turn_takes_slots_past_the_turns` (both modules), and `test_the_weight_copies_are_the_factorys` for both `turn` values |
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/test.md:14:| R4 | `test_a_gate_on_its_fixed_weight_still_waits_for_a_turn` |
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/test.md:15:| R5 | `test_a_fit_gate_that_falls_back_needs_a_turn_again`, which fails if only `weight` is rewritten |
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/test.md:16:| R6 | `test_a_check_inside_an_agent_keeps_its_turn` |
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/test.md:19:| R9 | the new `turn is True` assertion in `test_the_hand_gate_waits_its_turn` |
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/test.md:24:- R4's test departs from the spec's wording: it uses `gate_jobs = 3`, so only the turn can make the fourth gate wait. That is a stronger proof than the setup the spec describes.
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/test.md:27:**`checks.md`, "A fit gate takes no turn: the docs say so".** I did not run it. I expect it to pass on this tree and to fail without the change, because its positive greps look
    .sdlc/work/370-gates-share-the-turn/reviews/round-1/test.md:35:`uv run --group dev pytest -q -n 1 tests/test_machine.py -k "no_turn or two_gates_admitted or fixed_weight_still or falls_back_needs or inside_an_agent_keeps or no_room_gives_up

### Call 2

Command:
    sed -n 1,18p .sdlc/work/370-gates-share-the-turn/reviews/round-1/behaviour.md
Exit: 0
Output:
    VERDICT: CHANGES

    - CHANGE: plugins/factory/README.md:306: the README still says a gate weighs three quarters of the pool, divided by `gate_jobs` when set, "(one gate at a time by default)". This change makes that false, because two gates admitted by fit now
    - DECISION: [blocking] A gate on its fixed weight can now start ahead of a fit gate that is earlier in line and waiting for cores, including a landing's gate. Should it? Recommend no.
      - OPTION: keep a free turn from tickets behind a fit gate that is waiting on cores — queue order holds as it did before. It needs `take_plan()` and its pinned copy to read the ticket's `cause`, and the fixed gate waits as it does today.
      - OPTION: accept it — no code change, and accepts and agents can already pass such a gate. But fixed or hand gates can then take the machine one after another while a landing's gate waits, until `SLOT_WAIT` expires and stops the train.
      - WHY: the intent says queue order holds and the landing's gate keeps its place at the head. The spec's R7 covers only a fit gate behind other tickets, not this direction.

    In the run behind the decision, an agent held one slot, the load was 9 of 10, a fit landing gate was waiting for cores, and a gate with no history arrived after it.
    - **Base code:** the later gate waited, and started only after the landing gate's short wait expired.
    - **Built code:** it started at once on slots `[0, 3..8]`, and the landing gate expired behind it.

    The load was a stand-in held at 9, so the landing gate expires in both runs. The difference is whether the later gate gets to start while the landing gate is still waiting.

    ## Notes
    - **The end-to-end path works.** I ran it as separate processes on a pool of 10 with `gate_jobs = 1`, with stand-in history, CPU and memory readings.
      - Two fit gates started one second apart with no wait, on slots `[1,2]` and `[3,4]`, both `admitted=fit`.
      - With no history, the second gate waited until the first finished.

### Call 3

Command:
    cat >> tests/test_machine.py <<'EOF'


    @pytest.mark.portable
    @pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    def test_a_fit_gate_waiting_on_cores_keeps_the_turn_from_those_behind(mod) -> None:
        """370 D1: a fit gate ahead in line waiting for cores keeps a free turn from every ticket
        behind it, as it did when it held a turn, so a fixed gate behind never starts first; waiting on
        anything else, or with no free turn, it keeps nothing past its own slots."""
        fixed = _tt("g", "gate", 7, True)
        every = set(range(10))
        for cause, starts in (("cpu", False), ("slots", True), (None, True)):
            ahead = {**_tt("f", "gate", 2, False), "cause": cause}
            plan = mod.take_plan([ahead, fixed], "g", every, 10, 1)
            assert (plan is not None) is starts, (cause, plan)
        ahead = {**_tt("f", "gate", 2, False), "cause": "cpu"}
        # An accept behind can't take the turn either; it takes from the rest.
        assert mod.take_plan([ahead, _t("c", "accept", 7)], "c", every, 10, 1) == list(range(3, 10))
        assert mod.take_plan([ahead, _t("c", "accept", 8)], "c", every, 10, 1) is None
        # A gate needing a turn ahead of it is untouched: it already holds the turn back.
        held = {**_tt("h", "gate", 2, True), "cause": "cpu"}
        assert mod.take_plan([held, _t("c", "accept", 8)], "c", every, 10, 1) == list(range(2, 10))


    def test_a_fixed_gate_never_starts_ahead_of_a_fit_gate_waiting_on_cores(
        tmp_path, monkeypatch
    ) -> None:
        """370 D1: behind a landing's fit gate whose ticket says `cpu`, a gate with no history waits
        rather than start on the free turn; it holds nothing."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        where = _common(root)
        token, fd = factory._take_ticket(where, "002-head", "land", 0, "gate", 2, False)
        try:
            factory._note_ticket(where, token, cores=4.0)
            factory._note_cause(where, token, "cpu")
            with (
                pytest.raises(factory.SlotWaitExpired),
                factory.machine_slots(root, machine, "008-x", "gate"),
            ):
                raise AssertionError("it started ahead of the landing's gate waiting for cores")
        finally:
            factory._drop_ticket(where, token, fd)
        assert _holds(root) == []
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "keeps_the_turn_from_those_behind or never_starts_ahead_of_a_fit" 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_fit_gate_waiting_on_cores_keeps_the_turn_from_those_behind[factory]
    FAILED tests/test_machine.py::test_a_fit_gate_waiting_on_cores_keeps_the_turn_from_those_behind[records]
    FAILED tests/test_machine.py::test_a_fixed_gate_never_starts_ahead_of_a_fit_gate_waiting_on_cores
    3 failed, 287 deselected in 9.81s

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for p in ["plugins/factory/scripts/factory.py", "scripts/factory_records.py"]:
        f = Path(p); t = f.read_text()
        old = '''        if strict and len(avail) < ticket["weight"]:
                continue
            left -= set(avail)
        return None'''
        new = '''        if strict and len(avail) < ticket["weight"]:
                continue
            left -= set(avail)
            if ticket["kind"] == "gate" and not turn and ticket.get("cause") == "cpu":
                left -= set(slot_pick("gate", 1, left, slots, gate_jobs))
        return None'''
        assert t.count(old) == 1, p
        t = t.replace(old, new)
        f.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "keeps_the_turn_from_those_behind or never_starts_ahead_of_a_fit" 2>&1 | tail -3
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 287 deselected in 0.80s

### Call 5

Command:
    grep -n "may wait for. Pure; \`factory_records.py\` keeps a copy, pinned" plugins/factory/scripts/factory.py; grep -n "factory.py\`'s \`take_plan()\`" scripts/factory_records.py; grep -n "takes the slots past the turns first, as an accept does" plugins/factory/README.md
Exit: 0
Output:
    5001:    may wait for. Pure; `factory_records.py` keeps a copy, pinned."""
    1904:    """`factory.py`'s `take_plan()`: the slots ticket `mine` takes now, or None while it waits."""
    349:  takes the slots past the turns first, as an accept does, and a check inside an agent's session

### Call 6

Command:
    sed -n 346,352p plugins/factory/README.md && python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    old = "    may wait for. Pure; `factory_records.py` keeps a copy, pinned.\"\"\""
    new = ("    may wait for. A fit gate ahead waiting for cores (`turn` False, `cause` `cpu`) also keeps a\n"
           "    free turn from those behind it, as it did when it took one (370 D1). Pure;\n"
           "    `factory_records.py` keeps a copy, pinned.\"\"\"")
    assert t.count(old) == 1
    f.write_text(t.replace(old, new))
    f = Path("scripts/factory_records.py"); t = f.read_text()
    old = "    \"\"\"`factory.py`'s `take_plan()`: the slots ticket `mine` takes now, or None while it waits.\"\"\""
    new = ("    \"\"\"`factory.py`'s `take_plan()`: the slots ticket `mine` takes now, or None while it waits;\n"
           "    a fit gate ahead waiting for cores keeps a free turn from those behind it.\"\"\"")
    assert t.count(old) == 1
    f.write_text(t.replace(old, new))
    EOF
Exit: 0
Output:
      cores a step ahead in line waits for count as in use for every step behind it, so a light step
      never overtakes a heavy one on CPU. A gate admitted by fit takes no turn: its cores already
      bound it, so two gates whose cores fit together run at once under the default `gate_jobs`; it
      takes the slots past the turns first, as an accept does, and a check inside an agent's session
      keeps its turn. With no history, too little, no reading
      (Windows has none) or a reading that fails, even mid-wait, it falls back to its fixed weight
      exactly as before. Either way it is told its fixed weight's share in `SDLC_CPUS`, so a check

### Call 7

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path(".sdlc/work/370-gates-share-the-turn/plan.md"); t = f.read_text()
    old = "4. **Docs (R11)** and `checks.md`."
    new = """4. **Docs (R11)** and `checks.md`.
    5. **D1, decided after round 1: a fit gate waiting for cores keeps a free turn from those behind
       it.** In `take_plan()` (both modules), a gate ticket ahead with `turn` false and `cause` `cpu`,
       once it has claimed its slots, also removes the lowest free turn from what the tickets behind
       it may take, at the same point it claims (so under `strict` only when its whole weight fits).
       That is the turn it would have claimed before this change, so a fixed gate behind a landing's
       fit gate waiting on cores waits, as it did. Tests:
       `test_a_fit_gate_waiting_on_cores_keeps_the_turn_from_those_behind` (both modules) and
       `test_a_fixed_gate_never_starts_ahead_of_a_fit_gate_waiting_on_cores`; README's measured-fit
       paragraph says it."""
    assert t.count(old) == 1
    f.write_text(t.replace(old, new))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 8

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py
Exit: 0
Output:
    ........................................................................ [ 16%]
    ........................................................................ [ 32%]
    ........................................................................ [ 49%]
    ........................................................................ [ 65%]
    ........................................................................ [ 82%]
    ........................................................................ [ 98%]
    .......                                                                  [100%]
    439 passed in 167.56s (0:02:47)

### Call 9

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_machine.py && uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_machine.py
Exit: 0
Output:
    3 files already formatted
    All checks passed!

### Call 10

Command:
    sh /tmp/sdlc-370/check-r11.sh
Exit: 0
Output:
    (Bash completed with no output)

