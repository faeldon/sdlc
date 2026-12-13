---
id: 356
slug: evidence-comment-ends-at-newline
tier: 1
impact: patch
stage: shipped
created: 2026-12-13
opened: 2026-12-13T10:12Z
updated: 2026-12-13
shipped: 2026-12-13
idea: 2026-12-13-10
depends_on:
serves: [O3]
origin: self
fixes: [2026-12-13-10]
---

# 356 — A `#` comment ends at its newline, so the commands after it in a call count as run

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`command_parts()` (`plugins/factory/scripts/evidence.py`) stops splitting a call at the first
unquoted `#` (the `elif ch == "#" ...: break` branch), so the rest of the whole call is one part,
not just the rest of that line. An agent's Bash call that opens with a comment line, such as
`# probe\ncat > x <<EOF\na\nEOF\npython3 x`, is read as one part, and a reply that cites
`python3 x` in its `## Evidence` reads as never run (`CITED_NEVER_RAN`), a mend for a command the
session did run. A comment on a heredoc's opening line (`cat > x <<EOF  # write it`) keeps the
call whole for the same reason. Found by the review of 352-evidence-heredoc-parts, which made
heredoc calls split; bug 2026-12-13-10.

## Outcome

- A comment runs from an unquoted `#` (at the start of a part or after whitespace) to the end of
  its line, not to the end of the call: the commands on the lines after it are parts of their own,
  as they would be with no comment.
- The comment's text is no part of any command a citation matches: `# probe\npython3 x` has the
  part `python3 x`.
- A comment on a heredoc's opening line ends at that line, and the heredoc's body is read as
  352 reads it; a `#` inside a heredoc's body, or inside quotes, is no comment.
- What still keeps a call whole stays whole, and the exit rule for the builder and resolver (a
  part counts only where the call's exit is its own) is unchanged.
- Tests in `tests/test_evidence.py` cover: a comment line before a command, a comment after a
  command on its line followed by more lines, a comment on a heredoc's opening line, a `#` inside
  quotes and inside a heredoc body, and an `evidence_problems()` case citing the command after a
  comment line as run.

## Affected

- **Area:** the factory's evidence check.
- **Files & components:** `plugins/factory/scripts/evidence.py` (`command_parts()` and its
  docstring's *Parts of a call*), `tests/test_evidence.py`.
- **Downstream:** every builder report and behaviour check the factory judges.
- **Contracts:** none. Only a citation that is a real part of a call that ran is newly read as
  run; the record and its vouching are unchanged.

## Constraints

- Never count a citation as run that no call ran, as a whole or as a part.
- Never let a part's success stand in for an exit the call doesn't tell.

## Open questions

- ~~Should a comment alone on a line leave an empty part?~~ Resolved: no; a line holding only a
  comment adds no part, as a blank line adds none.

## Approach

In `command_parts()`, replace the `#` branch's `break` with a skip to the next newline (or the
end of the command): drop the comment's text from the current part and carry on at the newline,
which the existing `;\n` branch (or the heredoc branch, when a heredoc is pending) then handles as
any line end. Keep the rule for what starts a comment (an unquoted `#` at a part's start or after
whitespace). Update the docstring's *Parts of a call* to say a comment ends at its newline. Add
the tests above.
