# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 60bac4fe-acdf-4d06-a0ce-4314e911ea78
Task: build

### Call 1

Command:
    ls .sdlc/work/654-session-starts-written-whole && cat .sdlc/work/654-session-starts-written-whole/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      decided: re-check; one read, and it closes the gap between the caller's check and the write.
    - Fix `cmd_open_seed`'s vouch-after-move order (factory.py:15022-15031) too? Recommended, not
      decided: no; it isn't this race, and it is left as a later nit.

    ## Approach

    Test first. Split the lock out of `_append_ledger()` into a context manager, `_records_locked(root)`
    (same lock file, wait and error); `_append_ledger()` becomes the lock plus the append. In
    `record_session_start()`, under `_records_locked(root)`: read the file; if it exists and isn't
    `vouched()`, raise OSError and write nothing; append the ledger line for the new text **without
    taking the lock again** (calling `_vouch()` there would block on its own lock for
    `RECORDS_LOCK_WAIT`, then raise, and the caller's `suppress(OSError)` would hide it, so a test
    pins that the row is written); then `_write_atomic(path, text)` in place of `write_text`. The lock
    serialises writers, so no row is lost; the atomic replace means a reader without the lock only
    ever sees a whole version whose ledger line came first. Update the docstring to say appends are
    serialised.
    ?? .sdlc/work/654-session-starts-written-whole/
    7b833422 File 2026-12-28-20
    c4b5465d File 2026-12-28-15, 2026-12-28-16, 2026-12-28-17, 2026-12-28-18
    417eb328 Close 646-check-runs-static-tests-first

### Call 2

Command:
    F=plugins/factory/scripts/factory.py; grep -n "def _append_ledger\|def _vouch\b\|def _vouch(\|def record_session_start\|def _unvouched_refusal\|def _write_atomic\|RECORDS_LOCK\b\|RECORDS_LOCK_WAIT\|def vouched" $F | head -30
