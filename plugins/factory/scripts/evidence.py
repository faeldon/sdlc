"""The factory's evidence check (292): the rules a reply's `## Evidence` is judged by, said once.

Every builder report and resolver report ends with `## Evidence`: each command its claims rest
on, cited as `$ <command>` (`cited_commands()`). The agent never copies an exit or output, and the
reply's own `exit:` lines and copied output are never read (244). A behaviour check (the reviewers
that run the change, `RUNS_THE_CHANGE`; with the two, `EVIDENCE_ROLES`) has a record too, but is
judged by it alone (563): its `## Evidence` is prose for the approver and the person, never parsed.

The record. After each run, `agent` reads every shell call (`Bash` or `PowerShell`, `SHELL_TOOLS`,
330) the session ran itself from its own
`stream-json` stream (`session_calls()`, the only reader of its `tool_use` and `tool_result`
entries; a sub-agent's calls left out) into the reply's evidence record,
`build/<kind>-<n>.evidence.md` or `build/<kind>-<n>.<role>.evidence.md` (`evidence_record()`): one
`## Run <k>` section a run,
appended, never rewritten, each call's command, its real exit (`Exit: none (<why>)` when it has
none: run in the background, refused, no result), its pipe's stage exits when recorded
(`Stages:`, 607, *A pipe's stage exits* below) and its output's last `EVIDENCE_TAIL` (20) lines.
Each credential shape it holds (a private key block, a token, an `Authorization:` or bearer value,
a `NAME=value` whose name holds a secret's word) is written as `<redacted>` (`SECRET_SHAPES`), in
the command and in all of the output before the tail is cut; a record is committed, so a secret in
it would be in history for good. So is each match of a regular expression the base branch's
`.sdlc/factory.toml` lists in `[evidence] redact` (354): text a host's own content check refuses,
which the record, vouched and never edited, would otherwise carry into that check. The writer and
the judge are each given the list by `factory.evidence_redact()`, its one reader, so the two never
disagree; this module reads no config itself. The reply the record sits beside is filed with each
such match written the same way (`factory._host_redacted()`, 414). Each version of the record is
vouched for in the records ledger before it is written (`factory._vouch()`), and a record the
script didn't write is never added to.

The judgement (`_judged()`, the one judge, whose problems' words `evidence_problems()` gives and
whose never-ran findings `never_ran_findings()` gives, 490). A behaviour check's, past the record's
own checks (*No record* below), is its record's latest run alone (563): it passes when that run
holds a call that started and gave an exit, whatever the exit, so its failing command is a finding,
never a stop; else it is one problem, `RAN_NOTHING`. Its citations are never read, so it has no
never-ran finding. The rest of this section is the builder's and the resolver's. A citation is
matched by what ran, not by how it is worded (550): the first of these readings that finds a run
judges it.

1. As written (`_expected_run()`): a call that is that command, or holds it as one of its commands
   or several in a row with the same separators between (`command_parts()`), never one that only
   holds its words. The latest call that ran it judges it, whether or not that call tells its exit
   (611 R1): a green `fix && X` clears an earlier red `X`, and a later untold pipe or masked run
   (`X | tail`, `X || true`) is refused, never passed on an earlier green `X`.
2. Without its leading `cd <dir>`, whatever the directory, as in 1 (`_bare_cd()`): where the
   session was is never read. Then as the commands of its `&&`, `;` or newline chain, a pipeline one
   of them (`_chain()`): run only when each was, each judged by its own latest run and named against
   the chain. A chain holding `||` or led by `! ` is never split.
3. Inside a call the script can't split, at a command's place (`_inside_run()`, `_nested()`): a
   `$(…)`'s, a subshell's, a background job's. Its exit is never told. Words that are an argument,
   or a line of a heredoc's body, are no run.
4. As a call the harness refused (below); else, when a call printed that `$ ` line, as copied
   output, no citation; else never run.

A run with no exit is a problem, and so are one that exited non-zero and one whose exit its call
doesn't tell (`_part_exit()`); each names the command, and its mend names each. Set aside in every
match: runs of whitespace, an echoed exit
(`; echo "exit: $?"`), a `2>&1` the call's command has and the citation's hasn't, and how many
backslashes stand together (`_unescaped()`), which Markdown's escaping doubles. A credential, and a
host's `[evidence] redact` match, is redacted in both as the record redacts it, so a record written
before a pattern was set still matches. A file read never run (one `cat`, `head`, `tail` or
`sed -n`) is refused in words saying a file read with the Read tool is no command (278).

Paths (300). A reply is read through `_own_folder()` then `_placeholders()`, as the record was
written (498), so a path cited raw or as `<path-to-clone>` names the same run, and so does the
change's own folder cited by its bare number, `work/NNN`, `work/NNN/…` or `work/NNN*`. One way
only (`_cloned()`): a bare `<path-to-clone>` in a citation may stand for the main checkout or this
change's own worktree under `.claude/worktrees/`, while a citation that spells out a worktree
names only that worktree's runs, so it never borrows a run in the main checkout or another
change's worktree.

Refused runs (322). A call the harness refused before its command started, an auto mode
classifier's denial or its no-verdict for a call sent beside others, known by those words
starting its `why` (`REFUSED_BEFORE_RUN`, `_refused()`), or a call the stream itself marks as
never executed (424: a `permission_denied` event for its id, or a `non_execution_kind` on its
result's `tool_result_meta`, as a `PowerShell` command pwsh couldn't parse is; never a hook's
refusal, below, which the stream marks too), whose `why` `session_calls()` starts with
`NOT_EXECUTED` before the result's own words, is no run: every judgement reads the calls that
started, so an earlier run decides. A citation whose every run was refused is still a problem
(`CITED_REFUSED`), naming the latest refusal and saying to run it again in a response of
its own. A run that started and gave no exit (no result, a timeout) still counts. Which calls are
left out is decided as the record is read; the record itself is never rewritten.

A hook's refusal (402). A call a `PreToolUse` hook refused before it started is recorded as any
call with no exit, the hook's own words its `why` (`HOOK_REFUSED_RE`, read from a captured
stream, `_hook_refused()`), and, unlike the harness's refusals, it is a run: judged as a citation's
latest run, it passes a citation led by `! `, whose claim is that it doesn't run, and is a problem
for any other, for every role, in words saying a hook refused it (`CITED_HOOK_REFUSED`). Only a
call refused whole counts: a citation that is one part of a refused call is still a problem.

A part's exit (249, 263). A call is split at its `|`, `;`, `&&`, `||` and newlines
(`command_parts()`, quotes respected; a heredoc split around, its body kept with the command that
opens it, 352; a `#` comment ending at its newline, its text no part, 356; a line holding only
whitespace adding none, 414). The call's exit is a part's own only for the last stage of the last
command, or of any command in a trailing `&&` run when the call exited 0, so `pytest … | tail` never
passes a failed pytest. Under a `set -o pipefail` the call sets itself, every stage is still read
as the last, but for a `! ` citation's earlier stage a non-zero exit, which a later stage may have
given (300), so a record written before 607 judges as it did. Several commands in a row pass only
when the call tells the exit of each; a last one known red is red whatever came before it.

A pipe's stage exits (607). In a per-command session, `command-run` runs a Bash call whose final
pipeline (its parts after the last separator that isn't `|`) has two stages or more with a capture
after it on its own last line (`capture_joiner()`), which writes the call's key
(`stage_key()`) and each stage's exit to a scratch file of the run's own; once the run ends,
`command-run` appends exactly one line to the session's stage file, that one, or the key alone
when the capture never wrote it (611 R5). `agent` pairs each key's lines with the calls of it
that reached `command-run`, by position, the k-th run taking the k-th line when that line agrees
with its exit (the last stage's, or the rightmost non-zero one) (`staged_calls()`, R6), and the
record keeps them as `Stages: <exit> …` on the line after the call's `Exit:`. They apply only to
a call holding no compound command (`if`, `for`, `{` and their kin, `COMPOUND_WORDS`), with an
exit for each of the final pipeline's stages, that pipeline known to have run last (the call's
first command, or after a `;`, or after `&&` in a call that exited 0) (`_final_stages()`). Then a
citation of one of its stages is judged by that stage's exit, and of several in a row, the whole
pipe or the whole call included, by the first of them, the producer's: a red `pytest` behind a
green `tail` is red, and one a closing `head` killed is 141. Where none were recorded (a key
alone: a capture stopped by errexit or `exit`, or never run; no line: a fallback session, a
capture skipped; an older record), the pipe's refusal says so, and where they were but don't
apply, that they don't tell for it, each saying to run the command unpiped. A cited row that spans
a `|` before the final pipeline, with no pipefail on for it, is told by neither, and refused the
same way (611 R3). A command before a `;`, a background run and a call the split keeps whole are
refused as ever.

A mending session (`mend`, `reask`, `land-mend`, `land-reask`) writes its reply over the one it
answers, so its run's header keeps that reply's citations as a digest (`citations_digest()`),
`Replaced: <digest>` after `Task:` (337), which every reader of calls skips.

Never-ran shapes (490 R1, R6). Each citation refused as never ran is a finding too
(`never_ran_findings()`): the citation and the calls its refusal names, as it quotes them, and its
shape (`_never_ran_shape()`), the first that holds of `inside` (a call whose commands the script
can't read holds its words, for an open quote or a heredoc it can't read, `_unread_run()`), `pipe`
(it holds a `|` and its text before the first `|` ran), `chain` (two or more commands with no `|`,
each of which ran, joined by `||` or led by `! `), `cd` (it starts with `cd`), `alike` (a call
starts with its first word, the refusal's `it ran …`) and `unseen`, in `factory.py`'s
`NEVER_RAN_SHAPES` order. A file read cited is none. `agent` writes each finding of a never-run
mend to `runs/never-ran.jsonl`, for the retrospective; nothing in a run reads it.

Quoted words (477). A command holding a `$'…'` word or a non-ASCII space keys by its words as
the shell reads them (`_command_words()`): a `$'…'` word by its value, bash's ANSI-C escapes
decoded and written back in one form, so a citation of `$'\\u00a0'` names the call the harness
recorded with the character itself, and the reverse; a non-ASCII space inside quotes is part of
its word, never a break. Runs of ASCII whitespace still collapse, and any other command, or one
with a quote left open, keys as ever. A refusal shows each non-ASCII space as its escape
(`_shown()`).

Multi-line citations (263). A citation whose quote or heredoc is still open at a line's end, or
whose line ends in `\\`, reads on through the lines after it, as the shell would. The lines after a
heredoc's closing one are output: a citation read that far is the first commands of the call that
ran it.

Negation (255). A citation led by `! ` expects the command after it to exit non-zero, run bare or
negated, so a check that something is gone passes when nothing matches and fails while a match
remains; one never run still fails.

No record, no judgement (280). A reply with no record the script can trust (none there, one it
didn't write, or one whose latest run couldn't be written, which `agent` notes in
`runs/unrecorded`, `UNRECORDED`, vouched in the records ledger, and a note it doesn't vouch for a
stop for every reply, 298) is never judged on its own lines: its evidence is one problem naming
the record.

The refusals' words (`EVIDENCE_NO_SECTION`, `CITED_NEVER_RAN` and their kin) live here once;
`factory.py`'s `mend_causes()` reads them back as each mend's cause (290).

The line with `factory.py`. This module is loaded by path and bound to a live view of `factory.py`'s
names as `factory`, reading none while it loads. It runs no process: of `factory.py` it reaches the
records ledger (`vouched()`, `_vouch()`), `_placeholders()` and `_own_folder()` alone, so each stays
one implementation there. The mend, its prompts and its causes stay in `factory.py`.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import re
import shlex
from pathlib import Path

# `factory.py`'s own names, bound by its loader to a live view of them: never read while loading.
factory = None


# What a builder report and a behaviour check end with: the builder's, each command its claims
# rest on (`$ <command>`), checked against the session's own record of it (`evidence_problems()`,
# 244), never against the reply's own `exit:` lines; the behaviour check's, prose, its record
# alone judged (563). With no record the script can trust, either reply is a stop naming the
# record (280).
EVIDENCE = "## Evidence"
# An `exit: <n>` line, as an echoed exit prints it (`ECHO_EXIT_RE`): a note may follow the code
# after a space, and an `exit:` with no code is no exit (232). No prompt asks for one any more, but
# `session_calls()` still reads a session's own echoed exit by it: without it, `X; echo "exit: $?"`
# reads exit 0 whatever `X` did (305).
EXIT_RE = re.compile(r"^\s*exit:\s*(-?\d+)(?:\s.*)?$")
# The reviewers whose replies owe evidence too: the ones that run the change.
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
    "`PowerShell`) it ran, its "
    "exit and its output's last lines. A builder's or a resolver's reply cites commands in its "
    "`## Evidence`, and the script checks each against this record's last run of it; a behaviour "
    "reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it "
    "didn't write."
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
    root: Path,
    folder: Path,
    target: Path,
    session: str,
    task: str,
    calls: list[dict] | None,
    replaced: str | None = None,
) -> dict:
    """`write_evidence_record()` for one agent run, as `agent` reports it: the record's path, or
    why there is none, never raising. Either way `UNRECORDED` is told (`_note_unrecorded()`).
    `replaced` is the digest of the reply this run wrote over (`citations_digest()`, 337 R6)."""
    problem = "the session gave no stream to read its calls from"
    if calls is not None:
        try:
            path = write_evidence_record(root, folder, target, session, task, calls, replaced)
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


def evidence_run_text(
    k: int, session: str, task: str, calls: list[dict], replaced: str | None = None
) -> str:
    """Run `k`'s section of an evidence record: the session, the task, the digest of the reply
    it wrote over when it has one (`Replaced:`, 337 R6), and each call's command, its exit
    (`Exit: none (<why>)` when it has none), its stage exits when it has them (`Stages:`, 607 R6)
    and its output's last `EVIDENCE_TAIL` lines, each cut at `EVIDENCE_WIDTH` characters."""
    lines = [f"## Run {k}", "", f"Session: {session}", f"Task: {task}"]
    lines += [f"{REPLACED}{replaced}", ""] if replaced else [""]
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
    call with no `Stages:` line, every call of a record written before 607 included."""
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


# A run's header line naming the reply it wrote over by its citations' digest (337 R6): written
# only by a mending task over a reply that had `## Evidence`. `read_evidence_record()` skips it, as
# every line before a run's first call.
REPLACED = "Replaced: "


def citations_digest(cited: list[str]) -> str:
    """The digest a reply's citations are known by (337 R6): the first 16 hex characters of a
    sha256 over the distinct words of each (`_command_words()`), sorted and newline-joined, so
    order, repeats and runs of whitespace aside, the same citations give the same digest."""
    keys = sorted({" ".join(_command_words(command)) for command in cited})
    return hashlib.sha256("\n".join(keys).encode("utf-8")).hexdigest()[:16]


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


BACKSLASHES_RE = re.compile(r"\\+")


def _unescaped(text: str) -> str:
    """`text` with each run of backslashes as one (550 R6): Markdown's escaping doubles them."""
    return BACKSLASHES_RE.sub(r"\\", text)


