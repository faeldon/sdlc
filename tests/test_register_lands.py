"""134: the register never rides a change's branch. Ship and a landing hold what they file and
retire in the change's `entries.md`; close lands it in the `Close` commit, under the lock
`inbox-commit` takes. Each test builds a real repo and runs the real ship and close."""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import intents
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load("sdlc_register_lands", ROOT / "scripts" / "sdlc.py")

REGISTER = (
    "# Inbox\n\n> The register.\n\n"
    "## [2026-10-01-1] [idea] Keep drafts\n\nThe first.\n\n"
    "## [2026-10-01-2] [idea] Reopen drafts\n\nThe one A takes.\n\n"
    "## [2026-10-01-3] [idea] Share drafts\n\nThe one B takes.\n\n"
    "## [2026-10-01-4] [nit] Terse wording\n\nSay more.\n"
)
INBOX = ".sdlc/work/inbox.md"


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t", *args],
        capture_output=True,
        encoding="utf-8",
        check=True,
    )
    return out.stdout.strip()


def _repo(tmp_path: Path, register: str = REGISTER) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / INBOX).write_text(register, encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "config", "user.name", "t")
    _git(root, "config", "user.email", "t@t")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _open(root: Path, slug: str, idea: str = "", extra: str = "") -> tuple[Path, Path]:
    """A change opened in its worktree, its impact set and its `idea:` naming `idea`."""
    assert sdlc.cmd_new(root, slug, 1, None, worktree=True) == 0
    branch = next(b for _, b in sdlc.worktrees(root) if b.endswith(f"-{slug}"))
    tree = root / ".claude" / "worktrees" / branch
    folder = tree / ".sdlc" / "work" / branch
    intent = folder / "intent.md"
    text = intents.written(intent.read_text(encoding="utf-8")).replace(
        "impact:\n", "impact: none\n", 1
    )
    text = text.replace("idea:\n", f"idea: {idea}\n", 1) if idea else text
    intent.write_text(
        text.replace("depends_on:\n", f"depends_on:\n{extra}", 1), "utf-8", newline="\n"
    )
    return tree, folder


def _held(folder: Path, *entries: str, retire: tuple[str, ...] = ()) -> None:
    lines = [f"# {folder.name} — entries", ""]
    lines += [f"Retire {i}: taken in by {folder.name}" for i in retire]
    text = "\n".join(lines) + ("\n\n" if retire else "\n")
    (folder / sdlc.ENTRIES).write_text(text + "\n".join(entries), encoding="utf-8", newline="\n")


def _entry(entry_id: str, title: str, tag: str = "idea") -> str:
    return f"## [{entry_id}] [{tag}] {title}\n\nCarried forward.\n"


def _ship(root: Path, tree: Path, folder: Path, capsys=None) -> None:
    (tree / f"{folder.name}.txt").write_text("the change\n", encoding="utf-8", newline="\n")
    assert sdlc.cmd_ship(tree, folder.name[:3], add=[f"{folder.name}.txt"]) == 0
    _git(tree, "commit", "-q", "-m", f"ship {folder.name}")


def _close(root: Path, ident: str, capsys, check: bool = False) -> tuple[int, dict]:
    capsys.readouterr()
    code = sdlc.closing.cmd_close(root, ident, check)
    return code, json.loads(capsys.readouterr().out)


def _register(root: Path) -> str:
    return (root / INBOX).read_text(encoding="utf-8")


def test_ship_leaves_the_register_as_the_base_has_it(tmp_path) -> None:
    """R1: the change's commit names no register path, whatever it took and holds."""
    root = _repo(tmp_path)
    tree, folder = _open(root, "reopen", "2026-10-01-2")
    _held(folder, _entry("2026-10-02-1", "Page the drafts"), retire=("2026-10-01-4",))
    _ship(root, tree, folder)
    assert INBOX not in _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert _git(tree, "show", f"HEAD:{INBOX}") == REGISTER.rstrip("\n")


def test_ship_refuses_an_uncommitted_register_edit(tmp_path, capsys) -> None:
    """R11: an entry appended the old way is refused before anything is stamped."""
    root = _repo(tmp_path)
    tree, folder = _open(root, "reopen")
    (tree / INBOX).write_text(REGISTER + "\n" + _entry("2026-10-02-1", "Old way"), "utf-8")
    before = (folder / "intent.md").read_text(encoding="utf-8")
    capsys.readouterr()
    assert sdlc.cmd_ship(tree, folder.name[:3]) == 1
    err = capsys.readouterr().err
    assert "never edits the register" in err and sdlc.ENTRIES in err and "/sdlc:idea" in err
    assert (folder / "intent.md").read_text(encoding="utf-8") == before


