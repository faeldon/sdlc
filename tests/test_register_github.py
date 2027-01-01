"""The register on GitHub issues (558): `[register] backend = "issues"` on the base branch, with
`archive.target = "github"`, keeps every entry as a comment on a holder issue, through
`scripts/register_github.py` and the tracker's calls.

GitHub is the fake `gh` in `tests/conftest.py`, which keeps its issues in a JSON file, so these run
offline and can make any write fail after it lands.
"""

from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import threading
from datetime import UTC, datetime
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location(
        "sdlc_register_github", ROOT / "scripts" / "sdlc.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()

IDEA = """## [2026-12-01-1] [idea] Reopen drafts
Theme: drafts
Priority: high

A person can reopen a draft they closed.
"""
BUG = """## [2026-12-01-2] [bug] Saving a draft loses its title
Severity: high
After: 2026-12-01-1

The title is empty once the draft is saved.
"""
NIT = """## [2026-12-01-3] [nit] Name the drafts folder in the docs
Theme: docs
Paths: `docs/drafts.md`
Cost: S
Value: low
Raised by: 012-reopen-drafts (docs)

The docs never say where drafts are kept.
"""
NIT2 = """## [2026-12-01-4] [nit] Say how long a draft is kept
Theme: docs
Paths: `docs/drafts.md`
Cost: S
Value: low
Raised by: 012-reopen-drafts (docs)

The docs never say how long a draft is kept.
"""
ENTRIES = (IDEA, BUG, NIT, NIT2)
FILE_TEXT = "# Register\n" + "".join(f"\n{t}" for t in ENTRIES)


def _git(root: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t", *args],
        capture_output=True, text=True, check=True,
    )  # fmt: skip
    return done.stdout.strip()


def _repo(tmp_path: Path, backend: str | None = "issues", target: str = "github") -> Path:
    root = tmp_path / "repo"
    (root / ".sdlc").mkdir(parents=True)
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    config = f'[archive]\ntarget = "{target}"\n[git]\npush = []\n'
    if backend:
        config += f'[register]\nbackend = "{backend}"\n'
    (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
    return root


def _comment(n: int, cid: int, body: str, assoc: str = "OWNER", who: str = "me") -> dict:
    return {
        "body": body, "author": {"login": who}, "authorAssociation": assoc,
        "createdAt": f"2026-12-01T00:{cid:04d}",
        "url": f"https://github.com/o/r/issues/{n}#issuecomment-{cid}",
    }  # fmt: skip


def _issue(n: int, title: str, labels: list[str], body: str, comments: list[dict]) -> dict:
    return {
        "number": n, "title": title, "url": f"https://github.com/o/r/issues/{n}",
        "state": "OPEN", "labels": [{"name": x} for x in labels], "body": body,
        "comments": comments, "reason": None, "assignees": [], "blockedBy": [],
    }  # fmt: skip


def _seeded(tmp_path: Path, issues: list[dict]) -> None:
    """The fake GitHub holding `issues`, its clock past every comment they hold."""
    (tmp_path / "gh.json").write_text(
        json.dumps({"issues": issues, "calls": [], "clock": 100}), encoding="utf-8"
    )


def _holders(bug: str = BUG) -> list[dict]:
    """The register of ENTRIES as issues: the idea and the bug (`bug`) each on its own, the nits
    on one theme's issue."""
    entry = lambda n, cid, text: _comment(n, cid, sdlc.register_github.entry_comment(  # noqa: E731
        sdlc.ENTRY_RE.match(text.splitlines()[0]).group(1) + "-"
        + sdlc.ENTRY_RE.match(text.splitlines()[0]).group(2), text))  # fmt: skip
    return [
        _issue(1, "Reopen drafts", ["sdlc:idea", "theme:drafts", "priority:high"],
               "<!-- sdlc:seed:2026-12-01-1 -->\nsummary\n", [entry(1, 1, IDEA)]),
        _issue(2, "Saving a draft loses its title", ["sdlc:bug"],
               "<!-- sdlc:seed:2026-12-01-2 -->\nsummary\n", [entry(2, 2, bug)]),
        _issue(3, "Nits: docs", ["sdlc:nit", "theme:docs"], "<!-- sdlc:nits:docs -->\nsummary\n",
               [entry(3, 3, NIT), _comment(3, 4, "Nice catch.", "NONE", "stranger"),
                entry(3, 5, NIT2)]),
    ]  # fmt: skip


def _edit(root: Path, text: str) -> Path:
    path = Path(sdlc.main_root(root)) / sdlc.REGISTER_EDITS / "edit.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def _commit(root: Path, capsys, source: Path, **more) -> tuple[int, dict]:
    capsys.readouterr()
    code = sdlc.cmd_inbox_commit(root, source=source, **more)
    return code, json.loads(capsys.readouterr().out)


def _writes(state: dict) -> list[list[str]]:
    """Every call the fake GitHub took that writes."""
    verbs = (["issue", "create"], ["issue", "edit"], ["issue", "comment"], ["issue", "close"])
    return [c for c in state["calls"] if c[:2] in verbs or (c[:1] == ["api"] and "--method" in c)]


def _labels(issue: dict) -> set[str]:
    return {lb["name"] for lb in issue["labels"]}


# ---------------------------------------------------------------- R1


@pytest.mark.parametrize("backend", [None, "file"])
def test_an_unset_backend_is_the_file(tmp_path, backend) -> None:
    root = _repo(tmp_path, backend)
    assert sdlc.register_of(root) is sdlc.register_file
    assert sdlc.register_backend(root) == ("file", None)


def test_issues_without_the_github_tracker_reads_nothing(tmp_path, capsys) -> None:
    """Never the file in its place: it may be stale, or another machine's."""
    root = _repo(tmp_path, "issues", target="none")
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(FILE_TEXT, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "register")
    assert sdlc.inbox_entries(root) == []
    assert sdlc.nit_entries(root)[0] == []
    capsys.readouterr()
    assert sdlc.cmd_config(root) == 0
    said = json.loads(capsys.readouterr().out)
    assert said["register"]["backend"] == "issues"
    assert 'needs archive.target = "github"' in said["register"]["conflict"]
    assert any("register.backend" in w for w in said["warnings"])
    code, report = _commit(root, capsys, _edit(root, IDEA.replace("01-1]", "02-1]")))
    assert code == 1
    assert any('archive.target = "github"' in r for r in report["refusals"])
    vetted = sdlc.analyze(root)["problems"]
    assert any("register.backend" in p["detail"] for p in vetted)


# ---------------------------------------------------------------- R3, R4


def _entries_out(root: Path, capsys) -> str:
    capsys.readouterr()
    assert sdlc.cmd_entries(root, []) == 0
    return capsys.readouterr().out


def test_issues_and_file_read_alike(tmp_path, gh, capsys) -> None:
    from datetime import date

    files = _repo(tmp_path / "f", "file")
    (files / ".sdlc" / "work").mkdir(parents=True)
    (files / ".sdlc" / "work" / "inbox.md").write_text(FILE_TEXT, encoding="utf-8")
    issues = _repo(tmp_path, "issues")
    _seeded(tmp_path, _holders())
    assert sdlc.inbox_entries(issues) == sdlc.inbox_entries(files)
    assert [e["id"] for e in sdlc.inbox_entries(issues)] == [
        "2026-12-01-1", "2026-12-01-2", "2026-12-01-3", "2026-12-01-4",
    ]  # fmt: skip
    assert _entries_out(issues, capsys) == _entries_out(files, capsys)
    today = date(2026, 12, 25)
    ups = [
        sdlc.next_up(r, sdlc.load_config(r)[0], sdlc.analyze(r, today)["holding"], today)
        for r in (issues, files)
    ]
    assert ups[0] == ups[1]


@pytest.mark.parametrize(
    "comment, why",
    [
        (lambda: _comment(3, 9, "hi\n" + sdlc.register_github.entry_comment("2026-12-01-9", NIT)),
         "below its first line"),
        (lambda: _comment(3, 9, sdlc.register_github.entry_comment(
            "2026-12-01-9", NIT.replace("01-3]", "01-9]")), "NONE", "stranger"), "isn't a member"),
        (lambda: _comment(3, 9, sdlc.register_github.entry_comment(
            "2026-12-01-9", NIT.replace("01-3]", "01-9]") + "x" * 20001)), "longer than"),
        (lambda: _comment(3, 9, sdlc.register_github.entry_comment("2026-12-01-9", NIT)),
         "doesn't start with entry"),
        (lambda: _comment(3, 9, sdlc.register_github.entry_comment(
            "2026-12-01-9", NIT.replace("01-3]", "01-9]") + "```\n## [2026-12-01-1] [idea] X\n")),
         "leaves a fence open"),
        (lambda: _comment(3, 9, sdlc.register_github.entry_comment(
            "2026-12-01-9", NIT.replace("01-3]", "01-9]") + "\n## [2026-12-01-1] [idea] Mine\n"
            "Taken over.\n")), "more than one entry"),
        (lambda: _comment(3, 9, sdlc.register_github.retired_comment(
            "2026-12-01-1", IDEA, "→ retired: declined"), "NONE", "stranger"), "isn't a member"),
    ],
    ids=["marker-below", "stranger", "too-long", "wrong-id", "open-fence", "second-heading",
         "strangers-retired-mark"],
)  # fmt: skip
def test_a_hostile_comment_changes_no_neighbour(tmp_path, gh, comment, why) -> None:
    """Whatever a comment holds, the entries around it read as they would without it."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    clean = sdlc.inbox_entries(root)
    held = _holders()
    held[2]["comments"].insert(1, comment())
    _seeded(tmp_path, held)
    (sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_CACHE).unlink()
    got = sdlc.inbox_entries(root)
    if why == "more than one entry":
        clean.append({**sdlc.parse_entries(NIT.replace("01-3]", "01-9]"))[0]})
        clean.sort(key=lambda e: sdlc.register_github._order(e["id"]))
    assert got == clean
    found = sdlc.register_github.problems(root)
    assert any(why in p and "#3" in p for p in found), found
    assert any(why in p["detail"] for p in sdlc.analyze(root)["problems"])


def test_an_entry_on_an_issue_with_no_seed_label_is_never_read() -> None:
    """R4: a member's entry comment on an issue that carries no seed label (one whose label was
    taken off, say) is no entry, whatever listing handed the issue over."""
    rg = sdlc.register_github
    comment = {"id": 7, "body": rg.entry_comment("2026-12-01-1", IDEA), "association": "OWNER",
               "author": "me", "created": "2026-12-01T00:00"}  # fmt: skip
    holder = {"number": 1, "url": "u", "state": "OPEN", "body": "<!-- sdlc:seed:2026-12-01-1 -->",
              "comments": [comment]}  # fmt: skip
    assert list(rg.view([{**holder, "labels": ["sdlc:idea"]}])["entries"]) == ["2026-12-01-1"]
    assert rg.view([{**holder, "labels": ["enhancement"]}])["entries"] == {}


# ---------------------------------------------------------------- R5


def test_filing_on_issues_commits_nothing(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    head, status = _git(root, "rev-parse", "HEAD"), _git(root, "status", "--porcelain")
    code, report = _commit(root, capsys, _edit(root, IDEA + "\n" + BUG + "\n" + NIT))
    assert code == 0, report
    assert report["commit"] is None
    assert [(e["action"], e["id"]) for e in report["entries"]] == [
        ("File", "2026-12-01-1"), ("File", "2026-12-01-2"), ("File", "2026-12-01-3"),
    ]  # fmt: skip
    assert _git(root, "rev-parse", "HEAD") == head
    assert _git(root, "status", "--porcelain") == status
    issues = {i["title"]: i for i in gh()["issues"]}
    assert set(issues) == {"Reopen drafts", "Saving a draft loses its title", "Nits: docs"}
    assert _labels(issues["Reopen drafts"]) == {"sdlc:idea", "theme:drafts", "priority:high"}
    assert _labels(issues["Saving a draft loses its title"]) == {"sdlc:bug"}
    assert _labels(issues["Nits: docs"]) == {"sdlc:nit", "theme:docs"}
    assert "<!-- sdlc:seed:2026-12-01-1 -->" in issues["Reopen drafts"]["body"]
    [entry] = issues["Reopen drafts"]["comments"]
    assert entry["body"] == "<!-- sdlc:entry:2026-12-01-1 -->\n" + IDEA
    # The bug waits on the idea, so GitHub shows it blocked by the idea's issue.
    bug = issues["Saving a draft loses its title"]
    assert bug["blockedBy"] == [issues["Reopen drafts"]["number"]]
    assert {i["url"] for i in gh()["issues"]} == {i["url"] for i in report["issues"]}
    assert [e["id"] for e in sdlc.inbox_entries(root)] == [
        "2026-12-01-1", "2026-12-01-2", "2026-12-01-3"]  # fmt: skip


def test_a_nit_goes_on_its_themes_open_issue(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    assert _commit(root, capsys, _edit(root, NIT))[0] == 0
    assert _commit(root, capsys, _edit(root, NIT2))[0] == 0
    [holder] = gh()["issues"]
    assert holder["title"] == "Nits: docs"
    assert [c["body"].splitlines()[0] for c in holder["comments"]] == [
        "<!-- sdlc:entry:2026-12-01-3 -->", "<!-- sdlc:entry:2026-12-01-4 -->"]  # fmt: skip
    assert "Open: 2026-12-01-3, 2026-12-01-4." in holder["body"]
    ui = NIT.replace("01-3]", "01-5]").replace("Theme: docs", "Theme: ui")
    assert _commit(root, capsys, _edit(root, ui))[0] == 0
    assert {i["title"] for i in gh()["issues"]} == {"Nits: docs", "Nits: ui"}


def test_a_refusal_writes_nothing_on_github(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    code, report = _commit(
        root, capsys, _edit(root, IDEA.replace("A person can reopen a draft they closed.\n", ""))
    )
    assert code == 1 and any("no line of description" in r for r in report["refusals"])
    assert _writes(gh()) == []


# ---------------------------------------------------------------- R6, R7


def test_an_edit_on_issues_keeps_its_place(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    edited = IDEA.replace("they closed.", "they closed, from the list.")
    code, report = _commit(root, capsys, _edit(root, "Update 2026-12-01-1\n\n" + edited))
    assert code == 0, report
    issues = {i["number"]: i for i in gh()["issues"]}
    assert issues[1]["comments"][0]["body"] == "<!-- sdlc:entry:2026-12-01-1 -->\n" + edited
    assert len(issues[1]["comments"]) == 1
    code, report = _commit(root, capsys, _edit(root, "Set 2026-12-01-1 Priority: low\n"))
    assert code == 0, report
    assert _labels({i["number"]: i for i in gh()["issues"]}[1]) == {
        "sdlc:idea", "theme:drafts", "priority:low"}  # fmt: skip
    # A nit whose theme changes moves to that theme's issue, marked moved on the old one.
    code, report = _commit(root, capsys, _edit(root, "Set 2026-12-01-3 Theme: ui\n"))
    assert code == 0, report
    issues = {i["title"]: i for i in gh()["issues"]}
    assert issues["Nits: ui"]["comments"][0]["body"].startswith("<!-- sdlc:entry:2026-12-01-3 -->")
    moved = issues["Nits: docs"]["comments"][0]["body"]
    assert moved.startswith("<!-- sdlc:moved:2026-12-01-3 -->\n→ moved to #")
    assert [e["id"] for e in sdlc.inbox_entries(root)] == [
        "2026-12-01-1", "2026-12-01-2", "2026-12-01-3", "2026-12-01-4"]  # fmt: skip
    assert sdlc.entry_theme(sdlc.inbox_entries(root)[2]) == "ui"


def test_a_retag_across_the_nit_line_moves_the_entry(tmp_path, gh, capsys) -> None:
    """A nit retagged an idea leaves its theme's issue for one of its own; a bug retagged a nit
    leaves its own issue, closed, for its theme's. Neither relabels an issue another entry holds."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    idea = "## [2026-12-01-3] [idea] Name the drafts folder in the docs\nTheme: docs\n\nWhere.\n"
    code, report = _commit(root, capsys, _edit(root, "Update 2026-12-01-3\n\n" + idea))
    assert code == 0, report
    issues = _issues(gh())
    assert _labels(issues[3]) == {"sdlc:nit", "theme:docs"} and issues[3]["state"] == "OPEN"
    assert issues[3]["comments"][0]["body"].startswith("<!-- sdlc:moved:2026-12-01-3 -->")
    assert "Open: 2026-12-01-4." in issues[3]["body"]
    assert _labels(issues[4]) == {"sdlc:idea", "theme:docs"}
    assert issues[4]["body"].startswith("<!-- sdlc:seed:2026-12-01-3 -->")
    nit = BUG.replace("[bug]", "[nit]").replace("Severity: high\nAfter: 2026-12-01-1\n", NIT.split(
        "\n", 1)[1].split("\n\n")[0] + "\n")  # fmt: skip
    code, report = _commit(root, capsys, _edit(root, "Update 2026-12-01-2\n\n" + nit))
    assert code == 0, report
    issues = _issues(gh())
    assert issues[2]["state"] == "CLOSED" and issues[2]["reason"] == "not planned"
    assert issues[2]["comments"][0]["body"].startswith("<!-- sdlc:moved:2026-12-01-2 -->")
    assert "Open: 2026-12-01-2, 2026-12-01-4." in issues[3]["body"]
    kinds = {e["id"]: sdlc.entry_kind(e) for e in sdlc.inbox_entries(root)}
    assert kinds == {"2026-12-01-1": "idea", "2026-12-01-2": "nit", "2026-12-01-3": "idea",
                     "2026-12-01-4": "nit"}  # fmt: skip


def test_retiring_on_issues(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    code, report = _commit(root, capsys, _edit(root, "Retire 2026-12-01-1: declined\n"))
    assert code == 0, report
    issue = {i["number"]: i for i in gh()["issues"]}[1]
    assert issue["state"] == "CLOSED" and issue["reason"] == "not planned"
    assert "sdlc:idea" not in _labels(issue)
    assert issue["comments"][0]["body"].startswith(
        "<!-- sdlc:retired:2026-12-01-1 -->\n→ retired: declined\n\n## [2026-12-01-1]"
    )
    # A nit: its theme's issue stays open while it holds another.
    code, report = _commit(root, capsys, _edit(root, "Retire 2026-12-01-3: stale\n"))
    assert code == 0, report
    nits = {i["number"]: i for i in gh()["issues"]}[3]
    assert nits["state"] == "OPEN" and "Open: 2026-12-01-4." in nits["body"]
    code, report = _commit(root, capsys, _edit(root, "Retire 2026-12-01-4: wontfix\n"))
    assert code == 0, report
    assert {i["number"]: i for i in gh()["issues"]}[3]["state"] == "CLOSED"
    assert [e["id"] for e in sdlc.inbox_entries(root)] == ["2026-12-01-2"]


def test_a_claimed_nit_is_still_refused_on_issues(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    change = root / ".sdlc" / "work" / "012-reopen-drafts"
    change.mkdir(parents=True)
    (change / "intent.md").write_text(
        "---\nid: 012\nslug: reopen-drafts\ntier: 1\nstage: build\n---\n\n# 012 — Reopen\n\n"
        "## Approach\n\nNits taken in: 2026-12-01-3\n", encoding="utf-8",
    )  # fmt: skip
    code, report = _commit(root, capsys, _edit(root, "Retire 2026-12-01-3: stale\n"))
    assert code == 1 and any("taken in by 012-reopen-drafts" in r for r in report["refusals"])
    assert _writes(gh()) == []


# ---------------------------------------------------------------- R8


def test_a_stopped_filing_reruns_once(tmp_path, gh, capsys, monkeypatch) -> None:
    """Each write in turn lands and loses its answer; the rerun finishes, and GitHub ends up
    holding what one clean run makes, every issue and comment once."""
    text = IDEA + "\n" + BUG + "\n" + NIT
    clean = _repo(tmp_path / "clean")
    monkeypatch.setenv("FAKE_GH_STATE", str(tmp_path / "clean.json"))
    assert _commit(clean, capsys, _edit(clean, text))[0] == 0
    want = json.loads((tmp_path / "clean.json").read_text())
    shape = lambda st: sorted(  # noqa: E731
        (i["title"], i["state"], sorted(_labels(i)), [c["body"] for c in i["comments"]],
         i["body"], i.get("blockedBy")) for i in st["issues"])  # fmt: skip
    total = len(_writes(want))
    for k in range(1, total + 1):
        root = _repo(tmp_path / f"run{k}")
        state = tmp_path / f"run{k}.json"
        monkeypatch.setenv("FAKE_GH_STATE", str(state))
        monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(k))
        code, report = _commit(root, capsys, _edit(root, text))
        # A "blocked by" link that fails is named and skipped, never a stop (R5).
        assert code == 1 or report.get("unlinked"), (k, report)
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
        code, report = _commit(root, capsys, _edit(root, text))
        assert code == 0, (k, report)
        got = json.loads(state.read_text())
        assert shape(got) == shape(want), k
        # The stopped write landed once, and nothing was made, edited or closed again.
        assert sorted(map(str, _writes(got))) == sorted(map(str, _writes(want))), k


def test_a_stopped_retirement_reruns_once(tmp_path, gh, capsys, monkeypatch) -> None:
    """The same for an edit and a retirement: the comment, its labels and the close, once each."""
    edits = "Retire 2026-12-01-1: declined\nRetire 2026-12-01-3: stale\nUpdate 2026-12-01-2\n\n"
    edits += BUG.replace("is empty", "is blank")
    clean = _repo(tmp_path / "clean")
    monkeypatch.setenv("FAKE_GH_STATE", str(tmp_path / "clean.json"))
    _seeded(tmp_path, _holders())
    (tmp_path / "gh.json").rename(tmp_path / "clean.json")
    assert _commit(clean, capsys, _edit(clean, edits))[0] == 0
    want = json.loads((tmp_path / "clean.json").read_text())
    for k in range(1, len(_writes(want)) + 1):
        root = _repo(tmp_path / f"run{k}")
        state = tmp_path / f"run{k}.json"
        monkeypatch.setenv("FAKE_GH_STATE", str(state))
        _seeded(tmp_path, _holders())
        (tmp_path / "gh.json").rename(state)
        monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(k))
        assert _commit(root, capsys, _edit(root, edits))[0] == 1, k
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
        code, report = _commit(root, capsys, _edit(root, edits))
        assert code == 0, (k, report)
        got = json.loads(state.read_text())
        assert got["issues"] == want["issues"], k
        assert sorted(map(str, _writes(got))) == sorted(map(str, _writes(want))), k


@pytest.mark.parametrize("case", ["filing", "retirement"])
def test_a_lagging_listing_reruns_no_landed_write(tmp_path, gh, capsys, monkeypatch, case) -> None:
    """587: GitHub's listing lags its writes, as its search index can, so the rerun's fresh read
    shows nothing the stopped run wrote. Each write in turn lands and loses its answer, and the
    rerun sends none of the writes that landed, the stopped one included: each recorded write's
    issue, read directly, shows it (737 R4). Only an issue opened whose answer was lost has no
    number in its record to read, so a lagging listing can't show it."""
    if case == "filing":
        text, held = IDEA + "\n" + BUG + "\n" + NIT, []
    else:
        text = "Retire 2026-12-01-1: declined\nRetire 2026-12-01-3: stale\nUpdate 2026-12-01-2\n\n"
        text, held = text + BUG.replace("is empty", "is blank"), _holders()
    clean = _repo(tmp_path / "clean")
    monkeypatch.setenv("FAKE_GH_STATE", str(tmp_path / "clean.json"))
    _seeded(tmp_path, held)
    (tmp_path / "gh.json").rename(tmp_path / "clean.json")
    assert _commit(clean, capsys, _edit(clean, text))[0] == 0
    total = len(_writes(json.loads((tmp_path / "clean.json").read_text())))
    assert total > 2, total
    for k in range(2, total + 1):
        root = _repo(tmp_path / f"run{k}")
        state = tmp_path / f"run{k}.json"
        monkeypatch.setenv("FAKE_GH_STATE", str(state))
        _seeded(tmp_path, held)
        (tmp_path / "gh.json").rename(state)
        monkeypatch.setenv("FAKE_GH_LAG", "1")
        monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(k))
        code, report = _commit(root, capsys, _edit(root, text))
        assert code == 1 or report.get("unlinked"), (k, report)
        landed = _writes(json.loads(state.read_text()))
        assert len(landed) == k, (k, landed)
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
        code, report = _commit(root, capsys, _edit(root, text))
        assert code == 0, (k, report)
        again = _writes(json.loads(state.read_text()))[k:]
        bound = k - 1 if landed[k - 1][:2] == ["issue", "create"] else k
        assert not [w for w in again if w in landed[:bound]], (k, landed, again)


