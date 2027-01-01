"""244: evidence is read from the agent session's own stream, not from the agent's copy of it.

`factory.py agent` reads each Bash call the session ran from the stream `claude -p` printed
(`session_calls()`), writes them to a record under the change's `build/`, vouched for in the
records ledger, and `evidence_problems()` checks the commands a reply cites against it. A reply
with no record it can trust is a stop naming the record, never judged on its own lines (280).
"""

from __future__ import annotations

import hashlib
import json
import re
import shlex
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


def test_a_behaviour_mend_says_what_the_script_checks(tmp_path, monkeypatch) -> None:
    """563: a behaviour check's mend, at a build round and a landing round, says the script checks
    only that its session's record holds a command that started and gave an exit, and asks for no
    citation; since 642 a builder's says the same, and no longer asks it to run each command named
    again."""
    checks = "it checks only that the record it writes of your session holds a command that started"
    case = Case(tmp_path / "behaviour", monkeypatch)
    state = _reviewed(1, next="stop", problems=[BEHAVIOUR], mend=["behaviour"])
    told = case.task(state, "mend", "behaviour")
    assert checks in told and "$ <command>" not in told.split(BEHAVIOUR)[1], told
    case = Case(tmp_path / "build", monkeypatch)
    state = _reviewed(1, next="stop", problems=[BUILDER], mend=["builder"])
    told = case.task(state, "mend", "builder")
    assert checks in told and "Run each command named again" not in told, told
    assert "$ <command>" not in told.split(BUILDER)[1], told
    case = Case(tmp_path / "land", monkeypatch)
    landed = [f"reviews/land-1/behaviour.md: {factory.evidence.RAN_NOTHING}"]
    case.verdict = {"next": "mend", "mend": ["behaviour"], "problems": landed}
    assert checks in case.land("land-mend", "behaviour")
    assert prompted.PROMPT_PARTS["mend"]["behaviour-evidence"] == frozenset({"problems"})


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


