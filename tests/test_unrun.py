"""419: a reviewer that couldn't run its commands for the machine's room. The signal read from its
session's own stream (`unrun_reply()`), the line `command-run` prints that it reads
(`ROOM_LINE`), the vouched note `agent` keeps (`runs/unrun`), and the round that never counts
such a reply as a verdict.
"""

from __future__ import annotations

import json
from contextlib import contextmanager
from pathlib import Path

import pytest
from factory_helpers import (
    FULL,
    NAME,
    _build_report,
    _change,
    _run,
    _verdicts,
    factory,
)

FOLDER = f".sdlc/work/{NAME}"
BUSY = f"{NAME}: the machine's slots stayed short for 300s, so the command didn't run"
SHORT = f"{NAME}: memory stayed short for 300s, so the command didn't run"


def _stream(*results: tuple[str, str, bool | None]) -> str:
    """A session's stream in Claude Code's real shape (`tests/fixtures/stream-bash-calls.jsonl`):
    one Bash `tool_use` and its `tool_result` for each `(command, content, is_error)`."""
    lines = [{"type": "system", "subtype": "init", "session_id": "s-1"}]
    for i, (command, content, error) in enumerate(results):
        use = {"type": "tool_use", "id": f"toolu_{i}", "name": "Bash",
               "input": {"command": command, "description": "x"}}  # fmt: skip
        lines.append({"type": "assistant", "message": {"content": [use]},
                      "parent_tool_use_id": None})  # fmt: skip
        result = {"type": "tool_result", "tool_use_id": f"toolu_{i}", "content": content,
                  "is_error": error}  # fmt: skip
        lines.append({"type": "user", "message": {"content": [result]},
                      "parent_tool_use_id": None})  # fmt: skip
    return "\n".join(json.dumps(line) for line in lines) + "\n"


def _calls(*results: tuple[str, str, bool | None]) -> list[dict]:
    calls = factory.evidence.session_calls(_stream(*results))
    assert calls is not None
    return calls


REFUSED = ("git diff", f"Exit code 75\n{BUSY}", True)
STARVED = ("uv run pytest -q", f"Exit code 75\n{SHORT}", True)
RAN = ("git diff", "diff --git a/x b/x", False)
FAILED = ("uv run pytest -q", "Exit code 1\n1 failed", True)
BARE_75 = ("make", "Exit code 75\nsomething else exited 75", True)
DENIED = (
    "rm -rf build",
    "Permission for this action was denied by the Claude Code auto mode classifier. Reason: x",
    True,
)


# ---------------------------------------------------------------- R5: the signal


@pytest.mark.portable
@pytest.mark.parametrize(
    "results, reply, unrun",
    [
        # (a) every started call refused for room, whatever the reply says.
        ([REFUSED], "VERDICT: PASS\n\nFine.\n", True),
        ([REFUSED, STARVED], "VERDICT: PASS\n", True),
        # A call the harness refused before it ran is no started call.
        ([REFUSED, DENIED], "VERDICT: PASS\n", True),
        # (b) one refused, one ran, and the reply opens `UNRUN:`.
        ([RAN, REFUSED], "UNRUN: uv run pytest -q\n", True),
        # One ran and no `UNRUN:`: read as today.
        ([RAN, REFUSED], "VERDICT: PASS\n", False),
        ([FAILED, REFUSED], "VERDICT: PASS\n", False),
        # An exit 75 without the busy line is the command's own exit.
        ([BARE_75], "VERDICT: PASS\n", False),
        ([BARE_75], "UNRUN: make\n", False),
        # No call at all, or only harness refusals: nothing started, nothing refused for room.
        ([], "UNRUN: everything\n", False),
        ([DENIED], "VERDICT: PASS\n", False),
        # `UNRUN:` with no refusal in the stream: the reply's words alone decide nothing.
        ([RAN], "UNRUN: git diff\n", False),
    ],
)  # fmt: skip
def test_unrun_reply_reads_the_stream(results, reply, unrun) -> None:
    """419 R5: a reply is unrun when every started call was refused for room, or when one was
    and the reply opens `UNRUN:`; a refusal is exit 75 with `command-run`'s busy line."""
    got = factory.unrun_reply(_calls(*results), reply)
    assert bool(got) is unrun, got


