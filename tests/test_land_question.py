"""What the landing's question shows the person: what the approver shows (465), the person's impact
(275), the agents' nits (129), what changed since it was shown (510), the builder's panel (569),
the landing's own behaviour review (651) and a nit a patch round fixed (660).

Each test builds a bare scratch repo and makes its changes with `sdlc.py new`, as a host does, so
the landing runs the real ship, base and close, never a copy. Nothing here runs an agent: a
review or a resolution is written as the agent would reply.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import in_process
import pytest
from factory_helpers import (
    ROOT,
    _folder,
    _recorded,
    needs_uv,
)
from land_helpers import (
    BUG,
    CHECKS,
    LAND_SKILL,
    NIT_LINE,
    NIT_NOTE,
    PRE,
    REGISTER,
    REVIEWED,
    SETTLED_LEDGER,
    TERSE,
    _config,
    _entry,
    _gated,
    _git,
    _held,
    _hook,
    _land_step,
    _landing,
    _nit,
    _ready,
    _repo,
    _resnap,
    _run,
    _stack,
    _verdict,
    factory,
    sdlc,
)
from train_driver import asked_about, drive_train

# A train begun by the person or a batch is refused in an agent's session (688), and a builder
# may run this suite in one: each test here runs as the person unless it sets the marker.
pytestmark = pytest.mark.usefixtures("as_the_person")


@pytest.fixture(autouse=True)
def _in_process(request, monkeypatch) -> None:
    """349: every `sdlc.py` call and loop step runs in this process, but in the boundary set."""
    if not request.node.get_closest_marker("real_processes"):
        in_process.in_process(monkeypatch, factory, sdlc)


@pytest.mark.portable
def test_this_files_steps_run_in_process() -> None:
    """349 R6: outside the boundary set this file's fixture puts the stand-ins in place, so a
    loop step and an `sdlc.py` call run in this process, and a script process is refused."""
    assert factory._sdlc.__module__ == "in_process" and hasattr(factory._sdlc, "__wrapped__")
    assert factory.train._run_one.__module__ == "in_process"
    assert factory.train._run_group.__module__ == "in_process"
    with pytest.raises(in_process.InProcessRefused, match="sdlc.py"):
        subprocess.run([sys.executable, str(ROOT / "scripts" / "sdlc.py"), "config"])


# ---------------------------------------------------------------- what the approver shows (465)

SHOWN_NOTES = (
    "- SHOWN: the copy on the drafts page — it reads flat\n"
    "- `SHOWN: a test leans on the session's settings — it may flake`\n"
)
PLAIN = ["the copy on the drafts page — it reads flat",
         "a test leans on the session's settings — it may flake"]  # fmt: skip
UNCHECKED_NOTE = "- UNCHECKED: the CSV export — no reviewer ran it\n"
UNCHECKED = ["the CSV export — no reviewer ran it"]
UNCHECKED_SAID = "notes on what went unchecked: 1"


def _shown(root: Path, notes: str = SHOWN_NOTES) -> tuple[Path, Path]:
    """A READY change whose approver writes `notes` (465 R1, 831 R1): two plain ones by default."""
    tree = _ready(root, "shown", "shown's one")
    folder = _folder(tree)
    decision = folder / "decision.md"
    decision.write_text(decision.read_text(encoding="utf-8") + notes, encoding="utf-8")
    return tree, folder


def _notes_said(shown: list[str], unchecked: list[str], indent: str = "") -> str:
    """The two lists of the approver's notes, unchecked first (831 R6, R7): the dialog's, each
    line indented by `indent`, or with none the commit's, a blank line between its paragraphs."""
    heads = ("Approver's notes on what went unchecked:", "Approver's notes:")
    said = ["\n".join([f"{indent}{head}", *(f"{indent}- {n}" for n in notes)])
            for head, notes in zip(heads, (unchecked, shown), strict=True)]  # fmt: skip
    return ("\n" if indent else "\n\n").join(said)


@needs_uv
def test_shown_notes_are_asked_shown_and_committed(tmp_path, capsys) -> None:
    """831 R6 (465 R3): `land_parts()` gives both kinds of note, the dialog lists the unchecked
    ones under `Approver's notes on what went unchecked:` and then the plain ones under
    `Approver's notes:`, never `Shown at landing`, the question records them seen, only the
    unchecked one signals, and the commit carries both paragraphs, a rerun's message the same."""
    root = _repo(tmp_path)
    tree, folder = _shown(root, UNCHECKED_NOTE + SHOWN_NOTES)
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert (entry["shown"], entry["unchecked"]) == (PLAIN, UNCHECKED), entry
    assert _notes_said(PLAIN, UNCHECKED, "  ") in batch["shown"], batch["shown"]
    assert "Shown at landing" not in batch["shown"], batch["shown"]
    assert "its approver's notes seen as shown" in batch["details"], batch["details"]
    assert (entry["signal_kinds"], entry["signals"]) == (["shown"], [UNCHECKED_SAID]), entry
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    message = _git(tree, "log", "-1", "--format=%B")
    assert _notes_said(PLAIN, UNCHECKED) + "\n" in message, message
    assert "Sdlc-Landed: by=person" in message
    # 831 R8: what the train reads back of the commit is what it carries.
    read = factory.train.commit_notes(tree, "HEAD")
    assert read == {"shown": PLAIN, "unchecked": UNCHECKED}, read
    again = factory.landing.land_message(tree, folder, "person", False)
    assert again == factory.landing.land_message(tree, folder, "person", False)
    assert _notes_said(PLAIN, UNCHECKED) in again
    # The clause for either kind alone, and for neither.
    for parts in ({"shown": PLAIN}, {"unchecked": UNCHECKED}):
        said = factory.landing.land_question([_entry("001-a", **parts)], "main")
        assert "its approver's notes seen as shown" in said, (parts, said)
    plain = factory.landing.land_question([_entry("001-a")], "main")
    assert "notes seen" not in plain and "looks filed" not in plain


@needs_uv
def test_plain_notes_alone_let_the_batch_pass_itself(tmp_path, capsys) -> None:
    """831 R3: a change whose decision holds two `- SHOWN:` notes and nothing else has no signal,
    its batch is clear, and `land --by auto` commits it, the notes on the commit all the same."""
    root = _repo(tmp_path)
    tree, _ = _shown(root)
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert (entry["signal_kinds"], entry["signals"]) == ([], []), entry
    assert batch["clear"] is True, batch
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    message = _git(tree, "log", "-1", "--format=%B")
    assert "Sdlc-Landed: by=auto" in message and "Approver's notes:\n- " in message, message


@needs_uv
def test_an_unchecked_note_keeps_the_batch_from_passing_itself(tmp_path, capsys) -> None:
    """831 R4: a batch holding one `- UNCHECKED:` note is never clear, its signal is `shown`,
    worded for the unchecked notes, and `land --by auto` refuses it with that text."""
    root = _repo(tmp_path)
    tree, _ = _shown(root, UNCHECKED_NOTE)
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert batch["clear"] is False, batch
    assert (entry["signal_kinds"], entry["signals"]) == (["shown"], [UNCHECKED_SAID]), entry
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and UNCHECKED_SAID in out["refusals"][0], out
    assert "Sdlc-Landed" not in _git(tree, "log", "-1", "--format=%B")


@needs_uv
@pytest.mark.parametrize("by", ["person", "auto", "autopilot"])
def test_the_commit_words_the_notes_alike_whoever_landed(tmp_path, by) -> None:
    """831 R7: the landing's message carries the unchecked notes' paragraph and then the plain
    ones', before `Findings seen:`, worded the same whoever landed it, never `Shown at landing`,
    and a rerun's message is the same."""
    root = _repo(tmp_path)
    tree, folder = _shown(root, SHOWN_NOTES + UNCHECKED_NOTE)
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [x] D1 (code round 1, finding): the copy reads flat → decided: "
        f"{factory.landing.SEEN_AT_LANDING}\n",
        encoding="utf-8",
    )
    message = factory.landing.land_message(tree, folder, by, False)
    assert message == factory.landing.land_message(tree, folder, by, False)
    assert _notes_said(PLAIN, UNCHECKED) + "\n\nFindings seen:" in message, message
    assert "Shown at landing" not in message, message


# A ledger holding findings in every state (479): D1 and D5 open; D2 answered `seen` in decide,
# D4 with the person's words, D6 by an earlier landing; D3 a default, never a finding.
FINDINGS_LEDGER = (
    "# Decisions\n\n"
    "- [ ] D1 (builder round 1, finding): half the Approach needed no code\n"
    "- [x] D2 (code round 1, finding): R4 names no table → decided: seen\n"
    "- [ ] D3 (builder round 1, default): page at 50\n"
    "  - OPTION: 50 — one screen\n"
    "- [x] D4 (ux round 1, finding): the copy reads flat → decided: fine, it's a draft\n"
    "- [ ] D5 (security round 2, finding): the token reaches the log\n"
    "- [x] D6 (builder round 1, finding): an earlier one → decided: seen at landing\n"
)
OPEN_FOUND = [
    {"id": "D1", "by": "builder round 1", "text": "half the Approach needed no code"},
    {"id": "D5", "by": "security round 2", "text": "the token reaches the log"},
]


@needs_uv
def test_land_parts_lists_only_open_findings(tmp_path) -> None:
    """479 R5: `land_parts()` gives each open finding line, in ledger order, as `{id, by, text}`;
    a finding ticked in decide (`seen` or the person's words), or by an earlier landing, and any
    line that isn't a finding, are never listed; a ledger with none gives `[]`."""
    root = _repo(tmp_path)
    tree = _ready(root, "found", "found's one")
    folder = _folder(tree)
    assert factory.landing.land_parts(folder, {})["findings"] == []
    (folder / "decisions.md").write_text(FINDINGS_LEDGER, encoding="utf-8")
    assert factory.landing.land_parts(folder, {})["findings"] == OPEN_FOUND


@needs_uv
def test_findings_are_listed_and_named_in_the_question(tmp_path, capsys) -> None:
    """479 R6: `land-check` carries each change's findings, the dialog lists them under
    `Findings to read:` right after the approver's notes (831 R6) and before `Looks filed:`, and the
    question adds `its agents' findings read as shown` right after the approver's-notes clause,
    only when some change has one; a batch with none is worded as before."""
    root = _repo(tmp_path)
    tree, folder = _shown(root)
    (folder / "decisions.md").write_text(FINDINGS_LEDGER, encoding="utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert entry["findings"] == OPEN_FOUND, entry
    listed = (
        "  Findings to read:\n"
        "  - D1 (builder round 1): half the Approach needed no code\n"
        "  - D5 (security round 2): the token reaches the log"
    )
    assert listed in batch["shown"], batch["shown"]
    assert batch["shown"].index("Approver's notes:") < batch["shown"].index("Findings to read:")
    clauses = "its approver's notes seen as shown, its agents' findings read as shown"
    assert clauses in batch["details"], batch["details"]
    # The order among the blocks, on the pure function: before `Looks filed:`.
    shown = factory.landing.land_shown([_entry(
        "001-a", shown=["a note"], unchecked=["an unrun path"], findings=OPEN_FOUND[:1],
        filed=[{"shown": "D7: a look → seed: t"}],
    )])  # fmt: skip
    heads = ("Approver's notes on what went unchecked:", "Approver's notes:", "Findings to read:",
             "Looks filed:")  # fmt: skip
    at = [shown.index(h) for h in heads]
    assert at == sorted(at), shown
    plain = factory.landing.land_shown([_entry("001-a")])
    assert "Findings" not in plain, plain
    alone = factory.landing.land_question([_entry("001-a", findings=OPEN_FOUND)], "main")
    assert "give, its agents' findings read as shown, committed" in alone, alone
    none = factory.landing.land_question([_entry("001-a", findings=[])], "main")
    assert none == factory.landing.land_question([_entry("001-a")], "main")
    assert "findings" not in none, none


# The findings alone: `_dispose()` ticks an open default under either yes, which isn't 479's.
FINDINGS_ONLY = FINDINGS_LEDGER.replace(
    "- [ ] D3 (builder round 1, default): page at 50\n  - OPTION: 50 — one screen\n", ""
)


def _found(root: Path, slug: str, line: str) -> tuple[Path, Path]:
    """A READY change whose ledger holds `FINDINGS_ONLY`, its README's first line `line`."""
    tree = _ready(root, slug, line)
    folder = _folder(tree)
    (folder / "decisions.md").write_text(FINDINGS_ONLY, encoding="utf-8")
    return tree, folder


@needs_uv
def test_land_by_person_ticks_only_the_findings_its_yes_saw(tmp_path, capsys, monkeypatch) -> None:
    """479 R8: `land --by person` ticks each finding its train entry recorded at `--begin` and
    still open, `→ decided: seen at landing`, every other line byte for byte as it was, and the
    ticks go into its commit; it ticks none with no live train entry, none `--by autopilot`, none
    filed after `--begin`, and never one the person answered in decide meanwhile."""
    root = _repo(tmp_path)
    alone, alone_folder = _found(root, "alone", "alone's one")
    code, out = _run(capsys, factory.landing.cmd_land, alone, alone.name[:3], "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert (alone_folder / "decisions.md").read_text(encoding="utf-8") == FINDINGS_ONLY, (
        "no live train entry: nothing ticked"
    )

    seen, seen_folder = _found(root, "seen", "seen's one")
    robot, robot_folder = _found(root, "robot", "robot's one")
    asked_about(factory, root, [seen.name, robot.name])
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[seen.name, robot.name],
                     by="person")  # fmt: skip
    assert code == 0 and out["state"] == "begun", out
    path = seen_folder / "decisions.md"
    # After the yes: D5 answered in decide, and a new finding D7 filed.
    before = (
        FINDINGS_ONLY.replace(
            "- [ ] D5 (security round 2, finding): the token reaches the log",
            "- [x] D5 (security round 2, finding): the token reaches the log → decided: seen",
        )
        + "- [ ] D7 (code land 1, finding): filed after the yes\n"
    )
    path.write_text(before, encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, seen, seen.name[:3], "person")
    assert (code, out["state"]) == (0, "committed"), out
    want = before.replace(
        "- [ ] D1 (builder round 1, finding): half the Approach needed no code\n",
        "- [x] D1 (builder round 1, finding): half the Approach needed no code"
        " → decided: seen at landing\n",
    )
    assert path.read_text(encoding="utf-8") == want
    rel = path.relative_to(seen).as_posix()
    assert _git(seen, "show", f"HEAD:{rel}") + "\n" == want, "the ticks are in its commit"

    monkeypatch.setattr(factory, "by_refusal", lambda root, by: None)
    code, out = _run(capsys, factory.landing.cmd_land, robot, robot.name[:3], "autopilot")
    assert (code, out["state"]) == (0, "committed"), out
    assert (robot_folder / "decisions.md").read_text(encoding="utf-8") == FINDINGS_ONLY, (
        "autopilot never reads a finding"
    )


SETTLED_ONLY = (
    "# Decisions\n\n"
    "- [x] D1 (code round 1, default): Log the id? → settled by the approver: spec R4\n"
    "  - OPTION: no — quieter logs\n"
    "  - OPTION: yes — easier tracing\n"
    "- [x] D2 (builder round 1, blocking): Keep drafts? → decided: yes\n"
)
SHOWN_MARK = factory.run_records.SHOWN_AT_LANDING


