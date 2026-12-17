"""377: the user-only guard, `scripts/guard.py`, the plugin's `PreToolUse` hook. A step of a
user-only skill (an `sdlc.py` write a skill's rules grant) is denied unless the newest skill the
person started grants it, asked about when the transcript can't be read, and left to the rules
otherwise. Every transcript here is built from `tests/test_metrics.py`'s entry helpers, the shapes
Claude Code writes, never written fresh."""

from __future__ import annotations

import ast
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest
from test_metrics import _skill_call, _write, asst, cmd, result, tool, user
from test_skills import SKILLS, _bash_rules, _plugin

pytestmark = pytest.mark.portable

ROOT = Path(__file__).resolve().parents[1]
GUARD_PY = ROOT / "scripts" / "guard.py"
SDLC_PY = ROOT / "scripts" / "sdlc.py"
SCRIPT = '"${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py'


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


guard = _load("sdlc_guard_test", GUARD_PY)


def _run(step: str) -> str:
    return f"uv run --quiet --script {SCRIPT} {step}"


def _decide(capsys, payload: object) -> dict | None:
    """The guard run in process on one hook input: its decision, or None when it printed
    nothing."""
    raw = payload if isinstance(payload, bytes) else json.dumps(payload).encode("utf-8")
    assert guard.main(raw) == 0
    out = capsys.readouterr()
    assert "Traceback" not in out.err
    if not out.out.strip():
        return None
    found = json.loads(out.out)
    assert found["hookSpecificOutput"]["hookEventName"] == "PreToolUse"
    assert found["hookSpecificOutput"]["permissionDecision"] != "allow"
    return found["hookSpecificOutput"]


def _call(tmp_path: Path, command: str, entries: list[dict] | None, tool_name: str = "Bash"):
    payload = {"tool_name": tool_name, "tool_input": {"command": command}}
    if entries is not None:
        payload["transcript_path"] = str(_write(tmp_path / "t", "s", entries))
    return payload


# ---------------------------------------------------------------- what is guarded (R2, R3, R10)


def test_guarded_is_the_skills_rules_less_read_only() -> None:
    sdlc = _load("sdlc_guard_sdlc", SDLC_PY)
    expected: dict[str, set[str]] = {}
    for skill in SKILLS:
        if _plugin(skill) != "sdlc":
            continue
        for rule in _bash_rules(skill):
            m = re.search(r"scripts/sdlc\.py (\S+)", rule)
            if m and m[1] not in sdlc.READ_ONLY:
                expected.setdefault(m[1], set()).add(skill.parent.name)
    found = guard.guarded()
    assert {k: set(v) for k, v in found.items()} == expected
    assert found["new"] == {"intent"}
    assert found["ship"] == {"ship"}
    assert found["close"] == {"close", "drop"}
    assert found["drop"] == {"drop"}
    assert found["sync"] == {"intent", "spec", "ship", "triage"}
    assert not set(sdlc.READ_ONLY) & set(found)


def test_guard_read_only_is_sdlcs() -> None:
    sdlc = _load("sdlc_guard_sdlc_ro", SDLC_PY)
    assert tuple(guard.READ_ONLY) == tuple(sdlc.READ_ONLY)


def test_guard_reads_through_metrics_and_imports_nothing_else() -> None:
    source = GUARD_PY.read_text(encoding="utf-8")
    tree = ast.parse(source)
    imported = {
        alias.name.split(".")[0]
        for node in ast.walk(tree)
        if isinstance(node, ast.Import)
        for alias in node.names
    } | {
        (node.module or "").split(".")[0]
        for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom)
    }
    assert imported <= set(sys.stdlib_module_names), imported - set(sys.stdlib_module_names)
    assert "subprocess" not in imported
    assert 'sdlc.py"' not in source and "'sdlc.py'" not in source, "guard.py loads sdlc.py"
    assert "# dependencies = []" in source
    defined = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
    copied = {"_lines", "_entry_text", "_only_tool_results", "_harness"} & defined
    assert not copied, f"guard.py copies metrics.py's {copied}"
    assigned = {t.id for n in tree.body if isinstance(n, ast.Assign) for t in n.targets
                if isinstance(t, ast.Name)}  # fmt: skip
    assert not {"SKILL_RE", "COMMAND_RE"} & assigned
    loads = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and n.value == "metrics.py"]
    assert len(loads) == 1, "guard.py loads metrics.py by path, once"