def test_a_strangers_retired_mark_steers_no_retirement(tmp_path, gh, capsys, monkeypatch) -> None:
    """R4: a non-member's `retired` mark for the bug, on the idea's lower-numbered issue, is never
    read as where the bug went: the rerun of a stopped retirement closes the bug's own issue and
    leaves the idea's open, labelled as it was."""
    root = _repo(tmp_path)
    held = _holders()
    held[0]["comments"].append(_comment(1, 9, sdlc.register_github.retired_comment(
        "2026-12-01-2", BUG, "→ retired: declined"), "NONE", "stranger"))  # fmt: skip
    _seeded(tmp_path, held)
    monkeypatch.setenv("FAKE_GH_FAIL_AFTER", "1")
    code, report = _commit(root, capsys, _edit(root, "Retire 2026-12-01-2: wontfix\n"))
    assert code == 1 and "the answer was lost" in report["refusals"][0], report
    assert _issues(gh())[2]["comments"][0]["body"].startswith("<!-- sdlc:retired:2026-12-01-2")
    monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
    code, report = _commit(root, capsys, _edit(root, "Retire 2026-12-01-2: wontfix\n"))
    assert code == 0, report
    idea, bug = _issues(gh())[1], _issues(gh())[2]
    assert idea["state"] == "OPEN" and "sdlc:idea" in _labels(idea), idea
    assert bug["state"] == "CLOSED" and "sdlc:retired" in _labels(bug), bug


# ---------------------------------------------------------------- R9


def test_ids_on_issues(tmp_path, gh, capsys, monkeypatch) -> None:
    root = _repo(tmp_path)
    held = _holders()
    gone = _issue(
        9,
        "Old idea",
        ["sdlc:retired"],
        "<!-- sdlc:seed:2026-12-01-7 -->\n",
        [_comment(9, 9, "<!-- sdlc:retired:2026-12-01-7 -->\n→ retired: declined\n")],
    )
    gone["state"] = "CLOSED"
    _seeded(tmp_path, [*held, gone])
    assert sdlc.next_entry_ids(root, "2026-12-01") == ["2026-12-01-8"]
    monkeypatch.setenv("FAKE_GH_FAIL", "list")
    monkeypatch.setattr("sys.argv", ["sdlc.py", "next-entry"])
    monkeypatch.chdir(root)
    capsys.readouterr()
    assert sdlc.main() == 1
    assert "can't be read" in capsys.readouterr().err


def test_a_teammates_id_at_the_same_moment_renames_mine(tmp_path, gh, capsys, monkeypatch) -> None:
    """A teammate filed 2026-12-01-1 too, an instant before: mine takes the day's next id."""
    root = _repo(tmp_path)
    theirs = IDEA.replace("Reopen drafts", "Archive drafts")
    _seeded(tmp_path, [_issue(1, "Archive drafts", ["sdlc:idea"], "<!-- sdlc:seed:2026-12-01-1 "
                              "-->\n", [_comment(1, 1, sdlc.register_github.entry_comment(
                                  "2026-12-01-1", theirs))])])  # fmt: skip
    real = sdlc.register_github.fresh
    calls = {"n": 0}

    def hidden(home):
        # The first read misses the teammate's issue, as one made a moment ago would be missed.
        calls["n"] += 1
        found = real(home)
        return [h for h in found if h["number"] != 1] if calls["n"] == 1 else found

    monkeypatch.setattr(sdlc.register_github, "fresh", hidden)
    code, report = _commit(root, capsys, _edit(root, IDEA))
    assert code == 0, report
    assert report["renamed"] == {"2026-12-01-1": "2026-12-01-2"}
    mine = next(i for i in gh()["issues"] if i["title"] == "Reopen drafts")
    assert mine["comments"][0]["body"].startswith(
        "<!-- sdlc:entry:2026-12-01-2 -->\n## [2026-12-01-2] [idea] Reopen drafts"
    )


# ---------------------------------------------------------------- R10, R19


def _status(root: Path, capsys, monkeypatch) -> str:
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    capsys.readouterr()
    assert sdlc.main() == 0
    return capsys.readouterr().out


def test_register_cache(tmp_path, gh, capsys, monkeypatch) -> None:
    """Readers that only show serve the copy for `REGISTER_EVERY` seconds; a failed read keeps it,
    and `status` says how old it is and why; every write reads GitHub fresh and refuses."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    assert len(sdlc.inbox_entries(root)) == 4
    lists = lambda: len([c for c in gh()["calls"] if c[:2] == ["issue", "list"]])  # noqa: E731
    seen = lists()
    assert len(sdlc.inbox_entries(root)) == 4 and lists() == seen, "served from the copy"
    cache = sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_CACHE
    kept = json.loads(cache.read_text())
    kept["tried"] = kept["checked"] = "2026-01-01T00:00:00+00:00"
    cache.write_text(json.dumps(kept))
    monkeypatch.setenv("FAKE_GH_FAIL", "list")
    assert len(sdlc.inbox_entries(root)) == 4, "the copy, when GitHub can't answer"
    assert json.loads(cache.read_text())["holders"] == kept["holders"]
    out = _status(root, capsys, monkeypatch)
    assert "■ Register: showing the register on GitHub issues as read" in out
    assert "days ago: GitHub couldn't be reached" in out and "boom" in out
    code, report = _commit(root, capsys, _edit(root, IDEA.replace("01-1]", "02-1]")))
    assert code == 1 and any("GitHub couldn't be read" in r for r in report["refusals"])
    cache.unlink()
    out = _status(root, capsys, monkeypatch)
    assert "■ Register: the register on GitHub issues couldn't be read: " in out
    monkeypatch.delenv("FAKE_GH_FAIL")
    assert "■ Register" not in _status(root, capsys, monkeypatch)


def _noted(comment: dict) -> dict:
    """`comment` made a member's design notes, which `view()` reads by its `id`."""
    comment["body"] = "<!-- sdlc:notes:2026-12-01-9 -->\nA note."
    return comment


DAMAGE = {
    "no comments": lambda h: h.pop("comments"),
    "comments not a list": lambda h: h.update(comments="x"),
    "a comment not a mapping": lambda h: h.update(comments=[3]),
    "no number": lambda h: h.pop("number"),
    "labels not a list": lambda h: h.update(labels=None),
    "a label not a name": lambda h: h.update(labels=[["x"]]),
    "a body not text": lambda h: h.update(body=3),
    "a notes comment with no id": lambda h: _noted(h["comments"][0]).pop("id"),
    "a comment's id not a number": lambda h: _noted(h["comments"][0]).update(id="x"),
    "a comment with no body": lambda h: h["comments"][0].pop("body"),
    "a comment's body not text": lambda h: h["comments"][0].update(body=3),
    "a comment's time not text": lambda h: h["comments"][0].update(created=3),
}


@pytest.mark.parametrize("how", [*DAMAGE, "not a mapping"])
def test_a_damaged_copy_counts_as_no_copy(tmp_path, gh, how) -> None:
    """753: a copy holding a holder not shaped as the tracker gives one is read as no copy: the
    readers ask GitHub again, and `entries_of()`, which a close's `Sdlc-Fixes:` reads, answers."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    assert len(sdlc.inbox_entries(root)) == 4
    cache = sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_CACHE
    kept = json.loads(cache.read_text())
    damaged = json.loads(json.dumps(kept["holders"]))
    first = next(i for i, h in enumerate(damaged) if len(h["comments"]) >= 2)
    if how in DAMAGE:
        DAMAGE[how](damaged[first])
    else:
        damaged[first] = "x"
    cache.write_text(json.dumps({**kept, "holders": damaged}))
    assert len(sdlc.inbox_entries(root)) == 4, "read from GitHub again"
    cache.write_text(json.dumps({**kept, "holders": damaged}))
    ids = [e["id"] for e in sdlc.inbox_entries(root)]
    cache.write_text(json.dumps({**kept, "holders": damaged}))
    assert set(sdlc.register_github.entries_of(root, ids)) == set(ids)


def test_a_leftover_file_is_named(tmp_path, gh, capsys, monkeypatch) -> None:
    root = _repo(tmp_path)
    _seeded(tmp_path, [])
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(FILE_TEXT, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "an old register")
    assert sdlc.inbox_entries(root) == [], "never read as the register"
    said = [p["detail"] for p in sdlc.analyze(root)["problems"]]
    (line,) = [p for p in said if "still holds 4 entries" in p]
    assert 'set [register] backend back to "file" on main' in line, line
    assert "then run /sdlc:setup register" in line and "2026-12-24-21" not in line
    assert "still holds 4 entries" in _status(root, capsys, monkeypatch)


# ---------------------------------------------------------------- R11

HELD = """Retire 2026-12-01-3: stale

## [2026-12-02-1] [nit] Say where a reopened draft goes
Theme: docs
Paths: `docs/drafts.md`
Cost: S
Value: low
Raised by: 004-thing (docs)

The docs never say where a reopened draft goes.
"""


def _register_state(state: dict, change: int) -> list:
    """The holders as GitHub ends up with them, the change's own issue left out."""
    return sorted(
        (i["title"], i["state"], sorted(_labels(i)), [c["body"] for c in i["comments"]], i["body"])
        for i in state["issues"] if i["number"] != change
    )  # fmt: skip


def _register_writes(state: dict, change: int) -> list[str]:
    """Every write to a holder, the change's own issue's left out."""
    own = (str(change), f"https://github.com/o/r/issues/{change}")
    return sorted(str(c) for c in _writes(state) if c[2:3] and c[2] not in own)


class _State:
    """The fake GitHub's state at `path`, read by calling it and changed by `set`, as
    `tests/test_pull_request.py`'s `fake` is."""

    def __init__(self, path: Path) -> None:
        self.path = path

    def __call__(self) -> dict:
        return {"prs": [], **json.loads(self.path.read_text(encoding="utf-8"))}

    def set(self, **more) -> None:
        self.path.write_text(json.dumps({**self(), **more}), encoding="utf-8")

    def pr(self, number: int, **more) -> None:
        self.set(prs=[{**p, **(more if p["number"] == number else {})} for p in self()["prs"]])


THEIRS = """## [2026-12-02-1] [idea] Pin a draft
Theme: drafts

A teammate's, filed first under the id the change holds.
"""


def _theirs(ident: str = "2026-12-02-1") -> dict:
    """A teammate's idea, filed on another clone under `ident`, the id `HELD`'s nit holds (739)."""
    entry = sdlc.register_github.entry_comment(ident, THEIRS.replace("2026-12-02-1", ident))
    return _issue(4, "Pin a draft", ["sdlc:idea", "theme:drafts"],
                  f"<!-- sdlc:seed:{ident} -->\nsummary\n", [_comment(4, 6, entry)])  # fmt: skip


def _ready(tmp_path, monkeypatch, land: str, holders: list[dict], held: str = HELD):
    """A repo whose register is on GitHub issues, holding `holders`, landing `land` (`direct` is
    `pr` with the direct answer offered), and a change shipped there fixing the bug and holding
    `held`: `(root, branch, state, bare)`."""
    import test_pull_request as tpr

    tmp_path.mkdir(parents=True, exist_ok=True)
    state = tmp_path / "gh.json"
    monkeypatch.setenv("FAKE_GH_STATE", str(state))
    bare = tpr._bare(tmp_path)
    monkeypatch.setenv("FAKE_GH_REMOTE", str(bare))
    way = "pr" if land == "direct" else land
    config = f'[archive]\ntarget = "github"\n[git]\npush = []\nland = "{way}"\n'
    config += 'direct = "write"\n' if land == "direct" else ""
    root = tpr._repo(tmp_path, config + '[register]\nbackend = "issues"\n')
    _seeded(tmp_path, holders)
    _, branch = tpr._shipped(root, held=held, fixes="2026-12-01-2")
    return root, branch, state, bare


def _merged(tmp_path, capsys, monkeypatch, root, branch, state, bare) -> dict:
    """The change proposed, as close's first yes does, and merged on GitHub: the proposal's
    report."""
    import test_pull_request as tpr

    code, out = tpr._yes(root, branch[:3], capsys, monkeypatch)
    assert code == 0 and out["state"] == "proposed", out
    tpr._merge(tmp_path, bare, _State(state), branch)
    return out


def _given(root: Path) -> dict:
    """The ids close recorded as given (739), in `REGISTER_SENDS`."""
    return {k: v for k, v in sdlc.register_github.sends(root).items() if k.startswith("given:")}


def _writes_made(state: Path) -> int:
    return json.loads(state.read_text()).get("writes", 0)


def _landing(root: Path, ident: str, capsys, monkeypatch, land: str) -> tuple[int, dict]:
    """A close as the skill runs it, its `yes, land it directly` when `land` is `direct` and the
    question offers it; a rerun on a direct record finishes it."""
    import test_pull_request as tpr

    if land == "direct":
        _, shown = tpr._close(root, ident, capsys, monkeypatch, check_only=True)
        if key := (shown.get("direct") or {}).get("approves"):
            return tpr._close(root, ident, capsys, monkeypatch, way="direct", approved=key)
    return tpr._yes(root, ident, capsys, monkeypatch)


def _a_close(
    tmp_path,
    capsys,
    monkeypatch,
    land: str,
    stop: int | None,
    taken: bool = False,
    said: list | None = None,
    held: str = HELD,
    bug: str = BUG,
) -> tuple[dict, list]:
    """A change fixing the bug and retiring a nit, filing one, landed `land`, with GitHub losing
    its answer to the `stop`th write of the close and the close run again: what GitHub holds, and
    the change's number. With `taken`, a teammate filed first under the id the nit is held as
    (739); `said` gets the last run's report and how many writes the close made. `bug` is the
    fixed bug's entry as its issue holds it."""
    import test_pull_request as tpr

    holders = [*_holders(bug), *([_theirs()] if taken else [])]
    root, branch, state, bare = _ready(tmp_path, monkeypatch, land, holders, held)
    number = int(branch[:3])
    if land == "pr":
        code, out = tpr._yes(root, branch[:3], capsys, monkeypatch)
        assert code == 0 and out["state"] == "proposed", out
        assert _register_state(json.loads(state.read_text()), number) == _register_state(
            {"issues": holders}, number), "the first run writes no register"  # fmt: skip
        tpr._merge(tmp_path, bare, _State(state), branch)
    before = _writes_made(state)
    if stop is not None:
        monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(before + stop))
        code, out = _landing(root, branch[:3], capsys, monkeypatch, land)
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
    if stop is None or code != 0:
        # A write whose loss stops nothing (the archive's, say) leaves a finished close.
        code, out = _landing(root, branch[:3], capsys, monkeypatch, land)
    assert code == 0, (stop, out)
    assert not (root / ".sdlc" / "work" / "inbox.md").read_text().count("## ["), "no file write"
    landed = tpr._git(root, "show", "--stat", "--format=", "main")
    assert "inbox.md" not in landed, "the Close commit holds no register"
    if said is not None:
        said += [out, json.loads(state.read_text()).get("writes", 0) - before]
    return json.loads(state.read_text()), [number]


@pytest.mark.parametrize("land", ["local", "pr"])
def test_close_files_on_issues_once(tmp_path, gh, capsys, monkeypatch, land) -> None:
    """R11: the bug the change fixes and the nit it retires are retired on their issues, the nit
    it holds is filed, and a close stopped at any write and run again writes nothing twice."""
    want, (number,) = _a_close(tmp_path / "clean", capsys, monkeypatch, land, None)
    issues = {i["number"]: i for i in want["issues"]}
    assert issues[2]["state"] == "CLOSED" and issues[2]["reason"] == "completed"
    assert issues[2]["comments"][0]["body"].startswith(
        f"<!-- sdlc:retired:2026-12-01-2 -->\n→ taken in #{number}\n"
    )
    docs = issues[3]
    assert docs["state"] == "OPEN"
    marks = [c["body"].splitlines()[0] for c in docs["comments"] if "sdlc:" in c["body"]]
    assert marks == ["<!-- sdlc:retired:2026-12-01-3 -->", "<!-- sdlc:entry:2026-12-01-4 -->",
                     "<!-- sdlc:entry:2026-12-02-1 -->"]  # fmt: skip
    clean = _register_writes(want, number)
    for stop in range(1, len(clean) + 1):
        got, _ = _a_close(tmp_path / f"stop{stop}", capsys, monkeypatch, land, stop)
        assert _register_state(got, number) == _register_state(want, number), stop
        assert _register_writes(got, number) == clean, stop


# ---------------------------------------------------------------- 771

TRACED = BUG.replace(
    "After: 2026-12-01-1\n",
    "After: 2026-12-01-1\nIntroduced by: 001-start\nPaths: `src/drafts.py`, `src/save.py`\n",
)
TRACED_FIX = (
    "Sdlc-Fixes: 2026-12-01-2 severity=high reported=2026-12-01 introduced_by=001-start "
    "paths=src/drafts.py,src/save.py"
)
UNKNOWN_FIX = (
    "Sdlc-Fixes: 2026-12-01-2 severity=unknown reported=unknown introduced_by=unknown paths=unknown"
)