def _settled(root: Path, slug: str) -> tuple[Path, Path]:
    """A READY change whose ledger holds `SETTLED_ONLY`, its README's first line its slug."""
    tree = _ready(root, slug, f"{slug}'s one")
    folder = _folder(tree)
    (folder / "decisions.md").write_text(SETTLED_ONLY, encoding="utf-8")
    return tree, folder


@needs_uv
def test_begin_records_the_settled_calls_its_yes_showed(tmp_path, capsys) -> None:
    """693 R16: `train --begin` records each change's settled ids in its train entry
    (`settled`), as it records its findings."""
    root = _repo(tmp_path)
    tree, _ = _settled(root, "shown")
    asked_about(factory, root, [tree.name])
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person")
    assert code == 0 and out["state"] == "begun", out
    assert factory.read_train(root)["changes"][tree.name]["settled"] == ["D1"]


@needs_uv
def test_land_by_person_marks_each_settled_call_its_yes_showed(tmp_path, capsys) -> None:
    """693 R16: `land --by person` adds `  - SHOWN AT LANDING` as the last indented line under
    each settled line its train entry recorded and still settled, every other line as it was, the
    mark in its commit; one settled after `--begin` is never marked, and a rerun adds nothing."""
    root = _repo(tmp_path)
    tree, folder = _settled(root, "shown")
    asked_about(factory, root, [tree.name])
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person")
    assert code == 0 and out["state"] == "begun", out
    path = folder / "decisions.md"
    later = "- [x] D3 (code round 1, default): Trim it? → settled by the approver: spec R5\n"
    path.write_text(SETTLED_ONLY + later, encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, tree, tree.name[:3], "person")
    assert (code, out["state"]) == (0, "committed"), out
    want = (
        SETTLED_ONLY.replace(
            "  - OPTION: yes — easier tracing\n",
            f"  - OPTION: yes — easier tracing\n{SHOWN_MARK}\n",
        )
        + later
    )
    assert path.read_text(encoding="utf-8") == want
    rel = path.relative_to(tree).as_posix()
    assert _git(tree, "show", f"HEAD:{rel}") + "\n" == want, "the marks are in its commit"
    assert factory.landing._see_settled(tree, folder) == []
    assert path.read_text(encoding="utf-8") == want, "a rerun adds nothing twice"


@needs_uv
def test_autopilots_yes_marks_no_settled_call(tmp_path, capsys, monkeypatch) -> None:
    """693 R16: autopilot's yes (`_dispose()` alone) never marks a settled call shown."""
    root = _repo(tmp_path)
    tree, folder = _settled(root, "robot")
    asked_about(factory, root, [tree.name])
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person")
    assert code == 0, out
    monkeypatch.setattr(factory, "by_refusal", lambda root, by: None)
    code, out = _run(capsys, factory.landing.cmd_land, tree, tree.name[:3], "autopilot")
    assert (code, out["state"]) == (0, "committed"), out
    assert (folder / "decisions.md").read_text(encoding="utf-8") == SETTLED_ONLY


@needs_uv
def test_the_commit_lists_the_findings_seen_at_landing(tmp_path) -> None:
    """479 R9: the landing's message carries `Findings seen:` right after `Approver's notes:`,
    one line for each finding the person's yes ticked `seen at landing`, in ledger order, never
    one answered in decide; none with none; the same text on a rerun."""
    root = _repo(tmp_path)
    tree, folder = _shown(root)
    plain = factory.landing.land_message(tree, folder, "person", False)
    assert "Findings seen:" not in plain, plain
    (folder / "decisions.md").write_text(
        FINDINGS_LEDGER.replace(
            "- [ ] D5 (security round 2, finding): the token reaches the log",
            "- [x] D5 (security round 2, finding): the token reaches the log"
            " → decided: seen at landing",
        ),
        encoding="utf-8",
    )
    message = factory.landing.land_message(tree, folder, "person", False)
    seen = (
        "Findings seen:\n"
        "- D5 (security round 2): the token reaches the log\n"
        "- D6 (builder round 1): an earlier one"
    )
    assert seen in message, message
    assert message.index("Approver's notes:") < message.index("Findings seen:"), message
    assert "D2 (" not in message and "D4 (" not in message, "a decide answer is never listed"
    assert factory.landing.land_message(tree, folder, "person", False) == message


LOOKS_FILED = (
    "# Decisions\n\n"
    "- [x] D1 (approver round 1, look): the empty state reads bare → decided: file as seed: "
    "Word the empty drafts state\n"
    "  - RISK: low: a new user sees a blank page\n"
    "- [x] D2 (approver round 1, look): an open Medium finding → decided: file as bug: med: "
    "README.md, docs/a.md: The second line is never read\n"
    "  - RISK: medium: a reader misses the second line\n"
    "- [x] D3 (approver round 1, look): the copy → decided: accepted as built\n"
    "  - RISK: low: it reads flat\n"
    "- [x] D4 (approver round 0, look): an older look → decided: file as seed: Keep the old one\n"
)


@needs_uv
def test_a_look_answered_file_is_held_for_close_once(tmp_path, capsys) -> None:
    """465 R7: each look answered `file as …`, current or not, is listed as `filed`, shown under
    `Looks filed:`, worded in the question, and held at the person's yes in `entries.md`, never
    the register: a seed as an `[idea]`, a bug as a `[bug]` with `Severity:` and `Paths:`, each
    once however often the landing reruns, its id from the same `next-entry` call; the commit's
    `Carried forward:` names each with its entry's id."""
    root = _repo(tmp_path)
    tree = _ready(root, "looked", "looked's one")
    folder = _folder(tree)
    (folder / "decision.md").write_text(
        "DECISION: ESCALATE\n\nTwo looks to file.\n\n- IMPACT: minor — a test change\n"
        "- ESCALATED: look: the empty state reads bare\n"
        "  - RISK: low: a new user sees a blank page\n"
        "- ESCALATED: look: an open Medium finding\n"
        "  - RISK: medium: a reader misses the second line\n"
        "- ESCALATED: look: the copy\n  - RISK: low: it reads flat\n",
        encoding="utf-8",
    )
    (folder / "decisions.md").write_text(LOOKS_FILED, encoding="utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert [(f["id"], "bug" in f, f.get("seed")) for f in entry["filed"]] == [
        ("D1", False, "Word the empty drafts state"),
        ("D2", True, None),
        ("D4", False, "Keep the old one"),
    ], entry["filed"]
    assert (
        "  Looks filed:\n  - D1: the empty state reads bare → seed: Word the empty drafts state\n"
        "  - D2: an open Medium finding → filed as a bug, med: The second line is never read "
        "(README.md, docs/a.md)\n  - D4: an older look → seed: Keep the old one"
    ) in batch["shown"], batch["shown"]
    assert "its looks filed as shown" in batch["details"], batch["details"]
    register = root / ".sdlc" / "work" / "inbox.md"
    before = register.read_text(encoding="utf-8") if register.is_file() else None
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    after = register.read_text(encoding="utf-8") if register.is_file() else None
    assert after == before, "the register is close's to write"
    held = (folder / factory.landing.ENTRIES).read_text(encoding="utf-8")
    entries = sdlc.inbox_entries(_held(tree))
    assert [(e["status"], e["title"]) for e in entries] == [
        ("idea", "Word the empty drafts state"), ("bug", "The second line is never read"),
        ("idea", "Keep the old one"),
    ], entries  # fmt: skip
    bugs, problems = sdlc.bug_entries(_held(tree))
    assert problems == [] and [(b["severity"], b["paths"]) for b in bugs] == [
        ("med", ["README.md", "docs/a.md"])
    ]
    ids = [e["id"] for e in entries]
    message = _git(tree, "log", "-1", "--format=%B")
    assert (
        f"Carried forward:\n- D1: the empty state reads bare → seed: {ids[0]}\n"
        f"- D2: an open Medium finding → bug: {ids[1]}\n- D4: an older look → seed: {ids[2]}\n"
    ) in message, message
    # A rerun holds nothing twice.
    factory.landing._dispose(tree, folder, {"undone": {"items": []}, "checks": {"checks": []},
                                            "cases": {}})  # fmt: skip
    assert (folder / factory.landing.ENTRIES).read_text(encoding="utf-8") == held


def test_a_bad_bug_answer_is_held_as_a_seed_saying_why(tmp_path, monkeypatch) -> None:
    """465 R7: a bug answer whose severity isn't a word of the process doc's, or that names no
    paths, is a seed saying why, never a refusal; an answer that reads as neither form is a seed
    titled by the look's target; a good bug stays a bug."""
    monkeypatch.setattr(factory.landing, "severity_words", lambda root: (["high", "low"], ""))
    answers = {
        "D1": "file as bug: severe: src/a.py: Severe isn't a word",
        "D2": "file as bug: high: : No paths at all",
        "D3": "file as bug: just words",
        "D4": "file as seed: A plain seed",
        "D5": "file as bug: high: src/a.py, src/b.py: A good bug",
    }
    ledger = [
        {"id": i, "kind": "look", "text": f"look {i}", "decided_by": "person", "answer": a}
        for i, a in answers.items()
    ]
    filed = factory.landing.look_filings(tmp_path, ledger)
    assert [f["shown"] for f in filed] == [
        "D1: look D1 → seed: Severe isn't a word (asked to file as a bug, but severe isn't one of "
        "high, low)",
        "D2: look D2 → seed: No paths at all (asked to file as a bug, but it names no paths)",
        "D3: look D3 → seed: look D3 (the answer reads as neither filing's form)",
        "D4: look D4 → seed: A plain seed",
        "D5: look D5 → filed as a bug, high: A good bug (src/a.py, src/b.py)",
    ], filed
    assert filed[4]["bug"] == {"severity": "high", "paths": ["src/a.py", "src/b.py"],
                               "title": "A good bug"}  # fmt: skip
    autopilot = [{**ledger[3], "decided_by": "autopilot"}]
    assert factory.landing.look_filings(tmp_path, autopilot) == [], "the person's answer alone"


@needs_uv
def test_an_approvers_person_step_is_a_landing_step(tmp_path, capsys) -> None:
    """465 R10: the approver's `- PERSON:` lines are read after the builder's, each step once, a
    `[before build]` mark dropped; the landing shows them and its `person` signal fires, which
    autopilot holds for; `person_lines()` never reads `decision.md`, so nothing is raised."""
    root = _repo(tmp_path)
    tree = _stepped(root, "stepped")
    folder = _folder(tree)
    decision = folder / "decision.md"
    eval_step = "run the paid eval, the maintainer"
    decision.write_text(
        decision.read_text(encoding="utf-8")
        + f"- PERSON: {STEP}\n- `PERSON: [before build] {eval_step}`\n",
        encoding="utf-8",
    )
    assert factory.person_steps(folder) == [STEP, eval_step]
    assert [s for _, s, _ in factory.person_lines(folder)] == [STEP]
    assert factory.before_build_raises(folder) == []
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert entry["person"] == [STEP, eval_step]
    assert f"  Person's steps:\n  - {STEP}\n  - {eval_step}" in batch["shown"], batch["shown"]
    assert entry["signal_kinds"] == ["person"], entry


ONE_ASKED = (
    "Land 1 change in this order, 001-a, each shipped with its approver's impact as shown, or the "
    "one you give, committed, stacked in this order on main, gated once at the tip (a change "
    "alone on the base reusing its round gate where that passed on the tree that lands, running "
    "only what a round check left out; a red tip bisected and the change at fault patched in "
    "place by the builder; a change whose landing review keeps changes patched in place too; up "
    "to 3 patch rounds a change, each gated and, beside its gate, reviewed by the reviewers that "
    "raised what it builds and, on a sensitive path, security (none for one that changes no "
    "code, or answers a red alone off a sensitive path); the train "
    "stopping for you on a fourth round, a loop, or a patch that changes these terms; "
    "a conflict resolved by one landing agent and reviewed again), brought up to date as often "
    "as main moves while landing, up to 3 times (a move that touches only the register rebased "
    "as each change closes, never gated or reviewed again), and closed in order, pushed as "
    "git.push says? (yes / yes, with a change / leave one out / no)"
)
ONE_SHORT = (
    "Yes lands 1 change in this order, 001-a: each committed, stacked on main, gated once at the "
    "tip, and closed in order. A red or a kept change is patched in place, up to 3 rounds a "
    "change."
)


def test_the_landing_question_names_the_marshal_for_two_or_more() -> None:
    """596 R17: for a batch of two or more, the long form and the short form each say the marshal
    may change the order (dependencies kept), put back a change that can't land on these terms,
    and stop the train for you, gated or not, landed or proposed; a batch of one reads exactly as
    before."""
    landing = factory.landing
    two = [_entry("001-a", signals=[]), _entry("002-b", signals=[])]
    said = (
        "a marshal agent able to change this order (each change kept after what it depends on), "
        "put back a change that can't land on these terms, or stop the train for you"
    )
    short = (
        "The marshal may change the order (dependencies kept), put back a change that can't land "
        "on these terms, or stop the train for you."
    )
    for kw in ({}, {"gated": False}, {"pr": True}):
        asked = landing.land_question(two, "main", **kw)
        assert f"), {said}, brought up to date as often as main moves" in asked, (kw, asked)
        opening, _ = landing.land_short(two, "main", **kw)
        assert opening.endswith(f" {short}"), (kw, opening)
    one = [_entry("001-a", signals=[])]
    assert landing.land_question(one, "main") == ONE_ASKED
    assert landing.land_short(one, "main") == (ONE_SHORT, [])
    assert "marshal" not in landing.land_question(one, "main", gated=False, pr=True)
    assert "marshal" not in landing.land_short(one, "main", gated=False, pr=True)[0]
    # 604 R16: with `[land] auto` on, the yes also covers the marshal adding a change that became
    # ready since, only one with no signal, which lands by=auto; with it off, the words stay.
    joins = (
        "a marshal agent able to change this order (each change kept after what it depends on), "
        "put back a change that can't land on these terms, stop the train for you, or add a "
        "change that became ready since, only one with no signal, which lands by=auto"
    )
    joins_short = (
        "The marshal may change the order (dependencies kept), put back a change that can't land "
        "on these terms, stop the train for you, or add a change that became ready since, only "
        "one with no signal, which lands by=auto."
    )
    for kw in ({}, {"gated": False}, {"pr": True}):
        asked = landing.land_question(two, "main", joins=True, **kw)
        assert f"), {joins}, brought up to date as often as main moves" in asked, (kw, asked)
        assert landing.land_short(two, "main", joins=True, **kw)[0].endswith(f" {joins_short}")
        assert said in landing.land_question(two, "main", joins=False, **kw)
    assert landing.land_question(one, "main", joins=True) == ONE_ASKED, "one: no marshal"
    assert landing.land_short(one, "main", joins=True) == (ONE_SHORT, [])


def test_land_message_says_a_change_joined_mid_train(tmp_path) -> None:
    """604 R11: a change the marshal added says `joined=mid-train` on its `Sdlc-Landed:` line,
    right after `by=` and before `impact=`, `proposed=` and `unreviewed=`; one that didn't join
    says nothing of it."""
    folder = tmp_path / ".sdlc" / "work" / "008-reopen-drafts"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(
        "---\nid: 008\n---\n\n# 008 — Reopen saved drafts\n\n## Problem\n\nNo way back.\n",
        encoding="utf-8",
    )
    message = factory.landing.land_message(
        tmp_path, folder, "auto", False, unreviewed=["a.py"], persons="minor", joined=True
    )
    assert message.rstrip().splitlines()[-1] == (
        "Sdlc-Landed: by=auto joined=mid-train impact=minor proposed=unset unreviewed=1 "
        "signals=none"
    )
    plain = factory.landing.land_message(tmp_path, folder, "auto", False)
    assert plain.rstrip().endswith("Sdlc-Landed: by=auto signals=none") and "joined" not in plain


