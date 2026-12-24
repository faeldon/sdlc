"""553 R6: one register edit recorded in both forms `inbox-commit` takes, so a refusal is checked
in each. A test writes the register as it should become and asks for a form: `hand` records the
edit as it stands, and `from` puts the register back and gives the same edit as a file."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

INBOX = ".sdlc/work/inbox.md"
both_forms = pytest.mark.parametrize("form", ["hand", "from"])


def _git(root: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=True)
    return done.stdout.decode("utf-8")


def _chunks(sdlc, text: str) -> dict[str, str]:
    lines = text.splitlines(keepends=True)
    return {i: "".join(lines[start:end]) for i, start, end in sdlc._entry_spans(lines)}


def edit_text(sdlc, before: str, after: str, reasons: tuple[str, ...]) -> str:
    """The edit file that makes `after` of `before`, retiring for `reasons` (`<id>=<word>`)."""
    old, new = _chunks(sdlc, before), _chunks(sdlc, after)
    words = dict(r.split("=", 1) for r in reasons)
    gone = [*(i for i in old if i not in new), *(i for i in words if i not in old)]
    moved = [i for i in new if new[i].rstrip("\n") != old.get(i, "").rstrip("\n")]
    head = [f"Retire {i}: {words.get(i, '')}".rstrip() for i in gone]
    head += [f"Update {i}" for i in moved if i in old]
    return "\n".join(head) + "\n\n" + "\n".join(new[i].rstrip("\n") + "\n" for i in moved)


def record(sdlc, form: str, root: Path, capsys, *reasons: str, **more) -> tuple[int, dict]:
    """The register as its working copy has it, recorded in `form`: the exit code and the report."""
    if form == "from":
        path = root / INBOX
        before, after = _git(root, "show", f"HEAD:{INBOX}"), path.read_text(encoding="utf-8")
        _git(root, "checkout", "-q", "HEAD", "--", INBOX)
        more["source"] = root / ".sdlc" / "reports" / "register" / "edit.md"
        more["source"].parent.mkdir(parents=True, exist_ok=True)
        text = edit_text(sdlc, before, after, reasons)
        more["source"].write_text(text, encoding="utf-8", newline="\n")
    else:
        more["reasons"] = list(reasons)
    capsys.readouterr()
    code = sdlc.cmd_inbox_commit(root, **more)
    return code, json.loads(capsys.readouterr().out)


def said(form: str, refusal: str) -> str:
    """`refusal`, worded as `form` says it: a file's reason is on its `Retire` line."""
    if form == "hand" or not refusal.startswith("--reason "):
        return refusal
    ident, word = refusal.removeprefix("--reason ").split(":", 1)[0].split("=")
    return refusal.replace(f"--reason {ident}={word}", f"Retire {ident}: {word}", 1)
