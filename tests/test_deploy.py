"""A host's deploy after a landing (448): `commands.land_deploy`, run by close from the main
checkout once a shipped change has landed, after the push and before the cleanup. Read from the
base branch's config before the merge, so a change can't turn on its own. Its last line
`SDLC-OWED: <command>` is a person's step owed; any other failure is reported, never retried.
`sdlc-deploy.json` in the git common dir records a deploy until it is done, and close refuses
another change while one is open, until `sdlc.py deployed <NNN>`."""

from __future__ import annotations

import importlib.util
import json
import subprocess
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
    assert seen[branch]["state"] == "pending"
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


def _owed(code: int, *steps: str) -> dict:
    return {"state": "owed", "steps": list(steps), "command": steps[0], "exit": code}


def _failed(code: int | None, line: str) -> dict:
    return {"state": "failed", "exit": code, "line": line}


@pytest.mark.portable
@pytest.mark.parametrize(
    ("code", "stdout", "stderr", "want"),
    [
        (0, "SDLC-OWED: ./admin.sh 7\n", "", _owed(0, "./admin.sh 7")),
        (3, "ran\nSDLC-OWED: ./admin.sh 7\n\n\n", "", _owed(3, "./admin.sh 7")),
        (0, "SDLC-OWED: ./admin.sh 7   \r\n", "", _owed(0, "./admin.sh 7")),
        # 463 R1: every marker in the trailing run is a step, in order.
        (0, "SDLC-OWED: ./a\r\nSDLC-OWED: ./b\r\n", "", _owed(0, "./a", "./b")),
        (77, "SDLC-OWED: ./a\n\n  \nSDLC-OWED: ./b\n\n", "", _owed(77, "./a", "./b")),
        (0, "SDLC-OWED: ./a\nran\nSDLC-OWED: ./b\n", "", _owed(0, "./b")),
        (0, "SDLC-OWED: ./admin.sh 7\nall done\n", "", {"state": "done"}),
        (0, "", "", {"state": "done"}),
        (0, "SDLC-OWED:   \n", "", _failed(0, "SDLC-OWED:")),
        # 463 R3: an empty marker anywhere in the run is a fault, its own line said.
        (0, "SDLC-OWED: ./a\nSDLC-OWED:\n", "", _failed(0, "SDLC-OWED:")),
        (5, "SDLC-OWED:\nSDLC-OWED: ./b\n", "", _failed(5, "SDLC-OWED:")),
        (2, "out\n", "first\nlast \n\n", _failed(2, "last")),
        (2, "out only\n", "", _failed(2, "out only")),
        (1, "", "", _failed(1, "no output")),
        (1, "", "x" * 400, _failed(1, "x" * 300)),
    ],
)
def test_the_owed_line_is_read_in_every_shape(code, stdout, stderr, want) -> None:
    """448 R4, R5; 463 R1, R3: the trailing run of stdout's non-empty `SDLC-OWED:` lines, trailing
    spaces and `\\r` dropped, are the owed steps in order, whatever the exit; a marker followed by
    any other line isn't one, and an empty marker in the run is a failure. Owed and failed carry
    the exit and the tail (`test_the_tail_is_kept_and_bounded`), and done nothing else."""
    got = sdlc.closing.deploy_outcome(code, stdout, stderr)
    if want["state"] == "done":
        assert got == want
    else:
        assert set(got["tail"]) == {"stdout", "stderr"}, got
        assert {k: v for k, v in got.items() if k != "tail"} == want


@pytest.mark.portable
@pytest.mark.parametrize("markers", [0, 3])
def test_the_tail_is_kept_and_bounded(markers) -> None:
    """463 R4: each stream's last `DEPLOY_TAIL` (20) non-empty lines, in order, trailing
    whitespace dropped, each cut to `DEPLOY_LINE` (300); the streams kept apart, for a failed
    deploy and an owed one alike."""
    out = "".join(f"{i:04d}o{'x' * 395}  \n\n" for i in range(1000)) + "SDLC-OWED: ./a\n" * markers
    err = "".join(f"{i:04d}e{'y' * 395}\n" for i in range(1000))
    got = sdlc.closing.deploy_outcome(4, out, err)
    assert got["state"] == ("owed" if markers else "failed") and got["exit"] == 4
    tail = got["tail"]
    assert tail["stderr"] == [f"{i:04d}e{'y' * 295}" for i in range(980, 1000)]
    want_out = [f"{i:04d}o{'x' * 295}" for i in range(980 + markers, 1000)]
    assert tail["stdout"] == want_out + ["SDLC-OWED: ./a"] * markers
    assert sdlc.closing.DEPLOY_TAIL == 20 and sdlc.closing.DEPLOY_LINE == 300


