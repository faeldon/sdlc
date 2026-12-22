"""Core's reading of a factory change left idle at a supervisor step (435 R9–R12): the owed record
and the busy locks, read through `run_records.py`'s copies; `stalled_of()`, the rule beside
`needs_of()`; the Stalled column `column()` gives, `status`'s section and `--json` field, and the
board's card. The factory's side is `tests/test_factory_sweep.py`.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

import pytest
from factory_helpers import NAME, _build_report, _change, _gate_config, _git, factory, sdlc
from test_factory_sweep import HOLD_LOCK, SCRIPTS, _age, _args, _folder

# Years back, so a rule that read the real clock would call every case stalled.
NOW = "2020-01-01T12:00:00Z"


def _stamp(minutes_ago: float, now: str = NOW) -> str:
    when = datetime.strptime(now, "%Y-%m-%dT%H:%M:%SZ") - timedelta(minutes=minutes_ago)
    return when.strftime("%Y-%m-%dT%H:%M:%SZ")


def _rec(**over) -> dict:
    """A reading `stalled_of()` calls stalled: a factory change at `build`, its gate owed to the
    supervisor half an hour ago, nothing running on it."""
    rec = {
        "id": "008", "stage": "build", "mode": "factory", "now": NOW, "live": False,
        "owed": {"next": "gate", "round": 1, "owed": "supervisor", "by": "agent build",
                 "at": _stamp(30)},
        "opened_by": None, "autopilot_held": False,
    }  # fmt: skip
    return rec | over


# ---------------------------------------------------------------- R9: `stalled_of()`


def test_stalled_of_names_the_step_and_its_command() -> None:
    assert sdlc.stalled_of(_rec()) == {
        "step": "gate", "round": 1, "since": _stamp(30), "by": "agent build",
        "command": "/sdlc-factory:build 008",
    }  # fmt: skip


@pytest.mark.parametrize("stage", ["plan", "design", "test", "shipped"])
def test_stalled_of_only_at_build(stage) -> None:
    assert sdlc.stalled_of(_rec(stage=stage)) is None


def test_stalled_of_only_a_factory_run() -> None:
    assert sdlc.stalled_of(_rec(mode="manual")) is None


def test_stalled_of_needs_an_owed_record_or_a_last_touch() -> None:
    assert sdlc.stalled_of(_rec(owed=None)) is None


@pytest.mark.parametrize("owed", ["person", "wait"])
def test_stalled_of_only_the_supervisors_step(owed) -> None:
    assert sdlc.stalled_of(_rec(owed=_rec()["owed"] | {"owed": owed})) is None


@pytest.mark.parametrize("live", [True, None])
def test_stalled_of_never_a_live_or_unknown_step(live) -> None:
    assert sdlc.stalled_of(_rec(live=live)) is None


def test_stalled_of_only_past_the_minutes() -> None:
    minutes = sdlc.run_records.STALL_MINUTES
    inside = _rec()["owed"] | {"at": _stamp(minutes)}
    assert sdlc.stalled_of(_rec(owed=inside)) is None
    past = _rec()["owed"] | {"at": _stamp(minutes + 1)}
    assert sdlc.stalled_of(_rec(owed=past))["step"] == "gate"
    assert sdlc.stalled_of(_rec(now=None)) is None


@pytest.mark.parametrize(
    "minutes,words",
    [(1, "1 minute"), (25, "25 minutes"), (59, "59 minutes"), (60, "1 hour"), (150, "2 hours"),
     (24 * 60 - 1, "23 hours"), (24 * 60, "1 day"), (3 * 24 * 60 + 600, "3 days")],
)  # fmt: skip
def test_idle_for_says_how_long_in_words(minutes, words) -> None:
    """501: how long a stall has sat, from its `since` to the reading's `now`, in minutes, hours
    past the hour and days past the day, singular at one; a stamp that won't read is unknown."""
    assert sdlc.idle_for(_stamp(minutes), NOW) == words
    assert sdlc.idle_for("garbled", NOW) == "an unknown time"
    assert sdlc.idle_for(_stamp(5), None) == "an unknown time"


# ---------------------------------------------------------------- R10: autopilot's own changes