def test_no_agent_or_factory_skill_runs_sdlc_by_hand() -> None:
    """R12: the factory reaches `sdlc.py` only as a subprocess, which no hook sees."""
    sdlc = _load("sdlc_guard_sdlc_r12", SDLC_PY)
    files = [
        *(ROOT / "plugins" / "factory" / "skills").rglob("*.md"),
        *(ROOT / "plugins" / "factory" / "agents").glob("*.md"),
        *(ROOT / "agents").glob("*.md"),
    ]
    for folder in ("plugins/factory/skills", "plugins/factory/agents", "agents"):
        assert any(f.is_relative_to(ROOT / folder) for f in files), f"{folder} holds nothing"
    found = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        head = text.split("\n---", 1)[0] if text.startswith("---") else ""
        rules = [ln for ln in head.splitlines() if "Bash(" in ln and "sdlc.py" in ln]
        runs = [c for c in sdlc.bash_commands(text) if "sdlc.py" in c]
        found += [f"{path.relative_to(ROOT).as_posix()}: {x}" for x in rules + runs]
    assert not found, found


# ---------------------------------------------------------------- outside its skill (R4, R6)


@pytest.mark.parametrize(
    "entries",
    [
        pytest.param([], id="no-skill"),
        pytest.param([user(0, "open a change for reopening drafts")], id="plain-words"),
        pytest.param([cmd(0, "sdlc:status"), user(1, "now open one")], id="another-skill"),
        pytest.param([cmd(0, "sdlc-factory:build", "12")], id="a-factory-skill"),
    ],
)
def test_a_step_outside_its_skill_is_denied(tmp_path: Path, capsys, entries) -> None:
    got = _decide(capsys, _call(tmp_path, _run("new reopen-drafts"), entries))
    assert got["permissionDecision"] == "deny"
    reason = got["permissionDecisionReason"]
    assert "`sdlc.py new`" in reason and "/sdlc:intent" in reason
    assert "ask the person" in reason.lower()
    assert "only mentions" in reason and "command position" in reason


def test_a_deny_names_every_skill_granting_the_step(tmp_path: Path, capsys) -> None:
    got = _decide(capsys, _call(tmp_path, _run("close 012"), [cmd(0, "sdlc:status")]))
    assert got["permissionDecision"] == "deny"
    assert "/sdlc:close" in got["permissionDecisionReason"]
    assert "/sdlc:drop" in got["permissionDecisionReason"]


QUOTE = "<command-name>/sdlc:intent</command-name>"


def typed(t: float, name: str, args: str = "") -> dict:
    """A slash command as Claude Code records a typed one: `<command-message>` first, then the
    name and arguments (`test_metrics.cmd()` writes the name first)."""
    text = (f"<command-message>{name}</command-message>\n<command-name>/{name}</command-name>\n"
            f"<command-args>{args}</command-args>")  # fmt: skip
    return user(t, text)


