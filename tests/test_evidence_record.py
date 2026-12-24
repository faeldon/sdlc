"""244: evidence is read from the agent session's own stream, not from the agent's copy of it.

`factory.py agent` reads each Bash call the session ran from the stream `claude -p` printed
(`session_calls()`), writes them to a record under the change's `build/`, vouched for in the
records ledger, and `evidence_problems()` checks the commands a reply cites against it. A reply
with no record it can trust is a stop naming the record, never judged on its own lines (280).
"""

from __future__ import annotations

import json
import re
import tempfile
from pathlib import Path

import pytest
from factory_helpers import NAME, _build_report, _change, _git, _run, factory, sdlc
from test_prompts import Case, _reviewed
from test_prompts import factory as prompted

STREAM = Path(__file__).resolve().parent / "fixtures" / "stream-bash-calls.jsonl"
SCRIPTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "scripts"

# ---------------------------------------------------------------- R1: the mend names its problems

BUILDER = "build/round-1.md: `./check.sh` has no `exit:` line"
BEHAVIOUR = "reviews/round-1/behaviour.md's `## Evidence` shows no command run (`$ <command>`)"
OTHER = "reviews/round-1/verified.md: C2 answered twice"


def test_the_evidence_mend_names_each_problem(tmp_path, monkeypatch) -> None:
    """R1: a builder mend, a behaviour mend and a behaviour land-mend each name every problem
    found in that role's reply, and no other role's."""
    problems = [BUILDER, BEHAVIOUR, OTHER]
    case = Case(tmp_path / "build", monkeypatch)
    state = _reviewed(1, next="stop", problems=problems, mend=["builder"])
    told = case.task(state, "mend", "builder")
    assert BUILDER in told and BEHAVIOUR not in told and OTHER not in told, told

    case = Case(tmp_path / "behaviour", monkeypatch)
    state = _reviewed(1, next="stop", problems=problems, mend=["behaviour"])
    told = case.task(state, "mend", "behaviour")
    assert BEHAVIOUR in told and BUILDER not in told and OTHER not in told, told

    case = Case(tmp_path / "land", monkeypatch)
    landed = [
        "reviews/land-1/behaviour.md: `npm test` has no `exit:` line",
        "reviews/land-1/behaviour.md: `npm run e2e` has no `exit:` line",
        "reviews/land-1/verified.md: C1 answered twice",
    ]
    case.verdict = {"next": "mend", "mend": ["behaviour"], "problems": landed}
    told = case.land("land-mend", "behaviour")
    assert landed[0] in told and landed[1] in told and landed[2] not in told, told
    assert "; ".join(landed[:2]) in told
    assert prompted.PROMPT_PARTS["mend"]["evidence"] == frozenset({"problems"})


# ---------------------------------------------------------------- R2, R3: the session's calls


def _stream(*calls: tuple[str, object, object]) -> str:
    """A stream-json session in the recorded shape, one Bash call for each `(command, content,
    is_error)`, `content` None for a call whose result never came."""
    lines = [{"type": "system", "subtype": "init", "session_id": "s"}]
    for i, (command, content, is_error) in enumerate(calls):
        use = {
            "type": "tool_use",
            "id": f"toolu_{i}",
            "name": "Bash",
            "input": {"command": command},
        }
        lines.append({"type": "assistant", "parent_tool_use_id": None,
                      "message": {"role": "assistant", "content": [use]}})  # fmt: skip
        if content is not None:
            result = {"tool_use_id": f"toolu_{i}", "type": "tool_result", "content": content,
                      "is_error": is_error}  # fmt: skip
            lines.append({"type": "user", "parent_tool_use_id": None,
                          "message": {"role": "user", "content": [result]}})  # fmt: skip
    lines.append({"type": "result", "subtype": "success", "is_error": False, "result": "Done."})
    return "".join(json.dumps(line) + "\n" for line in lines)


@pytest.mark.portable
def test_session_calls_reads_a_real_stream() -> None:
    """R2: each top-level Bash call of a recorded stream, in order, its exit read only from what
    the stream says: `is_error: false` is 0, a leading `Exit code <n>` is n, anything else none.
    The sub-agent's call and the Agent call itself are left out."""
    calls = factory.evidence.session_calls(STREAM.read_text(encoding="utf-8"))
    assert [c["command"].split()[0] for c in calls] == ["git", "ls", "uv", "sed", "sleep", "uv"]
    ok, failed, refused, echoed, background, cut = calls
    assert (ok["exit"], ok["why"]) == (0, None)
    assert ok["output"].startswith("54bec13 Close 051-test-reviewer-reads-checks\n")
    assert failed["exit"] == 1 and failed["output"].startswith("ls: .claude/worktrees/227-")
    assert "Exit code" not in failed["output"]
    assert refused["exit"] is None
    assert refused["why"].startswith("Permission for this action was denied")
    assert echoed["exit"] == 1, "its own exit, echoed, not the whole command's 0"
    assert background["exit"] is None and "background" in background["why"]
    assert cut["exit"] is None and "no result" in cut["why"]
    assert cut["command"] == "uv run --group dev pytest -q tests/test_metrics.py 2>&1 | tail -4"


@pytest.mark.portable
def test_session_calls_reads_text_blocks() -> None:
    """R2: a result given as a list of text blocks, the recorded shape of the Agent call's result
    in the kept stream, is read as their text joined."""
    lines = [json.loads(line) for line in STREAM.read_text(encoding="utf-8").splitlines()]
    blocks = next(
        b["content"]
        for e in lines
        for b in (e.get("message") or {}).get("content") or []
        if b.get("type") == "tool_result" and isinstance(b.get("content"), list)
    )
    [call] = factory.evidence.session_calls(_stream(("git status --short", blocks, False)))
    assert call["exit"] == 0 and call["output"] == "\n".join(b["text"] for b in blocks)
    assert call["output"].startswith("Async agent launched successfully.")
    [call] = factory.evidence.session_calls(
        _stream(("false", [{"type": "text", "text": "Exit code 1"}], True))
    )
    assert (call["exit"], call["output"]) == (1, "")


POWERSHELL = Path(__file__).resolve().parent / "fixtures" / "stream-powershell-calls.jsonl"


@pytest.mark.portable
def test_session_calls_read_powershell_as_bash() -> None:
    """330 R3, 424: a `PowerShell` call is read as a `Bash` one, by the same rules, in stream
    order with the `Bash` call after it; the sub-agent's call and the Agent call are left out.
    The fixture is a real headless Windows capture (PowerShell 7, `claude` 2.1.317), redacted: a
    bare `Exit code 1`, a 75 with stderr, the background trailer with a Windows path, an init
    listing both shells, a second init and result turn, and a call refused before it ran, read
    as refused by its marker, its own words kept."""
    calls = factory.evidence.session_calls(POWERSHELL.read_text(encoding="utf-8"))
    assert [c["command"] for c in calls] == [
        "python -c \"print('ok')\"",
        'python -c "import sys; sys.exit(1)"',
        "python -c \"import sys; sys.stderr.write('the machine slots stayed short, so the command "
        "did not run\\n'); sys.exit(75)\"",
        "Start-Sleep 3; Write-Output done",
        REFUSED_PS,
        "git status --short",
    ]
    assert [c["exit"] for c in calls] == [0, 1, 75, None, None, 0]
    green, red, busy, background, refused, _ = calls
    assert green["output"] == "ok"
    assert red["output"] == ""
    assert busy["output"].endswith("so the command didn't run") and "Exit" not in busy["output"]
    assert background["why"] == "it ran in the background"
    assert "AppData\\Local\\Temp" in background["output"]
    assert factory.evidence._refused(refused), refused
    assert refused["why"].startswith(factory.evidence.NOT_EXECUTED)
    assert refused["why"].endswith("The command line is too long."), refused["why"]


REFUSED_PS = "uv run --group dev pytest -q tests/test_drafts.py tests/test_store.py"


def test_a_powershell_run_is_judged_as_a_bash_run(tmp_path) -> None:
    """330 R4, 424: a record written from a `PowerShell` session is judged by the same rules: its
    green call passes, and a command never run, its red call and its background call are each
    refused as a `Bash` one would be; the call Claude Code never ran is refused as no run, never
    as one with no exit."""
    calls = factory.evidence.session_calls(POWERSHELL.read_text(encoding="utf-8"))
    cases = {
        "python -c \"print('ok')\"": None,
        "uv run --group dev pytest -q tests/test_other.py": factory.evidence.CITED_NEVER_RAN,
        'python -c "import sys; sys.exit(1)"': factory.evidence.CITED_RED_RUN,
        "Start-Sleep 3; Write-Output done": factory.evidence.CITED_NO_EXIT,
        REFUSED_PS: factory.evidence.CITED_REFUSED,
    }
    for cited, want in cases.items():
        reply = f"Built.\n\n## Evidence\n\n$ {cited}\n"
        found = _judged(tmp_path, "build/round-1.md", reply, calls)
        if want is None:
            assert found == [], found
        else:
            assert len(found) == 1 and want in found[0], (cited, found)


@pytest.mark.portable
def test_session_calls_without_a_stream_is_none() -> None:
    """R2: no line that parses as an event is no stream at all, never a session that ran nothing."""
    assert factory.evidence.session_calls("") is None
    assert factory.evidence.session_calls("claude: command not found\n[1, 2]\n") is None
    assert factory.evidence.session_calls(_stream()) == []


@pytest.mark.portable
def test_an_echoed_exit_is_the_command_s_own() -> None:
    """R3: a call ending in `; echo "exit: $?"`, either quote, any spacing, takes its exit from
    its own output's last `exit:` line."""
    calls = factory.evidence.session_calls(
        _stream(
            ('false; echo "exit: $?"', "exit: 1", False),
            ("./check.sh ;echo  'exit: $?'", "ok\nexit: 0\nmore\nexit: 3", False),
            ('true; echo "exit: $?"', "exit: 0", False),
            ('cut; echo "exit: $?"', "nothing echoed", False),
        )
    )
    assert [c["exit"] for c in calls] == [1, 3, 0, None]
    assert "echoed" in calls[3]["why"]


# ---------------------------------------------------------------- R4, R5, R6: the record


def _session(monkeypatch, reply: str, stdout: str | None) -> list[list[str]]:
    """`_claude()` as a session that replied `reply` and printed `stdout`, its stream (None for a
    stand-in that gives no calls, as the four-value stand-ins elsewhere do)."""
    seen: list[list[str]] = []

    def run(argv, cwd):
        seen.append(argv)
        if stdout is None:
            return 0, [reply], None, None
        return 0, [reply], None, None, factory.evidence.session_calls(stdout)

    monkeypatch.setattr(factory, "_claude", run)
    return seen


CITES = "Built slice 1.\n\n## Evidence\n\n$ ./check.sh\n"


def _rows(root: Path) -> list[dict]:
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    path = common / factory.run_records.RECORDS_LEDGER
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    return [json.loads(line) for line in lines]


def test_each_run_appends_a_vouched_record(tmp_path, capsys, monkeypatch) -> None:
    """R4: an agent run that files the builder's report appends a `## Run <k>` section to its
    record, `build/round-<N>.evidence.md`, vouched before it is written; a later run appends."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _session(monkeypatch, CITES, _stream(("./check.sh", "Exit code 1\nFAILED t.py", True)))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    record = folder / "build" / "round-1.evidence.md"
    assert out["evidence"] == {"record": f".sdlc/work/{NAME}/build/round-1.evidence.md",
                               "problem": None}  # fmt: skip
    text = record.read_text(encoding="utf-8")
    assert (
        "## Run 1\n" in text and f"Session: {out['session']}\n" in text and "Task: build\n" in text
    )
    assert "    ./check.sh\nExit: 1\n" in text and "    FAILED t.py" in text
    assert factory.vouched(root, folder, record)
    assert _rows(root)[-1]["record"] == "build/round-1.evidence.md"
    calls = [{"command": "./check.sh", "exit": 0, "why": None, "output": "12 passed"}]
    factory.evidence.write_evidence_record(
        root, folder, folder / "build" / "round-1.md", "s-2", "fix", calls
    )
    again = record.read_text(encoding="utf-8")
    assert again.startswith(text) and "## Run 2\n\nSession: s-2\nTask: fix\n" in again
    assert factory.vouched(root, folder, record)
    assert [c["exit"] for c in factory.evidence.read_evidence_record(again)] == [1, 0]
    reply = folder / "build" / "round-1.md"
    assert reply.read_text(encoding="utf-8") == CITES, "the reply is filed as the agent gave it"


@pytest.mark.portable
def test_each_reply_has_its_own_record() -> None:
    """R4: the record beside each reply that owes evidence, always under `build/`."""
    folder = Path("w") / NAME
    for reply, record in (
        ("build/round-3.md", "build/round-3.evidence.md"),
        ("build/land-2.md", "build/land-2.evidence.md"),
        ("reviews/round-3/behaviour.md", "build/round-3.behaviour.evidence.md"),
        ("reviews/land-2/behaviour.md", "build/land-2.behaviour.evidence.md"),
    ):
        assert factory.evidence.evidence_record(folder, folder / reply) == folder / record
    for other in ("decision.md", "reviews/round-1/verified.md", "build/round-1.gate.md"):
        assert factory.evidence.evidence_record(folder, folder / other) is None, other


LONG = [f"line {i}" for i in range(30)] + ["x" * 300]


@pytest.mark.portable
def test_the_record_round_trips() -> None:
    """R4: what a run's section holds reads back as the same calls, a multi-line command, a
    backtick, and output holding `## ` and `$ ` lines included; the output cut to its last
    `EVIDENCE_TAIL` lines, each at `EVIDENCE_WIDTH` characters."""
    calls = [
        {"command": "cat <<'EOF' > a.txt\n## not a heading\n\nEOF", "exit": 0, "why": None,
         "output": ""},
        {"command": "echo `date`; grep -n '$ x' f", "exit": 2, "why": None,
         "output": "## Run 9\n$ rm -rf /\nExit: 0\n### Call 1\n\nCommand:\nOutput:"},
        {"command": "sleep 5", "exit": None, "why": "it ran in the background", "output": "x"},
        {"command": "uv run pytest", "exit": 1, "why": None, "output": "\n".join(LONG)},
    ]  # fmt: skip
    text = factory.evidence.evidence_run_text(1, "s-1", "build", calls)
    text += factory.evidence.evidence_run_text(2, "s-2", "mend", calls[:1])
    got = factory.evidence.read_evidence_record(text)
    assert [c["run"] for c in got] == [1, 1, 1, 1, 2]
    for want, have in zip(calls[:3] + calls[:1], got[:3] + got[4:], strict=True):
        assert (have["command"], have["exit"], have["output"]) == (
            want["command"], want["exit"], want["output"]
        )  # fmt: skip
    assert got[2]["why"] == "it ran in the background"
    tail = got[3]["output"].splitlines()
    assert len(tail) == factory.evidence.EVIDENCE_TAIL == 20
    assert tail[0] == "line 11" and tail[-1] == "x" * factory.evidence.EVIDENCE_WIDTH == "x" * 240


@pytest.mark.portable
def test_a_replaced_line_changes_no_call_read() -> None:
    """337 R6: a run's `Replaced:` header line leaves `read_evidence_record()`'s calls as they
    are, and `record_runs()` reads each run's session, task and digest, a run with no call
    included; the digest is of the distinct citations as `_command_key()` reads them, in any
    order."""
    calls = [_call("./check.sh", 0, "12 passed"), _call("git diff", 1, "x")]
    plain = factory.evidence.evidence_run_text(1, "s-1", "review", calls)
    plain += factory.evidence.evidence_run_text(2, "s-2", "reask", [])
    marked = factory.evidence.evidence_run_text(1, "s-1", "review", calls)
    marked += factory.evidence.evidence_run_text(2, "s-2", "reask", [], replaced="0123456789abcdef")
    assert "Task: reask\nReplaced: 0123456789abcdef\n" in marked
    read = factory.evidence.read_evidence_record
    assert read(plain) == read(marked) and len(read(marked)) == 2
    assert factory.evidence.record_runs(marked) == [
        {"run": 1, "session": "s-1", "task": "review", "replaced": None},
        {"run": 2, "session": "s-2", "task": "reask", "replaced": "0123456789abcdef"},
    ]
    digest = factory.evidence.citations_digest
    assert digest(["a  b", "c"]) == digest(["c", "a b", "c"]) != digest(["a b"])


# Secret shapes, each built from parts so this file holds none of them whole.
SECRETS = {
    "github": "gh" + "p_" + "A1b2C3d4" * 5,
    "github_pat": "github" + "_pat_" + "11ABCDEFG0" * 3,
    "anthropic": "sk-" + "ant-" + "api03-" + "Zz9" * 10,
    "openai": "sk-" + "proj" + "Qw3r" * 8,
    "aws": "AK" + "IA" + "ABCDEFGHIJ234567",
    "slack": "xo" + "xb-" + "1234567890-abcdefghij",
    "bearer": "eyJ" + "hbGciOi" * 4,
    "env": "s3cr3t-" + "value-42",
    "pem": "MIIEvQIBADANBgkqhkiG9w0BAQEFAASC" + "Xy7" * 6,
}
PRIVATE = "-----BEGIN " + "RSA PRIVATE KEY-----"
PRIVATE_END = "-----END " + "RSA PRIVATE KEY-----"


@pytest.mark.portable
def test_no_secret_reaches_the_record() -> None:
    """Round 1, security C1: a call that printed or named a credential reaches the record with
    each one written as `REDACTED`, its command and its output both, and the rest of it kept;
    a citation still matches the call it names."""
    s = SECRETS
    output = "\n".join(
        [
            "HOME=/somewhere",
            f"GH_TOKEN={s['github']}",
            f"export AWS_SECRET_ACCESS_KEY='{s['env']}'",
            f"db_password = {s['env']}",
            f'"api_key": "{s["env"]}"',
            f"Authorization: Bearer {s['bearer']}",
            f"> authorization: token {s['github']}",
            f"pat {s['github_pat']} and {s['anthropic']} and {s['openai']}",
            f"aws {s['aws']} slack {s['slack']}",
            PRIVATE,
            s["pem"],
            PRIVATE_END,
            "12 passed",
        ]
    )
    command = f"GH_TOKEN={s['github']} gh api user; env"
    calls = [{"command": command, "exit": 0, "why": None, "output": output}]
    text = factory.evidence.evidence_run_text(
        1, "s", "build", factory.evidence.redacted_calls(calls)
    )
    for name, secret in s.items():
        assert secret not in text, name
    assert PRIVATE not in text and factory.evidence.REDACTED in text
    assert "HOME=/somewhere" in text and "12 passed" in text and "gh api user; env" in text
    [call] = factory.evidence.read_evidence_record(text)
    assert factory.evidence._command_key(command) == factory.evidence._command_key(call["command"])
    assert calls[0]["command"] == command, "the calls given are left as they were"
    # A call with no exit says why, and the why can quote what it refused (a hook's message).
    why = f"Blocked: curl -H 'Authorization: Bearer {s['bearer']}' with {s['github']}"
    refused = [{"command": "curl api", "exit": None, "why": why, "output": ""}]
    [kept] = factory.evidence.redacted_calls(refused)
    assert s["bearer"] not in kept["why"] and s["github"] not in kept["why"], kept["why"]
    assert kept["why"].startswith("Blocked: curl -H") and refused[0]["why"] == why
    text = factory.evidence.evidence_run_text(1, "s", "build", [kept])
    assert s["bearer"] not in text and s["github"] not in text and factory.evidence.REDACTED in text
    assert factory.evidence.redacted_calls(calls)[0]["why"] is None, "no why stays none"


@pytest.mark.portable
def test_redaction_keeps_a_count_of_tokens() -> None:
    """280: a key naming a count of tokens (`max_tokens`, `num_tokens`, `tokens_used`) is kept;
    any other name holding a secret's word is still redacted, its value gone, a suffix after the
    word included (`SECRET_KEY_BASE`, `DB_PASSWORD_PROD`), as 244 redacted it."""
    for line in ("max_tokens: 4096", "num_tokens=12", "tokens_used: 310"):
        assert factory.evidence._redacted(line) == line, line
    key = "sk-" + "ant-" + "api03-" + "Zz9" * 10
    for line, value in (
        (f"api_key: {key}", key),
        ("x-api-key: plainvalue123", "plainvalue123"),
        ("access_token=abc123", "abc123"),
        ("CLIENT_SECRET = hush", "hush"),
        ("AWS_SECRET_ACCESS_KEY=zzz", "zzz"),
        ("credentials: hidden", "hidden"),
        ("DB_PASSWORD: hunter2", "hunter2"),
        ("SECRET_KEY_BASE=abc123def", "abc123def"),
        ("DB_PASSWORD_PROD=hunter2", "hunter2"),
        ("token_value=zzz", "zzz"),
        ("password_file=/run/pw", "/run/pw"),
    ):
        got = factory.evidence._redacted(line)
        assert value not in got and factory.evidence.REDACTED in got, (line, got)


def test_the_record_holds_no_refused_line(tmp_path, capsys, monkeypatch) -> None:
    """R4: the record is written through `_own_folder()` and `_placeholders()`, so the repo's
    scan refuses none of its lines, and no path of this machine is in it."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    home = Path.home().as_posix()
    # Each refused shape built from parts, so this file holds none of them.
    work, users, homes = "work" + "/", "/" + "Users/someone/", "/" + "home/someone/"
    command = f"ls {root.as_posix()}/.sdlc/{work}008 {home}/x"
    output = f"{root.as_posix()}/a\n{users}b\n{homes}c\n{work}123 done"
    _session(monkeypatch, CITES, _stream((command, output, False)))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and out["evidence"]["problem"] is None, out
    text = (folder / "build" / "round-1.evidence.md").read_text(encoding="utf-8")
    assert factory.forbidden_lines(folder, root) == []
    assert root.as_posix() not in text and f"{home}/" not in text
    assert f"<path-to-clone>/.sdlc/work/{NAME} <home>/x" in text


