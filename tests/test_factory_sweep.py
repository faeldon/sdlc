"""A factory change left idle at a step only its supervisor takes (435): the busy lock each
`agent`, `gate`, `check` and `precheck` holds for its life, the owed record each factory command
leaves as it ends on a change at `stage: build` (`runs/owed.md`), whose step that is
(`owed_by()`), and `factory.py sweep`, the read-only reading of both. Core's side of the reading
is `tests/test_stalled.py`.
"""

from __future__ import annotations

import argparse
import ast
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest
from conftest import FAKE_CLAUDE
from factory_helpers import (
    FACTORY_PY,
    NAME,
    _build_report,
    _change,
    _gate_config,
    _git,
    _round,
    _run,
    factory,
    sdlc,
)

SCRIPTS = Path(FACTORY_PY).parent


def _folder(root: Path) -> Path:
    return root / ".sdlc" / "work" / NAME


def _common(root: Path) -> Path:
    return Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))


def _busy_files(root: Path) -> list[Path]:
    return sorted(_common(root).glob(factory.run_records.BUSY_GLOB.format(NAME)))


def _held(root: Path) -> bool:
    return any(factory._ticket_alive(p) for p in _busy_files(root))


def _wait_for(cond, seconds: float = 30.0) -> bool:
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if cond():
            return True
        time.sleep(0.05)
    return cond()


# ---------------------------------------------------------------- R1, R15: the busy lock

# A stand-in `claude` that says it started, then blocks until the test lets it go, then answers
# as the shared fake does.
BLOCKING = """\
#!/usr/bin/env python3
import os, time
open(os.environ["BLOCK_STARTED"], "w").close()
for _ in range(600):
    if os.path.exists(os.environ["BLOCK_RELEASE"]):
        break
    time.sleep(0.05)
"""


def test_a_running_step_holds_its_busy_lock(tmp_path, claude, monkeypatch) -> None:
    """435 R1: a real `factory.py agent` process holds a busy lock for the change while its
    `claude` runs, and neither the lock nor its file outlives the process."""
    root = _change(tmp_path, tier=1, stage="build")
    stand_in = tmp_path / "claude-bin" / "claude"
    stand_in.write_text(BLOCKING + FAKE_CLAUDE.split("\n", 1)[1], encoding="utf-8")
    started, release = tmp_path / "started", tmp_path / "release"
    monkeypatch.setenv("BLOCK_STARTED", str(started))
    monkeypatch.setenv("BLOCK_RELEASE", str(release))
    proc = subprocess.Popen(
        [sys.executable, str(FACTORY_PY), "agent", "008", "--task", "build"],
        cwd=root, stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8",
    )  # fmt: skip
    try:
        assert _wait_for(started.exists), "the stand-in never started"
        assert _held(root), "no busy lock held for the change while its agent runs"
    finally:
        release.touch()
        out, err = proc.communicate(timeout=60)
    assert proc.returncode == 0, out + err
    assert not _held(root), "a busy lock outlived its process"
    assert _busy_files(root) == [], "the busy lock's file outlived its process"


@pytest.mark.portable
def test_busy_lock_roundtrip(tmp_path) -> None:
    """435 R15: `_busy()` holds a lock the read-only probe sees, and removes its file on the way
    out; outside git it holds none and still runs its block."""
    root = _change(tmp_path)
    with factory._busy(root, "008"):
        files = _busy_files(root)
        assert len(files) == 1 and files[0].name.startswith(f"sdlc-factory-busy-{NAME}.")
        assert _held(root)
    assert _busy_files(root) == [] and not _held(root)
    bare = tmp_path / "bare"
    bare.mkdir()
    with factory._busy(bare, "008"):
        pass


def test_a_dead_busy_file_is_cleared_by_the_next_holder_alone(tmp_path) -> None:
    """435 R1: a file a killed process left reads as not live, and only the next `_busy()` of
    the same change removes it, once it is old enough that no holder can be taking it now."""
    root = _change(tmp_path)
    dead = _common(root) / factory.run_records.BUSY_NAME.format(NAME, "dead")
    other = _common(root) / factory.run_records.BUSY_NAME.format("009-other", "dead")
    for path in (dead, other):
        path.write_text("", encoding="utf-8")
        old = time.time() - 3600
        os.utime(path, (old, old))
    assert not _held(root)
    with factory._busy(root, "008"):
        assert not dead.exists()
    assert other.exists(), "another change's file is never this one's to remove"


