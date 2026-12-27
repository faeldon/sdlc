"""The factory's evidence record (292, 642): what each agent session that builds or runs the change
ran, written by the script from its own stream, and the one judgement made on it, said once.

The record is written for the reviewers and the person (642). A builder report, a resolver report
and a behaviour check (the reviewers that run the change, `RUNS_THE_CHANGE`; with the two,
`EVIDENCE_ROLES`) each end with `## Evidence`: prose saying what was run and what it showed, which
the script never parses. The code and test reviewers and the approver read the record beside the
report, and a claim it contradicts is their finding, never a stop.

The record. After each run, `agent` reads every shell call (`Bash` or `PowerShell`, `SHELL_TOOLS`,
330) the session ran itself from its own `stream-json` stream (`session_calls()`, the only reader
of its `tool_use` and `tool_result` entries; a sub-agent's calls left out) into the reply's evidence
record, `build/<kind>-<n>.evidence.md` or `build/<kind>-<n>.<role>.evidence.md`
(`evidence_record()`): one `## Run <k>` section a run, appended, never rewritten, each call's
command, its real exit (`Exit: none (<why>)` when it has none: run in the background, refused, no
result), its pipe's stage exits when recorded (`Stages:`, 607, *A pipe's stage exits* below) and
its output's last `EVIDENCE_TAIL` (20) lines. A call ending in an echoed exit (`; echo "exit: $?"`)
takes the last `exit:` line it printed (305). A run's header holds its session and task; a record
written before 642 may hold a `Replaced:` line there too, which every reader of calls skips.

Redaction. Each credential shape a call holds (a private key block, a token, an `Authorization:`
or bearer value, a `NAME=value` whose name holds a secret's word) is written as `<redacted>`
(`SECRET_SHAPES`), in the command and in all of the output before the tail is cut; a record is
committed, so a secret in it would be in history for good. So is each match of a regular expression
the base branch's `.sdlc/factory.toml` lists in `[evidence] redact` (354): text a host's own
content check refuses, which the record, vouched and never edited, would otherwise carry into that
check. The writer is given the list by `factory.evidence_redact()`, its one reader; this module
reads no config itself. The reply the record sits beside is filed with each such match written the
same way (`factory._host_redacted()`, 414). Paths are written through `_own_folder()` then
`_placeholders()` (300, 498), so the checkout is `<path-to-clone>` and no line of it is one the
repo's scan refuses.

Vouching. Each version of the record is vouched for in the records ledger before it is written
(`factory._vouch()`), and a record the script didn't write is never added to. A reply whose
latest run couldn't be written is noted in `runs/unrecorded` (`UNRECORDED`), vouched the same way;
a note the ledger doesn't vouch for is a stop for every reply (298).

Refused calls. A call the harness refused before its command started, an auto mode classifier's
denial or its no-verdict for a call sent beside others, known by those words starting its `why`
(`REFUSED_BEFORE_RUN`, `_refused()`), or a call the stream itself marks as never executed (424: a
`permission_denied` event for its id, or a `non_execution_kind` on its result's
`tool_result_meta`), whose `why` `session_calls()` starts with `NOT_EXECUTED`, has no exit. So has
a call a `PreToolUse` hook refused before it started (402), its `why` the hook's own words
(`HOOK_REFUSED_RE`, `_hook_refused()`). The record keeps each as it came, and never rewrites one.

A pipe's stage exits (607). In a per-command session, `command-run` runs a Bash call whose final
pipeline (its parts after the last separator that isn't `|`) has two stages or more with a capture
after it on its own last line (`capture_joiner()`), which writes the call's key (`stage_key()`)
and each stage's exit to a scratch file of the run's own; once the run ends, `command-run` appends
exactly one line to the session's stage file, that one, or the key alone when the capture never
wrote it (611 R5). `agent` pairs each key's lines with the calls of it that reached `command-run`,
by position, the k-th run taking the k-th line when that line agrees with its exit (the last
stage's, or the rightmost non-zero one) (`staged_calls()`, R6), and the record keeps them as
`Stages: <exit> …` on the line after the call's `Exit:`, so a reader sees a red `pytest` behind a
green `tail`. A call is split at its `|`, `;`, `&&`, `||` and newlines (`command_parts()`, quotes
respected; a heredoc split around, its body kept with the command that opens it, 352; a `#`
comment ending at its newline, 356; a line holding only whitespace adding none, 414), and kept
whole where the split can't be trusted (an `UNSPLIT_*` reason), where no capture follows it; nor
does one follow a call holding a compound command (`COMPOUND_WORDS`), `trap`, `alias` or `set -v`.

The judgement (`_judged()`, the one judge, whose problems' words `evidence_problems()` gives). It
reads the record alone, never the reply's lines (642). A reply with no record the script can trust
(none there, one it didn't write, or one whose latest run couldn't be written, `runs/unrecorded`)
is one problem naming the record (280). Past that, a behaviour check's latest run (563), or any run
of a builder's or a resolver's record (642 R3), must hold a call that started and gave an exit,
whatever the exit; else it is one problem, `RAN_NOTHING`. A failing command is a reviewer's
finding, never a stop. The problems' words (`EVIDENCE_NO_RECORD`, `RAN_NOTHING`) live here once;
`factory.py`'s `mend_causes()` reads them back as each mend's cause (290).

The line with `factory.py`. This module is loaded by path and bound to a live view of `factory.py`'s
names as `factory`, reading none while it loads. It runs no process: of `factory.py` it reaches the
records ledger (`vouched()`, `_vouch()`), `_placeholders()`, `_own_folder()` and
`evidence_redact()` alone, so each stays one implementation there. The mend, its prompts and its
causes stay in `factory.py`.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import re
from pathlib import Path

# `factory.py`'s own names, bound by its loader to a live view of them: never read while loading.
factory = None


# What a builder report, a resolver report and a behaviour check end with: prose saying what was
# run and what it showed, which the script never parses (642). `factory.holds()` picks a session's
# report by it.
EVIDENCE = "## Evidence"
# An `exit: <n>` line, as an echoed exit prints it (`ECHO_EXIT_RE`): a note may follow the code
# after a space, and an `exit:` with no code is no exit (232). No prompt asks for one any more, but
# `session_calls()` still reads a session's own echoed exit by it: without it, `X; echo "exit: $?"`
# reads exit 0 whatever `X` did (305).
EXIT_RE = re.compile(r"^\s*exit:\s*(-?\d+)(?:\s.*)?$")
# The reviewers whose sessions are recorded too: the ones that run the change.
RUNS_THE_CHANGE = ("behaviour",)


# The evidence record (244 R4): what each run of an agent that owes evidence ran, read from its
# own session's stream (`session_calls()`), one file per reply under the change's `build/`, where
# no reader of rounds or reviews looks (`evidence_record()`). A `## Run <k>` section a run,
# appended, never rewritten, each version vouched for in the records ledger before it is written.
# Every line of a command and of its output is indented, so neither can open a section.
EVIDENCE_ROLES = ("builder", "resolver", *RUNS_THE_CHANGE)
# Each reply whose session's run the record couldn't be given, with why, one `<reply>: <why>` line
# from the change's folder, the latest run's outcome alone: a run written drops its reply's line
# (`_note_unrecorded()`). Its run's calls are in no record, so the reply is a stop (280). Each
# version is vouched in the records ledger, and a note it doesn't vouch for is a stop of its own
# (`unrecorded()`); `factory.py` watches it through each builder and resolver session (298 R4, R6).
UNRECORDED = Path("runs") / "unrecorded"
EVIDENCE_TAIL = 20
EVIDENCE_WIDTH = 240
EVIDENCE_INDENT = "    "
EVIDENCE_NOTE = (
    "> Written by factory.py from each agent session's own stream: every shell call (`Bash` or "
    "`PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person "
    "to check the reply's claims against. Never edited: `land` refuses a record it didn't write."
)
REPLY_RE = re.compile(r"^(build|reviews)/(round|land|patch)-(\d+)(?:\.md|/([a-z-]+)\.md)$")
RECORD_EXIT_RE = re.compile(r"^Exit: (?:(-?\d+)|none \((.*)\))$")
# A call's final pipeline's stage exits (607 R6), on the line after its `Exit:` line, written only
# for a call that has them: a record without them is as it was.
STAGES_FIELD = "Stages: "
RECORD_STAGES_RE = re.compile(r"^Stages: (-?\d+(?: -?\d+)*)$")


# What a record never holds (round 1, security C1): a credential a call printed or named, each
# shape written as `REDACTED`, in its command and in all of its output before the tail is cut, so a
# key block cut in half is still found. A record is committed and pushed: a secret in it is in the
# history for good. Conservative: any name holding a secret's word is a secret's, a suffix after
# the word included (`SECRET_KEY_BASE`, `DB_PASSWORD_PROD`), but for `tokens`, a count of them
# (`max_tokens: 4096`), never a token (280).
REDACTED = "<redacted>"
SECRET_NAME = (
    r"[A-Za-z0-9_-]*(?:token(?!s)|secret|password|passwd|passphrase|api[-_]?key|apikey|private"
    r"|credential)[A-Za-z0-9_]*"
)
SECRET_SHAPES = (
    # A PEM private key block, its end line or the output's end closing it.
    (
        re.compile(
            r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----.*?(?:-----END [A-Z0-9 ]*PRIVATE KEY-----|\Z)",
            re.S,
        ),
        REDACTED,
    ),  # fmt: skip
    (re.compile(r"-----END [A-Z0-9 ]*PRIVATE KEY-----"), REDACTED),
    # `NAME=value`, `NAME: value`, `"name": "value"`, a name holding a secret's word.
    (
        re.compile(
            rf"""(\b{SECRET_NAME}["']?\s*[=:]\s*)("[^"\n]*"|'[^'\n]*'|[^\s,;]+)""",
            re.I,
        ),
        rf"\g<1>{REDACTED}",
    ),  # fmt: skip
    (re.compile(r"(\bauthorization\s*:\s*)[^\n]+", re.I), rf"\g<1>{REDACTED}"),
    (re.compile(r"(\bbearer\s+)[A-Za-z0-9._~+/=-]+", re.I), rf"\g<1>{REDACTED}"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}"), REDACTED),
    (re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}"), REDACTED),
    (re.compile(r"\bsk-[A-Za-z0-9_-]{16,}"), REDACTED),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), REDACTED),
    (re.compile(r"\bxox[abpr]-[A-Za-z0-9-]{10,}"), REDACTED),
)


