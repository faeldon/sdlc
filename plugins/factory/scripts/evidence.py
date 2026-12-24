"""The factory's evidence check (292): the rules a reply's `## Evidence` is judged by, said once.

Every builder report, resolver report and behaviour check (`EVIDENCE_ROLES`, the reviewers that
run the change being `RUNS_THE_CHANGE`) ends with `## Evidence`: each command its claims rest on,
cited as `$ <command>`, exactly as it ran it (`cited_commands()`). The agent never copies an exit
or output, and the reply's own `exit:` lines and copied output are never read (244).

The record. After each run, `agent` reads every shell call (`Bash` or `PowerShell`, `SHELL_TOOLS`,
330) the session ran itself from its own
`stream-json` stream (`session_calls()`, the only reader of its `tool_use` and `tool_result`
entries; a sub-agent's calls left out) into the reply's evidence record,
`build/<kind>-<n>.evidence.md` or `build/<kind>-<n>.<role>.evidence.md` (`evidence_record()`): one
`## Run <k>` section a run,
appended, never rewritten, each call's command, its real exit (`Exit: none (<why>)` when it has
none: run in the background, refused, no result) and its output's last `EVIDENCE_TAIL` (20) lines.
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
whose never-ran findings `never_ran_findings()` gives, 490). Each citation is checked against the
record's latest run that started of that exact command (refused runs below), runs of whitespace
aside, an echoed exit
(`; echo "exit: $?"`) dropped and a credential, and a host's `[evidence] redact` match, redacted
as the record redacts it, the record's own calls redacted the same way, so one written before a
pattern was set still matches: one never run,
one whose last run has no exit, and, for the builder and the resolver, one that exited non-zero, is
a problem naming the command, and its mend names each. A `$ ` line no call ran but a call printed
is copied output, not a citation. For a role in `RUNS_THE_CHANGE` the behaviour check's failing
command is its finding, never a stop. A file read never run (one `cat`, `head`, `tail` or
`sed -n`) is refused in words saying a file read with the Read tool is no command (278).

Paths (300). A reply is read through `_own_folder()` then `_placeholders()`, as the record was
written (498), so a path cited raw or as `<path-to-clone>` names the same run, and so does the
change's own folder cited by its bare number, `work/NNN`, `work/NNN/…` or `work/NNN*`. One way
only (`_cloned()`): a bare `<path-to-clone>` in a citation may stand for the main checkout or this
change's own worktree under `.claude/worktrees/`, while a citation that spells out a worktree
names only that worktree's runs, so it never borrows a run in the main checkout or another
change's worktree.

A `cd` home (305, 322). A citation no call ran as written, led by `cd <dir> && ` with `<dir>`
the session's own checkout (`_own_checkout()`: its path as the record writes it, or a bare
`<path-to-clone>`), is judged as the rest of its chain (`_home_cd()`) against the calls that ran
at home (`_home_calls()`): each `## Run` starts there, a call that moves elsewhere leaves it, where
a recorded bare `<path-to-clone>` is the main checkout alone, so a worktree's session that ran
there left home, and the harness's `Shell cwd was reset to <own>` as a call's last line of output
(`CWD_RESET`), or a move only home, brings it back. A move with no reset line keeps it away. A
`cd` into any other directory still has to have run. A rest that matches a call whole counts as
its run when the call started at home, whatever `cd` it makes after (441, `_home_run()`): the
whole match repeats each move it made. A part of such a call is never read as run at home.

A move inside the checkout (337, D1). A call that exited non-zero, made at home, whose every move
is home or plainly inside the checkout (`_inside()`: a path under it, or a relative one with no
`..` part, no leading `~` or `-`, no `$`, backtick, backslash or `:` drive, and no other
checkout's `.claude/worktrees/`), leaves the session at home: every committed record shows such a
call's move never carrying into the next, as 327's `cd <own>/.sdlc/work/<name> && cat …; ls
spec.md` didn't. The call itself still didn't run at home. The same move in a call that exited 0,
or with no exit, or whose non-zero exit is only an echoed one (`; echo "exit: $?"`, the shell call
itself exiting 0), takes the session away as before:
the records show it carrying as often as not, and a failed move outside the checkout is read as
before too, but for one into a scratch directory.

A move into a scratch directory (544). A failed call's move plainly under the system temp folder,
`<tmp>/…` as the record writes it (`_scratch()`), leaves the session at home as one inside the
checkout does: 540's behaviour record holds, in each of its three runs, a
`cd <tmp>/…/host && … vet --strict` that exited 1 with no reset line, then a bare pytest naming the
worktree's own `tests/…`, which passed. The harness resets a failed call's directory without saying
so. That record shows `<tmp>` alone, so a failed move into any other folder outside the checkout,
another change's worktree and the main checkout included, still takes the session away.

A copied reply (337). A mending session (`mend`, `reask`, `land-mend`, `land-reask`) writes its
reply over the one it answers, so before it does, `agent` keeps that reply's citations as a
digest (`citations_digest()`) on the new run's header line, `Replaced: <digest>` after `Task:`,
which every reader of calls skips (`record_runs()` reads it). A reply whose citations have that
very digest, none of which any run of the latest run's session ran (whole, as a part, or as the
rest of a `cd` home, `_copied()`), repeats the reply it replaced: each citation that would be
refused as never ran is refused in the copied words instead (`CITED_COPIED`), and every other
problem reads as before. A record with no `Replaced:` line, a session that ran any citation itself
(a resumed builder's mend included) and citations that differ are judged as ever.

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

Doubled backslashes (402). A citation matching no run, started or refused, as written is read once
more with each `\\\\` as `\\` (`_undoubled()`), as Markdown's escaping writes a command that held
one, and judged against the run that reading matches, if any. One level, and one way: a citation
that matches as written is judged as written, and a run of `\\\\` is never matched by a citation
of `\\`.

Parts of a call (249, 263). A citation no call ran whole counts as run when it is one stage of a
`|` pipeline or one command of a `;`, `&&` or `||` chain in a call that ran (`command_parts()`,
quotes respected; a substitution, subshell, here-string or background `&` never split, and a
heredoc split around, its body kept with the command that opens it and the commands before and
after it, on its line or others, parts of their own, 352; a `#` comment ending at its newline,
its text no part, 356; a line holding only whitespace, outside a heredoc's body or an open
quote, ending a part as a comment-only line does and adding none, 414), but for the
builder and the resolver only where that call's exit is the part's own: the last stage of the last
command, or of any command in a trailing `&&` run when the call exited 0, so `pytest … | tail`
never passes a failed pytest, and its refusal says to run it unpiped or after `set -o pipefail`,
under which every stage is read as the last, but for a `! ` citation's earlier stage a non-zero
exit, which a later stage may have given (300). A citation is judged by its latest run, whole or
as a part whose exit the call tells, so a green `fix && X` clears an earlier red `X`.

A call kept whole (473). A citation no call ran, whole, as a part or as the rest of a `cd` home,
that is a whole-word run inside a call `command_parts()` kept whole (`_unsplit_run()`, the reason
`_split()`'s: a substitution, a subshell, a here-string, a heredoc it can't read, a background
`&`, a `|&`, an open quote or an empty command), is still never run, and its refusal says so
(`CITED_UNSPLIT`): it names that call, the reason, and to run the command on its own. Only the
words change: nothing refused passes, and a copied reply's refusal (above) still comes first.

A chain read as its commands (490 R8). A citation no call ran, whole, as a part or as the rest of
a `cd` home, and no call printed, that joins two or more commands by `&&` alone and isn't led by
`! ` (`_and_chain()`), is judged as its commands, each as a citation of its own: whole, as a part,
read undoubled, and, in a chain led by a `cd` home, as run at home. Each one's problem (no exit, a
red run for the builder and the resolver, a part whose exit doesn't tell, a hook's refusal, every
run refused) is named against the chain, `` `<chain>`: `<command>`: `` before its own words, and
the chain passes when each command does. Only `&&` claims that each command passed: a chain with
any command never run, one joined by `;`, `||` or a newline, one holding `|`, one led by `! `, one
`command_parts()` keeps whole, and one holding any other `cd`, `pushd` or `popd`, whose commands
after it ran elsewhere, is still never run. Each command is judged by its latest run, as any
citation is, so the runs a chain stands for may be of different trees. A copied reply's check
(`_ran_in()`, `_copied()`) reads such a chain the same way.

Never-ran shapes (490 R1, R6). Each citation refused as never ran is a finding too
(`never_ran_findings()`): the citation and the calls its refusal names, as it quotes them, and its
shape (`_never_ran_shape()`), the first that holds of `inside` (it ran inside a call kept whole),
`pipe` (it holds a `|` and its text before the first `|` ran, whole, as a part or as the rest of a
`cd` home), `chain` (two or more commands with no `|`, each of which ran), `cd` (it starts with
`cd`), `alike` (a call starts with its first word, the refusal's `it ran …`) and `unseen`, in
`factory.py`'s `NEVER_RAN_SHAPES` order. A file read cited and a copied reply's refusal are none.
`agent` writes each finding of a never-run mend to `runs/never-ran.jsonl`, for the retrospective;
nothing in a run reads it.

Quoted words (477). A command holding a `$'…'` word or a non-ASCII space keys by its words as
the shell reads them (`_command_words()`): a `$'…'` word by its value, bash's ANSI-C escapes
decoded and written back in one form, so a citation of `$'\\u00a0'` names the call the harness
recorded with the character itself, and the reverse; a non-ASCII space inside quotes is part of
its word, never a break. Runs of ASCII whitespace still collapse, and any other command, or one
with a quote left open, keys as ever. A refusal shows each non-ASCII space as its escape
(`_shown()`).

Multi-line citations (263). A citation whose quote or heredoc is still open at a line's end, or
whose line ends in `\\`, reads on through the lines after it, as the shell would.

Lines after a heredoc (544 R1). A citation that holds a heredoc may go on after its closing line,
as 542's `cat > "$S/e2e.py" <<'EOF' … EOF` then `uv run … "$S/e2e.py"`, one call, did. The lines
after it, up to the next `$ ` line, fence or `## ` heading (`_cited()`), are more of the command
when the session ran it with all of them, and the citation is judged by that run. Else they are
pasted output, and it is judged through its heredoc's closing line alone, so one no call ran
either way is still never run. A copied reply's digest is of the citations read through that line.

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


# What a builder report and a behaviour check end with: each command its claims rest on
# (`$ <command>`), checked against the session's own record of it (`evidence_problems()`, 244),
# never against the reply's own `exit:` lines: with no record the script can trust, the reply is a
# stop naming the record (280).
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
    "exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks "
    "each against this record's last run of it. Never edited: `land` refuses a record it didn't "
    "write."
)
REPLY_RE = re.compile(r"^(build|reviews)/(round|land|patch)-(\d+)(?:\.md|/([a-z-]+)\.md)$")
RECORD_EXIT_RE = re.compile(r"^Exit: (?:(-?\d+)|none \((.*)\))$")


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
    (`Exit: none (<why>)` when it has none) and its output's last `EVIDENCE_TAIL` lines, each cut
    at `EVIDENCE_WIDTH` characters."""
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
        lines += [exit_line, "Output:", *_indented("\n".join(output)), ""]
    return "\n".join(lines) + "\n"