@pytest.mark.portable
def test_unrun_reply_says_how_many_were_refused_and_needs_a_stream() -> None:
    """419 R5, R7: the reason counts the refused of the started calls; no stream is never unrun."""
    assert factory.unrun_reply(_calls(REFUSED, STARVED, DENIED), "VERDICT: PASS\n") == (
        "2 of 2 commands refused for room"
    )
    assert factory.unrun_reply(_calls(RAN, REFUSED), "UNRUN: tests\n") == (
        "1 of 2 commands refused for room"
    )
    assert factory.unrun_reply(None, "UNRUN: all\n") is None


POWERSHELL = Path(__file__).resolve().parent / "fixtures" / "stream-powershell-calls.jsonl"


@pytest.mark.portable
def test_unrun_reply_reads_a_captured_powershell_stream() -> None:
    """424: over the captured Windows stream, the exit 75 with the room line is the one refused
    for room, and the call Claude Code never ran is left out of the started calls: 1 of 5."""
    calls = factory.evidence.session_calls(POWERSHELL.read_text(encoding="utf-8"))
    assert factory.unrun_reply(calls, "UNRUN: tests\n") == "1 of 5 commands refused for room"
    assert factory.unrun_reply(calls, "VERDICT: PASS\n") is None


# ---------------------------------------------------------------- R6: one line, one reader


@pytest.mark.parametrize("memory", [False, True])
def test_the_room_line_is_read_by_its_regex(tmp_path, capfd, monkeypatch, memory) -> None:
    """419 R6: what `command-run` prints past its wait, for the slots or for memory, is what
    `ROOM_RE` reads, so the writer and the reader can't drift."""
    root = _change(tmp_path)
    expired = factory.MemoryWaitExpired(300) if memory else factory.SlotWaitExpired(300)

    @contextmanager
    def full(*a, **k):
        raise expired
        yield  # pragma: no cover

    monkeypatch.setattr(factory.machine_pool, "machine_slots", full)
    script = "eval 'true' < /dev/null && pwd -P >| /dev/null"
    code = factory.cmd_command_run(root, NAME, "normal", None, script)
    assert code == factory.COMMAND_BUSY_EXIT
    err = capfd.readouterr().err.strip()
    assert factory.ROOM_RE.search(err), err
    assert ("memory" if memory else "the machine's slots") in err


# ---------------------------------------------------------------- R13: the reply `agent` files


@pytest.mark.portable
def test_holds_takes_an_unrun_reply() -> None:
    """419 R13: a reviewer's reply opening `UNRUN:` holds its answer, so `agent` files it."""
    assert factory.holds("code", "UNRUN: uv run pytest -q, git diff\n\nThe slots stayed short.")
    assert not factory.holds("code", "I'll start with the diff.")
    assert not factory.holds("builder", "UNRUN: everything"), "a reviewer's line alone"


# ---------------------------------------------------------------- R7-R10: the note and the round


def _session(monkeypatch, reply: str, *results: tuple[str, str, bool | None]) -> list[list[str]]:
    """A stand-in `_claude()` replying `reply`, its stream's calls `results`: each argv."""
    seen: list[list[str]] = []
    calls = _calls(*results)

    def run(argv, cwd):
        seen.append(argv)
        return 0, [reply], None, None, calls

    monkeypatch.setattr(factory, "_claude", run)
    return seen


def _unrun_note(root):
    return root / FOLDER / factory.run_records.UNRUN


def _review_all(root, capsys, monkeypatch, reply: str, *results, roles=FULL) -> None:
    """Each of `roles` reviews round 1 through `agent`, its session's calls `results`. An unrun
    reply stops the round as an unread one does, so once one is filed the rest are filed as
    `agent` files them, the reply and its `runs/unrun` line (`_note_unrun()`)."""
    folder = root / FOLDER
    for role in roles:
        if _verdicts(root, capsys)["next"] == "review":
            _session(monkeypatch, reply, *results)
            code, out = _run(capsys, factory.cmd_agent, root, "008", "review", role, None)
            assert code == 0, out
            continue
        target = folder / "reviews" / "round-1" / f"{role}.md"
        target.write_text(reply, encoding="utf-8", newline="\n")
        factory._note_unrun(root, folder, target, factory.unrun_reply(_calls(*results), reply))


