"""591: grooming the register against the code as it is now. `sdlc.py groom` gives each open
seed's facts (what it cites, its baseline, what moved since), `groom_due()` says when status nudges
for a groom, and `inbox-commit --groomed` records one, by an `Sdlc-Groomed:` trailer on the file
backend or `GROOM_RECORD` on GitHub issues.

"The groom fixture" (`_groomed_repo()`) is a scratch repo whose register holds ideas, a bug and a
nit, whose cited paths and names `Close` commits after each seed's filing touch, leave alone or
delete, and with one open change that claims a seed."""

from __future__ import annotations

import importlib.util
import json
import os
import subprocess
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_groom", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()

INBOX = ".sdlc/work/inbox.md"


@pytest.fixture(autouse=True)
def factory_off(monkeypatch) -> None:
    """The factory held off, whatever this machine's own settings enable; a test that wants it on
    sets it again."""
    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
    sdlc._BASE_CONFIGS.clear()


def _git(root: Path, *args: str, when: str | None = None) -> str:
    env = os.environ.copy()
    if when:
        env |= {"GIT_COMMITTER_DATE": f"{when}T12:00:00", "GIT_AUTHOR_DATE": f"{when}T12:00:00"}
    out = subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t", *args],
        capture_output=True, encoding="utf-8", check=True, env=env,
    )  # fmt: skip
    return out.stdout.strip()


def _write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def _repo(tmp_path: Path, config: str = "", when: str = "2026-09-01") -> Path:
    root = tmp_path / "repo"
    root.mkdir(parents=True)
    _write(root, ".gitignore", ".claude/worktrees/\n")
    _write(root, "README.md", "a repo\n")
    if config:
        _write(root, ".sdlc/config.toml", config)
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init", when=when)
    return root


def _commit(root: Path, message: str, when: str) -> str:
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "--allow-empty", "-m", message, when=when)
    return _git(root, "rev-parse", "HEAD")


def _config(root: Path, capsys) -> dict:
    capsys.readouterr()
    sdlc.cmd_config(root)
    return json.loads(capsys.readouterr().out)


# ---------------------------------------------------------------- R1


