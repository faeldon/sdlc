"""Bugs: `[bug]` entries in work/inbox.md, weighed by the process doc's severity words. `bugs` lists
them and names the change that last touched a path, `vet` audits them, `status` puts them first,
and `inbox-commit` records what /sdlc:bug or /sdlc:idea wrote, on main: an edit made there by hand,
or one it is given as a file (553), from any checkout."""

from __future__ import annotations

import importlib.util
import inspect
import json
import subprocess
import sys
import threading
from datetime import date
from pathlib import Path

import intents
import pytest
from register_forms import both_forms, record, said

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_bugs", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()

# What /sdlc:intent writes, so the output checks (428) pass: `intents.written()`.
INTENT = intents.written(
    """\
---
id: {id}
slug: {slug}
tier: 1
impact: patch
stage: shipped
created: 2026-10-01
updated: 2026-10-01
idea:
depends_on:
---

# {id} — {slug}
"""
)


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        text=True,
        check=True,
        encoding="utf-8",
    )
    return out.stdout.strip()


def _bug(entry_id: str, title: str, severity: str | None = "high", extra: str = "") -> str:
    line = f"Severity: {severity}\n" if severity else ""
    return f"## [{entry_id}] [bug] {title}\n\nWhat happens.\n\n{line}{extra}\n"


def _repo(tmp_path: Path, *entries: str) -> Path:
    root = tmp_path / "repo"
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    (root / ".sdlc" / "work" / "inbox.md").write_text(
        "# Inbox\n\n" + "".join(entries), encoding="utf-8", newline="\n"
    )
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _inbox(root: Path, *entries: str) -> None:
    (root / ".sdlc" / "work" / "inbox.md").write_text(
        "# Inbox\n\n" + "".join(entries), encoding="utf-8"
    )


def _close(root: Path, name: str, path: str) -> None:
    """A change that edits `path`, landed on main and closed, as close leaves history."""
    number, slug = name.split("-", 1)
    folder = root / ".sdlc" / "work" / name
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(INTENT.format(id=number, slug=slug), encoding="utf-8")
    (root / path).parent.mkdir(parents=True, exist_ok=True)
    (root / path).write_text(f"{name}\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"Ship {name}")
    _git(root, "rm", "-rq", f".sdlc/work/{name}")
    _git(root, "commit", "-q", "-m", f"Close {name}")


def _process(root: Path, bullet: str) -> None:
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "SDLC.md").write_text(
        f"# Process\n\n#### Nits\n\n- **severity:** `nope`\n\n#### Bugs here\n\n{bullet}\n",
        encoding="utf-8",
    )


# Severity.


def test_inbox_commit_s_locked_half_takes_its_state_whole() -> None:
    """R9 (nit 2026-10-27-8): the work done under the lock reads what the command resolved from
    one dict, not eleven parameters threaded through."""
    assert len(inspect.signature(sdlc._inbox_commit).parameters) <= 4


