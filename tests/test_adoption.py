"""A repo adopts the plugin unedited.

The mechanism/policy split works only if any repo can adopt the plugin without editing it. So this
one runs the script the way the skills do, `uv run --script`, in a scratch repo with nothing but a
README and a `.gitignore` for the worktrees: no `.sdlc/`, no `work/`, no virtualenv, no tools of
its own. A change goes the whole way from `new` to `close`, and the main checkout is never written
until close lands it.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import intents
import pytest
import test_pull_request as pr
from uv_run import uv_script as _uv

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "sdlc.py"
GIT_ID = {
    "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@t",
    "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@t",
}

pytestmark = [
    pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do"),
    pytest.mark.portable,
]


def _run(cwd: Path, *args: str, path: str | None = None) -> subprocess.CompletedProcess:
    # VIRTUAL_ENV is dropped so uv builds the script's own environment rather than reusing the one
    # these tests run in, which would hide a missing dependency in the script's metadata.
    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"} | GIT_ID
    if path is not None:
        env["PATH"] = path
    return _uv(SCRIPT, cwd, args, env)


def _git(cwd: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(cwd), *args],
        capture_output=True,
        encoding="utf-8",
        check=True,
        env=os.environ | GIT_ID,
    )
    return out.stdout.strip()


def _track(root: Path, remote: Path, trunk: str) -> None:
    """Give `root` an origin holding `trunk`, with `origin/HEAD` naming it, as a clone has."""
    _git(root, "remote", "add", "origin", str(remote))
    _git(root, "push", "-q", "origin", trunk)
    _git(root, "remote", "set-head", "origin", trunk)


# A host whose only branch is `master` gets there with no config: `origin/HEAD` names it.
TRUNKS = pytest.mark.parametrize("trunk", ["main", "master"])


def _land(root: Path, number: str, slug: str, rel: str) -> None:
    """A change run from `new` to `close` through the script, its folder asserted under `rel`."""
    made = _run(root, "new", slug, "--tier", "1", "--worktree")
    assert made.returncode == 0, made.stderr
    tree = root / ".claude" / "worktrees" / f"{number}-{slug}"
    intent = tree / rel / f"{number}-{slug}" / "intent.md"
    assert intent.is_file(), made.stdout
    intent.write_text(
        intents.written(intent.read_text(encoding="utf-8")).replace(
            "impact:\n", "impact: none\n", 1
        ),
        encoding="utf-8",
        newline="\n",
    )
    (tree / f"{slug}.txt").write_text("the change itself\n", encoding="utf-8", newline="\n")
    assert _run(tree, "ship", number, "--add", f"{slug}.txt").returncode == 0
    _git(tree, "commit", "-q", "-m", f"ship {number}")
    closed = _run(root, "close", number)
    assert closed.returncode == 0, closed.stdout + closed.stderr


@pytest.mark.skipif(os.name == "nt", reason="the fake gh is a shebang script, as test_archive's")
@pytest.mark.real_gh
def test_a_change_closing_an_issue_lands_with_its_closes_line(tmp_path: Path, gh) -> None:
    """Nit 2026-10-26-3: a change whose intent closes an issue someone filed, run from `new` to
    `close` through `uv run --script` against GitHub (the fake `gh` on PATH), lands with that
    issue's `Closes #N` on the `Close` commit and its own issue labelled `landed`."""
    state = Path(os.environ["FAKE_GH_STATE"])
    filed = {
        "number": 7,
        "title": "Reopen a draft",
        "url": "https://github.com/o/r/issues/7",
        "state": "OPEN",
        "labels": [],
        "body": "I can't get a draft back.",
        "comments": [],
        "reason": None,
        "assignees": [],
        "blockedBy": [],
        "author": "ana",
        "parent": None,
    }
    state.write_text(json.dumps({"issues": [filed], "calls": []}), encoding="utf-8")
    root = tmp_path / "tracked"
    (root / ".sdlc").mkdir(parents=True)
    # Close's push is on by default with GitHub; off here, so nothing reaches the network.
    (root / ".sdlc" / "config.toml").write_text(
        '[archive]\ntarget = "github"\n\n[git]\npush = []\n', encoding="utf-8"
    )
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    _git(root, "remote", "add", "origin", "https://github.com/o/r.git")

    made = _run(root, "new", "reopen", "--tier", "1", "--title", "Reopen a draft", "--worktree")
    assert made.returncode == 0, made.stdout + made.stderr
    tree = root / ".claude" / "worktrees" / "008-reopen"
    intent = tree / ".sdlc" / "work" / "008-reopen" / "intent.md"
    text = intents.written(intent.read_text(encoding="utf-8")).replace(
        "impact:\n", "impact: none\n", 1
    )
    intent.write_text(text.replace("depends_on:\n", "depends_on:\ncloses: [7]\n", 1),
                      encoding="utf-8")  # fmt: skip
    assert _run(tree, "ship", "008").returncode == 0
    _git(tree, "commit", "-q", "-m", "ship 008")
    closed = _run(root, "close", "008")
    assert closed.returncode == 0, closed.stdout + closed.stderr
    body = _git(root, "log", "-1", "--format=%b", "main")
    assert "\nCloses #8\nCloses #7\n" in body, body
    own = next(i for i in gh()["issues"] if i["number"] == 8)
    assert "landed" in {label["name"] for label in own["labels"]}


