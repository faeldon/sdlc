# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ce917f0f-4cde-415e-ad91-0be390e4fe4b
Task: land-review

### Call 1

Command:
    ls .sdlc/work/317-gate-queue-leftovers .sdlc/work/317-gate-queue-leftovers/build .sdlc/work/317-gate-queue-leftovers/reviews/*; git log --oneline 85b761c8c16ae08f0e78ce17929327279cb597f3..HEAD; git diff --stat 85b761c8c16ae08f0e78ce17929327279cb597f3...HEAD
Exit: 0
Output:
     .sdlc/work/317-gate-queue-leftovers/runs/mended    |   2 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/reviewer-ui.sessions                      |   1 +
     .../runs/reviewer-ux.sessions                      |   1 +
     .sdlc/work/317-gate-queue-leftovers/runs/step.md   |   6 +
     docs/REFERENCE.md                                  |   3 +-
     plugins/factory/README.md                          |   4 +-
     plugins/factory/scripts/factory.py                 |  31 +-
     scripts/board.py                                   |   8 +-
     scripts/closing.py                                 |   8 +-
     scripts/sdlc.py                                    |  26 +-
     tests/test_board.py                                |  16 +
     tests/test_gate_queue.py                           |  65 ++
     tests/test_hand_gate.py                            |  58 ++
     tests/test_windows.py                              |  17 +
     43 files changed, 2164 insertions(+), 30 deletions(-)

### Call 2

Command:
    git diff 85b761c8c16ae08f0e78ce17929327279cb597f3...HEAD -- . ':!.sdlc'; cat .sdlc/work/317-gate-queue-leftovers/reviews/round-1/behaviour.md; ls .sdlc/work/317-gate-queue-leftovers/checks.md; ls .sdlc/work/317-gate-queue-leftovers/build
Exit: 0
Output:
    - **Hand gate:** I checked it only through its named tests of `_hand_slot()` and the gate that uses it, not in the end-to-end script.
    - **Whole suite:** its result for this round is the gate record, `build/round-1.gate.md`, which is a PASS.
    - **Not a change:** a gate behind the head that is waiting on memory prints the memory line but no place line. A head under pressure already behaved this way.
    - **Earlier citations:** the commands the script rejected edited or wrote my scratch scripts and ran them in one go. I did not repeat those edits. I read the two finished scripts and ran each with a single-line command, cited below.

    ## Evidence

    $ S="${TMPDIR}tmp.pp1zHH3i3a" && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider --rootdir "$S" -c pyproject.toml --confcutdir "$PWD" "$S/test_e2e_behind.py"

    $ S="${TMPDIR}tmp.pp1zHH3i3a" && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider --rootdir "$S" -c pyproject.toml --confcutdir "$PWD" --tb=line "$S/test_nograce.py"

    $ uv run --group dev pytest -q -p no:cacheprovider tests/test_gate_queue.py tests/test_hand_gate.py::test_the_hand_gates_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait tests/test_hand_gate.py::test_a_hand_gate_behind_th

    $ git status --short
    ls: .sdlc/work/317-gate-queue-leftovers/checks.md: No such file or directory
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 3

Command:
    grep -n "memory\|^def _\|^def repo\|fixture" tests/test_factory_park.py | head -60; grep -n "^def _repo\|^def _common\|^def _jsons\|^def _tickets\|^factory\|^NAME\|^def _run\|^def _change" -A8 tests/test_gate_queue.py | head -90; grep -n "def cmd_check\|def cmd_gate\|def memory_pressure\|def _short_of_memory\|^SLOT_\|^MEMORY" -A6 plugins/factory/scripts/factory.py
Exit: 0
Output:
    5577-def _clock() -> datetime:
    5578-    """Now, to the second, in UTC: the one clock a park reads, which the tests stand in for."""
    5579-    return datetime.now(UTC).replace(microsecond=0)
    5580-
    --
    5590:def cmd_check(root: Path, ident: str) -> int:
    5591-    """Run the base branch's `[commands] check` in the change's worktree, as `gate` does, holding
    5592-    one of the same `gate_jobs` slots while it runs, its output straight through and its exit code
    5593-    the command's: an agent's full run of the suite, waiting its turn with the gates. Writes
    5594-    nothing and proves nothing to the script: the gate's record stays the one proof of a build.
    5595-    With the base branch's `[park] exit` set, the output is caught and printed once the command
    5596-    ends, so a busy answer's lines can be read: its code is returned unchanged, with one
    --
    5646:def cmd_gate(root: Path, ident: str, land: bool = False, build: bool = False) -> int:
    5647-    """Run the base branch's `[commands] check` in the change's worktree on its newest build, and
    5648-    add the attempt to `build/round-<N>.gate.md`; with `land`, on the change as a landing rebased
    5649-    it, into `build/land-<n>.gate.md`. With `land` and `build`, its `[commands] build` instead,
    5650-    once at a landing train's tip (`landing._train_build()`), into `build/land-<n>.build.md`,
    5651-    first line `BUILD:`; never in a build round. PASS only on exit 0, within `GATE_TIMEOUT`, with
    5652-    the tree as it found it. Writes only that file, its copy of the output holding no path of

### Call 4

Command:
    S="${TMPDIR}b317land"; mkdir -p "$S"; echo "$S"; cat > "$S/test_e2e.py" <<'EOF'
    import json, os
    import pytest
    from factory_helpers import NAME, _build_report, _change, _gate_config, factory


    def test_e2e(tmp_path, capfd, monkeypatch):
        root = _change(tmp_path)
        _gate_config(root, "true")
        _build_report(root, 1)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.7)
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
        monkeypatch.setattr(factory, "memory_pressure", lambda: True)
        where = factory._slot_dir(root)
        token, fd = factory._take_ticket(where, "009-ahead", "land", 0)
        try:
            capfd.readouterr()
            taken = os.open(where / factory.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT, 0o644)
            assert factory._try_lock(taken)
            code = factory.cmd_check(root, "008")
            got = capfd.readouterr()
            print("HELD check", code, got.err)
            os.close(taken)
            code = factory.cmd_check(root, "008")
            got = capfd.readouterr()
            print("FREE check", code, got.err)
            code = factory.cmd_gate(root, "008")
            got = capfd.readouterr()
            print("FREE gate", code, got.out, got.err)
        finally:
            factory._drop_ticket(where, token, fd)
    EOF
    cat > "$S/test_nograce.py" <<'EOF'
    import test_gate_queue as q
    import test_hand_gate as h
    from test_hand_gate import repo  # noqa: F401


    def test_gate_nograce(tmp_path, capsys, monkeypatch):
        real = monkeypatch.setattr
        monkeypatch.setattr = lambda o, n, v: real(o, n, 0.0 if n == "SLOT_GRACE" else v)
        q.test_the_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait(tmp_path, capsys, monkeypatch)


    def test_hand_nograce(repo, capsys, monkeypatch):
        real = monkeypatch.setattr
        monkeypatch.setattr = lambda o, n, v: real(o, n, 0.0 if n == "SLOT_GRACE" else v)
        h.test_the_hand_gates_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait(repo, capsys, monkeypatch)
    EOF
Exit: 0
Output:
    <tmp>/b317land

### Call 5

Command:
    S="${TMPDIR}b317land" && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider --rootdir "$S" -c pyproject.toml --confcutdir "$PWD" "$S/test_e2e.py"
Exit: 0
Output:
        "until": null
      },
      "parked": {
        "step": "gate",
        "round": 1,
        "resource": "memory",
        "holder": "other processes",
        "since": "2026-12-08T02:34:08Z",
        "retry": "2026-12-08T02:39:08Z",
        "deadline": "2026-12-08T03:34:08Z",
        "attempts": 1,
        "notes": []
      },
      "to": ".sdlc/work/008-reopen-drafts/runs/parked.md"
    }
     008-reopen-drafts: waiting for memory (the machine reports memory pressure)
    008-reopen-drafts: busy: memory held by other processes until unknown: parked until 2026-12-08T02:39:08Z, deadline 2026-12-08T03:34:08Z

    .
    1 passed in 66.87s (0:01:06)

### Call 6

Command:
    S="${TMPDIR}b317land" && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider --rootdir "$S" -c pyproject.toml --confcutdir "$PWD" --tb=line "$S/test_nograce.py"
Exit: 1
Output:
    E   assert (1, 0.3) == (1, 0.0)

          At index 1 diff: 0.3 != 0.0
          Use -v to get more diff
    ----------------------------- Captured stderr call -----------------------------
    008-reopen-drafts: waiting for a gate slot (2 of 2 in use)
    008-reopen-drafts: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    <path-to-clone>/.claude/worktrees/317-gate-queue-leftovers/tests/test_gate_queue.py:465: assert (1, 0.3) == (1, 0.0)
    E   assert (1, 0.4) == (1, 0.0)

          At index 1 diff: 0.4 != 0.0
          Use -v to get more diff
    ----------------------------- Captured stderr call -----------------------------
    008-reopen-drafts: waiting for a gate slot (2 of 2 in use), up to 1 minutes
    008-reopen-drafts: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    <path-to-clone>/.claude/worktrees/317-gate-queue-leftovers/tests/test_hand_gate.py:1264: assert (1, 0.4) == (1, 0.0)
    =========================== short test summary info ============================
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/b317land/test_nograce.py::test_gate_nograce
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/b317land/test_nograce.py::test_hand_nograce
    2 failed in 28.91s

### Call 7

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_gate_queue.py tests/test_hand_gate.py::test_the_hand_gates_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait tests/test_hand_gate.py::test_a_hand_gate_behind_the_head_waits_on_memory tests/test_hand_gate.py::test_the_hand_gate_takes_its_ticket_away_on_every_way_out tests/test_board.py::test_the_boards_release_lets_go_with_the_descriptor_still_open tests/test_board.py::test_reading_autopilot_creates_nothing_and_holds_nothing tests/test_windows.py::test_the_main_locks_unlock_lets_go_with_the_descriptor_still_open tests/test_factory_park.py::test_a_gate_waits_while_memory_is_short tests/test_factory_park.py::test_a_memory_wait_past_its_bound_parks_on_memory tests/test_factory_park.py::test_a_landing_gate_past_its_memory_wait_names_memory
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........................................                              [100%]
    43 passed in 36.91s

### Call 8

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/work/317-gate-queue-leftovers/runs/land-step.md
     M .sdlc/work/317-gate-queue-leftovers/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/317-gate-queue-leftovers/runs/land-times.jsonl

### Call 9

Command:
    S="${TMPDIR}b317land"; python3 - "$S/test_e2e.py" <<'EOF'
    import sys
    p = sys.argv[1]
    t = open(p).read()
    t = t.replace('print("HELD check", code, got.err)', 'seen = [f"HELD check {code} {got.err}"]')
    t = t.replace('print("FREE check", code, got.err)', 'seen.append(f"FREE check {code} {got.err}")')
    t = t.replace('print("FREE gate", code, got.out, got.err)', 'seen.append(f"FREE gate {code} {got.out} {got.err}")\n        with capfd.disabled():\n            print("\\n".join(seen))')
    open(p, "w").write(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    S="${TMPDIR}b317land" && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider --rootdir "$S" -c pyproject.toml --confcutdir "$PWD" "$S/test_e2e.py"
Exit: 0
Output:
        "until": null
      },
      "parked": {
        "step": "gate",
        "round": 1,
        "resource": "memory",
        "holder": "other processes",
        "since": "2026-12-08T02:36:31Z",
        "retry": "2026-12-08T02:41:31Z",
        "deadline": "2026-12-08T03:36:31Z",
        "attempts": 1,
        "notes": []
      },
      "to": ".sdlc/work/008-reopen-drafts/runs/parked.md"
    }
     008-reopen-drafts: waiting for memory (the machine reports memory pressure)
    008-reopen-drafts: busy: memory held by other processes until unknown: parked until 2026-12-08T02:41:31Z, deadline 2026-12-08T03:36:31Z

    .                                                                        [100%]
    1 passed in 6.73s