def _command_key(command: str) -> str:
    """A command as a citation matches it: runs of whitespace collapsed, an echoed exit
    (`ECHO_EXIT_RE`) dropped, so a citation with or without it names the same call (R3, R8), any
    credential redacted as the record redacts it, and each run of backslashes one (`_unescaped()`).
    Its words are `_command_words()`'s (477)."""
    return _unescaped(" ".join(_command_words(command)))


# The whitespace `str.split()` breaks on that is ASCII (477): the runs a key collapses, inside
# quotes too. Any other (a non-breaking space) is part of its word inside quotes.
ASCII_SPACE = " \t\n\r\x0b\x0c\x1c\x1d\x1e\x1f"
ASCII_SPACE_RE = re.compile(f"[{re.escape(ASCII_SPACE)}]+")


def _command_words(command: str) -> list[str]:
    """`_command_key()`'s words of `command` (477): with no `$'` and no non-ASCII space in it,
    `str.split()`'s, as ever; else quotes read as the shell reads them (`_quoted_words()`), a
    `$'…'` word by its value and a quoted non-ASCII space part of its word. An open quote reads
    as `str.split()` reads it."""
    text = ECHO_EXIT_RE.sub("", _redacted(command))
    if "$'" not in text and not any(c.isspace() and c not in ASCII_SPACE for c in text):
        return text.split()
    words = _quoted_words(text)
    return text.split() if words is None else words