def test_close_files_and_retires_in_the_close_commit(tmp_path, capsys, monkeypatch) -> None:
    """R4: the seed `idea:` names, the bug `fixes:` names and the retired nit leave, the held
    entries arrive, all in the one `Close` commit, whose parent is the change's commit."""
    register = REGISTER + "\n## [2026-10-01-5] [bug] Drafts vanish\n\nThey do.\n\nSeverity: low\n"
    root = _repo(tmp_path, register)
    tree, folder = _open(root, "reopen", "2026-10-01-2", "fixes: [2026-10-01-5]\n")
    _held(folder, _entry("2026-10-02-1", "Page the drafts"), retire=("2026-10-01-4",))
    _ship(root, tree, folder)
    tip = _git(tree, "rev-parse", "HEAD")
    monkeypatch.chdir(root)
    code, out = _close(root, "001", capsys, check=True)
    assert code == 0, out
    assert out["register"] == {
        "file": ["2026-10-02-1"],
        "retire": ["2026-10-01-2", "2026-10-01-5", "2026-10-01-4"],
        "gone": [],
    }
    code, out = _close(root, "001", capsys)
    assert code == 0, out
    assert _git(root, "rev-parse", "main~1") == tip, "the Close commit's parent is the change"
    assert _git(root, "log", "-1", "--format=%s", "main") == f"Close {folder.name}"
    names = _git(root, "show", "--name-only", "--format=", "main").splitlines()
    assert INBOX in names
    assert _git(root, "status", "--porcelain") == ""
    text = _register(root)
    assert "2026-10-01-2" not in text and "2026-10-01-5" not in text and "2026-10-01-4" not in text
    assert text.endswith("The one B takes.\n\n" + _entry("2026-10-02-1", "Page the drafts"))
    assert "Sdlc-Fixes: 2026-10-01-5 severity=low" in _git(root, "log", "-1", "--format=%B")


MINE = _entry("2026-10-01-1", "Someone else's")
NAMES_IT = _entry("2026-10-02-1", "Page the drafts").replace(
    "Carried forward.", "Follows 2026-10-01-1."
)


def _closed_on_a_taken_id(tmp_path, capsys, monkeypatch) -> tuple[Path, Path, dict]:
    """A change holding an id the base's register gives another entry, closed locally while
    another session's entry waits uncommitted in the main checkout: the repo, the change's
    folder and close's report."""
    root = _repo(tmp_path)
    tree, folder = _open(root, "reopen")
    _held(folder, MINE, NAMES_IT)
    _ship(root, tree, folder)
    _another_session_writes(monkeypatch, lambda b: b + b"\n" + LATE.encode("utf-8"))
    monkeypatch.chdir(root)
    code, out = _close(root, "001", capsys, check=True)
    assert code == 0 and out["renumbered"] == {"2026-10-01-1": "2026-10-01-5"}, out
    assert out["renumbered_note"] == sdlc.closing.RENUMBERED_NOTE
    code, out = _close(root, "001", capsys)
    assert code == 0 and "register_left" not in out, out
    return root, folder, out


def test_a_local_close_on_the_file_register_renames_a_taken_id(
    tmp_path, capsys, monkeypatch
) -> None:
    """739 R2: the `Close` commit's register files the held entry under the day's next free id,
    its other entry's mention following, the working copy beside it gets the same id, and the
    report names both."""
    root, folder, out = _closed_on_a_taken_id(tmp_path, capsys, monkeypatch)
    assert out["renumbered"] == {"2026-10-01-1": "2026-10-01-5"} and "renumbered_note" not in out
    for text in (_git(root, "show", f"HEAD:{INBOX}"), _register(root)):
        assert "## [2026-10-01-1] [idea] Keep drafts" in text
        assert text.count("## [2026-10-01-5] [idea] Someone else's") == 1, text
        assert "Follows 2026-10-01-5." in text and "Follows 2026-10-01-1." not in text
    assert "[2026-10-03-1] [idea] Late" in _register(root), "the other session's entry kept"


def test_a_close_commit_names_a_new_id_only_when_it_is_final(tmp_path, capsys, monkeypatch) -> None:
    """739 R11: a local close's `Close` commit, made once the id is final, names it."""
    root, folder, _ = _closed_on_a_taken_id(tmp_path, capsys, monkeypatch)
    message = _git(root, "log", "-1", "--format=%B")
    assert message.startswith(f"Close {folder.name}"), message
    assert "Filed 2026-10-01-1 as 2026-10-01-5: the register had given 2026-10-01-1" in message


def test_close_refuses_a_held_file_it_cant_read(tmp_path, capsys, monkeypatch) -> None:
    root = _repo(tmp_path)
    tree, folder = _open(root, "reopen")
    (folder / sdlc.ENTRIES).write_text("# held\n\nfile this one too\n", encoding="utf-8")
    _ship(root, tree, folder)
    monkeypatch.chdir(root)
    code, out = _close(root, "001", capsys)
    assert code == 1 and any("line 3" in r for r in out["refusals"]), out
    assert out["done"] == []