def read_evidence_record(text: str) -> list[dict]:
    """Every call an evidence record holds, oldest first, as `{"run", "command", "exit", "why",
    "output"}`: the record `evidence_run_text()` writes, read back."""
    calls: list[dict] = []
    run, field, call = 0, None, None
    for line in _lines(text):
        if line.startswith("## Run "):
            run, call, field = run + 1, None, None
        elif line.startswith("### Call "):
            call = {"run": run, "command": [], "exit": None, "why": None, "output": []}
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
RUN_FIELD_RE = re.compile(r"^(Session|Task|Replaced): (.*)$")


def record_runs(text: str) -> list[dict]:
    """Each `## Run` of an evidence record, oldest first, as `{"run", "session", "task",
    "replaced"}`, a run with no call included: its header read back (337 R6), `replaced` None
    when it has no `Replaced:` line."""
    runs: list[dict] = []
    header = False
    for line in _lines(text):
        if line.startswith("## Run "):
            runs.append({"run": len(runs) + 1, "session": None, "task": None, "replaced": None})
            header = True
        elif line.startswith("### Call "):
            header = False
        elif header and (m := RUN_FIELD_RE.match(line)):
            runs[-1][m.group(1).lower()] = m.group(2).strip()
    return runs


def citations_digest(cited: list[str]) -> str:
    """The digest a reply's citations are known by (337 R6): the first 16 hex characters of a
    sha256 over its distinct `_command_key()`s, sorted and newline-joined, so order, repeats and
    runs of whitespace aside, the same citations give the same digest."""
    keys = sorted({_command_key(command) for command in cited})
    return hashlib.sha256("\n".join(keys).encode("utf-8")).hexdigest()[:16]


