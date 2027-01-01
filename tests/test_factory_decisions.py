"""The decisions that are a person's: the ledger and a default's alternatives, the approver's
weighing, `ask`, an escalated change sent back (`restart`), a run upgraded to Tier 2, and
escalations that clear.

`factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo
on a change branch with its folder, as `/sdlc:intent` leaves one, so nothing here runs an agent.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from contextlib import suppress
from pathlib import Path

import in_process
import pytest
from factory_helpers import (
    EVIDENCE,
    FULL,
    LISTED,
    NAME,
    RECONSIDERED,
    UPGRADE_LINE,
    UPGRADE_Q,
    _build_report,
    _change,
    _escalated,
    _fields,
    _gate,
    _gate_config,
    _git,
    _head,
    _main_moves,
    _record,
    _restart,
    _review,
    _round,
    _run,
    _tier1_run,
    _touch,
    _upgraded,
    _verdicts,
    _verified,
    factory,
    needs_uv,
    said_calls,
    sdlc,
    slug_holding,
    unpathed,
)

# ---------------------------------------------------------------- decisions that are a person's


def test_decisions_reach_the_ledger_once_with_stable_ids(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _build_report(root, 1, "- DECISION: [blocking] Keep drafts 30 days or forever? Recommend 30.\n")
    _review(root, 1, "security", "VERDICT: PASS", "")
    review = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "security.md"
    review.write_text(review.read_text() + "- DECISION: [default] Log the draft id? Assuming no.\n")
    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert code == 0 and out["added"] == ["D1", "D2"]
    assert (out["pending"], out["assumed"]) == (["D1"], ["D2"])
    ledger = (root / ".sdlc" / "work" / NAME / "decisions.md").read_text(encoding="utf-8")
    assert "- [ ] D1 (builder round 1, blocking): Keep drafts 30 days" in ledger
    assert "- [ ] D2 (security round 1, default): Log the draft id?" in ledger
    assert _run(capsys, factory.cmd_decisions, root, "008")[1]["added"] == [], "never twice"


def test_a_blocking_decision_pauses_the_run_until_the_person_answers(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _build_report(root, 1, "- DECISION: [blocking] Keep drafts 30 days or forever?\n")
    _run(capsys, factory.cmd_decisions, root, "008")
    out = _verdicts(root, capsys)
    assert (out["next"], out["pending"]) == ("decide", ["D1"])
    ledger = root / ".sdlc" / "work" / NAME / "decisions.md"
    ledger.write_text(
        ledger.read_text().replace(
            "- [ ] D1 (builder round 1, blocking): Keep drafts 30 days or forever?",
            "- [x] D1 (builder round 1, blocking): Keep drafts 30 days or forever?"
            " → decided: 30 days",
        )
    )
    out = _verdicts(root, capsys)
    assert out["next"] == "review" and out["pending"] == []
    [d1] = factory.read_ledger(root / ".sdlc" / "work" / NAME)
    assert (d1["decided"], d1["answer"], d1["text"]) == (
        True, "30 days", "Keep drafts 30 days or forever?"
    )  # fmt: skip


def test_a_default_decision_lets_the_run_go_on_as_assumed(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _build_report(root, 1, "- DECISION: [default] Paginate at 50? Assuming 50.\n")
    _run(capsys, factory.cmd_decisions, root, "008")
    _round(root, 1)
    out = _verdicts(root, capsys)
    assert (out["next"], out["assumed"]) == ("approve", ["D1"])


def _ledger(root: Path) -> list[str]:
    return (
        (root / ".sdlc" / "work" / NAME / "decisions.md").read_text(encoding="utf-8").splitlines()
    )


def test_a_default_supersedes_an_earlier_one_once(tmp_path, capsys) -> None:
    """105 R5: a later default naming the one it replaces ticks that line, and only that line, as
    superseded; the new line keeps its own words; a rerun changes nothing."""
    root = _change(tmp_path)
    _build_report(root, 1, "- DECISION: [blocking] Keep drafts 30 days or forever?\n",
                  "- DECISION: [default] No badge on a shipped escalated card.\n")  # fmt: skip
    _review(root, 1, "code", "VERDICT: PASS")
    code_md = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "code.md"
    code_md.write_text(code_md.read_text() + "- DECISION: [default] Log the draft id? No.\n")
    assert _run(capsys, factory.cmd_decisions, root, "008")[1]["added"] == ["D1", "D2", "D3"]
    before = _ledger(root)
    _build_report(root, 2, "- DECISION: [default] (supersedes D2) Keep `was ESCALATE` on a card.\n")
    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert code == 0 and out["added"] == ["D4"] and out["superseded"] == ["D2"], out
    assert out["unmarked"] == [] and out["assumed"] == ["D3", "D4"], out
    after = _ledger(root)
    assert after[:-1] == [
        line + " → superseded by D4" if " D2 " in line else line for line in
        [ln.replace("- [ ] D2", "- [x] D2") for ln in before]
    ], "only D2's line changes"  # fmt: skip
    assert after[-1] == "- [ ] D4 (builder round 2, default): Keep `was ESCALATE` on a card."
    d2 = next(d for d in factory.read_ledger(root / ".sdlc" / "work" / NAME) if d["id"] == "D2")
    assert (d2["superseded_by"], d2["decided"], d2["open"], d2["answer"]) == (
        "D4",
        False,
        False,
        None,
    )
    assert d2["text"] == "No badge on a shipped escalated card."
    _run(capsys, factory.cmd_decisions, root, "008")
    assert _ledger(root) == after, "a rerun marks nothing twice"


def test_a_default_can_supersede_one_raised_in_the_same_pass(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _build_report(root, 1, "- DECISION: [default] Page at 50.\n",
                  "- DECISION: [default] (supersedes D1) Page at 100.\n")  # fmt: skip
    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert (out["added"], out["superseded"], out["assumed"]) == (["D1", "D2"], ["D1"], ["D2"])
    assert _ledger(root)[-2:] == [
        "- [x] D1 (builder round 1, default): Page at 50. → superseded by D2",
        "- [ ] D2 (builder round 1, default): Page at 100.",
    ]


@pytest.mark.parametrize(
    "case, earlier, target, why",
    [
        ("missing", [], "D9", "no D9"),
        ("blocking", ["- DECISION: [blocking] Keep 30 days?\n"], "D1", "not a default"),
        ("decided", ["- DECISION: [default] Page at 50.\n"], "D1", "decided"),
        (
            "superseded",
            [
                "- DECISION: [default] Page at 50.\n",
                "- DECISION: [default] (supersedes D1) Page at 100.\n",
            ],
            "D1",
            "already superseded",
        ),  # fmt: skip
        ("itself", ["- DECISION: [default] Page at 50.\n"], "D2", "itself"),
    ],
)
def test_a_supersede_that_can_t_apply_marks_nothing(tmp_path, capsys, case, earlier, target, why):
    """105 R6: the new default is added, unmarked and listed with why; no line is marked."""
    root = _change(tmp_path)
    _build_report(root, 1, *earlier)
    _run(capsys, factory.cmd_decisions, root, "008")
    if case == "decided":
        path = root / ".sdlc" / "work" / NAME / "decisions.md"
        text = path.read_text().replace("- [ ] D1", "- [x] D1").replace("50.", "50. → decided: 50")
        path.write_text(text)
    before = _ledger(root) if earlier else []
    new_id = f"D{len(earlier) + 1}"
    _build_report(root, 2, f"- DECISION: [default] ({'supersedes'} {target}) Page at 25.\n")
    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert code == 0 and out["added"] == [new_id] and out["superseded"] == [], out
    [unmarked] = out["unmarked"]
    assert (unmarked["id"], unmarked["supersedes"]) == (new_id, target)
    assert why in unmarked["why"], unmarked
    after = _ledger(root)
    assert after[: len(before)] == before, "no line is marked"
    assert after[-1] == f"- [ ] {new_id} (builder round 2, default): Page at 25."


def test_a_superseded_default_is_neither_assumed_nor_a_signal_nor_a_decision(
    tmp_path, capsys, monkeypatch
) -> None:
    """105 R7: only the default that replaced it is assumed; the landing sees no open decision once
    that one is decided, and `--decision` refuses the superseded id."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1, "- DECISION: [default] Page at 50.\n",
                  "- DECISION: [default] (supersedes D1) Page at 100.\n")  # fmt: skip
    _run(capsys, factory.cmd_decisions, root, "008")
    _round(root, 1)
    out = _verdicts(root, capsys)
    assert (out["next"], out["assumed"], out["pending"]) == ("approve", ["D2"], [])
    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    assert code == 1 and "D1 isn't a decided line" in out["refusals"][0], out

    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **kw: (0, {}, ""))
    cfg = factory.load_config(root)[0]
    open_signal = "decisions still open or assumed in decisions.md"
    assert open_signal in factory.landing.land_signals(folder, root, "READY", cfg)[0], (
        "D2 is assumed"
    )
    path = folder / "decisions.md"
    path.write_text(path.read_text().replace("- [ ] D2", "- [x] D2").replace(
        "Page at 100.", "Page at 100. → decided: 100"))  # fmt: skip
    assert open_signal not in factory.landing.land_signals(folder, root, "READY", cfg)[0], (
        "D1 isn't open"
    )
    assert factory.landing.land_parts(folder, {})["assumed"] == [], (
        "a superseded line isn't assumed"
    )


# ---------------------------------------------------------------- a default's alternatives


PAGING = (
    "- DECISION: [default] Page the drafts list at 50?\n"
    "  - OPTION: 50 — one screen's worth; long lists need a second page\n"
    "  - OPTION: 100 — fewer pages; a slower first paint\n"
    "  - WHY: the spec's list view shows 50\n"
)
PAGING_LEDGER = (
    "- [ ] D1 (builder round 1, default): Page the drafts list at 50?\n"
    "  - OPTION: 50 — one screen's worth; long lists need a second page\n"
    "  - OPTION: 100 — fewer pages; a slower first paint\n"
    "  - WHY: the spec's list view shows 50\n"
)


def _ledger_text(root: Path) -> str:
    return (root / ".sdlc" / "work" / NAME / "decisions.md").read_text(encoding="utf-8")


def test_a_defaults_alternatives_reach_the_ledger_under_its_line(tmp_path, capsys) -> None:
    """137 R1: the OPTION and WHY lines after a DECISION line are filed under its ledger line,
    indented two spaces, in the reply's order; the line after them is no part of it."""
    root = _change(tmp_path)
    _build_report(root, 1, PAGING, "Then the next slice.\n  - OPTION: stray — not a decision's\n")
    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert code == 0 and out["added"] == ["D1"] and out["bare"] == [], out
    assert _ledger_text(root) == "# Decisions\n\n" + PAGING_LEDGER
    [d1] = out["decisions"]
    assert d1["options"] == [
        {"option": "50", "notes": "one screen's worth; long lists need a second page"},
        {"option": "100", "notes": "fewer pages; a slower first paint"},
    ]
    assert d1["why"] == "the spec's list view shows 50"


def test_a_ledger_without_alternatives_reads_as_before(tmp_path) -> None:
    """137 R2: a ledger written before alternatives existed gives the same records, plus the new
    fields, empty."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [ ] D1 (builder round 1, default): Page at 50.\n"
        "- [x] D2 (code round 1, blocking): Keep 30 days? → decided: 30 days\n",
        encoding="utf-8",
    )
    assert factory.read_ledger(folder) == [
        {"id": "D1", "source": "builder round 1", "kind": "default", "text": "Page at 50.",
         "decided": False, "open": True, "answer": None, "superseded_by": None,
         "settled": None, "options": [], "why": None, "current": True, "decided_by": None,
         "version": None, "risk": None},
        {"id": "D2", "source": "code round 1", "kind": "blocking", "text": "Keep 30 days?",
         "decided": True, "open": False, "answer": "30 days", "superseded_by": None,
         "settled": None, "options": [], "why": None, "current": True, "decided_by": "person",
         "version": None, "risk": None},
    ]  # fmt: skip


REWORDED = (
    "- DECISION: [default] I reworded more than R7 and R9 list:\n"
    '  - "gate" meaning a yes became approval;\n'
    "  - NOTICE lists `agents/arbiter.md`.\n"
    "\n"
    "  Going ahead with all of it.\n"
    "  - OPTION: reword everywhere — one meaning per word; a larger diff\n"
    "  - OPTION: only the listed spots — a smaller diff; leaves the old meaning\n"
    "  - WHY: the intent's outcome\n"
    "Then the next slice.\n"
)
REWORDED_TEXT = (
    'I reworded more than R7 and R9 list: "gate" meaning a yes became approval; NOTICE lists '
    "`agents/arbiter.md`. Going ahead with all of it."
)
REWORDED_SUBS = (
    "  - OPTION: reword everywhere — one meaning per word; a larger diff\n"
    "  - OPTION: only the listed spots — a smaller diff; leaves the old meaning\n"
    "  - WHY: the intent's outcome\n"
)


def test_a_question_in_sub_bullets_keeps_every_line_and_its_options(tmp_path, capsys) -> None:
    """193 (bug 2026-11-19-79): the lines a DECISION's question continues in, indented under it,
    are folded into its ledger line, and the OPTION and WHY run after them is read."""
    root = _change(tmp_path)
    _build_report(root, 1, REWORDED)
    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert code == 0 and out["added"] == ["D1"] and out["bare"] == [], out
    assert _ledger_text(root) == (
        f"# Decisions\n\n- [ ] D1 (builder round 1, default): {REWORDED_TEXT}\n{REWORDED_SUBS}"
    )
    [d1] = factory.read_ledger(root / ".sdlc" / "work" / NAME)
    assert d1["text"] == REWORDED_TEXT and len(d1["options"]) == 2
    assert d1["why"] == "the intent's outcome"


def test_a_ledger_holding_a_question_s_first_line_is_matched(tmp_path, capsys) -> None:
    """193: a ledger written before continuations were read holds the first line alone; the same
    raise read again files nothing new, and fills the bare line's options once."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    first = "- [ ] D1 (builder round 1, default): I reworded more than R7 and R9 list:\n"
    (folder / "decisions.md").write_text("# Decisions\n\n" + first, encoding="utf-8")
    _build_report(root, 1, REWORDED)
    out = _run(capsys, factory.cmd_decisions, root, "008")[1]
    assert out["added"] == [] and out["bare"] == [], out
    assert _ledger_text(root) == "# Decisions\n\n" + first + REWORDED_SUBS
    _run(capsys, factory.cmd_decisions, root, "008")
    assert _ledger_text(root) == "# Decisions\n\n" + first + REWORDED_SUBS, "a rerun: no change"


def test_a_decision_reworded_with_the_same_alternatives_lands_once(tmp_path, capsys) -> None:
    """193 (nit 2026-11-20-1): a resumed agent rewording a decision it raised, with the same
    options and why from the same source, files nothing new."""
    root = _change(tmp_path)
    _build_report(root, 1, PAGING)
    assert _run(capsys, factory.cmd_decisions, root, "008")[1]["added"] == ["D1"]
    _build_report(root, 1, PAGING.replace("at 50?", "at 50, one screen?"))
    assert _run(capsys, factory.cmd_decisions, root, "008")[1]["added"] == []
    assert _ledger_text(root) == "# Decisions\n\n" + PAGING_LEDGER


@pytest.mark.parametrize(
    "rnd, again",
    [
        (2, PAGING.replace("at 50?", "at 50, one screen?")),
        (1, PAGING.replace("at 50?", "at 50 again?").replace("100 —", "25 —")),
        (1, PAGING.replace("[default] Page", "[blocking] Page").replace("at 50?", "at 50 or not?")),
    ],
    ids=["another-source", "other-alternatives", "another-kind"],
)
def test_a_decision_raised_again_otherwise_is_another(tmp_path, capsys, rnd, again) -> None:
    """193 (nit 2026-11-20-1; nit 2026-11-20-10, one case a test): reworded, from another round,
    with other alternatives or as another kind, it is another decision."""
    root = _change(tmp_path)
    _build_report(root, 1, PAGING)
    assert _run(capsys, factory.cmd_decisions, root, "008")[1]["added"] == ["D1"]
    _build_report(root, rnd, again)
    assert _run(capsys, factory.cmd_decisions, root, "008")[1]["added"] == ["D2"]


def test_options_fill_a_bare_line_once(tmp_path, capsys) -> None:
    """137 R3: a later raise of the same text with options fills a bare line; a line that has
    options never gets more; a rerun changes no byte."""
    root = _change(tmp_path)
    _build_report(root, 1, "- DECISION: [default] Page the drafts list at 50?\n")
    out = _run(capsys, factory.cmd_decisions, root, "008")[1]
    assert out["bare"] == ["D1"], out
    _build_report(root, 2, PAGING)
    _build_report(root, 3, PAGING.replace("100 —", "25 —"))
    assert _run(capsys, factory.cmd_decisions, root, "008")[1]["bare"] == []
    assert _ledger_text(root) == "# Decisions\n\n" + PAGING_LEDGER
    _run(capsys, factory.cmd_decisions, root, "008")
    assert _ledger_text(root) == "# Decisions\n\n" + PAGING_LEDGER, "a rerun changes nothing"


# ---------------------------------------------------------------- a question's reason (442)


@pytest.mark.parametrize(
    "head, kind, reason",
    [
        ("[blocking]", "blocking", None),
        ("[blocking: spec]", "blocking", "spec"),
        ("[blocking:spec]", "blocking", "spec"),
        ("[blocking :  Spec ]", "blocking", "spec"),
        ("[blocking: spec gap]", "blocking", "other"),
        ("[blocking: ]", "blocking", None),
        ("[default: POLICY]", "default", "policy"),
        ("[default] (supersedes D1)", "default", None),
        ("[default: scope] (supersedes D1)", "default", "scope"),
        ("[default:version] (supersedes D1)", "default", "version"),
        ("[default: spec gap] (supersedes D1)", "default", "other"),
        ("[default: ] (supersedes D1)", "default", None),
    ],
)
def test_a_raised_decision_reads_its_reason_in_every_shape(
    tmp_path, capsys, head, kind, reason
) -> None:
    """442 R1, R2: each shape of reason files one ledger line, of the bare form's kind and text,
    and the reason normalised: a listed word as itself, any other word `other`, none for empty."""
    root = _change(tmp_path)
    _build_report(root, 1, "- DECISION: [default] Page at 50.\n")
    _run(capsys, factory.cmd_decisions, root, "008")
    _build_report(root, 2, f"- DECISION: {head} Page at 25.\n")
    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert code == 0 and out["added"] == ["D2"], out
    lines = _ledger(root)
    at = lines.index(f"- [ ] D2 (builder round 2, {kind}): Page at 25.")
    assert lines[at + 1 :] == ([f"  - REASON: {reason}"] if reason else []), lines
    text = ("(supersedes D1) " if "supersedes" in head else "") + "Page at 25."
    raised = factory.raised_decisions(root / ".sdlc" / "work" / NAME)[-1]
    assert (raised[1], raised[2], raised[5], raised[6]) == (kind, text, text, reason)
    assert factory.normal_reason(None) is None and factory.normal_reason("  ") is None


REASONLESS = (
    "- DECISION: [blocking] Keep drafts 30 days or forever?\n"
    "  - OPTION: 30 days — within the limit\n"
    "  - OPTION: forever — nothing lost\n"
    "  - WHY: the spec's storage limit\n"
    "- DECISION: [default] Log the draft id? Assuming no.\n"
)


def test_a_reasonless_raise_files_the_ledger_it_did(tmp_path, capsys) -> None:
    """442 R3: a reply with no reason files exactly the bytes it filed before reasons were kept."""
    root = _change(tmp_path)
    _build_report(root, 1, REASONLESS, PAGING)
    _run(capsys, factory.cmd_decisions, root, "008")
    assert _ledger_text(root) == (
        "# Decisions\n\n"
        "- [ ] D1 (builder round 1, blocking): Keep drafts 30 days or forever?\n"
        "  - OPTION: 30 days — within the limit\n"
        "  - OPTION: forever — nothing lost\n"
        "  - WHY: the spec's storage limit\n"
        "- [ ] D2 (builder round 1, default): Log the draft id? Assuming no.\n"
        "- [ ] D3 (builder round 1, default): Page the drafts list at 50?\n"
        "  - OPTION: 50 — one screen's worth; long lists need a second page\n"
        "  - OPTION: 100 — fewer pages; a slower first paint\n"
        "  - WHY: the spec's list view shows 50\n"
    )


def test_a_reason_is_filed_last_under_its_line(tmp_path, capsys) -> None:
    """442 R3: a reason is one indented `- REASON:` line, after the line's OPTION and WHY run."""
    root = _change(tmp_path)
    _build_report(root, 1, PAGING.replace("[default]", "[default: spec]"))
    _run(capsys, factory.cmd_decisions, root, "008")
    assert _ledger_text(root) == "# Decisions\n\n" + PAGING_LEDGER + "  - REASON: spec\n"
    assert factory.run_records.QUESTION_REASON_RE.match("  - REASON: spec").group(1) == "spec"


def test_a_reason_is_filed_once_and_options_fill_above_it(tmp_path, capsys) -> None:
    """442 R4: a later raise already filed, a re-raise of an answered line and a rerun add, change
    or remove no reason line; options that fill a bare line go above its reason."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1, "- DECISION: [default: spec] Page the drafts list at 50?\n",
                  "- DECISION: [blocking: policy] Keep drafts forever?\n")  # fmt: skip
    _run(capsys, factory.cmd_decisions, root, "008")
    _build_report(root, 2, PAGING.replace("[default]", "[default: scope]"))
    out = _run(capsys, factory.cmd_decisions, root, "008")[1]
    assert out["added"] == [] and out["bare"] == [], out
    filled = (
        "# Decisions\n\n" + PAGING_LEDGER + "  - REASON: spec\n"
        "- [ ] D2 (builder round 1, blocking): Keep drafts forever?\n"
        "  - REASON: policy\n"
    )
    assert _ledger_text(root) == filled
    [d1, _] = factory.read_ledger(folder)
    assert len(d1["options"]) == 2 and d1["why"] == "the spec's list view shows 50"
    _run(capsys, factory.cmd_decisions, root, "008")
    assert _ledger_text(root) == filled, "a rerun changes nothing"
    answered = filled.replace("- [ ] D2", "- [x] D2").replace(
        "forever?\n", "forever? → decided: no\n"
    )
    (folder / "decisions.md").write_text(answered, encoding="utf-8")
    _build_report(root, 3, "- DECISION: [blocking: scope] Keep drafts forever?\n")
    out = _run(capsys, factory.cmd_decisions, root, "008")[1]
    assert out["added"] == [] and out["reraised"] == [{"id": "D2", "source": "builder round 3"}]
    assert _ledger_text(root) == answered


REASONED_LEDGER = (
    "# Decisions\n\n"
    "- [ ] D1 (builder round 1, default): Page at 50?\n"
    "  - OPTION: 50 — one screen\n"
    "  - OPTION: 100 — fewer pages\n"
    "  - WHY: the spec\n"
    "  - REASON: spec\n"
    "- [x] D2 (code round 2, blocking): Keep 30 days? → decided: 30 days\n"
    "  - REASON: policy\n"
    "- [x] D3 (builder round 1, default): Name it? → decided: the assumed default, confirmed when "
    "landing\n"
    "  - REASON: other\n"
    "- [ ] D4 (builder round 1, blocking): Upgrade?\n"
    "  - REASON: scope\n"
    "- [ ] D5 (security round 1, default): Log it?\n"
    "  - REASON: version\n"
    "- [ ] D6 (approver round 1, look): the screenshot\n"
)


def _reasonless(text: str) -> str:
    return "".join(x for x in text.splitlines(keepends=True) if "- REASON:" not in x)


def _files(folder: Path):
    """`show` and `listing` over `folder`, as the retrospective reads a change's commit."""

    def show(rel: str) -> str | None:
        path = folder / rel
        return path.read_text(encoding="utf-8") if path.is_file() else None

    return show, lambda rel: ""


def _open_by_text(folder: Path) -> dict:
    """`open_ledger()` with each line number, in a field or a problem, given as the text there,
    which a reason line moves."""
    lines = (folder / "decisions.md").read_text(encoding="utf-8").splitlines()
    found = sdlc.run_records.open_ledger(folder)
    problems = [re.sub(r"decisions\.md:(\d+)", lambda m: lines[int(m.group(1)) - 1], p)
                for p in found["problems"]]  # fmt: skip
    return {k: [d | {"line": lines[d["line"] - 1]} for d in v] for k, v in found.items()
            if k != "problems"} | {"problems": problems}  # fmt: skip


LEDGER_READERS = {
    "read_ledger": lambda folder: factory.read_ledger(folder),
    "factory sub_lines": lambda folder: [
        factory.run_records.sub_lines(lines[i + 1 :])
        for lines in [(folder / "decisions.md").read_text("utf-8").splitlines()]
        for i in range(len(lines))
        if factory.run_records.LEDGER_RE.match(lines[i])
    ],  # fmt: skip
    "records sub_lines": lambda folder: [
        sdlc.run_records.sub_lines(lines[i + 1 :])
        for lines in [(folder / "decisions.md").read_text("utf-8").splitlines()]
        for i in range(len(lines))
        if sdlc.run_records.LEDGER_RE.match(lines[i])
    ],  # fmt: skip
    "open_ledger": _open_by_text,
    "confirmed_defaults": lambda folder: sdlc.run_records.confirmed_defaults(folder),
    "run_counts": lambda folder: sdlc.run_records.run_counts(*_files(folder)),
    "autonomy_counts": lambda folder: {
        k: v
        for k, v in sdlc.run_records.autonomy_counts(*_files(folder)).items()
        if k != "asked_reasons"
    },  # fmt: skip
}