def test_the_landing_question_names_only_what_the_batch_holds() -> None:
    """103 R3: the script words the question, a clause for each thing some change holds."""
    plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main")
    assert plain == (
        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as "
        "shown, or the one you give, "
        "committed, stacked in this order on main, gated once at the tip (a change alone on the "
        "base reusing its round gate where that passed on the tree that lands, running only "
        "what a round check left out; a red tip bisected and the change at fault patched in "
        "place by the builder; a change whose landing review keeps changes patched in place "
        "too; up to 3 patch rounds a change, each gated and, beside its gate, reviewed by the "
        "reviewers that raised what it builds and, on a sensitive path, security (none for one "
        "that changes no code, or answers a red alone off a sensitive path); "
        "the train stopping for you on a fourth round, a loop, or a patch that "
        "changes these terms; a conflict resolved by one landing agent and reviewed again), "
        "a marshal agent able to change this order (each change kept after what it depends on), "
        "put back a change that can't land on these terms, or stop the train for you, "
        "brought up to date as often as main moves while "
        "landing, up to 3 times (a move that touches only the register rebased as each "
        "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
        "says? "
        "(yes / yes, with a change / leave one out / no)"
    )
    moving = factory.landing.land_question([_entry("001-a")], "main", 5)
    assert "as often as main moves while landing, up to 5 times" in moving, "the base's land.moves"
    check = {"name": "x", "command": "true"}
    cases = {"scope": ["ship-basic"], "cap_usd": 5, "noted": True}
    full = factory.landing.land_question(
        [
            _entry("001-a", checks=[check], cases=cases, recover=["a/: b"]),
            _entry(
                "002-b",
                cases=cases,
                assumed=[{"id": "D1", "text": "t"}],
                undone=[{"line": 1, "text": "t", "seed": "t"}],
            ),
        ],  # fmt: skip
        "trunk",
    )
    assert full == (
        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as "
        "shown, or the one you give, its "
        "acceptance checks run as shown, and again as stacked, its skills' cases run as shown (at "
        "most $10), its undone notes carried "
        "or dropped and its assumed decisions confirmed as shown, with how to recover shown, "
        "committed, stacked in this order on trunk, gated once at the tip (a change alone on the "
        "base reusing its round gate where that passed on the tree that lands, running only "
        "what a round check left out; a red tip bisected and the change at fault patched in "
        "place by the builder; a change whose landing review keeps changes patched in place "
        "too; up to 3 patch rounds a change, each gated and, beside its gate, reviewed by the "
        "reviewers that raised what it builds and, on a sensitive path, security (none for one "
        "that changes no code, or answers a red alone off a sensitive path); "
        "the train stopping for you on a fourth round, a loop, or a patch that "
        "changes these terms; a conflict resolved by one landing agent and reviewed again), "
        "a marshal agent able to change this order (each change kept after what it depends on), "
        "put back a change that can't land on these terms, or stop the train for you, "
        "brought up to date as often as trunk moves while "
        "landing, up to 3 times (a move that touches only the register rebased as each "
        "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
        "says? "
        "(yes / yes, with a change / leave one out / no)"
    )
    only = factory.landing.land_question([_entry("001-a", checks=[check])], "main")
    assert "its acceptance checks run as shown, and again as stacked, committed" in only
    assert "$" not in only and "slow gate" not in only, "185 R10: no build clause unless asked"
    built = factory.landing.land_question([_entry("001-a", build=True), _entry("002-b")], "main")
    assert "give, its slow gate run once at the tip, committed" in built, built
    assert "acceptance" not in built, "no checks clause without checks"
    assert only.startswith("Land 1 change in this order, 001-a,")
    cases_only = factory.landing.land_question([_entry("001-a", cases=cases)], "main")
    assert "its skills' cases run as shown (at most $5)," in cases_only
    assert "accepted" not in cases_only
    # 156 R15: a failed or skipped case, seen in the question, is accepted by its yes.
    for seen in ({"failed": [{"case": "ship-basic", "graders": []}]}, {"skipped": "declined"}):
        accepted = factory.landing.land_question([_entry("001-a", cases={**cases, **seen})], "main")
        assert ("its skills' cases run as shown (at most $5), its failed or skipped skills' cases "
                "approved as shown, committed") in accepted, accepted  # fmt: skip
    notes = factory.landing.land_question(
        [_entry("001-a", undone=[{"line": 1, "text": "t", "seed": "t"}])], "main")  # fmt: skip
    assert "its undone notes carried or dropped as shown," in notes and "assumed" not in notes
    decided = factory.landing.land_question(
        [_entry("001-a", assumed=[{"id": "D1", "text": "t"}])], "main"
    )
    assert "its assumed decisions confirmed as shown," in decided and "undone" not in decided
    assert "recover" not in decided
    # 217 R7: on a base with no check, the question says the tip isn't gated, and why; a kept
    # change is still patched in place (581 R16).
    ungated = factory.landing.land_question([_entry("001-a")], "main", gated=False)
    assert ungated == (
        "Land 1 change in this order, 001-a, each shipped with its approver's impact as shown, "
        "or the one you give, "
        "committed, stacked in this order on main, not gated, since main names no [commands] "
        "check (a conflict resolved by one landing agent and reviewed again; a change whose "
        "landing review keeps changes patched in place by the builder; up to 3 patch rounds a "
        "change, each reviewed by the reviewers that raised what it builds and, on a sensitive "
        "path, security (none for one that changes no code); "
        "the train stopping for you on a fourth round, "
        "a loop, or a patch that changes these terms), brought up to date "
        "as often as main moves while landing, up to 3 times (a move that touches only the "
        "register rebased as each change closes, never gated or reviewed again), and closed in "
        "order, pushed as "
        "git.push says? (yes / yes, with a change / leave one out / no)"
    )
    assert factory.landing.land_question([_entry("001-a")], "main", gated=True) == (
        factory.landing.land_question([_entry("001-a")], "main")
    ), "gated by default"


def test_the_land_question_names_register_moves() -> None:
    """270 R7: the yes covers a move of the register alone landing with no new gate, so the
    question says so, gated or not, right after the bound on following the base."""
    clause = (
        "up to 2 times (a move that touches only the register rebased as each change closes, "
        "never gated or reviewed again), and closed in order"
    )
    for gated in (True, False):
        asked = factory.landing.land_question([_entry("001-a")], "main", 2, gated=gated)
        assert clause in asked, asked


STEP = "R4: run the paid eval suite and check it passes, the maintainer"


def _stepped(root: Path, slug: str) -> Path:
    """A ready change whose round-1 builder report names a person's step (250)."""
    tree = _ready(root, slug, f"{slug}'s one")
    (_folder(tree) / "build" / "round-1.md").write_text(
        f"Built.\n\n- PERSON: {STEP}\n", encoding="utf-8"
    )
    return tree


