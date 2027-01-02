"""What `status` puts forward once the open changes are done: `next_up()` over the main checkout's
ideas, nits and direction doc, in NEXT_RULES' order, and the `■ Next up` section that prints it."""

from __future__ import annotations

import importlib.util
import json
import os
import subprocess
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_next_up", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()
TODAY = date(2026, 10, 25)


@pytest.fixture(autouse=True)
def factory_off(monkeypatch) -> None:
    """The factory held off, so a seed's command is intent's whatever this machine's own
    `~/.claude/settings.json` enables (284); a test that wants it on sets it again."""
    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))


def _git(root: Path, *args: str) -> str:
    env = os.environ | {"GIT_COMMITTER_DATE": "2026-10-20T12:00:00"}
    out = subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t", *args],
        capture_output=True,
        text=True,
        check=True,
        env=env,
        encoding="utf-8",
    )
    return out.stdout.strip()


def _repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir(parents=True)
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    (root / "README.md").write_text("a repo\n", encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def _seed(day: str, title: str, tag: str = "idea", after: str = "") -> str:
    line = f"\nAfter: {after}\n" if after else ""
    return f"## [{day}-1] [{tag}] {title}\n\nWhy it's worth doing.\n{line}\n"


def _ideas(root: Path, *seeds: str) -> None:
    _write(root, ".sdlc/work/inbox.md", "# Ideas\n\nSeeds, not a backlog.\n\n" + "".join(seeds))


def _nit(nid: str, theme: str, raised: str, cost: str = "S") -> str:
    return (
        f"## [{raised}-{nid.split('-')[1]}] [nit] A small thing in {theme}\n\n"
        f"Theme: {theme}\nPaths: `scripts/drafts.py`\nCost: {cost}\nValue: low\n"
        f"Raised by: {nid.split('-')[0]}-reopen-drafts (correctness)\n\n"
    )


def _direction(root: Path, *milestones: str) -> None:
    _write(root, ".sdlc/DIRECTION.md", "# Direction\n\n## Milestones\n\n" + "".join(milestones))


def _milestone(mid: str, title: str, groups: str) -> str:
    return f"### {mid}. {title}\n\nWhat's true when it's done.\n\nGroups: {groups}\n\n"


def _next(root: Path, open_changes: list[dict] | None = None) -> dict:
    return sdlc.next_up(root, sdlc.load_config(root)[0], open_changes or [], TODAY)


def _status(root: Path, capsys, monkeypatch) -> str:
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    sdlc.main()
    return capsys.readouterr().out


def _close(root: Path, name: str, idea: str) -> None:
    """A change whose intent names `idea`, shipped and then closed on main: a title, quoted, or a
    `[list]` of seeds written as is."""
    nid, slug = name.split("-", 1)
    line = idea if idea.startswith("[") else f'"{idea}"'
    _write(
        root,
        f".sdlc/work/{name}/intent.md",
        f"---\nid: {nid}\nslug: {slug}\ntier: 1\nimpact: patch\nstage: shipped\n"
        f"created: 2026-10-01\nupdated: 2026-10-01\nidea: {line}\n---\n\n# {nid} — {slug}\n",
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"ship {name}")
    _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")
    _git(root, "commit", "-q", "-m", f"Close {name}")


def test_idea_entries_reads_after_lines(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _ideas(
        root,
        _seed("2026-10-01", "Reopen drafts"),
        _seed("2026-10-02", "Share drafts", after='"Reopen drafts"'),
        _seed("2026-10-03", "Sync drafts", after='"Reopen drafts", "Share drafts"'),
    )
    got = {e["title"]: e["after"] for e in sdlc.inbox_entries(root)}
    assert got == {
        "Reopen drafts": [],
        "Share drafts": ["Reopen drafts"],
        "Sync drafts": ["Reopen drafts", "Share drafts"],
    }


def test_next_up_is_empty_without_registers(tmp_path: Path, capsys, monkeypatch) -> None:
    root = _repo(tmp_path)
    assert _next(root) == {
        "items": [], "done_milestones": [], "warnings": [], "themes": [], "waiting": 0,
        "building": [], "all": [], "seeds": {}, "startable": 0, "not_started": 0,
        "in_progress": 0, "drafts": {}, "standing": {},
    }  # fmt: skip
    assert "Next up" not in _status(root, capsys, monkeypatch)


def test_each_register_alone_is_enough(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _ideas(root, _seed("2026-10-01", "Reopen drafts"))
    assert [i["rule"] for i in _next(root)["items"]] == ["idea"]

    root = _repo(tmp_path / "nits")
    _ideas(root, _nit("003-1", "style", "2026-10-04"))
    assert [i["rule"] for i in _next(root)["items"]] == ["nits"]

    # A milestone whose grouped seed isn't in the register puts nothing forward.
    root = _repo(tmp_path / "direction")
    _direction(root, _milestone("M1", "Drafts reopen", '"Reopen drafts"'))
    assert _next(root)["items"] == []


def test_next_up_skips_a_seed_an_open_change_builds(tmp_path: Path) -> None:
    """Tagged `[building]` (older registers), or named by a change open in a worktree while main
    still says `[seed]`: the change's `idea:` line alone marks it taken."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _seed("2026-10-01", "Reopen drafts", tag="building"),
        _seed("2026-10-02", "Share drafts"),
        _seed("2026-10-03", "Sync drafts"),
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "seeds")
    assert sdlc.cmd_new(root, "share-drafts", 1, None, worktree=True) == 0
    intent = (
        root / ".claude" / "worktrees" / "001-share-drafts" / ".sdlc" / "work" / "001-share-drafts"
    )
    text = (intent / "intent.md").read_text(encoding="utf-8")
    (intent / "intent.md").write_text(
        text.replace("idea:\n", 'idea: "Share drafts"\n', 1), encoding="utf-8"
    )
    open_changes = sdlc.analyze(root)["open"]
    assert [i["title"] for i in _next(root, open_changes)["items"]] == ["Sync drafts"]


def test_a_seed_waits_while_its_after_seed_is_open(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    first = _seed("2026-10-01", "Reopen drafts")
    second = _seed("2026-10-02", "Share drafts", after='"Reopen drafts"')
    _ideas(root, first, second)
    assert [i["title"] for i in _next(root)["items"]] == ["Reopen drafts"]

    # The first phase shipped, so its entry left the register: the second is next in its series.
    _close(root, "001-reopen-drafts", "Reopen drafts")
    _ideas(root, second)
    [item] = _next(root)["items"]
    assert item["rule"] == "series" and item["label"] == 'next in series after "Reopen drafts"'
    assert _next(root)["warnings"] == []


def test_a_mistyped_after_title_warns_and_is_never_next_in_series(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", "Reopen drafts")
    _ideas(root, _seed("2026-10-02", "Share drafts", after='"Reopen draft"'))
    [item] = _next(root)["items"]
    assert (item["rule"], item["label"]) == ("idea", "idea")
    assert _next(root)["warnings"] == [
        '"Share drafts" waits on "Reopen draft", which is no seed or change'
    ]


def test_a_seed_whose_after_seed_is_being_built_is_ready_but_not_yet_in_series(
    tmp_path: Path,
) -> None:
    root = _repo(tmp_path)
    _ideas(
        root,
        _seed("2026-10-01", "Reopen drafts", tag="building"),
        _seed("2026-10-02", "Share drafts", after='"Reopen drafts"'),
    )
    assert [(i["rule"], i["title"]) for i in _next(root)["items"]] == [("idea", "Share drafts")]


def test_next_up_orders_by_rule(tmp_path: Path) -> None:
    """One candidate per rule, written in reverse order, plus a bug a milestone also groups: it
    comes up once, as a bug."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", "Reopen drafts")
    _ideas(
        root,
        _seed("2026-10-01", "Plain seed"),
        _seed("2026-10-02", "Share drafts", after='"Reopen drafts"'),
        _seed("2026-10-03", "Grouped seed"),
        _seed("2026-10-04", "Drafts lose their title", tag="bug"),
        _seed("2026-10-05", "Grouped bug", tag="bug"),
        _nit("003-1", "style", "2026-10-04"),
    )
    _direction(
        root,
        _milestone("M1", "Drafts reopen", '"Grouped bug", "Grouped seed"'),
    )
    items = _next(root)["items"]
    assert [(i["rule"], i["title"]) for i in items] == [
        ("bug", "Drafts lose their title"),
        ("bug", "Grouped bug"),
        ("milestone", "Grouped seed"),
        ("series", "Share drafts"),
        ("nits", "[style] 1 open, cost S"),
        ("idea", "Plain seed"),
    ]
    assert items[2]["label"] == "M1 (Drafts reopen)"
    # No `Priority:` or `Theme:` line anywhere: the order is today's, and nothing has a theme
    # but the nits.
    assert [i["theme"] for i in items] == [None, None, None, None, "style", None]


@pytest.mark.parametrize("tag", ["idea", "seed"])
def test_milestones_put_forward_their_first_ready_seed_in_doc_order(
    tmp_path: Path, tag: str
) -> None:
    """An older `[seed]` entry is put forward exactly as an `[idea]` is."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _seed("2026-10-01", "Older seed", tag),
        _seed("2026-10-02", "Second in M2", tag),
        _seed("2026-10-03", "First in M2", tag),
        _seed("2026-10-04", "Only in M1", tag),
    )
    _direction(
        root,
        _milestone("M1", "First goal", '"Only in M1"'),
        _milestone("M2", "Second goal", '"First in M2", "Second in M2"'),
    )
    got = [(i["rule"], i["title"]) for i in _next(root)["items"]]
    assert got == [
        ("milestone", "Only in M1"),
        ("milestone", "First in M2"),
        ("idea", "Older seed"),
        ("idea", "Second in M2"),
    ]


def test_next_up_is_the_same_with_and_without_serves_lines(tmp_path: Path) -> None:
    """092 R4: a milestone's `Serves:` line changes nothing status puts forward."""
    root = _repo(tmp_path)
    _ideas(root, _seed("2026-10-01", "Only in M1"), _seed("2026-10-02", "Loose"))
    _direction(root, _milestone("M1", "First goal", '"Only in M1"'))
    before = _next(root)
    _direction(root, _milestone("M1", "First goal", '"Only in M1"\nServes: G1, O4'))
    assert _next(root) == before
    assert [i["rule"] for i in before["items"]] == ["milestone", "idea"]


def test_proposed_intents_leave_goals_and_milestones_alone(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """341 R2: `- I<n>.` lines change nothing `direction_open()`'s goals and milestones,
    `_uncited()` or `next_up()` give; `direction_open()` lists the open ones under `intents`, and
    `status --json` carries them."""
    root = _repo(tmp_path)
    _ideas(root, _seed("2026-10-01", "Only in M1"), _seed("2026-10-02", "Loose"))
    cfg = sdlc.load_config(root)[0]
    base = "# Direction\n\n## Goals\n\n- G1. Ship drafts (O1)\n\n## Milestones\n\n" + _milestone(
        "M1", "First goal", '"Only in M1"\nServes: G1'
    )
    intents = (
        "## Proposed intents\n\n- I1. Keep drafts across devices\n"
        "- ~~I2. Export drafts~~ Dropped: nobody asked\n"
    )

    def seen() -> tuple:
        opened = sdlc.direction_open(root, cfg)
        items = sdlc.direction_items(sdlc._direction_text(root, cfg))["items"]
        uncited = sdlc.retro._uncited(items, [])
        return opened, uncited, _next(root)

    _write(root, ".sdlc/DIRECTION.md", base)
    before = seen()
    _write(root, ".sdlc/DIRECTION.md", base + "\n" + intents)
    after = seen()
    assert before[0]["intents"] == []
    assert after[0]["intents"] == [{"id": "I1", "title": "Keep drafts across devices"}]
    for key in ("goals", "milestones", "problems"):
        assert after[0][key] == before[0][key], key
    assert after[1] == before[1] and [r["id"] for r in after[1]] == ["G1", "M1"]
    assert after[2] == before[2]
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--json"])
    sdlc.main()
    direction = json.loads(capsys.readouterr().out)["direction"]
    assert direction["intents"] == [{"id": "I1", "title": "Keep drafts across devices"}]


def test_nits_of_cost_s_come_one_line_per_theme_oldest_first(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    nits = (
        _nit("003-1", "style", "2026-10-10")
        + _nit("003-2", "style", "2026-10-12")
        + _nit("004-1", "robustness", "2026-10-05")
        + _nit("004-2", "tests", "2026-10-01", cost="M")
    )
    _ideas(root, nits)
    items = _next(root)["items"]
    assert [i["title"] for i in items] == ["[robustness] 1 open, cost S", "[style] 2 open, cost S"]
    assert items[0]["command"] == "/sdlc:intent pay down the [robustness] nits"
    assert items[0]["age_days"] == 20


@pytest.mark.portable
def test_status_prints_ten_then_counts_the_rest(tmp_path: Path, capsys, monkeypatch) -> None:
    root = _repo(tmp_path)
    _ideas(root, *(_seed(f"2026-10-{n:02}", f"Seed number {n}") for n in range(1, 13)))
    out = _status(root, capsys, monkeypatch)
    head = "■ Next up: 12\n    Not started: 12 · In progress: 0\n"
    section = out.split(head, 1)[1].split("\n\n", 1)[0].splitlines()
    assert section[:2] == ["    Ready to build: 0", "    Needs a decision: 12"]
    assert section[2].startswith("      idea  Seed number 1  (")
    assert section[2].endswith("→ /sdlc:intent 2026-10-01-1")
    assert section[12] == "    (+2 more: status --all)"
    assert section[13] == "    Themes:"
    assert section[14].startswith("      (no theme)  12 (12 ideas), oldest ")
    # Before the nudges and the problems, after everything that was there already.
    assert out.index("■ Next up") < out.index("■ Problems")


def test_a_milestone_with_nothing_left_says_so(tmp_path: Path, capsys, monkeypatch) -> None:
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", "Reopen drafts")
    _ideas(root, _seed("2026-10-02", "Share drafts"))
    _direction(
        root,
        _milestone("M1", "Drafts reopen", '001, "Reopen drafts"'),
        _milestone("M2", "Drafts are shared", '"Share drafts"'),
    )
    assert _next(root)["done_milestones"] == ["M1"]
    out = _status(root, capsys, monkeypatch)
    assert "    M1 has nothing left in its groups: /sdlc:retro decides whether it's done" in out


def test_next_up_walks_main_s_history_once(tmp_path: Path, monkeypatch) -> None:
    """R7 (nit 2026-10-25-15): an open milestone and a dangling `After:` both read the closed
    changes; one walk serves them, since every closed intent is read on each."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", "Reopen drafts")
    _ideas(root, _seed("2026-10-02", "Share drafts", after='"No such seed"'))
    _direction(root, _milestone("M1", "Drafts reopen", '001, "Reopen drafts"'))
    walks = []
    real = sdlc.closed_changes

    def counted(*args, **kw):
        walks.append(args[1:])
        return real(*args, **kw)

    monkeypatch.setattr(sdlc, "closed_changes", counted)
    out = _next(root)
    assert out["done_milestones"] == ["M1"] and out["warnings"], "both readers ran"
    assert len(walks) == 1, walks


def test_after_lines_that_can_never_be_met_warn_and_never_fail_check(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    root = _repo(tmp_path)
    _ideas(
        root,
        _seed("2026-10-01", "Share drafts", after='"No such seed"'),
        _seed("2026-10-02", "Sync drafts", after='"Merge drafts"'),
        _seed("2026-10-03", "Merge drafts", after='"Sync drafts"'),
    )
    warnings = _next(root)["warnings"]
    assert warnings == [
        '"Share drafts" waits on "No such seed", which is no seed or change',
        'these seeds wait on each other, so none will come up: "Sync drafts", "Merge drafts"',
    ]
    out = _status(root, capsys, monkeypatch)
    assert f"    ⚠  {warnings[1]}" in out
    monkeypatch.setattr("sys.argv", ["sdlc.py", "vet", "--strict"])
    assert sdlc.main() == 0


def test_a_loop_through_a_later_after_title_is_warned(tmp_path: Path) -> None:
    """Sync drafts waits first on Print drafts, which waits on a seed in no loop; the loop runs
    through its second title."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _seed("2026-10-01", "Sync drafts", after='"Print drafts", "Merge drafts"'),
        _seed("2026-10-02", "Print drafts", after='"Plain seed"'),
        _seed("2026-10-03", "Merge drafts", after='"Sync drafts"'),
        _seed("2026-10-04", "Plain seed"),
    )
    assert _next(root)["warnings"] == [
        'these seeds wait on each other, so none will come up: "Sync drafts", "Merge drafts"',
    ]


def _entry(day: str, title: str, tag: str = "idea", *lines: str) -> str:
    body = "".join(f"{line}\n" for line in lines)
    return f"## [{day}-1] [{tag}] {title}\n\nWhy it's worth doing.\n{body}\n"


@pytest.mark.portable
def test_priority_reads_high_med_low_and_reports_a_bad_word(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Reopen drafts", "idea", "Priority: High"),
        _entry("2026-10-02", "Share drafts", "idea", "Priority: urgent"),
        _entry("2026-10-03", "Sync drafts", "idea", "Priority: med"),
        _nit("004-1", "style", "2026-10-04").replace("low\n", "low\nPriority: high\n"),
    )
    got = {e["title"]: sdlc.entry_priority(e) for e in sdlc.inbox_entries(root)}
    assert got["Reopen drafts"] == "high" and got["Sync drafts"] == "med"
    problems = [p["detail"] for p in sdlc.analyze(root)["problems"] if p["kind"] == "priority"]
    assert problems == [
        "2026-10-02-1: Priority must be one of high|med|low, got 'urgent'",
        "2026-10-04-1: a nit has no Priority: its Cost: and Value: rank it",
    ]


@pytest.mark.portable
def test_priority_high_ranks_first_and_low_last(tmp_path: Path) -> None:
    """High comes before every rule, a high bug by severity before a high idea, low after every
    rule, and a high seed a milestone also groups comes up once, as high."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Plain seed"),
        _entry("2026-10-02", "Ignored seed", "idea", "Priority: low"),
        _entry("2026-10-03", "Grouped seed"),
        _entry("2026-10-04", "Grouped urgent seed", "idea", "Priority: high"),
        _entry("2026-10-05", "Drafts lose their title", "bug", "Severity: high"),
        _entry("2026-10-06", "Urgent idea", "idea", "Priority: high"),
        _entry("2026-10-07", "Urgent bug", "bug", "Severity: low", "Priority: high"),
        _entry("2026-10-08", "Plain seed with med", "idea", "Priority: med"),
    )
    _direction(root, _milestone("M1", "Drafts reopen", '"Grouped urgent seed", "Grouped seed"'))
    items = _next(root)["items"]
    assert [(i["rule"], i["title"]) for i in items] == [
        ("priority", "Urgent bug"),
        ("priority", "Grouped urgent seed"),
        ("priority", "Urgent idea"),
        ("bug", "Drafts lose their title"),
        ("milestone", "Grouped seed"),
        ("idea", "Plain seed"),
        ("idea", "Plain seed with med"),
        ("low", "Ignored seed"),
    ]
    assert items[0]["label"] == "priority high · bug low"
    assert items[-1]["label"] == "priority low · idea"


def _mixed(root: Path) -> None:
    """One entry for every rule: high, bug, milestone, series, nits, idea, low."""
    _ideas(
        root,
        _entry("2026-10-01", "Plain seed"),
        _entry("2026-10-02", "Ignored seed", "idea", "Priority: low"),
        _entry("2026-10-03", "Grouped seed"),
        _entry("2026-10-04", "Urgent idea", "idea", "Priority: high"),
        _entry("2026-10-05", "Drafts lose their title", "bug", "Severity: high"),
        _entry("2026-10-06", "Follows a shipped one", "idea", 'After: "Reopen drafts"'),
        _nit("007-1", "style", "2026-10-07"),
    )
    _direction(root, _milestone("M1", "Drafts reopen", '"Grouped seed"'))
    _close(root, "001-reopen-drafts", "Reopen drafts")


@pytest.mark.portable
def test_each_rule_is_ready_or_needs_a_decision(tmp_path: Path) -> None:
    """R1: what a person or a review already weighed is ready; a seed no one ranked waits on the
    person, whatever its age."""
    root = _repo(tmp_path)
    _mixed(root)
    got = {i["rule"]: i["group"] for i in _next(root)["items"]}
    assert got == {
        "priority": "ready", "bug": "ready", "milestone": "ready", "series": "ready",
        "nits": "ready", "idea": "decide", "low": "decide",
    }  # fmt: skip


@pytest.mark.portable
def test_status_splits_next_up_into_ready_then_decide(tmp_path: Path, capsys, monkeypatch) -> None:
    """R2: ready lines first, then the seeds that need a decision with the low ones counted, under
    one cap; an empty group still says so."""
    root = _repo(tmp_path)
    _mixed(root)
    out = _status(root, capsys, monkeypatch)
    head = "■ Next up: 7\n    Not started: 7 · In progress: 0\n"
    section = out.split(head, 1)[1].split("    Themes:", 1)[0].splitlines()
    heads = [s for s in section if not s.startswith("      ")]
    assert heads == ["    Ready to build: 5", "    Needs a decision: 2 (1 low)"]
    assert section.index("    Needs a decision: 2 (1 low)") == 6, "five ready lines come first"
    assert "Plain seed" in section[7] and "Ignored seed" in section[8]
    root = _repo(tmp_path / "plain")
    _ideas(root, _entry("2026-10-01", "Plain seed"))
    out = _status(root, capsys, monkeypatch)
    assert "    Ready to build: 0\n    Needs a decision: 1\n      idea  Plain seed" in out


@pytest.mark.portable
def test_status_all_offers_a_theme_s_ideas_as_one_change(tmp_path: Path, capsys, monkeypatch):
    """R3: a theme holding two or more entries, one an idea or a bug, prints the command that
    takes them all (306: its nits too)."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
        _entry("2026-10-02", "Sync drafts", "idea", "Theme: drafts"),
        _entry("2026-10-03", "Lint the docs", "idea", "Theme: docs"),
        _nit("004-1", "docs", "2026-10-04"),
        _entry("2026-10-05", "Unthemed one"),
        _entry("2026-10-06", "Unthemed two"),
    )
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--all"])
    sdlc.main()
    out = capsys.readouterr().out
    assert "      → /sdlc:intent 2026-10-01-1 2026-10-02-1  (the theme as one change)" in out
    assert "→ /sdlc:intent 2026-10-03-1 2026-10-04-1  (the theme" in out, "an idea and a nit (306)"
    assert "2026-10-05-1 2026-10-06-1" not in out, "ideas with no theme share nothing"


@pytest.mark.portable
def test_a_change_taking_two_seeds_leaves_both_out(tmp_path: Path) -> None:
    """R6: an open change whose `idea:` lists two seeds builds both, so neither comes up."""
    root = _repo(tmp_path)
    _ideas(root, _entry("2026-10-01", "Share drafts"), _entry("2026-10-02", "Sync drafts"))
    building = [{"id": "009", "slug": "drafts", "ideas": ["2026-10-01-1", "2026-10-02-1"]}]
    assert _next(root, building)["items"] == []


@pytest.mark.portable
def test_a_milestone_seed_shipped_second_on_an_idea_line_is_shipped(tmp_path: Path) -> None:
    """R6: a closed change that took two seeds shipped both, so the milestone has nothing left."""
    root = _repo(tmp_path)
    _ideas(root, _entry("2026-10-03", "Unrelated seed"))
    _direction(root, _milestone("M1", "Drafts reopen", "2026-10-01-1, 2026-10-02-1"))
    _close(root, "001-drafts", "[2026-10-01-1, 2026-10-02-1]")
    assert _next(root)["done_milestones"] == ["M1"]


def test_status_counts_a_milestone_with_a_retired_seed_done(tmp_path: Path) -> None:
    """176 R11: a grouped seed retired by `inbox-commit` reads `dropped`, and a milestone whose
    rows are all closed, shipped, dropped or vanished has nothing left, as before."""
    root = _repo(tmp_path)
    _ideas(root, _seed("2026-10-02", "Share drafts"))
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "File 2026-10-02-1")
    _ideas(root)
    _git(root, "commit", "-q", "-am", "Retire 2026-10-02-1")
    _close(root, "001-reopen-drafts", "Reopen drafts")
    _direction(root, _milestone("M1", "Drafts", '001, "Share drafts"'))
    verdicts = sdlc._milestone_verdicts(
        root, sdlc.direction_items((root / ".sdlc/DIRECTION.md").read_text())["items"], [], "main"
    )
    assert [r["verdict"] for r in verdicts["M1"]] == ["closed", "dropped"]
    assert _next(root)["done_milestones"] == ["M1"]


@pytest.mark.portable
def test_themes_count_every_open_entry_by_kind_best_ranked_first(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """A theme groups ideas, bugs and nits of any cost; themes come in the order of their best
    line, one with no line after those with one, and the entries with no theme last."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Plain seed"),
        _entry("2026-10-02", "Share drafts", "idea", "Theme: drafts"),
        _entry("2026-10-03", "Drafts lose their title", "bug", "Severity: high", "Theme: drafts"),
        _nit("004-1", "drafts", "2026-10-04", cost="M"),
        _nit("005-1", "style", "2026-10-05", cost="M"),
        _nit("006-1", "tests", "2026-10-06"),
    )
    nxt = _next(root)
    assert [i["theme"] for i in nxt["items"]] == ["drafts", "tests", None, "drafts"]
    assert [(t["theme"], t["counts"]) for t in nxt["themes"]] == [
        ("drafts", {"idea": 1, "bug": 1, "nit": 1}),
        ("tests", {"nit": 1}),
        ("style", {"nit": 1}),
        ("(no theme)", {"idea": 1}),
    ]
    out = _status(root, capsys, monkeypatch)
    assert "    bug high  [drafts] Drafts lose their title  (" in out
    assert "      drafts  3 (1 bug, 1 idea, 1 nit), oldest " in out


@pytest.mark.portable
def test_status_all_lists_every_candidate_once_by_theme(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    root = _repo(tmp_path)
    _ideas(
        root,
        *(_entry(f"2026-10-{n:02}", f"Seed number {n}") for n in range(1, 13)),
        _entry("2026-10-13", "Share drafts", "idea", "Theme: drafts"),
        _nit("004-1", "drafts", "2026-10-14", cost="M"),
    )
    groups = _next(root)["all"]
    assert [g["theme"] for g in groups] == ["drafts", "(no theme)"]
    titles = [i["title"] for g in groups for i in g["items"]]
    assert len(titles) == len(set(titles)) == 14
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--all"])
    sdlc.main()
    out = capsys.readouterr().out
    assert "    drafts\n      idea  Share drafts  (" in out
    assert "      nit M  A small thing in drafts  (" in out
    assert "more: status --all" not in out
    assert all(f"  Seed number {n}  (" in out for n in range(1, 13))


@pytest.mark.portable
def test_open_change_shows_when_it_was_last_touched(tmp_path: Path, capsys, monkeypatch) -> None:
    """From the newest of its own commits and its worktree's changed files: quiet after a day."""
    root = _repo(tmp_path)
    assert sdlc.cmd_new(root, "share-drafts", 1, None, worktree=True) == 0
    tree = root / ".claude" / "worktrees" / "001-share-drafts"
    old = sdlc.datetime.now(sdlc.UTC).timestamp() - 2 * 24 * 3600
    for rel in sdlc._dirty_paths(tree):
        os.utime(tree / rel, (old, old))
    capsys.readouterr()

    def line() -> str:
        out = _status(root, capsys, monkeypatch).splitlines()
        return next(x for x in out if x.startswith("    001  "))

    assert line().endswith("· quiet, touched 2d ago")
    (tree / ".sdlc" / "work" / "001-share-drafts" / "notes.md").write_text("x\n", encoding="utf-8")
    assert line().endswith("· touched 0m ago")


@pytest.mark.portable
def test_a_folder_in_the_main_checkout_is_touched_only_by_its_own_files(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    root = _repo(tmp_path)
    assert sdlc.cmd_new(root, "share-drafts", 1, None) == 0
    old = sdlc.datetime.now(sdlc.UTC).timestamp() - 2 * 24 * 3600
    for rel in sdlc._dirty_paths(root):
        os.utime(root / rel, (old, old))
    (root / "README.md").write_text("an unrelated edit\n", encoding="utf-8")
    capsys.readouterr()
    out = _status(root, capsys, monkeypatch).splitlines()
    assert next(x for x in out if x.startswith("    001  ")).endswith("· quiet, touched 2d ago")


# A stop record as `factory.py verdicts --record` writes one (its `stop_text()`; the patterns are
# pinned by `tests/test_metrics.py`), one problem longer than a line.
STOP_NEXT = "fix its cause, then /sdlc-factory:build 001, or ship it by hand with /sdlc:ship 001"
STOP_LONG = "reviews/round-1/verified.md answers code: " + "a change asked for at length " * 6
STOP_RECORD = (
    f"STOPPED: rerun\nNEXT: {STOP_NEXT}\n\n"
    "- PROBLEM: the gate failed 3 times in round 1: exit 3\n"
    f"- PROBLEM: {STOP_LONG.strip()}\n"
)


@pytest.mark.portable
def test_a_stopped_factory_run_is_marked_on_its_status_line(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """R10: a stopped run reads `stopped`, never `quiet`, with each problem and the way on under
    its title; at any stage but `build` its record is read past, and `vet` sees no problem."""
    root = _repo(tmp_path)
    assert sdlc.cmd_new(root, "share-drafts", 1, None, worktree=True) == 0
    tree = root / ".claude" / "worktrees" / "001-share-drafts"
    folder = tree / ".sdlc" / "work" / "001-share-drafts"
    intent = folder / "intent.md"
    intent.write_text(intent.read_text("utf-8").replace("stage: plan", "stage: build"), "utf-8")
    _write(folder, "runs/stopped.md", STOP_RECORD)
    old = sdlc.datetime.now(sdlc.UTC).timestamp() - 2 * 24 * 3600
    for rel in sdlc._dirty_paths(tree):
        for path in (tree / rel, *(tree / rel).rglob("*")):
            os.utime(path, (old, old))
    capsys.readouterr()

    out = _status(root, capsys, monkeypatch).splitlines()
    at = next(i for i, x in enumerate(out) if x.startswith("    001  "))
    assert out[at].endswith("· stopped, touched 2d ago") and "quiet" not in out[at]
    below = [x.strip() for x in out[at + 2 : at + 5]]
    assert below[0] == "⚠ the gate failed 3 times in round 1: exit 3"
    assert below[1].startswith("⚠ reviews/round-1/verified.md answers code: a change")
    assert below[1].endswith("…") and len(out[at + 3]) <= 100, "one problem, one line"
    assert below[2] == f"→ {STOP_NEXT}"
    monkeypatch.setattr("sys.argv", ["sdlc.py", "vet", "--strict"])
    sdlc.main()
    with_stop = capsys.readouterr().out
    (folder / "runs" / "stopped.md").rename(folder / "runs" / "aside.md")
    sdlc.main()
    assert capsys.readouterr().out == with_stop, "a stop is not a broken pipeline"
    (folder / "runs" / "aside.md").rename(folder / "runs" / "stopped.md")

    intent.write_text(intent.read_text("utf-8").replace("stage: build", "stage: plan"), "utf-8")
    out = _status(root, capsys, monkeypatch)
    line = next(x for x in out.splitlines() if x.startswith("    001  "))
    assert "stopped" not in line and "⚠ the gate" not in out and STOP_NEXT not in out


@pytest.mark.portable
def test_status_counts_the_themeless_under_themes(tmp_path: Path, capsys, monkeypatch) -> None:
    """626 R10: ideas and bugs without a theme are counted under `Themes:`, waiting ones too, and
    no line points at a themes pass; a themed one, a nit or a seed being built is never counted."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Reopen drafts"),
        _entry("2026-10-02", "Share drafts", "idea", 'After: "Reopen drafts"'),
        _entry("2026-10-03", "Drafts lose their title", "bug", "Severity: high"),
        _entry("2026-10-04", "Sync drafts"),
        _entry("2026-10-05", "Merge drafts", "idea", "Theme: drafts"),
        _entry("2026-10-06", "Rename drafts", "building"),
        _nit("004-1", "style", "2026-10-07"),
        _entry("2026-10-08", "Print drafts"),
    )
    assert "themeless" not in _next(root)
    out = _status(root, capsys, monkeypatch)
    assert "      (no theme)  5 (1 bug, 4 ideas), oldest " in out
    assert "--themes" not in out and "have no theme" not in out


@pytest.mark.portable
def test_inbox_commit_records_a_themes_pass_as_one_update(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    plain = [
        _entry("2026-10-01", "Reopen drafts"),
        _entry("2026-10-02", "Drafts lose their title", "bug", "Severity: high"),
        _entry("2026-10-03", "Share drafts"),
        _entry("2026-10-04", "Sync drafts"),
    ]
    _ideas(root, *plain)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "seeds")
    themed = [e.replace("doing.\n", "doing.\nTheme: drafts\n", 1) for e in plain[:3]]
    _ideas(root, *themed, plain[3])
    assert sdlc.cmd_inbox_commit(root) == 0, capsys.readouterr().out
    assert _git(root, "log", "-1", "--format=%s") == (
        "Update 2026-10-01-1, 2026-10-02-1, 2026-10-03-1"
    )
    diff = _git(root, "show", "--format=", "-U0", "HEAD").splitlines()
    assert [d for d in diff if d[:1] in "+-" and d[:3] not in ("+++", "---")] == [
        "+Theme: drafts"
    ] * 3
    assert _git(root, "status", "--short") == ""


@pytest.mark.portable
def test_next_up_lists_what_open_changes_build(tmp_path: Path) -> None:
    """100 R3: an open change's `idea:` or `fixes:` line marks its entry taken, with no tag on it,
    and `building` names the change; a legacy `[building]` tag nobody names counts with none."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Share drafts"),
        _entry("2026-10-02", "Sync drafts"),
        _entry("2026-10-03", "Saving twice", "bug", "Severity: high"),
        _entry("2026-10-04", "Rename drafts", "building"),
    )
    building = [
        {"id": "009", "slug": "share", "ideas": ["2026-10-01-1"]},
        {"id": "010", "slug": "fix-save", "fixes": ["2026-10-03-1"]},
    ]
    nxt = _next(root, building)
    assert [i["title"] for i in nxt["items"]] == ["Sync drafts"]
    assert nxt["building"] == [
        {"id": "2026-10-01-1", "title": "Share drafts", "kind": "idea", "change": "009-share"},
        {"id": "2026-10-03-1", "title": "Saving twice", "kind": "bug", "change": "010-fix-save"},
        {"id": "2026-10-04-1", "title": "Rename drafts", "kind": "idea", "change": None},
    ]


def test_status_counts_and_lists_what_is_being_built(tmp_path: Path, capsys, monkeypatch) -> None:
    """100 R3: plain `status` counts the seeds being built, `--all` lists each with its change, or
    as tagged when only a legacy tag says so."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Share drafts"),
        _entry("2026-10-02", "Sync drafts"),
        _entry("2026-10-04", "Rename drafts", "building"),
    )
    _write(
        root,
        ".sdlc/work/009-share/intent.md",
        "---\nid: 009\nslug: share\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
        "updated: 2026-10-20\nidea: 2026-10-01-1\n---\n\n# 009 — share\n",
    )
    out = _status(root, capsys, monkeypatch)
    assert "    2 being built\n" in out
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--all"])
    sdlc.main()
    out = capsys.readouterr().out
    assert "      2026-10-01-1 Share drafts — 009-share\n" in out
    assert "      2026-10-04-1 Rename drafts — tagged [building]\n" in out


# ---------------------------------------------------------------- 284: the command a seed names


def _factory_on(monkeypatch) -> None:
    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, "project"))


@pytest.mark.portable
def test_a_seed_names_build_with_the_factory_on(tmp_path: Path, monkeypatch) -> None:
    """284: with the factory enabled a seed's command is build's, which opens and builds it behind
    one question; with it off, intent's, never build's."""
    root = _repo(tmp_path)
    _ideas(root, _entry("2026-10-01", "Keep drafts"), _entry("2026-10-02", "A bug", "bug"))
    off = [i["command"] for i in _next(root)["items"]]
    assert off == ["/sdlc:intent 2026-10-02-1", "/sdlc:intent 2026-10-01-1"]
    _factory_on(monkeypatch)
    on = [i["command"] for i in _next(root)["items"]]
    assert on == ["/sdlc-factory:build 2026-10-02-1", "/sdlc-factory:build 2026-10-01-1"]


@pytest.mark.portable
def test_a_seed_neither_path_opens_names_its_fix(tmp_path: Path, monkeypatch) -> None:
    """284: an `Issue:` line that isn't `#N` is refused by intent and build alike, so the line
    names fixing the entry; an ignored `.sdlc/work/` names `/sdlc:setup`, nits included."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Keep drafts", "idea", "Issue: soon"),
        _entry("2026-10-02", "Share drafts", "idea", "Issue: #12"),
        _nit("004-1", "docs", "2026-10-04"),
    )
    for on in (False, True):
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home, on=on: (on, None))
        commands = {i["title"]: i["command"] for i in _next(root)["items"]}
        assert commands["Keep drafts"] == "fix 2026-10-01-1's Issue: line (#N) first"
        assert commands["Share drafts"].endswith(" 2026-10-02-1")
    monkeypatch.setattr(sdlc, "ignore_reading", lambda home, errors=None: (True, []))
    items = _next(root)["items"]
    assert {i["command"] for i in items} == {"/sdlc:setup"}, items


