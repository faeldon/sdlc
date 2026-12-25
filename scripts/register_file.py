"""register_file — the register kept as a file, `.sdlc/work/inbox.md`: the one code in `scripts/`
that reads or writes that file, and the default backend. The factory's scripts read the file
themselves (`register_text()`), and a train's `drop_entries()` edits a checkout's copy.

Every caller reaches it through `sdlc.register_of()`, which chooses the backend: the readers
(`inbox_entries()` and what lists entries), `entries`, `inbox-commit`, `retro-commit` and close,
which the factory's landing goes through. The other backend, `register_github.py` (558), is a
sibling of this file with the same four calls:

- `read(root, at=None)`: the entries as written, in the shape `sdlc.parse_entries()` reads, as they
  are now or at a commit; None when there is no register there. It raises `OSError` or
  `UnicodeDecodeError` for one it can't read.
- `plan(home, edits, at=None, landing=False)`: what `edits` (`sdlc.register_edits()`) make of the
  register `read()` gives, writing nothing. A caller reads only the ids it `file`s, `update`s and
  `retire`s, those `gone` and `skipped` and in a `clash`, its `refusals`, and the entries `before`
  and `after` as `parse_entries()` gives them; the rest is this module's own. An edit that doesn't
  fit is refused. With `landing`, as close asks, a rerun is read as one: an entry already gone is
  `gone`, one filed already word for word is `skipped`, and one filed with other text is a `clash`.
- `write(home, plan)`: make the plan the current register: `(undo, None)`, `undo` putting back what
  was there, or `(None, why)` when it changed since the plan read it.
- `files(plan)`: what the caller's commit must hold, text by path.

What is true of any backend stays with its callers: the lock, what an entry must hold
(`entry_problems()`), the reasons, what an open change claims, and the commit. An edit touches its
own entry's lines and leaves every other byte, a line's ending included.

`sdlc.py` loads this file by path and binds `sdlc` here to a live view of its own names right
after, as it does `closing.py`, so a test's stand-in reaches it; `tests/test_modules.py` holds the
line between the two. This repo lists the file in `[review] sensitive`: close files through it.
"""

from __future__ import annotations

import subprocess
from collections.abc import Callable
from pathlib import Path

# Bound by `sdlc.py` right after it loads this file.
sdlc = None


def read(root: Path, at: str | None = None) -> str | None:
    """The register's text in checkout `root`, or at the commit `at`, no line ending translated;
    None when there is none."""
    if at is None:
        path = sdlc.register_path(sdlc.work_dir(root))
        return path.read_bytes().decode("utf-8") if path.is_file() else None
    shown = subprocess.run(
        ["git", "-C", str(root), "show", f"{at}:{_rel(root)}"],
        capture_output=True, env=sdlc.git_env(),
    )  # fmt: skip
    return shown.stdout.decode("utf-8") if shown.returncode == 0 else None


def files(plan: dict) -> dict[str, str]:
    """The register's path and its text as planned; {} when there was none and still isn't."""
    absent = plan["was"] is None and not plan["text"]
    return {} if absent else {plan["path"]: plan["text"]}


def write(home: Path, plan: dict) -> tuple[Callable[[], None] | None, str | None]:
    """Write the planned text to the working copy, unless it changed since `plan()` read it."""
    path, was, text = sdlc.register_path(sdlc.work_dir(home)), plan["was"], plan["text"]
    if read(home) != was:
        return None, "it changed while it was being read"
    if text == (was or ""):
        return (lambda: None), None

    def undo() -> None:
        if was is None:
            path.unlink(missing_ok=True)
        else:
            path.write_text(was, encoding="utf-8", newline="\n")

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return undo, None


def plan(home: Path, edits: dict, at: str | None = None, landing: bool = False) -> dict:
    """What `edits` make of the register, now or at the commit `at`, as this module's docstring
    says. Retirements go first, then changes in place, then new entries at the end, in the order
    given; the first entry of all starts the file from its template, but in a landing."""
    return plan_text(home, read(home, at), edits, landing)


def plan_text(
    home: Path,
    was: str | None,
    edits: dict,
    landing: bool = False,
    resumed: frozenset = frozenset(),
) -> dict:
    """`plan()` on the register text `was`, None for none: the text algorithm itself, which the
    issues backend (`register_github.py`) runs on the text it renders. `resumed` names the ids a
    stopped run already sent this same edit for, each read as a landing reads a rerun: filed word
    for word is `skipped`, updated already or retired already is done, never refused."""
    text = was or ""
    if was is None and edits["file"] and not landing:
        text = sdlc.template_path(home, sdlc.INBOX)[0].read_text(encoding="utf-8")
    out: dict = {"file": [], "update": [], "retire": [], "gone": [], "skipped": [], "clash": [],
                 "refusals": [], "before": sdlc.parse_entries(text),
                 "path": _rel(home), "was": was}  # fmt: skip
    eol = "\r\n" if "\r\n" in text else "\n"
    lines = text.splitlines(keepends=True)
    for i in edits["retire"]:
        if span := _spans(lines).get(i):
            lines = _remove(lines, *span)
            out["retire"].append(i)
        elif i in resumed:
            out["retire"].append(i)
        else:
            out["gone"].append(i)
    for i in edits["update"]:
        if span := _spans(lines).get(i):
            made = _replace(lines, *span, edits["chunks"][i].replace("\n", eol))
            _changed(out, i, lines != made or i in resumed, f"{i}: the update changes nothing: "
                     "take out its `Update` line and its entry")  # fmt: skip
            lines = made
        else:
            out["gone"].append(i)
    for i, key, value in edits["set"]:
        if span := _spans(lines).get(i):
            made = _set(lines, *span, key, value, eol)
            _changed(out, i, lines != made or i in resumed, f"{i}: `Set` changes nothing: its "
                     f"{key}: is so already, so take the line out")  # fmt: skip
            lines = made
        else:
            out["gone"].append(i)
    left = _spans(lines)
    for i in edits["file"]:
        chunk = edits["chunks"].get(i, "")
        if i not in left:
            lines = _append(lines, chunk.replace("\n", eol), eol)
            out["file"].append(i)
        elif (landing or i in resumed) and _plain("".join(lines[slice(*left[i])])) == chunk:
            out["skipped"].append(i)
        else:
            out["clash"].append(i)
    out["text"] = "".join(lines)
    out["after"] = sdlc.parse_entries(out["text"])
    out["refusals"] += _refusals(out, edits, landing)
    return out