def test_a_close_rerun_files_each_entry_once(tmp_path, capsys, monkeypatch) -> None:
    """R6: a close that stopped after its `Close` commit resumes without filing twice, and one
    the base caught up with word for word skips the entry."""
    root = _repo(tmp_path)
    tree, folder = _open(root, "reopen", "2026-10-01-2")
    entry = _entry("2026-10-02-1", "Page the drafts")
    _held(folder, entry)
    _ship(root, tree, folder)
    monkeypatch.chdir(root)
    real = sdlc._git_err
    calls = {"n": 0}

    def flaky(where, *args):
        if args[:2] == ("worktree", "remove") and not calls["n"]:
            calls["n"] += 1
            return "a stand-in failure"
        return real(where, *args)

    monkeypatch.setattr(sdlc, "_git_err", flaky)
    code, out = _close(root, "001", capsys)
    assert code == 1 and "remove folder" in out["done"], out
    code, out = _close(root, "001", capsys)
    assert code == 0, out
    assert _register(root).count("[2026-10-02-1]") == 1
    assert "Reopen drafts" not in _register(root)
    plan = sdlc.closing.register_plan(root, "", sdlc.held_entries(f"# t\n\n{entry}"))
    assert plan["skipped"] == ["2026-10-02-1"] and plan["file"] == []


def test_close_and_inbox_commit_keep_both_entries(tmp_path, capsys, monkeypatch) -> None:
    """R7: close writes the register under `_main_lock()`, rereading it there, so an idea written
    between close's check and its write is kept beside what close files, and (243) left
    uncommitted for its own `inbox-commit`. Since close holds the
    lock from its merge (139 R13), the idea is written before the lock, as `/sdlc:idea` writes
    the file before its `inbox-commit` waits for it (139 R15); that commit then finds nothing
    left to record, since the `Close` commit carries the entry."""
    root = _repo(tmp_path)
    tree, folder = _open(root, "reopen", "2026-10-01-2")
    _held(folder, _entry("2026-10-02-1", "Page the drafts"))
    _ship(root, tree, folder)
    monkeypatch.chdir(root)
    real = sdlc.closing._push_plan

    def write_an_idea(home, cfg, point):
        # What /sdlc:idea does in another session after close's check of the register and before
        # close takes the lock.
        (root / INBOX).write_text(_register(root) + "\n" + _entry("2026-10-03-1", "Late"), "utf-8")
        return real(home, cfg, point)

    monkeypatch.setattr(sdlc.closing, "_push_plan", write_an_idea)
    capsys.readouterr()
    code = sdlc.closing.cmd_close(root, "001")
    out = capsys.readouterr().out
    assert code == 0, out
    text = _register(root)
    assert text.count("[2026-10-03-1] [idea] Late") == 1
    assert text.count("[2026-10-02-1] [idea] Page the drafts") == 1
    assert "Reopen drafts" not in text
    # 243 R6, R7: the Close commit holds close's own edits alone; the idea is left uncommitted
    # for its own `inbox-commit`, which records it.
    assert "[2026-10-03-1]" not in _git(root, "show", f"HEAD:{INBOX}"), "not in the Close commit"
    assert sdlc.cmd_inbox_commit(root) == 0, capsys.readouterr().out
    assert _git(root, "log", "-1", "--format=%s") == "File 2026-10-03-1"
    assert _git(root, "show", f"HEAD:{INBOX}") == text.rstrip("\n")


def test_drop_refuses_while_the_change_holds_entries(tmp_path, capsys) -> None:
    """R12: a `Drop` commit keeps the base's tree, so held entries would never be filed."""
    root = _repo(tmp_path)
    tree, folder = _open(root, "reopen")
    intent = folder / "intent.md"
    intent.write_text(
        intent.read_text(encoding="utf-8") + "\n## Dropped\n\nNot needed.\n", encoding="utf-8"
    )
    _held(folder, _entry("2026-10-02-1", "Page the drafts"))
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "wip")
    capsys.readouterr()
    assert sdlc.cmd_drop(tree, folder.name[:3]) == 1
    out = json.loads(capsys.readouterr().out)
    assert any(sdlc.ENTRIES in r for r in out["refusals"]), out
    assert "stage: dropped" not in intent.read_text(encoding="utf-8")


