# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3e6de652-103a-42a3-9c11-bd99c394f230
Task: rework

### Call 1

Command:
    grep -n "^def _status\|^def _needs_folders\|^def repo\|^def _state\|^def _cards\|board.state\|def test_.*held" tests/test_board.py | head -20; grep -n "^def state\|^def card\|^def _card\|^def next_action\|^def changes(" scripts/board.py
Exit: 0
Output:
    130:    return {c["change"]: c for c in board.state(root)["changes"]}
    702:    main_st, tree_st, other_st = board.state(repo), board.state(tree), board.state(other)
    821:def _states(card: dict) -> list[str]:
    1131:    board.state(repo)
    1132:    board.state(repo)
    1135:    board.state(repo)
    1757:    st = board.state(repo)
    1909:def _status(root: Path, monkeypatch, capsys) -> tuple[str, dict]:
    1926:def _needs_folders(root: Path) -> None:
    2563:def test_a_held_run_lock_marks_a_train_card_unattended(repo) -> None:
    2600:    board.state(repo)
    2603:    board.state(repo)
    3174:    """Each change id `status` lists under a board state, and that state's heading."""
    3267:def test_status_prints_the_board_states_in_order(repo, monkeypatch, capsys) -> None:
    3833:    assert board.state(repo)["autopilot"] is None
    3836:    board.state(repo)
    3839:    board.state(repo)
    3856:    board.state(repo)
    142:def state(root: Path) -> dict:
    845:def next_action(entry: dict) -> str:

### Call 2

Command:
    sed -n 60,135p tests/test_board.py; sed -n 1905,1960p tests/test_board.py; grep -n "held" tests/test_board.py | head -20