def test_severity_words_come_from_the_process_doc(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _process(root, "- **severity:** `critical`, it's down ·\n  `minor`, it's ugly")
    assert sdlc.severities(root, sdlc.load_config(root)[0]) == ["critical", "minor"]


def test_without_the_bullet_the_default_doc_s_words_hold(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _process(root, "Nothing about severity here.")
    assert sdlc.severities(root, sdlc.load_config(root)[0]) == ["high", "med", "low"]


def test_an_answers_doc_s_bullet_stands_in_for_the_guide_s(tmp_path: Path) -> None:
    """Recorded as answers or not, the host's bullet is read first, then the guide's."""
    root = _repo(tmp_path)
    (root / ".sdlc").mkdir(exist_ok=True)
    record = {"docs": {"process": {"path": ".sdlc/SDLC.md", "layout": "answers"}}}
    (root / ".sdlc" / "setup.json").write_text(json.dumps(record), encoding="utf-8")
    (root / ".sdlc" / "SDLC.md").write_text(
        "# Process\n\n## Running the stages\n\n### Stage 5 — Ship → `/sdlc:ship`\n\n"
        "#### Bugs: what's already broken\n\n- **severity:** `p1`, down · `p2`, not\n",
        encoding="utf-8",
    )
    assert sdlc.severities(root, sdlc.load_config(root)[0]) == ["p1", "p2"]
    (root / ".sdlc" / "SDLC.md").write_text("# Process\n", encoding="utf-8")
    assert sdlc.severities(root, sdlc.load_config(root)[0]) == ["high", "med", "low"]


# Reading and checking.


def test_bugs_read_with_their_lines(tmp_path: Path) -> None:
    root = _repo(
        tmp_path,
        _bug("2026-10-02-1", "Close leaves the worktree", extra="Paths: scripts/a.py, docs/\n"),
        "## [2026-10-02-2] [seed] Not a bug\n\nWhy.\n\n",
    )
    bugs, problems = sdlc.bug_entries(root)
    assert problems == []
    assert [(b["id"], b["severity"], b["reported"]) for b in bugs] == [
        ("2026-10-02-1", "high", "2026-10-02")
    ]
    assert bugs[0]["paths"] == ["scripts/a.py", "docs/"] and bugs[0]["text"] == "What happens."


def test_check_reports_each_malformed_bug(tmp_path: Path) -> None:
    root = _repo(
        tmp_path,
        _bug("2026-10-02-1", "No severity", severity=None),
        _bug("2026-10-02-2", "Odd severity", severity="urgent"),
        _bug("2026-10-02-3", "Blamed on nothing", extra="Introduced by: 099-gone\n"),
    )
    found = [p["detail"] for p in sdlc.analyze(root)["problems"] if p["kind"] == "bugs"]
    assert "2026-10-02-1 has no `Severity:` line" in found
    assert "2026-10-02-2: Severity must be one of high|med|low, got 'urgent'" in found
    assert "2026-10-02-3: Introduced by '099-gone' names no change" in found


def test_check_refuses_a_reworks_id_naming_no_change(tmp_path: Path) -> None:
    """R2: a change reworks one that closed, one still open or one dropped; an id naming none of
    them would drop the link from retro without a word."""
    root = _repo(tmp_path)
    _close(root, "001-keep-drafts", "src/drafts.py")
    for name, line in (("002-share-drafts", ""), ("003-fix-drafts", "reworks: [001, 002, 099]\n")):
        folder = root / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(
            f"---\nid: {name[:3]}\nslug: {name[4:]}\ntier: 1\nstage: plan\n{line}---\n\n# x\n",
            encoding="utf-8",
        )
    found = [p["detail"] for p in sdlc.analyze(root)["problems"] if p["kind"] == "reworks"]
    assert found == ["reworks: '099' names no change"]


def test_an_introducing_change_that_closed_is_no_problem(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-keep-drafts", "src/drafts.py")
    _inbox(root, _bug("2026-10-02-1", "Drafts", extra="Introduced by: 001-keep-drafts\n"))
    assert not [p for p in sdlc.analyze(root)["problems"] if p["kind"] == "bugs"]


def test_bugs_lists_by_path_and_names_the_change_that_last_touched_one(
    tmp_path: Path, capsys
) -> None:
    root = _repo(tmp_path)
    _close(root, "001-keep-drafts", "src/drafts.py")
    _close(root, "002-share-drafts", "src/share.py")
    (root / "src" / "loose.py").write_text("x\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a commit outside any change")
    _inbox(
        root,
        _bug("2026-10-02-1", "Drafts", extra="Paths: src/drafts.py\n"),
        _bug("2026-10-02-2", "Sharing", extra="Paths: src/share.py\n"),
    )
    code = sdlc.cmd_bugs(root, ["src/drafts.py"], ["src/drafts.py", "src/loose.py", "nowhere"])
    out = json.loads(capsys.readouterr().out)
    assert code == 0 and [b["id"] for b in out["bugs"]] == ["2026-10-02-1"]
    assert out["introduced"] == [
        {"path": "src/drafts.py", "change": "001-keep-drafts"},
        {"path": "src/loose.py", "change": None},
        {"path": "nowhere", "change": None},
    ]


def test_a_line_from_a_changes_first_folderless_commit_is_blamed_on_it(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    start = _git(root, "rev-parse", "HEAD")
    (root / "src").mkdir()
    (root / "src" / "early.py").write_text("x\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a first commit, without the change's folder")
    folder = root / ".sdlc" / "work" / "001-keep-drafts"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(INTENT.format(id="001", slug="keep-drafts"), "utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Ship 001-keep-drafts")
    _git(root, "rm", "-rq", ".sdlc/work/001-keep-drafts")
    _git(root, "commit", "-q", "-m", "Close 001-keep-drafts", "-m", f"Sdlc-Base: {start}")
    assert sdlc.introducer(root, "main", "src/early.py") == "001-keep-drafts"


# What comes next.


def _next(root: Path) -> list[dict]:
    return sdlc.next_up(root, sdlc.load_config(root)[0], [], date(2026, 10, 25))["items"]


def test_next_up_puts_bugs_first_most_severe_then_oldest(tmp_path: Path) -> None:
    root = _repo(
        tmp_path,
        "## [2026-10-01-1] [seed] A seed\n\nWhy.\n\n",
        _bug("2026-10-01-2", "Old and low", severity="low"),
        _bug("2026-10-03-1", "New and high", severity="high"),
        _bug("2026-10-02-1", "Older and high", severity="high"),
    )
    assert [(i["rule"], i["label"], i["title"]) for i in _next(root)] == [
        ("bug", "bug high", "Older and high"),
        ("bug", "bug high", "New and high"),
        ("bug", "bug low", "Old and low"),
        ("idea", "idea", "A seed"),
    ]


def test_status_counts_the_open_bugs(tmp_path: Path, capsys, monkeypatch) -> None:
    root = _repo(
        tmp_path,
        _bug("2026-10-01-1", "One", severity="low"),
        _bug("2026-10-02-1", "Two", severity="high"),
    )
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    sdlc.main()
    out = capsys.readouterr().out
    assert "■ Bugs: 2 open (high 1, low 1), oldest" in out


# Recording what /sdlc:bug wrote.


def _commit(root: Path, capsys, *reasons: str) -> tuple[int, dict]:
    code = sdlc.cmd_inbox_commit(root, reasons=list(reasons))
    return code, json.loads(capsys.readouterr().out)


@both_forms
def test_inbox_commit_files_a_new_bug(tmp_path: Path, capsys, form) -> None:
    root = _repo(tmp_path, _bug("2026-10-01-1", "One"))
    _inbox(root, _bug("2026-10-01-1", "One"), _bug("2026-10-02-1", "Two"))
    code, out = record(sdlc, form, root, capsys)
    assert code == 0, out
    assert _git(root, "log", "-1", "--format=%s") == "File 2026-10-02-1"
    assert _git(root, "status", "--short") == ""


@both_forms
def test_inbox_commit_updates_a_retagged_entry(tmp_path: Path, capsys, form) -> None:
    root = _repo(tmp_path, _bug("2026-10-01-1", "One"))
    _inbox(root, "## [2026-10-01-1] [seed] One\n\nIt's a request after all.\n\n")
    assert record(sdlc, form, root, capsys)[0] == 0
    assert _git(root, "log", "-1", "--format=%s") == "Update 2026-10-01-1"


@both_forms
def test_inbox_commit_retires_with_a_reason_and_a_trailer(tmp_path: Path, capsys, form) -> None:
    root = _repo(tmp_path, _bug("2026-10-01-1", "One"), _bug("2026-10-02-1", "Two", "low"))
    _inbox(root, _bug("2026-10-01-1", "One"))
    code, out = record(sdlc, form, root, capsys)
    assert code == 1 and "2026-10-02-1" in out["refusals"][0], out
    if form == "hand":
        assert out["refusals"] == [
            "2026-10-02-1 is removed with no reason: give --reason 2026-10-02-1=<word>"
        ]
    _inbox(root, _bug("2026-10-01-1", "One"))
    code, out = record(sdlc, form, root, capsys, "2026-10-02-1=duplicate")
    assert code == 0, out
    body = _git(root, "log", "-1", "--format=%B")
    assert body.startswith("Retire 2026-10-02-1")
    assert "Sdlc-Retired: 2026-10-02-1 severity=low reported=2026-10-02 reason=duplicate" in body


@both_forms
def test_inbox_commit_retires_an_entry_another_waits_on(tmp_path: Path, capsys, form) -> None:
    """Bug 2026-11-17-17: an `After:` naming the retired entry reads as its title before and as
    its id after, but the waiting entry's own lines never changed, so it is no `Update`; an edit
    to its `After:` line still is one."""
    waits = "## [2026-10-02-1] [idea] Two\n\nWhat it's for.\n\nAfter: 2026-10-01-1\n\n"
    root = _repo(tmp_path, _idea("2026-10-01-1", "One"), waits)
    _inbox(root, waits)
    code, out = record(sdlc, form, root, capsys, "2026-10-01-1=declined")
    assert code == 0, out
    assert _git(root, "log", "-1", "--format=%s") == "Retire 2026-10-01-1"
    assert out["entries"] == [{"action": "Retire", "id": "2026-10-01-1"}]

    _inbox(root, waits.replace("After: 2026-10-01-1", "After: 2026-10-09-1"))
    code, out = record(sdlc, form, root, capsys)
    assert code == 0 and out["commit"] == "Update 2026-10-02-1", out


def test_inbox_commit_refuses_before_writing(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path, _bug("2026-10-01-1", "One"))
    code, out = _commit(root, capsys)
    assert code == 1 and out["refusals"] == ["nothing to record: .sdlc/work/inbox.md is unchanged"]
    _inbox(root, _bug("2026-10-01-1", "One", severity="low"))
    (root / "README.md").write_text("stray\n", encoding="utf-8")
    code, out = _commit(root, capsys, "2026-10-01-1=wontfix", "2026-10-01-9=bogus")
    assert code == 1
    assert out["refusals"] == [
        "only .sdlc/work/inbox.md may be uncommitted; also changed: README.md",
        "--reason 2026-10-01-1: no entry by that id was removed",
        "--reason 2026-10-01-9: no entry by that id was removed",
    ]
    assert _git(root, "log", "--format=%s") == "init"


def _idea(entry_id: str, title: str, tag: str = "idea") -> str:
    return f"## [{entry_id}] [{tag}] {title}\n\nWhat it's for.\n\n"


@both_forms
def test_inbox_commit_retires_by_the_entry_s_kind(tmp_path: Path, capsys, form) -> None:
    """An idea retires as duplicate, superseded or declined, a bug by its own four, a nit as
    duplicate, stale or wontfix (230 R7), and an entry being built never here."""
    root = _repo(
        tmp_path,
        _bug("2026-10-01-1", "One"),
        _idea("2026-10-02-1", "Two"),
        _idea("2026-10-03-1", "Three", "nit"),
        _idea("2026-10-04-1", "Four", "building"),
    )
    _inbox(root, _bug("2026-10-01-1", "One"))
    code, out = record(
        sdlc,
        form,
        root,
        capsys,
        "2026-10-02-1=wontfix",
        "2026-10-03-1=declined",
        "2026-10-04-1=declined",
    )
    refused = [
        "--reason 2026-10-02-1=wontfix: an idea's reason is one of duplicate|superseded|declined",
        "--reason 2026-10-03-1=declined: a nit's reason is one of duplicate|stale|wontfix",
        "2026-10-04-1 is being built: its change's close removes it, or /sdlc:drop says why not",
    ]
    assert code == 1 and out["refusals"] == [said(form, r) for r in refused]
    _inbox(
        root,
        _bug("2026-10-01-1", "One"),
        _idea("2026-10-03-1", "Three", "nit"),
        _idea("2026-10-04-1", "Four", "building"),
    )
    code, out = record(sdlc, form, root, capsys, "2026-10-02-1=superseded")
    assert code == 0, out
    body = _git(root, "log", "-1", "--format=%B")
    assert body.startswith("Retire 2026-10-02-1")
    assert "Reason 2026-10-02-1: superseded" in body and "Sdlc-Retired:" not in body
    _inbox(root, _idea("2026-10-03-1", "Three", "nit"), _idea("2026-10-04-1", "Four", "building"))
    code, out = record(sdlc, form, root, capsys, "2026-10-01-1=superseded")
    assert code == 1 and out["refusals"] == [
        said(
            form,
            "--reason 2026-10-01-1=superseded: a bug's reason is one of "
            "duplicate|not-a-bug|wontfix|cant-reproduce",
        )
    ]
    _inbox(root, _bug("2026-10-01-1", "One"), _idea("2026-10-04-1", "Four", "building"))
    code, out = record(sdlc, form, root, capsys, "2026-10-03-1=stale")
    assert code == 0, out
    body = _git(root, "log", "-1", "--format=%B")
    assert body.startswith("Retire 2026-10-03-1")
    assert "Reason 2026-10-03-1: stale" in body and "Sdlc-Retired:" not in body
    assert sdlc.RETIRE_REASONS["nit"] == ("duplicate", "stale", "wontfix")


def _taking(root: Path, name: str, approach: str, stage: str = "build", held: str = "") -> None:
    """Open change `name` (`NNN-slug`) at `stage`, its intent's Approach `approach`, and its
    `entries.md` `held` when given, committed."""
    n, slug = name.split("-", 1)
    folder = root / ".sdlc" / "work" / name
    folder.mkdir()
    intent = FIXING.format(fixes="").replace("001", n).replace("keep-drafts", slug)
    intent = intent.replace("stage: build", f"stage: {stage}")
    (folder / "intent.md").write_text(f"{intent}\n## Approach\n\n{approach}\n", encoding="utf-8")
    if held:
        (folder / "entries.md").write_text(held, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"open {name}")


@both_forms
def test_inbox_commit_never_retires_a_nit_an_open_change_takes_in(
    tmp_path: Path, capsys, form
) -> None:
    """230 R8: a nit an open change names on a `Nits taken in:` line, or holds a `Retire` line
    for in its entries.md, is refused, naming the change; one named in prose, or by a dropped
    change, is retired."""
    nits = [_idea(f"2026-10-0{i}-1", f"Nit {i}", "nit") for i in range(1, 5)]
    root = _repo(tmp_path, *nits)
    _taking(root, "001-keep-drafts", "Nits taken in: 2026-10-01-1\n\n2026-10-03-1, in prose.")
    _taking(root, "002-trim-logs", "Nothing.", held="Retire 2026-10-02-1: fixed by it\n")
    _taking(root, "003-gone", "Nits taken in: 2026-10-04-1", stage="dropped")
    _inbox(root)
    reasons = [f"2026-10-0{i}-1=stale" for i in range(1, 5)]
    code, out = record(sdlc, form, root, capsys, *reasons)
    assert code == 1 and out["refusals"] == [
        "2026-10-01-1 is taken in by 001-keep-drafts: its change's close retires it",
        "2026-10-02-1 is taken in by 002-trim-logs: its change's close retires it",
    ]
    _inbox(root, nits[0], nits[1])
    code, out = record(sdlc, form, root, capsys, *reasons[2:])
    assert code == 0, out
    assert _git(root, "log", "-1", "--format=%s") == "Retire 2026-10-03-1, 2026-10-04-1"


@both_forms
def test_inbox_commit_never_retires_what_an_open_change_builds_or_fixes(
    tmp_path: Path, capsys, form
) -> None:
    """Nothing tags a taken entry, so main's register still reads `[idea]`: an open change's
    `idea:` and `fixes:` lines are what say an entry is taken."""
    root = _repo(tmp_path, _idea("2026-10-01-1", "One"), _bug("2026-10-02-1", "Two"))
    folder = root / ".sdlc" / "work" / "001-keep-drafts"
    folder.mkdir()
    (folder / "intent.md").write_text(
        FIXING.format(fixes="2026-10-02-1").replace("idea:\n", "idea: 2026-10-01-1\n"),
        encoding="utf-8",
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "open 001")
    _inbox(root)
    code, out = record(sdlc, form, root, capsys, "2026-10-01-1=declined", "2026-10-02-1=wontfix")
    assert code == 1 and out["refusals"] == [
        "2026-10-01-1 is being built by 001-keep-drafts: its change's close removes it, "
        "or /sdlc:drop says why not",
        "2026-10-02-1 is being built by 001-keep-drafts: its change's close removes it, "
        "or /sdlc:drop says why not",
    ]


@both_forms
def test_inbox_commit_never_retires_a_seed_named_second_on_an_open_change(
    tmp_path: Path, capsys, form
) -> None:
    """062 R6: a change that takes a theme's seeds holds every one, not just the first."""
    root = _repo(tmp_path, _idea("2026-10-01-1", "One"), _idea("2026-10-02-1", "Two"))
    folder = root / ".sdlc" / "work" / "001-keep-drafts"
    folder.mkdir()
    (folder / "intent.md").write_text(
        FIXING.format(fixes="").replace("idea:\n", "idea: [2026-10-01-1, 2026-10-02-1]\n"),
        encoding="utf-8",
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "open 001")
    _inbox(root, _idea("2026-10-01-1", "One"))
    code, out = record(sdlc, form, root, capsys, "2026-10-02-1=declined")
    assert code == 1 and out["refusals"] == [
        "2026-10-02-1 is being built by 001-keep-drafts: its change's close removes it, "
        "or /sdlc:drop says why not",
    ]
    assert _git(root, "log", "-1", "--format=%s") == "open 001"


def test_bug_commit_is_gone(monkeypatch) -> None:
    monkeypatch.setattr(sys, "argv", ["sdlc.py", "bug-commit"])
    with pytest.raises(SystemExit) as raised:
        sdlc.main()
    assert raised.value.code != 0


def _tree(root: Path, name: str = "001-x") -> Path:
    tree = root / ".claude" / "worktrees" / name
    _git(root, "worktree", "add", "-q", "-b", name, str(tree))
    return tree


def _tree_inbox(tree: Path, *entries: str) -> None:
    (tree / ".sdlc" / "work" / "inbox.md").write_text(
        "# Inbox\n\n" + "".join(entries), encoding="utf-8", newline="\n"
    )


def _edit_file(root: Path, text: str) -> Path:
    path = root / ".sdlc" / "reports" / "register" / "edit.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def _file(tree: Path, capsys, text: str) -> tuple[int, dict]:
    """`inbox-commit --from` on `text`, run from `tree`, the file where the skills write it."""
    code = sdlc.cmd_inbox_commit(tree, source=_edit_file(sdlc.main_root(tree), text))
    return code, json.loads(capsys.readouterr().out)


def test_a_worktree_files_its_edits_on_main(tmp_path: Path, capsys) -> None:
    """An edit given from a change's worktree lands on main alone; the worktree's own copy of the
    register, edited or not, is never read or written."""
    root = _repo(tmp_path, _idea("2026-10-01-1", "One"), _bug("2026-10-02-1", "Two"))
    tree = _tree(root)
    _tree_inbox(tree, _idea("2026-10-01-1", "One", "building"), _bug("2026-10-02-1", "Two"))
    own = (tree / ".sdlc" / "work" / "inbox.md").read_bytes()
    code, out = _file(tree, capsys, _idea("2026-10-05-1", "Five"))
    assert code == 0, out
    assert _git(root, "log", "-1", "--format=%s") == "File 2026-10-05-1"
    assert _git(root, "show", "--name-only", "--format=", "HEAD") == ".sdlc/work/inbox.md"
    assert _git(root, "status", "--short") == ""
    on_main = (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
    filed = _idea("2026-10-05-1", "Five").rstrip("\n") + "\n"
    assert on_main.endswith(_bug("2026-10-02-1", "Two") + filed) and "[building]" not in on_main
    code, out = _file(tree, capsys, "Retire 2026-10-02-1: not-a-bug\n")
    assert code == 0, out
    assert _git(root, "log", "-1", "--format=%s") == "Retire 2026-10-02-1"
    assert "2026-10-02-1" not in (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
    assert (tree / ".sdlc" / "work" / "inbox.md").read_bytes() == own


def test_a_worktree_files_nothing_without_a_file(tmp_path: Path, capsys, monkeypatch) -> None:
    """553 R16: the form that named a worktree's own entries is gone. Without `--from` it says to
    pass one, whatever the worktree's register holds, and an id is no argument."""
    root = _repo(tmp_path, _idea("2026-10-01-1", "One"))
    tree = _tree(root)
    _tree_inbox(tree, _idea("2026-10-01-1", "One"), _idea("2026-10-05-1", "Five"))
    code = sdlc.cmd_inbox_commit(tree)
    out = json.loads(capsys.readouterr().out)
    assert code == 1 and out["refusals"][0] == (
        "from a change's worktree, give the edits: inbox-commit --from <file>"
    )
    # The main checkout's own uncommitted edit is as safe: a worktree's run never files it.
    _inbox(root, _idea("2026-10-01-1", "One"), _idea("2026-10-06-1", "Six"))
    assert sdlc.cmd_inbox_commit(tree) == 1
    monkeypatch.chdir(tree)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "inbox-commit", "2026-10-05-1"])
    with pytest.raises(SystemExit) as raised:
        sdlc.main()
    assert raised.value.code == 2
    assert _git(root, "log", "--format=%s", "main") == "init"
    assert "Five" in (tree / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")


@both_forms
def test_inbox_commit_refuses_a_stray_path_and_another_branch(tmp_path: Path, capsys, form) -> None:
    """553 R6: neither form commits beside someone else's uncommitted file, or off the base."""
    root = _repo(tmp_path, _idea("2026-10-01-1", "One"))
    head = _git(root, "rev-parse", "HEAD")
    entries = _idea("2026-10-01-1", "One"), _idea("2026-10-05-1", "Five")
    _inbox(root, *entries)
    (root / "README.md").write_text("someone's draft\n", encoding="utf-8")
    code, out = record(sdlc, form, root, capsys)
    assert code == 1 and out["refusals"] == [
        "only .sdlc/work/inbox.md may be uncommitted; also changed: README.md"
        if form == "hand"
        else f"the main checkout ({root.resolve()}) has uncommitted changes: README.md"
    ]
    (root / "README.md").unlink()
    _git(root, "checkout", "-q", "-b", "elsewhere")
    _inbox(root, *entries)
    code, out = record(sdlc, form, root, capsys)
    assert code == 1 and out["refusals"] == [f"the main checkout ({root.resolve()}) isn't on main"]
    assert _git(root, "rev-parse", "HEAD") == head


@both_forms
def test_inbox_commit_refuses_a_malformed_verdict(tmp_path: Path, capsys, form) -> None:
    """553 R6: a `--triaged` or `--why` that can't be read stops either form."""
    root = _repo(tmp_path)
    _inbox(root, _idea("2026-10-05-1", "Five"))
    more = {"triaged": ["12=maybe"], "whys": ["what"]}
    code, out = record(sdlc, form, root, capsys, **more)
    assert code == 1 and len(out["refusals"]) >= 2, out
    assert any("12=maybe" in r for r in out["refusals"]), out
    assert _git(root, "log", "--format=%s") == "init"


@pytest.mark.portable
def test_inbox_commit_waits_for_the_lock_claim_takes(tmp_path: Path) -> None:
    """Two sessions filing at once: the second waits until the first lets go."""
    root = _repo(tmp_path, _idea("2026-10-01-1", "One"))
    tree = _tree(root)
    edits = _edit_file(root, _idea("2026-10-05-1", "Five"))
    done = threading.Event()
    with sdlc.closing._main_lock(root):
        worker = threading.Thread(
            target=lambda: (sdlc.cmd_inbox_commit(tree, source=edits), done.set())
        )
        worker.start()
        assert not done.wait(0.5)
    worker.join(10)
    assert done.is_set()
    assert _git(root, "log", "-1", "--format=%s") == "File 2026-10-05-1"


# The fix cycle: `fixes:` in the intent, ship removing the entry, close's trailer.

FIXING = intents.written(
    """\
---
id: 001
slug: keep-drafts
tier: 1
impact: patch
stage: build
created: 2026-10-01
updated: 2026-10-01
idea:
depends_on:
fixes: [{fixes}]
---

# 001 — keep drafts
"""
)


def _fixing(root: Path, fixes: str) -> Path:
    folder = root / ".sdlc" / "work" / "001-keep-drafts"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "intent.md").write_text(FIXING.format(fixes=fixes), encoding="utf-8")
    return folder


def test_a_change_s_fixes_must_name_open_bugs_in_its_register(tmp_path: Path) -> None:
    root = _repo(tmp_path, _bug("2026-10-01-1", "One"), "## [2026-10-01-2] [seed] A seed\n\nx\n")
    _fixing(root, "2026-10-01-1, 2026-10-01-2, 2026-10-01-9")
    rec = sdlc.analyze(root)["open"][0]
    assert rec["fixes"] == ["2026-10-01-1", "2026-10-01-2", "2026-10-01-9"]
    errors = [e for e in rec["errors"] if e.startswith("fixes:")]
    assert errors == [
        "fixes: '2026-10-01-2' isn't a [bug] in .sdlc/work/inbox.md",
        "fixes: '2026-10-01-9' isn't a [bug] in .sdlc/work/inbox.md",
    ]


def test_a_bug_an_open_change_fixes_leaves_next_up_and_the_count(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    root = _repo(tmp_path, _bug("2026-10-01-1", "Being fixed"), _bug("2026-10-02-1", "Open"))
    _fixing(root, "2026-10-01-1")
    a = sdlc.analyze(root)
    items = sdlc.next_up(root, sdlc.load_config(root)[0], a["open"], date(2026, 10, 25))["items"]
    assert [i["title"] for i in items] == ["Open"]
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    sdlc.main()
    assert "■ Bugs: 1 open (high 1)" in capsys.readouterr().out


@pytest.mark.parametrize("stage, counted", [("shipped", 1), ("dropped", 2)])
def test_the_bug_count_leaves_out_what_a_shipped_change_fixes(
    tmp_path: Path, capsys, monkeypatch, stage, counted
) -> None:
    """546 R19: a bug a shipped, unclosed change fixes is being built, as *Next up* counts it; one
    only a dropped change names is open again."""
    root = _repo(tmp_path, _bug("2026-10-01-1", "Fixed"), _bug("2026-10-02-1", "Open"))
    intent = _fixing(root, "2026-10-01-1") / "intent.md"
    text = intent.read_text(encoding="utf-8")
    assert "stage: build" in text
    intent.write_text(text.replace("stage: build", f"stage: {stage}"), encoding="utf-8")
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    sdlc.main()
    assert f"■ Bugs: {counted} open (high {counted})" in capsys.readouterr().out


def test_close_retires_each_bug_the_change_fixes_and_nothing_else(tmp_path: Path) -> None:
    """134 R4: ship leaves the register alone; close's plan removes each bug `fixes:` names, and
    says which it couldn't find."""
    entries = [
        _bug("2026-10-01-1", "One"),
        _bug("2026-10-01-2", "Two"),
        _bug("2026-10-01-3", "Three"),
    ]
    root = _repo(tmp_path, *entries)
    folder = _fixing(root, "2026-10-01-1, 2026-10-01-3, 2026-10-01-9")
    plan = sdlc.closing.register_plan(
        root, (folder / "intent.md").read_text("utf-8"), sdlc.held_entries("")
    )
    assert plan["retire"] == ["2026-10-01-1", "2026-10-01-3"] and plan["gone"] == ["2026-10-01-9"]
    assert plan["text"] == "# Inbox\n\n" + entries[1].rstrip("\n") + "\n", "no gap trailing"


def test_close_s_trailer_describes_each_fix_from_the_branch(tmp_path: Path) -> None:
    root = _repo(
        tmp_path,
        _bug(
            "2026-10-01-1",
            "One",
            extra="Paths: `src/drafts.py`, src/list/\nIntroduced by: 000-start\n",
        ),
        _bug("2026-10-02-1", "Two", "low"),
    )
    _git(root, "checkout", "-q", "-b", "001-keep-drafts")
    _fixing(root, "2026-10-01-1, 2026-10-02-1, 2026-10-03-9")
    _inbox(root)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Ship 001-keep-drafts")
    assert sdlc.closing.fix_trailers(root, "001-keep-drafts") == [
        "Sdlc-Fixes: 2026-10-01-1 severity=high reported=2026-10-01 introduced_by=000-start "
        "paths=src/drafts.py,src/list/",
        "Sdlc-Fixes: 2026-10-02-1 severity=low reported=2026-10-02 introduced_by=unknown "
        "paths=unknown",
        "Sdlc-Fixes: 2026-10-03-9 severity=unknown reported=unknown introduced_by=unknown "
        "paths=unknown",
    ]
    assert sdlc.closing.fix_trailers(root, "no-such-branch") == []
    parsed = sdlc.metrics.parse_trailers(
        "Sdlc-Fixes: 2026-10-01-1 severity=high reported=2026-10-01 introduced_by=000-start "
        "paths=src/drafts.py,src/list/"
    )
    assert parsed["fixes"]["2026-10-01-1"]["paths"] == "src/drafts.py,src/list/"


# What retro counts.


def test_retro_counts_bugs_reported_fixed_retired_open_and_escaped(
    tmp_path: Path, monkeypatch
) -> None:
    root = _repo(tmp_path)
    _close(root, "001-start", "src/drafts.py")
    # The fix: a change whose Close commit records it, ten days after the report.
    monkeypatch.setenv("GIT_COMMITTER_DATE", "2026-10-11T12:00:00")
    folder = root / ".sdlc" / "work" / "002-fix-drafts"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(INTENT.format(id="002", slug="fix-drafts"), encoding="utf-8")
    (root / "src" / "drafts.py").write_text("fixed\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Fix drafts")
    _git(root, "rm", "-rq", ".sdlc/work/002-fix-drafts")
    fixes = "Sdlc-Fixes: 2026-10-01-1 severity=high reported=2026-10-01 introduced_by=001-start"
    _git(root, "commit", "-q", "-m", "Close 002-fix-drafts", "-m", "x", "-m", fixes)
    # A retirement, on its own commit.
    _inbox(root, _bug("2026-10-02-1", "Twice", "low"))
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "File 2026-10-02-1")
    _inbox(root, _bug("2026-10-03-1", "Still open", "med"))
    _git(root, "add", "-A")
    retired = "Sdlc-Retired: 2026-10-02-1 severity=low reported=2026-10-02 reason=duplicate"
    _git(root, "commit", "-q", "-m", "Retire 2026-10-02-1; File 2026-10-03-1", "-m", retired)
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]
    assert out["reported"] == {"high": 1, "med": 1, "low": 1}
    assert out["fixed"] == {"high": 1}
    assert out["retired"] == {"duplicate": 1}
    assert out["days_to_fix"] == {"median": 10, "max": 10}
    assert [(b["id"], b["severity"], b["age_days"]) for b in out["open"]] == [
        ("2026-10-03-1", "med", 22)
    ]
    assert out["escapes"] == [
        {
            "change": "001-start",
            "bugs": 1,
            "tier": 1,
            "way": "unknown",  # its Close records no Sdlc-Mode
            # Fixed: its title left with the entry, and a trailer from before `paths=`.
            "escaped": [{"id": "2026-10-01-1", "title": None, "severity": "high", "paths": None}],
            "review": {"state": "unknown", "counts": None, "findings": [], "problems": []},
            "named": 0,  # 429 R7: no findings, so none names it
        }
    ]
    assert out["unattributed"] == 1, "the open bug no one has attributed"


def test_retro_counts_no_bugs_as_nothing(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]
    assert out == {
        "reported": {},
        "fixed": {},
        "retired": {},
        "triaged": {},
        "days_to_fix": {"median": None, "max": None},
        "open": [],
        "escapes": [],
        "unattributed": 0,
        "rate": {
            "window": {
                "escapes": 0,
                "changes": 0,
                "rate": None,
                "by_way": {
                    w: {"escapes": 0, "changes": 0, "rate": None, "older": 0}
                    for w in ("factory", "manual", "unknown")
                },
                "by_hand": {
                    w: {"escapes": 0, "changes": 0, "rate": None}
                    for w in ("hand", "skill", "unrecorded")
                },
                "by_approval": {
                    w: {"escapes": 0, "changes": 0, "rate": None}
                    for w in ("person", "auto", "autopilot", "shipped", "unrecorded")
                },
                "by_panel": {
                    w: {"escapes": 0, "changes": 0, "rate": None}
                    for w in ("chosen", "light", "full", "by hand", "unrecorded")
                },
                "older": 0,
                "unplaced": 0,
            },  # fmt: skip
            "previous": None,
            "trend": "unknown",
            "by_close": {
                "window": {"escapes": 0, "changes": 0, "rate": None},
                "previous": None,
                "previous_at_end": None,
            },
            "by_version": {"horizon_days": 28, "shown": [], "not_yet": []},
        },
        "important": [],
        "important_unknown": 0,
        "review_sources": {},
        "review_unknown": 0,
        "landing_catches": {"caught": 0, "reviewed": 0},
    }


def test_retro_counts_the_issues_triage_closed_by_verdict(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    triaged = ["12=resolved:019-status-next", "13=wontfix", "14=wontfix"]
    whys = ["13=Out of scope", "14=Out of scope"]
    assert sdlc.cmd_inbox_commit(root, triaged=triaged, whys=whys) == 0
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]
    assert out["triaged"] == {"resolved": 1, "wontfix": 2}


def test_retro_counts_escapes_only_from_its_window(tmp_path: Path) -> None:
    """A bug reported before the last retrospective was counted there, and isn't again."""
    root = _repo(tmp_path)
    _close(root, "001-start", "src/drafts.py")
    _inbox(
        root,
        _bug("2026-09-01-1", "Old", extra="Introduced by: 001-start\n"),
        _bug("2026-09-02-1", "Old and unattributed"),
        _bug("2026-10-10-1", "New", extra="Introduced by: 001-start\n"),
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Retrospective 2026-10-01")
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]
    assert [(e["change"], e["bugs"], [b["id"] for b in e["escaped"]]) for e in out["escapes"]] == [
        ("001-start", 1, ["2026-10-10-1"])
    ]
    assert out["unattributed"] == 0 and out["reported"] == {"high": 1}
    assert len(out["open"]) == 3, "every open bug is still listed by age"


# What retro says of the review an escape got past.

FINDINGS = """\
# Findings

> What ship's review found.

## F1. [important] [correctness] A draft saved twice keeps two

Evidence: src/drafts.py:3
Class: a write with no check for the row it replaces
Disposition: fixed

## F2. [nit] [cost] A helper with one caller

Evidence: src/list/view.py:9
Class: a layer with one caller
Disposition: minor
Reason: harmless
"""


def _reviewed(
    root: Path, name: str, path: str, findings: str | None = None, trailer: str | None = None
) -> None:
    """`_close`, with the review ship leaves: findings.md in the folder, the trailer on the
    change's own commit, either or neither."""
    number, slug = name.split("-", 1)
    folder = root / ".sdlc" / "work" / name
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(INTENT.format(id=number, slug=slug), encoding="utf-8")
    if findings:
        (folder / "findings.md").write_text(findings, encoding="utf-8")
    (root / path).parent.mkdir(parents=True, exist_ok=True)
    (root / path).write_text(f"{name}\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"Ship {name}", *(["-m", trailer] if trailer else []))
    _git(root, "rm", "-rq", f".sdlc/work/{name}")
    _git(root, "commit", "-q", "-m", f"Close {name}")


TRAILER = "Sdlc-Findings: important=1 nit=1 correctness=1 contract=0 cost=1 context=0"


@pytest.mark.parametrize(
    ("findings", "trailer", "state"),
    [(FINDINGS, TRAILER, "file"), (None, TRAILER, "trailer"), (None, None, "unknown")],
)
def test_each_escape_carries_the_review_its_change_got(
    tmp_path: Path, findings: str | None, trailer: str | None, state: str
) -> None:
    root = _repo(tmp_path)
    _reviewed(root, "001-start", "src/drafts.py", findings, trailer)
    _inbox(root, _bug("2026-10-10-1", "Two drafts", extra="Paths: src/drafts.py\n"
                      "Introduced by: 001-start\n"))  # fmt: skip
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "File 2026-10-10-1")
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))
    (escape,) = out["bugs"]["escapes"]
    assert escape["escaped"] == [
        {"id": "2026-10-10-1", "title": "Two drafts", "severity": "high",
         "paths": ["src/drafts.py"]}
    ]  # fmt: skip
    review = escape["review"]
    assert review["state"] == state, "no file and no trailer is unknown, never a clean review"
    assert (review["counts"] is None) == (trailer is None)
    found = [(f["id"], f["disposition"], f["on_paths"]) for f in review["findings"]]
    assert found == ([("F1", "fixed", True), ("F2", "minor", False)] if findings else [])


@pytest.mark.parametrize(
    ("evidence", "paths", "on"),
    [
        ("src/drafts.py:3", ["src/drafts.py"], True),
        ("src/list/view.py:9", ["src/list/"], True),
        ("src/list:1", ["src/list/view.py"], True),
        ("`src/drafts.py:3` and more", ["src/drafts.py"], True),
        ("src/drafts_old.py:3", ["src/drafts.py"], False),
        ("src/listing.py:1", ["src/list"], False),
        ("src/drafts.py:3", None, None),
    ],
)
def test_a_finding_is_on_a_bugs_paths_when_one_holds_the_other(
    evidence: str, paths: list[str] | None, on: bool | None
) -> None:
    assert sdlc.retro._on_paths(evidence, paths) is on


F1 = {
    "id": "F1", "title": "A draft saved twice keeps two",
    "class": "a write with no check for the row it replaces", "evidence": "src/drafts.py:3",
    "reason": None,
}  # fmt: skip


@pytest.mark.parametrize(
    ("finding", "text", "names"),
    [
        (F1, "Saved twice. F1 of 001 flagged it.", True),
        (F1, "Saved twice; the start change's F1 saw it.", True),
        (F1, "Saved twice, as F1 said.", False),
        (F1, "F12 of 001 saw something else.", False),
        (F1, "It is A write with\n  no check for the row it replaces, again.", True),
        (F1, "src/drafts.py breaks on a second save.", False),
        (F1, None, None),
        ({**F1, "evidence": "src/drafts.py:3 (later 2026-10-10-1)"}, "Anything.", True),
        ({**F1, "reason": "deferred to 2026-10-10-1"}, None, True),
        ({**F1, "reason": "see 2026-10-10-12"}, "Anything.", False),
    ],
)
def test_a_finding_names_a_bug_when_either_cites_the_other(
    finding: dict, text: str | None, names: bool | None
) -> None:
    """429 R7: the bug cites the finding (its id beside the change's number or slug, or its class
    whole), or the finding holds the bug's id; else false, or null with no text to read."""
    assert sdlc.retro._names(finding, text, "2026-10-10-1", "001-start") is names


def _cited(root: Path, prose: str) -> dict:
    """001-start reviewed with `FINDINGS`, and one open bug on src/drafts.py whose text is
    `prose`; the escape row retro gives."""
    _reviewed(root, "001-start", "src/drafts.py", FINDINGS, TRAILER)
    _inbox(root, _bug("2026-10-10-1", "Two drafts", extra=f"{prose}\nPaths: src/drafts.py\n"
                      "Introduced by: 001-start\n"))  # fmt: skip
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "File 2026-10-10-1")
    (escape,) = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"][
        "escapes"
    ]
    return escape


