# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ed2d3dda-8bab-4400-8b1e-da0f277d4492
Task: review

### Call 1

Command:
    ls -R .sdlc/work/317-gate-queue-leftovers; git log --oneline -5; git status --short; git diff --stat main...HEAD
Exit: 0
Output:
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    step.md
    c7f40854 File 2026-12-08-12
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready
    c4dd1542 Close 309-gate-slot-queue
    cce286b1 Gate slots go to a queue: landings first, then changes others wait on, then who waited longest
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/board.py
     M scripts/closing.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_windows.py
    ?? .sdlc/work/317-gate-queue-leftovers/

### Call 2

Command:
    git diff HEAD -- docs plugins scripts
Exit: 0
Output:
    +                time.sleep(SLOT_GRACE_POLL)
    +                continue
    +            # Behind the head, a free slot means memory is read too (317), as `gate_slot()` does.
    +            if (held is not None or free) and _short_of_memory():
    +                if held is not None:
    +                    _slot_unlock(fds[held])
    +                    held = None
                     if time.monotonic() - start >= wait:
                         raise MemoryTimeout
                     if not short_said:
    @@ -3746,9 +3753,6 @@ def _hand_slot(
                         short_said = True
                     time.sleep(MEMORY_POLL)
                     continue
    -            if held is None and not said and time.monotonic() - start < SLOT_GRACE:
    -                time.sleep(SLOT_GRACE_POLL)
    -                continue
                 if held is None:
                     if time.monotonic() - start >= wait:
                         raise SlotTimeout

### Call 3

Command:
    git diff HEAD -- tests
Exit: 0
Output:
    +@pytest.mark.skipif(os.name == "nt", reason="the flock pair; Windows has its own")
    +def test_the_main_locks_unlock_lets_go_with_the_descriptor_still_open(tmp_path: Path) -> None:
    +    """317: `closing._unlock()` releases a flock itself, never leaving it to the descriptor's
    +    close: once it returns, another descriptor takes the lock without waiting."""
    +    path = tmp_path / "lock"
    +    held = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
    +    other = os.open(path, os.O_RDWR)
    +    try:
    +        sdlc.closing._lock(held)
    +        assert not sdlc._try_lock(other), "the lock wasn't taken"
    +        sdlc.closing._unlock(held)
    +        assert sdlc._try_lock(other), "the lock was kept past `_unlock()`"
    +    finally:
    +        os.close(other)
    +        os.close(held)
    +
    +
     @pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
     def test_status_prints_utf8_under_a_code_page_without_its_marks(tmp_path: Path) -> None:
         """R5: a console in cp1252 has no `■`; the script writes UTF-8 anyway, and exits 0."""

### Call 4

Command:
    grep -n "MemoryWaitExpired\|MemoryTimeout\|^def memory_pressure\|^def _short_of_memory\|^SLOT_\|^MEMORY_\|^def main\|def cmd_check\|def cmd_gate\b\|no memory came free" plugins/factory/scripts/factory.py scripts/sdlc.py; grep -n "def test_.*memory\|def test_.*park" tests/test_gate_queue.py tests/test_gate_slots.py tests/test_parking.py tests/test_memory*.py 2>/dev/null; ls tests; grep -n "^def _repo\|^def _common\|^def _jsons" -A18 tests/test_gate_queue.py; grep -n "_flock_unlock\|_unlock(\|_release(\|_inherit_lock" scripts/*.py
Exit: 0
Output:
    scripts/sdlc.py:822:def main_root(root: Path) -> Path:
    scripts/sdlc.py:3047:def cmd_checks(root: Path, ident: str) -> int:
    scripts/sdlc.py:3276:SLOT_NAME = "sdlc-factory-gate-{}.lock"
    scripts/sdlc.py:3277:SLOT_POLL = 0.25
    scripts/sdlc.py:3278:SLOT_GRACE = 0.25
    scripts/sdlc.py:3279:SLOT_GRACE_POLL = 0.01
    scripts/sdlc.py:3282:SLOT_WAIT = GATE_TIMEOUT
    scripts/sdlc.py:3305:MEMORY_POLL = 5.0
    scripts/sdlc.py:3306:MEMORY_PSI = 10.0
    scripts/sdlc.py:3307:MEMORY_FREE = 0.10
    scripts/sdlc.py:3308:MEMORY_LOAD = 90
    scripts/sdlc.py:3347:def memory_pressure() -> bool | None:
    scripts/sdlc.py:3388:def _short_of_memory() -> bool:
    scripts/sdlc.py:3401:class MemoryTimeout(SlotTimeout):
    scripts/sdlc.py:3721:    share one clock: past `wait` with no slot, `SlotTimeout`, or `MemoryTimeout` when a slot was
    scripts/sdlc.py:3749:                    raise MemoryTimeout
    scripts/sdlc.py:3839:def cmd_gate(root: Path, ident: str) -> int:
    scripts/sdlc.py:3904:    except MemoryTimeout:
    scripts/sdlc.py:12611:def main() -> int:
    (eval):1: no matches found: tests/test_memory*.py

### Call 5

Command:
    ls tests; grep -rn "def test_.*memory" tests | head -40; grep -n "^def _repo\|^def _common\|^def _jsons" -A18 tests/test_gate_queue.py; grep -rn "_flock_unlock\|_unlock(\|_release(\|_inherit_lock" scripts
Exit: 0
Output:
    scripts/sdlc.py:3777:            _slot_unlock(fds[held])
    scripts/sdlc.py:3810:        # and `closing._unlock()` is the one copy of it.
    scripts/sdlc.py:3820:            closing._unlock(fd)
    scripts/sdlc.py:7321:def cmd_release(
    scripts/sdlc.py:7558:def cli_release(root: Path, home: Path, args) -> int:
    scripts/sdlc.py:7559:    return cmd_release(root, args.check, args.version, args.metrics)
    scripts/sdlc.py:10992:def latest_release(source: str | None) -> tuple[str | None, str | None]:
    scripts/sdlc.py:11158:    latest, why = latest_release(source)
    scripts/board.py:234:        _release(fd)
    scripts/board.py:335:def _release(fd: int) -> None:
    scripts/board.py:336:    """The factory's `_unlock()`: Windows unlocks the byte; elsewhere the flock is let go here,
    scripts/closing.py:8:`_lock_depth()`, `_inherit_lock()`, `LOCK_HELD_ENV`), and `_push()` with `_push_plan()`. This
    scripts/closing.py:75:def _msvcrt_unlock(fd: int) -> None:
    scripts/closing.py:88:def _flock_unlock(fd: int) -> None:
    scripts/closing.py:90:    `factory.py`'s `_unlock()` does: a lock held past its use is the trap 309 hit."""
    scripts/closing.py:97:_lock, _unlock = (_msvcrt_lock, _msvcrt_unlock) if os.name == "nt" else (_flock_lock, _flock_unlock)
    scripts/closing.py:150:            _unlock(fd)
    scripts/closing.py:155:def _inherit_lock(home: Path, held: str | None) -> bool:
    scripts/closing.py:948:    its merge runs under the parent's hold (`_inherit_lock()`), told by `LOCK_HELD_ENV`, which
    scripts/closing.py:957:    _inherit_lock(main, held)

### Call 6

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_gate_queue.py tests/test_hand_gate.py::test_the_hand_gates_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait tests/test_hand_gate.py::test_a_hand_gate_behind_the_head_waits_on_memory tests/test_hand_gate.py::test_a_hand_gate_waits_while_memory_is_short tests/test_hand_gate.py::test_a_hand_gate_past_its_memory_wait_refuses tests/test_hand_gate.py::test_the_hand_gate_takes_its_ticket_away_on_every_way_out tests/test_board.py::test_the_boards_release_lets_go_with_the_descriptor_still_open tests/test_board.py::test_reading_autopilot_creates_nothing_and_holds_nothing tests/test_windows.py::test_the_main_locks_unlock_lets_go_with_the_descriptor_still_open tests/test_factory_park.py::test_a_gate_waits_while_memory_is_short tests/test_factory_park.py::test_a_memory_wait_past_its_bound_parks_on_memory tests/test_factory_park.py::test_a_landing_gate_past_its_memory_wait_names_memory
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..............................................                           [100%]
    46 passed in 55.37s

### Call 7

Command:
    S=$(mktemp -d) && cat > "$S/test_e2e_behind.py" <<'EOF'
    """Scratch: a build round's real gate and check, behind the head, under memory pressure."""
    import json
    import os

    import test_factory_park as p

    factory = p.factory


    def test_behind(tmp_path, capfd, monkeypatch):
        root = p._busy_change(tmp_path, "true", park="")
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.6)
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
        monkeypatch.setattr(factory, "memory_pressure", lambda: True)
        where = factory.Path(
            p.subprocess.run(["git", "-C", str(root), "rev-parse", "--path-format=absolute",
                              "--git-common-dir"], capture_output=True, encoding="utf-8").stdout.strip())
        token, fd = factory._take_ticket(where, "009-ahead", "land", 0)
        try:
            capfd.readouterr()
            code = factory.cmd_gate(root, "008")
            got = capfd.readouterr()
            print("GATE", code, got.out, got.err)
            code = factory.cmd_check(root, "008")
            got = capfd.readouterr()
            print("CHECK", code, got.err)
            # every slot held: still the busy-slot answer
            held = os.open(where / factory.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT, 0o644)
            for n in range(1, factory.load_config(root)[0]["gate_jobs"]):
                raise AssertionError("more than one slot")
            assert factory._try_lock(held)
            code = factory.cmd_check(root, "008")
            got = capfd.readouterr()
            print("CHECK-held", code, got.err)
            os.close(held)
        finally:
            factory._drop_ticket(where, token, fd)
        with capfd.disabled():
            pass
    EOF
    sed -i '' 's/^    with capfd.disabled():\n        pass$//' "$S/test_e2e_behind.py"; PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider --rootdir "$S" -c pyproject.toml --confcutdir "$PWD" "$S/test_e2e_behind.py"; echo "S=$S"
Exit: 0
Output:
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-3684/test_behind0')
    capfd = <_pytest.capture.CaptureFixture object at 0x1096d0530>
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x1096d07a0>

        def test_behind(tmp_path, capfd, monkeypatch):
            root = p._busy_change(tmp_path, "true", park="")
            monkeypatch.setattr(factory, "SLOT_WAIT", 0.6)
            monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
            monkeypatch.setattr(factory, "memory_pressure", lambda: True)
            where = factory.Path(
    >           p.subprocess.run(["git", "-C", str(root), "rev-parse", "--path-format=absolute",
                ^^^^^^^^^^^^
                                  "--git-common-dir"], capture_output=True, encoding="utf-8").stdout.strip())
    E       AttributeError: module 'test_factory_park' has no attribute 'subprocess'

    <tmp>/tmp.pp1zHH3i3a/test_e2e_behind.py:16: AttributeError
    =========================== short test summary info ============================
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.pp1zHH3i3a/test_e2e_behind.py::test_behind
    1 failed in 1.66s
    S=<tmp>/tmp.pp1zHH3i3a

### Call 8

Command:
    S=<tmp>/tmp.pp1zHH3i3a && sed -i '' -e 's/p\.subprocess\.run/subprocess.run/' -e 's/^import os$/import os\nimport subprocess/' "$S/test_e2e_behind.py" && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider --rootdir "$S" -c pyproject.toml --confcutdir "$PWD" "$S/test_e2e_behind.py"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    CHECK-held 1 008-reopen-drafts: waiting for a gate slot (1 of 1 in use)
    008-reopen-drafts: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    008-reopen-drafts: no gate slot came free in 0.8s, so the check didn't run

    .
    1 passed in 4.49s

### Call 9

Command:
    S=<tmp>/tmp.pp1zHH3i3a && sed -i '' -E 's/^( +)print\((.*)\)$/\1with capfd.disabled():\
    \1    print(\2)/' "$S/test_e2e_behind.py" && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider --rootdir "$S" -c pyproject.toml --confcutdir "$PWD" "$S/test_e2e_behind.py"
Exit: 0
Output:
        "since": "2026-12-08T02:09:23Z",
        "retry": "2026-12-08T02:14:23Z",
        "deadline": "2026-12-08T03:09:23Z",
        "attempts": 1,
        "notes": []
      },
      "to": ".sdlc/work/008-reopen-drafts/runs/parked.md"
    }
     008-reopen-drafts: waiting for memory (the machine reports memory pressure)
    008-reopen-drafts: busy: memory held by other processes until unknown: parked until 2026-12-08T02:14:23Z, deadline 2026-12-08T03:09:23Z

    CHECK 1 008-reopen-drafts: waiting for memory (the machine reports memory pressure)
    008-reopen-drafts: no memory came free in 0.6s, so the check didn't run

    CHECK-held 1 008-reopen-drafts: waiting for a gate slot (1 of 1 in use)
    008-reopen-drafts: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    008-reopen-drafts: no gate slot came free in 0.8s, so the check didn't run

    .
    1 passed in 4.00s

### Call 10

Command:
    S=<tmp>/tmp.pp1zHH3i3a && cat > "$S/test_nograce.py" <<'EOF'
    """Scratch: the two grace tests with SLOT_GRACE forced to 0; each must fail."""
    import test_gate_queue as q
    import test_hand_gate as h
    from test_hand_gate import repo  # noqa: F401


    class NoGrace:
        def __init__(self, real):
            self.real = real

        def setattr(self, target, name, value):
            self.real.setattr(target, name, 0.0 if name == "SLOT_GRACE" else value)


    def test_factory_without_grace(tmp_path, capsys, monkeypatch):
        q.test_the_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait(
            tmp_path, capsys, NoGrace(monkeypatch))


    def test_hand_without_grace(repo, capsys, monkeypatch):  # noqa: F811
        h.test_the_hand_gates_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait(
            repo, capsys, NoGrace(monkeypatch))
    EOF
    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider --rootdir "$S" -c pyproject.toml --confcutdir "$PWD" --tb=line "$S/test_nograce.py"
Exit: 1
Output:
    E   assert (1, 0.3) == (1, 0.0)

          At index 1 diff: 0.3 != 0.0
          Use -v to get more diff
    ----------------------------- Captured stderr call -----------------------------
    008-reopen-drafts: waiting for a gate slot (2 of 2 in use)
    008-reopen-drafts: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    <path-to-clone>/.claude/worktrees/317-gate-queue-leftovers/tests/test_gate_queue.py:465: assert (1, 0.3) == (1, 0.0)
    E   assert (1, 0.3) == (1, 0.0)

          At index 1 diff: 0.3 != 0.0
          Use -v to get more diff
    ----------------------------- Captured stderr call -----------------------------
    008-reopen-drafts: waiting for a gate slot (2 of 2 in use), up to 1 minutes
    008-reopen-drafts: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    <path-to-clone>/.claude/worktrees/317-gate-queue-leftovers/tests/test_hand_gate.py:1264: assert (1, 0.3) == (1, 0.0)
    =========================== short test summary info ============================
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.pp1zHH3i3a/test_nograce.py::test_factory_without_grace
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.pp1zHH3i3a/test_nograce.py::test_hand_without_grace
    2 failed in 2.15s

### Call 11

Command:
    git status --short
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/board.py
     M scripts/closing.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_windows.py
    ?? .sdlc/work/317-gate-queue-leftovers/

## Run 2

Session: 0592a624-f318-4f0d-8c8e-aa9e11d7910f
Task: mend

### Call 1

Command:
    ls -R .sdlc/work/317-gate-queue-leftovers; git status --short; git log --oneline -8; ls -d "${TMPDIR:-/tmp}"/tmp.pp1zHH3i3a /tmp/tmp.pp1zHH3i3a 2>/dev/null; true
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/board.py
     M scripts/closing.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_windows.py
    ?? .sdlc/work/317-gate-queue-leftovers/
    c7f40854 File 2026-12-08-12
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready
    c4dd1542 Close 309-gate-slot-queue
    cce286b1 Gate slots go to a queue: landings first, then changes others wait on, then who waited longest
    c09c8c74 Close 303-held-build-continues
    6e3ac724 A held build starts on its own once what it waits on lands
    bddbcc16 Close 307-retro-figure-gaps
    <tmp>//tmp.pp1zHH3i3a

### Call 2

Command:
    git diff
Exit: 0
Output:
    +@pytest.mark.skipif(os.name == "nt", reason="the flock pair; Windows has its own")
    +def test_the_main_locks_unlock_lets_go_with_the_descriptor_still_open(tmp_path: Path) -> None:
    +    """317: `closing._unlock()` releases a flock itself, never leaving it to the descriptor's
    +    close: once it returns, another descriptor takes the lock without waiting."""
    +    path = tmp_path / "lock"
    +    held = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
    +    other = os.open(path, os.O_RDWR)
    +    try:
    +        sdlc.closing._lock(held)
    +        assert not sdlc._try_lock(other), "the lock wasn't taken"
    +        sdlc.closing._unlock(held)
    +        assert sdlc._try_lock(other), "the lock was kept past `_unlock()`"
    +    finally:
    +        os.close(other)
    +        os.close(held)
    +
    +
     @pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
     def test_status_prints_utf8_under_a_code_page_without_its_marks(tmp_path: Path) -> None:
         """R5: a console in cp1252 has no `■`; the script writes UTF-8 anyway, and exits 0."""

### Call 3

Command:
    ls -la "${TMPDIR}"tmp.pp1zHH3i3a
Exit: 0
Output:
    total 16
    drwx------@    4 <term>  staff     128  8 Dec 10:09 .
    drwx------@ 6628 <term>  staff  212096  8 Dec 10:09 ..
    -rw-r--r--@    1 <term>  staff    1676  8 Dec 10:09 test_e2e_behind.py
    -rw-r--r--@    1 <term>  staff     786  8 Dec 10:09 test_nograce.py

### Call 4

Command:
    S="${TMPDIR}tmp.pp1zHH3i3a" && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider --rootdir "$S" -c pyproject.toml --confcutdir "$PWD" "$S/test_e2e_behind.py"
Exit: 0
Output:
        "since": "2026-12-08T02:10:27Z",
        "retry": "2026-12-08T02:15:27Z",
        "deadline": "2026-12-08T03:10:27Z",
        "attempts": 1,
        "notes": []
      },
      "to": ".sdlc/work/008-reopen-drafts/runs/parked.md"
    }
     008-reopen-drafts: waiting for memory (the machine reports memory pressure)
    008-reopen-drafts: busy: memory held by other processes until unknown: parked until 2026-12-08T02:15:27Z, deadline 2026-12-08T03:10:27Z

    CHECK 1 008-reopen-drafts: waiting for memory (the machine reports memory pressure)
    008-reopen-drafts: no memory came free in 0.7s, so the check didn't run

    CHECK-held 1 008-reopen-drafts: waiting for a gate slot (1 of 1 in use)
    008-reopen-drafts: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    008-reopen-drafts: no gate slot came free in 0.8s, so the check didn't run

    .
    1 passed in 4.19s

### Call 5

Command:
    S="${TMPDIR}tmp.pp1zHH3i3a" && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider --rootdir "$S" -c pyproject.toml --confcutdir "$PWD" --tb=line "$S/test_nograce.py"
Exit: 1
Output:
    E   assert (1, 0.3) == (1, 0.0)

          At index 1 diff: 0.3 != 0.0
          Use -v to get more diff
    ----------------------------- Captured stderr call -----------------------------
    008-reopen-drafts: waiting for a gate slot (2 of 2 in use)
    008-reopen-drafts: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    <path-to-clone>/.claude/worktrees/317-gate-queue-leftovers/tests/test_gate_queue.py:465: assert (1, 0.3) == (1, 0.0)
    E   assert (1, 0.3) == (1, 0.0)

          At index 1 diff: 0.3 != 0.0
          Use -v to get more diff
    ----------------------------- Captured stderr call -----------------------------
    008-reopen-drafts: waiting for a gate slot (2 of 2 in use), up to 1 minutes
    008-reopen-drafts: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    <path-to-clone>/.claude/worktrees/317-gate-queue-leftovers/tests/test_hand_gate.py:1264: assert (1, 0.3) == (1, 0.0)
    =========================== short test summary info ============================
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.pp1zHH3i3a/test_nograce.py::test_factory_without_grace
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.pp1zHH3i3a/test_nograce.py::test_hand_without_grace
    2 failed in 1.99s

### Call 6

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_gate_queue.py tests/test_hand_gate.py::test_the_hand_gates_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait tests/test_hand_gate.py::test_a_hand_gate_behind_the_head_waits_on_memory tests/test_hand_gate.py::test_a_hand_gate_waits_while_memory_is_short tests/test_hand_gate.py::test_a_hand_gate_past_its_memory_wait_refuses tests/test_hand_gate.py::test_the_hand_gate_takes_its_ticket_away_on_every_way_out tests/test_board.py::test_the_boards_release_lets_go_with_the_descriptor_still_open tests/test_board.py::test_reading_autopilot_creates_nothing_and_holds_nothing tests/test_windows.py::test_the_main_locks_unlock_lets_go_with_the_descriptor_still_open tests/test_factory_park.py::test_a_gate_waits_while_memory_is_short tests/test_factory_park.py::test_a_memory_wait_past_its_bound_parks_on_memory tests/test_factory_park.py::test_a_landing_gate_past_its_memory_wait_names_memory
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..............................................                           [100%]
    46 passed in 29.37s

### Call 7

Command:
    git status --short
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/board.py
     M scripts/closing.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_windows.py
    ?? .sdlc/work/317-gate-queue-leftovers/