@pytest.mark.parametrize(
    "entries",
    [
        pytest.param(
            [user(0, QUOTE, origin={"kind": "task-notification"})],
            id="task-notification",
        ),
        pytest.param([user(0, QUOTE, isCompactSummary=True)], id="compaction"),
        pytest.param(
            [cmd(0, "sdlc:status"), user(1, QUOTE, isCompactSummary=True)],
            id="compaction-after-a-skill",
        ),  # fmt: skip
        pytest.param(
            [user(0, " /sdlc:intent", origin={"kind": "task-notification"})],
            id="harness-text-form",
        ),
        pytest.param(
            [user(0, typed(0, "sdlc:intent")["message"]["content"], isCompactSummary=True)],
            id="harness-typed-shape",
        ),
        pytest.param(_skill_call(0, "sdlc:intent"), id="a-skill-call"),
        pytest.param(
            [
                asst(0, "m0", [tool("Read", "r0")]),
                user(1, [{"type": "tool_result", "tool_use_id": "r0", "content": " /sdlc:intent"}]),
            ],
            id="a-tool-result",
        ),  # fmt: skip
        pytest.param([user(0, QUOTE, isMeta=True)], id="meta"),
        pytest.param([cmd(0, "sdlc:intent"), cmd(1, "compact")], id="compact-ends-it"),
        pytest.param([cmd(0, "sdlc:intent"), cmd(1, "sdlc-factory:land")], id="another-plugin"),
        pytest.param([cmd(0, "sdlc:intent"), user(1, " /other:thing")], id="text-other-command"),
        pytest.param(
            [typed(0, "sdlc:intent"), typed(1, "sdlc-factory:land")],
            id="typed-shape-another-plugin",
        ),  # fmt: skip
        pytest.param([typed(0, "sdlc:intent"), typed(1, "other:thing")], id="typed-shape-other"),
        pytest.param([typed(0, "sdlc:intent"), typed(1, "compact")], id="typed-shape-compact"),
        pytest.param([typed(0, "sdlc:status")], id="typed-shape-another-skill"),
        pytest.param(
            [
                typed(0, "sdlc:status"),
                user(1, f"see {QUOTE} and <command-message>x</command-message>"),
                user(2, f"<command-message>x</command-message> then {QUOTE}"),
            ],
            id="a-quoted-tag-in-prose",
        ),  # fmt: skip
    ],
)
def test_only_the_person_starts_a_skill(tmp_path: Path, capsys, entries) -> None:
    got = _decide(capsys, _call(tmp_path, _run("new reopen-drafts"), entries))
    assert got["permissionDecision"] == "deny"


# ---------------------------------------------------------------- inside its skill (R5)


DIALOG = {"answers": {"Open it?": "yes"}}


@pytest.mark.parametrize(
    "entries",
    [
        pytest.param([cmd(0, "sdlc:intent", "reopen drafts")], id="typed"),
        pytest.param([typed(0, "sdlc:intent", "reopen drafts")], id="typed-as-recorded"),
        pytest.param(
            [
                typed(0, "sdlc:intent"),
                user(1, "Base directory for this skill: ...", isMeta=True),
                user(2, "/tmp is where drafts live"),
                user(3, "  /drafts/old ones too"),
            ],
            id="a-reply-starting-with-a-path",
        ),  # fmt: skip
        pytest.param(
            [
                typed(0, "sdlc:intent"),
                user(1, "/other:thing", origin={"kind": "task-notification"}),
                user(2, "/other:thing", isCompactSummary=True),
            ],
            id="a-harness-command-after-it",
        ),  # fmt: skip
        pytest.param(
            [user(0, " /sdlc:intent reopen drafts"), *_skill_call(1, "sdlc:intent")],
            id="text-then-skill-call",
        ),  # fmt: skip
        pytest.param(
            [
                cmd(0, "sdlc:intent"),
                user(1, "Base directory for this skill: ...", isMeta=True),
                asst(2, "m2", [tool("AskUserQuestion", "q2")]),
                result(3, "q2", toolUseResult=DIALOG),
                user(4, "drafts should reopen for 30 days"),
                asst(5, "m5", [tool("Bash", "b5")]),
                result(6, "b5"),
                user(7, "[Request interrupted by user]"),
                user(8, "yes"),
                user(9, f"note {QUOTE}", origin={"kind": "task-notification"}),
            ],
            id="interview-dialog-meta-results",
        ),  # fmt: skip
        pytest.param([user(0, [{"type": "text", "text": "/sdlc:intent"}])], id="text-blocks"),
    ],
)
def test_a_step_inside_its_skill_passes(tmp_path: Path, capsys, entries) -> None:
    command = f"{_run('new reopen-drafts')} && {_run('sync 377')}"
    assert _decide(capsys, _call(tmp_path, command, entries)) is None


def test_a_step_granted_by_two_skills_passes_under_either(tmp_path: Path, capsys) -> None:
    for skill in ("close", "drop"):
        got = _decide(capsys, _call(tmp_path / skill, _run("close 012"), [cmd(0, f"sdlc:{skill}")]))
        assert got is None, skill


