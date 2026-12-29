"""The person's stop of one running agent session (629): `factory.py stop`, the request the running
`agent` reads in `_claude()`'s own wait, the record a stopped build-loop step leaves
(`runs/stopped-by-person.md`), its reading in `verdicts` and `start`, and `factory.py rerun`, which
spends it behind the rerun's yes.
"""

from __future__ import annotations

import ast
import contextlib
import inspect
import json
import os
import re
import subprocess
import sys
import textwrap
import time
from pathlib import Path

import pytest
from factory_helpers import FACTORY_PY, NAME, _change, _git, _run, factory

FIXTURES = Path(__file__).parent / "fixtures"
# `stop` and `rerun` are the person's: each test runs them as the person, and a test of their
# refusal in an agent's session sets the variable itself.
pytestmark = pytest.mark.usefixtures("as_the_person")

# A child that streams one assistant event, its usage under its message id, then sleeps.
SLEEPER = textwrap.dedent(
    """\
    import json, sys, time
    usage = {"input_tokens": 3, "output_tokens": 5, "cache_creation_input_tokens": 7,
             "cache_read_input_tokens": 11}
    message = {"id": "msg_1", "role": "assistant", "usage": usage,
               "content": [{"type": "text", "text": "working"}]}
    print(json.dumps({"type": "assistant", "message": message}), flush=True)
    time.sleep(30)
    """
)


STREAMED = 'print(json.dumps({"type": "assistant", "message": message}), flush=True)\n'


def _stops(script: str) -> str:
    """`script` writing the stop request itself, at its last argument, once it has streamed its
    first line: the first poll that sees the request comes after that line (670 R17)."""
    assert script.count(STREAMED) == 1
    write = 'open(sys.argv[-1], "w", encoding="utf-8").write("{}")\n'
    return script.replace(STREAMED, STREAMED + write)


def _wait_for(cond, seconds: float = 30.0) -> bool:
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if cond():
            return True
        time.sleep(0.05)
    return cond()


# ---------------------------------------------------------------- R11, R12: the agent's own wait


@pytest.mark.portable
def test_a_stop_request_ends_the_session_and_keeps_what_it_streamed(tmp_path, monkeypatch) -> None:
    """629 R11: with a stop request in place, `_claude()` ends its child itself and returns
    `STOPPED_EXIT`, `PERSON_STOPPED`, and the figures of the line the child streamed first."""
    request = tmp_path / "stop.json"
    monkeypatch.setitem(factory.SESSION_STOP, "request", request)
    monkeypatch.setattr(factory, "STOP_POLL", 0.05)
    # Its child sleeps 30 s once it has asked: ended `STOPPED_EXIT`, the stop ended it.
    argv = [sys.executable, "-c", _stops(SLEEPER), str(request)]
    code, replies, problem, figures, _ = factory._claude(argv, tmp_path)
    assert (code, replies, problem) == (factory.STOPPED_EXIT, [], factory.PERSON_STOPPED)
    assert figures and (figures["in"], figures["out"]) == (3, 5), figures
    assert figures["cost_usd"] is None


@pytest.mark.portable
def test_the_three_hour_timeout_is_checked_in_the_same_poll(tmp_path, monkeypatch) -> None:
    """629 R12: past `AGENT_TIMEOUT` the child is killed and `_claude()` returns 124, the same
    problem text as before, and no figures; no stop request is read."""
    monkeypatch.setattr(factory.run_records, "AGENT_TIMEOUT", 1)
    monkeypatch.setitem(factory.SESSION_STOP, "request", None)
    began = time.monotonic()
    code, replies, problem, figures, calls = factory._claude(
        [sys.executable, "-c", SLEEPER], tmp_path
    )
    assert time.monotonic() - began < 30
    assert (code, replies, figures, calls) == (124, [], None, None)
    assert problem == "the agent ran past 0 minutes"


# A child like `SLEEPER` that first starts a grandchild holding its pipes open for two minutes,
# its pid written to `argv[1]`: `communicate()` after the child's end reads to a pipe's close.
HOLDER = SLEEPER.replace(
    "import json, sys, time\n",
    "import json, subprocess, sys, time\n"
    "held = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(120)'])\n"
    "open(sys.argv[1], 'w').write(str(held.pid))\n",
)


