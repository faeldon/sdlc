# Notes

- [x] `cmd_tell()`'s clash check (`re.search(rf"\b{ident_r} \(", was)`) searches the whole ledger, → nit: 2026-12-20-42
  so words that name the next id followed by ` (` (for example "R6 (the dashes)") make the next
  `tell --to direction` refuse. This was already true of a direction's own text. A
  `CLARIFIED FROM:` line holding the person's loose words makes it a little likelier. A narrower
  check would match only the start of a line. Left alone: it is outside this change's
  requirements.
- [x] `plugins/factory/agents/builder.md` line 201 runs a few characters past 100 after this → dropped: cosmetic and unlinted, and rewrapping would churn the paragraph for no gain.
  change's rewrap. Nothing lints Markdown width, and rewrapping further would cascade through the
  rest of the paragraph.