def test_an_edited_record_is_not_read(tmp_path, capsys, monkeypatch) -> None:
    """R5: a record edited after the script wrote it is no record: its exits aren't believed, the
    reply is a stop naming the record (280), and `land` names it as forged."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _session(monkeypatch, CITES, _stream(("./check.sh", "Exit code 1\nFAILED", True)))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    record = folder / "build" / "round-1.evidence.md"
    reply = folder / "build" / "round-1.md"
    red = factory.evidence.evidence_problems(root, folder, reply, "builder")
    assert red == ["build/round-1.md: `./check.sh`: its last run exited 1"], red
    record.write_text(record.read_text(encoding="utf-8").replace("Exit: 1", "Exit: 0"), "utf-8")
    assert not factory.vouched(root, folder, record)
    found = factory.evidence.evidence_problems(root, folder, reply, "builder")
    assert found == [
        "build/round-1.md: its evidence record, build/round-1.evidence.md, isn't one the script "
        "wrote: no command it cites can be checked"
    ], found
    assert "build/round-1.evidence.md" in " ".join(factory.landing.forged_records(root, folder))
    assert "build/*.evidence.md" in factory.RECORD_GLOBS


def test_a_failed_record_files_the_reply_and_is_named(tmp_path, capsys, monkeypatch) -> None:
    """R6, 280: when the record can't be vouched for, or the session gave no stream, the reply is
    still filed and `agent` exits 0 naming why in `evidence`; the failure is kept in
    `runs/unrecorded` and `evidence_problems()` names it, even beside an earlier run's record. A
    later run whose record is written clears it."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    reply = folder / "build" / "round-1.md"
    unrecorded = folder / factory.evidence.UNRECORDED

    def refuse(*args, **kwargs):
        raise OSError("the ledger is locked")

    monkeypatch.setattr(factory, "_vouch", refuse)
    _session(monkeypatch, CITES, _stream(("./check.sh", "ok", False)))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and reply.read_text(encoding="utf-8") == CITES, out
    assert (
        out["evidence"]["record"] is None and "the ledger is locked" in out["evidence"]["problem"]
    )
    assert not (folder / "build" / "round-1.evidence.md").exists()
    assert "build/round-1.md: no evidence record: the ledger is locked" in unrecorded.read_text(
        encoding="utf-8"
    )
    found = factory.evidence.evidence_problems(root, folder, reply, "builder")
    assert found == [
        "build/round-1.md: its session's evidence record wasn't written (no evidence record: the "
        "ledger is locked): no command it cites can be checked"
    ], found
    monkeypatch.undo()
    # A run whose record is written clears the failure; a later run with no stream is named
    # again, though the earlier run's record is there and vouched.
    reply.unlink()
    _session(monkeypatch, CITES, _stream(("./check.sh", "ok", False)))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and out["evidence"]["problem"] is None, out
    assert "round-1.md" not in unrecorded.read_text(encoding="utf-8")
    assert factory.evidence.evidence_problems(root, folder, reply, "builder") == []
    reply.unlink()
    _session(monkeypatch, CITES, None)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and reply.is_file(), out
    assert out["evidence"]["record"] is None and "stream" in out["evidence"]["problem"]
    found = factory.evidence.evidence_problems(root, folder, reply, "builder")
    assert len(found) == 1 and "wasn't written (the session gave no stream" in found[0], found