# ---------------------------------------------------------------- every way it's written (R7)


@pytest.mark.parametrize(
    "command",
    [
        _run("new x"),
        'uv run --quiet --script "/abs/plugin/scripts/sdlc.py" new x',
        "uv run --script scripts/sdlc.py new x",
        "python scripts/sdlc.py new x",
        "cd /tmp; python3 scripts/sdlc.py new x",
        f"{_run('status')} | cat\n{_run('new x')}",
    ],
)
def test_every_way_the_command_is_written(tmp_path: Path, capsys, command: str) -> None:
    got = _decide(capsys, _call(tmp_path, command, [cmd(0, "sdlc:status")]))
    assert got["permissionDecision"] == "deny"
    assert _decide(capsys, _call(tmp_path / "in", command, [cmd(0, "sdlc:intent")])) is None


def test_a_chain_is_denied_when_any_step_isnt_the_skills(tmp_path: Path, capsys) -> None:
    command = f"{_run('status')} && {_run('ship 012')}"
    got = _decide(capsys, _call(tmp_path, command, [cmd(0, "sdlc:status")]))
    assert got["permissionDecision"] == "deny"
    assert "`sdlc.py ship`" in got["permissionDecisionReason"]
    passing = f"{_run('preflight 012')} && {_run('ship 012')}"
    assert _decide(capsys, _call(tmp_path / "s", passing, [cmd(0, "sdlc:ship")])) is None
    mixed = f"{_run('ship 012')}; {_run('new x')}"
    got = _decide(capsys, _call(tmp_path / "m", mixed, [cmd(0, "sdlc:ship")]))
    assert got["permissionDecision"] == "deny"
    assert "`sdlc.py new`" in got["permissionDecisionReason"]
    assert "`sdlc.py ship`" not in got["permissionDecisionReason"]


def test_powershell_is_guarded_too(tmp_path: Path, capsys) -> None:
    """R5: a PowerShell call is matched on its text, a here-string's mention included."""
    entries = [cmd(0, "sdlc:status")]
    got = _decide(capsys, _call(tmp_path, _run("new x"), entries, tool_name="PowerShell"))
    assert got["permissionDecision"] == "deny"
    here = "$body = @'\nthen run sdlc.py new x\n'@\nSet-Content notes.md $body"
    got = _decide(capsys, _call(tmp_path / "h", here, entries, tool_name="PowerShell"))
    assert got["permissionDecision"] == "deny"
    inside = "pwsh -Command \"Write-Output 'sdlc.py new x'\""
    got = _decide(capsys, _call(tmp_path / "p", inside, entries))
    assert got["permissionDecision"] == "deny"


# ---------------------------------------------------------------- a run, not a mention (392)


ISSUE_391 = """cat > issue.md <<'EOF'
## The guard refuses a heredoc

Writing this body with `sdlc.py retro` in it was refused, though nobody ran
`uv run --script scripts/sdlc.py retro`. It doesn't run anything.
EOF"""


@pytest.mark.parametrize(
    "command",
    [
        pytest.param(ISSUE_391, id="issue-391-heredoc"),
        pytest.param("tee notes.md <<'EOF'\nthen sdlc.py new x, don't\nEOF", id="tee-heredoc"),
        pytest.param(
            'gh issue create --title t --body-file - <<"EOF"\nsdlc.py ship 012 it\'s\nEOF',
            id="gh-heredoc",
        ),  # fmt: skip
        pytest.param("cat > b.md <<EOF\nrun sdlc.py new x later\nEOF", id="unquoted-heredoc"),
        pytest.param('git commit -m "Say why sdlc.py close 012 refuses"', id="commit-message"),
        pytest.param(
            'gh issue create --title "sdlc.py ship" --body "when sdlc.py ship runs"',
            id="gh-body",
        ),  # fmt: skip
        pytest.param("grep -rn 'sdlc.py inbox-commit' scripts/", id="grep"),
        pytest.param('echo "then sdlc.py new x" >> notes.md', id="echo"),
        pytest.param("printf $'then sdlc.py new x\\'s\\n' > notes.md", id="dollar-quote"),
        pytest.param("ls # sdlc.py new x", id="comment"),
        pytest.param(
            "git commit -m \"$(cat <<'EOF'\nWhy sdlc.py retro isn't run\nEOF\n)\"",
            id="commit-heredoc-substitution",
        ),  # fmt: skip
    ],
)
def test_a_mention_passes(tmp_path: Path, capsys, monkeypatch, command: str) -> None:
    """R1: text a command only writes is no run: nothing printed, nothing read."""

    def refuse(*_):
        raise AssertionError("read")

    monkeypatch.setattr(guard, "_metrics", refuse)
    monkeypatch.setattr(guard, "guarded", refuse)
    assert guard.run_steps(command) == []
    assert _decide(capsys, _call(tmp_path, command, [cmd(0, "sdlc:status")])) is None