def _redacted(text: str, shapes: tuple[re.Pattern, ...] = ()) -> str:
    """`text` with each credential shape (`SECRET_SHAPES`), then each of the host's `shapes`
    (`factory.evidence_redact()`, 354), written as `REDACTED`."""
    for shape, mark in SECRET_SHAPES:
        text = shape.sub(mark, text)
    for shape in shapes:
        text = shape.sub(REDACTED, text)
    return text


def redacted_calls(calls: list[dict], shapes: tuple[re.Pattern, ...] = ()) -> list[dict]:
    """Copies of `calls`, each one's command, output and why (when it has one) through
    `_redacted()` with the host's `shapes`: a refusal's why can quote the command it refused."""
    return [
        {
            **call,
            "command": _redacted(call["command"], shapes),
            "output": _redacted(call["output"], shapes),
            "why": _redacted(call["why"], shapes) if call.get("why") else call.get("why"),
        }
        for call in calls
    ]


def _record_evidence(
    root: Path, folder: Path, target: Path, session: str, task: str, calls: list[dict] | None
) -> dict:
    """`write_evidence_record()` for one agent run, as `agent` reports it: the record's path, or
    why there is none, never raising. Either way `UNRECORDED` is told (`_note_unrecorded()`)."""
    problem = "the session gave no stream to read its calls from"
    if calls is not None:
        try:
            path = write_evidence_record(root, folder, target, session, task, calls)
        except OSError as e:
            problem = f"no evidence record: {e}"
        else:
            _note_unrecorded(root, folder, target, None)
            return {"record": path.relative_to(root).as_posix(), "problem": None}
    _note_unrecorded(root, folder, target, problem)
    return {"record": None, "problem": problem}