# ---------------------------------------------------------------- R2, R3, R4: the owed record


def _args(*argv: str):
    return factory._parser("test", True).parse_args(list(argv))


def _owed(root: Path) -> dict | None:
    path = _folder(root) / factory.run_records.OWED
    return (
        factory.run_records.read_owed(path.read_text(encoding="utf-8")) if path.is_file() else None
    )


def _at_gate(tmp_path: Path) -> Path:
    """A Tier 1 change at `stage: build` whose builder has reported: `verdicts` names `gate`."""
    root = _change(tmp_path, tier=1, stage="build")
    _build_report(root, 1)
    return root


WRITERS = {
    "agent": ["agent", "008", "--task", "approve"],
    "gate": ["gate", "008"],
    "check": ["check", "008"],
    "precheck": ["precheck", "008"],
    "tell": ["tell", "008", "--to", "direction"],
    "move": ["move", "008"],
    "amend": ["amend", "008"],
    "rewrite": ["rewrite", "008"],
    "upgrade": ["upgrade", "008"],
    "restart": ["restart", "008"],
    "park": ["park", "008", "--clear"],
    "verdicts": ["verdicts", "008", "--head", "{head}", "--record"],
}


@pytest.mark.parametrize("name", list(WRITERS))
def test_each_writer_leaves_the_owed_record(tmp_path, capsys, name) -> None:
    """435 R2: each writer, ending on a change at `stage: build` (here refused, a problem, for
    all but `verdicts`), leaves `runs/owed.md`, whose `NEXT:` is what `verdicts` prints after."""
    root = _at_gate(tmp_path)
    head = _git(root, "rev-parse", "--short", "HEAD")
    argv = [a.format(head=head) for a in WRITERS[name]]
    factory.run_command(root, _args(*argv))
    capsys.readouterr()
    owed = _owed(root)
    assert owed is not None, f"{name} left no owed record"
    _, after = _run(capsys, factory.cmd_verdicts, root, "008", None)
    want = "mend" if after["next"] == "stop" and after.get("way") == "mend" else after["next"]
    assert owed["next"] == want == "review", (owed, after["next"])
    assert owed["round"] == 1 and owed["owed"] == "supervisor"
    assert owed["by"].split()[0] == name and owed["at"]


def test_no_record_off_build_or_from_a_plain_reading(tmp_path, capsys) -> None:
    """435 R2: `verdicts` without `--record` writes none, and nothing does at another stage."""
    root = _at_gate(tmp_path)
    factory.run_command(root, _args("verdicts", "008"))
    assert _owed(root) is None
    root = _change(tmp_path / "test", tier=1, stage="test")
    factory.run_command(root, _args("gate", "008"))
    capsys.readouterr()
    assert _owed(root) is None


def test_the_owed_record_reads_back() -> None:
    """435 R2: `owed_text()`'s lines, read by `read_owed()`."""
    out = {"next": "stop", "way": "mend", "round": 2}
    text = factory.owed_text(out, "supervisor", "agent review code", "2026-12-18T02:00:00Z")
    assert factory.run_records.read_owed(text) == {
        "next": "mend", "round": 2, "owed": "supervisor", "by": "agent review code",
        "at": "2026-12-18T02:00:00Z",
    }  # fmt: skip
    assert (
        factory.run_records.read_owed("") is None
        and factory.run_records.read_owed("NEXT: gate\n") is None
    )


OWED_BY = {
    "build": "supervisor", "gate": "supervisor", "fix": "supervisor", "review": "supervisor",
    "arbitrate": "supervisor", "rework": "supervisor", "approve": "supervisor",
    "direct": "supervisor", "move": "supervisor", "amend": "supervisor", "rewrite": "supervisor",
    "upgrade": "supervisor", "precheck": "supervisor", "handback": "supervisor",
    "decide": "person", "parked": "wait", "done": "wait",
}  # fmt: skip