@pytest.mark.parametrize(
    ("prose", "named"),
    [("Nothing about the review.", []), ("F1 of 001 flagged it.", ["F1"])],
)
def test_a_finding_names_an_escape_only_when_the_bug_cites_it(
    tmp_path: Path, prose: str, named: list[str]
) -> None:
    """429 R7: F1 shares the bug's file, so it is `on_paths` either way, and `names` it only when
    the bug cites it; F2 never does. The row counts the findings that name it."""
    escape = _cited(_repo(tmp_path), prose)
    found = {f["id"]: (f["on_paths"], f["names"]) for f in escape["review"]["findings"]}
    assert found == {"F1": (True, "F1" in named), "F2": (False, False)}
    assert escape["named"] == len(named)


@pytest.mark.parametrize(("filed", "names"), [(False, None), (True, True)])
def test_a_fixed_bug_s_text_is_read_at_its_fix(tmp_path: Path, filed: bool, names) -> None:
    """429 R8: a fixed bug's text is the register's at the fixing change's own commit, before
    close retired it; an entry missing there leaves `names` null, never false."""
    root = _repo(tmp_path)
    _reviewed(root, "001-start", "src/drafts.py", FINDINGS, TRAILER)
    if filed:
        _inbox(root, _bug("2026-10-10-1", "Two drafts", extra="F1 of 001 flagged it.\n"))
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "File 2026-10-10-1")
    folder = root / ".sdlc" / "work" / "002-fix-drafts"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(INTENT.format(id="002", slug="fix-drafts"), encoding="utf-8")
    (root / "src" / "drafts.py").write_text("fixed\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Fix drafts")
    _git(root, "rm", "-rq", ".sdlc/work/002-fix-drafts")
    _inbox(root)
    _git(root, "add", "-A")
    fixes = (
        "Sdlc-Fixes: 2026-10-10-1 severity=high reported=2026-10-10 introduced_by=001-start "
        "paths=src/drafts.py"
    )
    _git(root, "commit", "-q", "-m", "Close 002-fix-drafts", "-m", fixes)
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]
    (escape,) = out["escapes"]
    assert {f["id"]: f["names"] for f in escape["review"]["findings"]} == {
        "F1": names, "F2": None if names is None else False,
    }  # fmt: skip


