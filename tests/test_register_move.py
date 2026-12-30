"""A register moved to GitHub issues in one approved step (589): `sdlc.py register --to github`,
which files every entry of the base branch's `.sdlc/work/inbox.md` under its own id through
`scripts/register_github.py`, then commits the file's removal and `[register] backend = "issues"`
as one commit, or proposes it through a pull request where `[git] land` is `"pr"`.

GitHub is the fake `gh` in `tests/conftest.py`, and the remote the bare repo of
`test_pull_request.py`, so these run offline."""

from __future__ import annotations

import json
import tomllib
from pathlib import Path

import pytest
import test_pull_request as pr
import test_record_pull_request as rec
import test_register_github as rg

sdlc = rg.sdlc
fake, remote = pr.fake, pr.remote


# ---------------------------------------------------------------- R10


CONFIGS = {
    "replaced": (
        '# ours\r\n[archive]\r\ntarget = "github"  # where\r\n\r\n[register]\r\n'
        'backend = "file"  # for now\r\n\r\n[git]\r\npush = []\r\n',
        '# ours\r\n[archive]\r\ntarget = "github"  # where\r\n\r\n[register]\r\n'
        'backend = "issues"  # for now\r\n\r\n[git]\r\npush = []\r\n',
    ),
    "added": (
        '[archive]\ntarget = "github"\n\n[register]\n# kept\n\n[git]\npush = []\n',
        '[archive]\ntarget = "github"\n\n[register]\nbackend = "issues"\n# kept\n\n[git]\n'
        "push = []\n",
    ),
    "appended": (
        '[archive]\ntarget = "github"\n# the end, no newline',
        '[archive]\ntarget = "github"\n# the end, no newline\n\n[register]\nbackend = "issues"\n',
    ),
}


@pytest.mark.portable
@pytest.mark.parametrize("shape", sorted(CONFIGS))
def test_the_config_edit_keeps_every_other_byte(shape) -> None:
    """R10: one line replaced or added, or the table appended, every other byte kept, line endings
    and comments included; and what it gives parses to the same config but `register.backend`."""
    was, wanted = CONFIGS[shape]
    made, why = sdlc._backend_edit(was)
    assert why is None and made == wanted
    assert tomllib.loads(made) == {**tomllib.loads(was), "register": {"backend": "issues"}}


@pytest.mark.portable
@pytest.mark.parametrize(
    "was",
    [
        'register.backend = "file"\n[archive]\ntarget = "github"\n',
        'register = { backend = "file" }\n',
        "[register\n",
    ],
    ids=["dotted", "inline", "unparsed"],
)
def test_a_config_edit_that_would_say_more_is_refused(was) -> None:
    """R10: a shape one line can't change alone is refused, never written."""
    made, why = sdlc._backend_edit(was)
    assert made is None and "config.toml" in why


# ---------------------------------------------------------------- a local move: its helpers

REGISTER = ".sdlc/work/inbox.md"
CONFIG = ".sdlc/config.toml"
IDS = ["2026-12-01-1", "2026-12-01-2", "2026-12-01-3", "2026-12-01-4"]


def _local(tmp_path: Path, text: str | None = rg.FILE_TEXT, **repo) -> Path:
    """A repo on the GitHub tracker, its register a file on `main` holding `text`, and the fake
    GitHub holding no issue."""
    root = rg._repo(tmp_path, repo.pop("backend", "file"), **repo)
    if text is not None:
        (root / REGISTER).parent.mkdir(parents=True, exist_ok=True)
        (root / REGISTER).write_text(text, encoding="utf-8", newline="\n")
        rg._git(root, "add", "-A")
        rg._git(root, "commit", "-q", "-m", "the register")
    rg._seeded(tmp_path, [])
    return root


def _move(root: Path, capsys, **flags) -> tuple[int, dict]:
    """`register --to github`, as setup's side file runs it."""
    capsys.readouterr()
    code = sdlc.cmd_register_move(root, "github", **flags)
    return code, json.loads(capsys.readouterr().out)