def test_groom_after_changes_defaults_and_refuses_a_bad_value(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    assert sdlc.CONFIG_KEYS["register"]["groom_after_changes"] == 10
    assert sdlc.base_config(root)["register"]["groom_after_changes"] == 10
    assert _config(root, capsys)["register"]["groom_after_changes"] == 10

    _write(root, ".sdlc/config.toml", "[register]\ngroom_after_changes = -1\n")
    _commit(root, "a bad value", "2026-09-02")
    sdlc._BASE_CONFIGS.clear()
    said = _config(root, capsys)
    assert "register.groom_after_changes must be a whole number, 0 or more" in said["warnings"]
    assert said["register"]["groom_after_changes"] == 10

    _write(root, ".sdlc/config.toml", "[register]\ngroom_after_changes = 3\n")
    _commit(root, "three", "2026-09-03")
    sdlc._BASE_CONFIGS.clear()
    # A change's own config never sets it: the base branch's does, as for `backend`.
    tree = root / ".claude" / "worktrees" / "001-x"
    _git(root, "worktree", "add", "-q", "-b", "001-x", str(tree))
    _write(tree, ".sdlc/config.toml", "[register]\ngroom_after_changes = 0\n")
    _commit(tree, "its own", "2026-09-04")
    assert sdlc.base_config(tree)["register"]["groom_after_changes"] == 3
    assert _config(tree, capsys)["register"]["groom_after_changes"] == 3


# ---------------------------------------------------------------- R2

SHAPES = """# Inbox

## [2026-10-01-1] [idea] Reopen drafts in `drafts/store.py`

Paths: `scripts/drafts.py`, docs/drafts.md
Reopen them through `reopen_draft()`, as `store.save_draft()` saves them, and keep `DRAFTS` as is.
See https://example.com/a/b and `https://example.com/c/d.py`, not `a path with/spaces`.
The config is `config.toml`; `drafts/` holds them; `scripts/drafts.py` again; `v1.2` is no path.
Its line is `drafts/view.py:12`, and `store.load` is an attribute, not a file.

```
`fenced/example.py` and `fenced_name()`
```

## [2026-10-02-1] [idea] Nothing cited

Plain words.
"""


def test_cited_code_reads_every_shape() -> None:
    first, second = sdlc.parse_entries(SHAPES)
    assert sdlc.cited_code(first) == {
        "paths": ["scripts/drafts.py", "docs/drafts.md", "drafts/store.py", "config.toml",
                  "drafts/", "drafts/view.py"],
        "names": ["reopen_draft", "save_draft"],
    }  # fmt: skip
    assert sdlc.cited_code(second) == {"paths": [], "names": []}


# ---------------------------------------------------------------- R3, R12, R13: the commit

A, B, C, D = "2026-10-01-1", "2026-10-02-1", "2026-10-03-1", "2026-10-04-1"
IDEA_A = f"## [{A}] [idea] Reopen drafts\n\nThrough `reopen_draft()` in `drafts/store.py`.\n"
IDEA_B = f"## [{B}] [idea] Share drafts\n\nA link to a draft.\n"
BUG_C = f"## [{C}] [bug] Saving loses the title\n\nIt does.\n\nSeverity: high\n"
NIT_D = (
    f"## [{D}] [nit] Name the drafts folder\n\nTheme: docs\nPaths: `docs/drafts.md`\nCost: S\n"
    "Value: low\nRaised by: 001-reopen-drafts (docs)\n\nThe docs never say.\n"
)
REGISTER = f"# Inbox\n\n{IDEA_A}\n{IDEA_B}\n{BUG_C}\n{NIT_D}"


def _registered(tmp_path: Path, register: str = REGISTER) -> Path:
    root = _repo(tmp_path)
    _write(root, INBOX, register)
    _commit(root, "File the seeds", "2026-10-05")
    return root


def _edits(root: Path, text: str) -> Path:
    path = sdlc.main_root(root) / sdlc.REGISTER_EDITS / "groom.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def _groom(root: Path, capsys, text: str | None = None) -> tuple[int, dict]:
    """`inbox-commit --groomed`, with the edits `text` as its file when given, run from `root`."""
    source = _edits(root, text) if text is not None else None
    capsys.readouterr()
    code = sdlc.cmd_inbox_commit(root, source=source, groomed=True)
    return code, json.loads(capsys.readouterr().out)


def _claim(root: Path, ident: str) -> Path:
    """An open change in its worktree whose intent's `idea:` line takes `ident`."""
    assert sdlc.cmd_new(root, "reopen-drafts", 1, None, worktree=True) == 0
    tree = next((root / ".claude" / "worktrees").glob("*-reopen-drafts"))
    intent = tree / ".sdlc" / "work" / tree.name / "intent.md"
    text = intent.read_text(encoding="utf-8")
    intent.write_text(text.replace("idea:\n", f"idea: {ident}\n", 1), encoding="utf-8")
    return tree


def _message(root: Path) -> str:
    return _git(root, "log", "-1", "--format=%B")


REWORDED = IDEA_A.replace("Through `reopen_draft()`", "Through `open_draft()`")


def test_inbox_commit_records_a_groom(tmp_path: Path, capsys) -> None:
    root = _registered(tmp_path)
    code, report = _groom(root, capsys, f"Retire {B}: superseded\nUpdate {A}\n\n{REWORDED}")
    assert code == 0, report
    assert report["commit"] == f"Retire {B}; Update {A}; {sdlc.GROOM_SUBJECT}"
    message = _message(root)
    assert message.splitlines()[0] == f"Retire {B}; Update {A}; Groom register"
    assert f"Reason {B}: superseded" in message
    assert "Sdlc-Groomed: open=4 updated=1 retired=1" in message.splitlines()
    groomed = _git(root, "rev-parse", "HEAD")

    # With nothing to change, from a worktree: an empty commit of the groom alone, on main.
    tree = root / ".claude" / "worktrees" / "002-x"
    _git(root, "worktree", "add", "-q", "-b", "002-x", str(tree))
    code, report = _groom(tree, capsys)
    assert code == 0, report
    assert report["commit"] == "Groom register"
    assert _git(root, "rev-parse", "HEAD^") == groomed
    assert _git(root, "diff", "--name-only", "HEAD^", "HEAD") == ""
    assert "Sdlc-Groomed: open=3 updated=0 retired=0" in _message(root).splitlines()
    assert _git(tree, "rev-parse", "HEAD") == groomed

    # Never over a main checkout with anything uncommitted, nor one off the base branch.
    head = _git(root, "rev-parse", "HEAD")
    _write(root, "stray.txt", "x\n")
    code, report = _groom(tree, capsys)
    assert code == 1 and any("uncommitted" in r for r in report["refusals"]), report
    assert _git(root, "rev-parse", "HEAD") == head
    (root / "stray.txt").unlink()
    _git(root, "checkout", "-q", "-b", "elsewhere")
    code, report = _groom(root, capsys)
    assert code == 1 and any("isn't on main" in r for r in report["refusals"]), report
    assert _git(root, "rev-parse", "main") == head


def test_a_groom_never_changes_what_it_must_leave(tmp_path: Path, capsys) -> None:
    root = _registered(tmp_path)
    _claim(root, A)
    head = _git(root, "rev-parse", "HEAD")
    cases = {
        "claimed": (f"Update {A}\n\n{REWORDED}", f"{A} is being built by 001-reopen-drafts"),
        "bug": (f"Update {C}\n\n{BUG_C.replace('It does.', 'Always.')}", f"{C} is a bug"),
        "nit": (f"Update {D}\n\n{NIT_D.replace('never say', 'skip it')}", f"{D} is a nit"),
        "retag": (
            f"Update {B}\n\n{IDEA_B.replace('[idea]', '[bug]')}\nSeverity: high\n",
            f"{B}'s tag would change",
        ),
        "claimed retirement": (f"Retire {A}: superseded\n", f"{A} is being built"),
        "wrong reason": (f"Retire {B}: stale\n", "an idea's reason is one of"),
    }
    for name, (text, said) in cases.items():
        code, report = _groom(root, capsys, text)
        assert code == 1, name
        assert any(said in r for r in report["refusals"]), (name, report["refusals"])
        assert _git(root, "rev-parse", "HEAD") == head, name
        assert (root / INBOX).read_text(encoding="utf-8") == REGISTER, name
    # The same edits without --groomed: a bug's or a nit's edit is still its own skill's to make.
    capsys.readouterr()
    code = sdlc.cmd_inbox_commit(root, source=_edits(root, cases["nit"][0]))
    assert code == 0, capsys.readouterr().out


def _entry_of(root: Path, ident: str) -> dict:
    return next(e for e in sdlc.inbox_entries(root) if e["id"] == ident)


def test_a_groom_sets_a_bugs_theme_and_rank_alone(tmp_path: Path, capsys) -> None:
    """626 R1: a bug's `Theme:` and `Priority:` lines are the only lines a groom may change of it;
    a nit, and a bug's words beside a theme, are still refused."""
    root = _registered(tmp_path)
    head = _git(root, "rev-parse", "HEAD")
    themed = BUG_C.replace("It does.", "Always.") + "Theme: drafts\n"
    cases = {
        "nit": (f"Set {D} Theme: other\n", f"{D} is a nit"),
        "bug's words": (f"Update {C}\n\n{themed}", f"{C} is a bug"),
    }
    for name, (text, said) in cases.items():
        code, report = _groom(root, capsys, text)
        assert code == 1, name
        assert any(said in r for r in report["refusals"]), (name, report["refusals"])
        assert _git(root, "rev-parse", "HEAD") == head, name
    code, report = _groom(root, capsys, f"Set {C} Theme: drafts\nSet {C} Priority: high\n")
    assert code == 0, report
    assert report["commit"] == f"Update {C}; {sdlc.GROOM_SUBJECT}"
    assert _message(root).splitlines()[0] == f"Update {C}; Groom register"
    bug = _entry_of(root, C)
    assert bug["fields"]["Theme"] == "drafts" and bug["fields"]["Priority"] == "high"
    assert bug["text"] == ["It does."]


def test_a_groom_takes_set_and_update_lines_together(tmp_path: Path, capsys) -> None:
    """626 R7: one edit file with a `Retire`, an `Update` whose entry adds a `Theme:`, and `Set`
    lines on two other ideas commits as one groom, each set entry an update."""
    e, f = "2026-10-05-1", "2026-10-06-1"
    idea_e = f"## [{e}] [idea] Print drafts\n\nOn paper.\n"
    idea_f = f"## [{f}] [idea] Sort drafts\n\nBy name.\n"
    root = _registered(tmp_path, f"# Inbox\n\n{IDEA_A}\n{IDEA_B}\n{idea_e}\n{idea_f}")
    text = (f"Retire {B}: superseded\nSet {e} Theme: drafts\nSet {f} Priority: low\n"
            f"Update {A}\n\n{REWORDED}Theme: drafts\n")  # fmt: skip
    code, report = _groom(root, capsys, text)
    assert code == 0, report
    assert report["commit"] == f"Retire {B}; Update {A}, {e}, {f}; Groom register"
    assert "Sdlc-Groomed: open=4 updated=3 retired=1" in _message(root).splitlines()
    assert _entry_of(root, A)["fields"]["Theme"] == "drafts"
    assert _entry_of(root, e)["fields"]["Theme"] == "drafts"
    assert _entry_of(root, f)["fields"]["Priority"] == "low"


def test_last_groom_on_each_backend(tmp_path: Path, capsys, gh) -> None:
    """R3: on the file backend, the newest first-parent commit whose trailers hold the groom's;
    on issues, `GROOM_RECORD`'s commit while the base branch still holds it."""
    root = _registered(tmp_path / "file")
    assert sdlc.last_groom(root, "main") is None
    _write(root, "notes.txt", "x\n")
    _git(root, "add", "-A")
    prose = ("-m", "Sdlc-Groomed: is a trailer the groom writes.", "-m", "More prose after it.")
    _git(root, "commit", "-q", "-m", "Mention it", *prose)
    assert sdlc.last_groom(root, "main") is None
    assert _groom(root, capsys)[0] == 0
    groomed = _git(root, "rev-parse", "HEAD")
    _commit(root, "Later", "2026-10-06")
    assert sdlc.last_groom(root, "main")["sha"] == groomed

    issues = _on_issues(tmp_path / "issues")
    assert sdlc.last_groom(issues, "main") is None
    record = sdlc.git_common_dir(issues) / sdlc.GROOM_RECORD
    head = _git(issues, "rev-parse", "HEAD")
    record.write_text(json.dumps({"sha": head, "at": "2026-10-06T00:00:00Z"}), encoding="utf-8")
    assert sdlc.last_groom(issues, "main") == {"sha": head, "date": "2026-10-06"}
    # A record whose commit the base branch no longer holds is no groom.
    _git(issues, "checkout", "-q", "-b", "gone")
    gone = _commit(issues, "Elsewhere", "2026-10-07")
    _git(issues, "checkout", "-q", "main")
    record.write_text(json.dumps({"sha": gone, "at": "2026-10-07T00:00:00Z"}), encoding="utf-8")
    assert sdlc.last_groom(issues, "main") is None


# ---------------------------------------------------------------- R14: on GitHub issues


def _on_issues(where: Path, nit: bool = False) -> Path:
    """A repo whose register is on GitHub issues, the fake GitHub holding IDEA_A and BUG_C, and,
    with `nit`, NIT_D on its theme's issue."""
    root = _repo(where, '[archive]\ntarget = "github"\n[git]\npush = []\n'
                       '[register]\nbackend = "issues"\n')  # fmt: skip
    _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
    sdlc._BASE_CONFIGS.clear()

    def issue(n: int, ident: str, text: str, label: str) -> dict:
        title = text.splitlines()[0].split("] ", 2)[-1]
        comment = {"body": sdlc.register_github.entry_comment(ident, text),
                   "author": {"login": "me"}, "authorAssociation": "OWNER",
                   "createdAt": f"2026-12-01T00:{n:04d}",
                   "url": f"https://github.com/o/r/issues/{n}#issuecomment-{n}"}  # fmt: skip
        return {"number": n, "title": title, "url": f"https://github.com/o/r/issues/{n}",
                "state": "OPEN", "labels": [{"name": label}],
                "body": f"<!-- sdlc:seed:{ident} -->\nsummary\n", "comments": [comment],
                "reason": None, "assignees": [], "blockedBy": []}  # fmt: skip

    state = {"issues": [issue(1, A, IDEA_A, "sdlc:idea"), issue(2, C, BUG_C, "sdlc:bug")],
             "calls": [], "clock": 100}  # fmt: skip
    if nit:
        holder = issue(3, D, NIT_D, "sdlc:nit")
        holder |= {"title": "Nits: docs", "body": "<!-- sdlc:nits:docs -->\nsummary\n",
                   "labels": [{"name": "sdlc:nit"}, {"name": "theme:docs"}]}  # fmt: skip
        state["issues"].append(holder)
    (where / "gh.json").write_text(json.dumps(state), encoding="utf-8")
    return root


def _gh_writes(where: Path) -> list[list[str]]:
    state = json.loads((where / "gh.json").read_text(encoding="utf-8"))
    verbs = (["issue", "create"], ["issue", "edit"], ["issue", "comment"], ["issue", "close"])
    return [c for c in state["calls"] if c[:2] in verbs or (c[:1] == ["api"] and "--method" in c)]


def test_a_groom_on_issues_is_recorded(tmp_path: Path, capsys, gh, monkeypatch) -> None:
    root = _on_issues(tmp_path)
    record = sdlc.git_common_dir(root) / sdlc.GROOM_RECORD
    # Refused: a bug's words are /sdlc:bug's. Nothing is written, the record included.
    code, report = _groom(root, capsys, f"Update {C}\n\n{BUG_C.replace('It does.', 'Always.')}")
    assert code == 1 and any(f"{C} is a bug" in r for r in report["refusals"]), report
    assert not record.exists() and _gh_writes(tmp_path) == []
    # GitHub fails on the first write: no record.
    monkeypatch.setenv("FAKE_GH_FAIL_AFTER", "1")
    code, report = _groom(root, capsys, f"Update {A}\n\n{REWORDED}")
    assert code == 1, report
    assert not record.exists()
    monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
    # The rerun finishes it, and records the groom once every write is done.
    code, report = _groom(root, capsys, f"Update {A}\n\n{REWORDED}")
    assert code == 0, report
    head = _git(root, "rev-parse", "main")
    assert json.loads(record.read_text(encoding="utf-8"))["sha"] == head
    assert sdlc.last_groom(root, "main")["sha"] == head
    # With no edits it writes only the record.
    writes = len(_gh_writes(tmp_path))
    record.unlink()
    later = _commit(root, "Later", "2026-10-08")
    code, report = _groom(root, capsys)
    assert code == 0, report
    assert report["commit"] is None and len(_gh_writes(tmp_path)) == writes
    assert sdlc.last_groom(root, "main")["sha"] == later


def test_a_groom_on_issues_sets_a_theme(tmp_path: Path, capsys, gh) -> None:
    """626 R12: a groom sets a bug's theme on its issue through the same backend, and a refused
    nit's theme writes nothing on GitHub and no record."""
    root = _on_issues(tmp_path, nit=True)
    record = sdlc.git_common_dir(root) / sdlc.GROOM_RECORD
    assert D in [e["id"] for e in sdlc.inbox_entries(root)]
    code, report = _groom(root, capsys, f"Set {D} Theme: other\n")
    assert code == 1 and any(f"{D} is a nit" in r for r in report["refusals"]), report
    assert not record.exists() and _gh_writes(tmp_path) == []
    code, report = _groom(root, capsys, f"Set {C} Theme: drafts\n")
    assert code == 0, report
    assert _gh_writes(tmp_path) and record.exists()
    issue = next(i for i in json.loads((tmp_path / "gh.json").read_text("utf-8"))["issues"]
                 if i["number"] == 2)  # fmt: skip
    assert "theme:drafts" in [label["name"] for label in issue["labels"]]
    assert _entry_of(root, C)["fields"]["Theme"] == "drafts"


# ---------------------------------------------------------------- history


def _seed(ident: str, title: str, *cited: str, tag: str = "idea") -> str:
    """An entry citing each of `cited`: a path as itself, a name as `name()`."""
    words = ", ".join(f"`{c}`" if "/" in c or "." in c else f"`{c}()`" for c in cited)
    extra = "\nSeverity: high\n" if tag == "bug" else ""
    if tag == "nit":
        extra = "\nTheme: docs\nCost: S\nValue: low\nRaised by: 001-x (docs)\n"
    return f"## [{ident}] [{tag}] {title}\n\nIt touches {words or 'nothing'}.\n{extra}\n"


def _land(root: Path, name: str, when: str, edits: dict[str, str | None], said: str = "") -> str:
    """A change landed as close lands one: its own commit holding its intent and `edits` (None
    deletes the path), then `Close <name>` removing its folder. The `Close` commit's sha."""
    nid, slug = name.split("-", 1)
    _write(root, f".sdlc/work/{name}/intent.md",
           f"---\nid: {nid}\nslug: {slug}\ntier: 1\nstage: shipped\ncreated: {when}\n---\n\n"
           f"# {nid} — {slug}\n\n{said}\n")  # fmt: skip
    for path, text in edits.items():
        if text is None:
            (root / path).unlink()
        else:
            _write(root, path, text)
    _commit(root, f"Build {name}", when)
    _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")
    return _commit(root, f"Close {name}", when)


def _drop(root: Path, name: str, when: str) -> None:
    """A `Drop <name>` record: a merge that keeps main's tree."""
    _git(root, "checkout", "-q", "-b", name)
    _write(root, f".sdlc/work/{name}/intent.md", "---\nid: 9\n---\n")
    _commit(root, f"Work on {name}", when)
    _git(root, "checkout", "-q", "main")
    _git(root, "merge", "-q", "--no-ff", "-s", "ours", "-m", f"Drop {name}", name, when=when)


def _code(root: Path, *paths: str) -> None:
    for p in paths:
        _write(root, p, f"def {Path(p).stem}_fn():\n    return 1\n")


def _dated(monkeypatch, when: str | None) -> None:
    """The commits the script makes dated `when`, or now again with None."""
    for key in ("GIT_COMMITTER_DATE", "GIT_AUTHOR_DATE"):
        if when:
            monkeypatch.setenv(key, f"{when}T12:00:00")
        else:
            monkeypatch.delenv(key, raising=False)


def _due(root: Path) -> dict:
    sdlc._BASE_CONFIGS.clear()
    return sdlc.groom_due(root, sdlc.load_config(root)[0])


# ---------------------------------------------------------------- R4


Q, S, P = "2026-10-01-1", "2026-10-01-2", "2026-10-07-1"


def test_a_seed_is_read_from_its_newest_baseline(tmp_path: Path, capsys, monkeypatch) -> None:
    root = _repo(tmp_path, "[register]\ngroom_after_changes = 1\n")
    _code(root, "a.py", "b.py", "c.py")
    _commit(root, "Code", "2026-09-02")
    _write(root, INBOX, "# Inbox\n\n" + _seed(Q, "Q", "b.py") + _seed(S, "S", "c.py"))
    seeded = _commit(root, "Seed the register", "2026-10-02")
    _land(root, "001-one", "2026-10-03", {"a.py": "1\n", "b.py": "1\n", "c.py": "1\n"})
    _dated(monkeypatch, "2026-10-04")
    assert _groom(root, capsys)[0] == 0
    _dated(monkeypatch, None)
    groomed = _git(root, "rev-parse", "HEAD")
    _land(root, "002-two", "2026-10-05", {"a.py": "2\n", "b.py": "2\n", "c.py": "2\n"})
    text = (root / INBOX).read_text(encoding="utf-8")
    _write(root, INBOX, text.replace("] Q\n\nIt touches", "] Q\n\nNow it touches"))
    updated = _commit(root, f"Update {Q}", "2026-10-06")
    _write(root, INBOX, (root / INBOX).read_text(encoding="utf-8") + _seed(P, "P", "a.py"))
    _commit(root, "Seed more", "2026-10-07")
    _land(root, "003-three", "2026-10-08", {"a.py": "3\n"})

    entries = sdlc.inbox_entries(root)
    got = sdlc.seed_baselines(root, "main", entries, sdlc.last_groom(root, "main"))
    # P's filing is read from the last commit before its day: one landed on its day counts.
    assert {k: (v["from"], v["sha"]) for k, v in got.items()} == {
        Q: ("updated", updated), S: ("groomed", groomed), P: ("filed", updated),
    }  # fmt: skip
    assert got[Q]["date"] == "2026-10-06" and got[S]["date"] == "2026-10-04"
    assert seeded not in {v["sha"] for v in got.values()}
    # Q, reworded after 001 and 002 touched b.py, never counts them; S counts 002, P counts 003.
    assert _due(root)["moved"] == [S, P]


# ---------------------------------------------------------------- R8, R9, R15: when it's due

X = "2026-10-10-1"


def _rule_repo(
    where: Path,
    threshold: int,
    *,
    before: int = 0,
    after: int = 0,
    moved: bool = True,
    claim: bool = False,
    drops: int = 0,
) -> Path:
    """Seed X, citing `x.py` and `x_fn()`, filed on its day between `before` changes and `after`
    changes, each touching `x.py` (or `y.py`, unless `moved`), and `drops` dropped changes."""
    root = _repo(where, f"[register]\ngroom_after_changes = {threshold}\n")
    _code(root, "x.py", "y.py")
    _commit(root, "Code", "2026-09-02")
    for i in range(before):
        _land(root, f"{100 + i}-early", "2026-09-10", {"x.py": f"{i}\n"})
    _write(root, INBOX, "# Inbox\n\n" + _seed(X, "X", "x.py", "x_fn"))
    _commit(root, f"File {X}", "2026-10-10")
    for i in range(after):
        _land(root, f"{200 + i}-late", "2026-10-11", {"x.py" if moved else "y.py": f"{i}\n"})
    for i in range(drops):
        _drop(root, f"{300 + i}-gone", "2026-10-12")
    if claim:
        _claim(root, X)
    return root


def test_groom_due_rule(tmp_path: Path, capsys, monkeypatch) -> None:
    cases = {
        "below the threshold": (dict(after=2), 3, False),
        "at it, no seed moved": (dict(after=2, moved=False), 2, False),
        "at it, one moved": (dict(after=2), 2, True),
        "moved but claimed": (dict(after=2, claim=True), 2, False),
        "a new host": (dict(before=3), 2, False),
        "a dropped change": (dict(after=1, drops=1), 2, False),
        "turned off": (dict(after=3), 0, False),
    }
    for name, (shape, threshold, due) in cases.items():
        root = _rule_repo(tmp_path / name.replace(" ", "-"), threshold, **shape)
        said = _due(root)
        assert said["due"] is due, (name, said)
        if due:
            assert said["moved"] == [X] and "2 changes" in said["why"], said
    # A groom resets the count, and its own commit adds nothing to it.
    root = _rule_repo(tmp_path / "groomed", 1, after=1)
    assert _due(root)["due"]
    _dated(monkeypatch, "2026-10-13")
    assert _groom(root, capsys)[0] == 0
    _dated(monkeypatch, None)
    assert _due(root) | {"why": None} == {"due": False, "why": None, "count": 0, "moved": []}
    _land(root, "400-after", "2026-10-14", {"x.py": "after\n"})
    assert _due(root)["due"]


def _calls(monkeypatch) -> list[tuple[str, ...]]:
    """Every `_git` call the script makes from here, as its args."""
    seen: list[tuple[str, ...]] = []
    real = sdlc._git

    def counted(root: Path, *args: str) -> str | None:
        seen.append(args)
        return real(root, *args)

    monkeypatch.setattr(sdlc, "_git", counted)
    return seen


def _many(where: Path, seeds: int, changes: int, threshold: int = 1) -> Path:
    """`seeds` seeds, each citing `x.py` and a name of its own that `x.py` defines, and `changes`
    changes after them, each touching `x.py`."""
    root = _repo(where, f"[register]\ngroom_after_changes = {threshold}\n")
    defs = "".join(f"def f{n}():\n    return {n}\n" for n in range(seeds))
    _write(root, "x.py", defs)
    _commit(root, "Code", "2026-09-02")
    ids = [f"2026-10-10-{n + 1}" for n in range(seeds)]
    _write(root, INBOX, "# Inbox\n\n" + "".join(
        _seed(i, f"S{i}", "x.py", f"f{n}") for n, i in enumerate(ids)))  # fmt: skip
    _commit(root, f"File {', '.join(ids)}", "2026-10-10")
    for n in range(changes):
        _land(root, f"{200 + n}-late", "2026-10-11", {"x.py": f"{defs}# {n}\n"})
    return root


def test_groom_due_costs_the_same_for_any_register(tmp_path: Path, monkeypatch) -> None:
    small, big = _many(tmp_path / "small", 2, 20), _many(tmp_path / "big", 30, 40)
    counts = []
    for root in (small, big):
        seen = _calls(monkeypatch)
        assert _due(root)["due"]
        counts.append(len(seen))
        # Never a diff's content: paths and names alone.
        assert not [c for c in seen if "diff" in c or {"-p", "--patch", "-G", "-S"} & set(c)]
        monkeypatch.undo()
    assert counts[0] == counts[1], counts
    # Below the threshold it stops at the count.
    quiet = _many(tmp_path / "quiet", 2, 3, threshold=5)
    seen = _calls(monkeypatch)
    assert not _due(quiet)["due"]
    assert not [c for c in seen if {"ls-tree", "grep", "diff", "worktree"} & set(c)], seen


# ---------------------------------------------------------------- the groom fixture

GA, GB, GC, GD, GE, GF = (
    "2026-10-01-1", "2026-10-01-2", "2026-10-02-1", "2026-10-03-1", "2026-10-04-1",
    "2026-10-04-2",
)  # fmt: skip
STORE = "def reopen_draft():\n    return 1\n\n\ndef save_draft():\n    return 2\n"
LEGACY = "src/légacy.py"


def _groomed_repo(where: Path, threshold: int = 2) -> Path:
    """The groom fixture: A cites a file and a name 001 renames; B cites what nothing touches, a
    bare `plan.md` among it, which 001 lands in its own folder; C, a bug, cites a file 002
    deletes; D, a nit, a non-ASCII path 002 edits; E cites what 001 touches, but an open change
    takes it; F cites nothing, and 001's intent names it."""
    root = _repo(where, f"[register]\ngroom_after_changes = {threshold}\n")
    _write(root, "drafts/store.py", STORE)
    _write(root, "drafts/view.py", "def show_draft():\n    return 3\n")
    _write(root, "drafts/plan.md", "# Plan\n")
    _write(root, "drafts/old.py", "OLD = 1\n")
    _write(root, LEGACY, "LEGACY = 1\n")
    _commit(root, "Code", "2026-09-02")
    # Before any seed: never counted against one.
    _land(root, "010-early", "2026-09-03", {"drafts/view.py": "def show_draft():\n    return 4\n"})
    nit = (f"## [{GD}] [nit] Name the legacy module\n\nTheme: docs\nPaths: `{LEGACY}`\nCost: S\n"
           "Value: low\nRaised by: 001-x (docs)\n\nIt has no docstring.\n\n")  # fmt: skip
    _write(root, INBOX, "# Inbox\n\n" + "".join([
        _seed(GA, "Reopen drafts", "drafts/store.py", "reopen_draft"),
        _seed(GB, "Show drafts", "drafts/view.py", "plan.md", "show_draft"),
        _seed(GC, "Old drafts crash", "drafts/old.py", tag="bug"), nit,
        _seed(GE, "Edit drafts", "drafts/store.py"), _seed(GF, "Tag drafts"),
    ]))  # fmt: skip
    _commit(root, f"File {GA}, {GB}, {GC}, {GD}, {GE}, {GF}", "2026-10-05")
    renamed = STORE.replace("reopen_draft", "open_draft")
    _land(root, "001-edit-store", "2026-10-06",
          {"drafts/store.py": renamed, ".sdlc/work/001-edit-store/plan.md": "# Plan\n"},
          said=f"Leaves {GF} for later.")  # fmt: skip
    _land(root, "002-clean-up", "2026-10-07", {"drafts/old.py": None, LEGACY: "LEGACY = 2\n"})
    _claim(root, GE)
    sdlc._BASE_CONFIGS.clear()
    return root


def _status(root: Path, capsys, monkeypatch) -> str:
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    capsys.readouterr()
    sdlc._BASE_CONFIGS.clear()
    sdlc.main()
    return capsys.readouterr().out


# ---------------------------------------------------------------- R10


def test_status_says_groom_due(tmp_path: Path, capsys, monkeypatch) -> None:
    due = _status(_groomed_repo(tmp_path / "due"), capsys, monkeypatch)
    quiet = _status(_groomed_repo(tmp_path / "quiet", threshold=3), capsys, monkeypatch)
    line = next((ln for ln in due.splitlines() if ln.startswith("■ Groom due: ")), None)
    assert line == ("■ Groom due: 2 changes landed since 2026-10-01, with none yet, and 3 open "
                    "seeds cite code that moved  /sdlc:idea --groom"), due  # fmt: skip
    assert "Groom due" not in quiet
    # Never a problem: the same count either way.
    problems = [next(ln for ln in out.splitlines() if ln.startswith("■ Problems:"))
                for out in (due, quiet)]  # fmt: skip
    assert problems[0] == problems[1]
    # Right after the retro lines, in the nudge block, before the problems.
    assert due.index("■ Groom due") < due.index("■ Problems:")


# ---------------------------------------------------------------- R5, R6, R7, R11


def _report(root: Path, capsys, groups: list[str] | None = None) -> tuple[int, dict | None]:
    capsys.readouterr()
    sdlc._BASE_CONFIGS.clear()
    code = sdlc.cmd_groom(root, groups or [])
    out = capsys.readouterr().out
    return code, json.loads(out) if out.strip() else None


def test_groom_reports_what_moved(tmp_path: Path, capsys) -> None:
    root = _groomed_repo(tmp_path)
    code, report = _report(root, capsys)
    assert code == 0
    seeds = {s["id"]: s for s in report["seeds"]}
    assert list(seeds) == [GA, GB, GC, GD, GE, GF]
    changed = {i: [(c["change"], c["paths"]) for c in s["changes"]] for i, s in seeds.items()}
    assert changed == {
        GA: [("001-edit-store", ["drafts/store.py"])], GB: [],
        GC: [("002-clean-up", ["drafts/old.py"])], GD: [("002-clean-up", [LEGACY])],
        GE: [("001-edit-store", ["drafts/store.py"])], GF: [],
    }  # fmt: skip
    assert {i: s["moved"] for i, s in seeds.items()} == {
        GA: True, GB: False, GC: True, GD: True, GE: True, GF: True,
    }  # fmt: skip
    assert seeds[GA]["names_touched"] == ["reopen_draft"] and seeds[GB]["names_touched"] == []
    assert seeds[GA]["gone"] == ["reopen_draft"] and seeds[GC]["gone"] == ["drafts/old.py"]
    assert seeds[GB]["gone"] == []
    assert seeds[GF]["named_by"] == ["001-edit-store"] and seeds[GA]["named_by"] == []
    assert seeds[GE]["taken_by"].endswith("-reopen-drafts") and seeds[GA]["taken_by"] is None
    assert seeds[GA]["cites"] == {"paths": ["drafts/store.py"], "names": ["reopen_draft"]}
    assert seeds[GC]["kind"] == "bug" and seeds[GD]["kind"] == "nit"
    filed = _git(root, "log", "--format=%H", "-1", "--grep=^File ")
    assert seeds[GA]["baseline"] == {"sha": filed, "date": "2026-10-05", "from": "filed"}
    assert seeds[GA]["title"] == "Reopen drafts" and isinstance(seeds[GA]["age_days"], int)
    assert report["shared"] == [{"path": "drafts/store.py", "ids": [GA, GE]}]
    assert report["last_groom"] is None and report["factory"] is False
    assert report["due"]["due"] is True


def test_a_change_folder_or_the_register_never_moves_a_seed(tmp_path: Path, capsys) -> None:
    """A landed change's own folder and the register sit under `.sdlc/work/`: a seed citing a
    bare `plan.md` or `inbox.md` is never moved by them, only a seed citing that very path is."""
    root = _repo(tmp_path, "[register]\ngroom_after_changes = 1\n")
    _code(root, "docs/plan.md")
    _commit(root, "Code", "2026-09-02")
    bare, own = "2026-10-01-1", "2026-10-01-2"
    _write(root, INBOX, "# Inbox\n\n" + _seed(bare, "Bare", "plan.md") + _seed(own, "Own", INBOX)
           + _seed("2026-10-01-3", "Inbox", "inbox.md"))  # fmt: skip
    _commit(root, "File them", "2026-10-02")
    _write(root, INBOX, (root / INBOX).read_text(encoding="utf-8") + _seed("2026-10-03-1", "N"))
    _commit(root, "File 2026-10-03-1", "2026-10-03")
    _land(root, "001-planned", "2026-10-04",
          {".sdlc/work/001-planned/plan.md": "# Plan\n"})  # fmt: skip
    seeds = {s["id"]: s for s in _report(root, capsys)[1]["seeds"]}
    assert seeds[bare]["changes"] == [] and seeds["2026-10-01-3"]["changes"] == []
    assert seeds[own]["changes"] == [{"change": "001-planned", "paths": [INBOX]}]
    assert _due(root)["moved"] == [own]


def test_groom_writes_nothing(tmp_path: Path, capsys, gh) -> None:
    def state(root: Path) -> tuple:
        common = sdlc.git_common_dir(root)
        files = sorted(
            (p.relative_to(common).as_posix(), p.stat().st_mtime_ns)
            for p in common.rglob("*") if p.is_file()
        )  # fmt: skip
        # `--no-optional-locks`: this reading never refreshes the index itself.
        return (_git(root, "--no-optional-locks", "status", "--porcelain", "--ignored"),
                _git(root, "ls-files", "-s"), _git(root, "for-each-ref"), files)  # fmt: skip

    root = _groomed_repo(tmp_path / "file")
    before = state(root)
    code, report = _report(root, capsys, [f"{GA} {GB}"])
    # 626 R4: its themeless and unranked parts read too, and still write nothing.
    assert code == 0 and report["themeless"] and report["unranked"]
    assert state(root) == before
    issues = _on_issues(tmp_path)
    before = state(issues)
    code, report = _report(issues, capsys)
    assert code == 0 and report["themeless"] and report["unranked"]
    copy = (sdlc.register_github.REGISTER_CACHE, sdlc.register_github.REGISTER_LOCK)
    assert [f for f in state(issues)[3] if f[0] not in copy] == [
        f for f in before[3] if f[0] not in copy
    ]
    assert state(issues)[:3] == before[:3]


def test_groom_names_each_groups_command(tmp_path: Path, capsys, monkeypatch) -> None:
    root = _groomed_repo(tmp_path)
    for factory in (False, True):
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home, on=factory: (on, None))
        code, report = _report(root, capsys, [f"{GA} {GB}", GF])
        assert code == 0
        rows = {e["id"]: {"id": e["id"], "title": e["title"], "issues": sdlc.entry_issues(e)}
                for e in sdlc.inbox_entries(root)}  # fmt: skip
        want = [sdlc.seed_command([rows[i] for i in ids], *sdlc.seed_context(root))
                for ids in ([GA, GB], [GF])]  # fmt: skip
        assert [g["command"] for g in report["groups"]] == want
        assert [g["ids"] for g in report["groups"]] == [[GA, GB], [GF]]
        assert want[0] == (
            f"/sdlc-factory:build {GA} {GB}" if factory else f"/sdlc:intent {GA} {GB}"
        )
    capsys.readouterr()
    assert sdlc.cmd_groom(root, [f"{GA} 2026-12-01-9"]) == 1
    said = capsys.readouterr()
    assert said.out == "" and "2026-12-01-9" in said.err