def test_a_powershell_run_is_recorded_as_a_bash_run(tmp_path) -> None:
    """330 R4, 424: a record written from a `PowerShell` session holds each call as a `Bash` one
    would be held: its green and red calls with their exits, its background call with none, and
    the call Claude Code never ran with none and the stream's mark; a call that started is enough
    for its report (642 R3)."""
    calls = factory.evidence.session_calls(POWERSHELL.read_text(encoding="utf-8"))
    found = _judged(tmp_path, "build/round-1.md", "Built.\n\n## Evidence\n\nIt ran.\n", calls)
    assert found == [], found
    record = factory.evidence.evidence_record(
        tmp_path / "repo" / ".sdlc" / "work" / NAME,
        tmp_path / "repo" / ".sdlc" / "work" / NAME / "build" / "round-1.md",
    )
    read = {c["command"]: c for c in factory.evidence.read_evidence_record(record.read_text())}
    assert read["python -c \"print('ok')\""]["exit"] == 0
    assert read['python -c "import sys; sys.exit(1)"']["exit"] == 1
    assert read["Start-Sleep 3; Write-Output done"]["exit"] is None
    assert read[REFUSED_PS]["exit"] is None
    assert read[REFUSED_PS]["why"].startswith(factory.evidence.NOT_EXECUTED)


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
    """337 R6, 642 R6: a run's `Replaced:` header line, which a record written before 642 may hold,
    leaves `read_evidence_record()`'s calls as they are; no run written now holds one."""
    calls = [_call("./check.sh", 0, "12 passed"), _call("git diff", 1, "x")]
    plain = factory.evidence.evidence_run_text(1, "s-1", "review", calls)
    plain += factory.evidence.evidence_run_text(2, "s-2", "reask", calls[:1])
    assert "Replaced:" not in plain
    marked = plain.replace("Task: reask\n", "Task: reask\nReplaced: 0123456789abcdef\n")
    assert marked != plain
    read = factory.evidence.read_evidence_record
    assert read(plain) == read(marked) and len(read(marked)) == 3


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
    each one written as `REDACTED`, its command and its output both, and the rest of it kept."""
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
    assert PRIVATE not in text and factory.run_records.REDACTED in text
    assert "HOME=/somewhere" in text and "12 passed" in text and "gh api user; env" in text
    [call] = factory.evidence.read_evidence_record(text)
    assert call["command"] == f"GH_TOKEN={factory.run_records.REDACTED} gh api user; env", call
    assert calls[0]["command"] == command, "the calls given are left as they were"
    # A call with no exit says why, and the why can quote what it refused (a hook's message).
    why = f"Blocked: curl -H 'Authorization: Bearer {s['bearer']}' with {s['github']}"
    refused = [{"command": "curl api", "exit": None, "why": why, "output": ""}]
    [kept] = factory.evidence.redacted_calls(refused)
    assert s["bearer"] not in kept["why"] and s["github"] not in kept["why"], kept["why"]
    assert kept["why"].startswith("Blocked: curl -H") and refused[0]["why"] == why
    text = factory.evidence.evidence_run_text(1, "s", "build", [kept])
    assert (
        s["bearer"] not in text and s["github"] not in text and factory.run_records.REDACTED in text
    )
    assert factory.evidence.redacted_calls(calls)[0]["why"] is None, "no why stays none"


@pytest.mark.portable
def test_redaction_keeps_a_count_of_tokens() -> None:
    """280: a key naming a count of tokens (`max_tokens`, `num_tokens`, `tokens_used`) is kept;
    any other name holding a secret's word is still redacted, its value gone, a suffix after the
    word included (`SECRET_KEY_BASE`, `DB_PASSWORD_PROD`), as 244 redacted it."""
    for line in ("max_tokens: 4096", "num_tokens=12", "tokens_used: 310"):
        assert factory.run_records.redacted(line) == line, line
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
        got = factory.run_records.redacted(line)
        assert value not in got and factory.run_records.REDACTED in got, (line, got)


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
    reply is a stop naming the record (280), and `land` names it as forged. A red run in the
    record the script wrote is no stop (642)."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _session(monkeypatch, CITES, _stream(("./check.sh", "Exit code 1\nFAILED", True)))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    record = folder / "build" / "round-1.evidence.md"
    reply = folder / "build" / "round-1.md"
    assert factory.evidence.evidence_problems(root, folder, reply, "builder") == []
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
    path.write_text(reply, encoding="utf-8", newline="\n")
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


def test_a_behaviour_check_s_red_is_not_a_stop(tmp_path) -> None:
    """R7, 563: a behaviour check's failing command is its finding, never a problem, and so, its
    citations unread, are one with no exit and one it never ran, beside a run with an exit."""
    reply = "VERDICT: CHANGES\n- CHANGE: it fails\n\n## Evidence\n\n$ npm test\n$ npm run e2e\n"
    runs = [
        _call("npm test", 1, "1 failed"),
        _call("npm run e2e", None, why="it ran in the background"),
    ]
    found = _judged(tmp_path, "reviews/round-1/behaviour.md", reply, runs, role="behaviour")
    assert found == [], found
    found = _judged(tmp_path, "reviews/land-1/behaviour.md", reply, runs[:1], role="behaviour")
    assert found == [], found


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


# ---------------------------------------------------------------- 642: citations stop nothing

HOOK_WHY = "PreToolUse:Bash hook error: the guard refuses it"
CLASSIFIER_WHY = "The server-side auto mode classifier gave no verdict for Bash: another call"
GREEN = _call("git status --short", 0)
BACKGROUND = _call("./check.sh", None, why="it ran in the background")
# Each former citation cause (642 R1): a builder report and its session's calls, each of which
# stopped the build while `_judged()` read citations, beside a call that started and gave an exit.
FORMER_CAUSES = {
    "no-evidence": ("Built it.\n", [_call("./check.sh", 0)]),
    "read-cited": ("$ cat build/round-1.gate.md\n", [_call("uv run pytest -q", 0)]),
    "never-run": ("$ uv run pytest -q tests/test_a.py\n", [_call("./check.sh", 0)]),
    "no-exit": ("$ ./check.sh\n", [GREEN, BACKGROUND]),
    "red-run": ("$ ./check.sh\n", [_call("./check.sh", 1, "1 failed")]),
    "part-run": ("$ ./check.sh\n", [_call("./check.sh | tail -3", 0)]),
    "refused": ("$ ./check.sh\n", [GREEN, _call("./check.sh", None, why=CLASSIFIER_WHY)]),
    "hook-refused": ("$ ./check.sh\n", [GREEN, _call("./check.sh", None, why=HOOK_WHY)]),
}  # fmt: skip


def _former(cause: str) -> tuple[str, list[dict]]:
    """The report and calls of a former cause, a citation under `## Evidence` but for the
    `no-evidence` report, which has none."""
    said, calls = FORMER_CAUSES[cause]
    return (said if cause == "no-evidence" else f"Built it.\n\n## Evidence\n\n{said}"), calls


def _filed(root: Path, rel: str, reply: str, *runs: list[dict]) -> Path:
    """`reply` filed at `rel` in change 008, its record holding one run per `runs`."""
    folder = root / ".sdlc" / "work" / NAME
    path = folder / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(reply, encoding="utf-8", newline="\n")
    for k, calls in enumerate(runs, 1):
        factory.evidence.write_evidence_record(root, folder, path, f"s-{k}", "build", calls)
    return path


@pytest.mark.parametrize("cause", sorted(FORMER_CAUSES))
def test_a_builder_report_is_never_stopped_for_its_citations(tmp_path, capsys, cause) -> None:
    """642 R1: a builder report whose vouched record holds a call that started and gave an exit
    is never a stop, a mend or a reask, and lists no problem, whatever its `## Evidence` cites or
    leaves out: each case one that stopped the build while citations were judged."""
    root = _change(tmp_path)
    reply, calls = _former(cause)
    path = _filed(root, "build/round-1.md", reply, calls)
    folder = root / ".sdlc" / "work" / NAME
    assert factory.evidence.evidence_problems(root, folder, path, "builder") == [], cause
    code, state = _run(capsys, factory.cmd_verdicts, root, "008", None)
    assert code == 0, state
    assert "builder" not in state.get("mend", []) and state.get("way") not in ("mend", "reask")
    assert not [p for p in state["problems"] if p.startswith("build/round-1.md")], state


RAN_NOTHING_PROBLEM = (
    f"build/round-1.md: {factory.evidence.RAN_NOTHING}, by its evidence record, "
    "build/round-1.evidence.md"
)


def test_a_builder_report_whose_session_ran_nothing_stops(tmp_path, capsys) -> None:
    """642 R3: a builder report whose record holds no call that started and gave an exit, in any
    of its runs, is a `stop` with `way: mend` for the builder, naming `RAN_NOTHING` and the
    record, its cause `no-evidence`; a call that started in any earlier run is enough."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    refused = _call("./check.sh", None, why=CLASSIFIER_WHY)
    hooked = _call("./check.sh", None, why=HOOK_WHY)
    background = _call("./check.sh", None, why="it ran in the background")
    reply = "Built it.\n\n## Evidence\n\nThe suite passed.\n"
    for runs in ([[]], [[refused, hooked, background]], [[], [background]]):
        path = _filed(root, "build/round-1.md", reply, *runs)
        found = factory.evidence.evidence_problems(root, folder, path, "builder")
        assert found == [RAN_NOTHING_PROBLEM], (runs, found)
        assert factory.mend_causes("builder", found) == ["no-evidence"]
        state = _verdicts_of(root, capsys)
        assert (state["next"], state["way"], state["mend"]) == ("stop", "mend", ["builder"])
        assert RAN_NOTHING_PROBLEM in state["problems"], state
        path.unlink()
        factory.evidence.evidence_record(folder, path).unlink()
    # Run 1 started a call: a later run that ran nothing, resumed on it, still passes.
    path = _filed(root, "build/round-1.md", reply, [GREEN], [])
    assert factory.evidence.evidence_problems(root, folder, path, "builder") == []