@pytest.mark.parametrize("reader", sorted(LEDGER_READERS))
def test_every_ledger_reader_ignores_a_reason_line(tmp_path, reader) -> None:
    """442 R5: each reader of the ledger reads one holding `- REASON:` lines as it reads the same
    ledger without them (the reason split itself aside, which is R7's)."""
    seen = []
    for name, text in (("with", REASONED_LEDGER), ("without", _reasonless(REASONED_LEDGER))):
        folder = tmp_path / name
        folder.mkdir()
        (folder / "decisions.md").write_text(text, encoding="utf-8")
        (folder / "decision.md").write_text("DECISION: READY\n\nFine.\n", encoding="utf-8")
        seen.append(LEDGER_READERS[reader](folder))
    assert seen[0] == seen[1]


def _under(text: str) -> list[tuple[str, str]]:
    """Each indented line of a ledger with the id of the `D` line it sits under."""
    found, owner = [], None
    for line in text.splitlines():
        if m := factory.run_records.LEDGER_RE.match(line):
            owner = m.group(2)
        elif line.startswith("  "):
            found.append((owner, line))
    return found


def test_a_tick_keeps_the_reason_under_its_line(tmp_path, capsys, monkeypatch) -> None:
    """442 R5: `answer` (autopilot's), `decisions`' supersede and settle marks and ship's
    `--confirmed` tick rewrite the `D` line alone, each reason line staying under its own."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    path = folder / "decisions.md"
    path.write_text(REASONED_LEDGER, encoding="utf-8")
    before = _under(REASONED_LEDGER)
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    assert _run(capsys, factory.cmd_answer, root, "008", "D1", "autopilot")[0] == 0
    assert _under(path.read_text("utf-8")) == before
    assert "- [x] D1 (builder round 1, default): Page at 50? → decided by autopilot:" in (
        path.read_text("utf-8")
    )
    path.write_text(REASONED_LEDGER, encoding="utf-8")
    _build_report(root, 2, "- DECISION: [default: scope] (supersedes D5) Log it at debug?\n")
    _decision(root, "- SETTLED: D1: the spec's R4\n", head="DECISION: READY")
    out = _run(capsys, factory.cmd_decisions, root, "008")[1]
    assert (out["superseded"], out["settled"]) == (["D5"], ["D1"]), out
    text = path.read_text("utf-8")
    assert "D5 (security round 1, default): Log it? → superseded by D7" in text
    assert _under(text) == [*before, ("D7", "  - REASON: scope")]
    path.write_text(REASONED_LEDGER, encoding="utf-8")
    sdlc._tick_confirmed(folder, sdlc.run_records.open_ledger(folder), ["D1", "D5"])
    text = path.read_text("utf-8")
    assert _under(text) == before and text.count(" → decided: the assumed default") == 3


def _reasoned_run(root: Path, reasons: bool) -> None:
    """A run's replies, from a builder and two reviewers, with or without reasons."""

    def raised(head: str, reason: str) -> str:
        return head.replace("]", f": {reason}]", 1) if reasons else head

    _build_report(root, 1, raised(PAGING, "spec"),
                  raised("- DECISION: [blocking] Keep drafts forever?\n", "policy"))  # fmt: skip
    _round(root, 1)
    code_md = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "code.md"
    code_md.write_text(code_md.read_text() + raised("- DECISION: [default] Log it?\n", "scope"))


def test_a_reason_changes_no_stop_hold_or_signal(tmp_path, capsys, monkeypatch) -> None:
    """442 R6: a run whose replies carry reasons and the same run without them give equal
    `decisions` JSON, `verdicts` and landing signals."""
    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **kw: (0, {}, ""))
    keys = ("added", "pending", "assumed", "bare", "reraised", "superseded", "decisions")
    seen = []
    for name, reasons in (("with", True), ("without", False)):
        root = _change(tmp_path / name)
        _reasoned_run(root, reasons)
        out = _run(capsys, factory.cmd_decisions, root, "008")[1]
        # The two repos' commits differ by the second they were made in, so `head` is left out.
        verdicts = {k: v for k, v in _verdicts(root, capsys).items() if k != "head"}
        folder = root / ".sdlc" / "work" / NAME
        cfg = factory.load_config(root)[0]
        signals = factory.landing.land_signals(folder, root, "READY", cfg)
        seen.append(([out[k] for k in keys], verdicts, signals))
    assert "  - REASON: spec" in _ledger_text(tmp_path / "with" / "repo")
    assert "- REASON:" not in _ledger_text(tmp_path / "without" / "repo")
    assert seen[0] == seen[1]


# ---------------------------------------------------------------- the approver weighs defaults


def _decision(root: Path, *lines: str, head: str = "DECISION: ESCALATE") -> None:
    path = root / ".sdlc" / "work" / NAME / "decision.md"
    path.write_text(head + "\n\nWhy.\n\n" + "".join(lines), encoding="utf-8")


def test_the_approver_settles_one_default_and_escalates_another(tmp_path, capsys) -> None:
    """137 R6: a SETTLED default is ticked as the approver's, its sub-lines kept; an ESCALATED one
    stays open, its options filed from the approver's reply; `decision.md` is never edited."""
    root = _change(tmp_path)
    _build_report(root, 1, PAGING, "- DECISION: [default] Log the draft id? Assuming no.\n")
    _run(capsys, factory.cmd_decisions, root, "008")
    _decision(
        root,
        "- SETTLED: D1: spec R4 shows 50 a page\n",
        "- ESCALATED: D2: logging is a policy call\n",
        "  - OPTION: no — nothing to leak; harder to trace\n",
        "  - OPTION: yes — easy to trace; the id is personal data\n",
        "  - WHY: the safer default\n",
    )
    shown = (root / ".sdlc" / "work" / NAME / "decision.md").read_bytes()
    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert code == 0 and out["settled"] == ["D1"] and out["unsettled"] == [], out
    assert out["assumed"] == ["D2"] and out["bare"] == [], out
    assert _ledger_text(root).splitlines()[2:] == [
        "- [x] D1 (builder round 1, default): Page the drafts list at 50?"
        " → settled by the approver: spec R4 shows 50 a page",
        *PAGING_LEDGER.splitlines()[1:],
        "- [ ] D2 (builder round 1, default): Log the draft id? Assuming no.",
        "  - OPTION: no — nothing to leak; harder to trace",
        "  - OPTION: yes — easy to trace; the id is personal data",
        "  - WHY: the safer default",
    ]
    assert (root / ".sdlc" / "work" / NAME / "decision.md").read_bytes() == shown
    before = _ledger_text(root)
    again = _run(capsys, factory.cmd_decisions, root, "008")[1]
    assert (again["settled"], again["unsettled"]) == ([], []), again
    assert _ledger_text(root) == before, "a rerun changes nothing"


@pytest.mark.parametrize("case", ["blocking", "decided", "superseded", "unknown", "twice"])
def test_a_settle_that_cant_apply_marks_nothing(tmp_path, capsys, case) -> None:
    """137 R6: the approver never settles a blocking, decided, superseded or unknown line; the
    second of two settles for one id is refused; each refusal is listed with why."""
    root = _change(tmp_path)
    _build_report(root, 1, "- DECISION: [blocking] Keep drafts 30 days?\n",
                  "- DECISION: [default] Page at 50.\n",
                  "- DECISION: [default] (supersedes D2) Page at 100.\n",
                  "- DECISION: [default] Log the draft id?\n")  # fmt: skip
    _run(capsys, factory.cmd_decisions, root, "008")
    path = root / ".sdlc" / "work" / NAME / "decisions.md"
    path.write_text(path.read_text().replace("- [ ] D4", "- [x] D4").replace(
        "draft id?", "draft id? → decided: no"))  # fmt: skip
    target = {"blocking": "D1", "decided": "D4", "superseded": "D2", "unknown": "D9"}.get(
        case, "D3"
    )
    lines = [f"- SETTLED: {target}: the spec says so\n"]
    if case == "twice":
        lines.insert(0, "- ESCALATED: D3: the person's call\n")
    before = _ledger_text(root)
    _decision(root, *lines)
    out = _run(capsys, factory.cmd_decisions, root, "008")[1]
    assert out["settled"] == [] and _ledger_text(root) == before, out
    [refused] = out["unsettled"]
    assert refused["id"] == target and refused["why"], refused


def test_a_settled_default_is_not_the_persons_word(tmp_path, capsys) -> None:
    """137 R7: a settled line is neither open nor decided: `verdicts` doesn't count it assumed,
    `--decision` refuses it, and it is never an upgrade answer."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1, "- DECISION: [default] Page at 50.\n")
    _run(capsys, factory.cmd_decisions, root, "008")
    _round(root, 1)
    _decision(root, "- SETTLED: D1: upgrade to Tier 2: the spec says 50\n", head="DECISION: READY")
    _run(capsys, factory.cmd_decisions, root, "008")
    [d1] = factory.read_ledger(folder)
    assert (d1["settled"], d1["decided"], d1["open"], d1["answer"]) == (
        "upgrade to Tier 2: the spec says 50", False, False, None
    )  # fmt: skip
    assert _verdicts(root, capsys)["assumed"] == []
    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    assert code == 1 and "D1 isn't a decided line" in out["refusals"][0], out
    assert factory.upgrade_answer([d1 | {"kind": "blocking"}]) is None


def test_the_approver_is_asked_to_weigh_each_open_default(tmp_path, capsys) -> None:
    """137 R5: the approve prompt names every open default by id, and both line shapes."""
    root = _change(tmp_path)
    _build_report(root, 1, PAGING, "- DECISION: [default] Log the draft id?\n",
                  "- DECISION: [blocking] Keep drafts 30 days?\n")  # fmt: skip
    _run(capsys, factory.cmd_decisions, root, "008")
    path = root / ".sdlc" / "work" / NAME / "decisions.md"
    path.write_text(path.read_text().replace("- [ ] D3", "- [x] D3").replace(
        "30 days?", "30 days? → decided: 30"))  # fmt: skip
    _round(root, 1)
    state, _ = factory.run_state.loop_state(root, "008", None)
    assert state["next"] == "approve", state
    prompt, target, _ = factory._task(root, root / ".sdlc" / "work" / NAME, state, "approve",
                                      "approver", None)  # fmt: skip
    assert target.name == "decision.md"
    assert "D1, D2" in prompt and "D3" not in prompt, prompt
    assert "- SETTLED: D<n>: " in prompt and "- ESCALATED: D<n>: " in prompt, prompt
    assert "no options yet: D2." in prompt, prompt


# ---------------------------------------------------------------- defaults carried to the landing


LOG_ID = "- DECISION: [default] Log the draft id? Assuming no.\n"


def test_a_confirm_line_leaves_the_default_open(tmp_path, capsys) -> None:
    """202 R2: a CONFIRM line is read apart and never marks the ledger: D2 stays `- [ ]` and
    assumed, never settled; a SETTLED beside it still ticks D1."""
    root = _change(tmp_path)
    _build_report(root, 1, PAGING, LOG_ID)
    _run(capsys, factory.cmd_decisions, root, "008")
    _decision(root, "- SETTLED: D1: spec R4 shows 50 a page\n",
              "- CONFIRM: D2: assumed no logging; the person's yes at the landing is enough\n",
              head="DECISION: READY")  # fmt: skip
    folder = root / ".sdlc" / "work" / NAME
    _, _, confirms = factory.approver_weighing(folder)
    assert confirms == {"D2": "assumed no logging; the person's yes at the landing is enough"}, (
        confirms
    )
    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert code == 0 and out["settled"] == ["D1"] and out["unsettled"] == [], out
    assert out["assumed"] == ["D2"], out
    assert "- [ ] D2 (builder round 1, default): Log the draft id?" in _ledger_text(root)
    assert "D2" not in [d["id"] for d in factory.read_ledger(folder) if d["settled"]]


def test_a_confirm_and_an_escalated_line_are_named_twice(tmp_path, capsys) -> None:
    """202 R2: an id given two of SETTLED, ESCALATED and CONFIRM is named twice, and marks
    nothing."""
    root = _change(tmp_path)
    _build_report(root, 1, PAGING, LOG_ID)
    _run(capsys, factory.cmd_decisions, root, "008")
    before = _ledger_text(root)
    _decision(root, "- CONFIRM: D1: 50 a page\n", "- SETTLED: D1: spec R4\n",
              "- CONFIRM: D2: no logging\n", "- ESCALATED: D2: the person's call\n")  # fmt: skip
    out = _run(capsys, factory.cmd_decisions, root, "008")[1]
    assert out["settled"] == [] and _ledger_text(root) == before, out
    assert sorted(u["id"] for u in out["unsettled"]) == ["D1", "D2"], out
    assert all("named twice" in u["why"] for u in out["unsettled"]), out


def _carried(tmp_path: Path, capsys, *lines: str, head: str = "DECISION: READY",
             config: str | None = None) -> Path:  # fmt: skip
    """A change one round in, its default D1 open, the approver's decision `head` with `lines`."""
    root = _change(tmp_path, config=config)
    _build_report(root, 1, PAGING)
    _run(capsys, factory.cmd_decisions, root, "008")
    _round(root, 1)
    _decision(root, *lines, "\n- IMPACT: minor — a test change\n", head=head)
    _run(capsys, factory.cmd_decisions, root, "008")
    return root


@pytest.mark.parametrize("case", ["unlined", "escalated", "settled"])
def test_ready_with_an_uncarried_default_is_mended(tmp_path, capsys, case) -> None:
    """202 R3: a READY resting on an open default it may not carry (no CONFIRM line, or an
    ESCALATED one) is a stop the approver mends, each id named with why. 235 R1: a default
    SETTLED but still open (`decisions` never ticked it) says so, not "no `- CONFIRM:` line"."""
    line = {"unlined": "", "settled": "", "escalated": "- ESCALATED: D1: the person's call\n"}[case]
    root = _carried(tmp_path, capsys, line)
    folder = root / ".sdlc" / "work" / NAME
    if case == "settled":
        # Written after `_carried()` ran `decisions`, so the ledger never ticks D1.
        with (folder / "decision.md").open("a", encoding="utf-8", newline="\n") as f:
            f.write("- SETTLED: D1: spec R4 shows 50 a page\n")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
    [problem] = [p for p in out["problems"] if p.startswith(factory.UNCARRIED)]
    why = {"unlined": "no `- CONFIRM:`", "escalated": "ESCALATED", "settled": "SETTLED"}[case]
    assert "D1" in problem and why in problem, problem
    if case == "settled":
        assert "no `- CONFIRM:` line" not in problem, problem


CONFIRM_D1 = "- CONFIRM: D1: 50 a page; the landing's yes is enough\n"


def _sensitive_and_closing(tmp_path: Path, capsys) -> tuple[Path, Path]:
    """Change 008 touching `src/secret/key.py`, a sensitive path under `LISTED`, and closing #12,
    one round in with D1, the builder's paging default, open, and no decision yet."""
    root = _change(tmp_path, config=LISTED)
    _touch(root, "src/secret/key.py")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "touch")
    folder = _closing(root, "[12]")
    assert factory.landing.intent_closes(folder) == "[12]", "the fixture must take the line"
    _build_report(root, 1, PAGING)
    _run(capsys, factory.cmd_decisions, root, "008")
    _round(root, 1)
    # A deep run's docs reviewer joins it.
    _review(root, 1, "docs", "VERDICT: PASS")
    return root, folder


def test_a_confirm_on_a_sensitive_change_is_carried(tmp_path, capsys) -> None:
    """693 R2: a READY whose open default has one `- CONFIRM:` line, on a change that touches a
    sensitive path and closes an issue, is carried: the build follows it, so nothing is mended."""
    root, _ = _sensitive_and_closing(tmp_path, capsys)
    _decision(root, CONFIRM_D1, "\n- IMPACT: minor — a test change\n", head="DECISION: READY")
    _run(capsys, factory.cmd_decisions, root, "008")
    out = _verdicts(root, capsys)
    assert out["sensitive"] == ["src/secret/key.py"], out
    assert not [p for p in out["problems"] if p.startswith(factory.UNCARRIED)], out["problems"]
    assert out["next"] != "stop" and out["mend"] == [], out


def test_weigh_offers_confirm_on_a_sensitive_change_that_closes_an_issue(tmp_path, capsys) -> None:
    """693 R1: the approve prompt for a change touching a sensitive path and closing an issue
    offers `- CONFIRM:` as on any change: `common.md`'s `weigh` part, never a bar on it."""
    root, folder = _sensitive_and_closing(tmp_path, capsys)
    state, _ = factory.run_state.loop_state(root, "008", None)
    assert state["next"] == "approve" and state["sensitive"], state
    prompt, _, _ = factory._task(root, folder, state, "approve", "approver", None)
    weigh = factory.prompt_part("common", "weigh", ids="D1")
    assert weigh in prompt, prompt
    assert "None may be carried" not in prompt and "closes an issue (closes:" not in prompt


REDACT = "- DECISION: [default] Redact the draft id in the log? Assuming yes, add it.\n"


def _reviewers_default(tmp_path: Path, capsys, *lines: str) -> tuple[Path, Path]:
    """Change 008 one round in, D1 the builder's paging default and D2 the security reviewer's
    default from round 1, which no later builder report says it built; the approver's READY
    holds `lines`."""
    root = _change(tmp_path)
    _build_report(root, 1, PAGING)
    _round(root, 1)
    review = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "security.md"
    review.write_text(review.read_text(encoding="utf-8") + REDACT, encoding="utf-8")
    _run(capsys, factory.cmd_decisions, root, "008")
    folder = root / ".sdlc" / "work" / NAME
    assert [u["id"] for u in factory.unfollowed_defaults(root, folder)] == ["D2"]
    _decision(root, *lines, "\n- IMPACT: minor — a test change\n", head="DECISION: READY")
    return root, folder


def test_the_approve_prompt_names_each_unfollowed_default(tmp_path, capsys) -> None:
    """693 R5: the approve prompt names each default the build doesn't follow yet in the
    `weigh-unfollowed` part, by id, and tells the approver to escalate it."""
    root, folder = _reviewers_default(tmp_path, capsys)
    (folder / "decision.md").unlink()
    state, _ = factory.run_state.loop_state(root, "008", None)
    assert state["next"] == "approve", state
    prompt, _, _ = factory._task(root, folder, state, "approve", "approver", None)
    part = factory.prompt_part(
        "common", "weigh-unfollowed",
        defaults="D2 (security round 1): Redact the draft id in the log? Assuming yes, add it.",
    )  # fmt: skip
    assert part in prompt, prompt
    assert "ESCALATED" in part


def test_a_confirm_for_an_unfollowed_default_is_uncarried(tmp_path, capsys) -> None:
    """693 R6: a READY's `- CONFIRM:` for a default the build doesn't follow yet leaves it
    uncarried, with why, and the approver gets its one mend."""
    root, _ = _reviewers_default(
        tmp_path, capsys, CONFIRM_D1, "- CONFIRM: D2: redacted; the landing's yes is enough\n"
    )
    _run(capsys, factory.cmd_decisions, root, "008")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
    [problem] = [p for p in out["problems"] if p.startswith(factory.UNCARRIED)]
    assert problem == factory.run_state.uncarried_text("D2", "the build doesn't follow it yet")


def test_a_settled_line_for_an_unfollowed_default_ticks_nothing(tmp_path, capsys) -> None:
    """693 R6: the approver's `- SETTLED:` for a default the build doesn't follow yet ticks
    nothing: it is listed in `unsettled`, with why."""
    root, folder = _reviewers_default(
        tmp_path, capsys, "- SETTLED: D1: spec R4\n", "- SETTLED: D2: the spec says redact\n"
    )
    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert code == 0 and out["settled"] == ["D1"], out
    assert out["unsettled"] == [{"id": "D2", "why": "the build doesn't follow it yet"}], out
    assert "- [ ] D2 (security round 1, default)" in _ledger_text(root)


def _closes_rows(root: Path) -> list[dict]:
    """The records ledger's `closes` rows."""
    ledger = factory._slot_dir(root) / factory.run_records.RECORDS_LEDGER
    lines = ledger.read_text(encoding="utf-8").splitlines() if ledger.is_file() else []
    return [row for row in map(json.loads, lines) if "closes" in row]


def _closing(root: Path, value: str | None) -> Path:
    """Change 008's folder, its intent's `closes:` set to `value`, or taken out with None."""
    intent = root / ".sdlc" / "work" / NAME / "intent.md"
    text = re.sub(r"^closes:.*\n", "", intent.read_text(encoding="utf-8"), flags=re.M)
    if value is not None:
        text = text.replace("idea:", f"closes: {value}\nidea:")
    intent.write_text(text, encoding="utf-8")
    return intent.parent


def test_closes_recorded_at_start_outlives_an_edit(tmp_path, capsys) -> None:
    """219: `start` records the intent's `closes:` in the ledger once, and what the change closes
    is the union of that and the working copy: a build that drops it still can't land without
    the `issue` signal; one that adds an issue adds it."""
    root = _change(tmp_path)
    folder = _closing(root, "[12]")
    assert _run(capsys, factory.cmd_start, root, "008", "build")[0] == 0
    assert _closes_rows(root) == [{"change": NAME, "closes": "[12]"}]
    assert _run(capsys, factory.cmd_start, root, "008", "build")[0] == 0
    assert len(_closes_rows(root)) == 1, "once, not once a start"
    _closing(root, None)
    assert factory.landing.intent_closes(folder) == "[12]"
    cfg = factory.load_config(root)[0]
    kinds: list[str] = []
    signals, _ = factory.landing.land_signals(folder, root, "READY", cfg, pre={}, kinds=kinds)
    assert "came from a public issue (closes:)" in signals and "issue" in kinds, signals
    _closing(root, "[12, 15]")
    assert factory.landing.intent_closes(folder) == "[12, 15]", "the working copy's text, as today"
    _closing(root, "[15]")
    assert factory.landing.intent_closes(folder) == "[12, 15]", (
        "a build adds an issue, never drops one"
    )


def test_a_change_closing_nothing_records_nothing(tmp_path, capsys) -> None:
    """219: no `closes:`, no ledger line, and nothing closed, as before."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    assert _run(capsys, factory.cmd_start, root, "008", "build")[0] == 0
    assert _closes_rows(root) == [] and factory.landing.intent_closes(folder) is None
    cfg = factory.load_config(root)[0]
    signals, _ = factory.landing.land_signals(folder, root, "READY", cfg, pre={})
    assert "came from a public issue (closes:)" not in signals, signals


def test_an_agent_run_records_closes_without_start(tmp_path, capsys, claude) -> None:
    """219: autopilot never runs `start`, so an agent's run records `closes:` before it runs."""
    root = _change(tmp_path)
    folder = _closing(root, "[12]")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    assert _closes_rows(root) == [{"change": NAME, "closes": "[12]"}]
    _closing(root, None)
    assert factory.landing.intent_closes(folder) == "[12]"


def test_an_agent_run_records_a_filed_own_issue_without_start(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """585 R11 (round 2): autopilot never runs `start`, so an agent's run records the change's
    own issue someone filed (`record_filed_issue()`) beside `closes:`, before it runs."""
    root = _change(tmp_path)
    asked: list[str] = []
    monkeypatch.setattr(factory, "record_filed_issue", lambda r, f: asked.append(f.name))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    assert asked == [NAME], asked


def test_a_confirmed_default_on_a_plain_change_is_done(tmp_path, capsys) -> None:
    """202 R3: a CONFIRM the change may give leaves the run done, READY."""
    root = _carried(tmp_path, capsys, "- CONFIRM: D1: 50 a page; the landing's yes is enough\n")
    out = _verdicts(root, capsys)
    assert (out["next"], out["decision"], out["assumed"]) == ("done", "READY", ["D1"]), out


def test_a_second_uncarried_ready_is_a_reask(tmp_path, capsys, claude, monkeypatch) -> None:
    """202 R3: the approver is asked again once a round, by the `confirm` part naming each id; a
    second READY still resting on it is a stop that asks it afresh (264), never a rerun."""
    root = _carried(tmp_path, capsys, "")
    folder = root / ".sdlc" / "work" / NAME
    (folder / "runs").mkdir()
    (folder / "runs" / "approver.sessions").write_text("s-a\n", encoding="utf-8")
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "DECISION: READY\n\nStill fine.")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "approver", None)
    assert code == 0, out
    told = claude()[-1]["argv"][1]
    assert "may not carry to the landing: D1: no `- CONFIRM:` line" in told, told
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "reask", []), out


def test_confirm_on_an_escalate_still_needs_deciding(tmp_path, capsys) -> None:
    """202 R5: on an ESCALATE a CONFIRMed default is an open default to decide, as before: the
    run is done, `ask` lists it, and core's needs still confirm it at /sdlc-factory:decide."""
    root = _carried(tmp_path, capsys, "- CONFIRM: D1: 50 a page\n",
                    head="DECISION: ESCALATE")  # fmt: skip
    out = _verdicts(root, capsys)
    assert (out["next"], out["problems"], out["assumed"]) == ("done", [], ["D1"]), out
    folder = root / ".sdlc" / "work" / NAME
    found = sdlc.run_records.reading(folder)
    rec = {"id": "008", "stage": "test", "problems": []}
    rec |= {k: found[k] for k in ("decision", "assumed", "ledger_lines")}
    rec["needs"] = sdlc.needs_of(rec)
    assert rec["needs"] == ["confirm 1 default"], rec
    assert sdlc.decide_step(rec) == "/sdlc-factory:decide 008"