@needs_uv
def test_land_check_carries_person_steps(tmp_path, capsys) -> None:
    """250 R7: each batch entry carries its person's steps, read from its builder reports, and
    an entry with none an empty list; the dialog lists them right after its checks (R9)."""
    root = _repo(tmp_path)
    stepped, plain = _stepped(root, "stepped"), _ready(root, "plain", "plain's one")
    (_folder(stepped) / "checks.md").write_text(CHECKS, encoding="utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    by = {c["change"]: c for c in batch["batch"]}
    assert by[stepped.name]["person"] == [STEP] and by[plain.name]["person"] == []
    assert (
        f"  Acceptance checks:\n  - It runs: true\n  Person's steps:\n  - {STEP}" in batch["shown"]
    )
    assert batch["shown"].count("Person's steps") == 1, batch["shown"]


@needs_uv
def test_a_person_step_keeps_the_batch_from_clearing(tmp_path, capsys) -> None:
    """250 R8: a person's step is a signal of its own kind, so the batch is never clear and `land
    --by auto` refuses it; the person's yes lands it."""
    root = _repo(tmp_path)
    tree = _stepped(root, "stepped")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    entry = batch["batch"][0]
    assert entry["signal_kinds"] == ["person"], entry["signals"]
    assert entry["signals"] == ["person's steps to run or confirm: 1"]
    assert batch["clear"] is False
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "person's steps to run or confirm" in out["refusals"][0], out
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out


def test_the_landing_question_names_person_steps() -> None:
    """250 R9: the clause for person's steps comes right after the checks', only when a change
    has one; the four answers stay."""
    check = {"name": "x", "command": "true"}
    asked = factory.landing.land_question(
        [_entry("001-a", checks=[check], person=[STEP]), _entry("002-b")], "main"
    )
    assert (
        "its acceptance checks run as shown, and again as stacked, its person's steps run or "
        "confirmed by you as shown, committed"
    ) in asked, asked
    alone = factory.landing.land_question([_entry("001-a", person=[STEP])], "main")
    assert "give, its person's steps run or confirmed by you as shown, committed" in alone
    for q in (asked, alone):
        assert q.endswith("(yes / yes, with a change / leave one out / no)")
    for none in ([_entry("001-a")], [_entry("001-a", person=[])]):
        assert "person's steps" not in factory.landing.land_question(none, "main")


@needs_uv
def test_a_person_step_is_never_an_acceptance_check(tmp_path, capsys) -> None:
    """250 R10: a step is never a check: not among `checks`, not run by `accept` or the loop, no
    `command`, and the train's steps are the ones they were, with 555's `wait`, 581's patch
    round, 596's `marshal`, 614's `patch-aside` and 792's `finish` beside them."""
    root = _repo(tmp_path)
    tree = _stepped(root, "stepped")
    folder = _folder(tree)
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    entry = batch["batch"][0]
    assert entry["checks"] == [] and entry["person"] == [STEP]
    assert not any("acceptance checks" in s for s in entry["signals"]), entry["signals"]
    assert factory.landing._checks_now(folder, tree)[0] == []
    assert "Acceptance checks" not in batch["shown"] and "acceptance" not in batch["details"]
    assert set(factory.train.RUN_STEPS) == {
        "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
        "arbitrate", "mend", "close", "wait", "patch", "patch-build", "patch-check", "patch-fix",
        "patch-arbitrate", "patch-mend", "patch-end", "marshal", "patch-aside", "finish",
    }  # fmt: skip


@needs_uv
@pytest.mark.parametrize("check", [None, "true"], ids=["no-check", "check"])
def test_land_check_words_an_ungated_question(tmp_path, capsys, check) -> None:
    """217 R7: `land-check` asks the ungated question only when the base branch names no
    `[commands] check`, read from the base branch, never the checkout."""
    root = _repo(tmp_path)
    if check:
        _config(root, f'[commands]\ncheck = "{check}"\n')
    tree = _ready(root, "lone", "lone's one")
    if not check:
        # The change's own copy names a check: it never stands in for the base branch's.
        (tree / ".sdlc").mkdir(exist_ok=True)
        (tree / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "true"\n', "utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and batch["details"], batch
    if check:
        assert "gated once at the tip" in batch["details"], batch["details"]
    else:
        assert "not gated, since main names no [commands] check" in batch["details"]
        assert "gated once at the tip" not in batch["details"]


@pytest.mark.portable
def test_the_question_names_the_reused_gate_when_gated() -> None:
    """484 R9: a gated question says a change alone on the base whose build gate passed on the
    tree that lands has it reused, and what a round check left out runs, in `REUSE_SAID`'s words;
    an ungated one never does."""
    batch = [{"change": "001-a", "checks": [], "cases": {}, "undone": [], "assumed": [],
              "recover": []}]  # fmt: skip
    said = factory.landing.REUSE_SAID
    assert "reus" in said and "round check left out" in said, said
    assert said in factory.landing.land_question(batch, "main")
    assert said not in factory.landing.land_question(batch, "main", gated=False)


def test_the_landed_gate_kinds_are_the_trailers() -> None:
    """484 R11: the factory's kinds are the ones the metrics contract names, in order."""
    assert factory.landing.GATE_KINDS == sdlc.metrics.LANDED_GATES
    assert "pr" in factory.landing.GATE_KINDS, "708 R11: a pull request's checks gated it"


def test_the_landed_signal_kinds_are_the_trailers() -> None:
    """817 R8: the kinds a landing records are the factory's signal kinds, in order."""
    assert factory.landing.SIGNAL_KINDS == sdlc.metrics.LANDED_SIGNALS


# ---------------------------------------------------------------- one change read once (817)

# A probe on the base branch that refuses every change, naming its checkout.
PROBE_REFUSES = 'echo "SDLC-PROBE: refuse: the base says no"\n'


def _counting(monkeypatch, name: str) -> list[tuple]:
    """Each call of `landing.<name>` from now on, its arguments, the call still made."""
    calls: list[tuple] = []
    real = getattr(factory.landing, name)

    def counted(*args, **kwargs):
        calls.append(args)
        return real(*args, **kwargs)

    monkeypatch.setattr(factory.landing, name, counted)
    return calls


@needs_uv
def test_a_change_entry_reads_its_parts_once_but_after_a_probe(tmp_path, monkeypatch) -> None:
    """817 R13: `change_entry()` reads `land_parts()` once, reusing what `land_signals()` read,
    unless the base branch's `[land] probe` is set and runs (`probe`), which may edit the
    checkout: then twice."""
    root = _repo(tmp_path)
    _ready(root, "parts", "parts's one")
    [r] = factory.parking.ready(root)
    cfg = factory.load_config(root)[0]
    probed = {**cfg, "land": {**cfg["land"], "probe": "true {checkout}"}}
    counts = []
    for config, probe in ((cfg, True), (probed, False), (probed, True)):
        calls = _counting(monkeypatch, "land_parts")
        factory.landing.change_entry(r, config, probe=probe)
        counts.append(len(calls))
        monkeypatch.undo()
    assert counts == [1, 1, 2], counts


def _as_the_base_reads(monkeypatch) -> None:
    """The landing's reading as the base branch makes it, kept here as the reference (817 R14):
    `_behind_base()` always asks git for the merge base, the diff and the change's paths, and
    `land_signals()` hands back no parts, so `change_entry()` reads them a second time."""
    L = factory.landing
    real = L.land_signals

    def always(worktree: Path, base: str, bound: int | None = None) -> tuple[int, list[str]]:
        count = L._behind_count(worktree, base)
        if count is None:
            return 0, []
        fork = factory._git(worktree, "merge-base", f"refs/heads/{base}", "HEAD")
        moved = L._z_listing(worktree, "diff", "--name-only", "--no-renames", "-z", fork,
                             f"refs/heads/{base}") if fork else None  # fmt: skip
        mine = set(factory._changed_paths(worktree, base))
        return count, [p for p in moved or [] if p in mine]

    def unshared(*args, parts: dict | None = None, **kwargs):
        return real(*args, **kwargs)

    monkeypatch.setattr(L, "_behind_base", always)
    monkeypatch.setattr(L, "land_signals", unshared)


@needs_uv
def test_the_reads_dropped_change_no_signal(tmp_path, monkeypatch) -> None:
    """817 R14: over ready changes that between them raise `behind` (below and past the bound),
    `probe`, `finding`, `checks`, and `open` with `assumed`, each change's entry, its `signals`,
    `signal_kinds`, `excluded` and parts among it, and whether the batch is clear, are the same
    as the reference read as the base reads today (`_as_the_base_reads()`), with the probe and
    without it."""
    root = _repo(tmp_path)
    (root / "probe.sh").write_text(PROBE_REFUSES, encoding="utf-8", newline="\n")
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "factory.toml").write_text(
        '[land]\nprobe = "sh probe.sh {checkout}"\n', encoding="utf-8", newline="\n"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a probe")
    found, folder = _found(root, "found", "found's one")
    (folder / "decisions.md").write_text(FINDINGS_LEDGER, encoding="utf-8")
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    _resnap(found)
    _ready(root, "far", "far's one")
    for k in range(25):
        if k == 0:
            (root / "README.md").write_text("one\ntwo\nthree, said main\n", encoding="utf-8")
            _git(root, "commit", "-q", "-am", "main edits README")
        else:
            (root / f"elsewhere-{k}.txt").write_text("moved on\n", encoding="utf-8")
            _git(root, "add", "-A")
            _git(root, "commit", "-q", "-m", f"main moves on, {k}")
    near = _ready(root, "near", "near's one")
    (root / "elsewhere-25.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "main moves on, 25")
    cfg = factory.load_config(root)[0]
    assert cfg["land"]["probe"] == "sh probe.sh {checkout}", cfg["land"]
    ready = factory.parking.ready(root)
    readings = {}
    for probe in (True, False):
        now = [factory.landing.change_entry(r, cfg, probe=probe) for r in ready]
        with monkeypatch.context() as patched:
            _as_the_base_reads(patched)
            then = [factory.landing.change_entry(r, cfg, probe=probe) for r in ready]
        assert now == then, (probe, now, then)
        clear = [not any(e["signals"] for e in entries) for entries in (now, then)]
        assert clear[0] == clear[1] is False
        readings[probe] = now
    kinds = {k for e in readings[True] for k in e["signal_kinds"]}
    assert {"behind", "probe", "finding", "checks", "open", "assumed"} <= kinds, kinds
    by_name = {e["change"]: e for e in readings[True]}
    assert "behind" not in by_name[near.name]["signal_kinds"], "one below the bound"
    assert "behind" in by_name[found.name]["signal_kinds"], "one past it"


INTENT = """---
id: 007
slug: page-drafts
tier: 1
stage: test
---

# 007 — Drafts are paged

> Stage 1: why this change is worth making.

## Problem

The drafts list loads every draft.
It is slow past a hundred.

## Outcome

- The list shows 50 at a time.

## Affected

- **Area:** drafts.
"""


def test_intent_parts_quote_the_title_problem_and_outcome(tmp_path) -> None:
    """131: the landing quotes what each change is from its intent, never a summary of it."""
    folder = tmp_path / "007-page-drafts"
    folder.mkdir()
    (folder / "intent.md").write_text(INTENT, encoding="utf-8")
    assert factory.landing.intent_parts(folder) == {
        "title": "Drafts are paged",
        "problem": "The drafts list loads every draft.\nIt is slow past a hundred.",
        "outcome": "- The list shows 50 at a time.",
    }
    assert factory.landing.intent_parts(tmp_path) == {"title": "", "problem": "", "outcome": ""}


def test_the_dialog_shows_each_failed_or_skipped_case() -> None:
    """156 R15: under a change's cases, each failed case with its failing graders and the run's
    traces, each the sandbox spoiled, and a skip with why: what the yes accepts."""
    cases = {
        "scope": ["ship-basic", "ship-risky"],
        "cap_usd": 5,
        "noted": True,
        "failed": [{"case": "ship-basic", "graders": ["asks-the-question"]}],
        "environment": ["ship-risky"],
        "skipped": None,
        "run": ".sdlc/reports/cases-1",
    }
    assert factory.landing.land_shown([_entry("007-a", cases=cases)]) == (
        "007-a\n"
        "  Impact: none proposed\n"
        "  Skills' cases (at most $5): ship-basic, ship-risky\n"
        "  - failed: ship-basic (asks-the-question), trace in .sdlc/reports/cases-1/traces\n"
        "  - hit the environment: ship-risky"
    )
    skipped = {**cases, "failed": [], "environment": [], "skipped": "declined", "run": None}
    assert factory.landing.land_shown([_entry("007-a", cases=skipped)]).endswith(
        "\n  - skipped: declined"
    )


def test_land_shown_names_each_changes_impact() -> None:
    """275 R1: each change's impact, right under its title: the approver's part, or none proposed,
    so the yes approves an impact the dialog shows."""
    title = {"title": "Drafts are paged", "problem": "p", "outcome": "o"}
    check = {"name": "It runs", "command": "true"}
    shown = factory.landing.land_shown(
        [_entry("007-a", intent=title, impact="breaking", checks=[check]), _entry("008-b")]
    )
    assert shown == (
        "007-a — Drafts are paged\n"
        "  Impact: breaking (its approver's)\n"
        "  Acceptance checks:\n"
        "  - It runs: true\n"
        "\n"
        "008-b\n"
        "  Impact: none proposed"
    ), shown


def test_the_dialog_shows_each_disposition_and_assumed_decision() -> None:
    """131: what the question calls `as shown` is in the text the dialog shows: each change by its
    title, each undone note with its disposition, each assumed decision, check, case, recovery and
    agent nit to file, and a change with none of them by its title and impact alone (275 R1)."""
    title = {"title": "Drafts are paged", "problem": "p", "outcome": "o"}
    bug = "filed as a bug, med: The second line is never read (README.md, docs/a.md)"
    shown = factory.landing.land_shown([
        _entry(
            "007-page-drafts", intent=title,
            checks=[{"name": "It runs", "command": "true"}],
            cases={"scope": ["ship-basic"], "cap_usd": 5, "noted": True},
            undone=[
                {"line": 3, "text": "Page the list", "seed": "Page the list"},
                {"line": 4, "text": "pre-existing: README.md:2: two", "bug": {}, "shown": bug},
                {"line": 5, "text": "Rename the flag", "dropped": "the flag went away"},
            ],
            assumed=[{"id": "D1", "text": "Page at 50? Going with 50."}],
            recover=["deploy/: fix forward"],
            nits=[{"shown": "[nit] Rename x (naming, S, low; a.py)"}],
        ),
        _entry("008-plain", intent={"title": "Plain", "problem": "", "outcome": ""}),
    ])  # fmt: skip
    assert shown == (
        "007-page-drafts — Drafts are paged\n"
        "  Impact: none proposed\n"
        "  Acceptance checks:\n"
        "  - It runs: true\n"
        "  Skills' cases (at most $5): ship-basic\n"
        "  Undone notes:\n"
        "  - Page the list → seed: Page the list\n"
        "  - pre-existing: README.md:2: two → " + bug + "\n"
        "  - Rename the flag → dropped: the flag went away\n"
        "  Assumed decisions to confirm:\n"
        "  - D1: Page at 50? Going with 50.\n"
        "  How to recover:\n"
        "  - deploy/: fix forward\n"
        "  Agents' nits to file:\n"
        "  - [nit] Rename x (naming, S, low; a.py)\n"
        "\n"
        "008-plain — Plain\n"
        "  Impact: none proposed"
    )


# ---------------------------------------------------------------- the person's impact (275)


def _given(root: Path, capsys, tree: Path, *impacts: str) -> dict:
    """A train of one begun by the person's yes, with the impacts they gave, then its `land`."""
    asked_about(factory, root, [tree.name])
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
                     impacts=list(impacts))  # fmt: skip
    assert (code, out["state"]) == (0, "begun"), out
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    return out


def _landed_impact(tree: Path) -> str:
    rel = f".sdlc/work/{tree.name}/intent.md"
    return factory.run_records.frontmatter(_git(tree, "show", f"HEAD:{rel}")).get("impact")


@needs_uv
def test_a_batch_landed_with_a_changed_impact_stamps_it(tmp_path, capsys) -> None:
    """275 R4: the person's impact, stored on the change's train entry, is the one its commit's
    `intent.md` reads; the approver's `decision.md` is left as it was."""
    root = _repo(tmp_path)
    tree = _ready(root, "stamped", "stamped's one", impact="breaking")
    _given(root, capsys, tree, "001=minor")
    assert _landed_impact(tree) == "minor"
    assert factory.landing.read_impact(_folder(tree)) == "breaking", "the approver's record stands"


@needs_uv
def test_a_batch_landed_without_a_change_keeps_the_approvers(tmp_path, capsys) -> None:
    """275 R4, R5: with no impact given, or one equal to the approver's, the commit reads the
    approver's, and its trailer is today's, byte for byte."""
    root = _repo(tmp_path)
    for slug, given in (("kept", ()), ("same", ("002=breaking",))):
        tree = _ready(root, slug, f"{slug}'s one", impact="breaking")
        asked_about(factory, root, [tree.name])
        code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
                         impacts=list(given))  # fmt: skip
        assert code == 0, out
        num = tree.name.split("-")[0]
        code, out = _run(capsys, factory.landing.cmd_land, tree, num, "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert _landed_impact(tree) == "breaking"
        last = _git(tree, "log", "-1", "--format=%B").splitlines()[-1]
        assert last == "Sdlc-Landed: by=person signals=unknown", last
        factory.train.write_train(root, None)


@needs_uv
def test_a_changed_impact_is_recorded_on_sdlc_landed(tmp_path, capsys) -> None:
    """275 R5: the commit says whose impact it is, `impact=` and `proposed=` after `by=` and
    before any `unreviewed=`."""
    root = _repo(tmp_path)
    tree = _ready(root, "recorded", "recorded's one", impact="breaking")
    _given(root, capsys, tree, "1=minor")
    body = _git(tree, "log", "-1", "--format=%B")
    last = "Sdlc-Landed: by=person impact=minor proposed=breaking signals=unknown"
    assert body.splitlines()[-1] == last, body
    message = factory.landing.land_message(
        tree, _folder(tree), "person", False, (), ["README.md"], persons="patch", proposed=None
    )
    assert message.splitlines()[-1] == (
        "Sdlc-Landed: by=person impact=patch proposed=unset unreviewed=1 signals=unknown"
    )


@needs_uv
def test_a_persons_impact_lands_a_change_with_none_proposed(tmp_path, capsys) -> None:
    """275 R6: an approver who proposed no impact no longer stops the landing when the person
    gave one; the batch still carries the signal, so it is never clear."""
    root = _repo(tmp_path)
    tree = _ready(root, "unproposed", "unproposed's one")
    decision = _folder(tree) / "decision.md"
    decision.write_text("DECISION: READY\n\nIt does what it says.\n", encoding="utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert "decision.md proposes no `- IMPACT:`" in batch["batch"][0]["signals"], batch
    assert batch["clear"] is False
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "no impact to set" in out["refusals"][0], "none given: refused as today"
    _given(root, capsys, tree, "001=patch")
    assert _landed_impact(tree) == "patch"
    body = _git(tree, "log", "-1", "--format=%B")
    last = "Sdlc-Landed: by=person impact=patch proposed=unset signals=unknown"
    assert body.splitlines()[-1] == last, body


@needs_uv
def test_an_impact_major_left_in_flight_lands_as_breaking(tmp_path, capsys) -> None:
    """546 R3: an approver's `- IMPACT: major`, and a person's `major` on a train begun before
    `breaking`, each read as it: the signal, the commit's `intent.md` and its trailer."""
    root = _repo(tmp_path)
    tree = _ready(root, "approved", "approved's one", impact="major")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    entry = batch["batch"][0]
    assert entry["impact"] == "breaking" and "impact: breaking" in entry["signals"], entry
    assert batch["clear"] is False
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _landed_impact(tree) == "breaking"
    tree = _ready(root, "given", "given's one", impact="patch")
    asked_about(factory, root, [tree.name])
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
                     impacts=["002=minor"])  # fmt: skip
    assert code == 0, out
    train = factory.read_train(root)
    train["changes"][tree.name]["impact"] = "major"
    factory.train.write_train(root, train)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "002", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _landed_impact(tree) == "breaking"
    body = _git(tree, "log", "-1", "--format=%B")
    last = "Sdlc-Landed: by=person impact=breaking proposed=patch signals=unknown"
    assert body.splitlines()[-1] == last, body


@needs_uv
def test_a_changed_impact_never_clears_a_batch(tmp_path, capsys) -> None:
    """275 R7: the signals read only the approver's `decision.md`: an approver's `breaking` stays
    `impact: breaking`, the batch not clear and `land --by auto` refused, whatever the person gave;
    and no self-approving `--begin` carries an impact."""
    root = _repo(tmp_path)
    tree = _ready(root, "breaking", "breaking's one", impact="breaking")
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="auto",
                     impacts=["001=minor"])  # fmt: skip
    assert code == 1 and "--by person" in out["refusals"][0], out
    asked_about(factory, root, [tree.name])
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
                     impacts=["001=minor"])  # fmt: skip
    assert code == 0, out
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    entry = batch["batch"][0]
    assert "impact: breaking" in entry["signals"] and "impact" in entry["signal_kinds"], entry
    assert (entry["impact"], batch["clear"]) == ("breaking", False)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "the gate is the person's" in out["refusals"][0], out
    assert "impact: breaking" in out["refusals"][0]


def test_the_land_skill_passes_a_changed_impact_by_value() -> None:
    """275 R8: the skill passes each impact the person gave as `--impact <NNN>=<part>`, one of the
    four values, never their words; its quote of the details ends as the script's details do
    (499 R8), and its quote of the short form ends with the script's dialog answers."""
    text = LAND_SKILL.read_text(encoding="utf-8")
    flat = " ".join(text.split())
    assert "--impact <NNN>=<part>" in flat
    assert all(f"`{part}`" in flat for part in factory.IMPACTS), "names the four values"
    long = factory.landing.land_question([_entry("001-a")], "main")
    details = long.rsplit(" (", 1)[0]
    quoted = [ln for ln in text.splitlines() if ln.startswith("> `Land <n> changes")]
    assert len(quoted) == 1 and quoted[0].endswith(f"{details[-30:]}`"), quoted
    batch = [_entry("001-a", signals=[])]
    short = factory.ask_fields(long, *factory.landing.land_short(batch, "main"))
    ask = short["question"].splitlines()[-1]
    assert f"> `{ask}`" in text.splitlines(), ask
    assert "yes, with a change" in ask
    description = " ".join(text.split("description:", 1)[1].split("\n", 1)[0].split())
    assert "or the one the person gives" in description, description


def test_no_doc_names_yes_with_a_fix() -> None:
    """275 R9: the answer is `yes, with a change` everywhere the factory or the README speaks;
    only the change folders, whose history keeps the old words, still say the old one."""
    factory_files = (ROOT / "plugins" / "factory").rglob("*")
    kept = (".md", ".py", ".toml")
    paths = [ROOT / "README.md", *(p for p in factory_files if p.is_file() and p.suffix in kept)]
    stale = [p.relative_to(ROOT).as_posix() for p in paths
             if "yes, with a fix" in p.read_text(encoding="utf-8")]  # fmt: skip
    assert stale == []


@needs_uv
def test_a_risky_change_is_never_landed_by_auto_whatever_the_skill_says(tmp_path, capsys) -> None:
    """The gate's rule is the script's: `land --by auto` on a change with a risk signal (here the
    approver escalated) is refused before anything is written, and the person's yes lands it."""
    root = _repo(tmp_path)
    tree = _ready(root, "risky", "risky's one")
    folder = tree / ".sdlc" / "work" / tree.name
    (folder / "decision.md").write_text(
        "DECISION: ESCALATE\n\nA call for the person.\n\n- IMPACT: minor — a test change\n",
        encoding="utf-8",
    )
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "the approver escalated" in out["refusals"][0]
    assert _git(tree, "log", "-1", "--format=%s") == "init", "nothing committed"
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert "Sdlc-Landed: by=person" in _git(tree, "log", "-1", "--format=%B")