def _check(root: Path, capsys) -> dict:
    code, out = _move(root, capsys, check_only=True)
    assert code == 0, out["refusals"]
    return out


def _yes(root: Path, capsys) -> dict:
    """The run a yes covers: `--check`, then the run, given the key its question named."""
    code, out = _move(root, capsys, approved=_check(root, capsys)["approves"])
    assert code == 0, out
    return out


def _sends(root: Path) -> dict:
    path = sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_SENDS
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def _markers(state: dict) -> list[str]:
    """Every entry marker the fake GitHub holds, once per comment that holds one."""
    found = []
    for issue in state["issues"]:
        for c in issue["comments"]:
            m = sdlc.register_github.MARK_RE.match(c["body"].partition("\n")[0])
            if m and m.group(1) == "entry":
                found.append(m.group(2))
    return sorted(found)


def _kept(root: Path) -> tuple[str, str]:
    return rg._git(root, "rev-parse", "HEAD"), rg._git(root, "status", "--porcelain")


# ---------------------------------------------------------------- R1, R2


def test_the_check_lists_every_entry_and_writes_nothing(tmp_path, gh, capsys) -> None:
    """R1: every entry, where it goes and what is done with it; nothing written but the reading."""
    root = _local(tmp_path)
    before = _kept(root)
    out = _check(root, capsys)
    assert rg._writes(gh()) == [] and _kept(root) == before
    assert not (sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_SENDS).exists()
    assert [(e["id"], e["kind"], e["goes"], e["action"]) for e in out["entries"]] == [
        (IDS[0], "idea", "own issue", "file"), (IDS[1], "bug", "own issue", "file"),
        (IDS[2], "nit", "Nits: docs", "file"), (IDS[3], "nit", "Nits: docs", "file"),
    ]  # fmt: skip
    assert out["entries"][0]["title"] == "Reopen drafts"
    assert out["already"] == [] and out["notes"] == [] and out["refusals"] == []
    assert '+backend = "issues"' in out["config"] and '-backend = "file"' in out["config"]
    assert out["land"] == "local" and out["subject"] == sdlc.MOVE_SUBJECT
    assert out["question"].endswith("? (yes / no)") and out["approves"] and out["preview"]


def test_the_preview_says_where_entries_go_and_who_reads_them(tmp_path, gh, capsys) -> None:
    """R2: the repo, that each entry is a comment anyone who sees the repo reads, that the local
    notes stay; cut past 40 lines, naming where the rest is."""
    root = _local(tmp_path)
    shown = _check(root, capsys)["preview"]
    assert "o/r" in shown and "everyone, if it is public" in shown
    assert "comment" in shown and "readable by anyone who can see" in shown
    assert "design notes kept locally stay local" in shown.lower() and "nothing posts" in shown
    assert all(i in shown for i in IDS)
    many = "# Register\n" + "".join(
        f"\n## [2026-12-02-{n}] [idea] Seed {n}\n\nWhy {n}.\n" for n in range(1, 61)
    )
    root = _local(tmp_path / "many", many)
    lines = _check(root, capsys)["preview"].splitlines()
    assert len(lines) == sdlc.PREVIEW_LINES + 1
    assert lines[-1].startswith("… ") and "--check" in lines[-1]


# ---------------------------------------------------------------- R3, R4


def _from_a_worktree(root: Path, tmp_path: Path, monkeypatch) -> Path:
    tree = root / ".claude" / "worktrees" / "001-thing"
    rg._git(root, "worktree", "add", "-q", "-b", "001-thing", str(tree))
    return tree


def _off_the_base(root: Path, tmp_path: Path, monkeypatch) -> Path:
    rg._git(root, "checkout", "-q", "-b", "other")
    return root


def _dirty(root: Path, tmp_path: Path, monkeypatch) -> Path:
    (root / ".gitignore").write_text("changed\n", encoding="utf-8")
    return root


def _unreadable(root: Path, tmp_path: Path, monkeypatch) -> Path:
    monkeypatch.setenv("FAKE_GH_FAIL", "all")
    return root


