# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3d4a9487-198e-4f37-b8df-6f0eeceea1a7
Task: rework

### Call 1

Command:
    sed -n 2440,2530p tests/test_archive.py; sed -n 2560,2615p tests/test_archive.py
Exit: 0
Output:
        folder = f".sdlc/work/{name}"
        return name, folder, _git(root, "show", f"{name}:{folder}/intent.md")


    def _idle_fields(lead: dict) -> dict:
        return {k: v for k, v in lead.items() if k.startswith("idle_")}


    def test_close_splits_a_factory_changes_idle(tmp_path, gh, monkeypatch) -> None:
        """343 R4: the five `idle_*` fields, each from its record: the decision 11:05 to 11:10, the
        person asked 10:22 to 10:25, round 1's gate and slot (never round 3's, after ready), the rest
        what is left; they add up to `idle`, and every other field is as it was. Opened at 10:25,
        after the first run, the clock starts there, as `lead_time()`'s does: the dialog before it is
        no idle time, and idle is 10:25 to 10:30 and the decision's 5 minutes."""
        monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
        monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
        root = _repo(tmp_path)
        name, folder, text = _idle_shipped(root, monkeypatch)
        line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [IDLE_ASKED, ASKED])
        assert missing is None

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_archive.py"); t = p.read_text()
    anchor = "def test_no_idle_split_without_run_times_events_or_by_hand("
    new = '''# 359: a gate's wait inside idle, 10:26 to 10:30, two minutes for slots then two for memory, and
    # an accept's inside the ready wait, 11:41 to 11:47, three and three.
    MACHINE_WAITS = (
        '{"step": "gate", "kind": "gate", "since": "2026-10-01T10:26:00Z", '
        '"until": "2026-10-01T10:30:00Z", "pool": 120, "memory": 120, "took": true}\\n'
        '{"step": "accept", "kind": "accept", "since": "2026-10-01T11:41:00Z", '
        '"until": "2026-10-01T11:47:00Z", "pool": 180, "memory": 180, "took": true}\\n'
    )


    def test_close_splits_the_machines_waits_from_the_branch(tmp_path, gh, monkeypatch) -> None:
        """359 R12, R13: close reads the branch's `runs/machine-waits.jsonl` into both splits: the
        row inside idle as `idle_pool` and `idle_memory`, the row inside the ready wait as `wait_pool`
        and `wait_memory`; round 1's gate `Waited:` minute is the rows', so `idle_slot` is 0; and
        each split still adds up to its part."""
        monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
        monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
        root = _repo(tmp_path)
        files = {**FACTORY_FILES, "runs/costs.jsonl": IDLE_COSTS, "runs/land-times.jsonl": LAND_TIMES,
                 **ROUND_GATES, "runs/machine-waits.jsonl": MACHINE_WAITS}  # fmt: skip
        name = _lead_shipped(root, monkeypatch, "2026-10-01T09:00Z", files)
        folder = f".sdlc/work/{name}"
        text = _git(root, "show", f"{name}:{folder}/intent.md")
        line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [IDLE_ASKED])
        assert missing is None
        lead = _lead([line])
        assert _idle_fields(lead) == {
            "idle_decide": 5, "idle_asked": 3, "idle_pool": 2, "idle_memory": 2, "idle_gate": 2,
            "idle_slot": 0, "idle_rest": 1,
        }, line  # fmt: skip
        assert sum(_idle_fields(lead).values()) == lead["idle"] == 15
        waits = {k: v for k, v in lead.items() if k.startswith("wait_")}
        assert (waits["wait_pool"], waits["wait_memory"], waits["wait_rest"]) == (3, 3, 14), line
        assert sum(waits.values()) == lead["ready_wait"] == 20


    '''
    assert t.count(anchor) == 1
    t = t.replace(anchor, new + anchor)
    p.write_text(t)
    EOF
    grep -n "^MACHINE_WAITS" tests/test_archive.py; uv run --group dev pytest -q tests/test_archive.py -k machines_waits_from -p no:randomly 2>&1 | tail -3