def test_next_entry_counts_the_ids_a_change_holds(tmp_path) -> None:
    """R8: an id held on a branch, on disk or only in a commit, is never handed out again."""
    root = _repo(tmp_path)
    tree, folder = _open(root, "reopen")
    _held(folder, _entry("2026-10-01-7", "Held on disk"))
    assert sdlc.next_entry_ids(root, "2026-10-01") == ["2026-10-01-8"]
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "wip")
    _held(folder, _entry("2026-10-01-2", "Rewritten"))
    assert sdlc.next_entry_ids(root, "2026-10-01") == ["2026-10-01-8"], "the commit still counts"


def test_a_held_split_seed_records_its_issue(tmp_path) -> None:
    """R9: between ship and close, a seed split off an issue is that issue's record."""
    root = _repo(tmp_path)
    tree, folder = _open(root, "reopen")
    _held(folder, _entry("2026-10-02-1", "Split off").replace(
        "Carried forward.\n", "Split from 001-reopen: the rest.\n\nIssue: #41\n"
    ))  # fmt: skip
    found = sdlc.recorded_issues(root)
    assert found[41]["filed"] == "2026-10-02-1", found
    assert 41 not in sdlc.recorded_issues(root, committed_only=True)


def test_two_landings_and_an_idea_never_conflict_on_the_register(
    tmp_path, capsys, monkeypatch
) -> None:
    """R5, by hand: A and B start from one base, each takes a seed and carries one forward. A
    ships and closes, an idea is filed on the base, then B comes up to date and closes. Nothing
    conflicts, each new entry is there once, and neither taken seed is."""
    root = _repo(tmp_path)
    a_tree, a = _open(root, "reopen", "2026-10-01-2")
    b_tree, b = _open(root, "share", "2026-10-01-3")
    _held(a, _entry("2026-10-02-1", "Page the drafts"))
    _held(b, _entry("2026-10-02-2", "Search the drafts"))
    for tree in (a_tree, b_tree):
        (tree / ".sdlc" / "last-id").unlink()  # its own conflict, which `resolve` settles
        _ship(root, tree, tree / ".sdlc" / "work" / tree.name)
    monkeypatch.chdir(root)
    assert _close(root, "001", capsys)[0] == 0
    (root / INBOX).write_text(_register(root) + "\n" + _entry("2026-10-02-3", "Late"), "utf-8")
    capsys.readouterr()
    assert sdlc.cmd_inbox_commit(root) == 0
    capsys.readouterr()
    assert sdlc.cmd_base(b_tree, "002") == 0
    based = json.loads(capsys.readouterr().out)
    assert based["action"] == "rebased", based
    code, out = _close(root, "002", capsys)
    assert code == 0, out
    text = _register(root)
    for title in ("Page the drafts", "Search the drafts", "Late"):
        assert text.count(f"] [idea] {title}\n") == 1, (title, text)
    assert "Reopen drafts" not in text and "Share drafts" not in text
    assert "Keep drafts" in text and "Terse wording" in text


def _raw(root: Path, *args: str) -> bytes:
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=True).stdout


LATE = _entry("2026-10-03-1", "Late")


def _shipped_with_a_held_entry(tmp_path: Path) -> tuple[Path, Path, str]:
    """A shipped change taking 2026-10-01-2 and holding 2026-10-02-1, and the register text its
    `Close` commit should hold: its plan on the base's committed register."""
    root = _repo(tmp_path)
    tree, folder = _open(root, "reopen", "2026-10-01-2")
    _held(folder, _entry("2026-10-02-1", "Page the drafts"))
    _ship(root, tree, folder)
    planned = sdlc.closing._branch_register_plan(root, folder.name, "main")["text"]
    return root, folder, planned


def _another_session_writes(monkeypatch, text) -> None:
    """A stand-in for a step between the merge and `remove folder`: another session's
    `/sdlc:idea` writes the main checkout's register there, before its `inbox-commit`."""
    real = sdlc.closing.measure_change

    def measure(main, branch, cfg, *kept):
        reg = main / INBOX
        reg.write_bytes(text(reg.read_bytes()))
        return real(main, branch, cfg, *kept)

    monkeypatch.setattr(sdlc.closing, "measure_change", measure)


@pytest.mark.portable
def test_close_commits_only_its_own_register_edits(tmp_path, capsys, monkeypatch) -> None:
    """243 R6, R7 (bug 2026-12-04-11): the `Close` commit holds close's plan on `HEAD`'s
    register, byte for byte, never another session's uncommitted entry; the working copy keeps
    that entry beside close's edits, for its own `inbox-commit` to file alone."""
    root, folder, planned = _shipped_with_a_held_entry(tmp_path)
    _another_session_writes(monkeypatch, lambda b: b + b"\n" + LATE.encode("utf-8"))
    monkeypatch.chdir(root)
    code, out = _close(root, "001", capsys)
    assert code == 0 and "register_left" not in out, out
    assert _git(root, "log", "-1", "--format=%s") == f"Close {folder.name}"
    assert _raw(root, "show", f"HEAD:{INBOX}") == planned.encode("utf-8")
    text = _register(root)
    assert text.count("[2026-10-03-1] [idea] Late") == 1, "the other entry kept"
    assert text.count("[2026-10-02-1]") == 1 and "Reopen drafts" not in text, "close's edits too"
    added = [
        ln[1:] for ln in _git(root, "diff", "-U0", "HEAD", "--", INBOX).splitlines()
        if ln[:1] in "+-" and ln[:3] not in ("+++", "---")
    ]  # fmt: skip
    assert added and all(ln in LATE.splitlines() for ln in added), added
    assert sdlc.cmd_inbox_commit(root) == 0
    assert _git(root, "log", "-1", "--format=%s") == "File 2026-10-03-1"
    assert _git(root, "status", "--porcelain") == ""