def _note_unrecorded(root: Path, folder: Path, target: Path, why: str | None) -> None:
    """`UNRECORDED` with the reply at `target`'s line dropped, and, when `why` is given, its line
    for this run added, through `_own_folder()` and `_placeholders()`: an OSError's why names a
    path. Each version is vouched in the records ledger before it is written, and written
    unvouched when the ledger can't take it, since an unvouched note is a stop and silence isn't
    (298 R4). A note there that the ledger doesn't vouch for stays unvouched when rewritten, so
    the stop it is survives another reply's run, but for one whose every line was this reply's
    own (its vouch failed): this run's outcome replaces all of it. A note that can't be written
    is left: a reply with no record is a stop without it."""
    path = folder / UNRECORDED
    rel = target.relative_to(folder).as_posix()
    try:
        old = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        lines = [line for line in old if not line.startswith(f"{rel}: ")]
        trusted = (
            not path.exists() or factory.vouched(root, folder, path) or (bool(old) and not lines)
        )
        if why is not None:
            said = factory._own_folder(f"{rel}: {' '.join(why.split())}", folder.name)
            lines.append(factory._placeholders(said, root))
        if lines or path.is_file():
            text = "".join(f"{line}\n" for line in lines)
            if trusted:
                with contextlib.suppress(OSError):
                    factory._vouch(root, folder, path, text)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
    except (OSError, UnicodeDecodeError):
        pass


# Why a reply stops when `UNRECORDED` is there and the records ledger doesn't vouch for it.
UNRECORDED_FORGED = (
    f"{UNRECORDED.as_posix()} isn't a record the script wrote: remove it, then rerun"
)


def unrecorded(root: Path, folder: Path, reply: Path) -> str | None:
    """Why the latest run of the reply at `reply` has no record (`UNRECORDED`), or None. A note
    the records ledger doesn't vouch for is a stop for every reply: the reply's own line when it
    has one, else `UNRECORDED_FORGED`, so a line deleted by hand never reads as no failed write
    (298 R4). A vouched note reads as it is."""
    path, rel = folder / UNRECORDED, reply.relative_to(folder).as_posix()
    if not path.exists():
        return None
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        lines = []
    found = [line.removeprefix(f"{rel}: ") for line in lines if line.startswith(f"{rel}: ")]
    if found:
        return found[-1]
    return None if factory.vouched(root, folder, path) else UNRECORDED_FORGED


def evidence_record(folder: Path, target: Path) -> Path | None:
    """The evidence record of the reply at `target` in change `folder`: `build/<kind>-<n>.md`'s is
    `build/<kind>-<n>.evidence.md`, `reviews/<kind>-<n>/<role>.md`'s is
    `build/<kind>-<n>.<role>.evidence.md` for a role that runs the change, `<kind>` `round`,
    `land` or `patch` (456). None for any other file."""
    m = REPLY_RE.match(target.relative_to(folder).as_posix())
    if not m or (m.group(1) == "build") == bool(m.group(4)):
        return None
    if m.group(4) and m.group(4) not in RUNS_THE_CHANGE:
        return None
    role = f".{m.group(4)}" if m.group(4) else ""
    return folder / "build" / f"{m.group(2)}-{m.group(3)}{role}.evidence.md"


# The line breaks a record and a reply are read at (481): `\n`, and `\r\n` and `\r`, which a
# text read's universal newlines make `\n` anyway, but none of the other characters
# `str.splitlines()` breaks at (U+2028, U+2029, U+0085, U+001C to U+001E, `\v`, `\f`), which the
# shell reads inside its line.
LINE_BREAK_RE = re.compile(r"\r\n|\r|\n")


def _lines(text: str) -> list[str]:
    """`text`'s lines as the shell sees them (481): `str.splitlines()`'s, a break ending the text
    opening no line, but broken only at `LINE_BREAK_RE`, so a text holding none of the other
    characters it breaks at gives exactly its lines."""
    lines = LINE_BREAK_RE.split(text)
    return lines[:-1] if lines[-1] == "" else lines


def _indented(text: str) -> list[str]:
    return [EVIDENCE_INDENT + line if line else "" for line in _lines(text)]