@pytest.fixture
def holder(tmp_path):
    """The `HOLDER` command, its grandchild killed after the test."""
    pid = tmp_path / "held.pid"
    yield [sys.executable, "-c", HOLDER, str(pid)]
    if pid.exists():
        with contextlib.suppress(OSError, ValueError):
            os.kill(int(pid.read_text(encoding="utf-8")), 9)


def test_a_stopped_child_whose_pipes_stay_open_ends_and_keeps_what_it_read(
    tmp_path, monkeypatch, holder
) -> None:
    """D3: after the kill past `STOP_GRACE`, reading the rest is bounded by `REAP_WAIT`; past it
    the pipes are closed and the child waited for, and the line streamed first still counts."""
    monkeypatch.setattr(factory, "STOP_GRACE", 1.0)
    monkeypatch.setattr(factory, "REAP_WAIT", 1.0)
    request = tmp_path / "stop.json"
    monkeypatch.setitem(factory.SESSION_STOP, "request", request)
    monkeypatch.setattr(factory, "STOP_POLL", 0.05)
    # Its child sleeps 30 s once it has asked: ended `STOPPED_EXIT`, the stop ended it.
    argv = [holder[0], holder[1], _stops(holder[2]), *holder[3:], str(request)]
    code, _, problem, figures, _ = factory._claude(argv, tmp_path)
    assert (code, problem) == (factory.STOPPED_EXIT, factory.PERSON_STOPPED)
    assert figures and (figures["in"], figures["out"]) == (3, 5), figures


def test_the_timeout_ends_a_child_whose_pipes_stay_open(tmp_path, monkeypatch, holder) -> None:
    """D3: the `AGENT_TIMEOUT` backstop's read after its kill is bounded by `REAP_WAIT` too, so a
    grandchild holding the pipes can't keep the session, and its busy lock, held."""
    monkeypatch.setattr(factory.run_records, "AGENT_TIMEOUT", 1)
    monkeypatch.setattr(factory, "REAP_WAIT", 1.0)
    monkeypatch.setitem(factory.SESSION_STOP, "request", None)
    began = time.monotonic()
    code, *_ = factory._claude(holder, tmp_path)
    assert time.monotonic() - began < 30
    assert code == 124


@pytest.mark.portable
def test_a_cut_stream_is_counted_once_a_message_with_no_cost() -> None:
    """629 R3: a stream with no `result` gives its tokens from the `assistant` events' usage, each
    `message.id` once, and no cost; one with its results gives `_figures()`'s."""
    lines = (FIXTURES / "stream-two-replies.jsonl").read_text("utf-8").splitlines()
    cut = "\n".join(lines[: next(i for i, x in enumerate(lines) if '"type":"result"' in x)])
    figures = factory._stopped_figures(cut)
    assert figures["cost_usd"] is None
    assert (figures["in"], figures["out"]) == (2 + 2, 6 + 8), "a message's usage counted twice"
    assert (figures["cache_create"], figures["cache_read"]) == (18653 + 726, 11382 + 30035)
    whole = "\n".join(lines)
    assert factory._stopped_figures(whole) == factory._figures(factory._stream(whole)[1])
    assert factory._stopped_figures("not json\n") is None


# ---------------------------------------------------------------- R1–R4, R9: real sessions stopped

# A stand-in `claude`: each session notes its agent started, streams one assistant event, then
# sleeps when its agent is `STOP_SLEEPER`'s, else waits for `release` and replies.
STAND_IN = """\
#!/usr/bin/env python3
import json, os, sys, time
argv = sys.argv[1:]
if "--version" in argv:
    print("1.0.0")
    sys.exit(0)
agent = argv[argv.index("--agent") + 1].split(":")[-1] if "--agent" in argv else ""
where = os.environ["STOP_DIR"]
usage = {"input_tokens": 3, "output_tokens": 5, "cache_creation_input_tokens": 7,
         "cache_read_input_tokens": 11}
message = {"id": "msg_1", "role": "assistant", "usage": usage,
           "content": [{"type": "text", "text": "working"}]}
print(json.dumps({"type": "system", "subtype": "init", "session_id": "s"}), flush=True)
print(json.dumps({"type": "assistant", "message": message}), flush=True)
open(os.path.join(where, agent + ".started"), "w").close()
if agent == os.environ["STOP_SLEEPER"]:
    time.sleep(60)
    sys.exit(0)
for _ in range(1200):
    if os.path.exists(os.path.join(where, "release")):
        break
    time.sleep(0.05)
reply = "VERDICT: PASS\\n\\nFine."
done = {"role": "assistant", "content": [{"type": "text", "text": reply}]}
print(json.dumps({"type": "assistant", "message": done}))
print(json.dumps({"type": "result", "is_error": False, "result": reply, "total_cost_usd": 0.01}))
"""