def _quoted_words(text: str) -> list[str] | None:
    """`text`'s words, quotes kept whole (477): outside them any whitespace a break, as
    `str.split()` makes it; inside `'…'` and `"…"` runs of ASCII whitespace one space and any other
    kept; a `$'…'` word decoded by bash's ANSI-C rules (`_ansi_c()`) and written back in one form
    (`_ansi_c_word()`), so its escape and its character key alike. None when a quote stays open."""
    words: list[str] = []
    word: list[str] = []
    i, n = 0, len(text)
    while i < n:
        ch = text[i]
        if ch.isspace():
            if word:
                words.append("".join(word))
                word.clear()
            i += 1
            continue
        if ch == "\\":
            end = i + (2 if i + 1 < n and not text[i + 1].isspace() else 1)
            word.append(text[i:end])
            i = end
            continue
        if ch not in "'\"" and not text.startswith("$'", i):
            word.append(ch)
            i += 1
            continue
        ansi = ch == "$"
        j = i + 1 + ansi
        close = "'" if ansi or ch == "'" else '"'
        escapes = ansi or close == '"'
        while j < n and text[j] != close:
            j += 2 if escapes and text[j] == "\\" else 1
        if j >= n:
            return None
        body = text[i + 1 + ansi : j]
        if ansi:
            word.append(_ansi_c_word(_ansi_c(body)))
        else:
            word.append(f"{close}{ASCII_SPACE_RE.sub(' ', body)}{close}")
        i = j + 1
    if word:
        words.append("".join(word))
    return words


# Bash's one-character ANSI-C escapes (477), each to its byte.
ANSI_C_ESCAPES = {
    "a": 7, "b": 8, "e": 27, "E": 27, "f": 12, "n": 10, "r": 13, "t": 9, "v": 11, "\\": 92,
    "'": 39, '"': 34, "?": 63,
}  # fmt: skip
# The rest, each a letter and its digits: octal (one to three), `\xHH`, `\uHHHH`, `\UHHHHHHHH`.
ANSI_C_NUMBER_RE = re.compile(
    r"([0-7]{1,3})|x([0-9A-Fa-f]{1,2})|u([0-9A-Fa-f]{1,4})|U([0-9A-Fa-f]{1,8})"
)


def _ansi_c(body: str) -> bytes:
    """The bytes bash makes of a `$'…'` word's `body` (477): each escape bash reads decoded (the
    one-character ones, `ANSI_C_ESCAPES`; octal, `\\xHH`, `\\uHHHH`, `\\UHHHHHHHH`; `\\cX`, the
    control character), a `\\u` or `\\U` as UTF-8, and any other backslash kept with the character
    after it, as bash keeps it."""
    out = bytearray()
    i, n = 0, len(body)
    while i < n:
        ch = body[i]
        if ch != "\\" or i + 1 == n:
            out += ch.encode("utf-8", "surrogatepass")
            i += 1
            continue
        e = body[i + 1]
        m = ANSI_C_NUMBER_RE.match(body, i + 1)
        if e in ANSI_C_ESCAPES:
            out.append(ANSI_C_ESCAPES[e])
            i += 2
        elif m and (m.group(1) or m.group(2)):
            out.append(int(m.group(1), 8) & 0xFF if m.group(1) else int(m.group(2), 16))
            i = m.end()
        elif m and int(m.group(3) or m.group(4), 16) <= 0x10FFFF:
            out += chr(int(m.group(3) or m.group(4), 16)).encode("utf-8", "surrogatepass")
            i = m.end()
        elif e == "c" and i + 2 < n:
            out.append(ord(body[i + 2]) & 0x1F)
            i += 3
        else:
            out += body[i : i + 2].encode("utf-8", "surrogatepass")
            i += 2
    return bytes(out)


def _ansi_c_word(value: bytes) -> str:
    """`value` as one `$'…'` word (477), the one form every spelling of it keys as: runs of ASCII
    whitespace one space, as everywhere in a key; a printable character itself, `\\` and `'`
    escaped; any other character as `\\uHHHH` or `\\UHHHHHHHH`, a non-ASCII space included; a
    byte that is no UTF-8 as `\\xHH`."""
    out = []
    for ch in ASCII_SPACE_RE.sub(" ", value.decode("utf-8", "surrogateescape")):
        o = ord(ch)
        if 0xDC80 <= o <= 0xDCFF:
            out.append(f"\\x{o - 0xDC00:02x}")
        elif ch in "\\'":
            out.append(f"\\{ch}")
        elif ch == " " or (ch.isprintable() and not ch.isspace()):
            out.append(ch)
        else:
            out.append(f"\\u{o:04x}" if o <= 0xFFFF else f"\\U{o:08x}")
    return f"$'{''.join(out)}'"