def _windows(root: Path, before: int, now: int, prev_bugs: int, now_bugs: int) -> None:
    """Changes and bugs in two windows: before the first retrospective, then between it and the
    second (the previous window), then after (this one). Bugs are tied to 001-start."""
    _close(root, "001-start", "src/a.py")
    _git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective 2026-10-01")
    for i in range(before):
        _close(root, f"{i + 2:03d}-before", f"src/b{i}.py")
    _git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective 2026-10-10")
    for i in range(now):
        _close(root, f"{i + 100:03d}-now", f"src/n{i}.py")
    bugs = [_bug(f"2026-10-0{i + 2}-1", "Then", extra="Introduced by: 001-start\n")
            for i in range(prev_bugs)]  # fmt: skip
    bugs += [_bug(f"2026-10-1{i + 1}-1", "Now", extra="Introduced by: 001-start\n")
             for i in range(now_bugs)]  # fmt: skip
    _inbox(root, *bugs, _bug("2026-10-12-9", "No one's"))
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "File the bugs")


@pytest.mark.parametrize(
    ("before", "now", "prev_bugs", "now_bugs", "trend"),
    [
        (5, 5, 1, 3, "up"),
        (5, 5, 3, 1, "down"),
        (5, 5, 2, 2, "flat"),
        (4, 5, 1, 3, "unknown"),
        (5, 4, 1, 3, "unknown"),
    ],
)
def test_the_escape_rate_moves_against_the_window_before(
    tmp_path: Path, before: int, now: int, prev_bugs: int, now_bugs: int, trend: str
) -> None:
    root = _repo(tmp_path)
    _windows(root, before, now, prev_bugs, now_bugs)
    rate = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]["rate"]
    # The readings beside it, pinned on their own.
    new = ("by_way", "by_hand", "by_approval", "by_panel", "older", "unplaced")
    assert {k: v for k, v in rate["window"].items() if k not in new} == {
        "escapes": now_bugs, "changes": now, "rate": round(now_bugs / now, 2)}  # fmt: skip
    assert rate["previous"] == {"escapes": prev_bugs, "changes": before,
                                "rate": round(prev_bugs / before, 2)}  # fmt: skip
    assert rate["trend"] == trend, "under five changes in either window says nothing"


def test_a_bug_fixed_anywhere_in_history_counts_in_the_window_it_was_reported(
    tmp_path: Path,
) -> None:
    root = _repo(tmp_path)
    _windows(root, 5, 5, 0, 0)
    fixes = (
        "Sdlc-Fixes: 2026-10-03-1 severity=high reported=2026-10-03 introduced_by=001-start "
        "paths=src/a.py"
    )
    _git(root, "commit", "-q", "--allow-empty", "-m", "Close 200-fix", "-m", fixes)
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]
    assert out["rate"]["previous"]["escapes"] == 1
    assert out["rate"]["window"]["escapes"] == 0, "a retired or unattributed bug never counts"


def _older_escapes(root: Path) -> dict:
    """`_windows`' two windows of five changes each, then four bugs reported in this one: one from
    a change closed in the window before (002), one from a change closed before that (001), one
    from a change closed in this window (100), and one naming no change at all."""
    _windows(root, 5, 5, 0, 0)
    _inbox(
        root,
        _bug("2026-10-12-1", "From the window before", extra="Introduced by: 002-before\n"),
        _bug("2026-10-12-2", "From long ago", extra="Introduced by: 001-start\n"),
        _bug("2026-10-13-1", "From this window", extra="Introduced by: 100-now\n"),
        _bug("2026-10-13-2", "From nowhere", extra="Introduced by: 099-gone\n"),
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "File four bugs")
    return sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]["rate"]