def test_a_repo_moved_off_the_old_folder_numbers_on_from_its_history(tmp_path: Path) -> None:
    """A repo that closed changes under the old `work/` and moved it by hand: the change folder is
    `.sdlc/work/`, and the next change is numbered on from the `Close` history keeps."""
    root = tmp_path / "old"
    (root / "work").mkdir(parents=True)
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    (root / "work" / "inbox.md").write_text("# Inbox\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    _git(root, "commit", "-q", "--allow-empty", "-m", "Close 001-before-the-move")
    (root / ".sdlc").mkdir()
    _git(root, "mv", "work", ".sdlc/work")
    _git(root, "commit", "-q", "-m", "Move work to .sdlc/work")

    assert json.loads(_run(root, "config").stdout)["work"]["rel"] == ".sdlc/work"
    _land(root, "002", "after-the-move", ".sdlc/work")
    subjects = _git(root, "log", "--format=%s").splitlines()
    assert subjects[0] == "Close 002-after-the-move"
    assert _run(root, "next").stdout.strip() == "003"


@TRUNKS
def test_a_bare_repo_runs_a_change_from_new_to_close(tmp_path: Path, trunk: str) -> None:
    root = tmp_path / "bare"
    root.mkdir()
    (root / "README.md").write_text("a repo with nothing set up\n", encoding="utf-8")
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", trunk)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    if trunk != "main":
        _git(tmp_path, "init", "-q", "--bare", "-b", trunk, str(tmp_path / "remote.git"))
        _track(root, tmp_path / "remote.git", trunk)

    cfg = _run(root, "config")
    assert cfg.returncode == 0, cfg.stderr
    out = json.loads(cfg.stdout)
    assert out["config_file"] is None
    commands = dict(out["commands"])
    assert commands.pop("close_cleanup_runs") is False, "the one switch, off"
    assert commands.pop("land_deploy_handover") == [], "516 R1: no handover codes"
    assert all(v is None for v in commands.values())
    assert out["docs"]["review"]["source"] == "plugin"
    assert out["work"] == {
        "dir": str(root / ".sdlc" / "work"),
        "rel": ".sdlc/work",
        "ignored": False,
        "ignores": [],
        "register": str(root / ".sdlc" / "work" / "inbox.md"),
        "notes": str(root / ".sdlc" / "reports" / "notes"),
        "edits": str(root / ".sdlc" / "reports" / "register"),
    }
    assert out["git"] == {"base": trunk, "base_source": "detected", "attribution": None,
                          "push": [], "nudge_after_changes": 1}  # fmt: skip

    def main_checkout() -> tuple[str, list[str]]:
        return _git(root, "status", "--porcelain"), sorted(
            p.name for p in root.rglob(".sdlc/work/*")
        )

    before = main_checkout()
    made = _run(root, "new", "first-change", "--tier", "1", "--worktree")
    assert made.returncode == 0, made.stderr
    assert "(plugin template)" in made.stdout
    tree = root / ".claude" / "worktrees" / "001-first-change"
    intent = tree / ".sdlc" / "work" / "001-first-change" / "intent.md"
    assert intent.is_file()

    # From the worktree, `config` points the skills at the worktree's own work/.
    assert json.loads(_run(tree, "config").stdout)["work"]["dir"] == str(tree / ".sdlc" / "work")

    # What /sdlc:intent and /sdlc:ship would have written: the prose, and the approved impact.
    intent.write_text(
        intents.written(intent.read_text(encoding="utf-8")).replace(
            "impact:\n", "impact: none\n", 1
        ),
        encoding="utf-8",
    )
    (tree / "feature.txt").write_text("the change itself\n", encoding="utf-8")

    status = _run(tree, "status")
    assert status.returncode == 0 and "001" in status.stdout, status.stderr
    vet = _run(tree, "vet", "--strict")
    assert vet.returncode == 0, vet.stdout + vet.stderr

    # Ship's one lookup, and its question, in a repo with no tracker and no inbox.
    pre = _run(tree, "preflight", "001")
    assert pre.returncode == 0, pre.stdout + pre.stderr
    found = json.loads(pre.stdout)
    assert {"undone", "nits", "closes", "checks", "context"} <= found.keys()
    asked = _run(tree, "preflight", "001", "--question")
    assert asked.returncode == 0 and asked.stdout.startswith("Commit this"), asked.stderr

    shipped = _run(tree, "ship", "001", "--add", "feature.txt")
    assert shipped.returncode == 0, shipped.stderr
    # One commit carries the code, the change's folder and the counter `new` wrote beside it,
    # every one of them staged by `ship` itself.
    staged = set(_git(tree, "diff", "--cached", "--name-only").splitlines())
    assert {"feature.txt", ".sdlc/work/001-first-change/intent.md", ".sdlc/last-id"} <= staged, (
        staged
    )
    _git(tree, "commit", "-q", "-m", "ship 001")
    tip = _git(tree, "rev-parse", "HEAD")
    assert "001" in _run(root, "status").stdout, "the main checkout sees the worktree's change"
    assert main_checkout()[0] == before[0], "new and ship never wrote the main checkout"
    assert not (root / ".sdlc" / "work").exists()

    closed = _run(root, "close", "001")
    assert closed.returncode == 0, closed.stdout + closed.stderr
    assert json.loads(closed.stdout)["done"] == [
        "merge", "verify", "measure", "remove folder", "remove worktree", "delete branch"
    ]  # fmt: skip
    assert _git(root, "rev-parse", f"{trunk}~1") == tip
    assert _git(root, "log", "-1", "--format=%s", trunk) == "Close 001-first-change"
    # No session ever ran in this scratch repo, so close records what history gives, and says so.
    # (HOME stays real: uv's cache lives there, and this repo's path matches no transcript folder.)
    body = _git(root, "log", "-1", "--format=%B", trunk)
    assert "Sdlc-Coverage: none: no transcripts for this repo" in body
    assert "Sdlc-Totals: elapsed=" in body and "Sdlc-Mode: manual" in body
    # 162: `new` wrote `opened:`, so close times the lead from git alone.
    assert re.search(r"^Sdlc-Lead: lead=\d+ ready_wait=\d+ source=git$", body, re.M), body
    # 170: no transcripts, so what ran underneath is the plugin's version alone.
    assert re.search(r"^Sdlc-Runtime: plugin=\d+\.\d+\.\d+$", body, re.M), body
    assert not tree.exists()
    assert "001-first-change" not in _git(root, "branch", "--list")
    assert not (root / ".sdlc" / "work" / "001-first-change").exists()
    assert "stage: shipped" in _git(root, "show", f"{tip}:.sdlc/work/001-first-change/intent.md")
    assert (root / ".sdlc" / "last-id").read_text(encoding="utf-8") == "001\n"
    assert _git(root, "status", "--porcelain") == ""
    nxt = _run(root, "next")
    assert nxt.stdout.strip() == "002", "the committed counter holds 001 with the folder gone"

    # A second change, dropped: what /sdlc:drop runs, then close records it without landing it.
    assert _run(root, "new", "second-try", "--tier", "1", "--worktree").returncode == 0
    tree = root / ".claude" / "worktrees" / "002-second-try"
    intent = tree / ".sdlc" / "work" / "002-second-try" / "intent.md"
    intent.write_text(
        intent.read_text(encoding="utf-8") + "\n## Dropped\n\nThe first change covered it.\n",
        encoding="utf-8",
    )
    dropped = _run(tree, "drop", "002")
    assert dropped.returncode == 0, dropped.stdout + dropped.stderr
    before = _git(root, "rev-parse", trunk)
    closed = _run(root, "close", "002")
    assert closed.returncode == 0, closed.stdout + closed.stderr
    assert json.loads(closed.stdout)["done"] == [
        "verify", "measure", "record", "remove worktree", "delete branch"
    ]  # fmt: skip
    assert _git(root, "log", "-1", "--format=%s", trunk) == "Drop 002-second-try"
    assert _git(root, "rev-parse", f"{trunk}^1") == before
    assert _git(root, "diff", "--name-only", f"{trunk}^1", trunk) == ".sdlc/last-id"
    assert not tree.exists() and not (root / ".sdlc" / "work" / "002-second-try").exists()
    assert _git(root, "status", "--porcelain") == ""
    assert _run(root, "next").stdout.strip() == "003", "a dropped change's number stays spent"


def _bare(tmp_path: Path) -> Path:
    root = tmp_path / "bare"
    root.mkdir()
    (root / "README.md").write_text("a repo with nothing set up\n", encoding="utf-8", newline="\n")
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def test_a_bare_repo_files_a_bug_and_closes_the_change_that_fixes_it(tmp_path: Path) -> None:
    """The fix cycle through the script alone: what /sdlc:bug, /sdlc:intent, /sdlc:ship and
    /sdlc:close run, from filing to the `Sdlc-Fixes:` line retro counts."""
    root = _bare(tmp_path)
    bug_id = _run(root, "next-entry").stdout.strip()
    edits = Path(json.loads(_run(root, "config").stdout)["work"]["edits"]) / f"{bug_id}.md"
    edits.parent.mkdir(parents=True)
    edits.write_text(
        f"## [{bug_id}] [bug] The report loses its last row\n\nIt does.\n\n"
        "Severity: high\nPaths: report.txt\n",
        encoding="utf-8",
        newline="\n",
    )
    filed = _run(root, "inbox-commit", "--from", str(edits))
    assert filed.returncode == 0, filed.stdout + filed.stderr
    assert not edits.exists() and _git(root, "status", "--porcelain") == ""
    assert bug_id in _run(root, "entries", bug_id).stdout
    assert _git(root, "log", "-1", "--format=%s") == f"File {bug_id}"
    assert "■ Bugs: 1 open (high 1)" in _run(root, "status").stdout

    assert _run(root, "new", "fix-report", "--tier", "1", "--worktree").returncode == 0
    tree = root / ".claude" / "worktrees" / "001-fix-report"
    intent = tree / ".sdlc" / "work" / "001-fix-report" / "intent.md"
    text = intents.written(intent.read_text(encoding="utf-8")).replace(
        "impact:\n", "impact: patch\n", 1
    )
    intent.write_text(
        text.replace("depends_on:\n", f"depends_on:\nfixes: [{bug_id}]\n", 1), encoding="utf-8"
    )
    (tree / "report.txt").write_text("every row\n", encoding="utf-8")
    vet = _run(tree, "vet", "--strict")
    assert vet.returncode == 0, vet.stdout + vet.stderr
    assert "■ Bugs" not in _run(tree, "status").stdout, "a bug being fixed isn't counted open"

    shipped = _run(tree, "ship", "001", "--add", "report.txt")
    assert shipped.returncode == 0, shipped.stderr
    assert f"close retires bug {bug_id}" in shipped.stdout
    assert ".sdlc/work/inbox.md" not in _git(tree, "diff", "--cached", "--name-only").splitlines()
    _git(tree, "commit", "-q", "-m", "ship 001")

    closed = _run(root, "close", "001")
    assert closed.returncode == 0, closed.stdout + closed.stderr
    body = _git(root, "log", "-1", "--format=%B")
    today = bug_id.rsplit("-", 1)[0]
    assert f"Sdlc-Fixes: {bug_id} severity=high reported={today} introduced_by=unknown" in body
    assert bug_id not in (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
    assert ".sdlc/work/inbox.md" in _git(root, "show", "--name-only", "--format=").splitlines()
    bugs = json.loads(_run(root, "retro").stdout)["bugs"]
    assert bugs["fixed"] == {"high": 1} and bugs["open"] == [] and bugs["unattributed"] == 1


@TRUNKS
def test_a_bare_repo_releases_and_publishes_what_it_closed(tmp_path: Path, trunk: str) -> None:
    """The release loop after the change loop: one change closed with `impact: minor`, then a
    release that reads it from history and a publish to a remote, here a bare repo on disk."""
    root = tmp_path / "bare"
    root.mkdir()
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    (root / "VERSION").write_text('version = "0.1.0"\n', encoding="utf-8")
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text(
        '[release]\nversion_files = ["VERSION"]\n', encoding="utf-8"
    )
    remote = tmp_path / "remote.git"
    _git(tmp_path, "init", "-q", "--bare", "-b", trunk, str(remote))
    _git(root, "init", "-q", "-b", trunk)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    _git(root, "tag", "-a", "v0.1.0", "-m", "v0.1.0")
    _track(root, remote, trunk)

    assert _run(root, "new", "first-change", "--worktree").returncode == 0
    tree = root / ".claude" / "worktrees" / "001-first-change"
    intent = tree / ".sdlc" / "work" / "001-first-change" / "intent.md"
    intent.write_text(
        intents.written(intent.read_text(encoding="utf-8")).replace(
            "impact:\n", "impact: minor\n", 1
        ),
        encoding="utf-8",
    )
    assert _run(tree, "ship", "001").returncode == 0
    _git(tree, "add", ".sdlc")
    _git(tree, "commit", "-q", "-m", "ship 001")
    assert _run(root, "close", "001").returncode == 0

    listed = json.loads(_run(root, "unreleased").stdout)
    assert [(c["id"], c["impact"]) for c in listed["changes"]] == [("001", "minor")]
    assert (listed["since"], listed["next"]) == ("v0.1.0", "0.2.0")
    released = _run(root, "release")
    assert released.returncode == 0, released.stdout + released.stderr
    assert (root / "VERSION").read_text(encoding="utf-8") == 'version = "0.2.0"\n'
    published = _run(root, "publish")
    assert published.returncode == 0, published.stdout + published.stderr
    assert json.loads(published.stdout)["done"] == [f"push {trunk}", "push tag"]
    assert _git(remote, "rev-parse", trunk) == _git(root, "rev-parse", trunk)
    assert _git(remote, "rev-parse", "v0.2.0^{commit}") == _git(root, "rev-parse", trunk)
    assert _git(root, "status", "--porcelain") == ""

    # The retro loop over both: it counts what closed and released, then records one commit,
    # which the next retrospective starts after.
    looked = json.loads(_run(root, "retro").stdout)
    assert looked["since"] is None
    assert [c["id"] for c in looked["changes"]] == ["001"]
    assert [r["tag"] for r in looked["releases"]] == ["v0.1.0", "v0.2.0"]
    (root / ".sdlc" / "DIRECTION.md").write_text("# Direction\n", encoding="utf-8")
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text("# Ideas\n", encoding="utf-8")
    recorded = _run(root, "retro-commit")
    assert recorded.returncode == 0, recorded.stdout + recorded.stderr
    assert _git(root, "log", "-1", "--format=%s").startswith("Retrospective ")
    again = json.loads(_run(root, "retro").stdout)
    assert again["since"]["sha"] == _git(root, "rev-parse", "--short", "HEAD")
    assert again["changes"] == [] and again["releases"] == []
    assert _git(root, "status", "--porcelain") == ""


def test_before_the_first_change_and_after_the_last_everything_answers(tmp_path: Path) -> None:
    """Close removes each change's folder, so a repo with nothing open is the usual state, not only
    a new one: `vet` has nothing to audit and passes, `status` says nothing is open, and `next`
    says the first change will be 001."""
    _git(tmp_path, "init", "-q", "-b", "main")
    vet = _run(tmp_path, "vet", "--strict")
    assert vet.returncode == 0, vet.stdout + vet.stderr
    assert _run(tmp_path, "status").returncode == 0
    nxt = _run(tmp_path, "next")
    assert nxt.returncode == 0 and nxt.stdout.strip() == "001"


@pytest.mark.skipif(
    os.name == "nt",
    reason="Git for Windows runs only from its own folder, not a git.exe linked alone",
)
def test_with_no_tracker_a_change_runs_where_gh_doesnt_exist(tmp_path: Path) -> None:
    """A tracker is optional: with `target = "none"` and no `gh` anywhere on PATH, a change still
    goes from `new` to `close`, and `sync` says there is nothing to sync. Git reads no global
    config here, as in every test (`conftest.py`): a person's `commit.gpgsign` would ask for a
    `gpg` this PATH leaves out."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for tool in ("git", "uv", "python3"):
        (bin_dir / tool).symlink_to(shutil.which(tool))
    path = str(bin_dir)
    root = tmp_path / "plain"
    (root / ".sdlc").mkdir(parents=True)
    (root / ".sdlc" / "config.toml").write_text('[archive]\ntarget = "none"\n', encoding="utf-8")
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")

    made = _run(root, "new", "plain", "--worktree", path=path)
    assert made.returncode == 0, made.stderr
    tree = root / ".claude" / "worktrees" / "001-plain"
    intent = tree / ".sdlc" / "work" / "001-plain" / "intent.md"
    intent.write_text(
        intents.written(intent.read_text(encoding="utf-8")).replace(
            "impact:\n", "impact: none\n", 1
        ),
        encoding="utf-8",
    )
    synced = _run(tree, "sync", path=path)
    assert synced.returncode == 0, synced.stderr
    assert json.loads(synced.stdout)["nothing to sync"] == "archive.target is none"
    assert _run(tree, "ship", "001", path=path).returncode == 0
    _git(tree, "add", ".sdlc")
    _git(tree, "commit", "-q", "-m", "ship 001")
    closed = _run(root, "close", "001", path=path)
    assert closed.returncode == 0, closed.stdout + closed.stderr
    assert json.loads(closed.stdout)["archive"]["kept_because"] == "archive.target is none"


@pytest.mark.skipif(os.name == "nt", reason="the fake python is a shebang script")
def test_a_host_command_finds_the_persons_python(tmp_path: Path) -> None:
    """332 R8: started as the skills start it, `uv run --script`, which puts its own environment's
    `bin` first on `PATH`, the script runs a host's check calling a bare `python` with the
    person's `PATH`: the person's `python` answers, never the plugin's."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    fake = bin_dir / "python"
    fake.write_text("#!/bin/sh\necho the-persons-python\n", encoding="utf-8", newline="\n")
    fake.chmod(0o755)
    root = tmp_path / "host"
    root.mkdir()
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    path = os.pathsep.join([str(bin_dir), os.environ["PATH"]])
    made = _run(root, "new", "check-python", "--tier", "1", "--worktree", path=path)
    assert made.returncode == 0, made.stderr
    folder = root / ".claude" / "worktrees" / "001-check-python" / ".sdlc" / "work"
    (folder / "001-check-python" / "checks.md").write_text(
        "# Checks\n\n> The change's checks.\n\n## A bare python is the person's\n\n"
        "Only a revert fails it.\n\n```sh\npython\n```\n",
        encoding="utf-8",
        newline="\n",
    )
    ran = _run(root, "accept", "001", path=path)
    out = json.loads(ran.stdout)
    assert out["checks"][0]["output"] == "the-persons-python", out


@pytest.mark.skipif(os.name == "nt", reason="the fake python and the hooks are shebang scripts")
def test_a_git_hook_finds_the_persons_python(tmp_path: Path) -> None:
    """333 R5: started as the skills start it, `uv run --script`, the script's own git calls fire
    the host's hooks with the person's `PATH`: a hook calling a bare `python` gets the person's,
    from `new`'s `worktree add` (`post-checkout`) and close's `Close` commit (`pre-commit`)."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    fake = bin_dir / "python"
    fake.write_text("#!/bin/sh\necho the-persons-python\n", encoding="utf-8", newline="\n")
    fake.chmod(0o755)
    log = tmp_path / "hooks.log"
    root = tmp_path / "host"
    root.mkdir()
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")

    def hook(name: str) -> None:
        made = root / ".git" / "hooks" / name
        made.write_text(
            f"#!/bin/sh\npython -c 'import sys; print(sys.prefix)' >> '{log}'\n",
            encoding="utf-8",
            newline="\n",
        )
        made.chmod(0o755)

    path = os.pathsep.join([str(bin_dir), os.environ["PATH"]])
    hook("post-checkout")
    made = _run(root, "new", "hooked", "--tier", "1", "--worktree", path=path)
    assert made.returncode == 0, made.stderr
    tree = root / ".claude" / "worktrees" / "001-hooked"
    intent = tree / ".sdlc" / "work" / "001-hooked" / "intent.md"
    intent.write_text(
        intents.written(intent.read_text(encoding="utf-8")).replace(
            "impact:\n", "impact: none\n", 1
        ),
        encoding="utf-8",
        newline="\n",
    )
    (tree / "hooked.txt").write_text("the change itself\n", encoding="utf-8", newline="\n")
    assert _run(tree, "ship", "001", "--add", "hooked.txt", path=path).returncode == 0
    _git(tree, "commit", "-q", "-m", "ship 001")
    hook("pre-commit")
    closed = _run(root, "close", "001", path=path)
    assert closed.returncode == 0, closed.stdout + closed.stderr
    lines = log.read_text(encoding="utf-8").splitlines()
    assert len(lines) >= 2 and set(lines) == {"the-persons-python"}, lines


# ---------------------------------------------------------------- the plugin closing its own

PLUGIN = Path(__file__).resolve().parents[1]
BLOCKED = '        lines.append(f"Sdlc-Blocked: {_word(dep)} minutes={_minutes(seconds)}")\n'


def _plugin_copy(dest: Path) -> Path:
    """The files the script reads from its plugin: manifest, scripts, templates, defaults, guide."""
    ignore = shutil.ignore_patterns("__pycache__")
    for name in (".claude-plugin", "scripts", "templates", "defaults", "guide"):
        shutil.copytree(PLUGIN / name, dest / name, ignore=ignore)
    return dest


def _probe(tree: Path, word: str) -> None:
    """Make the copy's `trailers()` end with a line saying which code wrote it."""
    metrics = tree / "scripts" / "metrics.py"
    text = metrics.read_text(encoding="utf-8")
    assert text.count(BLOCKED) == 1
    probe = f'    lines.append("Sdlc-Probe: {word}")\n'
    metrics.write_text(text.replace(BLOCKED, BLOCKED + probe), encoding="utf-8", newline="\n")


def _by(script: Path, cwd: Path, *args: str, ran: str | None = None, env: dict | None = None):
    """`_run` with a given copy of the script, and the handoff marker set or cleared."""
    dropped = ("VIRTUAL_ENV", "SDLC_CLOSE_RAN", "SDLC_OWN_SCRIPT")
    extra = env or {}
    env = {k: v for k, v in os.environ.items() if k not in dropped}
    env |= GIT_ID | ({"SDLC_CLOSE_RAN": ran} if ran else {}) | extra
    return _uv(script, cwd, args, env)


# No network, as a gate has when the machine's DNS is down: every request uv makes is refused at
# once, by a proxy on a port nothing listens on.
UNREACHABLE = {
    name: "http://127.0.0.1:9"
    for name in ("HTTPS_PROXY", "HTTP_PROXY", "ALL_PROXY", "https_proxy", "http_proxy", "all_proxy")
} | {"NO_PROXY": "", "no_proxy": "", "UV_HTTP_RETRIES": "0"}


def test_with_the_index_unreachable_a_copy_of_the_script_runs_from_uvs_cache(
    tmp_path: Path,
) -> None:
    """Seed 2026-11-19-46: a copy of the script at a new path has no environment of its own yet,
    so uv resolves its dependencies, asking the package index once its cached answers are some
    minutes old. With no network it builds one from the packages its cache already holds, and the
    test goes on to judge the code."""
    assert _run(tmp_path, "next").returncode == 0, "the cache holds the script's dependencies"
    script = _plugin_copy(tmp_path / "plugin") / "scripts" / "sdlc.py"
    ran = _by(script, tmp_path, "next", env=UNREACHABLE)
    assert ran.returncode == 0, ran.stderr
    assert ran.stdout.strip() == "001"


def test_with_the_index_unreachable_and_nothing_cached_the_test_skips_naming_the_network(
    tmp_path: Path,
) -> None:
    """With no network and a cache that lacks the dependencies, nothing about the code can be
    learnt: the test skips, and `pytest -rs` says the package index couldn't be reached."""
    script = _plugin_copy(tmp_path / "plugin") / "scripts" / "sdlc.py"
    empty = UNREACHABLE | {"UV_CACHE_DIR": str(tmp_path / "empty-cache")}
    with pytest.raises(pytest.skip.Exception, match="no network: the package index"):
        _by(script, tmp_path, "next", env=empty)


def _stand_in_uv(monkeypatch, *replies: tuple[int, str]) -> list[list[str]]:
    """`subprocess.run` as `uv_script()` calls it, replying with each `(exit, stderr)` in turn;
    the argv of every call, kept."""
    import uv_run

    calls: list[list[str]] = []

    def run(argv, **kwargs):
        calls.append(argv)
        code, err = replies[len(calls) - 1]
        return subprocess.CompletedProcess(argv, code, "001\n" if code == 0 else "", err)

    monkeypatch.setattr(uv_run.subprocess, "run", run)
    return calls


FETCH_FAILED = "error: Failed to fetch: `https://pypi.org/simple/python-frontmatter/`\n"


def test_an_unreached_index_runs_the_script_again_from_the_cache(tmp_path, monkeypatch) -> None:
    """Nit 2026-11-19-77: the fallback itself, which the cached test above can't fail unless uv's
    cached answers are stale. A refused fetch runs the script once more `--offline`, and that run
    is the result; a failure that isn't the index's runs it once."""
    calls = _stand_in_uv(monkeypatch, (2, FETCH_FAILED), (0, ""))
    ran = _uv(SCRIPT, tmp_path, ["next"], {})
    assert ran.returncode == 0 and len(calls) == 2
    assert "--offline" not in calls[0] and "--offline" in calls[1], calls
    calls = _stand_in_uv(monkeypatch, (1, "Traceback (most recent call last):\n"))
    assert _uv(SCRIPT, tmp_path, ["next"], {}).returncode == 1 and len(calls) == 1


@pytest.mark.parametrize(
    "said",
    [
        "hint: Packages were unavailable because the network was disabled",
        "error: python-frontmatter was not found in the cache",
        "error: cannot fetch while offline",
        "  × No solution found when resolving script dependencies:",
    ],
    ids=["network-disabled", "not-in-cache", "offline", "no-solution"],
)
def test_an_uncached_script_skips_however_uv_words_it(tmp_path, monkeypatch, said) -> None:
    """Nit 2026-11-19-76: the offline run's failure skips the test in each wording uv has used
    for a dependency its cache lacks, never only the one; the script's own failure there is the
    result, as with the network up."""
    _stand_in_uv(monkeypatch, (2, FETCH_FAILED), (2, said + "\n"))
    with pytest.raises(pytest.skip.Exception, match="no network: the package index"):
        _uv(SCRIPT, tmp_path, ["next"], {})
    _stand_in_uv(monkeypatch, (2, FETCH_FAILED), (1, "Traceback (most recent call last):\n"))
    assert _uv(SCRIPT, tmp_path, ["next"], {}).returncode == 1


@pytest.mark.parametrize(
    "said",
    [
        "error: the board is offline\n",
        "Traceback (most recent call last):\nValueError: no solution found for 012\n",
    ],
    ids=["offline", "no-solution"],
)
def test_a_script_saying_offline_is_its_own_failure(tmp_path, monkeypatch, said) -> None:
    """Nit 2026-11-20-16: the offline run skips only on uv's own phrases. A script that ran and
    failed, saying "offline" or "no solution found" in its own words, is the result."""
    _stand_in_uv(monkeypatch, (2, FETCH_FAILED), (1, said))
    try:
        ran = _uv(SCRIPT, tmp_path, ["next"], {})
    except pytest.skip.Exception:
        pytest.fail(f"skipped on the script's own words: {said!r}")
    assert ran.returncode == 1


def test_the_plugins_own_close_runs_mains_code_then_the_merged_code(tmp_path: Path) -> None:
    """In the plugin's own repo, close runs main's script whatever copy started it, and then the
    code its merge brought: a change to close runs on its own close."""
    root = _plugin_copy(tmp_path / "plugin")
    (root / ".gitignore").write_text(".claude/worktrees/\n__pycache__/\n", encoding="utf-8")
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text('[archive]\ntarget = "none"\n', encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "the plugin")
    script = root / "scripts" / "sdlc.py"

    def land(slug: str, edit, ran: str | None = None, by: Path = script) -> tuple[dict, str]:
        made = _by(script, root, "new", slug, "--worktree")
        assert made.returncode == 0, made.stderr
        tree = next((root / ".claude" / "worktrees").glob(f"*-{slug}"))
        intent = tree / ".sdlc" / "work" / tree.name / "intent.md"
        intent.write_text(
            intents.written(intent.read_text(encoding="utf-8")).replace(
                "impact:\n", "impact: none\n", 1
            ),
            encoding="utf-8",
        )
        edit(tree)
        number = tree.name.split("-")[0]
        # Each new file the edit wrote is the change's own, so ship is told to add it (246).
        new = _git(tree, "ls-files", "--others", "--exclude-standard").splitlines()
        adds = [a for p in new if not p.startswith(".sdlc/") for a in ("--add", p)]
        shipped = _by(script, tree, "ship", number, *adds)
        assert shipped.returncode == 0, shipped.stderr
        # A change that edits scripts/ ships on its own code; one that doesn't, on main's.
        edits_scripts = bool(_git(tree, "status", "--porcelain", "--", "scripts"))
        assert ("ran the change's own code" in shipped.stdout) == edits_scripts, shipped.stdout
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", f"ship {tree.name}")
        closed = _by(by, root, "close", number, ran=ran)
        assert closed.returncode == 0, closed.stdout + closed.stderr
        assert not tree.exists()
        return json.loads(closed.stdout), _git(root, "log", "-1", "--format=%B", "main")

    # A change to close's measuring: its own Close commit is written by it.
    out, body = land("probe-merged", lambda tree: _probe(tree, "merged"))
    assert out["ran"] == "merged code" and "Sdlc-Probe: merged" in body

    # The same with the handoff already spent: the code loaded before the merge writes it.
    out, body = land("probe-second", lambda tree: _probe(tree, "second"), ran="merged")
    assert "ran" not in out and "Sdlc-Probe: second" not in body and "Sdlc-Probe: merged" in body

    # A stale copy, with no probe at all, starts a close; main's script, with both, finishes it.
    stale = _plugin_copy(tmp_path / "cache") / "scripts" / "sdlc.py"
    out, body = land(
        "plain", lambda tree: (tree / "feature.txt").write_text("x\n", encoding="utf-8"), by=stale
    )
    assert out["ran"] == "main's code" and "Sdlc-Probe: second" in body
    assert _git(root, "status", "--porcelain") == ""


# Landing through a pull request: test_pull_request.py's fake GitHub, and the remote it merges in.
fake, remote = pr.fake, pr.remote

# Each run of the plugin's own script says which handoff started it, and with what, once asked to.
HANDED = """

import os as _os
import sys as _sys

if _os.environ.get("HANDED"):
    with open(_os.environ["HANDED"], "a", encoding="utf-8") as _f:
        _f.write(json.dumps([_os.environ.get("SDLC_CLOSE_RAN"), *_sys.argv[1:]]) + "\\n")
"""


def _own_repo(tmp_path: Path, config: str) -> tuple[Path, Path]:
    """The plugin's own repo, landing through pull requests, its base branch on the remote; and the
    script of another copy, older than what it holds, to start a close from."""
    stale = _plugin_copy(tmp_path / "cache") / "scripts" / "sdlc.py"
    root = _plugin_copy(tmp_path / "plugin")
    metrics = root / "scripts" / "metrics.py"
    metrics.write_text(metrics.read_text(encoding="utf-8") + HANDED, encoding="utf-8", newline="\n")
    (root / ".gitignore").write_text(
        ".claude/worktrees/\n__pycache__/\n", encoding="utf-8", newline="\n"
    )
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "the plugin")
    bare = pr._bare(tmp_path)
    bare.parent.mkdir(parents=True)
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
    _git(root, "remote", "add", "origin", str(bare))
    _git(root, "push", "-q", "origin", "main")
    return root, stale


def _ship_own(root: Path, edit) -> tuple[Path, str]:
    """A change of the plugin's own, `edit` made in its worktree, shipped and committed there."""
    script = root / "scripts" / "sdlc.py"
    made = _by(script, root, "new", "thing", "--worktree")
    assert made.returncode == 0, made.stdout + made.stderr
    tree = root / ".claude" / "worktrees" / "001-thing"
    intent = tree / ".sdlc" / "work" / tree.name / "intent.md"
    text = intents.written(intent.read_text(encoding="utf-8"))
    intent.write_text(
        text.replace("impact:\n", "impact: none\n", 1), encoding="utf-8", newline="\n"
    )
    edit(tree)
    shipped = _by(script, tree, "ship", "001")
    assert shipped.returncode == 0, shipped.stdout + shipped.stderr
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", f"ship {tree.name}")
    return tree, tree.name


def _closed_by(stale: Path, root: Path, *flags: str) -> tuple[dict, list[list]]:
    """A close of change 001 started from the `stale` copy: its report, and the arguments each
    script it was handed to was given, after which handoff that was."""
    log = root.parent / "handed.jsonl"
    log.unlink(missing_ok=True)
    ran = _by(stale, root, "close", "001", *flags, env={"HANDED": str(log)})
    assert ran.returncode == 0, ran.stdout + ran.stderr
    return json.loads(ran.stdout), [json.loads(s) for s in log.read_text("utf-8").splitlines()]


@pytest.mark.skipif(os.name == "nt", reason="the fake gh is a shebang script, as test_archive's")
@pytest.mark.real_gh
def test_the_plugins_own_pull_request_is_proposed_through_both_handoffs(
    tmp_path: Path, fake, remote
) -> None:
    """532 R10: started from another copy, a close that proposes is main's script's, then, once the
    base branch has brought a teammate's edit to scripts/, that code's, which writes the `Close`:
    one pull request, one `Close` commit."""
    root, stale = _own_repo(tmp_path, pr.PR)
    ignored = ".claude/worktrees/\n__pycache__/\n*.log\n"
    _, branch = _ship_own(root, lambda t: (t / ".gitignore").write_text(ignored, "utf-8"))
    clone = pr._teammate(tmp_path, remote)
    _probe(clone, "theirs")
    _git(clone, "commit", "-q", "-am", "Theirs")
    _git(clone, "push", "-q", "origin", "main")
    out, handed = _closed_by(stale, root)
    assert (out["ran"], out["state"]) == ("merged code", "proposed"), out
    assert handed == [["home", "close", "001"], ["merged", "close", branch]]
    assert len(fake()["prs"]) == 1 and out["pr"]["number"] == fake()["prs"][0]["number"]
    assert pr._line(remote, branch) == [f"Close {branch}", f"ship {branch}", "Theirs", "the plugin"]
    assert "Sdlc-Probe: theirs" in _git(remote, "show", "-s", "--format=%B", branch)


@pytest.mark.skipif(os.name == "nt", reason="the fake gh is a shebang script, as test_archive's")
@pytest.mark.parametrize("how", ["rebase", "squash"])
@pytest.mark.real_gh
def test_the_plugins_own_merged_pull_request_finishes_through_both_handoffs(
    tmp_path: Path, fake, remote, how
) -> None:
    """532 R11: a merged change to scripts/ is finished by main's script and then by its own code.
    Squashed, with a deploy nobody was asked about yet: `--unrecorded` and the yes's `--approved`
    reach each script, and the deploy runs once. The arguments are compared, not only the end: the
    second script would find the yes in the record the first one wrote, with the flag lost."""
    deploy = '[commands]\nland_deploy = "echo {id} >> deployed"\n' if how == "squash" else ""
    root, stale = _own_repo(tmp_path, pr.PR + deploy)
    tree, branch = _ship_own(root, lambda t: _probe(t, "merged"))
    out, handed = _closed_by(stale, root)
    assert (out["ran"], out["state"]) == ("main's code", "proposed"), out
    sha = pr._merge(tmp_path, remote, fake, branch, how)
    flags = []
    if how == "squash":
        shown, _ = _closed_by(stale, root, "--unrecorded", "--check")
        flags = ["--unrecorded", "--approved", shown["approves"]]
    out, handed = _closed_by(stale, root, *flags)
    assert out["ran"] == "merged code" and out["state"] == "merged", out
    assert handed == [["home", "close", "001", *flags], ["merged", "close", branch, *flags]]
    assert _git(root, "rev-parse", "main") == sha == _git(remote, "rev-parse", "main")
    assert not tree.exists() and branch not in _git(root, "branch", "--list")
    assert pr._record(root) == {} and ("unrecorded" in out) == (how == "squash")
    deployed = root / "deployed"
    assert (deployed.read_text("utf-8") if deployed.exists() else "") == ("001\n" if deploy else "")


def test_a_host_hears_what_an_update_changed_and_can_take_setup_out(tmp_path: Path) -> None:
    """The plugin updates under a host that set up from it: `drift`, run the way the skills run
    it, from the new copy, names the one block the update changed, and `uninstall` then leaves
    the repo as it was before setup."""
    plugin = _plugin_copy(tmp_path / "plugin")
    script = plugin / "scripts" / "sdlc.py"
    root = tmp_path / "host"
    root.mkdir()
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    before = sorted(p.name for p in root.iterdir() if p.name != ".git")

    def run(*args: str) -> subprocess.CompletedProcess:
        env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"} | GIT_ID
        return _uv(script, root, args, env)

    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "true"\n', encoding="utf-8")
    # A doc setup copied whole, which drifts block by block against its default.
    shutil.copy(plugin / "defaults" / "HEALTH.md", root / ".sdlc" / "HEALTH.md")
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    created = (".sdlc/config.toml", ".sdlc/HEALTH.md", ".gitignore")
    made = run("record", "--created", *created, "--gitignore-line")
    assert made.returncode == 0, made.stderr
    # 436 R9: setup's own commit, as its Step 5 makes it, leaves nothing for the person to type.
    committed = run("setup-commit", *created)
    assert committed.returncode == 0, committed.stdout + committed.stderr
    assert json.loads(committed.stdout)["subject"] == "Set the repo up for the sdlc plugin"
    assert _git(root, "status", "--porcelain") == ""

    health = plugin / "defaults" / "HEALTH.md"
    text = health.read_text(encoding="utf-8")
    first = next(line for line in text.splitlines() if line.startswith("## "))
    health.write_text(text.replace(first, f"{first}\n\nOne more sentence.", 1), encoding="utf-8")
    found = run("drift")
    assert found.returncode == 0, found.stderr
    drift = json.loads(found.stdout)
    assert drift["breaking"] == [] and drift["base"] == "manifest"
    assert [(u["unit"], u["class"]) for r in drift["refresh"] for u in r["units"]] == [
        (first, "refreshed")
    ]

    gone = run("uninstall")
    assert gone.returncode == 0, gone.stdout + gone.stderr
    after = sorted(p.name for p in root.iterdir() if p.name != ".git")
    assert after == before, "setup's .sdlc/ and the .gitignore it created holding one line are gone"