RUN = _run("new x")


@pytest.mark.parametrize(
    "command",
    [
        pytest.param(RUN, id="plain"),
        *(pytest.param(f"ls {sep} {RUN}", id=f"after-{name}")
          for sep, name in (("&&", "and"), ("||", "or"), (";", "semi"), ("|", "pipe"),
                            ("|&", "pipe-amp"), ("&", "background"), ("\n", "newline"))),
        pytest.param(f"( cd /tmp && {RUN} )", id="subshell"),
        pytest.param(f"{{ cd /tmp; {RUN}; }}", id="group"),
        pytest.param(f"echo $({RUN})", id="substitution"),
        pytest.param(f"echo `{RUN}`", id="backticks"),
        pytest.param(f"diff <({RUN}) b", id="process-substitution"),
        pytest.param(f'git commit -m "$({RUN})"', id="substitution-in-quotes"),
        pytest.param(f"cat <<EOF\nsee $({RUN})\nEOF", id="heredoc-substitution"),
        pytest.param(f"cat <<EOF\nsee `{RUN}`\nEOF", id="heredoc-backticks"),
        pytest.param(f"bash <<'EOF'\n{RUN}\nEOF", id="bash-quoted-heredoc"),
        pytest.param(f"sh <<EOF\n{RUN}\nEOF", id="sh-heredoc"),
        pytest.param(f'bash <<< "{RUN}"', id="here-string"),
        pytest.param(f'echo "{RUN}" | bash', id="piped-to-a-shell"),
        pytest.param(f"printf '%s\\n' '{RUN}' |& sh -s", id="piped-to-sh-s"),
        pytest.param(f'sh -c "{RUN}"', id="sh-c"),
        pytest.param(f"bash -lc '{RUN}'", id="bash-lc"),
        pytest.param(f"zsh -c '{RUN}'", id="zsh-c"),
        pytest.param(f'eval "{RUN}"', id="eval"),
        pytest.param(f"env FOO=1 {RUN}", id="env"),
        pytest.param(f"X=1 {RUN}", id="assignment"),
        pytest.param(f"sudo {RUN}", id="sudo"),
        pytest.param(f"nohup {RUN}", id="nohup"),
        pytest.param(f"time {RUN}", id="time"),
        pytest.param(f"command {RUN}", id="command"),
        pytest.param(f"sudo -u root bash -c '{RUN}'", id="sudo-shell"),
        pytest.param(f"uv run --quiet --script {SCRIPT} \\\n  new x", id="backslash-newline"),
        pytest.param(f'uv run --quiet --script {SCRIPT} "new" x', id="quoted-step"),
    ],
)  # fmt: skip
def test_a_run_is_denied_wherever_it_runs(tmp_path: Path, capsys, command: str) -> None:
    """R2: a step the call would run is refused outside its skill, wherever it runs."""
    got = _decide(capsys, _call(tmp_path, command, [cmd(0, "sdlc:status")]))
    assert got and got["permissionDecision"] == "deny", command
    assert _decide(capsys, _call(tmp_path / "in", command, [cmd(0, "sdlc:intent")])) is None


# A quoted heredoc fed to a shell whose body won't parse whole, for an apostrophe in prose (425).
PROSE = "echo we don't wait"