def _clashing(root: Path, tmp_path: Path, monkeypatch) -> Path:
    held = rg._holders()
    held[0]["comments"][0]["body"] = sdlc.register_github.entry_comment(
        IDS[0], rg.IDEA.replace("Reopen drafts", "Someone else's")
    )
    rg._seeded(tmp_path, held[:1])
    return root


def _too_long(root: Path, tmp_path: Path, monkeypatch) -> Path:
    text = rg.FILE_TEXT.replace("closed.\n", "closed.\n" + "x" * 20001 + "\n", 1)
    (root / REGISTER).write_text(text, encoding="utf-8")
    rg._git(root, "commit", "-q", "-am", "a long one")
    return root


REFUSED = {
    "not-github": (None, "archive.target"),
    "on-issues": (None, "already"),
    "dirty": (_dirty, "uncommitted"),
    "off-base": (_off_the_base, "isn't on main"),
    "worktree": (_from_a_worktree, "main checkout"),
    "unreadable": (_unreadable, "GitHub couldn't be read"),
    "clash": (_clashing, IDS[0]),
    "unreadable-back": (_too_long, IDS[0]),
}


@pytest.mark.parametrize("case", sorted(REFUSED))
def test_a_refused_move_writes_nothing(tmp_path, gh, capsys, monkeypatch, case) -> None:
    """R3: each refusal, said by the check and by the run alike, before anything is filed: no
    write on GitHub, `HEAD` where it was and the checkout as it was."""
    repo = {"not-github": {"target": "none"}, "on-issues": {"backend": "issues"}}.get(case, {})
    root = _local(tmp_path, **repo)
    how, said = REFUSED[case]
    where = how(root, tmp_path, monkeypatch) if how else root
    before = _kept(root)
    for flags in ({"check_only": True}, {"approved": "any"}):
        code, out = _move(where, capsys, **flags)
        assert code == 1 and any(said in r for r in out["refusals"]), out
        assert out["question"] is None and out["approves"] is None
    assert rg._writes(gh()) == [] and _kept(root) == before
    assert not _sends(root)


def test_a_key_from_another_register_is_refused(tmp_path, gh, capsys) -> None:
    """R4: a yes given on one register covers no other: an entry changed on the base branch since
    the check is refused before anything is written, and the check asks again."""
    root = _local(tmp_path)
    key = _check(root, capsys)["approves"]
    text = rg.FILE_TEXT.replace("Reopen drafts", "Reopen a draft")
    (root / REGISTER).write_text(text, encoding="utf-8")
    rg._git(root, "commit", "-q", "-am", "Update 2026-12-01-1")
    before = _kept(root)
    code, out = _move(root, capsys, approved=key)
    assert code == 1 and any("ask again" in r for r in out["refusals"]), out
    assert rg._writes(gh()) == [] and _kept(root) == before
    assert _check(root, capsys)["approves"] != key


# ---------------------------------------------------------------- R5, R6, R7


def test_a_move_files_every_entry_and_commits_once(tmp_path, gh, capsys) -> None:
    """R5: each entry under its own id, an idea and a bug on issues of their own, the nits on their
    theme's; then one commit of the two paths alone, which retires nothing."""
    root = _local(tmp_path)
    head = rg._git(root, "rev-parse", "HEAD")
    was = tomllib.loads((root / CONFIG).read_text(encoding="utf-8"))
    out = _yes(root, capsys)
    assert out["sha"] and out["refusals"] == []
    state = gh()
    assert _markers(state) == IDS
    issues = {i["title"]: i for i in state["issues"]}
    assert set(issues) == {"Reopen drafts", "Saving a draft loses its title", "Nits: docs"}
    assert issues["Reopen drafts"]["body"].startswith(f"<!-- sdlc:seed:{IDS[0]} -->")
    assert issues["Saving a draft loses its title"]["body"].startswith(f"<!-- sdlc:seed:{IDS[1]}")
    assert len([c for c in issues["Nits: docs"]["comments"]]) == 2
    assert rg._git(root, "rev-parse", "HEAD~1") == head
    assert rg._git(root, "log", "-1", "--format=%s") == sdlc.MOVE_SUBJECT
    shown = rg._git(root, "show", "--name-status", "--format=", "HEAD").splitlines()
    assert sorted(shown) == [f"D\t{REGISTER}", f"M\t{CONFIG}"]
    now = tomllib.loads((root / CONFIG).read_text(encoding="utf-8"))
    assert now == {**was, "register": {"backend": "issues"}}
    assert sdlc.retired_entries(root, "main") == []
    assert rg._git(root, "status", "--porcelain") == ""
    assert sdlc.register_of(root) is sdlc.register_github


