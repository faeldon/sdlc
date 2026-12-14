# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 70bf862f-835f-4282-848a-c40c12f455b5
Task: rework

### Call 1

Command:
    grep -n "def _mix_notes" -A38 scripts/retro.py; grep -n "def _mix_text" -A28 scripts/retro.py
Exit: 0
Output:
    2780-        return f"{round(abs(move) * 100)}% {'slower' if move > 0 else 'faster'}"
    2781-
    2782-    head = f"- {said.capitalize()} gates: {pct(note['pooled_move'])} than the last window"
    2783-    classes = ", ".join(f"{_group_name(g)} {pct(m, flat=True)}" for g, m in note["classes"].items())
    2784-    if not note["mix"]:
    2785-        return f"{head}: {classes or 'no class ran in both'}."
    2786-
    2787-    def shares(side: str) -> str:
    2788-        return ", ".join(f"{_group_name(g)} {round(s * 100)}%"
    2789-                         for g, s in note["shares"][side].items())  # fmt: skip
    2790-
    2791-    return (
    2792-        f"{head}, from the machine mix: no class moved as much ({classes or 'none ran in both'}); "
    2793-        f"attempts this window {shares('window')}, the last {shares('previous')}."
    2794-    )
    2795-
    2796-
    2797-def _machine_text(machine: dict | None) -> list[str]:
    2798-    """The pipeline's lines on the waits for the machine (359 R15): how many, over how many
    2799-    changes, the seconds by cause and which dominates, then each step's waits."""

### Call 2

Command:
    grep -n "^def test_a_trend_from_the_machine_mix_is_named" tests/test_retro.py; sed -n "$(grep -n '^def _mixed' tests/test_retro.py | cut -d: -f1),\$p" tests/test_retro.py
Exit: 0
Output:
        assert _pipeline(root)["gates"]["mix"] == []


    def test_the_speed_text_names_classes_and_the_mix(tmp_path: Path) -> None:
        """372 R13: the Speed pipeline part names each class with its facts and changes and the
        unknown count, a line per group under the gates, the core-seconds beside the seconds, and
        each mix note."""
        _mixed(tmp_path, [(LARGE, 50), (LARGE, 50), (LARGE, 50), (SMALL, 100)],
               [(SMALL, 100), (SMALL, 100), (SMALL, 100), (LARGE, 50)])  # fmt: skip
        root = tmp_path / "repo"
        _gated(root, "009-before-the-line", (70.0,), closed="2026-10-07")
        text = sdlc.retro._pipeline_speed_text(_pipeline(root), {})
        assert (
            f"- Machines: class {SMALL} (8 cores, 16 GB, arm64), 3 changes; class {LARGE} "
            "(16 cores, 16 GB, arm64), 1 change; machine unknown, 1 change." in text
        ), text
        assert f"  - class {SMALL}: median 100s, 85th percentile 100s, over 3" in text, text
        assert "  - machine unknown: median 70s" in text, text
        assert "core-seconds median 800" in text, text
        assert "- Round gates: 100% slower than the last window, from the machine mix" in text, text

