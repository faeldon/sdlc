"""553: the register filed, edited and retired through one interface. An edit file goes in through
`inbox-commit --from` and `retro-commit --from`, `entries` prints what is there, and each caller,
close included, reaches the register only through the backend `register_of()` names."""

from __future__ import annotations

import importlib.util
import json
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location(
        "sdlc_register_edits", ROOT / "scripts" / "sdlc.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()

INBOX = ".sdlc/work/inbox.md"
EDITS = ".sdlc/reports/register"
ONE, TWO, THREE, NEW = "2026-10-01-1", "2026-10-02-1", "2026-10-03-1", "2026-10-05-1"
# Three shapes an entry has: key lines with prose after them, prose alone and a bug whose key
# lines come last, the gaps between them uneven on purpose.
HEAD = "# Inbox\n\n> The register.\n\n"
E1 = f"## [{ONE}] [idea] Keep drafts\n\nThe first.\nAfter: {TWO}\nRaised then.\n"
E2 = f"## [{TWO}] [idea] Share drafts\n\nThe second,\non two lines.\n"
E3 = f"## [{THREE}] [bug] Drafts vanish\n\nThey do.\n\nSeverity: high\nPriority: low\n"
REGISTER = f"{HEAD}{E1}\n\n{E2}\n{E3}"
FILED = f"## [{NEW}] [idea] Sync drafts\n\nA new one.\nTheme: drafts\n"


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    )
    return out.stdout.strip()