def test_entries_after_a_move_read_as_the_file_did(tmp_path, gh, capsys) -> None:
    """R6: `entries` on issues prints what it printed on the file, and each `After:` naming a moved
    idea or bug is its issue's "blocked by" link."""
    root = _local(tmp_path)
    before = rg._entries_out(root, capsys)

    def read() -> list[tuple]:
        return [(e["id"], sdlc.entry_kind(e), e["title"], e["fields"])
                for e in sdlc.inbox_entries(root)]  # fmt: skip

    fields = read()
    _yes(root, capsys)
    assert rg._entries_out(root, capsys) == before
    assert read() == fields
    issues = {i["title"]: i for i in gh()["issues"]}
    idea = issues["Reopen drafts"]["number"]
    assert issues["Saving a draft loses its title"]["blockedBy"] == [idea]


def _claiming(root: Path) -> None:
    """An open change, its folder in the main checkout, building the idea and fixing the bug."""
    folder = root / ".sdlc" / "work" / "007-reopen"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(
        f"---\nid: 007\nslug: reopen\ntier: 1\nstage: build\nidea: {IDS[0]}\n"
        f"fixes: [{IDS[1]}]\norigin: self\n---\n\n# 007 — Reopen\n",
        encoding="utf-8",
    )


def test_a_claimed_entry_stays_claimed_after_a_move(tmp_path, gh, capsys) -> None:
    """R7: an entry an open change names on its `idea:` or `fixes:` line is still its after the
    move, and Next up says so as it did."""
    from datetime import date

    root = _local(tmp_path)
    _claiming(root)
    today = date(2026, 12, 25)

    def up() -> dict:
        return sdlc.next_up(root, sdlc.load_config(root)[0], sdlc.analyze(root, today)["holding"],
                            today)  # fmt: skip

    before = up()
    _yes(root, capsys)
    assert sorted(sdlc._open_claims(root)) == [(IDS[0], "007-reopen"), (IDS[1], "007-reopen")]
    held = {e["id"] for e in sdlc.inbox_entries(root)}
    assert {IDS[0], IDS[1]} <= held
    assert up() == before


def test_next_entry_never_reuses_a_moved_id(tmp_path, gh, capsys) -> None:
    """R7: the next id of a moved entry's day is past every moved one, and of another day past
    none of theirs."""
    root = _local(tmp_path)
    _yes(root, capsys)
    assert sdlc.next_entry_ids(root, "2026-12-01") == ["2026-12-01-5"]
    assert sdlc.next_entry_ids(root, "2026-12-02") == ["2026-12-02-1"]


# ---------------------------------------------------------------- R11, R13, R14


@pytest.mark.parametrize("text", [None, "# Register\n"], ids=["no-file", "empty"])
def test_a_move_with_no_entries_only_sets_the_key(tmp_path, gh, capsys, text) -> None:
    """R11: nothing to file, so nothing is; the commit sets the key, and takes out a tracked empty
    register."""
    root = _local(tmp_path, text)
    out = _yes(root, capsys)
    assert out["entries"] == [] and rg._writes(gh()) == []
    shown = sorted(rg._git(root, "show", "--name-status", "--format=", "HEAD").splitlines())
    assert shown == ([f"D\t{REGISTER}"] if text else []) + [f"M\t{CONFIG}"]
    assert sdlc.register_of(root) is sdlc.register_github


