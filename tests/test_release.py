"""The release loop: what has landed since the last release, the version it adds up to, the local
release commit and tag, and the one step that pushes.

History is the source. Each repo here is built the way close leaves one: a change's own commit
holding its shipped intent.md, then a `Close NNN-slug` commit removing the folder. The remote is a
bare repository on disk, so publishing runs offline.
"""

from __future__ import annotations

import importlib.util
import json
import subprocess
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_release", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()

PKG = '{\n  "name": "demo",\n  "version": "{v}",\n  "private": true\n}\n'
PYPROJECT = '[project]\nname = "demo"\nversion = "{v}"\n\n[tool.ruff]\ntarget-version = "py311"\n'
CONFIG = '[release]\nversion_files = ["pkg.json", "pyproject.toml"]\n'
INTENT = """\
---
id: {id}
slug: {slug}
tier: 1
{impact}stage: shipped
created: 2026-10-01
updated: 2026-10-02
idea:
---

# {id} — {title}

## Problem

Real prose.
"""


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    )
    return out.stdout.strip()


def _repo(tmp_path: Path, version: str = "0.4.2", config: str = CONFIG, tag: bool = True) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    (root / "pkg.json").write_text(PKG.replace("{v}", version), encoding="utf-8")
    (root / "pyproject.toml").write_text(PYPROJECT.replace("{v}", version), encoding="utf-8")
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    if tag:
        _git(root, "tag", "-a", f"v{version}", "-m", f"v{version}")
    return root