def test_owed_by_covers_every_step() -> None:
    """435 R3: whose each step `verdicts` can name is, over `STEPS`."""
    for step in factory.STEPS:
        if step == "spec":
            assert factory.owed_by({"next": "spec", "written": True}, None) == "person"
            assert factory.owed_by({"next": "spec", "written": False}, None) == "supervisor"
        elif step == "stop":
            for way in factory.WAYS:
                out = {"next": "stop", "way": way}
                assert factory.owed_by(out, None) == "supervisor", way
                held = "supervisor" if way == "mend" else "person"
                assert factory.owed_by(out, way) == held, way
                other = next(w for w in factory.WAYS if w != way)
                assert factory.owed_by(out, other) == "supervisor", (way, other)
        else:
            assert step in OWED_BY, f"{step} has no answer"
            assert factory.owed_by({"next": step}, None) == OWED_BY[step], step


def _calls(paths: list[Path]) -> tuple[dict[str, set[str]], dict[str, str]]:
    """Each function's name → the names it calls (by name or attribute), and its source, over
    the factory's scripts: a call graph by name, wider than the real one, never narrower."""
    graph: dict[str, set[str]] = {}
    source: dict[str, str] = {}
    for path in paths:
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines(keepends=True)
        for node in ast.walk(ast.parse(text)):
            if isinstance(node, ast.FunctionDef):
                called = set()
                # Its own parameters and variables name nothing of the module's.
                local = {a.arg for a in ast.walk(node.args) if isinstance(a, ast.arg)}
                local |= {
                    sub.id
                    for sub in ast.walk(node)
                    if isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Store)
                }
                # An attribute called, `run_records.owed()`, is never a local, whatever it shares
                # a name with (605).
                attrs = set()
                for sub in ast.walk(node):
                    if isinstance(sub, ast.Call):
                        fn = sub.func
                        if isinstance(fn, ast.Name):
                            called.add(fn.id)
                        else:
                            attrs.add(getattr(fn, "attr", ""))
                    # A function passed by name, as `map(fn, …)` takes one.
                    elif isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Load):
                        called.add(sub.id)
                graph.setdefault(node.name, set()).update((called - local) | attrs)
                body = "".join(lines[node.lineno - 1 : node.end_lineno])
                source[node.name] = source.get(node.name, "") + body
    return graph, source


def test_the_loop_never_reads_owed() -> None:
    """435 R4: no loop step reads the owed record: `run_state.py` never names it, nor does any
    function `cmd_verdicts` or `cmd_agent` reaches, `run_records.py`'s included, which both
    scripts load and which holds its reader, `owed()` (605)."""
    run_state = (SCRIPTS / "run_state.py").read_text(encoding="utf-8")
    assert "OWED" not in run_state and "owed.md" not in run_state
    records = SCRIPTS.parents[2] / "scripts" / "run_records.py"
    graph, source = _calls([*sorted(SCRIPTS.glob("*.py")), records])
    # A script's `main()` is its process's entry, which no step calls: a graph by name reaches it
    # only through another module's function of the same name as one that does.
    seen, todo = {"main"}, ["cmd_verdicts", "cmd_agent", "loop_state"]
    while todo:
        name = todo.pop()
        if name in seen or name not in graph:
            continue
        seen.add(name)
        todo += graph[name]
    naming = sorted(n for n in seen if "OWED" in source[n] or "owed.md" in source[n])
    assert not naming, f"the loop reaches what names the owed record: {naming}"
    assert "_record_owed" in graph and "owed" in graph, "the graph is read"


# ---------------------------------------------------------------- R5–R8: `factory.py sweep`


def _stamp(minutes_ago: float) -> str:
    when = datetime.now(UTC) - timedelta(minutes=minutes_ago)
    return when.strftime("%Y-%m-%dT%H:%M:%SZ")


def _age(root: Path, minutes: float) -> str:
    """The owed record's `AT:` set `minutes` back, as if its writer ended then."""
    path = _folder(root) / factory.run_records.OWED
    lines = path.read_text(encoding="utf-8").splitlines()
    at = _stamp(minutes)
    path.write_text(
        "".join(f"AT: {at}\n" if line.startswith("AT: ") else line + "\n" for line in lines),
        encoding="utf-8",
    )
    return at