@pytest.mark.parametrize(
    "command",
    [
        pytest.param(f"bash <<'EOF'\n{PROSE}\nsudo {RUN}\nEOF", id="sudo"),
        pytest.param(f"bash <<'EOF'\nsudo {RUN}\n{PROSE}\nEOF", id="sudo-before-the-prose"),
        pytest.param(f"sh <<'EOF'\n{PROSE}\nenv A=1 {RUN}\nEOF", id="env"),
        pytest.param(f'zsh <<"EOF"\n{PROSE}\nsudo -u root {RUN}\nEOF', id="double-quoted"),
        pytest.param(f"bash <<-'EOF'\n\t{PROSE}\n\tsudo {RUN}\n\tEOF", id="tab-stripped"),
        pytest.param(f"bash <<'EOF'\n{PROSE}\nsudo python3 /opt/x/sdlc.py new x\nEOF", id="a-path"),
        pytest.param(
            f"bash <<'EOF'\n{PROSE}\nsudo uv run --script {SCRIPT} \\\n  new x\nEOF",
            id="backslash-newline",
        ),  # fmt: skip
        pytest.param(f"bash <<'EOF'\nsudo {RUN} --why it's\nEOF", id="on-the-unparsed-line"),
        # A backslash ending a comment continues nothing: the next line is a command (round 1).
        pytest.param(f"bash <<'EOF'\n{PROSE}\n# clean up \\\n{RUN}\nEOF", id="comment-backslash"),
        pytest.param(
            f"bash <<'EOF'\n{PROSE}\ncd /tmp  # then \\\n{RUN}\nEOF",
            id="trailing-comment-backslash",
        ),  # fmt: skip
        # A quoted string spanning lines, with a run between two of them, as bash reads it.
        pytest.param(
            f"bash <<'EOF'\necho 'a\nb'; {RUN}; echo 'c\nd'\n{PROSE}\nEOF",
            id="quotes-spanning-lines",
        ),  # fmt: skip
    ],
)
def test_a_quoted_shell_heredoc_is_read_line_by_line(tmp_path: Path, capsys, command) -> None:
    """425: a quoted heredoc fed to a shell whose body won't parse whole is read as bash reads it,
    lines gathered until they parse, so a run in it is refused whatever wraps it, an unterminated
    tail matched on its text, a comment's backslash continuing nothing, a quote spanning lines
    read as one string."""
    assert set(guard.run_steps(command)) == {"new"}, command
    got = _decide(capsys, _call(tmp_path, command, [cmd(0, "sdlc:status")]))
    assert got and got["permissionDecision"] == "deny", command


def test_an_apostrophe_in_a_shell_heredoc_no_longer_reads_the_call_coarsely() -> None:
    """425: prose with an apostrophe in a quoted shell heredoc is no run, and the rest of the call
    is still scanned as commands, not by `RUN_RE`: a run outside the heredoc is found behind
    `sudo`, and a mention outside it is no run."""
    heredoc = f"bash <<'EOF'\n{PROSE}\nEOF"
    assert guard.run_steps(heredoc) == []
    assert guard.run_steps(f"{heredoc}\nsudo {RUN}") == ["new"]
    assert guard.run_steps(f'{heredoc}\ngit commit -m "a; sdlc.py new x"') == []


@pytest.mark.parametrize(
    ("command", "steps"),
    [
        # An unquoted heredoc to a shell is scanned whole, as before: unparsed, `RUN_RE` reads it.
        pytest.param(f"bash <<EOF\n{PROSE}\nsudo {RUN}\nEOF", [], id="unquoted"),
        pytest.param(f"bash <<EOF\n{PROSE}\n{RUN}\nEOF", ["new"], id="unquoted-plain"),
        # A heredoc fed to no shell is text.
        pytest.param(f"cat <<'EOF'\n{PROSE}\nsudo {RUN}\nEOF", [], id="not-a-shell"),
        # A body that parses whole is read whole: a quote spanning lines is a string.
        pytest.param(f"bash <<'EOF'\necho 'a\nsudo {RUN}\nb'\nEOF", [], id="parses-whole"),
    ],
)
def test_other_heredocs_are_read_as_before(command: str, steps: list[str]) -> None:
    """425: only a quoted heredoc fed to a shell, whose body won't parse whole, is read line by
    line."""
    assert guard.run_steps(command) == steps


