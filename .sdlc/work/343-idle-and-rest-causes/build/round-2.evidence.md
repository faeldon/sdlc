# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 16347aae-84f7-41c1-9c02-3dcacd303fb2
Task: rework

### Call 1

Command:
    grep -n "^def _repo" -A12 tests/test_archive.py; grep -n "def _idle_shipped" -A8 tests/test_archive.py; grep -n "def test_close_splits_a_factory_changes_idle" -A26 tests/test_archive.py | tail -6
Exit: 0
Output:
    65-    if github or named:
    66-        _config(root, ('[archive]\ntarget = "github"\n' if github else "") + named)
    67-    _git(root, "init", "-q", "-b", trunk)
    68-    _git(root, "add", "-A")
    69-    _git(root, "commit", "-q", "-m", "init")
    2586:def _idle_shipped(root: Path, monkeypatch) -> tuple[str, str, str]:
    2587-    """A factory change with every record its idle split reads."""
    2588-    files = {**FACTORY_FILES, "runs/costs.jsonl": IDLE_COSTS, "runs/land-times.jsonl": LAND_TIMES,
    2589-             **ROUND_GATES}  # fmt: skip
    2590-    name = _lead_shipped(root, monkeypatch, "2026-10-01T09:00Z", files)
    2591-    folder = f".sdlc/work/{name}"
    2592-    return name, folder, _git(root, "show", f"{name}:{folder}/intent.md")
    2593-
    2594-
    2620-
    2621-
    2622-def test_no_idle_split_without_run_times_events_or_by_hand(tmp_path, gh, monkeypatch) -> None:
    2623-    """343 R5: a change built by hand, a factory change with no events, and one whose marks come
    2624-    from transcripts or git write no `idle_*` field; the rest of the line is as before."""
    2625-    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))

### Call 2

Command:
    sed -n 2598,2620p tests/test_archive.py
Exit: 0
Output:
        """343 R4: the five `idle_*` fields, each from its record: the decision 11:05 to 11:10, the
        person asked 10:22 to 10:25, round 1's gate and slot (never round 3's, after ready), the rest
        what is left; they add up to `idle`, and every other field is as it was."""
        monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
        monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
        root = _repo(tmp_path)
        name, folder, text = _idle_shipped(root, monkeypatch)
        line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [IDLE_ASKED, ASKED])
        assert missing is None
        lead = _lead([line])
        assert _idle_fields(lead) == {
            "idle_decide": 5, "idle_asked": 3, "idle_gate": 2, "idle_slot": 1, "idle_rest": 4,
        }  # fmt: skip
        assert sum(_idle_fields(lead).values()) == lead["idle"]
        assert {k: v for k, v in lead.items() if not k.startswith("idle_")} == {
            "lead": 240, "queued": 60, "agents": 85, "idle": 15, "ready_wait": 20, "landing": 60,
            "wait_checks": 0, "wait_asked": 2, "wait_train": 0, "wait_gate": 0, "wait_slot": 0,
            "wait_rest": 18, "source": "runs",
        }  # fmt: skip
        assert line.index("idle=") < line.index("idle_decide=") < line.index("ready_wait=")

### Call 3

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_archive.py")
    s = p.read_text()
    rep = [
    ('''def _idle_shipped(root: Path, monkeypatch) -> tuple[str, str, str]:
        """A factory change with every record its idle split reads."""''',
    '''def _idle_shipped(
        root: Path, monkeypatch, opened: str = "2026-10-01T09:00Z"
    ) -> tuple[str, str, str]:
        """A factory change with every record its idle split reads, opened at `opened`."""'''),
    ('''    name = _lead_shipped(root, monkeypatch, "2026-10-01T09:00Z", files)
        folder = f".sdlc/work/{name}"
        return name, folder, _git(root, "show", f"{name}:{folder}/intent.md")


    def _idle_fields''', '''    name = _lead_shipped(root, monkeypatch, opened, files)
        folder = f".sdlc/work/{name}"
        return name, folder, _git(root, "show", f"{name}:{folder}/intent.md")


    def _idle_fields'''),
    ('''    what is left; they add up to `idle`, and every other field is as it was."""''',
    '''    what is left; they add up to `idle`, and every other field is as it was. Opened at 10:25,
        after the first run, the clock starts there, as `lead_time()`'s does: the dialog before it is
        no idle time, and idle is 10:25 to 10:30 and the decision's 5 minutes."""'''),
    ('''    assert line.index("idle=") < line.index("idle_decide=") < line.index("ready_wait=")
    ''', '''    assert line.index("idle=") < line.index("idle_decide=") < line.index("ready_wait=")

        late = _repo(tmp_path / "late")
        name, folder, text = _idle_shipped(late, monkeypatch, "2026-10-01T10:25Z")
        line, missing = sdlc.closing._lead_line(late, name, folder, text, True, [IDLE_ASKED])
        assert missing is None
        lead = _lead([line])
        assert lead["idle"] == 10 and _idle_fields(lead) == {
            "idle_decide": 5, "idle_asked": 0, "idle_gate": 2, "idle_slot": 1, "idle_rest": 2,
        }, line  # fmt: skip
    '''),
    ]
    for a, b in rep:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    grep -n "tmp_path / \"late\"" tests/test_archive.py
Exit: 0
Output:
    2625:    late = _repo(tmp_path / "late")

### Call 4

Command:
    cp scripts/closing.py /tmp/343-closing.py && python3 -c "
    from pathlib import Path
    p=Path('scripts/closing.py'); s=p.read_text(); a='start = max(first, opened)'
    assert s.count(a)==1; p.write_text(s.replace(a,'start = first'))" && uv run --group dev pytest -q tests/test_archive.py -k "splits_a_factory_changes_idle" 2>&1 | grep -E "^E .*idle|passed|failed" | head -4; cp /tmp/343-closing.py scripts/closing.py && grep -c "start = max(first, opened)" scripts/closing.py
Exit: 0
Output:
    E       AssertionError: Sdlc-Lead: lead=155 queued=0 agents=65 idle=10 idle_decide=5 idle_asked=3 idle_gate=2 idle_slot=1 idle_rest=0 ready_wait=20 wait_checks=0 wait_asked=0 wait_train=0 wait_gate=0 wait_slot=0 wait_rest=20 landing=60 sour
    E       assert (10 == 10 and {'idle_decide...slot': 1, ...} == {'idle_decide...slot': 1, ...}
    E         {'idle_asked': 3} != {'idle_asked': 0}
    E         {'idle_rest': 0} != {'idle_rest': 2}
    1

### Call 5

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "idle"
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 186 deselected in 12.28s

### Call 6

Command:
    uv run --group dev ruff format --check tests/test_archive.py && uv run --group dev ruff check tests/test_archive.py
Exit: 0
Output:
    1 file already formatted
    All checks passed!

