"""419: a reviewer that couldn't run its commands for the machine's room. The signal read from its
session's own stream (`unrun_reply()`), the line `command-run` prints that it reads
(`ROOM_LINE`), the vouched note `agent` keeps (`runs/unrun`), and the round that never counts
such a reply as a verdict.
"""

from __future__ import annotations

import json
from contextlib import contextmanager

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

    monkeypatch.setattr(factory, "machine_slots", full)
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
    return root / FOLDER / factory.UNRUN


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
    stop naming the file, never read as nothing."""
    root = _change(tmp_path)
    _build_report(root, 1)
    _review_all(root, capsys, monkeypatch, PASS, REFUSED)
    note = _unrun_note(root)
    assert factory.vouched(root, root / FOLDER, note)
    note.write_text("", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"]) == ("stop", "rerun"), out
    assert factory.UNRUN_FORGED in out["problems"], out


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
    assert seen[0][seen[0].index("-p") + 1] == factory.prompt_part("mend", "no-verdict")