def _ship(root: Path, name: str, impact: str | None = "patch", title: str = "") -> None:
    """The change's own commit: its folder, shipped, and the code it carries."""
    nid, slug = name.split("-", 1)
    folder = root / ".sdlc" / "work" / name
    folder.mkdir(parents=True)
    line = f"impact: {impact}\n" if impact is not None else ""
    text = INTENT.format(id=nid, slug=slug, impact=line, title=title or slug.replace("-", " "))
    (folder / "intent.md").write_text(text, encoding="utf-8")
    (root / f"{slug}.txt").write_text("the change\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"ship {name}")


def _close(root: Path, name: str, impact: str | None = "patch", title: str = "") -> None:
    """What close leaves: the change's commit, then `Close NNN-slug` removing its folder."""
    _ship(root, name, impact, title)
    _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")
    _git(root, "commit", "-q", "-m", f"Close {name}", "-m", "Its artifacts are in x.")


def _unreleased(root: Path) -> dict:
    return sdlc.unreleased(root, sdlc.load_config(root)[0])


def _run(capsys, fn, *args) -> tuple[int, dict]:
    code = fn(*args)
    return code, json.loads(capsys.readouterr().out)


def _state(root: Path) -> tuple[str, str, str]:
    return _git(root, "status", "--porcelain"), _git(root, "tag"), _git(root, "rev-parse", "HEAD")


# ---------------------------------------------------------------- the listing


def _measured(root: Path, name: str) -> None:
    """A closed change whose `Close` commit carries close's measured numbers."""
    _ship(root, name, "minor")
    _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")
    trailers = "Sdlc-Mode: manual\nSdlc-Totals: elapsed=30 agent=20 response=10 stops=4 required=4"
    _git(root, "commit", "-q", "-m", f"Close {name}", "-m", trailers)


@pytest.mark.parametrize("cmd", ["unreleased", "release"])
def test_each_change_s_measured_numbers_print_only_when_asked(
    cmd: str, tmp_path: Path, capsys
) -> None:
    """R1, R2: no skill reads a change's `metrics`, so neither listing prints them unless asked;
    the full records still build the release, and `--metrics` puts them back."""
    root = _repo(tmp_path)
    _measured(root, "002-reopen-drafts")
    assert _unreleased(root)["changes"][0]["metrics"]["mode"] == "manual", "the records keep it"
    run = {
        "unreleased": lambda **kw: sdlc.cmd_unreleased(root, **kw),
        "release": lambda **kw: sdlc.cmd_release(root, check_only=True, **kw),
    }[cmd]
    code, lean = _run(capsys, run)
    _, full = _run(capsys, lambda: run(metrics=True))
    assert code == 0 and "metrics" not in lean["changes"][0]
    assert full["changes"][0]["metrics"]["mode"] == "manual"
    assert [{k: v for k, v in c.items() if k != "metrics"} for c in full["changes"]] == lean[
        "changes"
    ], "nothing but the metrics is left out"


def test_it_lists_the_changes_closed_since_the_tag_and_not_before(tmp_path: Path) -> None:
    root = _repo(tmp_path, tag=False)
    _close(root, "001-before-the-release", "major")
    _git(root, "tag", "-a", "v0.4.2", "-m", "v0.4.2")
    _close(root, "002-reopen-drafts", "patch", "Reopen saved drafts")
    _close(root, "003-export-totals", "minor")
    u = _unreleased(root)
    assert [(c["id"], c["impact"]) for c in u["changes"]] == [("002", "patch"), ("003", "minor")]
    assert u["changes"][0]["title"] == "Reopen saved drafts", "the H1 without its id"
    assert u["changes"][0]["sha"] == _git(root, "rev-parse", "--short", "HEAD~3")
    assert (u["since"], u["version"], u["bump"], u["next"]) == ("v0.4.2", "0.4.2", "minor", "0.5.0")
    assert _git(root, "status", "--porcelain") == ""


def test_a_dropped_change_is_never_released(tmp_path: Path) -> None:
    """`Drop` keeps main's tree and has no impact: the release reads `Close` commits only."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", impact="patch")
    _git(root, "checkout", "-q", "-b", "002-draft-sync")
    (root / "sync.txt").write_text("never landed\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "work")
    _git(root, "checkout", "-q", "main")
    _git(
        root, "merge", "-q", "-s", "ours", "--no-ff", "-m", "Drop 002-draft-sync", "002-draft-sync"
    )
    out = _unreleased(root)
    assert [c["name"] for c in out["changes"]] == ["001-reopen-drafts"]
    assert out["problems"] == [] and out["next"] == "0.4.3"


def test_a_change_without_an_impact_is_a_problem_and_blocks_the_version(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "002-reopen-drafts", None)
    _close(root, "003-export-totals", "sideways")
    u = _unreleased(root)
    assert len(u["problems"]) == 2 and "002-reopen-drafts" in u["problems"][0]
    assert "'sideways'" in u["problems"][1]
    assert u["next"] is None


def test_an_impact_major_in_history_reads_as_breaking(tmp_path: Path, capsys) -> None:
    """546 R2: a change closed with `impact: major`, landed by a trailer that says it too, is
    `breaking` wherever history is read, and no problem; the commits stay as written."""
    root = _repo(tmp_path, "1.2.3")
    _ship(root, "002-drop-the-old-export", "major", "Drop the old export")
    landed = "Sdlc-Landed: by=person impact=major proposed=major"
    _git(root, "commit", "-q", "--amend", "-m", "ship 002", "-m", landed)
    _git(root, "rm", "-r", "-q", ".sdlc/work/002-drop-the-old-export")
    _git(root, "commit", "-q", "-m", "Close 002-drop-the-old-export")
    [rec] = sdlc.closed_changes(root, "v1.2.3", "main")
    assert (rec["impact"], rec["problems"]) == ("breaking", [])
    assert rec["landed"] == {"by": "person", "impact": "breaking", "proposed": "breaking"}
    assert [c["impact"] for c in _unreleased(root)["changes"]] == ["breaking"]
    code, out = _run(capsys, sdlc.cmd_release, root, True)
    assert code == 0 and out["changes"][0]["impact"] == "breaking", out
    assert "(breaking)" in out["notes"] and "major" not in out["notes"]
    assert landed in _git(root, "log", "-1", "--format=%B", "HEAD~1"), "history is never rewritten"


@pytest.mark.parametrize(
    "version, impacts, bump, nxt",
    [
        ("0.4.2", ["patch"], "patch", "0.4.3"),
        ("0.4.2", ["patch", "minor", "none"], "minor", "0.5.0"),
        ("0.4.2", ["breaking"], "minor", "0.5.0"),
        ("1.2.3", ["breaking"], "minor", "1.3.0"),
        ("1.2.3", ["patch", "breaking", "minor"], "minor", "1.3.0"),
        ("1.2.3", ["patch"], "patch", "1.2.4"),
        ("1.2.3", ["none", "none"], None, None),
        ("1.2.3", [], None, None),
    ],
)
def test_the_highest_impact_decides_and_none_makes_a_major(version, impacts, bump, nxt):
    """546 R6: a breaking change counts as a minor one, at any version."""
    assert sdlc.next_version(version, impacts) == (bump, nxt)


@pytest.mark.parametrize(
    "now, impact, version, refused",
    [
        ("0.4.2", "patch", "1.0.0", False),
        ("2.1.0", "none", "3.0.0", False),
        ("2.1.0", "breaking", "3.0.0", False),
        ("2.1.0", "patch", "2.7.4", False),
        ("2.1.0", "breaking", "2.1.0", True),
        ("2.1.0", "breaking", "1.9.9", True),
    ],
)
def test_a_major_version_is_the_one_the_person_names(
    tmp_path: Path, capsys, now, impact, version, refused
) -> None:
    """546 R7: `--version` alone makes one, whatever the changes' impacts; any version greater than
    the current one is taken, and no other."""
    root = _repo(tmp_path, now)
    _close(root, "002-reopen-drafts", impact)
    code, out = _run(capsys, sdlc.cmd_release, root, True, version)
    assert (code == 1) is refused, out
    if refused:
        assert "isn't greater than" in out["refusals"][0]
    else:
        assert out["next"] == version


def test_only_none_is_nothing_to_release(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "002-reopen-drafts", "none")
    u = _unreleased(root)
    assert u["nothing"] is True and u["next"] is None
    assert [c["impact"] for c in u["changes"]] == ["none"], "listed, never counted"


def test_a_landed_folder_counts_and_an_open_change_does_not(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _ship(root, "002-reopen-drafts", "minor")  # merged, but close stopped before its Close commit
    _git(root, "worktree", "add", "-q", "-b", "003-export-totals", str(tmp_path / "wt"))
    wt = tmp_path / "wt" / ".sdlc" / "work" / "003-export-totals"
    wt.mkdir(parents=True)
    (wt / "intent.md").write_text(
        INTENT.format(id="003", slug="export-totals", impact="", title="t").replace(
            "stage: shipped", "stage: build"
        ),
        encoding="utf-8",
    )
    u = _unreleased(root)
    assert [(c["id"], c["closed"]) for c in u["changes"]] == [("002", False)]
    assert u["changes"][0]["sha"] == _git(root, "rev-parse", "--short", "HEAD"), "what shipped it"
    assert u["open"] == ["003-export-totals"]
    assert u["next"] == "0.5.0"


def test_closed_changes_carries_what_both_outer_loops_read(tmp_path: Path) -> None:
    """One walk for the release loop and the retrospective: each closed change with its intent's
    fields, the change's own commit, and the Close commit's sha and date."""
    root = _repo(tmp_path)
    _close(root, "002-reopen-drafts", "minor", "Reopen saved drafts")
    [rec] = sdlc.closed_changes(root, "v0.4.2", "main")
    assert {k: rec[k] for k in ("id", "slug", "name", "title", "tier", "impact", "created")} == {
        "id": "002",
        "slug": "reopen-drafts",
        "name": "002-reopen-drafts",
        "title": "Reopen saved drafts",
        "tier": 1,
        "impact": "minor",
        "created": "2026-10-01",
    }
    assert rec["sha"] == _git(root, "rev-parse", "--short", "HEAD~1")
    assert rec["close_sha"] == _git(root, "rev-parse", "--short", "HEAD")
    assert rec["close_date"] == _git(root, "log", "-1", "--format=%cs")
    assert rec["problems"] == [] and rec["closed"] is True
    assert sdlc.closed_changes(root, "HEAD", "main") == []


def test_an_unparseable_intent_is_a_problem_not_a_raise(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    folder = root / ".sdlc" / "work" / "002-reopen-drafts"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text("---\nid: [unclosed\n---\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "ship")
    _git(root, "rm", "-r", "-q", ".sdlc/work")
    _git(root, "commit", "-q", "-m", "Close 002-reopen-drafts")
    [rec] = sdlc.closed_changes(root, None, "main")
    assert "has no readable intent.md" in rec["problems"][0]


def test_without_reading_it_lists_by_name_only(tmp_path: Path) -> None:
    root = _repo(tmp_path, config="")
    _close(root, "002-reopen-drafts", None)
    [rec] = sdlc.closed_changes(root, None, "main", read=False)
    assert (rec["id"], rec["impact"], rec["problems"]) == ("002", "", [])


def _read_per_change(home: Path, since: str | None, trunk: str) -> list[dict]:
    """`closed_changes(read=True)` as it read before 672: three git processes a change. The
    reference the walk's own reading is compared with (R13)."""
    span = f"{since}..{trunk}" if since else trunk
    fmt = "--format=%h%x00%p%x00%cs%x00%cI%x00%aI%x00%s"
    log = sdlc._git(home, "log", "--first-parent", "--reverse", fmt, span) or ""
    found = []
    for line in log.splitlines():
        close_sha, parent, close_date, close_at, measured_at, subject = (
            line.split("\x00") + [""] * 5
        )[:6]
        prefix = sdlc.CLOSE_PREFIX
        name = subject[len(prefix) :].strip() if subject.startswith(prefix) else ""
        if sdlc.DIR_RE.match(name) and parent:
            text = sdlc._git(home, "show", f"{close_sha}^:{sdlc.work_rel(home)}/{name}/intent.md")
            rec = sdlc._change_record(name, text, parent, closed=True, read=True)
            rec["metrics"] = sdlc.metrics.parse_trailers(
                sdlc._git(home, "show", "-s", "--format=%B", close_sha)
            )
            own = sdlc.metrics.parse_trailers(sdlc._git(home, "show", "-s", "--format=%B", parent))
            rec["findings"], rec["landed"] = (own or {}).get("findings"), None
            if landed := (own or {}).get("landed"):
                was = {k: landed[k] for k in ("impact", "proposed") if k in landed}
                now = {k: sdlc.run_records.impact_now(v) for k, v in was.items()}
                rec["landed"] = {**landed, **now}
            found.append({**rec, "close_sha": close_sha, "close_date": close_date,
                          "close_at": close_at, "measured_at": measured_at})  # fmt: skip
    return found


def _every_shape(root: Path) -> str:
    """A history holding each shape the walk handles; the change's own commit a `since` cuts."""
    base = _git(root, "rev-parse", "HEAD")
    _ship(root, "001-local")
    _git(root, "rm", "-r", "-q", ".sdlc/work/001-local")
    _git(root, "commit", "-q", "-m", "Close 001-local", "-m", f"Sdlc-Base: {base}\nSdlc-Mode: x")
    _ship(root, "002-proposed")
    _git(root, "commit", "-q", "--amend", "-m", "ship 002-proposed",
         "-m", "Sdlc-Landed: by=auto impact=major\nSdlc-Findings: total=2 fixed=2")  # fmt: skip
    _git(root, "rm", "-r", "-q", ".sdlc/work/002-proposed")
    _git(root, "commit", "-q", "-m", "Close 002-proposed",
         "-m", "Sdlc-LandedVia: way=pr commits=1\nSdlc-Base: 0000000")  # fmt: skip
    _git(root, "checkout", "-q", "-b", "003-dropped")
    (root / "dropped.txt").write_text("never landed\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "work")
    _git(root, "checkout", "-q", "main")
    _git(root, "merge", "-q", "-s", "ours", "--no-ff", "-m", "Drop 003-dropped", "003-dropped")
    _close(root, "004-no-base")
    (root / "work" / "005-old-layout").mkdir(parents=True)
    (root / "work" / "005-old-layout" / "intent.md").write_text(
        INTENT.format(id="005", slug="old-layout", impact="impact: patch\n", title="old"), "utf-8"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "ship 005-old-layout")
    _git(root, "rm", "-r", "-q", "work")
    _git(root, "commit", "-q", "-m", "Close 005-old-layout")
    _ship(root, "006-left-the-folder")
    _git(root, "commit", "-q", "--allow-empty", "-m", "Close 006-left-the-folder")
    _ship(root, "007-odd-body")
    _git(root, "commit", "-q", "--amend", "-m", "ship 007-odd-body", "-m",
         "Sdlc-Findings: total=1 fixed=1")  # fmt: skip
    cut = _git(root, "rev-parse", "HEAD")
    _git(root, "rm", "-r", "-q", ".sdlc/work/007-odd-body")
    odd = "a \x1e mark\n0123abc\x1e0123abc\x1e2026-10-02\x1eClose 099-fake\n\nSdlc-Mode: odd"
    _git(root, "commit", "-q", "-m", "Close 007-odd-body", "-m", odd)
    return cut


def test_the_walk_reads_each_change_as_it_did_one_by_one(tmp_path: Path) -> None:
    """672 R13: the bodies from the walk's own log and the intents in one batch give, record for
    record, what three reads a change gave, over every shape the walk handles: a local close, one
    through a pull request, a drop, no `Sdlc-Base`, the old layout, a close that left the folder,
    a body holding a separator and a log-shaped line, and a `since` that cuts a change's commit."""
    root = _repo(tmp_path)
    cut = _every_shape(root)
    for since in (None, "v0.4.2", cut):
        got = sdlc.closed_changes(root, since, "main")
        assert got == _read_per_change(root, since, "main"), since
    names = [r["name"] for r in sdlc.closed_changes(root, None, "main")]
    assert names == ["001-local", "002-proposed", "004-no-base", "005-old-layout",
                     "006-left-the-folder", "007-odd-body"]  # fmt: skip
    [odd] = sdlc.closed_changes(root, cut, "main")
    assert odd["metrics"]["mode"] == "odd" and odd["impact"] == "patch"
    assert odd["findings"] == {"total": 1, "fixed": 1}, "the cut commit's body is read"


def _git_argvs(monkeypatch) -> list[tuple[str, ...]]:
    ran: list[tuple[str, ...]] = []
    real = subprocess.run

    def run(argv, *a, **k):
        if argv and argv[0] == "git":
            ran.append(tuple(argv[3:]))
        return real(argv, *a, **k)

    monkeypatch.setattr(subprocess, "run", run)
    return ran


def test_the_walk_starts_the_same_processes_however_many_changes(
    tmp_path: Path, monkeypatch
) -> None:
    """672 R14: `read=True` starts at most two git processes, three when `since` cuts a change's
    own commit, whatever the number of changes; `read=False` one `log`, as it was."""
    counts = []
    for n in (2, 5):
        (tmp_path / str(n)).mkdir()
        root = _repo(tmp_path / str(n))
        for i in range(1, n + 1):
            _close(root, f"{i:03d}-change-{i}")
        cut = _git(root, "rev-parse", "HEAD~3")
        with monkeypatch.context() as m:
            ran = _git_argvs(m)
            assert len(sdlc.closed_changes(root, None, "main")) == n
            whole = len(ran)
            sdlc.closed_changes(root, cut, "main")
            counts.append((whole, len(ran) - whole))
            del ran[:]
            sdlc.closed_changes(root, None, "main", read=False)
            assert ran == [("log", "--first-parent", "--reverse",
                            "--format=%h%x00%p%x00%cs%x00%cI%x00%aI%x00%s", "main")]  # fmt: skip
    assert counts[0] == counts[1] and counts[0][0] <= 2 and counts[0][1] <= 3, counts


def test_a_read_record_s_paths_read_no_body(tmp_path: Path, monkeypatch) -> None:
    """672 R15: `change_paths()` on a record `closed_changes()` read takes the `Close` commit's
    trailers from its `metrics`, and runs no `show -s`; one with none reads the body as before."""
    root = _repo(tmp_path)
    _every_shape(root)
    recs = sdlc.closed_changes(root, None, "main")
    ran = _git_argvs(monkeypatch)
    paths = {r["name"]: sdlc.change_paths(root, r) for r in recs}
    bodies = [a for a in ran if a[:2] == ("show", "-s")]
    assert len(bodies) == sum(r["metrics"] is None for r in recs) > 0, bodies
    assert paths["001-local"] == [".sdlc/work/001-local/intent.md", "local.txt"]
    assert paths["002-proposed"] == [".sdlc/work/002-proposed/intent.md", "proposed.txt"]


def test_with_nothing_configured_it_still_lists_and_says_what_to_set(tmp_path: Path) -> None:
    root = _repo(tmp_path, config="")
    _close(root, "002-reopen-drafts", "patch")
    u = _unreleased(root)
    assert u["configure"] == "release.version_files"
    assert [c["id"] for c in u["changes"]] == ["002"] and u["next"] is None


def test_a_missing_tag_names_the_command_that_would_make_it(tmp_path: Path) -> None:
    root = _repo(tmp_path, tag=False)
    _close(root, "002-reopen-drafts", "patch")
    u = _unreleased(root)
    first = _git(root, "rev-list", "--max-parents=0", "--abbrev-commit", "HEAD")
    assert u["missing"] == {"tag": "v0.4.2", "hint": f'git tag -a v0.4.2 -m "v0.4.2" {first}'}
    assert u["next"] is None
    assert _git(root, "tag") == ""


def _adopted_later(tmp_path: Path) -> tuple[Path, str]:
    """A repo whose version files predate its `.sdlc/config.toml`: the plugin came later."""
    root = _repo(tmp_path, tag=False)
    _git(root, "rm", "-q", "--cached", ".sdlc/config.toml")
    _git(root, "commit", "-q", "--amend", "-m", "before the plugin")
    _git(root, "commit", "-q", "--allow-empty", "-m", "work before the plugin")
    _git(root, "add", ".sdlc/config.toml")
    _git(root, "commit", "-q", "-m", "adopt the plugin")
    return root, _git(root, "rev-parse", "--short", "HEAD")


def test_a_missing_tag_points_at_adoption_when_it_came_after_the_version(tmp_path: Path) -> None:
    root, adopted = _adopted_later(tmp_path)
    _close(root, "002-reopen-drafts", "patch")
    assert _unreleased(root)["missing"]["hint"] == f'git tag -a v0.4.2 -m "v0.4.2" {adopted}'


def test_a_version_bump_after_adoption_is_still_the_hint(tmp_path: Path) -> None:
    root, adopted = _adopted_later(tmp_path)
    for name in ("pkg.json", "pyproject.toml"):
        text = (root / name).read_text(encoding="utf-8")
        (root / name).write_text(text.replace("0.4.2", "0.4.3"), encoding="utf-8")
    _git(root, "commit", "-q", "-am", "bump by hand")
    bump = _git(root, "rev-parse", "--short", "HEAD")
    assert bump != adopted
    assert _unreleased(root)["missing"]["hint"] == f'git tag -a v0.4.3 -m "v0.4.3" {bump}'


def test_version_files_that_disagree_or_hold_two_lines_are_problems(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    (root / "pkg.json").write_text(PKG.replace("{v}", "0.4.3"), encoding="utf-8")
    assert "disagree" in _unreleased(root)["problems"][0]
    (root / "pkg.json").write_text('"version": "1"\n"version": "2"\n', encoding="utf-8")
    assert "2 version lines" in _unreleased(root)["problems"][0]


# ---------------------------------------------------------------- release


@pytest.mark.parametrize(
    "spoil, why",
    [
        (lambda r: (r / "pkg.json").write_text("{}\n", encoding="utf-8"), "uncommitted"),
        (lambda r: _git(r, "checkout", "-q", "-b", "side"), "isn't on main"),
        (lambda r: (r / ".sdlc" / "config.toml").write_text("", encoding="utf-8"), "version_files"),
        (lambda r: _git(r, "tag", "-d", "v0.4.2"), "no tag v0.4.2"),
        (lambda r: _close(r, "003-export-totals", None), "impact must be one of"),
        (lambda r: _git(r, "tag", "-a", "v0.4.3", "-m", "x"), "already exists"),
    ],
)
def test_release_refuses_before_writing_anything(tmp_path: Path, capsys, spoil, why) -> None:
    root = _repo(tmp_path)
    _close(root, "002-reopen-drafts", "patch")
    if why == "version_files":
        _git(root, "commit", "-q", "--allow-empty", "-m", "noop")
    spoil(root)
    if why == "version_files":
        _git(root, "commit", "-q", "-am", "drop the release config")
    before = _state(root)
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 1 and any(why in r for r in out["refusals"]), out["refusals"]
    assert _state(root) == before and out["done"] == []


def test_release_refuses_from_a_change_worktree(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    _close(root, "002-reopen-drafts", "patch")
    _git(root, "worktree", "add", "-q", "-b", "003-x", str(tmp_path / "wt"))
    code, out = _run(capsys, sdlc.cmd_release, tmp_path / "wt")
    assert code == 1 and "main checkout" in out["refusals"][0]
    assert _git(root, "tag") == "v0.4.2"


def test_only_none_refuses_as_nothing_to_release(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    _close(root, "002-reopen-drafts", "none")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 1 and "nothing to release" in out["refusals"][0]


def test_release_edits_only_the_version_and_commits_only_those_files(tmp_path: Path, capsys):
    root = _repo(tmp_path)
    _close(root, "002-reopen-drafts", "minor", "Reopen saved drafts")
    (root / "untracked.txt").write_text("not mine\n", encoding="utf-8")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0, out["refusals"]
    assert out["done"] == ["version files", "commit", "tag"]
    assert (root / "pkg.json").read_text(encoding="utf-8") == PKG.replace("{v}", "0.5.0")
    assert (root / "pyproject.toml").read_text(encoding="utf-8") == PYPROJECT.replace(
        "{v}", "0.5.0"
    ), "target-version is not a version line"
    assert _git(root, "log", "-1", "--format=%s") == "Release 0.5.0"
    changed = _git(root, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert sorted(changed) == ["pkg.json", "pyproject.toml"]
    assert _git(root, "rev-parse", "v0.5.0^{commit}") == _git(root, "rev-parse", "HEAD")
    assert out["undo"] == "git tag -d v0.5.0 && git reset --keep HEAD~1"
    assert _unreleased(root)["since"] == "v0.5.0" and _unreleased(root)["changes"] == []


def test_a_crlf_file_keeps_its_line_endings() -> None:
    text = '{\r\n  "version": "0.4.2",\r\n  "x": 1\r\n}\r\n'
    assert sdlc.write_version(text, "0.5.0") == text.replace("0.4.2", "0.5.0")


def test_python_s_dunder_version_is_a_version_line(tmp_path: Path) -> None:
    text = (
        '"""The demo package."""\n\n'
        'import os\n\n__version__ = "0.4.2"  # bumped by release\n\nNAME = "demo"\n'
    )
    root = _repo(tmp_path, config='[release]\nversion_files = ["pkg/__init__.py"]\n', tag=False)
    (root / "pkg").mkdir()
    (root / "pkg" / "__init__.py").write_text(text, encoding="utf-8")
    assert sdlc.read_versions(root, sdlc.load_config(root)[0]) == ("0.4.2", [])
    assert sdlc.write_version(text, "0.5.0") == text.replace("0.4.2", "0.5.0")
    for line in ('my__version__ = "1.0.0"\n', 'target-version = "py311"\n'):
        assert not sdlc.VERSION_RE.findall(line), line


def test_the_notes_are_the_same_in_the_tag_the_commit_and_the_changelog(tmp_path: Path, capsys):
    config = CONFIG + 'changelog = "CHANGELOG.md"\n\n[archive]\ntarget = "github"\n'
    root = _repo(tmp_path, config=config)
    (root / "CHANGELOG.md").write_text("# Changelog\n\n## 0.4.2 — 2026-10-01\n\n- old\n")
    _git(root, "add", "CHANGELOG.md")
    _git(root, "commit", "-q", "-m", "a changelog")
    _close(root, "002-reopen-drafts", "patch", "Reopen saved drafts")
    _close(root, "013-export-totals", "minor", "Export the totals")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0, out["refusals"]
    notes = "- 002 Reopen saved drafts (patch) #2\n- 013 Export the totals (minor) #13"
    assert out["notes"] == notes
    assert _git(root, "tag", "-l", "--format=%(contents)", "v0.5.0") == f"v0.5.0\n\n{notes}"
    assert _git(root, "log", "-1", "--format=%b") == notes
    log = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    assert log.startswith("# Changelog\n\n## 0.5.0 — ") and log.endswith("- old\n")
    assert notes in log and log.index("0.5.0") < log.index("0.4.2")
    assert "CHANGELOG.md" in _git(root, "show", "--name-only", "--format=", "HEAD")


SECTION = "## 0.5.0 — 2026-11-17\n\n- 002 Reopen (minor)\n"


@pytest.mark.parametrize(
    "before, after",
    [
        ("# Changelog\n\n## 0.4.2\n", f"# Changelog\n\n{SECTION}\n## 0.4.2\n"),
        ("# Changelog\n", f"# Changelog\n\n{SECTION}"),
        ("## 0.4.2\n", f"{SECTION}\n## 0.4.2\n"),
        ("", SECTION),
        ("# Changelog\r\n\r\n## 0.4.2\r\n", f"# Changelog\r\n\n{SECTION}\n\r\n## 0.4.2\r\n"),
    ],
)
def test_without_a_marker_the_changelog_is_written_as_before(tmp_path, before, after) -> None:
    section = sdlc.changelog_section(tmp_path, "0.5.0", "- 002 Reopen (minor)", "2026-11-17")
    assert section == SECTION, "the plugin's template renders today's heading"
    assert sdlc.with_changelog(before, section) == after


def _changelogged(tmp_path: Path, text: str) -> Path:
    root = _repo(tmp_path, config=CONFIG + 'changelog = "CHANGELOG.md"\n')
    (root / "CHANGELOG.md").write_bytes(text.encode("utf-8"))
    _git(root, "add", "CHANGELOG.md")
    _git(root, "commit", "-q", "-m", "a changelog")
    _close(root, "002-reopen-drafts", "minor", "Reopen saved drafts")
    return root


def test_a_marker_places_the_release_after_it(tmp_path: Path, capsys) -> None:
    head = (
        "# Changelog\n\nEvery release of demo, newest first.\n\n"
        "| Channel | Where |\n|---|---|\n| stable | npm |\n\n"
        "## [Unreleased]\n\n- nothing yet\n\n  <!-- sdlc:releases -->  \n"
    )
    root = _changelogged(tmp_path, head + "\n\n\n## 0.4.2 — 2026-10-01\n\n- old\n")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0, out["refusals"]
    log = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    today = date.today().isoformat()
    section = f"## 0.5.0 — {today}\n\n- 002 Reopen saved drafts (minor)\n"
    assert log == f"{head}\n{section}\n## 0.4.2 — 2026-10-01\n\n- old\n"


def test_a_host_changelog_template_shapes_the_section(tmp_path: Path, capsys) -> None:
    root = _changelogged(tmp_path, "# Changelog\n")
    (root / ".sdlc" / "templates").mkdir()
    (root / ".sdlc" / "templates" / "changelog.md").write_text(
        "## [{{version}}] - {{date}}\n\n{{notes}}\n\n\n", encoding="utf-8"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "our template")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0, out["refusals"]
    today = date.today().isoformat()
    assert (root / "CHANGELOG.md").read_text(encoding="utf-8") == (
        f"# Changelog\n\n## [0.5.0] - {today}\n\n- 002 Reopen saved drafts (minor)\n"
    )


def test_a_brace_in_a_note_is_never_a_format_error(tmp_path: Path) -> None:
    notes = "- 002 Read {name} and {{x}} (patch)"
    assert notes in sdlc.changelog_section(tmp_path, "0.5.0", notes, "2026-11-17")


def test_a_changelog_template_without_notes_is_breaking(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    (root / ".sdlc" / "templates").mkdir()
    path = root / ".sdlc" / "templates" / "changelog.md"
    path.write_text("## {{version}} — {{date}}\n", encoding="utf-8")
    found = [b for b in sdlc.drift(root)["breaking"] if b["what"] == "template"]
    assert [b["where"] for b in found] == [".sdlc/templates/changelog.md"]
    assert "{{notes}}" in found[0]["detail"]
    path.write_text("## {{version}}\n\n{{notes}}\n", encoding="utf-8")
    assert not [b for b in sdlc.drift(root)["breaking"] if b["what"] == "template"], (
        "{{date}} is optional"
    )
    assert "changelog.md" in sdlc.DOC_TEMPLATES


def test_check_writes_nothing_and_version_overrides_upward_only(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    _close(root, "002-reopen-drafts", "patch")
    before = _state(root)
    code, out = _run(capsys, sdlc.cmd_release, root, True)
    assert code == 0 and out["next"] == "0.4.3" and _state(root) == before
    assert out["skipped"] == ["version files (--check)", "commit (--check)", "tag (--check)"]
    code, out = _run(capsys, sdlc.cmd_release, root, False, "0.4.2")
    assert code == 1 and "isn't greater" in out["refusals"][0] and _state(root) == before
    code, out = _run(capsys, sdlc.cmd_release, root, False, "1.0.0")
    assert code == 0 and _git(root, "tag", "-l", "v1.0.0") == "v1.0.0"


# ---------------------------------------------------------------- after the bump


def _locked(tmp_path: Path, after_bump: str) -> Path:
    """A repo with a tracked lock file, `release.after_bump` set, and a patch to release."""
    root = _repo(tmp_path, config=CONFIG + f"after_bump = {json.dumps(after_bump)}\n")
    (root / "uv.lock").write_text('version = "0.4.2"\n', encoding="utf-8")
    _git(root, "add", "uv.lock")
    _git(root, "commit", "-q", "-m", "a lock")
    _close(root, "002-reopen-drafts", "patch")
    return root


def test_after_bump_runs_with_the_version_and_its_changes_are_committed(tmp_path, capsys):
    root = _locked(tmp_path, "echo {version} >> uv.lock")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0, out["refusals"]
    assert out["done"] == ["version files", "after bump", "commit", "tag"]
    assert (root / "uv.lock").read_text(encoding="utf-8").endswith("\n0.4.3\n")
    changed = _git(root, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert sorted(changed) == ["pkg.json", "pyproject.toml", "uv.lock"]
    assert _git(root, "status", "--porcelain") == ""


def test_files_after_bump_creates_are_reported_not_committed(tmp_path: Path, capsys) -> None:
    root = _locked(tmp_path, "touch made.txt")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0, out["refusals"]
    assert out["untracked"] == ["made.txt"] and (root / "made.txt").exists()
    assert "made.txt" not in _git(root, "show", "--name-only", "--format=", "HEAD")


def test_a_failed_after_bump_puts_everything_back(tmp_path: Path, capsys) -> None:
    root = _locked(tmp_path, "echo x >> uv.lock; echo broke >&2; exit 1")
    head = _git(root, "rev-parse", "HEAD")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 1
    assert out["refusals"] == ["after bump failed: release.after_bump exited 1: broke"]
    assert out["done"] == ["version files"]
    assert out["skipped"] == ["after bump", "commit", "tag"]
    assert _git(root, "rev-parse", "HEAD") == head and _git(root, "tag", "-l", "v0.4.3") == ""
    assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""


def test_check_shows_after_bump_and_runs_nothing(tmp_path: Path, capsys) -> None:
    root = _locked(tmp_path, "touch ran; echo {version} {tag}")
    code, out = _run(capsys, sdlc.cmd_release, root, True)
    assert code == 0 and out["after_bump"] == "touch ran; echo 0.4.3 v0.4.3"
    assert "after bump (--check)" in out["skipped"] and not (root / "ran").exists()


def test_after_bump_stays_out_of_the_report_when_unset(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    _close(root, "002-reopen-drafts", "patch")
    code, out = _run(capsys, sdlc.cmd_release, root, True)
    assert code == 0 and "after_bump" not in out and "untracked" not in out


# ---------------------------------------------------------------- publish


def _released(tmp_path: Path, capsys, publish: str | None = None) -> tuple[Path, Path]:
    config = CONFIG + (f"publish = {json.dumps(publish)}\n" if publish else "")
    root = _repo(tmp_path, config=config)
    remote = tmp_path / "remote.git"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(remote))
    _git(root, "remote", "add", "origin", str(remote))
    _git(root, "push", "-q", "origin", "main", "v0.4.2")
    _close(root, "002-reopen-drafts", "patch")
    assert sdlc.cmd_release(root) == 0
    capsys.readouterr()
    return root, remote


def test_publish_pushes_main_then_the_tag_then_runs_the_command(tmp_path: Path, capsys) -> None:
    root, remote = _released(tmp_path, capsys, "echo {version} {tag} >> published.log")
    code, out = _run(capsys, sdlc.cmd_publish, root, True)
    assert code == 0 and _git(remote, "tag") == "v0.4.2", "--check pushes nothing"
    code, out = _run(capsys, sdlc.cmd_publish, root)
    assert code == 0, out["refusals"]
    assert out["done"] == ["push main", "push tag", "publish command", "push notes"]
    assert _git(remote, "rev-parse", "main") == _git(root, "rev-parse", "main")
    assert _git(remote, "rev-parse", "v0.4.3") == _git(root, "rev-parse", "v0.4.3")
    assert (root / "published.log").read_text() == "0.4.3 v0.4.3\n"
    code, out = _run(capsys, sdlc.cmd_publish, root)
    assert code == 0 and out["done"] == [], "a rerun after success does nothing"
    assert (root / "published.log").read_text() == "0.4.3 v0.4.3\n"


def test_a_remote_that_has_moved_is_refused_before_the_command(tmp_path: Path, capsys) -> None:
    root, remote = _released(tmp_path, capsys, "touch published")
    other = tmp_path / "other"
    _git(tmp_path, "clone", "-q", str(remote), str(other))
    (other / "theirs.txt").write_text("x\n")
    _git(other, "add", "-A")
    _git(other, "-c", "user.name=o", "-c", "user.email=o@o", "commit", "-q", "-m", "theirs")
    _git(other, "push", "-q", "origin", "main")
    code, out = _run(capsys, sdlc.cmd_publish, root)
    assert code == 1 and out["refusals"][0].startswith("push main failed")
    assert out["skipped"] == ["push main", "push tag", "publish command"]
    assert not (root / "published").exists() and _git(remote, "tag") == "v0.4.2"


def test_a_failed_command_is_rerun_alone(tmp_path: Path, capsys) -> None:
    root, remote = _released(tmp_path, capsys, "test -f go && echo ran >> published.log")
    code, out = _run(capsys, sdlc.cmd_publish, root)
    assert code == 1 and out["done"] == ["push main", "push tag"]
    assert "release.publish exited 1" in out["refusals"][0]
    (root / "go").write_text("")
    code, out = _run(capsys, sdlc.cmd_publish, root)
    assert code == 0 and out["done"] == ["publish command", "push notes"]
    assert out["skipped"] == ["push main (already done)", "push tag (already done)"]
    assert (root / "published.log").read_text() == "ran\n"


def test_a_bad_tag_template_is_refused_not_raised(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path, config=CONFIG + 'tag = "v{ver}"\n')
    _close(root, "002-reopen-drafts", "patch")
    assert "may hold only {version}" in _unreleased(root)["problems"][0]
    for fn in (sdlc.cmd_release, sdlc.cmd_publish):
        code, out = _run(capsys, fn, root)
        assert code == 1 and any("may hold only {version}" in r for r in out["refusals"])


def test_publish_refuses_when_main_has_moved_past_the_release(tmp_path: Path, capsys) -> None:
    root, remote = _released(tmp_path, capsys)
    _close(root, "003-export-totals", "patch")
    code, out = _run(capsys, sdlc.cmd_publish, root)
    assert code == 1 and "main has moved past v0.4.3" in out["refusals"][0]
    assert _git(remote, "tag") == "v0.4.2"


def _ref(root: Path, ref: str) -> str | None:
    found = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "-q", "--verify", ref], capture_output=True, text=True
    )
    return found.stdout.strip() or None


def test_publish_pushes_the_published_note(tmp_path: Path, capsys) -> None:
    root, remote = _released(tmp_path, capsys, "true")
    code, out = _run(capsys, sdlc.cmd_publish, root, True)
    assert out["will_run"] == ["push main", "push tag", "publish command", "push notes"]
    assert _ref(remote, "refs/notes/sdlc") is None, "--check pushes no notes"
    code, out = _run(capsys, sdlc.cmd_publish, root)
    assert code == 0 and out["done"] == ["push main", "push tag", "publish command", "push notes"]
    assert _ref(remote, "refs/notes/sdlc") == _ref(root, "refs/notes/sdlc") is not None
    code, out = _run(capsys, sdlc.cmd_publish, root)
    assert code == 0 and out["done"] == [] and "push notes (already done)" in out["skipped"]


def test_a_refused_notes_push_does_not_fail_publish(tmp_path: Path, capsys) -> None:
    root, remote = _released(tmp_path, capsys, "true")
    hook = remote / "hooks" / "pre-receive"
    hook.write_text(
        "#!/bin/sh\nwhile read old new ref; do case $ref in refs/notes/*)\n"
        "  echo no notes here >&2; exit 1;; esac; done\n",
        encoding="utf-8",
    )
    hook.chmod(0o755)
    code, out = _run(capsys, sdlc.cmd_publish, root)
    assert code == 0 and out["refusals"] == []
    assert out["done"] == ["push main", "push tag", "publish command"]
    assert "no notes here" in out["notes_push_failed"]
    assert _ref(remote, "refs/notes/sdlc") is None
    assert _git(remote, "rev-parse", "v0.4.3") == _git(root, "rev-parse", "v0.4.3")


def test_a_second_clone_skips_the_upload_another_made(tmp_path: Path, capsys) -> None:
    uploads = tmp_path / "uploads.log"
    root, remote = _released(tmp_path, capsys, f"echo {{tag}} >> '{uploads.as_posix()}'")
    code, out = _run(capsys, sdlc.cmd_publish, root)
    assert code == 0, out["refusals"]
    assert uploads.read_text() == "v0.4.3\n"
    other = tmp_path / "other"
    _git(tmp_path, "clone", "-q", str(remote), str(other))
    assert _ref(other, "refs/notes/sdlc") is None, "a clone doesn't fetch notes"
    code, out = _run(capsys, sdlc.cmd_publish, other)
    assert code == 0, out["refusals"]
    assert uploads.read_text() == "v0.4.3\n", "the upload isn't run a second time"
    assert "publish command (already done)" in out["skipped"] and out["done"] == []
    assert "notes_fetch_failed" not in out


def test_a_second_clone_s_own_notes_survive_the_fetch(tmp_path: Path, capsys) -> None:
    """Local notes the remote doesn't hold (a push it refused) are merged, never overwritten."""
    root, remote = _released(tmp_path, capsys, "true")
    assert sdlc.cmd_publish(root) == 0
    capsys.readouterr()
    other = tmp_path / "other"
    _git(tmp_path, "clone", "-q", str(remote), str(other))
    _git(other, "notes", "--ref", "sdlc", "add", "-m", "published", "v0.4.2")
    code, out = _run(capsys, sdlc.cmd_publish, other)
    assert code == 0 and "publish command (already done)" in out["skipped"], out
    assert _git(other, "notes", "--ref", "sdlc", "show", "v0.4.2") == "published"
    assert out["done"] == ["push notes"], "the merged notes go back to the remote"


def test_publish_without_a_command_moves_no_notes(tmp_path: Path, capsys) -> None:
    root, remote = _released(tmp_path, capsys)
    _git(root, "notes", "--ref", "sdlc", "add", "-m", "published", "v0.4.2")
    code, out = _run(capsys, sdlc.cmd_publish, root, True)
    assert "push notes" not in out["will_run"]
    code, out = _run(capsys, sdlc.cmd_publish, root)
    assert code == 0 and out["done"] == ["push main", "push tag"]
    assert _ref(remote, "refs/notes/sdlc") is None
    assert _ref(root, "refs/notes/sdlc-remote") is None


# ---------------------------------------------------------------- status


def _status(root: Path, capsys, monkeypatch) -> str:
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    sdlc.main()
    return capsys.readouterr().out


def test_status_shows_what_is_unreleased(tmp_path: Path, capsys, monkeypatch) -> None:
    root = _repo(tmp_path)
    _close(root, "002-reopen-drafts", "minor")
    out = _status(root, capsys, monkeypatch)
    assert "■ Unreleased: 1\n    since v0.4.2 → 0.5.0 (minor)  not due: 1 of 5 minor changes" in out
    assert "002  reopen-drafts" in out
    assert "Release due" not in out


def test_status_says_release_due_once_the_batch_is_big_enough(tmp_path, capsys, monkeypatch):
    root = _repo(tmp_path, config=CONFIG + "due_after_changes = 2\n")
    _close(root, "002-reopen-drafts", "minor")
    _close(root, "003-export-totals", "patch")
    assert "Release due" not in _status(root, capsys, monkeypatch)
    _close(root, "004-keep-drafts", "minor")
    out = _status(root, capsys, monkeypatch)
    assert "since v0.4.2 → 0.5.0 (minor)  /sdlc:release" in out
    assert "■ Release due: 2 changes of minor impact or higher  /sdlc:release" in out


PLANNED = "# Direction\n\n## Next major release\n\n{text}\n\n## Dropped findings\n\nNone.\n"
PROMPT = sdlc._section(
    (ROOT / "templates" / "direction.md").read_text(encoding="utf-8"), "Next major release"
)


@pytest.mark.parametrize(
    "doc, text",
    [
        (None, None),
        (b"\xff\xfe not text", None),
        (b"# Direction\n\n## Goals\n\n- G1. Fewer lost drafts\n", None),
        (PLANNED.format(text="").encode(), None),
        (PLANNED.format(text=PROMPT).encode(), None),
        (PLANNED.format(text="None planned.").encode(), "None planned."),
        (PLANNED.format(text="Shared drafts.\n\nAfter M2, `<sync>` first.").encode(),
         "Shared drafts.\n\nAfter M2, `<sync>` first."),
    ],
    ids=["no-doc", "unreadable", "no-section", "empty", "the-prompt", "none-planned", "filled"],
)  # fmt: skip
def test_check_shows_the_next_major_release_the_direction_doc_plans(
    tmp_path: Path, capsys, doc, text
) -> None:
    """546 R13: the section as written beside the version, and null with nothing to show; never a
    refusal, nor another version."""
    root = _repo(tmp_path)
    if doc is not None:
        (root / ".sdlc" / "DIRECTION.md").write_bytes(doc)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "direction")
    _close(root, "002-reopen-drafts", "breaking")
    code, out = _run(capsys, sdlc.cmd_release, root, True)
    want = {"path": ".sdlc/DIRECTION.md", "text": text} if text else None
    assert (code, out["refusals"], out["next"]) == (0, [], "0.5.0"), out
    assert out["next_major"] == want


def _noted(*impacts: str) -> list[dict]:
    return [{"id": f"{i:03}", "title": f"Change {i}", "slug": "x", "impact": imp}
            for i, imp in enumerate(impacts, 1)]  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize(
    "impacts, github, notes",
    [
        (
            ("minor", "breaking", "none", "breaking", "patch"),
            True,
            "**Breaking changes**\n\n"
            "- 002 Change 2 (breaking) #2\n"
            "- 004 Change 4 (breaking) #4\n\n"
            "**Other changes**\n\n"
            "- 001 Change 1 (minor) #1\n"
            "- 003 Change 3 (none) #3\n"
            "- 005 Change 5 (patch) #5",
        ),
        (("breaking",), False, "**Breaking changes**\n\n- 001 Change 1 (breaking)"),
        (("minor", "patch"), False, "- 001 Change 1 (minor)\n- 002 Change 2 (patch)"),
    ],
    ids=["both", "only-breaking", "none-breaking"],
)
def test_the_notes_lead_with_the_breaking_changes(impacts, github, notes) -> None:
    """546 R10: under a heading of their own, each change still on its one line; with none, the
    notes are the plain list."""
    assert sdlc.release_notes(_noted(*impacts), github) == notes


def test_the_breaking_heading_reaches_the_tag_the_commit_and_the_changelog(
    tmp_path: Path, capsys
) -> None:
    """546 R11: git strips a line opening with `#` from a tag's message, so the heading is bold."""
    root = _repo(tmp_path, "2.1.0", CONFIG + 'changelog = "CHANGELOG.md"\n')
    _close(root, "002-reopen-drafts", "minor")
    _close(root, "003-drop-the-export", "breaking")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0 and out["next"] == "2.2.0", out
    heads = ["**Breaking changes**", "**Other changes**"]
    for text in (
        _git(root, "tag", "-l", "--format=%(contents)", "v2.2.0"),
        _git(root, "log", "-1", "--format=%B"),
        (root / "CHANGELOG.md").read_text(encoding="utf-8"),
    ):
        assert [ln for ln in text.splitlines() if ln.startswith("**")] == heads, text
        assert text.index("003 drop") < text.index("002 reopen"), text


def _changes(*impacts: str, closed: str = "2026-11-01") -> list[dict]:
    return [{"id": f"{i:03}", "impact": imp, "close_date": closed} for i, imp in enumerate(impacts)]


RULES = {"due_after_changes": 5, "due_after_days": 14}


@pytest.mark.portable
def test_a_release_is_due_at_five_minor_changes_and_not_before() -> None:
    today = date(2026, 11, 2)
    below = sdlc.release_due(_changes("minor", "minor", "minor", "minor", "patch"), RULES, today)
    assert below == {"due": False, "why": [], "minor": 4, "oldest": 1}
    at = sdlc.release_due(_changes("minor", "minor", "minor", "breaking", "minor"), RULES, today)
    assert at["due"] and "5 changes of minor impact or higher" in at["why"]


@pytest.mark.portable
def test_one_breaking_change_is_due_alone() -> None:
    """546 R8."""
    rules = {**RULES, "due_after_changes": 0}
    out = sdlc.release_due(_changes("breaking"), rules, date(2026, 11, 2))
    assert out["due"] and out["why"] == ["breaking change 000"]


@pytest.mark.portable
def test_a_batch_two_weeks_old_is_due_and_a_landed_change_has_no_age() -> None:
    batch = [*_changes("none", closed="2026-11-01"), {"id": "009", "impact": "patch"}]
    assert sdlc.release_due(batch, RULES, date(2026, 11, 14))["due"] is False
    out = sdlc.release_due(batch, RULES, date(2026, 11, 15))
    assert out["why"] == ["the oldest closed 14d ago"] and out["oldest"] == 14


@pytest.mark.portable
def test_a_rule_at_zero_is_off() -> None:
    off = {"due_after_changes": 0, "due_after_days": 0}
    out = sdlc.release_due(_changes(*["minor"] * 9, closed="2026-01-01"), off, date(2026, 11, 2))
    assert out["due"] is False


def test_status_leaves_the_section_out_where_releasing_isnt_set_up(tmp_path, capsys, monkeypatch):
    root = _repo(tmp_path, config="")
    assert "Unreleased" not in _status(root, capsys, monkeypatch)
    _close(root, "002-reopen-drafts", "minor")
    out = _status(root, capsys, monkeypatch)
    assert "■ Unreleased: 1\n    set release.version_files" in out


def test_the_release_that_makes_a_retrospective_due_says_so(tmp_path, capsys, monkeypatch) -> None:
    """The repo starts tagged v0.4.2: one release, so nothing is due. The second makes two since
    the start, which both `release`'s report and `status` say, and neither runs anything."""
    root = _repo(tmp_path)
    _close(root, "002-reopen-drafts", "minor")
    assert "Retro due" not in _status(root, capsys, monkeypatch)
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0, out["refusals"]
    assert out["retro_due"]["due"] and out["retro_due"]["releases"] == ["v0.4.2", "v0.5.0"]
    status = _status(root, capsys, monkeypatch)
    assert "■ Retro due: 2 releases since the start, with none yet (v0.4.2, v0.5.0)" in status
    assert "/sdlc:retro" in status


def test_release_check_leaves_the_due_state_out(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    _close(root, "002-reopen-drafts", "minor")
    code, out = _run(capsys, sdlc.cmd_release, root, True)
    assert code == 0 and "retro_due" not in out


# ---------------------------------------------------------------- preparing the upload


def _prepared(tmp_path: Path, prepare: str, publish: str | None = None) -> Path:
    """A repo with `release.prepare` (and maybe `release.publish`) set and a patch to release."""
    config = CONFIG + f"prepare = {json.dumps(prepare)}\n"
    config += f"publish = {json.dumps(publish)}\n" if publish else ""
    root = _repo(tmp_path, config=config)
    _close(root, "002-reopen-drafts", "patch")
    return root


BUILD = "mkdir -p dist && touch dist/pkg-{version}.tgz && ls dist"


def test_prepare_runs_after_the_bump_and_its_output_is_noted_on_the_tag(tmp_path, capsys):
    root = _prepared(tmp_path, BUILD)
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0, out["refusals"]
    assert out["done"] == ["version files", "prepare", "commit", "tag", "note"]
    assert out["prepare"] == "mkdir -p dist && touch dist/pkg-0.4.3.tgz && ls dist"
    assert out["prepared"] == "pkg-0.4.3.tgz"
    assert _git(root, "notes", "--ref", sdlc.PREPARED_REF, "show", "v0.4.3") == "pkg-0.4.3.tgz"
    assert _git(root, "notes", "--ref", "sdlc", "list") == "", "publish's own note untouched"
    changed = _git(root, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert sorted(changed) == ["pkg.json", "pyproject.toml"], "the build is never committed"


def test_prepare_runs_after_after_bump(tmp_path: Path, capsys) -> None:
    config = CONFIG + 'after_bump = "true"\nprepare = "echo built"\n'
    root = _repo(tmp_path, config=config)
    _close(root, "002-reopen-drafts", "patch")
    code, out = _run(capsys, sdlc.cmd_release, root, True)
    assert code == 0
    assert out["skipped"] == [
        "version files (--check)", "after bump (--check)", "prepare (--check)",
        "commit (--check)", "tag (--check)", "note (--check)",
    ]  # fmt: skip
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert out["done"] == ["version files", "after bump", "prepare", "commit", "tag", "note"]


def test_check_shows_prepare_and_runs_nothing(tmp_path: Path, capsys) -> None:
    root = _prepared(tmp_path, "touch ran")
    code, out = _run(capsys, sdlc.cmd_release, root, True)
    assert code == 0 and out["prepare"] == "touch ran" and not (root / "ran").exists()


def test_a_prepare_that_changes_a_tracked_file_is_refused_and_put_back(tmp_path, capsys):
    root = _prepared(tmp_path, "echo x >> README.md")
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    _git(root, "add", "README.md")
    _git(root, "commit", "-q", "-m", "a readme")
    head = _git(root, "rev-parse", "HEAD")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 1
    assert out["refusals"] == [
        "prepare failed: release.prepare changed tracked files: README.md; build into an "
        "untracked or ignored path"
    ]
    assert "prepared" not in out
    assert _git(root, "rev-parse", "HEAD") == head and _git(root, "tag", "-l", "v0.4.3") == ""
    assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""


def test_a_failed_prepare_puts_everything_back_and_release_runs_again(tmp_path, capsys):
    root = _prepared(tmp_path, "test -f go || (echo broke >&2; exit 1)")
    head = _git(root, "rev-parse", "HEAD")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 1
    assert out["refusals"] == ["prepare failed: release.prepare exited 1: broke"]
    assert out["skipped"] == ["prepare", "commit", "tag", "note"]
    assert _git(root, "rev-parse", "HEAD") == head and _git(root, "tag", "-l", "v0.4.3") == ""
    assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""
    (root / "go").write_text("")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0, out["refusals"]


def test_only_the_end_of_a_long_prepare_is_kept(tmp_path: Path, capsys) -> None:
    root = _prepared(tmp_path, "seq 1 100")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0, out["refusals"]
    assert out["prepared"].splitlines() == [str(n) for n in range(61, 101)]


def test_a_prepare_that_asks_for_input_fails_at_once(tmp_path: Path, capsys) -> None:
    root = _prepared(tmp_path, "read answer")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 1 and "release.prepare exited 1" in out["refusals"][0]


def test_prepare_stays_out_of_the_report_when_unset(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    _close(root, "002-reopen-drafts", "patch")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0 and "prepare" not in out and "prepared" not in out
    assert out["done"] == ["version files", "commit", "tag"]


def _remote(tmp_path: Path, root: Path) -> Path:
    remote = tmp_path / "remote.git"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(remote))
    _git(root, "remote", "add", "origin", str(remote))
    _git(root, "push", "-q", "origin", "main", "v0.4.2")
    return remote


def test_publish_shows_what_release_prepared(tmp_path: Path, capsys) -> None:
    root = _prepared(tmp_path, BUILD, publish="ls dist > uploaded.log")
    _remote(tmp_path, root)
    assert sdlc.cmd_release(root) == 0
    capsys.readouterr()
    code, out = _run(capsys, sdlc.cmd_publish, root, True)
    assert code == 0 and out["prepared"] == "pkg-0.4.3.tgz"
    code, out = _run(capsys, sdlc.cmd_publish, root)
    assert code == 0, out["refusals"]
    assert out["prepared"] == "pkg-0.4.3.tgz" and out["done"][-2:] == [
        "publish command",
        "push notes",
    ]
    assert (root / "uploaded.log").read_text() == "pkg-0.4.3.tgz\n"


def test_publish_with_nothing_prepared_says_none(tmp_path: Path, capsys) -> None:
    root, _ = _released(tmp_path, capsys, "touch published")
    code, out = _run(capsys, sdlc.cmd_publish, root, True)
    assert code == 0 and out["prepared"] is None


def test_a_publish_command_that_asks_for_input_fails_at_once(tmp_path: Path, capsys) -> None:
    root, _ = _released(tmp_path, capsys, "read answer && touch published")
    code, out = _run(capsys, sdlc.cmd_publish, root)
    assert code == 1 and "release.publish exited 1" in out["refusals"][0]
    assert not (root / "published").exists()


@pytest.mark.parametrize("key", ["after_bump", "prepare"])
def test_a_stray_brace_in_a_release_command_is_refused_not_raised(tmp_path, capsys, key):
    root = _repo(tmp_path, config=CONFIG + f"{key} = {json.dumps('echo ${HOME}')}\n")
    _close(root, "002-reopen-drafts", "patch")
    code, out = _run(capsys, sdlc.cmd_release, root, True)
    assert code == 1
    assert out["refusals"] == [
        f"release.{key} may hold only {{version}} and {{tag}}: write a brace the shell needs as "
        "{{ or }}"
    ]


def test_a_doubled_brace_reaches_the_shell_as_one(tmp_path: Path, capsys) -> None:
    root = _prepared(tmp_path, "echo ${{HOME}} {version}")
    code, out = _run(capsys, sdlc.cmd_release, root, True)
    assert code == 0 and out["prepare"] == "echo ${HOME} 0.4.3"


def test_a_stray_brace_in_the_publish_command_is_refused_not_raised(tmp_path, capsys):
    root, _ = _released(tmp_path, capsys, "echo ${HOME}")
    code, out = _run(capsys, sdlc.cmd_publish, root, True)
    assert code == 1 and out["refusals"] == [
        "release.publish may hold only {version} and {tag}: write a brace the shell needs as "
        "{{ or }}"
    ]


def test_a_prepare_that_edits_a_file_the_release_changed_is_refused(tmp_path, capsys):
    root = _prepared(tmp_path, "echo extra >> pkg.json")
    head = _git(root, "rev-parse", "HEAD")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 1
    assert out["refusals"] == [
        "prepare failed: release.prepare changed tracked files: pkg.json; build into an "
        "untracked or ignored path"
    ]
    assert _git(root, "rev-parse", "HEAD") == head and _git(root, "tag", "-l", "v0.4.3") == ""
    assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""


# ---------------------------------------------------------------- putting it back


def test_a_failed_after_bump_unstages_what_it_staged(tmp_path: Path, capsys) -> None:
    root = _locked(tmp_path, "echo x >> uv.lock; git add uv.lock; exit 1")
    head = _git(root, "rev-parse", "HEAD")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 1 and "uv.lock" in out["files"]
    assert _git(root, "rev-parse", "HEAD") == head
    assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""


def test_a_failed_after_bump_leaves_a_new_file_it_staged_untracked(tmp_path: Path, capsys):
    root = _locked(tmp_path, "touch new.txt; git add new.txt; exit 1")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 1
    assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""
    assert (root / "new.txt").exists() and "new.txt" in out["untracked"]
    assert '"0.4.2"' in (root / "pkg.json").read_text(encoding="utf-8")


def test_a_failed_prepare_names_a_new_file_after_bump_staged(tmp_path: Path, capsys) -> None:
    """Restore unstages it into an untracked file after after-bump's report was taken."""
    config = CONFIG + 'after_bump = "touch new.txt; git add new.txt"\nprepare = "exit 1"\n'
    root = _repo(tmp_path, config=config)
    _close(root, "002-reopen-drafts", "patch")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 1 and out["refusals"][0].startswith("prepare failed")
    assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""
    assert (root / "new.txt").exists() and out["untracked"] == ["new.txt"]


def test_a_prepare_that_stages_a_file_is_refused_and_unstaged(tmp_path: Path, capsys) -> None:
    root = _prepared(tmp_path, "echo x >> README.md; git add README.md")
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    _git(root, "add", "README.md")
    _git(root, "commit", "-q", "-m", "a readme")
    head = _git(root, "rev-parse", "HEAD")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 1 and "README.md" in out["refusals"][0]
    assert _git(root, "rev-parse", "HEAD") == head
    assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""


def test_a_failed_release_removes_the_changelog_it_created(tmp_path: Path, capsys) -> None:
    config = CONFIG + 'changelog = "CHANGELOG.md"\nafter_bump = "exit 1"\n'
    root = _repo(tmp_path, config=config)
    _close(root, "002-reopen-drafts", "patch")
    code, _ = _run(capsys, sdlc.cmd_release, root)
    assert code == 1 and not (root / "CHANGELOG.md").exists()
    fixed = CONFIG + 'changelog = "CHANGELOG.md"\n'
    (root / ".sdlc" / "config.toml").write_text(fixed, encoding="utf-8")
    _git(root, "commit", "-q", "-am", "after_bump fixed")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0, out["refusals"]
    assert (root / "CHANGELOG.md").read_text(encoding="utf-8").count("## 0.4.3") == 1


# ---------------------------------------------------------------- a name that isn't UTF-8 (593)

# `caf\xe9.lock`, as Python holds the bytes: the release must hand git back these bytes.
ODD = "caf\udce9.lock"
ODD_SH = "$(printf 'caf\\351.lock')"
# What each command does to the file: on disk, or, where the disk refuses the name, in git's
# index alone, the way a sparse checkout holds a path it never writes.
ODD_STEPS = {
    ("after_bump", "disk"): f'echo {{version}} >> "{ODD_SH}" && git add -A',
    ("after_bump", "index"): "git update-index --cacheinfo "
    f"100644,$(echo {{version}} | git hash-object -w --stdin),{ODD_SH}",
    ("prepare", "disk"): f'echo x >> "{ODD_SH}"',
    ("prepare", "index"): "git update-index --cacheinfo "
    f"100644,$(echo x | git hash-object -w --stdin),{ODD_SH}",
}


def odd_name(root: Path, where: str) -> None:
    """Commit a tracked file named `ODD`: on disk, skipped where the filesystem refuses the name
    (macOS's does), or held in git's index alone (`skip-worktree`), which every disk takes."""
    if where == "disk":
        try:
            (root / ODD).write_text("old\n", encoding="utf-8")
        except OSError as e:
            pytest.skip(f"this filesystem refuses a name that isn't UTF-8: {e}")
        _git(root, "add", "-A")
    else:
        blob = subprocess.run(
            ["git", "-C", str(root), "hash-object", "-w", "--stdin"], input=b"old\n",
            capture_output=True, check=True,
        ).stdout.decode("ascii").strip()  # fmt: skip
        _git(root, "update-index", "--add", "--cacheinfo", f"100644,{blob},{ODD}")
        _git(root, "update-index", "--skip-worktree", ODD)
    _git(root, "commit", "-q", "-m", "an odd name")


def odd_text(root: Path, rev: str) -> str:
    return subprocess.run(
        ["git", "-C", str(root), "cat-file", "blob", f"{rev}:{ODD}"], capture_output=True,
        check=True,
    ).stdout.decode("ascii")  # fmt: skip


@pytest.mark.parametrize("where", ["disk", "index"])
def test_a_tracked_name_that_isn_t_utf_8_is_released(tmp_path, capsys, where) -> None:
    """593: `after_bump` stages a file whose name isn't UTF-8: the release reads the name, hands it
    back to git as the same bytes, commits it, and prints it as JSON's escape. Held in the index
    alone, the file isn't on disk for the release's `git add`, which commits it gone: git still
    matched the name."""
    root = _locked(tmp_path, ODD_STEPS["after_bump", where])
    odd_name(root, where)
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0, out["refusals"]
    assert ODD in out["files"]
    assert '"caf\\351.lock"' in _git(root, "show", "--name-only", "--format=", "HEAD")
    if where == "disk":
        assert odd_text(root, "HEAD") == "old\n0.4.3\n"
        assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""


@pytest.mark.parametrize("where", ["disk", "index"])
def test_a_prepare_touching_a_name_that_isn_t_utf_8_is_put_back(tmp_path, capsys, where) -> None:
    """593: `prepare` changes a tracked file whose name isn't UTF-8: it is put back by its own
    bytes and refused by name, and the release's files with it."""
    root = _prepared(tmp_path, ODD_STEPS["prepare", where])
    odd_name(root, where)
    head = _git(root, "rev-parse", "HEAD")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 1 and out["refusals"] == [
        f"prepare failed: release.prepare changed tracked files: {ODD}; build into an "
        "untracked or ignored path"
    ]
    assert _git(root, "rev-parse", "HEAD") == head and _git(root, "tag", "-l", "v0.4.3") == ""
    assert _git(root, "diff", "--cached", "--name-only", "HEAD") == ""
    if where == "disk":  # held in the index alone, it has no text to check out
        assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""
        assert (root / ODD).read_text(encoding="utf-8") == "old\n"


def test_git_answers_none_when_its_error_names_a_path_that_isn_t_utf_8(tmp_path) -> None:
    """617: git's error holds the name's raw bytes, which `_git()` throws away: it answers None
    rather than raise on decoding them."""
    root = _repo(tmp_path)
    assert sdlc._git(root, "ls-files", "--error-unmatch", "--", ODD) is None
    assert sdlc._git(root, "rev-parse", "--abbrev-ref", "HEAD") == "main"


def _bare_release(root: Path, files: list[str]):
    """What `land_release._release_unready()` reads of a release through a pull request, the
    remote's side of it standing clear."""
    from types import SimpleNamespace

    tip = _git(root, "rev-parse", "HEAD")
    return SimpleNamespace(main=root, trunk="main", tip=tip, report={"files": files})


def test_a_committed_name_that_isn_t_utf_8_is_never_unready(tmp_path, monkeypatch) -> None:
    """617: the release's committed files are read through `_git_paths()`: a name that isn't
    UTF-8 neither raises nor is reported as off the base branch."""
    root = _repo(tmp_path)
    odd_name(root, "index")
    closing, land_release = sdlc.closing, sdlc.land_release
    monkeypatch.setattr(closing, "_local_ahead", lambda r: [])
    monkeypatch.setattr(land_release, "_release_foreign", lambda r: [])
    monkeypatch.setattr(closing, "_no_rebase_merge", lambda r: None)
    (root / "pkg.json").write_text("{}\n", encoding="utf-8")
    assert land_release._release_unready(_bare_release(root, [ODD, "pkg.json"])) == []


# ------------------------------------------------------------ a name git would read as a glob (617)

GLOB_SH = "'*'"


def _globbed(tmp_path: Path, step: str, command: str) -> Path:
    """A repo with a tracked file named `*`, `step` set to `command`, a patch to release, and, once
    the patch is closed, an untracked file and an ignored one beside it."""
    root = _repo(tmp_path, config=CONFIG + f"{step} = {json.dumps(command)}\n")
    (root / "*").write_text("old\n", encoding="utf-8")
    (root / ".gitignore").write_text("secret.env\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a glob name")
    _close(root, "002-reopen-drafts", "patch")
    (root / "notes.txt").write_text("my own\n", encoding="utf-8")
    (root / "secret.env").write_text("TOKEN=1\n", encoding="utf-8")
    return root


def test_a_file_named_as_a_glob_is_released_alone(tmp_path, capsys) -> None:
    """617: `after_bump` changes a tracked file named `*`: the release commit takes that file, and
    neither the untracked file nor the ignored one beside it."""
    root = _globbed(tmp_path, "after_bump", f"echo {{version}} >> {GLOB_SH}")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0, out["refusals"]
    shown = _git(root, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert sorted(shown) == ["*", "pkg.json", "pyproject.toml"], shown
    assert (root / "notes.txt").exists() and (root / "secret.env").exists()


def test_putting_back_a_file_named_as_a_glob_leaves_the_rest(tmp_path) -> None:
    """617: `_put_back()` resets and checks out the file named `*` alone, never every file the
    pattern would match."""
    root = _globbed(tmp_path, "after_bump", "true")
    (root / "*").write_text("changed\n", encoding="utf-8")
    (root / "pkg.json").write_text("{}\n", encoding="utf-8")
    _git(root, "add", "--", "pkg.json")
    sdlc._put_back(root, ["*"])
    assert (root / "*").read_text(encoding="utf-8") == "old\n"
    assert (root / "pkg.json").read_text(encoding="utf-8") == "{}\n"
    assert _git(root, "diff", "--cached", "--name-only") == "pkg.json"


def test_reference_names_the_changelog_marker_and_the_notes_push() -> None:
    text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
    for needed in (
        "<!-- sdlc:releases -->",
        "--notes-from-tag",
        "refs/notes/sdlc`",
        "__version__",
        "`changelog.md`",
    ):
        assert needed in text, needed
