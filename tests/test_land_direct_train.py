"""A factory train may land directly under `land = "pr"` (686). Where the base branch lands through
pull requests and `[git] direct` names a role the signed-in account holds, the landing question
offers `yes, land directly`; a train begun on it closes each change through core's own direct
landing (`sdlc.py close --way direct`, 682), with no pull request and no wait between changes. The
remote is a bare repository whose path names github.com and `gh` is the fake, as in
`test_land_pr.py` and `test_direct_landing.py`, whose helpers these use, so nothing here leaves the
machine."""

from __future__ import annotations

import json
from pathlib import Path

import in_process
import pytest
import test_land_pr as lp
import test_pull_request as pr

# A train begun by the person or a batch is refused in an agent's session (688), and a builder
# may run this suite in one: each test here runs as the person unless it sets the marker.
pytestmark = pytest.mark.usefixtures("as_the_person")

fake, remote = pr.fake, pr.remote  # the fake `gh`, and the bare remote
sdlc, closing = pr.sdlc, pr.sdlc.closing
land_change = pr.sdlc.land_change
DIRECT_ROLE = 'direct = "write"\n'
factory, landing = lp.factory, lp.factory.landing
AUTO_OFF = "[land]\nauto = false\n"


@pytest.fixture(autouse=True)
def _in_process(monkeypatch, as_the_person) -> None:
    in_process.in_process(monkeypatch, factory, lp.sdlc)


def _pr_check(root, capsys) -> dict:
    capsys.readouterr()
    land_change.cmd_pr_check(root)
    return json.loads(capsys.readouterr().out)


def _permission_reads(fake) -> list[list[str]]:
    return fake.ran("repo", "view", "--json", "viewerPermission")


# ---------------------------------------------------------------- R1: pr-check's `direct` part


@pytest.mark.parametrize(
    "case, config, role",
    [
        ("unset", pr.PR, "ADMIN"),
        ("below the floor", pr.PR + 'direct = "admin"\n', "WRITE"),
        ("unread", pr.PR + DIRECT_ROLE, "fail"),
        ("qualifying", pr.PR + DIRECT_ROLE, "ADMIN"),
        ("local", pr.GITHUB + "[git]\n" + DIRECT_ROLE, "ADMIN"),
    ],
)
def test_pr_check_and_close_check_read_direct_alike(
    tmp_path, fake, remote, capsys, monkeypatch, case, config, role
) -> None:
    """R1: pr-check's `direct` is close `--check`'s, but for the key and preview only a question
    gives, whatever the key, the floor, the role or the way the base lands."""
    root = pr._repo(tmp_path, config)
    pr._shipped(root)
    fake.set(role=role)
    _, shown = pr._close(root, "001", capsys, monkeypatch, check_only=True)
    theirs = shown.get("direct")
    if theirs is not None:
        theirs = {k: v for k, v in theirs.items() if k not in ("approves", "preview")}
    ours = _pr_check(root, capsys)
    assert "direct" in ours, ours
    assert ours["direct"] == theirs, (case, ours["direct"], theirs)
    if case == "qualifying":
        assert ours["direct"]["offered"] is True, ours
    if case in ("unset", "local"):
        assert ours["direct"] is None, ours


def test_pr_check_reads_no_role_with_the_key_unset(tmp_path, fake, remote, capsys) -> None:
    """R1: with `[git] direct` unset pr-check reads no role, and its part is null; its
    prerequisites and exit are as they were."""
    root = pr._repo(tmp_path)
    capsys.readouterr()
    code = land_change.cmd_pr_check(root)
    out = json.loads(capsys.readouterr().out)
    assert out["direct"] is None and not _permission_reads(fake), out
    (root / ".sdlc" / "config.toml").write_text(pr.PR + DIRECT_ROLE, encoding="utf-8")
    pr._git(root, "commit", "-q", "-am", "owners land directly")
    pr._git(root, "push", "-q", "origin", "main")
    capsys.readouterr()
    again = land_change.cmd_pr_check(root)
    said = json.loads(capsys.readouterr().out)
    assert again == code and said["prerequisites"] == out["prerequisites"], said
    assert said["direct"]["offered"] is True and len(_permission_reads(fake)) == 1, said


