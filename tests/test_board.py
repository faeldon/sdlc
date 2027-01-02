"""The dashboard: `sdlc.py board`, its state, its three routes and the page (075).

The board reads every open change as `status` does, and a factory run's files through
`run_records.py`, the one reader both scripts load. It writes nothing, and serves only a
change's own files.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import UTC, date, datetime
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load("sdlc_board_under_test", ROOT / "scripts" / "sdlc.py")
factory = _load("factory_board_pins", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
board = sdlc._load_board()
# A test that runs the page's script under node (`_run_page()`) is marked so.
needs_node = pytest.mark.skipif(
    not shutil.which("node"), reason="needs node to run the page's script"
)

INTENT = """\
---
id: {id}
slug: {slug}
tier: {tier}
stage: {stage}
created: 2026-11-17
updated: 2026-11-17
idea:
depends_on: {depends}
---

# {id} — {title}

## Problem

Written.

## Open questions

- {question}
"""


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    )
    return out.stdout.strip()


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def _change(root: Path, name: str, tier: int, stage: str, title: str, depends: str = "") -> Path:
    ident, slug = name.split("-", 1)
    folder = root / ".sdlc" / "work" / name
    _write(folder / "intent.md", INTENT.format(
        id=ident, slug=slug, tier=tier, stage=stage, title=title, depends=depends,
        question="Which drafts count?",
    ))  # fmt: skip
    return folder


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A repo on `main` with four open changes and a shipped one: a Tier 1 and a Tier 2 built by
    hand, a factory run ready to ship, and a factory run with a reply that isn't a review."""
    root = tmp_path / "repo"
    root.mkdir()
    _write(root / "README.md", "a repo\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")

    one = _change(root, "001-reopen-drafts", 1, "plan", "Reopen drafts")
    _write(one / "notes.md", "# Notes\n\n- [ ] say why a draft closes\n")

    two = _change(root, "002-draft-history", 2, "design", "Draft history", "[1]")
    _write(two / "spec.md", "# 002 — spec\n\n<Numbered requirements.>\n<Design.>\n<Contracts.>\n")
    _write(two / "checks.md", "# Checks\n\n## lists drafts\n\n```sh\ntrue\n```\n")

    three = _change(root, "003-draft-export", 2, "test", "Draft export")
    _write(three / "runs" / "builder.sessions", "s-1\n")
    _write(three / "build" / "round-1.md", "Built.\n")
    _write(three / "build" / "round-2.md", "Reworked.\n")
    _write(three / "reviews" / "round-1" / "code.md",
           "VERDICT: CHANGES\n- CHANGE: src/a.py:1: a\n- CHANGE: src/a.py:2: b\n")  # fmt: skip
    _write(three / "reviews" / "round-1" / "test.md", "VERDICT: PASS\n")
    _write(three / "reviews" / "round-1" / "verified.md",
           "- KEPT: code: src/a.py:1: a\n- DROPPED: code: src/a.py:2: b — not so\n")  # fmt: skip
    _write(three / "reviews" / "round-2" / "code.md", "VERDICT: PASS\n")
    _write(three / "decision.md", "DECISION: READY\n\nIt does what the spec says.\n")
    _write(three / "decisions.md", "# Decisions\n\n"
           "- [x] D1 (code round 1, default): CSV or JSON → decided: CSV\n"
           "- [ ] D2 (builder round 2, default): keep the old flag\n")  # fmt: skip
    _patched(root, three)  # its answer built (456)

    four = _change(root, "004-draft-purge", 1, "build", "Draft purge")
    _write(four / "runs" / "builder.sessions", "s-2\n")
    _write(four / "reviews" / "round-1" / "code.md", "Looks fine to me.\n")
    _write(four / "decisions.md", "- [ ] D1 (code round 1, blocking): purge after 30 or 90 days?\n")

    _change(root, "005-old-thing", 1, "shipped", "Old thing")
    return root


def _cards(root: Path) -> dict[str, dict]:
    return {c["change"]: c for c in board.state(root)["changes"]}


@pytest.mark.portable
def test_a_factory_builds_unwritten_plan_is_off_its_card(repo) -> None:
    """597 R9: the card of a Tier 2 the factory builds leaves out its plan while it is the
    template, and shows one written; a hand-built Tier 2's scaffold still shows, unfilled."""
    template = (ROOT / "templates" / "plan.md").read_text(encoding="utf-8")
    hand = repo / ".sdlc" / "work" / "002-draft-history"
    built = repo / ".sdlc" / "work" / "003-draft-export"
    _write(hand / "plan.md", template)
    _write(built / "plan.md", template)
    cards = _cards(repo)
    two, three = cards["002-draft-history"], cards["003-draft-export"]
    assert "plan.md" in two["artifacts"] and "plan.md" in two["unfilled"]
    assert "plan.md" not in three["artifacts"] and "plan.md" not in three["unfilled"]
    _write(built / "plan.md", "# plan\n\n## Files to change\n\n- `src/a.py`\n")
    three = _cards(repo)["003-draft-export"]
    assert "plan.md" in three["artifacts"] and "plan.md" not in three["unfilled"]


@pytest.mark.portable
def test_every_open_change_is_on_the_board_with_its_next_step(repo) -> None:
    cards = _cards(repo)
    assert list(cards) == ["001-reopen-drafts", "002-draft-history", "003-draft-export",
                           "004-draft-purge"], "a shipped change is not open"  # fmt: skip
    one, two = cards["001-reopen-drafts"], cards["002-draft-history"]
    assert (one["tier"], one["stage"], one["mode"], one["column"]) == (
        1,
        "plan",
        "manual",
        "planned",
    )
    assert one["next"] == "plan mode, then build it"
    assert one["title"] == "001 — Reopen drafts" and one["open_questions"] == 1
    assert one["undone"] == ["say why a draft closes"] and one["issue"] is None
    assert one["files"] == ["intent.md", "notes.md"] and one["problems"] == []
    assert (two["column"], two["next"]) == ("designing", "plan mode, then build it")
    assert two["depends_on"] == ["001"] and two["unfilled"] == ["spec.md"] and two["checks"] == 1
    assert "rounds" not in two, "a change built by hand has no factory fields"
    assert "progress" not in one and "progress" not in two, "nor a step track"


@pytest.mark.portable
def test_a_factory_run_shows_its_rounds_decision_and_ledger(repo) -> None:
    three = _cards(repo)["003-draft-export"]
    assert (three["mode"], three["column"], three["decision"]) == ("factory", "ready", "READY")
    assert three["next"].startswith("/sdlc:ship")
    first, second = three["rounds"]
    assert first["reviews"] == {"code": {"verdict": "CHANGES", "changes": 2},
                                "test": {"verdict": "PASS", "changes": 0}}  # fmt: skip
    assert first["verified"] == {"kept": 1, "dropped": 1} and first["built"]
    assert second["reviews"] == {"code": {"verdict": "PASS", "changes": 0}}
    assert second["verified"] is None and three["built"] == [1, 2]
    assert three["pending"] == [] and [d["id"] for d in three["assumed"]] == ["D2"]
    assert three["cost"] is None, "no runs/costs.jsonl: no figure, never a guess"


@pytest.mark.portable
def test_a_superseded_default_is_not_assumed_on_the_board(repo) -> None:
    """105 R8: `decisions` ticks a superseded default, so the board, reading the ledger through
    `run_records.py`'s pattern, unedited, shows only the default that replaced it as assumed."""
    _write(repo / ".sdlc" / "work" / "003-draft-export" / "decisions.md", "# Decisions\n\n"
           "- [x] D1 (code round 1, default): CSV or JSON → decided: CSV\n"
           "- [x] D2 (builder round 1, default): no badge on a card → superseded by D3\n"
           "- [ ] D3 (builder round 2, default): keep was ESCALATE on a card\n")  # fmt: skip
    three = _cards(repo)["003-draft-export"]
    assert [d["id"] for d in three["assumed"]] == ["D3"] and three["pending"] == []


@pytest.mark.portable
def test_a_blocking_decision_or_an_unreadable_reply_needs_the_person(repo) -> None:
    four = _cards(repo)["004-draft-purge"]
    assert four["column"] == "needs-you"
    assert [d["text"] for d in four["pending"]] == ["purge after 30 or 90 days?"]
    assert any("round-1/code.md" in p for p in four["problems"])
    assert four["next"] == (
        "decide D1 in the session running /sdlc-factory:build 004 (rerun it if that session "
        "ended), and fix what its problems name"
    ), "the problem, as its column (098), and the decision that still waits (110); 2026-11-18-27"


def _worktree(
    root: Path, name: str, tier: int, stage: str, commit=(), dirty=(), factory=False
) -> Path:
    """A change in a worktree of its own, as `new --worktree` makes one, its intent committed on
    its branch, then a commit holding `commit` and uncommitted `dirty` paths."""
    tree = root / ".claude" / "worktrees" / name
    _git(root, "worktree", "add", "-q", "-b", name, str(tree), "main")
    folder = _change(tree, name, tier, stage, name.split("-", 1)[1])
    if factory:
        _write(folder / "runs" / "builder.sessions", "s-9\n")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", f"wip {name[:3]}")
    for rel in commit:
        _write(tree / rel, "changed\n")
    if commit:
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", "build")
    for rel in dirty:
        _write(tree / rel, "edited\n")
    return folder


@pytest.mark.portable
def test_a_change_built_by_hand_moves_on_as_its_branch_and_review_do(repo) -> None:
    """Nothing moves `stage:` on a change built by hand between `plan` and `shipped` (080), so the
    board reads how far it has got from what it touched and whether ship's review has run."""
    _worktree(repo, "006-draft-tags", 1, "plan", commit=["src/tags.py"])
    _worktree(repo, "007-draft-notes", 1, "plan", commit=[".sdlc/work/inbox.md", ".sdlc/last-id"])
    _worktree(repo, "008-draft-sort", 1, "plan", dirty=["src/sort.py"])
    folder = _worktree(repo, "009-draft-share", 1, "plan", commit=["src/share.py"])
    _write(folder / "findings.md", "# Findings\n")
    _worktree(repo, "010-draft-sync", 2, "plan", commit=["src/sync.py"])
    _worktree(repo, "011-draft-lock", 1, "build", commit=["src/lock.py"], factory=True)
    cards = _cards(repo)
    seen = {n: (c["column"], c["seen"]) for n, c in cards.items() if n >= "006"}
    assert seen == {
        "006-draft-tags": ("building", "build"),
        "007-draft-notes": ("planned", None),  # only its folder, the register and the counter
        "008-draft-sort": ("building", "build"),  # uncommitted, in its own worktree
        "009-draft-share": ("ready", "ready"),
        "010-draft-sync": ("planned", None),  # a Tier 2 with no spec yet
        "011-draft-lock": ("building", None),  # the factory moves its own stage line
    }
    assert cards["006-draft-tags"]["next"] == "build it, then /sdlc:ship"
    assert cards["009-draft-share"]["next"] == "/sdlc:ship"
    assert cards["001-reopen-drafts"]["column"] == "planned", "no branch: nothing to read"
    assert cards["006-draft-tags"]["stage"] == "plan", (
        "the board reads its stage line, never writes it"
    )


def _main_check(root: Path, command: str) -> None:
    """`[commands] check` committed on `main`, the base branch, which the hand gate runs."""
    _write(root / ".sdlc" / "config.toml", f'[commands]\ncheck = "{command}"\n')
    _git(root, "add", ".sdlc/config.toml")
    _git(root, "commit", "-q", "-m", "gate")


def _hand_gate(tree: Path, ident: str) -> int:
    return sdlc.cmd_gate(tree, ident)


@pytest.mark.parametrize("stage", ["plan", "build"])
def test_a_green_gate_moves_a_hand_built_card_to_ready_until_an_edit(repo, capsys, stage) -> None:
    """091 R8, R10: a current green record is `test`, `/sdlc:ship` next, before ship's review
    has run; an edit outside the change's folder makes it stale, and the card goes back."""
    _main_check(repo, "true")
    name = "012-draft-pins"
    folder = _worktree(repo, name, 1, stage, commit=["src/pins.py"])
    tree = sdlc.checkout_of(folder)
    card = _cards(repo)[name]
    assert (card["column"], card["gate"]) == ("building", None)
    assert _hand_gate(tree, "012") == 0
    capsys.readouterr()
    card = _cards(repo)[name]
    assert (card["column"], card["seen"], card["next"]) == ("ready", "ready", "/sdlc:ship")
    assert (card["gate"]["verdict"], card["gate"]["current"]) == ("PASS", True)
    assert card["stage"] == stage, "the board reads its stage line, never writes it"
    _write(tree / "src" / "pins.py", "edited again\n")
    card = _cards(repo)[name]
    assert (card["column"], card["gate"]["current"]) == ("building", False)
    assert card["next"] == "build it, then /sdlc:ship"


def test_a_red_gate_keeps_the_card_in_building_and_says_so(repo, capsys) -> None:
    """091 R9."""
    _main_check(repo, "exit 1")
    folder = _worktree(repo, "012-draft-pins", 1, "plan", commit=["src/pins.py"])
    assert _hand_gate(sdlc.checkout_of(folder), "012") == 1
    capsys.readouterr()
    card = _cards(repo)["012-draft-pins"]
    assert (card["column"], card["gate"]["verdict"], card["gate"]["current"]) == (
        "building", "FAIL", True,
    )  # fmt: skip
    assert card["next"] == "the gate is red: read build/gate.md, fix it, then sdlc.py gate 012"


@pytest.mark.portable
def test_a_factory_card_never_reads_a_hand_gate(repo) -> None:
    """091 R10: a factory run's gate is its own; a record in its folder moves nothing."""
    folder = _worktree(repo, "011-draft-lock", 1, "build", commit=["src/lock.py"], factory=True)
    _write(folder / "build" / "gate.md", "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\n")
    card = _cards(repo)["011-draft-lock"]
    assert "gate" not in card and card["seen"] is None and card["column"] == "building"
    assert _cards(repo)["001-reopen-drafts"]["gate"] is None


@needs_node
def test_the_gate_badge_is_built_as_text() -> None:
    """091 R10: the badge is a node of `h()`'s, its words its text, only for a record that is
    current: `card()` run under node."""
    gate = {"current": True, "verdict": "PASS", "command": None}
    cards = [{**CARD, "gate": gate}, {**CARD, "gate": {**gate, "verdict": "FAIL"}},
             {**CARD, "gate": {**gate, "current": False}}, CARD]  # fmt: skip
    got = _run_cards("input.map(card)", cards)
    badges = [[(n["attrs"]["class"], _text(n)) for n in _nodes(t, "span")
               if "gate-" in n["attrs"].get("class", "")] for t in got]  # fmt: skip
    assert badges == [[("badge gate-green", "gate green")], [("badge gate-red", "gate red")],
                      [], []], badges  # fmt: skip


@pytest.mark.portable
def test_a_shipped_change_waits_on_close_until_its_worktree_goes(served) -> None:
    root, url, _ = served
    _worktree(root, "012-draft-pins", 1, "shipped", commit=["src/pins.py"])
    card = _cards(root)["012-draft-pins"]
    assert (card["column"], card["next"]) == ("landing", "/sdlc:close 012")
    assert "005-old-thing" not in _cards(root), "shipped with no worktree: closed already"
    query = urllib.parse.urlencode({"change": "012-draft-pins", "path": "intent.md"})
    assert _get(f"{url}/file?{query}")[0] == 200
    _git(
        root,
        "worktree",
        "remove",
        "--force",
        str(root / ".claude" / "worktrees" / "012-draft-pins"),
    )
    assert "012-draft-pins" not in _cards(root)
    assert _get(f"{url}/file?{query}")[0] == 404


@pytest.mark.portable
def test_the_cost_is_summed_as_the_factory_sums_it(repo) -> None:
    folder = repo / ".sdlc" / "work" / "003-draft-export"

    def row(session, role, model, ms, usd=None) -> dict:
        out = {"session": session, "role": role, "model": model, "duration_ms": ms}
        return out if usd is None else {**out, "cost_usd": usd}

    rows = [
        row("s-1", "builder", "opus", 60000, 0.5),
        row("s-1", "builder", "opus", 30000, 0.75),
        row("s-2", "code", "haiku", 1000, 0.1),
        row("s-3", "test", "haiku", 500),
    ]
    _write(folder / "runs" / "costs.jsonl", "".join(json.dumps(r) + "\n" for r in rows) + "{bad\n")
    mine, theirs = sdlc.run_records.cost(folder), factory.run_cost(folder)
    for key in ("usd", "by_role", "by_model", "runs", "unknown"):
        assert mine[key] == theirs[key], key
    assert mine["usd"] == 0.85 and mine["duration_ms"] == 91500


@pytest.mark.portable
def test_the_costs_file_is_parsed_in_one_place(repo, monkeypatch) -> None:
    """752 (2026-12-31-6): `runs/costs.jsonl`'s totals are parsed by `run_records.parse_costs()`,
    and the board's `cost()` and the factory's `costs_of()` each build on it, adding only the
    time and the tokens."""
    data = (
        b"".join(
            json.dumps(r).encode() + b"\n"
            for r in [
                {"session": "s-1", "role": "builder", "cost_usd": 0.5, "duration_ms": 10, "in": 3},
                {"session": "s-1", "role": "builder", "cost_usd": 0.75, "duration_ms": 20, "in": 4},
                {"session": "s-2", "role": "code", "model": "haiku"},
            ]
        )
        + b"{bad\n"
    )
    parsed = sdlc.run_records.parse_costs(data)
    assert {k: parsed[k] for k in ("usd", "by_role", "by_model", "runs", "unknown")} == {
        "usd": 0.75, "by_role": {"builder": 0.75}, "by_model": {"unknown": 0.75},
        "runs": 3, "unknown": 2,
    }  # fmt: skip
    assert [r["session"] for r in parsed["rows"]] == ["s-1", "s-1", "s-2"]
    folder = repo / ".sdlc" / "work" / "003-draft-export"
    _write(folder / "runs" / "costs.jsonl", data.decode())
    said = {"usd": 9.0, "by_role": {}, "by_model": {}, "runs": 1, "unknown": 0,
            "rows": [{"session": "s", "duration_ms": 7, "in": 5}]}  # fmt: skip
    for records in (sdlc.run_records, factory.run_records):
        monkeypatch.setattr(records, "parse_costs", lambda data: dict(said))
    mine, theirs = sdlc.run_records.cost(folder), factory.costs_of(data)
    assert (mine["usd"], mine["duration_ms"]) == (9.0, 7), mine
    assert (theirs["usd"], theirs["tokens"]["in"]) == (9.0, 5), theirs


@pytest.mark.portable
def test_a_cost_file_with_a_byte_that_wont_decode_reads(repo) -> None:
    """401 (2026-12-08-32): a line holding a byte that won't decode is an unknown line, in the
    board's copy and the factory's alike, and the card still reads."""
    folder = repo / ".sdlc" / "work" / "003-draft-export"
    good = json.dumps({"session": "s-1", "role": "builder", "cost_usd": 0.5}).encode()
    bad = b'{"session": "s-\xff2", "role": "code", "cost_usd": 9}'
    path = folder / "runs" / "costs.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(good + b"\n" + bad + b"\n")
    mine, theirs = sdlc.run_records.cost(folder), factory.run_cost(folder)
    for key in ("usd", "by_role", "by_model", "runs", "unknown"):
        assert mine[key] == theirs[key], key
    assert mine["usd"] == 0.5 and mine["runs"] == 1 and mine["unknown"] == 1, mine
    assert _cards(repo)["003-draft-export"]["problems"] == []


@pytest.mark.portable
def test_the_factorys_cost_rows_are_the_one_parsers(repo) -> None:
    """777 (2026-12-31-13): `factory.cost_rows()` is `run_records.parse_costs()`'s rows: a line
    holding a byte that won't decode is skipped rather than stopping the agent about to start, and
    a row with no `session` is left out, as it is from every total."""
    folder = repo / ".sdlc" / "work" / "003-draft-export"
    assert factory.cost_rows(folder) == []
    good = json.dumps({"session": "s-1", "role": "builder", "cost_usd": 0.5}).encode()
    nameless = json.dumps({"role": "code", "cost_usd": 1}).encode()
    bad = b'{"session": "s-\xff2", "role": "code", "cost_usd": 9}'
    path = folder / "runs" / "costs.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(good + b"\n" + nameless + b"\n" + bad + b"\n")
    assert factory.cost_rows(folder) == [json.loads(good)]
    assert factory.cost_rows(folder) == sdlc.run_records.parse_costs(path.read_bytes())["rows"]


# 078's round 1, as its run left it on 2026-11-17 (each long line cut at `…`): the reviewer asked
# for one change, and the arbiter dropped it in other words than the reviewer's, so `verdicts`
# found the change answered no times and an answer to a change nobody asked for, and stopped.
STOP_CHANGE = (
    '.sdlc/REVIEW.md:50: The bullet says "The escapes from 047 and 050 are pinned by …" The commit'
    " history doesn't support that mapping. …"
)
STOP_DROPPED = (
    ".sdlc/REVIEW.md:50: the attribution of the two tests is wrong, so credit each to the change"
    " whose finding it pins."
)
STOP_PROBLEMS = [
    f"reviews/round-1/verified.md answers code: {STOP_CHANGE} 0 times, not once",
    f"reviews/round-1/verified.md answers code: {STOP_DROPPED}, which no review of round 1"
    " asks for",
]


def _stopped_run(root: Path, name: str = "013-draft-escapes", stage: str = "build") -> Path:
    """A factory run stopped as 078's was, after round 1's verification, with the record the
    supervisor's `verdicts --record` wrote from it:

        build/round-1.md            I added the two failure classes to `.sdlc/REVIEW.md`. …
                                    ## Evidence …
        reviews/round-1/code.md     VERDICT: CHANGES
                                    - CHANGE: .sdlc/REVIEW.md:50: The bullet says …
        reviews/round-1/verified.md - DROPPED: code: .sdlc/REVIEW.md:50: the attribution … — The
                                    attribution matches the history. …
    """
    folder = _change(root, name, 1, stage, "Review escape classes")
    _write(folder / "runs" / "builder.sessions", "s-3\n")
    _write(folder / "build" / "round-1.md", "I added the two failure classes to `.sdlc/REVIEW.md`."
           "\n\n## Evidence\n\n$ ./check.sh\n1848 passed\nexit: 0\n")  # fmt: skip
    _write(folder / "reviews" / "round-1" / "code.md",
           f"VERDICT: CHANGES\n\n- CHANGE: {STOP_CHANGE}\n\n## Notes\n\n- Fine.\n")  # fmt: skip
    _write(folder / "reviews" / "round-1" / "verified.md",
           f"- DROPPED: code: {STOP_DROPPED} — The attribution matches the history.\n")  # fmt: skip
    _write(folder / factory.run_records.STOPPED, factory.stop_text(name, "rerun", STOP_PROBLEMS))
    return folder


@pytest.mark.portable
def test_a_stopped_run_needs_the_person(repo) -> None:
    """R6: under Needs you, each problem as `verdicts` worded it, and the record's way on."""
    _stopped_run(repo)
    card = _cards(repo)["013-draft-escapes"]
    assert card["column"] == "needs-you"
    assert card["stopped"]["way"] == "rerun"
    assert card["stopped"]["problems"] == STOP_PROBLEMS
    assert card["next"] == factory.WAYS["rerun"].format(id="013")
    assert "the factory is building it" not in card["next"]
    assert card["problems"] == [], "a stop is not a file that won't read"


@pytest.mark.portable
def test_an_unreadable_stop_record_is_a_stop_as_in_status(repo) -> None:
    """R7, as 110 (2026-11-17-69) aligned it on `status`: a record that won't read is still a
    stop, whose way on is to read it, so the card and `/sdlc:status` say the same thing."""
    folder = _stopped_run(repo)
    _write(folder / factory.run_records.STOPPED, "stopped, somehow\n")
    card = _cards(repo)["013-draft-escapes"]
    assert card["stopped"] == sdlc.run_records.read_stop(folder), "the reading status shows"
    assert card["stopped"]["next"] == "read runs/stopped.md"
    assert card["column"] == "needs-you" and card["problems"] == []
    assert card["needs"] == ["stopped: read runs/stopped.md"]
    assert card["next"] == "read runs/stopped.md"


@pytest.mark.portable
def test_the_stop_record_says_why_and_reads_as_before(tmp_path) -> None:
    """120 (2026-11-17-82): the record's body holds the longer sentence, for the drawer, and the
    fields `status` and the card read are the short `NEXT:` and the problems, as before."""
    for way in factory.WAYS:
        text = factory.stop_text("013-draft-escapes", way, ["it broke"])
        # The words `stop_text()` fills a way with when it has no park to name.
        words = {"id": "013", "resource": "the resource", "holder": "unknown"}
        why = factory.WAYS_WHY[way].format(**words)
        assert why in text.splitlines(), way
        for regex in (
            factory.run_records.STOPPED_RE,
            factory.run_records.NEXT_RE,
            factory.run_records.PROBLEM_RE,
        ):
            assert not regex.match(why), (way, regex.pattern)
        _write(tmp_path / factory.run_records.STOPPED, text)
        assert sdlc.run_records.read_stop(tmp_path) == {
            "way": way, "next": factory.WAYS[way].format(**words), "problems": ["it broke"]
        }  # fmt: skip


@pytest.mark.portable
def test_a_long_next_step_wraps_inside_its_card() -> None:
    """120 (2026-11-17-81): a long unbroken token in `next:` breaks inside the card at any width,
    as the title, the needs line and the flags already do."""
    css, _ = _page_parts()
    rule = re.search(r"\.next code \{([^}]*)\}", css)
    assert rule and "overflow-wrap: anywhere" in rule.group(1), rule


@pytest.mark.portable
def test_a_stop_hides_the_step_track_as_it_always_has(repo) -> None:
    """120 (2026-11-17-83): `_progress()`'s stop test, parenthesised, reads as before: a stop
    `status` read hides the track at any stage, a record on disk only at `build`."""
    folder = _run_at(repo, "build")

    def track(stage: str, stopped: dict | None) -> dict | None:
        entry = {"stage": stage, "tier": 2, "built": [], "decision": None, "stopped": stopped}
        return board._progress(entry, folder, [], {}, board._since("2026-11-17T10:00:00Z") + 60)

    assert track("build", None) is not None
    assert track("build", {"way": "rerun"}) is None
    assert track("test", {"way": "rerun"}) is None
    _write(
        folder / factory.run_records.STOPPED, factory.stop_text(folder.name, "rerun", ["it broke"])
    )
    assert track("build", None) is None
    assert track("test", None) is not None, "a record left at another stage is no stop"


@pytest.mark.portable
def test_a_stop_record_counts_only_at_build(repo) -> None:
    """R8: a run shipped by hand keeps its record in history, and the board reads past it."""
    _stopped_run(repo, "013-draft-escapes", "design")
    folder = _stopped_run(repo, "014-draft-stale", "test")
    _write(folder / "decision.md", "DECISION: READY\n")
    cards = _cards(repo)
    assert cards["013-draft-escapes"]["column"] == "designing"
    assert cards["013-draft-escapes"]["stopped"] is None
    assert (cards["014-draft-stale"]["column"], cards["014-draft-stale"]["stopped"]) == (
        "ready",
        None,
    )
    shipped = _worktree(repo, "015-draft-shipped", 1, "shipped", commit=["src/x.py"], factory=True)
    _write(shipped / factory.run_records.STOPPED, "not even readable\n")
    card = _cards(repo)["015-draft-shipped"]
    assert (card["column"], card["problems"]) == ("landing", [])


@pytest.mark.portable
def test_a_resumed_run_goes_back_to_build(repo) -> None:
    """R9: a reading that finds the cause gone removes the record, and the card is a run again."""
    folder = _stopped_run(repo)
    (folder / factory.run_records.STOPPED).unlink()
    card = _cards(repo)["013-draft-escapes"]
    assert (card["column"], card["stopped"]) == ("building", None)
    assert card["next"] == "the factory is building it: wait for its decision"


@pytest.mark.portable
def test_the_boards_opening_is_a_pinned_copy() -> None:
    """140 R8, 163 R7: the board, `status`, the metrics and the factory read a round's verdicts
    and the decision through `run_records.opening()`, case for case over the shared table."""
    cases = json.loads((ROOT / "tests" / "fixtures" / "opening-cases.json").read_text("utf-8"))
    records = sdlc.run_records
    for case in cases:
        regex = {"verdict": records.VERDICT_RE, "decision": records.DECISION_RE}[case["kind"]]
        mine = records.opening(case["lines"], regex)
        assert ([mine[0], mine[1].group(1)] if mine else None) == case["answer"], case


@pytest.mark.portable
def test_the_board_reads_a_verdict_and_a_decision_after_prose(tmp_path) -> None:
    """140 R8: a round's reply and a decision whose answer follows prose read on the board as
    `verdicts` reads them, never as a problem."""
    folder = tmp_path / "008-reopen-drafts"
    (folder / "reviews" / "round-1").mkdir(parents=True)
    (folder / "build").mkdir()
    (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
    (folder / "reviews" / "round-1" / "code.md").write_text(
        "Read it all.\n\nVERDICT: CHANGES\n- CHANGE: src/drafts.py:3: saves twice\n", "utf-8"
    )
    (folder / "reviews" / "round-1" / "test.md").write_text(
        "Hmm.\nVERDICT: PASS\nVERDICT: CHANGES\n", encoding="utf-8"
    )
    (folder / "decision.md").write_text("I read every round.\n\nDECISION: READY\n", "utf-8")
    problems: list[str] = []
    found = sdlc.run_records.card_reading(folder, problems)
    assert found["rounds"][0]["reviews"]["code"] == {"verdict": "CHANGES", "changes": 1}
    assert found["decision"] == "READY"
    assert problems == [factory._no_verdict(1, "test")], problems
    assert sdlc.run_records.reviewed(folder, 1) == 1


@pytest.mark.portable
def test_a_change_s_issue_link_is_built_from_the_remote_only_when_github_numbers_it(
    repo,
) -> None:
    _git(repo, "remote", "add", "origin", "git@github.com:someone/drafts.git")
    cfg = sdlc.load_config(repo)[0]
    assert board._issue_base(repo, cfg) is None, "local numbering has no issue to link"
    _write(repo / ".sdlc" / "config.toml", '[archive]\ntarget = "github"\n')
    cfg = sdlc.load_config(repo)[0]
    assert board._issue_base(repo, cfg) == "https://github.com/someone/drafts/issues/"
    assert (
        _cards(repo)["002-draft-history"]["issue"] == "https://github.com/someone/drafts/issues/2"
    )


# `ssh -G <host>` for a config with two aliases; each call is a line of its log.
FAKE_SSH = """\
#!/bin/sh
echo "$*" >> "$FAKE_SSH_LOG"
case "$2" in
  gh-work) name=github.com ;;
  gitlab-work) name=gitlab.com ;;
  *) name=$2 ;;
esac
printf 'host %s\\nhostname %s\\n' "$2" "$name"
"""


@pytest.mark.parametrize(
    "url, linked, asked",
    [
        ("git@gh-work:o/r.git", True, ["-G gh-work"]),
        ("ssh://git@gh-work:22/o/r", True, ["-G gh-work"]),
        ("git@github.com:o/r.git", True, []),
        ("ssh://git@github.com:22/o/r", True, []),
        ("https://github.com/o/r", True, []),
        ("git@gitlab-work:o/r.git", False, ["-G gitlab-work"]),
        ("https://notgithub.com/o/r.git", False, []),
        ("git@gh-work:x/o/r.git", False, ["-G gh-work"]),
    ],
)
def test_the_issue_link_reads_the_remote_as_the_tracker_does(
    repo, tmp_path, monkeypatch, url, linked, asked
) -> None:
    """547: an SSH alias of github.com's links as github.com does, and another host has no link.
    `ssh` is asked for its configuration alone, once however often the page polls."""
    log, fake = tmp_path / "ssh.log", tmp_path / "bin" / "ssh"
    _write(fake, FAKE_SSH)
    fake.chmod(0o755)
    monkeypatch.setenv("FAKE_SSH_LOG", str(log))
    monkeypatch.setenv("PATH", f"{fake.parent}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setattr(board, "_ISSUES", {}, raising=False)
    _git(repo, "remote", "add", "origin", url)
    _write(repo / ".sdlc" / "config.toml", '[archive]\ntarget = "github"\n')
    for _ in range(2):
        issue = _cards(repo)["002-draft-history"]["issue"]
        assert issue == ("https://github.com/o/r/issues/2" if linked else None)
    assert (log.read_text(encoding="utf-8").splitlines() if log.exists() else []) == asked


# ---------------------------------------------------------------- the server


@pytest.fixture
def served(repo):
    # Port 0 binds at once, so no other worker can take the port between choosing and binding it.
    server = board.serve(repo, 0)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield repo, f"http://127.0.0.1:{port}", port
    server.shutdown()
    server.server_close()


def _get(url: str, method: str = "GET", headers: dict | None = None) -> tuple[int, bytes, dict]:
    req = urllib.request.Request(url, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status, r.read(), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, e.read(), dict(e.headers)


@pytest.mark.portable
def test_the_board_answers_three_gets_and_nothing_else(served) -> None:
    root, url, _ = served
    code, body, headers = _get(url + "/")
    assert code == 200 and b"<title>Change board</title>" in body
    assert headers["Content-Type"].startswith("text/html")
    code, body, _ = _get(url + "/state.json")
    st = json.loads(body)
    assert code == 200 and st["board"] == "sdlc" and len(st["changes"]) == 4
    code, body, _ = _get(url + "/file?change=001-reopen-drafts&path=notes.md")
    assert code == 200 and b"say why a draft closes" in body
    for method in ("POST", "PUT", "DELETE", "PATCH"):
        assert _get(url + "/state.json", method)[0] == 405, method
    assert _get(url + "/anything")[0] == 404
    assert _get(url + "/state.json", headers={"Host": "evil.example:80"})[0] == 404, "rebinding"
    for host in ("127.0.0.1:0", "localhost:0", "127.0.0.1"):
        assert _get(url + "/state.json", headers={"Host": host})[0] == 404, host
    port = int(url.rsplit(":", 1)[1])
    assert _get(url + "/state.json", headers={"Host": f"localhost:{port}"})[0] == 200


@pytest.mark.portable
def test_file_never_leaves_an_open_change_s_folder(served) -> None:
    root, url, _ = served
    (root / "secret.txt").write_text("nope\n", encoding="utf-8")
    folder = root / ".sdlc" / "work" / "001-reopen-drafts"
    # 287 R8: a seed folder is a card's, never a file `/file` serves.
    _register(root)
    _seed_folder(root, "2026-11-12-1", "1")
    assert len(json.loads(_get(url + "/state.json")[1])["seed_drafts"]) == 1
    for change, path in [
        ("2026-11-12-1", "intent.md"),
        ("001-reopen-drafts", "../../reports/seeds/2026-11-12-1/intent.md"),
        ("001-reopen-drafts", "../../work/inbox.md"),
        ("001-reopen-drafts", "../../../secret.txt"),
        ("001-reopen-drafts", str(root / "secret.txt")),
        ("001-reopen-drafts", "missing.md"),
        ("009-no-such-change", "intent.md"),
        ("005-old-thing", "intent.md"),
        ("001-reopen-drafts", ""),
    ]:
        query = urllib.parse.urlencode({"change": change, "path": path})
        assert _get(f"{url}/file?{query}")[0] == 404, (change, path)
    try:
        (folder / "link.txt").symlink_to(root / "secret.txt")
    except OSError:
        return  # no symlinks without privileges on Windows: the rest has been checked
    assert _get(f"{url}/file?change=001-reopen-drafts&path=link.txt")[0] == 404


@pytest.mark.portable
def test_the_board_writes_nothing(served) -> None:
    root, url, _ = served
    _closed(root, "019-draft-closed", 2)
    _run_at(root, "review", 1)
    # 167 R13: a train card under way, so the board tries the run lock, which it must not create.
    _in_train(root, "stack", 1, "030-draft-land")
    # 287 R8: a register and seed folders, one with its spec-writer running, read and left alone.
    _register(root)
    _write(root / ".sdlc" / "reports" / ".gitignore", "*\n")
    running = _seed_folder(root, "2026-11-11-1", "2")
    _write(running / "runs" / "spec-writer.sessions", "s-1\n")
    _seed_folder(root, "2026-11-12-1", "1")
    _git(root, "add", "-A")
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    before = _git(root, "status", "--porcelain", "--ignored")
    listed = sorted(p.name for p in common.iterdir())
    reports = root / ".sdlc" / "reports"

    def held() -> dict[str, tuple[bytes, float]]:
        return {p.relative_to(reports).as_posix(): (p.read_bytes(), p.stat().st_mtime)
                for p in reports.rglob("*") if p.is_file()}  # fmt: skip

    kept = held()
    for path in ("/", "/state.json", "/file?change=003-draft-export&path=decision.md"):
        _get(url + path)
    st = json.loads(_get(url + "/state.json")[1])
    assert {c["change"]: c for c in st["changes"]}["016-draft-tags"]["progress"]["step"] == "review"
    # 675 R6: the count is every open entry nothing holds, the waiting seed included.
    assert st["register"]["count"] == 5 and len(st["seed_drafts"]) == 2
    _get(url + "/state.json", "POST")
    assert _git(root, "status", "--porcelain", "--ignored") == before
    assert held() == kept, "the seed folders are as they were"
    assert sorted(p.name for p in common.iterdir()) == listed, "nothing new in the git common dir"


@pytest.mark.portable
def test_a_second_board_reports_the_first_and_anything_else_is_refused(served, capsys) -> None:
    root, url, port = served
    assert board.cmd_board(root, port) == 0
    assert json.loads(capsys.readouterr().out) == {"url": f"{url}/", "serving": "already"}
    other = ThreadingHTTPServer(("127.0.0.1", 0), SimpleHTTPRequestHandler)
    threading.Thread(target=other.serve_forever, daemon=True).start()
    try:
        taken = other.server_address[1]
        assert board.cmd_board(root, taken) == 1
        assert f"port {taken}" in json.loads(capsys.readouterr().out)["refusals"][0]
    finally:
        other.shutdown()
        other.server_close()


def _bare_repo(path: Path) -> Path:
    """A second repo, unrelated to `repo`, with one open change. Its commit's author is
    conftest's `git_identity`, set for every test, as `repo`'s is."""
    path.mkdir()
    _write(path / "README.md", "another repo\n")
    _git(path, "init", "-q", "-b", "main")
    _git(path, "add", "-A")
    _git(path, "commit", "-q", "-m", "init")
    _change(path, "001-other-thing", 1, "plan", "Other thing")
    return path


@pytest.mark.portable
def test_the_board_names_its_repo_by_id_not_by_path(repo, tmp_path) -> None:
    """167 R1: `repo_id` is the same from the main checkout and a worktree, differs between two
    repos, and the payload carries no absolute path."""
    other = _bare_repo(tmp_path / "other")
    tree = _worktree(repo, "040-draft-tree", 1, "plan").parents[2]
    main_st, tree_st, other_st = board.state(repo), board.state(tree), board.state(other)
    assert re.fullmatch(r"[0-9a-f]{16}", main_st["repo_id"]), main_st["repo_id"]
    assert tree_st["repo_id"] == main_st["repo_id"], "a worktree shows its main checkout's repo"
    assert other_st["repo_id"] != main_st["repo_id"], "two repos, two ids"
    home = sdlc.main_root(repo)
    for st in (main_st, tree_st):
        body = json.dumps(st, ensure_ascii=False)
        for path in {str(home), home.as_posix(), str(home.resolve()), str(repo)}:
            assert path not in body, path


@pytest.mark.portable
def test_another_repos_board_is_a_refusal(served, capsys, tmp_path) -> None:
    """167 R3: a board on the port that shows another repo is refused, naming the port, and never
    reported as `already`."""
    root, url, port = served
    other = _bare_repo(tmp_path / "other")
    assert board.cmd_board(other, port) == 1
    out = json.loads(capsys.readouterr().out)
    assert "serving" not in out, out
    refusal = out["refusals"][0]
    assert f"port {port}" in refusal and "another repo's board" in refusal, refusal
    assert "--port" in refusal, refusal
    # The first board's own repo still reads it as its own.
    assert board.cmd_board(root, port) == 0
    assert json.loads(capsys.readouterr().out)["serving"] == "already"


@pytest.mark.portable
def test_a_board_that_names_no_repo_is_a_refusal(repo, capsys) -> None:
    """167 R4: a board from an older plugin copy answers `"board": "sdlc"` with no `repo_id`: it
    is refused as another repo's would be, never `already`."""

    class Old(SimpleHTTPRequestHandler):
        def do_GET(self) -> None:
            body = json.dumps({"board": "sdlc", "repo": "repo", "changes": []}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args) -> None:
            pass

    old = ThreadingHTTPServer(("127.0.0.1", 0), Old)
    threading.Thread(target=old.serve_forever, daemon=True).start()
    try:
        taken = old.server_address[1]
        assert board.cmd_board(repo, taken) == 1
        out = json.loads(capsys.readouterr().out)
        assert "serving" not in out, out
        assert f"port {taken}" in out["refusals"][0], out
        assert "another repo's board" in out["refusals"][0], out
    finally:
        old.shutdown()
        old.server_close()


# ---------------------------------------------------------------- the page


@pytest.mark.portable
def test_the_page_is_self_contained_and_never_parses_data_as_html() -> None:
    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    assert not re.search(r"""(src|href)\s*=\s*["']?(https?:)?//""", page), "nothing external"
    assert "<link" not in page and "@import" not in page
    for sink in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval("):
        assert sink not in page, sink
    assert "textContent" in page
    for column in ("planned", "designing", "building", "ready", "landing", "needs-you"):
        assert f'key: "{column}"' in page, column


@pytest.mark.portable
def test_no_column_key_is_a_class_the_page_styles_on_its_own() -> None:
    # A card carries its column's key as a class (`card close`), so a rule for that class
    # anywhere but on a `.col`, a `.card` or a card's row (`yours needs-you`, 457 R8) restyles
    # every card in the column.
    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    keys = set(re.findall(r'\{ key: "([^"]+)"', page))
    assert {"ready", "landing", "needs-you"} <= keys
    css = re.search(r"<style>(.*?)</style>", page, re.S).group(1)
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    clashes = []
    for block in re.findall(r"([^{}]+)\{", css):
        for selector in block.split(","):
            if selector.strip().startswith("@"):
                continue
            for compound in re.split(r"[\s>+~]+", selector.strip()):
                classes = set(re.findall(r"\.([A-Za-z_][\w-]*)", compound))
                if classes & keys and not classes & {"col", "card", "yours"}:
                    clashes.append(selector.strip())
    assert not clashes, clashes


# ---------------------------------------------------------------- progress (088)

FULL = ["code", "security", "test", "behaviour"]


def _run_at(
    root: Path,
    step: str | None,
    rnd: int | None = 1,
    name: str = "016-draft-tags",
    tier: int = 2,
    since: str = "2026-11-17T10:00:00Z",
    after: str | None = None,
    gate: bool = True,
) -> Path:
    """A factory run at `stage: build` whose supervisor's last reading named `step`, the record
    written by `factory.py`'s own writer; `None` leaves no record. With `gate`, its round's gate
    record is a pass the records ledger vouches for, as a run past its gate has (741)."""
    folder = _change(root, name, tier, "build", "Draft tags")
    _write(folder / "runs" / "builder.sessions", "s-1\n")
    if step is not None:
        out = {"next": step, "round": rnd, "limit": 3, "reviewers": FULL}
        _write(folder / factory.run_records.STEP, factory.step_text(out, since, after))
    if gate and rnd:
        _vouch(root, folder, f"build/round-{rnd}.gate.md", "## Attempt 1\n\nVerdict: PASS\n")
    return folder


def _states(card: dict) -> list[str]:
    return [s["state"] for s in card["progress"]["steps"]]


TRACKS = {
    "build": ["current", "todo", "todo", "todo", "todo", "todo"],
    "gate": ["done", "current", "todo", "todo", "todo", "todo"],
    "fix": ["done", "current", "todo", "todo", "todo", "todo"],
    "review": ["done", "done", "current", "todo", "todo", "todo"],
    "arbitrate": ["done", "done", "done", "current", "todo", "todo"],
    "rework": ["done", "done", "done", "done", "current", "todo"],
    "approve": ["done", "done", "done", "done", "done", "current"],
    "decide": ["done", "done", "paused", "todo", "todo", "todo"],
    "done": ["done"] * 6,
}


@pytest.mark.portable
@pytest.mark.parametrize("step", list(TRACKS))
def test_a_factory_card_shows_its_step_track(repo, step) -> None:
    """R4: the record's step is current, those before it done, those after it to do."""
    _run_at(repo, step, 1, after="review")
    progress = _cards(repo)["016-draft-tags"]["progress"]
    assert [s["name"] for s in progress["steps"]] == list(board.TRACK)
    assert [s["state"] for s in progress["steps"]] == TRACKS[step]
    assert progress["step"] == step and progress["limit"] == 3
    labels = {s["name"]: s["label"] for s in progress["steps"]}
    assert (labels["gate"] == "fixing") == (step == "fix")
    if step in ("decide", "done"):
        assert progress["elapsed"] is None and progress["fraction"] is None, "no bar"
    else:
        assert progress["elapsed"] >= 0 and progress["round"] == 1


@pytest.mark.portable
@pytest.mark.parametrize("step", ["upgrade", "spec"])
def test_an_upgrade_pauses_the_step_track(repo, step) -> None:
    """112 R13: an upgrade and its spec pause the track where the run was, as a decide does, from
    `run_records.py`'s `PAUSES`, which the board reads."""
    _run_at(repo, step, 2, after="review")
    progress = _cards(repo)["016-draft-tags"]["progress"]
    assert progress is not None, "the track is kept, not dropped"
    assert [s["state"] for s in progress["steps"]] == TRACKS["decide"]
    assert progress["paused"] is True and progress["elapsed"] is None


@pytest.mark.portable
def test_an_early_stop_shows_on_the_card(repo) -> None:
    """2026-11-18-33: a run that stopped early (its record's `- STUCK:` and `- UNTESTABLE:` lines)
    says so on its `approve` step and names each reason, rather than reading as a plain approve;
    a run with none reads as before."""
    stuck, line = "code: src/a.py:1: rename a", "R4: judged by eye, no test can show it"
    folder = _run_at(repo, "approve", rnd=2)
    card = _cards(repo)["016-draft-tags"]
    assert card["progress"]["early"] is None
    assert card["progress"]["steps"][-1]["label"] == "approve"
    out = {"next": "approve", "round": 2, "limit": 3, "reviewers": FULL, "stuck": [stuck],
           "untestable": [line]}  # fmt: skip
    _write(folder / factory.run_records.STEP, factory.step_text(out, "2026-11-17T10:00:00Z"))
    card = _cards(repo)["016-draft-tags"]
    progress = card["progress"]
    assert progress["early"] == {"stuck": [stuck], "untestable": [line]}
    assert _states(card) == TRACKS["approve"] and progress["step"] == "approve"
    assert progress["steps"][-1]["label"] == "approve (stuck, untestable)"
    out["untestable"] = []
    _write(folder / factory.run_records.STEP, factory.step_text(out, "2026-11-17T10:00:00Z"))
    assert _cards(repo)["016-draft-tags"]["progress"]["steps"][-1]["label"] == "approve (stuck)"
    assert card["column"] == "building" and card["needs"] == [], "the approver is still to decide"


def test_the_review_step_names_the_reviewers_the_builder_skipped(repo) -> None:
    """569 R11: a run whose builder skipped reviewers labels its review step `reviews k/n,
    builder skipped <roles>`, the reasons its title; without skips the label is today's."""
    folder = _run_at(repo, "review", rnd=1)
    step = next(s for s in _cards(repo)["016-draft-tags"]["progress"]["steps"]
                if s["name"] == "review")  # fmt: skip
    assert step["label"] == "reviews 0/4" and "title" not in step
    skipped = [{"role": "behaviour", "why": "only README prose changed"},
               {"role": "test", "why": "no requirement's test changed"}]  # fmt: skip
    out = {"next": "review", "round": 1, "limit": 2, "reviewers": ["code"], "depth": "light",
           "panel": {"skipped": skipped}}  # fmt: skip
    _write(folder / factory.run_records.STEP, factory.step_text(out, "2026-11-17T10:00:00Z"))
    step = next(s for s in _cards(repo)["016-draft-tags"]["progress"]["steps"]
                if s["name"] == "review")  # fmt: skip
    assert step["label"] == "reviews 0/1, builder skipped behaviour, test"
    assert step["title"] == (
        "behaviour: only README prose changed; test: no requirement's test changed"
    )


def test_the_review_step_names_the_ui_reviewers_left_out(repo) -> None:
    """651 R14: a round whose UI reviewers were left out, their shots the base's, labels its review
    step `left out <roles>` as it names a builder's skip, each reason in its title."""
    folder = _run_at(repo, "review", rnd=1)
    why = "its screenshots match the base's on every page and width"
    skipped = [{"role": "behaviour", "why": "only README prose changed"}]
    left = [{"role": "ui", "why": why}, {"role": "ux", "why": why}]
    out = {"next": "review", "round": 1, "limit": 2, "reviewers": ["code"], "depth": "light",
           "panel": {"skipped": skipped, "left_out": left}}  # fmt: skip
    _write(folder / factory.run_records.STEP, factory.step_text(out, "2026-11-17T10:00:00Z"))
    step = next(s for s in _cards(repo)["016-draft-tags"]["progress"]["steps"]
                if s["name"] == "review")  # fmt: skip
    assert step["label"] == "reviews 0/1, builder skipped behaviour, left out ui, ux", step
    assert step["title"] == f"behaviour: only README prose changed; ui: {why}; ux: {why}", step


@needs_node
def test_the_review_cell_s_hover_leads_with_what_the_builder_skipped() -> None:
    """569 R11, D9: the page renders the round under way's review cell with its hover text led by
    `builder skipped <role>: <why>`, then what the reviewers said; with no skips, what they said
    alone, as before."""
    review = {"name": "review", "state": "current",
              "label": "reviews 2/2, builder skipped behaviour"}  # fmt: skip

    def hover(step: dict) -> str | None:
        progress = {
            "kind": "build",
            "round": 1,
            "limit": 2,
            "fraction": None,
            "elapsed": None,
            "steps": [{"name": "build", "state": "done", "label": "build"}, step],
        }
        got = _run_cards(
            "roundRows(input)",
            {**CARD, "progress": progress, "rounds": [ROUND_ONE], "land_rounds": []},
        )
        [cell] = [n for n in _nodes(got, "span") if "reviews" in _text(n)]
        return cell["attrs"].get("title")  # fmt: skip

    said = "code: CHANGES 2, test: PASS"
    skipped = hover({**review, "title": "behaviour: only README prose changed"})
    assert skipped == f"builder skipped behaviour: only README prose changed · {said}", skipped
    assert hover({**review, "label": "reviews 2/2"}) == said


@needs_node
def test_an_early_stop_is_a_state_line_never_a_flag() -> None:
    """2026-11-18-33, 283: the page says an early stop on a neutral state line, never red, since
    the approver weighs it: one reason in full, stuck or untestable, more counted, folding under
    the card."""
    stuck, line = "code: src/a.py:1: rename a", "R4: judged by eye, no test can show it"
    p = {"kind": "build", "fraction": None, "elapsed": None, "steps": []}
    both = {**p, "early": {"stuck": [stuck], "untestable": [line]}}
    got = _run_cards("[...input.slice(0, 3).map(progressNotes), card(input[3])]", [
        {**p, "early": {"stuck": [stuck], "untestable": []}},
        {**p, "early": {"stuck": [], "untestable": [line]}},
        both,
        {**CARD, "mode": "factory", "progress": {**both, "step": "approve"}},
    ])  # fmt: skip
    said = [[(n["attrs"]["class"], _text(n)) for n in notes] for notes in got[:3]]
    assert said == [
        [("state", f"stopped early: kept two rounds running: {stuck}")],
        [("state", f"stopped early: no test can show {line}")],
        [("state", "stopped early, for the approver: 2 reasons")],
    ], said
    [fold] = _nodes(got[3], "details")
    assert _text(_nodes(fold, "summary")) == "2 reasons it stopped early"
    assert [_text(li) for li in _nodes(fold, "li")] == [
        f"kept two rounds running: {stuck}", f"no test can show {line}"
    ]  # fmt: skip
    assert not [n for t in got[:3] for n in t if "flag" in n["attrs"]["class"]], "never red"


@pytest.mark.portable
def test_the_step_record_drops_an_empty_untestable_answer() -> None:
    """166: core's `read_step()` reads `- UNTESTABLE: none.` as no untestable requirement, as
    `factory.py`'s does, and a real one as one."""
    head = "STEP: approve\nROUND: 1\nLIMIT: 3\nREVIEWERS: code\nSINCE: 2026-11-17T10:00:00Z\n"
    for read in (sdlc.run_records.read_step, factory.run_records.read_step):
        assert read(head + "- UNTESTABLE: none.\n- UNTESTABLE: N/A\n")["untestable"] == []
        real = read(head + "- UNTESTABLE: R3 needs a live GitHub\n")["untestable"]
        assert real == ["R3 needs a live GitHub"]


@pytest.mark.portable
def test_a_handback_step_fills_the_track(repo) -> None:
    """272: a reading that named `handback` (the decision in, the change still at `stage: build`)
    is every step done, as `done` is: only the move to `stage: test` is owed."""
    _run_at(repo, "handback", 1)  # no decision.md: the step record alone fills the track
    assert _states(_cards(repo)["016-draft-tags"]) == ["done"] * 6


@pytest.mark.portable
def test_a_decision_or_a_stop_overrides_the_record(repo) -> None:
    """R4: a valid decision is every step done, at the stage it belongs to (098); a stop shown
    has no track at all."""
    folder = _run_at(repo, "review")
    _write(folder / "build" / "round-1.md", "Built.\n")
    _write(folder / "decision.md", "DECISION: ESCALATE\n\nAsk them.\n")
    intent = folder / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace("stage: build", "stage: test"),
                      encoding="utf-8", newline="\n")  # fmt: skip
    assert _states(_cards(repo)["016-draft-tags"]) == ["done"] * 6
    stopped = _run_at(repo, "stop", None, name="017-draft-stop")
    _write(
        stopped / factory.run_records.STOPPED,
        factory.stop_text("017-draft-stop", "rerun", ["it broke"]),
    )
    assert _cards(repo)["017-draft-stop"]["progress"] is None
    assert _cards(repo)["003-draft-export"]["progress"]["steps"][-1]["state"] == "done", "READY"


@pytest.mark.portable
def test_reviews_count_up_as_they_land(repo) -> None:
    """R5: `n` is counted on every request from the round's folder; `m` is the record's."""
    folder = _run_at(repo, "review", 2)
    review = _cards(repo)["016-draft-tags"]["progress"]["steps"][2]
    assert review["label"] == "reviews 0/4"
    _write(folder / "reviews" / "round-2" / "code.md", "VERDICT: PASS\n")
    _write(folder / "reviews" / "round-2" / "verified.md", "- KEPT: code: a\n")
    _write(folder / "reviews" / "round-1" / "test.md", "VERDICT: PASS\n")
    assert _cards(repo)["016-draft-tags"]["progress"]["steps"][2]["label"] == "reviews 1/4"
    _write(folder / "reviews" / "round-2" / "test.md", "VERDICT: CHANGES\n- CHANGE: a\n")
    assert _cards(repo)["016-draft-tags"]["progress"]["steps"][2]["label"] == "reviews 2/4"


@pytest.mark.portable
def test_a_first_build_runs_from_its_builder_session(repo) -> None:
    """R6: no record and no builder report: the build is current since `builder.sessions`."""
    folder = _run_at(repo, None)
    progress = _cards(repo)["016-draft-tags"]["progress"]
    assert _states({"progress": progress}) == TRACKS["build"] and progress["round"] == 1
    _write(folder / "build" / "round-1.md", "Built.\n")
    assert _cards(repo)["016-draft-tags"]["progress"] is None, "built, but no record: no track"


@pytest.mark.portable
def test_a_run_without_a_record_has_no_track(repo) -> None:
    """R6: a Tier 2 whose spec-writer returned no draft, or a run from before the record."""
    folder = _change(repo, "018-draft-spec", 2, "plan", "Draft spec")
    _write(folder / "runs" / "spec-writer.sessions", "s-1\n")
    _write(folder / "runs" / "costs.jsonl", '{"session": "s-1", "role": "spec-writer"}\n')
    cards = _cards(repo)
    assert cards["018-draft-spec"]["progress"] is None
    assert cards["001-reopen-drafts"].get("progress", "absent") == "absent", "by hand: no key"


@pytest.mark.portable
def test_a_designing_card_shows_its_spec_step(repo) -> None:
    """319: a change whose first spec is being drafted shows a `spec` step, read from the records
    the run already writes: running, timed from its spec-writer session's start, while that
    session hasn't returned; waiting on the person once `runs/spec-draft.md` is in. A returned
    session with no draft, a session past `AGENT_TIMEOUT`, a written spec and a card at `build`
    read as before."""
    sessions = Path("runs") / "spec-writer.sessions"
    returned = '{"session": "s-1", "role": "spec-writer"}\n'
    scaffold = "# spec\n\n<Numbered requirements.>\n<Design.>\n"

    def at(name: str, stage: str = "plan", files: dict | None = None, ago: float = 120) -> Path:
        folder = _change(repo, name, 2, stage, name)
        _write(folder / "spec.md", scaffold)
        _write(folder / sessions, "s-1\n")
        for rel, text in (files or {}).items():
            _write(folder / rel, text)
        then = time.time() - ago
        os.utime(folder / sessions, (then, then))
        return folder

    at("020-spec-running")
    at("021-spec-waits", files={"runs/costs.jsonl": returned, "runs/spec-draft.md": "# d\n"})
    # A revision resumes the one session, which already has its cost row, over the old draft:
    # the person's `(person, revise)` line, written after the draft, marks it running from then.
    revising = at("022-spec-revising", "design", {"runs/costs.jsonl": returned,
                                                  "runs/spec-draft.md": "# d\n"})  # fmt: skip
    drafted = time.time() - 600
    os.utime(revising / "runs" / "spec-draft.md", (drafted, drafted))
    _write(revising / "decisions.md", "# Decisions\n\n- [x] R1 (person, revise): name R2 first\n")
    asked = time.time() - 300
    os.utime(revising / "decisions.md", (asked, asked))
    # The revised draft returned after the line: waiting on the person again.
    revised = at("027-spec-revised", files={"runs/costs.jsonl": returned,
                                            "runs/spec-draft.md": "# d\n"})  # fmt: skip
    _write(revised / "decisions.md", "# Decisions\n\n- [x] R1 (person, revise): name R2 first\n")
    os.utime(revised / "decisions.md", (asked, asked))
    # A revise line older than `AGENT_TIMEOUT` is no running session.
    stale = at("028-spec-revise-stale", files={"runs/costs.jsonl": returned,
                                               "runs/spec-draft.md": "# d\n"})  # fmt: skip
    _write(stale / "decisions.md", "# Decisions\n\n- [x] R1 (person, revise): name R2 first\n")
    gone = time.time() - sdlc.run_records.AGENT_TIMEOUT - 60
    os.utime(stale / "runs" / "spec-draft.md", (gone - 60, gone - 60))
    os.utime(stale / "decisions.md", (gone, gone))
    at("023-spec-returned", files={"runs/costs.jsonl": returned})
    at("024-spec-stale", ago=sdlc.run_records.AGENT_TIMEOUT + 60)
    filled = at("025-spec-written", "design")
    _write(filled / "spec.md", "# spec\n\n## Requirements\n\n- R1. Written.\n")
    at("026-spec-built", "build")
    cards = _cards(repo)

    running = cards["020-spec-running"]["progress"]
    assert running["kind"] == "spec" and running["step"] == "spec"
    assert running["steps"] == [{"name": "spec", "state": "current", "label": "spec"}]
    assert running["running"] and not running["paused"]
    assert 120 <= running["elapsed"] < 600, running["elapsed"]
    assert running["fraction"] is None and running["round"] is None
    assert cards["020-spec-running"]["column"] == "designing"

    waits = cards["021-spec-waits"]["progress"]
    assert waits["steps"] == [{"name": "spec", "state": "paused", "label": "spec draft"}]
    assert waits["paused"] and not waits["running"] and waits["elapsed"] is None
    assert cards["021-spec-waits"]["column"] == "designing"

    revision = cards["022-spec-revising"]["progress"]
    assert revision["steps"][0]["state"] == "current" and revision["running"]
    assert 300 <= revision["elapsed"] < 600, revision["elapsed"]
    for name in ("027-spec-revised", "028-spec-revise-stale"):
        assert cards[name]["progress"]["steps"][0]["state"] == "paused", name
    for name in ("023-spec-returned", "024-spec-stale", "025-spec-written", "026-spec-built"):
        assert cards[name]["progress"] is None, name

    # The card's next step follows the track: wait while it runs, answer once the draft is in.
    assert cards["020-spec-running"]["next"] == (
        "the factory is drafting its spec: wait for it, or /sdlc-factory:build 020 if its "
        "session ended"
    )
    assert cards["021-spec-waits"]["next"] == (
        "answer the spec draft's question in the session running /sdlc-factory:build 021 (rerun "
        "it if that session ended)"
    )


@pytest.mark.portable
@pytest.mark.parametrize("drafted", [False, True])
def test_an_upgraded_runs_spec_keeps_its_paused_track(repo, drafted) -> None:
    """319: only a first draft records no step. An upgraded run at `plan`, its scaffold spec
    being drafted (`STEP: spec`), keeps the paused build track 112 R13 shows, its spec-writer
    running or its draft in."""
    folder = _change(repo, "029-spec-upgraded", 2, "plan", "Upgraded")
    _write(folder / "spec.md", "# spec\n\n<Numbered requirements.>\n<Design.>\n")
    _write(folder / "runs" / "builder.sessions", "s-0\n")
    out = {"next": "spec", "round": 2, "limit": 3, "reviewers": FULL}
    _write(
        folder / factory.run_records.STEP, factory.step_text(out, "2026-11-17T10:00:00Z", "review")
    )
    _vouch(repo, folder, "build/round-2.gate.md", "## Attempt 1\n\nVerdict: PASS\n")
    before = _cards(repo)["029-spec-upgraded"]["progress"]
    assert before["kind"] == "build" and before["step"] == "spec" and before["paused"]
    assert before["round"] == 2 and [s["state"] for s in before["steps"]] == TRACKS["decide"]
    _write(folder / "runs" / "spec-writer.sessions", "s-1\n")
    if drafted:
        _write(folder / "runs" / "costs.jsonl", '{"session": "s-1", "role": "spec-writer"}\n')
        _write(folder / "runs" / "spec-draft.md", "# d\n")
    assert _cards(repo)["029-spec-upgraded"]["progress"] == before


UPGRADED_NEXT = (
    "its factory run drafts the spec: follow it in the session running /sdlc-factory:build 029 "
    "(rerun it if that session ended)"
)


@pytest.mark.portable
@pytest.mark.parametrize("step", [None, "spec"])
def test_an_upgraded_run_at_plan_names_the_factory_build(repo, step) -> None:
    """401 (2026-12-08-33): a factory run upgraded to Tier 2 (`build/round-<P>.upgraded.md`) at
    `plan` never sends the person to `/sdlc:spec`: the factory run drafts its spec."""
    folder = _change(repo, "029-spec-upgraded", 2, "plan", "Upgraded")
    _write(folder / "spec.md", "# spec\n\n<Numbered requirements.>\n<Design.>\n")
    _write(folder / "runs" / "builder.sessions", "s-0\n")
    _write(folder / "build" / "round-1.md", "Built.\n")
    if step:
        out = {"next": step, "round": 2, "limit": 3, "reviewers": FULL}
        _write(
            folder / factory.run_records.STEP,
            factory.step_text(out, "2026-11-17T10:00:00Z", "review"),
        )
    assert _cards(repo)["029-spec-upgraded"]["next"] == "/sdlc:spec", "not upgraded yet"
    _write(folder / "build" / "round-2.upgraded.md", "Upgraded by D1.\n")
    assert _cards(repo)["029-spec-upgraded"]["next"] == UPGRADED_NEXT


@pytest.mark.portable
def test_a_garbled_step_record_is_a_problem(repo) -> None:
    folder = _run_at(repo, "review")
    _write(folder / factory.run_records.STEP, "running, probably\n")
    card = _cards(repo)["016-draft-tags"]
    assert card["progress"] is None
    assert any("runs/step.md" in p for p in card["problems"]), card["problems"]


@pytest.mark.portable
def test_the_step_record_is_a_pinned_copy() -> None:
    """R7: the factory's step writer reads back through the one reader the board reads."""
    gate = (ROOT / "plugins" / "factory" / "scripts" / "factory.py").read_text(encoding="utf-8")
    assert "Seconds: {seconds}" in gate and sdlc.run_records.SECONDS_RE.match("Seconds: 12.5")
    for out in (
        {"next": "review", "round": 2, "limit": 3, "reviewers": [*FULL, "ui"], "depth": "full"},
        {"next": "decide", "round": None, "limit": 2, "reviewers": ["code"], "depth": "light"},
        {
            "next": "review",
            "round": 1,
            "limit": 2,
            "reviewers": ["code"],
            "depth": "light",
            "panel": {"skipped": [{"role": "behaviour", "why": "only prose: no command changed"}]},
        },
        {"next": "mend", "round": 1, "limit": 3, "reviewers": FULL, "role": "builder"},
        {
            "next": "approve",
            "round": 2,
            "limit": 3,
            "reviewers": FULL,
            "stuck": ["code: a"],
            "untestable": ["R4: by eye"],
        },
    ):
        text = factory.step_text(out, "2026-11-17T10:00:00Z", "rework")
        skipped = (out.get("panel") or {}).get("skipped") or []
        assert sdlc.run_records.read_step(text)["skipped"] == skipped, "569 R10"
        assert sdlc.run_records.read_step(text)["role"] == out.get("role")
        assert sdlc.run_records.read_step(text)["reviewers"] == out["reviewers"]
        assert sdlc.run_records.read_step(text)["depth"] == out.get("depth")
    assert sdlc.run_records.read_step(text)["stuck"] == ["code: a"], (
        "the early stop's reason reads back"
    )


@pytest.mark.portable
def test_a_mend_keeps_the_skipped_reviewers_of_the_last_reading(tmp_path) -> None:
    """569 R10: `_record_mend()` writes the step as a mend keeping the last reading's `SKIPPED:`
    lines, so the board still names the builder's skips while a reviewer is mended."""
    path = tmp_path / factory.run_records.STEP
    skipped = [{"role": "behaviour", "why": "only README prose changed"}]
    out = {"next": "stop", "round": 1, "limit": 2, "reviewers": ["code"], "depth": "light",
           "panel": {"skipped": skipped}}  # fmt: skip
    _write(path, factory.step_text(out, "2026-11-22T14:02:00Z"))
    factory._record_mend(tmp_path, 1, "code")
    rec = sdlc.run_records.read_step(path.read_text(encoding="utf-8"))
    assert (rec["step"], rec["role"], rec["skipped"]) == ("mend", "code", skipped)


@pytest.mark.portable
def test_a_mend_step_reads_with_its_deadline(tmp_path) -> None:
    """233: `mending()` reads the mend `agent --task mend` recorded, its deadline the agent's own
    timeout past its start; any other step, a record without a start, or none, is no mend."""
    path = tmp_path / factory.run_records.STEP
    out = {"next": "mend", "round": 2, "limit": 3, "reviewers": FULL, "role": "code"}
    _write(path, factory.step_text(out, "2026-11-22T14:02:00Z"))
    assert sdlc.run_records.mending(tmp_path) == {
        "role": "code", "round": 2, "since": "2026-11-22T14:02:00Z",
        "deadline": "2026-11-22T17:02:00Z",
    }  # fmt: skip
    _write(path, factory.step_text({**out, "next": "stop"}, "2026-11-22T14:02:00Z"))
    assert sdlc.run_records.mending(tmp_path) is None
    _write(path, "STEP: mend\nROLE: code\n")
    assert sdlc.run_records.mending(tmp_path) is None
    path.unlink()
    assert sdlc.run_records.mending(tmp_path) is None


def _row(role: str, seconds: float | None) -> tuple[str, dict]:
    return role, ({} if seconds is None else {"duration_ms": int(seconds * 1000)})


# One closed factory run, in the order its sessions ended: a build, two review rounds with a
# arbitration and a rework between them, the approver, then the landing's own review.
RUN = [
    _row("spec-writer", 300), _row("builder", 100), _row("code", 30), _row("test", 50),
    _row("arbiter", 20), _row("builder", 40), _row("code", 10), _row("builder", None),
    _row("test", 12), _row("approver", 15), _row("code", 999), _row("builder", 999),
]  # fmt: skip


def _closed(
    root: Path, name: str, tier: int, rows=RUN, gates=(5.0, 6.0), land_gates=(), files=None
) -> None:
    """A factory change closed on `main`: its folder committed with the rows `factory.py`'s own
    `record_cost()` writes, its gate files and any other `files` (path in the folder: text),
    then removed by a `Close` commit."""
    folder = _change(root, name, tier, "shipped", name.split("-", 1)[1])
    for rel, text in (files or {}).items():
        _write(folder / rel, text)
    for i, (role, figures) in enumerate(rows):
        factory.record_cost(folder, f"s-{i}", role, "opus", figures)
    for file, seconds in (("round-1", gates), ("land-1", land_gates)):
        if not seconds:
            continue
        attempts = "".join(f"## Attempt {k}\n\nVerdict: PASS\nSeconds: {s}\n\n"
                           for k, s in enumerate(seconds, 1))  # fmt: skip
        _write(folder / "build" / f"{file}.gate.md", f"GATE: PASS\n\n{attempts}")
    _git(root, "add", "-A", str(folder))
    _git(root, "commit", "-q", "-m", f"Ship {name}")
    _git(root, "rm", "-rq", str(folder))
    _git(root, "commit", "-q", "-m", f"Close {name}")


@pytest.mark.portable
def test_patch_and_slow_gates_stay_out_of_typical_gate_times(repo) -> None:
    """619: a patch round's gate record and the slow gate's, gate kinds of their own now, add
    nothing to a round's or a landing's samples, and break no reading of the run."""
    slow = "BUILD: PASS\n\n## Attempt 1\n\nVerdict: PASS\nSeconds: 900.0\n\n"
    patch = "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nSeconds: 700.0\n\n"
    _closed(repo, "020-draft-a", 2, files={"build/land-1.build.md": slow,
                                           "build/patch-1.gate.md": patch})  # fmt: skip
    samples = board.history_samples(repo, "main")
    assert samples[("gate", 2, None)] == {"020-draft-a": [5.0, 6.0]}


@pytest.mark.portable
def test_typical_times_come_from_closed_factory_runs(repo) -> None:
    """R9: each step's samples, split by role and order, at the change's tier."""
    _closed(repo, "020-draft-a", 2)
    rows = [_row("builder", 200), _row("code", 70), _row("approver", 25)]
    _closed(repo, "021-draft-b", 2, rows, gates=(9.0,))
    _closed(repo, "022-draft-c", 2, rows, gates=())
    _closed(repo, "023-draft-d", 1, rows)
    _change(repo, "024-draft-manual", 2, "shipped", "Manual")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "Close 024-draft-manual")
    samples = board.history_samples(repo, "main")
    assert samples[("build", 2, None)] == {"020-draft-a": [100], "021-draft-b": [200],
                                      "022-draft-c": [200]}  # fmt: skip
    assert samples[("review", 2, None)]["020-draft-a"] == [50, 12], "the slowest of each round"
    assert samples[("arbitrate", 2, None)] == {"020-draft-a": [20]}
    assert samples[("rework", 2, None)] == {"020-draft-a": [40]}, (
        "a row with no duration is skipped"
    )
    assert samples[("approve", 2, None)]["020-draft-a"] == [15], (
        "the landing's rows are not the run's"
    )
    assert samples[("gate", 2, None)] == {"020-draft-a": [5.0, 6.0], "021-draft-b": [9.0]}
    assert set(samples[("build", 1, None)]) == {"023-draft-d"}
    table = board.typical_times(repo, "main")
    assert table["build/2"] == {"seconds": 200, "samples": 3}
    assert table["review/2"] == {"seconds": 60, "samples": 3}, "the median of every sample"
    assert "arbitrate/2" not in table and "build/1" not in table, "fewer than 3 changes: no figure"


@pytest.mark.portable
def test_the_estimate_is_capped_and_absent_without_history(repo) -> None:
    """R8: the bar never passes 95%, and a tier with 2 sampled changes has no typical time."""
    rows = [_row("builder", 60), _row("code", 60), _row("approver", 60)]
    for name in ("030-draft-a", "031-draft-b"):
        _closed(repo, name, 2, rows)
    _run_at(repo, "build", since="2000-01-01T00:00:00Z")
    progress = _cards(repo)["016-draft-tags"]["progress"]
    assert progress["elapsed"] > 0
    assert (progress["typical"], progress["fraction"], progress["samples"]) == (None, None, None)
    _closed(repo, "032-draft-c", 2, rows)
    progress = _cards(repo)["016-draft-tags"]["progress"]
    assert (progress["typical"], progress["fraction"], progress["samples"]) == (60, 0.95, 3)
    fresh = board._progress(
        {"stage": "build", "tier": 2, "built": [1], "decision": None, "stopped": None},
        repo / ".sdlc" / "work" / "016-draft-tags",
        [],
        {"build/2": {"seconds": 600, "samples": 3}},
        board._since("2000-01-01T00:00:00Z") + 60,
    )
    assert (fresh["elapsed"], fresh["fraction"]) == (60, 0.1)


@pytest.mark.portable
def test_history_is_read_once_per_base_branch_tip(repo, monkeypatch) -> None:
    """R10: one `rev-parse` a request; the walk again only once the tip moves."""
    rows = [_row("builder", 60)]
    for name in ("040-draft-a", "041-draft-b", "042-draft-c"):
        _closed(repo, name, 2, rows)
    walks = []
    real = sdlc._git

    def counting(root, *args):
        if "log" in args and any("costs.jsonl" in a for a in args):
            walks.append(args)
        return real(root, *args)

    monkeypatch.setattr(sdlc, "_git", counting)
    board.state(repo)
    board.state(repo)
    assert len(walks) == 1, walks
    _closed(repo, "043-draft-d", 2, [_row("builder", 600)])
    board.state(repo)
    assert len(walks) == 2
    assert board.typical_times(repo, "main")["build/2"]["samples"] == 4


def test_the_board_reads_a_renamed_base_without_a_restart(tmp_path: Path) -> None:
    """833: each reading detects the base branch afresh, as it reads the base's config afresh, so
    a base renamed while the board runs is the one the next reading names."""
    up = tmp_path / "up"
    up.mkdir()
    _git(up, "init", "-q", "-b", "trunk")
    _git(up, "commit", "-q", "--allow-empty", "-m", "init")
    root = tmp_path / "repo"
    _git(tmp_path, "clone", "-q", str(up), str(root))
    _git(root, "branch", "main")
    assert board.state(root)["trunk"] == "main"
    _git(root, "branch", "-D", "main")
    assert board.state(root)["trunk"] == "trunk"


PLAN = """\
# 050 — plan

## Files to change

- `src/tags.py`: the tags.
- `docs/tags.md` (new): what they are.
- src/other.py: untouched yet, its width read from
  `progress.fraction` on a wrapped line, which names nothing.
- tests/: a test each.
- `<Path + one line on what happens to it.>`
- The docs, as their own lines.

## Work order

- `src/not-a-file-to-change.py`
"""


@pytest.mark.portable
def test_the_plan_hint_counts_named_files_the_branch_touched(repo) -> None:
    """R11: the named paths of `## Files to change` the branch or its worktree has touched."""
    commit = ["src/tags.py", "tests/test_tags.py"]
    folder = _worktree(
        repo, "050-draft-tags", 2, "build", factory=True, commit=commit, dirty=["docs/tags.md"]
    )
    _write(folder / "plan.md", PLAN)
    assert board._plan_named(PLAN) == ["src/tags.py", "docs/tags.md", "src/other.py", "tests/"]
    assert _cards(repo)["050-draft-tags"]["progress"]["plan"] == {"named": 4, "touched": 3}
    _write(folder / "plan.md", "# plan\n\n## Files to change\n\n<Path.>\n<More.>\n")
    assert _cards(repo)["050-draft-tags"]["progress"]["plan"] is None, "an unfilled plan"
    one = _worktree(repo, "051-draft-pins", 1, "build", factory=True, commit=["src/tags.py"])
    _write(one / "plan.md", PLAN)
    assert _cards(repo)["051-draft-pins"]["progress"]["plan"] is None, "a Tier 1 change"
    _write(folder / "plan.md", "# plan\n\n## Files to change\n\nThe usual ones.\n")
    assert _cards(repo)["050-draft-tags"]["progress"]["plan"] is None, "no path named"


@pytest.mark.portable
def test_the_bar_is_drawn_from_the_capped_fraction() -> None:
    """R13, 455 R5, R18, 464 R8, R9: the only widths the page sets from data are
    `progress.fraction`'s and the machine bar's, capped at full, and the only other style the
    gauge's `--slots`, a whole number checked first; the step's time reads against its typical
    time, its basis in the title, never `estimate`."""
    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    script = re.search(r"<script>(.*?)</script>", page, re.S).group(1)
    widths = re.findall(r"width:\s*\$\{(.*?)\}%", script)
    assert sorted(widths) == sorted([
        "Math.round(p.fraction * 100)", "Math.round(Math.min(high, 1) * 100)",
    ]), widths  # fmt: skip
    rest = re.sub(r"style: `width: \$\{.*?\}%`", "", script)
    rest = rest.replace("style: `--slots: ${slots}`", "", 1)
    assert "style" not in rest, "no other style is set"


@needs_node
def test_the_bar_fills_to_the_steps_fraction() -> None:
    """R13, 455 R18: `progressNotes()` draws the bar at the step's fraction of its typical time,
    the time against the typical as text, and the plan's files touched."""
    p = {"kind": "build", "fraction": 0.42, "elapsed": 16, "typical": 38, "steps": [],
         "early": None, "plan": {"touched": 2, "named": 5}}  # fmt: skip
    got = _run_cards("progressNotes(input)", p)
    assert [n["kids"][0]["attrs"]["style"] for n in got if n["attrs"]["class"] == "bar"] == [
        "width: 42%"
    ], got
    meta = [_text(n) for n in got if n["attrs"]["class"] == "meta"]
    assert meta == ["16s · ~38s typical", "plan: 2 of 5 files touched"], meta


@needs_node
def test_a_step_s_state_is_in_its_text_and_the_bar_is_hidden_from_assistive_tech() -> None:
    """Round 1's ux changes: a step's state is said in its text, not by colour alone, and the bar,
    inside the card's button where a role would be dropped, is hidden; its figures are text.
    222 R16: a parked step says so too."""
    states = ["done", "current", "paused", "parked", "stopped", "todo"]
    p = {"kind": "build", "fraction": 0.5, "elapsed": 16, "typical": 32, "steps": [],
         "early": None}  # fmt: skip
    cells, notes = _run_cards(
        "[input.states.map((s) => stepCell(s, 'gate')), progressNotes(input.p)]",
        {"states": states, "p": p},
    )
    assert [(c["attrs"]["class"], _text(c)) for c in cells] == [
        ("step done", "✓ gate"), ("step current", "now: gate"),
        ("step paused", "waiting on you: gate"), ("step parked", "⏸ gate"),
        ("step stopped", "stopped: gate"), ("step todo", "gate"),
    ]  # fmt: skip
    [bar] = [n for n in notes if n["attrs"]["class"] == "bar"]
    assert bar["attrs"] == {"class": "bar", "aria-hidden": "true"}, "hidden, and no role"
    assert [_text(n) for n in notes if n["attrs"]["class"] == "meta"] == ["16s · ~32s typical"]


def _page_parts() -> tuple[str, str]:
    """The served page's stylesheet, comments dropped, and its script."""
    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    css = re.search(r"<style>(.*?)</style>", page, re.S).group(1)
    script = re.search(r"<script>(.*?)</script>", page, re.S).group(1)
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S), script


@pytest.mark.portable
def test_needs_you_and_stalled_lead_at_every_width() -> None:
    """099 (2026-11-17-24): no CSS `order` sets a look the DOM doesn't follow. The DOM's order is
    run under node in `test_the_attention_band_leads_the_flow_in_the_dom`."""
    css, _ = _page_parts()
    assert not re.search(r"(?<![\w-])order:", css), "the DOM is the order"


@needs_node
def test_the_attention_band_leads_the_flow_in_the_dom() -> None:
    """099 (2026-11-17-24), 450 R6, 455 R10: Needs you, then Stalled, lead the board in the DOM at
    every width, so Tab and a screen reader meet them first, as the eye does: one attention
    section, `col-needs-you`, headed by both counts and holding one gallery, the owed deploys, then
    Needs you's cards, then Stalled's, quiet when both are 0; no `col-stalled`, and both header
    links point to the band; the page asks no width to decide it."""
    busy = _state(
        _card("011", "landing"), _card("010", "stalled"), _card("009", "building"),
        _card("008", "needs-you"), deploys=[DEPLOYS["stopped"]],
    )  # fmt: skip
    drive = """
      const drawn = input.map((st) => {
        render(st);
        return [copyOf($("board")), copyOf($("states"))];
      });
      return [...drawn, media];
    """
    [board_, states], [idle, _], media = _run_page(drive, [busy, _state()])
    band, divider, flow = board_["kids"]
    assert (band["attrs"]["id"], band["attrs"]["class"]) == (
        "col-needs-you",
        "col needs-you attention",
    )
    assert _text(_nodes(band, "h2")) == "Needs you 2 · Stalled 1"
    assert _shown_cards(band) == ["291-open-three", "008-change", "010-change"]
    assert len(_classed(band, "cards")) == 1, "one gallery"
    assert _text(divider) == "Workflow · 2 in flow"
    columns = ["planned", "designing", "building", "ready", "landing"]
    assert [c["attrs"]["id"] for c in flow["kids"]] == [f"col-{c}" for c in columns]
    links = [
        (a["attrs"]["data-col"], a["attrs"]["href"], _text(_nodes(a, "span")))
        for a in _nodes(states, "a")
    ]
    assert links == [
        ("needs-you", "#col-needs-you", "2"), ("stalled", "#col-needs-you", "1"),
        ("planned", "#col-planned", "0"), ("designing", "#col-designing", "0"),
        ("building", "#col-building", "1"), ("ready", "#col-ready", "0"),
        ("landing", "#col-landing", "1"),
    ], links  # fmt: skip
    quiet = idle["kids"][0]
    assert quiet["attrs"]["class"] == "col needs-you attention quiet"
    assert _text(quiet) == "Needs you 0 · Stalled 0" and len(quiet["kids"]) == 1, (
        "its heading alone"
    )
    assert media == ["(prefers-color-scheme: dark)"], "no width decides the order"


@pytest.mark.portable
def test_the_open_drawer_keeps_tab_inside_it() -> None:
    """099 (2026-11-17-25): the scrolling pane is a stop of the drawer's focus trap, not a way out.
    The trap runs under node in `test_tab_cycles_the_open_drawer_and_escape_closes_it`, and in a
    browser, where Tab moves real focus, in `test_board_browser.py`."""
    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    assert re.search(r'<div class="doc" tabindex="0"[^>]*aria-label="[^"]+"', page)


@needs_node
def test_tab_cycles_the_open_drawer_and_escape_closes_it() -> None:
    """099 (2026-11-17-25): the drawer is aria-modal, so Tab past its last focusable node goes to
    its first and Shift-Tab back, between them the browser moves focus itself, focus outside it is
    pulled back in, and Escape closes it and returns focus to its card. With the drawer closed,
    the page takes no key."""
    drive = """
      render(input);
      const card = () => $("board").querySelector(".card");
      const keyed = (at, key, shift) => {
        at.focus();
        const e = press(key, shift);
        const now = document.activeElement;
        return [e.defaultPrevented, now.id || now.dataset.change];
      };
      const closed = [keyed(card(), "Tab"), keyed(card(), "Tab", true)];
      card().click();
      await answer(fileUrl("008-change", "intent.md"), "# Intent\\n");
      const open_ = [
        keyed($("d-pane"), "Tab"), keyed($("d-raw"), "Tab", true),
        keyed($("d-close"), "Tab"), keyed($("d-close"), "Tab", true),
        keyed(card(), "Tab"), keyed(card(), "Tab", true),
      ];
      $("d-close").focus();
      press("Escape");
      const back = document.activeElement.dataset.change;
      return [closed, open_, $("drawer").hidden, $("scrim").hidden, back];
    """
    st = _state(_card("008", "building", files=["intent.md"]))
    closed, opened, *after = _run_page(drive, st)
    assert closed == [[False, "008-change"]] * 2, closed
    assert opened == [
        [True, "d-raw"], [True, "d-pane"],
        [False, "d-close"], [False, "d-close"],
        [True, "d-raw"], [True, "d-pane"],
    ], opened  # fmt: skip
    assert after == [True, True, "008-change"], after


def _escalated(root: Path, name: str, stage: str, commit=()) -> Path:
    """A factory change in a worktree of its own, as a run leaves one the approver escalated: a
    round built and reviewed, `decision.md` saying ESCALATE, and `stage:` at whatever the person's
    answer moved it to."""
    folder = _worktree(root, name, 2, stage, commit=commit, factory=True)
    _write(folder / "build" / "round-1.md", "Built.\n\n## Evidence\n\n$ ./check.sh\nexit: 0\n")
    _write(folder / "reviews" / "round-1" / "code.md", "VERDICT: PASS\n")
    _write(folder / "decision.md", "DECISION: ESCALATE\n\nThe spec leaves the retention open.\n")
    _patched(root, folder)
    return folder


# A patch report saying the answers `TICKED` and its kin give are built (456 R1), so a fixture's
# ticked answers read as the build's, not as answers it doesn't follow.
BUILT_ALL = "Patched.\n" + "".join(f"- BUILT: D{n}: built\n" for n in range(1, 10))


def _patched(root: Path, folder: Path, k: int = 1, report: str = BUILT_ALL) -> None:
    """Patch round `k` of change `folder` done, its ask and done records vouched in `root`'s
    records ledger, its report `report` (R15: only a done round's `BUILT` lines count), its ask
    sent each answer the report builds (760: only a round sent a changed default builds it)."""
    sent = "".join(f"ANSWER: {b}\n" for b in re.findall(r"^- BUILT: (D\d+)", report, re.M))
    _vouch(root, folder, f"build/patch-{k}.ask.md", sent + "BASE-TREE: " + "a" * 40 + "\n")
    _vouch(root, folder, f"build/patch-{k}.done.md", "DONE\nREVIEWED: no\n")
    _write(folder / "build" / f"patch-{k}.md", report)


@pytest.mark.portable
def test_each_factory_signal_counts_only_at_its_stage(repo) -> None:
    """086: the stage is the only mark of the person's answer, so an escalation, a stop or a
    pending decision the person has moved past leaves Needs you for the column that answer leads
    to."""
    _escalated(repo, "020-esc-shipped", "shipped", commit=["src/a.py"])
    _escalated(repo, "021-esc-dropped", "dropped")
    _escalated(repo, "022-esc-by-hand", "test", commit=["src/b.py"])
    _escalated(repo, "023-esc-back", "build")
    stopped = _worktree(repo, "024-stop-shipped", 1, "shipped", commit=["src/c.py"], factory=True)
    _write(stopped / factory.run_records.STOPPED, factory.stop_text("024", "rerun", STOP_PROBLEMS))
    pending = _worktree(repo, "025-pend-shipped", 1, "shipped", commit=["src/d.py"], factory=True)
    _write(pending / "decisions.md", "- [ ] D1 (code round 1, blocking): purge after 30 days?\n")
    at_test = _worktree(repo, "027-pend-test", 1, "test", commit=["src/f.py"], factory=True)
    _write(at_test / "decisions.md", "- [ ] D1 (code round 1, blocking): purge after 30 days?\n")
    answered = _escalated(repo, "028-esc-answered", "test", commit=["src/g.py"])
    _write(answered / "decisions.md", TICKED)
    cards = _cards(repo)
    got = {n: (c["column"], c["next"]) for n, c in cards.items() if n >= "020"}
    assert got == {
        "020-esc-shipped": ("landing", "/sdlc:close 020"),
        "021-esc-dropped": ("landing", "/sdlc:close 021"),
        "022-esc-by-hand": ("needs-you", "/sdlc:ship, or /sdlc-factory:land with the others ready"),
        "028-esc-answered": ("ready", "/sdlc:ship, or /sdlc-factory:land with the others ready"),
        "023-esc-back": ("building", "the factory is building it: wait for its decision"),
        "024-stop-shipped": ("landing", "/sdlc:close 024"),
        "025-pend-shipped": ("landing", "/sdlc:close 025"),
        "027-pend-test": ("building", "/sdlc:ship"),  # 145: no decision yet
    }
    assert all(cards[n]["problems"] == [] for n in got), "every file read"
    assert cards["022-esc-by-hand"]["needs"] == ["read the escalation"], "107 R9: no ledger"
    assert all(cards[n]["needs"] == [] for n in got if cards[n]["column"] != "needs-you")


@pytest.mark.portable
def test_a_file_that_wont_read_needs_the_person_at_any_stage(repo) -> None:
    """086: a stage never hides a problem."""
    folder = _escalated(repo, "026-bad-shipped", "shipped", commit=["src/e.py"])
    _write(folder / "decision.md", "Ship it, I think.\n")
    card = _cards(repo)["026-bad-shipped"]
    assert card["column"] == "needs-you"
    assert any("decision.md" in p for p in card["problems"]), card["problems"]
    assert card["needs"] == [f"fix: {p}" for p in card["problems"]], "107 R8"


@pytest.mark.portable
def test_a_restarted_factory_card_is_in_build_with_its_old_decision_as_a_file(served) -> None:
    """095 R11: a change the factory took back has no decision of its own run yet; its old one is
    a file in its folder, never the card's decision."""
    root, url, _ = served
    folder = _change(root, "016-draft-restart", 2, "build", "Draft restart")
    _write(folder / "runs" / "builder.sessions", "s-1\ns-2\n")
    _write(folder / "build" / "round-1.md", "Built.\n")
    _write(folder / "reviews" / "round-1" / "code.md", "VERDICT: PASS\n")
    _write(folder / "decision-1.md", "DECISION: ESCALATE\n\nD1 is still assumed.\n")
    _write(folder / "build" / "round-2.restart.md", "RESTART: decision-1.md\n")
    card = _cards(root)["016-draft-restart"]
    assert (card["column"], card["decision"], card["problems"]) == ("building", None, [])
    assert card["built"] == [1], "the restart record is no builder report"
    assert {"decision-1.md", "build/round-2.restart.md"} <= set(card["files"])
    code, body, _ = _get(f"{url}/file?change=016-draft-restart&path=decision-1.md")
    assert code == 200 and body.startswith(b"DECISION: ESCALATE")


# ---------------------------------------------------------------- the board as it is (098)


@pytest.mark.portable
def test_a_card_with_a_problem_never_names_close(repo) -> None:
    """2026-11-17-23: a card with a file that won't read is under Needs you at any stage, and its
    next step is the problem, never `/sdlc:close`, `/sdlc:ship` or the stage's own step."""
    named = {"026-bad-shipped": "shipped", "028-bad-dropped": "dropped",
             "030-bad-build": "build", "031-bad-test": "test", "032-bad-plan": "plan"}  # fmt: skip
    for name, stage in named.items():
        folder = _escalated(repo, name, stage, commit=[f"src/{name}.py"])
        _write(folder / "decision.md", "Ship it, I think.\n")
    cards = _cards(repo)
    for name in named:
        card = cards[name]
        assert card["column"] == "needs-you" and card["problems"], card
        assert "/sdlc:close" not in card["next"], card["next"]
        assert card["next"] == "fix what its problems name"


# `next_action()`'s precedence, highest first: each state's fields, and the step it names when
# it is the highest a card holds. A card in two states names the higher one's step, whatever
# else it holds, but for the pairs in `BOTH`; two states that set `stage` to different values
# can't overlap.
PRECEDENCE = [
    # 145 R25: a factory landing's builder resolving the conflict a rebase stopped on.
    ("landing conflict",
     {"rebasing": True, "progress": {"kind": "land", "stopped": False, "step": "resolve"}},
     "its agent is resolving a conflict: wait for it, or /sdlc-factory:land 016 if its session "
     "ended"),
    ("rebasing", {"rebasing": True},
     "a rebase is stopped in its worktree: resolve its conflicts, then "
     "sdlc.py resolve 016 --continue, or sdlc.py resolve 016 --abort, which keeps the "
     "resolved work under refs/sdlc/end/016-draft-tags"),
    ("stage missing", {"stage": None, "problems": ["intent.md couldn't be read: conflict"]},
     "fix intent.md's frontmatter"),
    ("problems", {"problems": ["findings.md couldn't be read: conflict"]},
     "fix what its problems name"),
    # 245 R9: a ship run by hand, at a step of its own, and at its question.
    ("shipping", {"shipping": {"step": "gate", "since": "2026-12-04T00:00:00Z"}},
     "ship is at gate: wait for it, or /sdlc:ship 016 if its session ended"),
    ("shipping asking", {"shipping": {"step": "asking", "since": "2026-12-04T00:00:00Z"}},
     "answer ship's question in the session running /sdlc:ship 016 (rerun it if that session "
     "ended)"),
    # 456 R5, 516 R16: a patch round under way, at `test` or on a change a train put back.
    ("patching", {"stage": "test", "patch": {"round": 1, "state": "running", "why": None}},
     "the factory is patching it, in patch round 1: wait for it, or /sdlc-factory:build 016 if "
     "its session ended"),
    ("patching put back",
     {"stage": "shipped", "put_back": True, "patch": {"round": 2, "state": "running", "why": None}},
     "the factory is patching it, in patch round 2: wait for it, or /sdlc-factory:build 016 if "
     "its session ended"),
    # 846 R8: a patch round done since the landing stopped: the landing is all that is left.
    ("fixed",
     {"stage": "test", "land_stop": {"after": "gate", "problems": [], "patched": 0},
      "patch": {"round": 1, "state": "done", "why": None}},
     "/sdlc-factory:land 016"),
    ("landing stopped", {"progress": {"kind": "land", "stopped": True, "after": "gate"}},
     "the landing stopped at gate: fix what it names, then /sdlc-factory:land 016, or "
     "/sdlc:ship 016 by hand"),
    # 401: a train landing in flight whose loop holds no run lock.
    ("landing loop idle",
     {"loop_idle": True, "progress": {"kind": "land", "stopped": False, "step": "gate"}},
     "the landing loop isn't running: /sdlc-factory:land 016 takes it from its last step"),
    ("landing", {"progress": {"kind": "land", "stopped": False, "step": "review"}},
     "the factory is landing it, at review: wait for it, or /sdlc-factory:land 016 if its "
     "session ended"),
    ("closed", {"stage": "shipped"}, "/sdlc:close 016"),
    ("stopped", {"stopped": {"next": "read runs/step.md, then rerun the build"}},
     "read runs/step.md, then rerun the build"),
    ("decision pending", {"stage": "build", "pending": ["D1"], "needs": ["decide D1"]},
     "decide D1 in the session running /sdlc-factory:build 016 (rerun it if that session ended)"),
    ("escalation pending",
     {"stage": "test", "decision": "ESCALATE", "needs": ["decide D2", "confirm 1 default"]},
     "/sdlc-factory:decide 016 for D2 and 1 default, then /sdlc:ship, or /sdlc-factory:land with "
     "the others ready"),
    ("defaults to confirm",
     {"stage": "test", "decision": "ESCALATE", "needs": ["confirm 2 defaults"]},
     "/sdlc-factory:decide 016 for 2 defaults, then /sdlc:ship, or /sdlc-factory:land with the "
     "others ready"),
    # 145 R9, 465 R11: a look to decide, in `decide`; a gate reason alone, by the hand gate.
    # 465 R11: a look is decided in decide, as a blocking line is.
    ("look pending",
     {"stage": "test", "decision": "ESCALATE", "needs": ["decide D4"]},
     "/sdlc-factory:decide 016 for D4, then /sdlc:ship, or /sdlc-factory:land with the others "
     "ready"),
    ("gate owed", {"stage": "test", "decision": "ESCALATE", "needs": ["gate it green"]},
     "sdlc.py gate 016, once its gate's fault is fixed"),
    ("approver decided", {"stage": "test", "decision": "READY"},
     "/sdlc:ship, or /sdlc-factory:land with the others ready"),
    ("factory building", {"stage": "build", "mode": "factory", "built": [1]},
     "the factory is building it: wait for its decision"),
    # 319: a spec the factory drafts, running and waiting on the person's yes.
    ("spec running",
     {"stage": "plan", "mode": "factory", "progress": {"kind": "spec", "paused": False}},
     "the factory is drafting its spec: wait for it, or /sdlc-factory:build 016 if its session "
     "ended"),
    ("spec waits",
     {"stage": "plan", "mode": "factory", "progress": {"kind": "spec", "paused": True}},
     "answer the spec draft's question in the session running /sdlc-factory:build 016 (rerun it "
     "if that session ended)"),
    ("red gate", {"gate": {"current": True, "verdict": "FAIL"}},
     "the gate is red: read build/gate.md, fix it, then sdlc.py gate 016"),
    # 291 R13: a change held until what it waits on lands.
    ("held", {"held": ["288"], "waits_on": ["288"]},
     "waits on 288 to land, then /sdlc-factory:build 016"),
    # 401: a run upgraded to Tier 2 drafts its spec in its factory run, never by hand.
    ("upgraded", {"stage": "plan", "tier": 2, "mode": "factory", "upgraded": True},
     "its factory run drafts the spec: follow it in the session running /sdlc-factory:build 016 "
     "(rerun it if that session ended)"),
    ("its stage's step", {}, "plan mode, then build it"),
]  # fmt: skip

# The pairs whose step names both states (2026-11-17-57): a decision still waits while a file
# won't read, so the card says so, the decision first, as its `needs you:` line holds it.
BOTH = {
    ("problems", "decision pending"):
        "decide D1 in the session running /sdlc-factory:build 016 (rerun it if that session "
        "ended), and fix what its problems name",
    ("problems", "escalation pending"): "decide D2, and fix what its problems name",
    # 465 R11: a look is decided as a blocking line is, so it names the same way.
    ("problems", "look pending"): "decide D4, and fix what its problems name",
    # 133: a landing stopped on a change already shipped is closed by hand, not shipped again.
    ("landing stopped", "closed"):
        "the landing stopped at gate: fix what it names, then /sdlc-factory:land 016, or "
        "/sdlc:close 016 by hand",
    ("escalation pending", "defaults to confirm"):
        "/sdlc-factory:decide 016 for 2 defaults, then /sdlc:ship, or /sdlc-factory:land with the "
        "others ready",
    # 145: one card holds one `needs` list, so the lower state's is the one the pair keeps.
    ("escalation pending", "look pending"):
        "/sdlc-factory:decide 016 for D4, then /sdlc:ship, or /sdlc-factory:land with the others "
        "ready",
    ("defaults to confirm", "look pending"):
        "/sdlc-factory:decide 016 for D4, then /sdlc:ship, or /sdlc-factory:land with the others "
        "ready",
    ("escalation pending", "gate owed"): "sdlc.py gate 016, once its gate's fault is fixed",
    ("defaults to confirm", "gate owed"): "sdlc.py gate 016, once its gate's fault is fixed",
    ("look pending", "gate owed"): "sdlc.py gate 016, once its gate's fault is fixed",
}  # fmt: skip


def _in_states(*states: dict) -> dict | None:
    """A card holding every state in `states`, or None when two set different stages."""
    entry = {"id": "016", "change": "016-draft-tags", "tier": 1, "stage": "plan",
             "mode": "manual", "problems": [], "needs": []}  # fmt: skip
    stages = {fields["stage"] for fields in states if "stage" in fields}
    if len(stages) > 1:
        return None
    for fields in states:
        for key, value in fields.items():
            entry[key] = entry[key] + value if key == "problems" else value
    return entry


@pytest.mark.portable
@pytest.mark.parametrize(
    "high, low",
    [(PRECEDENCE[i], PRECEDENCE[j]) for i in range(len(PRECEDENCE))
     for j in range(i, len(PRECEDENCE))],
    ids=lambda s: s[0],
)  # fmt: skip
def test_a_card_in_two_states_names_the_higher_ones_step(high, low) -> None:
    """Rounds 1 and 2 of 098 each found one more pair of states `next_action()` put in the
    wrong order: every pair that can overlap is pinned here, by the full text of its step."""
    entry = _in_states(high[1], low[1])
    if entry is None:
        pytest.skip(f"{high[0]} and {low[0]} set different stages")
    one = [k for k in ("progress", "shipping", "patch") if k in high[1] and k in low[1]]
    if high is not low and one:
        pytest.skip(f"{high[0]} and {low[0]} are two readings of one record")
    assert board.next_action(entry) == BOTH.get((high[0], low[0]), high[2])


@pytest.mark.portable
def test_a_restart_the_person_chose_names_its_build() -> None:
    """465 R9: an escalation whose reconsider line the person answered `restart` names the build
    that restarts it, never ship or a patch round."""
    entry = _in_states({"stage": "test", "decision": "ESCALATE",
                        "needs": ["restart it: /sdlc-factory:build 016"]})  # fmt: skip
    assert board.next_action(entry) == "/sdlc-factory:build 016 restarts it from its spec"


@pytest.mark.portable
def test_a_card_with_a_problem_and_a_decision_names_both(repo) -> None:
    """2026-11-17-57: a `build` card with a reply that won't read and a blocking decision says
    the decision waits too, never only the problem."""
    four = _cards(repo)["004-draft-purge"]
    assert four["problems"] and four["needs"][-1] == "decide D1", four["needs"]
    assert four["next"] == (
        "decide D1 in the session running /sdlc-factory:build 004 (rerun it if that session "
        "ended), and fix what its problems name"
    )


@pytest.mark.portable
def test_an_escalation_names_the_decision_it_still_needs_first(repo) -> None:
    """2026-11-17-70: the next step follows the `needs you:` line, so an escalation that still
    needs `decide D2` names it before ship or land; one with nothing to decide names ship."""
    folder = _escalated(repo, "033-esc-open", "test", commit=["src/h.py"])
    _write(folder / "decisions.md", "# Decisions\n\n"
           "- [x] D1 (code round 1, default): page at 50 → decided: 50\n"
           "- [ ] D2 (builder round 1, blocking): keep drafts 30 days?\n")  # fmt: skip
    card = _cards(repo)["033-esc-open"]
    assert card["needs"] == ["decide D2"] and card["column"] == "needs-you"
    assert card["next"] == (
        "/sdlc-factory:decide 033 for D2, then /sdlc:ship, or /sdlc-factory:land with the others "
        "ready"
    )
    _write(folder / "decisions.md", TICKED)
    card = _cards(repo)["033-esc-open"]
    assert card["needs"] == [] and card["next"].startswith("/sdlc:ship")


@pytest.mark.portable
def test_a_decision_counts_on_the_track_only_at_its_stage(repo) -> None:
    """Nit 2026-11-17-22: a change put back to `build` with its `decision.md` still there shows
    the step its record names, not every step done; at `test` the decision is the run's end."""
    folder = _run_at(repo, "review")
    _write(folder / "build" / "round-1.md", "Built.\n")
    _write(folder / "decision.md", "DECISION: ESCALATE\n\nAsk them.\n")
    assert _states(_cards(repo)["016-draft-tags"]) == TRACKS["review"]
    intent = folder / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace("stage: build", "stage: test"),
                      encoding="utf-8", newline="\n")  # fmt: skip
    assert _states(_cards(repo)["016-draft-tags"]) == ["done"] * 6


@pytest.mark.portable
def test_board_on_port_0_prints_the_port_it_bound(repo, capsys, monkeypatch) -> None:
    """The board half of 2026-11-17-19: the URL names the port the OS picked, never `:0`."""

    def stop(self, *args, **kwargs):
        raise KeyboardInterrupt

    monkeypatch.setattr(board._Server, "serve_forever", stop)
    assert board.cmd_board(repo, 0) == 0
    url = json.loads(capsys.readouterr().out)["url"]
    port = int(url.rstrip("/").rsplit(":", 1)[1])
    assert port > 0 and url == f"http://127.0.0.1:{port}/"


def test_a_change_being_rebased_keeps_its_card(repo) -> None:
    """2026-11-17-30: while a rebase stops in a change's worktree its HEAD is detached; the card
    stays, marked rebasing, its branch read from the rebase's own record, and reading it changes
    nothing in git."""
    name = "029-draft-rebase"
    folder = _worktree(repo, name, 1, "plan", commit=["src/rebase.py"])
    tree = sdlc.checkout_of(folder)
    _write(repo / "src" / "rebase.py", "main's own\n")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "main moves")
    stopped = subprocess.run(["git", "-C", str(tree), "rebase", "main"], capture_output=True,
                             encoding="utf-8")  # fmt: skip
    assert stopped.returncode != 0 and _git(tree, "branch", "--show-current") == ""
    before = (_git(tree, "status", "--porcelain"), _git(tree, "rev-parse", "HEAD"))
    card = _cards(repo)[name]
    assert card["rebasing"] is True and card["problems"] == [], card
    assert card["next"] == (
        "a rebase is stopped in its worktree: resolve its conflicts, then "
        "sdlc.py resolve 029 --continue, or sdlc.py resolve 029 --abort, which keeps the "
        "resolved work under refs/sdlc/end/029-draft-rebase"
    ), "never ship or build mid-rebase; 2026-11-17-58: what --abort keeps, and where"
    assert _cards(repo)["001-reopen-drafts"]["rebasing"] is False
    assert name in [p.name for p in sdlc.change_dirs(repo)], "status finds it too"
    assert (_git(tree, "status", "--porcelain"), _git(tree, "rev-parse", "HEAD")) == before
    assert _git(tree, "branch", "--show-current") == "", "the rebase is still under way"
    _git(tree, "rebase", "--abort")
    assert _cards(repo)[name]["rebasing"] is False


def test_a_shipped_change_whose_landing_rebase_is_stopped_keeps_its_card(repo) -> None:
    """2026-11-18-32: a landing's rebase stopped on a conflict detaches the worktree's HEAD, so
    `ready_to_close()` no longer lists the shipped change; its card stays, rebasing, on the
    landing track at its rebase, and its files are still served."""
    folder = _landing_at(repo, "resolve")
    tree = sdlc.checkout_of(folder)
    _write(repo / "src" / "land.py", "main's own\n")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "main moves")
    stopped = subprocess.run(["git", "-C", str(tree), "rebase", "main"], capture_output=True,
                             encoding="utf-8")  # fmt: skip
    assert stopped.returncode != 0 and _git(tree, "branch", "--show-current") == ""
    assert not sdlc.ready_to_close(repo), "the detached worktree is no longer listed"
    card = _cards(repo)["030-draft-land"]
    assert card["rebasing"] is True and card["stage"] == "shipped" and card["problems"] == []
    assert card["progress"]["kind"] == "land" and _states(card) == LANDS["resolve"]
    # 145 R25: the factory's builder is on it, so the card says so, never the hand-run resolve.
    assert card["next"] == (
        "its agent is resolving a conflict: wait for it, or /sdlc-factory:land 030 if its "
        "session ended"
    )
    assert card["column"] == "landing"
    assert board.file_at(repo, "030-draft-land", "intent.md") is not None
    _git(tree, "rebase", "--abort")
    assert _cards(repo)["030-draft-land"]["rebasing"] is False


@needs_node
def test_the_rebasing_badge_is_built_as_text() -> None:
    """A card rebasing carries a `rebasing` badge, its word its text; one that isn't, none."""
    got = _run_cards("input.map(card)", [{**CARD, "rebasing": True}, CARD])
    badges = [[_text(n) for n in _nodes(t, "span")
               if n["attrs"].get("class") == "badge rebasing"] for t in got]  # fmt: skip
    assert badges == [["rebasing"], []], badges


def _touch_later(path: Path, text: str) -> None:
    """Write `path` and move its mtime on, so a filesystem with coarse times still sees a change."""
    before = path.stat().st_mtime_ns
    path.write_text(text, encoding="utf-8", newline="\n")
    later = max(before, path.stat().st_mtime_ns) + 2_000_000_000
    os.utime(path, ns=(later, later))


def _scripts_copy(tmp_path: Path):
    """A copy of the plugin's `scripts/`, and the board its own `sdlc.py` loads, as `sdlc.py
    board` runs it from a clone read in place."""
    scripts = tmp_path / "plugin" / "scripts"
    shutil.copytree(ROOT / "scripts", scripts, ignore=shutil.ignore_patterns("__pycache__"))
    copy = _load(f"sdlc_copy_{tmp_path.name}", scripts / "sdlc.py")
    return scripts, copy._load_board()


def _serve_copy(served_board, repo: Path):
    server = served_board.serve(repo, 0)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_address[1]}/state.json"


@pytest.mark.portable
def test_the_running_board_serves_board_py_as_it_is_on_disk(repo, tmp_path) -> None:
    """2026-11-17-47: a change to `board.py` reaches a board already running, with no restart;
    a `board.py` that won't load keeps the code it had, and the state says so, and to restart
    (245 R2); the next edit that loads is served."""
    scripts, copy = _scripts_copy(tmp_path)
    source = scripts / "board.py"
    original = source.read_text(encoding="utf-8")
    server, url = _serve_copy(copy, repo)
    try:
        st = json.loads(_get(url)[1])
        assert "patched" not in st and "reload_error" not in st
        patch = (
            "\n_unpatched = state\n\n\n"
            "def state(root):\n    return _unpatched(root) | {'patched': True}\n"
        )
        _touch_later(source, original + patch)
        st = json.loads(_get(url)[1])
        assert st["patched"] is True and len(st["changes"]) == 4, "the edit is served"
        _touch_later(source, original[: len(original) // 2])
        code, body, _ = _get(url)
        st = json.loads(body)
        assert code == 200 and st["patched"] is True, "half a file: the old code serves on"
        assert "board.py" in st["reload_error"] and "restart" in st["reload_error"]
        _touch_later(source, original)
        st = json.loads(_get(url)[1])
        assert "patched" not in st and "reload_error" not in st, "the next edit that loads"
        assert _get(url.replace("/state.json", "/"))[0] == 200
    finally:
        server.shutdown()
        server.server_close()


# A name only the edited `sdlc.py` has, and a `board.py` whose state calls it, as a landing that
# adds both leaves them (2026-11-22-37).
ADDED = "\n\ndef _added_by_landing():\n    return 'fresh'\n"
CALLS = (
    "\n_before = state\n\n\n"
    "def state(root):\n    return _before(root) | {'added': sdlc._added_by_landing()}\n"
)


@pytest.mark.portable
def test_a_changed_sdlc_py_is_reloaded_with_the_board(repo, tmp_path) -> None:
    """245 R1: when `sdlc.py` and `board.py` change together, the next request answers with a
    fresh `sdlc.py` and the `board.py` it binds, never the new board on the old names."""
    scripts, copy = _scripts_copy(tmp_path)
    server, url = _serve_copy(copy, repo)
    try:
        before = json.loads(_get(url)[1])
        assert "added" not in before
        _touch_later(scripts / "sdlc.py", (scripts / "sdlc.py").read_text(encoding="utf-8") + ADDED)
        _touch_later(
            scripts / "board.py", (scripts / "board.py").read_text(encoding="utf-8") + CALLS
        )
        st = json.loads(_get(url)[1])
        assert "reload_error" not in st, st.get("reload_error")
        assert st["added"] == "fresh"
        assert [c["problems"] for c in st["changes"]] == [c["problems"] for c in before["changes"]]
    finally:
        server.shutdown()
        server.server_close()


@pytest.mark.portable
def test_an_sdlc_py_that_wont_load_keeps_the_old_pair_and_says_restart(repo, tmp_path) -> None:
    """245 R2: a `board.py` calling a name the fresh `sdlc.py` would add, beside an `sdlc.py`
    that won't load: the old pair serves whole, no card errors, and the state says to restart."""
    scripts, copy = _scripts_copy(tmp_path)
    server, url = _serve_copy(copy, repo)
    try:
        before = json.loads(_get(url)[1])
        sdlc_text = (scripts / "sdlc.py").read_text(encoding="utf-8")
        _touch_later(scripts / "sdlc.py", sdlc_text + ADDED + "\ndef broken(:\n")
        _touch_later(
            scripts / "board.py", (scripts / "board.py").read_text(encoding="utf-8") + CALLS
        )
        st = json.loads(_get(url)[1])
        assert "sdlc.py" in st["reload_error"] and "restart" in st["reload_error"]
        assert "added" not in st, "the new board never runs on the old sdlc.py"
        assert [c["problems"] for c in st["changes"]] == [c["problems"] for c in before["changes"]]
        _touch_later(scripts / "sdlc.py", sdlc_text + ADDED)
        st = json.loads(_get(url)[1])
        assert "reload_error" not in st and st["added"] == "fresh"
    finally:
        server.shutdown()
        server.server_close()


FIXTURE = ROOT / "tests" / "fixtures" / "board"


@pytest.mark.portable
def test_the_board_fixture_stops_as_the_factory_writes() -> None:
    """120 (decision-1): the shots are rendered from the fixture, so each stop record in it is
    exactly what `stop_text()` writes now for its way and problems, never an older wording."""
    records = sorted((FIXTURE / "changes").glob(f"*/{factory.run_records.STOPPED}"))
    assert records, "the fixture holds a stopped run"
    for record in records:
        folder = record.parent.parent
        stop = sdlc.run_records.read_stop(folder)
        assert stop, record
        want = factory.stop_text(folder.name, stop["way"], stop["problems"])
        assert record.read_text(encoding="utf-8") == want, folder.name


@pytest.mark.portable
def test_the_board_fixture_lands_as_the_factory_writes() -> None:
    """133: each landing record in the fixture is what `land_step_text()` writes for its fields."""
    records = sorted((FIXTURE / "changes").glob(f"*/{factory.run_records.LAND_STEP}"))
    assert records, "the fixture holds a landing"
    for record in records:
        text = record.read_text(encoding="utf-8")
        rec = factory.run_records.read_land_step(text)
        assert rec, record
        want = factory.land_step_text(rec, rec["since"] or "", rec["after"], rec["problems"])
        assert text == want, record


@pytest.mark.skipif(
    not all(shutil.which(tool) for tool in ("sh", "git", "uv")), reason="needs sh, git and uv"
)
def test_the_board_fixture_shows_every_card_state(tmp_path: Path, monkeypatch) -> None:
    """106 R13: the data the UI review's server shows holds a card in every column and each state
    a card can show, built by the fixture's own script, so a screenshot shows them all."""
    monkeypatch.delenv("VIRTUAL_ENV", raising=False)
    repo = tmp_path / "repo"
    done = subprocess.run(
        ["sh", str(FIXTURE / "build.sh"), str(FIXTURE / "changes"), str(repo)],
        capture_output=True, encoding="utf-8", errors="replace",
    )  # fmt: skip
    assert done.returncode == 0, done.stdout + done.stderr
    st = board.state(repo)
    cards = {c["change"]: c for c in st["changes"]}
    assert set(cards) == {p.name for p in (FIXTURE / "changes").iterdir() if p.is_dir()}
    # 287: a register for the header's count and view, and a seed whose spec-writer runs.
    # 675 R6: every open entry nothing holds: the waiting idea is counted.
    assert st["register"]["count"] == 4 and st["register"]["next"]["id"] == "2026-11-02-1"
    assert any(g["waiting"] for g in st["register"]["groups"]), "a waiting seed"
    assert [(d["seed"], d["state"]) for d in st["seed_drafts"]] == [("2026-11-20-1", "specifying")]
    columns = {c["column"] for c in cards.values()}
    assert columns == {"planned", "designing", "building", "ready", "landing", "stalled",
                       "needs-you"}, columns  # fmt: skip
    # 450 R15: what the redesign draws, so the UI review's shots show it: a wait on an open
    # change and a hold, a plan's files touched, a round gate that failed and then passed, the
    # reviews' notes, and a run's clock.
    assert any(c["waits_on"] for c in cards.values()), "a change waiting on another"
    assert any(c.get("held") for c in cards.values()), "a held change"
    assert any((c.get("progress") or {}).get("plan") for c in cards.values()), "a plan"
    notes = [n["note"] for c in cards.values() for n in c["file_notes"].values()]
    assert "FAIL→PASS" in notes and "PASS" in notes, notes
    assert any(re.fullmatch(r"CHANGES \d+", n) for n in notes), notes
    assert any(c["mode"] == "factory" and c["run"] for c in cards.values()), "a run's clock"
    factory_cards = [c for c in cards.values() if c["mode"] == "factory"]
    assert any(c.get("progress") and c["progress"]["steps"] for c in factory_cards), "a step track"
    # 319: a card under Designing whose spec-writer runs, and one whose draft waits on the person.
    specs = {
        c["progress"]["steps"][0]["state"]
        for c in factory_cards
        if (c.get("progress") or {}).get("kind") == "spec" and c["column"] == "designing"
    }
    assert specs == {"current", "paused"}, specs
    assert any(c.get("stopped") for c in factory_cards), "a stopped run"
    # 260: a stop the supervisor is mending, and one waiting on the person, each with long
    # problems, so the shots show the one-line state and the fold.
    long = [c for c in factory_cards if len((c.get("stopped") or {}).get("problems", [])) >= 2]
    assert any(c["column"] == "needs-you" for c in long), "a stopped card with long problems"
    assert any(
        (c.get("progress") or {}).get("step") == "mend" and c["column"] == "building" for c in long
    ), "a card being mended"
    landing = [c for c in factory_cards if (c.get("progress") or {}).get("kind") == "land"]
    assert any(c["column"] == "landing" for c in landing), "a landing under way, tracked"
    assert any(c.get("pending") and c["column"] == "needs-you" for c in factory_cards)
    assert any(
        c["stage"] == "test" and c["decision"] == "ESCALATE" and c["column"] == "needs-you"
        for c in factory_cards
    ), "an escalated change at test"
    assert any(
        c["stage"] in ("shipped", "dropped") and c["decision"] == "ESCALATE" for c in factory_cards
    ), "a card that was ESCALATE"
    gates = {c["gate"]["verdict"] for c in cards.values() if (c.get("gate") or {}).get("current")}
    assert gates == {"PASS", "FAIL"}, "a green and a red gate badge"
    assert any(c["problems"] for c in cards.values()), "a file that won't read"
    # 283: a run stopped early with more than one reason, still the approver's, and a card whose
    # problems are many and long, so the shots show both folds.
    early = [(c.get("progress") or {}).get("early") or {} for c in factory_cards]
    reasons = [len(e.get("stuck", []) + e.get("untestable", [])) for e in early]
    assert max(reasons) >= 2, "a run stopped early, with reasons to fold"
    assert any(
        len(c["problems"]) >= 2 and max(map(len, c["problems"])) > 120 for c in cards.values()
    ), "a card with long problems"
    assert _git(repo, "status", "--porcelain") == "", "the main checkout is left clean"


# ---------------------------------------------------------------- what each card needs (107)

TICKED = (
    "# Decisions\n\n"
    "- [x] D1 (code round 1, blocking): keep drafts 30 days? → decided: 30\n"
    "- [x] D2 (builder round 1, default): page at 50 → decided: 50\n"
    "- [x] R1 (person, restart): try the other store\n"
)


@pytest.mark.portable
def test_an_answered_escalation_is_ready_to_ship(repo) -> None:
    """R5: every ledger line ticked and no Reconsider section: Ready to ship, marked answered."""
    folder = _escalated(repo, "040-esc-done", "test", commit=["src/done.py"])
    _write(folder / "decisions.md", TICKED)
    card = _cards(repo)["040-esc-done"]
    assert (card["column"], card["needs"], card["answered"]) == ("ready", [], True)
    assert card["problems"] == [] and card["ledger_lines"] == 2, "R1 is no ledger line"
    _write(
        folder / "decisions.md",
        TICKED + "- [ ] D3 (approver, blocking): which store?\n"
        "- [ ] D4 (builder round 1, default): CSV\n- [ ] D5 (code round 1, default): UTC\n",
    )
    card = _cards(repo)["040-esc-done"]
    assert card["column"] == "needs-you" and card["answered"] is False
    assert card["needs"] == ["decide D3", "confirm 2 defaults"]
    _write(folder / "decisions.md", TICKED)
    _write(
        folder / "decision.md",
        "DECISION: ESCALATE\n\nOut of rounds.\n\n"
        "## Reconsider the approach\n\nThe store is wrong.\n",
    )
    card = _cards(repo)["040-esc-done"]
    assert card["column"] == "needs-you" and card["answered"] is False
    assert card["needs"] == ["reconsider the approach", "read the escalation"], "not filed yet"
    # 262, 465 R9: filed as a blocking restart choice, it is decided; kept as built, it leaves
    # Needs you; answered `restart`, the change needs its restart.
    look = "reconsider the approach — The store is wrong."
    line = f"- [ ] D3 (approver round 1, blocking): {look}\n"
    _write(folder / "decisions.md", TICKED + line)
    card = _cards(repo)["040-esc-done"]
    assert card["needs"] == ["decide D3", "reconsider the approach"]
    kept = line.replace("[ ]", "[x]").rstrip() + " → decided: keep as built\n"
    _write(folder / "decisions.md", TICKED + kept)
    card = _cards(repo)["040-esc-done"]
    assert (card["column"], card["needs"], card["answered"]) == ("ready", [], True)
    restart = line.replace("[ ]", "[x]").rstrip() + " → decided: restart\n"
    _write(folder / "decisions.md", TICKED + restart)
    card = _cards(repo)["040-esc-done"]
    assert card["column"] == "needs-you"
    assert card["needs"] == ["restart it: /sdlc-factory:build 040"]
    # A look line from before 465: decided in decide, and `seen` still clears it.
    _write(folder / "decisions.md", TICKED + f"- [ ] D3 (approver round 1, look): {look}\n")
    card = _cards(repo)["040-esc-done"]
    assert card["needs"] == ["reconsider the approach", "decide D3"]
    _write(
        folder / "decisions.md",
        TICKED + f"- [x] D3 (approver round 1, look): {look} → decided: seen\n",
    )
    card = _cards(repo)["040-esc-done"]
    assert (card["column"], card["needs"], card["answered"]) == ("ready", [], True)


FINDING_SEEN = "# Decisions\n\n- [x] D1 (ux round 1, finding): none. → decided: seen\n"


@pytest.mark.portable
def test_an_escalation_on_answered_lines_is_ready(repo, monkeypatch, capsys) -> None:
    """471: an ESCALATE whose only reason, `- ESCALATED: D1:`, names a ledger line the person has
    ticked is Ready on the board and under `■ Ready` in `status`; one naming a line still open,
    or one the ledger lacks, still needs the person."""
    folder = _escalated(repo, "046-esc-finding", "test", commit=["src/finding.py"])
    _write(folder / "decisions.md", FINDING_SEEN)
    _write(
        folder / "decision.md",
        "DECISION: ESCALATE\n\n`- ESCALATED: D1: the ux reviewer's finding is unread`\n",
    )
    card = _cards(repo)["046-esc-finding"]
    assert (card["column"], card["needs"], card["answered"]) == ("ready", [], True), card
    out, _ = _status(repo, monkeypatch, capsys)
    assert _placed(out)["046"] == "Ready", out
    _write(folder / "decisions.md", FINDING_SEEN.replace("[x]", "[ ]").split(" → ")[0] + "\n")
    card = _cards(repo)["046-esc-finding"]
    assert card["column"] == "needs-you" and card["answered"] is False
    assert card["needs"] == ["read the escalation"], card
    _write(folder / "decisions.md", FINDING_SEEN)
    _write(folder / "decision.md", "DECISION: ESCALATE\n\n- ESCALATED: D2: which store?\n")
    card = _cards(repo)["046-esc-finding"]
    assert (card["column"], card["needs"]) == ("needs-you", ["read the escalation"]), card
    out, _ = _status(repo, monkeypatch, capsys)
    assert _placed(out)["046"] == "Needs you", out


OPEN_FINDING = "- [ ] D9 (builder round 1, finding): half the Approach needed no code\n"


@pytest.mark.portable
def test_a_finding_alone_never_holds_a_card(repo, monkeypatch, capsys) -> None:
    """479 R2: a factory change whose only open ledger line is a finding sits where its work puts
    it: a READY at `test` is Ready, approved and needs nothing, a build with no stop is Building,
    and an ESCALATE whose every decision line is ticked reads answered and Ready; `status` lists
    neither under `■ Needs you`. The card still counts the finding in its own `findings`."""
    ready = _worktree(repo, "047-ready-finding", 2, "test", commit=["src/r.py"], factory=True)
    _write(ready / "build" / "round-1.md", "Built.\n\n## Evidence\n\n$ ./check.sh\nexit: 0\n")
    _write(ready / "reviews" / "round-1" / "code.md", "VERDICT: PASS\n")
    _write(ready / "decision.md", "DECISION: READY\n\nIt does what the spec says.\n")
    _write(ready / "decisions.md", "# Decisions\n\n" + OPEN_FINDING)
    building = _worktree(repo, "048-build-finding", 2, "build", factory=True)
    _write(building / "decisions.md", "# Decisions\n\n" + OPEN_FINDING)
    esc = _escalated(repo, "049-esc-finding", "test", commit=["src/e.py"])
    _write(esc / "decisions.md", TICKED + OPEN_FINDING)
    cards = _cards(repo)
    card = cards["047-ready-finding"]
    assert (card["column"], card["needs"], card["yours"]["state"]) == ("ready", [], "approved")
    assert [f["id"] for f in card["findings"]] == ["D9"], card["findings"]
    assert cards["048-build-finding"]["column"] == "building", cards["048-build-finding"]
    card = cards["049-esc-finding"]
    assert (card["column"], card["needs"], card["answered"]) == ("ready", [], True), card
    assert card["yours"]["state"] == "answered", card["yours"]
    out, _ = _status(repo, monkeypatch, capsys)
    placed = _placed(out)
    assert (placed["047"], placed["049"]) == ("Ready", "Ready"), out
    assert placed.get("048") != "Needs you", out
    assert "read finding" not in out, out


WEIGHED = (
    "# Decisions\n\n"
    "- [x] D1 (code round 1, default): log the draft id? → settled by the approver: spec R4\n"
    "- [ ] D2 (builder round 1, default): page at 50\n"
    "  - OPTION: 50 — one screen; a second page past it\n"
    "  - WHY: the list view shows 50\n"
)


@pytest.mark.portable
def test_a_ledger_with_alternatives_is_not_garbled(repo) -> None:
    """137 R2 on the board: the indented OPTION and WHY lines are no open box."""
    folder = _escalated(repo, "044-esc-weighed", "test", commit=["src/weighed.py"])
    _write(folder / "decisions.md", WEIGHED)
    card = _cards(repo)["044-esc-weighed"]
    assert card["problems"] == [] and card["needs"] == ["confirm 1 default"], card


@pytest.mark.portable
def test_an_escalation_with_only_settled_defaults_is_not_answered(repo) -> None:
    """137 R10 on the board: a settled line is no ledger line, so the escalation still needs
    reading."""
    folder = _escalated(repo, "045-esc-settled", "test", commit=["src/settled.py"])
    _write(folder / "decisions.md", WEIGHED.split("- [ ] D2")[0])
    card = _cards(repo)["045-esc-settled"]
    assert (card["ledger_lines"], card["answered"]) == (0, False), card
    assert card["needs"] == ["read the escalation"], card


@pytest.mark.portable
def test_a_malformed_open_line_keeps_the_escalation(repo) -> None:
    """R6: an open box the ledger can't read is a problem, never an answer."""
    folder = _escalated(repo, "041-esc-garbled", "test", commit=["src/garbled.py"])
    _write(folder / "decisions.md", TICKED + "- [ ] D3 which store, blocking?\n")
    card = _cards(repo)["041-esc-garbled"]
    line = "decisions.md: an open line that doesn't read as a decision"
    assert card["problems"] == [line] and card["column"] == "needs-you"
    assert card["needs"] == [f"fix: {line}"] and card["answered"] is False


@pytest.mark.portable
def test_a_written_spec_at_plan_needs_the_person(repo) -> None:
    """R7 on the board: a written spec whose stage never moved; a scaffold stays in Plan."""
    folder = _change(repo, "042-spec-written", 2, "plan", "Spec written")
    _write(folder / "spec.md", "# 042 — spec\n\n## Requirements\n\n1. It lists drafts.\n")
    scaffold = _change(repo, "043-spec-scaffold", 2, "plan", "Spec scaffold")
    _write(scaffold / "spec.md", "# 043 — spec\n\n<Numbered requirements.>\n<Design.>\n")
    cards = _cards(repo)
    assert (cards["042-spec-written"]["column"], cards["042-spec-written"]["needs"]) == (
        "needs-you",
        ["approve its spec"],
    )
    assert (cards["043-spec-scaffold"]["column"], cards["043-spec-scaffold"]["needs"]) == (
        "planned",
        [],
    )
    assert cards["003-draft-export"]["needs"] == [] and cards["003-draft-export"]["column"] == (
        "ready"
    ), "a READY with an unticked default is not the person's"


def _status(root: Path, monkeypatch, capsys) -> tuple[str, dict]:
    """`sdlc.py status` run in `root`: what it printed, and the records it printed from."""
    seen = {}
    real = sdlc.print_status

    def keep(a: dict) -> None:
        seen["a"] = a
        real(a)

    monkeypatch.chdir(root)
    monkeypatch.setattr(sys, "argv", ["sdlc.py", "status"])
    monkeypatch.setattr(sdlc, "print_status", keep)
    capsys.readouterr()
    assert sdlc.main() == 0
    return capsys.readouterr().out, seen["a"]


def _needs_folders(root: Path) -> None:
    done = _escalated(root, "040-esc-done", "test", commit=["src/done.py"])
    _write(done / "decisions.md", TICKED)
    open_ = _escalated(root, "041-esc-open", "test", commit=["src/open.py"])
    _write(
        open_ / "decisions.md",
        TICKED + "- [ ] D3 (approver, blocking): which store?\n"
        "- [ ] D4 (builder round 1, default): CSV\n- [ ] D5 (code round 1, default): UTC\n",
    )
    _stopped_run(root)


@pytest.mark.portable
def test_status_ends_with_needs_you(repo, monkeypatch, capsys) -> None:
    """R11 (091), 151 R8: the last section, the board's Needs you, each change's line and under it
    what it needs, as the board reads them."""
    _needs_folders(repo)
    out, a = _status(repo, monkeypatch, capsys)
    heads = [line for line in out.splitlines() if line.startswith("■ ")]
    assert heads[-1] == "■ Needs you: 3" and heads[-2].startswith("■ Problems"), heads
    after = out.split("■ Needs you: 3\n", 1)[1].splitlines()
    tail = [line for line in after if "needs you:" in line or re.match(r"^    \d{3}  ", line)]
    shown = [re.sub(r"touched \d+[mh] ago", "touched now", line) for line in tail]
    shown = [re.sub(r"^(    \d{3}  T\d \w+ +) *\d+d", r"\1Nd", line) for line in shown]
    assert [re.sub(r"  +", " ", line.strip()) for line in shown] == [
        "004 T1 build Nd draft-purge decisions intent · 1 open question(s) · touched now",
        "needs you: decide D1",
        "013 T1 build Nd draft-escapes intent · 1 open question(s) · stopped, touched now",
        "needs you: stopped: fix its cause and rerun",
        "041 T2 test Nd esc-open decision decisions intent · 1 open question(s) · touched now",
        "needs you: decide D3, confirm 2 defaults /sdlc-factory:decide 041",
    ], tail
    assert " " * 30 + "needs you: decide D3, confirm 2 defaults  /sdlc-factory:decide 041" in out
    assert "  · stopped, touched" in out and "→ " in out, "the stop's own lines stay"
    cards = _cards(repo)
    for rec in a["open"]:
        card = cards[f"{rec['id']}-{rec['slug']}"]
        # A problem only the board reads (a reply with no VERDICT) is the board's alone.
        assert rec["needs"] == [n for n in card["needs"] if not n.startswith("fix: ")], rec["id"]
        assert rec["answered"] == card["answered"], rec["id"]
    assert {r["id"]: r["answered"] for r in a["open"]}["040"] is True


@pytest.mark.portable
def test_status_says_nothing_needs_me_when_nothing_does(tmp_path, monkeypatch, capsys) -> None:
    root = tmp_path / "quiet"
    root.mkdir()
    _write(root / "README.md", "a repo\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    _change(root, "001-reopen-drafts", 1, "plan", "Reopen drafts")
    out, _ = _status(root, monkeypatch, capsys)
    assert out.rstrip().endswith("■ Needs you: 0\n    nothing"), out[-200:]


@pytest.mark.portable
def test_status_records_only_gain_keys(repo, monkeypatch, capsys) -> None:
    """R12: each open record gains `needs` and `answered`, and every other key stays as it was."""
    _needs_folders(repo)
    before = {r["dir"]: set(r) for r in sdlc.analyze(repo)["open"]}
    _, a = _status(repo, monkeypatch, capsys)
    # 291 R12: what each waits on to land, and its hold; 303 R9: what an approving hold approves;
    # 638: a builder acting on the person's answer.
    dispatch = {"behind", "touched_ago", "quiet", "stopped", "mending", "parked", "gate",
                "shipping", "waits_on", "held", "held_approves", "answering"}  # fmt: skip
    for rec in a["open"]:
        # 435 R11: whether it is stalled at a step its supervisor owes.
        gained = {"needs", "answered", "column", "mend_running", "stalled"}
        assert set(rec) == before[rec["dir"]] | dispatch | gained, rec["dir"]
        assert isinstance(rec["needs"], list) and isinstance(rec["answered"], bool)


@pytest.mark.portable
def test_status_reads_a_malformed_open_line_as_a_problem(repo, monkeypatch, capsys) -> None:
    """R6 in status: the escalation stays the person's."""
    folder = _escalated(repo, "041-esc-garbled", "test", commit=["src/garbled.py"])
    _write(folder / "decisions.md", TICKED + "- [ ] D3 which store, blocking?\n")
    out, a = _status(repo, monkeypatch, capsys)
    rec = next(r for r in a["open"] if r["id"] == "041")
    line = "decisions.md: an open line that doesn't read as a decision"
    assert rec["needs"] == [f"fix: {line}"] and rec["answered"] is False
    assert f"{' ' * 30}needs you: fix: {line}" in out


@pytest.mark.portable
def test_a_card_says_what_it_needs_once() -> None:
    """457 R9: the CSS of the lines a card no longer draws (`needs you:`, stalled, `next:`, the
    `escalated: answered` badge) is gone with them, and every node is built, never parsed. What
    `card()` draws is run under node in `test_a_card_says_what_it_needs_in_its_row_alone`, and
    where its row sits in `test_a_card_draws_its_action_row`."""
    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    css, _ = _page_parts()
    for rule in (".needs {", ".pill.pill-needs", ".pill.pill-stall", ".badge.answered",
                 ".foot .next", ".d-needs"):  # fmt: skip
        assert rule not in css, rule
    for sink in ("innerHTML", "outerHTML", "insertAdjacentHTML"):
        assert sink not in page, sink


@needs_node
def test_a_card_says_what_it_needs_in_its_row_alone() -> None:
    """457 R9: a card waiting on the person, in every row state, says what it waits on in its one
    row alone: no `needs you:`, `flag`, stalled or `next:` line, no problems fold and no
    `escalated: answered` badge; Needs you's subtitle says each card says it."""
    cards = _waiting_cards()
    got, who = _run_cards(
        '[input.map(card), COLUMNS.find((c) => c.key === "needs-you").who]', cards
    )
    assert who == "what each card says it needs"
    for card, tree in zip(cards, got, strict=True):
        text = _text(tree)
        assert len([n for n in _nodes(tree) if "data-yours" in n["attrs"]]) == 1, card["change"]
        assert text.count(card["yours"]["words"]) == 1, (card["yours"]["words"], text)
        for gone in ("needs you:", "stalled at", "next: ", "escalated: answered",
                     "the approver escalated it to you", "waits on you"):  # fmt: skip
            assert gone not in text, (gone, text)
        assert not {n["attrs"].get("class") for n in _nodes(tree)} & {"flag", "needs"}
        assert not _nodes(tree, "details"), "no problems fold"


@needs_node
def test_the_render_key_holds_what_is_shown() -> None:
    """R13 (2026-11-17-50): a poll rebuilds the board only when what a person sees changes, so
    `render()`'s key is the state through `shownAs()`, which
    `test_shown_as_holds_each_figure_as_the_page_shows_it` runs: a second more keeps every node,
    and a change to a card, a seed card, the register (287) or an open deploy (448) rebuilds
    them."""
    draft = {"seed": "2026-11-02-1", "ids": ["2026-11-02-1"], "tier": 1, "title": "Drafts",
             "state": "intent", "since": None, "problems": []}  # fmt: skip
    card = _card("008", "building", touched_ago=125)
    states = [
        _state(card),
        _state({**card, "touched_ago": 126}),
        _state({**card, "touched_ago": 190}),
        _state({**card, "touched_ago": 190}, seed_drafts=[draft]),
        _state({**card, "touched_ago": 190}, seed_drafts=[draft], register=_reg()),
        _state({**card, "touched_ago": 190}, seed_drafts=[draft], register=_reg(),
               deploys=[DEPLOYS["running"]]),
    ]  # fmt: skip
    drive = """
      return input.map((st) => {
        const was = $("board").firstChild;
        render(st);
        return $("board").firstChild !== was;
      });
    """
    assert _run_page(drive, states) == [True, False, True, True, True, True]


@needs_node
def test_shown_as_holds_each_figure_as_the_page_shows_it() -> None:
    """R13, 455 R17: the render key holds seconds as the page renders them, never raw: the foot's
    ages as `age()` says them, a step's time as `dur()`, the fraction as the bar's percent."""
    pairs = [["touched_ago", 125], ["opened_ago", 7200], ["quiet_ago", 90000],
             ["quiet_ago", True], ["elapsed", 3700], ["fraction", 0.424], ["waited", 59],
             ["touched_ago", None], ["round", 125]]  # fmt: skip
    shown, notes = _run_cards(
        "[input.map(([k, v]) => shownAs(k, v)), progressNotes({ kind: 'build', fraction: 0.424, "
        "elapsed: 16, typical: 38, steps: [] })]",
        pairs,
    )
    assert shown == ["2m", "2h", "1d", True, "1h 2m", 42, "59s", None, 125], shown
    [bar] = [n for n in notes if n["attrs"]["class"] == "bar"]
    assert bar["kids"][0]["attrs"]["style"] == "width: 42%", "the same percent the bar draws"


@needs_node
def test_a_rebuild_puts_focus_back() -> None:
    """R14: the card, chevron, deploy or fold that held focus gets it back on its new node after a
    rebuild, a fold the person opened still open (260), unless the drawer is open, which keeps its
    own focus."""
    early = {"kind": "build", "step": "build", "steps": [], "fraction": None,
             "early": {"stuck": ["one", "two"]}}  # fmt: skip
    st = _state(_card("008", "building", progress=early), deploys=[DEPLOYS["stopped"]])
    held = ['[data-change="008-change"]', '[data-toggle="008-change"]',
            '[data-deploy="291-open-three"]', "details.fold summary"]  # fmt: skip
    drive = """
      let n = 0;
      const moved = () => {
        const st = copyOf(input.st);
        st.changes[0].open_questions = ++n;
        render(st);
      };
      moved();
      $("board").querySelector("details.fold").open = true;
      const back = input.held.map((selector) => {
        const was = $("board").querySelector(selector);
        was.focus();
        moved();
        const at = document.activeElement;
        return [was.isConnected, at !== was && at.matches(selector),
                $("board").querySelector("details.fold").open];
      });
      openDrawer("008-change");
      const kept = input.held.map((selector) => {
        $("board").querySelector(selector).focus();
        moved();
        return document.activeElement === document.body;
      });
      return [back, kept];
    """
    back, kept = _run_page(drive, {"st": st, "held": held})
    assert back == [[False, True, True]] * 4, dict(zip(held, back, strict=True))
    assert kept == [True] * 4, "an open drawer keeps its focus"


@pytest.mark.portable
def test_aria_live_sits_on_the_status_line_alone() -> None:
    """R15: the page's live regions are the status line and, 455 R27, the drawer's, which says a
    copy button's `Copied` or `Copy failed`. What they say is run under node in
    `test_the_live_regions_change_only_when_their_words_do`."""
    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    live = re.findall(r"<[^>]*aria-live[^>]*>", page)
    assert live == [
        '<span class="status" id="status" aria-live="polite">',
        '<span class="sr-only" id="d-live" aria-live="polite">',
    ], live
    assert '<main class="board" id="board">' in page
    assert re.search(r'<span class="status" id="polled"></span>', page)


@needs_node
def test_the_live_regions_change_only_when_their_words_do() -> None:
    """R15: a screen reader hears the board connect, drop, or its Needs you count change, never
    the whole board each poll, nor the time: a poll that says the same leaves the status line's
    node alone. The drawer's region stays silent but for a copy's result (455 R27)."""
    two = [_card("008", "needs-you", yours=YOURS), _card("009", "needs-you")]
    states = [_state(*two), _state({**two[0], "open_questions": 1}, two[1]), _state(two[0])]
    drive = """
      const words = () => $("status").firstChild;
      const said = [];
      let was = words();
      const say_ = () => {
        const line = $("status");
        said.push([line.textContent, line.className, $("dot").className, words() !== was]);
        was = words();
      };
      for (const st of input) { await served(st); say_(); }
      const polled = $("polled").textContent;
      await served(null, null); say_();
      await served(null, 500); say_();
      await served(input[2]); say_();
      const silent = $("d-live").textContent;
      openDrawer("008-change");
      const copied = [], copy = async () => {
        $("d-yours").querySelector("[data-copy]").click();
        await tick();
        return $("d-live").textContent;
      };
      navigator.clipboard = { writeText: async (t) => { copied.push(t); } };
      const heard = [await copy()];
      delete navigator.clipboard;
      heard.push(await copy());
      return [said, polled, silent, heard, copied, timers.map((t) => t.ms)];
    """
    said, polled, silent, heard, copied, waits = _run_page(drive, states)
    up, down = ("status", "live-dot on"), ("status down", "live-dot down")
    gone = "the board isn't answering: is `sdlc.py board` still running?"
    assert said == [
        ["live · 2 need you", *up, True], ["live · 2 need you", *up, False],
        ["live · 1 needs you", *up, True], [gone, *down, True], [gone, *down, False],
        ["live · 1 needs you", *up, True],
    ], said  # fmt: skip
    assert re.search(r"\d:\d\d", polled), "the time, beside the live region"
    assert silent == "" and heard == ["Copied", "Copy failed"], (silent, heard)
    assert copied == [YOURS["command"]]
    assert waits == [2000], "and the next poll is set"


@pytest.mark.portable
def test_a_column_subtitle_sits_under_its_heading() -> None:
    """2026-11-17-52: the column head is two rows, CSS alone, at every width: the heading and its
    count on the first, the `who` subtitle on a row of its own under the heading, so a wrapped
    subtitle never sits indented beside a one-line title."""
    css, script = _page_parts()

    def rule(selector: str) -> re.Match:
        return re.search(rf"(?m)^{re.escape(selector)} \{{([^}}]*)\}}", css)

    head = rule(".col-head").group(1)
    assert re.search(r"display:\s*grid", head) and "flex" not in head, head
    assert re.search(r"grid-template-columns:\s*1fr auto", head), head
    who = rule(".col-head .who").group(1)
    assert re.search(r"grid-column:\s*1 / -1", who) and re.search(r"grid-row:\s*2", who), who
    count = rule(".col-head .count").group(1)
    assert re.search(r"grid-row:\s*1", count) and "margin-left" not in count, count
    assert 'h("h2", {}, col.label), h("span", { class: "who" }, col.who)' in script, "DOM order"


@needs_node
def test_an_empty_column_says_so() -> None:
    """2026-11-17-56, 455 R13: an empty column shows its dashed-card icon, labelled `empty` for
    assistive tech, never a sentence or a bare dash; one with a card doesn't."""
    drive = 'render(input); return $("board").querySelector(".flow");'
    flow = _run_page(drive, _state(_card("008", "building")))
    assert len(flow["kids"]) == 5
    for col in flow["kids"]:
        empty = _classed(col, "empty")
        if col["attrs"]["id"] == "col-building":
            assert not empty and _shown_cards(col) == ["008-change"]
            continue
        assert _text(empty) == "" and not _classed(col, "cards")
        [[svg]] = [e["kids"] for e in empty]
        assert (svg["tag"], svg["attrs"]["role"], svg["attrs"]["aria-label"]) == (
            "svg",
            "img",
            "empty",
        )
        assert "stroke-dasharray" in _nodes(svg, "rect")[0]["attrs"], "dashed"


# ---------------------------------------------------------------- the drawer's markdown (124)

# The one stand-in for a browser that the page runs over: its nodes, whose tree reads back as JSON,
# built from the page's own static markup; the selectors the page uses, any other refused; focus,
# which a node that is hidden or off the page never takes; events, which bubble; and `fetch` and
# `setTimeout`, whose turns the test gives. Nothing is laid out, and Tab moves nothing by itself:
# what needs a real browser is `test_board_browser.py`'s.
_FAKE_DOM = r"""
class Node {
  remove() {
    if (this.parent) this.parent.kids.splice(this.parent.kids.indexOf(this), 1);
    this.parent = null;
  }
}
class Text extends Node {
  constructor(t) { super(); this.text = String(t); }
  get textContent() { return this.text; }
  toJSON() { return this.text; }
}
const PART = new RegExp([/(\s*,\s*)/, /(\s*>\s*)/, /(\s+)/, /:not\((.*?\])\)/, /(:scope)/,
  /\[([\w-]+)(?:="((?:\\.|[^"\\])*)")?\]/, /\.([\w-]+)/, /([\w-]+)/]
  .map((r) => r.source).join("|"), "y");
function selectorPaths(selector) {
  const paths = [[{ tests: [] }]];
  for (let at = 0; at < selector.length; at = PART.lastIndex) {
    PART.lastIndex = at;
    const m = PART.exec(selector);
    if (!m) throw new Error(`the stand-in DOM can't read the selector: ${selector}`);
    const [, comma, child, space, not, scope, attr, value, cls, tag] = m;
    const path = paths[paths.length - 1];
    if (comma) paths.push([{ tests: [] }]);
    else if (child || space) path.push({ child: Boolean(child), tests: [] });
    else {
      path[path.length - 1].tests.push(not ? (n) => !n.matches(not)
        : scope ? (n, root) => n === root
        : attr ? (n) => attr in n.attrs
          && (value === undefined || n.attrs[attr] === value.replace(/\\(.)/g, "$1"))
        : cls ? (n) => n.classList.contains(cls)
        : (n) => n.tag === tag);
    }
  }
  return paths;
}
function onPath(n, path, i, root) {
  if (!path[i].tests.every((t) => t(n, root))) return false;
  if (i === 0) return true;
  if (path[i].child) return Boolean(n.parent) && onPath(n.parent, path, i - 1, root);
  for (let up = n.parent; up; up = up.parent) if (onPath(up, path, i - 1, root)) return true;
  return false;
}
class El extends Node {
  constructor(tag, ns) {
    super(); this.tag = tag; this.attrs = {}; this.kids = []; this.heard = {}; if (ns) this.ns = ns;
  }
  get tagName() { return this.tag.toUpperCase(); }
  get childNodes() { return this.kids; }
  get children() { return this.kids.filter((k) => k instanceof El); }
  get firstChild() { return this.kids[0] ?? null; }
  get id() { return this.attrs.id ?? ""; }
  get className() { return this.attrs.class ?? ""; }
  set className(v) { this.attrs.class = v; }
  get title() { return this.attrs.title ?? ""; }
  set title(v) { this.attrs.title = String(v); }
  get hidden() { return "hidden" in this.attrs; }
  set hidden(v) { this.flag("hidden", v); }
  get open() { return "open" in this.attrs; }
  set open(v) { this.flag("open", v); }
  flag(k, on) { if (on) this.attrs[k] = ""; else delete this.attrs[k]; }
  get classList() {
    const has = () => this.className.split(/\s+/).filter(Boolean);
    const toggle = (c, on) => {
      this.className = [...has().filter((x) => x !== c), ...(on ? [c] : [])].join(" ");
    };
    return { contains: (c) => has().includes(c), add: (c) => toggle(c, true),
             remove: (c) => toggle(c, false), toggle };
  }
  get dataset() {
    const name = (k) => `data-${k.replace(/[A-Z]/g, (c) => `-${c.toLowerCase()}`)}`;
    return new Proxy({}, { get: (_, k) => this.attrs[name(k)] });
  }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  getAttribute(k) { return k in this.attrs ? this.attrs[k] : null; }
  append(...ns) {
    for (const n of ns) {
      const kid = n instanceof Node ? n : new Text(n);
      kid.remove(); kid.parent = this; this.kids.push(kid);
    }
  }
  replaceChildren(...ns) { for (const k of [...this.kids]) k.remove(); this.append(...ns); }
  get textContent() { return this.kids.map((k) => k.textContent).join(""); }
  set textContent(v) { this.replaceChildren(new Text(v)); }
  matches(selector, root = null) {
    return selectorPaths(selector).some((path) => onPath(this, path, path.length - 1, root));
  }
  closest(selector) {
    for (let n = this; n; n = n.parent) if (n.matches(selector)) return n;
    return null;
  }
  all() { return this.children.flatMap((k) => [k, ...k.all()]); }
  querySelectorAll(selector) { return this.all().filter((n) => n.matches(selector, this)); }
  querySelector(selector) { return this.querySelectorAll(selector)[0] ?? null; }
  contains(n) { for (; n; n = n.parent) if (n === this) return true; return false; }
  get isConnected() { return document.contains(this); }
  focus() { if (this.isConnected && !this.closest("[hidden]")) document.focused = this; }
  addEventListener(type, f) { (this.heard[type] ??= []).push(f); }
  fire(type, more) {
    const e = { type, target: this, defaultPrevented: false,
                preventDefault() { this.defaultPrevented = true; }, ...more };
    for (let n = this; n; n = n.parent) for (const f of n.heard[type] ?? []) f(e);
    return e;
  }
  click() { return this.fire("click"); }
  toJSON() {
    const ns = this.ns ? { ns: this.ns } : {};
    return { tag: this.tag, attrs: this.attrs, kids: this.kids, ...ns };
  }
}
class Doc extends El {
  createElement(t) { return new El(t); }
  // 455 R14: an SVG node records its namespace, so a test reads it as it reads an HTML one.
  createElementNS(ns, t) { return new El(t, ns); }
  createTextNode(t) { return new Text(t); }
  getElementById(id) { return this.all().find((n) => n.id === id) ?? null; }
  // As a browser's: a focused node taken off the page leaves the body active.
  get activeElement() { return this.focused?.isConnected ? this.focused : this.body; }
}
const document = new Doc("#document");
document.documentElement = new El("html");
document.body = new El("body");
document.append(document.documentElement);
document.documentElement.append(document.body);
const grown = ([tag, attrs, kids]) => {
  const el = new El(tag);
  for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, v);
  el.append(...kids.map((k) => (typeof k === "string" ? k : grown(k))));
  return el;
};
document.body.append(...markup.map(grown));
const CSS = { escape: (s) => String(s).replace(/[^\w-]/g, "\\$&") };
const media = [];
const window = {
  matchMedia(q) { media.push(q); return { matches: false, addEventListener() {} }; },
};
const kept = new Map();
const localStorage = { getItem: (k) => kept.get(k) ?? null, setItem: (k, v) => kept.set(k, v) };
const navigator = {};
// What a test drives the page with. `answer()` gives the last request to `url` its response, or
// its failure, `status` null; `served()` runs the next poll and answers it with a state; `press()`
// is a key where the focus is; `copyOf()` keeps a tree as it is now.
const asked = {}, timers = [];
const fetch = (url) => new Promise((yes, no) => { asked[url] = { yes, no }; });
const setTimeout = (f, ms) => { timers.push({ f, ms }); };
const tick = () => new Promise((r) => setImmediate(r));
async function answer(url, body, status = 200) {
  if (!asked[url]) throw new Error(`the page never asked for ${url}`);
  if (status === null) asked[url].no(new Error("refused"));
  else {
    asked[url].yes({ ok: status === 200, status, text: async () => body, json: async () => body });
  }
  delete asked[url];
  await tick();
}
async function served(st, status) {
  if (timers.length) timers.shift().f();
  await answer("/state.json", st, status);
}
const fileUrl = (change, path) => `/file?change=${change}&path=${encodeURIComponent(path)}`;
const press = (key, shiftKey = false) => document.activeElement.fire("keydown", { key, shiftKey });
const copyOf = (n) => JSON.parse(JSON.stringify(n));
"""


class _Markup(HTMLParser):
    """The page's static markup as `[tag, attrs, kids]`, the space between tags dropped."""

    def __init__(self) -> None:
        super().__init__()
        self.tree: list = []
        self.within = [self.tree]

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        kids: list = []
        self.within[-1].append([tag, {k: v or "" for k, v in attrs}, kids])
        self.within.append(kids)

    def handle_endtag(self, tag: str) -> None:
        self.within.pop()

    def handle_data(self, data: str) -> None:
        if data.strip():
            self.within[-1].append(data)


def _run_page(drive: str, given: object = None) -> object:
    """What `drive` returns, read back as JSON: the body of an async function that runs after the
    page's whole script, in its scope, under node over the stand-in DOM. `input` is `given`. The
    page's first poll waits for an answer until `served()` gives it. An error the page or `drive`
    throws is a `RuntimeError` holding node's words."""
    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    markup = _Markup()
    markup.feed(page[page.index("<body>") + len("<body>") : page.index("<script>")])
    _, script = _page_parts()
    program = "\n".join([
        '"use strict";',
        f"const markup = {json.dumps(markup.tree)}, input = {json.dumps(given)};",
        _FAKE_DOM, script,
        f"(async () => {{\n{drive}\n}})().then((out) => "
        "process.stdout.write(JSON.stringify(out ?? null)));",
    ])  # fmt: skip
    # On stdin: the page is near the longest argument Linux takes.
    out = subprocess.run(["node", "-"], input=program, capture_output=True, encoding="utf-8")
    if out.returncode:
        raise RuntimeError(out.stderr)
    return json.loads(out.stdout)


def _render_markdown(text: str, base: str, files: list[str]) -> list:
    """`renderMarkdown()` as the page has it, run under node over the stand-in DOM."""
    given = {"text": text, "ctx": {"base": base, "files": files}}
    return _run_page("return renderMarkdown(input.text, input.ctx);", given)


def _nodes(tree, tag: str | None = None) -> list[dict]:
    found = []
    for n in tree if isinstance(tree, list) else [tree]:
        if isinstance(n, dict):
            if tag is None or n["tag"] == tag:
                found.append(n)
            found += _nodes(n["kids"], tag)
    return found


def _text(tree) -> str:
    if isinstance(tree, str):
        return tree
    if isinstance(tree, list):
        return "".join(_text(n) for n in tree)
    return _text(tree["kids"])


MARKDOWN = """\
---
id: 005
stage: build
---

# 005 — Share drafts

A draft is **shared** by *link*, with `share()` and __bold__ and _em_ but snake_case_name.
Its second line ~~was~~ joins the paragraph.

## Outcome

- one
- two, wrapped
  onto a second line
  - nested
- [x] done
- [ ] not yet

1. first
2. second

> quoted **text**

```python
print("<b>not bold</b>")
```

| Role | Verdict |
| --- | --- |
| code | PASS |

See [the spec](../../spec.md), [the site](https://example.com/a), [nothing](missing.md).

<!-- a comment the template left -->

---
"""


@needs_node
def test_the_drawer_renders_markdown_as_nodes() -> None:
    """124: a `.md` file in the drawer reads as a document, every construct its own node."""
    tree = _render_markdown(
        MARKDOWN, "reviews/round-1/code.md", ["spec.md", "reviews/round-1/code.md"]
    )
    front = _nodes(tree, "pre")[0]
    assert front["attrs"]["class"] == "md-front" and _text(front) == "id: 005\nstage: build"
    heads = [(n["tag"], _text(n)) for n in _nodes(tree) if re.fullmatch(r"h[4-6]", n["tag"])]
    assert heads == [("h4", "005 — Share drafts"), ("h5", "Outcome")]
    para = _nodes(tree, "p")[0]
    assert _text(para).endswith("snake_case_name. Its second line was joins the paragraph.")
    assert [_text(n) for n in _nodes(para, "strong")] == ["shared", "bold"]
    assert [_text(n) for n in _nodes(para, "em")] == ["link", "em"]
    assert [_text(n) for n in _nodes(para, "code")] == ["share()"]
    assert [_text(n) for n in _nodes(para, "del")] == ["was"]
    ul = _nodes(tree, "ul")[0]
    items = [n for n in ul["kids"] if isinstance(n, dict)]
    assert len(items) == 4
    assert _text(items[1]).startswith("two, wrapped onto a second line")
    assert [_text(n) for n in _nodes(items[1]["kids"], "li")] == ["nested"]
    boxes = _nodes(ul, "input")
    assert [b["attrs"].get("checked") for b in boxes] == ["", None]
    assert all(b["attrs"]["type"] == "checkbox" and "disabled" in b["attrs"] for b in boxes)
    # A task's box sits in a label holding its text, so a screen reader names it.
    labels = _nodes(ul, "label")
    assert [_text(n) for n in labels] == ["done", "not yet"]
    assert all(_nodes(n, "input") for n in labels)
    assert [_text(n) for n in _nodes(_nodes(tree, "ol")[0], "li")] == ["first", "second"]
    quote = _nodes(tree, "blockquote")[0]
    assert _text(quote) == "quoted text" and _nodes(quote, "strong")
    code = next(n for n in _nodes(tree, "pre") if n["attrs"].get("class") == "md-code")
    assert _text(code) == 'print("<b>not bold</b>")' and _nodes(code, "code")
    table = next(n for n in _nodes(tree, "div") if n["attrs"].get("class") == "md-table")
    for box, name in ((code, "code"), (table, "table")):
        # A box that scrolls sideways is a named tab stop, so a keyboard can scroll it.
        assert box["attrs"]["tabindex"] == "0" and box["attrs"]["role"] == "region", box["attrs"]
        assert box["attrs"]["aria-label"] == name
    assert [_text(n) for n in _nodes(tree, "th")] == ["Role", "Verdict"]
    assert [_text(n) for n in _nodes(tree, "td")] == ["code", "PASS"]
    links = {_text(a): a["attrs"] for a in _nodes(tree, "a")}
    assert links["the spec"]["data-path"] == "spec.md", "a file of the change opens in the drawer"
    assert links["the site"] == {
        "href": "https://example.com/a",
        "target": "_blank",
        "rel": "noopener noreferrer",
    }
    assert "nothing" not in links and "nothing" in _text(tree), "a file it lacks is text"
    assert "a comment the template left" not in _text(tree)
    assert _nodes(tree, "hr")


@pytest.mark.portable
def test_a_rendered_heading_never_outranks_the_drawer_title() -> None:
    """124: a file's `# ` heading is never larger than the drawer's title."""
    style, _ = _page_parts()

    def px(selector: str) -> float:
        rule = re.search(re.escape(selector) + r"\s*\{[^}]*?font-size:\s*([\d.]+)px", style)
        assert rule, selector
        return float(rule.group(1))

    title = px(".d-head h3")
    sizes = [px(f".md .md-h{n}") for n in (1, 2, 3)]
    assert all(size <= title for size in sizes), (title, sizes)
    assert sizes == sorted(sizes, reverse=True), "each level no larger than the one above it"


@needs_node
def test_markdown_holding_markup_shows_it_as_text() -> None:
    """124: nothing in a change's file is parsed as HTML, and no link runs or leaves the change
    but to the web."""
    hostile = (
        "<script>alert(1)</script>\n\n"
        "<img src=x onerror=alert(2)>\n\n"
        "[run](javascript:alert(3)) [data](data:text/html,x) [up](../../../etc/passwd) "
        "[abs](/etc/passwd) [**bold** `code`](JavaScript:alert(4))\n"
    )
    tree = _render_markdown(hostile, "intent.md", ["intent.md"])
    tags = {n["tag"] for n in _nodes(tree)}
    assert tags <= {"p", "strong", "code", "span"}, tags
    assert "<script>alert(1)</script>" in _text(tree)
    assert "<img src=x onerror=alert(2)>" in _text(tree)
    assert not _nodes(tree, "a"), "every one of those links is refused"
    for n in _nodes(tree):
        assert not any(k.startswith("on") or k in ("href", "src", "style") for k in n["attrs"]), n
    assert "run" in _text(tree) and "bold" in _text(tree)


@pytest.mark.portable
def test_only_a_markdown_file_is_rendered() -> None:
    """124: the drawer has a Raw toggle, unpressed, and code and tables scroll inside themselves at
    any width. What it renders is run under node in
    `test_a_markdown_file_is_rendered_and_every_other_shown_as_it_is`."""
    css, _ = _page_parts()
    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    drawer = re.search(r'<aside class="drawer".*?</aside>', page, re.S).group(0)
    assert re.search(r'<button[^>]*id="d-raw"[^>]*aria-pressed="false"', drawer), "the raw toggle"
    assert '<div id="d-doc"></div>' in drawer

    def rule(selector: str) -> str:
        return re.search(rf"(?m)^{re.escape(selector)} \{{([^}}]*)\}}", css).group(1)

    assert "overflow-x: auto" in rule(".md pre.md-code") and "white-space: pre" in rule(
        ".md pre.md-code"
    )
    assert "overflow-x: auto" in rule(".md .md-table")


@needs_node
def test_a_markdown_file_is_rendered_and_every_other_shown_as_it_is() -> None:
    """124: a path ending `.md` shows rendered, unless the person asks for its raw text, then
    rendered again; every other file shows in the `pre` as before, with no Raw toggle."""
    text = "# Drafts\n"
    names = ["intent.md", "NOTES.MD", "runs/costs.tsv", "a.md.log", "readme.mdx"]
    files = dict.fromkeys(names, text)
    for path in names:
        asked = [("show", path), ("answer", path)]
        run = _drawer(files, asked)
        [pane] = run["pane"]["kids"]
        if path.lower().endswith(".md"):
            assert (pane["attrs"], run["raw"]) == ({"class": "md"}, False), path
            assert _text(pane) == "Drafts", path
        else:
            assert (pane["tag"], run["raw"], _text(pane)) == ("pre", True, text), path
    [raw] = _drawer(files, [("show", "intent.md"), ("answer", "intent.md"), ("raw", "")])["pane"][
        "kids"
    ]
    assert (raw["tag"], _text(raw)) == ("pre", text), "its raw text"
    twice = [("show", "intent.md"), ("answer", "intent.md"), ("raw", ""), ("raw", "")]
    [again] = _drawer(files, twice)["pane"]["kids"]
    assert again["attrs"] == {"class": "md"}, "rendered again"


@pytest.mark.portable
def test_the_focus_trap_skips_a_hidden_node() -> None:
    """124 R1: a table or code block that takes focus shows it. The trap is run under node in
    `test_tab_never_goes_to_a_hidden_raw_toggle`."""
    css, _ = _page_parts()
    assert re.search(
        r"(?m)^\.md \.md-table:focus-visible, \.md pre\.md-code:focus-visible \{[^}]*outline", css
    )


@needs_node
def test_tab_never_goes_to_a_hidden_raw_toggle() -> None:
    """124 R1: the Raw toggle, the drawer's first focusable node, is hidden for any file but
    `.md`, and a hidden node can't take focus, so the trap cycles from the close button instead."""
    drive = """
      render(input);
      openDrawer("008-change");
      await answer(fileUrl("008-change", "runs/costs.tsv"), "none");
      const keyed = (id, shift) => {
        $(id).focus();
        return [press("Tab", shift).defaultPrevented, document.activeElement.id];
      };
      return [$("d-raw").hidden, keyed("d-pane", false), keyed("d-close", true)];
    """
    st = _state(_card("008", "building", files=["runs/costs.tsv"]))
    assert _run_page(drive, st) == [True, [True, "d-close"], [True, "d-pane"]]


# ---------------------------------------------------------------- the landing's track (133)


def _landing_at(
    root: Path,
    step: str,
    stage: str = "shipped",
    rnd: int | None = 1,
    moves: int = 1,
    since: str = "2000-01-01T00:00:00Z",
    after: str | None = None,
    problems: tuple[str, ...] = (),
    name: str = "030-draft-land",
) -> Path:
    """A factory change the approver passed, landing: its record written by `factory.py`'s own
    writer, at `stage` (`test` before its commit, `shipped` after)."""
    folder = _worktree(root, name, 1, stage, commit=["src/land.py"], factory=True)
    _write(folder / "build" / "round-1.md", "Built.\n")
    _write(folder / "reviews" / "round-1" / "code.md", "VERDICT: PASS\n")
    _write(folder / "decision.md", "DECISION: READY\n\nIt does what it says.\n")
    out = {"step": step, "round": rnd, "moves": moves, "limit": 3}
    _write(
        folder / factory.run_records.LAND_STEP,
        factory.land_step_text(out, since, after, list(problems)),
    )
    return folder


LANDS = {
    "checks": ["current", "todo", "todo", "todo", "todo", "todo", "todo"],
    "cases": ["current", "todo", "todo", "todo", "todo", "todo", "todo"],
    "ship": ["current", "todo", "todo", "todo", "todo", "todo", "todo"],
    "rebase": ["done", "current", "todo", "todo", "todo", "todo", "todo"],
    "resolve": ["done", "current", "todo", "todo", "todo", "todo", "todo"],
    "gate": ["done", "done", "current", "todo", "todo", "todo", "todo"],
    # 470: the slow gate (`gate --land --build`), at the gate's position, labelled its own.
    "build": ["done", "done", "current", "todo", "todo", "todo", "todo"],
    # 145 R26: the acceptance checks rerun after the commit, a position of their own.
    "recheck": ["done", "done", "done", "current", "todo", "todo", "todo"],
    "review": ["done", "done", "done", "done", "current", "todo", "todo"],
    "mend": ["done", "done", "done", "done", "current", "todo", "todo"],
    "arbitrate": ["done", "done", "done", "done", "done", "current", "todo"],
    "close": ["done", "done", "done", "done", "done", "done", "current"],
    # 139: a train's steps. `stack` sits at the rebase; `eject` is a stop, at the gate when the
    # record names no step it stopped after. 145 R22: `wait`, its turn to come, at the rebase.
    "stack": ["done", "current", "todo", "todo", "todo", "todo", "todo"],
    "wait": ["done", "current", "todo", "todo", "todo", "todo", "todo"],
    "eject": ["done", "done", "stopped", "todo", "todo", "todo", "todo"],
    # 581 R17: a patch round the train opened on the change, at the gate.
    "patch": ["done", "done", "current", "todo", "todo", "todo", "todo"],
}
LABELS = {"resolve": ("rebase", "resolving"), "patch": ("gate", "patching"),
          "mend": ("review", "mending"), "stack": ("rebase", "stacking"),
          "checks": ("ship", "acceptance"), "cases": ("ship", "cases"),
          "wait": ("rebase", "waiting"), "recheck": ("acceptance", "acceptance"),
          "build": ("gate", "slow gate")}  # fmt: skip
STOPS = ("eject",)


@pytest.mark.portable
@pytest.mark.parametrize("step", list(LANDS))
def test_a_landing_card_shows_its_landing_track(repo, step) -> None:
    """133: a change landing shows the landing's track, its step current, with its round and the
    moves followed out of the bound, where it sits: Landing once committed."""
    assert set(LANDS) == set(factory.run_records.LAND_STEPS), "every step the factory records"
    _landing_at(repo, step)
    card = _cards(repo)["030-draft-land"]
    progress = card["progress"]
    assert progress["kind"] == "land" and progress["step"] == step
    assert [s["name"] for s in progress["steps"]] == list(board.LAND_TRACK)
    assert [s["state"] for s in progress["steps"]] == LANDS[step]
    assert (progress["round"], progress["moves"], progress["limit"]) == (1, 1, 3)
    if step in STOPS:
        assert progress["stopped"] is True and progress["elapsed"] is None
    else:
        assert progress["elapsed"] > 0 and progress["problems"] == []
    labels = {s["name"]: s["label"] for s in progress["steps"]}
    if step in LABELS:
        assert labels[LABELS[step][0]] == LABELS[step][1]
    # 141: a stopped landing (a train's ejection too) needs the person; else it waits on close.
    assert card["column"] == ("needs-you" if step in STOPS else "landing"), step
    assert progress["plan"] is None


@pytest.mark.portable
def test_a_landing_card_names_the_review_it_left_out(repo) -> None:
    """651 R3: a landing round that left its behaviour review out labels the landing's review step
    `review, left out <roles>`, the reasons its title, as a builder's skip is named; without one
    the step reads as before."""
    folder = _landing_at(repo, "close")
    step = next(s for s in _cards(repo)["030-draft-land"]["progress"]["steps"]
                if s["name"] == "review")  # fmt: skip
    assert step["label"] == "review" and "title" not in step
    why = "a full-depth behaviour review passed round 1, the rebase was clean and the gate green"
    out = {"step": "close", "round": 1, "moves": 1, "limit": 3,
           "left_out": [{"role": "behaviour", "why": why}]}  # fmt: skip
    _write(folder / factory.run_records.LAND_STEP,
           factory.land_step_text(out, "2000-01-01T00:00:00Z"))  # fmt: skip
    step = next(s for s in _cards(repo)["030-draft-land"]["progress"]["steps"]
                if s["name"] == "review")  # fmt: skip
    assert (step["label"], step.get("title")) == (
        "review, left out behaviour",
        f"behaviour: {why}",
    )


@pytest.mark.portable
def test_a_closed_landing_card_keeps_the_review_it_left_out(repo) -> None:
    """659: the left-out names `land-verdicts --record` writes outlast `land --close`'s own step,
    written by the factory's own writers, so the card's `review` row still names them, the reason
    its title, after the close; a landing that left nothing out shows plain `review`."""
    why = "a full-depth behaviour review passed round 1, the rebase was clean and the gate green"
    for name, left_out in (("030-draft-land", [{"role": "behaviour", "why": why}]),
                           ("031-other-land", [])):  # fmt: skip
        folder = _landing_at(repo, "gate", name=name)
        (folder / "reviews" / "land-1").mkdir(parents=True)
        if left_out:
            factory.landing.record_left_out(repo, folder, left_out)
        factory._record_land(repo, folder, "close")
    steps = {n: next(s for s in _cards(repo)[n]["progress"]["steps"] if s["name"] == "review")
             for n in ("030-draft-land", "031-other-land")}  # fmt: skip
    assert (steps["030-draft-land"]["label"], steps["030-draft-land"].get("title")) == (
        "review, left out behaviour",
        f"behaviour: {why}",
    )
    assert steps["031-other-land"]["label"] == "review" and "title" not in steps["031-other-land"]


@pytest.mark.portable
def test_a_landing_before_its_commit_is_tracked_in_landing(repo) -> None:
    """133, 145 R15: a landing at its first step, before its commit, shows in Landing."""
    _landing_at(repo, "ship", stage="test", rnd=None, moves=0)
    card = _cards(repo)["030-draft-land"]
    assert card["column"] == "landing" and card["progress"]["kind"] == "land"
    assert card["progress"]["round"] is None and LANDS["ship"] == [
        s["state"] for s in card["progress"]["steps"]
    ]


@pytest.mark.portable
def test_a_stopped_landing_shows_why_on_its_card(repo) -> None:
    """133: a stop is not `done`: the step it stopped after is marked stopped, its problems with
    it, and no time runs."""
    why = "the gate failed on the change as rebased (exit 1), in build/land-1.gate.md"
    _landing_at(repo, "stop", after="gate", problems=(why,))
    progress = _cards(repo)["030-draft-land"]["progress"]
    assert [s["state"] for s in progress["steps"]] == [
        "done", "done", "stopped", "todo", "todo", "todo", "todo",
    ]  # fmt: skip
    assert progress["problems"] == [why] and progress["elapsed"] is None
    assert progress["stopped"] is True


@pytest.mark.portable
def test_a_landing_record_counts_only_at_a_landing_stage(repo) -> None:
    """133: at `build` the build's record is the track; with no landing record, a decision at
    `test` is every step of the build done, as before; a garbled one is a problem."""
    folder = _run_at(repo, "review")
    out = {"step": "close", "round": 1, "moves": 0, "limit": 3}
    _write(
        folder / factory.run_records.LAND_STEP, factory.land_step_text(out, "2026-11-18T10:00:00Z")
    )
    assert _cards(repo)["016-draft-tags"]["progress"]["kind"] == "build"
    assert _states(_cards(repo)["016-draft-tags"]) == TRACKS["review"]
    _vouch(
        repo,
        repo / ".sdlc" / "work" / "003-draft-export",
        "build/round-2.gate.md",
        "## Attempt 1\n\nVerdict: PASS\n",
    )
    assert _states(_cards(repo)["003-draft-export"]) == ["done"] * 6
    landing = _landing_at(repo, "gate")
    _write(landing / factory.run_records.LAND_STEP, "landing, probably\n")
    card = _cards(repo)["030-draft-land"]
    assert card["progress"] is None
    assert any(factory.run_records.LAND_STEP.as_posix() in p for p in card["problems"]), card[
        "problems"
    ]


@pytest.mark.portable
def test_the_landing_step_record_is_a_pinned_copy() -> None:
    """133: the board places each landing step, and the factory's writer reads back through the
    one reader."""
    assert set(board.LAND_AT) == set(sdlc.run_records.LAND_STEPS)
    for out, after, problems in (
        ({"step": "review", "round": 2, "moves": 1, "limit": 3}, None, []),
        ({"step": "stop", "round": None, "moves": 0, "limit": 2}, "ship", ["it broke"]),
        ({"step": "stack", "round": 1, "moves": 0, "limit": 3, "train": {"k": 2, "n": 3}}, None,
         []),
        ({"step": "eject", "round": 1, "moves": 0, "limit": 3, "train": {"k": 2, "n": 3}}, "gate",
         ["ejected from the train: the gate failed"]),
    ):  # fmt: skip
        text = factory.land_step_text(out, "2026-11-18T10:00:00Z", after, problems)
        got = sdlc.run_records.read_land_step(text)
        assert (got["step"], got["round"], got["train"]) == (
            out["step"], out["round"], out.get("train"),
        ), got  # fmt: skip


@pytest.mark.portable
def test_a_train_member_shows_its_place_and_an_ejection(repo) -> None:
    """139 R18: a change in a train shows `k of n in a train`, `stack` at the rebase position as
    stacking, and `eject` as a stop at the step it stopped after, with its reason."""
    folder = _landing_at(repo, "stack")
    out = {"step": "stack", "round": 1, "moves": 0, "limit": 3, "train": {"k": 2, "n": 3}}
    _write(
        folder / factory.run_records.LAND_STEP, factory.land_step_text(out, "2000-01-01T00:00:00Z")
    )
    progress = _cards(repo)["030-draft-land"]["progress"]
    assert progress["train"] == "2 of 3" and progress["stopped"] is False
    assert [s["state"] for s in progress["steps"]] == LANDS["stack"]
    assert {s["name"]: s["label"] for s in progress["steps"]}["rebase"] == "stacking"
    why = "ejected from the train: the gate failed on the stack up to 030-draft-land (exit 1)"
    out = {"step": "eject", "round": 1, "moves": 0, "limit": 3, "train": {"k": 2, "n": 3}}
    _write(folder / factory.run_records.LAND_STEP,
           factory.land_step_text(out, "2000-01-01T00:00:00Z", "gate", [why]))  # fmt: skip
    card = _cards(repo)["030-draft-land"]
    progress = card["progress"]
    assert progress["stopped"] is True and progress["after"] == "gate"
    assert [s["state"] for s in progress["steps"]] == LANDS["eject"]
    assert progress["problems"] == [why] and progress["train"] == "2 of 3"
    assert "the landing stopped at gate" in card["next"], card["next"]
    # `status` reads the eject as the board does, so the two never disagree on it.
    stop = sdlc.run_records.read_land_stop(folder)
    assert stop == card["land_stop"] == {"after": "gate", "problems": [why], "patched": None}, (
        "as status reads it"
    )
    assert (
        "landing stopped at gate"
        in sdlc.needs_of({"stage": "test", "decision": None, "land_stop": stop})
        and card["column"] == "needs-you"
    ), card
    _landing_at(repo, "gate", name="031-draft-plain")
    assert _cards(repo)["031-draft-plain"]["progress"]["train"] is None


@needs_node
def test_a_landings_notes_say_its_place_wait_and_moves() -> None:
    """139 R18, 145 R23, 133, 849 R11: under a landing's `→ now:` line, naming the landing and its
    round, the page says its place in a train and the moves it followed out of its bound, each as
    text; what it waits on is said once, on the `→ now:` line, in a `wait` step's place or after
    its step, and a card that waits never says `running`; a pull request its proposal line names
    is said there alone. A build's track says none of them; a stop's problems are the drawer's,
    never the card's (260, 457 R11)."""
    land = {"kind": "land", "round": 1, "limit": 3, "moves": 2, "train": "2 of 3",
            "wait": "waiting to stack on 030", "problems": ["red"], "step": "wait",
            "steps": _track(board.LAND_TRACK, 1, "waiting"), "fraction": None,
            "elapsed": 30, "running": True}  # fmt: skip
    rnd = {"round": 1, "built": False, "gate": None, "verified": None, "reviews": {}}
    card = {**CARD, "mode": "factory", "progress": land, "land_rounds": [rnd]}
    proposed = {**land, "step": "gate", "steps": _track(board.LAND_TRACK, 2),
                "wait": "waiting on #12", "train": None, "moves": 0}  # fmt: skip
    pull = {"said": "pull request #12: checks pending", "url": "https://github.com/o/r/pull/12"}
    machine = {"place": 2, "kind": "gate", "waited": 40, "cause": "slots", "weight": 1}
    notes, built, rows, gating, pulled, held = _run_cards(
        "[progressNotes(input[0], input[2]), progressNotes(input[1]), roundRows(input[2]),"
        " roundRows(input[3]), card(input[4]), progressNotes(input[5], input[6])]",
        [land, {**land, "kind": "build", "step": "review", "wait": None}, card,
         {**card, "progress": proposed},
         {**card, "stage": "shipped", "progress": proposed, "proposal": pull, "waiting_on": 12},
         {**proposed, "wait": None}, {**card, "machine_wait": machine}],
    )  # fmt: skip
    assert [_text(n) for n in notes] == [
        "30s so far",
        "2 of 3 in a train",
        "base moved 2 of 3 times",
    ]
    assert [_text(n) for n in built] == ["30s so far · running"], "a build's track has no landing's"
    now = [_text(n) for n in _nodes(rows) if n["attrs"].get("class") == "now-line"]
    assert now == ["→ now: landing L1 · waiting to stack on 030"], now
    assert "red" not in _text(rows), "its problems are the drawer's"
    now = [_text(n) for n in _nodes(gating) if n["attrs"].get("class") == "now-line"]
    assert now == ["→ now: landing L1 · gate · waiting on #12"], now
    assert "running" not in _text(gating) and "running" not in _text(pulled), _text(pulled)
    assert _text(pulled).count("#12") == 1, _text(pulled)
    assert [_text(n) for n in held] == ["30s so far"], "a machine wait is a wait"


# ---------------------------------------------------------------- the train's run lock (167)


def _run_lock_path(root: Path) -> Path:
    return Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")) / (
        factory.run_records.TRAIN_RUN_LOCK
    )


def _hold_run_lock(root: Path) -> int:
    """The run lock taken on a descriptor of the test's own, as a `train --run` holds it."""
    fd = os.open(_run_lock_path(root), os.O_RDWR | os.O_CREAT, 0o644)
    assert factory._try_lock(fd), "the lock was free"
    return fd


def _let_go(fd: int) -> None:
    factory._unlock(fd)
    os.close(fd)


def _in_train(root: Path, step: str, k: int, name: str, after: str | None = None) -> Path:
    folder = _landing_at(root, step, name=name)
    out = {"step": step, "round": 1, "moves": 0, "limit": 3, "train": {"k": k, "n": 3}}
    why = ["ejected from the train: the gate failed"] if after else []
    _write(folder / factory.run_records.LAND_STEP,
           factory.land_step_text(out, "2000-01-01T00:00:00Z", after, why))  # fmt: skip
    return folder


@pytest.mark.portable
def test_the_run_lock_name_is_a_pinned_copy() -> None:
    """167 R12: the run lock's name, which the board and `status` try (401), is
    `run_records.py`'s alone, which `train.py` reads (500 R10, 495)."""
    assert not hasattr(factory.train, "TRAIN_RUN_LOCK")
    assert sdlc.run_records.TRAIN_RUN_LOCK == factory.run_records.TRAIN_RUN_LOCK


@pytest.mark.portable
def test_the_train_state_name_is_a_pinned_copy() -> None:
    """463 R10: the train state's name, which a deploy's way on reads, is
    `run_records.py`'s alone, which `train.py` reads (500 R10, 495)."""
    assert not hasattr(factory.train, "TRAIN_STATE")
    assert sdlc.run_records.TRAIN_STATE == factory.run_records.TRAIN_STATE


@pytest.mark.portable
@pytest.mark.parametrize(
    "text",
    [
        '{"order": ["002-bb", "003-cc"], "changes": {}}',
        '{"order": [], "changes": {"x": 1}, "base": "main"}',
        '{"order": ["002-bb"], "changes": {}',
        '{"order": "002-bb", "changes": {}}',
        '{"order": ["002-bb"], "changes": []}',
        '{"order": ["002-bb"]}',
        '["002-bb"]',
        "",
        "not json",
    ],
)
def test_train_order_reads_as_read_train(tmp_path: Path, monkeypatch, text: str) -> None:
    """463 R10: `train_order()` gives the `order` exactly when `factory.read_train()` accepts the
    same text, and None otherwise."""
    path = tmp_path / factory.run_records.TRAIN_STATE
    path.write_text(text, encoding="utf-8")
    monkeypatch.setattr(factory.train, "train_path", lambda root: path)
    theirs = factory.read_train(tmp_path)
    assert sdlc.run_records.train_order(text) == (theirs["order"] if theirs else None)


@pytest.mark.portable
def test_a_held_run_lock_marks_a_train_card_unattended(repo) -> None:
    """167 R7: with the run lock held by another descriptor, a train card that isn't stopped reads
    `unattended`; an ejected train card and a landing outside a train never do."""
    _in_train(repo, "stack", 1, "030-draft-land")
    _in_train(repo, "eject", 2, "031-draft-eject", after="gate")
    _landing_at(repo, "gate", name="032-draft-plain")
    fd = _hold_run_lock(repo)
    try:
        cards = _cards(repo)
    finally:
        _let_go(fd)
    assert cards["030-draft-land"]["progress"]["unattended"] is True
    assert cards["031-draft-eject"]["progress"]["stopped"] is True
    assert cards["031-draft-eject"]["progress"]["unattended"] is False
    assert cards["032-draft-plain"]["progress"]["unattended"] is False
    # Once the loop lets go, the card says so on the next read.
    assert _cards(repo)["030-draft-land"]["progress"]["unattended"] is False


@pytest.mark.portable
def test_land_step_alone_never_claims_a_live_loop(repo) -> None:
    """167 R8: a train card whose record names a step in flight, with the run lock missing or
    free, is not unattended: a loop that died mid-step, or steps run by hand."""
    _in_train(repo, "gate", 1, "030-draft-land")
    assert not _run_lock_path(repo).exists()
    assert _cards(repo)["030-draft-land"]["progress"]["unattended"] is False
    _let_go(_hold_run_lock(repo))  # the file a loop leaves behind, free
    assert _run_lock_path(repo).exists()
    assert _cards(repo)["030-draft-land"]["progress"]["unattended"] is False


@pytest.mark.portable
def test_reading_the_run_lock_creates_nothing_and_holds_nothing(repo) -> None:
    """167 R9: the board's reading of the lock never creates the file, and leaves a free lock
    free when `state()` returns."""
    _in_train(repo, "stack", 1, "030-draft-land")
    lock = _run_lock_path(repo)
    board.state(repo)
    assert not lock.exists(), "the board created the run lock"
    _let_go(_hold_run_lock(repo))
    board.state(repo)
    fd = os.open(lock, os.O_RDWR)
    try:
        assert factory._try_lock(fd), "the board kept the run lock"
        factory._unlock(fd)
    finally:
        os.close(fd)


@pytest.mark.portable
def test_no_train_no_lock_probe(repo, monkeypatch) -> None:
    """167 R10: with no train card under way, the board never tries the run lock."""
    calls = []
    monkeypatch.setattr(board, "train_run_held", lambda home: calls.append(home) or True)
    _landing_at(repo, "gate", name="032-draft-plain")
    _in_train(repo, "eject", 2, "031-draft-eject", after="gate")
    cards = _cards(repo)
    assert calls == [], "the lock was tried with no train under way"
    assert cards["032-draft-plain"]["progress"]["unattended"] is False
    _in_train(repo, "stack", 1, "030-draft-land")
    assert _cards(repo)["030-draft-land"]["progress"]["unattended"] is True
    assert len(calls) == 1, "tried once a read, however many cards"


IDLE_NEXT = "the landing loop isn't running: /sdlc-factory:land 030 takes it from its last step"


@pytest.mark.portable
@pytest.mark.parametrize("stage", ["test", "shipped"])
def test_a_train_with_no_loop_running_needs_you(repo, monkeypatch, capsys, stage) -> None:
    """401 (#379): a train card whose record names a step in flight while no process holds the
    run lock is under Needs you, its next step naming the landing to rerun, on the board and in
    `status`; with the lock held it stays under Landing, unattended. A stop reads as before."""
    folder = _landing_at(repo, "gate", stage=stage, name="030-draft-land")
    out = {"step": "gate", "round": 1, "moves": 0, "limit": 3, "train": {"k": 1, "n": 2}}
    _write(
        folder / factory.run_records.LAND_STEP, factory.land_step_text(out, "2000-01-01T00:00:00Z")
    )
    card = _cards(repo)["030-draft-land"]
    assert card["column"] == "needs-you", card
    assert card["needs"] == ["landing loop not running: rerun /sdlc-factory:land 030"]
    assert card["next"] == IDLE_NEXT and card["progress"]["unattended"] is False
    assert _placed(_status(repo, monkeypatch, capsys)[0])["030"] == LABEL["needs-you"]
    fd = _hold_run_lock(repo)
    try:
        card = _cards(repo)["030-draft-land"]
        placed = _placed(_status(repo, monkeypatch, capsys)[0])
    finally:
        _let_go(fd)
    assert card["column"] == "landing" and card["progress"]["unattended"] is True, card
    assert card["needs"] == [] and placed["030"] == LABEL["landing"]
    # A stop the loop recorded reads as it does today, lock or none.
    out["step"] = "eject"
    _write(folder / factory.run_records.LAND_STEP,
           factory.land_step_text(out, "2000-01-01T00:00:00Z", "gate", ["red"]))  # fmt: skip
    card = _cards(repo)["030-draft-land"]
    assert card["needs"] == ["landing stopped at gate"], card["needs"]
    assert card["next"].startswith("the landing stopped at gate")


@needs_node
def test_the_page_says_unattended_only_from_the_lock() -> None:
    """167 R11, 849 R11: the page says a train runs unattended only on a landing's
    `p.unattended`, which `board.py` sets from the run lock alone, as `· unattended` at the end of
    its `→ now:` line: never without it, nor on a build, and in no line of its own."""
    land = {"kind": "land", "round": 1, "step": "gate", "steps": _track(board.LAND_TRACK, 2),
            "fraction": None, "elapsed": None}  # fmt: skip
    build = {**land, "kind": "build", "round": 1, "steps": _track(board.TRACK, 1)}
    got = _run_cards("input.map(roundRows)", [
        {**CARD, "progress": {**land, "unattended": True}, "land_rounds": []},
        {**CARD, "progress": {**land, "unattended": False}, "land_rounds": []},
        {**CARD, "progress": {**build, "unattended": True}, "land_rounds": []},
    ])  # fmt: skip
    lines = [[_text(n) for n in _nodes(g) if n["attrs"].get("class") == "now-line"] for g in got]
    assert lines == [["→ now: landing L1 · gate · unattended"], ["→ now: landing L1 · gate"],
                     ["→ now: gate"]], lines  # fmt: skip
    assert all("train --run" not in _text(g) for g in got), [_text(g) for g in got]


@pytest.mark.portable
def test_landing_typical_times_come_from_closed_factory_runs(repo) -> None:
    """133: the rows after the approver are the landing's: its reviews and arbitrations, and its
    gate from `build/land-<n>.gate.md`; a landing step is timed against them."""
    rows = [*RUN[:-2], _row("behaviour", 90), _row("arbiter", 30), _row("code", 70)]
    for name in ("060-draft-a", "061-draft-b", "062-draft-c"):
        _closed(repo, name, 1, rows, land_gates=(40.0,))
    samples = board.history_samples(repo, "main")
    assert samples[("land-review", 1, None)]["060-draft-a"] == [90, 70]
    assert samples[("land-arbitrate", 1, None)]["060-draft-a"] == [30]
    assert samples[("land-gate", 1, None)]["060-draft-a"] == [40.0]
    assert samples[("approve", 1, None)]["060-draft-a"] == [15]
    table = board.typical_times(repo, "main")
    assert table["land-gate/1"] == {"seconds": 40, "samples": 3}
    _landing_at(repo, "gate", since="2000-01-01T00:00:00Z")
    progress = _cards(repo)["030-draft-land"]["progress"]
    assert (progress["typical"], progress["fraction"], progress["samples"]) == (40, 0.95, 3)


@pytest.mark.portable
def test_the_page_labels_a_landing_track_and_says_why_it_stopped() -> None:
    """133: a stop's problems are in the drawer's Yours section (457 R6, R11), from a landing's
    track alone; the page's row and notes for a landing are run under node in
    `test_a_landings_notes_say_its_place_wait_and_moves`."""
    card = {"stage": "test", "column": "needs-you", "needs": ["landing stopped at gate"],
            "land_stop": {"after": "gate", "problems": ["red"]},
            "progress": {"kind": "land", "problems": ["red"]}}  # fmt: skip
    assert board.yours(card)["problems"] == ["red"]
    build = {**card, "progress": {"kind": "build", "problems": ["red"]}}
    assert board.yours(build)["problems"] == [], "a build track's are no landing's"


@pytest.mark.portable
def test_a_landing_card_names_the_landing_not_close(repo) -> None:
    """133 round 1: a landing under way, before or after its commit, names the landing as its next
    step, never the hand-run close or ship; a stopped one names the way on, close by hand for a
    change already shipped, and no landing record leaves close as it was."""
    folder = _landing_at(repo, "review")
    card = _cards(repo)["030-draft-land"]
    assert card["next"] == (
        "the factory is landing it, at review: wait for it, or /sdlc-factory:land 030 if its "
        "session ended"
    )
    why = "its commit failed: the landing's output gives git's words; rerun it once fixed"
    out = {"step": "stop", "round": 1, "moves": 0, "limit": 3}
    _write(folder / factory.run_records.LAND_STEP, factory.land_step_text(out, "", "ship", [why]))
    card = _cards(repo)["030-draft-land"]
    assert card["progress"]["after"] == "ship" and card["progress"]["problems"] == [why]
    assert card["next"] == (
        "the landing stopped at ship: fix what it names, then /sdlc-factory:land 030, or "
        "/sdlc:close 030 by hand"
    ), "a shipped change is closed by hand, never shipped again"
    (folder / factory.run_records.LAND_STEP).unlink()
    assert _cards(repo)["030-draft-land"]["next"] == "/sdlc:close 030"


@pytest.mark.portable
@pytest.mark.parametrize("stage", ["test", "shipped"])
def test_a_change_left_out_at_begin_needs_you(repo, monkeypatch, capsys, stage) -> None:
    """583: a change `train --begin` left out, its record the `eject` after `begin` begin writes,
    is under Needs you on the board and in `status` while the train's loop runs, its need naming
    why and the way on; once a later landing records another step for it, the need goes."""
    said = ("left out of the train: couldn't be brought up to date on main: sdlc.py base refused: "
            "it broke: bring it up to date with /sdlc:ship 030 from its worktree or sdlc.py "
            "resolve; then /sdlc-factory:land 030")  # fmt: skip
    folder = _landing_at(repo, "eject", stage=stage, after="begin", problems=(said,))
    need = f"landing stopped at begin: {said}"
    fd = _hold_run_lock(repo)
    try:
        card = _cards(repo)["030-draft-land"]
        out = _status(repo, monkeypatch, capsys)[0]
    finally:
        _let_go(fd)
    assert (card["column"], card["needs"]) == ("needs-you", [need]), card
    assert _placed(out)["030"] == LABEL["needs-you"], out
    assert f"needs you: {need}" in out, out
    rec = {"step": "stack", "round": 1, "moves": 0, "limit": 3, "train": {"k": 1, "n": 2}}
    _write(folder / factory.run_records.LAND_STEP,
           factory.land_step_text(rec, "2000-01-01T00:00:00Z"))  # fmt: skip
    fd = _hold_run_lock(repo)
    try:
        card = _cards(repo)["030-draft-land"]
    finally:
        _let_go(fd)
    assert (card["column"], card["needs"]) == ("landing", []), card


@pytest.mark.portable
@pytest.mark.parametrize("stage", ["test", "shipped"])
def test_a_change_left_out_at_begin_names_its_own_way_on(repo, stage) -> None:
    """601: the next step of a change `train --begin` left out names no close or ship by hand,
    which a branch behind the base branch can't take: it says the stop's first problem, the
    reason and the way on, as its need does, and the landing once that is done; with no problem
    recorded, begin's own way on. A stop at another step keeps the hand way."""
    said = ("left out of the train: couldn't be brought up to date on main: sdlc.py base refused: "
            "it broke: bring it up to date with /sdlc:ship 030 from its worktree or sdlc.py "
            "resolve; then /sdlc-factory:land 030")  # fmt: skip
    folder = _landing_at(repo, "eject", stage=stage, after="begin", problems=(said,))
    card = _cards(repo)["030-draft-land"]
    assert card["next"] == f"the landing stopped at begin: {said}", card["next"]
    assert "by hand" not in card["next"]
    out = {"step": "eject", "round": 1, "moves": 1, "limit": 3}
    _write(folder / factory.run_records.LAND_STEP,
           factory.land_step_text(out, "2000-01-01T00:00:00Z", "begin", []))  # fmt: skip
    assert _cards(repo)["030-draft-land"]["next"] == (
        "the landing stopped at begin: the train left it out: bring it up to date with "
        "/sdlc:ship 030 from its worktree, or sdlc.py resolve, then /sdlc-factory:land 030"
    ), "no problem recorded: begin's own way on"
    _write(folder / factory.run_records.LAND_STEP,
           factory.land_step_text(out, "2000-01-01T00:00:00Z", "begin", ["it broke"]))  # fmt: skip
    assert _cards(repo)["030-draft-land"]["next"] == (
        "the landing stopped at begin: it broke, then /sdlc-factory:land 030"
    ), "a problem that names no landing gets it"
    _write(folder / factory.run_records.LAND_STEP,
           factory.land_step_text(out, "2000-01-01T00:00:00Z", "gate", ["it broke"]))  # fmt: skip
    assert _cards(repo)["030-draft-land"]["next"].endswith(" by hand"), "another stop keeps it"


@pytest.mark.portable
def test_a_stopped_landing_is_in_needs_you(repo) -> None:
    """2026-11-18-17: a landing that stopped moves its card to Needs you, before its commit and
    after, its `needs you:` line naming the step it stopped after, and its next step the way on
    (2026-11-18-19: `/sdlc:close` by hand on a shipped card, `/sdlc:ship` before). The page needs
    no look of its own for it: the column's is the stop's."""
    why = "sdlc.py close failed: run /sdlc:close 030 by hand to see why"
    folder = _landing_at(repo, "stop", after="close", problems=(why,))
    card = _cards(repo)["030-draft-land"]
    assert (card["column"], card["needs"]) == ("needs-you", ["landing stopped at close"]), card
    assert card["land_stop"] == {"after": "close", "problems": [why], "patched": None}
    assert card["next"] == (
        "the landing stopped at close: fix what it names, then /sdlc-factory:land 030, or "
        "/sdlc:close 030 by hand"
    )
    assert sdlc.run_records.read_land_stop(folder) == card["land_stop"], "as status reads it"
    _landing_at(repo, "stop", stage="test", after="ship", problems=("it broke",),
                name="031-draft-early")  # fmt: skip
    card = _cards(repo)["031-draft-early"]
    assert (card["column"], card["needs"]) == ("needs-you", ["landing stopped at ship"]), card
    assert card["next"].endswith("/sdlc-factory:land 031, or /sdlc:ship 031 by hand")
    running = _cards(repo)
    _landing_at(repo, "review", name="032-draft-running")
    card = _cards(repo)["032-draft-running"]
    assert (card["column"], card["needs"], card["land_stop"]) == ("landing", [], None)
    assert running, "a landing under way keeps its column"
    css, _ = _page_parts()
    # No look of its own: what `card()` draws is run under node in
    # `test_a_stopped_landings_card_takes_its_columns_look`.
    assert "landing-stopped" not in css


@needs_node
def test_a_stopped_landings_card_takes_its_columns_look() -> None:
    """2026-11-18-17: a stopped landing's card carries its column, Needs you, as its class, and
    no class of its own for the stop."""
    land = {"kind": "land", "round": 1, "step": "stop", "stopped": True, "after": "close",
            "steps": _track(board.LAND_TRACK, 6), "fraction": None, "elapsed": None}  # fmt: skip
    got = _run_cards("card(input)", {**CARD, "mode": "factory", "column": "needs-you",
                                     "stage": "shipped", "progress": land})  # fmt: skip
    assert got["kids"][0]["attrs"]["class"] == "card needs-you", got["kids"][0]["attrs"]
    classes = " ".join(n["attrs"].get("class", "") for n in _nodes(got))
    assert "landing-stopped" not in classes, classes


@pytest.mark.portable
def test_the_landing_stop_is_read_as_status_reads_it(repo) -> None:
    """141: `run_records.py`'s reading of a stop in `runs/land-step.md`, the one reader,
    None for a landing under way or no record, and never raises on one that won't read."""
    folder = _landing_at(repo, "stop", after="gate", problems=("the gate failed", "exit 1"))
    assert sdlc.run_records.read_land_stop(folder) == {"after": "gate",
                                                           "problems": ["the gate failed",
                                                                        "exit 1"],
                                                           "patched": None}  # fmt: skip
    out = {"step": "arbitrate", "round": 1, "moves": 0, "limit": 3}
    _write(
        folder / factory.run_records.LAND_STEP, factory.land_step_text(out, "2026-11-18T10:00:00Z")
    )
    assert sdlc.run_records.read_land_stop(folder) is None
    _write(folder / factory.run_records.LAND_STEP, "landing, probably\n")
    assert sdlc.run_records.read_land_stop(folder) is None
    (folder / factory.run_records.LAND_STEP).unlink()
    assert sdlc.run_records.read_land_stop(folder) is None


@pytest.mark.portable
def test_status_lists_a_stopped_landing_under_needs_you(repo, monkeypatch, capsys) -> None:
    """141, 151 R7, R8: `status` reads the landing's stop as the board does: a shipped change whose
    landing stopped is listed under Needs you with its close line, as is one stopped before its
    commit with its change line; a landing under way is under Landing."""
    why = "sdlc.py close failed: run /sdlc:close 030 by hand to see why"
    _landing_at(repo, "stop", after="close", problems=(why,))
    _landing_at(repo, "stop", stage="test", after="ship", problems=("it broke",),
                name="031-draft-early")  # fmt: skip
    _landing_at(repo, "review", name="032-draft-running")
    out, a = _status(repo, monkeypatch, capsys)
    tail = "\n".join(_sections(out)["Needs you"])
    needs = re.findall(r"^\s+(\d{3}  .*?|needs you: .*)$", tail, re.M)
    assert [n.split("  ")[0] if n[0].isdigit() else n for n in needs] == [
        "004", "needs you: decide D1",
        "031", "needs you: landing stopped at ship",
        "030", "needs you: landing stopped at close",
    ], tail  # fmt: skip
    assert "    030  draft-land                   → /sdlc:close 030\n" in tail
    landing = "\n".join(_sections(out)["Landing"])
    assert "    032  draft-running                → /sdlc:close 032" in landing
    assert "030" not in landing and "031" not in landing
    cards = _cards(repo)
    for rec in a["open"]:
        card = cards[f"{rec['id']}-{rec['slug']}"]
        assert rec["needs"] == [n for n in card["needs"] if not n.startswith("fix: ")], rec["id"]


# ---------------------------------------------------------------- the drawer's file (138)


def _drawer(files: dict[str, str], steps: list[tuple[str, str]]) -> dict:
    """The page's `show()` and `paint()` under node, by `steps`, in the order a test names them:
    ("show", path) asks for a file, ("answer", path) gives its text, ("raw", path) clicks Raw."""
    drive = """
      for (const [move, path] of input.steps) {
        if (move === "show") show("005-share", path);
        else if (move === "raw") $("d-raw").click();
        else await answer(fileUrl("005-share", path), input.files[path]);
      }
      return { doc, pane: $("d-doc"), raw: $("d-raw").hidden };
    """
    return _run_page(drive, {"files": files, "steps": steps})


@needs_node
def test_a_stale_response_never_paints_over_the_newer_file() -> None:
    """2026-11-18-9: two files clicked quickly, the older answering last, show the newer."""
    files = {"intent.md": "# Intent\n\nthe older file\n", "notes.md": "the newer file\n"}
    steps = [("show", "intent.md"), ("show", "notes.md"), ("answer", "notes.md")]
    run = _drawer(files, steps + [("answer", "intent.md")])
    assert run["doc"]["path"] == "notes.md"
    assert _text(run["pane"]) == "the newer file"
    in_order = _drawer(files, [("show", "intent.md"), ("answer", "intent.md")])
    assert in_order["doc"]["path"] == "intent.md" and "the older file" in _text(in_order["pane"])


@needs_node
def test_an_empty_file_says_so() -> None:
    """2026-11-18-8: an empty file draws a note, never a blank pane, and no Raw toggle; one
    holding only whitespace is as empty."""
    cases = [
        ("intent.md", ""),
        ("build/round-1.files", ""),
        ("notes.md", "\n"),
        ("a.md", " \n\t\n"),
    ]
    for path, text in cases:
        run = _drawer({path: text}, [("show", path), ("answer", path)])
        assert run["doc"] == {"path": path, "text": text}
        assert _text(run["pane"]) == "This file is empty.", path
        assert _nodes(run["pane"], "pre"), "in the pane's plain style, as an empty folder's note"
        assert run["raw"] is True, "nothing raw to show"


# ---------------------------------------------------------------- escalations that clear (145)

GATE_WHY = "- ESCALATED: gate: tests/test_nothing_local.py fails on the behaviour record\n"
LOOK_WHY = "- ESCALATED: look: the drafts page reads oddly at phone width\n"


def test_a_green_hand_gate_clears_a_gate_reason_until_an_edit(repo, capsys, monkeypatch) -> None:
    """145 R8, the intent's test: a change escalated for a red gate, its tree fixed and a green
    `sdlc.py gate` recorded, is Ready and gone from `■ Needs you`; an edit to a path it
    touches puts it back."""
    _main_check(repo, "test ! -e RED")
    folder = _escalated(repo, "040-esc-gate", "test", commit=["src/gate.py", "RED"])
    _write(folder / "decision.md", f"DECISION: ESCALATE\n\nThe gate is red.\n\n{GATE_WHY}")
    tree = sdlc.checkout_of(folder)
    card = _cards(repo)["040-esc-gate"]
    assert (card["column"], card["needs"]) == ("needs-you", ["gate it green"]), card
    assert card["next"] == "sdlc.py gate 040, once its gate's fault is fixed"
    shown = (folder / "decision.md").read_bytes()
    (tree / "RED").unlink()
    assert _hand_gate(tree, "040") == 0
    capsys.readouterr()
    card = _cards(repo)["040-esc-gate"]
    assert (card["column"], card["needs"], card["answered"]) == ("ready", [], True), card
    assert "040" not in _status(repo, monkeypatch, capsys)[0].split("■ Needs you")[1]
    _write(tree / "src" / "gate.py", "edited after the gate\n")
    card = _cards(repo)["040-esc-gate"]
    assert (card["column"], card["needs"]) == ("needs-you", ["gate it green"]), card
    assert (folder / "decision.md").read_bytes() == shown, "145 R10: never rewritten"


def test_an_open_look_needs_a_decision(repo) -> None:
    """465 R11 (145 R9): a look reason needs `decide D<n>`, named in `decide` as a blocking line
    is, never `acknowledge`; once the person answers it the escalation is answered."""
    folder = _escalated(repo, "041-esc-look", "test", commit=["src/look.py"])
    _write(folder / "decision.md", f"DECISION: ESCALATE\n\nLook at it.\n\n{LOOK_WHY}")
    line = "- [ ] D1 (approver round 1, look): the drafts page reads oddly at phone width\n"
    _write(folder / "decisions.md", "# Decisions\n\n" + line + "  - RISK: low: it squints\n")
    card = _cards(repo)["041-esc-look"]
    assert (card["column"], card["needs"]) == ("needs-you", ["decide D1"]), card
    assert not any(n.startswith("acknowledge") for n in card["needs"])
    assert sdlc.decide_step(card) == "/sdlc-factory:decide 041"
    assert card["next"] == (
        "/sdlc-factory:decide 041 for D1, then /sdlc:ship, or /sdlc-factory:land with the others "
        "ready"
    )
    assert card["pending"] == [] and card["assumed"] == [] and card["problems"] == []
    ticked = line.replace("[ ]", "[x]").rstrip() + " → decided: accepted as built\n"
    _write(folder / "decisions.md", "# Decisions\n\n" + ticked)
    card = _cards(repo)["041-esc-look"]
    assert (card["column"], card["needs"], card["answered"]) == ("ready", [], True), card


def test_a_ready_with_shown_notes_is_ready(repo, monkeypatch, capsys) -> None:
    """465 R2: a READY whose decision holds `- SHOWN:` notes stays in Ready, on the board and in
    `status` alike: they ask nothing of the person until the landing."""
    folder = _escalated(repo, "042-ready-shown", "test", commit=["src/shown.py"])
    _write(folder / "decision.md", "DECISION: READY\n\nFine.\n\n"
           "- SHOWN: the copy on the drafts page — it reads flat\n"
           "- SHOWN: a test leans on the session's settings — it may flake\n")  # fmt: skip
    card = _cards(repo)["042-ready-shown"]
    assert (card["column"], card["needs"]) == ("ready", []), card
    assert len(card["shown"]) == 2
    rec = {"stage": "test", "id": "042", "problems": [], "mode": "factory",
           **sdlc.run_records.reading(folder)}  # fmt: skip
    assert sdlc.needs_of(rec) == [] and sdlc.column(rec | {"needs": []}) == "ready"
    assert "042" not in _status(repo, monkeypatch, capsys)[0].split("■ Needs you")[1]


def test_a_reconsider_look_from_before_still_clears(repo) -> None:
    """465 R9, R13: a ledger from before, its reconsider section filed as a look line and answered
    `seen`, still clears the section: no reconsider, no restart, nothing needed."""
    folder = _escalated(repo, "043-esc-old", "test", commit=["src/old.py"])
    _write(folder / "decision.md", "DECISION: ESCALATE\n\nWhy.\n\n"
           "## Reconsider the approach\n\nSplit it.\n")  # fmt: skip
    line = "- [ ] D1 (approver round 1, look): reconsider the approach — Split it.\n"
    _write(folder / "decisions.md", "# Decisions\n\n" + line)
    card = _cards(repo)["043-esc-old"]
    assert card["column"] == "needs-you"
    assert card["needs"] == ["reconsider the approach", "decide D1"], card["needs"]
    ticked = line.replace("[ ]", "[x]").rstrip() + " → decided: seen\n"
    _write(folder / "decisions.md", "# Decisions\n\n" + ticked)
    card = _cards(repo)["043-esc-old"]
    assert (card["column"], card["needs"], card["reconsider"], card["restart"]) == (
        "ready",
        [],
        False,
        False,
    ), card


def test_a_hand_gate_record_is_no_land_gate_sample(repo) -> None:
    """145 R7: a closed change's `build/gate.md` is no `land-gate` or `gate` sample."""
    record = "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nSeconds: 999\n"
    for name in ("070-draft-a", "071-draft-b", "072-draft-c"):
        _closed(repo, name, 1, land_gates=(40.0,), files={"build/gate.md": record})
    samples = board.history_samples(repo, "main")
    assert samples[("land-gate", 1, None)]["070-draft-a"] == [40.0]
    assert samples[("gate", 1, None)]["070-draft-a"] == [5.0, 6.0]


# ---------------------------------------------------------------- columns that name the state (145)


def _factory_at_state(root: Path, state: str, name: str | None = None) -> str:
    """A factory change at `state`, as a run leaves it: its name."""
    name = name or f"05{len(state)}-fac-{state}"
    stage = {"planned": "plan", "designing": "design", "building": "build", "ready": "test",
             "landing": "shipped"}[state]  # fmt: skip
    folder = _worktree(root, name, 2, stage, commit=[f"src/{state}.py"], factory=True)
    if state in ("ready", "landing"):
        _write(folder / "build" / "round-1.md", "Built.\n")
        _write(folder / "reviews" / "round-1" / "code.md", "VERDICT: PASS\n")
        _write(folder / "decision.md", "DECISION: READY\n\nFine.\n")
    if state == "designing":
        _write(folder / "spec.md", "# spec\n\n## Requirements\n\n- R1. Written.\n")
    return name


def _hand_at_state(root: Path, state: str, name: str | None = None) -> str:
    """A change built by hand at `state`: its name."""
    name = name or f"06{len(state)}-hand-{state}"
    stage = {"planned": "plan", "designing": "design", "building": "build", "ready": "build",
             "landing": "shipped"}[state]  # fmt: skip
    commit = [] if state in ("planned", "designing") else [f"src/{state}.py"]
    folder = _worktree(root, name, 2, stage, commit=commit)
    if state == "ready":
        _write(folder / "findings.md", "# Findings\n")
    return name


@pytest.mark.portable
@pytest.mark.parametrize("state", ["planned", "designing", "building", "ready", "landing"])
def test_hand_and_factory_changes_share_a_column_per_state(repo, state) -> None:
    """145 R15: a change built by hand and one built by the factory, at one state of the work,
    sit in the same column, each card naming its own tool's next step."""
    factory_name, hand_name = _factory_at_state(repo, state), _hand_at_state(repo, state)
    cards = _cards(repo)
    assert cards[factory_name]["column"] == cards[hand_name]["column"] == state, (
        cards[factory_name]["column"], cards[hand_name]["column"],
    )  # fmt: skip


@pytest.mark.portable
def test_a_factory_landing_is_landing_before_and_after_its_commit(repo) -> None:
    """145 R15: a landing in flight is Landing at `test` (before its commit) and `shipped`."""
    _landing_at(repo, "checks", stage="test", rnd=None, moves=0)
    _landing_at(repo, "gate", name="031-draft-after")
    cards = _cards(repo)
    assert cards["030-draft-land"]["column"] == cards["031-draft-after"]["column"] == "landing"


@pytest.mark.portable
def test_a_restart_cut_short_at_test_is_building(repo) -> None:
    """145 R15: a factory change at `test` with no decision is still building."""
    _worktree(repo, "045-fac-cut", 2, "test", commit=["src/cut.py"], factory=True)
    assert _cards(repo)["045-fac-cut"]["column"] == "building"


def test_a_hand_change_is_ready_by_review_or_a_green_gate_never_a_red_one(repo, capsys) -> None:
    """145 R16: Ready once ship's review wrote `findings.md`, or the hand gate is current and
    green; never while it is current and red, whatever the review says."""
    _main_check(repo, "test ! -e RED")
    reviewed = _worktree(repo, "046-hand-reviewed", 1, "build", commit=["src/r.py"])
    _write(reviewed / "findings.md", "# Findings\n")
    green = _worktree(repo, "047-hand-green", 1, "build", commit=["src/g.py"])
    assert _hand_gate(sdlc.checkout_of(green), "047") == 0
    red = _worktree(repo, "048-hand-red", 1, "build", commit=["src/x.py", "RED"])
    _write(red / "findings.md", "# Findings\n")
    assert _hand_gate(sdlc.checkout_of(red), "048") == 1
    capsys.readouterr()
    cards = _cards(repo)
    assert cards["046-hand-reviewed"]["column"] == "ready"
    assert cards["047-hand-green"]["column"] == "ready"
    assert cards["048-hand-red"]["column"] == "building"
    assert cards["048-hand-red"]["next"].startswith("the gate is red")


@pytest.mark.portable
def test_the_columns_name_the_state_of_the_work() -> None:
    """145 R17: the page's columns, keyed as `column()` returns them; 435 R11 adds Stalled."""
    html = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    found = re.findall(r'\{ key: "([a-z-]+)", label: "([^"]+)"', html)
    assert found == [
        ("planned", "Planned"), ("designing", "Designing"), ("building", "Building"),
        ("ready", "Ready"), ("landing", "Landing"), ("stalled", "Stalled"),
        ("needs-you", "Needs you"),
    ]  # fmt: skip


@pytest.mark.portable
def test_the_boards_problem_words_are_the_factorys(tmp_path) -> None:
    """145 R27: a reply or a decision with no answer the script reads is worded on the card as
    the factory words it: the board's copies, pinned."""
    assert sdlc.run_records.no_verdict(2, "code") == factory._no_verdict(2, "code")
    assert sdlc.run_records.no_verdict(1, "test", "land") == factory._no_verdict(1, "test", "land")
    assert "holds no VERDICT: PASS or VERDICT: CHANGES the script reads" in factory._no_verdict(
        1, "code"
    )
    assert factory.run_records.NO_DECISION == (
        "decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or "
        "the only answer it gives)"
    )
    folder = tmp_path / "008-reopen-drafts"
    _write(folder / "reviews" / "round-1" / "code.md", "Looks fine.\n")
    _write(folder / "decision.md", "Ship it, I think.\n")
    problems: list[str] = []
    sdlc.run_records.card_reading(folder, problems)
    assert problems == [factory._no_verdict(1, "code"), factory.run_records.NO_DECISION], problems


# ---------------------------------------------------------------- a landing's progress (145)


@pytest.mark.portable
def test_landing_step_times_come_from_land_times(repo) -> None:
    """145 R20: each closed change's `runs/land-times.jsonl`, read at its `Close` commit's parent,
    gives `land-<step>` samples for the steps it times; a step's figure needs three changes."""
    rows = (
        '{"step": "ship", "round": null, "seconds": 20}\n'
        '{"step": "stack", "round": 1, "seconds": 5}\n'
        '{"step": "resolve", "round": 1, "seconds": 900}\n'
        '{"step": "recheck", "round": 1, "seconds": 7}\n'
    )
    for name in ("080-draft-a", "081-draft-b", "082-draft-c"):
        _closed(repo, name, 2, files={"runs/land-times.jsonl": rows})
    samples = board.history_samples(repo, "main")
    assert samples[("land-ship", 2, None)]["080-draft-a"] == [20]
    assert samples[("land-recheck", 2, None)]["081-draft-b"] == [7]
    assert ("land-resolve", 2) not in samples, "an open-ended step is never timed"
    table = board.typical_times(repo, "main")
    assert table["land-ship/2"] == {"seconds": 20, "samples": 3}
    assert table["land-stack/2"]["seconds"] == 5


@pytest.mark.portable
def test_an_open_ended_step_never_shows_a_fraction(repo) -> None:
    """145 R21: with history for every step, an open-ended step shows its elapsed time and that
    it is running, never a fraction or a typical time; a timed step with no history the same."""
    folder = _landing_at(repo, "gate")
    history = {
        f"land-{step}/1": {"seconds": 60, "samples": 3} for step in factory.run_records.LAND_STEPS
    }
    entry = {"stage": "shipped", "tier": 1}
    for step in factory.run_records.LAND_STEPS:
        if step in sdlc.run_records.LAND_STOPS:
            continue
        out = {"step": step, "round": 1, "moves": 0, "limit": 3}
        _write(
            folder / factory.run_records.LAND_STEP,
            factory.land_step_text(out, "2000-01-01T00:00:00Z"),
        )
        found = board._land_progress(entry, folder, [], history, 1e9)
        if step in board.LAND_OPEN:
            assert (found["fraction"], found["typical"], found["running"]) == (None, None, True)
        else:
            assert found["fraction"] == board.CAP and found["running"] is False, step
        assert found["elapsed"] > 0
        bare = board._land_progress(entry, folder, [], {}, 1e9)
        assert (bare["fraction"], bare["running"]) == (None, True), step
    assert set(board.LAND_OPEN) == {"resolve", "mend", "cases", "wait", "patch"}  # 581: a round


@pytest.mark.portable
@pytest.mark.parametrize("stage", ["test", "shipped"])
def test_a_landing_record_naming_fix_is_not_in_flight(tmp_path, stage) -> None:
    """456 R21: a `runs/land-step.md` an old landing left naming `fix`, a step the landing no
    longer takes, reads as no landing in flight, with no problem, for the board and `status`."""
    folder = tmp_path / "030-draft-land"
    out = {"step": "fix", "round": 1, "moves": 0, "limit": 3}
    _write(
        folder / factory.run_records.LAND_STEP, factory.land_step_text(out, "2000-01-01T00:00:00Z")
    )
    assert "fix" not in factory.run_records.LAND_STEPS and "fix" not in sdlc.run_records.LAND_STEPS
    assert sdlc.run_records.landing(folder, stage) == (False, None)


@pytest.mark.portable
def test_a_train_of_three_shows_its_step_place_and_wait(repo) -> None:
    """145 R23, the intent's test: one change stacking and two waiting their turn, each card with
    its step, its place, and what it waits on, never the last step it finished."""
    names = ["030-draft-one", "031-draft-two", "032-draft-three"]
    records = [
        {"step": "stack", "train": {"k": 1, "n": 3}},
        {"step": "wait", "train": {"k": 2, "n": 3}, "waits": f"stack on {names[0]}"},
        {"step": "wait", "train": {"k": 3, "n": 3}, "waits": f"stack on {names[1]}"},
    ]
    for name, rec in zip(names, records, strict=True):
        folder = _landing_at(repo, "ship", name=name)
        out = {"round": 1, "moves": 0, "limit": 3, **rec}
        _write(
            folder / factory.run_records.LAND_STEP,
            factory.land_step_text(out, "2000-01-01T00:00:00Z"),
        )
    # A loop runs the train (401: with none, each card is under Needs you).
    fd = _hold_run_lock(repo)
    try:
        cards = _cards(repo)
    finally:
        _let_go(fd)
    got = [
        (cards[n]["progress"]["steps"][1]["label"], cards[n]["progress"]["train"],
         cards[n]["progress"]["wait"])
        for n in names
    ]  # fmt: skip
    assert got == [
        ("stacking", "1 of 3", None),
        ("waiting", "2 of 3", "waiting to stack on 030"),
        ("waiting", "3 of 3", "waiting to stack on 031"),
    ], got
    assert all(cards[n]["column"] == "landing" for n in names)
    assert "the factory is landing it, at wait" not in cards[names[1]]["next"]
    assert cards[names[1]]["next"] == (
        "waiting to stack on 030: wait for it, or /sdlc-factory:land 031 if its session ended"
    )


@pytest.mark.portable
def test_the_land_record_readers_are_pinned_copies() -> None:
    """145 R24: the board reads `WAITS:` and the times rows through the one reader the factory
    reads them with, over the shared table."""
    cases = json.loads((ROOT / "tests" / "fixtures" / "land-record-cases.json").read_text("utf-8"))
    for out in cases["steps"]:
        text = factory.land_step_text(
            out, "2026-11-18T10:00:00Z", out.get("after"), out.get("problems", [])
        )
        assert factory.run_records.read_land_step(text)["waits"] == out.get("waits"), out
    assert factory.run_records.read_land_times(cases["times"][0]) == [
        {"step": "ship", "round": None, "seconds": 12.5},
        {"step": "gate", "round": 1, "seconds": 40.0},
    ]
    assert set(board.LAND_AT) == set(factory.run_records.LAND_STEPS)


@pytest.mark.portable
def test_a_recheck_after_the_commit_sits_after_the_gate(repo) -> None:
    """145 R26: the track names the post-commit checks as their own position, after the gate."""
    _landing_at(repo, "recheck")
    progress = _cards(repo)["030-draft-land"]["progress"]
    shown = [s["label"] + (" (current)" if s["state"] == "current" else "")
             for s in progress["steps"]]  # fmt: skip
    assert shown == [
        "ship", "rebase", "gate", "acceptance (current)", "review", "arbitrate", "close"
    ]  # fmt: skip


# ------------------------------------------------------- status by the board's states (151)

LABEL = {"planned": "Planned", "designing": "Designing", "building": "Building", "ready": "Ready",
         "landing": "Landing", "needs-you": "Needs you"}  # fmt: skip
STATES = ["Planned", "Designing", "Building", "Ready", "Landing"]


def _sections(out: str) -> dict[str, list[str]]:
    """Each `■ ` section's lines by its heading, less the count after a `:`."""
    found: dict[str, list[str]] = {}
    name = None
    for line in out.splitlines():
        if line.startswith("■ "):
            name = line[2:].split(":", 1)[0]
            found[name] = []
        elif name is not None:
            found[name].append(line)
    return found


def _placed(out: str) -> dict[str, str]:
    """Each change id `status` lists under a board state, and that state's heading."""
    return {
        m.group(1): head
        for head, lines in _sections(out).items()
        if head in (*STATES, "Needs you")
        for m in map(re.compile(r"^    (\d{3,})  ").match, lines)
        if m
    }


def test_the_column_rule_is_sdlcs_alone() -> None:
    """151 R1, R2: the column rule and how far a hand-built change has got live in `sdlc.py`; the
    board calls them, and defines neither again. Which column each change takes is
    `test_status_places_each_change_under_its_board_column`'s (502 R6)."""
    source = (ROOT / "scripts" / "board.py").read_text(encoding="utf-8")
    for name in ("column", "_seen", "_touched", "_rebasing"):
        assert f"def {name}(" not in source, name
    assert not re.search(r"^BY_STAGE\b", source, re.M)
    assert 'entry["column"] = sdlc.column(entry)' in source
    for name in ("column", "seen_stage", "touched_paths", "rebasing_branches", "BY_STAGE"):
        assert hasattr(sdlc, name), name


@pytest.mark.portable
def test_factory_land_steps_match_the_boards_track() -> None:
    """151 R3: the steps `status` reads as a landing in flight are the board's track's."""
    assert set(sdlc.run_records.LAND_STEPS) == set(board.LAND_AT)
    assert set(sdlc.run_records.LAND_STOPS) <= set(sdlc.run_records.LAND_STEPS) | {"stop"}


def _land_steps_written(path: Path) -> set[str]:
    """Each step `path` records by name: the third argument of a `_record_land()` call."""
    import ast

    return {
        node.args[2].value
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8")))
        if isinstance(node, ast.Call)
        and getattr(node.func, "id", getattr(node.func, "attr", None)) == "_record_land"
        and len(node.args) > 2
        and isinstance(node.args[2], ast.Constant)
    }


@pytest.mark.portable
def test_the_stops_status_reads_are_the_ones_the_factory_writes() -> None:
    """Nit 2026-11-19-6: `LAND_STOPS` has no twin in `factory.py`, so it is pinned against what
    the factory writes. Every step a landing records is on the track or a stop core reads, and
    every stop core reads is one a landing records."""
    scripts = ROOT / "plugins" / "factory" / "scripts"
    # 500: the train and the patch round left `landing.py` and `factory.py` with their records.
    files = ("factory.py", "landing.py", "train.py", "patch_round.py")
    written = set().union(*(_land_steps_written(scripts / name) for name in files))
    stops = set(sdlc.run_records.LAND_STOPS)
    assert written - set(factory.run_records.LAND_STEPS) <= stops, written
    assert stops <= written, written


@pytest.mark.portable
def test_the_board_and_status_read_a_landing_in_flight_alike(repo, monkeypatch, capsys) -> None:
    """151 R3, R4: a landing at `ship`, `gate` or `wait` is Landing on both sides; one stopped at
    `stop` or `eject` is Landing on neither; a record that won't read is the board's problem on
    both."""
    names = {}
    for n, step in enumerate(("ship", "gate", "wait", "stop", "eject")):
        name = f"07{n}-land-{step}"
        _landing_at(repo, step, stage="test", after="gate" if step in ("stop", "eject") else None,
                    name=name)  # fmt: skip
        names[name[:3]] = name
    garbled = _landing_at(repo, "gate", stage="test", name="079-land-garbled")
    _write(garbled / factory.run_records.LAND_STEP, "landing, probably\n")
    names["079"] = "079-land-garbled"
    problem = "runs/land-step.md doesn't open with STEP:"
    assert sdlc.run_records.landing(garbled, "test") == (False, problem)
    assert sdlc.run_records.landing(garbled, "build") == (False, None), "only at a landing's stages"
    cards = _cards(repo)
    out, a = _status(repo, monkeypatch, capsys)
    placed = _placed(out)
    for ident, name in names.items():
        assert LABEL[cards[name]["column"]] == placed[ident], (name, placed[ident])
    assert [cards[names[i]]["column"] for i in ("070", "071", "072")] == ["landing"] * 3
    assert [cards[names[i]]["column"] for i in ("073", "074", "079")] == ["needs-you"] * 3
    assert problem in cards["079-land-garbled"]["problems"]
    rec = next(r for r in a["open"] if r["id"] == "079")
    assert rec["needs"][0] == f"fix: {problem}", rec["needs"]


@pytest.mark.portable
def test_status_prints_the_board_states_in_order(repo, monkeypatch, capsys) -> None:
    """151 R6: five state headings right after the first line, in the board's order, each with
    its count, an empty one alone; none of the three it replaces."""
    out, _ = _status(repo, monkeypatch, capsys)
    lines = out.splitlines()
    heads = [line for line in lines if line.startswith("■ ")]
    assert [h.split(":", 1)[0] for h in heads[:5]] == [f"■ {s}" for s in STATES], heads
    assert lines[1] == "" and lines[2] == heads[0], lines[:3]
    sections = _sections(out)
    for state in STATES:
        ids = [line for line in sections[state] if re.match(r"^    \d{3,}  ", line)]
        assert f"■ {state}: {len(ids)}" in heads, (state, heads)
    assert heads[4] == "■ Landing: 0" and sections["Landing"] == [""], "an empty state, alone"
    for old in ("■ Open changes", "■ Shipped", "■ Ready to close", "■ What needs me"):
        assert old not in out, old


@pytest.mark.portable
def test_status_lists_a_change_closing_or_rebasing_under_landing(repo, monkeypatch, capsys) -> None:
    """151 R7: a shipped or dropped change waiting on close prints its close line under Landing,
    and so does a shipped one a stopped rebase holds; an open landing in flight its change line."""
    _hand_at_state(repo, "landing")
    _landing_at(repo, "gate", stage="test", name="031-draft-flying")
    folder = _landing_at(repo, "resolve")
    tree = sdlc.checkout_of(folder)
    _write(repo / "src" / "land.py", "main's own\n")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "main moves")
    stopped = subprocess.run(["git", "-C", str(tree), "rebase", "main"], capture_output=True,
                             encoding="utf-8")  # fmt: skip
    assert stopped.returncode != 0
    assert "030-draft-land" not in {r["branch"] for r in sdlc.ready_to_close(repo)}
    assert "030-draft-land" in sdlc.rebasing_branches(repo)
    out, _ = _status(repo, monkeypatch, capsys)
    landing = "\n".join(_sections(out)["Landing"])
    assert "030  draft-land                   → /sdlc:close 030" in landing, landing
    assert "067  hand-landing                 → /sdlc:close 067" in landing, landing
    assert re.search(r"^    031  T1 test ", landing, re.M), landing
    assert out.count("→ /sdlc:close 030") == 1
    _git(tree, "rebase", "--abort")


@pytest.mark.portable
def test_a_put_back_change_names_the_factory_s_landing(repo, monkeypatch, capsys) -> None:
    """487: a shipped change a stopped train put back (its landing commit, `Sdlc-Landed:` on it, at
    its branch's tip, and no `Close` commit for it on the base) names `/sdlc-factory:land NNN` in
    `status` and on the board, as the factory's `_unlanded_shipped()` reads it; one shipped by hand
    still names `/sdlc:close NNN`, and so does the put-back one once its `Close` commit is on the
    base, its line then saying its close is unfinished (792 R8)."""
    folder = _worktree(repo, "033-draft-back", 1, "shipped", commit=["src/back.py"], factory=True)
    tree = sdlc.checkout_of(folder)
    _git(tree, "commit", "-q", "--allow-empty", "-m", "Draft back",
         "-m", f"{factory.run_records.LANDED}: by=person")  # fmt: skip
    hand = _hand_at_state(repo, "landing")
    out, _ = _status(repo, monkeypatch, capsys)
    assert f"033  {'draft-back':<28} → /sdlc-factory:land 033\n" in out, out
    assert f"067  {'hand-landing':<28} → /sdlc:close 067\n" in out, out
    cards = _cards(repo)
    assert cards["033-draft-back"]["next"] == "/sdlc-factory:land 033"
    assert cards[hand]["next"] == "/sdlc:close 067"
    _git(repo, "commit", "-q", "--allow-empty", "-m", "Close 033-draft-back")
    out, _ = _status(repo, monkeypatch, capsys)
    said = "landed on main, its close unfinished: /sdlc:close 033 finishes it"
    assert f"033  {'draft-back':<28} → {said}\n" in out, out
    assert _cards(repo)["033-draft-back"]["next"] == "/sdlc:close 033"


@pytest.mark.portable
def test_status_places_each_change_under_its_board_column(repo, monkeypatch, capsys) -> None:
    """151 R9: one change built by hand and one by the factory at each of the six states, each
    under the `status` heading that is its board column's label."""
    made = {}
    for n, state in enumerate(("planned", "designing", "building", "ready", "landing")):
        made[_hand_at_state(repo, state, f"09{n}-hand-{state}")] = state
        if state != "landing":
            made[_factory_at_state(repo, state, f"08{n}-fac-{state}")] = state
    made[_landing_at(repo, "gate", stage="test", name="084-fac-landing").name] = "landing"
    spec = _worktree(repo, "095-hand-spec", 2, "plan")
    _write(spec / "spec.md", "# spec\n\n## Requirements\n\n- R1. Written.\n")
    made["095-hand-spec"] = "needs-you"
    made[_stopped_run(repo, "085-fac-stopped").name] = "needs-you"
    # 245 R8: an escalated change ship works on, and one at ship's question.
    made[_escalated(repo, "086-fac-shipping", "test").name] = "landing"
    _ship_marker(repo, "086-fac-shipping", "gate")
    made[_escalated(repo, "087-fac-asking", "test").name] = "needs-you"
    _ship_marker(repo, "087-fac-asking", "asking")
    cards = _cards(repo)
    out, _ = _status(repo, monkeypatch, capsys)
    placed = _placed(out)
    for name, state in made.items():
        assert cards[name]["column"] == state, (name, cards[name]["column"])
        assert placed[name[:3]] == LABEL[state], (name, placed.get(name[:3]))


@pytest.mark.portable
def test_a_plan_change_being_specified_is_designing(repo, monkeypatch, capsys) -> None:
    """195: a factory change at `plan` whose spec-writer runs (an upgraded run's `STEP: spec`, or
    a spec-writer session not yet returned) or whose draft waits for the person's yes sits under
    Designing, on the board and in `status`, its `stage:` line untouched; one with neither, or
    whose returned draft is gone, stays under Planned."""
    scaffold = "# spec\n\n<Numbered requirements.>\n<Design.>\n"
    runs = {
        "096-spec-step": {"runs/step.md": "STEP: spec\nROUND: 2\nAFTER: upgrade\n"},
        "097-spec-draft": {"runs/spec-writer.sessions": "s-1\n", "runs/spec-draft.md": "# d\n",
                           "runs/costs.jsonl": '{"session": "s-1", "role": "spec-writer"}\n'},
        "098-spec-running": {"runs/spec-writer.sessions": "s-1\ns-2\n",
                             "runs/costs.jsonl": '{"session": "s-1", "role": "spec-writer"}\n'},
        "099-spec-gone": {"runs/spec-writer.sessions": "s-1\n",
                          "runs/costs.jsonl": '{"session": "s-1", "role": "spec-writer"}\n'},
        "100-spec-none": {"runs/costs.jsonl": ""},
    }  # fmt: skip
    for name, files in runs.items():
        folder = _worktree(repo, name, 2, "plan")
        _write(folder / "spec.md", scaffold)
        for rel, text in files.items():
            _write(folder / rel, text)
    want = {"096-spec-step": "designing", "097-spec-draft": "designing",
            "098-spec-running": "designing", "099-spec-gone": "planned",
            "100-spec-none": "planned"}  # fmt: skip
    cards = _cards(repo)
    out, _ = _status(repo, monkeypatch, capsys)
    placed = _placed(out)
    for name, state in want.items():
        assert cards[name]["mode"] == "factory", name
        assert (cards[name]["stage"], cards[name]["column"]) == ("plan", state), name
        assert placed[name[:3]] == LABEL[state], (name, placed.get(name[:3]))
        intent = repo / ".claude" / "worktrees" / name / ".sdlc" / "work" / name / "intent.md"
        assert "stage: plan" in intent.read_text(encoding="utf-8"), name


def test_status_never_loads_the_board(repo, monkeypatch, capsys) -> None:
    """R1 (091), 151 R10: only `board`'s dispatch loads `board.py`, so no other command pays for
    it, `status` included."""
    source = (ROOT / "scripts" / "sdlc.py").read_text(encoding="utf-8")
    calls = re.findall(r"(?<!def )_load_board\(\)", source)
    assert len(calls) == 1 and "return _load_board().cmd_board(root, args.port)" in source
    assert "board" not in vars(sdlc), "nothing binds it at import, as retro is bound"

    def refuse():
        raise AssertionError("status loaded the board")

    monkeypatch.setattr(sdlc, "_load_board", refuse)
    _status(repo, monkeypatch, capsys)


@pytest.mark.portable
def test_nothing_names_a_retired_status_section() -> None:
    """151 R12: every reader of `status`'s sections reads the board's states."""
    retired = ("■ What needs me", "Ready to close", "■ Open changes")
    for top in ("skills", "plugins", "docs", "scripts"):
        for path in (ROOT / top).rglob("*"):
            if not path.is_file() or path.suffix not in (".md", ".py", ".html", ".toml", ".json"):
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            for old in retired:
                assert old not in text, (path.relative_to(ROOT).as_posix(), old)


@pytest.mark.portable
def test_the_dashboard_skill_offers_another_port_on_a_refusal() -> None:
    """167 R6: the dashboard skill's first step reads `already` as this repo's board, the one to
    open, and a refusal as another repo's board or something else, rerun on another `--port`."""
    text = (ROOT / "skills" / "dashboard" / "SKILL.md").read_text(encoding="utf-8")
    step = text[text.index("## Step 1") : text.index("## Step 2")]
    flat = " ".join(step.split())
    assert '"already"' in flat and "this repo's board" in flat, flat
    assert "the one to open" in flat, flat
    assert "another repo's board" in flat and "something else" in flat, flat
    assert re.search(r"another `--port`", flat) and "5171" in flat, flat
    assert "sdlc.py board --port 5170\n" in step, "the command is unchanged"


# ------------------------------------------------------- one meaning per word (187)


@pytest.mark.portable
def test_an_old_verifier_row_counts_as_arbitrate() -> None:
    """187 R14: a `costs.jsonl` row from before the rename, `role: verifier`, is the arbiter's, in
    the build's rounds and the landing's alike."""
    rows = [_row("builder", 100), _row("code", 30), _row("verifier", 20), _row("builder", 40),
            _row("code", 10), _row("arbiter", 25), _row("approver", 15), _row("code", 70),
            _row("verifier", 30)]  # fmt: skip
    costs = "".join(json.dumps({"role": r, **f}) + "\n" for r, f in rows)
    out = board.step_samples(costs, [])
    assert out["arbitrate"] == [20, 25]
    assert out["land-arbitrate"] == [30]
    assert "verify" not in out and "land-verify" not in out


@pytest.mark.portable
def test_an_old_verify_step_sits_at_arbitrate(repo) -> None:
    """187 R14, R17: a `STEP: verify` written before the rename sits at the build track's
    `arbitrate`, and a landing's `verify` at the landing track's."""
    _run_at(repo, "verify", 1)
    progress = _cards(repo)["016-draft-tags"]["progress"]
    assert progress["step"] == "arbitrate"
    assert [s["name"] for s in progress["steps"]][3] == "arbitrate"
    assert _states(_cards(repo)["016-draft-tags"]) == TRACKS["arbitrate"]
    _landing_at(repo, "verify")
    progress = _cards(repo)["030-draft-land"]["progress"]
    assert progress["step"] == "arbitrate"
    assert [s["state"] for s in progress["steps"]] == LANDS["arbitrate"]
    assert progress["steps"][5]["label"] == "arbitrate"


@pytest.mark.portable
def test_the_tracks_and_chip_say_arbitrate_and_acceptance() -> None:
    """187 R17: the step tracks' positions and labels, and the round chip, say the new words."""
    assert board.TRACK == ("build", "gate", "review", "arbitrate", "rework", "approve")
    assert board.LAND_TRACK == (
        "ship", "rebase", "gate", "acceptance", "review", "arbitrate", "close"
    )  # fmt: skip
    assert board.LAND_LABEL["checks"] == board.LAND_LABEL["recheck"] == "acceptance"
    assert "arbitrate" in board.LAND_TIMED and "verify" not in board.LAND_AT


@needs_node
def test_a_rounds_arbitrate_cell_says_what_the_arbiter_kept() -> None:
    """187 R17, 849 R2, R9: a past round's arbitrate cell is drawn once the arbiter wrote, its
    title what the arbiter kept and dropped: `arbitrate` when it kept none, `arbiter kept <k>`
    when it kept any; a round with no arbiter has no cell; never `verifier`."""
    unweighed = {**ROUND_ONE, "round": 2, "verified": None}
    clean = {**ROUND_ONE, "round": 3, "verified": {"kept": 0, "dropped": 2}}
    got = _run_cards("roundRows(input)", {**CARD, "mode": "factory", "progress": None,
                                          "rounds": [ROUND_ONE, unweighed, clean],
                                          "land_rounds": []})  # fmt: skip
    cells = [(_text(n), n["attrs"].get("title")) for n in _nodes(got, "span")
             if "arbit" in _text(n)]  # fmt: skip
    assert cells == [("✓ arbiter kept 1", "the arbiter kept 1 · dropped 1"),
                     ("✓ arbitrate", "the arbiter kept 0 · dropped 2")], cells  # fmt: skip
    assert "verifier" not in _text(got) and "check(s)" not in _text(got)


@pytest.mark.portable
def test_a_card_counts_acceptance_and_its_last_run(repo) -> None:
    """187 R18: a card says `acceptance: N`, and once `build/land-accept.md` holds an attempt,
    how its last one went; a record with no readable verdict says the count alone."""
    folder = _landing_at(repo, "checks", stage="test")
    _write(folder / "checks.md", "# Checks\n\n## It holds\n\n```sh\ntrue\n```\n\n## And this\n\n"
           "```sh\ntrue\n```\n")  # fmt: skip
    card = _cards(repo)["030-draft-land"]
    assert (card["checks"], card["accept"]) == (2, None)
    attempt = "## Attempt {n}\n\nVerdict: {v}\nBuild: abc\n\n- It holds: exit 0, passed\n"
    _write(folder / "build" / "land-accept.md", "ACCEPT: FAIL\n\n" + attempt.format(n=1, v="PASS")
           + "\n" + attempt.format(n=2, v="FAIL"))  # fmt: skip
    assert _cards(repo)["030-draft-land"]["accept"] == "FAIL"
    _write(folder / "build" / "land-accept.md", "ACCEPT: PASS\n\n## Attempt 1\n\nBuild: abc\n")
    assert _cards(repo)["030-draft-land"]["accept"] is None


@pytest.mark.parametrize(
    "command, verdict, summary",
    [("echo 3309 passed in 9s; echo done", "PASS", "3309 passed in 9s"),
     ("echo boom; echo; exit 1", "FAIL", "boom"),
     ("echo all fine", "PASS", None)],
    ids=["green-count", "red-no-count", "green-no-count"],
)  # fmt: skip
def test_the_gate_badge_names_its_command_and_result(repo, capsys, command, verdict, summary):
    """187 R19: beside `gate green` / `gate red`, the card says what the gate ran and how it
    ended: the runner's count line, or on red with none the output's last line."""
    _main_check(repo, command)
    folder = _worktree(repo, "012-draft-pins", 1, "plan", commit=["src/pins.py"])
    _hand_gate(sdlc.checkout_of(folder), "012")
    capsys.readouterr()
    gate = _cards(repo)["012-draft-pins"]["gate"]
    assert (gate["verdict"], gate["command"], gate["summary"]) == (verdict, command, summary)
    assert gate["exit"] == ("0" if verdict == "PASS" else "1")


@needs_node
def test_a_cards_lines_come_from_its_own_fields() -> None:
    """What `card()` draws from a card's own fields, run under node: 187 R19, beside the gate
    badge, what the gate ran and how it ended, the runner's count when there is one; 187 R18,
    `acceptance: N`, and how its last run went once one did; 245 R18, an `autopilot` badge only
    on a card autopilot opened; 233, a stop its supervisor is mending as a state line, never a
    flag; 359 R8, the card's wait for the machine."""
    gate = {"current": True, "verdict": "PASS", "command": "./check.sh", "summary": "9 passed",
            "exit": "0"}  # fmt: skip
    mending = {"kind": "build", "step": "mend", "round": 2, "steps": _track(board.TRACK, 0),
               "fraction": None, "elapsed": 60}  # fmt: skip
    wait = {"place": 2, "kind": "gate", "weight": 3, "waited": 30, "cause": "slots"}
    cards = [
        {**CARD, "gate": gate},
        {**CARD, "gate": {**gate, "verdict": "FAIL", "summary": None, "exit": "1"}},
        {**CARD, "checks": 2},
        {**CARD, "checks": 2, "accept": "PASS"},
        {**CARD, "checks": 2, "accept": "FAIL"},
        {**CARD, "opened_by": "autopilot"},
        {**CARD, "opened_by": "person"},
        {**CARD, "mode": "factory", "progress": mending, "mending": {"role": "builder",
                                                                    "round": 2}},
        {**CARD, "machine_wait": wait},
    ]  # fmt: skip
    got = _run_cards("input.map(card)", cards)

    def spans(tree, cls: str) -> list[str]:
        return [_text(n) for n in _nodes(tree) if n["attrs"].get("class") == cls]

    assert [spans(t, "gate-ran") for t in got[:2]] == [
        ["./check.sh: 9 passed, exit 0"], ["./check.sh: exit 1"]
    ]  # fmt: skip
    meta = [[_text(k) for k in _nodes(t) if k["tag"] == "span" and not k["attrs"]
             and "acceptance" in _text(k)] for t in got[2:5]]  # fmt: skip
    assert meta == [["acceptance: 2"], ["acceptance: 2, passed"], ["acceptance: 2, failed"]]
    assert [spans(t, "badge autopilot") for t in got[5:7]] == [["autopilot"], []]
    assert spans(got[7], "state") == ["mending the builder: asking it again for round 2's reply"]
    assert not [n for n in _nodes(got[7]) if "flag" in n["attrs"].get("class", "")]
    waits = [[n["attrs"]["title"] for n in _nodes(t) if n["attrs"].get("class") == "machine-wait"]
             for t in got]  # fmt: skip
    assert waits == [[]] * 8 + [["waiting for the machine: place 2 · gate · 30s · slots full"]]


@pytest.mark.portable
def test_an_old_gate_record_shows_the_badge_alone(repo) -> None:
    """187: a hand gate record from before the `Command:` line has no command or summary."""
    folder = _worktree(repo, "012-draft-pins", 1, "plan", commit=["src/pins.py"])
    _write(folder / "build" / "gate.md", "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nExit: 0\n")
    gate = _cards(repo)["012-draft-pins"]["gate"]
    assert (gate["command"], gate["summary"]) == (None, None)


# ---------------------------------------------------------------- a parked change (222)


# A park that began 30 minutes before the far deadline the tests give it, so the default 60-minute
# cap leaves that deadline as it is.
PARK_SINCE = "2998-12-31T23:30:00Z"


def _parked_at(root: Path, deadline: str, since: str = PARK_SINCE) -> Path:
    """A factory run its supervisor last read as `parked`, its park written by `factory.py`'s own
    writer, `deadline` its deadline."""
    folder = _run_at(root, "parked")
    fields = {"step": "gate", "round": 1, "resource": "staging db", "holder": "219-other",
              "since": since, "retry": "2998-12-31T23:35:00Z",
              "deadline": deadline, "attempts": 2}  # fmt: skip
    _write(folder / factory.run_records.PARKED, factory.parking.park_text(fields, []))
    return folder


PARK_LINE = (
    "parked on staging db, held by 219-other; retry 2998-12-31T23:35:00Z, deadline {deadline}"
)


@pytest.mark.portable
def test_a_parked_card_sits_at_the_gate_and_moves_to_needs_you_past_its_deadline(repo) -> None:
    """222 R16: a park within its deadline is Building, its track at the gate saying what is held,
    by whom, and until when; past its deadline with no stop recorded, Needs you."""
    later = "2999-01-01T00:00:00Z"
    _parked_at(repo, later)
    card = _cards(repo)["016-draft-tags"]
    assert card["column"] == "building", card
    gate = card["progress"]["steps"][board.TRACK.index("gate")]
    assert gate == {"name": "gate", "state": "parked", "label": PARK_LINE.format(deadline=later)}
    assert card["parked"]["holder"] == "219-other"
    past = "2020-01-01T01:00:00Z"
    _write(repo / ".sdlc" / "work" / "016-draft-tags" / factory.run_records.PARKED,
           factory.parking.park_text({**card["parked"], "deadline": past}, []))  # fmt: skip
    card = _cards(repo)["016-draft-tags"]
    assert card["column"] == "needs-you"
    assert "parked past its deadline: free staging db" in card["needs"], card["needs"]


@pytest.mark.portable
def test_a_park_past_the_base_branchs_deadline_needs_you(repo, monkeypatch, capsys) -> None:
    """229: the board and `status` read a park's deadline cut to `SINCE` plus the base branch's
    `[park] deadline`, as `verdicts` does, so a record whose own deadline is far off still needs
    you once the cut one has passed."""
    _parked_at(repo, "2999-01-01T00:00:00Z", since="2020-01-01T00:00:00Z")
    card = _cards(repo)["016-draft-tags"]
    assert card["parked"]["deadline"] == "2020-01-01T01:00:00Z", card["parked"]
    assert card["column"] == "needs-you", card
    assert "parked past its deadline: free staging db" in card["needs"], card["needs"]
    out, _ = _status(repo, monkeypatch, capsys)
    assert "016" in "\n".join(_sections(out)["Needs you"]), out


def test_status_shows_a_parked_change_under_building(repo, monkeypatch, capsys) -> None:
    """222 R16: `status` lists a parked change under Building with its park's line, and one past
    its deadline under Needs you, as the board does."""
    later = "2999-01-01T00:00:00Z"
    _parked_at(repo, later)
    out, _ = _status(repo, monkeypatch, capsys)
    building = "\n".join(_sections(out)["Building"])
    held, _, when = PARK_LINE.format(deadline=later).partition("; ")
    assert "016" in building and f"⏸ {held};\n" in building and f"  {when}\n" in building, building
    folder = repo / ".sdlc" / "work" / "016-draft-tags"
    park = sdlc.run_records.park(folder, 60)
    _write(folder / factory.run_records.PARKED,
           factory.parking.park_text({**park, "deadline": "2020-01-01T01:00:00Z"}, []))  # fmt: skip
    out, _ = _status(repo, monkeypatch, capsys)
    assert "016" in "\n".join(_sections(out)["Needs you"])
    assert "016" not in "\n".join(_sections(out)["Building"])


def _mending_run(root: Path, way: str, ago: int) -> Path:
    """A run stopped for a `mend` (or `way`) whose builder mend started `ago` seconds ago, its
    records as `verdicts --record` and `agent --task mend` write them."""
    folder = _stopped_run(root)
    _write(
        folder / factory.run_records.STOPPED,
        factory.stop_text(folder.name, way, ["no ## Evidence"]),
    )
    since = datetime.fromtimestamp(time.time() - ago, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    out = {"next": "mend", "round": 1, "limit": 3, "reviewers": FULL, "role": "builder"}
    _write(folder / factory.run_records.STEP, factory.step_text(out, since))
    return folder


@pytest.mark.portable
def test_a_card_being_mended_is_building_with_a_mending_step(repo) -> None:
    """233: a `mend` stop whose mend started is Building, its track at the builder's step marked
    `mending builder`, its time running with no typical figure; once its mend is used up (`rerun`)
    or past the agent's timeout unanswered, Needs you, saying which."""
    _mending_run(repo, "mend", 60)
    card = _cards(repo)["013-draft-escapes"]
    assert card["column"] == "building" and card["needs"] == [], card["needs"]
    steps = card["progress"]["steps"]
    assert steps[0] == {"name": "build", "state": "current", "label": "mending builder"}
    assert [s["state"] for s in steps[1:]] == ["todo"] * (len(board.TRACK) - 1)
    assert card["progress"]["elapsed"] >= 60 and card["progress"]["typical"] is None
    assert card["next"].startswith("the factory is mending the builder: wait for it"), card["next"]
    _mending_run(repo, "rerun", 60)
    card = _cards(repo)["013-draft-escapes"]
    assert card["column"] == "needs-you" and card["progress"] is None
    assert card["needs"] == ["stopped: fix its cause and rerun"]
    _mending_run(repo, "mend", sdlc.run_records.AGENT_TIMEOUT + 60)
    card = _cards(repo)["013-draft-escapes"]
    assert card["column"] == "needs-you" and card["progress"] is None
    [need] = card["needs"]
    assert need.startswith("stopped: mending the builder since ") and need.endswith(
        "with no reply: rerun /sdlc-factory:build 013 if no session runs it"
    ), need


@pytest.mark.portable
def test_a_card_being_reasked_is_building_and_a_hand_stop_needs_you(repo) -> None:
    """264 R11: a `reask` stop whose fresh session runs is Building, mending, as a mend is; a
    `reask` stop with none says to rerun to ask afresh, and a `hand` stop to ship it by hand, each
    with its own `NEXT:`, never the old `rerun` words or a bare `read runs/stopped.md`."""
    _mending_run(repo, "reask", 60)
    card = _cards(repo)["013-draft-escapes"]
    assert card["column"] == "building" and card["needs"] == [], card["needs"]
    assert card["progress"]["steps"][0]["label"] == "mending builder"
    folder = _mending_run(repo, "reask", 60)
    (folder / factory.run_records.STEP).unlink()
    card = _cards(repo)["013-draft-escapes"]
    assert card["needs"] == ["stopped: rerun to ask an agent afresh"], card["needs"]
    assert card["next"] == factory.WAYS["reask"].format(id="013"), card["next"]
    _mending_run(repo, "hand", 60)
    card = _cards(repo)["013-draft-escapes"]
    assert card["column"] == "needs-you" and card["needs"] == ["stopped: ship it by hand"]
    assert card["next"] == factory.WAYS["hand"].format(id="013"), card["next"]
    assert "/sdlc-factory:build" not in card["next"]


def test_status_lists_a_change_being_mended_under_building(repo, monkeypatch, capsys) -> None:
    """233: `status` reads the mend as the board does: under Building, saying it is mending,
    while the mend runs, and under Needs you once it is left past the agent's timeout."""
    _mending_run(repo, "mend", 60)
    out, _ = _status(repo, monkeypatch, capsys)
    building = "\n".join(_sections(out).get("Building", []))
    assert "013" in building and "mending, " in building, out
    assert "→ the factory is mending the builder: wait for it" in building, building
    assert "013" not in "\n".join(_sections(out).get("Needs you", []))
    _mending_run(repo, "mend", sdlc.run_records.AGENT_TIMEOUT + 60)
    out, _ = _status(repo, monkeypatch, capsys)
    assert "013" in "\n".join(_sections(out)["Needs you"]), out
    assert "013" not in "\n".join(_sections(out).get("Building", []))


# ---------------------------------------------------------------- a decide after a mend (638)


def _decide_after(root: Path, after: str, role: str | None = None, built: int = 1) -> Path:
    """A run paused on a blocking decision at `decide`, after `after`, its `ROUND:` empty, as
    `verdicts --record` writes it, with the builder's round reports up to `built`."""
    folder = _run_at(root, None)
    for n in range(1, built + 1):
        _write(folder / "build" / f"round-{n}.md", "Built.\n\n## Evidence\n\n$ ./check.sh\n")
    out = {"next": "decide", "round": None, "limit": 3, "reviewers": FULL, "role": role}
    _write(folder / factory.run_records.STEP, factory.step_text(out, _stamp(60), after))
    return folder


@pytest.mark.portable
@pytest.mark.parametrize(
    ("role", "built", "at"),
    [(None, 1, "build"), ("builder", 2, "rework"), ("arbiter", 1, "arbitrate"),
     ("code", 1, "review"), ("approver", 2, "approve")],
)  # fmt: skip
def test_a_decide_after_a_mend_is_paused_where_the_mended_role_sits(repo, role, built, at) -> None:
    """638: a `decide` recorded after a `mend` keeps its track, paused at the step the mended role
    sits at, as a mend is placed (the builder's by its round), its round the builder's when
    `ROUND:` is empty; no role recorded is the builder's."""
    _decide_after(repo, "mend", role, built)
    progress = _cards(repo)["016-draft-tags"]["progress"]
    assert progress is not None, "a decide after a mend lost its track"
    states = {s["name"]: s["state"] for s in progress["steps"]}
    assert states[at] == "paused", states
    assert [s for s in states.values() if s != "todo"][-1] == "paused"
    assert progress["paused"] is True and progress["round"] == built
    assert progress["elapsed"] is None


@pytest.mark.portable
def test_a_decide_after_a_build_shows_as_before(repo) -> None:
    """638: a `decide` after any step `AT` places keeps that step's position, paused."""
    _decide_after(repo, "build")
    progress = _cards(repo)["016-draft-tags"]["progress"]
    assert [s["state"] for s in progress["steps"]] == ["paused", *["todo"] * 5]
    assert progress["round"] == 1


@pytest.mark.portable
def test_a_pause_after_a_mend_keeps_the_mended_role(tmp_path) -> None:
    """638: `_record_step()` writing a pause over a mend keeps the mend's `ROLE:`, so the board
    places it where that role sits; a pause after any other step records none."""
    path = tmp_path / factory.run_records.STEP
    out = {"next": "mend", "round": 1, "limit": 3, "reviewers": FULL, "role": "arbiter"}
    _write(path, factory.step_text(out, "2026-11-22T14:02:00Z"))
    factory._record_step(tmp_path, {"next": "decide", "round": None, "limit": 3})
    rec = sdlc.run_records.read_step(path.read_text(encoding="utf-8"))
    assert (rec["step"], rec["after"], rec["role"]) == ("decide", "mend", "arbiter")
    factory._record_step(tmp_path, {"next": "decide", "round": None, "limit": 3})
    rec = sdlc.run_records.read_step(path.read_text(encoding="utf-8"))
    assert (rec["after"], rec["role"]) == ("mend", "arbiter"), "a pause after the pause"
    _write(path, factory.step_text({**out, "next": "review", "role": None}, "2026-11-22T14:02:00Z"))
    factory._record_step(tmp_path, {"next": "decide", "round": None, "limit": 3})
    rec = sdlc.run_records.read_step(path.read_text(encoding="utf-8"))
    assert (rec["after"], rec["role"]) == ("review", None)


def _answer_session(root: Path, folder: Path, task: str, decided: str | None, ago: int) -> tuple:
    """A builder session `agent --task <task>` runs on `folder`'s change, `ago` seconds in: its
    busy lock held on a descriptor of the test's own and its session record beside it."""
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    token = "a1b2c3d4e5f6"
    lock = common / factory.run_records.BUSY_NAME.format(folder.name, token)
    fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
    assert factory._try_lock(fd)
    row = {"role": "builder", "task": task, "round": 1, "session": "s-1",
           "started": _stamp(ago), "decided": decided}  # fmt: skip
    record = common / factory.SESSION_NAME.format(folder.name, token)
    _write(record, json.dumps(row) + "\n")
    return fd, record


@pytest.mark.portable
@pytest.mark.parametrize(
    ("task", "decided", "label"), [("decided", "D12", "decided D12"), ("direct", None, "directed")]
)
def test_a_builder_acting_on_an_answer_is_current_on_the_card(repo, task, decided, label) -> None:
    """638: while a `decided` or `direct` builder runs (its session record, its busy lock held),
    the card shows the builder's step current, labelled for what it does, with its elapsed time,
    Building, its `next` saying the builder acts on the answer; with the lock free, the record is
    no session and the card reads as before, paused on the person."""
    folder = _decide_after(repo, "build")
    fd, record = _answer_session(repo, folder, task, decided, 90)
    try:
        card = _cards(repo)["016-draft-tags"]
        steps = card["progress"]["steps"]
        assert steps[0] == {"name": "build", "state": "current", "label": label}, steps
        assert [s["state"] for s in steps[1:]] == ["todo"] * 5
        assert card["progress"]["paused"] is False and card["progress"]["elapsed"] >= 90
        assert card["progress"]["round"] == 1
        assert card["column"] == "building" and card["needs"] == []
        said = f"your answer to {decided}" if decided else "your direction"
        assert card["next"] == f"the factory's builder is acting on {said}: wait for it"
    finally:
        factory._unlock(fd)
        os.close(fd)
    card = _cards(repo)["016-draft-tags"]
    assert card["progress"]["paused"] is True and card["progress"]["steps"][0]["state"] == "paused"
    assert not card["next"].startswith("the factory's builder is acting"), card["next"]
    record.unlink()


@pytest.mark.portable
def test_a_session_on_another_task_is_no_answer(repo) -> None:
    """638: a live session on any task but `decided` or `direct` (a review, a mend) leaves the
    card as its step record reads."""
    folder = _decide_after(repo, "build")
    fd, _ = _answer_session(repo, folder, "review", None, 90)
    try:
        progress = _cards(repo)["016-draft-tags"]["progress"]
        assert progress["paused"] is True and progress["steps"][0]["state"] == "paused"
    finally:
        factory._unlock(fd)
        os.close(fd)


def test_status_says_a_builder_is_acting_on_an_answer(repo, monkeypatch, capsys) -> None:
    """638: `status` reads the running answer as the board does: under Building, saying so."""
    folder = _decide_after(repo, "build")
    fd, _ = _answer_session(repo, folder, "decided", "D12", 90)
    try:
        out, _ = _status(repo, monkeypatch, capsys)
    finally:
        factory._unlock(fd)
        os.close(fd)
    building = "\n".join(_sections(out).get("Building", []))
    assert "016" in building and "answering, " in building, out
    assert "→ the factory's builder is acting on your answer to D12: wait for it" in building


@pytest.mark.portable
def test_the_session_record_names_are_the_factorys() -> None:
    """638: the session record's glob is `run_records`' alone, the factory's busy and session
    names built on the same `<change>.<token>`; the tasks read as answers are builder resumes."""
    assert not hasattr(factory, "SESSION_GLOB")
    name = factory.SESSION_NAME.format("016-draft-tags", "a1b2c3d4e5f6")
    assert Path(name).match(sdlc.run_records.SESSION_GLOB.format("016-draft-tags"))
    assert set(sdlc.run_records.ANSWERING_TASKS) <= set(factory.RESUMES)
    assert set(sdlc.run_records.ANSWERING_TASKS) <= set(factory.RESUMES)


# ---------------------------------------------------------------- a ship run by hand (245)


def _stamp(seconds_ago: float = 0) -> str:
    return datetime.fromtimestamp(time.time() - seconds_ago, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _ship_marker(root: Path, name: str, step: str, ago: float = 60, change: str | None = None):
    """The marker `/sdlc:ship`'s steps write with `--shipping`, as `sdlc.py` writes it."""
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    text = json.dumps({"change": change or name, "step": step, "since": _stamp(ago)})
    _write(common / sdlc.SHIP_MARKER.format(change=name), text)
    return common / sdlc.SHIP_MARKER.format(change=name)


# Each way a marker stops counting, and the stage the change is at.
STALE_MARKERS = {
    "missing": (lambda root: None, "test"),
    "not json": (lambda root: _write(_ship_marker(root, "030-draft-ship", "gate"), "{"), "test"),
    "another change": (
        lambda root: _ship_marker(root, "030-draft-ship", "gate", change="031-draft-other"),
        "test",
    ),
    "unknown step": (lambda root: _ship_marker(root, "030-draft-ship", "commit"), "test"),
    "shipped": (lambda root: _ship_marker(root, "030-draft-ship", "gate"), "shipped"),
    "dropped": (lambda root: _ship_marker(root, "030-draft-ship", "gate"), "dropped"),
    "stale": (
        lambda root: _ship_marker(root, "030-draft-ship", "gate", ago=sdlc.SHIP_STALE),
        "test",
    ),
    "ahead of now": (lambda root: _ship_marker(root, "030-draft-ship", "gate", ago=-600), "test"),
}


@pytest.mark.portable
@pytest.mark.parametrize("case", STALE_MARKERS)
def test_a_stale_or_finished_ship_marker_reads_as_none(repo, case) -> None:
    """245 R6: a marker counts only while it is the change's own, at a step ship writes, younger
    than `SHIP_STALE` and not dated ahead, on a change not yet shipped or dropped."""
    make, stage = STALE_MARKERS[case]
    make(repo)
    assert sdlc.shipping_of(repo, "030-draft-ship", stage, time.time()) is None
    _ship_marker(repo, "030-draft-ship", "review", ago=sdlc.SHIP_STALE - 60)
    found = sdlc.shipping_of(repo, "030-draft-ship", "test", time.time())
    assert found is not None and found["step"] == "review", "a live one reads"


@pytest.mark.portable
def test_a_ship_under_way_needs_nothing_but_its_question(repo) -> None:
    """245 R7: an escalated factory change with no ledger line needs the escalation read; while
    ship works on it, nothing; at ship's question, that question alone; a problem still first."""
    _escalated(repo, "030-draft-ship", "test")
    assert _cards(repo)["030-draft-ship"]["needs"] == ["read the escalation"]
    _ship_marker(repo, "030-draft-ship", "gate")
    assert _cards(repo)["030-draft-ship"]["needs"] == []
    _ship_marker(repo, "030-draft-ship", "asking")
    assert _cards(repo)["030-draft-ship"]["needs"] == ["answer ship's question"]
    card = _cards(repo)["030-draft-ship"]
    with_problem = sdlc.needs_of({**card, "problems": ["findings.md couldn't be read: conflict"]})
    assert with_problem == ["fix: findings.md couldn't be read: conflict", "answer ship's question"]
    for step in ("rebase", "gate", "review"):
        held = {"stage": "plan", "tier": 2, "spec_filled": True, "problems": [],
                "shipping": {"step": step, "since": _stamp()}}  # fmt: skip
        assert sdlc.needs_of(held) == [], step
        stop = {"stage": "test", "land_stop": {"after": "gate"}, "problems": [],
                "shipping": {"step": step, "since": _stamp()}}  # fmt: skip
        assert sdlc.needs_of(stop) == [], step


@pytest.mark.portable
def test_a_ship_under_way_sits_under_landing(repo, monkeypatch, capsys) -> None:
    """245 R8: a change ship works on sits under Landing, on the board and in `status`, and under
    Needs you only at ship's question; `status` says the step."""
    _escalated(repo, "030-draft-ship", "test")
    hand = _worktree(repo, "031-hand-ship", 1, "build", commit=["src/a.py"])
    _ship_marker(repo, "030-draft-ship", "review")
    _ship_marker(repo, hand.name, "rebase")
    cards = _cards(repo)
    assert cards["030-draft-ship"]["column"] == "landing"
    assert cards["030-draft-ship"]["shipping"]["step"] == "review"
    assert cards["031-hand-ship"]["column"] == "landing"
    out, _ = _status(repo, monkeypatch, capsys)
    placed = _placed(out)
    assert placed["030"] == placed["031"] == "Landing", placed
    line = next(ln for ln in out.splitlines() if "draft-ship" in ln)
    assert "· shipping: review" in line, line
    _ship_marker(repo, "030-draft-ship", "asking")
    assert _cards(repo)["030-draft-ship"]["column"] == "needs-you"
    out, _ = _status(repo, monkeypatch, capsys)
    assert _placed(out)["030"] == "Needs you"
    assert not _cards(repo)["030-draft-ship"]["answered"], "a ship under way answers nothing"


@needs_node
def test_the_page_says_shipping_only_from_the_marker() -> None:
    """245 R9: the card says `shipping: <step>` only from `c.shipping`, as text; Landing's
    subtitle names a ship under way, 455 R12 in four words."""
    got, who = _run_cards(
        '[input.map(card), COLUMNS.find((c) => c.key === "landing").who]',
        [{**CARD, "shipping": {"step": "preflight"}}, CARD],
    )
    said = [[_text(n) for n in _nodes(t) if n["attrs"].get("class") == "meta"] for t in got]
    assert said == [["shipping: preflight"], []], said
    assert who == "being shipped, or committed"


# ---------------------------------------------------------------- an autopilot run (245)

RUN_ID = "20261204T010000Z"


def _common(root: Path) -> Path:
    return Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))


def _autopilot_state(root: Path, **over) -> dict:
    """A run's state as `autopilot.py --begin` and its loop write it: two hours in, four changes
    it opened (one landed, one ready, one parked, one building), a wave, three calls."""
    tree = root / ".claude" / "worktrees"
    changes = {
        "040-ap-landed": {"place": "landed", "signals": [["sensitive", "scripts/a.py"]],
                          "pushed": True},
        "041-ap-ready": {"place": "ready"},
        "042-ap-parked": {"place": "building", "retry": "2999-01-01T00:00:00Z"},
        "043-ap-building": {"place": "building"},
    }  # fmt: skip
    for name, mine in changes.items():
        mine.update(name=name, worktree=str(tree / name), seed="2026-12-01-1", tier=1)
    state = {
        "id": RUN_ID, "started": _stamp(2 * 3600), "bounds": {"usd": 50.0, "hours": 6.0,
        "seeds": [], "themes": [], "level": 2},
        "config": {"debt": 40, "risk": 30, "parallel": 3,
                   "debt_weights": factory.autopilot.DEBT_WEIGHTS,
                   "risk_weights": {**factory.autopilot.RISK_WEIGHTS,
                                    **factory.autopilot.RISK_FACTORS}},
        "waves": [["2026-12-01-1"], ["2026-12-01-2"]], "plans": [], "seeds": {},
        "changes": changes,
        "calls": [{"kind": "default", "change": "041-ap-ready", "id": "D1"},
                  {"kind": "look", "change": "041-ap-ready", "id": "D2"},
                  {"kind": "intent", "change": "043-ap-building", "id": None}],
    }  # fmt: skip
    state.update(over)
    _write(_common(root) / factory.run_records.AUTOPILOT_STATE, json.dumps(state))
    return state


def _hold_autopilot(root: Path) -> int:
    fd = os.open(
        _common(root) / factory.run_records.AUTOPILOT_RUN_LOCK, os.O_RDWR | os.O_CREAT, 0o644
    )
    assert factory._try_lock(fd), "the lock was free"
    return fd


def _costs(folder: Path, usd: float) -> None:
    _write(folder / "runs" / "costs.jsonl",
           json.dumps({"session": "s-1", "role": "builder", "cost_usd": usd}) + "\n")  # fmt: skip


@pytest.mark.skipif(os.name == "nt", reason="the flock path; Windows unlocks its byte")
def test_the_boards_release_lets_go_with_the_descriptor_still_open(tmp_path) -> None:
    """317: `_release()` releases a flock itself, never leaving it to the descriptor's close: once
    it returns, another descriptor takes the lock without waiting."""
    path = tmp_path / "lock"
    held = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
    other = os.open(path, os.O_RDWR)
    try:
        assert sdlc._try_lock(held) and not sdlc._try_lock(other), "the lock wasn't taken"
        board._release(held)
        assert sdlc._try_lock(other), "the lock was kept past `_release()`"
    finally:
        os.close(other)
        os.close(held)


@pytest.mark.portable
def test_reading_autopilot_creates_nothing_and_holds_nothing(repo) -> None:
    """245 R11: with no state file the band is None and nothing is made; with one, the run lock
    is opened read-only, never created, and left free."""
    lock = _common(repo) / factory.run_records.AUTOPILOT_RUN_LOCK
    assert board.state(repo)["autopilot"] is None
    assert not (_common(repo) / factory.run_records.AUTOPILOT_STATE).exists()
    _autopilot_state(repo)
    board.state(repo)
    assert not lock.exists(), "the board created the run lock"
    _let_go(_hold_autopilot(repo))
    board.state(repo)
    fd = os.open(lock, os.O_RDWR)
    try:
        assert factory._try_lock(fd), "the board kept the run lock"
        factory._unlock(fd)
    finally:
        os.close(fd)


@pytest.mark.portable
def test_no_autopilot_state_no_lock_probe(repo, monkeypatch) -> None:
    """245 R11: the run lock is tried only when the state file exists, and once a read."""
    calls = []
    real = board._lock_held
    monkeypatch.setattr(
        board, "_lock_held", lambda home, name: calls.append(name) or real(home, name)
    )
    board.state(repo)
    assert calls == [], "the lock was tried with no state"
    _autopilot_state(repo)
    board.state(repo)
    assert calls == [factory.run_records.AUTOPILOT_RUN_LOCK], calls


@pytest.mark.portable
def test_a_running_autopilot_fills_the_band(repo) -> None:
    """245 R12: while another process holds the run lock, the band holds the run's id and start,
    its hours and dollars against their bounds, both budgets, the wave and the four counts, and
    the calls waiting for review."""
    state = _autopilot_state(repo)
    _costs(repo / ".sdlc" / "reports" / "autopilot" / RUN_ID, 1.25)
    _costs(repo / ".claude" / "worktrees" / "040-ap-landed" / ".sdlc" / "work" / "040-ap-landed",
           2.5)  # fmt: skip
    fd = _hold_autopilot(repo)
    try:
        band = board.state(repo)["autopilot"]
    finally:
        _let_go(fd)
    assert band["running"] is True
    assert (band["id"], band["started"]) == (RUN_ID, state["started"])
    assert band["hours"]["limit"] == 6.0 and 1.9 < band["hours"]["used"] < 2.1
    assert abs(band["hours"]["used"] + band["hours"]["left"] - 6.0) < 0.02
    assert band["usd"] == {"spent": 3.75, "limit": 50.0}
    assert band["debt"] == {"spent": 1 + 2 + 1, "limit": 40}
    assert band["risk"] == {"spent": 6.0, "limit": 30}
    assert band["wave"] == 2
    assert band["counts"] == {"opened": 4, "built": 2, "landed": 1, "parked": 1}
    assert band["calls"] == 3


@pytest.mark.portable
def test_an_ended_or_interrupted_run_says_so(repo) -> None:
    """245 R14: with the lock free, an ended run says when and why, and where its summary is, for
    `AUTOPILOT_ENDED_SHOWN` after it ended; one with no end is interrupted."""
    _autopilot_state(repo)
    assert board.state(repo)["autopilot"] == {"running": False, "interrupted": True}
    ended = {"at": _stamp(3600), "reason": "nothing left to take"}
    _autopilot_state(repo, ended=ended)
    assert board.state(repo)["autopilot"] == {
        "running": False, "ended": ended,
        "summary": f".sdlc/reports/autopilot/{RUN_ID}/summary.md",
    }  # fmt: skip
    _autopilot_state(repo, ended={**ended, "at": _stamp(board.AUTOPILOT_ENDED_SHOWN + 60)})
    assert board.state(repo)["autopilot"] is None


BAD_STATES = {
    "not json": "{",
    "not an object": "[]",
    "no id": json.dumps({"started": "2026-12-04T00:00:00Z"}),
    "bad started": None,
    "no bounds": None,
    "changes not a table": None,
    "bad end": None,
    "signals not pairs": None,
    "signals not a list": None,
    "no pushed weight": None,
    "no stacked weight": None,
}


@pytest.mark.portable
@pytest.mark.parametrize("case", BAD_STATES)
def test_an_unreadable_autopilot_state_is_the_bands_problem(repo, case) -> None:
    """245 R15: a state that won't parse, or lacks a field the band reads, is the band's problem,
    never a crash and never a card's."""
    path = _common(repo) / factory.run_records.AUTOPILOT_STATE
    good = _autopilot_state(repo)
    broken = {
        "bad started": {**good, "started": "yesterday"},
        "no bounds": {k: v for k, v in good.items() if k != "bounds"},
        "changes not a table": {**good, "changes": ["040-ap-landed"]},
        "bad end": {**good, "ended": "today"},
        # Round 1: what `change_risk()` reads, which would raise past a check that let it by.
        "signals not pairs": {**good, "changes": {**good["changes"], "040-ap-landed": {
            **good["changes"]["040-ap-landed"], "signals": [["sensitive"]]}}},
        "signals not a list": {**good, "changes": {**good["changes"], "040-ap-landed": {
            **good["changes"]["040-ap-landed"], "signals": "sensitive"}}},
        "no pushed weight": {**good, "config": {**good["config"], "risk_weights": {
            k: v for k, v in good["config"]["risk_weights"].items() if k != "pushed"}}},
        "no stacked weight": {**good, "config": {**good["config"], "risk_weights": {
            k: v for k, v in good["config"]["risk_weights"].items() if k != "stacked"}}},
    }  # fmt: skip
    _write(path, BAD_STATES[case] or json.dumps(broken[case]))
    before = {c["change"]: c["problems"] for c in board.state(repo)["changes"]}
    st = board.state(repo)
    assert set(st["autopilot"]) == {"problem"} and st["autopilot"]["problem"], st["autopilot"]
    assert {c["change"]: c["problems"] for c in st["changes"]} == before


@pytest.mark.portable
def test_a_figure_that_raises_is_the_bands_problem(repo, monkeypatch) -> None:
    """245 R15, round 1: while the run holds its lock, a figure that raises on a state the
    parser let by is the band's problem, never an error for the whole of `/state.json`."""
    _autopilot_state(repo)

    def boom(state):
        raise KeyError("pushed")

    monkeypatch.setattr(sdlc.run_records, "change_risk", boom)
    fd = _hold_autopilot(repo)
    try:
        band = board.state(repo)["autopilot"]
    finally:
        _let_go(fd)
    assert set(band) == {"problem"} and "pushed" in band["problem"], band


@pytest.mark.portable
def test_the_autopilot_route_serves_only_its_two_files(served) -> None:
    """245 R16: `/autopilot?file=` serves the run's `escalations.md` and `summary.md`, for the
    state's own id, and nothing else."""
    root, url, _ = served
    run = root / ".sdlc" / "reports" / "autopilot" / RUN_ID
    _write(run / "escalations.md", "# Escalations\n")
    _write(run / "summary.md", "# Autopilot run summary\n")
    _write(run / "brief.md", "a brief\n")
    assert _get(url + "/autopilot?file=summary")[0] == 404, "no state, nothing served"
    _autopilot_state(root)
    code, body, headers = _get(url + "/autopilot?file=escalations")
    assert code == 200 and body == b"# Escalations\n"
    assert headers["Content-Type"].startswith("text/plain")
    assert _get(url + "/autopilot?file=summary")[1] == b"# Autopilot run summary\n"
    for query in ("file=brief", "file=../summary", "file=", "", "file=summary.md"):
        assert _get(url + f"/autopilot?{query}")[0] == 404, query
    (run / "summary.md").unlink()
    assert _get(url + "/autopilot?file=summary")[0] == 404, "a missing file"
    _write(root / ".sdlc" / "reports" / "x" / "summary.md", "elsewhere\n")
    _autopilot_state(root, id="../x")
    assert _get(url + "/autopilot?file=summary")[0] == 404, "an id that leaves the folder"
    for method in ("POST", "PUT", "DELETE", "PATCH"):
        assert _get(url + "/autopilot?file=escalations", method)[0] == 405, method


@pytest.mark.portable
def test_the_band_shows_only_from_state_autopilot() -> None:
    """245 R17: the band starts hidden, and the red border is `body.autopilot`'s. What shows them
    is run under node in `test_the_border_shows_only_while_autopilot_runs`."""
    html = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    assert '<div id="autopilot" class="autopilot-band" hidden></div>' in html
    assert re.search(r"body\.autopilot \{[^}]*border[^}]*\}", html), "the border's rule"


@needs_node
def test_the_autopilot_band_is_built_from_its_state() -> None:
    """245 R17: `autopilotBand()` builds the band from `st.autopilot` alone, as text: none with no
    run; a running one's figures and a link to its calls; an ended one's reason and a link to its
    summary; an interrupted one, and a state that won't read, each in a line."""
    running = {"running": True, "id": RUN_ID, "hours": {"used": 2.5, "limit": 6.0, "left": 3.5},
               "usd": {"spent": 1.5, "limit": 50.0}, "debt": {"spent": 3, "limit": 40},
               "risk": {"spent": 0, "limit": 30}, "wave": 2, "calls": 3,
               "counts": {"opened": 4, "built": 2, "landed": 1, "parked": 1}}  # fmt: skip
    states = [None, running,
              {"running": False, "ended": {"at": "t", "reason": "budget spent"},
               "summary": ".sdlc/reports/autopilot/summary.md"},
              {"running": False, "interrupted": True},
              {"problem": "its state won't read"}]  # fmt: skip
    got = _run_cards("input.map(autopilotBand)", states)
    assert got[0] is None
    links = [[(a["attrs"]["href"], _text(a)) for a in _nodes(t, "a")] for t in got[1:]]
    assert links == [[("/autopilot?file=escalations", "3 calls to review")],
                     [("/autopilot?file=summary", ".sdlc/reports/autopilot/summary.md")],
                     [], []], links  # fmt: skip
    said = [_text(t) for t in got[1:]]
    assert said[0].startswith(f"autopilot running unattendedrun {RUN_ID}2.5h used, 3.5h left")
    assert "opened 4 · built 2 · landed 1 · parked 1" in said[0], said[0]
    assert said[1].startswith("autopilot endedt: budget spent"), said[1]
    assert said[2] == "autopilot stoppedits loop ended with no summary: interrupted"
    assert (got[4]["attrs"]["class"], said[3]) == (
        "autopilot-band quiet", "autopilot: its state won't read"
    )  # fmt: skip


@needs_node
def test_the_border_shows_only_while_autopilot_runs() -> None:
    """245 R17: the red border and the band come from `st.autopilot` alone: no run, neither; a
    run under way, both; an ended one, its band without the border; and none again."""
    running = {"running": True, "id": RUN_ID, "hours": {"used": 2.5, "limit": 6.0, "left": 3.5},
               "usd": {"spent": 1.5, "limit": 50.0}, "debt": {"spent": 3, "limit": 40},
               "risk": {"spent": 0, "limit": 30}, "wave": 2, "calls": 0,
               "counts": {"opened": 4, "built": 2, "landed": 1, "parked": 1}}  # fmt: skip
    drive = """
      return input.map((autopilot) => {
        render({ ...autopilot.st, autopilot: autopilot.a });
        const band = $("autopilot");
        return [document.body.classList.contains("autopilot"), band.hidden, band.className,
                band.textContent.slice(0, 17)];
      });
    """
    ways = [None, running, {"running": False, "interrupted": True}, None]
    got = _run_page(drive, [{"st": _state(), "a": a} for a in ways])
    none = [False, True, "autopilot-band", ""]
    assert (got[0], got[3]) == (none, none), got
    assert got[1] == [True, False, "autopilot-band", "autopilot running"], got[1]
    assert (got[2][0], got[2][1], got[2][3]) == (False, False, "autopilot stopped"), got[2]


@pytest.mark.portable
def test_a_card_autopilot_opened_carries_its_mark(repo) -> None:
    """245 R18: a card carries `opened_by` from its intent; the page marks it only when it is
    autopilot's, as text."""
    folder = _worktree(repo, "044-ap-opened", 1, "build")
    intent = folder / "intent.md"
    intent.write_text(
        intent.read_text(encoding="utf-8").replace("idea:\n", "idea:\nopened_by: autopilot\n"),
        encoding="utf-8", newline="\n",
    )  # fmt: skip
    cards = _cards(repo)
    assert cards["044-ap-opened"]["opened_by"] == "autopilot"
    assert cards["001-reopen-drafts"]["opened_by"] is None


def test_a_direct_step_sits_at_rework(repo) -> None:
    """273 R12: a run sending the person's direction to its builder keeps its track, at the
    rework's position, labelled `directed`."""
    _run_at(repo, "direct")
    card = _cards(repo)["016-draft-tags"]
    assert card["column"] == "building", card
    steps = card["progress"]["steps"]
    at = board.TRACK.index("rework")
    assert steps[at] == {"name": "rework", "state": "current", "label": "directed"}, steps
    assert [s["state"] for s in steps[:at]] == ["done"] * at


# ------------------------------------------------------------ the register and seed drafts (287)

# A register as `status` ranks it: a high-priority bug and a plain idea under `drafts`, an idea
# waiting on that one under `docs`, and a nit in each theme.
REGISTER = """\
# Ideas

Seeds, not a backlog.

## [2026-11-01-1] [idea] Reopen drafts

Why it's worth doing.
Theme: drafts

## [2026-11-02-1] [bug] Drafts lose their title

Why it's worth fixing.
Severity: high
Priority: high
Theme: drafts
Issue: #12

## [2026-11-03-1] [idea] Document reopening

Why it's worth doing.
Theme: docs
After: "Reopen drafts"

## [2026-11-04-1] [nit] A small thing in drafts

Theme: drafts
Paths: `scripts/drafts.py`
Cost: S
Value: low
Raised by: 001-reopen-drafts (correctness)

## [2026-11-05-1] [nit] A small thing in docs

Theme: docs
Paths: `docs/drafts.md`
Cost: M
Value: low
Raised by: 001-reopen-drafts (docs)
"""


def _register(root: Path) -> None:
    _write(root / ".sdlc" / "work" / "inbox.md", REGISTER)


def _status_next(root: Path) -> dict:
    a = sdlc.analyze(root)
    cfg = sdlc.load_config(root)[0]
    return sdlc.next_up(root, cfg, a["holding"], date.fromisoformat(a["today"]))


@pytest.mark.portable
def test_the_register_is_status_s_ranking(repo, monkeypatch) -> None:
    """287 R1, R3, 675 R6: the board's register is `next_up()`'s, as `status` calls it: its count
    `not_started`, every open entry nothing holds, a waiting one included, its groups `all` in
    order, its next the first item; a waiting seed shows only under its theme's `waiting`, with
    what it waits on."""
    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
    _register(repo)
    reg = board.state(repo)["register"]
    found = _status_next(repo)
    total = sum(sum(t["counts"].values()) for t in found["themes"])
    assert reg["count"] == found["not_started"] == 5 and total == 5, (reg["count"], total)
    # 450 R3: the same groups, but for each nit row's `group`, which `status` counts as ready.
    nits_ready = [
        {**g, "items": [{**r, "group": "ready"} if r["kind"] == "nit" else r for r in g["items"]]}
        for g in found["all"]
    ]
    assert reg["groups"] == nits_ready and [g["theme"] for g in reg["groups"]][:2] == [
        "drafts", "docs"
    ]  # fmt: skip
    assert reg["next"] == found["items"][0] and reg["next"]["id"] == "2026-11-02-1"
    rows = [r["id"] for g in reg["groups"] for r in g["items"]]
    held = [(g["theme"], w) for g in reg["groups"] for w in g["waiting"]]
    assert "2026-11-03-1" not in rows
    assert [(t, w["id"], w["after"]) for t, w in held] == [
        ("docs", "2026-11-03-1", ["Reopen drafts"])
    ]
    assert "command" not in held[0][1]
    assert len(rows) + len(held) == total, "the drawer still lists every open entry"
    json.dumps(reg)


@pytest.mark.portable
def _holding_draft(root: Path, *ids: str) -> None:
    """A seed draft folder led by `ids[0]`, holding `ids`, as `factory.py seed` writes one, its
    ids the register lacks added to it, as a draft's seeds are open entries until they go (846)."""
    _write(root / ".sdlc" / "reports" / "seeds" / ids[0] / "entry.md",
           "".join(f"## [{i}] [idea] Seed {i}\n\nIts text.\n\n" for i in ids))  # fmt: skip
    _in_register(root, ids)


def _in_register(root: Path, ids) -> None:
    """Each of `ids` the main checkout's register lacks, added to it as an idea entry."""
    path = root / ".sdlc" / "work" / "inbox.md"
    text = path.read_text(encoding="utf-8") if path.is_file() else "# Ideas\n"
    missing = [i for i in ids if f"## [{i}]" not in text]
    text += "".join(f"\n## [{i}] [idea] Seed {i}\n\nIts text.\n" for i in missing)
    _write(path, text)


@pytest.mark.portable
@pytest.mark.parametrize("on", [True, False])
def test_next_up_skips_a_seed_another_draft_holds(repo, monkeypatch, on) -> None:
    """667: the box names the first row no other lead's draft holds, in `next_up()`'s order,
    while `status` still lists the held row first; the drawer's groups are untouched."""
    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (on, None))
    _register(repo)
    _holding_draft(repo, "2026-11-09-1", "2026-11-02-1")
    reg = board.state(repo)["register"]
    items = _status_next(repo)["items"]
    assert items[0]["id"] == "2026-11-02-1", "status still lists the held row first"
    assert items[0]["command"] == "held by seed 2026-11-09-1's draft", items[0]
    assert reg["next"] == items[1] and reg["next"]["id"] != "2026-11-02-1", reg["next"]
    assert "2026-11-02-1" in [r["id"] for g in reg["groups"] for r in g["items"]]


@pytest.mark.portable
def test_next_up_is_none_when_every_ready_row_is_held(repo, monkeypatch) -> None:
    """667: a register whose only ready row another lead's draft holds names nothing next; the
    lead, an open entry (846), waits on its `After:` line."""
    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, None))
    _write(
        repo / ".sdlc" / "work" / "inbox.md",
        "# Ideas\n\n## [2026-11-01-1] [idea] Reopen drafts\n\nWhy it's worth doing.\n"
        '\n## [2026-11-09-1] [idea] Seed 2026-11-09-1\n\nAfter: "Reopen drafts"\n',
    )
    _holding_draft(repo, "2026-11-09-1", "2026-11-01-1")
    reg = board.state(repo)["register"]
    assert [i["id"] for i in _status_next(repo)["items"]] == ["2026-11-01-1"]
    assert reg["next"] is None, reg["next"]


@pytest.mark.portable
def test_next_up_keeps_a_drafts_own_lead(repo, monkeypatch) -> None:
    """667: a draft's lead stays eligible: its command builds every id the draft holds."""
    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, None))
    _register(repo)
    _holding_draft(repo, "2026-11-02-1", "2026-11-01-1")
    nxt = board.state(repo)["register"]["next"]
    assert nxt is not None and nxt["id"] == "2026-11-02-1", nxt
    assert nxt["command"] == "/sdlc-factory:build 2026-11-02-1 2026-11-01-1", nxt


@pytest.mark.portable
def test_the_register_leaves_out_a_shipped_changes_seed(repo, monkeypatch) -> None:
    """541: a seed a shipped change names is held until its close: out of the board's count and
    its groups, as `status` leaves it out."""
    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
    _register(repo)
    before = board.state(repo)["register"]
    assert before["next"]["id"] == "2026-11-02-1"
    _write(
        repo / ".sdlc" / "work" / "009-title" / "intent.md",
        "---\nid: 009\nslug: title\ntier: 1\nstage: shipped\ncreated: 2026-11-04\n"
        "updated: 2026-11-04\nidea: 2026-11-02-1\n---\n\n# 009 — title\n",
    )
    reg = board.state(repo)["register"]
    assert reg["count"] == before["count"] - 1, (reg["count"], before["count"])
    assert "2026-11-02-1" not in [r["id"] for g in reg["groups"] for r in g["items"]]
    assert reg["count"] == _status_next(repo)["not_started"]


@pytest.mark.portable
def test_a_waiting_seed_counts_while_the_rest_are_held(repo, monkeypatch) -> None:
    """675 R6: the register as it stood on 2026-12-29: B waits on A, a draft holds A, and an open
    change or a draft holds every other entry, so the count is 1, B the one row nothing holds."""
    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, None))
    _write(repo / ".sdlc" / "work" / "inbox.md", "# Ideas\n\n"
           "## [2026-12-29-1] [idea] Reopen drafts\n\nWhy.\nTheme: drafts\n\n"
           "## [2026-12-29-2] [idea] Share drafts\n\nWhy.\nTheme: drafts\n"
           'After: "Reopen drafts"\n\n'
           "## [2026-12-29-3] [idea] Sync drafts\n\nWhy.\nTheme: drafts\n\n"
           "## [2026-12-29-4] [bug] Saving twice\n\nWhy.\nSeverity: high\n\n"
           "## [2026-12-29-5] [nit] A small thing in drafts\n\nTheme: drafts\n"
           "Paths: `scripts/drafts.py`\nCost: S\nValue: low\n"
           "Raised by: 001-reopen-drafts (correctness)\n")  # fmt: skip
    _holding_draft(repo, "2026-12-29-1")
    _holding_draft(repo, "2026-12-29-4")
    _write(
        repo / ".sdlc" / "work" / "009-sync" / "intent.md",
        "---\nid: 009\nslug: sync\ntier: 1\nstage: build\ncreated: 2026-12-29\n"
        "updated: 2026-12-29\nidea: 2026-12-29-3\n---\n\n# 009 — sync\n\n## Approach\n\n"
        "Nits taken in: 2026-12-29-5.\n",
    )
    reg = board.state(repo)["register"]
    assert reg["count"] == 1, reg["count"]
    rows = [r for g in reg["groups"] for r in [*g["items"], *g["waiting"], *g["held"]]]
    assert [r["id"] for r in rows if r["taken_by"] is None] == ["2026-12-29-2"], rows
    assert len(rows) == 5, rows


def test_the_board_reads_the_register_cache(tmp_path, monkeypatch) -> None:
    """558 R10: with the register on GitHub issues, the board shows the copy `status` keeps in
    `sdlc-register.json`, however old, and never asks GitHub; with no copy, no entry."""
    root = tmp_path / "issues"
    _write(root / ".sdlc" / "config.toml",
           '[archive]\ntarget = "github"\n[register]\nbackend = "issues"\n')  # fmt: skip
    _git(root.parent, "init", "-q", "-b", "main", str(root))
    _git(root, "add", "-A")
    _git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "init")
    _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
    asked = tmp_path / "asked"
    _write(tmp_path / "bin" / "gh", f"#!/bin/sh\necho \"$@\" >> '{asked}'\nexit 1\n")
    (tmp_path / "bin" / "gh").chmod(0o755)
    monkeypatch.setenv("PATH", f"{tmp_path / 'bin'}{os.pathsep}{os.environ['PATH']}")
    assert board.state(root)["register"]["count"] == 0
    assert not asked.exists(), asked.read_text()
    entry = "## [2026-12-01-1] [idea] Reopen drafts\nTheme: drafts\n\nReopen a closed draft.\n"
    held = [{
        "number": 1, "url": "https://github.com/o/r/issues/1", "state": "OPEN",
        "title": "Reopen drafts", "body": "<!-- sdlc:seed:2026-12-01-1 -->\n",
        "labels": ["sdlc:idea", "theme:drafts"],
        "comments": [{"id": 7, "url": "https://github.com/o/r/issues/1#issuecomment-7",
                      "author": "me", "association": "OWNER", "created": "2026-12-01T00:00:00Z",
                      "body": f"<!-- sdlc:entry:2026-12-01-1 -->\n{entry}"}],
    }]  # fmt: skip
    cache = root / ".git" / sdlc.register_github.REGISTER_CACHE
    old = "2026-01-01T00:00:00+00:00"
    cache.write_text(json.dumps({"checked": old, "why": "offline", "tried": old, "holders": held}))
    reg = board.state(root)["register"]
    assert reg["next"]["id"] == "2026-12-01-1" and reg["count"] == 1, reg
    assert not asked.exists(), asked.read_text()
    assert json.loads(cache.read_text())["holders"] == held, "the board writes nothing"
    # Only the board's reading is held to the copy: a reader after it, as stale, asks GitHub.
    sdlc.inbox_entries(root)
    assert asked.exists(), "the board's copy-only reading outlived it"


@pytest.mark.portable
def test_a_register_that_wont_read_is_a_problem_not_a_failure(repo, monkeypatch) -> None:
    """287: `next_up()` raising is the register's `problem`; the rest of the state still comes."""

    def broken(*_a, **_k):
        raise ValueError("bad register")

    monkeypatch.setattr(sdlc, "next_up", broken)
    st = board.state(repo)
    assert st["register"] == {"problem": "the register couldn't be read: bad register"}
    assert len(st["changes"]) == 4


SEED_DRAFT = """\
---
id: NNN
slug: draft-folders
tier: {tier}
stage: intent
---

{heading}

## Problem

Written.
"""


def _seed_folder(
    root: Path, lead: str, tier: str | None = None, heading: str = "# NNN — Folders for drafts",
    more: tuple[str, ...] = (),
) -> Path:  # fmt: skip
    """A seed group's private folder as `factory.py seed` leaves it: `entry.md` holding the lead's
    entry and `more`'s, and, with a `tier`, the supervisor's draft `intent.md`."""
    folder = root / ".sdlc" / "reports" / "seeds" / lead
    _write(folder / "entry.md", "\n".join(
        f"## [{i}] [idea] Draft folders {n}\n\nWhy it's worth doing.\n"
        for n, i in enumerate((lead, *more))
    ))  # fmt: skip
    if tier is not None:
        _write(folder / "intent.md", SEED_DRAFT.format(tier=tier, heading=heading))
    _in_register(root, (lead, *more))
    return folder


def _drafts(root: Path) -> dict[str, dict]:
    return {d["seed"]: d for d in board.state(root)["seed_drafts"]}


@pytest.mark.portable
def test_a_seed_folder_shows_a_card_until_it_opens(served) -> None:
    """287 R4, R6: a seed folder with `entry.md` is a card in `/state.json`, named by its lead and
    titled by its draft's heading, else its lead entry's; a folder without `entry.md`, or one
    `open-seed` has opened, shows nothing, and none shows once the folder is gone."""
    root, url, _ = served
    folder = _seed_folder(root, "2026-11-06-1", "1", more=("2026-11-07-1",))
    _seed_folder(root, "2026-11-08-1", "1", heading="# A draft with no NNN heading")
    (root / ".sdlc" / "reports" / "seeds" / "2026-11-09-1").mkdir()

    def cards() -> dict[str, dict]:
        st = json.loads(_get(url + "/state.json")[1])
        return {d["seed"]: d for d in st["seed_drafts"]}

    got = cards()
    assert sorted(got) == ["2026-11-06-1", "2026-11-08-1"]
    assert got["2026-11-06-1"] == {
        "seed": "2026-11-06-1", "ids": ["2026-11-06-1", "2026-11-07-1"],
        "title": "Folders for drafts", "tier": "1", "state": "waits", "since": None,
        "problems": [], "gone": [], "holds": ["2026-11-06-1", "2026-11-07-1"],
    }  # fmt: skip
    assert got["2026-11-08-1"]["title"] == "Draft folders 0", "the lead entry's title"
    _write(folder / "opened", "042-draft-folders\n")
    assert "2026-11-06-1" not in cards()
    shutil.rmtree(folder)
    assert "2026-11-06-1" not in cards() and "2026-11-08-1" in cards()


@pytest.mark.portable
def test_filed_notes_are_no_seed_card(repo) -> None:
    """545 R13: the notes filed with a seed, in `.sdlc/reports/notes/`, beside the seed folders and
    never among them, give the board no card and change none it shows."""
    records = sdlc.run_records
    _seed_folder(repo, "2026-11-06-1", "1")
    before = records.seed_drafts(repo, 0.0), _drafts(repo)
    assert list(before[1]) == ["2026-11-06-1"]
    for ident in ("2026-11-06-1", "2026-11-07-1"):
        _write(repo / records.FILED_NOTES / f"{ident}.md", f"# {ident}\n\n## [{ident}] [idea] x\n")
    # A folder that looks like a draft, were the notes read as the seeds are.
    _write(repo / records.FILED_NOTES / "2026-11-08-1" / "entry.md", "## [2026-11-08-1] [idea] x\n")
    assert (records.seed_drafts(repo, 0.0), _drafts(repo)) == before


@pytest.mark.portable
def test_a_seed_card_says_whether_its_spec_writer_runs_or_its_draft_waits(repo) -> None:
    """287 R5, R6: a card's state is `intent` with no draft, `specifying` while the newest
    spec-writer session has no costs row and is younger than AGENT_TIMEOUT (`since` its sessions
    file's mtime), `waits` for a Tier 1's draft or a Tier 2's spec draft, else `undrafted`; a file
    that won't read is a problem line, never a failure."""
    records = sdlc.run_records
    _seed_folder(repo, "2026-11-10-1")
    running = _seed_folder(repo, "2026-11-11-1", "2")
    _write(running / "runs" / "spec-writer.sessions", "s-1\n")
    drafted = _seed_folder(repo, "2026-11-12-1", "2")
    _write(drafted / "runs" / "spec-writer.sessions", "s-1\n")
    _write(drafted / "runs" / "costs.jsonl", '{"session": "s-1", "usd": 1.0}\n')
    _write(drafted / "runs" / "spec-draft.md", "# spec\n")
    _seed_folder(repo, "2026-11-13-1", "2")
    stale = _seed_folder(repo, "2026-11-14-1", "2")
    _write(stale / "runs" / "spec-writer.sessions", "s-1\n")
    old = time.time() - records.AGENT_TIMEOUT - 60
    os.utime(stale / "runs" / "spec-writer.sessions", (old, old))
    broken = _seed_folder(repo, "2026-11-15-1", "2")
    (broken / "intent.md").write_bytes(b"---\ntier: 2\n---\n\n# NNN \xff\xfe\n")

    got = _drafts(repo)
    assert {k: v["state"] for k, v in got.items()} == {
        "2026-11-10-1": "intent", "2026-11-11-1": "specifying", "2026-11-12-1": "waits",
        "2026-11-13-1": "undrafted", "2026-11-14-1": "undrafted", "2026-11-15-1": "undrafted",
    }  # fmt: skip
    mtime = (running / "runs" / "spec-writer.sessions").stat().st_mtime
    assert got["2026-11-11-1"]["since"] == mtime
    assert all(got[k]["since"] is None for k in got if k != "2026-11-11-1")
    assert got["2026-11-10-1"]["tier"] is None and got["2026-11-12-1"]["tier"] == "2"
    assert got["2026-11-10-1"]["title"] == "Draft folders 0"
    assert got["2026-11-15-1"]["title"] == "Draft folders 0"
    assert len(got["2026-11-15-1"]["problems"]) == 1
    assert got["2026-11-15-1"]["problems"][0].startswith("intent.md couldn't be read")
    assert all(not got[k]["problems"] for k in got if k != "2026-11-15-1")


@pytest.mark.portable
def test_the_seeds_view_and_seed_cards_are_built_from_the_state() -> None:
    """287 R9: the header's count is a button, and a seed card has its look. The view and a seed
    card are run under node in `test_the_seeds_view_and_a_seed_card_are_built_from_their_fields`,
    and where the page puts them in `test_the_count_opens_the_seeds_view_and_drafts_lead_designing`.
    """
    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    css, _ = _page_parts()
    header = page[page.index("<header>") : page.index("</header>")]
    assert re.search(r'<button[^>]*id="seeds"[^>]*type="button"', header), "the count's button"
    assert ".card.seed" in css


@needs_node
def test_the_count_opens_the_seeds_view_and_drafts_lead_designing() -> None:
    """287 R9: seed cards come from `seed_drafts` into Designing, before its changes and in its
    count, each timed from its `since`; the header's count opens the register's view in the drawer,
    from the left, with no file list and no Raw toggle, and closing it returns to the button."""
    draft = {"seed": "2026-11-02-1", "ids": ["2026-11-02-1"], "tier": 2, "title": "Drafts",
             "state": "specifying", "since": READ_AT - 75, "problems": []}  # fmt: skip
    st = _state(_card("008", "designing"), seed_drafts=[draft], register=_reg())
    drive = """
      render(input);
      const button = copyOf($("seeds"));
      $("seeds").click();
      const opened = {
        shown: !$("drawer").hidden && !$("scrim").hidden,
        left: $("drawer").classList.contains("left"),
        files: $("d-files").hidden, raw: $("d-raw").hidden, title: $("d-title").textContent,
        at: document.activeElement.id, view: copyOf($("d-doc")),
      };
      $("d-close").click();
      return [$("col-designing"), button, opened, $("drawer").hidden, document.activeElement.id];
    """
    designing, button, opened, *after = _run_page(drive, st)
    assert _text(_classed(designing, "count")) == "2"
    [seed, change] = _classed(designing, "cards")[0]["kids"]
    assert seed["attrs"]["data-seed"] == "2026-11-02-1" and "1m so far" in _text(seed), seed
    assert _shown_cards(change) == ["008-change"]
    assert _text(button) == "Seeds1" and button["attrs"]["aria-label"] == "1 seed not started"
    assert "hidden" not in button["attrs"]
    view = opened.pop("view")
    assert opened == {"shown": True, "left": True, "files": True, "raw": True,
                      "title": "The register", "at": "d-close"}, opened  # fmt: skip
    assert _classed(view, "seeds-view") and "Drafts lose their title" in _text(view)
    assert after == [True, "seeds"], after


@needs_node
def test_the_seeds_view_and_a_seed_card_are_built_from_their_fields() -> None:
    """287 R9: `seedsView()` reads the register's groups, each group's command and waiting seeds
    and its next, marking the next's row in its text and for assistive tech; a row says each
    fact it has; a register that won't read is one line; `seedCard()` names the seed's ids, its
    tier and its state, with the time a spec-writer has run."""
    known = {**SEED_ROWS[2], "priority": 2, "issues": [12], "after": ["Name the draft helper"]}
    reg = {"groups": [{"theme": "drafts", "items": [SEED_ROWS[0], known],
                       "command": "/sdlc:intent pay down the [drafts] nits",
                       "waiting": [WAITING_ROW]}], "next": SEED_ROWS[0]}  # fmt: skip
    draft = {"seed": "2026-11-02-1", "ids": ["2026-11-02-1", "2026-11-05-1"], "tier": 2,
             "title": "Drafts lose their title", "state": "specifying", "elapsed": 75,
             "problems": []}  # fmt: skip
    view, problem, seed = _run_cards(
        "[(seedFilter = 'all', seedsView(input.reg)), "
        "seedsView({ problem: 'the register won\\'t read' }), "
        "seedCard(input.draft)]",
        {"reg": reg, "draft": draft},
    )
    rows = [n for n in _nodes(view, "li") if "seed-row" in n["attrs"].get("class", "")]
    marked = [(r["attrs"]["class"], r["attrs"].get("aria-current"), _text(r)[:6]) for r in rows]
    assert marked == [("seed-row next-up", "true", "next: "), ("seed-row", None, "idea 2"),
                      ("seed-row", None, "bug · ")], marked  # fmt: skip
    facts = [_text(s) for s in _nodes(rows[1], "span") if not s["attrs"]]
    assert facts == ["priority 2", "5d old", "Issue: #12", 'After: "Name the draft helper"']
    said = _text(view)
    assert "as one change: /sdlc:intent pay down the [drafts] nits" in said, said
    assert "Document it" in said, "the group's waiting seeds, in the group (675 R8)"
    assert "Next up, as status ranks it: 2026-11-02-1 Drafts lose their title" in said
    assert [(n["attrs"]["class"], _text(n)) for n in problem] == [
        ("reg-problem", "the register won't read")
    ]  # fmt: skip
    assert seed["attrs"] == {"class": "card seed", "data-seed": "2026-11-02-1"}
    assert _text(seed) == (
        "2026-11-02-1, 2026-11-05-1seedT2Drafts lose their titlethe spec-writer is running · "
        "1m so far"
    ), _text(seed)


# ---------------------------------------------------------------- 291 R13: a held card


@pytest.mark.portable
def test_a_held_card_names_its_wait_then_the_build(repo) -> None:
    """291 R13: a held card carries `waits_on` and `held`, names its wait then the build while
    the change it waits on is open, the build alone once it has closed, and keeps its column."""
    _worktree(repo, "288-open-one", 1, "build")
    for name, tier, stage in (("008-held-drafts", 1, "plan"), ("009-held-specs", 2, "design")):
        tree = _worktree(repo, name, tier, stage).parents[2]
        folder = _change(tree, name, tier, stage, name.split("-", 1)[1], "[288]")
        _write(folder / "runs" / "held.md", "HELD: 288\nSINCE: 2026-12-07T05:00:00Z\n")
    _change(repo, "010-not-held", 1, "plan", "Not held", "[288]")
    cards = _cards(repo)
    held, design, plain = cards["008-held-drafts"], cards["009-held-specs"], cards["010-not-held"]
    assert (held["waits_on"], held["held"], held["column"]) == (["288"], ["288"], "planned")
    assert held["next"] == "waits on 288 to land, then /sdlc-factory:build 008"
    assert design["column"] == "designing", design["column"]
    assert design["next"] == "waits on 288 to land, then /sdlc-factory:build 009"
    assert plain["waits_on"] == ["288"] and plain["next"] == "plan mode, then build it"

    _git(
        repo, "worktree", "remove", "--force", str(repo / ".claude" / "worktrees" / "288-open-one")
    )
    _git(repo, "commit", "-q", "--allow-empty", "-m", "Close 288-open-one")
    held = _cards(repo)["008-held-drafts"]
    assert held["waits_on"] == [] and held["next"] == "/sdlc-factory:build 008"
    assert held["column"] == "planned"


def test_an_approving_hold_names_its_run_on_status_and_the_board(repo, monkeypatch, capsys) -> None:
    """303 R9: an approving `runs/held.md` on disk reaches both `status` and the board's card as
    `held_approves`, and the next step names the approved run; once released, neither does."""
    record = repo / ".sdlc" / "work" / "002-draft-history" / "runs" / "held.md"
    _write(record, f"HELD: 1\nSINCE: 2026-12-07T05:00:00Z\nAPPROVES: build\nRUN: {'a' * 64}\n")
    out, a = _status(repo, monkeypatch, capsys)
    rec = next(r for r in a["open"] if r["dir"].endswith("002-draft-history"))
    assert rec["held_approves"] == "build", rec
    assert "then builds on its approved run" in out, out
    card = _cards(repo)["002-draft-history"]
    assert card["held_approves"] == "build", card
    assert "then builds on its approved run" in card["next"], card["next"]

    _write(record, record.read_text(encoding="utf-8") + "RELEASED: 2026-12-08T05:00:00Z\n")
    out, a = _status(repo, monkeypatch, capsys)
    rec = next(r for r in a["open"] if r["dir"].endswith("002-draft-history"))
    assert rec["held_approves"] is None and "approved run" not in out, rec
    card = _cards(repo)["002-draft-history"]
    assert card["held_approves"] is None and "approved run" not in card["next"], card


@pytest.mark.portable
def test_the_board_shows_the_gate_queue(repo) -> None:
    """309 R16: `/state.json`'s `gate_queue` is the queue `status` lists, in order, `[]` for
    none; the board makes and removes no ticket, a dead one included. The page's `gateQueue()`
    draws it, run under node in `test_the_strip_draws_its_meter_legend_and_queue`."""
    assert board.state(repo)["gate_queue"] == []
    common = _common(repo)
    dead = [
        common / name.format("1-dead")
        for name in (factory.run_records.TICKET_NAME, factory.run_records.TICKET_LOCK)
    ]
    dead[0].write_text(json.dumps({"change": "009-gone", "level": "land", "dependents": 0,
                                   "pid": 1, "since": 1.0}), encoding="utf-8")  # fmt: skip
    dead[1].write_text("", encoding="utf-8")
    tickets = [factory.machine_pool._take_ticket(common, "001-reopen-drafts", "normal", 1),
               factory.machine_pool._take_ticket(common, "002-draft-history", "land",
                                                 0)]  # fmt: skip
    try:
        before = sorted(p.name for p in common.glob("sdlc-factory-gate-*"))
        queue = board.state(repo)["gate_queue"]
        assert [(q["change"], q["level"], q["dependents"]) for q in queue] == [
            ("002-draft-history", "land", 0),
            ("001-reopen-drafts", "normal", 1),
        ], queue
        shown = [(q["change"], q["level"]) for q in sdlc.gate_queue(repo)]
        assert [(q["change"], q["level"]) for q in queue] == shown, "the list status shows"
        assert sorted(p.name for p in common.glob("sdlc-factory-gate-*")) == before
    finally:
        for token, fd in tickets:
            factory.machine_pool._drop_ticket(common, token, fd)


@pytest.mark.portable
def test_the_board_strip_names_each_kind(repo) -> None:
    """355 R15: `/state.json`'s `gate_queue` carries each waiting step's `kind` and `weight`; the
    page's `gateQueue()` draws both, run under node in
    `test_the_strip_draws_its_meter_legend_and_queue`."""
    common = _common(repo)
    tickets = [factory.machine_pool._take_ticket(common, "001-reopen-drafts", "normal", 0,
                                                 "agent", 2),
               factory.machine_pool._take_ticket(common, "002-draft-history", "land", 0,
                                                 "accept", 7)]  # fmt: skip
    try:
        queue = board.state(repo)["gate_queue"]
        assert [(q["change"], q["kind"], q["weight"]) for q in queue] == [
            ("002-draft-history", "accept", 7),
            ("001-reopen-drafts", "agent", 2),
        ], queue
    finally:
        for token, fd in tickets:
            factory.machine_pool._drop_ticket(common, token, fd)


# ---------------------------------------------------------------- 359: waits for the machine


def _pool_of(root: Path, slots: int) -> dict:
    """The base branch's `[machine] slots`, committed, and the factory's machine for it."""
    _write(root / ".sdlc" / "factory.toml", f"[machine]\nslots = {slots}\n")
    _git(root, "add", ".sdlc/factory.toml")
    _git(root, "commit", "-q", "-m", "the pool")
    return factory.machine_pool.machine_of(slots)


def test_the_band_shows_the_slots_in_use_by_kind(repo) -> None:
    """359 R7: `machine` in the board's state is the base branch's pool, the slots live holds
    take, in total and by kind of step, and the last memory reading."""
    machine = _pool_of(repo, 10)
    assert board.state(repo)["machine"]["used"] == 0
    with (
        factory.machine_pool.machine_slots(repo, machine, "003-draft-export", "gate", step="gate"),
        factory.machine_pool.machine_slots(
            repo, machine, "001-reopen-drafts", "agent", step="agent"
        ),
    ):
        got = board.state(repo)["machine"]
    assert got["slots"] == 10 and got["used"] == 8, got
    assert got["by_kind"] == {"gate": 7, "agent": 1}, got
    assert got["reading"]["pressure"] is None and got["reading"]["at"], got
    assert got["by_admission"] == {"fit": 0, "weight": 8}, got
    # 598 R9: the agent's slot is in the agents' room, 7 to 9 of 10; no remote gates, no wide one.
    assert got["agents"] == {"used": 1, "size": 4} and got["small"] is None, got
    nothing = {"used": 0, "by_kind": {}, "by_admission": {"fit": 0, "weight": 0},
               "agents": {"used": 0, "size": 4}}  # fmt: skip
    assert sdlc.machine_use(repo) == {**got, **nothing}


def test_reading_the_machine_writes_nothing(repo) -> None:
    """359 R7, R16: reading the machine opens each hold's lock read-only and creates, removes
    and rewrites nothing in the git common dir: a dead hold is left where it is, and not
    counted."""
    machine = _pool_of(repo, 4)
    common = _common(repo)
    dead = [
        common / factory.run_records.HOLD_NAME.format("1-dead"),
        common / factory.run_records.HOLD_LOCK.format("1-dead"),
    ]
    with factory.machine_pool.machine_slots(
        repo, machine, "003-draft-export", "agent", step="agent"
    ):
        # Made once the live step holds its slots: taking them clears a dead hold (R4).
        _write(dead[0], json.dumps({"change": "009-gone", "kind": "gate", "step": "gate",
                                    "weight": 3, "slots": [0, 1, 2], "since": 1.0}))  # fmt: skip
        _write(dead[1], "")

        def seen() -> dict[str, float | None]:
            # Every name in the common dir, and the plugin's own files' times: git refreshes its
            # own `index` on a read, which is git's, not the board's.
            return {p.name: p.stat().st_mtime_ns if p.name.startswith("sdlc-") else None
                    for p in common.iterdir()}  # fmt: skip

        before = seen()
        used = sdlc.machine_use(repo)
        board.state(repo)
        assert seen() == before
    assert used["used"] == 1 and used["by_kind"] == {"agent": 1}, used
    assert all(p.exists() for p in dead), "the board removed a dead hold"


def test_reading_the_machine_opens_no_slot_lock(repo, monkeypatch) -> None:
    """359 R7, R16: reading the machine tries the holds' locks alone: neither `machine_use()` nor
    the board's state opens a slot lock, which a step would then find taken."""
    machine = _pool_of(repo, 4)
    slot = re.compile(re.escape(factory.SLOT_NAME).replace(r"\{\}", r"\d+") + "$")
    opened, real = [], os.open

    def spy(path, *a, **k):
        opened.append(Path(path).name)
        return real(path, *a, **k)

    with factory.machine_pool.machine_slots(
        repo, machine, "003-draft-export", "agent", step="agent"
    ):
        monkeypatch.setattr(os, "open", spy)
        try:
            used = sdlc.machine_use(repo)
            board.state(repo)
        finally:
            monkeypatch.setattr(os, "open", real)
    assert used["used"] == 1
    assert any(n.startswith("sdlc-factory-gate-hold-") for n in opened), opened
    assert not [n for n in opened if slot.match(n)], opened


def test_a_card_says_its_step_waits_for_the_machine(repo) -> None:
    """359 R8: a card whose change has a live ticket carries `machine_wait`: its place in the
    queue from 1, its kind, its wait and its cause; a card with none carries none."""
    common = _common(repo)
    tickets = [
        factory.machine_pool._take_ticket(common, "003-draft-export", "land", 0, "gate", 3),
        factory.machine_pool._take_ticket(common, "001-reopen-drafts", "normal", 0, "agent", 1),
        factory.machine_pool._take_ticket(common, "099-not-on-board", "normal", 0, "gate", 1),
    ]
    try:
        factory.machine_pool._note_cause(common, tickets[0][0], "memory")
        cards = _cards(repo)
    finally:
        for token, fd in tickets:
            factory.machine_pool._drop_ticket(common, token, fd)
    wait = cards["003-draft-export"]["machine_wait"]
    assert (wait["place"], wait["kind"], wait["cause"]) == (1, "gate", "memory"), wait
    # 455 R21: the slots it waits to take, for its one line.
    assert wait["weight"] == 3, wait
    assert isinstance(wait["waited"], int) and wait["waited"] >= 0
    other = cards["001-reopen-drafts"]["machine_wait"]
    assert (other["place"], other["kind"], other["cause"]) == (2, "agent", "unknown"), other
    assert "machine_wait" not in cards["002-draft-history"]


@needs_node
def test_the_machine_lines_are_built_as_text() -> None:
    """359 R8, 455 R21: `render()` gives the strip the pool, the queue and the served time, and
    hides it with none. The card's line and the band's words are other tests': the card drawing
    its wait in `test_a_cards_lines_come_from_its_own_fields`, the wait's words in
    `test_a_machine_wait_is_one_line`, the band's in
    `test_the_strip_draws_its_meter_legend_and_queue`."""
    drive = """
      return input.map((st) => {
        render(st);
        return [$("gate-queue").hidden, $("gate-queue").textContent];
      });
    """
    full = _state(machine=MACHINE, gate_queue=QUEUED, at=READ_AT + 7200)
    [hidden, said], empty = _run_page(drive, [full, _state()])
    assert hidden is False and empty == [True, ""], empty
    assert "gate 7" in said, "the pool"
    assert "1. 003 gate · memory pressure · waited 2m" in said, "the queue"
    assert "stale · 2h 0m ago" in said, "read against the served time"


def _machine_line(machine: dict, now: float) -> str:
    """The page's `machineLine()` on `machine`, served at `now`, run under node over the
    stand-in DOM, as text."""
    return _text(_run_cards("machineLine(input.m, input.now)", {"m": machine, "now": now}))


@needs_node
@pytest.mark.parametrize(
    ("figures", "said"),
    [
        ({"load": 11.7, "cores": 10, "stalled": False}, "cpu 1.2× · "),
        ({"load": 3, "cores": 8, "stalled": True}, "cpu 0.4× · "),
        ({}, ""),
        ({"load": 11.7, "cores": 0}, ""),
    ],
)
def test_the_strip_says_the_cpu_reading_beside_memory(repo, figures, said) -> None:
    """449, 455 R4, 464 R5: the board's strip shows `cpu <r>×` before its memory figure, from
    `/state.json`'s `machine.reading` as `machine_use()` reads it; with no CPU figures, no `cpu`
    words, and with no memory figures, `mem –`."""
    machine = _pool_of(repo, 10)
    reading = {"pressure": False, "at": "2026-12-18T12:07:00Z", **figures}
    with factory.machine_pool.machine_slots(
        repo, machine, "001-reopen-drafts", "agent", step="agent"
    ):
        # Written once the step holds its slots: taking them keeps a reading of its own.
        path = _common(repo) / factory.run_records.MACHINE_READING
        path.write_text(json.dumps(reading), encoding="utf-8")
        st = board.state(repo)
    # 455 R4: the heading line says the cpu reading, then the memory figure, then the legend,
    # the agents' room last in it (598 R9);
    # 464 R6: a fresh reading, 3 minutes old by the state's served time, `at`, shows no age.
    served = datetime(2026, 12, 18, 12, 10, tzinfo=UTC).timestamp()
    assert _machine_line(st["machine"], served) == f"Machine{said}mem –agent 1agents 1 of 4"
    assert isinstance(st["at"], float), "the state says when it was served"


@pytest.mark.portable
def test_a_park_on_the_machine_reads_apart_from_a_host_park(repo) -> None:
    """359 R9: a gate parked past its wait on the machine's slots or on memory says so in its own
    words; a park on a host resource keeps its words. The card and `status` share the line."""
    when = {"retry": "2998-12-31T23:35:00Z", "deadline": "2999-01-01T00:00:00Z"}
    slots = {**sdlc.run_records.SLOT_BUSY, **when}
    memory = {**sdlc.run_records.MEMORY_BUSY, **when}
    tail = "; retry 2998-12-31T23:35:00Z, deadline 2999-01-01T00:00:00Z"
    assert sdlc.park_line(slots) == "waited past the limit for the machine: slots" + tail
    assert sdlc.park_line(memory) == "waited past the limit for the machine: memory" + tail
    host = {"resource": "staging db", "holder": "219-other", **when}
    assert sdlc.park_line(host) == PARK_LINE.format(deadline=when["deadline"])
    folder = _run_at(repo, "parked")
    fields = {"step": "gate", "round": 1, "since": PARK_SINCE, "attempts": 1,
              "resource": "gate slot", "holder": "another gate", **when}  # fmt: skip
    _write(folder / factory.run_records.PARKED, factory.parking.park_text(fields, []))
    gate = _cards(repo)["016-draft-tags"]["progress"]["steps"][board.TRACK.index("gate")]
    assert gate["label"].startswith("waited past the limit for the machine: slots;"), gate


@pytest.mark.portable
def test_a_finding_is_neither_pending_nor_assumed_in_any_reader(tmp_path) -> None:
    """378 R7, R9: an open finding is never `pending`, `assumed` or a ledger line in `reading()` or
    `card_reading()`, both of which give it in `findings`; `open_ledger()`, as ship reads the
    ledger, lists it nowhere and calls it no problem. A ticked finding is in none of them."""
    folder = tmp_path / "008-reopen-drafts"
    folder.mkdir()
    (folder / "decisions.md").write_text(
        "# Decisions\n\n"
        "- [ ] D1 (builder round 1, finding): The scope is wrong.\n"
        "- [x] D2 (code round 1, finding): R4 names no table. → decided: seen\n",
        encoding="utf-8",
    )
    records = sdlc.run_records
    want = [{"id": "D1", "by": "builder round 1", "text": "The scope is wrong."}]
    problems: list[str] = []
    for found in (records.reading(folder), records.card_reading(folder, problems)):
        assert (found["pending"], found["assumed"], found["ledger_lines"]) == ([], [], 0), found
        assert found["findings"] == want, found
    assert problems == [] and records.reading(folder)["problems"] == []
    assert records.open_ledger(folder) == {"assumed": [], "blocking": [], "problems": []}


def test_the_state_lists_the_persons_open_instructions(repo: Path) -> None:
    """434 R9: `state()`'s `instructions` lists the supervisor ledger's open lines as `status`
    does, and leaves out one the person closed and one its change's landing closed, and the
    ledger is never written. The page's band is run under node in
    `test_the_focus_panel_shows_a_row_a_line`."""
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "changes")
    _git(repo, "commit", "-q", "--allow-empty", "-m", "Close 290-open-two")

    def line(ident: str, until: str) -> dict:
        return {"kind": "line", "id": ident, "at": "2026-12-18T01:00:00Z", "by": "person",
                "words": f"words {ident}", "names": ["002"], "until": until,
                "points": []}  # fmt: skip

    rows = [line("S1", "said"), line("S2", "said"), line("S3", "lands:290"),
            {**line("S4", "lands:003"), "clarified_from": "hold it for 003"},
            {"kind": "close", "id": "S2", "at": "2026-12-18T02:00:00Z", "by": "person",
             "why": "said"}]  # fmt: skip
    ledger = repo / ".git" / "sdlc-factory-supervisor.jsonl"
    ledger.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    before = ledger.read_bytes()
    st = board.state(repo)
    assert [(i["id"], i["stale"]) for i in st["instructions"]] == [("S1", False), ("S4", False)]
    assert st["instructions"][0]["words"] == "words S1"
    assert [i["clarified_from"] for i in st["instructions"]] == [None, "hold it for 003"]
    assert ledger.read_bytes() == before
    assert not (repo / ".git" / "sdlc-factory-supervisor.lock").exists()
    ledger.unlink()
    assert board.state(repo)["instructions"] == []


def test_the_state_lists_ranked_instructions_first(repo: Path) -> None:
    """485 R8, R11: `state()`'s `instructions` carries each open line's `rank` and `check`, the
    ranked first by rank then id, a `set` row's rank counted, every open line listed; the band
    shows a ranked line's rank and leaves out each part a line lacks."""
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "changes")

    def line(ident: str, rank: int | None, check: str | None = None) -> dict:
        return {"kind": "line", "id": ident, "at": "2026-12-18T01:00:00Z", "by": "person",
                "words": f"words {ident}\nsecond line", "names": [], "until": None,
                "points": [], "rank": rank, "check": check}  # fmt: skip

    rows = [line("S1", None), line("S2", 2, "count the seeds"), line("S3", None), line("S4", 1),
            {"kind": "set", "id": "S3", "at": "2026-12-18T02:00:00Z", "by": "person",
             "rank": 2}]  # fmt: skip
    ledger = repo / ".git" / "sdlc-factory-supervisor.jsonl"
    ledger.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    before = ledger.read_bytes()
    st = board.state(repo)
    got = [(i["id"], i["rank"], i["check"]) for i in st["instructions"]]
    assert got == [("S4", 1, None), ("S2", 2, "count the seeds"), ("S3", 2, None),
                   ("S1", None, None)], got  # fmt: skip
    assert ledger.read_bytes() == before
    # The band's rank, check and names are run under node in
    # `test_the_focus_panel_shows_a_row_a_line`; the words keep their line breaks by CSS alone.
    css, _ = _page_parts()
    assert re.search(r"\.instruction-words \{[^}]*white-space: pre-line", css)


def test_the_state_and_page_carry_each_open_deploy(repo: Path) -> None:
    """448 R11: `state()`'s `deploys` is `status`'s, read from the deploy record without writing
    it, apart from the change cards, so no deploy enters `column()` or `needs_of()`. The page's
    card for each is run under node in `test_a_running_deploy_card_is_in_landing`."""
    assert board.state(repo)["deploys"] == []
    record = repo / ".git" / sdlc.DEPLOY_RECORD
    entry = {"state": "stopped", "command": "make deploy 290", "exit": 77, "line": "x",
             "tail": {"stdout": ["x"], "stderr": []}, "at": "t"}  # fmt: skip
    # 503 R4: an entry only an earlier plugin wrote is carried as written.
    old = {"state": "pending", "command": "make deploy 291", "steps": ["make deploy 291"],
           "deploy_command": "make deploy 291", "at": "t"}  # fmt: skip
    record.write_text(json.dumps({"290-open-two": entry, "291-open-old": old}), encoding="utf-8")
    before = record.read_bytes()
    st = board.state(repo)
    d, o = st["deploys"]
    assert (o["change"], o["state"], o["command"], o["running"]) == (
        "291-open-old", "pending", "make deploy 291", False
    )  # fmt: skip
    assert o["said"] == sdlc.deploy_line("291-open-old", old) and "steps" not in o
    assert (d["change"], d["state"], d["command"]) == ("290-open-two", "stopped", "make deploy 290")
    assert "sdlc.py deployed 290" in d["said"]
    # 488 R7: the fields the drawer reads.
    assert (d["exit"], d["line"], d["tail"], d["running"], d["train"]) == (
        77, "x", entry["tail"], False, False
    )  # fmt: skip
    assert "steps" not in d and "deploy_command" not in d
    assert record.read_bytes() == before
    assert all(c["change"] != "290-open-two" for c in st["changes"])


# ---------------------------------------------------------------- 450: the redesign's fields


def _epoch(text: str) -> float:
    return datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC).timestamp()


def _cost_row(role: str, started: str, ended: str) -> str:
    row = {"session": f"s-{role}-{started}", "role": role, "model": "m", "cost_usd": 0.5,
           "started": started, "ended": ended}  # fmt: skip
    return json.dumps(row) + "\n"


@pytest.mark.portable
def test_a_factory_card_times_its_run(repo) -> None:
    """450 R1: a factory card's `run` starts at its first timed costs row, else at the builder's
    first session; ends, once decided at `test`, at the last approver row that began before the
    landing did; and counts `elapsed` to the end, or to the state's clock while it runs. A card
    built by hand, and a run with neither source, has none."""
    records = sdlc.run_records
    folder = repo / ".sdlc" / "work" / "003-draft-export"
    bare = repo / "bare"
    bare.mkdir()
    assert records.run_span(bare, "build", False) is None, "no rows, no session: no run"

    (folder / "runs" / "builder.sessions").unlink()
    _write(folder / records.COSTS, _cost_row("builder", "2026-11-17T10:30:00Z",
                                             "2026-11-17T10:50:00Z")
           + _cost_row("builder", "2026-11-17T10:00:00Z", "2026-11-17T10:20:00Z"))  # fmt: skip
    assert records.run_span(folder, "build", False) == {
        "started": _epoch("2026-11-17T10:00:00Z"), "ended": None,
    }, "rows only: the earliest start, no end"  # fmt: skip
    assert records.run_span(folder, "test", False)["ended"] is None, "no decision: no end"

    rows = (folder / records.COSTS).read_text(encoding="utf-8")
    _write(folder / records.COSTS, rows
           + _cost_row("approver", "2026-11-17T11:00:00Z", "2026-11-17T11:05:00Z"))  # fmt: skip
    decided = records.run_span(folder, "test", True)
    assert decided == {"started": _epoch("2026-11-17T10:00:00Z"),
                       "ended": _epoch("2026-11-17T11:05:00Z")}, decided  # fmt: skip
    assert records.run_span(folder, "build", True)["ended"] is None, "only at test or past it"

    _write(folder / records.LAND_TIMES, json.dumps(
        {"step": "ship", "round": 1, "since": "2026-11-17T11:30:00Z"}) + "\n")  # fmt: skip
    _write(folder / records.COSTS, (folder / records.COSTS).read_text(encoding="utf-8")
           + _cost_row("approver", "2026-11-17T11:40:00Z", "2026-11-17T11:45:00Z"))  # fmt: skip
    assert records.run_span(folder, "shipped", True)["ended"] == _epoch("2026-11-17T11:05:00Z"), (
        "a landing's approver row is the landing's, not the run's"
    )

    cards = _cards(repo)
    run = cards["003-draft-export"]["run"]
    assert run == {"started": _epoch("2026-11-17T10:00:00Z"),
                   "ended": _epoch("2026-11-17T11:05:00Z"), "elapsed": 3900}, run  # fmt: skip
    assert cards["001-reopen-drafts"]["run"] is None, "a change built by hand has no run"
    four = cards["004-draft-purge"]["run"]
    session = repo / ".sdlc" / "work" / "004-draft-purge" / records.BUILDER_SESSIONS
    assert four["started"] == session.stat().st_mtime and four["ended"] is None, four
    assert four["elapsed"] >= 0 and isinstance(four["elapsed"], int), "counted to the clock"


@pytest.mark.portable
def test_each_file_gets_its_note(repo) -> None:
    """450 R2: every card maps each file in its folder that says something to a note and a tone:
    a reply its verdict, the arbiter's file its counts, the decision its word, the ledger its
    open lines, a gate or acceptance record its attempts while the records ledger vouches for it,
    `notes.md` its undone items and `findings.md` its dispositions; any other file none."""
    records = sdlc.run_records
    folder = repo / ".sdlc" / "work" / "003-draft-export"
    _write(folder / "reviews" / "round-2" / "test.md", "VERDICT: PASS\n")
    _write(folder / "reviews" / "round-2" / "ui.md", "It reads well.\n")
    _write(folder / "reviews" / "land-1" / "behaviour.md", "VERDICT: CHANGES\n- CHANGE: a: b\n")
    _write(folder / "decision.md", "DECISION: ESCALATE\n\n- ESCALATED: look: it reads oddly\n")
    _write(folder / "notes.md", "# Notes\n\n- [ ] say why\n- [ ] and how\n- [x] done\n")
    _write(folder / "findings.md", "# Findings\n\n> The note.\n\n"
           "## F1. [important] [correctness] A second save keeps two drafts\n\n"
           "The list holds both after a save.\n\nEvidence: drafts/store.py:42\n"
           "Class: a write that never checks\nDisposition: fixed\n")  # fmt: skip
    ledger = repo / ".git" / records.RECORDS_LEDGER
    vouched = []

    def gate(rel: str, verdicts: list[str], vouch: bool = True) -> None:
        text = "".join(f"## Attempt {i}\n\nVerdict: {v}\nExit: 0\n\n"
                       for i, v in enumerate(verdicts, 1))  # fmt: skip
        _write(folder / rel, text)
        if vouch:
            vouched.append(records.ledger_line(folder.name, rel, text))

    gate("build/round-1.gate.md", ["FAIL", "PASS"])
    gate("build/land-1.gate.md", ["FAIL"])
    gate("build/land-accept.md", ["PASS"], vouch=False)
    unrun = "reviews/round-2/test.md: its commands were refused\n"
    _write(folder / records.UNRUN, unrun)
    vouched.append(records.ledger_line(folder.name, records.UNRUN.as_posix(), unrun))
    ledger.write_text("".join(vouched), encoding="utf-8", newline="\n")

    card = _cards(repo)["003-draft-export"]
    assert card["file_notes"] == {
        "reviews/round-1/code.md": {"note": "CHANGES 2", "tone": "changes"},
        "reviews/round-1/test.md": {"note": "PASS", "tone": "pass"},
        "reviews/round-1/verified.md": {"note": "kept 1 · dropped 1", "tone": None},
        "reviews/round-2/code.md": {"note": "PASS", "tone": "pass"},
        "reviews/round-2/test.md": {"note": "UNRUN", "tone": None},
        "reviews/round-2/ui.md": {"note": "no verdict", "tone": "stop"},
        "reviews/land-1/behaviour.md": {"note": "CHANGES 1", "tone": "changes"},
        "decision.md": {"note": "ESCALATE", "tone": "stop"},
        "decisions.md": {"note": "1 open", "tone": None},
        "build/round-1.gate.md": {"note": "FAIL→PASS", "tone": "pass"},
        "build/land-1.gate.md": {"note": "FAIL", "tone": "stop"},
        "build/land-accept.md": {"note": "unvouched", "tone": "stop"},
        "notes.md": {"note": "2 undone", "tone": None},
        "findings.md": {"note": "1 fixed", "tone": None},
    }, card["file_notes"]
    assert sorted(card["file_notes"]) == sorted(set(card["file_notes"]) & set(card["files"]))
    assert "intent.md" in card["files"] and "runs/unrun" in card["files"], "files keep their shape"
    assert card["files"] == sorted(card["files"]) and all(isinstance(f, str) for f in card["files"])
    one = _cards(repo)["001-reopen-drafts"]
    assert one["file_notes"] == {"notes.md": {"note": "1 undone", "tone": None}}, one


@pytest.mark.portable
def test_the_register_gives_nits_the_ready_group(repo, monkeypatch) -> None:
    """450 R3: `register()` gives each nit row `group: "ready"`, as `status` counts nits ready,
    and changes nothing else: the same rows in `next_up()`'s order, its own rows untouched."""
    _write(repo / ".sdlc" / "work" / "inbox.md", "# Ideas\n\n"
           "## [2026-11-01-1] [idea] Reopen saved drafts\n\nWhy it's worth doing: lost.\n"
           "Theme: drafts\n\n"
           "## [2026-11-04-1] [nit] Name the draft helper\n\nTheme: drafts\n"
           "Paths: `scripts/drafts.py`\nCost: S\nValue: low\nRaised by: 003-draft-export "
           "(correctness)\n")  # fmt: skip
    found: list[dict] = []
    real = sdlc.next_up

    def keep(*a, **k):
        found.append(real(*a, **k))
        return found[-1]

    monkeypatch.setattr(sdlc, "next_up", keep)
    reg = board.state(repo)["register"]
    [got] = found
    rows = [r for g in reg["groups"] for r in g["items"]]
    theirs = [r for g in got["all"] for r in g["items"]]
    assert [r["id"] for r in rows] == [r["id"] for r in theirs], "next_up()'s order"
    nits = [r for r in rows if r["kind"] == "nit"]
    assert nits and all(r["group"] == "ready" for r in nits), nits
    for mine, row in zip(rows, theirs, strict=True):
        assert mine == {**row, **({"group": "ready"} if row["kind"] == "nit" else {})}, mine
    assert all("group" not in r for r in theirs if r["kind"] == "nit"), "its own rows untouched"
    for mine, group in zip(reg["groups"], got["all"], strict=True):
        assert {**mine, "items": None} == {**group, "items": None}, "no other field changes"


@pytest.mark.portable
def test_status_json_carries_no_board_fields(repo, capsys) -> None:
    """450 R14, 457 R7: the board's new fields are its own: `status --json`'s changes carry none
    of `run`, `file_notes` or the row, `yours`."""
    assert sdlc.cli_status(repo, repo, argparse.Namespace(json=True, all=False)) == 0
    changes = json.loads(capsys.readouterr().out)["changes"]
    board_only = ("run", "file_notes", "yours")
    assert changes and all(k not in c for c in changes for k in board_only), changes
    assert all("yours" in c for c in _cards(repo).values()), "the board's cards carry it"


# ---------------------------------------------------------------- 450: the redesign's page


def _run_cards(call: str, given: object) -> object:
    """`call`, an expression over the page's functions and `input` (`given`), as `_run_page()`
    reads it back."""
    return _run_page(f"return ({call});", given)


CARD = {
    "change": "008-reopen-drafts", "id": "008", "slug": "reopen-drafts",
    "title": "008 — Reopen drafts", "tier": 1, "stage": "build", "column": "building",
    "mode": "factory", "artifacts": ["intent.md"], "unfilled": [], "open_questions": 0,
    "undone": [], "checks": 0, "accept": None, "behind": None, "touched_ago": 60, "problems": [],
    "needs": [], "pending": [], "rounds": [], "assumed": [], "cost": None, "progress": None,
    "next": "/sdlc-factory:build 008", "run": None, "gate": None, "stalled": None, "findings": [],
}  # fmt: skip
YOURS = {"icon": "flag", "words": "Escalated", "more": 0, "path": "straight", "hover": "Escalated",
         "detail": [], "problems": [], "command": "/sdlc-factory:decide 008"}  # fmt: skip


def _card(ident: str, column: str, **more: object) -> dict:
    """A change's card as `/state.json` holds it, in `column`."""
    name = f"{ident}-change"
    return {**CARD, "change": name, "id": ident, "slug": "change", "title": f"{ident} — Change",
            "column": column, "files": [], "file_notes": {}, **more}  # fmt: skip


def _state(*changes: dict, **more: object) -> dict:
    """What `/state.json` serves for these cards, with nothing else open unless `more` says."""
    return {"repo": "drafts", "repo_id": "d1", "trunk": "main", "at": READ_AT,
            "reload_error": None, "changes": list(changes), "autopilot": None, "gate_queue": [],
            "machine": None, "instructions": [], "register": None, "seed_drafts": [],
            "deploys": [], **more}  # fmt: skip


def _reg() -> dict:
    """The register's part of the state, with one ready seed, its next."""
    group = {"theme": "drafts", "items": [SEED_ROWS[0]], "command": None, "waiting": []}
    return {"count": 1, "groups": [group], "next": SEED_ROWS[0]}


def _classed(tree, cls: str) -> list[dict]:
    return [n for n in _nodes(tree) if cls in n["attrs"].get("class", "").split()]


def _shown_cards(tree) -> list[str]:
    """The change each card in `tree` names, in order: a change's own or its deploy's."""
    cards = [n["attrs"] for n in _nodes(tree, "button") if "card" in n["attrs"]["class"].split()]
    return [a.get("data-change") or a["data-deploy"] for a in cards]


@needs_node
def test_a_cards_findings_never_print_an_object() -> None:
    """450 R4: a factory card's findings, its open finding lines, read as a count of them; a card
    built by hand keeps its findings by disposition; neither prints `[object Object]`."""
    lines = [{"id": "D1", "by": "builder round 1", "text": "The scope is wrong."},
             {"id": "D2", "by": "code round 1", "text": "R4 names no table."}]  # fmt: skip
    cards = [
        {**CARD, "findings": lines},
        {**CARD, "findings": lines[:1]},
        {**CARD, "findings": []},
        {**CARD, "mode": "manual", "findings": {"fixed": 2, "open": 1}},
        {**CARD, "mode": "manual", "findings": {}},
    ]
    texts = [_text(t) for t in _run_cards("input.map(card)", cards)]
    assert all("[object Object]" not in t for t in texts), texts
    assert "2 open findings" in texts[0] and "1 open finding" in texts[1], texts[:2]
    assert "finding" not in texts[2] and "finding" not in texts[4], (texts[2], texts[4])
    assert "findings 2 fixed, 1 open" in texts[3], texts[3]


@needs_node
def test_a_board_that_wont_reload_says_so_on_the_page() -> None:
    """502 R5: the status line, built by `statusLine()` and run under node, says `stale` and the
    error while `board.py` won't reload, whatever needs the person; else `live`, with how many
    changes need them. The poll shows what it builds, the stale line as down."""
    need = [{"column": "needs-you"}, {"column": "needs-you"}, {"column": "building"}]
    states = [
        {"reload_error": "SyntaxError: board.py line 3", "changes": need},
        {"reload_error": None, "changes": need},
        {"reload_error": None, "changes": need[1:]},
        {"changes": need[2:]},
    ]
    assert _run_cards("input.map(statusLine)", states) == [
        {"text": "stale · SyntaxError: board.py line 3", "stale": True},
        {"text": "live · 2 need you", "stale": False},
        {"text": "live · 1 needs you", "stale": False},
        {"text": "live", "stale": False},
    ]
    drive = """
      await served(input);
      return [$("status").textContent, $("status").className, $("dot").className];
    """
    assert _run_page(drive, _state(reload_error="SyntaxError: board.py line 3")) == [
        "stale · SyntaxError: board.py line 3", "status down", "live-dot down",
    ]  # fmt: skip


MACHINE = {"slots": 10, "used": 8, "by_kind": {"gate": 7, "agent": 1},
           "by_admission": {"fit": 0, "weight": 8},
           "reading": {"pressure": False, "at": "2026-12-18T10:00:00Z"}}  # fmt: skip
QUEUED = [{"change": "003-draft-export", "kind": "gate", "weight": 3, "level": "land",
           "dependents": 1, "waited": 125, "cause": "memory"}]  # fmt: skip
# `MACHINE`'s reading's `at`, as seconds: the board's served time, `st.at`, is counted from it.
READ_AT = datetime(2026, 12, 18, 10, tzinfo=UTC).timestamp()


# 464: the intent's macOS reading, 36.0 GB wanted of 32, in bytes, and its parts.
GiB = 2**30
PARTS = {"in_use": 17711104000, "compressed": 20725760000, "compressor": 11272192000,
         "swapped": 214748365}  # fmt: skip
MEM = {"mem_wanted": 38651612365, "mem_has": 32 * GiB, "mem_parts": PARTS}


def _mem(ratio: float, **more: object) -> dict:
    """A reading's memory figures at `ratio`, wanted over a has of 32 GB, with no parts."""
    return {"mem_wanted": round(32 * GiB * ratio), "mem_has": 32 * GiB, "mem_parts": {}, **more}


def _cpu(ratio: float) -> dict:
    return {"load": 10 * ratio, "cores": 10, "stalled": False}


def _strips(readings: list[dict | None], now: float = READ_AT + 180) -> list:
    """`machineLine()` on `MACHINE` with each of `readings` (each over `MACHINE`'s own, None for
    no reading at all), served at `now`."""
    machines = [{**MACHINE, "reading": None if r is None else {**MACHINE["reading"], **r}}
                for r in readings]  # fmt: skip
    return _run_cards(f"input.map(m => machineLine(m, {now}))", machines)


def _figs(tree, cls: str = "") -> list[dict]:
    """The heading line's figure spans (`m-cpu`, `m-mem`), each node, those starting `cls`."""
    return [n for n in _nodes(tree, "span")
            if n["attrs"].get("class", "").startswith(("m-cpu", "m-mem"))
            and n["attrs"]["class"].startswith(cls)]  # fmt: skip


def _headline(tree) -> str:
    [line] = [n for n in _nodes(tree, "div") if n["attrs"].get("class") == "m-headline"]
    return _text(line)


def _bars(tree) -> list[dict]:
    """The machine bar's fill, as `{"class", "style", "title"}`, one per bar (none or one)."""
    return [{**n["kids"][0]["attrs"], "title": n["attrs"].get("title")}
            for n in _nodes(tree, "div") if n["attrs"].get("class") == "machine-bar"]  # fmt: skip


BAR_SAYS = ("the meter is what the factory handed out to its steps, by weight; this bar is what "
            "the machine carries, every process included")  # fmt: skip


@needs_node
def test_the_strip_says_its_reading_age_and_stale_past_the_bound() -> None:
    """459, 464 R6: a fresh reading shows its ratios and no age; past `MACHINE_STALE_SECONDS`
    the words read `cpu stale` and `mem stale`, then the age, muted and slanted in their own
    style, with no ratio and no bar, their hovers kept."""
    loaded = {**MACHINE, "reading": {**MACHINE["reading"], "load": 11.66, "cores": 10,
                                     "pressure": True, **MEM}}  # fmt: skip
    bound, got = _run_cards(
        "[MACHINE_STALE_SECONDS, [MACHINE_STALE_SECONDS, MACHINE_STALE_SECONDS + 1, 7200]"
        ".map((a) => machineLine(input.m, input.at + a))]",
        {"m": loaded, "at": READ_AT},
    )
    assert isinstance(bound, int) and bound > 0, "a named staleness bound"
    assert [_headline(t) for t in got] == [
        "Machinecpu 1.2× · mem 1.1×",
        "Machinecpu stale · mem stale · 5m ago",
        "Machinecpu stale · mem stale · 2h 0m ago",
    ]
    assert [s["attrs"]["class"] for s in _figs(got[0])] == ["m-cpu over", "m-mem over"]
    assert _bars(got[0]), "fresh: the bar"
    for stale in got[1:]:
        assert [s["attrs"]["class"] for s in _figs(stale)] == ["m-cpu stale", "m-mem stale"]
        assert [s["attrs"]["title"] for s in _figs(stale)] == [
            s["attrs"]["title"] for s in _figs(got[0])
        ], "the hovers stay"
        assert not _bars(stale), "no bar for a stale reading"
        assert "×" not in _headline(stale), "no ratio for a stale reading"
    # A stale reading with no CPU figures says `mem stale` alone.
    [old] = _strips([{"pressure": False}], READ_AT + 7200)
    assert _headline(old) == "Machinemem stale · 2h 0m ago"
    css = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    assert re.search(r"\.m-cpu\.stale, \.m-mem\.stale \{[^}]*var\(--muted\)[^}]*italic", css)


@needs_node
def test_the_strip_reads_cpu_and_memory_alike() -> None:
    """464 R5: the heading line says `cpu <r>×` (while the reading holds the CPU figures) and
    `mem <r>×` (`mem –` with no memory figures), joined by ` · `: the cpu span `m-cpu`, `over`
    past 1×; the memory span `m-mem`, `over` past 1× or under pressure, `critical` while the
    kernel says so. `mem ok` and `mem pressure` are gone."""
    got = _strips(
        [
            {**_cpu(0.5), **_mem(0.5)},
            {**_cpu(1.0), **_mem(1.0)},
            {**_cpu(1.17), **_mem(1.17)},
            {**_cpu(1.17), **_mem(0.5), "pressure": True},
            {**_mem(0.5), "pressure": True, "mem_critical": True},
            {"pressure": False},
            {"pressure": True},
        ]
    )
    assert [_headline(t) for t in got] == [
        "Machinecpu 0.5× · mem 0.5×",
        "Machinecpu 1.0× · mem 1.0×",
        "Machinecpu 1.2× · mem 1.2×",
        "Machinecpu 1.2× · mem 0.5×",
        "Machinemem 0.5×",
        "Machinemem –",
        "Machinemem –",
    ]
    classes = [[s["attrs"]["class"] for s in _figs(t)] for t in got]
    assert classes == [
        ["m-cpu", "m-mem"],
        ["m-cpu", "m-mem"],
        ["m-cpu over", "m-mem over"],
        ["m-cpu over", "m-mem over"],
        ["m-mem critical"],
        ["m-mem"],
        ["m-mem over"],
    ], classes
    css = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    assert re.search(r"\.m-mem\.critical \{[^}]*var\(--stop\)", css)


@needs_node
def test_each_figure_hovers_its_units_and_parts() -> None:
    """464 R7: the cpu figure's hover is `<load> threads runnable on <cores> cores · read at
    <at>`, ` · stalled` after; memory's is `<wanted> GB wanted of <has>`, `: ` and each recorded
    part, then ` · read at <at>`, and the kernel's pressure while it says so; with no figures,
    `read at <at>`; with no reading, `no memory reading yet`."""
    at = MACHINE["reading"]["at"]
    got = _strips(
        [
            {"load": 42.7, "cores": 10, "stalled": True, **MEM},
            {**MEM, "mem_parts": {"in_use": 3 * GiB, "swapped": GiB // 2}, "pressure": True},
            {**_mem(0.5), "pressure": True, "mem_critical": True},
            {"pressure": True},
            {"pressure": None},
            None,
        ]
    )
    titles = [[s["attrs"]["title"] for s in _figs(t)] for t in got]
    assert titles == [
        [f"42.7 threads runnable on 10 cores · read at {at} · stalled",
         "36.0 GB wanted of 32: 16.5 in use, 19.3 compressed into 10.5, 0.2 swapped"
         f" · read at {at}"],
        [f"36.0 GB wanted of 32: 3.0 in use, 0.5 swapped · read at {at}"
         " · the kernel reports memory pressure"],
        [f"16.0 GB wanted of 32 · read at {at} · the kernel reports critical memory pressure"],
        [f"read at {at} · the kernel reports memory pressure"],
        [f"read at {at}"],
        ["no memory reading yet"],
    ], titles  # fmt: skip
    assert _headline(got[5]) == "Machinemem –"


@needs_node
def test_one_bar_fills_to_what_binds() -> None:
    """464 R8: one thin bar under the meter, `machine-bar`, only while the reading is fresh and
    holds a ratio: filled to the higher ratio, capped at full, classed and titled by the resource
    that binds, memory on a tie."""
    got = _strips(
        [
            {**_cpu(1.17), **_mem(0.5)},
            {**_cpu(0.5), **_mem(0.8)},
            {**_cpu(0.5), **_mem(0.5)},
            _cpu(0.5),
            {"pressure": True},
        ]
    )
    assert [_bars(t) for t in got] == [
        [{"class": "fill cpu", "style": "width: 100%", "title": f"cpu binds at 1.2×: {BAR_SAYS}"}],
        [{"class": "fill mem", "style": "width: 80%",
          "title": f"memory binds at 0.8×: {BAR_SAYS}"}],
        [{"class": "fill mem", "style": "width: 50%",
          "title": f"memory binds at 0.5×: {BAR_SAYS}"}],
        [{"class": "fill cpu", "style": "width: 50%", "title": f"cpu binds at 0.5×: {BAR_SAYS}"}],
        [],
    ]  # fmt: skip
    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    assert "cpu-bar" not in page, "the old bar is gone"
    themes = re.findall(r"--slot-gate:[^\n]*\n[^}]*?--bar-cpu: #\w+; --bar-mem: #\w+;", page)
    assert len(themes) == 3, "each theme block colours both fills"
    for fill in ("cpu", "mem"):
        assert re.search(rf"\.machine-bar \.fill\.{fill} \{{[^}}]*var\(--bar-{fill}\)", page)


def _rule(css: str, selector: str) -> str:
    """The body of `selector`'s one rule in the page's CSS."""
    [body] = re.findall(rf"^{re.escape(selector)} \{{([^}}]*)\}}", css, re.M)
    return body


@needs_node
@pytest.mark.parametrize(("slots", "cap"), [(10, 298), (18, 538)])
def test_the_bar_and_the_meter_end_together(slots, cap) -> None:
    """464 R9 (2026-12-19-21): the heading line, the meter and the bar sit in one `m-gauge`
    styled `--slots: <n>`, whose CSS cap is n cells of 28px and their gaps; the meter and the bar
    are each its full width, and neither they nor a cell carry a cap of their own, so they end
    together at any slot count."""
    reading = {**_cpu(0.5), **_mem(0.8)}
    machines = [{**MACHINE, "slots": slots, "reading": {**MACHINE["reading"], **reading}},
                {**MACHINE, "slots": "18; color: red", "reading": None}]  # fmt: skip
    got, odd = _run_cards(f"input.map(m => machineLine(m, {READ_AT + 180}))", machines)
    [gauge] = [n for n in _nodes(got, "div") if n["attrs"].get("class") == "m-gauge"]
    assert gauge["attrs"]["style"] == f"--slots: {slots}"
    kids = [k["attrs"].get("class") for k in gauge["kids"] if isinstance(k, dict)]
    assert kids == ["m-headline", "meter", "machine-bar"], kids
    [odd_gauge] = [n for n in _nodes(odd, "div") if n["attrs"].get("class") == "m-gauge"]
    assert odd_gauge["attrs"]["style"] == "--slots: 0", "only a whole number styles the gauge"
    css = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    gauge_css = _rule(css, ".m-gauge")
    size = re.search(r"max-width: calc\(var\(--slots\) \* (\d+)px - (\d+)px\)", gauge_css)
    assert size and "min-width: max-content" in gauge_css, gauge_css
    width = slots * int(size.group(1)) - int(size.group(2))
    assert width == cap, width
    gap = int(re.search(r"gap: (\d+)px", _rule(css, ".meter")).group(1))
    assert (width - (slots - 1) * gap) / slots == 28, "each cell is 28px at the cap"
    for selector in (".meter", ".machine-bar"):
        body = _rule(css, selector)
        assert "width: 100%" in body and "max-width" not in body, (selector, body)
    cell = _rule(css, ".meter .cell")
    assert "flex: 1 1 0" in cell and "max-width" not in cell, cell
    assert "max-width: 286px" not in css


@needs_node
def test_the_strip_draws_its_meter_legend_and_queue() -> None:
    """450 R7, 455 R4-R7: the meter is labelled by the slots used, the fit/weight split its
    title; a legend of the kinds holding slots; each queued step one line by change number."""
    got = _strips([{**_cpu(1.17), **MEM}, None])
    got = [*got, _run_cards(f"machineLine(input, {READ_AT})", {
        "slots": 0, "used": 0, "by_kind": {}, "by_admission": {"fit": 0, "weight": 0},
        "reading": None})]  # fmt: skip
    [meter] = [n for n in _nodes(got[0], "div") if n["attrs"].get("class") == "meter"]
    assert "aria-hidden" not in meter["attrs"], meter["attrs"]
    assert (meter["attrs"]["role"], meter["attrs"]["aria-label"], meter["attrs"]["title"]) == (
        "img", "8 of 10 slots used", "slots by measured fit 0, by fixed weight 8"
    )  # fmt: skip
    cells = [n["attrs"]["class"] for n in _nodes(got[0], "span") if "cell" in n["attrs"]["class"]]
    assert cells == ["cell k-gate"] * 7 + ["cell k-agent"] + ["cell"] * 2, cells
    assert not [n for n in _nodes(got[2], "span") if "cell" in n["attrs"].get("class", "")]
    assert _bars(got[0]) and not _bars(got[1]) and not _bars(got[2]), "a bar only with a ratio"
    legend = [(n["attrs"]["class"], _text(n)) for n in _nodes(got[0], "li")]
    assert legend == [("k-gate", "gate 7"), ("k-agent", "agent 1")], legend
    assert not _nodes(got[2], "ul"), "no legend with no holds"
    # The legend follows the gauge, beside it in the part, never inside it.
    [part] = [n for n in _nodes(got[0], "div") if n["attrs"].get("class") == "m-part"]
    assert [k["tag"] for k in part["kids"]] == ["div", "ul"], part["kids"]

    strip = _run_cards("[gateQueue(input.q, input.m, input.now), gateQueue([], input.m, input.now),"
                       " gateQueue([], null, input.now)]",
                       {"q": QUEUED, "m": MACHINE, "now": READ_AT + 7200})  # fmt: skip
    assert "mem stale · 2h 0m ago" in _text(strip[0]), "the strip is given the served time"
    [row] = [n for n in _nodes(strip[0], "li") if n["attrs"].get("class") == "row"]
    assert _text(row) == "1. 003 gate · memory pressure · waited 2m", _text(row)
    assert row["attrs"]["title"] == "3 slots · land · 1 change waiting on it · 003-draft-export"
    assert "Gate queue · 1" in _text(strip[0]) and "Gate queue · 0" in _text(strip[1])
    assert "no step waits for a slot" in _text(strip[1]) and strip[2] is None

    waits = _run_cards("[waitingRows(input), waitingRows([input[2]])]", [
        {**CARD, "id": "018", "waits_on": ["005"], "held": ["005"], "next": "waits on 005",
         "waited": 7500, "waited_from": "held"},
        {**CARD, "id": "019", "waits_on": ["005", "007"], "held": None, "next": "plan mode",
         "waited": None, "waited_from": None},
        {**CARD, "id": "020", "waits_on": [], "held": None},
    ])  # fmt: skip
    rows = _nodes(waits[0], "li")
    assert [_text(r) for r in rows] == ["018 waits on 005 paused · asks when they land 2h 5m",
                                        "019 waits on 005, 007 lands after"]  # fmt: skip
    assert rows[0]["attrs"]["title"] == "next: waits on 005", rows[0]["attrs"]
    assert "Waiting on others · 2" in _text(waits[0]) and waits[1] is None, "absent when none"


@needs_node
def test_the_focus_panel_shows_a_row_a_line() -> None:
    """494, 531 R12: the person's open instructions are a panel of their own, headed by the name
    `status` gives them, each line one `details` row: its summary the id, the rank when ranked and
    the name, or the words with none; its body the words, what it names and the how-to-check
    words, each only when it has them. None, no panel."""
    lines = [
        {"id": "S1", "rank": 1, "name": "Build the newer milestones", "words": "Okay, as a "
         "standing instruction\nstart the newer milestone goals.", "names": ["008"],
         "until": None, "points": [], "stale": False, "check": "count them"},
        {"id": "S2", "rank": None, "name": None, "words": "land 008 alone first", "names": [],
         "until": None, "points": [], "stale": False, "check": None},
    ]  # fmt: skip
    got = _run_cards("[instructionsBand(input), instructionsBand([])]", lines)
    panel, none = got
    assert none is None and panel["attrs"]["class"] == "focus-panel", panel
    assert _text(panel).startswith("Your instructions · 2"), _text(panel)
    rows = _nodes(panel, "details")
    assert len(rows) == 2, rows
    summaries = [_text(_nodes(r, "summary")[0]) for r in rows]
    assert summaries == ["S1 #1 Build the newer milestones", "S2 land 008 alone first"], summaries
    body = _text([k for k in rows[0]["kids"] if k["tag"] != "summary"])
    assert "start the newer milestone goals." in body and "names 008" in body, body
    assert "how to check: count them" in body, body
    body = _text([k for k in rows[1]["kids"] if k["tag"] != "summary"])
    assert body == "land 008 alone first", body


@pytest.mark.portable
def test_the_bands_keep_their_place() -> None:
    """450 R13, 494: under the header, the autopilot band, then the person's instructions,
    named as `status` names them (531 R12), then the Machine strip, then the board, each in the
    page's own markup; the instructions' panel coloured apart from the strip, from the page's own
    variables."""
    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    body = page[page.index("<body>") : page.index("<script>")]
    [region] = re.findall(r'<div id="instructions"[^>]*>', body)
    assert 'class="focus-panel"' in region
    assert 'aria-label="Your instructions"' in region, region
    assert re.search(r"\.focus-panel \{[^}]*background: var\(--ready-bg\)[^}]*\}", page), page
    at = [
        body.index(f'id="{name}"') for name in ("autopilot", "instructions", "gate-queue", "board")
    ]
    assert body.index("</header>") < at[0] and at == sorted(at), at
    assert re.search(r"body\.autopilot \{[^}]*border[^}]*\}", page), "the run's border"


# ---------------------------------------------------------------- 455: the board reads at a glance


def _intent_with(folder: Path, line: str) -> None:
    """`folder`'s intent with `line` added after its `created:` line."""
    path = folder / "intent.md"
    text = path.read_text(encoding="utf-8").replace("created: 2026-11-17\n",
                                                     f"created: 2026-11-17\n{line}")  # fmt: skip
    _write(path, text)


@pytest.mark.portable
def test_a_card_says_when_it_was_opened(repo) -> None:
    """455 R9: a card's `opened` is its intent's `opened:` stamp when it parses by
    `OPENED_FORMAT`, else its `created:` date, else None, read by `sdlc.opened_at()`; its
    `opened_ago` counts from it, a date from its midnight UTC."""
    _intent_with(repo / ".sdlc" / "work" / "001-reopen-drafts", "opened: 2026-11-18T09:30Z\n")
    _intent_with(repo / ".sdlc" / "work" / "002-draft-history", "opened: yesterday\n")
    four = repo / ".sdlc" / "work" / "004-draft-purge" / "intent.md"
    _write(four, four.read_text(encoding="utf-8").replace("created: 2026-11-17\n", ""))
    cards = _cards(repo)
    assert cards["001-reopen-drafts"]["opened"] == "2026-11-18T09:30Z"
    assert cards["002-draft-history"]["opened"] == "2026-11-17", "a bad stamp falls back"
    assert cards["004-draft-purge"]["opened"] is None
    now = datetime.now(UTC).timestamp()
    stamp = datetime(2026, 11, 18, 9, 30, tzinfo=UTC).timestamp()
    assert abs(cards["001-reopen-drafts"]["opened_ago"] - (now - stamp)) < 120
    midnight = datetime(2026, 11, 17, tzinfo=UTC).timestamp()
    assert abs(cards["002-draft-history"]["opened_ago"] - (now - midnight)) < 120
    assert cards["004-draft-purge"]["opened_ago"] is None


def _gate_file(folder: Path, rel: str, verdicts: list[str], vouched: list[str] | None) -> None:
    """A gate record at `rel` in `folder`, one attempt a verdict, its ledger line added to
    `vouched` unless that is None."""
    text = "".join(
        f"## Attempt {i}\n\nVerdict: {v}\nExit: 0\n\n" for i, v in enumerate(verdicts, 1)
    )
    _write(folder / rel, text)
    if vouched is not None:
        vouched.append(sdlc.run_records.ledger_line(folder.name, rel, text))


@pytest.mark.portable
def test_card_reading_reads_each_rounds_gate_and_the_landing_rounds(repo) -> None:
    """455 R19: each round carries `gate`, its record's last verdict while the records ledger
    vouches for it, else None, never green; `land_rounds` reads `reviews/land-<n>/` and
    `build/land-<n>.gate.md` in the rounds' shape."""
    records = sdlc.run_records
    folder = repo / ".sdlc" / "work" / "003-draft-export"
    vouched: list[str] = []
    _gate_file(folder, "build/round-1.gate.md", ["FAIL", "PASS"], vouched)
    _gate_file(folder, "build/round-2.gate.md", ["PASS"], None)
    _write(folder / "reviews" / "land-1" / "code.md", "VERDICT: CHANGES\n- CHANGE: a: b\n")
    _write(folder / "reviews" / "land-1" / "verified.md", "- KEPT: code: a: b\n")
    _gate_file(folder, "build/land-1.gate.md", ["FAIL"], vouched)
    _gate_file(folder, "build/land-2.gate.md", ["PASS"], vouched)
    (repo / ".git" / records.RECORDS_LEDGER).write_text("".join(vouched), encoding="utf-8")
    # The ledger above replaced the fixture's vouch of its built answer (456).
    _patched(repo, folder)
    card = _cards(repo)["003-draft-export"]
    assert [(r["round"], r["gate"]) for r in card["rounds"]] == [(1, "PASS"), (2, None)]
    assert card["land_rounds"] == [
        {
            "round": 1,
            "built": False,
            "reviews": {"code": {"verdict": "CHANGES", "changes": 1}},
            "verified": {"kept": 1, "dropped": 0},
            "gate": "FAIL",
            "answered": None,
        },
        {
            "round": 2,
            "built": False,
            "reviews": {},
            "verified": None,
            "gate": "PASS",
            "answered": None,
        },
    ], card["land_rounds"]
    assert card["column"] == "ready", "the reading adds no problem"
    hand = _cards(repo)["001-reopen-drafts"]
    assert "land_rounds" not in hand, "a card built by hand reads no run"


SPEC_THREE = """\
# 003 — spec

## Requirements

1. R1. A draft exports.
2. R2. A draft exports as CSV.
3. R3. A draft exports as JSON.

## Design

Written.
"""


@pytest.mark.portable
def test_a_cards_size_reads_its_records(repo) -> None:
    """455 R15, R16: a card's `size` is its tier, a Tier 2's requirements in a filled spec or a
    Tier 1's top-level Outcome bullets, the run's review depth, and the builder's model and
    effort, the newest builder row of `runs/session-start.jsonl`, else of `runs/costs.jsonl`; a
    part not known yet is None, and a card built by hand reads no run."""
    work = repo / ".sdlc" / "work"
    _write(work / "003-draft-export" / "spec.md", SPEC_THREE)
    _write(
        work / "003-draft-export" / "runs" / "session-start.jsonl",
        '{"session": "s-0", "role": "spec-writer", "model": "haiku", "effort": null}\n',
    )
    _write(
        work / "003-draft-export" / "runs" / "costs.jsonl",
        '{"session": "s-1", "role": "builder", "model": "sonnet", "effort": "low"}\n'
        "not json\n"
        '{"session": "s-3", "role": "builder", "model": "opus", "effort": "high"}\n'
        '{"session": "s-4", "role": "code", "model": "haiku", "effort": null}\n',
    )
    one = work / "001-reopen-drafts" / "intent.md"
    _write(one, one.read_text(encoding="utf-8") + "\n## Outcome\n\n- one\n  - nested\n- two\n")
    four = work / "004-draft-purge"
    _write(four / "runs" / "step.md", "STEP: review\nROUND: 1\nDEPTH: light\n")
    _write(
        four / "runs" / "session-start.jsonl",
        '{"session": "s-2", "role": "builder", "model": "sonnet", "effort": "medium"}\n',
    )
    bare = _change(repo, "006-draft-trim", 1, "build", "Draft trim")
    _write(bare / "runs" / "builder.sessions", "s-5\n")
    cards = _cards(repo)
    size = {name: cards[name]["size"] for name in
            ("001-reopen-drafts", "002-draft-history", "003-draft-export", "004-draft-purge",
             "006-draft-trim")}  # fmt: skip
    assert size == {
        "001-reopen-drafts": {"tier": 1, "requirements": 2, "depth": None, "model": None,
                              "effort": None},
        "002-draft-history": {"tier": 2, "requirements": None, "depth": None, "model": None,
                              "effort": None},
        "003-draft-export": {"tier": 2, "requirements": 3, "depth": None, "model": "opus",
                             "effort": "high"},
        "004-draft-purge": {"tier": 1, "requirements": None, "depth": "light", "model": "sonnet",
                            "effort": "medium"},
        "006-draft-trim": {"tier": 1, "requirements": None, "depth": None, "model": None,
                           "effort": None},
    }, size  # fmt: skip
    assert sdlc.run_records.SESSION_STARTS.as_posix() == "runs/session-start.jsonl"


@pytest.mark.portable
def test_quiet_follows_status_s_hours(repo, monkeypatch) -> None:
    """455 R17: `quiet_ago` is `touched_ago` once past `sdlc.QUIET_HOURS`, as `status` calls a
    change quiet, None before it, and True for a change nothing ever touched."""
    now = time.time()
    monkeypatch.setattr(sdlc, "QUIET_HOURS", 2)
    touched = {"001": now - 2 * 3600 - 600, "002": now - 3600, "003": None}
    monkeypatch.setattr(
        sdlc, "last_touched", lambda root, rec, trunk, statuses=None: touched.get(rec["id"])
    )
    cards = _cards(repo)
    assert abs(cards["001-reopen-drafts"]["quiet_ago"] - (2 * 3600 + 600)) < 60
    assert cards["002-draft-history"]["quiet_ago"] is None
    assert cards["003-draft-export"]["quiet_ago"] is True


@pytest.mark.portable
def test_a_waiting_card_says_how_long_it_has_waited(repo) -> None:
    """455 R7: a waiting card's `waited` counts from its hold's `SINCE:`, else its intent's
    `opened:` stamp, else its `created:` date, `waited_from` naming which; with none, no time."""
    held = _change(repo, "006-draft-trim", 1, "plan", "Draft trim")
    _write(held / "runs" / "held.md", "HELD: 001\nSINCE: 2026-11-18T08:00:00Z\n")
    opened = _change(repo, "007-draft-tags", 1, "plan", "Draft tags", "[1]")
    _intent_with(opened, "opened: 2026-11-19T10:00Z\n")
    bare = _change(repo, "008-draft-sort", 1, "plan", "Draft sort", "[1]")
    path = bare / "intent.md"
    _write(path, path.read_text(encoding="utf-8").replace("created: 2026-11-17\n", ""))
    now = datetime.now(UTC).timestamp()
    cards = _cards(repo)
    want = {
        "006-draft-trim": ("held", datetime(2026, 11, 18, 8, tzinfo=UTC)),
        "007-draft-tags": ("opened", datetime(2026, 11, 19, 10, tzinfo=UTC)),
        "002-draft-history": ("created", datetime(2026, 11, 17, tzinfo=UTC)),
    }
    for name, (source, since) in want.items():
        card = cards[name]
        assert card["waited_from"] == source, card
        assert abs(card["waited"] - (now - since.timestamp())) < 120, card
    assert cards["006-draft-trim"]["held_since"] == "2026-11-18T08:00:00Z"
    assert cards["008-draft-sort"]["waits_on"] == ["001"]
    assert (cards["008-draft-sort"]["waited"], cards["008-draft-sort"]["waited_from"]) == (
        None, None
    )  # fmt: skip
    assert "waited" not in cards["001-reopen-drafts"], "a card that waits on nothing"


@pytest.mark.portable
def test_typical_times_split_by_depth(repo) -> None:
    """455 R23: each sample is keyed by its change's review depth, its `runs/step.md`'s `DEPTH:`
    at the `Close` commit's parent, None without one; `<step>/<tier>` takes every sample and
    `<step>/<tier>/<depth>` that depth's alone, each from `MIN_CHANGES` changes or more, and a
    depthless sample never counts as light."""
    rows = [_row("builder", 60), _row("code", 30), _row("approver", 10)]
    light = [_row("builder", 60), _row("code", 10), _row("approver", 10)]
    for i, depth in enumerate(["light", "light", "light", "full", "full", None]):
        files = {"runs/step.md": f"STEP: done\nDEPTH: {depth}\n"} if depth else None
        _closed(repo, f"04{i}-draft-{i}", 1, light if depth == "light" else rows, files=files)
    samples = board.history_samples(repo, "main")
    assert set(samples[("review", 1, "light")]) == {"040-draft-0", "041-draft-1", "042-draft-2"}
    assert set(samples[("review", 1, None)]) == {"045-draft-5"}
    table = board.typical_times(repo, "main")
    assert table["review/1/light"] == {"seconds": 10, "samples": 3}
    assert "review/1/full" not in table, "two full changes give no figure"
    assert table["review/1"] == {"seconds": 20, "samples": 6}, "every sample, whatever its depth"
    assert not [k for k in table if k.endswith("/None")]


@pytest.mark.portable
def test_a_card_times_its_step_by_its_depth(repo) -> None:
    """455 R24, R18: a card times its step by `<step>/<tier>/<depth>` when its depth has a figure,
    else `<step>/<tier>`, and says which in `basis`: a build card's depth from `runs/step.md`, a
    landing card's from the same file, one with no depth the tier's."""
    history = {"review/2": {"seconds": 600, "samples": 7},
               "review/2/light": {"seconds": 300, "samples": 3},
               "land-review/1": {"seconds": 200, "samples": 5},
               "land-review/1/full": {"seconds": 100, "samples": 4}}  # fmt: skip
    folder = _run_at(repo, "review", since="2000-01-01T00:00:00Z")
    entry = {"stage": "build", "tier": 2, "built": [1], "decision": None, "stopped": None}
    start = board._since("2000-01-01T00:00:00Z")
    bare = board._progress(entry, folder, [], history, start + 60)
    assert (bare["typical"], bare["basis"]) == (
        600, {"samples": 7, "tier": 2, "depth": None, "window": board.WINDOW}
    )  # fmt: skip
    step = folder / sdlc.run_records.STEP
    _write(step, step.read_text(encoding="utf-8") + "DEPTH: light\n")
    deep = board._progress(entry, folder, [], history, start + 60)
    assert (deep["typical"], deep["basis"]["depth"], deep["basis"]["samples"]) == (300, "light", 3)
    _write(step, step.read_text(encoding="utf-8").replace("light", "full"))
    assert board._progress(entry, folder, [], history, start + 60)["basis"]["depth"] is None
    land = _landing_at(repo, "review")
    _write(land / "runs" / "step.md", "STEP: done\nDEPTH: full\n")
    found = board._land_progress({"stage": "shipped", "tier": 1}, land, [], history, start + 60)
    assert (found["typical"], found["basis"]) == (
        100, {"samples": 4, "tier": 1, "depth": "full", "window": board.WINDOW}
    )  # fmt: skip
    assert board._land_progress({"stage": "shipped", "tier": 1}, land, [], {}, 1e9)["basis"] is None


# ---------------------------------------------------------------- 455: the page


@needs_node
def test_the_subtitle_names_no_base_branch() -> None:
    """455 R3: the header's subtitle reads `<N> open`, a change waiting on close not counted, and
    the page never names the base branch."""
    changes = [_card("008", "building"), _card("009", "planned"),
               _card("010", "landing", stage="shipped"),
               _card("011", "landing", stage="dropped")]  # fmt: skip
    drive = 'render(input); return [$("totals").textContent, document.body.textContent];'
    totals, page = _run_page(drive, _state(*changes, trunk="trunk-of-drafts"))
    assert totals == "2 open" and "trunk-of-drafts" not in page, totals


@pytest.mark.portable
def test_a_strip_row_never_breaks_a_word() -> None:
    """455 R6: a strip row is one line: never wrapped, a word never broken, its cause cut short."""
    css, _ = _page_parts()
    row = re.search(r"(?m)^\.rows \.row \{([^}]*)\}", css).group(1)
    assert "overflow-wrap: anywhere" not in row and "white-space: nowrap" in row, row
    why = re.search(r"(?m)^\.rows \.row \.why \{([^}]*)\}", css).group(1)
    assert "text-overflow: ellipsis" in why and "overflow: hidden" in why, why


@needs_node
def test_a_waiting_row_ends_with_its_wait() -> None:
    """455 R7: a Waiting on others row ends with how long it has waited, from an `opened:` stamp
    as a time and from a `created:` date in whole days; with no time, nothing."""
    rows = _run_cards("waitingRows(input)", [
        {**CARD, "id": "018", "waits_on": ["005"], "held": None, "next": "plan mode",
         "waited": 3 * 86400 + 7200, "waited_from": "created"},
        {**CARD, "id": "019", "waits_on": ["005"], "held": None, "next": "plan mode",
         "waited": 125, "waited_from": "opened"},
    ])  # fmt: skip
    assert [_text(r) for r in _nodes(rows, "li")] == [
        "018 waits on 005 lands after 3d", "019 waits on 005 lands after 2m"
    ]  # fmt: skip
    waited = [n for n in _nodes(rows, "span") if n["attrs"].get("class") == "waited"]
    assert waited[0]["attrs"]["title"] == "waiting since it was created", waited


@needs_node
def test_a_waiting_row_says_why_in_plain_words() -> None:
    """455 R32: a Waiting on others row says why it waits in plain words, never the tags `held`
    or `depends_on`: a hold whose yes approved the run starts when they land, any other hold
    asks, and a change waiting only on its `depends_on:` lands after them."""
    rows = _run_cards("waitingRows(input)", [
        {**CARD, "id": "018", "waits_on": ["005"], "held": ["005"], "held_approves": "build",
         "next": "waits on 005", "waited": 7500, "waited_from": "held"},
        {**CARD, "id": "019", "waits_on": ["005"], "held": ["005"], "held_approves": None,
         "next": "waits on 005", "waited": 125, "waited_from": "held"},
        {**CARD, "id": "020", "waits_on": ["005", "007"], "held": None, "next": "plan mode",
         "waited": None, "waited_from": None},
    ])  # fmt: skip
    said = [_text(r) for r in _nodes(rows, "li")]
    assert said == [
        "018 waits on 005 paused · starts when they land 2h 5m",
        "019 waits on 005 paused · asks when they land 2m",
        "020 waits on 005, 007 lands after",
    ], said
    for words in said:
        assert not re.search(r"\b(held|depends_on)\b", words), words


def _rule(css: str, selector: str) -> str:
    found = re.search(rf"(?m)^{re.escape(selector)} \{{([^}}]*)\}}", css)
    assert found, selector
    return found.group(1)


@pytest.mark.portable
def test_a_cards_state_is_its_stripe_alone() -> None:
    """455 R11: each column's card rule is a 3px left stripe and no fill: red under Needs you,
    orange under Stalled, blue in Ready, the gate's teal-green in Landing."""
    css, _ = _page_parts()
    for column, colour in (("needs-you", "stop"), ("stalled", "stall"), ("ready", "accent"),
                           ("landing", "slot-gate")):  # fmt: skip
        rule = _rule(css, f".card.{column}")
        assert rule.strip() == f"border-left: 3px solid var(--{colour});", (column, rule)
    assert not re.search(r"\.card\.[\w-]+[^{]*\{[^}]*background: var\(--ready-bg\)", css)


AT = "2026-12-20T04:41:00+00:00"
WAY = "once you've done what it says, sdlc.py deployed 291"
DEPLOYS = {
    "running": {
        "change": "290-open-two", "state": "deploying", "command": "make deploy 290", "since": AT,
        "running": True, "train": False,
        "said": "290-open-two's deploy is running since 04:41 UTC: make deploy 290",
    },
    "crashed": {
        "change": "290-open-two", "state": "deploying", "command": "make deploy 290", "since": AT,
        "running": False, "train": False,
        "said": "290-open-two's close stopped before its deploy finished: rerun /sdlc:close 290",
    },
    "stopped": {
        "change": "291-open-three", "state": "stopped", "command": "make deploy 291", "since": AT,
        "running": False, "train": False, "exit": 77, "line": '{"run": "./admin.sh 291"}',
        "tail": {"stdout": ["set up", "<b>bold</b>", "SDLC-OWED: ./admin.sh 291"],
                 "stderr": ["warned", '{"run": "./admin.sh 291"}']},
        "said": f'291-open-three\'s deploy stopped (exit 77): {{"run": "./admin.sh 291"}}; {WAY}',
    },
    "never": {
        "change": "292-open-four", "state": "stopped", "command": "make deploy 292", "since": AT,
        "running": False, "train": False, "exit": None, "why": "the push was refused",
        "said": "292-open-four's deploy stopped (never ran: the push was refused); …",
    },
    "timed out": {
        "change": "293-open-five", "state": "stopped", "command": "make deploy 293", "since": AT,
        "running": False, "train": False, "exit": None, "line": "timed out after 1800s",
        "tail": {"stdout": ["migrating"], "stderr": []},
        "said": "293-open-five's deploy stopped (timed out): …",
    },
}  # fmt: skip


def _badge(tree) -> str:
    [badge] = [n for n in _nodes(tree, "span") if n["attrs"].get("class") == "badge"]
    return _text(badge)


@needs_node
@pytest.mark.parametrize(
    ("kind", "column", "words"),
    [
        ("running", "landing", "deploy · deploying"),
        ("crashed", "needs-you", "deploy · close stopped"),
        ("stopped", "needs-you", "deploy · stopped"),
        ("never", "needs-you", "deploy · stopped"),
    ],
)
def test_a_running_deploy_card_is_in_landing(kind: str, column: str, words: str) -> None:
    """488 R10: a running deploy's card takes Landing's stripe, its badge `deploy · deploying`,
    its summary its command and since when; every other deploy's stays in the attention band, as
    Needs you's; each is a button naming its change. `render()` puts the running ones in the
    Landing column and its count, and the rest first in the band's one gallery."""
    d = DEPLOYS[kind]
    got = _run_cards("deployCard(input)", d)
    assert got["tag"] == "button" and got["attrs"]["type"] == "button", got["attrs"]
    assert got["attrs"]["class"] == f"card deploy {column}", got["attrs"]
    assert got["attrs"]["data-deploy"] == d["change"]
    assert _badge(got) == words
    assert d["said"] in _text(got)
    drive = 'render(input); return [$("col-landing"), $("col-needs-you"), $("states")];'
    st = _state(_card("008", "landing"), _card("009", "needs-you"), deploys=[d])
    landing, band, states = _run_page(drive, st)
    going = [d["change"]] if d["running"] else []
    owed = [] if d["running"] else [d["change"]]
    assert _shown_cards(landing) == [*going, "008-change"]
    assert _shown_cards(band) == [*owed, "009-change"]
    counts = {a["attrs"]["data-col"]: _text(_nodes(a, "span")) for a in _nodes(states, "a")}
    assert _text(_classed(landing, "count")) == counts["landing"] == str(1 + len(going))
    assert counts["needs-you"] == str(1 + len(owed))


def _copies(tree) -> list[str]:
    return [n["attrs"]["data-copy"] for n in _nodes(tree, "button") if "data-copy" in n["attrs"]]


@needs_node
def test_a_stopped_deploy_drawer_shows_its_lines_and_the_way_on() -> None:
    """488 R10: a stopped deploy's drawer shows its command and how it ended (`exited <n>`, `never
    ran: <why>` or `timed out`), each stream's tail as printed, under its own label, then
    `sdlc.py deployed <NNN>` to copy and `/sdlc-factory:land` while a train holds it; a crashed
    close's says to rerun `/sdlc:close <NNN>` and copies it; a running one's names its command.
    No steps, no hint, no advice to fix anything, and no file list."""
    stopped = DEPLOYS["stopped"]
    view = _run_cards("deployView(input)", stopped)
    said = _text(view)
    assert "make deploy 291" in said and "exited 77" in said, said
    pres = [_text(p) for p in _nodes(view, "pre")]
    assert pres == ["\n".join(stopped["tail"]["stdout"]), "\n".join(stopped["tail"]["stderr"])]
    assert said.index("stdout") < said.index("stderr")
    assert _copies(view) == ["sdlc.py deployed 291"]
    assert not _nodes(view, "ol") and not any("data-path" in n["attrs"] for n in _nodes(view))
    trained = _run_cards("deployView(input)", {**stopped, "train": True})
    assert _copies(trained) == ["sdlc.py deployed 291", "/sdlc-factory:land"]
    never = _text(_run_cards("deployView(input)", DEPLOYS["never"]))
    assert "never ran: the push was refused" in never and "make deploy 292" in never, never
    assert "timed out" in _text(_run_cards("deployView(input)", DEPLOYS["timed out"]))
    crashed = _run_cards("deployView(input)", DEPLOYS["crashed"])
    assert "Rerun /sdlc:close 290" in _text(crashed)
    assert _copies(crashed) == ["/sdlc:close 290"]
    running = _run_cards("deployView(input)", DEPLOYS["running"])
    assert "make deploy 290" in _text(running) and _copies(running) == []
    assert "exit 77" in _text(_run_cards("deployMeta(input)", stopped))
    for d in DEPLOYS.values():
        for tree in (_run_cards("deployView(input)", d), _run_cards("deployCard(input)", d)):
            text = _text(tree)
            for word in ("Your steps", "Fix the deploy", "by hand"):
                assert word not in text, (word, d["change"])


WAITING_DEPLOY = {
    "change": "294-open-six", "state": "waiting", "command": "make deploy 294", "since": AT,
    "running": False, "train": False, "exit": 77, "line": "make: Error 77",
    "tail": {"stdout": ['{"command": "! make deploy -- 294"}'], "stderr": ["make: Error 77"]},
    "person_command": "! make deploy -- 294",
    "said": "294-open-six's deploy is waiting on you (exit 77): ! make deploy -- 294; once you've "
            "done it, sdlc.py deployed 294",
}  # fmt: skip


@needs_node
def test_a_waiting_deploy_card_and_drawer_say_its_yours() -> None:
    """516 R8: a deploy that handed the rest to the person is a card in the attention band, its
    badge `deploy · waiting on you`, never stopped; its drawer says it was handed to you and how
    it exited, shows the person's command as code to copy when there is one, then `sdlc.py
    deployed <NNN>`, and `/sdlc-factory:land` while a train holds it."""
    d = WAITING_DEPLOY
    got = _run_cards("deployCard(input)", d)
    assert got["attrs"]["class"] == "card deploy needs-you", got["attrs"]
    assert _badge(got) == "deploy · waiting on you"
    assert d["said"] in _text(got) and "stopped" not in _text(got), _text(got)
    view = _run_cards("deployView(input)", d)
    said = _text(view)
    assert "handed to you (exited 77)" in said, said
    assert "stopped" not in said and "its close stopped" not in said, said
    assert "! make deploy -- 294" in [_text(n) for n in _nodes(view, "code")]
    assert _copies(view) == ["! make deploy -- 294", "sdlc.py deployed 294"]
    bare = {k: v for k, v in d.items() if k != "person_command"}
    assert _copies(_run_cards("deployView(input)", bare)) == ["sdlc.py deployed 294"]
    trained = _run_cards("deployView(input)", {**d, "train": True})
    assert _copies(trained) == [
        "! make deploy -- 294", "sdlc.py deployed 294", "/sdlc-factory:land"
    ]  # fmt: skip
    meta = _run_cards("deployMeta(input)", d)
    assert "deploy · waiting on you" in _text(meta) and "exit 77" in _text(meta)


@pytest.mark.portable
def test_every_id_the_script_looks_up_is_in_the_markup() -> None:
    """525: each `$("<id>")` in the page's script names an id its markup has, so a renamed id fails
    here even where no test drives the line that looks it up."""
    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    _, script = _page_parts()
    ids = set(re.findall(r'\sid="([^"]+)"', page[page.index("<body>") : page.index("<script>")]))
    looked_up = set(re.findall(r'(?<![\w$])\$\("([^"]+)"\)', script))
    assert "d-yours" in looked_up, "the pattern reads the page's lookups"
    assert looked_up <= ids, f"no such id: {sorted(looked_up - ids)}"


@needs_node
def test_the_deploy_drawer_is_built_by_h() -> None:
    """463 R13: a click on a deploy card opens its drawer, with no file list and no Raw toggle, a
    tail line, the host's raw output, shown as text; a poll repaints it, saying so once the entry
    is gone, and naming no cause (501), since a rerun's exit 0 clears it too."""
    d = DEPLOYS["stopped"]
    states = [_state(deploys=ds) for ds in ([d], [{**d, "said": "its deploy moved"}], [])]
    drive = """
      const seen = () => ({
        shown: !$("drawer").hidden && !$("scrim").hidden, files: $("d-files").hidden,
        raw: $("d-raw").hidden, title: $("d-title").textContent, at: document.activeElement.id,
        head: $("drawer").querySelector(".d-head").textContent, doc: copyOf($("d-doc")),
      });
      render(input[0]);
      $("board").querySelector("[data-deploy]").click();
      const drawn = [seen()];
      for (const st of input.slice(1)) { render(st); drawn.push(seen()); }
      return drawn;
    """
    opened, moved, gone = _run_page(drive, states)
    assert {k: opened[k] for k in ("shown", "files", "raw", "title", "at")} == {
        "shown": True, "files": True, "raw": True, "title": "Deploy of 291-open-three",
        "at": "d-close",
    }, opened  # fmt: skip
    assert d["said"] in opened["head"] and "its deploy moved" in moved["head"]
    assert "<b>bold</b>" in _text(opened["doc"]) and not _nodes(opened["doc"], "b")
    assert _text(gone["doc"]) == "No open deploy for 291-open-three now."
    assert gone["title"] == "Deploy of 291-open-three" and d["said"] not in gone["head"]


@needs_node
def test_a_deploys_drawer_keeps_nothing_of_the_change_before_it() -> None:
    """525: a deploy's drawer opened after a change's shows none of that change's row."""
    drive = """
      render(input);
      openDrawer("008-change");
      const before = $("d-row").textContent;
      press("Escape");
      $("board").querySelector("[data-deploy]").click();
      return [before, $("d-row").textContent];
    """
    st = _state(_card("008", "building"), deploys=[DEPLOYS["stopped"]])
    before, after = _run_page(drive, st)
    assert before and after == "", (before, after)


@needs_node
def test_closing_a_deploys_drawer_returns_to_its_card() -> None:
    """463 R13: closing a deploy's drawer returns focus to the deploy's card."""
    drive = """
      render(input);
      $("board").querySelector('[data-deploy="291-open-three"]').click();
      press("Escape");
      return [$("drawer").hidden, $("scrim").hidden, document.activeElement.dataset.deploy];
    """
    st = _state(deploys=[DEPLOYS["never"], DEPLOYS["stopped"]])
    assert _run_page(drive, st) == [True, True, "291-open-three"]


@pytest.mark.portable
def test_icons_are_built_never_parsed() -> None:
    """455 R14: one SVG builder makes every SVG node by name in the SVG namespace and sets each
    attribute alone; every icon comes through `icon()` with a label; no sink is used."""
    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    _, script = _page_parts()
    builder = re.search(r"^function svgEl\(tag, attrs, \.\.\.children\) \{.*?^\}$", script,
                        re.S | re.M).group(0)  # fmt: skip
    assert "document.createElementNS(SVG_NS, tag)" in builder and "setAttribute" in builder
    assert script.count("createElementNS") == 1, "only the builder makes an SVG node"
    assert 'const SVG_NS = "http://www.w3.org/2000/svg";' in script
    outside = script.replace(builder, "")
    assert outside.count("svgEl(") == len(re.findall(r"\bsvgEl\(", outside)) and re.findall(
        r"\bsvgEl\(", re.search(r"^function icon\(name, label\) \{.*?^\}$", script,
                                re.S | re.M).group(0)), "icon() draws through it"  # fmt: skip
    calls = [m.start() for m in re.finditer(r"(?<![\w.])icon\(", script)]
    assert len(calls) > 5, calls
    for at in calls:
        if script[at - 9 : at] == "function ":
            continue
        depth, i, comma = 0, at + len("icon("), False
        while depth >= 0:
            ch = script[i]
            depth += ch in "([{"
            depth -= ch in ")]}"
            comma = comma or (ch == "," and depth == 0)
            i += 1
        assert comma, f"an icon with no label: {script[at:i]}"
    for sink in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval(",
                 "DOMParser", "createContextualFragment"):  # fmt: skip
        assert sink not in page, sink


@needs_node
def test_an_icon_is_an_svg_node_with_its_label() -> None:
    """455 R14: an icon is an `svg` in the SVG namespace, `role="img"` and labelled, its shapes
    SVG nodes too."""
    got = _run_cards('icon("copy", "copy")', None)
    assert got["ns"] == "http://www.w3.org/2000/svg" and got["tag"] == "svg"
    assert (got["attrs"]["role"], got["attrs"]["aria-label"]) == ("img", "copy")
    assert [k["tag"] for k in got["kids"]] == ["rect", "path"]
    assert all(k["ns"] == got["ns"] for k in got["kids"])


def _labels(tree) -> list[str]:
    return [n["attrs"]["aria-label"] for n in _nodes(tree, "svg")]


def _part(tree, cls: str) -> dict:
    found = [n for n in _nodes(tree) if n["attrs"].get("class") == cls]
    assert len(found) == 1, (cls, found)
    return found[0]


@needs_node
def test_a_cards_size_line_spells_out_each_icon() -> None:
    """455 R15: the size line's four icons, each labelled and titled in words, `–` for what isn't
    known yet; a card built by hand shows its tier and requirements alone."""
    known = {**CARD, "tier": 2, "size": {"tier": 2, "requirements": 3, "depth": "light",
                                         "model": "opus", "effort": "high"}}  # fmt: skip
    bare = {**CARD, "size": {"tier": 1, "requirements": None, "depth": None, "model": None,
                             "effort": None}}  # fmt: skip
    hand = {**bare, "mode": "manual", "size": {**bare["size"], "requirements": 2}}
    got = _run_cards("input.map(card)", [known, bare, hand])
    sizes = [_part(t, "size") for t in got]
    assert _labels(sizes[0]) == [
        "Tier 2",
        "3 requirements",
        "light review",
        "builder model opus, high effort",
    ], _labels(sizes[0])
    assert _text(sizes[0]) == "T23lightopus"
    assert [p["attrs"]["title"] for p in sizes[0]["kids"]] == _labels(sizes[0])
    assert _labels(sizes[1]) == [
        "Tier 1",
        "requirements not counted yet",
        "review depth not known yet",
        "builder not started yet",
    ]
    assert _text(sizes[1]) == "T1–––"
    assert _labels(sizes[2]) == ["Tier 1", "2 requirements"] and _text(sizes[2]) == "T12"
    meta = [n for n in _nodes(got[0]) if n["attrs"].get("class") == "meta"]
    assert all("intent" not in _text(m) and "T2" not in _text(m) for m in meta), "no documents"


@needs_node
def test_a_cards_foot_says_opened_run_cost_and_quiet() -> None:
    """455 R17: a factory card's foot reads `opened <age> · run <time> · $<usd>`, a hand-built
    card's `opened <age>`, and either adds `· quiet <age>`, or `· quiet` never touched; never
    `touched` or `API-equivalent`, which titles say. A landing's adds `landing <time>` beside
    its run's (849 R10), with a title, and its cost's title says more than a build's."""
    cost = {"usd": 2.04, "duration_ms": 600000, "by_role": {}, "by_model": {}, "runs": 3,
            "unknown": 0}  # fmt: skip
    fresh = {
        **CARD,
        "opened": "2026-12-16T09:00Z",
        "opened_ago": 3 * 86400 + 60,
        "run": {"elapsed": 4320},
        "cost": cost,
        "touched_ago": 60,
        "quiet_ago": None,
    }
    quiet = {**fresh, "touched_ago": 2 * 86400 + 30, "quiet_ago": 2 * 86400 + 30}
    never = {**fresh, "touched_ago": None, "quiet_ago": True}
    hand = {**fresh, "mode": "manual", "run": None, "cost": None}
    landing = {**fresh, "land_clock": {"since": "2026-12-19T09:00:00Z", "elapsed": 5400}}
    got = _run_cards("input.map(card)", [fresh, quiet, never, hand, landing])
    feet = [_text(_part(_part(t, "foot"), "foot-end")) for t in got]
    assert feet == ["opened 3d · run 1h 12m · $2.04", "opened 3d · run 1h 12m · $2.04 · quiet 2d",
                    "opened 3d · run 1h 12m · $2.04 · quiet", "opened 3d",
                    "opened 3d · run 1h 12m · landing 1h 30m · $2.04"], feet  # fmt: skip
    texts = [_text(t) for t in got]
    assert all("touched" not in t and "API-equivalent" not in t for t in texts), texts
    titles = {n["attrs"].get("class"): n["attrs"].get("title") for n in _nodes(got[0], "span")}
    assert titles["cost"] == "$2.04 API-equivalent · 10 min", titles
    assert "approver's decision" in titles["clock"] and "last touched 1m ago" in titles["clock"]
    assert titles["opened"] == "opened 2026-12-16T09:00Z"
    landed = {n["attrs"].get("class"): n["attrs"].get("title") for n in _nodes(got[4], "span")}
    assert landed["land-clock"] and landed["cost"] != titles["cost"], landed
    quiet_titles = [n["attrs"]["title"] for n in _nodes(_part(got[2], "foot"), "span")
                    if n["attrs"].get("class") == "quiet"]  # fmt: skip
    assert quiet_titles == ["never touched"], quiet_titles


@needs_node
def test_a_timed_step_says_its_typical_time_and_its_basis() -> None:
    """455 R18: a timed step reads `<elapsed> · ~<typical> typical`, its basis in the title,
    `<depth>-review` when the depth's figure was used; `estimate` is gone."""
    step = {
        "kind": "build",
        "fraction": 0.5,
        "elapsed": 16,
        "typical": 14,
        "steps": [],
        "early": None,
        "basis": {"samples": 5, "tier": 2, "depth": "light", "window": 20},
    }
    got = _run_cards("[progressNotes(input[0]), progressNotes(input[1])]",
                     [step, {**step, "basis": {**step["basis"], "depth": None}}])  # fmt: skip
    lines = [[n for n in parts if n["attrs"].get("class") == "meta"][0] for parts in got]
    assert [_text(n) for n in lines] == ["16s · ~14s typical"] * 2
    assert [n["attrs"]["title"] for n in lines] == [
        "median of 5 Tier 2 light-review changes, last 20 closed",
        "median of 5 Tier 2 changes, last 20 closed",
    ]


ROUND_ONE = {"round": 1, "built": True, "gate": "PASS",
             "reviews": {"code": {"verdict": "CHANGES", "changes": 2},
                         "test": {"verdict": "PASS", "changes": 0}},
             "verified": {"kept": 1, "dropped": 1}}  # fmt: skip


def _track(names: tuple[str, ...], at: int, label: str | None = None) -> list[dict]:
    return [
        {
            "name": n,
            "state": "done" if i < at else "todo" if i > at else "current",
            "label": label if i == at and label else n,
        }
        for i, n in enumerate(names)
    ]


PATCH_BUILDS = {"answers": ["D6"], "directions": ["R1"], "kept": ["land-1 code"]}


def _patch_row(k: int, built: bool, gate, state: str, reviews=(), why=None) -> dict:
    replies = {role: {"verdict": "PASS", "changes": 0} for role in reviews}
    return {"round": k, "built": built, "reviews": replies, "verified": None, "gate": gate,
            "state": state, "why": why, "builds": PATCH_BUILDS, "answers": None}  # fmt: skip


def _passes(*roles: str) -> dict:
    return {role: {"verdict": "PASS", "changes": 0} for role in roles}


def _rnd(n: int, gate="PASS", reviews=None, verified=None, built=True) -> dict:
    """A round's record as `card_reading()` gives it."""
    return {"round": n, "built": built, "gate": gate, "reviews": reviews or {},
            "verified": verified}  # fmt: skip


def _building(rnd: int, step: str, labels=None, gate=None) -> dict:
    """A build round's track at `step`, as `_progress()` gives it, each step's label its name but
    for `labels`; `gate`, its gate step as `_gate_as_recorded()` says a verdict other than PASS."""
    steps = _track(board.TRACK, board.AT[step], (labels or {}).get(step))
    for s in steps:
        s["label"] = (labels or {}).get(s["name"], s["label"])
        if s["name"] == "gate" and gate:
            s.update(state="todo", label=f"gate {gate}", verdict=gate)
        elif s["name"] == "gate" and s["state"] == "done":
            s["verdict"] = "PASS"
    return {"kind": "build", "round": rnd, "limit": 3, "step": step, "early": None,
            "steps": steps, "fraction": None, "elapsed": None}  # fmt: skip


def _landing(rnd, step: str, stopped: bool = False, **more: object) -> dict:
    """A landing's track at `step` (or stopped after it), as `_land_progress()` gives it."""
    at = board.LAND_AT[step]
    steps = []
    for i, name in enumerate(board.LAND_TRACK):
        state = "done" if i < at else "todo" if i > at else "stopped" if stopped else "current"
        steps.append({"name": name, "state": state,
                      "label": board.LAND_LABEL.get(step, name) if i == at else name})  # fmt: skip
    return {"kind": "land", "round": rnd, "limit": 3, "moves": 0, "step": "stop" if stopped
            else step, "after": step if stopped else None, "steps": steps, "early": None,
            "fraction": None, "elapsed": None, "stopped": stopped, "problems": [],
            **more}  # fmt: skip


ROUND_CASES = [
    pytest.param({**CARD, "rounds": [_rnd(1, reviews=_passes("code", "test"))], "built": [1],
                  "progress": _building(1, "approve", {"review": "reviews 2/2"})},
                 "B1", ["✓ build", "✓ gate", "✓ reviews 2/2"], set(), id="R1a"),
    pytest.param({**CARD, "rounds": [_rnd(1, reviews=_passes("code", "test"),
                                          verified={"kept": 0, "dropped": 1})], "built": [1],
                  "progress": _building(1, "approve", {"review": "reviews 2/2"})},
                 "B1", ["✓ build", "✓ gate", "✓ reviews 2/2", "✓ arbitrate"], set(), id="R1b"),
    pytest.param({**CARD, "rounds": [ROUND_ONE, _rnd(2, reviews=_passes("code"))], "built": [1, 2],
                  "progress": _building(2, "review", {"review": "mending code"})},
                 "B2", ["✓ build", "✓ gate", "now: mending code", "arbitrate", "rework"], set(),
                 id="R1c"),
    pytest.param({**CARD, "rounds": [ROUND_ONE, _rnd(2, reviews=_passes("code"))], "built": [1, 2],
                  "progress": _building(2, "review", {"review": "reviews 1/2"})},
                 "B2", ["✓ build", "✓ gate", "now: reviews 1/2", "arbitrate", "rework"], set(),
                 id="R1-reviewing"),
    pytest.param({**CARD, "rounds": [ROUND_ONE, _rnd(2, reviews=_passes("code"))], "built": [1, 2]},
                 "B1", ["✓ build", "✓ gate", "✓ reviews 2 · 1 asked for changes",
                        "✓ arbiter kept 1", "✓ rework"],
                 {"✓ reviews 2 · 1 asked for changes", "✓ arbiter kept 1"}, id="R2a"),
    pytest.param({**CARD, "stage": "shipped", "rounds": [_rnd(1, reviews=_passes("code"))],
                  "built": [1], "progress": _landing(1, "gate"), "land_rounds": []},
                 "B1", ["✓ build", "✓ gate", "✓ reviews 1"], set(), id="R2b"),
    pytest.param({**CARD, "rounds": [_rnd(1, gate=None)], "built": [1]},
                 "B1", ["✓ build", "gate –"], set(), id="R2c"),
    pytest.param({**CARD, "stage": "shipped", "rounds": [_rnd(1)], "progress": _landing(2, "ship"),
                  "land_rounds": [_rnd(1, gate=None, built=False)]},
                 "L1", None, set(), id="R3a"),
    pytest.param({**CARD, "stage": "shipped", "rounds": [_rnd(1)], "progress": _landing(2, "ship"),
                  "land_rounds": [_rnd(1, gate="FAIL", reviews=_passes("code"), built=False)]},
                 "L1", ["✗ gate", "✓ reviews 1"], {"✗ gate"}, id="R3b"),
    pytest.param({**CARD, "stage": "shipped", "rounds": [_rnd(1)], "progress": _landing(2, "ship"),
                  "land_rounds": [{**_rnd(1, gate="FAIL", built=False), "answered": 3}]},
                 "L1", ["✗ gate, then P3"], {"✗ gate, then P3"}, id="R6"),
    pytest.param({**CARD, "stage": "shipped", "rounds": [_rnd(1)],
                  "progress": _landing(1, "review", train="1 of 2"),
                  "land_rounds": [_rnd(1, gate=None, built=False)]},
                 "L1", ["now: review"], set(), id="R3c"),
    pytest.param({**CARD, "rounds": [_rnd(1, gate="FAIL", reviews=_passes("code"))], "built": [1],
                  "progress": _building(1, "review", {"review": "reviews 0/1"}, gate="FAIL")},
                 "B1", ["✓ build", "✗ gate", "now: reviews 0/1", "arbitrate", "rework"],
                 {"✗ gate"}, id="R5a"),
    pytest.param({**CARD, "stage": "test", "rounds": [_rnd(1)],
                  "patch_rounds": [_patch_row(1, True, "FAIL", "stopped", why="red three times"),
                                   _patch_row(2, True, "PASS", "done")]},
                 "P1", ["✓ build", "✗ gate", "stopped"], {"✗ gate", "stopped"}, id="R5b"),
    pytest.param({**CARD, "rounds": [_rnd(1, reviews=_passes("code"),
                                          verified={"kept": 2, "dropped": 0})], "built": [1]},
                 "B1", ["✓ build", "✓ gate", "✓ reviews 1", "✓ arbiter kept 2"],
                 {"✓ arbiter kept 2"}, id="R9a"),
]  # fmt: skip


@needs_node
@pytest.mark.parametrize(("c", "label", "cells", "orange"), ROUND_CASES)
def test_a_cards_rounds_are_one_block_of_rows(c, label, cells, orange) -> None:
    """455 R19, 849 R1, R2, R3, R5, R9: a card's rounds are one block of rows, `B<n>`, then
    `P<k>`, then `L<n>`, each step's state in words. A finished row draws only the steps its
    records show ran, and the round under way ticks only what ran, keeping its live step and the
    steps still to come; a landing row draws no grey step, and none at all with nothing left. A
    failed gate reads `✗ gate` in the failed state with a title and a label, and each orange cell
    says in words what sent work back."""
    got = _run_cards("roundRows(input)", {"land_rounds": [], "patch_rounds": [], **c})
    rows = {_cells(r)[0]: r for r in _nodes(got) if r["attrs"].get("class") == "round-row"}
    if cells is None:
        assert label not in rows, _cells(rows[label])
        return
    assert _cells(rows[label])[1] == cells, _cells(rows[label])
    spans = [n for n in rows[label]["kids"] if isinstance(n, dict)][1:]
    classes = {_text(n): n["attrs"]["class"].split() for n in spans}
    assert {t for t, k in classes.items() if "changes" in k or "failed" in k} == orange, classes
    for n in spans:
        if "failed" in n["attrs"]["class"].split():
            assert n["attrs"].get("title") and n["attrs"].get("aria-label"), n["attrs"]


LAND_RECORDED = [("gate", "✗ gate"), ("review", "✓ reviews 1"), ("arbitrate", "✓ arbitrate")]


def _land_cells(step: str, mark: str, drawn: bool) -> list[str]:
    """849 R7: the current landing row's cells with `mark` at its step's place on the track: in
    place of the gate, reviews or arbiter cell for those steps, else between them by the track's
    order; a patch round the train opened keeps the gate as recorded."""
    name = board.LAND_TRACK[board.LAND_AT[step]]
    kept = [(n, t) for n, t in LAND_RECORDED if drawn and (step == "patch" or n != name)]
    at = board.LAND_TRACK.index
    i = next((j for j, (n, _) in enumerate(kept) if at(n) > at(name)), len(kept))
    return [t for _, t in [*kept[:i], (name, mark), *kept[i:]]]


@needs_node
@pytest.mark.parametrize("step", list(board.LAND_AT))
def test_a_landing_marks_its_live_step_and_keeps_red_for_you(step) -> None:
    """849 R7, R8: a landing marks its live step, or its stop, in its current row alone, exactly
    once, in its place on the track: the round its track names, else its newest, else a row of
    its own holding the live cell alone. A stop, the landing's or a patch round's, is red only
    while the card needs the person, and a patch round's only while it is the newest; otherwise
    it is orange, still `stopped`."""
    older = _rnd(1, built=False)
    current = _rnd(2, gate="FAIL", reviews=_passes("code"), verified={"kept": 0, "dropped": 0},
                   built=False)  # fmt: skip
    # A train's `eject` is a stop of its own; every other step is live, or stopped after.
    stops = (True,) if step in sdlc.run_records.LAND_STOPS else (False, True)
    cases = [
        ({**CARD, "stage": "shipped", "column": column, "rounds": [_rnd(1)], "land_rounds": lands,
          "patch_rounds": [], "progress": _landing(rnd, step, stopped=stopped)}, row, bool(lands))
        for stopped in stops
        for rnd, lands, row in ((2, [older, current], "L2"), (None, [older, current], "L2"),
                                (None, [], "L1"))
        for column in ("needs-you", "landing")
    ]  # fmt: skip
    got = _run_cards("input.map(roundRows)", [c for c, *_ in cases])
    for (c, row, drawn), tree in zip(cases, got, strict=True):
        rows = {_cells(r)[0]: r for r in _nodes(tree) if r["attrs"].get("class") == "round-row"}
        stop = c["progress"]["stopped"]
        label = board.LAND_LABEL.get(step, board.LAND_TRACK[board.LAND_AT[step]])
        mark = f"{'stopped: ' if stop else 'now: '}{label}"
        assert _cells(rows[row])[1] == _land_cells(step, mark, drawn), (row, c["progress"]["round"],
                                                                   _cells(rows[row]))  # fmt: skip
        marks = {name: [n["attrs"]["class"].split() for n in r["kids"] if isinstance(n, dict)
                        and {"current", "stopped"} & set(n["attrs"].get("class", "").split())]
                 for name, r in rows.items()}  # fmt: skip
        assert [name for name, m in marks.items() if m] == [row], marks
        assert len(marks[row]) == 1, marks
        tone = "changes" in marks[row][0]
        assert tone == (stop and c["column"] != "needs-you"), (c["column"], marks[row])
    # A patch round's stop: red only on the newest round of a card that needs the person.
    patches = [_patch_row(1, True, "FAIL", "stopped", why="red"),
               _patch_row(2, True, "FAIL", "stopped", why="red")]  # fmt: skip
    cards = [{**CARD, "stage": "test", "column": col, "rounds": [], "land_rounds": [],
              "patch_rounds": patches} for col in ("needs-you", "landing")]  # fmt: skip
    for c, tree in zip(cards, _run_cards("input.map(roundRows)", cards), strict=True):
        ends = {_cells(r)[0]: [n for n in r["kids"] if isinstance(n, dict)][-1]["attrs"]["class"]
                for r in _nodes(tree) if r["attrs"].get("class") == "round-row"}  # fmt: skip
        red = c["column"] == "needs-you"
        assert ends == {"P1": "step stopped changes",
                        "P2": "step stopped" if red else "step stopped changes"}, ends  # fmt: skip


@needs_node
def test_a_rounds_cells_say_each_verdict_in_their_titles() -> None:
    """455 R19: the reviews' title names each verdict, the gate's its record; an under-way round's
    done reviews cell that sent work back says so in words (849 R9); one `→ now:` line ends the
    block."""
    c = {
        **CARD,
        "rounds": [ROUND_ONE, _rnd(2, reviews=_passes("code"))],
        "built": [1, 2],
        "land_rounds": [],
        "progress": _building(2, "review", {"review": "reviews 1/2"}),
    }
    got = _run_cards("roundRows(input)", c)
    cells = [(_text(n), n["attrs"].get("title")) for n in _nodes(got, "span")
             if n["attrs"].get("class", "").startswith("step ")]  # fmt: skip
    assert ("✓ reviews 2 · 1 asked for changes", "code: CHANGES 2, test: PASS") in cells, cells
    assert ("now: reviews 1/2", "code: PASS") in cells, cells
    assert [t for t in cells if t[0] == "✓ gate"] == [("✓ gate", "gate: PASS")] * 2, cells
    now = [_text(n) for n in _nodes(got) if n["attrs"].get("class") == "now-line"]
    assert now == ["→ now: reviews 1/2"], now
    arbitrating = {**c, "rounds": [ROUND_ONE], "built": [1], "progress": _building(1, "arbitrate")}
    said = _tones(_run_cards("roundRows(input)", arbitrating))
    assert said["✓ review · 1 asked for changes"] == "step done changes", said


@needs_node
def test_the_drawer_shows_a_rounds_table() -> None:
    """455 R20, 849 R12: the drawer's rounds table: `B<n>`, then each patch round's `P<k>`, then
    `L<n>` down, the gate, each reviewer seen and the arbiter across, each cell its verdict, a
    `FAIL` in the changes tone; with a patch round, an `end` column saying how each ended; none
    for a run with no rounds."""
    land = {
        "round": 1,
        "built": False,
        "gate": "FAIL",
        "verified": None,
        "reviews": {"code": {"verdict": "CHANGES", "changes": 1}},
    }
    patches = [_patch_row(1, True, "FAIL", "stopped", why="the gate was red three times"),
               _patch_row(2, True, "PASS", "done", ["code"])]  # fmt: skip
    got = _run_cards("input.map(roundsTable)", [
        {**CARD, "rounds": [ROUND_ONE], "land_rounds": [land]},
        {**CARD, "rounds": [], "land_rounds": []},
        {**CARD, "rounds": [ROUND_ONE], "land_rounds": [land], "patch_rounds": patches},
    ])  # fmt: skip
    assert got[1] is None
    rows = [[_text(c) for c in r["kids"]] for r in _nodes(got[0], "tr")]
    assert rows == [["round", "gate", "code", "test", "arbiter"],
                    ["B1", "PASS", "CHANGES 2", "PASS", "kept 1 · dropped 1"],
                    ["L1", "FAIL", "CHANGES 1", "–", "–"]], rows  # fmt: skip
    # 849 R12: a row for each patch round between the build's and the landing's, and an `end`.
    rows = [[_text(c) for c in r["kids"]] for r in _nodes(got[2], "tr")]
    assert rows == [["round", "gate", "code", "test", "arbiter", "end"],
                    ["B1", "PASS", "CHANGES 2", "PASS", "kept 1 · dropped 1", "–"],
                    ["P1", "FAIL", "–", "–", "–", "stopped: the gate was red three times"],
                    ["P2", "PASS", "PASS", "–", "–", "done"],
                    ["L1", "FAIL", "CHANGES 1", "–", "–", "–"]], rows  # fmt: skip
    fails = [c["attrs"].get("class") for r in _nodes(got[2], "tr") for c in r["kids"]
             if _text(c) == "FAIL"]  # fmt: skip
    assert fails == ["changes", "changes"], fails


CLEAN_ROUND = {"round": 2, "built": True, "gate": "PASS",
               "reviews": {"code": {"verdict": "PASS", "changes": 0},
                           "test": {"verdict": "PASS", "changes": 0}},
               "verified": {"kept": 0, "dropped": 0}}  # fmt: skip


def _tones(tree) -> dict[str, str]:
    """Each step cell's text and class, by its text."""
    return {_text(n): n["attrs"]["class"] for n in _nodes(tree, "span")
            if n["attrs"].get("class", "").startswith("step ")}  # fmt: skip


@needs_node
def test_a_round_that_sent_work_back_takes_the_changes_tone() -> None:
    """568: a past round whose reviewer said CHANGES has its reviews cell in the changes tone, and
    its arbitrate cell when the arbiter kept anything, each saying so in words (849 R9); a clean
    round stays as it was. A landing round, a patch round and the round under way's done
    reviews cell read the same; in the drawer's table a CHANGES cell and a kept arbiter take the
    tone."""
    rows = _run_cards(
        "[pastRow(input[0], 'B1', true), pastRow(input[1], 'B2', false),"
        " pastRow(input[0], 'L1', false)]",
        [ROUND_ONE, CLEAN_ROUND],
    )
    sent, clean, land = (_tones(r) for r in rows)
    assert sent["✓ reviews 2 · 1 asked for changes"] == "step done changes", sent
    assert sent["✓ arbiter kept 1"] == "step done changes", sent
    assert sent["✓ gate"] == "step done", sent
    assert clean == {"✓ build": "step done", "✓ gate": "step done",
                     "✓ reviews 2": "step done", "✓ arbitrate": "step done"}, clean  # fmt: skip
    assert (
        land["✓ reviews 2 · 1 asked for changes"]
        == land["✓ arbiter kept 1"]
        == ("step done changes")
    ), land
    patch = {**ROUND_ONE, "state": "done", "why": None, "builds": PATCH_BUILDS}
    patched = _run_cards(
        "[patchRow(input[0], 'P1', null), patchRow(input[1], 'P2', null)]",
        [patch, {**patch, **CLEAN_ROUND}],
    )
    assert _tones(patched[0])["✓ reviews 2 · 1 asked for changes"] == "step done changes"
    assert _tones(patched[1])["✓ reviews 2"] == "step done"
    build = {"kind": "build", "round": 1, "limit": 3, "step": "arbitrate", "early": None,
             "steps": _track(board.TRACK, 3), "fraction": None, "elapsed": None}  # fmt: skip
    now = _run_cards(
        "[roundRows(input[0]), roundRows(input[1])]",
        [{**CARD, "rounds": [r], "progress": build, "land_rounds": []}
         for r in (ROUND_ONE, {**CLEAN_ROUND, "round": 1})],
    )  # fmt: skip
    assert _tones(now[0])["✓ review · 1 asked for changes"] == "step done changes", _tones(now[0])
    assert _tones(now[1])["✓ review"] == "step done", _tones(now[1])
    table = _run_cards("roundsTable(input)", {**CARD, "rounds": [ROUND_ONE, CLEAN_ROUND],
                                              "land_rounds": []})  # fmt: skip
    cells = [[(_text(c), c["attrs"].get("class")) for c in r["kids"]] for r in _nodes(table, "tr")]
    assert cells[1:] == [
        [("B1", None), ("PASS", None), ("CHANGES 2", "changes"), ("PASS", None),
         ("kept 1 · dropped 1", "changes")],
        [("B2", None), ("PASS", None), ("PASS", None), ("PASS", None),
         ("kept 0 · dropped 0", None)],
    ], cells  # fmt: skip


@needs_node
def test_a_machine_wait_is_one_line() -> None:
    """455 R21: a card's machine wait is one line, no box: an hourglass, `#<place> · <weight>
    slots ·`, the cause's icon and the wait, the whole wait in words its title."""
    got = _run_cards("[machineWait(input[0]), machineWait(input[1])]", [
        {"place": 1, "kind": "gate", "weight": 3, "waited": 125, "cause": "memory"},
        {"place": 2, "kind": "agent", "weight": 1, "waited": 30, "cause": "odd"},
    ])  # fmt: skip
    assert got[0]["attrs"] == {
        "class": "machine-wait",
        "title": "waiting for the machine: place 1 · gate · 2m · memory pressure",
    }
    assert _text(got[0]) == "#1 · 3 slots ·2m"
    assert _labels(got[0]) == ["waiting for the machine", "memory pressure"]
    assert _labels(got[1]) == ["waiting for the machine", "cause unknown"]
    assert _text(got[1]) == "#2 · 1 slot ·30s"
    # 665 R14: which wait it is, where the card is given it, in place of the cause's words; the
    # icon still the cause's.
    [said] = _run_cards("[machineWait(input)]", {
        "place": 1, "kind": "gate", "weight": 3, "waited": 125, "cause": "memory",
        "said": "behind 661 in line",
    })  # fmt: skip
    assert (
        said["attrs"]["title"]
        == "waiting for the machine: place 1 · gate · 2m · behind 661 in line"
    )
    assert _labels(said) == ["waiting for the machine", "memory pressure"]


@needs_node
def test_a_queue_row_says_which_wait() -> None:
    """665 R14: a Machine strip row shows which wait it is and its step's words after its kind,
    and its hover why it is urgent and the wait in full; a card's wait carries the row's words.
    A row with none of them reads as before."""
    rows = [{**QUEUED[0], "level": "urgent", "urgent_by": "aged", "step": "round check",
             "said": "gates' turn held by 657's landing gate"},
            {**QUEUED[0], "change": "004-x", "level": "normal", "urgent_by": None, "step": None,
             "said": "deciding"}]  # fmt: skip
    strip = _run_cards("gateQueue(input.q, input.m, input.now)",
                       {"q": rows, "m": MACHINE, "now": READ_AT})  # fmt: skip
    got = [n for n in _nodes(strip, "li") if n["attrs"].get("class") == "row"]
    assert [_text(r) for r in got] == [
        "1. 003 gate round check · gates' turn held by 657's landing gate · waited 2m",
        "2. 004 gate · deciding · waited 2m",
    ], [_text(r) for r in got]
    assert got[0]["attrs"]["title"] == (
        "3 slots · urgent (aged) · 1 change waiting on it · 003-draft-export · "
        "gates' turn held by 657's landing gate"
    )
    assert got[1]["attrs"]["title"].startswith("3 slots · normal · "), got[1]["attrs"]
    cards = [{"change": "003-draft-export"}]
    board._mark_machine_waits(cards, [{**rows[0], "kind": "gate", "cause": "slots"}])
    assert cards[0]["machine_wait"]["said"] == "gates' turn held by 657's landing gate"


@needs_node
def test_no_card_shows_the_decision_pill() -> None:
    """455 R22, 457 R9, R13: a READY or ESCALATE card at `test` shows no decision badge, and
    neither does the drawer's head: its pills are its mode and its column alone."""
    cards = [
        {**CARD, "stage": "test", "column": "ready", "decision": "READY"},
        {**CARD, "stage": "test", "column": "needs-you", "decision": "ESCALATE"},
    ]
    got, heads = _run_cards("[input.map(card), input.map(drawerHead)]", cards)
    badges = [_text(n) for t in got for n in _nodes(t, "span")
              if n["attrs"].get("class", "").startswith("badge")]  # fmt: skip
    assert badges == ["factory", "factory"], badges
    assert all("READY" not in _text(t) and "ESCALATE" not in _text(t) for t in got)
    pills = [[_text(n) for n in h["meta"] if n["attrs"].get("class") == "d-pill"] for h in heads]
    assert pills == [["factory", "ready"], ["factory", "needs you"]], pills
    said = [_text([*h["meta"], *h["under"]]) for h in heads]
    assert all("READY" not in t and "ESCALATE" not in t for t in said), said


SEED_ROWS = [
    {"id": "2026-11-02-1", "kind": "bug", "severity": "high", "title": "Drafts lose their title",
     "theme": "drafts", "age_days": 3, "issues": [], "after": [], "group": "ready",
     "command": "/sdlc:intent 2026-11-02-1"},
    {"id": "2026-11-05-1", "kind": "bug", "severity": None, "title": "Saving twice",
     "theme": "drafts", "age_days": 1, "issues": [], "after": [], "group": "decide",
     "command": "/sdlc:intent 2026-11-05-1"},
    {"id": "2026-11-01-1", "kind": "idea", "title": "Reopen saved drafts", "theme": "drafts",
     "age_days": 5, "issues": [], "after": [], "group": "ready",
     "command": "/sdlc:intent 2026-11-01-1"},
    {"id": "2026-11-04-1", "kind": "nit", "cost": "S", "title": "Name the draft helper",
     "theme": "drafts", "age_days": 2, "issues": [], "after": [], "group": "ready",
     "command": "/sdlc:intent pay down the [drafts] nits"},
]  # fmt: skip
WAITING_ROW = {"id": "2026-11-03-1", "kind": "bug", "severity": "low", "title": "Document it",
               "age_days": 4, "issues": [], "after": ["Reopen saved drafts"]}  # fmt: skip


@needs_node
def test_a_seed_row_leads_with_its_kind() -> None:
    """455 R25: a register row leads with a tinted kind pill and its icon, a bug's severity beside
    its word; the id follows, muted; the meta line no longer says `severity`."""
    got = _run_cards("[...input.map((r) => seedRow(r, null))]", [*SEED_ROWS, WAITING_ROW])
    rows = [*SEED_ROWS, WAITING_ROW]
    pills = [_part(t, f"kind {r['kind']}") for t, r in zip(got, rows, strict=True)]
    assert [_text(p) for p in pills] == ["bug · high", "bug", "idea", "nit", "bug · low"]
    assert [_labels(p) for p in pills] == [["bug"], ["bug"], ["idea"], ["nit"], ["bug"]]
    assert _text(got[0]).startswith("bug · high 2026-11-02-1 Drafts lose their title"), _text(
        got[0]
    )
    assert _text(_part(got[0], "seed-id")) == "2026-11-02-1"
    assert all("severity" not in _text(t) for t in got), [_text(t) for t in got]
    assert "cost S" in _text(got[3])


@needs_node
def test_every_ready_row_has_one_copy_button() -> None:
    """455 R27: each row's command, and the Next up box's, is marked as one and followed by one
    copy button, labelled `Copy command`, an icon its only content; a waiting row has none."""
    reg = {"groups": [{"theme": "drafts", "items": SEED_ROWS, "command": None,
                       "waiting": [WAITING_ROW]}], "next": SEED_ROWS[0]}  # fmt: skip
    got = _run_cards("(seedFilter = 'all', seedsView(input))", reg)
    buttons = [n for n in _nodes(got, "button") if n["attrs"].get("class") == "copy"]
    assert len(buttons) == len(SEED_ROWS) + 1, len(buttons)
    for b in buttons:
        assert (b["attrs"]["aria-label"], b["attrs"]["title"]) == ("Copy command", "Copy command")
        assert [k["tag"] for k in b["kids"]] == ["svg"] and _text(b) == "", b
    commands = sorted(b["attrs"]["data-copy"] for b in buttons)
    assert commands == sorted([r["command"] for r in SEED_ROWS] + [SEED_ROWS[0]["command"]])
    rows = [n for n in _nodes(got, "li") if "seed-row" in n["attrs"].get("class", "")]
    waiting = [r for r in rows if "2026-11-03-1" in _text(r)]
    assert waiting and not _nodes(waiting[0], "button"), "a waiting row has nothing to copy"
    cmds = [n for n in _nodes(got, "div") if n["attrs"].get("class") == "next cmd"]
    assert len(cmds) == len(buttons) and all(_nodes(c, "code") for c in cmds)


@needs_node
def test_a_theme_heading_counts_what_the_filter_shows() -> None:
    """455 R28: each theme's heading shows, muted, how many of its seeds the filter in force
    shows, and the count follows the filter."""
    reg = {"groups": [{"theme": "drafts", "items": [*SEED_ROWS, {**SEED_ROWS[2], "id": "x",
                                                                "taken_by": "009-tidy"}],
                       "command": None, "waiting": [WAITING_FREE], "held": [HELD_ROW]}],
           "next": None}  # fmt: skip
    got = _run_cards("[seedsView(input), (seedFilter = 'in-progress', seedsView(input)), "
                     "(seedFilter = 'all', seedsView(input))]", reg)  # fmt: skip
    heads = [[(_text(h4), _part(h4, "n")) for h4 in _nodes(view, "h4")] for view in got]
    assert [[t for t, _ in hs] for hs in heads] == [["drafts 5"], ["drafts 2"], ["drafts 7"]]
    assert heads[1][0][1]["attrs"]["title"] == "2 shown"


def _seed_rows(view) -> dict[str, dict]:
    """Each seed row a view draws, by its id."""
    lis = [n for n in _nodes(view, "li") if "seed-row" in n["attrs"].get("class", "")]
    return {_text(_part(li, "seed-id")): li for li in lis}


@needs_node
def test_the_drawer_opens_on_what_has_not_started(repo, monkeypatch) -> None:
    """675 R7: three filters, Not started, In progress and All, the drawer opening on the first,
    each pill counted, Not started's the Seeds button's and the first two adding up to All's; a
    waiting seed is Not started, a nit an open change takes in and a seed a draft holds In
    progress, each saying what holds it with no command to copy; a free row keeps its own."""
    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
    _register(repo)
    _write(
        repo / ".sdlc" / "work" / "009-tidy" / "intent.md",
        "---\nid: 009\nslug: tidy\ntier: 1\nstage: build\ncreated: 2026-11-06\n"
        "updated: 2026-11-06\n---\n\n# 009 — tidy\n\n## Approach\n\n"
        "Nits taken in: 2026-11-04-1.\n",
    )
    _seed_folder(repo, "2026-11-01-1")
    reg = board.state(repo)["register"]
    assert reg["count"] == 3, reg["count"]
    opened, going = _run_cards(
        "[seedsView(input), (seedFilter = 'in-progress', seedsView(input))]", reg
    )
    pills = [n for n in _nodes(opened, "button") if "data-filter" in n["attrs"]]
    assert [p["attrs"]["data-filter"] for p in pills] == ["not-started", "in-progress", "all"]
    assert [_text(p) for p in pills] == ["Not started 3", "In progress 2", "All 5"], pills
    assert [p["attrs"]["aria-pressed"] for p in pills] == ["true", "false", "false"]
    assert sorted(_seed_rows(opened)) == ["2026-11-02-1", "2026-11-03-1", "2026-11-05-1"]
    shown = _seed_rows(going)
    assert sorted(shown) == ["2026-11-01-1", "2026-11-04-1"], sorted(shown)
    for seed, holder in (("2026-11-01-1", "seed 2026-11-01-1's draft"),
                         ("2026-11-04-1", "009-tidy")):  # fmt: skip
        assert f"held by {holder}" in _text(shown[seed]), _text(shown[seed])
        assert not _nodes(shown[seed], "button"), "a taken row has nothing to copy"
    assert _nodes(_seed_rows(opened)["2026-11-02-1"], "button"), "a free row keeps its copy"


HELD_ROW = {"id": "2026-11-06-1", "kind": "idea", "title": "Sync drafts", "age_days": 2,
            "issues": [], "after": [], "severity": None, "taken_by": "009-sync",
            "waits_on": []}  # fmt: skip
WAITING_FREE = {**WAITING_ROW, "taken_by": None, "waits_on": ["2026-11-01-1"]}


@needs_node
def test_a_waiting_row_sits_in_its_theme_and_says_what_it_waits_on() -> None:
    """675 R8: a waiting row sits in its theme's group under Not started and All, says `waits on
    <ids>` in place of a command and has no copy button; there is no Waiting section."""
    reg = {"groups": [{"theme": "drafts", "items": [SEED_ROWS[0]], "command": None,
                       "waiting": [WAITING_FREE], "held": []}], "next": SEED_ROWS[0]}  # fmt: skip
    for view in _run_cards("[seedsView(input), (seedFilter = 'all', seedsView(input))]", reg):
        [group] = _classed(view, "seed-group")
        row = _seed_rows(group)["2026-11-03-1"]
        assert "waits on 2026-11-01-1" in _text(row), _text(row)
        assert not _nodes(row, "button"), "a waiting row has nothing to copy"
        assert not _classed(view, "seed-waiting"), "no Waiting section"


@needs_node
def test_a_held_row_says_what_holds_it_under_in_progress_and_all() -> None:
    """675 R9: under In progress and All each held row, a change's, a draft's on a waiting seed
    or a nit taken in, says `held by <what>`, never `waits on`, with no copy button; under In
    progress no theme offers its `as one change` command."""
    nit = {**SEED_ROWS[3], "taken_by": "011-tidy"}
    drafted = {**WAITING_FREE, "taken_by": "seed 2026-11-03-1's draft"}
    tagged = {**HELD_ROW, "id": "2026-11-07-1", "taken_by": "tagged [building]"}
    reg = {"groups": [{"theme": "drafts", "items": [SEED_ROWS[0], SEED_ROWS[2], nit],
                       "command": "/sdlc:intent 2026-11-02-1 2026-11-01-1",
                       "waiting": [drafted], "held": [HELD_ROW, tagged]}],
           "next": SEED_ROWS[0]}  # fmt: skip
    going, every = _run_cards("[(seedFilter = 'in-progress', seedsView(input)), "
                              "(seedFilter = 'all', seedsView(input))]", reg)  # fmt: skip
    want = {"2026-11-04-1": "011-tidy", "2026-11-03-1": "seed 2026-11-03-1's draft",
            "2026-11-06-1": "009-sync", "2026-11-07-1": "tagged [building]"}  # fmt: skip
    assert sorted(_seed_rows(going)) == sorted(want), sorted(_seed_rows(going))
    for view in (going, every):
        rows = _seed_rows(view)
        for seed, holder in want.items():
            said = _text(rows[seed])
            assert f"held by {holder}" in said and "waits on" not in said, said
            assert not _nodes(rows[seed], "button"), "a held row has nothing to copy"
    assert "as one change" not in _text(going), "nothing to take as one change"
    assert "as one change" in _text(every)


@needs_node
def test_an_unranked_row_says_so() -> None:
    """675 R10: a Not started row in the `decide` group with no `Priority:` line carries an
    `unranked` tag; a ranked row, a `priority low` one, a nit and a held one carry none."""
    low = {**SEED_ROWS[1], "id": "2026-11-08-1", "priority": "low"}
    held = {**SEED_ROWS[1], "id": "2026-11-09-1", "taken_by": "009-sync"}
    rows = [SEED_ROWS[1], SEED_ROWS[0], low, SEED_ROWS[3], held, WAITING_FREE]
    got = _run_cards("[...input.map((r) => seedRow(r, null))]", rows)
    tags = [[_text(n) for n in _classed(row, "unranked")] for row in got]
    assert tags == [["unranked"], [], [], [], [], []], tags


@needs_node
def test_the_empty_filters_say_why() -> None:
    """675 R13: Not started, with every open seed held, says nothing is left to start and points
    to In progress; In progress, with nothing held, says nothing is in progress; an empty
    register says it has no open seeds under every filter."""
    held = {**SEED_ROWS[0], "taken_by": "009-tidy"}
    every_held = {"groups": [{"theme": "drafts", "items": [held], "command": None,
                              "waiting": [], "held": [HELD_ROW]}], "next": None}  # fmt: skip
    none_held = {"groups": [{"theme": "drafts", "items": [SEED_ROWS[0]], "command": None,
                             "waiting": [WAITING_FREE], "held": []}], "next": None}  # fmt: skip
    empty = {"groups": [], "next": None}
    got = _run_cards(
        "[seedsView(input.a), (seedFilter = 'in-progress', seedsView(input.b)),"
        " ...['not-started', 'in-progress', 'all'].map((k) => (seedFilter = k,"
        " seedsView(input.empty)))]",
        {"a": every_held, "b": none_held, "empty": empty},
    )
    said = [[_text(n) for n in _classed(view, "empty")] for view in got]
    assert said == [["nothing left to start: In progress shows what holds each open seed"],
                    ["nothing in progress"], ["no open seeds"], ["no open seeds"],
                    ["no open seeds"]], said  # fmt: skip


@needs_node
def test_the_filter_picked_holds_across_polls_and_reopens() -> None:
    """661, 675 R12: the drawer opens on Not started; the filter the person picks holds when a
    poll repaints the drawer and when it is closed and opened again, and focus stays on it."""
    st = _state(_card("008", "designing"), register=_reg())
    polled = _state(_card("008", "designing"), register={**_reg(), "count": 2})
    drive = """
      const pressed = () => $("d-doc").querySelector('[aria-pressed="true"]').dataset.filter;
      render(input.st);
      $("seeds").click();
      const first = pressed();
      $("d-doc").querySelector('[data-filter="in-progress"]').click();
      render(input.polled);
      const poll = pressed();
      const focused = document.activeElement.dataset.filter;
      $("d-close").click();
      $("seeds").click();
      return [first, poll, focused, pressed()];
    """
    got = _run_page(drive, {"st": st, "polled": polled})
    assert got == ["not-started", "in-progress", "in-progress", "in-progress"], got


def _luminance(colour: str) -> float:
    channels = [int(colour[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def _contrast(a: str, b: str) -> float:
    hi, lo = sorted((_luminance(a), _luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


@pytest.mark.portable
def test_the_new_colours_meet_contrast() -> None:
    """455 R29: in light, the system's dark and the chosen dark, each kind pill's text on its tint
    meets 4.5:1 and each stripe colour 3:1 against `--panel` (WCAG's ratio)."""
    css, _ = _page_parts()
    blocks = [
        re.search(r"(?m)^:root \{(.*?)\}", css, re.S).group(1),
        re.search(r':root:not\(\[data-theme="light"\]\) \{(.*?)\}', css, re.S).group(1),
        re.search(r':root\[data-theme="dark"\] \{(.*?)\}', css, re.S).group(1),
    ]
    for block in blocks:
        props = dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", block))
        for kind in ("bug", "idea", "nit"):
            ratio = _contrast(props[f"kind-{kind}"], props[f"kind-{kind}-bg"])
            assert ratio >= 4.5, (kind, ratio)
        for stripe in ("stop", "stall", "accent", "slot-gate"):
            ratio = _contrast(props[stripe], props["panel"])
            assert ratio >= 3, (stripe, ratio)


# ---------------------------------------------------------------- answers the build doesn't follow


def _vouch(repo: Path, folder: Path, rel: str, text: str) -> None:
    """Record `rel` written in change `folder`, vouched in the records ledger as the script does."""
    records = sdlc.run_records
    _write(folder / rel, text)
    with (repo / ".git" / records.RECORDS_LEDGER).open("a", encoding="utf-8", newline="\n") as f:
        f.write(records.ledger_line(folder.name, rel, text))


def _unbuilt_ready(repo: Path, name: str) -> Path:
    """A READY at `test` whose reviewer's default the person answered otherwise at decide."""
    folder = _worktree(repo, name, 2, "test", commit=["src/ready.py"], factory=True)
    _write(folder / "build" / "round-1.md", "Built.\n\n## Evidence\n\n$ ./check.sh\nexit: 0\n")
    _write(folder / "reviews" / "round-1" / "code.md", "VERDICT: PASS\n")
    _write(folder / "decision.md", "DECISION: READY\n\nIt does what the spec says.\n")
    _write(folder / "decisions.md", "# Decisions\n\n"
           "- [x] D1 (code round 1, default): page at 50 → decided: 100\n")  # fmt: skip
    return folder


@pytest.mark.portable
def test_unbuilt_answers_send_a_ready_and_an_escalate_to_needs_you(
    repo, monkeypatch, capsys
) -> None:
    """456 R5: at `test`, an answer the build doesn't follow is `build answers D<n>` for a READY
    and an ESCALATE alike, so neither is Ready nor answered; a patch round running silences it
    and makes the column Building; a stopped one is `patch round <k> stopped: <why>`. `status`
    reads the same needs."""
    ready = _unbuilt_ready(repo, "050-ready-unbuilt")
    esc = _escalated(repo, "051-esc-unbuilt", "test", commit=["src/esc.py"])
    _write(
        esc / "decisions.md", TICKED + "- [x] D12 (code round 1, blocking): Bold? → decided: no\n"
    )
    cards = _cards(repo)
    for name, ids in (("050-ready-unbuilt", "D1"), ("051-esc-unbuilt", "D12")):
        card = cards[name]
        assert card["needs"] == [f"build answers {ids}"], card["needs"]
        assert (card["column"], card["answered"]) == ("needs-you", False), card
    _, a = _status(repo, monkeypatch, capsys)
    seen = {r["dir"].rsplit("/", 1)[-1]: r for r in a["changes"]}
    assert seen["050-ready-unbuilt"]["needs"] == ["build answers D1"]
    assert seen["051-esc-unbuilt"]["needs"] == ["build answers D12"]

    _vouch(repo, ready, "build/patch-1.ask.md", "ANSWER: D1\nBASE-TREE: " + "a" * 40 + "\n")
    card = _cards(repo)["050-ready-unbuilt"]
    assert (card["column"], card["needs"]) == ("building", []), card
    assert card["next"].startswith("the factory is patching it, in patch round 1"), card["next"]
    unvouched = "build/patch-2.ask.md"
    _write(ready / unvouched, "ANSWER: D1\n")
    assert _cards(repo)["050-ready-unbuilt"]["patch"]["round"] == 1, "an unvouched ask opens none"

    _vouch(repo, ready, "build/patch-1.stop.md", "STOP\nWHY: the gate was red three times\n")
    card = _cards(repo)["050-ready-unbuilt"]
    assert card["needs"] == [
        "patch round 1 stopped: the gate was red three times",
        "build answers D1",
    ], card["needs"]
    assert card["column"] == "needs-you"


@pytest.mark.portable
def test_the_card_names_its_unbuilt_answers(repo) -> None:
    """456 R6: the card's row reads `Answers not built · build it first`, its hover one line an
    answer, `D<n> (<source>): <question>`, and its next step names the build then the landing;
    an open finding, which asks nothing (479 R4), names no decide before it."""
    folder = _unbuilt_ready(repo, "052-ready-row")
    card = _cards(repo)["052-ready-row"]
    assert card["unbuilt_row"] == "Answers not built · build it first"
    assert card["unbuilt_hover"] == ["D1 (code round 1): page at 50"]
    assert card["next"] == "/sdlc-factory:build 052 builds them, then /sdlc-factory:land"
    with (folder / "decisions.md").open("a", encoding="utf-8") as f:
        f.write("- [ ] D2 (code round 1, finding): R4 names no table.\n")
    card = _cards(repo)["052-ready-row"]
    assert card["next"] == "/sdlc-factory:build 052 builds them, then /sdlc-factory:land", card
    _write(folder / "build" / "patch-1.md", "Patched.\n- BUILT: D1: paged at 100\n")
    assert _cards(repo)["052-ready-row"]["unbuilt_row"], "R15: a round not done builds nothing"
    _patched(repo, folder, report="Patched.\n- BUILT: D1: paged at 100\n")
    _write(folder / "decisions.md", "# Decisions\n\n"
           "- [x] D1 (code round 1, default): page at 50 → decided: 100\n")  # fmt: skip
    card = _cards(repo)["052-ready-row"]
    assert (card["unbuilt_row"], card["unbuilt_hover"], card["column"]) == (None, [], "ready")


# ---------------------------------------------------------------- 457: one row of what it waits on


def _decided(**fields) -> dict:
    """A card dict as `_entry()` leaves it: `fields` over a factory card at `build`, then its
    needs, answer, unbuilt row, next step, column and row, read by the calls `_entry()` makes, in
    its order."""
    card = {"change": "060-reopen-drafts", "id": "060", "slug": "reopen-drafts", "tier": 2,
            "stage": "build", "mode": "factory", "problems": [], "pending": [], "assumed": [],
            "findings": [], "decision": None, "stopped": None, "land_stop": None,
            "stalled": None, "progress": None, "unbuilt": [], **fields}  # fmt: skip
    card["needs"] = sdlc.needs_of(card)
    card["answered"] = sdlc.answered(card)
    card.update(board.unbuilt_row(card))
    card["next"] = board.next_action(card)
    card["column"] = sdlc.column(card)
    card["yours"] = board.yours(card)
    return card


LAND_STOP = {"kind": "land", "stopped": True, "after": "gate", "steps": [],
             "problems": ["the gate was red: `uv run --group dev pytest -q`"]}  # fmt: skip
UNBUILT = [{"id": "D1", "source": "code round 1", "question": "page at 50"}]
STALL = {"step": "arbitrate", "round": 2, "since": "2026-12-19T09:05:00Z", "by": None,
         "command": "/sdlc-factory:build 060"}  # fmt: skip
STALL_NOW = "2026-12-19T09:30:00Z"
STOP = {"way": "rerun", "problems": ["round-1 code.md holds no VERDICT"],
        "next": "fix its cause, then /sdlc-factory:build 060"}  # fmt: skip
MEND = {"role": "builder", "round": 1, "since": "2026-12-19T09:00:00Z",
        "deadline": "2026-12-19T12:00:00Z"}  # fmt: skip

# One card dict for each state of the row (R2), in R2's order, as `_decided()`'s fields, with the
# state, icon and words it reads.
ROW_STATES = [
    ("landing-stopped", {"stage": "test", "decision": "READY", "progress": LAND_STOP,
                         "land_stop": {"after": "gate", "problems": LAND_STOP["problems"]}},
     "stop", "Landing stopped at gate · fix it, then land again"),
    ("landing-stopped", {"stage": "shipped", "decision": "READY",
                         "progress": {**LAND_STOP, "after": None},
                         "land_stop": {"after": None, "problems": []}},
     "stop", "Landing stopped at a step · fix it, then land again"),
    # 846 R8: a patch round done since the stop, at `test` and on a put-back change alike.
    ("fixed", {"stage": "test", "decision": "READY", "progress": LAND_STOP,
               "land_stop": {"after": "gate", "problems": LAND_STOP["problems"], "patched": 0},
               "patch": {"round": 1, "state": "done", "why": None}},
     None, "Fixed in patch round 1 · land it"),
    ("fixed", {"stage": "shipped", "put_back": True, "decision": "READY",
               "patch": {"round": 2, "state": "done", "why": None}},
     None, "Fixed in patch round 2 · land it"),
    ("escalated", {"stage": "test", "decision": "ESCALATE", "ledger_lines": 3,
                   "pending": [{"id": "D2", "text": "keep drafts?"},
                               {"id": "D3", "text": "which store?"}],
                   "assumed": [{"id": "D4"}, {"id": "D5"}]},
     "flag", "Escalated · answer D2, D3 · confirm 2 defaults"),
    ("escalated", {"stage": "test", "decision": "ESCALATE"},
     "flag", "Escalated · read the escalation"),
    ("unbuilt", {"stage": "test", "decision": "READY", "unbuilt": UNBUILT},
     "wrench", "Answers not built · build it first"),
    ("answered", {"stage": "test", "decision": "ESCALATE", "ledger_lines": 2},
     "flag-check", "Escalated, answered · land it"),
    ("approved", {"stage": "test", "decision": "READY", "assumed": [{"id": "D2"}]},
     "check", "Approved · land it"),
    ("stalled", {"stalled": STALL, "now": STALL_NOW},
     None, "Stalled at arbitrate for 25 minutes"),
    ("ready-by-hand", {"mode": "manual", "seen": "ready"}, None, "Ready · ship it"),
    ("other", {"mode": "manual", "stage": "plan", "spec_filled": True}, None, "approve its spec"),
    ("other", {"stopped": STOP, "problems": ["intent.md couldn't be read: x",
                                             "notes.md couldn't be read: y"]},
     None, "fix its 2 problems · stopped: fix its cause and rerun"),
    ("other", {"problems": ["intent.md couldn't be read: x"]}, None, "fix its 1 problem"),
]  # fmt: skip


@pytest.mark.portable
def test_the_row_shows_only_while_the_card_waits_on_you() -> None:
    """457 R1: a card has a row (`yours`) in Needs you, Stalled and Ready, with every key it holds,
    and none in Planned, Designing, Building (a mend under way and a running patch round among
    them) or Landing."""
    quiet = {
        "planned": [{"mode": "manual", "stage": "plan", "tier": 1}],
        "designing": [{"mode": "manual", "stage": "design"}],
        "building": [
            {},
            {"stopped": {**STOP, "way": "mend"}, "mending": MEND, "now": "2026-12-19T10:00:00Z"},
            {"stage": "test", "decision": "READY", "unbuilt": UNBUILT,
             "patch": {"state": "running", "round": 1}},
        ],
        "landing": [{"stage": "shipped"}, {"stage": "test", "decision": "READY",
                                           "in_flight": True}],
    }  # fmt: skip
    for column, cards in quiet.items():
        for fields in cards:
            card = _decided(**fields)
            assert card["column"] == column, (column, fields, card["column"])
            assert card["yours"] is None, (column, fields, card["yours"])
    for _, fields, _, _ in ROW_STATES:
        card = _decided(**fields)
        assert card["column"] in ("needs-you", "stalled", "ready"), (fields, card["column"])
        assert set(card["yours"]) == {
            "state", "icon", "words", "path", "why", "detail", "problems", "command",
        }, card["yours"]  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize("state,fields,icon,words", ROW_STATES)
def test_each_state_has_its_row(state, fields, icon, words) -> None:
    """457 R2: the row's state is the first of R2's rules that holds, with its icon and words."""
    got = _decided(**fields)["yours"]
    assert (got["state"], got["icon"], got["words"]) == (state, icon, words), got


@pytest.mark.portable
def test_each_state_has_its_row_from_the_runs_files(repo) -> None:
    """457 R2, read through `_cards()`: 456's READY whose answer isn't built is the wrench row;
    an open escalation is the flag row, and once answered the flag-check row."""
    _unbuilt_ready(repo, "053-ready-row")
    esc = _escalated(repo, "054-esc-row", "test", commit=["src/esc.py"])
    _write(esc / "decisions.md", TICKED + "- [ ] D3 (approver, blocking): which store?\n")
    cards = _cards(repo)
    rows = {n: (cards[n]["yours"]["icon"], cards[n]["yours"]["words"])
            for n in ("053-ready-row", "054-esc-row")}  # fmt: skip
    assert rows == {
        "053-ready-row": ("wrench", "Answers not built · build it first"),
        "054-esc-row": ("flag", "Escalated · answer D3"),
    }, rows
    _write(esc / "decisions.md", TICKED)
    row = _cards(repo)["054-esc-row"]["yours"]
    assert (row["icon"], row["words"]) == ("flag-check", "Escalated, answered · land it"), row


@pytest.mark.portable
def test_two_needs_keep_the_first_state_and_count_the_rest() -> None:
    """457 R3: needs the row's words don't name are counted as ` · N more`, and `detail` still
    lists every one; the last state's words name every need, so it never counts more."""
    esc = _decided(stage="test", decision="ESCALATE", ledger_lines=2,
                   pending=[{"id": "D2", "text": "keep drafts?"}],
                   reasons=[{"kind": "gate"}],
                   patch={"state": "stopped", "round": 1, "why": "red"})  # fmt: skip
    assert esc["needs"] == ["decide D2", "gate it green", "patch round 1 stopped: red"], esc
    row = esc["yours"]
    assert row["words"] == "Escalated · answer D2 · gate it green · 1 more", row["words"]
    assert {"decide D2", "gate it green", "patch round 1 stopped: red"} <= set(row["detail"])
    stop = _decided(stage="test", decision="READY", progress=LAND_STOP,
                    land_stop={"after": "gate", "problems": []},
                    problems=["notes.md couldn't be read: x"])  # fmt: skip
    assert stop["yours"]["words"] == "Landing stopped at gate · fix it, then land again · 1 more"
    patch = _decided(stage="test", decision="READY", unbuilt=UNBUILT,
                     patch={"state": "stopped", "round": 1, "why": "the gate was red"})  # fmt: skip
    assert patch["yours"]["words"] == "Answers not built · build it first · 1 more"
    other = _decided(stopped=STOP, pending=[{"id": "D1", "text": "30 or 90 days?"}],
                     findings=[{"id": "D2", "by": "code round 1", "text": "x"}])  # fmt: skip
    # A finding is no need (479 R1): the words name every need, and never the finding.
    words = other["yours"]["words"]
    assert words == "stopped: fix its cause and rerun · decide D1", words


@pytest.mark.portable
def test_the_path_badge_reads_the_happy_path_or_a_detour() -> None:
    """457 R4: a factory run at `test` with a decision and no stopped landing reads `straight` for
    a READY, its defaults assumed or a finding open, and `detour` for an ESCALATE, open or
    answered, or an answer not built; none for a stopped landing, a hand-built change, a stop at
    `build` or a stalled card."""
    paths = {
        "straight": [{"stage": "test", "decision": "READY"},
                     {"stage": "test", "decision": "READY", "assumed": [{"id": "D2"}]},
                     {"stage": "test", "decision": "READY",
                      "findings": [{"id": "D5", "by": "code round 1", "text": "x"}]}],
        "detour": [{"stage": "test", "decision": "ESCALATE"},
                   {"stage": "test", "decision": "ESCALATE", "ledger_lines": 2},
                   {"stage": "test", "decision": "READY", "unbuilt": UNBUILT}],
        None: [{"stage": "test", "decision": "READY", "progress": LAND_STOP,
                "land_stop": {"after": "gate", "problems": []}},
               {"mode": "manual", "seen": "ready"},
               {"stopped": STOP},
               {"stalled": STALL}],
    }  # fmt: skip
    for path, cards in paths.items():
        for fields in cards:
            row = _decided(**fields)["yours"]
            assert row is not None and row["path"] == path, (path, fields, row)


@pytest.mark.portable
def test_the_rows_hover_is_one_sentence() -> None:
    """457 R5: each state's hover is one fixed sentence, on one line, ending with a full stop; an
    answer not built moves its per-answer lines to `detail`."""
    whys = {}
    for state, fields, _, _ in ROW_STATES:
        why = _decided(**fields)["yours"]["why"]
        assert "\n" not in why and why.endswith(".") and ". " not in why, why
        assert whys.setdefault(state, why) == why, ("one text a state", state)
    assert len(set(whys.values())) == len(whys), whys
    assert whys["approved"] == (
        "The approver called it READY with nothing escalated and every answer built."
    )
    assert whys["unbuilt"] == "You answered after its build, and those answers aren't built yet."


@pytest.mark.portable
def test_yours_carries_the_detail_problems_and_command() -> None:
    """457 R6: `detail` holds every need but the `fix:` ones, each pending decision as `D<n>:
    <text>`, each unbuilt answer's line and a stalled card's `stalled at` line; `problems` the
    card's own, its stop's and a landing track's; `command` its next step, or a stalled card's
    own command."""
    stop = _decided(stopped=STOP, pending=[{"id": "D1", "text": "30 or 90 days?"}],
                    problems=["notes.md couldn't be read: x"])  # fmt: skip
    row = stop["yours"]
    assert row["detail"] == ["stopped: fix its cause and rerun", "decide D1",
                             "D1: 30 or 90 days?"], row["detail"]  # fmt: skip
    assert row["problems"] == ["notes.md couldn't be read: x", "round-1 code.md holds no VERDICT"]
    assert row["command"] == stop["next"]
    land = _decided(stage="test", decision="READY", progress=LAND_STOP,
                    land_stop={"after": "gate", "problems": LAND_STOP["problems"]})  # fmt: skip
    assert land["yours"]["problems"] == LAND_STOP["problems"]
    assert land["yours"]["detail"] == ["landing stopped at gate"]
    unbuilt = _decided(stage="test", decision="READY", unbuilt=UNBUILT)["yours"]
    assert unbuilt["detail"] == ["build answers D1", "D1 (code round 1): page at 50"]
    stalled = _decided(stalled=STALL, now=STALL_NOW)["yours"]
    assert stalled["detail"] == ["stalled at arbitrate for 25 minutes"], stalled["detail"]
    assert stalled["command"] == "/sdlc-factory:build 060" and stalled["problems"] == []


# Each state icon's label, and the path badge's, as the page reads them to assistive tech.
ROW_ICON_WORDS = {"stop": "landing stopped", "flag": "escalated", "wrench": "answers not built",
                  "flag-check": "escalation answered", "check": "approved"}  # fmt: skip
PATH_WORDS = {"straight": "happy path", "detour": "detour"}


def _waiting_cards() -> list[dict]:
    """A page card for each of `ROW_STATES`: `CARD`'s fields under the row's own."""
    return [{**CARD, **_decided(**fields)} for _, fields, _, _ in ROW_STATES]


@needs_node
def test_a_card_draws_its_action_row() -> None:
    """457 R8: `card()` draws `c.yours` as one row right under the title, outside the body a
    collapsed card hides: the state's icon, labelled, one words span, the path badge labelled
    `happy path` or `detour`; its class the card's column, its title the hover, `data-yours` the
    change; a card with no row draws none."""
    cards = _waiting_cards()
    names = ["flag", "flag-check", "wrench", "stop", "check", "arrow-straight", "arrow-detour",
             "github"]  # fmt: skip
    got, shapes = _run_cards(
        "[input.cards.map(card), input.names.map((n) => (ICONS[n] || []).length)]",
        {"cards": [*cards, CARD], "names": names},
    )
    for card, tree in zip(cards, got, strict=False):
        row = card["yours"]
        button = tree["kids"][0]
        kids = [k["attrs"].get("class") for k in button["kids"]]
        assert kids[:4] == ["card-top", "title", f"yours {card['column']}", "size"], kids
        drawn = button["kids"][2]
        assert drawn["tag"] == "div" and drawn["attrs"]["title"] == row["why"], drawn["attrs"]
        assert drawn["attrs"]["data-yours"] == card["change"]
        assert _text(drawn) == row["words"], (_text(drawn), row["words"])
        want = [ROW_ICON_WORDS[row["icon"]]] if row["icon"] else []
        want += [PATH_WORDS[row["path"]]] if row["path"] else []
        assert _labels(drawn) == want, (row["state"], _labels(drawn))
        words = [k for k in drawn["kids"] if k["attrs"].get("class") == "yours-words"]
        assert len(words) == 1 and _text(words[0]) == row["words"]
    assert not [n for n in _nodes(got[-1]) if "data-yours" in n["attrs"]], "no row, none drawn"
    assert all(shapes), dict(zip(names, shapes, strict=True))


@needs_node
def test_the_yours_section_holds_the_whole_need() -> None:
    """457 R11: the drawer's Yours section is a `Yours` heading, each of `detail` a line, each
    problem through `problemLine()` (a long command cut, whole as its title), then the command,
    marked as one, with its copy button after it; none for a card with no row."""
    long = "`uv run --group dev pytest -q tests/test_drafts.py -k reopen`"
    stop = {**CARD, **_decided(stopped=STOP, pending=[{"id": "D1", "text": "30 or 90 days?"}],
                               problems=[f"the gate failed: {long}"])}  # fmt: skip
    got = _run_cards("[yoursSection(input[0]), yoursSection(input[1])]", [stop, CARD])
    assert got[1] is None, "no row, no section"
    section = got[0]
    assert (section["tag"], section["attrs"]["aria-label"]) == ("section", "Yours")
    assert [_text(n) for n in _nodes(section, "h4")] == ["Yours"]
    detail = _part(section, "yours-detail")
    assert [_text(li) for li in detail["kids"]] == stop["yours"]["detail"]
    problems = _part(section, "yours-problems")
    assert len(problems["kids"]) == 2, problems
    [cut] = [n for n in _nodes(problems, "code") if "title" in n["attrs"]]
    assert cut["attrs"]["title"] == long.strip("`") and _text(cut).endswith("…")
    cmd = _part(section, "next cmd")
    assert [k["tag"] for k in cmd["kids"]] == ["code", "button"], "the copy icon after it"
    assert _text(cmd["kids"][0]) == stop["next"]
    assert cmd["kids"][1]["attrs"]["data-copy"] == stop["next"]
    stalled = {**CARD, **_decided(stalled=STALL)}
    cmd = _part(_run_cards("yoursSection(input)", stalled), "next cmd")
    assert cmd["kids"][1]["attrs"]["data-copy"] == "/sdlc-factory:build 060"


@needs_node
def test_the_drawer_head_follows_the_card() -> None:
    """457 R13: the drawer's head is the number with two neutral lowercase pills, its mode and its
    column's label; the title; the card's own row, only while it waits on the person; then its
    size line and foot; never the decision word, a tier or stage outside the size line, or a
    round count."""
    waiting = {**CARD, **_decided(stage="test", decision="ESCALATE", ledger_lines=1,
                                  pending=[{"id": "D2", "text": "keep drafts?"}]),
               "title": "060 — Reopen drafts", "rounds": [ROUND_ONE, {**ROUND_ONE, "round": 2}],
               "size": {"tier": 2, "requirements": 3, "depth": "light", "model": "opus",
                        "effort": "high"}}  # fmt: skip
    building = {**CARD, "title": "008 — Reopen drafts", "mode": "manual"}
    got = _run_cards("input.map(drawerHead)", [waiting, building])
    meta = [[(n["attrs"].get("class"), _text(n)) for n in g["meta"]] for g in got]
    assert meta == [
        [("num", "060"), ("d-pill", "factory"), ("d-pill", "needs you")],
        [("num", "008"), ("d-pill", "by hand"), ("d-pill", "building")],
    ], meta
    assert [g["title"] for g in got] == ["Reopen drafts", "Reopen drafts"]
    under = [[n["attrs"].get("class") for n in g["under"]] for g in got]
    assert under == [["yours needs-you", "size", "foot-end"], ["size", "foot-end"]], under
    assert _text(got[0]["under"][0]) == "Escalated · answer D2"
    for g in got:
        said = " ".join(_text(n) for n in [*g["meta"], *g["under"][:-2]]) + g["title"]
        for word in ("ESCALATE", "READY", "stage:", "round"):
            assert word not in said, (word, said)
        assert not re.search(r"\bT\d\b", said), said


@needs_node
def test_the_drawer_links_its_github_issue() -> None:
    """457 R14: with `issue` set, the head's link opens it in a new tab, in Raw's style, with the
    GitHub mark, reading `GitHub issue #<n>`, the id as an integer; with none, no link."""
    base = "https://github.com/octo/drafts/issues/"
    cards = [{**CARD, "id": "014", "issue": f"{base}14"},
             {**CARD, "id": "1205", "issue": f"{base}1205"}, {**CARD, "issue": None}]  # fmt: skip
    got = [g["link"] for g in _run_cards("input.map(drawerHead)", cards)]
    assert got[2] is None, "no issue, no link"
    for link, (n, href) in zip(got, (("14", f"{base}14"), ("1205", f"{base}1205")), strict=False):
        assert link["tag"] == "a" and link["attrs"] == {
            "class": "d-issue", "href": href, "target": "_blank", "rel": "noopener noreferrer",
        }, link["attrs"]  # fmt: skip
        assert _text(link) == f"GitHub issue #{n}" and _labels(link) == ["GitHub"]


@needs_node
def test_the_drawer_links_a_waiting_change_s_pull_request() -> None:
    """527 R26: a change waiting on its pull request links it, beside its issue and in the same
    way; one with none, or with an address that isn't https, has no link, and the card says what
    it waits on."""
    said = {"said": "waiting on review", "url": "https://github.com/octo/drafts/pull/15"}
    cards = [{**CARD, "proposal": said}, {**CARD, "proposal": None},
             {**CARD, "proposal": {**said, "url": "javascript:alert(1)"}}]  # fmt: skip
    got = [g["pull"] for g in _run_cards("input.map(drawerHead)", cards)]
    assert got[1:] == [None, None]
    assert got[0]["tag"] == "a" and got[0]["attrs"] == {
        "class": "d-issue", "href": said["url"], "target": "_blank", "rel": "noopener noreferrer",
    }  # fmt: skip
    assert _text(got[0]) == "Pull request"
    shown = [_text(node) for node in _run_cards("input.map(card)", cards)]
    assert ["waiting on review" in text for text in shown] == [True, False, True]


@needs_node
def test_a_long_duration_reads_in_days() -> None:
    """457 R15 (nit 2026-12-19-14): a duration of a day or more reads in days and hours, its
    minutes dropped as hours drop seconds; under a day it reads as before."""
    seconds = [45, 12 * 60, 2 * 3600 + 5 * 60, 23 * 3600 + 59 * 60, 86400,
               751 * 3600 + 12 * 60, 2 * 86400 + 3 * 3600 + 40 * 60]  # fmt: skip
    got = _run_cards("input.map(dur)", seconds)
    assert got == ["45s", "12m", "2h 5m", "23h 59m", "1d 0h", "31d 7h", "2d 3h"], got


# ---------------------------------------------------------------- 468: the cause named


CULPRIT = {"name": "examplecached", "bytes": round(8.1 * GiB)}


def _culprits(tree) -> list[dict]:
    return [n for n in _nodes(tree, "span")
            if "m-culprit" in n["attrs"].get("class", "").split()]  # fmt: skip


@needs_node
def test_machine_line_names_the_culprit() -> None:
    """468 R15: under pressure with `mem_outside`, the strip says who holds the memory in an
    `m-culprit` span after the memory figure, fresh or stale; without pressure, or without the
    culprit, no span. Built with `h()`, never from a string of HTML. Round 1's C1: on a line of
    its own under the gauge, never in the `nowrap` headline, and wrapping; C2: past
    `MACHINE_STALE_SECONDS` it is muted and slanted as the stale figures are."""
    said = "memory held by examplecached, 8.1 GB; the factory's own steps hold 1.4 GB"
    culprit = {**_mem(1.1), "mem_own": round(1.4 * GiB), "mem_outside": CULPRIT}
    fresh, stale = _run_cards(
        "input.ages.map(a => machineLine(input.m, input.at + a))",
        {"m": {**MACHINE, "reading": {**MACHINE["reading"], **culprit, "pressure": True}},
         "at": READ_AT, "ages": [60, 7200]},
    )  # fmt: skip
    for tree in (fresh, stale):
        [span] = _culprits(tree)
        assert _text(span) == said, _text(span)
        assert said not in _headline(tree), "the culprit is out of the nowrap headline"
        part = [n for n in tree["kids"] if isinstance(n, dict)]
        gauge = next(i for i, n in enumerate(part) if n["attrs"].get("class") == "m-gauge")
        assert part[gauge + 1] is span, "its own line, right under the gauge"
    assert [_culprits(t)[0]["attrs"]["class"] for t in (fresh, stale)] == [
        "m-culprit",
        "m-culprit stale",
    ]
    assert _headline(fresh).endswith("mem 1.1×"), _headline(fresh)
    none = _strips([{**culprit, "pressure": False}, {**_mem(1.1), "pressure": True}])
    assert not any(_culprits(t) for t in none), "a span with no pressure or no culprit"
    css = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    rule = re.search(r"^\.m-culprit \{([^}]*)\}", css, re.M)
    assert rule and "white-space: normal" in rule.group(1), "the culprit line wraps"
    assert re.search(r"\.m-culprit\.stale \{[^}]*var\(--muted\)[^}]*italic", css)


@pytest.mark.portable
def test_an_agent_park_reads_as_memory_held_outside(repo) -> None:
    """468 R10: an agent's park says `memory held outside the factory` on the card and in
    `status`, never a host's resource nor a gate's wait."""
    when = {"retry": "2998-12-31T23:35:00Z", "deadline": "2999-01-01T00:00:00Z"}
    outside = {**sdlc.run_records.OUTSIDE_BUSY, **when}
    assert sdlc.park_line(outside) == (
        "memory held outside the factory; retry 2998-12-31T23:35:00Z, deadline 2999-01-01T00:00:00Z"
    )
    assert sdlc.run_records.PARKED_RE.match("PARKED: agent")
    folder = _run_at(repo, "parked")
    fields = {"step": "agent", "round": 1, "since": PARK_SINCE, "attempts": 1,
              "resource": "memory", "holder": "a process outside the factory", **when}  # fmt: skip
    _write(folder / factory.run_records.PARKED, factory.parking.park_text(fields, []))
    card = _cards(repo)["016-draft-tags"]
    labels = [s.get("label") or "" for s in card["progress"]["steps"]]
    assert any(lb.startswith("memory held outside the factory;") for lb in labels), labels


# ---------------------------------------------------------------- 516: the patch round on the card

PATCH_BASE = "BASE-TREE: " + "a" * 40 + "\n"
PATCH_ASK = "ANSWER: D6\nDIRECTION: R1\nKEPT: land-1: code: say it louder\n" + PATCH_BASE
GREEN = "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\n"
RED = "GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\n"


def _patch_at(repo: Path, folder: Path, k: int, report=False, gate=None, vouch_gate=True,
              reviews=(), end=None, vouch_ask=True, asked=PATCH_ASK) -> None:  # fmt: skip
    """Patch round `k` of `folder` as far as its records say: its ask record (vouched or not, the
    text `asked`), a builder report, a gate record (vouched or not), reviewers' replies, and an
    end record."""
    ask = f"build/patch-{k}.ask.md"
    _vouch(repo, folder, ask, asked) if vouch_ask else _write(folder / ask, asked)
    if report:
        _write(folder / "build" / f"patch-{k}.md", "Patched.\n- BUILT: D6: built\n")
    if gate:
        rel = f"build/patch-{k}.gate.md"
        _vouch(repo, folder, rel, gate) if vouch_gate else _write(folder / rel, gate)
    for role in reviews:
        _write(folder / "reviews" / f"patch-{k}" / f"{role}.md", "VERDICT: PASS\n")
    if end == "done":
        _vouch(repo, folder, f"build/patch-{k}.done.md", "DONE\nREVIEWED: yes\n")
    elif end == "stop":
        stop = "STOP\nWHY: the gate was red three times\n"
        _vouch(repo, folder, f"build/patch-{k}.stop.md", stop)


@pytest.mark.portable
def test_patch_round_rows_read_each_state(repo) -> None:
    """516 R11: a card's `patch_rounds` is one row per patch round whose ask record the ledger
    vouches for, in round order, each its build report, vouched gate and replies read as a build
    round's, its state and why by `patch_reading()`'s rule, and the ids its ask record builds: done
    (reviewed and not), stopped, running at each step (a gate the ledger doesn't vouch for is no
    gate); an unvouched ask record gives no row. The newest running round is the card's
    `patching`."""
    folder = _worktree(repo, "060-patch-rows", 2, "test", factory=True)
    _patch_at(repo, folder, 1, report=True, gate=GREEN, reviews=["code", "docs"], end="done")
    _patch_at(repo, folder, 2, report=True, gate=GREEN, end="done")
    _patch_at(repo, folder, 3, report=True, gate=RED, end="stop")
    _patch_at(repo, folder, 4, report=True, vouch_ask=False)
    _patch_at(repo, folder, 5, report=True, gate=RED)
    _patch_at(repo, folder, 6, report=True, gate=GREEN, reviews=["code"])
    _patch_at(repo, folder, 7, report=True, gate=GREEN, vouch_gate=False)
    _patch_at(repo, folder, 8)
    card = _cards(repo)["060-patch-rows"]
    assert card["patch_rounds"] == [
        _patch_row(1, True, "PASS", "done", ["code", "docs"]),
        _patch_row(2, True, "PASS", "done"),
        _patch_row(3, True, "FAIL", "stopped", why="the gate was red three times"),
        _patch_row(5, True, "FAIL", "running"),
        _patch_row(6, True, "PASS", "running", ["code"]),
        _patch_row(7, True, None, "running"),
        _patch_row(8, False, None, "running"),
    ], card["patch_rounds"]
    assert card["patch"] == {"round": 8, "state": "running", "why": None}
    assert (card["patching"]["round"], card["patching"]["step"]) == (8, "build"), card["patching"]
    # A ledger that won't read vouches for nothing: no rows at all.
    assert sdlc.run_records.patch_round_rows(folder, None) == []


def _asks_gate(file: str, attempt: int) -> str:
    """A train round's ask record opened for the red at `file`'s attempt `attempt`."""
    return (
        f"OPENED-BY: train 2027-01-01T00:00:00Z\nCAUSE: gate\nGATE: {file} attempt {attempt}\n"
        + (PATCH_BASE)
    )


@pytest.mark.portable
def test_a_landing_gate_is_answered_only_by_its_own_done_round(repo) -> None:
    """849 R6: a landing round's `answered` is the newest done patch round whose vouched ask names
    this change's own `build/land-<n>.gate.md` at its last attempt: never one naming an earlier
    attempt, another change's file, an unvouched ask or a stopped round. Each row's `answers` is
    what its ask names of this change's own landing gates."""
    name = "062-draft-answered"
    folder = _worktree(repo, name, 1, "test", factory=True)
    two = "GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\n\n## Attempt 2\n\nVerdict: FAIL\n"
    _vouch(repo, folder, "build/land-1.gate.md", two)
    own = f"{name}/build/land-1.gate.md"
    _patch_at(repo, folder, 1, report=True, gate=GREEN, end="done", asked=_asks_gate(own, 1))
    _patch_at(repo, folder, 2, report=True, gate=GREEN, end="done",
              asked=_asks_gate("099-draft-other/build/land-1.gate.md", 2))  # fmt: skip
    _patch_at(repo, folder, 3, report=True, gate=GREEN, end="done", vouch_ask=False,
              asked=_asks_gate(own, 2))  # fmt: skip
    _patch_at(repo, folder, 4, report=True, gate=RED, end="stop", asked=_asks_gate(own, 2))
    card = _cards(repo)[name]
    assert [r["answers"] for r in card["patch_rounds"]] == [
        {"round": 1, "attempt": 1}, None, {"round": 1, "attempt": 2}
    ], card["patch_rounds"]  # fmt: skip
    [land] = card["land_rounds"]
    assert (land["gate"], land["answered"]) == ("FAIL", None), land
    _patch_at(repo, folder, 5, report=True, gate=GREEN, end="done", asked=_asks_gate(own, 2))
    _patch_at(repo, folder, 6, report=True, gate=GREEN, end="done", asked=_asks_gate(own, 1))
    [land] = _cards(repo)[name]["land_rounds"]
    assert land["answered"] == 5, land


@pytest.mark.portable
def test_a_landing_card_carries_its_landing_clock(repo) -> None:
    """849 R10: a card whose track is a landing's carries `land_clock`, from the earliest `since`
    in `runs/land-times.jsonl`, else its land-step record's `SINCE:`, timed to now; a build's card
    carries none."""
    records = sdlc.run_records
    timed = _landing_at(repo, "gate", since="2026-11-17T12:00:00Z")
    rows = [{"step": "ship", "round": 2, "since": "2026-11-17T11:30:00Z"},
            {"step": "ship", "round": 1, "since": "2026-11-17T10:00:00Z"}]  # fmt: skip
    _write(timed / records.LAND_TIMES, "".join(json.dumps(r) + "\n" for r in rows))
    _landing_at(repo, "review", since="2026-11-17T12:00:00Z", name="031-draft-step")
    building = _worktree(repo, "032-draft-build", 1, "build", factory=True)
    _write(building / "runs" / "step.md", "STEP: gate\nROUND: 1\nLIMIT: 3\nSINCE:\n")
    before = time.time()
    cards = _cards(repo)
    for name, since in (("030-draft-land", "2026-11-17T10:00:00Z"),
                        ("031-draft-step", "2026-11-17T12:00:00Z")):  # fmt: skip
        clock = cards[name]["land_clock"]
        assert clock["since"] == since, (name, clock)
        assert abs(clock["elapsed"] - (before - _epoch(since))) < 60, (name, clock)
    assert cards["032-draft-build"]["progress"]["kind"] == "build"
    assert cards["032-draft-build"].get("land_clock") is None


def _patching_of(row: dict, stage: str = "test", put_back: bool = False) -> dict | None:
    return board._patching({"stage": stage, "put_back": put_back, "patch_rounds": [
        _patch_row(1, True, "PASS", "done"), row]})  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize(
    ("row", "step", "label"),
    [
        (_patch_row(2, False, None, "running"), "build", "build"),
        (_patch_row(2, True, None, "running"), "gate", "gate"),
        (_patch_row(2, True, "FAIL", "running"), "gate", "fixing"),
        (_patch_row(2, True, "PASS", "running"), "review", "reviews 0"),
        (_patch_row(2, True, "PASS", "running", ["code", "ux"]), "review", "reviews 2"),
    ],
)  # fmt: skip
def test_the_patching_step_follows_the_records(row, step, label) -> None:
    """516 R14: while the newest patch round runs, at `test` or on a put-back change at `shipped`,
    the card's `patching` reading takes its live step from the round's records alone: no report
    is `build`, a report and no vouched gate `gate`, a red gate `gate` labelled `fixing`, a green
    one `review` labelled `reviews <n>`; each step before it done, each after it to do."""
    for stage, put_back in (("test", False), ("shipped", True)):
        got = _patching_of(row, stage, put_back)
        assert (got["round"], got["step"], got["label"]) == (2, step, label), got
        assert got["builds"] == PATCH_BUILDS
        names = [s["name"] for s in got["steps"]]
        assert names == ["build", "gate", "review"], got["steps"]
        at = names.index(step)
        assert [s["state"] for s in got["steps"]] == (
            ["done"] * at + ["current"] + ["todo"] * (2 - at)
        ), got["steps"]
        assert got["steps"][at]["label"] == label


@pytest.mark.portable
def test_a_round_that_ended_or_a_stage_past_it_is_no_patching() -> None:
    """516 R14: a done or stopped newest round gives no `patching` reading, nor does a running one
    at any stage but `test`, or at `shipped` on a change no train put back."""
    running = _patch_row(2, True, "FAIL", "running")
    assert _patching_of(_patch_row(2, True, "PASS", "done")) is None
    assert _patching_of(_patch_row(2, True, "FAIL", "stopped", why="red")) is None
    assert _patching_of(running, "build") is None
    assert _patching_of(running, "shipped") is None
    assert board._patching({"stage": "test", "put_back": False, "patch_rounds": []}) is None
    assert board._patching({"stage": "test"}) is None


@pytest.mark.portable
@pytest.mark.parametrize(("stage", "put_back"), [("test", False), ("shipped", True)])
def test_a_stopped_landing_being_patched_says_wait(stage, put_back) -> None:
    """516, patch round 1: while a patch round runs on a change whose landing stopped, at `test`
    or put back at `shipped`, the row and its hover say the round is running and to wait for it,
    never to fix it and land; its needs and column are the stopped landing's either way, and once
    no round runs the row asks for the fix again."""
    row = _patch_row(2, True, "FAIL", "running")
    fields = {"stage": stage, "put_back": put_back, "decision": "READY", "progress": LAND_STOP,
              "land_stop": {"after": "gate", "problems": LAND_STOP["problems"]}}  # fmt: skip
    live = _decided(**fields, patch={"round": 2, "state": "running", "why": None},
                    patching=_patching_of(row, stage, put_back))  # fmt: skip
    yours = live["yours"]
    assert (yours["state"], yours["icon"], yours["words"]) == (
        "landing-stopped", "stop", "Landing stopped at gate · patch round 2 is fixing it, wait",
    ), yours  # fmt: skip
    why = "The landing stopped, and patch round 2 is running to fix it: wait for it."
    assert yours["why"] == why, yours["why"]
    assert yours["command"].startswith("the factory is patching it, in patch round 2: wait for it")
    over = _decided(**fields, patch={"round": 2, "state": "done", "why": None}, patching=None)
    assert over["yours"]["words"] == "Landing stopped at gate · fix it, then land again"
    assert over["yours"]["why"] == board.YOURS_WHY["landing-stopped"]
    for card in (live, over):
        assert (card["needs"], card["column"]) == (["landing stopped at gate"], "needs-you"), card


@pytest.mark.portable
def test_a_stopped_landing_being_patched_says_wait_from_its_files(repo) -> None:
    """516, patch round 1, read through `_cards()`: a landing's own stop record beside a patch
    round's ask record gives the waiting row, and the round's end the asking one."""
    folder = _landing_at(repo, "stop", "test", after="gate", problems=("the gate was red",))
    _patch_at(repo, folder, 1)
    card = _cards(repo)[folder.name]
    assert card["land_stop"] and card["patching"], (card["land_stop"], card["patching"])
    assert card["yours"]["words"] == "Landing stopped at gate · patch round 1 is fixing it, wait"
    _patch_at(repo, folder, 1, report=True, gate=GREEN, end="done")
    words = _cards(repo)[folder.name]["yours"]["words"]
    assert words == "Landing stopped at gate · fix it, then land again", words


@pytest.mark.portable
def test_a_put_back_changes_landing_line_follows_its_patch_round(repo, monkeypatch, capsys) -> None:
    """519 R7, R8, 846 R7: `status`'s line for a change a train put back, behind the base branch,
    waits for its patch round while one runs, under Building, in the words the board's `next`
    says, with no mark to rebase and ship again; with none it names the factory's landing under
    Landing, with a done one under Ready, and with a stopped one under Needs you. A change shipped
    by hand keeps its own line."""
    folder = _worktree(repo, "033-draft-back", 1, "shipped", commit=["src/back.py"], factory=True)
    _git(sdlc.checkout_of(folder), "commit", "-q", "--allow-empty", "-m", "Draft back",
         "-m", f"{factory.run_records.LANDED}: by=person")  # fmt: skip
    hand = _hand_at_state(repo, "landing")
    _patch_at(repo, sdlc.checkout_of(folder).parent / hand / ".sdlc" / "work" / hand, 1)
    _git(repo, "commit", "-q", "--allow-empty", "-m", "main moves")

    def line(ident: str = "033") -> tuple[str, str]:
        for head, lines in _sections(_status(repo, monkeypatch, capsys)[0]).items():
            for ln in lines:
                if ln.startswith(f"    {ident}  "):
                    return head, ln.split(" → ", 1)[1]
        raise AssertionError(f"{ident} isn't listed")

    lands = "/sdlc-factory:land 033  (behind main by 1: rebase and ship again)"
    assert line() == ("Landing", lands), "no round"
    for k, end, head in ((1, "done", "Ready"), (2, "stop", "Needs you"), (3, None, None)):
        _patch_at(repo, folder, k)
        waits = (f"the factory is patching it, in patch round {k}: wait for it, or "
                 "/sdlc-factory:build 033 if its session ended")  # fmt: skip
        assert line() == ("Building", waits), "running"
        assert _cards(repo)["033-draft-back"]["next"] == waits
        if end:
            _patch_at(repo, folder, k, report=True, gate=GREEN, end=end)
            assert line()[0] == head and line()[1].startswith("/sdlc-factory:land 033"), end
            assert _cards(repo)["033-draft-back"]["next"] == "/sdlc-factory:land 033", end
    assert line("067")[1].startswith("/sdlc:close 067"), "never put back"


def _cells(row) -> tuple[str, list[str]]:
    """A round row's label and each step cell's text, in order."""
    spans = [n for n in row["kids"] if isinstance(n, dict) and n.get("tag") == "span"]
    return _text(spans[0]), [_text(s) for s in spans[1:]]


@needs_node
def test_a_patch_row_says_each_step() -> None:
    """516 R13, 849 R4: a patch round's row is `P<k>` and its cells, each its state in words. A
    finished round draws only what ran: build with a report, gate with a vouched record, `reviews
    <n>` with a reply, else `no review` on a done round, muted, with no tick; its end is always
    drawn, `✓ done`, `stopped` or `set aside`, each with its why as the title. A running round
    keeps its steps still to come and an empty end, and the card's `patching` reading marks its
    live step on its own row alone."""
    done = _patch_row(1, True, "PASS", "done", ["code", "docs"])
    quiet = _patch_row(2, True, "PASS", "done")
    stopped = _patch_row(3, True, "FAIL", "stopped", why="the gate was red three times")
    running = _patch_row(4, True, "FAIL", "running")
    aside = _patch_row(5, True, None, "aside", why="it shared src/drafts.py with 061")
    unbuilt = _patch_row(6, False, None, "stopped", why="the builder's session ended")
    fresh = _patch_row(7, False, None, "running")
    live = _patching_of(running)
    rows = _run_cards(
        "input.rows.map((r) => patchRow(r, `P${r.round}`, input.live))",
        {"rows": [done, quiet, stopped, running, aside, unbuilt, fresh], "live": live},
    )
    assert [_cells(r) for r in rows] == [
        ("P1", ["✓ build", "✓ gate", "✓ reviews 2", "✓ done"]),
        ("P2", ["✓ build", "✓ gate", "no review", "✓ done"]),
        ("P3", ["✓ build", "✗ gate", "stopped"]),
        ("P4", ["✓ build", "now: fixing", "reviews 0", ""]),
        ("P5", ["✓ build", "set aside"]),
        ("P6", ["stopped"]),
        ("P7", ["build", "gate", "reviews 0", ""]),
    ], [_cells(r) for r in rows]
    [skipped] = [n for n in _nodes(rows[1], "span") if _text(n) == "no review"]
    assert "skipped" in skipped["attrs"]["class"].split(), skipped
    last = [(_cells(r)[0], [k for k in r["kids"] if isinstance(k, dict)][-1]) for r in rows]
    ends = {(label, _text(n)): n["attrs"].get("title") for label, n in last}
    assert ends[("P3", "stopped")] == "the gate was red three times", ends
    assert ends[("P5", "set aside")] == "it shared src/drafts.py with 061", ends
    assert ends[("P6", "stopped")] == "the builder's session ended", ends
    assert ends[("P4", "")] == ends[("P7", "")] == "not ended yet", ends
    assert all(t != "not ended yet" for (label, _), t in ends.items() if label not in ("P4", "P7"))
    unmarked = _run_cards("patchRow(input, 'P4', null)", running)
    assert _cells(unmarked)[1] == ["✓ build", "✗ gate", "reviews 0", ""]


PATCH_CARD = {**CARD, "stage": "test", "column": "building",
              "rounds": [{"round": 1, "built": True, "reviews": {}, "verified": None,
                          "gate": "PASS"}],
              "land_rounds": [{"round": 1, "built": False, "reviews": {}, "verified": None,
                               "gate": "FAIL"}],
              "progress": {"kind": "land", "stopped": True, "round": 1, "step": "gate",
                           "steps": [{"name": "gate", "state": "stopped", "label": "gate"}],
                           "elapsed": 30, "after": "gate", "problems": ["red"]}}  # fmt: skip


@needs_node
def test_a_patching_card_says_patching_now() -> None:
    """516 R13, R14, R15: a card in a patch round has its rows B, then P, then L; its `→ now:`
    line is `patching · <label>` in place of the landing's, with none of the landing's notes; and
    under the rows one line names what the round builds, by id alone."""
    row = _patch_row(2, True, "FAIL", "running")
    c = {**PATCH_CARD, "patch_rounds": [_patch_row(1, True, "PASS", "done"), row],
         "patching": _patching_of(row)}  # fmt: skip
    got = _run_cards("roundRows(input)", c)
    labels = [_text(n) for n in _nodes(got, "span") if n["attrs"].get("class") == "r"]
    assert labels == ["B1", "P1", "P2", "L1"], labels
    [now] = [n for n in _nodes(got, "div") if n["attrs"].get("class") == "now-line"]
    assert _text(now) == "→ now: patching · fixing", _text(now)
    said = _text(got)
    assert "P2 builds: D6, R1, land-1 code" in said, said
    assert "30s so far" not in said, "the landing's notes stay out"
    # With no patch round under way, the landing's line is as it was.
    plain = _run_cards("roundRows(input)", {**c, "patching": None})
    [now] = [n for n in _nodes(plain, "div") if n["attrs"].get("class") == "now-line"]
    assert _text(now).startswith("→ now: landing L1 · "), _text(now)
    assert "builds:" not in _text(plain)


@needs_node
def test_the_builds_line_names_ids_alone(repo) -> None:
    """516 R15: the card names what its patch round builds by id alone: none of the words the
    ledger gives D6 or the kept change appears on the card."""
    folder = _worktree(repo, "061-patch-ids", 2, "test", factory=True)
    _write(folder / "decisions.md", "# Decisions\n\n- [x] D6 (code round 1, default): Page the "
           "drafts list at fifty? → decided: a hundred and twenty\n")  # fmt: skip
    _patch_at(repo, folder, 1, report=True, gate=RED)
    card = _cards(repo)["061-patch-ids"]
    assert card["patching"]["label"] == "fixing", card["patching"]
    tree = _run_cards("card(input)", card)
    text = _text(tree)
    assert "P1 builds: D6, R1, land-1 code" in text, text
    [pill] = [n for n in _nodes(tree, "span") if n["attrs"].get("class") == "pill"]
    assert _text(pill) == "patching · fixing", "a collapsed card says it too"
    for words in ("Page the drafts", "hundred and twenty", "say it louder"):
        assert words not in text, words


# ---------------------------------------------------------------- 536: teammates' pull requests


THEIRS = {"change": "012-sort-drafts", "title": "Sort the drafts",
          "said": "approved by 1, checks passing", "url": "https://github.com/o/r/pull/12",
          "command": "sdlc.py checkout 012"}  # fmt: skip


@needs_node
def test_the_remote_section_shows_each_teammate_s_pull_request() -> None:
    """536 R15, R18: under the flow, in a section of its own: a card with the title, the state, the
    link and the command, whose button copies it; why some may be missing, with or without a card;
    and no section when there is nothing to say."""
    note = "GitHub's open pull requests couldn't be read: boom"
    states = [
        _state(),
        _state(remote_changes=[THEIRS], remote_note=None),
        _state(remote_changes=[], remote_note=note),
        _state(remote_changes=[], remote_note=None),
    ]
    drive = """
      const drawn = input.map((st) => { render(st); return copyOf($("remote")); });
      render(input[1]);
      const copied = [];
      navigator.clipboard = { writeText: async (t) => { copied.push(t); } };
      $("remote").querySelector("[data-copy]").click();
      await tick();
      const ids = document.body.children.map((n) => n.id);
      return [drawn, copied, $("remote").querySelector("[data-copy]").title,
              ids.indexOf("remote") - ids.indexOf("board")];
    """
    [none, one, failed, gone], copied, title, after = _run_page(drive, states)
    assert "hidden" in none["attrs"] and "hidden" in gone["attrs"] and after == 1
    assert "hidden" not in one["attrs"] and one["attrs"]["aria-label"] == "On the remote"
    assert _text(_nodes(one, "h2")) == "On the remote"
    [card] = _classed(one, "remote-card")
    for words in ("012-sort-drafts", "Sort the drafts", "approved by 1, checks passing"):
        assert words in _text(card), words
    [link] = _nodes(card, "a")
    assert link["attrs"]["href"] == THEIRS["url"] and _text(link) == "Pull request"
    assert _text(_nodes(card, "code")) == THEIRS["command"] and copied == [THEIRS["command"]]
    assert title == "Copied"
    assert "hidden" not in failed["attrs"] and note in _text(failed)
    assert not _classed(failed, "remote-card")


# 784: the open pull requests no change owns, as `sdlc.unowned_proposals()` gives them.
UNOWNED = {
    "listed": [
        {"number": 20, "title": "Bump drafts-lib", "author": "app/dependabot", "by": "bot",
         "said": "in review", "step": "/sdlc:review-pr 20", "command": "/sdlc:review-pr 20",
         "yours": True, "url": "https://github.com/o/r/pull/20"},
        {"number": 21, "title": "<img src=x onerror=alert(1)>", "author": "ana", "by": "member",
         "said": "in review, conflicts with its base", "step": "waits on its author",
         "command": None, "yours": False, "url": "javascript:alert(1)"},
    ],
    "quiet": {"merging": 1, "running": 0, "draft": 2},
}  # fmt: skip


@needs_node
def test_the_unowned_section_shows_each_pull_request() -> None:
    """784 R14: right after On the remote, in a section of its own: a card for each with its
    number, title, author and kind, what GitHub says, its link only where it is https, and its
    step, a command to copy or the words; then the count of those that need nobody yet; and no
    section with nothing to show."""
    quiet = {"listed": [], "quiet": UNOWNED["quiet"]}
    states = [
        _state(),
        _state(unowned=UNOWNED),
        _state(unowned=quiet),
        _state(unowned={"listed": [], "quiet": {}}),
    ]
    drive = """
      const drawn = input.map((st) => { render(st); return copyOf($("unowned")); });
      render(input[1]);
      const copied = [];
      navigator.clipboard = { writeText: async (t) => { copied.push(t); } };
      $("unowned").querySelector("[data-copy]").click();
      await tick();
      const ids = document.body.children.map((n) => n.id);
      return [drawn, copied, ids.indexOf("unowned") - ids.indexOf("remote")];
    """
    [none, both, counted, gone], copied, after = _run_page(drive, states)
    assert "hidden" in none["attrs"] and "hidden" in gone["attrs"] and after == 1
    assert "hidden" not in both["attrs"]
    assert both["attrs"]["aria-label"] == "Pull requests no change owns"
    assert _text(_nodes(both, "h2")) == "Pull requests no change owns"
    bot, member = _classed(both, "unowned-card")
    for words in ("#20", "Bump drafts-lib", "app/dependabot (bot)", "in review"):
        assert words in _text(bot), words
    [link] = _nodes(bot, "a")
    assert link["attrs"]["href"] == UNOWNED["listed"][0]["url"]
    assert _text(_nodes(bot, "code")) == "/sdlc:review-pr 20" and copied == ["/sdlc:review-pr 20"]
    assert "<img src=x onerror=alert(1)>" in _text(member) and not _nodes(member, "img")
    assert "waits on its author" in _text(member) and "(member)" not in _text(member)
    assert not _nodes(member, "a") and not _nodes(member, "code")
    line = "3 more need nobody yet: 1 merging itself, 2 draft"
    assert line in _text(both)
    assert "hidden" not in counted["attrs"] and not _classed(counted, "unowned-card")
    assert line in _text(counted)


@needs_node
def test_a_teammate_s_title_and_link_are_never_markup() -> None:
    """536 R17: a title holding markup is text, and only an `https://` address is a link."""
    title = "<img src=x onerror=alert(1)>"
    urls = [THEIRS["url"], "javascript:alert(1)", "http://github.com/o/r/pull/12",
            "https:evil", '"><b>', None]  # fmt: skip
    theirs = [{**THEIRS, "title": title, "url": u} for u in urls]
    drive = """render(input); return copyOf($("remote"));"""
    tree = _run_page(drive, _state(remote_changes=theirs, remote_note="<b>cut</b>"))
    assert [a["attrs"]["href"] for a in _nodes(tree, "a")] == [THEIRS["url"]]
    assert _text(tree).count(title) == len(urls) and "<b>cut</b>" in _text(tree)
    assert not _nodes(tree, "img") and not _nodes(tree, "b")


@needs_node
def test_the_remote_section_keeps_focus_between_polls() -> None:
    """536 R17: a poll that changes nothing in the section keeps its nodes, so a link in it keeps
    focus, whatever else the poll changes; one that changes a state draws it again."""
    now = _state(remote_changes=[THEIRS], remote_note=None)
    busy = {**now, "changes": [_card("008", "building")], "at": READ_AT + 60}
    failing = {**now, "remote_changes": [{**THEIRS, "said": "in review, checks failing"}]}
    drive = """
      render(input[0]);
      const link = $("remote").querySelector("a");
      link.focus();
      return input.map((st) => { render(st); return document.activeElement === link; });
    """
    assert _run_page(drive, [now, busy, failing]) == [True, True, False]


@needs_node
def test_a_teammate_s_change_is_in_no_count() -> None:
    """536 R16: with one shown, the header's open count, each state's, `N in flow` and the board's
    cards are as they are without it."""
    cards = [_card("008", "building"), _card("011", "landing"), _card("009", "needs-you")]
    drive = """
      return input.map((st) => {
        last = "";
        render(st);
        return ["totals", "states", "board"].map((id) => copyOf($(id)));
      });
    """
    bare, shown = _run_page(drive, [_state(*cards),
                                    _state(*cards, remote_changes=[THEIRS])])  # fmt: skip
    assert shown == bare and "2 in flow" in _text(bare[2]) and _text(bare[0]) == "3 open"


def _unopenable(path: Path, how: str) -> None:
    """Leave `path` a file no reader can open: `mode` unreadable, `folder` a folder in its place,
    `link` a link to nothing."""
    if how == "mode":
        _write(path, "VERDICT: PASS\n")
        path.chmod(0)
    elif how == "folder":
        path.unlink(missing_ok=True)
        path.mkdir(parents=True)
    else:
        path.unlink(missing_ok=True)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.symlink_to(path.parent / "nowhere.md")


@pytest.mark.skipif(
    os.name == "nt" or (hasattr(os, "geteuid") and os.geteuid() == 0),
    reason="needs POSIX modes a non-root user can't read past",
)
@pytest.mark.parametrize(
    ("rel", "how"),
    [
        ("reviews/round-1/code.md", "mode"),
        ("reviews/round-2/notes.md", "folder"),
        ("reviews/round-2/link.md", "link"),
        ("reviews/round-1/verified.md", "mode"),
        ("decisions.md", "mode"),
        ("decision.md", "mode"),
    ],
)
def test_a_file_the_board_can_t_open_is_named_on_its_own_card(repo, rel: str, how: str) -> None:
    """741 (bug 2026-12-30-66): a review or ledger the board can't open is a problem on its own
    change's card, naming the file, and every other card shows as usual."""
    path = repo / ".sdlc" / "work" / "003-draft-export" / rel
    _unopenable(path, how)
    try:
        cards = _cards(repo)
    finally:
        if how == "mode":
            path.chmod(0o644)
    three = cards["003-draft-export"]
    assert any(rel.split("/")[-1] in p for p in three["problems"]), three["problems"]
    assert len(three["rounds"]) == 2, "the rest of the card is read"
    assert [d["text"] for d in cards["004-draft-purge"]["pending"]] == [
        "purge after 30 or 90 days?"
    ]


@pytest.mark.skipif(
    os.name == "nt" or (hasattr(os, "geteuid") and os.geteuid() == 0),
    reason="needs POSIX modes a non-root user can't read past",
)
def test_a_run_record_the_card_reading_misses_still_leaves_every_card(repo) -> None:
    """741: a file `card_reading()` has no guard of its own for (the run's costs) is caught as
    the card's other reads are: a problem on its card, which still shows, beside the rest."""
    path = repo / ".sdlc" / "work" / "003-draft-export" / "runs" / "costs.jsonl"
    _write(path, "{}\n")
    path.chmod(0)
    try:
        cards = _cards(repo)
    finally:
        path.chmod(0o644)
    three = cards["003-draft-export"]
    assert any("costs.jsonl" in p for p in three["problems"]), three["problems"]
    assert three["mode"] == "factory" and three["rounds"] == []
    assert cards["004-draft-purge"]["pending"]
    read = sdlc.run_records.card_reading(repo / ".sdlc" / "work" / "004-draft-purge", [])
    assert set(sdlc.run_records.empty_card_reading()) == set(read), "the same shape"


@pytest.mark.portable
@pytest.mark.parametrize("reviewed", [False, True])
@pytest.mark.parametrize(
    ("record", "state", "label"),
    [
        (None, "todo", "gate –"),
        ("unvouched", "todo", "gate –"),
        ("FAIL", "todo", "gate FAIL"),
        ("PASS", "done", "gate"),
    ],
)
def test_the_gate_of_the_round_under_way_is_ticked_only_on_its_vouched_pass(
    repo, record, state, label, reviewed
) -> None:
    """741 (bug 2026-12-30-67): past the gate, the round under way's gate step is `done` only
    while its record is there, vouched for and a pass; otherwise it reads as an earlier round's
    does, with or without a review yet. Its `verdict` is the vouched record's (849 R5), so the
    page draws a failed gate as failed before the round has a review folder."""
    folder = _run_at(repo, "arbitrate", 1, gate=False)
    if reviewed:
        _write(folder / "reviews" / "round-1" / "code.md", "VERDICT: PASS\n")
    if record is not None:
        vouched: list[str] = []
        _gate_file(folder, "build/round-1.gate.md", [record if record != "unvouched" else "PASS"],
                   None if record == "unvouched" else vouched)  # fmt: skip
        (repo / ".git" / sdlc.run_records.RECORDS_LEDGER).write_text(
            "".join(vouched), encoding="utf-8"
        )
    steps = {s["name"]: s for s in _cards(repo)["016-draft-tags"]["progress"]["steps"]}
    assert (steps["gate"]["state"], steps["gate"]["label"]) == (state, label), steps["gate"]
    assert steps["gate"]["verdict"] == (record if record in ("PASS", "FAIL") else None)
    assert steps["build"]["state"] == "done" and steps["review"]["state"] == "done"


# ---------------------------------------------------------------- 846: a fix after a stop


@pytest.fixture(scope="module")
def cells(tmp_path_factory) -> tuple[Path, dict]:
    """Every cell of 846 R6's table as a change in one repo on `main`."""
    import land_fix_cells

    root = tmp_path_factory.mktemp("cells") / "repo"
    root.mkdir()
    _write(root / "README.md", "a repo\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root, land_fix_cells.build(root, sdlc, factory)


@pytest.mark.portable
def test_a_fix_after_a_stop_moves_the_card_as_its_round_does(cells) -> None:
    """846 R4, R5, R6: each card of the table lands in its column with its needs: a patch round
    opened since a stopped or put-back landing is Building while it runs and Ready once done, a
    stopped one names the round, and a stop it can't be told came before, a round set aside or
    none since leave it as today. A second stop after a done round is Needs you again."""
    import land_fix_cells

    root, made = cells
    found = _cards(root)
    wrong = {
        change: (found[change]["column"], found[change]["needs"])
        for change, cell in made.items()
        if (found[change]["column"], found[change]["needs"]) != land_fix_cells.CELLS[cell]
    }
    assert not wrong, wrong


@pytest.mark.portable
def test_a_landing_in_flight_stays_under_landing_whatever_its_round(cells) -> None:
    """846 R3, R6: a change a live train is landing, at `shipped` with its branch tip the landing's
    commit, is under Landing while the train's own round runs (the record at `patch`) and once it
    is done and not yet amended (the record at the step after), and its next step never says to
    land it."""
    root, made = cells
    found = _cards(root)
    flying = [c for c, (kind, _) in made.items() if kind == "in_flight"]
    assert len(flying) == 2
    for change in flying:
        card = found[change]
        assert card["put_back"] and card["in_flight"], card
        assert (card["column"], card["needs"]) == ("landing", []), card
        assert not card["next"].startswith(f"/sdlc-factory:land {card['id']}"), card["next"]
        assert "Fixed" not in (card["yours"] or {}).get("words", ""), card["yours"]


@pytest.mark.portable
def test_a_fixed_card_never_says_to_fix_it(cells) -> None:
    """846 R8: a card Ready by a patch round done since its stop, or since a train put it back,
    reads `Fixed in patch round <k> · land it`, with its one hover sentence, and its next step is
    the factory's landing; a stopped round's row gives the round's need; read from the files."""
    root, made = cells
    found = _cards(root)
    by_cell = {cell: change for change, cell in made.items()}
    for cell in (("stop", "done"), ("eject", "done"), ("put_back", "done")):
        card = found[by_cell[cell]]
        yours = card["yours"]
        assert (yours["state"], yours["words"]) == ("fixed", "Fixed in patch round 1 · land it")
        assert yours["why"] == board.YOURS_WHY["fixed"]
        assert card["next"] == f"/sdlc-factory:land {card['id']}", card["next"]
        assert "fix it" not in yours["words"] + card["next"], card
    stopped = found[by_cell[("stop", "stopped")]]["yours"]
    assert (stopped["state"], stopped["words"]) == ("other", "patch round 1 stopped: red"), stopped


@pytest.mark.portable
def test_a_seed_card_follows_the_registers_standing(repo, monkeypatch) -> None:
    """846 R12: the board builds its seed cards from the standing its own register reading took: a
    draft whose ids the register no longer lists shows no card, one with a member gone names it,
    and a register that fails to read keeps every card."""
    _seed_folder(repo, "2026-11-06-1", "1", more=("2026-11-07-1",))
    _seed_folder(repo, "2026-11-08-1", "1")
    inbox = repo / ".sdlc" / "work" / "inbox.md"
    text = inbox.read_text(encoding="utf-8")
    kept = re.sub(r"\n## \[2026-11-0[78]-1\][^\n]*\n\nWhy it's worth doing\.\n", "\n", text)
    kept = re.sub(r"\n## \[2026-11-0[78]-1\][^\n]*\n\nIts text\.\n", "\n", kept)
    inbox.write_text(kept, encoding="utf-8", newline="\n")
    got = _drafts(repo)
    assert list(got) == ["2026-11-06-1"], "a draft whose ids have all gone shows no card"
    assert got["2026-11-06-1"]["gone"] == [{"id": "2026-11-07-1", "by": None}], got
    assert got["2026-11-06-1"]["holds"] == ["2026-11-06-1"]

    class Unread:
        def read(self, root):
            raise OSError("the register can't be read")

    with monkeypatch.context() as m:
        m.setattr(sdlc, "register_of", lambda root: Unread())
        cfg = sdlc.load_config(repo)[0]
        drafts = sdlc.next_up(repo, cfg, [], date.today())["drafts"]
        assert sorted(drafts) == ["2026-11-06-1", "2026-11-08-1"], "an unread register hides none"
        assert drafts["2026-11-06-1"] == {"holds": ["2026-11-06-1", "2026-11-07-1"], "gone": []}
        cards = _drafts(repo)
        assert sorted(cards) == ["2026-11-06-1", "2026-11-08-1"], "a failed read hides no card"
        assert all(c["gone"] == [] for c in cards.values()), cards

    def fails(*args, **kwargs):
        raise OSError("the register can't be read")

    monkeypatch.setattr(sdlc, "next_up", fails)
    st = board.state(repo)
    assert st["register"]["problem"].startswith("the register couldn't be read"), st["register"]
    assert sorted(d["seed"] for d in st["seed_drafts"]) == ["2026-11-06-1", "2026-11-08-1"], (
        "a failed read hides no card"
    )


@needs_node
def test_a_seed_card_names_each_seed_that_has_gone() -> None:
    """846 R12: a seed card names each id that has gone, `<id> left the register` or `<id> taken by
    <change>`, one line each, and its number lists only the ids the draft still holds, or, once its
    lead has gone, the ids that haven't, its lead only when none is left."""
    draft = {"seed": "2026-11-02-1", "ids": ["2026-11-02-1", "2026-11-05-1", "2026-11-06-1"],
             "holds": ["2026-11-02-1"], "tier": 1, "title": "Drafts lose their title",
             "state": "waits", "problems": [],
             "gone": [{"id": "2026-11-05-1", "by": None},
                      {"id": "2026-11-06-1", "by": "009-keep-drafts"}]}  # fmt: skip
    lead = {**draft, "holds": [], "gone": [{"id": "2026-11-02-1", "by": None}]}
    empty = {**draft, "ids": ["2026-11-02-1"], "holds": [],
             "gone": [{"id": "2026-11-02-1", "by": None}]}  # fmt: skip
    seed, led, none = _run_cards(
        "[seedCard(input.draft), seedCard(input.lead), seedCard(input.empty)]",
        {"draft": draft, "lead": lead, "empty": empty},
    )
    lines = [_text(n) for n in _nodes(seed, "div") if n["attrs"].get("class") == "gone"]
    assert lines == ["2026-11-05-1 left the register", "2026-11-06-1 taken by 009-keep-drafts"]
    assert _text(seed).startswith("2026-11-02-1seed"), _text(seed)
    assert _text(led).startswith("2026-11-05-1, 2026-11-06-1seed"), _text(led)
    assert _text(none).startswith("2026-11-02-1seed"), _text(none)
    assert [_text(n) for n in _nodes(led, "div") if n["attrs"].get("class") == "gone"] == [
        "2026-11-02-1 left the register"
    ]
