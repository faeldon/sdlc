"""A host's deploy after a landing (448, 488): `commands.land_deploy`, run by close from the main
checkout once a shipped change has landed, after the push and before the cleanup. Read from the
base branch's config before the merge, so a change can't turn on its own. Nothing is read into
what it prints: `sdlc-deploy.json` in the git common dir holds it `deploying` from the `Close`
commit, under close's lock for its life, and `stopped`, with its exit and last lines, if it ends
any way but exit 0; never retried. Close refuses another change while one is open, until
`sdlc.py deployed <NNN>`."""

from __future__ import annotations

import importlib.util
import json
import os
import signal
import subprocess
import threading
import time
from pathlib import Path

import intents
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_deploy", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    )
    return out.stdout.strip()


def _repo(tmp_path: Path, config: str) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _opened(root: Path, slug: str) -> tuple[Path, str]:
    assert sdlc.cmd_new(root, slug, 1, None, worktree=True) == 0
    branch = next(b for _, b in sdlc.worktrees(root) if b.endswith(f"-{slug}"))
    return root / ".claude" / "worktrees" / branch, branch


def _shipped(root: Path, slug: str = "thing", config: str | None = None) -> tuple[Path, str]:
    """A change shipped and committed in its worktree; `config` is a config.toml it changes."""
    tree, branch = _opened(root, slug)
    intent = tree / ".sdlc" / "work" / branch / "intent.md"
    intent.write_text(intents.written(intent.read_text()).replace("impact:\n", "impact: none\n", 1))
    assert sdlc.cmd_ship(root, branch[:3]) == 0
    (tree / f"{slug}.txt").write_text("the change\n", encoding="utf-8")
    if config is not None:
        (tree / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    _git(tree, "add", f"{slug}.txt", ".sdlc")
    _git(tree, "commit", "-q", "-m", f"ship {branch}")
    return tree, branch


def _close(root: Path, capsys, monkeypatch, ident="001", check_only=False) -> tuple[int, dict]:
    monkeypatch.chdir(root)
    capsys.readouterr()
    code = sdlc.closing.cmd_close(root, ident, check_only)
    return code, json.loads(capsys.readouterr().out)


def _record(root: Path) -> dict:
    path = sdlc.git_common_dir(root) / sdlc.DEPLOY_RECORD
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def _script(tmp_path: Path, body: str) -> str:
    """A deploy script beside the repo, as a TOML literal: `sh <it> {id}`. It logs `deploy <id>
    <cwd>` to `log`, and copies the deploy record as it finds it to `seen-<id>`."""
    path = tmp_path / "deploy.sh"
    common = f'"$(git rev-parse --git-common-dir)/{sdlc.DEPLOY_RECORD}"'
    path.write_text(
        f'echo "deploy $1 $(pwd)" >> "{tmp_path}/log"\n'
        f'cp {common} "{tmp_path}/seen-$1" 2>/dev/null\n' + body,
        encoding="utf-8",
        newline="\n",
    )
    return f"[commands]\nland_deploy = '! sh \"{path}\" {{id}}'\n"


def _log(tmp_path: Path) -> list[str]:
    log = tmp_path / "log"
    return log.read_text(encoding="utf-8").splitlines() if log.exists() else []


def test_unset_runs_nothing_and_reports_no_deploy(tmp_path, capsys, monkeypatch) -> None:
    """R1: with no `land_deploy`, close's report has no `deploy` and no record is written."""
    root = _repo(tmp_path, "")
    _shipped(root)
    code, checked = _close(root, capsys, monkeypatch, check_only=True)
    assert code == 0 and "deploy" not in checked
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0 and "deploy" not in out and "deploy" not in out["done"]
    assert not (sdlc.git_common_dir(root) / sdlc.DEPLOY_RECORD).exists()


def test_runs_once_from_main_after_the_push_and_before_the_cleanup(
    tmp_path, capsys, monkeypatch
) -> None:
    """R2, R8: `{id}` filled, `!` dropped, run from the main checkout once, between the push and
    the cleanup; the record is `pending` while it runs and holds nothing once it is done."""
    remote = tmp_path / "remote.git"
    cleanup = f"close_cleanup = 'echo cleanup >> \"{tmp_path}/log\"'\nclose_cleanup_runs = true\n"
    root = _repo(tmp_path, _script(tmp_path, "") + cleanup + '[git]\npush = ["close"]\n')
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(remote))
    _git(root, "remote", "add", "origin", str(remote))
    _git(root, "push", "-q", "origin", "main")
    _, branch = _shipped(root)
    code, checked = _close(root, capsys, monkeypatch, check_only=True)
    assert checked["deploy"] == {"command": f'sh "{tmp_path}/deploy.sh" 001'}
    assert "deploy (--check)" in checked["skipped"] and _log(tmp_path) == []
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0, out
    assert out["deploy"] == {"state": "done"}
    assert out["done"][-3:] == ["push", "deploy", "cleanup"]
    [ran, cleaned] = _log(tmp_path)
    word, number, where = ran.split(" ", 2)
    assert (word, number) == ("deploy", "001") and cleaned == "cleanup"
    assert Path(where).resolve() == root.resolve()
    seen = json.loads((tmp_path / "seen-001").read_text(encoding="utf-8"))
    assert seen[branch]["state"] == "deploying"
    assert _record(root) == {}


