"""A retrospective and a setup refresh landing through a pull request, and a drop recorded on its
issue alone (554): `[git] land = "pr"`. The remote, the fake `gh` and the merges GitHub makes are
`test_pull_request.py`'s; a landed change is built as `test_retro.py` builds one."""

from __future__ import annotations

import json
import re
import subprocess
from datetime import date
from pathlib import Path

import pytest
import test_pull_request as pr
import test_retro as rt

sdlc, closing, land_record = pr.sdlc, pr.sdlc.closing, pr.sdlc.land_record
fake, remote = pr.fake, pr.remote
_git, _merge, _refs = pr._git, pr._merge, pr._refs
LOCAL = pr.GITHUB + '[git]\nland = "local"\npush = []\n'
DAY = date(2026, 12, 10)
KINDS = ("retro", "setup")
both = pytest.mark.parametrize("kind", KINDS)
SUBJECTS = {
    "retro": "Retrospective 2026-12-10",
    "setup": f"Refresh the sdlc setup for {sdlc.plugin_version()}",
}
SHAPES = {"retro": r"sdlc-retro-2026-12-10-[0-9a-f]{7}", "setup": r"sdlc-setup-[0-9a-f]{7}"}
REGISTER = ".sdlc/work/inbox.md"
DIRECTION = ".sdlc/DIRECTION.md"
REPORT = ".sdlc/retros/2026-12-10.md"


def _entry(ident: str, title: str, *lines: str) -> str:
    said = "".join(f"{line}\n" for line in lines)
    return f"## [{ident}] [idea] {title}\n\nWhy it matters.\n" + (f"\n{said}" if said else "")


def _write(root: Path, name: str, text: str) -> None:
    (root / name).parent.mkdir(parents=True, exist_ok=True)
    (root / name).write_text(text, encoding="utf-8", newline="\n")


def _repo(tmp_path: Path, config: str = pr.PR) -> Path:
    """A set-up repo with a direction doc, two entries and a template override, all of it on its
    remote."""
    root = pr._repo(tmp_path, config)
    held = [_entry("2026-12-01-1", "First", "Theme: docs"), _entry("2026-12-01-2", "Second")]
    _write(root, REGISTER, "# Register\n\n" + "\n".join(held))
    _write(root, DIRECTION, "# Direction\n\nOld.\n")
    _write(root, ".sdlc/setup.json", '{"version": "0.1.0"}\n')
    _write(root, ".sdlc/REVIEW.md", "# Review\n\nOurs.\n")
    _write(root, ".sdlc/templates/plan.md", "# Plan\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Set it up")
    _git(root, "push", "-q", "origin", "main")
    return root


SEED = _entry("2026-12-10-1", "A seed", "Theme: speed")


def _draft(root: Path, kind: str, note: str = "New.") -> list[str]:
    """What each skill writes before its commit: the paths named to it. A setup's edit one file, add
    one and delete one; a retrospective's edit two and rank an entry."""
    if kind == "setup":
        _write(root, ".sdlc/setup.json", f'{{"version": "{note}"}}\n')
        _write(root, ".sdlc/HEALTH.md", f"# Health\n\n{note}\n")
        (root / ".sdlc" / "templates" / "plan.md").unlink()
        return [".sdlc/setup.json", ".sdlc/HEALTH.md", ".sdlc/templates/plan.md"]
    _write(root, DIRECTION, f"# Direction\n\n{note}\n\nSee 2026-12-10-1.\n")
    text = (root / REGISTER).read_text(encoding="utf-8")
    text = text.replace("Theme: docs\n", "Theme: docs\nPriority: high\n")
    _write(root, REGISTER, f"{text}\n{SEED}")
    return [DIRECTION, REGISTER]


NAMED = [".sdlc/HEALTH.md", ".sdlc/templates/plan.md"]


def _run(root: Path, kind: str, capsys, **flags) -> tuple[int, dict]:
    """`retro-commit` or `setup-commit`, as its skill runs it."""
    capsys.readouterr()
    if kind == "retro":
        code = sdlc.retro.cmd_retro_commit(root, DAY, **flags)
    else:
        paths = [p for p in NAMED if (root / p).exists() != ("plan" in p)]
        code = sdlc.cmd_setup_commit(root, paths, **flags)
    return code, json.loads(capsys.readouterr().out)


def _check(root: Path, kind: str, capsys) -> dict:
    code, out = _run(root, kind, capsys, check_only=True)
    assert code == 0, out
    return out


def _yes(root: Path, kind: str, capsys) -> dict:
    """The run a yes covers: `--check` first, then what its question named."""
    code, out = _run(root, kind, capsys, approved=_check(root, kind, capsys)["approves"])
    assert code == 0, out
    return out


def _proposed(root: Path, kind: str, capsys) -> dict:
    """One proposed: its record."""
    _draft(root, kind)
    assert _yes(root, kind, capsys)["state"] == "proposed"
    return _record(root)[kind]


def _record(root: Path) -> dict:
    path = root / ".git" / "sdlc-records.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def _refused(root: Path, kind: str, capsys, *said: str, **flags) -> dict:
    code, out = _run(root, kind, capsys, **flags)
    told = " ".join(out["refusals"])
    assert code == 1 and all(s in told for s in said), out
    return out


def _kept(root: Path) -> tuple:
    """What a refused run may not touch: the refs of its own, the record, the files and how git
    sees them. A fetch moves only `refs/remotes/`."""
    refs = [r for r in _refs(root).splitlines() if not r.startswith("refs/remotes/")]
    files = {p.as_posix(): p.read_bytes() for p in root.rglob("*")
             if p.is_file() and ".git" not in p.relative_to(root).parts}  # fmt: skip
    return refs, _record(root), files, _git(root, "status", "--porcelain")


def _objects(root: Path) -> int:
    return len([p for p in (root / ".git" / "objects").rglob("*") if p.is_file()])


def _shut(fake) -> None:
    """The open pull request, closed on GitHub without merging."""
    (one,) = [p for p in fake()["prs"] if p["state"] == "OPEN"]
    fake.pr(one["number"], state="CLOSED")


def _theirs(tmp_path: Path, remote: Path, files: dict[str, str], subject: str = "Theirs") -> str:
    """A teammate's commit landed on the remote's base branch, not fetched here."""
    clone = pr._teammate(tmp_path, remote, f"clone-{len(list(tmp_path.iterdir()))}")
    return pr._push_theirs(clone, "main", files, subject)


# ---------------------------------------------------------------- which way it goes


@both
@pytest.mark.parametrize("land", [None, "local"])
def test_a_local_commit_is_as_it_was(
    tmp_path, fake, remote, capsys, monkeypatch, kind, land
) -> None:
    """R1: one commit on the base branch here, its message the subject alone; no remote read, no
    tracker called and no record written."""
    root = _repo(tmp_path, pr.GITHUB + (f'[git]\nland = "{land}"\n' if land else ""))
    head = _git(root, "rev-parse", "HEAD")
    _draft(root, kind)
    ran = pr._spied(monkeypatch)
    code, out = _run(root, kind, capsys, check_only=True)
    assert code == 0 and out["land"] == "local" and "commits" not in out, out
    code, out = _run(root, kind, capsys)
    assert code == 0 and "land" not in out and "state" not in out, out
    assert _git(root, "show", "-s", "--format=%P%x00%B", "HEAD") == f"{head}\0{SUBJECTS[kind]}"
    assert not [a for a in ran if a[0] in ("fetch", "ls-remote", "push", "commit-tree")]
    assert not fake.ran("pr") and not fake.ran("api") and not _record(root)
    assert not (root / ".git" / "sdlc-records.json").exists()
    assert _git(root, "status", "--porcelain") == ""


@both
def test_a_land_nobody_knows_is_refused_by_name(tmp_path, fake, remote, capsys, kind) -> None:
    """R6: the base branch's own key decides, and another value is never guessed at."""
    root = _repo(tmp_path, pr.GITHUB + '[git]\nland = "squash"\n')
    _draft(root, kind)
    before = _kept(root)
    for flags in ({"check_only": True}, {}):
        _refused(root, kind, capsys, "'squash'", "local and pr", **flags)
    assert _kept(root) == before and not fake()["prs"]


@both
def test_an_unparsable_base_config_is_refused(tmp_path, fake, remote, capsys, kind) -> None:
    """679: a committed config that won't parse never reads as `local`: the commit is refused,
    naming the base branch, with nothing committed, pushed or recorded."""
    root = _repo(tmp_path)
    pr._break_base(root, keep=True)
    _draft(root, kind)
    before = _kept(root), _refs(remote)
    for flags in ({"check_only": True}, {}):
        _refused(root, kind, capsys, "on main won't parse", **flags)
    assert (_kept(root), _refs(remote)) == before and not fake()["prs"]