@needs_uv
def test_land_close_reads_a_modified_first_path_in_the_folder_as_the_folders(
    tmp_path, capsys
) -> None:
    """2026-11-17-31: the landing's record is a tracked file of the change's folder modified after
    its commit (` M`, the status's first line, whose leading space a stripped read loses): it is
    the folder's, so close amends it in and closes, never refusing it as a stray."""
    root = _repo(tmp_path)
    tree = _ready(root, "costed", "costed's one")
    costs = tree / ".sdlc" / "work" / tree.name / "runs" / "costs.jsonl"
    costs.parent.mkdir(parents=True, exist_ok=True)
    costs.write_text('{"role": "builder"}\n', encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    with costs.open("a", encoding="utf-8") as f:
        f.write('{"role": "reviewer"}\n')
    assert _git(tree, "status", "--porcelain").startswith("M "), "stripped, as the bug read it"
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and "merge" in out["done"], out
    assert '"reviewer"' in _git(root, "show", f"main~1:.sdlc/work/{tree.name}/runs/costs.jsonl")


@needs_uv
def test_a_close_refused_for_an_unreachable_github_stops_the_landing(tmp_path, capsys, gh) -> None:
    """666 R6: with target `github` on the base branch and no remote on github.com, the landing's
    close refuses before its merge and is recorded as a stop, close's refusal its words."""
    root = _repo(tmp_path)
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "config.toml").write_text(
        '[archive]\ntarget = "github"\n[git]\npush = []\n', encoding="utf-8"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "archived to GitHub")
    _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
    tree = _ready(root, "unarchived", "unarchived's one")
    folder = _folder(tree)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    _git(root, "remote", "set-url", "origin", "https://gitlab.com/o/r.git")
    main = _git(root, "rev-parse", "main")
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    (said,) = [r for r in out["refusals"] if r.startswith("archive:")]
    assert code == 1 and "no remote on github.com" in said and out["done"] == [], out
    stop = _land_step(folder)
    assert stop["step"] == "stop" and said in stop["problems"], stop
    assert _git(root, "rev-parse", "main") == main and folder.is_dir() and tree.is_dir()


@needs_uv
def test_a_hand_shipped_change_is_not_committed_again(tmp_path, capsys) -> None:
    """109 R9: a change whose commit a person made, `stage: shipped` in it, with no
    `Sdlc-Landed:` line: its uncommitted folder is refused, never amended into a commit that isn't
    the landing's, and no landing commit is made over it."""
    root = _repo(tmp_path)
    tree = _ready(root, "handmade", "handmade's one")
    folder = tree / ".sdlc" / "work" / tree.name
    intent = folder / "intent.md"
    intent.write_text(
        intent.read_text(encoding="utf-8").replace("stage: test", "stage: shipped"),
        encoding="utf-8",
    )
    rel = folder.relative_to(tree).as_posix()
    _git(tree, "add", "README.md", ".sdlc/last-id", f"{rel}/intent.md")
    _git(tree, "commit", "-q", "-m", "by hand")
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "isn't the landing's commit" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == head, "nothing committed or amended"
    assert _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines() == [
        ".sdlc/last-id",
        f"{rel}/intent.md",
        "README.md",
    ], "nothing amended"


@needs_uv
def test_a_failed_landing_commit_carries_git_s_error(tmp_path, capsys) -> None:
    """109 R7: a commit git refuses is reported with git's own words, never only its exit."""
    root = _repo(tmp_path)
    tree = _ready(root, "hooked", "hooked's one")
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "the commit failed" in out["refusals"][0], out
    assert "hook says no" in out["refusals"][0], out


@needs_uv
def test_a_landing_whose_commit_failed_commits_on_rerun(tmp_path, capsys) -> None:
    """109 R8: a landing that failed after `sdlc.py ship` and before its commit makes the commit
    when it runs again with the same `--by`: one commit, the message the first run would have
    written, its retired nit included, and nothing left uncommitted."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a register")
    tree = _ready(root, "retried", "retried's one")
    intent = _folder(tree) / "intent.md"
    intent.write_text(
        intent.read_text(encoding="utf-8") + "\nNits taken in: 2026-11-17-11.\n", encoding="utf-8"
    )
    before = _git(tree, "rev-parse", "HEAD")
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == before
    assert "stage: shipped" in intent.read_text(encoding="utf-8"), "ship ran before the commit"
    _hook(root, None)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"], out["retired_nits"]) == (0, "committed", ["2026-11-17-11"]), out
    assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"
    message = _git(tree, "log", "-1", "--format=%B")
    assert message.splitlines()[-1] == "Sdlc-Landed: by=person signals=unknown", message
    assert f"Retired nits:\n- 2026-11-17-11: taken in by {tree.name}" in message, message
    assert _git(tree, "status", "--porcelain") == "", "nothing left uncommitted"
    shipped = _git(tree, "show", f"HEAD:{intent.relative_to(tree).as_posix()}")
    assert "stage: shipped" in shipped
    assert _git(tree, "show", "HEAD:.sdlc/work/inbox.md") == REGISTER.rstrip("\n"), "134 R1"
    held = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/entries.md")
    assert f"Retire 2026-11-17-11: taken in by {tree.name}" in held


@needs_uv
def test_a_rerun_after_a_failed_commit_keeps_the_persons_impact(tmp_path, capsys) -> None:
    """275 R4, R5: the rerun after a failed commit (`_commit_failed()`) writes the trailer the
    first run would have, `impact=` and `proposed=` included, on the impact the first run set."""
    root = _repo(tmp_path)
    tree = _ready(root, "retried", "retried's one", impact="breaking")
    asked_about(factory, root, [tree.name])
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
                     impacts=["001=minor"])  # fmt: skip
    assert code == 0, out
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    _hook(root, None)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    message = _git(tree, "log", "-1", "--format=%B")
    last = "Sdlc-Landed: by=person impact=minor proposed=breaking signals=unknown"
    assert message.splitlines()[-1] == last, message
    assert _landed_impact(tree) == "minor"


# ---------------------------------------------------------------- the agents' nits (129)
TERSE_FILED = {
    "title": "terse wording.", "text": "README.md:1: terse wording. Say what it is",
    "theme": "docs", "paths": ["README.md"], "cost": "S", "value": "med",
    "pass": "correctness", "role": "code", "round": 1,
    "shown": "[nit] terse wording. (docs, S, med; README.md)",
}  # fmt: skip


@needs_uv
def test_land_check_shows_the_nits_it_would_file(tmp_path, capsys) -> None:
    """129 R8: each change carries the nits `carry` records to file, from the same reading, and the
    question says they are filed as shown."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    _nit(folder, "code", TERSE, "the names are long {style M med}")
    _nit(folder, "test", "README.md:3: a third line {tests L med}")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert entry["nits"] == [TERSE_FILED]
    assert "nits to file: 1" in entry["signals"]
    assert "its agents' nits filed as shown" in batch["details"]
    rounds = factory._rounds_at_depth(tree, folder, factory.load_config(tree)[0])[0]
    carried = [i["file"] for i in factory.agent_findings(rounds) if i["file"]]
    assert [{k: v for k, v in n.items() if k != "shown"} for n in entry["nits"]] == carried


def test_land_question_names_the_nits() -> None:
    """129 R8: the clause is there when some change in the batch files a nit, and only then."""
    plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main")
    assert "nits" not in plain
    one = factory.landing.land_question(
        [_entry("001-a"), _entry("002-b", nits=[TERSE_FILED])], "main"
    )
    assert one == plain.replace(
        "each shipped with its approver's impact as shown, or the one you give, ",
        "each shipped with its approver's impact as shown, or the one you give, its agents' nits "
        "filed as shown, ",
    )
    notes = factory.landing.land_question(
        [_entry("001-a", nits=[TERSE_FILED], undone=[{"line": 1, "text": "t", "seed": "t"}],
                recover=["a/: b"])], "main",
    )  # fmt: skip
    assert (
        "its undone notes carried or dropped as shown, its agents' nits filed as shown, " in notes
    )
    assert notes.index("nits filed") < notes.index("with how to recover shown")


@needs_uv
def test_nits_to_file_keep_the_gate_the_persons(tmp_path, capsys) -> None:
    """129 R9: a nit to file is a signal, saying how many fell past the cap: the batch isn't clear,
    and `land --by auto` refuses it before writing anything."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    assert _run(capsys, factory.landing.cmd_land_check, root, [])[1]["clear"] is True
    _nit(folder, "code", *(f"README.md:{i}: wording {i} {{docs M med}}" for i in range(1, 8)))
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert batch["clear"] is False
    assert batch["batch"][0]["signals"] == ["nits to file: 5, 2 past the cap of 5"]
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "the gate is the person's: nits to file: 5" in out["refusals"][0]
    assert _git(tree, "log", "-1", "--format=%s") == "init", "nothing committed"
    assert not (tree / ".sdlc" / "work" / "inbox.md").exists(), "nothing filed"


@needs_uv
def test_a_landing_files_the_nits_sdlc_reads(tmp_path, capsys) -> None:
    """129 R10: the person's yes files each nit as a `[nit]` entry `sdlc.py` reads with no
    problem, its id from the one `next-entry` call the seeds and bugs take theirs from, in the
    change's own commit, and `land` reports the ids."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {PRE}\n- [ ] Page the list\n")
    (folder / "decision.md").write_text(
        "DECISION: READY\n\nFine.\n\n- IMPACT: minor — a test change\n" + BUG
    )
    _nit(folder, "code", TERSE)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    nits, problems = sdlc.nit_entries(_held(tree))
    assert problems == [] and len(nits) == 1
    [nit] = nits
    assert out["filed_nits"] == [nit["id"]]
    assert (nit["title"], nit["theme"], nit["paths"], nit["cost"], nit["value"]) == (
        "terse wording.", "docs", ["README.md"], "S", "med",
    )  # fmt: skip
    assert (nit["by"], nit["pass"]) == (tree.name, "correctness")
    assert nit["text"].startswith(
        f"Raised by the code review of {tree.name}, round 1: README.md:1: terse wording. Say what"
    )
    [bug] = sdlc.bug_entries(_held(tree))[0]
    seeds = [e["id"] for e in sdlc.inbox_entries(_held(tree)) if e["status"] == "idea"]
    assert len({nit["id"], bug["id"], *seeds}) == 3, "one next-entry call, three ids"
    names = _git(tree, "show", "--name-only", "--format=").splitlines()
    assert f".sdlc/work/{tree.name}/entries.md" in names and ".sdlc/work/inbox.md" not in names


@needs_uv
def test_a_landing_rerun_files_each_nit_once(tmp_path) -> None:
    """129 R11: a rerun of the yes's writes skips a nit the register already holds for this change,
    matched by its `Raised by:` and its text, never by its title alone."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    _nit(folder, "code", TERSE, "README.md:2: terse wording. Another one {docs M med}")
    pre, _ = factory.landing._preflight(folder, tree)
    filed, refused = factory.landing._dispose(tree, folder, pre)
    assert refused is None and len(filed) == 2
    register = folder / factory.landing.ENTRIES
    once = register.read_text(encoding="utf-8")
    assert once.count("] [nit] terse wording.") == 2, "one title, two nits: both filed"
    assert factory.landing._dispose(tree, folder, pre) == ([], None)
    assert register.read_text(encoding="utf-8") == once
    assert len(sdlc.nit_entries(_held(tree))[0]) == 2


def _undone_nit(folder: Path) -> None:
    """An unticked note in `notes.md` and the approver's `→ nit:` for it in `decision.md`."""
    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {NIT_NOTE}\n", encoding="utf-8")
    decision = folder / "decision.md"
    decision.write_text(decision.read_text(encoding="utf-8") + f"\n{NIT_LINE}\n", encoding="utf-8")


@needs_uv
def test_land_files_an_undone_nit_that_sdlc_nits_reads(tmp_path, capsys) -> None:
    """371 R4: the yes holds the approver's nit in `entries.md` as a `[nit]` with its `Theme:`,
    `Paths:`, `Cost:`, `Value:` and a bare `Raised by:`, ticks the note `→ nit: <id>`, and reports
    the id in `filed_nits`; core reads the held file, and the register it is filed into, with no
    problem."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    _undone_nit(folder)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    [entry_id] = out["filed_nits"]
    notes = (folder / "notes.md").read_text(encoding="utf-8")
    assert f"- [x] {NIT_NOTE} → nit: {entry_id}\n" in notes, notes
    text = (folder / factory.landing.ENTRIES).read_text(encoding="utf-8")
    held = sdlc.held_entries(text)
    assert held["problems"] == [] and entry_id in held["ids"], held
    assert held["chunks"][entry_id] == (
        f"## [{entry_id}] [nit] Say what the flag is\n\nLeft undone by {tree.name}, filed as a "
        f"nit when it landed: {NIT_NOTE}\nSee .sdlc/work/{tree.name}/notes.md in its commit.\n\n"
        f"Theme: docs\nPaths: README.md, docs/a.md\nCost: S\nValue: med\nRaised by: {tree.name}\n"
    )
    scratch = tmp_path / "scratch"
    (scratch / ".sdlc" / "work").mkdir(parents=True)
    (scratch / ".sdlc" / "work" / "inbox.md").write_text(
        "# Inbox\n\n" + held["chunks"][entry_id], encoding="utf-8"
    )
    nits, problems = sdlc.nit_entries(scratch)
    assert problems == [], problems
    [nit] = nits
    assert (nit["id"], nit["paths"], nit["cost"], nit["value"], nit["by"], nit["pass"]) == (
        entry_id, ["README.md", "docs/a.md"], "S", "med", tree.name, None,
    )  # fmt: skip


@needs_uv
def test_a_landing_rerun_files_an_undone_nit_once(tmp_path, monkeypatch) -> None:
    """371 R5: a rerun of the yes's writes, the note already ticked, files no second entry and
    asks `next-entry` for no id."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    _undone_nit(folder)
    pre, _ = factory.landing._preflight(folder, tree)
    filed, refused = factory.landing._dispose(tree, folder, pre)
    assert refused is None and len(filed) == 1
    once = (folder / factory.landing.ENTRIES).read_text(encoding="utf-8")
    asked = []
    real = factory._sdlc
    monkeypatch.setattr(factory, "_sdlc", lambda args, *a, **k: asked.append(args) or real(
        args, *a, **k))  # fmt: skip
    pre, _ = factory.landing._preflight(folder, tree)
    assert factory.landing._dispose(tree, folder, pre) == ([], None)
    assert (folder / factory.landing.ENTRIES).read_text(encoding="utf-8") == once
    assert not [a for a in asked if a[0] == "next-entry"], asked