def _verdicts_of(root: Path, capsys) -> dict:
    return _run(capsys, factory.cmd_verdicts, root, "008", None)[1]


# ---------------------------------------------------------------- R12: the agents cite

AGENTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "agents"


SAYS_IN_PROSE = (
    "**End it with `## Evidence`:** what you ran and what it showed, in prose: each command your "
    "claims rest on, named, with what it gave. The script reads none of it. It keeps its own "
    "record of your session beside the report, every command with its exit and the last 20 lines "
    "of its output, and the reviewers and the approver check your claims against it: a claim the "
    "record contradicts is their finding. The report stops only when the record shows your "
    "session ran nothing."
)
SAYS_WHAT_RAN = (
    "**End with `## Evidence`:** what you ran and what it showed, in prose, for the approver and "
    "the person to read. The script reads none of it: it checks only that the record it keeps of "
    "your session holds a command that started and gave an exit. A command that failed is your "
    "evidence for a CHANGE, never a stop."
)


@pytest.mark.portable
def test_the_evidence_prompts_ask_for_prose() -> None:
    """642 R10, 563: the builder and the resolver are asked for prose under `## Evidence`, told the
    record keeps each command's exit and its output's last `EVIDENCE_TAIL` lines for the reviewers,
    and told no rule of a citation: no `$ <command>`, no `! ` negation, no pipe or stage exit. The
    behaviour check is asked for prose, as before."""
    assert f"the last {factory.evidence.EVIDENCE_TAIL} lines of its output" in SAYS_IN_PROSE
    for name in ("builder.md", "resolver.md"):
        text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
        assert SAYS_IN_PROSE in text, name
        for rule in ("$ <command>", "cited negated", "stage exits", "unpiped", "cite a green run"):
            assert rule not in text, (name, rule)
    text = " ".join((AGENTS / "reviewer-behaviour.md").read_text(encoding="utf-8").split())
    assert SAYS_WHAT_RAN in text
    assert "$ <command>" not in text and "`$ `" not in text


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