def test_the_escape_rate_by_close_counts_bugs_by_their_change_s_window(tmp_path: Path) -> None:
    """429 R1: a window's by-close reading counts the bugs whose introducing change closed in it,
    whenever they were reported: 002's bug, reported after its window, counts in the window
    before; 001's, from a change closed before both, counts in neither."""
    rate = _older_escapes(_repo(tmp_path))
    assert rate["by_close"] == {
        "window": {"escapes": 1, "changes": 5, "rate": 0.2},
        "previous": {"escapes": 1, "changes": 5, "rate": 0.2},
        "previous_at_end": {"escapes": 0, "changes": 5, "rate": 0.0},
    }


def test_the_window_before_is_also_counted_as_it_stood_when_it_ended(tmp_path: Path) -> None:
    """815: `previous_at_end` counts the window before's changes' bugs reported before it ended
    alone: 003's, reported in it, counts in both readings; 002's, reported after, only in
    `previous`."""
    root = _repo(tmp_path)
    _windows(root, 5, 5, 0, 0)
    _inbox(
        root,
        _bug("2026-10-05-1", "Seen in its window", extra="Introduced by: 003-before\n"),
        _bug("2026-10-12-1", "Seen after it", extra="Introduced by: 002-before\n"),
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "File two bugs")
    rate = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]["rate"]
    assert rate["by_close"]["previous"] == {"escapes": 2, "changes": 5, "rate": 0.4}
    assert rate["by_close"]["previous_at_end"] == {"escapes": 1, "changes": 5, "rate": 0.2}


CLOSING_ROW = "Escape rate, by closing window"


def _late_bugs(root: Path) -> dict:
    """`_windows`' two windows of five changes each, and two bugs of the window before's change
    002, both reported in this window: by report date the rate goes up, by closing window not."""
    _windows(root, 5, 5, 0, 0)
    _inbox(
        root,
        _bug("2026-10-12-1", "Late one", extra="Introduced by: 002-before\n"),
        _bug("2026-10-13-1", "Late two", extra="Introduced by: 002-before\n"),
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "File two late bugs")
    return sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))


def test_the_scorecard_dates_an_escape_by_its_change_s_closing_window(tmp_path: Path) -> None:
    """815: beside `Escape rate`, a Quality headline row counts the bugs by the window their
    change closed in, its last the window before as it stood when it ended: older bugs reported
    late read `up` by report date and `flat` here, the note giving what that window has come to
    since. `Escape rate` keeps its name, value, last and trend, and notes it counts by report
    date and how many came from changes closed earlier."""
    out = _late_bugs(_repo(tmp_path))
    rows = {r["figure"]: r for r in out["scorecard"]["rows"]}
    figures = [r["figure"] for r in out["scorecard"]["rows"]]
    assert figures[figures.index("Escape rate") + 1] == CLOSING_ROW
    escape, closing = rows["Escape rate"], rows[CLOSING_ROW]
    assert (escape["pillar"], escape["value"], escape["last"], escape["trend"]) == (
        "Quality", 0.4, 0.0, "up")  # fmt: skip
    assert escape["note"] == "by report date; 2 of 2 from changes closed earlier"
    assert {k: closing[k] for k in ("pillar", "role", "unit", "value", "n", "last", "trend")} == {
        "pillar": "Quality", "role": "headline", "unit": "per change", "value": 0.0, "n": 5,
        "last": 0.0, "trend": "flat"}  # fmt: skip
    assert closing["note"] == "the window before has come to 0.4 since"
    by_way = out["bugs"]["rate"]["window"]["by_way"]
    assert {w: got["older"] for w, got in by_way.items()} == {
        "factory": 0, "manual": 0, "unknown": 2}  # fmt: skip


def test_each_way_s_escape_rate_notes_its_own_counts() -> None:
    """815: a way's escape rate row says it counts by report date, with that way's own older
    escapes, and nothing more with none."""
    ways = {"factory": {"escapes": 3, "changes": 5, "rate": 0.6, "older": 2, "missing_because": {}},
            "manual": {"escapes": 0, "changes": 5, "rate": 0.0, "older": 0,
                       "missing_because": {}}}  # fmt: skip
    notes = {r["figure"]: r["note"] for r in sdlc.retro.scorecard(*_card_parts(ways))["rows"]}
    assert notes["Escape rate, factory"] == "by report date; 2 of 3 from changes closed earlier"
    assert notes["Escape rate, by hand"] == "by report date"


def _card_parts(ways: dict) -> tuple:
    """`scorecard()`'s arguments for an empty window, but for the escape rate by way."""
    process = {
        "window": {"closed": 0, "tiers": {}, "since": None},
        "lead": {"ways": {}}, "rework": {"per_change": None},
        "escapes": {"rate": None, "previous": None, "trend": "unknown"},
    }  # fmt: skip
    by_way = {"changes": {"factory": 5, "manual": 5}, "escapes": ways}
    cost = {"per_change": {}}
    workarounds = {k: {"count": 0, "n": 0} for k in ("outside", "hand_record", "restored")}
    return process, {"asked": {"per_change": None, "n": 0}}, by_way, cost, workarounds, None, {}


def test_the_closing_window_row_reads_back_and_reaches_every_escape_bundle(tmp_path: Path) -> None:
    """815: the report's table holds the new row, which the next retrospective reads back, and
    the Quality, Autonomy and Tradeoffs questions each get both escape rates."""
    root = _repo(tmp_path)
    out = _late_bugs(root)
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 25))
    back = sdlc.retro.indicators.report_rows(text, sdlc.retro.SCORECARD_HEAD, keys=(0, 2), value=4)
    assert back[("Quality", CLOSING_ROW)] == 0.0
    questions = [{"title": p, "pillar": p, "question": ""}
                 for p in ("Quality", "Autonomy", "Tradeoffs")]  # fmt: skip
    for bundle in sdlc.retro.insight_bundles(out, questions, own=False):
        held = {r["figure"] for r in bundle["data"]["scorecard"]["rows"]}
        assert CLOSING_ROW in held, bundle["pillar"]
        assert held & {"Escape rate", "Escape rate, factory"}, bundle["pillar"]


def test_an_escape_from_an_older_change_is_counted_older(tmp_path: Path) -> None:
    """429 R2, R4: of the window's escapes, those from changes closed before it are `older`, one
    whose introducer is no closed change `unplaced`, and the reported-window rate still counts
    every one of them, as it did."""
    window = _older_escapes(_repo(tmp_path))["window"]
    assert (window["older"], window["unplaced"]) == (2, 1)
    assert (window["escapes"], window["changes"], window["rate"]) == (4, 5, 0.8)


def test_the_report_names_each_escape_reading(tmp_path: Path) -> None:
    """429 R3: the escapes table says its rate is by report date, and a line beneath it gives the
    by-close rate for this window and the one before, and how many came from older changes."""
    root = _repo(tmp_path)
    _older_escapes(root)
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 25))
    assert "| Rate by report date | Previous rate by report date |" in text
    assert (
        "By the window the introducing change closed in: 0.2 this window (1 escape over 5 "
        "changes), against 0.0 the window before as it stood when it ended, by the bugs reported "
        "by then (0 over 5); with every bug reported since, the window before reads 0.2 (1 over "
        "5)."
    ) in text
    assert (
        "Of this window's 4 escapes by report date, 2 came from changes closed before it and 1 "
        "from no closed change."
    ) in text


def _closed_on(root: Path, name: str, day: str, monkeypatch, version: str | None) -> None:
    """`_close` on `day`, its `Close` carrying the plugin `version` it closed with, if any."""
    monkeypatch.setenv("GIT_COMMITTER_DATE", f"{day}T12:00:00")
    _close(root, name, f"src/{name}.py")
    if version:
        _git(root, "commit", "-q", "--amend", "-m", f"Close {name}", "-m",
             f"Sdlc-Runtime: plugin={version}")  # fmt: skip
    monkeypatch.delenv("GIT_COMMITTER_DATE")


def _versions(tmp_path: Path, monkeypatch) -> Path:
    """1.9.0's one change closed 2026-09-01, with bugs on day 28 and day 29 after; 1.10.0's
    closed 2026-10-15, ten days before the retrospective, with a bug the next day; and a change
    that recorded no version."""
    root = _repo(tmp_path)
    _closed_on(root, "001-keep-drafts", "2026-09-01", monkeypatch, "1.9.0")
    _closed_on(root, "002-share-drafts", "2026-10-15", monkeypatch, "1.10.0")
    _closed_on(root, "003-list-drafts", "2026-10-15", monkeypatch, None)
    _inbox(
        root,
        _bug("2026-09-29-1", "Day 28", extra="Introduced by: 001-keep-drafts\n"),
        _bug("2026-09-30-1", "Day 29", extra="Introduced by: 001-keep-drafts\n"),
        _bug("2026-10-16-1", "Day 1", extra="Introduced by: 002-share-drafts\n"),
        _bug("2026-10-16-2", "Unrecorded", extra="Introduced by: 003-list-drafts\n"),
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "File the bugs")
    return root


def test_the_rate_by_version_counts_a_bug_within_the_horizon(tmp_path: Path, monkeypatch) -> None:
    """429 R5: a version's escapes are the bugs reported within `ESCAPE_HORIZON_DAYS` of their
    change's close: day 28 counts, day 29 doesn't; a change with no version is in no row."""
    assert sdlc.retro.ESCAPE_HORIZON_DAYS == 28
    root = _versions(tmp_path, monkeypatch)
    rate = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]["rate"]
    assert rate["by_version"]["horizon_days"] == 28
    assert rate["by_version"]["shown"] == [
        {"version": "1.9.0", "changes": 1, "escapes": 1, "rate": 1.0}
    ]


def test_a_version_short_of_the_horizon_is_not_yet(tmp_path: Path, monkeypatch) -> None:
    """429 R6: a version whose newest change closed ten days ago has no rate, only the date it
    reaches the horizon, and the report names it in one line under the shown rows."""
    root = _versions(tmp_path, monkeypatch)
    cfg = sdlc.load_config(root)[0]
    rate = sdlc.retro.retro(root, cfg, date(2026, 10, 25))["bugs"]["rate"]
    assert rate["by_version"]["not_yet"] == [
        {"version": "1.10.0", "changes": 1, "from": "2026-11-12"}
    ]
    assert all(r["version"] != "1.10.0" for r in rate["by_version"]["shown"])
    text = sdlc.retro.retro_report(root, cfg, date(2026, 10, 25))
    assert "| 1.9.0 | 1 | 1 | 1 |" in text
    assert "Not yet 28 days past their newest change: 1.10.0 (on 2026-11-12)." in text


def test_without_two_retrospectives_the_window_before_has_no_by_close_reading(
    tmp_path: Path,
) -> None:
    root = _repo(tmp_path)
    _close(root, "001-start", "src/a.py")
    rate = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]["rate"]
    assert rate["by_close"] == {
        "window": {"escapes": 0, "changes": 1, "rate": 0.0},
        "previous": None,
        "previous_at_end": None,
    }
    assert (rate["window"]["older"], rate["window"]["unplaced"]) == (0, 0)


def test_without_two_retrospectives_there_is_no_window_before(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-start", "src/a.py")
    _git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective 2026-10-01")
    rate = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]["rate"]
    assert rate["previous"] is None and rate["trend"] == "unknown"
    assert [r["date"] for r in sdlc.retrospectives(root, "main")] == ["2026-10-01"]


def test_the_windows_important_findings_are_listed_and_the_unreviewed_counted(
    tmp_path: Path,
) -> None:
    root = _repo(tmp_path)
    _reviewed(root, "001-start", "src/drafts.py", FINDINGS, TRAILER)
    _reviewed(root, "002-list", "src/list/view.py", None, TRAILER)
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]
    assert out["important"] == [
        {"change": "001-start", "id": "F1", "pass": "correctness",
         "title": "A draft saved twice keeps two",
         "class": "a write with no check for the row it replaces", "disposition": "fixed",
         "by": None}
    ]  # fmt: skip
    assert out["important_unknown"] == 1, "a trailer alone holds no classes"