def _sweep(root: Path, capsys) -> dict:
    code = factory.run_command(root, _args("sweep"))
    out = json.loads(capsys.readouterr().out)
    assert code == 0, out
    return {c["change"]: c for c in out["changes"]}


def _gated(tmp_path: Path, capsys) -> Path:
    """A finished builder's round 1 with a gate configured and none run: `verdicts` names
    `gate`, and the builder's process, as it ended, left the record saying so."""
    root = _change(tmp_path, tier=1, stage="build")
    _gate_config(root, "true")
    _build_report(root, 1)
    factory.run_command(root, _args("agent", "008", "--task", "approve"))
    capsys.readouterr()
    assert _owed(root)["next"] == "gate"
    return root


def test_sweep_lists_a_change_idle_at_gate(tmp_path, capsys) -> None:
    """435 R5: past `STALL_MINUTES` with nothing running, a change the supervisor owes its gate is
    stalled there; inside the minutes, or with no record, it isn't."""
    root = _gated(tmp_path, capsys)
    fresh = _sweep(root, capsys)[NAME]
    assert (fresh["next"], fresh["owed"], fresh["live"], fresh["stalled"]) == (
        "gate", "supervisor", False, False,
    )  # fmt: skip
    at = _age(root, factory.run_records.STALL_MINUTES + 1)
    found = _sweep(root, capsys)[NAME]
    assert found == {"change": NAME, "next": "gate", "round": 1, "owed": "supervisor",
                     "live": False, "idle_since": at, "stalled": True, "session": None,
                     "why": "not read in a test", "disagree": None}, found  # fmt: skip
    (_folder(root) / factory.run_records.OWED).unlink()
    found = _sweep(root, capsys)[NAME]
    assert (found["idle_since"], found["stalled"]) == (None, None)


def test_sweep_never_flags_a_live_session(tmp_path, capsys, monkeypatch) -> None:
    """435 R6: a busy lock held by another process keeps a days-old record from being stalled;
    with no git common dir to try the locks in, it can't tell, and says so."""
    root = _gated(tmp_path, capsys)
    _age(root, 3 * 24 * 60)
    lock = _common(root) / factory.run_records.BUSY_NAME.format(NAME, "child")
    holder = subprocess.Popen(
        [sys.executable, "-c", HOLD_LOCK, str(SCRIPTS / "factory.py"), str(lock)],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, encoding="utf-8",
    )  # fmt: skip
    try:
        assert holder.stdout.readline().strip() == "held"
        found = _sweep(root, capsys)[NAME]
        assert (found["live"], found["stalled"]) == (True, False), found
    finally:
        holder.communicate("", timeout=30)
    assert _sweep(root, capsys)[NAME]["stalled"] is True
    monkeypatch.setattr(factory, "_slot_dir", lambda root: None)
    found = _sweep(root, capsys)[NAME]
    assert (found["live"], found["stalled"]) == (None, None), found


# A child that holds a lock with the factory's own `_try_lock()` until its stdin closes.
HOLD_LOCK = """\
import importlib.util, os, sys
spec = importlib.util.spec_from_file_location("factory_child", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
fd = os.open(sys.argv[2], os.O_RDWR | os.O_CREAT, 0o644)
assert mod._try_lock(fd, forget=False)
print("held", flush=True)
sys.stdin.read()
"""


def test_sweep_lists_a_ready_change_at_handback(tmp_path, capsys) -> None:
    """435 R7: the approver's READY in at `stage: build`, no `checks.md`, and the handback never
    run: stalled at `handback`, in `sweep` and in core's `status --json`."""
    root = _change(tmp_path, stage="build")
    _round(root, 1)
    (_folder(root) / "decision.md").write_text("DECISION: READY\n\nAll pass.\n", encoding="utf-8")
    head = _git(root, "rev-parse", "--short", "HEAD")
    factory.run_command(root, _args("verdicts", "008", "--head", head, "--record"))
    capsys.readouterr()
    _age(root, factory.run_records.STALL_MINUTES + 5)
    found = _sweep(root, capsys)[NAME]
    assert (found["next"], found["owed"], found["stalled"]) == ("handback", "supervisor", True)
    code = sdlc.cli_status(root, root, argparse.Namespace(json=True, all=False))
    status = json.loads(capsys.readouterr().out)
    assert code == 0
    mine = {c["change"]: c for c in status["changes"]}[NAME]
    assert mine["stalled"]["step"] == "handback", mine
    assert mine["stalled"]["command"] == "/sdlc-factory:build 008"