@pytest.mark.parametrize("why", ["refusals", "changed"])
def test_close_leaves_a_register_it_cannot_merge_into_and_says_why(
    tmp_path, capsys, monkeypatch, why
) -> None:
    """243 R8: a working copy close's plan refuses on (it holds the held id with other text), or
    one that changed between close's read and its write, is left byte for byte, the `Close`
    commit still made, and `register_left` says why."""
    root, folder, planned = _shipped_with_a_held_entry(tmp_path)
    if why == "refusals":
        other = _entry("2026-10-02-1", "Someone else's").encode("utf-8")
        _another_session_writes(monkeypatch, lambda b: b + b"\n" + other)
    else:
        _another_session_writes(monkeypatch, lambda b: b + b"\n" + LATE.encode("utf-8"))
        real = sdlc.closing._branch_register_plan

        def racing(main, branch, at=None, kept=None, given=None):
            plan = real(main, branch, at, kept, given)
            if at is None:  # close's plan on the working copy: a third edit lands after its read
                reg = main / INBOX
                reg.write_bytes(reg.read_bytes() + b"\nThe other session, still typing.\n")
            return plan

        monkeypatch.setattr(sdlc.closing, "_branch_register_plan", racing)
    monkeypatch.chdir(root)
    capsys.readouterr()
    code = sdlc.closing.cmd_close(root, "001")
    out = json.loads(capsys.readouterr().out)
    left = (root / INBOX).read_bytes()
    assert code == 0 and out["register_left"], out
    assert _git(root, "log", "-1", "--format=%s") == f"Close {folder.name}"
    assert _raw(root, "show", f"HEAD:{INBOX}") == planned.encode("utf-8")
    assert b"Reopen drafts" in left, "close's edits never written over the other session's"
    if why == "changed":
        assert left.endswith(b"still typing.\n")


def test_a_failed_close_commit_keeps_another_sessions_register_edit(
    tmp_path, capsys, monkeypatch
) -> None:
    """243 R9: a `Close` commit git refuses leaves the main checkout as close found it: the
    folder back, nothing staged, and the working register the other session's, byte for byte."""
    root, folder, _ = _shipped_with_a_held_entry(tmp_path)
    seen: dict = {}

    def write(b: bytes) -> bytes:
        seen["text"] = b + b"\n" + LATE.encode("utf-8")
        return seen["text"]

    _another_session_writes(monkeypatch, write)
    real = subprocess.run

    def run(cmd, *a, **k):
        if list(cmd[:2]) == ["git", "-C"] and len(cmd) > 3 and cmd[3] == "commit":
            return subprocess.CompletedProcess(cmd, 1, "", "a stand-in refusal")
        return real(cmd, *a, **k)

    monkeypatch.setattr(sdlc.closing.subprocess, "run", run)
    monkeypatch.chdir(root)
    code, out = _close(root, "001", capsys)
    monkeypatch.setattr(sdlc.closing.subprocess, "run", real)
    assert code == 1 and "a stand-in refusal" in " ".join(out["refusals"]), out
    assert (root / INBOX).read_bytes() == seen["text"]
    assert _git(root, "diff", "--cached", "--name-only") == ""
    assert (root / ".sdlc" / "work" / folder.name / "intent.md").is_file()
    assert _git(root, "status", "--porcelain") == f"M {INBOX}"