### Call 3

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py"); t = p.read_text()
    old = '''    [note] = gates["mix"]
        assert note["mix"] is False and note["classes"] == {SMALL: 0.6, LARGE: 0.0}
    '''
    assert old in t
    t = t.replace(old, old + '''    said = sdlc.retro._mix_text(note, "round")
        assert said == (f"- Round gates: 60% slower than the last window: class {SMALL} 60% slower, "
                        f"class {LARGE} flat."), said  # fmt: skip
    ''')
    old = '''    assert _pipeline(root)["gates"]["mix"] == []


    def test_the_speed_text_names_classes_and_the_mix'''
    assert old in t
    t = t.replace(old, '''    assert _pipeline(root)["gates"]["mix"] == []
        # (e) No class ran in both windows (the last all closed before the line): the note can't
        # say the mix made the move, and keeps the shares.
        gates = _mixed(tmp_path / "e", [(None, 100), (None, 100)],
                       [(SMALL, 100), (None, 200), (None, 200)])  # fmt: skip
        [note] = gates["mix"]
        assert note["mix"] is None and note["classes"] == {}
        assert note["shares"] == {"window": {SMALL: 0.33, "unknown": 0.67},
                                  "previous": {"unknown": 1.0}}  # fmt: skip
        said = sdlc.retro._mix_text(note, "round")
        assert "from the machine mix" not in said, said
        assert "no class ran in both windows, so whether the machine mix made it can't be told" in said
        assert f"attempts this window class {SMALL} 33%, machine unknown 67%" in said, said
        # (f) One class in both windows, 40% slower: no note.
        gates = _mixed(tmp_path / "f", [(SMALL, 100), (SMALL, 100)], [(SMALL, 140), (SMALL, 140)])
        assert gates["mix"] == []
        # (g) A mixed last window and a one-class window now: a note.
        gates = _mixed(tmp_path / "g", [(SMALL, 100), (LARGE, 100)], [(SMALL, 150), (SMALL, 150)])
        [note] = gates["mix"]
        assert note["classes"] == {SMALL: 0.5} and note["mix"] is False


    def test_the_speed_text_names_classes_and_the_mix''')
    old = '''    root = tmp_path / "repo"
        _gated(root, "009-before-the-line", (70.0,), closed="2026-10-07")
        text = sdlc.retro._pipeline_speed_text(_pipeline(root), {})
        assert (
            f"- Machines: class {SMALL} (8 cores, 16 GB, arm64), 3 changes; class {LARGE} "
            "(16 cores, 16 GB, arm64), 1 change; machine unknown, 1 change." in text
        ), text'''
    assert old in t
    t = t.replace(old, '''    root = tmp_path / "repo"
        _gated(root, "009-before-the-line", (70.0,), closed="2026-10-07")
        for name, cls, cores, wait, cpu in (("010-small-rows", SMALL, 8, 10, 400),
                                            ("011-large-rows", LARGE, 16, 30, 200)):  # fmt: skip
            rows = {
                "runs/machine-waits.jsonl": _wait_row(
                    "gate", "2026-10-01T10:00:00Z", "2026-10-01T10:01:00Z", wait, 0
                ),
                "runs/machine-use.jsonl": _use_row("gate", "10:00:00", 100, cpu, 6, 6),
            }
            _gated(root, name, (), _on(cls, cores=cores), files=rows, closed="2026-10-07")
        text = sdlc.retro._pipeline_speed_text(_pipeline(root), {})
        assert (
            f"- Machines: class {SMALL} (8 cores, 16 GB, arm64), 4 changes; class {LARGE} "
            "(16 cores, 16 GB, arm64), 2 changes; machine unknown, 1 change." in text
        ), text
        assert f"    - class {SMALL}: 1 waits, median 10s, 85th percentile 10s, over 1." in text, text
        assert f"    - class {LARGE}: 1 waits, median 30s" in text, text
        assert f"    - class {SMALL}: 1 runs, 4 cores used of 6 given; 400 CPU s per run." in text
        assert f"    - class {LARGE}: 1 runs, 2 cores used of 6 given; 200 CPU s per run." in text
        assert "6 slots held; 300 CPU s per run." in text, text''')
    p.write_text(t, newline="\n")
    EOF
    grep -n "def _mixed" -A10 tests/test_retro.py | grep -n "_on(cls"