def test_no_leftover_is_named_after_a_move(tmp_path, gh, capsys, monkeypatch) -> None:
    """R13: the file is gone with the move, so nothing names it."""
    root = _local(tmp_path)
    _yes(root, capsys)
    assert sdlc.leftover_register(root) is None
    assert not [p for p in sdlc.analyze(root)["problems"] if p["kind"] == "register"]
    assert "still holds" not in rg._status(root, capsys, monkeypatch)


def test_local_notes_stay_and_are_read_after_a_move(tmp_path, gh, capsys) -> None:
    """R14: a seed's design notes are named by the check, posted nowhere, and still read by
    `entries --notes` once the register is on issues."""
    root = _local(tmp_path)
    notes = sdlc.filed_notes(root, IDS[0])
    sdlc.write_notes(notes, "Keep the draft's history.\n")
    assert _check(root, capsys)["notes"] == [IDS[0]]
    _yes(root, capsys)
    sent = [c for c in gh()["calls"] if any("<!-- sdlc:notes:" in a for a in c)]
    bodies = [c["body"] for i in gh()["issues"] for c in i["comments"]]
    assert not sent and not any("<!-- sdlc:notes:" in b for b in bodies)
    capsys.readouterr()
    assert sdlc.cmd_entries(root, [], notes=IDS[0]) == 0
    assert capsys.readouterr().out == "Keep the draft's history.\n"


# ---------------------------------------------------------------- R8, R9


def test_a_move_never_renames_an_entry(tmp_path, gh, capsys, monkeypatch) -> None:
    """R8: an id GitHub holds under a second comment once filing is done is refused, both comments
    named, and nothing is renamed or committed."""
    root = _local(tmp_path)
    post = sdlc.register_github._Run.post

    def twice(run, ident, text, entry):
        why = post(run, ident, text, entry)
        if ident == IDS[0]:
            state = gh()
            (holder,) = [i for i in state["issues"] if i["title"] == "Reopen drafts"]
            earlier = rg._comment(holder["number"], 7, sdlc.register_github.entry_comment(
                IDS[0], rg.IDEA.replace("Reopen drafts", "A teammate's")))  # fmt: skip
            earlier["createdAt"] = "2026-01-01T00:0000"
            holder["comments"].insert(0, earlier)
            (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
        return why

    monkeypatch.setattr(sdlc.register_github._Run, "post", twice)
    head = rg._git(root, "rev-parse", "HEAD")
    key = _check(root, capsys)["approves"]
    code, out = _move(root, capsys, approved=key)
    refused = " ".join(out["refusals"])
    assert code == 1 and "held on GitHub twice" in refused and "issuecomment-7" not in refused, out
    ours = [c for i in gh()["issues"] for c in i["comments"] if "A teammate's" not in c["body"]
            and f"sdlc:entry:{IDS[0]}" in c["body"]]  # fmt: skip
    assert len(ours) == 1 and str(ours[0]["url"].rsplit("-", 1)[1]) in refused
    assert "comment 7" in refused
    bodies = " ".join(c["body"] for i in gh()["issues"] for c in i["comments"])
    assert "2026-12-01-5" not in bodies
    assert rg._git(root, "rev-parse", "HEAD") == head and (root / REGISTER).exists()


@pytest.mark.parametrize("after", [2, 5, 9])
def test_a_stopped_move_finishes_on_a_rerun_filing_nothing_twice(
    tmp_path, gh, capsys, monkeypatch, after
) -> None:
    """R9: a write that lands and loses its answer stops the move, exit 1 and no commit, the file
    still the register; the rerun, on the same yes, files nothing twice and commits."""
    root = _local(tmp_path)
    head = rg._git(root, "rev-parse", "HEAD")
    key = _check(root, capsys)["approves"]
    monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(after))
    code, out = _move(root, capsys, approved=key)
    assert code == 1 and any("filing stopped" in r for r in out["refusals"]), out
    assert rg._git(root, "rev-parse", "HEAD") == head and (root / REGISTER).exists()
    assert sdlc.register_of(root) is sdlc.register_file
    monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
    code, out = _move(root, capsys, approved=key)
    assert code == 0, out
    assert _markers(gh()) == IDS
    assert rg._git(root, "rev-parse", "HEAD~1") == head
    assert len([i for i in gh()["issues"] if i["title"] == "Nits: docs"]) == 1