@pytest.mark.parametrize("answer", ["kept", "changed"])
def test_decide_answers_a_ready_changes_carried_defaults(tmp_path, capsys, answer) -> None:
    """202 R10, 693 R10, R11: `ask` lists a READY change's carried default apart, in `carried`,
    with the approver's CONFIRM reason, never as an item; `--take` puts it back among the items
    with that reason (`confirm`), never as escalated; the kept default answered means ship, any
    other rebuild, then, 456 R3, `/sdlc-factory:build`."""
    root = _carried(tmp_path, capsys, "- CONFIRM: D1: 50 a page; the landing's yes is enough\n")
    intent = root / ".sdlc" / "work" / NAME / "intent.md"
    intent.write_text(intent.read_text().replace("stage: design", "stage: test"))
    code, out = _run(capsys, factory.cmd_ask, root, "008", None)
    assert code == 0 and out["decision"] == "READY" and out["items"] == [], out
    carried = {"id": "D1", "text": "Page the drafts list at 50?", "default": "50",
               "reason": "50 a page; the landing's yes is enough"}  # fmt: skip
    assert out["carried"] == [carried], out
    code, out = _run(capsys, factory.cmd_ask, root, "008", None, "D1")
    [item] = out["items"]
    assert (item["id"], item["escalated"]) == ("D1", None), item
    assert item["confirm"] == "50 a page; the landing's yes is enough", item
    assert [o["option"] for o in item["options"]] == ["50", "100"], item
    words = factory.run_records.KEPT_ANSWER if answer == "kept" else "100 a page"
    path = root / ".sdlc" / "work" / NAME / "decisions.md"
    path.write_text(path.read_text().replace("- [ ] D1", "- [x] D1").replace(
        "at 50?", f"at 50? → decided: {words}"))  # fmt: skip
    code, out = _run(capsys, factory.cmd_ask, root, "008", "D1")
    assert code == 0, out
    if answer == "kept":
        assert out["next"] == "ship", out
    else:
        assert (out["next"], out["then"]) == ("rebuild", "/sdlc-factory:build 008"), out


def test_a_change_whose_only_open_line_is_carried_says_ship(tmp_path, capsys) -> None:
    """693 R10: a READY whose one open default is carried gives no item for it, and `--answered`
    never says `decide`: the landing's yes confirms it."""
    root = _carried(tmp_path, capsys, CONFIRM_D1)
    folder = root / ".sdlc" / "work" / NAME
    _write_ledger(root, PAGING_LEDGER + "- [ ] D2 (builder round 1, blocking): Keep drafts?\n")
    intent = folder / "intent.md"
    intent.write_text(intent.read_text().replace("stage: design", "stage: test"))
    _answer(root, "D2", "30 days")
    _build_report(root, 2, "- BUILT: D2: kept 30 days\n")
    code, out = _run(capsys, factory.cmd_ask, root, "008", "D2")
    assert code == 0 and out["items"] == [] and [c["id"] for c in out["carried"]] == ["D1"], out
    assert out["next"] == "ship", out


def test_an_unfollowed_confirm_stays_an_item(tmp_path, capsys) -> None:
    """693 R10: a carried default the build doesn't follow yet is never carried: it stays an item
    for the person to decide."""
    root, folder = _reviewers_default(
        tmp_path, capsys, CONFIRM_D1, "- CONFIRM: D2: redacted; the landing's yes is enough\n"
    )
    _run(capsys, factory.cmd_decisions, root, "008")
    intent = folder / "intent.md"
    intent.write_text(intent.read_text().replace("stage: design", "stage: test"))
    code, out = _run(capsys, factory.cmd_ask, root, "008", None)
    assert [i["id"] for i in out["items"]] == ["D2"], out
    assert [c["id"] for c in out["carried"]] == ["D1"], out


TAKEN_LEDGER = (
    "- [x] D1 (builder round 1, default): Page at 50? → settled by the approver: spec R4\n"
    "  - OPTION: 50 — one screen\n"
    "  - OPTION: 100 — fewer pages\n"
    "  - WHY: the spec shows 50\n"
    "- [ ] D2 (builder round 1, default): Log the id?\n"
    "- [ ] D3 (builder round 1, default): Sort by date?\n"
    "- [x] D4 (builder round 1, default): Trim it? → decided: no\n"
    "- [x] D5 (builder round 1, default): Cap it? → superseded by D2\n"
    "- [ ] D6 (approver round 1, look): the copy reads flat\n"
    "- [ ] D7 (code round 1, finding): the spec's R2 is wrong\n"
)


def _taken(tmp_path: Path) -> Path:
    """Change 008 at `stage: test` on a READY, its ledger `TAKEN_LEDGER`, D2 carried."""
    root = _change(tmp_path, stage="test")
    _write_ledger(root, TAKEN_LEDGER)
    _decision(root, "- CONFIRM: D2: no logging; the yes is enough\n", head="DECISION: READY")
    return root


def test_ask_takes_a_settled_or_carried_call_back(tmp_path, capsys) -> None:
    """693 R11: `--take` puts each named settled or carried default back among the items: a
    settled one as a `default` with its `settled` reason, a carried one with its `confirm`
    reason, each with its options, the default first."""
    root = _taken(tmp_path)
    code, out = _run(capsys, factory.cmd_ask, root, "008", None, "D1,D2")
    assert code == 0, out
    by = {i["id"]: i for i in out["items"]}
    assert set(by) == {"D1", "D2", "D3", "D7"}, out
    assert (by["D1"]["kind"], by["D1"]["settled"]) == ("default", "spec R4"), by["D1"]
    assert [o["option"] for o in by["D1"]["options"]] == ["50", "100"], by["D1"]
    assert by["D2"]["confirm"] == "no logging; the yes is enough", by["D2"]
    assert [i["id"] for i in out["items"]] == ["D1", "D2", "D3", "D7"], "in id order"
    assert [c["id"] for c in out["carried"]] == [], "a taken line is no longer carried"
    assert [s["id"] for s in out["settled"]] == [], "a taken line is no longer settled"


@pytest.mark.parametrize(
    ("ident", "why"),
    [
        ("D3", "open but not carried"),
        ("D4", "decided"),
        ("D5", "superseded"),
        ("D6", "a look"),
        ("D7", "a finding"),
        ("D9", "no D9"),
    ],
)
def test_ask_refuses_to_take_any_other_line(tmp_path, capsys, ident, why) -> None:
    """693 R11: `--take` names only a settled or a carried default: an open line not carried, a
    decided one, a superseded one, a look, a finding or an unknown id is refused, saying which."""
    root = _taken(tmp_path)
    code, out = _run(capsys, factory.cmd_ask, root, "008", None, ident)
    assert code == 1 and ident in out["refusals"][0] and why in out["refusals"][0], out


# ---------------------------------------------------------------- what the person decides (ask)


def _weighed(tmp_path: Path, capsys, stage: str = "test") -> Path:
    """A change the approver escalated with one default settled and one escalated, and a reviewer's
    blocking line still open."""
    root = _change(tmp_path, stage=stage)
    _build_report(root, 1, PAGING, "- DECISION: [default] Log the draft id? Assuming no.\n")
    _review(root, 1, "security", "VERDICT: PASS")
    review = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "security.md"
    review.write_text(review.read_text() + "- DECISION: [blocking] Keep drafts 30 days?\n")
    _run(capsys, factory.cmd_decisions, root, "008")
    _decision(root, "- ESCALATED: D1: the page size is the product's call\n",
              "- SETTLED: D2: spec R4 forbids logging ids\n")  # fmt: skip
    _run(capsys, factory.cmd_decisions, root, "008")
    return root


def _tree_bytes(root: Path) -> dict[str, bytes]:
    folder = root / ".sdlc" / "work" / NAME
    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*")
            if p.is_file()}  # fmt: skip


def test_ask_lists_open_items_with_their_background_and_writes_nothing(tmp_path, capsys) -> None:
    """137 R13: every open line in id order with where it came from, its options and the
    approver's reason; the settled ones apart; no byte of the folder changes."""
    root = _weighed(tmp_path, capsys)
    before = _tree_bytes(root)
    code, out = _run(capsys, factory.cmd_ask, root, "008", None)
    assert code == 0 and out["decision"] == "ESCALATE", out
    assert out["items"] == [
        {"id": "D1", "kind": "default", "source": "builder round 1",
         "reply": "build/round-1.md", "question": "Page the drafts list at 50?",
         "options": [
             {"option": "50", "notes": "one screen's worth; long lists need a second page"},
             {"option": "100", "notes": "fewer pages; a slower first paint"},
         ],
         "why": "the spec's list view shows 50",
         "escalated": "the page size is the product's call", "confirm": None},
        {"id": "D3", "kind": "blocking", "source": "security round 1",
         "reply": "reviews/round-1/security.md", "question": "Keep drafts 30 days?",
         "options": [], "why": None, "escalated": None, "confirm": None},
    ]  # fmt: skip
    assert out["settled"] == [
        {
            "id": "D2",
            "text": "Log the draft id? Assuming no.",
            "reason": "spec R4 forbids logging ids",
        }
    ]
    assert "next" not in out
    assert _tree_bytes(root) == before, "ask writes nothing"


@pytest.mark.parametrize("stage", ["build", "design", "shipped"])
def test_ask_refuses_a_change_not_at_test(tmp_path, capsys, stage) -> None:
    """137 R13: a run still building asks its own blocking decisions, through the supervisor."""
    root = _weighed(tmp_path, capsys, stage=stage)
    code, out = _run(capsys, factory.cmd_ask, root, "008", None)
    assert code == 1 and "stage: test" in out["refusals"][0], out


def _answer(root: Path, ident: str, answer: str) -> None:
    path = root / ".sdlc" / "work" / NAME / "decisions.md"
    lines = path.read_text(encoding="utf-8").splitlines()
    lines = [
        "- [x]" + ln[5:] + factory.run_records.DECIDED + answer
        if ln.startswith(f"- [ ] {ident} ")
        else ln
        for ln in lines
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def test_ask_says_rebuild_when_an_answer_overturns_a_default(tmp_path, capsys) -> None:
    """137 R14: with a line open, `decide`; once all are answered, an answer that isn't the kept
    default means a rebuild, by `build` for an ESCALATE and, 456 R3, for a READY too."""
    root = _weighed(tmp_path, capsys)
    _answer(root, "D1", factory.run_records.KEPT_ANSWER)
    out = _run(capsys, factory.cmd_ask, root, "008", "D1")[1]
    assert out["next"] == "decide", out
    _answer(root, "D3", "forever")
    out = _run(capsys, factory.cmd_ask, root, "008", "D1,D3")[1]
    assert out["next"] == "rebuild" and out["then"] == "/sdlc-factory:build 008", out
    path = root / ".sdlc" / "work" / NAME / "decision.md"
    path.write_text(path.read_text().replace("DECISION: ESCALATE", "DECISION: READY"))
    out = _run(capsys, factory.cmd_ask, root, "008", "D1,D3")[1]
    assert out["next"] == "rebuild" and out["then"] == "/sdlc-factory:build 008", out


def test_ask_says_ship_when_every_default_is_kept(tmp_path, capsys) -> None:
    """137 R14: every answer keeps the default: ship. An id that isn't a decided line is refused."""
    root = _change(tmp_path, stage="test")
    _build_report(root, 1, PAGING)
    _run(capsys, factory.cmd_decisions, root, "008")
    _decision(root, "- ESCALATED: D1: the product's call\n")
    code, out = _run(capsys, factory.cmd_ask, root, "008", "D1")
    assert code == 1 and "D1 isn't a decided line" in out["refusals"][0], out
    _answer(root, "D1", factory.run_records.KEPT_ANSWER)
    code, out = _run(capsys, factory.cmd_ask, root, "008", "D1")
    assert code == 0 and out["items"] == [] and out["next"] == "ship", out
    code, out = _run(capsys, factory.cmd_ask, root, "008", "D1,D7")
    assert code == 1 and "D7 isn't a decided line" in out["refusals"][0], out


def _reviewer_default(tmp_path: Path, capsys) -> Path:
    """216's case: the builder's default D1 and the security reviewer's default D2, both open."""
    root = _change(tmp_path, stage="test")
    _build_report(root, 1, PAGING)
    _review(root, 1, "security", "VERDICT: PASS")
    review = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "security.md"
    review.write_text(
        review.read_text() + "- DECISION: [default] Guard the sensitive paths? Assuming yes.\n"
    )
    _run(capsys, factory.cmd_decisions, root, "008")
    _decision(root, "- ESCALATED: D2: a guard is the person's call\n")
    return root


def test_ask_says_rebuild_for_a_reviewer_s_default_never_built(tmp_path, capsys) -> None:
    """218: a reviewer's default confirmed, with no later builder report saying it built it, is a
    call the build never made: `rebuild`, naming it, by `build` for an ESCALATE and, 456 R3, for a
    READY too. The builder's own default confirmed is never unbuilt."""
    root = _reviewer_default(tmp_path, capsys)
    _answer(root, "D1", factory.run_records.KEPT_ANSWER)
    _answer(root, "D2", factory.run_records.KEPT_ANSWER)
    code, out = _run(capsys, factory.cmd_ask, root, "008", "D1,D2")
    assert code == 0 and out["next"] == "rebuild", out
    assert out["then"] == "/sdlc-factory:build 008", out
    assert out["unbuilt"] == [
        {"id": "D2", "source": "security round 1", "question": "Guard the sensitive paths? "
         "Assuming yes.", "why": "kept"}
    ], out  # fmt: skip
    path = root / ".sdlc" / "work" / NAME / "decision.md"
    path.write_text(path.read_text().replace("DECISION: ESCALATE", "DECISION: READY"))
    out = _run(capsys, factory.cmd_ask, root, "008", "D1,D2")[1]
    assert (out["next"], out["then"]) == ("rebuild", "/sdlc-factory:build 008"), out


@pytest.mark.parametrize(
    ("rnd", "line", "then"),
    [
        (2, "- BUILT: D2: the sensitive paths are guarded\n", "ship"),
        (1, "- BUILT: D2: the sensitive paths are guarded\n", "rebuild"),
        (2, "- BUILT: D1: paged at 50\n", "rebuild"),
        (2, "```\n- BUILT: D2: quoted\n```\n", "rebuild"),
        (2, "~~~~\n- BUILT: D2: quoted\n~~~\n~~~~\n", "rebuild"),
        (2, "```text\n- BUILT: D2: quoted, the fence never closed\n", "rebuild"),
        (2, "```\nquoted\n```\n- BUILT: D2: the sensitive paths are guarded\n", "ship"),
    ],
    ids=[
        "later-round",
        "same-round",
        "another-id",
        "fenced",
        "tilde-fenced",
        "unclosed-fence",
        "after-a-fence",
    ],  # fmt: skip
)
def test_ask_says_ship_once_a_later_builder_report_built_it(tmp_path, capsys, rnd, line, then):
    """218: a `- BUILT: D<n>` line in a builder report of a round after the one that raised it
    is the build making the call; the raising round's own report, or a line naming another id,
    isn't. 228 R8: nor is one quoted inside a code fence, a fence that never closes running to
    the report's end; the line after a closed fence is read."""
    root = _reviewer_default(tmp_path, capsys)
    _answer(root, "D1", factory.run_records.KEPT_ANSWER)
    _answer(root, "D2", factory.run_records.KEPT_ANSWER)
    _build_report(root, rnd, PAGING, line)
    out = _run(capsys, factory.cmd_ask, root, "008", "D1,D2")[1]
    assert out["next"] == then, out


# ---------------------------------------------------------------- answers the build doesn't follow

KEPT = factory.run_records.KEPT_ANSWER
UNBUILT_LEDGER = (
    "# Decisions\n\n"
    f"- [x] D1 (builder round 1, default): Page at 50? → decided: 100\n"
    f"- [x] D2 (security round 1, default): Guard the paths? → decided: {KEPT}\n"
    f"- [x] D3 (builder round 1, default): Log the id? → decided: {KEPT}\n"
    "- [x] D4 (code round 1, blocking): Keep 30 days? → decided: forever\n"
    f"- [x] D5 (approver round 2, default): Cap at 9? → decided: {factory.run_records.CONFIRMED}\n"
    "- [x] D6 (builder round 1, blocking): Retry twice? → decided: three times\n"
    "- [x] D7 (builder round 1, blocking): Notify by mail? → decided: by text\n"
    f"- [x] D8 (code round 1, default): Sort by date? → decided: {KEPT}\n"
    f"- [x] D9 (code round 1, default): Trim the title? → decided: {KEPT}\n"
    "- [x] D10 (builder round 1, default): Old page size? → superseded by D1\n"
    "- [x] D11 (builder round 1, default): Cache it? → settled by the approver: spec R2\n"
    "- [ ] D12 (approver round 2, look): read the drawer\n"
    "- [x] D13 (code round 1, finding): the spec's scope is wide → decided: seen\n"
    f"- [x] D14 (code round 1, default): Wrap the list? → decided: {KEPT}\n"
    "- [x] D15 (builder round 1, default): Page at 20? → decided by autopilot: 200\n"
    "- [ ] D16 (code round 1, blocking): Keep forever?\n"
    "- [x] D17 (builder round 1, blocking): Use v2? → decided: approved @ fig-v12\n"
    "- [x] D18 (code round 1, blocking): Hide the badge? → decided: yes\n"
    "- [x] D19 (code round 1, blocking): Bold the title? → decided: no\n"
)


def _unbuilt_fixture(tmp_path: Path) -> tuple[Path, Path]:
    """Every case `unbuilt_answers()` reads (456 R1), at `stage: test`: changed answers and kept
    defaults, built by a later round's `BUILT` line, a patch report's, or a vouched directed record,
    and each way a line fails to count."""
    root = _change(tmp_path, stage="test")
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decisions.md").write_text(UNBUILT_LEDGER, encoding="utf-8", newline="\n")
    _build_report(root, 1)
    _build_report(
        root, 2, "- BUILT: D4: kept forever\n", "- BUILT: D5: capped at 9\n",
        "```\n- BUILT: D8: quoted\n```\n",
    )  # fmt: skip
    (folder / "build" / "patch-1.md").write_text(
        "Patched.\n- BUILT: D9: trimmed\n", encoding="utf-8", newline="\n"
    )
    for record, text in (("ask", "BASE-TREE: " + "a" * 40 + "\n"), ("done", "DONE\n")):
        path = factory.patch_path(folder, 1, record)
        factory._vouch(root, folder, path, text)
        path.write_text(text, encoding="utf-8", newline="\n")
    # R15: a round with no done record builds nothing, whatever its report says.
    factory._vouch(root, folder, factory.patch_path(folder, 2, "ask"), "BASE-TREE: " + "b" * 40)
    factory.patch_path(folder, 2, "ask").write_text("BASE-TREE: " + "b" * 40, encoding="utf-8")
    (folder / "build" / "patch-2.md").write_text("- BUILT: D17: done\n", encoding="utf-8")
    assert factory.record_directed(root, folder, 1, ["D6", "D14"])
    (folder / "build" / "round-3.directed.md").write_text("DIRECTED: D7\n", encoding="utf-8")
    # What a first `agent --task decided` leaves (456 R2): an answered record, vouched or not.
    answered = factory.answered_text(["D18"], "report")
    factory._vouch(root, folder, factory.answered_path(folder, 2), answered)
    factory.answered_path(folder, 2).write_text(answered, encoding="utf-8", newline="\n")
    factory.answered_path(folder, 3).write_text(
        factory.answered_text(["D19"], "report"), encoding="utf-8", newline="\n"
    )
    return root, folder


def test_unbuilt_answers_reads_both_halves_from_disk(tmp_path) -> None:
    """456 R1: a decided blocking or default line is unbuilt when its answer changed (neither kept
    nor confirmed, its version token stripped) or it is a kept default another role raised, until
    a later round's unfenced `BUILT` line, any patch report's, or (a changed answer only) a vouched
    directed record names it. Settled, superseded, look, finding and open lines never are, nor the
    builder's own kept default. D1: a vouched answered record builds a changed answer too."""
    root, folder = _unbuilt_fixture(tmp_path)
    got = factory.unbuilt_answers(root, folder)
    assert [(u["id"], u["why"]) for u in got] == [
        ("D1", "changed"),  # no BUILT line, no directed record
        ("D2", "kept"),  # a reviewer's default, never built
        ("D5", "kept"),  # confirmed at a landing; BUILT in its own raised round 2
        ("D7", "changed"),  # its directed record is unvouched
        ("D8", "kept"),  # BUILT only inside a fence
        ("D14", "kept"),  # a directed record builds no kept default
        ("D15", "changed"),  # autopilot's answer
        ("D17", "changed"),  # a version approved is an answer
        ("D19", "changed"),  # its answered record is unvouched
    ], got
    assert got[0] == {"id": "D1", "source": "builder round 1", "question": "Page at 50?",
                      "why": "changed"}  # fmt: skip


# ---------------------------------------------------------------- defaults the build follows (693)


FOLLOWED_LEDGER = (
    "# Decisions\n\n"
    "- [ ] D1 (builder round 1, default): Page at 50?\n"
    "- [ ] D2 (security round 1, default): Guard the paths? Assuming yes, add it.\n"
    "- [ ] D3 (security round 2, default): Redact the log? Assuming yes.\n"
    "- [ ] D4 (code round 1, default): Name the flag? Assuming yes.\n"
    "- [ ] D5 (code round 1, default): Sort the list? Assuming yes.\n"
    "- [ ] D6 (supervisor, default): Run it nightly? Assuming yes.\n"
    "- [x] D7 (security round 1, default): Cap the size? → superseded by D1\n"
    "- [x] D8 (security round 1, default): Trim the text? → settled by the approver: spec R2\n"
)


def _followed_fixture(tmp_path: Path) -> tuple[Path, Path]:
    """693 R3's cases: D1 a builder's default; D2 a reviewer's built in a later round; D3 one
    whose `BUILT` line is only in its own round; D4 built in a done patch round; D5 built only in
    a patch round that stopped; D6 a supervisor's, never built; D7 superseded; D8 settled."""
    root = _change(tmp_path, stage="test")
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decisions.md").write_text(FOLLOWED_LEDGER, encoding="utf-8", newline="\n")
    _build_report(root, 1, "- BUILT: D2: too early\n")
    _build_report(root, 2, "- BUILT: D2: guarded\n", "- BUILT: D3: redacted\n")
    (folder / "build" / "patch-1.md").write_text(
        "Patched.\n- BUILT: D4: named\n", encoding="utf-8", newline="\n"
    )
    for record, text in (("ask", "BASE-TREE: " + "a" * 40 + "\n"), ("done", "DONE\n")):
        path = factory.patch_path(folder, 1, record)
        factory._vouch(root, folder, path, text)
        path.write_text(text, encoding="utf-8", newline="\n")
    (folder / "build" / "patch-2.md").write_text("- BUILT: D5: sorted\n", encoding="utf-8")
    for record, text in (("ask", "BASE-TREE: " + "b" * 40 + "\n"), ("stop", "WHY: red\n")):
        path = factory.patch_path(folder, 2, record)
        factory._vouch(root, folder, path, text)
        path.write_text(text, encoding="utf-8", newline="\n")
    return root, folder


@pytest.mark.parametrize(
    ("case", "ident", "listed"),
    [
        ("a builder's default", "D1", False),
        ("a reviewer's default built in a later round", "D2", False),
        ("a reviewer's default with a BUILT line only in its own round", "D3", True),
        ("a reviewer's default built in a done patch round", "D4", False),
        ("a reviewer's default built only in a patch round that stopped", "D5", True),
        ("a supervisor's default (no round)", "D6", True),
        ("a superseded default", "D7", False),
        ("a settled default", "D8", False),
    ],
)
def test_unfollowed_defaults_lists_what_the_build_does_not_follow(
    tmp_path, case, ident, listed
) -> None:
    """693 R3: an open default the build doesn't follow yet is one another role raised with no
    unfenced `- BUILT: D<n>` line in a later loop round's report or a done patch round's; a
    builder's own is always followed, and superseded or settled lines are never listed."""
    root, folder = _followed_fixture(tmp_path)
    got = factory.unfollowed_defaults(root, folder)
    assert (ident in [u["id"] for u in got]) is listed, (case, got)
    assert [u["id"] for u in got] == sorted((u["id"] for u in got), key=lambda i: int(i[1:]))
    if listed:
        [entry] = [u for u in got if u["id"] == ident]
        assert set(entry) == {"id", "source", "question"}, entry


def test_a_supervisors_default_is_followed_once_any_round_builds_it(tmp_path) -> None:
    """693 R3: a source naming no round reads as round 0, so any loop round's `BUILT` counts."""
    root, folder = _followed_fixture(tmp_path)
    _build_report(root, 3, "- BUILT: D6: nightly\n")
    assert "D6" not in [u["id"] for u in factory.unfollowed_defaults(root, folder)]


def test_a_default_echoing_a_followed_builder_default_is_followed(tmp_path) -> None:
    """693 R3: a reviewer's default naming only builder defaults the build follows
    (`echoes_followed_builder()`) is built whenever they are."""
    root, folder = _followed_fixture(tmp_path)
    path = folder / "decisions.md"
    path.write_text(
        path.read_text(encoding="utf-8")
        + "- [ ] D9 (code round 1, default): Keep D1's page? Assuming yes.\n",
        encoding="utf-8",
    )
    got = [u["id"] for u in factory.unfollowed_defaults(root, folder)]
    assert "D9" in got, "D1 is open, so the build follows it only once it is answered"
    path.write_text(
        path.read_text(encoding="utf-8").replace(
            "- [ ] D1 (builder round 1, default): Page at 50?",
            "- [x] D1 (builder round 1, default): Page at 50? → settled by the approver: R1",
        ),
        encoding="utf-8",
    )
    assert "D9" not in [u["id"] for u in factory.unfollowed_defaults(root, folder)]


RAISED_LEDGER = (
    "# Decisions\n\n"
    "- [x] D1 (builder round 1, blocking): Page at 50 or 100? Recommend 50. → decided: 100\n"
    "- [x] D2 (builder round 1, blocking): Soft delete or hard? → decided: hard\n"
    "- [x] D3 (builder round 1, blocking): Retry twice? → decided: three times\n"
    "- [x] D4 (builder round 1, blocking): Notify by mail? → decided: by text\n"
    f"- [x] D5 (security round 1, default): Guard the paths? → decided: {KEPT}\n"
    "- [x] D6 (builder round 1, default): Sort by date? Going ahead with date. → decided: by name\n"
    "- [x] D7 (builder round 1, blocking): (supersedes D1) Keep the badge? → decided: drop it\n"
)


def _raised_and_built_fixture(tmp_path: Path) -> tuple[Path, Path]:
    """Every case R28 reads (456): a line the builder raised in round 1, `BUILT` in round 1's own
    report after the line that raised it, before it, inside a fence, with no raising line, by
    another role, raised over two lines with a `(supersedes D<n>)` default, and a blocking line
    carrying `(supersedes D<n>)` by mistake, which the ledger keeps (777)."""
    root = _change(tmp_path, stage="test")
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decisions.md").write_text(RAISED_LEDGER, encoding="utf-8", newline="\n")
    _build_report(
        root, 1,
        "- BUILT: D2: hard\n",
        "- DECISION: [blocking: spec] Page at 50 or 100? Recommend 50.\n",
        "  - OPTION: 50 — one screen\n",
        "- DECISION: [blocking] Soft delete or hard?\n",
        "- DECISION: [blocking] Notify by mail?\n",
        "- DECISION: [default] (supersedes D9) Sort by date?\n  Going ahead with date.\n",
        "- DECISION: [blocking] (supersedes D1) Keep the badge?\n",
        "\nAnswered.\n\n- BUILT: D1: paged at 100\n- BUILT: D7: badge dropped\n",
        "```\n- BUILT: D4: by text\n```\n",
        "- BUILT: D3: three times\n- BUILT: D5: guarded\n- BUILT: D6: by name\n",
    )  # fmt: skip
    return root, folder


def test_a_built_line_after_the_raise_in_its_own_round_counts(tmp_path) -> None:
    """456 R28: a line the builder raised counts as built when the report of the round that raised
    it holds an unfenced `- BUILT: D<n>` line after the line that raised it, as the builder's
    reply to `agent --task decided` appends it; one before the raise, inside a fence, with no
    raising line in that report, or for a line another role raised doesn't. 760: nor for a
    default answered the other way, whose `BUILT` line may say the default was built. 777: a
    blocking line carrying `(supersedes D<n>)` is matched as it was raised, so D7 is built."""
    root, folder = _raised_and_built_fixture(tmp_path)
    got = [(u["id"], u["why"]) for u in factory.unbuilt_answers(root, folder)]
    assert got == [
        ("D2", "changed"),  # BUILT before the line that raised it
        ("D3", "changed"),  # no line in round 1's report raised it
        ("D4", "changed"),  # BUILT only inside a fence
        ("D5", "kept"),  # a reviewer raised it: only a later round's BUILT counts
        ("D6", "changed"),  # a default answered otherwise: no BUILT line alone builds it (760)
    ], got


CHANGED_DEFAULT_LEDGER = (
    "# Decisions\n\n"
    "- [x] D1 (builder round 1, default): Page at 50? Going ahead with 50. → decided: 100\n"
    "- [x] D2 (security round 1, default): Guard the paths? Assuming yes. → decided: no\n"
    f"- [x] D3 (security round 1, default): Redact the log? Assuming yes. → decided: {KEPT}\n"
    "- [x] D4 (code round 1, blocking): Keep 30 days? → decided: forever\n"
)


def _changed_default_fixture(tmp_path: Path) -> tuple[Path, Path]:
    """760's case: D1 a builder's default built in its own round, after its raise, and again in
    round 2; D2 a reviewer's default built in round 2, then answered the other way; D3 a
    reviewer's default kept and built in round 2; D4 a blocking line built in round 2."""
    root = _change(tmp_path, stage="test")
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decisions.md").write_text(CHANGED_DEFAULT_LEDGER, encoding="utf-8", newline="\n")
    _build_report(
        root, 1, "- DECISION: [default] Page at 50? Going ahead with 50.\n", "- BUILT: D1: 50\n"
    )
    _build_report(
        root, 2, "- BUILT: D1: 50\n", "- BUILT: D2: guarded\n", "- BUILT: D3: redacted\n",
        "- BUILT: D4: kept forever\n",
    )  # fmt: skip
    return root, folder


def _patched(root: Path, folder: Path, k: int, ask: str, report: str) -> None:
    """A done patch round `k`, its vouched ask record `ask` and its report `report`."""
    (folder / "build" / f"patch-{k}.md").write_text(report, encoding="utf-8", newline="\n")
    for record, text in (("ask", ask + "BASE-TREE: " + "a" * 40 + "\n"), ("done", "DONE\n")):
        path = factory.patch_path(folder, k, record)
        factory._vouch(root, folder, path, text)
        path.write_text(text, encoding="utf-8", newline="\n")


def test_a_changed_default_waits_for_a_build_sent_its_answer(tmp_path) -> None:
    """760: a default answered the other way after the build followed it is unbuilt whoever raised
    it, though a later round's, or its own round's, `- BUILT:` line names it; a kept default and a
    blocking answer read as before."""
    root, folder = _changed_default_fixture(tmp_path)
    got = [(u["id"], u["why"]) for u in factory.unbuilt_answers(root, folder)]
    assert got == [("D1", "changed"), ("D2", "changed")], got


def test_a_changed_default_is_built_only_by_a_patch_round_sent_it(tmp_path) -> None:
    """760: a done patch round's `- BUILT:` line builds a changed default only when its ask
    record was sent the answer."""
    root, folder = _changed_default_fixture(tmp_path)
    _patched(root, folder, 1, "DIRECTION: R1\n", "- BUILT: D1: 100\n- BUILT: D2: open\n")
    assert [u["id"] for u in factory.unbuilt_answers(root, folder)] == ["D1", "D2"]
    _patched(root, folder, 2, "ANSWER: D2\n", "- BUILT: D2: open\n")
    assert [u["id"] for u in factory.unbuilt_answers(root, folder)] == ["D1"]


def test_a_changed_default_sent_in_the_loop_is_built(tmp_path) -> None:
    """760: a vouched directed record naming the changed default still builds it, as before."""
    root, folder = _changed_default_fixture(tmp_path)
    assert factory.record_directed(root, folder, 2, ["D1", "D2"])
    assert factory.unbuilt_answers(root, folder) == []


def _restarted_with_answers(tmp_path: Path, capsys) -> tuple[Path, Path]:
    """An escalated change whose D2 was answered the other way before its restart."""
    root = _change(tmp_path, 2, "test")
    folder = _escalated(root)
    (folder / "decisions.md").write_text(
        "# Decisions\n\n"
        "- [x] D1 (code round 1, default): Sort by date? Assuming yes. → decided: by name\n"
        f"- [x] D2 (code round 1, default): Trim the title? Assuming yes. → decided: {KEPT}\n",
        encoding="utf-8", newline="\n",
    )  # fmt: skip
    _build_report(root, 3, "- BUILT: D1: by date\n- BUILT: D2: trimmed\n")
    code, out = _restart(root, capsys)
    assert code == 0, out
    return root, folder


def test_a_restart_records_the_changed_answers_it_starts_from(tmp_path, capsys) -> None:
    """760: the restart record names each changed default decided by then, vouched; a `BUILT`
    line of its round or later builds it, one before it doesn't, and an answer given after the
    restart waits for a patch round."""
    root, folder = _restarted_with_answers(tmp_path, capsys)
    record = folder / "build" / "round-4.restart.md"
    assert record.read_text(encoding="utf-8") == "RESTART: decision-1.md\nANSWER: D1\n"
    assert factory.vouched(root, folder, record)
    assert factory.read_restarts(folder)[0][0]["answers"] == ["D1"]
    assert [u["id"] for u in factory.unbuilt_answers(root, folder)] == ["D1"]
    _build_report(root, 4, "- BUILT: D1: by name\n")
    assert factory.unbuilt_answers(root, folder) == []
    path = folder / "decisions.md"
    path.write_text(
        path.read_text(encoding="utf-8")
        + "- [x] D3 (code round 4, default): Wrap it? Assuming yes. → decided: no\n",
        encoding="utf-8",
    )
    _build_report(root, 5, "- BUILT: D1: by name\n- BUILT: D3: unwrapped\n")
    assert [u["id"] for u in factory.unbuilt_answers(root, folder)] == ["D3"]


@pytest.mark.parametrize(
    "record",
    ["RESTART: decision-1.md\n", "RESTART: decision-1.md\nANSWER: D1\nANSWER: D2\n"],
    ids=["written-before-760", "edited-by-hand"],
)
def test_a_restart_record_that_vouches_no_answer_builds_none(tmp_path, capsys, record) -> None:
    """760: a restart record from before its `ANSWER:` lines, or one the ledger doesn't vouch for,
    still reads, and builds no changed default."""
    root, folder = _restarted_with_answers(tmp_path, capsys)
    (folder / "build" / "round-4.restart.md").write_text(record, encoding="utf-8", newline="\n")
    assert factory.read_restarts(folder)[1] == []
    _build_report(root, 4, "- BUILT: D1: by name\n")
    assert [u["id"] for u in factory.unbuilt_answers(root, folder)] == ["D1"]


SLOW_GATE_STEPS = (
    "- DECISION: [blocking] Run the deploy first?\n",
    "- PERSON: [before build] R4: create the tables, the admin\n",
    "- PERSON: [before build] load the seed rows, the admin\n",
    "- PERSON: [before build] warm the cache, the admin\n",
)


def _slow_gate_fixture(tmp_path: Path, capsys) -> tuple[Path, Path]:
    """483's cases, at `stage: test`, as `decisions` files them from round 1: D1 is a plain
    blocking line answered `done`; D2 to D4 are slow-gate steps (`BEFORE_BUILD_TEXT`), answered
    `done`, `Not needed @ v1` and in the person's own words."""
    root = _change(tmp_path, stage="test")
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1, *SLOW_GATE_STEPS)
    assert _run(capsys, factory.cmd_decisions, root, "008")[1]["added"] == ["D1", "D2", "D3", "D4"]
    for ident, answer in (("D1", "done"), ("D2", "done"), ("D3", "Not needed @ v1"),
                          ("D4", "done once the seed rows are in")):  # fmt: skip
        _answer(root, ident, answer)
    return root, folder