def test_a_findings_file_that_no_longer_parses_says_so(tmp_path: Path) -> None:
    """A section history holds that today's parser can't read is a problem the review carries,
    and its change's Important count is unknown, never quietly one finding fewer."""
    root = _repo(tmp_path)
    broken = FINDINGS + "\n## F3 [important] correctness: An old heading shape\n\nEvidence: x\n"
    _reviewed(root, "001-start", "src/drafts.py", broken, TRAILER)
    _inbox(root, _bug("2026-10-10-1", "Two drafts", extra="Paths: src/drafts.py\n"
                      "Introduced by: 001-start\n"))  # fmt: skip
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "File 2026-10-10-1")
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]
    (escape,) = out["escapes"]
    assert escape["review"]["state"] == "file"
    assert [f["id"] for f in escape["review"]["findings"]] == ["F1", "F2"]
    assert len(escape["review"]["problems"]) == 1
    assert "An old heading shape" in escape["review"]["problems"][0]
    assert [i["id"] for i in out["important"]] == ["F1"] and out["important_unknown"] == 1


def test_fixes_names_bugs_by_id_never_by_title(tmp_path: Path) -> None:
    root = _repo(tmp_path, _bug("2026-10-01-1", "One"))
    _fixing(root, '"One"')
    errors = sdlc.analyze(root)["open"][0]["errors"]
    assert "fixes: 'One' isn't an id: name each bug by its YYYY-MM-DD-n" in errors
    intent = (root / ".sdlc" / "work" / "001-keep-drafts" / "intent.md").read_text("utf-8")
    register = (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
    plan = sdlc.closing.register_plan(root, intent, sdlc.held_entries(""))
    assert plan["retire"] == [] and plan["text"] == register, "a title retires nothing"


def test_bugs_names_the_change_that_fixes_each(tmp_path: Path, capsys) -> None:
    """100 R4: a bug an open change's `fixes:` names carries that change as `building`, with no
    tag on the entry; any other bug carries null."""
    root = _repo(tmp_path, _bug("2026-10-01-1", "Being fixed"), _bug("2026-10-02-1", "Open"))
    _fixing(root, "2026-10-01-1")
    assert sdlc.cmd_bugs(root, None, None) == 0
    bugs = json.loads(capsys.readouterr().out)["bugs"]
    assert [(b["id"], b["building"]) for b in bugs] == [
        ("2026-10-01-1", "001-keep-drafts"),
        ("2026-10-02-1", None),
    ]


@pytest.mark.parametrize("ref", ["2026-10-01-1", '"One"'], ids=["id", "title"])
def test_close_retires_an_untagged_seed_its_idea_line_names(tmp_path: Path, ref) -> None:
    """100 R6: nothing tags a seed now, so close retires the one `idea:` names whatever its tag,
    by id or by a quoted title, and leaves the rest."""
    root = _repo(tmp_path, _idea("2026-10-01-1", "One"), _idea("2026-10-02-1", "Two"))
    folder = _fixing(root, "")
    intent = folder / "intent.md"
    text = intent.read_text(encoding="utf-8").replace("idea:\n", f"idea: {ref}\n")
    plan = sdlc.closing.register_plan(root, text, sdlc.held_entries(""))
    assert plan["text"] == "# Inbox\n\n" + _idea("2026-10-02-1", "Two"), "every other as it was"


def test_check_is_quiet_on_an_untagged_seed_a_change_names(tmp_path: Path) -> None:
    """100 R8: an untagged entry an open change's `idea:` or `fixes:` names is no problem to
    `vet`; only a legacy `[building]` tag with nothing behind it is."""
    root = _repo(tmp_path, _idea("2026-10-01-1", "One"), _bug("2026-10-02-1", "Two"))
    folder = _fixing(root, "2026-10-02-1")
    intent = folder / "intent.md"
    text = intent.read_text(encoding="utf-8").replace("idea:\n", "idea: 2026-10-01-1\n")
    intent.write_text(text, encoding="utf-8")
    a = sdlc.analyze(root)
    assert a["problems"] == [] and a["open"][0]["errors"] == []


def test_a_dropped_change_gives_its_seed_back(tmp_path: Path, capsys) -> None:
    """100 R7: drop edits no register; once the change is stamped `stage: dropped` it claims
    nothing, so its seed is a candidate again, a batch may take it, and it may be retired."""
    root = _repo(tmp_path, _idea("2026-10-01-1", "One"))
    folder = _fixing(root, "")
    intent = folder / "intent.md"
    text = intent.read_text(encoding="utf-8").replace("idea:\n", "idea: 2026-10-01-1\n")
    intent.write_text(text, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "open 001")

    def state() -> tuple[list[str], list[str], int]:
        nxt = sdlc.next_up(root, sdlc.load_config(root)[0], sdlc.analyze(root)["open"],
                           date(2026, 10, 25))  # fmt: skip
        code = sdlc.cmd_groups(root, ["2026-10-01-1 as again tier 1"])
        capsys.readouterr()
        return [i["id"] for i in nxt["items"]], [b["id"] for b in nxt["building"]], code

    assert state() == ([], ["2026-10-01-1"], 1)
    intent.write_text(text.replace("stage: build", "stage: dropped"), encoding="utf-8")
    _git(root, "commit", "-qam", "drop 001")
    assert state() == (["2026-10-01-1"], [], 0)
    _inbox(root)
    code, out = _commit(root, capsys, "2026-10-01-1=declined")
    assert code == 0, out


# ---------------------------------------------------------------- 545: a seed's filed notes
#
# `.sdlc/reports/notes/<id>.md` in the main checkout: written by the filing skill once
# `inbox-commit --notes <id>` named the path, moved by `take-notes` to the worktree of the change
# that takes the seed, put back by `drop`, and removed with the entry. Never committed.

FILED = Path(".sdlc") / "reports" / "notes"
IN_TREE = Path(".sdlc") / "reports" / "notes.md"
ONE, TWO, THREE = "2026-10-01-1", "2026-10-02-1", "2026-10-05-1"


def _notes(root: Path, ident: str, text: str | None = None) -> Path:
    """Filed notes for `ident`, as the skill writes them once `inbox-commit` named the path."""
    path = sdlc._reports_dir(root) / "notes" / f"{ident}.md"
    path.parent.mkdir(exist_ok=True)
    path.write_text(text or f"# {ident}\n\nWhy {ident}.\n", encoding="utf-8", newline="\n")
    return path


def _filed(root: Path) -> dict[str, str]:
    """Each filed notes file's text, by the id it is for."""
    return {p.stem: p.read_bytes().decode("utf-8") for p in sorted((root / FILED).glob("*.md"))}


def _status(root: Path) -> str:
    return _git(root, "status", "--porcelain", "--untracked-files=all")


def _commit_notes(root: Path, capsys, *notes: str, source=None) -> tuple[int, dict]:
    code = sdlc.cmd_inbox_commit(root, notes=list(notes), source=source)
    return code, json.loads(capsys.readouterr().out)


def test_config_names_the_filed_notes_folder(tmp_path: Path, capsys) -> None:
    """R1: `work.notes` is the main checkout's folder from every checkout, and nothing is made."""
    root = _repo(tmp_path, _idea(ONE, "One"))
    tree = _tree(root)
    want = (sdlc.main_root(root) / FILED).resolve()
    for checkout in (root, tree):
        sdlc.cmd_config(checkout)
        said = Path(json.loads(capsys.readouterr().out)["work"]["notes"])
        assert said.is_absolute() and said.resolve() == want, checkout
    assert not (root / ".sdlc" / "reports").exists() and not (tree / ".sdlc" / "reports").exists()


@pytest.mark.parametrize("where", ["main", "worktree"])
def test_inbox_commit_names_where_the_notes_go(tmp_path: Path, capsys, where) -> None:
    """R2: once the entry is committed, `--notes <id>` makes the ignored folder in the main
    checkout and gives the path to write, writing no notes itself, from either checkout."""
    root = _repo(tmp_path, _idea(ONE, "One"))
    checkout = root if where == "main" else _tree(root)
    edits = _edit_file(root, _idea(TWO, "Two") + _idea(THREE, "Three"))
    code, out = _commit_notes(checkout, capsys, TWO, THREE, source=edits)
    assert code == 0 and out["commit"] == f"File {TWO}, {THREE}", out
    assert [(n["id"], n["why"]) for n in out["notes"]] == [(TWO, None), (THREE, None)]
    for note in out["notes"]:
        path = Path(note["path"])
        assert path.is_absolute()
        assert path.resolve() == (root / FILED / f"{note['id']}.md").resolve()
    assert (root / ".sdlc" / "reports" / ".gitignore").read_text(encoding="utf-8") == "*\n"
    assert (root / FILED).is_dir() and _filed(root) == {}
    assert _status(root) == "" and not (checkout != root and (checkout / FILED).exists())


def test_a_split_s_after_line_names_a_sibling_filed_with_it(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """570 R10: `/sdlc:idea` files a split as one edit file, a later seed's `After:` naming a
    sibling's id handed out by the same `next-entry --count`; one commit takes both, and status
    holds the later one `waiting` on the first."""
    root = _repo(tmp_path, _idea(ONE, "One"))
    second = _idea(THREE, "Three").replace("What it's for.\n", f"What it's for.\nAfter: {TWO}\n")
    edits = _edit_file(root, _idea(TWO, "Two") + second)
    code, out = _commit_notes(root, capsys, TWO, THREE, source=edits)
    assert code == 0 and not out.get("refusals"), out
    assert _git(root, "log", "--format=%s") == f"File {TWO}, {THREE}\ninit"
    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--json"])
    sdlc.main()
    seeds = json.loads(capsys.readouterr().out)["next_up"]["seeds"]
    assert seeds[THREE]["state"] == "waiting", seeds[THREE]
    assert [a["id"] for a in seeds[THREE]["after"]] == [TWO], seeds[THREE]
    assert seeds[TWO]["state"] == "ready", seeds[TWO]


@both_forms
def test_inbox_commit_refuses_notes_for_what_it_doesnt_file(tmp_path: Path, capsys, form) -> None:
    """R2: an id this commit doesn't file (updated, retired or unknown) is refused before
    anything is written."""
    root = _repo(tmp_path, _idea(ONE, "One"), _idea(TWO, "Two"))
    head = _git(root, "rev-parse", "HEAD")
    for ident in (ONE, TWO, "2026-10-09-9", "../../x"):
        _inbox(root, _idea(ONE, "One, sharper"), _idea(THREE, "Three"))
        code, out = record(sdlc, form, root, capsys, f"{TWO}=declined", notes=[ident])
        assert code == 1 and out["refusals"] == [
            f"--notes {ident}: this commit files no entry by that id"
        ], out
        assert "notes" not in out
    assert _git(root, "rev-parse", "HEAD") == head and not (root / FILED).exists()


def test_inbox_commit_gives_no_path_git_doesnt_ignore(tmp_path: Path, capsys) -> None:
    """R2: with a `.gitignore` there that ignores nothing, the commit stands, the path is null and
    the report says why, so no notes are written where a commit could take them."""
    root = _repo(tmp_path, _idea(ONE, "One"))
    (root / ".sdlc" / "reports").mkdir()
    (root / ".sdlc" / "reports" / ".gitignore").write_text("# kept\n", "utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "reports are tracked here")
    _inbox(root, _idea(ONE, "One"), _idea(TWO, "Two"))
    code, out = _commit_notes(root, capsys, TWO)
    assert code == 0 and _git(root, "log", "-1", "--format=%s") == f"File {TWO}", out
    (note,) = out["notes"]
    assert (note["id"], note["path"]) == (TWO, None) and "ignore" in note["why"], out


def test_inbox_commit_without_notes_is_as_before(tmp_path: Path, capsys) -> None:
    """R3: triage, retro, ship and the landing pass no `--notes`: no folder, no key."""
    root = _repo(tmp_path, _idea(ONE, "One"), _idea(TWO, "Two"))
    _inbox(root, _idea(ONE, "One"), _idea(THREE, "Three"))
    code, out = _commit(root, capsys, f"{TWO}=declined")
    assert code == 0, out
    assert sorted(out) == ["commit", "done", "entries", "refusals", "sha", "triaged"]
    assert not (root / ".sdlc" / "reports").exists()


@pytest.mark.parametrize("case", ["retired", "refused", "git-refuses", "retagged", "stuck"])
def test_a_retirement_removes_the_seeds_notes(tmp_path: Path, capsys, case: str) -> None:
    """R4: the retired entry's notes go once its commit is made; a refusal, a commit git refuses
    and an `Update` leave every byte; a file that won't go is said, never a refusal."""
    root = _repo(tmp_path, _idea(ONE, "One"), _bug(TWO, "Two"))
    kept = {ONE: "# One\r\n\nBytes kept.", TWO: "# Two\n"}
    for ident, text in kept.items():
        _notes(root, ident).write_bytes(text.encode("utf-8"))
    if case == "retagged":
        _inbox(root, _bug(ONE, "One"), _bug(TWO, "Two"))
        code, out = _commit(root, capsys)
        assert code == 0 and out["commit"] == f"Update {ONE}", out
        assert _filed(root) == kept and "notes_removed" not in out
        return
    _inbox(root, _bug(TWO, "Two"))
    if case == "refused":
        code, out = _commit(root, capsys)
        assert code == 1 and _filed(root) == kept, out
        return
    if case == "git-refuses":
        hook = root / ".git" / "hooks" / "pre-commit"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8", newline="\n")
        hook.chmod(0o755)
    if case == "stuck":
        (root / FILED / f"{ONE}.md").unlink()
        (root / FILED / f"{ONE}.md").mkdir()
    code, out = _commit(root, capsys, f"{ONE}=declined")
    if case == "git-refuses":
        assert code == 1 and "git commit failed" in out["refusals"][0], out
        assert _filed(root) == kept and "notes_removed" not in out
    elif case == "stuck":
        assert code == 0 and out["refusals"] == [] and "notes_removed" not in out, out
        assert ONE in str(out.get("notes_failed")) and (root / FILED / f"{ONE}.md").exists()
    else:
        assert code == 0 and out.get("notes_removed") == [ONE] and "notes_failed" not in out, out
        assert _filed(root) == {TWO: kept[TWO]}


def test_filed_notes_never_dirty_the_checkout(tmp_path: Path, capsys) -> None:
    """R5: with filed notes there, git's status is what it was, a later `inbox-commit` goes on,
    and no commit holds them."""
    root = _repo(tmp_path, _idea(ONE, "One"))
    before = _status(root)
    _inbox(root, _idea(ONE, "One"), _idea(TWO, "Two"))
    code, out = _commit_notes(root, capsys, TWO)
    assert code == 0, out
    Path(out["notes"][0]["path"]).write_text("# Two\n\nWhy.\n", encoding="utf-8", newline="\n")
    assert _status(root) == before == ""
    _inbox(root, _idea(ONE, "One"), _idea(TWO, "Two"), _idea(THREE, "Three"))
    code, out = _commit(root, capsys)
    assert code == 0 and out["commit"] == f"File {THREE}", out
    assert ".sdlc/reports" not in _git(root, "log", "--all", "--name-only", "--format=")
    assert _filed(root) == {TWO: "# Two\n\nWhy.\n"}


@pytest.mark.portable
def test_notes_join_whole_texts_once() -> None:
    """545, the join: in order, a blank line between, one text byte for byte, and a text already
    held whole skipped, by whole lines, so a short one inside a longer line is never lost."""
    join = sdlc.run_records.joined_notes
    a, b = "# A\n\nKeep it.\n", "# B\n\nDrop it.\n"
    assert join([]) == "" and join(["x\r\n\n\n"]) == "x\r\n\n\n"
    assert join([a, b]) == "# A\n\nKeep it.\n\n# B\n\nDrop it.\n"
    assert join([join([a, b]), a, b]) == join([a, b]) == join([join([a, b])] * 2)
    assert join([a, ""]) == a == join(["", a])
    assert join(["Keep it all.\n", "Keep it"]) == "Keep it all.\n\nKeep it"


def _opened(root: Path, idea: str = "", fixes: str = "", stage: str = "build") -> tuple[Path, Path]:
    """Change 001-x, open in its worktree, its intent naming `idea` and `fixes`."""
    tree = _tree(root)
    folder = tree / ".sdlc" / "work" / "001-x"
    folder.mkdir()
    text = INTENT.format(id="001", slug="x").replace("stage: shipped", f"stage: {stage}")
    text = text.replace("idea:\n", f"idea: {idea}\n" if idea else "idea:\n")
    text = text.replace("depends_on:\n", "depends_on:\n" + (f"fixes: {fixes}\n" if fixes else ""))
    (folder / "intent.md").write_text(text, encoding="utf-8", newline="\n")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "open 001")
    return tree, folder


def _take(root: Path, capsys, ident: str = "001") -> tuple[int, dict]:
    code = sdlc.cmd_take_notes(root, ident)
    return code, json.loads(capsys.readouterr().out)


def _held_notes(tree: Path) -> str:
    return (tree / IN_TREE).read_bytes().decode("utf-8")


@pytest.mark.parametrize("case", ["one", "group", "existing", "stopped", "none"])
def test_take_notes_moves_a_changes_filed_notes(
    tmp_path: Path, capsys, monkeypatch, case: str
) -> None:
    """R6: the notes of the seeds on the change's `idea:` and `fixes:` lines, joined, become the
    change's, and the filed files go; notes already there stay first, a rerun changes nothing, and
    with none filed nothing is written."""
    root = _repo(tmp_path, _idea(ONE, "One"), _bug(TWO, "Two"), _idea(THREE, "Three"))
    group = case in ("group", "stopped")
    tree, _ = _opened(root, f"[{ONE}, {TWO}]" if group else ONE, f"[{TWO}]" if group else "")
    one, two = "# One\r\n\nBytes kept.", "# Two\n\nWhy two.\n"
    other = _notes(root, THREE)
    if case != "none":
        _notes(root, ONE).write_bytes(one.encode("utf-8"))
    if group:
        _notes(root, TWO, two)
    if case == "existing":
        sdlc._reports_dir(tree)
        (tree / IN_TREE).write_text("# Already here\n", encoding="utf-8", newline="\n")
    if case == "none":
        code, out = _take(tree, capsys)
        assert code == 0 and out["refusals"] == [], out
        assert (out["notes"], out["path"]) == ([], None)
        assert not (tree / ".sdlc" / "reports").exists() and other.is_file()
        return
    want = {"one": one, "existing": f"# Already here\n\n{one}"}.get(case, f"{one}\n\n{two}")
    if case == "stopped":

        def stop(home, ids):
            raise KeyboardInterrupt

        with monkeypatch.context() as m:
            m.setattr(sdlc, "remove_filed_notes", stop)
            with pytest.raises(KeyboardInterrupt):
                sdlc.cmd_take_notes(root, "001")
        assert _held_notes(tree) == want and sorted(_filed(root)) == [ONE, TWO, THREE]
    code, out = _take(root, capsys)
    assert code == 0 and out["refusals"] == [], out
    assert out["change"] == "001-x" and out["notes"] == ([ONE, TWO] if group else [ONE])
    assert Path(out["path"]).resolve() == (tree / IN_TREE).resolve()
    assert _held_notes(tree) == want and list(_filed(root)) == [THREE], "another seed's stay"
    code, out = _take(root, capsys)
    assert code == 0 and out["notes"] == [] and _held_notes(tree) == want
    assert _status(tree) == "" == _status(root)


def test_take_notes_refuses_and_is_never_preapproved(tmp_path: Path, capsys) -> None:
    """R7: an id naming no one open change, a dropped or shipped one, and a target git doesn't
    ignore move nothing; and it writes, so no rule allows it without a prompt. An `idea:` that
    isn't a register id is never made into a path."""
    root = _repo(tmp_path, _idea(ONE, "One"))
    tree, folder = _opened(root, f"[{ONE}, ../../../stray]")
    (root / "stray.md").write_text("not notes\n", encoding="utf-8", newline="\n")
    _notes(root, ONE)
    kept = _filed(root)
    intent = folder / "intent.md"
    text = intent.read_text(encoding="utf-8")
    code, out = _take(root, capsys, "009")
    assert code == 1 and "no single" in out["refusals"][0], out
    for stage in ("dropped", "shipped"):
        intent.write_text(text.replace("stage: build", f"stage: {stage}"), "utf-8", newline="\n")
        code, out = _take(root, capsys)
        assert code == 1 and stage in out["refusals"][0], out
    intent.write_text(text, encoding="utf-8", newline="\n")
    (tree / ".sdlc" / "reports").mkdir()
    ignore = tree / ".sdlc" / "reports" / ".gitignore"
    ignore.write_text("# kept\n", encoding="utf-8", newline="\n")
    code, out = _take(root, capsys)
    assert code == 1 and "ignore" in out["refusals"][0], out
    assert _filed(root) == kept and not (tree / IN_TREE).exists()
    ignore.write_text("*\n", encoding="utf-8", newline="\n")
    code, out = _take(root, capsys)
    assert code == 0 and out["notes"] == [ONE] and (root / "stray.md").is_file(), out
    assert "take-notes" in sdlc.COMMANDS and "take-notes" not in sdlc.READ_ONLY
    assert not any("take-notes" in rule for rule in sdlc.ALLOW_RULES)


def _drop(root: Path, capsys, check: bool = False) -> tuple[int, dict]:
    code = sdlc.cmd_drop(root, "001", check)
    return code, json.loads(capsys.readouterr().out)


def test_a_drop_puts_the_notes_back(tmp_path: Path, capsys, monkeypatch) -> None:
    """R8: each seed the change names that the register still holds gets the change's whole notes
    at its filed path, after any there, before the stamp; `--check` says so and writes nothing, a
    failed write stamps nothing, and a rerun changes no text."""
    root = _repo(tmp_path, _idea(ONE, "One"), _bug(TWO, "Two"))
    tree, folder = _opened(root, f"[{ONE}, {THREE}]", f"[{TWO}]")
    whole = "# One\n\nWhy one.\n\n# Two\n\nWhy two.\n"
    sdlc._reports_dir(tree)
    (tree / IN_TREE).write_text(whole, encoding="utf-8", newline="\n")
    intent = folder / "intent.md"
    unstamped = intent.read_text(encoding="utf-8")
    code, out = _drop(root, capsys, check=True)
    assert code == 1 and out["notes"] == [ONE, TWO], "said before the reason is written too"
    unstamped += "\n## Dropped\n\nAnother change covers it.\n"
    intent.write_text(unstamped, encoding="utf-8", newline="\n")
    code, out = _drop(root, capsys, check=True)
    assert code == 0 and out["notes"] == [ONE, TWO] and not (root / FILED).exists(), out

    head = _git(tree, "rev-parse", "HEAD")
    real = sdlc.write_notes

    def full(path, text):
        if path.stem == TWO:
            raise OSError("no space left")
        real(path, text)

    with monkeypatch.context() as m:
        m.setattr(sdlc, "write_notes", full)
        code, out = _drop(root, capsys)
    assert code == 1 and "no space left" in out["refusals"][0] and out["done"] == [], out
    assert intent.read_text(encoding="utf-8") == unstamped
    assert _git(tree, "rev-parse", "HEAD") == head

    _notes(root, TWO, "# Said since\n")
    for _ in range(2):
        code, out = _drop(root, capsys)
        assert code == 0 and out["notes"] == [ONE, TWO], out
        assert _filed(root) == {ONE: whole, TWO: f"# Said since\n\n{whole}"}
    assert "stage: dropped" in intent.read_text(encoding="utf-8")
    assert _status(root) == "" and ".sdlc/reports" not in _git(tree, "show", "--name-only")


def test_a_drop_with_no_notes_says_none(tmp_path: Path, capsys) -> None:
    """R8: a change with no notes drops as it did, making no folder."""
    root = _repo(tmp_path, _idea(ONE, "One"))
    _, folder = _opened(root, ONE)
    intent = folder / "intent.md"
    text = intent.read_text(encoding="utf-8") + "\n## Dropped\n\nNo need.\n"
    intent.write_text(text, encoding="utf-8", newline="\n")
    code, out = _drop(root, capsys)
    assert code == 0 and out["notes"] == [] and not (root / ".sdlc" / "reports").exists(), out


# ---------------------------------------------------------------- bugs on the issue register (590)


def _github_bugs(tmp_path: Path, day: str = "2026-11-02") -> None:
    """The fake GitHub: a bug retired `wontfix` and an idea retired `declined` on `day`, and
    triage's verdicts `resolved` and `wontfix` the day after, all by a member."""
    import issue_history as h

    rg = sdlc.register_github
    bug = _bug(f"{day}-1", "Drafts vanish")
    idea = f"## [{day}-2] [idea] Name drafts\n\nWhy.\n"
    after = f"{day[:-2]}{int(day[-2:]) + 1:02d}"
    h.seed(tmp_path, [
        h.issue(1, "Drafts vanish", ["sdlc:retired"], [h.mark(
            1, 1, rg.retired_comment(f"{day}-1", bug, "→ retired: wontfix"), h.at(day),
            h.at(day, 11))]),
        h.issue(2, "Name drafts", ["sdlc:retired"], [h.mark(
            2, 2, rg.retired_comment(f"{day}-2", idea, "→ retired: declined"), h.at(day),
            h.at(day, 11))]),
        h.issue(3, "A report", ["triaged"], [
            h.mark(3, 3, rg.verdict_comment("resolved", "#1", ""), h.at(after)),
            h.mark(3, 4, rg.verdict_comment("wontfix", "-", "No."), h.at(after, 11))]),
    ])  # fmt: skip


def test_bugs_on_issues_come_from_the_issues(tmp_path: Path, gh) -> None:
    """590 R6: on issues, where no commit ever held the register, the bugs retired by reason, the
    verdicts and the reported bugs are read from the issues' marks."""
    import issue_history as h

    root = h.repo(tmp_path)
    _github_bugs(tmp_path)
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 11, 24))
    assert _git(root, "log", "--format=%H", "--", ".sdlc/work/inbox.md") == ""
    bugs = out["bugs"]
    assert bugs["retired"] == {"wontfix": 1}
    assert bugs["triaged"] == {"resolved": 1, "wontfix": 1}
    assert bugs["reported"] == {"high": 1}