# ---------------------------------------------------------------- 300: the path placeholder


PYTEST = "uv run --group dev pytest -q tests/test_a.py"


# ---------------------------------------------------------------- 278: a file read, cited as run


@pytest.mark.portable
def test_the_behaviour_brief_names_the_gate_record_in_prose() -> None:
    """278, 563: the behaviour check's brief names the gate record, and, its citations no longer
    read, says nothing of a `$ ` line or of a file read cited as one."""
    text = " ".join((AGENTS / "reviewer-behaviour.md").read_text(encoding="utf-8").split())
    assert "where your evidence rests on the suite, name that record" in text
    assert "Read tool is no command" not in text and "`$ `" not in text


def test_the_mend_markers_are_the_evidence_wordings() -> None:
    """292 R6: `mend_causes()` reads each evidence refusal's words from `evidence.py` itself, so
    the wording lives in one place: each of `MEND_MARKERS`' evidence markers is the module's
    object."""
    names = ("EVIDENCE_NO_RECORD", "RAN_NOTHING")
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
    path.write_text(reply, encoding="utf-8", newline="\n")
    record = factory.evidence.evidence_record(folder, path)
    if record.exists():
        record.unlink()
    for k, stream in enumerate(streams, 1):
        calls = factory.evidence.session_calls(stream)
        factory.evidence.write_evidence_record(root, folder, path, f"s-{k}", "build", calls)
    return factory.evidence.evidence_problems(root, folder, path, role), record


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
    call's command, output or why, and the reply beside it passes `evidence_problems()`."""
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
    assert factory.run_records.redacted(HOSTED) == HOSTED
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


# ---------------------------------------------------------------- 477: an ANSI-C escape's citation


# ---------------------------------------------------------------- 481: `$'…'` split, and its record


@pytest.mark.portable
def test_an_ansi_c_word_splits_where_the_shell_does() -> None:
    """481: `_split()` reads a `$'…'` word by ANSI-C quoting, where a `\\` escapes the next
    character, so `\\'` closes nothing; a `$'` inside `"…"` or after a `\\` opens no such word."""
    ev = factory.evidence
    call = "echo $'it\\'s' && true"
    assert ev._split(call) == ([("", "echo $'it\\'s'"), ("&&", "true")], None)
    assert ev._split("echo $'it\\'s")[1] == ev.UNSPLIT_QUOTE
    assert ev._split("printf $'a\\\\' ; ls") == ([("", "printf $'a\\\\'"), (";", "ls")], None)
    assert ev._split("echo $'(x) `y` # z' | wc -c") == (
        [("", "echo $'(x) `y` # z'"), ("|", "wc -c")], None
    )  # fmt: skip
    assert ev._split('echo "$\'" && true') == ([("", 'echo "$\'"'), ("&&", "true")], None)
    assert ev._split("echo \\$'a\\' && true") == ([("", "echo \\$'a\\'"), ("&&", "true")], None)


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
    plain = [_call("cat <<'EOF'\na\r\nb\rc\n\nEOF", 0, "x\r\ny\n\n"), _call("ls", 1)]
    old = ev.evidence_run_text(1, "s-1", "build", plain)
    for record in [old, *(FIXTURES.glob("*.evidence.md"))]:
        record = record if isinstance(record, str) else record.read_text(encoding="utf-8")
        assert ev._lines(record) == record.splitlines()
    for text in ("", "a", "a\n", "a\n\n", "a\r\nb\rc", "\n"):
        assert ev._lines(text) == text.splitlines(), text