def _folder(root: Path) -> Path:
    return root / ".sdlc" / "work" / NAME


def _common(root: Path) -> Path:
    return Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))


def _globs(root: Path, change: str = NAME) -> dict[str, list[Path]]:
    common = _common(root)
    return {
        "busy": sorted(common.glob(factory.run_records.BUSY_GLOB.format(change))),
        "session": sorted(common.glob(factory.run_records.SESSION_GLOB.format(change))),
        "stop": sorted(common.glob(factory.STOP_GLOB.format(change))),
    }


def _stand_in(tmp_path: Path, monkeypatch, sleeper: str) -> Path:
    where = tmp_path / "stand-in"
    where.mkdir()
    (tmp_path / "claude-bin" / "claude").write_text(STAND_IN, encoding="utf-8")
    monkeypatch.setenv("STOP_DIR", str(where))
    monkeypatch.setenv("STOP_SLEEPER", sleeper)
    return where


def _agent(root: Path, *args: str) -> subprocess.Popen:
    return subprocess.Popen(
        [sys.executable, str(FACTORY_PY), "agent", "008", *args],
        cwd=root, stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8",
    )  # fmt: skip


def _stop(root: Path, *args: str) -> tuple[int, dict]:
    done = subprocess.run(
        [sys.executable, str(FACTORY_PY), "stop", *args],
        cwd=root, capture_output=True, encoding="utf-8", timeout=120,
    )  # fmt: skip
    return done.returncode, json.loads(done.stdout)


def _cost_rows(folder: Path) -> list[dict]:
    path = folder / factory.run_records.COSTS
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines()]


def test_stop_ends_a_running_build_and_records_it(tmp_path, claude, monkeypatch) -> None:
    """629 R1, R2, R3, R4: `stop` ends a real `agent`'s session within `STOP_WAIT`; the agent
    exits 1 naming the change, task, role and session with `PERSON_STOPPED`, leaves no lock,
    session record or request, records its cut stream's tokens with no cost, and leaves the
    vouched `runs/stopped-by-person.md`."""
    root = _change(tmp_path, tier=1, stage="build")
    folder = _folder(root)
    where = _stand_in(tmp_path, monkeypatch, "builder")
    proc = _agent(root, "--task", "build")
    try:
        assert _wait_for((where / "builder.started").exists), "the session never started"
        assert len(_globs(root)["session"]) == 1, "no session record while it runs"
        code, said = _stop(root, "008")
        assert code == 0 and said["ended"] is True, said
        proc.wait(timeout=10)
    finally:
        if proc.poll() is None:
            proc.kill()
        out, err = proc.communicate(timeout=60)
    assert proc.returncode == 1, out + err
    told = json.loads(out)
    assert (told["change"], told["task"], told["role"]) == (NAME, "build", "builder"), told
    assert told["problem"].startswith(factory.PERSON_STOPPED) and told["session"], told
    assert _globs(root) == {"busy": [], "session": [], "stop": []}
    [row] = _cost_rows(folder)
    assert row["stopped"] is True and row["cost_usd"] is None, row
    assert (row["in"], row["out"], row["session"]) == (3, 5, told["session"]), row
    assert (row["purpose"], row["task"], row["round"], row["role"]) == (
        "build",
        "build",
        1,
        "builder",
    ), row
    assert row["started"] and row["ended"] and row["model"], row
    record = folder / factory.run_records.PERSON_STOP
    lines = record.read_text(encoding="utf-8").splitlines()
    assert lines[:4] == ["ROLE: builder", "TASK: build", "ROUND: 1", f"SESSION: {told['session']}"]
    assert lines[4].startswith("AT: ") and len(lines) == 5, lines
    assert factory.vouched(root, folder, record), "the record isn't vouched"