def _repo(tmp_path: Path, register: str | None = REGISTER, name: str = "repo") -> Path:
    root = tmp_path / name
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    if register is not None:
        (root / INBOX).write_text(register, encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    for key, value in (("name", "t"), ("email", "t@t"), ("useConfigOnly", "true")):
        _git(root, "config", f"user.{key}", value)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _tree(root: Path, name: str = "001-x") -> Path:
    tree = root / ".claude" / "worktrees" / name
    _git(root, "worktree", "add", "-q", "-b", name, str(tree))
    return tree


def _edit(root: Path, text: str, name: str = "edit.md") -> Path:
    """An edit file where the skills write it, its folder made as their `Write` makes it."""
    path = root / EDITS / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def _from(root: Path, capsys, text: str, at: Path | None = None, **more) -> tuple[int, dict]:
    """`inbox-commit --from` on `text`, run from `at` (the main checkout when not given)."""
    path = _edit(root, text)
    capsys.readouterr()
    code = sdlc.cmd_inbox_commit(at or root, source=path, **more)
    return code, json.loads(capsys.readouterr().out)


def _register(root: Path) -> str:
    return (root / INBOX).read_bytes().decode("utf-8")


def _state(root: Path) -> tuple[str, str, bytes | None]:
    """What a refusal must leave as it was: `HEAD`, the index and the register's bytes."""
    path = root / INBOX
    return (
        _git(root, "rev-parse", "HEAD"),
        _git(root, "ls-files", "--stage"),
        path.read_bytes() if path.is_file() else None,
    )


# ---------------------------------------------------------------- R1: each operation

LATER = E1.replace("Keep drafts", "Keep drafts longer").replace("The first.", "Sharper.")
RETAGGED = f"## [{THREE}] [idea] Drafts vanish\n\nThey should.\n"

OPERATIONS = {
    "file": (FILED, f"{REGISTER}\n{FILED}", f"File {NEW}"),
    "update": (
        f"Update {ONE}\n\n{LATER}", REGISTER.replace(E1, LATER), f"Update {ONE}",
    ),
    "update the last": (
        f"Update {THREE}\n\n{E3.replace('They do.', 'All of them.')}\n\n",
        REGISTER.replace("They do.", "All of them."), f"Update {THREE}",
    ),
    "retag": (f"Update {THREE}\n\n{RETAGGED}", REGISTER.replace(E3, RETAGGED), f"Update {THREE}"),
    "retire": (f"Retire {TWO}: declined\n", REGISTER.replace(f"{E2}\n", ""), f"Retire {TWO}"),
    "retire the last": (
        f"Retire {THREE}: duplicate\n", REGISTER.replace(f"\n{E3}", ""), f"Retire {THREE}",
    ),
    "set after the last key line": (
        f"Set {ONE} Theme: drafts\n",
        REGISTER.replace(f"After: {TWO}\n", f"After: {TWO}\nTheme: drafts\n"), f"Update {ONE}",
    ),
    "set after the prose": (
        f"Set {TWO} Priority: high\n",
        REGISTER.replace("on two lines.\n", "on two lines.\nPriority: high\n"), f"Update {TWO}",
    ),
    "set in place": (
        f"Set {THREE} Priority: high\n",
        REGISTER.replace("Priority: low", "Priority: high"), f"Update {THREE}",
    ),
    "set an issue": (
        f"Set {THREE} Issue: #12, #15\n", f"{REGISTER}Issue: #12, #15\n", f"Update {THREE}",
    ),
    "remove a line": (
        f"Set {THREE} Priority:\n", REGISTER.replace("Priority: low\n", ""), f"Update {THREE}",
    ),
    "two lines of one entry": (
        f"Set {THREE} Priority:\nSet {THREE} Theme: drafts\n",
        REGISTER.replace("Priority: low\n", "Theme: drafts\n"), f"Update {THREE}",
    ),
}  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize("name", OPERATIONS)
def test_each_operation_writes_its_text_and_nothing_else(tmp_path: Path, capsys, name) -> None:
    """R1: each operation gives the register's expected text, byte for byte, as one commit of the
    register alone on the base branch."""
    edit, expected, subject = OPERATIONS[name]
    assert expected != REGISTER, "the case changes something"
    root = _repo(tmp_path)
    head = _git(root, "rev-parse", "HEAD")
    code, out = _from(root, capsys, edit)
    assert code == 0, out
    assert _register(root) == expected
    assert _git(root, "log", "-1", "--format=%s") == subject == out["commit"]
    assert _git(root, "rev-parse", "HEAD~1") == head
    assert _git(root, "show", "--name-only", "--format=", "HEAD") == INBOX
    assert _git(root, "status", "--porcelain") == ""


@pytest.mark.portable
def test_set_reads_a_key_line_as_the_register_does(tmp_path: Path, capsys) -> None:
    """R1: a `Theme:` in a fenced example is no key line, nor is one past a line that ends the
    entry: `Set` leaves both and writes where `parse_entries()` reads."""
    entry = (
        f"## [{ONE}] [idea] One\n\nProse.\n\n```\nTheme: an example\n```\n\n# Aside\n\nTheme: x\n"
    )
    root = _repo(tmp_path, HEAD + entry)
    code, out = _from(root, capsys, f"Set {ONE} Theme: drafts\n")
    assert code == 0, out
    assert _register(root) == HEAD + entry.replace(
        "```\n\n# Aside", "```\nTheme: drafts\n\n# Aside"
    )
    assert sdlc.inbox_entries(root)[0]["fields"] == {"Theme": "drafts"}


@pytest.mark.portable
@pytest.mark.parametrize("line", ["Theme: drafts\n", "Priority: high\n"])
def test_a_line_removed_from_between_others_leaves_them(tmp_path: Path, capsys, line) -> None:
    """R1: a removed line goes wherever it stands, and every line round it stays."""
    entry = f"## [{ONE}] [idea] Keep\n\nWhy.\nTheme: drafts\nPriority: high\nIssue: #12\nRaised.\n"
    root = _repo(tmp_path, f"{HEAD}{entry}\n{E2}")
    code, out = _from(root, capsys, f"Set {ONE} {line.partition(' ')[0]}\n")
    assert code == 0, out
    assert _register(root) == f"{HEAD}{entry.replace(line, '')}\n{E2}"


@pytest.mark.portable
def test_a_registers_own_line_endings_are_kept(tmp_path: Path, capsys) -> None:
    """R1: a register committed with CRLF keeps every line it had, and what is added ends its
    lines the same way."""
    root = _repo(tmp_path)
    _git(root, "config", "core.autocrlf", "false")
    (root / INBOX).write_bytes(REGISTER.replace("\n", "\r\n").encode("utf-8"))
    _git(root, "commit", "-qam", "CRLF")
    code, out = _from(root, capsys, f"Set {TWO} Theme: drafts\n\n{FILED}")
    assert code == 0, out
    themed = REGISTER.replace("on two lines.\n", "on two lines.\nTheme: drafts\n")
    assert _register(root) == f"{themed}\n{FILED}".replace("\n", "\r\n")


# ---------------------------------------------------------------- R2: the commit a hand edit gives

BY_HAND = {
    "File": (FILED, f"{REGISTER}\n{FILED}", {}),
    "Update": (f"Update {ONE}\n\n{LATER}", REGISTER.replace(E1, LATER), {}),
    "Retire a bug": (
        f"Retire {THREE}: wontfix\n", REGISTER.replace(f"\n{E3}", ""),
        {"reasons": [f"{THREE}=wontfix"]},
    ),
    "Retire an idea": (
        f"Retire {TWO}: superseded\n", REGISTER.replace(f"{E2}\n", ""),
        {"reasons": [f"{TWO}=superseded"]},
    ),
    "File and retire": (
        f"Retire {THREE}: duplicate\nRetire {ONE}: declined\n\n{FILED}",
        f"{HEAD}{E2}\n{FILED}", {"reasons": [f"{ONE}=declined", f"{THREE}=duplicate"]},
    ),
    "Triage": (FILED, f"{REGISTER}\n{FILED}", {}),
}  # fmt: skip
VERDICTS = {"triaged": ["60=wontfix", "61=resolved:014-save-drafts"], "whys": ["60=Out of scope"]}


@pytest.mark.portable
@pytest.mark.parametrize("name", BY_HAND)
def test_a_commit_is_the_one_a_hand_edit_gives(tmp_path: Path, capsys, name) -> None:
    """R2: the same edit through `--from` and by hand gives the same tree and the same message,
    subject, `Reason` lines and trailers."""
    edit, text, hand = BY_HAND[name]
    said = VERDICTS if name == "Triage" else {}
    made = {}
    for form in ("from", "hand"):
        root = _repo(tmp_path, name=form)
        if form == "from":
            code, out = _from(root, capsys, edit, **said)
        else:
            (root / INBOX).write_text(text, encoding="utf-8", newline="\n")
            capsys.readouterr()
            code = sdlc.cmd_inbox_commit(root, **hand, **said)
            out = json.loads(capsys.readouterr().out)
        assert code == 0, out
        made[form] = (
            _git(root, "rev-parse", "HEAD^{tree}"),
            _git(root, "log", "-1", "--format=%B"),
        )
    assert made["from"] == made["hand"]
    message = made["from"][1]
    if name == "Retire a bug":
        assert f"Sdlc-Retired: {THREE} severity=high reported=2026-10-03 reason=wontfix" in message
    if name == "Retire an idea":
        assert f"Reason {TWO}: superseded" in message
    if name == "Triage":
        assert message.startswith(f"File {NEW}; Triage #60, #61")
        assert "Sdlc-Triaged: #61 verdict=resolved ref=014-save-drafts" in message


# ---------------------------------------------------------------- R3: a mix, one commit


@pytest.mark.portable
def test_a_mix_of_operations_is_one_commit(tmp_path: Path, capsys) -> None:
    """R3: three themes and a new entry in one file are one commit, its subject naming each."""
    root = _repo(tmp_path)
    head = _git(root, "rev-parse", "HEAD")
    sets = "".join(f"Set {i} Theme: drafts\n" for i in (THREE, ONE, TWO))
    code, out = _from(root, capsys, f"# 2026-10-05\n\n> Themes.\n\n{sets}\n{FILED}")
    assert code == 0, out
    assert _git(root, "log", "--format=%s", f"{head}..HEAD") == (
        f"File {NEW}; Update {ONE}, {TWO}, {THREE}"
    )
    assert [e["fields"].get("Theme") for e in sdlc.inbox_entries(root)] == ["drafts"] * 4


# ---------------------------------------------------------------- R4, R5: what is refused

# Each case: the edit file, what its refusal says is wrong, and the mend the same refusal gives.
FORMS = (
    "before the first entry, a line is `Retire <id>: <reason>`, "
    "`Set <id> <Priority|Theme|Issue>: <value>` or `Update <id>`, and an entry starts "
    "`## [<id>] [<kind>] <title>`, outside a fence"
)
TWICE = f"{TWO} is named by two operations"
ONE_OF = "keep one, and to change more than one line use `Update <id>` alone"
ABOVE = "is this entry's text here, not an edit: move it above the first entry, or fence it"
REFUSED = {
    "files an id already there": (
        FILED.replace(NEW, TWO), f"{TWO} is already in the register",
        "take a new id from `next-entry`",
    ),
    "updates an id that isn't": (
        f"Update {NEW}\n\n{FILED}", f"{NEW} isn't in the register",
        "`entries` prints those that are",
    ),
    "sets an id that isn't": (
        f"Set {NEW} Theme: x\n", f"{NEW} isn't in the register", "`entries` prints those that are",
    ),
    "retires an id that isn't": (
        f"Retire {NEW}: declined\n", f"{NEW} isn't in the register",
        "`entries` prints those that are",
    ),
    "an update that changes nothing": (
        f"Update {TWO}\n\n{E2}", f"{TWO}: the update changes nothing",
        "take out its `Update` line and its entry",
    ),
    "a set that changes nothing": (
        f"Set {THREE} Priority: low\n", f"{THREE}: `Set` changes nothing: its Priority: is so",
        "take the line out",
    ),
    "removes a line it lacks": (
        f"Set {TWO} Theme:\n", f"{TWO}: `Set` changes nothing: its Theme: is so",
        "take the line out",
    ),
    "one id retired and set": (f"Retire {TWO}: declined\nSet {TWO} Theme: x\n", TWICE, ONE_OF),
    "one id updated and set": (f"Update {TWO}\nSet {TWO} Theme: x\n\n{E2}z\n", TWICE, ONE_OF),
    "one id retired and filed": (f"Retire {TWO}: declined\n\n{E2}", TWICE, ONE_OF),
    "one id retired twice": (
        f"Retire {TWO}: declined\nRetire {TWO}: duplicate\n", TWICE, ONE_OF,
    ),
    "one id updated twice": (
        f"Update {TWO}\nUpdate {TWO}\n\n{E2}More.\n", f"line 2: `Update {TWO}` is there twice",
        "keep one",
    ),
    "one line set twice": (
        f"Set {TWO} Theme: x\nSet {TWO} Theme: y\n", f"line 2: {TWO}'s Theme: is set twice",
        "keep one",
    ),
    "an id held twice": (
        f"{FILED}\n{FILED}", f"line 6: {NEW} is held twice", "take a new id from `next-entry`",
    ),
    "a retirement with no reason": (
        f"Retire {TWO}:\n", f"{TWO} is removed with no reason", f"give `Retire {TWO}: <reason>`",
    ),
    "an update with no entry": (
        f"Update {TWO}\n", f"line 1: `Update {TWO}` has no entry below",
        "add the whole entry as it becomes",
    ),
    "a line that can't be set": (
        f"Set {TWO} Severity: low\n", "line 1: Set takes Priority, Theme, Issue, got Severity:",
        "change any other with `Update <id>`",
    ),
    "an issue line removed": (
        f"Set {TWO} Issue:\n", "line 1: Issue: needs a value", "give each, as `#12, #15`",
    ),
    "a stray line": (f"File this one.\n\n{FILED}", "line 1: not an edit", FORMS),
    "an update line with a colon": (f"Update {ONE}:\n\n{LATER}", "line 1: not an edit", FORMS),
    "a set line in lower case": (f"Set {ONE} theme: x\n", "line 1: not an edit", FORMS),
    "a fenced entry": (f"```\n{FILED}```\n", "line 1: not an edit", FORMS),
    "a heading that is no entry's": (
        f"{FILED}\n## Why\n\nMore.\n", "line 6: a `## ` line that isn't an entry's heading",
        "write `## [<id>] [<kind>] <title>`, or fence it",
    ),
    "nothing to do": (
        "# Only a title\n", "names nothing to file, change or retire",
        "add an entry, or a `Retire`, `Set` or `Update` line",
    ),
    # R5: text that wouldn't read back whole, and an edit that would be read as an entry's text.
    "a heading in the body": (
        f"{FILED}\n# Why\n\nMore.\n", f"line 6: {NEW}: a line starting with `#`", "fence it",
    ),
    "a heading with no space": (
        f"{FILED}##[{TWO}] [idea] Hidden\n", f"line 5: {NEW}: a line starting with `#`", "fence it",
    ),
    "a key line given twice": (
        f"{FILED}Theme: other\n", f"line 5: {NEW}: a second `Theme:` line is never read",
        "keep one",
    ),
    "a fence left open": (
        f"{FILED}\n```\ncode\n", f"line 6: {NEW}: the fence opened here is never closed",
        "close it",
    ),
    "a retirement below an entry": (
        f"{FILED}\nRetire {TWO}: declined\n", f"line 6: {NEW}: `Retire {TWO}: declined`", ABOVE,
    ),
    "a set below an entry": (
        f"{FILED}Set {TWO} Theme: x\n", f"line 5: {NEW}: `Set {TWO} Theme: x`", ABOVE,
    ),
    "an update below an entry": (
        f"{FILED}\nUpdate {TWO}\n\n{E2}z\n", f"line 6: {NEW}: `Update {TWO}`", ABOVE,
    ),
}  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize("name", REFUSED)
def test_what_doesnt_fit_is_refused_and_nothing_written(tmp_path: Path, capsys, name) -> None:
    """R4, R5: an operation that doesn't fit the register, and text that wouldn't read back whole,
    are refused by name, each saying how to mend it, with `HEAD`, the index and the register's
    bytes as they were."""
    edit, said, mend = REFUSED[name]
    root = _repo(tmp_path)
    before = _state(root)
    code, out = _from(root, capsys, edit)
    assert code == 1, out
    assert any(said in r and mend in r for r in out["refusals"]), out["refusals"]
    assert _state(root) == before and out["done"] == []


@pytest.mark.portable
def test_an_edit_line_shown_in_a_fence_is_the_entrys_own_text(tmp_path: Path, capsys) -> None:
    """R5: an entry may show an edit file in a fence: it files whole, and edits nothing."""
    root = _repo(tmp_path)
    entry = f"{FILED}\n```\nRetire {TWO}: declined\nSet {ONE} Theme: x\nUpdate {ONE}\n```\n"
    code, out = _from(root, capsys, entry)
    assert code == 0 and out["commit"] == f"File {NEW}", out
    assert _register(root) == f"{REGISTER}\n{entry}"


@pytest.mark.portable
def test_a_reason_beside_a_file_is_refused(tmp_path: Path, capsys) -> None:
    """R6: with `--from`, `--reason` is refused, naming the line that carries one."""
    root = _repo(tmp_path)
    before = _state(root)
    code, out = _from(root, capsys, f"Retire {TWO}: declined\n", reasons=[f"{TWO}=declined"])
    assert code == 1, out
    assert out["refusals"] == [
        "with --from, a reason is on the file's `Retire <id>: <reason>` line"
    ]
    assert _state(root) == before


@pytest.mark.portable
def test_a_fenced_heading_is_the_entrys_own_text(tmp_path: Path, capsys) -> None:
    """R5: an entry whose fenced example holds a `## ` line files whole, and every other entry
    reads as it did."""
    root = _repo(tmp_path)
    was = sdlc.inbox_entries(root)
    entry = (
        f"## [{NEW}] [idea] Show an example\n\nBefore.\n\n```\n## [2026-10-09-1] [idea] No entry\n"
        "Theme: none\n# nor this\n```\n\nAfter it.\nTheme: docs\n"
    )
    code, out = _from(root, capsys, entry)
    assert code == 0, out
    now = sdlc.inbox_entries(root)
    assert now[:-1] == was and _register(root) == f"{REGISTER}\n{entry}"
    assert now[-1]["id"] == NEW and now[-1]["text"] == ["Before.", "After it."]
    assert now[-1]["fields"] == {"Theme": "docs"}
    code, out = _from(root, capsys, f"Retire {NEW}: declined\n")
    assert code == 0 and _register(root) == REGISTER, "it leaves whole too"


@pytest.mark.portable
def test_a_fence_open_in_the_register_never_swallows_an_entry(tmp_path: Path, capsys) -> None:
    """R5: with a fence an older entry left open, what is appended would be read as its code, so
    it is refused rather than filed unseen."""
    root = _repo(tmp_path, f"{REGISTER}\n```\nnever closed\n")
    before = _state(root)
    code, out = _from(root, capsys, FILED)
    said, mend = f"{NEW} wouldn't read back", "mend that in the register first"
    assert code == 1 and any(said in r and mend in r for r in out["refusals"]), out
    assert _state(root) == before


# ---------------------------------------------------------------- R7, R8: whose register it is


@pytest.mark.portable
def test_someone_elses_uncommitted_entry_is_never_taken(tmp_path: Path, capsys) -> None:
    """R7: a register another session is still editing is refused, and left as it was."""
    root = _repo(tmp_path)
    (root / INBOX).write_text(
        f"{REGISTER}\n{E1.replace(ONE, '2026-10-04-1')}", "utf-8", newline="\n"
    )
    before = _state(root)
    code, out = _from(root, capsys, FILED)
    assert code == 1 and any(f"uncommitted changes: {INBOX}" in r for r in out["refusals"]), out
    assert _state(root) == before


@pytest.mark.portable
def test_a_worktree_files_into_the_main_checkouts_register(tmp_path: Path, capsys) -> None:
    """R8: from a worktree whose copy is older, the edit lands on what the base branch holds now,
    and the worktree's copy is never touched."""
    root = _repo(tmp_path)
    tree = _tree(root)
    code, out = _from(root, capsys, f"Update {ONE}\n\n{LATER}")
    assert code == 0, out
    old = (tree / INBOX).read_bytes()
    code, out = _from(root, capsys, f"Set {TWO} Theme: drafts\n\n{FILED}", at=tree)
    assert code == 0, out
    themed = REGISTER.replace(E1, LATER).replace("two lines.\n", "two lines.\nTheme: drafts\n")
    assert _register(root) == f"{themed}\n{FILED}"
    assert _git(root, "log", "-1", "--format=%s", "main") == f"File {NEW}; Update {TWO}"
    assert (tree / INBOX).read_bytes() == old
    assert _git(tree, "status", "--porcelain") == _git(root, "status", "--porcelain") == ""


# ---------------------------------------------------------------- R9, R10: the file's own life


def test_a_commit_git_refuses_leaves_everything_for_a_rerun(tmp_path: Path, capsys) -> None:
    """R9: a failing `pre-commit` leaves the register, the index and the edit file; the rerun
    commits and removes the file, and a file kept elsewhere is never removed."""
    root = _repo(tmp_path)
    hook = root / ".git" / "hooks" / "pre-commit"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    before = _state(root)
    code, out = _from(root, capsys, FILED)
    assert code == 1 and "git commit failed" in out["refusals"][0], out
    assert _state(root) == before and (root / EDITS / "edit.md").is_file()
    hook.unlink()
    assert sdlc.cmd_inbox_commit(root, source=root / EDITS / "edit.md") == 0
    assert not (root / EDITS / "edit.md").exists()
    mine = tmp_path / "mine.md"
    mine.write_text(f"Retire {NEW}: declined\n", encoding="utf-8", newline="\n")
    assert sdlc.cmd_inbox_commit(root, source=mine) == 0 and mine.is_file()


def test_the_first_register_is_undone_whole(tmp_path: Path, capsys) -> None:
    """R9: with no register before, a commit git refuses leaves none, on disk or in the index."""
    root = _repo(tmp_path, register=None)
    hook = root / ".git" / "hooks" / "pre-commit"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    before = _state(root)
    code, out = _from(root, capsys, FILED)
    assert code == 1 and _state(root) == before, out


@pytest.mark.portable
@pytest.mark.parametrize("whose", ["host", "plugin"])
def test_the_first_entry_starts_the_register_from_its_template(tmp_path, capsys, whose) -> None:
    """R10: with no register, it starts from the resolved `inbox.md` template, a host's first."""
    root = _repo(tmp_path, register=None)
    template = (ROOT / "templates" / "inbox.md").read_text(encoding="utf-8")
    if whose == "host":
        template = "# Our inbox\n\n> The host's own words.\n"
        (root / ".sdlc" / "templates").mkdir()
        (root / ".sdlc" / "templates" / "inbox.md").write_text(template, "utf-8", newline="\n")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "our template")
    code, out = _from(root, capsys, FILED)
    assert code == 0, out
    assert _register(root) == f"{template}\n{FILED}"


