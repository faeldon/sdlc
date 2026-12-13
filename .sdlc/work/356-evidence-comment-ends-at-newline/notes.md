# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## Built

- The intent names `tests/test_evidence.py` for the tests, but that file tests `.sdlc/evidence.py`
  (the repo's own issue counts). `command_parts()`'s tests live in `tests/test_evidence_record.py`,
  so the new tests went there.
- The intent's resolved question says a comment-only line adds no part "as a blank line adds
  none", but a blank line today leaves an empty part, which keeps the whole call as one part
  (`"a\n\nb"` is one part). This change makes a comment-only line add no part, as the intent asks,
  and leaves blank lines as they were, since the Outcome keeps "what still keeps a call whole".
  A comment after a `;` (`a; # c\nb`) leaves the same empty part as `a;\nb`, so it stays whole too.
- The existing assertion `a | b # c | d` → `("|", "b # c | d")` now reads `("|", "b")`: the
  comment's text is no part (the Outcome's second point).

## Left

- [x] A blank line in a call (`cd wt\n\npython3 x`) still keeps the whole call as one part, so a → seed: 2026-12-13-16
  citation of `python3 x` reads as never run. Agents often put a blank line between steps. A line
  holding only whitespace could add no part, as a comment-only line now does.