def _fixes_on(root: Path) -> list[str]:
    """Every `Sdlc-Fixes:` line on the base branch's history."""
    log = _git(root, "log", "--format=%B", "main")
    return [line for line in log.splitlines() if line.startswith("Sdlc-Fixes:")]


@pytest.mark.parametrize("land", ["local", "pr", "direct"])
def test_a_close_on_issues_records_the_bug_as_its_entry_held_it(
    tmp_path, gh, capsys, monkeypatch, land
) -> None:
    """771: on issues, each way of landing records the fixed bug's severity, report date, origin
    and paths as its entry on GitHub held them, and says nothing went unread."""
    said: list = []
    _a_close(tmp_path, capsys, monkeypatch, land, None, said=said, bug=TRACED)
    assert _fixes_on(tmp_path / "repo") == [TRACED_FIX]
    assert "fixes_unknown" not in said[0], said[0]


def test_a_close_rerun_after_the_bug_is_retired_still_records_it(
    tmp_path, gh, capsys, monkeypatch
) -> None:
    """771: a close stopped after any write, the bug's retirement included, and run again finds
    the bug's entry on its closed issue, and records it."""
    want, (number,) = _a_close(tmp_path / "clean", capsys, monkeypatch, "local", None, bug=TRACED)
    for stop in range(1, len(_register_writes(want, number)) + 1):
        _a_close(tmp_path / f"stop{stop}", capsys, monkeypatch, "local", stop, bug=TRACED)
        assert _fixes_on(tmp_path / f"stop{stop}" / "repo") == [TRACED_FIX], stop


def test_a_close_that_can_t_read_the_bug_records_unknown_and_says_why(
    tmp_path, gh, capsys, monkeypatch
) -> None:
    """771: with GitHub unreadable at the fix's step, the close goes on, records `unknown` as
    before, and its report names the bug and why."""

    def unread(home, ids):
        raise OSError("GitHub couldn't be read: boom")

    import test_pull_request as tpr

    monkeypatch.setattr(tpr.sdlc.register_github, "entries_of", unread)
    said: list = []
    _a_close(tmp_path, capsys, monkeypatch, "local", None, said=said, bug=TRACED)
    assert _fixes_on(tmp_path / "repo") == [UNKNOWN_FIX]
    assert said[0]["fixes_unknown"] == {
        "ids": ["2026-12-01-2"], "why": "GitHub couldn't be read: boom",
    }, said[0]  # fmt: skip


def test_a_bug_github_holds_no_entry_for_is_unknown_and_said(tmp_path, gh) -> None:
    """771: a fixed bug whose entry isn't on GitHub is recorded `unknown`, and the report says
    GitHub holds none; the bug it holds is recorded as held."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders(TRACED))
    report: dict = {}
    intent = "---\nid: 001\nfixes: [2026-12-01-2, 2026-12-09-9]\n---\n"
    lines = sdlc.closing.fix_trailers(root, "main", intent, report)
    assert lines == [TRACED_FIX, UNKNOWN_FIX.replace("2026-12-01-2", "2026-12-09-9")]
    assert report["fixes_unknown"] == {
        "ids": ["2026-12-09-9"], "why": "GitHub holds no entry for it",
    }  # fmt: skip


def _lists_every(state: Path) -> int:
    """How many listings of issues of any state the fake GitHub took."""
    calls = json.loads(state.read_text())["calls"]
    return sum(c[:2] == ["issue", "list"] and "all" in c for c in calls)


def test_a_fixed_bug_is_read_by_id_open_or_retired(tmp_path, gh) -> None:
    """771: `entries_of()` gives each id's entry from a member's newest mark, retired or open,
    leaves out an id GitHub holds none for (a stranger's mark is none), asks GitHub nothing when
    the reading just made holds them all, and raises when GitHub can't be read."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders(TRACED))
    state = tmp_path / "gh.json"
    sdlc.register_github.fresh(root)
    found = sdlc.register_github.entries_of(root, ["2026-12-01-2"])
    assert found["2026-12-01-2"]["fields"]["Introduced by"] == "001-start"
    assert _lists_every(state) == 0, "the reading just made held it"
    _seeded(tmp_path, _history_issues())
    found = sdlc.register_github.entries_of(root, ["2026-12-06-4", "2026-12-01-2", "2026-12-09-9"])
    assert _lists_every(state) > 0
    assert sorted(found) == ["2026-12-06-4"], "taken in a change; the others no member marked"
    assert (found["2026-12-06-4"]["date"], found["2026-12-06-4"]["fields"]["Severity"]) == (
        "2026-12-06", "high",
    )  # fmt: skip


def test_entries_of_raises_when_github_can_t_be_read(tmp_path, gh, monkeypatch) -> None:
    """771: an unreadable GitHub raises, naming why, never an empty answer."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _history_issues())
    monkeypatch.setenv("FAKE_GH_FAIL", "all")
    with pytest.raises(OSError, match="boom"):
        sdlc.register_github.entries_of(root, ["2026-12-06-4"])


# ---------------------------------------------------------------- 739

TAKEN, GIVEN = "2026-12-02-1", "2026-12-02-2"
FOLLOWS = """
## [2026-12-03-1] [nit] Say when a reopened draft moves
Theme: docs
Paths: `docs/drafts.md`
Cost: S
Value: low
Raised by: 004-thing (docs)

Follows 2026-12-02-1.
"""


def _marks(state: dict, ident: str) -> list[str]:
    """Every comment on GitHub whose first line is `ident`'s entry marker."""
    mark = f"<!-- sdlc:entry:{ident} -->"
    return [c["body"] for i in state["issues"] for c in i["comments"]
            if c["body"].splitlines()[:1] == [mark]]  # fmt: skip


def _held_as(state: dict) -> list[str]:
    """Each id an entry comment holds the change's nit under, by its title."""
    return [c["body"].splitlines()[0] for i in state["issues"] for c in i["comments"]
            if "Say where a reopened draft goes" in c["body"]]  # fmt: skip


def test_a_local_close_files_a_taken_id_under_the_next(tmp_path, gh, capsys, monkeypatch) -> None:
    """739 R1: a teammate filed the id the change holds first, so the local close files it under
    the day's next free one, and what the change's other entry says of it follows."""
    said: list = []
    got, _ = _a_close(tmp_path, capsys, monkeypatch, "local", None, taken=True, said=said,
                      held=HELD + FOLLOWS)  # fmt: skip
    assert said[0]["renumbered"] == {TAKEN: GIVEN}, said[0]
    assert _held_as(got) == [f"<!-- sdlc:entry:{GIVEN} -->"]
    assert [b for b in _marks(got, TAKEN)] == [sdlc.register_github.entry_comment(TAKEN, THEIRS)]
    (follows,) = _marks(got, "2026-12-03-1")
    assert f"Follows {GIVEN}." in follows


@pytest.mark.parametrize("land", ["local", "pr", "direct"])
def test_a_renamed_entry_is_filed_once_after_any_stop(tmp_path, gh, capsys, monkeypatch, land):
    """739 R3: stopped after any one GitHub write and run again, each way of landing leaves the
    renamed entry on GitHub once, under the id the clean run gave, and the finish names it."""
    said: list = []
    want, (number,) = _a_close(tmp_path / "clean", capsys, monkeypatch, land, None, True, said)
    assert said[0]["renumbered"] == {TAKEN: GIVEN}, said[0]
    assert _held_as(want) == [f"<!-- sdlc:entry:{GIVEN} -->"]
    for stop in range(1, said[1] + 1):
        again: list = []
        got, _ = _a_close(tmp_path / f"stop{stop}", capsys, monkeypatch, land, stop, True, again)
        assert _held_as(got) == [f"<!-- sdlc:entry:{GIVEN} -->"], stop
        assert _register_state(got, number) == _register_state(want, number), stop
        assert _register_writes(got, number) == _register_writes(want, number), stop
        assert again[0].get("renumbered") == {TAKEN: GIVEN}, (stop, again[0])
        assert "renumbered_note" not in again[0], (stop, again[0])


def _stopped_until(root, branch, state, capsys, monkeypatch, done) -> dict:
    """Close run again and again, GitHub losing its answer to each run's first write, until
    `done(report)`: the report of that run."""
    import test_pull_request as tpr

    for _ in range(12):
        monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(_writes_made(state) + 1))
        code, out = tpr._yes(root, branch[:3], capsys, monkeypatch)
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
        assert code != 0, out
        if done(out):
            return out
    raise AssertionError("never got there")


def test_only_the_writing_step_records_a_given_id(tmp_path, gh, capsys, monkeypatch) -> None:
    """739 R4: `--check`, a proposal and a run whose reads fail record no id; the local close's
    register step records it before its first write, which may then fail."""
    import test_pull_request as tpr

    holders = [*_holders(), _theirs()]
    said: list = []
    clean, (number,) = _a_close(tmp_path / "clean", capsys, monkeypatch, "local", None, True, said)
    own = (str(number), f"https://github.com/o/r/issues/{number}")
    made = _writes(clean)[-said[1] :]
    first = next(k for k, c in enumerate(made, 1) if c[2:3] and c[2] not in own)

    root, branch, state, _ = _ready(tmp_path / "local", monkeypatch, "local", holders)
    code, out = tpr._close(root, branch[:3], capsys, monkeypatch, check_only=True)
    assert code == 0 and out["renumbered"] == {TAKEN: GIVEN}, out
    assert _given(root) == {}
    monkeypatch.setenv("FAKE_GH_FAIL", "list")
    code, out = tpr._yes(root, branch[:3], capsys, monkeypatch)
    monkeypatch.delenv("FAKE_GH_FAIL")
    assert code == 1 and _given(root) == {}, out
    monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(_writes_made(state) + first))
    code, out = tpr._yes(root, branch[:3], capsys, monkeypatch)
    monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
    assert code == 1 and "wasn't all written" in str(out["refusals"]), out
    assert _given(root) == {f"given:{branch}:{TAKEN}": {"state": "done", "to": GIVEN}}, out

    root, branch, state, bare = _ready(tmp_path / "pr", monkeypatch, "pr", holders)
    out = _merged(tmp_path / "pr", capsys, monkeypatch, root, branch, state, bare)
    assert out["renumbered"] == {TAKEN: GIVEN}, out
    assert _given(root) == {}


def test_another_clone_finishes_a_renamed_entry_once(tmp_path, gh, capsys, monkeypatch) -> None:
    """739 R5: a finish stopped after the post, run again on a clone with no record, finds the
    entry by its text under the id it was given, and files nothing again."""
    import test_pull_request as tpr

    root, branch, state, bare = _ready(tmp_path, monkeypatch, "pr", [*_holders(), _theirs()])
    _merged(tmp_path, capsys, monkeypatch, root, branch, state, bare)
    _stopped_until(root, branch, state, capsys, monkeypatch,
                   lambda _: _held_as(json.loads(state.read_text())))  # fmt: skip
    (sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_SENDS).write_text("{}")
    code, out = tpr._yes(root, branch[:3], capsys, monkeypatch)
    assert code == 0 and out["renumbered"] == {TAKEN: GIVEN}, out
    assert _held_as(json.loads(state.read_text())) == [f"<!-- sdlc:entry:{GIVEN} -->"]


def test_another_clone_files_again_past_a_strangers_copy(tmp_path, gh, capsys, monkeypatch) -> None:
    """778 (nit 2026-12-31-10): as above, but the comment holding the entry is a non-member's,
    so the finish doesn't count it as filed: it files the entry again, under a fresh id past
    the one the stranger's comment names, which GitHub has shown."""
    import test_pull_request as tpr

    root, branch, state, bare = _ready(tmp_path, monkeypatch, "pr", [*_holders(), _theirs()])
    _merged(tmp_path, capsys, monkeypatch, root, branch, state, bare)
    _stopped_until(root, branch, state, capsys, monkeypatch,
                   lambda _: _held_as(json.loads(state.read_text())))  # fmt: skip
    seen = json.loads(state.read_text())
    for issue in seen["issues"]:
        for c in issue["comments"]:
            if "Say where a reopened draft goes" in c["body"]:
                c["authorAssociation"] = "NONE"
    state.write_text(json.dumps(seen))
    (sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_SENDS).write_text("{}")
    code, out = tpr._yes(root, branch[:3], capsys, monkeypatch)
    assert code == 0, out
    after = json.loads(state.read_text())
    assert _held_as(after) == [f"<!-- sdlc:entry:{GIVEN} -->", "<!-- sdlc:entry:2026-12-02-3 -->"]


def test_a_rerun_keeps_the_given_id_once_the_old_one_is_freed(
    tmp_path, gh, capsys, monkeypatch
) -> None:
    """739 R5: a finish stopped after the post, run again once the teammate's entry holding the
    old id has gone, still plans the held entry under the id it recorded, never the old one."""
    import test_pull_request as tpr

    root, branch, state, bare = _ready(tmp_path, monkeypatch, "pr", [*_holders(), _theirs()])
    _merged(tmp_path, capsys, monkeypatch, root, branch, state, bare)
    _stopped_until(root, branch, state, capsys, monkeypatch,
                   lambda _: _held_as(json.loads(state.read_text())))  # fmt: skip
    seen = json.loads(state.read_text())
    next(i for i in seen["issues"] if i["number"] == 4)["state"] = "CLOSED"
    state.write_text(json.dumps(seen))
    code, out = tpr._yes(root, branch[:3], capsys, monkeypatch)
    assert code == 0 and out.get("renumbered") == {TAKEN: GIVEN}, out
    assert _held_as(json.loads(state.read_text())) == [f"<!-- sdlc:entry:{GIVEN} -->"]


def test_a_given_id_taken_since_is_refused(tmp_path, gh, capsys, monkeypatch) -> None:
    """739 R6: an id the record says was given, which the register now holds with other text,
    is refused, naming both ids and its issue, and nothing is written or given."""
    import test_pull_request as tpr

    root, branch, state, _ = _ready(tmp_path, monkeypatch, "local", [*_holders(), _theirs(GIVEN)])
    sdlc.register_github.give(root, branch, {TAKEN: GIVEN})
    writes = _writes(json.loads(state.read_text()))
    code, out = tpr._yes(root, branch[:3], capsys, monkeypatch)
    assert code == 1, out
    (said,) = [r for r in out["refusals"] if GIVEN in r]
    assert TAKEN in said and "#4" in said, said
    assert _writes(json.loads(state.read_text())) == writes
    assert _given(root) == {f"given:{branch}:{TAKEN}": {"state": "done", "to": GIVEN}}


def test_an_id_a_close_gave_is_never_given_again(tmp_path, gh) -> None:
    """739 R7: `next-entry` counts each id a close recorded as given."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    assert sdlc.next_entry_ids(root, "2026-12-02") == ["2026-12-02-1"]
    sdlc.register_github.give(root, "004-thing", {"2026-12-02-1": "2026-12-02-5"})
    assert sdlc.next_entry_ids(root, "2026-12-02") == ["2026-12-02-6"]
    assert sdlc.next_entry_ids(root, "2026-12-03") == ["2026-12-03-1"]


NIT_THEIRS = """## [{id}] [nit] Name the reopen button in the docs
Theme: docs
Paths: `docs/drafts.md`
Cost: S
Value: low
Raised by: 003-other (docs)