@needs_uv
def test_an_undone_nit_is_not_counted_against_the_cap(tmp_path, capsys) -> None:
    """371 R6: with `NIT_CAP` agents' nits to file and one undone `→ nit:`, every one is filed;
    the `nits` signal counts the agents' alone, and the undone nit is in the `undone` signal."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    _undone_nit(folder)
    cap = factory.NIT_CAP
    _nit(folder, "code", *(f"README.md:{i}: wording {i} {{docs M med}}" for i in range(1, cap + 1)))
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    signals = batch["batch"][0]["signals"]
    assert f"nits to file: {cap}" in signals and "undone notes to dispose of: 1" in signals, signals
    pre, _ = factory.landing._preflight(folder, tree)
    filed, refused = factory.landing._dispose(tree, folder, pre)
    assert refused is None and len(filed) == cap + 1, filed


@needs_uv
def test_a_rebased_change_runs_its_checks_again_before_its_review(tmp_path, capsys) -> None:
    """103 R11: after a rebase, a change with acceptance checks runs them again on its commit as
    rebased, after a green gate and before any review; a red check is a stop."""
    root = _repo(tmp_path)
    _config(root, '[commands]\ncheck = "true"\n')
    tree = _ready(root, "checked", "checked's one")
    folder = _folder(tree)
    # No behaviour reply in its last round, so the landing's own review runs (651 R1).
    (folder / "reviews" / "round-1" / "behaviour.md").unlink()
    (folder / "checks.md").write_text(
        CHECKS.replace("```sh\ntrue", "```sh\ntest ! -f broken.txt"), encoding="utf-8"
    )
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    (root / "elsewhere.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", "elsewhere.txt")
    _git(root, "commit", "-q", "-m", "main moves on")

    assert _stack(root, tree, capsys, "person")["state"] == "stacked"
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "gate", out
    assert _run(capsys, factory.cmd_gate, tree, "001", True)[0] == 0
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "accept" and out["missing"] == ["behaviour"], out
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "review", out

    (tree / "broken.txt").write_text("", encoding="utf-8")
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 1
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "stop", out
    # 529 R11: a real failure keeps its sentence word for word, beside a timeout's own.
    assert out["problems"] == [
        "its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it "
        "by hand"
    ], out


@needs_uv
def test_a_batch_with_checks_a_note_and_an_irreversible_path_lands_through_factory_alone(
    tmp_path, capsys
) -> None:
    """103 R13: a batch with acceptance checks, an undone note and an irreversible path (two
    changes: one with the checks and the note, one with the path) lands behind the person's one
    yes through `factory.py` alone: every change closed on main, the carried seed in the
    register, `How to recover:` in the commit."""
    root = _repo(tmp_path)
    _config(root, '[review]\nirreversible = ["deploy/"]\n')
    checked = _ready(root, "checked", "one")
    deployed = _ready(root, "deployed", "one")
    for tree in (checked, deployed):
        (tree / "README.md").write_text("one\ntwo\nthree\n", encoding="utf-8")
        (tree / f"{tree.name}.txt").write_text("built\n", encoding="utf-8")
    (_folder(checked) / "checks.md").write_text(
        CHECKS.replace("```sh\ntrue", f"```sh\ntest -f {checked.name}.txt"), encoding="utf-8"
    )
    (_folder(checked) / "notes.md").write_text("# Notes\n\n- [ ] Page the list\n", encoding="utf-8")
    (deployed / "deploy").mkdir()
    (deployed / "deploy" / "run.sh").write_text("echo hi\n", encoding="utf-8")
    with (_folder(deployed) / "decision.md").open("a", encoding="utf-8") as f:
        f.write("- RECOVER: deploy/: fix forward: a release without deploy/run.sh\n")
    for tree in (checked, deployed):
        _resnap(tree)

    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert [c["change"] for c in batch["batch"]] == [checked.name, deployed.name]
    assert batch["excluded"] == [] and batch["clear"] is False
    assert [c["build"] for c in batch["batch"]] == [False] * 2, "185 R10: no build on the base"
    question = batch["details"]
    for clause in ("its acceptance checks run as shown", "undone notes carried or dropped",
                   "with how to recover shown"):  # fmt: skip
        assert clause in question, question

    # The person's yes; then the train, as the skill's Step 3 runs it: the checks first, each
    # change committed, stacked (each numbered locally conflicts on `.sdlc/last-id` alone, which
    # settles itself), reviewed as stacked, and closed in order.
    readings = drive_train(factory, root, capsys, [checked, deployed], "person", strict=True)
    assert (readings[0]["next"], readings[0]["why"]) == ("marshal", "plan"), readings[0]  # 596
    assert readings[1]["next"] == "commit" and readings[1]["before"] == ["accept"], readings[1]

    log = _git(root, "log", "--format=%s", "--first-parent", "main").splitlines()
    for tree in (checked, deployed):
        assert f"Close {tree.name}" in log
    entries = sdlc.inbox_entries(root)
    assert [(e["status"], e["title"]) for e in entries] == [("idea", "Page the list")]
    bodies = _git(root, "log", "--format=%B", "main")
    assert "How to recover:\n- deploy/: fix forward: a release without deploy/run.sh" in bodies
    assert f"Carried forward:\n- Page the list → {entries[0]['id']}" in bodies
    assert bodies.count("Sdlc-Landed: by=person") == 2


# ---------------------------------------------------------------- what changed since shown (510)


def _shown_files(root: Path) -> tuple[Path, Path]:
    """The landing's record of what it last showed, and the text file its preview names (510)."""
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    return common / factory.landing.LAND_SHOWN, common / factory.landing.LAND_SHOWN_TEXT


def _signalled(root: Path, slug: str) -> Path:
    """A ready change whose `impact: breaking` is a signal, so its batch is never clear."""
    return _ready(root, slug, f"{slug}'s one", impact="breaking")


def _note(tree: Path, *notes: str) -> None:
    """Add `- SHOWN:` notes to the change's `decision.md`: lines its `shown` gains."""
    decision = _folder(tree) / "decision.md"
    said = "".join(f"- SHOWN: {n}\n" for n in notes)
    decision.write_text(decision.read_text(encoding="utf-8") + said, encoding="utf-8")


def _asked(capsys, root: Path, idents: list[str] | None = None) -> tuple[int, dict]:
    return _run(capsys, factory.landing.cmd_land_check, root, idents or [], asking=True)


@needs_uv
def test_land_check_without_asking_writes_nothing(tmp_path, capsys) -> None:
    """510 R1: a plain `land-check` is a reading: it creates neither file, and leaves both as they
    were when a question wrote them."""
    root = _repo(tmp_path)
    _signalled(root, "plain")
    record, text = _shown_files(root)
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert (code, out["clear"]) == (0, False), out
    assert not record.exists() and not text.exists()
    record.write_text('{"asked": "2026-12-20T10:00:00Z", "batch": [], "changes": {}}',
                      encoding="utf-8")  # fmt: skip
    text.write_text("the terms once shown\n", encoding="utf-8")
    before = (record.read_bytes(), text.read_bytes())
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0, out
    assert (record.read_bytes(), text.read_bytes()) == before


@needs_uv
def test_the_terms_are_the_same_with_a_record(tmp_path, capsys) -> None:
    """510 R5: the difference is a way to read the terms, never the terms: `shown`, `question`,
    `details` and `typed` are the same with a record whose entry differs as with none."""
    root = _repo(tmp_path)
    tree = _signalled(root, "terms")
    keys = ("shown", "question", "details", "typed")
    code, plain = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and plain["changed"] is None, plain
    record, _ = _shown_files(root)
    entry = {"asked": "2026-12-20T10:00:00Z", "lines": [tree.name, "  Impact: none proposed"]}
    record.write_text(json.dumps({"asked": entry["asked"], "batch": [tree.name],
                                  "changes": {tree.name: entry}}), encoding="utf-8")  # fmt: skip
    code, again = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and again["changed"], again
    assert {k: again[k] for k in keys} == {k: plain[k] for k in keys}
    assert again["shown"] == factory.landing.land_shown(again["batch"])


@needs_uv
def test_a_broken_shown_record_is_a_warning_never_a_refusal(tmp_path, capsys, monkeypatch) -> None:
    """510 R8: a record that won't read counts as none, and a write that fails leaves the output
    whole, its preview naming no file: each a warning, never a refusal."""
    root = _repo(tmp_path)
    tree = _signalled(root, "broken")
    _note(tree, *(f"note {i}" for i in range(45)))
    record, text = _shown_files(root)
    record.write_text("{not json", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and out["changed"] is None, out
    assert any(factory.landing.LAND_SHOWN in w for w in out["warnings"]), out["warnings"]
    # A bad top level, and a record that parses with the right keys but an entry for the change
    # in the batch that holds no `lines`, or isn't an entry at all: none and a warning, never a
    # `KeyError` or an `AttributeError` (round 1).
    top = {"asked": "2026-12-20T10:00:00Z", "batch": [tree.name]}
    wrongs = [
        '{"asked": 1, "batch": "x", "changes": []}',
        "[]",
        json.dumps({**top, "changes": {tree.name: {"asked": "2026-12-20T10:00:00Z"}}}),
        json.dumps({**top, "changes": {tree.name: ["  Impact: none proposed"]}}),
    ]
    for wrong in wrongs:
        record.write_text(wrong, encoding="utf-8")
        found, said = factory.landing.read_shown(root)
        assert found is None and said and factory.landing.LAND_SHOWN in said, (wrong, found)
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0 and out["changed"] is None, out
        assert any(factory.landing.LAND_SHOWN in w for w in out["warnings"]), out["warnings"]
    record.unlink()

    def refused(path: Path, said: str) -> None:
        raise PermissionError(f"read-only: {path}")

    monkeypatch.setattr(factory, "_write_atomic", refused)
    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)
    code, out = _asked(capsys, root)
    assert code == 0 and out["shown"] and out["question"], out
    assert out["preview"].endswith(", shown above"), out["preview"].splitlines()[-1]
    assert any("read-only" in w for w in out["warnings"]), out["warnings"]
    assert not record.exists() and not text.exists()


@needs_uv
@pytest.mark.usefixtures("as_the_person")
def test_asking_records_only_a_question_asked(tmp_path, capsys) -> None:
    """510 R2: `--asking` writes the record and the text file only for a question it asks: never
    for an empty batch, nor a clear one, which approves itself."""
    root = _repo(tmp_path)
    record, text = _shown_files(root)
    code, out = _asked(capsys, root)
    assert (code, out["batch"], out["preview"]) == (0, [], None), out
    assert not record.exists() and not text.exists(), "an empty batch asks nothing"
    clear = _ready(root, "clear", "clear's one")
    code, out = _asked(capsys, root)
    assert (code, out["clear"]) == (0, True), out
    assert not record.exists() and not text.exists(), "a clear batch asks nothing"
    asked = _signalled(root, "asked")
    code, out = _asked(capsys, root, [asked.name[:3]])
    assert (code, out["clear"]) == (0, False), out
    assert record.is_file() and text.is_file()
    assert json.loads(record.read_text(encoding="utf-8"))["batch"] == [asked.name]
    assert clear.name not in json.loads(record.read_text(encoding="utf-8"))["changes"]


@needs_uv
@pytest.mark.usefixtures("as_the_person")
def test_the_shown_record_keeps_each_change_until_it_is_gone(tmp_path, capsys) -> None:
    """510 R3: keyed by change, the time each was asked and its block's lines as shown; a change
    left out of the next question keeps its entry, and one whose folder is gone loses it."""
    root = _repo(tmp_path)
    one, two = _signalled(root, "one"), _signalled(root, "two")
    record, _ = _shown_files(root)
    code, out = _asked(capsys, root)
    assert code == 0 and [c["change"] for c in out["batch"]] == [one.name, two.name], out
    first = json.loads(record.read_text(encoding="utf-8"))
    assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", first["asked"]), first
    assert first["batch"] == [one.name, two.name]
    assert ["\n".join(first["changes"][n]["lines"]) for n in first["batch"]] == (
        factory.landing.land_blocks(out["batch"])
    )
    code, out = _asked(capsys, root, [one.name[:3]])
    assert code == 0, out
    kept = json.loads(record.read_text(encoding="utf-8"))
    assert kept["batch"] == [one.name]
    assert kept["changes"][two.name] == first["changes"][two.name], "left out, still kept"
    assert kept["changes"][one.name]["lines"] == out["shown"].splitlines()
    _git(root, "worktree", "unlock", str(two))
    _git(root, "worktree", "remove", "--force", str(two))
    code, out = _asked(capsys, root, [one.name[:3]])
    assert code == 0, out
    assert set(json.loads(record.read_text(encoding="utf-8"))["changes"]) == {one.name}


@needs_uv
@pytest.mark.usefixtures("as_the_person")
def test_the_shown_record_keeps_each_changes_signal_kinds(tmp_path, capsys) -> None:
    """817 R1: `--asking` records each asked change's distinct signal kinds as `kinds`, in
    `SIGNAL_KINDS` order, and `[]` for a change with none."""
    root = _repo(tmp_path)
    found, folder = _found(root, "found", "found's one")
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    _resnap(found)
    plain = _ready(root, "plain", "plain's one")
    code, out = _asked(capsys, root)
    assert code == 0 and [c["change"] for c in out["batch"]] == [found.name, plain.name], out
    assert out["batch"][0]["signal_kinds"] == ["finding", "finding", "checks"], out["batch"][0]
    changes = json.loads(_shown_files(root)[0].read_text(encoding="utf-8"))["changes"]
    assert changes[found.name]["kinds"] == ["finding", "checks"]
    assert changes[plain.name]["kinds"] == []


@needs_uv
def test_a_shown_entry_without_good_kinds_reads_as_before(tmp_path, capsys) -> None:
    """817 R1: an entry with no `kinds`, or one whose `kinds` isn't a list of text, still reads,
    and `changed` is the same as with no `kinds` key at all."""
    root = _repo(tmp_path)
    one, two = _signalled(root, "one"), _signalled(root, "two")
    record, _ = _shown_files(root)
    entry = {"asked": "2026-12-20T10:00:00Z", "lines": ["  Impact: none proposed"]}

    def changed(extra: dict) -> str | None:
        changes = {one.name: entry, two.name: {**entry, **extra}}
        record.write_text(json.dumps({"asked": entry["asked"], "batch": [one.name, two.name],
                                      "changes": changes}), encoding="utf-8")  # fmt: skip
        assert factory.landing.read_shown(root)[0] is not None, extra
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0, out
        return out["changed"]

    bare = changed({})
    assert bare
    assert changed({"kinds": 3}) == bare
    assert changed({"kinds": ["impact", 4]}) == bare


@needs_uv
@pytest.mark.usefixtures("as_the_person")
def test_land_check_names_a_line_gained_between_two_questions(tmp_path, capsys) -> None:
    """510 R4: asked twice, with a note the approver shows added between, the second names that
    note under its part's head and nothing else."""
    root = _repo(tmp_path)
    tree = _signalled(root, "gained")
    record, _ = _shown_files(root)
    code, out = _asked(capsys, root)
    assert code == 0 and out["changed"] is None, out
    asked = json.loads(record.read_text(encoding="utf-8"))["changes"][tree.name]["asked"]
    _note(tree, "the copy on the drafts page reads flat")
    code, out = _asked(capsys, root)
    assert code == 0, out
    assert out["changed"] == "\n".join([
        factory.landing.SHOWN_CHANGED,
        f"- {tree.name} (shown {asked}): 1 added, 0 gone",
        "  + Approver's notes: the copy on the drafts page reads flat",
    ]), out["changed"]  # fmt: skip
    code, out = _asked(capsys, root)
    assert out["changed"].splitlines()[1].endswith("): unchanged"), out["changed"]


