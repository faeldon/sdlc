"""276: a run stops when an agent that edits (the builder, the resolver) changes `decisions.md`
or `spec.md` in its own session: the person's answers and the approved spec are theirs alone.

Each session is a stand-in for `_claude()`, never the `claude` fixture, whose shebang script
Windows can't run (214). `factory.py` is loaded by path, once, in `factory_helpers.py`.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest
from factory_helpers import (
    NAME,
    _build_report,
    _change,
    _from_main,
    _git,
    _review,
    _round,
    _run,
    _verdicts,
    factory,
)

LEDGER = "# Decisions\n\n- [ ] D1 (builder round 1, default): Page at 50? Going ahead with 50.\n"


def _session(monkeypatch, edit=None, reply: str = "Built it.\n\n## Evidence\n") -> list:
    """Stand in for `_claude()`: run `edit` as the agent's own act, then reply."""
    calls = []

    def session(argv, cwd):
        calls.append(argv)
        if edit:
            edit()
        return 0, [reply], None, None

    monkeypatch.setattr(factory, "_claude", session)
    return calls


def _folder(root: Path) -> Path:
    return root / ".sdlc" / "work" / NAME


@pytest.mark.portable
def test_a_builder_session_that_edits_the_ledger_stops_the_run(tmp_path, capsys, monkeypatch):
    """A builder that ticks a decision itself: `agent` names decisions.md in its problem, writes
    the vouched `runs/edited.md` and the ledger as it was, and `verdicts` reads a `rerun` stop."""
    root = _change(tmp_path)
    folder = _folder(root)
    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
    ticked = LEDGER.replace("- [ ] D1", "- [x] D1").rstrip("\n") + " → decided: 50\n"
    edit = lambda: (folder / "decisions.md").write_text(ticked, encoding="utf-8")  # noqa: E731
    _session(monkeypatch, edit)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 1 and "decisions.md" in out["problem"], out
    assert "spec.md" not in out["problem"], "spec.md was left alone"
    assert (folder / "build" / "round-1.md").is_file(), "the reply is filed for the person"
    record = folder / factory.EDITED
    assert factory.vouched(root, folder, record)
    assert "EDITED: decisions.md" in record.read_text(encoding="utf-8")
    [copy] = (folder / "runs").glob("decisions.md.*.before")
    assert copy.read_text(encoding="utf-8") == LEDGER
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"]) == ("stop", "rerun"), out
    assert any("decisions.md" in p and "builder" in p for p in out["problems"]), out


@pytest.mark.portable
def test_a_builder_session_that_writes_the_spec_stops_the_run(tmp_path, capsys, monkeypatch):
    """spec.md, written where none was (a Tier 1 change), is an edit too: its record says it was
    missing, and keeps no copy of what wasn't there."""
    root = _change(tmp_path, tier=1)
    folder = _folder(root)
    (folder / "spec.md").unlink()
    edit = lambda: (folder / "spec.md").write_text("# a spec\n", encoding="utf-8")  # noqa: E731
    _session(monkeypatch, edit)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 1 and "spec.md" in out["problem"], out
    text = (folder / factory.EDITED).read_text(encoding="utf-8")
    assert "EDITED: spec.md" in text and "WAS: missing" in text, text
    assert not list((folder / "runs").glob("spec.md*.before")), "nothing was there to keep"


