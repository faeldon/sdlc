---
id: 477
slug: ansi-c-citation-matches
tier: 1
impact: patch
stage: shipped
created: 2026-12-19
opened: 2026-12-19T15:56Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-19-32
depends_on:
serves: [O3]
origin: host
closes: [474]
fixes: [2026-12-19-32]
---

# 477 — A citation with an ANSI-C escape matches the call that ran it

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

**A cited command holding `$'\u00a0'` is refused as never run, though the session ran it
(2026-12-19-32, #474).** In another repo, a behaviour reviewer ran a command holding `$'\u00a0'`
and cited it as it typed it. The tool call's JSON had already decoded `\u00a0`, so the call the
session recorded holds `$'<NBSP>'`, the character itself, while the citation holds the six
characters `\u00a0`. The evidence check compares each side by `_command_key()`
(`plugins/factory/scripts/evidence.py`), which joins `command.split()` on single spaces, and
Python's `split()` reads the NBSP as whitespace, so the recorded call becomes `$' '` while the
citation keeps `$'\u00a0'`. The two spell one shell word two ways, the refusal (`CITED_NEVER_RAN`)
quoted the call back with the escape as the character, the mend repeated the citation as typed,
and the round stopped at `reask` for a reply whose verdict and evidence were right.

## Outcome

- A `$'…'` word is compared by what the shell makes of it, on both sides: `\uXXXX`, `\UXXXXXXXX`,
  `\xHH`, octal, `\t`, `\n`, `\'`, `\\` and the rest of bash's ANSI-C escapes decoded, so a citation
  written with the escape matches the call recorded with the character, and the reverse.
- A non-breaking space, or any other non-ASCII space, inside quotes (`'…'`, `"…"` or `$'…'`) is
  part of its word, never a word break; runs of ASCII whitespace between words still collapse, as
  today.
- Every citation that passes today still passes, and one the session never ran still fails:
  `$'\u00a0'` and `$'\u00a1'` stay different.
- A refusal shows the call as the session ran it, with a non-ASCII space shown as its escape, so
  the reviewer can see what to cite.
- Tests in `tests/test_evidence.py` cover the escape on either side, NBSP inside each kind of
  quote, an unclosed `$'`, and a near miss that still fails.

## Adds or removes

Patches `_command_key()`'s normalisation; adds an ANSI-C decoder beside it. Nothing underneath
would do instead: the JSON decoding is Claude Code's, and the citation is the agent's own text.

## Affected

- **Area:** the factory's evidence check.
- **Files & components:** `plugins/factory/scripts/evidence.py` (`_command_key()` and the
  refusal's shown call), `tests/test_evidence.py`.
- **Downstream:** every builder report and behaviour check the factory reads; the citation
  digest (`_digest()`, 337 R6) changes only for a command holding a `$'…'` word or a quoted
  non-ASCII space.
- **Contracts:** nothing refused today as never run may pass unless the shell would run the same
  words; 473's `CITED_UNSPLIT` refusal reads unchanged.

## Constraints

- No command a session never ran passes.
- A command with no `$'…'` and no non-ASCII space has exactly today's key.
- Pure, no subprocess: the decode is done in Python, never by asking a shell.

## Open questions

- Does the evidence record (`build/*.evidence.md`) store calls as the session ran them, so the
  decode must run on both sides at compare time, or is there a stored key that would also change?

## Approach

Replace `_command_key()`'s `split()` with a small quote-aware tokenizer: walk the command, keep
quoted spans whole (decoding a `$'…'` span by bash's ANSI-C rules into its value, re-quoted in one
canonical form), and collapse only ASCII whitespace outside quotes. Use the same key on both
sides, the citation and each recorded call and each `command_parts()` part. Show a refusal's
calls with non-ASCII spaces escaped. Test the escape on either side, each quote kind, an unclosed
quote (keys as today's text), and a near miss.
