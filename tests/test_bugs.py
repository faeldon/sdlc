"""Bugs: `[bug]` entries in work/inbox.md, weighed by the process doc's severity words. `bugs` lists
them and names the change that last touched a path, `vet` audits them, `status` puts them first,
and `inbox-commit` records what /sdlc:bug or /sdlc:idea wrote, on main, from the main checkout or
for the entries a change's worktree names."""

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


def test_inbox_commit_files_a_new_bug(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path, _bug("2026-10-01-1", "One"))
    _inbox(root, _bug("2026-10-01-1", "One"), _bug("2026-10-02-1", "Two"))
    code, out = _commit(root, capsys)
    assert code == 0, out
    assert _git(root, "log", "-1", "--format=%s") == "File 2026-10-02-1"
    assert _git(root, "status", "--short") == ""


def test_inbox_commit_updates_a_retagged_entry(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path, _bug("2026-10-01-1", "One"))
    _inbox(root, "## [2026-10-01-1] [seed] One\n\nIt's a request after all.\n\n")
    assert _commit(root, capsys)[0] == 0
    assert _git(root, "log", "-1", "--format=%s") == "Update 2026-10-01-1"


def test_inbox_commit_retires_with_a_reason_and_a_trailer(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path, _bug("2026-10-01-1", "One"), _bug("2026-10-02-1", "Two", "low"))
    _inbox(root, _bug("2026-10-01-1", "One"))
    code, out = _commit(root, capsys)
    assert code == 1 and out["refusals"] == [
        "2026-10-02-1 is removed with no reason: give --reason 2026-10-02-1=<word>"
    ]
    code, out = _commit(root, capsys, "2026-10-02-1=duplicate")
    assert code == 0, out
    body = _git(root, "log", "-1", "--format=%B")
    assert body.startswith("Retire 2026-10-02-1")
    assert "Sdlc-Retired: 2026-10-02-1 severity=low reported=2026-10-02 reason=duplicate" in body


def test_inbox_commit_retires_an_entry_another_waits_on(tmp_path: Path, capsys) -> None:
    """Bug 2026-11-17-17: an `After:` naming the retired entry reads as its title before and as
    its id after, but the waiting entry's own lines never changed, so it is no `Update`; an edit
    to its `After:` line still is one."""
    waits = "## [2026-10-02-1] [idea] Two\n\nWhat it's for.\n\nAfter: 2026-10-01-1\n\n"
    root = _repo(tmp_path, _idea("2026-10-01-1", "One"), waits)
    _inbox(root, waits)
    code, out = _commit(root, capsys, "2026-10-01-1=declined")
    assert code == 0, out
    assert _git(root, "log", "-1", "--format=%s") == "Retire 2026-10-01-1"
    assert out["entries"] == [{"action": "Retire", "id": "2026-10-01-1"}]

    _inbox(root, waits.replace("After: 2026-10-01-1", "After: 2026-10-09-1"))
    code, out = _commit(root, capsys)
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


def test_inbox_commit_retires_by_the_entry_s_kind(tmp_path: Path, capsys) -> None:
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
    code, out = _commit(
        root, capsys, "2026-10-02-1=wontfix", "2026-10-03-1=declined", "2026-10-04-1=declined"
    )
    assert code == 1 and out["refusals"] == [
        "--reason 2026-10-02-1=wontfix: an idea's reason is one of duplicate|superseded|declined",
        "--reason 2026-10-03-1=declined: a nit's reason is one of duplicate|stale|wontfix",
        "2026-10-04-1 is being built: its change removes it at ship, or /sdlc:drop says why not",
    ]
    _inbox(
        root,
        _bug("2026-10-01-1", "One"),
        _idea("2026-10-03-1", "Three", "nit"),
        _idea("2026-10-04-1", "Four", "building"),
    )
    code, out = _commit(root, capsys, "2026-10-02-1=superseded")
    assert code == 0, out
    body = _git(root, "log", "-1", "--format=%B")
    assert body.startswith("Retire 2026-10-02-1")
    assert "Reason 2026-10-02-1: superseded" in body and "Sdlc-Retired:" not in body
    _inbox(root, _idea("2026-10-03-1", "Three", "nit"), _idea("2026-10-04-1", "Four", "building"))
    code, out = _commit(root, capsys, "2026-10-01-1=superseded")
    assert code == 1 and out["refusals"] == [
        "--reason 2026-10-01-1=superseded: a bug's reason is one of "
        "duplicate|not-a-bug|wontfix|cant-reproduce"
    ]
    _inbox(root, _bug("2026-10-01-1", "One"), _idea("2026-10-04-1", "Four", "building"))
    code, out = _commit(root, capsys, "2026-10-03-1=stale")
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