def test_stop_ends_one_reviewer_and_the_other_files_its_reply(
    tmp_path, claude, monkeypatch
) -> None:
    """629 R9: with two reviewers running, `stop --role code` ends the code reviewer alone; the
    test reviewer runs on and files its reply."""
    root = _change(tmp_path, stage="build")
    folder = _folder(root)
    from factory_helpers import _build_report

    _build_report(root, 1)
    where = _stand_in(tmp_path, monkeypatch, "reviewer-code")
    code_proc = _agent(root, "--task", "review", "--role", "code")
    test_proc = _agent(root, "--task", "review", "--role", "test")
    try:
        assert _wait_for((where / "reviewer-code.started").exists)
        assert _wait_for((where / "reviewer-test.started").exists)
        assert _wait_for(lambda: len(_globs(root)["session"]) == 2)
        code, said = _stop(root, "008")
        assert code == 1 and "--role" in said["refusals"][0], said
        assert "code" in said["refusals"][0] and "test" in said["refusals"][0], said
        code, said = _stop(root, "008", "--role", "code")
        assert code == 0 and said["ended"] is True and said["role"] == "code", said
        assert test_proc.poll() is None, "the other reviewer was stopped too"
        (where / "release").touch()
        out, err = test_proc.communicate(timeout=60)
        assert test_proc.returncode == 0, out + err
    finally:
        for proc in (code_proc, test_proc):
            if proc.poll() is None:
                proc.kill()
        code_out, _ = code_proc.communicate(timeout=60)
    assert json.loads(code_out)["problem"].startswith(factory.PERSON_STOPPED)
    assert (folder / "reviews" / "round-1" / "test.md").is_file(), "the other's reply"
    assert not (folder / "reviews" / "round-1" / "code.md").exists()
    assert _globs(root) == {"busy": [], "session": [], "stop": []}


# ---------------------------------------------------------------- R3, R4: the agent's stop path


def _stopped_session(monkeypatch, stdout: str) -> None:
    done = subprocess.CompletedProcess(["claude"], -2, stdout, "")
    monkeypatch.setattr(factory, "_session", lambda *a: (done, "stopped"))


def test_a_stopped_session_always_records_its_row(tmp_path, capsys, monkeypatch) -> None:
    """629 R3: the stopped session's row is marked `stopped`, its figures its results' when the
    stream holds them (a cost), else its tokens alone (no cost), and a stream with neither still
    records one."""
    lines = (FIXTURES / "stream-two-replies.jsonl").read_text("utf-8").splitlines()
    cut = "\n".join(lines[: next(i for i, x in enumerate(lines) if '"type":"result"' in x)])
    root = _change(tmp_path, tier=1, stage="build")
    folder = _folder(root)
    for stdout in (cut, "\n".join(lines), "nothing streamed\n"):
        _stopped_session(monkeypatch, stdout)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 1 and out["problem"].startswith(factory.PERSON_STOPPED), out
        # The step is the person's again until their rerun spends the stop.
        assert _run(capsys, factory.cmd_rerun, root, "008")[0] == 0
    rows = _cost_rows(folder)
    assert len(rows) == 3, f"a stopped session left no row: {rows}"
    cut_row, whole_row, empty_row = rows
    assert all(r["stopped"] is True for r in (cut_row, whole_row, empty_row))
    assert cut_row["cost_usd"] is None and (cut_row["in"], cut_row["out"]) == (4, 14), cut_row
    assert whole_row["cost_usd"] == 0.00477998, whole_row
    assert empty_row["cost_usd"] is None and empty_row["task"] == "build", empty_row
    assert factory.run_cost(folder)["unknown"] >= 1


def test_a_first_spec_draft_stopped_at_plan_leaves_no_record(tmp_path, capsys, monkeypatch):
    """629 R4: a stopped spec-writer's first draft, at `stage: plan`, leaves no
    `runs/stopped-by-person.md`: only the person's own build drafts it again."""
    root = _change(tmp_path, stage="plan")
    folder = _folder(root)
    _stopped_session(monkeypatch, "")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
    assert code == 1 and out["problem"].startswith(factory.PERSON_STOPPED), out
    assert not (folder / factory.run_records.PERSON_STOP).exists()
    assert _cost_rows(folder)[-1]["stopped"] is True


# ---------------------------------------------------------------- R8, R9, R10, R14: the refusals


class _Held:
    """A busy lock held on an open descriptor for `change` and `token`, with its session record
    when `row` is given: what a running `agent` leaves in the git common dir."""

    def __init__(self, root: Path, change: str, token: str, row: dict | None) -> None:
        common = _common(root)
        self.lock = common / factory.run_records.BUSY_NAME.format(change, token)
        self.fd = os.open(self.lock, os.O_RDWR | os.O_CREAT, 0o644)
        assert factory._try_lock(self.fd)
        self.record = common / factory.SESSION_NAME.format(change, token)
        self.request = common / factory.STOP_NAME.format(change, token)
        if row is not None:
            self.record.write_text(json.dumps(row) + "\n", encoding="utf-8")

    def close(self) -> None:
        if self.fd is not None:
            factory._unlock(self.fd)
            os.close(self.fd)
            self.fd = None