@pytest.mark.portable
def test_status_all_names_build_for_a_theme_with_the_factory_on(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """284: a theme taken as one change is build's, through status's own printing, its nit
    included (306)."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
        _entry("2026-10-02", "Sync drafts", "idea", "Theme: drafts"),
        _nit("004-1", "drafts", "2026-10-04"),
    )
    _factory_on(monkeypatch)
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--all"])
    sdlc.main()
    out = capsys.readouterr().out
    group = (
        "→ /sdlc-factory:build 2026-10-01-1 2026-10-02-1 2026-10-04-1  (the theme as one change)"
    )
    assert group in out
    assert "→ /sdlc-factory:build 2026-10-01-1\n" in out
    assert "→ /sdlc:intent pay down the [drafts] nits" in out, "free words stay intent's"


# ---------------------------------------------------------------- 306: drafts and whole themes


def _draft(root: Path, *ids: str, opened: bool = False) -> None:
    """A seed draft folder led by `ids[0]`, holding `ids`, as `factory.py seed` writes one."""
    folder = root / ".sdlc" / "reports" / "seeds" / ids[0]
    folder.mkdir(parents=True)
    text = "".join(f"## [{i}] [idea] Seed {i}\n\nIts text.\n\n" for i in ids)
    (folder / "entry.md").write_text(text, encoding="utf-8", newline="\n")
    if opened:
        (folder / "opened").write_text("", encoding="utf-8", newline="\n")


@pytest.mark.portable
def test_a_seed_another_draft_holds_names_its_draft(tmp_path: Path, monkeypatch) -> None:
    """306: a seed another lead's draft holds names that draft, never build, factory on or off;
    the draft's lead names its whole group; an opened draft, whose change takes its seeds, and a
    lead's draft of itself alone leave every line as before."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Keep drafts"),
        _entry("2026-10-02", "Share drafts"),
        _entry("2026-10-03", "Sync drafts"),
        _entry("2026-10-04", "Trim drafts"),
    )
    _draft(root, "2026-10-01-1", "2026-10-02-1")
    _draft(root, "2026-10-03-1")
    _draft(root, "2026-10-04-1", "2026-10-02-1", opened=True)
    for on in (True, False):
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home, on=on: (on, None))
        commands = {i["id"]: i["command"] for i in _next(root)["items"]}
        assert commands["2026-10-02-1"] == "held by seed 2026-10-01-1's draft", commands
        way = "/sdlc-factory:build" if on else "/sdlc:intent"
        lead = "2026-10-01-1 2026-10-02-1" if on else "2026-10-01-1"
        assert commands["2026-10-01-1"] == f"{way} {lead}", commands
        assert commands["2026-10-03-1"] == f"{way} 2026-10-03-1", commands
        assert commands["2026-10-04-1"] == f"{way} 2026-10-04-1", commands
    monkeypatch.setattr(sdlc, "ignore_reading", lambda home, errors=None: (True, []))
    assert {i["command"] for i in _next(root)["items"]} == {"/sdlc:setup"}