def test_a_slow_gate_step_answered_done_is_never_unbuilt(tmp_path, capsys) -> None:
    """483: a `Before the slow gate:` line answered `done` or `not needed` (any case, a version
    dropped) is no answer the build doesn't follow: `ask --answered` on those alone says `ship`.
    One answered in the person's own words, and a plain blocking line answered `done`, still are,
    until a `- BUILT:` line clears them."""
    root, folder = _slow_gate_fixture(tmp_path, capsys)
    texts = {d["id"]: d["text"] for d in factory.read_ledger(folder)}
    assert all(
        texts[i].startswith(factory.run_records.BEFORE_BUILD_TEXT) for i in ("D2", "D3", "D4")
    ), texts
    got = [(u["id"], u["why"]) for u in factory.unbuilt_answers(root, folder)]
    assert got == [("D1", "changed"), ("D4", "changed")], got
    _build_report(root, 2, "- BUILT: D1: deployed first\n- BUILT: D4: waited on the seed rows\n")
    assert factory.unbuilt_answers(root, folder) == []
    code, out = _run(capsys, factory.cmd_ask, root, "008", "D2,D3")
    assert code == 0 and (out["next"], out["unbuilt"]) == ("ship", []), out


def test_a_run_from_before_built_lines_reads_its_loop_answers_built(
    tmp_path, capsys, monkeypatch
) -> None:
    """456 R2: a run from before the `BUILT` rule, its blocking lines answered during the build
    and sent through `agent --task decided`, reads none of them unbuilt, by the vouched directed
    records `agent` left; a line answered at `stage: test`, which no builder was sent, still is."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    (folder / "decisions.md").write_text(
        "# Decisions\n\n"
        "- [x] D1 (code round 1, blocking): Soft delete or hard? → decided: soft\n"
        "- [x] D2 (code round 1, blocking): Page at 50 or 100? → decided: 50\n",
        encoding="utf-8", newline="\n",
    )  # fmt: skip
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8", newline="\n")
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered it."], None, None))
    for decided in ("D1", "D2"):
        code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, decided)
        assert code == 0, out
    assert not any("BUILT" in p.read_text() for p in (folder / "build").glob("round-*.md"))
    assert factory.unbuilt_answers(root, folder) == []
    with (folder / "decisions.md").open("a", encoding="utf-8", newline="\n") as f:
        f.write("- [x] D3 (approver round 2, blocking): Log it? → decided: no\n")
    intent = folder / "intent.md"
    intent.write_text(re.sub(r"(?m)^stage: \S+$", "stage: test", intent.read_text()))
    assert [u["id"] for u in factory.unbuilt_answers(root, folder)] == ["D3"]


def test_ask_reads_an_unbuilt_answer_it_was_not_passed(tmp_path, capsys) -> None:
    """456 R3: `ask --answered` reads the whole ledger's unbuilt answers, not only the ids it is
    passed: one answered before, never built, still says `rebuild`; the ids passed are still
    checked as decided lines."""
    root = _reviewer_default(tmp_path, capsys)
    _answer(root, "D1", factory.run_records.KEPT_ANSWER)
    _answer(root, "D2", factory.run_records.KEPT_ANSWER)
    code, out = _run(capsys, factory.cmd_ask, root, "008", "D1")
    assert code == 0 and out["next"] == "rebuild", out
    assert [(u["id"], u["why"]) for u in out["unbuilt"]] == [("D2", "kept")], out
    code, out = _run(capsys, factory.cmd_ask, root, "008", "D1,D9")
    assert code == 1 and "D9 isn't a decided line" in out["refusals"][0], out


def test_ask_names_the_build_for_a_ready_too(tmp_path, capsys) -> None:
    """456 R3: an unbuilt answer on a READY is built by `/sdlc-factory:build NNN`, as an
    ESCALATE's is, never by a ship by hand."""
    root = _reviewer_default(tmp_path, capsys)
    _answer(root, "D1", factory.run_records.KEPT_ANSWER)
    _answer(root, "D2", "no guard")
    path = root / ".sdlc" / "work" / NAME / "decision.md"
    path.write_text(path.read_text().replace("DECISION: ESCALATE", "DECISION: READY"))
    out = _run(capsys, factory.cmd_ask, root, "008", "D2")[1]
    assert (out["next"], out["then"]) == ("rebuild", "/sdlc-factory:build 008"), out
    assert [(u["id"], u["why"]) for u in out["unbuilt"]] == [("D2", "changed")], out


CONFIRMED = factory.run_records.CONFIRMED
# 594's ledger, from its `Close` commit's parent: a code reviewer's default restating the
# builder's D1, each confirmed as is.
ECHO_594 = (
    "# Decisions\n\n"
    "- [x] D1 (builder round 1, default): Outside the change folders, should the landing scan look"
    " only for the main checkout's `.sdlc/terms.local` terms, not the leak patterns (the `DEFUSE`"
    " shapes)? The Outcome asks for both, and the open question recommends the change-number"
    " pattern everywhere. Going ahead with terms only unless told otherwise."
    f" → decided: {CONFIRMED}\n"
    "  - OPTION: terms only — this closes the bug's gap\n"
    "  - OPTION: patterns and terms, as the Outcome says — every landing would fail\n"
    "  - WHY: the bug is the terms file missing on the runner\n"
    "  - REASON: spec\n"
    "- [x] D2 (code round 1, default): (builder's D1, still open) Outside the change folders, scan"
    " only for the main checkout's `.sdlc/terms.local` terms, not the `DEFUSE` shapes. I'd keep"
    f" it. → decided: {CONFIRMED}\n"
    "  - OPTION: terms only — this closes the bug\n"
    "  - OPTION: terms and shapes, as the intent's Outcome says — needs a skip list\n"
    "  - WHY: the person should confirm this narrowing\n"
    "- [x] D3 (behaviour round 1, finding): The build scans only the terms. The builder filed this"
    " as `decisions.md` D1 (default: spec), and I haven't raised it again. → decided: seen\n"
    "- [x] D4 (approver round 2, look): `plugins/factory/scripts/train.py: pushed_leaks()` — the"
    " build departs from the intent's Outcome. → decided: accepted as built\n"
)
# 588's ledger, from its `Close` commit's parent: the builder's D1 settled by the approver, and a
# code reviewer's D3 agreeing with it, confirmed.
ECHO_588 = (
    "# Decisions\n\n"
    "- [x] D1 (builder round 1, default): Stop a resumed `stale` through `_pr_propose()`'s own"
    " `stop()` (a refusal with `way_on`, nothing written), not `_close_stopped()` as the Approach"
    " says. Going ahead with `stop()` unless told otherwise. → settled by the approver:"
    " `_pr_first()`'s docstring and R16 say a stop is never written on a change that is"
    " `proposing`.\n"
    "  - OPTION: `stop()` — keeps R16's rule\n"
    "  - OPTION: `_close_stopped()` — the record says why\n"
    "  - WHY: R16 already says so\n"
    "- [x] D2 (builder round 1, finding): This round's remote gate didn't run. → decided: seen\n"
    "- [x] D3 (code round 1, default): D1 is already open in `decisions.md`. The builder stops a"
    " resumed `stale` with `stop()` rather than `_close_stopped()`, which the intent's Approach"
    " names. I agree. I'm not raising it as a new decision."
    f" → decided: {CONFIRMED}\n"
    "  - OPTION: `stop()` — writes nothing in the worktree\n"
    "  - OPTION: `_close_stopped()` — leaves a record\n"
    "  - WHY: a stop that writes into a change already handed to close breaks the invariant\n"
)


def _echo_fixture(tmp_path: Path, ledger: str) -> tuple[Path, Path]:
    root = _change(tmp_path, stage="test")
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1)
    (folder / "decisions.md").write_text(ledger, encoding="utf-8", newline="\n")
    return root, folder


@pytest.mark.parametrize("ledger", [ECHO_594, ECHO_588], ids=["594", "588"])
def test_a_reviewer_default_echoing_a_followed_builder_line_is_built(
    tmp_path, capsys, ledger
) -> None:
    """649: a kept or confirmed default another role raised, naming a builder default the build
    follows (confirmed, or settled by the approver), is built whenever that line is: `ask
    --answered` says `ship`, where it said `rebuild` and opened a patch round that changed no code
    (594's and 588's)."""
    root, folder = _echo_fixture(tmp_path, ledger)
    assert factory.unbuilt_answers(root, folder) == []
    code, out = _run(capsys, factory.cmd_ask, root, "008", "D1" if ledger is ECHO_594 else "D3")
    assert code == 0 and (out["next"], out["unbuilt"]) == ("ship", []), out


ECHO_CASES = (
    "# Decisions\n\n"
    f"- [x] D1 (builder round 1, default): Page at 50? → decided: {KEPT}\n"
    "- [x] D2 (builder round 1, default): Sort by date? → decided: by name\n"
    f"- [x] D3 (code round 1, default): Wrap the list? → decided: {KEPT}\n"
    f"- [x] D4 (code round 1, default): Trim the title? → decided: {CONFIRMED}\n"
    f"- [x] D5 (code round 1, default): (builder's D2) Sort by date. → decided: {KEPT}\n"
    f"- [x] D6 (behaviour round 1, default): As D3 says, wrap it. → decided: {CONFIRMED}\n"
    "- [x] D7 (code round 1, default): (builder's D1) Page at 50. → decided: 100\n"
    "- [x] D8 (builder round 1, default): Cache it? → superseded by D9\n"
    f"- [x] D9 (builder round 1, default): Cache for a day? → decided: {KEPT}\n"
    f"- [x] D10 (code round 1, default): D8 still stands: cache. → decided: {CONFIRMED}\n"
    "- [ ] D11 (builder round 1, default): Log the id?\n"
    f"- [x] D12 (code round 1, default): Agree with D11. → decided: {KEPT}\n"
    f"- [x] D13 (code round 1, default): D1 and D2 both stand. → decided: {KEPT}\n"
)


def test_only_an_echo_of_a_followed_builder_default_reads_built(tmp_path) -> None:
    """649: a reviewer's default naming no line, naming a builder line answered with an
    alternative, naming another reviewer's line, or naming a builder line still open still reads
    `kept`; one whose own answer changed reads `changed`; a superseded builder line is followed to
    the line that superseded it; a line naming two builder lines is built only when both are."""
    root, folder = _echo_fixture(tmp_path, ECHO_CASES)
    got = [(u["id"], u["why"]) for u in factory.unbuilt_answers(root, folder)]
    assert got == [
        ("D2", "changed"),  # the builder's own line, answered with an alternative
        ("D3", "kept"),  # names no line
        ("D4", "kept"),  # names no line
        ("D5", "kept"),  # names a builder line whose answer changed
        ("D6", "kept"),  # names another reviewer's line
        ("D7", "changed"),  # its own answer changed
        ("D12", "kept"),  # names a builder line still open
        ("D13", "kept"),  # names D2 too, whose answer changed
    ], got


# ---------------------------------------------------------------- an escalated change sent back


def _tree(root: Path) -> dict[str, bytes]:
    return {
        p.relative_to(root).as_posix(): p.read_bytes()
        for p in root.rglob("*")
        if p.is_file() and ".git" not in p.relative_to(root).parts
    }


def _stage_of(root: Path) -> str:
    text = (root / ".sdlc" / "work" / NAME / "intent.md").read_text(encoding="utf-8")
    return factory.run_records.frontmatter(text)["stage"]


@pytest.mark.parametrize("tier", [1, 2])
def test_start_takes_back_an_escalated_change(tmp_path, capsys, tier) -> None:
    """R1: read-only, with what the restart will do."""
    root = _change(tmp_path, tier, "test")
    _escalated(root)
    before = _tree(root)
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0 and out["refusals"] == [], out["refusals"]
    restart = out["restart"]
    shown = (restart["archive"], restart["round"], restart["reconsider"])
    assert shown == ("decision-1.md", 4, True)
    assert restart["reasons"] == RECONSIDERED and out["spec"] is False
    # Nothing but the ignore that keeps design notes out of git (486 R7), itself ignored.
    after = _tree(root)
    assert after.pop(".sdlc/reports/.gitignore") == b"*\n"
    assert after == before, "start writes nothing"


def test_start_refuses_a_ready_or_unreadable_test_change(tmp_path, capsys) -> None:
    """R2: only an ESCALATE is taken back; a READY gets a patch round instead (456 R9), never a
    restart, and no decision is no restart."""
    root = _change(tmp_path, 2, "test")
    folder = _escalated(root)
    decision = folder / "decision.md"
    decision.write_text("DECISION: READY\n\nFine.\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0 and "restart" not in out and out["patch"]["words_required"], out
    decision.write_text("I think it's fine.\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 1 and any(factory.run_records.NO_DECISION in r for r in out["refusals"]), out
    decision.unlink()
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 1 and any("no decision.md" in r for r in out["refusals"])


def test_restart_keeps_the_decision_as_history(tmp_path, capsys) -> None:
    """R3: the record, the archive byte for byte, then the stage, edited in place."""
    root = _change(tmp_path, 2, "test")
    folder = _escalated(root)
    before = (folder / "decision.md").read_bytes()
    code, out = _restart(root, capsys)
    assert code == 0, out
    assert (out["archive"], out["round"], out["stage"]) == ("decision-1.md", 4, "build")
    assert (folder / "decision-1.md").read_bytes() == before
    assert not (folder / "decision.md").exists()
    record = (folder / "build" / "round-4.restart.md").read_text(encoding="utf-8")
    assert record == "RESTART: decision-1.md\n"
    assert _stage_of(root) == "build"
    assert "id: 008" in (folder / "intent.md").read_text(encoding="utf-8")


def test_restart_numbers_archives_from_one_and_never_overwrites(tmp_path, capsys) -> None:
    root = _change(tmp_path, 2, "test")
    folder = _escalated(root)
    _restart(root, capsys)
    first = (folder / "decision-1.md").read_bytes()
    # The second run: round 4 built and reviewed, escalated again.
    _round(root, 4)
    (folder / "decision.md").write_text("DECISION: ESCALATE\n\nAgain.\n", encoding="utf-8")
    _run(capsys, factory.cmd_stage, root, "008", "test")  # the hand-back
    code, out = _restart(root, capsys)
    assert code == 0 and (out["archive"], out["round"]) == ("decision-2.md", 5)
    assert (folder / "decision-1.md").read_bytes() == first
    assert (folder / "decision-2.md").read_text() == "DECISION: ESCALATE\n\nAgain.\n"
    # An archive already there under the next number is never written over.
    (folder / "decision.md").write_text("DECISION: ESCALATE\n\nThird.\n", encoding="utf-8")
    _run(capsys, factory.cmd_stage, root, "008", "test")
    (folder / "decision-9.md").write_text("kept\n", encoding="utf-8")
    code, out = _restart(root, capsys)
    assert code == 0 and out["archive"] == "decision-10.md", "one past the highest"
    assert (folder / "decision-9.md").read_text() == "kept\n"


def test_restart_refuses_to_overwrite_an_archive(tmp_path, capsys, monkeypatch) -> None:
    root = _change(tmp_path, 2, "test")
    folder = _escalated(root)
    (folder / "decision-1.md").write_text("kept\n", encoding="utf-8")
    monkeypatch.setattr(factory, "next_archive", lambda folder: 1)
    code, out = _restart(root, capsys)
    assert code == 1 and "decision-1.md" in out["refusals"][0]
    assert (folder / "decision-1.md").read_text() == "kept\n"
    assert (folder / "decision.md").exists() and _stage_of(root) == "test"


def test_restart_moves_no_head(tmp_path, capsys) -> None:
    root = _change(tmp_path, 2, "test")
    _escalated(root)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "the run so far")
    head = _head(root)
    code, _ = _restart(root, capsys)
    assert code == 0 and _head(root) == head
    changed = _git(root, "status", "--porcelain").splitlines()
    assert changed and all(f".sdlc/work/{NAME}/" in line for line in changed), changed


def test_restart_refuses_what_start_refuses(tmp_path, capsys) -> None:
    root = _change(tmp_path, 2, "build")
    _build_report(root, 1)
    code, out = _restart(root, capsys)
    assert code == 1 and "stage: test" in out["refusals"][0]
    root = _change(tmp_path / "b", 2, "test")
    folder = _escalated(root)
    (folder / "decision.md").write_text("DECISION: READY\n", encoding="utf-8")
    code, out = _restart(root, capsys)
    assert code == 1 and "/sdlc:ship" in out["refusals"][0]
    assert not (folder / "build" / "round-4.restart.md").exists()


def test_a_restart_cut_short_finishes_on_rerun(tmp_path, capsys) -> None:
    """R4: the archive made and the record written, the stage still `test`."""
    root = _change(tmp_path, 2, "test")
    folder = _escalated(root)
    (folder / "decision.md").rename(folder / "decision-1.md")
    (folder / "build" / "round-4.restart.md").write_text("RESTART: decision-1.md\n")
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0, out["refusals"]
    assert out["restart"]["record"] == "build/round-4.restart.md"
    assert (out["restart"]["archive"], out["restart"]["round"]) == ("decision-1.md", 4)
    code, out = _restart(root, capsys)
    assert code == 0 and out["stage"] == "build"
    assert sorted(p.name for p in folder.glob("decision*.md")) == ["decision-1.md"]
    assert _stage_of(root) == "build"


def test_restart_then_verdicts_builds_round_r(tmp_path, capsys, claude) -> None:
    """R5: a builder step at round R, then the gate and the review, as for any round."""
    root = _change(tmp_path, 2, "test")
    _escalated(root)
    _gate_config(root, "true")
    assert _verdicts(root, capsys)["next"] == "done", "escalated: the run is over"
    _restart(root, capsys)
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["decision"]) == ("build", 4, None)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and out["to"].endswith("build/round-4.md"), out
    assert (_verdicts(root, capsys)["next"], _verdicts(root, capsys)["round"]) == ("gate", 4)
    _gate(root, capsys)
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["missing"]) == ("review", 4, FULL)