@pytest.mark.parametrize("after", [2, 5])
def test_a_rerun_from_another_clone_files_nothing_twice(
    tmp_path, gh, capsys, monkeypatch, after
) -> None:
    """R9: with no send record, as another clone has, what a stopped run filed word for word reads
    as `filed`, never as a clash, and nothing is filed twice."""
    root = _local(tmp_path)
    key = _check(root, capsys)["approves"]
    monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(after))
    assert _move(root, capsys, approved=key)[0] == 1
    monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
    (sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_SENDS).unlink()
    out = _check(root, capsys)
    assert out["approves"] == key and "filed" in [e["action"] for e in out["entries"]], out
    code, out = _move(root, capsys, approved=key)
    assert code == 0, out
    assert _markers(gh()) == IDS
    assert len([i for i in gh()["issues"] if i["title"] == "Reopen drafts"]) == 1


# ---------------------------------------------------------------- R12: through a pull request


def _proposing(tmp_path: Path) -> Path:
    """A repo landing through pull requests, its register a file on `main` and on its remote,
    the fake GitHub holding no issue."""
    root = pr._repo(tmp_path, pr.GITHUB + '[git]\nland = "pr"\n')
    (root / REGISTER).write_text(rg.FILE_TEXT, encoding="utf-8", newline="\n")
    rg._git(root, "add", "-A")
    rg._git(root, "commit", "-q", "-m", "the register")
    rg._git(root, "push", "-q", "origin", "main")
    rg._seeded(tmp_path, [])
    return root


def _record(root: Path) -> dict:
    return sdlc.record_proposals(root).get("register") or {}