def test_status_moved_is_within_groom_moved(tmp_path: Path, capsys) -> None:
    root = _groomed_repo(tmp_path)
    due = _due(root)
    assert due["moved"]
    seeds = {s["id"]: s for s in _report(root, capsys)[1]["seeds"]}
    assert all(seeds[i]["moved"] for i in due["moved"])


# ---------------------------------------------------------------- 626: themes and the unranked


def test_groom_lists_every_themeless_seed(tmp_path: Path, capsys) -> None:
    """626 R2: `themeless` is every open idea and bug with no theme that no change takes and that
    isn't tagged `[building]`, moved or not; `themes` counts each theme, a nit's included."""
    root = _groomed_repo(tmp_path)
    themed, built = "2026-10-08-1", "2026-10-08-2"
    _write(root, INBOX, (root / INBOX).read_text(encoding="utf-8")
           + f"## [{themed}] [idea] Merge drafts\n\nTwo into one.\n\nTheme: drafts\n\n"
           + f"## [{built}] [building] Rename drafts\n\nA new name.\n")  # fmt: skip
    _commit(root, f"File {themed}, {built}", "2026-10-08")
    code, report = _report(root, capsys)
    assert code == 0
    seeds = {s["id"]: s for s in report["seeds"]}
    assert seeds[GA]["moved"] and not seeds[GB]["moved"] and seeds[GC]["kind"] == "bug"
    assert report["themeless"] == [GA, GB, GC, GF]
    assert report["themes"] == {"docs": 1, "drafts": 1}
    assert seeds[themed]["theme"] == "drafts" and seeds[GA]["theme"] is None
    assert seeds[GA]["priority"] is None