def evidence_run_text(k: int, session: str, task: str, calls: list[dict]) -> str:
    """Run `k`'s section of an evidence record: the session, the task, and each call's command,
    its exit (`Exit: none (<why>)` when it has none), its stage exits when it has them (`Stages:`,
    607 R6) and its output's last `EVIDENCE_TAIL` lines, each cut at `EVIDENCE_WIDTH`
    characters."""
    lines = [f"## Run {k}", "", f"Session: {session}", f"Task: {task}", ""]
    if not calls:
        lines += ["The session ran no command.", ""]
    for i, call in enumerate(calls, 1):
        if call["exit"] is None:
            exit_line = f"Exit: none ({(call['why'] or 'no exit')[:EVIDENCE_WIDTH]})"
        else:
            exit_line = f"Exit: {call['exit']}"
        output = _lines(call["output"].rstrip("\n"))[-EVIDENCE_TAIL:]
        output = [line[:EVIDENCE_WIDTH].rstrip() for line in output]
        while output and not output[0]:
            output.pop(0)
        lines += [f"### Call {i}", "", "Command:", *_indented(call["command"].rstrip("\n"))]
        lines += [exit_line]
        if call.get("stages"):
            lines += [f"{STAGES_FIELD}{' '.join(map(str, call['stages']))}"]
        lines += ["Output:", *_indented("\n".join(output)), ""]
    return "\n".join(lines) + "\n"


def read_evidence_record(text: str) -> list[dict]:
    """Every call an evidence record holds, oldest first, as `{"run", "command", "exit", "why",
    "stages", "output"}`: the record `evidence_run_text()` writes, read back, `stages` None for a
    call with no `Stages:` line, every call of a record written before 607 included. A run's
    header lines before its first call (a `Replaced:` line, which records written before 642 may
    hold, among them) are skipped."""
    calls: list[dict] = []
    run, field, call = 0, None, None
    for line in _lines(text):
        if line.startswith("## Run "):
            run, call, field = run + 1, None, None
        elif line.startswith("### Call "):
            call = {"run": run, "command": [], "exit": None, "why": None, "stages": None,
                    "output": []}  # fmt: skip
            calls.append(call)
            field = None
        elif call is None:
            continue
        elif line in ("Command:", "Output:"):
            field = line[:-1].lower()
        elif m := RECORD_EXIT_RE.match(line):
            call["exit"] = int(m.group(1)) if m.group(1) is not None else None
            call["why"] = m.group(2)
            field = None
        elif m := RECORD_STAGES_RE.match(line):
            call["stages"] = [int(word) for word in m.group(1).split()]
            field = None
        elif field and (line.startswith(EVIDENCE_INDENT) or not line):
            call[field].append(line[len(EVIDENCE_INDENT) :])
        else:
            field = None
    for call in calls:
        for key in ("command", "output"):
            call[key] = "\n".join(call[key]).strip("\n")
    return calls


def stage_key(command: str) -> str:
    """The key a call's stage line is matched by (607 R5): the first 16 hex characters of the
    sha256 of `command`'s UTF-8, as `command-run` writes it and `staged_calls()` reads it."""
    return hashlib.sha256(command.encode("utf-8")).hexdigest()[:16]


# What stands for the capture when `capture_joiner()` asks the split where it would fall.
CAPTURE_PROBE = "__sdlc_capture"
# The word `trap`, or one of zsh's trap functions (`TRAPZERR`), in a command: no capture follows
# one, whose handler would see the capture restore its exit (607 R1).
TRAP_RE = re.compile(r"(?<![\w.-])(?:trap\b|TRAP[A-Z]+\b)")
# A word that changes how bash reads the rest of an eval's word, which it reads a command at a
# time: `alias`; `set` turning `verbose` on or off by any option word up to its command's end, a
# `-` or `+` cluster holding `v` or a `-o verbose` (611 R8); or `shopt` naming `verbose`. No
# capture follows one, which bash would echo, or read with `for` or `do` aliased (607 F13). A
# wrong match only skips a capture.
READING_RE = re.compile(
    r"(?<![\w.-])(?:alias\b"
    r"|set\b[^;&|\n]*?\s(?:[-+][a-zA-Z]*v|[-+][a-zA-Z]*o\s+verbose\b)"
    r"|shopt\b[^;&|\n]*\bverbose\b)"
)


def capture_joiner(command: str) -> str | None:
    """What joins a capture of its final pipeline's stage exits to `command`, an agent's Bash
    command (607 R1), on its own last line: `;`, or a space after a command already ending in
    `;`. None when no capture follows it: a call `command_parts()` keeps whole, a final pipeline
    of one stage, a part led by a compound word (`COMPOUND_WORDS`), the word `trap` anywhere in it
    (zsh's `TRAPZERR` too, `TRAP_RE`), `alias` or a `set -v` (`READING_RE`), a trailing
    backslash, or a command whose joined text the split doesn't read as its own parts and the
    capture after a `;` (a trailing comment, a heredoc's closing line).
    A capture on a line of its own would shift the shell's line number for what follows the
    `eval`, which a `set -x` trace shows. Pure."""
    parts, why = _split(command)
    if why or len(parts) - _final_start(parts) < 2 or TRAP_RE.search(command):
        return None
    if READING_RE.search(command):
        return None
    if _compound(parts) or (len(command) - len(command.rstrip("\\"))) % 2:
        return None
    joiner = " " if command.rstrip().endswith(";") else ";"
    if _split(command + joiner + CAPTURE_PROBE) != ([*parts, (";", CAPTURE_PROBE)], None):
        return None
    return joiner


# A stage line, as `command-run` appends it to a session's stage file (607 R1): a call's key and
# its final pipeline's exits, each stage's. A key alone is a run its capture never wrote for: one
# its shell couldn't parse (`_shell_parses()`, 607 F11), one errexit or `exit` stopped first, or
# one that never ran (611 R5); it holds its run's place and gives it no stages.
STAGE_LINE_RE = re.compile(r"^([0-9a-f]{16})((?: -?[0-9]+)+)$")


