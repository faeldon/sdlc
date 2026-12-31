"""A pull request as GitHub has it now, in `status` and on the board (536): the GitHub tracker's
reading of one and its listing of the open ones, `scripts/pr_reading.py`'s cache of it in the git
common dir, and the words both places say. On `test_pull_request.py`'s helpers and the fake `gh`."""

from __future__ import annotations

import itertools
import json
import shutil
import subprocess
import threading
import time
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest
import test_pull_request as pr

sdlc, board = pr.sdlc, pr.board
fake, remote = pr.fake, pr.remote
NAME = "001-thing"
APPROVED = {"state": "APPROVED"}
REFUSED = {"state": "CHANGES_REQUESTED"}
PASSED = [{"status": "COMPLETED", "conclusion": "SUCCESS"}]
RUNNING = [{"status": "IN_PROGRESS", "conclusion": ""}]
FAILED = [{"status": "COMPLETED", "conclusion": "FAILURE"}]


# ---------------------------------------------------------------- the tracker


@pytest.mark.parametrize(
    "more, approved, refused, behind",
    [
        ({}, False, False, False),
        ({"latestReviews": [APPROVED]}, True, False, False),
        ({"latestReviews": [APPROVED, REFUSED]}, False, True, False),
        ({"latestReviews": [APPROVED], "reviewDecision": ""}, True, False, False),
        ({"latestReviews": [APPROVED], "reviewDecision": "REVIEW_REQUIRED"}, False, False, False),
        ({"latestReviews": [APPROVED], "reviewDecision": "APPROVED"}, True, False, False),
        ({"reviewDecision": "CHANGES_REQUESTED"}, False, True, False),
        ({"mergeStateStatus": "BEHIND"}, False, False, True),
        ({"mergeStateStatus": "BLOCKED"}, False, False, False),
    ],
)
def test_proposal_says_whether_it_is_approved_refused_or_behind(
    tmp_path, fake, more, approved, refused, behind
) -> None:
    """R1: from the same one call; with no review required the reviews themselves decide."""
    tracker = pr._tracker(tmp_path)
    n = tracker.propose(pr.CHANGE)["number"]
    fake.pr(n, **more)
    before = len(fake.ran("pr"))
    out = tracker.proposal(n)
    got = (out["approved"], out["changes_requested"], out["behind"])
    assert got == (approved, refused, behind)
    assert len(fake.ran("pr")) == before + 1


@pytest.mark.real_gh
def test_a_proposal_that_times_out_or_won_t_start_is_unknown(tmp_path, fake, monkeypatch) -> None:
    """R5: given a limit, a hanging `gh` is `unknown` with why, as one that can't be run is."""
    tracker = pr._tracker(tmp_path)
    n = tracker.propose(pr.CHANGE)["number"]
    held = tmp_path / "held"
    held.write_text("", encoding="utf-8")
    limit = 0.5  # 670 R20
    with monkeypatch.context() as m:
        m.setenv("FAKE_GH_HOLD_PR", str(held))
        out = tracker.proposal(n, timeout=limit)
        assert out["state"] == "unknown" and f"timed out after {limit:.0f}s" in out["why"], out
        listed = tracker.open_proposals("main", 5, limit)
        assert listed["open"] == [] and f"timed out after {limit:.0f}s" in listed["why"], listed
    monkeypatch.setenv("PATH", str(tmp_path / "nowhere"))
    out = tracker.proposal(n)
    assert out["state"] == "unknown" and out["why"], out
    assert out.keys() >= {"approved", "changes_requested", "behind"}


def _theirs(number: int, branch: str, **more) -> dict:
    """A teammate's open pull request, as the fake keeps one."""
    return {
        "number": number, "id": f"PR_{number}", "url": f"https://github.com/o/r/pull/{number}",
        "state": "OPEN", "headRefName": branch, "baseRefName": "main", "isCrossRepository": False,
        "title": branch, "body": "", "headRefOid": "abc", "mergeCommit": None, "latestReviews": [],
        "comments": [], "statusCheckRollup": [], "mergeable": "MERGEABLE",
        "autoMergeRequest": {"mergeMethod": "REBASE"}, **more,
    }  # fmt: skip


def test_the_open_ones_into_the_base_are_listed_in_one_call(tmp_path, fake) -> None:
    """R12: the open ones into the base branch, newest first, in `proposal()`'s shape with the
    branch and title; a listing cut at its limit says so. 784 R1: a fork's is listed too, marked
    `fork`, from the same one call."""
    fake.set(prs=[
        _theirs(1, "012-sort", title="Sort the drafts", latestReviews=[APPROVED]),
        _theirs(2, "013-fork", isCrossRepository=True),
        _theirs(3, "014-shut", state="CLOSED"),
        _theirs(4, "015-other", baseRefName="next"),
        _theirs(5, "016-tags", mergeStateStatus="BEHIND"),
    ])  # fmt: skip
    tracker = pr._tracker(tmp_path)
    out = tracker.open_proposals("main", 100, 5)
    assert [p["branch"] for p in out["open"]] == ["016-tags", "013-fork", "012-sort"]
    assert [p["fork"] for p in out["open"]] == [False, True, False]
    assert (out["more"], out["why"]) == (False, None) and len(fake.ran("pr")) == 1
    one = out["open"][2]
    assert one["title"] == "Sort the drafts" and one["approved"] is True
    alone = tracker.proposal(1)
    assert {k: one[k] for k in alone} == alone
    # Three are open into the base, the fork's among them: exactly at the limit is not cut.
    assert tracker.open_proposals("main", 3, 5)["more"] is False
    cut = tracker.open_proposals("main", 2, 5)
    assert cut["more"] is True and [p["branch"] for p in cut["open"]] == ["016-tags", "013-fork"]


@pytest.mark.parametrize(
    "author, bot",
    [
        ({"login": "drafts-helper", "is_bot": True}, True),
        ({"login": "app/dependabot", "is_bot": False}, True),
        ({"login": "drafts-ci[bot]"}, True),
        ({"login": "ana", "is_bot": False}, False),
    ],
    ids=["is_bot", "app login", "bot login", "a person"],
)
def test_a_listing_says_who_wrote_each(tmp_path, fake, author, bot) -> None:
    """784 R1: each entry's author and whether it is a bot's, a draft, waiting on a required
    review, and the method its auto-merge is on by; none read as another kind."""
    fake.set(prs=[
        _theirs(1, "bump-drafts-lib", author=author, isDraft=True,
                reviewDecision="REVIEW_REQUIRED", autoMergeRequest={"mergeMethod": "SQUASH"}),
        _theirs(2, "sort-drafts", author=None),
    ])  # fmt: skip
    out = pr._tracker(tmp_path).open_proposals("main", 100, 5)
    plain, one = out["open"]
    assert (one["author"], one["bot"]) == (author["login"], bot)
    assert (one["draft"], one["review_required"], one["auto_method"]) == (True, True, "SQUASH")
    assert (plain["author"], plain["bot"], plain["draft"]) == (None, False, False)
    assert (plain["review_required"], plain["auto_method"]) == (False, "REBASE")
    assert len(fake.ran("pr")) == 1


def test_a_listing_that_fails_says_why(tmp_path, fake, monkeypatch) -> None:
    """R12, R18: never an empty listing that reads as nothing open."""
    monkeypatch.setenv("FAKE_GH_FAIL_PR", "list")
    out = pr._tracker(tmp_path).open_proposals("main", 5, 5)
    assert out["open"] == [] and out["more"] is False and "boom" in out["why"]


TOKENS = ("GH_TOKEN", "GITHUB_TOKEN", "GH_ENTERPRISE_TOKEN", "GITHUB_ENTERPRISE_TOKEN")


def _no_tokens(monkeypatch) -> None:
    for name in TOKENS:
        monkeypatch.delenv(name, raising=False)


def test_a_listing_says_which_forks_are_the_person_s_own(tmp_path, fake, monkeypatch) -> None:
    """797: a person's fork's says `mine`, by the login `gh` keeps for the pull request's host,
    compared without case and read once; a bot's, the repo's own and one with no author say
    nothing. GitHub is asked nothing more: the one other call reads `gh`'s own config."""
    _no_tokens(monkeypatch)
    monkeypatch.setenv("FAKE_GH_USER", "Ana")
    fake.set(prs=[
        _theirs(1, "share-drafts", author=ANA, isCrossRepository=True),
        _theirs(2, "sort-drafts", author={"login": "bo"}, isCrossRepository=True),
        _theirs(3, "bump", author=BOT, isCrossRepository=True),
        _theirs(4, "tags", author=ANA),
        _theirs(5, "nobody", author=None, isCrossRepository=True),
    ])  # fmt: skip
    out = pr._tracker(tmp_path).open_proposals("main", 100, 5)
    mine = {p["number"]: p.get("mine", "unknown") for p in out["open"]}
    assert mine == {1: True, 2: False, 3: "unknown", 4: "unknown", 5: "unknown"}, mine
    others = [c for c in fake()["calls"] if c[:1] != ["config"]]
    assert [c[:2] for c in others] == [["pr", "list"]]
    assert fake.ran("config") == [["config", "get", "user", "--host", "github.com"]]


