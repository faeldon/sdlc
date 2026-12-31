"""A qualifying account lands a change directly where the base branch lands through pull requests
(682): `[git] direct` names the lowest GitHub role offered `yes, land it directly`, read from the
base branch, and the role is read through the tracker in each run. The landing pushes the change's
`Close` commit to the remote's base branch before anything here moves, then finishes as a merged
pull request's close does. The remote is a bare repository whose path names github.com and `gh` is
the fake, as in `test_pull_request.py`, whose helpers these use."""

from __future__ import annotations

import json

import pytest
import test_pull_request as pr

sdlc, closing = pr.sdlc, pr.sdlc.closing
land_change = pr.sdlc.land_change
fake, remote = pr.fake, pr.remote  # its fixtures: the fake `gh`, and the bare remote
NAME = "001-thing"
DIRECT = pr.PR + 'direct = "write"\n'
ROLES = ("READ", "TRIAGE", "WRITE", "MAINTAIN", "ADMIN")


def _check(root, capsys, monkeypatch, **flags) -> tuple[int, dict]:
    return pr._close(root, "001", capsys, monkeypatch, check_only=True, **flags)


def _direct(root, capsys, monkeypatch, **flags) -> tuple[int, dict]:
    """A close as the skill runs `yes, land it directly`: `--check`, then the run, given the key
    printed with that answer."""
    _, shown = _check(root, capsys, monkeypatch)
    key = shown["direct"]["approves"]
    return pr._close(root, "001", capsys, monkeypatch, way="direct", approved=key, **flags)


def _kept(root) -> tuple[list[str], dict]:
    """The repo's own refs and its proposals' record: a fetch moves only `refs/remotes/`."""
    refs = pr._refs(root).splitlines()
    return [ref for ref in refs if not ref.startswith("refs/remotes/")], pr._record(root)


def _issue(fake) -> dict:
    (issue,) = fake()["issues"]
    return {k: issue.get(k) for k in ("state", "labels", "body")}


def _trailers(repo, ref: str) -> list[str]:
    return [ln for ln in pr._git(repo, "show", "-s", "--format=%B", ref).splitlines() if ln]


# ---------------------------------------------------------------- the key and the offer


@pytest.mark.parametrize("case", ["change", "checkout", "remote unparsable"])
def test_the_key_is_read_from_the_base_branch_alone(
    tmp_path, fake, remote, capsys, monkeypatch, case
) -> None:
    """R2: a change that sets the key in its own config, or an uncommitted edit in the main
    checkout, is never read; a remote base whose config won't parse offers nothing, and says
    why."""
    root = pr._repo(tmp_path, DIRECT if case == "remote unparsable" else pr.PR)
    tree, _ = pr._shipped(root)
    if case == "change":
        (tree / ".sdlc" / "config.toml").write_text(DIRECT, encoding="utf-8")
        pr._git(tree, "commit", "-q", "-am", "let me land directly")
    elif case == "checkout":
        (root / ".sdlc" / "config.toml").write_text(DIRECT, encoding="utf-8")
        pr._git(root, "update-index", "--assume-unchanged", ".sdlc/config.toml")
    else:
        clone = pr._teammate(tmp_path, remote)
        pr._push_theirs(clone, "main", {".sdlc/config.toml": DIRECT + "[git\n"}, "Break it")
        pr._git(root, "fetch", "-q", "origin")
    _, out = _check(root, capsys, monkeypatch)
    if case == "remote unparsable":
        said = out["direct"]
        assert said["offered"] is False and "parse" in said["why"], out
        assert "approves" not in said and "land it directly" not in out.get("question", "")
    else:
        assert "direct" not in out and "land it directly" not in out["question"], out
        assert not fake.ran("repo", "view", "--json", "viewerPermission")