def test_inbox_commit_never_retires_a_nit_an_open_change_takes_in(tmp_path: Path, capsys) -> None:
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
    code, out = _commit(root, capsys, *reasons)
    assert code == 1 and out["refusals"] == [
        "2026-10-01-1 is taken in by 001-keep-drafts: its change retires it at ship",
        "2026-10-02-1 is taken in by 002-trim-logs: its change retires it at ship",
    ]
    _inbox(root, nits[0], nits[1])
    code, out = _commit(root, capsys, *reasons[2:])
    assert code == 0, out
    assert _git(root, "log", "-1", "--format=%s") == "Retire 2026-10-03-1, 2026-10-04-1"


def test_inbox_commit_never_retires_what_an_open_change_builds_or_fixes(
    tmp_path: Path, capsys
) -> None:
    """Nothing tags a taken entry, so main's register still reads `[idea]`: an open change's
    `idea:` and `fixes:` lines are what say an entry is taken. Ids given from the
    main checkout are refused, since it records the whole register."""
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
    code, out = _commit(root, capsys, "2026-10-01-1=declined", "2026-10-02-1=wontfix")
    assert code == 1 and out["refusals"] == [
        "2026-10-01-1 is being built by 001-keep-drafts: its change removes it at ship, "
        "or /sdlc:drop says why not",
        "2026-10-02-1 is being built by 001-keep-drafts: its change removes it at ship, "
        "or /sdlc:drop says why not",
    ]
    code = sdlc.cmd_inbox_commit(root, ["2026-10-01-1"], ["2026-10-01-1=declined"])
    out = json.loads(capsys.readouterr().out)
    assert code == 1
    assert out["refusals"][0] == (
        "from the main checkout it records the whole register: name no entries"
    )