@pytest.mark.portable
def test_a_themes_group_takes_its_bugs_and_nits(tmp_path: Path, monkeypatch) -> None:
    """306: a theme's group names its ideas and bugs as ranked, then its nits, as one change; a
    theme of one idea and a nit is offered, one of nits alone and one of a lone idea are not."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
        _entry("2026-10-02", "Saving twice", "bug", "Theme: drafts", "Severity: high"),
        _nit("004-1", "drafts", "2026-10-04"),
        _entry("2026-10-05", "Keep logs", "idea", "Theme: logs"),
        _nit("006-1", "logs", "2026-10-06"),
        _nit("007-1", "tidy", "2026-10-07"),
        _nit("008-1", "tidy", "2026-10-08"),
        _entry("2026-10-09", "Lone idea", "idea", "Theme: lone"),
    )
    _factory_on(monkeypatch)
    groups = {g["theme"]: g["command"] for g in _next(root)["all"]}
    assert groups == {
        "drafts": "/sdlc-factory:build 2026-10-02-1 2026-10-01-1 2026-10-04-1",
        "logs": "/sdlc-factory:build 2026-10-05-1 2026-10-06-1",
        "tidy": None,
        "lone": None,
    }, groups


@pytest.mark.portable
def test_a_themes_group_leaves_out_what_is_taken(tmp_path: Path, monkeypatch) -> None:
    """306: a theme's group leaves out a seed or nit a draft holds and a nit an open change takes
    in, and offers nothing once fewer than two entries, or no idea or bug, are left."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
        _entry("2026-10-02", "Sync drafts", "idea", "Theme: drafts"),
        _entry("2026-10-03", "Keep drafts", "idea", "Theme: drafts"),
        _nit("004-1", "drafts", "2026-10-04"),
        _nit("005-1", "drafts", "2026-10-05"),
        _nit("006-1", "drafts", "2026-10-06"),
        _entry("2026-10-07", "Keep logs", "idea", "Theme: logs"),
        _entry("2026-10-08", "Trim logs", "idea", "Theme: logs"),
    )
    _draft(root, "2026-10-01-1", "2026-10-05-1")
    _draft(root, "2026-10-08-1")
    _write(
        root,
        ".sdlc/work/009-tidy/intent.md",
        "---\nid: 009\nslug: tidy\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
        "updated: 2026-10-20\n---\n\n# 009 — tidy\n\n## Approach\n\n"
        "Nits taken in: 2026-10-06-1.\n",
    )
    _factory_on(monkeypatch)
    groups = {g["theme"]: g["command"] for g in _next(root)["all"]}
    assert groups["drafts"] == "/sdlc-factory:build 2026-10-02-1 2026-10-03-1 2026-10-04-1"
    assert groups["logs"] is None, "a lead's own draft is taken too: its line resumes it"