def test_a_direct_that_names_nobody_reads_no_role_and_offers_nothing(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """782 R1: `direct = "none"` is a floor of nobody: `pr-check` and close's `--check` give it
    as the floor, not offered, with why, and read no role; an unset key's part stays null."""
    assert _pr_check(pr._repo(tmp_path / "unset"), capsys)["direct"] is None
    root = pr._repo(tmp_path, pr.PR + 'direct = "none"\n')
    pr._shipped(root)
    said = _pr_check(root, capsys)["direct"] or {}
    assert said.get("floor") == "none" and said["role"] is None and not said["offered"], said
    assert "names nobody" in said["why"], said
    _, shown = pr._close(root, "001", capsys, monkeypatch, check_only=True)
    assert shown["direct"]["offered"] is False and "land it directly" not in shown["question"]
    assert not _permission_reads(fake), "a floor of nobody reads no role"


# ---------------------------------------------------------------- R2–R5: the question


# Today's question, as the code before this change gave it (R2): `land-check`'s fields for two
# ready changes, through pull requests with `[land] auto` off, landing here, and clear.
PREVIEW = (
    "001-aa — aa\n  Impact: minor (its approver's)\n  Review: behaviour at landing "
    "only after a resolved conflict or a red gate (a full-depth behaviour review "
    "passed round 1)\n\n002-bb — bb\n  Impact: minor (its approver's)\n  Review: "
    "behaviour at landing only after a resolved conflict or a red gate (a full-depth "
    "behaviour review passed round 1)"
)
TODAY = {
    "pr": {
        "question": (
            "Yes proposes 2 changes in this order, 001-aa, 002-bb: each committed, stacked "
            "on main, gated once at the tip, and proposed one pull request at a time, each "
            "finished once GitHub merges it. A red or a kept change is patched in place, up "
            "to 3 rounds a change. The marshal may change the order (dependencies kept), put "
            "back a change that can't land on these terms, or stop the train for you.\n⚠ "
            "001-aa: land.auto is off on the base branch.\n⚠ 002-bb: land.auto is off on the "
            "base branch.\nApprove, on the full terms show the details prints? (yes / yes, "
            "with a change / show the details / leave one out)"
        ),
        "details": (
            "Propose 2 changes in this order, 001-aa, 002-bb, each shipped with its "
            "approver's impact as shown, or the one you give, committed, stacked in this "
            "order on main, gated once at the tip (a change alone on the base reusing its "
            "round gate where that passed on the tree that lands, running only what a round "
            "check left out; a red tip bisected and the change at fault patched in place by "
            "the builder; a change whose landing review keeps changes patched in place too; "
            "up to 3 patch rounds a change, each gated and, beside its gate, reviewed by the "
            "reviewers that raised what it builds and, on a sensitive path, security (none "
            "for one that changes no code, or answers a red alone off a sensitive path); the "
            "train stopping for you on a fourth round, a loop, or a patch that changes these "
            "terms; a conflict resolved by one landing agent and reviewed again), a marshal "
            "agent able to change this order (each change kept after what it depends on), "
            "put back a change that can't land on these terms, or stop the train for you, "
            "brought up to date as often as main moves while landing, up to 3 times (a move "
            "that touches only the register rebased as each change closes, never gated or "
            "reviewed again), and proposed one at a time in this order, each through its own "
            "pull request into main, which GitHub merges by rebase once its rules pass, the "
            "next proposed only once the one before has merged and been finished, each "
            "finished as it merges (main fast-forwarded to the remote's, archived, its "
            "worktree and branch removed); the plugin never merges a pull request, and main "
            "is never pushed?"
        ),
        "typed": ["no"],
        "preview": PREVIEW,
    },
    "local": {
        "question": (
            "Yes lands 2 changes in this order, 001-aa, 002-bb: each committed, stacked on "
            "main, gated once at the tip, and closed in order. A red or a kept change is "
            "patched in place, up to 3 rounds a change. The marshal may change the order "
            "(dependencies kept), put back a change that can't land on these terms, or stop "
            "the train for you.\n⚠ 001-aa: land.auto is off on the base branch.\n⚠ 002-bb: "
            "land.auto is off on the base branch.\nApprove, on the full terms show the "
            "details prints? (yes / yes, with a change / show the details / leave one out)"
        ),
        "details": (
            "Land 2 changes in this order, 001-aa, 002-bb, each shipped with its approver's "
            "impact as shown, or the one you give, committed, stacked in this order on main, "
            "gated once at the tip (a change alone on the base reusing its round gate where "
            "that passed on the tree that lands, running only what a round check left out; a "
            "red tip bisected and the change at fault patched in place by the builder; a "
            "change whose landing review keeps changes patched in place too; up to 3 patch "
            "rounds a change, each gated and, beside its gate, reviewed by the reviewers "
            "that raised what it builds and, on a sensitive path, security (none for one "
            "that changes no code, or answers a red alone off a sensitive path); the train "
            "stopping for you on a fourth round, a loop, or a patch that changes these "
            "terms; a conflict resolved by one landing agent and reviewed again), a marshal "
            "agent able to change this order (each change kept after what it depends on), "
            "put back a change that can't land on these terms, or stop the train for you, "
            "brought up to date as often as main moves while landing, up to 3 times (a move "
            "that touches only the register rebased as each change closes, never gated or "
            "reviewed again), and closed in order, pushed as git.push says?"
        ),
        "typed": ["no"],
        "preview": PREVIEW,
    },
    "clear": {
        "question": (
            "Yes proposes 2 changes in this order, 001-aa, 002-bb: each committed, stacked "
            "on main, gated once at the tip, and proposed one pull request at a time, each "
            "finished once GitHub merges it. A red or a kept change is patched in place, up "
            "to 3 rounds a change. The marshal may change the order (dependencies kept), put "
            "back a change that can't land on these terms, stop the train for you, or add a "
            "change that became ready since, only one with no signal, which lands by=auto.\n"
            "Approve, on the full terms show the details prints? (yes / yes, with a change / "
            "show the details / leave one out)"
        ),
        "details": (
            "Propose 2 changes in this order, 001-aa, 002-bb, each shipped with its "
            "approver's impact as shown, or the one you give, committed, stacked in this "
            "order on main, gated once at the tip (a change alone on the base reusing its "
            "round gate where that passed on the tree that lands, running only what a round "
            "check left out; a red tip bisected and the change at fault patched in place by "
            "the builder; a change whose landing review keeps changes patched in place too; "
            "up to 3 patch rounds a change, each gated and, beside its gate, reviewed by the "
            "reviewers that raised what it builds and, on a sensitive path, security (none "
            "for one that changes no code, or answers a red alone off a sensitive path); the "
            "train stopping for you on a fourth round, a loop, or a patch that changes these "
            "terms; a conflict resolved by one landing agent and reviewed again), a marshal "
            "agent able to change this order (each change kept after what it depends on), "
            "put back a change that can't land on these terms, stop the train for you, or "
            "add a change that became ready since, only one with no signal, which lands "
            "by=auto, brought up to date as often as main moves while landing, up to 3 times "
            "(a move that touches only the register rebased as each change closes, never "
            "gated or reviewed again), and proposed one at a time in this order, each "
            "through its own pull request into main, which GitHub merges by rebase once its "
            "rules pass, the next proposed only once the one before has merged and been "
            "finished, each finished as it merges (main fast-forwarded to the remote's, "
            "archived, its worktree and branch removed); the plugin never merges a pull "
            "request, and main is never pushed?"
        ),
        "typed": ["no"],
        "preview": PREVIEW,
    },
}


def _host(
    tmp_path,
    config: str = lp.PR + DIRECT_ROLE,
    auto: bool = False,
    check: str | None = "true",
    land: str = "",
):
    """A host landing as `config` says, with `check` its `[commands] check` (none for None), its
    `[land] auto` committed off unless `auto`, so a batch asks, and `land` more `[land]` lines,
    with two ready changes, 001-aa and 002-bb."""
    root = lp._repo(tmp_path, config, check)
    if not auto:
        toml = AUTO_OFF + land
        (root / ".sdlc" / "factory.toml").write_text(toml, encoding="utf-8", newline="\n")
        lp._git(root, "add", "-A")
        lp._git(root, "commit", "-q", "-m", "land.auto off")
        lp._git(root, "push", "-q", "origin", "main")
    lp._ready(root, "aa")
    lp._ready(root, "bb")
    return root


def _land_check(root, capsys, asking: bool = False, names: tuple = ()) -> dict:
    code, out = lp._run(capsys, landing.cmd_land_check, root, list(names), asking)
    assert code == 0, out
    return out


@pytest.mark.parametrize(
    "case, config, role, today",
    [
        ("unset", lp.PR, "ADMIN", "pr"),
        ("below the floor", lp.PR + 'direct = "admin"\n', "WRITE", "pr"),
        ("unread", lp.PR + DIRECT_ROLE, "fail", "pr"),
        ("local", lp.GITHUB + "[git]\n" + DIRECT_ROLE, "ADMIN", "local"),
        ("clear", lp.PR + DIRECT_ROLE, "ADMIN", "clear"),
    ],
)
def test_the_question_is_today_s_unless_direct_is_offered(
    tmp_path, fake, remote, capsys, case, config, role, today
) -> None:
    """R2: a batch that isn't offered the direct answer gets today's question byte for byte: its
    short form, its details, its typed answers and its preview."""
    fake.set(role=role)
    out = _land_check(_host(tmp_path, config, auto=case == "clear"), capsys)
    got = {k: out[k] for k in ("question", "details", "typed", "preview")}
    assert got == TODAY[today], case
    assert out["clear"] is (case == "clear"), out


def _dialog(out: dict) -> list[str]:
    asked = out["question"].splitlines()[-1]
    return asked.rpartition(" (")[2].removesuffix(")").split(" / ")


TODAY_DIALOG = ["yes", "yes, with a change", landing.DIRECT_LAND_ANSWER, "show the details"]


def test_a_qualifying_account_is_offered_the_direct_answer(tmp_path, fake, remote, capsys) -> None:
    """R3: offered, the dialog holds four answers, the direct one among them, and `leave one out`
    moves to `typed` and the `Also, typed:` line; `direct` is pr-check's. 779 R1: for two changes
    on a base naming a `[commands] check`, `yes, land directly` comes first."""
    out = _land_check(_host(tmp_path), capsys)
    dialog = _dialog(out)
    assert dialog == [landing.DIRECT_LAND_ANSWER, "yes", "yes, with a change",
                      "show the details"], dialog  # fmt: skip
    assert out["typed"] == ["leave one out", "no"], out["typed"]
    assert "`leave one out`" in out["question"].splitlines()[-2], out["question"]
    assert out["direct"]["offered"] is True and out["direct"]["role"] == "admin", out["direct"]


@pytest.mark.parametrize(
    "case, check, names",
    [("one change", "true", ("001",)), ("unchecked", None, ()), ("unchecked one", None, ("001",))],
)
def test_the_pull_request_stays_first_for_one_change_or_an_unchecked_base(
    tmp_path, fake, remote, capsys, case, check, names
) -> None:
    """779 R2: offered the direct answer, a question naming one change, or any on a base naming no
    `[commands] check`, keeps today's order: `yes` first, the direct answer after the other
    yeses, the details untouched by any recommendation (R6)."""
    out = _land_check(_host(tmp_path, check=check), capsys, names=names)
    assert out["direct"]["offered"] is True, out["direct"]
    assert _dialog(out) == TODAY_DIALOG, case
    assert out["typed"] == ["leave one out", "no"], out["typed"]
    why = RECOMMENDED["pr" if check else "unchecked", False]
    assert why in out["question"].splitlines()[0], out["question"]
    assert "Recommended:" not in out["details"], out["details"]
    said = landing.DIRECT_SAID.format(base="main")
    assert out["details"].endswith(f"main is never pushed? Or, on yes, land directly: {said}?")


# The recommendation the short form's opening carries right after `DIRECT_SHORT` (779 R3, R4): by
# its case, and whether the pull requests' named checks (`linux, windows`) are the gate.
RECOMMENDED = {
    ("direct", False): (
        "Recommended: yes, land directly, since pull requests land one at a time, each waiting "
        "for its own checks and its merge before the next is proposed, while landing directly "
        "gates the batch once at the tip and closes each change with no wait."
    ),
    ("direct", True): (
        "Recommended: yes, land directly, since pull requests land one at a time, each waiting "
        "for its own checks and its merge before the next is proposed, while landing directly "
        "gates the batch once at the tip and closes each change with no wait; the checks its "
        "pull requests would wait for (linux, windows) run only once the changes are on main, "
        "where its CI runs them."
    ),
    ("pr", False): (
        "Recommended: yes, since one change lands in about the same time either way, and main's "
        "rules run on its pull request before it reaches main, not after."
    ),
    ("pr", True): (
        "Recommended: yes, since one change lands in about the same time either way, and its "
        "pull request's named checks (linux, windows) pass before it reaches main, not after."
    ),
    ("unchecked", False): (
        "Recommended: yes, since main names no [commands] check, so landing directly would check "
        "nothing before the changes land, while main's rules run on its pull request before each "
        "reaches main."
    ),
    ("unchecked", True): (
        "Recommended: yes, since main names no [commands] check, so landing directly would check "
        "nothing before the changes land, while each pull request's named checks (linux, "
        "windows) pass before each reaches main."
    ),
}
OFFER = {"floor": "write", "role": "admin", "offered": True, "why": None}


@pytest.mark.parametrize("named", [False, True])
@pytest.mark.parametrize("n, checked", [(1, True), (2, True), (1, False), (2, False)])
def test_the_opening_recommends_one_answer_and_says_why(n, checked, named) -> None:
    """779 R3: offered the direct answer, the opening names exactly one recommended answer, right
    after `DIRECT_SHORT`, by the count and whether the base names a check. R4: `{checks}` says the
    pull requests' named checks where `pr_checks` names them, else the base's rules. R5: it still
    opens saying a plain yes proposes, and still carries `DIRECT_SHORT`."""
    batch = [lp._entry(name) for name in ("001-a", "002-b")[:n]]
    pr_gate = {"rest": landing.PR_REST_NONE, "checks": ["linux", "windows"]} if named else None
    opening, _ = landing.land_short(batch, "main", True, True, False, OFFER, pr_gate,
                                    checked=checked)  # fmt: skip
    case = "unchecked" if not checked else "direct" if n >= 2 else "pr"
    assert opening.startswith(f"Yes proposes {n} change{'s' if n != 1 else ''} in this order, ")
    assert f"{landing.DIRECT_SHORT.format(base='main')} {RECOMMENDED[case, named]} " in opening
    assert opening.count("Recommended:") == 1, opening
    for (other, with_names), sentence in RECOMMENDED.items():
        if (other, with_names) != (case, named):
            assert sentence not in opening, (other, with_names)
    long = landing.land_question(batch, "main", 3, True, pr=True, direct=OFFER, pr_gate=pr_gate,
                                 checked=checked)  # fmt: skip
    assert "Recommended:" not in long, long  # R6


def test_the_count_is_the_batch_the_question_names(tmp_path, fake, remote, capsys) -> None:
    """779 R8: the recommendation counts the changes the question names, never those ready: both
    named, the direct way; one named, as after `leave one out`, the pull request."""
    pr_first = RECOMMENDED["pr", False]
    root = _host(tmp_path)
    out = _land_check(root, capsys, names=("001", "002"))
    assert RECOMMENDED["direct", False] in out["question"], out["question"]
    assert _dialog(out)[0] == landing.DIRECT_LAND_ANSWER, out["question"]
    out = _land_check(root, capsys, names=("001",))
    assert pr_first in out["question"] and _dialog(out) == TODAY_DIALOG, out["question"]


def test_the_count_is_after_the_batch_limit(tmp_path, fake, remote, capsys) -> None:
    """779 R8: two changes ready, cut to one by `[land] batch = 1`: the question names one, and
    recommends the pull request."""
    out = _land_check(_host(tmp_path, land="batch = 1\n"), capsys)
    assert [c["change"] for c in out["batch"]] == ["001-aa"], out["batch"]
    assert out["over_limit"] == ["002-bb"], out
    assert RECOMMENDED["pr", False] in out["question"], out["question"]
    assert _dialog(out) == TODAY_DIALOG, out["question"]


def test_the_direct_terms_name_the_push_and_no_pull_request(tmp_path, fake, remote, capsys) -> None:
    """R4: the details end the proposal's terms with what the direct answer does
    (`DIRECT_SAID`), the marshal's clause with it where the marshal may add changes, and the short
    form's opening says it in brief."""
    out = _land_check(_host(tmp_path), capsys)
    said = landing.DIRECT_SAID.format(base="main")
    assert out["details"].endswith(f"main is never pushed? Or, on yes, land directly: {said}?")
    assert "Recommended:" not in out["details"], out["details"]  # 779 R6
    for words in ("no pull request", "sdlc's own close", "before anything here moves",
                  "whatever git.push says", "never forced",
                  "worktree and branch removed"):  # fmt: skip
        assert words in said, words
    assert landing.DIRECT_JOINS not in out["details"]
    assert landing.DIRECT_SHORT.format(base="main") in out["question"].splitlines()[0]
    batch = [lp._entry("001-a"), lp._entry("002-b")]
    offer = {"floor": "write", "role": "admin", "offered": True, "why": None}
    joined = landing.land_question(batch, "main", 3, pr=True, joins=True, direct=offer)
    assert f"{said}{landing.DIRECT_JOINS}?" in joined, joined
    alone = landing.land_question(batch, "main", 3, pr=False, joins=True, direct=offer)
    assert landing.DIRECT_LAND_ANSWER not in alone and said not in alone


def test_the_shown_record_says_whether_direct_was_offered(tmp_path, fake, remote, capsys) -> None:
    """R5: `land-check --asking` records `direct: true` only for a question that offered it, and an
    older record without the key still reads, as no offer."""
    root = _host(tmp_path)
    _land_check(root, capsys, asking=True)
    record, said = landing.read_shown(root)
    assert said is None and record["direct"] is True, record
    fake.set(role="READ")
    _land_check(root, capsys, asking=True)
    record, said = landing.read_shown(root)
    assert said is None and "direct" not in record, record
    path = factory._slot_dir(root) / landing.LAND_SHOWN
    path.write_text(json.dumps({k: v for k, v in record.items() if k != "direct"}), "utf-8")
    record, said = landing.read_shown(root)
    assert said is None and record is not None and not record.get("direct"), (record, said)


@pytest.mark.parametrize("check", ["true", None])
def test_a_one_change_question_records_the_offer_too(tmp_path, fake, remote, capsys, check) -> None:
    """779 R9: a question that offers the direct answer records `direct: true` whatever its count,
    and whether or not the base names a `[commands] check`, though it recommends the pull
    request."""
    root = _host(tmp_path, check=check)
    _land_check(root, capsys, asking=True, names=("001",))
    record, said = landing.read_shown(root)
    assert said is None and record.get("direct") is True, record
    assert list(record["changes"]) == ["001-aa"], record


# ---------------------------------------------------------------- R6, R7: begun directly


def _asked(tmp_path, capsys, config: str = lp.PR + DIRECT_ROLE):
    """`_host()`, its question asked as the land skill's Step 2 asks it: `land-check --asking`."""
    root = _host(tmp_path, config)
    _land_check(root, capsys, asking=True)
    return root


def _begin(root, capsys, by: str = "person", way: str | None = "direct", names=("001", "002")):
    return lp._run(capsys, factory.train.cmd_train, root, begin=list(names), by=by, way=way)


@pytest.mark.parametrize("case", ["auto", "autopilot", "local", "unasked", "unoffered", "later"])
def test_way_direct_refuses_at_begin(tmp_path, fake, remote, capsys, monkeypatch, case) -> None:
    """R6: `--way direct` is refused for `--by auto` or `autopilot`, a base landing here, and a
    question that didn't offer it for every change named, each before the base is pulled or the
    state written; and, after begin's pull, when pr-check no longer offers it. In an agent's
    session it is refused with every other way (688,
    `test_no_train_begins_by_a_person_or_a_batch_in_an_agent_s_session`)."""
    config = lp.GITHUB + "[git]\n" + DIRECT_ROLE if case == "local" else lp.PR + DIRECT_ROLE
    by = case if case in ("auto", "autopilot") else "person"
    if case == "unasked":
        fake.set(role="READ")
    root = _asked(tmp_path, capsys, config)
    fake.set(role="ADMIN")
    if case == "autopilot":
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    if case == "unoffered":
        fake.set(role="READ")
    names = ("001", "002", "003") if case == "later" else ("001", "002")
    if case == "later":
        lp._ready(root, "cc")
    calls = lp._spy(monkeypatch)
    code, out = _begin(root, capsys, by, names=names)
    assert code == 1 and out["refusals"], out
    assert factory.read_train(root) is None and not factory.train.train_path(root).exists()
    assert (["pull-base"] in calls) is (case == "unoffered"), calls
    said = " ".join(out["refusals"])
    assert "--way direct" in said, said


@pytest.mark.parametrize("way", [None, "direct"])
@pytest.mark.parametrize("by", ["person", "auto"])
def test_no_train_begins_by_a_person_or_a_batch_in_an_agent_s_session(
    tmp_path, fake, remote, capsys, monkeypatch, by, way
) -> None:
    """688: `train --begin --by person` or `--by auto`, with or without `--way`, is refused in an
    agent's session, naming `AGENT_SESSION_ENV`, before the base is pulled or any state written;
    out of one, the same command begins."""
    root = _asked(tmp_path, capsys)
    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    calls = lp._spy(monkeypatch)
    code, out = _begin(root, capsys, by, way=way)
    assert code == 1 and factory.AGENT_SESSION_ENV in " ".join(out["refusals"]), out
    assert "pull-base" not in [c[0] for c in calls], calls
    assert factory.read_train(root) is None and not factory.train.train_path(root).exists()
    monkeypatch.delenv(factory.AGENT_SESSION_ENV)
    if by == "auto" and way:
        return  # refused on its own rule (R6), outside an agent's session too
    code, out = _begin(root, capsys, by, way=way)
    assert code == 0 and out["state"] == "begun", out


def test_only_a_direct_train_records_its_way(tmp_path, fake, remote, capsys) -> None:
    """R7: begun on `--way direct`, the state says `way: direct`; begun without it, no `way` key,
    its keys today's."""
    root = _asked(tmp_path, capsys)
    code, out = _begin(root, capsys)
    assert code == 0, out
    direct = factory.read_train(root)
    assert direct["way"] == "direct", direct
    code, out = lp._run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0, out
    _land_check(root, capsys, asking=True)
    code, out = _begin(root, capsys, way=None)
    assert code == 0, out
    plain = factory.read_train(root)
    assert "way" not in plain and set(direct) - set(plain) == {"way"}, plain


def test_way_direct_refuses_an_answer_already_used(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """843 R2: a second `--begin --by person --way direct` on the record a direct train already
    began on is refused in the used words, before the base is pulled, with no state written; a
    question asked again lets it begin."""
    root = _asked(tmp_path, capsys)
    code, out = _begin(root, capsys)
    assert code == 0, out
    began = factory.read_train(root)["began"]
    code, out = lp._run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0, out
    calls = lp._spy(monkeypatch)
    code, out = _begin(root, capsys)
    assert code == 1, out
    [why] = out["refusals"]
    assert "was already used" in why and began in why and "/sdlc-factory:land" in why, why
    assert "didn't" not in why, why
    # One change the question never asked about is refused in the same words (R3).
    code, out = _begin(root, capsys, names=("001", "002", "009"))
    assert code == 1, out
    assert out["refusals"] == [why.replace("001, 002", "001, 002, 009")], out
    assert "pull-base" not in [c[0] for c in calls], calls
    assert factory.read_train(root) is None and not factory.train.train_path(root).exists()
    _land_check(root, capsys, asking=True)
    code, out = _begin(root, capsys)
    assert code == 0 and out["state"] == "begun", out


# ---------------------------------------------------------------- R8–R14: each landed directly


def _direct_train(tmp_path, capsys, config: str = lp.PR + DIRECT_ROLE):
    """`_asked()`, then the train begun on `yes, land directly`."""
    root = _asked(tmp_path, capsys, config)
    code, out = _begin(root, capsys)
    assert code == 0, out
    return root


def _closes(calls: list[list[str]]) -> list[list[str]]:
    """Every `sdlc.py close` the factory ran but `--check`."""
    return [c for c in calls if c[0] == "close" and "--check" not in c]


def _body(repo, sha: str) -> str:
    return lp._git(repo, "show", "-s", "--format=%B", sha)


def test_a_direct_train_lands_each_change_with_no_pull_request(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R8: each change closes through `close <NNN> --way direct --approved <key>`, `--check`'s
    `direct.approves`, is recorded landed at its one-parent `Close`, which carries `way=direct`
    after its commit's `by=person`, and the next follows with no `wait` and no pull request. R14:
    release and the retrospective read each as landed, `way=direct`. 817 R7: each commit carries
    the `signals=` its question recorded, as a local landing's does."""
    root = _direct_train(tmp_path, capsys)
    common = Path(lp._git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    shown = json.loads((common / factory.landing.LAND_SHOWN).read_text(encoding="utf-8"))
    calls = lp._spy(monkeypatch)
    seen: list[str] = []
    for _ in range(30):
        reading = lp.drive_train(factory, root, capsys, until=lambda o: seen.append(
            o.get("next")) or o.get("next") in ("close", "wait"))[-1]  # fmt: skip
        if reading.get("next") != "close":
            break
        code, out = lp._close(reading, capsys)
        assert code == 0, out
        state = factory.read_train(root) or {}
        member = factory.run_records.member_state
        assert all(member(state, n) != "proposed" for n in state.get("changes", {})), state
    assert reading.get("next") == "done" and reading["landed"] == ["001-aa", "002-bb"], reading
    assert "wait" not in seen and not fake.ran("pr", "create"), seen
    closes = _closes(calls)
    assert [c[:4] for c in closes] == [["close", "001", "--way", "direct"],
                                       ["close", "002", "--way", "direct"]], closes  # fmt: skip
    assert all(c[4] == "--approved" and len(c) == 6 for c in closes), closes
    line = lp._git(remote, "log", "--first-parent", "--format=%H %P", "main").splitlines()
    shas = [row.split()[0] for row in line]
    subjects = [lp._git(remote, "log", "-1", "--format=%s", s) for s in shas]
    assert subjects[0] == "Close 002-bb" and subjects[2] == "Close 001-aa", subjects
    for i in (0, 2):
        assert len(line[i].split()) == 2, "one parent"
        assert "Sdlc-LandedVia: way=direct" in _body(remote, shas[i])
        assert "Sdlc-Landed: by=person" in _body(remote, shas[i + 1])
        kinds = shown["changes"][subjects[i][len("Close ") :]]["kinds"]
        landed = sdlc.metrics.parse_trailers(_body(remote, shas[i + 1]))["landed"]
        assert landed["signals"] == (",".join(kinds) or "none"), (landed, kinds)
    assert lp._git(root, "rev-parse", "main") == lp._git(remote, "rev-parse", "main")
    landed = sdlc.closed_changes(root, None, "main")
    assert [c["name"] for c in landed] == ["001-aa", "002-bb"], landed
    for c in landed:
        said = sdlc.metrics.parse_trailers(_body(root, c["close_sha"]))
        assert said["landedvia"] == {"way": "direct"}, said


def _at_close(root, capsys) -> dict:
    reading = lp._to(root, capsys)
    assert reading["next"] == "close" and reading["change"] == "001-aa", reading
    return reading


@pytest.mark.parametrize("case", ["role lowered", "deploy", "fold"])
def test_a_direct_train_stops_rather_than_proposing(
    tmp_path, fake, remote, capsys, monkeypatch, case
) -> None:
    """R9: a role lowered since the question, another deploy than the yes named, or a fold to ask
    about stops the train at the change, naming `/sdlc:close <NNN>`: nothing proposed or pushed,
    and nothing past it."""
    root = _direct_train(tmp_path, capsys)
    reading = _at_close(root, capsys)
    if case == "role lowered":
        fake.set(role="READ")
    elif case == "deploy":
        config = lp.PR + DIRECT_ROLE + '[commands]\ncheck = "true"\nland_deploy = "echo d {id}"\n'
        lp._push_theirs(lp._teammate(tmp_path, remote), "main", {".sdlc/config.toml": config},
                        "Deploy")  # fmt: skip
        lp._git(root, "pull", "-q", "--ff-only", "origin", "main")
        for _ in range(3):  # the move is followed first: stacked and gated again
            reading = _at_close(root, capsys)
            code, out = lp._close(reading, capsys)
            if out.get("state") != "moved":
                break
    else:
        real = landing._close_check

        def folding(main, num):
            code, shown, said = real(main, num)
            return code, {**shown, "fold": {"tip": "f" * 40, "commits": []}}, said

        monkeypatch.setattr(landing, "_close_check", folding)
    there = lp._git(remote, "rev-parse", "main")
    calls = lp._spy(monkeypatch)
    if case != "deploy":
        code, out = lp._close(reading, capsys)
    assert code == 1 and "/sdlc:close 001" in " ".join(out["refusals"]), out
    assert not _closes(calls) and not fake.ran("pr", "create"), calls
    assert lp._git(remote, "rev-parse", "main") == there
    state = factory.read_train(root)
    assert not any(state["changes"][n].get("landed") for n in state["order"]), state
    assert not state["changes"]["001-aa"].get("direct"), "nothing handed to close"


def test_a_change_the_marshal_adds_to_a_direct_train_is_proposed(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R10: a change the marshal added is proposed and waited on as the plain yes would; once it
    is finished, the change after it lands directly."""
    root = _direct_train(tmp_path, capsys)
    path = factory.train.train_path(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state["changes"]["001-aa"]["joined"] = {"call": 1, "on": "002-bb"}
    path.write_text(json.dumps(state), encoding="utf-8", newline="\n")
    calls = lp._spy(monkeypatch)
    code, out = lp._close(_at_close(root, capsys), capsys)
    assert code == 0 and out["state"] == "proposed", out
    assert _closes(calls)[-1][:2] == ["close", "001"] and "--way" not in _closes(calls)[-1]
    reading = lp._to(root, capsys)
    assert reading["next"] == "wait", reading
    lp._merge(tmp_path, remote, fake, "001-aa")
    code, out = lp._close(reading, capsys)
    assert code == 0 and out["state"] == "merged", out
    reading = lp._to(root, capsys)
    assert (reading["next"], reading["change"]) == ("close", "002-bb"), reading
    code, out = lp._close(reading, capsys)
    assert code == 0, out
    assert _closes(calls)[-1][:4] == ["close", "002", "--way", "direct"], calls


class Stopped(Exception):
    """A kill between the push and the finish."""


def _stopped_after_the_push(root, capsys, monkeypatch) -> None:
    """The first change's direct close killed once its `Close` is on the remote, before the finish
    and before the train hears."""
    reading = _at_close(root, capsys)
    with monkeypatch.context() as m:
        m.setattr(lp.sdlc.land_change, "_finish_direct", lambda c: (_ for _ in ()).throw(Stopped()))
        with pytest.raises(Stopped):
            lp._close(reading, capsys)
    assert lp._git(remote_of(root), "log", "-1", "--format=%s", "main") == "Close 001-aa"


def remote_of(root):
    return root.parent / "github.com" / "o" / "r.git"


def test_a_direct_close_stopped_after_its_push_is_finished_on_rerun(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R11: the train marked the change before close ran; the rerun reads `--check` first, finds
    close's `direct` record, and finishes it with plain `close <NNN>`: no second push, no question,
    and the change recorded landed."""
    root = _direct_train(tmp_path, capsys)
    _stopped_after_the_push(root, capsys, monkeypatch)
    state = factory.read_train(root)
    assert state["changes"]["001-aa"]["direct"] == {"commits": 1}, state
    calls = lp._spy(monkeypatch)
    pushes = []
    real = lp.sdlc.closing._push
    monkeypatch.setattr(lp.sdlc.closing, "_push", lambda *a: pushes.append(a) or real(*a))
    tree = root / ".claude" / "worktrees" / "001-aa"
    code, out = lp._run(capsys, landing.cmd_land_close, tree, "001")
    assert code == 0, out
    assert _closes(calls) == [["close", "001"]] and not pushes, calls
    state = factory.read_train(root)
    mine = state["changes"]["001-aa"]
    assert mine["landed"] and "direct" not in mine, mine
    assert lp._git(root, "rev-parse", "main") == lp._git(remote, "rev-parse", "main")


def test_a_lost_race_stops_the_direct_train_cleanly(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R12: the remote's base moved between pr-check and the push: close refuses, nothing is left
    half done (the branch, its worktree and the local base where they were, no record, the mark
    cleared), the stop is recorded with `git pull --ff-only` as the way on, and after that pull
    the rerun counts one move and restacks every live change."""
    root = _direct_train(tmp_path, capsys)
    reading = _at_close(root, capsys)
    clone, real = lp._teammate(tmp_path, remote), lp.sdlc.closing._push

    def racing(home, where, ref):
        lp._push_theirs(clone, "main", {"t.txt": "t\n"}, "Theirs, just now")
        return real(home, where, ref)

    tree = Path(reading["worktree"])
    base = lp._git(root, "rev-parse", "main")
    with monkeypatch.context() as m:
        m.setattr(lp.sdlc.closing, "_push", racing)
        code, out = lp._close(reading, capsys)
    said = " ".join(out["refusals"])
    assert code == 1 and "rejected" in said and "git pull --ff-only" in said, out
    assert tree.exists() and lp._git(root, "rev-parse", "main") == base
    assert "Close 001-aa" not in lp._git(remote, "log", "--format=%s", "main")
    _, shown = pr._close(root, "001", capsys, monkeypatch, check_only=True)
    assert shown.get("state") is None, shown
    state = factory.read_train(root)
    assert "direct" not in state["changes"]["001-aa"], state
    stop = factory.run_records.read_land_stop(lp._folder(tree))
    assert stop and "git pull --ff-only" in " ".join(stop["problems"]), stop
    lp._git(root, "pull", "-q", "--ff-only", "origin", "main")
    code, out = lp._close(_at_close(root, capsys), capsys)
    assert code == 0 and out["state"] == "moved" and out["moves"] == 1, out
    state = factory.read_train(root)
    assert all(state["changes"][n]["stacked"] is None for n in factory.train.train_live(state))


def test_stop_and_eject_leave_a_change_handed_to_close(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R13: a change carrying the mark is never put back: `--eject` refuses it, and `--stop`
    leaves its branch where it is and lists it with `/sdlc:close <NNN>` as the way on."""
    root = _direct_train(tmp_path, capsys)
    _stopped_after_the_push(root, capsys, monkeypatch)
    tree = root / ".claude" / "worktrees" / "001-aa"
    head = lp._git(tree, "rev-parse", "HEAD")
    code, out = lp._run(capsys, factory.train.cmd_train, root, eject="001")
    assert code == 1 and "/sdlc:close 001" in out["refusals"][0], out
    assert lp._git(tree, "rev-parse", "HEAD") == head
    code, out = lp._run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and out["left_direct"] == [
        {"change": "001-aa", "way_on": "/sdlc:close 001"}
    ], out
    assert [p["change"] for p in out["put_back"]] == ["002-bb"], out
    assert lp._git(tree, "rev-parse", "HEAD") == head


def test_a_direct_close_the_train_never_heard_finish_is_recorded_landed(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R11, the mark's last way out: close finished the change, worktree and all, and the train
    was killed before it recorded that; the next reading finds its `Close` on the base, records
    it landed, and goes on to the next."""
    root = _direct_train(tmp_path, capsys)
    reading = _at_close(root, capsys)
    with monkeypatch.context() as m:
        m.setattr(landing, "finished", lambda *a: (_ for _ in ()).throw(Stopped()))
        with pytest.raises(Stopped):
            lp._close(reading, capsys)
    assert not Path(reading["worktree"]).exists()
    assert factory.read_train(root)["changes"]["001-aa"]["direct"], "still handed to close"
    reading = lp._to(root, capsys)
    assert (reading["next"], reading["change"]) == ("close", "002-bb"), reading
    mine = factory.read_train(root)["changes"]["001-aa"]
    assert mine["landed"] and "direct" not in mine, mine


HELD = pr.ENTRY.format(id="2026-12-01-1", title="Held to close")


def _held_train(tmp_path, capsys):
    """`_direct_train()`, 001-aa holding a nit in its `entries.md` for close to file."""
    root = lp._repo(tmp_path, lp.PR + DIRECT_ROLE)
    (root / ".sdlc" / "factory.toml").write_text(AUTO_OFF, encoding="utf-8", newline="\n")
    lp._git(root, "add", "-A")
    lp._git(root, "commit", "-q", "-m", "land.auto off")
    lp._git(root, "push", "-q", "origin", "main")
    entries = {"aa.txt": "aa\n", ".sdlc/work/001-aa/entries.md": f"# Entries\n\n{HELD}"}
    lp._ready(root, "aa", entries)
    lp._ready(root, "bb")
    _land_check(root, capsys, asking=True)
    code, out = _begin(root, capsys)
    assert code == 0, out
    return root


def _filed(fake) -> int:
    """How many times GitHub holds the held entry: as an issue of its own, or a comment marked for
    it on another, the change's own issue, which shows its `entries.md`, left out."""
    mark = "<!-- sdlc:entry:2026-12-01-1"
    seen = [i for i in fake()["issues"] if i["number"] != 1]
    return sum(mark in (i.get("body") or "") for i in seen) + sum(
        mark in (c.get("body") or "") for i in seen for c in i.get("comments") or []
    )


def _pushes_of(monkeypatch, root) -> list[str]:
    """The subject of each commit close's `_push()` sends, from here on."""
    sent, real = [], lp.sdlc.closing._push

    def counting(home, where, ref):
        sent.append(lp._git(root, "log", "-1", "--format=%s", ref.split(":")[0]))
        return real(home, where, ref)

    monkeypatch.setattr(lp.sdlc.closing, "_push", counting)
    return sent


def _register_stop(root, capsys, monkeypatch) -> dict:
    """001-aa's direct close with GitHub refusing `gh issue create`: pushed and landed, stopped at
    its register step."""
    reading = _at_close(root, capsys)
    with monkeypatch.context() as m:
        m.setenv("FAKE_GH_FAIL", "create")
        code, out = lp._close(reading, capsys)
    assert code == 1 and "register" in out["skipped"], out
    assert factory.read_train(root)["changes"]["001-aa"]["landed"], "recorded landed"
    return out


def test_a_direct_train_finishes_a_close_stopped_past_its_push(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """Bug 2026-12-31-53 (792 R2, R4): GitHub refuses `gh issue create` after 001-aa's `Close` was
    pushed. The stop says it landed and how to finish it; the next reading's `finish` runs close
    again, which files the held entry, archives the issue, removes the worktree, the branch and
    the record, and pushes nothing; then 002-bb lands."""
    root = _held_train(tmp_path, capsys)
    sent = _pushes_of(monkeypatch, root)
    out = _register_stop(root, capsys, monkeypatch)
    said = out["refusals"][0]
    assert said.startswith("001-aa has landed on main, but its close stopped with register"), said
    assert out["way_on"] == "rerun /sdlc-factory:land, which finishes it, or /sdlc:close 001"
    tree = root / ".claude" / "worktrees" / "001-aa"
    assert tree.is_dir() and pr._record(root).get("001-aa", {}).get("direct")
    code, reading = lp._run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("finish", "001-aa"), reading
    calls = lp._spy(monkeypatch)
    code, out = lp._run(capsys, landing.cmd_land_close, tree, "001")
    assert code == 0, out
    assert _closes(calls) == [["close", "001"]], calls
    assert not tree.exists() and not lp._git(root, "branch", "--list", "001-aa")
    assert "001-aa" not in pr._record(root), pr._record(root)
    assert _filed(fake) == 1, fake()["issues"]
    [own] = [i for i in fake()["issues"] if i["number"] == 1]
    assert own["state"] == "CLOSED" and {"name": "stage: shipped"} in own["labels"], own
    reading = lp._to(root, capsys)
    assert (reading["next"], reading["change"]) == ("close", "002-bb"), reading
    code, out = lp._close(reading, capsys)
    assert code == 0, out
    assert factory.read_train(root)["changes"]["002-bb"]["landed"]
    assert sent.count("Close 001-aa") == 1, sent
    assert lp._git(remote, "log", "--format=%s", "main").count("Close 001-aa") == 1


def test_a_finish_that_fails_again_files_and_posts_nothing_twice(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """792 R4, R5: the stopped landing, a finish that GitHub refuses again, then one that runs:
    the second stops as the first did, writing nothing in the worktree, and across the three
    each register entry is created once, each comment posted once, and the change's issue closed
    at most once."""
    root = _held_train(tmp_path, capsys)
    _register_stop(root, capsys, monkeypatch)
    tree = root / ".claude" / "worktrees" / "001-aa"
    head, status = lp._git(tree, "rev-parse", "HEAD"), lp._git(tree, "status", "--porcelain")
    with monkeypatch.context() as m:
        m.setenv("FAKE_GH_FAIL", "create")
        code, out = lp._run(capsys, landing.cmd_land_close, tree, "001")
    assert code == 1 and out["refusals"][0].startswith("001-aa has landed on main"), out
    assert "/sdlc:close 001" in out["way_on"], out
    assert (lp._git(tree, "rev-parse", "HEAD"), lp._git(tree, "status", "--porcelain")) == (
        head, status,
    ), "nothing written in its worktree"  # fmt: skip
    assert factory.read_train(root)["changes"]["001-aa"]["landed"], "never put back"
    code, out = lp._run(capsys, landing.cmd_land_close, tree, "001")
    assert code == 0 and not tree.exists(), out
    assert _filed(fake) == 1, fake()["issues"]
    posted = [c["body"] for i in fake()["issues"] for c in i.get("comments") or []]
    assert len(posted) == len(set(posted)), posted
    own = next(i for i in fake()["issues"] if i["number"] == 1)
    shut = [c for c in fake()["calls"] if c[:2] == ["issue", "close"] and c[2] in ("1", own["url"])]
    assert len(shut) <= 1, shut


def _marked(reading, capsys, monkeypatch) -> None:
    """The first change's direct close killed once the train has marked it, before close runs:
    the mark written, nothing recorded by close."""
    real = factory._sdlc

    def killed(args, cwd, **more):
        if args[0] == "close" and "--check" not in args:
            raise Stopped()
        return real(args, cwd, **more)

    with monkeypatch.context() as m:
        m.setattr(factory, "_sdlc", killed)
        with pytest.raises(Stopped):
            lp._close(reading, capsys)


def test_a_mark_close_has_no_record_of_is_cleared_and_closed_afresh(
    tmp_path, fake, remote, capsys, monkeypatch
) -> None:
    """R11: a marked change whose `close --check` shows no record has its mark cleared, and the
    step goes on as a first direct close: `--way direct` with `--check`'s key, landed."""
    root = _direct_train(tmp_path, capsys)
    reading = _at_close(root, capsys)
    _marked(reading, capsys, monkeypatch)
    assert factory.read_train(root)["changes"]["001-aa"]["direct"] == {"commits": 1}
    calls = lp._spy(monkeypatch)
    code, out = lp._close(reading, capsys)
    assert code == 0, out
    closes = _closes(calls)
    assert len(closes) == 1 and closes[0][:5] == ["close", "001", "--way", "direct", "--approved"]
    mine = factory.read_train(root)["changes"]["001-aa"]
    assert mine["landed"] and "direct" not in mine, mine
    assert "Close 001-aa" in lp._git(remote, "log", "--format=%s", "main")


def test_a_mark_whose_check_won_t_read_is_kept(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    """R11: a marked change whose `close --check` can't be read keeps its mark, closes nothing,
    and stops naming `/sdlc:close <NNN>`."""
    root = _direct_train(tmp_path, capsys)
    reading = _at_close(root, capsys)
    _marked(reading, capsys, monkeypatch)
    monkeypatch.setattr(landing, "_close_check", lambda main, num: (1, None, "no JSON here"))
    calls = lp._spy(monkeypatch)
    there = lp._git(remote, "rev-parse", "main")
    code, out = lp._close(reading, capsys)
    assert code == 1 and out["way_on"] == "/sdlc:close 001", out
    assert "no JSON here" in out["refusals"][0], out
    assert not _closes(calls) and lp._git(remote, "rev-parse", "main") == there
    assert factory.read_train(root)["changes"]["001-aa"]["direct"] == {"commits": 1}