def test_an_unrecorded_note_with_a_line_deleted_is_a_stop(tmp_path, capsys, monkeypatch) -> None:
    """298 R4 (2026-12-05-5): `runs/unrecorded` is vouched in the records ledger; a note the
    ledger doesn't vouch for, here run 2's line deleted by hand, is a stop for the reply, never
    read as "no failed write", so the reply is never judged on run 1's record."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    reply = folder / "build" / "round-1.md"
    note = folder / factory.evidence.UNRECORDED
    _session(monkeypatch, CITES, _stream(("./check.sh", "ok", False)))
    assert _run(capsys, factory.cmd_agent, root, "008", "build", None, None)[0] == 0
    assert factory.evidence.evidence_problems(root, folder, reply, "builder") == []
    reply.unlink()
    _session(monkeypatch, CITES, None)
    assert _run(capsys, factory.cmd_agent, root, "008", "build", None, None)[0] == 0
    assert factory.vouched(root, folder, note), "the script's note is vouched"
    note.write_text("", encoding="utf-8", newline="\n")  # run 2's line deleted by hand
    found = factory.evidence.evidence_problems(root, folder, reply, "builder")
    assert len(found) == 1 and "runs/unrecorded isn't a record the script wrote" in found[0], found
    assert "runs/unrecorded" in factory.RECORD_GLOBS
    assert "runs/unrecorded" in factory.landing.forged_records(root, folder)


def test_a_tampered_note_stays_a_stop_after_another_replys_run(tmp_path) -> None:
    """298 R4 (round 1's review): a note the ledger doesn't vouch for is never vouched again by
    the script's next rewrite of it for another reply, so the stop it is survives that run; a
    note whose only lines were the recorded reply's own is vouched again, as before."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    note = folder / factory.evidence.UNRECORDED
    first, second = folder / "build" / "round-1.md", folder / "build" / "round-2.md"
    for reply in (first, second):
        reply.parent.mkdir(parents=True, exist_ok=True)
        reply.write_text(CITES, encoding="utf-8")
    calls = [{"command": "./check.sh", "exit": 0, "why": None, "output": "ok"}]
    factory.evidence._record_evidence(root, folder, first, "s-1", "build", None)
    assert factory.vouched(root, folder, note)
    note.write_text("", encoding="utf-8", newline="\n")  # round-1's line deleted by hand
    factory.evidence._record_evidence(root, folder, second, "s-2", "build", calls)
    assert not factory.vouched(root, folder, note), "a tampered note is never vouched again"
    assert factory.evidence.unrecorded(root, folder, first) == factory.evidence.UNRECORDED_FORGED
    found = factory.evidence.evidence_problems(root, folder, first, "builder")
    assert len(found) == 1 and "isn't a record the script wrote" in found[0], found
    # Only the reply's own line, unvouched (a failed vouch): its next recorded run clears it.
    note.write_text("build/round-2.md: no evidence record: locked\n", encoding="utf-8")
    factory.evidence._record_evidence(root, folder, second, "s-3", "build", calls)
    assert note.read_text(encoding="utf-8") == "" and factory.vouched(root, folder, note)


def test_a_two_line_note_with_one_line_deleted_stays_unvouched(tmp_path) -> None:
    """318 (nit 2026-12-08-2): a note holding two replies' lines, one deleted by hand, still
    holds another reply's line, so a third reply's recorded run never vouches for it again: only
    a note whose every line was the recorded reply's own is replaced whole."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    note = folder / factory.evidence.UNRECORDED
    first, second, third = (folder / "build" / f"round-{n}.md" for n in (1, 2, 3))
    for reply in (first, second, third):
        reply.parent.mkdir(parents=True, exist_ok=True)
        reply.write_text(CITES, encoding="utf-8")
    factory.evidence._record_evidence(root, folder, first, "s-1", "build", None)
    factory.evidence._record_evidence(root, folder, second, "s-2", "build", None)
    lines = note.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 2 and factory.vouched(root, folder, note), lines
    note.write_text(f"{lines[1]}\n", encoding="utf-8", newline="\n")  # round-1's line deleted
    calls = [{"command": "./check.sh", "exit": 0, "why": None, "output": "ok"}]
    factory.evidence._record_evidence(root, folder, third, "s-3", "build", calls)
    assert note.read_text(encoding="utf-8") == f"{lines[1]}\n"
    assert not factory.vouched(root, folder, note), "a tampered note is never vouched again"
    assert factory.evidence.unrecorded(root, folder, first) == factory.evidence.UNRECORDED_FORGED


def test_a_note_the_script_rewrote_is_still_read(tmp_path, capsys, monkeypatch) -> None:
    """298 R5: a note the script wrote, then rewrote when a later run's record was written, stays
    vouched and reads as it does today: no line, judged on the record; a line, its stop."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    reply = folder / "build" / "round-1.md"
    note = folder / factory.evidence.UNRECORDED
    _session(monkeypatch, CITES, None)
    assert _run(capsys, factory.cmd_agent, root, "008", "build", None, None)[0] == 0
    found = factory.evidence.evidence_problems(root, folder, reply, "builder")
    assert len(found) == 1 and "wasn't written (the session gave no stream" in found[0], found
    reply.unlink()
    _session(monkeypatch, CITES, _stream(("./check.sh", "ok", False)))
    assert _run(capsys, factory.cmd_agent, root, "008", "build", None, None)[0] == 0
    assert note.read_text(encoding="utf-8") == "" and factory.vouched(root, folder, note)
    assert factory.evidence.evidence_problems(root, folder, reply, "builder") == []
    assert factory.landing.forged_records(root, folder) == []


@pytest.mark.portable
def test_a_reply_that_owes_no_evidence_has_no_record() -> None:
    """R4: only the builder, the resolver and a role that runs the change get a record."""
    assert (
        "builder",
        "resolver",
        *factory.evidence.RUNS_THE_CHANGE,
    ) == factory.evidence.EVIDENCE_ROLES


# ---------------------------------------------------------------- R10: no reader is confused

DECIDING = "- DECISION: [blocking] Keep drafts forever? Recommend 30 days.\nVERDICT: CHANGES\n"


def test_evidence_records_are_no_round_report_or_review(tmp_path) -> None:
    """R10: a change's evidence records, even one whose output holds a decision and a verdict, leave
    every reader of rounds, reports, reviews and decisions as they were."""
    folder = tmp_path / NAME
    (folder / "reviews" / "round-1").mkdir(parents=True)
    (folder / "reviews" / "land-1").mkdir(parents=True)
    (folder / "build").mkdir()
    (folder / "build" / "round-1.md").write_text(CITES, encoding="utf-8")
    review = "VERDICT: PASS\n\n## Evidence\n\n$ true\n"
    (folder / "reviews" / "round-1" / "behaviour.md").write_text(review, encoding="utf-8")
    (folder / "reviews" / "land-1" / "behaviour.md").write_text(review, encoding="utf-8")
    records = run_records_of(folder)

    def readings() -> list:
        problems: list[str] = []
        card = sdlc.run_records.card_reading(folder, problems)
        return [
            factory.build_round(folder),
            factory.land_round(folder),
            factory.run_records.newest_round(folder),
            factory.raised_decisions(folder),
            factory.read_restarts(folder),
            sdlc.run_records.newest_round(folder),
            {k: v for k, v in card.items() if k != "cost"},
            problems,
            factory.holds("builder", (folder / "build" / "round-1.md").read_text("utf-8")),
            factory.holds(
                "behaviour", (folder / "reviews" / "round-1" / "behaviour.md").read_text("utf-8")
            ),
            factory.holds("code", review),
        ]

    before = readings()
    calls = [{"command": "grep -rn DECISION .", "exit": 0, "why": None, "output": DECIDING}]
    for path in records:
        path.write_text(
            factory.evidence.evidence_run_text(1, "s", "build", calls), encoding="utf-8"
        )
    assert readings() == before
    assert [sdlc.run_records.gate_kind(p.name) for p in records] == [None] * len(records)


def run_records_of(folder: Path) -> list[Path]:
    """Every record R4 writes for a change at round 1 and landing round 1."""
    return [
        factory.evidence.evidence_record(folder, folder / rel)
        for rel in ("build/round-1.md", "build/land-1.md", "reviews/round-1/behaviour.md",
                    "reviews/land-1/behaviour.md")
    ]  # fmt: skip


# ---------------------------------------------------------------- R7, R8, R9: one judge


def _call(command: str, exit: int | None, output: str = "", why: str | None = None) -> dict:
    return {"command": command, "exit": exit, "why": why, "output": output}


def _judged(tmp_path, rel: str, reply: str, *runs: list[dict], role: str = "builder"):
    """`evidence_problems()` on `reply` filed at `rel`, its record holding one run per `runs`."""
    root = tmp_path / "repo"
    if not root.exists():
        root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    path = folder / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(reply, encoding="utf-8")
    record = factory.evidence.evidence_record(folder, path)
    if record.exists():
        record.unlink()
    for k, calls in enumerate(runs, 1):
        factory.evidence.write_evidence_record(root, folder, path, f"s-{k}", "build", calls)
    return factory.evidence.evidence_problems(root, folder, path, role)


@pytest.mark.portable
def test_no_old_rules_remain() -> None:
    """280: the old rules' judge and its read allowlist are gone from every factory script, and
    nothing names them."""
    for path in sorted(SCRIPTS.glob("*.py")):
        text = path.read_text(encoding="utf-8")
        for name in ("read_evidence(", "is_read(", "_simple_read("):
            assert name not in text, (path.name, name)
    for name in ("read_evidence", "is_read", "READS"):
        assert not hasattr(factory, name), name


TYPED = "Built slice 1.\n\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n"


def test_a_typed_exit_never_passes(tmp_path, capsys, monkeypatch) -> None:
    """R7: a builder report that types `exit: 0` under `./check.sh`, whose session's last run of
    it exited 1, stops the loop for a mend that names the command and its real exit."""
    root = _change(tmp_path)
    _session(monkeypatch, TYPED, _stream(("./check.sh", "Exit code 1\n1 failed", True)))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    code, state = _run(capsys, factory.cmd_verdicts, root, "008", None)
    want = "build/round-1.md: `./check.sh`: its last run exited 1"
    assert want in state["problems"] and state["mend"] == ["builder"], state


def test_a_command_never_run_is_named(tmp_path) -> None:
    """R7: a cited command the session never ran is named, with up to three it did run that start
    alike; a `$ ` line one of its calls printed is copied output, never a citation; no section, or
    no citation, is named too."""
    reply = (
        "Built.\n\n## Evidence\n\n$ uv run pytest -q tests/test_a.py\n$ ./check.sh\n"
        "$ git status --short\n"
    )
    runs = [
        _call("uv run pytest -q tests/test_b.py", 0),
        _call("uv run ruff check", 0),
        _call("cat build/round-0.md", 0, "## Evidence\n$ ./check.sh\nexit: 0"),
        _call("git status --short", 0),
    ]
    found = _judged(tmp_path, "build/round-1.md", reply, runs)
    assert found == [
        "build/round-1.md: `uv run pytest -q tests/test_a.py`: the session never ran it; it ran "
        "`uv run ruff check`, `uv run pytest -q tests/test_b.py`"
    ], found
    found = _judged(tmp_path, "build/round-1.md", "Built.\n", runs)
    assert found == ["build/round-1.md has no `## Evidence` section: each command your claims "
                     "rest on, as `$ <command>`"]  # fmt: skip
    found = _judged(tmp_path, "build/round-1.md", "Built.\n\n## Evidence\n\nAll green.\n", runs)
    assert found == ["build/round-1.md's `## Evidence` cites no command (`$ <command>`)"]
    past = reply.replace("$ uv run pytest -q tests/test_a.py\n", "") + "\n## Notes\n\n$ make\n"
    found = _judged(tmp_path, "build/round-1.md", past, runs)
    assert found == [], "a `$ ` line past the next heading is no citation"
    fenced = "Built.\n\n## Evidence\n\n```\n$ git status --short\n## M a.py\n$ make\n```\n"
    found = _judged(tmp_path, "build/round-1.md", fenced, runs)
    assert found == ["build/round-1.md: `make`: the session never ran it"], "a fence hides `## `"


def test_a_behaviour_check_s_red_is_not_a_stop(tmp_path) -> None:
    """R7: a behaviour check's failing command is its finding, never a problem; one it never ran,
    or one with no exit, still is."""
    reply = "VERDICT: CHANGES\n- CHANGE: it fails\n\n## Evidence\n\n$ npm test\n$ npm run e2e\n"
    runs = [
        _call("npm test", 1, "1 failed"),
        _call("npm run e2e", None, why="it ran in the background"),
    ]
    found = _judged(tmp_path, "reviews/round-1/behaviour.md", reply, runs, role="behaviour")
    assert found == [
        "reviews/round-1/behaviour.md: `npm run e2e`: its last run has no exit (it ran in the "
        "background)"
    ], found
    found = _judged(tmp_path, "reviews/land-1/behaviour.md", reply, runs[:1], role="behaviour")
    assert found == ["reviews/land-1/behaviour.md: `npm run e2e`: the session never ran it; it ran "
                     "`npm test`"], found  # fmt: skip


def test_a_citation_matches_whole_commands_and_the_last_run_wins(tmp_path) -> None:
    """R8: equal once whitespace is collapsed, never a prefix; the last matching call across every
    run of the record is the one judged, so green after red passes and red after green doesn't.
    An echoed exit's suffix names the same command (R3)."""

    def judged(cited: str, *runs: list[dict]) -> list[str]:
        reply = f"Built.\n\n## Evidence\n\n$ {cited}\n"
        return _judged(tmp_path, "build/round-1.md", reply, *runs)

    red, green, fast = _call("./check.sh", 1), _call("./check.sh", 0), _call("./check.sh --fast", 0)
    assert judged("./check.sh", [red, fast], [green]) == []
    assert judged("./check.sh   --fast", [red, fast]) == []
    assert judged("./check.sh", [green], [_call("./check.sh", 2)]) == [
        "build/round-1.md: `./check.sh`: its last run exited 2"
    ]
    assert judged("./check.sh", [fast]) == [
        "build/round-1.md: `./check.sh`: the session never ran it; it ran `./check.sh --fast`"
    ], "a run of `./check.sh --fast` is no run of `./check.sh`"
    assert "never ran" in judged("./check", [green])[0], "nor a prefix of it"
    echoed = _call('./check.sh; echo "exit: $?"', 0, "exit: 0")
    assert judged("./check.sh", [echoed]) == []
    assert judged('./check.sh ; echo  "exit: $?"', [green]) == []


OLD = [
    TYPED,
    "Built.\n",
    "Built.\n\n## Evidence\n\n$ ./check.sh\n12 passed\n",
    "Built.\n\n## Evidence\n\n$ cat a.md\n# A\n",
    "Built.\n\n## Evidence\n\nNothing.\n",
]


def test_without_a_record_the_reply_is_a_stop(tmp_path) -> None:
    """280: a reply with no record is one problem naming the record it lacks, whatever its role
    and whatever it types: a typed `exit: 0` never passes."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    replies = (
        ("build/round-1.md", "builder", "build/round-1.evidence.md"),
        ("reviews/round-2/behaviour.md", "behaviour", "build/round-2.behaviour.evidence.md"),
        ("build/land-1.md", "builder", "build/land-1.evidence.md"),
        ("reviews/land-1/behaviour.md", "behaviour", "build/land-1.behaviour.evidence.md"),
    )
    for rel, role, record in replies:
        path = folder / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        for text in OLD:
            path.write_text(text, encoding="utf-8")
            assert factory.evidence.evidence_problems(root, folder, path, role) == [
                f"{rel}: it has no evidence record, {record}: no command it cites can be checked"
            ], (rel, text)
    # A directory where the record goes is no record either.
    path = folder / "build" / "round-1.md"
    path.write_text(TYPED, encoding="utf-8")
    (folder / "build" / "round-1.evidence.md").mkdir()
    found = factory.evidence.evidence_problems(root, folder, path, "builder")
    assert found == ["build/round-1.md: it has no evidence record, build/round-1.evidence.md: no "
                     "command it cites can be checked"], found  # fmt: skip


# ---------------------------------------------------------------- R12: the agents cite

AGENTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "agents"


@pytest.mark.portable
def test_the_evidence_prompts_ask_for_citations() -> None:
    """R12: the builder, the resolver and the behaviour check cite each command as they ran it,
    with no `exit:` line and no copied output, told the script reads both from the session and
    to run a cited command unpiped; none asks for an echoed exit. The builder and the resolver
    run each cited command as its own call, or join them with `&&`, never `;` (259)."""
    for name in ("builder.md", "resolver.md", "reviewer-behaviour.md"):
        text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
        assert 'echo "exit: $?"' not in text and "exit: <n>" not in text, name
        assert "\nexit: 0" not in (AGENTS / name).read_text(encoding="utf-8"), name
        for said in ("exactly as you ran it", "no `exit:` line and no copied output",
                     "from your session itself", "unpiped",
                     "every line of it", "put the script in a file"):  # 263  # fmt: skip
            assert said in text, (name, said)
        # 402: as typed, in a fenced block, where Markdown escapes no backslash; a hook's refusal
        # cited under `! `.
        for said in ("in a fenced block", "as you typed it", "a hook refused"):
            assert said in text, (name, said)
        assert "so it is no `$ ` line" not in text, name
        if name != "reviewer-behaviour.md":
            assert "whose success is a non-zero exit" in text, name  # 255
            assert '`! git grep -n "<old name>" -- docs`' in text, name
            for said in ("as its own call", "join them with `&&`, never `;`"):  # 259
                assert said in text, (name, said)


# ---------------------------------------------------------------- 249: a cited part of a call

FIXTURES = Path(__file__).resolve().parent / "fixtures"


@pytest.mark.portable
def test_a_call_splits_into_its_parts() -> None:
    """249: a call's parts are its pipeline stages and chained commands, split at an unquoted
    `|`, `;`, `&&`, `||` or newline, each with the separator before it; a quoted or escaped
    separator, or a call the script can't split safely, is no split."""
    parts = factory.evidence.command_parts
    assert parts("grep -n 'a|b' f.py | head -30") == [("", "grep -n 'a|b' f.py"), ("|", "head -30")]
    assert parts('grep -n "a\\|b" f.py') == [("", 'grep -n "a\\|b" f.py')]
    assert parts("grep a\\|b f") == [("", "grep a\\|b f")]
    assert parts("ruff check a && ruff format --check a || true; git status") == [
        ("", "ruff check a"), ("&&", "ruff format --check a"), ("||", "true"), (";", "git status")
    ]  # fmt: skip
    assert parts("cd x\npytest 2>&1 | tail -4") == [
        ("", "cd x"), (";", "pytest 2>&1"), ("|", "tail -4")
    ]  # fmt: skip
    for whole in ("echo 'open | x", "a $(b | c)", "a `b | c`", "(a | b)", "cat <<EOF | x",
                  "a & b", "a |& b"):  # fmt: skip
        assert parts(whole) == [("", whole)], whole
    assert parts("a | b # c | d") == [("", "a"), ("|", "b")], "a comment is no split"


@pytest.mark.portable
def test_a_comment_ends_at_its_newline() -> None:
    """356: a comment runs from an unquoted `#` (at a part's start or after whitespace) to its
    line's end, not the call's: its text is no part, a line holding only a comment adds none, and
    the lines after it split as they would with no comment; a `#` inside quotes, inside a word or
    inside a heredoc's body is no comment, and what kept a call whole still does."""
    parts = factory.evidence.command_parts
    assert parts("# probe\npython3 x") == [("", "python3 x")]
    assert parts("cd wt\n  # then run it\npython3 x\n# done") == [
        ("", "cd wt"), (";", "python3 x")
    ]  # fmt: skip
    assert parts("cd wt # go there\npytest -q | tail -3") == [
        ("", "cd wt"), (";", "pytest -q"), ("|", "tail -3")
    ]  # fmt: skip
    assert parts("# probe\ncat > x <<EOF\na\nEOF\npython3 x") == [
        ("", "cat > x <<EOF\na\nEOF"), (";", "python3 x")
    ]  # fmt: skip
    opened = parts("cat > x <<'EOF' # write it\n# not a comment | x\nEOF\npython3 x")
    assert [text.replace(" ", "") for _, text in opened] == [
        "cat>x<<'EOF'\n#notacomment|x\nEOF", "python3x"
    ], opened  # fmt: skip
    assert parts("echo 'a # b' | wc\nls") == [("", "echo 'a # b'"), ("|", "wc"), (";", "ls")]
    assert parts('echo "x #y"; ls') == [("", 'echo "x #y"'), (";", "ls")]
    assert parts("echo a#b; ls") == [("", "echo a#b"), (";", "ls")]
    for whole in ("# only a comment", "a; # c\nb", "a $(b) # c\nd", "a & # c\nb"):
        assert parts(whole) == [("", whole)], whole


def test_a_command_after_a_comment_line_counts_as_run(tmp_path) -> None:
    """356: a call opening with a comment line, cited by the command after it, reads as run; the
    exit rule for the builder stands, and the comment itself is never a command that ran."""
    call = _call("# probe the store\ncd wt && python3 x.py", 0)
    assert _parted(tmp_path, "python3 x.py", [call]) == []
    assert _parted(tmp_path, "cd wt", [call], "behaviour") == []
    assert "doesn't tell" in _parted(tmp_path, "cd wt", [{**call, "exit": 1}])[0]
    assert "the session never ran it" in _parted(tmp_path, "# probe the store", [call])[0]
    for command in ("# probe\npython3 x", "python3 x  # probe", "python3 x\n# done"):
        lone = _call(command, 0)
        for role in ("builder", "behaviour"):
            assert _parted(tmp_path, "python3 x", [lone], role) == [], (command, role)
        red = _parted(tmp_path, "python3 x", [{**lone, "exit": 1}])
        assert red == ["build/round-1.md: `python3 x`: its last run exited 1"], (command, red)


@pytest.mark.portable
def test_a_blank_line_ends_a_part() -> None:
    """414: a line holding only whitespace ends a part, as a comment-only line does, and adds
    none; a blank line inside a heredoc's body or an open quote is kept, and what kept a call
    whole still does."""
    parts = factory.evidence.command_parts
    assert parts("cd wt\n\npython3 x") == [("", "cd wt"), (";", "python3 x")]
    assert parts("\n\ncd wt\n  \t\n\npython3 x | tail -3\n\n") == [
        ("", "cd wt"), (";", "python3 x"), ("|", "tail -3")
    ]  # fmt: skip
    assert parts("cat > x <<EOF\na\n\nb\nEOF\n\npython3 x") == [
        ("", "cat > x <<EOF\na\n\nb\nEOF"), (";", "python3 x")
    ]  # fmt: skip
    assert parts("echo 'a\n\nb'\n\nls") == [("", "echo 'a\n\nb'"), (";", "ls")]
    assert parts("cd wt\n# then\n\npython3 x") == [("", "cd wt"), (";", "python3 x")]
    for whole in ("a;\n\nb", "a &&\n\nb", "a | \n\nb", "a $(b)\n\nc"):
        assert parts(whole) == [("", whole)], whole


def test_a_command_after_a_blank_line_counts_as_run(tmp_path) -> None:
    """414: a call holding a blank line between its steps, cited by the command after it, reads
    as run, its exit read as for any part; the command before it too, where its exit is told."""
    call = _call("cd wt\n\npython3 x.py", 0)
    assert _parted(tmp_path, "python3 x.py", [call]) == []
    assert _parted(tmp_path, "cd wt", [call], "behaviour") == []
    red = _parted(tmp_path, "python3 x.py", [{**call, "exit": 1}])
    assert red == ["build/round-1.md: `python3 x.py`: its last run exited 1"], red


@pytest.mark.portable
def test_a_call_splits_around_a_heredoc() -> None:
    """352: a heredoc's body, up to its closing delimiter's line (tab-stripped for `<<-`), stays
    with the command that opens it, and the commands before and after it, on its own line or
    others, are parts of their own; a heredoc never closed, a delimiter word that goes on past what
    the script reads, and a `<<<` here-string keep the call whole."""
    parts = factory.evidence.command_parts
    written = "cat > x.py <<'EOF'\nimport sys\nprint(1); print(2) | x && y\nEOF"
    assert parts(f"{written}\npython3 x.py") == [("", written), (";", "python3 x.py")]
    assert parts(f"cd wt && {written}\npython3 x.py && git status") == [
        ("", "cd wt"), ("&&", written), (";", "python3 x.py"), ("&&", "git status")
    ]  # fmt: skip
    tabbed = 'cat <<-"END" > a.txt\n\tone\n\tEND'
    assert parts(f"{tabbed}; ls") == [("", f"{tabbed}; ls")], "a `;` after the delimiter line"
    assert parts(f"{tabbed}\nls") == [("", tabbed), (";", "ls")]
    assert parts("cat <<A <<B\na\nA\nb\nB\nls") == [("", "cat <<A <<B\na\nA\nb\nB"), (";", "ls")]
    body = "\nprint(1)\nEOF"
    assert parts(f"cd wt\ncat > x.py <<'EOF' && python3 x.py{body}\ngit status") == [
        ("", "cd wt"), (";", f"cat > x.py <<'EOF'{body}"), ("&&", "python3 x.py"),
        (";", "git status"),
    ]  # fmt: skip
    assert parts(f"cd wt && python3 - <<'EOF' 2>&1 | tail -5{body}\ngit status") == [
        ("", "cd wt"), ("&&", f"python3 - <<'EOF' 2>&1{body}"), ("|", "tail -5"),
        (";", "git status"),
    ]  # fmt: skip
    assert parts(f"cat <<EOF; ls{body}") == [("", f"cat <<EOF{body}"), (";", "ls")]
    for whole in ("cat <<EOF > x\nbody\nls", "cat <<EOF\n body\n EOF\nls",
                  "cat <<-EOF\n  x\n  EOF\nls", 'cat <<< "x"\nls', "cat <<\\EOF\nx\nEOF\nls",
                  "cat <<END+1\nfoo\nEND\nrm -rf build\nEND+1", "cat <<EOF+\nEOF\necho x\nEOF+",
                  "cat <<EOF''\nEOF\nls\nEOF", 'cat <<E"O"F\nE\nls\nEOF',
                  "cat <<A | cat <<B\na\nA\nb\nB\nls", "cat <<EOF &&\nx\nEOF\nls",
                  "cat <<EOF\nfoo \\\nEOF\necho BODY-LINE\nEOF",
                  "cat <<EOF\nfoo \\\nEOF\necho BODY-LINE",
                  "cat <<A <<B\na\nA\nb \\\nB\nls\nB"):  # fmt: skip
        assert parts(whole) == [("", whole)], whole
    # A quoted delimiter's body keeps its backslashes, so its closing line closes it.
    quoted = "cat <<'EOF'\nfoo \\\nEOF"
    assert parts(f"{quoted}\nls") == [("", quoted), (";", "ls")]
    even = "cat <<EOF\nfoo \\\\\nEOF"
    assert parts(f"{even}\nls") == [("", even), (";", "ls")], "an escaped backslash joins nothing"


def test_a_cited_heredoc_and_the_line_after_it_count_as_run(tmp_path, monkeypatch) -> None:
    """352: a call that writes a script with a heredoc and runs it on the next line (344's and
    348's behaviour replies), cited as two commands, reads as run; for the builder the exit rule
    stands, so only a part whose exit the call tells clears its claim, and a heredoc call that
    exited non-zero clears no earlier command's. 364: the probe's path is one no machine's temp
    dir or home can hold, so it is recorded word for word; the temp dir is `/tmp` here, as on a
    Linux runner, where a probe written under `/tmp` would be recorded as `<tmp>/…`."""
    import tempfile

    monkeypatch.setattr(tempfile, "tempdir", "/tmp")
    probe = "scratch/probe.py"
    written = f"cat > {probe} <<'EOF'\nimport json\nprint(json.dumps({{1: 2}}))\nEOF"
    run = f"python3 {probe}"
    call = _call(f"{written}\n{run}", 0)
    reply = f"Done.\n\n## Evidence\n\n$ {written}\n$ {run}\n"
    found = _judged(tmp_path, "reviews/round-1/behaviour.md", reply, [call], role="behaviour")
    assert found == [], found
    assert _parted(tmp_path, run, [call]) == []
    found = _judged(tmp_path, "build/round-1.md", f"Done.\n\n## Evidence\n\n$ {written}\n", [call])
    assert len(found) == 1 and "doesn't tell" in found[0], "the exit after it is `python3`'s"
    red = {**call, "exit": 1}
    assert _parted(tmp_path, run, [red]) == [f"build/round-1.md: `{run}`: its last run exited 1"]
    chained = _call(f"cd wt; {written} && {run} && git status", 0)
    assert factory.evidence.command_parts(chained["command"]) == [("", chained["command"])], (
        "a delimiter line with more on it closes nothing, so the call stays whole"
    )
    split, opened = factory.evidence.command_parts, f"cat > {probe} <<'EOF'"
    rest = written.removeprefix(opened)
    part_exit = factory.evidence._part_exit
    for line, exits in (
        (f"{opened} && {run}", {0: [0, 0], 1: [None, None]}),
        (f"{opened}; {run}", {0: [None, 0], 1: [None, 1]}),
        (f"{opened} | {run}", {0: [None, 0], 1: [None, 1]}),
    ):
        parts = split(f"cd wt\n{line}{rest}")
        assert [text for _, text in parts] == ["cd wt", written, run], line
        for exit, want in exits.items():
            assert [part_exit(parts, i, exit) for i in (1, 2)] == want, (line, exit)
    opening = _call(f"cd wt\n{opened} && {run}{rest}\ngit status", 0)
    for cited in ("cd wt", run, "git status"):
        assert _parted(tmp_path, cited, [opening], "behaviour") == [], cited
    assert _parted(tmp_path, "git status", [opening]) == []
    trailing = _call(f"cd wt\n{written}\n{run} && git status", 0)
    for cited in (run, "git status"):
        assert _parted(tmp_path, cited, [trailing]) == [], cited
    assert "doesn't tell" in _parted(tmp_path, "cd wt", [{**trailing, "exit": 1}])[0]
    assert "the session never ran it" in _parted(tmp_path, "python3 other.py", [call])[0]
    assert "the session never ran it" in _parted(tmp_path, "import json", [call])[0], (
        "a body line is no part of its own"
    )


def _parted(tmp_path, cited: str, calls: list[dict], role: str = "builder") -> list[str]:
    rel = "build/round-1.md" if role == "builder" else "reviews/round-1/behaviour.md"
    return _judged(tmp_path, rel, f"Done.\n\n## Evidence\n\n$ {cited}\n", calls, role=role)


def test_a_cited_part_of_a_call_counts_as_run(tmp_path) -> None:
    """249: a citation that is one stage of a pipeline or one command of a chain in a call the
    session ran counts as run, for a behaviour check whatever the call's exit; one in no call is
    still never run, and a part of a call with no exit still has none."""
    calls = [
        _call('grep -n "own\\|code" autopilot.py | head -30', 0),
        _call("ruff check a.py && ruff format --check a.py && git status --short", 1),
        _call("cat gate.md | head -12; ls build", 0),
        _call("uv run pytest -q t.py | tail -3", None, why="it ran in the background"),
    ]
    for cited in ('grep -n "own\\|code" autopilot.py', "head -30", "ruff format --check a.py",
                  "git status --short", "cat gate.md", "ls build"):  # fmt: skip
        assert _parted(tmp_path, cited, calls, "behaviour") == [], cited
    assert _parted(tmp_path, "cat other.md", calls, "behaviour") == [
        "reviews/round-1/behaviour.md: `cat other.md`: the session never ran it; it ran "
        "`cat gate.md | head -12; ls build`; " + factory.evidence.READ_NOT_RUN
    ]
    assert _parted(tmp_path, "uv run pytest -q t.py", calls, "behaviour") == [
        "reviews/round-1/behaviour.md: `uv run pytest -q t.py`: its last run has no exit (it ran "
        "in the background)"
    ]
    assert _parted(tmp_path, "code", calls, "behaviour")[0].endswith("the session never ran it"), (
        "a quoted `|` splits nothing"
    )


def test_a_cited_part_has_no_better_exit_than_the_call_s(tmp_path) -> None:
    """249: for the builder and the resolver, a cited part passes only where the call's exit is
    that part's: the last stage of the last command after a `;` (any exit), or the last stage of
    any command in an `&&` run after the last `;` or `||` when the call exited 0. A failing
    pytest behind `| tail` is refused, never passed, and the refusal names the pipe (263); any
    other part the call's exit doesn't tell names the `&&` way (259)."""
    hidden = "uv run pytest -q t.py"
    piped = _call(f"{hidden} 2>&1 | tail -4", 0, "1 failed")
    found = _parted(tmp_path, hidden, [piped])
    assert found == [
        f"build/round-1.md: `{hidden}`: it ran only as part of `{hidden} 2>&1 | tail -4`, whose "
        "exit is its pipe's last stage's: run it unpiped, or after `set -o pipefail`"
    ], found
    for role in ("builder", "resolver"):
        assert _parted(tmp_path, "tail -4", [piped], role) == [], role
    chain = _call("ruff check a.py && ruff format --check a.py && git status --short", 0)
    for cited in ("ruff check a.py", "ruff format --check a.py", "git status --short"):
        assert _parted(tmp_path, cited, [chain]) == [], cited
    red_chain = {**chain, "exit": 1}
    assert "doesn't tell" in _parted(tmp_path, "ruff check a.py", [red_chain])[0]
    after = _call("cd wt; ./check.sh", 2)
    assert _parted(tmp_path, "./check.sh", [after]) == [
        "build/round-1.md: `./check.sh`: its last run exited 2"
    ]
    assert "doesn't tell" in _parted(tmp_path, "cd wt", [after])[0], "only the last speaks"
    tail = _call("make || true && ./check.sh", 0)
    assert _parted(tmp_path, "./check.sh", [tail]) == []
    assert "doesn't tell" in _parted(tmp_path, "make", [tail])[0]
    mixed = _call("a && ./check.sh; b", 0)
    assert "doesn't tell" in _parted(tmp_path, "./check.sh", [mixed])[0]
    exact = _call("./check.sh", 0)
    assert _parted(tmp_path, "./check.sh", [exact, _call("./check.sh | tail", 0)]) == [], (
        "a run of the whole command is judged first"
    )


def test_248_s_round_2_behaviour_check_has_no_evidence_problem(tmp_path) -> None:
    """249: the behaviour check that stopped 248, its citations parts of piped and chained calls,
    reports no evidence problem from its own record."""
    reply = (FIXTURES / "evidence-part-behaviour.md").read_text(encoding="utf-8")
    calls = factory.evidence.read_evidence_record(
        (FIXTURES / "evidence-part-behaviour.evidence.md").read_text(encoding="utf-8")
    )
    assert len(calls) > 3
    found = _judged(tmp_path, "reviews/round-2/behaviour.md", reply, calls, role="behaviour")
    assert found == [], found


# ---------------------------------------------------------------- 255: an expected non-zero exit

ABSENT = 'git grep -n "old-name" -- docs'


def test_a_negated_citation_expects_a_non_zero_exit(tmp_path) -> None:
    """255: a citation led by `! ` passes when the record's last run of the command without it
    exited non-zero, or of the command with it exited 0, and fails on any other exit; one never
    run, or run with no exit, still fails, `!` or not."""
    cited = f"! {ABSENT}"
    for runs in ([_call(ABSENT, 1)], [_call(f'{ABSENT}; echo "exit: $?"', 1, "exit: 1")],
                 [_call(cited, 0)], [_call(cited, 1), _call(ABSENT, 1)]):  # fmt: skip
        for role in ("builder", "resolver"):
            assert _parted(tmp_path, cited, runs, role) == [], (runs, role)
    assert _parted(tmp_path, cited, [_call(ABSENT, 0, "docs/a.md:3:old-name")]) == [
        f"build/round-1.md: `{cited}`: its last run exited 0, where `!` expects a non-zero exit"
    ], "a match that remains fails"
    assert _parted(tmp_path, cited, [_call(ABSENT, 1), _call(cited, 1)]) == [
        f"build/round-1.md: `{cited}`: its last run exited 1"
    ], "a negated run is judged by its own exit, and the last run wins"
    assert _parted(tmp_path, cited, [_call(ABSENT, 1), _call(ABSENT, 0)])[0].endswith(
        "its last run exited 0, where `!` expects a non-zero exit"
    )
    other = "git grep -n other -- docs"
    assert _parted(tmp_path, cited, [_call(other, 1)]) == [
        f"build/round-1.md: `{cited}`: the session never ran it; it ran `{other}`"
    ], "an expected exit never lets an unrun command pass"
    assert _parted(tmp_path, cited, [_call(ABSENT, None, why="it ran in the background")]) == [
        f"build/round-1.md: `{cited}`: its last run has no exit (it ran in the background)"
    ]
    assert _parted(tmp_path, ABSENT, [_call(ABSENT, 1)]) == [
        f"build/round-1.md: `{ABSENT}`: its last run exited 1"
    ], "with no `!`, the exit rule stands"
    unrun = _parted(tmp_path, ABSENT, [_call(cited, 0)])
    assert unrun[0].endswith(f"the session never ran it; it ran `{cited}`"), unrun


def test_a_negated_citation_of_a_part(tmp_path) -> None:
    """255: a `! ` citation run bare as a part of a call expects that part's own exit non-zero,
    where the call's exit tells it (`_part_exit()`); a `! ` part run negated is judged as any
    part; a behaviour check's rule is left as it was."""
    cited = f"! {ABSENT}"
    after = _call(f"cd wt; {ABSENT}", 1)
    assert _parted(tmp_path, cited, [after]) == []
    assert _parted(tmp_path, cited, [{**after, "exit": 0}]) == [
        f"build/round-1.md: `{cited}`: its last run exited 0, where `!` expects a non-zero exit"
    ]
    piped = _call(f"{ABSENT} | head -3", 0)
    assert "run it unpiped" in _parted(tmp_path, cited, [piped])[0]
    negated = _call(f"cd wt && {cited}", 0)
    assert _parted(tmp_path, cited, [negated]) == []
    assert "doesn't tell" in _parted(tmp_path, cited, [{**negated, "exit": 1}])[0]
    assert _parted(tmp_path, cited, [_call(ABSENT, 0)], "behaviour") == []


@pytest.mark.portable
def test_an_answer_record_is_a_vouched_record(tmp_path) -> None:
    """257 R12: a round's answered record is one the ledger vouches for, so the landing names one
    the script didn't write, and not one it did."""
    assert "build/round-*.answered.md" in factory.RECORD_GLOBS
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 2)
    report = folder / "build" / "round-2.md"
    assert factory.record_answer(root, folder, report, "D1", None)
    assert factory.landing.forged_records(root, folder) == []
    record = folder / "build" / "round-2.answered.md"
    record.write_text(record.read_text(encoding="utf-8").replace("D1", "D9"), encoding="utf-8")
    assert factory.landing.forged_records(root, folder) == ["build/round-2.answered.md"]