def test_no_person_s_fork_reads_no_login(tmp_path, fake, monkeypatch) -> None:
    """797: with no person's fork listed, `gh` is asked nothing beyond the listing."""
    _no_tokens(monkeypatch)
    fake.set(
        prs=[_theirs(1, "tags", author=ANA), _theirs(2, "bump", author=BOT, isCrossRepository=True)]
    )
    pr._tracker(tmp_path).open_proposals("main", 100, 5)
    assert fake.ran("config") == []


@pytest.mark.parametrize(
    "env, url, read",
    [
        ({"GH_TOKEN": "t"}, "https://github.com/o/r/pull/1", False),
        ({"GITHUB_TOKEN": "t"}, "https://github.com/o/r/pull/1", False),
        ({"GH_ENTERPRISE_TOKEN": "t"}, "https://git.example.org/o/r/pull/1", False),
        ({"GITHUB_ENTERPRISE_TOKEN": "t"}, "https://git.example.org/o/r/pull/1", False),
        ({"FAKE_GH_FAIL_CONFIG": "fail"}, "https://github.com/o/r/pull/1", True),
        ({"FAKE_GH_USER": ""}, "https://github.com/o/r/pull/1", True),
    ],
    ids=["GH_TOKEN", "GITHUB_TOKEN", "GH_ENTERPRISE_TOKEN", "GITHUB_ENTERPRISE_TOKEN",
         "gh fails", "no login kept"],
)  # fmt: skip
def test_a_login_that_can_t_be_told_leaves_mine_out(
    tmp_path, fake, monkeypatch, env, url, read
) -> None:
    """797: a token `gh` would use for the host may be another account's, so no login is read;
    a failed or empty read is unknown too, and the listing is still given."""
    _no_tokens(monkeypatch)
    monkeypatch.setenv("FAKE_GH_USER", "ana")
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    fake.set(prs=[_theirs(1, "share-drafts", author=ANA, isCrossRepository=True, url=url)])
    out = pr._tracker(tmp_path).open_proposals("main", 100, 5)
    assert out["why"] is None and [p["number"] for p in out["open"]] == [1]
    assert "mine" not in out["open"][0], out
    assert bool(fake.ran("config")) is read


@pytest.mark.parametrize(
    "env, host",
    [({"GH_ENTERPRISE_TOKEN": "t"}, "github.com"), ({"GH_TOKEN": "t"}, "git.example.org")],
    ids=["an enterprise token on github.com", "a github.com token on a server"],
)
def test_a_token_for_another_host_still_reads_the_login(tmp_path, fake, monkeypatch, env, host):
    """797: a token `gh` would use only for another host leaves this one's login read."""
    _no_tokens(monkeypatch)
    monkeypatch.setenv("FAKE_GH_USER", "ana")
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    url = f"https://{host}/o/r/pull/1"
    fake.set(prs=[_theirs(1, "share-drafts", author=ANA, isCrossRepository=True, url=url)])
    (one,) = pr._tracker(tmp_path).open_proposals("main", 100, 5)["open"]
    assert one["mine"] is True
    assert fake.ran("config") == [["config", "get", "user", "--host", host]]


def test_a_slow_login_read_is_unknown_and_within_the_listing_s_time(
    tmp_path, fake, monkeypatch
) -> None:
    """797: the read is given only the time the listing has left, and one that runs past it
    is unknown, never a failed listing."""
    _no_tokens(monkeypatch)
    tracker = pr._tracker(tmp_path)
    fake.set(prs=[_theirs(1, "share-drafts", author=ANA, isCrossRepository=True)])
    given, own = [], type(tracker)._gh

    def slow(self, *args, stdin=None, timeout=None):
        if args[:1] == ("config",):
            given.append(timeout)
            raise subprocess.TimeoutExpired(["gh", *args], timeout)
        return own(self, *args, stdin=stdin, timeout=timeout)

    monkeypatch.setattr(type(tracker), "_gh", slow)
    out = tracker.open_proposals("main", 100, 5)
    assert out["why"] is None and "mine" not in out["open"][0]
    assert len(given) == 1 and isinstance(given[0], float) and 0 < given[0] <= 5, given


# ---------------------------------------------------------------- the words

ENTRY = {"number": 7, "url": "https://github.com/o/r/pull/7", "pushed": "a",
         "seen": {"state": "open"}}  # fmt: skip
READ = {"state": "open", "approvals": 0, "approved": False, "changes_requested": False,
        "checks": "none", "mergeable": "mergeable", "behind": False, "auto_merge": True,
        "why": None}  # fmt: skip
WAIT = "/sdlc:close 001 once it has merged"
# Each thing a reading can say that has a step of its own: the reading, the fact in the line and
# the step, the one that wins first.
STEPS = [
    ({"mergeable": "conflicting"}, "conflicts with its base",
     ": /sdlc:ship 001, then /sdlc:close 001"),
    ({"changes_requested": True}, "changes requested",
     ": make them, then /sdlc:ship 001 and /sdlc:close 001"),
    ({"checks": "failing"}, "checks failing",
     ": fix them, then /sdlc:ship 001 and /sdlc:close 001"),
    ({"behind": True}, "behind its base", ": /sdlc:close 001 brings it up to date"),
    ({"auto_merge": False}, "auto-merge is off",
     ": once approved, Rebase and merge on GitHub, then /sdlc:close 001"),
    ({"approvals": 1}, "in review, approved by 1 so far", f": {WAIT}"),
]  # fmt: skip


def _words(reading: dict | None, entry: dict = ENTRY, behind: int | None = None) -> str:
    return sdlc.proposal_said(NAME, entry, behind, reading)["said"]


@pytest.mark.portable
@pytest.mark.parametrize("first, second", list(itertools.combinations(range(len(STEPS)), 2)))
def test_every_fact_is_listed_and_one_step_named(first, second) -> None:
    """R2: each pair, whichever comes first: both facts, and the first one's step alone."""
    (one, fact, step), (two, other, _) = STEPS[first], STEPS[second]
    said = _words({**READ, **one, **two})
    facts, _, named = said.partition(": ")
    if "changes requested" in facts and "approved by 1" in other:
        other = "approved by 1"  # refused by another: never `in review`
    assert fact in facts and other in facts, said
    assert f": {named}" == step, said


@pytest.mark.portable
def test_a_count_of_what_it_is_behind_is_said() -> None:
    """The count this checkout can make is given, whether or not GitHub says it is behind."""
    for more in ({}, {"behind": True}):
        said = _words({**READ, **more}, behind=3)
        assert said == "in review, behind its base by 3: /sdlc:close 001 brings it up to date"


@pytest.mark.portable
def test_a_merge_by_hand_waits_for_the_approval_or_the_checks_it_lacks() -> None:
    """R1: with auto-merge off a person merges it, and only once it can be."""
    off = {**READ, "auto_merge": False, "approvals": 1, "approved": True}
    by_hand = "Rebase and merge on GitHub, then /sdlc:close 001"
    assert _words({**off, "checks": "passing"}).endswith(f"auto-merge is off: {by_hand}")
    assert _words({**off, "checks": "pending"}).endswith(f": once its checks pass, {by_hand}")


@pytest.mark.portable
@pytest.mark.parametrize("state", ["open", "merged", "closed", "unknown", "unread"])
@pytest.mark.parametrize(
    "entry",
    [
        {k: v for k, v in ENTRY.items() if k != "number"},
        {**ENTRY, "seen": {"state": "merged", "problem": "shape"}},
        {**ENTRY, "seen": {"state": "open", "problem": "conflict"}},
    ],
    ids=["no number", "shape", "conflict"],
)
def test_what_only_close_knows_still_shows(entry, state) -> None:
    """R3: today's words, whatever GitHub says of it now."""
    assert _words({**READ, "state": state, "why": "boom"}, entry) == _words(None, entry)


@pytest.mark.portable
@pytest.mark.parametrize("seen", [{"state": "open"}, {"state": "merged"}, {"state": "closed"}])
def test_an_unknown_reading_keeps_close_s_words(seen) -> None:
    """R5, R6: with why it isn't known, after the words close's own reading gives."""
    entry = {**ENTRY, "seen": seen}
    own = _words(None, entry)
    failed = {"state": "unknown", "why": "boom"}
    assert _words(failed, entry) == f"{own} (GitHub couldn't be read: boom)"
    assert _words({"state": "unread"}, entry) == f"{own} (not read yet)"
    # A pull request reopened, or merged, since close last read it reads as it is now.
    assert _words(READ, entry) == f"in review: {WAIT}"
    assert _words({**READ, "state": "merged"}, entry) == "merged: /sdlc:close 001 finishes it"