def test_a_switched_window_sums_both_spans(tmp_path: Path, gh) -> None:
    """590 R6: a window that moved the register adds git's trailers before the move to GitHub's
    marks after it; a mark made before the move counts for nothing."""
    import issue_history as h

    root = h.repo(tmp_path, h.ON_FILE, "2026-10-20")
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(
        "# Inbox\n\n" + _bug("2026-10-20-1", "Titles vanish"), encoding="utf-8"
    )
    h.git(root, "add", "-A")
    h.git(root, "commit", "-q", "-m", "File 2026-10-20-1", when="2026-10-20")
    _inbox(root)
    h.git(root, "add", "-A")
    trailers = ("Sdlc-Retired: 2026-10-20-1 severity=high reported=2026-10-20 reason=duplicate\n"
                "Sdlc-Triaged: #9 verdict=resolved ref=-")  # fmt: skip
    h.git(root, "commit", "-q", "-m", "Retire 2026-10-20-1; Triage #9", "-m", trailers,
          when="2026-10-21")  # fmt: skip
    _github_bugs(tmp_path, "2026-10-22")
    h.configure(root, h.ON_ISSUES, "2026-10-25", "Move the register to GitHub issues")
    state = json.loads((tmp_path / "gh.json").read_text(encoding="utf-8"))
    verdict = sdlc.register_github.verdict_comment
    later = [h.mark(4, 5, verdict("wontfix", "-", "No."), h.at("2026-10-26")),
             # Made before the move and edited after it: the edit is no verdict.
             h.mark(4, 6, verdict("duplicate", "#1", ""), h.at("2026-10-23"),
                    h.at("2026-10-27"))]  # fmt: skip
    state["issues"].append(h.issue(4, "Another report", ["triaged"], later))
    (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 11, 24))
    bugs = out["bugs"]
    assert bugs["retired"] == {"duplicate": 1}, "GitHub's retirements came before the move"
    assert bugs["triaged"] == {"resolved": 1, "wontfix": 1}
    assert bugs["reported"] == {"high": 1}