def _command_key(command: str) -> str:
    """A command as a citation matches it: runs of whitespace collapsed, and an echoed exit
    (`ECHO_EXIT_RE`) dropped, so a citation with or without it names the same call (R3, R8), and
    any credential redacted as the record redacts it, so a citation still names its call. Its
    words are `_command_words()`'s (477)."""
    return " ".join(_command_words(command))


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


def _undoubled(key: str) -> str:
    """Citation `key` with one level of doubled backslashes undone, each `\\\\` read as `\\`
    (402): the text Markdown's escaping makes of a command that held a `\\`. Read only when `key`
    as written matches no run, and never the other way."""
    return key.replace("\\\\", "\\")


# The main checkout's root as `factory._placeholders()` writes it, where no worktree's place under
# it follows: the one mark a citation may write for this change's own worktree too (300).
# `factory.py`'s `CLONE_MARK`, pinned by `tests/test_modules.py`.
BARE_CLONE = "<path-to-clone>"
BARE_CLONE_RE = re.compile(rf"{re.escape(BARE_CLONE)}(?!/\.claude/worktrees/)")
# The system temp folder as `_placeholders()` writes it (544): `run_records.py`'s `TMP_MARK`, pinned
# by the same test.
BARE_TMP = "<tmp>"


def _cloned(key: str, name: str | None) -> list[str]:
    """The keys citation `key` names a run by (300): itself, and, when it writes a bare
    `<path-to-clone>` (`BARE_CLONE_RE`), the same with each written as change `name`'s own
    worktree, `<path-to-clone>/.claude/worktrees/<name>`. One way only: a citation that spells
    out a worktree names only that worktree's runs, and another change's worktree is never its."""
    if not name or not BARE_CLONE_RE.search(key):
        return [key]
    return [key, BARE_CLONE_RE.sub(f"<path-to-clone>/.claude/worktrees/{name}", key)]


# A citation's leading `cd <dir> && ` (305), and every `cd`, `pushd` or `popd` a call runs, at its
# start or after a separator or an opening subshell.
LEADING_CD_RE = re.compile(r"""^cd\s+("[^"]*"|'[^']*'|[^\s;&|]+)\s*&&\s*(?=\S)""")
CD_MOVES_RE = re.compile(r"(?:^|[;&|({\n]|\b(?:then|do|else)\b)\s*(?:cd|pushd|popd)\b([^;&|)}\n]*)")


def _home(arg: str, own: set[str]) -> bool:
    """Whether `arg`, the text after a `cd`, names one of the checkout forms `own` and nothing
    else, quotes and a trailing `/` aside."""
    try:
        words = shlex.split(arg)
    except ValueError:
        return False
    return len(words) == 1 and (words[0].rstrip("/") or "/") in own


def _own_checkout(root: Path) -> str:
    """The session's own checkout, `root`, as a record writes it once read through
    `_placeholders()` (305): `<path-to-clone>` for the main checkout, `<path-to-clone>/.claude/
    worktrees/<name>` for a worktree. A citation may also write it as the bare `<path-to-clone>`
    (`_cloned()`, 300), a record never: there the bare mark is the main checkout alone."""
    return factory._placeholders(root.as_posix(), root)