def _refusals(out: dict, edits: dict, landing: bool) -> list[str]:
    """Why a plan can't stand: an id taken or missing, and, but in a landing, an entry that
    wouldn't read back as its edit gives it, under a fence the register left open, say."""
    if landing:
        return [
            f"{sdlc.ENTRIES} holds {i}, which the register holds with other text: give the held "
            "entry a new id from `next-entry`"
            for i in out["clash"]
        ]
    found = [
        f"{i} isn't in the register: `entries` prints those that are"
        for i in dict.fromkeys(out["gone"])
    ]
    found += [f"{i} is already in the register: take a new id from `next-entry`"
              for i in out["clash"]]  # fmt: skip
    if found or out["refusals"]:
        return found
    now = {e["id"]: sdlc._as_written(e) for e in out["after"]}
    lost = [i for i in out["retire"] if i in now]
    for i in (*edits["file"], *edits["update"]):
        given = sdlc.parse_entries(edits["chunks"][i])
        if not given or now.get(i) != sdlc._as_written(given[0]):
            lost.append(i)
    lost += [i for i, key, value in edits["set"]
             if i not in now or now[i]["fields"].get(key, "") != value]  # fmt: skip
    return [
        f"{i} wouldn't read back as given: the register uses its id twice, or leaves a fence "
        "open above it: mend that in the register first"
        for i in dict.fromkeys(lost)
    ]


def _changed(out: dict, ident: str, moved: bool, why: str) -> None:
    """Record that an edit changed entry `ident`, or refuse one that changed nothing."""
    if not moved:
        out["refusals"].append(why)
    elif ident not in out["update"]:
        out["update"].append(ident)


def _rel(root: Path) -> str:
    """The register's path in the repo, as git names it."""
    return f"{sdlc.work_rel(root)}/{sdlc.INBOX}"


def _spans(lines: list[str]) -> dict[str, tuple[int, int]]:
    """Each entry's lines by its id, the last of an id used twice."""
    return {i: (start, end) for i, start, end in sdlc._entry_spans(lines)}


def _plain(text: str) -> str:
    """An entry's text as an edit gives it: `\\n` line endings, and no blank line after it."""
    return text.replace("\r\n", "\n").rstrip("\n") + "\n"


def _append(lines: list[str], chunk: str, eol: str) -> list[str]:
    """`lines` with an entry after the last one, one blank line between."""
    text = "".join(lines).rstrip("\r\n")
    return f"{text}{eol * 2 if text else ''}{chunk}".splitlines(keepends=True)


def _replace(lines: list[str], start: int, end: int, chunk: str) -> list[str]:
    """`lines` with an entry's text replaced where it stands, the gap after it as it was."""
    old = "".join(lines[start:end])
    gap = old[len(old.rstrip("\r\n")) :]
    return lines[:start] + (chunk.rstrip("\r\n") + gap).splitlines(keepends=True) + lines[end:]


def _remove(lines: list[str], start: int, end: int) -> list[str]:
    """`lines` without an entry: no blank line left trailing the one before it when it was last."""
    before, after = lines[:start], lines[end:]
    while not after and before and not before[-1].strip():
        before.pop()
    return before + after


def _set(lines: list[str], start: int, end: int, key: str, value: str, eol: str) -> list[str]:
    """`lines` with an entry's `key:` line replaced where it is, or added after its last key line,
    or after its prose when it has none; with no `value`, without one. A key line is one
    `parse_entries()` reads: outside a fence, and before a `#` line, which ends an entry."""
    keys: list[tuple[int, str]] = []
    last, fenced = start, False
    for n in range(start + 1, end):
        if sdlc.FENCE_RE.match(lines[n]):
            fenced = not fenced
        elif not fenced and lines[n].startswith("#"):
            break
        elif not fenced and (m := sdlc.BODY_RE.match(lines[n].strip())):
            keys.append((n, m.group(1)))
        if lines[n].strip():
            last = n
    mine = [n for n, k in keys if k == key]
    if not value:
        return [line for n, line in enumerate(lines) if n not in mine]
    at = mine[0] if mine else (keys[-1][0] if keys else last) + 1
    head, rest = lines[:at], lines[at + 1 :] if mine else lines[at:]
    head[-1] = head[-1].rstrip("\r\n") + eol
    return [*head, f"{key}: {value}{eol}", *rest]