def test_an_owed_deploy_lands_and_keeps_its_command(tmp_path, capsys, monkeypatch) -> None:
    """448 R4, R8; 463 R6: the change has landed (exit 0), `deploy` isn't done, and the report
    and the record keep the steps the person takes, the deploy command that ran, its exit and
    its output's tail."""
    body = 'echo "set up"\necho warned >&2\n'
    body += 'echo "SDLC-OWED: ./admin.sh $1"\necho "SDLC-OWED: ./b"\nexit 3\n'
    root = _repo(tmp_path, _script(tmp_path, body))
    tree, branch = _shipped(root)
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0 and out["refusals"] == [], out
    ran = f'sh "{tmp_path}/deploy.sh" 001'
    tail = {"stdout": ["set up", "SDLC-OWED: ./admin.sh 001", "SDLC-OWED: ./b"],
            "stderr": ["warned"]}  # fmt: skip
    assert out["deploy"] == {
        "state": "owed", "steps": ["./admin.sh 001", "./b"], "command": "./admin.sh 001",
        "exit": 3, "tail": tail, "deploy_command": ran,
    }  # fmt: skip
    assert "deploy" not in out["done"] and not tree.exists()
    assert _git(root, "log", "-1", "--format=%s", "main") == f"Close {branch}"
    entry = _record(root)[branch]
    assert (entry["state"], entry["command"]) == ("owed", "./admin.sh 001") and entry["at"]
    assert entry["steps"] == ["./admin.sh 001", "./b"] and entry["deploy_command"] == ran
    assert (entry["exit"], entry["tail"]) == (3, tail)


def test_a_failed_deploy_never_runs_twice(tmp_path, capsys, monkeypatch) -> None:
    """R5: a close that stops before its worktree goes leaves the deploy `pending`; the rerun runs
    it once, a failure is reported with its line, and no later close runs it again."""
    root = _repo(tmp_path, _script(tmp_path, "echo it broke >&2\nexit 4\n"))
    tree, branch = _shipped(root)
    code, out = _close(tree, capsys, monkeypatch)
    assert code == 3 and _log(tmp_path) == [] and _record(root)[branch]["state"] == "pending"
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0, out
    assert out["deploy"] == {
        "state": "failed", "exit": 4, "line": "it broke",
        "tail": {"stdout": [], "stderr": ["it broke"]},
        "deploy_command": f'sh "{tmp_path}/deploy.sh" 001',
    }  # fmt: skip
    assert len(_log(tmp_path)) == 1
    entry = _record(root)[branch]
    assert (entry["state"], entry["exit"], entry["line"]) == ("failed", 4, "it broke")
    code, out = _close(root, capsys, monkeypatch)
    assert code == 1 and len(_log(tmp_path)) == 1


def test_a_hung_deploy_times_out_and_the_close_stands(tmp_path, capsys, monkeypatch) -> None:
    """448 R5; 463 R5: a timeout is `failed` with no exit, and keeps what it said before the
    kill."""
    root = _repo(tmp_path, _script(tmp_path, "echo migrating the drafts\nsleep 5\n"))
    _, branch = _shipped(root)
    monkeypatch.setattr(sdlc.closing, "DEPLOY_TIMEOUT", 1)
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0
    deploy = out["deploy"]
    assert (deploy["state"], deploy["exit"], deploy["line"]) == (
        "failed", None, "timed out after 1s"
    )  # fmt: skip
    assert "migrating the drafts" in deploy["tail"]["stdout"], deploy
    assert _record(root)[branch]["state"] == "failed"


@pytest.mark.portable
def test_a_deploy_that_cannot_start_keeps_an_empty_tail(tmp_path, monkeypatch) -> None:
    """463 R5: a command that can't start is `failed` with no exit and empty tail lists."""

    def refused(*args, **kwargs):
        raise OSError("no such shell")

    monkeypatch.setattr(sdlc.closing.subprocess, "run", refused)
    got = sdlc.closing._run_deploy(tmp_path, "./deploy.sh 1")
    assert got == {
        "state": "failed", "exit": None, "line": "didn't run: no such shell",
        "tail": {"stdout": [], "stderr": []},
    }  # fmt: skip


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
    assert out["deploy"] == {
        "state": "owed",
        "command": ran,
        "steps": [ran],
        "why": "the push was refused",
        "deploy_command": ran,
    }
    assert _log(tmp_path) == [] and _record(root)[branch]["state"] == "owed"
    entry = _record(root)[branch]
    assert (entry["steps"], entry["deploy_command"]) == ([ran], ran)