PASS = "VERDICT: PASS\n\nEvery requirement has its code.\n\n## Evidence\n\n$ git diff\n"


def test_an_unrun_pass_is_never_counted(tmp_path, capsys, monkeypatch) -> None:
    """419 R7, R8: each reviewer whose every command was refused for room gets a vouched line in
    `runs/unrun`, and its PASS is never counted: the round stops with a `mend` for each, its
    problem naming the reply and the machine's room. A mend whose session ran its commands drops
    its line, and its verdict reads."""
    root = _change(tmp_path)
    folder = root / FOLDER
    _build_report(root, 1)
    _review_all(root, capsys, monkeypatch, PASS, REFUSED, STARVED)
    note = _unrun_note(root)
    lines = note.read_text(encoding="utf-8").splitlines()
    assert lines == [
        f"reviews/round-1/{role}.md: 2 of 2 commands refused for room" for role in FULL
    ], lines
    assert factory.vouched(root, folder, note), "vouched before it was written"
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"]) == ("stop", "mend"), out
    assert sorted(out["mend"]) == sorted(FULL), out
    assert all(factory.UNRUN_MARK in p for p in out["problems"]), out["problems"]
    assert {p.split(":", 1)[0] for p in out["problems"]} == {
        f"reviews/round-1/{role}.md" for role in FULL
    }
    assert out["rounds"][0]["reviews"] == {} and not out["rounds"][0]["complete"]
    # The mend's session ran its commands: its line goes, the rest stay, still vouched.
    _session(monkeypatch, PASS, RAN)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)
    assert code == 0, out
    lines = note.read_text(encoding="utf-8").splitlines()
    assert "reviews/round-1/code.md" not in "".join(lines) and len(lines) == 3, lines
    assert factory.vouched(root, folder, note)
    out = _verdicts(root, capsys)
    assert "code" in out["rounds"][0]["reviews"] and "code" not in out["mend"], out


def test_an_unvouched_unrun_note_is_a_stop(tmp_path, capsys, monkeypatch) -> None:
    """419 R9: a `runs/unrun` the records ledger doesn't vouch for (a line deleted by hand) is a
    stop naming the file, never read as nothing; once the ledger vouched for a version, its words
    say to restore it (`UNRUN_CHANGED`, 421)."""
    root = _change(tmp_path)
    _build_report(root, 1)
    _review_all(root, capsys, monkeypatch, PASS, REFUSED)
    note = _unrun_note(root)
    assert factory.vouched(root, root / FOLDER, note)
    note.write_text("", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"]) == ("stop", "rerun"), out
    assert factory.run_records.UNRUN_CHANGED in out["problems"], out


def test_a_reviewer_that_ran_one_command_reads_as_today(tmp_path, capsys, monkeypatch) -> None:
    """419 R10: a session with one call refused for room and one that ran, its reply a PASS with
    no `UNRUN:` line, is counted as PASS, and leaves no line in `runs/unrun`."""
    root = _change(tmp_path)
    _build_report(root, 1)
    _review_all(root, capsys, monkeypatch, PASS, RAN, REFUSED)
    note = _unrun_note(root)
    assert not note.exists() or note.read_text(encoding="utf-8") == ""
    assert _verdicts(root, capsys)["next"] == "approve"


def test_an_unrun_line_without_a_refusal_is_no_verdict(tmp_path, capsys, monkeypatch) -> None:
    """419 R13: a reply opening `UNRUN:` whose session the stream doesn't show refused is filed,
    and read as a reply with no verdict: today's `no-verdict` mend."""
    root = _change(tmp_path)
    folder = root / FOLDER
    _build_report(root, 1)
    _review_all(root, capsys, monkeypatch, PASS, RAN, roles=FULL[1:])
    said = "UNRUN: uv run pytest -q\n\nThe tests wouldn't start."
    _session(monkeypatch, said, RAN)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    assert code == 0, out
    reply = folder / "reviews" / "round-1" / "code.md"
    assert reply.read_text(encoding="utf-8").startswith("UNRUN:")
    out = _verdicts(root, capsys)
    assert (out["way"], out["mend"]) == ("mend", ["code"]), out
    assert out["problems"] == [factory._no_verdict(1, "code")], out
    seen = _session(monkeypatch, PASS, RAN)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)
    assert code == 0, out
    fork = factory._git(root, "merge-base", "HEAD", "main")
    before = factory.prompt_part("common", "before", fork=fork)  # 747 R8: a shell role's, last
    told = factory.prompt_part("mend", "no-verdict") + "\n\n" + before
    assert seen[0][seen[0].index("-p") + 1] == told