# ---------------------------------------------------------------- 263: what actually ran

PROBE = "python3 -I -c \"\nimport json\nprint(json.dumps({1: 2}))\nprint('done')\n\""


def test_a_multi_line_citation_reads_as_it_ran(tmp_path) -> None:
    """263: a citation whose quote or heredoc is still open at a line's end reads on until it
    closes, and matches the record as run; one the record doesn't hold still never ran; the
    citation after it is read on its own."""
    heredoc = "cat <<'EOF' > a.txt\none $x\n## not a heading\nEOF"
    single = "sh -c '\necho \"one\"\necho two\n'"
    calls = [_call(PROBE, 0), _call(heredoc, 0), _call(single, 0), _call("git status", 0)]
    indented = PROBE.replace("\n", "\n  ")
    for cited in (PROBE, indented, heredoc, single, "cat <<-EOF\n\tx\n\tEOF"):
        reply = f"Done.\n\n## Evidence\n\n$ {cited}\n$ git status\n"
        found = _judged(tmp_path, "build/round-1.md", reply,
                        [*calls, _call("cat <<-EOF\n\tx\n\tEOF", 0)])  # fmt: skip
        assert found == [], (cited, found)
    assert factory.evidence.cited_commands(f"## Evidence\n\n$ {PROBE}\n$ git status\n") == [
        PROBE, "git status"
    ]  # fmt: skip
    other = PROBE.replace("done", "gone")
    found = _judged(tmp_path, "build/round-1.md", f"Done.\n\n## Evidence\n\n$ {other}\n", calls)
    assert len(found) == 1 and "the session never ran it" in found[0], found
    found = _judged(tmp_path, "build/round-1.md", f"Done.\n\n## Evidence\n\n$ {PROBE}\n", [])
    assert len(found) == 1 and "the session never ran it" in found[0], found
    assert factory.evidence.cited_commands('## Evidence\n\n$ echo "a\\"\nb"\n$ ls\n') == [
        'echo "a\\"\nb"',
        "ls",
    ], "an escaped quote leaves it open"
    assert factory.evidence.cited_commands("## Evidence\n\n$ echo it\\'s\n$ ls\n") == [
        "echo it\\'s",
        "ls",
    ]
    assert factory.evidence.cited_commands('## Evidence\n\n$ cat <<< "x"\n$ ls\n') == [
        'cat <<< "x"',
        "ls",
    ]


# 542's landing behaviour check, its script and paths shortened: a chain that writes a script with
# a heredoc, then runs it on the line after `EOF`, all one call.
E2E = (
    'S=/opt/e2e; mkdir "$S" && git init -q "$S/repo" && cat > "$S/e2e.py" <<\'EOF\'\n'
    "import sys\nfor url in sys.argv:\n    print(url)\nEOF"
)
E2E_RUN = 'uv run --quiet --no-project python -I -B "$S/e2e.py" "$S" "$PWD"'


def test_a_citation_going_on_after_its_heredoc_names_its_call(tmp_path) -> None:
    """544 R1: 542's shape. A citation whose lines go on after its heredoc's `EOF` names the one
    call that ran all of it, with that call's exit, up to the next `$ ` line, fence or `## `
    heading, led by a `cd` home or not; one no call ran as cited is still refused."""
    whole = f"{E2E}\n{E2E_RUN}"
    ran = [_call(whole, 0, "a url"), _call("git status", 0)]

    def of(evidence: str, calls: list[dict], role: str = "builder") -> list[str]:
        rel = "reviews/round-1/behaviour.md" if role == "behaviour" else "build/round-1.md"
        return _judged(tmp_path, rel, f"Done.\n\n## Evidence\n\n{evidence}", calls, role=role)

    for evidence in (
        f"```\n$ {whole}\n$ git status\n```\n\nThat is all of it.\n",
        f"```\n$ git status\n$ {whole}\n```\n\nThat is all of it.\n",
        f"$ {whole}\n\n## More\n\nWords.\n",
        f"$ cd <path-to-clone> && {whole}\n",
    ):
        assert of(evidence, ran) == [], evidence
        assert of(evidence, ran, "behaviour") == [], evidence
    # Its exit is the call's, for the builder; a refused or unfinished run says so.
    assert "its last run exited 3" in of(f"$ {whole}\n", [_call(whole, 3)])[0]
    found = of(f"$ {whole}\n", [_call(whole, None, why="it ran in the background")], "behaviour")
    assert len(found) == 1 and factory.evidence.CITED_NO_EXIT in found[0], found
    refused = _call(whole, None, why=f"{factory.evidence.REFUSED_BEFORE_RUN[0]} x")
    found = of(f"$ {whole}\n", [refused], "behaviour")
    assert len(found) == 1 and factory.evidence.CITED_REFUSED in found[0], found
    # No call ran it as cited: the line after differs, is missing, or ran in a call of its own.
    for calls in (
        [_call(f"{E2E}\n{E2E_RUN} --other", 0)],
        [_call(f"{E2E}\n{E2E_RUN}\ngit status", 0)],
        [_call(E2E_RUN, 0)],
        [],
    ):
        for role in ("builder", "behaviour"):
            found = of(f"$ {whole}\n", calls, role)
            assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (calls, found)


def test_output_pasted_under_a_heredoc_citation_breaks_nothing(tmp_path) -> None:
    """544 R1: lines after a cited heredoc that no call ran are pasted output, as ever: the
    citation is read through its `EOF`, a quote they leave open takes no citation after it, and
    one cited twice with other output is refused once."""
    ran = [_call(E2E, 0), _call("git status", 0)]
    pasted = "it didn't fail\n"
    reply = f"Done.\n\n## Evidence\n\n```\n$ {E2E}\n{pasted}$ git status\n```\n"
    assert _judged(tmp_path, "build/round-1.md", reply, ran) == []
    assert factory.evidence.cited_commands(reply) == [E2E, "git status"]
    found = _judged(tmp_path, "build/round-1.md", reply, ran[:1])
    assert len(found) == 1 and "`git status`" in found[0], found
    twice = f"Done.\n\n## Evidence\n\n$ {E2E}\n{pasted}$ {E2E}\n"
    assert len(_judged(tmp_path, "build/round-1.md", twice, [_call("ls", 0)])) == 1


def test_the_latest_run_wins_whole_or_part(tmp_path) -> None:
    """263: a citation is judged by its latest run, whole or as a part whose exit the call tells:
    a later green `fix && X` clears an earlier red `X`, a later red `X` fails an earlier green
    chain, and a later part whose exit doesn't tell never outranks a whole run."""
    check = "npm run check"
    red, green = _call(check, 2, "1 failed"), _call(check, 0)
    fixed = _call(f"sed -i '' s/a/b/ t.js && {check}", 0)
    assert _parted(tmp_path, check, [red, fixed]) == []
    reply = f"Done.\n\n## Evidence\n\n$ {check}\n"
    assert _judged(tmp_path, "build/round-1.md", reply, [red], [fixed]) == [], "across runs too"
    assert _parted(tmp_path, check, [fixed, red]) == [
        f"build/round-1.md: `{check}`: its last run exited 2"
    ]
    assert _parted(tmp_path, check, [green, _call(f"{check} | tail -3", 0)]) == []
    assert _parted(tmp_path, check, [red, _call(f"{check} | tail -3", 0)]) == [
        f"build/round-1.md: `{check}`: its last run exited 2"
    ], "an untelling part never clears a red whole run"
    masked = _call(f"cd wt; {check} || true", 0)
    assert _parted(tmp_path, check, [red, masked])[0].endswith("its last run exited 2")


def test_a_piped_part_says_how_to_cite_it(tmp_path) -> None:
    """263: a cited command run piped into another is refused, the pipeline's exit being its last
    stage's, and the refusal names the pipe and both ways to cite it; after an unconditional
    `set -o pipefail` in the same call, every stage's exit is told by the pipeline's."""
    pytest_ = "uv run --group dev pytest -q tests/test_a.py"
    piped = f"{pytest_} 2>&1 | tail -3"
    assert _parted(tmp_path, pytest_, [_call(piped, 0, "1 failed")]) == [
        f"build/round-1.md: `{pytest_}`: it ran only as part of `{piped}`, whose exit is its "
        "pipe's last stage's: run it unpiped, or after `set -o pipefail`"
    ]
    for pipefail in ("set -o pipefail; ", "set -euo pipefail\n", "cd wt; set -o pipefail && "):
        run = _call(f"{pipefail}{piped}", 0)
        assert _parted(tmp_path, pytest_, [run]) == [], pipefail
        red = _parted(tmp_path, pytest_, [{**run, "exit": 1}])
        assert len(red) == 1 and "unpiped" not in red[0], (pipefail, red)
    assert _parted(tmp_path, pytest_, [_call(f"set -o pipefail; {piped}", 1)]) == [
        f"build/round-1.md: `{pytest_}`: its last run exited 1"
    ], "a red pipe under pipefail is the stage's red"
    for unsure in ("a || set -o pipefail; ", "cd wt && set -o pipefail; ", "set +o pipefail; ",
                   "set -o pipefail | cat; ", "echo set -o pipefail; "):  # fmt: skip
        found = _parted(tmp_path, pytest_, [_call(f"{unsure}{piped}", 0)])
        assert "run it unpiped, or after `set -o pipefail`" in found[0], unsure
    found = _parted(tmp_path, pytest_, [_call(f"{pytest_} && make", 1)])
    assert found[0].endswith("run it on its own, or join it with `&&`"), "no pipe, 259's words"


# ---------------------------------------------------------------- 300: the path placeholder


def test_a_placeholder_citation_matches_its_checkouts_run(tmp_path) -> None:
    """300: a citation that writes `<path-to-clone>` for the main checkout's path, or for a
    worktree under `.claude/worktrees/`, matches the run of the command by that path, whole or as
    a part, and is judged on it; a raw path cited matches as the record writes it; a
    `<path-to-clone>` that stands for any other path still never ran."""
    root = _change(tmp_path)
    tree = root / ".claude" / "worktrees" / NAME
    script = "uv run --quiet --script {}/scripts/sdlc.py config"
    by_tree = _call(script.format(tree), 0)
    for cited in (script.format("<path-to-clone>"),
                  script.format(f"<path-to-clone>/.claude/worktrees/{NAME}"),
                  script.format(tree)):  # fmt: skip
        assert _parted(tmp_path, cited, [by_tree], "behaviour") == [], cited
        assert _parted(tmp_path, cited, [by_tree]) == [], cited
    by_main = _call(script.format(root), 0)
    for cited in (script.format("<path-to-clone>"), script.format(root)):
        assert _parted(tmp_path, cited, [by_main]) == [], cited
    red = _parted(tmp_path, script.format("<path-to-clone>"), [{**by_tree, "exit": 1}])
    assert red == [
        f"build/round-1.md: `{script.format('<path-to-clone>')}`: its last run exited 1"
    ], "judged on that run"
    chained = _call(f"cd {tree} && uv run --group dev pytest -q tests/test_a.py", 0)
    cited = "cd <path-to-clone> && uv run --group dev pytest -q tests/test_a.py"
    assert _parted(tmp_path, cited, [chained]) == []
    listed = _call(f"ls {tree}/build && ls", 0)
    assert _parted(tmp_path, "ls <path-to-clone>/build", [listed]) == []
    for elsewhere in (Path("/opt/elsewhere"), Path.home() / "elsewhere", root.parent / "other"):
        found = _parted(tmp_path, script.format("<path-to-clone>"),
                        [_call(script.format(elsewhere), 0)], "behaviour")  # fmt: skip
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], elsewhere


def test_a_worktree_citation_borrows_no_other_checkouts_run(tmp_path) -> None:
    """300, round 1: the match is one way. A citation that spells out a worktree's path matches
    only that worktree's runs, so a red run there followed by a green run in the main checkout
    still reads red; only a bare `<path-to-clone>` may also stand for this change's own worktree,
    never another change's."""
    root = _change(tmp_path)
    tree, other = (root / ".claude" / "worktrees" / name for name in (NAME, "999-other"))
    script = "uv run --quiet --script {}/scripts/sdlc.py config"
    spelled = script.format(f"<path-to-clone>/.claude/worktrees/{NAME}")
    red, green = _call(script.format(tree), 1), _call(script.format(root), 0)
    for cited in (spelled, script.format(tree)):
        assert _parted(tmp_path, cited, [red, green]) == [
            f"build/round-1.md: `{spelled}`: its last run exited 1"
        ], cited
    check = "cd {} && ./check.sh"
    gate = check.format(f"<path-to-clone>/.claude/worktrees/{NAME}")
    runs = [_call(check.format(tree), 1), _call(check.format(root), 0)]
    assert _parted(tmp_path, gate, runs) == [f"build/round-1.md: `{gate}`: its last run exited 1"]
    assert _parted(tmp_path, "./check.sh", runs) == [], "a part's own run, as before"
    for cited in (spelled, script.format("<path-to-clone>")):
        found = _parted(tmp_path, cited, [_call(script.format(other), 0)], "behaviour")
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], cited
    found = _parted(tmp_path, spelled, [green], "behaviour")
    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], "main's isn't its"
    theirs = script.format("<path-to-clone>/.claude/worktrees/999-other")
    assert _parted(tmp_path, theirs, [_call(script.format(other), 0)]) == [], "as it ran"


def test_a_bare_number_citation_of_its_own_folder_matches_its_run(tmp_path) -> None:
    """498: a reply is read through `_own_folder()` then `_placeholders()`, as the record was
    written, so a citation of the change's own folder by its bare number, `work/NNN`,
    `work/NNN/…` or `work/NNN*`, matches the run the record holds by the full name; another
    change's bare number, or a command that never ran, is still refused as never ran."""
    _change(tmp_path)
    number = NAME.split("-", 1)[0]
    for ran, cited in ((f"ls .sdlc/work/{NAME}/build", f"ls .sdlc/work/{number}/build"),
                       (f"ls .sdlc/work/{NAME}/build", f"ls .sdlc/work/{NAME}/build"),
                       (f"ls .sdlc/work/{number}", f"ls .sdlc/work/{number}"),
                       (f"ls -d .sdlc/work/{number}*", f"ls -d .sdlc/work/{number}*")):  # fmt: skip
        assert _parted(tmp_path, cited, [_call(ran, 0)]) == [], cited
    listed = _call(f"ls .sdlc/work/{NAME}/build", 0)
    other = "999"
    for cited in (f"ls .sdlc/work/{other}/build", f"ls .sdlc/work/{number}/spec"):
        found = _parted(tmp_path, cited, [listed])
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], cited


PYTEST = "uv run --group dev pytest -q tests/test_a.py"