def test_the_restart_prompt_carries_the_escalation(tmp_path, capsys, claude) -> None:
    """R6: a fresh builder, told the archive and its Reconsider section word for word."""
    root = _change(tmp_path, 2, "test")
    folder = _escalated(root)
    _restart(root, capsys)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    argv = claude()[-1]["argv"]
    prompt = argv[1]
    assert f".sdlc/work/{NAME}/decision-1.md" in prompt and "round 4" in prompt
    assert (
        "## Reconsider the approach\n\nSplit the writer from the format.\nThen build the CSV first."
        in prompt
    )
    assert "## Notes" not in prompt and "Nothing else." not in prompt
    assert argv[-2] == "--session-id" and argv[-1] == out["session"]
    assert (folder / "build" / "round-4.md").read_text().startswith("the report")

    # An ESCALATE with no Reconsider section: the prompt has no such heading.
    root = _change(tmp_path / "b", 2, "test")
    _round(root, 1)
    plain = "DECISION: ESCALATE\n\nD2 is still assumed.\n"
    (root / ".sdlc" / "work" / NAME / "decision.md").write_text(plain, encoding="utf-8")
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0 and out["restart"]["reconsider"] is False and out["restart"]["round"] == 2
    _restart(root, capsys)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    prompt = claude()[-1]["argv"][1]
    assert code == 0 and "decision-1.md" in prompt and "Reconsider" not in prompt


def test_the_restart_prompt_carries_the_persons_words(tmp_path, capsys, claude) -> None:
    """R6, R12: the person's words reach the builder through the ledger, by id alone."""
    root = _change(tmp_path, 2, "test")
    folder = _escalated(root)
    code, out = _restart(root, capsys, "R1")
    assert code == 1 and "R1" in out["refusals"][0], "no such line yet"
    assert (folder / "decision.md").exists(), "a refused restart writes nothing"
    words = 'keep the CSV writer; "split" it & $(nothing) runs'
    (folder / "decisions.md").write_text(
        f"# Decisions\n\n- [x] R1 (person, restart): {words}\n", encoding="utf-8"
    )
    code, out = _restart(root, capsys, "R1")
    assert code == 0, out
    record = (folder / "build" / "round-4.restart.md").read_text(encoding="utf-8")
    assert record == "RESTART: decision-1.md\nWORDS: R1\n"
    assert factory.read_ledger(folder) == [], "a restart's words are no decision the loop waits on"
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    told = claude()[-1]["argv"][1]
    assert code == 0 and told.endswith(f"The person adds: {words}\n\n{factory.check_line(folder)}")


def test_the_round_limit_counts_from_the_restart(tmp_path, capsys) -> None:
    """R7: escalated at round 3 of 3, restarted, round 4 with a kept change is a rework."""
    root = _change(tmp_path, 2, "test")
    _escalated(root)
    _restart(root, capsys)
    _round(root, 4, code="CHANGES")
    _verified(root, 4, kept=["code: code fix 4"])
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["limit"]) == ("rework", 4, 6)
    for n in (5, 6):
        _round(root, n, code="CHANGES")
        _verified(root, n, kept=[f"code: code fix {n}"])
    out = _verdicts(root, capsys)
    assert (out["next"], out["exhausted"]) == ("approve", True), "and it can run out again"


def test_a_restarted_light_run_stays_light_and_a_full_one_stays_full(tmp_path, capsys) -> None:
    """R8: a round's place in its own run, not its number, says whether it ran beyond light."""
    root = _change(tmp_path, 2, "test", config=LISTED)
    _touch(root, "src/a.py")
    folder = root / ".sdlc" / "work" / NAME
    for n in (1, 2):
        _build_report(root, n)
        _review(root, n, "code", "VERDICT: CHANGES", f"src/a.py:{n}: move it")
        _verified(root, n, kept=[f"code: src/a.py:{n}: move it"])
    (folder / "decision.md").write_text(RECONSIDERED, encoding="utf-8")
    _restart(root, capsys)
    _build_report(root, 3)
    _review(root, 3, "code", "VERDICT: CHANGES", "src/a.py:3: move it")
    out = _verdicts(root, capsys)
    assert (out["depth"], out["limit"]) == ("light", 4), out["why"]

    root = _change(tmp_path / "b", 2, "test", config=LISTED)
    _touch(root, "src/a.py")
    _round(root, 1)
    (root / ".sdlc" / "work" / NAME / "decision.md").write_text("DECISION: ESCALATE\n\nNo.\n")
    _restart(root, capsys)
    _build_report(root, 2)
    out = _verdicts(root, capsys)
    assert out["depth"] == "full" and "never lightens" in out["why"]


def test_a_restart_round_gets_its_own_gate_fixes(tmp_path, capsys) -> None:
    """R9: round N's red gates never count against round R."""
    root = _change(tmp_path, 2, "test")
    folder = _escalated(root)
    attempt = "## Attempt {k}\n\nVerdict: FAIL\nBuild: 0\nExit: 3\n\n"
    text = "GATE: FAIL\n\n" + attempt.format(k=1) + attempt.format(k=2)
    (folder / "build" / "round-3.gate.md").write_text(text, encoding="utf-8")
    _gate_config(root, "exit 3")
    _restart(root, capsys)
    _build_report(root, 4)
    _gate(root, capsys)
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["gate"]["fails"]) == ("fix", 4, 1)


@pytest.mark.parametrize(
    "record, problem",
    [
        ("Restarted from the first decision.\n", "doesn't open with RESTART"),
        ("RESTART: decision-7.md\n", "decision-7.md, which doesn't exist"),
        ("RESTART: decision-1.md\nWORDS: R3\n", "R3"),
    ],
)
def test_a_bad_restart_record_stops_the_run(tmp_path, capsys, record, problem) -> None:
    """R10."""
    root = _change(tmp_path, 2, "test")
    folder = _escalated(root)
    _restart(root, capsys)
    (folder / "build" / "round-4.restart.md").write_text(record, encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"]) == ("stop", "rerun")
    assert any(problem in p for p in out["problems"]), out["problems"]


def test_a_restarted_change_is_not_ready(tmp_path, capsys) -> None:
    """R11: only the current decision.md makes a change ready; an archive never does."""
    root = _change(tmp_path, 2, "test")
    folder = _escalated(root)
    assert [r["change"] for r in _run(capsys, factory.parking.cmd_ready, root)[1]["ready"]] == [
        NAME
    ]
    _restart(root, capsys)
    assert _run(capsys, factory.parking.cmd_ready, root)[1]["ready"] == []
    assert factory.read_decision(folder) == (None, None)
    _round(root, 4)
    (folder / "decision.md").write_text("DECISION: READY\n\nDone now.\n", encoding="utf-8")
    _run(capsys, factory.cmd_stage, root, "008", "test")
    ready = _run(capsys, factory.parking.cmd_ready, root)[1]["ready"]
    assert [(r["change"], r["decision"]) for r in ready] == [(NAME, "READY")]


# ---------------------------------------------------------------- a run upgraded to Tier 2 (112)


def _upgrade(root, capsys) -> tuple[int, dict]:
    return _run(capsys, factory.cmd_upgrade, root, "008")


@pytest.mark.portable
def test_verdicts_names_upgrade_on_an_upgrade_answer(tmp_path, capsys) -> None:
    """R3: a ticked blocking answer starting `upgrade to Tier 2`, in any case, on a Tier 1."""
    root, _ = _tier1_run(tmp_path)
    out = _verdicts(root, capsys)
    assert (out["next"], out["upgrading"], out["upgraded"]) == ("upgrade", "D1", None), out


@pytest.mark.portable
@pytest.mark.parametrize(
    "ledger, step",
    [
        (f"- [ ] D1 (builder round 1, blocking): {UPGRADE_Q}\n", "decide"),
        (
            f"- [x] D1 (builder round 1, default): {UPGRADE_Q} → decided: upgrade to Tier 2\n",
            "review",
        ),
        (
            f"- [x] D1 (builder round 1, blocking): {UPGRADE_Q} → superseded by D2 → decided: "
            "upgrade to Tier 2\n",
            "review",
        ),
        (
            f"- [x] D1 (builder round 1, blocking): {UPGRADE_Q} → decided: stay Tier 1, upgrade to "
            "Tier 2 later\n",
            "review",
        ),
    ],
    ids=["open", "default", "superseded", "another-answer"],
)
def test_only_a_decided_blocking_answer_upgrades(tmp_path, capsys, ledger, step) -> None:
    """R3: an open line, a default, a superseded line or another answer is never an upgrade."""
    root, _ = _tier1_run(tmp_path, ledger)
    out = _verdicts(root, capsys)
    assert (out["next"], out["upgrading"]) == (step, None), out


@pytest.mark.portable
def test_a_tier_2_answer_never_upgrades(tmp_path, capsys) -> None:
    """R3: only a Tier 1 change is upgraded."""
    root = _change(tmp_path, 2, "build")
    _build_report(root, 1)
    ledger = root / ".sdlc" / "work" / NAME / "decisions.md"
    ledger.write_text(UPGRADE_LINE, encoding="utf-8")
    assert _verdicts(root, capsys)["next"] == "review"


@needs_uv
def test_upgrade_writes_the_record_then_the_tier(tmp_path, capsys, monkeypatch) -> None:
    """R4: refused unless verdicts names it; then the record, then sdlc.py's tier and scaffolds."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root, folder = _tier1_run(tmp_path, ledger=None)
    code, out = _upgrade(root, capsys)
    assert code == 1 and "not 'upgrade'" in out["refusals"][0], out
    assert not list((folder / "build").glob("*.upgraded.md"))
    (folder / "decisions.md").write_text(UPGRADE_LINE, encoding="utf-8")
    code, out = _upgrade(root, capsys)
    assert code == 0, out
    assert (out["change"], out["round"], out["decision"]) == (NAME, 2, "D1")
    assert (out["tier"], out["stage"], out["created"], out["kept"]) == (2, "plan", ["spec.md"], [])
    assert (folder / "build" / "round-2.upgraded.md").read_text() == "UPGRADED: D1\n"
    meta = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    assert (meta["id"], meta["tier"], meta["stage"]) == ("008", "2", "plan")


@needs_uv
def test_upgrade_moves_no_head(tmp_path, capsys, monkeypatch) -> None:
    """R4: it commits nothing, and writes only the change's folder."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root, _ = _tier1_run(tmp_path)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "the run so far")
    head = _head(root)
    code, out = _upgrade(root, capsys)
    assert code == 0 and _head(root) == head, out
    changed = _git(root, "status", "--porcelain").splitlines()
    assert changed and all(f".sdlc/work/{NAME}/" in line for line in changed), changed


@needs_uv
def test_an_upgrade_cut_short_finishes_on_rerun(tmp_path, capsys, monkeypatch) -> None:
    """R4: the record written, the tier still 1: verdicts names upgrade again, and the rerun sets
    the tier without a second record."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root, folder = _tier1_run(tmp_path)
    (folder / "build" / "round-2.upgraded.md").write_text("UPGRADED: D1\n", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["upgrading"]) == ("upgrade", "D1"), out
    code, out = _upgrade(root, capsys)
    assert (code, out["round"], out["tier"]) == (0, 2, 2), out
    assert [p.name for p in (folder / "build").glob("*.upgraded.md")] == ["round-2.upgraded.md"]
    assert (folder / "build" / "round-2.upgraded.md").read_text() == "UPGRADED: D1\n"


@needs_uv
def test_no_second_upgrade(tmp_path, capsys, monkeypatch) -> None:
    """R5: once upgraded, a later upgrade answer is no upgrade, and the command refuses."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root, folder = _tier1_run(tmp_path)
    assert _upgrade(root, capsys)[0] == 0
    ledger = folder / "decisions.md"
    ledger.write_text(
        ledger.read_text(encoding="utf-8")
        + "- [x] D2 (code round 2, blocking): Bigger still? → decided: upgrade to Tier 2 again\n",
        encoding="utf-8",
    )
    assert _verdicts(root, capsys)["next"] != "upgrade"
    code, out = _upgrade(root, capsys)
    assert code == 1 and out["refusals"], out
    assert [p.name for p in (folder / "build").glob("*.upgraded.md")] == ["round-2.upgraded.md"]
    assert not hasattr(factory, "cmd_downgrade")


@pytest.mark.portable
@pytest.mark.parametrize(
    "record, problem",
    [
        ("Upgraded on the person's word.\n", "doesn't open with UPGRADED"),
        ("UPGRADED: D2\n", "D2"),
    ],
)
def test_a_bad_upgrade_record_stops_the_run(tmp_path, capsys, record, problem) -> None:
    """A record that won't read, or names no decided upgrade answer, is a stop, never a guess."""
    root, folder = _tier1_run(tmp_path)
    _upgraded(root, folder)
    (folder / "build" / "round-2.upgraded.md").write_text(record, encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"]) == ("stop", "rerun"), out
    assert any(problem in p for p in out["problems"]), out["problems"]


def _approved(folder: Path) -> None:
    """Step 3 after the upgraded spec's yes: `write-spec`, then `stage design` and `stage build`."""
    (folder / "spec.md").write_text(
        "# 008 — spec\n\n1. **R1.** Written.\n", encoding="utf-8", newline="\n"
    )
    intent = folder / "intent.md"
    intent.write_text(
        intent.read_text(encoding="utf-8").replace("stage: plan", "stage: build"),
        encoding="utf-8",
        newline="\n",
    )


@pytest.mark.portable
def test_an_upgraded_run_specs_then_builds_round_p(tmp_path, capsys) -> None:
    """R6: `spec` at P while the stage isn't build, `written` once the spec is, then `build`."""
    root, folder = _tier1_run(tmp_path)
    _upgraded(root, folder)
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["written"]) == ("spec", 2, False), out
    assert out["upgraded"]["round"] == 2 and out["upgraded"]["decision"] == "D1"
    (folder / "spec.md").write_text("# 008 — spec\n\nWritten.\n", encoding="utf-8")
    _run(capsys, factory.cmd_stage, root, "008", "design")
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["written"]) == ("spec", 2, True), out
    _run(capsys, factory.cmd_stage, root, "008", "build")
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["limit"]) == ("build", 2, 4), out
    _build_report(root, 2)
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["missing"]) == ("review", 2, FULL), out


@pytest.mark.portable
def test_an_upgraded_run_counts_its_rounds_from_p(tmp_path, capsys) -> None:
    """R6: the limit, `exhausted` and the light depth's places all count from round P."""
    root, folder = _tier1_run(tmp_path)
    _upgraded(root, folder)
    _approved(folder)
    for n in (2, 3):
        _round(root, n, code="CHANGES")
        _verified(root, n, kept=[f"code: code fix {n}"])
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["limit"]) == ("rework", 3, 4), out
    _round(root, 4, code="CHANGES")
    _verified(root, 4, kept=["code: code fix 4"])
    out = _verdicts(root, capsys)
    assert (out["next"], out["exhausted"]) == ("approve", True), out

    root, folder = _tier1_run(tmp_path / "b", config=LISTED)
    _touch(root, "src/a.py")
    _upgraded(root, folder)
    _approved(folder)
    for n in (2, 3):
        _build_report(root, n)
        _review(root, n, "code", "VERDICT: CHANGES", f"src/a.py:{n}: move it")
        _verified(root, n, kept=[f"code: src/a.py:{n}: move it"])
    out = _verdicts(root, capsys)
    assert (out["depth"], out["limit"]) == ("light", 3), out["why"]


def test_the_spec_prompt_names_the_upgrade(tmp_path, capsys, claude) -> None:
    """R7: the round, the question and the answer, and the build so far; the reply only in runs/."""
    root, folder = _tier1_run(tmp_path)
    _upgraded(root, folder)
    scaffold = (folder / "spec.md").read_bytes()
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
    assert code == 0 and out["to"].endswith("runs/spec-draft.md"), out
    prompt = claude()[-1]["argv"][1]
    assert "Draft spec.md" in prompt and "round 2" in prompt and "D1" in prompt
    assert UPGRADE_Q in prompt and "Upgrade to Tier 2: keep 30 days" in prompt
    assert "build so far" in prompt
    assert (folder / "spec.md").read_bytes() == scaffold, "spec.md waits for write-spec"


def test_the_upgraded_build_resumes_the_builder_into_round_p(tmp_path, capsys, claude) -> None:
    """R8: the builder's own session, told the answer and the spec, its report a new round-P."""
    root, folder = _tier1_run(tmp_path)
    (folder / "runs").mkdir()
    (folder / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")
    _upgraded(root, folder)
    _approved(folder)
    first = (folder / "build" / "round-1.md").read_bytes()
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and out["to"].endswith("build/round-2.md"), out
    argv = claude()[-1]["argv"]
    assert argv[-2:] == ["--resume", "s-1"], "resumed, never a new session"
    prompt = argv[1]
    assert "D1" in prompt and "Upgrade to Tier 2: keep 30 days" in prompt
    assert "Tier 2" in prompt and "spec.md" in prompt and "plan.md" not in prompt
    assert "round 2" in prompt and "test first" in prompt
    assert (folder / "build" / "round-2.md").read_text().startswith("the report")
    assert (folder / "build" / "round-1.md").read_bytes() == first, "never added to round 1"
    assert (folder / "runs" / "builder.sessions").read_text() == "s-1\n"


def test_decided_refuses_while_an_upgrade_is_under_way(tmp_path, capsys, claude) -> None:
    """R9: the upgrading decision never, and no decision at upgrade, spec or round P's build."""
    other = "- [x] D2 (builder round 1, blocking): CSV or JSON? → decided: CSV\n"
    root, folder = _tier1_run(tmp_path, UPGRADE_LINE + other)
    (folder / "runs").mkdir()
    (folder / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")

    def refused(decision: str) -> list[str]:
        code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, decision)
        assert code == 1, out
        return out["refusals"]

    assert _verdicts(root, capsys)["next"] == "upgrade"
    assert refused("D1") and refused("D2")
    _upgraded(root, folder)
    assert _verdicts(root, capsys)["next"] == "spec"
    assert refused("D1") and refused("D2")
    _approved(folder)
    assert _verdicts(root, capsys)["next"] == "build"
    assert refused("D1") and refused("D2")
    _build_report(root, 2)
    assert any("D1" in r for r in refused("D1")), "the upgrading decision, ever"
    assert claude() == [], "no agent ran"


def test_reviewers_and_approver_are_told_of_the_upgrade(tmp_path, capsys, claude) -> None:
    """R10: round P's reviewers, and the approver of an upgraded run."""
    root, folder = _tier1_run(tmp_path)
    _upgraded(root, folder)
    _approved(folder)
    _build_report(root, 2)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    assert code == 0, out
    prompt = claude()[-1]["argv"][1]
    assert "to Tier 2 before this round" in prompt and "spec.md" in prompt
    _round(root, 2)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "approve", None, None)
    assert code == 0, out
    prompt = claude()[-1]["argv"][1]
    assert "upgraded" in prompt and "round 2" in prompt and "D1" in prompt
    assert "spec.md" in prompt


@pytest.mark.portable
def test_start_reports_an_upgrade(tmp_path, capsys) -> None:
    """R11: `upgraded` with its round, decision and answer; null before."""
    root, folder = _tier1_run(tmp_path)
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0 and out["upgraded"] is None, out
    _upgraded(root, folder)
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0 and out["spec"] is True, out
    assert out["upgraded"] == {
        "round": 2,
        "decision": "D1",
        "answer": "Upgrade to Tier 2: keep 30 days",
    }


@pytest.mark.portable
@pytest.mark.parametrize("stage", ["plan", "design", "build"])
def test_fresh_holds_an_upgraded_run(tmp_path, capsys, monkeypatch, stage) -> None:
    """R11: its earlier rounds were gated on the base they had, so nothing moves."""
    root, folder = _tier1_run(tmp_path)
    _upgraded(root, folder)
    _run(capsys, factory.cmd_stage, root, "008", stage)
    _main_moves(root, "one.txt")
    monkeypatch.setattr(factory, "_sdlc", lambda *a: pytest.fail("held: nothing to run"))
    head = _git(root, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.cmd_fresh, root, "008")
    assert (code, out["state"]) == (0, "held"), out
    assert "upgraded" in out["reason"] and _git(root, "rev-parse", "HEAD") == head


@pytest.mark.portable
def test_the_upgraded_record_pattern_is_a_pinned_copy() -> None:
    """R12: `sdlc.py`'s `vet` reads the record by its own copy of the factory's pattern."""
    assert sdlc.run_records.UPGRADED_FILE_RE.match("round-12.upgraded.md").group(1) == "12"


@pytest.mark.portable
def test_an_upgrade_or_spec_record_keeps_the_step_it_paused_at(tmp_path, capsys) -> None:
    """R13: `AFTER:` on an `upgrade` and a `spec` reading, as on a `decide`; none once building."""
    root, folder = _tier1_run(tmp_path, ledger=None)
    _record(root, capsys, _head(root))
    assert _fields(root)["step"] == "review"
    (folder / "decisions.md").write_text(UPGRADE_LINE, encoding="utf-8")
    _record(root, capsys, _head(root))
    assert (_fields(root)["step"], _fields(root)["after"]) == ("upgrade", "review")
    _upgraded(root, folder)
    _record(root, capsys, _head(root))
    assert (_fields(root)["step"], _fields(root)["after"]) == ("spec", "review")
    _approved(folder)
    _record(root, capsys, _head(root))
    assert (_fields(root)["step"], _fields(root)["round"], _fields(root)["after"]) == (
        "build",
        2,
        None,
    )


# ---------------------------------------------------------------- escalations that clear (145)


GATE_REASON = "- ESCALATED: gate: tests/test_nothing_local.py fails on the behaviour record\n"
LOOK_REASON = "- ESCALATED: look: the drafts page reads oddly at phone width\n"


def _escalated_for(tmp_path: Path, capsys, *reasons: str) -> Path:
    """A change at `test` the approver escalated for `reasons`, round 1 built and reviewed, its
    ledger filed by `decisions`."""
    root = _change(tmp_path, stage="test")
    _round(root, 1)
    _decision(root, *reasons)
    _run(capsys, factory.cmd_decisions, root, "008")
    return root


def test_escalation_reasons_read_the_current_decision_alone(tmp_path) -> None:
    """145 R2: each `gate` and `look` line in order; an unknown word is a look; a `D<n>` line is
    the weighing's, never a reason; an archived decision is never read."""
    root = _change(tmp_path, stage="test")
    folder = root / ".sdlc" / "work" / NAME
    _decision(
        root,
        "- ESCALATED: D2: the page size is the product's call\n",
        GATE_REASON,
        "- ESCALATED: taste: the copy is flat\n",
        LOOK_REASON,
    )
    (folder / "decision-1.md").write_text(
        "DECISION: ESCALATE\n\n- ESCALATED: look: an old reason\n", encoding="utf-8"
    )
    assert factory.escalation_reasons(folder) == [
        {"kind": "gate", "text": "tests/test_nothing_local.py fails on the behaviour record"},
        {"kind": "look", "text": "taste: the copy is flat", "risk": None},
        {"kind": "look", "text": "the drafts page reads oddly at phone width", "risk": None},
    ]
    assert factory.approver_weighing(folder)[1].keys() == {"D2"}, "ESCALATED_RE reads D<n> alone"
    for line in (GATE_REASON, LOOK_REASON):
        assert not factory.ESCALATED_RE.match(line)
    (folder / "decision.md").unlink()
    assert factory.escalation_reasons(folder) == []