def _tree(*dirs: Path) -> dict[str, tuple[bytes, int]]:
    """Every file under `dirs`: its content and its mtime, by path."""
    found = {}
    for top in dirs:
        for where, _, names in os.walk(top):
            for name in names:
                path = Path(where, name)
                found[str(path)] = (path.read_bytes(), path.stat().st_mtime_ns)
    return found


def test_sweep_writes_nothing(tmp_path, capsys) -> None:
    """435 R8: `sweep` writes, creates and removes no file, a dead busy file and a lock it tries
    included."""
    root = _gated(tmp_path, capsys)
    _age(root, 60)
    dead = _common(root) / factory.run_records.BUSY_NAME.format(NAME, "dead")
    dead.write_text("", encoding="utf-8")
    old = time.time() - 3600
    os.utime(dead, (old, old))
    # git refreshes its index's stat cache on a read: let it settle first.
    _git(root, "status", "--porcelain")
    before = _tree(root, _common(root))
    assert _sweep(root, capsys)[NAME]["stalled"] is True
    assert _tree(root, _common(root)) == before


# ---------------------------------------------------------------- 627: the change's live session

# A stand-in `claude` that logs each call and prints `AGENTS_OUT` for `agents --json`, exiting
# `AGENTS_EXIT`.
FAKE_AGENTS = """\
#!/usr/bin/env python3
import os, sys
with open(os.environ["AGENTS_LOG"], "a", encoding="utf-8") as f:
    f.write(" ".join(sys.argv[1:]) + "\\n")
sys.stdout.write(os.environ.get("AGENTS_OUT", ""))
sys.exit(int(os.environ.get("AGENTS_EXIT", "0")))
"""


def _agents(tmp_path: Path, monkeypatch, rows, code: int = 0) -> Path:
    """A `claude` on PATH whose `agents --json` prints `rows` (JSON unless already text); returns
    the log of its calls."""
    bin_dir = tmp_path / "agents-bin"
    bin_dir.mkdir(exist_ok=True)
    (bin_dir / "claude").write_text(FAKE_AGENTS, encoding="utf-8")
    (bin_dir / "claude").chmod(0o755)
    log = tmp_path / "agents.log"
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv("AGENTS_LOG", str(log))
    monkeypatch.setenv("AGENTS_OUT", rows if isinstance(rows, str) else json.dumps(rows))
    monkeypatch.setenv("AGENTS_EXIT", str(code))
    return log


def _sessions(root: Path, role: str, *ids: str) -> None:
    runs = _folder(root) / "runs"
    runs.mkdir(parents=True, exist_ok=True)
    (runs / f"{role}.sessions").write_text("".join(f"{i}\n" for i in ids), encoding="utf-8")


@pytest.mark.real_sessions
def test_sweep_names_the_changes_listed_session(tmp_path, capsys, monkeypatch) -> None:
    """627: a session `claude agents --json` lists whose id is the newest in one of the change's
    `runs/<agent>.sessions` is the change's `session`, its role, id and status; busy with no busy
    lock held, the two disagree, and `stalled` keeps its rule."""
    root = _gated(tmp_path, capsys)
    _age(root, factory.run_records.STALL_MINUTES + 1)
    _sessions(root, "builder", "s-old", "s-new")
    _sessions(root, "arbiter", "s-arb")
    rows = [
        {"sessionId": "s-new", "status": "busy", "cwd": str(root), "kind": "interactive"},
        {"sessionId": "s-elsewhere", "status": "idle", "cwd": "/somewhere", "name": "x"},
        {"sessionId": "s-background", "state": "blocked", "kind": "background"},
    ]
    _agents(tmp_path, monkeypatch, rows)
    found = _sweep(root, capsys)[NAME]
    assert found["session"] == {"role": "builder", "session_id": "s-new", "status": "busy"}
    assert "why" not in found
    assert found["live"] is False and found["stalled"] is True, found
    assert found["disagree"] and "busy" in found["disagree"], found
    _agents(tmp_path, monkeypatch, [{**rows[0], "status": "idle"}])
    found = _sweep(root, capsys)[NAME]
    assert (found["session"]["status"], found["disagree"]) == ("idle", None), found