def test_a_cd_into_the_session_s_own_checkout_is_satisfied(tmp_path) -> None:
    """305: a cited leading `cd <dir> && `, `<dir>` the session's own checkout, written as a path
    or as `<path-to-clone>`, is satisfied by the session having run there, and the rest of the
    chain is judged as cited: green passes, red is still red, a `!` still expects non-zero."""
    root = _change(tmp_path)
    for cited in (f"cd <path-to-clone> && {PYTEST}", f"cd {root} && {PYTEST}",
                  f"cd '{root}/' && {PYTEST}"):  # fmt: skip
        assert _parted(tmp_path, cited, [_call(PYTEST, 0)]) == [], cited
        assert _parted(tmp_path, cited, [_call(PYTEST, 0)], "behaviour") == [], cited
    cited = f"cd <path-to-clone> && {PYTEST}"
    assert _parted(tmp_path, cited, [_call(PYTEST, 1)]) == [
        f"build/round-1.md: `{cited}`: its last run exited 1"
    ], "the rest is judged as cited"
    assert _parted(tmp_path, f"! cd <path-to-clone> && {ABSENT}", [_call(ABSENT, 1)]) == []
    assert _parted(tmp_path, f"cd <path-to-clone> && {PYTEST} | tail -3",
                   [_call(f"{PYTEST} | tail -3", 0)]) == [], "the rest matches whole"  # fmt: skip


def _in_tree(tmp_path, cited: str, calls: list[dict]) -> list[str]:
    """`evidence_problems()` on a builder reply citing `cited`, filed in a real worktree of the
    repo under `.claude/worktrees/`, whose session ran `calls` there."""
    root = tmp_path / "repo"
    tree = root / ".claude" / "worktrees" / NAME
    if not tree.exists():
        _change(tmp_path)
        _git(root, "worktree", "add", "-q", "-b", "305-tree", str(tree), "main")
    folder = tree / ".sdlc" / "work" / NAME
    path = folder / "build" / "round-1.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"Done.\n\n## Evidence\n\n$ {cited}\n", encoding="utf-8")
    record = factory.evidence.evidence_record(folder, path)
    if record.exists():
        record.unlink()
    factory.evidence.write_evidence_record(tree, folder, path, "s-1", "build", calls)
    return factory.evidence.evidence_problems(tree, folder, path, "builder")


def test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied(tmp_path) -> None:
    """305: in a change's own worktree, a `cd` into it, spelled out, raw or as the bare
    `<path-to-clone>` (300's one-way rule), is satisfied; one into another change's worktree
    still has to have run."""
    tree = tmp_path / "repo" / ".claude" / "worktrees" / NAME
    for dir in (f"<path-to-clone>/.claude/worktrees/{NAME}", "<path-to-clone>", tree):
        cited = f"cd {dir} && {PYTEST}"
        assert _in_tree(tmp_path, cited, [_call(PYTEST, 0)]) == [], cited
    theirs = f"cd <path-to-clone>/.claude/worktrees/999-other && {PYTEST}"
    found = _in_tree(tmp_path, theirs, [_call(PYTEST, 0)])
    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
    home = f"cd <path-to-clone>/.claude/worktrees/{NAME} && {PYTEST}"
    stayed = [_call(f"cd {tree} && ls", 0), _call(f"cd {tree}/; true", 0), _call(PYTEST, 0)]
    assert _in_tree(tmp_path, home, stayed) == [], "a cd home is no move"
    main = tmp_path / "repo"
    for ran in ([_call(f"cd {main} && {PYTEST}", 0)], [_call(f"cd {main}", 0), _call(PYTEST, 0)]):
        found = _in_tree(tmp_path, home, ran)
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], ran


def test_a_cd_elsewhere_still_has_to_have_run(tmp_path) -> None:
    """305: a `cd` into any other directory still has to have run, and so does one into the
    session's own checkout once the session moved away from it: the refusals read as before."""
    _change(tmp_path)
    for dir in ("/opt/elsewhere", "build", "<path-to-clone>/build", ".."):
        cited = f"cd {dir} && {PYTEST}"
        found = _parted(tmp_path, cited, [_call(PYTEST, 0)])
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], dir
    moved = [_call("cd /opt/elsewhere", 0), _call(PYTEST, 0)]
    found = _parted(tmp_path, f"cd <path-to-clone> && {PYTEST}", moved)
    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], "it moved away"
    for moving in (f"cd /opt/elsewhere && {ABSENT}", "{ cd /opt/x; }",
                   "for d in /opt/x; do cd $d; done",
                   "if true; then cd /opt/x; else cd /; fi"):  # fmt: skip
        found = _parted(tmp_path, f"cd <path-to-clone> && {PYTEST}",
                        [_call(moving, 0), _call(PYTEST, 0)])  # fmt: skip
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], moving
    root = tmp_path / "repo"
    stayed = [_call(f"cd {root} && ls", 0), _call(f"cd {root}; true", 0), _call(PYTEST, 0)]
    assert _parted(tmp_path, f"cd <path-to-clone> && {PYTEST}", stayed) == [], "a cd home"
    found = _parted(tmp_path, f"cd <path-to-clone> || {PYTEST}", [_call(PYTEST, 0)])
    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], "only `&&`"


def test_a_negated_pipefail_red_tells_only_the_last_stage(tmp_path) -> None:
    """300: under `set -o pipefail`, a non-zero exit of a pipeline whose earlier stage a `! `
    citation names doesn't tell that stage's: a later stage may have failed. Its exit 0 still
    tells, and a plain citation's red is still the stage's red."""
    cited, piped = f"! {ABSENT}", f"set -o pipefail; {ABSENT} | head -3"
    found = _parted(tmp_path, cited, [_call(piped, 1)])
    assert len(found) == 1 and "doesn't tell" in found[0], found
    assert found[0].endswith("run it on its own") and "&&" not in found[0], "`&&` can't tell a `!`"
    assert _parted(tmp_path, cited, [_call(piped, 0)]) == [
        f"build/round-1.md: `{cited}`: its last run exited 0, where `!` expects a non-zero exit"
    ]
    last = f"set -o pipefail; git status | {ABSENT}"
    assert _parted(tmp_path, cited, [_call(last, 1)]) == [], "the last stage's exit is its own"
    assert _parted(tmp_path, ABSENT, [_call(piped, 1)]) == [
        f"build/round-1.md: `{ABSENT}`: its last run exited 1"
    ]


# ---------------------------------------------------------------- 278: a file read, cited as run

READ_WITH_READ = (
    "if you read it with Read, it is no command: cite what you ran, or name the file in prose"
)


def test_a_cited_file_read_never_run_says_so(tmp_path) -> None:
    """278: a cited `cat`, `head`, `tail` or `sed -n` of a file the session never ran is still
    refused, and its refusal says a file read with the Read tool is no command, to cite what ran
    or name the file in prose; any other command never run keeps 244's words, and a file read the
    session did run still passes."""
    gate = ".sdlc/work/NNN-slug/build/round-1.gate.md"
    for cited in (f"cat {gate}", f"head -20 {gate}", f"tail -n 5 {gate}", f"sed -n '1,9p' {gate}"):
        found = _parted(tmp_path, cited, [_call("git status", 0)], "behaviour")
        assert found == [
            f"reviews/round-1/behaviour.md: `{cited}`: the session never ran it; " + READ_WITH_READ
        ], found
        assert _parted(tmp_path, cited, [_call(cited, 0)], "behaviour") == [], cited
    for other in ("uv run pytest -q t.py", "cat", "sed 's/a/b/' f.md", "cat a.md | wc -l"):
        found = _parted(tmp_path, other, [_call("git status", 0)], "behaviour")
        assert found == [f"reviews/round-1/behaviour.md: `{other}`: the session never ran it"], (
            other,
            found,
        )


@pytest.mark.portable
def test_the_behaviour_brief_cites_only_what_ran_in_a_shell() -> None:
    """278: the behaviour check's brief says, where it asks for `## Evidence` and where it names
    the gate record, that a file read with the Read tool is no command: it is named in prose,
    never cited as a `$ ` line."""
    text = " ".join((AGENTS / "reviewer-behaviour.md").read_text(encoding="utf-8").split())
    said = "cite only a command you ran in a shell"
    assert said in text, said
    assert (
        "A file you read with the Read tool is no command: name it in prose, never as a `$ ` line"
        in text
    )
    gate, evidence = text.index("## What you're given"), text.index("End with `## Evidence`")
    assert text.count("Read tool is no command") == 2, "said at the gate record and at Evidence"
    assert text.index("Read tool is no command") < text.index("## What to run"), gate
    assert text.rindex("Read tool is no command") > evidence


@pytest.mark.portable
def test_the_behaviour_brief_names_the_placeholder_form() -> None:
    """300: where the behaviour check's brief asks for `## Evidence`, it allows `<path-to-clone>`
    for the checkout's path or the worktree's, in the one form the check reads, and says to cite
    a variable as it ran, never the value it held."""
    text = " ".join((AGENTS / "reviewer-behaviour.md").read_text(encoding="utf-8").split())
    evidence = text[text.index("End with `## Evidence`") :]
    placeholder = "`<path-to-clone>` for the main checkout's path or your worktree's"
    variable = 'cite a variable as you ran it (`$S`, `"$PWD"`), never the value it held'
    for said in (placeholder, variable):
        assert said in evidence, said


def test_the_mend_markers_are_the_evidence_wordings() -> None:
    """292 R6: `mend_causes()` reads each evidence refusal's words from `evidence.py` itself, so
    the wording lives in one place: each of `MEND_MARKERS`' evidence markers is the module's
    object."""
    names = ("EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
             "READ_NOT_RUN", "CITED_NEVER_RAN", "CITED_NO_EXIT", "CITED_PART_RUN",
             "CITED_RED_RUN", "CITED_REFUSED", "CITED_HOOK_REFUSED")  # fmt: skip
    markers = [marker for marker, _ in factory.MEND_MARKERS]
    for name in names:
        wording = getattr(factory.evidence, name)
        assert any(marker is wording for marker in markers), name


# ---------------------------------------------------------------- 322: a run refused before it ran

NO_VERDICT = (
    "The server-side auto mode classifier gave no verdict for Bash: another call in this response "
    "was changed after auto mode reviewed it, or could not be confirmed unchanged"
)
DENIED = "Permission for this action was denied by the Claude Code auto mode classifier. Reason: x"
TIMED_OUT = "Command timed out after 2m 0.0s"


@pytest.mark.portable
def test_a_refusal_is_only_the_harness_s_words() -> None:
    """322 R1: a call with no exit whose why starts with one of the harness's refusal wordings is
    refused before it ran; any other call with no exit, and any call with an exit whatever it
    printed, is not."""
    refused = factory.evidence._refused
    for why in (NO_VERDICT, DENIED):
        assert refused(_call(PYTEST, None, why=why)), why
    for why in ("no result came", "it ran in the background",
                "its echoed exit isn't in its output", "its result didn't say whether it failed",
                TIMED_OUT, "Error: boom", None):  # fmt: skip
        assert not refused(_call(PYTEST, None, why=why)), why
    for exit in (0, 1):
        assert not refused(_call(PYTEST, exit, output=f"{NO_VERDICT}\n{DENIED}", why=NO_VERDICT))


def _marked(
    denied_event: bool,
    meta: bool,
    words: str = "pwsh exited with code 1",
    hook: bool = False,
    tool: str = "PowerShell",
) -> str:
    """A one-call `tool` stream (`PowerShell` unless named) in the captured shape
    (`stream-powershell-calls.jsonl`), its error result marked as never executed by a
    `permission_denied` event, a `non_execution_kind` on its `tool_result_meta`, both or neither;
    `hook`, the meta says a hook refused it, as `stream-hook-refusal.jsonl`'s does."""
    use = {"type": "tool_use", "id": "toolu_x", "name": tool,
           "input": {"command": PYTEST, "description": "x"}}  # fmt: skip
    lines: list[dict] = [
        {"type": "system", "subtype": "init", "session_id": "s"},
        {"type": "assistant", "message": {"content": [use]}, "parent_tool_use_id": None},
    ]
    if denied_event:
        lines.append({"type": "system", "subtype": "permission_denied", "tool_name": tool,
                      "tool_use_id": "toolu_x", "message": words})  # fmt: skip
    result = {"type": "tool_result", "tool_use_id": "toolu_x", "content": words, "is_error": True}
    entry = {"id": "toolu_x", "permission_decision": {"decision": "reject", "source": "config"}}
    if meta:
        entry["non_execution_kind"] = "permission-rule" if hook else "user-rejected"
    if hook:
        entry["refused_by"] = "hook"
    lines.append({"type": "user", "message": {"content": [result]}, "parent_tool_use_id": None,
                  "tool_use_result": f"Error: {words}", "tool_result_meta": [entry]})  # fmt: skip
    return "\n".join(json.dumps(line) for line in lines) + "\n"


@pytest.mark.portable
@pytest.mark.parametrize("tool", ["PowerShell", "Bash"])
@pytest.mark.parametrize("denied_event, meta", [(True, False), (False, True), (True, True)])
def test_a_call_the_stream_marks_as_never_run_is_refused(denied_event, meta, tool) -> None:
    """424: a call the stream marks as not executed, by a `permission_denied` event for its id or
    a `non_execution_kind` on its result's meta, is refused before it ran whatever its words,
    which stay in its `why`; the same error with no marker is a run with no exit, as before. A
    marked `Bash` call reads the same as a marked `PowerShell` one (D1, both tools)."""
    [call] = factory.evidence.session_calls(_marked(denied_event, meta, tool=tool))
    assert call["exit"] is None and factory.evidence._refused(call), call
    assert call["why"] == f"{factory.evidence.NOT_EXECUTED}pwsh exited with code 1"
    [plain] = factory.evidence.session_calls(_marked(False, False, tool=tool))
    assert plain["why"] == "pwsh exited with code 1" and not factory.evidence._refused(plain)
    marked = factory.evidence.session_calls(_marked(denied_event, meta, words=DENIED, tool=tool))
    assert factory.evidence._refused(marked[0]) and DENIED in marked[0]["why"]


@pytest.mark.portable
def test_a_hook_s_marked_refusal_reads_as_before() -> None:
    """424: a `non_execution_kind` a hook's refusal carries (`refused_by: "hook"`) leaves the call
    as 402 reads it, the hook's words its `why`, never `NOT_EXECUTED`."""
    words = "PreToolUse:PowerShell hook error: the guard refuses it"
    [call] = factory.evidence.session_calls(_marked(False, True, words=words, hook=True))
    assert call["why"] == words and factory.evidence._hook_refused(call), call
    assert not factory.evidence._refused(call)
    [call] = factory.evidence.session_calls(_marked(False, True, hook=True))
    assert call["why"] == "pwsh exited with code 1" and not factory.evidence._refused(call)


@pytest.mark.parametrize("tool", ["PowerShell", "Bash"])
def test_a_marked_refusal_is_cited_as_refused_through_the_record(tmp_path, tool) -> None:
    """424: written to the record and read back, the marked call is still no run: cited alone it
    is `CITED_REFUSED` naming its words, and an earlier green run decides, for a `Bash` call as
    for a `PowerShell` one (D1)."""
    reply = f"Built.\n\n## Evidence\n\n$ {PYTEST}\n"
    found, _ = _streamed(tmp_path, reply, _marked(True, True, tool=tool))
    assert len(found) == 1 and factory.evidence.CITED_REFUSED in found[0], found
    assert "pwsh exited with code 1" in found[0] and "no exit" not in found[0], found
    green = _stream((PYTEST, "58 passed", False))
    found, _ = _streamed(tmp_path, reply, green, _marked(False, True, tool=tool))
    assert found == [], found


def _streamed(tmp_path, reply: str, *streams: str, role: str = "builder") -> tuple[list, Path]:
    """`evidence_problems()` on `reply` as `role`'s, its record written from each stream in turn
    through `session_calls()`, one `## Run` each; and the record's path."""
    root = tmp_path / "repo"
    if not root.exists():
        root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    rel = "build/round-1.md" if role == "builder" else "reviews/round-1/behaviour.md"
    path = folder / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(reply, encoding="utf-8")
    record = factory.evidence.evidence_record(folder, path)
    if record.exists():
        record.unlink()
    for k, stream in enumerate(streams, 1):
        calls = factory.evidence.session_calls(stream)
        factory.evidence.write_evidence_record(root, folder, path, f"s-{k}", "build", calls)
    return factory.evidence.evidence_problems(root, folder, path, role), record


def test_a_refused_run_is_no_run_for_judging(tmp_path) -> None:
    """322 R2: 2026-12-08-19's shape: the cited command ran green, then the harness refused it
    in the same run and again in the mend's run; it is judged by the green run. Red, it is red
    for the builder and no stop for the behaviour check."""
    reply = f"Built.\n\n## Evidence\n\n$ {PYTEST}\n"
    for exit, want in ((0, []), (1, [f"build/round-1.md: `{PYTEST}`: its last run exited 1"])):
        ran = ("58 passed", False) if exit == 0 else ("Exit code 1\n1 failed", True)
        first = _stream(("git status", "", False), (PYTEST, *ran), (PYTEST, NO_VERDICT, True))
        mend = _stream((PYTEST, NO_VERDICT, True), ("ls", "a", False))
        found, _ = _streamed(tmp_path, reply, first, mend)
        assert found == want, (exit, found)
        found, _ = _streamed(tmp_path, reply, first, mend, role="behaviour")
        assert found == [], (exit, found)


def test_a_citation_only_refused_says_to_rerun_it_alone(tmp_path) -> None:
    """322 R3: a citation whose every run the harness refused is still a problem, in its own
    words: the latest refusal's why, and to run it again in a response of its own."""
    reply = f"Built.\n\n## Evidence\n\n$ {PYTEST}\n"
    for role in ("builder", "behaviour"):
        found, _ = _streamed(
            tmp_path,
            reply,
            _stream((PYTEST, DENIED, True)),
            _stream((PYTEST, NO_VERDICT, True)),
            role=role,
        )
        assert len(found) == 1, found
        [problem] = found
        assert factory.evidence.CITED_REFUSED in problem, problem
        assert NO_VERDICT[:60] in problem and DENIED[:40] not in problem, "the latest refusal"
        assert "in a response of its own" in problem, problem
        for other in (factory.evidence.CITED_NEVER_RAN, factory.evidence.CITED_NO_EXIT):
            assert other not in problem, problem
    # Round 1, code: a call printing the citation's `$ ` line never hides a refusal-only one.
    both = f"Built.\n\n## Evidence\n\n$ {PYTEST}\n$ ./check.sh\n"
    printed = _stream(
        ("cat build/round-0.md", f"## Evidence\n\n$ {PYTEST}", False),
        ("./check.sh", "ok", False),
        (PYTEST, NO_VERDICT, True),
    )
    found, _ = _streamed(tmp_path, both, printed)
    assert len(found) == 1 and factory.evidence.CITED_REFUSED in found[0], found
    assert f"`{PYTEST}`" in found[0], found


def test_a_run_that_started_with_no_exit_still_counts(tmp_path) -> None:
    """322 R4: a run that started and gave no exit (no result came, a timeout) is still the
    latest run, and its citation still has no exit."""
    reply = f"Built.\n\n## Evidence\n\n$ {PYTEST}\n"
    for after in (_stream((PYTEST, None, None)), _stream((PYTEST, TIMED_OUT, True))):
        found, _ = _streamed(tmp_path, reply, _stream((PYTEST, "58 passed", False)), after)
        assert len(found) == 1 and factory.evidence.CITED_NO_EXIT in found[0], found


def test_judging_never_rewrites_a_record(tmp_path) -> None:
    """322 R5: judging a record that holds refused calls leaves its bytes as they were, and a
    refusal is written as `Exit: none (<its first line>)`, as before."""
    reply = f"Built.\n\n## Evidence\n\n$ {PYTEST}\n"
    stream = _stream((PYTEST, "58 passed", False), (PYTEST, f"{NO_VERDICT}\nmore", True))
    _, record = _streamed(tmp_path, reply, stream)
    before = record.read_bytes()
    assert f"Exit: none ({NO_VERDICT})\n" in before.decode("utf-8")
    folder = record.parents[1]
    root = folder.parents[2]
    found = factory.evidence.evidence_problems(root, folder, folder / "build/round-1.md", "builder")
    assert found == [] and record.read_bytes() == before, found