# ---------------------------------------------------------------- how often GitHub is asked

CACHE = "sdlc-pull-requests.json"


@pytest.fixture
def proposed(tmp_path, fake, remote, capsys, monkeypatch) -> Path:
    """A repo whose change 001 close has just proposed."""
    root = pr._repo(tmp_path)
    pr._proposed(root, capsys, monkeypatch)
    return root


def _status(root: Path, capsys, monkeypatch, *args: str) -> str:
    """What `status` prints."""
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", *(args or ["status"])])
    capsys.readouterr()
    assert sdlc.main() == 0
    return capsys.readouterr().out


def _line(root: Path, capsys, monkeypatch, ident: str = "001") -> str:
    """The change's line in `status`, what follows its arrow."""
    shown = _status(root, capsys, monkeypatch)
    (line,) = [ln for ln in shown.splitlines() if ln.startswith(f"    {ident}  ")]
    return line.partition("→ ")[2]


def _views(fake) -> int:
    return len(fake.ran("pr", "view"))


def _lists(fake) -> int:
    """How often the open pull requests were listed: close's own look at one branch isn't one."""
    return len([c for c in fake.ran("pr", "list") if "--head" not in c])


def _aged(root: Path, seconds: float) -> None:
    """Date every cached reading, the listing's too, `seconds` before now."""
    path = root / ".git" / CACHE
    data = json.loads(path.read_text(encoding="utf-8"))
    at = datetime.now(UTC) - timedelta(seconds=seconds)
    for one in [*data["changes"].values(), data["listing"]]:
        one["checked"] = at.isoformat(timespec="seconds")
    path.write_text(json.dumps(data), encoding="utf-8")


def _entry_seen(root: Path, **seen) -> None:
    """Lay `seen` on what close's record says it last saw."""
    record = pr._record(root)
    record[NAME]["seen"].update(seen)
    (root / ".git" / "sdlc-proposals.json").write_text(json.dumps(record), encoding="utf-8")


def _held(tmp_path: Path, monkeypatch) -> Path:
    """Have every `gh pr` call hang while the file this gives exists."""
    held = tmp_path / "held"
    held.write_text("", encoding="utf-8")
    monkeypatch.setenv("FAKE_GH_HOLD_PR", str(held))
    return held


def _settled() -> None:
    """Wait for the board's own reading, begun by a poll, to end."""
    ends = time.monotonic() + 60
    while board._PULLS_READING:
        assert time.monotonic() < ends, "the board's reading never ended"
        time.sleep(0.01)


def _poll(root: Path) -> dict:
    """Change 001's card, as one poll of the board gives it."""
    code, body, _ = board.route(root, "/state.json")
    assert code == 200
    (card,) = [c for c in json.loads(body)["changes"] if c["id"] == "001"]
    return card


def _card(root: Path) -> dict:
    """The card once the reading a poll began is in."""
    _poll(root)
    _settled()
    return _poll(root)


def _asks(m) -> list[int]:
    """Each pull request the tracker is asked for from here on."""
    seen, github = [], sdlc._tracker_module("github").Tracker
    proposal = github.proposal

    def asked(self, ref, timeout=None):
        seen.append(ref)
        return proposal(self, ref, timeout)

    m.setattr(github, "proposal", asked)
    return seen


# R1's table: what the fake says of the pull request, and the line for change 001.
BY_HAND = "Rebase and merge on GitHub, then /sdlc:close 001"
MENDED = "then /sdlc:ship 001 and /sdlc:close 001"
ROWS = [
    ({}, f"in review: {WAIT}"),
    ({"latestReviews": [APPROVED] * 2, "statusCheckRollup": PASSED},
     f"approved by 2, checks passing: {WAIT}"),
    ({"latestReviews": [APPROVED], "reviewDecision": "REVIEW_REQUIRED"},
     f"in review, approved by 1 so far: {WAIT}"),
    ({"statusCheckRollup": RUNNING}, f"in review, checks running: {WAIT}"),
    ({"latestReviews": [REFUSED]}, f"changes requested: make them, {MENDED}"),
    ({"statusCheckRollup": FAILED}, f"in review, checks failing: fix them, {MENDED}"),
    ({"mergeable": "CONFLICTING"},
     "in review, conflicts with its base: /sdlc:ship 001, then /sdlc:close 001"),
    ({"mergeStateStatus": "BEHIND"},
     "in review, behind its base: /sdlc:close 001 brings it up to date"),
    ({"autoMergeRequest": None, "latestReviews": [APPROVED], "statusCheckRollup": PASSED},
     f"approved by 1, checks passing, auto-merge is off: {BY_HAND}"),
    ({"state": "MERGED"}, "merged: /sdlc:close 001 finishes it"),
    ({"state": "CLOSED"},
     "pull request closed: /sdlc:drop 001 ends it, or reopen it, then /sdlc:close 001"),
]  # fmt: skip


@pytest.mark.parametrize("more, said", ROWS, ids=[said.partition(":")[0] for _, said in ROWS])
def test_both_places_say_what_github_says(proposed, fake, capsys, monkeypatch, more, said) -> None:
    """R1: the same words and the link in `status` and on the card, from the cache and from the
    board's own reading. R11: the card's column and needs are those with no reading at all."""
    one = fake()["prs"][0]
    fake.pr(one["number"], **more)
    with monkeypatch.context() as m:
        m.setattr(board, "pull_readings", lambda *_: {})
        bare = _poll(proposed)
    assert _line(proposed, capsys, monkeypatch) == f"{said}  {one['url']}"
    was = _views(fake)
    cached = _poll(proposed)
    assert _views(fake) == was, "the board took status's reading"
    (proposed / ".git" / CACHE).unlink()
    board._PULLS.clear()
    for card in (cached, _card(proposed)):
        assert card["proposal"] == {"said": said, "url": one["url"]} and card["next"] == said
        assert card["column"] == bare["column"] == "landing" and card["needs"] == bare["needs"]
    assert _views(fake) == was + 1