# ------------------------------------------------- 490: a never-ran refusal's record and shapes


# ------------------------------------------------------- 490 R9: a chain never read as its parts


# ------------------------------------------------------- 550: a citation matches by what ran


# ---------------------------------------------------------------- 563: a behaviour check's record

LISTED = (
    "VERDICT: PASS\n\nIt ran.\n\n## Evidence\n\n"
    "- `$ uv run --quiet --script scripts/sdlc.py tune > /tmp/tune.json` — exit 0, 31768 bytes.\n"
    "- `$ git status --short` — shows the modified docs.\n"
)


@pytest.mark.portable
def test_a_behaviour_check_is_judged_by_its_record_alone(tmp_path) -> None:
    """563: a behaviour check passes on its vouched record when its latest run holds a call that
    started and gave an exit, whatever its `## Evidence` says, or with none: citations written as
    list items, one never run, or no section at all. A red run is still a finding, never a stop."""
    rel = "reviews/round-1/behaviour.md"
    ran = [_call("git status --short", 0), _call("npm run e2e", 1)]
    for reply in (LISTED, "VERDICT: PASS\n\nIt ran.\n",
                  "VERDICT: PASS\n\n## Evidence\n\n$ never-ran --at-all\n"):  # fmt: skip
        assert _judged(tmp_path, rel, reply, ran, role="behaviour") == [], reply
    # An earlier run that ran nothing, then one that ran: the latest decides.
    assert _judged(tmp_path, rel, LISTED, [], ran, role="behaviour") == []


@pytest.mark.portable
def test_a_behaviour_check_that_ran_nothing_stops(tmp_path) -> None:
    """563: a behaviour check whose latest run holds no call that started and gave an exit (none,
    only the harness's refusals, only calls with no exit) stops in words saying its session ran no
    command, whatever it cites; one with no record, or one the script didn't write, still stops
    naming the record."""
    ev = factory.evidence
    rel = "reviews/round-1/behaviour.md"
    words = (f"{rel}: {ev.RAN_NOTHING}, by its {ev.EVIDENCE_NO_RECORD}, "
             "build/round-1.behaviour.evidence.md")  # fmt: skip
    refused = _call("git status", None, why=DENIED)
    background = _call("npm run e2e", None, why="it ran in the background")
    for runs in ([[]], [[refused]], [[background]], [[_call("ls", 0)], [refused]],
                 [[_call("ls", 0)], []]):  # fmt: skip
        assert _judged(tmp_path, rel, LISTED, *runs, role="behaviour") == [words], runs
    assert factory.mend_causes("behaviour", [words]) == ["no-evidence"]
    root = tmp_path / "repo"
    folder = root / ".sdlc" / "work" / NAME
    record = ev.evidence_record(folder, folder / rel)
    record.unlink()
    [missing] = ev.evidence_problems(root, folder, folder / rel, "behaviour")
    assert ev.EVIDENCE_NO_RECORD in missing and "no " in missing, missing
    forged = "# Evidence\n\n## Run 1\n\n### Call 1\n\nCommand:\n    ls\nExit: 0\n"
    record.write_text(forged, encoding="utf-8", newline="\n")
    [forged] = ev.evidence_problems(root, folder, folder / rel, "behaviour")
    assert "isn't one the script wrote" in forged, forged