def _shown(text: str) -> str:
    """`text` as a refusal quotes it (477): runs of ASCII whitespace one space, as ever, and each
    other space shown as its `\\uHHHH` escape, so the reader sees what the session ran."""
    spaced = ASCII_SPACE_RE.sub(" ", text).strip(ASCII_SPACE)
    return "".join(f"\\u{ord(c):04x}" if c.isspace() and c != " " else c for c in spaced)


# The main checkout's root as `factory._placeholders()` writes it, where no worktree's place under
# it follows: the one mark a citation may write for this change's own worktree too (300).
# `factory.py`'s `CLONE_MARK`, pinned by `tests/test_modules.py`.
BARE_CLONE = "<path-to-clone>"
BARE_CLONE_RE = re.compile(rf"{re.escape(BARE_CLONE)}(?!/\.claude/worktrees/)")


def _cloned(text: str, name: str) -> list[str]:
    """The commands citation `text` names a run by (300): itself, and, when it writes a bare
    `<path-to-clone>` (`BARE_CLONE_RE`), the same with each written as change `name`'s own
    worktree, `<path-to-clone>/.claude/worktrees/<name>`. One way only: a citation that spells
    out a worktree names only that worktree's runs, and another change's worktree is never its."""
    own = BARE_CLONE_RE.sub(f"{BARE_CLONE}/.claude/worktrees/{name}", text)
    return list(dict.fromkeys((text, own)))


HEREDOC_RE = re.compile(r"<<(-?)\s*(['\"]?)([A-Za-z_][\w.-]*)\2")
# What opens an ANSI-C quote outside any other (481): inside it, as `_quoted_words()` reads it
# (477), a `\\` escapes the character after it and a `'` alone closes it. `_split()` and
# `_still_open()` keep it as their quote `$`.
ANSI_C_OPEN = "$'"


def _still_open(command: str) -> bool:
    """Whether `command`, read so far, goes on past its last line, as the shell would read it
    (263): a `\\` ending it, a `'`, `"` or `$'` quote not yet closed, by the quote rules
    `command_parts()` applies (`$'…'` by ANSI-C's, 481), or an unquoted `<<WORD` heredoc whose
    body no line `WORD` has ended yet (any indentation of that line allowed, since a reply may
    indent its citation)."""
    quote, ends = "", []
    for line in command.split("\n"):
        if ends:
            if line.strip() == ends[0]:
                ends.pop(0)
            continue
        i, n = 0, len(line)
        while i < n:
            ch = line[i]
            if quote == "'":
                quote = "" if ch == "'" else quote
            elif ch == "\\":
                i += 1
            elif quote == "$":
                quote = "" if ch == "'" else quote
            elif quote == '"':
                quote = "" if ch == '"' else quote
            elif ch in "'\"":
                quote = ch
            elif line.startswith(ANSI_C_OPEN, i):
                quote, i = "$", i + 1
            elif line.startswith("<<<", i):
                i += 2
            elif m := HEREDOC_RE.match(line, i):
                ends.append(m.group(3))
                i = m.end() - 1
            elif ch == "#" and (i == 0 or line[i - 1].isspace()):
                break
            i += 1
    return bool(quote or ends or command.rstrip(" \t").endswith("\\"))


def cited_commands(text: str) -> list[str] | None:
    """The commands a reply's `## Evidence` cites, in order, each once: every `$ <command>` line
    from the heading to the next `## ` heading outside a fence, or the reply's end, read on
    through the lines after it while it is still open (`_still_open()`: a `\\` at its end, a
    quote or a heredoc not yet closed, 263). The lines after that are output, never read. None
    when the reply has no `## Evidence`."""
    lines = _lines(text)
    stripped = [line.strip() for line in lines]
    if EVIDENCE not in stripped:
        return None
    cited: list[str] = []
    fence, going_on = None, False
    for line in lines[stripped.index(EVIDENCE) + 1 :]:
        s = line.strip()
        if going_on:
            cited[-1] += "\n" + line
            going_on = _still_open(cited[-1])
        elif s.startswith(("```", "~~~")):
            fence = None if fence and s.startswith(fence) else (fence or s[:3])
        elif fence is None and line.startswith("## "):
            break
        elif s.startswith("$ "):
            cited.append(s[2:])
            going_on = _still_open(cited[-1])
    return list(dict.fromkeys(command for command in cited if command.strip()))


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


# Why `command_parts()` kept a call whole (473), named by `CITED_UNSPLIT`'s refusal.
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


def _pipefail(parts: list[tuple[str, str]], before: int) -> bool:
    """Whether `set -o pipefail` (`-euo pipefail` and the like) is on for part `before` of a
    call (263): set by a part ahead of it that runs whatever came before (every separator up to
    it `;`, or none) and isn't piped itself, and not turned off (`+o pipefail`) since."""
    on = False
    for j in range(before):
        if any(sep not in ("", ";") for sep, _ in parts[1 : j + 1]):
            break
        words = parts[j][1].split()
        if words[:1] != ["set"] or (j + 1 < len(parts) and parts[j + 1][0] == "|"):
            continue
        for flag, word in zip(words, words[1:], strict=False):
            if word == "pipefail" and flag[:1] in "-+" and flag.endswith("o"):
                on = flag[0] == "-"
    return on


def _piped(parts: list[tuple[str, str]], i: int) -> bool:
    """Whether part `i` is a pipeline's earlier stage, piped into the next, with no
    `set -o pipefail` on for it (`_pipefail()`), so the call's exit never tells its own (263)."""
    if i + 1 >= len(parts) or parts[i + 1][0] != "|":
        return False
    while i and parts[i][0] == "|":
        i -= 1
    return not _pipefail(parts, i)


def _part_exit(
    parts: list[tuple[str, str]], i: int, exit: int, negated: bool = False
) -> int | None:
    """Part `i`'s own exit, when a call of `parts` that exited `exit` tells it (249): the last
    stage of the last command, that command after a `;` or first, has the call's exit; the last
    stage of any command in the `&&` run after the last `;` or `||` exited 0 when the call did.
    Under `set -o pipefail` (`_pipefail()`, 263), every stage of a pipeline is read as its last,
    but for a `negated` citation's earlier stage a non-zero exit, which a later stage may have
    given (300). None for any other part: a pipeline's earlier stage, or a command whose exit was
    masked."""
    seps = [sep for sep, _ in parts]
    first = i
    while first and seps[first] == "|":
        first -= 1
    earlier = i + 1 < len(parts) and seps[i + 1] == "|"
    if _piped(parts, i) or (negated and earlier and exit):
        return None
    while i + 1 < len(parts) and seps[i + 1] == "|":
        i += 1
    after = [sep for sep in seps[i + 1 :] if sep != "|"]
    if not after and seps[first] in ("", ";"):
        return exit
    if exit == 0 and seps[first] in ("", ";", "&&") and all(sep == "&&" for sep in after):
        return 0
    return None