def test_a_change_cannot_turn_on_its_own_deploy(tmp_path, capsys, monkeypatch) -> None:
    """R3: the key the change itself brings counts from the next close, never its own."""
    root = _repo(tmp_path, "")
    _shipped(root, "first", config=_script(tmp_path, ""))
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0 and "deploy" not in out and _log(tmp_path) == []
    _shipped(root, "second")
    code, out = _close(root, capsys, monkeypatch, ident="002")
    assert code == 0 and out["deploy"] == {"state": "done"}, out
    assert [line.split()[1] for line in _log(tmp_path)] == ["002"]


def _stopped(code: int | None, line: str, stdout=(), stderr=()) -> dict:
    tail = {"stdout": list(stdout), "stderr": list(stderr)}
    return {"state": "stopped", "exit": code, "line": line, "tail": tail}


@pytest.mark.portable
@pytest.mark.parametrize(
    ("code", "stdout", "stderr", "want"),
    [
        (0, "SDLC-OWED: ./admin.sh 7\n", "", {"state": "done"}),
        (0, "ran\nSDLC-OWED: ./a\r\nSDLC-OWED: ./b\r\n", "", {"state": "done"}),
        (0, "", "", {"state": "done"}),
        (3, "ran\nSDLC-OWED: ./admin.sh 7\n\n\n", "",
         _stopped(3, "SDLC-OWED: ./admin.sh 7", ["ran", "SDLC-OWED: ./admin.sh 7"])),
        (77, "SDLC-OWED:   \n", "", _stopped(77, "SDLC-OWED:", ["SDLC-OWED:"])),
        (77, '{"run": "./admin.sh 7"}\n', "",
         _stopped(77, '{"run": "./admin.sh 7"}', ['{"run": "./admin.sh 7"}'])),
        (2, "out\n", "first\nlast \n\n", _stopped(2, "last", ["out"], ["first", "last"])),
        (2, "out only\n", "", _stopped(2, "out only", ["out only"])),
        (1, "", "", _stopped(1, "no output")),
        (1, "", "x" * 400, _stopped(1, "x" * 300, [], ["x" * 300])),
    ],
)  # fmt: skip
def test_the_marker_is_only_a_line(code, stdout, stderr, want) -> None:
    """488 R2: exit 0 is done and any other exit stopped, whatever the output says; an
    `SDLC-OWED:` line is kept in the tail exactly as printed, never parsed or dropped; `line` is
    stderr's last non-empty line, else stdout's, cut to 300; no outcome holds `steps`."""
    got = sdlc.closing._stopped(code, stdout, stderr)
    assert got == want, got
    assert "steps" not in got


@pytest.mark.portable
def test_the_tail_is_kept_and_bounded() -> None:
    """463 R4, 488 R2: each stream's last `DEPLOY_TAIL` (20) non-empty lines, in order, trailing
    whitespace dropped, each cut to `DEPLOY_LINE` (300), the streams kept apart."""
    out = "".join(f"{i:04d}o{'x' * 395}  \n\n" for i in range(1000))
    err = "".join(f"{i:04d}e{'y' * 395}\n" for i in range(1000))
    got = sdlc.closing._stopped(4, out, err)
    assert got["state"] == "stopped" and got["exit"] == 4
    tail = got["tail"]
    assert tail["stderr"] == [f"{i:04d}e{'y' * 295}" for i in range(980, 1000)]
    assert tail["stdout"] == [f"{i:04d}o{'x' * 295}" for i in range(980, 1000)]
    assert sdlc.closing.DEPLOY_TAIL == 20 and sdlc.closing.DEPLOY_LINE == 300