def _agrees(exit: int, stages: list[int]) -> bool:
    """Whether `stages` could be the stage exits of a call that exited `exit` (607 R5): its last
    stage's exit, or the rightmost non-zero one, as under `set -o pipefail`."""
    return exit in (stages[-1], next((s for s in reversed(stages) if s), 0))


def staged_calls(calls: list[dict], text: str) -> list[dict]:
    """Copies of `calls`, each with its `stages` (607 R5), paired by position (611 R6): a key's
    (`stage_key()`) runs are its calls that reached `command-run`, in the stream's order, so
    neither a call Claude Code never ran (`_refused()`) nor one a hook refused (`_hook_refused()`,
    R7), which wrote no line; its lines are every line of stage file `text` led by that key, in
    the file's order, a key alone or a line cut short included, since `command-run` writes one
    for each run it captured or meant to (R5). When each run has an exit and there are as many
    lines as runs, the k-th run takes the k-th line's exits, only when that line reads and agrees
    with the run's exit (`_agrees()`); else none of the key's calls take any. A run never takes a
    line past its own, so one that left its key alone (errexit stopped it) never takes the next
    run's line, and a key with a line no run accounts for (a sub-agent's run of the same command)
    or a run with no exit (one in the background) gives none of its calls stages: such a line
    could pass for the call's own, a green line for a red run. Pure."""
    lines: dict[str, list[list[int] | None]] = {}
    for line in _lines(text):
        m = STAGE_LINE_RE.match(line)
        exits = [int(word) for word in m.group(2).split()] if m else None
        lines.setdefault(line.split(" ", 1)[0], []).append(exits)
    keys = [stage_key(call["command"]) for call in calls]
    runs: dict[str, list[int]] = {}
    for k, (key, call) in enumerate(zip(keys, calls, strict=True)):
        if not _refused(call) and not _hook_refused(call):
            runs.setdefault(key, []).append(k)
    stages: list[list[int] | None] = [None] * len(calls)
    for key, ran in runs.items():
        own = lines.get(key, [])
        if len(own) != len(ran) or any(calls[k]["exit"] is None for k in ran):
            continue
        for k, exits in zip(ran, own, strict=True):
            if exits is not None and _agrees(calls[k]["exit"], exits):
                stages[k] = exits
    return [{**call, "stages": got} for call, got in zip(calls, stages, strict=True)]


HEREDOC_RE = re.compile(r"<<(-?)\s*(['\"]?)([A-Za-z_][\w.-]*)\2")
# What opens an ANSI-C quote outside any other (481): inside it a `\\` escapes the character after
# it and a `'` alone closes it. `_split()` keeps it as its quote `$`.
ANSI_C_OPEN = "$'"


def _heredoc_end(command: str, at: int, ends: list[tuple[str, bool, bool]]) -> int | None:
    """Where the bodies of the heredocs `ends` (each `(delimiter, tabs stripped, quoted)`, in the
    order their line opened them) end, read from index `at`, the start of the line after it
    (352): the index of the newline after the last one's closing line, or the command's end. A
    closing line is exactly its delimiter, leading tabs stripped for `<<-`. None when one never
    closes, or when an unquoted one's body line ends in an odd number of backslashes, which bash
    joins to the next line, so the script keeps the call whole rather than read bash's joins."""
    n = len(command)
    for word, tabs, quoted in ends:
        while True:
            if at > n:
                return None
            stop = command.find("\n", at)
            stop = n if stop < 0 else stop
            line = command[at:stop]
            at = stop + 1
            if (line.lstrip("\t") if tabs else line) == word:
                break
            if not quoted and (len(line) - len(line.rstrip("\\"))) % 2:
                return None
    return at - 1


# The lines holding only whitespace at a call's start (414): no part, as a comment line is none.
BLANK_LEAD_RE = re.compile(r"\A(?:[ \t\r\f\v]*\n)+")


def _blank_lines_dropped(command: str, newline: int) -> str:
    """`command` with each line holding only whitespace right after its unquoted newline at
    `newline`, outside a heredoc's body, taken out (414): a blank line ends a part as that
    newline does, and adds none, as a comment-only line adds none (356)."""
    rest = command[newline + 1 :]
    return command[: newline + 1] + BLANK_LEAD_RE.sub("", rest)


# Why `command_parts()` kept a call whole (473), which `capture_joiner()` reads as no capture.
UNSPLIT_SUBSTITUTION = "it holds a `$(…)` or backtick substitution"
UNSPLIT_SUBSHELL = "it holds a `( … )` subshell"
UNSPLIT_HERESTRING = "it holds a `<<<` here-string"
UNSPLIT_HEREDOC = "it holds a heredoc the script can't read"
UNSPLIT_BACKGROUND = "it holds a `&` that runs in the background"
UNSPLIT_PIPE_ERR = "it holds a `|&`"
UNSPLIT_QUOTE = "it leaves a quote open"
UNSPLIT_EMPTY = "it holds an empty command between its separators"


def command_parts(command: str) -> list[tuple[str, str]]:
    """A call's parts (249), each as `(separator before it, text)`, the first's separator `""`:
    its pipeline stages and chained commands, split at an unquoted `|`, `&&`, `||`, `;` or
    newline, an escaped or quoted one no split (a `$'…'` word by ANSI-C quoting, where `\\'`
    closes nothing, 481). A comment, from an unquoted `#` at a part's start
    or after whitespace, ends at its newline (356): its text is no part, a line holding only a
    comment adds none, and the lines after it split as they would without it. A line holding only
    whitespace (414) is no part either: it ends one as the newline before it does. A heredoc
    (`<<WORD`, `<<-WORD`, its word quoted or not, `HEREDOC_RE`) is split around (352): its
    body, through its closing line (`_heredoc_end()`), joins the part that opens it, the parts
    after it on the line that opens it keep their own separators, and the next part starts after
    the closing line, after a `;`. The whole command as its one part
    when the script can't split it safely: an open quote, a substitution, a subshell, a `<<<`
    here-string, a heredoc it can't read (one never closed, an unquoted one with a body line
    that a trailing backslash joins to the next, its word going on past what
    `HEREDOC_RE` reads, or heredocs in two parts of one line), a `&` that runs in the background,
    a `|&`, or an empty part but a last one after `;` or a newline. `_split()` says which."""
    return _split(command)[0]


