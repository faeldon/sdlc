"""A release landing through a pull request (534): `[git] land = "pr"`. The remote, the fake `gh`
and the merges GitHub makes are `test_pull_request.py`'s; a landed change is built as
`test_release.py` builds one."""

from __future__ import annotations

import json
import re
import shlex
import shutil
import subprocess
from pathlib import Path

import pytest
import test_pull_request as pr
import test_release as rel

sdlc, closing, land_release = pr.sdlc, pr.sdlc.closing, pr.sdlc.land_release
fake, remote = pr.fake, pr.remote
_git, _merge, _refs = pr._git, pr._merge, pr._refs
BRANCH = "sdlc-release"
REF = f"refs/sdlc/proposed/{BRANCH}"
VERSIONS = '[release]\nversion_files = ["pkg.json"]\n'
UNITS = """\
[release]
tag = "{name}/v{version}"

[[release.unit]]
name = "reader"
paths = ["reader/"]
version_files = ["reader/pkg.json"]

[[release.unit]]
name = "writer"
paths = ["writer/"]
version_files = ["writer/pkg.json"]
"""


def _config(land: str | None = "pr", more: str = VERSIONS) -> str:
    return pr.GITHUB + (f'[git]\nland = "{land}"\n' if land else "") + more


def _repo(tmp_path: Path, config: str | None = None, files=("pkg.json",), tags=("v0.4.2",)) -> Path:
    """A repo at 0.4.2, tagged, with one minor change landed since, its remote holding it all."""
    root = pr._repo(tmp_path, config or _config())
    for name in files:
        (root / name).parent.mkdir(exist_ok=True)
        (root / name).write_text(rel.PKG.replace("{v}", "0.4.2"), encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a version")
    for tag in tags:
        _git(root, "tag", "-a", tag, "-m", tag)
    if files == ("pkg.json",):
        rel._close(root, "001-thing", "minor", "A thing")
    _git(root, "push", "-q", "origin", "main", "--tags")
    return root


def _units(tmp_path: Path) -> Path:
    """Two units, each with a change of its own landed since its tag."""
    files = ("reader/pkg.json", "writer/pkg.json")
    root = _repo(tmp_path, _config(more=UNITS), files, ("reader/v0.4.2", "writer/v0.4.2"))
    _touching(root, "001-read", "reader/read.txt", "minor")
    _touching(root, "002-write", "writer/write.txt", "patch")
    _git(root, "push", "-q", "origin", "main")
    return root


def _touching(root: Path, name: str, path: str, impact: str) -> None:
    """A landed change whose diff is `path`."""
    rel._ship(root, name, impact)
    (root / path).write_text("the change\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "--amend", "--no-edit")
    _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")
    _git(root, "commit", "-q", "-m", f"Close {name}")


def _release(root: Path, capsys, **flags) -> tuple[int, dict]:
    capsys.readouterr()
    code = sdlc.cmd_release(root, **flags)
    return code, json.loads(capsys.readouterr().out)


def _check(root: Path, capsys, **flags) -> dict:
    code, out = _release(root, capsys, check_only=True, **flags)
    assert code == 0, out
    return out


def _yes(root: Path, capsys, **flags) -> dict:
    """A release as the skill runs it: `--check`, then the run with what its question named."""
    shown = _check(root, capsys, **flags)
    assert shown["asks"] is True, shown
    code, out = _release(root, capsys, approved=shown["approves"], **flags)
    assert code == 0, out
    return out


def _refused(root: Path, capsys, *said: str, **flags) -> dict:
    code, out = _release(root, capsys, **flags)
    told = " ".join(out["refusals"])
    assert code == 1 and all(s in told for s in said), out
    return out


def _record(root: Path) -> dict | None:
    path = root / ".git" / "sdlc-release.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def _tags(repo: Path) -> dict[str, str]:
    """Each tag and the commit it names."""
    names = _git(repo, "tag").splitlines()
    return {t: _git(repo, "rev-parse", f"{t}^{{commit}}") for t in names}


def _land(root: Path, name: str, impact: str = "patch", title: str = "") -> None:
    """Another change landed on the base branch, here and on the remote."""
    rel._close(root, name, impact, title)
    _git(root, "push", "-q", "origin", "main")


def _theirs(tmp_path: Path, remote: Path, *names: str) -> None:
    """Changes a teammate landed on the remote's base branch, not fetched here."""
    clone = pr._teammate(tmp_path, remote, f"clone-{len(list(tmp_path.iterdir()))}")
    for name in names:
        impact, _, name = name.rpartition(":")
        rel._close(clone, name, impact or "patch")
    _git(clone, "push", "-q", "origin", "main")


def _register(root: Path) -> None:
    """A commit on the base branch that is no landed change."""
    _git(root, "commit", "-q", "--allow-empty", "-m", "File 2026-12-01-1")
    _git(root, "push", "-q", "origin", "main")


def _open(fake) -> list[dict]:
    return [p for p in fake()["prs"] if p["state"] == "OPEN"]


# ---------------------------------------------------------------- which way a release goes

NEW_KEYS = {"land", "state", "pr", "asks", "question", "preview", "approves"}


@pytest.mark.parametrize("land", [None, "local"])
def test_a_local_release_is_as_it_was(tmp_path, fake, remote, capsys, monkeypatch, land) -> None:
    """R1: with the key unset or `local` and nothing in flight, no reading of the remote but its
    base branch's (685), no reading of a pull request, no record, and nothing new in the report
    but that reading."""
    root = _repo(tmp_path, _config(land))
    ran, asked = pr._spied(monkeypatch), pr._remote_asks(monkeypatch)
    for flags in ({"check_only": True}, {}):
        code, out = _release(root, capsys, **flags)
        assert code == 0 and not NEW_KEYS & set(out), out
        assert out["pull"]["state"] == "current", out
    assert out["done"] == ["version files", "commit", "tag", "push"]
    assert asked and not pr._only_the_base_read(ran, asked), (ran, asked)
    assert not fake.ran("pr") and not fake.ran("api", "graphql") and _record(root) is None
    assert _tags(remote)["v0.5.0"] == _git(remote, "rev-parse", "main")


def test_land_is_read_from_the_base_branch_s_commit(tmp_path, fake, remote, capsys) -> None:
    """R2: the committed key decides: a value nobody knows is refused by name with nothing
    written."""
    root = _repo(tmp_path, _config("squash"))
    before = rel._state(root), _refs(remote)
    for flags in ({"check_only": True}, {}):
        _refused(root, capsys, "'squash'", "local and pr", **flags)
    assert (rel._state(root), _refs(remote)) == before and _record(root) is None
    assert not fake()["prs"]
    # Untracked by git's word for it, so the checkout is clean and the commit still says squash.
    (root / ".sdlc" / "config.toml").write_text(_config("pr"), encoding="utf-8")
    _git(root, "update-index", "--assume-unchanged", ".sdlc/config.toml")
    _refused(root, capsys, "'squash'")


def test_an_unparsable_base_config_refuses_the_release(tmp_path, fake, remote, capsys) -> None:
    """679: a committed config that won't parse never reads as `local`: release refuses, naming
    the base branch, with nothing committed, tagged, pushed or recorded."""
    root = _repo(tmp_path)
    pr._break_base(root, keep=True)
    before = rel._state(root), _refs(remote)
    for flags in ({"check_only": True}, {}):
        _refused(root, capsys, "on main won't parse", **flags)
    assert (rel._state(root), _refs(remote)) == before and _record(root) is None
    assert not fake()["prs"]


def test_a_proposed_release_finishes_after_the_key_goes_back(
    tmp_path, fake, remote, capsys
) -> None:
    """R2: the record decides, not the key."""
    root = _repo(tmp_path)
    _yes(root, capsys)
    sha = _merge(tmp_path, remote, fake, BRANCH)
    pr._push_theirs(pr._teammate(tmp_path, remote), "main",
                    {".sdlc/config.toml": _config("local")}, "Back to local")  # fmt: skip
    _git(root, "pull", "-q", "--ff-only", "origin", "main")
    assert sdlc._base_land(root, sdlc.load_config(root)[0]) == "local"
    code, out = _release(root, capsys)
    assert code == 0 and out["state"] == "merged", out
    assert _tags(root)["v0.5.0"] == sha and _record(root) is None


# ---------------------------------------------------------------- proposing

LOG = VERSIONS + 'changelog = "CHANGELOG.md"\n'
BUMPED = LOG + (
    'after_bump = "echo {version} > lock.txt && git add lock.txt && echo x > left.txt"\n'
    'prepare = "mkdir -p dist && echo built {version} > dist/out && echo pkg-{version}"\n'
)


def _twin(root: Path, capsys, monkeypatch) -> Path:
    """A copy of the repo released locally from the same commit."""
    twin = root.parent / "twin"
    shutil.copytree(root, twin)
    with monkeypatch.context() as m:
        m.setattr(sdlc, "_base_land", lambda *_: "local")
        m.setattr(closing, "_push", lambda *_: None)
        assert _release(twin, capsys)[0] == 0
    return twin


@pytest.mark.parametrize("config", [VERSIONS, BUMPED], ids=["plain", "commands"])
def test_the_first_run_proposes_the_release(
    tmp_path, fake, remote, capsys, monkeypatch, config
) -> None:
    """R3: one commit on the base's tip, the message and files a local release makes, pushed alone
    as `sdlc-release`, one pull request with auto-merge by rebase, no base branch moved, no tag
    made, and that said."""
    root = _repo(tmp_path, _config(more=config))
    twin = _twin(root, capsys, monkeypatch)
    base, tags = _git(root, "rev-parse", "main"), _tags(root)
    out = _yes(root, capsys)
    assert out["land"] == "pr" and out["state"] == "proposed", out
    made = _git(remote, "rev-parse", BRANCH)
    assert _refs(remote).splitlines()[:2] == [f"refs/heads/main {base}",
                                              f"refs/heads/{BRANCH} {made}"]  # fmt: skip
    assert _git(root, "rev-parse", "main") == base == _git(remote, "rev-parse", f"{made}^")
    for what in ("--format=%B", "--format=%T"):
        assert _git(remote, "show", "-s", what, made) == _git(twin, "show", "-s", what, "HEAD")
    assert _tags(root) == tags == _tags(remote)
    (one,) = fake()["prs"]
    assert (one["headRefName"], one["baseRefName"]) == (BRANCH, "main")
    assert one["title"] == "Release 0.5.0" and "- 001 A thing (minor) #1" in one["body"]
    assert one["autoMergeRequest"] == {"mergeMethod": "REBASE"}
    assert out["pr"]["url"] == one["url"] and "No tag was made yet" in out["then"]
    assert "undo" not in out or out["undo"] is None
    assert _git(root, "rev-parse", REF) == made == _record(root)["commit"]


def test_the_checkout_is_as_it_was_after_a_proposal(tmp_path, fake, remote, capsys) -> None:
    """R4: the same commit out, nothing tracked changed, and each file the commit adds gone from
    the disk, so the fast-forward that brings it back goes through; what the commands left
    untracked is listed."""
    root = _repo(tmp_path, _config(more=BUMPED))
    head = _git(root, "rev-parse", "HEAD")
    out = _yes(root, capsys)
    assert _git(root, "rev-parse", "HEAD") == head and _git(root, "branch") == "* main"
    assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""
    added = _git(remote, "show", "--diff-filter=A", "--name-only", "--format=", BRANCH)
    assert added.splitlines() == ["CHANGELOG.md", "lock.txt"]
    assert not (root / "CHANGELOG.md").exists() and not (root / "lock.txt").exists()
    assert out["untracked"] == ["left.txt"] and (root / "dist" / "out").exists()
    _merge(tmp_path, remote, fake, BRANCH)
    code, out = _release(root, capsys)
    assert code == 0 and (root / "lock.txt").read_text(encoding="utf-8") == "0.5.0\n", out


@pytest.mark.parametrize("fails", ["after_bump", "prepare", "commit", "moved"])
def test_a_failed_proposal_puts_everything_back(
    tmp_path, fake, remote, capsys, monkeypatch, fails
) -> None:
    """R4: a host command or the commit that fails, or a base branch that moved here while they
    ran, leaves the version files as they were, and nothing pushed or recorded."""
    more = {"after_bump": 'after_bump = "exit 3"\n', "prepare": 'prepare = "exit 3"\n',
            "moved": 'after_bump = "git commit -q --allow-empty -m Theirs"\n'}  # fmt: skip
    root = _repo(tmp_path, _config(more=LOG + more.get(fails, "")))
    before = _refs(remote), (root / "pkg.json").read_text(encoding="utf-8")
    run = closing._git_bytes
    if fails == "commit":

        def failing(main, *args, **kw):
            return (
                run(main, "no-such-command") if args[0] == "commit-tree" else run(main, *args, **kw)
            )

        monkeypatch.setattr(closing, "_git_bytes", failing)
    said = {"moved": "main moved", "commit": "commit failed"}.get(fails, "exited 3")
    out = _refused(root, capsys, said)
    assert "push branch" not in out["done"]
    assert (_refs(remote), (root / "pkg.json").read_text(encoding="utf-8")) == before
    assert _git(root, "status", "--porcelain") == "" and not (root / "CHANGELOG.md").exists()
    assert _record(root) is None and fake()["prs"] == []


@pytest.mark.parametrize("path", ["CHANGELOG.md", "pkg.json"])
def test_a_release_file_nobody_committed_is_never_taken(
    tmp_path, fake, remote, capsys, path
) -> None:
    """R4, R5: a file of the release on the disk alone would leave it for the pull request's
    commit, its only copy, so it is refused first, and is as it was."""
    root = _repo(tmp_path, _config(more=LOG))
    if path == "pkg.json":
        _git(root, "rm", "-q", "--cached", path)
        _git(root, "commit", "-q", "-m", "Untrack it")
        _git(root, "push", "-q", "origin", "main")
    else:
        (root / path).write_text("# Changelog\n\nyears of it\n", encoding="utf-8")
    text = (root / path).read_text(encoding="utf-8")
    for flags in ({"check_only": True}, {}):
        out = _refused(root, capsys, path, "isn't committed", **flags)
    assert out["skipped"] == [] == out["done"], "a run refused first lists no --check step"
    assert (root / path).read_text(encoding="utf-8") == text
    assert _record(root) is None and fake()["prs"] == []


def test_a_stray_file_after_bump_stages_is_never_taken(tmp_path, fake, remote, capsys) -> None:
    """R4: `git add -A` sweeps in a file that was here untracked before the release: nothing is
    proposed, and it stays, untracked. One the command itself made goes in."""
    sweep = 'after_bump = "echo new > lock.txt && git add -A"\n'
    root = _repo(tmp_path, _config(more=LOG + sweep))
    (root / "mine.txt").write_text("my own\n", encoding="utf-8")
    before = _refs(remote)
    out = _refused(root, capsys, "mine.txt", "before the release")
    assert "lock.txt" not in " ".join(out["refusals"])
    assert "CHANGELOG.md" not in " ".join(out["refusals"])
    assert (root / "mine.txt").read_text(encoding="utf-8") == "my own\n"
    assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""
    assert _refs(remote) == before and _record(root) is None
    (root / "mine.txt").unlink()
    assert _release(root, capsys)[0] == 0
    added = _git(remote, "show", "--diff-filter=A", "--name-only", "--format=", BRANCH)
    assert added.splitlines() == ["CHANGELOG.md", "lock.txt"]


@pytest.mark.parametrize("fails", ["after_bump", "prepare", "commit", "stray"])
def test_a_failed_proposal_removes_what_after_bump_created(
    tmp_path, fake, remote, capsys, monkeypatch, fails
) -> None:
    """543 R15: a new file `after_bump` staged goes as the rest is put back, whichever step failed,
    so the rerun isn't refused for it and proposes once the cause is fixed."""
    fixed, mine = tmp_path / "fixed", "mine.txt"
    until = f"test -e {shlex.quote(str(fixed))}"
    bump = "mkdir -p gen && echo new > gen/lock.txt && git add -A"
    more = f'after_bump = "{bump}{f" && {until}" if fails == "after_bump" else ""}"\n'
    more += f'prepare = "{until}"\n' if fails == "prepare" else ""
    root = _repo(tmp_path, _config(more=LOG + more))
    before = _refs(remote)
    said = {"commit": "commit failed", "stray": mine}.get(fails, "exited 1")
    with monkeypatch.context() as m:
        if fails == "commit":
            m.setattr(land_release, "_release_commit", lambda r: ("", "commit failed: no"))
        elif fails == "stray":
            (root / mine).write_text("my own\n", encoding="utf-8")
        out = _refused(root, capsys, said)
    assert not (root / "gen" / "lock.txt").exists()
    assert "gen/lock.txt" not in out["untracked"]
    status = _git(root, "status", "--porcelain")
    assert status == ("?? mine.txt" if fails == "stray" else ""), status
    assert _refs(remote) == before and _record(root) is None
    fixed.touch()
    (root / mine).unlink(missing_ok=True)
    code, out = _release(root, capsys)
    assert code == 0 and out["state"] == "proposed", out
    added = _git(remote, "show", "--diff-filter=A", "--name-only", "--format=", BRANCH)
    assert added.splitlines() == ["CHANGELOG.md", "gen/lock.txt"]


@pytest.mark.parametrize("why", ["untracked", "ignored", "shown"])
def test_a_failed_proposal_keeps_what_may_be_the_person_s(
    tmp_path, fake, remote, capsys, why
) -> None:
    """543 R16: a file here before the release stays, whether git showed it, ignored it and the
    command forced it in, or ignored it until the command's own new `.gitignore`."""
    bump = {"untracked": "git add -A", "ignored": "git add -f conf/my.env",
            "shown": "echo '!my.env' > conf/.gitignore && git add -A"}[why]  # fmt: skip
    root = _repo(tmp_path, _config(more=LOG + f'after_bump = "{bump} && exit 3"\n'))
    if why != "untracked":
        (root / ".gitignore").write_text(".claude/worktrees/\n*.env\n", encoding="utf-8")
        _git(root, "commit", "-q", "-am", "Ignore env files")
        _git(root, "push", "-q", "origin", "main")
    mine = root / "conf" / "my.env"
    mine.parent.mkdir()
    mine.write_text("my own\n", encoding="utf-8")
    _refused(root, capsys, "exited 3")
    assert mine.exists() and mine.read_text(encoding="utf-8") == "my own\n"
    assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""
    assert not (root / "conf" / ".gitignore").exists()


@pytest.mark.parametrize("ignored", [True, False])
@pytest.mark.parametrize("fails", [False, True])
def test_a_name_that_isn_t_utf_8_never_stops_a_proposal(
    tmp_path, fake, remote, capsys, monkeypatch, ignored, fails
) -> None:
    """543 D2: an untracked file whose name isn't UTF-8, ignored or not, is read as the release's
    files stand edited: it goes on, or puts them back when its command fails. The name is added to
    what git lists, as bytes, since not every disk takes one."""
    bump = "echo new > lock.txt && git add lock.txt" + (" && exit 3" if fails else "")
    root = _repo(tmp_path, _config(more=LOG + f'after_bump = "{bump}"\n'))
    run, added = subprocess.run, []

    def listing(args, *rest, **more):
        others = isinstance(args, list) and {"ls-files", "--others"} <= set(args)
        if not others or (ignored and "--exclude-standard" in args):
            return run(args, *rest, **more)
        encoding, errors = more.pop("encoding"), more.pop("errors", None)
        made = run(args, *rest, **more)
        added.append(args)
        made.stdout = (made.stdout + b"caf\xe9.log\0").decode(encoding, errors or "strict")
        made.stderr = made.stderr.decode(encoding, errors or "strict")
        return made

    with monkeypatch.context() as m:
        m.setattr(subprocess, "run", listing)
        code, out = _release(root, capsys)
    assert added and code == (1 if fails else 0), out
    assert ("exited 3" in " ".join(out["refusals"])) is fails and out["untracked"] == []
    assert _git(root, "status", "--porcelain") == "" and not (root / "lock.txt").exists()
    assert (_record(root) is None) is fails


@pytest.mark.parametrize("where", ["disk", "index"])
@pytest.mark.parametrize("step", ["after_bump", "prepare"])
def test_a_tracked_name_that_isn_t_utf_8_round_trips_through_a_proposal(
    tmp_path, fake, remote, capsys, step, where
) -> None:
    """593: a tracked file whose name isn't UTF-8, staged by `after_bump`, is proposed under that
    name; touched by `prepare`, it is put back and refused by name, and nothing is pushed. Held in
    the index alone, it isn't on disk for the commit's `add -f`, which proposes it gone."""
    command = rel.ODD_STEPS[step, where]
    root = _repo(tmp_path, _config(more=LOG + f"{step} = {json.dumps(command)}\n"))
    rel.odd_name(root, where)
    _git(root, "push", "-q", "origin", "main")
    before = _refs(remote)
    code, out = _release(root, capsys)
    if step == "prepare":
        assert code == 1 and f"changed tracked files: {rel.ODD};" in out["refusals"][-1], out
        assert _refs(remote) == before and _record(root) is None
    else:
        assert code == 0 and out["state"] == "proposed" and rel.ODD in out["files"], out
        shown = _git(remote, "show", "--name-only", "--format=", BRANCH)
        assert '"caf\\351.lock"' in shown.splitlines(), shown
        if where == "disk":
            assert rel.odd_text(remote, BRANCH) == f"old\n{out['next']}\n"
    assert _git(root, "diff", "--cached", "--name-only", "HEAD") == ""
    if where == "disk":
        assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""


def test_a_file_named_as_a_glob_is_proposed_alone(tmp_path, fake, remote, capsys) -> None:
    """617: `after_bump` changes a tracked file named `*`: the commit's forced `add` in its own
    index takes that file alone, never the ignored file beside it."""
    bump = f"after_bump = {json.dumps(f'echo {{version}} >> {rel.GLOB_SH}')}\n"
    root = _repo(tmp_path, _config(more=VERSIONS + bump))
    (root / "*").write_text("old\n", encoding="utf-8")
    (root / ".gitignore").write_text("secret.env\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a glob name")
    _git(root, "push", "-q", "origin", "main")
    (root / "secret.env").write_text("TOKEN=1\n", encoding="utf-8")
    code, out = _release(root, capsys)
    assert code == 0 and out["state"] == "proposed", out
    shown = _git(remote, "show", "--name-only", "--format=", BRANCH).splitlines()
    assert sorted(shown) == ["*", "pkg.json"], shown
    assert (root / "secret.env").exists()


def test_a_stray_named_with_bytes_that_aren_t_utf_8_is_never_taken(
    tmp_path, fake, remote, capsys
) -> None:
    """593: R4's stray, named with bytes that aren't UTF-8: read before the release and again from
    what `git add -A` staged, the two names match, so it is refused, never proposed. Skipped where
    the filesystem refuses the name."""
    sweep = 'after_bump = "echo new > lock.txt && git add -A"\n'
    root = _repo(tmp_path, _config(more=LOG + sweep))
    try:
        (root / rel.ODD).write_text("my own\n", encoding="utf-8")
    except OSError as e:
        pytest.skip(f"this filesystem refuses a name that isn't UTF-8: {e}")
    before = _refs(remote)
    out = _refused(root, capsys, rel.ODD, "before the release")
    assert (root / rel.ODD).read_text(encoding="utf-8") == "my own\n"
    assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""
    assert _refs(remote) == before and _record(root) is None and out["done"]


def _set_config(root: Path, text: str) -> None:
    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    _git(root, "commit", "-q", "-am", "Another setting")
    _git(root, "push", "-q", "origin", "main")


def _no_tracker(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
    _set_config(root, _config().replace('"github"', '"command"\ncommand = "true"'))


def _signed_out(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
    monkeypatch.setattr(sdlc, "archive_unavailable", lambda *_: "gh isn't here")


def _no_rebase(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
    fake.set(allows={"rebaseMergeAllowed": False})


def _unread(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
    monkeypatch.setenv("FAKE_GH_FAIL_PR", "settings")


def _ahead(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
    _git(root, "commit", "-q", "--allow-empty", "-m", "File 2026-12-01-1")


def _behind(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
    pr._push_theirs(pr._teammate(tmp_path, pr._bare(tmp_path)), "main", {"a.txt": "x"}, "Theirs")


def _taken(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
    clone = pr._teammate(tmp_path, pr._bare(tmp_path))
    _git(clone, "push", "-q", "origin", f"origin/main:refs/heads/{BRANCH}")
    pr._push_theirs(clone, BRANCH, {"a.txt": "x"}, "Their own work")


UNREADY = {
    "tracker": (_no_tracker, ["'command'", "opens pull requests"]),
    "here": (_signed_out, ["gh isn't here"]),
    "rebase": (_no_rebase, ["Allow rebase merging"]),
    "unread": (_unread, ["couldn't read how origin merges"]),
    "ahead": (_ahead, ["File 2026-12-01-1", "/sdlc:publish"]),
    "behind": (_behind, ["git pull --ff-only origin main"]),
    "taken": (_taken, ["Their own work", "never overwrites", "git push --force-with-lease"]),
}


@pytest.mark.parametrize("case", UNREADY)
def test_a_release_that_can_t_be_proposed_is_refused_first(
    tmp_path, fake, remote, capsys, monkeypatch, case
) -> None:
    """R5: each refusal says its way on, before a file is written, a command run or anything
    pushed, and `--check` says it too."""
    root = _repo(tmp_path, _config(more=VERSIONS + 'after_bump = "touch ran"\n'))
    spoil, said = UNREADY[case]
    spoil(root, tmp_path, fake, monkeypatch)
    before = rel._state(root), _refs(remote)
    for flags in ({"check_only": True}, {}):
        out = _refused(root, capsys, *(s for s in said if flags == {} or s != "Their own work"),
                       **flags)  # fmt: skip
        assert out["done"] == [] and "question" not in out
    assert (rel._state(root), _refs(remote)) == before
    assert not (root / "ran").exists() and _record(root) is None and fake()["prs"] == []


def test_the_leased_push_reaches_the_release_branch_and_no_other(tmp_path) -> None:
    """R6: `sdlc-release` beside a change's own branch, never the base's or another name's, and
    never over a commit the lease doesn't name."""
    root = pr._repo(tmp_path)
    bare = pr._bare(tmp_path)
    head = _git(root, "rev-parse", "main")
    push = closing._push_change
    _git(root, "commit", "-q", "--allow-empty", "-m", "next")
    new = _git(root, "rev-parse", "main")
    for name in ("main", "release", "sdlc-release-2", "x/sdlc-release", "HEAD"):
        assert push(root, "origin", name, new, None, "main") is not None
    assert push(root, "origin", BRANCH, new, None, BRANCH) is not None
    assert _refs(bare) == f"refs/heads/main {head}"
    assert push(root, "origin", BRANCH, head, None, "main") is None
    assert push(root, "origin", BRANCH, new, None, "main") is not None
    assert push(root, "origin", BRANCH, new, new, "main") is not None
    assert push(root, "origin", BRANCH, "", new, "main") is not None
    assert _git(bare, "rev-parse", BRANCH) == head
    assert push(root, "origin", BRANCH, new, head, "main") is None
    assert push(root, "origin", BRANCH, "", new, "main") is None
    assert _refs(bare) == f"refs/heads/main {head}"


class Stopped(Exception):
    """A release killed part way."""


def _killed(monkeypatch, where, name: str, before: bool, when=lambda *a, **k: True):
    """Patch `where.name` to end the run at its first call `when` allows, before or after it."""
    whole = getattr(where, name)

    def killed(*args, **more):
        if not when(*args, **more):
            return whole(*args, **more)
        if not before:
            whole(*args, **more)
        raise Stopped

    monkeypatch.setattr(where, name, killed)


SAVES = {"record": "commit", "pushed": "pushed", "number": "number"}


@pytest.mark.parametrize("before", [True, False])
@pytest.mark.parametrize("stop", ["record", "push", "pushed", "pull request", "number"])
def test_a_proposal_stopped_anywhere_is_proposed_once(
    tmp_path, fake, remote, capsys, monkeypatch, stop, before
) -> None:
    """R7: killed before or after the record, the push or the pull request, a rerun leaves one pull
    request, one release commit and no tag; and a commit already recorded is the one that goes,
    its host commands never run again."""
    root = _repo(tmp_path, _config(more=VERSIONS + 'after_bump = "echo x >> ran"\n'))
    with monkeypatch.context() as m:
        if stop in SAVES:
            key = SAVES[stop]
            _killed(m, land_release, "_save_release", before,
                    lambda r, **more: more.get(key) is not None)  # fmt: skip
        else:
            where, name = {"push": (closing, "_push_change"),
                           "pull request": (land_release, "_tell_release")}[stop]  # fmt: skip
            _killed(m, where, name, before)
        with pytest.raises(Stopped):
            _release(root, capsys)
    made = (_record(root) or {}).get("commit")
    ran = (root / "ran").read_text(encoding="utf-8")
    code, out = _release(root, capsys)
    assert code == 0 and out["state"] == "proposed", out
    assert len(fake()["prs"]) == 1 and "v0.5.0" not in _tags(root)
    entry = _record(root)
    assert entry["number"] == fake()["prs"][0]["number"]
    assert entry["commit"] == entry["pushed"] == _git(remote, "rev-parse", BRANCH)
    assert pr._line(remote, BRANCH).count("Release 0.5.0") == 1
    if made:
        assert entry["commit"] == made
        assert (root / "ran").read_text(encoding="utf-8") == ran


@pytest.mark.parametrize("what", ["push", "list", "create"])
def test_a_push_or_a_call_that_fails_loses_nothing(
    tmp_path, fake, remote, capsys, monkeypatch, what
) -> None:
    """R7: exit 1 with why, and a rerun once it works finishes the proposal."""
    root = _repo(tmp_path)
    hook = remote / "hooks" / "pre-receive"
    with monkeypatch.context() as m:
        if what == "push":
            hook.write_text("#!/bin/sh\necho no thanks >&2\nexit 1\n", encoding="utf-8")
            hook.chmod(0o755)
        else:
            m.setenv("FAKE_GH_FAIL_PR", what)
        _refused(root, capsys, "Nothing is lost", "no thanks" if what == "push" else "boom")
    hook.unlink(missing_ok=True)
    code, out = _release(root, capsys)
    assert code == 0 and out["state"] == "proposed" and len(fake()["prs"]) == 1, out


# ---------------------------------------------------------------- waiting


def test_an_open_pull_request_waits(tmp_path, fake, remote, capsys) -> None:
    """R8: exit 0, with how it stands said, and no commit, tag or push."""
    root = _repo(tmp_path)
    _yes(root, capsys)
    (one,) = fake()["prs"]
    fake.pr(one["number"], latestReviews=[{"state": "APPROVED"}],
            statusCheckRollup=[{"state": "FAILURE"}])  # fmt: skip
    before = _refs(root), _refs(remote)
    for flags in ({"check_only": True}, {}):
        code, out = _release(root, capsys, **flags)
        assert code == 0 and out["state"] == "proposed" and not out["refusals"], out
        said = out["pr"]
        assert (said["url"], said["approvals"], said["checks"], said["auto_merge"]) == (
            one["url"], 1, "failing", True,
        )  # fmt: skip
        assert (_refs(root), _refs(remote)) == before and out["done"] == []
    assert _record(root)["seen"]["checks"] == "failing"


def test_a_pull_request_that_can_t_be_read_changes_nothing(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R8: never taken for merged or closed."""
    root = _repo(tmp_path)
    _yes(root, capsys)
    before = _refs(root), _refs(remote), _record(root)
    monkeypatch.setenv("FAKE_GH_FAIL_PR", "view")
    for flags in ({"check_only": True}, {}):
        _refused(root, capsys, "couldn't read pull request", "boom", **flags)
    assert (_refs(root), _refs(remote), _record(root)) == before


def test_a_commit_pushed_over_the_release_is_never_overwritten(
    tmp_path, fake, remote, capsys
) -> None:
    """R5, R8: a teammate's commit on the release branch stops a waiting release and a remade one,
    and is listed."""
    root = _repo(tmp_path)
    _yes(root, capsys)
    theirs = pr._push_theirs(pr._teammate(tmp_path, remote), BRANCH, {"a.txt": "x"}, "A fixup")
    _refused(root, capsys, "A fixup", "never overwrites")
    _register(root)
    _refused(root, capsys, "A fixup", "never overwrites")
    assert _git(remote, "rev-parse", BRANCH) == theirs


# ---------------------------------------------------------------- the base moved, or the plan


def test_a_moved_base_with_the_same_plan_is_remade_unasked(tmp_path, fake, remote, capsys) -> None:
    """R9: the commit made again on the new base, pushed with its lease, the same pull request, and
    no question."""
    root = _repo(tmp_path)
    _yes(root, capsys)
    first = _record(root)
    _register(root)
    assert _check(root, capsys)["asks"] is False
    code, out = _release(root, capsys)
    assert code == 0 and out["state"] == "proposed" and "push branch" in out["done"], out
    entry = _record(root)
    assert entry["number"] == first["number"] and len(fake()["prs"]) == 1
    assert entry["commit"] != first["commit"]
    assert _git(remote, "rev-parse", f"{BRANCH}^") == _git(root, "rev-parse", "main")
    assert pr._line(remote, BRANCH).count("Release 0.5.0") == 1


def test_another_plan_is_asked_again(tmp_path, fake, remote, capsys) -> None:
    """R9: a change landed since, or another version named: `--check` asks, and a run without that
    question's key, or with an older one's, is refused with nothing pushed."""
    root = _repo(tmp_path)
    old = _check(root, capsys)["approves"]
    _yes(root, capsys)
    _land(root, "002-more", "patch", "More")
    for flags in ({}, {"version": "1.0.0"}):
        shown = _check(root, capsys, **flags)
        assert shown["state"] == "stale" and shown["asks"] is True, shown
        before = _refs(root), _refs(remote), _record(root)["commit"]
        for given in ({}, {"approved": old}):
            _refused(root, capsys, "/sdlc:release", **flags, **given)
        assert (_refs(root), _refs(remote), _record(root)["commit"]) == before
        code, out = _release(root, capsys, approved=shown["approves"], **flags)
        assert code == 0 and out["state"] == "proposed", out
        assert len(fake()["prs"]) == 1
        assert fake()["prs"][0]["title"] == f"Release {out['next']}"
        assert "002 More" in fake()["prs"][0]["body"]
    assert out["next"] == "1.0.0"


def test_a_bare_run_keeps_the_flags_it_was_proposed_with(tmp_path, fake, remote, capsys) -> None:
    """R9: `--version` stays the release's own until another is named."""
    root = _repo(tmp_path)
    _yes(root, capsys, version="1.0.0")
    shown = _check(root, capsys)
    assert (shown["state"], shown["asks"], shown["next"]) == ("proposed", False, "1.0.0")
    _register(root)
    code, out = _release(root, capsys)
    assert code == 0 and out["next"] == "1.0.0" and out["state"] == "proposed", out
    assert pr._line(remote, BRANCH)[0] == "Release 1.0.0"


def test_a_bare_run_keeps_the_unit_it_was_proposed_with(tmp_path, fake, remote, capsys) -> None:
    """R9: `--unit` too."""
    root = _units(tmp_path)
    _yes(root, capsys, unit="writer")
    assert _check(root, capsys)["asks"] is False
    _register(root)
    assert _release(root, capsys)[0] == 0
    assert pr._line(remote, BRANCH)[0] == "Release writer 0.4.3"


def test_another_unit_is_asked_again(tmp_path, fake, remote, capsys) -> None:
    """R9: `--unit` naming another release while one waits is another plan: asked, refused without
    that question's key, and after it the same pull request proposes that unit."""
    root = _units(tmp_path)
    _yes(root, capsys, unit="writer")
    shown = _check(root, capsys, unit="reader")
    assert shown["state"] == "stale" and shown["asks"] is True, shown
    assert "Release reader 0.5.0 again, in place of the Release writer 0.4.3" in shown["question"]
    before = _refs(root), _refs(remote), _record(root)["commit"]
    _refused(root, capsys, "/sdlc:release", unit="reader")
    assert (_refs(root), _refs(remote), _record(root)["commit"]) == before
    code, out = _release(root, capsys, unit="reader", approved=shown["approves"])
    assert code == 0 and out["state"] == "proposed", out
    (one,) = fake()["prs"]
    assert one["title"] == "Release reader 0.5.0" == pr._line(remote, BRANCH)[0]


def test_another_base_branch_is_asked_again(tmp_path, fake, remote, capsys) -> None:
    """R9: the question names the branch the pull request goes into, so with `git.base` changed the
    same plan is asked again, and nothing is pushed without that yes."""
    root = _repo(tmp_path)
    old = _yes(root, capsys)["next"]
    _git(root, "checkout", "-q", "-b", "next")
    text = _config().replace("[git]\n", '[git]\nbase = "next"\n')
    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    _git(root, "commit", "-q", "-am", "Another base")
    _git(root, "push", "-q", "origin", "next")
    shown = _check(root, capsys)
    assert shown["next"] == old and shown["asks"] is True, shown
    assert "into next" in shown["question"]
    pushed = _git(remote, "rev-parse", BRANCH)
    _refused(root, capsys, "/sdlc:release")
    assert _git(remote, "rev-parse", BRANCH) == pushed
    assert fake()["prs"][0]["baseRefName"] == "main"


# ---------------------------------------------------------------- finishing


def _finished(root: Path, remote: Path, sha: str, out: dict, tag: str = "v0.5.0") -> None:
    """R10: the tag on `sha`, here and on the remote, on the remote base's own line, the base here
    at the remote's, and nothing of the release left."""
    assert _tags(root)[tag] == sha == _tags(remote)[tag], out
    assert sha in _git(remote, "rev-list", "--first-parent", "main").splitlines()
    assert _git(root, "rev-parse", "main") == _git(remote, "rev-parse", "main")
    assert BRANCH not in _git(remote, "branch") and _record(root) is None
    assert REF not in _refs(root) and _git(root, "status", "--porcelain") == ""


@pytest.mark.parametrize("moved", ["unmoved", "after", "fast-forward"])
def test_a_merged_release_is_tagged(tmp_path, fake, remote, capsys, moved) -> None:
    """R10: the merged commit gets the tag with the approved notes, wherever the base went after."""
    root = _repo(tmp_path)
    notes = _yes(root, capsys)["notes"]
    if moved == "fast-forward":
        sha = _record(root)["commit"]
        _git(remote, "update-ref", "refs/heads/main", sha)
        fake.pr(fake()["prs"][0]["number"], state="MERGED", headRefOid=sha,
                mergeCommit={"oid": sha})  # fmt: skip
    else:
        sha = _merge(tmp_path, remote, fake, BRANCH)
    if moved == "after":
        _theirs(tmp_path, remote, "002-later")
    assert _check(root, capsys)["asks"] is False
    code, out = _release(root, capsys)
    assert code == 0 and out["state"] == "merged" and not out["refusals"], out
    _finished(root, remote, sha, out)
    assert _git(root, "tag", "-l", "--format=%(contents)", "v0.5.0") == f"v0.5.0\n\n{notes}"
    left = [c["name"] for c in sdlc.unreleased(root, sdlc.load_config(root)[0])["changes"]]
    assert left == (["002-later"] if moved == "after" else [])


def test_a_tag_push_git_push_doesn_t_name_stays_here(tmp_path, fake, remote, capsys) -> None:
    """R10: the tag is pushed only when `git.push` names release."""
    root = _repo(tmp_path, _config().replace("[git]\n", '[git]\npush = ["close"]\n'))
    assert "/sdlc:publish" in _check(root, capsys)["question"]
    _yes(root, capsys)
    sha = _merge(tmp_path, remote, fake, BRANCH)
    code, out = _release(root, capsys)
    assert code == 0 and _tags(root)["v0.5.0"] == sha and "v0.5.0" not in _tags(remote), out
    assert _record(root) is None and BRANCH not in _git(remote, "branch")


def _other_head(tmp_path: Path, remote: Path) -> None:
    clone = pr._teammate(tmp_path, remote, "other")
    _git(clone, "checkout", "-q", "-B", "work", f"origin/{BRANCH}")
    (clone / "a.txt").write_text("theirs\n", encoding="utf-8")
    _git(clone, "add", "-A")
    _git(clone, "commit", "-q", "--amend", "--no-edit")
    _git(clone, "push", "-q", "--force", "origin", f"work:{BRANCH}")


@pytest.mark.parametrize(
    "how, said",
    [
        ("squash", "squashed"),
        ("merge", "merge commit"),
        ("head", "isn't the commit release pushed"),
    ],
)
def test_a_merge_in_another_shape_is_refused(tmp_path, fake, remote, capsys, how, said) -> None:
    """R11: which one it was, nothing tagged, no branch moved here, and the exact command that tags
    the merged commit with the release's notes."""
    root = _repo(tmp_path)
    notes = _yes(root, capsys)["notes"]
    if how == "head":
        _other_head(tmp_path, remote)
    sha = _merge(tmp_path, remote, fake, BRANCH, "rebase" if how == "head" else how)
    heads, tags = _git(root, "for-each-ref", "refs/heads"), _tags(root)
    out = _refused(root, capsys, said, "Nothing was tagged")
    command = shlex.join(["git", "tag", "-a", "v0.5.0", "-m", "v0.5.0", "-m", notes, sha])
    assert command in " ".join(out["refusals"])
    assert (_git(root, "for-each-ref", "refs/heads"), _tags(root)) == (heads, tags)
    _refused(root, capsys, said, check_only=True)
    assert _record(root) is not None


def test_a_merge_that_holds_other_files_is_refused(tmp_path, fake, remote, capsys) -> None:
    """R11: one commit, one parent, the release's subject and the head it pushed, and still not what
    was proposed: its files are compared too."""
    root = _repo(tmp_path)
    _yes(root, capsys)
    _merge(tmp_path, remote, fake, BRANCH)
    clone = tmp_path / "github"
    (clone / "slipped-in.txt").write_text("x\n", encoding="utf-8")
    _git(clone, "add", "-A")
    _git(clone, "commit", "-q", "--amend", "--no-edit")
    _git(clone, "push", "-q", "--force", "origin", "main")
    sha = _git(clone, "rev-parse", "main")
    fake.pr(fake()["prs"][0]["number"], mergeCommit={"oid": sha})
    base, tags = _git(root, "rev-parse", "main"), _tags(root)
    _refused(root, capsys, "doesn't hold the files", "Nothing was tagged", f" {sha}")
    assert (_git(root, "rev-parse", "main"), _tags(root)) == (base, tags) and _record(root)


@pytest.mark.parametrize("where", ["here", "unfetched", "side"])
def test_no_tag_names_a_commit_the_base_doesn_t_hold(tmp_path, fake, remote, capsys, where) -> None:
    """The spec's *Always*, R10: whatever GitHub says it merged, a commit the remote's base branch
    doesn't hold on its own line is never tagged: put back after it was fetched here, put back
    before, or there only as a merge's second parent."""
    root = _repo(tmp_path)
    _yes(root, capsys)
    sha, base = _merge(tmp_path, remote, fake, BRANCH), _record(root)["base"]
    if where != "unfetched":
        _git(root, "fetch", "-q", "origin")
    _git(remote, "update-ref", "refs/heads/main", base)
    if where == "side":
        clone = tmp_path / "github"
        _git(clone, "checkout", "-q", "-B", "main", base)
        _git(clone, "merge", "-q", "--no-ff", "-m", "Merge theirs", sha)
        _git(clone, "push", "-q", "origin", "main")
    tags = _tags(root), _tags(remote)
    said = "doesn't hold" if where == "unfetched" else "isn't on main's own line"
    out = _refused(root, capsys, sha[:10], said)
    assert not out["done"] and (_tags(root), _tags(remote)) == tags
    assert _git(root, "rev-parse", "main") == base and _record(root)["base"] == base


def test_a_squash_the_person_tagged_is_finished(tmp_path, fake, remote, capsys) -> None:
    """R11: once every tag of the release names the merged commit, the next run does the rest; a
    tag on another commit is refused."""
    root = _repo(tmp_path)
    _yes(root, capsys)
    sha = _merge(tmp_path, remote, fake, BRANCH, "squash")
    said = " ".join(_refused(root, capsys, "squashed")["refusals"])
    _git(root, "tag", "-a", "v0.5.0", "-m", "mine", "main")
    _refused(root, capsys, "v0.5.0", "another commit")
    _git(root, "tag", "-d", "v0.5.0")
    command = said[said.index("git tag -a") : said.index(sha) + len(sha)]
    subprocess.run(["sh", "-c", command], cwd=root, check=True)
    code, out = _release(root, capsys)
    assert code == 0, out
    _finished(root, remote, sha, out)


def test_a_change_that_landed_late_is_never_lost(tmp_path, fake, remote, capsys) -> None:
    """R12: landed after the proposal and before the merge: the finishing run tags nothing, the next
    `--check` names it with its impact, says what the changelog lacks and that the impact is
    higher than the bump, and after a yes the tag lists it."""
    root = _repo(tmp_path)
    _git(root, "tag", "-f", "-a", "v0.4.2", "-m", "v0.4.2", "main")
    _land(root, "002-small", "patch", "Small")
    assert _yes(root, capsys)["next"] == "0.4.3"
    _theirs(tmp_path, remote, "minor:003-late", "none:004-tests")
    sha = _merge(tmp_path, remote, fake, BRANCH)
    main = _git(root, "rev-parse", "main")
    _refused(root, capsys, "003-late (minor)", "004-tests (none)", "Nothing was tagged")
    assert "v0.4.3" not in _tags(root) and _git(root, "rev-parse", "main") == main
    shown = _check(root, capsys)
    assert shown["asks"] is True and shown["state"] == "merged"
    for said in ("003-late (minor)", "004-tests (none)", "changelog", "higher than"):
        assert said in shown["question"], shown["question"]
    _refused(root, capsys, "003-late", approved="0123456789abcdef")
    code, out = _release(root, capsys, approved=shown["approves"])
    assert code == 0, out
    _finished(root, remote, sha, out, "v0.4.3")
    told = _git(root, "tag", "-l", "--format=%(contents)", "v0.4.3")
    assert [line[:5] for line in told.splitlines()[2:]] == ["- 002", "- 003", "- 004"]
    assert sdlc.unreleased(root, sdlc.load_config(root)[0])["changes"] == []


def test_a_late_change_no_higher_than_the_bump_says_nothing_of_it(
    tmp_path, fake, remote, capsys
) -> None:
    """R12: a `breaking` change counts as a `minor`, so it isn't over a minor's bump."""
    root = _repo(tmp_path)
    _yes(root, capsys)
    _theirs(tmp_path, remote, "breaking:002-late")
    _merge(tmp_path, remote, fake, BRANCH)
    _refused(root, capsys, "002-late (breaking)")
    assert "higher than" not in _check(root, capsys)["question"]


@pytest.mark.parametrize("headed", [True, False])
def test_a_late_breaking_change_joins_the_breaking_ones(
    tmp_path, fake, remote, capsys, headed
) -> None:
    """546 R11, R12: a `breaking` change that landed late is under the one `**Breaking changes**`
    line in the tag's notes, whether or not the approved ones had it; any other comes last. The
    pull request's body carries the heading the approved notes had."""
    root = _repo(tmp_path)
    if headed:
        _land(root, "002-first", "breaking", "First")
    _yes(root, capsys)
    assert ("**Breaking changes**" in _open(fake)[0]["body"]) is headed
    _theirs(tmp_path, remote, "patch:003-small", "breaking:004-gone")
    _merge(tmp_path, remote, fake, BRANCH)
    shown = _check(root, capsys)
    _refused(root, capsys, "004-gone (breaking)")
    shown = _check(root, capsys)
    code, out = _release(root, capsys, approved=shown["approves"])
    assert code == 0, out
    told = _git(root, "tag", "-l", "--format=%(contents)", "v0.5.0").strip().splitlines()[2:]
    assert [line[:20] for line in told if line] == [
        "**Breaking changes**", *(["- 002 First (breakin"] if headed else []),
        "- 004 gone (breaking", "**Other changes**", "- 001 A thing (minor", "- 003 small (patch) ",
    ], told  # fmt: skip


@pytest.mark.portable
def test_a_late_change_after_breaking_ones_alone_gets_its_own_heading() -> None:
    """546 R12: notes with no other change gain the second heading; late notes with nothing
    breaking anywhere stay the plain list."""
    late = [{"impact": "patch", "note": "- 003 Small (patch)"}]
    alone = "**Breaking changes**\n\n- 002 Gone (breaking)"
    assert sdlc.late_notes(alone, late) == f"{alone}\n\n**Other changes**\n\n- 003 Small (patch)"
    assert sdlc.late_notes("- 001 A (minor)", late) == "- 001 A (minor)\n- 003 Small (patch)"
    assert sdlc.late_notes(alone, []) == alone


def test_the_next_major_release_is_shown_and_no_part_of_the_yes(
    tmp_path, fake, remote, capsys
) -> None:
    """546 R13: a release through a pull request shows the direction doc's text too, and the key a
    yes gives is the same whatever it says."""
    root = _repo(tmp_path)
    before = _check(root, capsys)
    assert before["next_major"] is None
    doc = root / ".sdlc" / "DIRECTION.md"
    doc.write_text("# Direction\n\n## Next major release\n\nShared drafts.\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Retrospective 2026-12-01")
    _git(root, "push", "-q", "origin", "main")
    after = _check(root, capsys)
    assert after["next_major"] == {"path": ".sdlc/DIRECTION.md", "text": "Shared drafts."}
    assert (after["approves"], after["next"]) == (before["approves"], before["next"])


def test_a_late_change_to_another_unit_asks_nothing(tmp_path, fake, remote, capsys) -> None:
    """R12: a release of one unit leaves out a change that touches only another's paths."""
    root = _units(tmp_path)
    _yes(root, capsys, unit="writer")
    clone = pr._teammate(tmp_path, remote)
    _touching(clone, "003-read", "reader/more.txt", "minor")
    _git(clone, "push", "-q", "origin", "main")
    sha = _merge(tmp_path, remote, fake, BRANCH)
    assert _check(root, capsys)["asks"] is False
    code, out = _release(root, capsys)
    assert code == 0, out
    _finished(root, remote, sha, out, "writer/v0.4.3")
    assert "003" not in _git(root, "tag", "-l", "--format=%(contents)", "writer/v0.4.3")


PREPARES = (
    VERSIONS + 'after_bump = "echo x >> ran"\nprepare = "echo y >> ran; echo pkg-{version}"\n'
)


@pytest.mark.parametrize("moved", [False, True])
def test_the_finishing_run_runs_no_host_command(tmp_path, fake, remote, capsys, moved) -> None:
    """R13: `prepare`'s output from the proposal is noted on the tag only when the merged commit
    holds the files it was built from; otherwise the report says so and publish shows none."""
    root = _repo(tmp_path, _config(more=PREPARES))
    _yes(root, capsys)
    ran = (root / "ran").read_text(encoding="utf-8")
    if moved:
        pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"a.txt": "x"}, "Theirs")
    _merge(tmp_path, remote, fake, BRANCH)
    code, out = _release(root, capsys)
    assert code == 0 and (root / "ran").read_text(encoding="utf-8") == ran, out
    assert ("prepared_stale" in out) is moved
    capsys.readouterr()
    assert sdlc.cmd_publish(root, True) == 0
    prepared = json.loads(capsys.readouterr().out)["prepared"]
    assert prepared == (None if moved else "pkg-0.5.0")


def test_a_refused_tag_push_never_fails_the_release(tmp_path, fake, remote, capsys) -> None:
    """R14: `push_failed`, with the tag here and the record gone, for publish to push."""
    root = _repo(tmp_path)
    _yes(root, capsys)
    sha = _merge(tmp_path, remote, fake, BRANCH)
    hook = remote / "hooks" / "update"
    hook.write_text('#!/bin/sh\ncase "$1" in refs/tags/*) exit 1;; esac\n', encoding="utf-8")
    hook.chmod(0o755)
    code, out = _release(root, capsys)
    assert code == 0 and "/sdlc:publish" in out["push_failed"], out
    assert _tags(root)["v0.5.0"] == sha and "v0.5.0" not in _tags(remote)
    assert _record(root) is None and BRANCH not in _git(remote, "branch")


@pytest.mark.parametrize("why", ["refused", "theirs", "gone"])
def test_a_branch_that_can_t_be_deleted_is_left(tmp_path, fake, remote, capsys, why) -> None:
    """R14: a refused deletion, or a commit release didn't push, is `branch_left` and nothing more;
    a branch GitHub deleted already is no news."""
    root = _repo(tmp_path)
    _yes(root, capsys)
    sha = _merge(tmp_path, remote, fake, BRANCH)
    if why == "refused":
        _git(remote, "config", "receive.denyDeletes", "true")
    elif why == "theirs":
        pr._push_theirs(pr._teammate(tmp_path, remote), BRANCH, {"a.txt": "x"}, "Late fixup")
    else:
        _git(remote, "branch", "-D", BRANCH)
    code, out = _release(root, capsys)
    assert code == 0 and _tags(remote)["v0.5.0"] == sha and _record(root) is None, out
    assert ("branch_left" in out) is (why != "gone")
    assert (BRANCH in _git(remote, "branch")) is (why != "gone")


STOPS = {
    "approved": (closing, "_move_base"),
    "tag": (sdlc, "_make_tag"),
    "tag push": (closing, "_push"),
    "branch": (closing, "_push_change"),
    "forget": (land_release, "_forget_release"),
}


@pytest.mark.parametrize("before", [True, False])
@pytest.mark.parametrize("stop", STOPS)
def test_a_finish_stopped_anywhere_is_finished_once(
    tmp_path, fake, remote, capsys, monkeypatch, stop, before
) -> None:
    """R7: killed before or after each write of the finish, a rerun leaves one release commit on the
    base and each unit's tag on it."""
    root = _units(tmp_path)
    _yes(root, capsys)
    sha = _merge(tmp_path, remote, fake, BRANCH)
    with monkeypatch.context() as m:
        _killed(m, *STOPS[stop], before)
        with pytest.raises(Stopped):
            _release(root, capsys)
    code, out = _release(root, capsys)
    if stop == "forget" and not before:
        assert code == 1 and _record(root) is None, "nothing is left to release"
    else:
        assert code == 0, out
    for tag in ("reader/v0.5.0", "writer/v0.4.3"):
        _finished(root, remote, sha, out, tag)
    assert len([t for t in _tags(root) if not t.endswith("0.4.2")]) == 2
    line = pr._line(remote, "main")
    assert line.count("Release reader 0.5.0, writer 0.4.3") == 1


def test_a_remake_that_never_went_still_finishes_what_merged(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R7, R12: GitHub merged the first commit while its replacement waited to be pushed: the tag is
    the merged one's, with the change its replacement was made for told as late."""
    root = _repo(tmp_path)
    _yes(root, capsys)
    _land(root, "002-more", "minor", "More")
    shown = _check(root, capsys, version="1.0.0")
    with monkeypatch.context() as m:
        _killed(m, closing, "_push_change", True)
        with pytest.raises(Stopped):
            _release(root, capsys, version="1.0.0", approved=shown["approves"])
    sha = _merge(tmp_path, remote, fake, BRANCH)
    _refused(root, capsys, "002-more (minor)", "Release 0.5.0")
    out = _yes(root, capsys)
    _finished(root, remote, sha, out)
    assert "v1.0.0" not in _tags(root)


# ---------------------------------------------------------------- closed unmerged


def _shut(fake) -> int:
    n = fake()["prs"][-1]["number"]
    fake.pr(n, state="CLOSED")
    return n


@pytest.mark.parametrize("moved", [False, True])
def test_a_closed_pull_request_is_proposed_afresh_on_a_yes(
    tmp_path, fake, remote, capsys, moved
) -> None:
    """R15: `--check` says it was closed and asks, and a yes opens a new pull request."""
    root = _repo(tmp_path)
    _yes(root, capsys)
    n = _shut(fake)
    if moved:
        _register(root)
    shown = _check(root, capsys)
    assert shown["state"] == "closed" and shown["asks"] is True
    assert shown["question"].startswith(f"#{n} was closed without merging. Release 0.5.0 afresh")
    out = _yes(root, capsys)
    (one,) = _open(fake)
    assert out["pr"]["number"] == one["number"] != n and _record(root)["number"] == one["number"]
    sha = _merge(tmp_path, remote, fake, BRANCH)
    _finished(root, remote, sha, _release(root, capsys)[1])


def test_a_closed_pull_request_reopened_is_waited_on_again(tmp_path, fake, remote, capsys) -> None:
    """R15: reopened before anything else, the release is in flight as it was."""
    root = _repo(tmp_path)
    _yes(root, capsys)
    n = _shut(fake)
    assert _check(root, capsys)["state"] == "closed"
    fake.pr(n, state="OPEN")
    for flags in ({"check_only": True}, {}):
        code, out = _release(root, capsys, **flags)
        assert code == 0 and out["state"] == "proposed" and out["pr"]["number"] == n, out


def _closed(tmp_path: Path, capsys, fake, config: str | None = None) -> tuple[Path, str, int]:
    """A release proposed, closed without merging, and the key back at `local`: the repo, the
    commit left on the remote's branch and the pull request's number."""
    root = _repo(tmp_path)
    _yes(root, capsys)
    left, n = _record(root)["commit"], _shut(fake)
    _set_config(root, config or _config("local"))
    return root, left, n


def _branch(remote: Path) -> str | None:
    """The commit the release's branch is at on the remote."""
    refs = dict(ref.split() for ref in _refs(remote).splitlines())
    return refs.get(f"refs/heads/{BRANCH}")


def _removed_by_its_command(root: Path, remote: Path, said: str) -> None:
    """The one command `branch_left` prints takes the branch off the remote."""
    commands = re.findall(r"`(git push [^`]+)`", said)
    assert len(commands) == 1 and _branch(remote) is not None, said
    subprocess.run(shlex.split(commands[0]), cwd=root, check=True, capture_output=True)
    assert _branch(remote) is None


def _made_here(root: Path) -> None:
    """The local release is made, and nothing says one is in flight."""
    assert _tags(root)["v0.5.0"] == _git(root, "rev-parse", "main")
    assert _record(root) is None and sdlc.release_proposal(root) is None


def test_a_closed_one_with_the_key_at_local_is_released_here(
    tmp_path, fake, remote, capsys
) -> None:
    """R15: the next release is a local one, and the record goes once it is made, never before. 543
    R3, R9: with no yes for the branch it left, that stays, and the ref that knows its commit."""
    root, left, _ = _closed(tmp_path, capsys, fake)
    code, out = _release(root, capsys, check_only=True)
    assert code == 0 and not NEW_KEYS & set(out) and _record(root) is not None, out
    code, out = _release(root, capsys)
    assert code == 0 and "commit" in out["done"], out
    _made_here(root)
    assert _branch(remote) == left == _git(root, "rev-parse", REF)


def test_a_closed_one_s_branch_is_deleted_on_the_yes_that_named_it(
    tmp_path, fake, remote, capsys
) -> None:
    """543 R1: `--check` names the branch the closed pull request left, and a run given its key
    makes the local release and deletes it."""
    root, left, n = _closed(tmp_path, capsys, fake)
    shown = _check(root, capsys)
    said = shown["leftover"]
    assert said["deletes"] == (
        f"delete {BRANCH} from origin, where #{n}, closed without merging, left it"
    )
    assert (said["branch"], said["remote"], said["sha"], said["number"], said["why"]) == (
        BRANCH, "origin", left, n, None,
    )  # fmt: skip
    assert "delete branch (--check)" in shown["skipped"]
    code, out = _release(root, capsys, approved=said["approves"])
    assert code == 0 and "delete branch" in out["done"] and "branch_left" not in out, out
    _made_here(root)
    assert _branch(remote) is None and REF not in _refs(root)
    assert _tags(remote)["v0.5.0"] == _git(remote, "rev-parse", "main")


@pytest.mark.parametrize("when", ["before", "after", "last"])
def test_a_commit_somebody_pushed_is_never_deleted(
    tmp_path, fake, remote, capsys, monkeypatch, when
) -> None:
    """543 R2: pushed before `--check`, after it, or between the branch's last reading and the
    deletion, whose lease refuses it: the release is made, the branch stays and the commit is
    listed. R11: the ref never takes it for release's own, so the next proposal is refused."""
    root, left, _ = _closed(tmp_path, capsys, fake)
    clone = pr._teammate(tmp_path, remote)

    def theirs() -> str:
        return pr._push_theirs(clone, BRANCH, {"a.txt": "x"}, "Their fixup")

    if when == "before":
        tip = theirs()
    said = _check(root, capsys)["leftover"]
    assert (said["deletes"] is None) is (when == "before") is (said["approves"] is None)
    if when == "after":
        tip = theirs()
    elif when == "last":
        push, pushed = closing._push_change, []

        def late(*args):
            pushed.append(theirs())
            return push(*args)

        monkeypatch.setattr(closing, "_push_change", late)
    code, out = _release(root, capsys, approved=said["approves"])
    if when == "last":
        (tip,) = pushed
    assert code == 0 and "delete branch" not in out["done"], out
    _made_here(root)
    assert _branch(remote) == tip
    assert "Their fixup" in out["branch_left"] and "release again" not in out["branch_left"]
    assert "Release 0.5.0" not in out["branch_left"], "release's own commit isn't theirs"
    assert _git(root, "rev-parse", REF) == left != tip
    _back_to_pr(root)
    _refused(root, capsys, "Their fixup", "never overwrites")
    assert _branch(remote) == tip and _record(root) is None
    _removed_by_its_command(root, remote, out["branch_left"])


@pytest.mark.parametrize("how", ["on top", "rebased", "on a remake"])
def test_only_their_commits_are_listed(tmp_path, fake, remote, capsys, monkeypatch, how) -> None:
    """543 R2, R5: neither release's own commit, though its push was never recorded, nor the base
    branch's is listed as one somebody else pushed."""
    root = _repo(tmp_path)
    if how == "on a remake":
        _yes(root, capsys)
        _register(root)
    with monkeypatch.context() as m:
        _killed(m, closing, "_push_change", False)
        with pytest.raises(Stopped):
            _release(root, capsys)
    entry = _record(root)
    assert entry["pushed"] != entry["commit"] == _branch(remote)
    if how == "on a remake":
        _shut(fake)
    _set_config(root, _config("local"))
    clone = pr._teammate(tmp_path, remote)
    if how == "rebased":
        _git(clone, "checkout", "-q", "-B", "work", "origin/main")
        _git(clone, "commit", "-q", "--allow-empty", "-m", "Their fixup")
        _git(clone, "push", "-q", "--force", "origin", f"work:{BRANCH}")
    else:
        pr._push_theirs(clone, BRANCH, {"a.txt": "x"}, "Their fixup")
    tip = _branch(remote)
    code, out = _release(root, capsys)
    assert code == 0 and _branch(remote) == tip, out
    listed = out["branch_left"].split("didn't push: ")[1].split(". Keep what")[0]
    assert listed.endswith(": Their fixup") and ";" not in listed, listed
    _removed_by_its_command(root, remote, out["branch_left"])


@pytest.mark.parametrize("key", [None, "0123456789abcdef"])
def test_no_branch_is_deleted_without_its_yes(tmp_path, fake, remote, capsys, key) -> None:
    """543 R3: no key, or one of another question."""
    root, left, _ = _closed(tmp_path, capsys, fake)
    assert _check(root, capsys)["leftover"]["deletes"]
    code, out = _release(root, capsys, approved=key)
    assert code == 0 and "delete branch" not in out["done"] and _branch(remote) == left, out
    _made_here(root)
    assert "no yes named" in out["branch_left"]
    _removed_by_its_command(root, remote, out["branch_left"])


def test_git_push_off_deletes_nothing(tmp_path, fake, remote, capsys) -> None:
    """543 R4: `git.push` without release: `--check` says why the branch stays, and a run with the
    key it would have had pushes nothing at all."""
    root, _, _ = _closed(tmp_path, capsys, fake)
    key = _check(root, capsys)["leftover"]["approves"]
    _set_config(root, _config("local").replace("[git]\n", "[git]\npush = []\n"))
    before = _refs(remote)
    said = _check(root, capsys)["leftover"]
    assert said["deletes"] is None and said["approves"] is None
    assert "git.push doesn't name release" in said["why"]
    code, out = _release(root, capsys, approved=key)
    assert code == 0 and _refs(remote) == before, out
    _made_here(root)
    assert "git.push doesn't name release" in out["branch_left"]
    _removed_by_its_command(root, remote, out["branch_left"])


def test_a_remote_that_refuses_deletions_keeps_the_branch(tmp_path, fake, remote, capsys) -> None:
    """543 R5: what the remote said is why, and the command works once it allows them."""
    root, left, _ = _closed(tmp_path, capsys, fake)
    _git(remote, "config", "receive.denyDeletes", "true")
    key = _check(root, capsys)["leftover"]["approves"]
    code, out = _release(root, capsys, approved=key)
    assert code == 0 and _branch(remote) == left and "push" in out["done"], out
    _made_here(root)
    assert "couldn't be deleted" in out["branch_left"]
    _git(remote, "config", "receive.denyDeletes", "false")
    _removed_by_its_command(root, remote, out["branch_left"])


@pytest.mark.parametrize("why", ["gone", "unread"])
def test_a_leftover_never_stops_a_local_release(tmp_path, fake, remote, capsys, why) -> None:
    """543 R6: a branch somebody deleted already is no news; one that can't be read is said, and
    the release is made either way."""
    root, left, _ = _closed(tmp_path, capsys, fake)
    if why == "gone":
        _git(remote, "branch", "-D", BRANCH)
    else:
        _git(root, "remote", "set-url", "origin", str(tmp_path / "github.com" / "o" / "none.git"))
    shown = _check(root, capsys)
    code, out = _release(root, capsys, approved="0123456789abcdef")
    assert code == 0 and "tag" in out["done"], out
    _made_here(root)
    if why == "gone":
        assert not {"leftover", "branch_left"} & (set(shown) | set(out))
        assert REF not in _refs(root)
    else:
        assert shown["leftover"]["deletes"] is None and shown["leftover"]["command"] is None
        assert "couldn't read" in shown["leftover"]["why"]
        assert "couldn't read" in out["branch_left"]
        assert _git(root, "rev-parse", REF) == left == _branch(remote)


@pytest.mark.parametrize("theirs", [False, True])
def test_check_of_a_closed_one_writes_nothing(tmp_path, fake, remote, capsys, theirs) -> None:
    """543 R7: nothing here, on the remote or on GitHub, a commit of somebody else's there
    unfetched included."""
    root, _, _ = _closed(tmp_path, capsys, fake)
    if theirs:
        pr._push_theirs(pr._teammate(tmp_path, remote), BRANCH, {"a.txt": "x"}, "A fixup")
    before = _all(root), _refs(remote), fake()["prs"]
    assert _check(root, capsys)["leftover"]
    assert (_all(root), _refs(remote), fake()["prs"]) == before


def test_a_push_the_record_missed_is_still_release_s_own(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """543 R6, R9: a proposal stopped between its push and recording it, the branch unreadable as
    the local release is made: the ref still names the commit that went."""
    root = _repo(tmp_path)
    with monkeypatch.context() as m:
        _killed(m, closing, "_push_change", False)
        with pytest.raises(Stopped):
            _release(root, capsys)
    left = _record(root)["commit"]
    assert _record(root)["pushed"] is None and _branch(remote) == left
    _set_config(root, _config("local"))
    _git(root, "remote", "set-url", "origin", str(tmp_path / "github.com" / "o" / "none.git"))
    code, out = _release(root, capsys)
    assert code == 0 and "couldn't read" in out["branch_left"], out
    _made_here(root)
    assert REF in _refs(root) and _git(root, "rev-parse", REF) == left


def test_a_proposal_with_no_pull_request_keeps_its_branch(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """543 R8: a proposal stopped after its push has no pull request GitHub could say is closed, so
    its branch is left and said."""
    root = _repo(tmp_path)
    with monkeypatch.context() as m:
        _killed(m, land_release, "_tell_release", True)
        with pytest.raises(Stopped):
            _release(root, capsys)
    left = _record(root)["pushed"]
    assert _record(root)["number"] is None and _branch(remote) == left
    _set_config(root, _config("local"))
    said = _check(root, capsys)["leftover"]
    assert said["deletes"] is None and said["approves"] is None and "pull request" in said["why"]
    code, out = _release(root, capsys, approved="0123456789abcdef")
    assert code == 0 and _branch(remote) == left, out
    _made_here(root)
    _removed_by_its_command(root, remote, out["branch_left"])


def _back_to_pr(root: Path) -> None:
    """The key at `pr` again, and another change landed."""
    _set_config(root, _config())
    _land(root, "002-more", "patch", "More")


@pytest.mark.parametrize("deleted", [True, False])
def test_the_next_proposal_goes_on_after_a_closed_one(
    tmp_path, fake, remote, capsys, deleted
) -> None:
    """543 R9, R10: the local release after a closed pull request deleted the branch or left it;
    the next proposal doesn't stop on release's own commit, and names it when it replaces one."""
    root, left, n = _closed(tmp_path, capsys, fake)
    key = _check(root, capsys)["leftover"]["approves"] if deleted else None
    code, out = _release(root, capsys, approved=key)
    assert code == 0 and ("branch_left" in out) is not deleted, out
    _back_to_pr(root)
    before = _all(root), _refs(remote)
    asked = _check(root, capsys)["question"]
    assert (_all(root), _refs(remote)) == before
    named = f"in place of `{left[:7]}`, which an earlier release left there"
    assert (named in asked) is not deleted and ("in place of" in asked) is not deleted, asked
    out = _yes(root, capsys)
    assert out["state"] == "proposed", out
    (one,) = _open(fake)
    assert one["number"] == _record(root)["number"] != n and one["title"] == "Release 0.5.1"
    made = _record(root)["commit"]
    assert _branch(remote) == made == _git(root, "rev-parse", REF) != left


def test_a_stopped_proposal_names_its_leftover(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """558 R23 (nit 2026-12-25-1): a proposal stopped after its record and before its push, over
    the branch a closed one left, still asks in place of that leftover, which its push replaces."""
    root, left, _ = _closed(tmp_path, capsys, fake)
    code, out = _release(root, capsys)
    assert code == 0 and "branch_left" in out, out
    _back_to_pr(root)
    key = _check(root, capsys)["approves"]
    with monkeypatch.context() as m:
        _killed(m, closing, "_push_change", True)
        with pytest.raises(Stopped):
            _release(root, capsys, approved=key)
    entry = _record(root)
    assert entry["number"] is None and entry["commit"] != left and _branch(remote) == left
    _land(root, "003-other", "patch", "Other")  # so the run asks again
    asked = _check(root, capsys)["question"]
    assert f"in place of `{left[:7]}`, which an earlier release left there" in asked, asked


def test_the_ref_keeps_the_commit_that_is_on_the_branch(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """543 R9: a remake pushed and never recorded, so the branch is at the record's `commit` and
    `pushed` is the one before it: the ref names what is there, and the next proposal goes on."""
    root = _repo(tmp_path)
    _yes(root, capsys)
    _land(root, "003-other", "patch", "Other")
    key = _check(root, capsys)["approves"]
    with monkeypatch.context() as m:
        _killed(m, closing, "_push_change", False)
        with pytest.raises(Stopped):
            _release(root, capsys, approved=key)
    entry, tip = _record(root), _branch(remote)
    assert entry["commit"] == tip != entry["pushed"] and entry["pushed"]
    _shut(fake)
    _set_config(root, _config("local"))
    code, out = _release(root, capsys)
    assert code == 0 and "branch_left" in out, out
    _made_here(root)
    assert _git(root, "rev-parse", REF) == tip == _branch(remote)
    _back_to_pr(root)
    assert _yes(root, capsys)["state"] == "proposed"
    assert _branch(remote) == _record(root)["commit"] != tip


def _stopped_over_a_leftover(tmp_path, fake, capsys, monkeypatch, stop, before) -> tuple[Path, str]:
    """A proposal killed before or after its `stop`, its record or its ref's move, over the branch a
    closed release left with no record: the repo, and the commit still on the remote's branch."""
    root, left, _ = _closed(tmp_path, capsys, fake)
    assert "branch_left" in _release(root, capsys)[1] and _record(root) is None
    _back_to_pr(root)
    key = _check(root, capsys)["approves"]
    with monkeypatch.context() as m:
        if stop == "record":
            _killed(m, land_release, "_save_release", before, lambda r, **more: "commit" in more)
        else:
            _killed(m, sdlc, "_git_err", before,
                    lambda _, *args: args[:2] == ("update-ref", REF))  # fmt: skip
        with pytest.raises(Stopped):
            _release(root, capsys, approved=key)
    return root, left


@pytest.mark.parametrize("before", [True, False])
@pytest.mark.parametrize("stop", ["record", "ref"])
def test_a_proposal_stopped_over_a_leftover_still_replaces_it(
    tmp_path, fake, remote, capsys, monkeypatch, stop, before
) -> None:
    """557: killed on either side of its record or its ref's move, the rerun knows the leftover for
    release's own and replaces it, with one commit and one pull request; a commit the record names
    is the one that goes, and the ref ends on it."""
    root, left = _stopped_over_a_leftover(tmp_path, fake, capsys, monkeypatch, stop, before)
    assert _branch(remote) == left and _open(fake) == []
    made = (_record(root) or {}).get("commit")
    assert (made is None) is ((stop, before) == ("record", True))
    code, out = _release(root, capsys)
    assert code == 0 and out["state"] == "proposed" and not out["refusals"], out
    assert ("commit" in out["done"]) is (made is None)
    (one,) = _open(fake)
    entry = _record(root)
    assert entry["number"] == one["number"] and entry["commit"] == (made or entry["commit"])
    assert _branch(remote) == entry["commit"] == _git(root, "rev-parse", REF) != left
    assert pr._line(remote, BRANCH).count("Release 0.5.1") == 1


def test_a_ref_that_can_t_be_moved_is_moved_by_the_rerun(tmp_path, fake, remote, capsys) -> None:
    """557: git refusing the ref stops the run before its push, and the rerun sends the commit
    already made."""
    root = _repo(tmp_path)
    lock = root / ".git" / f"{REF}.lock"
    lock.parent.mkdir(parents=True)
    lock.touch()
    _refused(root, capsys, "Nothing is lost", ".lock")
    made = _record(root)["commit"]
    assert _branch(remote) is None and _git(root, "status", "--porcelain") == ""
    lock.unlink()
    code, out = _release(root, capsys)
    assert code == 0 and "commit" not in out["done"], out
    assert _branch(remote) == made == _git(root, "rev-parse", REF) and len(_open(fake)) == 1


@pytest.mark.parametrize("before", [True, False])
@pytest.mark.parametrize("stop", ["record", "ref"])
def test_a_commit_pushed_over_a_leftover_after_a_stop_is_refused(
    tmp_path, fake, remote, capsys, monkeypatch, stop, before
) -> None:
    """557: whatever the stop left, a commit release never pushed is refused with its command."""
    root, _ = _stopped_over_a_leftover(tmp_path, fake, capsys, monkeypatch, stop, before)
    theirs = pr._push_theirs(pr._teammate(tmp_path, remote), BRANCH, {"a.txt": "x"}, "A fixup")
    _refused(root, capsys, "A fixup", "never overwrites", "git push --force-with-lease")
    assert _branch(remote) == theirs and _open(fake) == []


def test_a_commit_on_top_of_a_leftover_still_stops_the_next_proposal(
    tmp_path, fake, remote, capsys
) -> None:
    """543 R11: a teammate's commit on the branch a closed release left is refused, listed alone,
    and never overwritten."""
    root, _, _ = _closed(tmp_path, capsys, fake)
    assert "branch_left" in _release(root, capsys)[1]
    theirs = pr._push_theirs(pr._teammate(tmp_path, remote), BRANCH, {"a.txt": "x"}, "A fixup")
    _back_to_pr(root)
    _refused(root, capsys, "never overwrites", check_only=True)
    out = _refused(root, capsys, "A fixup", "never overwrites")
    assert "Release 0.5.0" not in " ".join(out["refusals"]), "release's own commit isn't theirs"
    assert _branch(remote) == theirs and _record(root) is None and _open(fake) == []


# ---------------------------------------------------------------- units


@pytest.mark.parametrize("unit, tags", [
    (None, {"reader/v0.5.0", "writer/v0.4.3"}), ("writer", {"writer/v0.4.3"}),
])  # fmt: skip
def test_one_pull_request_carries_every_unit(tmp_path, fake, remote, capsys, unit, tags) -> None:
    """R16: each released unit's tag is on the one merged commit."""
    root = _units(tmp_path)
    old = set(_tags(root))
    _yes(root, capsys, unit=unit)
    assert len(fake()["prs"]) == 1
    sha = _merge(tmp_path, remote, fake, BRANCH)
    code, out = _release(root, capsys)
    assert code == 0 and set(_tags(root)) - old == tags, out
    for tag in tags:
        _finished(root, remote, sha, out, tag)


def test_no_unit_is_tagged_when_one_can_t_be(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R16: all of them or none."""
    root = _units(tmp_path)
    _yes(root, capsys)
    _merge(tmp_path, remote, fake, BRANCH)
    old, run = _tags(root), sdlc._git_err

    def failing(where, *args):
        if args[0] == "tag" and "writer/v0.4.3" in args and "-a" in args:
            return "no tag today"
        return run(where, *args)

    with monkeypatch.context() as m:
        m.setattr(sdlc, "_git_err", failing)
        _refused(root, capsys, "no tag today")
    assert _tags(root) == old and _record(root) is not None
    assert _release(root, capsys)[0] == 0 and len(_tags(root)) == len(old) + 2


# ---------------------------------------------------------------- what is said


def _all(root: Path) -> tuple:
    """Everything a release could write here."""
    fetched = root / ".git" / "FETCH_HEAD"
    files = sorted(p.relative_to(root).as_posix() for p in root.rglob("*")
                   if ".git" not in p.relative_to(root).parts)  # fmt: skip
    return (_refs(root), _git(root, "count-objects", "-v"), _record(root), files,
            fetched.exists() and fetched.stat().st_mtime_ns,
            _git(root, "status", "--porcelain"))  # fmt: skip


def test_check_writes_nothing_and_words_each_question(tmp_path, fake, remote, capsys) -> None:
    """R17: in every state `--check` leaves the repo, the remote and GitHub as they were, and gives
    the way, the state and the question, which names everything a later run does unasked."""
    root = _repo(tmp_path, _config(more=BUMPED))

    def check(**flags) -> dict:
        before = _all(root), _refs(remote), fake()["prs"]
        out = _check(root, capsys, **flags)
        assert (_all(root), _refs(remote), fake()["prs"]) == before
        assert {"land", "state", "asks", "question", "preview", "approves"} <= set(out), out
        assert (out["question"] is None) is (out["approves"] is None) is (not out["asks"])
        assert "push main" not in (out["question"] or "")
        return out

    first = check()
    assert (first["land"], first["state"], first["asks"]) == ("pr", None, True)
    after, prepare = first["after_bump"], first["prepare"]
    assert first["question"] == (
        f"Release 0.5.0: set it in pkg.json and CHANGELOG.md, run {after}, run {prepare}, commit "
        '"Release 0.5.0" with these notes on a branch of its own, push it to origin as '
        "sdlc-release and open a pull request into main, which GitHub merges by rebase once its "
        "rules pass? No tag is made yet. A later /sdlc:release does the rest without asking: "
        "while it waits, if main moved, it makes that commit again (running those commands "
        "again) and pushes it to sdlc-release with a lease; once merged, it fast-forwards main to "
        "origin's, "
        "tags the merged commit v0.5.0, pushes that tag to origin and deletes sdlc-release there. "
        "(yes / release as another version / no)"
    )
    assert "- 001 A thing (minor) #1" in first["preview"] and "v0.5.0" in first["preview"]
    assert "CHANGELOG.md" in first["preview"]
    _yes(root, capsys)
    waiting = check()
    assert (waiting["state"], waiting["asks"]) == ("proposed", False)
    _register(root)
    moved = check()
    assert (moved["state"], moved["asks"]) == ("stale", False)
    _land(root, "002-more", "minor", "More")
    again = check()
    n = fake()["prs"][0]["number"]
    assert again["asks"] and again["question"].startswith(
        f"Release 0.5.0 again, in place of the Release 0.5.0 #{n} proposes: set it in"
    )
    assert "with a lease and update" in again["question"]
    _yes(root, capsys)
    _theirs(tmp_path, remote, "patch:003-late")
    _merge(tmp_path, remote, fake, BRANCH)
    assert check()["asks"] is False, "what landed isn't fetched, so the run finds it"
    _release(root, capsys)
    late = check()
    assert late["question"] == (
        f"Finish Release 0.5.0, merged as #{n}, with 003-late (patch), which landed after it was "
        "proposed, so its changelog lacks it: fast-forward main to origin's, tag the merged commit "
        "v0.5.0 with notes that list it too, push that tag to origin and delete sdlc-release "
        "there? (yes / no)"
    )
    assert "- 003" in late["preview"]


def test_the_plugin_s_own_cases_are_said_here_too(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R17: `cases`, which release's skill puts beside its question in this plugin's repo, comes
    with a plan's `--check` this way as it does with a local one."""
    root, cases = _repo(tmp_path), {"last_full": None, "claude": "1", "full_history": []}
    assert "cases" not in _check(root, capsys)
    monkeypatch.setattr(sdlc, "_release_cases", lambda home: cases)
    assert _check(root, capsys)["cases"] == cases


def _said(root: Path, capsys, monkeypatch) -> str:
    """What `status` prints under Unreleased."""
    monkeypatch.chdir(root)
    capsys.readouterr()
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    assert sdlc.main() == 0
    return capsys.readouterr().out.partition("■ Unreleased")[2].partition("\n■")[0]


@pytest.mark.parametrize("units", [False, True])
def test_status_shows_the_release_in_flight(
    tmp_path, fake, remote, capsys, monkeypatch, units
) -> None:
    """R19: in each state, the release, its link and the next command in place of the next-release
    line, from the record alone: no call of `gh` but the one list of the open pull requests `status`
    makes for teammates' changes (536), never a look at the release's own, and no hand tag for a
    merged one."""
    root = _units(tmp_path) if units else _repo(tmp_path)
    name = "Release reader 0.5.0, writer 0.4.3" if units else "Release 0.5.0"

    def said(*words: str) -> None:
        calls = len(fake()["calls"])
        out = _said(root, capsys, monkeypatch)
        asked = [c for c in fake()["calls"][calls:] if c[0] in ("pr", "api")]
        assert not [c for c in asked if c[:3] != ["pr", "list", "--base"]], asked
        lines = [line for line in out.splitlines() if name in line]
        assert len(lines) == 1 and all(w in lines[0] for w in ("/sdlc:release", *words)), out
        assert "git tag" not in out and "since v" not in out and "no tag" not in out, out

    with monkeypatch.context() as m:
        _killed(m, closing, "_push_change", True)
        with pytest.raises(Stopped):
            _release(root, capsys)
    said("isn't open yet")
    assert _release(root, capsys)[0] == 0
    url = fake()["prs"][0]["url"]
    said("waiting on review", url)
    _register(root)
    said("main has moved", url)
    assert _release(root, capsys)[0] == 0
    n = _shut(fake)
    monkeypatch.setenv("FAKE_GH_FAIL_PR", "create")
    fake.set(allows={"rebaseMergeAllowed": False})
    _refused(root, capsys, "Allow rebase merging")
    said("closed", "afresh", url)
    fake.set(allows={})
    fake.pr(n, state="OPEN")
    assert _release(root, capsys)[0] == 0
    _merge(tmp_path, remote, fake, BRANCH, "squash")
    _refused(root, capsys, "squashed")
    said("merged", url)
    _git(root, "pull", "-q", "--ff-only", "origin", "main")
    said("merged", url)


@pytest.mark.parametrize("units", [False, True])
def test_a_release_in_flight_is_not_said_due_too(
    tmp_path, fake, remote, capsys, monkeypatch, units
) -> None:
    """R19: `■ Release due` leaves out what the release in flight carries, and still names a unit it
    doesn't."""
    due = "due_after_changes = 1\ndue_after_days = 0\n"
    more = (UNITS if units else VERSIONS).replace("[release]\n", "[release]\n" + due)
    root = _units(tmp_path) if units else _repo(tmp_path, _config(more=more))
    if units:
        _set_config(root, _config(more=more))
        _touching(root, "003-write", "writer/more.txt", "minor")
        _git(root, "push", "-q", "origin", "main")

    def due_line() -> str:
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
        capsys.readouterr()
        assert sdlc.main() == 0
        out = capsys.readouterr().out
        return "".join(x for x in out.splitlines() if x.startswith("■ Release due"))

    assert ("reader" in due_line() and "writer" in due_line()) if units else due_line()
    _yes(root, capsys, **({"unit": "writer"} if units else {}))
    after = due_line()
    assert ("reader" in after and "writer" not in after) if units else after == ""


def test_unreleased_says_a_release_is_in_flight(tmp_path, fake, remote, capsys) -> None:
    """R19: the release skill reads `unreleased` first, where a merged release with no tag yet
    reads as `missing`, a tag to make by hand: `in_flight` says it is release's to finish, and a
    repo with none in flight has no such key."""

    def unreleased() -> dict:
        capsys.readouterr()
        assert sdlc.cmd_unreleased(root) == 0
        return json.loads(capsys.readouterr().out)

    root = _repo(tmp_path)
    assert "in_flight" not in unreleased()
    _yes(root, capsys)
    _merge(tmp_path, remote, fake, BRANCH, "squash")
    _refused(root, capsys, "squashed")
    _git(root, "pull", "-q", "--ff-only", "origin", "main")
    out = unreleased()
    assert out["missing"] and out["in_flight"]["subject"] == "Release 0.5.0"
    assert out["in_flight"]["url"] == fake()["prs"][0]["url"]


# ---------------------------------------------------------------- publish


def _tagged_here(root: Path, units: bool) -> None:
    """A release whose tags stayed local, and the base branch gone on past it on both sides."""
    subject = "Release reader 0.5.0" if units else "Release 0.5.0"
    path, tag = ("reader/pkg.json", "reader/v0.5.0") if units else ("pkg.json", "v0.5.0")
    (root / path).write_text(rel.PKG.replace("{v}", "0.5.0"), encoding="utf-8")
    _git(root, "commit", "-q", "-am", subject)
    _git(root, "tag", "-a", tag, "-m", tag)
    _git(root, "push", "-q", "origin", "main")
    _land(root, "005-later")


def test_publish_refuses_on_an_unparsable_base_config(tmp_path, fake, remote, capsys) -> None:
    """679: the tag rule never reads a committed config that won't parse as `local`: publish
    refuses, naming the base branch, and pushes nothing."""
    root = _repo(tmp_path)
    _tagged_here(root, False)
    pr._break_base(root, keep=True)
    before = _refs(remote)
    for check in (True, False):
        capsys.readouterr()
        code = sdlc.cmd_publish(root, check)
        out = json.loads(capsys.readouterr().out)
        assert code == 1 and "on main won't parse" in " ".join(out["refusals"]), out
    assert _refs(remote) == before


@pytest.mark.parametrize("units", [False, True])
@pytest.mark.parametrize("land", ["pr", "local"])
def test_publish_pushes_a_tag_the_base_moved_past(
    tmp_path, fake, remote, capsys, land, units
) -> None:
    """R21: where changes land through a pull request the base moves without this checkout, so a tag
    kept here still goes, but only once the remote's base is where this one is; a local repo
    refuses it as before."""
    root = _units(tmp_path) if units else _repo(tmp_path, _config(land))
    if units and land == "local":
        _set_config(root, _config("local", UNITS))
    _tagged_here(root, units)
    tag = "reader/v0.5.0" if units else "v0.5.0"
    capsys.readouterr()
    code = sdlc.cmd_publish(root)
    out = json.loads(capsys.readouterr().out)
    if land == "local":
        assert code == 1 and "has moved past" in " ".join(out["refusals"])
        assert tag not in _tags(remote)
        return
    assert code == 0 and _tags(remote)[tag] == _tags(root)[tag], out
    _git(remote, "tag", "-d", tag)
    _git(root, "commit", "-q", "--allow-empty", "-m", "Only here")
    capsys.readouterr()
    assert sdlc.cmd_publish(root) == 1
    assert "has moved past" in capsys.readouterr().out and tag not in _tags(remote)