@pytest.mark.portable
def test_a_nit_on_a_dropped_changes_line_stays_in_its_group(tmp_path: Path, monkeypatch) -> None:
    """306: a nit an open change names on its `idea:` or `fixes:` line is left out of its theme's
    group; one a dropped change names is not, as `seed` would take it."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
        _nit("004-1", "drafts", "2026-10-04"),
        _nit("005-1", "drafts", "2026-10-05"),
    )
    _factory_on(monkeypatch)
    changes = [
        {"id": "009", "slug": "tidy", "fixes": ["2026-10-04-1"]},
        {"id": "010", "slug": "gone", "stage": "dropped", "ideas": ["2026-10-05-1"]},
    ]
    groups = {g["theme"]: g["command"] for g in _next(root, changes)["all"]}
    assert groups["drafts"] == "/sdlc-factory:build 2026-10-01-1 2026-10-05-1", groups


@pytest.mark.portable
def test_the_nits_lines_leave_out_the_nits_an_open_change_takes(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """506: Next up's `nits` lines count only the cost-S nits no open change takes in: a theme
    whose only one is taken has no line, one with one of two taken counts 1, in `status --json`'s
    `next_up.items` too; a theme nothing takes is as before."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _nit("004-1", "style", "2026-10-04"),
        _nit("005-1", "tests", "2026-10-05"),
        _nit("006-1", "tests", "2026-10-06"),
        _nit("007-1", "robustness", "2026-10-07"),
    )
    _write(
        root,
        ".sdlc/work/009-tidy/intent.md",
        "---\nid: 009\nslug: tidy\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
        "updated: 2026-10-20\n---\n\n# 009 — tidy\n\n## Approach\n\n"
        "Nits taken in: 2026-10-04-1, 2026-10-05-1.\n",
    )
    lines = {
        i["title"]: i["command"] for i in _next(root, [{"id": "009", "slug": "tidy"}])["items"]
    }
    assert lines == {
        "[tests] 1 open, cost S": "/sdlc:intent pay down the [tests] nits",
        "[robustness] 1 open, cost S": "/sdlc:intent pay down the [robustness] nits",
    }, lines
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--json"])
    sdlc.main()
    items = json.loads(capsys.readouterr().out)["next_up"]["items"]
    assert [i["title"] for i in items if i["rule"] == "nits"] == [
        "[tests] 1 open, cost S",
        "[robustness] 1 open, cost S",
    ], items