def test_autopilot_changes_are_not_stalled_while_its_loop_runs(tmp_path) -> None:
    """435 R10: a change autopilot opened is its loop's while the loop's run lock is held; once
    it is free, it is stalled as any. The lock is tried read-only, never created."""
    assert sdlc.stalled_of(_rec(opened_by="autopilot", autopilot_held=True)) is None
    assert sdlc.stalled_of(_rec(opened_by="autopilot", autopilot_held=False)) is not None
    assert sdlc.stalled_of(_rec(autopilot_held=True)) is not None, "not autopilot's"
    root = _change(tmp_path)
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    lock = common / sdlc.run_records.AUTOPILOT_RUN_LOCK
    assert sdlc.autopilot_run_held(root) is False and not lock.exists()
    holder = _holding(lock)
    try:
        assert sdlc.autopilot_run_held(root) is True
    finally:
        holder.communicate("", timeout=30)
    assert sdlc.autopilot_run_held(root) is False


def _holding(lock: Path) -> subprocess.Popen:
    holder = subprocess.Popen(
        [sys.executable, "-c", HOLD_LOCK, str(SCRIPTS / "factory.py"), str(lock)],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, encoding="utf-8",
    )  # fmt: skip
    assert holder.stdout.readline().strip() == "held"
    return holder


# ---------------------------------------------------------------- R11: the column, status, board


def test_column_puts_a_stalled_change_in_stalled() -> None:
    entry = {"stage": "build", "mode": "factory", "problems": [], "needs": [], "stalled": {}}
    assert sdlc.column(entry | {"stalled": {"step": "gate"}}) == "stalled"
    assert sdlc.column(entry | {"stalled": None}) == "building"
    needs = entry | {"stalled": {"step": "gate"}, "needs": ["decide D1"]}
    assert sdlc.column(needs) == "needs-you", "Needs you first"
    problems = entry | {"stalled": {"step": "gate"}, "problems": ["x"]}
    assert sdlc.column(problems) == "needs-you"


def _stalled_repo(tmp_path: Path, capsys) -> Path:
    """Change 008 at `stage: build`, its builder done, the gate owed for half an hour."""
    root = _change(tmp_path, tier=1, stage="build")
    _gate_config(root, "true")
    _build_report(root, 1)
    factory.run_command(root, _args("agent", "008", "--task", "approve"))
    capsys.readouterr()
    _age(root, 30)
    return root


def test_status_prints_a_stalled_section(tmp_path, capsys) -> None:
    root = _stalled_repo(tmp_path, capsys)
    assert sdlc.cli_status(root, root, argparse.Namespace(all=False)) == 0
    out = capsys.readouterr().out
    section = out.split("■ Stalled: 1", 1)
    assert len(section) == 2, out
    body = section[1].split("\n■ ", 1)[0]
    # 501: how long it has sat, never a clock time.
    assert "reopen-drafts" in body and "stalled at gate for 30 minutes:" in body, body
    assert "UTC" not in body, body
    assert "/sdlc-factory:build 008" in body
    assert "■ Building: 0" in out


def test_status_json_has_stalled(tmp_path, capsys) -> None:
    root = _stalled_repo(tmp_path, capsys)
    assert sdlc.cli_status(root, root, argparse.Namespace(json=True, all=False)) == 0
    changes = json.loads(capsys.readouterr().out)["changes"]
    assert [c["change"] for c in changes] == [NAME]
    assert changes[0]["stalled"]["step"] == "gate", changes
    (_folder(root) / factory.run_records.OWED).unlink()
    assert sdlc.cli_status(root, root, argparse.Namespace(json=True, all=False)) == 0
    assert json.loads(capsys.readouterr().out)["changes"][0]["stalled"] is None


def test_board_state_carries_stalled(tmp_path, capsys) -> None:
    root = _stalled_repo(tmp_path, capsys)
    board = sdlc._load_board()
    card = {c["change"]: c for c in board.state(root)["changes"]}[NAME]
    assert card["stalled"]["step"] == "gate" and card["column"] == "stalled", card
    # 457 R2, R6, R8: the card says its stall in its one row, its command in the drawer.
    row = card["yours"]
    assert row["state"] == "stalled" and row["words"] == "Stalled at gate for 30 minutes", row
    assert row["command"] == card["stalled"]["command"], row
    page = (Path(sdlc.__file__).parent / "board.html").read_text(encoding="utf-8")
    assert '{ key: "stalled", label: "Stalled"' in page
    assert "actionRow(c)" in page and ".yours.stalled {" in page


