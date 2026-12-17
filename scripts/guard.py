#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""The user-only guard: the plugin's `PreToolUse` hook (`hooks/hooks.json`), run before every
Bash or PowerShell call in a session where `sdlc` is enabled.

Every skill is user-only (`disable-model-invocation: true`), yet a model can read a skill's
`SKILL.md` and run its `sdlc.py` writes itself, skipping the skill's later steps and its WAIT. So
a step a skill grants (a `Bash(...)` rule in its `allowed-tools`, less `READ_ONLY`: `guarded()`)
runs only while the newest skill the person started grants it:

- **Nothing printed** for a call it doesn't guard (another tool, no `sdlc.py`, only read-only or
  ungranted subcommands), before the transcript or `metrics.py` is opened, and for a guarded step
  the active skill grants: the skill's own rules decide, as before, with no second prompt.
- **`deny`** for a guarded step the active skill doesn't grant, naming the skills that do, in any
  permission mode, and telling a call that only mentions the step to reword it so the step's name
  isn't in command position. The person's own `!` command is never a tool call, so it never
  reaches here.
- **`ask`** when the transcript can't be read: the guard can't tell, so the person says.

The active skill is the newest entry the person typed that is a slash command (`active_skill()`):
a typed `<command-name>/sdlc:<skill>` (after the `<command-message>` Claude Code records first),
or ` /sdlc:<skill>` sent as text. Plain replies after it
(an interview, an answer) leave it active; a harness entry, a meta skill body, a tool result and
an assistant's Skill call never start one; any other slash command typed ends it. The transcript is
read through `metrics.py`'s own readers, loaded by path; this script writes nothing, runs no
subprocess, never imports `sdlc.py` (whose dependencies aren't in its environment) and never
returns `allow`, which would skip a host's own rules. It exits 0 on every path.

A step is matched where the call would run it (`run_steps()`): a Bash command is scanned as a
POSIX shell reads it, and an `sdlc.py <step>` pair counts only inside one simple command, there or
in what the command runs: a chain, a subshell, `$(…)`, backticks, a heredoc or string fed to a
shell (`bash <<EOF`, `sh -c "…"`, a literal `eval "…"`). Text the call only writes is not a run: a
quoted heredoc, a quoted argument (`-m "…"`, `grep '…'`), a comment. A quoted heredoc fed to a
shell whose body won't parse whole (an apostrophe in prose) is read line by line, as the shell
reads its script, an unterminated tail matched on its text (`_shell_heredoc()`). Any
other line the scanner can't parse refuses the plain run form in a command position (`RUN_RE`).
A PowerShell call is matched on its text (`subcommands()`), a mention included.

It guards against a helpful model, not an adversarial one: a command built to dodge the match (an
alias, an `eval` or `sh -c` of a built string, a shell outside `SHELLS`) or a rewritten transcript
gets past it.
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parent / "skills"
# `sdlc.py`'s `READ_ONLY`, copied since that script can't be loaded here; pinned by
# `tests/test_guard.py::test_guard_read_only_is_sdlcs`.
READ_ONLY = (
    "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
    "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",
)  # fmt: skip
SHELL_TOOLS = ("Bash", "PowerShell")
# A run of `sdlc.py <subcommand>`, wherever the plugin is installed: a quoted path ends in a quote.
STEP_RE = re.compile(r"sdlc\.py['\"]?\s+([a-z][a-z-]*)")
RULE_RE = re.compile(r"""^\s*-\s*['"]?Bash\((.*)\)['"]?\s*$""")
# A slash command the person sent as text, which the session then starts itself: a plugin's
# `/<plugin>:<skill>` alone, so a reply opening with a path (`/tmp is ...`) is a reply.
TEXT_COMMAND_RE = re.compile(r"^\s*/([A-Za-z0-9_-]+:[A-Za-z0-9_-]+)(?:\s|$)")
# What Claude Code records before a typed command's `<command-name>`; only at the text's start.
MESSAGE_RE = re.compile(r"^\s*<command-message>[^<]*</command-message>\s*")


def subcommands(command: str) -> list[str]:
    """Every `sdlc.py` subcommand a command's text names, in order, across a chain: the cheap
    first filter, a skill rule's reading and a PowerShell call's whole judgment."""
    return STEP_RE.findall(command)


# The programs that run a string or their stdin as commands: a `-c` string, a heredoc or a
# here-string fed to one is scanned as commands. Any other program's arguments and stdin are data.
SHELLS = ("sh", "bash", "zsh", "dash", "ksh", "mksh", "fish")
POWERSHELLS = ("pwsh", "powershell")
# Words before the program that run it: each skipped with its options (and the options' values
# `OPTION_ARGS` names), `env`'s assignments and `timeout`'s duration.
WRAPPERS = ("env", "command", "exec", "nohup", "time", "nice", "sudo", "timeout", "builtin")
OPTION_ARGS = {"sudo": "ugCDhpRrTtU", "nice": "n", "env": "uSC", "timeout": "sk"}
RESERVED = ("{", "}", "!", "if", "then", "else", "elif", "do", "while", "until")
# How many nested texts the scanner follows; past it the innermost text is matched as text.
DEPTH = 8
# How many lines of a quoted shell heredoc's body are gathered into one chunk before the rest is
# matched as text (`_shell_heredoc()`), so a long body with an unmatched quote stays cheap.
CHUNK_LINES = 200
STEP_NAME_RE = re.compile(r"[a-z][a-z-]*")
SCRIPT_RE = re.compile(r"sdlc\.py\Z")
# The cheap first filter for a Bash call: `STEP_RE`, with a backslash-newline or a quote before
# the step too, so every pair the scanner can find is one this names.
NAMED_RE = re.compile(r"""sdlc\.py['"]?(?:\s|\\\n)+['"]?([a-z][a-z-]*)""")
ASSIGN_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*=")
# The plain run form in a command position, for a line the scanner can't parse.
RUN_RE = re.compile(
    r"""(?:^|[;&|(`]|\$\()[ \t]*(?:[A-Za-z_][A-Za-z0-9_]*=\S*[ \t]+)*"""
    r"""(?:uv[ \t]+run\b[^;&|\n]*?--script[ \t]+|(?:\S*/)?(?:python[0-9.]*|py)(?:\.exe)?[ \t]+)?"""
    r"""\S*sdlc\.py['"]?[ \t]+([a-z][a-z-]*)""",
    re.M,
)
SEPARATORS = "\n;&|()"


class _Unparsed(Exception):
    """An unterminated quote, `$(` or backtick: the line is read by `RUN_RE` instead."""


class _ShellReadsPipe(Exception):
    """A shell running what a pipe feeds it (`echo … | bash`): the text it reads is another
    command's output, so the call is matched on its text, as before the scanner."""


class _Command:
    """One simple command: its words, and the heredoc and here-string bodies fed to it, each with
    whether bash expands it (an unquoted heredoc's) and whether it is a heredoc."""

    def __init__(self) -> None:
        self.words: list[str] = []
        self.bodies: list[tuple[str, bool, bool]] = []
        self.piped = False  # a `|` or `|&` feeds its stdin


def run_steps(command: str) -> list[str]:
    """Every `sdlc.py` step a POSIX command would run, in order: a step is run where, in one simple
    command, a word ending in `sdlc.py` is followed by a step's name. Text the command only writes
    (a quoted heredoc, a quoted argument, a comment) is no run. A line that won't parse falls back
    to `RUN_RE`; any other failure to `subcommands()`, so a fault refuses, never lets through."""
    found: list[str] = []
    try:
        _scan(command, 0, 0, found)
    except _Unparsed:
        return RUN_RE.findall(command)
    except _ShellReadsPipe:
        return subcommands(command)
    except Exception:
        return subcommands(command)
    return found


def _scan(text: str, i: int, depth: int, found: list[str], stop: bool = False) -> int:
    """Scan `text` from `i` as commands, adding each step run to `found`. With `stop`, the scan is
    a `$(`'s and ends past its `)`, which it returns; else it runs to the end. Past `DEPTH` the
    span is matched as text, and what it nests is scanned only to find its end."""
    start, sink = i, found if depth <= DEPTH else []
    n = len(text)
    commands: list[_Command] = []
    cur = _Command()
    word: list[str] | None = None
    quoted = False
    redirect = ""  # what the next word is: "" a word, "drop", "here", "here-", "string"
    pending: list[tuple[str, bool, bool, _Command]] = []  # delimiter, strip tabs, quoted, command
    parens = 0

    def end_word() -> None:
        nonlocal word, quoted, redirect
        if word is None:
            return
        value = "".join(word)
        if redirect in ("here", "here-"):
            pending.append((value, redirect == "here-", quoted, cur))
        elif redirect == "string":
            cur.bodies.append((value, False, False))
        elif redirect != "drop":
            cur.words.append(value)
        word, quoted, redirect = None, False, ""

    def end_command() -> None:
        nonlocal cur
        end_word()
        if cur.words or cur.bodies:
            commands.append(cur)
        cur = _Command()

    while i < n:
        c = text[i]
        if c == "\\":
            if text.startswith("\n", i + 1):
                i += 2
                continue
            word = [] if word is None else word
            quoted = True
            word.append(text[i + 1 : i + 2] or "\\")
            i += 2
        elif c == "'":
            close = text.find("'", i + 1)
            if close < 0:
                raise _Unparsed
            word = [] if word is None else word
            word.append(text[i + 1 : close])
            quoted, i = True, close + 1
        elif c == "$" and text.startswith("'", i + 1):
            j, part = i + 2, []
            while j < n and text[j] != "'":
                part.append(text[j : j + 2] if text[j] == "\\" else text[j])
                j += 2 if text[j] == "\\" else 1
            if j >= n:
                raise _Unparsed
            word = [] if word is None else word
            word.append("".join(part))
            quoted, i = True, j + 1
        elif c == '"':
            word = [] if word is None else word
            quoted = True
            i = _double(text, i + 1, depth, sink, word)
        elif c == "$" and text.startswith("(", i + 1):
            word = [] if word is None else word
            j = _scan(text, i + 2, depth + 1, sink, stop=True)
            word.append(text[i:j])
            i = j
        elif c == "`":
            word = [] if word is None else word
            j = _backtick(text, i + 1, depth, sink)
            word.append(text[i:j])
            i = j
        elif c == "$" and text.startswith("{", i + 1):
            close = text.find("}", i + 2)
            close = n - 1 if close < 0 else close
            word = [] if word is None else word
            word.append(text[i : close + 1])
            i = close + 1
        elif c == "#" and word is None:
            eol = text.find("\n", i)
            i = n if eol < 0 else eol
        elif c in " \t":
            end_word()
            i += 1
        elif c in "<>" and text.startswith("(", i + 1):
            word = [] if word is None else word
            j = _scan(text, i + 2, depth + 1, sink, stop=True)
            word.append(text[i:j])
            i = j
        elif c in "<>" or (c == "&" and text.startswith(">", i + 1)):
            if word is not None and "".join(word).isdigit() and not quoted:
                word, quoted = None, False  # an fd: `2>`
            end_word()
            if text.startswith("<<<", i):
                redirect, i = "string", i + 3
            elif text.startswith("<<-", i):
                redirect, i = "here-", i + 3
            elif text.startswith("<<", i):
                redirect, i = "here", i + 2
            else:
                op = re.match(r"&>>?|>>|>\||>&|<&|<>|[<>]", text[i:])[0]
                redirect, i = "drop", i + len(op)
        elif c in SEPARATORS:
            end_command()
            redirect = ""
            if c == "(":
                parens += 1
            elif c == ")":
                if parens:
                    parens -= 1
                elif stop:
                    return _finish(text, start, i + 1, depth, found, commands)
            elif c == "|":  # `cur` is now the next command: a pipe feeds it, `||` doesn't
                pair = text[i + 1 : i + 2]
                cur.piped = pair != "|"
                if pair in ("|", "&"):
                    i += 1
            i += 1
            if c == "\n" and pending:
                i = _bodies(text, i, pending)
        else:
            word = [] if word is None else word
            word.append(c)
            i += 1
    if stop:
        raise _Unparsed
    end_command()
    _bodies(text, n, pending)
    return _finish(text, start, n, depth, found, commands)


def _finish(text, start, end, depth, found, commands) -> int:
    """Judge a scan's commands, or past `DEPTH` match its span as text; return `end`."""
    if depth > DEPTH:
        found.extend(subcommands(text[start:end]))
    else:
        for command in commands:
            _judge(command, depth, found)
    return end


def _bodies(text: str, i: int, pending: list) -> int:
    """Read each pending heredoc's body from `i`, the line after its `<<`: to the line that is its
    delimiter, or to the end, as bash reads it. Return where the scan goes on."""
    n = len(text)
    for delimiter, tabs, quoted, command in pending:
        lines = []
        while i < n:
            eol = text.find("\n", i)
            eol = n if eol < 0 else eol
            line = text[i:eol]
            i = eol + 1
            if (line.lstrip("\t") if tabs else line) == delimiter:
                break
            lines.append(line)
        command.bodies.append(("\n".join(lines), not quoted, True))
    pending.clear()
    return min(i, n)


def _double(text: str, i: int, depth: int, found: list[str], word: list[str]) -> int:
    """A double-quoted string from `i`, past its `"`: its text added to `word`, its `$(…)` and
    backticks scanned as commands. Return the index past the closing quote."""
    n = len(text)
    while i < n:
        c = text[i]
        if c == '"':
            return i + 1
        if c == "\\" and i + 1 < n:
            nxt = text[i + 1]
            word.append(nxt if nxt in '$`"\\' else "" if nxt == "\n" else c + nxt)
            i += 2
        elif c == "$" and text.startswith("(", i + 1):
            j = _scan(text, i + 2, depth + 1, found, stop=True)
            word.append(text[i:j])
            i = j
        elif c == "`":
            j = _backtick(text, i + 1, depth, found)
            word.append(text[i:j])
            i = j
        else:
            word.append(c)
            i += 1
    raise _Unparsed


def _backtick(text: str, i: int, depth: int, found: list[str]) -> int:
    """A backtick substitution from `i`, past its opening backtick, scanned as commands. Return the
    index past its closing one."""
    j, inner = i, []
    while j < len(text) and text[j] != "`":
        if text[j] == "\\" and j + 1 < len(text):
            inner.append(text[j + 1] if text[j + 1] in "`$\\" else text[j : j + 2])
            j += 2
        else:
            inner.append(text[j])
            j += 1
    if j >= len(text):
        raise _Unparsed
    _scan("".join(inner), 0, depth + 1, found)
    return j + 1


def _expansions(body: str, depth: int, found: list[str]) -> None:
    """An unquoted heredoc's body fed to a program that isn't a shell: only its `$(…)` and
    backticks run, so only they are scanned as commands."""
    i, n = 0, len(body)
    while i < n:
        if body[i] == "\\":
            i += 2
        elif body.startswith("$(", i):
            i = _scan(body, i + 2, depth + 1, found, stop=True)
        elif body[i] == "`":
            i = _backtick(body, i + 1, depth, found)
        else:
            i += 1


def _program(words: list[str]) -> int:
    """The index of the command's program: past assignments, reserved words and `WRAPPERS`."""
    k = 0
    while k < len(words):
        word = words[k]
        name = _name(word)
        if ASSIGN_RE.match(word) or word in RESERVED:
            k += 1
        elif name in WRAPPERS:
            k += 1
            takes = OPTION_ARGS.get(name, "")
            while k < len(words) and (
                (words[k].startswith("-") and words[k] != "-")
                or (name == "env" and ASSIGN_RE.match(words[k]))
            ):
                option = words[k]
                k += 1
                if len(option) == 2 and option[1] in takes:
                    k += 1
            if name == "timeout" and k < len(words):
                k += 1
        else:
            return k
    return k


def _name(word: str) -> str:
    base = word.replace("\\", "/").rsplit("/", 1)[-1]
    return base[:-4] if base.lower().endswith(".exe") else base


def _dash_c(words: list[str]) -> str | None:
    """The string a shell's `-c` (or an option cluster holding `c`, `-lc`) runs, or None."""
    for k, word in enumerate(words):
        if re.fullmatch(r"-[A-Za-z]*c[A-Za-z]*", word):
            rest = [w for w in words[k + 1 :] if not w.startswith("-")]
            return rest[0] if rest else None
    return None


def _shell_heredoc(body: str, depth: int, found: list[str]) -> None:
    """A quoted heredoc's body fed to a shell (425): scanned whole, as any text a shell runs. One
    that won't parse whole (an apostrophe in prose) is read as the shell reads its script: lines
    gathered until what is gathered parses (a quote, a `$(` or a backslash-newline spanning
    lines, a comment ending in a backslash ending at its line, all `_scan()`'s reading), each
    such chunk scanned as commands, and an unterminated tail, or one past `CHUNK_LINES`, matched
    on its text (`NAMED_RE`, a backslash-newline included). So a run in it is found whatever
    wraps it (`sudo`, `env`, a path), and the rest of the call is still scanned. `RUN_RE`'s
    matches in the body are added too, so the fallback never loses a run the whole call's
    `RUN_RE` reading found."""
    got: list[str] = []
    try:
        _scan(body, 0, depth + 1, got)
    except _Unparsed:
        got = []
        lines = body.split("\n")
        chunk: list[str] = []
        for k, line in enumerate(lines):
            chunk.append(line)
            if len(chunk) > CHUNK_LINES:
                got.extend(NAMED_RE.findall("\n".join([*chunk, *lines[k + 1 :]])))
                chunk = []
                break
            if _continued(line) and k + 1 < len(lines):
                continue
            steps: list[str] = []
            try:
                _scan("\n".join(chunk), 0, depth + 1, steps)
            except _Unparsed:
                continue
            got.extend(steps)
            chunk = []
        if chunk:
            got.extend(NAMED_RE.findall("\n".join(chunk)))
        got.extend(RUN_RE.findall(body))
    found.extend(got)


def _continued(line: str) -> bool:
    """Whether `line` ends in a backslash that escapes its newline: an odd run of them. One that
    ends a comment doesn't, which `_scan()` reads once the next line is gathered."""
    return (len(line) - len(line.rstrip("\\"))) % 2 == 1


def _judge(command: _Command, depth: int, found: list[str]) -> None:
    """Add the steps one simple command runs: its own `sdlc.py <step>` pair, and what it hands a
    shell, `eval` or PowerShell to run."""
    words = command.words
    for a, b in zip(words, words[1:], strict=False):
        if SCRIPT_RE.search(a) and STEP_NAME_RE.fullmatch(b):
            found.append(b)
    k = _program(words)
    name = _name(words[k]) if k < len(words) else ""
    rest = words[k + 1 :]
    if name in SHELLS:
        string = _dash_c(rest)
        reads = not any(not w.startswith("-") for w in rest)  # no script, so its stdin
        if command.piped and string is None and reads and not command.bodies:
            raise _ShellReadsPipe
        if string is not None:
            _scan(string, 0, depth + 1, found)
        for body, expands, heredoc in command.bodies:
            if heredoc and not expands:
                _shell_heredoc(body, depth, found)
            else:
                _scan(body, 0, depth + 1, found)
    elif name == "eval":
        _scan(" ".join(rest), 0, depth + 1, found)
    elif name in POWERSHELLS:
        found.extend(subcommands(" ".join([*rest, *(b for b, *_ in command.bodies)])))
    else:
        for body, expands, _ in command.bodies:
            if expands:
                _expansions(body, depth, found)


def guarded(skills: Path = SKILLS) -> dict[str, frozenset[str]]:
    """Each `sdlc.py` subcommand a skill's rules grant that isn't `READ_ONLY`, and the skills
    that grant it, read from each `SKILL.md`'s frontmatter as text."""
    found: dict[str, set[str]] = {}
    for path in sorted(skills.glob("*/SKILL.md")):
        text = path.read_text(encoding="utf-8", errors="replace")
        head = text.split("\n---", 1)[0] if text.startswith("---") else ""
        for line in head.splitlines():
            rule = RULE_RE.match(line)
            for sub in subcommands(rule[1]) if rule else ():
                if sub not in READ_ONLY:
                    found.setdefault(sub, set()).add(path.parent.name)
    return {sub: frozenset(names) for sub, names in found.items()}


def _metrics():
    """`metrics.py`, loaded by path: its transcript readers are the ones every count uses."""
    spec = importlib.util.spec_from_file_location("sdlc_guard_metrics", HERE / "metrics.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def active_skill(entries: list[dict], metrics) -> str | None:
    """The skill the person last started, `sdlc:intent`, or None: none started, or another slash
    command typed since."""
    for entry in reversed(entries):
        if entry.get("type") != "user" or entry.get("isMeta") or metrics._harness(entry):
            continue
        message = entry.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if metrics._only_tool_results(content):
            continue
        text = MESSAGE_RE.sub("", metrics._entry_text(content), count=1)
        if metrics.COMMAND_RE.match(text):
            skill = metrics.SKILL_RE.match(text.lstrip())
            return skill[1] if skill else None
        typed = TEXT_COMMAND_RE.match(text)
        if typed:
            return typed[1]
    return None


def _out(decision: str, reason: str) -> dict:
    return {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": decision,
            "permissionDecisionReason": reason,
        }
    }


def _skills(names) -> str:
    return " or ".join(f"/sdlc:{n}" for n in sorted(names))


def decide(payload: object) -> dict | None:
    """The hook's output for one call, or None to leave it to the rules."""
    if not isinstance(payload, dict) or payload.get("tool_name") not in SHELL_TOOLS:
        return None
    tool_input = payload.get("tool_input")
    command = tool_input.get("command") if isinstance(tool_input, dict) else None
    if not isinstance(command, str):
        return None
    bash = payload["tool_name"] == "Bash"
    named = NAMED_RE.findall(command) if bash else subcommands(command)
    steps = [s for s in dict.fromkeys(named) if s not in READ_ONLY]
    if steps and bash:
        steps = [s for s in dict.fromkeys(run_steps(command)) if s not in READ_ONLY]
    if not steps:
        return None
    try:
        grants = guarded()
    except Exception:
        return _out(
            "ask",
            f"The sdlc guard couldn't tell whether {', '.join(steps)} is a skill's step: the "
            "plugin's skills couldn't be read.",
        )
    steps = [s for s in steps if s in grants]
    if not steps:
        return None
    named = ", ".join(f"`sdlc.py {s}`" for s in steps)
    path = payload.get("transcript_path")
    try:
        metrics = _metrics()
        entries = metrics._lines(Path(path)) if isinstance(path, str) and path else None
        if entries is None:
            raise OSError("no transcript")
        skill = active_skill(entries, metrics)
    except Exception:
        return _out(
            "ask",
            f"The sdlc guard couldn't tell whether the person started the skill that runs "
            f"{named}: the session's transcript couldn't be read. Only the person starts "
            f"{_skills(set().union(*(grants[s] for s in steps)))}.",
        )
    own = skill.split(":", 1)[1] if skill and skill.startswith("sdlc:") else None
    refused = [s for s in steps if own not in grants[s]]
    if not refused:
        return None
    parts = "; ".join(f"`sdlc.py {s}` is a step of {_skills(grants[s])}" for s in refused)
    starts = _skills(set().union(*(grants[s] for s in refused)))
    return _out(
        "deny",
        f"{parts}, a skill only the person starts. Ask the person to start {starts} themselves; "
        "never run a skill's steps by hand. If the call only mentions the step (a message, a "
        "search pattern) rather than running it, reword it so the step's name isn't in command "
        "position.",
    )


def main(raw: bytes | None = None) -> int:
    """Read the hook's JSON from stdin, print a decision or nothing, exit 0 always."""
    try:
        data = sys.stdin.buffer.read() if raw is None else raw
        payload = json.loads(data.decode("utf-8", errors="replace"))
    except (ValueError, OSError):
        return 0
    try:
        found = decide(payload)
    except Exception:
        return 0
    if found is not None:
        sys.stdout.write(json.dumps(found) + "\n")
        sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
