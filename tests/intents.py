"""An intent as `/sdlc:intent` leaves it, for the tests that open a change and then sync, ship or
close it: the output checks (428, `artifact_gaps()`) refuse a scaffold or a hand-thin intent, so a
test about something else starts from a written one."""

from __future__ import annotations

import re
from pathlib import Path

PROMPT_RE = re.compile(r"<[^<>]+>")
SECTIONS = ("Problem", "Outcome")


def written(text: str, origin: str = "self") -> str:
    """`text` with an `origin:` line when it has none, each `<…>` template prompt in its body
    replaced by prose, and a `## Problem`, a `## Outcome` and (Tier 1) an `## Approach` section
    with prose in each, added when missing. Frontmatter is edited by line, never through YAML."""
    head, body = "", text
    if text.startswith("---\n") and (end := text.find("\n---", 4)) != -1:
        head, body = text[: end + 1], text[end + 1 :]
        if not re.search(r"^origin:", head, re.M):
            head += f"origin: {origin}\n"
    body = PROMPT_RE.sub("Written.", body)
    tier = re.search(r"^tier:\s*(\S+)", head, re.M)
    wanted = [*SECTIONS, *(["Approach"] if tier and tier.group(1) == "1" else [])]
    for name in wanted:
        heading = f"## {name}"
        lines = body.splitlines()
        if heading not in (ln.rstrip() for ln in lines):
            body = body.rstrip("\n") + f"\n\n{heading}\n\nWritten.\n"
            continue
        at = next(i for i, ln in enumerate(lines) if ln.rstrip() == heading)
        rest = lines[at + 1 :]
        end = next((i for i, ln in enumerate(rest) if ln.startswith("## ")), len(rest))
        if not any(ln.strip() for ln in rest[:end]):
            lines[at + 1 : at + 1] = ["", "Written."]
            body = "\n".join(lines) + ("\n" if body.endswith("\n") else "")
    return head + body


def write(path: Path, origin: str = "self") -> Path:
    """Rewrite the intent at `path` as `written()` gives it; `path` back."""
    path.write_text(written(path.read_text(encoding="utf-8"), origin), "utf-8", newline="\n")
    return path