@both
def test_one_in_flight_finishes_after_the_key_goes_back(
    tmp_path, fake, remote, capsys, kind
) -> None:
    """R12: flipped while it waits, the next run still waits on the pull request, then finishes it,
    and makes no commit here."""
    root = _repo(tmp_path)
    entry = _proposed(root, kind, capsys)
    _theirs(tmp_path, remote, {".sdlc/config.toml": LOCAL}, "Back to local")
    _git(root, "pull", "-q", "--ff-only", "origin", "main")
    assert sdlc._base_land(root, sdlc.load_config(root)[0]) == "local"
    head = _git(root, "rev-parse", "HEAD")
    code, out = _run(root, kind, capsys)
    assert code == 0 and out["state"] == "proposed" and _git(root, "rev-parse", "HEAD") == head, out
    sha = _merge(tmp_path, remote, fake, entry["branch"])
    code, out = _run(root, kind, capsys)
    assert code == 0 and _git(root, "rev-parse", "HEAD") == sha, out
    assert _record(root) == {}


# ---------------------------------------------------------------- proposing


@both
def test_the_first_run_proposes_it(tmp_path, fake, remote, capsys, kind) -> None:
    """R2, R3: the commit a local run makes, on a branch of its own named by it, one pull request
    with auto-merge by rebase, and neither base branch moved."""
    root = _repo(tmp_path)
    twin = tmp_path / "twin"
    _git(tmp_path, "clone", "-q", str(remote), str(twin))
    _write(twin, ".sdlc/config.toml", LOCAL)
    _git(twin, "commit", "-qam", "local")
    _draft(twin, kind)
    assert _run(twin, kind, capsys)[0] == 0
    base = _git(root, "rev-parse", "main")
    _draft(root, kind)
    out = _yes(root, kind, capsys)
    entry = _record(root)[kind]
    branch, made = entry["branch"], entry["commit"]
    assert re.fullmatch(SHAPES[kind], branch) and branch.endswith(made[:7])
    assert _refs(remote).splitlines() == [
        f"refs/heads/main {base}", f"refs/heads/{branch} {made}",
    ]  # fmt: skip
    assert _git(root, "rev-parse", "main") == base == _git(remote, "rev-parse", f"{made}^")
    said = _git(remote, "show", "-s", "--format=%B", made)
    counted = f"\n\nSdlc-Counted: {base}" if kind == "retro" else ""
    assert said == SUBJECTS[kind] + counted
    changed = ["show", "--format=", "--name-status", "--no-renames"]
    assert _git(remote, *changed, made) == _git(twin, *changed, "HEAD")
    for path in _git(twin, *changed[:2], "--name-only", "--diff-filter=AM", "HEAD").splitlines():
        if path != REPORT:
            assert _git(remote, "show", f"{made}:{path}") == _git(twin, "show", f"HEAD:{path}")
    (one,) = fake()["prs"]
    assert (one["headRefName"], one["baseRefName"]) == (branch, "main")
    assert one["title"] == SUBJECTS[kind] and "Rebase and merge" in one["body"]
    assert one["autoMergeRequest"] == {"mergeMethod": "REBASE"}
    assert out["land"] == "pr" and out["pr"]["url"] == one["url"], out
    assert f"/sdlc:{kind}" in out["then"]


def test_an_edit_file_is_proposed_and_its_register_put_back(tmp_path, fake, remote, capsys) -> None:
    """553 R15 through 554 R2: `retro-commit --from` through a pull request proposes the register
    as the edit file leaves it, puts the checkout's register back as the base branch has it, and
    removes the edit file with the drafts."""
    root = _repo(tmp_path)
    _write(root, DIRECTION, "# Direction\n\nNew.\n\nSee 2026-12-10-1.\n")
    approves = _check(root, "retro", capsys)["approves"]  # asked before the file is written
    source = root / ".sdlc" / "reports" / "register" / "2026-12-10.md"
    _write(root, source.relative_to(root).as_posix(), f"Set 2026-12-01-2 Theme: speed\n\n{SEED}")
    before = (root / REGISTER).read_text(encoding="utf-8")
    code, out = _run(root, "retro", capsys, source=source, approved=approves)
    assert code == 0 and out["state"] == "proposed", out
    made = _record(root)["retro"]["commit"]
    proposed = _git(remote, "show", f"{made}:{REGISTER}")
    entries = {e["id"]: e for e in sdlc.parse_entries(proposed)}
    assert entries["2026-12-10-1"]["title"] == "A seed", proposed
    assert entries["2026-12-01-2"]["fields"].get("Theme") == "speed", proposed
    assert (root / REGISTER).read_text(encoding="utf-8") == before
    assert not source.exists() and _git(root, "status", "--porcelain") == ""


def test_two_clones_never_share_a_branch(tmp_path, fake, remote, capsys) -> None:
    """R3: two retrospectives of one day, from two clones, each on its own branch, neither push
    refused."""
    root = _repo(tmp_path)
    clone = pr._teammate(tmp_path, remote)
    first = _proposed(root, "retro", capsys)
    _draft(clone, "retro", "Another view.")
    _yes(clone, "retro", capsys)
    second = _record(clone)["retro"]
    assert first["branch"] != second["branch"]
    assert _git(remote, "rev-parse", first["branch"]) == first["commit"]
    assert _git(remote, "rev-parse", second["branch"]) == second["commit"]


