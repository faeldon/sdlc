---
id: 504
slug: hook-names-and-tell-clash
tier: 1
impact: patch
stage: shipped
created: 2026-12-21
opened: 2026-12-21T09:43Z
updated: 2026-12-21
shipped: 2026-12-21
idea:
depends_on:
serves: none
origin: self
---

# 504 — Name-led hook lines, and a line-start clash check in tell

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two small things in `plugins/factory/scripts/factory.py`, each left by a landing:

- **`instruct --hook` prints each open instruction by its words, not its name.** `cmd_instruct_hook()`
  writes `- S1 #1: <words>` for each open line. 494 gave instructions short names, and `status`
  (`instruction_line()` in `scripts/sdlc.py`) and the board lead with the name and put the words
  under it. After a context summary, the hook is the first place the supervisor reads the
  instructions again, and there they look different from `status`. A long instruction's words
  fill the session's context where the name would be one line.
- **`tell`'s next-id clash check searches the whole ledger.** `cmd_tell()` refuses a direction
  when `re.search(rf"\b{ident_r} \(", was)` matches anywhere in `decisions.md`. A person's words
  that happen to say `R6 (the dashes)` therefore make the next `tell --to direction` refuse with
  "R6 is in decisions.md already". A `CLARIFIED FROM:` line holding the person's loose words (497)
  makes that a little likelier. The id is only ever written at the start of a ledger line
  (`- [x] R<n> (`), so that is the only place a real clash can be.

## Outcome

- With a named instruction open, `instruct --hook`'s line for it leads with the name
  (`- S1 #1: Build the newer milestones`), and its words follow on indented lines, as in `status`.
  A line with no name still prints its words, as today. A test in `tests/test_supervisor.py` pins
  both forms, and the rank order the hook already keeps.
- `tell --to direction` takes a direction when `decisions.md` mentions `R<n> (` only inside a
  line's text. It still refuses when a line starts with that id (`- [x] R<n> (` or `- [ ] R<n> (`).
  A test pins both.

## Adds or removes

Nothing is added. The hook's line takes the form `status` already uses, and the clash check's
pattern is narrowed to what the ledger writes. There's nothing underneath to remove instead: the
hook keeps its own print, and the check is still needed for a real clash.

## Affected

- `cmd_instruct_hook()` and `cmd_tell()` in `plugins/factory/scripts/factory.py`, and their tests
  in `tests/test_supervisor.py`.
- Readers: the supervisor session after a context summary (the hook's text) and the person's
  `tell` from the build skill. No host file or key changes meaning. It waits on no open change.

## Constraints

- The hook still writes nothing, opens no lock, exits 0 whatever it meets, and prints nothing in
  an agent's session (485 R12).
- `tell` still refuses inside an agent's session, and still refuses a real clash, before it
  writes anything.

## Approach

In `cmd_instruct_hook()`, when a line has a `name`, print `- <id><rank>: <name>` and each line of
its words indented beneath. With no name, print as today. Anchor `cmd_tell()`'s check to a ledger
line's start: `re.search(rf"^\s*- \[[ x]\] {ident_r} \(", was, re.M)`. Extend the hook test and add
a `tell` test with an in-text `R<n> (`.

Nits taken in: 2026-12-20-39, 2026-12-20-42.

## Open questions

- Should the hook also print a clarified line's own words and its how-to-check words, as `status`
  does, or only the name and its words?