@pytest.mark.parametrize(
    "line",
    [
        "`- ESCALATED: look: the `drafts` page reads oddly — at phone width`\n",
        "- `ESCALATED: look: the `drafts` page reads oddly — at phone width`\n",
    ],
    ids=["whole-line", "after-bullet"],
)
def test_a_backticked_look_line_is_a_reason(tmp_path, capsys, line) -> None:
    """246 R9: a reason line in one pair of backticks, round the whole line or what follows its
    bullet, reads as the line unwrapped, the backticks inside it kept, and `decisions` files it;
    a quoted example in prose is still no reason."""
    root = _escalated_for(tmp_path, capsys, line, "> - ESCALATED: look: an example in prose\n")
    folder = root / ".sdlc" / "work" / NAME
    text = "the `drafts` page reads oddly — at phone width"
    assert factory.escalation_reasons(folder) == [{"kind": "look", "text": text, "risk": None}]
    assert _ledger_text(root) == f"# Decisions\n\n- [ ] D1 (approver round 1, look): {text}\n"


@pytest.mark.parametrize(
    "line",
    [
        "`- ESCALATED: D2: logging is a policy call`\n",
        "- `ESCALATED: D2: logging is a policy call`\n",
    ],
    ids=["whole-line", "after-bullet"],
)
def test_a_backticked_escalated_default_is_weighed(tmp_path, line) -> None:
    """246 R10: `approver_weighing()` reads a backticked `- ESCALATED: D<n>:` line, in both wrapped
    forms, with the OPTION and WHY lines under it; never as a gate or look reason."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _decision(
        root,
        line,
        "  - OPTION: no — nothing to leak; harder to trace\n",
        "  - WHY: the safer default\n",
    )
    escalated = factory.approver_weighing(folder)[1]
    assert escalated == {
        "D2": {
            "why": "logging is a policy call",
            "options": [{"option": "no", "notes": "nothing to leak; harder to trace"}],
            "chose": "the safer default",
        }
    }, escalated
    assert factory.escalation_reasons(folder) == []


def test_a_look_reason_is_filed_once(tmp_path, capsys) -> None:
    """145 R3: a look reason becomes one `look` line, sourced by the newest round; a gate reason
    none; a rerun writes nothing."""
    root = _escalated_for(tmp_path, capsys, GATE_REASON, LOOK_REASON)
    assert _ledger_text(root) == (
        "# Decisions\n\n- [ ] D1 (approver round 1, look): the drafts page reads oddly at phone "
        "width\n"
    )
    before = _ledger_text(root)
    _, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert out["added"] == [] and _ledger_text(root) == before


def test_a_look_reason_is_filed_again_after_a_restart(tmp_path, capsys) -> None:
    """145 R3, R6: after a restart, the new decision's reason is a new line even with the same
    words, and the old line is history: never open, so never asked."""
    root = _escalated_for(tmp_path, capsys, LOOK_REASON)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decision.md").rename(folder / "decision-1.md")
    assert [d["open"] for d in factory.read_ledger(folder)] == [False], "no current reason"
    _round(root, 2)
    _decision(root, LOOK_REASON)
    _, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert out["added"] == ["D2"], out
    ledger = factory.read_ledger(folder)
    assert [(d["id"], d["source"], d["open"]) for d in ledger] == [
        ("D1", "approver round 1", False),
        ("D2", "approver round 2", True),
    ]


def test_a_look_line_is_counted_in_no_ledger_figure(tmp_path, capsys) -> None:
    """145 R4: a look line is never pending, assumed or garbled, on the factory's, status's and
    the board's readings, and counts in no measured figure."""
    root = _escalated_for(tmp_path, capsys, LOOK_REASON)
    folder = root / ".sdlc" / "work" / NAME
    path = folder / "decisions.md"
    path.write_text(
        path.read_text(encoding="utf-8")
        + "- [ ] D2 (builder round 1, blocking): keep drafts 30 days?\n"
        + "- [ ] D3 (builder round 1, default): page at 50\n"
        + "- [x] D4 (builder round 1, default): log ids → settled by the approver: R4\n",
        encoding="utf-8",
    )
    for pattern in (factory.run_records.LEDGER_RE, sdlc.run_records.LEDGER_RE):
        assert pattern.match("- [ ] D1 (approver round 1, look): it reads oddly")
    reading = sdlc.run_records.reading(folder)
    assert [d["id"] for d in reading["pending"]] == ["D2"]
    assert [d["id"] for d in reading["assumed"]] == ["D3"]
    assert [d["id"] for d in reading["looks"]] == ["D1"] and reading["problems"] == []
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "built")
    found = sdlc.closing._factory_files(root, NAME)
    assert (found["blocking"], found["defaults"], found["defaults_open"],
            found["defaults_settled"]) == (1, 2, 1, 1)  # fmt: skip
    assert _verdicts(root, capsys)["assumed"] == ["D3"]


def test_only_the_person_ticks_a_look_line(tmp_path, capsys) -> None:
    """145 R5: the approver's SETTLED is refused, a landing's yes never confirms one, and it is
    never an upgrade answer."""
    root = _escalated_for(tmp_path, capsys, LOOK_REASON)
    folder = root / ".sdlc" / "work" / NAME
    _decision(root, LOOK_REASON, "- SETTLED: D1: the copy is fine\n")
    before = _ledger_text(root)
    _, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert out["unsettled"] == [{"id": "D1", "why": "D1 is the person's to decide"}], out
    assert _ledger_text(root) == before
    pre = {"undone": {"items": []}, "checks": {"checks": []}}
    parts = factory.landing.land_parts(folder, pre)
    assert parts["assumed"] == [], "a look is no default to confirm"
    (folder / "notes.md").write_text("# Notes\n", encoding="utf-8")
    factory.landing._dispose(root, folder, pre)
    assert _ledger_text(root) == before, "the landing's yes ticks no look line"
    path = folder / "decisions.md"
    path.write_text(before.replace("- [ ] D1", "- [x] D1").replace(
        "width\n", "width → decided: upgrade to Tier 2\n"), encoding="utf-8")  # fmt: skip
    assert factory.upgrade_answer(factory.read_ledger(folder)) is None


def test_ask_lists_look_items_and_the_gate(tmp_path, capsys) -> None:
    """145 R11: a look line is an item replying to decision.md; `gate` says each gate reason and
    whether it is cleared; with `--answered`, a look never means rebuild, and an uncleared gate
    reason alone means `gate`."""
    root = _escalated_for(tmp_path, capsys, GATE_REASON, LOOK_REASON)
    code, out = _run(capsys, factory.cmd_ask, root, "008", None)
    assert code == 0, out
    assert out["items"] == [{
        "id": "D1", "kind": "look", "source": "approver round 1", "reply": "decision.md",
        "question": "the drafts page reads oddly at phone width", "options": [], "why": None,
        "escalated": None, "confirm": None, "risk": None, "choices": factory.LOOK_CHOICES,
    }]  # fmt: skip
    assert out["gate"] == {
        "reasons": [{"text": "tests/test_nothing_local.py fails on the behaviour record",
                     "cleared": False}],
        "record": f".sdlc/work/{NAME}/build/gate.md",
    }  # fmt: skip
    _answer(root, "D1", "seen")
    out = _run(capsys, factory.cmd_ask, root, "008", "D1")[1]
    assert (out["next"], out["then"]) == ("gate", "sdlc.py gate 008"), out


def test_ask_gives_each_look_its_risk_and_choices(tmp_path, capsys) -> None:
    """465 R6: each open look item carries its risk (null for a look filed before risk lines) and
    three fixed choices, each with what it records; `seen` is offered no more."""
    root = _escalated_for(tmp_path, capsys, RISKY_LOOK, "- ESCALATED: look: an old look\n")
    path = root / ".sdlc" / "work" / NAME / "decisions.md"
    assert path.read_text(encoding="utf-8").count("  - RISK:") == 1
    out = _run(capsys, factory.cmd_ask, root, "008", None)[1]
    assert [(i["id"], i["risk"]) for i in out["items"]] == [
        ("D1", {"severity": "medium", "breaks": "a phone user can't read the drafts list"}),
        ("D2", None),
    ], out["items"]
    assert out["items"][0]["choices"] == [
        {"choice": "accept as built", "records": "accepted as built"},
        {"choice": "file it", "records": (
            "file as seed: <title> or file as bug: <severity>: <path>[, <path>…]: <title>"
        )},
        {"choice": "fix it", "records": "fix: <words>"},
    ]  # fmt: skip
    assert all("seen" not in str(c) for c in out["items"][0]["choices"])


def test_ask_says_ship_once_a_look_is_seen_and_no_gate_is_owed(tmp_path, capsys) -> None:
    """145 R11: a look acknowledged in the person's own words is no rebuild."""
    root = _escalated_for(tmp_path, capsys, LOOK_REASON)
    _answer(root, "D1", "checked it at 390px: it reads fine")
    out = _run(capsys, factory.cmd_ask, root, "008", "D1")[1]
    assert out["next"] == "ship" and out["gate"] is None, out


def test_a_restart_makes_a_look_line_history(tmp_path, capsys) -> None:
    """145 R6: once a restart archives the decision that filed an open look line, the line is in
    none of `ask`'s items, `needs_of()`'s needs or the landing's signals."""
    root = _escalated_for(tmp_path, capsys, LOOK_REASON)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decision.md").rename(folder / "decision-1.md")
    _round(root, 2)
    _decision(root, GATE_REASON)
    _run(capsys, factory.cmd_decisions, root, "008")
    assert _ledger_text(root).count("- [ ] D1 (approver round 1, look)") == 1, "kept as written"
    out = _run(capsys, factory.cmd_ask, root, "008", None)[1]
    assert out["items"] == [], out
    reading = sdlc.run_records.reading(folder)
    assert reading["looks"] == []
    rec = {"stage": "test", "problems": [], **reading}
    assert sdlc.needs_of(rec) == ["gate it green"]
    cfg = factory.load_config(root)[0]
    signals, _ = factory.landing.land_signals(folder, root, "ESCALATE", cfg, pre={})
    assert "decisions still open or assumed in decisions.md" not in signals, signals


RECONSIDER_NOTE = (
    "## Reconsider the approach\n\nThe approach is sound. Only its scope was too narrow.\n"
    "Widen it next time.\n\n## Notes\n\nNothing else.\n"
)
RECONSIDER_LOOK = "reconsider the approach — The approach is sound."


RECONSIDER_FILED = (
    f"- [ ] D1 (approver round 1, blocking): {RECONSIDER_LOOK}\n"
    "  - OPTION: restart — the decision kept, the run started again from the spec on another "
    "approach; every round is run again\n"
    "  - OPTION: keep as built — the build stands as it is; the approach is never reconsidered\n"
    "  - WHY: the approver's `## Reconsider the approach` section in decision.md says why\n"
)


def test_reconsider_is_filed_as_a_restart_choice(tmp_path, capsys) -> None:
    """465 R9: a `## Reconsider the approach` section is filed as a blocking line, its options
    `restart` then `keep as built`, never a look, and never a question the running build stops
    for; while open it is `decide D1`; answered with a restart, `ask` says restart, `needs_of()`
    names the build and no patch round is offered; answered `keep as built`, nothing more."""
    root = _escalated_for(tmp_path, capsys, RECONSIDER_NOTE)
    folder = root / ".sdlc" / "work" / NAME
    assert _ledger_text(root) == f"# Decisions\n\n{RECONSIDER_FILED}"
    assert _run(capsys, factory.cmd_decisions, root, "008")[1]["pending"] == []
    assert _verdicts(root, capsys)["pending"] == [], "the loop never stops for it"
    out = _run(capsys, factory.cmd_ask, root, "008", None)[1]
    assert [(i["id"], i["kind"], i["reply"], i["question"]) for i in out["items"]] == [
        ("D1", "blocking", "decision.md", RECONSIDER_LOOK)
    ], out
    assert [o["option"] for o in out["items"][0]["options"]] == ["restart", "keep as built"]
    rec = {"stage": "test", "id": "008", "problems": [], **sdlc.run_records.reading(folder)}
    rec["needs"] = sdlc.needs_of(rec)
    assert rec["needs"] == ["decide D1", "reconsider the approach"]
    assert sdlc.decide_step(rec) == "/sdlc-factory:decide 008" and not sdlc.answered(rec)
    # A patch round never stands in for a restart, however the build is answered.
    _answer(root, "D1", "restart")
    path = folder / "decisions.md"
    path.write_text(path.read_text(encoding="utf-8")
                    + "- [x] D2 (code round 1, default): page at 50 → decided: 100\n",
                    encoding="utf-8")  # fmt: skip
    out = _run(capsys, factory.cmd_ask, root, "008", "D1")[1]
    assert (out["next"], out["then"]) == ("restart", "/sdlc-factory:build 008"), out
    assert "D1" not in [u["id"] for u in out["unbuilt"]], "a restart is never an unbuilt answer"
    assert "D1" not in [u["id"] for u in sdlc.run_records.unbuilt(folder)]
    rec = {"stage": "test", "id": "008", "problems": [], **sdlc.run_records.reading(folder)}
    rec["needs"] = sdlc.needs_of(rec)
    assert "restart it: /sdlc-factory:build 008" in rec["needs"], rec["needs"]
    assert not sdlc.answered(rec)
    assert factory.patch_round.patch_offer(root, folder, "test") == (None, None)
    path.write_text(path.read_text(encoding="utf-8").replace("→ decided: restart",
                                                             "→ decided: keep as built"),
                    encoding="utf-8")  # fmt: skip
    rec = {"stage": "test", "id": "008", "problems": [], **sdlc.run_records.reading(folder)}
    assert not any(n.startswith(("restart", "reconsider")) for n in sdlc.needs_of(rec))
    out = _run(capsys, factory.cmd_ask, root, "008", "D1")[1]
    assert out["next"] == "rebuild", "kept as built, the other answer is a patch round's"
    offer, _ = factory.patch_round.patch_offer(root, folder, "test")
    assert offer is not None and [a["id"] for a in offer["answers"]] == ["D2"], offer


def test_an_old_reconsider_line_is_history_after_a_restart(tmp_path, capsys) -> None:
    """465 R9: a restart archives the decision; the reconsider line it filed is history, never
    pending, never open to ship, never unbuilt; the new decision's section is filed again for its
    own round."""
    root = _escalated_for(tmp_path, capsys, RECONSIDER_NOTE)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decision.md").rename(folder / "decision-1.md")
    assert factory.escalation_reasons(folder) == []
    assert [(d["id"], d["open"], d["current"]) for d in factory.read_ledger(folder)] == [
        ("D1", False, False)
    ]
    reading = sdlc.run_records.reading(folder)
    assert (reading["reconsider"], reading["pending"], reading["restart"]) == (False, [], False)
    assert sdlc.run_records.open_ledger(folder)["blocking"] == []
    _round(root, 2)
    _decision(root, RECONSIDER_NOTE)
    assert _run(capsys, factory.cmd_decisions, root, "008")[1]["added"] == ["D2"]
    assert [d["id"] for d in sdlc.run_records.reading(folder)["pending"]] == ["D2"]
    assert [d["id"] for d in sdlc.run_records.open_ledger(folder)["blocking"]] == ["D2"]


@pytest.mark.parametrize(
    ("section", "look"),
    [
        ("## Reconsider the approach\n\nSplit it.\nThen the CSV.\n", "Split it."),
        ("  ## Reconsider the approach  \nDrop R3, then\nretry. More.\n", "Drop R3, then retry."),
        ("## Reconsider the approach\n\n## Notes\n\nx\n", None),
        ("## Reconsider the approach\n\nNo full stop at all\n", "No full stop at all"),
    ],
    ids=["two-lines", "wrapped", "empty", "no-stop"],
)
def test_the_reconsider_look_is_the_sections_first_sentence(section, look) -> None:
    """262: the look's text, in `factory.py` and core's pinned copy alike."""
    text = "DECISION: ESCALATE\n\nWhy.\n\n" + section
    want = "reconsider the approach" + (f" — {look}" if look else "")
    assert factory.run_records.reconsider_look(text) == want
    assert sdlc.run_records.reconsider_look(text) == want
    assert factory.run_records.reconsider_look("DECISION: ESCALATE\n\nWhy.\n") is None


# ---------------------------------------------------------------- an ESCALATE carries only choices

RISKY_LOOK = (
    "- ESCALATED: look: the drafts page reads oddly at phone width\n"
    "  - RISK: medium: a phone user can't read the drafts list\n"
)
SHOWN_LINES = (
    "- SHOWN: the copy on the drafts page — it reads flat\n"
    "  `- SHOWN: where the reading comes from — the log, not the board`\n"
    "- `SHOWN: a test leans on the session's settings — it may flake`\n"
    "- SHOWN: a cause written up — with no fix,\n"
    "    which a later change may take\n"
    "- SHOWN: the copy on the drafts page — it reads flat\n"
)
SHOWN_READ = [
    "the copy on the drafts page — it reads flat",
    "where the reading comes from — the log, not the board",
    "a test leans on the session's settings — it may flake",
    "a cause written up — with no fix, which a later change may take",
]


@pytest.mark.parametrize("head", ["DECISION: READY", "DECISION: ESCALATE"])
def test_shown_lines_read_in_every_shape(tmp_path, capsys, head) -> None:
    """465 R1: each `- SHOWN:` line of the current decision, in order and once, at any indent,
    unwrapped, its deeper lines joined; never an archive's, never a reason, never a ledger line."""
    root = _change(tmp_path, stage="test")
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    _decision(root, SHOWN_LINES, RISKY_LOOK if head.endswith("ESCALATE") else "", head=head)
    (folder / "decision-1.md").write_text(
        "DECISION: ESCALATE\n\n- SHOWN: an old note — from a restart\n", encoding="utf-8"
    )
    assert factory.landing.decision_shown(folder) == SHOWN_READ
    assert all(r["kind"] != "gate" and "SHOWN" not in r["text"]
               for r in factory.escalation_reasons(folder))  # fmt: skip
    _run(capsys, factory.cmd_decisions, root, "008")
    ledger = folder / "decisions.md"
    filed = ledger.read_text(encoding="utf-8") if ledger.is_file() else ""
    assert "SHOWN" not in filed and "copy on the drafts" not in filed, filed
    assert (
        sdlc.run_records.shown_items(
            (folder / "decision.md").read_text(encoding="utf-8").splitlines()
        )
        == SHOWN_READ
    )
    (folder / "decision.md").unlink()
    assert factory.landing.decision_shown(folder) == []


@pytest.mark.parametrize(
    ("text", "shown", "unchecked"),
    [
        ("- UNCHECKED: the CSV — no reviewer ran it\n  - SHOWN: the copy — it reads flat\n",
         ["the copy — it reads flat"], ["the CSV — no reviewer ran it"]),
        ("- SHOWN: the copy — it reads flat\n  - UNCHECKED: the CSV — no one ran it\n",
         ["the copy — it reads flat"], ["the CSV — no one ran it"]),
        ("  `- UNCHECKED: the diff's tail — unread`\n- `SHOWN: a flake — maybe`\n",
         ["a flake — maybe"], ["the diff's tail — unread"]),
        ("- UNCHECKED: the layout — nobody looked,\n    which a shot would show\n"
         "- SHOWN: the copy — flat\n",
         ["the copy — flat"], ["the layout — nobody looked, which a shot would show"]),
        ("- UNCHECKED: the CSV — unrun\n- SHOWN: the copy — flat\n- UNCHECKED: the CSV — unrun\n",
         ["the copy — flat"], ["the CSV — unrun"]),
    ],
    ids=["shown-under-unchecked", "unchecked-under-shown", "backticks", "wrapped", "repeated"],
)  # fmt: skip
def test_both_kinds_of_note_read_apart(text, shown, unchecked) -> None:
    """831 R2: `- UNCHECKED:` notes are read by `shown_items()`'s rule, and either reader ends a
    note at the next line of either kind, so neither is read as, or joined into, the other."""
    lines = text.splitlines()
    for records in (sdlc.run_records, factory.run_records):
        assert records.shown_items(lines) == shown
        assert records.unchecked_items(lines) == unchecked


UNCHECKED_LINES = (
    "- UNCHECKED: the CSV export — no reviewer ran it\n"
    "  `- UNCHECKED: the phone layout — nobody looked`\n"
)


@pytest.mark.parametrize(
    "notes", [SHOWN_LINES, UNCHECKED_LINES, UNCHECKED_LINES + SHOWN_LINES],
    ids=["shown", "unchecked", "both"],
)  # fmt: skip
def test_an_escalate_of_shown_notes_alone_is_no_reason(tmp_path, capsys, notes) -> None:
    """465 R4, 831 R5: an ESCALATE whose only lines are `- SHOWN:` or `- UNCHECKED:` notes is
    `NO_REASON`, the approver's to mend under `no-reason`, whose prompt says a SHOWN line goes on a
    READY; neither kind is a gate or a look reason, and neither files a ledger line."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    _decision(root, notes)
    assert factory.escalation_reasons(folder) == [], factory.escalation_reasons(folder)
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
    assert out["problems"] == [factory.NO_REASON], out["problems"]
    unreasoned = factory.run_state.unreasoned(folder, factory.read_ledger(folder), "ESCALATE")
    assert unreasoned == [factory.NO_REASON], unreasoned
    assert factory.mend_causes("approver", out["problems"]) == ["no-reason"]
    _run(capsys, factory.cmd_decisions, root, "008")
    ledger = folder / "decisions.md"
    filed = ledger.read_text(encoding="utf-8") if ledger.is_file() else ""
    assert "SHOWN" not in filed and "UNCHECKED" not in filed and "CSV" not in filed, filed
    said = factory.prompt_part("mend", "reason")
    assert "`- SHOWN:`" in said and "READY" in said, said


@pytest.mark.parametrize(
    ("under", "risk"),
    [
        ("  - RISK: High: the copy ships wrong\n", ("high", "the copy ships wrong")),
        ("  `- RISK: medium: a flake`\n", ("medium", "a flake")),
        ("  - `RISK: low: nothing much`\n", ("low", "nothing much")),
        ("    - RISK: CRITICAL: drafts are lost,\n      every one of them\n",
         ("critical", "drafts are lost, every one of them")),
        ("\n  - RISK: high: after a blank line\n", ("high", "after a blank line")),
        ("  - RISK: severe: not a word of the four\n", None),
        ("- RISK: high: not indented under it\n", None),
        ("  - RISK high: no colon after the word\n", None),
        ("", None),
    ],
    ids=["mixed-case", "wrapped", "after-bullet", "joined", "blank-line", "bad-word",
         "not-under", "no-colon", "none"],
)  # fmt: skip
def test_a_look_risk_reads_in_every_shape(tmp_path, capsys, under, risk) -> None:
    """465 R5: a look's risk is the line indented under it, its word in any case, unwrapped, its
    deeper lines joined; `decisions` files it under the look's ledger line, and `read_ledger()`
    gives it back as `risk`, core's `reasons()` reading the same."""
    root = _change(tmp_path, stage="test")
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    _decision(root, "- ESCALATED: look: the copy\n", under, "- ESCALATED: gate: a test fails\n")
    want = {"severity": risk[0], "breaks": risk[1]} if risk else None
    reasons = factory.escalation_reasons(folder)
    assert reasons[0] == {"kind": "look", "text": "the copy", "risk": want}, reasons
    lines = (folder / "decision.md").read_text(encoding="utf-8").splitlines()
    assert sdlc.run_records.reasons(lines) == reasons
    _run(capsys, factory.cmd_decisions, root, "008")
    filed = f"  - RISK: {risk[0]}: {risk[1]}\n" if risk else ""
    assert _ledger_text(root) == (
        f"# Decisions\n\n- [ ] D1 (approver round 1, look): the copy\n{filed}"
    )
    assert factory.read_ledger(folder)[0]["risk"] == want


