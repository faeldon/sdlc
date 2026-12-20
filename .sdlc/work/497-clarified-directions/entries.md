# 497-clarified-directions — entries

## [2026-12-20-42] [nit] Narrow `tell`'s next-id clash check to the start of a line

Left undone by 497-clarified-directions, filed as a nit when it landed: `cmd_tell()`'s clash check (`re.search(rf"\b{ident_r} \(", was)`) searches the whole ledger, so words that name the next id followed by ` (` (for example "R6 (the dashes)") make the next `tell --to direction` refuse. This was already true of a direction's own text. A `CLARIFIED FROM:` line holding the person's loose words makes it a little likelier. A narrower check would match only the start of a line. Left alone: it is outside this change's requirements.
See .sdlc/work/497-clarified-directions/notes.md in its commit.

Theme: factory
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 497-clarified-directions