@pytest.mark.parametrize("change", ["560", "561"])
def test_560_and_561_behaviour_checks_pass(tmp_path, change) -> None:
    """563: 560's and 561's round-1 behaviour replies, which cite as list items, and their
    records, read again: no evidence problem, since each session ran its commands."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    reply = folder / "reviews" / "round-1" / "behaviour.md"
    record = folder / "build" / "round-1.behaviour.evidence.md"
    for path, name in ((reply, f"evidence-{change}-behaviour.md"),
                       (record, f"evidence-{change}-behaviour.evidence.md")):  # fmt: skip
        path.parent.mkdir(parents=True, exist_ok=True)
        text = (FIXTURES / name).read_text(encoding="utf-8")
        if path == record:
            factory._vouch(root, folder, path, text)
        path.write_text(text, encoding="utf-8", newline="\n")
    assert "- `$ " in reply.read_text(encoding="utf-8"), "the list-item shape"
    assert factory.evidence.evidence_problems(root, folder, reply, "behaviour") == []


# ---------------------------------------------------------------- 607: a pipe's stage exits


def _staged(command: str, exit: int | None, stages: list[int] | None) -> dict:
    """A call of `command` that exited `exit`, its pipe's recorded `stages` (607 R5)."""
    return {**_call(command, exit), "stages": stages}


def _line(command: str, *exits: int) -> str:
    return " ".join([factory.evidence.stage_key(command), *map(str, exits)])


@pytest.mark.portable
def test_stage_key_is_a_short_sha256_of_the_command() -> None:
    """607 R5: the first 16 hex characters of the sha256 of the command's UTF-8."""
    command = "uv run pytest -q | tail -5 # é"
    want = hashlib.sha256(command.encode("utf-8")).hexdigest()[:16]
    assert factory.evidence.stage_key(command) == want


@pytest.mark.portable
def test_stage_lines_go_to_the_calls_they_belong_to() -> None:
    """607 R5, 611 R6: each call with an exit takes the line of its command's key at its own
    position, in the file's order, when it agrees with the call's exit (the last stage's, or the
    rightmost non-zero one); a disagreeing line, an unclaimed one and a malformed one are no
    call's, fewer lines than runs give none, and a call with no exit takes none."""
    staged = factory.evidence.staged_calls
    piped, other = "pytest -q | tail -5", "make | cat"
    calls = [_call(piped, 0), _call(piped, 1), _call(other, 0)]
    lines = "\n".join([_line(piped, 1, 0), _line(piped, 0, 1), _line("unrun | x", 0, 0),
                       "nothing here", f"{factory.evidence.stage_key(other)} 0 x",
                       _line(other, 2, 1)]) + "\n"  # fmt: skip
    got = staged(calls, lines)
    assert [c["stages"] for c in got] == [[1, 0], [0, 1], None], "in order; 2 1 disagrees with 0"
    assert [c["command"] for c in got] == [piped, piped, other]
    assert "stages" not in calls[0], "the calls given are left as they were"
    pipefail = staged([_call(piped, 2)], _line(piped, 2, 0) + "\n")
    assert pipefail[0]["stages"] == [2, 0], "the rightmost non-zero agrees, as under pipefail"
    assert staged([_call(piped, 3)], _line(piped, 1, 0) + "\n")[0]["stages"] is None
    later = staged([_call(piped, 1), _call(piped, 0)], _line(piped, 0, 0) + "\n")
    assert [c["stages"] for c in later] == [None, None], "fewer lines than runs: none (611 R6)"
    none = staged([_call(piped, None, why="it ran in the background")], _line(piped, 0, 0))
    assert none[0]["stages"] is None, "a call with no exit takes none"
    assert [c["stages"] for c in staged(calls, "")] == [None, None, None]


@pytest.mark.portable
def test_a_line_no_call_accounts_for_gives_none_its_stages() -> None:
    """607 F1: a key whose calls don't all have an exit (one ran in the background), or that has
    more lines than calls (a sub-agent's run of the same command, which the stream leaves out),
    gives none of its calls stages, so a green line written for another run never passes for a
    red one's."""
    ev = factory.evidence
    piped = "uv run pytest -q 2>&1 | tail -5"
    lines = f"{_line(piped, 0, 0)}\n{_line(piped, 1, 0)}\n"
    background = [_call(piped, None, why="it ran in the background"), _call(piped, 0)]
    alone = [_call(piped, 0)]
    for calls in (background, alone):
        staged = ev.staged_calls(calls, lines)
        assert all(c["stages"] is None for c in staged), staged
    two = ev.staged_calls([_call(piped, 0), _call(piped, 0)], lines)
    assert [c["stages"] for c in two] == [[0, 0], [1, 0]], "one line each: each its own"