@pytest.mark.portable
def test_a_reviewer_is_not_watched(tmp_path, capsys, monkeypatch):
    """A role with no Edit isn't watched, so the supervisor's `decisions` beside a reviewer that
    still runs never stops the run (the Approach's constraint: this guards the builder and the
    resolver)."""
    root = _change(tmp_path)
    folder = _folder(root)
    _round(root, 1, code="PASS")
    (folder / "reviews" / "round-1" / "code.md").unlink()
    edit = lambda: (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")  # noqa: E731
    calls = _session(monkeypatch, edit, "VERDICT: PASS\n")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    assert code == 0 and "problem" not in out, out
    assert len(calls) == 1, "the reviewer's session ran, and edited the ledger in it"
    assert (folder / "decisions.md").read_text(encoding="utf-8") == LEDGER
    assert not (folder / factory.EDITED).exists()


@pytest.mark.portable
def test_the_script_s_own_writes_never_trip_the_next_session(tmp_path, capsys, monkeypatch):
    """`write-spec` and the supervisor's answer write between sessions, never in one, so the next
    builder session that leaves both files alone stops nothing."""
    root = _change(tmp_path, stage="plan")
    folder = _folder(root)
    scaffold = "# 008 — spec\n\n<the problem>\n<the requirements>\n"
    (folder / "spec.md").write_text(scaffold, encoding="utf-8")
    (folder / "runs").mkdir()
    (folder / "runs" / "spec-draft.md").write_text("# 008 — spec\n\nR1. It works.\n", "utf-8")
    code, out = _run(capsys, factory.cmd_write_spec, root, "008")
    assert code == 0, out
    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
    calls = _session(monkeypatch)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and "problem" not in out and len(calls) == 1, out
    assert not (folder / factory.EDITED).exists()


@pytest.mark.portable
def test_a_session_cannot_clear_the_stop(tmp_path, capsys, monkeypatch):
    """The record is watched with the files: a later session that removes it writes it again,
    its earlier entries kept, and one the script didn't write is a stop of its own."""
    root = _change(tmp_path)
    folder = _folder(root)
    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
    edit = lambda: (folder / "decisions.md").write_text("gone\n", encoding="utf-8")  # noqa: E731
    _session(monkeypatch, edit)
    assert _run(capsys, factory.cmd_agent, root, "008", "build", None, None)[0] == 1
    record = folder / factory.EDITED
    before = factory.watched_texts(folder)
    record.unlink()
    problem = factory.session_edits(root, folder, "builder", "fix", "s-2", before)
    assert problem and factory.EDITED.as_posix() in problem, problem
    assert factory.vouched(root, folder, record)
    text = record.read_text(encoding="utf-8")
    assert "EDITED: decisions.md" in text and f"EDITED: {factory.EDITED.as_posix()}" in text
    copy = folder / "runs" / "decisions.md.s-2.before"
    assert not copy.exists(), "decisions.md was left alone in s-2"
    assert factory.landing.forged_records(root, folder) == []
    record.write_text("EDITED: nothing\n", encoding="utf-8")
    assert factory.EDITED.as_posix() in factory.RECORD_GLOBS
    assert factory.landing.forged_records(root, folder) == [factory.EDITED.as_posix()]
    out = _verdicts(root, capsys)
    assert out["next"] == "stop"
    assert any("isn't a record the script wrote" in p for p in out["problems"]), out


@pytest.mark.portable
def test_a_builder_that_deletes_an_unrecorded_line_is_stopped(tmp_path, capsys, monkeypatch):
    """298 R6: `runs/unrecorded` is watched: a builder session that deletes the line the script
    wrote there (here a stand-in with no stream, whose run the script notes) stops the run, and
    the note as it was is kept beside it to restore from."""
    root = _change(tmp_path)
    folder = _folder(root)
    note = folder / factory.evidence.UNRECORDED
    _session(monkeypatch)
    assert _run(capsys, factory.cmd_agent, root, "008", "build", None, None)[0] == 0
    was = note.read_text(encoding="utf-8")
    assert was.startswith("build/round-1.md: "), was
    (folder / "build" / "round-1.md").unlink()
    edit = lambda: note.write_text("", encoding="utf-8")  # noqa: E731
    _session(monkeypatch, edit)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 1 and "runs/unrecorded" in out["problem"], out
    assert factory.evidence.UNRECORDED.as_posix() in factory.WATCHED
    [copy] = (folder / "runs").glob("unrecorded.*.before")
    assert copy.read_text(encoding="utf-8") == was
    assert "EDITED: runs/unrecorded" in (folder / factory.EDITED).read_text(encoding="utf-8")


@pytest.mark.portable
def test_a_landing_stops_on_an_agent_s_edit(tmp_path, capsys):
    """`land-verdicts` reads the record too: a landing round with an edit stops."""
    root = _change(tmp_path)
    folder = _folder(root)
    _round(root, 1)
    (folder / "decision.md").write_text("DECISION: READY\n\nFine.\n", encoding="utf-8")
    land = folder / "reviews" / "land-1"
    land.mkdir(parents=True)
    _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
    assert out["next"] != "stop", out
    before = factory.watched_texts(folder)
    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
    assert factory.session_edits(root, folder, "resolver", "train-resolve", "s-1", before)
    _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
    assert out["next"] == "stop" and any("decisions.md" in p for p in out["problems"]), out


@pytest.mark.portable
def test_a_copy_the_agent_placed_is_never_the_restore_source(tmp_path):
    """A copy is the person's to restore from only when it holds what the record's `WAS:` names:
    one an agent placed under the session's own name, or one left from an earlier stop, is never
    cited, and the stop says the digest to restore to instead."""
    root = _change(tmp_path)
    folder = _folder(root)
    ledger = folder / "decisions.md"
    ledger.write_text(LEDGER, encoding="utf-8")
    ticked = LEDGER.replace("- [ ] D1", "- [x] D1").rstrip("\n") + " → decided: 50\n"
    before = factory.watched_texts(folder)
    (folder / "runs").mkdir()
    for name in ("decisions.md.before", "decisions.md.s-1.before"):
        (folder / "runs" / name).write_text(ticked, encoding="utf-8")
    ledger.write_text(ticked, encoding="utf-8")
    assert factory.session_edits(root, folder, "builder", "fix", "s-1", before)
    copy = folder / "runs" / "decisions.md.s-1.before"
    assert copy.read_text(encoding="utf-8") == LEDGER, "the script's copy replaces the agent's"
    [problem] = factory.edit_problems(root, folder)
    assert "decisions.md.s-1.before" in problem and "decisions.md.before" not in problem, problem
    copy.write_text(ticked, encoding="utf-8")
    [problem] = factory.edit_problems(root, folder)
    assert ".before" not in problem and "WAS" in problem, problem


# ---------------------------------------------------------------- the person's write (378)


def _tell(root: Path, capsys, words: str) -> None:
    """The person's direction, as the build skill gives it while a session runs: the words file,
    then `tell`, which must take it."""
    path = _folder(root) / "runs" / "tell.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(words, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    assert code == 0, out


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.portable
def test_tell_keeps_its_row_when_the_words_file_cannot_be_removed(tmp_path, capsys, monkeypatch):
    """438 (nit 2026-12-18-7): the direction is written, so a words file that can't be removed
    after it is left behind, never a crash that would have the person send it twice."""
    root = _change(tmp_path, stage="build")
    real = Path.unlink

    def unlink(self, *args, **kwargs):
        if self.name == "tell.md":
            raise PermissionError("held open")
        return real(self, *args, **kwargs)

    monkeypatch.setattr(Path, "unlink", unlink)
    _tell(root, capsys, "Keep the screen.")
    text = (_folder(root) / "decisions.md").read_text(encoding="utf-8")
    assert "R1 (person, direction): Keep the screen." in text
    assert (_folder(root) / "runs" / "tell.md").is_file(), "the words file is left behind"


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.portable
def test_a_persons_write_row_vouches_no_record(tmp_path, capsys):
    """378 R2: `tell` appends a row with `from` and `sha256` for `decisions.md`, before its write;
    the row vouches for no record, the ledger as written included, and reads as no closes."""
    root = _change(tmp_path, stage="build")
    folder = _folder(root)
    _tell(root, capsys, "Keep the screen.")
    ledger = factory._slot_dir(root) / factory.run_records.RECORDS_LEDGER
    rows = [factory.json.loads(x) for x in ledger.read_text(encoding="utf-8").splitlines()]
    [row] = [r for r in rows if r.get("record") == "decisions.md"]
    text = (folder / "decisions.md").read_text(encoding="utf-8")
    assert row == {"change": NAME, "record": "decisions.md", "from": "missing",
                   "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
                   "id": "R1"}  # fmt: skip
    assert not factory.vouched(root, folder, folder / "decisions.md")
    assert not factory.vouched_text(root, folder, "decisions.md", text)
    assert factory.recorded_closes(folder) == []


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.portable
def test_a_direction_told_mid_session_is_no_agent_edit(tmp_path, capsys, monkeypatch):
    """378 R3: a builder session during which the person's direction is told (`tell`, run where
    the stand-in session runs) changes `decisions.md` by a chain of person's-write rows alone: no
    stop, no `runs/edited.md`."""
    root = _change(tmp_path, stage="build")
    folder = _folder(root)
    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
    _session(monkeypatch, lambda: _tell(root, capsys, "Keep the screen."))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and "problem" not in out, out
    assert not (folder / factory.EDITED).exists()
    ledger = (folder / "decisions.md").read_text(encoding="utf-8")
    assert "R1 (person, direction): Keep the screen." in ledger


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.portable
def test_a_clarified_tell_mid_session_is_the_persons_write(tmp_path, capsys, monkeypatch):
    """497 R4: a builder session during which `tell --clarified` writes the approved text and the
    person's words under it changes `decisions.md` by a person's-write row alone: no stop, no
    `runs/edited.md`."""
    root = _change(tmp_path, stage="build")
    folder = _folder(root)
    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")

    def tell():
        runs = folder / "runs"
        runs.mkdir(parents=True, exist_ok=True)
        (runs / "tell.md").write_text("Keep the drafts screen in this change.", encoding="utf-8")
        (runs / "tell-from.md").write_text("keep that screen", encoding="utf-8")
        code, out = _run(capsys, factory.cmd_tell, root, "008", "direction", True)
        assert code == 0 and out["clarified_from"] == "keep that screen", out

    _session(monkeypatch, tell)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and "problem" not in out, out
    assert not (folder / factory.EDITED).exists()
    ledger = (folder / "decisions.md").read_text(encoding="utf-8")
    assert ledger.endswith(
        "- [x] R1 (person, direction): Keep the drafts screen in this change.\n"
        "  - CLARIFIED FROM: keep that screen\n"
    ), ledger


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.portable
def test_an_agent_edit_before_a_told_direction_still_stops(tmp_path, capsys):
    """378 R3: the agent ticks D1 itself, then the person's direction is told: the told row's
    `from` is the agent's text, which the session's own `before` can't reach, so it stops."""
    root = _change(tmp_path, stage="build")
    folder = _folder(root)
    ledger = folder / "decisions.md"
    ledger.write_text(LEDGER, encoding="utf-8")
    before = factory.watched_texts(folder)
    ledger.write_text(LEDGER.replace("- [ ] D1", "- [x] D1"), encoding="utf-8")
    _tell(root, capsys, "Keep the screen.")
    problem = factory.session_edits(root, folder, "builder", "build", "s-1", before)
    assert problem and "decisions.md" in problem, problem
    assert "EDITED: decisions.md" in (folder / factory.EDITED).read_text(encoding="utf-8")


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.portable
def test_an_agent_edit_after_a_told_direction_still_stops(tmp_path, capsys):
    """378 R3: the person's direction is told, then the agent edits the ledger: no row's `sha256`
    is the text now, so it stops."""
    root = _change(tmp_path, stage="build")
    folder = _folder(root)
    ledger = folder / "decisions.md"
    ledger.write_text(LEDGER, encoding="utf-8")
    before = factory.watched_texts(folder)
    _tell(root, capsys, "Keep the screen.")
    told = ledger.read_text(encoding="utf-8")
    ledger.write_text(told + "- [x] R2 (person, direction): Ship it.\n", encoding="utf-8")
    problem = factory.session_edits(root, folder, "builder", "build", "s-1", before)
    assert problem and "decisions.md" in problem, problem


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.portable
def test_two_told_lines_in_one_session_chain(tmp_path, capsys):
    """378 R3: two directions told in one session, from no ledger at all, chain from `missing`
    through both rows to the text now; spec.md changed in the same session is still a stop, and
    names spec.md alone."""
    root = _change(tmp_path, stage="build")
    folder = _folder(root)
    before = factory.watched_texts(folder)
    _tell(root, capsys, "Keep the screen.")
    _tell(root, capsys, "Build it in mock mode.")
    assert factory.session_edits(root, folder, "builder", "build", "s-1", before) is None
    assert not (folder / factory.EDITED).exists()
    (folder / "spec.md").write_text("# rewritten\n", encoding="utf-8")
    problem = factory.session_edits(root, folder, "builder", "build", "s-2", before)
    assert problem and "spec.md" in problem and "decisions.md" not in problem, problem


# ---------------------------------------------------------------- a direction removed (412)


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.portable
def test_a_builder_that_removes_a_direction_told_mid_session_stops(tmp_path, capsys, monkeypatch):
    """412: the person's direction is told while a builder session runs, and the builder puts
    `decisions.md` back as the session found it: the file ends as it began, yet a person's-write
    row was added during the session, so it is a stop naming the direction, recorded in the
    vouched `runs/edited.md`, which `verdicts` reads as a `rerun` stop."""
    root = _change(tmp_path, stage="build")
    folder = _folder(root)
    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")

    def edit():
        _tell(root, capsys, "Keep the screen.")
        (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")

    _session(monkeypatch, edit)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 1 and "R1" in out["problem"] and "decisions.md" in out["problem"], out
    record = folder / factory.EDITED
    assert factory.vouched(root, folder, record)
    text = record.read_text(encoding="utf-8")
    assert "EDITED: decisions.md" in text and "TOLD: R1" in text, text
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"]) == ("stop", "rerun"), out
    assert any("decisions.md" in p and "builder" in p for p in out["problems"]), out


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.portable
def test_a_direction_left_in_place_or_told_before_stops_nothing(tmp_path, capsys):
    """412: a direction told during the session and left in place, and one told before the
    session started that the file still holds, change nothing."""
    root = _change(tmp_path, stage="build")
    folder = _folder(root)
    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
    _tell(root, capsys, "Keep the screen.")
    before, rows = factory.watched_texts(folder), len(factory.person_rows(root, folder))
    assert rows == 1
    assert factory.session_edits(root, folder, "builder", "build", "s-1", before, rows) is None
    _tell(root, capsys, "Build it in mock mode.")
    assert factory.session_edits(root, folder, "builder", "build", "s-2", before, rows) is None
    assert not (folder / factory.EDITED).exists()


# ---------------------------------------------------------------- a register edited (412)


def _register_round(root: Path) -> None:
    """The register on the base branch, then the change's branch on it with round 1 built."""
    inbox = root / ".sdlc" / "work" / "inbox.md"
    _git(root, "checkout", "-q", "main")
    inbox.parent.mkdir(parents=True, exist_ok=True)
    inbox.write_text("# Inbox\n\n- 2026-12-01-1 [nit] a nit\n", encoding="utf-8", newline="\n")
    _git(root, "add", str(inbox))
    _git(root, "commit", "-q", "-m", "register")
    _git(root, "checkout", "-q", NAME)
    _git(root, "rebase", "-q", "main")
    _build_report(root, 1)


@pytest.mark.portable
@pytest.mark.parametrize("committed", [False, True], ids=["in-the-tree", "committed"])
def test_a_round_that_edits_the_register_stops_before_review(tmp_path, capsys, committed):
    """412 (#394): a round whose tree changes `.sdlc/work/inbox.md` against where the change left
    the base, in the working tree or committed on the branch, is a `rerun` stop before any gate
    or reviewer, naming the register and `entries.md`; one that leaves it alone reads on."""
    root = _change(tmp_path)
    _register_round(root)
    assert _verdicts(root, capsys)["next"] != "stop"
    inbox = root / ".sdlc" / "work" / "inbox.md"
    inbox.write_text("# Inbox\n", encoding="utf-8", newline="\n")
    if committed:
        _git(root, "commit", "-q", "-m", "the builder retires the nit", "--", str(inbox))
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"]) == ("stop", "rerun"), out
    [problem] = [p for p in out["problems"] if ".sdlc/work/inbox.md" in p]
    assert "entries.md" in problem, problem
    assert inbox.read_text(encoding="utf-8") == "# Inbox\n", "the check never restores it"


# ---------------------------------------------------------------- a session that may not edit (747)


def _reviewing(tmp_path: Path, stage: str = "design") -> Path:
    """Change 008's own worktree, whose `.git` is a file naming the main checkout's git folder as
    a real run's is: a commit on its branch past the base, round 1 reviewed but for `code`, and
    `README.md` changed and unstaged, the change's own work. The worktree."""
    _, tree = _from_main(tmp_path, stage)
    (tree / "README.md").write_text("a repo, v2\n", encoding="utf-8", newline="\n")
    _git(tree, "commit", "-q", "-am", "v2")
    # Another size than v2's: an edit in the same second at the same size can read as none.
    (tree / "README.md").write_text("a repo, the third version\n", encoding="utf-8", newline="\n")
    _round(tree, 1, code="PASS")
    (_folder(tree) / "reviews" / "round-1" / "code.md").unlink()
    return tree


def _stash(tree: Path) -> None:
    _git(tree, "stash", "-q")


def _stage_from_a_copy(tree: Path) -> None:
    """What a reviewer did to run the old code: copy the worktree, then check an old file out in
    the copy, whose `.git` file names this worktree's git folder."""
    copy = tree.parent / "copy"
    shutil.copytree(tree, copy)
    _git(copy, "checkout", "HEAD~1", "--", "README.md")


def _review_session(monkeypatch, edit, calls: list[dict] | None = None) -> dict:
    """Stand in for a reviewer's `_claude()`: run `edit`, then reply PASS with `calls` as its
    stream's. What the worktree held as the session ended, as `left`."""
    seen: dict = {}

    def session(argv, cwd):
        edit()
        seen["left"] = factory.worktree_reading(Path(cwd))
        return 0, ["VERDICT: PASS\n"], None, None, list(calls or [])

    monkeypatch.setattr(factory, "_claude", session)
    return seen


def _moved(tree: Path) -> Path:
    [record] = (_folder(tree) / "runs").glob("moved.*.md")
    return record


def _review_code(tree: Path, capsys) -> tuple[int, dict]:
    return _run(capsys, factory.cmd_agent, tree, "008", "review", "code", None)


def test_a_reviewer_that_stashes_stops_the_run(tmp_path, capsys, monkeypatch) -> None:
    """747 R1: a reviewer's session that runs `git stash` on the change's work outside its folder
    has its reply filed, leaves the vouched `runs/moved.<session>.md` naming the path as moved in
    the files, and `agent` exits 1 naming it."""
    tree = _reviewing(tmp_path)
    _review_session(monkeypatch, lambda: _stash(tree))
    code, out = _review_code(tree, capsys)
    assert code == 1 and "README.md" in out["problem"], out
    assert (_folder(tree) / "reviews" / "round-1" / "code.md").is_file(), "the reply is filed"
    record = _moved(tree)
    assert record.name == f"moved.{out['session']}.md"
    assert factory.vouched(tree, _folder(tree), record)
    assert "MOVED: README.md (files)\n" in record.read_text(encoding="utf-8")


def test_a_reviewer_that_stages_from_a_copy_stops_the_run(tmp_path, capsys, monkeypatch) -> None:
    """747 R1: a reviewer that copies the worktree and checks an old file out in the copy stages
    it in this worktree's index, the file itself left alone: that is a move in the index."""
    tree = _reviewing(tmp_path)
    _review_session(monkeypatch, lambda: _stage_from_a_copy(tree))
    code, out = _review_code(tree, capsys)
    assert (tree / "README.md").read_text(encoding="utf-8") == "a repo, the third version\n"
    assert code == 1 and "README.md" in out["problem"], out
    assert "MOVED: README.md (index)\n" in _moved(tree).read_text(encoding="utf-8")


class _Sibling:
    """A sibling reviewer's `agent` as it runs: its busy lock held and its session record."""

    def __init__(self, tree: Path, row: dict) -> None:
        common = factory._slot_dir(tree)
        lock = common / factory.run_records.BUSY_NAME.format(NAME, "aaaaaaaaaaaa")
        self.fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
        assert factory._try_lock(self.fd)
        record = common / factory.SESSION_NAME.format(NAME, "aaaaaaaaaaaa")
        record.write_text(json.dumps(row) + "\n", encoding="utf-8")

    def close(self) -> None:
        factory._unlock(self.fd)
        os.close(self.fd)


def test_the_moved_record_names_who_ran_and_its_undo_puts_it_back(
    tmp_path, capsys, monkeypatch
) -> None:
    """747 R2: the record names what moved, the session it moved during, every other session that
    ran meanwhile as running and never as the mover, the git commands its own stream ran, and the
    undo, each line of which, run, puts both readings back as they were."""
    tree = _reviewing(tmp_path)
    folder = _folder(tree)
    first = factory.worktree_reading(tree)
    costs = folder / factory.run_records.COSTS
    rows = [
        {"session": "s-test", "role": "test", "started": "2000-01-01T00:00:00Z",
         "ended": "2999-01-01T00:00:00Z"},
        {"session": "s-old", "role": "docs", "started": "2000-01-01T00:00:00Z",
         "ended": "2000-01-01T00:00:01Z"},
    ]  # fmt: skip
    costs.parent.mkdir(parents=True, exist_ok=True)
    costs.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    sibling = _Sibling(tree, {"role": "behaviour", "task": "review", "round": 1,
                              "session": "s-behaviour", "started": "x"})  # fmt: skip
    ran = [{"command": "git stash", "exit": 0, "why": None, "output": ""},
           {"command": "ls src", "exit": 0, "why": None, "output": ""}]  # fmt: skip
    try:
        _review_session(monkeypatch, lambda: _stash(tree), ran)
        code, out = _review_code(tree, capsys)
    finally:
        sibling.close()
    assert code == 1, out
    assert "behaviour" not in out["problem"] and "test" not in out["problem"], out
    text = _moved(tree).read_text(encoding="utf-8")
    lines = text.splitlines()
    assert f"DURING: code, task review, session {out['session']}" in text, text
    running = [x for x in lines if x.startswith("RUNNING: ")]
    assert any("behaviour" in x and "s-behaviour" in x for x in running), running
    assert any("s-test" in x for x in running) and not any("s-old" in x for x in running)
    assert [x for x in lines if x.startswith("RAN: ")] == ["RAN: git stash"], lines
    assert any(x.startswith("STASH: ") for x in lines), "the stash's new top, as a fact"
    undo = [x[len("UNDO: ") :] for x in lines if x.startswith("UNDO: ")]
    assert undo, text
    for command in undo:
        subprocess.run(["sh", "-c", command], cwd=tree, check=True)
    now = factory.worktree_reading(tree)
    assert factory.moved_paths(tree, first, now) == {"files": [], "index": []}
    assert (tree / "README.md").read_text(encoding="utf-8") == "a repo, the third version\n"


def test_a_moved_record_is_a_stop_until_the_person_clears_it(tmp_path, capsys, monkeypatch) -> None:
    """747 R3: `verdicts`, `land-verdicts` and a patch round's verdicts each read a moved record as
    a stop, never mended, naming the paths; once the person runs its undo and removes it, the
    step from before comes back; and one written by hand is a stop too."""
    tree = _reviewing(tmp_path)
    folder = _folder(tree)
    _review_session(monkeypatch, lambda: _stash(tree))
    assert _review_code(tree, capsys)[0] == 1
    record = _moved(tree)
    out = _verdicts(tree, capsys)
    assert out["next"] == "stop" and out["way"] != "mend", out
    assert any("README.md" in p and record.name in p for p in out["problems"]), out["problems"]
    (folder / "decision.md").write_text("DECISION: READY\n\nFine.\n", encoding="utf-8")
    (folder / "reviews" / "land-1").mkdir(parents=True)
    _, landing = _run(capsys, factory.landing.cmd_land_verdicts, tree, "008")
    assert landing["next"] == "stop" and any("README.md" in p for p in landing["problems"])
    monkeypatch.setattr(factory, "patch_state", lambda root, f: {"round": 1, "state": "running"})
    monkeypatch.setattr(factory, "patch_asks", lambda root, f: {1: {}})
    cfg = factory.load_config(tree)[0]
    patch = factory.patch_round.patch_verdicts(tree, folder, cfg)
    assert patch["next"] == "stop" and "README.md" in patch["why"], patch
    for line in record.read_text(encoding="utf-8").splitlines():
        if line.startswith("UNDO: "):
            subprocess.run(["sh", "-c", line[len("UNDO: ") :]], cwd=tree, check=True)
    record.unlink()
    assert factory.edit_problems(tree, folder) == []
    assert factory.patch_round.patch_verdicts(tree, folder, cfg)["next"] == "build"
    _, landing = _run(capsys, factory.landing.cmd_land_verdicts, tree, "008")
    assert not any("moved" in p for p in landing["problems"]), landing
    (folder / "decision.md").unlink()
    out = _verdicts(tree, capsys)
    assert out["next"] != "stop", out
    record.write_text("MOVED: README.md (files)\n", encoding="utf-8")
    [problem] = factory.edit_problems(tree, folder)
    assert "isn't a record the script wrote" in problem, problem
    assert _verdicts(tree, capsys)["next"] == "stop"


@pytest.mark.usefixtures("as_the_person")
@pytest.mark.portable
def test_what_the_script_and_a_reading_git_do_never_trip_the_check(
    tmp_path, capsys, monkeypatch
) -> None:
    """747 R4: git commands that only read (a `git status` refreshing the index's stat cache
    among them), a sibling's reply and costs row written in the folder, and the person's
    direction told meanwhile are no move: the session exits 0 and leaves no record."""
    tree = _reviewing(tmp_path, stage="build")
    folder = _folder(tree)
    clean = tree / "clean.txt"
    clean.write_text("clean\n", encoding="utf-8")
    _git(tree, "add", "clean.txt")
    _git(tree, "commit", "-q", "-m", "a clean file", "--", "clean.txt")
    index = Path(_git(tree, "rev-parse", "--path-format=absolute", "--git-path", "index"))

    def meanwhile() -> None:
        was = index.read_bytes()
        later = clean.stat().st_mtime + 5
        os.utime(clean, (later, later))
        for args in (("status",), ("diff",), ("log", "--oneline")):
            _git(tree, *args)
        assert index.read_bytes() != was, "git status refreshed the index's stat cache"
        (folder / "reviews" / "round-1" / "test.md").write_text("VERDICT: PASS\n", "utf-8")
        with (folder / factory.run_records.COSTS).open("a", encoding="utf-8") as f:
            f.write(json.dumps({"session": "s-t", "role": "test"}) + "\n")
        (folder / "runs" / "tell.md").write_text("Keep the screen.", encoding="utf-8")
        assert _run(capsys, factory.cmd_tell, tree, "008", "direction")[0] == 0

    _review_session(monkeypatch, meanwhile)
    code, out = _review_code(tree, capsys)
    assert code == 0 and "problem" not in out, out
    assert not list((folder / "runs").glob("moved.*")), "nothing moved"


def test_the_check_puts_nothing_back_itself(tmp_path, capsys, monkeypatch) -> None:
    """747 R5: once `agent` returns on R1's stash case, the worktree is as the session left it,
    and the stash list as it was then: the check names the undo and runs none of it."""
    tree = _reviewing(tmp_path)
    seen = _review_session(monkeypatch, lambda: _stash(tree))
    assert _review_code(tree, capsys)[0] == 1
    assert factory.moved_paths(tree, seen["left"], factory.worktree_reading(tree)) == {
        "files": [],
        "index": [],
    }
    assert len(_git(tree, "stash", "list").splitlines()) == 1


def test_a_run_in_flight_needs_no_new_record(tmp_path, capsys) -> None:
    """747 R6: a change folder built before this change, with no moved record and no finished
    mark, reads the same next step and reviewers before any record is written and after
    `verdicts --record` writes its marks."""
    tree = _reviewing(tmp_path)
    folder = _folder(tree)
    _round(tree, 1, code="CHANGES")
    _review(tree, 1, "docs", "VERDICT: PASS")
    (folder / "reviews" / "round-1" / "verified.md").write_text(
        "- KEPT: code: code fix 1\n", encoding="utf-8"
    )
    _build_report(tree, 2)
    assert not list(folder.rglob("moved.*")) and not list(folder.rglob("*.finished"))
    before = _verdicts(tree, capsys)
    assert _run(capsys, factory.cmd_verdicts, tree, "008", before["head"], True)[0] == 0
    assert (folder / "build" / "round-1.finished").is_file()
    after = _verdicts(tree, capsys)
    keys = ("next", "round", "reviewers", "missing", "depth", "problems")
    assert {k: after[k] for k in keys} == {k: before[k] for k in keys}, (before, after)
    assert before["next"] == "review" and before["round"] == 2, before


# ---------------------------------------------------------------- the old code, safely (747)


def _tools(agent: Path) -> list[str]:
    line = next(x for x in agent.read_text(encoding="utf-8").splitlines() if x.startswith("tools:"))
    return [t.strip() for t in line[len("tools:") :].split(",")]


def test_shell_roles_are_every_agent_with_a_shell_that_may_not_edit() -> None:
    """747 R7: `SHELL_ROLES` is every role outside `EDITS_ROLES` whose agent's `tools:` line names
    `Bash` or `PowerShell`, read from the agents' own files."""
    agents = factory.FACTORY_SCRIPT.parents[1] / "agents"
    want = {
        a.stem.removeprefix("reviewer-")
        for a in agents.glob("*.md")
        if {"Bash", "PowerShell"} & set(_tools(a))
    } - set(factory.EDITS_ROLES)
    assert sorted(factory.SHELL_ROLES) == sorted(want), want
    assert set(factory.SHELL_ROLES) == {"arbiter", "code", "behaviour", "docs", "security", "test"}


def test_a_git_command_in_the_old_code_s_folder_leaves_the_worktree_alone(tmp_path) -> None:
    """747 R9: the POSIX command the `before` part gives extracts the base's code into a folder
    with no `.git`, where `git checkout`, `git stash` and `git add -A` each fail as outside a
    repository, and the worktree's files and index are as they were."""
    tree = _reviewing(tmp_path)
    fork = _git(tree, "merge-base", "HEAD", "main")
    part = factory.prompt_part("common", "before", fork=fork)
    [command] = re.findall(r"`(d=\$\(mktemp -d\)[^`]*)`", part)
    first = factory.worktree_reading(tree)
    made = subprocess.run(
        ["sh", "-c", command + ' && printf %s "$d"'], cwd=tree, capture_output=True, text=True,
        check=True,
    )  # fmt: skip
    old = Path(made.stdout)
    assert (old / "README.md").read_text(encoding="utf-8") == "a repo\n", "the base's code"
    assert not (old / ".git").exists()
    for args in (("checkout", "HEAD", "--", "README.md"), ("stash",), ("add", "-A")):
        done = subprocess.run(["git", *args], cwd=old, capture_output=True, text=True)
        assert done.returncode != 0 and "not a git repository" in done.stderr, (args, done)
    now = factory.worktree_reading(tree)
    assert factory.moved_paths(tree, first, now) == {"files": [], "index": []}