@pytest.mark.portable
def test_a_file_that_isnt_there_is_refused(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    before = _state(root)
    assert sdlc.cmd_inbox_commit(root, source=root / EDITS / "none.md") == 1
    out = json.loads(capsys.readouterr().out)
    assert any("none.md can't be read" in r for r in out["refusals"]), out
    assert _state(root) == before


# ---------------------------------------------------------------- R11: `entries`


def _entries(at: Path, capsys, *ids: str) -> tuple[int, str]:
    capsys.readouterr()
    code = sdlc.cmd_entries(at, list(ids))
    return code, capsys.readouterr().out


@pytest.mark.portable
def test_entries_prints_the_main_checkouts_entries_as_written(tmp_path: Path, capsys) -> None:
    """R11: all of them or those named, byte for byte and in the register's order, from any
    checkout; an unknown id prints nothing and exits 1; nothing is written."""
    fenced = f"## [{NEW}] [idea] Example\n\nSay.\n\n```\n## [2026-10-09-1] [idea] No\n```\n"
    root = _repo(tmp_path, f"{REGISTER}\n{fenced}")
    tree = _tree(root)
    code, out = _from(root, capsys, f"Update {ONE}\n\n{LATER}")
    assert code == 0, out
    before = _state(root)
    for at in (root, tree):
        assert _entries(at, capsys) == (0, f"{LATER}\n\n{E2}\n{E3}\n{fenced}")
        assert _entries(at, capsys, NEW, ONE) == (0, f"{LATER}\n\n{fenced}")
        assert _entries(at, capsys, ONE, "2026-10-09-1") == (1, "")
    assert _state(root) == before
    assert _entries(_repo(tmp_path, register=None, name="bare"), capsys) == (0, "")


@pytest.mark.portable
@pytest.mark.parametrize("why", ["not UTF-8", "not readable"])
def test_entries_says_why_it_cant_read_the_register(tmp_path, capsys, monkeypatch, why) -> None:
    """R11: a register it can't read is a refusal and exit 1, never a traceback, since each filing
    skill runs `entries` first."""
    root = _repo(tmp_path)
    if why == "not UTF-8":
        (root / INBOX).write_bytes(REGISTER.encode("utf-8") + b"\xff\xfe\n")
    else:

        def refuse(*_a, **_k):
            raise PermissionError(13, "Permission denied")

        monkeypatch.setattr(sdlc.register_file, "read", refuse)
    capsys.readouterr()
    assert sdlc.cmd_entries(root, []) == 1
    shown = capsys.readouterr()
    assert shown.out == "" and "the register can't be read: " in shown.err


@pytest.mark.portable
def test_config_names_where_an_edit_file_goes(tmp_path: Path, capsys) -> None:
    """R11, R8: `work.edits` is the main checkout's folder from every checkout, and `config` makes
    nothing."""
    root = _repo(tmp_path)
    for at in (root, _tree(root)):
        sdlc.cmd_config(at)
        said = Path(json.loads(capsys.readouterr().out)["work"]["edits"])
        assert said.is_absolute() and said == sdlc.main_root(root) / EDITS
    assert not (root / ".sdlc" / "reports").exists()