# ---------------------------------------------------------------- 294: a seed's standing


def _after(day: str, title: str, *after: str) -> str:
    return _entry(day, title, "idea", "After: " + ", ".join(f'"{t}"' for t in after))


@pytest.mark.portable
def test_a_seeds_standing_names_each_after_seed_and_its_change(tmp_path: Path) -> None:
    """294 R1: `seeds` holds every idea and bug with an id: its state, the change taking it, each
    `After:` seed with its id, whether it is still open and the change taking it, and the taken
    ones' numbers on `depends_on`, as text, ascending by value."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Reopen drafts"),
        _entry("2026-10-02", "Share drafts"),
        _after("2026-10-03", "Sync drafts", "Reopen drafts", "Share drafts", "Gone drafts"),
        _entry("2026-10-04", "Saving twice", "bug", "Severity: high"),
        _nit("004-1", "drafts", "2026-10-04"),
    )
    nxt = _next(root, [{"id": "009", "slug": "reopen", "ideas": ["2026-10-01-1"]}])
    seeds = nxt["seeds"]
    assert set(seeds) == {"2026-10-01-1", "2026-10-02-1", "2026-10-03-1", "2026-10-04-1"}
    assert seeds["2026-10-01-1"] == {
        "state": "building", "change": "009-reopen", "after": [], "depends_on": [],
    }  # fmt: skip
    assert seeds["2026-10-04-1"] == {
        "state": "ready", "change": None, "after": [], "depends_on": [],
    }  # fmt: skip
    assert seeds["2026-10-03-1"] == {
        "state": "waiting",
        "change": None,
        "after": [
            {"id": "2026-10-01-1", "title": "Reopen drafts", "open": True, "change": "009-reopen"},
            {"id": "2026-10-02-1", "title": "Share drafts", "open": True, "change": None},
            {"id": None, "title": "Gone drafts", "open": False, "change": None},
        ],
        "depends_on": ["009"],
    }

    # Both taken: ready, and the numbers sorted by value, `1000` after `999`.
    nxt = _next(root, [{"id": "1000", "slug": "reopen", "ideas": ["2026-10-01-1"]},
                       {"id": "999", "slug": "share", "ideas": ["2026-10-02-1"]}])  # fmt: skip
    sync = nxt["seeds"]["2026-10-03-1"]
    assert (sync["state"], sync["depends_on"]) == ("ready", ["999", "1000"]), sync

    # Two `After:` seeds taken by one change: its number once.
    nxt = _next(root, [{"id": "009", "slug": "both",
                        "ideas": ["2026-10-01-1", "2026-10-02-1"]}])  # fmt: skip
    assert nxt["seeds"]["2026-10-03-1"]["depends_on"] == ["009"]


@pytest.mark.portable
def test_an_after_seed_held_only_by_a_dropped_change_still_waits(tmp_path: Path) -> None:
    """294 R2: a change at `stage: dropped`, waiting on close, takes no `After:` seed."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Reopen drafts"),
        _after("2026-10-02", "Share drafts", "Reopen drafts"),
    )
    dropped = [{"id": "009", "slug": "reopen", "stage": "dropped", "ideas": ["2026-10-01-1"]}]
    share = _next(root, dropped)["seeds"]["2026-10-02-1"]
    assert share["state"] == "waiting" and share["depends_on"] == [], share
    assert share["after"][0]["change"] is None, share
    assert _next(root, dropped)["waiting"] == 1

    # A live change naming the same seed after the dropped one takes it.
    both = [*dropped, {"id": "010", "slug": "reopen-again", "ideas": ["2026-10-01-1"]}]
    share = _next(root, both)["seeds"]["2026-10-02-1"]
    assert share["state"] == "ready" and share["depends_on"] == ["010"], share
    assert share["after"][0]["change"] == "010-reopen-again", share