@pytest.mark.portable
def test_a_call_that_never_ran_leaves_its_reruns_line() -> None:
    """607 F10: a call Claude Code denied or cancelled never reached `command-run` and wrote no
    line, so the run of the same command after it still takes its own line."""
    ev = factory.evidence
    piped = "uv run pytest -q 2>&1 | tail -5"
    denied = _call(piped, None, why=ev.NOT_EXECUTED + "denied")
    staged = ev.staged_calls([denied, _call(piped, 0)], f"{_line(piped, 1, 0)}\n")
    assert [c["stages"] for c in staged] == [None, [1, 0]], staged


@pytest.mark.portable
def test_a_run_without_its_capture_takes_no_other_line() -> None:
    """607 F11: a call `command-run` ran without its capture leaves its key alone in the stage
    file, and a line cut short counts as a line too, so a sub-agent's green line for the same
    command is never read as a red run's own."""
    ev = factory.evidence
    piped = "uv run pytest -q 2>&1 | tail -5"
    key = ev.stage_key(piped)
    for own in (key, f"{key} ", f"{key} -"):
        staged = ev.staged_calls([_call(piped, 0)], f"{own}\n{_line(piped, 0, 0)}\n")
        assert staged[0]["stages"] is None, (own, staged)
    alone = ev.staged_calls([_call(piped, 0)], f"{_line(piped, 0, 0)}\n")
    assert alone[0]["stages"] == [0, 0], "its own line alone is still read"


@pytest.mark.portable
def test_a_run_with_no_stage_line_never_takes_the_next() -> None:
    """611 R6: a key's lines go to its runs by position: a run errexit stopped leaves its key
    alone, so the run after it takes its own line, `1 0`, never the first run's slot; a line that
    disagrees with its own run's exit gives it nothing, and is never handed to another."""
    ev = factory.evidence
    piped = "uv run pytest -q 2>&1 | tail -5"
    key = ev.stage_key(piped)
    staged = ev.staged_calls([_call(piped, 1), _call(piped, 0)], f"{key}\n{_line(piped, 1, 0)}\n")
    assert [c["stages"] for c in staged] == [None, [1, 0]], staged
    swapped = ev.staged_calls(
        [_call(piped, 1), _call(piped, 0)], f"{_line(piped, 0, 0)}\n{_line(piped, 1, 1)}\n"
    )
    assert [c["stages"] for c in swapped] == [None, None], "each line disagrees with its run"


@pytest.mark.portable
def test_a_hook_refused_call_leaves_its_reruns_line() -> None:
    """611 R7: a call a `PreToolUse` hook refused never reached `command-run` and wrote no line,
    so the rerun after it takes its own, `1 0`."""
    ev = factory.evidence
    piped = "uv run pytest -q 2>&1 | tail -5"
    hooked = _call(piped, None, why="PreToolUse:Bash hook error: [guard]: no")
    assert ev._hook_refused(hooked)
    staged = ev.staged_calls([hooked, _call(piped, 0)], f"{_line(piped, 1, 0)}\n")
    assert [c["stages"] for c in staged] == [None, [1, 0]], staged


@pytest.mark.portable
def test_alias_or_set_v_keeps_a_capture_off() -> None:
    """607 F13, 611 R8: `alias`, or a `set` turning `verbose` on or off by any of its option words,
    or `shopt` naming `verbose`, which bash would apply to the capture it reads after them, keeps
    a capture off; the letters inside another word, or a `-v` of a later command, don't."""
    joiner = factory.evidence.capture_joiner
    aliased = "shopt -s expand_aliases; alias for='echo A'\na | b"
    for held in ("set -v\necho a | cat", "set -xv; a | b", "set -o verbose\na | b", aliased,
                 "set +v; a | b", "set -e -v; a | b", "set -x -v; a | b",
                 "set -euo pipefail -o verbose; a | b", "shopt -o -s verbose; a | b",
                 "shopt -so verbose; a | b", "set -e +o verbose; a | b"):  # fmt: skip
        assert joiner(held) is None, held
    for kept in ("pytest -k alias_x | tail -5", "git reset -v | cat", "grep -v x f | wc -l",
                 "set -euo pipefail; a | b", "set -e -x; a | b",
                 "set -e && grep -v x f | wc -l", "set -e; grep -v x f | wc -l"):  # fmt: skip
        assert joiner(kept) == ";", kept