A teammate's, filed at the same moment.
"""


@pytest.mark.parametrize("land", ["local", "pr", "direct"])
@pytest.mark.parametrize("clash", [False, True])
def test_close_reports_a_same_moment_rename(tmp_path, gh, capsys, monkeypatch, land, clash):
    """739 R9: a teammate files the id close posts under at the same moment, so the backend
    renames it; close's report names the held entry's final id, after its own rename or none."""
    import test_pull_request as tpr

    planned = GIVEN if clash else TAKEN
    # The copy of the script the close runs, `test_pull_request.py`'s.
    real = tpr.sdlc.register_github.write

    def at_the_same_moment(home, plan):
        if planned in plan["file"]:
            path = tmp_path / "gh.json"
            seen = json.loads(path.read_text())
            entry = sdlc.register_github.entry_comment(planned, NIT_THEIRS.format(id=planned))
            # Older than anything the fake's clock dates now, on the nits' own holder.
            older = {**_comment(3, 7, entry), "createdAt": "2026-01-01T00:0007"}
            next(i for i in seen["issues"] if i["number"] == 3)["comments"].insert(0, older)
            path.write_text(json.dumps(seen))
        return real(home, plan)

    monkeypatch.setattr(tpr.sdlc.register_github, "write", at_the_same_moment)
    said: list = []
    got, _ = _a_close(tmp_path, capsys, monkeypatch, land, None, clash, said)
    final = "2026-12-02-3" if clash else GIVEN
    assert said[0].get("renumbered") == {TAKEN: final}, said[0]
    assert _held_as(got) == [f"<!-- sdlc:entry:{final} -->"]


@pytest.mark.parametrize("land", ["local", "pr", "direct"])
def test_a_check_shows_a_new_id_as_one_that_can_change(tmp_path, gh, capsys, monkeypatch, land):
    """739 R10: a report naming a new id before the run that files it says the id can still
    change, and `--check` writes nothing on GitHub and records nothing."""
    import test_pull_request as tpr

    root, branch, state, _ = _ready(tmp_path, monkeypatch, land, [*_holders(), _theirs()])
    sends = sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_SENDS
    was = sends.read_text() if sends.exists() else None
    writes = _writes(json.loads(state.read_text()))
    code, out = tpr._close(root, branch[:3], capsys, monkeypatch, check_only=True)
    assert code == 0 and out["renumbered"] == {TAKEN: GIVEN}, out
    assert out.get("renumbered_note") == sdlc.closing.RENUMBERED_NOTE, out
    assert _writes(json.loads(state.read_text())) == writes
    assert (sends.read_text() if sends.exists() else None) == was
    if land == "pr":
        _, out = tpr._yes(root, branch[:3], capsys, monkeypatch)
        assert out["state"] == "proposed" and out.get("renumbered_note"), out


@pytest.mark.parametrize("land", ["local", "pr", "direct"])
def test_a_close_commit_names_a_new_id_only_when_it_is_final(
    tmp_path, gh, capsys, monkeypatch, land
) -> None:
    """739 R11: with the register on issues, a local close's `Close` commit names the id it filed
    under; a pull request's or a direct landing's, made before its finish gives the id, never
    does."""
    import test_pull_request as tpr

    _a_close(tmp_path, capsys, monkeypatch, land, None, True)
    message = tpr._git(tmp_path / "repo", "log", "--format=%B", "-1", "--grep=^Close ", "main")
    assert (f"Filed {TAKEN} as {GIVEN}" in message) is (land == "local"), message


# ---------------------------------------------------------------- R12, R13


def _issues(state: dict) -> dict[int, dict]:
    return {i["number"]: i for i in state["issues"]}


def _new(root: Path, capsys, slug: str, seed: str, worktree: bool = True) -> tuple[int, str]:
    capsys.readouterr()
    code = sdlc.cmd_new(root, slug, 1, None, worktree=worktree, seed=seed)
    said = capsys.readouterr()
    return code, said.out + said.err


def test_a_seed_issue_becomes_the_change_issue(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    code, said = _new(root, capsys, "reopen-drafts", "2026-12-01-1")
    assert code == 0, said
    assert "took" in said and "issues/1" in said
    assert not [c for c in gh()["calls"] if c[:2] == ["issue", "create"]], "no issue opened"
    issue = _issues(gh())[1]
    assert {"sdlc", "tier: 1", "stage: plan", "sdlc:idea"} <= _labels(issue)
    assert issue["body"].startswith("<!-- sdlc:reopen-drafts -->\n")
    assert issue["comments"][0]["body"].startswith("<!-- sdlc:entry:2026-12-01-1 -->")
    assert (root / ".claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts").is_dir()
    assert "2026-12-01-1" in [e["id"] for e in sdlc.inbox_entries(root)]
    # Refused: a seed whose issue is a change's already, and one with no open issue.
    code, said = _new(root, capsys, "again", "2026-12-01-1")
    assert code == 1 and "a change's already" in said
    code, said = _new(root, capsys, "missing", "2026-12-09-9")
    assert code == 1 and "no open issue" in said
    # A nit's issue is its theme's: the change opens its own, as any change does.
    code, said = _new(root, capsys, "docs-nits", "2026-12-01-3")
    assert code == 0, said
    assert "opened" in said and "issues/4" in said
    assert _labels(_issues(gh())[3]) == {"sdlc:nit", "theme:docs"}
    # Retiring the lead seed, as close does, leaves closing its issue to the archive's Closes #1.
    seen = sdlc.register_github.plan(
        root, sdlc.register_edits(retire=["2026-12-01-1"]), landing=True)  # fmt: skip
    assert sdlc.register_github.write(root, {**seen, "retired_ids": seen["retire"]})[1] is None
    issue = _issues(gh())[1]
    assert issue["state"] == "OPEN" and "sdlc" in _labels(issue)
    assert issue["comments"][0]["body"].startswith("<!-- sdlc:retired:2026-12-01-1 -->")


def test_the_file_register_takes_a_seed_as_any_change(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path, "file")
    _seeded(tmp_path, _holders())
    code, said = _new(root, capsys, "reopen-drafts", "2026-12-01-1")
    assert code == 0, said
    assert "opened" in said and "issues/4" in said
    assert "sdlc" not in _labels(_issues(gh())[1])


def test_a_dropped_change_leaves_its_seed_open(tmp_path, gh, capsys, monkeypatch) -> None:
    import intents
    import test_archive as ta

    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    seed = {"sdlc:idea", "theme:drafts", "priority:high"}
    assert _new(root, capsys, "reopen-drafts", "2026-12-01-1")[0] == 0
    folder = root / ".claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts"
    intents.write(folder / "intent.md")
    intent = folder / "intent.md"
    intent.write_text(intent.read_text() + "\n## Dropped\n\nNot wanted now.\n", encoding="utf-8")
    assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
    body = sdlc.register_github.seed_body("2026-12-01-1", sdlc.parse_entries(IDEA)[0])
    capsys.readouterr()
    assert sdlc.cmd_sync(root, "001") == 0, capsys.readouterr()
    issue = _issues(gh())[1]
    assert issue["state"] == "OPEN" and _labels(issue) == seed and issue["body"] == body
    code, out = ta._close(root, capsys, "001")
    assert code == 0, out
    issue = _issues(gh())[1]
    assert issue["state"] == "OPEN" and _labels(issue) == seed and issue["body"] == body
    assert issue["comments"][0]["body"].startswith("<!-- sdlc:entry:2026-12-01-1 -->")
    assert len(issue["comments"]) == 1, "nothing posted: the Drop commit is the change's record"
    assert "2026-12-01-1" in [e["id"] for e in sdlc.inbox_entries(root)]
    # `new` failing after it took the issue gives it back.
    monkeypatch.setattr(sdlc, "_add_worktree", lambda *a: (None, "boom"))
    code, said = _new(root, capsys, "save-title", "2026-12-01-2")
    assert code == 1 and "gave back" in said, said
    issue = _issues(gh())[2]
    assert issue["state"] == "OPEN" and _labels(issue) == {"sdlc:bug"}
    assert "<!-- sdlc:save-title -->" not in issue["body"]


# ---------------------------------------------------------------- R14

NEW_IDEA = "## [2026-12-02-1] [idea] Pin a draft\nTheme: drafts\n\nA pinned draft stays on top.\n"
NOTES = "# Pin a draft\n\nWhy pinning, and what it costs.\n"


def _with_notes(root: Path) -> Path:
    source = _edit(root, NEW_IDEA)
    (source.parent / "2026-12-02-1.notes.md").write_text(NOTES, encoding="utf-8", newline="\n")
    return source


def _notes_out(root: Path, capsys, ident: str) -> str:
    capsys.readouterr()
    assert sdlc.cmd_entries(root, [], notes=ident) == 0
    return capsys.readouterr().out


@pytest.mark.parametrize("backend", ["file", "issues"])
def test_notes_go_with_the_entry(tmp_path, gh, capsys, backend) -> None:
    """Written beside the edit file before the commit: moved to the filed path with the file
    register, posted on the entry's issue with issues; never in the register's text, and read back
    by `entries --notes` and `take-notes` alike."""
    root = _repo(tmp_path, backend)
    _seeded(tmp_path, _holders())
    if backend == "file":
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / ".sdlc" / "work" / "inbox.md").write_text(FILE_TEXT, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "register")
    source = _with_notes(root)
    code, report = _commit(root, capsys, source, notes=["2026-12-02-1"])
    assert code == 0, report
    (said,) = report["notes"]
    assert said["id"] == "2026-12-02-1" and said["why"] is None, said
    assert not (source.parent / "2026-12-02-1.notes.md").exists(), "moved, not copied"
    if backend == "file":
        assert Path(said["path"]) == sdlc.filed_notes(sdlc.main_root(root), "2026-12-02-1")
    else:
        issue = _issues(gh())[4]
        assert [c["body"] for c in issue["comments"]][1] == (
            "<!-- sdlc:notes:2026-12-02-1 -->\n" + NOTES
        )
        assert said["url"] == issue["comments"][1]["url"]
        assert not sdlc.filed_notes(sdlc.main_root(root), "2026-12-02-1").exists()
    assert "Why pinning" not in (sdlc.register_of(root).read(root) or "")
    assert _notes_out(root, capsys, "2026-12-02-1") == NOTES
    assert _notes_out(root, capsys, "2026-12-01-1") == ""
    # take-notes reads them where they are kept, into the change that takes the seed.
    capsys.readouterr()
    assert sdlc.cmd_new(root, "pin-drafts", 1, None, worktree=True) == 0
    tree = next((root / ".claude" / "worktrees").glob("*-pin-drafts"))
    folder = tree / ".sdlc" / "work" / tree.name
    intent = folder / "intent.md"
    intent.write_text(
        intent.read_text().replace("idea:", "idea: 2026-12-02-1", 1), encoding="utf-8"
    )
    capsys.readouterr()
    assert sdlc.cmd_take_notes(root, tree.name[:3]) == 0, capsys.readouterr()
    taken = json.loads(capsys.readouterr().out)
    assert taken["notes"] == ["2026-12-02-1"], taken
    assert (tree / sdlc.run_records.CHANGE_NOTES).read_text(encoding="utf-8") == NOTES


# ---------------------------------------------------------------- R15


def test_triage_on_issues(tmp_path, gh, capsys) -> None:
    """An entry filed from an intake issue is on GitHub before the issue is told, held on that
    issue itself (585 R5); a verdict is a comment on its own issue, read back as the record. No
    commit is made."""
    root = _repo(tmp_path)
    filed = _issue(10, "Pinned drafts vanish", [], "They vanish.", [])
    twice = _issue(11, "Saving loses the title", [], "Again.", [])
    _seeded(tmp_path, [*_holders(), filed, twice])
    head = _git(root, "rev-parse", "HEAD")
    bug = ("## [2026-12-02-1] [bug] Pinned drafts vanish\nSeverity: med\nIssue: #10\n\n"
           "A pinned draft is gone after a reload.\n")  # fmt: skip
    code, report = _commit(root, capsys, _edit(root, bug), triaged=["11=duplicate:#2"],
                           whys=["11=Filed twice."])  # fmt: skip
    assert code == 0, report
    assert _git(root, "rev-parse", "HEAD") == head, "no commit"
    issues = _issues(gh())
    assert not [n for n, i in issues.items() if i["title"] == "Pinned drafts vanish" and n != 10]
    said = sdlc.recorded_issues(root)
    assert said[10]["comment"] == (
        "Filed as 2026-12-02-1 ([bug]) on this issue, which the change that takes it up will close."
    ), said[10]
    verdict = issues[11]["comments"][-1]["body"]
    assert verdict.startswith("<!-- sdlc:verdict -->\nTriaged: verdict=duplicate ref=#2\n")
    assert said[11]["close"] == "not planned" and said[11]["parent"] == 2
    assert said[11]["comment"] == "Closed as duplicate: Filed twice."
    # A stranger's verdict-shaped comment records nothing.
    state = gh()
    state["issues"].append(
        _issue(
            20,
            "Other",
            [],
            "x",
            [
                _comment(
                    20,
                    90,
                    sdlc.register_github.verdict_comment("duplicate", "#2", "no"),
                    "NONE",
                    "x",
                )
            ],
        )
    )
    (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
    assert list(sdlc.register_github.verdicts(root)) == [11]
    assert 20 not in sdlc.recorded_issues(root)


def test_a_stopped_verdict_posts_once(tmp_path, gh, monkeypatch) -> None:
    """610: triage's verdict comment lands and loses its answer, so the send record holds it
    `sending`; the rerun's `there()`, which reads the verdicts afresh, finds it, and the comment
    is on the issue once. No earlier read stands before `_post_once()`, as `plan()`'s does before
    `_Run.once()` (587), so the skip is reachable and kept."""
    root = _repo(tmp_path)
    _seeded(tmp_path, [_issue(11, "Saving loses the title", [], "Again.", [])])
    post = sdlc.register_github.post_verdict
    monkeypatch.setenv("FAKE_GH_FAIL_AFTER", "1")
    url, why = post(root, 11, "duplicate", "#2", "Filed twice.")
    assert url is None and why, (url, why)
    [held] = sdlc.register_github.sends(sdlc.main_root(root)).values()
    assert held["state"] == "sending", held
    monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
    assert post(root, 11, "duplicate", "#2", "Filed twice.")[1] is None
    comments = [c["body"] for c in _issues(gh())[11]["comments"]]
    assert len(comments) == 1 and comments[0].startswith("<!-- sdlc:verdict -->\n"), comments
    [held] = sdlc.register_github.sends(sdlc.main_root(root)).values()
    assert held["state"] == "done", held


def _stopped(root: Path, key: str) -> None:
    """A run that recorded `sending` under `key` and stopped before its post went up."""
    sdlc.register_github._record(sdlc.main_root(root), key, state="sending")


def test_a_stopped_verdict_is_posted_over_an_older_one(tmp_path, gh) -> None:
    """621: the issue holds an older verdict; a run stopped after `sending` and before its new
    one went up. The rerun posts the new verdict, once, and a third run posts nothing."""
    root = _repo(tmp_path)
    rg = sdlc.register_github
    old = {
        **_comment(11, 5, rg.verdict_comment("wontfix", "-", "Not now.")),
        "createdAt": "2026-10-26T00:0005",
    }  # before the fake's clock, as an older one is
    _seeded(tmp_path, [_issue(11, "Saving loses the title", [], "Again.", [old])])
    body = rg.verdict_comment("duplicate", "#2", "Filed twice.")
    _stopped(root, f"verdict:11:{rg._digest(body)}")
    for _ in range(2):
        url, why = rg.post_verdict(root, 11, "duplicate", "#2", "Filed twice.")
        assert why is None and url, (url, why)
    bodies = [c["body"] for c in _issues(gh())[11]["comments"]]
    assert bodies.count(body) == 1 and len(bodies) == 2, bodies
    assert rg.verdicts(root)[11] == {"verdict": "duplicate", "ref": "#2", "why": "Filed twice."}


def test_a_stopped_verdict_with_spaced_words_posts_once(tmp_path, gh, monkeypatch) -> None:
    """621: a why with a doubled space or a tab, whose post landed before the run stopped, is
    found as itself on the rerun, never posted again."""
    root = _repo(tmp_path)
    rg = sdlc.register_github
    _seeded(tmp_path, [_issue(11, "Saving loses the title", [], "Again.", [])])
    monkeypatch.setenv("FAKE_GH_FAIL_AFTER", "1")
    assert rg.post_verdict(root, 11, "duplicate", "#2", "Filed  twice,\tsadly.")[1]
    monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
    assert rg.post_verdict(root, 11, "duplicate", "#2", "Filed  twice,\tsadly.")[1] is None
    assert len(_issues(gh())[11]["comments"]) == 1


def test_stopped_notes_are_posted_over_older_ones(tmp_path, gh) -> None:
    """621: the entry holds older notes; a run stopped after `sending` and before the new notes
    went up. The rerun posts them, once, and a third run posts nothing."""
    root = _repo(tmp_path)
    rg = sdlc.register_github
    mark = "<!-- sdlc:notes:2026-12-01-1 -->\n"
    holders = _holders()
    old = {**_comment(1, 7, mark + "Old notes.\n"), "createdAt": "2026-10-26T00:0007"}
    holders[0]["comments"].append(old)  # before the fake's clock, as an older one is (752)
    _seeded(tmp_path, holders)
    text = "New notes.\n"
    _stopped(root, f"notes:2026-12-01-1:{rg._digest(text)}")
    for _ in range(2):
        url, why = rg.post_notes(root, "2026-12-01-1", text)
        assert why is None and url, (url, why)
    bodies = [c["body"] for c in _issues(gh())[1]["comments"] if c["body"].startswith(mark)]
    assert bodies == [mark + "Old notes.\n", mark + text], bodies


def test_newest_and_view_order_comments_alike() -> None:
    """752 (2026-12-31-1): `_newest()` and `view()` order an issue's comments by one function,
    `_comment_order()`: by creation time, then id, a comment with no id yet last among its time.
    Where ids and dates disagree, the later dated is the newer for both."""
    rg = sdlc.register_github
    mark = "<!-- sdlc:notes:2026-12-01-1 -->"
    comments = [
        {"id": 9, "created": "2026-12-01T00:01", "association": "OWNER", "body": f"{mark}\nOld.\n"},
        {"id": 8, "created": "2026-12-01T00:02", "association": "OWNER", "body": f"{mark}\nNew.\n"},
        {"id": None, "created": "2026-12-01T00:01", "association": "OWNER", "body": "x"},
    ]
    ordered = sorted(comments, key=rg._comment_order)
    assert [c["id"] for c in ordered] == [9, None, 8]
    assert rg._newest({"comments": comments}, mark) == "New.\n"


def test_an_entrys_newest_notes_are_read(tmp_path, gh) -> None:
    """623: an entry with two notes comments reads as the newer a member wrote; an outsider's
    newer comment carrying the mark never replaces it."""
    root = _repo(tmp_path)
    rg = sdlc.register_github
    mark = "<!-- sdlc:notes:2026-12-01-1 -->\n"
    holders = _holders()
    holders[0]["comments"] += [
        _comment(1, 7, mark + "Old notes.\n"),
        _comment(1, 8, mark + "New notes.\n"),
        _comment(1, 9, mark + "Not theirs.\n", "NONE", "stranger"),
    ]
    _seeded(tmp_path, holders)
    assert rg.notes_of(root, "2026-12-01-1") == "New notes.\n"


# ---------------------------------------------------------------- 585: the filed issue adopted

FILED_BODY = "They vanish.\r\n\r\nSteps: pin one, reload.\n"
FILED_BUG = ("## [2026-12-02-1] [bug] Pinned drafts vanish\nSeverity: med\nPriority: high\n"
             "Issue: #10\n\nA pinned draft is gone after a reload.\n")  # fmt: skip


def _filed(**more) -> dict:
    """Issue #10, filed by someone without push access, as intake offers it."""
    return {**_issue(10, "pinned drafts gone??", [], FILED_BODY, []), "author": "ana", **more}


def test_an_idea_filed_from_an_issue_is_held_on_it(tmp_path, gh, capsys) -> None:
    """585 R1: the bug filed from #10 is held on #10 itself: its labels and the entry comment, no
    issue opened, #10's title and body as the filer left them."""
    root = _repo(tmp_path)
    _seeded(tmp_path, [*_holders(), _filed()])
    code, report = _commit(root, capsys, _edit(root, FILED_BUG))
    assert code == 0, report
    assert not [c for c in gh()["calls"] if c[:2] == ["issue", "create"]], "no issue opened"
    issues = _issues(gh())
    assert set(issues) == {1, 2, 3, 10}
    adopted = issues[10]
    entry = sdlc.parse_entries(FILED_BUG)[0]
    assert _labels(adopted) == sdlc.register_github.labels_of(entry) == {
        "sdlc:bug", "priority:high"}  # fmt: skip
    assert [c["body"] for c in adopted["comments"]] == [
        sdlc.register_github.entry_comment("2026-12-02-1", FILED_BUG)]  # fmt: skip
    assert (adopted["title"], adopted["body"]) == ("pinned drafts gone??", FILED_BODY)
    held = [n for n, i in issues.items() for c in i["comments"] if "sdlc:entry:2026-12-02-1" in
            c["body"]]  # fmt: skip
    assert held == [10]


@pytest.mark.parametrize(
    "case",
    ["closed", "change", "landed", "retired", "holds-an-entry", "no-issue-line", "unreadable"],
)
def test_an_entry_whose_issue_cant_be_adopted_opens_its_own(tmp_path, gh, capsys, case) -> None:
    """585 R2: an `Issue:` number closed, a change's, landed, retired or already holding an entry,
    and an entry with no `Issue:` line, get an issue of their own, as before; a number GitHub
    can't read fails the write and opens nothing."""
    root = _repo(tmp_path)
    nit = NIT.replace("01-3]", "01-9]")
    held = _comment(10, 9, sdlc.register_github.entry_comment("2026-12-01-9", nit))
    filed = {
        "closed": _filed(state="CLOSED"),
        "change": _filed(labels=[{"name": "sdlc"}]),
        "landed": _filed(labels=[{"name": "landed"}]),
        "retired": _filed(labels=[{"name": "sdlc:retired"}]),
        "holds-an-entry": _filed(comments=[held]),
        "no-issue-line": _filed(),
        "unreadable": None,
    }[case]
    _seeded(tmp_path, [*_holders(), *([filed] if filed else [])])
    text = FILED_BUG.replace("Issue: #10\n", "") if case == "no-issue-line" else FILED_BUG
    before = _issues(gh()).get(10)
    code, report = _commit(root, capsys, _edit(root, text))
    made = [c for c in gh()["calls"] if c[:2] == ["issue", "create"]]
    if case == "unreadable":
        assert code == 1 and any("#10" in r for r in report["refusals"]), report
        assert not made, "never a copy in its place"
        return
    assert code == 0, report
    assert len(made) == 1, made
    assert _issues(gh()).get(10) == before, "#10 untouched"
    [own] = [i for n, i in _issues(gh()).items() if n not in (1, 2, 3, 10)]
    assert own["comments"][0]["body"].startswith("<!-- sdlc:entry:2026-12-02-1 -->")


def test_an_adoption_stopped_part_way_finishes_once(tmp_path, gh, capsys, monkeypatch) -> None:
    """585 R3: the label edit and the entry's post each land and lose their answer in turn; the
    rerun finishes, labelling #10 once and posting its entry once, and opens nothing."""
    clean = _repo(tmp_path / "clean")
    monkeypatch.setenv("FAKE_GH_STATE", str(tmp_path / "clean.json"))
    _seeded(tmp_path, [*_holders(), _filed()])
    (tmp_path / "gh.json").rename(tmp_path / "clean.json")
    assert _commit(clean, capsys, _edit(clean, FILED_BUG))[0] == 0
    want = json.loads((tmp_path / "clean.json").read_text())
    assert [c[:2] for c in _writes(want)] == [["issue", "edit"], ["issue", "comment"]]
    for k in range(1, len(_writes(want)) + 1):
        root = _repo(tmp_path / f"run{k}")
        state = tmp_path / f"run{k}.json"
        monkeypatch.setenv("FAKE_GH_STATE", str(state))
        _seeded(tmp_path, [*_holders(), _filed()])
        (tmp_path / "gh.json").rename(state)
        monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(k))
        assert _commit(root, capsys, _edit(root, FILED_BUG))[0] == 1, k
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
        code, report = _commit(root, capsys, _edit(root, FILED_BUG))
        assert code == 0, (k, report)
        got = json.loads(state.read_text())
        assert got["issues"] == want["issues"], k
        assert sorted(map(str, _writes(got))) == sorted(map(str, _writes(want))), k


def test_an_adopted_issue_is_read_as_its_seed(tmp_path, gh, capsys) -> None:
    """585 R4: with no seed marker in the filer's body, the seed's id is read from the member's
    entry comment, so every reader finds #10 as 2026-12-02-1's issue, and nothing is a problem."""
    root = _repo(tmp_path)
    _seeded(tmp_path, [*_holders(), _filed()])
    assert _commit(root, capsys, _edit(root, FILED_BUG))[0] == 0
    rg = sdlc.register_github
    seen = rg.view(rg.fresh(root))
    assert seen["seeds"].get("2026-12-02-1") == 10, seen["seeds"]
    assert rg.holder_of(root, "2026-12-02-1") == 10
    assert rg.seed_of(root, 10) == ("2026-12-02-1", sdlc.parse_entries(FILED_BUG)[0])
    assert rg.problems(root) == []


@pytest.mark.parametrize("who", ["nobody", "stranger"])
def test_a_seed_label_with_no_entry_is_a_problem(tmp_path, gh, who) -> None:
    """585 R4: an issue carrying `sdlc:bug` with no seed marker and no entry a member wrote is a
    problem naming it, and never a seed, whatever entry-shaped comment someone else left."""
    root = _repo(tmp_path)
    comments = [] if who == "nobody" else [_comment(10, 9, sdlc.register_github.entry_comment(
        "2026-12-02-1", FILED_BUG), "NONE", "ana")]  # fmt: skip
    _seeded(tmp_path, [*_holders(), _filed(labels=[{"name": "sdlc:bug"}], comments=comments)])
    rg = sdlc.register_github
    seen = rg.view(rg.fresh(root))
    assert 10 not in seen["seeds"].values() and "2026-12-02-1" not in seen["entries"]
    found = rg.problems(root)
    assert any(p.startswith("#10 ") and "no entry" in p for p in found), found