@pytest.mark.portable
def test_an_opened_and_held_seed_is_building_not_waiting(tmp_path: Path) -> None:
    """294 R3: once a change names the seed on `idea:`, it is `building`, in neither `items` nor
    the waiting count, so never both a waiting seed and a held change."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Reopen drafts"),
        _after("2026-10-02", "Share drafts", "Reopen drafts"),
    )
    nxt = _next(root, [{"id": "009", "slug": "reopen", "ideas": ["2026-10-01-1"]},
                       {"id": "010", "slug": "share", "stage": "plan",
                        "ideas": ["2026-10-02-1"]}])  # fmt: skip
    share = nxt["seeds"]["2026-10-02-1"]
    assert (share["state"], share["change"]) == ("building", "010-share"), share
    assert nxt["items"] == [] and nxt["waiting"] == 0


def test_status_json_carries_each_seeds_standing(tmp_path: Path, capsys, monkeypatch) -> None:
    """294 R4: `status --json` gives `next_up.seeds` beside `items` and `warnings`, `items` as
    `next_up()` ranks them."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Reopen drafts"),
        _after("2026-10-02", "Share drafts", "Reopen drafts"),
        _entry("2026-10-03", "Sync drafts"),
    )
    _write(
        root,
        ".sdlc/work/009-reopen/intent.md",
        "---\nid: 009\nslug: reopen\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
        "updated: 2026-10-20\nidea: 2026-10-01-1\n---\n\n# 009 — reopen\n",
    )
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--json"])
    sdlc.main()
    data = json.loads(capsys.readouterr().out)["next_up"]
    assert set(data) == {
        "items", "warnings", "seeds", "startable", "not_started", "in_progress", "drafts",
    }  # fmt: skip
    # 455 R2: what can start now, beside them: Share and Sync drafts, Reopen being built (Share's
    # `After:` seed is being built, so it is ready, as `next_up()` reads it).
    assert data["startable"] == 2, data["startable"]
    assert data["seeds"]["2026-10-02-1"]["depends_on"] == ["009"]
    a = sdlc.analyze(root)
    cfg = sdlc.load_config(root)[0]
    want = sdlc.next_up(root, cfg, a["holding"], date.fromisoformat(a["today"]))
    assert json.dumps(data["items"]) == json.dumps(want["items"])