def test_every_skill_command_is_still_found() -> None:
    """R3: every step the text match finds in a skill's own commands, the scanner finds too."""
    sdlc = _load("sdlc_guard_sdlc_r3", SDLC_PY)
    seen = 0
    for skill in SKILLS:
        if _plugin(skill) != "sdlc":
            continue
        for command in sdlc.bash_commands(skill.read_text(encoding="utf-8")):
            wanted = set(guard.subcommands(command))
            seen += bool(wanted)
            missing = wanted - set(guard.run_steps(command))
            assert not missing, f"{skill.parent.name}: {command!r} loses {missing}"
    assert seen > 50


def test_an_unparsed_line_refuses_only_the_run_form(tmp_path: Path, capsys) -> None:
    """R4: a line that won't parse refuses the plain run form, and lets a mention through."""
    entries = [cmd(0, "sdlc:status")]
    got = _decide(capsys, _call(tmp_path, f'{RUN}; echo "oops', entries))
    assert got["permissionDecision"] == "deny"
    assert (
        _decide(capsys, _call(tmp_path / "m", 'git commit -m "about sdlc.py new x', entries))
        is None
    )
    assert guard.run_steps("python3 scripts/sdlc.py new x `") == ["new"]


@pytest.mark.parametrize(
    "command",
    [
        pytest.param("echo $(ls", id="unbalanced-substitution"),
        pytest.param("echo sdlc.py \\", id="trailing-backslash"),
        pytest.param("cat <<", id="no-delimiter"),
        pytest.param("cat <<EOF\nsdlc.py new x", id="unterminated-heredoc"),
        pytest.param("echo " + "$(" * 50 + RUN + ")" * 50, id="deep-nesting"),
        pytest.param("cat <<'EOF'\n" + "sdlc.py new x it's\n" * 12000 + "EOF", id="large"),
        pytest.param("bash <<'EOF'\n" + "sdlc.py new x it's\n" * 12000 + "EOF", id="large-shell"),
        pytest.param("( ) ) ; ;; & | <( `", id="stray"),
        pytest.param("sh -c", id="c-with-no-string"),
    ],
)
def test_the_scanner_never_raises(tmp_path: Path, capsys, command: str) -> None:
    """R8: the scanner returns a list on any input, and a run past `DEPTH` is still found."""
    assert isinstance(guard.run_steps(command), list)
    _decide(capsys, _call(tmp_path, command, [cmd(0, "sdlc:status")]))


def test_a_run_past_depth_is_still_found() -> None:
    """R8: past `DEPTH` the innermost text is matched as text; an unterminated heredoc's body runs
    to the end, as bash reads it."""
    assert "new" in guard.run_steps("echo " + "$(" * 50 + RUN + ")" * 50)
    assert guard.run_steps("cat <<EOF\nsdlc.py new x") == []
    assert guard.run_steps("sh <<EOF\n" + RUN) == ["new"]


# ---------------------------------------------------------------- what costs nothing (R8)


@pytest.mark.parametrize(
    "payload",
    [
        {"tool_name": "Read", "tool_input": {"file_path": "scripts/sdlc.py"}},
        {"tool_name": "Bash", "tool_input": {"command": "ls -la"}},
        {"tool_name": "Bash", "tool_input": {"command": _run("status")}},
        {"tool_name": "Bash", "tool_input": {"command": f"{_run('vet')} && {_run('status')}"}},
        {"tool_name": "Bash", "tool_input": {"command": _run("upgrade 012")}},
        {"tool_name": "Bash", "tool_input": {"command": _run("accept 012")}},
    ],
)
def test_an_unguarded_call_reads_nothing(tmp_path: Path, capsys, monkeypatch, payload) -> None:
    def refuse():
        raise AssertionError("metrics.py was loaded")

    monkeypatch.setattr(guard, "_metrics", refuse)
    payload = {**payload, "transcript_path": str(tmp_path / "missing.jsonl")}
    assert _decide(capsys, payload) is None


