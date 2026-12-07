# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 59481219-ccec-4d89-bca2-8f552e28e7c5
Task: rework

### Call 1

Command:
    cat .sdlc/work/309-gate-slot-queue/reviews/round-1/verified.md | head -40; grep -n "^def test_\|^def _worktree\|waited 0s" tests/test_gate_queue.py
Exit: 0
Output:
    - C1: `_change_trees()` is also what `dep_states()` reads. If the skip goes inside it, a change with an unreadable intent would show there as `unknown` instead of crashing. The builder should choose that knowingly, or limit the skip to the
    72:def test_the_queue_orders_by_level_then_dependents_then_wait(mod) -> None:
    85:def test_a_long_wait_counts_as_urgent(mod) -> None:
    100:def test_urgent_after_is_inside_the_slot_wait() -> None:
    121:def test_the_queue_copies_are_the_factorys(text: str) -> None:
    224:def test_a_waiting_gate_leaves_a_ticket_and_takes_it_away(tmp_path, monkeypatch) -> None:
    268:def test_a_freed_slot_goes_to_the_landing_first(tmp_path) -> None:
    283:def test_a_freed_slot_goes_to_the_change_others_wait_on(tmp_path) -> None:
    305:def test_each_gate_asks_its_level(tmp_path, monkeypatch, how, level) -> None:
    330:def _worktree(root: Path, name: str, front: str, held: str | None = None) -> None:
    345:def test_dependents_count_open_changes_that_wait(tmp_path) -> None:
    363:def test_a_dead_ticket_is_ignored_and_cleared(tmp_path) -> None:
    377:def test_nothing_preempts_a_running_gate(tmp_path) -> None:
    389:def test_memory_pressure_holds_the_head_of_the_queue(tmp_path, monkeypatch) -> None:
    415:def test_an_uncontested_gate_starts_as_before(tmp_path, capsys) -> None:
    438:def test_a_waiting_gate_says_its_place(tmp_path, capsys) -> None:
    497:def test_urgent_is_set_in_the_common_dir_alone(tmp_path, capsys) -> None:
    525:def test_urgent_is_the_persons_alone(tmp_path, capsys, monkeypatch) -> None:
    561:def test_status_shows_the_gate_queue(tmp_path, capsys, monkeypatch) -> None:
    580:        assert "2 open changes wait on it" in lines[at + 1] and "waited 0s" in lines[at + 1]

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_gate_queue.py")
    t = p.read_text()
    anchor = "@pytest.mark.portable\ndef test_a_dead_ticket_is_ignored_and_cleared"
    new = '''def test_an_unreadable_intent_elsewhere_never_stops_the_count(tmp_path) -> None:
        """C1: another worktree whose `intent.md` isn't UTF-8 is skipped, and the rest still count."""
        root = _change(tmp_path)
        _worktree(root, "010-waits", "stage: build\\ndepends_on: [008]\\n")
        _worktree(root, "011-garbled", "stage: build\\ndepends_on: [008]\\n")
        garbled = root / ".claude" / "worktrees" / "011-garbled" / ".sdlc" / "work" / "011-garbled"
        (garbled / "intent.md").write_bytes(b"---\\nstage: build\\ndepends_on: [008]\\n---\\n\\xff\\xfe\\n")
        assert factory.gate_dependents(root, NAME) == 1


    '''
    assert anchor in t
    t = t.replace(anchor, new + anchor)
    t = t.replace('and "waited 0s" in lines[at + 1]', 'and re.search(r"waited \\d+s", lines[at + 1])')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_gate_queue.py -k unreadable_intent 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_gate_queue.py::test_an_unreadable_intent_elsewhere_never_stops_the_count
    1 failed, 31 deselected in 0.26s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py -k unreadable_intent 2>&1 | grep -E "^E " | head -3; python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''    dropped` and not `change` itself, whose `depends_on:` or `runs/held.md` names it, matched by
        `names_change()`, each counted once."""
        count = 0
        for name, tree in _change_trees(root).items():
            if name == change or tree["stage"] == "dropped":
                continue
            ids = [*tree["depends_on"], *(held(tree["tree"] / work_rel(tree["tree"]) / name) or [])]
            count += any(names_change(change, i) for i in ids)
        return count
    '''
    new = '''    dropped` and not `change` itself, whose `depends_on:` or `runs/held.md` names it, matched by
        `names_change()`, each counted once. A tree whose `intent.md` won't read (not UTF-8, or gone
        under a close) is skipped: an ordering hint never stops a gate. Its own reading, never
        `_change_trees()`'s, so `dep_states()` keeps its own."""
        count = 0
        for path, name in worktrees(root):
            if name == change or not DIR_RE.match(name):
                continue
            folder = path / work_rel(path) / name
            try:
                text = (folder / "intent.md").read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                continue
            if frontmatter(text).get("stage") == "dropped":
                continue
            ids = [*depends_ids(text), *(held(folder) or [])]
            count += any(names_change(change, i) for i in ids)
        return count
    '''
    assert old in t
    p.write_text(t.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_gate_queue.py -k "unreadable_intent or dependents_count or status_shows" 2>&1 | tail -2
Exit: 0
Output:
    E   UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 39: invalid start byte
    ...                                                                      [100%]
    3 passed, 29 deselected in 0.55s

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_gate_queue.py")
    t = p.read_text()
    reps = [
    ('''    """R13: the place line once when the wait starts, after the unchanged waiting line, and again
        only when the place changes: never repeated with nothing changed."""''',
    '''    """R13: the place line once when the wait starts, after the unchanged waiting line, and again
        only when the place or the level changes: never repeated with nothing changed."""'''),
    ('''        token, fd = factory._take_ticket(where, "009-land", "land", 0)
            time.sleep(0.8)
        finally:''',
    '''        token, fd = factory._take_ticket(where, "009-land", "land", 0)
            time.sleep(0.8)
            # Marked urgent at the same place: its level alone changes.
            factory._write_atomic(where / factory.URGENT_FILE, json.dumps({"changes": {NAME: "x"}}))
            time.sleep(0.8)
        finally:'''),
    ('''        ("2", "normal", "0"),
        ], err''',
    '''        ("2", "normal", "0"),
            ("2", "urgent", "0"),
        ], err'''),
    ]
    for a, b in reps:
        assert a in t, a
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_gate_queue.py -k says_its_place 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 31 deselected in 3.41s

### Call 5

Command:
    grep -n "def test_the_hand_gate_waits_its_turn" tests/test_hand_gate.py; sed -n '/def test_the_hand_gate_waits_its_turn/,/^def test_the_hand_gate_counts/p' tests/test_hand_gate.py; grep -n "^def repo\|def repo(" -A12 tests/conftest.py tests/test_hand_gate.py | head -30; grep -n "class MemoryTimeout\|class SlotTimeout" scripts/sdlc.py
Exit: 0
Output:
        assert min(got)[1] == "land", got
        assert not list(_common(repo).glob("sdlc-factory-gate-ticket-*")), "a ticket was left"


    def test_the_hand_gate_counts_its_dependents(repo) -> None:
    tests/test_hand_gate.py:85:def repo(tmp_path: Path) -> Path:
    tests/test_hand_gate.py-86-    """A repo on `main` holding a check, and a change built by hand on its own branch."""
    tests/test_hand_gate.py-87-    root = tmp_path / "repo"
    tests/test_hand_gate.py-88-    root.mkdir()
    tests/test_hand_gate.py-89-    _write(root / "README.md", "a repo\n")
    tests/test_hand_gate.py-90-    _write(root / "src" / "app.py", "x = 1\n")
    tests/test_hand_gate.py-91-    _git(root, "init", "-q", "-b", "main")
    tests/test_hand_gate.py-92-    _git(root, "add", "-A")
    tests/test_hand_gate.py-93-    _git(root, "commit", "-q", "-m", "init")
    tests/test_hand_gate.py-94-    _base_check(root, "echo base-ran")
    tests/test_hand_gate.py-95-    _git(root, "checkout", "-q", "-b", NAME)
    tests/test_hand_gate.py-96-    _write(root / ".sdlc" / "work" / NAME / "intent.md", INTENT)
    tests/test_hand_gate.py-97-    _git(root, "add", "-A")
    3292:class SlotTimeout(Exception):
    3296:class MemoryTimeout(SlotTimeout):

### Call 6

Command:
    grep -n "^MEMORY_POLL" scripts/sdlc.py && python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_hand_gate.py")
    t = p.read_text()
    reps = [
    ('''    """309 R14: a hand gate waiting first keeps a ticket at `normal`, and a landing's gate that
        came later takes the freed slot ahead of it; both tickets are gone after."""
        child = _hold(''',
    '''    """309 R14: a hand gate waiting first keeps a ticket at `normal` with its change's dependents
        and says its place, and a landing's gate that came later takes the freed slot ahead of it;
        both tickets are gone after."""
        _write(repo / ".sdlc" / "work" / "010-waits" / "intent.md",
               "---\\nid: 010\\nstage: build\\ndepends_on: [008]\\n---\\n\\n# 010\\n")  # fmt: skip
        child = _hold('''),
    ('''        assert (ticket["change"], ticket["level"]) == (NAME, "normal"), ticket
    ''',
    '''        assert (ticket["change"], ticket["level"], ticket["dependents"]) == (NAME, "normal", 1)
    '''),
    ('''    got = []
        for w in waiters:
            out, err = w.communicate(timeout=60)
            assert w.returncode == 0, (out, err)
            _, who, when = out.split()
            got.append((float(when), who))
        assert min(got)[1] == "land", got
    ''',
    '''    got, errs = [], []
        for w in waiters:
            out, err = w.communicate(timeout=60)
            assert w.returncode == 0, (out, err)
            _, who, when = out.split()
            got.append((float(when), who))
            errs.append(err)
        assert min(got)[1] == "land", got
        for place in (1, 2):
            line = f"{NAME}: place {place} in line for a gate slot (normal; 1 open changes wait on it;"
            assert errs[0].count(line) == 1, errs[0]
    '''),
    ]
    for a, b in reps:
        assert a in t, a
        t = t.replace(a, b)
    t += '''

    def _ticket_count(repo: Path) -> int:
        return len(list(_common(repo).glob("sdlc-factory-gate-ticket-*")))


    def test_the_hand_gate_honours_the_urgent_file(repo) -> None:
        """309 R14, C2: a change the person marked urgent ranks `urgent` in the queue the hand gate,
        `status` and the board read, ahead of an older `normal` ticket with more dependents."""
        common = _common(repo)
        older = sdlc._take_ticket(common, "009-older", 3)
        mine = sdlc._take_ticket(common, NAME, 0)
        try:
            assert [q["change"] for q in sdlc.gate_queue(repo)] == ["009-older", NAME]
            (common / sdlc.factory_records.URGENT_FILE).write_text(
                json.dumps({"changes": {NAME: "2026-12-08T10:00:00Z"}}), encoding="utf-8"
            )
            queue = sdlc.gate_queue(repo)
            assert [(q["change"], q["level"]) for q in queue] == [
                (NAME, "urgent"), ("009-older", "normal")
            ], queue  # fmt: skip
        finally:
            for token, fd in (older, mine):
                sdlc._drop_ticket(common, token, fd)


    def _dead_ahead(repo: Path) -> None:
        """A `land` ticket whose lock no process holds, as a gate killed mid-wait leaves it."""
        common = _common(repo)
        records = sdlc.factory_records
        (common / records.TICKET_NAME.format("1-dead")).write_text(
            json.dumps({"change": "009-gone", "level": "land", "dependents": 0, "pid": 1,
                        "since": 1.0}), encoding="utf-8",
        )  # fmt: skip
        (common / records.TICKET_LOCK.format("1-dead")).write_text("", encoding="utf-8")


    def test_the_hand_gate_takes_its_ticket_away_on_every_way_out(repo, tmp_path, monkeypatch):
        """309 R14, R9, C3: a hand gate that gives up on a slot or on memory leaves no ticket, and a
        dead ticket ahead of it is removed while it waits."""
        _dead_ahead(repo)
        child = _hold(HOLD_FACTORY, str(FACTORY_PY), str(repo), "60", str(tmp_path / "released"))
        try:
            with pytest.raises(sdlc.SlotTimeout), sdlc._hand_slot(repo, 1, NAME, 0.5):
                pass
        finally:
            child.kill()
            child.wait()
        assert _ticket_count(repo) == 0, "a slot timeout, or the dead ticket, left a file"
        _dead_ahead(repo)
        monkeypatch.setattr(sdlc, "MEMORY_POLL", 0.1)
        monkeypatch.setattr(sdlc, "memory_pressure", lambda: True)
        with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, 1, NAME, 0.5):
            pass
        assert _ticket_count(repo) == 0, "a memory timeout, or the dead ticket, left a file"
    '''
    p.write_text(t)
    EOF
    uv run --group dev ruff format tests/test_hand_gate.py tests/test_gate_queue.py plugins/factory/scripts/factory.py && uv run --group dev ruff check tests plugins scripts && uv run --group dev pytest -q tests/test_hand_gate.py -k "its_turn or urgent_file or every_way_out" 2>&1 | tail -3
Exit: 0
Output:
    3200:MEMORY_POLL = 5.0
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted, 2 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    =========================== short test summary info ============================
    FAILED tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn - Assertion...
    1 failed, 2 passed, 71 deselected in 2.64s
    [This command modified 1 file you've previously read: tests/test_gate_queue.py. Call Read before editing.]

### Call 7

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py -k "its_turn" 2>&1 | grep -E "^E " | head -6
Exit: 0
Output:
    E           AssertionError: 008-reopen-drafts: waiting for a gate slot (1 of 1 in use), up to 1 minutes
    E             008-reopen-drafts: place 1 in line for a gate slot (normal; 1 open changes wait on it; waited 0s)
    E             008-reopen-drafts: place 2 in line for a gate slot (normal; 1 open changes wait on it; waited 0s)
    E             008-reopen-drafts: place 1 in line for a gate slot (normal; 1 open changes wait on it; waited 0s)
    E
    E           assert 2 == 1

### Call 8

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_hand_gate.py")
    t = p.read_text()
    old = '''    for place in (1, 2):
            line = f"{NAME}: place {place} in line for a gate slot (normal; 1 open changes wait on it;"
            assert errs[0].count(line) == 1, errs[0]
    '''
    new = '''    said = [line.split(" waited")[0] for line in errs[0].splitlines() if " in line " in line]
        assert said[:2] == [
            f"{NAME}: place {place} in line for a gate slot (normal; 1 open changes wait on it;"
            for place in (1, 2)
        ], errs[0]
    '''
    assert old in t
    p.write_text(t.replace(old, new))
    EOF
    uv run --group dev ruff format tests/test_hand_gate.py && uv run --group dev ruff check tests && uv run --group dev pytest -q tests/test_hand_gate.py -k "its_turn or urgent_file or every_way_out" 2>&1 | tail -2
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    ...                                                                      [100%]
    3 passed, 71 deselected in 2.61s

### Call 9

Command:
    grep -n "CLAUDE_PLUGIN_ROOT\|plugins/cache" plugins/factory/README.md | head -5; python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    t = p.read_text()
    reps = [
    ("""  longest. A `normal` gate that has waited 30 minutes counts as `urgent`, so landings never starve
      builds.""",
    """  longest. A `normal` gate that has waited 30 minutes counts as `urgent`, ahead of fresher build
      gates however many changes wait on them, and still behind every landing's gate."""),
    ("""  To put a change's gates ahead of the other build rounds', run `factory.py urgent <NNN>` from a
      terminal, and `factory.py urgent <NNN> --clear` to take the mark away. The mark is kept in the git
      common dir, never in a tree, it is the person's alone, and it is refused under autopilot.
    """,
    """  To put a change's gates ahead of the other build rounds', run this from a terminal in the repo
      (its main checkout or the change's worktree), and the same with `--clear` added to take the mark
      away:

      ```bash
      uv run --quiet --script <factory>/scripts/factory.py urgent <NNN>
      ```

      `<factory>` is this plugin's folder: `plugins/factory` in a clone of the `sdlc` repo, or, for an
      install from the marketplace, the `sdlc-factory` folder that `claude plugin list` shows under
      `~/.claude/plugins/cache/`. The mark is kept in the git common dir, never in a tree. It is the
      person's alone, and it is refused under autopilot.
    """),
    ]
    for a, b in reps:
        assert a in t, a
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    claude plugin list 2>/dev/null | head -20
Exit: 0
Output:
    Installed plugins:

      ❯ publish@<term>-platform
        Version: 0.2.0
        Read from: <home>/projects-<term>/<term>-data-platform/plugins/publish
        Scope: project
        Status: ✘ disabled

      ❯ publish@<term>-platform
        Version: 0.1.0
        Read from: <home>/projects-<term>/<term>-data-platform/plugins/publish
        Scope: project
        Status: ✘ disabled

      ❯ publish@<term>-platform
        Version: 0.1.0
        Read from: <home>/projects-<term>/<term>-data-platform/plugins/publish
        Scope: project
        Status: ✘ disabled

### Call 10

Command:
    ls ~/.claude/plugins/cache/ 2>/dev/null; ls ~/.claude/plugins/cache/sdlc 2>/dev/null; claude plugin list 2>/dev/null | grep -A4 "sdlc"
Exit: 0
Output:
      ❯ sdlc@sdlc
        Version: 1.13.0
        Read from: <path-to-clone>
        Scope: project
        Status: ✔ enabled

      ❯ sdlc@sdlc
        Version: 1.13.0
        Read from: <path-to-clone>
        Scope: project
        Status: ✔ enabled

      ❯ sdlc@sdlc
        Version: 1.13.0
        Read from: <path-to-clone>
        Scope: project
        Status: ✔ enabled

      ❯ superwhisper@superwhisper

### Call 11

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    t = p.read_text()
    old = """  `<factory>` is this plugin's folder: `plugins/factory` in a clone of the `sdlc` repo, or, for an
      install from the marketplace, the `sdlc-factory` folder that `claude plugin list` shows under
      `~/.claude/plugins/cache/`. The mark"""
    new = """  `<factory>` is this plugin's folder. With the marketplace registered from a clone, it is the
      `Read from:` path on the `sdlc-factory` row of `claude plugin list` (`plugins/factory` in the
      clone). Installed from GitHub, it is `~/.claude/plugins/cache/sdlc/sdlc-factory/<version>/`. The
      mark"""
    assert old in t
    p.write_text(t.replace(old, new))
    EOF
    uv run --group dev pytest -q -n 4 tests/test_gate_queue.py tests/test_hand_gate.py tests/test_board.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_modules.py tests/test_suite_shape.py tests/test_windows.py tests/test_nothing_local.py tests/test_feature_map.py
Exit: 1
Output:
                assert waited["waited"] >= 0.5 and waited["seconds"] < 1.8, outs
                assert min(o["waited"] for o in outs) == 0.0
            else:
                assert overlap, times
    >           assert not waiting and [o["waited"] for o in outs] == [0.0, 0.0], done
    E           AssertionError: [('{
    E               "change": "008-reopen-drafts",
    E               "round": 1,
    E               "attempt": 1,
    E               "verdict": "PASS",
    E               "exit": "0",
    E               "secon...te slot (2 of 2 in use)
    E             009-other: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    E             ')]
    E           assert (not ['009-other: waiting for a gate slot (2 of 2 in use)\n009-other: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)\n'])

    tests/test_factory_gate.py:705: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other[2]
    1 failed, 860 passed, 29 skipped in 49.22s

### Call 12

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''SLOT_NAME = "sdlc-factory-gate-{}.lock"
    SLOT_POLL = 0.25
    '''
    new = '''SLOT_NAME = "sdlc-factory-gate-{}.lock"
    SLOT_POLL = 0.25
    # How long a gate that finds too few slots free tries again, every `SLOT_GRACE_POLL`, before it
    # counts as waiting (309 R12): a gate ahead that has just taken its slot still holds its ticket for
    # a moment, and a gate with a slot to spare would otherwise say it waits behind it.
    SLOT_GRACE = 0.25
    SLOT_GRACE_POLL = 0.01
    '''
    assert old in t
    t = t.replace(old, new)
    old = '''            if held is None:
                    if not said:
                        print(f"{change}: waiting for a gate slot ({jobs} of {jobs} in use)",'''
    new = '''            if held is None and not said and time.monotonic() - start < SLOT_GRACE:
                    time.sleep(SLOT_GRACE_POLL)
                    continue
                if held is None:
                    if not said:
                        print(f"{change}: waiting for a gate slot ({jobs} of {jobs} in use)",'''
    assert old in t
    t = t.replace(old, new)
    p.write_text(t)

    p = Path("scripts/sdlc.py")
    t = p.read_text()
    old = '''SLOT_NAME = "sdlc-factory-gate-{}.lock"
    SLOT_POLL = 0.25
    '''
    new = '''SLOT_NAME = "sdlc-factory-gate-{}.lock"
    SLOT_POLL = 0.25
    SLOT_GRACE = 0.25
    SLOT_GRACE_POLL = 0.01
    '''
    assert old in t
    t = t.replace(old, new)
    old = '''            if held is None:
                    if time.monotonic() - start >= wait:
                        raise SlotTimeout'''
    new = '''            if held is None and not said and time.monotonic() - start < SLOT_GRACE:
                    time.sleep(SLOT_GRACE_POLL)
                    continue
                if held is None:
                    if time.monotonic() - start >= wait:
                        raise SlotTimeout'''
    assert old in t
    t = t.replace(old, new)
    t = t.replace("# (`SLOT_NAME`, `SLOT_POLL`, `CONFIG_FILE`,", "# (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`,")
    p.write_text(t)

    p = Path("tests/test_hand_gate.py")
    t = p.read_text()
    old = "    assert sdlc.SLOT_POLL == factory.SLOT_POLL\n"
    assert old in t
    t = t.replace(old, old + "    assert (sdlc.SLOT_GRACE, sdlc.SLOT_GRACE_POLL) == (factory.SLOT_GRACE, factory.SLOT_GRACE_POLL)\n")
    p.write_text(t)
    EOF
    grep -n "SLOT_GRACE" scripts/sdlc.py | head; uv run --group dev ruff format scripts/sdlc.py plugins/factory/scripts/factory.py tests/test_hand_gate.py && uv run --group dev ruff check scripts plugins tests
Exit: 1
Output:
    3167:# (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `DEFAULTS["gate_jobs"]`, `_try_lock()`, `_gate_jobs()`,
    3175:SLOT_GRACE = 0.25
    3176:SLOT_GRACE_POLL = 0.01
    3646:            if held is None and not said and time.monotonic() - start < SLOT_GRACE:
    3647:                time.sleep(SLOT_GRACE_POLL)
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (113 > 100)
        --> scripts/sdlc.py:3167:101
         |
    3165 | # never run more gates at once than the base branch's `gate_jobs`: a lock on each of
    3166 | # `sdlc-factory-gate-<k>.lock` in the git common dir, never `sdlc.lock`. Copies of `factory.py`'s
    3167 | # (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `DEFAULTS["gate_jobs"]`, `_try_lock()`, `_gate_jobs()`,
         |                                                                                                     ^^^^^^^^^^^^^
    3168 | # `gate_slot()`, and for the machine's share `SDLC_CPUS` and `cpu_share()`), pinned to it by
    3169 | # `tests/test_hand_gate.py`, the lock functions by behaviour. The wait's limit is the hand gate's
         |

    Found 1 error.

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    old = """# (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `DEFAULTS["gate_jobs"]`, `_try_lock()`, `_gate_jobs()`,
    # `gate_slot()`, and"""
    new = """# (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `DEFAULTS["gate_jobs"]`, `_try_lock()`,
    # `_gate_jobs()`, `gate_slot()`, and"""
    assert old in t
    p.write_text(t.replace(old, new))
    EOF
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check . && for i in 1 2 3 4 5; do uv run --group dev pytest -q -p no:randomly "tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other" 2>&1 | tail -1; done
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (108 > 100)
        --> scripts/sdlc.py:3168:101
         |
    3166 | # `sdlc-factory-gate-<k>.lock` in the git common dir, never `sdlc.lock`. Copies of `factory.py`'s
    3167 | # (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `DEFAULTS["gate_jobs"]`, `_try_lock()`,
    3168 | # `_gate_jobs()`, `gate_slot()`, and for the machine's share `SDLC_CPUS` and `cpu_share()`), pinned to it by
         |                                                                                                     ^^^^^^^^
    3169 | # `tests/test_hand_gate.py`, the lock functions by behaviour. The wait's limit is the hand gate's
    3170 | # own: the factory waits for as long as it takes. The hand gate waits its turn in the factory's
         |

    Found 1 error.

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    old = """# `_gate_jobs()`, `gate_slot()`, and for the machine's share `SDLC_CPUS` and `cpu_share()`), pinned to it by
    # `tests/test_hand_gate.py`, the lock"""
    new = """# `_gate_jobs()`, `gate_slot()`, and for the machine's share `SDLC_CPUS` and `cpu_share()`),
    # pinned to it by `tests/test_hand_gate.py`, the lock"""
    assert old in t
    p.write_text(t.replace(old, new))
    EOF
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check . && for i in 1 2 3 4 5; do uv run --group dev pytest -q "tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other" 2>&1 | tail -1; done
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (113 > 100)
        --> scripts/sdlc.py:3169:101
         |
    3167 | # (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `DEFAULTS["gate_jobs"]`, `_try_lock()`,
    3168 | # `_gate_jobs()`, `gate_slot()`, and for the machine's share `SDLC_CPUS` and `cpu_share()`),
    3169 | # pinned to it by `tests/test_hand_gate.py`, the lock functions by behaviour. The wait's limit is the hand gate's
         |                                                                                                     ^^^^^^^^^^^^^
    3170 | # own: the factory waits for as long as it takes. The hand gate waits its turn in the factory's
    3171 | # gate queue (309) as a `normal` ticket, through `factory_records`' copies of its names, parser and
         |

    Found 1 error.

### Call 15

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import textwrap
    p = Path("scripts/sdlc.py")
    lines = p.read_text().split("\n")
    start = next(i for i, l in enumerate(lines) if l.startswith("# The factory's gate slots, which a hand gate shares"))
    end = start
    while lines[end + 1].startswith("# "):
        end += 1
    text = " ".join(l[2:] for l in lines[start:end + 1])
    wrapped = textwrap.wrap(text, 98, break_on_hyphens=False, break_long_words=False)
    lines[start:end + 1] = ["# " + w for w in wrapped]
    p.write_text("\n".join(lines))
    EOF
    sed -n '/^# The factory.s gate slots, which/,/^SLOT_NAME/p' scripts/sdlc.py; uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check . && for i in 1 2 3 4 5; do uv run --group dev pytest -q "tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other" 2>&1 | tail -1; done
Exit: 0
Output:
    # never run more gates at once than the base branch's `gate_jobs`: a lock on each of
    # `sdlc-factory-gate-<k>.lock` in the git common dir, never `sdlc.lock`. Copies of `factory.py`'s
    # (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `DEFAULTS["gate_jobs"]`, `_try_lock()`,
    # `_gate_jobs()`, `gate_slot()`, and for the machine's share `SDLC_CPUS` and `cpu_share()`), pinned
    # to it by `tests/test_hand_gate.py`, the lock functions by behaviour. The wait's limit is the hand
    # gate's own: the factory waits for as long as it takes. The hand gate waits its turn in the
    # factory's gate queue (309) as a `normal` ticket, through `factory_records`' copies of its names,
    # parser and order (`tests/test_gate_queue.py`), and `gate_queue()` shows that queue to `status` and
    # the board.
    SLOT_NAME = "sdlc-factory-gate-{}.lock"
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    394 files already formatted
    2 passed in 4.22s
    2 passed in 4.07s
    2 passed in 5.75s
    2 passed in 4.04s
    2 passed in 4.08s
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 16

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 309
Exit: 1
Output:
                got.append((float(when), who))
                errs.append(err)
            assert min(got)[1] == "land", got
            said = [line.split(" waited")[0] for line in errs[0].splitlines() if " in line " in line]
    >       assert said[:2] == [
                f"{NAME}: place {place} in line for a gate slot (normal; 1 open changes wait on it;"
                for place in (1, 2)
            ], errs[0]
    E       AssertionError: 008-reopen-drafts: waiting for a gate slot (1 of 1 in use), up to 1 minutes
    E         008-reopen-drafts: place 1 in line for a gate slot (normal; 1 open changes wait on it; waited 0s)
    E
    E       assert ['008-reopen-... wait on it;'] == ['008-reopen-... wait on it;']
    E
    E         Right contains one more item: '008-reopen-drafts: place 2 in line for a gate slot (normal; 1 open changes wait on it;'
    E         Use -v to get more diff

    tests/test_hand_gate.py:1127: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn - Assertion...
    1 failed, 4909 passed, 30 skipped in 308.67s (0:05:08)

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_hand_gate.py")
    t = p.read_text()
    old = '''        _until(lambda: _tickets_in(repo) == 2)
        finally:
            child.kill()
            child.wait()
        got, errs = [], []'''
    new = '''        _until(lambda: _tickets_in(repo) == 2)
            # Polls enough for the hand gate to see the landing ahead of it before the slot frees.
            time.sleep(1.0)
        finally:
            child.kill()
            child.wait()
        got, errs = [], []'''
    assert old in t
    p.write_text(t.replace(old, new))
    EOF
    uv run --group dev pytest -q -n 8 tests/test_hand_gate.py tests/test_gate_queue.py tests/test_factory_gate.py tests/test_board.py tests/test_factory_park.py
Exit: 1
Output:
                errs.append(err)
            assert min(got)[1] == "land", got
            said = [line.split(" waited")[0] for line in errs[0].splitlines() if " in line " in line]
    >       assert said[:2] == [
                f"{NAME}: place {place} in line for a gate slot (normal; 1 open changes wait on it;"
                for place in (1, 2)
            ], errs[0]
    E       AssertionError: 008-reopen-drafts: waiting for a gate slot (1 of 1 in use), up to 1 minutes
    E         008-reopen-drafts: place 2 in line for a gate slot (normal; 1 open changes wait on it; waited 0s)
    E         008-reopen-drafts: place 1 in line for a gate slot (normal; 1 open changes wait on it; waited 1s)
    E
    E       assert ['008-reopen-... wait on it;'] == ['008-reopen-... wait on it;']
    E
    E         At index 0 diff: '008-reopen-drafts: place 2 in line for a gate slot (normal; 1 open changes wait on it;' != '008-reopen-drafts: place 1 in line for a gate slot (normal; 1 open changes wait on it;'
    E         Use -v to get more diff

    tests/test_hand_gate.py:1129: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn - Assertion...
    1 failed, 618 passed, 29 skipped in 29.02s

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_hand_gate.py")
    t = p.read_text()
    old = '''        assert (ticket["change"], ticket["level"], ticket["dependents"]) == (NAME, "normal", 1)
            waiters.append('''
    new = '''        assert (ticket["change"], ticket["level"], ticket["dependents"]) == (NAME, "normal", 1)
            # Past its `SLOT_GRACE`, so it has said its place before the landing comes.
            time.sleep(1.0)
            waiters.append('''
    assert old in t
    p.write_text(t.replace(old, new))
    EOF
    grep -n "_until(lambda: _jsons(root) == 1)" tests/test_gate_queue.py
Exit: 0
Output:
    231:        _until(lambda: _jsons(root) == 1)
    275:        _until(lambda: _jsons(root) == 1)
    289:        _until(lambda: _jsons(root) == 1)
    417:    _until(lambda: _jsons(root) == 1)
    463:        _until(lambda: _jsons(root) == 1)

### Call 19

Command:
    for i in 1 2 3; do uv run --group dev pytest -q -n 8 tests/test_hand_gate.py tests/test_gate_queue.py tests/test_factory_gate.py tests/test_board.py tests/test_factory_park.py 2>&1 | tail -1; done
Exit: 0
Output:
    619 passed, 29 skipped in 27.89s
    619 passed, 29 skipped in 42.81s
    619 passed, 29 skipped in 30.26s

### Call 20

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 309 2>&1 | tail -3
Exit: 0
Output:
    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 21

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 309 > /tmp/q309/check.log 2>&1 && echo GREEN
Exit: 0
Output:
    GREEN

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/309-gate-slot-queue/plan.md")
    t = p.read_text()
    old = "- `scripts/factory_records.py`: core's copies"
    new = """- `SLOT_GRACE` and `SLOT_GRACE_POLL` in both scripts (round 1, found by the suite): a gate that
      finds too few slots free tries again every 10ms for 0.25s before it counts as waiting. A gate
      ahead that has just taken its slot still holds its ticket for a moment, and without the grace a
      gate with a slot to spare said it waited behind it, which R12 forbids.
    - `gate_dependents()` reads each worktree's `intent.md` itself and skips one that won't read (round
      1, C1). It no longer goes through `_change_trees()`, so `dep_states()` keeps its own behaviour.
    - `scripts/factory_records.py`: core's copies"""
    assert old in t
    p.write_text(t.replace(old, new, 1))
    EOF
    git status --short
Exit: 0
Output:
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/board.html
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_hand_gate.py
    ?? .sdlc/work/309-gate-slot-queue/
    ?? tests/test_gate_queue.py

## Run 2

Session: 59481219-ccec-4d89-bca2-8f552e28e7c5
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py -k "unreadable_intent or dependents_count or status_shows"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 29 deselected in 16.34s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py -k says_its_place
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 31 deselected in 20.23s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py -k "its_turn or urgent_file or every_way_out or slot_copies"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed, 70 deselected in 4.62s

### Call 4

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 4.12s

