---
id: 414
slug: evidence-splits-blank-lines-and-redacts-replies
tier: 1
impact: patch
stage: shipped
created: 2026-12-17
opened: 2026-12-16T22:37Z
updated: 2026-12-17
shipped: 2026-12-17
idea: [2026-12-13-16, 2026-12-13-11]
depends_on:
serves: [O3]
origin: self
---

# 414 — The evidence check splits a call at a blank line, and a filed reply is redacted as its record is

## Problem

Two gaps left in the factory's evidence handling (`plugins/factory/scripts/evidence.py` and
`factory.py`), each carried forward by the change that found it:

- **A blank line keeps a call whole (2026-12-13-16).** `command_parts()` splits a call into its
  parts at `;`, `&&`, `||`, `|` and newlines, and since 356 a comment-only line adds no part. A
  line holding only whitespace still keeps the whole call as one part, so in a call like
  `cd wt\n\npython3 x` a citation of `python3 x` reads as "the session never ran it". Agents often
  put a blank line between steps, and each such citation costs a mend.
- **A filed reply isn't redacted with the host's patterns (2026-12-13-11).** A reply
  (`build/round-N.md`, a behaviour check) is filed through `_placeholders()` (`factory.py` ~4895)
  but not through the base branch's `[evidence] redact` patterns, which the evidence record already
  applies (354). So a citation holding text a host's own content check refuses stays in the
  committed reply, though the record beside it is redacted. 354's build left a default decision
  noting it: filed replies could be redacted in `_defused()`'s path, with `forbidden_lines()`
  naming any host match before approve.

## Outcome

- A line holding only whitespace ends a part, as a comment-only line does: a citation of the
  command after a blank line matches that command's run, and its exit is read as for any part.
  A citation of the whole call still matches as before.
- A filed reply is written with each match of the base branch's `[evidence] redact` patterns
  replaced as the record replaces it, by the same reader (`factory.evidence_redact()`), so reply
  and record never disagree; a reply with no match is filed byte for byte as today.
- The evidence judge still matches a reply's citations to the record's runs after both are
  redacted, so a redacted citation never reads as never run.
- Tests pin each: a blank-line call whose second command is cited, and a reply holding a host
  pattern filed redacted while its citation still matches.
- `./check.sh` passes.
- **Moves O3:** fewer evidence mends, and no committed reply carrying text the host's own check
  refuses.

## Affected

- **Area:** the factory's evidence check and reply filing.
- **Files & components:** `plugins/factory/scripts/evidence.py` (`command_parts()` and its
  docstring's rules), `plugins/factory/scripts/factory.py` (`_defused()` or wherever a reply is
  filed, `forbidden_lines()`), and the evidence tests.
- **Downstream:** every builder report and behaviour check; `factory.py`'s `mend_causes()`.
- **Contracts:** `evidence.py`'s docstring states the judge's rules once; the record is vouched and
  never rewritten; `evidence_redact()` is the one reader of `[evidence] redact`.

## Constraints

- No command splits differently except at a whitespace-only line, and a heredoc body keeps its
  lines (356's rule).
- Nothing already filed is rewritten.

## Open questions

None.

## Approach

In `command_parts()`, treat a line holding only whitespace as a separator, as the comment-only
line is, outside heredoc bodies and open quotes; update the module docstring's *Parts of a call*
rule. Where a reply is filed, apply `evidence_redact()`'s patterns after `_placeholders()`, and
have `forbidden_lines()` report a host match left in a reply before approve. Add a test for each.