def _owe(root: Path, change: str, entry: dict | None) -> None:
    with sdlc.closing._main_lock(root):
        assert sdlc._write_deploy_record(root, change, entry) is None


@pytest.mark.parametrize("entry", [None, {"state": "failed", "exit": 4, "line": "x", "at": "t"}])
def test_a_rerun_with_no_pending_deploy_reports_it_and_runs_nothing(
    tmp_path, capsys, monkeypatch, entry
) -> None:
    """452 R14 (nit 2026-12-18-23): a close that stopped before its deploy left it `pending`; with
    that entry since removed or marked failed, the rerun reports `ran: false` with why, and runs
    nothing."""
    root = _repo(tmp_path, _script(tmp_path, ""))
    tree, branch = _shipped(root)
    code, out = _close(tree, capsys, monkeypatch)
    assert code == 3 and _record(root)[branch]["state"] == "pending", out
    _owe(root, branch, entry)
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0, out
    assert out["deploy"] == {
        "command": f'sh "{tmp_path}/deploy.sh" 001',
        "ran": False,
        "why": "its record holds no pending deploy",
    }
    assert "deploy" not in out["done"] and _log(tmp_path) == []


def test_a_dropped_change_runs_no_deploy_and_is_never_refused(
    tmp_path, capsys, monkeypatch
) -> None:
    """R7: nothing of a drop lands, so nothing deploys, and another change's open deploy doesn't
    hold it."""
    root = _repo(tmp_path, _script(tmp_path, ""))
    _owe(root, "009-other", {"state": "owed", "command": "./admin.sh 9", "at": "t"})
    tree, branch = _opened(root, "thing")
    intent = tree / ".sdlc" / "work" / branch / "intent.md"
    intent.write_text(
        intent.read_text().replace("stage: plan\n", "stage: dropped\n", 1) + "\n## Dropped\n\nNo.\n"
    )
    assert sdlc.cmd_drop(tree, None) == 0
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0 and out["refusals"] == [] and "deploy" not in out, out
    assert _log(tmp_path) == [] and list(_record(root)) == ["009-other"]


@pytest.mark.parametrize(
    ("entry", "said"),
    [
        ({"state": "owed", "command": "./admin.sh 9"}, "./admin.sh 9"),
        ({"state": "failed", "exit": 2, "line": "it broke"}, "it broke"),
        (
            {"state": "pending", "command": "make deploy 9"},
            "its close stopped before its deploy ran",
        ),
    ],
)
def test_close_refuses_while_another_deploy_is_open(
    tmp_path, capsys, monkeypatch, entry, said
) -> None:
    """R9: named in `--check` and in the close, with what to do and `sdlc.py deployed`, before
    anything is written."""
    root = _repo(tmp_path, _script(tmp_path, ""))
    _owe(root, "009-other", {**entry, "at": "t"})
    _shipped(root)
    tip = _git(root, "rev-parse", "main")
    for check in (True, False):
        code, out = _close(root, capsys, monkeypatch, check_only=check)
        assert code == 1, out
        [why] = [r for r in out["refusals"] if "009-other" in r]
        assert said in why and "sdlc.py deployed 009" in why
    assert _git(root, "rev-parse", "main") == tip and _log(tmp_path) == []


@pytest.mark.portable
def test_one_owed_line_says_what_it_said() -> None:
    """463 R2: one marker's entry reads word for word as before, its steps its one command."""
    entry = sdlc.closing.deploy_outcome(0, "SDLC-OWED: ./admin.sh 9\n", "")
    assert entry["steps"] == ["./admin.sh 9"] and entry["command"] == "./admin.sh 9"
    assert sdlc.deploy_line("009-other", entry) == (
        "009-other's deploy is owed: run ./admin.sh 9, then sdlc.py deployed 009"
    )