Exit: 0
Output:
    2643:MACHINE_WAITS = (
    .                                                                        [100%]
    1 passed, 189 deselected in 1.35s

### Call 3

Command:
    cp scripts/closing.py /tmp/claude-501/closing.bak && python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py"); t = p.read_text()
    t = t.replace('        **records.machine_spans(records.machine_waits(show(records.MACHINE_WAITS))),\n', '')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_archive.py -k machines_waits_from -p no:randomly 2>&1 | tail -1; cp /tmp/claude-501/closing.bak scripts/closing.py && python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py"); t = p.read_text()
    a = '''"pool": waits["pool"],
                 "memory": waits["memory"]}'''
    assert a in t
    t = t.replace(a, '}')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_archive.py -k machines_waits_from -p no:randomly 2>&1 | tail -1; cp /tmp/claude-501/closing.bak scripts/closing.py && git diff --stat scripts/closing.py
Exit: 0
Output:
    1 failed, 189 deselected in 0.88s
    1 failed, 189 deselected in 0.89s
     scripts/closing.py | 15 +++++++++------
     1 file changed, 9 insertions(+), 6 deletions(-)

### Call 4

Command:
    cat >> tests/test_machine.py <<'EOF'


    def test_a_second_wait_adds_a_row_and_keeps_the_first(tmp_path, monkeypatch) -> None:
        """359 R10: each wait of a change's steps adds its own row; a later one never rewrites an
        earlier one."""
        root, _, _ = _step_change(tmp_path, monkeypatch, "check")
        folder = root / ".sdlc" / "work" / NAME
        with _busy_for(root, 6, 0.6):
            STEPS["check"](root)
        first = (folder / factory.MACHINE_WAITS).read_text(encoding="utf-8")
        with _busy_for(root, 6, 0.6):
            STEPS["check"](root)
        text = (folder / factory.MACHINE_WAITS).read_text(encoding="utf-8")
        assert text.startswith(first) and len(_rows(folder)) == 2, text
    EOF
    cat >> tests/test_gate_queue.py <<'EOF'


    def test_a_wait_that_switches_cause_says_so_and_splits_its_seconds(tmp_path, monkeypatch) -> None:
        """359 R2, R10: a step that waits for a slot, then, once it is free, for memory, rewrites its
        ticket's cause each time it changes, and its row splits its seconds between the two."""
        root = _repo(tmp_path)
        folder = tmp_path / "folder"
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.1)
        reads = iter([True, True, True, True])
        monkeypatch.setattr(factory, "_short_of_memory", lambda: next(reads, False))
        noted, real = [], factory._note_cause

        def note(where, token, cause):
            real(where, token, cause)
            path = where / factory.TICKET_NAME.format(token)
            noted.append((cause, json.loads(path.read_text(encoding="utf-8"))["cause"]))

        monkeypatch.setattr(factory, "_note_cause", note)
        holder = _holder(root, tmp_path, seconds=1.0)
        try:
            with factory.machine_slots(
                root, factory.machine_of(1, 1), NAME, step="gate", record=folder
            ) as (slot, waited):
                assert slot == 0 and waited > 0
        finally:
            holder.wait(timeout=30)
        assert noted == [("slots", "slots"), ("memory", "memory")], noted
        [row] = [json.loads(ln) for ln in (folder / factory.MACHINE_WAITS).read_text().splitlines()]
        assert row["pool"] > 0 and row["memory"] > 0, row
    EOF
    uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py -k "second_wait_adds or switches_cause" -p no:randomly 2>&1 | tail -3
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 174 deselected in 3.70s