def test_status_json_and_the_board_read_mode_as_status_does(tmp_path, capsys) -> None:
    """443: `status`, `status --json` and the board take a change's `mode` from one helper,
    `run_mode()`, so the three agree on whether it is stalled: a run's folder is a factory run's,
    and with it gone the change is one built by hand, stalled nowhere."""
    root = _stalled_repo(tmp_path, capsys)
    folder = _folder(root)
    assert sdlc.run_mode(folder) == "factory"

    def readings() -> tuple[bool, bool, bool]:
        sdlc.cli_status(root, root, argparse.Namespace(all=False))
        text = "■ Stalled: 1" in capsys.readouterr().out
        sdlc.cli_status(root, root, argparse.Namespace(json=True, all=False))
        json_stalled = json.loads(capsys.readouterr().out)["changes"][0]["stalled"] is not None
        card = {c["change"]: c for c in sdlc._load_board().state(root)["changes"]}[NAME]
        return text, json_stalled, card["stalled"] is not None

    assert readings() == (True, True, True)
    shutil.rmtree(folder / "runs")
    assert sdlc.run_mode(folder) == "manual"
    assert readings() == (False, False, False)
    copies = [
        path.name
        for path in (Path(sdlc.__file__), Path(sdlc.__file__).parent / "board.py")
        for _ in range(path.read_text(encoding="utf-8").count('"factory" if (folder / "runs")'))
    ]
    assert copies == ["sdlc.py"], "the rule is `run_mode()`'s alone"


# ---------------------------------------------------------------- R12: read-only and cheap


def _tree(*dirs: Path) -> dict[str, tuple[bytes, int]]:
    found = {}
    for top in dirs:
        for where, _, names in os.walk(top):
            for name in names:
                path = Path(where, name)
                found[str(path)] = (path.read_bytes(), path.stat().st_mtime_ns)
    return found


def test_status_reading_writes_nothing(tmp_path, capsys) -> None:
    """435 R12: `status --json` with a held busy lock and a stale owed record writes, creates and
    removes nothing, and finds the change live, never stalled."""
    root = _stalled_repo(tmp_path, capsys)
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    holder = _holding(common / factory.run_records.BUSY_NAME.format(NAME, "held"))
    try:
        _git(root, "status", "--porcelain")
        before = _tree(root, common)
        assert sdlc.cli_status(root, root, argparse.Namespace(json=True, all=False)) == 0
        assert json.loads(capsys.readouterr().out)["changes"][0]["stalled"] is None
        assert _tree(root, common) == before
    finally:
        holder.communicate("", timeout=30)
    assert sdlc.busy_held(root, NAME) is False
    assert sdlc.busy_held(tmp_path / "nowhere", NAME) is None


# ---------------------------------------------------------------- 524: a run with no owed record


def _bare(**over) -> dict:
    """A reading with no owed record that `stalled_of()` calls stalled: a factory change at
    `build`, touched half an hour ago, nothing running on it, no stop or park recorded."""
    rec = _rec(owed=None, touched_ago=30 * 60, last_step=None, halted=False)
    return rec | over


def test_stalled_of_reads_a_run_with_no_owed_record() -> None:
    """524 R3: the last step recorded, else `build`, since the time it was last touched."""
    assert sdlc.stalled_of(_bare()) == {
        "step": "build", "round": None, "since": _stamp(30), "by": None,
        "command": "/sdlc-factory:build 008",
    }  # fmt: skip
    found = sdlc.stalled_of(_bare(last_step={"step": "review", "round": 2}))
    assert (found["step"], found["round"]) == ("review", 2)


@pytest.mark.parametrize(
    "why, over",
    [
        ("inside the minutes", {"touched_ago": sdlc.run_records.STALL_MINUTES * 60}),
        ("its lock held", {"live": True}),
        ("liveness unknown", {"live": None}),
        ("the last touch unknown", {"touched_ago": None}),
        ("a stop or a park recorded", {"halted": True}),
        ("autopilot's, its loop running", {"opened_by": "autopilot", "autopilot_held": True}),
        ("past build", {"stage": "test"}),
        ("built by hand", {"mode": "manual"}),
        ("no clock", {"now": None}),
    ],
)
def test_stalled_of_leaves_a_run_with_no_owed_record(why, over) -> None:
    """524 R3: what is never called stalled with no owed record; past the minutes, the first is."""
    assert sdlc.stalled_of(_bare(**over)) is None, why
    assert sdlc.stalled_of(_bare(touched_ago=sdlc.run_records.STALL_MINUTES * 60 + 1)) is not None


