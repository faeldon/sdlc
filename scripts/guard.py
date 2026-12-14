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
  permission mode. The person's own `!` command is never a tool call, so it never reaches here.
- **`ask`** when the transcript can't be read: the guard can't tell, so the person says.

The active skill is the newest entry the person typed that is a slash command (`active_skill()`):
a typed `<command-name>/sdlc:<skill>` (after the `<command-message>` Claude Code records first),
or ` /sdlc:<skill>` sent as text. Plain replies after it
(an interview, an answer) leave it active; a harness entry, a meta skill body, a tool result and
an assistant's Skill call never start one; any other slash command typed ends it. The transcript is
read through `metrics.py`'s own readers, loaded by path; this script writes nothing, runs no
subprocess, never imports `sdlc.py` (whose dependencies aren't in its environment) and never
returns `allow`, which would skip a host's own rules. It exits 0 on every path.

It guards against a helpful model, not an adversarial one: a command built to dodge the match (an
alias, an `eval` of a built string) or a rewritten transcript gets past it.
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
    """Every `sdlc.py` subcommand a command runs, in order, across a chain."""
    return STEP_RE.findall(command)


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
    steps = [s for s in dict.fromkeys(subcommands(command)) if s not in READ_ONLY]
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
        "never run a skill's steps by hand.",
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