def _taken(tmp_path, capsys) -> tuple[Path, Path]:
    """#10 adopted as 2026-12-02-1's issue, then taken by change `keep-pins` (`new --seed`)."""
    root = _repo(tmp_path)
    _seeded(tmp_path, [*_holders(), _filed()])
    assert _commit(root, capsys, _edit(root, FILED_BUG))[0] == 0
    code, said = _new(root, capsys, "keep-pins", "2026-12-02-1")
    assert code == 0, said
    assert "took" in said and "issues/10" in said, said
    return root, root / ".claude/worktrees/010-keep-pins/.sdlc/work/010-keep-pins"


def test_a_change_takes_an_adopted_issue(tmp_path, gh, capsys) -> None:
    """585 R7: `new --seed` takes the adopted #10 as the change's own, its body the change's
    marker, then `FILED_MARK` alone on a line, then the filer's body byte for byte; no issue opened.
    """
    _taken(tmp_path, capsys)
    assert not [c for c in gh()["calls"] if c[:2] == ["issue", "create"]], "no issue opened"
    issue = _issues(gh())[10]
    assert {"sdlc", "tier: 1", "stage: plan", "sdlc:bug"} <= _labels(issue)
    mark = sdlc.register_github.FILED_MARK
    assert mark == "<!-- sdlc:filed -->"
    assert issue["body"] == f"<!-- sdlc:keep-pins -->\n{mark}\n{FILED_BODY}", issue["body"]
    assert issue["title"] == "pinned drafts gone??"


def test_sync_keeps_a_filed_issue_s_title(tmp_path, gh, capsys) -> None:
    """585 R13: sync never retitles the change's issue someone filed: no `--title` edit, and the
    filer's title stays."""
    import intents

    root, folder = _taken(tmp_path, capsys)
    intents.write(folder / "intent.md")
    rec = sdlc.load_change(folder, root)
    assert sdlc.TITLE_ID_RE.sub("", rec["title"]) != "pinned drafts gone??"
    capsys.readouterr()
    assert sdlc.cmd_sync(root, "010") == 0, capsys.readouterr()
    assert not [c for c in gh()["calls"] if c[:2] == ["issue", "edit"] and "--title" in c]
    assert _issues(gh())[10]["title"] == "pinned drafts gone??"


def test_a_dropped_change_gives_the_filed_issue_back(tmp_path, gh, capsys, monkeypatch) -> None:
    """585 R9: a change dropped from an issue someone filed gives it back as filed: its body the
    filer's, byte for byte, the change's labels off and the seed's kept, open, through sync and
    close alike; and `new` failing after it took one gives it back the same way."""
    import intents
    import test_archive as ta

    root, folder = _taken(tmp_path, capsys)
    seed = {"sdlc:bug", "priority:high"}
    intents.write(folder / "intent.md")
    intent = folder / "intent.md"
    intent.write_text(intent.read_text() + "\n## Dropped\n\nNot wanted now.\n", encoding="utf-8")
    assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
    capsys.readouterr()
    assert sdlc.cmd_sync(root, "010") == 0, capsys.readouterr()
    issue = _issues(gh())[10]
    assert (issue["state"], _labels(issue), issue["body"]) == ("OPEN", seed, FILED_BODY), issue
    code, out = ta._close(root, capsys, "010")
    assert code == 0, out
    issue = _issues(gh())[10]
    assert (issue["state"], _labels(issue), issue["body"]) == ("OPEN", seed, FILED_BODY), issue
    assert sdlc.register_github.seed_of(root, 10)[0] == "2026-12-02-1"
    # `new` failing after it took the issue gives the filer's body back.
    monkeypatch.setattr(sdlc, "_add_worktree", lambda *a: (None, "boom"))
    code, said = _new(root, capsys, "keep-pins-again", "2026-12-02-1")
    assert code == 1 and "gave back" in said, said
    issue = _issues(gh())[10]
    assert (issue["state"], _labels(issue), issue["body"]) == ("OPEN", seed, FILED_BODY), issue


def test_a_filed_issue_github_closed_keeps_its_filers_part(tmp_path, gh, capsys) -> None:
    """792 R11: the change's issue someone filed, closed by GitHub before close wrote it, gets the
    landed text above `FILED_MARK` and its labels, while the filer's part and title stay."""
    import intents
    import test_archive as ta

    root, folder = _taken(tmp_path, capsys)
    intents.write(folder / "intent.md")
    capsys.readouterr()
    assert sdlc.cmd_sync(root, "010") == 0, capsys.readouterr()
    intent = folder / "intent.md"
    intent.write_text(intent.read_text().replace("impact:\n", "impact: none\n", 1))
    assert ta._ship_all(root, "010") == 0
    tree = sdlc.checkout_of(folder)
    ta._git(tree, "add", "-A")
    ta._git(tree, "commit", "-q", "-m", "ship 010-keep-pins")
    state = gh()
    issue = _issues(state)[10]
    opened = issue["body"]
    issue["state"], issue["reason"] = "CLOSED", "completed"
    ta._put(state)
    code, out = ta._close(root, capsys, "010")
    assert code == 0, out
    issue = _issues(gh())[10]
    mark = sdlc.register_github.FILED_MARK
    assert issue["body"] != opened and issue["body"].endswith(f"\n{mark}\n{FILED_BODY}"), issue
    assert issue["title"] == "pinned drafts gone??"
    assert "stage: shipped" in _labels(issue) and "stage: plan" not in _labels(issue)


def test_preflight_names_a_filed_own_issue(tmp_path, gh, capsys, monkeypatch) -> None:
    """585 R11: preflight's `closes` part names the change's own issue when someone filed it
    (`filed`), and says why when the register on issues can't be read (`filed_unread`); a change
    on the plugin's own seed issue gets neither."""
    import intents

    root, folder = _taken(tmp_path, capsys)
    intents.write(folder / "intent.md")
    capsys.readouterr()
    assert sdlc.cmd_preflight(root, "010") == 0
    said = json.loads(capsys.readouterr().out)["closes"]
    assert said.get("filed") == [10] and "filed_unread" not in said, said
    cache = sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_CACHE
    cache.unlink()
    monkeypatch.setenv("FAKE_GH_FAIL", "list")
    said = sdlc._closes_report(root, folder)
    assert "filed" not in said and "couldn't be read" in said.get("filed_unread", ""), said
    monkeypatch.delenv("FAKE_GH_FAIL")
    assert _new(root, capsys, "reopen-drafts", "2026-12-01-1")[0] == 0
    other = root / ".claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts"
    said = sdlc._closes_report(root, other)
    assert "filed" not in said and "filed_unread" not in said, said


