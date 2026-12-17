"""`sdlc.py harness` (431): a record of what this Claude Code install offers, written to
`.sdlc/reports/harness-<date>.json` and never committed, and the paid probe it runs only with
`--probe`. Every `claude` here is a stand-in on `PATH`, which records its argv and cwd and prints
a recorded `--help` and init event, so no test reaches a model.
"""

from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = Path(__file__).resolve().parent / "fixtures"
HELP = FIXTURES / "harness-help.txt"
INIT = FIXTURES / "harness-init.jsonl"


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_harness", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()

# A `claude` that answers `--version`, `--help`, `plugin list --json` and `-p` from the files its
# environment names, and appends each call's argv and cwd to a log.
FAKE = """\
#!{python}
import json, os, sys
args = sys.argv[1:]
with open(os.environ["FAKE_LOG"], "a", encoding="utf-8") as log:
    log.write(json.dumps({{"argv": args, "cwd": os.getcwd()}}) + "\\n")
def show(key):
    with open(os.environ[key], encoding="utf-8") as f:
        sys.stdout.write(f.read())
if args == ["--version"]:
    print(os.environ.get("FAKE_VERSION", "2.1.351 (Claude Code)"))
elif args == ["--help"]:
    show("FAKE_HELP")
elif args[:3] == ["plugin", "list", "--json"]:
    show("FAKE_ROWS")
elif "-p" in args:
    print(json.dumps({{"type": "system", "subtype": "hook_started"}}))
    show("FAKE_INIT")
    print(json.dumps({{"type": "result", "subtype": "success"}}))
else:
    sys.exit(2)
"""

ROWS = [
    {"id": "sdlc@sdlc", "version": "1.40.0", "scope": "user", "enabled": True,
     "installPath": "/tmp/zebra-install/sdlc", "projectPath": "/tmp/zebra-project"},
    {"id": "zebra-notes@zebra-market", "version": "0.1.0", "scope": "project", "enabled": False,
     "installPath": "/tmp/zebra-install/notes", "projectPath": "/tmp/zebra-project"},
]  # fmt: skip


def _git(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    ).stdout.strip()


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    (root / "README.md").write_text("a repo\n", encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "-c", "user.name=t", "-c", "user.email=t@e", "commit", "-q", "-m", "init")
    return root