def _home_cd(key: str, own: set[str]) -> str | None:
    """Citation `key` without its leading `cd <dir> && ` (a `! ` kept before the rest), when
    `<dir>` is one of the session's own checkout forms `own` (305); else None."""
    negated = key.startswith(NEGATED)
    body = key.removeprefix(NEGATED) if negated else key
    m = LEADING_CD_RE.match(body)
    if not m or not _home(m.group(1), own):
        return None
    return (NEGATED if negated else "") + body[m.end() :]


# The harness's last line of a call's result after a `cd` out of the session's working
# directories, which the next call doesn't inherit (322 R6), as 313's round-3 behaviour record
# holds it: `Shell cwd was reset to <dir>`.
CWD_RESET = "Shell cwd was reset to "


def _inside(arg: str, own: str) -> bool:
    """Whether `arg`, the text after a `cd`, `pushd` or `popd` made at home, plainly names a
    folder inside the session's own checkout `own` (337 R1, R3): one word, either a path under
    `own` as the record writes it or a relative path with no `..` part, no leading `/`, `~`, `-`
    or `<`, and no `$` or backtick, neither ever under another checkout's `.claude/worktrees/`. A
    bare move, one `shlex` can't split, and a `PowerShell` path (a backslash, which POSIX `shlex`
    reads away, or a `:` drive or provider outside `own/`) are never inside."""
    if "\\" in arg:
        return False
    try:
        words = shlex.split(arg)
    except ValueError:
        return False
    if len(words) != 1:
        return False
    path = words[0].rstrip("/")
    if path.startswith(f"{own}/"):
        rest = path[len(own) + 1 :]
    elif path and not path.startswith(("/", "~", "-", "<")) and ":" not in path:
        rest = path
    else:
        return False
    parts = rest.split("/")
    worktree = any(parts[i : i + 2] == [".claude", "worktrees"] for i in range(len(parts)))
    return not (worktree or ".." in parts or "$" in rest or "`" in rest)


def _scratch(arg: str) -> bool:
    """Whether `arg`, the text after a `cd`, `pushd` or `popd`, plainly names a folder under the
    system temp folder as the record writes it, `<tmp>/…` (544): one word with no `..` part and no
    `$`, backtick or backslash. The main checkout and the session's own are marked first, so
    neither, nor a worktree under the main one, is ever written so."""
    try:
        words = shlex.split(arg)
    except ValueError:
        return False
    if len(words) != 1 or not words[0].startswith(f"{BARE_TMP}/"):
        return False
    return ".." not in words[0].split("/") and not any(c in arg for c in "$`\\")


def _home_calls(calls: list[dict], own: str) -> list[dict]:
    """The calls of `calls` (refused ones already left out) that ran from the session's own
    checkout `own`, as the record writes it (305, 322 R6): those that started there
    (`_home_walk()`) and every `cd`, `pushd` or `popd` of which (`CD_MOVES_RE`) names `own`, one
    into the main checkout a move when the session ran in a worktree."""
    return _home_walk(calls, own)[1]


def _home_walk(calls: list[dict], own: str) -> tuple[list[dict], list[dict]]:
    """`(started, home)`: the calls of `calls` (refused ones already left out) that started at the
    session's own checkout `own`, whatever they moved to after (441), and of those the ones whose
    every move names `own` (`_home_calls()`). Each `## Run` starts at home. After a call, the
    session is home again when its output's last line is `CWD_RESET` naming `own`, or it moved
    only home; it stays home when it was there and the call exited non-zero with every move home,
    inside the checkout (`_inside()`, 337 D1: the committed records show a failed call's move
    never carrying) or into a scratch directory under `<tmp>` (`_scratch()`, 544: 540's record
    shows the same there, with no reset line); else a move elsewhere leaves it away.
    Conservative: a `cd` elsewhere in a subshell or a brace group counts as a move too, a call
    with no exit is read as one that moved, and any other move with no reset line keeps the
    session away, the harness's rule not guessed."""
    started, home, run, at_home = [], [], None, True
    for call in calls:
        if call["run"] != run:
            run, at_home = call["run"], True
        args = [m.group(1) for m in CD_MOVES_RE.finditer(call["command"])]
        moves = [_home(arg, {own}) for arg in args]
        if at_home:
            started.append(call)
            if all(moves):
                home.append(call)
        lines = [line for line in call["output"].splitlines() if line.strip()]
        # An echoed exit is the command's: the shell call itself exited 0, so its move carried.
        failed = call["exit"] not in (None, 0) and not ECHO_EXIT_RE.search(call["command"])
        if lines and lines[-1].strip() == f"{CWD_RESET}{own}":
            at_home = True
        elif (
            at_home
            and failed
            and all(h or _inside(a, own) or _scratch(a) for h, a in zip(moves, args, strict=True))
        ):
            pass
        elif moves:
            at_home = all(moves)
    return started, home


