---
id: 715
slug: register-edits-reach-their-issue
tier: 1
impact: patch
stage: shipped
created: 2026-12-30
opened: 2026-12-30T11:58Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-40
depends_on:
serves: [O2]
origin: self
fixes: [2026-12-30-40]
---

# 715 — An edit to a register entry reaches all of its GitHub issue

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

With the register on GitHub issues, `inbox-commit` can report an edit as made when the issue doesn't
show it. Two faults, both in `scripts/register_github.py`:

- **The title stays as first filed.** `_update()` edits the entry's comment and the issue's labels,
  never the issue's title, nor the title and kind its body quotes, though that body says it is
  "rewritten at each change". A reworded or retagged seed keeps its old name in GitHub's list
  (2026-12-30-40).
- **An edit back to an earlier value is dropped.** Each write is recorded in
  `sdlc-register-sends.json` under a digest of what it writes, and `_Run.once()` skips one recorded
  `done`, for good. So once an entry has gone from A to B to A, setting it to B again writes nothing
  and still exits 0. On the test suite's fake GitHub, an entry whose priority went low, high, low,
  high ended labelled `priority:high` with `Priority: low` still in its comment, and the comment is
  what the register reads. Found on 2026-12-30 while reading the code for the first fault. No entry
  in this repo's own register is wrong today.

- **Moves O2:** an edit a person approved is on GitHub, or the command says it isn't.

## Outcome

- An `Update` or a `Set` that leaves an idea or a bug under another title or kind changes its issue's
  title and body to match, in the same run. One that leaves both as they were makes no extra call.
- An issue whose words aren't the register's keeps them: one someone else filed, and one a change has
  taken, whose title and body are the change's.
- Setting an entry back to any earlier text, priority, theme or title writes it to GitHub each time,
  and what `entries` then reads is what was approved.
- A run stopped at any write and run again still writes nothing twice, even while GitHub's listing
  lags.
- A test for each of these fails on the code as it is, or guards what must not change, and
  `./check.sh` passes.

## Adds or removes

It adds one write, the title and body of the plugin's own issue. For the second fault it removes
stale records rather than adding a check: a value that has been replaced is no longer remembered as
sent. The register file backend has neither fault and isn't touched.

## Affected

- **Area:** the register on GitHub issues.
- **Files & components:** `scripts/register_github.py` (`_Run.once()`, `_Run.edit()`,
  `_Run.labels()`, `_update()`, `_settle()`), `scripts/trackers/github.py` (`edit_holder()`),
  `docs/CONTRIBUTING.md` (*Writing a tracker*), `docs/REFERENCE.md` (the register on GitHub issues),
  `tests/test_register_github.py`.
- **Downstream:** every repo with the register on issues: `/sdlc:idea`, `/sdlc:bug`, `/sdlc:retro`
  and `/sdlc:triage` edit through this path, and close files and retires through it.
- **Contracts:** the register module's own, a write recorded before it is sent and never sent twice.
  A tracker gets text from core and decides nothing.

## Constraints

- Whose words an issue holds is decided by the member's entry and the `sdlc` label, never by the
  body alone, which its filer can edit.
- The person's text goes to `gh` as an argument of its own, never through a shell.
- A failed title write is a failed run that a rerun finishes, as each other write is.

## Open questions

## Approach

**The title and body.** `edit_holder()` takes an optional `title` beside `body`. After an update's
comment and labels, a new `_Run` step for ideas and bugs compares the issue, as read fresh for this
run, with the entry's title and `seed_body()`, and writes both when either differs, through `once()`
as the labels are. It skips an issue that carries the `sdlc` label, one an `adopt:` record names, and
one the entry was filed from (`filed_from_itself()`), read from the entry both as it was and as it
becomes, since the edit itself may drop the `Issue:` line. Compare titles as GitHub keeps them,
trimmed, so an unchanged one costs nothing.

**The dropped edit.** When a write that sets a value (`edit:<id>`, `labels:<number>`,
`body:<number>` and the new title step) is recorded `done`, the records of other values for that
same target go. The newest value stays recorded, so a rerun still skips it; a return to an older one
is sent. Check the run's own `update:` and `set:` keys too: a return to an old value must not be read
as a stopped run resuming.

**Tests**, in `tests/test_register_github.py` on its fake `gh`: a new title and a new kind each reach
the title and body; an issue someone filed and one a change holds are left alone, the first also when
the edit drops its `Issue:` line; text, priority and theme each go A, B, A, B and read back right;
and a run stopped after each write, then rerun, ends the same with no write made twice.

The tracker's doc and the reference's paragraph on edits say what an edit now writes.