def test_a_look_without_its_risk_is_mended(tmp_path, capsys) -> None:
    """465 R5: a current look on an ESCALATE with no risk that reads is a stop the approver mends
    under `no-reason`, its problem naming the look and the line that fixes it; with the risk given,
    the run is done."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    _decision(root, "- ESCALATED: look: the copy\n  - RISK: severe: it reads flat\n")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
    assert out["problems"] == [factory.run_state.no_risk_text("the copy")], out["problems"]
    assert (
        "`  - RISK: <critical|high|medium|low>: <what breaks if it is wrong>`"
        in (out["problems"][0])
    )
    assert factory.mend_causes("approver", out["problems"]) == ["no-reason"]
    state = {**out, "round": 1}
    told = factory._task_prompt(root, folder, state, "mend", "approver", None)[0]
    assert "`the copy`" in told and "- RISK:" in told, told
    _decision(root, "- ESCALATED: look: the copy\n  - RISK: low: it reads flat\n")
    assert _verdicts(root, capsys)["next"] == "done"


LOOK_ANSWERS = {
    "D1": "fix: widen the list to the screen",
    "D2": "accepted as built",
    "D3": "file as seed: tidy the drafts copy",
    "D4": "seen",
    "D5": "checked it at 390px: it reads fine",
}


def _look_fix_fixture(tmp_path: Path, capsys) -> tuple[Path, Path]:
    """465 R8: an ESCALATE whose five looks are answered each way, and an older round's look,
    history, answered `fix:` too."""
    looks = [f"- ESCALATED: look: look {n}\n  - RISK: low: a thing breaks\n" for n in range(1, 6)]
    root = _escalated_for(tmp_path, capsys, *looks)
    folder = root / ".sdlc" / "work" / NAME
    for ident, answer in LOOK_ANSWERS.items():
        _answer(root, ident, answer)
    path = folder / "decisions.md"
    path.write_text(path.read_text(encoding="utf-8")
                    + "- [x] D6 (approver round 0, look): look 1 → decided: fix: an old one\n",
                    encoding="utf-8")  # fmt: skip
    return root, folder


def _patch_done(root: Path, folder: Path, k: int, report: str) -> None:
    """Patch round `k` done, its ask and done records vouched, its report `report`."""
    for record, text in (("ask", "BASE-TREE: " + "a" * 40 + "\n"), ("done", "DONE\n")):
        path = factory.patch_path(folder, k, record)
        factory._vouch(root, folder, path, text)
        path.write_text(text, encoding="utf-8", newline="\n")
    factory.patch_path(folder, k, "report").write_text(report, encoding="utf-8", newline="\n")


def test_a_look_answered_fix_is_built_by_a_patch_round(tmp_path, capsys) -> None:
    """465 R8: a current look answered `fix:` is an answer the build doesn't follow until a done
    patch round's report says `- BUILT:` for it; accepted, filed, `seen` or other words never are,
    nor a look a restart made history. Until then `ask` says rebuild, `patch_offer()` offers the
    round on the ESCALATE, and core's reading says `build answers D1`."""
    root, folder = _look_fix_fixture(tmp_path, capsys)
    assert [(u["id"], u["why"]) for u in factory.unbuilt_answers(root, folder)] == [
        ("D1", "changed")
    ]
    out = _run(capsys, factory.cmd_ask, root, "008", "D1,D2,D3,D4,D5")[1]
    assert (out["next"], out["then"]) == ("rebuild", "/sdlc-factory:build 008"), out
    offer, _ = factory.patch_round.patch_offer(root, folder, "test")
    assert [(a["id"], a["answer"]) for a in offer["answers"]] == [("D1", LOOK_ANSWERS["D1"])]
    ledger = factory._slot_dir(root) / factory.run_records.RECORDS_LEDGER
    rec = {"stage": "test", "id": "008", "problems": [], "decision": "ESCALATE",
           **sdlc.run_records.reading(folder, ledger)}  # fmt: skip
    assert sdlc.needs_of(rec) == ["build answers D1"], sdlc.needs_of(rec)
    _patch_done(root, folder, 1, "Patched.\n- BUILT: D1: widened the list\n")
    assert factory.unbuilt_answers(root, folder) == []
    assert sdlc.run_records.unbuilt(folder, ledger) == []
    assert _run(capsys, factory.cmd_ask, root, "008", "D1")[1]["next"] == "ship"


# ---------------------------------------------------------------- the version a decision approved


def _write_ledger(root: Path, text: str) -> Path:
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decisions.md").write_text("# Decisions\n\n" + text, encoding="utf-8")
    return folder


VERSIONED = (
    "- [x] D1 (builder round 1, blocking): Approve the board? → decided: approved @ fig-v12\n"
    "- [x] D2 (builder round 1, blocking): Keep drafts? → decided: approved\n"
    "- [x] D3 (code round 1, default): Page at 50? → decided by autopilot: 50 @ v2\n"
    "- [x] D4 (builder round 1, default): Log ids? → settled by the approver: spec R4 @ v1\n"
    "- [x] D5 (builder round 1, default): Trim logs @ v1 → superseded by D6\n"
    "- [ ] D6 (builder round 1, default): Use the board @ v3\n"
    "- [x] D7 (approver round 1, look): Check the drawer → decided: seen @ v4\n"
    "- [x] D8 (builder round 1, blocking): Approve the doc? → decided: approved @ fig v12\n"
    "- [x] D9 (builder round 1, blocking): Approve the doc? → decided: approved @v12\n"
)


def test_a_decided_line_carries_the_version_approved(tmp_path) -> None:
    """274 R1: a line the person decided ending ` @ <token>` gives that token as its version;
    autopilot's, a settled, superseded or open line, a look, and an answer with no ` @ <token>`
    at its end give none. `answer` keeps the whole text."""
    folder = _write_ledger(_change(tmp_path), VERSIONED)
    by_id = {d["id"]: d for d in factory.read_ledger(folder)}
    assert {i: d["version"] for i, d in by_id.items()} == {
        "D1": "fig-v12", "D2": None, "D3": None, "D4": None, "D5": None, "D6": None,
        "D7": None, "D8": None, "D9": None,
    }  # fmt: skip
    assert by_id["D1"]["answer"] == "approved @ fig-v12"
    assert factory.answer_version("approved @ fig-v12") == ("approved", "fig-v12")
    assert factory.answer_version("approved") == ("approved", None)


PLAIN_LEDGER = (
    "- [x] D1 (builder round 1, blocking): Approve the board? → decided: approved{v}\n"
    "- [x] D2 (code round 1, default): Page at 50? → decided: the assumed default, confirmed{v}\n"
    "- [x] D3 (builder round 1, blocking): Upgrade? → decided: upgrade to Tier 2: retention{v}\n"
    "- [x] D4 (builder round 1, blocking): Move R3? → decided: move R3 to Verification{v}\n"
    "- [x] D5 (builder round 1, default): Trim? → decided: the assumed default, confirmed when "
    "landing\n"
    "- [ ] D6 (builder round 1, default): Log ids?\n"
    "  - OPTION: no — less noise\n"
    "- [ ] D7 (security round 1, blocking): Keep 30 days?\n"
)


def test_a_versioned_line_reads_as_today_for_every_reader(tmp_path) -> None:
    """274 R2: ` @ <version>` on a decided line changes nothing any reader that doesn't know
    about versions reads: the line regex, `read_ledger()`'s other keys, `run_records.py`'s
    readers, and the upgrade and move answers."""
    folder = _write_ledger(_change(tmp_path), PLAIN_LEDGER.format(v=""))
    fr = sdlc.run_records
    keys = ("decided", "open", "decided_by", "settled", "superseded_by", "options", "why", "text")

    def read() -> tuple:
        ledger = factory.read_ledger(folder)
        lines = (folder / "decisions.md").read_text(encoding="utf-8").splitlines()
        matched = [ln for ln in lines if factory.run_records.LEDGER_RE.match(ln)]
        return (
            [{k: d[k] for k in ("id", "kind", "source", *keys)} for d in ledger],
            len(matched), fr.reading(folder), fr.open_ledger(folder), fr.confirmed_defaults(folder),
        )  # fmt: skip

    plain, plain_answers = read(), [d["answer"] for d in factory.read_ledger(folder)]
    _write_ledger(folder.parents[2], PLAIN_LEDGER.format(v=" @ v2"))
    assert read() == plain
    versioned = factory.read_ledger(folder)
    assert [d["answer"] for d in versioned[:4]] == [a + " @ v2" for a in plain_answers[:4]]
    assert factory.UPGRADE_ANSWER_RE.match(versioned[2]["answer"])
    assert factory.MOVE_ANSWER_RE.match(versioned[3]["answer"])


def test_a_kept_default_with_a_version_is_still_kept(tmp_path, capsys) -> None:
    """274 R3: a default kept `@ <version>` is kept: `ask` says ship, not rebuild, and a
    reviewer's default kept so is still one the build must have made."""
    root = _change(tmp_path, stage="test")
    _build_report(root, 1, PAGING)
    _run(capsys, factory.cmd_decisions, root, "008")
    _decision(root, "- ESCALATED: D1: the product's call\n")
    _answer(root, "D1", factory.run_records.KEPT_ANSWER + " @ v3")
    out = _run(capsys, factory.cmd_ask, root, "008", "D1")[1]
    assert out["next"] == "ship" and out["unbuilt"] == [], out
    root = _reviewer_default(tmp_path / "reviewer", capsys)
    _answer(root, "D1", factory.run_records.KEPT_ANSWER)
    _answer(root, "D2", factory.run_records.KEPT_ANSWER + " @ v3")
    out = _run(capsys, factory.cmd_ask, root, "008", "D1,D2")[1]
    assert out["next"] == "rebuild", out
    assert [u["id"] for u in out["unbuilt"]] == ["D2"], out


@pytest.mark.parametrize(
    ("report", "named"),
    [
        ("- VERSION: D1: fig-v10\n", "fig-v10"),
        ("", None),
        ("- VERSION: D1:  fig-v12 \n", "same"),
        ("```\n- VERSION: D1: fig-v12\n```\n", None),
    ],
    ids=["another", "none", "same", "fenced"],
)
def test_a_report_naming_another_version_is_a_mismatch(tmp_path, report, named) -> None:
    """274 R6: the newest unfenced `- VERSION: D<n>:` line in the builder reports up to the
    round is compared, trimmed, with the version approved: another one, or none, is a mismatch."""
    root = _change(tmp_path)
    folder = _write_ledger(
        root, "- [x] D1 (builder round 1, blocking): Approve the board? → decided: ok @ fig-v12\n"
    )
    _build_report(root, 1, "- VERSION: D1: fig-v9\n" if named == "fig-v10" else "")
    _build_report(root, 2, report)
    _build_report(root, 3, "- VERSION: D1: later\n")
    found = factory.version_mismatches(folder, 2)
    if named == "same":
        assert found == []
    else:
        rnd = 2 if named else None
        assert found == [{"id": "D1", "approved": "fig-v12", "named": named, "round": rnd}]


def test_the_version_line_is_named_where_it_is_read() -> None:
    """274 R9: the builder is told to build from a version approved and name it, the code
    reviewer that a mismatch named is a CHANGE, `decide` and `build` how to record a version, and
    the README the form."""
    plugin = Path(factory.__file__).resolve().parents[1]
    said = {
        "agents/builder.md": ["` @ <version>`", "`- VERSION: D<n>: <version>`"],
        "agents/reviewer-code.md": ["version mismatch", "`- CHANGE:`"],
        "skills/decide/SKILL.md": ["` @ <version>`", "which version they approved"],
        "skills/build/SKILL.md": ["` @ <version>`"],
        "README.md": ["`→ decided: approved @ <version>`", "`- VERSION: D<n>: <version>`"],
    }
    missing = [
        (rel, words)
        for rel, lines in said.items()
        for words in lines
        if words not in " ".join((plugin / rel).read_text(encoding="utf-8").split())
    ]
    assert missing == []


# ---------------------------------------------------------------- a person's direction (273)


DIRECTED_LEDGER = (
    "# Decisions\n\n"
    "- [x] R1 (person, revise): tighten the spec's R2\n"
    "- [x] D1 (builder round 1, blocking): Keep drafts? → decided: 30 days\n"
    "- [x] R2 (person, direction): keep the screen in this change, build it in mock mode\n"
    "- [x] R3 (person, direction): name the flag `mock`\n"
)


@pytest.mark.portable
def test_a_direction_line_is_read_and_never_a_ledger_entry(tmp_path, capsys) -> None:
    """273 R1: a `(person, direction)` line is read by `read_directions()`, in order, and is no
    ledger entry: `read_ledger()` lists none, and `decisions` writes no `D` line for one."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decisions.md").write_text(DIRECTED_LEDGER, encoding="utf-8")
    assert factory.read_directions(folder) == [
        {"id": "R2", "words": "keep the screen in this change, build it in mock mode"},
        {"id": "R3", "words": "name the flag `mock`"},
    ]
    assert [d["id"] for d in factory.read_ledger(folder)] == ["D1"]
    _build_report(root, 1)
    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert code == 0 and out["added"] == [] and out["pending"] == []
    assert _ledger_text(root) == DIRECTED_LEDGER
    assert factory.read_directions(root / "nowhere") == []


DECIDED_PAGING = "# Decisions\n\n" + PAGING_LEDGER.replace("- [ ] D1", "- [x] D1").replace(
    "at 50?", "at 50? → decided: 50"
)


@pytest.mark.portable
def test_an_answered_decision_raised_again_is_not_filed(tmp_path, capsys) -> None:
    """273 R5: a builder's round-2 raise, reworded, with the same options and why as a decided
    round-1 builder line, files nothing and is named in `reraised`; the line that raised it is
    never a re-raise of itself."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1, PAGING)
    (folder / "decisions.md").write_text(DECIDED_PAGING, encoding="utf-8")
    _round(root, 1)
    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert code == 0 and out["reraised"] == [], "round 1's own raise is the line itself"
    again = PAGING.replace("[default] Page the drafts list at 50?", "[blocking] Page at 50?")
    _build_report(root, 2, again.replace("[blocking]", "[default]"))
    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert code == 0 and out["added"] == [], out
    assert out["reraised"] == [{"id": "D1", "source": "builder round 2"}]
    assert out["pending"] == [] and out["assumed"] == []
    assert _ledger_text(root) == DECIDED_PAGING
    # The same words again, word for word, are a re-raise too.
    _build_report(root, 2, PAGING)
    _, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert out["reraised"] == [{"id": "D1", "source": "builder round 2"}]
    # As another kind it is another decision: the person is asked.
    _build_report(root, 2, again)
    _, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert out["added"] == ["D2"] and out["reraised"] == []


@pytest.mark.portable
def test_a_reraise_matches_only_its_own_raiser(tmp_path, capsys) -> None:
    """273 R5: a reviewer's raise with a builder's decided line's options is its own question."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1, PAGING)
    (folder / "decisions.md").write_text(DECIDED_PAGING, encoding="utf-8")
    _round(root, 1)
    review = folder / "reviews" / "round-1" / "code.md"
    reworded = PAGING.replace("at 50?", "at 50, one screen?")
    review.write_text(review.read_text(encoding="utf-8") + reworded, encoding="utf-8")
    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert code == 0 and out["added"] == ["D2"] and out["reraised"] == []
    # An open line is no answer: a builder's later raise of it is matched as before, by source.
    assert factory.reraise_of(
        factory.read_ledger(folder), "builder round 3", "default", "Other?", "Other?",
        [{"option": "a", "notes": "x"}, {"option": "b", "notes": "y"}], None,
    ) is None  # fmt: skip


# ---------------------------------------------------------------- 371: nits offered to the spec

NAMED_NIT = "2026-12-10-1"
OFFERED_NIT = "2026-12-10-2"
ELSEWHERE_NIT = "2026-12-10-3"


def _nit_entry(ident: str, title: str, paths: str) -> str:
    return (
        f"## [{ident}] [nit] {title}\n\n{title}.\n\nTheme: docs\nPaths: {paths}\nCost: S\n"
        "Value: low\nRaised by: 007-keep-drafts (correctness)\n"
    )


def _offering(tmp_path: Path) -> Path:
    """A Tier 2 change at plan whose Problem names `README.md` and `NAMED_NIT`, with a register
    of three nits: the one it names, one on `README.md`, and one elsewhere."""
    root = _change(tmp_path, tier=2, stage="plan")
    register = root / ".sdlc" / "work" / "inbox.md"
    register.write_text(
        "# Inbox\n\n> The register.\n\n"
        + _nit_entry(NAMED_NIT, "The readme's first line is vague", "README.md") + "\n"
        + _nit_entry(OFFERED_NIT, "The readme has no title", "README.md") + "\n"
        + _nit_entry(ELSEWHERE_NIT, "The changelog is terse", "CHANGELOG.md"),
        encoding="utf-8",
    )  # fmt: skip
    intent = root / ".sdlc" / "work" / NAME / "intent.md"
    intent.write_text(
        intent.read_text(encoding="utf-8").replace(
            "Real prose, not a template.",
            f"Real prose: `README.md` says too little, and {NAMED_NIT} says why.",
        ),
        encoding="utf-8",
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "register")
    return root


@needs_uv
def test_the_spec_prompt_offers_the_nits_on_the_intents_paths(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """371 R10: a first spec draft is told the open nits on the intent's paths, leaving out those
    the intent names; a recheck is not. Its slug holding the ids changes nothing (443)."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root = _offering(tmp_path)
    slug_holding(monkeypatch, NAMED_NIT, ELSEWHERE_NIT)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
    assert code == 0, out
    prompt = claude()[-1]["argv"][1]
    assert factory.prompt_part(
        "spec", "nits", nits=f'{OFFERED_NIT} "The readme has no title" (S low, docs; README.md)'
    ) in prompt, prompt  # fmt: skip
    assert NAMED_NIT not in unpathed(prompt).split("These open nits", 1)[1]
    assert ELSEWHERE_NIT not in unpathed(prompt)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, None, True)
    assert code == 0 and "These open nits" not in claude()[-1]["argv"][1], out


@needs_uv
def test_an_autopilot_spec_prompt_offers_no_nits(tmp_path, capsys, claude, monkeypatch) -> None:
    """371 R10: under autopilot the spec-writer is offered no nit: autopilot takes none unasked.
    Its slug holding the id changes nothing (443)."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root = _offering(tmp_path)
    slug_holding(monkeypatch, OFFERED_NIT)
    monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
    assert code == 0, out
    prompt = claude()[-1]["argv"][1]
    assert "never break or relax one yourself" in prompt, "autopilot's own part is there"
    assert "These open nits" not in prompt and OFFERED_NIT not in unpathed(prompt)


# ---------------------------------------------------------------- the person's words mid-run (378)


def _tell(root: Path, words: str) -> Path:
    """The words file the build skill writes with `Write` before it runs `tell`."""
    path = root / ".sdlc" / "work" / NAME / "runs" / "tell.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(words, encoding="utf-8", newline="\n")
    return path


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.portable
def test_tell_appends_a_direction_and_removes_the_words_file(tmp_path, capsys) -> None:
    """378 R1: `tell --to direction` writes a `# Decisions` heading where there is no ledger, then
    `- [x] R<n> (person, direction): <words>`, `<n>` one past the highest `R`, and removes
    `runs/tell.md`; the direction is one `read_directions()` reads."""
    root = _change(tmp_path, stage="build")
    folder = root / ".sdlc" / "work" / NAME
    words = _tell(root, "Keep the screen in this change.\n")
    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    assert code == 0 and out["id"] == "R1", out
    assert not words.exists()
    ledger = (folder / "decisions.md").read_text(encoding="utf-8")
    assert ledger == (
        "# Decisions\n\n- [x] R1 (person, direction): Keep the screen in this change.\n"
    )
    (folder / "decisions.md").write_text(
        ledger + "- [ ] D1 (builder round 1, default): Page at 50?\n"
        "- [x] R4 (person, restart): Build it in mock mode.",
        encoding="utf-8",
    )
    _tell(root, "Build it in mock mode.")
    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    assert code == 0 and out["id"] == "R5", out
    lines = (folder / "decisions.md").read_text(encoding="utf-8").splitlines()
    assert lines[-2:] == [
        "- [x] R4 (person, restart): Build it in mock mode.",
        "- [x] R5 (person, direction): Build it in mock mode.",
    ], lines
    assert [d["id"] for d in factory.read_directions(folder)] == ["R1", "R5"]


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.portable
def test_tell_refuses_outside_build(tmp_path, capsys) -> None:
    """378 R1: refused, writing nothing and keeping the words file, at any stage but `build`, with
    no words file or an empty one, with words over two lines, and where the next `R` id is taken."""
    root = _change(tmp_path, stage="test")
    folder = root / ".sdlc" / "work" / NAME
    words = _tell(root, "Keep the screen.\n")
    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    assert code == 1 and "stage: test" in out["refusals"][0], out
    assert words.exists() and not (folder / "decisions.md").exists()
    intent = folder / "intent.md"
    text = intent.read_text(encoding="utf-8").replace("stage: test", "stage: build")
    intent.write_text(text, encoding="utf-8", newline="\n")
    for text, said in (("  \n", "empty"), ("One.\nTwo.\n", "one line")):
        _tell(root, text)
        code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
        assert code == 1 and said in out["refusals"][0], out
    words.unlink()
    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    assert code == 1 and "runs/tell.md" in out["refusals"][0], out
    clash = "# Decisions\n\n- [x] R1 (person, direction): One.\n  R2 (person, direction): Two.\n"
    (folder / "decisions.md").write_text(clash, encoding="utf-8")
    _tell(root, "Three.")
    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    assert code == 1 and "R2" in out["refusals"][0], out
    assert (folder / "decisions.md").read_text(encoding="utf-8") == clash


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.portable
def test_tell_clashes_only_on_an_id_at_a_lines_start(tmp_path, capsys) -> None:
    """504: the next `R<n> (` inside a line's text is no clash, and `tell` takes the direction;
    a line starting with that id, ticked or not, still refuses, writing nothing."""
    root = _change(tmp_path, stage="build")
    folder = root / ".sdlc" / "work" / NAME
    text = (
        "# Decisions\n\n- [x] R1 (person, direction): Keep R2 (the dashes) as they are.\n"
        "  - CLARIFIED FROM: and R2 (the dots) too\n"
    )
    (folder / "decisions.md").write_text(text, encoding="utf-8", newline="\n")
    _tell(root, "Two.")
    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    assert code == 0 and out["id"] == "R2", out
    for box in ("x", " "):
        clash = f"# Decisions\n\n  - [{box}] R1 (person, direction): One.\n"
        (folder / "decisions.md").write_text(clash, encoding="utf-8", newline="\n")
        _tell(root, "Three.")
        code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
        assert code == 1 and "R1" in out["refusals"][0], out
        assert (folder / "decisions.md").read_text(encoding="utf-8") == clash


# ---------------------------------------------------------------- a clarified direction (497)

CLARIFIED = "List the drafts newest first, ten a page. This replaces R1's oldest-first order."
SAID = "Flip it like the one I showed you."


def _tell_from(root: Path, words: str) -> Path:
    """The person's own words, which the build skill writes beside `runs/tell.md` with `Write`
    before `tell --clarified`."""
    path = root / ".sdlc" / "work" / NAME / "runs" / "tell-from.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(words, encoding="utf-8", newline="\n")
    return path


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.portable
def test_tell_records_a_clarified_direction_with_the_persons_words(tmp_path, capsys) -> None:
    """497 R1: `tell --to direction --clarified` appends the approved text as the direction line
    and the person's words on a `  - CLARIFIED FROM:` line straight under it, behind one
    person's-write row, removes both files and reports both texts; a plain `tell` reports
    `clarified_from: null` and writes the one line as before."""
    root = _change(tmp_path, stage="build")
    folder = root / ".sdlc" / "work" / NAME
    _tell(root, "Keep the screen in this change.")
    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    assert code == 0 and out["clarified_from"] is None, out
    before = (folder / "decisions.md").read_bytes()
    words, said = _tell(root, f"{CLARIFIED}\n"), _tell_from(root, f"  {SAID}\n")
    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction", True)
    assert code == 0 and out["id"] == "R2", out
    assert (out["words"], out["clarified_from"]) == (CLARIFIED, SAID), out
    assert not words.exists() and not said.exists()
    after = (folder / "decisions.md").read_bytes()
    assert after.decode("utf-8").splitlines()[-3:] == [
        "- [x] R1 (person, direction): Keep the screen in this change.",
        f"- [x] R2 (person, direction): {CLARIFIED}",
        f"  - CLARIFIED FROM: {SAID}",
    ]
    assert factory.person_chain(root, folder, before, after), "one person's-write row"
    ledger = factory._slot_dir(root) / factory.run_records.RECORDS_LEDGER
    rows = [factory.json.loads(x) for x in ledger.read_text(encoding="utf-8").splitlines()]
    assert [r.get("id") for r in rows if r.get("record") == "decisions.md"] == ["R1", "R2"]
    assert factory.read_directions(folder)[-1] == {"id": "R2", "words": CLARIFIED}


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.portable
@pytest.mark.parametrize("gap", ["", "\n"], ids=["next line", "blank line"])
def test_tell_answers_a_finding_with_a_clarified_text(tmp_path, capsys, gap) -> None:
    """497 R2: `tell --to D<n> --clarified` ticks the open finding with the approved text and puts
    `  - CLARIFIED FROM:` last in its run of indented lines, which a blank line ends;
    `read_ledger()` gives that finding every field the same as the ledger answered without the
    sub-line, `answer` the approved text and `decided_by: person`."""
    root = _change(tmp_path, stage="build")
    folder = root / ".sdlc" / "work" / NAME
    ledger = folder / "decisions.md"
    ledger.write_text(
        "# Decisions\n\n"
        "- [ ] D1 (code round 1, finding): The list view also needs the archive page.\n"
        "  - OPTION: add it — one more view\n  - OPTION: leave it — the old page stays\n"
        "  - WHY: the spec names one view\n  - REASON: scope\n  - RISK: low: the archive page\n"
        f"{gap}- [ ] D2 (builder round 1, default): Page at 50? Going ahead with 50.\n",
        encoding="utf-8", newline="\n",
    )  # fmt: skip
    _tell(root, CLARIFIED)
    _tell_from(root, SAID)
    code, out = _run(capsys, factory.cmd_tell, root, "008", "D1", True)
    assert code == 0 and (out["words"], out["clarified_from"]) == (CLARIFIED, SAID), out
    lines = ledger.read_text(encoding="utf-8").splitlines()
    assert lines[2] == (
        "- [x] D1 (code round 1, finding): The list view also needs the archive page."
        f" → decided: {CLARIFIED}"
    )  # fmt: skip
    assert lines[7] == "  - RISK: low: the archive page", lines
    assert lines[8] == f"  - CLARIFIED FROM: {SAID}", lines
    assert lines[9 + bool(gap)].startswith("- [ ] D2 "), lines
    clarified = factory.read_ledger(folder)
    ledger.write_text("\n".join(lines[:8] + lines[9:]) + "\n", encoding="utf-8", newline="\n")
    assert clarified == factory.read_ledger(folder)
    d1 = clarified[0]
    assert (d1["answer"], d1["decided_by"]) == (CLARIFIED, "person")
    assert d1["why"] == "the spec names one view"
    assert [o["option"] for o in d1["options"]] == ["add it", "leave it"]
    assert d1["risk"] == {"severity": "low", "breaks": "the archive page"}


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.portable
@pytest.mark.parametrize("case", [
    "no from file", "empty from file", "two-line from file", "same words", "left from file",
    "agent session", "outside build",
])  # fmt: skip
def test_tell_refuses_a_clarified_write_it_cannot_record(tmp_path, capsys, monkeypatch, case):
    """497 R3: each case refuses, writing nothing: `decisions.md`, the records ledger and both
    files as they were. A plain `tell` with an empty `tell-from.md` writes, and removes it too."""
    root = _change(tmp_path, stage="test" if case == "outside build" else "build")
    folder = root / ".sdlc" / "work" / NAME
    ledger = folder / "decisions.md"
    ledger.write_text("# Decisions\n\n- [x] R1 (person, direction): Keep it.\n", encoding="utf-8")
    words = _tell(root, CLARIFIED)
    said = {"no from file": None, "empty from file": " \n", "two-line from file": "One.\nTwo.\n",
            "same words": f" {CLARIFIED}\n"}.get(case, SAID)  # fmt: skip
    from_file = _tell_from(root, said) if said is not None else None
    if case == "agent session":
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    records = factory._slot_dir(root) / factory.run_records.RECORDS_LEDGER
    was = (ledger.read_bytes(), records.read_bytes() if records.exists() else None)
    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction", case != "left from file")
    assert code == 1 and out["refusals"], out
    assert (ledger.read_bytes(), records.read_bytes() if records.exists() else None) == was
    assert words.read_text(encoding="utf-8") == CLARIFIED
    if from_file:
        assert from_file.read_text(encoding="utf-8") == said
    if case == "left from file":
        assert "tell-from.md" in out["refusals"][0], out
        _tell_from(root, "  \n")
        code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
        assert code == 0 and not words.exists() and not from_file.exists(), out


# ---------------------------------------------------------------- findings (378)

# A finding in each shape an agent writes one: bare, continued, backticked, indented.
FINDINGS = (
    "- FINDING: The spec's R2 assumes one draft per user; the code allows many.\n"
    "- FINDING: The scope is wrong: the list view\n"
    "  also needs the archive page.\n"
    "`- FINDING: The approach misses the import path.`\n"
    "  - FINDING: R4 names a table that doesn't exist.\n"
)
FOUND = [
    "The spec's R2 assumes one draft per user; the code allows many.",
    "The scope is wrong: the list view also needs the archive page.",
    "The approach misses the import path.",
    "R4 names a table that doesn't exist.",
]


def test_findings_are_filed_once_in_every_shape(tmp_path, capsys) -> None:
    """378 R6: a `- FINDING:` line, bare, continued, backticked or indented, in a builder report
    and in a review, is filed once by its text as `(<source>, finding)`, after the decisions the
    same pass files; never a re-raise, and the same text from a later round files nothing."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1, "- DECISION: [default] Page at 50? Going ahead with 50.\n", FINDINGS)
    _review(root, 1, "code", "VERDICT: PASS")
    review = folder / "reviews" / "round-1" / "code.md"
    review.write_text(review.read_text() + FINDINGS.replace("R4", "R5").replace("R2", "R3"))
    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert code == 0 and out["added"] == [f"D{n}" for n in range(1, 8)], out
    assert (out["pending"], out["assumed"], out["reraised"]) == ([], ["D1"], []), out
    ledger = factory.read_ledger(folder)
    findings = [d for d in ledger if d["kind"] == "finding"]
    assert [d["text"] for d in findings[:4]] == FOUND
    assert {d["source"] for d in findings} == {"builder round 1", "code round 1"}
    assert all(d["open"] and not d["decided"] for d in findings)
    lines = (folder / "decisions.md").read_text(encoding="utf-8").splitlines()
    assert f"- [ ] D2 (builder round 1, finding): {FOUND[0]}" in lines
    _build_report(root, 2, FINDINGS)
    assert _run(capsys, factory.cmd_decisions, root, "008")[1]["added"] == [], "once, by text"
    _answer(root, "D2", "seen")
    _build_report(root, 3, FINDINGS)
    _, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert (out["added"], out["reraised"]) == ([], []), out


