"""The retrospective loop: what `retro` counts, the transcripts it reads only when asked, and the
one commit `retro-commit` makes.

Each repo is built the way close leaves one, as in `test_release.py`: a change's own commit
holding its shipped intent.md, then a `Close NNN-slug` commit removing the folder. Transcripts are
fixtures under a fake HOME, so nothing here reads the machine's own.
"""

from __future__ import annotations

import contextlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from collections import Counter
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_retro", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()

INTENT = """\
---
id: {id}
slug: {slug}
tier: {tier}
impact: {impact}
stage: shipped
created: {created}
updated: {created}
idea:
---

# {id} — {title}

## Problem

Drafts reopen as empty
when saved twice.

Second paragraph, not read.

## Outcome

One draft.
"""


def _git(root: Path, *args: str, when: str | None = None) -> str:
    env = os.environ | ({"GIT_COMMITTER_DATE": when, "GIT_AUTHOR_DATE": when} if when else {})
    try:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, check=True, env=env
        )
    except subprocess.CalledProcessError as e:
        raise AssertionError(
            f"git {' '.join(args)} exited {e.returncode}: {(e.stderr or '').strip()}"
        ) from e
    return out.stdout.strip()


def _repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _close(
    root: Path,
    name: str,
    *,
    tier: int = 1,
    impact: str = "patch",
    created: str = "2026-10-01",
    closed: str = "2026-10-02",
    files: tuple[str, ...] = (),
    intent: str | None = None,
    idea: str = "",
    later: tuple[str, ...] = (),
    before: tuple[str, ...] = (),
    based: bool = False,
    reworks: str = "",
    fixes: str = "",
    rewrite: tuple[str, ...] = (),
    trailers: tuple[str, ...] = (),
    texts: dict[str, str] | None = None,
    own: tuple[str, ...] = (),
    proposed: str = "",
) -> None:
    """A change's own commit, with its intent and the files it touches, then its `Close`. `later`
    is a second commit on the change, touching those files, before it closes; `before` a first
    one, without its folder. `based` writes where the change started on the `Close`, as close
    does. Each file gets the change's name appended, but those in `rewrite`, which it replaces
    whole. `reworks` is the intent's line; `trailers` go on the `Close`; `texts` are files the
    change's own commit writes whole, beside the rest. `fixes` is the intent's `fixes:` line;
    `own` are trailers on that commit; `proposed` the intent's `proposed:` line."""
    start = _git(root, "rev-parse", "HEAD")
    when = f"{closed}T12:00:00"
    for rel in before:
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"{path.read_text() if path.exists() else ''}{name}\n", "utf-8")
    if before:
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", f"start {name}", when=when)
    nid, slug = name.split("-", 1)
    folder = root / ".sdlc" / "work" / name
    folder.mkdir(parents=True)
    text = intent or INTENT.format(
        id=nid, slug=slug, tier=tier, impact=impact, created=created, title=slug.replace("-", " ")
    )
    if idea:
        text = text.replace("idea:\n", f'idea: "{idea}"\n', 1)
    if reworks:
        text = text.replace("idea:", f"reworks: {reworks}\nidea:", 1)
    if fixes:
        text = text.replace("idea:", f"fixes: {fixes}\nidea:", 1)
    if proposed:
        text = text.replace("idea:", f"proposed: {proposed}\nidea:", 1)
    (folder / "intent.md").write_text(text, encoding="utf-8")
    for rel in (*(files or (f"{slug}.txt",)), *rewrite):
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        kept = path.read_text() if path.exists() and rel not in rewrite else ""
        path.write_text(f"{kept}{name}\n", encoding="utf-8")
    for rel, body in (texts or {}).items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"ship {name}", *(["-m", "\n".join(own)] if own else []),
         when=when)  # fmt: skip
    if later:
        for rel in later:
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"{path.read_text() if path.exists() else ''}{name}\n", "utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", f"follow up {name}", when=when)
    _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")
    said = ["-m", "\n".join([*([f"Sdlc-Base: {start}"] if based else []), *trailers])]
    said = said if said[1] else []
    _git(root, "commit", "-q", "-m", f"Close {name}", *said, when=when)


def _retro(root: Path) -> dict:
    return sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 24))


def _state(root: Path) -> tuple[str, str]:
    return _git(root, "status", "--porcelain"), _git(root, "rev-parse", "HEAD")


def _record(root: Path, day: str = "2026-10-10") -> None:
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "DIRECTION.md").write_text(f"# Direction\n\n{day}\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"Retrospective {day}")


# ---------------------------------------------------------------- where retro's code lives

# What `scripts/retro.py` holds and `scripts/sdlc.py` no longer does (068).
MOVED = [
    "prose_metrics", "_release_of", "_evidence", "_product", "COMPARED", "_stop_target",
    "metrics_summary", "_prompt_report", "_extra_report", "_no_findings", "_add_findings",
    "_in_change_summary", "DROPPED_COST", "dropped_cost", "CLOCKS", "process_views", "RETROS",
    "report_rel", "_hm", "_table", "render_report", "retro_report", "rankable_entries", "_rework",
    "retro", "_change_rows", "_kind", "_line_counts", "_architecture", "bugs_retro", "_bug_paths",
    "_on_paths", "_review_at", "cmd_retro", "RERANK_KEYS", "register_drift", "cmd_retro_commit",
    "RATE_MIN_CHANGES", "ARCH_LOOKBACK", "EVIDENCE_TIMEOUT", "EVIDENCE_LIMIT", "UNMEASURED",
    "_load_indicators", "indicators",
]  # fmt: skip


def _defined(path: Path) -> set[str]:
    import ast

    names = set()
    for node in ast.parse(path.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.FunctionDef | ast.ClassDef):
            names.add(node.name)
        elif isinstance(node, ast.Assign):
            names.update(t.id for t in node.targets if isinstance(t, ast.Name))
    return names


def test_a_failing_git_call_says_what_git_said(tmp_path: Path) -> None:
    """408: a git call that fails names the command and carries git's stderr, so a red gate
    on a helper's commit can be read."""
    root = _repo(tmp_path)
    with pytest.raises(AssertionError) as raised:
        _git(root, "rev-parse", "--verify", "no-such-ref")
    said = str(raised.value)
    assert "rev-parse --verify no-such-ref" in said, said
    assert "exited 128" in said and "fatal: Needed a single revision" in said, said


def test_retro_lives_in_its_own_file() -> None:
    """Retro's readers are defined in `retro.py` alone, and reached only through `sdlc.retro`: one
    name each, so a change can't edit one copy and test the other."""
    in_retro = _defined(ROOT / "scripts" / "retro.py")
    in_sdlc = _defined(ROOT / "scripts" / "sdlc.py")
    assert set(MOVED) <= in_retro, set(MOVED) - in_retro
    assert not set(MOVED) & (in_sdlc - {"retro"}), set(MOVED) & in_sdlc
    assert sdlc.retro.__file__ == str(ROOT / "scripts" / "retro.py")
    assert not [n for n in MOVED if n != "retro" and hasattr(sdlc, n)]


def test_retro_reads_sdlcs_names_when_it_runs(tmp_path: Path, monkeypatch) -> None:
    """A stand-in set on the loaded `sdlc` module after it loaded is the one retro calls: retro
    reads `sdlc.<name>` live, never a copy taken at load."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    seen = []
    real = sdlc.last_retrospective

    def standing_in(home, trunk):
        seen.append(home)
        return real(home, trunk)

    monkeypatch.setattr(sdlc, "last_retrospective", standing_in)
    _retro(root)
    assert seen


def test_retro_has_no_entry_point_of_its_own() -> None:
    """Only `sdlc.py` loads `retro.py`, by path: no dependency block of its own, no `__main__`, and
    no edit to `sys.path`."""
    text = (ROOT / "scripts" / "retro.py").read_text(encoding="utf-8")
    for needle in ("# /// script", "__main__", "sys.path"):
        assert needle not in text, needle


# ---------------------------------------------------------------- what retro counts


def test_it_reports_every_key_and_writes_nothing(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    before = _state(root)
    assert sdlc.retro.cmd_retro(root) == 0
    out = json.loads(capsys.readouterr().out)
    assert set(out) >= {
        "since", "changes", "dropped", "dropped_at_counts", "problems", "rework",
        "rework_questions", "open", "ideas", "tiers", "impacts", "origins", "releases",
        "unmeasured", "prose", "architecture", "tests",
    }  # fmt: skip
    assert _state(root) == before


def test_the_boundary_is_the_last_retrospective_commit(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    _record(root, "2026-10-10")
    _close(root, "002-keep-one-draft")
    out = _retro(root)
    assert out["since"]["date"] == "2026-10-10"
    assert [c["name"] for c in out["changes"]] == ["002-keep-one-draft"]


def test_without_a_retrospective_the_whole_history_is_in_range(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    _git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective notes, not the marker")
    _close(root, "002-keep-one-draft")
    out = _retro(root)
    assert out["since"] is None
    assert [c["name"] for c in out["changes"]] == ["001-reopen-drafts", "002-keep-one-draft"]


def test_each_change_carries_its_fields_and_problem(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", tier=2, impact="minor", files=("src/a.py", "src/b.py"))
    (change,) = _retro(root)["changes"]
    assert change["title"] == "reopen drafts"
    assert (change["tier"], change["impact"], change["created"]) == (2, "minor", "2026-10-01")
    assert change["close_date"] == "2026-10-02" and change["days_open"] == 1
    assert change["problem"] == "Drafts reopen as empty when saved twice."
    assert change["files"] == 3  # its intent too
    assert change["lines"] >= 3


def test_a_change_is_sized_by_every_commit_on_its_branch(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", files=("src/a.py", "src/b.py"), later=("src/c.py",))
    (change,) = _retro(root)["changes"]
    # The intent and a.py, b.py from the first commit, c.py from the second: not c.py alone.
    assert change["files"] == 4 and change["lines"] > 3


def test_a_change_is_sized_from_where_its_close_says_it_started(tmp_path: Path) -> None:
    """A first commit without the change's folder counts once the `Close` names the start."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", files=("src/b.py",), before=("src/a.py",), based=True)
    (change,) = _retro(root)["changes"]
    assert change["files"] == 3, "a.py from the first commit, b.py and the intent from ship's"


def test_without_its_start_a_change_is_sized_from_its_intent(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", files=("src/b.py",), before=("src/a.py",))
    (change,) = _retro(root)["changes"]
    assert change["files"] == 2, "a close from before Sdlc-Base reads as it did"


def test_an_intent_committed_early_never_counts_another_changes_commits(tmp_path: Path) -> None:
    """Nit 2026-10-25-18: the intent landed on main, another change closed, then this one."""
    root = _repo(tmp_path)
    folder = root / ".sdlc" / "work" / "002-share-drafts"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(
        INTENT.format(id="002", slug="share-drafts", tier=1, impact="patch",
                      created="2026-10-01", title="share drafts"),
        encoding="utf-8",
    )  # fmt: skip
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "an intent committed outside its branch")
    _close(root, "001-reopen-drafts", files=("src/other.py",))
    start = _git(root, "rev-parse", "HEAD")
    (root / "src" / "share.py").write_text("share\n", encoding="utf-8")
    (folder / "intent.md").write_text(
        (folder / "intent.md").read_text(encoding="utf-8") + "\nMore.\n", encoding="utf-8"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "ship 002-share-drafts")
    _git(root, "rm", "-r", "-q", ".sdlc/work/002-share-drafts")
    _git(root, "commit", "-q", "-m", "Close 002-share-drafts", "-m", f"Sdlc-Base: {start}")
    share = next(c for c in _retro(root)["changes"] if c["name"] == "002-share-drafts")
    assert share["files"] == 2, "its intent and share.py, never 001's other.py"


def test_a_question_sees_lines_an_earlier_change_s_later_commit_wrote(tmp_path: Path) -> None:
    """R5: a change is every commit on its branch, so lines its second commit wrote are its own."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", files=("src/drafts.py",), later=("src/other.py",))
    _close(root, "002-keep-one-draft", closed="2026-10-04", rewrite=("src/other.py",))
    out = _retro(root)
    assert out["rework"] == []
    assert out["rework_questions"] == [
        {"change": "002-keep-one-draft", "touches": "001-reopen-drafts",
         "files": ["src/other.py"], "lines": 1}
    ]  # fmt: skip


@pytest.mark.parametrize("run", ["retro", "retro_report"])
def test_a_retrospective_reads_each_change_s_diff_once(tmp_path: Path, monkeypatch, run) -> None:
    """122: rework's blame and spend's comment count share one `git diff -U0` per change."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", files=("src/drafts.py",))
    _close(root, "002-keep-one-draft", closed="2026-10-04", rewrite=("src/drafts.py",))
    real, diffs = sdlc._git, Counter()

    def counting(home, *args):
        if args[:2] == ("diff", "-U0"):
            diffs[args[-1]] += 1
        return real(home, *args)

    monkeypatch.setattr(sdlc, "_git", counting)
    cfg = sdlc.load_config(root)[0]
    getattr(sdlc.retro, run)(root, cfg, date(2026, 10, 24))
    assert len(diffs) == 2 and set(diffs.values()) == {1}, diffs


def test_a_change_with_no_start_has_no_size(tmp_path: Path, monkeypatch) -> None:
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", files=("src/drafts.py",))
    _close(root, "002-keep-one-draft", closed="2026-10-04", files=("src/drafts.py",))
    monkeypatch.setattr(sdlc, "_change_base", lambda *a: None)
    out = _retro(root)
    assert all(c["files"] is None and c["lines"] is None for c in out["changes"])
    assert [p for p in out["problems"] if "size is unknown" in p] == [
        "001-reopen-drafts: no commit holds .sdlc/work/001-reopen-drafts/intent.md, so its size "
        "is unknown",
        "002-keep-one-draft: no commit holds .sdlc/work/002-keep-one-draft/intent.md, so its "
        "size is unknown",
    ]
    assert out["rework_questions"] == [], "with no start, there is nothing to blame against"


def test_an_unparseable_intent_is_a_problem_not_a_raise(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", intent="---\nid: [unclosed\n---\n# x\n")
    out = _retro(root)
    assert any("001-reopen-drafts" in p for p in out["problems"])
    assert "problems" not in out["changes"][0]


def test_rework_is_what_a_later_change_declares_whatever_the_gap(tmp_path: Path) -> None:
    """R3: a `reworks:` line is the signal; three changes adding to one file are not rework."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", closed="2026-10-02", files=("src/drafts.py",))
    _close(root, "002-keep-one-draft", closed="2026-10-09", files=("src/drafts.py",))
    _close(root, "003-draft-titles", closed="2026-10-22", files=("src/drafts.py",),
           reworks="[001]")  # fmt: skip
    out = _retro(root)
    assert out["rework"] == [
        {"change": "003-draft-titles", "reworks": "001-reopen-drafts", "via": ["reworks"],
         "days": 20}
    ]  # fmt: skip
    assert out["rework_questions"] == [], "appending to a shared file touches nothing"


def test_a_reworks_id_naming_no_change_is_a_problem(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", reworks="[099]")
    out = _retro(root)
    assert out["rework"] == []
    assert "001-reopen-drafts: reworks '099' names no change" in out["problems"]


def _drop(
    root: Path,
    name: str,
    *,
    at: str = "build",
    created: str = "2026-10-01",
    dropped: str = "2026-10-03",
    files: tuple[str, ...] = (),
    trailers: tuple[str, ...] = (),
    texts: dict[str, str] | None = None,
    proposed: str = "",
) -> None:
    """What drop and close leave: the branch's commit, then `Drop NNN-slug`, a merge that keeps
    main's tree and ends with what close measured, and the branch gone. `texts` are files the
    branch's commit writes whole, `{rel: text}`."""
    nid, slug = name.split("-", 1)
    _git(root, "checkout", "-q", "-b", name)
    folder = root / ".sdlc" / "work" / name
    folder.mkdir(parents=True)
    text = INTENT.format(
        id=nid, slug=slug, tier=2, impact="", created=created, title=slug.replace("-", " ")
    ).replace("stage: shipped\n", f"stage: dropped\ndropped_at: {at}\n", 1)
    if proposed:
        text = text.replace("idea:", f"proposed: {proposed}\nidea:", 1)
    (folder / "intent.md").write_text(text + "\n## Dropped\n\nNobody needed it.\n")
    for rel in files or (f"{slug}.txt",):
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"{name}\n", encoding="utf-8")
    for rel, body in (texts or {}).items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
    when = f"{dropped}T12:00:00"
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"Record why {name} was dropped", when=when)
    _git(root, "checkout", "-q", "main")
    message = ["-m", f"Drop {name}", *(["-m", "\n".join(trailers)] if trailers else [])]
    _git(root, "merge", "-q", "-s", "ours", "--no-ff", *message, name, when=when)
    _git(root, "branch", "-q", "-d", name)


def test_dropped_changes_are_counted_apart_and_by_how_far_they_got(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    _drop(root, "002-draft-sync", at="build")
    _drop(root, "003-draft-export", at="plan", dropped="2026-10-04")
    out = _retro(root)
    assert [c["name"] for c in out["changes"]] == ["001-reopen-drafts"]
    assert [d["name"] for d in out["dropped"]] == ["002-draft-sync", "003-draft-export"]
    first = out["dropped"][0]
    assert first["dropped_at"] == "build" and first["reason"] == "Nobody needed it."
    assert first["days_open"] == 2 and first["tier"] == 2 and first["files"] == 2
    assert out["dropped_at_counts"] == {"build": 1, "plan": 1}
    assert out["problems"] == [], "a dropped change never settles an impact"
    assert out["impacts"] == {"patch": 1}


def test_retro_prints_each_change_s_numbers_only_when_asked(tmp_path: Path, capsys) -> None:
    """R3, R4: the per-change `metrics` of closed and dropped changes are left out of what retro
    prints, and nothing else moves: every summary is built from the full records first."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    _drop(root, "002-draft-sync", at="build", trailers=(
        "Sdlc-Mode: manual",
        "Sdlc-Totals: elapsed=120 agent=40 response=5 away=0 blocked=0 stops=3 required=4",
    ))  # fmt: skip
    assert sdlc.retro.cmd_retro(root) == 0
    lean = json.loads(capsys.readouterr().out)
    assert sdlc.retro.cmd_retro(root, metrics=True) == 0
    full = json.loads(capsys.readouterr().out)
    assert full["dropped"][0]["metrics"]["mode"] == "manual"
    for key in ("changes", "dropped"):
        assert all("metrics" not in r for r in lean[key]), key
        full[key] = [{k: v for k, v in r.items() if k != "metrics"} for r in full[key]]
    assert "changes" not in lean["spend"] and full["spend"].pop("changes")
    assert "changes" not in lean["spend"]["agents"]
    full["spend"]["agents"].pop("changes")  # 146 R15: each change's own agent counts
    assert "changes" not in lean["cost"] and "changes" in full["cost"]
    full["cost"].pop("changes")  # 174 R7: each change's own cost
    assert "changes" not in lean["pipeline"] and "changes" in full["pipeline"]
    full["pipeline"].pop("changes")  # 175 R11: each change's own pipeline figures
    assert "changes" not in lean["spec"] and "changes" in full["spec"]
    full["spec"].pop("changes")  # 240 R9: each change's own spec figures
    assert full == lean, "the summaries, dropped_cost and bugs are the same either way"


def test_what_a_dropped_change_cost_is_read_from_its_drop_commit(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _drop(root, "001-draft-sync", at="build", trailers=(
        "Sdlc-Mode: manual",
        "Sdlc-Coverage: transcripts=1 stages=design,build",
        "Sdlc-Totals: elapsed=120 agent=40 response=5 away=0 blocked=0 stops=3 required=4 "
        "target=2 permission=0 ship_runs=0 reenter=0 in=2 cache_read=300 out=20",
    ))  # fmt: skip
    _drop(root, "002-draft-export", at="plan")
    out = _retro(root)
    assert out["dropped"][0]["metrics"]["mode"] == "manual"
    assert out["dropped"][1]["metrics"] is None, "dropped before close measured anything"
    cost = out["dropped_cost"]
    assert (cost["captured"], cost["uncaptured"]) == (1, 1)
    sums = {"changes": 1, "elapsed": 120, "agent": 40, "in": 2, "cache_read": 300, "out": 20}
    assert cost["by_stage"] == {"build": sums}
    assert cost["by_group"] == {"tier 2, manual": sums}
    assert out["metrics"]["captured"] == 0, "dropped changes stay out of the closed ones' numbers"


def test_a_change_picking_up_a_dropped_one_says_so(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _drop(root, "001-draft-sync", dropped="2026-10-03", files=("src/drafts.py",))
    _close(root, "002-keep-one-draft", closed="2026-10-06", files=("src/drafts.py",),
           reworks="[001]")  # fmt: skip
    assert _retro(root)["rework"] == [
        {"change": "002-keep-one-draft", "reworks": "001-draft-sync", "via": ["reworks"],
         "days": 3, "dropped": True}
    ]  # fmt: skip


def test_replacing_an_earlier_change_s_lines_is_a_question_until_declared(tmp_path) -> None:
    """R5: replacing what an earlier change in the window wrote is asked about, never counted; a
    `reworks:` line answers it, and the pair is rework instead."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", files=("src/drafts.py",))
    _close(root, "002-keep-one-draft", closed="2026-10-04", rewrite=("src/drafts.py",))
    out = _retro(root)
    assert out["rework"] == [] and [
        (q["change"], q["touches"], q["files"]) for q in out["rework_questions"]
    ] == [("002-keep-one-draft", "001-reopen-drafts", ["src/drafts.py"])]
    (tmp_path / "declared").mkdir()
    root = _repo(tmp_path / "declared")
    _close(root, "001-reopen-drafts", files=("src/drafts.py",))
    _close(root, "002-keep-one-draft", closed="2026-10-04", rewrite=("src/drafts.py",),
           reworks="[001]")  # fmt: skip
    out = _retro(root)
    assert [(r["change"], r["reworks"]) for r in out["rework"]] == [
        ("002-keep-one-draft", "001-reopen-drafts")
    ]
    assert out["rework_questions"] == []


def test_a_fixed_bug_s_introducer_is_rework_merged_with_a_declared_link(tmp_path) -> None:
    """R4: the bug a change fixed names the change that let it through; declared both ways, the
    pair is one entry with both reasons."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", files=("src/drafts.py",))
    _close(root, "002-draft-titles", files=("src/titles.py",))
    fixes = (
        "Sdlc-Fixes: 2026-10-05-1 severity=high reported=2026-10-05 introduced_by=001",
        "Sdlc-Fixes: 2026-10-06-1 severity=low reported=2026-10-06 introduced_by=002-draft-titles",
    )
    _close(root, "003-keep-one-draft", closed="2026-10-08", reworks="[001]", trailers=fixes)
    rows = {r["reworks"]: r["via"] for r in _retro(root)["rework"]}
    assert rows == {
        "001-reopen-drafts": ["reworks", "bug 2026-10-05-1"],
        "002-draft-titles": ["bug 2026-10-06-1"],
    }


def test_escape_rate_is_split_by_the_introducing_change_s_way(tmp_path: Path) -> None:
    """176 R7: each escape carries its introducer's way, `unknown` when history doesn't hold it;
    the window's rate is split by way over each way's closed changes, null with none, and the
    split's escapes sum to the window's."""
    root = _repo(tmp_path)
    _filed(root, "# Inbox\n\n## [2026-10-07-1] [bug] Drafts lose titles\n\nWhat happens.\n\n"
                 "Severity: low\nIntroduced by: 099\n\n")  # fmt: skip
    _close(root, "001-reopen-drafts", trailers=("Sdlc-Mode: factory",))
    _close(root, "002-draft-titles", trailers=("Sdlc-Mode: manual",))
    fixes = (
        "Sdlc-Mode: manual",
        "Sdlc-Fixes: 2026-10-05-1 severity=high reported=2026-10-05 introduced_by=001",
        "Sdlc-Fixes: 2026-10-06-1 severity=low reported=2026-10-06 introduced_by=002-draft-titles",
    )
    _close(root, "003-keep-one-draft", closed="2026-10-08", trailers=fixes)
    out = _retro(root)
    bugs = out["bugs"]
    assert {r["change"]: r["way"] for r in bugs["escapes"]} == {
        "001-reopen-drafts": "factory", "002-draft-titles": "manual", "099": "unknown",
    }  # fmt: skip
    window = bugs["rate"]["window"]
    assert window["by_way"] == {
        "factory": {"escapes": 1, "changes": 1, "rate": 1.0, "older": 0},
        "manual": {"escapes": 1, "changes": 2, "rate": 0.5, "older": 0},
        "unknown": {"escapes": 1, "changes": 0, "rate": None, "older": 0},
    }
    assert sum(w["escapes"] for w in window["by_way"].values()) == window["escapes"] == 3


def _approvals(root: Path) -> None:
    """493: a person's, an auto and an autopilot landing and a hand ship, across two plugin
    versions. 1.9.0's three changes closed in early September, 1.10.0's two in late October.
    003 reworks 001 and fixes 002's bug within days; 005 fixes bugs from 001, 003, 004 and from
    099, which no change in history is."""

    def landed(by: str) -> tuple[str, ...]:
        return (f"Sdlc-Landed: by={by}",)

    def at(version: str, *fixes: str) -> tuple[str, ...]:
        return (f"Sdlc-Runtime: plugin={version}", *fixes)

    def fix(bug: str, by: str) -> str:
        return f"Sdlc-Fixes: {bug} severity=high reported={bug[:10]} introduced_by={by}"

    _close(root, "001-reopen-drafts", closed="2026-09-01", own=landed("person"),
           trailers=at("1.9.0"))  # fmt: skip
    _close(root, "002-draft-titles", closed="2026-09-02", own=landed("auto"),
           trailers=at("1.9.0"))  # fmt: skip
    _close(root, "003-keep-one-draft", closed="2026-09-10", reworks="[001]",
           trailers=at("1.9.0", fix("2026-09-08-1", "002")))  # fmt: skip
    _close(root, "004-list-drafts", closed="2026-10-15", own=landed("autopilot"),
           trailers=at("1.10.0"))  # fmt: skip
    _close(root, "005-share-drafts", closed="2026-10-20", own=landed("person"),
           trailers=at("1.10.0", fix("2026-10-18-1", "004"), fix("2026-10-19-1", "001"),
                       fix("2026-10-19-2", "003"), fix("2026-10-19-3", "099")))  # fmt: skip


def test_escapes_are_split_by_who_approved_the_landing(tmp_path: Path) -> None:
    """493: the window's escape rate by the introducing change's `Sdlc-Landed: by=`, over each
    class's changes: a hand ship (no `Sdlc-Landed`) is `shipped`, an introducer history doesn't
    hold `unrecorded`, and autopilot's landing is counted in neither `auto` nor `person`."""
    root = _repo(tmp_path)
    _approvals(root)
    window = _retro(root)["bugs"]["rate"]["window"]
    assert sdlc.retro.APPROVALS == ("person", "auto", "autopilot", "shipped", "unrecorded")
    assert window["by_approval"] == {
        "person": {"escapes": 1, "changes": 2, "rate": 0.5},
        "auto": {"escapes": 1, "changes": 1, "rate": 1.0},
        "autopilot": {"escapes": 1, "changes": 1, "rate": 1.0},
        "shipped": {"escapes": 1, "changes": 1, "rate": 1.0},
        "unrecorded": {"escapes": 1, "changes": 0, "rate": None},
    }
    assert sum(a["escapes"] for a in window["by_approval"].values()) == window["escapes"] == 5


def test_escapes_are_split_by_the_introducing_change_s_review_panel(tmp_path: Path) -> None:
    """569 R15: the window's escape rate by the panel the introducing change ran under, from its
    own commit's records: `chosen` (a light run whose builder's skip stood), `light`, `full`,
    `by hand` (no factory run) and `unrecorded` (a factory run with no depth, or a change history
    doesn't hold), each over that class's changes, none folded into another."""
    root = _repo(tmp_path)

    def run(name: str, step: str | None, panel: str | None) -> dict[str, str]:
        folder = f".sdlc/work/{name}"
        texts = {f"{folder}/decision.md": "DECISION: READY\n\nThe build holds.\n"}
        if step is not None:
            texts[f"{folder}/runs/step.md"] = step
        if panel is not None:
            texts[f"{folder}/build/round-1.panel.md"] = panel
        return texts

    def fix(bug: str, by: str) -> str:
        return f"Sdlc-Fixes: {bug} severity=high reported={bug[:10]} introduced_by={by}"

    skipped = "STEP: done\nDEPTH: light\nSKIPPED: behaviour: only README prose changed\n"
    _close(
        root,
        "001-reopen-drafts",
        texts=run("001-reopen-drafts", skipped, "SKIP: behaviour: only README prose changed\n"),
    )
    _close(
        root,
        "002-draft-titles",
        texts=run("002-draft-titles", "STEP: done\nDEPTH: light\n", "SKIP: none\n"),
    )
    _close(
        root,
        "003-keep-one-draft",
        texts=run("003-keep-one-draft", "STEP: done\nDEPTH: full\n", None),
    )
    _close(root, "004-list-drafts")
    _close(root, "005-share-drafts", texts=run("005-share-drafts", None, None))
    _close(root, "006-tag-drafts", closed="2026-10-20", trailers=(
        fix("2026-10-18-1", "001"), fix("2026-10-18-2", "002"), fix("2026-10-18-3", "003"),
        fix("2026-10-18-4", "004"), fix("2026-10-18-5", "005"), fix("2026-10-18-6", "099"),
    ))  # fmt: skip
    out = _retro(root)
    window = out["bugs"]["rate"]["window"]
    assert sdlc.retro.PANELS == ("chosen", "light", "full", "by hand", "unrecorded")
    assert window["by_panel"] == {
        "chosen": {"escapes": 1, "changes": 1, "rate": 1.0},
        "light": {"escapes": 1, "changes": 1, "rate": 1.0},
        "full": {"escapes": 1, "changes": 1, "rate": 1.0},
        "by hand": {"escapes": 1, "changes": 2, "rate": 0.5},
        "unrecorded": {"escapes": 2, "changes": 1, "rate": 2.0},
    }
    assert sum(p["escapes"] for p in window["by_panel"].values()) == window["escapes"] == 6
    text = sdlc.retro._panel_text(out["bugs"])
    assert "Introduced by a change reviewed by" in text
    for name in sdlc.retro.PANELS:
        assert f"| {name} |" in text, name


def test_rework_links_are_split_by_the_reworked_change_s_approval(tmp_path: Path) -> None:
    """493: each declared link counts under its reworked (earlier) change's approval, over that
    class's closed changes; the unsplit figures stay as they were."""
    root = _repo(tmp_path)
    _approvals(root)
    rework = _retro(root)["process"]["rework"]
    assert {k: rework[k] for k in ("links", "reworked", "per_change")} == {
        "links": 5, "reworked": 4, "per_change": 1.0,
    }  # fmt: skip
    assert rework["by_approval"] == {
        "person": {"links": 2, "changes": 2, "per_change": 1.0},
        "auto": {"links": 1, "changes": 1, "per_change": 1.0},
        "autopilot": {"links": 1, "changes": 1, "per_change": 1.0},
        "shipped": {"links": 1, "changes": 1, "per_change": 1.0},
        "unrecorded": {"links": 0, "changes": 0, "per_change": None},
    }


def test_rework_links_by_version_follow_the_escape_horizon(tmp_path: Path) -> None:
    """493: a version's links are those declared within `ESCAPE_HORIZON_DAYS` of the reworked
    change's close, over the version's closed changes in all history: 003's two links count, 005's
    to 001 and 003, weeks later, don't. A version whose newest change is younger than the horizon
    is `not_yet`, never a figure."""
    root = _repo(tmp_path)
    _approvals(root)
    assert _retro(root)["process"]["rework"]["by_version"] == {
        "horizon_days": 28,
        "shown": [{"version": "1.9.0", "changes": 3, "links": 2, "per_change": 0.67}],
        "not_yet": [{"version": "1.10.0", "changes": 2, "from": "2026-11-17"}],
    }


def test_the_report_shows_the_approval_and_rework_splits(tmp_path: Path) -> None:
    """493: the escapes part gives the rate by approval, the rework part the links by approval
    and by version, the young version named on one line."""
    root = _repo(tmp_path)
    _approvals(root)
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    assert "| Introduced by a change approved by | Escapes | Changes | Rate |" in text
    assert "| autopilot | 1 | 1 | 1 |" in text
    assert "| Reworked change approved by | Links | Changes | Links per change |" in text
    assert "| person | 2 | 2 | 1 |" in text
    assert "| Version | Changes | Links | Links per change |" in text
    assert "| 1.9.0 | 3 | 2 | 0.67 |" in text
    assert "links not yet 28 days past their newest change: 1.10.0 (on 2026-11-17)." in text


def test_a_closed_change_carries_its_fixes_line(tmp_path: Path) -> None:
    """168 R4: read as text, as `reworks:` is; [] with no line."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", fixes="[2026-10-01-1, 2026-10-02-1]")
    _close(root, "002-draft-sync")
    assert [c["fixes"] for c in _retro(root)["changes"]] == [["2026-10-01-1", "2026-10-02-1"], []]


def test_counts_tiers_impacts_and_what_history_cannot_measure(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", tier=1, impact="patch")
    _close(root, "002-keep-one-draft", tier=2, impact="minor")
    _close(root, "003-draft-titles", tier=2, impact="minor")
    out = _retro(root)
    assert out["tiers"] == {"1": 1, "2": 2}
    assert out["impacts"] == {"patch": 1, "minor": 2}
    assert any("findings caught at ship" in u["signal"] for u in out["unmeasured"])
    # 180 R13: a hand edit on a change's own branch has no shape history can tell apart.
    assert any(u["signal"] == "a change's own records edited by hand before it landed"
               for u in out["unmeasured"])  # fmt: skip


def test_releases_are_the_tags_since_the_last_retrospective(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _git(root, "tag", "-a", "v0.1.0", "-m", "v0.1.0")
    _record(root, "2026-10-10")
    _close(root, "001-reopen-drafts")
    _git(root, "tag", "-a", "v0.2.0", "-m", "v0.2.0")
    assert [r["tag"] for r in _retro(root)["releases"]] == ["v0.2.0"]


def test_a_repo_with_nothing_still_answers(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    assert sdlc.retro.cmd_retro(root) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["since"] is None
    assert out["changes"] == out["rework"] == out["releases"] == out["problems"] == []
    assert out["ideas"] == {"open": 0, "oldest": None}


@pytest.mark.parametrize("tag", ["idea", "seed"])
def test_open_changes_and_seeds_are_counted(tmp_path: Path, tag: str) -> None:
    root = _repo(tmp_path)
    (root / ".sdlc" / "work" / "004-open-one").mkdir(parents=True)
    (root / ".sdlc" / "work" / "004-open-one" / "intent.md").write_text(
        INTENT.format(id="004", slug="open-one", tier=1, impact="", created="2026-10-20",
                      title="open one").replace("stage: shipped", "stage: build"),
        encoding="utf-8",
    )  # fmt: skip
    (root / ".sdlc" / "work" / "inbox.md").write_text(
        f"# Ideas\n\n## [2026-09-01-1] [{tag}] Old one\n\nx\n\n"
        f"## [2026-10-01-1] [{tag}] New one\n\nx\n"
        "\n## [2026-10-02-1] [building] Taken\n\nx\n",
        encoding="utf-8",
    )
    out = _retro(root)
    assert [(o["name"], o["title"], o["age_days"]) for o in out["open"]] == [
        ("004-open-one", "open one", 4)
    ]
    assert out["ideas"] == {"open": 2, "oldest": "2026-09-01"}


def test_prose_counts_each_of_the_plugins_skills(tmp_path: Path, monkeypatch) -> None:
    root = _repo(tmp_path)
    prose = _retro(root)["prose"]
    assert set(prose["skills"]) == {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
    retro = prose["skills"]["retro"]
    assert retro["est_tokens"] == retro["bytes"] // 4 and retro["script_calls"] >= 3
    # A skill's size is what every run reads; the files beside it are its branches.
    ship = prose["skills"]["ship"]
    skill = (ROOT / "skills" / "ship" / "SKILL.md").read_text(encoding="utf-8")
    assert ship["lines"] == len(skill.splitlines())
    beside = {p.name for p in (ROOT / "skills" / "ship").glob("*.md")} - {"SKILL.md"}
    # 170: a host never reads the skills' cases' branch, which only this repo's ship names.
    assert set(ship["branches"]) == beside - {"cases.md"}
    # 189: the insights are retro's branch; 554: and the way through a pull request.
    assert set(retro["branches"]) == {"insights.md", "pull-request.md"}
    monkeypatch.setattr(sdlc, "_own_repo", lambda home: True)
    (root / "evals").mkdir()  # 313: the suite, which the plugin's own repo has
    assert set(_retro(root)["prose"]["skills"]["ship"]["branches"]) == beside
    setup = prose["skills"]["setup"]
    skill = (ROOT / "skills" / "setup" / "SKILL.md").read_text(encoding="utf-8")
    assert setup["lines"] == len(skill.splitlines())
    assert set(setup["branches"]) == {"drafts.md", "pull-request.md", "register.md", "tune.md"}
    assert prose["sdlc_py_lines"] > 1000


def test_prose_counts_the_factory_s_skills_where_it_is_in_play(tmp_path: Path, monkeypatch) -> None:
    """508 R10: `prose.factory_skills` sizes each of the factory's skills as `skills` does its
    core's, `script_calls` counting `factory.py`, only where the factory is in play
    (`_factory_in_play()`), and leaves `prose.skills` as it was."""
    root = _repo(tmp_path)
    monkeypatch.setattr(sdlc, "_own_repo", lambda home: False)
    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
    without = _retro(root)["prose"]
    assert "factory_skills" not in without, "the factory isn't in play"
    monkeypatch.setattr(sdlc, "_own_repo", lambda home: True)
    prose = _retro(root)["prose"]
    assert prose["skills"] == without["skills"]
    folder = ROOT / "plugins" / "factory" / "skills"
    assert set(prose["factory_skills"]) == {p.parent.name for p in folder.glob("*/SKILL.md")}
    build = prose["factory_skills"]["build"]
    assert build["bytes"] == (folder / "build" / "SKILL.md").stat().st_size
    assert build["est_tokens"] == build["bytes"] // 4 and build["script_calls"] >= 20
    assert set(build["branches"]) == {"seed.md", "patch-round.md", "hold.md", "rerun.md",
                                      "park.md", "answers.md", "words.md"}  # fmt: skip
    assert set(prose["factory_skills"]["land"]["branches"]) == {
        "cases.md", "pr.md", "resume.md", "steps.md"
    }  # fmt: skip
    assert build["commands"] >= build["script_calls"]
    monkeypatch.setattr(sdlc, "_own_repo", lambda home: False)
    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, "user"))
    assert "build" in _retro(root)["prose"]["factory_skills"], "enabled for the repo"


# ---------------------------------------------------------------- transcripts


def _home(tmp_path: Path, monkeypatch) -> Path:
    home = tmp_path / "home"
    (home / ".claude" / "projects").mkdir(parents=True)
    monkeypatch.setenv("HOME", str(home))
    return home / ".claude" / "projects"


def _encoded(path: Path) -> str:
    return "".join(c if c.isalnum() else "-" for c in str(path))


def test_only_this_repos_own_transcript_folders_are_read(tmp_path, monkeypatch) -> None:
    main = tmp_path / "code" / "drafts"
    main.mkdir(parents=True)
    projects = _home(tmp_path, monkeypatch)
    enc = _encoded(main)
    for name in (enc, f"{enc}--claude-worktrees-007-x", f"{enc}-other", f"{enc}--claude-x"):
        (projects / name).mkdir()
    assert [p.name for p in sdlc._project_dirs(main)] == [enc, f"{enc}--claude-worktrees-007-x"]


SENTINEL = "a phrase only the person typed"


# ---------------------------------------------------------------- retro-commit


def _direction(root: Path) -> None:
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "DIRECTION.md").write_text("# Direction\n\nGoals.\n", encoding="utf-8")
    (root / ".sdlc" / "work").mkdir(parents=True, exist_ok=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(
        "# Ideas\n\n## [2026-10-24-1] [seed] X\n\nx\n"
    )


REGISTER = (
    "# Inbox\n\n"
    "## [2026-10-01-1] [idea] Reopen drafts\n\nWhy it matters.\n\nTheme: drafts\n\n"
    "## [2026-10-02-1] [bug] Drafts vanish\n\nWhat happens.\n\nSeverity: high\n\n"
    "## [2026-10-03-1] [nit] A small thing\n\nTheme: style\nPaths: `a.py`\nCost: S\nValue: low\n"
    "Raised by: 001-x (cost)\n\n"
    "## [2026-10-04-1] [building] Share drafts\n\nBuilding in .sdlc/work/002-share/.\n\n"
    "## [2026-10-05-1] [idea] Sync drafts\n\nOne an open change names.\n\nPriority: low\n"
)


def test_retro_lists_the_entries_it_may_rerank(tmp_path: Path) -> None:
    """064 R1: open ideas and bugs with their rank and theme; never a nit, nor an entry being
    built, by its tag or by an open change's `idea:`."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "work" / "009-sync").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8")
    intent = "---\nid: 009\nslug: sync\ntier: 1\nstage: build\nidea: 2026-10-05-1\n---\n\n# Sync\n"
    (root / ".sdlc" / "work" / "009-sync" / "intent.md").write_text(intent, encoding="utf-8")
    got = _retro(root)["entries"]
    assert got == [
        {"id": "2026-10-01-1", "title": "Reopen drafts", "kind": "idea", "priority": None,
         "theme": "drafts", "age_days": 23},
        {"id": "2026-10-02-1", "title": "Drafts vanish", "kind": "bug", "priority": None,
         "theme": None, "age_days": 22},
    ]  # fmt: skip


@pytest.mark.parametrize(
    "edit, problem",
    [
        (lambda t: t.replace("Why it matters.\n", "Why it matters.\n\nPriority: high\n"), None),
        (lambda t: t.replace("Theme: drafts", "Theme: editing"), None),
        (lambda t: t.replace("Priority: low\n", ""), None),
        (lambda t: t + "\n## [2026-10-24-1] [idea] A new seed\n\nFrom the retro.\n", None),
        (lambda t: t.split("## [2026-10-05-1]")[0], "2026-10-05-1 was removed"),
        (lambda t: t.replace("Why it matters.", "Why it matters less."), "2026-10-01-1 changed"),
        (lambda t: t.replace("Severity: high", "Severity: low"), "2026-10-02-1 changed"),
        (lambda t: t.replace("[idea] Reopen drafts", "[idea] Reopen saved drafts"), "changed"),
    ],
)
def test_a_retro_only_reranks_and_appends_to_the_register(edit, problem) -> None:
    """064 R5: a retrospective sets `Priority:` and `Theme:` lines and appends its seeds; an entry
    leaves, or is rewritten, through /sdlc:idea or ship, never through a retro."""
    before, after = sdlc.parse_entries(REGISTER), sdlc.parse_entries(edit(REGISTER))
    got = sdlc.retro.register_drift(before, after)
    if problem is None:
        assert got == []
    else:
        assert len(got) == 1 and problem in got[0]


def test_retro_commit_refuses_a_register_entry_it_removed(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    _direction(root)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "seed")
    (root / ".sdlc" / "DIRECTION.md").write_text("# Direction\n\nNew goals.\n", encoding="utf-8")
    (root / ".sdlc" / "work" / "inbox.md").write_text("# Ideas\n", encoding="utf-8")
    assert sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24)) == 1
    refusals = json.loads(capsys.readouterr().out)["refusals"]
    assert refusals == ["2026-10-24-1 was removed: retire it with /sdlc:idea, not a retro"]


# 553 R15: a retrospective's seeds and re-rank, given as an edit file.

RETRO_DAY = date(2026, 10, 24)
SEED = "## [2026-10-24-1] [idea] Name drafts\n\nThe retrospective found it.\n"


def _retro_from(root: Path, capsys, text: str) -> tuple[int, dict]:
    path = root / ".sdlc" / "reports" / "register" / "2026-10-24.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    capsys.readouterr()
    code = sdlc.retro.cmd_retro_commit(root, RETRO_DAY, path)
    return code, json.loads(capsys.readouterr().out)


def _ranked(tmp_path: Path, goals: bool = True) -> Path:
    """A repo with REGISTER committed, and, with `goals`, a direction doc the day's retrospective
    has edited."""
    root = _repo(tmp_path)
    _direction(root)
    (root / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "seed")
    if goals:
        (root / ".sdlc" / "DIRECTION.md").write_text("# Direction\n\nNew.\n", encoding="utf-8")
    return root


def test_retro_commit_makes_a_files_edits_in_its_own_commit(tmp_path: Path, capsys) -> None:
    """553 R15: the seeds and the re-rank land in the one `Retrospective` commit, with the other
    files, the report counts them as it would a hand edit, and the file is gone after."""
    root = _ranked(tmp_path)
    edits = f"Set 2026-10-01-1 Priority: high\nSet 2026-10-05-1 Priority:\n\n{SEED}"
    code, out = _retro_from(root, capsys, edits)
    assert code == 0, out
    want = REGISTER.replace("Theme: drafts\n", "Theme: drafts\nPriority: high\n")
    want = want.replace("Priority: low\n", "").rstrip("\n") + f"\n\n{SEED}"
    assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == want
    assert _git(root, "log", "-1", "--format=%s") == "Retrospective 2026-10-24"
    assert _git(root, "log", "--format=%s").count("\n") == 2, "one commit over the two there"
    assert _git(root, "show", "--name-only", "--format=", "HEAD").split() == out["paths"] == [
        ".sdlc/DIRECTION.md", ".sdlc/retros/2026-10-24.md", ".sdlc/work/inbox.md",
    ]  # fmt: skip
    assert _git(root, "status", "--short") == ""
    assert not (root / ".sdlc" / "reports" / "register" / "2026-10-24.md").exists()


def test_retro_commit_records_a_rerank_alone(tmp_path: Path, capsys) -> None:
    """553 R15: a file is something to record, with no other file changed."""
    root = _ranked(tmp_path, goals=False)
    code, out = _retro_from(root, capsys, "Set 2026-10-02-1 Theme: drafts\n")
    assert code == 0 and ".sdlc/work/inbox.md" in out["paths"], out


@pytest.mark.parametrize(
    "edits, why",
    [
        ("Update 2026-10-01-1\n\n## [2026-10-01-1] [idea] Else\n\nNo.\n", "Update 2026-10-01-1"),
        ("Retire 2026-10-01-1: declined\n", "Retire 2026-10-01-1"),
        ("Set 2026-10-01-1 Issue: 12\n", "2026-10-01-1 changed beyond"),
        ("Set 2026-10-01-1 Priority: huge\n", "Priority must be one of"),
        ("Set 2026-10-09-1 Priority: high\n", "2026-10-09-1 isn't in the register"),
        ("## [2026-10-24-1] [bug] No severity\n\nIt breaks.\n", "no `Severity:` line"),
        ("Set 2026-10-01-1 Colour: red\n", "2026-10-24.md: line 1"),
    ],
)
def test_retro_commit_refuses_an_edit_that_isnt_its_own(tmp_path: Path, capsys, edits, why) -> None:
    """553 R15: a retrospective files seeds and re-ranks; an entry is changed or retired through
    /sdlc:idea or /sdlc:bug, and a refusal leaves the register, `HEAD` and the file."""
    root = _ranked(tmp_path)
    head = _git(root, "rev-parse", "HEAD")
    code, out = _retro_from(root, capsys, edits)
    assert code == 1 and any(why in r for r in out["refusals"]), out
    assert _git(root, "rev-parse", "HEAD") == head
    assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == REGISTER
    assert not (root / ".sdlc" / "retros" / "2026-10-24.md").exists()
    assert (root / ".sdlc" / "reports" / "register" / "2026-10-24.md").is_file()


def test_retro_commit_never_takes_a_hand_edit_beside_a_file(tmp_path: Path, capsys) -> None:
    """553 R15: with a file, a register someone else is editing is refused and left alone."""
    root = _ranked(tmp_path)
    register = root / ".sdlc" / "work" / "inbox.md"
    theirs = REGISTER + "\n## [2026-10-23-1] [idea] Theirs\n\nHalf wri"
    register.write_text(theirs, encoding="utf-8", newline="\n")
    code, out = _retro_from(root, capsys, SEED)
    assert code == 1 and any(".sdlc/work/inbox.md" in r for r in out["refusals"]), out
    assert register.read_text(encoding="utf-8") == theirs


def test_an_insight_may_name_a_seed_the_same_file_files(tmp_path: Path, capsys) -> None:
    """553 R15: insights are checked on the register as it will be, so a Disposition may name a
    seed the file files, and one naming a seed nothing holds is still refused."""
    root = _ranked(tmp_path)
    _draft(root, RETRO_DAY, Speed={"Disposition": "seed 2026-10-24-1"})
    code, out = _retro_from(root, capsys, SEED.replace("2026-10-24-1", "2026-10-24-2"))
    assert code == 1 and "2026-10-24-1, which the register doesn't hold" in str(out["refusals"])
    code, out = _retro_from(root, capsys, SEED)
    assert code == 0, out


def test_a_failed_retro_commit_puts_the_register_back(tmp_path: Path, capsys) -> None:
    """553 R15: git refusing the commit leaves the register and its place in the index as they
    were and no report, so the same file goes through on a rerun."""
    root = _ranked(tmp_path)
    hook = root / ".git" / "hooks" / "pre-commit"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    code, out = _retro_from(root, capsys, SEED)
    assert code == 1 and "git commit failed" in out["refusals"][0], out
    assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == REGISTER
    assert _git(root, "status", "--porcelain").strip().split() == ["M", ".sdlc/DIRECTION.md"]
    source = root / ".sdlc" / "reports" / "register" / "2026-10-24.md"
    assert source.is_file()
    hook.unlink()
    assert sdlc.retro.cmd_retro_commit(root, RETRO_DAY, source) == 0, capsys.readouterr().out


def test_a_report_that_fails_puts_the_register_back(tmp_path: Path, capsys, monkeypatch) -> None:
    """553 R15: the register is written before the report, so a report that raises takes the
    register's edit back with it, and leaves the file for a rerun."""
    root = _ranked(tmp_path)
    register = root / ".sdlc" / "work" / "inbox.md"
    seen: list[str] = []

    def broken(*_a, **_k):
        seen.append(register.read_text(encoding="utf-8"))
        raise RuntimeError("no report")

    monkeypatch.setattr(sdlc.retro, "retro_report", broken)
    with pytest.raises(RuntimeError, match="no report"):
        _retro_from(root, capsys, SEED)
    assert len(seen) == 1 and SEED in seen[0], "the register was written first"
    assert register.read_text(encoding="utf-8") == REGISTER
    assert _git(root, "status", "--porcelain").strip().split() == ["M", ".sdlc/DIRECTION.md"]
    assert (root / ".sdlc" / "reports" / "register" / "2026-10-24.md").is_file()


def test_retro_commit_says_why_it_cant_read_the_register(tmp_path: Path, capsys) -> None:
    """553 R15: a register that isn't UTF-8 is a refusal, as `inbox-commit` gives, never a
    traceback."""
    root = _ranked(tmp_path)
    (root / ".sdlc" / "work" / "inbox.md").write_bytes(b"\xff\xfe\n")
    head = _git(root, "rev-parse", "HEAD")
    code, out = _retro_from(root, capsys, SEED)
    assert code == 1 and "the register can't be read: " in out["refusals"][0], out
    assert _git(root, "rev-parse", "HEAD") == head


def test_retro_commit_holds_the_lock_from_its_reading_to_its_commit(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """553 R15: another session's filing waits for the whole of it, so neither loses an entry."""
    root = _ranked(tmp_path)
    held: list[str] = []
    real, lock = sdlc.retro.retro_report, sdlc.closing._main_lock

    @contextlib.contextmanager
    def watched(home):
        with lock(home):
            held.append("in")
            yield
            held.append(_git(root, "log", "-1", "--format=%s"))

    def report(*a, **k):
        held.append("report")
        return real(*a, **k)

    monkeypatch.setattr(sdlc.closing, "_main_lock", watched)
    monkeypatch.setattr(sdlc.retro, "retro_report", report)
    real_read = sdlc.register_file.read
    monkeypatch.setattr(
        sdlc.register_file, "read", lambda *a: (held.append("read"), real_read(*a))[1]
    )
    code, out = _retro_from(root, capsys, SEED)
    assert code == 0, out
    assert held[0] == "in" and held[-1] == "Retrospective 2026-10-24", held
    assert "read" in held and "report" in held


def test_it_commits_the_direction_doc_and_the_seeds_and_nothing_else(tmp_path, capsys) -> None:
    root = _repo(tmp_path)
    _direction(root)
    code = sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24))
    out = json.loads(capsys.readouterr().out)
    assert code == 0, out["refusals"]
    assert _git(root, "log", "-1", "--format=%s") == "Retrospective 2026-10-24"
    assert _git(root, "show", "--name-only", "--format=", "HEAD").splitlines() == [
        ".sdlc/DIRECTION.md",
        ".sdlc/retros/2026-10-24.md",
        ".sdlc/work/inbox.md",
    ]
    assert _git(root, "status", "--porcelain") == ""
    assert sdlc.last_retrospective(root, "main")["date"] == "2026-10-24"


def test_retro_commit_writes_the_report_it_would_print(tmp_path: Path) -> None:
    """R5, R6: the committed report is the one `retro --report` renders for the window the commit
    closes, figures from history and no placeholder left."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", trailers=(TOTALS.format(elapsed=90, agent=30),))
    _direction(root)
    shown = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    assert sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24)) == 0
    committed = (root / ".sdlc" / "retros" / "2026-10-24.md").read_text(encoding="utf-8")
    assert committed == shown
    assert "{{" not in committed and "| 1 | 1 | 1h 30m | 1h 30m | 30m |" in committed


def test_retro_commit_refuses_a_report_already_there(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    _direction(root)
    (root / ".sdlc" / "retros").mkdir()
    (root / ".sdlc" / "retros" / "2026-10-24.md").write_text("by hand\n", encoding="utf-8")
    before = _state(root)
    assert sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24)) == 1
    refusals = json.loads(capsys.readouterr().out)["refusals"]
    assert refusals == [".sdlc/retros/2026-10-24.md already exists: retro-commit writes the "
                        "report itself"]  # fmt: skip
    assert _state(root) == before


def _stray(root: Path) -> None:
    _direction(root)
    (root / "README.md").write_text("edited\n", encoding="utf-8")


def _review_too(root: Path) -> None:
    """A retro's lesson for the review doc goes through a change and its ship review, never its
    own commit (nit 2026-11-04-1)."""
    _direction(root)
    (root / ".sdlc" / "REVIEW.md").write_text("# Review\n\nA new pass.\n", encoding="utf-8")


def _config_too(root: Path) -> None:
    _direction(root)
    (root / ".sdlc" / "config.toml").write_text('[review]\nsensitive = ["x/"]\n', encoding="utf-8")


def _nothing(root: Path) -> None:
    pass


def _today_already(root: Path) -> None:
    _record(root, "2026-10-24")
    _direction(root)


def _off_main(root: Path) -> None:
    _git(root, "switch", "-q", "-c", "elsewhere")
    _direction(root)


@pytest.mark.parametrize(
    "spoil, why",
    [
        (_stray, "also changed: README.md"),
        (_review_too, "also changed: .sdlc/REVIEW.md"),
        (_config_too, "also changed: .sdlc/config.toml"),
        (_nothing, "nothing to record"),
        (_today_already, "one a day"),
        (_off_main, "isn't on main"),
    ],
)
def test_it_refuses_before_writing_anything(tmp_path: Path, capsys, spoil, why) -> None:
    root = _repo(tmp_path)
    spoil(root)
    before = _state(root)
    assert sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24)) == 1
    assert any(why in r for r in json.loads(capsys.readouterr().out)["refusals"])
    assert _state(root) == before


def test_it_refuses_from_a_change_worktree(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    tree = tmp_path / "tree"
    _git(root, "worktree", "add", "-q", "-b", "001-x", str(tree))
    _direction(tree)
    before = _state(root), _state(tree)
    assert sdlc.retro.cmd_retro_commit(tree, date(2026, 10, 24)) == 1
    assert any("main checkout" in r for r in json.loads(capsys.readouterr().out)["refusals"])
    assert (_state(root), _state(tree)) == before


# ---------------------------------------------------------------- follow-through: ids and statuses


def _template_example() -> str:
    """The example the plugin's direction template shows, out of its quote and fence."""
    text = (ROOT / "templates" / "direction.md").read_text(encoding="utf-8")
    quoted = "\n".join(
        ln[2:] if ln.startswith("> ") else ln.lstrip(">") for ln in text.splitlines()
    )
    return quoted.split("```\n", 2)[1]


def test_the_templates_example_parses_to_its_ids() -> None:
    out = sdlc.direction_items(_template_example())
    assert out["problems"] == []
    assert [(i["id"], i["status"]) for i in out["items"]] == [
        ("G1", "open"), ("G2", "dropped"), ("M1", "open"), ("M2", "revised"), ("M3", "open"),
        ("I1", "open"),
    ]  # fmt: skip
    m1 = next(i for i in out["items"] if i["id"] == "M1")
    assert m1["groups"] == {
        "changes": ["006"],
        "seeds": ["2026-10-01-2"],
    }
    g1 = next(i for i in out["items"] if i["id"] == "G1")
    assert (g1["serves"], m1["serves"]) == (["O1"], ["G1"])


def test_the_template_itself_holds_no_items() -> None:
    """The example is fenced: a scaffold copied as it is has nothing open to carry."""
    text = (ROOT / "templates" / "direction.md").read_text(encoding="utf-8")
    assert sdlc.direction_items(text)["items"] == []
    # 341 R10: it asks for the proposed intents, after the milestones.
    sections = re.findall(r"^## (.+)$", text, re.M)
    assert sections.index("Proposed intents") == sections.index("Milestones") + 1
    assert "`- I<n>. <title>`" in text


DOC = """\
# Direction

## Goals

- G1. Drafts are never lost
- ~~G2. Drafts sync across devices~~ Done: 012 shipped it
- ~~G3. Offline drafts~~ Dropped: nobody asked for it

## Milestones

### M1. One draft per document

Saving twice keeps one.

Groups: 011-keep-one-draft, "Reopen drafts from the list"

### ~~M2. Draft titles~~ Revised → M3: titles come from the first line

### M3. Titles from the first line

Groups: 014
"""


def test_statuses_reasons_successors_and_next_ids() -> None:
    out = sdlc.direction_items(DOC)
    assert out["problems"] == []
    by = {i["id"]: i for i in out["items"]}
    assert by["G2"]["status"] == "done" and by["G2"]["reason"] == "012 shipped it"
    assert by["G3"]["status"] == "dropped"
    assert (by["M2"]["status"], by["M2"]["successor"]) == ("revised", "M3")
    assert by["M1"]["groups"] == {"changes": ["011"], "seeds": ["Reopen drafts from the list"]}
    assert by["M3"]["groups"]["changes"] == ["014"]
    assert out["next_ids"] == {"G": "G4", "M": "M4", "I": "I1"}


@pytest.mark.parametrize(
    "line, problem",
    [
        ("- ~~G1. Gone~~", "with no Done, Dropped or Revised"),
        ("- ~~G1. Gone~~ Dropped:", "dropped without a reason"),
        ("- ~~G1. Gone~~ Revised → G9: narrower", "G9, which isn't in the doc"),
        ("- G1. Once\n- G1. Twice", "G1 is used twice"),
    ],
)
def test_a_bad_item_is_a_problem_not_a_raise(line: str, problem: str) -> None:
    out = sdlc.direction_items(f"## Goals\n\n{line}\n")
    assert any(problem in p for p in out["problems"]), out["problems"]


def test_a_doc_without_ids_or_no_doc_is_a_first_retrospective(tmp_path: Path) -> None:
    assert sdlc.direction_items("# Direction\n\n## Goals\n\nShip releases.\n")["items"] == []
    assert sdlc.direction_items("# Direction\n\n## Goals\n\nShip releases.\n")["problems"] == []
    direction = _retro(_repo(tmp_path))["direction"]
    assert direction["items"] == [] and direction["next_ids"] == {"G": "G1", "M": "M1", "I": "I1"}


# ---------------------------------------------------------------- what goals and milestones serve


def test_a_goal_cites_the_outcomes_at_the_end_of_its_line() -> None:
    """092 R1: a trailing `(O1, O3)`, as text and in order; anything else in it cites nothing, and
    the title keeps it."""
    doc = (
        "## Goals\n\n"
        "- G6. Each rule is said once (O2)\n"
        "- G7. **Lean.** The loop costs less (O1, O3,O6)\n"
        "- ~~G8. Offline drafts (O4)~~ Dropped: nobody asked for it\n"
        "- G9. Drafts are kept (see below)\n"
        "- G10. Drafts sync\n"
        "- G11. Drafts merge (O1, later)\n"
        "- G12. Drafts survive a crash, a restart and a move between the\n"
        "  devices a person uses (O2, O5)\n"
        "- G13. Drafts are small\n\n  (O3)\n"
        "- ~~G14. Drafts are shared~~ Dropped: nobody asked, not even\n  for (O1)\n"
        "- G15. Drafts are fast\n- O1. In the wrong doc\n  (O4)\n"
    )
    by = {i["id"]: i for i in sdlc.direction_items(doc)["items"]}
    assert by["G6"]["serves"] == ["O2"] and by["G6"]["title"] == "Each rule is said once (O2)"
    assert by["G7"]["serves"] == ["O1", "O3", "O6"] and by["G7"]["name"] == "Lean"
    assert by["G8"]["serves"] == ["O4"] and by["G8"]["status"] == "dropped"
    assert by["G9"]["serves"] == [] and by["G10"]["serves"] == [] and by["G11"]["serves"] == []
    # A goal wrapped onto indented lines cites at the end of its last one; a later paragraph
    # isn't the goal's.
    assert by["G12"]["serves"] == ["O2", "O5"]
    assert by["G12"]["title"] == "Drafts survive a crash, a restart and a move between the"
    assert by["G13"]["serves"] == [] and by["G14"]["serves"] == [] and by["G15"]["serves"] == []


def test_a_milestone_cites_on_its_serves_line() -> None:
    """092 R2: the `G<n>`/`O<n>` tokens of a milestone's first `Serves:` line; other words are
    ignored, and a `Serves:` line anywhere but under a milestone is nothing."""
    doc = (
        "## Goals\n\n- G1. Drafts are kept (O1)\n\nServes: O9\n\n"
        "## Milestones\n\n"
        '### M1. One draft\n\nGroups: 011, "Reopen drafts"\nServes: G1, O4 and then some\n'
        "Serves: O5\n\n"
        "### M2. Titles\n\nGroups: 012\n\n"
        "## Next major release\n\nServes: O7\n"
    )
    by = {i["id"]: i for i in sdlc.direction_items(doc)["items"]}
    assert by["M1"]["serves"] == ["G1", "O4"]
    assert by["M1"]["groups"] == {"changes": ["011"], "seeds": ["Reopen drafts"]}
    assert by["M2"]["serves"] == [] and by["M2"]["groups"]["changes"] == ["012"]
    assert by["G1"]["serves"] == ["O1"]
    product = sdlc.product_items("## Outcomes\n\n- O1. **Setup.** Unaided\n\nServes: O2\n")
    assert product["items"][0]["serves"] == []


@pytest.mark.parametrize(
    "doc",
    [
        "## Goals\n\n- G1. Kept\n\n## Milestones\n\n### M1. One\n\nGroups: 011\n",
        "## Goals\n\n- G1. Kept (O1,\n\n## Milestones\n\n### M1. One\n\nServes: nonsense, G\n",
        "## Goals\n\n- G1. Kept (O99)\n\n## Milestones\n\n### M1. One\n\nServes: G9, O42\n",
    ],
)
def test_citations_never_add_a_problem(doc: str) -> None:
    """092 R3: no citation, a malformed one, or one naming nothing is reported by `retro`, never a
    format problem `retro-commit` would refuse."""
    assert sdlc.direction_items(doc)["problems"] == []


def test_retro_commit_takes_an_uncited_goal(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    _direction(root)
    (root / ".sdlc" / "DIRECTION.md").write_text(
        "# Direction\n\n## Goals\n\n- G1. Drafts are kept\n\n## Milestones\n\n"
        "### M1. One draft\n\nGroups: 011\n",
        encoding="utf-8",
    )
    code = sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24))
    assert code == 0, capsys.readouterr().out
    assert _git(root, "log", "-1", "--format=%s") == "Retrospective 2026-10-24"


def test_each_grouped_seed_and_change_says_what_it_became(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(
        "# Ideas\n\n## [2026-10-01-1] [seed] Still waiting\n\nx\n", encoding="utf-8"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "seed")
    _close(root, "011-keep-one-draft", idea="Reopen drafts from the list")
    (root / ".sdlc" / "work" / "012-open-one").mkdir(parents=True)
    (root / ".sdlc" / "work" / "012-open-one" / "intent.md").write_text(
        INTENT.format(id="012", slug="open-one", tier=1, impact="", created="2026-10-20",
                      title="open one").replace("stage: shipped", "stage: build"),
        encoding="utf-8",
    )  # fmt: skip
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "DIRECTION.md").write_text(
        '## Milestones\n\n### M1. Drafts\n\nGroups: 011, 012, 099, "Reopen drafts from the list",'
        ' "Still waiting", "Thrown away"\n',
        encoding="utf-8",
    )
    rows = _retro(root)["direction"]["milestones"]["M1"]
    verdicts = {r["entry"]: (r["verdict"], r.get("change")) for r in rows}
    assert verdicts == {
        "011": ("closed", "011-keep-one-draft"),
        "012": ("open", None),
        "099": ("unknown", None),
        "Reopen drafts from the list": ("shipped", "011-keep-one-draft"),
        "Still waiting": ("open", None),
        "Thrown away": ("vanished", None),
    }


def test_a_seed_named_by_id_reads_shipped_open_or_vanished(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(
        "# Inbox\n\n## [2026-10-01-2] [seed] Still waiting\n\nx\n", encoding="utf-8"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "seed")
    _close(root, "011-keep-one-draft", idea="2026-10-01-1")
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "DIRECTION.md").write_text(
        "## Milestones\n\n### M1. Drafts\n\nGroups: 2026-10-01-1, 2026-10-01-2, 2026-10-01-3\n",
        encoding="utf-8",
    )
    rows = _retro(root)["direction"]["milestones"]["M1"]
    assert {r["entry"]: (r["verdict"], r.get("change")) for r in rows} == {
        "2026-10-01-1": ("shipped", "011-keep-one-draft"),
        "2026-10-01-2": ("open", None),
        "2026-10-01-3": ("vanished", None),
    }


FIXES_TRAILER = "Sdlc-Fixes: {} severity=high reported=2026-10-01 introduced_by=unknown"


def test_a_bug_a_change_fixed_reads_shipped_under_its_milestone(tmp_path: Path) -> None:
    """307 R1: a grouped bug a closed change fixed is `shipped`, with that change and its close
    date: named on the intent's `fixes:` and the `Close` commit's `Sdlc-Fixes:`, or on either
    alone, so a change whose intent line was lost still counts."""
    root = _repo(tmp_path)
    _close(root, "011-fix-both", fixes="[2026-10-01-1]", closed="2026-10-03",
           trailers=(FIXES_TRAILER.format("2026-10-01-1"),))  # fmt: skip
    _close(root, "012-fix-trailer", closed="2026-10-04",
           trailers=(FIXES_TRAILER.format("2026-10-01-2"),))  # fmt: skip
    _close(root, "013-fix-intent", fixes="[2026-10-01-3]", closed="2026-10-05")
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "DIRECTION.md").write_text(
        "## Milestones\n\n### M1. Bugs\n\nGroups: 2026-10-01-1, 2026-10-01-2, 2026-10-01-3, "
        "2026-10-01-4\n",
        encoding="utf-8",
    )
    rows = _retro(root)["direction"]["milestones"]["M1"]
    assert {r["entry"]: (r["verdict"], r.get("change"), r.get("date")) for r in rows} == {
        "2026-10-01-1": ("shipped", "011-fix-both", "2026-10-03"),
        "2026-10-01-2": ("shipped", "012-fix-trailer", "2026-10-04"),
        "2026-10-01-3": ("shipped", "013-fix-intent", "2026-10-05"),
        "2026-10-01-4": ("vanished", None, None),
    }


def test_a_titled_group_ref_is_not_matched_by_a_fix_id(tmp_path: Path) -> None:
    """307 R2: a fix names its bug by id; a `Groups:` reference by quoted title is never matched
    by it, even when the title is the bug's, which the register's history holds."""
    root = _repo(tmp_path)
    bug = "## [2026-10-01-1] [bug] Drafts vanish\n\nWhy.\n\n"
    _filed(root, "# Inbox\n\n" + bug)
    _retire(root, "tidy the register", bug)
    _close(root, "011-fix-it", fixes="[2026-10-01-1]",
           trailers=(FIXES_TRAILER.format("2026-10-01-1"),))  # fmt: skip
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "DIRECTION.md").write_text(
        '## Milestones\n\n### M1. Bugs\n\nGroups: "Drafts vanish"\n', encoding="utf-8"
    )
    rows = _retro(root)["direction"]["milestones"]["M1"]
    assert [r["verdict"] for r in rows] == ["vanished"]


def test_a_milestone_whose_bug_was_fixed_follows_through_as_done(tmp_path: Path) -> None:
    """307 R3: a milestone open at the last retrospective whose only grouped seed a change fixed
    (and retired) follows through as `done`, never `dropped`."""
    root = _repo(tmp_path)
    bug = "## [2026-10-09-1] [bug] Drafts vanish\n\nWhy.\n\n"
    direction = "# Direction\n\n## Milestones\n\n### M1. No lost drafts\n\nGroups: 2026-10-09-1\n"
    _retrospective(root, "2026-10-10", direction, "# Inbox\n\n" + bug)
    _retire(root, "Retire 2026-10-09-1", bug)
    _close(root, "001-keep-drafts", fixes="[2026-10-09-1]", closed="2026-10-12",
           trailers=(FIXES_TRAILER.format("2026-10-09-1"),))  # fmt: skip
    milestones = _retro(root)["follow_through"]["milestones"]
    assert [(r["id"], r["verdict"]) for r in milestones["rows"]] == [("M1", "done")]


def test_a_seed_shipped_by_an_idea_holding_its_heading_reads_shipped(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "011-keep-one-draft", idea="[2026-10-01] [seed] Reopen drafts from the list")
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "DIRECTION.md").write_text(
        '## Milestones\n\n### M1. Drafts\n\nGroups: "Reopen drafts from the list"\n',
        encoding="utf-8",
    )
    rows = _retro(root)["direction"]["milestones"]["M1"]
    assert [(r["verdict"], r.get("change")) for r in rows] == [("shipped", "011-keep-one-draft")]


def _committed_direction(root: Path, text: str) -> None:
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "DIRECTION.md").write_text(text, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Retrospective 2026-10-10")


@pytest.mark.parametrize(
    "new, refused",
    [
        ("## Goals\n\n- G2. Something else\n", "G1 was open and the new direction doc drops it"),
        ("## Goals\n\n- ~~G1. Ship~~ Done: 011\n", None),
        ("## Goals\n\n- G1. Ship, still\n", None),
        ("## Goals\n\n- ~~G1. Ship~~\n", "with no Done, Dropped or Revised"),
    ],
)
def test_retro_commit_refuses_a_doc_that_drops_an_open_id(tmp_path, capsys, new, refused) -> None:
    root = _repo(tmp_path)
    _committed_direction(root, "## Goals\n\n- G1. Ship\n- ~~G9. Old~~ Done: long ago\n")
    (root / ".sdlc" / "DIRECTION.md").write_text(new, encoding="utf-8")
    before = _git(root, "rev-parse", "HEAD")
    code = sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24))
    out = json.loads(capsys.readouterr().out)
    if refused:
        assert code == 1 and any(refused in r for r in out["refusals"]), out["refusals"]
        assert _git(root, "rev-parse", "HEAD") == before
    else:
        # G9 was already struck, so leaving it out is fine.
        assert code == 0, out["refusals"]


@pytest.mark.parametrize(
    "new, refused",
    [
        ("## Proposed intents\n\n- I2. Something else\n",
         "I1 was open and the new direction doc drops it: carry it, or strike it with Done, "
         "Dropped or Revised"),
        ("## Proposed intents\n\n- ~~I1. Keep drafts~~ Done: 052-keep-drafts\n", None),
        ("## Proposed intents\n\n- I1. Keep drafts\n", None),
    ],
)  # fmt: skip
def test_retro_commit_refuses_dropping_an_open_proposed_intent(
    tmp_path, capsys, new, refused
) -> None:
    """341 R3: an open `I` id is carried or struck, never dropped; one struck already may go."""
    root = _repo(tmp_path)
    _committed_direction(
        root, "## Proposed intents\n\n- I1. Keep drafts\n- ~~I9. Old~~ Dropped: long ago\n"
    )
    (root / ".sdlc" / "DIRECTION.md").write_text(new, encoding="utf-8")
    before = _git(root, "rev-parse", "HEAD")
    code = sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24))
    out = json.loads(capsys.readouterr().out)
    if refused:
        assert code == 1 and any(refused in r for r in out["refusals"]), out["refusals"]
        assert _git(root, "rev-parse", "HEAD") == before
    else:
        assert code == 0, out["refusals"]


def test_the_first_direction_doc_has_nothing_to_carry(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "DIRECTION.md").write_text("## Goals\n\n- G1. Ship\n", encoding="utf-8")
    assert sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24)) == 0, capsys.readouterr().out


# ---------------------------------------------------------------- when one is due


def _due(root: Path, config: str = "") -> dict:
    if config:
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    return sdlc.retro_due(root, sdlc.load_config(root)[0])


def _tag(root: Path, version: str) -> None:
    _git(root, "commit", "-q", "--allow-empty", "-m", f"Release {version}")
    _git(root, "tag", "-a", f"v{version}", "-m", f"v{version}")


def test_one_release_is_not_due_and_two_are(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _tag(root, "0.1.0")
    assert _due(root) == {"due": False, "why": [], "releases": ["v0.1.0"]}
    _tag(root, "0.2.0")
    due = _due(root)
    assert due["due"] and "2 releases since the start, with none yet" in due["why"][0]


def test_a_major_release_alone_is_due(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _tag(root, "1.4.0")
    _record(root, "2026-10-10")
    _tag(root, "2.0.0")
    due = _due(root)
    assert due["releases"] == ["v2.0.0"]
    assert due["why"] == ["major release v2.0.0"]


def test_a_breaking_change_in_a_minor_release_makes_no_retrospective_due(tmp_path: Path) -> None:
    """546 R9: the major rule reads the version alone, never the changes' impacts."""
    root = _repo(tmp_path)
    _tag(root, "1.4.0")
    _record(root, "2026-10-10")
    _close(root, "001-drop-the-export", impact="breaking")
    _tag(root, "1.5.0")
    assert _due(root) == {"due": False, "why": [], "releases": ["v1.5.0"]}


def test_releases_before_the_last_retrospective_dont_count(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _tag(root, "0.1.0")
    _tag(root, "0.2.0")
    _record(root, "2026-10-10")
    _tag(root, "0.3.0")
    assert _due(root) == {"due": False, "why": [], "releases": ["v0.3.0"]}


def test_zero_turns_the_count_off_but_not_a_major(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    for version in ("0.1.0", "0.2.0", "0.3.0"):
        _tag(root, version)
    assert not _due(root, "[retro]\nafter_releases = 0\n")["due"]
    _tag(root, "1.0.0")
    assert _due(root)["why"] == ["major release v1.0.0"]


def test_a_tag_template_without_a_version_counts_and_never_raises(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """`release.tag = "stable*"` names no version, so there is no major rule, only the count, and
    `status`, which asks on every run, still answers."""
    root = _repo(tmp_path)
    for name in ("stable-a", "stable-b"):
        _git(root, "commit", "-q", "--allow-empty", "-m", name)
        _git(root, "tag", "-a", name, "-m", name)
    due = _due(root, '[release]\ntag = "stable-*"\n')
    assert due["releases"] == ["stable-a", "stable-b"] and due["why"][0].startswith("2 releases")
    (root / ".sdlc" / "config.toml").write_text('[release]\ntag = "stable"\n', encoding="utf-8")
    _git(root, "tag", "-a", "stable", "-m", "stable")
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    assert sdlc.main() == 0
    assert "■ Problems" in capsys.readouterr().out


def test_an_item_written_as_the_other_kind_is_a_problem() -> None:
    out = sdlc.direction_items("## Milestones\n\n- M1. A milestone as a bullet\n\n### G1. A goal\n")
    assert out["items"] == []
    assert any("M1 is written as the other kind" in p and "`### M1.`" in p for p in out["problems"])
    assert any("G1 is written as the other kind" in p and "`- G1.`" in p for p in out["problems"])


def test_an_open_items_own_words_are_its_title_not_a_status() -> None:
    (item,) = sdlc.direction_items("- G1. Done: nothing yet, Revised → M2: maybe\n")["items"]
    assert item["status"] == "open"
    assert item["title"] == "Done: nothing yet, Revised → M2: maybe"
    assert (item["reason"], item["successor"]) == ("", None)


# ---------------------------------------------------------------- what close measured


def _measured(
    root: Path, name: str, agent: int, stops: int, extra: tuple = (), targets: str = "target=2"
) -> None:
    """Close a change, then give its `Close` commit the trailers close writes. `targets` is how
    its `Sdlc-Totals` states the target: one flat `target=2`, as close wrote before it recorded an
    allowance, unless a test says otherwise."""
    _close(root, name, tier=2)
    close = _git(root, "log", "-1", "--format=%B")
    _git(root, "commit", "-q", "--amend", "-m", close + "\n\n" + "\n".join([
        "Sdlc-Mode: manual",
        "Sdlc-Coverage: transcripts=2 stages=design,ship",
        f"Sdlc-Totals: elapsed=90 agent={agent} response=10 away=0 blocked=0 stops={stops} "
        f"required=5 {targets} permission=1 ship_runs=1 reenter=0 in=1 cache_read=100 out=10",
        f"Sdlc-Stage: design segments=1 elapsed=30 agent={agent} gate=1 extra=1 cache_read=50",
        f"Sdlc-Role: builder runs=1 agent={agent} cache_read=20 out=5",
        *extra,
    ]))  # fmt: skip


def test_retro_reads_rework_within_each_change_apart_from_follow_up_rework(tmp_path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-before-measuring", tier=2)
    _measured(root, "002-keep-one-draft", 10, 6, (
        "Sdlc-Rework: revise=0 check_fail_first=0 written=100 final=100 rewrite=100",
        "Sdlc-Happy: intent=yes design=yes build=yes test=unknown ship=yes close=yes first=5 of=5",
    ))  # fmt: skip
    _measured(root, "003-draft-titles", 20, 8, (
        "Sdlc-Rework: revise=2 check_fail_first=3 written=300 final=100 rewrite=300",
        "Sdlc-Happy: intent=yes design=no build=no test=yes ship=yes close=yes first=4 of=6",
        "Sdlc-Spike: segments=2 elapsed=40 agent=12 in=1 cache_create=1 cache_read=1 out=1 "
        "edits=5 lines=80",
    ))  # fmt: skip
    out = _retro(root)
    group = out["metrics"]["groups"]["tier 2, manual"]["in_change"]
    assert group["first_time"] == {"intent": 1.0, "design": 0.5, "build": 0.5, "test": 1.0,
                                   "ship": 1.0, "close": 1.0}  # fmt: skip
    assert group["all_first"] == 0.5
    assert group["rework"]["revise"] == 1 and group["rework"]["rewrite"] == 200
    assert group["spike"] == {"changes": 1, "segments": 2, "agent": 12, "edits": 5}
    assert out["rework"] == [], "a change's own revising is never a later change's fix of it"
    assert group["ship_fixed"] == 0.0


def test_a_ship_stopped_for_its_own_findings_counts_as_first_time(tmp_path) -> None:
    root = _repo(tmp_path)
    _measured(root, "001-keep-one-draft", 10, 6, (
        "Sdlc-Happy: intent=yes design=yes build=yes test=unknown ship=fixed close=yes "
        "first=5 of=5",
    ))  # fmt: skip
    _measured(root, "002-draft-titles", 10, 6, (
        "Sdlc-Happy: intent=yes design=yes build=yes test=unknown ship=no close=yes first=4 of=5",
    ))  # fmt: skip
    group = _retro(root)["metrics"]["groups"]["tier 2, manual"]["in_change"]
    assert group["first_time"]["ship"] == 0.5
    assert group["ship_fixed"] == 0.5


def test_retro_reads_what_close_measured_and_counts_what_it_didnt(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-before-measuring", tier=2)
    _measured(root, "002-keep-one-draft", agent=10, stops=6)
    _measured(root, "003-draft-titles", agent=20, stops=8)
    out = _retro(root)["metrics"]
    assert (out["captured"], out["uncaptured"]) == (2, 1)
    group = out["groups"]["tier 2, manual"]
    assert group["changes"] == 2
    assert group["median"]["agent"] == 15 and group["median"]["stops"] == 7
    assert group["target"] == 6, "an old flat target=2 is worked out again from required=5"
    assert group["median"]["over"] == 1
    assert group["stages"]["design"]["agent"] == 15
    assert group["roles"]["builder"] == {"runs": 2, "agent": 30, "cache_read": 40, "out": 10}


def test_old_and_new_trailers_read_against_their_own_targets(tmp_path: Path) -> None:
    """A commit that recorded its allowance is read as written; one from before is read against
    its own gates plus the allowance retro is given, never against its flat target=2."""
    root = _repo(tmp_path)
    _measured(root, "001-keep-one-draft", agent=10, stops=9)  # old: required=5 target=2
    _measured(root, "002-draft-titles", agent=10, stops=6, targets="target=5 allowance=0")
    changes = sdlc.closed_changes(root, None, "main")
    group = sdlc.retro.metrics_summary(changes, allowance=1)["groups"]["tier 2, manual"]
    assert group["target"] == 5.5, "6 for the old commit, 5 as the new one recorded"
    assert group["median"]["over"] == 2, "9 - 6 and 6 - 5"
    groups = sdlc.retro.metrics_summary(changes, allowance=3)["groups"]
    assert groups["tier 2, manual"]["target"] == 6.5


def test_ship_findings_are_read_from_the_changes_own_commit(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    nid, slug = "004", "found-things"
    folder = root / ".sdlc" / "work" / f"{nid}-{slug}"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(
        INTENT.format(id=nid, slug=slug, tier=2, impact="patch", created="2026-10-01",
                      title="found things"), encoding="utf-8",
    )  # fmt: skip
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Ship it", "-m", "Sdlc-Findings: important=1 nit=3 cost=2")
    _git(root, "rm", "-r", "-q", f".sdlc/work/{nid}-{slug}")
    _git(root, "commit", "-q", "-m", f"Close {nid}-{slug}", "-m",
         "Sdlc-Mode: manual\nSdlc-Totals: agent=5 stops=5 required=5 target=2")  # fmt: skip
    [rec] = sdlc.closed_changes(root, None, "main")
    assert rec["findings"] == {"important": 1, "nit": 3, "cost": 2}
    group = sdlc.retro.metrics_summary([rec])["groups"]["tier 2, manual"]
    found = group["findings"]
    assert (found["important"], found["nit"], found["preexisting"]) == (1, 3, 0)
    assert found["passes"]["cost"] == 2
    # A trailer from before dispositions is unknown there, never zero answers.
    assert found["answered"] == 0


NEW_FINDINGS = (
    "Sdlc-Findings: important=1 nit=2 preexisting=1 correctness=2 contract=0 cost=2 context=0 "
    "fixed=correctness:1 recorded=cost:1,correctness:1 wrong=cost:1 intentional=0 minor=0 "
    "fresh=2 fresh_wrong=1"
)


def test_findings_with_dispositions_add_up_beside_an_old_trailer(tmp_path: Path) -> None:
    """Counts add from every trailer; dispositions only from the ones that carry them."""
    root = _repo(tmp_path)
    for nid, slug, trailer in (
        ("004", "old-trailer", "Sdlc-Findings: important=1 nit=3 cost=2"),
        ("005", "new-trailer", NEW_FINDINGS),
    ):
        folder = root / ".sdlc" / "work" / f"{nid}-{slug}"
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(
            INTENT.format(id=nid, slug=slug, tier=2, impact="patch", created="2026-10-01",
                          title=slug), encoding="utf-8",
        )  # fmt: skip
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "Ship it", "-m", trailer)
        _git(root, "rm", "-r", "-q", f".sdlc/work/{nid}-{slug}")
        _git(root, "commit", "-q", "-m", f"Close {nid}-{slug}", "-m",
             "Sdlc-Mode: manual\nSdlc-Totals: agent=5 stops=5 required=5 target=2")  # fmt: skip
    recs = sdlc.closed_changes(root, None, "main")
    found = sdlc.retro.metrics_summary(recs)["groups"]["tier 2, manual"]["findings"]
    assert (found["important"], found["nit"], found["preexisting"]) == (2, 5, 1)
    assert found["passes"]["correctness"] == 2 and found["passes"]["cost"] == 4
    assert found["answered"] == 1
    d = found["dispositions"]
    assert d["fixed"]["correctness"] == 1 and d["wrong"]["cost"] == 1
    assert d["recorded"] == {"correctness": 1, "contract": 0, "cost": 1, "context": 0}
    assert sum(d["minor"].values()) == 0
    # The fresh reviewer's numbers come only from the trailer that carries them.
    assert (found["fresh"], found["fresh_wrong"], found["fresh_counted"]) == (2, 1, 1)


# ---------------------------------------------------------------- the product doc's outcomes

PRODUCT = """\
# Product

## Outcomes

- O1. **Unaided setup.** A new user finishes setup unaided
- ~~O2. Drafts sync across devices~~ Dropped: nobody asked for it
- O3. **Exports.** Exports open in a spreadsheet
"""


def test_outcomes_have_statuses_and_next_ids() -> None:
    out = sdlc.product_items(PRODUCT + "- ~~O4. Teams share drafts~~ Revised → O3: exports\n")
    assert out["problems"] == []
    assert [(i["id"], i["status"]) for i in out["items"]] == [
        ("O1", "open"), ("O2", "dropped"), ("O3", "open"), ("O4", "revised"),
    ]  # fmt: skip
    assert out["next_ids"] == {"O": "O5"}


PROPOSED = """\
# Direction

## Goals

- G1. Ship (O1)

## Proposed intents

- I1. Keep drafts across devices
- ~~I2. Export drafts~~ Done: 052
- ~~I3. Share drafts~~ Dropped: nobody asked
- ~~I4. Sync on a timer~~ Revised → I5: on every save
- I5. Sync on every save
"""


def test_direction_items_read_proposed_intents() -> None:
    """341 R1: an `- I<n>.` line is a proposed intent, with the goals' struck forms and its own
    `next_ids`; in the product doc it is a problem."""
    out = sdlc.direction_items(PROPOSED)
    assert out["problems"] == []
    intents = [i for i in out["items"] if i["kind"] == "intent"]
    assert [(i["id"], i["status"], i["title"]) for i in intents] == [
        ("I1", "open", "Keep drafts across devices"),
        ("I2", "done", "Export drafts"),
        ("I3", "dropped", "Share drafts"),
        ("I4", "revised", "Sync on a timer"),
        ("I5", "open", "Sync on every save"),
    ]
    assert intents[3]["successor"] == "I5" and intents[1]["reason"] == "052"
    assert out["next_ids"] == {"G": "G2", "M": "M1", "I": "I6"}
    wrong = sdlc.product_items("- I1. A proposed intent\n")
    assert wrong["items"] == []
    assert any("intents belong in the direction doc" in p for p in wrong["problems"])
    heading = sdlc.direction_items("### I1. As a heading\n")
    assert any("I1 is written as the other kind" in p for p in heading["problems"])


@pytest.mark.parametrize(
    "parse, text, problem",
    [
        (sdlc.direction_items, "- O1. An outcome\n", "outcomes belong in the product doc"),
        (sdlc.product_items, "- G1. A goal\n", "goals belong in the direction doc"),
        (sdlc.product_items, "### O1. A heading\n", "O1 is written as the other kind"),
    ],
)  # fmt: skip
def test_an_id_in_the_wrong_doc_or_form_is_a_problem(parse, text: str, problem: str) -> None:
    out = parse(text)
    assert out["items"] == [] and any(problem in p for p in out["problems"]), out["problems"]


def test_the_default_product_doc_holds_no_outcomes_and_asks_for_them() -> None:
    """Its example is quoted and fenced: copied as it is, it has nothing open to carry."""
    path = ROOT / "defaults" / "PRODUCT.md"
    text = path.read_text(encoding="utf-8")
    assert sdlc.product_items(text) == {"items": [], "problems": [], "next_ids": {"O": "O1"}}
    assert sdlc.is_unfilled(path), "its `<` prompts are what setup fills"


def _product(root: Path, text: str = PRODUCT, evidence: list[str] | None = None) -> None:
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "PRODUCT.md").write_text(text, encoding="utf-8")
    if evidence is not None:
        (root / ".sdlc").mkdir(exist_ok=True)
        listed = ", ".join(json.dumps(c) for c in evidence)
        (root / ".sdlc" / "config.toml").write_text(f"[retro]\nevidence = [{listed}]\n", "utf-8")


def _serving(name: str, serves: str | None, moves: str = "") -> str:
    nid, slug = name.split("-", 1)
    text = INTENT.format(
        id=nid, slug=slug, tier=1, impact="patch", created="2026-10-01", title=slug
    )
    if serves is not None:
        text = text.replace("idea:\n", f"idea:\nserves: {serves}\n", 1)
    return text.replace("One draft.\n", f"One draft.\n{moves}", 1)


def test_with_no_product_doc_there_is_no_product_block(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-a")
    out = _retro(root)
    assert out["product"] is None
    assert out["changes"][0]["serves"] is None and out["changes"][0]["moves"] == []


def test_each_change_says_what_it_serves_and_what_should_move(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _product(root)
    _close(root, "001-a", intent=_serving("001-a", "[O1, O3]", "- **Moves O1, O3:** setups up\n"))
    _close(root, "002-b", intent=_serving("002-b", None))
    _close(root, "003-c", intent=_serving("003-c", "none"))
    out = _retro(root)
    a = out["changes"][0]
    assert a["serves"] == ["O1", "O3"]
    assert a["moves"] == [{"ids": ["O1", "O3"], "text": "setups up"}]
    product = out["product"]
    assert product["outcomes"]["O1"] == {
        "closed": [{"change": "001-a", "release": None, "moves": ["setups up"]}], "open": [],
    }  # fmt: skip
    assert "O2" not in product["outcomes"], "only open outcomes are scored"
    assert product["unlinked"] == ["002-b"] and product["none"] == ["003-c"]
    assert product["unserved"] == []
    assert product["next_ids"] == {"O": "O4"}


def test_an_empty_serves_line_counts_as_unlinked(tmp_path: Path) -> None:
    """447: `serves: []` and a bare `serves:` name no outcome, as no line, and are never `none`."""
    root = _repo(tmp_path)
    _product(root)
    _close(root, "001-a", intent=_serving("001-a", "[]"))
    _close(root, "002-b", intent=_serving("002-b", ""))
    product = _retro(root)["product"]
    assert product["unlinked"] == ["001-a", "002-b"] and product["none"] == []


def test_an_outcome_nothing_serves_is_unserved(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _product(root)
    _close(root, "001-a", intent=_serving("001-a", "[O1]"))
    assert _retro(root)["product"]["unserved"] == ["O3"]


def test_an_open_change_serving_a_struck_outcome_is_stale(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _product(root)
    folder = root / ".sdlc" / "work" / "004-open"
    folder.mkdir(parents=True)
    text = _serving("004-open", "[O2, O3]").replace("stage: shipped", "stage: build")
    (folder / "intent.md").write_text(text, encoding="utf-8")
    product = _retro(root)["product"]
    assert product["stale"] == [{"change": "004-open", "outcome": "O2"}]
    assert product["outcomes"]["O3"]["open"] == ["004-open"]


COVERAGE = """\
# Direction

## Goals

- G1. Drafts are kept (O1)
- G2. Drafts sync (O2)
- G3. Drafts are fast
- ~~G4. Offline drafts~~ Dropped: nobody asked for it
- G5. Drafts merge (O9)

## Milestones

### M1. Through its goal

Serves: G1

### M2. Cites nothing

Groups: 011

### M3. An unknown goal

Serves: G9

### M4. A struck outcome

Serves: G2, O2

### M5. A goal that cites nothing

Serves: G3
"""


def test_retro_names_goals_and_milestones_that_reach_no_open_outcome(tmp_path: Path) -> None:
    """092 R5: each open goal and milestone whose citations, a milestone's through its goals too,
    reach no open outcome, with why; in the doc's order, never a struck one."""
    root = _repo(tmp_path)
    _product(root)
    (root / ".sdlc" / "DIRECTION.md").write_text(COVERAGE, encoding="utf-8")
    got = [
        (r["id"], r["kind"], r["serves"], r["reaches"], r["why"])
        for r in _retro(root)["product"]["uncited"]
    ]
    assert got == [
        ("G2", "goal", ["O2"], ["O2"], "closed"),
        ("G3", "goal", [], [], "none"),
        ("G5", "goal", ["O9"], ["O9"], "unknown"),
        ("M2", "milestone", [], [], "none"),
        ("M3", "milestone", ["G9"], [], "unknown"),
        ("M4", "milestone", ["G2", "O2"], ["O2"], "closed"),
        ("M5", "milestone", ["G3"], [], "none"),
    ]
    row = _retro(root)["product"]["uncited"][0]
    assert (row["name"], row["title"]) == ("", "Drafts sync (O2)")


def _none_change(root: Path, name: str, seeds: tuple[tuple[str, str | None], ...] = ()) -> None:
    """A change serving no outcome, built from `seeds` (id, theme): they are filed on main first,
    and its ship commit deletes them from the register, as ship does, so only the register at
    its base still holds them."""
    register = root / ".sdlc" / "work" / "inbox.md"
    register.parent.mkdir(parents=True, exist_ok=True)
    text = register.read_text(encoding="utf-8") if register.exists() else "# Inbox\n\n"
    filed = text
    for sid, theme in seeds:
        filed += f"## [{sid}] [idea] Seed {sid}\n\nWhy.\n\n" + (
            f"Theme: {theme}\n\n" if theme else ""
        )
    if seeds:
        register.write_text(filed, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "seeds")
        register.write_text(text, encoding="utf-8")
    intent = _serving(name, "none")
    if seeds:
        listed = ", ".join(sid for sid, _ in seeds)
        intent = intent.replace("idea:\n", f"idea: [{listed}]\n", 1)
    _close(root, name, intent=intent, based=True)


def test_none_changes_are_grouped_by_their_seeds_themes(tmp_path: Path) -> None:
    """092 R6: each `none` change under every distinct theme its seeds had at its base, once;
    with none of them themed, `(no theme)`. Rows by count, then theme."""
    root = _repo(tmp_path)
    _product(root)
    _none_change(root, "001-a", (("2026-10-01-1", "cleanup"),))
    _none_change(root, "002-b", (("2026-10-01-2", "cost"), ("2026-10-01-3", "cost")))
    _none_change(root, "003-c")
    _none_change(root, "004-d", (("2026-10-01-4", "cost"), ("2026-10-01-5", None)))
    _close(root, "005-e", intent=_serving("005-e", "[O1]"))
    assert "Theme:" not in (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
    product = _retro(root)["product"]
    assert product["none"] == ["001-a", "002-b", "003-c", "004-d"]
    assert product["none_themes"] == [
        {"theme": "cost", "changes": ["002-b", "004-d"], "recurring": False},
        {"theme": "(no theme)", "changes": ["003-c"], "recurring": False},
        {"theme": "cleanup", "changes": ["001-a"], "recurring": False},
    ]


@pytest.mark.parametrize(
    "themes, recurring",
    [(("cleanup", "cleanup"), False), (("cleanup",) * 3, True), ((None,) * 3, False)],
)
def test_a_theme_recurs_at_three_none_changes(tmp_path: Path, themes, recurring: bool) -> None:
    """092 R7: three `none` changes under one theme in the window; `(no theme)` never recurs."""
    root = _repo(tmp_path)
    _product(root)
    for n, theme in enumerate(themes, 1):
        _none_change(root, f"00{n}-c{n}", ((f"2026-10-0{n}-1", theme),))
    (row,) = _retro(root)["product"]["none_themes"]
    assert len(row["changes"]) == len(themes) and row["recurring"] is recurring


def test_a_change_carries_the_first_release_that_holds_it(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-a")
    assert _retro(root)["changes"][0]["release"] is None
    _git(root, "tag", "-a", "v1.0.0", "-m", "v1.0.0")
    _close(root, "002-b")
    _git(root, "tag", "-a", "v1.1.0", "-m", "v1.1.0")
    assert [c["release"] for c in _retro(root)["changes"]] == ["v1.0.0", "v1.1.0"]


def _release_of_by_contains(home: Path, cfg: dict, sha: str, rec: dict | None = None):
    """`retro._release_of()` as it read before 672, by `tag --contains`: the reference (R16)."""
    patterns = sdlc.release_tag_patterns(cfg)
    globs = list(dict.fromkeys(p["glob"] for p in patterns))
    tags = sdlc._git(home, "tag", "--contains", sha, "--list", *globs, "--sort=creatordate")
    mine = None
    units = sdlc.named_units(cfg)
    if units and rec is not None:
        paths = sdlc.change_paths(home, rec)
        mine = {u["name"] for u in units if sdlc.risk_paths(paths, u["paths"])}
    for tag in (tags or "").splitlines():
        unit = sdlc._tag_unit(patterns, tag)
        if unit is not False and (mine is None or unit in mine):
            return tag
    return None


UNIT_CONFIG = """\
[release]
tag = "{name}/v{version}"

[[release.unit]]
name = "reader"
paths = ["reader/"]

[[release.unit]]
name = "writer"
paths = ["writer/"]
"""


def _tagged_releases(root: Path, shape: str) -> None:
    """Two releases on the base branch's line and a change after the last tag; with `off-line`,
    a release tag on a branch the base never merged; with `units`, a tag per unit."""
    units = shape == "units"
    if units:
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text(UNIT_CONFIG, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "units")
    tag = (lambda u, v: f"{u}/v{v}") if units else (lambda u, v: f"v{v}")
    _close(root, "001-a", files=("reader/a.txt",), closed="2026-10-02")
    _git(root, "tag", "-a", tag("reader", "1.0.0"), "-m", "one", when="2026-10-03T12:00:00")
    _close(root, "002-b", files=("writer/b.txt",), closed="2026-10-04")
    _close(root, "003-c", files=("reader/c.txt",), closed="2026-10-05")
    if shape == "off-line":
        _git(root, "checkout", "-q", "-b", "side", "HEAD~2")
        (root / "side.txt").write_text("side\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "side", when="2026-10-05T13:00:00")
        _git(root, "tag", "v1.0.5")
        _git(root, "checkout", "-q", "main")
    _git(root, "tag", tag("writer", "1.1.0"), when="2026-10-06T12:00:00")
    if units:
        _git(root, "tag", "-a", tag("reader", "1.1.0"), "-m", "two", when="2026-10-06T13:00:00")
    _close(root, "004-d", files=("reader/d.txt",), closed="2026-10-07")


@pytest.mark.parametrize("shape", ["line", "off-line", "units"])
def test_a_release_is_placed_by_its_position_on_the_line(
    tmp_path: Path, monkeypatch, shape: str
) -> None:
    """672 R16: `_release_of()` gives, change by change, what `tag --contains` gave, and asks
    `tag --contains` only when a release tag is off the base branch's first-parent line."""
    root = _repo(tmp_path)
    _tagged_releases(root, shape)
    cfg = sdlc.load_config(root)[0]
    recs = sdlc.closed_changes(root, None, "main")
    expected = [(_release_of_by_contains(root, cfg, r["sha"], r),
                 _release_of_by_contains(root, cfg, r["sha"])) for r in recs]  # fmt: skip
    ran = _git_runs(monkeypatch)
    got = [(sdlc.retro._release_of(root, cfg, r["sha"], r),
            sdlc.retro._release_of(root, cfg, r["sha"])) for r in recs]  # fmt: skip
    assert got == expected
    assert expected[-1] == (None, None), "a change after the last tag"
    assert len({e for e in expected if e[0]}) >= 2, expected
    contains = [a for a in ran if "--contains" in a]
    assert bool(contains) == (shape == "off-line"), contains


# ---------------------------------------------------------------- evidence


def test_evidence_is_each_commands_output_and_never_a_raise(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr(sdlc.retro, "EVIDENCE_LIMIT", 10)
    monkeypatch.setattr(sdlc.retro, "EVIDENCE_TIMEOUT", 0.5)
    rows = sdlc.retro._evidence(
        tmp_path,
        [
            "echo 3 signups",
            "echo nope >&2; exit 3",
            "printf '%020d' 0",
            "sleep 5",
            "printf '\\377'",
        ],
    )
    ok, failed, long, slow, binary = rows
    assert (binary["exit"], binary["output"], binary["error"]) == (0, "�", None)
    assert (ok["exit"], ok["output"], ok["error"]) == (0, "3 signups\n", None)
    assert failed["exit"] == 3 and failed["error"] == "exited 3: nope"
    assert long["output"] == "0" * 10 and long["truncated"] is True
    assert slow["exit"] is None and "timed out after 0.5s" in slow["error"]


def test_retro_runs_evidence_only_with_a_product_doc(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _product(root, evidence=["echo 3 signups"])
    (root / ".sdlc" / "PRODUCT.md").unlink()
    assert _retro(root)["product"] is None
    _product(root)
    (row,) = _retro(root)["product"]["evidence"]
    assert row["output"] == "3 signups\n"


def test_nothing_but_retro_runs_evidence(tmp_path: Path, capsys, monkeypatch) -> None:
    root = _repo(tmp_path)
    _product(root, evidence=["touch ran-evidence"])
    monkeypatch.chdir(root)
    for command in ("vet", "status", "config", "readiness"):
        monkeypatch.setattr("sys.argv", ["sdlc.py", command])
        sdlc.main()
        assert not (root / "ran-evidence").exists(), f"{command} ran the evidence"
    capsys.readouterr()
    _retro(root)
    assert (root / "ran-evidence").exists()


# ---------------------------------------------------------------- test times (130)


def _junit(path: Path, seconds: list[float | None], skipped: int = 0) -> Path:
    """A JUnit XML report with a case per entry of `seconds` (None: no `time`), and `skipped`
    skipped ones, neutral ids."""
    rows = [
        f'<testcase classname="tests.test_drafts" name="test_{n}" file="tests/test_drafts.py"'
        + ("" if s is None else f' time="{s}"')
        + "/>"
        for n, s in enumerate(seconds)
    ]
    rows += [
        f'<testcase classname="tests.test_sync" name="test_skip_{n}" time="0.2">'
        "<skipped/></testcase>"
        for n in range(skipped)
    ]
    path.write_text(
        '<?xml version="1.0"?>\n<testsuites><testsuite name="t">\n'
        + "\n".join(rows)
        + "\n</testsuite></testsuites>\n",
        encoding="utf-8",
    )
    return path


def test_test_times_get_their_own_limits(tmp_path: Path, monkeypatch) -> None:
    """R3: a suite's report runs to megabytes and minutes; the evidence limits never cut it."""
    monkeypatch.setattr(sdlc.retro, "EVIDENCE_LIMIT", 10)
    monkeypatch.setattr(sdlc.retro, "EVIDENCE_TIMEOUT", 0.2)
    monkeypatch.setattr(sdlc.retro, "TIMES_LIMIT", 100_000)
    monkeypatch.setattr(sdlc.retro, "TIMES_TIMEOUT", 10)
    _junit(tmp_path / "junit.xml", [0.5, 0.25])
    times = sdlc.retro._times(tmp_path, ["sleep 0.5; cat junit.xml"])
    (row,) = times["commands"]
    assert (row["error"], row["truncated"], row["cases"]) == (None, False, 2), row
    assert times["state"] == "ok"
    (row,) = sdlc.retro._evidence(tmp_path, ["sleep 0.5; cat junit.xml"])
    assert "timed out after 0.2s" in row["error"], "evidence keeps its own limits"


def test_times_unset_failed_and_ok(tmp_path: Path) -> None:
    """R5: no commands is `unset`; no command giving a case is `failed`, each row saying why; one
    that gives cases is `ok`, a failing one beside it still listed."""
    assert sdlc.retro._times(tmp_path, []) == {"state": "unset", "commands": []}
    (tmp_path / "bad.xml").write_text("not xml", encoding="utf-8")
    _junit(tmp_path / "junit.xml", [2.0, 1.0, None], skipped=2)
    failed = sdlc.retro._times(tmp_path, ["exit 4", "cat bad.xml"])
    assert failed["state"] == "failed"
    assert [r["error"].split(":")[0] for r in failed["commands"]] == ["exited 4", "not JUnit XML"]
    ok = sdlc.retro._times(tmp_path, ["exit 4", "cat junit.xml"])
    assert ok["state"] == "ok"
    assert [r["cases"] for r in ok["commands"]] == [None, 5]
    assert (ok["tests"], ok["skipped"], ok["untimed"]) == (5, 2, 1)
    assert (ok["seconds"], ok["median"]) == (3.0, 1.5)
    assert ok["slowest"][0] == {
        "test": "tests.test_drafts::test_0", "file": "tests/test_drafts.py", "seconds": 2.0,
        "share": 0.667,
    }  # fmt: skip
    assert [r["test"] for r in ok["slowest"]] == ["tests.test_drafts::test_0",
                                                  "tests.test_drafts::test_1"]  # fmt: skip
    # 674 R5: every command's cases summed per file, the skipped ones by their classname.
    assert ok["files"] == [
        {"file": "tests/test_drafts.py", "cases": 3, "seconds": 3.0, "share": 1.0},
        {"file": "tests.test_sync", "cases": 2, "seconds": 0, "share": 0.0},
    ]


def test_a_truncated_report_is_a_failure_not_a_partial_read(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr(sdlc.retro, "TIMES_LIMIT", 200)
    _junit(tmp_path / "junit.xml", [1.0] * 20)
    times = sdlc.retro._times(tmp_path, ["cat junit.xml"])
    (row,) = times["commands"]
    assert times["state"] == "failed" and row["truncated"] is True and row["cases"] is None
    assert "truncated" in row["error"]


@pytest.mark.parametrize(
    ("slowest", "named"),
    [(4.0, True), (3.9, False), (0.9, False)],
)
def test_slow_needs_ten_times_the_median_and_a_second(tmp_path, slowest, named) -> None:
    """R5: `slow` is a slowest row at least `SLOW_OVER` times the median and `SLOW_LEAST` seconds;
    twenty cases at 0.4 s and 0.09 s set the median."""
    rest = [0.4] * 20 if slowest > 1 else [0.09] * 20
    _junit(tmp_path / "junit.xml", [slowest, *rest])
    times = sdlc.retro._times(tmp_path, ["cat junit.xml"])
    assert [r["seconds"] for r in times["slow"]] == ([slowest] if named else [])
    assert times["slowest"][0]["seconds"] == slowest


def test_the_tests_block_stays_small_however_large_the_suite(tmp_path: Path) -> None:
    """R6: 5,000 cases, and the block holds aggregates, at most `TOP` rows and no raw output."""
    root = _repo(tmp_path)
    _junit(root / "junit.xml", [round(0.001 * n, 3) for n in range(1, 5001)])
    _config(root, '[retro]\ntest_times = ["cat junit.xml"]\n')
    out = _retro(root)
    assert out["tests"]["times"]["tests"] == 5000
    assert "output" not in out["tests"]["times"]["commands"][0]
    assert len(out["tests"]["times"]["slowest"]) == sdlc.retro.indicators.TOP
    assert len(json.dumps(out["tests"])) < 8000


# A test's text that loads `src/drafts.py`, as the base branch holds it.
LOADS_DRAFTS = "# checks src/drafts.py\n"


def _drifting(root: Path, test: str = "tests/test_drafts.py") -> None:
    """A test closed beside its code, which it loads, then three changes that move the code
    without it."""
    _close(root, "001-reopen-drafts", files=("src/drafts.py",), texts={test: LOADS_DRAFTS})
    for n, slug in enumerate(("draft-titles", "draft-sync", "keep-one-draft"), 2):
        _close(root, f"00{n}-{slug}", files=("src/drafts.py",))


def test_drift_follows_the_hosts_test_paths(tmp_path: Path) -> None:
    """R8: kinds are told the host's way, from the lookback the architecture pass reads."""
    root = _repo(tmp_path)
    _drifting(root, "checks/drafts.sh")
    assert _retro(root)["tests"]["drifted"] == []
    _config(root, '[retro]\ntest_paths = ["checks/"]\n')
    assert _retro(root)["tests"]["drifted"] == [
        {"file": "checks/drafts.sh", "last_change": "001-reopen-drafts",
         "code": ["src/drafts.py"], "later": 3},
    ]  # fmt: skip


def test_drift_reads_the_test_at_the_base_branch(tmp_path: Path) -> None:
    """200: a test's code is what it loads on the base branch: edited beside code it doesn't
    load it never drifts with that code, a golden never drifts, and the working tree's copy of a
    test is never what's read."""
    root = _repo(tmp_path)
    _close(
        root, "001-reopen-drafts", files=("src/drafts.py", "src/big.py"),
        texts={"tests/test_drafts.py": "from src import drafts\n",
               "tests/fixtures/out.json": '{"loads": "src/drafts.py"}\n'},
    )  # fmt: skip
    for n, slug in enumerate(("big-one", "big-two", "big-three"), 2):
        _close(root, f"00{n}-{slug}", files=("src/big.py",))
    assert _retro(root)["tests"]["drifted"] == []
    for n, slug in enumerate(("draft-titles", "draft-sync", "keep-one-draft"), 5):
        _close(root, f"00{n}-{slug}", files=("src/drafts.py",))
    (root / "tests" / "test_drafts.py").write_text("nothing loaded\n", encoding="utf-8")
    drifted = _retro(root)["tests"]["drifted"]
    assert [(r["file"], r["code"], r["later"]) for r in drifted] == [
        ("tests/test_drafts.py", ["src/drafts.py"], 3)
    ]


def test_no_base_branch_means_no_drift(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _drifting(root)
    cfg = sdlc.load_config(root)[0]
    cfg["git"]["base"] = None
    assert sdlc.retro._tests(root, cfg, None)["drifted"] is None


def test_due_is_slow_or_drifted(tmp_path: Path) -> None:
    """R9: a pruning pass is due exactly when a test is slow or drifted."""
    root = _repo(tmp_path)
    _close(
        root, "001-reopen-drafts", files=("src/drafts.py",),
        texts={"tests/test_drafts.py": LOADS_DRAFTS},
    )  # fmt: skip
    assert _retro(root)["tests"]["due"] is False
    _junit(root / "junit.xml", [5.0, *[0.1] * 20])
    _config(root, '[retro]\ntest_times = ["cat junit.xml"]\n')
    tests = _retro(root)["tests"]
    assert (tests["due"], tests["drifted"], len(tests["times"]["slow"])) == (True, [], 1)
    _config(root, "")
    for n, slug in enumerate(("draft-titles", "draft-sync", "keep-one-draft"), 2):
        _close(root, f"00{n}-{slug}", files=("src/drafts.py",))
    tests = _retro(root)["tests"]
    assert (tests["due"], tests["times"]["state"], len(tests["drifted"])) == (True, "unset", 1)


def test_the_unmeasured_test_signals_are_listed(tmp_path: Path) -> None:
    signals = [u["signal"] for u in _retro(_repo(tmp_path))["unmeasured"]]
    assert "a test a newer one repeats" in signals
    assert "a test that passes for the wrong reason" in signals


def test_retro_with_test_times_writes_nothing(tmp_path: Path, capsys) -> None:
    """R10: the retrospective runs the host's report and leaves the tree as it found it."""
    root = _repo(tmp_path)
    _junit(root / "junit.xml", [5.0, *[0.1] * 20])
    _config(root, '[retro]\ntest_times = ["cat junit.xml"]\n')
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a report")
    _drifting(root)
    before = _state(root)
    assert sdlc.retro.cmd_retro(root) == 0
    tests = json.loads(capsys.readouterr().out)["tests"]
    assert tests["due"] and tests["times"]["state"] == "ok" and tests["drifted"]
    assert _state(root) == before


def test_retro_commit_refuses_a_changed_test_file(tmp_path: Path, capsys) -> None:
    """R10: a test edited beside the direction doc is a stray path, refused before anything."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", files=("tests/test_drafts.py", "src/drafts.py"))
    _direction(root)
    (root / "tests" / "test_drafts.py").write_text("pruned\n", encoding="utf-8")
    before = _state(root)
    assert sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24)) == 1
    refusals = json.loads(capsys.readouterr().out)["refusals"]
    assert any("also changed: tests/test_drafts.py" in r for r in refusals), refusals
    assert _state(root) == before


def test_reference_names_test_times_and_its_format() -> None:
    """R12: the sample, the commands `sdlc.py` runs, and *Retrospectives*' contract."""
    text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
    sample = text.split("[retro]\n")[1].split("\n[")[0]
    assert "test_times = [" in sample
    runs = " ".join(text.split("The commands `sdlc.py` runs itself")[1].split(")")[0].split())
    assert "`retro.test_times`" in runs
    retros = " ".join(text.split("## Retrospectives")[1].split("\n## ")[0].split())
    for needed in ("`retro.test_times`", "JUnit XML", "`<testcase>`", "600", "5,000,000",
                   "`tests`", "`drifted`", "`slow`", "`due`", "`/sdlc:survey`",
                   "`sdlc.py survey`"):  # fmt: skip
        assert needed in retros, needed
    assert "pruning pass" not in text
    heading = "### A survey of tests and structure: `/sdlc:survey`"
    assert heading in retros, "Retrospectives has no survey subsection"
    survey = retros.split(heading)[-1]
    for needed in ("`survey-report`", "`question`", "`preview`", "`cost`", "`unread`",
                   "`paid_by`", "runs no host command"):  # fmt: skip
        assert needed in survey, needed


def test_nothing_but_retro_runs_test_times(tmp_path: Path, capsys, monkeypatch) -> None:
    """R2: `vet`, `status`, `config`, `readiness`, `retro --report` and `survey` (676 R6) never
    run it."""
    root = _repo(tmp_path)
    _config(root, '[retro]\ntest_times = ["touch ran-times"]\n')
    monkeypatch.chdir(root)
    for argv in (["vet"], ["status"], ["config"], ["readiness"], ["retro", "--report"],
                 ["survey"]):  # fmt: skip
        monkeypatch.setattr("sys.argv", ["sdlc.py", *argv])
        sdlc.main()
        assert not (root / "ran-times").exists(), f"{argv} ran test_times"
    capsys.readouterr()
    _retro(root)
    assert (root / "ran-times").exists()


# ---------------------------------------------------------------- architecture


def _config(root: Path, text: str) -> None:
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")


def test_each_change_is_sized_by_kind(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", files=("src/a.py", "tests/test_a.py", "docs/a.md"))
    (rec,) = _retro(root)["changes"]
    assert rec["files"] == 4  # the intent too, as before
    assert (rec["added"] + rec["deleted"], rec["deleted"]) == (rec["lines"], 0)
    assert rec["by_kind"]["code"] == {"files": 1, "added": 1, "deleted": 0}
    assert rec["by_kind"]["tests"]["files"] == 1
    assert rec["by_kind"]["docs"]["files"] == 2


def test_the_hosts_paths_replace_the_conventions(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _config(root, '[retro]\ntest_paths = ["checks/"]\ndoc_paths = ["*.txt"]\n')
    _close(root, "001-reopen-drafts", files=("checks/a.sh", "tests/test_a.py", "notes.txt"))
    out = _retro(root)
    by_kind = out["changes"][0]["by_kind"]
    assert by_kind["tests"]["files"] == 1
    assert by_kind["docs"]["files"] == 1
    # tests/test_a.py, the intent (a .md, no longer docs) and the config the change commits
    assert by_kind["code"]["files"] == 3
    assert out["architecture"]["kinds"] == {"tests": ["checks/"], "docs": ["*.txt"]}


def test_a_non_ascii_hotspot_on_the_base_branch_is_not_gone(tmp_path) -> None:
    """F1: the hotspots' paths come from numstat, quoted by git's default; the path listing that
    says `gone` must quote the same way, or a file still there reads as deleted."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", files=("src/café.py",))
    _close(root, "002-draft-titles", files=("src/café.py",))
    hot = _retro(root)["architecture"]["hotspots"]["code"]
    assert hot[0]["changes"] == 2 and hot[0]["gone"] is False, hot[0]


def test_a_hosts_test_paths_decide_which_hotspot_list_a_path_is_in(tmp_path) -> None:
    """674 R3: the lists are keyed through `_kind(cfg)`, so a path under `retro.test_paths` that
    the conventions read as code is a test's hotspot, and in no other list."""
    root = _repo(tmp_path)
    _config(root, '[retro]\ntest_paths = ["checks/"]\n')
    for name in ("001-reopen-drafts", "002-draft-titles", "003-sync-drafts"):
        _close(root, name, files=("checks/a.sh", "src/a.py"))
    arch = _retro(root)["architecture"]
    where = [
        k for k, rows in arch["hotspots"].items() if any(r["file"] == "checks/a.sh" for r in rows)
    ]
    assert where == ["tests"], arch["hotspots"]
    assert [r["files"] for r in arch["co_change"]["mixed"]] == [["checks/a.sh", "src/a.py"]]
    assert set(arch["co_change"]) == {"code", "tests", "docs", "mixed"}


def test_hotspots_look_back_past_the_retrospective_while_size_stays_in_it(tmp_path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", files=("src/a.py",))
    _record(root)
    _close(root, "002-draft-titles", files=("src/a.py", "src/b.py"))
    arch = _retro(root)["architecture"]
    assert arch["lookback"] == {
        "changes": 2,
        "first": "001-reopen-drafts",
        "last": "002-draft-titles",
    }
    assert arch["hotspots"]["code"][0] == {
        "file": "src/a.py", "changes": 2, "lines_changed": 2, "lines": 2, "gone": False,
    }  # fmt: skip
    every = [h for rows in arch["hotspots"].values() for h in rows]
    assert not any(h["file"].startswith(".sdlc/work/") for h in every)
    assert arch["size"]["1"]["changes"] == 1


def test_growth_is_against_the_last_retrospective_and_null_without_one(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", files=("src/a.py",))
    arch = _retro(root)["architecture"]
    assert arch["totals"]["then"] is None
    assert all(r["growth"] is None for r in arch["largest"])
    _record(root)
    _close(root, "002-draft-titles", files=("src/a.py",))
    arch = _retro(root)["architecture"]
    (row,) = [r for r in arch["largest"] if r["file"] == "src/a.py"]
    assert (row["lines"], row["then"], row["growth"]) == (2, 1, 1)
    assert arch["totals"]["now"]["code"] == {"files": 1, "lines": 2}
    assert arch["totals"]["then"]["code"] == {"files": 1, "lines": 1}


def test_the_hosts_indicators_run_without_a_product_doc(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    assert _retro(root)["architecture"]["host"] == []
    _config(root, '[retro]\nindicators = ["echo 7 cycles"]\n')
    (row,) = _retro(root)["architecture"]["host"]
    assert (row["output"], row["error"]) == ("7 cycles\n", None)
    assert _retro(root)["product"] is None


ROWS = (
    '{"name": "src/drafts.py::save", "value": 5, "unit": "commits", "band": "high"}\n'
    '{"name": "src/drafts.py::save", "value": 40, "unit": "lines"}\n'
    '{"name": "cycles", "value": 2}\n'
    '{"name": "new one", "value": 1}\n'
)


def _rows_indicator(root: Path, text: str = ROWS) -> None:
    """An indicator that prints `text`, from a file the tree leaves untracked."""
    (root / "rows.jsonl").write_text(text, encoding="utf-8", newline="\n")
    _config(root, '[retro]\nindicators = ["cat rows.jsonl"]\n')


def test_indicator_rows_reach_the_architecture_block(tmp_path: Path) -> None:
    """177 R3: rows read, in the command's order, `output` null so the blob holds one copy."""
    root = _repo(tmp_path)
    _rows_indicator(root)
    (row,) = _retro(root)["architecture"]["host"]
    assert (row["output"], row["not_rows"], row["error"], row["exit"]) == (None, None, None, 0)
    assert [(r["name"], r["unit"], r["value"]) for r in row["rows"]] == [
        ("src/drafts.py::save", "commits", 5),
        ("src/drafts.py::save", "lines", 40),
        ("cycles", "", 2),
        ("new one", "", 1),
    ]
    assert row["rows"][0]["extra"] == {"band": "high"}
    assert all(r["last"] is None and r["change"] is None for r in row["rows"])


def test_a_failed_or_cut_indicator_passes_through_with_its_reason(tmp_path: Path) -> None:
    """177 R2: plain text, a non-zero exit, a timeout and a cut output keep `output`, `exit`,
    `error` and `truncated` as before, with `rows: null` and why."""
    root = _repo(tmp_path)
    _config(root, '[retro]\nindicators = ["echo 7 cycles", "echo oops >&2; exit 3"]\n')
    plain, failed = _retro(root)["architecture"]["host"]
    assert (plain["rows"], plain["not_rows"], plain["output"]) == (
        None, "line 1 isn't a JSON object", "7 cycles\n"
    )  # fmt: skip
    assert (failed["rows"], failed["not_rows"], failed["exit"]) == (None, "failed: exited 3", 3)
    assert failed["error"] == "exited 3: oops"
    ran = sdlc.retro._evidence(root, ['echo \'{"name": "a", "value": 1}\''], limit=5)
    (cut,) = sdlc.retro._indicator_rows(root, None, ran)
    assert (cut["rows"], cut["truncated"], cut["output"]) == (None, True, '{"nam')
    assert cut["not_rows"] == "truncated at 5 characters"
    ran = sdlc.retro._evidence(root, ["sleep 5"], timeout=0.1)
    (slow,) = sdlc.retro._indicator_rows(root, None, ran)
    assert (slow["rows"], slow["not_rows"]) == (None, "timed out")


def test_an_indicator_that_cannot_start_is_a_failure_not_rows(tmp_path: Path, monkeypatch) -> None:
    """Nit 2026-11-19-40, 177 R2: a command the shell can't start (an OSError, as with no `sh`)
    has no exit, and is `failed: could not start`, never a timeout and never rows."""
    root = _repo(tmp_path)
    monkeypatch.setattr(sdlc, "_sh", lambda command: [str(tmp_path / "no-such-shell"), command])
    ran = sdlc.retro._evidence(root, ['echo \'{"name": "a", "value": 1}\''])
    (row,) = sdlc.retro._indicator_rows(root, None, ran)
    assert row["exit"] is None and "no-such-shell" in row["error"], row
    assert (row["rows"], row["not_rows"]) == (None, "failed: could not start")


def _retro_report_at(root: Path, day: str, report: str) -> None:
    """A `Retrospective` commit holding `report` as that day's report."""
    path = root / ".sdlc" / "retros" / f"{day}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(report, encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"Retrospective {day}")


LAST = """\
## Indicators

`cat rows.jsonl`

| Indicator | Unit | Value | Last retrospective | Change |
|---|---|---|---|---|
| src/drafts.py::save | commits | 7 | — | — |
| src/drafts.py::save | lines | 40 | — | — |
| cycles | — | 1 | — | — |
| cycles | — | 4 | — | — |
"""


def test_an_indicator_is_compared_with_the_last_retrospectives_report(tmp_path: Path) -> None:
    """177 R4: `last` from the newest `Retrospective` commit's report alone, null (never 0) where
    there is none, no such row, or the row twice; `change` is `value − last`."""
    root = _repo(tmp_path)
    # An older retrospective, and a report in the tree, are neither of them the last report.
    _retro_report_at(root, "2026-10-01", LAST.replace("| 7 |", "| 1 |").replace("| 40 |", "| 9 |"))
    _retro_report_at(root, "2026-10-10", LAST)
    in_tree = root / ".sdlc" / "retros" / "2026-10-10.md"
    in_tree.write_text(LAST.replace("| 7 |", "| 99 |"), encoding="utf-8", newline="\n")
    _rows_indicator(root)
    (row,) = _retro(root)["architecture"]["host"]
    got = {(r["name"], r["unit"]): (r["last"], r["change"]) for r in row["rows"]}
    assert got == {
        ("src/drafts.py::save", "commits"): (7, -2),
        ("src/drafts.py::save", "lines"): (40, 0),
        ("cycles", ""): (None, None),
        ("new one", ""): (None, None),
    }
    # A retrospective whose commit holds no report gives no comparison.
    _record(root, "2026-10-20")
    (row,) = _retro(root)["architecture"]["host"]
    assert all(r["last"] is None and r["change"] is None for r in row["rows"])


def _indicators_section(text: str) -> str:
    return text.split("## Indicators\n", 1)[1].split("\n## ", 1)[0]


def test_the_report_renders_indicator_rows_as_a_table(tmp_path: Path) -> None:
    """177 R5: each command in config order, by name; rows as a table against the last report,
    anything else as one sentence. No raw output or stderr reaches the report."""
    root = _repo(tmp_path)
    _retro_report_at(root, "2026-10-10", LAST)
    (root / "rows.jsonl").write_text(
        ROWS + '{"name": "a | b", "value": 0.5, "unit": "x"}\n', encoding="utf-8", newline="\n"
    )
    (root / "plain.txt").write_text("secret-output\n", encoding="utf-8", newline="\n")
    (root / "fail.sh").write_text(
        "cat plain.txt; echo secret-stderr >&2; exit 3\n", encoding="utf-8", newline="\n"
    )
    _config(root, '[retro]\nindicators = ["cat rows.jsonl", "cat plain.txt", "sh fail.sh"]\n')
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    section = _indicators_section(text)
    assert "{{indicators}}" not in text
    assert section.index("`cat rows.jsonl`") < section.index("`cat plain.txt`")
    assert "| Indicator | Unit | Value | Last retrospective | Change |" in section
    assert "| src/drafts.py::save | commits | 5 | 7 | −2 |" in section
    assert "| src/drafts.py::save | lines | 40 | 40 | 0 |" in section
    assert "| cycles | — | 2 | — | — |" in section
    assert "| a \\| b | x | 0.5 | — | — |" in section
    assert "output isn't indicator rows (line 1 isn't a JSON object), so it is in" in section
    assert "failed: exited 3" in section
    assert "secret-output" not in text and "secret-stderr" not in text and "band" not in section
    ran = sdlc.retro._evidence(root, ["sleep 5"], timeout=0.1)
    host = sdlc.retro._indicator_rows(root, None, ran)
    assert "timed out" in sdlc.retro._indicators_text(host)


def test_the_report_says_no_indicators_set(tmp_path: Path) -> None:
    """177 R6."""
    root = _repo(tmp_path)
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    assert _indicators_section(text).strip() == (
        "No indicators set: name commands in retro.indicators (.sdlc/config.toml) to see them here."
    )


def test_indicator_rows_round_trip_through_the_report() -> None:
    """177 R8: what the table shows is what the next retrospective reads back."""
    rows = [
        {"name": "a | b", "unit": "", "value": 2.0},
        {"name": "back\\slash|", "unit": "u|v", "value": 0.1},
        {"name": "neg", "unit": "lines", "value": -3},
        {"name": "big", "unit": "", "value": 12345.678},
    ]
    host = [{"command": "x", "error": None, "exit": 0, "not_rows": None,
             "rows": [{**r, "last": 1, "change": round(r["value"] - 1, 3), "extra": {}}
                      for r in rows]}]  # fmt: skip
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    text = sdlc.retro.render_report(template, {"process": _views([])}, indicators=host)
    assert sdlc.retro.indicators.report_rows(text) == {
        (r["name"], r["unit"]): r["value"] for r in rows
    }


def test_the_architecture_block_stays_small_however_large_the_repo(tmp_path: Path) -> None:
    """The architecture block reads only the last `ARCH_LOOKBACK` changes and stays under 8,000
    characters of JSON over 200 files and one change more than that. It reads the block alone
    (`_architecture()`), not the whole `retro()`, whose other sections it doesn't assert (339)."""
    root = _repo(tmp_path)
    for n in range(200):
        path = root / "src" / f"m{n:03d}.py"
        path.parent.mkdir(exist_ok=True)
        path.write_text("x\n" * (n + 1), encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "many files")
    for n in range(sdlc.retro.ARCH_LOOKBACK + 1):
        files = tuple(f"src/m{(n * 5 + k) % 200:03d}.py" for k in range(5))
        _close(root, f"{n + 1:03d}-change-{n}", files=files)
    cfg = sdlc.load_config(root)[0]
    arch = sdlc.retro._architecture(root, cfg, None, [], sdlc.retro._kind(cfg))
    assert arch["lookback"]["changes"] == sdlc.retro.ARCH_LOOKBACK
    assert len(json.dumps(arch)) < 8000


def test_no_base_branch_means_no_architecture(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    cfg = sdlc.load_config(root)[0]
    cfg["git"]["base"] = None
    assert sdlc.retro._architecture(root, cfg, None, [], sdlc.retro._kind(cfg)) is None


# ---------------------------------------------------------------- retro-commit and outcomes


def test_retro_commit_takes_the_product_doc_too(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    _product(root)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "product doc")
    _direction(root)
    text = PRODUCT.replace(
        "- O1. **Unaided setup.** A new user finishes setup unaided", "- ~~O1. Setup~~ Done: 001"
    )
    (root / ".sdlc" / "PRODUCT.md").write_text(text, encoding="utf-8")
    code = sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24))
    assert code == 0, capsys.readouterr().out
    assert sorted(_git(root, "show", "--name-only", "--format=", "HEAD").splitlines()) == [
        ".sdlc/DIRECTION.md", ".sdlc/PRODUCT.md", ".sdlc/retros/2026-10-24.md",
        ".sdlc/work/inbox.md",
    ]  # fmt: skip


def test_retro_commit_refuses_a_product_doc_that_drops_an_open_outcome(tmp_path, capsys) -> None:
    root = _repo(tmp_path)
    _product(root)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "product doc")
    _product(
        root, PRODUCT.replace("- O1. **Unaided setup.** A new user finishes setup unaided\n", "")
    )
    before = _git(root, "rev-parse", "HEAD")
    assert sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24)) == 1
    refusals = json.loads(capsys.readouterr().out)["refusals"]
    assert any("O1 was open and the new product doc drops it" in r for r in refusals), refusals
    assert _git(root, "rev-parse", "HEAD") == before


def test_retro_compares_tool_prompts_only_where_close_recorded_them(tmp_path: Path) -> None:
    """A `Close` commit from before prompts were named carries `permission=`, which counted
    questions and plan approvals: it is unrecorded for prompts, never zero, and never summed in."""
    root = _repo(tmp_path)
    _measured(root, "001-keep-one-draft", 10, 6)  # old: permission=1, no prompts=
    _close(root, "002-draft-titles", tier=2)
    close = _git(root, "log", "-1", "--format=%B")
    _git(root, "commit", "-q", "--amend", "-m", close + "\n\n" + "\n".join([
        "Sdlc-Mode: manual",
        "Sdlc-Coverage: transcripts=1 stages=design,ship",
        "Sdlc-Totals: elapsed=60 agent=20 response=5 away=0 blocked=0 stops=6 required=5 "
        "target=6 allowance=1 prompts=3 prompt_modes=default ship_runs=1 reenter=0 in=1 "
        "cache_read=100 out=10",
        "Sdlc-Prompt: Bash:git:push asked=2 rejected=1",
        "Sdlc-Prompt: Edit asked=1 rejected=0",
    ]))  # fmt: skip
    m = _retro(root)["metrics"]
    assert m["groups"]["tier 2, manual"]["median"]["prompts"] == 3, "the old commit isn't 0"
    assert m["prompts"] == {
        "recorded": 1,
        "names": {
            "Bash:git:push": {"asked": 2, "rejected": 1, "changes": 1},
            "Edit": {"asked": 1, "rejected": 0, "changes": 1},
        },
        "modes": {"default": 1},
    }


def test_retro_reads_extra_stop_kinds_only_where_close_classified_them(tmp_path: Path) -> None:
    """An older `Close` commit counted harness entries and other commands as `extra`, with no
    kinds: it is unrecorded here, never none. A newer one's `Sdlc-Extra` lines add up by kind."""
    root = _repo(tmp_path)
    _measured(root, "001-keep-one-draft", 10, 6)  # old: no harness= on Sdlc-Totals
    _close(root, "002-draft-titles", tier=2)
    close = _git(root, "log", "-1", "--format=%B")
    _git(root, "commit", "-q", "--amend", "-m", close + "\n\n" + "\n".join([
        "Sdlc-Mode: manual",
        "Sdlc-Coverage: transcripts=1 stages=design,ship",
        "Sdlc-Totals: elapsed=60 agent=20 response=5 away=0 blocked=0 stops=8 required=5 "
        "target=6 allowance=1 prompts=0 prompt_modes=auto harness=3 command=1 ship_runs=1 "
        "reenter=0 in=1 cache_read=100 out=10",
        "Sdlc-Extra: design after_gate=1 revise=0 asked=1 unprompted=0 interrupt=0 harness=1 "
        "command=1",
        "Sdlc-Extra: ship after_gate=0 revise=1 asked=0 unprompted=0 interrupt=0 harness=2 "
        "command=0",
    ]))  # fmt: skip
    extra = _retro(root)["metrics"]["extra"]
    assert (extra["recorded"], extra["harness"], extra["command"]) == (1, 3, 1)
    assert extra["kinds"] == {
        "after_gate": {"count": 1, "changes": 1},
        "revise": {"count": 1, "changes": 1},
        "asked": {"count": 1, "changes": 1},
        "unprompted": {"count": 0, "changes": 0},
        "interrupt": {"count": 0, "changes": 0},
        "fix": {"count": 0, "changes": 0},  # the lines predate `fix`: read as 0
    }


def _classified(root: Path, name: str, design: int, ship: int, named: tuple = ()) -> None:
    """A change whose `Close` commit classified its extra stops, with `design` and `ship`
    `after_gate` stops and the `Sdlc-AfterGate` lines in `named`."""
    _close(root, name, tier=2)
    close = _git(root, "log", "-1", "--format=%B")
    _git(root, "commit", "-q", "--amend", "-m", close + "\n\n" + "\n".join([
        "Sdlc-Mode: manual",
        "Sdlc-Totals: elapsed=60 agent=20 response=5 away=0 blocked=0 stops=8 required=5 "
        "target=6 allowance=1 prompts=0 prompt_modes=auto harness=0 command=0",
        f"Sdlc-Extra: design after_gate={design} revise=0 asked=0 unprompted=0 interrupt=0 fix=0 "
        "harness=0 command=0",
        f"Sdlc-Extra: ship after_gate={ship} revise=0 asked=0 unprompted=0 interrupt=0 fix=0 "
        "harness=0 command=0",
        *named,
    ]))  # fmt: skip


def test_retro_names_the_skill_an_after_gate_stop_followed(tmp_path: Path) -> None:
    """169 R12: each skill's after-gate stops add up from the `Sdlc-AfterGate` lines; a commit
    closed before them keeps its stops in the kinds, unnamed, never under a skill."""
    root = _repo(tmp_path)
    _classified(root, "001-keep-one-draft", 1, 2)  # before the lines
    _classified(
        root,
        "002-draft-titles",
        1,
        1,
        ("Sdlc-AfterGate: sdlc:ship stops=1", "Sdlc-AfterGate: sdlc:spec stops=1"),
    )
    _classified(root, "003-draft-dates", 0, 3, ("Sdlc-AfterGate: sdlc:ship stops=3",))
    extra = _retro(root)["metrics"]["extra"]
    assert extra["kinds"]["after_gate"] == {"count": 8, "changes": 3}
    assert extra["after_gate_by"] == {
        "sdlc:ship": {"count": 4, "changes": 2}, "sdlc:spec": {"count": 1, "changes": 1},
    }  # fmt: skip
    assert extra["after_gate_unnamed"] == 3


# ---------------------------------------------------------------- the process views and report

TOTALS = "Sdlc-Totals: elapsed={elapsed} agent={agent} response=10 away=0 blocked=0 stops=3"


def _rec(name: str, tier: int, closed: str, at: str | None, elapsed: int | None) -> dict:
    """A closed change's record as `closed_changes` gives it, measured when `elapsed` is set."""
    totals = {"elapsed": elapsed, "agent": (elapsed or 0) // 2, "response": 10, "away": 5,
              "blocked": 0}  # fmt: skip
    return {
        "name": name, "tier": tier, "close_date": closed, "days_open": 0,
        "close_at": f"{closed}T{at}:00+00:00" if at else "",
        "metrics": {"totals": totals} if elapsed is not None else None,
    }  # fmt: skip


BUGS = {
    "reported": {"high": 1}, "fixed": {"high": 1}, "days_to_fix": {"median": 2},
    "rate": {"window": {"rate": 0.25}, "previous": {"rate": 0.0}, "trend": "up"},
}  # fmt: skip


def _views(changes: list[dict]) -> dict:
    rework = [{"change": "003-c", "reworks": "001-a", "via": ["reworks"], "days": 1}]
    since = {"sha": "x", "date": "2026-10-01"}
    return sdlc.retro.process_views(changes, [], rework, [{}, {}], BUGS, since, date(2026, 10, 24))


def test_the_process_views_count_cycle_throughput_time_and_load() -> None:
    """R1: a and b overlap each other, c runs alone, and d, a week on, is unmeasured."""
    out = _views([
        _rec("001-a", 1, "2026-10-05", "12:00", 120),   # 10:00 to 12:00
        _rec("002-b", 2, "2026-10-05", "11:00", 60),    # 10:00 to 11:00
        _rec("003-c", 2, "2026-10-07", "12:00", 30),
        _rec("004-d", 1, "2026-10-13", None, None),
    ])  # fmt: skip
    assert out["window"] == {
        "since": "2026-10-01", "today": "2026-10-24", "closed": 4, "tiers": {"1": 2, "2": 2},
        "dropped": 0, "measured": 3, "unmeasured": 1, "factory": 0, "mode_unknown": 4,
    }  # fmt: skip
    assert [{k: r[k] for k in ("week", "tiers", "total")} for r in out["throughput"]] == [
        {"week": "2026-10-05", "tiers": {"1": 1, "2": 2}, "total": 3},
        {"week": "2026-10-12", "tiers": {"1": 1}, "total": 1},
    ]
    assert out["cycle"]["1"] == {"n": 1, "elapsed": 120, "max": 120, "agent": 60, "days_open": 0}
    assert out["cycle"]["2"]["n"] == 2 and out["cycle"]["2"]["elapsed"] == 45
    assert out["time"]["sums"] == {"agent": 105, "response": 30, "away": 15, "blocked": 0}
    assert out["time"]["agent_share"] == 0.7
    assert out["wip"] == {"spans": 3, "median": 2, "max": 2}
    assert {k: r["n"] for k, r in out["capacity"].items()} == {"1": 1, "2": 2, "3+": 0}
    assert out["capacity"]["2"]["elapsed"] == 90
    assert out["rework"] == {"links": 1, "reworked": 1, "per_change": 0.25, "questions": 2}
    assert out["escapes"] == {"reported": 1, "fixed": 1, "days_to_fix": 2, "rate": 0.25,
                              "previous": 0.0, "trend": "up", "older": 0, "escapes": 0,
                              "by_close": None,
                              "coverage": {"measured": 4, "of": 4, "greyed": False},
                              "missing_because": {}}  # fmt: skip


def test_with_nothing_measured_the_timed_views_say_so_never_zero() -> None:
    """R2: unmeasured changes are counted where they can be, never as zeros where they can't."""
    out = _views([_rec("001-a", 1, "2026-10-05", None, None)])
    assert out["window"]["measured"] == 0 and out["throughput"][0]["total"] == 1
    assert [out[k] for k in ("cycle", "time", "wip", "capacity")] == [None] * 4
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    text = sdlc.retro.render_report(template, {"process": out})
    assert text.count("Not measured: none of the 1 changes closed has its numbers.") == 3
    assert "0m" not in text


def test_no_figure_folds_speed_and_stability_into_one() -> None:
    """R3: no velocity, no score, in the template or what it renders."""
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    text = sdlc.retro.render_report(
        template, {"process": _views([_rec("001-a", 1, "2026-10-05", "12:00", 60)])}
    )
    # 184: the `Scorecard` heading holds the letters, never the word.
    for word in (r"\bvelocity\b", r"\bscores?\b"):
        assert not re.search(word, template.lower()) and not re.search(word, text.lower())
    assert "{{" not in text


def test_retro_and_its_report_show_the_same_figures(tmp_path: Path, capsys) -> None:
    """R1, R5: `retro`'s `process` and `--report` come from one function over one window, and the
    report runs none of the host's commands but `retro.indicators` (177 R7)."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", tier=2, trailers=(TOTALS.format(elapsed=76, agent=40),))
    _close(root, "002-draft-sync", closed="2026-10-03")
    out = _retro(root)
    assert out["report"] == ".sdlc/retros/2026-10-24.md"
    assert out["changes"][0]["close_at"].startswith("2026-10-02T12:00:00")
    cycle = out["process"]["cycle"]["2"]
    assert (cycle["elapsed"], cycle["agent"]) == (76, 40)
    assert out["process"]["window"]["unmeasured"] == 1
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text(
        '[retro]\nevidence = ["touch ran-evidence"]\nindicators = ["touch ran-indicator"]\n'
        'test_times = ["touch ran-times"]\n', "utf-8"
    )  # fmt: skip
    assert sdlc.retro.retro(root, sdlc.load_config(root)[0])["architecture"]["host"], "it would run"
    # `retro` runs the evidence only with a product doc; the other two run either way.
    assert (root / "ran-indicator").exists() and (root / "ran-times").exists()
    for name in ("ran-evidence", "ran-indicator", "ran-times"):
        (root / name).unlink(missing_ok=True)
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    # 177 R7: the report runs `retro.indicators`, and none of the host's other commands.
    assert not (root / "ran-evidence").exists() and not (root / "ran-times").exists()
    assert (root / "ran-indicator").exists(), "the report runs the indicators"
    (root / "ran-indicator").unlink()
    assert "| 2 | 1 | 1h 16m | 1h 16m | 40m | 1 |" in text
    assert "1 of them were measured" in text and "1 weren't" in text
    # 168 R10: the Value band's figures, from the same function as the JSON's.
    mix, ttu = out["work_mix"], out["time_to_users"]
    assert f"debt {mix['classes']['debt']} (100%), of {mix['n']} classed changes" in text
    assert f"{ttu['why']['unreleased']} not yet released" in text
    assert f"{ttu['releases']} releases in the window" in text
    # Nit 2026-11-19-17: follow-through too, which has nothing to follow here on either side.
    assert out["follow_through"]["since"] is None and out["follow_through"]["n"] == 0
    assert "Follow-through: no earlier retrospective to follow through on." in text
    assert sdlc.retro.cmd_retro(root, report=True) == 0
    assert capsys.readouterr().out.startswith("# Retrospective report\n")
    assert not (root / "ran-evidence").exists() and not (root / "ran-times").exists()


# ---------------------------------------------------------------- spend (118)

SPENT = (
    "Sdlc-Mode: manual",
    "Sdlc-Totals: elapsed=10 out=500 words=12 tools=7",
    "Sdlc-Stage: build words=9 out=400",
    "Sdlc-Stage: ship words=3 out=100",
    "Sdlc-Tool: Read calls=5 errors=0 build=5",
    "Sdlc-Tool: Bash:make calls=2 errors=1 build=1 ship=1",
)


def _spent(root: Path) -> None:
    _close(root, "001-reopen-drafts", trailers=SPENT, texts={
        "src/a.py": "# why\nx = 1\n# and why\ny = 2\n",
        "tests/test_a.py": "# a test's comment is not the code's\n",
        "docs/a.md": "# a heading\n",
    })  # fmt: skip
    _close(root, "002-draft-titles", closed="2026-10-03", texts={"src/b.py": "z = 3\n"},
           trailers=("Sdlc-Coverage: none: metrics.transcripts is off",
                     "Sdlc-Totals: elapsed=10"))  # fmt: skip
    _close(root, "003-keep-one-draft", closed="2026-10-04", texts={"src/c.ts": "// c\n"})


def test_spend_lists_each_change_and_says_what_is_unrecorded(tmp_path: Path, capsys) -> None:
    """R5, R8: each change's code and comment lines from its diff, its tokens, words and calls
    from its `Close` commit; one without `tools=` and `words=` is `recorded: false`, says why, and
    is in no token or call figure. Its rows print only with `--metrics`."""
    root = _repo(tmp_path)
    _spent(root)
    spend = _retro(root)["spend"]
    first, second, third = spend["changes"]
    assert first == {
        "change": "001-reopen-drafts", "tier": 1, "code_added": 4, "comment_lines": 2,
        "comment_base": 4, "out": 500, "words": {"build": 9, "ship": 3}, "tools": 7, "errors": 1,
        "by_tool": {"Read": {"calls": 5, "errors": 0}, "Bash:make": {"calls": 2, "errors": 1}},
        "recorded": True, "why": None,
    }  # fmt: skip
    assert (second["recorded"], second["tools"], second["words"]) == (False, None, None)
    assert second["why"] == "metrics.transcripts is off"
    assert (third["comment_lines"], third["why"]) == (1, "not measured at close")
    assert (spend["recorded"], spend["unrecorded"]) == (1, 2)
    assert spend["why"] == {"metrics.transcripts is off": 1, "not measured at close": 1}
    assert spend["tools"]["most_called"][0] == {
        "name": "Read", "calls": 5, "errors": 0, "error_share": 0.0, "changes": 1,
    }  # fmt: skip
    assert spend["tiers"]["1"]["changes"] == 3
    assert sdlc.retro.cmd_retro(root) == 0
    lean = json.loads(capsys.readouterr().out)["spend"]
    assert "changes" not in lean and lean["recorded"] == 1
    assert sdlc.retro.cmd_retro(root, metrics=True) == 0
    assert len(json.loads(capsys.readouterr().out)["spend"]["changes"]) == 3


def test_the_report_renders_spend(tmp_path: Path) -> None:
    """R9: `## Spend` in the report: what was left out and why, outliers, the top tools."""
    root = _repo(tmp_path)
    _spent(root)
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    assert "## Spend" in text and "{{spend}}" not in text
    assert "1 of the 3 changes closed recorded" in text
    assert "metrics.transcripts is off: 1" in text
    assert "| Read | 5 | 0 | 0 | 1 |" in text
    assert "No change is over twice its tier's median" in text
    # A host's override without it is reported as breaking, the section and its placeholder
    # (184 R11: `## Spend` now follows `## Indicators`).
    old = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8").split("## Spend")[0]
    assert sdlc._template_misses("retro.md", old) == [
        "the `## Spend` heading",
        "the `{{spend}}` placeholder",
    ]
    # 177 R9: one cut before the indicators misses their section, and what follows it.
    old = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8").split("## Indicators")[0]
    assert sdlc._template_misses("retro.md", old) == [
        "the `## Spend` heading",
        "the `## Indicators` heading",
        "the `{{spend}}` placeholder",
        "the `{{indicators}}` placeholder",
    ]


def _section(n: int, rank: str, disposition: str, by: str | None = None) -> str:
    reason = "Reason: said so\n" if disposition in ("wrong", "minor") else ""
    return (
        f"\n## F{n}. [{rank}] [correctness] Finding {n}\n\nEvidence: src/a.py:{n}\nClass: c\n"
        f"Disposition: {disposition}\n{reason}" + (f"By: {by}\n" if by else "")
    )


def _caught(n: int, rank: str, where: str, disposition: str, by: str | None = "code") -> str:
    """A findings.md section whose `Class:` names the round that raised it, `where`."""
    reason = "Reason: said so\n" if disposition in ("wrong", "minor") else ""
    return (
        f"\n## F{n}. [{rank}] [correctness] Finding {n}\n\nEvidence: src/a.py:{n}\n"
        f"Class: {by or 'ship'} review, {where}\nDisposition: {disposition}\n{reason}"
        + (f"By: {by}\n" if by else "")
    )


def test_retro_counts_a_landing_catch_once_per_change(tmp_path: Path) -> None:
    """136 R8: of the window's changes a factory role reviewed, those whose landing kept an
    important finding, fixed or recorded, each counted once however many it kept; a build round's
    finding, a landing nit and one answered wrong never count, nor a change no agent reviewed."""
    root = _repo(tmp_path)
    head = "# Findings\n\n> Note.\n"
    texts = {
        "001-hand": head + _caught(1, "important", "landing round 1", "fixed", None),
        "002-twice": head + _caught(1, "important", "landing round 1", "fixed")
        + _caught(2, "important", "landing round 2", "recorded", "behaviour"),
        "003-built": head + _caught(1, "important", "round 1", "fixed")
        + _caught(2, "nit", "landing round 1", "recorded"),
        "004-wrong": head + _caught(1, "important", "landing round 1", "wrong", "ui"),
    }  # fmt: skip
    for name, text in texts.items():
        # 170 R10: the catches are counted only in a window holding a factory change.
        mode = ("Sdlc-Mode: manual",) if name == "001-hand" else ("Sdlc-Mode: factory",)
        _close(root, name, texts={f".sdlc/work/{name}/findings.md": text}, trailers=mode)
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))
    assert out["bugs"]["landing_catches"] == {"caught": 1, "reviewed": 3}
    report = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 25))
    assert "Landing catches: 1 of 3 factory-reviewed changes" in report, report


def test_review_sources_split_ship_from_the_agents(tmp_path: Path) -> None:
    """114 R12: each change's findings.md counted by who raised each finding, ship's own apart from
    the fresh reviewer's and each factory role's, with how many changes each reviewed; a change
    with no file is unknown, never a review that found nothing."""
    root = _repo(tmp_path)
    hand = "# Findings\n\n> Note.\n" + _section(1, "important", "fixed") + _section(
        2, "nit", "recorded") + _section(3, "important", "wrong", "fresh") + _section(
        4, "important", "fixed", "ship-security")  # fmt: skip
    built = "# Findings\n\n> Note.\n" + "".join([
        _section(1, "important", "fixed", "code"), _section(2, "important", "wrong", "security"),
        _section(3, "pre-existing", "recorded", "test"), _section(4, "nit", "minor", "test"),
    ])  # fmt: skip
    _close(root, "001-hand", texts={".sdlc/work/001-hand/findings.md": hand})
    _close(root, "002-built", texts={".sdlc/work/002-built/findings.md": built})
    _close(root, "003-old")
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]
    row = lambda c, i, n, p, w: {"changes": c, "important": i, "nit": n, "preexisting": p,  # noqa: E731
                                 "wrong": w}  # fmt: skip
    assert out["review_sources"] == {
        "ship": row(1, 1, 1, 0, 0), "fresh": row(1, 1, 0, 0, 1),
        "ship-security": row(1, 1, 0, 0, 0), "code": row(1, 1, 0, 0, 0),
        "security": row(1, 1, 0, 0, 1), "test": row(1, 0, 1, 1, 0),
    }  # fmt: skip
    assert list(out["review_sources"]) == [
        "ship",
        "fresh",
        "ship-security",
        "code",
        "security",
        "test",
    ], "ship's passes before the factory's roles"
    assert out["review_unknown"] == 1
    assert [(i["change"], i["id"], i["by"]) for i in out["important"]] == [
        ("001-hand", "F1", None), ("001-hand", "F3", "fresh"), ("001-hand", "F4", "ship-security"),
        ("002-built", "F1", "code"), ("002-built", "F2", "security"),
    ]  # fmt: skip
    report = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 25))
    for source in ("ship", "fresh", "code", "security", "test"):
        assert re.search(rf"^\| {source} \| 1 \|", report, re.M), report


# ---------------------------------------------------------------- how factory agents worked (146)

AGENT_COUNTS = "edits={} shell_edits={} bg={} tool_errors=0 test_runs=4 broke={}"


def _agent_closed(root: Path, name: str, closed: str, *roles: str) -> None:
    """A factory change closed with the given `Sdlc-Role` lines."""
    _close(root, name, tier=2, closed=closed, trailers=(
        "Sdlc-Mode: factory",
        "Sdlc-Coverage: transcripts=2 stages=build,ship",
        "Sdlc-Totals: elapsed=60 agent=40 tools=20 words=3 out=10",
        *(f"Sdlc-Role: {r}" for r in roles),
    ))  # fmt: skip


def test_retro_compares_agents_by_model(tmp_path: Path) -> None:
    """146 R13: recorded role lines grouped by role and model, with each count's per-change
    median, in the JSON and the report."""
    root = _repo(tmp_path)
    _agent_closed(
        root,
        "001-reopen-drafts",
        "2026-10-02",
        "builder runs=1 agent=30 model=model-a " + AGENT_COUNTS.format(0, 28, 2, 1),
        "code runs=2 agent=5 model=model-a " + AGENT_COUNTS.format(0, 0, 0, 0),
    )
    _agent_closed(
        root,
        "002-draft-titles",
        "2026-10-03",
        "builder runs=1 agent=20 model=model-b " + AGENT_COUNTS.format(9, 0, 0, 0),
    )
    _agent_closed(
        root,
        "003-draft-sync",
        "2026-10-04",
        "builder runs=2 agent=20 model=model-b " + AGENT_COUNTS.format(5, 2, 0, 0),
    )
    agents = _retro(root)["spend"]["agents"]
    groups = {(g["role"], g["model"]): g for g in agents["groups"]}
    assert set(groups) == {("builder", "model-a"), ("builder", "model-b"), ("code", "model-a")}
    a, b = groups[("builder", "model-a")], groups[("builder", "model-b")]
    assert (a["changes"], a["runs"], a["median"]["shell_edits"], a["median"]["bg"]) == (1, 1, 28, 2)
    assert (b["changes"], b["runs"], b["median"]["edits"], b["median"]["shell_edits"]) == (
        2,
        3,
        7,
        1,
    )
    assert agents["unrecorded"] == 0
    report = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    assert "Agents by role and model" in report
    assert "| builder | model-a | 1 | 1 | 0 | 28 | 2 | 0 | 4 | 1 |" in report
    assert "| builder | model-b | 2 | 3 | 7 | 1 | 0 | 0 | 4 | 0 |" in report


def test_agents_by_role_groups_verifier_with_arbiter(tmp_path: Path) -> None:
    """187 R14: a `Close` commit from before the rename names the arbiter `verifier`; the retro
    groups it with the arbiter's, and a `runs/verifier.sessions` file is the arbiter's sessions."""
    root = _repo(tmp_path)
    _agent_closed(
        root, "001-reopen-drafts", "2026-10-02",
        "verifier runs=1 agent=5 model=model-a " + AGENT_COUNTS.format(0, 0, 0, 0),
    )  # fmt: skip
    _agent_closed(
        root, "002-draft-titles", "2026-10-03",
        "arbiter runs=2 agent=5 model=model-a " + AGENT_COUNTS.format(0, 0, 0, 0),
    )  # fmt: skip
    agents = _retro(root)["spend"]["agents"]
    assert [(g["role"], g["model"], g["changes"], g["runs"]) for g in agents["groups"]] == [
        ("arbiter", "model-a", 2, 3)
    ]
    files = {"runs/verifier.sessions": "s-1\n", "runs/arbiter.sessions": "s-2\n"}
    roles = sdlc.run_records.session_roles(files.get, lambda _: "\n".join(files))
    assert roles == {"s-1": "arbiter", "s-2": "arbiter"}


def test_retro_leaves_agents_from_before_behaviours_out(tmp_path: Path) -> None:
    """146 R14: a role line without `edits=` is unrecorded, never zero; a recorded one without a
    model groups under `unknown`."""
    root = _repo(tmp_path)
    _agent_closed(root, "001-reopen-drafts", "2026-10-02", "builder runs=1 agent=30 out=4")
    _agent_closed(
        root,
        "002-draft-titles",
        "2026-10-03",
        "builder runs=1 agent=20 " + AGENT_COUNTS.format(3, 1, 0, 0),
    )
    agents = _retro(root)["spend"]["agents"]
    assert [(g["role"], g["model"], g["changes"]) for g in agents["groups"]] == [
        ("builder", "unknown", 1)
    ]
    assert agents["unrecorded"] == 1
    assert agents["groups"][0]["median"]["edits"] == 3


def test_retro_prints_a_change_s_agent_counts_only_with_metrics(tmp_path: Path, capsys) -> None:
    """146 R15: each change's own role counts, in close order, only with `--metrics`."""
    root = _repo(tmp_path)
    _agent_closed(
        root,
        "001-reopen-drafts",
        "2026-10-02",
        "builder runs=1 agent=30 model=model-a " + AGENT_COUNTS.format(1, 0, 2, 0),
    )
    _agent_closed(
        root,
        "002-draft-titles",
        "2026-10-03",
        "builder runs=1 agent=20 model=model-a " + AGENT_COUNTS.format(1, 0, 0, 0),
    )
    assert sdlc.retro.cmd_retro(root) == 0
    lean = json.loads(capsys.readouterr().out)["spend"]["agents"]
    assert "changes" not in lean and lean["groups"]
    assert sdlc.retro.cmd_retro(root, metrics=True) == 0
    rows = json.loads(capsys.readouterr().out)["spend"]["agents"]["changes"]
    assert [(r["change"], r["role"], r["model"], r["bg"]) for r in rows] == [
        ("001-reopen-drafts", "builder", "model-a", 2),
        ("002-draft-titles", "builder", "model-a", 0),
    ]


# ---------------------------------------------------------------- lead time (162)


def _led(name: str, tier: int, mode: str, lead: dict | None, elapsed: int | None = None) -> dict:
    """A record with `Sdlc-Mode` and, when `lead` is set, an `Sdlc-Lead` line's fields."""
    rec = _rec(name, tier, "2026-10-05", "12:00", elapsed)
    metrics = rec["metrics"] or {}
    metrics["mode"] = mode
    if lead is not None:
        metrics["lead"] = {**lead, "source": "runs"}
    rec["metrics"] = metrics
    return rec


def test_lead_time_by_tier_and_way_with_unmeasured_counted_apart() -> None:
    """162 R13, R14: median and nearest-rank p85 per tier and way; a change without the line
    moves no figure and is counted as unmeasured; computed with no `elapsed` anywhere."""
    changes = [_led(f"0{i:02d}-a", 2, "factory", {"lead": 10 * i}) for i in range(1, 11)]
    changes += [
        _led("020-b", 1, "manual", {"lead": 100, "ready_wait": 60}),
        _led("021-c", 1, "manual", {"lead": 50, "queued": 5, "agents": 20, "idle": 5,
                                    "ready_wait": 20}),
        _led("022-d", 1, "manual", None),
    ]  # fmt: skip
    out = _views(changes)
    lead = out["lead"]
    assert (lead["measured"], lead["unmeasured"]) == (12, 1)
    assert lead["groups"] == [
        {"tier": "1", "way": "manual", "n": 2, "median": 75, "p85": 100},
        {"tier": "2", "way": "factory", "n": 10, "median": 55, "p85": 90},
    ]
    assert lead["shares"]["ready_wait"] == {"share": 0.53, "changes": 2}
    assert lead["shares"]["agents"] == {"share": 0.4, "changes": 1}
    assert "landing" not in lead["shares"], "no change recorded it: never 0"
    assert out["cycle"] is None, "no elapsed: the timed views are unmeasured, as before"


def test_lead_time_is_given_by_way_across_tiers() -> None:
    """176 R2: per way, over every tier, the count, median and nearest-rank p85; a way with no
    measured change is n 0 and null figures; the per-tier groups are as they were."""
    changes = [
        _led("001-a", 1, "factory", {"lead": 10}),
        _led("002-b", 2, "factory", {"lead": 30}),
        _led("003-c", 2, "factory", {"lead": 20}),
        _led("004-d", 1, "manual", {"lead": 40}),
        _led("005-e", 1, "manual", None),
    ]
    lead = _views(changes)["lead"]
    assert lead["ways"] == {
        "factory": {"n": 3, "median": 20, "p85": 30},
        "manual": {"n": 1, "median": 40, "p85": 40},
        "unknown": {"n": 0, "median": None, "p85": None},
    }
    assert [(g["tier"], g["way"], g["n"]) for g in lead["groups"]] == [
        ("1", "factory", 1), ("1", "manual", 1), ("2", "factory", 2),
    ]  # fmt: skip


def test_throughput_counts_each_week_by_way_and_by_work_class() -> None:
    """176 R3: each week's row counts its changes by way and by work class, every key there with
    its 0, and each of the two sums to the row's total."""
    a = _led("001-a", 1, "factory", None)
    b = _led("002-b", 2, "manual", None)
    c = _rec("003-c", 2, "2026-10-13", None, None)
    a["work"], b["work"] = {"class": "fix"}, {"class": "process"}
    rows = _views([a, b, c])["throughput"]
    assert rows == [
        {"week": "2026-10-05", "tiers": {"1": 1, "2": 1}, "total": 2,
         "ways": {"factory": 1, "manual": 1, "unknown": 0},
         "classes": {"fix": 1, "capability": 0, "process": 1, "debt": 0, "unclassed": 0}},
        {"week": "2026-10-12", "tiers": {"2": 1}, "total": 1,
         "ways": {"factory": 0, "manual": 0, "unknown": 1},
         "classes": {"fix": 0, "capability": 0, "process": 0, "debt": 0, "unclassed": 1}},
    ]  # fmt: skip
    for row in rows:
        assert sum(row["ways"].values()) == sum(row["classes"].values()) == row["total"]


def test_the_report_s_throughput_shows_work_classes(tmp_path: Path) -> None:
    """176 R4: the report classes each change before it counts the weeks, so a `fix` change reads
    `fix` in the throughput table, as in `retro`'s JSON, never `unclassed`."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", reworks="000", closed="2026-10-05",
           trailers=("Sdlc-Mode: manual",))  # fmt: skip
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    assert "| Week of | Tiers | Ways | Classes | Closed |" in text
    assert "| 2026-10-05 | 1: 1 | manual: 1 | fix: 1 | 1 |" in text, text
    week = _retro(root)["process"]["throughput"][0]
    assert week["classes"]["fix"] == 1 and week["ways"]["manual"] == 1


def test_without_a_lead_line_every_other_figure_is_as_it_was() -> None:
    """162 R14: the existing views don't see the new line."""
    plain = [
        _rec("001-a", 1, "2026-10-05", "12:00", 120),
        _rec("002-b", 2, "2026-10-05", "11:00", 60),
    ]
    led = [dict(r, metrics={**r["metrics"], "lead": {"lead": 999, "source": "git"}}) for r in plain]
    a, b = _views(plain), _views(led)
    for key in ("window", "cycle", "time", "wip", "capacity"):
        assert a[key] == b[key], key
    assert a["lead"] == {
        "measured": 0, "unmeasured": 2, "groups": [], "shares": {}, "ready_causes": {},
        "idle_causes": {}, "ways": {w: {"n": 0, "median": None, "p85": None} for w in WAYS},
        "coverage": {"measured": 0, "of": 2, "greyed": True},
        "missing_because": {"closed before lead time was recorded": 2},
    }  # fmt: skip


def test_ready_causes_share_only_changes_with_the_split() -> None:
    """308 R5: each cause's share of "ready and waiting" is its `wait_<cause>` sum over the
    changes whose line carries all five, against those changes' `ready_wait` sum, with how many;
    a change without them moves none of it, and the lead shares are as they were. The report
    names each cause's share in one sentence."""
    split = {"wait_checks": 10, "wait_asked": 20, "wait_train": 0, "wait_slot": 5,
             "wait_rest": 25}  # fmt: skip
    changes = [
        _led("001-a", 2, "factory", {"lead": 100, "ready_wait": 60, **split}),
        _led("002-b", 2, "factory", {"lead": 100, "ready_wait": 40, **dict.fromkeys(split, 8)}),
        _led("003-c", 2, "factory", {"lead": 100, "ready_wait": 100}),
        _led("004-d", 2, "factory", {"lead": 100, "ready_wait": 50, "wait_checks": 50}),
    ]
    lead = _views(changes)["lead"]
    assert lead["ready_causes"] == {
        "checks": {"share": 0.18, "changes": 2}, "asked": {"share": 0.28, "changes": 2},
        "train": {"share": 0.08, "changes": 2}, "slot": {"share": 0.13, "changes": 2},
        "rest": {"share": 0.33, "changes": 2},
    }  # fmt: skip
    plain = [dict(c, metrics={**c["metrics"], "lead": {k: v for k, v in c["metrics"]["lead"].items()
                                                       if not k.startswith("wait_")}})
             for c in changes]  # fmt: skip
    assert _views(plain)["lead"]["shares"] == lead["shares"]
    assert _views(plain)["lead"]["ready_causes"] == {}
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    text = sdlc.retro.render_report(template, {"process": _views(changes)})
    assert (
        "Ready and waiting by cause (of 2): its checks 18%, the person asked 28%, a train 8%, "
        "a gate slot 13%, the rest 33%." in text
    ), text


def test_ready_causes_read_an_older_split_as_it_was() -> None:
    """343 R9: a line with 308's five `wait_*` fields is split whether or not it carries
    `wait_gate`; `gate`'s share is taken only over the lines that carry it, with its own count,
    and a missing field is never read as 0. Old lines alone give 308's causes, no `gate`."""
    old = {"wait_checks": 10, "wait_asked": 20, "wait_train": 0, "wait_slot": 5,
           "wait_rest": 25}  # fmt: skip
    new = {"wait_checks": 8, "wait_asked": 8, "wait_train": 8, "wait_gate": 6, "wait_slot": 8,
           "wait_rest": 2}  # fmt: skip
    changes = [
        _led("001-a", 2, "factory", {"lead": 100, "ready_wait": 60, **old}),
        _led("002-b", 2, "factory", {"lead": 100, "ready_wait": 40, **new}),
        _led("003-c", 2, "factory", {"lead": 100, "ready_wait": 100, "wait_gate": 30}),
    ]
    lead = _views(changes)["lead"]
    assert lead["ready_causes"] == {
        "checks": {"share": 0.18, "changes": 2}, "asked": {"share": 0.28, "changes": 2},
        "train": {"share": 0.08, "changes": 2}, "gate": {"share": 0.15, "changes": 1},
        "slot": {"share": 0.13, "changes": 2}, "rest": {"share": 0.27, "changes": 2},
    }  # fmt: skip
    older = _views(changes[:1] + changes[2:])["lead"]["ready_causes"]
    assert older == {
        "checks": {"share": 0.17, "changes": 1}, "asked": {"share": 0.33, "changes": 1},
        "train": {"share": 0.0, "changes": 1}, "slot": {"share": 0.08, "changes": 1},
        "rest": {"share": 0.42, "changes": 1},
    }  # fmt: skip
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    text = sdlc.retro.render_report(template, {"process": _views(changes)})
    assert (
        "Ready and waiting by cause (of 2): its checks 18%, the person asked 28%, a train 8%, "
        "the gate running 15% (of 1), a gate slot 13%, the rest 27%." in text
    ), text


def test_the_late_causes_share_over_their_own_lines() -> None:
    """518 R9: `depends` and `handed` are each shared over the split lines that carry their field,
    with their own count, by their report names; lines from before carry neither, and give
    neither key and the text they gave before."""
    old = {"wait_checks": 10, "wait_asked": 20, "wait_train": 0, "wait_slot": 5,
           "wait_rest": 25}  # fmt: skip
    later = {"wait_checks": 0, "wait_asked": 0, "wait_train": 0, "wait_pool": 0, "wait_memory": 0,
             "wait_gate": 0, "wait_slot": 0}  # fmt: skip
    changes = [
        _led("001-a", 2, "factory", {"lead": 100, "ready_wait": 60, **old}),
        _led("002-b", 2, "factory", {"lead": 100, "ready_wait": 40, **later, "wait_checks": 8,
                                     "wait_depends": 10, "wait_handed": 20, "wait_rest": 2}),
        # Built by an older factory: no handback mark, so no `wait_handed`.
        _led("003-c", 2, "factory", {"lead": 100, "ready_wait": 20, **later, "wait_depends": 0,
                                     "wait_rest": 20}),
    ]  # fmt: skip
    causes = _views(changes)["lead"]["ready_causes"]
    assert causes["depends"] == {"share": 0.17, "changes": 2}, causes
    assert causes["handed"] == {"share": 0.5, "changes": 1}, causes
    assert causes["checks"] == {"share": 0.15, "changes": 3}, causes
    assert list(causes)[-3:] == ["depends", "handed", "rest"], causes
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    text = sdlc.retro.render_report(template, {"process": _views(changes)})
    assert (
        "a change it depends on 17% (of 2), handed back, no landing started 50% (of 1), the rest "
        "39%." in text
    ), text
    older = _views(changes[:1])["lead"]["ready_causes"]
    assert "depends" not in older and "handed" not in older, older
    text = sdlc.retro.render_report(template, {"process": _views(changes[:1])})
    assert (
        "Ready and waiting by cause (of 1): its checks 17%, the person asked 33%, a train 0%, "
        "a gate slot 8%, the rest 42%." in text
    ), text


# 343: a factory change's idle by cause, two lines with all five fields, one with none, one with
# a part of them.
IDLED = [
    {"lead": 100, "idle": 30, "idle_decide": 10, "idle_asked": 5, "idle_gate": 4, "idle_slot": 1,
     "idle_rest": 10},
    {"lead": 100, "idle": 20, "idle_decide": 4, "idle_asked": 4, "idle_gate": 4, "idle_slot": 4,
     "idle_rest": 4, "ready_wait": 40, "wait_checks": 8, "wait_asked": 8, "wait_train": 8,
     "wait_gate": 6, "wait_slot": 8, "wait_rest": 2},
    {"lead": 100, "idle": 50},
    {"lead": 100, "idle": 10, "idle_decide": 10},
]  # fmt: skip


def _without_causes(changes: list[dict]) -> list[dict]:
    """`changes` with every `idle_*` and `wait_gate` field taken off their lead line."""
    return [dict(c, metrics={**c["metrics"], "lead": {
        k: v for k, v in c["metrics"]["lead"].items()
        if not k.startswith("idle_") and k != "wait_gate"}}) for c in changes]  # fmt: skip


def test_lead_shares_ignore_the_cause_fields() -> None:
    """343 R8: `LEAD_PARTS` holds no cause field, so the lead shares are the same with or without
    the `idle_*` and `wait_gate` fields."""
    changes = [_led(f"00{i}-a", 2, "factory", lead) for i, lead in enumerate(IDLED, 1)]
    assert sdlc.metrics.LEAD_PARTS == ("queued", "agents", "idle", "ready_wait", "landing")
    with_them = _views(changes)["lead"]["shares"]
    assert with_them and with_them == _views(_without_causes(changes))["lead"]["shares"]


def test_idle_causes_share_only_changes_with_the_split() -> None:
    """343 R9: each idle cause's share is its `idle_<cause>` sum over the lines carrying all five,
    against those lines' `idle` sum, with how many; a line with none or a part moves none of it,
    and with no such line it is {}."""
    changes = [_led(f"00{i}-a", 2, "factory", lead) for i, lead in enumerate(IDLED, 1)]
    assert _views(changes)["lead"]["idle_causes"] == {
        "decide": {"share": 0.28, "changes": 2}, "asked": {"share": 0.18, "changes": 2},
        "gate": {"share": 0.16, "changes": 2}, "slot": {"share": 0.1, "changes": 2},
        "rest": {"share": 0.28, "changes": 2},
    }  # fmt: skip
    assert _views(_without_causes(changes))["lead"]["idle_causes"] == {}


def test_the_report_shows_idle_by_cause() -> None:
    """343 R10: the lead block's idle sentence follows the ready-wait one, each cause by its
    report name; with no idle split the block is the text it was."""
    changes = [_led(f"00{i}-a", 2, "factory", lead) for i, lead in enumerate(IDLED, 1)]
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    text = sdlc.retro.render_report(template, {"process": _views(changes)})
    ready = "Ready and waiting by cause (of 1): its checks 20%, the person asked 20%, a train 20%,"
    idle = (
        " Idle by cause (of 2): a decision 28%, the person asked 18%, the gate running 16%, "
        "a gate slot 10%, the rest 28%."
    )
    assert ready in text and idle in text and text.index(ready) < text.index(idle), text
    plain = _views(_without_causes(changes))["lead"]
    assert plain["idle_causes"] == {}
    before = {k: v for k, v in plain.items() if k != "idle_causes"}
    assert sdlc.retro._lead_text(plain) == sdlc.retro._lead_text(before)
    assert "Idle by cause" not in sdlc.retro._lead_text(plain)


def test_the_report_shows_lead_time_under_cycle_time() -> None:
    """162 R15: the lead table and the shares under the elapsed table, or alone."""
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    both = [_led("001-a", 2, "factory", {"lead": 250, "ready_wait": 100}, elapsed=60),
            _led("002-b", 2, "factory", None, elapsed=30)]  # fmt: skip
    text = sdlc.retro.render_report(template, {"process": _views(both)})
    assert "| Tier | Changes | Median elapsed |" in text
    assert "| Tier | Way | Changes | Median lead | 85th percentile |" in text
    assert "| 2 | factory | 1 | 4h 10m | 4h 10m |" in text
    assert "ready and waiting 40% (of 1)" in text and "1 change has no lead time" in text
    alone = sdlc.retro.render_report(
        template, {"process": _views([_led("001-a", 1, "manual", {"lead": 30})])}
    )
    assert "| 1 | manual | 1 | 30m | 30m |" in alone and "Median elapsed" not in alone


# ---------------------------------------------------------------- the Value band (168)


def _filed(root: Path, text: str) -> None:
    """The register on the base branch, committed as `inbox-commit` would."""
    register = root / ".sdlc" / "work" / "inbox.md"
    register.parent.mkdir(parents=True, exist_ok=True)
    register.write_text(text, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "File seeds")


SEEDS = (
    "# Inbox\n\n"
    "## [2026-10-01-1] [bug] Drafts vanish\n\nWhat happens.\n\nSeverity: high\n\n"
    "## [2026-10-01-2] [nit] A small thing\n\nTheme: style\nCost: S\nValue: low\n\n"
    "## [2026-10-01-3] [idea] Tidy the drafts code\n\nWhy.\n\nTheme: refactor\n\n"
)


def test_work_mix_classes_each_change_by_its_first_signal(tmp_path: Path) -> None:
    """168 R1: fix, capability, process, debt, the first rule that applies; the rest in `also`."""
    root = _repo(tmp_path)
    _filed(root, SEEDS)
    _close(root, "001-fix-by-fixes", fixes="2026-10-01-1")
    _close(root, "002-new-thing", impact="minor")
    _close(root, "003-rework-it", reworks="002")
    _close(root, "004-bug-seed", idea="2026-10-01-1")
    _close(root, "005-process", files=(".sdlc/SDLC.md",))
    _close(root, "006-nit-seed", idea="2026-10-01-2")
    _close(root, "007-theme-seed", idea="2026-10-01-3", impact="none")
    _close(root, "008-small", impact="patch")
    _close(root, "009-mixed", fixes="2026-10-01-1", impact="minor")
    work = {c["name"]: c["work"] for c in _retro(root)["changes"]}
    assert {n: w["class"] for n, w in work.items()} == {
        "001-fix-by-fixes": "fix", "002-new-thing": "capability", "003-rework-it": "fix",
        "004-bug-seed": "fix", "005-process": "process", "006-nit-seed": "debt",
        "007-theme-seed": "debt", "008-small": "debt", "009-mixed": "fix",
    }  # fmt: skip
    assert {n: w["by"] for n, w in work.items()} == {
        "001-fix-by-fixes": "fixes", "002-new-thing": "impact: minor", "003-rework-it": "reworks",
        "004-bug-seed": "bug seed", "005-process": "process paths", "006-nit-seed": "nit seed",
        "007-theme-seed": "theme: refactor", "008-small": "impact: patch", "009-mixed": "fixes",
    }  # fmt: skip
    assert work["009-mixed"]["also"] == ["capability"]
    assert work["005-process"]["also"] == ["debt"]
    assert work["002-new-thing"]["also"] == []


@pytest.mark.parametrize("written", ["breaking", "major"])
def test_a_breaking_change_is_counted_as_itself(tmp_path: Path, monkeypatch, written) -> None:
    """546 R2: `impact: major` in history counts under `breaking`, never `minor`, its class
    `capability` by `impact: breaking`, and it is one of a growth row's `capability`."""
    root = _repo(tmp_path)
    _git(root, "tag", "-a", "v1.0.0", "-m", "v1.0.0")
    _close(root, "001-drop-the-export", impact=written)
    _git(root, "tag", "-a", "v1.1.0", "-m", "v1.1.0")
    out = _retro(root)
    assert out["impacts"] == {"breaking": 1} and out["problems"] == []
    assert out["changes"][0]["work"] == {
        "class": "capability", "by": "impact: breaking", "also": [],
    }  # fmt: skip
    monkeypatch.setattr(sdlc, "_own_repo", lambda home: True)
    rows, _ = sdlc.retro._growth(root, sdlc.load_config(root)[0], None)
    assert rows[-1]["capability"] == ["001-drop-the-export"]


def test_work_mix_counts_an_unreadable_impact_as_unmeasured_never_a_class(tmp_path) -> None:
    """168 R2: classed changes in `n` and the shares; an unreadable impact with nothing else
    is `unmeasured`, in no class and no share."""
    root = _repo(tmp_path)
    _close(root, "001-new-thing", impact="minor")
    _close(root, "002-small", impact="patch")
    _close(root, "003-mixed", impact="minor", fixes="2026-10-01-1")
    _close(root, "004-unknown", impact="sometime")
    out = _retro(root)
    assert out["changes"][3]["work"] == {"class": None, "by": None, "also": []}
    assert out["work_mix"] == {
        "n": 3, "unmeasured": 1, "mixed": 1,
        "classes": {"fix": 1, "capability": 1, "process": 0, "debt": 1},
        "shares": {"fix": 0.33, "capability": 0.33, "process": 0.0, "debt": 0.33},
    }  # fmt: skip


def test_work_mix_shares_are_null_with_nothing_classed(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-unknown", impact="sometime")
    mix = _retro(root)["work_mix"]
    assert (mix["n"], mix["unmeasured"], mix["shares"]) == (0, 1, None)


def test_a_change_touching_only_the_process_is_process_work(tmp_path: Path) -> None:
    """168 R3: git's quoted path for a non-ASCII process doc is unquoted before it is compared,
    and a change touching only its own folder is not process work."""
    root = _repo(tmp_path)
    _config(root, '[docs]\nprocess = "docs/Prozeß.md"\n')
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "config")
    _close(root, "001-host-dir", files=(".sdlc/SDLC.md",))
    _close(root, "002-named-doc", files=("docs/Prozeß.md",))
    _close(root, "003-own-folder", files=(".sdlc/work/003-own-folder/notes.md",))
    work = {c["name"]: c["work"]["class"] for c in _retro(root)["changes"]}
    assert work == {"001-host-dir": "process", "002-named-doc": "process",
                    "003-own-folder": "debt"}  # fmt: skip


def test_a_change_touching_only_setup_s_record_is_process_work(tmp_path: Path) -> None:
    """176 R12 (nit 2026-11-19-15): setup's record is a `.sdlc/` path like any other, so a
    change whose only edit outside its folder is `.sdlc/setup.json` is process work."""
    root = _repo(tmp_path)
    _close(root, "001-setup-record", files=(".sdlc/setup.json",))
    (change,) = _retro(root)["changes"]
    assert change["work"]["class"] == "process", change["work"]


def _released(root: Path, tag: str, when: str) -> None:
    _git(root, "tag", "-a", tag, "-m", tag, when=when)


def test_time_to_users_is_the_median_from_close_to_the_first_release(tmp_path: Path) -> None:
    """168 R5: from each `Close` to the first release tag holding it, in days to one place."""
    root = _repo(tmp_path)
    _released(root, "v0.9.0", "2026-09-01T12:00:00")
    _record(root, "2026-09-30")
    _close(root, "001-reopen-drafts", closed="2026-10-02")
    _close(root, "002-draft-sync", closed="2026-10-03")
    _released(root, "v1.0.0", "2026-10-04T12:00:00")
    _close(root, "003-draft-titles", closed="2026-10-05")
    _released(root, "v1.1.0", "2026-10-06T00:00:00")
    assert _retro(root)["time_to_users"] == {
        "n": 3, "median_days": 1.0, "unmeasured": 0, "why": {}, "releases": 2,
    }  # fmt: skip


def test_an_unreleased_change_is_counted_apart_from_time_to_users(tmp_path: Path) -> None:
    """168 R6: in `unmeasured` under `why`, never read as zero days."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", closed="2026-10-02")
    released = _retro(root)["time_to_users"]
    assert (released["n"], released["median_days"]) == (0, None)
    assert released["why"] == {"unreleased": 1} and released["unmeasured"] == 1
    _released(root, "v1.0.0", "2026-10-05T12:00:00")
    _close(root, "002-draft-sync", closed="2026-10-06")
    ttu = _retro(root)["time_to_users"]
    assert (ttu["n"], ttu["median_days"], ttu["unmeasured"]) == (1, 3.0, 1)
    assert ttu["why"] == {"unreleased": 1} and ttu["releases"] == 1


def _retrospective(root: Path, day: str, direction: str, register: str | None = None) -> None:
    """A `Retrospective` commit holding the direction doc and, when given, the register, as
    `retro-commit` writes them."""
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "DIRECTION.md").write_text(direction, encoding="utf-8")
    if register is not None:
        (root / ".sdlc" / "work").mkdir(parents=True, exist_ok=True)
        (root / ".sdlc" / "work" / "inbox.md").write_text(register, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"Retrospective {day}")


def _seed(sid: str, title: str) -> str:
    return f"## [{sid}] [idea] {title}\n\nWhy.\n\n"


def test_follow_through_scores_the_last_retrospective_s_seeds(tmp_path: Path) -> None:
    """168 R7: the seeds the last retrospective added, each done, dropped, carried or vanished;
    never one already in the register before it."""
    root = _repo(tmp_path)
    _filed(root, "# Inbox\n\n" + _seed("2026-09-01-1", "Already here"))
    titles = ("Built", "Retired", "Still open", "Deleted by hand")
    added = "".join(_seed(f"2026-10-10-{n}", t) for n, t in enumerate(titles, 1))
    _retrospective(root, "2026-10-10", "# Direction\n\n## Proposed intents\n",
                   "# Inbox\n\n" + _seed("2026-09-01-1", "Already here") + added)  # fmt: skip
    _close(root, "001-reopen-drafts", idea="2026-10-10-1", closed="2026-10-12")
    register = root / ".sdlc" / "work" / "inbox.md"
    text = register.read_text(encoding="utf-8")
    register.write_text(text.replace(_seed("2026-10-10-2", "Retired"), ""), encoding="utf-8")
    _git(root, "commit", "-q", "-am", "File 2026-10-13-1; Retire 2026-10-10-2",
         "-m", "Reason 2026-10-10-2: duplicate")  # fmt: skip
    text = register.read_text(encoding="utf-8")
    register.write_text(text.replace(_seed("2026-10-10-4", "Deleted by hand"), ""), "utf-8")
    _git(root, "commit", "-q", "-am", "tidy the register")
    ft = _retro(root)["follow_through"]
    assert ft["since"] == "2026-10-10"
    seeds = ft["seeds"]
    assert seeds["rows"] == [
        {"id": "2026-10-10-1", "verdict": "done", "change": "001-reopen-drafts"},
        {"id": "2026-10-10-2", "verdict": "dropped"},
        {"id": "2026-10-10-3", "verdict": "carried"},
        {"id": "2026-10-10-4", "verdict": "vanished"},
    ]
    assert {k: seeds[k] for k in ("n", "done", "dropped", "carried", "vanished")} == {
        "n": 4, "done": 1, "dropped": 1, "carried": 1, "vanished": 1,
    }  # fmt: skip
    assert ft["milestones"]["n"] == 0
    assert (ft["n"], ft["share"], ft["unmeasured"]) == (4, 0.5, 0)
    # 341 R7: the doc recorded its proposals (none), so nothing about intents is missing.
    assert ft["intents"]["n"] == 0
    assert not any("intent titles" in m for m in ft["missing"]), ft["missing"]


DIRECTION_THEN = """\
# Direction

## Milestones

### ~~M0. Long done~~ Done: before

### M1. Finished

### M2. Given up

### M3. Rethought

### M4. Forgotten

### M5. Built

Groups: 001, "Reopen drafts"

### M6. Lost track

Groups: 099

### M7. Under way

Groups: 001, "Still waiting"
"""

DIRECTION_NOW = """\
# Direction

## Milestones

### ~~M0. Long done~~ Done: before

### ~~M1. Finished~~ Done: shipped

### ~~M2. Given up~~ Dropped: not worth it

### ~~M3. Rethought~~ Revised → M8: smaller

### M5. Built

Groups: 001, "Reopen drafts"

### M6. Lost track

Groups: 099

### M7. Under way

Groups: 001, "Still waiting"

### M8. Smaller
"""


def test_follow_through_scores_the_milestones_open_at_the_last_retrospective(tmp_path) -> None:
    """168 R8: struck Done is done, Dropped or Revised dropped, missing vanished; every grouped
    row closed or shipped is done; an unknown change is unmeasured; the rest carried."""
    root = _repo(tmp_path)
    _retrospective(root, "2026-10-10", DIRECTION_THEN,
                   "# Inbox\n\n" + _seed("2026-10-09-1", "Still waiting"))  # fmt: skip
    _close(root, "001-reopen-drafts", idea="Reopen drafts", closed="2026-10-12")
    (root / ".sdlc" / "DIRECTION.md").write_text(DIRECTION_NOW, encoding="utf-8")
    _git(root, "commit", "-q", "-am", "Strike the milestones")
    ft = _retro(root)["follow_through"]
    milestones = ft["milestones"]
    assert [(r["id"], r["verdict"]) for r in milestones["rows"]] == [
        ("M1", "done"), ("M2", "dropped"), ("M3", "dropped"), ("M4", "vanished"),
        ("M5", "done"), ("M6", "unmeasured"), ("M7", "carried"),
    ]  # fmt: skip
    assert {k: milestones[k] for k in ("n", "done", "dropped", "carried", "vanished")} == {
        "n": 6, "done": 2, "dropped": 2, "carried": 1, "vanished": 1,
    }  # fmt: skip
    assert ft["unmeasured"] == 1
    assert ft["seeds"]["rows"] == [{"id": "2026-10-09-1", "verdict": "carried"}]
    assert (ft["n"], ft["share"]) == (7, 0.57), "six milestones and one seed; 4 kept"


def _retire(root: Path, subject: str, *gone: str) -> None:
    """Remove `gone` (whole entries) from the register in one commit with `subject`, as
    `inbox-commit` does."""
    register = root / ".sdlc" / "work" / "inbox.md"
    text = register.read_text(encoding="utf-8")
    for entry in gone:
        text = text.replace(entry, "")
    register.write_text(text, encoding="utf-8")
    _git(root, "commit", "-q", "-am", subject)


RETIRED_DIRECTION = """\
# Direction

## Milestones

### M1. Given up seed by seed

Groups: 2026-10-09-1, "Second seed"

### M2. Partly built

Groups: 001, 2026-10-09-3

### M3. Lost

Groups: "Deleted by hand"
"""


def test_a_grouped_seed_retired_by_inbox_commit_reads_dropped(tmp_path: Path) -> None:
    """176 R9, R10: a grouped seed gone from the register, which a `Retire` subject names, is
    `dropped`, whether the milestone groups it by id or by its quoted title; one gone without a
    `Retire` is still `vanished`. `retired_entries()` gives each retired entry's title from the
    register before its commit."""
    root = _repo(tmp_path)
    seeds = [_seed("2026-10-09-1", "First seed"), _seed("2026-10-09-2", "Second seed"),
             _seed("2026-10-09-4", "Deleted by hand")]  # fmt: skip
    _filed(root, "# Inbox\n\n" + "".join(seeds))
    _retire(root, "File 2026-10-10-1; Retire 2026-10-09-1, 2026-10-09-2", *seeds[:2])
    _retire(root, "tidy the register", seeds[2])
    assert sdlc.retired_entries(root, "main") == [
        {"id": "2026-10-09-1", "title": "First seed"},
        {"id": "2026-10-09-2", "title": "Second seed"},
    ]
    items = sdlc.direction_items(RETIRED_DIRECTION)["items"]
    verdicts = sdlc._milestone_verdicts(root, items, [], "main")
    assert [(r["entry"], r["verdict"]) for r in verdicts["M1"]] == [
        ("2026-10-09-1", "dropped"), ("Second seed", "dropped"),
    ]  # fmt: skip
    assert [r["verdict"] for r in verdicts["M3"]] == ["vanished"]
    assert not hasattr(sdlc.retro, "_retired_ids"), "one reader of Retire subjects"


def test_a_milestone_whose_grouped_seeds_were_retired_follows_through_as_dropped(tmp_path) -> None:
    """176 R11: every grouped row dropped is a `dropped` milestone; closed or shipped beside
    dropped is `done`; never `carried`."""
    root = _repo(tmp_path)
    seeds = [_seed("2026-10-09-1", "First seed"), _seed("2026-10-09-2", "Second seed"),
             _seed("2026-10-09-3", "Third seed")]  # fmt: skip
    _retrospective(root, "2026-10-10", RETIRED_DIRECTION.split("### M3")[0],
                   "# Inbox\n\n" + "".join(seeds))  # fmt: skip
    _close(root, "001-reopen-drafts", closed="2026-10-12")
    _retire(root, "Retire 2026-10-09-1, 2026-10-09-2, 2026-10-09-3", *seeds)
    milestones = _retro(root)["follow_through"]["milestones"]
    assert [(r["id"], r["verdict"]) for r in milestones["rows"]] == [
        ("M1", "dropped"), ("M2", "done"),
    ]  # fmt: skip


def test_without_an_earlier_retrospective_follow_through_is_unmeasured_not_zero(tmp_path) -> None:
    """168 R9: nothing to follow through on is null, never a zero share."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    ft = _retro(root)["follow_through"]
    assert ft["since"] is None and ft["n"] == 0
    assert ft["share"] is None and ft["seeds"] is None and ft["milestones"] is None
    assert any("no earlier retrospective" in m for m in ft["missing"])


INTENTS_THEN = """\
# Direction

## Proposed intents

- ~~I0. Long done~~ Done: 001
- I1. Closed by a change
- I2. Open as a change
- I3. Dropped as a change
- I4. Struck done
- I5. Struck dropped
- I6. Struck revised
- I7. Forgotten
- I8. Still waiting
"""

INTENTS_NOW = """\
# Direction

## Proposed intents

- I1. Closed by a change
- I2. Open as a change
- I3. Dropped as a change
- ~~I4. Struck done~~ Done: by hand
- ~~I5. Struck dropped~~ Dropped: not worth it
- ~~I6. Struck revised~~ Revised → I9: smaller
- I8. Still waiting
- I9. Smaller
"""


def _open_change(
    root: Path, name: str, title: str, proposed: str = "", stage: str = "build"
) -> None:
    """An open change's folder in the main checkout, at `stage`, its intent naming `proposed`."""
    nid, slug = name.split("-", 1)
    folder = root / ".sdlc" / "work" / name
    folder.mkdir(parents=True)
    line = f"proposed: {proposed}\n" if proposed else ""
    (folder / "intent.md").write_text(
        f"---\nid: {nid}\nslug: {slug}\ntier: 1\nstage: {stage}\ncreated: 2026-10-11\n"
        f"updated: 2026-10-11\n{line}---\n\n# {nid} — {title}\n",
        encoding="utf-8",
    )


def test_follow_through_scores_the_proposed_intents(tmp_path: Path) -> None:
    """341 R5: each `I` open at the last retrospective, by the first verdict that holds: named on
    a closed or open change's `proposed:` (done), only on a dropped one's (dropped), struck Done
    (done), struck Dropped or Revised (dropped), gone (vanished), else carried; one already struck
    then, or opened later, isn't scored."""
    root = _repo(tmp_path)
    _retrospective(root, "2026-10-10", INTENTS_THEN, "# Inbox\n\n")
    _close(root, "001-keep-drafts", proposed="[I1]", closed="2026-10-12")
    _drop(root, "002-share-drafts", proposed="[I3]", dropped="2026-10-13")
    (root / ".sdlc" / "DIRECTION.md").write_text(INTENTS_NOW, encoding="utf-8")
    _git(root, "commit", "-q", "-am", "Strike the intents")
    _open_change(root, "003-open-drafts", "Open drafts", proposed="[I2, I9]")
    intents = _retro(root)["follow_through"]["intents"]
    assert [(r["id"], r["verdict"], r.get("change")) for r in intents["rows"]] == [
        ("I1", "done", "001-keep-drafts"),
        ("I2", "done", "003-open-drafts"),
        ("I3", "dropped", "002-share-drafts"),
        ("I4", "done", None),
        ("I5", "dropped", None),
        ("I6", "dropped", None),
        ("I7", "vanished", None),
        ("I8", "carried", None),
    ]
    assert intents["rows"][0]["title"] == "Closed by a change"
    assert {k: intents[k] for k in ("n", "done", "dropped", "carried", "vanished")} == {
        "n": 8, "done": 3, "dropped": 3, "carried": 1, "vanished": 1,
    }  # fmt: skip


def test_a_change_naming_a_proposal_outranks_the_doc_and_a_drop(tmp_path: Path) -> None:
    """341 R5's order: a built change naming the proposal is `done` whatever a dropped change or
    the doc now says; an open change at `stage: dropped` reads as dropped (D2); a change that
    names the proposal and shares its title is never a `same_title` question."""
    root = _repo(tmp_path)
    then = (
        "# Direction\n\n## Proposed intents\n\n- I1. Named twice\n- I2. Struck dropped\n"
        "- I3. Gone\n- I4. Given up\n- I5. Same title\n"
    )
    _retrospective(root, "2026-10-10", then, "# Inbox\n\n")
    _close(root, "001-named-twice", proposed="[I1]", closed="2026-10-12")
    _drop(root, "002-also-named", proposed="[I1]", dropped="2026-10-13")
    _close(root, "003-struck-dropped", proposed="[I2]", closed="2026-10-14")
    _close(root, "004-gone", proposed="[I3]", closed="2026-10-15")
    (root / ".sdlc" / "DIRECTION.md").write_text(
        "# Direction\n\n## Proposed intents\n\n- I1. Named twice\n"
        "- ~~I2. Struck dropped~~ Dropped: changed our mind\n- I4. Given up\n- I5. Same title\n",
        encoding="utf-8",
    )
    _git(root, "commit", "-q", "-am", "Strike the intents")
    _open_change(root, "005-given-up", "Given up", proposed="[I4]", stage="dropped")
    _open_change(root, "006-same-title", "Same title", proposed="[I5]")
    rows = _retro(root)["follow_through"]["intents"]["rows"]
    assert [(r["id"], r["verdict"], r.get("change")) for r in rows] == [
        ("I1", "done", "001-named-twice"),
        ("I2", "done", "003-struck-dropped"),
        ("I3", "done", "004-gone"),
        ("I4", "dropped", "005-given-up"),
        ("I5", "done", "006-same-title"),
    ]
    assert not any("same_title" in r for r in rows), rows


def test_a_matching_title_is_a_question_not_a_count(tmp_path: Path) -> None:
    """341 R6: a change whose title is a proposal's, but which doesn't name it on `proposed:`,
    leaves the verdict as if it weren't there and is named under `same_title`."""
    root = _repo(tmp_path)
    then = "# Direction\n\n## Proposed intents\n\n- I1. Keep Drafts\n- I2. Share drafts\n"
    _retrospective(root, "2026-10-10", then, "# Inbox\n\n")
    _close(root, "001-keep-drafts", closed="2026-10-12")
    _open_change(root, "002-share", "Share drafts")
    rows = _retro(root)["follow_through"]["intents"]["rows"]
    assert rows == [
        {"id": "I1", "title": "Keep Drafts", "verdict": "carried",
         "same_title": ["001-keep-drafts"]},
        {"id": "I2", "title": "Share drafts", "verdict": "carried",
         "same_title": ["002-share"]},
    ]  # fmt: skip


def test_follow_through_counts_intents_in_its_share(tmp_path: Path) -> None:
    """341 R7: `n` and `share` count the intents beside the seeds and milestones, and `missing`
    holds no intent line when the doc recorded proposals."""
    root = _repo(tmp_path)
    then = "# Direction\n\n## Proposed intents\n\n- I1. Keep drafts\n- I2. Share drafts\n"
    _retrospective(root, "2026-10-10", then, "# Inbox\n\n")
    _close(root, "001-keep-drafts", proposed="I1", closed="2026-10-12")
    ft = _retro(root)["follow_through"]
    assert (ft["intents"]["n"], ft["n"], ft["share"]) == (2, 2, 0.5)
    assert not any("intent" in m for m in ft["missing"]), ft["missing"]
    assert not hasattr(sdlc.retro, "NO_INTENTS")


@pytest.mark.parametrize(
    "then, intents",
    [
        ("# Direction\n\n## Goals\n\n- G1. Ship\n", None),
        ("# Direction\n\n## Proposed intents\n\nNone this time.\n", 0),
        ("# Direction\n\n- I1. Keep drafts\n", 1),
    ],
)
def test_an_older_retrospective_s_intents_are_unmeasured_once(tmp_path, then, intents) -> None:
    """341 R8: a doc with neither the heading nor an `I` line is unmeasured, said once; one with
    the heading and no lines proposed none; an unreadable doc adds only its own line."""
    root = _repo(tmp_path)
    _retrospective(root, "2026-10-10", then, "# Inbox\n\n")
    ft = _retro(root)["follow_through"]
    said = [m for m in ft["missing"] if "intent titles" in m]
    if intents is None:
        assert ft["intents"] is None
        assert said == ["the retrospective of 2026-10-10 didn't record its intent titles"]
    else:
        assert ft["intents"]["n"] == intents and said == []
        assert len(ft["intents"]["rows"]) == intents
    _git(root, "rm", "-q", ".sdlc/DIRECTION.md")
    _git(root, "commit", "-q", "-m", "Retrospective 2026-10-11")
    gone = _retro(root)["follow_through"]
    assert gone["intents"] is None
    assert [m for m in gone["missing"] if "intent" in m] == []
    assert any("the direction doc at the retrospective" in m for m in gone["missing"])


def test_the_report_shows_the_value_figures_in_its_window(tmp_path: Path) -> None:
    """168 R10: one sentence each for work mix, time to users and follow-through, each with its
    `n` and what it left out; since 184 R2, opening the scorecard after the window's sentence."""
    root = _repo(tmp_path)
    _retrospective(root, "2026-10-01", "# Direction\n\n## Milestones\n\n### M1. Drafts\n",
                   "# Inbox\n\n" + _seed("2026-09-30-1", "Reopen drafts"))  # fmt: skip
    _close(root, "001-reopen-drafts", impact="minor", idea="2026-09-30-1", closed="2026-10-02")
    _close(root, "002-draft-sync", closed="2026-10-03")
    _released(root, "v1.0.0", "2026-10-04T12:00:00")
    _close(root, "003-draft-titles", impact="sometime", closed="2026-10-05")
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    assert "From 2026-10-01 to 2026-10-24" in _part(text, "Window")
    window = _part(text, "Scorecard")
    assert window.startswith("\nWork mix:")
    assert (
        "Work mix: capability 1 (50%), debt 1 (50%), of 2 classed changes; 1 not classed." in window
    )
    assert (
        "Time to users: a median 1.5 days from landing to release, over 2 changes; 1 not yet "
        "released. 1 releases in the window." in window
    )
    assert (
        "Follow-through on the retrospective of 2026-10-01: 1 of 2 done or dropped (50%), seeds 1 "
        "of 1, milestones 0 of 1 and intents unread." in window
    )
    assert "intent titles aren't recorded" not in window
    # Nit 2026-11-19-17: the sentence's figures are `retro`'s own.
    ft = _retro(root)["follow_through"]
    seeds, milestones = ft["seeds"], ft["milestones"]
    assert (ft["since"], ft["n"], ft["share"]) == ("2026-10-01", 2, 0.5)
    assert (seeds["n"], seeds["done"] + seeds["dropped"]) == (1, 1)
    assert (milestones["n"], milestones["done"] + milestones["dropped"]) == (1, 0)


def test_the_report_counts_the_proposed_intents(tmp_path: Path) -> None:
    """341 R9: a retrospective that recorded proposals gives `intents <d> of <n>` in the Value
    text."""
    root = _repo(tmp_path)
    then = "# Direction\n\n## Proposed intents\n\n- I1. Keep drafts\n- I2. Share drafts\n"
    _retrospective(root, "2026-10-01", then, "# Inbox\n\n")
    _close(root, "001-keep-drafts", proposed="[I1]", closed="2026-10-02")
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    window = " ".join(_part(text, "Scorecard").split())
    assert (
        "Follow-through on the retrospective of 2026-10-01: 1 of 2 done or dropped (50%), seeds 0 "
        "of 0, milestones 0 of 0 and intents 1 of 2." in window
    ), window


def test_without_a_value_band_the_window_is_as_before() -> None:
    process = _views([])
    text = sdlc.retro.render_report("{{window}}", {"process": process})
    assert "Work mix" not in text and "Time to users" not in text


# ---------------------------------------------------------------- how often the factory asked (169)

READY = "DECISION: READY\n\nThe build holds.\n"
ESCALATE = "DECISION: ESCALATE\n\n- ESCALATED: D1: the retention call\n"


def _run(files: dict[str, str]):
    """`show` and `listing` over a change folder held as `{rel: text}`, as retro's are at a
    change's own commit."""

    def show(rel: str) -> str | None:
        return files.get(rel)

    def listing(rel: str) -> str:
        prefix = f"{rel}/" if rel else ""
        return "\n".join(sorted(p for p in files if p.startswith(prefix)))

    return show, listing


def test_autonomy_counts_are_none_for_a_change_built_by_hand() -> None:
    """169 R1: no decision file is a change built by hand: None, never a dict of zeros."""
    hand = {"intent.md": "# 001\n", "findings.md": "# Findings\n"}
    assert sdlc.run_records.autonomy_counts(*_run(hand)) is None
    counts = sdlc.run_records.autonomy_counts(*_run({**hand, "decision.md": READY}))
    assert isinstance(counts, dict) and counts["escalations"] == 0


def test_autonomy_counts_every_escalation_current_and_archived() -> None:
    """169 R2: each archived `decision-<n>.md` is a past escalation, read as the current one is."""
    files = {"decision.md": READY, "decision-1.md": ESCALATE, "decision-2.md": ESCALATE,
             "reviews/round-1/decision-3.md": ESCALATE}  # fmt: skip
    counts = sdlc.run_records.autonomy_counts(*_run(files))
    assert counts["escalations"] == 2 and counts["unread"] == []
    alone = sdlc.run_records.autonomy_counts(*_run({"decision.md": ESCALATE}))
    assert alone["escalations"] == 1


LEDGER = """\
# Decisions

- [x] D1 (builder round 1, default): Page at 50? → decided: the assumed default, confirmed
  - OPTION: 50 — one screen
- [x] D2 (builder round 1, default): Keep 30 days? → decided: the assumed default, confirmed when landing
- [x] D3 (builder round 1, default): Sort by date? → decided: by title, as the list reads
- [x] D4 (builder round 2, default): Badge? → settled by the approver: the spec's R3 says so
- [x] D5 (builder round 1, default): Old badge? → superseded by D6
- [ ] D6 (builder round 2, default): New badge?
- [x] D7 (builder round 1, blocking): Forever or 30 days? → decided: 30 days
- [ ] D8 (builder round 2, blocking): Upgrade?
- [x] D9 (approver round 1, look): the screenshot → decided: seen
- [x] D10 (approver round 1, look): the copy → decided: read every label
- [ ] D11 (approver round 2, look): the colours
- [x] R1 (person, restart): start over
not a ledger line
"""  # noqa: E501


def test_autonomy_counts_read_each_ledger_answer_by_its_mark() -> None:
    """169 R3: a landing's blanket yes is never a kept default (`KEPT_ANSWER` is a prefix of
    `CONFIRMED`), and an approver's settled or superseded line is never the person's answer; a
    finding, open or read, is no call and counts nowhere (378 R7)."""
    fr = sdlc.run_records
    assert fr.CONFIRMED.startswith(fr.KEPT_ANSWER)
    findings = (
        "- [ ] D12 (code round 1, finding): R2 assumes one draft per user\n"
        "- [x] D13 (builder round 1, finding): the import path is missed → decided: seen\n"
    )
    ledger = LEDGER + findings
    counts = fr.autonomy_counts(*_run({"decision.md": READY, "decisions.md": ledger}))
    assert counts["defaults"] == {
        "kept": 1, "confirmed": 1, "changed": 1, "settled": 1, "superseded": 1, "open": 1,
        "autopilot": 0,
    }  # fmt: skip
    assert counts["blocking"] == {"answered": 1, "open": 1, "autopilot": 0}
    assert counts["looks"] == {
        "seen": 1,
        "checked": 1,
        "accepted": 0,
        "filed": 0,
        "fixed": 0,
        "open": 1,
        "autopilot": 0,
    }


AUTOPILOT_NOTES = """\
# Autopilot

> What autopilot did in this change, its calls never the person's. Run 20261204T010000Z.

- 2026-12-04T01:00:00Z decided by autopilot: D1 (default): 50
- 2026-12-04T01:00:01Z decided by autopilot: D2 (blocking): 30 days
- 2026-12-04T01:00:02Z decided by autopilot: D3 (default): by date
- 2026-12-04T01:00:03Z decided by autopilot: D4 (look): seen
- 2026-12-04T01:00:04Z held: touches a guard
- 2026-12-04T01:00:05Z decided by autopilot: D5 (default): keep it
- 2026-12-04T01:00:06Z decided by autopilot: D6 (default): first answer
- 2026-12-04T01:00:07Z decided by autopilot: D6 (default): the later answer
- 2026-12-04T01:00:08Z decided by autopilot: D7 (default): a
"""
AUTOPILOT_LEDGER = """\
# Decisions

- [x] D1 (builder round 1, default): Page at 50? → decided by autopilot: 50
- [x] D2 (builder round 1, blocking): Keep 30 days? → decided: forever
- [x] D3 (builder round 1, default): Sort by date? → decided: by date
- [ ] D4 (approver round 1, look): the screenshot
- [x] D6 (builder round 2, default): Which? → decided: the later answer
- [x] D7 (builder round 2, default): Old? → superseded by D8
"""


def test_autonomy_counts_read_each_autopilot_call_by_its_ledger_line() -> None:
    """307 R11: each `D<n>` autopilot's log records is one call, its last line winning: stood
    while the ledger still says autopilot's word or the person's same answer, overturned by the
    person's different one, unread when the line is gone, open, or any other shape."""
    fr = sdlc.run_records
    files = {"decision.md": READY, "decisions.md": AUTOPILOT_LEDGER,
             "runs/autopilot.md": AUTOPILOT_NOTES}  # fmt: skip
    counts = fr.autonomy_counts(*_run(files))
    # D1 and D3 and D6 stood; D2 overturned; D4 open, D5 gone, D7 superseded: unread.
    assert counts["autopilot_calls"] == {"stood": 3, "overturned": 1, "unread": 3}
    plain = fr.autonomy_counts(*_run({"decision.md": READY, "decisions.md": AUTOPILOT_LEDGER}))
    assert plain["autopilot_calls"] == {"stood": 0, "overturned": 0, "unread": 0}


def test_autonomy_counts_tell_a_landing_mend_from_a_build_mend() -> None:
    """169 R4: `runs/mended` holds `<role> <n>` for a build's mend and `<role> land-<n>` for a
    landing's; a line of neither shape is skipped."""
    mended = "builder 1\napprover 2\ncode land-1\nbuilder\nreviewer round-2\n\nverifier land-x\n"
    files = {"decision.md": READY, "runs/mended": mended}
    assert sdlc.run_records.autonomy_counts(*_run(files))["mends"] == {"build": 2, "landing": 1}
    plain = sdlc.run_records.autonomy_counts(*_run({"decision.md": READY}))
    assert plain["mends"] == {"build": 0, "landing": 0}


def test_autonomy_counts_read_each_mend_cause() -> None:
    """290 R5: each build and landing mend counts under every cause its `runs/mend-causes` line
    names, `unknown` with none (a record from before), `other` for a token no cause is; a cause
    line no mend line has, and a reask's, count nothing; `roles` counts the mends by role, a
    renamed one as its name now."""
    fr = sdlc.run_records
    before = {"decision.md": READY, "runs/mended": "builder 1\nverifier 1\ncode land-1\n"}
    counts = fr.autonomy_counts(*_run(before))
    assert counts["causes"] == {"unknown": 3}, counts
    assert counts["roles"] == {"builder": 1, "arbiter": 1, "code": 1}, counts
    mixed = {
        "decision.md": READY,
        "runs/mended": "builder 1\nbuilder 1 reask\nbehaviour land-1\napprover 2\n",
        "runs/mend-causes": "builder 1 never-run,no-exit\nbuilder 1 reask red-run\n"
        "behaviour land-1 read-cited,copied\ncode 3 no-record\napprover 2 made-up,also-made-up\n",
    }
    counts = fr.autonomy_counts(*_run(mixed))
    assert counts["mends"] == {"build": 2, "landing": 1}
    # `copied` is no stop's cause since 550, and an earlier change's still counts as itself.
    assert counts["causes"] == {
        "never-run": 1, "no-exit": 1, "read-cited": 1, "copied": 1, "other": 1
    }  # fmt: skip
    assert counts["roles"] == {"builder": 1, "behaviour": 1, "approver": 1}
    plain = fr.autonomy_counts(*_run({"decision.md": READY}))
    assert (plain["causes"], plain["roles"]) == ({}, {})
    assert fr.MEND_CAUSES.as_posix() == "runs/mend-causes" and "unknown" not in fr.MEND_CAUSE_NAMES


def _never_ran_rows(*rows: tuple[str, str]) -> str:
    return "".join(
        json.dumps({"mend": m, "reply": "build/round-1.md", "cited": "x", "shape": s, "named": []})
        + "\n"
        for m, s in rows
    )


def test_autonomy_counts_split_never_ran() -> None:
    """490 R12: `never_ran` counts the never-run mends by role from `runs/mend-causes` (`RENAMED`
    applied, a record from before this change's file included), the refused citations of
    `runs/never-ran.jsonl` by shape (a name not in `NEVER_RAN_SHAPES` as `other`, a line that
    isn't JSON skipped), and the never-run mends with no line there; a reask counts in none, as
    in `causes`."""
    fr = sdlc.run_records
    files = {
        "decision.md": READY,
        "runs/mended": "builder 1\nbehaviour 1\nbehaviour land-1\ncode 2\nbuilder 1 reask\n",
        "runs/mend-causes": "builder 1 never-run,no-exit\nbehaviour 1 never-run\n"
        "behaviour land-1 never-run\ncode 2 red-run\nbuilder 1 reask never-run\n",
        "runs/never-ran.jsonl": _never_ran_rows(
            ("builder 1", "chain"), ("builder 1", "pipe"), ("behaviour 1", "cd"),
            ("behaviour 1", "made-up"), ("builder 1 reask", "alike"),
        ) + "\0 not json {\n[1, 2]\n",
    }  # fmt: skip
    counts = fr.autonomy_counts(*_run(files))
    assert counts["never_ran"] == {
        "roles": {"builder": 1, "behaviour": 2},
        "shapes": {"chain": 1, "pipe": 1, "cd": 1, "other": 1},
        "unshaped": 1,
    }, counts["never_ran"]
    assert counts["causes"]["never-run"] == 3, "the causes as before"
    older = {k: v for k, v in files.items() if k != "runs/never-ran.jsonl"}
    older["runs/mended"] += "verifier 1\n"
    older["runs/mend-causes"] += "verifier 1 never-run\n"
    counts = fr.autonomy_counts(*_run(older))
    assert counts["never_ran"] == {
        "roles": {"builder": 1, "behaviour": 2, "arbiter": 1}, "shapes": {}, "unshaped": 4,
    }  # fmt: skip
    plain = fr.autonomy_counts(*_run({"decision.md": READY}))
    assert plain["never_ran"] == {"roles": {}, "shapes": {}, "unshaped": 0}
    assert fr.NEVER_RAN.as_posix() == "runs/never-ran.jsonl"


def test_retro_autonomy_splits_never_ran(tmp_path: Path) -> None:
    """490 R13: `spurious_stops.never_ran` sums the window's never-run mends, by role and by
    shape, each commonest first (shapes tied in `NEVER_RAN_SHAPES` order), and those no line
    shapes."""
    root = _repo(tmp_path)
    _factory(root, "001-keep-one-draft", {
        "decision.md": READY, "runs/mended": "builder 1\nbehaviour 1\n",
        "runs/mend-causes": "builder 1 never-run\nbehaviour 1 never-run\n",
        "runs/never-ran.jsonl": _never_ran_rows(("builder 1", "chain"), ("behaviour 1", "cd")),
    })  # fmt: skip
    _factory(root, "002-draft-titles", {
        "decision.md": READY, "runs/mended": "behaviour 1\nbehaviour 2\n",
        "runs/mend-causes": "behaviour 1 never-run\nbehaviour 2 never-run\n",
        "runs/never-ran.jsonl": _never_ran_rows(("behaviour 1", "cd"), ("behaviour 1", "pipe")),
    })  # fmt: skip
    never = _autonomy(root)["spurious_stops"]["never_ran"]
    assert never == {
        "mends": 4, "by_role": {"behaviour": 3, "builder": 1},
        "by_shape": {"cd": 2, "pipe": 1, "chain": 1}, "unshaped": 1,
    }, never  # fmt: skip
    assert list(never["by_shape"]) == ["cd", "pipe", "chain"], "a tie in the tuple's order"


RESTS_ON_RECORD = "- CHANGE: build/round-1.evidence.md: run 2's pytest exited 1, not 0\n"
ELSEWHERE = "- CHANGE: build/round-1.md:4: the report names the wrong test\n"


def test_autonomy_counts_read_the_findings_that_rest_on_a_record() -> None:
    """642 R9: `record_findings` counts a reviewer's `- CHANGE:` lines naming an evidence record,
    across every `reviews/*/<role>.md`, never the arbiter's `verified.md`, nor a line naming
    another path; a change with none, one closed before 642 among them, counts 0."""
    fr = sdlc.run_records
    files = {
        "decision.md": READY,
        "reviews/round-1/code.md": f"VERDICT: CHANGES\n{RESTS_ON_RECORD}{ELSEWHERE}",
        "reviews/round-2/test.md": "VERDICT: CHANGES\n- CHANGE: see build/round-2.evidence.md\n",
        "reviews/land-1/code.md": f"VERDICT: CHANGES\n{ELSEWHERE}",
        "reviews/round-1/verified.md": f"- KEPT: code: C1: the record shows it\n{RESTS_ON_RECORD}",
        "build/round-1.md": RESTS_ON_RECORD,
    }
    assert fr.autonomy_counts(*_run(files))["record_findings"] == 2
    plain = fr.autonomy_counts(*_run({"decision.md": READY}))
    assert plain["record_findings"] == 0


def test_retro_autonomy_sums_the_findings_that_rest_on_a_record(tmp_path: Path) -> None:
    """642 R9: `autonomy.record_findings` sums the window's: `count`, the `changes` holding any,
    and `n`, the factory changes read; the spurious-stops line states it."""
    root = _repo(tmp_path)
    _factory(root, "001-keep-one-draft", {
        "decision.md": READY,
        "reviews/round-1/code.md": f"VERDICT: CHANGES\n{RESTS_ON_RECORD}",
        "reviews/round-1/test.md": f"VERDICT: CHANGES\n{RESTS_ON_RECORD}{ELSEWHERE}",
    })  # fmt: skip
    _factory(root, "002-draft-titles", {"decision.md": READY})
    found = _autonomy(root)["record_findings"]
    assert found == {"count": 2, "changes": 1, "n": 2}, found
    text = sdlc.retro._autonomy_text(_autonomy(root), None)
    [line] = [x for x in text.splitlines() if x.startswith("- Spurious stops:")]
    assert "review findings resting on an evidence record: 2 in 1 of 2 changes" in line, line


def test_autonomy_text_names_never_ran() -> None:
    """490 R13: the spurious-stops line adds the never-ran split by role and by shape when the
    window has a never-run mend, and reads as before with none, or in a report from before."""
    zero = {"total": 0, "changes": 0, "per_change": None, "n": 0}
    never = {"mends": 3, "by_role": {"behaviour": 2, "builder": 1},
             "by_shape": {"cd": 2, "pipe": 1}, "unshaped": 0}  # fmt: skip
    stops = {"build": 3, "landing": 0, "changes": 2, "per_change": 1.5, "n": 2,
             "by_cause": {"never-run": 3}, "by_role": {"behaviour": 2, "builder": 1},
             "never_ran": never}  # fmt: skip
    autonomy = {
        "factory": 2, "by_hand": 0, "escalations": zero,
        "asked": {"blocking": 0, "default": 0, "look": 0, "per_change": None, "n": 2},
        "kept_default": {"kept": 0, "changed": 0, "rate": None, "n": 0, "confirmed": 0,
                         "settled": 0},
        "auto_landed": {"auto": 0, "person": 0, "autopilot": 0, "shipped": 2, "share": 0.0,
                        "n": 2},
        "spurious_stops": stops,
        "looks": {"seen": 0, "checked": 0, "accepted": 0, "filed": 0, "fixed": 0,
                  "open": 0, "seen_share": None, "n": 0},
    }  # fmt: skip

    def line(a: dict) -> str:
        text = sdlc.retro._autonomy_text(a, None)
        [found] = [x for x in text.splitlines() if x.startswith("- Spurious stops:")]
        return found

    assert line(autonomy).endswith(
        "by role: behaviour 2, builder 1; never ran by role: behaviour 2, builder 1; by shape, "
        "over 3 citations: cd 2, pipe 1."
    ), line(autonomy)
    before = (
        "(1.5 per change); by cause, a mend with two counted under each: never-run 3; by role: "
    )
    none = {**stops, "never_ran": {"mends": 0, "by_role": {}, "by_shape": {}, "unshaped": 0}}
    assert line({**autonomy, "spurious_stops": none}).endswith(f"{before}behaviour 2, builder 1.")
    old = {k: v for k, v in stops.items() if k != "never_ran"}
    assert line({**autonomy, "spurious_stops": old}) == line(
        {**autonomy, "spurious_stops": none}
    ), "a report from before reads as today"
    unshaped = {**never, "by_shape": {}, "unshaped": 3}
    assert line({**autonomy, "spurious_stops": {**stops, "never_ran": unshaped}}).endswith(
        "never ran by role: behaviour 2, builder 1; by shape, over 0 citations: none."
    )


# The questions the person answered by role, round and reason (442), beside every line that is
# none: open, autopilot's, settled, superseded, confirmed, and findings.
SPLIT_LEDGER = """\
# Decisions

- [x] D1 (builder round 1, default): Page at 50? → decided: the assumed default, confirmed
  - OPTION: 50 — one screen
  - OPTION: 100 — fewer pages
  - WHY: the spec
  - REASON: spec
- [x] D2 (builder round 2, blocking): Keep 30 days? → decided: 30 days
  - REASON: policy
- [x] D3 (code round 1, default): Log it? → decided: no, never
  - REASON: scope
- [x] D4 (security round 2, blocking): Which figure? → decided: fig-v3 @ fig-v3
  - REASON: version
- [x] D5 (code round 2, blocking): Rename it? → decided: yes
  - REASON: made-up
- [x] D6 (builder round 1, blocking): Forever? → decided: no
- [x] D7 (approver round 1, look): the screenshot → decided: seen
- [x] D8 (approver round 2, look): the copy → decided: read every label
- [x] D9 (verifier round 1, default): Keep the badge? → decided: drop it
- [x] D10 (supervisor, blocking): Go on? → decided: yes
  - REASON: spec
- [ ] D11 (builder round 1, blocking): Upgrade?
  - REASON: scope
- [x] D12 (builder round 1, default): Sort? → decided by autopilot: the assumed default, confirmed
  - REASON: spec
- [x] D13 (builder round 1, default): Badge? → settled by the approver: the spec's R3 says so
  - REASON: spec
- [x] D14 (builder round 1, default): Old? → superseded by D15
  - REASON: spec
- [x] D15 (builder round 2, default): New? → decided: the assumed default, confirmed when landing
  - REASON: spec
- [ ] D16 (approver round 2, look): the colours
- [x] D17 (code round 1, finding): R2 assumes one draft → decided: seen
  - REASON: spec
"""  # noqa: E501


def test_autonomy_counts_split_the_questions_by_role_round_and_reason() -> None:
    """442 R7: each question `asked` counts (blocking answered, defaults kept or changed, looks
    seen or checked) is split by its raiser's role (`RENAMED` applied, `unknown` for a source of
    no `<role> round <N>` shape), by round (`first` or `later`) and by reason (a listed word, an
    unlisted one as `other`, `look` for a look, `unknown` for none); no other line counts."""
    fr = sdlc.run_records
    counts = fr.autonomy_counts(*_run({"decision.md": READY, "decisions.md": SPLIT_LEDGER}))
    questions = counts["blocking"]["answered"] + counts["defaults"]["kept"]
    questions += counts["defaults"]["changed"] + counts["looks"]["seen"]
    questions += counts["looks"]["checked"]
    assert questions == 10
    assert counts["asked_roles"] == {
        "builder": 3, "code": 2, "security": 1, "approver": 2, "arbiter": 1, "unknown": 1
    }  # fmt: skip
    assert counts["asked_rounds"] == {"first": 5, "later": 4, "unknown": 1}
    assert counts["asked_reasons"] == {
        "spec": 2, "policy": 1, "scope": 1, "version": 1, "other": 1, "look": 2, "unknown": 2
    }  # fmt: skip
    for split in ("asked_roles", "asked_rounds", "asked_reasons"):
        assert sum(counts[split].values()) == questions, split
    assert fr.QUESTION_REASONS == ("spec", "policy", "scope", "version")


LOOK_MARKS_LEDGER = """# Decisions

- [x] D1 (approver round 1, look): old one → decided: seen
- [x] D2 (approver round 1, look): old two → decided: checked it at 390px
- [x] D3 (approver round 2, look): new one → decided: accepted as built
  - RISK: low: it reads flat
- [x] D4 (approver round 2, look): new two → decided: file as seed: Word the empty state
  - RISK: low: a blank page
- [x] D5 (approver round 2, look): new three → decided: file as bug: high: src/a.py: It breaks
- [x] D6 (approver round 2, look): new four → decided: fix: widen the list
- [ ] D7 (approver round 2, look): still open
- [x] D8 (approver round 1, look): autopilot's → decided by autopilot: seen
"""


def test_look_marks_old_and_new_are_counted() -> None:
    """465 R13: a look is counted by its mark, `seen` and `checked` for a ledger's old answers,
    `accepted`, `filed` and `fixed` for the new ones, `autopilot` apart; `asked` sums every mark
    but `open` and `autopilot`, and the retrospective's figures name each."""
    fr = sdlc.run_records
    counts = fr.autonomy_counts(*_run({"decision.md": READY, "decisions.md": LOOK_MARKS_LEDGER}))
    assert counts["looks"] == {"seen": 1, "checked": 1, "accepted": 1, "filed": 2, "fixed": 1,
                               "open": 1, "autopilot": 1}, counts["looks"]  # fmt: skip
    assert counts["asked_reasons"] == {"look": 6}, counts["asked_reasons"]
    assert fr.LOOK_ASKED == ("seen", "checked", "accepted", "filed", "fixed")


def test_autonomy_counts_read_an_old_ledger_as_before() -> None:
    """442 R8: a ledger with no reason line gives every existing key as before, and each of its
    questions counts under reason `unknown` (a look under `look`)."""
    fr = sdlc.run_records
    # AUTOPILOT_LEDGER: D2 answered, D3 and D6 changed; LEDGER: D7 answered, D1 kept, D3
    # changed, D9 seen, D10 checked (`test_autonomy_counts_read_each_ledger_answer_by_its_mark`).
    for ledger, reasons, existing in (
        (AUTOPILOT_LEDGER, {"unknown": 3},
         {"blocking": {"answered": 1, "open": 0, "autopilot": 0},
          "defaults": {"kept": 0, "changed": 2, "confirmed": 0, "settled": 0, "superseded": 1,
                       "open": 0, "autopilot": 1}}),
        (LEDGER, {"look": 2, "unknown": 3},
         {"blocking": {"answered": 1, "open": 1, "autopilot": 0},
          "looks": {"seen": 1, "checked": 1, "accepted": 0, "filed": 0, "fixed": 0, "open": 1,
                    "autopilot": 0}}),
    ):  # fmt: skip
        counts = fr.autonomy_counts(*_run({"decision.md": READY, "decisions.md": ledger}))
        assert {k: counts[k] for k in existing} == existing
        assert counts["asked_reasons"] == reasons
    old = fr.autonomy_counts(*_run({"decision.md": READY, "decisions.md": LEDGER}))
    new = fr.autonomy_counts(*_run({"decision.md": READY, "decisions.md": LEDGER.replace(
        "- [x] D7 (builder round 1, blocking): Forever or 30 days? → decided: 30 days\n",
        "- [x] D7 (builder round 1, blocking): Forever or 30 days? → decided: 30 days\n"
        "  - REASON: policy\n")}))  # fmt: skip
    split = ("asked_roles", "asked_rounds", "asked_reasons")
    assert {k: v for k, v in old.items() if k not in split} == {
        k: v for k, v in new.items() if k not in split
    }


# ---------------------------------------------------------------- where specs fail (240)

SPEC_DRAFT = "# Spec\n\n## Requirements\n\nR1. One.\n\nR7. A paid eval run passes.\n"
ESCALATE_R7 = (
    "DECISION: ESCALATE\n\n- ESCALATED: gate: R7 has no test the repo can run\n"
    "- ESCALATED: D2: the retention call\n"
)
ESCALATE_AGAIN = (
    "DECISION: ESCALATE\n\n- ESCALATED: look: the screenshot\n\n## Reconsider the approach\n\n"
    "R7 needs a person; rewrite it.\n"
)
SPEC_RUN = {
    "decision.md": ESCALATE_AGAIN,
    "decision-1.md": ESCALATE_R7,
    "decisions.md": (
        "# Decisions\n\n- [x] R1 (person, revise): split R2\n"
        "- [x] R2 (person, revise): name the model\n"
        "- [x] R3 (person, restart): start over\n"
    ),
    "runs/spec-draft.md": SPEC_DRAFT,
    "runs/spec-writer.sessions": "s1\n",
    "runs/costs.jsonl": (
        '{"session": "s1", "role": "spec-writer", "model": "model-s"}\n'
        '{"session": "b1", "role": "builder", "model": "model-b"}\nnot json\n'
    ),
    "build/round-1.md": "Built.\n\n- UNTESTABLE: R7: needs a paid eval run\n",
    "build/round-1.gate.md": "- UNTESTABLE: R9: never a builder report\n",
    "build/round-3.md": "Built again.\n- UNTESTABLE: R7: still a paid run\n- UNTESTABLE: none\n",
    "build/round-3.restart.md": "RESTART: decision-1.md\n",
}


def test_spec_counts_reads_a_runs_records() -> None:
    """240 R3: what a run left about its spec, every field from the caller's reads; None for a
    folder with no draft, spec-writer session or decision."""
    fr = sdlc.run_records
    assert fr.spec_counts(*_run({"intent.md": "# 001\n", "spec.md": "# Spec\n"})) is None
    counts = fr.spec_counts(*_run(SPEC_RUN))
    assert counts["draft"] == SPEC_DRAFT and counts["writer"] is True
    assert counts["models"] == ["model-s"]
    assert counts["revisions"] == 2
    assert counts["untestable"] == ["R7"], "two runs naming R7 are one requirement"
    assert counts["restarts"] == ["decision-1.md"]
    assert [(d["rel"], d["escalate"]) for d in counts["decisions"]] == [
        ("decision.md", True), ("decision-1.md", True)
    ]  # fmt: skip
    current, archived = (d["said"] for d in counts["decisions"])
    assert "the screenshot" in current and "R7 needs a person" in current
    assert "R7 has no test" in archived and "retention" not in archived, "a D<n> line isn't said"
    hand = fr.spec_counts(*_run({"decision.md": "nothing to read\n"}))
    assert hand["draft"] is None and hand["writer"] is False and hand["models"] == []
    assert hand["revisions"] is None and hand["decisions"][0]["escalate"] is False
    assert fr.spec_counts(lambda rel: 1 / 0, lambda rel: "") is None, "never raises"


def test_history_gives_what_close_would_have(tmp_path: Path, monkeypatch) -> None:
    """240 R8: a change closed with no `Sdlc-Spec` has its figures worked out from its own commit,
    equal to the line close writes for it from its branch; one with the line is read from it."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    root = _repo(tmp_path)
    spec = SPEC_DRAFT.replace("R1. One.", "R1. One, and more.")
    files = {**SPEC_RUN, "spec.md": spec}
    _factory(root, "001-keep-one-draft", files)
    own = _git(root, "rev-parse", "HEAD^")
    _git(root, "branch", "001-keep-one-draft", own)
    _, lines = sdlc.closing.measure_change(root, "001-keep-one-draft", sdlc.load_config(root)[0])
    [line] = [ln for ln in lines if ln.startswith("Sdlc-Spec:")]
    _git(root, "branch", "-D", "001-keep-one-draft")
    closed = sdlc.metrics.parse_trailers(line)["spec"]
    assert closed["drift"] == 2 and closed["escalations_cited"] == 2, closed
    _factory(root, "002-draft-titles", files, trailers=(line,))
    rows = sdlc.retro.spec_view(root, sdlc.closed_changes(root, None, "main"))["changes"]
    assert rows == [
        {"name": "001-keep-one-draft", "source": "history", **closed},
        {"name": "002-draft-titles", "source": "trailer", **closed},
    ]  # fmt: skip


def test_spec_view_reads_a_hand_specs_drift_from_history(tmp_path: Path) -> None:
    """307 R10: a hand spec closed with no `Sdlc-Spec` gets, from its own commit, the drift its
    `spec_hash:` blob gives (`hand_spec_counts()`), 0 when it is the landed spec; one with no
    `spec_hash:` keeps `requirements` and `model` alone; one the factory built (D1) gets its
    drift beside the run's own fields. Each landed with no `plan.md`, so `plan` is 0 (597 R13)."""
    root = _repo(tmp_path)
    landed = SPEC_DRAFT.replace("R1. One.", "R1. One, and more.")
    approved = tmp_path / "approved.md"
    approved.write_text(SPEC_DRAFT, encoding="utf-8")
    drifted = _git(root, "hash-object", "-w", str(approved))
    approved.write_text(landed, encoding="utf-8")
    same = _git(root, "hash-object", "-w", str(approved))
    marks = (("001-drifted", drifted), ("002-same", same), ("003-unmarked", None),
             ("004-built", drifted))  # fmt: skip
    for name, hashed in marks:
        nid, slug = name.split("-", 1)
        text = INTENT.format(id=nid, slug=slug, tier=2, impact="patch", created="2026-10-01",
                             title=slug)  # fmt: skip
        if hashed:
            text = text.replace("idea:\n", f"idea:\nspec_hash: {hashed}\n", 1)
        texts = {f".sdlc/work/{name}/spec.md": landed}
        if name == "004-built":
            texts[f".sdlc/work/{name}/decision.md"] = "DECISION: READY\n\nShip it.\n"
        _close(root, name, tier=2, intent=text, texts=texts)
    rows = sdlc.retro.spec_view(root, sdlc.closed_changes(root, None, "main"))["changes"]
    assert rows == [
        {"name": "001-drifted", "source": "history", "requirements": 2, "model": "hand",
         "drift": 2, "drift_reqs": 1, "drift_ids": "R1", "plan": 0},
        {"name": "002-same", "source": "history", "requirements": 2, "model": "hand",
         "drift": 0, "drift_reqs": 0, "plan": 0},
        {"name": "003-unmarked", "source": "history", "requirements": 2, "model": "hand",
         "plan": 0},
        {"name": "004-built", "source": "history", "requirements": 2, "model": "hand",
         "drift": 2, "drift_reqs": 1, "drift_ids": "R1", "untestable": 0, "escalations": 0,
         "escalations_cited": 0, "restarts": 0, "restarts_cited": 0, "plan": 0},
    ]  # fmt: skip


def _spec_trailer(**fields) -> str:
    return "Sdlc-Spec: " + " ".join(f"{k}={v}" for k, v in fields.items())


FAILED_EVERYWHERE = {
    "requirements": 12, "model": "model-a", "revisions": 0, "drift": 6, "drift_reqs": 1,
    "drift_ids": "R2", "untestable": 1, "escalations": 2, "escalations_cited": 1, "restarts": 1,
    "restarts_cited": 1,
}  # fmt: skip
REVISED_ONLY = {
    **FAILED_EVERYWHERE, "requirements": 3, "revisions": 1, "drift": 0, "drift_reqs": 0,
    "untestable": 0, "escalations": 0, "escalations_cited": 0, "restarts": 0, "restarts_cited": 0,
}  # fmt: skip
REVISED_ONLY.pop("drift_ids")


def _spec_window(root: Path) -> None:
    _close(root, "001-keep-one-draft", tier=2, trailers=(_spec_trailer(**REVISED_ONLY),))
    _close(root, "002-draft-titles", tier=2, trailers=(_spec_trailer(**FAILED_EVERYWHERE),))
    _close(root, "003-draft-dates", tier=2,
           trailers=(_spec_trailer(requirements=4, model="hand"),))  # fmt: skip
    _close(root, "004-draft-tags", tier=1)
    _close(root, "005-draft-notes", tier=2)


def test_spec_figures_by_group(tmp_path: Path) -> None:
    """240 R9: each group's `n` and each figure's own `n`, a share or median null where that `n`
    is 0; `where` by point; the change with no spec under `missing_because`; a Tier 1 nowhere."""
    root = _repo(tmp_path)
    _spec_window(root)
    view = _retro(root)["spec"]
    assert (view["n"], view["from_history"]) == (3, 0)
    assert view["missing_because"] == {"no spec.md": 1}
    assert view["where"] == {"at_yes": 1, "in_build": 1, "after_yes": 1, "n": 3}
    model = view["by_model"]["model-a"]
    assert model["n"] == 2
    for figure in ("revised", "drifted", "untestable", "escalated", "restarted"):
        assert model[figure] == {"share": 0.5, "n": 2}, figure
    assert model["drift_median"] == {"median": 3, "n": 2}
    hand = view["by_model"]["hand"]
    assert hand["n"] == 1 and hand["revised"] == {"share": None, "n": 0}
    assert hand["drift_median"] == {"median": None, "n": 0}
    band = view["by_band"]["1-5"]
    assert band["n"] == 2 and band["revised"] == {"share": 1.0, "n": 1}
    assert view["by_band"]["11-20"]["n"] == 1 and set(view["by_band"]) == {"1-5", "11-20"}
    assert view["by_tier"]["2"]["n"] == 3 and set(view["by_tier"]) == {"2"}
    assert [r["name"] for r in view["changes"]] == [
        "001-keep-one-draft", "002-draft-titles", "003-draft-dates"
    ]  # fmt: skip
    lean = sdlc.retro._lean_out(_retro(root), metrics=False)["spec"]
    assert "changes" not in lean and lean["by_model"] == view["by_model"]


def test_the_report_shows_spec_figures(tmp_path: Path) -> None:
    """240 R10: Quality has the Specs paragraph with its tables and coverage; with no Tier 2
    change closed, it says so."""
    root = _repo(tmp_path)
    _spec_window(root)
    quality = _part(_report(root), "Quality")
    assert "Specs:" in quality and "| Model |" in quality and "| Requirements |" in quality
    assert "3 Tier 2 changes, 0 of them from history; 1 missing (no spec.md: 1)" in quality
    none = tmp_path / "none"
    none.mkdir()
    root = _repo(none)
    _close(root, "001-keep-one-draft")
    assert "Not measured: no Tier 2 change closed" in _part(_report(root), "Quality")


def _factory(root: Path, name: str, files: dict[str, str], **kw) -> None:
    """A factory change closed with `files` in its folder, `{rel: text}`, as its run left them."""
    _close(root, name, tier=2, texts={f".sdlc/work/{name}/{r}": t for r, t in files.items()}, **kw)


def _autonomy(root: Path) -> dict:
    return _retro(root)["autonomy"]


def test_retro_autonomy_leaves_hand_built_changes_out(tmp_path: Path) -> None:
    """169 R6: a window of changes built by hand has no factory figure: every `n` 0 and every rate
    or per-change figure null, never 0."""
    root = _repo(tmp_path)
    _close(root, "001-keep-one-draft")
    _close(root, "002-draft-titles", texts={".sdlc/work/002-draft-titles/findings.md": "# F\n"})
    out = _autonomy(root)
    assert (out["factory"], out["by_hand"]) == (0, 2)
    figures = [v for v in out.values() if isinstance(v, dict)]
    assert figures and all(f["n"] == 0 for f in figures), out
    nulls = ("per_change", "rate", "share", "seen_share")
    assert all(f[k] is None for f in figures for k in nulls if k in f), out
    assert out["overturned"] == {
        "count": None, "n": 0, "rate": None, "unmeasured": sdlc.retro.OVERTURNED
    }  # fmt: skip


def test_auto_landed_counts_autopilot_apart(tmp_path: Path) -> None:
    """216 R3, R23: a change autopilot landed is counted as `autopilot`, apart from `auto` and
    `person`, and its `→ decided by autopilot:` lines are neither the person's answers nor kept
    or changed defaults: `asked` and `kept_default` count none of them."""
    root = _repo(tmp_path)
    ledger = (
        "# Decisions\n\n"
        "- [x] D1 (builder round 1, default): Page at 50? → decided by autopilot: the assumed "
        "default, confirmed\n"
        "- [x] D2 (builder round 1, blocking): Keep 30 days? → decided by autopilot: 30 days\n"
    )
    _factory(root, "001-keep-one-draft", {"decision.md": READY, "decisions.md": ledger},
             own=("Sdlc-Landed: by=autopilot",))  # fmt: skip
    _factory(root, "002-draft-titles", {"decision.md": READY}, own=("Sdlc-Landed: by=auto",))
    out = _autonomy(root)
    assert out["auto_landed"] == {
        "auto": 1, "person": 0, "autopilot": 1, "shipped": 0, "share": 0.5, "n": 2
    }  # fmt: skip
    assert (out["asked"]["blocking"], out["asked"]["default"]) == (0, 0)
    assert (out["kept_default"]["kept"], out["kept_default"]["changed"]) == (0, 0)
    counts = sdlc.run_records.autonomy_counts(*_run({"decision.md": READY,
                                                        "decisions.md": ledger}))  # fmt: skip
    assert counts["defaults"]["autopilot"] == 1 and counts["blocking"]["autopilot"] == 1
    assert counts["defaults"]["changed"] == 0 and counts["blocking"]["answered"] == 0


def test_retro_autonomy_counts_autopilot_overturns(tmp_path: Path) -> None:
    """307 R12: autopilot's calls the person overturned, summed over the window's factory
    changes, the rate over stood and overturned, unread apart; null with none, and the record
    no run leaves named under `missing`. The approver's `overturned` is as before (R13)."""
    root = _repo(tmp_path)
    notes = (
        "# Autopilot\n\n"
        "- 2026-12-04T01:00:00Z decided by autopilot: D1 (default): 50\n"
        "- 2026-12-04T01:00:01Z decided by autopilot: D2 (blocking): 30 days\n"
        "- 2026-12-04T01:00:02Z decided by autopilot: D3 (default): by date\n"
    )
    ledger = (
        "# Decisions\n\n"
        "- [x] D1 (builder round 1, default): Page at 50? → decided by autopilot: 50\n"
        "- [x] D2 (builder round 1, blocking): Keep 30 days? → decided: forever\n"
    )
    _factory(root, "001-keep-one-draft", {"decision.md": READY, "decisions.md": ledger,
             "runs/autopilot.md": notes}, own=("Sdlc-Landed: by=autopilot",))  # fmt: skip
    _factory(root, "002-draft-titles", {"decision.md": READY})
    out = _autonomy(root)
    assert out["autopilot_overturned"] == {
        "overturned": 1, "stood": 1, "n": 2, "rate": 0.5, "unread": 1,
        "missing": sdlc.retro.AUTOPILOT_OVERTURN_MISSING,
    }  # fmt: skip
    assert "no record names the call it reverses" in sdlc.retro.AUTOPILOT_OVERTURN_MISSING
    assert out["overturned"] == {
        "count": None, "n": 0, "rate": None, "unmeasured": sdlc.retro.OVERTURNED
    }  # fmt: skip

    (tmp_path / "b").mkdir()
    empty = _repo(tmp_path / "b")
    _factory(empty, "001-keep-one-draft", {"decision.md": READY})
    none = _autonomy(empty)["autopilot_overturned"]
    assert (none["n"], none["rate"], none["overturned"]) == (0, None, 0)


def test_autonomy_text_names_autopilot_overturns() -> None:
    """307 R14: *Autonomy* has a line for autopilot's calls the person overturned, with its `n`,
    and `—` for a rate with none; a report from before the figure has no line."""
    zero = {"total": 0, "changes": 0, "per_change": None, "n": 0}
    autonomy = {
        "factory": 2, "by_hand": 0, "escalations": zero,
        "asked": {"blocking": 0, "default": 0, "look": 0, "per_change": None, "n": 2},
        "kept_default": {"kept": 0, "changed": 0, "rate": None, "n": 0, "confirmed": 0,
                         "settled": 0},
        "auto_landed": {"auto": 0, "person": 0, "autopilot": 2, "shipped": 0, "share": 0.0,
                        "n": 2},
        "spurious_stops": {"build": 0, "landing": 0, "changes": 0, "per_change": None, "n": 2},
        "looks": {"seen": 0, "checked": 0, "accepted": 0, "filed": 0, "fixed": 0,
                  "open": 0, "seen_share": None, "n": 0},
        "autopilot_overturned": {"overturned": 1, "stood": 3, "n": 4, "rate": 0.25, "unread": 2,
                                 "missing": "x"},
    }  # fmt: skip

    def line(a: dict) -> list[str]:
        text = sdlc.retro._autonomy_text(a, None)
        return [x for x in text.splitlines() if x.startswith("- Autopilot's calls overturned:")]

    assert line(autonomy) == [
        "- Autopilot's calls overturned: 1 of 4 (rate 0.25); stood 3, unread 2."
    ]
    empty = {"overturned": 0, "stood": 0, "n": 0, "rate": None, "unread": 0, "missing": "x"}
    assert line({**autonomy, "autopilot_overturned": empty}) == [
        "- Autopilot's calls overturned: 0 of 0 (rate —); stood 0, unread 0."
    ]
    old = {k: v for k, v in autonomy.items() if k != "autopilot_overturned"}
    assert line(old) == []


def test_retro_autonomy_counts_auto_landed_from_the_change_commit(tmp_path: Path) -> None:
    """169 R7, R16: `Sdlc-Landed` on the change's own commit says who landed it; one on the
    `Close` commit alone is a change shipped by hand. Escalations, asks and mends add up over the
    factory changes only, and retro writes nothing."""
    root = _repo(tmp_path)
    _factory(root, "001-keep-one-draft", {"decision.md": READY}, own=("Sdlc-Landed: by=auto",))
    _factory(root, "002-draft-titles", {"decision.md": ESCALATE, "decision-1.md": ESCALATE,
             "decisions.md": LEDGER, "runs/mended": "builder 1\ncode land-1\n"},
             own=("Sdlc-Landed: by=person unreviewed=0",))  # fmt: skip
    _factory(root, "003-draft-dates", {"decision.md": READY}, trailers=("Sdlc-Landed: by=auto",))
    _close(root, "004-by-hand")
    before = _state(root)
    out = _autonomy(root)
    assert _state(root) == before
    assert (out["factory"], out["by_hand"]) == (3, 1)
    assert out["auto_landed"] == {
        "auto": 1, "person": 1, "autopilot": 0, "shipped": 1, "share": 0.33, "n": 3
    }  # fmt: skip
    assert out["escalations"] == {"total": 2, "changes": 1, "per_change": 0.67, "n": 3}
    assert out["spurious_stops"] == {
        "build": 1, "landing": 1, "changes": 1, "per_change": 0.67, "n": 3,
        "by_cause": {"unknown": 2}, "by_role": {"builder": 1, "code": 1},
        "never_ran": {"mends": 0, "by_role": {}, "by_shape": {}, "unshaped": 0},
    }  # fmt: skip
    assert out["asked"] == {"blocking": 1, "default": 2, "look": 2, "per_change": 1.67, "n": 3,
                            "missing_because": {"built by hand": 1}, "questions": 5,
                            "by_role": {"builder": 3, "approver": 2}, "by_round": {"first": 5},
                            "by_reason": {"look": 2, "unknown": 3}}  # fmt: skip
    assert out["looks"] == {
        "seen": 1,
        "checked": 1,
        "accepted": 0,
        "filed": 0,
        "fixed": 0,
        "open": 1,
        "seen_share": 0.5,
        "n": 2,
    }


def test_retro_autonomy_names_stops_by_cause(tmp_path: Path) -> None:
    """290 R6: `spurious_stops` sums each change's causes and roles over the window, commonest
    first, ties in `MEND_CAUSE_NAMES` order and `unknown` last; its other figures are as before."""
    root = _repo(tmp_path)
    _factory(root, "001-keep-one-draft", {
        "decision.md": READY, "runs/mended": "builder 1\nbehaviour land-1\n",
        "runs/mend-causes": "builder 1 red-run,never-run\nbehaviour land-1 read-cited\n",
    })  # fmt: skip
    _factory(root, "002-draft-titles", {"decision.md": READY, "runs/mended": "builder 1\n",
             "runs/mend-causes": "builder 1 red-run\n"})  # fmt: skip
    _factory(root, "003-draft-dates", {"decision.md": READY, "runs/mended": "code 1\ncode 2\n"})
    stops = _autonomy(root)["spurious_stops"]
    assert (stops["build"], stops["landing"], stops["changes"], stops["n"]) == (4, 1, 3, 3)
    assert list(stops["by_cause"].items()) == [
        ("red-run", 2), ("read-cited", 1), ("never-run", 1), ("unknown", 2)
    ]  # fmt: skip
    assert list(stops["by_role"].items()) == [("builder", 2), ("code", 2), ("behaviour", 1)]


def test_autonomy_text_names_stops_by_cause() -> None:
    """290 R7: the spurious-stops line names the causes as `by_cause` orders them, saying a mend
    with two causes counts under each, then the roles; with no mends it has neither clause."""
    zero = {"total": 0, "changes": 0, "per_change": None, "n": 0}
    stops = {"build": 3, "landing": 1, "changes": 2, "per_change": 2.0, "n": 2,
             "by_cause": {"never-run": 2, "red-run": 2, "unknown": 3},
             "by_role": {"builder": 3, "behaviour": 1}}  # fmt: skip
    autonomy = {
        "factory": 2, "by_hand": 0, "escalations": zero,
        "asked": {"blocking": 0, "default": 0, "look": 0, "per_change": None, "n": 2},
        "kept_default": {"kept": 0, "changed": 0, "rate": None, "n": 0, "confirmed": 0,
                         "settled": 0},
        "auto_landed": {"auto": 0, "person": 0, "autopilot": 0, "shipped": 2, "share": 0.0,
                        "n": 2},
        "spurious_stops": stops,
        "looks": {"seen": 0, "checked": 0, "accepted": 0, "filed": 0, "fixed": 0,
                  "open": 0, "seen_share": None, "n": 0},
    }  # fmt: skip
    text = sdlc.retro._autonomy_text(autonomy, None)
    [line] = [x for x in text.splitlines() if x.startswith("- Spurious stops:")]
    assert line.endswith(
        "(2 per change); by cause, a mend with two counted under each: never-run 2, red-run 2, "
        "unknown 3; by role: builder 3, behaviour 1."
    ), line
    none = {**stops, "build": 0, "landing": 0, "changes": 0, "by_cause": {}, "by_role": {}}
    text = sdlc.retro._autonomy_text({**autonomy, "spurious_stops": none}, None)
    [line] = [x for x in text.splitlines() if x.startswith("- Spurious stops:")]
    assert "by cause" not in line and "by role" not in line and line.endswith("change)."), line
    old = {k: v for k, v in stops.items() if not k.startswith("by_")}
    sdlc.retro._autonomy_text({**autonomy, "spurious_stops": old}, None)  # a report from before


def test_retro_autonomy_splits_the_questions(tmp_path: Path) -> None:
    """442 R9: `asked` sums each factory change's split by role, round and reason over the
    window, each summing to `questions` (`blocking + default + look`), commonest first with
    `unknown` last; its other keys are as before, and with no factory change each split is
    empty, `questions` 0 and `per_change` null."""
    root = _repo(tmp_path)
    _factory(root, "001-keep-one-draft", {"decision.md": READY, "decisions.md": SPLIT_LEDGER})
    _factory(root, "002-draft-titles", {"decision.md": READY, "decisions.md": LEDGER})
    _close(root, "003-by-hand")
    asked = _autonomy(root)["asked"]
    assert (asked["blocking"], asked["default"], asked["look"], asked["n"]) == (6, 5, 4, 2)
    assert asked["per_change"] == 7.5 and asked["missing_because"] == {"built by hand": 1}
    assert asked["questions"] == 15
    assert list(asked["by_role"].items()) == [
        ("builder", 6), ("approver", 4), ("code", 2), ("arbiter", 1), ("security", 1),
        ("unknown", 1),
    ]  # fmt: skip
    assert list(asked["by_round"].items()) == [("first", 10), ("later", 4), ("unknown", 1)]
    assert list(asked["by_reason"].items()) == [
        ("look", 4), ("spec", 2), ("policy", 1), ("scope", 1), ("version", 1), ("other", 1),
        ("unknown", 5),
    ]  # fmt: skip
    for split in ("by_role", "by_round", "by_reason"):
        assert sum(asked[split].values()) == asked["questions"], split

    (tmp_path / "b").mkdir()
    hand = _repo(tmp_path / "b")
    _close(hand, "001-keep-one-draft")
    none = _autonomy(hand)["asked"]
    assert (none["questions"], none["by_role"], none["by_round"], none["by_reason"]) == (
        0, {}, {}, {}
    )  # fmt: skip
    assert none["per_change"] is None


def test_autonomy_text_names_questions_by_role_and_reason() -> None:
    """442 R10: *Autonomy* says the questions by role, round and reason right after *Questions
    answered*, over `questions`; no line with none, or for a report from before the split."""
    zero = {"total": 0, "changes": 0, "per_change": None, "n": 0}
    asked = {"blocking": 2, "default": 1, "look": 1, "per_change": 2.0, "n": 2, "questions": 4,
             "by_role": {"builder": 3, "approver": 1}, "by_round": {"first": 3, "later": 1},
             "by_reason": {"spec": 2, "look": 1, "unknown": 1}}  # fmt: skip
    autonomy = {
        "factory": 2, "by_hand": 0, "escalations": zero, "asked": asked,
        "kept_default": {"kept": 0, "changed": 0, "rate": None, "n": 0, "confirmed": 0,
                         "settled": 0},
        "auto_landed": {"auto": 0, "person": 0, "autopilot": 0, "shipped": 2, "share": 0.0,
                        "n": 2},
        "spurious_stops": {"build": 0, "landing": 0, "changes": 0, "per_change": None, "n": 2},
        "looks": {"seen": 1, "checked": 0, "accepted": 0, "filed": 0, "fixed": 0,
                  "open": 0, "seen_share": 1.0, "n": 1},
    }  # fmt: skip

    def lines(a: dict) -> list[str]:
        return sdlc.retro._autonomy_text(a, None).splitlines()

    shown = lines(autonomy)
    at = next(i for i, x in enumerate(shown) if x.startswith("- Questions answered:"))
    assert shown[at + 1] == (
        "- Questions by role: builder 3, approver 1; by round: first 3, later 1; by reason: "
        "spec 2, look 1, unknown 1 (over 4 questions)."
    )
    empty = {**asked, "blocking": 0, "default": 0, "look": 0, "questions": 0, "by_role": {},
             "by_round": {}, "by_reason": {}}  # fmt: skip
    old = {k: v for k, v in asked.items()
           if k not in ("questions", "by_role", "by_round", "by_reason")}  # fmt: skip
    for a in (empty, old):
        assert not [x for x in lines({**autonomy, "asked": a}) if "Questions by role" in x]


def test_retro_autonomy_rates_kept_defaults_without_the_landings_yes(tmp_path: Path) -> None:
    """169 R8 (R3 through `retro()`): the kept-default rate is kept over kept and changed; the
    landing's confirmation and the approver's settled calls sit beside it."""
    root = _repo(tmp_path)
    _factory(root, "001-keep-one-draft", {"decision.md": READY, "decisions.md": LEDGER})
    kept = _autonomy(root)["kept_default"]
    assert kept == {"kept": 1, "changed": 1, "rate": 0.5, "n": 2, "confirmed": 1, "settled": 1}
    # Nit 2026-11-19-20: with confirmed and settled lines outnumbering the rest, the rate's
    # denominator is still kept and changed alone: 2 of 3, never 2 of 8 or 2 of 5.
    _factory(root, "002-draft-titles", {"decision.md": READY, "decisions.md": MORE_CONFIRMED})
    kept = _autonomy(root)["kept_default"]
    assert kept == {"kept": 2, "changed": 1, "rate": 0.67, "n": 3, "confirmed": 3, "settled": 2}


MORE_CONFIRMED = """\
# Decisions

- [x] D1 (builder round 1, default): Page at 50? → decided: the assumed default, confirmed
- [x] D2 (builder round 1, default): Keep 30 days? → decided: the assumed default, confirmed when landing
- [x] D3 (builder round 1, default): Sort by date? → decided: the assumed default, confirmed when landing
- [x] D4 (builder round 2, default): Badge? → settled by the approver: the spec's R3 says so
"""  # noqa: E501


def test_retro_autonomy_says_a_decision_it_cannot_read(tmp_path: Path) -> None:
    """169 R5, R16: a decision with no answer the script reads leaves its change out of the
    escalations' `n`, and is a problem naming the change and the file, never zero escalations."""
    root = _repo(tmp_path)
    _factory(root, "001-keep-one-draft", {"decision.md": ESCALATE})
    _factory(root, "002-draft-titles", {"decision.md": READY, "decision-1.md": "no answer\n"})
    before = _state(root)
    out = _retro(root)
    assert _state(root) == before
    assert out["autonomy"]["escalations"] == {"total": 1, "changes": 1, "per_change": 1.0, "n": 1}
    said = [p for p in out["problems"] if "002-draft-titles" in p]
    assert said and "decision-1.md" in said[0], out["problems"]


def test_retro_says_what_autonomy_cannot_count(tmp_path: Path) -> None:
    """169 R9, 693 R18: a window of changes from before 693, whose ledgers carry neither mark a
    person's landing or decide writes on a settled call, and a stop that cleared by itself, leave
    no record, so both are listed as unmeasured with what would record them, and `overturned`
    has no count, never 0."""
    root = _repo(tmp_path)
    _factory(root, "001-keep-one-draft", {"decision.md": READY, "decisions.md": LEDGER})
    out = _retro(root)
    signals = {u["signal"]: u for u in out["unmeasured"]}
    for signal in ("an approver's settled call the person overturned",
                   "a factory stop that cleared with nothing changed"):  # fmt: skip
        assert signal in signals and signals[signal]["needs"], signals
    over = out["autonomy"]["overturned"]
    assert over["count"] is None and over["n"] == 0 and over["unmeasured"]
    assert over["rate"] is None


MARKED_LEDGER = (
    "# Decisions\n\n"
    "- [x] D1 (builder round 1, default): Page at 50? → settled by the approver: spec R4\n"
    f"{sdlc.run_records.SHOWN_AT_LANDING}\n"
    "- [x] D2 (code round 1, default): Log it? → settled by the approver: spec R5\n"
    "- [x] D3 (security round 1, default): Redact it? → decided: keep it\n"
    "  - OPTION: redact — safer\n"
    "  - OVERTURNED: spec R2 says redact\n"
    "- [x] D4 (builder round 1, default): Sort? → decided: the assumed default, confirmed\n"
    "- [x] D5 (builder round 1, default): Trim? → decided: by title\n"
)


def test_autonomy_counts_reads_the_settled_calls_marks() -> None:
    """693 R17: `settled_calls` counts the settled lines a person's landing yes marked shown, plus
    the overturned ones, over which it counts those overturned; an overturned line counts in
    neither `defaults.changed` nor `defaults.settled`, nor in what the person was asked; and
    `defaults_settled` still counts it, since the approver did settle it."""
    files = {"decision.md": READY, "decisions.md": MARKED_LEDGER}
    counts = sdlc.run_records.autonomy_counts(*_run(files))
    assert counts["settled_calls"] == {"shown": 2, "overturned": 1}, counts
    assert (counts["defaults"]["settled"], counts["defaults"]["changed"]) == (2, 1), counts
    assert counts["defaults"]["kept"] == 1, counts
    assert sum(counts["asked_roles"].values()) == 2, "D4 kept and D5 changed alone"
    assert sdlc.run_records.run_counts(*_run(files))["defaults_settled"] == 3
    old = sdlc.run_records.autonomy_counts(*_run({"decision.md": READY, "decisions.md": LEDGER}))
    assert old["settled_calls"] == {"shown": 0, "overturned": 0}, old


def test_retro_counts_the_settled_calls_overturned(tmp_path: Path) -> None:
    """693 R18: `overturned` sums `settled_calls` over the window's factory changes, its rate
    over the calls shown, and the signal is no longer among the unmeasured; *Autonomy* says it."""
    root = _repo(tmp_path)
    _factory(root, "001-keep-one-draft", {"decision.md": READY, "decisions.md": MARKED_LEDGER})
    _factory(root, "002-draft-titles", {"decision.md": READY, "decisions.md": LEDGER})
    out = _retro(root)
    assert out["autonomy"]["overturned"] == {
        "count": 1, "n": 2, "rate": 0.5, "unmeasured": None
    }, out["autonomy"]  # fmt: skip
    assert sdlc.retro.OVERTURNED not in [u["signal"] for u in out["unmeasured"]]
    text = sdlc.retro._autonomy_text(out["autonomy"], None)
    assert "- Settled calls overturned: 1 of 2 (rate 0.5)." in text, text


def test_a_window_from_before_the_marks_never_reads_zero_overturned(tmp_path: Path) -> None:
    """693 R18: a window whose changes landed before 693, with ledgers and `Close` commits as they
    are now, reads `overturned` as unmeasured, never as a count of 0, and says so."""
    root = _repo(tmp_path)
    settled = LEDGER + "- [x] D9 (code round 1, default): Log it? → settled by the approver: R5\n"
    _factory(root, "001-keep-one-draft", {"decision.md": READY, "decisions.md": settled},
             own=("Sdlc-Landed: by=person",))  # fmt: skip
    over = _autonomy(root)["overturned"]
    assert over["count"] is None and over["count"] != 0 and over["n"] == 0, over
    text = sdlc.retro._autonomy_text(_autonomy(root), None)
    assert f"- Settled calls overturned: unmeasured ({sdlc.retro.OVERTURNED_NEEDS})." in text, text


# ---------------------------------------------------------------- the trust band (170)

FULL_TOTALS = "Sdlc-Totals: elapsed=10 agent=5 response=2 away=0 blocked=0 stops=1 tools=3 words=4"
OLD_TOTALS = "Sdlc-Totals: elapsed=10 agent=5 response=2 away=0 blocked=0 stops=1"


def _trust_window(root: Path) -> None:
    """Six changes, each missing something else: fully measured; history-only with failed
    timing; `lead=none`; closed before `Sdlc-Lead` (and before tool calls); no trailers at all;
    history-only with an unreadable `opened:`."""
    _close(root, "001-full", trailers=(
        "Sdlc-Mode: manual", "Sdlc-Coverage: transcripts=1 stages=ship", FULL_TOTALS,
        "Sdlc-Lead: lead=30 source=git",
    ))  # fmt: skip
    _close(root, "002-history", closed="2026-10-03", trailers=(
        "Sdlc-Mode: manual", "Sdlc-Coverage: none: metrics.transcripts is off lead=failed",
        "Sdlc-Totals: elapsed=10",
    ))  # fmt: skip
    _close(root, "003-no-opened", closed="2026-10-04", trailers=(
        "Sdlc-Mode: manual", "Sdlc-Coverage: transcripts=1 stages=ship lead=none", FULL_TOTALS,
    ))  # fmt: skip
    _close(root, "004-before-lead", closed="2026-10-05", trailers=(
        "Sdlc-Mode: manual", "Sdlc-Coverage: transcripts=1 stages=ship", OLD_TOTALS,
    ))  # fmt: skip
    _close(root, "005-bare", closed="2026-10-06")
    _close(root, "006-bad-opened", closed="2026-10-07", trailers=(
        "Sdlc-Coverage: none: no transcripts for this repo lead=bad-opened runtime=failed",
        "Sdlc-Totals: elapsed=10",
    ))  # fmt: skip


def test_every_headline_says_its_coverage_and_why_the_rest_is_missing(tmp_path: Path) -> None:
    """170 R4, R5: each of the four headlines carries `coverage` and `missing_because`, read from
    what each commit carries, and the reasons add up to what isn't measured."""
    root = _repo(tmp_path)
    _trust_window(root)
    out = _retro(root)
    blocks = {
        "lead": out["process"]["lead"], "escapes": out["process"]["escapes"],
        "metrics": out["metrics"], "spend": out["spend"],
    }  # fmt: skip
    for name, block in blocks.items():
        cov, why = block["coverage"], block["missing_because"]
        assert cov["of"] == 6, name
        assert sum(why.values()) == cov["of"] - cov["measured"], name
    assert blocks["lead"]["coverage"] == {"measured": 1, "of": 6, "greyed": True}
    assert blocks["lead"]["missing_because"] == {
        "timing failed": 1, "no opened: line": 1, "closed before lead time was recorded": 1,
        "not measured at close": 1, "opened: unreadable": 1,
    }  # fmt: skip
    assert blocks["metrics"]["coverage"] == {"measured": 3, "of": 6, "greyed": False}
    assert blocks["metrics"]["missing_because"] == {
        "metrics.transcripts is off": 1, "not measured at close": 1,
        "no transcripts for this repo": 1,
    }  # fmt: skip
    assert blocks["spend"]["coverage"] == {"measured": 2, "of": 6, "greyed": True}
    assert blocks["spend"]["missing_because"] == {
        "metrics.transcripts is off": 1, "closed before tool calls and words were counted": 1,
        "not measured at close": 1, "no transcripts for this repo": 1,
    }  # fmt: skip
    assert blocks["spend"]["missing_because"] == blocks["spend"]["why"], "one reading, not two"
    assert blocks["escapes"]["coverage"] == {"measured": 6, "of": 6, "greyed": False}
    assert blocks["escapes"]["missing_because"] == {}


@pytest.mark.parametrize(
    ("measured", "of", "greyed"), [(4, 10, True), (5, 10, False), (0, 0, False)]
)
def test_a_headline_under_half_its_changes_is_greyed(measured: int, of: int, greyed: bool) -> None:
    """170 R6: greyed exactly when fewer than half the window's changes are measured."""
    changes = [{"n": n} for n in range(of)]
    got = sdlc.retro._coverage(changes, lambda c: c["n"] < measured, lambda c: "a reason")
    assert got["coverage"] == {"measured": measured, "of": of, "greyed": greyed}
    assert got["missing_because"] == ({"a reason": of - measured} if of > measured else {})


def _window_section(text: str) -> str:
    """The Trust band's place: `## Scorecard` since 184 R2, `## Window` before."""
    return text.split("## Scorecard", 1)[1].split("\n## ", 1)[0]


def test_the_report_greys_a_thin_headline(tmp_path: Path) -> None:
    """170 R7, 184 R2: a *Coverage* line per headline in the scorecard's Trust band, in italics
    and marked a hint under half its changes."""
    root = _repo(tmp_path)
    _trust_window(root)
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    lines = {ln.split(":", 1)[0].strip("-* "): ln for ln in _window_section(text).splitlines()
             if "Coverage, " in ln}  # fmt: skip
    assert set(lines) == {"Coverage, lead time", "Coverage, escape rate",
                          "Coverage, the person's minutes", "Coverage, spend",
                          "Coverage, cost per landed change", "Coverage, waste share",
                          "Coverage, rework by cause"}  # fmt: skip
    lead, spend = lines["Coverage, lead time"], lines["Coverage, spend"]
    for thin in (lead, spend):
        assert thin.startswith("- *") and thin.endswith("a hint: under half the changes*"), thin
    assert "1 of 6 changes" in lead and "timing failed 1" in lead and "opened: unreadable 1" in lead
    for full in (lines["Coverage, escape rate"], lines["Coverage, the person's minutes"]):
        assert not full.startswith("- *") and "a hint" not in full, full
    assert "6 of 6 changes" in lines["Coverage, escape rate"]
    minutes = lines["Coverage, the person's minutes"]
    assert "3 of 6 changes" in minutes and "metrics.transcripts is off 1" in minutes
    assert "{{" not in text
    # Without the metrics block, its line says so; with no change closed there is no line.
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    views = _views([_rec("001-a", 1, "2026-10-05", "12:00", 60)])
    alone = sdlc.retro.render_report(template, {"process": views})
    assert "- Coverage, the person's minutes: not given." in alone
    empty = sdlc.retro.render_report(template, {"process": _views([])})
    assert "Coverage, " not in empty


def _ran(runtime: str) -> tuple[str, ...]:
    return ("Sdlc-Mode: manual", f"Sdlc-Runtime: {runtime}")


def _underneath_repo(tmp_path: Path) -> Path:
    """Two retrospectives: 002 and 003 in the last window (003 from before `Sdlc-Runtime`, with a
    role's model), 004 and 005 in this one (005 with nothing)."""
    root = _repo(tmp_path)
    _close(root, "001-oldest", trailers=_ran("claude=1.0.0 models=model-z plugin=0.0.9"))
    _record(root, "2026-10-01")
    _close(root, "002-a", closed="2026-10-03",
           trailers=_ran("claude=1.0.0 models=model-a plugin=0.1.0"))  # fmt: skip
    _close(root, "003-b", closed="2026-10-04", trailers=(
        "Sdlc-Mode: factory", "Sdlc-Role: builder runs=1 agent=3 model=model-a",
    ))  # fmt: skip
    _record(root, "2026-10-10")
    _close(root, "004-c", closed="2026-10-12",
           trailers=_ran("claude=1.0.1 models=model-a plugin=0.1.0"))  # fmt: skip
    _close(root, "005-d", closed="2026-10-13")
    return root


def test_what_changed_underneath_compares_with_the_last_window(tmp_path: Path) -> None:
    """170 R8: each dimension's values in this window and the last, how many changes recorded
    them, and what changed: null, never false, when a side recorded none."""
    under = _retro(_underneath_repo(tmp_path))["process"]["underneath"]
    assert under["window"] == {
        "claude": {"1.0.1": 1}, "models": {"model-a": 1}, "plugin": {"0.1.0": 1},
        "recorded": 1, "unrecorded": 1,
    }  # fmt: skip
    assert under["previous"] == {
        "claude": {"1.0.0": 1}, "models": {"model-a": 2}, "plugin": {"0.1.0": 1},
        "recorded": 1, "unrecorded": 1,
    }  # fmt: skip
    assert under["changed"] == {"claude": True, "models": False, "plugin": False}

    old = sdlc.retro._underneath_side
    rec = lambda m: {"metrics": m}  # noqa: E731
    now = [rec({"runtime": {"claude": "1.0.1,1.0.2", "models": "m", "plugin": "0.2.0"}})]
    before = [rec({"roles": {"builder": {"model": "m"}}}), rec(None)]
    got = sdlc.retro.underneath(now, before)
    assert got["window"]["claude"] == {"1.0.1": 1, "1.0.2": 1}
    assert got["changed"] == {"claude": None, "models": False, "plugin": None}
    assert got["previous"] == old(before) and got["previous"]["unrecorded"] == 2
    first = sdlc.retro.underneath(now, None)
    assert first["previous"] is None
    assert first["changed"] == {"claude": None, "models": None, "plugin": None}


def test_the_last_window_runs_from_the_start_with_one_retrospective(tmp_path: Path) -> None:
    """170 R8: with one retrospective the last window is all history before it; with none there
    is no last window."""
    root = _repo(tmp_path)
    _close(root, "001-a", trailers=_ran("claude=1.0.0 plugin=0.1.0"))
    assert _retro(root)["process"]["underneath"]["previous"] is None
    _record(root, "2026-10-01")
    _close(root, "002-b", closed="2026-10-03", trailers=_ran("claude=1.0.0 plugin=0.1.1"))
    under = _retro(root)["process"]["underneath"]
    assert under["previous"]["plugin"] == {"0.1.0": 1}
    assert under["changed"] == {"claude": False, "models": None, "plugin": True}


def test_the_report_says_what_changed_underneath(tmp_path: Path) -> None:
    """170 R9: one line after the coverage lines, each dimension against the last window, what
    changed and how many recorded none; never a path, whatever a trailer says."""
    root = _underneath_repo(tmp_path)
    _close(root, "006-e", closed="2026-10-14",
           trailers=_ran("claude=made/up/1.0.2 plugin=~/0.1.0"))  # fmt: skip
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    window = _window_section(text)
    [line] = [ln for ln in window.splitlines() if "What changed underneath" in ln]
    assert window.index("Coverage, spend") < window.index(line)
    assert "/" not in line and "~" not in line, line
    assert "Claude Code" in line and "changed" in line and "1.0.0" in line
    assert "1 of 3 changes in this window recorded none" in line, line
    (tmp_path / "first").mkdir()
    root2 = _repo(tmp_path / "first")
    _close(root2, "001-a", trailers=_ran("claude=1.0.0 plugin=0.1.0"))
    first = sdlc.retro.retro_report(root2, sdlc.load_config(root2)[0], date(2026, 10, 24))
    [line] = [ln for ln in first.splitlines() if "What changed underneath" in ln]
    assert "no earlier window to compare" in line


def test_underneath_reads_history_alone(tmp_path: Path, monkeypatch) -> None:
    """170 R12: no transcript, no `claude`, no plugin manifest: only git runs. The saved questions
    are off, since the change records' key reads the running plugin's version (812 R7), which is
    no part of this figure."""
    root = _underneath_repo(tmp_path)
    monkeypatch.setattr(sdlc.retro, "QUESTIONS_DIR", tmp_path / "no-questions")
    real = subprocess.run

    def only_git(args, *a, **kw):
        if not args or Path(str(args[0])).name != "git":
            raise AssertionError(f"retro ran {args[0] if args else args}")
        return real(args, *a, **kw)

    def refuse(*_a, **_kw):
        raise AssertionError("retro reached outside history")

    monkeypatch.setattr(subprocess, "run", only_git)
    monkeypatch.setattr(sdlc.shutil, "which", lambda name, *a, **kw: refuse() if "claude" in
                        str(name) else None)  # fmt: skip
    for name in ("plugin_version", "_project_dirs"):
        monkeypatch.setattr(sdlc, name, refuse)
    monkeypatch.setattr(sdlc.metrics, "read_events", refuse)
    out = _retro(root)
    assert out["process"]["underneath"]["changed"]["claude"] is True
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    assert "What changed underneath" in text


def test_a_window_with_no_factory_changes_says_so(tmp_path: Path) -> None:
    """170 R10: with no `Sdlc-Mode: factory` in the window, no landing-catches figure, a sentence
    in its place, and the changes with no way recorded named."""
    root = _repo(tmp_path)
    _close(root, "001-a", trailers=("Sdlc-Mode: manual",))
    _close(root, "002-b", closed="2026-10-03")
    process = _retro(root)["process"]
    assert (process["window"]["factory"], process["window"]["mode_unknown"]) == (0, 1)
    assert process["landing_catches"] is None
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    assert "No factory changes in this window." in text
    assert "1 change records no way of building" in text
    assert "Landing catches: 0 of 0" not in text
    _close(root, "003-c", closed="2026-10-04", trailers=("Sdlc-Mode: factory",))
    process = _retro(root)["process"]
    assert process["window"]["factory"] == 1 and process["landing_catches"] is not None
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    assert "No factory changes" not in text


def test_a_hosts_retrospective_never_mentions_the_cases(tmp_path: Path, capsys) -> None:
    """170 R11: the skills' cases are this plugin's own; a host's retro and report say nothing of
    them. `tests.times` counts JUnit test cases, which are the host's."""
    root = _underneath_repo(tmp_path)
    _trust_window(root)
    assert not sdlc._own_repo(root)
    assert sdlc.retro.cmd_retro(root, metrics=True) == 0
    out = capsys.readouterr().out
    assert sdlc.retro.cmd_retro(root, report=True) == 0
    report = capsys.readouterr().out

    def keys(value: object, path: tuple = ()) -> list[tuple]:
        if isinstance(value, dict):
            return [p for k, v in value.items() for p in [(*path, k), *keys(v, (*path, k))]]
        if isinstance(value, list):
            return [p for v in value for p in keys(v, path)]
        return []

    # A key that is a doc's path is read by its last part: the checkout's own path may say
    # "cases" (a worktree named for a change about them, 267).
    named = [p for p in keys(json.loads(out)) if "cases" in Path(str(p[-1])).name.lower()]
    assert all(p[:2] == ("tests", "times") for p in named), named
    for text in (out, report):
        for said in ("skills' cases", "Skill evals", "run-cases"):
            assert said.lower() not in text.lower(), said


# ---------------------------------------------------------------- what a change cost (174)


def _row(session: str, cost: float | None, purpose: str | None = "build", **kw) -> str:
    """One `costs.jsonl` row as `factory.py agent` writes it: `cost` the session's running total."""
    row = {
        "session": session,
        "role": kw.pop("role", "builder"),
        "model": kw.pop("model", "opus"),
        "duration_ms": kw.pop("ms", 60000),
        **({"purpose": purpose} if purpose else {}),
        **kw,
    }
    return json.dumps(row if cost is None else {**row, "cost_usd": cost})  # fmt: skip


RESUMED = "\n".join([
    _row("b", 0.5, task="build", round=1),
    _row("b", 0.75, "rework", task="rework", round=1),
    _row("b", None, "mend", task="mend", round=2),
    _row("b", 1.25, "rework", task="rework", round=2),
    _row("r1", 0.2, role="code", model="sonnet", task="review", round=1),
    _row("r2", 0.3, "rework", role="code", model="sonnet", task="review", round=2),
]) + "\n"  # fmt: skip


@pytest.mark.portable
def test_row_dollars_sum_to_the_changes_cost(tmp_path: Path) -> None:
    """174 R5: each row's dollars are the change in its session's running total, so a builder
    resumed three times is counted once; a row with no cost is unknown, and the next carries it."""
    fr = sdlc.run_records
    folder = tmp_path / "008-reopen-drafts"
    (folder / "runs").mkdir(parents=True)
    (folder / "runs" / "costs.jsonl").write_text(RESUMED, encoding="utf-8")
    spent = fr.spend_rows(_run({"runs/costs.jsonl": RESUMED})[0])
    assert [r["usd"] for r in spent["rows"]] == [0.5, 0.25, None, 0.5, 0.2, 0.3]
    assert spent["unknown"] == 1 and spent["untagged"] == 0
    total = sum(r["usd"] or 0 for r in spent["rows"])
    assert round(total, 4) == fr.cost(folder)["usd"] == 1.75
    assert [r["minutes"] for r in spent["rows"]] == [1.0] * 6
    assert {(r["role"], r["model"]) for r in spent["rows"]} == {
        ("builder", "opus"), ("code", "sonnet"),
    }  # fmt: skip
    # A total that falls floors at 0, and never takes back what was counted.
    fell = _row("b", 0.5) + "\n" + _row("b", 0.25) + "\n"
    assert [r["usd"] for r in fr.spend_rows(_run({"runs/costs.jsonl": fell})[0])["rows"]] == [
        0.5, 0.0,
    ]  # fmt: skip
    assert fr.spend_rows(_run({})[0]) == {"rows": [], "unknown": 0, "untagged": 0}


@pytest.mark.portable
def test_spend_rows_carry_their_effort() -> None:
    """616 R8: each row carries the effort its `costs.jsonl` row names, or null without one (a row
    from before 454, or one whose session passed no flag), never a default."""
    costs = "\n".join([
        _row("a", 0.5, effort="high"),
        _row("b", 0.25),
        _row("c", 0.25, effort=None),
        _row("d", 0.25, effort=3),
    ]) + "\n"  # fmt: skip
    rows = sdlc.run_records.spend_rows(_run({"runs/costs.jsonl": costs})[0])["rows"]
    assert [r["effort"] for r in rows] == ["high", None, None, None]


@pytest.mark.portable
def test_each_row_counts_in_one_part() -> None:
    """174 R6: untagged first, then a dropped change's every row, then a landing's runs that ended
    by an ejection, then the row's own purpose; the parts sum to the total, and an untagged row of
    a dropped change is never waste."""
    fr = sdlc.run_records
    costs = "\n".join([
        _row("b", 1.0, task="build", round=1),
        _row("g", 0.5, "gate-fix", task="fix", round=1),
        _row("c", 0.25, "rerun", role="code", task="review", round=1),
        _row("l1", 0.4, "land", role="code", task="land-review", land=1,
             ended="2026-11-01T10:00:00Z"),
        _row("l2", 0.6, "land", role="code", task="land-review", land=2,
             ended="2026-11-02T10:00:00Z"),
        _row("old", 0.1, None),
    ]) + "\n"  # fmt: skip
    ejected = json.dumps({"at": "2026-11-01T10:00:00Z", "land": 1, "cause": "gate"}) + "\n"
    files = {"runs/costs.jsonl": costs, "runs/ejections.jsonl": ejected}
    spent = fr.spend_rows(_run(files)[0])
    parts = [r["part"] for r in spent["rows"]]
    assert parts == ["build", "gate-fix", "rerun", "ejected", "land", "untagged"], parts
    assert set(parts) <= set(fr.PARTS) and spent["untagged"] == 1
    by_part = Counter()
    for r in spent["rows"]:
        by_part[r["part"]] += r["usd"]
    assert round(sum(by_part.values()), 4) == 2.85
    assert "untagged" not in fr.WASTE and {"ejected", "dropped"} <= set(fr.WASTE)
    gone = fr.spend_rows(_run(files)[0], dropped=True)
    assert [r["part"] for r in gone["rows"]] == ["dropped"] * 5 + ["untagged"]


# ---------------------------------------------------------------- rework spend by cause (344)


def _verified(*lines: str) -> str:
    return "# Verified\n\n" + "\n".join(lines) + "\n"


def _split(files: dict[str, str], dropped: bool = False) -> list[dict | None]:
    fr = sdlc.run_records
    show = _run(files)[0]
    return fr.rework_causes(show, fr.spend_rows(show, dropped=dropped)["rows"])


@pytest.mark.portable
def test_a_rework_run_is_shared_by_its_kept_lines() -> None:
    """344 R1: a `rework` run is shared by its round's KEPT lines, by count; DROPPED never
    counts."""
    files = {
        "runs/costs.jsonl": "\n".join([
            _row("b", 0.5, task="build", round=1),
            _row("b", 1.4, "rework", task="rework", round=1),
        ]) + "\n",
        "reviews/round-1/verified.md": _verified(
            "- KEPT: code: name the draft", "- KEPT: test: assert the title",
            "- KEPT: code: drop the flag", "- DROPPED: security: no secret here",
        ),
    }  # fmt: skip
    split = _split(files)
    assert split[0] is None, "a build run is not split"
    assert split[1]["usd"] == {"code": 0.6, "test": 0.3}, split[1]
    assert split[1]["minutes"] == {"code": 0.6667, "test": 0.3333}
    assert split[1]["sent"] == 1 and split[1]["why"] is None


@pytest.mark.portable
def test_an_answer_or_direction_run_counts_wholly_under_its_cause() -> None:
    """344 R2: a later round's `decided` run is `answer`'s, a `direct` run `direction`'s."""
    files = {
        "runs/costs.jsonl": "\n".join([
            _row("b", 0.5, task="build", round=1),
            _row("b", 0.9, "rework", task="decided", round=1),
            _row("b", 1.2, "rework", task="direct", round=1),
        ]) + "\n",
        "reviews/round-1/verified.md": _verified("- KEPT: code: name the draft"),
    }  # fmt: skip
    split = _split(files)
    assert split[1]["usd"] == {"answer": 0.4} and split[1]["sent"] == 1
    assert split[2]["usd"] == {"direction": 0.3}


@pytest.mark.portable
def test_a_later_rounds_review_is_shared_by_the_runs_that_sent_it_back() -> None:
    """344 R3: round 2's review takes round 1's senders, each weighing the same."""
    files = {
        "runs/costs.jsonl": "\n".join([
            _row("b", 0.5, task="build", round=1),
            _row("b", 1.0, "rework", task="rework", round=1),
            _row("b", 1.5, "rework", task="direct", round=1),
            _row("r", 0.8, "rework", role="code", task="review", round=2),
            _row("a", 0.2, "rework", role="arbiter", task="arbitrate", round=2),
        ]) + "\n",
        "reviews/round-1/verified.md": _verified(
            "- KEPT: code: name the draft", "- KEPT: code: drop the flag",
        ),
    }  # fmt: skip
    split = _split(files)
    assert split[3]["usd"] == {"code": 0.4, "direction": 0.4} and split[3]["sent"] == 1
    assert split[4]["usd"] == {"code": 0.1, "direction": 0.1}


@pytest.mark.portable
def test_rework_with_no_arbiter_record_is_unattributed() -> None:
    """344 R4: no `reviews/` folder (before the arbiter), no task or round, an unknown task, no
    sender, each is `unattributed` with its reason; a KEPT role outside `REVIEWERS` is `other`."""
    fr = sdlc.run_records
    assert fr.REWORK_CAUSES[-2:] == ("other", "unattributed")
    assert set(fr.REVIEWERS) < set(fr.REWORK_CAUSES)
    old = {"runs/costs.jsonl": "\n".join([
        _row("b", 0.5, task="build", round=1),
        _row("b", 1.0, "rework", task="rework", round=1),
        _row("r", 0.3, "rework", role="code", task="review", round=2),
        _row("x", 0.2, "rework"),
        _row("y", 0.1, "rework", task="resolve", round=2),
        _row("z", 0.4, "rework", role="code", task="review", round=5),
    ]) + "\n"}  # fmt: skip
    split = _split(old)
    assert [s and s["usd"] for s in split] == [
        None, {"unattributed": 0.5}, {"unattributed": 0.3}, {"unattributed": 0.2},
        {"unattributed": 0.1}, {"unattributed": 0.4},
    ]  # fmt: skip
    assert [s and s["why"] for s in split] == [
        None, "no arbiter record", "no arbiter record", "runs recorded before rounds",
        "no round sent it back", "no round sent it back",
    ]  # fmt: skip
    other = {
        "runs/costs.jsonl": _row("b", 0.6, "rework", task="rework", round=1) + "\n",
        "reviews/round-1/verified.md": _verified(
            "- KEPT: perf: cache it", "- KEPT: docs: say it"),
    }  # fmt: skip
    assert _split(other)[0]["usd"] == {"docs": 0.3, "other": 0.3}
    empty = {**other, "reviews/round-1/verified.md": _verified("- DROPPED: code: fine")}
    assert _split(empty)[0]["usd"] == {"unattributed": 0.6}


@pytest.mark.portable
def test_shares_add_to_the_runs_cost_by_largest_remainder() -> None:
    """344 R5: whole micro-dollars and ten-thousandths of a minute, the leftover to the largest
    remainder, a tie to the cause first in `REWORK_CAUSES`; no dollars, still minutes and a run."""
    files = {
        "runs/costs.jsonl": "\n".join([
            _row("b", 0.1, "rework", task="rework", round=1, ms=6000),
            _row("c", None, "rework", task="rework", round=1, ms=6000),
        ]) + "\n",
        "reviews/round-1/verified.md": _verified(
            "- KEPT: test: one", "- KEPT: code: two", "- KEPT: docs: three"),
    }  # fmt: skip
    split = _split(files)
    assert split[0]["usd"] == {"code": 0.033334, "test": 0.033333, "docs": 0.033333}
    assert round(sum(split[0]["usd"].values()), 6) == 0.1
    assert split[0]["minutes"] == {"code": 0.0334, "test": 0.0333, "docs": 0.0333}
    assert round(sum(split[0]["minutes"].values()), 4) == 0.1
    assert split[1]["usd"] == {"code": 0.0, "test": 0.0, "docs": 0.0}
    assert split[1]["minutes"] == split[0]["minutes"]


@pytest.mark.portable
def test_only_the_rework_part_is_split() -> None:
    """344 R6: a dropped change's rework runs and a rerun of a rework add nothing to any cause."""
    files = {
        "runs/costs.jsonl": "\n".join([
            _row("b", 1.0, "rework", task="rework", round=1),
            _row("c", 0.5, "rerun", task="rework", round=1),
            _row("g", 0.2, "gate-fix", task="fix", round=2),
            _row("m", 0.2, "mend", task="mend", round=2),
        ]) + "\n",
        "reviews/round-1/verified.md": _verified("- KEPT: code: name the draft"),
    }  # fmt: skip
    assert [s is None for s in _split(files)] == [False, True, True, True]
    assert _split(files, dropped=True) == [None] * 4


FACTORY = ("Sdlc-Mode: factory",)


def _cost_window(root: Path) -> None:
    """The window R7's test reads, each change's rows a minute each:

    - 001 (tier 2, landed): build 1.00, review 0.50, rework 0.50 (its builder resumed to 1.50),
      mend 0.25: 2.25 and 4 minutes, 0.75 and 2 minutes of it waste.
    - 002 (tier 2, ejected once, then landed): build 1.00, the ejected landing's review 0.40, the
      next landing's 0.60: 2.00 and 3 minutes, 0.40 and 1 minute waste.
    - 003 (dropped): build 0.30, 1 minute, all of it waste.
    - 004 (tier 1, by hand): no rows. 005 (tier 1, factory, before purposes): 0.80 untagged, and
      an untagged row with no cost. 006 (tier 1, factory): no rows. 007 (tier 1, factory): one
      row with no cost.
    """
    ejected = "2026-10-01T10:00:00Z"
    _factory(root, "001-reopen-drafts", {"runs/costs.jsonl": "\n".join([
        _row("b", 1.0, task="build", round=1),
        _row("r", 0.5, role="code", model="sonnet", task="review", round=1),
        _row("b", 1.5, "rework", task="rework", round=1),
        _row("m", 0.25, "mend", role="code", model="sonnet", task="mend", round=2),
    ]) + "\n"}, trailers=FACTORY)  # fmt: skip
    _factory(root, "002-draft-titles", {"runs/costs.jsonl": "\n".join([
        _row("b2", 1.0, task="build", round=1),
        _row("l1", 0.4, "land", role="code", model="sonnet", task="land-review", land=1,
             ended=ejected),
        _row("l2", 0.6, "land", role="code", model="sonnet", task="land-review", land=2,
             ended="2026-10-01T12:00:00Z"),
    ]) + "\n", "runs/ejections.jsonl": json.dumps({"at": ejected, "land": 1, "cause": "gate"})
        + "\n"}, trailers=FACTORY)  # fmt: skip
    _drop(root, "003-draft-sync", trailers=FACTORY, texts={
        ".sdlc/work/003-draft-sync/runs/costs.jsonl": _row("b3", 0.3, task="build", round=1) + "\n",
    })  # fmt: skip
    _close(root, "004-by-hand")
    _close(root, "005-draft-dates", trailers=FACTORY, texts={
        ".sdlc/work/005-draft-dates/runs/costs.jsonl": _row("e", 0.8, None) + "\n"
        + _row("e2", None, None) + "\n",
    })  # fmt: skip
    _close(root, "006-draft-export", trailers=FACTORY)
    _close(root, "007-draft-colours", trailers=FACTORY, texts={
        ".sdlc/work/007-draft-colours/runs/costs.jsonl": _row("g", None, task="build", round=1)
        + "\n",
    })  # fmt: skip


def test_retro_reports_cost_per_landed_change_and_waste(tmp_path: Path) -> None:
    """174 R7, R8: dollars and minutes per landed change by tier, the waste share and its parts,
    spend by role and model, each with its `n`; a change with no dollars is missing, never $0;
    each change's own rows only with `--metrics`; and retro writes nothing."""
    root = _repo(tmp_path)
    _cost_window(root)
    before = _state(root)
    cost = _retro(root)["cost"]
    assert _state(root) == before
    assert cost["per_change"] == {
        "2": {"n": 2, "usd": {"median": 2.125, "total": 4.25},
              "minutes": {"median": 3.5, "total": 7.0}},
        "1": {"n": 1, "usd": {"median": 0.8, "total": 0.8},
              "minutes": {"median": 2.0, "total": 2.0}},
    }  # fmt: skip
    assert cost["coverage"] == {"measured": 3, "of": 6, "greyed": False}
    assert cost["missing_because"] == {
        "built by hand": 1, "no agent runs recorded": 1, "no cost reported": 1,
    }  # fmt: skip
    waste = cost["waste"]
    assert (waste["usd"], waste["of_usd"], waste["share"]) == (1.45, 4.55, 0.32), waste
    assert (waste["minutes"], waste["of_minutes"], waste["minutes_share"]) == (4.0, 8.0, 0.5)
    assert waste["n"] == 3
    assert waste["parts"]["rework"] == {"usd": 0.5, "minutes": 1.0, "runs": 1}
    assert waste["parts"]["mend"] == {"usd": 0.25, "minutes": 1.0, "runs": 1}
    assert waste["parts"]["ejected"] == {"usd": 0.4, "minutes": 1.0, "runs": 1}
    assert waste["parts"]["dropped"] == {"usd": 0.3, "minutes": 1.0, "runs": 1}
    assert waste["parts"]["build"] == {"usd": 2.5, "minutes": 3.0, "runs": 3}
    assert waste["parts"]["land"] == {"usd": 0.6, "minutes": 1.0, "runs": 1}
    assert waste["parts"]["untagged"] == {"usd": 0.0, "minutes": 0.0, "runs": 0}
    assert waste["coverage"] == {"measured": 3, "of": 7, "greyed": True}, "under half"
    assert waste["missing_because"] == {
        "built by hand": 1, "runs recorded before purposes": 1, "no agent runs recorded": 1,
        "no cost reported": 1,
    }  # fmt: skip
    assert cost["by_role"] == {
        "builder": {"usd": 3.6, "minutes": 7.0, "runs": 7, "changes": 5},
        "code": {"usd": 1.75, "minutes": 4.0, "runs": 4, "changes": 2},
    }  # fmt: skip
    assert cost["by_model"] == {
        "opus": {"usd": 3.6, "minutes": 7.0, "runs": 7, "changes": 5},
        "sonnet": {"usd": 1.75, "minutes": 4.0, "runs": 4, "changes": 2},
    }  # fmt: skip
    assert cost["unknown"] == 2
    assert cost["untagged"] == {"runs": 2, "usd": 0.8, "changes": 1}
    named = {c["name"]: c for c in cost["changes"]}
    assert set(named) == {"001-reopen-drafts", "002-draft-titles", "003-draft-sync",
                          "005-draft-dates", "007-draft-colours"}  # fmt: skip
    assert named["001-reopen-drafts"]["usd"] == 2.25 and named["007-draft-colours"]["usd"] is None
    assert named["003-draft-sync"]["state"] == "dropped"


REWORKED = "\n".join([
    _row("b", 1.0, task="build", round=1),
    _row("r", 0.5, role="code", model="sonnet", task="review", round=1),
    _row("b", 1.9, "rework", task="rework", round=1),
    _row("r2", 0.6, "rework", role="code", model="sonnet", task="review", round=2),
    _row("b", 2.3, "rework", task="decided", round=2),
    _row("r3", 0.2, "rework", role="code", model="sonnet", task="review", round=3),
]) + "\n"  # fmt: skip
KEPT_ROUND_1 = _verified(
    "- KEPT: code: name the draft", "- KEPT: test: assert the title",
    "- KEPT: code: drop the flag", "- DROPPED: docs: say it",
)  # fmt: skip


def _rework_window(root: Path, verified: bool = True) -> None:
    """R7's window, each row a minute:

    - 001 (tier 2): round 1's rework $0.90 (KEPT code 2, test 1), round 2's review $0.60 after it,
      round 2's decided $0.40, round 3's review $0.20 after that: code $1.00, test $0.50, answer
      $0.60, with `verified` (else $1.50 unattributed and the answer's $0.60).
    - 002 (tier 2, before the arbiter): a rework $0.50 with no `reviews/`: unattributed.
    - 003 (dropped): a rework run, which is `dropped`, never split.
    - 004 (tier 1, factory): a build alone. 005: by hand.
    """
    _factory(root, "001-reopen-drafts", {
        "runs/costs.jsonl": REWORKED,
        **({"reviews/round-1/verified.md": KEPT_ROUND_1} if verified else {}),
    }, trailers=FACTORY)  # fmt: skip
    _factory(root, "002-draft-titles", {"runs/costs.jsonl": "\n".join([
        _row("c", 1.0, task="build", round=1),
        _row("c", 1.5, "rework", task="rework", round=1),
    ]) + "\n"}, trailers=FACTORY)  # fmt: skip
    _drop(root, "003-draft-sync", trailers=FACTORY, texts={
        ".sdlc/work/003-draft-sync/runs/costs.jsonl":
            _row("d", 0.3, "rework", task="rework", round=1) + "\n",
    })  # fmt: skip
    _close(root, "004-draft-dates", trailers=FACTORY, texts={
        ".sdlc/work/004-draft-dates/runs/costs.jsonl": _row("e", 0.2, task="build", round=1) + "\n",
    })  # fmt: skip
    _close(root, "005-by-hand")


def test_retro_splits_rework_spend_by_cause(tmp_path: Path) -> None:
    """344 R7, R12: `cost.waste.rework_causes` gives each cause's dollars, minutes, runs, rounds
    and changes, adding up to the rework part, with `n` and coverage over the weighed changes with
    a rework run; none with no rework; and retro writes nothing."""
    root = _repo(tmp_path)
    _rework_window(root)
    before = _state(root)
    waste = _retro(root)["cost"]["waste"]
    assert _state(root) == before
    block = waste["rework_causes"]
    assert block["causes"] == {
        "code": {"usd": 1.0, "minutes": 1.3334, "runs": 2, "rounds": 1, "changes": 1},
        "test": {"usd": 0.5, "minutes": 0.6666, "runs": 2, "rounds": 1, "changes": 1},
        "answer": {"usd": 0.6, "minutes": 2.0, "runs": 2, "rounds": 1, "changes": 1},
        "unattributed": {"usd": 0.5, "minutes": 1.0, "runs": 1, "rounds": 1, "changes": 1},
    }, block  # fmt: skip
    assert list(block["causes"]) == ["code", "test", "answer", "unattributed"]
    rework = waste["parts"]["rework"]
    assert rework == {"usd": 2.6, "minutes": 5.0, "runs": 5}
    assert round(sum(c["usd"] for c in block["causes"].values()), 4) == rework["usd"]
    assert round(sum(c["minutes"] for c in block["causes"].values()), 4) == rework["minutes"]
    assert block["n"] == 2
    assert block["coverage"] == {"measured": 1, "of": 2, "greyed": False}
    assert block["missing_because"] == {"no arbiter record": 1}
    (tmp_path / "none").mkdir()
    none = _repo(tmp_path / "none")
    _close(none, "001-draft-dates", trailers=FACTORY, texts={
        ".sdlc/work/001-draft-dates/runs/costs.jsonl": _row("e", 0.2, task="build", round=1) + "\n",
    })  # fmt: skip
    empty = _retro(none)["cost"]["waste"]["rework_causes"]
    assert empty["causes"] == {} and empty["n"] == 0, empty


def test_rework_causes_change_no_other_cost_figure(tmp_path: Path) -> None:
    """344 R8: `cost` but `waste.rework_causes` is the same with and without a `verified.md`."""
    (tmp_path / "kept").mkdir()
    (tmp_path / "bare").mkdir()
    kept, bare = _repo(tmp_path / "kept"), _repo(tmp_path / "bare")
    _rework_window(kept)
    _rework_window(bare, verified=False)

    def rest(root: Path) -> tuple[dict, dict]:
        cost = _retro(root)["cost"]
        causes = cost["waste"].pop("rework_causes")
        return cost, causes

    (with_kept, kept_causes), (without, bare_causes) = rest(kept), rest(bare)
    assert with_kept == without
    assert set(kept_causes["causes"]) == {"code", "test", "answer", "unattributed"}
    assert set(bare_causes["causes"]) == {"answer", "unattributed"}
    assert bare_causes["causes"]["unattributed"]["usd"] == 2.0, "002's 0.50 and 001's 1.50"


def _rework_more(root: Path) -> None:
    """The round-1 review's window, each row a minute:

    - 001: round 1's rework $0.10, KEPT code, test, docs; round 2's rework $0.20, KEPT code.
    - 002: round 1's rework $0.30, KEPT code: `code` now has three rounds over two changes.
    - 003: a round-2 review $0.40 with no round-1 sender: `unattributed`, no round sent back.
    - 004: a row with no purpose and a rework $0.50 KEPT code: out of `waste`, and so out of the
      block.
    """
    _factory(root, "001-reopen-drafts", {
        "runs/costs.jsonl": "\n".join([
            _row("a", 0.1, "rework", task="rework", round=1),
            _row("a2", 0.2, "rework", task="rework", round=2),
        ]) + "\n",
        "reviews/round-1/verified.md": _verified(
            "- KEPT: code: one", "- KEPT: test: two", "- KEPT: docs: three"),
        "reviews/round-2/verified.md": _verified("- KEPT: code: four"),
    }, trailers=FACTORY)  # fmt: skip
    _factory(root, "002-draft-titles", {
        "runs/costs.jsonl": _row("c", 0.3, "rework", task="rework", round=1) + "\n",
        "reviews/round-1/verified.md": _verified("- KEPT: code: five"),
    }, trailers=FACTORY)  # fmt: skip
    _factory(root, "003-draft-sync", {
        "runs/costs.jsonl": _row("r", 0.4, "rework", role="code", task="review", round=2) + "\n",
    }, trailers=FACTORY)  # fmt: skip
    _factory(root, "004-draft-dates", {
        "runs/costs.jsonl": "\n".join([
            _row("u", 0.1, None),
            _row("v", 0.5, "rework", task="rework", round=1),
        ]) + "\n",
        "reviews/round-1/verified.md": _verified("- KEPT: code: six"),
    }, trailers=FACTORY)  # fmt: skip


def test_rework_causes_count_rounds_sent_back_and_add_up_exactly(tmp_path: Path) -> None:
    """344 R7, after round 1's review: a cause's dollars keep six places, so a three-way split adds
    up to the rework part; `rounds` counts only rounds sent back, over changes apart; and a change
    `waste` leaves out moves nothing in the block."""
    root = _repo(tmp_path)
    _rework_more(root)
    waste = _retro(root)["cost"]["waste"]
    block, rework = waste["rework_causes"], waste["parts"]["rework"]
    assert rework == {"usd": 1.0, "minutes": 4.0, "runs": 4}, "004 is not weighed"
    assert block["causes"] == {
        "code": {"usd": 0.533334, "minutes": 2.3334, "runs": 3, "rounds": 3, "changes": 2},
        "test": {"usd": 0.033333, "minutes": 0.3333, "runs": 1, "rounds": 1, "changes": 1},
        "docs": {"usd": 0.033333, "minutes": 0.3333, "runs": 1, "rounds": 1, "changes": 1},
        "unattributed": {"usd": 0.4, "minutes": 1.0, "runs": 1, "rounds": 0, "changes": 1},
    }, block  # fmt: skip
    assert round(sum(c["usd"] for c in block["causes"].values()), 4) == rework["usd"]
    assert round(sum(c["minutes"] for c in block["causes"].values()), 4) == rework["minutes"]
    assert block["n"] == 3
    assert block["coverage"] == {"measured": 2, "of": 3, "greyed": False}
    assert block["missing_because"] == {"no round sent it back": 1}


@pytest.mark.portable
def test_a_first_rounds_answer_sends_the_next_round_back() -> None:
    """344 R3, after round 1's review: a first-round `decided` run, in the `build` part, still
    sends round 1 back; round 2's review and build take it wholly as `answer`."""
    files = {"runs/costs.jsonl": "\n".join([
        _row("b", 0.5, task="build", round=1),
        _row("d", 0.3, task="decided", round=1),
        _row("r", 0.4, "rework", role="code", task="review", round=2),
        _row("b2", 0.6, "rework", task="build", round=2),
    ]) + "\n"}  # fmt: skip
    split = _split(files)
    assert split[:2] == [None, None], "both are the build"
    assert (split[2]["usd"], split[2]["sent"]) == ({"answer": 0.4}, 1)
    assert (split[3]["usd"], split[3]["sent"]) == ({"answer": 0.6}, 1)


@pytest.mark.portable
def test_the_leftover_goes_to_the_largest_remainder() -> None:
    """344 R5, after round 1's review: one `code` and two `test` lines on $0.10 leave one unit
    over, and it goes to `test`'s larger remainder, not to `code`, first in `REWORK_CAUSES`."""
    files = {
        "runs/costs.jsonl": _row("b", 0.1, "rework", task="rework", round=1) + "\n",
        "reviews/round-1/verified.md": _verified(
            "- KEPT: code: one", "- KEPT: test: two", "- KEPT: test: three"),
    }  # fmt: skip
    assert _split(files)[0]["usd"] == {"code": 0.033333, "test": 0.066667}


@pytest.mark.portable
def test_other_and_unattributed_print_last_whatever_they_cost() -> None:
    """344 R9, after round 1's review: `other` and `unattributed` come last even with the most
    dollars, each cause shown to four places."""
    row = {"minutes": 1.0, "runs": 1, "rounds": 1, "changes": 1}
    block = {"n": 1, "causes": {
        "code": {**row, "usd": 0.1}, "test": {**row, "usd": 0.2},
        "other": {**row, "usd": 3.0}, "unattributed": {**row, "usd": 5.033334},
    }}  # fmt: skip
    assert sdlc.retro._rework_text(block) == (
        "Rework by cause: test $0.2 (1 rounds, 1 runs), code $0.1 (1 rounds, 1 runs), "
        "other $3.0 (1 rounds, 1 runs), unattributed $5.0333 (1 rounds, 1 runs); n 1."
    )


def test_the_report_shows_rework_by_cause(tmp_path: Path) -> None:
    """344 R9: `## Cost` shows `Rework by cause:` right after the waste line, by dollars with
    `other` and `unattributed` last, each with its dollars, rounds and runs, ending with its `n`;
    and the *Coverage* lines gain `rework by cause`."""
    root = _repo(tmp_path)
    _rework_window(root)
    text = _report(root)
    cost = _part(text, "Cost")
    paras = cost.split("\n\n")
    at = next(i for i, p in enumerate(paras) if p.startswith("Waste share:"))
    assert paras[at + 1] == (
        "Rework by cause: code $1.0 (1 rounds, 2 runs), answer $0.6 (1 rounds, 2 runs), "
        "test $0.5 (1 rounds, 2 runs), unattributed $0.5 (1 rounds, 1 runs); n 2."
    ), paras[at + 1]
    assert "- Coverage, rework by cause: 1 of 2 changes; missing: no arbiter record 1." in text


def test_the_cost_bundle_carries_rework_causes(tmp_path: Path) -> None:
    """344 R10: the Cost pillar's insight bundle carries `cost.waste.rework_causes`."""
    root = _repo(tmp_path)
    _rework_window(root)
    out = sdlc.retro._lean_out(_retro(root), metrics=False)
    question = {"pillar": "Cost", "title": "Where is spend wasted?"}
    data = sdlc.retro.insight_bundles(out, [question], own=False)[0]["data"]
    assert data["cost"]["waste"]["rework_causes"] == out["cost"]["waste"]["rework_causes"]
    assert data["cost"]["waste"]["rework_causes"]["causes"]["code"]["usd"] == 1.0


def test_retro_prints_each_changes_cost_only_with_metrics(tmp_path: Path, capsys) -> None:
    """174 R7: `cost.changes` is each change's own figures, printed only with `--metrics`."""
    root = _repo(tmp_path)
    _cost_window(root)
    sdlc.retro.cmd_retro(root)
    lean = json.loads(capsys.readouterr().out)["cost"]
    assert "changes" not in lean and lean["waste"]["n"] == 3
    sdlc.retro.cmd_retro(root, metrics=True)
    assert len(json.loads(capsys.readouterr().out)["cost"]["changes"]) == 5


def _versions_window(root: Path) -> None:
    """Six landed changes with dollars, by the plugin version each closed with: two Tier 2 on
    1.9.0 (1.00 and 3.00), one Tier 2 on 1.10.0 (2.00), one Tier 1 whose line names 1.9.0 and
    1.10.0 (0.50; close never writes one, but a line edited by hand can), one Tier 1 that recorded
    none (0.25), and one Tier 1 on 1.10.0 (0.75), beside `mixed` and `unrecorded` in its tier;
    and one Tier 1 on 1.10.0 with no dollars, in no group."""

    def costed(name: str, usd: float | None, runtime: str | None, tier: int) -> None:
        trailers = (*FACTORY, *((f"Sdlc-Runtime: {runtime}",) if runtime else ()))
        _close(root, name, tier=tier, trailers=trailers, texts={
            f".sdlc/work/{name}/runs/costs.jsonl": _row("s", usd, task="build", round=1) + "\n",
        })  # fmt: skip

    costed("001-reopen-drafts", 1.0, "plugin=1.9.0", 2)
    costed("002-draft-titles", 3.0, "claude=2.1.0 plugin=1.9.0", 2)
    costed("003-draft-sync", 2.0, "plugin=1.10.0", 2)
    costed("004-draft-dates", 0.5, "plugin=1.9.0,1.10.0", 1)
    costed("005-draft-export", 0.25, None, 1)
    costed("006-draft-colours", None, "plugin=1.10.0", 1)
    costed("007-draft-fonts", 0.75, "plugin=1.10.0", 1)


def test_retro_splits_cost_per_change_by_plugin_version(tmp_path: Path) -> None:
    """342: `per_version` gives each tier's plugin versions at close the shape `per_change` has,
    over the landed changes with dollars, numbered versions first, then `mixed` (a line naming
    two) and `unrecorded` (none); and `per_change` keeps its values."""
    root = _repo(tmp_path)
    _versions_window(root)
    cost = _retro(root)["cost"]

    def group(n: int, median: float, total: float) -> dict:
        return {"n": n, "usd": {"median": median, "total": total},
                "minutes": {"median": 1.0, "total": float(n)}}  # fmt: skip

    assert cost["per_version"] == {
        "2": {"1.9.0": group(2, 2.0, 4.0), "1.10.0": group(1, 2.0, 2.0)},
        "1": {
            "1.10.0": group(1, 0.75, 0.75), "mixed": group(1, 0.5, 0.5),
            "unrecorded": group(1, 0.25, 0.25),
        },
    }  # fmt: skip
    assert list(cost["per_version"]["1"]) == ["1.10.0", "mixed", "unrecorded"]
    assert cost["per_change"] == {"2": group(3, 2.0, 6.0), "1": group(3, 0.5, 1.5)}


def test_the_cost_section_shows_the_split_by_plugin_version(tmp_path: Path) -> None:
    """342: the report's Cost section has the table by plugin version at close after the tier
    table, sorted by tier and then version, numbered versions before `mixed` and `unrecorded`, or
    one line when no change recorded its version."""
    root = _repo(tmp_path)
    _versions_window(root)
    cost = _part(_report(root), "Cost")
    head = "| Tier | Plugin at close | Changes | Median dollars | Total dollars |"
    assert "By plugin version at close:\n\n" + head in cost
    assert cost.index("| Tier | Changes |") < cost.index(head)
    rows = cost.split(head, 1)[1].split("\n\n", 1)[0].splitlines()[2:]
    assert [r.split(" | ")[1] for r in rows] == [
        "1.10.0", "mixed", "unrecorded", "1.9.0", "1.10.0",
    ]  # fmt: skip
    assert "| 2 | 1.9.0 | 2 | 2 | 4 |" in rows
    (tmp_path / "bare").mkdir()
    bare = _repo(tmp_path / "bare")
    _close(bare, "001-reopen-drafts", trailers=FACTORY, texts={
        ".sdlc/work/001-reopen-drafts/runs/costs.jsonl": _row("s", 1.0, task="build") + "\n",
    })  # fmt: skip
    text = _part(_report(bare), "Cost")
    assert "No landed change with dollars recorded its plugin version at close." in text
    assert "| Tier | Plugin" not in text


# ---------------------------------------------------------------- by way of building (176)

WAYS = ("factory", "manual", "unknown")


def _by_hand(root: Path, name: str, tokens: tuple[int, int, int], **kw) -> None:
    """A change built by hand whose close read its transcripts: `in`, `cache_read`, `out`."""
    i, c, o = tokens
    _close(root, name, trailers=("Sdlc-Mode: manual",
                                 f"Sdlc-Totals: elapsed=10 in={i} cache_read={c} out={o}"),
           **kw)  # fmt: skip


def test_a_change_with_no_sdlc_mode_counts_as_unknown_way(tmp_path: Path) -> None:
    """176 R1: the way is `Sdlc-Mode` alone; a `Close` with no `Sdlc-*` lines is `unknown`, even
    when the change's folder held a `decision.md`."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts",
           texts={".sdlc/work/001-reopen-drafts/decision.md": "DECISION: READY\n"})  # fmt: skip
    out = _retro(root)
    assert out["by_way"]["changes"] == {"factory": 0, "manual": 0, "unknown": 1}
    assert out["process"]["throughput"][0]["ways"] == {"factory": 0, "manual": 0, "unknown": 1}


def test_by_way_gives_every_figure_for_each_way_with_its_n(tmp_path: Path) -> None:
    """176 R5: every part names every way, and `changes` sums to the window's closed count;
    throughput is per week over the window's span, which runs from the first close with no
    retrospective."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", closed="2026-10-03", trailers=FACTORY)
    _by_hand(root, "002-draft-titles", (100, 50, 10), closed="2026-10-10")
    out = _retro(root)
    by_way = out["by_way"]
    assert set(by_way) == {"changes", "lead", "throughput", "cost", "escapes"}
    for part in by_way.values():
        assert set(part) == set(WAYS), part
    assert sum(by_way["changes"].values()) == out["process"]["window"]["closed"] == 2
    assert by_way["throughput"]["factory"] == {
        "closed": 1, "weeks": 3.0, "per_week": 0.33, "why": None,
    }  # fmt: skip
    assert by_way["throughput"]["unknown"] == {
        "closed": 0, "weeks": 3.0, "per_week": 0.0, "why": None,
    }  # fmt: skip
    assert by_way["lead"] == out["process"]["lead"]["ways"]
    lean = {w: {k: v for k, v in e.items() if k != "missing_because"}
            for w, e in by_way["escapes"].items()}  # fmt: skip
    assert lean == out["bugs"]["rate"]["window"]["by_way"]
    assert by_way["escapes"]["unknown"]["missing_because"] == {"no unknown change in the window": 0}
    assert "_landed" not in out["cost"]


def test_hand_built_cost_compares_in_tokens_and_is_missing_in_dollars(tmp_path: Path) -> None:
    """176 R6: tokens on both sides from `Sdlc-Totals`, over the changes whose totals came from
    transcripts; dollars only where recorded, a hand-built change missing as `built by hand`,
    never $0; a median with n 0 is null."""
    root = _repo(tmp_path)
    _cost_window(root)
    _by_hand(root, "008-hand-tokens", (100, 50, 10))
    _by_hand(root, "009-hand-more", (200, 100, 20))
    cost = _retro(root)["by_way"]["cost"]
    manual = cost["manual"]
    assert manual["tokens"] == {"n": 2, "median": 240, "missing_because": {}}
    assert manual["usd"] == {"n": 0, "median": None, "missing_because": {"built by hand": 2}}
    factory = cost["factory"]
    assert (factory["usd"]["n"], factory["usd"]["median"]) == (3, 2.0)
    assert factory["usd"]["missing_because"] == {
        "no agent runs recorded": 1, "no cost reported": 1,
    }  # fmt: skip
    assert factory["tokens"] == {
        "n": 0, "median": None, "missing_because": {"not measured at close": 5},
    }  # fmt: skip
    assert cost["unknown"]["usd"]["missing_because"] == {"built by hand": 1}


def test_the_report_compares_the_ways_of_building(tmp_path: Path) -> None:
    """176 R8, 184 R2: the *By way of building* table is Speed's, the Window's sentence standing
    alone, every figure with its `n` and `–` for a null, never 0; throughput gains its two
    columns."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", closed="2026-10-03", trailers=FACTORY)
    _by_hand(root, "002-draft-titles", (1000, 500, 100), closed="2026-10-10")
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    # 184 R2: the table is Speed's now, and the Window's sentence stands alone.
    window = _part(text, "Speed")
    assert "By way of building" not in _part(text, "Window")
    rows = {line.split(" | ")[0].strip("| "): line for line in window.splitlines()
            if line.startswith("| ")}  # fmt: skip
    assert rows["By way of building"] == "| By way of building | Factory | By hand | Unknown |"
    assert rows["Changes"] == "| Changes | 1 | 1 | 0 |"
    assert rows["Median lead"] == "| Median lead | – (0) | – (0) | – (0) |"
    assert rows["85th percentile lead"] == "| 85th percentile lead | – (0) | – (0) | – (0) |"
    assert rows["Closed per week"] == "| Closed per week | 0.33 (1) | 0.33 (1) | 0 (0) |"
    assert rows["Median tokens"] == "| Median tokens | – (0) | 1,600 (1) | – (0) |"
    assert rows["Median dollars"] == "| Median dollars | – (0) | – (0) | – (0) |"
    assert rows["Escape rate"] == "| Escape rate | 0 (1) | 0 (1) | – (0) |"
    assert "| Week of | Tiers | Ways | Classes | Closed |" in text
    assert "By way of building" not in sdlc.retro.render_report(
        "{{window}}", {"process": _views([])}
    )


def test_the_report_says_how_far_cost_and_waste_rest(tmp_path: Path) -> None:
    """174 R9: the report's *Coverage* lines say how far the cost per landed change and the waste
    share rest, the waste line naming the runs recorded before purposes, greyed under half."""
    root = _repo(tmp_path)
    _cost_window(root)
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    lines = {line.split(":")[0].strip("-* "): line for line in text.splitlines()}
    cost = lines["Coverage, cost per landed change"]
    assert cost.startswith("- Coverage, cost per landed change: 3 of 6 changes; missing: "), cost
    assert "built by hand 1" in cost and "no cost reported 1" in cost
    waste = lines["Coverage, waste share"]
    assert waste.startswith("- *Coverage, waste share: 3 of 7 changes"), waste
    assert "runs recorded before purposes 1" in waste and "2 runs untagged" in waste, waste
    assert waste.endswith("a hint: under half the changes*"), waste


# ---------------------------------------------------------------- the pipeline's figures (175)


@pytest.mark.portable
def test_none_reason_strips_close_s_words_as_before() -> None:
    """175 R13: the reason loses the `key=value` words close appends, and nothing else."""
    said = "none: no transcripts lead=failed runtime=failed"
    assert sdlc.retro._none_reason(said) == "no transcripts"
    assert sdlc.retro._none_reason("none: no transcripts") == "no transcripts"
    assert sdlc.retro._none_reason("full") is None


@pytest.mark.portable
def test_none_reason_returns_quickly_on_many_equals_tokens() -> None:
    """175 R13 (nit 2026-11-19-21): a hand-written coverage of many `a=b=c=d` tokens and a last
    token without `=` returns within a second of the child's own CPU, which a busy machine doesn't
    stretch (670 R16). It runs in a child process with a timeout, so a regression fails rather
    than hangs: `re` holds the GIL, so no thread's join could stop it."""
    child = (
        "import importlib.util, sys, time\n"
        "spec = importlib.util.spec_from_file_location('sdlc_nit', sys.argv[1])\n"
        "mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)\n"
        "said = 'none: by hand' + ' a=b=c=d' * 40 + ' plain'\n"
        "start = time.process_time(); got = mod.retro._none_reason(said)\n"
        "assert got == said.removeprefix('none:').strip(), got\n"
        "print(time.process_time() - start)\n"
    )
    try:
        done = subprocess.run(
            [sys.executable, "-c", child, str(ROOT / "scripts" / "sdlc.py")],
            capture_output=True, encoding="utf-8", timeout=60,
        )  # fmt: skip
    except subprocess.TimeoutExpired:
        pytest.fail("_none_reason backtracked for a minute")
    assert done.returncode == 0, done.stderr
    assert float(done.stdout) < 1.0, done.stdout


def _gate_file(*attempts: tuple) -> str:
    """A gate record as `factory.py gate` writes it: each attempt `(verdict, seconds, waited)`,
    `waited` None for one from before the `Waited:` line, and a fourth item `"round"` for a round
    check's attempt (321)."""
    sections = []
    for i, (verdict, seconds, waited, *scope) in enumerate(attempts, 1):
        wait = "" if waited is None else f"Waited: {waited}\n"
        said = "Scope: round\n" if scope == ["round"] else ""
        sections.append(
            f"## Attempt {i}\n\nVerdict: {verdict}\nCommand: true\n{said}Build: abc123\nExit: 0\n"
            f"Seconds: {seconds}\n{wait}Tree: unchanged\n\nLast 40 lines of its output:\n\n"
            f"    Seconds: 999\n"
        )
    return f"GATE: {attempts[-1][0]}\n\n" + "\n".join(sections)


def _land_step(moves: int = 0) -> str:
    return f"STEP: close\nROUND: 1\nMOVES: {moves}\nLIMIT: 3\nSINCE: 2026-10-01T10:00:00Z\n"


def _pipeline(root: Path) -> dict:
    return _retro(root)["pipeline"]


def _nulls_and_ns(value, path=()) -> list[tuple]:
    """Every `(path, key, value)` under `value` whose key is `n` or a rate, share, median, p85 or
    per-change figure."""
    found = []
    if isinstance(value, dict):
        for k, v in value.items():
            if k in ("n", "rate", "share", "median", "p85", "per_change"):
                found.append((path, k, v))
            found += _nulls_and_ns(v, (*path, k))
    return found


def test_pipeline_is_null_with_no_factory_change(tmp_path: Path) -> None:
    """175 R1, R12: a window of changes built by hand: every `n` 0 and every rate, share, median
    or percentile null, never 0; no `mends`, which `autonomy.spurious_stops` counts."""
    root = _repo(tmp_path)
    _close(root, "001-keep-one-draft")
    _close(root, "002-draft-titles", own=("Sdlc-Landed: by=person",))
    out = _pipeline(root)
    assert (out["factory"], out["by_hand"]) == (0, 2)
    for key in ("gates", "red_gate", "landing", "depth", "unreviewed"):
        assert key in out, key
    assert "mends" not in out
    assert out["gates"]["previous"] is None, "no retrospective before this window"
    found = _nulls_and_ns(out)
    assert any(k == "median" for _, k, _ in found) and any(k == "rate" for _, k, _ in found)
    wrong = [(p, k, v) for p, k, v in found if (v != 0 if k == "n" else v is not None)]
    assert not wrong, wrong


def test_pipeline_gates_by_window(tmp_path: Path) -> None:
    """175 R2: the round and landing gates' seconds and slot waits, median and nearest-rank 85th
    percentile, this window and the one before; an attempt without `Waited:` counts in
    `seconds.n` and not `wait.n`; the hand gate's record is in neither."""
    root = _repo(tmp_path)
    _factory(root, "001-old-run", {"decision.md": READY,
             "build/round-1.gate.md": _gate_file(("PASS", 5.0, 0.0))})  # fmt: skip
    _retrospective(root, "2026-10-05", "# Direction\n")
    _factory(root, "002-reopen-drafts", {
        "decision.md": READY,
        "build/round-1.gate.md": _gate_file(("FAIL", 10.0, 1.0), ("PASS", 20.0, 2.0)),
        "build/land-1.gate.md": _gate_file(("PASS", 50.0, 5.0)),
        "build/gate.md": _gate_file(("PASS", 999.0, 999.0)),
    }, closed="2026-10-06")  # fmt: skip
    _factory(root, "003-draft-titles", {
        "decision.md": READY,
        "build/round-1.gate.md": _gate_file(("PASS", 30.0, 3.0)),
        "build/round-2.gate.md": _gate_file(("PASS", 40.0, None)),
    }, closed="2026-10-07")  # fmt: skip
    gates = _pipeline(root)["gates"]
    assert gates["window"]["round"]["seconds"] == {"n": 4, "median": 25.0, "p85": 40.0}
    assert gates["window"]["round"]["wait"] == {"n": 3, "median": 2.0, "p85": 3.0}
    assert gates["window"]["land"]["seconds"] == {"n": 1, "median": 50.0, "p85": 50.0}
    assert gates["window"]["land"]["wait"] == {"n": 1, "median": 5.0, "p85": 5.0}
    assert gates["previous"]["round"]["seconds"] == {"n": 1, "median": 5.0, "p85": 5.0}
    assert gates["previous"]["land"]["seconds"] == {"n": 0, "median": None, "p85": None}


def test_patch_and_slow_gates_have_figures_of_their_own(tmp_path: Path) -> None:
    """619: a patch round's gate attempts (`build/patch-<k>.gate.md`) reach the `patch` figures
    and the slow gate's (`build/land-<n>.build.md`) the `build` figures, each with its seconds,
    slot wait and the last window's, and neither moves the `round` or `land` figures; the report
    prints a line for each."""
    root = _repo(tmp_path)
    _factory(root, "001-old-run", {
        "decision.md": READY,
        "build/patch-1.gate.md": _gate_file(("PASS", 100.0, 1.0)),
        "build/land-1.build.md": _gate_file(("PASS", 600.0, 0.0)).replace("GATE:", "BUILD:", 1),
    })  # fmt: skip
    _retrospective(root, "2026-10-05", "# Direction\n")
    _factory(root, "002-reopen-drafts", {
        "decision.md": READY,
        "build/round-1.gate.md": _gate_file(("PASS", 20.0, 2.0)),
        "build/land-1.gate.md": _gate_file(("PASS", 50.0, 5.0)),
        "build/patch-1.gate.md": _gate_file(("FAIL", 300.0, 3.0), ("PASS", 500.0, 4.0)),
        "build/patch-2.gate.md": _gate_file(("PASS", 400.0, None)),
        "build/land-1.build.md": _gate_file(("PASS", 900.0, 9.0)).replace("GATE:", "BUILD:", 1),
    }, closed="2026-10-06")  # fmt: skip
    out = _pipeline(root)
    gates = out["gates"]
    assert gates["window"]["patch"]["seconds"] == {"n": 3, "median": 400.0, "p85": 500.0}
    assert gates["window"]["patch"]["wait"] == {"n": 2, "median": 3.5, "p85": 4.0}
    assert gates["window"]["build"]["seconds"] == {"n": 1, "median": 900.0, "p85": 900.0}
    assert gates["window"]["round"]["seconds"] == {"n": 1, "median": 20.0, "p85": 20.0}
    assert gates["window"]["land"]["seconds"] == {"n": 1, "median": 50.0, "p85": 50.0}
    assert gates["previous"]["patch"]["seconds"] == {"n": 1, "median": 100.0, "p85": 100.0}
    assert gates["previous"]["build"]["seconds"] == {"n": 1, "median": 600.0, "p85": 600.0}
    assert gates["previous"]["round"]["seconds"]["n"] == 0
    assert gates["previous"]["land"]["seconds"]["n"] == 0
    assert out["red_gate"]["builds"] == 1, "a patch gate is no build round's"
    speed = _part(_report(root), "Speed")
    assert "- Patch round gates, this window: median 400s, 85th percentile 500s, over 3" in speed
    assert "- Slow build gates, this window: median 900s, 85th percentile 900s, over 1" in speed
    assert "- Patch round gates, the last: median 100s" in speed, speed


ACCEPTED = (
    "ACCEPT: PASS\n\n## Attempt 1\n\nVerdict: FAIL\nBuild: abc123\n\n- It holds: exit 1, failed\n"
    "    Seconds: 999\n\n## Attempt 2\n\nVerdict: PASS\nBuild: abc124\nBy: train\n\n"
    "- It holds: exit 0, passed, 4.0s\n    - It lies: exit 0, passed, 999.0s\n"
    "- It: is slow: exit 0, passed, 30.0s, left ?? x.txt, ?? y.txt\n    (no output)\n"
    "- It hangs: timed out after 9s, 9.1s\n    stopped\n- problem: a check had no block\n"
)


def test_acceptance_checks_are_timed_by_name(tmp_path: Path) -> None:
    """619: each check line's seconds in `build/land-accept.md` reach `accepts`: their spread,
    the lines from before seconds were kept counted apart and in no figure, the landing's
    `checks` step from `runs/land-times.jsonl` (its `recheck` not) beside it, and the slowest
    checks by name and change; the report prints a line from it."""
    root = _repo(tmp_path)
    _factory(root, "001-reopen-drafts", {"decision.md": READY,
             "build/land-accept.md": ACCEPTED})  # fmt: skip
    times = [{"step": "checks", "round": 1, "seconds": 40.0},
             {"step": "recheck", "round": 1, "seconds": 999.0},
             {"step": "checks", "round": 2, "seconds": 60.0}]  # fmt: skip
    _factory(root, "002-draft-titles", {
        "decision.md": READY,
        "build/land-accept.md": ACCEPTED.split("\n\n## Attempt 2")[0] + "\n",
        "runs/land-times.jsonl": "".join(json.dumps(t) + "\n" for t in times),
    })  # fmt: skip
    _close(root, "003-by-hand")
    accepts = _pipeline(root)["accepts"]
    assert accepts["seconds"] == {"n": 3, "median": 9.1, "p85": 30.0}
    assert accepts["untimed"] == 2, "a line from before seconds were kept is never 0s"
    assert accepts["step"] == {"n": 2, "median": 50.0, "p85": 60.0}
    assert accepts["slowest"] == [
        {"change": "001-reopen-drafts", "name": "It: is slow", "median": 30.0, "n": 1},
        {"change": "001-reopen-drafts", "name": "It hangs", "median": 9.1, "n": 1},
        {"change": "001-reopen-drafts", "name": "It holds", "median": 4.0, "n": 1},
    ]
    speed = _part(_report(root), "Speed")
    assert (
        "- Acceptance checks: median 9.1s, 85th percentile 30s, over 3 (2 untimed, from before "
        "their seconds were kept); the landing's checks step median 50s, 85th percentile 60s, "
        "over 2; slowest It: is slow (001-reopen-drafts) 30s, It hangs (001-reopen-drafts) "
        "9.1s, It holds (001-reopen-drafts) 4s."
    ) in speed, speed


def test_an_accept_line_reads_back_its_seconds() -> None:
    """619: each check line of an accept record as `{"name", "seconds"}`, oldest attempt first,
    seconds None for a line written before they were kept; an indented output line and a
    `problem` line are never a check's."""
    assert sdlc.run_records.accept_check_times(ACCEPTED) == [
        {"name": "It holds", "seconds": None},
        {"name": "It holds", "seconds": 4.0},
        {"name": "It: is slow", "seconds": 30.0},
        {"name": "It hangs", "seconds": 9.1},
    ]
    assert sdlc.run_records.accept_check_times("") == []


def _from_check(i: int) -> str:
    """Attempt `i` as `factory.py snapshot` takes one from a `check` (559)."""
    return (
        f"\n## Attempt {i}\n\nVerdict: PASS\nCommand: true\nBuild: abc124\nExit: 0\n"
        "Python: python3\nFrom: check, 570.0s, ended 2026-10-06T10:00:00Z\nTree: unchanged\n\n"
        "Last 80 lines of its output:\n\n    in the session that ran the check\n"
    )


def test_a_gate_from_a_check_is_told_apart(tmp_path: Path) -> None:
    """559 R17: a round attempt taken from a `check` moves `from_check` alone, in this window and
    the last: the gates' seconds and waits are what they are without it, and the report's round
    line names the count only when there is one."""
    found, texts = [], []
    for taken in ("", _from_check(2)):
        where = tmp_path / ("with" if taken else "without")
        where.mkdir()
        root = _repo(where)
        gate = _gate_file(("FAIL", 10.0, 1.0)) + taken
        _factory(root, "001-old-run", {"decision.md": READY, "build/round-1.gate.md": gate})
        _retrospective(root, "2026-10-05", "# Direction\n")
        _factory(root, "002-reopen-drafts", {
            "decision.md": READY, "build/round-1.gate.md": gate,
            "build/land-1.gate.md": _gate_file(("PASS", 50.0, 5.0)),
        }, closed="2026-10-06")  # fmt: skip
        out = _retro(root)
        found.append(out["pipeline"]["gates"])
        texts.append(sdlc.retro._pipeline_speed_text(out["pipeline"], {}))
    for side in ("window", "previous"):
        without, with_one = (dict(g[side]["round"]) for g in found)
        assert (without.pop("from_check"), with_one.pop("from_check")) == (0, 1), side
        assert with_one == without and without["seconds"]["n"] == 1, side
        assert "from_check" not in found[1][side]["land"]
    assert [t.count("taken from a check") for t in texts] == [0, 2], texts
    [line] = [x for x in texts[1].splitlines() if x.startswith("- Round gates, this window")]
    assert "1 more taken from a check" in line, line


def test_pipeline_red_gate_rate(tmp_path: Path) -> None:
    """175 R4: a build is red when any attempt of its round gate failed: one red-then-green build
    and one green build is a rate of 0.5."""
    root = _repo(tmp_path)
    _factory(root, "001-reopen-drafts", {"decision.md": READY,
             "build/round-1.gate.md": _gate_file(("FAIL", 1, 0), ("PASS", 1, 0))})  # fmt: skip
    _factory(root, "002-draft-titles", {"decision.md": READY,
             "build/round-1.gate.md": _gate_file(("PASS", 1, 0))})  # fmt: skip
    _close(root, "003-by-hand")
    assert _pipeline(root)["red_gate"] == {"builds": 2, "red": 1, "rate": 0.5, "n": 2}


def _train_record(name: str, k: int, *gates: str) -> str:
    return f"# {name} — landing train\n\nTRAIN: {k} of 2\nSTACKED ON: main\n" + "".join(
        f"{g}\n" for g in gates
    )


def test_pipeline_landing_train_figures(tmp_path: Path) -> None:
    """175 R5: the landing's gates, ejections by cause, bisections (a red gate over a prefix
    above 1, counted once though two changes' records name it), base moves, accept stops and
    conflicts, over the factory changes with a landing record; one without is missing."""
    root = _repo(tmp_path)
    red = "GATE: 2 FAIL abcdef012345 002-draft-titles/build/land-1.gate.md"
    one = "GATE: 1 PASS 0123456789ab 001-reopen-drafts/build/land-1.gate.md"
    tip = "GATE: 2 PASS fedcba987654 002-draft-titles/build/land-2.gate.md"
    ejected = json.dumps({"at": "2026-10-01T10:00:00Z", "land": 1, "cause": "gate"}) + "\n"
    # 581 R5: a train halted on a change's patch rounds puts it back with the cause `patch`.
    halted = json.dumps({"at": "2026-10-01T11:00:00Z", "land": 1, "cause": "patch"}) + "\n"
    _factory(root, "001-reopen-drafts", {
        "decision.md": READY, "runs/land-step.md": _land_step(2),
        "runs/land-train.md": _train_record("001-reopen-drafts", 1, red, one),
        "build/land-1.gate.md": _gate_file(("PASS", 1, 0)),
        "build/land-accept.md": _gate_file(("FAIL", 1, 0), ("PASS", 1, 0)),
        "runs/land-times.jsonl": json.dumps({"step": "resolve", "round": 1, "seconds": 4.0})
        + "\n" + json.dumps({"step": "gate", "round": 1, "seconds": 9.0}) + "\n",
        "conflicts.md": "# Conflicts\n\n## Resolved\n\n- a.py\n- b.py\n- a.py\n",
        "runs/ejections.jsonl": halted,
    })  # fmt: skip
    _factory(root, "002-draft-titles", {
        "decision.md": READY, "runs/land-step.md": _land_step(2),
        "runs/land-train.md": _train_record("002-draft-titles", 2, red, tip),
        "build/land-1.gate.md": _gate_file(("FAIL", 1, 0)),
        "build/land-2.gate.md": _gate_file(("PASS", 1, 0)),
        "runs/ejections.jsonl": ejected,
    })  # fmt: skip
    _factory(root, "003-shipped-by-hand", {"decision.md": READY})
    _close(root, "004-by-hand")
    pipeline = _pipeline(root)
    landing = pipeline["landing"]
    text = sdlc.retro._pipeline_speed_text(pipeline, {})
    assert (
        "- Ejections: 2 (gate 1, review 0, refusal 0, stop 0, patch 1, marshal 0), in 2 of 2"
        in text
    )
    assert landing["n"] == 2
    assert landing["coverage"] == {"measured": 2, "of": 4, "greyed": False}
    assert landing["missing_because"] == {"built by hand": 1, "no landing record": 1}
    assert landing["gates"] == {"total": 3, "per_change": 1.5}
    assert landing["ejections"]["gate"] == 1 and landing["ejections"]["review"] == 0
    assert landing["ejections"]["patch"] == 1, "581 R5: a patch halt is counted by its cause"
    assert (landing["ejections"]["total"], landing["ejections"]["changes"]) == (2, 2)
    assert landing["bisections"] == {"total": 1, "per_change": 0.5}
    assert landing["base_moves"] == {"total": 4, "per_change": 2.0, "changes": 2}
    assert landing["accept_stops"] == {"total": 2, "changes": 1, "per_change": 1.0}
    assert landing["conflicts"] == {"landing": 1, "ship": 2}
    assert sdlc.CONFLICTS == sdlc.run_records.CONFLICTS, "one name for the record"


def test_a_marshal_put_back_counts_as_its_own_cause(tmp_path: Path) -> None:
    """596 R15: a change the marshal put back (`cause` `marshal` in its `runs/ejections.jsonl`)
    is counted under its own cause, beside the others and never folded into one of them; a window
    with none counts it 0."""
    root = _repo(tmp_path)
    red = "GATE: 1 PASS 0123456789ab 001-reopen-drafts/build/land-1.gate.md"
    put_back = json.dumps({"at": "2026-10-01T10:00:00Z", "land": 1, "cause": "marshal"}) + "\n"
    _factory(root, "001-reopen-drafts", {
        "decision.md": READY, "runs/land-step.md": _land_step(2),
        "runs/land-train.md": _train_record("001-reopen-drafts", 1, red),
        "build/land-1.gate.md": _gate_file(("PASS", 1, 0)),
        "runs/ejections.jsonl": put_back,
    })  # fmt: skip
    pipeline = _pipeline(root)
    landing = pipeline["landing"]
    assert landing["ejections"]["marshal"] == 1, landing["ejections"]
    assert landing["ejections"]["gate"] == 0 and landing["ejections"]["patch"] == 0
    text = sdlc.retro._pipeline_speed_text(pipeline, {})
    assert "(gate 0, review 0, refusal 0, stop 0, patch 0, marshal 1)" in text, text


def _ejected(*causes: str) -> str:
    return "".join(
        json.dumps({"at": "2026-10-01T10:00:00Z", "land": 1, "cause": c}) + "\n" for c in causes
    )


def test_the_retro_counts_round_check_misses(tmp_path: Path) -> None:
    """321 R8: over the landed changes whose round gate ran a round check, the share a landing's
    gate then ejected; a change gated in full, or not landed, never counts. The round checks'
    seconds are a spread of their own, and each pillar's text prints its line."""
    root = _repo(tmp_path)
    fast = _gate_file(("FAIL", 10.0, 1.0, "round"), ("PASS", 20.0, 2.0, "round"))
    _factory(root, "001-missed", {
        "decision.md": READY, "runs/land-step.md": _land_step(),
        "build/round-1.gate.md": fast, "runs/ejections.jsonl": _ejected("gate", "review", "gate"),
    })  # fmt: skip
    _factory(root, "002-caught", {
        "decision.md": READY, "runs/land-step.md": _land_step(),
        "build/round-1.gate.md": _gate_file(("PASS", 30.0, 3.0, "round")),
        "runs/ejections.jsonl": _ejected("review"),
    })  # fmt: skip
    _factory(root, "003-full", {
        "decision.md": READY, "runs/land-step.md": _land_step(),
        "build/round-1.gate.md": _gate_file(("PASS", 300.0, 9.0)),
        "runs/ejections.jsonl": _ejected("gate"),
    })  # fmt: skip
    _factory(root, "004-unlanded", {"decision.md": READY,
             "build/round-1.gate.md": _gate_file(("PASS", 40.0, 4.0, "round"))})  # fmt: skip
    out = _pipeline(root)
    assert out["round_check"] == {"changes": 2, "missed": 1, "ejections": 2, "rate": 0.5, "n": 2}
    spread = out["gates"]["window"]["round_check"]
    assert spread["seconds"] == {"n": 4, "median": 25.0, "p85": 40.0}
    assert spread["wait"] == {"n": 4, "median": 2.5, "p85": 4.0}
    assert out["gates"]["window"]["round"]["seconds"]["n"] == 5, "every round gate, as before"
    text = _report(root)
    assert "- Round-check misses: 1 of 2 changes (rate 0.5)." in _part(text, "Quality")
    speed = _part(text, "Speed")
    assert "- Round check gates, this window: median 25s, 85th percentile 40s, over 4" in speed


def _land_gate(seconds: float | None, scope: str | None = None, remote: str | None = None) -> str:
    """A landing gate record of one PASS: one that ran `seconds`, a `land_rest` run with `scope`,
    one a `remote` decided (572), or, with `seconds` None, a reused PASS that ran nothing (484
    R3)."""
    said = f"Scope: {scope}\n" if scope else ""
    said += f"Remote: {remote}\n" if remote else ""
    if seconds is None:
        said += "Reused: round-1 attempt 1, tree 0123456789abcdef\n"
    ran = "Exit: reused\n" if seconds is None else f"Exit: 0\nSeconds: {seconds}\nWaited: 0.0\n"
    return (
        f"GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nCommand: true\n{said}Build: abc123\n"
        f"{ran}Tree: unchanged\n\nLast 80 lines of its output:\n\n    Seconds: 999\n"
    )


def test_the_pipeline_counts_how_landings_were_gated(tmp_path: Path) -> None:
    """484 R12: over the changes a factory landing made, each `gate=` kind and `unknown` for a
    line without one; `alone`, the landed changes in a train of one, of those with a train line;
    the landing gate attempts that ran, `check`'s and `land_rest`'s seconds apart, a reused one
    adding none (R10); `saved_s`, the estimate; and `ready_wait` split between changes that landed
    alone and in trains of two or more. A change built by hand counts nowhere. The report prints
    one line from it under the landing figures. 572 R9: a full landing attempt a `land_remote`
    decided counts in `land_remote`'s figure alone, never `check`'s or the estimate's."""
    root = _repo(tmp_path)
    window = [
        ("001-full", "by=auto gate=full", "1 of 1", _land_gate(300.0), 10),
        ("002-reused", "by=person gate=reused", "1 of 1", _land_gate(None), 4),
        ("003-rest", "by=auto gate=rest", "1 of 1", _land_gate(100.0, "land_rest"), 6),
        ("004-under", "by=auto gate=train", "1 of 2", None, 30),
        ("005-tip", "by=auto gate=full", "2 of 2", _land_gate(500.0), 50),
        ("006-ungated", "by=autopilot gate=none", "1 of 1", None, 8),
        ("007-before", "by=person", None, None, 90),
        ("008-remote", "by=auto gate=full", "1 of 1", _land_gate(900.0, remote="land_remote"), 20),
    ]
    for name, landed, train, gate, wait in window:
        files = {"decision.md": READY, "runs/land-step.md": _land_step()}
        if train:
            files["runs/land-train.md"] = f"# {name} — landing train\n\nTRAIN: {train}\n"
        if gate:
            files["build/land-1.gate.md"] = gate
        lead = (f"Sdlc-Lead: lead=100 queued=1 agents=1 idle=1 ready_wait={wait} landing=1 "
                "source=git")  # fmt: skip
        _factory(root, name, files, own=(f"Sdlc-Landed: {landed}",), trailers=(lead,))
    _close(root, "009-by-hand")
    out = _pipeline(root)
    gated = out["landing"]["gated"]
    assert gated["kinds"] == {"full": 3, "reused": 1, "rest": 1, "train": 1, "pr": 0, "none": 1,
                              "unknown": 1, "n": 8}  # fmt: skip
    assert gated["alone"] == {"changes": 5, "n": 7}
    assert gated["seconds"] == {"check": {"median": 400.0, "n": 2},
                                "land_rest": {"median": 100.0, "n": 1},
                                "land_remote": {"median": 900.0, "n": 1}}  # fmt: skip
    assert gated["saved_s"] == {"estimate": 700.0, "n": 2}, "reused x 400 + rest x (400 - 100)"
    assert gated["ready_wait"] == {"alone": {"median": 8.0, "n": 5},
                                   "trains": {"median": 40.0, "n": 2}}  # fmt: skip
    assert out["gates"]["window"]["land"]["seconds"]["n"] == 4, "R10: a reused attempt adds none"
    [rest] = sdlc.run_records.read_gate_attempts(_land_gate(100.0, "land_rest"))
    assert (rest["scope"], rest["seconds"]) == ("land_rest", 100.0), "R10: never full"
    [reused] = sdlc.run_records.read_gate_attempts(_land_gate(None))
    assert reused["seconds"] is None
    speed = _part(_report(root), "Speed")
    assert ("- Landings gated: full 3, reused 1, rest 1, train 1, pr 0, none 1, unknown 1, of 8; "
            "alone "
            "5 of 7; landing gates ran check median 400s (2), land_rest median 100s (1), "
            "land_remote median 900s (1); saved about 700s (an estimate); ready and waiting alone "
            "median 8 (5), in trains median 40 (2).") in speed, speed  # fmt: skip


def test_gated_leaves_bisect_attempts_out_of_checks_median(tmp_path: Path) -> None:
    """564 R10: a bisected prefix's `bisect_check` attempt, in the landing gate record of a change
    under a train's tip, moves neither `check`'s median nor `land_rest`'s."""
    root = _repo(tmp_path)
    window = [
        ("001-under", "gate=train", "1 of 2", _land_gate(5.0, "bisect")),
        ("002-tip", "gate=full", "2 of 2", _land_gate(300.0)),
    ]
    for name, landed, train, gate in window:
        files = {"decision.md": READY, "runs/land-step.md": _land_step(),
                 "runs/land-train.md": f"# {name} — landing train\n\nTRAIN: {train}\n",
                 "build/land-1.gate.md": gate}  # fmt: skip
        _factory(root, name, files, own=(f"Sdlc-Landed: by=auto {landed}",))
    [bisect] = sdlc.run_records.read_gate_attempts(_land_gate(5.0, "bisect"))
    assert bisect["scope"] == "bisect", "never full"
    gated = _pipeline(root)["landing"]["gated"]
    assert gated["seconds"] == {"check": {"median": 300.0, "n": 1},
                                "land_rest": {"median": None, "n": 0},
                                "land_remote": {"median": None, "n": 0}}, gated  # fmt: skip


def test_a_landing_gated_by_its_pull_request_counts_as_pr(tmp_path: Path) -> None:
    """708 R11: `gate=pr` is a kind of its own, never `unknown`, and its `pr_rest` attempt moves
    neither `check`'s median nor `land_rest`'s."""
    root = _repo(tmp_path)
    files = {"decision.md": READY, "runs/land-step.md": _land_step(),
             "runs/land-train.md": "# 001-pr — landing train\n\nTRAIN: 1 of 1\n",
             "build/land-1.gate.md": _land_gate(20.0, "pr_rest")}  # fmt: skip
    _factory(root, "001-pr", files, own=("Sdlc-Landed: by=person gate=pr",))
    gated = _pipeline(root)["landing"]["gated"]
    assert (gated["kinds"]["pr"], gated["kinds"]["unknown"], gated["kinds"]["n"]) == (1, 0, 1)
    assert gated["seconds"]["check"]["n"] == gated["seconds"]["land_rest"]["n"] == 0, gated
    assert "pr 1, none 0, unknown 0, of 1" in _part(_report(root), "Speed")


def test_the_pipeline_counts_what_made_each_landing_ask(tmp_path: Path) -> None:
    """817 R9, R10: over the window's factory landings, each kind's `raised` count, the running
    `clearing`, `none`, and `unrecorded` for a line without `signals=` or with `unknown`, never
    none; the report prints one line after `Landings gated:`."""
    root = _repo(tmp_path)
    window = [
        ("001-several", "by=person signals=finding,checks gate=full"),
        ("002-one", "by=autopilot signals=checks gate=full"),
        ("003-clear", "by=auto signals=none gate=reused"),
        ("004-before", "by=person gate=full"),
        ("005-unread", "by=person signals=unknown gate=full"),
    ]
    for name, landed in window:
        files = {"decision.md": READY, "runs/land-step.md": _land_step()}
        _factory(root, name, files, own=(f"Sdlc-Landed: {landed}",))
    _close(root, "006-by-hand")
    signals = _pipeline(root)["landing"]["signals"]
    raised = {k: v for k, v in signals["raised"].items() if v}
    assert raised == {"finding": 1, "checks": 2}, signals["raised"]
    # A host with no skills' cases counts no `cases` kind (170 R11).
    assert list(signals["raised"]) == [k for k in sdlc.metrics.LANDED_SIGNALS if k != "cases"]
    assert (signals["none"], signals["unrecorded"], signals["n"]) == (1, 2, 5), signals
    assert signals["clearing"] == [
        {"kinds": ["checks"], "cleared": 1}, {"kinds": ["finding"], "cleared": 2},
    ], signals["clearing"]  # fmt: skip
    speed = _part(_report(root), "Speed")
    line = ("- Landing signals: raised finding 1, checks 2; removed in turn, clearing checks 1, "
            "finding 2; none 1; unrecorded 2; of 5.")  # fmt: skip
    assert line in speed, speed
    assert speed.index("- Landings gated:") < speed.index(line)


def _cleared(*changes: str) -> list[tuple[str, int]]:
    """`_clearing()` over changes each raising the kinds `changes` names, comma-joined, as
    `(kinds joined by +, cleared)` steps."""
    steps = sdlc.retro._clearing([c.split(",") for c in changes])
    return [("+".join(s["kinds"]), s["cleared"]) for s in steps]


def test_clearing_removes_the_kind_that_clears_the_most_first() -> None:
    """817 R9: the running count removes, at each step, the kind that leaves the most changes with
    nothing raised, which needn't be the commonest: `checks` is raised most, `shown` clears
    first."""
    changes = ("checks,finding", "checks,finding", "checks,shown", "shown")
    assert _cleared(*changes) == [("shown", 1), ("checks", 2), ("finding", 4)]


def test_clearing_settles_a_tie_by_the_kinds_order() -> None:
    """817 R9: two kinds clearing as many go in `SIGNAL_KINDS` order: `finding` before `checks`."""
    assert _cleared("checks", "finding") == [("finding", 1), ("checks", 2)]


def test_clearing_removes_a_pair_no_one_kind_clears() -> None:
    """817 R9: where no single kind clears another change, the pair that clears the most is one
    step: `open` with `assumed`, which an assumed default always raises together."""
    assert _cleared("assumed,open", "open,assumed", "sensitive") == [
        ("sensitive", 1), ("open+assumed", 3),
    ]  # fmt: skip


def test_clearing_stops_at_seven_steps_all_cleared_or_nothing_more() -> None:
    """817 R9: the count stops after `CLEARING_STEPS` steps, once every change is cleared, or once
    neither a kind nor a pair clears any more; a change recorded `none` is never in it."""
    assert sdlc.retro.CLEARING_STEPS == 7
    eight = ("sensitive", "irreversible", "issue", "ci", "behind", "impact", "escalated", "open")
    assert [c for c, _ in _cleared(*eight)] == list(eight[:7])
    assert _cleared("issue", "issue") == [("issue", 2)], "all cleared"
    assert _cleared("sensitive", "issue,ci,behind") == [("sensitive", 1)], "nothing more clears"
    assert sdlc.retro._clearing([[], []]) == []


def test_the_landing_signals_line_says_when_none_were_raised() -> None:
    """817 R10: the line says `no signal recorded` when no kind was raised, and a report whose
    figures are from before the field gets none."""
    quiet = {"raised": dict.fromkeys(sdlc.metrics.LANDED_SIGNALS, 0), "clearing": [],
             "none": 2, "unrecorded": 1, "n": 3}  # fmt: skip
    assert sdlc.retro._signals_text(quiet) == [
        "- Landing signals: no signal recorded; none 2; unrecorded 1; of 3."
    ]
    assert sdlc.retro._signals_text(None) == []
    paired = {**quiet, "raised": {**quiet["raised"], "open": 2, "assumed": 2},
              "clearing": [{"kinds": ["open", "assumed"], "cleared": 2}]}  # fmt: skip
    assert sdlc.retro._signals_text(paired) == [
        "- Landing signals: raised open 2, assumed 2; removed in turn, clearing open+assumed 2; "
        "none 2; unrecorded 1; of 3."
    ]


def test_landings_gated_is_null_with_nothing_to_count(tmp_path: Path) -> None:
    """484 R12: with no factory landing, every count is 0 and every median and the estimate
    null, never 0."""
    root = _repo(tmp_path)
    _factory(root, "001-unlanded", {"decision.md": READY})
    gated = _pipeline(root)["landing"]["gated"]
    assert gated["kinds"]["n"] == 0 and gated["alone"] == {"changes": 0, "n": 0}
    assert gated["seconds"]["check"] == {"median": None, "n": 0}
    assert gated["saved_s"] == {"estimate": None, "n": 0}
    assert gated["ready_wait"]["alone"] == {"median": None, "n": 0}


def test_round_check_misses_need_a_scoped_change(tmp_path: Path) -> None:
    """321 R8: with no landed change gated by a round check, nothing is divided: the rate is null,
    never 0, and `pipeline_counts()` says the change wasn't scoped."""
    root = _repo(tmp_path)
    _factory(root, "001-full", {
        "decision.md": READY, "runs/land-step.md": _land_step(),
        "build/round-1.gate.md": _gate_file(("PASS", 300.0, 9.0)),
        "runs/ejections.jsonl": _ejected("gate"),
    })  # fmt: skip
    out = _pipeline(root)
    assert out["round_check"] == {"changes": 0, "missed": 0, "ejections": 0, "rate": None, "n": 0}
    assert out["gates"]["window"]["round_check"]["seconds"]["n"] == 0
    counts = sdlc.run_records.pipeline_counts(
        lambda rel: {"decision.md": READY, "runs/ejections.jsonl": _ejected("gate", "review")}.get(
            rel
        ),
        lambda rel: "",
    )
    assert (counts["scoped"], counts["gate_ejections"]) == (False, 1)
    assert "- Round-check misses: 0 of 0 changes (rate —)." in _part(_report(root), "Quality")


def test_pipeline_depth_share(tmp_path: Path) -> None:
    """175 R7: the share of factory runs whose last step record says `DEPTH: full`; a run from
    before the line is missing, never light."""
    root = _repo(tmp_path)
    step = "STEP: approve\nROUND: 1\nLIMIT: 3\nREVIEWERS: code\nSINCE: 2026-10-01T10:00:00Z\n"
    _factory(root, "001-full", {"decision.md": READY, "runs/step.md": step + "DEPTH: full\n"})
    _factory(root, "002-light", {"decision.md": READY, "runs/step.md": step + "DEPTH: light\n"})
    _factory(root, "003-older", {"decision.md": READY, "runs/step.md": step})
    _close(root, "004-by-hand")
    depth = _pipeline(root)["depth"]
    assert (depth["full"], depth["light"], depth["share"], depth["n"]) == (1, 1, 0.5, 2)
    assert depth["coverage"] == {"measured": 2, "of": 3, "greyed": False}
    assert depth["missing_because"] == {"depth not recorded": 1}


def test_pipeline_unreviewed_landings(tmp_path: Path) -> None:
    """175 R8: the landings `Sdlc-Landed` says left paths no review read, by its `unreviewed=`:
    a count above 0, `unknown`, or 0; a landing from before the field is missing."""
    root = _repo(tmp_path)
    for i, landed in enumerate(("by=auto unreviewed=3", "by=person unreviewed=unknown",
                                "by=auto unreviewed=0", "by=person"), 1):  # fmt: skip
        _factory(root, f"00{i}-landing", {"decision.md": READY}, own=(f"Sdlc-Landed: {landed}",))
    _close(root, "005-by-hand")
    out = _pipeline(root)["unreviewed"]
    assert {k: out[k] for k in ("with_paths", "paths", "unknown", "none", "n")} == {
        "with_paths": 1, "paths": 3, "unknown": 1, "none": 1, "n": 3,
    }  # fmt: skip
    assert out["missing_because"] == {"unreviewed not recorded": 1}


def test_retro_prints_each_changes_pipeline_only_with_metrics(tmp_path: Path, capsys) -> None:
    """175 R11: `pipeline.changes` is each change's own figures, printed only with `--metrics`."""
    root = _repo(tmp_path)
    _factory(root, "001-reopen-drafts", {"decision.md": READY,
             "build/round-1.gate.md": _gate_file(("PASS", 1, 0))})  # fmt: skip
    sdlc.retro.cmd_retro(root)
    lean = json.loads(capsys.readouterr().out)["pipeline"]
    assert "changes" not in lean and lean["red_gate"]["builds"] == 1
    sdlc.retro.cmd_retro(root, metrics=True)
    changes = json.loads(capsys.readouterr().out)["pipeline"]["changes"]
    assert [c["name"] for c in changes] == ["001-reopen-drafts"]


# ---------------------------------------------------------------- workarounds (180)


def _hand(root: Path, subject: str, files: dict[str, str]) -> str:
    """A commit on the base branch as a person or a command would make it: `files` written whole,
    `{rel: text}`, under `subject`. Its short sha."""
    for rel, body in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", subject)
    return _git(root, "rev-parse", "--short", "HEAD")


INBOX_PATH = ".sdlc/work/inbox.md"


def _register(*ids: str) -> str:
    return "# Inbox\n" + "".join(f"\n## [{i}] [idea] Entry {i}\n" for i in ids)


def _workarounds(root: Path) -> dict:
    return _retro(root)["simplicity"]["workarounds"]


@pytest.mark.parametrize("hand", [True, False])
def test_a_hand_commit_on_the_base_is_outside_the_loop(tmp_path: Path, hand: bool) -> None:
    """180 R1: a commit on the base branch that no change, register commit, release, setup or
    drop made counts as outside the loop; each command's own commit counts 0."""
    root = _repo(tmp_path)
    _record(root)
    _close(root, "001-reopen-drafts", based=True)
    _hand(root, "File 2026-10-02-1", {INBOX_PATH: _register("2026-10-02-1")})
    _hand(root, "File 2026-10-02-2; Triage #4",
          {INBOX_PATH: _register("2026-10-02-1", "2026-10-02-2")})  # fmt: skip
    _hand(root, "Release 1.2.0", {"VERSION": "1.2.0\n"})
    _hand(root, "Refresh the sdlc setup for 1.2.0", {".sdlc/setup.json": "{}\n"})
    sha = _hand(root, "tidy the readme", {"README.md": "tidied\n"}) if hand else None
    _drop(root, "002-draft-sync")
    _close(root, "003-draft-titles", based=True)
    before = _state(root)
    out = _workarounds(root)
    assert _state(root) == before, "read-only (R8)"
    outside = out["outside"]
    assert outside["count"] == (1 if hand else 0), outside
    assert outside["rows"] == ([{"sha": sha, "subject": "tidy the readme"}] if hand else [])
    assert outside["n"] == (10 if hand else 9), "every first-parent commit in the window"
    assert out["hand_record"]["count"] == 0 and out["hand_record"]["n"] == outside["n"]
    assert out["unknown"]["count"] == 0


def test_the_window_starts_after_the_repo_took_the_plugin_up(tmp_path: Path) -> None:
    """180 R1: with no retrospective, the window runs from the adoption commit, and nothing before
    it, the adoption included, is a workaround."""
    root = _repo(tmp_path)
    _hand(root, "an early commit", {"src/drafts.py": "early\n"})
    _hand(root, "Set the repo up for the sdlc plugin", {".sdlc/config.toml": ""})
    sha = _hand(root, "tidy the readme", {"README.md": "tidied\n"})
    _close(root, "001-reopen-drafts", based=True)
    out = _workarounds(root)
    assert out["outside"]["rows"] == [{"sha": sha, "subject": "tidy the readme"}]
    assert out["outside"]["n"] == 3


def test_a_hand_commit_to_a_record_is_told_from_one_to_code(tmp_path: Path) -> None:
    """180 R2: an outside commit touching a record counts as `hand_record`; one touching only code
    as `outside`."""
    root = _repo(tmp_path)
    _record(root)
    _close(root, "001-reopen-drafts", based=True)
    fixed = _hand(root, "put the entry back", {INBOX_PATH: _register("2026-10-02-1")})
    code = _hand(root, "quick fix", {"src/drafts.py": "fixed\n"})
    out = _workarounds(root)
    assert out["hand_record"]["rows"] == [{"sha": fixed, "subject": "put the entry back"}]
    assert out["outside"]["rows"] == [{"sha": code, "subject": "quick fix"}]
    assert out["hand_record"]["count"] == out["outside"]["count"] == 1


def test_an_entry_filed_again_after_it_was_retired_is_restored(tmp_path: Path) -> None:
    """180 R3: the register gaining an id it held before, from before the window too, is a
    restoration; a new id is not."""
    root = _repo(tmp_path)
    _hand(root, "File 2026-10-02-1", {INBOX_PATH: _register("2026-10-02-1")})
    _record(root)
    _close(root, "001-reopen-drafts", based=True, texts={INBOX_PATH: _register()})
    again = _hand(root, "File 2026-10-02-1", {INBOX_PATH: _register("2026-10-02-1")})
    _hand(root, "File 2026-10-03-1", {INBOX_PATH: _register("2026-10-02-1", "2026-10-03-1")})
    _hand(root, "Update 2026-10-03-1",
          {INBOX_PATH: _register("2026-10-02-1").replace("Entry", "An entry") +
           "\n## [2026-10-03-1] [idea] Renamed\n"})  # fmt: skip
    before = _state(root)
    out = _workarounds(root)["restored"]
    assert _state(root) == before
    assert out == {
        "count": 1, "n": 2,
        "rows": [{"id": "2026-10-02-1", "sha": again, "subject": "File 2026-10-02-1"}],
        "missing_because": {},
    }  # fmt: skip


def test_a_change_with_no_start_leaves_its_commits_unknown(tmp_path: Path, monkeypatch) -> None:
    """180 R7: with no start, a change claims only its own last commit; the commits before it are
    unknown, never outside, and a problem names the change."""
    root = _repo(tmp_path)
    _record(root)
    _close(root, "001-reopen-drafts", later=("src/drafts.py",))
    monkeypatch.setattr(sdlc, "_change_base", lambda *a: None)
    out = _retro(root)
    found = out["simplicity"]["workarounds"]
    assert found["outside"]["count"] == 0 and found["hand_record"]["count"] == 0
    assert found["unknown"]["count"] == 1
    # Seed 2026-11-20-15: the unknown block carries its `n`, as each other count does.
    assert found["unknown"]["n"] == found["outside"]["n"] > 0
    assert [r["subject"] for r in found["unknown"]["rows"]] == ["ship 001-reopen-drafts"]
    # Nit 2026-11-19-56: each unknown commit names the change whose start couldn't be found.
    assert [r["change"] for r in found["unknown"]["rows"]] == ["001-reopen-drafts"]
    assert any(p.startswith("001-reopen-drafts: its start is unknown") for p in out["problems"])


def test_with_no_factory_change_the_overrides_are_null(tmp_path: Path) -> None:
    """180 R7: no change in the window was the factory's, so no override count is 0: each is
    null over an `n` of 0."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", based=True)
    over = _workarounds(root)["overrides"]
    assert over == {
        "ejections": {"count": None, "by_cause": {}, "n": 0},
        "stops": {"count": None, "n": 0},
        "fixes": {"count": None, "n": 0},
    }


def _factory_texts(name: str, rows: list[dict], asks: int = 0, garbled: bool = False) -> dict:
    """A factory change's records as its own commit holds them: a decision, its ejection rows and
    `asks` fixes asked at landing."""
    folder = f".sdlc/work/{name}"
    lines = [json.dumps(r) for r in rows] + (["not a row"] if garbled else [])
    texts = {f"{folder}/decision.md": "DECISION: READY\n"}
    if lines:
        texts[f"{folder}/runs/ejections.jsonl"] = "\n".join(lines) + "\n"
    for k in range(1, asks + 1):
        texts[f"{folder}/build/land-{k}.ask.md"] = "Name the drafts by date.\n"
    return texts


def test_overrides_are_read_from_each_factory_changes_commit(tmp_path: Path) -> None:
    """180 R6: ejections by cause, stops by train (a row with no train once per change), and the
    fixes asked at landing, over the factory changes, a dropped one's tip included; a line that
    doesn't parse is passed over, and a change built by hand isn't in `n`."""
    root = _repo(tmp_path)
    t1, t2 = "2026-10-02T09:00:00Z", "2026-10-02T11:00:00Z"
    row = lambda cause, train=None: {"at": t2, "land": 1, "cause": cause,  # noqa: E731
                                     **({"train": train} if train else {})}  # fmt: skip
    landed = {
        "001-reopen-drafts": ([row("gate", t1), row("stop", t2)], 2),
        "002-keep-one-draft": ([row("stop", t2), row("review", t2)], 0),
        "003-draft-titles": ([row("stop")], 0),
        "004-draft-dates": ([row("stop")], 0),
    }
    for name, (rows, asks) in landed.items():
        texts = _factory_texts(name, rows, asks=asks, garbled=asks > 0)
        _close(root, name, based=True, texts=texts)
    _close(root, "005-draft-colours", based=True)
    _drop(root, "006-draft-sync", texts=_factory_texts("006-draft-sync", [row("refusal", t1)]))
    before = _state(root)
    over = _workarounds(root)["overrides"]
    assert _state(root) == before
    assert over["ejections"] == {
        "count": 3, "by_cause": {"gate": 1, "refusal": 1, "review": 1}, "n": 5,
    }  # fmt: skip
    assert over["stops"] == {"count": 3, "n": 5}, "train t2 once, and 003 and 004 each once"
    assert over["fixes"] == {"count": 2, "n": 5}


def test_landing_asks_from_history_still_count(tmp_path: Path) -> None:
    """456 R22: the landing no longer asks for fixes, but a change closed before it did still has
    its `build/land-<n>.ask.md` in its commit, and `fixes` counts them for good; a patch round's
    ask record (`build/patch-<k>.ask.md`) is no fix asked at landing and counts none."""
    root = _repo(tmp_path)
    old = _factory_texts("001-reopen-drafts", [], asks=2)
    _close(root, "001-reopen-drafts", based=True, texts=old)
    new = _factory_texts("002-keep-one-draft", [])
    new[".sdlc/work/002-keep-one-draft/build/patch-1.ask.md"] = "ANSWER: D1\nBASE-TREE: " + "a" * 40
    _close(root, "002-keep-one-draft", based=True, texts=new)
    assert _workarounds(root)["overrides"]["fixes"] == {"count": 2, "n": 2}


# ---------------------------------------------------------------- the scorecard report (184)


def test_by_way_throughput_is_null_under_a_week(tmp_path: Path) -> None:
    """184 R13: a retrospective a day after the last gives no rate per week, with why, and still
    its closed count and weeks; the report's cell reads `–`."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", closed="2026-10-03", trailers=FACTORY)
    _record(root, "2026-10-23")
    _close(root, "002-draft-titles", closed="2026-10-23", trailers=FACTORY)
    tput = _retro(root)["by_way"]["throughput"]["factory"]
    assert tput == {"closed": 1, "weeks": 0.1, "per_week": None, "why": "window under a week"}
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    assert "| Closed per week | – (1) |" in text


def test_bisections_and_accept_stops_carry_per_change_null_over_none(tmp_path: Path) -> None:
    """184 R18: with no factory landing, `per_change` is null on both, never 0."""
    root = _repo(tmp_path)
    _close(root, "001-by-hand")
    landing = _pipeline(root)["landing"]
    assert landing["bisections"] == {"total": 0, "per_change": None}
    assert landing["accept_stops"] == {"total": 0, "changes": 0, "per_change": None}


def _bugs_from_one_change(root: Path, bugs: int) -> None:
    _close(root, "001-reopen-drafts", trailers=("Sdlc-Mode: manual",))
    _close(root, "002-draft-titles", trailers=("Sdlc-Mode: factory",))
    _filed(root, "# Inbox\n\n" + "".join(
        f"## [2026-10-0{i}-1] [bug] Drafts break {i}\n\nWhat happens.\n\nSeverity: low\n"
        "Introduced by: 001\n\n"
        for i in range(1, bugs + 1)
    ))  # fmt: skip


def test_introducers_are_resolved_once_whatever_the_bugs(tmp_path: Path, monkeypatch) -> None:
    """184 R19: each distinct `Introduced by:` is resolved to its change once, so the calls don't
    grow with the bugs or the ways; the rate keeps its numbers."""
    counts = []
    for bugs in (1, 3):
        (tmp_path / str(bugs)).mkdir()
        root = _repo(tmp_path / str(bugs))
        _bugs_from_one_change(root, bugs)
        cfg = sdlc.load_config(root)[0]
        changes = sdlc.closed_changes(root, None, "main")
        calls = []
        real = sdlc.names_change
        monkeypatch.setattr(
            sdlc, "names_change", lambda *a, seen=calls, real=real: seen.append(a) or real(*a)
        )
        out = sdlc.retro.bugs_retro(root, cfg, None, changes, date(2026, 10, 24))
        monkeypatch.setattr(sdlc, "names_change", real)
        assert out["rate"]["window"]["by_way"]["manual"] == {
            "escapes": bugs, "changes": 1, "rate": float(bugs), "older": 0,
        }  # fmt: skip
        counts.append(len(calls))
    assert counts[0] == counts[1], counts


def test_report_figures_runs_cost_once(tmp_path: Path, monkeypatch) -> None:
    """184 R12: `retro()` and `retro_report()` get their figures from `report_figures()`, the one
    place `_cost` runs, once each."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", trailers=FACTORY)
    calls = []
    real = sdlc.retro._cost
    monkeypatch.setattr(sdlc.retro, "_cost", lambda *a: calls.append(a) or real(*a))
    _retro(root)
    assert len(calls) == 1
    sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    assert len(calls) == 2
    source = (ROOT / "scripts" / "retro.py").read_text(encoding="utf-8")
    callers = [
        f.split("(", 1)[0]
        for f in re.split(r"\ndef ", source)[1:]
        if re.search(r"(?<![\w.`])_cost\(", f.split("\n", 1)[1])
    ]
    assert callers == ["report_figures"]


HOST_ROWS = [
    ("Speed", "headline", "Median lead time, factory"),
    ("Speed", "headline", "Median lead time, by hand"),
    ("Speed", "guardrail", "Rework links per closed change"),
    ("Quality", "headline", "Escape rate"),
    ("Quality", "headline", "Escape rate, by closing window"),
    ("Autonomy", "headline", "Median response, tier 1"),
    ("Autonomy", "headline", "Median response, tier 2"),
    ("Autonomy", "headline", "Questions answered per factory change"),
    ("Autonomy", "guardrail", "Escape rate, factory"),
    ("Autonomy", "guardrail", "Escape rate, by hand"),
    ("Cost", "headline", "Median dollars per landed change, tier 1"),
    ("Cost", "headline", "Median dollars per landed change, tier 2"),
    ("Simplicity", "headline", "Commits outside the loop"),
    ("Simplicity", "headline", "Records edited by hand"),
    ("Simplicity", "headline", "Register entries restored"),
]
SURFACE_ROW = ("Simplicity", "headline", "Share of the surface used")


def _card(out: dict, own: bool = False, last: dict | None = None) -> dict:
    return sdlc.retro.scorecard(
        out["process"], out["autonomy"], out["by_way"], out["cost"],
        out["simplicity"]["workarounds"], out["surface"] if own else None, last or {},
    )  # fmt: skip


def _keys(card: dict) -> list[tuple]:
    return [(r["pillar"], r["role"], r["figure"]) for r in card["rows"]]


def test_scorecard_rows_for_a_host_and_for_the_plugin(tmp_path: Path) -> None:
    """184 R3, R4: one row a way or tier present, the surface's share only in the plugin's own
    repo, and `retro()`'s JSON holds the same rows; with no tier, one `—` row each."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", tier=1, trailers=FACTORY)
    _close(root, "002-draft-titles", tier=2, trailers=("Sdlc-Mode: manual",))
    out = _retro(root)
    assert _keys(_card(out)) == HOST_ROWS
    assert _keys(_card(out, own=True)) == [*HOST_ROWS[:12], SURFACE_ROW, *HOST_ROWS[12:]]
    assert out["scorecard"]["rows"] == _card(out)["rows"], "a test repo is a host"
    assert out["scorecard"]["since"] is None
    row = out["scorecard"]["rows"][0]
    assert set(row) == {"pillar", "role", "figure", "unit", "value", "n", "last", "trend", "note"}
    (tmp_path / "empty").mkdir()
    empty = _card(_retro(_repo(tmp_path / "empty")))
    figures = [r["figure"] for r in empty["rows"]]
    assert "Median response" in figures and "Median dollars per landed change" in figures
    assert all(r["value"] is None for r in empty["rows"] if r["figure"].startswith("Median"))


def _card_row(text: str, figure: str) -> list[str]:
    line = next(line for line in text.splitlines() if f"| {figure} |" in line)
    return sdlc.retro.indicators._cells(line)


def test_a_figure_with_no_data_reads_a_dash_with_its_reason(tmp_path: Path) -> None:
    """184 R5: with no factory change, the factory lead time reads `—` with a reason, never 0:
    the escape rate's, `no factory change in the window` (seed 2026-11-20-24)."""
    root = _repo(tmp_path)
    _close(
        root, "001-reopen-drafts", trailers=("Sdlc-Mode: manual", "Sdlc-Lead: lead=30 source=git")
    )
    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    cells = _card_row(text, "Median lead time, factory")
    assert cells[4] == "—" and cells[8], cells
    assert cells[8] == "no factory change in the window"
    row = next(r for r in _retro(root)["scorecard"]["rows"] if r["figure"] == cells[2])
    assert (row["value"], row["n"], row["note"]) == (None, 0, "no factory change in the window")
    escape = next(
        r for r in _retro(root)["scorecard"]["rows"] if r["figure"] == "Escape rate, factory"
    )
    assert escape["note"] == f"by report date; {row['note']}", "the two rows give one reason"


def test_a_greyed_lead_time_is_marked_a_hint(tmp_path: Path) -> None:
    """184 R6: one of three changes with a lead time is under half: its Note says it's a hint."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", trailers=(*FACTORY, "Sdlc-Lead: lead=30 source=git"))
    _close(root, "002-draft-titles", trailers=FACTORY)
    _close(root, "003-keep-one-draft", trailers=FACTORY)
    rows = {r["figure"]: r for r in _retro(root)["scorecard"]["rows"]}
    assert rows["Median lead time, factory"]["value"] == 30
    assert "a hint: under half the changes" in rows["Median lead time, factory"]["note"]


def test_a_first_scorecard_has_no_last_and_no_trend(tmp_path: Path) -> None:
    """184 R7: no retrospective before: every `last` null and every trend `unknown`."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", trailers=FACTORY)
    rows = _retro(root)["scorecard"]["rows"]
    assert {(r["last"], r["trend"]) for r in rows if r["figure"] != "Escape rate"} == {
        (None, "unknown")
    }


def _by_hand_led(root: Path, k: int, lead: int, closed: str) -> None:
    for i in range(k):
        _close(root, f"0{lead}{i}-draft-{lead}-{i}", closed=closed,
               trailers=("Sdlc-Mode: manual", f"Sdlc-Lead: lead={lead} source=git"))  # fmt: skip


def test_a_second_retrospective_carries_the_first_s_values_as_last(tmp_path: Path) -> None:
    """184 R4, R7: the first report's table reads back as the JSON's rows, value and `n`; the
    second's rows carry those values as `last`, and a trend only where both sides' `n` is 5 or
    more; the escape rate keeps its own previous and trend."""
    root = _repo(tmp_path)
    _by_hand_led(root, 5, 40, "2026-10-02")
    _close(root, "001-reopen-drafts", trailers=FACTORY)
    cfg = sdlc.load_config(root)[0]
    first = sdlc.retro.retro_report(root, cfg, date(2026, 10, 10))
    rows = sdlc.retro.retro(root, cfg, date(2026, 10, 10))["scorecard"]["rows"]
    head = sdlc.retro.SCORECARD_HEAD
    read = sdlc.retro.indicators.report_rows
    for col, field in ((4, "value"), (5, "n")):
        back = read(first, head, keys=(0, 2), value=col)
        assert back == {(r["pillar"], r["figure"]): r[field] for r in rows}, field
    _retro_report_at(root, "2026-10-10", first)
    _by_hand_led(root, 5, 20, "2026-10-12")
    _close(root, "002-draft-titles", closed="2026-10-12", trailers=FACTORY)
    now = {r["figure"]: r for r in _retro(root)["scorecard"]["rows"]}
    before = {r["figure"]: r for r in rows}
    for figure, r in now.items():
        # The two escape rates by window keep their own last (815 for the closing window's).
        if figure not in ("Escape rate", "Escape rate, by closing window"):
            assert r["last"] == before[figure]["value"], figure
    hand = now["Median lead time, by hand"]
    assert (hand["value"], hand["n"], hand["last"], hand["trend"]) == (20, 5, 40, "down")
    # One factory change each side: n under five gets no trend.
    assert now["Median lead time, factory"]["trend"] == "unknown"
    assert now["Rework links per closed change"]["trend"] == "flat"
    escape = now["Escape rate"]
    process = _retro(root)["process"]["escapes"]
    assert (escape["last"], escape["trend"]) == (process["previous"], process["trend"])


def test_a_row_under_five_gets_no_trend(tmp_path: Path) -> None:
    """184 R7: a `last` with `n` 4, against a value with `n` 5 or more, is still `unknown`."""
    root = _repo(tmp_path)
    _by_hand_led(root, 5, 20, "2026-10-12")
    out = _retro(root)
    key = ("Speed", "Median lead time, by hand")
    assert _card(out, last={key: (40, 4)})["rows"][1]["trend"] == "unknown"
    assert _card(out, last={key: (40, 5)})["rows"][1]["trend"] == "down"
    assert _card(out, last={key: (20, 9)})["rows"][1]["trend"] == "flat"


# `templates/retro.md` as it stood before 184, as a host's override of it may still read.
OLD_TEMPLATE = """\
# Retrospective report

> How the process ran from {{since}} to {{today}}, from the numbers `/sdlc:close` recorded on each
> `Close` commit, and the host's own figures from its `retro.indicators`. `sdlc.py retro-commit`
> writes it and commits it with the retrospective; `sdlc.py retro` gives the same figures as its
> `process` and `spend` blocks and its `architecture.host` rows.

## Window

{{window}}

## Cycle time

{{cycle}}

## Throughput

{{throughput}}

## Time

{{time}}

## Work in progress and capacity

{{capacity}}

## Rework

{{rework}}

## Escapes

{{escapes}}

## Spend

{{spend}}

## Indicators

{{indicators}}
"""
SECTIONS = [
    "Window",
    "Scorecard",
    "Insights",
    "Experience",
    "Speed",
    "Quality",
    "Indicators",
    "Questions",
    "Tests",
    "Autonomy",
    "Cost",
    "Spend",
    "Simplicity",
    "Hosts",
]


def _part(text: str, heading: str) -> str:
    return text.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0]


def _factory_window(root: Path) -> None:
    _factory(root, "001-reopen-drafts", {"decision.md": READY})
    _close(root, "002-draft-titles", trailers=("Sdlc-Mode: manual",))


def _report(root: Path) -> str:
    return sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))


def test_the_report_s_sections_come_in_order(tmp_path: Path) -> None:
    """184 R1: the template's `##` sections, in order, each with its one placeholder, and none
    left in the report."""
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    assert re.findall(r"^## (.+)$", template, re.M) == SECTIONS
    for name in SECTIONS:
        assert _part(template, name).strip() == "{{" + name.lower() + "}}", name
    root = _repo(tmp_path)
    _factory_window(root)
    text = _report(root)
    assert re.findall(r"^## (.+)$", text, re.M) == SECTIONS
    assert "{{" not in text


def test_the_scorecard_holds_the_value_band_table_and_trust_band_once(tmp_path: Path) -> None:
    """184 R2: the Value band, then the pillar table, then the Trust band, in `## Scorecard`;
    `## Window` is the window's sentence alone; the by-way table is Speed's."""
    root = _repo(tmp_path)
    _factory_window(root)
    text = _report(root)
    window, card = _part(text, "Window"), _part(text, "Scorecard")
    assert window.strip().startswith("From the start of history to 2026-10-24: 2 changes closed")
    assert "\n" not in window.strip()
    head = "| " + " | ".join(sdlc.retro.SCORECARD_HEAD) + " |"
    order = [
        card.index(s)
        for s in (
            "Work mix:",
            "Follow-through",
            head,
            "Coverage, lead time",
            "What changed underneath",
            "Unmeasured signals:",
        )
    ]
    assert order == sorted(order), order
    for said in ("Work mix:", "Coverage, lead time", "| By way of building |"):
        assert text.count(said) == 1, said
    assert "| By way of building |" in _part(text, "Speed")
    for u in sdlc.retro.UNMEASURED:
        assert u["signal"] in card


def test_the_pillar_sections_show_autonomy_pipeline_and_cost(tmp_path: Path) -> None:
    """184 R8: autonomy's escalations, the landing's figures and the waste share, each in its
    pillar's section."""
    root = _repo(tmp_path)
    _factory_window(root)
    text = _report(root)
    assert "Escalations:" in _part(text, "Autonomy")
    speed = _part(text, "Speed").splitlines()
    # Nit 2026-11-19-67: each figure on its own line of the landing's list, by the line's label.
    for label in ("Landing gates:", "Ejections:", "Bisections:", "Base moves:", "Accept stops:"):
        assert any(line.startswith(f"- {label} ") for line in speed), label
    assert "Waste share:" in _part(text, "Cost")
    assert "Red gates:" in _part(text, "Quality")


def test_a_host_s_simplicity_shows_workarounds_alone(tmp_path: Path) -> None:
    """184 R9: a host's Simplicity is its workarounds, never the plugin's surface."""
    root = _repo(tmp_path)
    _factory_window(root)
    simplicity = _part(_report(root), "Simplicity")
    for said in ("Commits outside the loop", "Records edited by hand",
                 "Register entries restored", "Overrides"):  # fmt: skip
        assert said in simplicity, said
    for word in ("surface", "footprint", "growth"):
        assert word not in simplicity.lower(), word


def test_the_plugin_s_simplicity_shows_its_surface(tmp_path: Path, monkeypatch) -> None:
    """184 R9: in the plugin's own repo, the surface's share, retire candidates, footprint and
    growth follow the workarounds, and the table has the share's row."""
    root = _repo(tmp_path)
    _factory_window(root)
    monkeypatch.setattr(sdlc, "_own_repo", lambda home: True)
    text = _report(root)
    simplicity = _part(text, "Simplicity").lower()
    for word in ("surface", "retire", "footprint", "growth"):
        assert word in simplicity, word
    assert "| Share of the surface used |" in _part(text, "Scorecard")


def test_an_override_from_before_still_renders_every_placeholder(tmp_path: Path) -> None:
    """184 R10: the template as it stood before still renders, every placeholder filled, and its
    `{{window}}` keeps the Value band, the coverage lines and the by-way table."""
    root = _repo(tmp_path)
    _factory_window(root)
    (root / ".sdlc" / "templates").mkdir(parents=True)
    (root / ".sdlc" / "templates" / "retro.md").write_text(OLD_TEMPLATE, encoding="utf-8")
    text = _report(root)
    assert "{{" not in text
    window = _part(text, "Window")
    for said in ("Work mix:", "Coverage, lead time", "| By way of building |"):
        assert said in window, said
    assert "## Scorecard" not in text


def test_an_override_without_the_scorecard_is_breaking() -> None:
    """184 R11: the next retrospective reads the scorecard back, so an override without it is
    misread: its heading and placeholder, and nothing else."""
    assert sdlc._template_misses("retro.md", OLD_TEMPLATE) == [
        "the `## Scorecard` heading",
        "the `{{scorecard}}` placeholder",
    ]


def test_the_retro_skill_s_process_pass_reads_workarounds() -> None:
    """184 R14: Step 0 says how `scorecard`'s trend reads, and Step 2's process pass reads
    `simplicity.workarounds`, turning a recurring `outside` or `restored` row into a seed."""
    text = (ROOT / "skills" / "retro" / "SKILL.md").read_text(encoding="utf-8")
    step0 = text.split("## Step 0", 1)[1].split("\n## ", 1)[0]
    step2 = text.split("## Step 2", 1)[1].split("\n## ", 1)[0]
    assert "`scorecard`" in step0 and "under five changes either side" in " ".join(step0.split())
    process = step2.split("3. **Process.**", 1)[1].split("4. **Product**", 1)[0]
    assert "`simplicity.workarounds`" in process and "seed" in process


# ---------------------------------------------------------------- the Insights section (189)


def _written_back(process: dict, values: list) -> dict:
    """Each value written through the scorecard's table and read back by `_last_rows()`'s
    reader, keyed by its figure."""
    rows = [
        {"pillar": "Speed", "role": "headline", "figure": f"F{i}", "unit": "u", "value": v,
         "n": 9, "last": None, "trend": "unknown", "note": ""}
        for i, v in enumerate(values)
    ]  # fmt: skip
    text = sdlc.retro._scorecard_text({"rows": rows}, None, process, None, None, None)
    read = sdlc.retro.indicators.report_rows
    head, keys = sdlc.retro.SCORECARD_HEAD, sdlc.retro.SCORECARD_KEYS
    return {k[1]: v for k, v in read(text, head, keys, sdlc.retro.SCORECARD_VALUE).items()}


def test_a_trend_reads_flat_against_its_own_written_value(tmp_path: Path) -> None:
    """189 R12 (nit 2026-11-19-65): a value read back from the table it was written to trends
    `flat` against itself, and 0.174 against a written 0.17 is `up`: two numbers the person sees."""
    process = _retro(_repo(tmp_path))["process"]
    values = [1 / 3, 0.174, 1.4]
    back = _written_back(process, values)
    for i, v in enumerate(values):
        assert sdlc.retro._trend(v, 9, (back[f"F{i}"], 9)) == "flat", v
    assert sdlc.retro._trend(0.174, 9, (_written_back(process, [0.17])["F0"], 9)) == "up"


def test_minutes_keep_one_decimal() -> None:
    """189 R13 (nit 2026-11-19-66): a median of 1.44 minutes is written 1.4, not 1."""
    assert sdlc.retro._minutes(1.44) == 1.4
    assert sdlc.retro.indicators.number(sdlc.retro._minutes(1.44)) == "1.4"
    assert sdlc.retro._minutes(30.0) == 30 and sdlc.retro._minutes(None) is None


def test_render_report_takes_the_figures_whole() -> None:
    """189 R10 (2026-11-19-63): the figures as one dict, and the host's indicators, the insights
    and (190) the experience beside it, by keyword."""
    import inspect

    params = inspect.signature(sdlc.retro.render_report).parameters
    assert [(p.name, p.kind.name) for p in params.values()] == [
        ("template", "POSITIONAL_OR_KEYWORD"), ("figures", "POSITIONAL_OR_KEYWORD"),
        ("indicators", "KEYWORD_ONLY"), ("insights", "KEYWORD_ONLY"),
        ("experience", "KEYWORD_ONLY"),  # 190
        ("tests", "KEYWORD_ONLY"),  # 674
        ("failures", "KEYWORD_ONLY"),  # 811
        ("questions", "KEYWORD_ONLY"),  # 813
    ]  # fmt: skip


def test_every_null_scorecard_row_names_its_reason(tmp_path: Path) -> None:
    """189 R11 (2026-11-19-64): a window that closed changes, none measured and none built by the
    factory: every null row says why, never `none in the window`."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", tier=1, trailers=("Sdlc-Mode: manual",))
    _close(root, "002-draft-titles", tier=2, trailers=("Sdlc-Mode: manual",))
    rows = _retro(root)["scorecard"]["rows"]
    null = {r["figure"]: r["note"] for r in rows if r["value"] is None}
    assert {"Median response, tier 1", "Questions answered per factory change",
            "Escape rate, factory", "Register entries restored"} <= set(null), null  # fmt: skip
    assert [f for f, note in null.items() if note == sdlc.retro.NONE_NOTE] == []
    assert null["Questions answered per factory change"] == "built by hand"
    assert null["Escape rate, factory"] == "by report date; no factory change in the window"
    assert null["Register entries restored"] == "no register entry added in the window"
    assert null["Median response, tier 1"].startswith("not measured at close")
    out = _retro(root)
    ws = out["simplicity"]["workarounds"]
    assert ws["outside"]["missing_because"] == {}, "a window with commits counts them"
    (tmp_path / "quiet").mkdir()
    quiet = _repo(tmp_path / "quiet")
    _record(quiet)  # a retrospective at the tip: nothing on the base branch since
    card = {r["figure"]: r for r in _retro(quiet)["scorecard"]["rows"]}
    for figure in ("Commits outside the loop", "Records edited by hand"):
        assert card[figure]["value"] is None
        assert card[figure]["note"] == "no commit on the base branch in the window", figure
    unknown = _retro(quiet)["simplicity"]["workarounds"]["unknown"]
    assert (unknown["count"], unknown["n"]) == (None, 0), "null, never 0, with no commit"
    assert unknown["missing_because"] == {"no commit on the base branch in the window": 0}


def _scorecard_questions() -> dict[str, str]:
    """The synthesis questions as `docs/RETRO-SCORECARD.md`'s table holds them, by pillar."""
    text = (ROOT / "docs" / "RETRO-SCORECARD.md").read_text(encoding="utf-8")
    table = text.split("## Insights: the synthesis questions", 1)[1].split("\n## ", 1)[0]
    rows = [sdlc.retro.indicators._cells(ln) for ln in table.splitlines() if ln.startswith("| ")]
    return {cells[0]: cells[1] for cells in rows[1:] if cells[0] != "Pillar"}


def test_the_insights_guide_asks_one_question_per_pillar() -> None:
    """189 R1: one `##` section per pillar, in order, each holding that pillar's question."""
    text = (ROOT / "guide" / "insights.md").read_text(encoding="utf-8")
    units = [(k, t) for k, t in sdlc.doc_units(text) if k != "#"]
    assert [k for k, _ in units] == [f"## {p}" for p in sdlc.retro.INSIGHT_PILLARS]
    asked = _scorecard_questions()
    assert list(asked) == list(sdlc.retro.INSIGHT_PILLARS)
    for key, block in units:
        assert block.split("\n", 1)[1].strip() == asked[key.removeprefix("## ")], key
    assert not [ln for ln in text.splitlines() if ln.startswith("<")]


HOST_INSIGHTS = """\
# Insights

> This repo's own questions.

## Speed

Where does the review's time go?

## Quality

### Flaky tests

Which tests fail now and then, and why?

- **Hint**: read the red gates.

### Speed

A title already asked.

## Cost

## Customer churn

Did anything shipped lose a user?
"""


def _questions(root: Path) -> tuple[list[dict], list[str]]:
    return sdlc.retro.insight_questions(root, sdlc.load_config(root)[0])


def test_a_host_insights_doc_replaces_adds_and_places(tmp_path: Path) -> None:
    """189 R2: a pillar's block with text replaces the guide's question; a heading alone places;
    a `###` under a pillar adds one on its figures; any other `##` one on the tradeoffs'; a second
    question with one title is a problem, and dropped."""
    root = _repo(tmp_path)
    guide, problems = _questions(root)
    assert [(q["title"], q["pillar"]) for q in guide] == [
        (p, p) for p in sdlc.retro.INSIGHT_PILLARS
    ]
    assert problems == []
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "INSIGHTS.md").write_text(HOST_INSIGHTS, encoding="utf-8")
    got, problems = _questions(root)
    asked = _scorecard_questions()
    assert [(q["title"], q["pillar"]) for q in got] == [
        ("Value", "Value"), ("Speed", "Speed"), ("Quality", "Quality"),
        ("Flaky tests", "Quality"), ("Autonomy", "Autonomy"), ("Cost", "Cost"),
        ("Simplicity", "Simplicity"), ("Tradeoffs", "Tradeoffs"),
        ("Customer churn", "Tradeoffs"),
    ]  # fmt: skip
    by = {q["title"]: q["question"] for q in got}
    assert by["Speed"] == "Where does the review's time go?", "a block with text replaces"
    assert by["Cost"] == asked["Cost"] and by["Quality"] == asked["Quality"], "a heading places"
    assert (
        by["Flaky tests"].startswith("Which tests fail now and then")
        and "**Hint**" in (by["Flaky tests"])
    )
    assert by["Customer churn"] == "Did anything shipped lose a user?"
    assert len(problems) == 1 and "Speed" in problems[0] and "twice" in problems[0], problems


def test_config_reports_the_insights_doc(tmp_path: Path, capsys) -> None:
    """189 R2: `docs.insights` is `.sdlc/INSIGHTS.md`, off while it doesn't exist, read after the
    guide."""
    root = _repo(tmp_path)
    assert sdlc.cmd_config(root) == 0
    out = json.loads(capsys.readouterr().out)
    got = out["docs"]["insights"]
    assert got["path"] == ".sdlc/INSIGHTS.md" and got["exists"] is False
    assert got["layout"] == "answers" and got["guide"].endswith("guide/insights.md")
    # Off while it doesn't exist (nit 2026-11-20-26): no warning, where the missing process doc
    # does warn, and the questions are the guide's, one a pillar, as with no doc named at all.
    warned = out["warnings"]
    assert any(w.startswith("docs.process:") for w in warned), warned
    assert not any(w.startswith("docs.insights") for w in warned), warned
    cfg = sdlc.load_config(root)[0]
    asked = sdlc.retro.insight_questions(root, cfg)
    unset = sdlc.retro.insight_questions(root, {**cfg, "docs": {**cfg["docs"], "insights": None}})
    assert asked == unset and asked[1] == []
    assert [q["title"] for q in asked[0]] == list(sdlc.retro.INSIGHT_PILLARS)


def _insights_json(root: Path, capsys) -> dict:
    assert sdlc.retro.cmd_retro(root, insights=True) == 0
    return json.loads(capsys.readouterr().out)


def test_each_insight_gets_only_its_pillars_figures(tmp_path: Path, capsys) -> None:
    """189 R3: each question's `data` holds only its pillar's paths, its scorecard rows, the
    window and what changed underneath."""
    root = _repo(tmp_path)
    _factory_window(root)
    out = _insights_json(root, capsys)
    assert out["problems"] == []
    by = {q["title"]: q for q in out["questions"]}
    assert list(by) == list(sdlc.retro.INSIGHT_PILLARS)
    for q in out["questions"]:
        assert set(q) == {"title", "pillar", "question", "data"}
        assert {"window", "underneath"} <= set(q["data"]["process"]), q["title"]
        rows = q["data"]["scorecard"]["rows"]
        if q["pillar"] != "Tradeoffs":
            # 815: but for another pillar's row the bundle is given by name.
            own = [r for r in rows if (q["pillar"], r["figure"]) not in sdlc.retro.INSIGHT_ROWS]
            assert {r["pillar"] for r in own} <= {q["pillar"]}, q["title"]
    assert "cost" not in by["Speed"]["data"] and "cycle" in by["Speed"]["data"]["process"]
    assert "cost" in by["Cost"]["data"] and "cycle" not in by["Cost"]["data"]["process"]
    assert "host" not in by["Quality"]["data"]["architecture"]
    assert "surface" not in by["Simplicity"]["data"], "a host's Simplicity has no surface"
    assert {r["pillar"] for r in by["Tradeoffs"]["data"]["scorecard"]["rows"]} > {"Speed"}
    assert "changes" not in by["Cost"]["data"]["cost"], "no change's own numbers"


def test_retro_insights_runs_no_host_command(tmp_path: Path, capsys) -> None:
    """189 R4: `retro --insights` runs none of the host's evidence, indicator or test-time
    commands, and writes nothing; `retro` itself runs them, so the marker would show."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    (root / ".sdlc").mkdir(exist_ok=True)
    shutil.copy(ROOT / "defaults" / "PRODUCT.md", root / ".sdlc" / "PRODUCT.md")
    (root / ".sdlc" / "config.toml").write_text(
        '[retro]\nevidence = ["touch ran-evidence"]\nindicators = ["touch ran-indicators"]\n'
        'test_times = ["touch ran-times"]\n',
        encoding="utf-8",
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "set up")
    before = _state(root)
    out = _insights_json(root, capsys)
    assert len(out["questions"]) == len(sdlc.retro.INSIGHT_PILLARS)
    assert _state(root) == before and not list(root.glob("ran-*"))
    assert sdlc.retro.cmd_retro(root) == 0
    capsys.readouterr()
    assert {p.name for p in root.glob("ran-*")} == {"ran-evidence", "ran-indicators", "ran-times"}


def _answer(title: str, **fields: str) -> str:
    said = {
        "Headline": f"{title} held steady.",
        "Evidence": "Median lead time 42 minutes (n 7).",
        "Recommendation": "Nothing.",
        "Disposition": "none: nothing to act on this window",
        **fields,
    }
    return f"## {title}\n\n" + "".join(f"{k}: {v}\n" for k, v in said.items() if v is not None)


def _draft(root: Path, day: date, **by_title: dict) -> Path:
    """An insights draft answering every guide question, `by_title` overriding fields."""
    text = "\n".join(_answer(p, **by_title.get(p, {})) for p in sdlc.retro.INSIGHT_PILLARS)
    path = root / sdlc.retro.insights_rel(day)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


DAY = date(2026, 10, 24)


def test_retro_commit_refuses_an_insight_missing_a_field(tmp_path: Path, capsys) -> None:
    """189 R6: a field left out, or empty, is a refusal naming the question and the field, found
    before anything is written."""
    root = _repo(tmp_path)
    _direction(root)
    _draft(root, DAY, Speed={"Recommendation": None}, Cost={"Headline": ""})
    before = _state(root)
    assert sdlc.retro.cmd_retro_commit(root, DAY) == 1
    refusals = json.loads(capsys.readouterr().out)["refusals"]
    assert any("'Speed'" in r and "Recommendation" in r for r in refusals), refusals
    assert any("'Cost'" in r and "Headline" in r for r in refusals), refusals
    assert _state(root) == before


@pytest.mark.parametrize(
    "fields, why",
    [
        ({"Disposition": "seed 2026-10-30-9"}, "2026-10-30-9, which the register doesn't hold"),
        ({"Disposition": "maybe later"}, "is none of"),
    ],
)
def test_retro_commit_refuses_a_seed_the_register_lacks(tmp_path, capsys, fields, why) -> None:
    """189 R6: a `seed` names an entry in the register as it stands, and a Disposition is one of
    the kinds; an unknown title is refused too."""
    root = _repo(tmp_path)
    _direction(root)
    path = _draft(root, DAY, Value=fields)
    path.write_text(path.read_text(encoding="utf-8") + _answer("Churn"), encoding="utf-8")
    before = _state(root)
    assert sdlc.retro.cmd_retro_commit(root, DAY) == 1
    refusals = json.loads(capsys.readouterr().out)["refusals"]
    assert any("'Value'" in r and why in r for r in refusals), refusals
    assert any("'Churn'" in r and "not a question" in r for r in refusals), refusals
    assert _state(root) == before


def test_retro_commit_renders_the_insights_and_removes_the_draft(tmp_path, capsys) -> None:
    """189 R6: the answers go into the report's `## Insights`, the commit holds the report and
    never the draft, and the draft is gone once the commit is made."""
    root = _repo(tmp_path)
    _direction(root)
    path = _draft(root, DAY, Speed={"Headline": "Reviews wait on the person.",
                                    "Disposition": "seed 2026-10-24-1"})  # fmt: skip
    assert sdlc.retro.cmd_retro_commit(root, DAY) == 0, capsys.readouterr().out
    out = json.loads(capsys.readouterr().out)
    draft = sdlc.retro.insights_rel(DAY)
    assert draft not in out["paths"] and not path.exists()
    assert draft not in _git(root, "show", "--name-only", "--format=", "HEAD").splitlines()
    report = (root / ".sdlc" / "retros" / "2026-10-24.md").read_text(encoding="utf-8")
    insights = _part(report, "Insights")
    assert "### Speed: Reviews wait on the person." in insights
    assert "- Disposition: seed 2026-10-24-1" in insights
    assert f"*{_scorecard_questions()['Speed']}*" in insights
    assert _git(root, "status", "--porcelain") == ""


def test_the_insights_say_not_answered_without_a_draft(tmp_path: Path, capsys) -> None:
    """189 R7: with no draft the section is a sentence, never empty; `retro --report` renders a
    draft that is there, and writes nothing."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    assert _part(_report(root), "Insights").strip() == sdlc.retro.NOT_ANSWERED
    assert sdlc.retro.cmd_retro(root, report=True) == 0
    assert _part(capsys.readouterr().out, "Insights").strip() == sdlc.retro.NOT_ANSWERED
    _draft(root, date.today(), Cost={"Headline": "Spend is flat."})
    before = _state(root)
    assert sdlc.retro.cmd_retro(root, report=True) == 0
    assert "### Cost: Spend is flat." in _part(capsys.readouterr().out, "Insights")
    assert _state(root) == before


def test_an_override_without_insights_still_renders(tmp_path: Path, capsys) -> None:
    """189 R8: a host's override from before this change (the 184 template) renders every section
    it has, and `retro-commit` takes a draft with it all the same."""
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    old = template.replace("## Insights\n\n{{insights}}\n\n", "")
    assert old != template and "{{insights}}" not in old
    root = _repo(tmp_path)
    (root / ".sdlc" / "templates").mkdir(parents=True)
    (root / ".sdlc" / "templates" / "retro.md").write_text(old, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "override")
    text = _report(root)
    assert re.findall(r"^## (.+)$", text, re.M) == [s for s in SECTIONS if s != "Insights"]
    assert "{{" not in text
    _direction(root)
    _draft(root, DAY)
    assert sdlc.retro.cmd_retro_commit(root, DAY) == 0, capsys.readouterr().out


def test_insights_is_not_a_template_read() -> None:
    """189 R8: `{{insights}}` is optional, so an override without it isn't breaking."""
    reads = sdlc.TEMPLATE_READS["retro.md"]
    assert "{{insights}}" not in reads.get("placeholders", ())
    assert "Insights" not in reads.get("headings", ())


def test_a_failed_commit_leaves_the_insights_draft_for_a_rerun(tmp_path, capsys) -> None:
    """189 R6: the draft is removed only once the commit is made; a refused `git commit` (a hook
    that fails) leaves it, and the report, as they were, and the rerun commits and removes it."""
    root = _repo(tmp_path)
    _direction(root)
    path = _draft(root, DAY, Speed={"Headline": "Reviews wait on the person."})
    hook = root / ".git" / "hooks" / "pre-commit"
    hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    head = _git(root, "rev-parse", "HEAD")
    assert sdlc.retro.cmd_retro_commit(root, DAY) == 1
    out = json.loads(capsys.readouterr().out)
    assert any(r.startswith("git commit failed") for r in out["refusals"]), out["refusals"]
    assert path.is_file() and _git(root, "rev-parse", "HEAD") == head
    assert not (root / sdlc.retro.report_rel(DAY)).exists()
    hook.unlink()
    assert sdlc.retro.cmd_retro_commit(root, DAY) == 0, capsys.readouterr().out
    capsys.readouterr()
    assert not path.exists()
    report = (root / sdlc.retro.report_rel(DAY)).read_text(encoding="utf-8")
    assert "### Speed: Reviews wait on the person." in _part(report, "Insights")


# ---------------------------------------------------------------- the Experience section (190)


@pytest.mark.parametrize(
    "answer, expected",
    [
        ("3 fine", (3, None)),
        ("2 the reviews dragged", (2, "the reviews dragged")),
        ("4 — quick this time", (4, "quick this time")),
        ("1 In the Way", (1, None)),
        ("3, the reviews waited on me", (3, "the reviews waited on me")),
        ("4", (4, None)),
        ("5 great", (None, "5 great")),
        ("12 things", (None, "12 things")),
        ("the builds were slow", (None, "the builds were slow")),
        ("", (None, None)),
        ("   ", (None, None)),
    ],
)
def test_an_experience_answer_reads_its_rating_and_line(answer, expected) -> None:
    """190 R4: a leading 1 to 4 is the rating, the rest the line, the option's own label no line;
    anything else is no rating and all of it the line."""
    assert sdlc.retro.experience_answer(answer) == expected


def _experience(root: Path, day: date, text: str) -> Path:
    """The day's experience draft, holding `text` as the skill writes it."""
    path = root / sdlc.retro.experience_rel(day)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _felt_row(rating: str, last: str, trend: str) -> str:
    return f"| {sdlc.retro.EXPERIENCE_FIGURE} | {rating} | {last} | {trend} |"


def test_retro_commit_renders_the_rating_and_removes_its_draft(tmp_path, capsys) -> None:
    """190 R5: the rating and the line go into `## Experience`, the commit holds the report and
    never the draft, and the draft is gone once the commit is made."""
    root = _repo(tmp_path)
    _direction(root)
    path = _experience(root, DAY, "Answer: 2 the reviews dragged\n")
    assert sdlc.retro.cmd_retro_commit(root, DAY) == 0, capsys.readouterr().out
    out = json.loads(capsys.readouterr().out)
    draft = sdlc.retro.experience_rel(DAY)
    assert draft not in out["paths"] and not path.exists()
    assert "experience draft removed" in out["done"]
    assert draft not in _git(root, "show", "--name-only", "--format=", "HEAD").splitlines()
    report = (root / sdlc.retro.report_rel(DAY)).read_text(encoding="utf-8")
    part = _part(report, "Experience")
    assert "| " + " | ".join(sdlc.retro.EXPERIENCE_HEAD) + " |" in part
    assert _felt_row("2", "—", "unknown") in part
    assert "Their line: the reviews dragged" in part
    assert _git(root, "status", "--porcelain") == ""


def test_a_rating_with_no_line_says_so() -> None:
    """190 R5: a rating with no line reads `No line given.`; a line with no rating keeps it."""
    assert sdlc.retro._experience_text("4 smooth", None).endswith(sdlc.retro.NO_LINE)
    text = sdlc.retro._experience_text("the builds | were slow", None)
    assert _felt_row("—", "—", "unknown") in text and "Their line: the builds | were slow" in text


def test_the_experience_says_not_rated_without_a_draft(tmp_path: Path, capsys) -> None:
    """190 R6: with no draft the row's value is `—`, its trend `unknown`, and the line says no
    rating was given, in `retro-commit`'s report and in `retro --report`, which previews a draft
    that is there and writes nothing."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    part = _part(_report(root), "Experience")
    assert _felt_row("—", "—", "unknown") in part and sdlc.retro.NOT_RATED in part
    assert sdlc.retro.cmd_retro(root, report=True) == 0
    part = _part(capsys.readouterr().out, "Experience")
    assert _felt_row("—", "—", "unknown") in part and sdlc.retro.NOT_RATED in part
    _experience(root, date.today(), "Answer: 3 fine\n")
    before = _state(root)
    assert sdlc.retro.cmd_retro(root, report=True) == 0
    part = _part(capsys.readouterr().out, "Experience")
    assert _felt_row("3", "—", "unknown") in part and sdlc.retro.NO_LINE in part
    assert _state(root) == before
    (root / sdlc.retro.experience_rel(date.today())).unlink()
    _direction(root)
    assert sdlc.retro.cmd_retro_commit(root, DAY) == 0, capsys.readouterr().out
    report = (root / sdlc.retro.report_rel(DAY)).read_text(encoding="utf-8")
    assert sdlc.retro.NOT_RATED in _part(report, "Experience")


def test_retro_commit_refuses_an_experience_draft_without_an_answer(tmp_path, capsys) -> None:
    """190 R7: a draft with no `Answer:` line is refused, found before anything is written."""
    root = _repo(tmp_path)
    _direction(root)
    _experience(root, DAY, "3 fine\n")
    before = _state(root)
    assert sdlc.retro.cmd_retro_commit(root, DAY) == 1
    refusals = json.loads(capsys.readouterr().out)["refusals"]
    rel = sdlc.retro.experience_rel(DAY)
    assert f"experience: {rel} has no Answer: line" in refusals, refusals
    assert _state(root) == before


def test_a_failed_commit_leaves_the_experience_draft_for_a_rerun(tmp_path, capsys) -> None:
    """190 R8: a refused `git commit` leaves the draft and removes the report, HEAD unmoved; the
    rerun commits and removes the draft."""
    root = _repo(tmp_path)
    _direction(root)
    path = _experience(root, DAY, "Answer: 4 smooth\n")
    hook = root / ".git" / "hooks" / "pre-commit"
    hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    head = _git(root, "rev-parse", "HEAD")
    assert sdlc.retro.cmd_retro_commit(root, DAY) == 1
    out = json.loads(capsys.readouterr().out)
    assert any(r.startswith("git commit failed") for r in out["refusals"]), out["refusals"]
    assert path.is_file() and _git(root, "rev-parse", "HEAD") == head
    assert not (root / sdlc.retro.report_rel(DAY)).exists()
    hook.unlink()
    assert sdlc.retro.cmd_retro_commit(root, DAY) == 0, capsys.readouterr().out
    capsys.readouterr()
    assert not path.exists()
    report = (root / sdlc.retro.report_rel(DAY)).read_text(encoding="utf-8")
    assert _felt_row("4", "—", "unknown") in _part(report, "Experience")


def test_the_next_retro_reads_the_last_rating_back(tmp_path: Path, capsys) -> None:
    """190 R9: the second retrospective's row reads the first's rating as its last, with the
    trend; `retro`'s `experience.last` is the newest report's rating and line."""
    root = _repo(tmp_path)
    assert sdlc.retro.retro(root, sdlc.load_config(root)[0], DAY)["experience"] == {"last": None}
    _direction(root)
    _experience(root, DAY, "Answer: 2 the reviews dragged\n")
    assert sdlc.retro.cmd_retro_commit(root, DAY) == 0, capsys.readouterr().out
    later = date(2026, 10, 25)
    (root / ".sdlc" / "DIRECTION.md").write_text("# Direction\n\nNew goals.\n", encoding="utf-8")
    _experience(root, later, "Answer: 3, quicker now\n")
    assert sdlc.retro.cmd_retro_commit(root, later) == 0, capsys.readouterr().out
    capsys.readouterr()
    report = (root / sdlc.retro.report_rel(later)).read_text(encoding="utf-8")
    assert _felt_row("3", "2", "up") in _part(report, "Experience")
    got = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 26))["experience"]
    assert got == {"last": {"date": "2026-10-25", "rating": 3, "line": "quicker now"}}


@pytest.mark.parametrize(
    "rating, last, trend",
    [(3, 2, "up"), (2, 3, "down"), (3, 3, "flat"), (None, 3, "unknown"), (3, None, "unknown")],
)
def test_the_experience_trend_needs_both_ratings(rating, last, trend) -> None:
    """190 R9: one person's single answer, so no minimum count: only both sides."""
    assert sdlc.retro._experience_trend(rating, last) == trend


def test_a_report_without_the_table_reads_back_as_no_last(tmp_path: Path) -> None:
    """190 R9: a last report from before this change (no Experience table) gives `last: null`;
    a `—` rating is `rating: null` with its line kept."""
    root = _repo(tmp_path)
    _record(root)
    assert sdlc.retro._last_rows(root, {"sha": "HEAD", "date": "2026-10-10"})["experience"] is None
    rel = sdlc.retro.report_rel(date(2026, 10, 12))
    (root / rel).parent.mkdir(parents=True, exist_ok=True)
    (root / rel).write_text(
        "# Report\n\n## Experience\n\n" + sdlc.retro._experience_text("slow builds", None) + "\n",
        encoding="utf-8",
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Retrospective 2026-10-12")
    got = sdlc.retro._last_rows(root, {"sha": "HEAD", "date": "2026-10-12"})["experience"]
    assert got == {"date": "2026-10-12", "rating": None, "line": "slow builds"}


@pytest.mark.parametrize("cell", ["abc", "7", "0", "2.5", "inf", ""])
def test_a_hand_edited_rating_reads_back_as_none(cell) -> None:
    """Nit 2026-11-20-33: a report's rating cell, edited by hand to anything but a whole 1 to 4,
    reads back as no rating, its line kept, never raising or passing on a rating the question
    never offered."""
    text = sdlc.retro._experience_text("3 slow builds", None)
    edited = text.replace(_felt_row("3", "—", "unknown"), _felt_row(cell, "—", "unknown"))
    assert edited != text
    got = sdlc.retro._last_experience("# Report\n\n## Experience\n\n" + edited, "2026-10-12")
    assert got == {"date": "2026-10-12", "rating": None, "line": "slow builds"}
    assert sdlc.retro._last_experience("## Experience\n\n" + text, None)["rating"] == 3


def test_experience_is_not_a_template_read() -> None:
    """190 R10: `{{experience}}` is optional, so an override without it isn't breaking."""
    reads = sdlc.TEMPLATE_READS["retro.md"]
    assert "{{experience}}" not in reads.get("placeholders", ())
    assert "Experience" not in reads.get("headings", ())


def test_an_override_without_experience_still_renders(tmp_path: Path, capsys) -> None:
    """190 R10: the 189 template (no `## Experience`) renders every section it has, and
    `retro-commit` takes a draft with it all the same."""
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    old = template.replace("## Experience\n\n{{experience}}\n\n", "")
    assert old != template and "{{experience}}" not in old
    root = _repo(tmp_path)
    (root / ".sdlc" / "templates").mkdir(parents=True)
    (root / ".sdlc" / "templates" / "retro.md").write_text(old, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "override")
    text = _report(root)
    assert re.findall(r"^## (.+)$", text, re.M) == [s for s in SECTIONS if s != "Experience"]
    assert "{{" not in text
    _direction(root)
    path = _experience(root, DAY, "Answer: 3 fine\n")
    assert sdlc.retro.cmd_retro_commit(root, DAY) == 0, capsys.readouterr().out
    assert not path.exists()


def test_reference_names_the_rating_and_its_draft() -> None:
    """190 R13: *Retrospectives* names `experience`, the scale, the draft and that it is never
    committed, and still says what `retro-commit` holds."""
    text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
    retros = " ".join(text.split("## Retrospectives")[1].split("\n## ")[0].split())
    for needed in ("`experience`", "1 to 4", "`.sdlc/retros/<date>.experience.md`",
                   "never committed", "retro-commit` commits those files and nothing else",
                   "`{{experience}}`"):  # fmt: skip
        assert needed in retros, needed
    process = (ROOT / "docs" / "PROCESS.md").read_text(encoding="utf-8")
    assert "the experience draft" in process.split('written["writes:')[1].split("\n")[0]


def test_reference_and_step_0_name_the_aim_keys() -> None:
    """190 R14 (nit 2026-11-19-18): the aim keys 168 added are named where a reader looks."""
    text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
    retros = text.split("## Retrospectives")[1].split("\n## ")[0]
    skill = (ROOT / "skills" / "retro" / "SKILL.md").read_text(encoding="utf-8")
    step0 = skill.split("## Step 0")[1].split("\n## Step 1")[0]
    for key in ("`work_mix`", "`time_to_users`", "`follow_through`"):
        assert key in retros, key
        assert key in step0, key


# ---------------------------------------------------------------- the Tests section (674)

TESTS_HEADER = "| Test figure | Value | Last retrospective | Change |"


def _reading_path(root: Path) -> Path:
    return root / ".git" / sdlc.retro.TESTS_READING


def _kept(root: Path) -> dict:
    return json.loads(_reading_path(root).read_text(encoding="utf-8"))


def _ok_reading(day: str, tests: int, seconds: float, files: list[tuple]) -> dict:
    return {
        "version": 1, "day": day, "state": "ok", "tests": tests, "seconds": seconds,
        "files": [{"file": f, "cases": n, "seconds": sec, "share": share}
                  for f, n, sec, share in files],
        "failed": [],
    }  # fmt: skip


def test_retro_keeps_a_reading_of_the_test_times_and_no_output(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """674 R6: the JSON run keeps the day, state, counts, files and each failure's kind in the git
    common dir; never a command's output, its stderr or a test's id. Unset keeps nothing, and a
    write that fails changes nothing `retro` prints or returns."""
    root = _repo(tmp_path)
    assert sdlc.retro.cmd_retro(root) == 0
    capsys.readouterr()
    assert not _reading_path(root).exists(), "unset keeps nothing"
    _junit(tmp_path / "junit.xml", [2.0, 1.0])
    leak = "echo leaked-out; echo leaked-err >&2; exit 3"
    _config(
        root, f'[retro]\ntest_times = ["cat {(tmp_path / "junit.xml").as_posix()}", "{leak}"]\n'
    )
    assert sdlc.retro.cmd_retro(root) == 0
    printed = json.loads(capsys.readouterr().out)
    kept = _kept(root)
    assert set(kept) == {"version", "day", "state", "tests", "seconds", "files", "failed"}
    assert (kept["day"], kept["state"]) == (date.today().isoformat(), "ok")
    assert (kept["tests"], kept["seconds"], kept["failed"]) == (2, 3.0, ["exited 3"])
    assert kept["files"] == printed["tests"]["times"]["files"]
    raw = _reading_path(root).read_text(encoding="utf-8")
    assert "leaked" not in raw and "::" not in raw, raw
    monkeypatch.setattr(sdlc.retro, "TIMES_TIMEOUT", 0.5)
    monkeypatch.setattr(sdlc.retro, "TIMES_LIMIT", 50)
    junit = (tmp_path / "junit.xml").as_posix()
    _config(root, f'[retro]\ntest_times = ["{leak}", "echo not xml", "sleep 5", "cat {junit}"]\n')
    assert sdlc.retro.cmd_retro(root) == 0
    capsys.readouterr()
    kept = _kept(root)
    assert kept["state"] == "failed" and kept["failed"] == [
        "exited 3", "not JUnit XML", "timed out", "truncated",
    ], kept  # fmt: skip
    assert "leaked" not in _reading_path(root).read_text(encoding="utf-8")
    _reading_path(root).unlink()
    _reading_path(root).mkdir()
    assert sdlc.retro.cmd_retro(root) == 0
    assert json.loads(capsys.readouterr().out)["tests"]["times"]["state"] == "failed"


def test_the_tests_table_reads_back_into_the_next_report(tmp_path: Path) -> None:
    """674 R7: `## Tests` shows cases, seconds and each file's seconds and share under its header,
    which `_last_rows()` reads back; the next report shows each against it, `value − last`, and
    `—` for a file new to the list."""
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    first = _ok_reading(
        "2026-10-24", 120, 30.5,
        [("tests/test_a|b.py", 100, 20.0, 0.656), ("tests.test_sync", 20, 10.5, 0.344)],
    )  # fmt: skip
    text = sdlc.retro.render_report(template, {"process": _views([])}, tests=first)
    assert TESTS_HEADER in _part(text, "Tests")
    root = _repo(tmp_path)
    rel = sdlc.retro.report_rel(DAY)
    (root / rel).parent.mkdir(parents=True, exist_ok=True)
    (root / rel).write_text(text, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Retrospective 2026-10-24")
    last = sdlc.retro._last_rows(root, {"sha": "HEAD", "date": "2026-10-24"})["tests"]
    assert last == {
        ("Cases",): 120, ("Seconds",): 30.5,
        ("Seconds: tests/test_a|b.py",): 20, ("Share: tests/test_a|b.py",): 0.656,
        ("Seconds: tests.test_sync",): 10.5, ("Share: tests.test_sync",): 0.344,
    }  # fmt: skip
    second = _ok_reading(
        "2026-10-31", 130, 28.0,
        [("tests/test_a|b.py", 105, 21.0, 0.75), ("tests/test_new.py", 25, 7.0, 0.25)],
    )  # fmt: skip
    text = sdlc.retro.render_report(
        template, {"process": _views([]), "tests_last": last}, tests=second
    )
    part = _part(text, "Tests")
    for row in ("| Cases | 130 | 120 | +10 |", "| Seconds | 28 | 30.5 | −2.5 |",
                "| Seconds: tests/test_a\\|b.py | 21 | 20 | +1 |",
                "| Share: tests/test_a\\|b.py | 0.75 | 0.656 | +0.094 |",
                "| Seconds: tests/test_new.py | 7 | — | — |"):  # fmt: skip
        assert row in part, (row, part)
    assert "test_sync" not in part


def test_tests_without_figures_is_one_sentence(tmp_path: Path, capsys) -> None:
    """674 R8: unset, no reading for the report's day (missing, another day's, unreadable), or a
    failed one: one sentence, no table and no old figure; a failure's sentence names each kind of
    failure alone, nothing a command printed."""
    template = "## Tests\n\n{{tests}}\n"
    unset = sdlc.retro.render_report(template, {"process": _views([])})
    assert "|" not in unset and "retro.test_times" in unset
    root = _repo(tmp_path)
    _config(root, '[retro]\ntest_times = ["echo leaked-out; echo leaked-err >&2; exit 3"]\n')
    cfg = sdlc.load_config(root)[0]
    day = date.today()
    seen = set()
    for kept in (None, "garbage", _ok_reading("2026-10-23", 9, 9.0, [("tests/old.py", 9, 9.0, 1)])):
        if kept is not None:
            _reading_path(root).write_text(
                kept if isinstance(kept, str) else json.dumps(kept), encoding="utf-8"
            )
        view = sdlc.retro._kept_tests(root, cfg, day)
        text = sdlc.retro.render_report(template, {"process": _views([])}, tests=view)
        assert "|" not in text and "old.py" not in text and text.count(".") >= 1, text
        seen.add(text)
    assert len(seen) == 1, "a missing, unreadable or old reading reads the same"
    assert sdlc.retro.cmd_retro(root) == 0
    capsys.readouterr()
    text = sdlc.retro.retro_report(root, cfg, day)
    part = _part(text, "Tests")
    assert "exited 3" in part and "leaked" not in part and TESTS_HEADER not in part, part
    times, failures = part.strip().split("\n\n")
    assert "\n" not in times, "one sentence"
    assert failures.startswith("Nothing recorded: "), "811 R12: the failures' own sentence"


def test_retro_commit_renders_the_kept_reading_and_never_reruns_test_times(
    tmp_path: Path, capsys
) -> None:
    """674 R9: `retro-commit` after `retro` reads the kept reading under its lock, runs no
    `retro.test_times`, and commits the reading's figures in its Tests table."""
    root = _repo(tmp_path)
    _junit(tmp_path / "junit.xml", [2.0, 1.0])
    ran = (tmp_path / "ran-times").as_posix()
    report = (tmp_path / "junit.xml").as_posix()
    _config(root, f'[retro]\ntest_times = ["touch {ran} && cat {report}"]\n')
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "config")
    assert sdlc.retro.cmd_retro(root) == 0
    capsys.readouterr()
    assert Path(ran).exists()
    Path(ran).unlink()
    _direction(root)
    assert sdlc.retro.cmd_retro_commit(root) == 0, capsys.readouterr().out
    assert not Path(ran).exists(), "retro-commit ran retro.test_times"
    committed = _git(root, "show", f"HEAD:{sdlc.retro.report_rel(date.today())}")
    part = _part(committed, "Tests")
    assert TESTS_HEADER in part and "| Cases | 2 |" in part and "| Seconds | 3 |" in part, part
    assert "| Seconds: tests/test_drafts.py | 3 |" in part, part


def test_tests_is_not_a_template_read_and_an_override_without_it_renders() -> None:
    """674 R10: `{{tests}}` is optional, as `{{experience}}` is: an override without it renders,
    raising nothing and leaving no placeholder."""
    reads = sdlc.TEMPLATE_READS["retro.md"]
    assert "{{tests}}" not in reads.get("placeholders", ())
    assert "Tests" not in reads.get("headings", ())
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    old = template.replace("## Tests\n\n{{tests}}\n\n", "")
    assert old != template and "{{tests}}" not in old
    reading = _ok_reading("2026-10-24", 2, 3.0, [("tests/test_a.py", 2, 3.0, 1.0)])
    text = sdlc.retro.render_report(old, {"process": _views([])}, tests=reading)
    assert "{{" not in text and TESTS_HEADER not in text


# ---------------------------------------------------------------- origins


def _from(name: str, origin: str | None) -> str:
    nid, slug = name.split("-", 1)
    text = INTENT.format(
        id=nid, slug=slug, tier=1, impact="patch", created="2026-10-01", title=slug
    )
    return text if origin is None else text.replace("idea:\n", f"idea:\norigin: {origin}\n", 1)


def test_retro_counts_changes_by_origin(tmp_path: Path) -> None:
    """A window's closed changes by where their findings came from; one with no line is unknown,
    never `self`, and a change before the window, or dropped, isn't counted."""
    root = _repo(tmp_path)
    _close(root, "001-before", intent=_from("001-before", "host"), closed="2026-10-01")
    _record(root, "2026-10-01")
    _close(root, "002-a", intent=_from("002-a", "host"), closed="2026-10-05")
    _close(root, "003-b", intent=_from("003-b", "self"), closed="2026-10-06")
    _close(root, "004-c", intent=_from("004-c", None), closed="2026-10-07")
    _drop(root, "005-d", dropped="2026-10-08")
    out = _retro(root)
    assert [d["name"] for d in out["dropped"]] == ["005-d"]
    assert out["origins"] == {
        "host": ["002-a"], "self": ["003-b"], "unknown": ["004-c"], "n": 3
    }  # fmt: skip


def test_a_window_before_origins_reads_as_all_unknown(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-a")
    _close(root, "002-b")
    assert _retro(root)["origins"] == {
        "host": [], "self": [], "unknown": ["001-a", "002-b"], "n": 2
    }  # fmt: skip


def test_the_reference_names_stops_by_cause() -> None:
    """290 R11: the reference's `autonomy` paragraph and the scorecard's spurious stops name the
    cause record and the split it gives."""
    reference = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
    scorecard = (ROOT / "docs" / "RETRO-SCORECARD.md").read_text(encoding="utf-8")
    stops = scorecard[scorecard.index("### Supporting: spurious stops") :]
    stops = stops[: stops.index("\n### ")]
    for name, text in (("REFERENCE.md", reference), ("RETRO-SCORECARD.md", stops)):
        for said in ("mend-causes", "by_cause", "by_role"):
            assert said in text, (name, said)
    assert "`unknown`" in reference


def test_reference_describes_every_follow_through_kind() -> None:
    """341 R13: REFERENCE.md's `follow_through` paragraph names each kind it scores, and no longer
    says the intent titles go unrecorded."""
    text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
    para = next(p for p in text.split("\n\n") if "`follow_through` scores" in p)
    flat = " ".join(para.split())
    for kind in ("seeds", "milestones", "intents"):
        assert kind in flat, kind
    assert "`proposed:`" in flat and "`same_title`" in flat
    assert "nothing records" not in flat


# ---------------------------------------------------------------- 359: waits for the machine


def test_a_line_without_machine_fields_is_still_split() -> None:
    """359 R14: a `Close` line from before 359 (343's five `idle_*`, 308's `wait_*`) is still
    split; `pool` and `memory` are shared over the lines that carry them, by their report
    names."""
    old = {"lead": 100, "idle": 30, "idle_decide": 10, "idle_asked": 5, "idle_gate": 4,
           "idle_slot": 1, "idle_rest": 10, "ready_wait": 40, "wait_checks": 10, "wait_asked": 10,
           "wait_train": 0, "wait_slot": 10, "wait_rest": 10}  # fmt: skip
    new = {"lead": 100, "idle": 20, "idle_decide": 2, "idle_asked": 2, "idle_pool": 6,
           "idle_memory": 4, "idle_gate": 2, "idle_slot": 0, "idle_rest": 4, "ready_wait": 10,
           "wait_checks": 0, "wait_asked": 0, "wait_train": 0, "wait_pool": 5, "wait_memory": 0,
           "wait_gate": 0, "wait_slot": 0, "wait_rest": 5}  # fmt: skip
    changes = [_led("001-a", 2, "factory", old), _led("002-b", 2, "factory", new)]
    lead = _views(changes)["lead"]
    assert lead["idle_causes"]["decide"] == {"share": 0.24, "changes": 2}
    assert lead["idle_causes"]["pool"] == {"share": 0.3, "changes": 1}
    assert lead["idle_causes"]["memory"] == {"share": 0.2, "changes": 1}
    assert lead["ready_causes"]["pool"] == {"share": 0.5, "changes": 1}
    assert lead["ready_causes"]["checks"] == {"share": 0.2, "changes": 2}
    alone = _views(changes[:1])["lead"]
    assert "pool" not in alone["idle_causes"] and alone["idle_causes"]["decide"]["changes"] == 1
    assert sdlc.retro.READY_NAMES["pool"] == sdlc.retro.IDLE_NAMES["pool"] == "the machine's slots"
    assert sdlc.retro.READY_NAMES["memory"] == sdlc.retro.IDLE_NAMES["memory"] == "memory"
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    text = sdlc.retro.render_report(template, {"process": _views(changes)})
    assert "the machine's slots 30% (of 1), memory 20% (of 1)" in text, text


def _wait_row(step: str, since: str, until: str, pool: float, memory: float, **kw) -> str:
    return (
        json.dumps(
            {
                "step": step,
                "kind": kw.get("kind", "gate"),
                "since": since,
                "until": until,
                "pool": pool,
                "memory": memory,
                "took": True,
            }
        )
        + "\n"
    )


def test_the_retro_counts_machine_waits_by_step_and_cause(tmp_path: Path) -> None:
    """359 R15: the pipeline's `machine` reads each factory change's committed wait rows: per
    step the waits and the spread of their seconds, the seconds by cause, which cause dominates,
    and the changes; a change built by hand counts in none, and with nothing to divide by the
    per-change figure is null."""
    root = _repo(tmp_path)
    rows = (_wait_row("gate", "2026-10-01T10:00:00Z", "2026-10-01T10:01:40Z", 60, 40)
            + _wait_row("agent", "2026-10-01T11:00:00Z", "2026-10-01T11:00:30Z", 30, 0,
                        kind="agent")
            + json.dumps({"step": "gate", "since": "2026-10-01T12:00:00Z",
                          "until": "2026-10-01T12:00:10Z"}) + "\n")  # fmt: skip
    _factory(root, "001-reopen-drafts", {"decision.md": READY,
                                         "runs/machine-waits.jsonl": rows})  # fmt: skip
    _factory(root, "002-draft-titles", {"decision.md": READY})
    _close(root, "003-by-hand")
    machine = _pipeline(root)["machine"]
    assert machine["steps"]["gate"] == {"waits": 2, "seconds": {"n": 2, "median": 55.0,
                                                                "p85": 100.0}}  # fmt: skip
    assert machine["steps"]["agent"] == {"waits": 1, "seconds": {"n": 1, "median": 30.0,
                                                                 "p85": 30.0}}  # fmt: skip
    assert machine["seconds"] == {"pool": 90.0, "memory": 40.0, "unknown": 10.0}
    assert machine["dominant"] == "slots"
    assert (machine["changes"], machine["n"], machine["per_change"]) == (1, 2, 70.0)
    by_change = {c["name"]: c["machine_wait"] for c in _pipeline(root)["changes"]}
    assert by_change == {"001-reopen-drafts": 140.0, "002-draft-titles": 0.0}
    text = sdlc.retro._pipeline_speed_text(_pipeline(root), {})
    assert "Waits for the machine: 3 over 1 of 2 factory changes" in text, text
    assert "slots dominate" in text and "- gate: 2 waits" in text, text


def _use_row(
    step: str, at: str, wall: float, cpu: float, share: int, weight: int, peak_kb: int | None = None
) -> str:
    return json.dumps({"step": step, "kind": "gate", "level": "normal",
                       "since": f"2026-10-01T{at}Z", "until": f"2026-10-01T{at}Z", "wall": wall,
                       "cpu": cpu, "peak_kb": peak_kb, "share": share, "weight": weight,
                       "nested": 0, "pool": 8}) + "\n"  # fmt: skip


def test_pipeline_use_per_step(tmp_path: Path) -> None:
    """360 R13: the pipeline's `use` reads each factory change's committed use rows, summed by
    step: runs, the cores used (cpu over wall), the share given and the slots held (each over
    wall), cores over share, the largest peak, and the changes of `n`; a change with no rows is
    unmeasured, never a use of 0; each change's own figures are in `changes` alone, which only
    `--metrics` prints; the report gives a line a step."""
    root = _repo(tmp_path)
    rows = (_use_row("gate", "10:00:00", 100, 400, 6, 6, 2048)
            + _use_row("gate", "10:10:00", 100, 800, 6, 6, 4096)
            + _use_row("agent", "11:00:00", 600, 120, 1, 1))  # fmt: skip
    _factory(root, "001-reopen-drafts", {"decision.md": READY,
                                         "runs/machine-use.jsonl": rows})  # fmt: skip
    _factory(root, "002-draft-titles", {
        "decision.md": READY,
        "runs/machine-use.jsonl": _use_row("gate", "12:00:00", 200, 0, 6, 6),
    })  # fmt: skip
    _factory(root, "003-no-rows", {"decision.md": READY})
    _close(root, "004-by-hand")
    use = _pipeline(root)["use"]
    assert use["steps"]["gate"] == {
        "runs": 3,
        "cores": 3.0,
        "share": 6.0,
        "cpu_per_run": 400.0,
        "slots": 6.0,
        "ratio": 0.5,
        "peak_mb": 4,
        "changes": 2,
        "n": 3,
    }, use
    assert use["steps"]["agent"] == {
        "runs": 1,
        "cores": 0.2,
        "share": 1.0,
        "cpu_per_run": 120.0,
        "slots": 1.0,
        "ratio": 0.2,
        "peak_mb": None,
        "changes": 1,
        "n": 3,
    }, use
    assert list(use["steps"]) == ["gate", "agent"]
    assert (use["changes"], use["n"]) == (2, 3)
    by_change = {c["name"]: c["use"] for c in _pipeline(root)["changes"]}
    assert by_change["003-no-rows"] == {} and by_change["002-draft-titles"]["gate"]["cores"] == 0.0
    text = sdlc.retro._pipeline_speed_text(_pipeline(root), {})
    assert "Machine use, by step, over 2 of 3 factory changes" in text, text
    assert "- gate: 3 runs, 3 cores used of 6 given (ratio 0.5), 6 slots held" in text, text
    assert "peak 4 MB" in text and "- agent: 1 runs" in text, text
    out = sdlc.retro._lean_out(_retro(root), metrics=False)
    assert "changes" not in out["pipeline"] and "use" in out["pipeline"]


def test_use_quotients_are_null_with_nothing_to_divide() -> None:
    """360 R13: with no wall, or no share given, every quotient is null, never 0."""
    found = [{"machine_use": [{"step": "check", "wall": 0.0, "cpu": 0.0, "share": None,
                               "weight": None, "peak_kb": None}]}]  # fmt: skip
    step = sdlc.retro._machine_use(found)["steps"]["check"]
    assert (step["cores"], step["share"], step["slots"], step["ratio"]) == (None,) * 4, step
    assert sdlc.retro._machine_use([])["steps"] == {}


def test_no_machine_wait_reads_as_none(tmp_path: Path) -> None:
    """359 R15: with no rows, nothing dominates, the seconds are 0 and the steps none; with no
    factory change, the per-change figure is null."""
    root = _repo(tmp_path)
    _factory(root, "001-reopen-drafts", {"decision.md": READY})
    machine = _pipeline(root)["machine"]
    assert machine["dominant"] == "none" and machine["steps"] == {}
    assert machine["seconds"] == {"pool": 0.0, "memory": 0.0, "unknown": 0.0}
    (tmp_path / "hand").mkdir()
    root = _repo(tmp_path / "hand")
    _close(root, "001-by-hand")
    machine = _pipeline(root)["machine"]
    assert (machine["n"], machine["per_change"], machine["dominant"]) == (0, None, "none")


def test_memory_dominates_when_it_held_the_more() -> None:
    """359 R15: with more seconds waiting for memory than for slots, `memory` dominates, and the
    report says so."""
    row = {"step": "agent", "pool": 10.0, "memory": 50.0, "unknown": 0.0}
    machine = sdlc.retro._machine_waits([{"machine_waits": [row]}])
    assert machine["dominant"] == "memory" and machine["per_change"] == 60.0, machine
    text = "\n".join(sdlc.retro._machine_text(machine))
    assert "slots 10s, memory 50s" in text and "memory dominates" in text, text


SMALL, LARGE = "aaaa1111", "bbbb2222"


def _on(cls: str | None, cores: int = 8, mem: int = 16, arch: str = "arm64") -> tuple[str, ...]:
    """The `Close` commit's `Sdlc-Machine` line for a change run on `cls` (a partial reading,
    with no class, when `cls` is None)."""
    tail = f" class={cls}" if cls else ""
    return (f"Sdlc-Machine: cores={cores} mem_gb={mem} arch={arch}{tail}",)


def _fresh(path: Path) -> Path:
    """A repo of its own under `path`, for a test that builds more than one."""
    path.mkdir(parents=True, exist_ok=True)
    return _repo(path)


def _gated(root: Path, name: str, seconds: tuple[float, ...], machine: tuple = (), **kw) -> None:
    """A factory change whose round gates each took `seconds`, closed on `machine`."""
    files = {"decision.md": READY}
    for i, s in enumerate(seconds, 1):
        files[f"build/round-{i}.gate.md"] = _gate_file(("PASS", s, 1.0))
    files.update(kw.pop("files", {}))
    _factory(root, name, files, trailers=machine, **kw)


def test_a_change_without_a_machine_class_is_unknown_never_guessed(tmp_path: Path) -> None:
    """372 R9: the pipeline lists the window's classes, each with its facts and changes, and
    counts in `unknown` alone a change closed before the line and one whose reading had no class:
    never a class guessed for it."""
    root = _repo(tmp_path)
    _gated(root, "001-before-the-line", (10.0,))
    _gated(root, "002-reopen-drafts", (10.0,), _on(SMALL))
    _gated(root, "003-draft-titles", (10.0,), _on(LARGE, cores=16, mem=64))
    _gated(root, "004-partial", (10.0,), ("Sdlc-Machine: cores=8",))
    out = _pipeline(root)
    assert out["classes"] == {
        SMALL: {"cores": 8, "mem_gb": 16, "arch": "arm64", "changes": 1},
        LARGE: {"cores": 16, "mem_gb": 64, "arch": "arm64", "changes": 1},
    }
    assert out["unknown"] == 2


def test_durations_split_by_machine_class_only_when_mixed(tmp_path: Path) -> None:
    """372 R10: a window on one class keeps each figure as it was, with no `by_class`; a window
    over two classes and an unknown machine splits the gates, the waits and the use by group,
    each group's `n` adding up to the pooled one."""
    rows = _wait_row("gate", "2026-10-01T10:00:00Z", "2026-10-01T10:00:10Z", 10, 0)
    use = _use_row("gate", "10:00:00", 100, 400, 6, 6)
    files = {"runs/machine-waits.jsonl": rows, "runs/machine-use.jsonl": use}
    one = _fresh(tmp_path / "one")
    _gated(one, "001-reopen-drafts", (10.0, 30.0), _on(SMALL), files=files)
    _gated(one, "002-draft-titles", (20.0,), _on(SMALL), files=files)
    out = _pipeline(one)
    assert out["gates"]["window"]["round"]["seconds"] == {"n": 3, "median": 20.0, "p85": 30.0}
    assert "by_class" not in out["gates"]["window"]["round"]
    assert "by_class" not in out["machine"]["steps"]["gate"]
    assert "by_class" not in out["use"]["steps"]["gate"]

    two = _fresh(tmp_path / "two")
    _gated(two, "001-reopen-drafts", (10.0, 30.0), _on(SMALL), files=files)
    _gated(two, "002-draft-titles", (20.0,), _on(LARGE, cores=16), files=files)
    _gated(two, "003-before-the-line", (40.0,), files=files)
    out = _pipeline(two)
    gate = out["gates"]["window"]["round"]
    assert gate["seconds"] == {"n": 4, "median": 25.0, "p85": 40.0}
    assert set(gate["by_class"]) == {SMALL, LARGE, "unknown"}
    assert gate["by_class"][SMALL]["seconds"] == {"n": 2, "median": 20.0, "p85": 30.0}
    assert sum(g["seconds"]["n"] for g in gate["by_class"].values()) == gate["seconds"]["n"]
    assert sum(g["wait"]["n"] for g in gate["by_class"].values()) == gate["wait"]["n"]
    waits = out["machine"]["steps"]["gate"]
    assert set(waits["by_class"]) == {SMALL, LARGE, "unknown"}
    assert sum(g["waits"] for g in waits["by_class"].values()) == waits["waits"] == 3
    step = out["use"]["steps"]["gate"]
    assert set(step["by_class"]) == {SMALL, LARGE, "unknown"}
    assert sum(g["runs"] for g in step["by_class"].values()) == step["runs"] == 3
    assert step["by_class"][LARGE]["changes"] == 1


def test_per_core_figures_leave_out_unknown_machines(tmp_path: Path) -> None:
    """372 R11: a gate's `core_seconds` is each attempt's seconds times its change's cores, over
    the attempts whose cores are known: 100 s on 8 cores and 50 s on 16 are both 800, and an
    attempt on an unknown machine counts in `seconds` alone; a use step's `cpu_per_run` is its
    CPU seconds over its runs."""
    root = _repo(tmp_path)
    use = _use_row("gate", "10:00:00", 100, 400, 6, 6)
    use += _use_row("gate", "10:10:00", 100, 200, 6, 6)
    _gated(root, "001-reopen-drafts", (100.0,), _on(SMALL, cores=8),
           files={"runs/machine-use.jsonl": use})  # fmt: skip
    _gated(root, "002-draft-titles", (50.0,), _on(LARGE, cores=16))
    _gated(root, "003-before-the-line", (70.0,))
    gate = _pipeline(root)["gates"]["window"]["round"]
    assert gate["seconds"]["n"] == 3
    assert gate["core_seconds"] == {"n": 2, "median": 800.0, "p85": 800.0}
    assert _pipeline(root)["use"]["steps"]["gate"]["cpu_per_run"] == 300.0


def _mixed(path: Path, before: list[tuple], now: list[tuple]) -> dict:
    """A repo under `path` with a window and the last, each a list of `(class, seconds)` round
    gates, one change each, the small class on 8 cores and the large on 16, a class of None a
    reading with no class; returns the pipeline's gates."""
    root = _fresh(path)
    for i, (cls, s) in enumerate(before, 1):
        _gated(root, f"{i:03}-before-{i}", (s,), _on(cls, cores=8 if cls == SMALL else 16),
               closed="2026-10-01")  # fmt: skip
    _retrospective(root, "2026-10-05", "# Direction\n")
    for i, (cls, s) in enumerate(now, len(before) + 1):
        _gated(root, f"{i:03}-now-{i}", (s,), _on(cls, cores=8 if cls == SMALL else 16),
               closed="2026-10-06")  # fmt: skip
    return _pipeline(root)["gates"]


def test_a_trend_from_the_machine_mix_is_named(tmp_path: Path) -> None:
    """372 R12: a pooled move of 20% or more over a mixed window gets a note: each class's own
    move, and, when no class moved that way by as much, that the move comes from the mix, with
    each window's shares; under 20%, or with no last window, no note."""
    # (a) Each class flat, the window shifted toward the small, slower class.
    gates = _mixed(tmp_path / "a", [(LARGE, 50), (LARGE, 50), (LARGE, 50), (SMALL, 100)],
                   [(SMALL, 100), (SMALL, 100), (SMALL, 100), (LARGE, 50)])  # fmt: skip
    [note] = gates["mix"]
    assert note["kind"] == "round" and note["mix"] is True
    assert note["pooled_move"] == 1.0
    assert note["classes"] == {SMALL: 0.0, LARGE: 0.0}
    assert note["shares"] == {"window": {SMALL: 0.75, LARGE: 0.25},
                              "previous": {LARGE: 0.75, SMALL: 0.25}}  # fmt: skip
    # (b) The small class 60% slower, the large flat, the same mix.
    gates = _mixed(tmp_path / "b", [(SMALL, 100), (SMALL, 100), (LARGE, 50)],
                   [(SMALL, 160), (SMALL, 160), (LARGE, 50)])  # fmt: skip
    [note] = gates["mix"]
    assert note["mix"] is False and note["classes"] == {SMALL: 0.6, LARGE: 0.0}
    said = sdlc.retro._mix_text(note, "round")
    assert said == (f"- Round gates: 60% slower than the last window: class {SMALL} 60% slower, "
                    f"class {LARGE} flat."), said  # fmt: skip
    # (c) A 10% move: no note.
    gates = _mixed(tmp_path / "c", [(SMALL, 100), (LARGE, 100)], [(SMALL, 110), (LARGE, 110)])
    assert gates["mix"] == []
    # (d) No last window: no note.
    root = _fresh(tmp_path / "d")
    _gated(root, "001-reopen-drafts", (100.0,), _on(SMALL))
    _gated(root, "002-draft-titles", (50.0,), _on(LARGE, cores=16))
    assert _pipeline(root)["gates"]["mix"] == []
    # (e) No class ran in both windows (the last all closed before the line): the note can't
    # say the mix made the move, and keeps the shares.
    gates = _mixed(tmp_path / "e", [(None, 100), (None, 100)],
                   [(SMALL, 100), (None, 200), (None, 200)])  # fmt: skip
    [note] = gates["mix"]
    assert note["mix"] is None and note["classes"] == {}
    assert note["shares"] == {"window": {SMALL: 0.33, "unknown": 0.67},
                              "previous": {"unknown": 1.0}}  # fmt: skip
    said = sdlc.retro._mix_text(note, "round")
    assert "from the machine mix" not in said, said
    assert "no class ran in both windows, so whether the machine mix made it can't be told" in said
    assert f"attempts this window class {SMALL} 33%, machine unknown 67%" in said, said
    # (f) One class in both windows, 40% slower: no note.
    gates = _mixed(tmp_path / "f", [(SMALL, 100), (SMALL, 100)], [(SMALL, 140), (SMALL, 140)])
    assert gates["mix"] == []
    # (g) A mixed last window and a one-class window now: a note.
    gates = _mixed(tmp_path / "g", [(SMALL, 100), (LARGE, 100)], [(SMALL, 150), (SMALL, 150)])
    [note] = gates["mix"]
    assert note["classes"] == {SMALL: 0.5} and note["mix"] is False


def test_the_speed_text_names_classes_and_the_mix(tmp_path: Path) -> None:
    """372 R13: the Speed pipeline part names each class with its facts and changes and the
    unknown count, a line per group under the gates, the core-seconds beside the seconds, and
    each mix note."""
    _mixed(tmp_path, [(LARGE, 50), (LARGE, 50), (LARGE, 50), (SMALL, 100)],
           [(SMALL, 100), (SMALL, 100), (SMALL, 100), (LARGE, 50)])  # fmt: skip
    root = tmp_path / "repo"
    _gated(root, "009-before-the-line", (70.0,), closed="2026-10-07")
    for name, cls, cores, wait, cpu in (("010-small-rows", SMALL, 8, 10, 400),
                                        ("011-large-rows", LARGE, 16, 30, 200)):  # fmt: skip
        rows = {
            "runs/machine-waits.jsonl": _wait_row(
                "gate", "2026-10-01T10:00:00Z", "2026-10-01T10:01:00Z", wait, 0
            ),
            "runs/machine-use.jsonl": _use_row("gate", "10:00:00", 100, cpu, 6, 6),
        }
        _gated(root, name, (), _on(cls, cores=cores), files=rows, closed="2026-10-07")
    text = sdlc.retro._pipeline_speed_text(_pipeline(root), {})
    assert (
        f"- Machines: class {SMALL} (8 cores, 16 GB, arm64), 4 changes; class {LARGE} "
        "(16 cores, 16 GB, arm64), 2 changes; machine unknown, 1 change." in text
    ), text
    assert f"    - class {SMALL}: 1 waits, median 10s, 85th percentile 10s, over 1." in text, text
    assert f"    - class {LARGE}: 1 waits, median 30s" in text, text
    assert f"    - class {SMALL}: 1 runs, 4 cores used of 6 given; 400 CPU s per run." in text
    assert f"    - class {LARGE}: 1 runs, 2 cores used of 6 given; 200 CPU s per run." in text
    assert "6 slots held; 300 CPU s per run." in text, text
    assert f"  - class {SMALL}: median 100s, 85th percentile 100s, over 3" in text, text
    assert "  - machine unknown: median 70s" in text, text
    assert "core-seconds median 800" in text, text
    assert "- Round gates: 100% slower than the last window, from the machine mix" in text, text


# ---------------------------------------------------------------- stages run by hand (428 R14)


def _by_hand_window(root: Path) -> None:
    """001 ran ship by hand, 002 ran every stage in its skill, 003 has no record; a bug from
    each of 001 and 002 was fixed by 003."""
    _close(root, "001-reopen-drafts", trailers=("Sdlc-ByHand: stages=intent,ship",))
    _close(root, "002-draft-titles", trailers=("Sdlc-ByHand: stages=none",))
    fixes = (
        "Sdlc-Fixes: 2026-10-05-1 severity=high reported=2026-10-05 introduced_by=001",
        "Sdlc-Fixes: 2026-10-06-1 severity=low reported=2026-10-06 introduced_by=002-draft-titles",
    )
    _close(root, "003-keep-one-draft", closed="2026-10-08", trailers=fixes)


def test_escape_rate_is_split_by_whether_the_introducer_ran_a_stage_by_hand(tmp_path) -> None:
    root = _repo(tmp_path)
    _by_hand_window(root)
    window = _retro(root)["bugs"]["rate"]["window"]
    assert window["by_hand"] == {
        "hand": {"escapes": 1, "changes": 1, "rate": 1.0},
        "skill": {"escapes": 1, "changes": 1, "rate": 1.0},
        "unrecorded": {"escapes": 0, "changes": 1, "rate": 0.0},
    }
    assert sum(w["escapes"] for w in window["by_hand"].values()) == window["escapes"]


def test_process_counts_each_stage_run_by_hand(tmp_path) -> None:
    root = _repo(tmp_path)
    _by_hand_window(root)
    assert _retro(root)["process"]["by_hand"] == {
        "stages": {"intent": 1, "design": 0, "ship": 1, "close": 0},
        "recorded": 2,
        "unrecorded": 1,
    }


def test_a_window_with_no_by_hand_record_is_all_unrecorded(tmp_path) -> None:
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    fixes = ("Sdlc-Fixes: 2026-10-05-1 severity=high reported=2026-10-05 introduced_by=001",)
    _close(root, "002-keep-one-draft", closed="2026-10-08", trailers=fixes)
    out = _retro(root)
    assert out["bugs"]["rate"]["window"]["by_hand"] == {
        "hand": {"escapes": 0, "changes": 0, "rate": None},
        "skill": {"escapes": 0, "changes": 0, "rate": None},
        "unrecorded": {"escapes": 1, "changes": 2, "rate": 0.5},
    }
    assert out["process"]["by_hand"]["unrecorded"] == 2
    assert out["process"]["by_hand"]["recorded"] == 0


def test_the_quality_section_shows_stages_run_by_hand(tmp_path) -> None:
    root = _repo(tmp_path)
    _by_hand_window(root)
    report = _report(root)
    assert "Stages run outside their skill" in report
    assert "| hand | 1 | 1 | 1 |" in report
    assert "| unrecorded | 0 | 1 | 0 |" in report
    assert "| ship | 1 |" in report


# ---------------------------------------------------------------- each record read once (429)

MEMO_FINDINGS = """\
# Findings

> What ship's review found.

## F1. [important] [correctness] A draft saved twice keeps two

Evidence: src/drafts.py:3
Class: a write with no check for the row it replaces
Disposition: fixed
"""


def _memo_window(root: Path, n: int) -> None:
    """`n` factory changes, each with the records a run leaves and one bug against it (the first
    citing its F1), and one change built by hand."""
    bugs = []
    for i in range(n):
        name = f"{i + 1:03d}-draft-part{i}"
        _factory(root, name, {
            "decision.md": READY, "findings.md": MEMO_FINDINGS,
            "build/round-1.md": "# Round 1\n\nBuilt.\n",
            "runs/costs.jsonl": _row("b", 1.0, task="build", round=1) + "\n",
            "runs/ejections.jsonl": json.dumps(
                {"at": "2026-10-01T10:00:00Z", "land": 1, "cause": "gate"}) + "\n",
        }, trailers=(*FACTORY, "Sdlc-Runtime: plugin=1.9.0"))  # fmt: skip
        cites = f"F1 of {name[:3]} saw it.\n" if i == 0 else ""
        bugs.append(
            f"## [2026-10-1{i % 9}-{i + 1}] [bug] Bug {i}\n\nWhat happens.\n{cites}\n"
            f"Severity: high\nPaths: src/drafts.py\nIntroduced by: {name}\n\n"
        )
    _close(root, f"{n + 1:03d}-by-hand", trailers=("Sdlc-Mode: manual",))
    (root / ".sdlc" / "work").mkdir(parents=True, exist_ok=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text("# Inbox\n\n" + "".join(bugs), "utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "File the bugs")


def _git_runs(monkeypatch) -> list[tuple[str, ...]]:
    """Every git process started from here on, its argv, as `subprocess.run` is asked for it, and
    after it, for a run given stdin, one more item, `<stdin>` and that input (672 R11), so a
    stdin-fed read repeats only when its argv and its input both do."""
    ran: list[tuple[str, ...]] = []
    real = subprocess.run

    def run(argv, *args, **kwargs):
        if argv and argv[0] == "git":
            given = kwargs.get("input")
            if isinstance(given, bytes):
                given = given.decode("utf-8", "replace")
            ran.append((*argv, *(() if given is None else (f"<stdin>{given}",))))
        return real(argv, *args, **kwargs)

    monkeypatch.setattr(subprocess, "run", run)
    return ran


def test_a_read_outside_retro_is_never_kept(tmp_path: Path, monkeypatch) -> None:
    """429 R11: with no memo open every read runs; inside one a read of objects runs once, and a
    command that isn't a read empties it first."""
    root = _repo(tmp_path)
    ran = _git_runs(monkeypatch)
    sdlc._git(root, "rev-parse", "HEAD")
    sdlc._git(root, "rev-parse", "HEAD")
    assert len(ran) == 2 and sdlc._GIT_MEMO is None
    with sdlc.git_memo():
        sdlc._git(root, "rev-parse", "HEAD")
        sdlc._git(root, "rev-parse", "HEAD")
        assert len(ran) == 3
        sdlc._git(root, "tag", "kept-nothing")
        sdlc._git(root, "rev-parse", "HEAD")
        assert len(ran) == 5, "a write empties the memo"
        with sdlc.git_memo():
            sdlc._git(root, "rev-parse", "HEAD")
        assert len(ran) == 5, "opened again inside itself, it is the same memo"
    assert sdlc._GIT_MEMO is None
    sdlc._git(root, "rev-parse", "HEAD")
    assert len(ran) == 6


BLOBS = {
    "crlf.md": b"one\r\ntwo\r\n",
    "cr.md": b"one\rtwo\r",
    "empty.md": b"",
    "blank.md": b"  \n\t\r\n",
    "big.md": b"x" * 70_000 + b"\r\nend\n",
    "header.md": b"0123456789012345678901234567890123456789 blob 5\nhello\n missing\n",
    "dir/inner.md": b"inside\n",
}


def _blob_git(root: Path, *args: str) -> str:
    """git in `root`, its output read as UTF-8 on every platform."""
    out = subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t",
         "-c", "core.autocrlf=false", *args],
        capture_output=True, encoding="utf-8", check=True,
    )  # fmt: skip
    return out.stdout.strip()


def _blob_repo(tmp_path: Path) -> tuple[Path, str]:
    """A repo whose one commit holds each of `BLOBS`, byte for byte; it and its sha."""
    root = tmp_path / "blobs"
    root.mkdir()
    _blob_git(root, "init", "-q")
    for rel, data in BLOBS.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_bytes(data)
    _blob_git(root, "add", "-A")
    _blob_git(root, "commit", "-q", "-m", "blobs")
    return root, _blob_git(root, "rev-parse", "HEAD")


@pytest.mark.portable
def test_the_batch_reader_reads_as_show_does(tmp_path: Path) -> None:
    """672 R5: `_blobs()` gives each spec the text `_git(root, "show", spec)` gives: line endings
    read as text mode reads them, stripped, a tree listed, None for what isn't there; and raises
    on a blob that isn't UTF-8, as `_git()` does."""
    root, sha = _blob_repo(tmp_path)
    specs = [f"{sha}:{rel}" for rel in BLOBS]
    specs += [f"{sha}:dir", f"{sha}:no-such.md", f"{'0' * 40}:crlf.md", "HEAD:crlf.md"]
    got = sdlc._blobs(root, specs)
    assert list(got) == specs
    for spec in specs:
        assert got[spec] == sdlc._git(root, "show", spec), spec
    assert got[f"{sha}:crlf.md"] == "one\ntwo" and got[f"{sha}:no-such.md"] is None
    assert got[f"{sha}:empty.md"] == "" and got[f"{sha}:dir"].endswith("inner.md")
    assert sdlc._blobs(root, []) == {}
    (root / "latin.md").write_bytes("caf\xe9\n".encode("latin-1"))
    _blob_git(root, "add", "-A")
    _blob_git(root, "commit", "-q", "-m", "latin")
    with pytest.raises(UnicodeDecodeError):
        sdlc._git(root, "show", "HEAD:latin.md")
    with pytest.raises(UnicodeDecodeError):
        sdlc._blobs(root, ["HEAD:latin.md"])


def test_the_batch_reader_keeps_its_answers_in_the_memo(tmp_path: Path, monkeypatch) -> None:
    """672 R6: inside a memo a spec is asked of git once, and only the specs not kept yet are
    asked; outside one every call runs; a write empties what it kept."""
    root, sha = _blob_repo(tmp_path)
    specs = [f"{sha}:crlf.md", f"{sha}:cr.md"]
    ran = _git_runs(monkeypatch)
    sdlc._blobs(root, specs)
    sdlc._blobs(root, specs)
    assert len(ran) == 2 and sdlc._GIT_MEMO is None
    with sdlc.git_memo():
        sdlc._blobs(root, specs)
        sdlc._blobs(root, specs)
        assert len(ran) == 3, ran
        sdlc._blobs(root, [*specs, f"{sha}:empty.md"])
        assert len(ran) == 4 and ran[-1][-1] == f"<stdin>{sha}:empty.md\n", "only the new one"
        sdlc._git(root, "tag", "kept-nothing")
        sdlc._blobs(root, specs)
        assert len(ran) == 6, "a write empties the memo"
    assert [a[3:5] for a in ran if "cat-file" in a] == [("cat-file", "--batch")] * 5
    assert sdlc._git_class(("cat-file", "--batch")) == "keep"


@pytest.mark.parametrize("entry", ["retro", "retro_report", "retro_insights"])
def test_the_memo_is_closed_after_retro_returns_or_raises(
    tmp_path: Path, monkeypatch, entry: str
) -> None:
    """429 R11: each of retro's entries reads under the memo and leaves none open, whether it
    returns or raises."""
    root = _repo(tmp_path)
    _close(root, "001-keep-one-draft")
    seen: list[bool] = []
    real = sdlc.retro.bugs_retro

    def spy(*args, **kwargs):
        seen.append(sdlc._GIT_MEMO is not None)
        return real(*args, **kwargs)

    monkeypatch.setattr(sdlc.retro, "bugs_retro", spy)
    call = getattr(sdlc.retro, entry)
    call(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    assert seen == [True] and sdlc._GIT_MEMO is None

    def boom(*args, **kwargs):
        raise RuntimeError("boom")

    monkeypatch.setattr(sdlc.retro, "bugs_retro", boom)
    with pytest.raises(RuntimeError):
        call(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    assert sdlc._GIT_MEMO is None


def test_evidence_runs_with_no_memo_open(tmp_path: Path, monkeypatch) -> None:
    """429 R12: a host command runs with the memo suspended, and finds it open again after."""
    root = _repo(tmp_path)
    _close(root, "001-keep-one-draft")
    cfg = sdlc.load_config(root)[0]
    cfg["retro"]["indicators"] = ["echo one", "echo two"]
    states: list[object] = []
    real = subprocess.run

    def run(argv, *args, **kwargs):
        if argv and argv[-1] in cfg["retro"]["indicators"]:
            states.append(sdlc._GIT_MEMO)
        elif argv and argv[0] == "git" and states:
            states.append("git" if sdlc._GIT_MEMO is not None else "git without")
        return real(argv, *args, **kwargs)

    monkeypatch.setattr(subprocess, "run", run)
    sdlc.retro.retro(root, cfg, date(2026, 10, 24))
    commands = [s for s in states if not isinstance(s, str)]
    assert len(commands) >= 2, "each evidence command ran"
    assert all(s is None for s in commands), "no memo while a host command runs"
    assert "git without" not in states, "and none lost by the git reads after one"
    with sdlc.git_memo():
        sdlc._git(root, "rev-parse", "HEAD")
        outer = sdlc._GIT_MEMO
        with sdlc.git_memo_off():
            assert sdlc._GIT_MEMO is None
        assert sdlc._GIT_MEMO is outer and outer == {}, "put back, emptied"


def _memo_at_writes(root: Path, monkeypatch, outer: bool) -> tuple[list[tuple[str, bool]], bool]:
    """`cmd_retro_commit` run on `root`, inside an outer `git_memo()` when `outer`: whether the
    memo was held at each `git add` and `git commit` it ran, in order, and whether any of its git
    reads ran with the memo open."""
    writes: list[tuple[str, bool]] = []
    reads: list[bool] = []
    real_run, real_git = subprocess.run, sdlc._git

    def run(args, *a, **k):
        mine = isinstance(args, list) and args[:3] == ["git", "-C", str(root)]
        if mine and len(args) > 3 and args[3] in ("add", "commit"):
            writes.append((args[3], sdlc._GIT_MEMO is not None))
        return real_run(args, *a, **k)

    def git(*a, **k):
        reads.append(sdlc._GIT_MEMO is not None)
        return real_git(*a, **k)

    with monkeypatch.context() as patched:
        patched.setattr(subprocess, "run", run)
        patched.setattr(sdlc, "_git", git)
        if outer:
            with sdlc.git_memo():
                code = sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24))
        else:
            code = sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24))
    assert code == 0
    return writes, any(reads)


def test_retro_commit_never_holds_the_memo_across_its_writes(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """429 R12, as narrowed by 502 R17: retro-commit writes, so the memo is never open across its
    writes (the report, `git add`, `git commit` and what is read after them), though the report it
    builds reads history through the memo (429 R11). The control, the same run inside a memo held
    from outside, shows the recorder sees a memo held at the commit."""
    (tmp_path / "plain").mkdir()
    (tmp_path / "control").mkdir()
    root = _repo(tmp_path / "plain")
    _direction(root)
    writes, memo_read = _memo_at_writes(root, monkeypatch, outer=False)
    assert writes == [("add", False), ("commit", False)], writes
    assert memo_read, "the report was built with the memo open"
    control = _repo(tmp_path / "control")
    _direction(control)
    writes, _ = _memo_at_writes(control, monkeypatch, outer=True)
    assert writes == [("add", True), ("commit", True)], "the control: a held memo is seen"
    capsys.readouterr()


def test_the_memo_changes_no_figure(tmp_path: Path, monkeypatch) -> None:
    """429 R13: the same window read with the memo and with a memo that opens nothing gives an
    equal dict and the same report, byte for byte."""
    import contextlib

    root = _repo(tmp_path)
    _memo_window(root, 3)
    cfg = sdlc.load_config(root)[0]
    with_memo = (_retro(root), sdlc.retro.retro_report(root, cfg, date(2026, 10, 24)))
    monkeypatch.setattr(sdlc, "git_memo", contextlib.nullcontext)
    without = (_retro(root), sdlc.retro.retro_report(root, cfg, date(2026, 10, 24)))
    assert with_memo[0]["bugs"]["escapes"][0]["named"] == 1, "the fixture reaches the escapes"
    assert with_memo[0] == without[0]
    assert with_memo[1] == without[1]


def _window_with(root: Path, shape: str) -> None:
    """`_memo_window` with one more shape on it: a dropped change, a Tier 2 spec written by hand,
    or a previous retrospective's window before it."""
    if shape == "previous":
        _close(root, "001-before", closed="2026-09-20")
        _record(root, "2026-09-25")
    _memo_window(root, 2)
    if shape == "dropped":
        _drop(
            root, "010-not-needed", texts={".sdlc/work/010-not-needed/findings.md": MEMO_FINDINGS}
        )
    if shape == "hand-spec":
        text = INTENT.format(id="011", slug="hand-spec", tier=2, impact="patch",
                             created="2026-10-01", title="hand spec")  # fmt: skip
        _close(root, "011-hand-spec", tier=2, intent=text,
               texts={".sdlc/work/011-hand-spec/spec.md": SPEC_DRAFT})  # fmt: skip


@pytest.mark.parametrize("shape", ["memo", "dropped", "hand-spec", "previous"])
def test_the_batch_reader_changes_no_figure(tmp_path: Path, monkeypatch, shape: str) -> None:
    """672 R10: the same window read with the batch reader and with each spec read alone by
    `_git(root, "show", spec)` gives an equal dict and the same report, byte for byte."""
    root = _repo(tmp_path)
    _window_with(root, shape)
    cfg = sdlc.load_config(root)[0]
    batched = (_retro(root), sdlc.retro.retro_report(root, cfg, date(2026, 10, 24)))
    alone = lambda home, specs: {s: sdlc._git(home, "show", s) for s in specs}  # noqa: E731
    monkeypatch.setattr(sdlc, "_blobs", alone)
    shown = (_retro(root), sdlc.retro.retro_report(root, cfg, date(2026, 10, 24)))
    assert batched[0] == shown[0]
    assert batched[1] == shown[1]
    assert batched[0]["bugs"]["escapes"][0]["named"] == 1, "the fixture reaches the escapes"


def _batches(ran: list[tuple[str, ...]]) -> list[list[str]]:
    """The specs each `cat-file --batch` in `ran` was given."""
    return [a[-1].removeprefix("<stdin>").splitlines() for a in ran if a[3:5] == ("cat-file",
            "--batch")]  # fmt: skip


def test_a_change_s_records_are_read_in_one_batch(tmp_path: Path, monkeypatch) -> None:
    """672 R7: over `_memo_window`, no fixed record path is read by its own `git show`; each
    change's fixed records at its commit are asked in at most one `cat-file --batch`, and no
    record is asked twice. A path no fixed name gives (a round's report, a listing found) is
    asked alone."""
    root = _repo(tmp_path)
    _memo_window(root, 3)
    ran = _git_runs(monkeypatch)
    _retro(root)
    fixed = sdlc.retro._record_paths()
    folder = re.compile(r"^([0-9a-f]{7,64}):\.sdlc/work/([^/]+)/(.+)$")
    shown = [m for a in ran if a[3:4] == ("show",) and (m := folder.match(a[-1]))]
    assert not [m.group(0) for m in shown if m.group(3) in fixed]
    per: Counter = Counter()
    asked: Counter = Counter()
    for specs in _batches(ran):
        found = [m for s in specs if (m := folder.match(s))]
        asked.update(m.group(0) for m in found)
        per.update({m.groups()[:2] for m in found if m.group(3) in fixed})
    assert per and max(per.values()) == 1, per
    assert {name for _, name in per} >= {"001-draft-part0", "002-draft-part1", "003-draft-part2"}
    assert max(asked.values()) == 1, [s for s, n in asked.items() if n > 1]


def test_every_path_a_record_reader_shows_is_in_the_batch() -> None:
    """672 R8: each path constant `run_records.py` passes to `show()` is one `_records_at()`
    reads in its batch, so none goes back to a process of its own; but the never-ran record,
    which no code outside `run_records.py` may name (490 R4) and nothing writes since 642."""
    import ast

    tree = ast.parse((ROOT / "scripts" / "run_records.py").read_text(encoding="utf-8"))
    named = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "show" and node.args:
            arg = node.args[0]
            if isinstance(arg, ast.Call) and isinstance(arg.func, ast.Attribute):
                arg = arg.func.value  # `NAME.as_posix()`
            if isinstance(arg, ast.Name) and arg.id.isupper():
                named.add(arg.id)
    assert len(named) >= 10, named
    assert named - set(sdlc.retro.RECORD_NAMES) == {"NEVER_RAN"}
    paths = sdlc.retro._record_paths()
    assert sdlc.FINDINGS in paths and len(paths) == len(set(paths))


def test_the_rules_are_read_in_one_batch(tmp_path: Path, monkeypatch) -> None:
    """672 R9: `_rules()` reads every kind's paths at the base branch and at the start in one
    `cat-file --batch`, and runs no `git show`."""
    root = _repo(tmp_path)
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "REVIEW.md").write_text("# Review\n\n## Checks\n\n- **One.** a.\n", "utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "review")
    start = _git(root, "rev-parse", "HEAD")
    cfg = sdlc.load_config(root)[0]
    ran = _git_runs(monkeypatch)
    rows = sdlc.retro._rules(root, cfg, start)
    assert [a for a in ran if a[3:4] == ("show",)] == []
    assert len(_batches(ran)) == 1, ran
    assert rows[0]["kind"] == "review_bullets" and rows[0]["at_end"] == rows[0]["at_start"] == 1


def test_the_recorder_sees_a_repeated_batch_with_the_memo_off(tmp_path: Path, monkeypatch) -> None:
    """672 R11: the control for `test_a_retrospective_repeats_no_kept_read`: with no memo, the
    recorder counts a retrospective's identical batches as repeats, argv and input both, and two
    batches of other specs as two reads."""
    root = _repo(tmp_path)
    _memo_window(root, 3)
    monkeypatch.setattr(sdlc, "git_memo", contextlib.nullcontext)
    ran = _git_runs(monkeypatch)
    _retro(root)
    batches = Counter(argv[2:] for argv in ran if argv[3:5] == ("cat-file", "--batch"))
    assert max(batches.values()) > 1, "a batch the memo would keep ran again"
    assert len(batches) > 1, "batches of other specs are told apart"


# The git processes each further factory change may add to one `retro()`: 16, as 672 measured it
# on these windows once a change's records are one batch and the walk reads no body alone (R12),
# down from 429's 42 (R10, R14). Never raised.
GIT_PER_CHANGE = 16


def test_git_reads_grow_by_at_most_the_bound_per_change(tmp_path: Path, monkeypatch) -> None:
    """429 R14: each factory change adds no more than `GIT_PER_CHANGE` git processes to one
    `retro()`, counted on windows of two and five."""
    counts = []
    for n in (2, 5):
        (tmp_path / str(n)).mkdir()
        root = _repo(tmp_path / str(n))
        _memo_window(root, n)
        with monkeypatch.context() as m:
            ran = _git_runs(m)
            _retro(root)
        counts.append(len(ran))
    assert (counts[1] - counts[0]) / 3 <= GIT_PER_CHANGE, counts


def test_a_retrospective_repeats_no_kept_read(tmp_path: Path, monkeypatch) -> None:
    """438: over a window with a release, `retro()` asks git each read the memo keeps once: no
    read of refs between them (`-c k=v log`, `tag --contains`, `for-each-ref`, `grep <rev>`)
    empties it, and `_lookback()` takes the window's own rows."""
    root = _repo(tmp_path)
    _memo_window(root, 3)
    _git(root, "tag", "v1.0.0", "HEAD~1")
    ran = _git_runs(monkeypatch)
    _retro(root)
    kept = [argv[2:] for argv in ran if sdlc._git_class(argv[3:]) == "keep"]
    repeats = sorted(argv[1:] for argv, n in Counter(kept).items() if n > 1)
    assert repeats == []
    writes = sorted({argv[3] for argv in ran if sdlc._git_class(argv[3:]) == "write"})
    assert writes == [], "no read between them is classed as a write"


def test_lookback_reads_only_the_changes_the_window_did_not_size(
    tmp_path: Path, monkeypatch
) -> None:
    """438: `_lookback()` takes a change's rows from the window's own reading, and reads
    `_change_rows()` only for a change the window didn't size; `retro()` gives it the window's."""
    root = _repo(tmp_path)
    _memo_window(root, 3)
    read: list[str] = []
    real = sdlc.retro._change_rows

    def spy(home, rec):
        read.append(rec["name"])
        return real(home, rec)

    monkeypatch.setattr(sdlc.retro, "_change_rows", spy)
    given = {"001-draft-part0": [("src/given.py", 1, 0)]}
    _, rows, _ = sdlc.retro._lookback(root, "main", given)
    assert dict(rows)["001-draft-part0"] == [("src/given.py", 1, 0)]
    assert "001-draft-part0" not in read and "002-draft-part1" in read
    read.clear()
    _retro(root)
    assert sorted(read) == sorted(set(read)), "each change sized once"


# ---------------------------------------------------------------- what a change could remove (430)


def _subtraction(root: Path) -> dict:
    return _retro(root)["simplicity"]["subtraction"]


def _patches(root: Path, days: tuple[str, ...], files: tuple[str, ...]) -> list[str]:
    """One closed change a day in `days`, each touching `files`; their names."""
    names = [f"{i:03d}-patch-{i}" for i in range(1, len(days) + 1)]
    for name, day in zip(names, days, strict=True):
        _close(root, name, closed=day, files=files)
    return names


def test_a_file_three_changes_patch_within_a_week_is_a_repeat(tmp_path: Path) -> None:
    """430 R6: one path three closed changes touched within 7 days is a repeat, with the run's
    changes and its span."""
    root = _repo(tmp_path)
    names = _patches(root, ("2026-10-02", "2026-10-04", "2026-10-06"), ("src/drafts.py",))
    before = _state(root)
    repeats = _subtraction(root)["repeats"]
    assert _state(root) == before, "read-only"
    assert repeats["rows"] == [{"path": "src/drafts.py", "changes": names, "days": 4}]
    assert (repeats["count"], repeats["n"]) == (1, 3)


def test_under_three_changes_the_repeats_are_not_counted(tmp_path: Path) -> None:
    """430 R6: under `REPEAT_LEAST` changes, `count` is null with its reason, never 0."""
    root = _repo(tmp_path)
    _patches(root, ("2026-10-02", "2026-10-04"), ("src/drafts.py",))
    repeats = _subtraction(root)["repeats"]
    assert (repeats["count"], repeats["n"], repeats["rows"]) == (None, 2, [])
    assert repeats["missing_because"]


def test_three_patches_a_month_apart_are_no_repeat(tmp_path: Path) -> None:
    """430 R6: the same three patches spread over two months are no run."""
    root = _repo(tmp_path)
    _patches(root, ("2026-08-02", "2026-09-02", "2026-10-02"), ("src/drafts.py",))
    repeats = _subtraction(root)["repeats"]
    assert (repeats["count"], repeats["rows"]) == (0, [])


def test_a_file_most_changes_touch_is_never_a_repeat(tmp_path: Path) -> None:
    """430 R6: with 6 or more changes, a path more than a third of them touch is a hotspot's,
    never a repeat; a path a third or fewer touch still is."""
    root = _repo(tmp_path)
    names = [f"{i:03d}-patch-{i}" for i in range(1, 10)]
    for i, name in enumerate(names):
        drafts = ("src/drafts.py",) if i < 3 else ()
        _close(root, name, closed=f"2026-10-0{i + 1}", files=("src/core.py", *drafts))
    rows = _subtraction(root)["repeats"]["rows"]
    assert [r["path"] for r in rows] == ["src/drafts.py"], rows
    assert rows[0]["changes"] == names[:3]


def test_a_test_or_a_record_is_never_a_repeat(tmp_path: Path) -> None:
    """430 R6: tests, the register, setup's record and the change folders are left out."""
    root = _repo(tmp_path)
    files = ("tests/test_drafts.py", ".sdlc/setup.json", INBOX_PATH, "src/drafts.py")
    _patches(root, ("2026-10-02", "2026-10-03", "2026-10-04"), files)
    rows = _subtraction(root)["repeats"]["rows"]
    assert [r["path"] for r in rows] == ["src/drafts.py"], rows


def test_a_reworks_chain_of_two_links_is_a_repeat(tmp_path: Path) -> None:
    """430 R7: C reworks B, which reworks A, is one chain, oldest first; a single link isn't."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", closed="2026-10-02", files=("a.txt",))
    _close(root, "002-keep-one-draft", closed="2026-10-09", files=("b.txt",), reworks="[001]")
    _close(root, "003-draft-titles", closed="2026-10-12", files=("c.txt",), reworks="[002]")
    _close(root, "004-draft-sync", closed="2026-10-13", files=("d.txt",))
    _close(root, "005-draft-names", closed="2026-10-14", files=("e.txt",), reworks="[004]")
    chains = _subtraction(root)["chains"]
    assert chains["rows"] == [["001-reopen-drafts", "002-keep-one-draft", "003-draft-titles"]]
    assert (chains["count"], chains["n"]) == (1, 5)


def test_a_rework_question_is_never_a_chain(tmp_path: Path) -> None:
    """430 R7: blame's questions, lines a later change replaced, are never a link of a chain."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", files=("src/drafts.py",))
    _close(root, "002-keep-one-draft", closed="2026-10-04", rewrite=("src/drafts.py",))
    _close(root, "003-draft-titles", closed="2026-10-05", rewrite=("src/drafts.py",))
    out = _retro(root)
    assert out["rework_questions"], "the fixture raises questions"
    assert out["simplicity"]["subtraction"]["chains"]["rows"] == []


REVIEW_AT_START = "# Review\n\n## Passes\n\n- **Names**: read them.\n\n- **Old**: gone soon.\n"
REVIEW_AT_END = "# Review\n\n## Passes\n\n- **Names**: read them.\n\n- **Errors**: say why.\n"


def _rules(out: dict) -> dict[str, dict]:
    return {r["kind"]: r for r in out["simplicity"]["subtraction"]["rules"]}


def test_rules_at_each_end_name_what_was_added_and_removed(tmp_path: Path) -> None:
    """430 R8: the review doc's bullets at the last retrospective and at the tip, and the lead of
    each bullet added and removed; the template override's prompts the same way."""
    root = _repo(tmp_path)
    _hand(root, "review", {".sdlc/REVIEW.md": REVIEW_AT_START})
    _record(root)
    _hand(root, "tidy the review", {
        ".sdlc/REVIEW.md": REVIEW_AT_END,
        ".sdlc/templates/intent.md": "# NNN — TITLE\n\n## Problem\n\n<What's wrong.>\n",
    })  # fmt: skip
    before = _state(root)
    rules = _rules(_retro(root))
    assert _state(root) == before, "read-only: git reads alone"
    review = rules["review_bullets"]
    assert (review["at_start"], review["at_end"]) == (2, 2)
    assert (review["added"], review["removed"]) == (["Errors"], ["Old"])
    fields = rules["required_fields"]
    assert (fields["at_start"], fields["at_end"], fields["removed"]) == (0, 1, [])
    assert fields["added"] == [".sdlc/templates/intent.md: ## Problem"]
    assert ".sdlc/templates/intent.md" in fields["missing_at"]["start"]
    assert set(rules) == {"review_bullets", "host_rules", "required_fields"}


def test_a_host_counts_its_own_rules_never_the_plugins(tmp_path: Path, monkeypatch) -> None:
    """430 R8: the guides and `templates/` are counted only in the plugin's own repo."""
    root = _repo(tmp_path)
    _record(root)
    _hand(root, "the plugin's own files", {
        "guide/review.md": "# Review\n\n## Passes\n\n- **Guide**: one.\n",
        "guide/process.md": "# Process\n\n## Stages\n\n- **Plan**: one.\n",
        "templates/spec.md": "# NNN — TITLE\n\n## Requirements\n\n<Number them.>\n",
    })  # fmt: skip
    rules = _rules(_retro(root))
    assert [rules[k]["at_end"] for k in rules] == [0, 0, 0], rules
    monkeypatch.setattr(sdlc, "_own_repo", lambda home: True)
    rules = _rules(_retro(root))
    assert {k: rules[k]["at_end"] for k in rules} == {
        "review_bullets": 1, "host_rules": 1, "required_fields": 1,
    }  # fmt: skip
    assert rules["review_bullets"]["added"] == ["Guide"]


def test_with_no_start_the_rules_are_counted_at_the_tip_alone(tmp_path: Path) -> None:
    """430 R8: with no retrospective and no adoption commit, `at_start` is null with its reason,
    and nothing is called added."""
    root = _repo(tmp_path)
    _hand(root, "review", {".sdlc/REVIEW.md": REVIEW_AT_END})
    review = _rules(_retro(root))["review_bullets"]
    assert (review["at_start"], review["at_end"]) == (None, 2)
    assert review["missing_because"]
    assert (review["added"], review["removed"]) == ([], [])


def test_the_rules_behind_stops_are_unmeasured(tmp_path: Path) -> None:
    """430 R9: no record says which rule caused a stop, or which `start` refusal fired."""
    signals = {u["signal"] for u in _retro(_repo(tmp_path))["unmeasured"]}
    assert "the rule behind each stop" in signals
    assert "`start`'s refusals" in signals


def _repeat_window(root: Path) -> None:
    _patches(root, ("2026-10-02", "2026-10-04", "2026-10-06"), ("src/drafts.py",))


def test_the_simplicity_question_is_given_the_subtraction_figures(tmp_path: Path) -> None:
    """430 R10: the Simplicity pillar's insight bundle carries `simplicity.subtraction`."""
    root = _repo(tmp_path)
    _repeat_window(root)
    out = sdlc.retro._lean_out(_retro(root), metrics=False)
    question = {"pillar": "Simplicity", "title": "What could go?"}
    data = sdlc.retro.insight_bundles(out, [question], own=False)[0]["data"]
    assert data["simplicity"]["subtraction"] == out["simplicity"]["subtraction"]
    assert data["simplicity"]["subtraction"]["repeats"]["count"] == 1


def test_the_report_shows_the_subtraction_figures(tmp_path: Path) -> None:
    """430 R10: the report's Simplicity shows the repeats, the chains and the rules table, each
    count beside its `n`."""
    root = _repo(tmp_path)
    _repeat_window(root)
    simplicity = _part(_report(root), "Simplicity")
    assert "Repeat patches, a path 3 or more changes touched within 7 days: 1 of 3." in simplicity
    assert "- `src/drafts.py`: 001-patch-1, 002-patch-2, 003-patch-3, over 4 days" in simplicity
    assert "Rework chains of two links or more: 0 of 3." in simplicity
    assert "| Rules | At start | At end | Added | Removed |" in simplicity


# ---------------------------------------------------------------- what Claude Code offers (431)


def _snap(root: Path, day: str, *, claude: str = "2.1.300", cli=("mcp", "plugin"),
          flags=("--print",), session: dict | None = None, plugins=None, raw: str | None = None,
          ) -> None:  # fmt: skip
    """A harness snapshot for `day` under `.sdlc/reports/`, as `sdlc.py harness` writes one."""
    reports = root / ".sdlc" / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    (reports / ".gitignore").write_text("*\n", encoding="utf-8", newline="\n")
    record = {
        "schema": 1, "taken": day, "claude": claude,
        "cli": None if cli is None else list(cli), "flags": None if flags is None else list(flags),
        "plugins": plugins or [], "session": session, "why": {},
    }  # fmt: skip
    text = raw if raw is not None else json.dumps(record)
    (reports / f"harness-{day}.json").write_text(text, encoding="utf-8", newline="\n")


def _session(tools=("Bash",), commands=("code-review",), agents=("Explore",), day="x") -> dict:
    return {"probed": day, "tools": None if tools is None else list(tools),
            "commands": None if commands is None else list(commands),
            "agents": None if agents is None else list(agents)}  # fmt: skip


FEATURES_DOC = """\
# Features

- **`/sdlc:ship`**: ships. Overlaps: `command:code-review` (unevaluated), `command:ship` (unevaluated). Specified: `skills/ship/SKILL.md`. Depends on: nothing.
- **`worktree`**: a checkout. Overlaps: `flag:--worktree` (wrap). Specified: `guide/process.md`. Depends on: nothing.
- **`factory`**: builds. Overlaps: `tool:Workflow` (keep). Specified: `README.md`. Depends on: nothing.
- **`board`**: shows. Specified: `README.md`. Depends on: nothing.
"""  # noqa: E501


def _own_plugin(tmp_path: Path, register: str = "") -> Path:
    """The plugin's own repo: its manifest and script, the feature map above, a register."""
    root = _repo(tmp_path)
    (root / ".claude-plugin").mkdir()
    (root / ".claude-plugin" / "plugin.json").write_text('{"name": "sdlc"}', encoding="utf-8")
    (root / "scripts").mkdir()
    (root / "scripts" / "sdlc.py").write_text("# the script\n", encoding="utf-8")
    (root / "docs").mkdir()
    (root / "docs" / "FEATURES.md").write_text(FEATURES_DOC, encoding="utf-8")
    if register:
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / ".sdlc" / "work" / "inbox.md").write_text(register, encoding="utf-8")
    assert sdlc._own_repo(root)
    return root


def _harness(root: Path) -> dict:
    figures, _ = sdlc.retro.harness_figures(root)
    return figures


def test_retro_diffs_the_two_newest_snapshots(tmp_path: Path) -> None:
    """R9: the newest against the one before it for `cli` and `flags`; the session kinds between
    the two newest snapshots that have a session; the version's move."""
    root = _repo(tmp_path)
    _snap(root, "2026-11-01", claude="2.1.100", cli=("old",),
          session=_session(tools=("Bash", "Gone"), commands=("simplify",)))  # fmt: skip
    _snap(
        root,
        "2026-11-20",
        claude="2.1.300",
        cli=("mcp", "old"),
        session=_session(tools=("Bash", "Workflow"), commands=("simplify", "code-review")),
    )
    _snap(root, "2026-12-01", claude="2.1.351", cli=("mcp", "plugin"), flags=("--print", "--bg"))
    h = _retro(root)["harness"]
    assert (h["state"], h["newest"], h["before"]) == ("read", "2026-12-01", "2026-11-20")
    assert h["claude"] == {"from": "2.1.300", "to": "2.1.351"}
    assert h["appeared"]["cli"] == ["plugin"] and h["disappeared"]["cli"] == ["old"]
    assert h["appeared"]["flags"] == ["--bg"] and h["disappeared"]["flags"] == []
    assert h["probed"] == {"newest": "2026-11-20", "before": "2026-11-01"}
    assert h["appeared"]["tools"] == ["Workflow"] and h["disappeared"]["tools"] == ["Gone"]
    assert h["appeared"]["commands"] == ["code-review"]
    assert h["unmeasured"] == []
    assert h["overlaps"] == {"state": "unmeasured", "why": sdlc.retro.OWN_ONLY_WHY}


def test_no_snapshot_is_unmeasured(tmp_path: Path) -> None:
    """R9: no snapshot, `unmeasured` with its why."""
    h = _retro(_repo(tmp_path))["harness"]
    assert h == {"state": "unmeasured", "why": sdlc.retro.NO_SNAPSHOT_WHY}


def test_a_kind_missing_on_one_side_is_unmeasured_not_appeared(tmp_path: Path) -> None:
    """R9: a kind null on either side is unmeasured, never all appeared or all gone; with one
    snapshot, nothing appeared; with no session anywhere, the session kinds are unmeasured."""
    root = _repo(tmp_path)
    _snap(root, "2026-11-01", cli=None, session=_session(agents=None))
    _snap(root, "2026-12-01", cli=("mcp",), session=_session())
    h = _harness(root)
    assert set(h["unmeasured"]) == {"cli", "agents"}
    assert "cli" not in h["appeared"] and "agents" not in h["disappeared"]
    (tmp_path / "one").mkdir()
    other = _repo(tmp_path / "one")
    _snap(other, "2026-12-01")
    h = _harness(other)
    assert h["before"] is None and h["appeared"] == {"cli": [], "flags": []}
    assert h["unmeasured"] == ["tools", "commands", "agents"]


def test_an_unreadable_snapshot_is_a_problem(tmp_path: Path) -> None:
    """R9: a file that won't parse is skipped, with a problem in `retro`'s `problems`."""
    root = _repo(tmp_path)
    _snap(root, "2026-11-01", cli=("old",))
    _snap(root, "2026-12-01", raw="{not json")
    out = _retro(root)
    assert out["harness"]["newest"] == "2026-11-01"
    assert [p for p in out["problems"] if "harness-2026-12-01.json" in p], out["problems"]
    (tmp_path / "bad").mkdir()
    bad = _repo(tmp_path / "bad")
    _snap(bad, "2026-12-01", raw='{"schema": 9}')
    figures, problems = sdlc.retro.harness_figures(bad)
    assert figures["state"] == "unmeasured" and len(problems) == 1


def test_the_retro_reads_snapshots_and_runs_no_claude(tmp_path: Path, monkeypatch) -> None:
    """R10: the `harness` part reads files alone; a `claude` on `PATH` that records each call is
    never called."""
    root = _own_plugin(tmp_path)
    _snap(root, "2026-12-01", session=_session())
    bin_dir, log = tmp_path / "bin", tmp_path / "claude.log"
    bin_dir.mkdir()
    fake = bin_dir / "claude"
    fake.write_text(f"#!/bin/sh\necho called >> '{log}'\n", encoding="utf-8")
    fake.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    real = subprocess.run

    def no_claude(args, *a, **kw):
        assert Path(str(args[0])).name != "claude", args
        return real(args, *a, **kw)

    monkeypatch.setattr(subprocess, "run", no_claude)
    assert _harness(root)["state"] == "read"
    assert _retro(root)["harness"]["state"] == "read"
    assert not log.exists()


def test_the_report_names_built_ins_and_no_plugin(tmp_path: Path) -> None:
    """R11: one *What Claude Code offers* line right after *What changed underneath*: the version
    move, what appeared or went by kind, the unmeasured kinds, and never a plugin's name."""
    root = _underneath_repo(tmp_path)
    plugin = [{"name": "zebra-notes", "marketplace": "zebra-market", "version": "1.0.0",
               "enabled": True}]  # fmt: skip
    _snap(root, "2026-11-01", claude="2.1.300", plugins=plugin,
          session=_session(agents=None, tools=("Bash", "Gone")))  # fmt: skip
    _snap(root, "2026-12-01", claude="2.1.351", cli=("mcp", "plugin", "ultrareview"),
          plugins=plugin, session=_session())  # fmt: skip
    text = _report(root)
    window = _window_section(text)
    lines = window.splitlines()
    [at] = [i for i, ln in enumerate(lines) if "What Claude Code offers" in ln]
    assert "What changed underneath" in lines[at - 1]
    line = lines[at]
    assert "2.1.300 to 2.1.351" in line and "ultrareview" in line, line
    assert "tools: gone Gone" in line and "unmeasured: agents" in line, line
    assert "zebra" not in text
    (tmp_path / "bare").mkdir()
    bare = _underneath_repo(tmp_path / "bare")
    [line] = [ln for ln in _report(bare).splitlines() if "What Claude Code offers" in ln]
    assert "not measured" in line and "sdlc.py harness" in line


def test_an_overlap_present_proposes_one_evaluate_seed(tmp_path: Path) -> None:
    """R13: an `unevaluated` marker whose built-in the newest snapshot shows proposes one evaluate
    seed; one it doesn't show is `present: false` and proposes none."""
    root = _own_plugin(tmp_path)
    _snap(root, "2026-12-01", flags=("--worktree",),
          session=_session(tools=("Workflow",), commands=("code-review",)))  # fmt: skip
    rows = {(r["feature"], r["built_in"]): r for r in _harness(root)["overlaps"]}
    review = rows[("/sdlc:ship", "command:code-review")]
    assert review == {"feature": "/sdlc:ship", "built_in": "command:code-review",
                      "state": "unevaluated", "present": True,
                      "propose": "Evaluate command:code-review against /sdlc:ship"}  # fmt: skip
    ship = rows[("/sdlc:ship", "command:ship")]
    assert ship["present"] is False and "propose" not in ship
    proposed = [r for r in rows.values() if "propose" in r]
    assert proposed == [review], "a keep or a wrap proposes nothing"


def test_a_built_in_no_feature_marks_proposes_nothing(tmp_path: Path) -> None:
    """R13: a built-in that appeared but that no marker names is listed in the diff alone."""
    root = _own_plugin(tmp_path)
    _snap(root, "2026-11-01", session=_session(commands=("simplify",)))
    _snap(root, "2026-12-01", session=_session(commands=("simplify", "batch")))
    h = _harness(root)
    assert h["appeared"]["commands"] == ["batch"]
    assert not [r for r in h["overlaps"] if "batch" in r["built_in"]]
    assert not [r for r in h["overlaps"] if "propose" in r]


def test_an_absent_or_unmeasured_overlap_proposes_nothing(tmp_path: Path) -> None:
    """R13: with no session on any snapshot, a session kind's marker is `present: null` and
    proposes nothing; a flag the snapshot lacks is `present: false`."""
    root = _own_plugin(tmp_path)
    _snap(root, "2026-12-01", flags=("--print",))
    rows = {r["built_in"]: r for r in _harness(root)["overlaps"]}
    assert rows["command:code-review"]["present"] is None
    assert rows["flag:--worktree"]["present"] is False
    assert not [r for r in rows.values() if "propose" in r]


def test_an_overlap_already_seeded_is_not_proposed_again(tmp_path: Path) -> None:
    """R13: an open register entry with `Evaluates: <built-in> against <feature>` stops the
    proposal, matched by that key line, backticks stripped, never by its title."""
    register = (
        "# Ideas\n\n## [2026-12-02-1] [idea] Something titled otherwise\n\nWhy.\n"
        "Evaluates: `command:code-review` against `/sdlc:ship`\n\n"
        "## [2026-12-02-2] [idea] Evaluate command:ship against /sdlc:ship\n\nA title alone.\n"
    )
    root = _own_plugin(tmp_path, register)
    _snap(root, "2026-12-01", session=_session(commands=("code-review", "ship")))
    rows = {r["built_in"]: r for r in _harness(root)["overlaps"]}
    assert "propose" not in rows["command:code-review"]
    assert rows["command:ship"]["propose"] == "Evaluate command:ship against /sdlc:ship"


def test_overlaps_are_unmeasured_in_a_host(tmp_path: Path) -> None:
    """R13: a host gets the diff, never overlaps or wraps, whatever its docs hold."""
    root = _repo(tmp_path)
    (root / "docs").mkdir()
    (root / "docs" / "FEATURES.md").write_text(FEATURES_DOC, encoding="utf-8")
    _snap(root, "2026-12-01", session=_session())
    h = _harness(root)
    unmeasured = {"state": "unmeasured", "why": sdlc.retro.OWN_ONLY_WHY}
    assert h["overlaps"] == unmeasured and h["wraps"] == unmeasured


def test_each_wrap_is_listed_with_its_presence(tmp_path: Path) -> None:
    """R14: each `wrap` marker with its presence here and `elsewhere: unmeasured`, and no
    proposal of an adopt."""
    root = _own_plugin(tmp_path)
    _snap(root, "2026-12-01", flags=("--worktree",))
    h = _harness(root)
    assert h["wraps"] == [{"feature": "worktree", "built_in": "flag:--worktree", "present": True,
                           "elsewhere": "unmeasured"}]  # fmt: skip
    assert "adopt" not in json.dumps(h).lower()


# ------------------------------------------------------------ the issue register's history (590)


def test_each_change_s_pipeline_counts_are_read_once(tmp_path: Path, monkeypatch) -> None:
    """590 R20 (nit 2026-12-26-12): `_pipeline()` and the escape rate's `by_panel` share one
    `pipeline_counts()` a change, read once a retrospective."""
    root = _repo(tmp_path)

    def fix(bug: str, by: str) -> str:
        return f"Sdlc-Fixes: {bug} severity=high reported={bug[:10]} introduced_by={by}"

    _close(root, "001-reopen-drafts")
    _close(root, "002-draft-titles")
    _close(root, "003-keep-one-draft", closed="2026-10-20",
           trailers=(fix("2026-10-18-1", "001"), fix("2026-10-18-2", "002")))  # fmt: skip
    real, calls = sdlc.run_records.pipeline_counts, Counter()

    def counting(show, listing):
        intent = show("intent.md") or ""
        calls[next((x for x in intent.splitlines() if x.startswith("slug:")), "?")] += 1
        return real(show, listing)

    monkeypatch.setattr(sdlc.run_records, "pipeline_counts", counting)
    out = _retro(root)
    assert out["bugs"]["rate"]["window"]["by_panel"]["by hand"]["escapes"] == 2
    assert len(calls) == 3 and set(calls.values()) == {1}, calls


def test_the_register_is_read_span_by_span(tmp_path: Path, gh) -> None:
    """590 R1: the window splits where the base branch's config moves the register: two spans and
    the date it switched; a window after the switch one issues span; none, one file span."""
    import issue_history as h

    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", closed="2026-10-02")
    out = _retro(root)["register"]
    assert out["spans"] == [{"backend": "file", "from": out["spans"][0]["from"],
                             "to": "2026-10-24"}] and out["switched"] is None  # fmt: skip
    h.configure(root, h.ON_FILE, "2026-10-03")
    h.configure(root, h.ON_ISSUES, "2026-10-05", "Move the register to GitHub issues")
    _close(root, "002-draft-titles", created="2026-10-05", closed="2026-10-06")
    out = _retro(root)["register"]
    assert [(s["backend"], s["to"]) for s in out["spans"]] == [
        ("file", "2026-10-05"), ("issues", "2026-10-24"),
    ]  # fmt: skip
    assert out["spans"][1]["from"] == "2026-10-05" and out["switched"] == "2026-10-05"
    _record(root, "2026-10-08")
    _close(root, "003-keep-one-draft", created="2026-10-09", closed="2026-10-10")
    out = _retro(root)["register"]
    assert out["spans"] == [{"backend": "issues", "from": "2026-10-08", "to": "2026-10-24"}]
    assert out["switched"] is None


def test_a_file_register_s_retro_calls_no_gh(tmp_path: Path, gh, monkeypatch) -> None:
    """590 R2: a file register, landing locally, asks GitHub nothing, though the tracker is set
    and a remote is on GitHub, and its report says nothing of where the register was read."""
    import issue_history as h

    root = _repo(tmp_path)
    h.configure(root, h.ON_FILE, "2026-10-01")
    _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
    _filed(root, SEEDS)
    _close(root, "001-reopen-drafts", closed="2026-10-02", idea="2026-10-01-3")
    monkeypatch.setenv("FAKE_GH_FAIL", "all")
    cfg = sdlc.load_config(root)[0]
    out = sdlc.retro.retro(root, cfg, date(2026, 10, 24))
    report = sdlc.retro.retro_report(root, cfg, date(2026, 10, 24))
    assert gh()["calls"] == []
    assert out["register"]["unmeasured"] == {} and out["register"]["switched"] is None
    assert "GitHub" not in report and "register was read" not in report


IDEA_A = "## [2026-10-20-1] [idea] Reopen drafts\n\nWhy.\n"
NIT_A = "## [2026-10-20-2] [nit] Name the folder\n\nTheme: docs\nCost: S\nValue: low\n\nWhy.\n"


def _switched(tmp_path: Path, issues: list[dict] | None = None) -> Path:
    """A register filed and retired from in git until 2026-10-25, then moved to GitHub issues:
    an idea and a nit filed on 10-20, the nit retired `stale` on 10-21; on GitHub (`issues`, else
    an idea filed on 10-26, an idea retired `declined` and a bug retired `wontfix` on 10-27)."""
    import issue_history as h

    rg = sdlc.register_github
    root = h.repo(tmp_path, h.ON_FILE, "2026-10-20")
    register = root / ".sdlc" / "work" / "inbox.md"
    register.parent.mkdir(parents=True)
    register.write_text(f"# Inbox\n\n{IDEA_A}\n{NIT_A}", encoding="utf-8")
    h.git(root, "add", "-A")
    h.git(root, "commit", "-q", "-m", "File 2026-10-20-1, 2026-10-20-2", when="2026-10-20")
    register.write_text(f"# Inbox\n\n{IDEA_A}", encoding="utf-8")
    h.git(root, "add", "-A")
    h.git(root, "commit", "-q", "-m", "Retire 2026-10-20-2", "-m", "Reason 2026-10-20-2: stale",
          when="2026-10-21")  # fmt: skip
    h.configure(root, h.ON_ISSUES, "2026-10-25", "Move the register to GitHub issues")
    filed = "## [2026-10-26-1] [idea] Share drafts\n\nWhy.\n"
    dropped = "## [2026-10-26-2] [idea] Print drafts\n\nWhy.\n"
    bug = "## [2026-10-26-3] [bug] Drafts vanish\n\nWhy.\n\nSeverity: high\n"
    h.seed(tmp_path, issues if issues is not None else [
        h.issue(1, "Share drafts", ["sdlc:idea"], [
            h.mark(1, 1, rg.entry_comment("2026-10-26-1", filed), h.at("2026-10-26"))]),
        h.issue(2, "Print drafts", ["sdlc:retired"], [h.mark(
            2, 2, rg.retired_comment("2026-10-26-2", dropped, "→ retired: declined"),
            h.at("2026-10-26"), h.at("2026-10-27"))]),
        h.issue(3, "Drafts vanish", ["sdlc:retired"], [h.mark(
            3, 3, rg.retired_comment("2026-10-26-3", bug, "→ retired: wontfix"),
            h.at("2026-10-26"), h.at("2026-10-27"))]),
    ])  # fmt: skip
    return root


def test_register_figures_sum_both_spans(tmp_path: Path, gh) -> None:
    """590 R7: what the register filed by kind and retired by kind and reason, git's before the
    move and GitHub's after it, summed."""
    root = _switched(tmp_path)
    out = _retro(root)["register"]
    assert out["filed"] == {"idea": 3, "nit": 1, "bug": 1}
    assert out["retired"] == {
        "nit": {"stale": 1}, "idea": {"declined": 1}, "bug": {"wontfix": 1},
    }  # fmt: skip
    assert out["unmeasured"] == {} and out["switched"] == "2026-10-25"


def test_a_bug_seed_on_issues_classes_its_change_fix(tmp_path: Path, gh) -> None:
    """590 R9: a change based on issues whose `idea:` names a bug its close retired is classed
    `fix` by `bug seed`: the register at its base is the register now and GitHub's marks."""
    import issue_history as h

    root = h.repo(tmp_path)
    bug = "## [2026-11-10-1] [bug] Drafts vanish\n\nWhy.\n\nSeverity: high\n"
    h.seed(tmp_path, [h.issue(5, "Drafts vanish", ["sdlc:retired"], [h.mark(
        5, 1, sdlc.register_github.retired_comment("2026-11-10-1", bug, "→ retired: retired"),
        h.at("2026-11-10"), h.at("2026-11-12"))])])  # fmt: skip
    _close(root, "001-keep-drafts", idea="2026-11-10-1", based=True, created="2026-11-11",
           closed="2026-11-12")  # fmt: skip
    (change,) = _retro(root)["changes"]
    assert change["work"]["class"] == "fix" and change["work"]["by"] == "bug seed"


def test_a_file_register_s_retrospective_names_no_seeds(tmp_path: Path, capsys) -> None:
    """590 R10: on a file register its commit holds the register, so it carries no
    `Sdlc-Seeds:`."""
    root = _ranked(tmp_path)
    code, out = _retro_from(root, capsys, f"Set 2026-10-01-1 Priority: high\n\n{SEED}")
    assert code == 0, out
    assert "Sdlc-Seeds" not in _git(root, "log", "-1", "--format=%B")


def _issues_retro(tmp_path: Path, seeds: str | None) -> Path:
    """A register on issues from 2026-11-01, and a retrospective on 11-05 whose commit names
    `seeds` (no line with None); four seeds on GitHub: -1 retired `declined` on 11-08, -2 still
    open, -3 nowhere, -4 the idea of 001, closed on 11-06."""
    import issue_history as h

    rg = sdlc.register_github
    root = h.repo(tmp_path)
    said = ["-m", f"Sdlc-Seeds: {seeds}"] if seeds is not None else []
    h.git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective 2026-11-05", *said,
          when="2026-11-05")  # fmt: skip
    idea = "## [2026-11-05-{}] [idea] {}\n\nWhy.\n".format
    h.seed(tmp_path, [
        h.issue(1, "Print drafts", ["sdlc:retired"], [h.mark(
            1, 1, rg.retired_comment("2026-11-05-1", idea(1, "Print drafts"),
                                     "→ retired: declined"),
            h.at("2026-11-05", 13), h.at("2026-11-08"))]),
        h.issue(2, "Share drafts", ["sdlc:idea"], [h.mark(
            2, 2, rg.entry_comment("2026-11-05-2", idea(2, "Share drafts")),
            h.at("2026-11-05", 13))], body="<!-- sdlc:seed:2026-11-05-2 -->\nsummary\n"),
    ])  # fmt: skip
    _close(root, "001-tag-drafts", idea="2026-11-05-4", created="2026-11-06", closed="2026-11-06")
    return root


def test_a_seed_retired_on_github_follows_through_dropped(tmp_path: Path, gh) -> None:
    """590 R11: on issues the last retrospective's seeds come from its `Sdlc-Seeds:` line, and
    one retired on GitHub since reads `dropped`, never `vanished`."""
    root = _issues_retro(tmp_path, "2026-11-05-1, 2026-11-05-2, 2026-11-05-3, 2026-11-05-4")
    seeds = _retro(root)["follow_through"]["seeds"]
    assert {r["id"]: r["verdict"] for r in seeds["rows"]} == {
        "2026-11-05-1": "dropped", "2026-11-05-2": "carried", "2026-11-05-3": "vanished",
        "2026-11-05-4": "done",
    }  # fmt: skip


def test_a_retrospective_on_issues_with_no_seeds_line_is_missing(tmp_path: Path, gh) -> None:
    """590 R11: a retrospective on issues with no `Sdlc-Seeds:` line has no seeds to follow:
    null, and `missing` says why, never every seed vanished."""
    root = _issues_retro(tmp_path, None)
    ft = _retro(root)["follow_through"]
    assert ft["seeds"] is None
    assert any("Sdlc-Seeds" in line for line in ft["missing"]), ft["missing"]


MILESTONE = (
    "# Direction\n\n## Goals\n\n- G1. Drafts\n\n## Milestones\n\n### M1. Print\n\nGroups: {}\n"
)


def _milestone_on_issues(tmp_path: Path) -> Path:
    """A register on issues, a direction doc whose open milestone groups seed 2026-11-02-1, and
    that seed retired `declined` on GitHub, its issue closed."""
    import issue_history as h

    rg = sdlc.register_github
    root = h.repo(tmp_path)
    (root / ".sdlc" / "DIRECTION.md").write_text(MILESTONE.format("2026-11-02-1"), "utf-8")
    h.git(root, "add", "-A")
    h.git(root, "commit", "-q", "-m", "Direction", when="2026-11-02")
    idea = "## [2026-11-02-1] [idea] Print drafts\n\nWhy.\n"
    h.seed(
        tmp_path,
        [
            h.issue(
                1,
                "Print drafts",
                ["sdlc:retired"],
                [
                    h.mark(
                        1,
                        1,
                        rg.retired_comment("2026-11-02-1", idea, "→ retired: declined"),
                        h.at("2026-11-02", 13),
                        h.at("2026-11-03"),
                    )
                ],
                state="CLOSED",
                reason="not planned",
            )
        ],
    )
    return root


def test_a_milestone_seed_retired_on_github_reads_dropped(tmp_path: Path, gh) -> None:
    """590 R12: a milestone's grouped seed a member retired on GitHub reads `dropped` in retro,
    read from one listing of the holders of any state."""
    root = _milestone_on_issues(tmp_path)
    out = _retro(root)
    assert out["direction"]["milestones"]["M1"] == [
        {"entry": "2026-11-02-1", "kind": "seed", "verdict": "dropped"},
    ]
    every = [c for c in json.loads((tmp_path / "gh.json").read_text())["calls"]
             if c[:2] == ["issue", "list"] and c[c.index("--state") + 1] == "all"]  # fmt: skip
    assert len(every) == 4, "one listing: a call a label"


def test_next_reads_no_comments(tmp_path: Path, gh) -> None:
    """590 R12: `next_up()` on issues passes no `retired`, so it reads neither the comments nor
    the holders of any state: it stays offline but for the register's present."""
    root = _milestone_on_issues(tmp_path)
    cfg = sdlc.load_config(root)[0]
    out = sdlc.next_up(root, cfg, [], date(2026, 11, 24))
    calls = json.loads((tmp_path / "gh.json").read_text())["calls"]
    assert not any(c[:1] == ["api"] for c in calls), calls
    assert not any("all" in c for c in calls if c[:2] == ["issue", "list"]), calls
    assert out is not None


def _dropped_issue(
    name: str,
    n: int,
    created: str,
    closed: str,
    reason: str = "not planned",
    line: str = "<!-- sdlc:dropped reached=build proposed=I2 -->",
) -> dict:
    """The issue of change `name`, dropped with no commit, as close's archive leaves it."""
    import issue_history as h

    body = (
        f"<!-- sdlc:{name} -->\n{line}\n| Tier | Stage |\n\n<details>\n<summary><b>intent.md"
        "</b> — Problem · Dropped</summary>\n\n#### Problem\n\nX.\n\n#### Dropped\n\nNobody "
        "wanted it.\n\nMore.\n\n</details>\n"
    )
    return h.issue(n, name.split("-", 1)[1], ["sdlc", "tier: 2", "stage: dropped"], [], body,
                   "CLOSED", reason, h.at(created), h.at(closed))  # fmt: skip


def _pr_drops(tmp_path: Path) -> Path:
    """Changes landing through pull requests from 2026-11-01, a retrospective that day proposing
    I2, then 002 dropped with a `Drop` commit and 001 through its pull request (its issue alone),
    004 reworking 001; on GitHub, 002's issue too, an issue closed as completed, and one with no
    change's marker."""
    import issue_history as h

    root = h.repo(tmp_path, h.ON_FILE.replace("push = []\n", 'push = []\nland = "pr"\n'))
    (root / ".sdlc" / "DIRECTION.md").write_text(
        "# Direction\n\n## Proposed intents\n\n- I2. Print drafts\n", encoding="utf-8"
    )
    h.git(root, "add", "-A")
    h.git(root, "commit", "-q", "-m", "Retrospective 2026-11-01", when="2026-11-01")
    _drop(root, "002-draft-sync", created="2026-11-02", dropped="2026-11-03")
    _close(root, "004-print-again", reworks="[001]", created="2026-11-06", closed="2026-11-07")
    stray = _dropped_issue("005-other", 5, "2026-11-02", "2026-11-04")
    stray["body"] = stray["body"].split("\n", 1)[1]
    h.seed(tmp_path, [
        _dropped_issue("001-print-drafts", 1, "2026-11-02", "2026-11-05"),
        _dropped_issue("002-draft-sync", 2, "2026-11-02", "2026-11-03"),
        _dropped_issue("003-done-drafts", 3, "2026-11-02", "2026-11-04", "completed"),
        stray,
    ])  # fmt: skip
    return root


def test_drops_through_a_pull_request_are_read_from_issues(tmp_path: Path, gh) -> None:
    """590 R14: where changes land through pull requests, a drop with no commit is read from its
    issue, closed as not planned with a change's marker, once even when a `Drop` commit records
    it too; one closed as completed, or with no marker, isn't one."""
    root = _pr_drops(tmp_path)
    out = _retro(root)
    assert [d["name"] for d in out["dropped"]] == ["002-draft-sync", "001-print-drafts"]
    issued = out["dropped"][1]
    assert {k: issued[k] for k in ("tier", "created", "drop_date", "days_open", "dropped_at",
                                   "proposed", "reason", "metrics", "sha", "source",
                                   "files")} == {
        "tier": 2, "created": "2026-11-02", "drop_date": "2026-11-05", "days_open": 3,
        "dropped_at": "build", "proposed": ["I2"], "reason": "Nobody wanted it.",
        "metrics": None, "sha": None, "source": "issue", "files": None,
    }  # fmt: skip
    assert out["dropped_at_counts"] == {"build": 2}


def test_an_issue_drop_reaches_every_reader(tmp_path: Path, gh) -> None:
    """590 R15: a drop read from its issue is counted unrecorded, never at no cost; the proposal it
    opened reads `dropped`; and a `reworks:` line naming it is no problem."""
    root = _pr_drops(tmp_path)
    out = _retro(root)
    assert out["dropped_cost"]["captured"] == 0 and out["dropped_cost"]["uncaptured"] == 2
    why = out["cost"]["waste"]["missing_because"]
    assert why["dropped through a pull request: unrecorded"] == 1
    (row,) = out["follow_through"]["intents"]["rows"]
    assert (row["verdict"], row["change"]) == ("dropped", "001-print-drafts")
    links = [(x["reworks"], x["dropped"]) for x in out["rework"]]
    assert links == [("001-print-drafts", True)]
    assert not [p for p in out["problems"] if "001" in p], out["problems"]


def test_drops_unmeasured_only_when_unread(tmp_path: Path, gh, monkeypatch) -> None:
    """590 R16: once the drops' issues are read, neither the data nor the report says drops
    through a pull request are uncounted; while they can't be, both do."""
    root = _pr_drops(tmp_path)
    cfg = sdlc.load_config(root)[0]
    day = date(2026, 11, 24)
    assert sdlc.retro.DROPS_UNMEASURED not in sdlc.retro.retro(root, cfg, day)["unmeasured"]
    assert "isn't in that count" not in sdlc.retro.retro_report(root, cfg, day)
    monkeypatch.setenv("FAKE_GH_FAIL", "list")
    out = sdlc.retro.retro(root, cfg, day)
    assert sdlc.retro.DROPS_UNMEASURED in out["unmeasured"]
    assert [d["name"] for d in out["dropped"]] == ["002-draft-sync"]
    assert "isn't in that count" in sdlc.retro.retro_report(root, cfg, day)


def test_retro_on_issues_reads_once_and_names_nobody(tmp_path: Path, gh) -> None:
    """590 R19: a retrospective on issues, landing through pull requests and with a milestone
    whose seed GitHub retired, sends GitHub reads alone, each reading once, and no comment
    author's login reaches its JSON or its report."""
    import issue_history as h

    root = _switched(tmp_path)
    h.configure(root, h.ON_ISSUES_PR, "2026-10-28", "Land through pull requests")
    (root / ".sdlc" / "DIRECTION.md").write_text(MILESTONE.format("2026-10-26-2"), "utf-8")
    h.git(root, "add", "-A")
    h.git(root, "commit", "-q", "-m", "Direction", when="2026-10-28")
    state = json.loads((tmp_path / "gh.json").read_text(encoding="utf-8"))
    for i in state["issues"]:
        for c in i["comments"]:
            c["author"]["login"] = "zq-member-login"
    (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
    out = _retro(root)
    calls = gh()["calls"]
    assert out["register"]["filed"], "GitHub was read"
    writes = [c for c in calls if c[:2] in (["issue", "create"], ["issue", "edit"],
              ["issue", "comment"], ["issue", "close"]) or "--method" in c]  # fmt: skip
    assert writes == []
    assert all(n == 1 for n in Counter(map(tuple, calls)).values()), calls
    assert sum(c[0] == "api" and "/comments" in " ".join(c) for c in calls) == 1, calls
    report = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    assert "zq-member-login" not in json.dumps(out, default=str)
    assert "zq-member-login" not in report


def test_a_groom_commit_is_the_plugins() -> None:
    """591 R15: a register commit with a `Groom register` part, the groom's alone included, is one
    the plugin makes, so retro never counts it as a workaround; a hand commit naming it isn't."""
    commands = sdlc.retro._commands_commit
    assert commands(sdlc.GROOM_SUBJECT)
    assert commands(f"Retire 2026-10-02-1; Update 2026-10-01-1; {sdlc.GROOM_SUBJECT}")
    assert not commands("Groom register by hand")
    assert not commands(f"Fix a typo; {sdlc.GROOM_SUBJECT}")


# ---------------------------------------------------------------- the survey's reading list (676)


def _survey_report(
    root: Path,
    day: str,
    rows: tuple[tuple[str, str, float], ...] = (),
    files: tuple[tuple[str, float, float], ...] = (),
) -> None:
    """A retrospective's report committed as `retro-commit` leaves one: indicator `rows` (name,
    unit, value) and a Tests table holding `files` (file, seconds, share)."""
    lines = [f"# Retrospective {day}", ""]
    if rows:
        lines += [sdlc.retro.indicators.HEADER, "|---|---|---|---|---|"]
        lines += [f"| {name} | {unit} | {value} | — | — |" for name, unit, value in rows]
        lines.append("")
    if files:
        lines += ["| " + " | ".join(sdlc.retro.TESTS_HEAD) + " |", "|---|---|---|---|"]
        lines += ["| Cases | 100 | — | — |", "| Seconds | 200 | — | — |"]
        for name, seconds, share in files:
            lines.append(f"| Seconds: {name} | {seconds} | — | — |")
            lines.append(f"| Share: {name} | {share} | — | — |")
        lines.append("")
    path = root / ".sdlc" / "retros" / f"{day}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"Retrospective {day}")


def _survey(root: Path, **kwargs) -> dict:
    cfg = sdlc.load_config(root)[0]
    return sdlc.retro.survey(root, cfg, today=date(2026, 10, 24), **kwargs)


def _code(root: Path) -> None:
    """Four code files and their tests on the base branch: `src/b.py` and `src/c.py` changed
    together three times, and `tests/test_b.py` loads `src/b.py`."""
    _close(root, "001-reopen-drafts", files=("src/a.py", "src/d.py", "lib/x.py"),
           texts={"tests/test_b.py": "# checks src/b.py\n", "tests/test_a.py": "# a\n",
                  "tests/test_c.py": "# c\n", "tests/sub/test_d.py": "# d\n"})  # fmt: skip
    for n, slug in enumerate(("draft-titles", "draft-sync", "keep-one-draft"), 2):
        _close(root, f"00{n}-{slug}", files=("src/b.py", "src/c.py"))


def test_survey_reads_the_last_committed_report_and_its_age(tmp_path: Path) -> None:
    """R1: the rows are the newest retrospective's report as committed, never an older one's or
    the working tree's, with its date and its age in days; null with no report."""
    root = _repo(tmp_path)
    _code(root)
    assert _survey(root, unit="lines")["report"] is None
    _survey_report(root, "2026-10-10", rows=(("src/a.py::older", "lines", 99),))
    _survey_report(root, "2026-10-20", rows=(("src/b.py::save", "lines", 10),))
    out = _survey(root, unit="lines")
    assert out["report"] == {"date": "2026-10-20", "age": 4, "path": ".sdlc/retros/2026-10-20.md"}
    assert [u["name"] for u in out["code"]] == ["src/b.py::save"]
    path = root / ".sdlc" / "retros" / "2026-10-20.md"
    edited = "| src/a.py::edited | lines | 500 | — | — |\n"
    path.write_text(path.read_text(encoding="utf-8") + edited, encoding="utf-8")
    assert _survey(root, unit="lines") == out


def test_survey_ranks_test_files_by_the_reports_seconds(tmp_path: Path) -> None:
    """R2: the Tests table's files by `Seconds:`, at most `--tests`, each with its seconds, share
    and the code it loads; a classname stays, with `path` false."""
    root = _repo(tmp_path)
    _code(root)
    files = (("tests/test_a.py", 10, 0.05), ("tests/test_b.py", 50, 0.25),
             ("Drafts.Saving", 40, 0.2), ("tests/test_c.py", 30, 0.15))  # fmt: skip
    _survey_report(root, "2026-10-20", files=files)
    out = _survey(root)
    assert out["tests"] == [
        {"file": "tests/test_b.py", "seconds": 50, "share": 0.25, "path": True,
         "loads": ["src/b.py"], "failures": None},
        {"file": "Drafts.Saving", "seconds": 40, "share": 0.2, "path": False, "loads": [],
         "failures": None},
        {"file": "tests/test_c.py", "seconds": 30, "share": 0.15, "path": True, "loads": [],
         "failures": None},
    ]  # fmt: skip
    assert out["cost"]["tests"] == "rows"
    assert [t["file"] for t in _survey(root, tests=4)["tests"]][-1] == "tests/test_a.py"


def test_survey_falls_back_to_drifted_tests_with_cost_unmeasured(tmp_path: Path) -> None:
    """R2: with no Tests table the clusters are the drifted tests, and the cost of tests is said
    to be unmeasured, naming `retro.test_times`."""
    root = _repo(tmp_path)
    _drifting(root)
    out = _survey(root)
    assert [(t["file"], t["path"], t["loads"]) for t in out["tests"]] == [
        ("tests/test_drafts.py", True, ["src/drafts.py"])
    ]
    assert out["tests"][0]["later"] == 3
    drifted = {k: v for k, v in out["tests"][0].items() if k not in ("path", "loads", "failures")}
    assert out["drifted"] == [drifted]
    assert out["cost"]["tests"] != "rows" and "retro.test_times" in out["cost"]["tests"]
    assert "unmeasured" in out["cost"]["tests"]


def test_survey_ranks_code_units_only_by_a_named_unit(tmp_path: Path) -> None:
    """R3: units rank by the value under the unit `--unit` names, at most `--code`, each joined by
    path with its changes, lines, co-changed files and the clusters that load it; with no unit
    named, or one with no rows, `code` is empty and `units` counts each unit's rows."""
    root = _repo(tmp_path)
    _code(root)
    rows = (("src/a.py::f", "lines", 100), ("src/b.py::g", "lines", 300),
            ("src/c.py::h", "lines", 200), ("src/d.py::i", "lines", 50),
            ("src/a.py::f", "commits", 9))  # fmt: skip
    _survey_report(root, "2026-10-20", rows=rows, files=(("tests/test_b.py", 50, 0.25),))
    out = _survey(root)
    assert (out["code"], out["ranked_by"]) == ([], None)
    assert out["units"] == [{"unit": "commits", "rows": 1}, {"unit": "lines", "rows": 4}]
    assert out["cost"]["code"] != "rows" and "retro.indicators" in out["cost"]["code"]
    out = _survey(root, unit="lines")
    assert out["ranked_by"] == "lines" and out["cost"]["code"] == "rows"
    assert [u["name"] for u in out["code"]] == ["src/b.py::g", "src/c.py::h", "src/a.py::f"]
    b = out["code"][0]
    assert {k: b[k] for k in ("path", "symbol", "unit", "value", "changes", "lines_changed",
                              "lines", "co_change", "paid_by")} == {  # fmt: skip
        "path": "src/b.py", "symbol": "g", "unit": "lines", "value": 300, "changes": 3,
        "lines_changed": 3, "lines": 3, "co_change": ["src/c.py"], "paid_by": ["tests/test_b.py"],
    }  # fmt: skip
    assert out["code"][2]["paid_by"] == [] and out["code"][2]["changes"] == 1
    assert len(_survey(root, unit="lines", code=4)["code"]) == 4
    out = _survey(root, unit="seconds")
    assert out["code"] == [] and out["ranked_by"] is None and "seconds" in out["cost"]["code"]
    assert "retro.indicators" in out["cost"]["code"]


def test_survey_keeps_rows_naming_no_unit_apart(tmp_path: Path) -> None:
    """R3: a directory, a label, a whole file, or a symbol in a test or a doc is never a unit."""
    root = _repo(tmp_path)
    _code(root)
    rows = (("src/", "lines", 5), ("total", "lines", 9), ("src/a.py", "lines", 50),
            ("tests/test_a.py::t", "lines", 7), ("README.md::top", "lines", 3),
            ("src/a.py::f", "lines", 1))  # fmt: skip
    _survey_report(root, "2026-10-20", rows=rows)
    out = _survey(root, unit="lines")
    assert [u["name"] for u in out["code"]] == ["src/a.py::f"]
    assert sorted(o["name"] for o in out["other"]) == sorted(n for n, _, _ in rows[:-1])
    assert out["units"] == [{"unit": "lines", "rows": 1}]


def test_survey_lists_a_gone_unit_as_unread(tmp_path: Path) -> None:
    """R3: a unit whose path the base branch no longer holds is unread, with why, never read."""
    root = _repo(tmp_path)
    _code(root)
    _survey_report(root, "2026-10-20", rows=(("src/gone.py::f", "lines", 500),
                                             ("src/a.py::f", "lines", 1)))  # fmt: skip
    out = _survey(root, unit="lines")
    assert [u["name"] for u in out["code"]] == ["src/a.py::f"]
    [gone] = out["unread"]
    assert (gone["name"], gone["unit"]) == ("src/gone.py::f", "lines")
    assert "src/gone.py" in gone["why"] and "base branch" in gone["why"]


def test_survey_narrows_by_paths_and_counts_its_runs(tmp_path: Path) -> None:
    """R4: `--paths` keeps the clusters and units under them, before the count is cut; `runs` is
    a reader and a checker for each cluster, each unit and the harness, read when a cluster is."""
    root = _repo(tmp_path)
    _code(root)
    files = (("tests/test_a.py", 50, 0.25), ("tests/test_b.py", 40, 0.2),
             ("tests/test_c.py", 30, 0.15), ("tests/sub/test_d.py", 10, 0.05))  # fmt: skip
    rows = (("src/a.py::f", "lines", 100), ("src/b.py::g", "lines", 90),
            ("src/c.py::h", "lines", 80), ("lib/x.py::y", "lines", 10))  # fmt: skip
    _survey_report(root, "2026-10-20", rows=rows, files=files)
    out = _survey(root, unit="lines")
    assert (len(out["tests"]), len(out["code"]), out["harness"], out["runs"]) == (3, 3, True, 14)
    out = _survey(root, unit="lines", paths=["tests/sub/", "lib/"])
    assert [t["file"] for t in out["tests"]] == ["tests/sub/test_d.py"]
    assert [u["name"] for u in out["code"]] == ["lib/x.py::y"]
    assert (out["harness"], out["runs"]) == (True, 6)
    out = _survey(root, unit="lines", paths=["lib/*"])
    assert (out["tests"], out["harness"], out["runs"]) == ([], False, 2)


def test_survey_takes_bare_paths_as_paths(tmp_path: Path, monkeypatch) -> None:
    """683 R13 (nit 2026-12-30-12): `survey <path>…` gives what `survey --paths <path>…` does,
    and bare paths beside `--paths` are joined to them."""
    seen: list = []
    monkeypatch.setattr(sdlc.retro, "cmd_survey", lambda root, *a: seen.append(a) or 0)

    def ran(*argv: str) -> tuple:
        args = sdlc._parser("", True).parse_args(["survey", *argv])
        assert sdlc.COMMANDS["survey"].run(tmp_path, tmp_path, args) == 0
        return seen.pop()

    bare, flagged = ran("tests/test_train.py"), ran("--paths", "tests/test_train.py")
    assert bare == flagged and bare[-1] == ["tests/test_train.py"], (bare, flagged)
    assert ran("lib/", "--paths", "tests/")[-1] == ["tests/", "lib/"]
    assert ran()[-1] is None


def test_survey_words_its_question_and_preview(tmp_path: Path) -> None:
    """R5: the script words the question (each cluster, the harness, each unit and its unit, the
    runs) and the preview (every cluster and unit, unread, cost and the report's age), which stays
    under 40 lines however many it reads."""
    root = _repo(tmp_path)
    _code(root)
    files = tuple((f"tests/test_{n}.py", 50 - n, 0.01) for n in range(30))
    rows = tuple((f"src/a.py::f{n}", "lines", 100 - n) for n in range(30))
    _survey_report(root, "2026-10-20", rows=(*rows, ("src/gone.py::f", "lines", 1)), files=files)
    out = _survey(root, unit="lines")
    question = out["question"]
    for word in ("tests/test_0.py", "tests/test_2.py", "the test harness", "src/a.py::f0",
                 "src/a.py::f2", "by lines", "at most 14 agent runs"):  # fmt: skip
        assert word in question, word
    assert question.endswith("? (yes / change the scope / no)"), question
    assert out["why"] is None
    preview = out["preview"]
    for word in ("tests/test_0.py", "49", "src/a.py::f0", "100 lines", "src/gone.py::f",
                 "2026-10-20", "4 days", out["cost"]["tests"]):  # fmt: skip
        assert word in preview, word
    big = _survey(root, unit="lines", tests=30, code=30)
    assert len(big["preview"].splitlines()) <= 40, big["preview"]
    assert "tests/test_29.py" in big["preview"] and "src/a.py::f29" in big["preview"]


def test_survey_with_nothing_to_read_asks_nothing(tmp_path: Path) -> None:
    """R5: no cluster and no unit, or no base branch, is no question, and `why` says why."""
    root = _repo(tmp_path)
    out = _survey(root)
    assert out["question"] is None and "nothing to read" in out["why"]
    cfg = sdlc.load_config(root)[0]
    cfg["git"]["base"] = None
    out = sdlc.retro.survey(root, cfg, today=date(2026, 10, 24))
    assert out["question"] is None
    assert out["why"] == sdlc.trunk_refusal(root, None, cfg["git"]["base_source"])


def test_survey_refuses_a_config_that_wont_parse(tmp_path: Path, capsys) -> None:
    """R7: with a config that won't parse nothing it says could be trusted: why, and exit 1."""
    root = _repo(tmp_path)
    _config(root, "[retro\n")
    assert sdlc.retro.cmd_survey(root) == 1
    out = json.loads(capsys.readouterr().out)
    assert list(out) == ["refusals"] and "config.toml won't parse" in out["refusals"][0], out


def _tree(path: Path) -> dict[str, bytes]:
    return {p.relative_to(path).as_posix(): p.read_bytes() for p in path.rglob("*") if p.is_file()}


def test_survey_writes_nothing(tmp_path: Path, capsys, monkeypatch) -> None:
    """R6: no host command runs, nothing reaches `_evidence()` or the passes that run one, and the
    checkout and the git common dir are as they were."""
    root = _repo(tmp_path)
    _code(root)
    _config(root, '[retro]\nevidence = ["touch ran-evidence"]\nindicators = ["touch ran-rows"]\n'
                  'test_times = ["touch ran-times"]\n')  # fmt: skip
    _survey_report(root, "2026-10-20", rows=(("src/a.py::f", "lines", 1),),
                   files=(("tests/test_b.py", 50, 0.25),))  # fmt: skip
    for name in ("_evidence", "_times", "_tests", "_architecture"):
        monkeypatch.setattr(sdlc.retro, name, lambda *a, _n=name, **k: pytest.fail(f"{_n} ran"))
    before = (_tree(root), _state(root))
    assert sdlc.retro.cmd_survey(root, unit="lines") == 0
    out = json.loads(capsys.readouterr().out)
    assert out["question"] and out["code"]
    assert (_tree(root), _state(root)) == before
    assert not any((root / f).exists() for f in ("ran-evidence", "ran-rows", "ran-times"))


def test_survey_report_gives_a_fresh_ignored_path(tmp_path: Path, capsys) -> None:
    """R8: a path under `.sdlc/reports/`, made ignoring itself, with a number no file there has,
    and no report written."""
    root = _repo(tmp_path)
    assert sdlc.retro.cmd_survey_report(root) == 0
    first = json.loads(capsys.readouterr().out)["report"]
    assert first == f".sdlc/reports/survey-{date.today().isoformat()}-1.md"
    assert not (root / first).exists()
    assert (root / ".sdlc" / "reports" / ".gitignore").read_text(encoding="utf-8") == "*\n"
    (root / first).write_text("# Survey\n", encoding="utf-8")
    assert _git(root, "status", "--porcelain") == ""
    assert sdlc.retro.cmd_survey_report(root) == 0
    assert json.loads(capsys.readouterr().out)["report"] == first.replace("-1.md", "-2.md")


# ---------------------------------------------------------------- 692: holds and stalls


def test_holds_and_stalls_are_shared_over_the_lines_that_carry_them() -> None:
    """692: a line from before 692 is still split; `hold` and `stall` are each shared over the
    lines that carry them, by their report names, in the sentence and the table of shares, each
    with its count of changes."""
    old = {"lead": 100, "idle": 30, "idle_decide": 10, "idle_asked": 5, "idle_gate": 4,
           "idle_slot": 1, "idle_rest": 10}  # fmt: skip
    held = {"lead": 100, "idle": 40, "idle_decide": 2, "idle_asked": 2, "idle_pool": 0,
            "idle_memory": 0, "idle_gate": 2, "idle_slot": 0, "idle_hold": 20, "idle_stall": 10,
            "idle_rest": 4}  # fmt: skip
    stalled = {"lead": 100, "idle": 20, "idle_decide": 0, "idle_asked": 0, "idle_pool": 0,
               "idle_memory": 0, "idle_gate": 0, "idle_slot": 0, "idle_stall": 15,
               "idle_rest": 5}  # fmt: skip
    changes = [_led("001-a", 2, "factory", old), _led("002-b", 2, "factory", held),
               _led("003-c", 2, "factory", stalled)]  # fmt: skip
    lead = _views(changes)["lead"]
    assert lead["idle_causes"]["hold"] == {"share": 0.5, "changes": 1}
    assert lead["idle_causes"]["stall"] == {"share": 0.42, "changes": 2}
    assert lead["idle_causes"]["decide"]["changes"] == 3
    assert sdlc.retro.IDLE_NAMES["hold"] == "held on another change"
    assert sdlc.retro.IDLE_NAMES["stall"] == "a step nothing took"
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    text = sdlc.retro.render_report(template, {"process": _views(changes)})
    assert "held on another change 50% (of 1), a step nothing took 42% (of 2)" in text, text
    assert set(sdlc.retro.IDLE_NAMES) == set(sdlc.metrics.IDLE_CAUSES)


# ---------------------------------------------------------------- no base branch (833)


def _no_base(tmp_path: Path, config: str) -> Path:
    """A repo on `work`, never `main`, with no `origin/HEAD`, so no base branch is found: its
    `.sdlc/config.toml` `committed`, `uncommitted` beside one commit, or `bare`, with no commit."""
    root = tmp_path / "repo"
    (root / ".sdlc").mkdir(parents=True)
    (root / ".sdlc" / "config.toml").write_text("", encoding="utf-8")
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "work")
    if config != "bare":
        _git(root, "add", *(["-A"] if config == "committed" else ["README.md"]))
        _git(root, "commit", "-q", "-m", "init")
    return root


@pytest.mark.parametrize("config", ["committed", "uncommitted", "bare"])
@pytest.mark.parametrize("way", ["json", "report", "insights"])
def test_retro_runs_with_no_base_branch(tmp_path: Path, capsys, config: str, way: str) -> None:
    """833: `retro`, `--report` and `--insights` exit 0 where no base branch is found, its config
    committed or not, and each workaround count is null with its reason, never 0."""
    root = _no_base(tmp_path, config)
    assert sdlc.load_config(root)[0]["git"]["base"] is None
    code = sdlc.retro.cmd_retro(root, report=way == "report", insights=way == "insights")
    assert code == 0, capsys.readouterr()
    out = _workarounds(root)
    for kind in ("outside", "hand_record", "unknown", "restored"):
        assert out[kind]["count"] is None and out[kind]["missing_because"], (kind, out[kind])