Exit: 0
Stages: 0 0
Output:
    5688:RECORDS_LOCK_WAIT = 30.0
    5721:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    5727:def _append_ledger(root: Path, line: str) -> None:
    5728:    """Append `line` to the records ledger under an exclusive lock on `RECORDS_LOCK`, waited for
    5729:    up to `RECORDS_LOCK_WAIT` seconds. Raises OSError when it can't."""
    5733:    fd = os.open(where / run_records.RECORDS_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    5737:            if time.monotonic() - start >= RECORDS_LOCK_WAIT:
    5739:                    f"{run_records.RECORDS_LOCK} stayed locked for {RECORDS_LOCK_WAIT:g}s"
    5786:def vouched(root: Path, folder: Path, path: Path) -> bool:
    5797:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    6351:def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
    6367:def record_session_start(root: Path, folder: Path, row: dict) -> None:
    6922:def _write_atomic(path: Path, text: str) -> None:

### Call 3

Command:
    grep -n "session-start\|record_session_start\|_unvouched_refusal" tests/test_factory_agent.py | head -30; grep -n "def test_autopilot_run_lands_a_seed_through_real_subprocesses" -A80 tests/test_autopilot.py | head -120
Exit: 0
Stages: 0 0
Output:
    3129-# ---------------------------------------------------------------- 231: a run toward a goal
    3130-
    3131-DIRECTION = """# Direction
    3132-
    3133-> The doc.
    3134-
    3135-## Goals
    3136-
    3137-- G1. No one loses a draft (O1)
    3138-- ~~G2. Drafts shared between accounts~~ Dropped: nobody asked
    3139-- G3. Logs stay small
    3140-
    3141-## Milestones
    3142-
    3143-### M1. Drafts reopen where they were left
    3144-
    3145-Groups: "Keep drafts", 2026-11-21-2, 2026-01-01-9, 006
    3146-
    3147-Serves: G1, O1
    3148-

### Call 4

Command:
    F=plugins/factory/scripts/factory.py; sed -n 5680,5800p $F; echo ----; sed -n 6340,6385p $F; echo ----; sed -n 6918,6945p $F; echo ---; sed -n 310,345p tests/test_factory_agent.py
Exit: 0
Output:
        path.write_text(path.read_text(encoding="utf-8").replace('"opus"', '"fable"'))
        _fixed(root)
        assert _gate(root, capsys)[0] == 1 and _verdicts(root, capsys)["next"] == "fix"
        code, out = _run(capsys, factory.cmd_agent, root, "008", "fix", None, None)
        assert code == 0, out
        argv = claude()[-1]["argv"]
        assert _flag(argv, "--model") == "haiku" and "--effort" not in argv, "an edited row is none"

        # Nor does a new session add to a record the script didn't write.
        _gate_config(root, "true")
        _fixed(root)
        assert _gate(root, capsys)[0] == 0 and _verdicts(root, capsys)["next"] == "review"
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
        assert code == 1 and "session-start.jsonl isn't a record the script wrote" in out["refusals"][0]


    def test_each_cost_row_names_its_effort_and_whose_model(
        tmp_path, capsys, claude, monkeypatch
    ) -> None:
        """454 R6: every `costs.jsonl` row names the effort passed (null with no flag) and whose

### Call 5

Command:
    grep -rn "_append_ledger\|record_session_start\|RECORDS_LOCK_WAIT" tests/ | head; grep -n "^def _start_rows\|^def _change\b\|^def _repo\|^def _host\|^import\|^from\|^factory = " tests/test_factory_agent.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_factory_spike.py:321:    monkeypatch.setattr(factory, "_append_ledger", lambda *a: ledger.append(a))
    tests/test_records_ledger.py:244:    assert sdlc.LEDGER_LOCK_WAIT == factory.RECORDS_LOCK_WAIT
    tests/test_land.py:6279:    monkeypatch.setattr(factory, "_append_ledger", refuse)
    8:from __future__ import annotations
    10:import json
    11:import os
    12:import re
    13:import subprocess
    14:import sys
    15:from datetime import datetime
    16:from pathlib import Path
    18:import pytest
    19:from factory_helpers import (
    296:def _start_rows(folder: Path) -> list[dict]:

### Call 6

Command:
    sed -n 1,80p tests/test_records_ledger.py; grep -n "^def \|lock" tests/test_records_ledger.py | head -60
Exit: 0
Stages: 0 0
Output:
        record = folder / "build" / "round-1.gate.md"
        assert _gate(root, capsys)[0] == 0
        first = _digest(record)
        assert _gate(root, capsys)[0] == 0
        rows = _rows(root)
        assert rows == [
            {"change": NAME, "record": "build/round-1.gate.md", "sha256": first},
            {"change": NAME, "record": "build/round-1.gate.md", "sha256": _digest(record)},
    32:def _ledger(root: Path) -> Path:
    38:def _rows(root: Path) -> list[dict]:
    48:def test_rows_keeps_a_closes_row(tmp_path) -> None:
    60:def _digest(path: Path) -> str:
    67:def test_gate_vouches_for_its_record(tmp_path, capsys) -> None:
    89:def test_vouched_reads_the_ledger_alone(tmp_path, capsys) -> None:
    131:def test_a_crlf_record_stays_vouched(tmp_path, capsys) -> None:
    151:def test_no_writer_appends_to_an_unvouched_record(tmp_path, capsys) -> None:
    177:def test_a_record_forged_while_the_gate_ran_is_never_appended_to(tmp_path, capsys) -> None:
    214:def test_two_writers_at_once_leave_whole_lines(tmp_path) -> None:
    216:    R11: one is `factory.py`'s writer and the other `sdlc.py`'s `_vouch()`, under the same lock."""
    236:def test_the_ledger_writer_is_pinned_to_core(tmp_path) -> None:

### Call 7

Command:
    sed -n 205,260p tests/test_records_ledger.py; grep -n "_vouch\|_append_ledger\|LEDGER_LOCK" scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
            NAME, "build/gate.md", text
        )
        sdlc._vouch(root, folder, record, text)
        factory._vouch(root, folder, record, text)
        lines = _ledger(root).read_text(encoding="utf-8").splitlines()
        assert len(lines) == 2 and lines[0] == lines[1], lines
        record.write_text(text, encoding="utf-8", newline="\n")
        assert factory.vouched(root, folder, record)
        assert sdlc._hand_vouched(root, folder, record)
        record.write_text(text + "x", encoding="utf-8", newline="\n")
        assert not sdlc._hand_vouched(root, folder, record)
    4722:LEDGER_LOCK_WAIT = 30.0
    6141:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    6143:    gate's `path` in change `folder`, under the ledger's lock, as `factory.py`'s `_vouch()` does
    6157:            if time.monotonic() - start >= LEDGER_LOCK_WAIT:
    6158:                raise OSError(f"the records ledger stayed locked for {LEDGER_LOCK_WAIT:g}s")
    6170:def _hand_vouched(root: Path, folder: Path, path: Path) -> bool:
    6218:    if path.is_file() and not _hand_vouched(checkout, folder, path):
    6273:    if path.is_file() and not _hand_vouched(checkout, folder, path):
    6299:        _vouch(checkout, folder, path, text)

### Call 8

Command:
    sed -n 17,45p tests/test_factory_agent.py; sed -n 290,300p tests/test_factory_agent.py; grep -n "^def _change" -A12 tests/factory_helpers.py
Exit: 0
Output:
    def _start_rows(folder: Path) -> list[dict]:
        path = folder / factory.run_records.SESSION_STARTS
        return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines()]


    123:def _change(
    124-    tmp_path: Path,
    125-    tier: int = 2,
    126-    stage: str = "design",
    127-    branch: str = NAME,
    128-    config: str | None = None,
    129-) -> Path:
    130-    root = tmp_path / "repo"
    131-    root.mkdir(parents=True)
    132-    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    133-    if config is not None:
    134-        (root / ".sdlc").mkdir()
    135-        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")

### Call 9

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "session_starts_recorded_at_once or reader_never_refuses or never_added_to_an_edited" -p no:randomly 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
        def test_a_session_start_is_never_added_to_an_edited_file(tmp_path) -> None:
            """654: under the lock the writer checks the file again, so a row edited between the caller's
            check and the write is never vouched by the next, and nothing is written."""
            root = _change(tmp_path)
            folder = root / ".sdlc" / "work" / NAME
            path = folder / factory.run_records.SESSION_STARTS
            factory.record_session_start(root, folder, {"session": "a", "role": "test"})
            forged = path.read_text(encoding="utf-8").replace('"a"', '"z"')
            path.write_text(forged, encoding="utf-8", newline="\n")
    >       with pytest.raises(OSError):
                 ^^^^^^^^^^^^^^^^^^^^^^
    E       Failed: DID NOT RAISE OSError

    tests/test_factory_agent.py:395: Failed
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_session_starts_recorded_at_once_lose_no_row
    FAILED tests/test_factory_agent.py::test_a_reader_never_refuses_session_starts_being_written
    FAILED tests/test_factory_agent.py::test_a_session_start_is_never_added_to_an_edited_file
    3 failed, 171 deselected in 1.46s

### Call 10

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "session_starts_recorded_at_once or reader_never_refuses" -p no:randomly 2>&1 | grep -E "^E " | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert (20 == 160)
    E        +  where 20 = len([{'session': 's0-0', 'role': 'test'}, {'session': 's0-1', 'role': 'test'}, {'session': 's0-2', 'role': 'test'}, {'session': 's0-3', 'role': 'test'}, {'session': 's0-4', 'role': 'test'}, {'session': 's0-5', 'role':
    E       assert ['runs/sessio...was run', ...] == []
    E
    E         Left contains 23 more items, first extra item: "runs/session-start.jsonl isn't a record the script wrote: remove it, then run this again; nothing was run"
    E         Use -v to get more diff

### Call 11

Command:
    grep -n "^import\|^from contextlib\|contextmanager\|^from typing\|Iterator" plugins/factory/scripts/factory.py | head -30
Exit: 0
Stages: 0 0
Output:
    131:import shlex
    132:import shutil
    133:import socket
    134:import stat
    135:import subprocess
    136:import sys
    137:import tempfile
    138:import threading
    139:import time
    140:import tomllib
    141:import uuid
    142:from collections.abc import Iterator
    143:from contextlib import ExitStack, contextmanager, nullcontext, redirect_stderr, suppress
    147:from typing import BinaryIO
    659:@contextmanager
    709:@contextmanager
    7002:@contextmanager
    7003:def _busy(root: Path, ident: str) -> Iterator[None]:
    10309:def _settings_files(root: Path) -> Iterator[tuple[Path, dict | None]]:
    10589:@contextmanager

### Call 12

Command:
    sed -n 5811,5835p plugins/factory/scripts/factory.py
Exit: 0
Output:
            return False
        try:
            want = json.loads(_ledger_line(folder.name, record, text))
            lines = (where / run_records.RECORDS_LEDGER).read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError, ValueError):
            return False
        for line in lines:
            try:
                if json.loads(line) == want:
                    return True
            except ValueError:
                continue
        return False


    def ever_vouched(root: Path, folder: Path, record: str) -> bool:
        """Whether the records ledger ever vouched for a version of `record` (its POSIX path from
        change `folder`): a script's line naming both, never a person's-write row (`from`), so a
        record the script never removes that is now gone was removed by someone else (421). False
        without a ledger; a line that won't parse is skipped."""

### Call 13

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "session_starts_recorded_at_once or reader_never_refuses or never_added_to_an_edited or session_start or resume" -p no:randomly 2>&1 | tail -3; uv run --group dev pytest -q tests/test_records_ledger.py tests/test_factory_spike.py -n 4 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .........                                                                [100%]
    9 passed, 165 deselected in 3.91s
    .....................................................                    [100%]
    53 passed in 8.48s

### Call 14

Command:
    grep -n "def fake_claude" -A60 tests/*.py | grep -n "session\|resume\|calls\|json.dump" | head -20
Exit: 0
Stages: 0 0 0
Output:
    9:tests/train_driver.py-413-    replying nothing (596 R12). Returns a reader of the calls it finished,
    16:tests/train_driver.py-420-    (tmp_path / "agents.json").write_text(json.dumps(plan or {}), encoding="utf-8")
    22:tests/train_driver.py-426-    def calls() -> list[dict]:
    27:tests/train_driver.py-431-    return calls

### Call 15

Command:
    sed -n 300,435p tests/train_driver.py
Exit: 0
Output:
        passing one when unset) and doing nothing else; `exit`, a code it exits with, once logged,
        replying nothing (596 R12). Returns a reader of the calls it finished,
        each with `agent`, `change`, `start`, `end`, `prompt` and `markers`, the loops' markers
        (`AUTOPILOT_RUN_ENV`, `TRAIN_RUN_ENV`) its env held, by name (228 R2)."""
        bin_dir = tmp_path / "claude-bin"
        bin_dir.mkdir(exist_ok=True)
        (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
        (bin_dir / "claude").chmod(0o755)
        (tmp_path / "agents.json").write_text(json.dumps(plan or {}), encoding="utf-8")
        log = tmp_path / "agents.jsonl"
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("TRAIN_AGENTS", str(tmp_path / "agents.json"))
        monkeypatch.setenv("TRAIN_AGENTS_LOG", str(log))

        def calls() -> list[dict]:
            if not log.exists():
                return []
            return [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]

        return calls

### Call 16

Command:
    grep -n "record_session_start" -B12 -A3 plugins/factory/scripts/factory.py | sed -n 1,60p
Exit: 0
Stages: 0 0
Output:
    12218-        if not resumed:
    12219-            row = {"session": session, "role": role, "model": model, "effort": effort,
    12220-                   "model_from": model_from}  # fmt: skip
    12221-            # A row the ledger can't take is left out: its resume then runs as one with no
    12222-            # row, on `model_for()`'s model and no effort (R5), never a stop.
    12223-            with suppress(OSError):
    12224:                record_session_start(root, folder, row)
    12225-        # A reask's session is never the role's to resume (264 R5): its next step resumes the one
    12226-        # that did the work.
    12227-        if not resumed and task not in (REASK, "land-reask"):
    --
    12493-    if why := _unvouched_refusal(main, run, run / run_records.SESSION_STARTS):
    12494-        return emit({"refusals": [why]}, 1)
    12495-    # Its weight in the machine's pool (355 R4), before anything is written; past the wait, a
    12496-    # problem with nothing recorded (R8).
    12497-    try:
    12498-        with agent_hold(main, cfg["machine"], f"autopilot-{task}"):
    12499-            session = str(uuid.uuid4())
    12500-            row = {"session": session, "role": role, "model": AUTOPILOT_MODEL, "effort": effort,
    12501-                   "model_from": "config"}  # fmt: skip

### Call 17

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses 2>&1 | grep -A3 PROBE | head -20
Exit: 0
Stages: 1 0 0
Output:
            print("PROBE", starts, [(c["agent"], c["change"]) for c in calls()])
    >       assert 0
    E       assert 0

    --
    PROBE {"session": "02fbaeeb-fb28-4281-af55-acfe68094904", "role": "builder", "model": "opus", "effort": "medium", "model_from": "config"}
    {"session": "a44173ad-8a7c-4a5e-be29-e7baa1a4870d", "role": "behaviour", "model": "sonnet", "effort": "medium", "model_from": "config"}
    {"session": "43a23826-189e-4933-bbca-f13bc8462a07", "role": "test", "model": "sonnet", "effort": "medium", "model_from": "config"}
    {"session": "ccdafd0f-f2b5-4349-8b49-47e771fb1422", "role": "security", "model": "opus", "effort": "high", "model_from": "config"}

### Call 18

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses 2>&1 | grep -A12 "^PROBE" | head -20
Exit: 0
Stages: 1 0 0
Output:
    PROBE {"session": "8b9a625b-77dc-4f47-ad6b-b119f4bd2086", "role": "builder", "model": "opus", "effort": "medium", "model_from": "config"}
    {"session": "b4926bf8-dd6c-435a-a0ad-0371fd1e787f", "role": "code", "model": "sonnet", "effort": "medium", "model_from": "config"}
    {"session": "55c4fad4-2295-49b0-80f8-5e0f74fe2878", "role": "behaviour", "model": "sonnet", "effort": "medium", "model_from": "config"}
    {"session": "bbd56b20-ca2a-44bd-87b6-3b38e710b5f5", "role": "security", "model": "opus", "effort": "high", "model_from": "config"}
    {"session": "24529ed2-1347-42e5-9d4b-5b88474f4025", "role": "docs", "model": "sonnet", "effort": "medium", "model_from": "config"}
    {"session": "6df6cb37-8877-49dd-b5e7-c2bb5dc22125", "role": "test", "model": "sonnet", "effort": "medium", "model_from": "config"}
    {"session": "1184cb57-a80b-44d4-bd75-911ed0af1acc", "role": "approver", "model": "opus", "effort": "medium", "model_from": "config"} [('autopilot-planner', 'host'), ('intent-writer', 'host'), ('builder', '001-drafts-crash'), ('builder', '00
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses
    1 failed in 15.62s

### Call 19

Command:
    grep -n "^import json" tests/test_autopilot.py; for i in 1 2 3; do uv run --group dev pytest -q tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses 2>&1 | tail -1; done
Exit: 0
Output:
    13:import json
    1 passed in 13.72s
    1 passed in 13.66s
    1 passed in 13.65s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py::test_session_starts_recorded_at_once_lose_no_row 2>&1 | grep -E "^E |passed|failed" | head -3; for i in 1 2 3; do uv run --group dev pytest -q tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses 2>&1 | grep -E "^E  .*assert|passed|failed" | head -2; done
Exit: 0
Output:
    E       AssertionError: assert (22 == 160)
    E        +  where 22 = len([{'session': 's0-0', 'role': 'test'}, {'session': 's0-1', 'role': 'test'}, {'session': 's0-2', 'role': 'test'}, {'session': 's0-3', 'role': 'test'}, {'session': 's1-2', 'role': 'test'}, {'session': 's1-3', 'role':
    1 failed in 0.33s
    E       assert ['approver', ...docs', 'test'] == ['approver', ...ecurity', ...]
    1 failed in 13.60s
    E       assert ['approver', ...rity', 'test'] == ['approver', ...ecurity', ...]
    1 failed in 15.53s
    1 passed in 14.70s

### Call 21

Command:
    for i in 1 2; do uv run --group dev pytest -q tests/test_factory_agent.py::test_a_reader_never_refuses_session_starts_being_written 2>&1 | grep -E "^E |passed|failed" | head -2; done
Exit: 0
Output:
    E       assert ['runs/sessio...was run', ...] == []
    E
    E       assert ['runs/sessio...was run', ...] == []
    E

### Call 22

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py::test_a_session_start_is_never_added_to_an_edited_file 2>&1 | grep -E "^E |passed|failed" | head -2
Exit: 0
Stages: 1 0 0
Output:
    E       Failed: DID NOT RAISE OSError
    1 failed in 0.31s

### Call 23

Command:
    git diff --stat && git diff plugins/factory/scripts/factory.py | grep -c "False and\|nullcontext(_slot\|path.write_text(text" ; uv run --group dev pytest -q -n 4 tests/test_factory_agent.py tests/test_records_ledger.py tests/test_factory_spike.py tests/test_windows.py 2>&1 | tail -2; uv run --group dev pytest -q tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses 2>&1 | tail -1; uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_agent.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_agent.py tests/test_autopilot.py
Exit: 0
Output:
     plugins/factory/scripts/factory.py | 48 ++++++++++++++++++++++---------
     tests/test_autopilot.py            |  6 ++++
     tests/test_factory_agent.py        | 58 ++++++++++++++++++++++++++++++++++++++
     3 files changed, 99 insertions(+), 13 deletions(-)
    1
    .......................................                                  [100%]
    615 passed in 26.17s
    1 passed in 20.98s
    All checks passed!
    3 files already formatted

### Call 24

Command:
    git diff plugins/factory/scripts/factory.py | grep -n "False and\|nullcontext(_slot\|path.write_text(text"; git grep -n "_append_ledger\|record_session_start" -- docs README.md plugins/factory/README.md | head
Exit: 0
Stages: 1 0
Output:
    67:-    path.write_text(text, encoding="utf-8", newline="\n")