def _split(command: str) -> tuple[list[tuple[str, str]], str | None]:
    """`command_parts()`'s parts of `command`, and, when it kept the call whole, the reason
    (an `UNSPLIT_*` wording, 473); None when it split the call, or found one command alone."""
    whole = [("", command.strip())]
    command = BLANK_LEAD_RE.sub("", command)
    parts: list[tuple[str, str]] = []
    sep, start, i, quote, n = "", 0, 0, "", len(command)
    pending: list[tuple[str, bool, bool]] = []
    opener = 0

    def cut(end: int, nxt: str, width: int) -> None:
        nonlocal sep, start
        parts.append((sep, command[start:end].strip()))
        sep, start = nxt, end + width

    while i < n:
        ch, ahead = command[i], command[i + 1 : i + 2]
        if quote == "'":
            quote = "" if ch == "'" else quote
        elif ch == "\\":
            i += 1
        elif quote == "$":
            quote = "" if ch == "'" else quote
        elif ch == "`" or (ch == "$" and ahead == "("):
            return whole, UNSPLIT_SUBSTITUTION
        elif quote == '"':
            quote = "" if ch == '"' else quote
        elif ch in "'\"":
            quote = ch
        elif command.startswith(ANSI_C_OPEN, i):
            quote, i = "$", i + 1
        elif ch in "()":
            return whole, UNSPLIT_SUBSHELL
        elif command.startswith("<<<", i):
            return whole, UNSPLIT_HERESTRING
        elif ch == "<" and ahead == "<":
            m = HEREDOC_RE.match(command, i)
            after = command[m.end() : m.end() + 1] if m else ""
            if not m or "\n" in m.group(0) or not (after.isspace() or after in ";&|<>"):
                return whole, UNSPLIT_HEREDOC
            if pending and opener != len(parts):
                return whole, UNSPLIT_HEREDOC
            opener = len(parts)
            pending.append((m.group(3), m.group(1) == "-", bool(m.group(2))))
            i = m.end()
            continue
        elif pending and ch == "\n":
            end = _heredoc_end(command, i + 1, pending)
            if end is None:
                return whole, UNSPLIT_HEREDOC
            pending.clear()
            command = _blank_lines_dropped(command, end)
            n = len(command)
            if opener == len(parts):
                i = end
                continue
            parts.append((sep, command[start:i].strip()))
            parts[opener] = (parts[opener][0], parts[opener][1] + command[i:end])
            sep, start, i = ";", end + 1, end + 1
            continue
        elif ch == "#" and (i == start or command[i - 1].isspace()):
            end = command.find("\n", i)
            end = n if end < 0 else end
            if command[start:i].strip() or (start and command[start - 1] != "\n"):
                command = command[:i] + command[end:]
            else:
                command, i = command[:start] + BLANK_LEAD_RE.sub("", command[end + 1 :]), start
            n = len(command)
            continue
        elif ch == "|":
            if ahead == "&":
                return whole, UNSPLIT_PIPE_ERR
            cut(i, "||" if ahead == "|" else "|", 2 if ahead == "|" else 1)
            i += 1 if ahead == "|" else 0
        elif ch == "&":
            if ahead == "&":
                cut(i, "&&", 2)
                i += 1
            elif not (ahead == ">" or (i and command[i - 1] in "<>")):
                return whole, UNSPLIT_BACKGROUND
        elif ch in ";\n":
            if ch == "\n":
                command = _blank_lines_dropped(command, i)
                n = len(command)
            cut(i, ";", 1)
        i += 1
    if quote:
        return whole, UNSPLIT_QUOTE
    if pending:
        return whole, UNSPLIT_HEREDOC
    parts.append((sep, command[start:].strip()))
    if parts[-1][1] == "" and parts[-1][0] == ";":
        parts.pop()
    if not parts or any(not text for _, text in parts):
        return whole, UNSPLIT_EMPTY
    return parts, None


# The words that open or close a compound command (607 R7): a call holding a part led by one is
# never judged by its stage exits, which might be a keyword part's.
COMPOUND_WORDS = frozenset({"if", "then", "elif", "else", "fi", "case", "esac", "for", "select",
                            "while", "until", "do", "done", "function", "{", "}"})  # fmt: skip


def _final_start(parts: list[tuple[str, str]]) -> int:
    """Where a call's final pipeline starts among its `parts`: after the last separator that
    isn't `|` (607 R1)."""
    first = len(parts) - 1
    while first and parts[first][0] == "|":
        first -= 1
    return first


def _compound(parts: list[tuple[str, str]]) -> bool:
    """Whether any of a call's `parts` is led by a compound command's word (`COMPOUND_WORDS`)."""
    return any(text.split()[:1] and text.split()[0] in COMPOUND_WORDS for _, text in parts)


# The words each evidence problem is said in (`evidence_problems()`), which `mend_causes()` reads
# back as its cause (290): each wording lives here once. A reply with no record the script can
# trust names its record (280); a reply whose record holds no call that started and gave an exit,
# in its latest run for a behaviour check (563) or in any run for a builder's or a resolver's
# (642 R3), is `RAN_NOTHING`.
EVIDENCE_NO_RECORD = "evidence record"
RAN_NOTHING = "its session ran no command"