def test_check_reports_direct_only_when_the_key_is_set(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R5: unset, `--check` has no `direct` and reads no role; set, it keeps `land: "pr"` and
    adds the floor, the role read, whether the answer is offered and why not."""
    root = pr._repo(tmp_path)
    pr._shipped(root)
    code, out = _check(root, capsys, monkeypatch)
    assert code == 0 and "direct" not in out and out["land"] == "pr", out
    assert not fake.ran("repo", "view", "--json", "viewerPermission")

    other = pr._repo(tmp_path / "set", DIRECT)
    _, branch = pr._shipped(other)  # numbered by the same fake GitHub, so 002
    code, out = pr._close(other, branch[:3], capsys, monkeypatch, check_only=True)
    assert code == 0 and out["land"] == "pr", out
    said = {k: out["direct"][k] for k in ("floor", "role", "offered", "why")}
    assert said == {"floor": "write", "role": "admin", "offered": True, "why": None}


@pytest.mark.parametrize("floor", ["write", "maintain", "admin"])
def test_direct_is_offered_by_rank_and_never_on_an_unknown_role(
    tmp_path, fake, remote, capsys, monkeypatch, floor
) -> None:
    """R5: offered at or above the floor (`read` < `triage` < `write` < `maintain` < `admin`),
    never below it, and never on a role GitHub didn't give: another word, or a failed read."""
    root = pr._repo(tmp_path, pr.PR + f'direct = "{floor}"\n')
    pr._shipped(root)
    rank = ("read", "triage", "write", "maintain", "admin")
    for said in (*ROLES, "OWNER", "fail"):
        fake.set(role=said)
        code, out = _check(root, capsys, monkeypatch)
        role = said.lower() if said in ROLES else None
        offered = role is not None and rank.index(role) >= rank.index(floor)
        assert code == 0 and out["direct"]["role"] == role, (said, out)
        assert out["direct"]["offered"] is offered, (said, out)
        assert (out["direct"]["why"] is None) is offered, (said, out)
        assert ("land it directly" in out["question"]) is offered, (said, out)


def test_an_account_below_the_floor_sees_today_s_question(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R6: not offered, the question, its preview and its key are word for word the ones with the
    key unset."""
    root = pr._repo(tmp_path)
    pr._shipped(root)
    _, before = _check(root, capsys, monkeypatch)
    (root / ".sdlc" / "config.toml").write_text(pr.PR + 'direct = "admin"\n', encoding="utf-8")
    pr._git(root, "commit", "-q", "-am", "owners land directly")
    pr._git(root, "push", "-q", "origin", "main")
    fake.set(role="WRITE")
    code, after = _check(root, capsys, monkeypatch)
    assert code == 0 and after["direct"]["offered"] is False, after
    for key in ("question", "preview", "approves", "asks"):
        assert after[key] == before[key], key


def test_a_qualifying_account_gets_the_third_answer_and_its_own_key(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R6: the question names both ways and ends with the third answer; its direct clause says the
    push goes now, whatever `[git] push` says and never forced; the direct key is its own; and the
    direct preview lists what the push sends, the coming `Close` first, then what the landing
    deletes here, then the deploy it runs."""
    config = DIRECT + "\n[commands]\nland_deploy = 'echo deployed {id}'\n"
    root = pr._repo(tmp_path, config.replace("[git]", "[git]\npush = []", 1))
    (root / "old.txt").write_text("old\n", encoding="utf-8")
    pr._git(root, "add", "-A")
    pr._git(root, "commit", "-q", "-m", "an old file")
    pr._git(root, "push", "-q", "origin", "main")
    tree, branch = pr._shipped(root)
    pr._git(tree, "rm", "-q", "old.txt")
    pr._git(tree, "commit", "-q", "-m", "drop the old file")
    code, out = _check(root, capsys, monkeypatch)
    assert code == 0, out
    question, direct = out["question"], out["direct"]
    assert question.startswith(f"Propose {branch}: ") and question.endswith(
        "(yes / yes, land it directly / no)"
    ), question
    clause = question.partition("land it directly: ")[2]
    for words in (f'"Close {branch}" commit to origin\'s main now', "whatever [git] push says",
                  "never forced", "then fast-forward main", "remove its worktree",
                  "then run its deploy echo deployed 001"):  # fmt: skip
        assert words in clause, (words, clause)
    assert direct["offered"] is True and direct["approves"] not in (None, out["approves"])
    lines = direct["preview"].splitlines()
    ours = pr._git(root, "log", "--format=%h %s", f"main..{branch}").splitlines()
    sent = lines[1 : 2 + len(ours)]
    assert lines[0].startswith("Pushed to origin's main") and "never forced" in lines[0], lines
    assert sent == [f"(new) Close {branch}", *ours], lines
    gone = lines.index("Deleted from the main checkout (removed): old.txt")
    assert gone > 1 + len(ours) and lines[-1] == "Then runs its deploy: echo deployed 001", lines


# ---------------------------------------------------------------- what refuses


def test_the_run_reads_the_role_again(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R8: the role `--check` read is never the run's: GitHub says `admin` to the question and
    `read` to the run, which refuses with nothing written."""
    root = pr._repo(tmp_path, DIRECT)
    pr._shipped(root)
    _, shown = _check(root, capsys, monkeypatch)
    fake.set(role="READ")
    before, there = _kept(root), pr._refs(remote)
    code, out = pr._close(
        root, "001", capsys, monkeypatch, way="direct", approved=shown["direct"]["approves"]
    )
    assert code == 1 and [r for r in out["refusals"] if "read" in r and "write" in r], out
    assert _kept(root) == before and pr._refs(remote) == there
    assert len(fake.ran("repo", "view", "--json", "viewerPermission")) == 2


@pytest.mark.parametrize(
    "case, said",
    [
        ("local", "pull request"),
        ("not offered", "admin"),
        ("proposed", "proposed"),
        ("no key", "yes, land it directly"),
        ("propose key", "yes, land it directly"),
        ("unrecorded", "--unrecorded"),
    ],
)
def test_way_direct_refuses_what_no_yes_named(
    tmp_path, fake, remote, capsys, monkeypatch, case, said
) -> None:
    """R9: `--way direct` refuses, writing nothing, where the base lands here, where the answer
    isn't offered, for a change already proposed, with no key or another answer's, and beside
    `--unrecorded`."""
    config = {"local": pr.GITHUB + '[git]\ndirect = "write"\n',
              "not offered": pr.PR + 'direct = "admin"\n'}.get(case, DIRECT)  # fmt: skip
    root = pr._repo(tmp_path, config)
    tree, _ = pr._shipped(root)
    if case == "proposed":
        assert pr._yes(root, "001", capsys, monkeypatch)[1]["state"] == "proposed"
    _, shown = _check(root, capsys, monkeypatch)
    key = (shown.get("direct") or {}).get("approves") or "0" * 16
    if case == "not offered":
        fake.set(role="WRITE")
    flags = {
        "no key": {},
        "propose key": {"approved": shown.get("approves")},
        "unrecorded": {"approved": key, "unrecorded": True},
    }.get(case, {"approved": key})
    before, there, main = _kept(root), pr._refs(remote), pr._git(root, "rev-parse", "main")
    code, out = pr._close(root, "001", capsys, monkeypatch, way="direct", **flags)
    assert code == 1 and [r for r in out["refusals"] if said in r], out
    assert _kept(root) == before and pr._refs(remote) == there and tree.exists()
    assert pr._git(root, "rev-parse", "main") == main


def test_a_change_behind_the_remote_is_refused_and_never_rebased(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R10: the remote's base moved past the change's: refused with its two ways on, and the
    change's branch, its worktree and the remote left as they were."""
    root = pr._repo(tmp_path, DIRECT)
    tree, branch = pr._shipped(root)
    _, shown = _check(root, capsys, monkeypatch)
    theirs = pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"t.txt": "t\n"}, "Theirs")
    at, head = pr._git(root, "rev-parse", branch), pr._git(tree, "rev-parse", "HEAD")
    code, out = pr._close(
        root, "001", capsys, monkeypatch, way="direct", approved=shown["direct"]["approves"]
    )
    said = " ".join(out["refusals"])
    assert code == 1 and "ship it again" in said and "`yes`" in said, out
    assert pr._git(root, "rev-parse", branch) == at and pr._git(tree, "rev-parse", "HEAD") == head
    assert pr._git(remote, "rev-parse", "main") == theirs and not pr._record(root)


def test_a_local_base_ahead_is_refused(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R10: commits the local base has and the remote lacks are refused in `_local_ahead()`'s
    words, and nothing is pushed."""
    root = pr._repo(tmp_path, DIRECT)
    pr._shipped(root)
    _, shown = _check(root, capsys, monkeypatch)
    (root / "mine.txt").write_text("mine\n", encoding="utf-8")
    pr._git(root, "add", "-A")
    pr._git(root, "commit", "-q", "-m", "Mine alone")
    there = pr._refs(remote)
    code, out = pr._close(
        root, "001", capsys, monkeypatch, way="direct", approved=shown["direct"]["approves"]
    )
    assert code == 1 and [r for r in out["refusals"] if "origin lacks" in r], out
    assert pr._refs(remote) == there and not pr._record(root)


def test_a_commit_added_after_the_check_is_refused(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """D1: `yes, land it directly` names the change's commit, so a commit added to its branch
    after `--check` is refused, and nothing is pushed, made or recorded."""
    root = pr._repo(tmp_path, DIRECT)
    tree, branch = pr._shipped(root)
    _, shown = _check(root, capsys, monkeypatch)
    (tree / "late.txt").write_text("late\n", encoding="utf-8")
    pr._git(tree, "add", "-A")
    pr._git(tree, "commit", "-q", "-m", "Unreviewed")
    before, there = _kept(root), pr._refs(remote)
    code, out = pr._close(
        root, "001", capsys, monkeypatch, way="direct", approved=shown["direct"]["approves"]
    )
    assert code == 1 and [r for r in out["refusals"] if f"{branch} moved" in r], out
    assert _kept(root) == before and pr._refs(remote) == there and not pr._record(root)


def test_a_commit_added_while_the_run_reads_is_refused_under_the_lock(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """D1: the branch is read again under the lock, so a commit made after the key matched and
    before the `Close` is made is refused too, and nothing is pushed or recorded."""
    root = pr._repo(tmp_path, DIRECT)
    tree, branch = pr._shipped(root)
    _, shown = _check(root, capsys, monkeypatch)
    reads = land_change._landing_refusals

    def late(c):
        (tree / "late.txt").write_text("late\n", encoding="utf-8")
        pr._git(tree, "add", "-A")
        pr._git(tree, "commit", "-q", "-m", "Unreviewed")
        return reads(c)

    monkeypatch.setattr(land_change, "_landing_refusals", late)
    there = pr._refs(remote)
    code, out = pr._close(
        root, "001", capsys, monkeypatch, way="direct", approved=shown["direct"]["approves"]
    )
    assert code == 1 and [r for r in out["refusals"] if "moved since the question" in r], out
    assert pr._refs(remote) == there and not pr._record(root)
    assert f"Close {branch}" not in pr._git(root, "log", "--all", "--format=%s")


# ---------------------------------------------------------------- the landing


def test_a_direct_landing_pushes_first_then_finishes(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R11: the `Close` commit, built on the change's commit with the closing lines and
    `way=direct` last, is pushed before anything here moves; then the base is fast-forwarded,
    the issue archived, the worktree and branch removed, and the record gone."""
    root = pr._repo(tmp_path, DIRECT)
    tree, branch = pr._shipped(root, closes="7")
    base, commit = pr._git(root, "rev-parse", "main"), pr._git(root, "rev-parse", branch)
    issue = _issue(fake)
    push, seen = closing._push, {}

    def pushing(home, where, ref):
        seen.update(main=pr._git(root, "rev-parse", "main"), branch=pr._git(root, "rev-parse",
                    branch), issue=_issue(fake), tree=tree.exists(), ref=ref)  # fmt: skip
        return push(home, where, ref)

    monkeypatch.setattr(closing, "_push", pushing)
    code, out = _direct(root, capsys, monkeypatch)
    assert code == 0 and out["way"] == "direct", out
    close = pr._git(remote, "rev-parse", "main")
    assert seen == {"main": base, "branch": commit, "issue": issue, "tree": True,
                    "ref": f"{close}:refs/heads/main"}  # fmt: skip
    assert pr._git(root, "rev-parse", "main") == close
    assert pr._git(root, "show", "-s", "--format=%s%n%P", close).splitlines() == [
        f"Close {branch}", commit,
    ]  # fmt: skip
    said = _trailers(root, close)
    assert "Closes #1" in said and "Closes #7" in said and f"Sdlc-Base: {base}" in said, said
    assert said[-1] == "Sdlc-LandedVia: way=direct", said
    assert not pr._git(root, "ls-tree", "-r", "--name-only", close, f".sdlc/work/{branch}")
    assert _issue(fake)["state"] == "CLOSED" and not tree.exists()
    assert branch not in pr._git(root, "branch", "--list", branch)
    done = out["done"]
    assert done.index("push base") < done.index("merge") < done.index("remove worktree"), done
    assert not pr._record(root) and out["push"]["on"] is False


def test_an_issue_the_direct_push_closed_gets_the_landed_text_and_labels(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """Bug 2026-12-31-54 (792 R9): the issue holds what `/sdlc:intent`'s sync wrote at `stage:
    plan`, and GitHub closes it as the direct push reaches the base branch. The finish writes the
    landed body and labels over it, and closes or comments nothing."""
    root = pr._repo(tmp_path, DIRECT)
    tree, branch = pr._shipped(root)
    [issue] = fake()["issues"]
    issue["body"] = issue["body"].replace("<!-- sdlc:thing -->", f"<!-- sdlc:{branch} -->")
    fake.set(issues=[issue])
    push = closing._push

    def pushing(home, where, ref):
        out = push(home, where, ref)
        [one] = fake()["issues"]
        one["state"], one["reason"] = "CLOSED", "completed"
        fake.set(issues=[one])
        return out

    monkeypatch.setattr(closing, "_push", pushing)
    calls = len(fake()["calls"])
    code, out = _direct(root, capsys, monkeypatch)
    assert code == 0 and not tree.exists(), out
    later = [c[:2] for c in fake()["calls"][calls:]]
    assert ["issue", "close"] not in later and ["issue", "comment"] not in later, later
    [issue] = fake()["issues"]
    names = {lb["name"] for lb in issue["labels"]}
    assert "stage: shipped" in names and "stage: plan" not in names, names
    assert "impact: none" in names and "<b>intent.md</b>" in issue["body"], issue
    assert issue["state"] == "CLOSED"


@pytest.mark.parametrize("how", ["moved", "hook"])
def test_a_refused_push_changes_nothing_here_or_there(
    tmp_path, fake, remote, capsys, monkeypatch, how
) -> None:
    """R12: the remote moved after the fetch, or a hook refused the push: exit 1 in git's words,
    with both ways on, and the base, the branch, its worktree and folder, the register, the issue,
    the remote's base, the record and every ref the run wrote as they were."""
    root = pr._repo(tmp_path, DIRECT)
    tree, branch = pr._shipped(root)
    push = closing._push
    if how == "hook":
        hook = remote / "hooks" / "pre-receive"
        hook.write_text("#!/bin/sh\necho no thanks, says the ruleset >&2\nexit 1\n", "utf-8")
        hook.chmod(0o755)
        words = "no thanks, says the ruleset"
    else:
        clone = pr._teammate(tmp_path, remote)
        words = "rejected"

    def pushing(home, where, ref):
        if how == "moved":
            pr._push_theirs(clone, "main", {"t.txt": "t\n"}, "Theirs, just now")
        return push(home, where, ref)

    monkeypatch.setattr(closing, "_push", pushing)
    _, shown = _check(root, capsys, monkeypatch)
    before, issue = _kept(root), _issue(fake)
    states = [pr._git(root, "rev-parse", r) for r in ("main", branch)]
    there = pr._git(remote, "rev-parse", "main")
    code, out = pr._close(
        root, "001", capsys, monkeypatch, way="direct", approved=shown["direct"]["approves"]
    )
    said = " ".join(out["refusals"])
    assert code == 1 and words in said, out
    assert "/sdlc:close 001" in said and "`yes`" in said, said
    assert [pr._git(root, "rev-parse", r) for r in ("main", branch)] == states
    assert _kept(root) == before and _issue(fake) == issue and tree.exists()
    assert (tree / ".sdlc" / "work" / branch / "intent.md").exists()
    now = pr._git(remote, "rev-parse", "main")
    assert (now == there) if how == "hook" else (pr._git(remote, "log", "-1", "--format=%s",
                                                         "main") == "Theirs, just now")  # fmt: skip
    assert f"Close {branch}" not in pr._git(remote, "log", "--format=%s", "main")


def test_a_push_reported_failed_that_landed_still_finishes(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R13: git said the push failed, and the remote holds the `Close` all the same: close reads
    the remote again and finishes."""
    root = pr._repo(tmp_path, DIRECT)
    tree, branch = pr._shipped(root)
    push = closing._push

    def pushing(home, where, ref):
        push(home, where, ref)
        return "the connection dropped"

    monkeypatch.setattr(closing, "_push", pushing)
    code, out = _direct(root, capsys, monkeypatch)
    assert code == 0 and "remove worktree" in out["done"], out
    assert pr._line(remote, "main")[0] == f"Close {branch}" and not tree.exists()


def _unreadable(tmp_path, monkeypatch) -> None:
    """A push git says failed, with nothing pushed, and the remote unreadable after it."""
    away = tmp_path / "away.git"

    def pushing(home, where, ref):
        pr._bare(tmp_path).rename(away)
        return "the connection dropped"

    monkeypatch.setattr(closing, "_push", pushing)
    return away


def test_an_unreadable_remote_after_a_failed_push_keeps_the_record(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R13: with the remote unread, close can't say whether the push landed: it keeps the record,
    and says closing again settles it."""
    root = pr._repo(tmp_path, DIRECT)
    tree, branch = pr._shipped(root)
    with monkeypatch.context() as m:
        _unreadable(tmp_path, m)
        code, out = _direct(root, capsys, monkeypatch)
    said = " ".join(out["refusals"])
    assert code == 1 and "close again" in said, out
    assert pr._record(root)[branch]["direct"] and tree.exists()


def test_a_direct_record_the_remote_lacks_is_forgotten(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R14: a rerun reads the remote afresh; a `Close` it lacks is forgotten with "nothing landed",
    and the next `--check` asks afresh."""
    root = pr._repo(tmp_path, DIRECT)
    _, branch = pr._shipped(root)
    with monkeypatch.context() as m:
        away = _unreadable(tmp_path, m)
        assert _direct(root, capsys, monkeypatch)[0] == 1
    away.rename(pr._bare(tmp_path))
    code, out = pr._close(root, "001", capsys, monkeypatch)
    assert code == 1 and [r for r in out["refusals"] if "nothing landed" in r], out
    assert branch not in pr._record(root)
    code, out = _check(root, capsys, monkeypatch)
    assert code == 0 and out["state"] is None and out["asks"] and out["direct"]["offered"], out


class Stopped(Exception):
    """A finish killed part way."""


def test_a_stop_between_the_push_and_the_finish_resumes_as_direct(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R14: the push landed and the finish stopped at its first step: the record says `direct`,
    `--check` asks nothing, and the rerun finishes it."""
    root = pr._repo(tmp_path, DIRECT)
    tree, branch = pr._shipped(root)
    with monkeypatch.context() as m:
        m.setattr(land_change, "_finish_direct", lambda c: (_ for _ in ()).throw(Stopped()))
        with pytest.raises(Stopped):
            _direct(root, capsys, monkeypatch)
    assert pr._line(remote, "main")[0] == f"Close {branch}" and tree.exists()
    assert sdlc.run_records.proposal_state(pr._record(root)[branch], None, False) == "direct"
    code, shown = _check(root, capsys, monkeypatch)
    assert code == 0 and shown["state"] == "direct" and shown["asks"] is False, shown
    code, out = pr._close(root, "001", capsys, monkeypatch)
    assert code == 0 and "remove worktree" in out["done"] and not tree.exists(), out
    assert pr._git(root, "rev-parse", "main") == pr._git(remote, "rev-parse", "main")
    assert not pr._record(root)


@pytest.mark.parametrize("backend", ["file", "issues"])
def test_a_direct_check_lists_the_steps_its_finish_runs(
    tmp_path, fake, remote, capsys, monkeypatch, backend
) -> None:
    """739 R12: `--check` on a direct record names the steps its finish runs, from one list:
    `register` among them only with the register on GitHub issues."""
    root = pr._repo(tmp_path, DIRECT + f'[register]\nbackend = "{backend}"\n')
    pr._shipped(root)
    ran: list[list[str]] = []

    def stopped(c, steps):
        ran.append([name for name, _ in steps])
        return closing._emit(c.report, 1)

    with monkeypatch.context() as m:
        m.setattr(closing, "_run_close_steps", stopped)
        code, out = _direct(root, capsys, monkeypatch)
    assert code == 1 and len(ran) == 1, (ran, out)
    code, shown = _check(root, capsys, monkeypatch)
    assert code == 0 and shown["state"] == "direct", shown
    assert [s.removesuffix(" (--check)") for s in shown["skipped"]] == ran[0]
    assert ("register" in ran[0]) is (backend == "issues"), ran


def test_the_finish_moves_nothing_it_can_t_take_back(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R15: a commit made on the local base between the push and the finish stops the
    fast-forward: the record is kept, nothing is lost, and once that commit is on the remote too
    a rerun finishes."""
    root = pr._repo(tmp_path, DIRECT)
    tree, branch = pr._shipped(root)
    push = closing._push

    def pushing(home, where, ref):
        said = push(home, where, ref)
        (root / "filed.txt").write_text("filed\n", encoding="utf-8")
        pr._git(root, "add", "-A")
        pr._git(root, "commit", "-q", "-m", "File it")
        return said

    with monkeypatch.context() as m:
        m.setattr(closing, "_push", pushing)
        code, out = _direct(root, capsys, monkeypatch)
    assert code == 1 and "merge" in out["skipped"], out
    assert pr._git(root, "log", "-1", "--format=%s", "main") == "File it"
    assert pr._record(root)[branch]["direct"] and tree.exists()
    pr._git(root, "rebase", "-q", "origin/main")
    pr._git(root, "push", "-q", "origin", "main")
    code, out = pr._close(root, "001", capsys, monkeypatch)
    assert code == 0 and not tree.exists() and not pr._record(root), out
    assert pr._line(root, "main")[:2] == ["File it", f"Close {branch}"]


def test_way_direct_survives_both_handoffs(tmp_path, fake, remote, monkeypatch) -> None:
    """R16: the handoff to main's script and the one to the merged script both carry
    `--way direct`."""
    root = pr._repo(tmp_path, DIRECT)
    pr._shipped(root)
    sent = []
    monkeypatch.delenv(closing.HANDOFF_ENV, raising=False)
    with monkeypatch.context() as m:
        m.setattr(sdlc, "_own_repo", lambda main: True)
        m.setattr(closing, "_handoff", lambda main, argv, *rest, **more: sent.append(argv) or 0)
        closing.cmd_close(root, "001", way="direct", approved="k")
    assert sent == [["001", "--approved", "k", "--way", "direct"]], sent
    c = closing._close_target(root, root, "001", False, False)
    c.asked, c.way = "k", "direct"
    assert closing._same_run(c) == [NAME, "--approved", "k", "--way", "direct"]


# ---------------------------------------------------------------- its readers


def test_status_says_a_direct_landing_waits_on_close() -> None:
    """R17: `status` and the board say a change landing directly waits on close to finish it."""
    said = sdlc.proposal_said(NAME, {"direct": "a" * 40, "commit": "b" * 40})
    assert said["said"] == "landing directly: /sdlc:close 001 finishes it", said
    assert said["url"] is None


def test_a_change_landing_directly_can_t_be_dropped(tmp_path, fake) -> None:
    """R17: a change whose `Close` is on its way to the base, or there, is no drop."""
    root = pr._repo(tmp_path, DIRECT, remote=False)
    (root / ".git" / "sdlc-proposals.json").write_text(
        json.dumps({NAME: {"direct": "a" * 40}}), encoding="utf-8"
    )
    said = sdlc._undroppable(root, NAME)
    assert said and "landing directly" in said and "/sdlc:close" in said, said


def test_a_direct_landing_is_landed_to_release_and_retro(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R18: release and the retrospective list it, its `Sdlc-Base:` is where it starts, its line
    reads `way=direct`, and the review wait counts it not."""
    root = pr._repo(tmp_path, DIRECT)
    _, branch = pr._shipped(root)
    base = pr._git(root, "rev-parse", "main")
    assert _direct(root, capsys, monkeypatch)[0] == 0
    close = pr._git(root, "rev-parse", "main")
    (landed,) = sdlc.closed_changes(root, None, "main")
    assert landed["name"] == branch and close.startswith(landed["close_sha"]), landed
    assert [c["name"] for c in sdlc.unreleased(root, sdlc.load_config(root)[0])["changes"]] == [
        branch
    ]
    assert sdlc._change_base(root, branch, close=close) == base
    said = sdlc.metrics.parse_trailers(pr._git(root, "show", "-s", "--format=%B", close))
    assert said["landedvia"] == {"way": "direct"}, said
    assert sdlc.retro.pull_requests([{**landed, "metrics": said}]) is None