NEGATED = "! "
# How a citation's run was found: the call; whether the call is the citation, not only a holder of
# it; the citation's own exit as the call tells it, None when it doesn't; whether a pipe hides it
# (`_piped()`); and whether the citation expects it non-zero.
Run = tuple[dict, bool, "int | None", bool, bool]


def _keys(text: str) -> set[str]:
    """The keys command `text` of a call is matched by: its own, and that without a `2>&1`, which
    only merges its output."""
    words = _command_words(text)
    return {_unescaped(" ".join(words)), _unescaped(" ".join(w for w in words if w != "2>&1"))}


def _rows(parts: list[tuple[str, str]], cited: list[tuple[str, str]]) -> list[int]:
    """Where `cited`, a citation's parts, ends in a call's `parts`, the last place first: the same
    commands in a row, the same separators between them (550 R1)."""
    want, seps = [_command_key(text) for _, text in cited], [sep for sep, _ in cited[1:]]
    held = [_keys(text) for _, text in parts]
    n = len(cited)
    return [
        first + n - 1
        for first in reversed(range(len(parts) - n + 1))
        if n
        and [sep for sep, _ in parts[first + 1 : first + n]] == seps
        and all(key in keys for key, keys in zip(want, held[first:], strict=False))
    ]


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


def _final_stages(parts: list[tuple[str, str]], call: dict) -> tuple[int, list[int]] | None:
    """Where the final pipeline of a call of `parts` starts, and its stage exits, when the call's
    recorded `stages` (607 R6) are that pipeline's (R7): the call holds no compound command
    (`COMPOUND_WORDS`), there is a stage exit for each of the pipeline's stages, and the pipeline
    is known to have run last, being the call's first command or after a `;`, or after `&&` in a
    call that exited 0. None otherwise: the call is judged as one with none."""
    stages, exit = call.get("stages"), call["exit"]
    if not stages or exit is None:
        return None
    first = _final_start(parts)
    if _compound(parts) or len(parts) - first != len(stages):
        return None
    sep = parts[first][0]
    return (first, stages) if sep in ("", ";") or (sep == "&&" and exit == 0) else None


def _run_in(call: dict, text: str, flip: bool) -> Run | None:
    """How `call` ran citation `text` as written (550 R1): it is that command, or, split into its
    parts (`command_parts()`, an echoed exit dropped first), holds it as one or several in a row.
    Several take the exit of the last (`_part_exit()`, `flip` for a `! ` citation's bare command,
    300), told as what was expected only when the call tells the exit of each (550 R7), since one
    before it may have failed or never run; the latest place whose exit is told wins (263). Where
    the call's stage exits apply (`_final_stages()`, 607 R7), a row ending in its final pipeline
    takes the exit of its first stage there, the whole call that pipeline's first stage's. A row
    spanning a `|` before the final pipeline, with no pipefail on for it (`_piped()`), is untold
    and piped, whatever the call's exit or stage exits (611 R3). None when it ran no such
    command."""
    ran, cited = (ECHO_EXIT_RE.sub("", t) for t in (call["command"], text))
    parts = command_parts(ran)
    final = _final_stages(parts, call)
    whole = call["exit"] if final is None else final[1][0]
    if _command_key(ran) == _command_key(cited):
        return call, True, whole, False, flip
    wanted = command_parts(cited)
    untold = None
    first = _final_start(parts)
    for last in _rows(parts, wanted):
        if len(wanted) == len(parts):
            return call, True, whole, False, flip
        start = last - len(wanted) + 1
        if any(parts[j + 1][0] == "|" and j + 1 < first and _piped(parts, j)
               for j in range(start, last)):  # fmt: skip
            # A pipe before the final pipeline: its producer's exit is never told, by the call's
            # exit (its last stage's) or by stage exits, which are the final pipeline's (611 R3).
            untold = untold or (call, False, None, True, flip)
            continue
        row = [j for j in range(start, last) if parts[j + 1][0] != "|"]
        exit = call["exit"]
        told = [None if exit is None else _part_exit(parts, j, exit, flip) for j in [*row, last]]
        staged = final is not None and last >= final[0]
        if staged:
            told[-1] = final[1][max(start, final[0]) - final[0]]
        known = told[-1]
        if known is not None and (None not in told or _flipped(known, flip)):
            return call, False, known, False, flip
        untold = untold or (call, False, None, not staged and _piped(parts, last), flip)
    return untold


def _named(text: str, name: str) -> list[tuple[str, bool]]:
    """The commands citation `text` names a run by, each with whether its run is expected non-zero:
    itself, and, led by `NEGATED`, the command after it (255), a bare `<path-to-clone>` in either
    standing for change `name`'s own worktree too (`_cloned()`, 300)."""
    text = text.strip()
    bare = _cloned(text.removeprefix(NEGATED).strip(), name) if text.startswith(NEGATED) else []
    return [(t, False) for t in _cloned(text, name)] + [(t, True) for t in bare]


def _expected_run(calls: list[dict], text: str, name: str) -> Run | None:
    """The run of citation `text` in the latest of `calls` that ran it as written (255, 263, 550
    R1), whole or as commands in a row, whether or not that call tells its exit (611 R1): an
    earlier run, green or red, never judges a citation a later call ran, so a later untold pipe or
    masked run is refused even after a green one. Within that call, a form whose exit is told
    (`_named()`'s, a `! ` citation's bare command included) wins over one whose isn't. None when
    no call did."""
    named = _named(text, name)
    for call in reversed(calls):
        untold = None
        for form, flip in named:
            run = _run_in(call, form, flip)
            if run and (run[1] or run[2] is not None):
                return run
            untold = untold or run
        if untold:
            return untold
    return None


# A citation's leading `cd <dir>` (550 R2), `<dir>` one word however it is quoted.
LEADING_CD_RE = re.compile(
    r"""\A(! )?\s*cd\s+(?:"[^"]*"|'[^']*'|\\.|[^\s;&|"'\\])+[ \t]*(?:&&|;|\n)\s*(?=[^\s;&|])"""
)


def _bare_cd(text: str) -> list[str]:
    """Citation `text`, and it without its leading `cd <dir>` (550 R2), a `! ` before it kept: each
    as it is written, then with each run of backslashes one (`_unescaped()`, R6), since a doubled
    `\\;` splits where its command didn't."""
    texts = (text.strip(), _unescaped(text.strip()))
    return list(dict.fromkeys([*texts, *(LEADING_CD_RE.sub(r"\1", t, count=1) for t in texts)]))