def _home_run(
    calls: list[dict], rest: str, own: str, name: str
) -> tuple[dict | None, tuple[dict, int | None, bool] | None, bool]:
    """`_expected_run()` of `rest`, the citation after its `cd` home (`_home_cd()`), among the
    calls that ran at home (`_home_calls()`) and those that started at home and ran as `rest`
    whole (441): a whole match repeats every `cd` the call made, so it claims nothing the call
    didn't run, while a part after a move elsewhere is never read as run at home."""
    started, home = _home_walk(calls, own)
    at_home = {id(call) for call in home}
    found = [
        call
        for call in started
        if id(call) in at_home or _expected_run([call], rest, name)[0] is not None
    ]
    return _expected_run(found, rest, name)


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
    quote or a heredoc not yet closed, 263). One that holds a heredoc ends here at its closing
    line: whether the lines after it are more of the command or its pasted output only the
    session's calls tell, so `_judged()` reads those too (`_cited()`, 544 R1). None when the reply
    has no `## Evidence`."""
    cited = _cited(text)
    return None if cited is None else list(dict.fromkeys(command for command, _ in cited))


def _cited(text: str) -> list[tuple[str, str]] | None:
    """`cited_commands()`'s citations, each as `(command, longer)`, a pair once: `longer` is a
    command that holds a heredoc with the lines after its closing one, up to the next `$ ` line,
    fence line or `## ` heading outside a fence (544 R1), and `command` itself for any other."""
    lines = _lines(text)
    stripped = [line.strip() for line in lines]
    if EVIDENCE not in stripped:
        return None
    cited: list[str] = []
    after: list[str] = []
    fence, going_on, trailing = None, False, False
    for line in lines[stripped.index(EVIDENCE) + 1 :]:
        s = line.strip()
        if going_on:
            cited[-1] += "\n" + line
            going_on = _still_open(cited[-1])
            continue
        if s.startswith(("```", "~~~")):
            fence = None if fence and s.startswith(fence) else (fence or s[:3])
            trailing = False
        elif fence is None and line.startswith("## "):
            break
        elif s.startswith("$ "):
            cited.append(s[2:])
            after.append("")
            going_on, trailing = _still_open(cited[-1]), True
        elif trailing and s and HEREDOC_RE.search(cited[-1]):
            after[-1] += "\n" + line
    return list(dict.fromkeys((c, c + a) for c, a in zip(cited, after, strict=True) if c.strip()))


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


def _part_run(
    calls: list[dict], key: str, negated: bool = False
) -> tuple[dict, int | None, bool] | None:
    """The last call one of whose parts (`command_parts()`, an echoed exit dropped first) has
    `key`, with or without a `2>&1` that only merges its output, and whose exit tells that part's
    (`_part_exit()`, `negated` for a `! ` citation's bare command, 300), else the last such call at
    all (263): `(call, known, piped)`, `known` the
    part's own exit as the call tells it, None when it doesn't or the call has none, `piped` when
    the part is a pipeline's earlier stage with no pipefail (`_piped()`). None when no call has
    such a part. A call whose one part is its whole text has no part but itself, matched whole;
    one whose comment `command_parts()` dropped (356) has its lone part, with the call's exit."""
    untelling = None
    for call in reversed(calls):
        text = ECHO_EXIT_RE.sub("", call["command"])
        parts = command_parts(text)
        if len(parts) == 1 and parts[0][1] == text.strip():
            continue
        for i in reversed(range(len(parts))):
            words = _command_words(parts[i][1])
            if key in (" ".join(words), " ".join(w for w in words if w != "2>&1")):
                exit = call["exit"]
                known = None if exit is None else _part_exit(parts, i, exit, negated)
                piped = _piped(parts, i)
                if known is not None:
                    return call, known, piped
                untelling = untelling or (call, None, piped)
    return untelling


NEGATED = "! "


def _expected_run(
    calls: list[dict], key: str, name: str | None = None
) -> tuple[dict | None, tuple[dict, int | None, bool] | None, bool]:
    """The record's latest run of citation `key` (255, 263): `(call, part, flip)`, `call` the last
    call run whole as `key` and `part` None, or `call` None and `part` the last call with `key` as
    a part, as `_part_run()` gives it, whichever ran later; a part whose exit the call doesn't
    tell never outranks a whole run, and is found only when no whole run is. A citation led by
    `NEGATED` expects the command after it to exit non-zero, so it matches a run of that command
    too, `flip` True when the run found is one. A bare `<path-to-clone>` in it may stand for
    change `name`'s own worktree too (`_cloned()`, 300)."""
    bare = key.removeprefix(NEGATED).strip() if key.startswith(NEGATED) else None
    keys = {k: False for k in _cloned(key, name)}
    keys.update({k: True for k in (_cloned(bare, name) if bare else [])})
    order = {id(call): i for i, call in enumerate(calls)}
    whole = None
    for call in reversed(calls):
        flip = keys.get(_command_key(call["command"]))
        if flip is not None:
            whole = (call, flip)
            break
    found = [(run, keys[k]) for k in keys if (run := _part_run(calls, k, keys[k])) is not None]
    telling = [(run, flip) for run, flip in found if run[1] is not None]
    if telling:
        part, flip = max(telling, key=lambda x: order[id(x[0][0])])
        if whole is None or order[id(part[0])] > order[id(whole[0])]:
            return None, part, flip
    if whole is not None:
        return whole[0], None, whole[1]
    if not found:
        return None, None, False
    part, flip = max(found, key=lambda x: order[id(x[0][0])])
    return None, part, flip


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
# A never-ran citation inside a call `command_parts()` kept whole (473, `_unsplit_run()`): said
# after `CITED_NEVER_RAN`'s words, so its mend's cause stays `never-run`, with the reason.
CITED_UNSPLIT = "which the script can't split into its commands"
# A never-ran citation of a copied reply (337 R7, `_copied()`), said in words of its own.
CITED_COPIED = (
    "the session ran none of what it cites, and the reply repeats the one it replaced: run each "
    "command in this session and cite those runs"
)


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


def _refused_why(refusals: list[dict], key: str, rest: str | None, name: str) -> str | None:
    """The `why` of the latest refused call (`_refused()`) that ran citation `key`, or, for one
    led by a `cd` home, the `rest` after it (`_home_cd()`), whole or as a part, as
    `_expected_run()` finds it (322 R3); None when no refused call did."""
    for cited in (key, rest):
        if cited is None:
            continue
        call, part, _ = _expected_run(refusals, cited, name)
        if call is not None or part is not None:
            return (call or part[0])["why"]
    return None


def _ran_in(calls: list[dict], key: str, own: str, name: str) -> bool:
    """Whether `calls` ran citation `key`, whole, as a part, or, for one led by a `cd` home, as
    the rest of it at home (`_home_cd()`, `_home_calls()`)."""
    call, part, _ = _expected_run(calls, key, name)
    if call is not None or part is not None:
        return True
    rest = _home_cd(key, {own, BARE_CLONE})
    if rest is not None:
        call, part, _ = _home_run(calls, rest, own, name)
        if call is not None or part is not None:
            return True
    # A chain joined by `&&` alone ran when each of its commands did (490 R8, R10).
    chain = _and_chain(key, {own, BARE_CLONE})
    return chain is not None and all(_ran_in(calls, k, own, name) for _, k in chain)


# The words that move a shell: a chain holding one is never read as its commands (490 R8).
MOVES = ("cd", "pushd", "popd")


def _and_chain(key: str, own: set[str]) -> list[tuple[str, str]] | None:
    """Citation `key`'s commands, when it is two or more joined by `&&` alone and isn't led by
    `! ` (490 R8): the one chain the judge reads as its commands, since only `&&` claims each of
    them passed. Each is `(command, key)`, the key the one to look it up by: the command itself,
    or, in a chain led by a `cd` home (`_home_cd()`, the session's own checkout forms `own`), the
    command after that same `cd <dir> && `, so it is judged as run at home. None for any other
    citation: one joined by `;`, `||` or a newline, one holding `|`, one `_split()` keeps whole,
    one command alone (after a `cd` home included), and one holding any other move (`MOVES`),
    whose commands after it ran elsewhere."""
    if key.startswith(NEGATED):
        return None
    lead = ""
    if (m := LEADING_CD_RE.match(key)) and _home(m.group(1), own):
        lead, key = m.group(0), key[m.end() :]
    parts, reason = _split(key)
    if reason is not None or len(parts) < 2 or any(sep != "&&" for sep, _ in parts[1:]):
        return None
    if any(text.split()[0] in MOVES for _, text in parts):
        return None
    return [(_command_key(text), lead + _command_key(text)) for _, text in parts]


# A citation's whole-word edges inside a call's text (473): its start or end, whitespace, or a
# character that ends a word in the shell (a separator, a parenthesis, a backtick, a quote).
WORD_EDGE = r"\s;&|()`'\"<>"


def _unsplit_run(calls: list[dict], key: str, name: str) -> tuple[dict, str] | None:
    """The latest of `calls` that `command_parts()` kept whole (`_split()`) and whose text holds
    citation `key`, a `! ` citation's bare command, as a whole-word run (`WORD_EDGE`), any bare
    `<path-to-clone>` read as `_cloned()` reads it (473): `(call, reason)`. None when no call
    does. Read only for a citation no call ran, to say why: it never makes one pass."""
    bare = key.removeprefix(NEGATED).strip() if key.startswith(NEGATED) else key
    found = [
        re.compile(rf"(?<![^{WORD_EDGE}]){re.escape(k)}(?![^{WORD_EDGE}])")
        for k in _cloned(bare, name)
        if k
    ]
    for call in reversed(calls):
        reason = _split(ECHO_EXIT_RE.sub("", call["command"]))[1]
        if reason and any(f.search(_command_key(call["command"])) for f in found):
            return call, reason
    return None


def _copied(
    text: str, calls: list[dict], cited: list[tuple[str, str]], own: str, name: str
) -> bool:
    """Whether a reply citing `cited` (`_cited()`'s pairs), its record's `text` and its started
    `calls`, is copied (337 R7, R8): the record's latest run names, by `Replaced:`, the digest of
    these very citations (`citations_digest()`, of each `command`), and no call of a run of that
    run's session ran any of them, read either way (544 R1).
    A record with no such line, from before 337 included, is never copied."""
    runs = record_runs(text)
    if not cited or not runs or runs[-1]["replaced"] != citations_digest([c for c, _ in cited]):
        return False
    session = runs[-1]["session"]
    sessions = {run["run"] for run in runs if run["session"] == session}
    own_calls = [call for call in calls if call["run"] in sessions]
    return not any(_ran_in(own_calls, _command_key(c), own, name) for pair in cited for c in pair)


def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    """What's wrong with the evidence of the reply at `reply`, by `role` (244 R7): each problem's
    words, as `_judged()`, the one judge, says them."""
    return [item["text"] for item in _judged(root, folder, reply, role)]


def never_ran_findings(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
    """Each citation of the reply at `reply` that `_judged()` refused as never ran (490 R1, R5),
    as `{"cited", "shape", "named"}`: the citation and the calls its refusal names, as the refusal
    quotes them, and its shape (`_never_ran_shape()`). None for a file read cited (`read-cited`)
    or a copied reply's refusal (`copied`), whose refusals say other words."""
    return [item["never_ran"] for item in _judged(root, folder, reply, role) if item["never_ran"]]


# A never-ran citation's shapes (490 R6), the first that holds: `factory.py`'s
# `NEVER_RAN_SHAPES`, in its order, pinned by `tests/test_evidence_record.py`.
SHAPE_INSIDE = "inside"
SHAPE_PIPE = "pipe"
SHAPE_CHAIN = "chain"
SHAPE_CD = "cd"
SHAPE_ALIKE = "alike"
SHAPE_UNSEEN = "unseen"


def _ran_as_cited(calls: list[dict], text: str, own: str, name: str) -> bool:
    """Whether `calls` ran `text` (`_ran_in()`), or it with each `2>&1`, which only merges its
    output, left out (490 R6)."""
    bare = " ".join(w for w in _command_words(text) if w != "2>&1")
    return _ran_in(calls, _command_key(text), own, name) or _ran_in(calls, bare, own, name)


def _never_ran_shape(calls: list[dict], key: str, own: str, name: str, inside: bool) -> str:
    """The shape of citation `key`, which `calls` never ran (490 R6), the first that holds:
    `inside` (`inside`, a call kept whole held it), `pipe` (it holds a `|` stage and its text
    before the first `|` ran, whole, as a part or as the rest of a `cd` home), `chain` (two or
    more commands, no `|`, each of which ran), `cd` (it starts with `cd`), `alike` (a call starts
    with its first word, as the refusal's `it ran …` names them), else `unseen`. Pure."""
    if inside:
        return SHAPE_INSIDE
    bare = key.removeprefix(NEGATED) if key.startswith(NEGATED) else key
    parts, reason = _split(bare)
    seps = [sep for sep, _ in parts]
    if reason is None and "|" in seps:
        before = parts[0][1] + "".join(f" {s} {t}" for s, t in parts[1 : seps.index("|")])
        if _ran_as_cited(calls, before, own, name):
            return SHAPE_PIPE
    elif reason is None and len(parts) > 1:
        if all(_ran_as_cited(calls, text, own, name) for _, text in parts):
            return SHAPE_CHAIN
    first = bare.split()[:1]
    if first == ["cd"]:
        return SHAPE_CD
    if any(_command_key(c["command"]).removeprefix(NEGATED).split()[:1] == first for c in calls):
        return SHAPE_ALIKE
    return SHAPE_UNSEEN


def _judged(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
    """What's wrong with the evidence of the reply at `reply`, by `role` (244 R7): the one judge,
    one `{"text", "never_ran"}` a problem, `never_ran` None but for a citation refused as never
    ran, then `{"cited", "shape", "named"}` (490 R5). With the reply's record there and vouched for
    (`evidence_record()`, `vouched()`), each command its `## Evidence` cites is checked against
    the record's last run of it (R8): never run, run with no exit, or, for the builder and the
    resolver alone, exited non-zero; its `exit:` lines and copied output are never read, and a
    `$ ` line that never ran but that a call printed is copied output. A citation no call ran
    whole counts as run when it is a part of one (`_part_run()`, 249), for the builder and the
    resolver only where that call's exit tells the part's (`_part_exit()`); the latest of a whole
    run and a telling part run is the one judged (263). A citation led by `! `
    expects a non-zero exit of the command after it, which the builder may have run bare or
    negated (`_expected_run()`, 255). A file read never run (`_reads_a_file()`) is refused
    in words saying a file read with the Read tool is no command (278). With no record it can
    trust, or with its latest run's write failed (`unrecorded()`), the reply is one problem naming
    the record, its own lines never read (280). Each problem starts with the reply's path."""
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
    record_text = record.read_text(encoding="utf-8")
    # The host's own shapes (354), on the record's calls and on each citation alike: a citation of
    # the command as it ran still names its call, and a record written before a pattern was set,
    # which holds the command raw, still matches the citation it matched then.
    shapes = factory.evidence_redact(root)
    recorded = redacted_calls(read_evidence_record(record_text), shapes)
    calls = [call for call in recorded if not _refused(call)]
    refusals = [call for call in recorded if _refused(call)]
    cited = _cited(factory._placeholders(factory._own_folder(text, folder.name), root))
    if cited is None:
        return [_problem(f"{where} {EVIDENCE_NO_SECTION}: each command your claims rest on, as "
                         "`$ <command>`")]  # fmt: skip
    cited = [(_redacted(command, shapes), _redacted(longer, shapes)) for command, longer in cited]
    printed = {_command_key(line) for call in recorded for line in _lines(call["output"])}
    last = {_command_key(call["command"]): call for call in calls}
    own = _own_checkout(root)
    problems: list[dict] = []
    citing, cited_home = 0, {own, BARE_CLONE}
    copied = _copied(record_text, calls, cited, own, folder.name)

    def lookup(key: str) -> tuple:
        """Citation `key`'s run, `(key, rest, call, part, flip, why)`: as `_expected_run()` finds
        it, else as the rest of a `cd` home, `why` the latest refusal's when only refused calls
        ran it (322)."""
        call, part, flip = _expected_run(calls, key, folder.name)
        rest = _home_cd(key, cited_home) if call is None and part is None else None
        if rest is not None:
            found = _home_run(calls, rest, own, folder.name)
            if found[0] is not None or found[1] is not None:
                key, (call, part, flip) = rest, found
        unrun = call is None and part is None
        why = _refused_why(refusals, key, rest, folder.name) if unrun else None
        return key, rest, call, part, flip, why

    def said(key: str, call: dict | None, part: tuple | None, flip: bool, why: str | None):
        """What's wrong with citation `key`'s run, as `lookup()` found one, in the words after
        its `` `<citation>`: ``; None when it did what was expected."""
        if why is not None:
            return (f"{CITED_REFUSED} ({why}): run it again in a response of its own, with no "
                    "other call beside it")  # fmt: skip
        if part is not None:
            call, known, piped = part
            whole = _shown(call["command"])
            if _hook_refused(call):
                # Only a call refused whole is a refusal of the citation (402).
                return (f"{CITED_HOOK_REFUSED} ({call['why']}), as part of `{whole}`: run it on "
                        "its own")  # fmt: skip
            if call["exit"] is None:
                return f"{CITED_NO_EXIT} ({call['why']})"
            if role in RUNS_THE_CHANGE:
                return None
            if known is None and piped:
                return (f"{CITED_PART_RUN} `{whole}`, whose exit is its pipe's last stage's: run "
                        "it unpiped, or after `set -o pipefail`")  # fmt: skip
            if known is None:
                # `&&` tells a part's exit only when it is 0, which `!` refuses (300).
                join = "" if key.startswith(NEGATED) else ", or join it with `&&`"
                return (f"{CITED_PART_RUN} `{whole}`, whose exit doesn't tell for it: run it on "
                        f"its own{join}")  # fmt: skip
            return _flipped(known, flip)
        if _hook_refused(call):
            # A hook's refusal is the run of a `! ` citation, which claims it doesn't run (402).
            if key.startswith(NEGATED):
                return None
            return (f"{CITED_HOOK_REFUSED} ({call['why']}): cite it led by `! ` if your claim is "
                    "that it doesn't run, else cite a run that started")  # fmt: skip
        if call["exit"] is None:
            return f"{CITED_NO_EXIT} ({call['why']})"
        return None if role in RUNS_THE_CHANGE else _flipped(call["exit"], flip)

    def found(written: str) -> tuple:
        """`lookup()` of citation key `written`, and, matching nothing as written, of it read once
        with `\\\\` as `\\` (402)."""
        run = lookup(written)
        if run[2:4] == (None, None) and run[5] is None and _undoubled(written) != written:
            undone = lookup(_undoubled(written))
            if undone[2:4] != (None, None) or undone[5] is not None:
                return undone
        return run

    seen: set[str] = set()
    for command, longer in cited:
        written = _command_key(command)
        key, rest, call, part, flip, why = found(written)
        if longer != command:
            # The lines after a heredoc are more of the command when a call ran them so, or, with
            # the command alone never run, was refused so; else they are pasted output (544 R1).
            more = found(_command_key(longer))
            if more[2:4] != (None, None) or (more[5] and (call, part, why) == (None, None, None)):
                command, written = longer, _command_key(longer)
                key, rest, call, part, flip, why = more
        if command in seen:
            continue
        seen.add(command)
        unrun = call is None and part is None
        if unrun and why is None and _command_key(f"$ {command}") in printed:
            continue
        citing += 1
        shown = _shown(command)
        if not unrun or why is not None:
            if wrong := said(key, call, part, flip, why):
                problems.append(_problem(f"{where}: `{shown}`: {wrong}"))
            continue
        # 490 R8: a chain joined by `&&` alone, each of whose commands ran, is judged as them,
        # each part's problem named against the chain; with any part never run it never ran.
        chain = _and_chain(written, cited_home)
        runs = [found(k) for _, k in chain or ()]
        if chain and all(r[2:4] != (None, None) or r[5] is not None for r in runs):
            for (p, _), (k, _, c, pt, fl, w) in zip(chain, runs, strict=True):
                if wrong := said(k, c, pt, fl, w):
                    problems.append(_problem(f"{where}: `{shown}`: `{_shown(p)}`: {wrong}"))
            continue
        if copied:
            problems.append(_problem(f"{where}: `{shown}`: {CITED_COPIED}"))
            continue
        inside = _unsplit_run(calls, key, folder.name)
        if inside:
            whole = _shown(inside[0]["command"])
            named_calls = [whole]
            words = (f"{CITED_NEVER_RAN} on its own: it ran inside `{whole}`, {CITED_UNSPLIT} "
                     f"({inside[1]}): run it on its own and cite that run")  # fmt: skip
        else:
            first = key.removeprefix(NEGATED).split()[:1]
            alike = [k for k in dict.fromkeys(reversed(last))
                     if k.removeprefix(NEGATED).split()[:1] == first]  # fmt: skip
            named_calls = [_shown(k) for k in alike[:3]]
            ran = f"; it ran {', '.join(f'`{k}`' for k in named_calls)}" if alike else ""
            words = f"{CITED_NEVER_RAN}{ran}"
        if not inside and _reads_a_file(command):
            # A file read cited (278) is the `read-cited` stop, never a never-ran record (490 R2).
            problems.append(_problem(f"{where}: `{shown}`: {words}; {READ_NOT_RUN}"))
            continue
        shape = _never_ran_shape(calls, key, own, folder.name, bool(inside))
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