def test_groom_lists_the_unranked_as_status_does(tmp_path: Path, capsys) -> None:
    """626 R3: `unranked` is status's *Needs a decision* less every seed with a `Priority:` line,
    each with the open milestones that group it; `open_milestones` names each open milestone."""
    ids = [f"2026-10-0{n}-1" for n in range(1, 10)]
    first, second, med, low, high, bug, waits, plain, claimed = ids

    def idea(ident: str, title: str, *lines: str) -> str:
        extra = "".join(f"{ln}\n" for ln in lines)
        return f"## [{ident}] [idea] {title}\n\nWhy it's worth doing.\n{extra}\n"

    root = _registered(tmp_path, "# Inbox\n\n" + "".join([
        idea(first, "Reopen drafts"), idea(second, "Share drafts"),
        idea(med, "Sync drafts", "Priority: med"), idea(low, "Merge drafts", "Priority: low"),
        idea(high, "Print drafts", "Priority: high"),
        f"## [{bug}] [bug] Drafts lose their title\n\nThey do.\n\nSeverity: high\n\n",
        idea(waits, "Sort drafts", 'After: "Tag drafts"'), idea(plain, "Tag drafts"),
        idea(claimed, "Edit drafts"),
    ]))  # fmt: skip
    _write(root, ".sdlc/DIRECTION.md", "# Direction\n\n## Milestones\n\n### M1. Drafts reopen\n\n"
           f"What's true when it's done.\n\nGroups: {first}, {second}\n\n")  # fmt: skip
    _commit(root, "Direction", "2026-10-10")
    _claim(root, claimed)
    code, report = _report(root, capsys)
    assert code == 0
    listed = [u["id"] for u in report["unranked"]]
    assert listed == [second, plain]
    a = sdlc.analyze(root)
    found = sdlc.next_up(root, sdlc.load_config(root)[0], a["holding"], date.today())
    assert listed == [i["id"] for i in found["items"]
                      if i["group"] == "decide" and i["priority"] is None]  # fmt: skip
    rows = {u["id"]: u for u in report["unranked"]}
    assert rows[second]["milestones"] == ["M1"] and rows[plain]["milestones"] == []
    assert rows[second]["title"] == "Share drafts" and rows[second]["kind"] == "idea"
    assert isinstance(rows[second]["age_days"], int)
    assert [m["id"] for m in report["open_milestones"]] == ["M1"]
    assert report["open_milestones"][0]["name"]