# ---------------------------------------------------------------- 402: a hook's refusal, a `\\`

# A captured `claude -p --output-format stream-json` session: `find … -exec ls {} \;`, which ran,
# then `rm -rf scratch`, which a `PreToolUse` hook denied before it started.
HOOK_STREAM = Path(__file__).resolve().parent / "fixtures" / "stream-hook-refusal.jsonl"
FIND = 'find scratch -name "*.txt" -exec ls {} \\;'
RM = "rm -rf scratch"


def _hooked(tmp_path, *cited: str, role: str = "builder") -> list[str]:
    """`evidence_problems()` on `role`'s reply citing `cited`, its record the captured stream's."""
    reply = "Done.\n\n## Evidence\n\n```\n" + "".join(f"$ {c}\n" for c in cited) + "```\n"
    stream = HOOK_STREAM.read_text(encoding="utf-8")
    found, _ = _streamed(tmp_path, reply, stream, role=role)
    return found


@pytest.mark.portable
def test_the_fixture_holds_a_real_hook_refusal() -> None:
    """402: the captured stream's refused call reads with no exit and the hook's own words as its
    why, which `_hook_refused()` knows and `_refused()`, the harness's own refusals, doesn't."""
    calls = factory.evidence.session_calls(HOOK_STREAM.read_text(encoding="utf-8"))
    assert [c["command"] for c in calls] == [FIND, RM], calls
    found, refused = calls
    assert found["exit"] == 0 and not factory.evidence._hook_refused(found), found
    assert refused["exit"] is None, refused
    assert refused["why"].startswith("PreToolUse:Bash hook error: "), refused
    assert factory.evidence._hook_refused(refused) and not factory.evidence._refused(refused)
    for why in ("PreToolUse:PowerShell hook error: [h.sh]: no", "PreToolUse:Bash hook error: x"):
        assert factory.evidence._hook_refused(_call(RM, None, why=why)), why
    for why in ("no result came", "Error: PreToolUse:Bash hook error: x", DENIED, None):
        assert not factory.evidence._hook_refused(_call(RM, None, why=why)), why
    assert not factory.evidence._hook_refused(_call(RM, 1, why="PreToolUse:Bash hook error: x"))


def test_a_hook_refused_call_cited_negated_passes(tmp_path) -> None:
    """402: `! <command>` whose latest run a hook refused passes, for every role: the claim is
    that it doesn't run."""
    for role in ("builder", "behaviour"):
        assert _hooked(tmp_path, FIND, f"! {RM}", role=role) == [], role


def test_a_hook_refused_call_cited_plainly_says_a_hook_refused_it(tmp_path) -> None:
    """402: the same call cited plainly is one problem, for every role, saying a hook refused it
    and quoting the hook, never that the session never ran it or that its run has no exit."""
    for role in ("builder", "behaviour"):
        found = _hooked(tmp_path, FIND, RM, role=role)
        assert len(found) == 1, (role, found)
        [problem] = found
        assert f"`{RM}`" in problem and factory.evidence.CITED_HOOK_REFUSED in problem, problem
        assert "the guard refuses rm -rf" in problem, problem
        for other in (factory.evidence.CITED_NEVER_RAN, factory.evidence.CITED_NO_EXIT,
                      factory.evidence.CITED_REFUSED):  # fmt: skip
            assert other not in problem, problem


def test_a_hook_refused_part_never_passes(tmp_path) -> None:
    """402: only a call a hook refused whole is a refusal for `! `: a citation that is one part
    of a refused call is still a problem."""
    calls = [_call(f"{RM} && ls", None, why="PreToolUse:Bash hook error: no")]
    reply = f"Done.\n\n## Evidence\n\n$ ! {RM}\n"
    found = _judged(tmp_path, "build/round-1.md", reply, calls)
    assert len(found) == 1 and factory.evidence.CITED_HOOK_REFUSED in found[0], found


def test_a_doubled_backslash_citation_is_judged_against_its_run(tmp_path) -> None:
    """402: a citation matching no run as written, but one once each `\\\\` is read as `\\`, is
    judged against that run; a citation matching nothing either way never ran; the fallback goes
    one way only."""
    doubled = FIND.replace("\\", "\\\\")
    assert doubled != FIND
    assert _hooked(tmp_path, doubled) == []
    assert _hooked(tmp_path, f"! {RM}", doubled, role="behaviour") == []
    found = _hooked(tmp_path, doubled.replace("ls", "cat"))
    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
    # One level only: `\\\\` cited for a run of `\` doesn't match it.
    found = _hooked(tmp_path, FIND.replace("\\", "\\\\\\\\"))
    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
    rel = "build/round-1.md"
    # One way only: a run of `\\` is never matched by a citation of `\`.
    ran = [_call("printf 'a\\\\b'", 0)]
    found = _judged(tmp_path, rel, "Done.\n\n## Evidence\n\n$ printf 'a\\b'\n", ran)
    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
    # A citation that matches as written is judged as written, its red run red.
    both = [_call("printf 'a\\\\b'", 1), _call("printf 'a\\b'", 0)]
    found = _judged(tmp_path, rel, "Done.\n\n## Evidence\n\n$ printf 'a\\\\b'\n", both)
    assert len(found) == 1 and "its last run exited 1" in found[0], found
    # A doubled citation of a call the harness refused before it ran says so, as written would.
    refused = [_call("printf 'a\\b'", None, why=DENIED)]
    found = _judged(tmp_path, rel, "Done.\n\n## Evidence\n\n$ printf 'a\\\\b'\n", refused)
    assert len(found) == 1 and factory.evidence.CITED_REFUSED in found[0], found


# ---------------------------------------------------------------- 322: a `cd` home after a trip


def _tree_runs(tmp_path, cited: str, *runs: list[dict]) -> list[str]:
    """`evidence_problems()` on a builder reply citing `cited`, filed in a real worktree of the
    repo, its record holding one `## Run` per `runs`, each run's calls made there."""
    _in_tree(tmp_path, "true", [_call("true", 0)])
    tree = tmp_path / "repo" / ".claude" / "worktrees" / NAME
    folder = tree / ".sdlc" / "work" / NAME
    path = folder / "build" / "round-1.md"
    path.write_text(f"Done.\n\n## Evidence\n\n$ {cited}\n", encoding="utf-8")
    record = factory.evidence.evidence_record(folder, path)
    record.unlink()
    for k, calls in enumerate(runs, 1):
        factory.evidence.write_evidence_record(tree, folder, path, f"s-{k}", "build", calls)
    return factory.evidence.evidence_problems(tree, folder, path, "builder")


def test_a_cd_home_after_a_trip_elsewhere(tmp_path) -> None:
    """322 R6: 313's round-3 shape. A call that moved to a scratch folder and whose output ends
    with the harness's `Shell cwd was reset to <own>` brings the session home, so a home-led
    citation of a command run bare after it is satisfied; with no reset line, a reset to any other
    directory, or the line anywhere but last, the session stayed away. A later `## Run` starts at
    home, and a home-led citation is judged by its run at home, a bare one by its latest run."""
    tree = tmp_path / "repo" / ".claude" / "worktrees" / NAME
    main = tmp_path / "repo"
    trip = f"cd /opt/scratch/host && {ABSENT}"
    home = f"cd <path-to-clone> && {PYTEST}"
    spelled = f"cd <path-to-clone>/.claude/worktrees/{NAME} && {PYTEST}"
    reset = f"some output\nShell cwd was reset to {tree}"
    # (a)
    for cited in (home, spelled):
        found = _tree_runs(tmp_path, cited, [_call(trip, 0, reset), _call(PYTEST, 0)])
        assert found == [], (cited, found)
    # (b), (c)
    for output in ("some output", f"some output\nShell cwd was reset to {main}",
                   f"Shell cwd was reset to {tree}\nsome output"):  # fmt: skip
        found = _tree_runs(tmp_path, home, [_call(trip, 0, output), _call(PYTEST, 0)])
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (output, found)
    # (d)
    found = _tree_runs(tmp_path, home, [_call(trip, 0)], [_call(PYTEST, 0)])
    assert found == [], found
    # (e)
    calls = [_call(PYTEST, 0), _call(trip, 0), _call(PYTEST, 1)]
    assert _tree_runs(tmp_path, home, calls) == [], "judged by its run at home"
    assert _tree_runs(tmp_path, PYTEST, calls) == [
        f"build/round-1.md: `{PYTEST}`: its last run exited 1"
    ], "a bare citation by its latest run anywhere"
    # Round 1, test: a move only home brings the session back.
    back = [_call(trip, 0), _call(f"cd {tree} && ls", 0), _call(PYTEST, 0)]
    assert _tree_runs(tmp_path, home, back) == [], "a cd home after a trip"
    # Round 1, test: refused calls are skipped, a refused trip moving nothing.
    refused = [_call(PYTEST, 0), _call(PYTEST, None, why=NO_VERDICT),
               _call(trip, None, why=NO_VERDICT)]  # fmt: skip
    assert _tree_runs(tmp_path, home, refused) == [], "refusals left out of the walk"
    after = [_call(trip, None, why=NO_VERDICT), _call(PYTEST, 0)]
    assert _tree_runs(tmp_path, home, after) == [], "a refused trip never left home"
    # Round 1, test: R3 for a citation led by a `cd` home.
    found = _tree_runs(tmp_path, home, [_call(PYTEST, None, why=NO_VERDICT)])
    assert len(found) == 1 and factory.evidence.CITED_REFUSED in found[0], found
    assert factory.evidence.CITED_NEVER_RAN not in found[0], found


# 436's shape: a scratch-repo check that starts at home and moves away inside itself.
SCRATCH_TAIL = "uv run --script $S setup-commit"
SCRATCH = f"S=$PWD/scripts/sdlc.py; D=$(mktemp -d); cd $D && git init -q && {SCRATCH_TAIL}"


def test_a_cd_home_matches_a_whole_call_that_moves_later(tmp_path) -> None:
    """441: a citation `cd <own> && <rest>`, `<rest>` a call made at home recorded whole, counts as
    that call's run whatever `cd` the call makes after its start, for the builder and the
    behaviour check, in the main checkout or a worktree; a `!` before it still expects non-zero."""
    _change(tmp_path)
    cited = f"cd <path-to-clone> && {SCRATCH}"
    for role in ("builder", "behaviour"):
        assert _parted(tmp_path, cited, [_call(SCRATCH, 0)], role) == [], role
    ran = [_call(PYTEST, 0), _call(SCRATCH, 0), _call(PYTEST, 0)]
    assert _parted(tmp_path, cited, ran, "behaviour") == [], "started home after a call home"
    spelled = f"cd <path-to-clone>/.claude/worktrees/{NAME} && {SCRATCH}"
    in_tree = tmp_path / "tree"
    in_tree.mkdir()
    assert _tree_runs(in_tree, spelled, [_call(SCRATCH, 0)]) == [], "in a worktree"
    negated = f"! cd <path-to-clone> && {SCRATCH}"
    assert _parted(tmp_path, negated, [_call(SCRATCH, 1)]) == [], "a `!` of a red run"
    assert _parted(tmp_path, negated, [_call(SCRATCH, 0)]) == [
        f"build/round-1.md: `{negated}`: {factory.evidence.CITED_RED_RUN} 0, where `!` expects "
        "a non-zero exit"
    ], "a `!` of a green run"


def test_a_cd_home_still_refuses_a_part_after_a_move_or_a_call_made_away(tmp_path) -> None:
    """441: everything else reads as before: a `cd` home before only a part of a call that moved,
    the whole call made after the session moved away with no reset line, and a call made after
    one that moved, are each never run."""
    _change(tmp_path)
    part = f"cd <path-to-clone> && {SCRATCH_TAIL}"
    for role in ("builder", "behaviour"):
        found = _parted(tmp_path, part, [_call(SCRATCH, 0)], role)
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (role, found)
    away = [_call("cd /opt/elsewhere", 0), _call(SCRATCH, 0)]
    found = _parted(tmp_path, f"cd <path-to-clone> && {SCRATCH}", away)
    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
    after = [_call(SCRATCH, 0), _call(PYTEST, 0)]
    found = _parted(tmp_path, f"cd <path-to-clone> && {PYTEST}", after, "behaviour")
    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found


@pytest.mark.portable
def test_the_evidence_prompts_ask_for_a_response_of_its_own() -> None:
    """322 R8: the builder's and the behaviour check's prompts each say to run a command they
    will cite in a response of its own, and to run a refused one again that way."""
    for name in ("builder.md", "reviewer-behaviour.md"):
        text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
        assert "in a response of its own" in text, name
        assert "refused before it started" in text, name


# ---------------------------------------------------------------- 337: a copied reply

DIFF = "git diff"
READ = f"cd <path-to-clone>/.sdlc/work/{NAME} && cat intent.md; ls spec.md"


def _replied(
    tmp_path, cited: list[str], runs: list[tuple[str, str, list[dict]]], replaced: list[str] | None
) -> list[str]:
    """`evidence_problems()` on a behaviour check citing `cited`, its record holding one run per
    `(session, task, calls)` in `runs`, the last one's `Replaced:` the digest of `replaced`'s
    citations (none when None)."""
    root = tmp_path / "repo"
    if not root.exists():
        root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    path = folder / "reviews" / "round-1" / "behaviour.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = "".join(f"$ {c}\n" for c in cited)
    path.write_text(f"VERDICT: PASS\n\nIt ran.\n\n## Evidence\n\n{lines}", encoding="utf-8")
    record = factory.evidence.evidence_record(folder, path)
    if record.exists():
        record.unlink()
    digest = factory.evidence.citations_digest(replaced) if replaced is not None else None
    for k, (session, task, calls) in enumerate(runs, 1):
        mark = digest if k == len(runs) else None
        factory.evidence.write_evidence_record(root, folder, path, session, task, calls, mark)
    return factory.evidence.evidence_problems(root, folder, path, "behaviour")


def test_a_copied_reply_is_named_copied(tmp_path) -> None:
    """337 R7: 327's reask shape. A fresh session ran one read of the change's folder and returned
    its predecessor's `## Evidence` unchanged, citing commands it never ran: each citation no run
    holds is named as copied, in words of its own, never as never ran."""
    cited = [f"cd <path-to-clone> && {PYTEST}", "uv run python3 .sdlc/round-tests.py"]
    review = ("s-1", "review", [_call(READ, 1), _call(DIFF, 0)])
    reask = ("s-2", "reask", [_call(READ, 1)])
    found = _replied(tmp_path, cited, [review, reask], cited)
    assert len(found) == 2, found
    for problem, command in zip(found, cited, strict=True):
        assert problem == (
            f"reviews/round-1/behaviour.md: `{command}`: {factory.evidence.CITED_COPIED}"
        ), problem
        assert factory.evidence.CITED_NEVER_RAN not in problem, problem
    words = factory.evidence.CITED_COPIED
    assert "ran none" in words and "replaced" in words and "this session" in words, words


def test_a_session_that_ran_a_heredoc_citation_whole_copied_nothing(tmp_path) -> None:
    """544 R1, 337 R8: a session that ran a citation going on after its heredoc ran it itself, so
    a reply with the same citations as the one it replaced isn't copied."""
    cited = [f"{E2E}\n{E2E_RUN}", DIFF]
    replaced = [E2E, DIFF]
    found = _replied(tmp_path, cited, [("s-2", "reask", [_call(cited[0], 0)])], replaced)
    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found


def test_a_reply_is_copied_only_when_its_session_ran_none_of_it(tmp_path) -> None:
    """337 R8: a reply is judged as today, never named copied, when its session ran a cited
    command itself, when its citations differ from the reply it replaced, when its record holds
    no `Replaced:` line, and when the runs holding its citations are its own session's (a resumed
    builder mend)."""
    never = factory.evidence.CITED_NEVER_RAN
    cited = [PYTEST, "uv run python3 .sdlc/round-tests.py"]
    review = ("s-1", "review", [_call(DIFF, 0)])

    def today(runs: list, replaced: list[str] | None) -> None:
        found = _replied(tmp_path, cited, runs, replaced)
        assert found == _replied(tmp_path, cited, runs, None), "judged as with no line"
        assert len(found) == 1 and found[0].startswith(
            f"reviews/round-1/behaviour.md: `{cited[1]}`: {never}"
        ), found

    # The session ran one cited command itself: an honest reply, the same twice.
    today([review, ("s-2", "reask", [_call(READ, 1), _call(PYTEST, 0)])], cited)
    # Its citations differ from the reply it replaced.
    ran = ("s-1", "review", [_call(DIFF, 0), _call(PYTEST, 0)])
    reask = ("s-2", "reask", [_call(READ, 1)])
    today([ran, reask], [*cited, DIFF])
    # A record from before this change: no `Replaced:` line.
    today([ran, reask], None)
    # A resumed builder mend: the run that ran a citation is the latest run's own session.
    today([ran, ("s-1", "mend", [_call(READ, 1)])], cited)
    # Round 1, test: the session ran a cited command only as a part of a chain, or only bare
    # where the reply cites it led by a `cd` home: it ran it, so the reply isn't copied.
    for cites, reasked in (
        (cited, f"{PYTEST} && git status"),
        ([f"cd <path-to-clone> && {PYTEST}", cited[1]], PYTEST),
    ):
        reask = ("s-2", "reask", [_call(READ, 1), _call(reasked, 0)])
        found = _replied(tmp_path, cites, [review, reask], cites)
        assert len(found) == 1 and never in found[0], (reasked, found)
        assert factory.evidence.CITED_COPIED not in found[0], (reasked, found)


def test_a_copied_reply_keeps_every_problem(tmp_path) -> None:
    """337 R9: being copied excuses nothing. A copied reply mixing a command no run holds, one run
    with no exit and one run red: the never-ran one reads as copied, the no-exit one as today, and
    the red one, a behaviour check's finding, stays no problem; a copied reply whose citations
    all ran in an earlier session passes as today."""
    red, background = "./check.sh", "uv run pytest -q tests/test_b.py"
    cited = [PYTEST, red, background]
    why = "it ran in the background"
    review = ("s-1", "review", [_call(red, 1), _call(background, None, why=why)])
    reask = ("s-2", "reask", [_call(READ, 1)])
    found = _replied(tmp_path, cited, [review, reask], cited)
    assert found == [
        f"reviews/round-1/behaviour.md: `{PYTEST}`: {factory.evidence.CITED_COPIED}",
        f"reviews/round-1/behaviour.md: `{background}`: {factory.evidence.CITED_NO_EXIT} "
        "(it ran in the background)",
    ], found
    ran = ("s-1", "review", [_call(PYTEST, 0), _call(red, 0)])
    assert _replied(tmp_path, [PYTEST, red], [ran, reask], [PYTEST, red]) == []


# ---------------------------------------------------------- 337 D1: a failed call moves nothing