@pytest.mark.portable
def test_only_the_word_trap_keeps_a_capture_off() -> None:
    """607 F7: `trap`, or one of zsh's trap functions, keeps a capture off; a command holding the
    letters inside another word (`bootstrap`) gets its capture."""
    joiner = factory.evidence.capture_joiner
    assert joiner("pytest tests/test_bootstrap.py | tail -5") == ";"
    for held in ("trap 'echo x' ERR; a | b", "TRAPZERR() :; a | b", "a | b; trap - EXIT"):
        assert joiner(held) is None, held


@pytest.mark.portable
def test_a_calls_stages_round_trip_through_the_record() -> None:
    """607 R6: a call with stage exits gets `Stages:` on the line after its `Exit:` line, read
    back as `stages`; a call without them is written as before and read back with `stages` None,
    as is every committed fixture; an output line reading `Stages: …` is output."""
    ev = factory.evidence
    plain = [_call("ls", 0, "Stages: 9 9"), _call("make", None, why="no result came")]
    staged = [_staged("pytest -q | tail -5", 0, [1, 0]), *plain]
    text = ev.evidence_run_text(1, "s-1", "build", staged)
    assert "Exit: 0\nStages: 1 0\nOutput:\n" in text, text
    got = ev.read_evidence_record(text)
    assert [c["stages"] for c in got] == [[1, 0], None, None]
    assert [c["output"] for c in got] == ["", "Stages: 9 9", ""]
    assert ev.evidence_run_text(
        1, "s-1", "build", [{**c, "stages": None} for c in plain]
    ) == ev.evidence_run_text(1, "s-1", "build", plain), "no stages: today's bytes"
    assert "Stages:" not in ev.evidence_run_text(1, "s-1", "build", staged[1:]).replace(
        "    Stages: 9 9", ""
    )
    for record in sorted(FIXTURES.glob("*.evidence.md")):
        calls = ev.read_evidence_record(record.read_text(encoding="utf-8"))
        assert calls and all(c["stages"] is None for c in calls), record.name


def test_a_red_producer_behind_a_green_tail_is_recorded_end_to_end(
    tmp_path, monkeypatch, capfd
) -> None:
    """607 R12: a real red producer piped into a green `tail`, run through `command-run` with a
    stage file, its call read from a stream as `session_calls()` reads it and given its stage
    exits, written to the record and read back: the record shows the producer's exit, `1 0`, and
    the same path with a green producer `0 0`; neither is a stop (642). Any link that drops the
    stage exits fails it."""
    ev = factory.evidence
    root = _change(tmp_path)
    monkeypatch.chdir(root)
    stages = tmp_path / "stages.txt"
    for producer, red in (("sh -c 'echo 1 failed; exit 1'", True), ("echo 1 passed", False)):
        stages.write_text("", encoding="utf-8", newline="\n")
        command = f"{producer} | tail -5"
        script = f"eval {shlex.quote(command)} < /dev/null && pwd -P >| /dev/null"
        assert factory.cmd_command_run(root, NAME, "normal", None, script, None, stages) == 0
        calls = ev.session_calls(_stream((command, capfd.readouterr().out, False)))
        calls = ev.staged_calls(calls, stages.read_text(encoding="utf-8"))
        reply = "Done.\n\n## Evidence\n\nThe producer ran.\n"
        assert _judged(tmp_path, "build/round-1.md", reply, calls) == [], producer
        folder = root / ".sdlc" / "work" / NAME
        record = ev.evidence_record(folder, folder / "build" / "round-1.md")
        [read] = ev.read_evidence_record(record.read_text(encoding="utf-8"))
        assert (read["exit"], read["stages"]) == (0, [1 if red else 0, 0]), (producer, read)