def _chain(text: str) -> list[str]:
    """Citation `text`'s commands when it joins two or more by `&&`, `;` or a newline (550 R4), a
    pipeline one of them, an echoed exit dropped; empty for any other, one led by `! `, which
    negates its first alone, included."""
    parts = (_nested(ECHO_EXIT_RE.sub("", text)) or [[]])[-1]
    if text.startswith(NEGATED) or not {sep for sep, _ in parts} <= {"", "&&", ";", "|"}:
        return []
    units: list[str] = []
    for sep, part in parts:
        if sep != "|":
            units.append(part)
            continue
        # A heredoc's body follows the whole line that opens it, never the stage alone.
        line, newline, body = units[-1].partition("\n")
        opens = bool(HEREDOC_RE.search(line))
        units[-1] = f"{line} | {part}{newline}{body}" if opens else f"{units[-1]} | {part}"
    return units if len(units) > 1 else []


def _found(calls: list[dict], refused: list[dict], text: str, name: str) -> list[tuple[str, Run]]:
    """The runs citation `text` is judged by, each `(command, run)`, by the first reading that
    finds one: as written (550 R1, R3); without its leading `cd <dir>` (R2); as the commands of its
    chain, each of which ran (R4). `command` is `""` but for a chain's. A call of `refused` is a
    run only where none of `calls` is."""

    def run(command: str) -> Run | None:
        return _expected_run(calls, command, name) or _expected_run(refused, command, name)

    forms = _bare_cd(text)
    for form in forms:
        if one := run(form):
            return [("", one)]
    for form in forms:
        commands = [] if LEADING_CD_RE.match(form) else _chain(form)
        runs = [run(command) for command in commands]
        if commands and all(runs):
            return list(zip(commands, runs, strict=True))
    return []


def _flipped(exit: int, flip: bool) -> str | None:
    """What's wrong with a run that exited `exit`, `flip` when its citation expects non-zero
    (`_expected_run()`): None when it did what was expected."""
    if flip:
        return None if exit else f"{CITED_RED_RUN} 0, where `!` expects a non-zero exit"
    return f"{CITED_RED_RUN} {exit}" if exit else None


# The words each evidence problem is said in (`evidence_problems()`), which `mend_causes()` reads
# back as its cause (290): each wording lives here once.
EVIDENCE_NO_SECTION = f"has no `{EVIDENCE}` section"
EVIDENCE_CITES_NOTHING = f"`{EVIDENCE}` cites no command"
EVIDENCE_NO_RECORD = "evidence record"
CITED_NEVER_RAN = "the session never ran it"
CITED_NO_EXIT = "its last run has no exit"
CITED_PART_RUN = "it ran only as part of"
CITED_RED_RUN = "its last run exited"
CITED_REFUSED = "the harness refused every run of it before it started"
# A plain citation of a call a hook refused whole (402, `_hook_refused()`).
CITED_HOOK_REFUSED = "a hook refused its last run before it started"
# A never-ran citation inside a call the script can't read (473, `_unread_run()`): said after
# `CITED_NEVER_RAN`'s words, so its mend's cause stays `never-run`, with the reason.
CITED_UNSPLIT = "which the script can't split into its commands"
# A behaviour check whose record's latest run holds no call that started and gave an exit (563):
# its one evidence problem, since its citations are never read.
RAN_NOTHING = "its session ran no command"


# The harness's words for a Bash call it refused before the command started (322 R1), each the
# start of the call's `why` as a record writes it: an auto mode classifier's denial
# (`tests/fixtures/stream-bash-calls.jsonl`) and its no-verdict for a call sent beside others
# (2026-12-08-19). Only these: an unknown wording stays a run with no exit (`CITED_NO_EXIT`).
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
    Such a call is no run for judging."""
    why = call["why"] or ""
    return call["exit"] is None and why.startswith((*REFUSED_BEFORE_RUN, NOT_EXECUTED))


# Claude Code's words for a shell call a `PreToolUse` hook refused before it started (402): the
# error result's first line, whether the hook denied by its JSON (`permissionDecision: deny`,
# `tests/fixtures/stream-hook-refusal.jsonl`) or by exiting 2 (`[<hook>]: <stderr>` after it).
# A record writes it as the call's `why`, so a record from before 402 reads the same.
HOOK_REFUSED_RE = re.compile(r"^PreToolUse:(?:Bash|PowerShell) hook error: ")


def _hook_refused(call: dict) -> bool:
    """Whether a `PreToolUse` hook refused `call` before its command started (402): no exit, and
    a `why` in the hook's words (`HOOK_REFUSED_RE`). Unlike `_refused()`'s, such a call is the
    run a citation is judged by: a `! ` citation of it passes, a plain one is a problem."""
    return call["exit"] is None and bool(HOOK_REFUSED_RE.match(call["why"] or ""))


FILE_READERS = ("cat", "head", "tail")
READ_NOT_RUN = (
    "if you read it with Read, it is no command: cite what you ran, or name the file in prose"
)


def _reads_a_file(command: str) -> bool:
    """Whether `command` is one `cat`, `head`, `tail` or `sed -n` of a file, alone: the shape a
    file read with the Read tool takes when it is cited as if it ran (278)."""
    if len(command_parts(command)) != 1:
        return False
    try:
        words = shlex.split(command)
    except ValueError:
        return False
    if not words or (words[0] not in FILE_READERS and words[:2] != ["sed", "-n"]):
        return False
    operands = [w for w in words[1:] if not w.startswith("-") and not w.isdigit()]
    return len(operands) > (words[0] == "sed")


SEPARATOR_RE = re.compile(r"&&|\|\||\|&|[|&;\n]")


def _nested(command: str) -> list[list[tuple[str, str]]] | None:
    """Every command in a call, one `_split()` keeps whole included, as `command_parts()` gives a
    call's (550 R5): a list of parts for each `$(…)`, backtick, `( … )` and `<( … )` in it, then,
    last, the call's own. Quoted text, a comment, a heredoc's body and a parenthesis inside a word
    (an array's, a function's) hold none. None when the script can't tell a command from text: a
    quote or a bracket left open, or a heredoc it can't read."""
    levels: list[list[tuple[str, str]]] = []
    pending: list[tuple[str, bool, bool]] = []
    opener: tuple[dict, int] | None = None

    def level(start: int, closer: str, runs: bool = True) -> dict:
        return {"start": start, "closer": closer, "runs": runs, "quote": "", "sep": "", "parts": []}

    def cut(end: int, sep: str = "") -> None:
        # An empty command (a blank line, one a comment took) leaves the separator before it.
        if text := command[top["start"] : end].strip():
            top["parts"].append((top["sep"], text))
            top["sep"] = sep
        top["start"] = end + len(sep)

    def close(end: int) -> None:
        cut(end)
        levels.extend([top["parts"]] if top["runs"] else [])
        stack.pop()

    stack, i, n = [level(0, "")], 0, len(command)
    while i < n:
        top, ch = stack[-1], command[i]
        quote, before = top["quote"], command[i - 1 : i]
        if quote == "'" or (quote == "$" and ch != "\\"):
            top["quote"] = "" if ch == "'" else quote
        elif ch == "\\":
            i += 1
        elif ch == "`" and top["closer"] == "`" and not quote:
            close(i)
        elif ch == "`" or command.startswith("$(", i):
            i += ch == "$"
            stack.append(level(i + 1, "`" if ch == "`" else ")", command[i : i + 2] != "(("))
        elif quote:
            top["quote"] = "" if ch == quote else quote
        elif ch in "'\"" or command.startswith(ANSI_C_OPEN, i):
            top["quote"] = ch
            i += ch == "$"
        elif ch == "(":
            starts = top["runs"] and not command[top["start"] : i].strip()
            stack.append(level(i + 1, ")", starts or before in ("<", ">")))
        elif ch == ")":
            if top["closer"] != ")":
                return None
            close(i)
        elif command.startswith("<<<", i):
            i += 2
        elif command.startswith("<<", i):
            if not (m := HEREDOC_RE.match(command, i)) or "\n" in m.group(0):
                return None
            if pending and opener != (top, len(top["parts"])):
                return None
            pending.append((m.group(3), m.group(1) == "-", bool(m.group(2))))
            opener, i = (top, len(top["parts"])), m.end()
            continue
        elif ch == "\n" and pending:
            end = _heredoc_end(command, i + 1, pending)
            if end is None or opener[0] is not top:
                return None
            pending.clear()
            # The body is the text of the command that opens it, never of one after it on its line.
            if (k := opener[1]) < len(top["parts"]):
                cut(i, ";")
                top["parts"][k] = (top["parts"][k][0], top["parts"][k][1] + command[i:end])
                top["start"] = end
            i = end
            continue
        elif ch == "#" and (i == top["start"] or before.isspace()):
            cut(i, ";")
            i = command.find("\n", i) if "\n" in command[i:] else n
            top["start"] = i
            continue
        elif ch == "&" and (command[i + 1 : i + 2] == ">" or before in ("<", ">")):
            pass
        elif m := SEPARATOR_RE.match(command, i):
            cut(i, m.group(0).replace("\n", ";"))
            i = m.end() - 1
        i += 1
    top = stack[-1]
    if len(stack) > 1 or top["quote"] or pending:
        return None
    close(n)
    return levels