def test_inbox_commit_never_retires_a_seed_named_second_on_an_open_change(
    tmp_path: Path, capsys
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
    code, out = _commit(root, capsys, "2026-10-02-1=declined")
    assert code == 1 and out["refusals"] == [
        "2026-10-02-1 is being built by 001-keep-drafts: its change removes it at ship, "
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


def _file(tree: Path, capsys, *ids: str, reasons: tuple[str, ...] = ()) -> tuple[int, dict]:
    code = sdlc.cmd_inbox_commit(tree, list(ids), list(reasons))
    return code, json.loads(capsys.readouterr().out)


def test_a_worktree_files_the_entries_it_names_on_main(tmp_path: Path, capsys) -> None:
    """A new idea from a change's worktree lands on main alone; the worktree's own edits stay, and
    the filed entry leaves its diff until it comes up to date."""
    root = _repo(tmp_path, _idea("2026-10-01-1", "One"), _bug("2026-10-02-1", "Two"))
    tree = _tree(root)
    _tree_inbox(
        tree,
        _idea("2026-10-01-1", "One", "building"),
        _bug("2026-10-02-1", "Two"),
        _idea("2026-10-05-1", "Five"),
    )
    code, out = _file(tree, capsys, "2026-10-05-1")
    assert code == 0, out
    assert _git(root, "log", "-1", "--format=%s") == "File 2026-10-05-1"
    assert _git(root, "show", "--name-only", "--format=", "HEAD") == ".sdlc/work/inbox.md"
    assert _git(root, "status", "--short") == ""
    on_main = (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
    filed = _idea("2026-10-05-1", "Five").rstrip("\n") + "\n"
    assert on_main.endswith(_bug("2026-10-02-1", "Two") + filed)
    in_tree = (tree / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
    assert "[building] One" in in_tree and "Five" not in in_tree
    _tree_inbox(tree, _idea("2026-10-01-1", "One", "building"))
    code, out = _file(tree, capsys, "2026-10-02-1", reasons=("2026-10-02-1=not-a-bug",))
    assert code == 0, out
    assert _git(root, "log", "-1", "--format=%s") == "Retire 2026-10-02-1"
    assert "2026-10-02-1" not in (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
    assert "[bug] Two" in (tree / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")


def test_a_worktree_updates_an_entry_in_place_on_main(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path, _idea("2026-10-01-1", "One"), _idea("2026-10-02-1", "Two"))
    tree = _tree(root)
    _tree_inbox(tree, _idea("2026-10-01-1", "One, sharper"), _idea("2026-10-02-1", "Two"))
    code, out = _file(tree, capsys, "2026-10-01-1")
    assert code == 0, out
    assert _git(root, "log", "-1", "--format=%s") == "Update 2026-10-01-1"
    assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == (
        "# Inbox\n\n" + _idea("2026-10-01-1", "One, sharper") + _idea("2026-10-02-1", "Two")
    )
    assert _git(tree, "status", "--short") == ""


def test_a_worktree_refuses_what_it_cant_file(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path, _idea("2026-10-01-1", "One"))
    tree = _tree(root)
    _tree_inbox(tree, _idea("2026-10-01-1", "One"), _idea("2026-10-05-1", "Five"))
    code, out = _file(tree, capsys)
    assert code == 1 and out["refusals"] == [
        "from a change's worktree, name the entries to file: inbox-commit <id>…"
    ]
    code, out = _file(tree, capsys, "2026-10-01-1")
    assert code == 1 and out["refusals"] == [
        "2026-10-01-1: this worktree's .sdlc/work/inbox.md doesn't change it"
    ]
    (root / "README.md").write_text("someone's draft\n", encoding="utf-8")
    code, out = _file(tree, capsys, "2026-10-05-1")
    assert code == 1 and out["refusals"] == [
        f"the main checkout ({root.resolve()}) has uncommitted changes: README.md"
    ]
    (root / "README.md").unlink()
    _git(root, "checkout", "-q", "-b", "elsewhere")
    code, out = _file(tree, capsys, "2026-10-05-1")
    assert code == 1 and out["refusals"] == [f"the main checkout ({root.resolve()}) isn't on main"]
    assert _git(root, "log", "--format=%s", "main") == "init"
    assert "Five" in (tree / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")


@pytest.mark.portable
def test_inbox_commit_waits_for_the_lock_claim_takes(tmp_path: Path) -> None:
    """Two sessions filing at once: the second waits until the first lets go."""
    root = _repo(tmp_path, _idea("2026-10-01-1", "One"))
    tree = _tree(root)
    _tree_inbox(tree, _idea("2026-10-01-1", "One"), _idea("2026-10-05-1", "Five"))
    done = threading.Event()
    with sdlc.closing._main_lock(root):
        worker = threading.Thread(
            target=lambda: (sdlc.cmd_inbox_commit(tree, ["2026-10-05-1"]), done.set())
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
    register = (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
    plan = sdlc.closing.register_plan(
        register, (folder / "intent.md").read_text("utf-8"), sdlc.held_entries("")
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
                    w: {"escapes": 0, "changes": 0, "rate": None}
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
                "older": 0,
                "unplaced": 0,
            },  # fmt: skip
            "previous": None,
            "trend": "unknown",
            "by_close": {"window": {"escapes": 0, "changes": 0, "rate": None}, "previous": None},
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
    new = ("by_way", "by_hand", "by_approval", "older", "unplaced")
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
    }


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
        "changes), 0.2 the window before (1 over 5)."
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
    plan = sdlc.closing.register_plan(register, intent, sdlc.held_entries(""))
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
    register = (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
    plan = sdlc.closing.register_plan(register, text, sdlc.held_entries(""))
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