# ---------------------------------------------------------------- 421: guarded and shown


def _noted(root):
    """Change 008 with a vouched `runs/unrun` listing its code reviewer's round-1 reply."""
    folder = root / FOLDER
    target = folder / "reviews" / "round-1" / "code.md"
    factory._note_unrun(root, folder, target, "1 of 1 commands refused for room")
    note = _unrun_note(root)
    assert factory.vouched(root, folder, note)
    return folder, note


@pytest.mark.parametrize("how", ["delete", "edit"])
def test_a_builder_that_deletes_or_edits_the_unrun_note_is_stopped(
    tmp_path, capsys, monkeypatch, how
) -> None:
    """421 (2026-12-17-15): `runs/unrun` is watched as `runs/unrecorded` is: a builder session
    that deletes or edits it is a `runs/edited.md` stop, and the landing lists it as a record."""
    root = _change(tmp_path)
    folder, note = _noted(root)

    def edit():
        if how == "delete":
            note.unlink()
        else:
            note.write_text("", encoding="utf-8")

    def run(argv, cwd):
        edit()
        return 0, ["Built it.\n\n## Evidence\n"], None, None

    monkeypatch.setattr(factory, "_claude", run)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 1 and factory.run_records.UNRUN.as_posix() in out["problem"], out
    assert factory.run_records.UNRUN.as_posix() in factory.WATCHED
    assert factory.run_records.UNRUN.as_posix() in factory.RECORD_GLOBS
    record = (folder / factory.EDITED).read_text(encoding="utf-8")
    assert f"EDITED: {factory.run_records.UNRUN.as_posix()}" in record, record
    assert _verdicts(root, capsys)["next"] == "stop"


def test_an_unvouched_unrun_note_is_a_forged_record_at_landing(tmp_path) -> None:
    """421: the landing's own-records list holds `runs/unrun`, so one the script didn't write is
    refused there as `runs/unrecorded` is."""
    root = _change(tmp_path)
    folder, note = _noted(root)
    assert factory.landing.forged_records(root, folder) == []
    note.write_text("reviews/round-1/test.md: 1 of 1 commands refused for room\n", "utf-8")
    assert factory.landing.forged_records(root, folder) == [factory.run_records.UNRUN.as_posix()]


def test_a_vouched_unrun_note_gone_is_forged(tmp_path, capsys, monkeypatch) -> None:
    """421 (nit 2026-12-17-17): a `runs/unrun` the ledger vouched for, deleted later, is a stop
    (`UNRUN_CHANGED`), as an edited one is, never read as no note; another reply's note can't
    clear it. A change that never had a note reads none."""
    root = _change(tmp_path)
    _build_report(root, 1)
    assert factory.unrun_replies(root, root / FOLDER) == ({}, None)
    _review_all(root, capsys, monkeypatch, PASS, REFUSED)
    note = _unrun_note(root)
    note.unlink()
    assert factory.unrun_replies(root, root / FOLDER) == ({}, factory.run_records.UNRUN_CHANGED)
    out = _verdicts(root, capsys)
    assert out["next"] == "stop" and factory.run_records.UNRUN_CHANGED in out["problems"], out
    # The test reviewer's line alone: a note no earlier version was, so only its vouch could pass.
    target = root / FOLDER / "reviews" / "round-1" / "test.md"
    factory._note_unrun(root, root / FOLDER, target, None)
    assert not note.exists(), "nothing to note, nothing written"
    factory._note_unrun(root, root / FOLDER, target, "1 of 1 commands refused for room")
    assert factory.unrun_replies(root, root / FOLDER)[1] == factory.run_records.UNRUN_CHANGED