def _rebody(tmp_path: Path, root: Path, number: int, body: str) -> None:
    """Issue `number`'s body edited on GitHub, as its filer can, and the register's copy dropped."""
    state = json.loads((tmp_path / "gh.json").read_text())
    next(i for i in state["issues"] if i["number"] == number)["body"] = body
    (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
    (sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_CACHE).unlink(missing_ok=True)


@pytest.mark.parametrize("edit", ["mark-removed", "seed-marker-planted"])
def test_a_filed_own_issue_stays_filed_whatever_its_body(tmp_path, gh, capsys, edit) -> None:
    """585 R11 (round 1): `filed` is read from the member's entry, whose `Issue:` names its own
    issue, never from the body its filer can edit: removing the mark, or planting a seed marker,
    leaves it `filed`."""
    root, folder = _taken(tmp_path, capsys)
    planted = "<!-- sdlc:seed:2026-12-02-1 -->\n" if edit == "seed-marker-planted" else ""
    _rebody(tmp_path, root, 10, f"<!-- sdlc:keep-pins -->\n{planted}{FILED_BODY}")
    said = sdlc._closes_report(root, folder)
    assert said.get("filed") == [10], said


def test_a_planted_seed_marker_still_gets_the_filed_mark(tmp_path, gh, capsys) -> None:
    """585 R7 (round 1): a filer who plants `<!-- sdlc:seed:<id> -->` in their body before a change
    takes it still has their body kept below `FILED_MARK`: what decides is the member's entry."""
    root = _repo(tmp_path)
    _seeded(tmp_path, [*_holders(), _filed()])
    assert _commit(root, capsys, _edit(root, FILED_BUG))[0] == 0
    planted = f"<!-- sdlc:seed:2026-12-02-1 -->\n{FILED_BODY}"
    _rebody(tmp_path, root, 10, planted)
    code, said = _new(root, capsys, "keep-pins", "2026-12-02-1")
    assert code == 0, said
    mark = sdlc.register_github.FILED_MARK
    assert _issues(gh())[10]["body"] == f"<!-- sdlc:keep-pins -->\n{mark}\n{planted}"


def test_a_planted_seed_marker_takes_no_other_seed() -> None:
    """585 R4 (round 1): a body marker naming another seed, on a holder whose member's entry is its
    own, never takes that seed's id: the entry decides."""
    rg = sdlc.register_github

    def holder(n: int, kind: str, body: str, ident: str, text: str) -> dict:
        comment = {"id": n, "body": rg.entry_comment(ident, text), "association": "OWNER",
                   "author": "me", "created": f"2026-12-01T00:0{n}"}  # fmt: skip
        return {"number": n, "url": "u", "state": "OPEN", "labels": [f"sdlc:{kind}"],
                "body": body, "comments": [comment]}  # fmt: skip

    seen = rg.view([
        holder(5, "bug", "<!-- sdlc:seed:2026-12-01-1 -->\nmine", "2026-12-02-1", FILED_BUG),
        holder(7, "idea", "<!-- sdlc:seed:2026-12-01-1 -->\n", "2026-12-01-1", IDEA),
    ])  # fmt: skip
    assert seen["seeds"] == {"2026-12-02-1": 5, "2026-12-01-1": 7}, seen["seeds"]


def test_a_pending_adoption_ignores_a_planted_seed_marker(tmp_path, gh, capsys) -> None:
    """585 R4 (patch 1, D6): between `filed()`'s label and `post()`'s entry, a stopped run's
    window, the issue someone filed holds no entry yet; a seed marker its filer planted in the body
    never takes that seed's id while an `adopt:<id>:<N>` key names the issue, and `problems()` says
    it waits on its entry. With no such key the body's marker still decides, as for a plugin's
    holder a stopped run opened."""
    rg = sdlc.register_github
    real = {"id": 1, "body": rg.entry_comment("2026-12-01-1", IDEA), "association": "OWNER",
            "author": "me", "created": "2026-12-01T00:01"}  # fmt: skip
    holders = [
        {"number": 5, "url": "u", "state": "OPEN", "labels": ["sdlc:bug"],
         "body": "<!-- sdlc:seed:2026-12-01-1 -->\nmine", "comments": []},
        {"number": 7, "url": "u", "state": "OPEN", "labels": ["sdlc:idea"],
         "body": "<!-- sdlc:seed:2026-12-01-1 -->\n", "comments": [real]},
    ]  # fmt: skip
    assert rg.view(holders)["seeds"] == {"2026-12-01-1": 5}, "the fallback, with no key"
    seen = rg.view(holders, {5})
    assert seen["seeds"] == {"2026-12-01-1": 7}, seen["seeds"]
    assert [p for p in seen["problems"] if p.startswith("#5 ")], seen["problems"]
    # The readers pass what `REGISTER_SENDS` holds.
    root = _repo(tmp_path)
    planted = {**_filed(labels=[{"name": "sdlc:bug"}]),
               "body": "<!-- sdlc:seed:2026-12-03-1 -->\n" + FILED_BODY}  # fmt: skip
    _seeded(tmp_path, [*_holders(), planted])
    assert not [p for p in rg.problems(root) if p.startswith("#10 ")], rg.problems(root)
    rg._record(root, "adopt:2026-12-02-1:10", state="done", number=10)
    (sdlc.git_common_dir(root) / rg.REGISTER_CACHE).unlink(missing_ok=True)
    assert [p for p in rg.problems(root) if p.startswith("#10 ")], rg.problems(root)
    # Filing the seed the marker names puts its entry on an issue of its own, never on #10.
    third = "## [2026-12-03-1] [idea] Keep the pin order\n\nThe order is lost on a reload.\n"
    code, report = _commit(root, capsys, _edit(root, third))
    assert code == 0, report
    assert rg.holder_of(root, "2026-12-03-1") not in (None, 10), rg.holder_of(root, "2026-12-03-1")


def test_a_closed_own_issue_is_filed_unread(tmp_path, gh, capsys) -> None:
    """585 R11 (round 2): a filer who closes their own issue after a change took it drops it out of
    the open register, so preflight can't tell whether someone filed it: `filed_unread` says so for
    a change that takes a seed, never nothing; a change taking no seed gets neither."""
    root, folder = _taken(tmp_path, capsys)
    intent = folder / "intent.md"  # `/sdlc:intent` names the seed it takes
    text = intent.read_text(encoding="utf-8").replace("\nidea:\n", "\nidea: 2026-12-02-1\n", 1)
    intent.write_text(text, encoding="utf-8", newline="\n")
    state = json.loads((tmp_path / "gh.json").read_text())
    next(i for i in state["issues"] if i["number"] == 10)["state"] = "CLOSED"
    (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
    (sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_CACHE).unlink()
    said = sdlc._closes_report(root, folder)
    assert "filed" not in said and "#10 isn't open" in said.get("filed_unread", ""), said
    capsys.readouterr()
    assert sdlc.cmd_new(root, "plain", 1, None, worktree=True) == 0, capsys.readouterr()
    plain = next((root / ".claude" / "worktrees").glob("*-plain"))
    said = sdlc._closes_report(root, plain / ".sdlc" / "work" / plain.name)
    assert "filed" not in said and "filed_unread" not in said, said


def _factory(monkeypatch):
    """`factory.py`, loaded by path, its `sdlc.py` calls run in this process on this file's
    `sdlc`."""
    import in_process

    spec = importlib.util.spec_from_file_location(
        "factory_for_register", ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    )
    factory = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(factory)
    in_process.in_process(monkeypatch, factory, sdlc)
    return factory


def _naming_its_seed(folder: Path, seed: str | None) -> Path:
    """The change's intent written as `/sdlc:intent` writes it, its `idea:` naming `seed`, or
    empty, as a branch could leave it."""
    import intents

    intent = intents.write(folder / "intent.md")
    text = intent.read_text(encoding="utf-8")
    text = re.sub(r"(?m)^idea:.*$", f"idea: {seed}" if seed else "idea:", text, count=1)
    intent.write_text(text, encoding="utf-8", newline="\n")
    return intent


def _closed(tmp_path: Path, root: Path, number: int) -> None:
    """Issue `number` closed on GitHub, as its filer can, and the register's copy dropped."""
    state = json.loads((tmp_path / "gh.json").read_text())
    next(i for i in state["issues"] if i["number"] == number)["state"] = "CLOSED"
    (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
    (sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_CACHE).unlink(missing_ok=True)


def test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal(tmp_path, gh, capsys, monkeypatch):
    """585 R11 (round 2): the factory's `start` on a change `/sdlc:intent` opened on an issue
    someone filed records that issue in the records ledger while it can be read, once, so the
    filer closing it later still leaves the landing's `issue` signal on, through
    `intent_closes()`."""
    factory = _factory(monkeypatch)
    root, folder = _taken(tmp_path, capsys)
    _naming_its_seed(folder, "2026-12-02-1")
    tree = folder.parents[2]
    assert factory.landing.intent_closes(folder) is None
    capsys.readouterr()
    factory.cmd_start(tree, "010", "build")
    out = capsys.readouterr().out
    assert factory.landing.intent_closes(folder) == "[10]", out
    factory.record_filed_issue(tree, folder)
    assert factory.recorded_closes(folder) == ["[10]"], "once"
    state = json.loads((tmp_path / "gh.json").read_text())
    next(i for i in state["issues"] if i["number"] == 10)["state"] = "CLOSED"
    (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
    kinds: list[str] = []
    cfg = factory.load_config(tree)[0]
    factory.landing.land_signals(folder, tree, "READY", cfg, pre={"closes": {}}, kinds=kinds)
    assert "issue" in kinds, kinds


def test_an_own_issue_closed_before_start_keeps_its_signal(tmp_path, gh, capsys, monkeypatch):
    """585 R11 (patch 1, D5): a filer who closes their own issue before the factory's `start`
    leaves `closes` saying `filed_unread` (#N isn't open in the register); `start` records N in
    the ledger on that too, so the landing's `issue` signal holds even once the branch's intent
    has lost its `idea:` line, after which preflight sees no seed and says neither."""
    factory = _factory(monkeypatch)
    root, folder = _taken(tmp_path, capsys)
    intent = _naming_its_seed(folder, "2026-12-02-1")
    _closed(tmp_path, root, 10)
    tree = folder.parents[2]
    capsys.readouterr()
    factory.cmd_start(tree, "010", "build")
    out = capsys.readouterr().out
    assert factory.landing.intent_closes(folder) == "[10]", out
    _naming_its_seed(folder, None)
    assert "idea: 2026" not in intent.read_text(encoding="utf-8")
    said = sdlc._closes_report(root, folder)
    assert "filed" not in said and "filed_unread" not in said, said
    kinds: list[str] = []
    cfg = factory.load_config(tree)[0]
    factory.landing.land_signals(folder, tree, "READY", cfg, pre={"closes": said}, kinds=kinds)
    assert "issue" in kinds, kinds


SPLIT = ("## [2026-12-02-2] [idea] Keep the pin order\nIssue: #12\n\n"
         "Split from 012-reopen-drafts: the change didn't keep the order.\n")  # fmt: skip


def test_triage_tells_an_adopted_issue_once(tmp_path, gh, capsys) -> None:
    """585 R5: the issue holding its own entry is told once that the change taking it up closes
    it, never labelled `triaged` nor given a parent, its `needs-info` taken off, and passed over by
    the next full pass; a related issue still follows it; a split seed's says it stays open on this
    issue."""
    root = _repo(tmp_path)
    related = _issue(11, "drafts gone too", [], "Same here.", [])
    split = _issue(12, "the pin order", [], "Order is lost.", [])
    _seeded(tmp_path, [*_holders(), _filed(labels=[{"name": "needs-info"}]), related, split])
    bug = FILED_BUG.replace("Issue: #10\n", "Issue: #10, #11\n")
    code, report = _commit(root, capsys, _edit(root, bug + "\n" + SPLIT))
    assert code == 0, report
    said = sdlc.recorded_issues(root)
    assert said[10] == {
        "filed": "2026-12-02-1", "marker": "<!-- sdlc:intake:2026-12-02-1 -->", "parent": None,
        "comment": "Filed as 2026-12-02-1 ([bug]) on this issue, which the change that takes it up "
        "will close.", "close": None, "label": False,
    }  # fmt: skip
    assert said[11]["comment"] == "Filed with #10 as 2026-12-02-1; follow #10 for progress."
    assert said[11]["parent"] == 10 and said[11].get("label", True) is True
    assert said[12]["comment"] == (
        "Not resolved by 012-reopen-drafts; it stays open as 2026-12-02-2, on this issue."
    )
    capsys.readouterr()
    assert sdlc.cmd_mark_triaged(root) == 0, capsys.readouterr().out
    issues = _issues(gh())
    for n in (10, 12):
        assert not {"triaged", "needs-info"} & _labels(issues[n]), (n, issues[n]["labels"])
        assert not issues[n].get("parent"), n
        told = [c["body"] for c in issues[n]["comments"] if "sdlc:intake:" in c["body"]]
        assert told == [f"{said[n]['marker']}\n{said[n]['comment']}"], told
    assert "triaged" in _labels(issues[11]) and issues[11]["parent"] == 10
    before = len(gh()["calls"])
    assert sdlc.cmd_mark_triaged(root) == 0, capsys.readouterr().out
    again = [c for c in gh()["calls"][before:] if c[:1] == ["issue"] and c[2:3] in (["10"], ["12"])]
    assert again == [], again


# ---------------------------------------------------------------- R17


def test_retro_commit_on_issues(tmp_path, gh, capsys, monkeypatch) -> None:
    """The seeds and the re-rank go on GitHub under the send record, and the `Retrospective`
    commit holds no register path; a run stopped after a write finishes once on a rerun."""
    from datetime import date

    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    (root / ".sdlc" / "DIRECTION.md").write_text("# Direction\n\nGoals.\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "direction")
    (root / ".sdlc" / "DIRECTION.md").write_text("# Direction\n\nNew.\n", encoding="utf-8")
    seed = "## [2026-12-02-1] [idea] Name drafts\nTheme: drafts\n\nThe retrospective found it.\n"
    path = sdlc.main_root(root) / sdlc.REGISTER_EDITS / "2026-12-02.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"Set 2026-12-01-1 Priority: low\n\n{seed}", encoding="utf-8", newline="\n")
    monkeypatch.setenv("FAKE_GH_FAIL_AFTER", "1")
    capsys.readouterr()
    code = sdlc.retro.cmd_retro_commit(root, date(2026, 12, 2), path)
    out = json.loads(capsys.readouterr().out)
    assert code == 1 and "the register wasn't written" in out["refusals"][0], out
    assert path.is_file() and _git(root, "log", "-1", "--format=%s") == "direction"
    monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
    code = sdlc.retro.cmd_retro_commit(root, date(2026, 12, 2), path)
    out = json.loads(capsys.readouterr().out)
    assert code == 0, out
    assert _git(root, "log", "-1", "--format=%s") == "Retrospective 2026-12-02"
    landed = _git(root, "show", "--name-only", "--format=", "HEAD").split()
    assert ".sdlc/work/inbox.md" not in landed and ".sdlc/DIRECTION.md" in landed, landed
    issues = _issues(gh())
    assert "priority:low" in _labels(issues[1])
    made = [i for i in issues.values() if i["title"] == "Name drafts"]
    assert len(made) == 1 and len(made[0]["comments"]) == 1, "filed once"
    assert not path.exists()
    # 590 R10: the commit names the seed it filed, since no commit holds this register.
    seeds = _git(root, "log", "-1", "--format=%(trailers:key=Sdlc-Seeds,valueonly)")
    assert seeds.strip() == "2026-12-02-1"


# ---------------------------------------------------------------- R21

AGENT = re.compile(r"claude|anthropic|co-authored-by|generated with|\bagent\b|\bmodel\b", re.I)


def test_issue_text_names_no_agent() -> None:
    gh = sdlc.register_github
    entry = sdlc.parse_entries(IDEA)[0]
    texts = [
        gh.seed_body("2026-12-01-1", entry), gh.seed_body("2026-12-01-2",
                                                          sdlc.parse_entries(BUG)[0]),
        gh.nits_body("docs", ["2026-12-01-3"]), gh.nits_body("docs", []),
        gh.entry_comment("2026-12-01-1", IDEA),
        gh.retired_comment("2026-12-01-1", IDEA, "→ retired: declined"),
        gh.retired_comment("2026-12-01-3", NIT, "→ moved to #4", "moved"),
        gh.verdict_comment("duplicate", "#3", "Filed twice."),
    ]  # fmt: skip
    for text in texts:
        cut = text.replace(IDEA, "").replace(NIT, "")
        assert not AGENT.search(cut), cut


# ---------------------------------------------------------------- the register's history (590)


def _mark(n: int, cid: int, body: str, made: str, edited: str | None = None,
          assoc: str = "MEMBER", who: str = "pat") -> dict:  # fmt: skip
    """A comment on issue `n` as the fake GitHub keeps one, with real ISO times."""
    return {**_comment(n, cid, body, assoc, who), "createdAt": made, "updatedAt": edited or made}


def _retired(ident: str, text: str, why: str, kind: str = "retired") -> str:
    return sdlc.register_github.retired_comment(ident, text, why, kind)


def _history_issues() -> list[dict]:
    """The register's history on GitHub: an idea retired `declined` and a bug closed `wontfix`, a
    bug close retired with no reason and one taken in a change, a nit moved between two themes'
    issues, an entry filed before the window and edited inside it, triage's verdicts, and a
    stranger's retired mark and verdict."""
    entry = sdlc.register_github.entry_comment
    verdict = sdlc.register_github.verdict_comment
    nit5 = NIT.replace("2026-12-01-3", "2026-12-05-1")
    idea6 = IDEA.replace("2026-12-01-1", "2026-12-06-1")
    bug7 = BUG.replace("2026-12-01-2", "2026-12-06-2")
    bug8 = BUG.replace("2026-12-01-2", "2026-12-06-3")
    bug9 = BUG.replace("2026-12-01-2", "2026-12-06-4")
    day = "2026-12-{:02d}T10:00:00Z".format
    return [
        _issue(1, "Reopen drafts", ["sdlc:retired"], "", [
            _mark(1, 1, entry("2026-12-01-1", IDEA), day(1), day(1))]),
        _issue(2, "Name drafts", ["sdlc:retired"], "", [
            _mark(2, 2, _retired("2026-12-06-1", idea6, "→ retired: declined"), day(6), day(8))]),
        _issue(3, "Bugs", ["sdlc:retired"], "", [
            _mark(3, 3, _retired("2026-12-06-2", bug7, "→ retired: wontfix"), day(6), day(9)),
            _mark(3, 4, _retired("2026-12-06-3", bug8, "→ retired: retired"), day(6), day(9)),
            _mark(3, 5, _retired("2026-12-06-4", bug9, "→ taken in #12"), day(6), day(9)),
            _mark(3, 6, _retired("2026-12-01-2", BUG, "→ retired: wontfix"), day(6), day(9),
                  "NONE", "stranger")]),
        _issue(4, "Nits: docs", ["sdlc:nit"], "", [
            _mark(4, 7, _retired("2026-12-05-1", nit5, "→ moved to #5", "moved"), day(5), day(7))]),
        _issue(5, "Nits: style", ["sdlc:nit"], "", [
            _mark(5, 8, entry("2026-12-05-1", nit5.replace("Theme: docs", "Theme: style")),
                  day(7))]),
        _issue(6, "A report", [], "", [
            _mark(6, 9, verdict("resolved", "#3", ""), day(8)),
            _mark(6, 10, verdict("wontfix", "-", "No."), day(9)),
            _mark(6, 11, verdict("wontfix", "-", "No."), day(9), None, "NONE", "stranger")]),
        _issue(9, "Drafts", ["sdlc:idea"], "", [
            _mark(9, 12, entry("2026-12-01-1", IDEA), day(1), day(10))]),
    ]  # fmt: skip


def test_history_counts_members_alone(tmp_path, gh) -> None:
    """590 R4: a stranger's retired mark and verdict count for nothing; a member's verdicts are
    read with their time, and no login reaches what is read."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _history_issues())
    seen = sdlc.register_github.history(root, "2026-12-04T00:00:00Z")
    assert [(r["id"], r["reason"]) for r in seen["retired"]] == [
        ("2026-12-06-1", "declined"), ("2026-12-06-2", "wontfix"),
    ]  # fmt: skip
    assert seen["verdicts"] == [
        {"verdict": "resolved", "at": "2026-12-08T10:00:00Z"},
        {"verdict": "wontfix", "at": "2026-12-09T10:00:00Z"},
    ]
    assert "pat" not in json.dumps(seen) and "stranger" not in json.dumps(seen)


def test_a_moved_nit_is_filed_once(tmp_path, gh) -> None:
    """590 R4: a nit moved between two themes' issues is filed once, at its first comment's
    time, its text the newest mark's."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _history_issues())
    seen = sdlc.register_github.history(root, "2026-12-04T00:00:00Z")
    assert seen["filed"]["2026-12-05-1"] == {"kind": "nit", "at": "2026-12-05T10:00:00Z"}
    assert sorted(seen["filed"]) == [
        "2026-12-05-1", "2026-12-06-1", "2026-12-06-2", "2026-12-06-3", "2026-12-06-4",
    ]  # fmt: skip
    assert seen["entries"]["2026-12-05-1"]["fields"]["Theme"] == "style"


def test_a_retired_idea_s_reason_is_read(tmp_path, gh) -> None:
    """590 R4: an idea retired on GitHub is read with its kind, its reason and the time of the edit
    that marked it, and a bug's with the date and severity a `Sdlc-Retired:` line would carry."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _history_issues())
    seen = sdlc.register_github.history(root, "2026-12-04T00:00:00Z")
    idea, bug = seen["retired"]
    assert idea == {"id": "2026-12-06-1", "kind": "idea", "reason": "declined",
                    "at": "2026-12-08T10:00:00Z", "reported": "2026-12-06",
                    "severity": "unset"}  # fmt: skip
    assert (bug["kind"], bug["reported"], bug["severity"]) == ("bug", "2026-12-06", "high")
    assert seen["texts"]["2026-12-06-2"].startswith("Saving a draft loses its title\n")


def test_an_entry_edited_in_the_window_is_not_filed_in_it(tmp_path, gh) -> None:
    """590 R4: an entry filed before `since` and edited after it is read, but not as filed."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _history_issues())
    seen = sdlc.register_github.history(root, "2026-12-04T00:00:00Z")
    assert "2026-12-01-1" in seen["texts"] and "2026-12-01-1" not in seen["filed"]


def test_a_bug_close_retired_is_no_retirement(tmp_path, gh) -> None:
    """590 R5: `→ retired: retired` and `→ taken in #N` are a shipped entry's marks, never a
    retirement a person made."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _history_issues())
    seen = sdlc.register_github.history(root, "2026-12-04T00:00:00Z")
    ids = {r["id"] for r in seen["retired"]}
    assert "2026-12-06-3" not in ids and "2026-12-06-4" not in ids
    assert {"2026-12-06-3", "2026-12-06-4"} <= set(seen["texts"])


def test_history_raises_when_github_can_t_be_read(tmp_path, gh, monkeypatch) -> None:
    """590 R4, R18: an unreadable GitHub raises, naming why, never an empty history."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _history_issues())
    monkeypatch.setenv("FAKE_GH_FAIL", "comments")
    with pytest.raises(OSError, match="boom"):
        sdlc.register_github.history(root, None)


def test_a_proposed_retrospective_names_its_seeds_beside_its_count(tmp_path) -> None:
    """590 R10: through a pull request, `Sdlc-Seeds:` sits in the one last paragraph with
    `Sdlc-Counted:`, so git reads both as trailers; a setup refresh's carries neither."""
    from types import SimpleNamespace

    root = _repo(tmp_path)
    head = _git(root, "rev-parse", "HEAD")
    for of in ("retro", "setup"):
        r = SimpleNamespace(
            of=of,
            main=root,
            paths=[],
            build=lambda: {"note.md": "x\n"},
            subject="Retrospective 2026-12-02",
            seeds="Sdlc-Seeds: 2026-12-02-1",
        )
        commit, _, why = sdlc.land_record._record_commit(r, head)
        assert why is None
        said = _git(root, "show", "-s", "--format=%(trailers:key=Sdlc-Seeds,valueonly)", commit)
        counted = _git(root, "show", "-s", "--format=%(trailers:key=Sdlc-Counted,valueonly)",
                       commit)  # fmt: skip
        if of == "retro":
            assert (said.strip(), counted.strip()) == ("2026-12-02-1", head)
        else:
            assert (said, counted) == ("", "")


# ---------------------------------------------------------------- 715: edits reach all of an issue


def _bodied() -> list[dict]:
    """`_holders()`, the idea's and the bug's issues holding the bodies the register writes."""
    rg = sdlc.register_github
    held = _holders()
    for issue, text in ((held[0], IDEA), (held[1], BUG)):
        entry = sdlc.parse_entries(text)[0]
        issue["body"] = rg.seed_body(entry["id"], entry)
    return held


def _titled(text: str) -> list[list[str]]:
    return [c for c in _writes(text) if c[:2] == ["issue", "edit"] and "--title" in c]


@pytest.mark.parametrize("change", ["title", "kind"])
def test_a_new_title_or_kind_reaches_the_issue(tmp_path, gh, capsys, change) -> None:
    """An update that leaves an idea under another title or kind rewrites its issue's title and
    the body that quotes them, in the same run."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _bodied())
    bug = IDEA.replace("[idea]", "[bug]").replace("Priority:", "Severity: low\nPriority:")
    edited = {"title": IDEA.replace("Reopen drafts", "Reopen closed drafts"), "kind": bug}[change]
    code, report = _commit(root, capsys, _edit(root, "Update 2026-12-01-1\n\n" + edited))
    assert code == 0, report
    entry = sdlc.parse_entries(edited)[0]
    issue = _issues(gh())[1]
    assert issue["title"] == entry["title"]
    assert issue["body"] == sdlc.register_github.seed_body("2026-12-01-1", entry)
    assert _labels(issue) == sdlc.register_github.labels_of(entry)


def test_an_edit_keeping_title_and_kind_makes_no_extra_call(tmp_path, gh, capsys) -> None:
    """A `Set` that leaves the title and kind as they were writes the comment and the labels
    alone: no title or body edit."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _bodied())
    code, report = _commit(root, capsys, _edit(root, "Set 2026-12-01-1 Priority: low\n"))
    assert code == 0, report
    assert len(_writes(gh())) == 2, _writes(gh())
    assert not [c for c in _writes(gh()) if "--body-file" in c or "--title" in c]


@pytest.mark.parametrize("issue_line", ["kept", "dropped"])
@pytest.mark.parametrize("record", ["here", "another machine's"])
def test_an_issue_someone_filed_keeps_its_words(tmp_path, gh, capsys, issue_line, record) -> None:
    """An idea held on the issue someone filed keeps that issue's title and body through a
    retitle: read from its entry as it was, even when the edit drops its `Issue:` line, and from
    the `adopt:` record, whichever machine made it."""
    root = _repo(tmp_path)
    _seeded(tmp_path, [*_holders(), _filed()])
    assert _commit(root, capsys, _edit(root, FILED_BUG))[0] == 0
    if record != "here":
        sends = sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_SENDS
        sends.unlink()
    edited = FILED_BUG.replace("Pinned drafts vanish", "Pinned drafts are lost")
    if issue_line == "dropped":
        edited = edited.replace("Issue: #10\n", "")
    code, report = _commit(root, capsys, _edit(root, "Update 2026-12-02-1\n\n" + edited))
    assert code == 0, report
    issue = _issues(gh())[10]
    assert (issue["title"], issue["body"]) == ("pinned drafts gone??", FILED_BODY)
    assert not _titled(gh())
    assert issue["comments"][0]["body"] == sdlc.register_github.entry_comment(
        "2026-12-02-1", edited)  # fmt: skip


@pytest.mark.parametrize("record", ["here", "another machine's", "here, a marker planted"])
def test_a_filed_issue_keeps_its_words_once_its_issue_line_is_gone(
    tmp_path, gh, capsys, record
) -> None:
    """An idea held on the issue someone filed, its `Issue:` line dropped by one edit, keeps the
    issue's title and body through a later retitle: by the `adopt:` record where it was made, even
    once its filer planted the seed's marker in the body, and by the body, which holds no marker of
    the plugin's, where it wasn't."""
    root = _repo(tmp_path)
    body = FILED_BODY
    if record.endswith("planted"):
        body = "<!-- sdlc:seed:2026-12-02-1 -->\n" + FILED_BODY
    _seeded(tmp_path, [*_holders(), _filed(body=body)])
    assert _commit(root, capsys, _edit(root, FILED_BUG))[0] == 0
    if record == "another machine's":
        (sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_SENDS).unlink()
    dropped = FILED_BUG.replace("Issue: #10\n", "")
    edited = dropped.replace("Pinned drafts vanish", "Pinned drafts are lost")
    for text in (dropped, edited):
        code, report = _commit(root, capsys, _edit(root, "Update 2026-12-02-1\n\n" + text))
        assert code == 0, report
    issue = _issues(gh())[10]
    assert (issue["title"], issue["body"]) == ("pinned drafts gone??", body)
    assert not _titled(gh())


def test_a_change_s_issue_keeps_its_words(tmp_path, gh, capsys) -> None:
    """A seed's issue a change has taken holds the change's title and body: a retitle of the seed
    leaves both."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _bodied())
    code, said = _new(root, capsys, "reopen-drafts", "2026-12-01-1")
    assert code == 0, said
    issue = _issues(gh())[1]
    assert "sdlc" in _labels(issue)
    was = (issue["title"], issue["body"])
    edited = IDEA.replace("Reopen drafts", "Reopen closed drafts")
    code, report = _commit(root, capsys, _edit(root, "Update 2026-12-01-1\n\n" + edited))
    assert code == 0, report
    assert (_issues(gh())[1]["title"], _issues(gh())[1]["body"]) == was
    assert not _titled(gh())


_IDEA_AS = {
    "text": [IDEA.replace("they closed.", "they closed, from the list."), IDEA],
    "title": [IDEA.replace("Reopen drafts", "Reopen closed drafts"), IDEA],
    "priority": [IDEA.replace("Priority: high", "Priority: low"), IDEA],
    "theme": [IDEA.replace("Theme: drafts", "Theme: ui"), IDEA],
}
_NIT_AS = {
    "nit-theme": [NIT.replace("Theme: docs", "Theme: ui"), NIT],
    "kind": [
        "## [2026-12-01-3] [idea] Name the drafts folder in the docs\nTheme: docs\n\nWhere.\n",
        NIT,
    ],
}


@pytest.mark.parametrize("what", [*_IDEA_AS, *_NIT_AS])
def test_an_edit_back_to_an_earlier_value_is_written(tmp_path, gh, capsys, what) -> None:
    """An entry set to B, A, B, A, its text, title, priority, theme, or kind across the nit line,
    reaches GitHub each time: `entries` reads what was approved, on an open issue labelled and
    titled to match."""
    rg = sdlc.register_github
    root = _repo(tmp_path)
    _seeded(tmp_path, _bodied())
    pair = _IDEA_AS.get(what) or _NIT_AS[what]
    ident = sdlc.parse_entries(pair[1])[0]["id"]
    for step, text in enumerate(pair * 2):
        code, report = _commit(root, capsys, _edit(root, f"Update {ident}\n\n{text}"))
        assert code == 0, (step, report)
        want = sdlc.parse_entries(text)[0]
        got = {e["id"]: e for e in sdlc.inbox_entries(root)}
        assert got.get(ident) == want, step
        seen = rg.view(rg.fresh(root))
        assert seen["entries"][ident]["text"] == text, step
        issue = _issues(gh())[seen["entries"][ident]["issue"]]
        assert issue["state"] == "OPEN", step
        if sdlc.entry_kind(want) == "nit":
            assert issue["title"] == f"Nits: {sdlc.entry_theme(want)}", step
        else:
            assert (issue["title"], _labels(issue)) == (want["title"], rg.labels_of(want)), step
            assert issue["body"] == rg.seed_body(ident, want), step
    assert rg.problems(root) == []


@pytest.mark.parametrize("lag", [False, True])
def test_a_stopped_return_to_an_earlier_value_reruns_once(
    tmp_path, gh, capsys, monkeypatch, lag
) -> None:
    """The idea set low, then high, then back to low under a new title, beside the bug retitled:
    each of that last edit's writes (the comments, the labels, the titles and bodies) in turn lands
    and loses its answer, and the rerun ends where one clean run does, sending no write that
    landed, the stopped one included, even while GitHub's listing lags (737 R4)."""
    priming = [IDEA.replace("Priority: high", "Priority: low"), IDEA]
    last = priming[0].replace("Reopen drafts", "Reopen closed drafts")
    last = "Update 2026-12-01-1\nUpdate 2026-12-01-2\n\n" + last + "\n" + BUG.replace(
        "loses its title", "drops its title").replace("After: 2026-12-01-1\n", "")  # fmt: skip

    def primed(root: Path, state: Path) -> None:
        monkeypatch.setenv("FAKE_GH_STATE", str(state))
        _seeded(tmp_path, _bodied())
        (tmp_path / "gh.json").rename(state)
        for text in priming:
            assert _commit(root, capsys, _edit(root, f"Update 2026-12-01-1\n\n{text}"))[0] == 0

    clean = _repo(tmp_path / "clean")
    primed(clean, tmp_path / "clean.json")
    before = len(_writes(json.loads((tmp_path / "clean.json").read_text())))
    assert _commit(clean, capsys, _edit(clean, last))[0] == 0
    want = json.loads((tmp_path / "clean.json").read_text())
    total = len(_writes(want)) - before
    assert total == 5, _writes(want)[before:]
    for k in range(1, total + 1):
        root = _repo(tmp_path / f"run{k}")
        state = tmp_path / f"run{k}.json"
        primed(root, state)
        if lag:
            monkeypatch.setenv("FAKE_GH_LAG", "1")
        monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(before + k))
        assert _commit(root, capsys, _edit(root, last))[0] == 1, k
        landed = _writes(json.loads(state.read_text()))[before:]
        assert len(landed) == k, (k, landed)
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
        code, report = _commit(root, capsys, _edit(root, last))
        assert code == 0, (k, report)
        monkeypatch.delenv("FAKE_GH_LAG", raising=False)
        got = json.loads(state.read_text())
        again = _writes(got)[before + k :]
        bound = k - 1 if landed[k - 1][:2] == ["issue", "create"] else k
        assert not [w for w in again if w in landed[:bound]], (k, landed, again)
        if not lag:
            assert got["issues"] == want["issues"], k
            assert sorted(map(str, _writes(got))) == sorted(map(str, _writes(want))), k


def test_a_set_back_to_an_old_value_is_no_rerun(tmp_path, gh, capsys) -> None:
    """A `Set` that changes nothing is refused, even when an earlier run sent that same `Set`:
    the entry has been edited since, so its record is no stopped run's to resume."""
    root = _repo(tmp_path)
    _seeded(tmp_path, _bodied())
    low = IDEA.replace("Priority: high", "Priority: low")
    for edit in ("Set 2026-12-01-1 Priority: low\n", "Update 2026-12-01-1\n\n" + IDEA,
                 "Update 2026-12-01-1\n\n" + low):  # fmt: skip
        assert _commit(root, capsys, _edit(root, edit))[0] == 0, edit
    writes = len(_writes(gh()))
    code, report = _commit(root, capsys, _edit(root, "Set 2026-12-01-1 Priority: low\n"))
    assert code == 1 and any("changes nothing" in r for r in report["refusals"]), report
    assert len(_writes(gh())) == writes


# ---------------------------------------------------------------- 737: skipped only when shown


def _clones(tmp_path: Path) -> tuple[Path, Path]:
    """Two clones of one repo, each with its own send record, writing to the one fake GitHub."""
    return _repo(tmp_path / "mine"), _repo(tmp_path / "theirs")


def _write_state(tmp_path: Path, state: dict) -> None:
    (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")


def _copies(state: dict, ident: str) -> list[tuple[int, dict]]:
    """Every member's comment, on any issue, whose first line is entry `ident`'s marker."""
    mark = f"<!-- sdlc:entry:{ident} -->"
    return [(i["number"], c) for i in state["issues"] for c in i["comments"]
            if c["body"].split("\n", 1)[0] == mark
            and c.get("authorAssociation") in sdlc.register_github.TRUSTED]  # fmt: skip


def _shows_as(root: Path, gh, ident: str, text: str) -> None:
    """Entry `ident` reads as `text`, on an open issue titled and labelled to match."""
    rg = sdlc.register_github
    want = sdlc.parse_entries(text)[0]
    seen = rg.view(rg.fresh(root))
    assert ident in seen["entries"], f"{ident} left the register"
    assert seen["entries"][ident]["text"] == text
    assert {e["id"]: e for e in sdlc.inbox_entries(root)}[ident] == want
    issue = _issues(gh())[seen["entries"][ident]["issue"]]
    assert issue["state"] == "OPEN"
    if sdlc.entry_kind(want) == "nit":
        assert issue["title"] == f"Nits: {sdlc.entry_theme(want)}"
    else:
        assert (issue["title"], _labels(issue)) == (want["title"], rg.labels_of(want))
        assert issue["body"] == rg.seed_body(ident, want)
    assert rg.problems(root) == []


@pytest.mark.parametrize("what", [*_IDEA_AS, *_NIT_AS])
def test_an_edit_another_clone_made_between_is_written_over(tmp_path, gh, capsys, what) -> None:
    """R1: one clone sets an entry to B, a second sets it back to A, and the first sets it to B
    again: B reaches GitHub, its comment, its labels and its own issue's title and body, though
    the first clone's record says it sent B already."""
    mine, theirs = _clones(tmp_path)
    _seeded(tmp_path, _bodied())
    b, a = _IDEA_AS.get(what) or _NIT_AS[what]
    ident = sdlc.parse_entries(a)[0]["id"]
    for root, text in ((mine, b), (theirs, a), (mine, b)):
        code, report = _commit(root, capsys, _edit(root, f"Update {ident}\n\n{text}"))
        assert code == 0, report
    _shows_as(mine, gh, ident, b)
    assert len([n for n, _ in _copies(gh(), ident) if _issues(gh())[n]["state"] == "OPEN"]) == 1


def test_a_hand_edit_on_github_is_put_back(tmp_path, gh, capsys) -> None:
    """R2: someone edits the entry's comment by hand and takes a label it mirrors off; the next
    write setting it to what this clone sent before puts both back."""
    rg = sdlc.register_github
    root = _repo(tmp_path)
    _seeded(tmp_path, _bodied())
    low = IDEA.replace("Priority: high", "Priority: low")
    assert _commit(root, capsys, _edit(root, f"Update 2026-12-01-1\n\n{low}"))[0] == 0
    state = gh()
    issue = next(i for i in state["issues"] if i["number"] == 1)
    issue["comments"][0]["body"] = rg.entry_comment(
        "2026-12-01-1", low.replace("they closed.", "they closed, by hand."))  # fmt: skip
    issue["labels"] = [lb for lb in issue["labels"] if not lb["name"].startswith("priority:")]
    _write_state(tmp_path, state)
    code, report = _commit(root, capsys, _edit(root, f"Update 2026-12-01-1\n\n{low}"))
    assert code == 0, report
    issue = _issues(gh())[1]
    assert issue["comments"][0]["body"] == rg.entry_comment("2026-12-01-1", low)
    assert _labels(issue) == rg.labels_of(sdlc.parse_entries(low)[0])


def test_two_clones_moving_a_nit_keep_it(tmp_path, gh, capsys) -> None:
    """R3: the only nit of its theme moved to another by one clone, back by a second, and over
    again by the first stays in the register, on one open `Nits: ui` issue, every comment it left
    marked moved and no closed issue holding it."""
    mine, theirs = _clones(tmp_path)
    held = _bodied()
    held[2]["comments"] = held[2]["comments"][:1]
    _seeded(tmp_path, held)
    for root, theme in ((mine, "ui"), (theirs, "docs"), (mine, "ui")):
        code, report = _commit(root, capsys, _edit(root, f"Set 2026-12-01-3 Theme: {theme}\n"))
        assert code == 0, (theme, report)
    _shows_as(mine, gh, "2026-12-01-3", NIT.replace("Theme: docs", "Theme: ui"))
    issues = _issues(gh())
    [(number, kept)] = _copies(gh(), "2026-12-01-3")
    assert issues[number]["state"] == "OPEN" and issues[number]["title"] == "Nits: ui"
    left = [c["body"] for i in issues.values() for c in i["comments"]
            if "2026-12-01-3 -->" in c["body"].split("\n", 1)[0]
            and c["url"] != kept["url"]]  # fmt: skip
    assert len(left) == 3 and all(b.startswith("<!-- sdlc:moved:2026-12-01-3 -->") for b in left)


@pytest.mark.parametrize("state", ["sending", "done"])
def test_a_strangers_copy_never_stands_for_a_post(tmp_path, gh, capsys, state) -> None:
    """R7: a non-member's comment holding the entry's marker and text, on the issue a recorded
    post goes to, is never read as the post having landed: the member's is posted, once."""
    rg = sdlc.register_github
    root = _repo(tmp_path)
    nit = NIT.replace("01-3]", "01-9]")
    held = _holders()
    held[2]["comments"].append(
        _comment(3, 9, rg.entry_comment("2026-12-01-9", nit), "NONE", "stranger"))  # fmt: skip
    _seeded(tmp_path, held)
    rg._record(sdlc.main_root(root), f"post:2026-12-01-9:{rg._digest(nit)}", state=state, number=3)
    code, report = _commit(root, capsys, _edit(root, nit))
    assert code == 0, report
    assert [n for n, _ in _copies(gh(), "2026-12-01-9")] == [3]
    assert "2026-12-01-9" in {e["id"] for e in sdlc.inbox_entries(root)}


HOLDER_VIEW = "number,url,state,title,body,labels,comments"


def _issue_reads(state: dict) -> int:
    """How many times an issue was read directly, as a holder."""
    return len([c for c in state["calls"] if c[:2] == ["issue", "view"] and HOLDER_VIEW in c])


def test_a_run_with_nothing_in_dispute_reads_no_issue(tmp_path, gh, capsys, monkeypatch) -> None:
    """R12: filing, an update, a move, a retirement, notes and a verdict, each run clean, read no
    issue directly but the one a filed issue's adoption reads, as before; nor does the rerun of a
    stopped filing whose listing shows what landed. The reads `fresh()` makes of each issue just
    written (783) are left out, by `wrote` read as empty."""
    rg = sdlc.register_github
    monkeypatch.setattr(rg, "_wrote", lambda kept: {})
    root = _repo(tmp_path)
    _seeded(tmp_path, [_filed(), _issue(11, "Saving loses the title", [], "Again.", [])])
    steps = [
        (IDEA + "\n" + BUG + "\n" + NIT, 0),
        ("Update 2026-12-01-1\n\n" + _IDEA_AS["text"][0], 0),
        ("Set 2026-12-01-3 Theme: ui\n", 0),
        ("Retire 2026-12-01-2: wontfix\n", 0),
        (FILED_BUG, 1),
    ]
    for text, reads in steps:
        before = _issue_reads(gh())
        code, report = _commit(root, capsys, _edit(root, text))
        assert code == 0, (text, report)
        assert _issue_reads(gh()) - before == reads, text
    before = _issue_reads(gh())
    assert rg.post_notes(root, "2026-12-01-1", "Notes.\n")[1] is None
    assert rg.post_verdict(root, 11, "duplicate", "#2", "Filed twice.")[1] is None
    assert _issue_reads(gh()) == before
    pin = NEW_IDEA.replace("02-1]", "02-2]")
    monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(gh()["writes"] + 2))
    assert _commit(root, capsys, _edit(root, pin))[0] == 1
    monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
    code, report = _commit(root, capsys, _edit(root, pin))
    assert code == 0, report
    assert _issue_reads(gh()) == before
    assert len(_copies(gh(), "2026-12-02-2")) == 1


def test_an_unreadable_issue_stops_the_write(tmp_path, gh, capsys, monkeypatch) -> None:
    """R13: a recorded write the listing disagrees with, whose issue can't be read, fails naming
    the issue and why, sends nothing, and leaves its record as it was; a rerun finishes it."""
    rg = sdlc.register_github
    mine, theirs = _clones(tmp_path)
    _seeded(tmp_path, _bodied())
    b = IDEA.replace("they closed.", "they closed, from the list.")
    for root, text in ((mine, b), (theirs, IDEA)):
        assert _commit(root, capsys, _edit(root, f"Update 2026-12-01-1\n\n{text}"))[0] == 0
    key = f"edit:2026-12-01-1:{rg._digest(rg.entry_comment('2026-12-01-1', b))}"
    held, writes = rg.sends(mine)[key], len(_writes(gh()))
    monkeypatch.setenv("FAKE_GH_FAIL", "view")
    code, report = _commit(mine, capsys, _edit(mine, f"Update 2026-12-01-1\n\n{b}"))
    assert code == 1, report
    assert any("#1" in r and "gh issue view failed" in r for r in report["refusals"]), report
    assert len(_writes(gh())) == writes
    assert rg.sends(mine)[key] == held
    monkeypatch.delenv("FAKE_GH_FAIL")
    code, report = _commit(mine, capsys, _edit(mine, f"Update 2026-12-01-1\n\n{b}"))
    assert code == 0, report
    assert _issues(gh())[1]["comments"][0]["body"] == rg.entry_comment("2026-12-01-1", b)


def test_a_send_record_from_before_still_reads(tmp_path, gh, capsys) -> None:
    """R14: a send record as the code before 737 wrote it, `{state, number, comment, url}` and no
    other field, of a filing stopped once its entry was posted, is finished with nothing sent."""
    rg = sdlc.register_github
    root = _repo(tmp_path)
    entry = sdlc.parse_entries(NEW_IDEA)[0]
    posted = _comment(1, 1, rg.entry_comment("2026-12-02-1", NEW_IDEA))
    labels = sorted(rg.labels_of(entry))
    _seeded(
        tmp_path, [_issue(1, "Pin a draft", labels, rg.seed_body("2026-12-02-1", entry), [posted])]
    )
    url = "https://github.com/o/r/issues/1"
    old = {
        f"file:2026-12-02-1:{rg._digest(NEW_IDEA)}": {"state": "sending"},
        "open:2026-12-02-1": {"state": "done", "number": 1, "url": url},
        f"post:2026-12-02-1:{rg._digest(NEW_IDEA)}": {"state": "sending"},
    }
    (sdlc.git_common_dir(root) / rg.REGISTER_SENDS).write_text(json.dumps(old), encoding="utf-8")
    code, report = _commit(root, capsys, _edit(root, NEW_IDEA))
    assert code == 0, report
    assert _writes(gh()) == []
    assert [n for n, _ in _copies(gh(), "2026-12-02-1")] == [1]


def _as_nit(text: str, drop: str) -> str:
    """Entry `text` retagged `[nit]`, `drop` (its own kind's lines) given the nit's lines."""
    lines = NIT.split("\n", 1)[1].split("\n\n")[0] + "\n"
    return text.replace("[bug]", "[nit]").replace("[idea]", "[nit]").replace(drop, lines)


IDEA5 = "## [2026-12-01-5] [idea] Archive drafts\nTheme: docs\n\nAn old draft is archived.\n"
NIT5 = NIT.replace("01-3]", "01-5]").replace("Theme: docs", "Theme: ui")
# Each move: the holder #4 it starts from or None, the entry, the edit, the issue it ends on, the
# seed's own issue it leaves (closed), and which write of the stopped run is its post.
_MOVES = {
    "theme-above": (None, "2026-12-01-3", "Set 2026-12-01-3 Theme: ui\n", 4, None, 2),
    "retag-above": (None, "2026-12-01-2", "Update 2026-12-01-2\n\n"
                    + _as_nit(BUG, "Severity: high\nAfter: 2026-12-01-1\n"), 3, 2, 1),
    "theme-below": (("Nits: ui", ["sdlc:nit", "theme:ui"], "<!-- sdlc:nits:ui -->\n", NIT5),
                    "2026-12-01-5", "Set 2026-12-01-5 Theme: docs\n", 3, None, 1),
    "retag-below": (("Archive drafts", ["sdlc:idea", "theme:docs"],
                     "<!-- sdlc:seed:2026-12-01-5 -->\n", IDEA5),
                    "2026-12-01-5", "Update 2026-12-01-5\n\n" + _as_nit(IDEA5, "Theme: docs\n"),
                    3, 4, 1),
}  # fmt: skip


@pytest.mark.parametrize("stop", ["post's answer lost", "mark fails"])
@pytest.mark.parametrize("case", list(_MOVES))
def test_a_stopped_move_finishes_on_one_issue(tmp_path, gh, capsys, monkeypatch, case, stop):
    """R5: a move, a nit's theme or a retag across the nit line, to a holder numbered above or
    below the one it leaves, stopped once its post landed (its answer lost, or the mark on the old
    comment refused) and run again, ends with one member comment holding the entry on the issue it
    belongs on, the old comment marked moved, and a seed's own issue it left closed."""
    rg = sdlc.register_github
    extra, ident, edit, ends, leaves, post_at = _MOVES[case]
    held = _bodied()
    if extra:
        title, labels, body, text = extra
        held.append(_issue(4, title, labels, body, [_comment(4, 9, rg.entry_comment(ident, text))]))
    _seeded(tmp_path, held)
    [(_, old)] = _copies(gh(), ident)
    root = _repo(tmp_path)
    if stop == "mark fails":
        monkeypatch.setenv("FAKE_GH_FAIL", "comment-edit")
    else:
        monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(post_at))
    code, report = _commit(root, capsys, _edit(root, edit))
    assert code == 1, report
    assert len(_copies(gh(), ident)) == 2, "the post landed"
    monkeypatch.delenv("FAKE_GH_FAIL", raising=False)
    monkeypatch.delenv("FAKE_GH_FAIL_AFTER", raising=False)
    code, report = _commit(root, capsys, _edit(root, edit))
    assert code == 0, report
    issues = _issues(gh())
    held = [n for n, _ in _copies(gh(), ident)]
    assert held == [ends] and issues[ends]["state"] == "OPEN", held
    [was] = [c for i in issues.values() for c in i["comments"] if c["url"] == old["url"]]
    assert was["body"].startswith(f"<!-- sdlc:moved:{ident} -->\n→ moved to #{ends}\n"), was
    if leaves:
        assert issues[leaves]["state"] == "CLOSED"
    assert ident in {e["id"] for e in sdlc.inbox_entries(root)}
    assert rg.problems(root) == []


@pytest.mark.parametrize("texts", ["same", "different"])
def test_retiring_an_entry_held_twice_clears_it(tmp_path, gh, capsys, texts) -> None:
    """R6: an entry an earlier stop left held twice with the same text has both copies marked by
    one retire; held twice with different texts, the other copy reads as the entry once the
    first is retired, and a second retire with the same reason marks it, never a success that
    changes nothing."""
    rg = sdlc.register_github
    root = _repo(tmp_path)
    held = _bodied()
    if texts == "same":
        held[2]["comments"].append(_comment(3, 9, rg.entry_comment("2026-12-01-3", NIT)))
    else:
        idea = _NIT_AS["kind"][0]
        held.append(_issue(4, "Name the drafts folder in the docs", ["sdlc:idea", "theme:docs"],
                           "<!-- sdlc:seed:2026-12-01-3 -->\n",
                           [_comment(4, 9, rg.entry_comment("2026-12-01-3", idea))]))  # fmt: skip
    _seeded(tmp_path, held)
    for _ in range(1 if texts == "same" else 2):
        writes = len(_writes(gh()))
        code, report = _commit(root, capsys, _edit(root, "Retire 2026-12-01-3: duplicate\n"))
        assert code == 0, report
        assert report["entries"] == [{"action": "Retire", "id": "2026-12-01-3"}], report
        assert len(_writes(gh())) > writes, "a retire that writes nothing"
    assert _copies(gh(), "2026-12-01-3") == []
    assert "2026-12-01-3" not in {e["id"] for e in sdlc.inbox_entries(root)}
    issues = _issues(gh())
    assert issues[3]["state"] == "OPEN" and "Open: 2026-12-01-4." in issues[3]["body"]
    if texts == "different":
        assert issues[4]["state"] == "CLOSED"
    assert rg.problems(root) == []


def _a_teammates(tmp_path: Path, monkeypatch, number: int, text: str, more=()) -> None:
    """A teammate's entry under `text`'s id, on issue `number`, filed an instant before mine: the
    first fresh read misses it, as one made a moment ago would be missed."""
    rg = sdlc.register_github
    ident = sdlc.parse_entries(text)[0]["id"]
    theirs = text.replace("] [idea] Reopen drafts", "] [idea] Archive drafts").replace(
        "Pinned drafts vanish", "Pinned drafts flicker").replace("Issue: #10\n", "")  # fmt: skip
    kind = sdlc.entry_kind(sdlc.parse_entries(theirs)[0])
    posted = _comment(number, 1, rg.entry_comment(ident, theirs))
    marker = f"<!-- sdlc:seed:{ident} -->\n"
    _seeded(tmp_path, [*more, _issue(number, "Theirs", [f"sdlc:{kind}"], marker, [posted])])
    real, calls = rg.fresh, {"n": 0}

    def hidden(home):
        calls["n"] += 1
        found = real(home)
        return [h for h in found if h["number"] != number] if calls["n"] == 1 else found

    monkeypatch.setattr(rg, "fresh", hidden)


def test_a_renamed_entrys_issue_follows_it(tmp_path, gh, capsys, monkeypatch) -> None:
    """R8: an idea renamed for a teammate's id filed at the same moment has its own issue's body
    carry the new id's marker, so a later new title reaches the issue's title."""
    rg = sdlc.register_github
    root = _repo(tmp_path)
    _a_teammates(tmp_path, monkeypatch, 1, IDEA)
    code, report = _commit(root, capsys, _edit(root, IDEA))
    assert code == 0, report
    assert report["renamed"] == {"2026-12-01-1": "2026-12-01-2"}
    renamed = IDEA.replace("[2026-12-01-1]", "[2026-12-01-2]")
    [(number, _)] = _copies(gh(), "2026-12-01-2")
    entry = sdlc.parse_entries(renamed)[0]
    assert _issues(gh())[number]["body"] == rg.seed_body("2026-12-01-2", entry)
    titled = renamed.replace("Reopen drafts", "Reopen closed drafts")
    code, report = _commit(root, capsys, _edit(root, f"Update 2026-12-01-2\n\n{titled}"))
    assert code == 0, report
    issue = _issues(gh())[number]
    assert issue["title"] == "Reopen closed drafts"
    assert issue["body"] == rg.seed_body("2026-12-01-2", sdlc.parse_entries(titled)[0])


@pytest.mark.parametrize("stop", ["before the rename", "rename's answer lost", "body refused"])
def test_a_stopped_rename_finishes_under_one_id(tmp_path, gh, capsys, monkeypatch, stop) -> None:
    """R9: a rename stopped after the post (its answer lost), after the comment's rename landed
    (its answer lost), or at the body's rewrite, and the same edit run again, finishes under the
    one new id: never refused as in the register already, never a second id."""
    rg = sdlc.register_github
    root = _repo(tmp_path)
    _a_teammates(tmp_path, monkeypatch, 1, IDEA)
    env = {"before the rename": ("FAKE_GH_FAIL_AFTER", "2"),
           "rename's answer lost": ("FAKE_GH_FAIL_AFTER", "3"),
           "body refused": ("FAKE_GH_FAIL", "edit")}[stop]  # fmt: skip
    monkeypatch.setenv(*env)
    code, report = _commit(root, capsys, _edit(root, IDEA))
    assert code == 1, report
    monkeypatch.delenv(env[0])
    code, report = _commit(root, capsys, _edit(root, IDEA))
    assert code == 0, report
    assert report["renamed"] == {"2026-12-01-1": "2026-12-01-2"}, report
    assert report["entries"] == [{"action": "File", "id": "2026-12-01-1"}], report
    [(number, mine)] = _copies(gh(), "2026-12-01-2")
    assert mine["body"] == rg.entry_comment(
        "2026-12-01-2", IDEA.replace("[2026-12-01-1]", "[2026-12-01-2]"))  # fmt: skip
    assert [n for n, _ in _copies(gh(), "2026-12-01-1")] == [1], "the teammate's alone"
    said = json.dumps(gh()["issues"])
    assert said.count("sdlc:seed:2026-12-01-2") == 1 and "2026-12-01-3" not in said
    assert rg.SEED_RE.search(_issues(gh())[number]["body"]).group(1) == "2026-12-01-2"


def test_a_renamed_entry_on_a_filed_issue_keeps_its_words(tmp_path, gh, capsys, monkeypatch):
    """R10: a bug held on the issue someone filed, renamed for a teammate's id, has only its
    comment renamed: the issue's title and body are its filer's."""
    root = _repo(tmp_path)
    _a_teammates(tmp_path, monkeypatch, 5, FILED_BUG, more=[_filed()])
    code, report = _commit(root, capsys, _edit(root, FILED_BUG))
    assert code == 0, report
    assert report["renamed"] == {"2026-12-02-1": "2026-12-02-2"}
    issue = _issues(gh())[10]
    assert (issue["title"], issue["body"]) == ("pinned drafts gone??", FILED_BODY)
    assert [n for n, _ in _copies(gh(), "2026-12-02-2")] == [10]
    assert not _titled(gh())


@pytest.mark.parametrize("what", ["notes", "verdict"])
def test_notes_and_verdicts_set_back_are_posted(tmp_path, gh, what) -> None:
    """R11: a seed's notes, or an issue's verdict, set to A, then B, then A again are posted the
    third time, so the newest is the one approved."""
    rg = sdlc.register_github
    root = _repo(tmp_path)
    _seeded(tmp_path, [*_holders(), _issue(11, "Saving loses the title", [], "Again.", [])])
    for said in ("First.", "Second.", "First."):
        if what == "notes":
            url, why = rg.post_notes(root, "2026-12-01-1", f"{said}\n")
        else:
            url, why = rg.post_verdict(root, 11, "duplicate", "#2", said)
        assert why is None and url, (url, why)
    if what == "notes":
        assert rg.notes_of(root, "2026-12-01-1") == "First.\n"
        mark, number = "<!-- sdlc:notes:2026-12-01-1 -->", 1
    else:
        assert rg.verdicts(root)[11]["why"] == "First."
        mark, number = rg.VERDICT_MARK, 11
    posted = [c for c in _issues(gh())[number]["comments"] if c["body"].startswith(mark)]
    assert len(posted) == 3, posted


# ---------------------------------------------------------------- 783: a write shows at once


def _views(state: dict) -> int:
    return len([c for c in state["calls"] if c[:2] == ["issue", "view"]])


def _lagging(tmp_path, monkeypatch, holders: list[dict]) -> Path:
    """A repo whose GitHub holds `holders` and lists them as they are now for good, as a listing
    that lags every write does."""
    root = _repo(tmp_path)
    _seeded(tmp_path, holders)
    monkeypatch.setenv("FAKE_GH_LAG", "1")
    return root


NEW_NIT = NIT.replace("01-3]", "02-5]").replace("Theme: docs", "Theme: ui")


@pytest.mark.parametrize(
    "text",
    [NEW_IDEA, NIT2.replace("01-4]", "02-4]"), NEW_NIT],
    ids=["idea", "nit on its theme's issue", "nit on a new issue"],
)
def test_a_filed_entry_is_read_at_once(tmp_path, gh, capsys, monkeypatch, text) -> None:
    """With a listing that lags the write, the entry just filed is in the copy readers read, and a
    second fresh read inside the window doesn't take it out."""
    root = _lagging(tmp_path, monkeypatch, _holders())
    ident = sdlc.parse_entries(text)[0]["id"]
    code, report = _commit(root, capsys, _edit(root, text))
    assert code == 0, report
    assert ident in [e["id"] for e in sdlc.inbox_entries(root)]
    assert f"[{ident}]" in sdlc.register_github.read(root)
    sdlc.register_github.fresh(root)
    assert ident in [e["id"] for e in sdlc.inbox_entries(root)]


def test_an_edit_shows_its_new_text_at_once(tmp_path, gh, capsys, monkeypatch) -> None:
    root = _lagging(tmp_path, monkeypatch, _holders())
    edited = IDEA.replace("they closed.", "they closed, from the list.")
    code, report = _commit(root, capsys, _edit(root, "Update 2026-12-01-1\n\n" + edited))
    assert code == 0, report
    assert "from the list." in sdlc.register_github.read(root)
    sdlc.register_github.fresh(root)
    assert "from the list." in sdlc.register_github.read(root)


def test_a_retired_entry_is_gone_at_once(tmp_path, gh, capsys, monkeypatch) -> None:
    root = _lagging(tmp_path, monkeypatch, _holders())
    code, report = _commit(root, capsys, _edit(root, "Retire 2026-12-01-1: declined\n"))
    assert code == 0, report
    assert "2026-12-01-1" not in [e["id"] for e in sdlc.inbox_entries(root)]
    sdlc.register_github.fresh(root)
    assert "2026-12-01-1" not in [e["id"] for e in sdlc.inbox_entries(root)]


def _copied(root: Path, number: int) -> dict:
    return {h["number"]: h for h in sdlc.register_github.cached(root)["holders"]}[number]


def test_a_taken_seed_shows_its_change_at_once(tmp_path, gh, capsys, monkeypatch) -> None:
    root = _lagging(tmp_path, monkeypatch, _holders())
    code, said = _new(root, capsys, "reopen-drafts", "2026-12-01-1")
    assert code == 0, said
    assert {"sdlc", "tier: 1", "stage: plan"} <= set(_copied(root, 1)["labels"])


def test_a_seed_given_back_shows_as_the_seed_at_once(tmp_path, gh, capsys, monkeypatch) -> None:
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    monkeypatch.setattr(sdlc, "_add_worktree", lambda *a: (None, "boom"))
    code, said = _new(root, capsys, "save-title", "2026-12-01-2")
    assert code == 1 and "gave back" in said, said
    assert "sdlc" not in _copied(root, 2)["labels"]
    assert "<!-- sdlc:save-title -->" not in _copied(root, 2)["body"]


def test_an_issue_that_can_t_be_read_keeps_the_listing(tmp_path, gh, capsys, monkeypatch) -> None:
    """A direct read that fails fails no write, and the copy keeps what the listing said."""
    root = _lagging(tmp_path, monkeypatch, _holders())
    monkeypatch.setenv("FAKE_GH_FAIL", "view")
    edited = IDEA.replace("they closed.", "they closed, from the list.")
    code, report = _commit(root, capsys, _edit(root, "Update 2026-12-01-1\n\n" + edited))
    assert code == 0, report
    assert _issues(gh())[1]["comments"][0]["body"].endswith(edited)
    assert "they closed.\n" in sdlc.register_github.read(root)


@pytest.mark.parametrize("wrote", [None, "old", "damaged", "a damaged time"])
def test_nothing_written_lately_reads_no_issue(tmp_path, gh, wrote) -> None:
    """With nothing written in the window, a fresh read lists the holders and reads no issue; a
    copy's `wrote` that is old or damaged is read as none, and the old one is dropped."""
    rg = sdlc.register_github
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    cache = sdlc.git_common_dir(root) / rg.REGISTER_CACHE
    if wrote:
        held = {"old": {"1": "2026-01-01T00:00:00+00:00"}, "damaged": "x",
                "a damaged time": {"1": 3, "x": sdlc._checked_now()}}[wrote]  # fmt: skip
        cache.write_text(json.dumps({"wrote": held}), encoding="utf-8")
    rg.fresh(root)
    assert _views(gh()) == 0
    assert len(sdlc.inbox_entries(root)) == 4
    assert not json.loads(cache.read_text()).get("wrote")


def test_a_failed_read_keeps_what_was_written(tmp_path, gh, capsys, monkeypatch) -> None:
    """The copy saved after a failed read keeps `wrote`, so the next read still reads the issue
    just written directly."""
    root = _lagging(tmp_path, monkeypatch, _holders())
    assert _commit(root, capsys, _edit(root, NEW_IDEA))[0] == 0
    monkeypatch.setenv("FAKE_GH_FAIL", "list")
    with pytest.raises(OSError):
        sdlc.register_github.fresh(root)
    monkeypatch.delenv("FAKE_GH_FAIL")
    sdlc.register_github.fresh(root)
    assert "2026-12-02-1" in [e["id"] for e in sdlc.inbox_entries(root)]


def test_a_post_is_read_directly_and_a_strangers_issue_left_out(tmp_path, gh, monkeypatch) -> None:
    """Notes just posted are read from their issue, past a lagging listing; a verdict's issue the
    register doesn't hold stays out of the copy."""
    rg = sdlc.register_github
    root = _lagging(tmp_path, monkeypatch, [*_holders(), _issue(11, "Lost", [], "Again.", [])])
    assert rg.post_notes(root, "2026-12-01-1", "Notes.\n")[1] is None
    assert rg.post_verdict(root, 11, "duplicate", "#2", "Filed twice.")[1] is None
    rg.fresh(root)
    assert rg.notes_of(root, "2026-12-01-1") == "Notes.\n"
    assert 11 not in [h["number"] for h in rg.cached(root)["holders"]]


def test_an_issue_just_opened_is_in_the_copy(tmp_path, gh, capsys, monkeypatch) -> None:
    """A filing stopped after its issue opened leaves that issue in the copy, read directly past a
    lagging listing, so a reader finds the holder the rerun posts on."""
    root = _lagging(tmp_path, monkeypatch, _holders())
    monkeypatch.setenv("FAKE_GH_FAIL_AFTER", "2")
    assert _commit(root, capsys, _edit(root, NEW_IDEA))[0] == 1
    [opened] = [i["number"] for i in gh()["issues"] if i["title"] == "Pin a draft"]
    assert opened in [h["number"] for h in sdlc.register_github.cached(root)["holders"]]


@pytest.mark.parametrize(
    "text",
    [NEW_IDEA, "Update 2026-12-01-1\n\n" + IDEA.replace("closed.", "closed, today."),
     "Retire 2026-12-01-1: declined\n", "Retire 2026-12-01-3: stale\n"],
    ids=["filed", "edited", "retired idea", "retired nit"],
)  # fmt: skip
def test_an_issue_the_listing_agrees_with_is_read_no_more(tmp_path, gh, capsys, text) -> None:
    """R1: once the listing shows an issue as it reads directly (an open one alike, or a closed
    one absent), it leaves `wrote`, so the next fresh read reads no issue."""
    rg = sdlc.register_github
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    code, report = _commit(root, capsys, _edit(root, text))
    assert code == 0, report
    before = _views(gh())
    rg.fresh(root)
    assert _views(gh()) == before
    cache = sdlc.git_common_dir(root) / rg.REGISTER_CACHE
    assert not json.loads(cache.read_text())["wrote"]


def test_an_issue_the_listing_lags_is_read_until_it_agrees(tmp_path, gh, capsys, monkeypatch):
    """R1: while the listing lags, each fresh read reads the issue again; once it catches up, the
    next read is the last."""
    rg = sdlc.register_github
    root = _lagging(tmp_path, monkeypatch, _holders())
    assert _commit(root, capsys, _edit(root, NEW_IDEA))[0] == 0
    before = _views(gh())
    rg.fresh(root)
    assert _views(gh()) > before
    monkeypatch.delenv("FAKE_GH_LAG")
    rg.fresh(root)
    before = _views(gh())
    rg.fresh(root)
    assert _views(gh()) == before
    assert "2026-12-02-1" in [e["id"] for e in sdlc.inbox_entries(root)]


def test_a_write_made_during_a_read_stays_to_read(tmp_path, gh, monkeypatch) -> None:
    """R1: an issue written again while `fresh()` reads it stays in `wrote`, though the listing
    agreed with what that read found."""
    rg = sdlc.register_github
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    rg._touched(root, 1)
    real = rg._tracker

    class Writing:
        def __init__(self, tracker) -> None:
            self.tracker = tracker

        def __getattr__(self, name):
            return getattr(self.tracker, name)

        def issue(self, number):
            found = self.tracker.issue(number)
            rg._touched(root, number)
            return found

    monkeypatch.setattr(rg, "_tracker", lambda home: Writing(real(home)))
    rg.fresh(root)
    cache = sdlc.git_common_dir(root) / rg.REGISTER_CACHE
    assert "1" in json.loads(cache.read_text())["wrote"]


# ---------------------------------------------------------------- 807: the copy's updates


def _second_between(monkeypatch, at: int, second) -> list[threading.Thread]:
    """Run `second` on another thread right after this thread's `at`-th load of the copy, and
    give it half a second to finish before this thread saves: unlocked, it saves in between."""
    rg = sdlc.register_github
    real, seen, started = rg._load, [0], []

    def load(home, name):
        got = real(home, name)
        if name == rg.REGISTER_CACHE and threading.current_thread() is threading.main_thread():
            if seen[0] == at:
                started.append(threading.Thread(target=second))
                started[-1].start()
                started[-1].join(0.5)
            seen[0] += 1
        return got

    monkeypatch.setattr(rg, "_load", load)
    return started


def _update(root: Path, what: str, number: int):
    """One update to the copy: a write's mark on issue `number`, a reading, a failed one, or a
    newer one, asking GitHub once the nits' issue is gone from it."""
    rg = sdlc.register_github

    def run() -> None:
        if what == "touched":
            rg._touched(root, number)
        elif what == "fresh":
            rg.fresh(root)
        elif what == "newer fresh":
            state = root.parent / "gh.json"
            data = json.loads(state.read_text(encoding="utf-8"))
            data["issues"] = [i for i in data["issues"] if i["number"] != 3]
            state.write_text(json.dumps(data), encoding="utf-8")
            rg.fresh(root)
        else:
            with pytest.raises(OSError):
                rg.fresh(root)

    return run


@pytest.mark.parametrize(
    "case", ["touched, touched", "touched, fresh", "fresh, touched",
             "touched, failed fresh", "failed fresh, touched", "fresh, newer fresh"],
)  # fmt: skip
def test_two_updates_to_the_copy_at_once_keep_both(tmp_path, gh, monkeypatch, case) -> None:
    """807: the second update, made between the first's load and its save, is kept by the
    first's save: no `wrote` mark, no newer `holders` and no failure's `why` is lost. A reading's
    save is after its second load, the first having read `wrote` before GitHub. 799: a reading
    that asked GitHub later, the whole of it run after the first's listing, is kept though the
    first saves last."""
    rg = sdlc.register_github
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    if "failed" in case:
        monkeypatch.setenv("FAKE_GH_FAIL", "list")
    first, second = case.split(", ")
    at = int(first == "fresh" and second != "newer fresh")
    threads = _second_between(monkeypatch, at, _update(root, second, 8))
    _update(root, first, 7)()
    for thread in threads:
        thread.join()
    assert threads, "the second ran"
    kept = json.loads((sdlc.git_common_dir(root) / rg.REGISTER_CACHE).read_text())
    marks = {str(n) for n, what in ((7, first), (8, second)) if what == "touched"}
    assert set(kept["wrote"]) == marks, kept
    if "failed fresh" in case:
        assert kept.get("why"), kept
    elif "newer" in case:
        assert [h["number"] for h in kept["holders"]] == [1, 2], kept
    else:
        assert [h["number"] for h in kept.get("holders", [])] == (
            [1, 2, 3] if "fresh" in case else []
        ), kept


@pytest.mark.parametrize("copy", ["stamped in the future", "damaged", "stamped unreadably"])
def test_a_copy_no_reading_could_have_left_never_blocks_a_save(
    tmp_path, gh, monkeypatch, copy
) -> None:
    """799: a copy saved while this reading asked GitHub is kept only when it is whole and its
    `checked` is neither in the future nor unreadable; this one is saved over."""
    rg = sdlc.register_github
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    cache = sdlc.git_common_dir(root) / rg.REGISTER_CACHE
    real = rg._tracker
    later = {
        "stamped in the future": {"checked": "2999-01-01T00:00:00+00:00", "holders": []},
        "damaged": {"checked": None, "holders": "not a list"},
        "stamped unreadably": {"checked": "soon", "holders": []},
    }[copy]

    class Saving:
        def __init__(self, tracker) -> None:
            self.tracker = tracker

        def __getattr__(self, name):
            return getattr(self.tracker, name)

        def holders(self, labels):
            found = self.tracker.holders(labels)
            stamp = later["checked"] or datetime.now(UTC).isoformat()
            cache.write_text(json.dumps({**later, "checked": stamp}), encoding="utf-8")
            return found

    monkeypatch.setattr(rg, "_tracker", lambda home: Saving(real(home)))
    rg.fresh(root)
    kept = json.loads(cache.read_text(encoding="utf-8"))
    assert isinstance(kept["holders"], list), kept
    assert [h["number"] for h in kept["holders"]] == [1, 2, 3], kept


def test_updating_the_copy_waits_on_no_landing(tmp_path, gh) -> None:
    """807: a reading and a register write's mark update the copy while another holds the main
    lock, as close does through its GitHub writes."""
    rg = sdlc.register_github
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    held, done = threading.Event(), threading.Event()

    def landing() -> None:
        with sdlc.closing._main_lock(root):
            held.set()
            done.wait(10)

    holder = threading.Thread(target=landing)
    holder.start()
    assert held.wait(5)
    reader = threading.Thread(target=lambda: (rg._touched(root, 7), rg.fresh(root)))
    reader.start()
    reader.join(5)
    finished = not reader.is_alive()
    done.set()
    holder.join()
    reader.join()
    assert finished, "the copy waited on the main lock"


@pytest.mark.parametrize("how", ["no lock file", "a lock refused"])
def test_a_lock_that_can_t_be_made_leaves_the_copy_as_today(tmp_path, gh, monkeypatch, how):
    """807: with no lock file to be had, or a lock the filesystem refuses (`ENOLCK` on NFS), the
    copy is still saved and nothing fails."""
    rg = sdlc.register_github
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    if how == "no lock file":
        (sdlc.git_common_dir(root) / rg.REGISTER_LOCK).mkdir()
    else:

        def refused(fd: int) -> None:
            raise OSError(37, "No locks available")

        monkeypatch.setattr(sdlc.closing, "_lock", refused)
    rg._touched(root, 7)
    cache = sdlc.git_common_dir(root) / rg.REGISTER_CACHE
    assert cache.is_file(), "the write's mark is saved"
    assert len(rg.fresh(root)) == 3
    kept = json.loads(cache.read_text())
    assert "7" in kept["wrote"] and kept["holders"]


@pytest.mark.parametrize("reader", ["fresh", "adopting", "ids_used"])
def test_a_key_int_cant_read_is_no_key(tmp_path, gh, reader) -> None:
    """807: a `'²'` key in the copy's `wrote` or the send record reads as if it weren't there."""
    rg = sdlc.register_github
    root = _repo(tmp_path)
    _seeded(tmp_path, _holders())
    common = sdlc.git_common_dir(root)
    (common / rg.REGISTER_CACHE).write_text(
        json.dumps({"wrote": {"²": sdlc._checked_now()}}), encoding="utf-8"
    )
    sends = {
        "adopt:2026-12-01-1:²": {"state": "done"},
        "given:012-reopen-drafts:2026-12-01-9": {"state": "done", "to": "2026-12-01-²"},
    }
    (common / rg.REGISTER_SENDS).write_text(json.dumps(sends), encoding="utf-8")
    reads = {
        "fresh": lambda: len(rg.fresh(root)),
        "adopting": lambda: rg.adopting(root),
        "ids_used": lambda: sorted(set(rg.ids_used(root, "2026-12-01"))),
    }
    try:
        got = reads[reader]()
    except ValueError as e:
        pytest.fail(f"{reader} stopped on the key: {e}")
    assert got == {"fresh": 3, "adopting": set(), "ids_used": [1, 2, 3, 4]}[reader]