# The harness's words for a Bash call it refused before the command started (322 R1), each the
# start of the call's `why` as a record writes it: an auto mode classifier's denial
# (`tests/fixtures/stream-bash-calls.jsonl`) and its no-verdict for a call sent beside others
# (2026-12-08-19). Only these: an unknown wording stays a run with no exit.
REFUSED_BEFORE_RUN = (
    "Permission for this action was denied by the Claude Code auto mode classifier",
    "The server-side auto mode classifier gave no verdict",
)
# The start `session_calls()` gives the `why` of a call its stream marks as never executed (424):
# a `permission_denied` event for its id, or a `non_execution_kind` on its result's
# `tool_result_meta`, whatever the result's own words, which follow it
# (`tests/fixtures/stream-powershell-calls.jsonl`'s call pwsh couldn't parse).
NOT_EXECUTED = "Claude Code never ran it: "


def _refused(call: dict) -> bool:
    """Whether the harness refused `call` before its command started (322 R1, 424): no exit, and
    a `why` in `REFUSED_BEFORE_RUN`'s words or starting `NOT_EXECUTED`, the stream's own mark.
    Such a call reached no `command-run`, so it takes no stage line (`staged_calls()`)."""
    why = call["why"] or ""
    return call["exit"] is None and why.startswith((*REFUSED_BEFORE_RUN, NOT_EXECUTED))


# Claude Code's words for a shell call a `PreToolUse` hook refused before it started (402): the
# error result's first line, whether the hook denied by its JSON (`permissionDecision: deny`,
# `tests/fixtures/stream-hook-refusal.jsonl`) or by exiting 2 (`[<hook>]: <stderr>` after it).
# A record writes it as the call's `why`, so a record from before 402 reads the same.
HOOK_REFUSED_RE = re.compile(r"^PreToolUse:(?:Bash|PowerShell) hook error: ")


def _hook_refused(call: dict) -> bool:
    """Whether a `PreToolUse` hook refused `call` before its command started (402): no exit, and
    a `why` in the hook's words (`HOOK_REFUSED_RE`). Unlike `_refused()`'s, `session_calls()`
    keeps such a call's own words, never `NOT_EXECUTED`'s; it reached no `command-run` either."""
    return call["exit"] is None and bool(HOOK_REFUSED_RE.match(call["why"] or ""))


def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    """What's wrong with the evidence of the reply at `reply`, by `role` (244 R7): each problem's
    words, as `_judged()`, the one judge, says them (642)."""
    return _judged(root, folder, reply, role)