# ---------------------------------------------------------------- 455: what can start now


@pytest.mark.portable
def test_startable_leaves_out_taken_and_waiting_seeds(tmp_path: Path) -> None:
    """455 R1: `startable` counts the ready ideas and bugs and the open nits of any cost, less
    every id `taken_ids` holds (a seed draft's, a nit an open change takes in by its `idea:` line
    or `_nit_claims()`), and never a waiting seed; the themes' counts are unchanged."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
        _entry("2026-10-02", "Saving twice", "bug", "Theme: drafts", "Severity: high"),
        _entry("2026-10-03", "Sync drafts", "idea", "Theme: drafts"),
        _after("2026-10-04", "Merge drafts", "Share drafts"),
        _nit("005-1", "drafts", "2026-10-05"),
        _nit("006-1", "drafts", "2026-10-06", cost="M"),
        _nit("007-1", "drafts", "2026-10-07"),
        _nit("008-1", "drafts", "2026-10-08"),
    )
    before = _next(root)
    assert before["startable"] == 7, before["startable"]
    _draft(root, "2026-10-03-1")
    _write(
        root,
        ".sdlc/work/009-tidy/intent.md",
        "---\nid: 009\nslug: tidy\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
        "updated: 2026-10-20\n---\n\n# 009 — tidy\n\n## Approach\n\n"
        "Nits taken in: 2026-10-07-1.\n",
    )
    changes = [{"id": "010", "slug": "keep", "fixes": ["2026-10-08-1"]}]
    after = _next(root, changes)
    # Share, Saving twice, the nits 005 and 006: the draft's, the claimed and the fixed are out,
    # and Merge drafts waits on Share drafts.
    assert after["startable"] == 4, after["startable"]
    assert [t["counts"] for t in after["themes"]] == [t["counts"] for t in before["themes"]]
    assert sum(sum(t["counts"].values()) for t in after["themes"]) == 8


@pytest.mark.portable
def test_a_taken_row_says_what_holds_it(tmp_path: Path) -> None:
    """661: each row of `all` carries `taken_by`, read from `taken_ids`: the change a nit is taken
    in by, on its `Nits taken in:` line or its `fixes:` line, `seed <lead>'s draft` for a seed a
    draft holds, None for a free row; the free rows are exactly the ones `startable` counts."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
        _entry("2026-10-03", "Sync drafts", "idea", "Theme: drafts"),
        _entry("2026-10-04", "Keep drafts", "idea", "Theme: drafts"),
        _nit("005-1", "drafts", "2026-10-05"),
        _nit("007-1", "drafts", "2026-10-07"),
        _nit("008-1", "drafts", "2026-10-08"),
    )
    _draft(root, "2026-10-03-1", "2026-10-04-1")
    _write(
        root,
        ".sdlc/work/009-tidy/intent.md",
        "---\nid: 009\nslug: tidy\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
        "updated: 2026-10-20\n---\n\n# 009 — tidy\n\n## Approach\n\n"
        "Nits taken in: 2026-10-07-1.\n",
    )
    found = _next(root, [{"id": "010", "slug": "keep", "fixes": ["2026-10-08-1"]}])
    held = {r["id"]: r["taken_by"] for g in found["all"] for r in g["items"]}
    assert held == {
        "2026-10-01-1": None,
        "2026-10-03-1": "seed 2026-10-03-1's draft",
        "2026-10-04-1": "seed 2026-10-03-1's draft",
        "2026-10-05-1": None,
        "2026-10-07-1": "009-tidy",
        "2026-10-08-1": "010-keep",
    }, held
    assert found["startable"] == sum(1 for v in held.values() if v is None) == 2