def _killed_repo(tmp_path: Path, minutes: float = 30) -> Path:
    """Change 008 at `stage: build`, its run killed before its first owed record: `runs/` holds the
    step it was at, and nothing in its folder was touched for `minutes`."""
    root = _change(tmp_path, tier=1, stage="build")
    _gate_config(root, "true")
    runs = _folder(root) / "runs"
    runs.mkdir(exist_ok=True)
    (runs / "step.md").write_text("STEP: gate\nROUND: 1\n", encoding="utf-8")
    _touched(root, minutes)
    return root


def _touched(root: Path, minutes: float) -> None:
    at = datetime.now().timestamp() - minutes * 60
    for path in _folder(root).rglob("*"):
        os.utime(path, (at, at))


def _readings(root: Path, capsys) -> tuple[dict | None, str, dict]:
    """The change's `stalled` in `--json`, `status`'s text, and its card."""
    capsys.readouterr()
    assert sdlc.cli_status(root, root, argparse.Namespace(json=True, all=False)) == 0
    stalled = json.loads(capsys.readouterr().out)["changes"][0]["stalled"]
    assert sdlc.cli_status(root, root, argparse.Namespace(all=False)) == 0
    text = capsys.readouterr().out
    card = {c["change"]: c for c in sdlc._load_board().state(root)["changes"]}[NAME]
    return stalled, text, card


def test_a_run_killed_before_its_first_record_is_stalled_everywhere(tmp_path, capsys) -> None:
    """524 R3, R4: `status`, `--json` and the board all call it stalled, at the step recorded,
    with the command that takes it, and the card's words name the step."""
    stalled, text, card = _readings(_killed_repo(tmp_path), capsys)
    body = text.split("■ Stalled: 1", 1)[1].split("\n■ ", 1)[0]
    assert "stalled at gate for 30 minutes: /sdlc-factory:build 008" in body, text
    assert "■ Building: 0" in text
    assert stalled is not None, "`--json` disagrees with the text"
    assert (stalled["step"], stalled["round"]) == ("gate", 1), stalled
    assert card["column"] == "stalled" and card["stalled"]["step"] == "gate", card["stalled"]
    assert card["yours"]["words"] == "Stalled at gate for 30 minutes", card["yours"]


@pytest.mark.parametrize("why", ["touched just now", "a lock held", "a stop", "a park"])
def test_a_run_with_no_record_that_moves_is_stalled_nowhere(tmp_path, capsys, why) -> None:
    """524 R3, R4: touched inside the minutes, a step running on it, or a stop or park recorded:
    none of the three readings calls it stalled."""
    root = _killed_repo(tmp_path)
    runs, holder = _folder(root) / "runs", None
    if why == "a stop":
        (runs / "stopped.md").write_text("STOPPED: rerun\nNEXT: rerun it\n", encoding="utf-8")
    if why == "a park":
        (runs / "parked.md").write_text("PARKED: gate\n", encoding="utf-8")
    _touched(root, 1 if why == "touched just now" else 30)
    if why == "a lock held":
        common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        holder = _holding(common / factory.run_records.BUSY_NAME.format(NAME, "held"))
    try:
        stalled, text, card = _readings(root, capsys)
    finally:
        if holder:
            holder.communicate("", timeout=30)
    assert stalled is None and card["stalled"] is None and "■ Stalled" not in text, (why, stalled)


def test_reading_a_run_with_no_record_writes_nothing(tmp_path, capsys, monkeypatch) -> None:
    """524 R8: the reading creates, changes and removes no file in the checkout or the git common
    dir, and starts no `factory.py`."""
    root = _killed_repo(tmp_path)
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    started, real = [], subprocess.Popen.__init__

    def noting(self, args, *rest, **kwargs):
        started.append(args if isinstance(args, str) else " ".join(map(str, args)))
        real(self, args, *rest, **kwargs)

    _git(root, "status", "--porcelain")
    before = _tree(root, common)
    monkeypatch.setattr(subprocess.Popen, "__init__", noting)
    stalled, _, card = _readings(root, capsys)
    assert stalled and card["stalled"], "the reading under test ran"
    assert _tree(root, common) == before
    assert started and not [c for c in started if "factory.py" in c], started
