"""Intake: GitHub issues filed into work/inbox.md as entries carrying `Issue: #N`, or attached to an
open change's `closes:` line, which close closes when the change lands. `vet` audits both."""

from __future__ import annotations

import importlib.util
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_intake", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()

INTENT = """\
---
id: {id}
slug: {slug}
tier: 1
impact:
stage: build
created: 2026-10-01
updated: 2026-10-01
idea:
depends_on:
closes: [{closes}]
---

# {id} — {slug}
"""


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    )
    return out.stdout.strip()


def _entry(entry_id: str, title: str, tag: str = "idea", extra: str = "") -> str:
    return f"## [{entry_id}] [{tag}] {title}\n\nWhat it asks for.\n\n{extra}\n"


def _repo(tmp_path: Path, *entries: str) -> Path:
    root = tmp_path / "repo"
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    (root / ".sdlc" / "work" / "inbox.md").write_text(
        "# Inbox\n\n" + "".join(entries), encoding="utf-8"
    )
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _change(root: Path, name: str, closes: str) -> Path:
    number, slug = name.split("-", 1)
    folder = root / ".sdlc" / "work" / name
    folder.mkdir(parents=True, exist_ok=True)
    text = INTENT.format(id=number, slug=slug, closes=closes)
    (folder / "intent.md").write_text(text, encoding="utf-8")
    return folder


def _problems(root: Path, kind: str) -> list[str]:
    return [p["detail"] for p in sdlc.analyze(root)["problems"] if p["kind"] == kind]


# R1. An entry carries its issues, the first the others' parent.


def test_an_entry_reads_its_issues_in_order(tmp_path: Path) -> None:
    root = _repo(tmp_path, _entry("2026-10-01-1", "Keep drafts", extra="Issue: #12, #15\n"))
    entry = sdlc.inbox_entries(root)[0]
    assert entry["fields"]["Issue"] == "#12, #15"
    assert sdlc.entry_issues(entry) == [12, 15]
    assert _problems(root, "issue") == []


def test_an_entry_with_no_issue_line_names_none(tmp_path: Path) -> None:
    root = _repo(tmp_path, _entry("2026-10-01-1", "Keep drafts"))
    assert sdlc.entry_issues(sdlc.inbox_entries(root)[0]) == []


def test_check_reports_an_issue_not_written_as_a_number(tmp_path: Path) -> None:
    root = _repo(tmp_path, _entry("2026-10-01-1", "Keep drafts", extra="Issue: 12\n"))
    assert _problems(root, "issue") == ["2026-10-01-1: Issue: names each issue as #N, got '12'"]


def test_check_reports_one_issue_on_two_entries(tmp_path: Path) -> None:
    root = _repo(
        tmp_path,
        _entry("2026-10-01-1", "Keep drafts", extra="Issue: #12\n"),
        _entry("2026-10-01-2", "Reopen drafts", tag="bug", extra="Severity: low\nIssue: #12\n"),
    )
    assert _problems(root, "issue") == ["#12 is on 2 entries: 2026-10-01-1, 2026-10-01-2"]


# R6. A change's `closes:` line names the issues it closes, whatever their kind.