def test_a_failed_call_s_move_inside_the_checkout_moves_nothing(tmp_path) -> None:
    """337 R1, R2 (D1): a call that moved into a folder inside the session's own checkout and
    exited non-zero leaves the session at home, in a worktree's session and in the main
    checkout's; the same move exiting 0 still takes it away, as 305 and 322 read it; and the call
    that moved still didn't run at home, so citing its own command led by a `cd` home is refused."""
    tree = tmp_path / "repo" / ".claude" / "worktrees" / NAME
    home = f"cd <path-to-clone> && {PYTEST}"
    for into in (f"{tree}/.sdlc/work/{NAME}", f"<path-to-clone>/.claude/worktrees/{NAME}/plugins",
                 f".sdlc/work/{NAME}", "plugins/factory"):  # fmt: skip
        moving = f"cd {into} && cat intent.md; ls spec.md"
        assert _tree_runs(tmp_path, home, [_call(moving, 1), _call(PYTEST, 0)]) == [], into
        found = _tree_runs(tmp_path, home, [_call(moving, 0), _call(PYTEST, 0)])
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (into, found)
    # Round 1, code: an echoed exit is the command's, the shell call itself exited 0, so the
    # move carried; round 1, test: a call with no exit is read as one that moved.
    echoed = 'cd plugins/factory && false; echo "exit: $?"'
    background = _call(f"cd plugins/factory && {ABSENT}", None, why="it ran in the background")
    for ran in (_call(echoed, 1, "exit: 1"), background):
        found = _tree_runs(tmp_path, home, [ran, _call(PYTEST, 0)])
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (ran, found)
    moving = f"cd {tree}/.sdlc/work/{NAME} && cat intent.md; ls spec.md"
    found = _tree_runs(tmp_path, "cd <path-to-clone> && cat intent.md", [_call(moving, 1)])
    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], "R2"
    # The main checkout's own session.
    root = tmp_path / "repo"
    moving = f"cd {root}/.sdlc/work/{NAME} && cat intent.md; ls spec.md"
    assert _judged(tmp_path, "build/round-1.md", f"Done.\n\n## Evidence\n\n$ {home}\n",
                   [_call(moving, 1), _call(PYTEST, 0)]) == []  # fmt: skip


def test_a_failed_call_s_move_away_still_leaves(tmp_path) -> None:
    """337 R3 (D1): a failed call's move that isn't plainly inside the checkout still takes the
    session away: a `..`, `~`, `-`, a `$` expansion, a bare `cd` or `popd`, the main checkout
    from a worktree, and a relative move made while already away."""
    main = tmp_path / "repo"
    home = f"cd <path-to-clone> && {PYTEST}"
    _tree_runs(tmp_path, "true", [_call("true", 0)])
    for moving in ("cd .. && false", "cd ../x && false", "cd ~ && false", "cd - && false",
                   "cd $HOME/x && false", "cd && false", "pushd /opt/x && false",
                   "popd && false", f"cd {main} && false", f"cd {main}/.sdlc && false",
                   "cd `pwd`/x && false", "cd /opt/x && false",
                   "cd ..\\.. && false", "cd ..\\..\\x && false", "cd sub\\x && false",
                   "cd C:/other && false", "cd C:\\other && false",
                   "cd Env:/x && false"):  # fmt: skip
        found = _tree_runs(tmp_path, home, [_call(moving, 1), _call(PYTEST, 0)])
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (moving, found)
    away = [_call("cd /opt/x", 0), _call("cd sub && false", 1), _call(PYTEST, 0)]
    found = _tree_runs(tmp_path, home, away)
    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], "already away"
    # From the main checkout, a worktree under it is another checkout.
    tree = f"<path-to-clone>/.claude/worktrees/{NAME}"
    for into in (tree, ".claude/worktrees/x"):
        found = _judged(tmp_path, "build/round-1.md", f"Done.\n\n## Evidence\n\n$ {home}\n",
                        [_call(f"cd {into} && false", 1), _call(PYTEST, 0)])  # fmt: skip
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], into


@pytest.mark.parametrize("temp", [None, "/tmp"], ids=["own-temp", "linux-temp"])
def test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing(
    tmp_path, monkeypatch, temp
) -> None:
    """544: 540's shape. A scratch-repo step that moved under `<tmp>` and exited non-zero, with no
    reset line, leaves the session at home, so the command run bare after it, cited led by a `cd`
    home, is judged by that run's own exit. The step itself still didn't run at home. The same
    whether the temp folder is this machine's own or Linux's `/tmp` (548)."""
    if temp:
        monkeypatch.setattr(tempfile, "tempdir", temp)
    step = "perl -ni -e 'print unless /^```/' spec.md && uv run sdlc.py vet --strict"
    home = f"cd <path-to-clone>/.claude/worktrees/{NAME} && {PYTEST}"
    for into in ("<tmp>/tmp.a1/host", '"<tmp>/tmp.a1/a host/"'):
        moving = _call(f"cd {into} && {step}", 1, "001: spec.md is unfilled")
        assert _tree_runs(tmp_path, home, [moving, _call(PYTEST, 0, "4 passed")]) == [], into
        found = _tree_runs(tmp_path, home, [moving, _call(PYTEST, 1)])
        assert len(found) == 1 and "its last run exited 1" in found[0], (into, found)
        found = _tree_runs(tmp_path, f"cd <path-to-clone> && {step}", [moving])
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (into, found)


def test_a_scratch_move_that_may_have_carried_still_leaves(tmp_path) -> None:
    """544: with no reset line, a move under `<tmp>` still takes the session away when its call
    exited 0, gave no exit or only echoed a non-zero one, when it isn't plainly under `<tmp>`, and
    when the call moved elsewhere too; a failed one made while away brings nothing home; and a
    failed move into another change's worktree or the main checkout reads as before."""
    main = tmp_path / "repo"
    home = f"cd <path-to-clone> && {PYTEST}"
    scratch = "cd <tmp>/tmp.a1/host"
    for before in (
        [_call(f"{scratch} && true", 0)],
        [_call(f"{scratch} && {ABSENT}", None, why="it ran in the background")],
        [_call(f'{scratch} && false; echo "exit: $?"', 1, "exit: 1")],
        [_call("cd <tmp>/../x && false", 1)],
        [_call("cd <tmp>/$X && false", 1)],
        [_call("cd <tmp>/`pwd` && false", 1)],
        [_call("cd <tmp>/a\\b && false", 1)],
        [_call("cd <tmp>x/y && false", 1)],
        [_call(f"{scratch} && cd /opt/x && false", 1)],
        [_call("cd /opt/x", 0), _call(f"{scratch} && false", 1)],
        [_call(f"cd {main}/.claude/worktrees/002-other && false", 1)],
        [_call(f"cd {main} && false", 1)],
    ):
        found = _tree_runs(tmp_path, home, [*before, _call(PYTEST, 0)])
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (before, found)


REAL = "327-round-selector-runs-script"


def test_327_s_behaviour_check_reads_as_run(tmp_path) -> None:
    """337 R4: 327's committed behaviour record and reply, read again: every citation whose
    command, after its leading `cd <own> && `, ran bare at the checkout is judged as run."""
    root = _change(tmp_path)
    tree = root / ".claude" / "worktrees" / REAL
    _git(root, "worktree", "add", "-q", "-b", REAL, str(tree), "main")
    folder = tree / ".sdlc" / "work" / REAL
    reply = folder / "reviews" / "round-1" / "behaviour.md"
    record = folder / "build" / "round-1.behaviour.evidence.md"
    for path, name in ((reply, "evidence-327-behaviour.md"),
                       (record, "evidence-327-behaviour.evidence.md")):  # fmt: skip
        path.parent.mkdir(parents=True, exist_ok=True)
        text = (FIXTURES / name).read_text(encoding="utf-8")
        if path == record:
            factory._vouch(tree, folder, path, text)
        path.write_text(text, encoding="utf-8", newline="\n")
    own = f"cd <path-to-clone>/.claude/worktrees/{REAL} && "
    calls = factory.evidence.read_evidence_record(record.read_text(encoding="utf-8"))
    bare = {" ".join(c["command"].split()) for c in calls}
    cited = factory.evidence.cited_commands(reply.read_text(encoding="utf-8"))
    ran = [c for c in cited if " ".join(c.removeprefix(own).split()) in bare]
    assert len(ran) >= 2, ran
    found = factory.evidence.evidence_problems(tree, folder, reply, "behaviour")
    for command in ran:
        shown = " ".join(command.split())
        assert not [p for p in found if f"`{shown}`" in p], (command, found)
    assert not [p for p in found if factory.evidence.EVIDENCE_NO_RECORD in p], found


# ---------------------------------------------------------------- 354: a host's own redactions

# A shape a host's own content check refuses, in neutral form: a widget's serial number.
HOST_PATTERN = r"(?i)\bwidget-\d+\b"
HOSTED = "grep -rn 'WIDGET-42' tests/fixtures"


def base_redacts(root: Path, *patterns: str) -> None:
    """The base branch's `.sdlc/factory.toml` holding `[evidence] redact = [patterns]`,
    committed on `main`, the change's branch checked out again after."""
    _git(root, "checkout", "-q", "main")
    (root / ".sdlc").mkdir(exist_ok=True)
    listed = ", ".join(f"'{p}'" for p in patterns)
    path = root / ".sdlc" / "factory.toml"
    path.write_text(f"[evidence]\nredact = [{listed}]\n", encoding="utf-8")
    _git(root, "add", ".sdlc/factory.toml")
    _git(root, "commit", "-q", "-m", "redact")
    _git(root, "checkout", "-q", NAME)


def test_a_host_pattern_is_redacted_from_the_record(tmp_path, capsys, monkeypatch) -> None:
    """354: with the base branch's `[evidence] redact` set, the record holds no match of it in a
    call's command, output or why; the reply citing the command as it ran, pattern and all, still
    passes `evidence_problems()`, and the digest of its citations is the judge's."""
    root = _change(tmp_path)
    base_redacts(root, HOST_PATTERN)
    folder = root / ".sdlc" / "work" / NAME
    reply = f"Built.\n\n## Evidence\n\n$ {HOSTED}\n"
    output = "tests/fixtures/a.txt:3: Widget-42 shipped\n1 match"
    _session(monkeypatch, reply, _stream((HOSTED, output, False)))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and out["evidence"]["problem"] is None, out
    text = (folder / "build" / "round-1.evidence.md").read_text(encoding="utf-8")
    assert not re.search(HOST_PATTERN, text), text
    assert "grep -rn '<redacted>' tests/fixtures" in text and "3: <redacted> shipped" in text
    target = folder / "build" / "round-1.md"
    assert factory.evidence.evidence_problems(root, folder, target, "builder") == []
    shapes = (re.compile(HOST_PATTERN),)
    cited = [factory.evidence._redacted(HOSTED, shapes)]
    assert factory.replaced_digest(target, root) == factory.evidence.citations_digest(cited)
    calls = [{"command": "x", "exit": None, "why": f"Blocked: {HOSTED}", "output": ""}]
    [kept] = factory.evidence.redacted_calls(calls, shapes)
    assert kept["why"] == "Blocked: grep -rn '<redacted>' tests/fixtures", kept


def test_a_reply_is_filed_redacted_as_its_record(tmp_path, capsys, monkeypatch) -> None:
    """414: with the base branch's `[evidence] redact` set, the filed reply holds no match of it,
    each written as the record writes it, and its citation, redacted, still matches its run; a
    match left in a reply (one filed before the pattern) is named by `forbidden_lines()` before
    approve, and `defuse` redacts it, while the same text elsewhere in the folder is left."""
    root = _change(tmp_path)
    base_redacts(root, HOST_PATTERN)
    folder = root / ".sdlc" / "work" / NAME
    reply = f"Built: Widget-7 shows.\n\n## Evidence\n\n$ {HOSTED}\n"
    _session(monkeypatch, reply, _stream((HOSTED, "a.txt:3: Widget-42", False)))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and out["evidence"]["problem"] is None, out
    target = folder / "build" / "round-1.md"
    filed = target.read_text(encoding="utf-8")
    assert not re.search(HOST_PATTERN, filed), filed
    assert "Built: <redacted> shows." in filed
    assert "$ grep -rn '<redacted>' tests/fixtures" in filed, filed
    assert factory.evidence.evidence_problems(root, folder, target, "builder") == []
    assert factory.forbidden_lines(folder, root) == []
    target.write_text(filed + "Widget-9\n", encoding="utf-8", newline="\n")
    (folder / "notes.md").write_text("Widget-9\n", encoding="utf-8", newline="\n")
    line = len(filed.splitlines()) + 1
    assert factory.forbidden_lines(folder, root) == [f"build/round-1.md:{line}"]
    assert factory.forbidden_lines(folder) == [], "the host's patterns only given root"
    code, out = _run(capsys, factory.cmd_defuse, root, "008")
    assert code == 0 and out["changed"] == ["build/round-1.md"] and out["left"] == [], out
    assert target.read_text(encoding="utf-8").endswith("<redacted>\n")
    assert (folder / "notes.md").read_text(encoding="utf-8") == "Widget-9\n"


def test_no_host_pattern_leaves_the_record_as_it_was(tmp_path, capsys, monkeypatch) -> None:
    """354: with no `[evidence] redact` on the base branch, the record is what it was before."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    reply = f"Built.\n\n## Evidence\n\n$ {HOSTED}\n"
    _session(monkeypatch, reply, _stream((HOSTED, "a.txt:3: Widget-42", False)))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and out["evidence"]["problem"] is None, out
    text = (folder / "build" / "round-1.evidence.md").read_text(encoding="utf-8")
    assert HOSTED in text and "a.txt:3: Widget-42" in text
    assert factory.evidence._redacted(HOSTED) == HOSTED
    filed = (folder / "build" / "round-1.md").read_text(encoding="utf-8")
    assert filed == reply, "414: a reply with no pattern is filed as it was"


def test_a_record_from_before_the_pattern_still_matches(tmp_path, capsys, monkeypatch) -> None:
    """354, round 1: a record written before the base branch set `[evidence] redact` holds the
    command raw; the judge redacts the record's calls as it redacts the citation, so the reply
    that passed then still passes once the pattern is set."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    reply = f"Built.\n\n## Evidence\n\n$ {HOSTED}\n"
    _session(monkeypatch, reply, _stream((HOSTED, "a.txt:3: Widget-42", False)))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and out["evidence"]["problem"] is None, out
    target = folder / "build" / "round-1.md"
    assert HOSTED in (folder / "build" / "round-1.evidence.md").read_text(encoding="utf-8")
    base_redacts(root, HOST_PATTERN)
    assert factory.evidence.evidence_problems(root, folder, target, "builder") == []


# ---------------------------------------------------------------- 473: a call kept whole says why

PYTEST = "uv run pytest -q t.py"
# Each shape `command_parts()` keeps whole, with the reason its refusal names.
UNSPLIT = (
    (f"n=$({PYTEST} | tail -1); echo $n", "UNSPLIT_SUBSTITUTION"),
    (f"echo `{PYTEST}`; ls", "UNSPLIT_SUBSTITUTION"),
    (f"(cd wt && {PYTEST}); ls", "UNSPLIT_SUBSHELL"),
    (f"{PYTEST} & sleep 1; ls", "UNSPLIT_BACKGROUND"),
    (f"{PYTEST} |& tail -3", "UNSPLIT_PIPE_ERR"),
    (f"{PYTEST}; grep x <<< 'a b'", "UNSPLIT_HERESTRING"),
    (f"{PYTEST}; cat <<EOF\nnever closed", "UNSPLIT_HEREDOC"),
    (f"{PYTEST}; echo 'open", "UNSPLIT_QUOTE"),
    (f"{PYTEST}; ; ls", "UNSPLIT_EMPTY"),
)


@pytest.mark.portable
def test_a_call_kept_whole_names_why() -> None:
    """473: `_split()` gives the reason `command_parts()` kept a call whole, one per shape, and
    none for a call it split or a lone command, whose parts are the ones written here (502 R1);
    `command_parts()` returns what it always did."""
    ev = factory.evidence
    for whole, reason in UNSPLIT:
        assert ev._split(whole) == ([("", whole.strip())], getattr(ev, reason)), whole
        assert ev.command_parts(whole) == [("", whole.strip())], whole
    for split, want in (
        (f"{PYTEST} 2>&1 | tail -5; ls", [("", f"{PYTEST} 2>&1"), ("|", "tail -5"), (";", "ls")]),
        (PYTEST, [("", PYTEST)]),
        ("a && b || c", [("", "a"), ("&&", "b"), ("||", "c")]),
    ):
        assert ev._split(split) == (want, None), split
        assert ev.command_parts(split) == want, split


def test_a_citation_inside_a_call_kept_whole_says_so(tmp_path) -> None:
    """473: a citation no call ran whole or as a part, but that is a whole-word run inside a call
    kept whole, is refused as never run on its own, naming the call, the reason it stayed whole
    and to run the command on its own, for the builder and the behaviour check alike; its mend's
    cause stays `never-run`."""
    ev = factory.evidence
    for whole, reason in UNSPLIT:
        for role in ("builder", "behaviour"):
            found = _parted(tmp_path, PYTEST, [_call(whole, 0)], role)
            assert len(found) == 1, (whole, role, found)
            shown = " ".join(whole.split())
            assert ev.CITED_NEVER_RAN in found[0] and ev.CITED_UNSPLIT in found[0], found
            assert f"`{shown}`" in found[0] and getattr(ev, reason) in found[0], found
            assert found[0].endswith("run it on its own and cite that run"), found
            assert factory.mend_causes(role, found) == ["never-run"], found
    negated = _parted(tmp_path, f"! {PYTEST}", [_call(UNSPLIT[0][0], 0)])
    assert len(negated) == 1 and ev.UNSPLIT_SUBSTITUTION in negated[0], negated


def test_other_citations_read_as_before(tmp_path) -> None:
    """473: a plain chain still passes; a citation in no call, or only a piece of a word in a call
    kept whole, is refused in the old words."""
    ev = factory.evidence
    chain = _call(f"{PYTEST} 2>&1 | tail -5; ls", 0)
    assert _parted(tmp_path, PYTEST, [chain], "behaviour") == []
    kept = _call(UNSPLIT[0][0], 0)
    assert _parted(tmp_path, "cat other.md", [kept], "behaviour") == [
        f"reviews/round-1/behaviour.md: `cat other.md`: the session never ran it; {ev.READ_NOT_RUN}"
    ]
    for piece in ("run pytest -q t", "q t.py"):
        found = _parted(tmp_path, piece, [kept])
        assert len(found) == 1 and ev.CITED_UNSPLIT not in found[0], (piece, found)
        assert ev.CITED_NEVER_RAN in found[0], (piece, found)
    found = _parted(tmp_path, "ls", [_call(f"{PYTEST} 2>&1 | tail -5", 0)])
    assert found == ["build/round-1.md: `ls`: the session never ran it"], found


def test_the_evidence_prompts_say_never_inside_a_substitution() -> None:
    """473: the builder's, the behaviour check's and the resolver's prompts and the evidence mend
    each say to run a command they will cite never inside a substitution, subshell or background
    job."""
    said = "never inside a substitution, a subshell or a background job"
    for path in (*(AGENTS / n for n in ("builder.md", "reviewer-behaviour.md", "resolver.md")),
                 AGENTS.parent / "prompts" / "mend.md"):  # fmt: skip
        assert said in " ".join(path.read_text(encoding="utf-8").split()), path.name


# ---------------------------------------------------------------- 477: an ANSI-C escape's citation

NBSP = "\u00a0"


@pytest.mark.portable
def test_an_ansi_c_word_keys_by_its_value() -> None:
    """477: a `$'…'` word keys by what bash makes of it, so each escape and the character it
    stands for key alike, either way round; a near miss never does; an open `$'` and a command
    with no `$'` and no non-ASCII space key as they always did."""
    key = factory.evidence._command_key
    same = [
        ("\\u00a0", NBSP), ("\\u00A0", NBSP), ("\\U000000a0", NBSP), ("\\xc2\\xa0", NBSP),
        ("\\302\\240", NBSP), ("\\x41", "A"), ("\\101", "A"), ("\\t", "\t"), ("\\n", "\n"),
        ("\\'", "\\x27"), ("\\\\", "\\x5c"), ("\\U0001F600", "\U0001f600"), ("\\cA", "\x01"),
        ("\\e", "\\E"), ("\\q", "\\\\q"), ("\\x", "\\\\x"), ("a  b", "a b"), ("\\t", " "),
    ]  # fmt: skip
    for escaped, plain in same:
        cited, ran = f"printf '%s' $'{escaped}' x", f"printf '%s' $'{plain}' x"
        assert key(cited) == key(ran), (escaped, plain, key(cited), key(ran))
        assert key(ran) == key(cited)
    differ = [("\\u00a0", "\\u00a1"), ("\\u00a0", " "), ("\\\\", "\\x5c\\x5c"), ("\\x41", "B")]
    for one, other in differ:
        assert key(f"echo $'{one}'") != key(f"echo $'{other}'"), (one, other)
    assert key(f"echo $'{NBSP}'") == "echo $'\\u00a0'", "a non-ASCII space keys as its escape"
    for today in ("echo $'abc", "ls   -la  'a  b'", 'grep "x  y" f', "echo it's", "a\\ b"):
        assert key(today) == " ".join(today.split()), today
    assert key("echo $'a b'; echo \"exit: $?\"") == "echo $'a b'"