@pytest.mark.parametrize(
    ("body", "code", "line", "stdout"),
    [
        ("", 0, None, []),
        ("echo it broke >&2\nexit 3\n", 3, "it broke", []),
        ('echo \'{"run": "./admin.sh 7"}\'\nexit 77\n', 77, '{"run": "./admin.sh 7"}',
         ['{"run": "./admin.sh 7"}']),
        ('echo "SDLC-OWED: ./admin.sh $1"\n', 0, None, []),
        ('echo "SDLC-OWED: ./admin.sh $1"\nexit 3\n', 3, "SDLC-OWED: ./admin.sh 001",
         ["SDLC-OWED: ./admin.sh 001"]),
    ],
)  # fmt: skip
def test_the_record_holds_only_deploying_or_stopped(
    tmp_path, capsys, monkeypatch, body, code, line, stdout
) -> None:
    """488 R1: while a real deploy runs, the record it finds holds `deploying`, with its command
    and when; after, exit 0 leaves no entry and reports done, and any other exit leaves it
    `stopped` with what it printed, the marker's lines among them as printed. No other state."""
    root = _repo(tmp_path, _script(tmp_path, body))
    tree, branch = _shipped(root)
    ran = f'sh "{tmp_path}/deploy.sh" 001'
    got, out = _close(root, capsys, monkeypatch)
    assert got == 0 and out["refusals"] == [] and not tree.exists(), out
    assert _git(root, "log", "-1", "--format=%s", "main") == f"Close {branch}"
    seen = json.loads((tmp_path / "seen-001").read_text(encoding="utf-8"))
    assert list(seen) == [branch] and seen[branch]["state"] == "deploying", seen
    assert seen[branch]["command"] == ran and seen[branch]["at"], seen
    assert len(_log(tmp_path)) == 1
    if code == 0:
        assert out["deploy"] == {"state": "done"} and "deploy" in out["done"]
        assert _record(root) == {}
        return
    want = {"state": "stopped", "command": ran, "exit": code, "line": line,
            "tail": {"stdout": stdout, "stderr": [line] if not stdout else []}}  # fmt: skip
    assert out["deploy"] == want and "deploy" not in out["done"], out
    entry = _record(root)[branch]
    assert {k: v for k, v in entry.items() if k not in ("at", "started")} == want, entry
    assert entry["at"] and "steps" not in entry


@pytest.mark.skipif(not hasattr(os, "killpg"), reason="a process group is POSIX's")
def test_a_hung_deploy_and_what_it_started_are_ended(tmp_path, capsys, monkeypatch) -> None:
    """488 R3: past `DEPLOY_TIMEOUT` the deploy's whole group is killed, a process it started in
    the background included, never its `sh` alone; it is stopped with no exit, `timed out after
    <N>s`, and what it printed before the kill."""
    pid = tmp_path / "pid"
    body = f'sleep 30 &\necho $! > "{pid}"\necho migrating the drafts\nsleep 30\n'
    root = _repo(tmp_path, _script(tmp_path, body))
    _, branch = _shipped(root)
    monkeypatch.setattr(sdlc.closing, "DEPLOY_TIMEOUT", 1)
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0
    deploy = out["deploy"]
    assert (deploy["state"], deploy["exit"], deploy["line"]) == (
        "stopped", None, "timed out after 1s"
    )  # fmt: skip
    assert "migrating the drafts" in deploy["tail"]["stdout"], deploy
    assert _record(root)[branch]["state"] == "stopped"
    started = int(pid.read_text(encoding="utf-8"))
    end = time.monotonic() + 10
    while time.monotonic() < end and _alive(started):
        time.sleep(0.05)
    assert not _alive(started), "the deploy's background process outlived the timeout"


def _alive(pid: int) -> bool:
    """Whether `pid` runs: a zombie, gone but for its reaping, doesn't."""
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    ps = subprocess.run(["ps", "-o", "stat=", "-p", str(pid)], capture_output=True, text=True)
    return bool(ps.stdout.strip()) and not ps.stdout.strip().startswith("Z")


@pytest.mark.portable
@pytest.mark.parametrize("name", ["posix", "nt"])
def test_the_deploy_starts_in_a_group_of_its_own(tmp_path, monkeypatch, name) -> None:
    """488 R3: the deploy is started with `_own_group()`'s arguments, and a timeout ends its
    group: `killpg` on POSIX, `taskkill /T /F` on Windows; what it said before is kept."""
    started: list[dict] = []
    killed: list[list[str]] = []
    groups: list[int] = []

    class Proc:
        pid = 4321
        returncode = None
        stdout = stderr = None

        def __init__(self, argv, **kw):
            started.append(kw)
            self.calls = 0

        def communicate(self, timeout=None):
            self.calls += 1
            if self.calls == 1:
                raise sdlc.subprocess.TimeoutExpired("sh", timeout)
            return "said before the kill\n", ""

        def kill(self):
            pass

    def run(argv, *a, **kw):
        killed.append(list(argv))
        return sdlc.subprocess.CompletedProcess(argv, 0, "", "")

    monkeypatch.setattr(sdlc.os, "name", name)
    monkeypatch.setattr(sdlc, "_sh", lambda command: ["sh", "-c", command])
    monkeypatch.setattr(sdlc.subprocess, "Popen", Proc)
    monkeypatch.setattr(sdlc.subprocess, "run", run)
    monkeypatch.setattr(
        sdlc.os, "killpg", lambda pid, sig: groups.append((pid, sig)), raising=False
    )
    monkeypatch.setattr(signal, "SIGKILL", 9, raising=False)  # 496: Windows has no SIGKILL
    want = sdlc._own_group()
    got = sdlc.closing._run_deploy(tmp_path, "./deploy.sh 1")
    monkeypatch.undo()
    assert [{k: kw.get(k) for k in want} for kw in started] == [want], started
    assert got == {
        "state": "stopped", "exit": None,
        "line": f"timed out after {sdlc.closing.DEPLOY_TIMEOUT}s",
        "tail": {"stdout": ["said before the kill"], "stderr": []},
    }  # fmt: skip
    if name == "nt":
        assert killed == [["taskkill", "/T", "/F", "/PID", "4321"]] and groups == []
    else:
        assert groups == [(4321, 9)] and killed == []