def _row(role: str, task: str = "review") -> dict:
    return {"role": role, "task": task, "round": 1, "session": f"s-{role}", "started": "x"}


@pytest.fixture
def held(tmp_path):
    made: list[_Held] = []

    def hold(root: Path, token: str, row: dict | None, change: str = NAME) -> _Held:
        made.append(_Held(root, change, token, row))
        return made[-1]

    yield hold
    for h in made:
        h.close()


def test_stop_refuses_in_an_agent_session_and_under_autopilot(tmp_path, capsys, monkeypatch):
    """629 R8: in an agent's session, or as autopilot's child, `stop` refuses and writes nothing."""
    root = _change(tmp_path, tier=1, stage="build")
    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    code, out = _run(capsys, factory.cmd_stop, root, "008", None)
    assert code == 1 and factory.AGENT_SESSION_ENV in out["refusals"][0], out
    monkeypatch.delenv(factory.AGENT_SESSION_ENV)
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    code, out = _run(capsys, factory.cmd_stop, root, "008", None)
    assert code == 1 and "autopilot" in out["refusals"][0], out
    assert _globs(root)["stop"] == []


def test_stop_refuses_what_names_no_live_session(tmp_path, capsys, held) -> None:
    """629 R8, R9: an id naming no change; no session; a record whose lock is free (never
    written a request); a `--role` naming none live; two live with no `--role`; a landing's and
    a patch round's task; a gate's lock with no session record. Each refuses, ending and writing
    nothing."""
    root = _change(tmp_path, tier=1, stage="build")
    code, out = _run(capsys, factory.cmd_stop, root, "999", None)
    assert code == 1 and out["refusals"], out
    code, out = _run(capsys, factory.cmd_stop, root, "008", None)
    assert code == 1 and out["refusals"] == [f"no agent session is running on {NAME}"], out
    # A gate holds the change's busy lock, with no session record (R9).
    held(root, "gate0000000a", None)
    code, out = _run(capsys, factory.cmd_stop, root, "008", None)
    assert code == 1 and out["refusals"] == [f"no agent session is running on {NAME}"], out
    # A record whose lock no one holds.
    dead = _common(root) / factory.SESSION_NAME.format(NAME, "dead00000000")
    dead.write_text(json.dumps(_row("code")) + "\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_stop, root, "008", None)
    assert code == 1 and out["refusals"] == [f"no agent session is running on {NAME}"], out
    a = held(root, "aaaaaaaaaaaa", _row("code"))
    b = held(root, "bbbbbbbbbbbb", _row("test"))
    code, out = _run(capsys, factory.cmd_stop, root, "008", "security")
    assert code == 1 and "security" in out["refusals"][0], out
    code, out = _run(capsys, factory.cmd_stop, root, "008", None)
    assert code == 1 and "code" in out["refusals"][0] and "test" in out["refusals"][0], out
    assert "--role" in out["refusals"][0]
    a.close()
    b.close()
    for path in (a.record, b.record):
        path.unlink()
    land = held(root, "cccccccccccc", _row("code", "land-review"))
    code, out = _run(capsys, factory.cmd_stop, root, "008", None)
    assert code == 1 and "train --cancel" in out["refusals"][0], out
    land.close()
    land.record.unlink()
    held(root, "dddddddddddd", _row("builder", "patch"))
    code, out = _run(capsys, factory.cmd_stop, root, "008", None)
    assert code == 1 and "patch" in out["refusals"][0], out
    assert _globs(root)["stop"] == [], "a refused stop wrote a request"


def test_stop_never_reaches_another_change(tmp_path, capsys, held, monkeypatch) -> None:
    """629 R9: a session on another change is never this change's to stop: its request is never
    written; and a request for this change's live session is written for its token alone,
    standing while the session runs past `STOP_WAIT`."""
    root = _change(tmp_path, tier=1, stage="build")
    other = held(root, "eeeeeeeeeeee", _row("builder", "build"), change="009-other")
    code, out = _run(capsys, factory.cmd_stop, root, "008", None)
    assert code == 1 and out["refusals"] == [f"no agent session is running on {NAME}"], out
    monkeypatch.setattr(factory, "STOP_WAIT", 0.3)
    mine = held(root, "ffffffffffff", _row("builder", "build"))
    code, out = _run(capsys, factory.cmd_stop, root, "008", None)
    assert code == 0 and out["ended"] is False and out["note"], out
    assert mine.request.is_file() and not other.request.exists()
    assert json.loads(mine.request.read_text(encoding="utf-8"))["at"]


def test_busy_sweeps_session_records_and_requests_whose_lock_is_gone(tmp_path, held) -> None:
    """629 R14: `_busy()` removes a session record and a stop request whose token's lock is free
    or gone, and never one whose lock is held."""
    root = _change(tmp_path, tier=1, stage="build")
    common = _common(root)
    live = held(root, "111111111111", _row("builder", "build"))
    live.request.write_text("{}", encoding="utf-8")
    dead = [
        common / factory.SESSION_NAME.format(NAME, "222222222222"),
        common / factory.STOP_NAME.format(NAME, "222222222222"),
    ]
    for path in dead:
        path.write_text("{}", encoding="utf-8")
    with factory._busy(root, "008"):
        pass
    assert live.record.is_file() and live.request.is_file(), "a held session's files went"
    assert not any(p.exists() for p in dead), "a dead token's files stayed"


def test_stop_signals_no_process_and_reads_no_pid() -> None:
    """629 R10: `cmd_stop()` and every function of `factory.py` it calls, however deep, run no
    subprocess, send no signal, kill nothing, run no `claude stop` and read no pid; but git's own
    reads (`_git_call()`), by which every command finds its change and the git common dir."""
    forbidden = re.compile(
        r"\bsubprocess\b|\bos\.kill\b|\bkillpg\b|claude stop|\bsend_signal\b|\bterminate\b"
        r"|\.kill\(|\bpid\b|getpid|\b_end_child\b|\b_stop\(|\bPopen\b|\b_sh\b"
    )
    seen, todo = set(), ["cmd_stop"]
    while todo:
        name = todo.pop()
        if name in seen or name == "_git_call":
            continue
        seen.add(name)
        fn = inspect.unwrap(getattr(factory, name))
        tree = ast.parse(textwrap.dedent(inspect.getsource(fn)))
        body = tree.body[0].body
        if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant):
            body.pop(0)
        code = ast.unparse(tree)
        hits = forbidden.findall(code)
        assert not hits, f"{name} holds {hits}"
        todo += [
            node.func.id
            for node in ast.walk(tree)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and inspect.isfunction(getattr(factory, node.func.id, None))
        ]
    assert {"cmd_stop", "_live_sessions", "_ticket_alive", "_write_atomic"} <= seen, seen