Exit: 0
Output:
    652:    def held() -> dict[str, tuple[bytes, float]]:
    656:    kept = held()
    664:    assert held() == kept, "the seed folders are as they were"
    1409:    # 291 R13: a change held until what it waits on lands.
    1410:    ("held", {"held": ["288"], "waits_on": ["288"]},
    1990:                "shipping", "waits_on", "held", "held_approves"}  # fmt: skip
    2047:    """R14: the card that held focus gets it back after a rebuild, unless the drawer is open."""
    2050:    held = render.index("document.activeElement")
    2052:    back = re.search(r'querySelector\(`\[data-change="\$\{CSS\.escape\(held\)\}"\]`\)', render)
    2053:    assert held < swap < back.start(), "read before, restored after"
    2054:    assert re.search(r"if \(held && !open\)", render), "an open drawer keeps its focus"
    2563:def test_a_held_run_lock_marks_a_train_card_unattended(repo) -> None:
    2564:    """167 R7: with the run lock held by another descriptor, a train card that isn't stopped reads
    2616:    monkeypatch.setattr(board, "train_run_held", lambda home: calls.append(home) or True)
    3535:    "parked on staging db, held by 219-other; retry 2998-12-31T23:35:00Z, deadline {deadline}"
    3541:    """222 R16: a park within its deadline is Building, its track at the gate saying what is held,
    3582:    held, _, when = PARK_LINE.format(deadline=later).partition("; ")
    3583:    assert "016" in building and f"⏸ {held};\n" in building and f"  {when}\n" in building, building
    3730:        held = {"stage": "plan", "tier": 2, "spec_filled": True, "problems": [],
    3732:        assert sdlc.needs_of(held) == [], step

### Call 3

Command:
    grep -n "^DEFAULTS" -A20 plugins/factory/scripts/factory.py | head -30; grep -n "^MODES\|^def _mode" -A6 plugins/factory/scripts/factory.py | head -20; grep -n "^def _ui_table" -A30 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    802-            isinstance(v, list) and len(v) == 2
    803-            and all(isinstance(n, int) and not isinstance(n, bool) and n > 0 for n in v)
    804-            for v in value
    805-        )  # fmt: skip
    806-        text = isinstance(value, str) and bool(value.strip())
    807-        if key in ("serve", "url", "shoot") and text or key == "fixture" and _inside(value):
    808-            out[key] = value
    809-        elif key in ("pages", "paths") and texts:
    810-            out[key] = list(value)
    811-        elif key == "widths" and sizes:
    812-            out[key] = [list(v) for v in value]
    813-        elif (
    814-            key == "timeout"
    815-            and isinstance(value, int)
    816-            and not isinstance(value, bool)
    817-            and value > 0
    818-        ):
    819-            out[key] = value
    820-        elif key == "fixture":
    821-            warnings.append("ui.fixture must be a path inside the checkout, so none is served")

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)

    rep('''RELEASED_RE = re.compile(r"^RELEASED: (\\S+)\\s*$")
    # How often''', '''RELEASED_RE = re.compile(r"^RELEASED: (\\S+)\\s*$")
    # The other open changes the yes saw as overlaps the train absorbs (302 R9): a release never reads
    # them as a new wait.
    SEEN_RE = re.compile(r"^SEEN: (.+?)\\s*$")
    # How often''')

    rep('''    `spec` or None for a plain hold; `run`, the approved run's digest; `released`, the stamp
        `hold --release` wrote, or None; and `text`. None without a record with a `HELD:` line."""''',
    '''    `spec` or None for a plain hold; `run`, the approved run's digest; `seen`, the ids of the
        overlaps the yes saw beside them (`SEEN:`, empty without one); `released`, the stamp
        `hold --release` wrote, or None; and `text`. None without a record with a `HELD:` line."""''')
    rep('''        found[key] = next((m.group(1) for m in map(regex.match, text.splitlines()) if m), None)
        return found''', '''        found[key] = next((m.group(1) for m in map(regex.match, text.splitlines()) if m), None)
        seen = next((m.group(1) for m in map(SEEN_RE.match, text.splitlines()) if m), "")
        found["seen"] = [i.strip() for i in seen.split(",") if i.strip()]
        return found''')

    rep('''    new = [w for w in start.get("waits_on") or []
               if not any(names_change(w["change"], i) for i in record["on"])]  # fmt: skip''',
    '''    weighed = [*record["on"], *record["seen"]]
        new = [w for w in start.get("waits_on") or []
               if not any(names_change(w["change"], i) for i in weighed)]  # fmt: skip''')
    rep('''    `RELEASED:`), every id it waits on reads `closed`, no other change waits (`start` offers no
        new hold), the run''', '''    `RELEASED:`), every id it waits on reads `closed`, no change the yes didn't see waits (`start`
        offers no hold on a change missing from `HELD:` and `SEEN:`), the run''')

    # cmd_hold: SEEN
    rep('''    record = folder / HELD
        now = held_record(folder)
        want = (ids, approves, run, None)
        body = None
        if now is None or (now["on"], now["approves"], now["run"], now["released"]) != want:
            body = f"HELD: {', '.join(ids)}\\nSINCE: {_stamp_of(_clock())}\\n"
            if approves:
                body += f"APPROVES: {approves}\\nRUN: {run}\\n"''',
    '''    record = folder / HELD
        seen = []
        if approves:
            # The overlaps the yes saw beside what it holds on, which the train absorbs (302 R9).
            shown, _ = waits_on(root, base, depends_ids(text), folder.name, change_texts(folder))
            seen = [DIR_RE.match(w["change"]).group(1) for w in shown
                    if not any(names_change(w["change"], i) for i in ids)]  # fmt: skip
        now = held_record(folder)
        want = (ids, approves, run, seen, None)
        body = None
        if now is None or (
            now["on"], now["approves"], now["run"], now["seen"], now["released"]
        ) != want:  # fmt: skip
            body = f"HELD: {', '.join(ids)}\\nSINCE: {_stamp_of(_clock())}\\n"
            if approves:
                body += f"APPROVES: {approves}\\nRUN: {run}\\n"
                body += f"SEEN: {', '.join(seen)}\\n" if seen else ""''')
    rep('''    starts) and `RUN:`, `run`, which must be `run_digest()` of the run as it stands, and the
        records ledger vouches for it before it is written (`_vouch()`).''',
    '''    starts) and `RUN:`, `run`, which must be `run_digest()` of the run as it stands, and `SEEN:`,
        the other open changes it overlaps (`waits_on()`) that the question named as the train's to
        absorb, and the records ledger vouches for it before it is written (`_vouch()`).''')

    # hold_wait
    old_start = s.index("def hold_wait(root: Path, ident: str) -> int:")
    old_end = s.index("def cmd_hold(\n")
    s = s[:old_start] + '''def hold_wait(root: Path, ident: str) -> int:
        """`hold --wait` (303 R7): read `dep_states()` for the record's ids every `HOLD_POLL` seconds
        until none reads `waits`, the record is gone or won't read, the change's `(tier, stage)` has
        left `HOLDS` (or its intent is gone), or `HOLD_WAIT` seconds have passed; then print
        `start`'s `released`, the reading the build skill acts on, or `released: null` when the
        change's folder is gone (dropped and closed while it waited). Writes nothing."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        bound = time.monotonic() + HOLD_WAIT
        base = _base(root)
        while base is not None:
            record = held_record(folder)
            if record is None:
                break
            try:
                meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError):
                break
            tier = int(meta["tier"]) if meta.get("tier", "").isdigit() else None
            if (tier, meta.get("stage")) not in HOLDS:
                break
            if not any(s == "waits" for _, s, _ in dep_states(root, base, record["on"], folder.name)):
                break
            if time.monotonic() >= bound:
                break
            _pause(HOLD_POLL)
        out = {"change": folder.name, "released": None}
        if not (folder / "intent.md").is_file():
            return emit(out)
        start, _ = _start_out(root, ident, "build")
        out["released"] = start.get("released")
        if start["refusals"]:
            return emit({**out, "refusals": start["refusals"]}, 1)
        return emit(out)


    ''' + s[old_end:]
    p.write_text(s)

    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = '''        except (OSError, ValueError) as e:
                closed["released"] = []'''
    new = '''        except Exception as e:  # noqa: BLE001 - the change has landed: a report never fails it
                closed["released"] = []'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/
Exit: 1
Output:
    2260 | …record is vouched, unspent (no
    2261 | …hange the yes didn't see waits (`start`
    2262 | …EN:`), the run as it stands has the approved digest, and the change is still where a hold
         |                                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    2263 | …no record, or a plain one."""
    2264 | …
         |

    E501 Line too long (110 > 100)
        --> plugins/factory/scripts/factory.py:5648:101
         |
    5646 |     starts) and `RUN:`, `run`, which must be `run_digest()` of the run as it stands, and `SEEN:`,
    5647 |     the other open changes it overlaps (`waits_on()`) that the question named as the train's to
    5648 |     absorb, and the records ledger vouches for it before it is written (`_vouch()`). Refused, writing nothing,
         |                                                                                                     ^^^^^^^^^^
    5649 |     for a `run` that isn't, `approves` without `run` or `run` without `approves`, and an approval
    5650 |     off its stage. `release` (R6) spends an approving hold whose `release_state()` says it starts,
         |

    Found 2 errors.

### Call 5

Command:
    sed -n 2255,2264p plugins/factory/scripts/factory.py; sed -n 5640,5655p plugins/factory/scripts/factory.py
Exit: 0
Output:
        `RELEASED:`), every id it waits on reads `closed`, no change the yes didn't see waits (`start`
        offers no hold on a change missing from `HELD:` and `SEEN:`), the run as it stands has the approved digest, and the change is still where a hold
        may stand, with no restart, upgrade or reask. None for no record, or a plain one."""
        record = held_record(folder)
        host command, no git write, no stage moved. Refused, writing nothing (R7), under a live
        autopilot run, for no such change, outside a fresh start (`HOLDS`), for no id, an id naming
        the change itself, or one `start` wouldn't wait on now (`dep_states()`).

        With `approves` (303 R3), the hold's answer approved the run `start` showed: the record adds
        `APPROVES:` (`build`, or `spec` for a Tier 2 at `stage: plan`, whose spec-writer alone it
        starts) and `RUN:`, `run`, which must be `run_digest()` of the run as it stands, and `SEEN:`,
        the other open changes it overlaps (`waits_on()`) that the question named as the train's to
        absorb, and the records ledger vouches for it before it is written (`_vouch()`). Refused, writing nothing,
        for a `run` that isn't, `approves` without `run` or `run` without `approves`, and an approval
        off its stage. `release` (R6) spends an approving hold whose `release_state()` says it starts,
        adding `RELEASED:`, vouched, and refuses otherwise, naming why; `wait` (R7) waits it out
        (`hold_wait()`). Every form is refused under autopilot (R12)."""
        if autopilot_running(root):
            return emit({"refusals": ["a hold is the person's answer: never under autopilot"]}, 1)
        if release or wait:

### Call 6

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''    `RELEASED:`), every id it waits on reads `closed`, no change the yes didn't see waits (`start`
        offers no hold on a change missing from `HELD:` and `SEEN:`), the run as it stands has the approved digest, and the change is still where a hold
        may stand, with no restart, upgrade or reask. None for no record, or a plain one."""'''
    new = '''    `RELEASED:`), every id it waits on reads `closed`, no change the yes didn't see waits (`start`
        offers no hold on a change missing from `HELD:` and `SEEN:`), the run as it stands has the
        approved digest, and the change is still where a hold may stand, with no restart, upgrade or
        reask. None for no record, or a plain one."""'''
    assert old in s; s = s.replace(old, new)
    old = '''    the other open changes it overlaps (`waits_on()`) that the question named as the train's to
        absorb, and the records ledger vouches for it before it is written (`_vouch()`). Refused, writing nothing,
        for a `run` that isn't, `approves` without `run` or `run` without `approves`, and an approval
        off its stage.'''
    new = '''    the other open changes it overlaps (`waits_on()`) that the question named as the train's to
        absorb, and the records ledger vouches for it before it is written (`_vouch()`). Refused,
        writing nothing, for a `run` that isn't, `approves` without `run` or `run` without
        `approves`, and an approval off its stage.'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ && uv run --group dev ruff format --check plugins/factory/scripts/
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (126 > 100)
        --> plugins/factory/scripts/factory.py:5651:101
         |
    5649 |     absorb, and the records ledger vouches for it before it is written (`_vouch()`). Refused,
    5650 |     writing nothing, for a `run` that isn't, `approves` without `run` or `run` without
    5651 |     `approves`, and an approval off its stage. `release` (R6) spends an approving hold whose `release_state()` says it starts,
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^
    5652 |     adding `RELEASED:`, vouched, and refuses otherwise, naming why; `wait` (R7) waits it out
    5653 |     (`hold_wait()`). Every form is refused under autopilot (R12)."""
         |

    Found 1 error.

### Call 7

Command:
    uv run --group dev ruff check plugins/factory/scripts/ && uv run --group dev ruff format --check plugins/factory/scripts/
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    6 files already formatted

### Call 8

Command:
    grep -n "def test_hold_refuses\|def _approved\|def test_an_approving\|def test_hold_wait\|def test_a_mixed_wait\|^SAME\|^EDIT_NAMED\|^EVIDENCE\|^RUN_STATE" tests/test_factory.py; sed -n "$(grep -n 'def test_hold_wait' tests/test_factory.py | cut -d: -f1),+30p" tests/test_factory.py
Exit: 0
Output:
            _close(root, ["288-open-one", "290-open-two"][len(pauses) - 1])

        monkeypatch.setattr(factory, "_pause", pause)
        files, head = _files(folder), _git(tree, "rev-parse", "HEAD")
        code, out = _run(capsys, factory.cmd_hold, tree, "008", None, None, None, False, True)
        assert code == 0 and len(pauses) == 2 and pauses[0] == factory.HOLD_POLL, (out, pauses)
        assert _files(folder) == files and _git(tree, "rev-parse", "HEAD") == head, "writes nothing"
        assert out["released"] == _waits(capsys, tree)["released"], out
        assert out["released"]["starts"] is True, out

        # A record gone: it returns at once.
        (folder / "runs" / "held.md").unlink()
        pauses.clear()
        code, out = _run(capsys, factory.cmd_hold, tree, "008", None, None, None, False, True)
        assert code == 0 and pauses == [] and out["released"] is None, out


    # ---------------------------------------------------------------- 303 R10, R11, R13: the words

    PLUGIN = Path(__file__).resolve().parents[1]

### Call 9

Command:
    sed -n 500,560p tests/test_factory.py; grep -n "^import\|^from" tests/test_factory.py
Exit: 0
Output:
        lines = (folder / "runs" / "held.md").read_text(encoding="utf-8").splitlines()
        assert len(lines) == 2 and lines[0] == "HELD: 288", lines
        assert factory.held_approves(folder) is None


    def test_a_hold_from_before_asks_again(tmp_path, capsys) -> None:
        """303 R4: a record in 291's two-line form approves nothing: `start` gives `released: null`
        and the question it gives today, while the wait is open and once it has closed."""
        tree = _held_tree(tmp_path)
        folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
        _write(folder / "runs" / "held.md", "HELD: 288\nSINCE: 2026-12-07T05:00:00Z\n")
        out = _waits(capsys, tree)
        assert out["released"] is None and out["hold"]["on"] == ["288"], out
        assert out["question"].startswith("008-reopen-drafts waits on 288-open-one"), out["question"]
        _close(tmp_path / "host", "288-open-one")
    9:from __future__ import annotations
    11:from pathlib import Path
    13:import pytest
    14:from factory_helpers import _git, _run, factory
    593:import os

### Call 10

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)

    rep('''    if case == "run changed":
            assert "the run changed since it was shown" in out["refusals"][0], out
    ''', '''    if case == "run changed":
            assert "the run changed since it was shown" in out["refusals"][0], out
        if case.startswith("autopilot"):
            assert out["refusals"] == ["a hold is the person's answer: never under autopilot"], out
    ''')
    rep('''def test_an_approving_hold_records_its_run_and_is_vouched(tmp_path, capsys) -> None:''',
        '''def test_an_approving_hold_records_its_run_and_is_vouched(tmp_path, capsys, monkeypatch) -> None:''')
    rep('''    files = _files(folder)
        code, out = _run(capsys, factory.cmd_hold, tree, "008", "288", "build", hold["run"])
        assert code == 0 and _files(folder) == files, "a rerun changes no byte"''',
    '''    files = _files(folder)
        # An hour on, so a record written again would carry another `SINCE:`.
        later = factory._clock() + timedelta(hours=1)
        monkeypatch.setattr(factory, "_clock", lambda: later)
        code, out = _run(capsys, factory.cmd_hold, tree, "008", "288", "build", hold["run"])
        assert code == 0 and _files(folder) == files, "a rerun changes no byte"''')
    rep('''from pathlib import Path
    ''', '''from datetime import timedelta
    from pathlib import Path
    ''')

    # wait test: bounded stub, folder removal, stage leaving, HOLD_WAIT bound
    start = s.index("def test_hold_wait_returns_when_the_last_wait_closes")
    end = s.index("# ---------------------------------------------------------------- 303 R10, R11, R13")
    s = s[:start] + '''def _pauses(monkeypatch, then=None, most: int = 3) -> list[float]:
        """Stand in for `hold --wait`'s pause: each call recorded, `then(n)` run on the n-th, and a
        failure past `most` calls, so a wait that never returns fails rather than loops."""
        pauses: list[float] = []

        def pause(seconds: float) -> None:
            pauses.append(seconds)
            assert len(pauses) <= most, "the wait didn't return"
            if then is not None:
                then(len(pauses))

        monkeypatch.setattr(factory, "_pause", pause)
        return pauses


    def _wait_on(capsys, tree: Path) -> tuple[int, dict]:
        return _run(capsys, factory.cmd_hold, tree, "008", None, None, None, False, True)


    def test_hold_wait_returns_when_the_last_wait_closes(tmp_path, capsys, monkeypatch) -> None:
        """303 R7: `hold --wait` pauses while any id the hold waits on is open, returns once the last
        closes, writes nothing, and prints `start`'s `released`; it returns at once with the record
        gone, and with `released: null`, never a traceback, once the change's folder is gone."""
        root, tree, folder, _ = _approved(tmp_path, capsys, "288,290")
        # Each pause, one more of the two closes: the wait returns only after the second.
        pauses = _pauses(monkeypatch, lambda n: _close(root, ["288-open-one", "290-open-two"][n - 1]))
        files, head = _files(folder), _git(tree, "rev-parse", "HEAD")
        code, out = _wait_on(capsys, tree)
        assert code == 0 and len(pauses) == 2 and pauses[0] == factory.HOLD_POLL, (out, pauses)
        assert _files(folder) == files and _git(tree, "rev-parse", "HEAD") == head, "writes nothing"
        assert out["released"] == _waits(capsys, tree)["released"], out
        assert out["released"]["starts"] is True, out

        # A record gone: it returns at once.
        (folder / "runs" / "held.md").unlink()
        pauses.clear()
        code, out = _wait_on(capsys, tree)
        assert code == 0 and pauses == [] and out["released"] is None, out


    def test_hold_wait_returns_when_the_folder_goes(tmp_path, capsys, monkeypatch) -> None:
        """303 R7: the held change's folder removed while it waits (dropped and closed): the wait
        returns with `released: null`, reading no intent and starting no `start`."""
        root, tree, folder, _ = _approved(tmp_path, capsys)
        import shutil

        pauses = _pauses(monkeypatch, lambda n: shutil.rmtree(folder))
        monkeypatch.setattr(factory, "_start_out", lambda *a: pytest.fail("start read a gone change"))
        code, out = _wait_on(capsys, tree)
        assert code == 0 and len(pauses) == 1, (out, pauses)
        assert out == {"change": "008-reopen-drafts", "released": None}, out


    def test_hold_wait_returns_when_the_change_moves_on(tmp_path, capsys, monkeypatch) -> None:
        """303 R7: the change moved to `stage: build` while it waits (a plain yes after all): one
        pause, then it returns, the hold still open, with nothing to release."""
        root, tree, folder, _ = _approved(tmp_path, capsys)
        intent = folder / "intent.md"

        def build(n: int) -> None:
            intent.write_text(intent.read_text(encoding="utf-8").replace(
                "stage: design", "stage: build"), encoding="utf-8", newline="\\n")  # fmt: skip

        pauses = _pauses(monkeypatch, build)
        code, out = _wait_on(capsys, tree)
        assert code == 0 and len(pauses) == 1 and out["released"] is None, (out, pauses)


    def test_hold_wait_returns_at_its_bound_still_waiting(tmp_path, capsys, monkeypatch) -> None:
        """303 R7: past `HOLD_WAIT` it returns with no pause, the hold still waiting: `starts` false,
        saying what it waits on."""
        root, tree, folder, _ = _approved(tmp_path, capsys)
        monkeypatch.setattr(factory, "HOLD_WAIT", 0)
        pauses = _pauses(monkeypatch)
        code, out = _wait_on(capsys, tree)
        assert code == 0 and pauses == [], (out, pauses)
        assert out["released"]["starts"] is False, out
        assert "still waits on 288" in out["released"]["why"], out


    ''' + s[end:]
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 6 tests/test_factory.py -k "hold_wait or hold_refuses or approving_hold" 2>&1 | tail -3
Exit: 0
Output:
    ......................                                                   [100%]
    22 passed in 50.12s

### Call 11

Command:
    cat >> tests/test_factory.py <<'EOF'


    # ---------------------------------------------------------------- 303, round 1


    def test_a_mixed_wait_releases_once_the_holding_change_closes(tmp_path, capsys) -> None:
        """303 R5 (302 R8): held on the same-code wait (288), with an overlap the yes was told the
        train absorbs (289): `SEEN:` records it, and once 288 closes the hold starts though 289 is
        still open. A change opened after the yes, with the same kind of overlap, still blocks."""
        root = _code_host(tmp_path)
        _write(_open(root, "288-open-one") / "src" / "run_state.py", EDIT_NAMED["src/run_state.py"])
        heat = EVIDENCE.replace("return 1", "return 2")
        _write(_open(root, "289-open-two") / "src" / "evidence.py", heat)
        tree = _open(root, "008-reopen-drafts", "design", 2,
                     problem=SAME + " Heat files: `src/evidence.py`.")  # fmt: skip
        folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
        hold = _waits(capsys, tree)["hold"]
        assert hold["on"] == ["288"] and hold["first"] is True, hold
        code, out = _run(capsys, factory.cmd_hold, tree, "008", "288", "build", hold["run"])
        assert code == 0, out
        assert "SEEN: 289\n" in (folder / "runs" / "held.md").read_text(encoding="utf-8")
        assert factory.vouched(tree, folder, folder / "runs" / "held.md")
        _close(root, "288-open-one")
        out = _waits(capsys, tree)
        assert out["hold"] and out["hold"]["on"] == ["289"], "289 still overlaps, offered typed"
        assert out["released"]["starts"] is True, out["released"]

        _write(_open(root, "290-open-three") / "src" / "evidence.py", heat)
        out = _waits(capsys, tree)
        assert out["released"]["starts"] is False, out["released"]
        assert "a new wait the yes didn't weigh: 290-open-three" in " | ".join(out["released"]["why"])


    BASE_FACTORY = """\
    reviewers = ["code", "test"]
    rounds = 2
    mode = "acceptEdits"

    [light]
    reviewers = ["code"]
    rounds = 1

    [models]
    builder = "sonnet"

    [ui]
    serve = "npm run dev -- --port {port}"
    shoot = "shoot {url} {out}"
    paths = ["web/"]
    """


    def test_the_run_fields_are_the_run_start_names(tmp_path, capsys) -> None:
        """303 R2: on a host whose base branch sets every part of the run, `_run_fields()` gives the
        run `start` names, key for key; `start`'s `hold.run` is taken by `hold`, and is another digest
        once the base branch's `[review] sensitive` list changes."""
        root = _host(tmp_path)
        _write(root / ".sdlc" / "factory.toml", BASE_FACTORY)
        _write(root / ".sdlc" / "config.toml", '[review]\nsensitive = ["docs/"]\n')
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "a run of its own")
        _open(root, "288-open-one")
        tree = _open(root, "008-reopen-drafts", "design", 2, depends="[288]")
        out = _waits(capsys, tree)
        fields = factory._run_fields(tree, 2)
        for key in factory.RUN_KEYS:
            assert fields[key] == out[key], key
        assert (fields["mode"], fields["rounds"], fields["ui"]["serve"]) == (
            "acceptEdits", 2, "npm run dev -- --port {port}"), fields  # fmt: skip
        assert fields["models_at"]["full"]["builder"] == "sonnet", fields["models_at"]
        run = out["hold"]["run"]
        assert run == factory.run_digest(fields, None, ["docs/"])
        _write(root / ".sdlc" / "config.toml", '[review]\nsensitive = ["scripts/"]\n')
        _git(root, "commit", "-qam", "another sensitive list")
        assert _waits(capsys, tree)["hold"]["run"] != run
        code, out = _run(capsys, factory.cmd_hold, tree, "008", "288", "build", run)
        assert code == 1 and "the run changed since it was shown" in out["refusals"][0], out


    def test_a_hold_past_where_it_stands_never_releases(tmp_path, capsys) -> None:
        """303 R5's last condition: a change moved to `stage: build` is refused a release, writing
        nothing; and a `start` carrying a restart, an upgrade or a reask never starts the hold."""
        root, tree, folder, _ = _approved(tmp_path, capsys)
        _close(root, "288-open-one")
        start = _waits(capsys, tree)
        assert start["released"]["starts"] is True, start["released"]
        for key, value in (("restart", {"archive": "decision-1.md", "round": 2}),
                           ("upgraded", {"round": 2, "decision": "D1", "answer": "upgrade"}),
                           (factory.REASK, {"round": 1, "roles": ["code"]})):  # fmt: skip
            state = factory.release_state(tree, folder, {**start, key: value})
            assert state["starts"] is False, key
            assert "a restart, an upgrade or a reask under way" in " | ".join(state["why"]), key
        intent = folder / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace(
            "stage: design", "stage: build"), encoding="utf-8", newline="\n")  # fmt: skip
        files = _files(folder)
        code, out = _run(capsys, factory.cmd_hold, tree, "008", None, None, None, True)
        assert code == 1 and _files(folder) == files, out
        assert any("past where a hold stands" in r for r in out["refusals"]), out
    EOF
    uv run --group dev pytest -q -n 4 tests/test_factory.py -k "mixed_wait_releases or run_fields_are or past_where" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    3 passed in 4.40s

### Call 12

Command:
    cp plugins/factory/scripts/factory.py /tmp/factory303.bak && python3 -c "
    from pathlib import Path
    p=Path('plugins/factory/scripts/factory.py'); s=p.read_text()
    s=s.replace('weighed = [*record[\"on\"], *record[\"seen\"]]','weighed = [*record[\"on\"]]')
    s=s.replace('    if (tier, stage) not in HOLDS:\n        why.append','    if False:\n        why.append')
    s=s.replace('    if start.get(\"restart\") or start.get(\"upgraded\") or start.get(REASK):\n        why.append','    if False:\n        why.append')
    p.write_text(s)" && uv run --group dev pytest -q -n 4 tests/test_factory.py -k "mixed_wait_releases or past_where" 2>&1 | tail -3; cp /tmp/factory303.bak plugins/factory/scripts/factory.py && grep -c 'record\["seen"\]\]' plugins/factory/scripts/factory.py
Exit: 0
Output:
    FAILED tests/test_factory.py::test_a_hold_past_where_it_stands_never_releases
    FAILED tests/test_factory.py::test_a_mixed_wait_releases_once_the_holding_change_closes
    2 failed in 3.59s
    1

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    rep('''    `approves` null; one still waiting on another open change is left out."""''',
    '''    `approves` null; one still waiting on another open change is left out; an approving hold
        whose other wait was dropped is reported, not starting, with why."""''')
    rep('''    for slug in ("held", "plain", "both"):''', '''    for slug in ("held", "plain", "both", "gone", "dropwait"):''')
    rep('''                                ("both", "004", "001,003", ("build", run))):  # fmt: skip
            code, out = _run(capsys, factory.cmd_hold, held[slug], ident, on, *kw)
            assert code == 0, out''',
    '''                                ("both", "004", "001,003", ("build", run)),
                                    ("dropwait", "006", "001,005", ("build", run))):  # fmt: skip
            code, out = _run(capsys, factory.cmd_hold, held[slug], ident, on, *kw)
            assert code == 0, out
        gone = held["gone"] / ".sdlc" / "work" / held["gone"].name / "intent.md"
        gone.write_text(gone.read_text(encoding="utf-8").replace("stage: plan", "stage: dropped"),
                        encoding="utf-8", newline="\\n")  # fmt: skip''')
    rep('''        {"change": "003-plain", "approves": None},
        ], out["released"]''', '''        {"change": "003-plain", "approves": None},
            {"change": "006-dropwait", "approves": "build", "starts": False,
             "why": ["005 was dropped, not landed"]},
        ], out["released"]''')
    p.write_text(s)

    p = Path("tests/test_train.py")
    s = p.read_text()
    old = '''    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("commit"))
        assert code == 0 and out["released"] == [], out'''
    new = '''    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("commit"))
        assert code == 0 and out["released"] == [], out

        # Two closes, each releasing its own: the exit carries both.
        first = {"change": "005-first", "approves": None}
        ran = _answers(monkeypatch, [{"out": {"done": ["merge"], "released": [first]}},
                                     {"out": {"done": ["merge"], "released": released}}])  # fmt: skip
        readings = iter([_step("close"), _step("close", change="003-cc"), {"next": "done"}])
        monkeypatch.setattr(factory.landing, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
        capsys.readouterr()
        code = factory.landing._run_loop(tmp_path)
        out = json.loads(capsys.readouterr().out)
        assert code == 0 and len(ran) == 2, (out, ran)
        assert sorted(r["change"] for r in out["released"]) == [
            "003-held", "004-plain", "005-first"], out["released"]  # fmt: skip'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 2 tests/test_land.py::test_a_close_reports_the_holds_it_released tests/test_train.py::test_the_loop_reports_released_holds 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    2 passed in 12.56s

### Call 14

Command:
    cat >> tests/test_board.py <<'EOF'


    def test_an_approving_hold_names_its_run_on_status_and_the_board(
        repo, monkeypatch, capsys
    ) -> None:
        """303 R9: an approving `runs/held.md` on disk reaches both `status` and the board's card as
        `held_approves`, and the next step names the approved run; once released, neither does."""
        record = repo / ".sdlc" / "work" / "002-draft-history" / "runs" / "held.md"
        _write(record, f"HELD: 1\nSINCE: 2026-12-07T05:00:00Z\nAPPROVES: build\nRUN: {'a' * 64}\n")
        out, a = _status(repo, monkeypatch, capsys)
        rec = next(r for r in a["open"] if r["dir"].endswith("002-draft-history"))
        assert rec["held_approves"] == "build", rec
        assert "then builds on its approved run" in out, out
        card = _cards(repo)["002-draft-history"]
        assert card["held_approves"] == "build", card
        assert "then builds on its approved run" in card["next"], card["next"]

        _write(record, record.read_text(encoding="utf-8") + "RELEASED: 2026-12-08T05:00:00Z\n")
        out, a = _status(repo, monkeypatch, capsys)
        rec = next(r for r in a["open"] if r["dir"].endswith("002-draft-history"))
        assert rec["held_approves"] is None and "approved run" not in out, rec
        card = _cards(repo)["002-draft-history"]
        assert card["held_approves"] is None and "approved run" not in card["next"], card
    EOF
    uv run --group dev pytest -q tests/test_board.py -k approving_hold_names 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    1 passed, 424 deselected in 2.75s

### Call 15

Command:
    cp plugins/factory/scripts/landing.py /tmp/landing303.bak && cp scripts/board.py /tmp/board303.bak && python3 -c "
    from pathlib import Path
    p=Path('plugins/factory/scripts/landing.py'); s=p.read_text()
    assert 'released |= {' in s
    s=s.replace('released |= {','released = {'); p.write_text(s)
    p=Path('scripts/board.py'); s=p.read_text()
    old='sdlc.factory_records.held_approves(folder) if entry[\"held\"] else None'
    assert old in s
    s=s.replace(old,'None'); p.write_text(s)" && uv run --group dev pytest -q -n 2 tests/test_train.py::test_the_loop_reports_released_holds tests/test_board.py::test_an_approving_hold_names_its_run_on_status_and_the_board 2>&1 | tail -3; cp /tmp/landing303.bak plugins/factory/scripts/landing.py && cp /tmp/board303.bak scripts/board.py && git diff --stat -- scripts/board.py plugins/factory/scripts/landing.py
Exit: 0
Output:
    FAILED tests/test_train.py::test_the_loop_reports_released_holds - AssertionE...
    FAILED tests/test_board.py::test_an_approving_hold_names_its_run_on_status_and_the_board
    2 failed in 1.86s
     plugins/factory/scripts/landing.py | 70 ++++++++++++++++++++++++++++++++------
     scripts/board.py                   |  2 ++
     2 files changed, 61 insertions(+), 11 deletions(-)

### Call 16

Command:
    grep -n "After \`hold.answer\`, report" -A16 plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    490:this change. After `hold.answer`, report `NNN-slug: held until <numbers> land, then its run
    491-starts`, and wait for them, with `run_in_background`:
    492-
    493-```bash
    494-uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --wait
    495-```
    496-
    497-It reads what the hold waits on every half minute and writes nothing. It returns once none is
    498-open, the hold is gone, or the change has moved on, or after nearly two hours with the hold still
    499-waiting. It prints `start`'s `released`. When it exits, run Step 0 again for this change: its
    500-`released` says whether the run starts with no question. If it still waits, run `hold <NNN>
    501---wait` again. If this session ends first, nothing waits: the landing that closes the last of them
    502-reports the release, and `/sdlc:status` and the board name `/sdlc-factory:build NNN`, which
    503-starts the approved run with no question.
    504-
    505-**For a seed, first open the change** the yes approved:
    506-

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    s = p.read_text()
    old = s[s.index("this change. After `hold.answer`, report `NNN-slug: held until <numbers> land, then its run"):s.index("**For a seed, first open the change**")]
    new = '''this change. After `hold.answer`, report `NNN-slug: held until <numbers> land, then its run
    starts`, and that it starts by itself only while this session stays open; if it ends first, they
    run `/sdlc-factory:build NNN` once those have landed, which starts the approved run and asks no
    question. Then wait for them, with `run_in_background` and `timeout: 7200000` (a background
    command is otherwise stopped after ten minutes):

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --wait
    ```

    It reads what the hold waits on every half minute and writes nothing. It returns once none is
    open, the hold is gone, or the change has moved on, or after nearly two hours with the hold still
    waiting, and prints `start`'s `released`. When it exits, read that `released` first. When its
    `why` still says `still waits on`, and names nothing else, the hold is only still waiting: run
    `hold <NNN> --wait` again, the same way, with no Step 0, no `fresh` and no question. Otherwise
    run Step 0 again for this change: its `released` says whether the run starts with no question,
    or shows why it stops and asks. If this session ends first, nothing waits: the landing that
    closes the last of them reports the release, and `/sdlc:status` and the board name
    `/sdlc-factory:build NNN`, which starts the approved run with no question.

    '''
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    cat >> tests/test_factory.py <<'EOF'


    @pytest.mark.portable
    def test_the_build_skill_waits_out_a_hold_in_the_open(tmp_path) -> None:
        """303 R10, round 1: the wait gets the two hours its bound assumes, its return is read before
        Step 0 so a hold still waiting is waited on again with no question, and the report says the
        run starts by itself only while the session stays open."""
        skill = _flat("plugins/factory/skills/build/SKILL.md")
        assert "`timeout: 7200000`" in skill
        assert "with no Step 0, no `fresh` and no question" in skill
        assert "only while this session stays open" in skill
    EOF
    uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_factory.py -k "build_skill or skills" 2>&1 | tail -1
Exit: 0
Output:
    515 passed in 1.84s

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = '''                                whose yes approved the run, APPROVES: build or spec and RUN: its
                                    digest, vouched, and RELEASED: once hold --release spent it;'''
    new = '''                                whose yes approved the run, APPROVES: build or spec, RUN: its
                                    digest and SEEN: the overlaps the yes was told the train absorbs,
                                    vouched, and RELEASED: once hold --release spent it;'''
    assert old in s; s = s.replace(old, new); p.write_text(s)
    p = Path(".sdlc/work/303-held-build-continues/plan.md")
    s = p.read_text()
    old = '''- **A new wait blocks whenever `start` offers a hold** on a change the record doesn't name. That
      includes a typed-only overlap, as R5 words it ("start itself offers no new hold").'''
    new = '''- **A new wait blocks whenever `start` offers a hold** on a change the record doesn't name. That
      includes a typed-only overlap, as R5 words it ("start itself offers no new hold"). The approving
      record names the overlaps the yes was told the train absorbs on a vouched `SEEN:` line, which
      `hold` reads from `waits_on()`, so a mixed wait releases once its holding change closes, while an
      overlap that appeared after the yes still blocks (round 1).
    - **`hold --wait` returns `released: null` once the change's folder is gone**, without reading
      `start` (round 1).'''
    assert old in s; s = s.replace(old, new); p.write_text(s)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    4300 + def test_an_approving_hold_names_its_run_on_status_and_the_board(repo, monkeypatch, capsys) -> None:
    4301 |     """303 R9: an approving `runs/held.md` on disk reaches both `status` and the board's card as
         |

    unformatted: File would be reformatted
        --> tests/test_land.py:4535:10
         |
    4534 |         {"change": "003-plain", "approves": None},
         -         {"change": "006-dropwait", "approves": "build", "starts": False,
         -          "why": ["005 was dropped, not landed"]},
    4535 +         {
    4536 +             "change": "006-dropwait",
    4537 +             "approves": "build",
    4538 +             "starts": False,
    4539 +             "why": ["005 was dropped, not landed"],
    4540 +         },
    4541 |     ], out["released"]
         |

    2 files would be reformatted, 393 files already formatted

### Call 19

Command:
    uv run --group dev ruff format tests/test_board.py tests/test_land.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files reformatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    395 files already formatted
    [This command modified 1 file you've previously read: tests/test_board.py. Call Read before editing.]

### Call 20

Command:
    uv run --group dev pytest -q -n 6 tests/test_factory.py tests/test_factory_seed.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_board.py tests/test_registry.py tests/test_defaults.py tests/test_nothing_local.py tests/test_windows.py
Exit: 0
Output:
    ........................................................................ [ 14%]
    ........................................................................ [ 19%]
    ........................................................................ [ 24%]
    ........................................................................ [ 29%]
    ........................................................................ [ 34%]
    ........................................................................ [ 39%]
    ............................................................s.ssssss.s.. [ 44%]
    ...................s................................s................... [ 49%]
    ........sssssss...............sssss.........s........s......s.....s....s [ 54%]
    ........................................................................ [ 59%]
    ........................................................................ [ 63%]
    ........ss.............................................................. [ 68%]
    ........................................................................ [ 73%]
    ........................................................................ [ 78%]
    ........................................................................ [ 83%]
    ........................................................................ [ 88%]
    ........................................................................ [ 93%]
    ........................................................................ [ 98%]
    ........................                                                 [100%]
    1435 passed, 29 skipped in 130.42s (0:02:10)

### Call 21

Command:
    uv run --group dev pytest -q -n 6 tests/test_land.py tests/test_train.py
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bewab99ab. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/3e6de652-103a-42a3-9c11-bd99c394f230/tasks/bewab99ab.ou

### Call 22

Command:
    for i in $(seq 58); do grep -qE "passed|failed" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/3e6de652-103a-42a3-9c11-bd99c394f230/tasks/bewab99ab.output && break; sleep 10; done; tail -3 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/3e6de652-103a-42a3-9c11-bd99c394f230/tasks/bewab99ab.output
Exit: 0
Output:
    356 passed, 1 skipped in 496.24s (0:08:16)

    [exited with code 0]

## Run 2

Session: 3e6de652-103a-42a3-9c11-bd99c394f230
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q -n 8 tests/test_land.py tests/test_train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 20%]
    ........................................................................ [ 40%]
    ........................................................................ [ 60%]
    ........................................................................ [ 80%]
    ..........s..........................................................    [100%]
    356 passed, 1 skipped in 420.21s (0:07:00)

## Run 3

Session: 3e6de652-103a-42a3-9c11-bd99c394f230
Task: fix

### Call 1

Command:
    grep -nE "FAILED|Error|^ *E " .sdlc/work/303-held-build-continues/build/round-2.gate.md | head -30
Exit: 0
Output:
    84:    E       AssertionError: drop the argument:
    85:    E         test_factory.py: test_the_build_skill_waits_out_a_hold_in_the_open: tmp_path
    86:    E       assert ['test_factor...en: tmp_path'] == []
    87:    E
    88:    E         Left contains one more item: 'test_factory.py: test_the_build_skill_waits_out_a_hold_in_the_open: tmp_path'
    89:    E         Use -v to get more diff
    91:    tests/test_suite_shape.py:55: AssertionError
    93:    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses

### Call 2

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py tests/test_factory.py::test_the_build_skill_waits_out_a_hold_in_the_open && uv run --group dev ruff check tests/test_factory.py && uv run --group dev ruff format --check tests/test_factory.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed in 0.59s
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