def test_a_move_is_proposed_on_its_own_branch(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R12: the entries filed, then the commit on `sdlc-register-<hex7>`, proposed into `main`;
    the local base branch and the checkout left alone, and `status` saying what it waits on."""
    root = _proposing(tmp_path)
    head = rg._git(root, "rev-parse", "HEAD")
    shown = _check(root, capsys)
    assert shown["land"] == "pr" and "pull request" in shown["question"], shown
    assert shown["question"].startswith(f"{sdlc.MOVE_SUBJECT}: file 4 entries on o/r")
    assert "everyone, if it is public" in shown["preview"]
    code, out = _move(root, capsys, approved=shown["approves"])
    assert code == 0 and out["state"] == "proposed", out
    assert _markers(fake()) == IDS
    assert rg._git(root, "rev-parse", "HEAD") == head and (root / REGISTER).exists()
    assert rg._git(root, "status", "--porcelain") == ""
    entry = _record(root)
    assert sdlc.RECORD_BRANCH_RE.fullmatch(entry["branch"]), entry
    assert entry["branch"].startswith("sdlc-register-")
    commit = rg._git(remote, "rev-parse", f"refs/heads/{entry['branch']}")
    said = rg._git(remote, "log", "-1", "--format=%s%x00%P", commit)
    assert said == f"{sdlc.MOVE_SUBJECT}\0{head}"
    names = rg._git(remote, "show", "--name-status", "--format=", commit).splitlines()
    assert sorted(names) == [f"D\t{REGISTER}", f"M\t{CONFIG}"]
    (opened,) = fake()["prs"]
    assert opened["headRefName"] == entry["branch"] and opened["baseRefName"] == "main"
    said = sdlc.record_said(root, "main", "register")
    assert said["state"] == "proposed" and "/sdlc:setup register" in said["said"]
    assert f"■ Register move: {sdlc.MOVE_SUBJECT}" in rg._status(root, capsys, monkeypatch)
    assert sdlc.register_of(root) is sdlc.register_file


def test_an_unparsable_base_config_refuses_the_move(tmp_path, fake, remote, capsys) -> None:
    """679: a committed config that won't parse never reads as `local`: the move is refused,
    naming the base branch, with nothing filed, committed or proposed."""
    root = _proposing(tmp_path)
    pr._break_base(root, keep=True)
    before = _kept(root)
    for flags in ({"check_only": True}, {}):
        code, out = _move(root, capsys, **flags)
        assert code == 1 and [r for r in out["refusals"] if "on main won't parse" in r], out
    assert _kept(root) == before and not _markers(fake()) and not fake()["prs"]


def test_a_merged_move_finishes_with_no_commit(tmp_path, fake, remote, capsys) -> None:
    """R12: once GitHub merged it, a rerun brings `main` here to the remote's and forgets the
    record, making no commit; the register is then on issues, and a third run is refused."""
    root = _proposing(tmp_path)
    _yes(root, capsys)
    sha = pr._merge(tmp_path, remote, fake, _record(root)["branch"])
    shown = _check(root, capsys)
    assert shown["state"] == "merged" and shown["refusals"] == [], shown
    code, out = _move(root, capsys, approved=shown["approves"])
    assert code == 0, out
    assert rg._git(root, "rev-parse", "HEAD") == sha
    assert rg._git(root, "log", "-1", "--format=%s") == sdlc.MOVE_SUBJECT
    assert not _record(root) and not (root / REGISTER).exists()
    assert sdlc.register_of(root) is sdlc.register_github
    assert [e["id"] for e in sdlc.inbox_entries(root)] == IDS
    code, out = _move(root, capsys, check_only=True)
    assert code == 1 and any("already" in r for r in out["refusals"]), out


def test_a_proposed_move_follows_the_register_on_its_base(tmp_path, fake, remote, capsys) -> None:
    """R12: while it waits, `main` on the remote gains, changes and loses an entry. The check asks
    again; after the yes the rerun files the new one, updates the changed one, retires the one
    gone, naming the commit that took it out, and makes the commit again on that base."""
    root = _proposing(tmp_path)
    key = _check(root, capsys)["approves"]
    assert _move(root, capsys, approved=key)[0] == 0
    new = "## [2026-12-03-1] [idea] Archive old drafts\n\nWhy it matters.\n"
    text = rg.FILE_TEXT.replace("Reopen drafts", "Reopen a closed draft").replace(rg.BUG + "\n", "")
    theirs = rec._theirs(tmp_path, remote, {REGISTER: f"{text}\n{new}"}, "Theirs")
    rg._git(root, "fetch", "-q", "origin")
    shown = _check(root, capsys)
    assert shown["state"] == "stale" and shown["approves"] != key, shown
    actions = {e["id"]: e["action"] for e in shown["entries"]}
    assert actions == {IDS[0]: "update", IDS[1]: "retire", IDS[2]: "filed", IDS[3]: "filed",
                       "2026-12-03-1": "file"}  # fmt: skip
    code, out = _move(root, capsys, approved=shown["approves"])
    assert code == 0 and out["state"] == "proposed", out
    issues = {i["title"]: i for i in fake()["issues"]}
    assert "Archive old drafts" in issues
    assert "Reopen drafts" not in issues
    assert "Reopen a closed draft" in issues["Reopen a closed draft"]["comments"][0]["body"]
    gone = issues["Saving a draft loses its title"]
    assert gone["state"] == "CLOSED" and gone["reason"] == "not planned"
    assert theirs[:7] in gone["comments"][0]["body"]
    seen = sdlc.register_github.view(sdlc.register_github.fresh(root))["entries"]
    assert sorted(seen) == [IDS[0], IDS[2], IDS[3], "2026-12-03-1"]
    commit = rg._git(remote, "rev-parse", f"refs/heads/{_record(root)['branch']}")
    said = rg._git(remote, "log", "-1", "--format=%s%x00%P", commit)
    assert said == f"{sdlc.MOVE_SUBJECT}\0{theirs}"
    names = rg._git(remote, "show", "--name-status", "--format=", commit).splitlines()
    assert sorted(names) == [f"D\t{REGISTER}", f"M\t{CONFIG}"]