@pytest.mark.parametrize("case", ["landed", "none", "stuck", "dropped"])
def test_close_removes_the_notes_of_what_it_retires(tmp_path, capsys, monkeypatch, case) -> None:
    """545 R9: notes still filed for the seed and the bug a landed change names go once the
    `Close` commit took them out of the register, another seed's never; a dropped change's stay,
    a file that won't go is a report key and never a failed close, and with none left the report
    has no key for them. The pull request's way is in `tests/test_pull_request.py`."""
    register = REGISTER + "\n## [2026-10-01-5] [bug] Drafts vanish\n\nThey do.\n\nSeverity: low\n"
    root = _repo(tmp_path, register)
    tree, folder = _open(root, "reopen", "2026-10-01-2", "fixes: [2026-10-01-5]\n")
    filed = sdlc._reports_dir(root) / "notes"
    filed.mkdir()
    ids = [] if case == "none" else ["2026-10-01-2", "2026-10-01-5"]
    for ident in [*ids, "2026-10-01-1"]:
        (filed / f"{ident}.md").write_text(f"# {ident}\n", encoding="utf-8", newline="\n")
    if case == "stuck":
        (filed / "2026-10-01-5.md").unlink()
        (filed / "2026-10-01-5.md").mkdir()
    if case == "dropped":
        intent = folder / "intent.md"
        text = intent.read_text(encoding="utf-8") + "\n## Dropped\n\nNot needed.\n"
        intent.write_text(text, encoding="utf-8", newline="\n")
        assert sdlc.cmd_drop(tree, "001") == 0
    else:
        _ship(root, tree, folder)
        early = SimpleNamespace(main=root, branch=folder.name, report={})
        sdlc.closing._step_remove_notes(early)
        assert early.report == {}, "the register still holds both entries"
    monkeypatch.chdir(root)
    code, out = _close(root, "001", capsys)
    assert code == 0 and "delete branch" in out["done"], out
    left = sorted(p.stem for p in filed.iterdir())
    if case == "dropped":
        assert left == ["2026-10-01-1", *ids] and "notes_removed" not in out
    elif case == "stuck":
        assert out.get("notes_removed") == ["2026-10-01-2"], out
        assert left == ["2026-10-01-1", ids[1]]
        assert "2026-10-01-5" in str(out.get("notes_failed")) and out["refusals"] == []
    else:
        assert left == ["2026-10-01-1"] and out.get("notes_removed", []) == ids
        assert not {"notes_removed", "notes_failed"} & set(out) or case == "landed"


# ---------------------------------------------------------------- 672 R1–R3: read once


def _reads(monkeypatch) -> list[str | None]:
    """Each `register_file.read()` from here on, by the commit it was asked for."""
    seen: list[str | None] = []
    real = sdlc.register_file.read

    def read(root, at=None):
        seen.append(at)
        return real(root, at)

    monkeypatch.setattr(sdlc.register_file, "read", read)
    return seen


@pytest.mark.parametrize("at", ["main", None])
def test_register_plan_reads_the_register_once(tmp_path, monkeypatch, at) -> None:
    """672 R1: with the file backend, one `register_plan()` reads the register once, at a commit
    and in the working copy, and plans what `plan()` planned on the same register."""
    root = _repo(tmp_path)
    intent = "---\nid: 001\nidea: 2026-10-01-2\nfixes: [2026-10-01-4]\n---\n"
    held = sdlc.held_entries(f"# t\n\n{_entry('2026-10-02-1', 'Page the drafts')}")
    edits = sdlc.register_edits(
        retire=dict.fromkeys(["2026-10-01-2", "2026-10-01-4"]), file=held["ids"],
        chunks=held["chunks"],
    )  # fmt: skip
    expected = sdlc.register_file.plan(root, edits, at, landing=True)
    seen = _reads(monkeypatch)
    plan = sdlc.closing.register_plan(root, intent, held, at)
    assert seen == [at], seen
    for key in ("file", "gone", "skipped", "clash", "before", "after", "path", "was", "text"):
        assert plan[key] == expected[key], key
    assert plan["retired_ids"] == expected["retire"] == ["2026-10-01-2", "2026-10-01-4"]


def test_another_backend_is_still_read_then_planned(tmp_path, monkeypatch) -> None:
    """672 R2: a backend other than the file's is reached as before, `read` then `plan`."""
    root = _repo(tmp_path)
    kept = _Kept()
    monkeypatch.setattr(sdlc, "register_of", lambda where: kept)
    sdlc.closing.register_plan(root, "", sdlc.held_entries(""), "main")
    assert kept.calls == ["read", "plan"]