def test_a_refused_push_never_runs_the_deploy(tmp_path, capsys, monkeypatch) -> None:
    """448 R6; 463 R6: the deploy is owed, its one step the deploy command, naming why, beside
    `push_failed`, with no exit or tail: it never ran."""
    remote = tmp_path / "remote.git"
    root = _repo(tmp_path, _script(tmp_path, "") + '[git]\npush = ["close"]\n')
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(remote))
    _git(root, "remote", "add", "origin", str(remote))
    _git(root, "push", "-q", "origin", "main")
    hook = remote / "hooks" / "pre-receive"
    hook.write_text("#!/bin/sh\necho no >&2\nexit 1\n", encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    _, branch = _shipped(root)
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0 and "push_failed" in out, out
    ran = f'sh "{tmp_path}/deploy.sh" 001'
    want = {"state": "stopped", "exit": None, "command": ran, "why": "the push was refused"}
    assert out["deploy"] == want
    entry = _record(root)[branch]
    assert _log(tmp_path) == [] and {k: v for k, v in entry.items() if k != "at"} == want


@pytest.mark.parametrize("how", ["cannot start", "config unreadable", "record unwritable"])
def test_a_deploy_that_cannot_start_is_stopped_with_why(tmp_path, capsys, monkeypatch, how) -> None:
    """488 R4: a command that can't start, a base config from before the merge that can't be read,
    and a record that couldn't be written each leave the deploy stopped, with no exit, its command
    and why, and no tail; none runs it. With no record, the report alone holds the stop, beside
    `deploy_record_failed`."""
    root = _repo(tmp_path, _script(tmp_path, ""))
    _, branch = _shipped(root)
    ran = f'sh "{tmp_path}/deploy.sh" 001'
    why = {
        "config unreadable": "the base branch's config from before the merge can't be read",
        "record unwritable": "the deploy record couldn't be written",
    }.get(how)
    if how == "cannot start":
        monkeypatch.setattr(sdlc, "_sh", lambda command: [str(tmp_path / "no-such-shell"), command])
    elif how == "config unreadable":
        monkeypatch.setattr(sdlc, "_config_at", lambda main, ref: None)
    else:
        writes = sdlc._write_deploy_record
        monkeypatch.setattr(
            sdlc, "_write_deploy_record",
            lambda home, change, entry: "disk full" if entry else writes(home, change, entry),
        )  # fmt: skip
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0, out
    deploy = out["deploy"]
    assert {k: deploy.get(k) for k in ("state", "exit", "command")} == {
        "state": "stopped", "exit": None, "command": ran
    }, deploy  # fmt: skip
    assert "tail" not in deploy and "line" not in deploy, deploy
    if how == "cannot start":
        assert deploy["why"].startswith("didn't run: "), deploy
    else:
        assert deploy["why"] == why, deploy
    assert _log(tmp_path) == []
    if how == "record unwritable":
        assert out["deploy_record_failed"] == "disk full" and _record(root) == {}
    else:
        entry = _record(root)[branch]
        assert {k: v for k, v in entry.items() if k not in ("at", "started")} == deploy, entry


def _owe(root: Path, change: str, entry: dict | None) -> None:
    with sdlc.closing._main_lock(root):
        assert sdlc._write_deploy_record(root, change, entry) is None


def _lock_file(root: Path, branch: str) -> Path:
    return sdlc.git_common_dir(root) / sdlc.DEPLOY_LOCK.format(branch)


def _held(root: Path, branch: str):
    """The deploy lock of `branch`, taken as another close's would be: its descriptor, held
    until it is closed."""
    fd = os.open(_lock_file(root, branch), os.O_RDWR | os.O_CREAT, 0o644)
    assert sdlc._try_lock(fd)
    return fd


def _waits(tmp_path: Path) -> str:
    """A deploy body that says it started, then waits, bounded, for `go`."""
    started, go = tmp_path / "started", tmp_path / "go"
    loop = f'i=0; while [ ! -f "{go}" ] && [ $i -lt 600 ]; do sleep 0.05; i=$((i+1)); done\n'
    return f'touch "{started}"\n' + loop


def test_the_lock_is_held_for_the_deploys_life(tmp_path, capsys, monkeypatch) -> None:
    """488 R5: close holds `sdlc-deploy.<NNN-slug>.lock` while its deploy runs, so
    `deploy_running()` says so, and lets it go, its file gone, once the outcome is written; a
    close stopped at `remove worktree` (exit 3) leaves it free and its file gone too."""
    root = _repo(tmp_path, _script(tmp_path, _waits(tmp_path)))
    tree, branch = _shipped(root)
    code, out = _close(tree, capsys, monkeypatch)
    assert code == 3 and _record(root)[branch]["state"] == "deploying", out
    assert not sdlc.deploy_running(root, branch) and not _lock_file(root, branch).exists()
    monkeypatch.chdir(root)
    capsys.readouterr()
    done: dict = {}
    closer = threading.Thread(target=lambda: done.update(code=sdlc.closing.cmd_close(root, "001")))
    closer.start()
    end = time.monotonic() + 60
    while time.monotonic() < end and not (tmp_path / "started").exists():
        time.sleep(0.05)
    assert (tmp_path / "started").exists(), "the deploy never started"
    assert sdlc.deploy_running(root, branch)
    assert _record(root)[branch]["state"] == "deploying"
    (tmp_path / "go").write_text("", encoding="utf-8")
    closer.join(60)
    assert done["code"] == 0, capsys.readouterr().out
    assert not sdlc.deploy_running(root, branch) and not _lock_file(root, branch).exists()
    assert _record(root) == {} and len(_log(tmp_path)) == 1


def test_a_rerun_after_a_stop_before_the_deploy_runs_it_once(tmp_path, capsys, monkeypatch) -> None:
    """488 R6: a close stopped at `remove worktree` leaves the deploy `deploying`, never started;
    the rerun runs it once, and a later close runs it never again."""
    root = _repo(tmp_path, _script(tmp_path, "echo it broke >&2\nexit 4\n"))
    tree, branch = _shipped(root)
    code, out = _close(tree, capsys, monkeypatch)
    assert code == 3 and _log(tmp_path) == [], out
    entry = _record(root)[branch]
    assert entry["state"] == "deploying" and "started" not in entry, entry
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0 and out["deploy"]["state"] == "stopped" and out["deploy"]["exit"] == 4, out
    assert len(_log(tmp_path)) == 1 and _record(root)[branch]["state"] == "stopped"
    code, out = _close(root, capsys, monkeypatch)
    assert code == 1 and len(_log(tmp_path)) == 1


def test_a_rerun_never_runs_a_started_deploy(tmp_path, capsys, monkeypatch) -> None:
    """488 R6: an entry `deploying` with `started` and its lock free is a close that ended
    mid-deploy: the rerun writes it stopped with no exit, no tail and why, and runs nothing."""
    root = _repo(tmp_path, _script(tmp_path, ""))
    tree, branch = _shipped(root)
    code, out = _close(tree, capsys, monkeypatch)
    assert code == 3, out
    _owe(root, branch, {**_record(root)[branch], "started": "2026-12-20T04:41:00+00:00"})
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0, out
    why = "its close ended before recording how the deploy ended"
    assert out["deploy"]["state"] == "stopped" and out["deploy"]["why"] == why, out
    assert out["deploy"]["exit"] is None and "tail" not in out["deploy"]
    entry = _record(root)[branch]
    assert (entry["state"], entry["exit"], entry["why"]) == ("stopped", None, why), entry
    assert _log(tmp_path) == [] and "deploy" not in out["done"]
    # It may have run: its start is kept and shown, so its line never says it never ran.
    [shown] = sdlc.deploys_of(root)
    assert shown["started"] == entry["started"] and "never ran" not in shown["said"], shown


def test_a_deploy_another_close_started_in_the_gap_is_never_run(
    tmp_path, capsys, monkeypatch
) -> None:
    """488 D4: a close that took the lock as another let it go, between that one's unlock and its
    file's removal, can find the entry `deploying` with no `started` and then have the other start
    it. So `started` is written only after reading the entry again under `_main_lock()`: one a
    close already started is never run, and the record is left as that close wrote it."""
    root = _repo(tmp_path, _script(tmp_path, ""))
    tree, branch = _shipped(root)
    code, out = _close(tree, capsys, monkeypatch)
    assert code == 3 and "started" not in _record(root)[branch], out
    hold = sdlc.closing._hold_deploy

    def raced(c) -> bool:
        held = hold(c)
        # Another close starts the deploy after this one's lock is taken and its entry read.
        read = sdlc.deploy_record

        def then_started(home):
            found = read(home)
            monkeypatch.setattr(sdlc, "deploy_record", read)
            _owe(root, branch, {**found[branch], "started": AT})
            return found

        monkeypatch.setattr(sdlc, "deploy_record", then_started)
        return held

    monkeypatch.setattr(sdlc.closing, "_hold_deploy", raced)
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0, out
    assert out["deploy"] == {
        "command": f'sh "{tmp_path}/deploy.sh" 001',
        "ran": False,
        "why": "another close started its deploy",
    }
    assert _log(tmp_path) == [] and "deploy" not in out["done"]
    entry = _record(root)[branch]
    assert (entry["state"], entry["started"]) == ("deploying", AT), entry


def test_a_rerun_beside_a_running_deploy_runs_nothing(tmp_path, capsys, monkeypatch) -> None:
    """488 R6: with another process holding the change's deploy lock, a rerun reports `ran:
    false` and why, writes nothing and runs nothing."""
    root = _repo(tmp_path, _script(tmp_path, ""))
    tree, branch = _shipped(root)
    code, out = _close(tree, capsys, monkeypatch)
    assert code == 3, out
    before = _record(root)
    fd = _held(root, branch)
    try:
        code, out = _close(root, capsys, monkeypatch)
    finally:
        os.close(fd)
    assert code == 0, out
    assert out["deploy"] == {
        "command": f'sh "{tmp_path}/deploy.sh" 001',
        "ran": False,
        "why": "its deploy is running in another close",
    }
    assert _record(root) == before and _log(tmp_path) == []


@pytest.mark.parametrize("entry", [None, {"state": "stopped", "exit": 4, "line": "x", "at": "t"}])
def test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing(
    tmp_path, capsys, monkeypatch, entry
) -> None:
    """452 R14 (nit 2026-12-18-23): a close that stopped before its deploy left it `deploying`;
    with that entry since removed or stopped, the rerun reports `ran: false` with why, and runs
    nothing."""
    root = _repo(tmp_path, _script(tmp_path, ""))
    tree, branch = _shipped(root)
    code, out = _close(tree, capsys, monkeypatch)
    assert code == 3 and _record(root)[branch]["state"] == "deploying", out
    _owe(root, branch, entry)
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0, out
    assert out["deploy"] == {
        "command": f'sh "{tmp_path}/deploy.sh" 001',
        "ran": False,
        "why": "its record holds no deploy to run",
    }
    assert "deploy" not in out["done"] and _log(tmp_path) == []


def test_a_dropped_change_runs_no_deploy_and_is_never_refused(
    tmp_path, capsys, monkeypatch
) -> None:
    """R7: nothing of a drop lands, so nothing deploys, and another change's open deploy doesn't
    hold it."""
    root = _repo(tmp_path, _script(tmp_path, ""))
    _owe(root, "009-other", STOPPED)
    tree, branch = _opened(root, "thing")
    intent = tree / ".sdlc" / "work" / branch / "intent.md"
    intent.write_text(
        intent.read_text().replace("stage: plan\n", "stage: dropped\n", 1) + "\n## Dropped\n\nNo.\n"
    )
    assert sdlc.cmd_drop(tree, None) == 0
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0 and out["refusals"] == [] and "deploy" not in out, out
    assert _log(tmp_path) == [] and list(_record(root)) == ["009-other"]


AT = "2026-12-20T04:41:00+00:00"
DEPLOYING = {"state": "deploying", "command": "make deploy 9", "at": AT}
STOPPED = {
    "state": "stopped", "command": "make deploy 9", "exit": 77, "line": '{"run": "./admin.sh 9"}',
    "tail": {"stdout": ["set up", '{"run": "./admin.sh 9"}'], "stderr": []}, "at": AT,
}  # fmt: skip
WAY = "once you've done what it says, sdlc.py deployed 009"


@pytest.mark.portable
@pytest.mark.parametrize(
    ("entry", "running", "said"),
    [
        (DEPLOYING, True, "009-other's deploy is running since 04:41 UTC: make deploy 9"),
        (DEPLOYING, False,
         "009-other's close stopped before its deploy finished: rerun /sdlc:close 009"),
        (STOPPED, False,
         f'009-other\'s deploy stopped (exit 77): {{"run": "./admin.sh 9"}}; {WAY}'),
        ({**STOPPED, "exit": None, "line": "timed out after 1800s"}, False,
         f"009-other's deploy stopped (timed out): timed out after 1800s; {WAY}"),
        ({"state": "stopped", "command": "make deploy 9", "exit": None,
          "why": "the push was refused", "at": AT}, False,
         f"009-other's deploy stopped (never ran: the push was refused); {WAY}"),
        ({"state": "stopped", "command": "make deploy 9", "exit": None, "started": AT,
          "why": "its close ended before recording how the deploy ended", "at": AT}, False,
         "009-other's deploy stopped (its close ended before recording how the deploy ended); "
         f"{WAY}"),
    ],
)  # fmt: skip
def test_each_deploy_line_says_only_what_happened(entry, running, said) -> None:
    """488 R8: one open deploy as one line, what happened and the way on alone: running since
    when, a close that stopped before it finished, or stopped with its exit (or why there is
    none) and its own last line; `/sdlc-factory:land` after `deployed` while a train holds it. No
    line gives advice of its own."""
    got = sdlc.deploy_line("009-other", entry, running=running)
    assert got == said
    for word in ("fix", "by hand", "SDLC-OWED"):
        assert word not in got, word
    if entry["state"] == "stopped":
        trained = sdlc.deploy_line("009-other", entry, train=True, running=running)
        assert trained == said + ", then /sdlc-factory:land"


def test_deploys_of_tries_the_lock_and_never_makes_one(tmp_path) -> None:
    """488 R7: each entry as `status` and the board show it, `running` read from its lock, held
    or free, read-only: no lock file is made for an entry whose lock never was; no field is
    `steps` or `deploy_command`."""
    root = _repo(tmp_path, "")
    _owe(root, "009-other", DEPLOYING)
    _owe(root, "010-more", {**STOPPED, "why": "x"})
    fd = _held(root, "009-other")
    try:
        held = {d["change"]: d for d in sdlc.deploys_of(root)}
    finally:
        os.close(fd)
    _lock_file(root, "009-other").unlink()
    free = {d["change"]: d for d in sdlc.deploys_of(root)}
    assert held["009-other"]["running"] is True and free["009-other"]["running"] is False
    assert not _lock_file(root, "009-other").exists() and not _lock_file(root, "010-more").exists()
    assert held["009-other"] == {
        "change": "009-other", "state": "deploying", "command": "make deploy 9", "since": AT,
        "running": True, "train": False,
        "said": "009-other's deploy is running since 04:41 UTC: make deploy 9",
    }  # fmt: skip
    assert free["010-more"] == {
        "change": "010-more", "state": "stopped", "command": "make deploy 9", "since": AT,
        "running": False, "train": False, "exit": 77, "line": STOPPED["line"],
        "tail": STOPPED["tail"], "why": "x",
        "said": sdlc.deploy_line("010-more", {**STOPPED, "why": "x"}),
    }  # fmt: skip
    for d in [*held.values(), *free.values()]:
        assert "steps" not in d and "deploy_command" not in d, d


def test_a_deploy_record_from_before_reads_as_deploying_or_stopped(
    tmp_path, capsys, monkeypatch
) -> None:
    """488 R15: an entry an earlier plugin wrote reads, through `older_deploy()`, as `pending` →
    `deploying`, started at its `at`, and `owed` or `failed` → `stopped`, its command from
    `deploy_command`, else `command`, an owed one's steps its stdout lines when it kept no tail;
    and a rerun never runs an older `pending`."""
    tail = {"stdout": ["ran"], "stderr": ["warned"]}
    older = {
        "pending": {"state": "pending", "command": "make deploy 9", "at": "t"},
        "owed": {"state": "owed", "steps": ["./a 9", "./b"], "command": "./a 9", "exit": 77,
                 "deploy_command": "make deploy 9", "at": "t"},
        "owed with a tail": {"state": "owed", "steps": ["./a 9"], "command": "./a 9", "exit": 0,
                             "tail": tail, "deploy_command": "make deploy 9", "at": "t"},
        "refused": {"state": "owed", "command": "make deploy 9", "steps": ["make deploy 9"],
                    "why": "the push was refused", "deploy_command": "make deploy 9", "at": "t"},
        "failed": {"state": "failed", "exit": 4, "line": "it broke", "tail": tail,
                   "deploy_command": "make deploy 9", "at": "t"},
        "oldest": {"state": "owed", "command": "./admin.sh 9", "at": "t"},
    }  # fmt: skip
    read = {k: sdlc.older_deploy(v) for k, v in older.items()}
    assert read["pending"] == {"state": "deploying", "command": "make deploy 9", "at": "t",
                               "started": "t"}  # fmt: skip
    assert read["owed"] == {"state": "stopped", "command": "make deploy 9", "exit": 77,
                            "line": "./b", "tail": {"stdout": ["./a 9", "./b"], "stderr": []},
                            "at": "t"}  # fmt: skip
    assert read["owed with a tail"]["tail"] == tail and read["owed with a tail"]["line"] == "warned"
    # One that never ran printed nothing: its why, and no tail.
    assert read["refused"] == {"state": "stopped", "command": "make deploy 9", "exit": None,
                               "why": "the push was refused", "at": "t"}  # fmt: skip
    assert read["failed"] == {"state": "stopped", "command": "make deploy 9", "exit": 4,
                              "line": "it broke", "tail": tail, "at": "t"}  # fmt: skip
    assert read["oldest"]["state"] == "stopped" and read["oldest"]["command"] == "./admin.sh 9"
    for now in (DEPLOYING, STOPPED):
        assert sdlc.older_deploy(now) == now
    root = _repo(tmp_path, _script(tmp_path, ""))
    for name, entry in older.items():
        _owe(root, f"009-{name.replace(' ', '-')}", entry)
    shown = sdlc.deploys_of(root)
    assert {d["state"] for d in shown} == {"deploying", "stopped"}, shown
    assert all("steps" not in d and isinstance(d["said"], str) for d in shown)
    for name in older:
        _owe(root, f"009-{name.replace(' ', '-')}", None)
    # A rerun takes an older `pending` as started: never run.
    tree, branch = _shipped(root)
    code, out = _close(tree, capsys, monkeypatch)
    assert code == 3, out
    _owe(root, branch, {"state": "pending", "command": f'sh "{tmp_path}/deploy.sh" 001',
                        "at": AT})  # fmt: skip
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0 and out["deploy"]["state"] == "stopped", out
    assert _log(tmp_path) == [] and _record(root)[branch]["state"] == "stopped"


@pytest.mark.parametrize("kind", ["running", "crashed", "stopped"])
def test_close_refuses_while_another_deploy_is_open(tmp_path, capsys, monkeypatch, kind) -> None:
    """488 R11: another change's open deploy, in either state, running included, refuses the
    close, in `--check` and in the close, with `deploy_line()`'s line and `; no other change
    closes until then`, before anything is written."""
    root = _repo(tmp_path, _script(tmp_path, ""))
    entry = STOPPED if kind == "stopped" else DEPLOYING
    _owe(root, "009-other", entry)
    fd = _held(root, "009-other") if kind == "running" else None
    _shipped(root)
    tip = _git(root, "rev-parse", "main")
    said = sdlc.deploy_line("009-other", entry, running=kind == "running")
    try:
        for check in (True, False):
            code, out = _close(root, capsys, monkeypatch, check_only=check)
            assert code == 1, out
            [why] = [r for r in out["refusals"] if "009-other" in r]
            assert why == f"{said}; no other change closes until then", why
    finally:
        if fd is not None:
            os.close(fd)
    assert _git(root, "rev-parse", "main") == tip and _log(tmp_path) == []


def test_the_merge_checks_again_under_the_lock(tmp_path, capsys, monkeypatch) -> None:
    """448 R9, 488 R11: a deploy recorded between the check and the lock still stops the merge."""
    root = _repo(tmp_path, _script(tmp_path, ""))
    _shipped(root)
    tip = _git(root, "rev-parse", "main")
    preview = sdlc.closing._close_preview

    def racing(c) -> None:
        preview(c)
        _owe(root, "009-other", DEPLOYING)

    monkeypatch.setattr(sdlc.closing, "_close_preview", racing)
    code, out = _close(root, capsys, monkeypatch)
    said = sdlc.deploy_line("009-other", DEPLOYING)
    assert code == 1 and any(f"{said}; no other change" in r for r in out["refusals"]), out
    assert _git(root, "rev-parse", "main") == tip and _log(tmp_path) == []


def test_deployed_removes_the_entry_and_refuses_none(tmp_path, capsys, monkeypatch) -> None:
    """448 R10, 488 R12: `deployed <NNN>` removes that change's entry, in either state, matched
    as a person types it; with none it refuses and writes nothing. It writes, so it is in neither
    read-only list."""
    root = _repo(tmp_path, "")
    _owe(root, "009-other", STOPPED)
    _owe(root, "010-more", DEPLOYING)
    _owe(root, "011-last", STOPPED)
    monkeypatch.chdir(root)
    capsys.readouterr()
    assert sdlc.cmd_deployed(root, "9") == 0
    assert json.loads(capsys.readouterr().out)["removed"] == "009-other"
    assert sdlc.cmd_deployed(root, "010") == 0
    assert json.loads(capsys.readouterr().out)["removed"] == "010-more"
    assert list(_record(root)) == ["011-last"]
    before = (sdlc.git_common_dir(root) / sdlc.DEPLOY_RECORD).read_bytes()
    assert sdlc.cmd_deployed(root, "009") == 1
    assert json.loads(capsys.readouterr().out)["refusals"]
    assert (sdlc.git_common_dir(root) / sdlc.DEPLOY_RECORD).read_bytes() == before
    assert "deployed" in sdlc.COMMANDS
    assert "deployed" not in sdlc.READ_ONLY
    assert not any(" deployed " in rule for rule in sdlc.ALLOW_RULES)


def test_deployed_refuses_a_running_deploy(tmp_path, capsys, monkeypatch) -> None:
    """488 R12: while a close holds the change's deploy lock, `deployed` refuses, saying its
    deploy is running, and writes nothing; once it is free, it removes the entry."""
    root = _repo(tmp_path, "")
    _owe(root, "009-other", DEPLOYING)
    before = (sdlc.git_common_dir(root) / sdlc.DEPLOY_RECORD).read_bytes()
    monkeypatch.chdir(root)
    capsys.readouterr()
    fd = _held(root, "009-other")
    try:
        assert sdlc.cmd_deployed(root, "009") == 1
    finally:
        os.close(fd)
    [why] = json.loads(capsys.readouterr().out)["refusals"]
    assert "009-other" in why and "running" in why, why
    assert (sdlc.git_common_dir(root) / sdlc.DEPLOY_RECORD).read_bytes() == before
    assert sdlc.cmd_deployed(root, "009") == 0
    assert _record(root) == {}