@needs_uv
@pytest.mark.usefixtures("as_the_person")
def test_a_marked_record_still_says_what_changed(tmp_path, capsys) -> None:
    """843 R8: a record a person's train began on, marked `train_began`, still reads through
    `read_shown()`, so the next question still leads with what changed since the last one."""
    root = _repo(tmp_path)
    tree = _signalled(root, "marked")
    record, _ = _shown_files(root)
    code, out = _asked(capsys, root)
    assert code == 0 and out["changed"] is None, out
    asked = json.loads(record.read_text(encoding="utf-8"))["changes"][tree.name]["asked"]
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person")
    assert (code, out.get("state")) == (0, "begun"), out
    began = factory.read_train(root)["began"]
    assert json.loads(record.read_text(encoding="utf-8"))["train_began"] == began
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0, out
    found = factory.landing.read_shown(root)[0]
    assert found is not None and factory.train.shown_used(found), found
    _note(tree, "the copy on the drafts page reads flat")
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and out["changed"], out
    said = out["changed"].splitlines()
    assert said[1].startswith(f"- {tree.name} (shown {asked}): "), said
    assert "  + Approver's notes: the copy on the drafts page reads flat" in said, said


@needs_uv
@pytest.mark.usefixtures("as_the_person")
def test_asking_again_writes_an_unused_record(tmp_path, capsys) -> None:
    """843 R8: `land-check --asking` over a used record writes a new one with no `train_began`,
    which a person's begin then takes."""
    root = _repo(tmp_path)
    tree = _signalled(root, "again")
    record, _ = _shown_files(root)
    _asked(capsys, root)
    asked = json.loads(record.read_text(encoding="utf-8"))["asked"]
    assert factory.train.mark_shown(root, asked, "2027-01-02T09:00:00Z") is None
    assert factory.train.shown_used(factory.landing.read_shown(root)[0])
    code, out = _asked(capsys, root)
    assert code == 0, out
    fresh = json.loads(record.read_text(encoding="utf-8"))
    assert "train_began" not in fresh and not factory.train.shown_used(fresh), fresh
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person")
    assert (code, out.get("state")) == (0, "begun"), out


@needs_uv
@pytest.mark.usefixtures("as_the_person")
def test_changed_names_who_joined_and_who_left(tmp_path, capsys) -> None:
    """510 R4: over a batch that changed, a change never shown is new, one shown before but not in
    the last question is new to the batch, and one in the last but not this one left it."""
    root = _repo(tmp_path)
    a, b, c = (_signalled(root, slug) for slug in ("aa", "bb", "cc"))
    record, _ = _shown_files(root)
    _asked(capsys, root, [a.name[:3], b.name[:3]])
    shown = json.loads(record.read_text(encoding="utf-8"))["changes"]
    code, out = _asked(capsys, root, [a.name[:3], c.name[:3]])
    assert code == 0, out
    assert out["changed"] == "\n".join([
        factory.landing.SHOWN_CHANGED,
        f"- {a.name} (shown {shown[a.name]['asked']}): unchanged",
        f"- {c.name}: new to the batch, shown for the first time",
        f"- {b.name}: left the batch",
    ]), out["changed"]  # fmt: skip
    code, out = _asked(capsys, root, [b.name[:3], c.name[:3]])
    lines = out["changed"].splitlines()
    assert lines[1] == f"- {b.name} (shown {shown[b.name]['asked']}): new to the batch, unchanged"
    assert lines[2].startswith(f"- {c.name} (shown ") and lines[2].endswith("): unchanged")
    assert lines[3:] == [f"- {a.name}: left the batch"], lines


@needs_uv
@pytest.mark.usefixtures("as_the_person")
def test_the_preview_leads_with_what_changed_and_names_its_file(tmp_path, capsys) -> None:
    """510 R6: the preview is `shown` on a first showing, else what changed then `shown`, cut by
    `_preview_cut()` naming the file that holds it uncut; a plain reading names no file."""
    root = _repo(tmp_path)
    tree = _signalled(root, "long")
    _note(tree, *(f"note {i}" for i in range(45)))
    _, text = _shown_files(root)
    where = f".git/{factory.landing.LAND_SHOWN_TEXT}"
    code, out = _asked(capsys, root)
    assert code == 0 and out["changed"] is None, out
    assert out["preview"] == factory._preview_cut(out["shown"], where), out["preview"]
    assert text.read_text(encoding="utf-8") == out["shown"]
    _note(tree, "one more")
    code, out = _asked(capsys, root)
    assert code == 0 and out["changed"], out
    whole = f"{out['changed']}\n\n{out['shown']}"
    assert text.read_text(encoding="utf-8") == whole
    lines = out["preview"].splitlines()
    assert len(lines) == factory.PREVIEW_LINES + 1, lines
    assert lines[-1].endswith(f" more lines in {where}"), lines[-1]
    assert out["preview"] == factory._preview_cut(whole, where)
    assert lines[0] == factory.landing.SHOWN_CHANGED
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert out["preview"].endswith(", shown above"), out["preview"].splitlines()[-1]
    assert out["preview"].startswith(factory.landing.SHOWN_CHANGED)


@pytest.mark.portable
def test_an_item_carries_its_parts_head() -> None:
    """510 R4: an item is a `  - ` line with its continuation, under its part's head; a single
    line is an item of its own, never another item's continuation, and heads the items under it."""
    lines = [
        "001-a — a title",
        "  Impact: breaking (its approver's)",
        "  Person's steps:",
        "  - upload the build",
        "  to the store",
        "  Skills' cases (at most $5): one, two",
        "  - failed: one (grader)",
        "  Host's probe: refused",
    ]
    assert factory.landing.block_items(lines) == [
        (None, "001-a — a title"),
        (None, "Impact: breaking (its approver's)"),
        ("Person's steps", "upload the build to the store"),
        (None, "Skills' cases (at most $5): one, two"),
        ("Skills' cases", "failed: one (grader)"),
        (None, "Host's probe: refused"),
    ]


@needs_uv
def test_asking_is_refused_to_an_agent_and_to_autopilot(tmp_path, capsys, monkeypatch) -> None:
    """510 R7: only a question a person is asked is recorded: `--asking` refuses, writing nothing,
    in an agent's session and under autopilot; the plain reading is theirs still."""
    root = _repo(tmp_path)
    _signalled(root, "refused")
    record, text = _shown_files(root)
    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    code, out = _asked(capsys, root)
    assert code == 1 and factory.AGENT_SESSION_ENV in out["refusals"][0], out
    assert not record.exists() and not text.exists()
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and out["shown"], out
    monkeypatch.delenv(factory.AGENT_SESSION_ENV)
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    code, out = _asked(capsys, root)
    assert code == 1 and "autopilot" in out["refusals"][0], out
    assert not record.exists() and not text.exists()
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and out["shown"], out


@needs_uv
@pytest.mark.usefixtures("as_the_person")
def test_land_check_names_a_line_gone_and_one_changed(tmp_path, capsys) -> None:
    """510 R4: a note removed between two questions is a `−` line under its part's head, and one
    reworded is one gone and one added, each counted on the change's line."""
    root = _repo(tmp_path)
    tree = _signalled(root, "gone")
    _note(tree, "the copy reads flat", "a test may flake")
    record, _ = _shown_files(root)
    code, out = _asked(capsys, root)
    assert code == 0 and out["changed"] is None, out
    asked = json.loads(record.read_text(encoding="utf-8"))["changes"][tree.name]["asked"]
    decision = _folder(tree) / "decision.md"
    said = decision.read_text(encoding="utf-8")
    decision.write_text(said.replace("- SHOWN: a test may flake\n", ""), encoding="utf-8")
    code, out = _asked(capsys, root)
    assert out["changed"] == "\n".join([
        factory.landing.SHOWN_CHANGED,
        f"- {tree.name} (shown {asked}): 0 added, 1 gone",
        "  − Approver's notes: a test may flake",
    ]), out["changed"]  # fmt: skip
    asked = json.loads(record.read_text(encoding="utf-8"))["changes"][tree.name]["asked"]
    said = decision.read_text(encoding="utf-8")
    decision.write_text(said.replace("reads flat", "reads well"), encoding="utf-8")
    code, out = _asked(capsys, root)
    assert out["changed"] == "\n".join([
        factory.landing.SHOWN_CHANGED,
        f"- {tree.name} (shown {asked}): 1 added, 1 gone",
        "  + Approver's notes: the copy reads well",
        "  − Approver's notes: the copy reads flat",
    ]), out["changed"]  # fmt: skip


@pytest.mark.portable
def test_two_copies_of_an_item_count_as_two() -> None:
    """510 R4: multiples count: an item shown twice and now once is one gone, never unchanged;
    shown once and now three times, two added, each under its head."""
    block = ["001-a", "  Impact: breaking (its approver's)", "  How to recover:"]
    twice = [*block, "  - revert it", "  - revert it"]
    record = {"asked": "T0", "batch": ["001-a"],
              "changes": {"001-a": {"asked": "T0", "lines": twice}}}  # fmt: skip
    once = "\n".join([*block, "  - revert it"])
    assert factory.landing.shown_changes(["001-a"], [once], record).splitlines()[1:] == [
        "- 001-a (shown T0): 0 added, 1 gone",
        "  − How to recover: revert it",
    ]
    thrice = "\n".join([*block, "  - revert it", "  - revert it", "  - revert it"])
    record["changes"]["001-a"]["lines"] = once.splitlines()
    assert factory.landing.shown_changes(["001-a"], [thrice], record).splitlines()[1:] == [
        "- 001-a (shown T0): 2 added, 0 gone",
        "  + How to recover: revert it",
        "  + How to recover: revert it",
    ]


def test_the_landing_shows_an_overturned_call_with_both_calls() -> None:
    """693 R15: `land_blocks()` lists each settled call the person overturned under `Overturned by
    you:`, their answer and the approver's reason both, and the settled heading says how to
    overturn one first."""
    entry = _entry(
        "001-a",
        settled=[{"id": "D2", "text": "Log the id?", "reason": "spec R4"}],
        overturned=[{"id": "D3", "text": "Redact it?", "reason": "spec R2", "answer": "keep it"}],
    )
    block = factory.landing.land_blocks([entry])[0]
    assert (
        "  Settled by the approver (/sdlc-factory:decide 001 D<n> overturns one first):\n"
        "  - D2: Log the id? (spec R4)"
    ) in block, block
    assert (
        "  Overturned by you:\n  - D3: Redact it? → keep it (the approver had settled it: spec R2)"
    ) in block, block
    items = factory.landing.block_items(block.splitlines())
    assert (
        "Overturned by you",
        "D3: Redact it? → keep it (the approver had settled it: spec R2)",
    ) in items


@needs_uv
def test_land_parts_gives_each_overturned_call(tmp_path) -> None:
    """693 R15: `land_parts()` gives `overturned`, each `{id, text, reason, answer}`, and an
    overturned line is neither settled nor assumed."""
    root = _repo(tmp_path)
    tree = _ready(root, "turned", "turned")
    folder = _folder(tree)
    (folder / "decisions.md").write_text(
        SETTLED_LEDGER
        + "- [x] D3 (security round 1, default): Redact it? → decided: keep it\n"
        + "  - OVERTURNED: spec R2\n",
        encoding="utf-8",
    )
    parts = factory.landing.land_parts(folder, {"cases": {}}, tree, factory.load_config(tree)[0])
    assert parts["overturned"] == [
        {"id": "D3", "text": "Redact it?", "reason": "spec R2", "answer": "keep it"}
    ], parts
    assert [d["id"] for d in parts["settled"]] == ["D2"]
    assert [d["id"] for d in parts["assumed"]] == ["D1"]


@needs_uv
def test_an_assumed_default_names_each_line_it_replaced(tmp_path) -> None:
    """2026-12-30-70: an assumed default that replaced another gives each line it replaced,
    followed back through the chain, with who raised it in the ledger's own words, and the
    question shows them; a default that replaced none reads as before."""
    root = _repo(tmp_path)
    tree = _ready(root, "chain", "chain")
    folder = _folder(tree)
    (folder / "decisions.md").write_text(
        "# Decisions\n\n"
        "- [x] D1 (security round 1, default): Redact the token? → superseded by D2\n"
        "- [x] D2 (code round 2, default): Mask the token? → superseded by D3\n"
        "- [ ] D3 (builder round 2, default): Hash the token? Going ahead with a hash.\n"
        "- [ ] D4 (builder round 2, default): Log the draft id? Going ahead without.\n",
        encoding="utf-8",
    )
    parts = factory.landing.land_parts(folder, {"cases": {}}, tree, factory.load_config(tree)[0])
    by = {d["id"]: d for d in parts["assumed"]}
    assert sorted(by) == ["D3", "D4"], parts["assumed"]
    assert by["D3"]["replaces"] == [
        {"id": "D2", "source": "code round 2"},
        {"id": "D1", "source": "security round 1"},
    ], by["D3"]
    assert "replaces" not in by["D4"], by["D4"]
    assert factory.landing._assumed_shown(by["D3"]) == (
        "D3: Hash the token? Going ahead with a hash. (replaces D2, raised by code round 2; "
        "D1, raised by security round 1)"
    )
    assert factory.landing._assumed_shown(by["D4"]) == "D4: Log the draft id? Going ahead without."


@pytest.mark.portable
def test_every_single_line_land_blocks_writes_is_an_item_of_its_own() -> None:
    """510 R4: `SINGLE_LINE_RE` names every line `land_blocks()` writes with no head above it, so
    each is its own item after a list, never the last item's continuation."""
    entry = _entry(
        "001-a",
        intent={"title": "a title"},
        impact="breaking",
        person=["upload the build"],
        cases={"scope": ["one"], "cap_usd": 5, "failed": [{"case": "one", "graders": []}]},
        probe="refused: the probe said no",
        deploy="make deploy",
        cleanup="make clean",
    )
    lines = factory.landing.land_blocks([entry])[0].splitlines()
    singles = [ln for ln in lines if ln.startswith("  ") and not ln.startswith("  - ")
               and not ln.endswith(":")]  # fmt: skip
    assert [s.split(":")[0].split(" (")[0].strip() for s in singles] == [
        "Impact", "Skills' cases", "Host's probe", "Deploy after its close",
        "Cleanup after its close",
    ], singles  # fmt: skip
    items = factory.landing.block_items(lines)
    for single in singles:
        assert (None, single.strip()) in items, (single, items)
    assert ("Person's steps", "upload the build") in items, items
    assert ("Skills' cases", "failed: one") in items, items


@pytest.mark.portable
def test_a_cases_result_is_seen_only_under_its_own_head(tmp_path) -> None:
    """636: a cases result counts as seen only when the last question showed it under the change's
    `Skills' cases` head; the same words under another head (an `Approver's notes` note) leave it
    unseen, as no record or no entry does."""
    folder = tmp_path / "001-a"
    folder.mkdir()
    factory._note_line(folder, factory.CASES_RE, "Skill evals: skipped, declined at landing")
    result = "skipped: declined at landing"
    head = ["001-a — a title", "  Impact: none proposed"]
    elsewhere = [*head, "  Approver's notes:", f"  - {result}"]
    under = [*head, "  Skills' cases (at most $5): one", f"  - {result}"]

    def unseen(lines: list[str] | None) -> list[str]:
        record = None if lines is None else {"changes": {"001-a": {"lines": lines}}}
        return factory.landing.unseen_cases(tmp_path, folder, record)

    assert unseen(elsewhere) == [result]
    assert unseen(under) == []
    assert unseen(None) == [result]
    assert unseen([]) == [result]


# ---------------------------------------------------------------- the builder's panel (569)