@pytest.mark.portable
def test_several_owed_steps_are_said_in_order() -> None:
    """463 R8: two or more steps are each named, in order, then `deployed`, then the landing
    only when a train names the change."""
    entry = {"state": "owed", "steps": ["./a 9", "./b"], "command": "./a 9", "why": "x"}
    said = (
        "009-other's deploy is owed (x): your steps, in order: 1. ./a 9; 2. ./b; "
        "then sdlc.py deployed 009"
    )
    assert sdlc.deploy_line("009-other", entry) == said
    assert sdlc.deploy_line("009-other", entry, train=True) == said + ", then /sdlc-factory:land"


def test_a_deploy_record_from_before_still_reads(tmp_path, capsys, monkeypatch) -> None:
    """463 R7: an entry written before steps, exit, tail and the deploy command were kept reads
    with its command as its one step, in the sentence, `deploys_of()` and close's refusal."""
    root = _repo(tmp_path, _script(tmp_path, ""))
    old = {"state": "owed", "command": "./admin.sh 9", "at": "t"}
    _owe(root, "009-other", old)
    assert sdlc.deploy_steps(old) == ["./admin.sh 9"]
    assert sdlc.deploy_steps({"state": "owed", "steps": [], "command": "./c"}) == ["./c"]
    assert sdlc.deploy_steps({"state": "owed", "steps": [3], "command": "./c"}) == ["./c"]
    assert sdlc.deploy_steps({"state": "failed", "exit": 1, "line": "x"}) == []
    assert sdlc.deploy_steps({"state": "pending", "command": "./d"}) == []
    said = "009-other's deploy is owed: run ./admin.sh 9, then sdlc.py deployed 009"
    assert sdlc.deploy_line("009-other", old) == said
    [d] = sdlc.deploys_of(root)
    assert (d["steps"], d["deploy_command"], d["train"], d["said"]) == (
        ["./admin.sh 9"], None, False, said
    )  # fmt: skip
    for state in ({"state": "failed", "at": "t"}, {"state": "pending", "at": "t"}):
        _owe(root, "010-more", state)
        assert all(isinstance(d["said"], str) for d in sdlc.deploys_of(root))
    _owe(root, "010-more", None)
    _shipped(root)
    code, out = _close(root, capsys, monkeypatch, check_only=True)
    assert code == 1 and f"{said}; no other change closes until then" in out["refusals"], out


def test_the_merge_checks_again_under_the_lock(tmp_path, capsys, monkeypatch) -> None:
    """R9: a deploy recorded between the check and the lock still stops the merge."""
    root = _repo(tmp_path, _script(tmp_path, ""))
    _shipped(root)
    tip = _git(root, "rev-parse", "main")
    preview = sdlc.closing._close_preview

    def racing(c) -> None:
        preview(c)
        _owe(root, "009-other", {"state": "owed", "command": "./admin.sh 9", "at": "t"})

    monkeypatch.setattr(sdlc.closing, "_close_preview", racing)
    code, out = _close(root, capsys, monkeypatch)
    assert code == 1 and any("sdlc.py deployed 009" in r for r in out["refusals"]), out
    assert _git(root, "rev-parse", "main") == tip and _log(tmp_path) == []


def test_deployed_removes_the_entry_and_refuses_none(tmp_path, capsys, monkeypatch) -> None:
    """R10: `deployed <NNN>` removes that change's entry, matched as a person types it; with none
    it refuses and writes nothing. It writes, so it is in neither read-only list."""
    root = _repo(tmp_path, "")
    _owe(root, "009-other", {"state": "owed", "command": "./admin.sh 9", "at": "t"})
    _owe(root, "010-more", {"state": "failed", "exit": 1, "line": "x", "at": "t"})
    monkeypatch.chdir(root)
    capsys.readouterr()
    assert sdlc.cmd_deployed(root, "9") == 0
    assert json.loads(capsys.readouterr().out)["removed"] == "009-other"
    assert list(_record(root)) == ["010-more"]
    before = (sdlc.git_common_dir(root) / sdlc.DEPLOY_RECORD).read_bytes()
    assert sdlc.cmd_deployed(root, "009") == 1
    assert json.loads(capsys.readouterr().out)["refusals"]
    assert (sdlc.git_common_dir(root) / sdlc.DEPLOY_RECORD).read_bytes() == before
    assert "deployed" in sdlc.COMMANDS
    assert "deployed" not in sdlc.READ_ONLY
    assert not any(" deployed " in rule for rule in sdlc.ALLOW_RULES)