def test_closes_reads_issue_numbers_as_written(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _change(root, "030-keep-drafts", "12, 15")
    rec = sdlc.analyze(root)["open"][0]
    assert rec["closes"] == [12, 15]
    assert not [e for e in rec["errors"] if e.startswith("closes:")]


def test_closes_refuses_a_value_that_is_not_a_number_or_is_its_own(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _change(root, "030-keep-drafts", "12a, 30, x")
    rec = sdlc.analyze(root)["open"][0]
    assert [e for e in rec["errors"] if e.startswith("closes:")] == [
        "closes: '12a' isn't an issue number: write it bare, `12`",
        "closes: names this change's own issue",
        "closes: 'x' isn't an issue number: write it bare, `12`",
    ]
    assert rec["closes"] == []


def test_check_reports_two_open_changes_closing_one_issue(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _change(root, "030-keep-drafts", "12")
    _change(root, "031-reopen-drafts", "12, 14")
    assert _problems(root, "closes") == [
        "#12 is on the closes: line of 030-keep-drafts, 031-reopen-drafts"
    ]


def test_an_intent_without_closes_reads_as_before(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    folder = _change(root, "030-keep-drafts", "")
    text = (folder / "intent.md").read_text(encoding="utf-8").replace("closes: []\n", "")
    (folder / "intent.md").write_text(text, encoding="utf-8")
    rec = sdlc.analyze(root)["open"][0]
    assert rec["closes"] == [] and rec["errors"] == []


# 558 R16. A seed's own issue, on the register on GitHub issues, is the register's, never intake.


def test_intake_skips_seed_issues(tmp_path: Path, gh) -> None:
    import json
    import os

    root = _repo(tmp_path)
    (root / ".sdlc" / "config.toml").write_text(
        '[archive]\ntarget = "github"\n[register]\nbackend = "issues"\n', encoding="utf-8"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "issues")
    _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
    labels = [[], ["sdlc:idea"], ["sdlc:bug"], ["sdlc:nit", "theme:docs"], ["sdlc:retired"]]
    issues = [
        {"number": n, "title": f"Issue {n}", "url": f"https://github.com/o/r/issues/{n}",
         "state": "OPEN", "labels": [{"name": x} for x in names], "body": "", "comments": [],
         "author": {"login": "ana"}, "createdAt": "2026-12-01T00:00:00Z"}
        for n, names in enumerate(labels, 1)
    ]  # fmt: skip
    Path(os.environ["FAKE_GH_STATE"]).write_text(
        json.dumps({"issues": issues, "calls": []}), encoding="utf-8"
    )
    cfg = sdlc.load_config(root)[0]
    found, more, why = sdlc.tracker(root, cfg).intake()
    assert why is None and not more
    assert [i["number"] for i in found] == [1]


# 585 R6. An issue someone filed, adopted as its seed's own, is the register's on every machine.


def test_intake_never_offers_an_adopted_issue(tmp_path: Path, gh, capsys) -> None:
    import json

    import test_register_github as trg

    rg = trg.sdlc.register_github
    root = trg._repo(tmp_path)
    trg._seeded(tmp_path, [*trg._holders(), trg._filed()])
    code, report = trg._commit(root, capsys, trg._edit(root, trg.FILED_BUG))
    assert code == 0, report
    # The teammate: a clone of its own, its register cache and send record empty.
    mate = tmp_path / "mate"
    _git(tmp_path, "clone", "-q", str(root), str(mate))
    _git(mate, "remote", "set-url", "origin", "https://github.com/o/r.git")
    common = trg.sdlc.git_common_dir(mate)
    assert not (common / rg.REGISTER_CACHE).exists() and not (common / rg.REGISTER_SENDS).exists()
    for where in (root, mate):
        capsys.readouterr()
        assert trg.sdlc.cmd_intake(where) == 0
        out = json.loads(capsys.readouterr().out)
        assert out["unavailable"] is None, out
        assert 10 not in [i["number"] for i in out["issues"]], (where, out["issues"])
        assert 10 not in [i["number"] for i in out["dangling"]], (where, out["dangling"])
    found, _ = trg.sdlc._intake_tracker(mate, trg.sdlc.load_config(mate)[0])
    before = len(gh()["calls"])
    trg.sdlc.unmark_withdrawn(mate, found, found.open_marks())
    trg.sdlc.withdraw_issues(mate, found, "012-reopen-drafts", set())
    touched = [c for c in gh()["calls"][before:] if c[:1] == ["issue"] and c[2:3] == ["10"]]
    assert touched == [], "neither send-back views or edits it"


# 784 R15. Triage's count of the open pull requests no change owns, from the one cached listing.


def test_intake_counts_the_pull_requests_waiting(tmp_path: Path, gh, monkeypatch, capsys) -> None:
    import json

    import test_pr_reading as prr
    import test_pull_request as pr

    root = pr._repo(tmp_path)
    off = {"autoMergeRequest": None, "author": {"login": "ana"}}
    prs = [
        prr._theirs(20, "bump-drafts-lib", author=prr.BOT, reviewDecision="REVIEW_REQUIRED"),
        prr._theirs(21, "fix-typo", mergeable="CONFLICTING", **off),
        prr._theirs(23, "wip", isDraft=True, **off),
        prr._theirs(24, "001-thing", **off),
    ]  # fmt: skip
    state = tmp_path / "gh.json"
    state.write_text(json.dumps({**gh(), "prs": prs}), encoding="utf-8")

    def intake() -> dict:
        capsys.readouterr()
        pr.sdlc.cmd_intake(root)
        return json.loads(capsys.readouterr().out)

    def lists() -> int:
        return len([c for c in gh()["calls"] if c[:2] == ["pr", "list"]])

    out = intake()
    assert out["unavailable"] is None, out
    assert out["pull_requests"] == {"yours": 1, "listed": 2, "quiet": 1, "note": None}
    assert lists() == 1
    # Within `PR_EVERY` the cached listing serves: no second listing.
    assert intake()["pull_requests"]["listed"] == 2 and lists() == 1
    # Issues that can't be read still leave the count.
    monkeypatch.setenv("FAKE_GH_FAIL", "list")
    out = intake()
    assert out["unavailable"] and out["pull_requests"]["yours"] == 1, out
    monkeypatch.delenv("FAKE_GH_FAIL")
    # Where nothing is read, it is null: landing locally, or a tracker that lists none.
    local = pr.GITHUB + '[git]\nland = "local"\n'
    (root / ".sdlc" / "config.toml").write_text(local, encoding="utf-8")
    assert intake()["pull_requests"] is None
    (root / ".sdlc" / "config.toml").write_text(pr.PR, encoding="utf-8")
    monkeypatch.delattr(pr.sdlc._tracker_module("github").Tracker, "open_proposals")
    assert intake()["pull_requests"] is None and lists() == 1