def test_a_call_with_no_sdlc_reads_no_skill(capsys, monkeypatch) -> None:
    monkeypatch.setattr(guard, "guarded", lambda: (_ for _ in ()).throw(AssertionError("read")))
    monkeypatch.setattr(guard, "run_steps", lambda _: (_ for _ in ()).throw(AssertionError("scan")))
    for command in ("git status", f"{_run('status')} && {_run('vet')}"):
        assert _decide(capsys, {"tool_name": "Bash", "tool_input": {"command": command}}) is None


# ---------------------------------------------------------------- when it can't tell (R9)


def test_an_unreadable_transcript_asks(tmp_path: Path, capsys, monkeypatch) -> None:
    base = {"tool_name": "Bash", "tool_input": {"command": _run("new x")}}
    for payload in (base, {**base, "transcript_path": str(tmp_path / "missing.jsonl")},
                    {**base, "transcript_path": str(tmp_path)}):  # fmt: skip
        got = _decide(capsys, payload)
        assert got["permissionDecision"] == "ask", payload
        assert "couldn't tell" in got["permissionDecisionReason"]
    path = _write(tmp_path / "t", "s", [cmd(0, "sdlc:status")])

    def broken():
        raise RuntimeError("boom")

    monkeypatch.setattr(guard, "_metrics", broken)
    got = _decide(capsys, {**base, "transcript_path": str(path)})
    assert got["permissionDecision"] == "ask"


def test_unreadable_skills_ask(tmp_path: Path, capsys, monkeypatch) -> None:
    def broken():
        raise OSError("skills gone")

    monkeypatch.setattr(guard, "guarded", broken)
    got = _decide(capsys, _call(tmp_path, _run("new x"), [typed(0, "sdlc:intent")]))
    assert got["permissionDecision"] == "ask"
    assert "skills couldn't be read" in got["permissionDecisionReason"]


@pytest.mark.parametrize(
    "raw",
    [b"not json", b"[]", b'{"tool_name": "Bash"}', b'{"tool_name": "Bash", "tool_input": {}}',
     b'{"tool_name": "Bash", "tool_input": {"command": 3}}', b"\xff\xfe"],
)  # fmt: skip
def test_no_command_prints_nothing(capsys, raw: bytes) -> None:
    assert _decide(capsys, raw) is None


def test_odd_lines_neither_raise_nor_count(tmp_path: Path, capsys) -> None:
    path = tmp_path / "odd.jsonl"
    lines = [
        json.dumps({"type": "user", "message": None}),
        json.dumps({"type": "user", "message": {"content": {"text": "/sdlc:intent"}}}),
        json.dumps({"type": "user"}),
        json.dumps({"type": "user", "message": {"content": [None, 3, "/sdlc:intent"]}}),
        json.dumps({"type": "user", "message": "/sdlc:intent", "origin": "person"}),
        "not json",
        "[1, 2]",
        json.dumps("/sdlc:intent"),
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    payload = {"tool_name": "Bash", "tool_input": {"command": _run("new x")},
               "transcript_path": str(path)}  # fmt: skip
    got = _decide(capsys, payload)
    assert got["permissionDecision"] == "deny"


def test_the_script_runs_on_its_own(tmp_path: Path) -> None:
    """The hook as Claude Code runs it: a process reading stdin, nothing on a call it doesn't
    guard, a deny on one it does, exit 0 and no traceback either way."""

    def run(payload: dict) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(GUARD_PY)], input=json.dumps(payload), capture_output=True,
            encoding="utf-8", timeout=60,
        )  # fmt: skip

    quiet = run({"tool_name": "Bash", "tool_input": {"command": "ls"}})
    assert (quiet.returncode, quiet.stdout, quiet.stderr) == (0, "", "")
    path = _write(tmp_path / "t", "s", [cmd(0, "sdlc:status")])
    denied = run({"tool_name": "Bash", "tool_input": {"command": _run("new x")},
                  "transcript_path": str(path)})  # fmt: skip
    assert denied.returncode == 0 and denied.stderr == ""
    assert json.loads(denied.stdout)["hookSpecificOutput"]["permissionDecision"] == "deny"
