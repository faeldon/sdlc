---
id: 352
slug: evidence-heredoc-parts
tier: 1
impact: patch
stage: shipped
created: 2026-12-13
opened: 2026-12-13T00:57Z
updated: 2026-12-13
shipped: 2026-12-13
idea: 2026-12-12-8
depends_on:
serves: [O3]
origin: self
closes: [347]
fixes: [2026-12-12-8]
---

# 352 — A cited command from a call that holds a heredoc counts as run

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

An agent runs one Bash call that writes a script with a heredoc and runs it on the next line, and
cites it in its `## Evidence`. `command_parts()` (`plugins/factory/scripts/evidence.py`) keeps a
call holding a heredoc whole (`ch == "<" and ahead == "<"` returns the whole command), so the cited
heredoc command and the line after it each match no call or part, and `evidence_problems()`
reports both as never run (`CITED_NEVER_RAN`). The mend repeats the same citation, so a change
whose review passed stops at `reask`. A citation of one command from a longer `;` or `&&` chain in
such a call reads the same way.

It has cost a mend each time: 344's round-1 behaviour reply and 348's round-1 behaviour reply on
2026-12-12 both stopped on it, with every review passing (issue #347).

## Outcome

- A citation that is one of a call's newline-, `&&`-, `||`- or `;`-separated commands counts as
  run when that call ran, also when the call holds a heredoc: the heredoc's body (up to its
  closing delimiter line) stays with the command that opens it, and the commands before and after
  it are parts of their own.
- A citation of the heredoc command itself, body included, as the agent wrote it (a multi-line
  citation, read on while the heredoc is open, 263), matches that part.
- The builder's and resolver's exit rule is unchanged: a part counts only where the call's exit is
  its own (the last command, or one in a trailing `&&` run when the call exited 0), so a heredoc
  call that exited non-zero never clears an earlier command's claim.
- What still keeps a call whole stays whole: a substitution, a subshell, a background `&`, a `|&`,
  an open quote, and a heredoc whose closing delimiter never comes.
- Tests in `tests/test_evidence.py` (or wherever `command_parts()` is pinned) cover a heredoc
  followed by a run line, a heredoc inside an `&&` chain, a `<<-` and a quoted delimiter, and an
  unclosed heredoc that stays whole.

## Affected

- **Area:** the factory's evidence check.
- **Files & components:** `plugins/factory/scripts/evidence.py` (`command_parts()`, and its
  docstring's *Parts of a call*), its tests.
- **Downstream:** every builder report and behaviour check the factory judges; `mend_causes()`
  reads the refusal words, which don't change.
- **Contracts:** none. The rule loosens only for a citation that is a real part of a call that
  ran; the record and its vouching are unchanged.

## Constraints

- Never count a citation as run that no call ran, as a whole or as a part.
- Never let a part's success stand in for an exit the call doesn't tell (300).
- `<<<` here-strings keep whatever reading they have today.

## Open questions

- Should a heredoc's body lines ever match a citation on their own? (Proposed: no; only with the
  command that opens it.)

## Approach

Teach `command_parts()` to read a heredoc instead of giving up: at an unquoted `<<WORD` or
`<<-WORD` (quoted or not, `HEREDOC_RE`), note the delimiter, and when the current line ends, carry
on through the body to the line that is exactly the delimiter (tab-stripped for `<<-`), keeping all
of it in the current part; then split as usual after it. A heredoc with no closing line returns the
whole command, as today. Update the docstring's *Parts of a call* to say a heredoc is split around,
not refused. Add the tests above, including an `evidence_problems()` case built from 344's or
348's shape: a `cat > x <<'EOF' … EOF` then `python3 x` call, cited as two commands, read as run.