@pytest.mark.real_sessions
def test_sweep_matches_a_session_by_its_id_alone(tmp_path, capsys, monkeypatch) -> None:
    """627: a session in the change's own worktree under another id, or one listed under an id
    older than the newest, is not the change's: `none`; held with a busy lock, the two disagree."""
    root = _gated(tmp_path, capsys)
    _sessions(root, "builder", "s-old", "s-new")
    rows = [
        {"sessionId": "s-person", "status": "busy", "cwd": str(root), "name": NAME},
        {"sessionId": "s-old", "status": "busy", "cwd": str(root)},
    ]
    _agents(tmp_path, monkeypatch, rows)
    found = _sweep(root, capsys)[NAME]
    assert (found["session"], found["disagree"]) == ("none", None), found
    monkeypatch.setattr(factory, "busy_live", lambda root, change: True)
    found = _sweep(root, capsys)[NAME]
    assert found["session"] == "none" and found["live"] is True, found
    assert found["disagree"] and "lock is held" in found["disagree"], found
    assert str(root) not in json.dumps(found) and "/somewhere" not in json.dumps(found)


@pytest.mark.real_sessions
@pytest.mark.parametrize(
    ("out", "code"),
    [("{}", 0), ("not json", 0), ("[]", 3), ('[{"id": "x", "status": "busy"}]', 0), ("[1]", 0)],
)
def test_an_unreadable_listing_leaves_sweep_as_it_was(tmp_path, capsys, monkeypatch, out, code):
    """627: output that isn't a JSON array of rows with a `sessionId`, or a failed call, gives a
    null `session` with a `why`, never `none`, and every other field as without the reading."""
    root = _gated(tmp_path, capsys)
    _age(root, factory.run_records.STALL_MINUTES + 1)
    _sessions(root, "builder", "s-new")
    _agents(tmp_path, monkeypatch, [])
    before = _sweep(root, capsys)[NAME]
    _agents(tmp_path, monkeypatch, out, code)
    found = _sweep(root, capsys)[NAME]
    assert found["session"] is None and found["why"], found
    assert found["disagree"] is None
    rest = {k: v for k, v in found.items() if k not in ("session", "why", "disagree")}
    assert rest == {k: v for k, v in before.items() if k not in ("session", "disagree")}


@pytest.mark.real_sessions
def test_no_claude_leaves_sweep_as_it_was(tmp_path, capsys, monkeypatch) -> None:
    """627: with no `claude` to run, `session` is null with a `why`."""
    root = _gated(tmp_path, capsys)
    bin_dir = tmp_path / "git-only"
    bin_dir.mkdir()
    (bin_dir / "git").symlink_to(shutil.which("git"))
    monkeypatch.setenv("PATH", str(bin_dir))
    found = _sweep(root, capsys)[NAME]
    assert found["session"] is None and "claude" in found["why"], found
    assert (found["next"], found["owed"], found["live"]) == ("gate", "supervisor", False)


@pytest.mark.real_sessions
def test_sweep_lists_sessions_once_however_many_changes(tmp_path, capsys, monkeypatch) -> None:
    """627: one `claude agents --json` a sweep, never one a change."""
    root = _gated(tmp_path, capsys)
    other = "009-other-drafts"
    tree = tmp_path / "other"
    _git(root, "worktree", "add", "-q", "-b", other, str(tree))
    folder = tree / ".sdlc" / "work" / other
    folder.mkdir(parents=True)
    intent = (_folder(root) / "intent.md").read_text(encoding="utf-8")
    (folder / "intent.md").write_text(intent, encoding="utf-8")
    log = _agents(tmp_path, monkeypatch, [])
    code = factory.run_command(root, _args("sweep"))
    out = json.loads(capsys.readouterr().out)
    assert code == 0 and {NAME, other} <= {c["change"] for c in out["changes"]}, out
    assert log.read_text(encoding="utf-8").splitlines() == ["agents --json"]