@pytest.mark.parametrize("clash", [False, True])
def test_pr_register_plans_once_with_no_clash(tmp_path, capsys, monkeypatch, clash) -> None:
    """672 R3, 739 R8: each of close's four callers plans once when no held entry is renamed,
    with no id asked for, and `_pr_register()` plans again only after renaming one, returning what
    the plan on the renamed entries returns."""
    root = _repo(tmp_path)
    tree, folder = _open(root, "reopen", "2026-10-01-2")
    held_id = "2026-10-01-1" if clash else "2026-10-02-1"
    _held(folder, _entry(held_id, "Page the drafts"))
    _ship(root, tree, folder)
    at = _git(root, "rev-parse", "main")
    c = SimpleNamespace(main=root, branch=folder.name)
    calls: list[tuple[str, dict]] = []
    real = sdlc.closing.register_plan

    def spy(main, intent, held, when=None):
        # Who asked `_branch_register_plan()` (two frames up) for this plan.
        calls.append((sys._getframe(2).f_code.co_name, held))
        return real(main, intent, held, when)

    def refused(*a, **k):
        raise AssertionError("an id was asked for with no clash")

    monkeypatch.setattr(sdlc.closing, "register_plan", spy)
    if not clash:
        monkeypatch.setattr(sdlc, "next_entry_ids", refused)
    plan = sdlc.land_change._pr_register(c, at)
    assert len(calls) == (2 if clash else 1), calls
    assert bool(plan["renumbered"]) == clash, plan["renumbered"]
    intent = _git(tree, "show", "HEAD:" + _rel(folder, "intent.md"))
    monkeypatch.setattr(sdlc.closing, "register_plan", real)
    expected = real(root, intent, calls[-1][1], at)
    assert {k: v for k, v in plan.items() if k not in ("renumbered", "fresh")} == expected
    assert plan["clash"] == [] and plan["refusals"] == []
    if clash:
        return
    calls.clear()
    monkeypatch.setattr(sdlc.closing, "register_plan", spy)
    monkeypatch.chdir(root)
    assert _close(root, "001", capsys, check=True)[0] == 0
    assert _close(root, "001", capsys)[0] == 0
    assert [who for who, _ in calls] == [
        "_close_refusals", "_close_refusals", "_close_commit", "_register_beside"
    ], calls  # fmt: skip


def _rel(folder: Path, name: str) -> str:
    return f".sdlc/work/{folder.name}/{name}"


# ---------------------------------------------------------------- 553 R13: another backend

KEPT = ".sdlc/work/register.json"


class _Kept:
    """A stand-in backend of `register_of()`'s four calls: the entries as JSON, each one's text by
    its id, in a path of its own. `calls` notes who reached it."""

    def __init__(self) -> None:
        self.calls: list[str] = []

    def _held(self, root: Path, at: str | None) -> dict[str, str] | None:
        if at is None:
            path = root / KEPT
            return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None
        text = sdlc._git(root, "show", f"{at}:{KEPT}")
        return json.loads(text) if text else None

    def read(self, root: Path, at: str | None = None) -> str | None:
        self.calls.append("read")
        held = self._held(root, at)
        return None if held is None else "\n".join(held.values())

    def plan(self, home: Path, edits: dict, at: str | None = None, landing: bool = False) -> dict:
        self.calls.append("plan")
        was = self._held(home, at) or {}
        now, chunks = dict(was), edits["chunks"]
        gone = [i for i in edits["retire"] if i not in now]
        retired = [i for i in edits["retire"] if now.pop(i, None) is not None]
        for i, key, value in edits["set"]:
            kept = [ln for ln in now[i].splitlines() if not ln.startswith(f"{key}:")]
            now[i] = "\n".join([*kept, *([f"{key}: {value}"] if value else [])]) + "\n"
        now.update({i: chunks[i] for i in edits["update"]})
        skipped = [i for i in edits["file"] if now.get(i) == chunks[i]]
        clash = [i for i in edits["file"] if i in now and i not in skipped]
        filed = [i for i in edits["file"] if i not in now]
        now.update({i: chunks[i] for i in filed})
        entries = [sdlc.parse_entries("\n".join(held.values())) for held in (was, now)]
        updated = [*edits["update"], *(i for i, _, _ in edits["set"])]
        return {"file": filed, "update": updated, "retire": retired, "gone": gone,
                "skipped": skipped, "clash": clash, "refusals": [f"{i} is taken" for i in clash],
                "before": entries[0], "after": entries[1], "held": now}  # fmt: skip

    def write(self, home: Path, plan: dict):
        self.calls.append("write")
        path = home / KEPT
        was = path.read_bytes()
        path.write_text(self.files(plan)[KEPT], encoding="utf-8", newline="\n")
        return (lambda: path.write_bytes(was)), None

    def files(self, plan: dict) -> dict[str, str]:
        self.calls.append("files")
        return {KEPT: json.dumps(plan["held"], indent=1) + "\n"}


def _keeping(root: Path) -> dict[str, str]:
    return json.loads((root / KEPT).read_text(encoding="utf-8"))