@pytest.mark.parametrize("how", ["delete", "edit"])
def test_the_changed_note_stop_clears_by_its_own_remedy(tmp_path, capsys, monkeypatch, how) -> None:
    """421 (round 1, C1, C2): a vouched note a builder session deleted or edited is a stop whose
    words say to restore the version the script wrote from the copy `runs/edited.md` names;
    removing it doesn't clear the stop, and restoring that copy does."""
    root = _change(tmp_path)
    folder, note = _noted(root)
    was = note.read_text(encoding="utf-8")

    def run(argv, cwd):
        note.unlink() if how == "delete" else note.write_text("", encoding="utf-8")
        return 0, ["Built it.\n\n## Evidence\n"], None, None

    monkeypatch.setattr(factory, "_claude", run)
    assert _run(capsys, factory.cmd_agent, root, "008", "build", None, None)[0] == 1
    assert factory.unrun_replies(root, folder)[1] == factory.run_records.UNRUN_CHANGED
    assert "restore the version the script wrote" in factory.run_records.UNRUN_CHANGED
    record = (folder / factory.EDITED).read_text(encoding="utf-8")
    copy_line = next(ln for ln in record.splitlines() if ln.startswith("COPY: "))
    copy = folder / copy_line.removeprefix("COPY: ").strip()
    assert copy.name.startswith(f"{factory.run_records.UNRUN.name}.") and copy.name.endswith(
        ".before"
    ), copy
    note.unlink(missing_ok=True)
    assert factory.unrun_replies(root, folder)[1] == factory.run_records.UNRUN_CHANGED, (
        "removing won't do"
    )
    note.write_text(copy.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    assert note.read_text(encoding="utf-8") == was
    assert factory.unrun_replies(root, folder) == (
        {"reviews/round-1/code.md": "1 of 1 commands refused for room"},
        None,
    ), "the restored version is the script's"


def test_a_never_vouched_note_clears_by_removing_it(tmp_path) -> None:
    """421 (round 1, C2): a note the ledger never vouched for keeps `UNRUN_FORGED`, whose way out,
    removing it, clears the stop."""
    root = _change(tmp_path)
    folder = root / FOLDER
    note = _unrun_note(root)
    note.parent.mkdir(parents=True, exist_ok=True)
    note.write_text("reviews/round-1/code.md: 1 of 1 commands refused for room\n", "utf-8")
    assert factory.unrun_replies(root, folder)[1] == factory.run_records.UNRUN_FORGED
    assert "remove it" in factory.run_records.UNRUN_FORGED
    note.unlink()
    assert factory.unrun_replies(root, folder) == ({}, None)


def _records():
    from factory_helpers import ROOT, _load

    return _load("run_records_unrun", ROOT / "scripts" / "run_records.py")


def test_the_board_shows_an_unrun_reply_as_unrun(tmp_path, capsys, monkeypatch) -> None:
    """421 (2026-12-17-16): `card_reading()` reads the vouched `runs/unrun`, so each reply it
    lists shows as `UNRUN` in the board's rounds, never its PASS; a note edited after the ledger
    vouched for it shows the same and adds `UNRUN_CHANGED` to the card's problems, as one deleted
    does (round 1's nit), and one never vouched adds `UNRUN_FORGED`, as `verdicts` says each."""
    records = _records()
    root = _change(tmp_path)
    folder = root / FOLDER
    _build_report(root, 1)
    _review_all(root, capsys, monkeypatch, PASS, REFUSED, roles=FULL[:1])
    _review_all(root, capsys, monkeypatch, PASS, RAN, roles=FULL[1:])
    ledger = factory._slot_dir(root) / factory.run_records.RECORDS_LEDGER
    problems: list[str] = []
    card = records.card_reading(folder, problems, ledger)
    reviews = card["rounds"][0]["reviews"]
    assert reviews["code"]["verdict"] == "UNRUN", reviews
    assert {reviews[r]["verdict"] for r in FULL[1:]} == {"PASS"}, reviews
    assert problems == [], problems
    note = _unrun_note(root)
    note.write_text(note.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    problems = []
    card = records.card_reading(folder, problems, ledger)
    assert card["rounds"][0]["reviews"]["code"]["verdict"] == "UNRUN"
    assert problems == [records.UNRUN_CHANGED], problems
    assert factory.unrun_replies(root, folder)[1] == records.UNRUN_CHANGED
    note.unlink()
    problems = []
    records.card_reading(folder, problems, ledger)
    assert problems == [records.UNRUN_CHANGED], "a deleted note warns as verdicts stops"
    assert factory.unrun_replies(root, folder)[1] == records.UNRUN_CHANGED

    other = _change(tmp_path / "never")
    note = _unrun_note(other)
    note.parent.mkdir(parents=True, exist_ok=True)
    note.write_text("reviews/round-1/code.md: 1 of 1 commands refused for room\n", "utf-8")
    ledger = factory._slot_dir(other) / factory.run_records.RECORDS_LEDGER
    problems = []
    records.card_reading(other / FOLDER, problems, ledger)
    assert problems == [records.UNRUN_FORGED], problems


# ---------------------------------------------------------------- 468: memory held outside


OUTSIDE = (
    f"{NAME}: memory held outside the factory stayed short for 300s, so the command didn't run"
)
OUTSIDE_CALL = ("uv run pytest -q", f"Exit code 75\n{OUTSIDE}", True)
GB = 2**30
OUTSIDE_READING = {
    "pressure": True, "mem_wanted": 18 * GB, "mem_has": 16 * GB, "mem_own": GB,
    "mem_outside": {"name": "examplecached", "bytes": 8 * GB},
}  # fmt: skip


@pytest.mark.parametrize(
    "reading, what",
    [
        (OUTSIDE_READING, "memory held outside the factory"),
        ({**OUTSIDE_READING, "mem_own": 10 * GB}, "memory"),
        (None, "memory"),
    ],
)
def test_command_run_names_memory_held_outside(tmp_path, capfd, monkeypatch, reading, what) -> None:
    """468 R11: a memory wait that runs out with its last reading outside the factory's own names
    it, `ROOM_WHAT`'s third value; otherwise `memory`, as before. The exit stays 75 and
    `ROOM_RE` reads every one."""
    root = _change(tmp_path)

    @contextmanager
    def full(*a, **k):
        raise factory.MemoryWaitExpired(300, reading)
        yield  # pragma: no cover

    monkeypatch.setattr(factory.machine_pool, "machine_slots", full)
    script = "eval 'true' < /dev/null && pwd -P >| /dev/null"
    code = factory.cmd_command_run(root, NAME, "normal", None, script)
    assert code == factory.COMMAND_BUSY_EXIT
    err = capfd.readouterr().err.strip()
    assert err == f"{NAME}: {what} stayed short for 300s, so the command didn't run", err
    assert factory.ROOM_RE.search(err) and factory._refused_for_room({"exit": 75, "output": err})
    assert factory.ROOM_WHAT == ("the machine's slots", "memory", "memory held outside the factory")


def test_the_wait_keeps_its_last_reading_for_the_line(tmp_path, monkeypatch) -> None:
    """468 R11: `machine_slots()`' memory wait gives up carrying the last reading it took."""
    root = _change(tmp_path)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.2)
    monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
    monkeypatch.setattr(factory.machine_pool, "memory_pressure", lambda: True)
    monkeypatch.setattr(
        factory.machine_pool,
        "memory_figures",
        lambda: {"wanted": 18 * GB, "has": 16 * GB, "parts": {}, "critical": False},
    )
    monkeypatch.setattr(
        factory.machine_pool,
        "process_list",
        lambda: [{"pid": 300, "ppid": 1, "bytes": 8 * GB, "name": "examplecached"}],
    )
    with (
        pytest.raises(factory.MemoryWaitExpired) as e,
        factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(4), NAME, "agent"),
    ):
        raise AssertionError("it ran under memory pressure")
    assert e.value.reading["mem_outside"]["name"] == "examplecached", e.value.reading
    assert factory.machine_pool.outside_pressure(e.value.reading)