def test_an_escaped_bug_s_text_on_issues_names_its_finding(tmp_path: Path, gh) -> None:
    """590 R8: a bug fixed by a change that closed on issues has its text from GitHub's marks,
    the comment close retired, never a register file no commit holds: the finding it cites is
    named, never null."""
    import issue_history as h

    root = h.repo(tmp_path)
    bug = _bug("2026-11-10-1", "Two drafts", extra="F1 of 001 flagged it.\n")
    h.seed(tmp_path, [h.issue(12, "Two drafts", ["sdlc:retired"], [h.mark(
        12, 1, sdlc.register_github.retired_comment("2026-11-10-1", bug, "→ taken in #13"),
        h.at("2026-11-10"), h.at("2026-11-12"))])])  # fmt: skip
    _reviewed(root, "001-start", "src/drafts.py", FINDINGS, TRAILER)
    folder = root / ".sdlc" / "work" / "002-fix-drafts"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(INTENT.format(id="002", slug="fix-drafts"), encoding="utf-8")
    (root / "src" / "drafts.py").write_text("fixed\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Fix drafts")
    _git(root, "rm", "-rq", ".sdlc/work/002-fix-drafts")
    fixes = (
        "Sdlc-Fixes: 2026-11-10-1 severity=high reported=2026-11-10 introduced_by=001-start "
        "paths=src/drafts.py"
    )
    _git(root, "commit", "-q", "-m", "Close 002-fix-drafts", "-m", fixes)
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 11, 25))["bugs"]
    (escape,) = out["escapes"]
    assert {f["id"]: f["names"] for f in escape["review"]["findings"]} == {
        "F1": True, "F2": False,
    }  # fmt: skip


def test_an_unreadable_github_is_said_never_zeroed(tmp_path: Path, gh, monkeypatch) -> None:
    """590 R18: with GitHub unreadable, every figure that needed it is null, never 0 or {}: the
    bugs' and the register's counts, the last retrospective's seeds and an escape's `names`; the
    register's `unmeasured` gives each its reason, and the report prints it where the figure
    would be."""
    import issue_history as h

    root = h.repo(tmp_path)
    h.git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective 2026-11-05",
          "-m", "Sdlc-Seeds: 2026-11-05-1", when="2026-11-05")  # fmt: skip
    h.seed(tmp_path, [])
    _reviewed(root, "001-start", "src/drafts.py", FINDINGS, TRAILER)
    fixes = (
        "Sdlc-Fixes: 2026-11-10-1 severity=high reported=2026-11-10 introduced_by=001-start "
        "paths=src/drafts.py"
    )
    _git(root, "commit", "-q", "--allow-empty", "-m", "Close 002-fix-drafts", "-m", fixes)
    monkeypatch.setenv("FAKE_GH_FAIL", "all")
    cfg, day = sdlc.load_config(root)[0], date(2026, 11, 25)
    out = sdlc.retro.retro(root, cfg, day)
    bugs, register = out["bugs"], out["register"]
    assert (bugs["reported"], bugs["retired"], bugs["triaged"]) == (None, None, None)
    assert (register["filed"], register["retired"]) == (None, None)
    why = register["unmeasured"]["bugs.reported"]
    assert why and register["unmeasured"] == dict.fromkeys(sdlc.retro.REGISTER_FIGURES, why)
    assert out["follow_through"]["seeds"] is None and out["follow_through"]["missing"]
    (escape,) = bugs["escapes"]
    assert {f["names"] for f in escape["review"]["findings"]} == {None}
    assert out["process"]["escapes"]["reported"] is None
    report = sdlc.retro.retro_report(root, cfg, day)
    assert f"| unmeasured: {why} |" in report, "the escapes table's Reported cell"
    assert f"couldn't be read: unmeasured: {why}." in report, "the window's register sentence"


# ---------------------------------------------------------- a fixed bug's details on issues (771)

UNKNOWN_FIX = (
    "Sdlc-Fixes: 2026-11-10-1 severity=unknown reported=unknown introduced_by=unknown paths=unknown"
)


def _fixed_unknown(tmp_path: Path, config: str | None = None) -> Path:
    """A repo whose `002-fix-drafts` closed recording its bug's details `unknown`, as close did
    on issues before 771, and whose fake GitHub holds the bug's entry, retired on its closed issue
    by the close, tied to `001-start`, the change it names."""
    import issue_history as h

    root = h.repo(tmp_path, config or h.ON_ISSUES)
    bug = _bug("2026-11-10-1", "Two drafts",
               extra="Introduced by: 001-start\nPaths: src/drafts.py\n")  # fmt: skip
    h.seed(tmp_path, [h.issue(12, "Two drafts", ["sdlc:retired"], [h.mark(
        12, 1, sdlc.register_github.retired_comment("2026-11-10-1", bug, "→ taken in #13"),
        h.at("2026-11-10"), h.at("2026-11-12"))], state="CLOSED", reason="completed")])  # fmt: skip
    _reviewed(root, "001-start", "src/drafts.py", FINDINGS, TRAILER)
    _git(root, "commit", "-q", "--allow-empty", "-m", "Close 002-fix-drafts", "-m", UNKNOWN_FIX)
    return root


def test_a_past_unknown_fix_is_filled_from_its_entry_on_github(tmp_path: Path, gh) -> None:
    """771: a `Close` commit that recorded its bug `unknown` is read with the bug's severity,
    report date and origin from its entry on GitHub, in the bugs' figures, the escapes and their
    rate, and the declared rework; nothing is left unknown."""
    root = _fixed_unknown(tmp_path)
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 11, 25))
    bugs = out["bugs"]
    assert bugs["fixed"] == {"high": 1}
    assert bugs["reported"] == {"high": 1}
    assert bugs["days_to_fix"]["median"] is not None
    assert [e["change"] for e in bugs["escapes"]] == ["001-start"] and bugs["unattributed"] == 0
    assert bugs["escapes"][0]["escaped"][0]["paths"] == ["src/drafts.py"]
    assert bugs["rate"]["window"]["escapes"] == 1
    assert out["process"]["rework"]["links"] == 1, "002 reworks 001 through the bug"
    assert bugs["unknown_details"] == {"count": 0, "why": None}


def test_the_rework_by_version_reads_a_past_unknown_fix_filled(
    tmp_path: Path, gh, monkeypatch
) -> None:
    """778 (nit 2026-12-31-27): the rework links by version count a fix recorded `unknown` by
    its origin on GitHub, filled over all history before `rework_splits()`: `001-start` closed
    with 1.9.0, its fix eleven days later, and the retrospective more than 28 days after."""
    import issue_history as h

    root = h.repo(tmp_path, h.ON_ISSUES)
    bug = _bug("2026-11-10-1", "Two drafts",
               extra="Introduced by: 001-start\nPaths: src/drafts.py\n")  # fmt: skip
    h.seed(tmp_path, [h.issue(12, "Two drafts", ["sdlc:retired"], [h.mark(
        12, 1, sdlc.register_github.retired_comment("2026-11-10-1", bug, "→ taken in #13"),
        h.at("2026-11-10"), h.at("2026-11-12"))], state="CLOSED", reason="completed")])  # fmt: skip
    _closed_on(root, "001-start", "2026-11-01", monkeypatch, "1.9.0")
    monkeypatch.setenv("GIT_COMMITTER_DATE", "2026-11-12T12:00:00")
    _git(root, "commit", "-q", "--allow-empty", "-m", "Close 002-fix-drafts", "-m", UNKNOWN_FIX)
    monkeypatch.delenv("GIT_COMMITTER_DATE")
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 12, 15))
    shown = out["process"]["rework"]["by_version"]["shown"]
    assert [(r["version"], r["links"]) for r in shown] == [("1.9.0", 1)], shown


def test_a_fix_github_can_t_fill_is_counted_and_said(tmp_path: Path, gh, monkeypatch) -> None:
    """771: with GitHub unreadable, a fix recorded `unknown` stays so, and the bugs say how many
    and why, and the report names the figures it leaves as lower bounds."""
    root = _fixed_unknown(tmp_path)
    monkeypatch.setenv("FAKE_GH_FAIL", "all")
    cfg, day = sdlc.load_config(root)[0], date(2026, 11, 25)
    bugs = sdlc.retro.retro(root, cfg, day)["bugs"]
    assert bugs["fixed"] == {"unknown": 1}
    seen = bugs["unknown_details"]
    assert seen["count"] == 1 and "boom" in seen["why"], seen
    report = sdlc.retro.retro_report(root, cfg, day)
    assert "1 fixed bug has unknown details" in report, report
    assert seen["why"] in report


def test_a_file_register_s_unknown_fix_asks_github_nothing(tmp_path: Path, gh) -> None:
    """771: with the register in a file, a fix recorded `unknown` is read as recorded, and the
    retrospective asks GitHub nothing for it."""
    import issue_history as h

    root = _fixed_unknown(tmp_path, h.ON_FILE)
    bugs = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 11, 25))["bugs"]
    assert bugs["fixed"] == {"unknown": 1} and "unknown_details" not in bugs
    calls = json.loads((tmp_path / "gh.json").read_text(encoding="utf-8"))["calls"]
    assert not [c for c in calls if c[:2] == ["issue", "list"]], calls