def test_a_second_backend_needs_no_edit_to_a_caller(tmp_path, capsys, monkeypatch) -> None:
    """553 R13: with another backend behind `register_of()`, `entries`, `inbox-commit --from`,
    `retro-commit --from` and a whole close each reach it, and nothing opens or makes
    `inbox.md`."""
    root = _repo(tmp_path)
    first = {f"2026-10-01-{n}": _entry(f"2026-10-01-{n}", f"Draft {n}") for n in (1, 2, 3)}
    _git(root, "rm", "-q", INBOX)
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / KEPT).write_text(json.dumps(first, indent=1) + "\n", encoding="utf-8", newline="\n")
    (root / ".sdlc" / "DIRECTION.md").write_text("# Direction\n", encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "another backend")
    kept, opened = _Kept(), []
    monkeypatch.setattr(sdlc, "register_of", lambda where: kept)
    for name in ("read", "plan", "write", "files"):

        def refused(*a, _name=name, **k):
            raise AssertionError(f"register_file.{_name}() was called")

        monkeypatch.setattr(sdlc.register_file, name, refused)
    for name in ("read_text", "read_bytes", "write_text", "write_bytes", "open"):
        real = getattr(Path, name)

        def noted(self, *a, _real=real, **k):
            if self.name == "inbox.md" and ".sdlc" in self.parts:
                opened.append(str(self))
            return _real(self, *a, **k)

        monkeypatch.setattr(Path, name, noted)
    monkeypatch.chdir(root)

    def edits(name: str, text: str) -> Path:
        path = root / sdlc.REGISTER_EDITS / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return path

    def reached() -> set[str]:
        calls, kept.calls = set(kept.calls), []
        return calls

    capsys.readouterr()
    assert sdlc.cmd_entries(root, ["2026-10-01-2"]) == 0
    assert capsys.readouterr().out.rstrip("\n") == first["2026-10-01-2"].rstrip("\n")
    assert reached() == {"read"}

    seed = _entry("2026-10-02-1", "Page the drafts")
    asked = edits(
        "a.md", f"Retire 2026-10-01-3: declined\nSet 2026-10-01-1 Theme: drafts\n\n{seed}"
    )
    assert sdlc.cmd_inbox_commit(root, source=asked) == 0, capsys.readouterr().out
    assert _git(root, "log", "-1", "--format=%s") == (
        "File 2026-10-02-1; Retire 2026-10-01-3; Update 2026-10-01-1"
    )
    assert _git(root, "show", "--name-only", "--format=", "HEAD") == KEPT
    assert list(_keeping(root)) == ["2026-10-01-1", "2026-10-01-2", "2026-10-02-1"]
    assert {"plan", "write", "files"} <= reached()

    day = sdlc.date(2026, 10, 24)
    seed = _entry("2026-10-24-1", "Name drafts")
    asked = edits("b.md", f"Set 2026-10-01-1 Priority: high\n\n{seed}")
    assert sdlc.retro.cmd_retro_commit(root, day, asked) == 0, capsys.readouterr().out
    assert KEPT in _git(root, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert "Priority: high" in _keeping(root)["2026-10-01-1"] and "2026-10-24-1" in _keeping(root)
    assert {"plan", "write", "files"} <= reached()

    tree, folder = _open(root, "reopen", "2026-10-01-2")
    _held(folder, _entry("2026-10-25-1", "Held to close"))
    _ship(root, tree, folder)
    reached()
    code, out = _close(root, "001", capsys)
    assert code == 0 and "register_left" not in out, out
    assert _git(root, "log", "-1", "--format=%s") == f"Close {folder.name}"
    assert KEPT in _git(root, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert "2026-10-01-2" not in _keeping(root) and "2026-10-25-1" in _keeping(root)
    assert _git(root, "status", "--porcelain") == ""
    assert {"plan", "write", "files"} <= reached()

    assert opened == [] and not (root / INBOX).exists(), opened
    assert INBOX not in _git(root, "ls-files").splitlines()


@pytest.mark.portable
def test_ids_are_renamed_in_one_pass_by_one_function(monkeypatch) -> None:
    """777 (2026-12-31-9): close's held entries and a retrospective's added lines are renamed by
    one function, in one pass, so an id just given is never replaced again, and a longer id that
    starts with an old one is left alone; with nothing to rename the text is unchanged."""
    ids = {"2026-10-01-1": "2026-10-01-2", "2026-10-01-2": "2026-10-01-3"}
    text = "## [2026-10-01-1] see 2026-10-01-2, not 2026-10-01-12\n"
    assert sdlc.closing._ids_renamed(text, ids) == (
        "## [2026-10-01-2] see 2026-10-01-3, not 2026-10-01-12\n"
    )
    assert sdlc.closing._ids_renamed(text, {}) == text
    held = {"ids": ["2026-10-01-1"], "chunks": {"2026-10-01-1": text}}
    seen = []
    real = sdlc.closing._ids_renamed
    monkeypatch.setattr(sdlc.closing, "_ids_renamed", lambda t, i: seen.append(t) or real(t, i))
    renamed = sdlc.closing._renamed(held, ids)
    assert seen == [text] and renamed["ids"] == ["2026-10-01-2"], (seen, renamed)