def _judged(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    """What's wrong with the evidence of the reply at `reply`, by `role` (244 R7, 642): the one
    judge, each problem's words starting with the reply's path. With no record it can trust, or
    with its latest run's write failed (`unrecorded()`), the reply is one problem naming the
    record (280). Past that it reads the record alone, never the reply's lines: a behaviour
    check's latest run (563), or any run of another role's (642 R3), must hold a call that
    started and gave an exit, whatever the exit, else it is one problem, `RAN_NOTHING`."""
    where = reply.relative_to(folder).as_posix()
    record = evidence_record(folder, reply)
    unchecked = "no command it cites can be checked"
    if (why := unrecorded(root, folder, reply)) is not None:
        return [f"{where}: its session's {EVIDENCE_NO_RECORD} wasn't written ({why}): {unchecked}"]
    named = f", {record.relative_to(folder).as_posix()}" if record else ""
    if record is None or not record.is_file():
        return [f"{where}: it has no {EVIDENCE_NO_RECORD}{named}: {unchecked}"]
    if not factory.vouched(root, folder, record):
        forged = f"{EVIDENCE_NO_RECORD}{named}, isn't one the script wrote"
        return [f"{where}: its {forged}: {unchecked}"]
    kept = record.read_text(encoding="utf-8")
    recorded = read_evidence_record(kept)
    # A call with an exit started: the harness's refusals, and a hook's, have none.
    latest = sum(1 for line in _lines(kept) if line.startswith("## Run "))
    judged = [c for c in recorded if role not in RUNS_THE_CHANGE or c["run"] == latest]
    if any(call["exit"] is not None for call in judged):
        return []
    return [f"{where}: {RAN_NOTHING}, by its {EVIDENCE_NO_RECORD}{named}"]


def write_evidence_record(
    root: Path, folder: Path, target: Path, session: str, task: str, calls: list[dict]
) -> Path:
    """Append run `k`'s section to the record of the reply at `target`, through `_own_folder()`
    and `_placeholders()`, each credential and each match of the base branch's `[evidence] redact`
    redacted (`redacted_calls()`, 354), vouched for before it is written. Raises OSError when it
    can't: no record for that reply, or one already there the script didn't write, which it never
    vouches for by adding to it."""
    path = evidence_record(folder, target)
    if path is None:
        raise OSError(f"{target.relative_to(folder).as_posix()} has no evidence record")
    before = path.read_text(encoding="utf-8") if path.is_file() else ""
    if before and not factory.vouched(root, folder, path):
        raise OSError(f"{path.relative_to(folder).as_posix()} isn't a record the script wrote")
    if not before:
        name = target.relative_to(folder).as_posix()
        before = f"# Evidence: {name}\n\n{EVIDENCE_NOTE}\n\n"
    k = sum(1 for line in _lines(before) if line.startswith("## Run ")) + 1
    shapes = factory.evidence_redact(root)
    told = evidence_run_text(k, session, task, redacted_calls(calls, shapes))
    run = factory._placeholders(factory._own_folder(told, folder.name), root)
    text = before + run
    factory._vouch(root, folder, path, text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


# The shell tools a session may be given (330): `Bash`, or `PowerShell` where it is the primary
# shell on Windows. Each call of either is read by the same rules, and a record never says which.
SHELL_TOOLS = ("Bash", "PowerShell")
# A shell call's failure as Claude Code's stream gives it: its result's first line, when the
# result is an error (`tests/fixtures/stream-bash-calls.jsonl`, `eval-trace-no-git.jsonl`).
EXIT_CODE_RE = re.compile(r"^Exit code (-?\d+)$")
# The habit of echoing a command's exit (`; echo "exit: $?"`, either quote, any spacing), which
# makes the whole call exit 0: such a call's exit is the last `exit:` line it printed (244 R3).
ECHO_EXIT_RE = re.compile(r"""\s*;\s*echo\s+(["'])exit:\s*\$\?\1\s*$""")


def _result_text(content: object) -> str:
    """A `tool_result`'s content as text: a string as it is, a list of blocks as its text blocks
    joined by a newline, anything else empty."""
    if isinstance(content, str):
        return content
    blocks = content if isinstance(content, list) else []
    return "\n".join(
        b["text"]
        for b in blocks
        if isinstance(b, dict) and b.get("type") == "text" and isinstance(b.get("text"), str)
    )


def session_calls(stdout: str) -> list[dict] | None:
    """Each shell call (`Bash` or `PowerShell`, `SHELL_TOOLS`, 330) a session ran itself, in
    order, from its `--output-format stream-json --verbose` stream: the only reader of its
    `tool_use` and `tool_result` entries (244 R2). Each is `{"command", "exit", "why",
    "output"}`: exit 0 only for a result with `is_error: false`,
    `<n>` for an error whose first line is `Exit code <n>` (dropped from `output`), else None
    with `why` saying why (an error's first line, a background run, no result). A call ending in
    `ECHO_EXIT_RE` takes the last `exit:` line of its output (R3). A call the stream marks as
    never executed (`_not_executed()`, 424) has no exit and a `why` of `NOT_EXECUTED` and its
    result's first line, which `_refused()` reads. A sub-agent's calls (a
    `parent_tool_use_id`) and every other tool are left out. None when no line is an event."""
    events = []
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict) and isinstance(event.get("type"), str):
            events.append(event)
    if not events:
        return None
    unrun = _not_executed(events)
    calls: list[dict] = []
    by_id: dict[str, dict] = {}
    for event in events:
        if event.get("parent_tool_use_id") or event.get("type") not in ("assistant", "user"):
            continue
        message = event.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        for block in content if isinstance(content, list) else []:
            if not isinstance(block, dict):
                continue
            if event["type"] == "assistant" and block.get("type") == "tool_use":
                given = block.get("input") if isinstance(block.get("input"), dict) else {}
                shell = block.get("name") in SHELL_TOOLS
                if not shell or not isinstance(given.get("command"), str):
                    continue
                background = given.get("run_in_background") is True
                why = "it ran in the background" if background else "no result came"
                call = {"command": given["command"], "exit": None, "why": why, "output": ""}
                calls.append(call)
                by_id[str(block.get("id"))] = call
            elif event["type"] == "user" and block.get("type") == "tool_result":
                use_id = str(block.get("tool_use_id"))
                call = by_id.pop(use_id, None)
                if call is not None:
                    _read_result(call, block)
                    if use_id in unrun and not _hook_refused(call):
                        first = _result_text(block.get("content")).strip().partition("\n")[0]
                        why = f"{NOT_EXECUTED}{first.strip() or 'the stream marks it not run'}"
                        call.update(exit=None, why=why)
    return calls


def _not_executed(events: list[dict]) -> set[str]:
    """The ids of the tool calls `events` mark as never executed (424): each a `system` event
    with `subtype: "permission_denied"` names by its `tool_use_id`, and each `tool_result_meta`
    entry with a `non_execution_kind` names by its `id`, as Claude Code 2.1.317 writes both. A
    hook's refusal (`refused_by: "hook"`) is left out: it is a run (402, `_hook_refused()`)."""
    ids: set[str] = set()
    for event in events:
        denied = event.get("type") == "system" and event.get("subtype") == "permission_denied"
        if denied and isinstance(event.get("tool_use_id"), str):
            ids.add(event["tool_use_id"])
        meta = event.get("tool_result_meta") if event.get("type") == "user" else None
        for entry in meta if isinstance(meta, list) else []:
            if not isinstance(entry, dict) or entry.get("refused_by") == "hook":
                continue
            if entry.get("non_execution_kind") and isinstance(entry.get("id"), str):
                ids.add(entry["id"])
    return ids


def _read_result(call: dict, block: dict) -> None:
    """Fill `call`'s exit, why and output from its `tool_result` block, as `session_calls()`
    says."""
    text = _result_text(block.get("content"))
    call["output"] = text
    if call["why"] == "it ran in the background":
        return
    first, _, rest = text.partition("\n")
    if block.get("is_error") is True and (m := EXIT_CODE_RE.match(first.strip())):
        call.update(exit=int(m.group(1)), why=None, output=rest)
    elif block.get("is_error") is True:
        call["why"] = first.strip() or "the tool gave an error with no text"
    elif block.get("is_error") is False:
        call.update(exit=0, why=None)
    else:
        call["why"] = "its result didn't say whether it failed"
    if call["exit"] == 0 and ECHO_EXIT_RE.search(call["command"]):
        echoed = [m.group(1) for m in map(EXIT_RE.match, text.splitlines()) if m]
        if echoed:
            call["exit"] = int(echoed[-1])
        else:
            call.update(exit=None, why="its echoed exit isn't in its output")