### Call 5

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py"); t = p.read_text()
    anchor = "def test_a_card_says_its_step_waits_for_the_machine(repo) -> None:"
    new = '''def test_reading_the_machine_opens_no_slot_lock(repo, monkeypatch) -> None:
        """359 R7, R16: reading the machine tries the holds' locks alone: neither `machine_use()` nor
        the board's state opens a slot lock, which a step would then find taken."""
        machine = _pool_of(repo, 4)
        slot = re.compile(re.escape(factory.SLOT_NAME).replace(r"\\{\\}", r"\\d+") + "$")
        opened, real = [], os.open

        def spy(path, *a, **k):
            opened.append(Path(path).name)
            return real(path, *a, **k)

        with factory.machine_slots(repo, machine, "003-draft-export", "agent", step="agent"):
            monkeypatch.setattr(os, "open", spy)
            try:
                used = sdlc.machine_use(repo)
                board.state(repo)
            finally:
                monkeypatch.setattr(os, "open", real)
        assert used["used"] == 1
        assert any(n.startswith("sdlc-factory-gate-hold-") for n in opened), opened
        assert not [n for n in opened if slot.match(n)], opened


    '''
    assert t.count(anchor) == 1
    t = t.replace(anchor, new + anchor)
    # nit: assert call sites
    old = '''    body = re.search(r"function machineWait\\(w\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        assert "h(" in body and "innerHTML" not in body'''
    assert old in t, "nit"
    t = t.replace(old, old + '''
        card = re.search(r"function card\\(c\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        assert "machineWait(c.machine_wait)" in card, "the card draws its wait"
        render = re.search(r"function render\\(st\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        assert "gateQueue(st.gate_queue, st.machine)" in render, "the strip is given the pool"''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "opens_no_slot_lock or machine_lines" -p no:randomly 2>&1 | tail -3
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 478 deselected in 0.83s

### Call 6

Command:
    python3 -c "
    import re
    s='sdlc-factory-gate-{}.lock'
    r=re.compile(re.escape(s).replace(r'\{\}', r'\d+') + '$')
    print(r.pattern, bool(r.match('sdlc-factory-gate-3.lock')), bool(r.match('sdlc-factory-gate-hold-1-ab.lock')))"
Exit: 0
Output:
    sdlc\-factory\-gate\-\d+\.lock$ True False

### Call 7

Command:
    cat >> tests/test_retro.py <<'EOF'


    def test_memory_dominates_when_it_held_the_more() -> None:
        """359 R15: with more seconds waiting for memory than for slots, `memory` dominates, and the
        report says so."""
        row = {"step": "agent", "pool": 10.0, "memory": 50.0, "unknown": 0.0}
        machine = sdlc.retro._machine_waits([{"machine_waits": [row]}])
        assert machine["dominant"] == "memory" and machine["per_change"] == 60.0, machine
        text = "\n".join(sdlc.retro._machine_text(machine))
        assert "slots 10s, memory 50s" in text and "memory dominates" in text, text
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "memory_dominates" -p no:randomly 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 345 deselected in 0.50s

### Call 8

Command:
    grep -n "nothing was recorded\|nothing recorded\|folder as it was\|the folder as it" plugins/factory/scripts/*.py plugins/factory/README.md docs/REFERENCE.md tests/*.py | head -20
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1483:    # the wait, a refusal with nothing recorded (R8).
    plugins/factory/scripts/landing.py:1493:        why = f"{e}, so no check ran and nothing was recorded"
    plugins/factory/scripts/factory.py:7740:    # the session ends; past the wait, a problem, the folder as it was (R8).
    plugins/factory/scripts/factory.py:7971:    # problem with nothing recorded (R8).
    plugins/factory/scripts/factory.py:8407:    machine's pool at `land` (355 R4): past the wait, a refusal with nothing recorded (R8)."""
    plugins/factory/scripts/factory.py:8424:        why = f"{e}, so no check ran and nothing was recorded"
    plugins/factory/scripts/factory.py:8451:    `sdlc.py accept`'s JSON with the `verdict`, `attempt` and `to`; or why nothing was recorded."""
    tests/test_base_ci.py:362:    """235 R24: a home that is no repo gives `unknown` and leaves the folder as it was, and the
    tests/test_factory_gate.py:1120:    """155 R5: a green `check` writes no record, leaves the folder as it was, and `verdicts`
    tests/test_machine.py:909:        assert "nothing was recorded" in out["refusals"][0], out
    tests/test_sdlc.py:3233:    """R2: each refusal leaves the folder as it was."""
    tests/test_sdlc.py:3299:    """307 R6: each refusal leaves the folder as it was, and says why."""

### Call 9

Command:
    sed -n 1481,1484p plugins/factory/scripts/landing.py; sed -n 7737,7741p plugins/factory/scripts/factory.py; sed -n 7968,7972p plugins/factory/scripts/factory.py; sed -n 8405,8408p plugins/factory/scripts/factory.py; sed -n 8449,8452p plugins/factory/scripts/factory.py
Exit: 0
Output:
        # the wait, a refusal with nothing recorded (R8).
        machine = factory.load_config(root)[0]["machine"]
            session, how = str(uuid.uuid4()), "--session-id"
        # The session's weight in the machine's pool (355 R4), taken once nothing that needs no hold
        # is left to refuse it, before the screenshots and anything the run records, and held until
        # the session ends; past the wait, a problem, the folder as it was (R8).
        level = "land" if task in LAND_TASKS else "normal"
            target = run / "intents" / f"{seed}.md"
        cfg, _ = load_config(main)
        # Its weight in the machine's pool (355 R4), before anything is written; past the wait, a
        # problem with nothing recorded (R8).
        try:
        the landing's commit it records the landing step `checks` (`_record_land()`), for the board;
        after, `recheck`, its own step after the gate. Both after it holds an accept's weight in the
        machine's pool at `land` (355 R4): past the wait, a refusal with nothing recorded (R8)."""
        folder, refusal = find_change(root, ident)
        `SDLC_CPUS`, and add the attempt on `build` to `build/land-accept.md`, vouched: what
        `cmd_accept()` and `cmd_precheck()` both run, each holding its weight in the machine's pool.
        `sdlc.py accept`'s JSON with the `verdict`, `attempt` and `to`; or why nothing was recorded."""
        path = accept_path(folder)

### Call 10

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(f, pairs):
        p = Path(f); t = p.read_text()
        for a, b in pairs:
            assert t.count(a) == 1, (f, a)
            t = t.replace(a, b)
        p.write_text(t)
    rep("plugins/factory/scripts/landing.py", [
     ("""    # An accept's weight in the machine's pool (355 R4), its wait never in `since` (R9); past
        # the wait, a refusal with nothing recorded (R8).""",
      """    # An accept's weight in the machine's pool (355 R4), its wait never in `since` (R9); past
        # the wait, a refusal with no attempt recorded (R8), only the wait's own row (359 R10)."""),
     ('''        why = f"{e}, so no check ran and nothing was recorded"''',
      '''        why = f"{e}, so no check ran and no attempt was recorded"'''),
    ])
    rep("plugins/factory/scripts/factory.py", [
     ("""    # the session ends; past the wait, a problem, the folder as it was (R8).""",
      """    # the session ends; past the wait, a problem, the folder as it was but for the wait's row
        # (R8, 359 R10)."""),
     ("""    machine's pool at `land` (355 R4): past the wait, a refusal with nothing recorded (R8).\"\"\"""",
      """    machine's pool at `land` (355 R4): past the wait, a refusal with no attempt recorded (R8),
        only the wait's own row (359 R10).\"\"\""""),
     ('''        why = f"{e}, so no check ran and nothing was recorded"''',
      '''        why = f"{e}, so no check ran and no attempt was recorded"'''),
    ])
    rep("tests/test_machine.py", [
     ('''        assert "nothing was recorded" in out["refusals"][0], out''',
      '''        assert "no attempt was recorded" in out["refusals"][0], out'''),
    ])
    EOF
    grep -rn "so no check ran and nothing was recorded\|nothing was recorded" tests plugins docs scripts | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py:8453:    `sdlc.py accept`'s JSON with the `verdict`, `attempt` and `to`; or why nothing was recorded."""

### Call 11

Command:
    grep -n "as six fields\|as five fields" docs/REFERENCE.md; sed -n 1750,1762p docs/REFERENCE.md; sed -n 1784,1792p docs/REFERENCE.md
Exit: 0
Output:
    each factory run left in its change's own commit (the gate records `build/round-<N>.gate.md` and
    `build/land-<n>.gate.md`, `runs/step.md`, `runs/land-step.md`, `runs/land-train.md`,
    `runs/land-times.jsonl`, `runs/ejections.jsonl`, `build/land-accept.md` and `conflicts.md`) and
    from its `Sdlc-Landed`. `factory` and `by_hand` are as in `autonomy`; a change built by hand is in
    no other figure. Every figure carries `n`, and a rate, share, median or percentile is null when
    `n` is 0. `gates.window` and `gates.previous` (the window before this one; null with no
    retrospective before it) give the `round` and `land` gates' attempts, each its `seconds` and
    `wait` (the slot wait and any memory wait before it, each attempt's `Waited:` line) as `n`, `median`
    and nearest-rank `p85`, and `round_check` the same over the round attempts that ran
    `commands.round_check` (their `Scope: round` line); an attempt from before `Waited:` counts in
    `seconds` alone, and the hand gate's `build/gate.md` is in neither. `round_check`, over the landed
    `unreviewed=` is a count above 0 (`with_paths`, and `paths`, their sum), `unknown`, or 0
    (`none`); a landing from before the field is missing, `unreviewed not recorded`. Mends aren't
    counted here: `autonomy.spurious_stops` gives them, a build's apart from a landing's. `changes`,
    each change's own figures, is printed only with `--metrics`. The report's *Speed* section shows the
    gates and the landing, and its *Quality* section the red gates, depth and unreviewed landings, with
    no factory change a sentence saying so.

    Its `simplicity.workarounds` counts what the process didn't plan for, from history alone, so
    nobody logs a workaround by hand. Every first-parent commit on the base branch in the window (from

### Call 12

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md"); t = p.read_text()
    for a, b in [
     ("`ready_wait` by what it waited on, as six fields right after it:", "`ready_wait` by what it waited on, as fields right after it:"),
     ("splits `idle` the same way, as five fields right after `idle=`:", "splits `idle` the same way, as fields right after `idle=`:"),
     ("""`runs/land-times.jsonl`, `runs/ejections.jsonl`, `build/land-accept.md` and `conflicts.md`) and
    from its `Sdlc-Landed`.""",
      """`runs/land-times.jsonl`, `runs/ejections.jsonl`, `runs/machine-waits.jsonl`,
    `build/land-accept.md` and `conflicts.md`) and from its `Sdlc-Landed`."""),
     ("""`seconds` alone, and the hand gate's `build/gate.md` is in neither.""",
      """`seconds` alone, and the hand gate's `build/gate.md` is in neither. `machine` is those changes'
    waits for the machine, by step and by cause, from `runs/machine-waits.jsonl` (*Metrics*)."""),
     ("""The report's *Speed* section shows the
    gates and the landing,""",
      """The report's *Speed* section shows the
    gates, the landing and the waits for the machine,"""),
    ]:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
Exit: 0
Output:
    All checks passed!
    211 files already formatted

### Call 13

Command:
    uv run --group dev pytest -q -n 1 tests/test_machine.py tests/test_gate_queue.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 40%]
    ........................................................................ [ 81%]
    ................................                                         [100%]
    176 passed in 63.54s (0:01:03)

### Call 14

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "split or machine or lead"
Exit: 0
Output:
    ............                                                             [100%]
    12 passed, 178 deselected in 11.66s

### Call 15

Command:
    uv run --group dev pytest -q tests/test_board.py -k "gate_queue or strip_names or band_shows or reading_the_machine or opens_no_slot_lock or waits_for_the_machine or machine_lines or park_on_the_machine or parked or render_key or writes_nothing"
Exit: 0
Output:
    .............                                                            [100%]
    13 passed, 467 deselected in 6.34s

### Call 16

Command:
    uv run --group dev pytest -q -n 1 tests/test_retro.py tests/test_metrics.py tests/test_feature_map.py tests/test_suite_shape.py -k "machine or cause or split or pipeline or documented or fixture or feature or memory_dominates"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....................................................                     [100%]
    52 passed in 41.65s