def _inside_run(calls: list[dict], text: str, name: str) -> Run | None:
    """The latest of `calls` that `_split()` kept whole and that holds citation `text` at a
    command's place (`_nested()`, 550 R5), its exit untold, or None: read for a citation no other
    reading finds, with its leading `cd <dir>` or without."""
    forms = dict.fromkeys(f for t in _bare_cd(text) for f in _named(t, name))
    wanted = [((_nested(form) or [command_parts(form)])[-1], flip) for form, flip in forms]
    for call in reversed(calls):
        ran = ECHO_EXIT_RE.sub("", call["command"])
        if _split(ran)[1]:
            for level in _nested(ran) or ():
                for cited, flip in wanted:
                    if _rows(level, cited):
                        return call, False, None, False, flip
    return None


# A citation's whole-word edges inside a call's text (473): its start or end, whitespace, or a
# character that ends a word in the shell (a separator, a parenthesis, a backtick, a quote).
WORD_EDGE = r"\s;&|()`'\"<>"


def _unread_run(calls: list[dict], text: str, name: str) -> tuple[dict, str] | None:
    """The latest of `calls` the script can't read the commands of (`_nested()`) whose text holds
    citation `text`, a `! ` citation's bare command, as a whole-word run (473): `(call, reason)`.
    Read only for a citation no call ran, to say why: it never makes one pass."""
    found = [
        re.compile(rf"(?<![^{WORD_EDGE}]){re.escape(_command_key(t))}(?![^{WORD_EDGE}])")
        for t in _cloned(text.removeprefix(NEGATED).strip(), name)
    ]
    for call in reversed(calls):
        ran = ECHO_EXIT_RE.sub("", call["command"])
        reason = _split(ran)[1]
        if reason and _nested(ran) is None and any(f.search(_command_key(ran)) for f in found):
            return call, reason
    return None


def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    """What's wrong with the evidence of the reply at `reply`, by `role` (244 R7): each problem's
    words, as `_judged()`, the one judge, says them."""
    return [item["text"] for item in _judged(root, folder, reply, role)]