def test_a_none_finding_files_nothing(tmp_path, capsys) -> None:
    """471: a `- FINDING:` whose text is only `none`, in any case, with or without a full stop or
    a dash, or nothing, is no finding: `decisions` files no line for it and `verdicts` lists
    none; a real finding beside them is still filed."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    nothing = "- FINDING: none\n- FINDING: None.\n- FINDING: - none\n- FINDING: \n"
    _build_report(root, 1, nothing + FINDINGS.splitlines(keepends=True)[0])
    _review(root, 1, "ux", "VERDICT: PASS")
    review = folder / "reviews" / "round-1" / "ux.md"
    review.write_text(review.read_text() + "`- FINDING: NONE`\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert code == 0 and out["added"] == ["D1"], out
    assert [d["text"] for d in factory.read_ledger(folder)] == [FOUND[0]]
    want = [{"id": "D1", "source": "builder round 1", "text": FOUND[0]}]
    assert _verdicts(root, capsys)["findings"] == want


@pytest.mark.usefixtures("as_the_person")
def test_tell_ticks_an_open_finding_and_refuses_any_other_line(tmp_path, capsys) -> None:
    """378 R10: `tell --to D<n>` ticks that open finding with the person's words, under a
    person's-write row; a default, a blocking line, a ticked finding or no line at all is refused,
    writing nothing."""
    root = _change(tmp_path, stage="build")
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1, "- DECISION: [default] Page at 50? Going ahead with 50.\n", FINDINGS)
    _run(capsys, factory.cmd_decisions, root, "008")
    _tell(root, "Seen: one draft per user is right.")
    before = (folder / "decisions.md").read_bytes()
    code, out = _run(capsys, factory.cmd_tell, root, "008", "D2")
    assert code == 0 and out["id"] == "D2", out
    assert out["words"] == "Seen: one draft per user is right.", "shown back exactly"
    after = (folder / "decisions.md").read_bytes()
    assert factory.person_chain(root, folder, before, after), "under a person's-write row"
    d2 = next(d for d in factory.read_ledger(folder) if d["id"] == "D2")
    assert (d2["decided"], d2["answer"], d2["decided_by"]) == (
        True, "Seen: one draft per user is right.", "person"
    )  # fmt: skip
    ledger = (folder / "decisions.md").read_text(encoding="utf-8")
    for target in ("D1", "D2", "D9"):
        words = _tell(root, "Seen.")
        code, out = _run(capsys, factory.cmd_tell, root, "008", target)
        assert code == 1 and "isn't an open finding" in out["refusals"][0], out
        assert words.exists()
    assert (folder / "decisions.md").read_text(encoding="utf-8") == ledger


def test_the_landing_reads_an_unread_finding_as_no_decision(tmp_path, capsys, monkeypatch) -> None:
    """378 R7: an open finding is no open or assumed decision at the landing; it asks for it in
    its own words, `a finding no person has read: D<n>`, and once read the landing names none."""
    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **kw: (0, {}, ""))
    root = _change(tmp_path, stage="test")
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1, FINDINGS.splitlines(keepends=True)[0])
    _run(capsys, factory.cmd_decisions, root, "008")
    _decision(root, "", head="DECISION: READY")
    cfg = factory.load_config(root)[0]
    kinds: list[str] = []
    signals = factory.landing.land_signals(folder, root, "READY", cfg, pre={}, kinds=kinds)[0]
    assert "decisions still open or assumed in decisions.md" not in signals, signals
    assert kinds[signals.index("a finding no person has read: D1")] == "finding", signals
    _answer(root, "D1", "seen")
    signals = factory.landing.land_signals(folder, root, "READY", cfg, pre={})[0]
    assert not [s for s in signals if "D1" in s or "decisions still open" in s], signals


def test_an_escalation_never_lists_a_finding_as_its_reason(tmp_path, capsys) -> None:
    """378 R7: on an ESCALATE change, `escalation_lines()` names each reason and never a finding,
    open or read."""
    root = _escalated_for(tmp_path, capsys, LOOK_REASON)
    folder = root / ".sdlc" / "work" / NAME
    ledger = folder / "decisions.md"
    ledger.write_text(ledger.read_text(encoding="utf-8") + f"- [ ] D2 (code round 1, finding): "
                      f"{FOUND[0]}\n", encoding="utf-8")  # fmt: skip
    assert factory.read_ledger(folder)[1]["kind"] == "finding"
    assert factory.landing.escalation_lines(root, folder) == ["D1: not cleared"]
    _answer(root, "D2", "seen")
    assert factory.landing.escalation_lines(root, folder) == ["D1: not cleared"]


def test_ask_lists_open_findings(tmp_path, capsys) -> None:
    """378 R10: at `stage: test`, `ask` lists each open finding as an item, `kind: finding`, its
    reply the report that raised it; one answered with words reads as a look does, no rebuild."""
    root = _change(tmp_path, stage="test")
    _build_report(root, 1, FINDINGS.splitlines(keepends=True)[0])
    _run(capsys, factory.cmd_decisions, root, "008")
    _decision(root, "")
    code, out = _run(capsys, factory.cmd_ask, root, "008", None)
    assert code == 0 and out["items"] == [
        {"id": "D1", "kind": "finding", "source": "builder round 1",
         "reply": "build/round-1.md", "question": FOUND[0], "options": [], "why": None,
         "escalated": None, "confirm": None},
    ], out  # fmt: skip
    _answer(root, "D1", "seen, and it is right")
    code, out = _run(capsys, factory.cmd_ask, root, "008", "D1")
    assert code == 0 and out["items"] == [] and out["next"] == "ship", out


# ---------------------------------------------------------------- no build after the decision (406)


DECISIONS_IN = {
    "READY": "DECISION: READY\n\nAll pass.\n",
    "ESCALATE": "DECISION: ESCALATE\n\nWhy.\n\n- ESCALATED: look: the drawer reads oddly\n",
    "unreadable": "Looks fine to me.\n",
}
DECIDED_D1 = "- [x] D1 (builder round 1, default): Page at 50? → decided: 100\n"


def _decision_in(tmp_path: Path, monkeypatch, text: str | None) -> tuple[Path, list]:
    """Round 1 built and passed, D1 (a builder's default) decided by the person, the builder's
    session on record, `decision.md` holding `text` (none when None), and a stand-in `_claude`
    that records each call."""
    root = _change(tmp_path, stage="build")
    _round(root, 1)
    folder = _write_ledger(root, DECIDED_D1)
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8", newline="\n")
    if text is not None:
        (folder / "decision.md").write_text(text, encoding="utf-8", newline="\n")
    calls: list = []
    reply = "Answered it.\n" + EVIDENCE

    def session(argv, cwd):
        calls.append(argv)
        return 0, [reply], None, None, said_calls(reply)

    monkeypatch.setattr(factory, "_claude", session)
    return root, calls


def _refused_after_the_decision(tmp_path, capsys, monkeypatch, case: str) -> str:
    root, calls = _decision_in(tmp_path, monkeypatch, DECISIONS_IN[case])
    before = _tree_bytes(root)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    assert code == 1 and len(out["refusals"]) == 1, out
    assert calls == [], "no claude session starts"
    assert _tree_bytes(root) == before, "nothing in the change's folder is written"
    return out["refusals"][0]


@pytest.mark.parametrize("case", ["READY", "ESCALATE", "unreadable"])
def test_decided_is_refused_once_a_decision_is_in(tmp_path, capsys, monkeypatch, case) -> None:
    """406 R1, R2: `decided` is refused while `decision.md` exists, however it reads: no session,
    no report, record, session id or cost row, and `decisions.md` byte for byte. The refusal names
    the decision, keeps D1's answer in `decisions.md`, and names what comes next."""
    said = _refused_after_the_decision(tmp_path, capsys, monkeypatch, case)
    assert "decision.md" in said and "D1" in said and "decisions.md" in said, said
    assert "/sdlc-factory:decide 008" in said, said
    if case in ("READY", "unreadable"):
        assert "/sdlc:ship 008" in said, said
    if case in ("ESCALATE", "unreadable"):
        assert "/sdlc-factory:build 008" in said, said


def test_decided_is_refused_once_a_decision_is_in_under_autopilot(
    tmp_path, capsys, monkeypatch
) -> None:
    """406 R8: autopilot gets the same refusal, word for word."""
    plain = _refused_after_the_decision(tmp_path / "plain", capsys, monkeypatch, "READY")
    monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
    said = _refused_after_the_decision(tmp_path / "autopilot", capsys, monkeypatch, "READY")
    assert said == plain


def test_decided_runs_again_after_a_restart_archives_the_decision(
    tmp_path, capsys, monkeypatch
) -> None:
    """406 R4: once `restart` moves `decision.md` to `decision-<n>.md`, the archive is no decision:
    `decided` gets past the guard and resumes the builder."""
    root = _change(tmp_path, 2, "test")
    folder = _escalated(root)
    code, out = _restart(root, capsys)
    assert code == 0 and (folder / "decision-1.md").is_file(), out
    _write_ledger(root, DECIDED_D1)
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8", newline="\n")
    calls: list = []
    reply = "Answered it.\n" + EVIDENCE

    def session(argv, cwd):
        calls.append(argv)
        return 0, [reply], None, None, said_calls(reply)

    monkeypatch.setattr(factory, "_claude", session)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    assert code == 0, out
    assert len(calls) == 1


def test_direct_is_refused_once_a_decision_is_in(tmp_path, capsys, monkeypatch) -> None:
    """406 R7: with a READY decision and a direction the builder hasn't been sent, `direct` is
    refused by its step (`TASK_STEP`), and no session starts."""
    root, calls = _decision_in(tmp_path, monkeypatch, DECISIONS_IN["READY"])
    folder = root / ".sdlc" / "work" / NAME
    path = folder / "decisions.md"
    path.write_text(
        path.read_text(encoding="utf-8") + "- [x] R1 (person, direction): keep the screen\n",
        encoding="utf-8",
        newline="\n",
    )
    assert [d["id"] for d in factory.read_directions(folder)] == ["R1"]
    code, out = _run(capsys, factory.cmd_agent, root, "008", "direct", None, None)
    assert code == 1 and "verdicts says 'handback', not 'direct'" in out["refusals"][0], out
    assert calls == []


# ---------------------------------------------------------------- a settled call overturned (693)


OVERTURNED_LEDGER = (
    "# Decisions\n\n"
    "- [x] D1 (security round 1, default): Redact the id? Assuming yes. → decided: keep the id\n"
    "  - OPTION: redact — safer logs\n"
    "  - OPTION: keep the id — easier tracing\n"
    "  - WHY: the spec's R2\n"
    "  - OVERTURNED: spec R2 says redact\n"
    "- [ ] D2 (builder round 1, default): Page at 50?\n"
    "  - OVERTURNED: stray\n"
    f"- [x] D3 (code round 1, default): Sort it? → decided by autopilot: {KEPT}\n"
    "  - OVERTURNED: stray\n"
    "- [ ] D4 (approver round 1, look): the copy reads flat\n"
    "  - OVERTURNED: stray\n"
)


def test_an_overturned_line_reads_as_the_persons_changed_answer(tmp_path) -> None:
    """693 R13: a ticked default whose last indented line is `  - OVERTURNED: <reason>` is the
    person's decided default, `overturned` the approver's reason, never settled; a stray
    `OVERTURNED` line under an open line, an autopilot answer or a look changes nothing of it."""
    root = _change(tmp_path, stage="test")
    folder = _write_ledger(root, OVERTURNED_LEDGER.split("\n\n", 1)[1])
    by = {d["id"]: d for d in factory.read_ledger(folder)}
    d1 = by["D1"]
    assert (d1["decided"], d1["decided_by"], d1["answer"], d1["settled"], d1["open"]) == (
        True, "person", "keep the id", None, False
    )  # fmt: skip
    assert d1["overturned"] == "spec R2 says redact"
    assert [o["option"] for o in d1["options"]] == ["redact", "keep the id"]
    assert d1["why"] == "the spec's R2"
    stray = "\n".join(ln for ln in OVERTURNED_LEDGER.splitlines() if "stray" not in ln) + "\n"
    folder = _write_ledger(root, stray.split("\n\n", 1)[1])
    plain = {d["id"]: d for d in factory.read_ledger(folder)}
    for ident in ("D2", "D3", "D4"):
        assert by[ident] == plain[ident] and "overturned" not in by[ident], ident
    assert factory.run_records.OVERTURNED_RE.match("  - OVERTURNED: spec R2").group(1) == "spec R2"


def _overturned_fixture(tmp_path: Path) -> tuple[Path, Path]:
    """D1, a reviewer's default that round 2 built and the approver settled, then overturned by
    the person in decide; D2, a reviewer's default kept, naming builder default D3, overturned
    too. Round 2's `BUILT` lines are from before the overturn."""
    root = _change(tmp_path, stage="test")
    folder = _write_ledger(root, (
        "- [x] D1 (security round 1, default): Redact the id? → decided: keep the id\n"
        "  - OPTION: redact — safer logs\n"
        "  - OPTION: keep the id — easier tracing\n"
        "  - OVERTURNED: round 2 built it, as spec R2 says\n"
        "- [x] D3 (builder round 1, default): Page at 50? → decided: 100\n"
        "  - OVERTURNED: spec R4 shows 50\n"
        f"- [x] D2 (code round 1, default): Keep D3's page size? → decided: {KEPT}\n"
    ))  # fmt: skip
    _build_report(root, 1)
    _build_report(root, 2, "- BUILT: D1: redacted\n")
    return root, folder


def test_an_overturned_call_is_unbuilt_until_a_patch_round_builds_it(tmp_path) -> None:
    """693 R14: `unbuilt_answers()` and core's copy list an overturned line `changed`, a `BUILT`
    line from before it never counting, until a done patch round sent its answer says `- BUILT:`
    for it; a reviewer's default naming an overturned builder default is no longer followed."""
    root, folder = _overturned_fixture(tmp_path)
    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    got = factory.unbuilt_answers(root, folder)
    assert [(u["id"], u["why"]) for u in got] == [
        ("D1", "changed"), ("D2", "kept"), ("D3", "changed")
    ], got  # fmt: skip
    assert factory.run_records.unbuilt(folder, ledger) == got
    for record, text in (("ask", "ANSWER: D1\nANSWER: D2\nANSWER: D3\nBASE-TREE: " + "a" * 40
                          + "\n"), ("done", "DONE\n")):  # fmt: skip
        path = factory.patch_path(folder, 1, record)
        factory._vouch(root, folder, path, text)
        path.write_text(text, encoding="utf-8", newline="\n")
    factory.patch_path(folder, 1, "report").write_text(
        "- BUILT: D1: kept the id\n- BUILT: D2: kept\n- BUILT: D3: 100 a page\n", encoding="utf-8"
    )
    assert factory.unbuilt_answers(root, folder) == []
    assert factory.run_records.unbuilt(folder, ledger) == []


def test_a_built_line_in_a_patch_round_not_sent_the_answer_builds_no_overturn(tmp_path) -> None:
    """693 R14: a done patch round's `BUILT` line builds an overturned line only when its ask
    record names the answer: one from before the overturn is no build of it."""
    root, folder = _overturned_fixture(tmp_path)
    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    _patch_done(root, folder, 1, "- BUILT: D1: redacted\n- BUILT: D3: 50 a page\n")
    got = [u["id"] for u in factory.unbuilt_answers(root, folder)]
    assert got == ["D1", "D2", "D3"], got
    assert [u["id"] for u in factory.run_records.unbuilt(folder, ledger)] == got


def test_an_overturned_builder_default_is_no_longer_followed(tmp_path) -> None:
    """693 R14: `echoes_followed_builder()` and core's copy never count an overturned line as
    followed, whatever its words: a reviewer's default naming it is built only on its own."""
    root, folder = _overturned_fixture(tmp_path)
    path = folder / "decisions.md"
    path.write_text(path.read_text(encoding="utf-8").replace("decided: 100", f"decided: {KEPT}"))
    ledger = {d["id"]: d for d in factory.read_ledger(folder)}
    assert ledger["D3"]["overturned"], "the fixture's D3 is overturned"
    assert not factory.echoes_followed_builder(ledger["D2"], ledger)
    text = path.read_text(encoding="utf-8")
    assert not factory.run_records._echoes_followed_builder("D2", ledger["D2"]["text"], text)
    path.write_text(text.replace("  - OVERTURNED: spec R4 shows 50\n", ""), encoding="utf-8")
    ledger = {d["id"]: d for d in factory.read_ledger(folder)}
    assert factory.echoes_followed_builder(ledger["D2"], ledger), "kept, it is followed"
    assert factory.run_records._echoes_followed_builder(
        "D2", ledger["D2"]["text"], path.read_text(encoding="utf-8")
    )


# ---------------------------------------------------------------- the ledger's writers (747)

DEFAULT_D1 = "- [ ] D1 (builder round 1, default): Page the list at 50? Going ahead with 50.\n"
RAISED = "- DECISION: [default] Log the draft id? Assuming no.\n"
# How long the test holds the first command between its read and its write, waiting for the
# second to exit: a second that writes inside the window has exited well within it.
WINDOW = 5.0


def _child_env() -> dict[str, str]:
    """This process's environment as the person's shell has it: no agent's session, no loop."""
    env = dict(os.environ)
    for name in (factory.AGENT_SESSION_ENV, factory.AUTOPILOT_RUN_ENV):
        env.pop(name, None)
    return env


def _words(folder: Path, words: str) -> None:
    (folder / "runs").mkdir(parents=True, exist_ok=True)
    (folder / "runs" / "tell.md").write_text(words, encoding="utf-8", newline="\n")


def _in_window(monkeypatch, root: Path, argv: list[str]) -> list[subprocess.Popen]:
    """Stand in for the ledger's write: the first time it is reached, start `argv` as a process of
    its own and wait up to `WINDOW` for it to exit, then write. The started process, once it is."""
    real, started = factory._write_decisions, []

    def write(path: Path, text: str) -> None:
        if not started:
            child = subprocess.Popen(
                [sys.executable, str(factory.FACTORY_SCRIPT), *argv], cwd=root,
                env=_child_env(), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                encoding="utf-8",
            )  # fmt: skip
            started.append(child)
            with suppress(subprocess.TimeoutExpired):
                child.wait(timeout=WINDOW)
        real(path, text)

    monkeypatch.setattr(factory, "_write_decisions", write)
    return started


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.parametrize("pair", ["tell, decisions", "decisions, tell", "answer, decisions"])
def test_tell_decisions_and_answer_at_once_keep_every_line(tmp_path, capsys, monkeypatch, pair):
    """747 R10: `tell`, `decisions` and `answer` each hold `DECISIONS_LOCK` from their read of
    `decisions.md` to their write. The first of each pair runs here up to the point between its
    read and its write, where the second starts as a process of its own: it waits on the lock
    rather than write inside the window, so `decisions.md` ends holding both commands' lines."""
    root = _change(tmp_path, stage="build")
    folder = root / ".sdlc" / "work" / NAME
    first, second = pair.split(", ")
    if "decisions" in pair:
        _build_report(root, 1, RAISED)
    if first == "answer":
        (folder / "decisions.md").write_text("# Decisions\n\n" + DEFAULT_D1, encoding="utf-8")
    if "tell" in pair:
        _words(folder, "Keep the drafts screen.")
    started = _in_window(
        monkeypatch, root, [second, "008", *(["--to", "direction"] if second == "tell" else [])]
    )
    if first == "tell":
        code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    elif first == "decisions":
        code, out = _run(capsys, factory.cmd_decisions, root, "008")
    else:
        lock = factory._slot_dir(root) / factory.run_records.AUTOPILOT_RUN_LOCK
        monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, str(lock))
        with factory.autopilot.autopilot_lock(root):
            code, out = _run(capsys, factory.cmd_answer, root, "008", "D1", "autopilot")
    assert code == 0, out
    [child] = started
    said = child.communicate(timeout=60)
    assert child.returncode == 0, said
    ledger = (folder / "decisions.md").read_text(encoding="utf-8")
    if "tell" in pair:
        assert "- [x] R1 (person, direction): Keep the drafts screen.\n" in ledger, ledger
        assert not (folder / "runs" / "tell.md").exists()
    if "decisions" in pair:
        assert "(builder round 1, default): Log the draft id? Assuming no." in ledger, ledger
    if first == "answer":
        assert "- [x] D1 (builder round 1, default): Page the list at 50?" in ledger, ledger


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.portable
def test_a_held_decisions_lock_refuses_and_keeps_the_words(tmp_path, capsys, monkeypatch):
    """747 R11: a lock not taken within `DECISIONS_LOCK_WAIT` is a refusal that writes nothing:
    each of the three commands exits 1 with it, `decisions.md` as it was and `runs/tell.md`
    kept for the person to tell again."""
    root = _change(tmp_path, stage="build")
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1, RAISED)
    ledger = folder / "decisions.md"
    ledger.write_text("# Decisions\n\n" + DEFAULT_D1, encoding="utf-8")
    _words(folder, "Keep the drafts screen.")
    monkeypatch.setattr(factory, "DECISIONS_LOCK_WAIT", 0.2)
    run_lock = factory._slot_dir(root) / factory.run_records.AUTOPILOT_RUN_LOCK
    monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, str(run_lock))
    fd = os.open(factory._slot_dir(root) / factory.DECISIONS_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        assert factory._try_lock(fd)
        with factory.autopilot.autopilot_lock(root):
            for name, call in (
                ("tell", lambda: factory.cmd_tell(root, "008", "direction")),
                ("decisions", lambda: factory.cmd_decisions(root, "008")),
                ("answer", lambda: factory.cmd_answer(root, "008", "D1", "autopilot")),
            ):
                code, out = _run(capsys, call)
                assert code == 1, (name, out)
                [why] = out["refusals"]
                assert factory.DECISIONS_LOCK in why, (name, why)
        factory._unlock(fd)
    finally:
        os.close(fd)
    assert ledger.read_text(encoding="utf-8") == "# Decisions\n\n" + DEFAULT_D1
    assert (folder / "runs" / "tell.md").read_text(encoding="utf-8") == "Keep the drafts screen."