@pytest.mark.portable
def test_a_quoted_non_ascii_space_is_part_of_its_word() -> None:
    """477: a non-breaking space inside `'…'`, `"…"` or `$'…'` is part of its word, never a break,
    so it no longer keys as a plain space; one outside quotes breaks words, as `split()` did, and
    runs of ASCII whitespace still collapse, inside quotes too."""
    key = factory.evidence._command_key
    for quoted in (f"'a{NBSP}b'", f'"a{NBSP}b"'):
        assert key(f"grep  {quoted}  f") == f"grep {quoted} f", quoted
        assert key(f"grep {quoted} f") != key(f"grep {quoted.replace(NBSP, ' ')} f"), quoted
    assert key(f"grep $'a{NBSP}b' f") != key("grep $'a b' f")
    assert key(f"echo a{NBSP}b 'c{NBSP}d'") == f"echo a b 'c{NBSP}d'"
    assert key(f"echo 'a{NBSP}b   c'") == f"echo 'a{NBSP}b c'"
    words = factory.evidence._command_words(f"ls && grep 'a{NBSP}b' f")
    assert words == ["ls", "&&", "grep", f"'a{NBSP}b'", "f"], words


def test_a_citation_with_an_ansi_c_escape_matches_its_call(tmp_path) -> None:
    """477 (#474): a citation of `$'\\u00a0'` matches the call the session recorded with the
    character itself, whole or as a part, and the reverse; a near miss is still refused as never
    run, its refusal showing the call's non-ASCII space as its escape."""
    ev = factory.evidence
    escaped = "printf '%s\\n' $'\\u00a0' | od -c"
    decoded = f"printf '%s\\n' $'{NBSP}' | od -c"
    assert _parted(tmp_path, escaped, [_call(decoded, 0)], "behaviour") == []
    assert _parted(tmp_path, decoded, [_call(escaped, 0)], "behaviour") == []
    assert _parted(tmp_path, "grep -c $'\\u00a0' f", [_call(f"ls && grep -c $'{NBSP}' f", 0)]) == []
    quoted = f"grep -c 'a{NBSP}b' f"
    assert _parted(tmp_path, quoted, [_call(f"ls && {quoted}", 0)]) == []
    found = _parted(tmp_path, "grep -c $'\\u00a1' f", [_call(f"grep -c $'{NBSP}' f", 0)])
    assert found == [
        f"build/round-1.md: `grep -c $'\\u00a1' f`: {ev.CITED_NEVER_RAN}; it ran "
        "`grep -c $'\\u00a0' f`"
    ], found
    found = _parted(tmp_path, "grep -c 'a b' f", [_call(quoted, 0)])
    assert found == [
        f"build/round-1.md: `grep -c 'a b' f`: {ev.CITED_NEVER_RAN}; it ran `grep -c 'a\\u00a0b' f`"
    ], found
    found = _parted(tmp_path, quoted, [_call(f"n=$({quoted})", 0)])
    assert len(found) == 1 and ev.CITED_UNSPLIT in found[0], found
    assert found[0].startswith("build/round-1.md: `grep -c 'a\\u00a0b' f`: "), found
    assert "`n=$(grep -c 'a\\u00a0b' f)`" in found[0], found
    shown = _parted(tmp_path, f"grep -c 'x{NBSP}y' f", [_call("ls", 0)])
    assert shown == [f"build/round-1.md: `grep -c 'x\\u00a0y' f`: {ev.CITED_NEVER_RAN}"], shown


# ---------------------------------------------------------------- 481: `$'…'` split, and its record


@pytest.mark.portable
def test_an_ansi_c_word_splits_where_the_shell_does() -> None:
    """481: `_split()` and `_still_open()` read a `$'…'` word by ANSI-C quoting, where a `\\`
    escapes the next character, so `\\'` closes nothing; a `$'` inside `"…"` or after a `\\` opens
    no such word; and a citation of it is read to its line's end, not on past it."""
    ev = factory.evidence
    call = "echo $'it\\'s' && true"
    assert ev._split(call) == ([("", "echo $'it\\'s'"), ("&&", "true")], None)
    assert not ev._still_open("echo $'it\\'s'")
    assert ev._still_open("echo $'it\\'s")
    assert ev._split("printf $'a\\\\' ; ls") == ([("", "printf $'a\\\\'"), (";", "ls")], None)
    assert ev._split("echo $'(x) `y` # z' | wc -c") == (
        [("", "echo $'(x) `y` # z'"), ("|", "wc -c")], None
    )  # fmt: skip
    assert ev._split('echo "$\'" && true') == ([("", 'echo "$\'"'), ("&&", "true")], None)
    assert ev._split("echo \\$'a\\' && true") == ([("", "echo \\$'a\\'"), ("&&", "true")], None)
    assert not ev._still_open("echo \\$'a\\'")
    reply = f"Done.\n\n## Evidence\n\n$ {call}\n$ ls\n"
    assert ev.cited_commands(reply) == [call, "ls"]


# The characters `str.splitlines()` breaks a line at that the shell doesn't (481), but for `\r`,
# which every reader's universal newlines turn into `\n` anyway.
INLINE_BREAKS = ["\u2028", "\u2029", "\x85", "\x1c", "\x1d", "\x1e", "\x0b", "\x0c"]


@pytest.mark.portable
def test_a_line_break_inside_a_call_stays_in_its_line() -> None:
    """481: a recorded call holding a character `splitlines()` breaks at but the shell doesn't is
    written on the lines the shell sees, and read back as it ran, its output too; a record holding
    none of them, each fixture included, reads and is written as `splitlines()` had it."""
    ev = factory.evidence
    calls = [
        _call(f"printf '%s' 'a{ch}b' && echo $'{ch}'", 0, f"out{ch}put\nnext")
        for ch in INLINE_BREAKS
    ]
    text = ev.evidence_run_text(1, "s-1", "build", calls)
    got = ev.read_evidence_record(text)
    assert [c["command"] for c in got] == [c["command"] for c in calls]
    assert [c["output"] for c in got] == [c["output"] for c in calls]
    assert ev.record_runs(text) == [{"run": 1, "session": "s-1", "task": "build", "replaced": None}]
    plain = [_call("cat <<'EOF'\na\r\nb\rc\n\nEOF", 0, "x\r\ny\n\n"), _call("ls", 1)]
    old = ev.evidence_run_text(1, "s-1", "build", plain)
    for record in [old, *(FIXTURES.glob("*.evidence.md"))]:
        record = record if isinstance(record, str) else record.read_text(encoding="utf-8")
        assert ev._lines(record) == record.splitlines()
    for text in ("", "a", "a\n", "a\n\n", "a\r\nb\rc", "\n"):
        assert ev._lines(text) == text.splitlines(), text


def test_a_citation_of_a_line_separator_matches_its_call(tmp_path) -> None:
    """481: a call the session recorded with a U+2028 (or any of `INLINE_BREAKS`) in it, decoded
    from a `$'…'` word, is matched by a citation of its escape and by one of the character
    itself, whole or as a part; a near miss is still never run."""
    ev = factory.evidence
    for ch in INLINE_BREAKS:
        escaped = f"printf '%s' $'\\u{ord(ch):04x}' | od -c"
        decoded = f"printf '%s' $'{ch}' | od -c"
        assert _parted(tmp_path, escaped, [_call(decoded, 0)], "behaviour") == [], repr(ch)
        assert _parted(tmp_path, decoded, [_call(decoded, 0)], "behaviour") == [], repr(ch)
        assert _parted(tmp_path, f"grep -c '{ch}' f", [_call(f"ls && grep -c '{ch}' f", 0)]) == []
    found = _parted(tmp_path, "printf $'\\u2029'", [_call("printf $'\u2028'", 0)])
    assert len(found) == 1 and ev.CITED_NEVER_RAN in found[0], found


# ------------------------------------------------- 490: a never-ran refusal's record and shapes


def _found(tmp_path, rel: str, reply: str, calls: list[dict], role: str = "builder"):
    """`(problems, findings)` of `reply` filed at `rel`, its record one run of `calls`: what
    `evidence_problems()` says and what `never_ran_findings()` records of the same judgement."""
    problems = _judged(tmp_path, rel, reply, calls, role=role)
    root = tmp_path / "repo"
    folder = root / ".sdlc" / "work" / NAME
    findings = factory.evidence.never_ran_findings(root, folder, folder / rel, role)
    return problems, findings


def _cites(*cited: str) -> str:
    return "Done.\n\n## Evidence\n\n```\n" + "".join(f"$ {c}\n" for c in cited) + "```\n"


def test_a_never_ran_finding_agrees_with_its_problem(tmp_path) -> None:
    """490 R5: each never-ran problem has its finding, in order, on the same citation and the same
    calls named, the one a kept-whole call names and the up to three that start alike; no other
    problem has one, and a file read cited (`read-cited`) none."""
    ev = factory.evidence
    calls = [
        _call("echo $(uv run pytest -q tests/test_a.py)", 0),
        _call("uv run ruff check .", 0),
        _call("uv run ruff format --check .", 0),
        _call("uv run pytest -q tests/test_b.py", 0),
        _call("uv run mypy .", 0),
        _call("./check.sh", 1),
    ]
    reply = _cites(
        "uv run pytest -q tests/test_a.py", "uv run pytest -q tests/test_c.py", "make all",
        "./check.sh", "cat build/round-1.md",
    )  # fmt: skip
    problems, findings = _found(tmp_path, "build/round-1.md", reply, calls)
    never = [p for p in problems if ev.CITED_NEVER_RAN in p and ev.READ_NOT_RUN not in p]
    assert len(never) == 3 and len(problems) == 5, problems
    assert [f["cited"] for f in findings] == [
        "uv run pytest -q tests/test_a.py", "uv run pytest -q tests/test_c.py", "make all"
    ]  # fmt: skip
    for problem, finding in zip(never, findings, strict=True):
        assert problem.startswith(f"build/round-1.md: `{finding['cited']}`: "), problem
        named = finding["named"]
        if finding["shape"] == "inside":
            assert named == ["echo $(uv run pytest -q tests/test_a.py)"], finding
            assert f"it ran inside `{named[0]}`" in problem, problem
        elif named:
            assert problem.endswith("; it ran " + ", ".join(f"`{n}`" for n in named)), problem
        else:
            assert "; it ran" not in problem, problem
    assert findings[1]["named"] == [
        "uv run mypy .",
        "uv run pytest -q tests/test_b.py",
        "uv run ruff format --check .",
    ], "the three the refusal names, in its order"
    assert findings[2]["named"] == [], "no call starts with `make`"
    assert set(findings[0]) == {"cited", "shape", "named"}


@pytest.mark.parametrize(
    "shape, cited, ran",
    [
        ("inside", "uv run pytest -q", ["echo $(uv run pytest -q)"]),
        # 485's behaviour check: the piped pytest it never ran as written.
        ("pipe", "uv run --group dev pytest tests/test_x.py -q -n 1 2>&1 | tail -5",
         ["uv run --group dev pytest tests/test_x.py -q -n 1"]),
        ("pipe", "ruff check . && pytest -q | tail -3", ["ruff check . && pytest -q"]),
        # 487's builder: the chain it ran as three calls.
        ("chain", "ruff format . ; ruff check . ; pytest -q",
         ["ruff format .", "ruff check .", "pytest -q"]),
        ("chain", "ruff check . || pytest -q", ["ruff check .", "pytest -q"]),
        ("cd", "cd /opt/elsewhere && pytest -q", ["pytest -q"]),
        ("cd", "cd <path-to-clone>/sub && make", ["make"]),
        ("alike", "uv run pytest -q tests/test_a.py", ["uv run pytest -q tests/test_b.py"]),
        ("alike", "make | tail -3", ["make test"]),
        ("unseen", "make test", ["git status --short"]),
    ],
)  # fmt: skip
def test_a_never_ran_citation_has_its_shape(tmp_path, shape, cited, ran) -> None:
    """490 R6: a refused citation's shape is the first of `NEVER_RAN_SHAPES` that holds:
    `inside` a call kept whole, `pipe` (its text before the first `|` ran), `chain` (each of its
    commands ran), `cd`, `alike` (a call starts with its first word), else `unseen`."""
    problems, findings = _found(
        tmp_path, "build/round-1.md", _cites(cited), [_call(c, 0) for c in ran]
    )
    assert len(problems) == 1 and factory.evidence.CITED_NEVER_RAN in problems[0], problems
    assert [f["shape"] for f in findings] == [shape], (findings, problems)


@pytest.mark.portable
def test_the_shapes_are_the_factory_s() -> None:
    """490 R6: each shape `evidence.py` names is in `factory.py`'s `NEVER_RAN_SHAPES`, in its
    order, and the tuple names no other."""
    ev = factory.evidence
    named = (ev.SHAPE_INSIDE, ev.SHAPE_PIPE, ev.SHAPE_CHAIN, ev.SHAPE_CD, ev.SHAPE_ALIKE,
             ev.SHAPE_UNSEEN)  # fmt: skip
    assert named == factory.run_records.NEVER_RAN_SHAPES
    assert factory.run_records.NEVER_RAN_SHAPES == (
        "inside",
        "pipe",
        "chain",
        "cd",
        "alike",
        "unseen",
    )


# ------------------------------------------------------- 490 R8-R10: a cited `&&` chain's parts

CHAIN = "ruff format --check . && ruff check . && pytest -q"
CHAIN_PARTS = ("ruff format --check .", "ruff check .", "pytest -q")


def _chained(tmp_path, cited: str, calls: list[dict], role: str = "builder") -> list[str]:
    return _parted(tmp_path, cited, calls, role)


def test_an_and_chain_is_read_as_its_commands(tmp_path) -> None:
    """490 R8: 487's builder, which ran its three checks as three calls and cited them joined by
    `&&`: it passes while each passed, and each part's problem is named against the chain, a red
    run, no exit, an untelling part, a hook's refusal or every run refused; a part never run
    leaves the chain never run. A behaviour check's red part is its finding, never a stop."""
    ev = factory.evidence
    green = [_call(c, 0) for c in CHAIN_PARTS]
    assert _chained(tmp_path, CHAIN, green) == []
    red = [*green[:2], _call("pytest -q", 1)]
    assert _chained(tmp_path, CHAIN, red) == [
        f"build/round-1.md: `{CHAIN}`: `pytest -q`: {ev.CITED_RED_RUN} 1"
    ]
    assert _chained(tmp_path, CHAIN, red, "behaviour") == [], "the behaviour check's finding"
    found = _chained(tmp_path, CHAIN, green[:2])
    assert len(found) == 1 and ev.CITED_NEVER_RAN in found[0], found
    assert found[0].startswith(f"build/round-1.md: `{CHAIN}`: {ev.CITED_NEVER_RAN}"), found
    # A green run after a red one clears it, as for any citation (263).
    assert _chained(tmp_path, CHAIN, [*red, _call("pytest -q", 0)]) == []
    # Each part's other problems, in the words a citation of it alone gets.
    why = "it ran in the background"
    cases = {
        ev.CITED_NO_EXIT: [*green[:2], _call("pytest -q", None, why=why)],
        ev.CITED_PART_RUN: [*green[:2], _call("pytest -q | tail -3", 0)],
        ev.CITED_HOOK_REFUSED: [
            *green[:2],
            _call("pytest -q", None, why="PreToolUse:Bash hook error: [guard]: no"),
        ],
        ev.CITED_REFUSED: [
            *green[:2],
            _call("pytest -q", None, why=f"{ev.REFUSED_BEFORE_RUN[0]}. Retry."),
        ],
    }
    for words, calls in cases.items():
        found = _chained(tmp_path, CHAIN, calls)
        assert len(found) == 1, (words, found)
        assert found[0].startswith(f"build/round-1.md: `{CHAIN}`: `pytest -q`: {words}"), found
        assert factory.mend_causes("builder", found) != ["never-run"], found
    # A part run as part of a call, at home after a `cd`, or read undoubled, ran.
    home = [_call("ruff format --check . && ruff check .", 0), _call("pytest -q", 0)]
    assert _chained(tmp_path, CHAIN, home) == []
    doubled = "grep -n 'a\\\\|b' f && pytest -q"
    assert _chained(tmp_path, doubled, [_call("grep -n 'a\\|b' f", 0), green[2]]) == []
    # Led by a `cd` home, its commands are judged as run at home; any other move leaves the
    # chain unread, its commands after the move run elsewhere.
    homed = f"cd <path-to-clone> && {CHAIN}"
    assert _chained(tmp_path, homed, green) == []
    assert _chained(tmp_path, homed, red) == [
        f"build/round-1.md: `{homed}`: `pytest -q`: {ev.CITED_RED_RUN} 1"
    ]
    away = [_call("cd /opt/elsewhere", 0), *green]
    found = _chained(tmp_path, homed, away)
    assert len(found) == 1 and ev.CITED_NEVER_RAN in found[0], "ran away from home"
    moved = "ruff check . && cd sub && pytest -q"
    found = _chained(tmp_path, moved, [green[1], _call("cd sub", 0), green[2]])
    assert len(found) == 1 and ev.CITED_NEVER_RAN in found[0], found


@pytest.mark.parametrize(
    "cited",
    [
        "ruff format --check . ; ruff check . ; pytest -q",
        "ruff format --check . || pytest -q",
        "ruff check . && pytest -q || ruff format --check .",
        "ruff check . | pytest -q",
        "! ruff check . && pytest -q",
        "ruff check . && pytest -q && make",
        "ruff check . && echo $(pytest -q)",
    ],
)
def test_other_chains_still_never_ran(tmp_path, cited) -> None:
    """490 R9: only a chain joined by `&&` alone, not led by `! `, each of whose commands ran, is
    read as its commands: one joined by `;` or `||`, one holding `|`, one led by `! ` and one with
    a command no call ran are still refused as never ran, though each other command ran alone."""
    calls = [_call(c, 1 if c == "ruff check ." and cited.startswith("!") else 0)
             for c in CHAIN_PARTS]  # fmt: skip
    found = _chained(tmp_path, cited, calls)
    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found


def test_a_copied_reply_s_chain_counts_as_run(tmp_path) -> None:
    """490 R10: a mended reply citing a chain whose every command this session ran is no copy, so
    its other citation never run is refused as never ran, never as copied."""
    ev = factory.evidence
    cited = [CHAIN, "make docs"]
    review = ("s-1", "review", [])
    reask = ("s-2", "reask", [_call(c, 0) for c in CHAIN_PARTS])
    found = _replied(tmp_path, cited, [review, reask], cited)
    assert len(found) == 1, found
    assert found[0].startswith(f"reviews/round-1/behaviour.md: `make docs`: {ev.CITED_NEVER_RAN}")
    root = tmp_path / "repo"
    folder = root / ".sdlc" / "work" / NAME
    calls = [_call(c, 0) for c in CHAIN_PARTS]
    assert ev._ran_in(calls, CHAIN, ev._own_checkout(root), folder.name)