def test_the_shown_text_names_the_reviewers_the_builder_skipped() -> None:
    """569 R12: a change whose build rounds ran a skipped panel has one `Review:` line under its
    impact, each skip with its reason; a change without skips has none."""
    skipped = [{"role": "behaviour", "why": "only README prose changed"},
               {"role": "test", "why": "no requirement's test changed"}]  # fmt: skip
    assert factory.landing.land_shown([_entry("007-a", skipped=skipped), _entry("008-b")]) == (
        "007-a\n"
        "  Impact: none proposed\n"
        "  Review: the builder skipped behaviour (only README prose changed), test (no "
        "requirement's test changed)\n\n"
        "008-b\n"
        "  Impact: none proposed"
    )


def test_the_shown_text_names_the_ui_reviewers_left_out() -> None:
    """651 R14: the landing's `Review:` line names the UI reviewers the run's last round left out,
    each with why, beside the builder's skips; alone when the builder skipped none."""
    why = "its screenshots match the base's on every page and width"
    left = [{"role": "ui", "why": why}, {"role": "ux", "why": why}]
    skipped = [{"role": "behaviour", "why": "only README prose changed"}]
    shown = factory.landing.land_shown(
        [_entry("007-a", skipped=skipped, left_out=left), _entry("008-b", left_out=left[:1])]
    )
    assert shown.splitlines()[2] == (
        f"  Review: the builder skipped behaviour (only README prose changed); left out ui ({why}),"
        f" ux ({why})"
    ), shown
    assert f"  Review: left out ui ({why})" in shown.splitlines(), shown


def _light_ready(root: Path, slug: str, skip: bool) -> Path:
    """A ready Tier 1 change at the light depth (the base lists `src/secret/`), its one build
    round reviewed by `code` and `docs`, and by `behaviour` too unless its builder's first
    report skipped it, its panel record vouched."""
    tree = _ready(root, slug, f"{slug}'s one", reviewed=False)
    folder = tree / ".sdlc" / "work" / tree.name
    (folder / "build").mkdir()
    line = "- SKIP REVIEW: behaviour: only README prose changed\n" if skip else ""
    (folder / "build" / "round-1.md").write_text(f"Built.\n{line}", encoding="utf-8")
    factory.record_panel(tree, folder, folder / "build" / "round-1.md")
    hashes = factory._tree_hashes(tree, "main")
    factory.snapshot_path(folder, 1).write_text(
        "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
    )
    (folder / "reviews" / "round-1").mkdir(parents=True)
    for role in ("code", "docs", *(() if skip else ("behaviour",))):
        reply = folder / "reviews" / "round-1" / f"{role}.md"
        reply.write_text(_verdict(role), encoding="utf-8")
        _recorded(reply)
    return tree


@needs_uv
def test_a_skipped_panel_is_shown_at_the_landing_and_never_a_signal(tmp_path, capsys) -> None:
    """569 R12: `land-check` shows the skip under the change and names no new risk signal: a
    change whose builder skipped `behaviour` is `clear` exactly as the same change reviewed by
    the whole light panel is."""
    clears = {}
    for skip in (False, True):
        (tmp_path / f"skip-{skip}").mkdir()
        root = _repo(tmp_path / f"skip-{skip}")
        (root / ".sdlc").mkdir()
        (root / ".sdlc" / "config.toml").write_text(
            '[review]\nsensitive = ["src/secret/"]\n', encoding="utf-8"
        )
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "sensitive")
        tree = _light_ready(root, "first", skip)
        # The run's last reading, recorded as the loop records each (`runs/step.md`).
        head = _git(tree, "rev-parse", "--short", "HEAD")
        _run(capsys, factory.cmd_verdicts, tree, tree.name[:3], head, True)
        step = (tree / ".sdlc" / "work" / tree.name / factory.run_records.STEP).read_text()
        assert ("SKIPPED: behaviour:" in step) is skip, step
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0, batch
        [entry] = batch["batch"]
        clears[skip] = (batch["clear"], entry["signals"])
        said = "  Review: the builder skipped behaviour (only README prose changed)"
        assert (said in factory.landing.land_shown(batch["batch"])) is skip, tree.name
    assert clears[True] == clears[False] == (True, []), clears


# ------------------------------------------------------------ 651: the landing's behaviour review

CLEAN_CHECK = '[commands]\ncheck = "test ! -f broken.txt"\n'
TRIMMED = (
    "a full-depth behaviour review passed round 1, the rebase was clean and the gate green on its "
    "first run"
)


def _vouched(tree: Path, folder: Path, rel: str, text: str) -> None:
    """`rel` in the change folder holding `text`, vouched as the script writes its records."""
    path = folder / rel
    factory._vouch(tree, folder, path, text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


@needs_uv
def test_a_clean_full_depth_landing_runs_no_behaviour_review(tmp_path, capsys) -> None:
    """651 R1, R3: a full-depth run whose last round's behaviour review passed, landed with a clean
    rebase, no patch round and a gate green on its first run, wants no reviewer: `land-verdicts`
    goes from `gate` to `pass`, naming the behaviour review it left out and why, and with
    `--record` the landing's step record carries it."""
    _, tree = _landing(tmp_path, capsys, CLEAN_CHECK)
    folder = _folder(tree)
    _, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["missing"], out["left_out"]) == ("gate", ["behaviour"], []), out
    _, gated = _run(capsys, factory.cmd_gate, tree, "001", True)
    assert gated["verdict"] == "PASS", gated
    _, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001", True)
    assert (out["next"], out["missing"]) == ("pass", []), out
    assert out["left_out"] == [{"role": "behaviour", "why": TRIMMED}], out
    assert not (folder / "reviews" / "land-1" / "behaviour.md").exists()
    step = factory.run_records.read_land_step(
        (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    )
    assert step["left_out"] == [{"role": "behaviour", "why": TRIMMED}], step
    factory._record_land(tree, folder, "close")
    step = factory.run_records.read_land_step(
        (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    )
    assert step["left_out"] == [{"role": "behaviour", "why": TRIMMED}], "kept while the round is"


def _break(case: str, root: Path, tree: Path, folder: Path) -> None:
    """Break one of 651 R1's conditions in a landing stacked and not yet gated."""
    rnd = folder / "reviews" / "round-1"
    base = "a" * 40
    if case == "resolved":
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "land-resolved").write_text("land-1\nREADME.md\n", encoding="utf-8")
    elif case == "light":
        _config(root, CLEAN_CHECK + '\n[review]\nsensitive = ["src/secret/"]\n')
        for role in ("security", "test"):
            (rnd / f"{role}.md").unlink()
    elif case == "changes":
        (rnd / "behaviour.md").write_text(
            _verdict("behaviour", "CHANGES", ("README.md:1: say more",)), encoding="utf-8"
        )
        _recorded(rnd / "behaviour.md")
    elif case == "no-reply":
        (rnd / "behaviour.md").unlink()
    elif case == "unrun":
        factory._note_unrun(tree, folder, rnd / "behaviour.md", "the machine had no room")
    elif case in ("patched-by-person", "patched-by-train"):
        opened = "OPENED-BY: train 2026-12-26T01:00:00Z\nCAUSE: gate\n" * (case[11:] == "train")
        _vouched(tree, folder, "build/patch-1.ask.md", f"{opened}ANSWER: D1\nBASE-TREE: {base}\n")
        _vouched(tree, folder, "build/patch-1.done.md", f"{factory.PATCH_DONE}\nREVIEWED: no\n")
    elif case == "red-earlier-round":
        red = "## Attempt 1\n\nVerdict: FAIL\nBuild: 0123456789abcdef\nExit: 1\n"
        _vouched(tree, folder, "build/land-1.gate.md", red)
        (folder / "reviews" / "land-2").mkdir(parents=True)
    elif case == "red-train-entry":
        state = factory.read_train(root)
        state["gates"].append({
            "change": folder.name, "commit": base, "attempt": 1, "verdict": "FAIL", "exit": "1",
            "prefix": 1, "file": f"{folder.name}/build/land-1.gate.md", "scope": "full",
            "command": "test ! -f broken.txt", "reused": None, "bisects": None,
        })  # fmt: skip
        factory.train.write_train(root, state)


@needs_uv
@pytest.mark.parametrize(
    "case",
    ["resolved", "light", "changes", "no-reply", "unrun", "patched-by-person", "patched-by-train",
     "no-gate", "red-earlier-round", "red-train-entry"],
)  # fmt: skip
def test_the_landing_behaviour_review_still_runs_when(tmp_path, capsys, case) -> None:
    """651 R2: each case breaks one of R1's conditions, and the behaviour review still runs, every
    reviewer of the panel after a resolved conflict; nothing is left out."""
    root, tree = _landing(tmp_path, capsys, None if case == "no-gate" else CLEAN_CHECK)
    folder = _folder(tree)
    _break(case, root, tree, folder)
    if case != "no-gate":
        _, gated = _run(capsys, factory.cmd_gate, tree, "001", True)
        assert gated["verdict"] == "PASS", gated
    _, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "review" and "behaviour" in out["missing"], out
    assert out["left_out"] == [], out
    if case == "resolved":
        assert set(out["missing"]) == set(REVIEWED), out


@needs_uv
def test_the_landing_question_says_when_behaviour_reviews_at_landing(
    tmp_path, capsys, monkeypatch
) -> None:
    """651 R4: `land-check`'s block for a change meeting R1's depth, round and patch conditions
    says when the landing's behaviour review runs, naming the round; one that doesn't gets no such
    line; and the line is never a risk signal: the change's signals, and whether the batch may
    land `by=auto`, are the same with it or without it."""
    root = _gated(tmp_path)
    trimmed = _ready(root, "trimmed", "trimmed's one")
    kept = _ready(root, "kept", "kept's one")
    (_folder(kept) / "reviews" / "round-1" / "behaviour.md").unlink()
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0, out
    blocks = factory.landing.land_blocks(out["batch"])
    line = (
        "  Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth "
        "behaviour review passed round 1)"
    )
    assert line in blocks[0].splitlines(), blocks[0]
    assert "Review: behaviour at landing" not in blocks[1], blocks[1]
    by = {c["change"]: c for c in out["batch"]}
    assert by[trimmed.name]["trim"] == 1 and by[kept.name]["trim"] is None, out["batch"]
    monkeypatch.setattr(factory.landing, "trim_round", lambda *a: None)
    code, without = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert [c["signals"] for c in without["batch"]] == [c["signals"] for c in out["batch"]]
    assert without["clear"] == out["clear"], (without["clear"], out["clear"])
    assert "Review: behaviour at landing" not in factory.landing.land_blocks(without["batch"])[0]


# ---------------------------------------------------------------- 660: a nit a patch round fixed

IMPACT_NIT = "src/impact.py:3: carry_impact reads IMPACT_PATH twice. Read it once {code S med}"
TERSE_NIT = "README.md:2: a terse line. Say more {docs S med}"


def _patch_fixes_a_nit(root: Path, capsys, monkeypatch) -> tuple[Path, dict[str, int]]:
    """657's shape: a change at `stage: test` whose security review raised two weighed nits, which
    `carry` numbered in findings.md, and whose patch round 1, on the person's words naming the
    first's `F<n>`, ended `done`. Returns its worktree and each nit's id, by its path."""
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "true"\n', encoding="utf-8")
    _git(root, "add", ".sdlc/config.toml")
    _git(root, "commit", "-q", "-m", "a gate")
    tree = _ready(root, "patched", "patched's one")
    folder, num = _folder(tree), tree.name.split("-")[0]
    _nit(folder, "security", IMPACT_NIT, TERSE_NIT)
    assert _run(capsys, factory.cmd_carry, tree, num)[0] == 0
    text = (folder / "findings.md").read_text(encoding="utf-8")
    ids = {path: int(n) for n, path in re.findall(r"^## F(\d+)\..*\n\n(\S+?):", text, re.M)}
    assert set(ids) == {"src/impact.py", "README.md"}, text
    words = f"- [x] R1 (person, patch): fix F{ids['src/impact.py']}, the impact read twice\n"
    (folder / "decisions.md").write_text("# Decisions\n\n" + words, encoding="utf-8")
    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)  # the person's round (456 R10)
    monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a, **k: [])
    assert _run(capsys, factory.patch_round.cmd_patch, tree, num, "R1")[0] == 0
    (tree / "patched.txt").write_text("read once\n", encoding="utf-8", newline="\n")
    factory.patch_path(folder, 1, "report").write_text(
        "Patched.\n\n## Evidence\n\n$ true\n", encoding="utf-8"
    )
    assert _run(capsys, factory.cmd_gate, tree, num, False, False, True)[0] == 0
    out = _run(capsys, factory.patch_round.cmd_patch_verdicts, tree, num, True)[1]
    assert out["next"] == "done" and out["recorded"], out
    return tree, ids


@needs_uv
def test_a_nit_a_done_patch_round_fixed_is_not_filed(tmp_path, capsys, monkeypatch) -> None:
    """660 R12: a weighed nit whose `F<n>` a done patch round's direction names is `fixed`, by
    `PATCH_FIXED_REASON`, with no `file`: not under "Agents' nits to file", not counted, not in
    `entries.md` as the landing writes it; the nit the direction doesn't name is still filed."""
    root = _repo(tmp_path)
    tree, ids = _patch_fixes_a_nit(root, capsys, monkeypatch)
    folder = _folder(tree)
    cfg = factory.load_config(tree)[0]
    found = {i["text"].split(":")[0]: i for i in factory.landing.nit_findings(tree, folder, cfg)}
    fixed = found["src/impact.py"]
    assert (fixed["disposition"], fixed["file"]) == ("fixed", None), fixed
    assert fixed["reason"] == factory.PATCH_FIXED_REASON.format(round=1), fixed
    assert found["README.md"]["file"] is not None, "the nit the words don't name is filed"
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert [n["paths"] for n in entry["nits"]] == [["README.md"]], entry["nits"]
    assert "nits to file: 1" in entry["signals"], entry["signals"]
    code, out = _run(capsys, factory.landing.cmd_land, tree, tree.name.split("-")[0], "person")
    assert (code, out["state"]) == (0, "committed"), out
    nits, problems = sdlc.nit_entries(_held(tree))
    assert problems == [] and [n["paths"] for n in nits] == [["README.md"]], nits


@needs_uv
def test_the_landing_s_findings_say_a_patched_nit_is_fixed(tmp_path, capsys, monkeypatch) -> None:
    """660 R14: findings.md as the landing amends it into the change gives the nit a done patch
    round fixed `Disposition: fixed` and its reason, though no landing round was reviewed, its
    `F<n>` ids unchanged."""
    root = _repo(tmp_path)
    tree, ids = _patch_fixes_a_nit(root, capsys, monkeypatch)
    num = tree.name.split("-")[0]
    code, out = _run(capsys, factory.landing.cmd_land, tree, num, "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert not list((_folder(tree) / "reviews").glob("land-*")), "no landing round reviewed"
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, num)
    assert code == 0 and "merge" in out["done"], out
    text = _git(root, "show", f"main~1:.sdlc/work/{tree.name}/findings.md")
    sections = {int(n): body for n, body in re.findall(r"^## F(\d+)\.(.*?)(?=^## |\Z)", text,
                                                       re.M | re.S)}  # fmt: skip
    fixed, filed = sections[ids["src/impact.py"]], sections[ids["README.md"]]
    assert "src/impact.py:3:" in fixed and "Disposition: fixed" in fixed, fixed
    assert f"Reason: {factory.PATCH_FIXED_REASON.format(round=1)}" in fixed, fixed
    assert "README.md:2:" in filed and "Disposition: recorded" in filed, filed