# ---------------------------------------------------------------- R5, R6, R7: the record's reading


def _stopped_review(tmp_path: Path) -> tuple[Path, Path]:
    """A Tier 1 change at `stage: build` whose builder reported round 1, with no gate: `verdicts`
    names `review`, and the person stopped its code reviewer."""
    from factory_helpers import _build_report

    root = _change(tmp_path, tier=1, stage="build")
    _build_report(root, 1)
    folder = _folder(root)
    assert factory.person_stop(root, folder, "code", "review", 1, "s-code") is None
    return root, folder


def _args(*argv: str):
    return factory._parser("test", True).parse_args(list(argv))


def test_verdicts_reads_an_unspent_stop_as_the_person_s_rerun(tmp_path, capsys) -> None:
    """629 R5: an unspent, vouched record is `stop`, way `rerun`, its one problem naming the role,
    task, round and `stopped by the person`; once `verdicts --record` writes `runs/stopped.md`,
    `runs/owed.md` reads `person` and `sweep` never calls the change stalled."""
    root, folder = _stopped_review(tmp_path)
    code, out = _run(capsys, factory.cmd_verdicts, root, "008", None)
    assert (out["next"], out.get("way")) == ("stop", "rerun"), out
    [problem] = out["problems"]
    for word in ("code", "review", "round 1", factory.PERSON_STOPPED):
        assert word in problem, (word, problem)
    head = _git(root, "rev-parse", "--short", "HEAD")
    factory.run_command(root, _args("verdicts", "008", "--head", head, "--record"))
    capsys.readouterr()
    assert (folder / factory.run_records.STOPPED).is_file()
    owed = factory.run_records.read_owed(
        (folder / factory.run_records.OWED).read_text(encoding="utf-8")
    )
    assert owed["owed"] == "person", owed
    path = folder / factory.run_records.OWED
    text = path.read_text(encoding="utf-8").splitlines()
    path.write_text(
        "".join("AT: 2026-01-01T00:00:00Z\n" if x.startswith("AT: ") else x + "\n" for x in text),
        encoding="utf-8",
    )
    factory.run_command(root, _args("sweep"))
    [found] = [c for c in json.loads(capsys.readouterr().out)["changes"] if c["change"] == NAME]
    assert not found["stalled"], found


