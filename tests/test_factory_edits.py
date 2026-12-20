"""276: a run stops when an agent that edits (the builder, the resolver) changes `decisions.md`
or `spec.md` in its own session: the person's answers and the approved spec are theirs alone.

Each session is a stand-in for `_claude()`, never the `claude` fixture, whose shebang script
Windows can't run (214). `factory.py` is loaded by path, once, in `factory_helpers.py`.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

import pytest
from factory_helpers import NAME, _build_report, _change, _git, _round, _run, _verdicts, factory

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