@pytest.fixture
def claude(tmp_path: Path, monkeypatch) -> dict:
    """The stand-in, first on `PATH`, with a scratch home and Claude config dir."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    fake = bin_dir / "claude"
    fake.write_text(FAKE.format(python=sys.executable), encoding="utf-8", newline="\n")
    fake.chmod(0o755)
    rows, log = tmp_path / "rows.json", tmp_path / "claude.log"
    rows.write_text(json.dumps(ROWS), encoding="utf-8", newline="\n")
    home = tmp_path / "zebra-home"
    config = home / ".claude"
    config.mkdir(parents=True)
    monkeypatch.setenv("FAKE_LOG", str(log))
    monkeypatch.setenv("FAKE_HELP", str(HELP))
    monkeypatch.setenv("FAKE_ROWS", str(rows))
    monkeypatch.setenv("FAKE_INIT", str(INIT))
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(config))
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    return {"log": log, "home": home, "config": config, "rows": rows}


def _calls(log: Path) -> list[dict]:
    if not log.is_file():
        return []
    return [json.loads(ln) for ln in log.read_text(encoding="utf-8").splitlines()]


def _snapshot(root: Path) -> dict:
    path = root / ".sdlc" / "reports" / f"harness-{date.today().isoformat()}.json"
    return json.loads(path.read_text(encoding="utf-8"))


def test_harness_records_version_commands_flags_and_plugins(repo: Path, claude: dict) -> None:
    """R1: the version, the subcommands under `Commands:`, the long flags under `Options:`, each
    plugin row cut to four keys, `session: null`, and a `why`."""
    assert sdlc.retro.cmd_harness(repo, probe=False) == 0
    snap = _snapshot(repo)
    assert set(snap) == {"schema", "taken", "claude", "cli", "flags", "plugins", "session", "why"}
    assert (snap["schema"], snap["taken"], snap["claude"]) == (1, date.today().isoformat(),
                                                                "2.1.351")  # fmt: skip
    assert {"mcp", "plugin", "update", "agents", "ultrareview"} <= set(snap["cli"])
    assert "plugins" not in snap["cli"] and "upgrade" not in snap["cli"]
    assert {"--worktree", "--print", "--allowed-tools", "--allowedTools", "--help"} <= set(
        snap["flags"]
    )
    assert all(f.startswith("--") for f in snap["flags"]), snap["flags"]
    assert snap["plugins"] == [
        {"name": "sdlc", "marketplace": "sdlc", "version": "1.40.0", "enabled": True},
        {"name": "zebra-notes", "marketplace": "zebra-market", "version": "0.1.0",
         "enabled": False},
    ]  # fmt: skip
    assert snap["session"] is None and snap["why"] == {}


def test_a_part_harness_cant_read_is_null_with_its_reason(
    repo: Path, claude: dict, tmp_path: Path, monkeypatch
) -> None:
    """R2: a `--help` without its blocks gives `cli` and `flags` null, never `[]`, with each
    part's reason; a version that won't read is null too."""
    bare = tmp_path / "bare-help.txt"
    bare.write_text("Usage: claude [options]\n\nNothing else.\n", encoding="utf-8")
    monkeypatch.setenv("FAKE_HELP", str(bare))
    monkeypatch.setenv("FAKE_VERSION", "a version of some kind")
    assert sdlc.retro.cmd_harness(repo, probe=False) == 0
    snap = _snapshot(repo)
    assert (snap["claude"], snap["cli"], snap["flags"]) == (None, None, None)
    assert "Commands" in snap["why"]["cli"] and "Options" in snap["why"]["flags"]
    assert snap["why"]["claude"]


def test_harness_without_claude_writes_nothing(repo: Path, monkeypatch, capsys) -> None:
    """R2: with no `claude` on `PATH`, exit 1 with the reason and no file."""
    monkeypatch.setattr(sdlc.shutil, "which", lambda name, *a, **kw: None)
    assert sdlc.retro.cmd_harness(repo, probe=False) == 1
    assert "no claude on PATH" in capsys.readouterr().out
    assert not (repo / ".sdlc" / "reports").exists()


def test_harness_runs_no_session_without_probe(repo: Path, claude: dict) -> None:
    """R3: a bare run never starts a session."""
    assert sdlc.retro.cmd_harness(repo, probe=False) == 0
    calls = _calls(claude["log"])
    assert calls, "the stand-in ran"
    assert not [c for c in calls if {"-p", "--print"} & set(c["argv"])], calls


def test_the_probe_keeps_only_built_ins(repo: Path, claude: dict) -> None:
    """R4: one `claude -p` call, from an empty scratch directory, with the stream flags; its init
    event's built-ins kept, without a plugin's (`:`), a connector's (`mcp__`) or a user-level
    name, and `commands` the slash commands and skills together."""
    skill = claude["config"] / "skills" / "probe"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("---\nname: probe\n---\n", encoding="utf-8")
    (claude["config"] / "agents").mkdir()
    (claude["config"] / "agents" / "web-fetch.md").write_text("x\n", encoding="utf-8")
    assert sdlc.retro.cmd_harness(repo, probe=True) == 0
    [probe] = [c for c in _calls(claude["log"]) if "-p" in c["argv"]]
    for flag in ("--output-format", "stream-json", "--verbose", "--max-turns", "1",
                 "--strict-mcp-config"):  # fmt: skip
        assert flag in probe["argv"], flag
    assert Path(probe["cwd"]).resolve() != repo.resolve()
    assert not Path(probe["cwd"]).exists(), "its scratch directory is gone"
    session = _snapshot(repo)["session"]
    assert set(session) == {"probed", "tools", "commands", "agents"}
    assert session["probed"] == date.today().isoformat()
    assert {"Bash", "Workflow", "EnterWorktree"} <= set(session["tools"])
    assert {"code-review", "security-review", "simplify", "schedule", "compact"} <= set(
        session["commands"]
    )
    assert session["agents"] == ["Explore", "Plan", "claude", "general-purpose",
                                 "statusline-setup"]  # fmt: skip
    every = [*session["tools"], *session["commands"], *session["agents"]]
    assert not [n for n in every if ":" in n or n.startswith(("mcp__", "/"))], every
    assert "probe" not in session["commands"]
    assert len(session["commands"]) == len(set(session["commands"]))


def test_a_key_the_init_event_lacks_is_null_with_its_reason(
    repo: Path, claude: dict, tmp_path: Path, monkeypatch
) -> None:
    """R4: an init event without `agents` gives `agents: null`, with why."""
    event = json.loads(INIT.read_text(encoding="utf-8"))
    del event["agents"]
    short = tmp_path / "short-init.jsonl"
    short.write_text(json.dumps(event) + "\n", encoding="utf-8")
    monkeypatch.setenv("FAKE_INIT", str(short))
    assert sdlc.retro.cmd_harness(repo, probe=True) == 0
    snap = _snapshot(repo)
    assert snap["session"]["agents"] is None and snap["why"]["agents"]
    assert snap["session"]["tools"]


def test_the_snapshot_holds_no_path_or_account_detail(repo: Path, claude: dict) -> None:
    """R5: nothing of the scratch home, the session's id, its `cwd`, its MCP server or a plugin
    row's paths reaches the file."""
    assert sdlc.retro.cmd_harness(repo, probe=True) == 0
    path = repo / ".sdlc" / "reports" / f"harness-{date.today().isoformat()}.json"
    text = path.read_text(encoding="utf-8")
    event = json.loads(INIT.read_text(encoding="utf-8"))
    for leak in (str(claude["home"]), "zebra-home", event["session_id"], event["cwd"],
                 event["uuid"], "example-connector", "zebra-install", "zebra-project",
                 event["model"], str(repo)):  # fmt: skip
        assert leak not in text, leak