def test_an_unvouched_stop_record_stops_and_a_spent_one_reads_as_nothing(tmp_path, capsys):
    """629 R5: a record the ledger doesn't vouch for is a stop that says the script didn't write
    it; one spent by `RERUN:` reads as nothing, the loop naming its own step."""
    root, folder = _stopped_review(tmp_path)
    path = folder / factory.run_records.PERSON_STOP
    path.write_text(path.read_text(encoding="utf-8") + "ROLE: builder\n", encoding="utf-8")
    _, out = _run(capsys, factory.cmd_verdicts, root, "008", None)
    assert out["next"] == "stop" and "isn't a record the script wrote" in out["problems"][0], out
    root, folder = _stopped_review(tmp_path / "spent")
    assert _run(capsys, factory.cmd_rerun, root, "008")[0] == 0
    _, out = _run(capsys, factory.cmd_verdicts, root, "008", None)
    assert out["next"] == "review" and out["problems"] == [], out


def test_start_names_the_stopped_step_until_it_is_spent(tmp_path, capsys) -> None:
    """629 R6: `start --for build` gives `stopped` (role, task, round, at) for an unspent record,
    and the question opens saying the yes runs that step again, the one stopped at `at`; once
    spent, no `stopped`."""
    root, folder = _stopped_review(tmp_path)
    at = factory.read_person_stop(root, folder)["AT"]
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0, out["refusals"]
    assert out["stopped"] == {"role": "code", "task": "review", "round": 1, "at": at}, out
    opening = out["question"].splitlines()[0]
    assert "again" in opening and at in opening and "code reviewer" in opening, opening
    assert at in out["details"] and "again" in out["details"], out["details"]
    assert _run(capsys, factory.cmd_rerun, root, "008")[0] == 0
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0 and not out.get("stopped"), out


def test_rerun_spends_the_record_behind_the_yes(tmp_path, capsys) -> None:
    """629 R7: `rerun` appends a vouched `RERUN: <stamp>`, after which `verdicts` names the step
    the loop would have named without the record."""
    root, folder = _stopped_review(tmp_path)
    path = folder / factory.run_records.PERSON_STOP
    assert _run(capsys, factory.cmd_verdicts, root, "008", None)[1]["next"] == "stop"
    code, out = _run(capsys, factory.cmd_rerun, root, "008")
    assert code == 0 and out["written"] is True and out["refusals"] == [], out
    last = path.read_text(encoding="utf-8").splitlines()[-1]
    assert last.startswith("RERUN: ") and factory.vouched(root, folder, path), last
    assert _run(capsys, factory.cmd_verdicts, root, "008", None)[1]["next"] == "review"


def test_rerun_refuses_writing_nothing(tmp_path, capsys, monkeypatch) -> None:
    """629 R7: in an agent's session, as autopilot's child, with no record, with one already
    spent, and with one the ledger doesn't vouch for, `rerun` refuses and writes nothing."""
    root, folder = _stopped_review(tmp_path)
    path = folder / factory.run_records.PERSON_STOP

    def refused(why: str) -> None:
        before = path.read_bytes() if path.exists() else None
        code, out = _run(capsys, factory.cmd_rerun, root, "008")
        assert code == 1 and why in out["refusals"][0], out
        assert (path.read_bytes() if path.exists() else None) == before

    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    refused(factory.AGENT_SESSION_ENV)
    monkeypatch.delenv(factory.AGENT_SESSION_ENV)
    with monkeypatch.context() as m:
        m.setattr(factory, "autopilot_running", lambda root: True)
        refused("autopilot")
    assert _run(capsys, factory.cmd_rerun, root, "008")[0] == 0
    refused("already")
    path.write_text(path.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    refused("isn't a record the script wrote")
    path.unlink()
    refused("no stop")