def test_status_asks_once_an_interval(
    proposed, tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R4: a reading serves until it is `PR_EVERY` old, is dated ahead, or close pushed again."""
    every = sdlc.pr_reading.PR_EVERY
    assert (every, sdlc.pr_reading.PR_TIMEOUT, sdlc.pr_reading.PR_LIMIT) == (300, 10, 100)
    was, lists = _views(fake), _lists(fake)
    first = _line(proposed, capsys, monkeypatch)
    assert first.startswith("in review: ") and _views(fake) == was + 1
    assert _line(proposed, capsys, monkeypatch) == first and _views(fake) == was + 1
    assert _lists(fake) == lists + 1, "and one listing"
    _entry_seen(proposed, at="2026-01-01T00:00:00+00:00")  # close read it long before
    _aged(proposed, every - 60)
    assert _line(proposed, capsys, monkeypatch) == first and _views(fake) == was + 1
    assert _lists(fake) == lists + 1
    for n, seconds in enumerate((every + 1, -3600), 2):
        _aged(proposed, seconds)
        assert _line(proposed, capsys, monkeypatch) == first and _views(fake) == was + n
        assert _lists(fake) == lists + n
    pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")
    pr._yes(proposed, "001", capsys, monkeypatch)
    was = _views(fake)
    _line(proposed, capsys, monkeypatch)
    _line(proposed, capsys, monkeypatch)
    assert _views(fake) == was + 1, "a new head is read once"


def _raises(m, tmp_path: Path) -> None:
    def proposal(self, ref, timeout=None):
        raise RuntimeError("no\n  network")

    m.setattr(sdlc._tracker_module("github").Tracker, "proposal", proposal)


def _hangs(m, tmp_path: Path) -> None:
    _held(tmp_path, m)
    m.setattr(sdlc.pr_reading, "PR_TIMEOUT", 1)


def _missing(m, tmp_path: Path) -> None:
    """A PATH that holds git and no `gh`."""
    only = tmp_path / "only-git"
    if not only.exists():
        only.mkdir()
        (only / "git").symlink_to(shutil.which("git"))
    m.setenv("PATH", str(only))


FAILURES = {
    "fails": (lambda m, tmp_path: m.setenv("FAKE_GH_FAIL_PR", "view"), "boom"),
    "raises": (_raises, "the tracker's proposal() raised RuntimeError: no network"),
    "hangs": (_hangs, "gh pr view timed out after 1s"),
    "missing": (_missing, "gh isn't installed"),
}


@pytest.mark.parametrize("how", FAILURES)
@pytest.mark.real_gh
def test_a_failed_reading_is_said_and_kept(
    proposed, tmp_path, fake, capsys, monkeypatch, how
) -> None:
    """R5: close's words and why, on one line; asked again only once it is `PR_EVERY` old."""
    fail, why = FAILURES[how]
    url = pr._record(proposed)[NAME]["url"]
    said = f"waiting on review: {WAIT} (GitHub couldn't be read: {why})  {url}"
    with monkeypatch.context() as m:
        fail(m, tmp_path)
        assert _line(proposed, capsys, monkeypatch) == said
    was = _views(fake)  # it would be read now, and isn't until the interval is out
    assert _line(proposed, capsys, monkeypatch) == said and _views(fake) == was
    _entry_seen(proposed, at="2026-01-01T00:00:00+00:00")
    _aged(proposed, sdlc.pr_reading.PR_EVERY + 1)
    assert _line(proposed, capsys, monkeypatch).startswith("in review: ")
    # And the board, with nothing cached: the same words, a 200 each time, and one ask.
    (proposed / ".git" / CACHE).unlink()
    was = _views(fake)
    with monkeypatch.context() as m:
        fail(m, tmp_path)
        asks = _asks(m)
        card = _card(proposed)
        assert f"{card['proposal']['said']}  {url}" == said
        for _ in range(3):
            assert board.route(proposed, "/state.json")[0] == 200
            _settled()
    assert len(asks) == (0 if how == "missing" else 1) and _views(fake) <= was + 1


@pytest.mark.parametrize("text", ["{", "[]", '{"changes": {"001-thing": 3}}', '{"changes": []}'])
def test_a_cache_that_won_t_parse_is_read_again(proposed, fake, capsys, monkeypatch, text) -> None:
    """R5: as if there were none, once."""
    (proposed / ".git" / CACHE).write_text(text, encoding="utf-8")
    was = _views(fake)
    for _ in range(2):
        assert _line(proposed, capsys, monkeypatch).startswith("in review: ")
    assert _views(fake) == was + 1


@pytest.mark.real_gh
def test_every_read_of_a_run_shares_one_limit(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R6: three proposed changes and a hanging `gh`: the first spends the limit, the others are
    marked, and are read first next time."""
    root = pr._repo(tmp_path)
    for slug in ("thing", "second", "third"):
        pr._proposed(root, capsys, monkeypatch, slug)
    held = _held(tmp_path, monkeypatch)
    # The one limit, spent by the first read: told by the one view asked, never a clock (670 R20).
    limit, was = 0.5, _views(fake)
    monkeypatch.setattr(sdlc.pr_reading, "PR_TIMEOUT", limit)
    shown = _status(root, capsys, monkeypatch)
    assert _views(fake) == was + 1
    said = f"(GitHub couldn't be read: gh pr view timed out after {limit:.0f}s)"
    assert shown.count(said) == 1, shown
    assert shown.count("once it has merged (not read yet)") == 2, shown
    assert "■ On the remote: 0\n    GitHub's open pull requests aren't read yet\n" in shown, shown
    assert _lists(fake) == 0
    held.unlink()
    monkeypatch.setattr(sdlc.pr_reading, "PR_TIMEOUT", 10)
    shown = _status(root, capsys, monkeypatch)
    assert _views(fake) == was + 3 and shown.count("→ in review: ") == 2, shown
    assert _lists(fake) == 1 and "■ On the remote" not in shown
    assert shown.count("couldn't be read") == 1


@pytest.mark.portable
def test_the_least_recently_read_is_asked_first() -> None:
    """R6: one never read comes first, then the oldest; a fresh one isn't asked at all."""
    now = datetime.now(UTC)

    def at(ago: int) -> dict:
        when = (now - timedelta(seconds=ago)).isoformat(timespec="seconds")
        return {"number": 7, "pushed": "a", "checked": when, "reading": READ}

    held = {"001-a": at(400), "002-b": at(900), "003-c": at(10)}
    asked = dict.fromkeys([*held, "004-d"], ENTRY)
    assert sdlc.pr_reading.due(asked, held) == ["004-d", "002-b", "001-a"]


def test_the_record_stays_close_s(proposed, fake, capsys, monkeypatch) -> None:
    """R7: `status` writes nothing of close's, close never names the cache, and a reading older
    than close's own is neither shown nor made again."""
    record = proposed / ".git" / "sdlc-proposals.json"
    before = record.read_bytes()
    _line(proposed, capsys, monkeypatch)
    assert record.read_bytes() == before
    for name in ("closing.py", "land_change.py"):
        closing = (pr.ROOT / "scripts" / name).read_text(encoding="utf-8")
        assert not [w for w in ("pr_reading", "PR_CACHE", CACHE) if w in closing], name
    was = _views(fake)
    _aged(proposed, 60)
    _entry_seen(proposed, at=datetime.now(UTC).isoformat(timespec="seconds"))
    line = _line(proposed, capsys, monkeypatch)
    assert line.startswith(f"waiting on review: {WAIT}  https://"), line
    assert _views(fake) == was


# ---------------------------------------------------------------- teammates' pull requests

THEIRS = "012-sort-drafts"
GOOD = {"latestReviews": [APPROVED], "statusCheckRollup": PASSED}


def _opened(fake, *theirs: dict) -> None:
    """These pull requests of a teammate's, open beside what is."""
    fake.set(prs=[*fake()["prs"], *theirs])


def _section(root: Path, capsys, monkeypatch) -> list[str]:
    """`status`'s `■ On the remote`, its count first; [] when it isn't printed."""
    shown = _status(root, capsys, monkeypatch)
    return shown.partition("■ On the remote: ")[2].split("\n\n")[0].splitlines()


def _on_remote(tmp_path: Path, remote: Path, branch: str, subject: str = "Work") -> None:
    """A teammate's `branch` pushed, its tip `subject`: nothing here has fetched it."""
    clone = tmp_path / "theirs"
    if not clone.exists():
        pr._teammate(tmp_path, remote)
    pr._git(clone, "push", "-q", "origin", f"origin/main:refs/heads/{branch}")
    pr._push_theirs(clone, branch, {f"{branch}.txt": "x\n"}, subject)


def _folder_here(root: Path, tmp_path: Path, remote: Path) -> None:
    (root / ".sdlc" / "work" / THEIRS).mkdir()


def _worktree_here(root: Path, tmp_path: Path, remote: Path) -> None:
    pr._git(root, "worktree", "add", "-q", "-b", THEIRS, f".claude/worktrees/{THEIRS}")
    (root / ".claude" / "worktrees" / THEIRS / ".sdlc" / "work" / THEIRS).mkdir()


def _closed_here(root: Path, tmp_path: Path, remote: Path) -> None:
    pr._git(root, "commit", "-q", "--allow-empty", "-m", f"Close {THEIRS}")


def _dropped_on_the_remote(root: Path, tmp_path: Path, remote: Path) -> None:
    clone = pr._teammate(tmp_path, remote)
    pr._push_theirs(clone, "main", {"x.txt": "x\n"}, f"Drop {THEIRS}")
    pr._git(root, "fetch", "-q", "origin", "main")


def _ends_in_its_close(root: Path, tmp_path: Path, remote: Path) -> None:
    _on_remote(tmp_path, remote, THEIRS, f"Close {THEIRS}")
    pr._git(root, "fetch", "-q", "origin")


def _from_a_fork(root: Path, tmp_path: Path, remote: Path) -> dict:
    return {"fork": True}


def _other_at_its_number(root: Path, tmp_path: Path, remote: Path) -> None:
    (root / ".sdlc" / "work" / "012-other-drafts").mkdir()


# R13's ways out, each with the branch the pull request is on and whether it is shown; a way that
# gives a dict lays it on the listed pull request.
WAYS = {
    "a teammate's": (THEIRS, None, True),
    "its tip a Close commit": (THEIRS, _ends_in_its_close, True),
    "not a change's name": ("sort-drafts", None, False),
    "two digits": ("12-sort-drafts", None, False),
    "a folder here": (THEIRS, _folder_here, False),
    "a worktree here": (THEIRS, _worktree_here, False),
    "closed on the base here": (THEIRS, _closed_here, False),
    "dropped on the remote's base": (THEIRS, _dropped_on_the_remote, False),
    "from a fork": (THEIRS, _from_a_fork, False),
    "its number another change's": (THEIRS, _other_at_its_number, False),
}


@pytest.mark.parametrize("way", WAYS)
def test_which_pull_requests_are_a_teammate_s(tmp_path, fake, remote, way) -> None:
    """R13: a change's branch, with no folder here and no end on the base branch."""
    branch, prepare, shows = WAYS[way]
    root = pr._repo(tmp_path)
    more = prepare(root, tmp_path, remote) if prepare else None
    one = {**_said_of(_theirs(12, branch, title="Sort", **GOOD)), **(more or {})}
    listing = {"open": [one], "more": False}
    got = sdlc.remote_proposals(root, sdlc.load_config(root)[0], listing)
    line = {"change": THEIRS, "title": "Sort", "said": "approved by 1, checks passing",
            "url": "https://github.com/o/r/pull/12", "command": "sdlc.py checkout 012"}  # fmt: skip
    assert got == ([line] if shows else [], None)


def test_the_base_s_history_is_read_only_for_one_with_no_folder(proposed, monkeypatch) -> None:
    """The board asks every two seconds, and a repo's own proposed change is always listed: its
    folder settles it, with no walk of the base branch."""
    asked = []
    real = sdlc._ended_on_base
    monkeypatch.setattr(sdlc, "_ended_on_base", lambda *a: asked.append(a) or real(*a))
    cfg, mine = sdlc.load_config(proposed)[0], _said_of(_theirs(1, NAME))
    assert sdlc.remote_proposals(proposed, cfg, {"open": [mine]}) == ([], None) and not asked
    both = {"open": [mine, _said_of(_theirs(12, THEIRS))]}
    found, _ = sdlc.remote_proposals(proposed, cfg, both)
    assert [p["change"] for p in found] == [THEIRS] and len(asked) == 1


def _said_of(one: dict) -> dict:
    """A listed pull request as the tracker gives it."""
    found = sdlc._tracker_module("github").proposal_of(one)
    return {**found, "branch": one["headRefName"], "title": one["title"]}


def test_status_shows_each_on_the_remote(
    proposed, tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R14: one line a branch, by number: one fetched here gains its state and link, one never
    fetched is listed too, and one with no pull request stays as it was."""
    for branch in ("014-tag-drafts", THEIRS):
        _on_remote(tmp_path, remote, branch)
    pr._git(proposed, "fetch", "-q", "origin")
    _on_remote(tmp_path, remote, "013-share-drafts")
    clashing = _theirs(13, "013-share-drafts", mergeable="CONFLICTING")
    _opened(fake, _theirs(12, THEIRS, **GOOD), clashing, _theirs(15, "topic"))
    assert _section(proposed, capsys, monkeypatch) == [
        "3",
        f"    {THEIRS}  approved by 1, checks passing → sdlc.py checkout 012  "
        "https://github.com/o/r/pull/12",
        "    013-share-drafts  in review, conflicts with its base → sdlc.py checkout 013  "
        "https://github.com/o/r/pull/13",
        "    014-tag-drafts → sdlc.py checkout 014",
    ]


def test_one_is_nobody_s_open_work_here(proposed, fake, capsys, monkeypatch) -> None:
    """R16: `status` is what it is without it, but for its section, and no rule of a change's
    column or needs is asked of it."""
    bare = _status(proposed, capsys, monkeypatch)
    assert "■ On the remote" not in bare
    (proposed / ".git" / CACHE).unlink()
    _opened(fake, _theirs(12, THEIRS, **GOOD))
    asked = []
    for name in ("column", "needs_of"):
        real = getattr(sdlc, name)
        monkeypatch.setattr(sdlc, name, lambda r, real=real: asked.append(r) or real(r))
    shown = _status(proposed, capsys, monkeypatch)
    before, _, rest = shown.partition("\n■ On the remote: 1\n")
    assert rest and before + rest.partition("\n")[2] == bare
    assert asked and {r["id"] for r in asked} == {"001"}


def test_a_listing_that_can_t_be_read_or_was_cut_says_so(
    proposed, tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R18: in the section, with the reason, what is known of the branches still listed; and R5, a
    failed listing is asked again only once it is `PR_EVERY` old. 784 R10: the reason is said once
    in all, and a cut listing still shows the pull requests no change owns that it holds."""
    _on_remote(tmp_path, remote, THEIRS)
    pr._git(proposed, "fetch", "-q", "origin")
    _opened(fake, _theirs(12, THEIRS, **GOOD), _theirs(13, "013-share-drafts"))
    plain = f"    {THEIRS} → sdlc.py checkout 012"
    failed = "    GitHub's open pull requests couldn't be read: boom"
    with monkeypatch.context() as m:
        m.setenv("FAKE_GH_FAIL_PR", "list")
        assert _section(proposed, capsys, m) == ["1", plain, failed]
    was = _lists(fake)
    assert _section(proposed, capsys, monkeypatch) == ["1", plain, failed]
    assert _status(proposed, capsys, monkeypatch).count(failed.strip()) == 1
    assert _lists(fake) == was
    _aged(proposed, sdlc.pr_reading.PR_EVERY + 1)
    monkeypatch.setattr(sdlc.pr_reading, "PR_LIMIT", 1)
    cut = "    only the newest 1 of GitHub's open pull requests were read"
    shown = _section(proposed, capsys, monkeypatch)
    assert shown[0] == "2" and shown[-1] == cut and shown[1] == plain, shown
    assert _lists(fake) == was + 1
    # The newest is one no change owns: listed in its own section, and the reason said once.
    _opened(fake, _theirs(14, ALONE, author=BOT, autoMergeRequest=None))
    _aged(proposed, sdlc.pr_reading.PR_EVERY + 1)
    whole = _status(proposed, capsys, monkeypatch)
    assert whole.count(cut.strip()) == 1 and _section(proposed, capsys, monkeypatch)[-1] == cut
    listed = _unowned(proposed, capsys, monkeypatch)
    assert listed[0] == "1" and listed[1].startswith("    #14  "), listed
    fake.set(prs=[p for p in fake()["prs"] if p["number"] != 14])
    # With no branch to list, the section is the reason alone.
    pr._git(proposed, "update-ref", "-d", f"refs/remotes/origin/{THEIRS}")
    (proposed / ".git" / CACHE).unlink()
    monkeypatch.setenv("FAKE_GH_FAIL_PR", "list")
    assert _section(proposed, capsys, monkeypatch) == ["0", failed]


def test_the_listing_is_read_with_nothing_proposed_here(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R14: a repo with no proposed change of its own still shows a teammate's; and a tracker that
    lists none shows nothing new."""
    root = pr._repo(tmp_path)
    _opened(fake, _theirs(12, THEIRS))
    assert _section(root, capsys, monkeypatch)[0] == "1" and _views(fake) == 0
    (root / ".git" / CACHE).unlink()
    monkeypatch.delattr(sdlc._tracker_module("github").Tracker, "open_proposals")
    assert _section(root, capsys, monkeypatch) == []
    assert not (root / ".git" / CACHE).exists()


@pytest.mark.parametrize("bad", ["raises", "no listing"])
def test_a_tracker_s_listing_that_breaks_is_said(tmp_path, fake, capsys, monkeypatch, bad) -> None:
    """R5, R18: its bug is an unread listing with why, never a crash in `status`."""

    def listing(self, base, limit, timeout):
        if bad == "raises":
            raise RuntimeError("no\n  network")
        return {"open": None}

    monkeypatch.setattr(sdlc._tracker_module("github").Tracker, "open_proposals", listing)
    why = "raised RuntimeError: no network" if bad == "raises" else "gave no reading"
    (_, line) = _section(pr._repo(tmp_path), capsys, monkeypatch)
    assert line.endswith(f"couldn't be read: the tracker's open_proposals() {why}")


# ---------------------------------------------------------------- the board


@pytest.mark.real_gh
def test_a_poll_never_waits_for_github(proposed, tmp_path, fake, monkeypatch) -> None:
    """R8: with a hanging `gh` each poll answers with close's words, and a later one shows the
    reading once it is in."""
    held = _held(tmp_path, monkeypatch)
    for _ in range(3):
        card = _poll(proposed)
        assert held.exists() and board._PULLS_READING, "answered while the call hangs"
        assert card["proposal"]["said"] == f"waiting on review: {WAIT} (not read yet)"
        assert _elsewhere(proposed) == ([], "GitHub's open pull requests aren't read yet")
    held.unlink()
    _settled()
    assert _poll(proposed)["proposal"]["said"] == f"in review: {WAIT}"
    assert _elsewhere(proposed) == ([], None)


def test_twenty_polls_ask_once(proposed, fake, capsys, monkeypatch) -> None:
    """R9: ten at once and ten after make one call and one listing; and those `status` made since
    serve the board."""
    was, lists = _views(fake), _lists(fake)
    said: list[str] = []
    polls = [
        threading.Thread(target=lambda: said.append(_poll(proposed)["proposal"]["said"]))
        for _ in range(10)
    ]
    for poll in polls:
        poll.start()
    for poll in polls:
        poll.join()
    _settled()
    said += [_poll(proposed)["proposal"]["said"] for _ in range(10)]
    _settled()
    assert len(said) == 20 and said[-1] == f"in review: {WAIT}"
    assert _views(fake) == was + 1 and _lists(fake) == lists + 1
    # Its own reading is out of date, and `status` has made a newer one: that one, and no call.
    mine = board._PULLS[str(sdlc.main_root(proposed))]
    old = datetime.now(UTC) - timedelta(seconds=sdlc.pr_reading.PR_EVERY + 1)
    for key in (NAME, sdlc.pr_reading.LISTING):
        mine[key]["checked"] = old.isoformat(timespec="seconds")
    fake.pr(fake()["prs"][0]["number"], statusCheckRollup=PASSED)
    _opened(fake, _theirs(12, THEIRS))
    _line(proposed, capsys, monkeypatch)
    was, lists = _views(fake), _lists(fake)
    assert _card(proposed)["proposal"]["said"] == f"in review, checks passing: {WAIT}"
    assert [c["change"] for c in _elsewhere(proposed)[0]] == [THEIRS]
    assert _views(fake) == was and _lists(fake) == lists


def test_a_reading_dated_ahead_never_has_the_board_ask_each_time(proposed, fake) -> None:
    """R4, R9: a cache written by a clock ahead of this one isn't taken for the newest."""
    entry = pr._record(proposed)[NAME]
    ahead = (datetime.now(UTC) + timedelta(hours=1)).isoformat(timespec="seconds")
    kept = {"number": entry["number"], "pushed": entry["pushed"], "checked": ahead,
            "reading": {**READ, "state": "merged"}}  # fmt: skip
    (proposed / ".git" / CACHE).write_text(json.dumps({"changes": {NAME: kept}}), encoding="utf-8")
    was = _views(fake)
    for _ in range(3):
        assert _card(proposed)["proposal"]["said"] == f"in review: {WAIT}"
    assert _views(fake) == was + 1


def test_the_board_s_reading_writes_nothing(proposed, fake) -> None:
    """R7, R10: after a refresh of its own, the git common dir, the checkouts and the reports are
    as they were, close's record among them."""
    common = proposed / ".git"

    def held() -> tuple:
        files = {p.relative_to(proposed).as_posix() for p in proposed.rglob("*")}
        kept = {p.name: p.read_bytes() for p in common.iterdir()
                if p.is_file() and p.name != "index"}  # fmt: skip
        trees = [proposed, proposed / ".claude" / "worktrees" / NAME]
        return files, kept, [pr._git(t, "status", "--porcelain", "--ignored") for t in trees]

    before, was, lists = held(), _views(fake), _lists(fake)
    assert "sdlc-proposals.json" in before[1] and not (proposed / ".sdlc" / "reports").exists()
    assert _card(proposed)["proposal"]["said"] == f"in review: {WAIT}"
    assert _views(fake) == was + 1 and _lists(fake) == lists + 1 and held() == before


def _elsewhere(root: Path) -> tuple[list[dict], str | None]:
    """What one poll says is on the remote: the teammates' changes, and why some may be missing."""
    code, body, _ = board.route(root, "/state.json")
    assert code == 200
    st = json.loads(body)
    return st["remote_changes"], st["remote_note"]


def test_the_board_gives_each_teammate_s_change(
    proposed, tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R15: from `status`'s reading and from its own, the same words; a branch with no pull
    request is `status`'s alone."""
    _on_remote(tmp_path, remote, "014-tag-drafts")
    pr._git(proposed, "fetch", "-q", "origin")
    _opened(fake, _theirs(12, THEIRS, title="Sort the drafts", **GOOD))
    line = {"change": THEIRS, "title": "Sort the drafts", "said": "approved by 1, checks passing",
            "url": "https://github.com/o/r/pull/12", "command": "sdlc.py checkout 012"}  # fmt: skip
    _card(proposed)
    assert _elsewhere(proposed) == ([line], None)
    board._PULLS.clear()
    _status(proposed, capsys, monkeypatch)
    was = _lists(fake)
    assert _elsewhere(proposed) == ([line], None) and _lists(fake) == was


def test_the_board_counts_none_as_a_change_here(proposed, fake, monkeypatch) -> None:
    """R16: the changes are what they are without it, and no rule of a change's column or needs is
    asked of it."""

    def changes() -> list[dict]:
        found = json.loads(board.route(proposed, "/state.json")[1])["changes"]
        return [{**c, "touched_ago": None, "opened_ago": None} for c in found]

    _card(proposed)
    bare = changes()
    board._PULLS.clear()
    _opened(fake, _theirs(12, THEIRS, **GOOD))
    _card(proposed)
    asked = []
    for name in ("column", "needs_of"):
        real = getattr(sdlc, name)
        monkeypatch.setattr(sdlc, name, lambda r, real=real: asked.append(r) or real(r))
    assert changes() == bare and len(bare) == 1
    assert asked and {r["id"] for r in asked} == {"001"}
    assert len(_elsewhere(proposed)[0]) == 1


def test_the_board_says_why_some_may_be_missing(proposed, fake, monkeypatch) -> None:
    """R18: a listing that can't be read, and one cut at its limit; R5, one ask for the failed."""
    _opened(fake, _theirs(12, THEIRS), _theirs(13, "topic"))
    was = _lists(fake)
    with monkeypatch.context() as m:
        m.setenv("FAKE_GH_FAIL_PR", "list")
        for _ in range(3):
            _card(proposed)
            failed = "GitHub's open pull requests couldn't be read: boom"
            assert _elsewhere(proposed) == ([], failed)
    assert _lists(fake) == was + 1
    board._PULLS.clear()
    monkeypatch.setattr(sdlc.pr_reading, "PR_LIMIT", 1)
    _card(proposed)
    cut = "only the newest 1 of GitHub's open pull requests were read"
    assert _elsewhere(proposed) == ([], cut)


# ---------------------------------------------------------------- where nothing is read

NO_READING = {
    "land unset": (pr.GITHUB, "status"),
    "land local": (pr.GITHUB + '[git]\nland = "local"\n', "status"),
    "no tracker": ('[archive]\ntarget = "none"\n[git]\nland = "pr"\n', "status"),
    "the command tracker": ('[archive]\ntarget = "command"\n[git]\nland = "pr"\n', "status"),
    "vet": (pr.PR, "vet"),
    "status --json": (pr.PR, "status", "--json"),
}


@pytest.mark.parametrize("case", NO_READING)
def test_nothing_is_read_where_it_isn_t_on(proposed, fake, capsys, monkeypatch, case) -> None:
    """R19: no pull request read, no cache written, and the output what it is with the reading
    taken out, close's own words with no word of GitHub."""
    config, *args = NO_READING[case]
    (proposed / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    was = len(fake.ran("pr"))
    shown = _status(proposed, capsys, monkeypatch, *args)
    with monkeypatch.context() as m:
        m.setattr(sdlc.pr_reading, "for_status", lambda *_: {})
        assert _status(proposed, capsys, monkeypatch, *args) == shown
    if args == ["status"]:
        assert f"→ waiting on review: {WAIT}  https://" in shown, shown
        assert _card(proposed)["proposal"]["said"] == f"waiting on review: {WAIT}"
        assert _elsewhere(proposed) == ([], None) and "■ On the remote" not in shown
    assert len(fake.ran("pr")) == was and not (proposed / ".git" / CACHE).exists()


# ---------------------------------------------------------------- 784: pull requests no change owns

BOT = {"login": "app/dependabot", "is_bot": True}
ANA = {"login": "ana", "is_bot": False}
ALONE = "bump-drafts-lib"


def _listed(number: int, branch: str = ALONE, **more) -> dict:
    """An open pull request as the GitHub tracker lists it, auto-merge off unless `more` says."""
    found = {"autoMergeRequest": None, "author": ANA, **more}
    return sdlc._tracker_module("github").listed_of(_theirs(number, branch, **found))


def _no_git_or_tracker(monkeypatch) -> None:
    def refused(*_a, **_k):
        raise AssertionError("asked git or the tracker")

    for name in ("_git", "tracker", "change_dirs", "_ended_on_base"):
        monkeypatch.setattr(sdlc, name, refused)


def _here(name: str):
    def made(root: Path) -> None:
        (root / ".sdlc" / "work" / name).mkdir()

    return made


def _on_base(subject: str):
    def made(root: Path) -> None:
        pr._git(root, "commit", "-q", "--allow-empty", "-m", subject)

    return made


HOTFIX = "120-hotfix"
# R4's ways: the branch, what the repo holds, and whether the repo's own on it is owned.
OWNED = {
    "a teammate's change": ("012-sort-drafts", None, True),
    "a change here": ("012-sort-drafts", _here("012-sort-drafts"), True),
    "the release's": ("sdlc-release", None, True),
    "a retrospective's": ("sdlc-retro-2026-12-31-abc1234", None, True),
    "setup's": ("sdlc-setup-abc1234", None, True),
    "the register's": ("sdlc-register-abc1234", None, True),
    "no change's name": (ALONE, None, False),
    "its number a change here": (HOTFIX, _here("120-sort-drafts"), False),
    "its number closed on the base": (HOTFIX, _on_base("Close 120-sort-drafts"), False),
    "its number dropped on the base": (HOTFIX, _on_base("Drop 120-sort-drafts"), False),
    "its own change closed": (HOTFIX, _on_base(f"Close {HOTFIX}"), False),
}


@pytest.mark.parametrize("fork", [False, True], ids=["the repo's", "a fork's"])
@pytest.mark.parametrize("way", OWNED)
def test_which_pull_requests_no_change_owns(tmp_path, monkeypatch, way, fork) -> None:
    """784 R4 (D3): the repo's own on the plugin's branch, or a change's that a folder here or a
    teammate's change owns, is left out, a fork's never; one only named like a change, its number
    another's or its change ended, is listed; and `unowned_proposals()` reads nothing but what it
    is given."""
    branch, prepare, owned = OWNED[way]
    root = pr._repo(tmp_path)
    if prepare:
        prepare(root)
    listing = {"open": [_listed(7, branch, isCrossRepository=fork)], "more": False}
    theirs, _ = sdlc.remote_proposals(root, sdlc.load_config(root)[0], listing)
    held = sdlc.owned_changes(root, theirs)
    _no_git_or_tracker(monkeypatch)
    got = sdlc.unowned_proposals(listing, held)
    shown = [p["number"] for p in got["listed"]] + [n for n in got["quiet"].values() if n]
    assert shown == ([] if owned and not fork else [7]), (got, held)


# R5's table: what GitHub says of one, and whether it is counted, and why, or listed.
QUIET = [
    ("a draft", {"isDraft": True, "statusCheckRollup": FAILED}, "draft"),
    ("checks running", {"statusCheckRollup": RUNNING}, "running"),
    ("running but conflicting", {"statusCheckRollup": RUNNING, "mergeable": "CONFLICTING"}, None),
    ("running, changes requested", {"statusCheckRollup": RUNNING, "latestReviews": [REFUSED]},
     None),
    ("merging by rebase", {"autoMergeRequest": {"mergeMethod": "REBASE"},
                           "latestReviews": [APPROVED], "statusCheckRollup": PASSED}, "merging"),
    ("merging by squash", {"autoMergeRequest": {"mergeMethod": "SQUASH"},
                           "reviewDecision": "APPROVED"}, "merging"),
    ("merging, no review needed", {"autoMergeRequest": {"mergeMethod": "MERGE"}}, "merging"),
    ("auto-merge waiting on a required review",
     {"autoMergeRequest": {"mergeMethod": "SQUASH"}, "reviewDecision": "REVIEW_REQUIRED"}, None),
    ("auto-merge but behind", {"autoMergeRequest": {"mergeMethod": "SQUASH"},
                               "reviewDecision": "APPROVED", "mergeStateStatus": "BEHIND"}, None),
    ("auto-merge but failing", {"autoMergeRequest": {"mergeMethod": "SQUASH"},
                                "reviewDecision": "APPROVED", "statusCheckRollup": FAILED}, None),
    ("auto-merge off", {"reviewDecision": "APPROVED"}, None),
]  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize("more, why", [q[1:] for q in QUIET], ids=[q[0] for q in QUIET])
def test_one_that_needs_nobody_yet_is_counted(more, why) -> None:
    """784 R5: a draft, one whose checks are running, and one merging itself are counted by why;
    anything stopped or waiting on someone is listed."""
    got = sdlc.unowned_proposals({"open": [_listed(7, **more)], "more": False}, set())
    counted = [k for k, n in got["quiet"].items() if n]
    outcome = f"counted as {counted[0]}" if counted else "listed" if got["listed"] else "neither"
    assert outcome == (f"counted as {why}" if why else "listed"), got
    assert sum(got["quiet"].values()) + len(got["listed"]) == 1


# R6's table: each state, each kind, and its `step`, whether its `command` is review-pr's, and
# whether it is `yours`.
STATES = {
    "stopped": {"statusCheckRollup": FAILED},
    "not approved": {"reviewDecision": "REVIEW_REQUIRED"},
    "approved, auto-merge off": {"reviewDecision": "APPROVED"},
    "approved, behind": {"reviewDecision": "APPROVED", "mergeStateStatus": "BEHIND",
                         "autoMergeRequest": {"mergeMethod": "SQUASH"}},
}  # fmt: skip
KINDS = {
    "bot": {"author": BOT},
    "fork": {"isCrossRepository": True},
    "member": {},
}
REVIEW = "/sdlc:review-pr 7"
CELLS = {
    ("stopped", "bot"): ("fix or close it on GitHub", None, True),
    ("stopped", "fork"): ("waits on its author", None, False),
    ("stopped", "member"): ("waits on its author", None, False),
    ("not approved", "bot"): (REVIEW, REVIEW, True),
    ("not approved", "fork"): (REVIEW, REVIEW, True),
    ("not approved", "member"): ("waits on review", None, False),
    ("approved, auto-merge off", "bot"): ("merge it on GitHub", None, True),
    ("approved, auto-merge off", "fork"): ("merge it on GitHub", None, True),
    ("approved, auto-merge off", "member"): ("waits on its author to merge it", None, False),
    ("approved, behind", "bot"): ("update its branch on GitHub", None, True),
    ("approved, behind", "fork"): ("update its branch on GitHub", None, True),
    ("approved, behind", "member"): ("waits on its author", None, False),
}


@pytest.mark.portable
@pytest.mark.parametrize("cell", CELLS, ids=[f"{s}, {k}" for s, k in CELLS])
def test_each_unowned_pull_request_s_step(cell) -> None:
    """784 R6: who moves it on, by who wrote it and what GitHub says of it; the only command named
    is review-pr's, and nothing it says calls auto-merge off."""
    state, kind = cell
    one = _listed(7, **STATES[state], **KINDS[kind])
    (got,) = sdlc.unowned_proposals({"open": [one], "more": False}, set())["listed"]
    assert (got["step"], got["command"], got["yours"]) == CELLS[cell], got
    assert got["by"] == kind and got["number"] == 7 and got["url"] == one["url"]
    assert got["said"] == sdlc.proposal_facts({**one, "auto_merge": None})
    assert "auto-merge" not in got["said"]
    if kind == "bot":
        # A bot's from a fork is still a bot's: `by` takes bot first.
        (forked,) = sdlc.unowned_proposals({"open": [{**one, "fork": True}]}, set())["listed"]
        assert (forked["by"], forked["step"]) == ("bot", CELLS[cell][0])


@pytest.mark.portable
@pytest.mark.parametrize("state", STATES)
@pytest.mark.parametrize("mine", [True, False, None], ids=["mine", "theirs", "unknown"])
def test_the_person_s_own_fork_waits_on_review(state, mine) -> None:
    """797: the person's own fork's, before it is approved, waits on review, names no command and
    isn't theirs; anyone else's, or one whose login is unknown, keeps 784's step, as every other
    state does."""
    one = _listed(7, **STATES[state], **KINDS["fork"])
    if mine is not None:
        one["mine"] = mine
    (got,) = sdlc.unowned_proposals({"open": [one], "more": False}, set())["listed"]
    want = CELLS[(state, "fork")]
    if mine and state == "not approved":
        want = ("waits on review", None, False)
    assert (got["step"], got["command"], got["yours"]) == want, got


@pytest.mark.portable
def test_an_older_listing_still_shows() -> None:
    """784 R11: one cached before it, or a host's tracker's, with none of the new keys: no fork, no
    bot, no draft, its auto-merge the rebase it names, and no author `?`."""

    def old(number: int, branch: str = ALONE, **more) -> dict:
        return _said_of(_theirs(number, branch, **more))

    listing = {
        "open": [
            old(1, autoMergeRequest=None),
            old(2, latestReviews=[APPROVED]),
            old(3, "012-sort-drafts", autoMergeRequest=None),
            old(4, autoMergeRequest={"mergeMethod": "SQUASH"}, latestReviews=[APPROVED]),
        ],
        "more": False,
    }
    assert all("fork" not in p and "author" not in p for p in listing["open"])
    got = sdlc.unowned_proposals(listing, {"012-sort-drafts"})
    assert [(p["number"], p["author"], p["by"], p["step"]) for p in got["listed"]] == [
        (1, "?", "member", "waits on review"),
        (4, "?", "member", "waits on its author to merge it"),
    ]
    assert got["quiet"] == {"merging": 1, "running": 0, "draft": 0}
    assert sdlc.unowned_proposals(None, set()) == {"listed": [], "quiet": {}}
    for none in ({"state": "unknown", "why": "boom"}, {"state": "unread"}):
        assert sdlc.unowned_proposals(none, set()) == {"listed": [], "quiet": {}}


SECTION = "■ Pull requests no change owns: "


def _unowned(root: Path, capsys, monkeypatch) -> list[str]:
    """`status`'s `■ Pull requests no change owns`, its count first; [] when it isn't printed."""
    shown = _status(root, capsys, monkeypatch)
    return shown.partition(SECTION)[2].split("\n\n")[0].splitlines()


def _open_unowned(fake) -> None:
    """A bot's waiting on review, a member's conflicting, a fork's approved with auto-merge off,
    three that need nobody yet, the release's, and a teammate's change."""
    off = {"autoMergeRequest": None}
    _opened(
        fake,
        _theirs(21, "fix-typo", title="Fix a typo", author=ANA, mergeable="CONFLICTING", **off),
        _theirs(20, ALONE, title="Bump drafts-lib", author=BOT, reviewDecision="REVIEW_REQUIRED"),
        _theirs(22, "share-drafts", title="Share drafts", author=ANA, isCrossRepository=True,
                latestReviews=[APPROVED], **off),
        _theirs(23, "wip", author=ANA, isDraft=True),
        _theirs(24, "slow", author=ANA, statusCheckRollup=RUNNING),
        _theirs(25, "bump-other", author=BOT, autoMergeRequest={"mergeMethod": "SQUASH"},
                reviewDecision="APPROVED"),
        _theirs(26, "sdlc-release", author=ANA, **off),
        _theirs(12, THEIRS, title="Sort", **GOOD),
    )  # fmt: skip


def test_status_lists_the_pull_requests_no_change_owns(proposed, fake, capsys, monkeypatch) -> None:
    """784 R8: right after On the remote, the person's first and each group by number, one line
    each, then what needs nobody yet in one line."""
    _open_unowned(fake)
    url = "https://github.com/o/r/pull/"
    assert _unowned(proposed, capsys, monkeypatch) == [
        "3",
        f"    #20  Bump drafts-lib  app/dependabot (bot)  in review → /sdlc:review-pr 20  {url}20",
        f"    #22  Share drafts  ana (fork)  approved by 1 → merge it on GitHub  {url}22",
        f"    #21  Fix a typo  ana  in review, conflicts with its base → waits on its author  "
        f"{url}21",
        "    3 more need nobody yet: 1 merging itself, 1 with checks running, 1 draft",
    ]
    shown = _status(proposed, capsys, monkeypatch)
    after = shown.partition("■ On the remote: 1\n")[2].partition("\n\n")[2]
    assert after.startswith(SECTION), shown
    # Only what needs nobody yet: the count line alone, naming no part that is none.
    fake.set(prs=[p for p in fake()["prs"] if p["number"] not in (20, 21, 22, 24)])
    (proposed / ".git" / CACHE).unlink()
    assert _unowned(proposed, capsys, monkeypatch) == [
        "0",
        "    2 more need nobody yet: 1 merging itself, 1 draft",
    ]


@pytest.mark.parametrize("how", ["none open", "landing locally"])
def test_the_section_is_left_out_with_none_or_landing_locally(
    proposed, fake, capsys, monkeypatch, how
) -> None:
    """784 R8: with nothing to list or count, or with changes landing locally, `status` is what it
    is without the section, and landing locally asks GitHub nothing."""
    if how == "none open":
        _opened(fake, _theirs(26, "sdlc-release"), _theirs(27, "sdlc-setup-abc1234"))
    else:
        _open_unowned(fake)
        config = pr.GITHUB + '[git]\nland = "local"\n'
        (proposed / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    was = len(fake.ran("pr"))
    shown = _status(proposed, capsys, monkeypatch)
    assert SECTION not in shown
    with monkeypatch.context() as m:
        m.setattr(sdlc, "unowned_proposals", lambda *_: {"listed": [], "quiet": {}})
        assert _status(proposed, capsys, monkeypatch) == shown
    if how == "landing locally":
        assert len(fake.ran("pr")) == was


def test_someone_else_s_words_are_one_cut_line(proposed, fake, capsys, monkeypatch) -> None:
    """784 R7: a title and an author are one line of printable text, cut; a number that isn't one
    is left out; and no branch is shown, in `status` or on the board."""
    title = "Bump\nlib \x1b[31mred\u202e" + "x" * 100
    login = "mallory\x1b[2J" + "b" * 60
    hidden = "branch-shown-nowhere"
    _opened(
        fake,
        _theirs(30, hidden, title=title, author={"login": login}, autoMergeRequest=None),
        _theirs("7; rm", ALONE, title="Seven", autoMergeRequest=None),
    )
    said = sdlc._cut("Bump lib [31mred" + "x" * 100, sdlc.UNOWNED_TITLE)
    who = sdlc._cut("mallory[2J" + "b" * 60, sdlc.UNOWNED_AUTHOR)
    shown = _status(proposed, capsys, monkeypatch)
    lines = _unowned(proposed, capsys, monkeypatch)
    assert lines[0] == "1" and lines[1].startswith(f"    #30  {said}  {who}  "), lines
    board._PULLS.clear()
    _card(proposed)
    code, body, _ = board.route(proposed, "/state.json")
    (card,) = json.loads(body)["unowned"]["listed"]
    assert (card["title"], card["author"]) == (said, who)
    assert len(said) == sdlc.UNOWNED_TITLE and len(who) == sdlc.UNOWNED_AUTHOR
    for text in (shown, body.decode("utf-8"), json.dumps(card, ensure_ascii=False)):
        for bad in ("\x1b", "\\u001b", "\u202e", "\\u202e", "7; rm", "Seven", hidden):
            assert bad not in text, (bad, text)


def test_the_board_holds_them_apart_from_the_changes(proposed, fake, monkeypatch) -> None:
    """784 R13: `unowned` from the board's own listing, the same as `status`'s, and none of them a
    card, in a column or a need."""

    def changes() -> list[dict]:
        found = json.loads(board.route(proposed, "/state.json")[1])["changes"]
        return [{**c, "touched_ago": None, "opened_ago": None} for c in found]

    _card(proposed)
    bare = changes()
    board._PULLS.clear()
    _open_unowned(fake)
    _card(proposed)
    asked = []
    for name in ("column", "needs_of"):
        real = getattr(sdlc, name)
        monkeypatch.setattr(sdlc, name, lambda r, real=real: asked.append(r) or real(r))
    assert changes() == bare and len(bare) == 1
    assert asked and {r["id"] for r in asked} == {"001"}
    st = json.loads(board.route(proposed, "/state.json")[1])
    listing = sdlc.pr_reading.load(proposed).get(sdlc.pr_reading.LISTING)
    assert listing is None, "the board wrote status's cache"
    held = board._PULLS[str(sdlc.main_root(proposed))][sdlc.pr_reading.LISTING]["reading"]
    owned = sdlc.owned_changes(proposed, st["remote_changes"])
    assert THEIRS in owned and st["unowned"] == sdlc.unowned_proposals(held, owned)
    assert [p["number"] for p in st["unowned"]["listed"]] == [20, 22, 21]
    assert st["unowned"]["quiet"] == {"merging": 1, "running": 1, "draft": 1}


def test_the_new_section_and_triage_s_count_ask_github_no_more(
    proposed, fake, capsys, monkeypatch
) -> None:
    """784 R12: `status`, `intake` and `status` again within `PR_EVERY` share one listing, and
    make no call but those each made before it: no login, no second listing, nothing that reviews,
    merges or approves."""
    _open_unowned(fake)

    def intake() -> dict:
        capsys.readouterr()
        sdlc.cmd_intake(proposed)
        return json.loads(capsys.readouterr().out)

    def calls() -> list[list[str]]:
        return [c for c in fake()["calls"] if c[:1] in (["pr"], ["api"])]

    with monkeypatch.context() as m:
        m.setattr(sdlc.pr_reading, "for_status", lambda *_: {})
        was = len(calls())
        intake()
        alone = calls()[was:]
    assert not alone, "intake read pull requests before 784"
    was = len(calls())
    _status(proposed, capsys, monkeypatch)
    assert intake()["pull_requests"]["listed"] == 3
    assert SECTION in _status(proposed, capsys, monkeypatch)
    made = calls()[was:]
    listed = [c for c in made if c[:2] == ["pr", "list"]]
    others = [c for c in made if c[:2] != ["pr", "list"]]
    assert len(listed) == 1, listed
    assert others == [["pr", "view", str(pr._record(proposed)[NAME]["number"]), *others[0][3:]]]


def test_a_branch_whose_number_is_another_change_s_is_none_on_the_remote(
    proposed, tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """784 R4 (D3): a fetched branch only named like a change, its number another change's here, is
    no teammate's change under On the remote, and its pull request is listed as one no change owns;
    a teammate's own stays where it was."""
    for branch in (HOTFIX, THEIRS):
        _on_remote(tmp_path, remote, branch)
    pr._git(proposed, "fetch", "-q", "origin")
    (proposed / ".sdlc" / "work" / "120-sort-drafts").mkdir()
    _opened(fake, _theirs(31, HOTFIX, title="Hot fix", author=BOT, autoMergeRequest=None))
    cfg = sdlc.load_config(proposed)[0]
    assert sdlc.remote_changes(proposed, cfg) == [THEIRS]
    assert _section(proposed, capsys, monkeypatch) == ["1", f"    {THEIRS} → sdlc.py checkout 012"]
    listed = _unowned(proposed, capsys, monkeypatch)
    assert listed[0] == "1" and listed[1].startswith("    #31  Hot fix  app/dependabot (bot)  ")