def test_a_closing_keyword_in_the_report_closes_nothing(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R2: the pull request's text is the report, a keyword in it left dead."""
    root = _repo(tmp_path)
    monkeypatch.setattr(sdlc.retro, "retro_report", lambda *_: "# Report\n\nThis fixes #12.\n")
    _proposed(root, "retro", capsys)
    body = fake()["prs"][0]["body"]
    assert "fixes `#12`" in body and "fixes #12" not in body
    assert not pr._closers(body)


def test_the_leased_push_reaches_a_record_s_branch_and_no_other(tmp_path) -> None:
    """R4: the two shapes, whole, and nothing that only looks like one; and never over a commit the
    lease doesn't name."""
    root = pr._repo(tmp_path)
    bare = pr._bare(tmp_path)
    head = _git(root, "rev-parse", "main")
    _git(root, "commit", "-q", "--allow-empty", "-m", "next")
    new, push = _git(root, "rev-parse", "main"), closing._push_change
    ours = ("sdlc-retro-2026-12-10-0a1b2c3", "sdlc-setup-0a1b2c3")
    for name in ("main", "HEAD", "sdlc-retro", "sdlc-setup", "sdlc-setup-x/y", "sdlc-release-2",
                 "sdlc-setup-0a1b2c3d", "sdlc-retro-0a1b2c3", "x/sdlc-setup-0a1b2c3",
                 "sdlc-setup-0a1b2c3\n"):  # fmt: skip
        assert push(root, "origin", name, new, None, "main") is not None, name
    assert push(root, "origin", ours[0], new, None, ours[0]) is not None
    assert _refs(bare) == f"refs/heads/main {head}"
    for name in ours:
        assert push(root, "origin", name, head, None, "main") is None
        assert push(root, "origin", name, new, None, "main") is not None
        assert push(root, "origin", name, "", new, "main") is not None
        assert _git(bare, "rev-parse", name) == head
        assert push(root, "origin", name, new, head, "main") is None
        assert push(root, "origin", name, "", new, "main") is None


@both
def test_the_checkout_is_as_it_was_after_a_proposal(tmp_path, fake, remote, capsys, kind) -> None:
    """R5: each file the commit holds is as `HEAD` has it, an edit put back, a new one gone and a
    deleted one restored; another uncommitted file is untouched; the ref holds the commit; and the
    drafts read into a report are gone."""
    root = _repo(tmp_path)
    if kind == "setup":
        _write(root, "mine.txt", "my own\n")
    else:
        _write(root, ".git/info/exclude", "mine.txt\n")
        _write(root, "mine.txt", "my own\n")
        _write(root, sdlc.retro.experience_rel(DAY), "Answer: 3 it went fine\n")
    before = _kept(root)[2]
    entry = _proposed(root, kind, capsys)
    after = _kept(root)[2]
    gone = root / sdlc.retro.experience_rel(DAY)
    assert after == {k: v for k, v in before.items() if k != gone.as_posix()}
    assert (root / ".sdlc" / "templates" / "plan.md").exists()
    assert _git(root, "status", "--porcelain") == ("?? mine.txt" if kind == "setup" else "")
    assert _git(root, "rev-parse", f"refs/sdlc/proposed/{entry['branch']}") == entry["commit"]
    if kind == "retro":
        assert "it went fine" in _git(remote, "show", f"{entry['commit']}:{REPORT}")


class Stopped(Exception):
    """A run killed part way."""


STOPS = {
    "commit": ("_save_record", lambda r, **more: "made" in more),
    "ref": ("_keep_record", lambda *a: True),
    "files": ("_clear_checkout", lambda *a: True),
    "cleared": ("_save_record", lambda r, **more: more.get("cleared") is True),
    "push": ("_push_change", lambda *a: True),
    "pushed": ("_save_record", lambda r, **more: more.get("pushed")),
    "pull request": ("_tell_record", lambda *a: True),
    "number": ("_save_record", lambda r, **more: more.get("number")),
}


def _killed(monkeypatch, name: str, before: bool, when) -> None:
    """End the run at the first call of `name` that `when` allows, before or after it: a record's
    own step in `land_record.py`, or the push it shares with close."""
    where = land_record if hasattr(land_record, name) else closing
    whole = getattr(where, name)

    def killed(*args, **more):
        if not when(*args, **more):
            return whole(*args, **more)
        if not before:
            whole(*args, **more)
        raise Stopped

    monkeypatch.setattr(where, name, killed)


@both
@pytest.mark.parametrize("before", [True, False])
@pytest.mark.parametrize("stop", STOPS)
def test_a_proposal_stopped_anywhere_loses_nothing_and_goes_on(
    tmp_path, fake, remote, capsys, monkeypatch, kind, stop, before
) -> None:
    """R5, R7: at every stop what was approved is in the checkout or under the record's ref, and a
    rerun ends in one commit, one branch and one pull request, the first commit made kept."""
    root = _repo(tmp_path)
    _draft(root, kind)
    files = [DIRECTION, REGISTER] if kind == "retro" else [".sdlc/setup.json", ".sdlc/HEALTH.md"]
    approved = {p: (root / p).read_text(encoding="utf-8") for p in files}
    key = _check(root, kind, capsys)["approves"]
    with monkeypatch.context() as m, pytest.raises(Stopped):
        _killed(m, STOPS[stop][0], before, STOPS[stop][1])
        _run(root, kind, capsys, approved=key)
    held = _git(root, "for-each-ref", "--format=%(refname)", "refs/sdlc/proposed/")
    for path, text in approved.items():
        here = (root / path).exists() and (root / path).read_text(encoding="utf-8") == text
        assert here or _git(root, "show", f"{held}:{path}") + "\n" == text, path
    made = _record(root).get(kind, {}).get("commit")
    code, out = _run(root, kind, capsys, approved=key)
    assert code == 0 and out["state"] == "proposed", out
    entry = _record(root)[kind]
    assert made in (None, entry["commit"]) and len(fake()["prs"]) == 1
    assert entry["number"] == fake()["prs"][0]["number"]
    assert entry["commit"] == entry["pushed"] == _git(remote, "rev-parse", entry["branch"])
    assert len(_refs(remote).splitlines()) == 2
    assert _git(root, "rev-parse", f"refs/sdlc/proposed/{entry['branch']}") == entry["commit"]
    assert _git(root, "status", "--porcelain") == ""


def _ahead(root, fake, monkeypatch) -> None:
    _git(root, "commit", "-q", "--allow-empty", "-m", "Mine alone")


def _no_rebase(root, fake, monkeypatch) -> None:
    fake.set(allows={"rebaseMergeAllowed": False})


def _no_tracker(root, fake, monkeypatch) -> None:
    _write(root, ".sdlc/config.toml", '[git]\nland = "pr"\n')
    _git(root, "commit", "-qam", "No tracker")
    _git(root, "push", "-q", "origin", "main")


def _no_remote(root, fake, monkeypatch) -> None:
    text = (root / ".sdlc" / "config.toml").read_text(encoding="utf-8")
    _write(root, ".sdlc/config.toml", text + '[release]\nremote = "upstream"\n')
    _git(root, "commit", "-qam", "Another remote")
    _git(root, "push", "-q", "origin", "main")


def _unread(root, fake, monkeypatch) -> None:
    monkeypatch.setenv("FAKE_GH_FAIL_PR", "settings")


UNREADY = {
    "ahead": (_ahead, "Mine alone"),
    "no rebase merging": (_no_rebase, "Allow rebase merging"),
    "no tracker": (_no_tracker, "needs a tracker that opens pull requests"),
    "no remote": (_no_remote, "no remote 'upstream'"),
    "GitHub unread": (_unread, "couldn't read how origin merges"),
}


@both
@pytest.mark.parametrize("case", UNREADY)
def test_what_can_t_be_proposed_is_refused_first(
    tmp_path, fake, remote, capsys, monkeypatch, kind, case
) -> None:
    """R6: with nothing written: no file, ref or record, and nothing pushed. `--check` says it
    too, before the skill drafts anything."""
    root = _repo(tmp_path)
    spoil, said = UNREADY[case]
    spoil(root, fake, monkeypatch)
    out = _refused(root, kind, capsys, said, check_only=True)
    assert out["question"] is None if "question" in out else True
    _draft(root, kind)
    before = _kept(root), _refs(remote)
    for flags in ({"check_only": True}, {}, {"approved": "x"}):
        _refused(root, kind, capsys, said, **flags)
    assert (_kept(root), _refs(remote)) == before and not fake()["prs"]


# ---------------------------------------------------------------- the question


@both
@pytest.mark.parametrize("state", ["none", "drafted", "proposed", "stale", "merged", "closed"])
def test_check_writes_and_fetches_nothing(tmp_path, fake, remote, capsys, kind, state) -> None:
    """R9: every key it promises, and no ref, file or object made in any state; `asks` only for a
    new one."""
    root = _repo(tmp_path)
    if state == "drafted":
        _draft(root, kind)
    elif state != "none":
        entry = _proposed(root, kind, capsys)
        if state == "stale":
            _theirs(tmp_path, remote, {"a.txt": "a\n"})
        elif state == "merged":
            _merge(tmp_path, remote, fake, entry["branch"])
        elif state == "closed":
            _shut(fake)
    before = _kept(root), _refs(root), _objects(root)
    out = _check(root, kind, capsys)
    assert (_kept(root), _refs(root), _objects(root)) == before
    assert {"land", "state", "asks", "question", "preview", "approves"} <= set(out)
    assert out["land"] == "pr"
    assert out["state"] == (None if state in ("none", "drafted") else state)
    new = state in ("none", "drafted", "closed")
    assert out["asks"] is new and bool(out["question"]) is new and ("commits" in out) is new


@both
def test_the_clause_names_all_its_yes_does(tmp_path, fake, remote, capsys, kind) -> None:
    """R9: the commit, the push, the pull request, the later leased push, the fast-forward and the
    branch's deletion, before the files are written and after."""
    root = _repo(tmp_path)
    said = _check(root, kind, capsys)["commits"]
    for part in (f'commit them as "{SUBJECTS[kind]}"', "push it to origin as sdlc-" + kind,
                 "open a pull request into main", "put the files here back",
                 "push it to that branch with a lease", "fast-forward main to origin's",
                 "delete that branch from origin", f"/sdlc:{kind}"):  # fmt: skip
        assert part in said, part
    _draft(root, kind)
    out = _check(root, kind, capsys)
    assert out["commits"] == said and said in out["question"]


def _rekey(entry: dict, root: Path, what: str) -> None:
    """Change one of the things a yes covered."""
    if what == "subject":
        data = _record(root)
        (kind,) = data
        data[kind]["subject"] = "Another"
        (root / ".git" / "sdlc-records.json").write_text(json.dumps(data), encoding="utf-8")
    elif what == "remote":
        _git(root, "remote", "add", "other", _git(root, "remote", "get-url", "origin"))
        _git(root, "fetch", "-q", "other")
        text = (root / ".sdlc" / "config.toml").read_text(encoding="utf-8")
        _write(root, ".sdlc/config.toml", text + '[release]\nremote = "other"\n')
    else:
        _git(root, "push", "-q", "origin", "main:next")
        _git(root, "checkout", "-q", "-b", "next")
        text = (root / ".sdlc" / "config.toml").read_text(encoding="utf-8")
        _write(root, ".sdlc/config.toml", text + 'base = "next"\n')


@both
@pytest.mark.parametrize("what", ["subject", "base", "remote"])
def test_a_yes_covers_what_it_named_and_no_more(tmp_path, fake, remote, capsys, kind, what) -> None:
    """R10: later runs ask nothing while the subject, the base branch and the remote stand; with
    one changed, `--check` asks and a run without its new key does nothing."""
    root = _repo(tmp_path)
    entry = _proposed(root, kind, capsys)
    assert _check(root, kind, capsys)["asks"] is False
    _rekey(entry, root, what)
    code, out = _run(root, kind, capsys, check_only=True)
    assert out["asks"] is True, out
    before = _refs(remote), fake()["prs"]
    _refused(root, kind, capsys, "no yes covers this")
    _refused(root, kind, capsys, "no yes covers this", approved=entry["approved"])
    assert (_refs(remote), fake()["prs"]) == before


@both
def test_a_new_one_needs_its_yes(tmp_path, fake, remote, capsys, kind) -> None:
    """R10: a first run with no key, or another's, proposes nothing."""
    root = _repo(tmp_path)
    _draft(root, kind)
    before = _kept(root), _refs(remote)
    other = closing._commands_key({"kind": "other"})
    for flags in ({}, {"approved": other}):
        _refused(root, kind, capsys, "no yes covers this", **flags)
    assert (_kept(root), _refs(remote)) == before and not fake()["prs"]


# ---------------------------------------------------------------- one at a time


@both
def test_a_second_one_is_refused_while_one_waits(tmp_path, fake, remote, capsys, kind) -> None:
    """R11: named by the pull request in its way, with nothing written."""
    root = _repo(tmp_path)
    entry = _proposed(root, kind, capsys)
    _draft(root, kind, "Second.")
    before = _kept(root), _refs(remote)
    for flags in ({"check_only": True}, {}, {"approved": entry["approved"]}):
        _refused(root, kind, capsys, entry["url"], "only one goes at a time", **flags)
    after = _kept(root), _refs(remote)
    assert after[0][0] == before[0][0] and after[0][2:] == before[0][2:]
    assert after[1] == before[1] and len(fake()["prs"]) == 1
    assert _record(root)[kind]["commit"] == entry["commit"]


@both
def test_each_kind_waits_apart(tmp_path, fake, remote, capsys, kind) -> None:
    """R7, R11: one of each may wait at once, each in its own record."""
    root = _repo(tmp_path)
    other = next(k for k in KINDS if k != kind)
    first = _proposed(root, kind, capsys)
    second = _proposed(root, other, capsys)
    assert set(_record(root)) == set(KINDS)
    _merge(tmp_path, remote, fake, second["branch"])
    code, out = _run(root, other, capsys)
    assert code == 0 and "fast-forward" in out["done"], out
    assert _record(root) == {kind: {**first, "seen": _record(root)[kind]["seen"]}}


@both
@pytest.mark.parametrize("theirs", [False, True])
def test_a_closed_one_is_begun_afresh(tmp_path, fake, remote, capsys, kind, theirs) -> None:
    """R11: the next run asks, naming the ref the closed one's commit stays under; its branch goes,
    unless somebody pushed to it."""
    root = _repo(tmp_path)
    old = _proposed(root, kind, capsys)
    branch, ref = old["branch"], f"refs/sdlc/proposed/{old['branch']}"
    if theirs:
        pr._push_theirs(pr._teammate(tmp_path, remote), branch, {"b.txt": "b\n"}, "Theirs")
    _shut(fake)
    shown = _check(root, kind, capsys)
    assert shown["asks"] is True and ref in shown["question"] and branch in shown["question"]
    _draft(root, kind, "Again.")
    out = _yes(root, kind, capsys)
    new = _record(root)[kind]
    assert new["branch"] != branch and new["number"] != old["number"], out
    assert _git(root, "rev-parse", ref) == old["commit"]
    left = [r for r in _refs(remote).splitlines() if branch in r]
    assert bool(left) is theirs and ("branch_left" in out) is theirs
    assert "Again." in _git(remote, "log", "-1", "-p", "--format=", new["branch"])


@both
def test_a_closed_one_with_nothing_new_is_forgotten(tmp_path, fake, remote, capsys, kind) -> None:
    """R11: a run with nothing to propose ends the closed one's record, its commit still kept."""
    root = _repo(tmp_path)
    old = _proposed(root, kind, capsys)
    _shut(fake)
    code, out = _run(root, kind, capsys)
    assert code == 0 and _record(root) == {}, out
    assert _git(root, "rev-parse", out["kept"]) == old["commit"]


@both
def test_a_closed_one_with_the_key_at_local_is_made_here(
    tmp_path, fake, remote, capsys, kind
) -> None:
    """R11, R12: once it was closed, a local commit takes its place, and says its branch is left."""
    root = _repo(tmp_path)
    old = _proposed(root, kind, capsys)
    _shut(fake)
    _write(root, ".sdlc/config.toml", LOCAL)
    _git(root, "commit", "-qam", "Back to local")
    _draft(root, kind, "Again.")
    code, out = _run(root, kind, capsys)
    assert code == 0 and pr._line(root, "main")[0] == SUBJECTS[kind], out
    assert _record(root) == {} and old["branch"] in out["branch_left"]
    assert _git(root, "rev-parse", out["kept"]) == old["commit"]


# ---------------------------------------------------------------- while it waits


@both
def test_an_open_pull_request_waits(tmp_path, fake, remote, capsys, kind) -> None:
    """R2: how it stands and what moves it on; nothing pushed, committed or asked."""
    root = _repo(tmp_path)
    _proposed(root, kind, capsys)
    before = _refs(root), _refs(remote)
    code, out = _run(root, kind, capsys)
    assert code == 0 and out["state"] == "proposed" and f"/sdlc:{kind}" in out["then"], out
    assert (_refs(root), _refs(remote)) == before and len(fake()["prs"]) == 1


@both
def test_a_moved_base_has_the_commit_made_again(tmp_path, fake, remote, capsys, kind) -> None:
    """R13: on the remote's tip, its message, author and author date kept, pushed over the old one,
    and the same pull request updated."""
    root = _repo(tmp_path)
    entry = _proposed(root, kind, capsys)
    tip = _theirs(tmp_path, remote, {"a.txt": "a\n"})
    code, out = _run(root, kind, capsys)
    now = _record(root)[kind]
    assert code == 0 and out["state"] == "proposed", out
    assert (
        _git(remote, "rev-parse", f"{now['branch']}^") == tip and now["branch"] == entry["branch"]
    )
    fmt = "--format=%an%x00%ae%x00%aI%x00%B"
    assert _git(root, "show", "-s", fmt, now["commit"]) == _git(
        root, "show", "-s", fmt, entry["commit"]
    )
    names = ["diff", "--name-only"]
    assert _git(root, *names, tip, now["commit"]) == _git(
        root, *names, entry["base"], entry["commit"]
    )
    assert len(fake()["prs"]) == 1 and _git(root, "status", "--porcelain") == ""


@both
def test_one_drafted_on_an_older_base_still_goes(tmp_path, fake, remote, capsys, kind) -> None:
    """R13: a teammate's landing while it was drafted is taken in before the first push, and what
    it was counted to stays."""
    root = _repo(tmp_path)
    base = _git(root, "rev-parse", "main")
    _draft(root, kind)
    tip = _theirs(tmp_path, remote, {"a.txt": "a\n"})
    out = _yes(root, kind, capsys)
    entry = _record(root)[kind]
    assert _git(remote, "rev-parse", f"{entry['branch']}^") == tip, out
    assert _git(root, "status", "--porcelain") == ""
    if kind == "retro":
        assert f"Sdlc-Counted: {base}" in _git(remote, "show", "-s", "--format=%B", entry["branch"])


CLASH = {"retro": (DIRECTION, "# Direction\n\nTheirs.\n"),
         "setup": (".sdlc/setup.json", '{"version": "9"}\n')}  # fmt: skip


@both
@pytest.mark.parametrize("first", [False, True])
def test_a_conflict_changes_nothing_and_names_the_files(
    tmp_path, fake, remote, capsys, kind, first
) -> None:
    """R13: outside the register, two edits of the same lines are the person's to settle, for one
    that waits and for one not yet proposed, whose files stay here."""
    root = _repo(tmp_path)
    path, text = CLASH[kind]
    if first:
        _draft(root, kind)
        key = _check(root, kind, capsys)["approves"]
    else:
        _proposed(root, kind, capsys)
        key = None
    _theirs(tmp_path, remote, {path: text})
    before = _kept(root), _refs(remote)
    _refused(root, kind, capsys, path, approved=key)
    after = _kept(root), _refs(remote)
    assert after[0][0] == before[0][0] and after[0][2:] == before[0][2:] and after[1] == before[1]
    assert _record(root).get(kind, {}).get("commit") == before[0][1].get(kind, {}).get("commit")


@both
@pytest.mark.parametrize("moved", [False, True])
def test_a_commit_somebody_pushed_is_never_overwritten(
    tmp_path, fake, remote, capsys, kind, moved
) -> None:
    """R13: listed, with the way on, whether the base moved or not."""
    root = _repo(tmp_path)
    entry = _proposed(root, kind, capsys)
    clone = pr._teammate(tmp_path, remote)
    sha = pr._push_theirs(clone, entry["branch"], {"b.txt": "b\n"}, "Their own work")
    if moved:
        _theirs(tmp_path, remote, {"a.txt": "a\n"})
    _refused(root, kind, capsys, "Their own work", f"--force-with-lease={entry['branch']}:{sha}")
    assert _git(remote, "rev-parse", entry["branch"]) == sha


def _register(root: Path, ref: str) -> dict[str, dict]:
    text = _git(root, "show", f"{ref}:{REGISTER}")
    found = sdlc.parse_entries(text)
    assert len({e["id"] for e in found}) == len(found), "one id names two entries"
    return {e["id"]: e for e in found}


@pytest.mark.parametrize("first", [False, True])
def test_the_register_is_replayed_by_entry(tmp_path, fake, remote, capsys, first) -> None:
    """R14: a teammate files an entry under the seed's id and retires the one it ranked: both seeds
    are there, the retrospective's under the next free id, which its direction doc names, and the
    ranking that lost its entry is said."""
    root = _repo(tmp_path)
    if first:
        _draft(root, "retro")
    else:
        _proposed(root, "retro", capsys)
    text = (_git(root, "show", f"HEAD:{REGISTER}") + "\n").replace(
        _entry("2026-12-01-1", "First", "Theme: docs") + "\n", ""
    )
    mine = _entry("2026-12-10-1", "Somebody's own", "Theme: docs")
    _theirs(tmp_path, remote, {REGISTER: f"{text}\n{mine}"}, "File 2026-12-10-1")
    out = _yes(root, "retro", capsys) if first else _run(root, "retro", capsys)[1]
    assert out["state"] == "proposed" and out["renumbered"] == {"2026-12-10-1": "2026-12-10-2"}, out
    assert out["rerank_gone"] == ["2026-12-01-1"]
    branch = _record(root)["retro"]["branch"]
    held = _register(remote, branch)
    assert held["2026-12-10-1"]["title"] == "Somebody's own"
    assert held["2026-12-10-2"]["title"] == "A seed" and "2026-12-01-2" in held
    assert "2026-12-01-1" not in held
    assert "See 2026-12-10-2." in _git(remote, "show", f"{branch}:{DIRECTION}")


def test_a_ranking_is_set_on_the_entry_as_it_is_now(tmp_path, fake, remote, capsys) -> None:
    """R14: a teammate edits the ranked entry and files another: the edit stays, the ranking is set
    in it, and nothing is renumbered or gone."""
    root = _repo(tmp_path)
    _proposed(root, "retro", capsys)
    text = _git(root, "show", f"HEAD:{REGISTER}") + "\n"
    text = text.replace("Why it matters.\n\nTheme: docs", "Why it matters more.\n\nTheme: docs")
    other = _entry("2026-12-09-1", "Another")
    _theirs(tmp_path, remote, {REGISTER: f"{text}\n{other}"}, "File 2026-12-09-1")
    code, out = _run(root, "retro", capsys)
    assert code == 0 and not {"renumbered", "rerank_gone"} & set(out), out
    held = _register(remote, _record(root)["retro"]["branch"])
    first = held["2026-12-01-1"]
    assert first["text"] == ["Why it matters more."]
    assert first["fields"] == {"Theme": "docs", "Priority": "high"}
    assert list(held) == ["2026-12-01-1", "2026-12-01-2", "2026-12-09-1", "2026-12-10-1"]


def test_an_id_that_landed_and_left_is_never_used_again(tmp_path, fake, remote, capsys) -> None:
    """R14: the seed's id was filed and retired by somebody while it waited."""
    root = _repo(tmp_path)
    _proposed(root, "retro", capsys)
    text = _git(root, "show", f"HEAD:{REGISTER}") + "\n"
    gone = _entry("2026-12-10-1", "Short lived")
    _theirs(tmp_path, remote, {REGISTER: f"{text}\n{gone}"}, "File 2026-12-10-1")
    _theirs(tmp_path, remote, {REGISTER: text}, "Retire 2026-12-10-1")
    code, out = _run(root, "retro", capsys)
    assert code == 0 and out["renumbered"] == {"2026-12-10-1": "2026-12-10-2"}, out
    assert "2026-12-10-1" not in _register(remote, _record(root)["retro"]["branch"])


@pytest.mark.parametrize("first", [False, True])
def test_another_retrospective_landed_first(
    tmp_path, fake, remote, capsys, monkeypatch, first
) -> None:
    """R15: it is named by date and author, with what it means and the way on, and nothing is
    pushed or put away."""
    root = _repo(tmp_path)
    if first:
        _draft(root, "retro")
        key = _check(root, "retro", capsys)["approves"]
    else:
        entry = _proposed(root, "retro", capsys)
        key = None
    clone = pr._teammate(tmp_path, remote)
    with monkeypatch.context() as m:
        m.setenv("GIT_AUTHOR_NAME", "Ada")
        pr._push_theirs(clone, "main", {"d.md": "d\n"}, "Retrospective 2026-12-09")
    before = _refs(remote), _git(root, "status", "--porcelain")
    said = ["Retrospective 2026-12-09", "Ada", "the same window", "/sdlc:retro"]
    said += [] if first else [entry["url"], f"refs/sdlc/proposed/{entry['branch']}"]
    _refused(root, "retro", capsys, *said, approved=key)
    assert (_refs(remote), _git(root, "status", "--porcelain")) == before


# ---------------------------------------------------------------- finishing


@both
@pytest.mark.parametrize("branch", ["there", "gone", "theirs"])
def test_a_merged_one_is_finished(tmp_path, fake, remote, capsys, kind, branch) -> None:
    """R16: the base branch here is the remote's, no commit is made, the record and its ref are
    gone, and its branch too, unless somebody pushed to it."""
    root = _repo(tmp_path)
    entry = _proposed(root, kind, capsys)
    sha = _merge(tmp_path, remote, fake, entry["branch"])
    if branch == "gone":
        _git(remote, "update-ref", "-d", f"refs/heads/{entry['branch']}")
    elif branch == "theirs":
        clone = pr._teammate(tmp_path, remote)
        pr._push_theirs(clone, entry["branch"], {"b.txt": "b\n"}, "Late")
    code, out = _run(root, kind, capsys)
    assert code == 0 and out["state"] == "merged" and "uncounted" not in out, out
    assert _git(root, "rev-parse", "main") == sha == _git(remote, "rev-parse", "main")
    assert pr._line(root, "main")[0] == SUBJECTS[kind] and _git(root, "status", "-s") == ""
    left = [r for r in _refs(remote).splitlines() if entry["branch"] in r]
    assert bool(left) is (branch == "theirs") and ("branch_left" in out) is (branch == "theirs")
    assert _record(root) == {} and "refs/sdlc/proposed/" not in _refs(root)


@both
@pytest.mark.parametrize("how", ["squash", "merge"])
def test_a_merge_in_another_shape_is_finished_and_said(
    tmp_path, fake, remote, capsys, kind, how
) -> None:
    """R17: no commit of its own subject on the base branch's line: finished once, naming what
    won't be counted."""
    root = _repo(tmp_path)
    entry = _proposed(root, kind, capsys)
    sha = _merge(tmp_path, remote, fake, entry["branch"], how)
    code, out = _run(root, kind, capsys)
    assert code == 0 and "retrospective" in out["uncounted"], out
    assert _git(root, "rev-parse", "main") == sha and _record(root) == {}
    if kind == "retro":
        assert sdlc.last_retrospective(root, "main") is None


def test_a_change_landed_while_one_waited_is_the_next_one_s(tmp_path, fake, remote, capsys) -> None:
    """R18: through a real proposal, replayed onto a base that moved, then merged."""
    root = _repo(tmp_path)
    rt._close(root, "001-before")
    _git(root, "push", "-q", "origin", "main")
    _proposed(root, "retro", capsys)
    clone = pr._teammate(tmp_path, remote)
    rt._close(clone, "002-meanwhile")
    _git(clone, "push", "-q", "origin", "main")
    assert _run(root, "retro", capsys)[0] == 0
    _merge(tmp_path, remote, fake, _record(root)["retro"]["branch"])
    assert _run(root, "retro", capsys)[0] == 0
    out = _reads(root)
    assert _names(out["changes"]) == ["002-meanwhile"] and out["since"]["date"] == "2026-12-10"


def test_a_teammate_s_open_one_is_listed_and_bounds_nothing(tmp_path, fake, remote, capsys) -> None:
    """R20: by number and link, under `others`, never this clone's own; and `since` is where it
    was."""
    root = _repo(tmp_path)
    clone = pr._teammate(tmp_path, remote)
    theirs = _proposed(clone, "retro", capsys)
    _proposed(clone, "setup", capsys)
    was = sdlc.last_retrospective(root, "main")
    out = _check(root, "retro", capsys)
    assert [(o["number"], o["url"]) for o in out["others"]] == [(theirs["number"], theirs["url"])]
    _git(root, "fetch", "-q", "origin")
    assert sdlc.last_retrospective(root, "main") == was
    assert _check(clone, "retro", capsys)["others"] == []


def test_a_fork_s_retro_branch_is_no_teammate_s_retrospective(
    tmp_path, fake, remote, capsys
) -> None:
    """784 R3: a fork's pull request named like a retrospective's is no teammate's, and bounds
    nothing; the repo's own still is."""
    root = _repo(tmp_path)
    clone = pr._teammate(tmp_path, remote)
    theirs = _proposed(clone, "retro", capsys)
    one = next(p for p in fake()["prs"] if p["number"] == theirs["number"])
    fork = {**one, "number": 9000, "id": "PR_9000", "url": "https://github.com/o/r/pull/9000",
            "isCrossRepository": True}  # fmt: skip
    fake.set(prs=[*fake()["prs"], fork])
    out = _check(root, "retro", capsys)
    assert [o["number"] for o in out["others"]] == [theirs["number"]], out["others"]


# ---------------------------------------------------------------- what is shown


def _status(root: Path, monkeypatch, capsys) -> str:
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    capsys.readouterr()
    assert sdlc.main() in (0, None)
    return capsys.readouterr().out


SAID = {
    "none": "isn't open yet", "proposed": "waiting on review", "stale": "main has moved",
    "merged": "merged: /sdlc:{kind} finishes it", "closed": "was closed: /sdlc:{kind} starts",
}  # fmt: skip


@both
@pytest.mark.parametrize("state", SAID)
def test_status_says_what_one_in_flight_waits_on(
    tmp_path, fake, remote, capsys, monkeypatch, kind, state
) -> None:
    """R24: from the record alone, with its link and the command that moves it on, in place of
    "Retro due" and of the setup nudge, which the update hook repeats; and `readiness` gives a
    setup's as `proposal`."""
    root = _repo(tmp_path)
    due = {"due": True, "why": ["2 releases"], "releases": [], "since": None}
    monkeypatch.setattr(sdlc, "retro_due", lambda *_: due)
    out = _status(root, monkeypatch, capsys)
    assert "■ Retro due: 2 releases" in out and "set up with 0.1.0" in out
    capsys.readouterr()
    sdlc.cmd_readiness(root)
    assert json.loads(capsys.readouterr().out)["proposal"] is None
    if state == "none":
        _draft(root, kind)
        key = _check(root, kind, capsys)["approves"]
        with monkeypatch.context() as m, pytest.raises(Stopped):
            _killed(m, "_push_change", True, lambda *a: True)
            _run(root, kind, capsys, approved=key)
    else:
        entry = _proposed(root, kind, capsys)
        if state == "stale":
            _theirs(tmp_path, remote, {"a.txt": "a\n"})
            _git(root, "pull", "-q", "--ff-only", "origin", "main")
        elif state != "proposed":
            data = _record(root)
            data[kind]["seen"]["state"] = state
            (root / ".git" / "sdlc-records.json").write_text(json.dumps(data), encoding="utf-8")
    ran = len(fake.ran("pr"))
    out = _status(root, monkeypatch, capsys)
    wanted = SAID[state].format(kind=kind)
    (line,) = [x for x in out.splitlines() if SUBJECTS[kind] in x]
    assert wanted in line and f"/sdlc:{kind}" in line, line
    assert state == "none" or entry["url"] in line
    assert line.startswith("■ Retro: " if kind == "retro" else "■ Setup: "), line
    assert ("Retro due" in out) is (kind == "setup")
    assert ("set up with" in out) is (kind == "retro")
    capsys.readouterr()
    sdlc.cmd_readiness(root)
    given = json.loads(capsys.readouterr().out)["proposal"]
    if kind == "retro":
        assert given is None
    else:
        assert given["state"] == (None if state == "none" else state) and wanted in given["said"]
        monkeypatch.setattr(sdlc, "in_place", lambda: False)
        monkeypatch.setattr(sdlc.updates, "check_update", lambda *_, **__: {})
        monkeypatch.setattr(sdlc.updates, "update_line", lambda *_: None)
        assert wanted in sdlc.updates.hook_line(root, root)
    assert len(fake.ran("pr")) == ran


# ---------------------------------------------------------------- a drop


def _dropped(root: Path, capsys, **given) -> tuple[Path, str]:
    """A change dropped before it was proposed, committed on its own branch: its worktree and its
    name. `given` are `pr._shipped()`'s."""
    tree, branch = pr._shipped(root, **given)
    path = tree / ".sdlc" / "work" / branch / "intent.md"
    text = path.read_text(encoding="utf-8").replace("stage: shipped", "stage: build", 1)
    path.write_text(text, encoding="utf-8")
    _git(tree, "commit", "-qam", "Back at build")
    assert pr._dropped(root, tree, branch, capsys)[0] == 0
    return tree, branch


def _tip(root: Path, branch: str) -> str | None:
    return sdlc._git(root, "rev-parse", "-q", "--verify", f"refs/heads/{branch}")


def _overflowing(root: Path, tree: Path, branch: str, monkeypatch) -> None:
    """The issue's body one character too short for the intent, which then goes as a comment."""
    change = sdlc._tracker_change(root, tree / ".sdlc" / "work" / branch)
    monkeypatch.setattr(sdlc, "ISSUE_LIMIT", len(change["body"]) - 1)


def _issue(fake, number: int = 1) -> dict:
    return next(i for i in fake()["issues"] if i["number"] == number)


@pytest.mark.parametrize("push", ["", '[git]\npush = ["close"]\n'])
def test_a_drop_leaves_its_issue_alone_as_its_record(
    tmp_path, fake, remote, capsys, monkeypatch, push
) -> None:
    """R21, R22: no commit on any branch, no push and no pull request, whatever `git.push` names and
    whatever the base branch here holds alone; its issue is closed as not planned with the reason,
    its commits are under its ref, and the worktree, the branch and the cleanup are done with."""
    config = pr.PR.replace("[git]\n", push or "[git]\n", 1) + "[commands]\n" + pr.CLEAN
    root = _repo(tmp_path, config)
    tree, branch = _dropped(root, capsys)
    _git(root, "commit", "-q", "--allow-empty", "-m", "Mine alone")
    tip, refs = _tip(root, branch), _refs(remote)
    base = _git(root, "rev-parse", "main")
    _, shown = pr._close(root, "001", capsys, monkeypatch, check_only=True)
    ref = f"refs/sdlc/dropped/{branch}"
    assert shown["land"] == "pr" and shown["asks"] is True, shown
    for part in ("GitHub issue #1", "not planned", ref, "no commit on main", "echo 001"):
        assert part in shown["question"], part
    assert f'"Drop {branch}"' not in shown["question"]
    assert "withdraw any pull request it has open" in shown["question"]
    assert tree.exists() and _issue(fake)["state"] == "OPEN"
    code, out = pr._close(root, "001", capsys, monkeypatch)
    assert code == 0 and out["kept"] == ref and "cleanup" in out["done"], out
    assert "withdraw pull request" not in out["done"]
    assert _git(root, "rev-parse", "main") == base and _refs(remote) == refs
    assert _git(root, "rev-parse", ref) == tip and _tip(root, branch) is None
    assert not tree.exists() and not fake()["prs"]
    issue = _issue(fake)
    assert (issue["state"], issue["reason"]) == ("CLOSED", "not planned")
    assert "The problem went away." in issue["body"] and "measure" not in out
    assert "branch_left" not in out


def test_a_drop_s_own_question_names_its_issue_and_ref(tmp_path, fake, remote, capsys) -> None:
    """R25: `drop --check` words the whole question where no commit is made, and gives none where
    one is."""
    for land, name in (("pr", "a"), ("local", "b")):
        (tmp_path / name).mkdir()
        root = pr._repo(tmp_path / name, pr.PR if land == "pr" else LOCAL)
        _, branch = pr._shipped(root)
        path = root / ".claude" / "worktrees" / branch / ".sdlc" / "work" / branch / "intent.md"
        text = path.read_text(encoding="utf-8").replace("stage: shipped", "stage: build", 1)
        path.write_text(text, encoding="utf-8")
        capsys.readouterr()
        sdlc.cmd_drop(root, "001", True)
        out = json.loads(capsys.readouterr().out)
        assert ("question" in out) is (land == "pr") is ("land" in out), out
        if land == "pr":
            said = out["question"]
            assert said.startswith(f"Drop {branch} at build: record this reason in its intent, ")
            assert "GitHub issue #1" in said and f"refs/sdlc/dropped/{branch}" in said
            assert f'"Drop {branch}"' not in said
            assert said.endswith("? (yes / edit the reason / no)")


@pytest.mark.parametrize("fails", ["comment", "close", "edit", "view"])
def test_nothing_goes_while_the_issue_can_t_be_written(
    tmp_path, fake, remote, capsys, monkeypatch, fails
) -> None:
    """R21: a write that fails, or an issue that doesn't read back, stops the drop with the worktree
    and the branch in place and no ref; the next run finishes it."""
    root = _repo(tmp_path)
    tree, branch = _dropped(root, capsys)
    tip = _tip(root, branch)
    with monkeypatch.context() as m:
        if fails == "comment":
            _overflowing(root, tree, branch, m)
        m.setenv("FAKE_GH_FAIL", fails)
        code, out = pr._close(root, "001", capsys, monkeypatch)
    assert code == 1 and "archive failed" in " ".join(out["refusals"]), out
    assert tree.exists() and _tip(root, branch) == tip and "sdlc/dropped" not in _refs(root)
    assert pr._close(root, "001", capsys, monkeypatch)[0] == 0
    assert "The problem went away." in _issue(fake)["body"] and not tree.exists()


def test_no_tracker_to_reach_is_a_refusal(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R21: a local drop goes on with no mirror, and this one doesn't: its issue is its record."""
    root = _repo(tmp_path)
    tree, branch = _dropped(root, capsys)
    with monkeypatch.context() as m:
        m.setattr(sdlc, "archive_unavailable", lambda *_: "gh isn't here")
        for flags in ({"check_only": True}, {}):
            code, out = pr._close(root, "001", capsys, monkeypatch, **flags)
            assert code == 1 and "gh isn't here" in " ".join(out["refusals"]), out
    assert tree.exists() and _tip(root, branch) and _issue(fake)["state"] == "OPEN"


def test_an_issue_closed_by_hand_still_gets_the_reason(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R21: closed on GitHub before the drop, with the change as it was then."""
    root = _repo(tmp_path)
    tree, branch = pr._shipped(root)
    sdlc.tracker(root, sdlc.load_config(root)[0]).sync(
        sdlc._tracker_change(root, tree / ".sdlc" / "work" / branch)
    )
    path = tree / ".sdlc" / "work" / branch / "intent.md"
    text = path.read_text(encoding="utf-8").replace("stage: shipped", "stage: build", 1)
    path.write_text(text, encoding="utf-8")
    _git(tree, "commit", "-qam", "Back at build")
    issue = _issue(fake)
    subprocess.run(["gh", "issue", "close", issue["url"], "--reason", "completed"], check=True)
    assert "went away" not in _issue(fake)["body"]
    assert pr._dropped(root, tree, branch, capsys)[0] == 0
    assert pr._close(root, "001", capsys, monkeypatch)[0] == 0
    assert "The problem went away." in _issue(fake)["body"]


DROP_STOPS = ["_step_verify_drop", "_step_archive", "_step_keep_drop", "_step_remove_worktree"]


@pytest.mark.parametrize("before", [True, False])
@pytest.mark.parametrize("stop", DROP_STOPS)
def test_a_drop_stopped_anywhere_keeps_its_commits(
    tmp_path, fake, remote, capsys, monkeypatch, stop, before
) -> None:
    """R22: at every stop the last commit is on its branch or under its ref; a rerun that finds the
    worktree finishes, and posts nothing twice."""
    root = _repo(tmp_path)
    tree, branch = _dropped(root, capsys)
    _overflowing(root, tree, branch, monkeypatch)
    tip = _tip(root, branch)
    whole = getattr(pr._owner(stop), stop)

    def killed(c):
        if not before:
            assert whole(c) is None
        raise Stopped

    with monkeypatch.context() as m, pytest.raises(Stopped):
        m.setattr(pr._owner(stop), stop, killed)
        pr._close(root, "001", capsys, monkeypatch)
    kept = sdlc._git(root, "rev-parse", "-q", "--verify", f"refs/sdlc/dropped/{branch}")
    assert tip in (_tip(root, branch), kept)
    if not tree.exists():
        assert kept == tip
        return
    assert pr._close(root, "001", capsys, monkeypatch)[0] == 0 and not tree.exists()
    assert _git(root, "rev-parse", f"refs/sdlc/dropped/{branch}") == tip
    posted = [c["body"].splitlines()[0] for c in _issue(fake)["comments"]]
    assert posted and len(posted) == len(set(posted)), posted


def test_a_commit_made_while_it_closes_is_never_lost(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R22: one made after the issue was written stops the drop with the worktree in place."""
    root = _repo(tmp_path)
    tree, branch = _dropped(root, capsys)
    whole = closing._step_archive

    def late(c):
        err = whole(c)
        _git(tree, "commit", "-q", "--allow-empty", "-m", "A late thought")
        return err

    with monkeypatch.context() as m:
        m.setattr(closing, "_step_archive", late)
        code, out = pr._close(root, "001", capsys, monkeypatch)
    assert code == 1 and "close again" in " ".join(out["refusals"]) and tree.exists(), out
    tip = _tip(root, branch)
    assert pr._close(root, "001", capsys, monkeypatch)[0] == 0
    assert _git(root, "rev-parse", f"refs/sdlc/dropped/{branch}") == tip


def test_a_branch_pushed_by_hand_is_dropped_and_said(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R22: its upstream isn't what `branch -d` measures it by, nothing is forced, and what stays on
    the remote is named with the command that removes it."""
    root = _repo(tmp_path)
    tree, branch = pr._shipped(root)
    _git(tree, "push", "-q", "-u", "origin", branch)
    path = tree / ".sdlc" / "work" / branch / "intent.md"
    text = path.read_text(encoding="utf-8").replace("stage: shipped", "stage: build", 1)
    path.write_text(text, encoding="utf-8")
    _git(tree, "commit", "-qam", "Back at build")
    assert pr._dropped(root, tree, branch, capsys)[0] == 0
    refs, ran = _refs(remote), pr._spied(monkeypatch)
    code, out = pr._close(root, "001", capsys, monkeypatch)
    assert code == 0 and _tip(root, branch) is None and _refs(remote) == refs, out
    assert f"git push origin --delete {branch}" in out["branch_left"]
    assert not [a for a in ran if "-D" in a or "--force" in a or a[0] == "push"]


def test_a_drop_recorded_before_the_key_finishes_as_it_began(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R21: with its `Drop` commit made and its worktree left, turning the key on adds no ref."""
    root = _repo(tmp_path, LOCAL)
    tree, branch = _dropped(root, capsys)

    def killed(c):
        raise Stopped

    with monkeypatch.context() as m, pytest.raises(Stopped):
        m.setattr(closing, "_step_remove_worktree", killed)
        pr._close(root, "001", capsys, monkeypatch)
    _write(root, ".sdlc/config.toml", pr.PR)
    _git(root, "commit", "-qam", "Through a pull request")
    code, out = pr._close(root, "001", capsys, monkeypatch)
    assert code == 0 and "land" not in out and not tree.exists(), out
    assert "sdlc/dropped" not in _refs(root)
    assert [d["name"] for d in sdlc.dropped_changes(root, None, "main")] == [branch]


def _dropped_whole(tmp_path: Path, capsys, monkeypatch) -> tuple[Path, str]:
    root = _repo(tmp_path)
    tree, branch = pr._shipped(root)
    assert pr._yes(root, "001", capsys, monkeypatch)[0] == 0
    assert pr._dropped(root, tree, branch, capsys)[0] == 0
    code, out = pr._close(root, "001", capsys, monkeypatch)
    assert code == 0 and "withdraw pull request" in out["done"], out
    return root, branch


def test_this_clone_reads_a_kept_drop_as_ended(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R23: its branch on the remote isn't listed as open, and checking it out is refused, naming
    the ref and the way back; another clone's list still has it."""
    root, branch = _dropped_whole(tmp_path, capsys, monkeypatch)
    cfg = sdlc.load_config(root)[0]
    _git(root, "fetch", "-q", "origin")
    assert branch in _refs(remote) and sdlc.remote_changes(root, cfg) == []
    clone = pr._teammate(tmp_path, remote)
    assert sdlc.remote_changes(clone, cfg) == [branch]
    listed = {"state": "read", "open": [{"branch": branch, "title": "t", "url": "u"}]}
    assert sdlc.remote_proposals(root, cfg, listed)[0] == []
    capsys.readouterr()
    assert sdlc.cmd_checkout(root, "001") == 1
    said = capsys.readouterr().err
    assert f"refs/sdlc/dropped/{branch}" in said and "git branch" in said


def test_a_reworks_line_may_name_a_kept_drop(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R23: neither `vet` nor `retro` says it names no change. The retrospective counts the drop
    from its closed issue (590 R14); while GitHub can't be read it counts none, and says so in its
    data and in its report (590 R16)."""
    root, branch = _dropped_whole(tmp_path, capsys, monkeypatch)
    folder = root / ".sdlc" / "work" / "002-again"
    folder.mkdir(parents=True)
    text = "---\nid: 002\nslug: again\nstage: intent\ntier: 1\nreworks: 001\n---\n\n# 002 — Again\n"
    (folder / "intent.md").write_text(text, encoding="utf-8")
    problems = sdlc.analyze(root)["problems"]
    assert not [p for p in problems if p["kind"] == "reworks"], problems
    later = [{"name": "002-again", "reworks": ["001"], "close_date": "2026-12-10", "metrics": {}}]
    links, _, unknown = sdlc.retro._rework(root, "main", later, {}, {"002-again": ""})
    assert unknown == [] and links[0]["reworks"] == branch and links[0]["dropped"] is True
    out = _reads(root)
    assert [(d["name"], d["source"]) for d in out["dropped"]] == [(branch, "issue")]
    assert "changes dropped" not in [u["signal"] for u in out["unmeasured"]]
    cfg = sdlc.load_config(root)[0]
    assert "isn't in that count" not in sdlc.retro.retro_report(root, cfg, DAY)
    monkeypatch.setenv("FAKE_GH_FAIL", "list")
    out = _reads(root)
    assert out["dropped"] == [] and "changes dropped" in [u["signal"] for u in out["unmeasured"]]
    assert "isn't in that count" in sdlc.retro.retro_report(root, cfg, DAY)
    monkeypatch.delenv("FAKE_GH_FAIL")
    _write(root, ".sdlc/config.toml", LOCAL)
    _git(root, "commit", "-qam", "Back to local")
    assert "changes dropped" not in [u["signal"] for u in _reads(root)["unmeasured"]]


# ---------------------------------------------------------------- the retrospective's window


def _retrospective(root: Path, day: str, counted: str | None = None, at: str = "") -> str:
    """A `Retrospective` commit as GitHub leaves one: `counted` on its `Sdlc-Counted` line."""
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "DIRECTION.md").write_text(f"# Direction\n\n{day} {at}\n", encoding="utf-8")
    _git(root, "add", "-A")
    more = ["-m", f"Sdlc-Counted: {counted}"] if counted else []
    rt._git(root, "commit", "-q", "-m", f"Retrospective {day}", *more, when=f"{day}T15:00:00Z")
    return _git(root, "rev-parse", "HEAD")


def _names(rows: list[dict]) -> list[str]:
    return [r["name"] for r in rows]


def _reads(root: Path) -> dict:
    return sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 24))


def _waited(tmp_path: Path) -> tuple[Path, str]:
    """A retrospective counted after 001 and merged after 002 landed: the repo, and what it counted
    to. 003 landed since."""
    root = rt._repo(tmp_path)
    rt._close(root, "001-before", closed="2026-10-02")
    counted = _git(root, "rev-parse", "HEAD")
    rt._close(root, "002-meanwhile", closed="2026-10-11")
    _git(root, "tag", "v0.2.0")
    _retrospective(root, "2026-10-10", counted)
    rt._close(root, "003-after", closed="2026-10-12")
    return root, counted


def test_the_window_starts_where_the_last_one_counted_to(tmp_path) -> None:
    """R18: what landed while a retrospective waited is the next one's, and what landed before it
    was counted is not."""
    root, counted = _waited(tmp_path)
    out = _reads(root)
    assert _names(out["changes"]) == ["002-meanwhile", "003-after"]
    assert out["since"]["counted"] == counted and out["since"]["date"] == "2026-10-10"
    assert out["since"]["sha"] == _git(root, "rev-parse", "--short", "HEAD~2")
    assert [t["tag"] for t in out["releases"]] == ["v0.2.0"]
    cfg = sdlc.load_config(root)[0]
    assert sdlc.retro_due(root, cfg)["releases"] == ["v0.2.0"]


def test_a_retrospective_with_no_counted_line_starts_at_its_own_commit(tmp_path) -> None:
    """R18: as before, and `since` says nothing new."""
    root = rt._repo(tmp_path)
    rt._close(root, "001-before", closed="2026-10-02")
    _retrospective(root, "2026-10-10")
    rt._close(root, "002-after", closed="2026-10-11")
    out = _reads(root)
    assert _names(out["changes"]) == ["002-after"] and set(out["since"]) == {"sha", "date"}


@pytest.mark.parametrize("given", ["0" * 40, "HEAD", "later"])
def test_a_counted_line_that_names_no_earlier_commit_is_not_read(tmp_path, given) -> None:
    """R18: only a commit of the base branch's own line, before the retrospective, is a start."""
    root = rt._repo(tmp_path)
    rt._close(root, "001-before", closed="2026-10-02")
    _retrospective(root, "2026-10-10", given)
    assert _names(_reads(root)["changes"]) == []


@pytest.mark.parametrize("where", ["another commit", "the retrospective"])
def test_a_counted_line_that_runs_on_breaks_no_window(tmp_path, where) -> None:
    """R18: a trailer value folded onto a second line is no row of its own, wherever it is on the
    base branch's line, so the window, `retro_due()` and `status` still read; on a retrospective it
    names no start, and the window begins at its own commit."""
    root = rt._repo(tmp_path)
    rt._close(root, "001-before", closed="2026-10-02")
    counted = _git(root, "rev-parse", "HEAD")
    if where == "another commit":
        folded = "Sdlc-Counted: abc\n  def"
        _git(root, "commit", "-q", "--allow-empty", "-m", "by hand", "-m", folded)
        _retrospective(root, "2026-10-10")
    else:
        _retrospective(root, "2026-10-10", f"{counted}\n  more")
    rt._close(root, "002-after", closed="2026-10-11")
    (since,) = sdlc.retrospectives(root, "main")
    assert "counted" not in since and since["date"] == "2026-10-10"
    assert _names(_reads(root)["changes"]) == ["002-after"]
    assert sdlc.retro_due(root, sdlc.load_config(root)[0]) is not None


def test_every_reader_of_the_window_starts_there(tmp_path) -> None:
    """R18: the workarounds, the bugs a triage closed and the previous window's figures too."""
    root = rt._repo(tmp_path)
    rt._close(root, "001-first", closed="2026-10-01")
    _retrospective(root, "2026-10-02")
    rt._close(root, "002-counted", closed="2026-10-03")
    _git(root, "commit", "-q", "--allow-empty", "-m", "by hand, before the count")
    counted = _git(root, "rev-parse", "HEAD")
    (root / "hand.txt").write_text("by hand\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "by hand, meanwhile")
    retired = "Sdlc-Retired: 2026-10-01-1 severity=high reason=wontfix"
    _git(root, "commit", "-q", "--allow-empty", "-m", "Retire 2026-10-01-1", "-m", retired)
    rt._close(root, "003-meanwhile", closed="2026-10-09", based=True)
    _retrospective(root, "2026-10-08", counted)
    out = _reads(root)
    assert _names(out["changes"]) == ["003-meanwhile"]
    outside = out["simplicity"]["workarounds"]["outside"]
    assert [r["subject"] for r in outside["rows"]] == ["by hand, meanwhile"], outside
    assert out["bugs"]["retired"] == {"wontfix": 1}
    since = sdlc.last_retrospective(root, "main")
    assert _names(sdlc.retro._previous_window(root, "main", since)) == ["002-counted"]
    assert out["bugs"]["rate"]["previous"]["changes"] == 1


def test_two_over_one_window_are_read_as_one(tmp_path) -> None:
    """R19: with two that counted the same window, the next starts at the furthest either counted
    to, the previous window is the one before both, and another clone reads the same."""
    root = rt._repo(tmp_path)
    rt._close(root, "001-first", closed="2026-10-01")
    _retrospective(root, "2026-10-02")
    rt._close(root, "002-both", closed="2026-10-03")
    early = _git(root, "rev-parse", "HEAD")
    rt._close(root, "003-one", closed="2026-10-04")
    late = _git(root, "rev-parse", "HEAD")
    rt._close(root, "004-neither", closed="2026-10-05")
    _retrospective(root, "2026-10-06", late, at="the first to merge")
    _retrospective(root, "2026-10-07", early, at="the second")
    out = _reads(root)
    assert _names(out["changes"]) == ["004-neither"]
    assert out["since"]["counted"] == late and out["since"]["date"] == "2026-10-07"
    since = sdlc.last_retrospective(root, "main")
    previous = sdlc.retro._previous_window(root, "main", since)
    assert _names(previous) == ["002-both", "003-one"]
    assert out["bugs"]["rate"]["previous"]["changes"] == 2
    clone = tmp_path / "clone"
    _git(tmp_path, "clone", "-q", str(root), str(clone))
    theirs = _reads(clone)
    assert theirs["since"] == out["since"] and _names(theirs["changes"]) == ["004-neither"]


def test_a_file_written_into_a_record_s_tree_keeps_its_mode(tmp_path):
    """554 (review nit): a file `_tree_with()` writes, as a replay's renumbered id in a file the
    retrospective changed, keeps the mode the tree gave it: an executable stays one and a link a
    link. A file new to the tree is a plain one."""
    root = _repo(tmp_path)
    _write(root, "run.sh", "echo 2026-12-10-1\n")
    _git(root, "add", "run.sh")
    _git(root, "update-index", "--chmod=+x", "run.sh")
    link = subprocess.run(["git", "-C", str(root), "hash-object", "-w", "--stdin"], input="run.sh",
                          capture_output=True, text=True, check=True).stdout.strip()  # fmt: skip
    _git(root, "update-index", "--add", "--cacheinfo", f"120000,{link},here.sh")
    _git(root, "commit", "-q", "-m", "Add a script and a link to it")
    texts = {"run.sh": "echo 2026-12-10-2\n", "here.sh": "run.sh", "new.md": "# New\n"}
    tree, why = land_record._tree_with(root, "HEAD", texts)
    assert why is None
    listed = _git(root, "ls-tree", tree).splitlines()
    modes = {row.split("\t")[1]: row.split()[0] for row in listed}
    assert (modes["run.sh"], modes["here.sh"], modes["new.md"]) == ("100755", "120000", "100644")
    assert _git(root, "show", f"{tree}:run.sh") == "echo 2026-12-10-2"