@pytest.mark.portable
def test_a_waiting_bug_carries_its_severity(tmp_path: Path) -> None:
    """455 R26: a waiting row carries `severity`, a bug's `Severity:` line, else None, as a ready
    row does."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
        _entry("2026-10-02", "Saving twice", "bug", "Theme: drafts", "Severity: high",
               'After: "Share drafts"'),
        _entry("2026-10-03", "Merge drafts", "idea", "Theme: drafts", 'After: "Share drafts"'),
    )  # fmt: skip
    [group] = _next(root)["all"]
    severity = {w["title"]: w["severity"] for w in group["waiting"]}
    assert severity == {"Saving twice": "high", "Merge drafts": None}, severity


# ---------------------------------------------------------------- 675: where each seed has got to


def _free_and_held(found: dict) -> dict:
    """Each row of `all`, by its id, to its `taken_by` and `waits_on`."""
    rows = [r for g in found["all"] for r in [*g["items"], *g["waiting"], *g.get("held", [])]]
    by = {r["id"]: (r["taken_by"], r.get("waits_on")) for r in rows}
    assert len(by) == len(rows), "an entry listed twice"
    return by


@pytest.mark.portable
def test_not_started_counts_waiting_seeds_and_leaves_out_held_ones(tmp_path: Path) -> None:
    """675 R1: `not_started` counts every open entry no seed draft and no holding change holds, a
    waiting seed included: 455's register, 8 before the draft and the two changes, 5 after."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
        _entry("2026-10-02", "Saving twice", "bug", "Theme: drafts", "Severity: high"),
        _entry("2026-10-03", "Sync drafts", "idea", "Theme: drafts"),
        _after("2026-10-04", "Merge drafts", "Share drafts"),
        _nit("005-1", "drafts", "2026-10-05"),
        _nit("006-1", "drafts", "2026-10-06", cost="M"),
        _nit("007-1", "drafts", "2026-10-07"),
        _nit("008-1", "drafts", "2026-10-08"),
    )
    assert _next(root)["not_started"] == 8, _next(root)["not_started"]
    _draft(root, "2026-10-03-1")
    _write(
        root,
        ".sdlc/work/009-tidy/intent.md",
        "---\nid: 009\nslug: tidy\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
        "updated: 2026-10-20\n---\n\n# 009 — tidy\n\n## Approach\n\n"
        "Nits taken in: 2026-10-07-1.\n",
    )
    after = _next(root, [{"id": "010", "slug": "keep", "fixes": ["2026-10-08-1"]}])
    assert after["not_started"] == 5, after["not_started"]
    free = sorted(k for k, (by, _) in _free_and_held(after).items() if by is None)
    assert free == ["2026-10-01-1", "2026-10-02-1", "2026-10-04-1", "2026-10-05-1",
                    "2026-10-06-1"], free  # fmt: skip


@pytest.mark.portable
def test_every_open_entry_is_not_started_or_in_progress(tmp_path: Path) -> None:
    """675 R2, R3: every open entry is one row of `all`, free (`taken_by` None) or held (what
    holds it), and `not_started + in_progress` is the number of rows; a waiting row says what it
    waits on, an idea a change holds is a `held` row naming the change, and a theme only held
    entries carry gets a group after the ones `themes` orders."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
        _entry("2026-10-02", "Merge drafts", "idea", "Theme: drafts", 'After: "Share drafts"'),
        _entry("2026-10-03", "Split drafts", "idea", "Theme: drafts", 'After: "Share drafts"'),
        _entry("2026-10-04", "Sync drafts", "idea", "Theme: drafts"),
        _entry("2026-10-05", "Keep drafts", "idea", "Theme: drafts"),
        _entry("2026-10-06", "Rename logs", "building", "Theme: logs"),
        _nit("007-1", "drafts", "2026-10-07"),
        _nit("008-1", "drafts", "2026-10-08"),
        _nit("013-1", "drafts", "2026-10-13"),
    )  # fmt: skip
    _draft(root, "2026-10-03-1")
    _write(
        root,
        ".sdlc/work/011-tidy/intent.md",
        "---\nid: 011\nslug: tidy\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
        "updated: 2026-10-20\n---\n\n# 011 — tidy\n\n## Approach\n\n"
        "Nits taken in: 2026-10-07-1.\n",
    )
    changes = [
        {"id": "009", "slug": "sync", "ideas": ["2026-10-04-1"]},
        {"id": "010", "slug": "keep", "stage": "shipped", "ideas": ["2026-10-05-1"]},
        {"id": "012", "slug": "fix", "fixes": ["2026-10-08-1"]},
    ]
    found = _next(root, changes)
    assert _free_and_held(found) == {
        "2026-10-01-1": (None, None),
        "2026-10-02-1": (None, ["2026-10-01-1"]),
        "2026-10-03-1": ("seed 2026-10-03-1's draft", ["2026-10-01-1"]),
        "2026-10-04-1": ("009-sync", []),
        "2026-10-05-1": ("010-keep", []),
        "2026-10-06-1": ("tagged [building]", []),
        "2026-10-07-1": ("011-tidy", None),
        "2026-10-08-1": ("012-fix", None),
        "2026-10-13-1": (None, None),
    }, _free_and_held(found)
    assert (found["not_started"], found["in_progress"]) == (3, 6)
    # The free cost-S nit makes a ranked `nits` line, which no theme's group lists as a row.
    assert [i["rule"] for i in found["items"]].count("nits") == 1, found["items"]
    assert [t["theme"] for t in found["themes"]] == ["drafts"]
    assert [g["theme"] for g in found["all"]] == ["drafts", "logs"]
    logs = found["all"][-1]
    assert (logs["items"], logs["waiting"], logs["command"]) == ([], [], None), logs


@pytest.mark.portable
def test_status_json_carries_where_each_seed_has_got_to(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """675 R5: `status --json`'s `next_up` gives `not_started` and `in_progress`, as
    `next_up()` counts them."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Reopen drafts"),
        _after("2026-10-02", "Share drafts", "Sync drafts"),
        _entry("2026-10-03", "Sync drafts"),
    )
    _write(
        root,
        ".sdlc/work/009-reopen/intent.md",
        "---\nid: 009\nslug: reopen\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
        "updated: 2026-10-20\nidea: 2026-10-01-1\n---\n\n# 009 — reopen\n",
    )
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--json"])
    sdlc.main()
    data = json.loads(capsys.readouterr().out)["next_up"]
    a = sdlc.analyze(root)
    cfg = sdlc.load_config(root)[0]
    want = sdlc.next_up(root, cfg, a["holding"], date.fromisoformat(a["today"]))
    assert (data.get("not_started"), data.get("in_progress")) == (2, 1), data
    assert (want["not_started"], want["in_progress"]) == (2, 1), want


def test_status_says_how_many_seeds_are_not_started(tmp_path: Path, capsys, monkeypatch) -> None:
    """675 R14: `status` prints `Not started: <n> · In progress: <m>` first under `■ Next up`, from
    `next_up()`, with or without `--all`; its ready and decide lines stay."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Reopen drafts"),
        _after("2026-10-02", "Share drafts", "Sync drafts"),
        _entry("2026-10-03", "Sync drafts"),
    )
    _draft(root, "2026-10-03-1")
    out = _status(root, capsys, monkeypatch)
    head = "\n■ Next up: 2\n    Not started: 2 · In progress: 1\n    Ready to build: "
    assert head in out, out
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--all"])
    sdlc.main()
    out = capsys.readouterr().out
    assert "\n■ Next up: 2\n    Not started: 2 · In progress: 1\n" in out, out


def test_status_counts_a_seed_in_progress_with_nothing_else_to_put_forward(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """678: with the one open seed held by an open change, `status` still prints `■ Next up` and
    its count line; with no open entry, no section."""
    root = _repo(tmp_path)
    _ideas(root)
    assert "Next up" not in _status(root, capsys, monkeypatch)
    _ideas(root, _entry("2026-10-01", "Reopen drafts"))
    _write(
        root,
        ".sdlc/work/009-reopen/intent.md",
        "---\nid: 009\nslug: reopen\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
        "updated: 2026-10-20\nidea: 2026-10-01-1\n---\n\n# 009 — reopen\n",
    )
    out = _status(root, capsys, monkeypatch)
    assert "\n■ Next up: 0\n    Not started: 0 · In progress: 1\n" in out, out


def test_status_all_names_each_waiting_seed(tmp_path: Path, capsys, monkeypatch) -> None:
    """675 R15: `status --all` lists each waiting seed under the waiting count with what it waits
    on, and prints a theme's heading only with a line under it."""
    root = _repo(tmp_path)
    _ideas(
        root,
        _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
        _entry("2026-10-02", "Sync drafts", "idea", "Theme: drafts"),
        _entry("2026-10-03", "Document syncing", "idea", "Theme: docs", 'After: "Sync drafts"'),
        _entry("2026-10-04", "Merge drafts", "idea", "Theme: drafts", 'After: "Share drafts"'),
    )
    _draft(root, "2026-10-02-1")
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--all"])
    sdlc.main()
    out = capsys.readouterr().out
    assert "    2 waiting on earlier seeds\n" in out, out
    assert "      2026-10-03-1 Document syncing — waits on 2026-10-02-1\n" in out, out
    assert "      2026-10-04-1 Merge drafts — waits on 2026-10-01-1\n" in out, out
    assert "    docs\n" not in out, "a theme only a waiting seed carries has no heading"
    assert "    drafts\n" in out, out