def test_a_bare_rerun_keeps_the_days_probe(repo: Path, claude: dict) -> None:
    """R6: one file a day; a free rerun keeps the paid probe's `session`."""
    assert sdlc.retro.cmd_harness(repo, probe=True) == 0
    session = _snapshot(repo)["session"]
    assert session
    assert sdlc.retro.cmd_harness(repo, probe=False) == 0
    assert _snapshot(repo)["session"] == session
    assert len(list((repo / ".sdlc" / "reports").glob("harness-*.json"))) == 1


def test_the_snapshot_leaves_the_checkout_clean(repo: Path, claude: dict) -> None:
    """R7: the snapshot is under `.sdlc/reports/`, which ignores itself."""
    assert sdlc.retro.cmd_harness(repo, probe=False) == 0
    assert _git(repo, "status", "--porcelain") == ""
    assert (repo / ".sdlc" / "reports" / ".gitignore").read_text(encoding="utf-8") == "*\n"


@pytest.mark.portable
def test_the_help_reader_takes_two_space_rows_only() -> None:
    """R1: Commander's rows: a command's first alias, every long flag on a flag's own row, never a
    wrapped description's."""
    cli, flags, why = sdlc.retro.help_parts(HELP.read_text(encoding="utf-8"))
    assert why == {}
    assert "stop" in cli and "kill" not in cli and "update" in cli
    assert "--debug" in flags and "--continue" in flags and "--bare" in flags
    wrapped = sdlc.retro.help_parts("Options:\n  --one   a flag\n      --two in its text\n\n"
                                    "Commands:\n  go|went [x]   runs\n")  # fmt: skip
    assert wrapped == (["go"], ["--one"], {})


@pytest.mark.portable
def test_the_snapshot_diff_reads_files_alone(tmp_path: Path) -> None:
    """R9, R19: the pure reader on a plain folder, no git: the two newest snapshots compared, a
    kind null on one side unmeasured, an unreadable file a problem, overlaps unmeasured outside
    the plugin's own repo."""
    reports = tmp_path / ".sdlc" / "reports"
    reports.mkdir(parents=True)

    def snap(day: str, **parts) -> None:
        record = {"schema": 1, "taken": day, "claude": "2.1.1", "cli": ["mcp"], "flags": None,
                  "plugins": [], "session": None, "why": {}, **parts}  # fmt: skip
        (reports / f"harness-{day}.json").write_text(json.dumps(record), encoding="utf-8",
                                                     newline="\n")  # fmt: skip

    snap("2026-11-01")
    snap("2026-12-01", claude="2.1.2", cli=["mcp", "plugin"], flags=["--bg"])
    (reports / "harness-2026-12-02.json").write_text("{", encoding="utf-8", newline="\n")
    h, problems = sdlc.retro.harness_figures(tmp_path)
    assert (h["newest"], h["before"], h["claude"]) == ("2026-12-01", "2026-11-01",
                                                      {"from": "2.1.1", "to": "2.1.2"})  # fmt: skip
    assert h["appeared"] == {"cli": ["plugin"]} and h["disappeared"] == {"cli": []}
    assert h["unmeasured"] == ["flags", "tools", "commands", "agents"]
    assert h["overlaps"]["state"] == "unmeasured"
    assert len(problems) == 1 and "harness-2026-12-02.json" in problems[0]


@pytest.mark.portable
def test_harness_is_registered_and_never_read_only() -> None:
    """R8: a command the person runs, in neither `READ_ONLY` nor `ALLOW_RULES`."""
    assert "harness" in sdlc.COMMANDS
    assert "harness" not in sdlc.READ_ONLY
    assert not [r for r in sdlc.ALLOW_RULES if " harness " in r]