def never_ran_findings(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
    """Each citation of the reply at `reply` that `_judged()` refused as never ran (490 R1, R5),
    as `{"cited", "shape", "named"}`: the citation and the calls its refusal names, as the refusal
    quotes them, and its shape (`_never_ran_shape()`). None for a file read cited (`read-cited`),
    whose refusal says other words."""
    return [item["never_ran"] for item in _judged(root, folder, reply, role) if item["never_ran"]]


# A never-ran citation's shapes (490 R6), the first that holds: `factory.py`'s
# `NEVER_RAN_SHAPES`, in its order, pinned by `tests/test_evidence_record.py`.
SHAPE_INSIDE = "inside"
SHAPE_PIPE = "pipe"
SHAPE_CHAIN = "chain"
SHAPE_CD = "cd"
SHAPE_ALIKE = "alike"
SHAPE_UNSEEN = "unseen"


def _never_ran_shape(calls: list[dict], text: str, name: str, inside: bool) -> str:
    """The shape of citation `text`, which `calls` never ran (490 R6), the first that holds:
    `inside` (`inside`, a call the script can't read held it), `pipe` (it holds a `|` stage and its
    text before the first `|` ran), `chain` (two or more commands, no `|`, each of which ran), `cd`
    (it starts with `cd`), `alike` (a call starts with its first word, as the refusal's `it ran …`
    names them), else `unseen`. A `2>&1`, which only merges output, is left out of either. Pure."""

    def ran(command: str) -> bool:
        merged = " ".join(w for w in _command_words(command) if w != "2>&1")
        return any(_found(calls, [], c, name) for c in (command, merged))

    if inside:
        return SHAPE_INSIDE
    bare = text.removeprefix(NEGATED)
    parts, reason = _split(bare)
    seps = [sep for sep, _ in parts]
    if reason is None and "|" in seps:
        before = parts[0][1] + "".join(f" {s} {t}" for s, t in parts[1 : seps.index("|")])
        if ran(before):
            return SHAPE_PIPE
    elif reason is None and len(parts) > 1:
        if all(ran(part) for _, part in parts):
            return SHAPE_CHAIN
    first = bare.split()[:1]
    if first == ["cd"]:
        return SHAPE_CD
    if any(_command_key(c["command"]).removeprefix(NEGATED).split()[:1] == first for c in calls):
        return SHAPE_ALIKE
    return SHAPE_UNSEEN


def _wrong(text: str, run: Run) -> str | None:
    """What's wrong with `run`, the run citation `text` of a reply is judged by, in the words after
    its `` `<citation>`: ``; None when it did what was expected."""
    call, whole, known, piped, flip = run
    why, shown = call["why"], _shown(call["command"])
    if _refused(call):
        return (f"{CITED_REFUSED} ({why}): run it again in a response of its own, with no other "
                "call beside it")  # fmt: skip
    if _hook_refused(call):
        # Only a call refused whole is a refusal of the citation, and the run of a `! ` one, which
        # claims it doesn't run (402).
        if not whole:
            return f"{CITED_HOOK_REFUSED} ({why}), as part of `{shown}`: run it on its own"
        if text.startswith(NEGATED):
            return None
        return (f"{CITED_HOOK_REFUSED} ({why}): cite it led by `! ` if your claim is that it "
                "doesn't run, else cite a run that started")  # fmt: skip
    if call["exit"] is None:
        return f"{CITED_NO_EXIT} ({why})"
    if known is not None:
        return _flipped(known, flip)
    if piped:
        # Its stage exits would have told (607 R9); `set -o pipefail` is no longer offered, since
        # it reads a later stage's failure as the cited one's. Recorded but declined
        # (`_final_stages()`), they don't tell for it (F8).
        told = "weren't recorded" if not call.get("stages") else "don't tell for it"
        return (f"{CITED_PART_RUN} `{shown}`, whose exit is its pipe's last stage's, and its "
                f"pipe's stage exits {told}: run it unpiped")  # fmt: skip
    # `&&` tells a part's exit only when it is 0, which `!` refuses (300).
    join = "" if text.startswith(NEGATED) else ", or join it with `&&`"
    return (f"{CITED_PART_RUN} `{shown}`, whose exit doesn't tell for it: run it on its "
            f"own{join}")  # fmt: skip


def _judged(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
    """What's wrong with the evidence of the reply at `reply`, by `role` (244 R7): the one judge,
    one `{"text", "never_ran"}` a problem, `never_ran` None but for a citation refused as never
    ran, then `{"cited", "shape", "named"}` (490 R5). With no record it can trust, or with its
    latest run's write failed (`unrecorded()`), the reply is one problem naming the record, its own
    lines never read (280). Each problem starts with the reply's path. The module's docstring says
    how a citation is judged."""
    where = reply.relative_to(folder).as_posix()
    text = reply.read_text(encoding="utf-8")
    record = evidence_record(folder, reply)
    unchecked = "no command it cites can be checked"
    if (why := unrecorded(root, folder, reply)) is not None:
        return [_problem(f"{where}: its session's {EVIDENCE_NO_RECORD} wasn't written ({why}): "
                         f"{unchecked}")]  # fmt: skip
    named = f", {record.relative_to(folder).as_posix()}" if record else ""
    if record is None or not record.is_file():
        return [_problem(f"{where}: it has no {EVIDENCE_NO_RECORD}{named}: {unchecked}")]
    if not factory.vouched(root, folder, record):
        return [_problem(f"{where}: its {EVIDENCE_NO_RECORD}{named}, isn't one the script wrote: "
                         f"{unchecked}")]  # fmt: skip
    # The host's own shapes (354), on the record's calls and on each citation alike: a citation of
    # the command as it ran still names its call, and a record written before a pattern was set,
    # which holds the command raw, still matches the citation it matched then.
    shapes = factory.evidence_redact(root)
    kept = record.read_text(encoding="utf-8")
    recorded = redacted_calls(read_evidence_record(kept), shapes)
    if role in RUNS_THE_CHANGE:
        # Judged by its record alone (563): its lines are never parsed. A call with an exit
        # started: the harness's refusals, and a hook's, have none.
        latest = sum(1 for line in _lines(kept) if line.startswith("## Run "))
        if any(call["run"] == latest and call["exit"] is not None for call in recorded):
            return []
        return [_problem(f"{where}: {RAN_NOTHING}, by its {EVIDENCE_NO_RECORD}{named}")]
    calls = [call for call in recorded if not _refused(call)]
    refusals = [call for call in recorded if _refused(call)]
    cited = cited_commands(factory._placeholders(factory._own_folder(text, folder.name), root))
    if cited is None:
        return [_problem(f"{where} {EVIDENCE_NO_SECTION}: each command your claims rest on, as "
                         "`$ <command>`")]  # fmt: skip
    printed = {_command_key(line) for call in recorded for line in _lines(call["output"])}
    ran = dict.fromkeys(_command_key(call["command"]) for call in reversed(calls))
    problems: list[dict] = []
    citing = 0
    for command in dict.fromkeys(_redacted(command, shapes) for command in cited):
        shown = _shown(command)
        runs = _found(calls, [], command, folder.name)
        if not runs and (inside := _inside_run(calls, command, folder.name)):
            runs = [("", inside)]
        runs = runs or _found(calls, refusals, command, folder.name)
        if not runs and _command_key(f"$ {command}") in printed:
            continue
        citing += 1
        for part, run in runs:
            if wrong := _wrong(part or command, run):
                at = f"`{shown}`: `{_shown(part)}`" if part else f"`{shown}`"
                problems.append(_problem(f"{where}: {at}: {wrong}"))
        if runs:
            continue
        unread = _unread_run(calls, command, folder.name)
        if unread:
            whole = _shown(unread[0]["command"])
            named_calls = [whole]
            words = (f"{CITED_NEVER_RAN} on its own: it ran inside `{whole}`, {CITED_UNSPLIT} "
                     f"({unread[1]}): run it on its own and cite that run")  # fmt: skip
        else:
            first = command.removeprefix(NEGATED).split()[:1]
            alike = [k for k in ran if k.removeprefix(NEGATED).split()[:1] == first]
            named_calls = [_shown(k) for k in alike[:3]]
            words = CITED_NEVER_RAN
            words += f"; it ran {', '.join(f'`{k}`' for k in named_calls)}" if alike else ""
        if not unread and _reads_a_file(command):
            # A file read cited (278) is the `read-cited` stop, never a never-ran record (490 R2).
            problems.append(_problem(f"{where}: `{shown}`: {words}; {READ_NOT_RUN}"))
            continue
        shape = _never_ran_shape(calls, command, folder.name, bool(unread))
        finding = {"cited": shown, "shape": shape, "named": named_calls}
        problems.append(_problem(f"{where}: `{shown}`: {words}", finding))
    if not citing:
        problems.append(_problem(f"{where}'s {EVIDENCE_CITES_NOTHING} (`$ <command>`)"))
    return problems


def _problem(text: str, never_ran: dict | None = None) -> dict:
    """One of `_judged()`'s problems: its words, and its never-ran finding or None (490 R5)."""
    return {"text": text, "never_ran": never_ran}


def write_evidence_record(
    root: Path,
    folder: Path,
    target: Path,
    session: str,
    task: str,
    calls: list[dict],
    replaced: str | None = None,
) -> Path:
    """Append run `k`'s section to the record of the reply at `target`, through `_own_folder()`
    and `_placeholders()`, each credential and each match of the base branch's `[evidence] redact`
    redacted (`redacted_calls()`, 354), vouched for before it is
    written, with `replaced`'s line when given (337 R6). Raises OSError when it can't: no
    record for that reply, or one already there the script didn't write, which it never vouches
    for by adding to it."""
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
    told = evidence_run_text(k, session, task, redacted_calls(calls, shapes), replaced)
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