Exit: 0
Output:
    7:7095-        _gated(root, f"{i:03}-before-{i}", (s,), _on(cls, cores=8 if cls == SMALL else 16),
    11:7099-        _gated(root, f"{i:03}-now-{i}", (s,), _on(cls, cores=8 if cls == SMALL else 16),

### Call 4

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "machine_mix or names_classes" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    E       assert (True is None)
    1 failed, 1 passed, 351 deselected in 21.48s

### Call 5

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py"); t = p.read_text()
    old = '''    `_gate_seconds()` of each: the pooled move, each class's own move where it ran in both,
        `mix` when no class moved that far the same way, and each group's share of the attempts in
        each window. None with no last window."""'''
    assert old in t
    t = t.replace(old, '''    `_gate_seconds()` of each: the pooled move, each class's own move where it ran in both,
        `mix` true when no class moved that far the same way, and each group's share of the
        attempts in each window. With no class's move in both windows (the first window after the
        line, its last all unknown), `mix` is None: nothing says whether the mix made it. None with
        no last window.""\"''')
    old = '''        notes.append({
                "kind": kind, "pooled_move": round(pooled, 2),
                "classes": {g: None if m is None else round(m, 2) for g, m in moves.items()},
                "mix": not followed, "shares": {"window": shares(now), "previous": shares(last)},
            })  # fmt: skip'''
    assert old in t
    t = t.replace(old, '''        compared = any(m is not None for m in moves.values())
            notes.append({
                "kind": kind, "pooled_move": round(pooled, 2),
                "classes": {g: None if m is None else round(m, 2) for g, m in moves.items()},
                "mix": (not followed) if compared else None,
                "shares": {"window": shares(now), "previous": shares(last)},
            })  # fmt: skip''')
    old = '''    """One mix note (372 R12) as a line: the pooled move, then either each class's own move or
        that the mix made it, with each window's shares."""'''
    t = t.replace(old, '''    """One mix note (372 R12) as a line: the pooled move, then each class's own move, that the
        mix made it, or, with no class in both windows, that it can't be told, the last two with
        each window's shares."""''')
    old = '''    head = f"- {said.capitalize()} gates: {pct(note['pooled_move'])} than the last window"
        classes = ", ".join(f"{_group_name(g)} {pct(m, flat=True)}" for g, m in note["classes"].items())
        if not note["mix"]:
            return f"{head}: {classes or 'no class ran in both'}."

        def shares(side: str) -> str:
            return ", ".join(f"{_group_name(g)} {round(s * 100)}%"
                             for g, s in note["shares"][side].items())  # fmt: skip

        return (
            f"{head}, from the machine mix: no class moved as much ({classes or 'none ran in both'}); "
            f"attempts this window {shares('window')}, the last {shares('previous')}."
        )'''
    assert old in t
    t = t.replace(old, '''    head = f"- {said.capitalize()} gates: {pct(note['pooled_move'])} than the last window"
        classes = ", ".join(f"{_group_name(g)} {pct(m, flat=True)}" for g, m in note["classes"].items())
        if note["mix"] is False:
            return f"{head}: {classes}."

        def shares(side: str) -> str:
            return ", ".join(f"{_group_name(g)} {round(s * 100)}%"
                             for g, s in note["shares"][side].items())  # fmt: skip

        both = f"attempts this window {shares('window')}, the last {shares('previous')}."
        if note["mix"] is None:
            return (
                f"{head}; no class ran in both windows, so whether the machine mix made it can't be "
                f"told; {both}"
            )
        return f"{head}, from the machine mix: no class moved as much ({classes}); {both}"''')
    p.write_text(t, newline="\n")

    p = Path("tests/test_retro.py"); t = p.read_text()
    t = t.replace('''    """A repo under `path` with a window and the last, each a list of `(class, seconds)` round
        gates, one change each, the small class on 8 cores and the large on 16; returns the
        pipeline's gates."""''', '''    """A repo under `path` with a window and the last, each a list of `(class, seconds)` round
        gates, one change each, the small class on 8 cores and the large on 16, a class of None a
        reading with no class; returns the pipeline's gates."""''')
    p.write_text(t, newline="\n")
    EOF
    grep -n 'no last window.""\\"' scripts/retro.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    grep -n 'no last window' scripts/retro.py; uv run --group dev pytest -q tests/test_retro.py -k "machine_mix or names_classes" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    1492:    no last window."""
    2 passed, 351 deselected in 25.75s

### Call 7

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_sdlc.py"); t = p.read_text()
    old = '''    def boom(*_a, **_k):
            raise OSError("unreadable")

        monkeypatch.setattr(sdlc.closing.subprocess, "run", boom)
        monkeypatch.setattr(sdlc.closing.subprocess, "Popen", boom)
        facts = sdlc.closing.machine_facts()
        assert set(facts) == {"cores", "mem_gb", "arch"}
        assert facts["cores"] is None or facts["cores"] >= 1
        assert facts["mem_gb"] is None or facts["mem_gb"] >= 0
        assert facts["arch"] is None or isinstance(facts["arch"], str)
    '''
    assert old in t
    t = t.replace(old, '''    def boom(*_a, **_k):
            raise OSError("unreadable")

        started: list[tuple] = []

        def spawned(*a, **_k):
            started.append(a)
            raise OSError("no subprocess")

        monkeypatch.setattr(sdlc.closing.subprocess, "run", spawned)
        monkeypatch.setattr(sdlc.closing.subprocess, "Popen", spawned)
        facts = sdlc.closing.machine_facts()
        assert set(facts) == {"cores", "mem_gb", "arch"}
        if os.name == "nt":
            # The real reading through `GlobalMemoryStatusEx`, on the Windows job.
            assert facts["mem_gb"] is not None and facts["mem_gb"] >= 1, facts

        monkeypatch.setattr(sdlc.closing.os, "cpu_count", lambda: 12)
        pages = {"SC_PAGE_SIZE": 4096, "SC_PHYS_PAGES": 4194304}
        monkeypatch.setattr(sdlc.closing.os, "sysconf", pages.__getitem__, raising=False)
        monkeypatch.setattr(sdlc.closing.sys, "platform", "linux")
        read = sdlc.closing.machine_facts()
        assert (read["cores"], read["mem_gb"]) == (12, 16), read
        assert started == [], started
    ''')
    p.write_text(t, newline="\n")

    p = Path("tests/test_metrics.py"); t = p.read_text()
    old = '''    one = metrics.machine_class(8, 16, "arm64")
        assert re.fullmatch(r"[0-9a-f]{8}", one)
    '''
    assert old in t
    t = t.replace(old, '''    one = metrics.machine_class(8, 16, "arm64")
        assert re.fullmatch(r"[0-9a-f]{8}", one)
        assert metrics.machine_class(8, 15, "arm64") == (
            hashlib.sha256(b"cores=8 mem=16 arch=arm64").hexdigest()[:8]
        )
    ''')
    if "\nimport hashlib\n" not in t:
        t = t.replace("import importlib.util\n", "import hashlib\nimport importlib.util\n", 1)
    p.write_text(t, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_sdlc.py::test_machine_facts_never_raises tests/test_metrics.py::test_a_machine_class_is_stable_and_ignores_small_memory_differences 2>&1 | tail -2
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.64s

### Call 8

Command:
    uv run --group dev pytest -q tests/test_archive.py -k machine_reading 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 191 deselected in 2.17s

### Call 9

Command:
    grep -n "^The machine the change ran on\|^What the change ran on goes\|^Where a Tier 2 spec failed\|^Where a change started is recorded\|a change built by hand is in no other figure" docs/REFERENCE.md; grep -n "A change built by hand counts only in" scripts/retro.py
Exit: 0
Output:
    2243:The machine the change ran on goes on a line of its own, on every `Close` commit of a change that
    2257:What the change ran on goes on the line after it, on every `Close` and `Drop` commit:
    2268:Where a Tier 2 spec failed goes on the line after it, on each Tier 2 change's `Close` commit (never
    2295:Where a change started is recorded as `Sdlc-Base: <sha>`: the base branch's tip just before close
    1159:    file no answer reads. A change built by hand counts only in `by_hand`: every figure is over
    1631:    two changes meeting as well as on a test it skipped. A change built by hand counts only in

### Call 10

Command:
    sed -n 1793,1797p docs/REFERENCE.md; sed -n 2266,2296p docs/REFERENCE.md; sed -n 1629,1634p scripts/retro.py
Exit: 0
Output:
    `revisions` is the person's `(person, revise)` lines before the draft's yes. `drift` is the lines
    added and removed between the approved `runs/spec-draft.md` (a hand spec's `spec_hash:` blob) and
    the landed `spec.md`, and
    `drift_reqs` the requirements added, removed or reworded, named in `drift_ids`. `untestable` is the
    distinct requirements the builder reports marked `UNTESTABLE`; `escalations` the run's
    `DECISION: ESCALATE`s, current and archived, and `escalations_cited` those whose reasons or
    *Reconsider the approach* section name one of the spec's requirement ids as a whole word (a ledger
    `D<n>` or an id the spec doesn't hold never counts); `restarts` and `restarts_cited` the restarts,
    and those whose archived decision cited one. A field that can't be known is left out, never 0.
    Numbers, model words and `R<n>` ids only. When building it fails, the line is left out and
    `Sdlc-Coverage` gains ` spec=failed`; the close still lands.

    Where a change started is recorded as `Sdlc-Base: <sha>`: the base branch's tip just before close
    merged it, which close keeps in `refs/sdlc/base/<branch>` between its runs and removes with the
        (321), over the landed changes whose round gate ran a round check, those a landing's gate
        then ejected: an upper bound on the round check's misses, since a train's prefix can fail on
        two changes meeting as well as on a test it skipped. A change built by hand counts only in
        `by_hand`; every figure carries its `n` and is null, never 0, with nothing to divide by.
        Mends are `autonomy.spurious_stops`', never counted twice. `changes`, each change's own
        figures, is printed only with `--metrics`. Each change's machine is its `Close` commit's

### Call 11

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md"); t = p.read_text(encoding="utf-8")
    start = t.index("The machine the change ran on goes on a line of its own")
    end = t.index("What the change ran on goes on the line after it")
    para = t[start:end]
    t = t[:start] + t[end:]
    t = t.replace("What the change ran on goes on the line after it, on every",
                  "What the change ran on goes on the line after `Sdlc-Lead`, on every", 1)
    anchor = "Where a change started is recorded as `Sdlc-Base: <sha>`"
    assert t.count(anchor) == 1
    t = t.replace(anchor, para + anchor, 1)
    old = "`factory` and `by_hand` are as in `autonomy`; a change built by hand is in\nno other figure."
    assert old in t
    t = t.replace(old, "`factory` and `by_hand` are as in `autonomy`; a change built by hand is in\nno other figure but `classes` and `unknown`, which count every change.")
    p.write_text(t, encoding="utf-8", newline="\n")

    p = Path("scripts/retro.py"); t = p.read_text()
    old = '''two changes meeting as well as on a test it skipped. A change built by hand counts only in
        `by_hand`; every figure'''
    assert old in t
    t = t.replace(old, '''two changes meeting as well as on a test it skipped. A change built by hand counts only in
        `by_hand`, and in `classes` and `unknown`, which count every change; every figure''')
    p.write_text(t, newline="\n")
    EOF
    grep -n "^The machine the change ran on\|^What the change ran on goes\|^Where a Tier 2 spec failed\|^Where a change started is recorded" docs/REFERENCE.md; sed -n "$(($(grep -n '^Where a change started is recorded' docs/REFERENCE.md | cut -d: -f1)-3)),+3p" docs/REFERENCE.md
Exit: 0
Output:
    2243:What the change ran on goes on the line after `Sdlc-Lead`, on every `Close` and `Drop` commit:
    2254:Where a Tier 2 spec failed goes on the line after it, on each Tier 2 change's `Close` commit (never
    2281:The machine the change ran on goes on a line of its own, on every `Close` commit of a change that
    2295:Where a change started is recorded as `Sdlc-Base: <sha>`: the base branch's tip just before close
    ` machine=none` and no line, and a failure ` machine=failed` and no line. A `Close` commit without
    it is machine unknown, never a class, and never guessed.

    Where a change started is recorded as `Sdlc-Base: <sha>`: the base branch's tip just before close

### Call 12

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    E501 Line too long (150 > 100)
        --> scripts/retro.py:1632:101
         |
    1630 | …, since a train's prefix can fail on
    1631 | …hange built by hand counts only in
    1632 | …very change; every figure carries its `n` and is null, never 0, with nothing to divide by.
         |                                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    1633 | …e. `changes`, each change's own
    1634 | … machine is its `Close` commit's
         |

    Found 1 error.

### Call 13

Command:
    sh -c "$(awk '/^```sh$/{f=1;next} /^```$/{f=0} f' .sdlc/work/372-record-the-machine/checks.md)"
Exit: 0
Output:
    (Bash completed with no output)

### Call 14

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "machine or class or mix or per_core or pipeline"
Exit: 0
Output:
    .......................                                                  [100%]
    23 passed, 330 deselected in 68.57s (0:01:08)

### Call 15

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k machine
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 226 deselected in 0.05s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_sdlc.py::test_machine_facts_never_raises
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.07s

### Call 17

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "machine or times_a_factory_change or close_output"
Exit: 0
Output:
    .........                                                                [100%]
    9 passed, 183 deselected in 14.28s

### Call 18

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_windows.py tests/test_nothing_local.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 17%]
    ........................................................................ [ 34%]
    ........................................................................ [ 51%]
    ........................................................................ [ 69%]
    ........................................................................ [ 86%]
    .........................................................                [100%]
    417 passed in 27.59s

### Call 19

Command:
    sed -n 1626,1638p scripts/retro.py
Exit: 0
Output:
        retrospective before it); the red-gate rate per build; the landing's gates, ejections,
        bisections, base moves, accept stops and conflicts, over the changes a factory landing made;
        the share of runs at full depth; the landings with paths no review read; and `round_check`
        (321), over the landed changes whose round gate ran a round check, those a landing's gate
        then ejected: an upper bound on the round check's misses, since a train's prefix can fail on
        two changes meeting as well as on a test it skipped. A change built by hand counts only in
        `by_hand`, and in `classes` and `unknown`, which count every change; every figure carries its `n` and is null, never 0, with nothing to divide by.
        Mends are `autonomy.spurious_stops`', never counted twice. `changes`, each change's own
        figures, is printed only with `--metrics`. Each change's machine is its `Close` commit's
        `Sdlc-Machine` class (372): `classes` lists them, `unknown` counts the changes with none, the
        duration figures split by class only when mixed, and `gates.mix` notes a trend the machine
        mix may have made (`_mix_notes()`). Read-only."""
        counts = sdlc.factory_records.pipeline_counts

### Call 20

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    E501 Line too long (148 > 100)
        --> scripts/retro.py:1633:101
         |
    1631 | …change built by hand counts only in
    1632 | …every change; every figure carries
    1633 | …. Mends are `autonomy.spurious_stops`', never counted twice. `changes`, each change's own
         |                                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    1634 | …s machine is its `Close` commit's
    1635 | …own` counts the changes with none, the
         |

    Found 1 error.

### Call 21

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
        --> tests/test_metrics.py:2753:12
         |
    2752 |     assert re.fullmatch(r"[0-9a-f]{8}", one)
         -     assert metrics.machine_class(8, 15, "arm64") == (
         -         hashlib.sha256(b"cores=8 mem=16 arch=arm64").hexdigest()[:8]
    2753 +     assert (
    2754 +         metrics.machine_class(8, 15, "arm64")
    2755 +         == (hashlib.sha256(b"cores=8 mem=16 arch=arm64").hexdigest()[:8])
    2756 |     )
         |

    1 file would be reformatted, 412 files already formatted

### Call 22

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    413 files already formatted

### Call 23

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k machine
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 226 deselected in 0.18s

### Call 24

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "machine or class or mix or per_core or pipeline"
Exit: 0
Output:
    .......................                                                  [100%]
    23 passed, 330 deselected in 67.78s (0:01:07)