@pytest.mark.portable
@pytest.mark.parametrize(
    "results, marked",
    [
        ([OUTSIDE_CALL, OUTSIDE_CALL], True),
        ([OUTSIDE_CALL, REFUSED], False),
        ([OUTSIDE_CALL, STARVED], False),
        # A 75 with no line is no refusal: no reason at all, so no mark.
        ([BARE_75], None),
    ],
)
def test_unrun_reply_marks_memory_held_outside(results, marked) -> None:
    """468 R12: every call refused for room carrying the outside line marks the reason
    (`OUTSIDE_MARK`); any other mix is today's reason, word for word."""
    got = factory.unrun_reply(_calls(*results), "UNRUN: tests\n")
    want = f"{len(results)} of {len(results)} commands refused for room"
    if marked is None:
        assert got is None, got
    else:
        assert got == (f"{want}, {factory.OUTSIDE_MARK}" if marked else want), got
    assert factory.OUTSIDE_MARK == "memory held outside the factory"


def test_an_outside_unrun_reply_gets_one_fresh_review(tmp_path, capsys, monkeypatch) -> None:
    """468 R13: a reviewer unrun by memory held outside spends no mend: `verdicts` names `review`
    with the role missing, the review appends `<role> 1 outside` to `runs/mended` and files its
    reply over the unrun one; a second outside-unrun reply is today's mend. No reader counts the
    line as a mend or a reask."""
    root = _change(tmp_path)
    folder = root / FOLDER
    _build_report(root, 1)
    _review_all(root, capsys, monkeypatch, PASS, RAN, roles=FULL[1:])
    _session(monkeypatch, PASS, OUTSIDE_CALL)
    assert _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)[0] == 0
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["missing"]) == ("review", 1, ["code"]), out["problems"]
    assert out["problems"] == [] and out["mend"] == [], out
    # The fresh review is unrun by the same pressure again: the line is there, and it is a mend.
    _session(monkeypatch, PASS, OUTSIDE_CALL)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    assert code == 0, out
    mended = folder / factory.run_records.MENDED
    assert mended.read_text(encoding="utf-8") == "code 1 outside\n"
    assert factory.mended(folder) == set() and factory.reasked(folder) == set()
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["code"]), out
    # The mend runs: its commands run, and the round reads.
    _session(monkeypatch, PASS, RAN)
    assert _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)[0] == 0
    assert mended.read_text(encoding="utf-8") == "code 1 outside\ncode 1\n"
    assert _verdicts(root, capsys)["next"] == "approve"


def test_a_failed_fresh_review_takes_its_line_back(tmp_path, capsys, monkeypatch) -> None:
    """468 R13: a fresh review whose session fails removes its `outside` line again, so the rerun
    is still owed."""
    root = _change(tmp_path)
    folder = root / FOLDER
    _build_report(root, 1)
    _review_all(root, capsys, monkeypatch, PASS, RAN, roles=FULL[1:])
    _session(monkeypatch, PASS, OUTSIDE_CALL)
    _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "claude exited 1", None))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    assert code == 1, out
    assert (folder / factory.run_records.MENDED).read_text(encoding="utf-8") == ""
    assert _verdicts(root, capsys)["missing"] == ["code"]


def test_an_unrun_reply_not_outside_is_still_a_mend(tmp_path, capsys, monkeypatch) -> None:
    """468 R13: a reply unrun for slots, or for memory the factory holds, is today's mend."""
    root = _change(tmp_path)
    _build_report(root, 1)
    _review_all(root, capsys, monkeypatch, PASS, RAN, roles=FULL[1:])
    _session(monkeypatch, PASS, OUTSIDE_CALL, REFUSED)
    _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["code"]), out
