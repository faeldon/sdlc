---
id: 739
slug: a-held-entry-whose-id-is-taken-lands-once
tier: 2
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-30T16:11Z
updated: 2026-12-31
shipped: 2026-12-31
idea: [2026-12-30-61, 2026-12-30-50]
depends_on:
serves: [O2, O3]
origin: self
fixes: [2026-12-30-61]
---

# 739 — An entry a change holds is filed once, under a free id, however the change lands

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A change can hold new register entries, ideas, bugs or nits, in its `entries.md`, and close files them
when it lands. Each has an id by date, `YYYY-MM-DD-n`. With the register on GitHub issues, someone on
another clone can file another entry under the same id first. What happens then depends on how the
change lands.

**Landing locally, close refuses.** `_branch_register_plan()` has no rename, so close stops with
`entries.md holds 2026-12-02-1, which the register holds with other text: give the held entry a new id
from next-entry`. The person edits the id by hand, commits it and closes again. Nothing is lost, but
558's spec (R11) says both ways of landing give the entry the day's next free id by themselves.

**Landing through a pull request, a rerun files it twice.** `_pr_register()` does give the entry a
new id. It remembers nothing, though. When the run stops at or after the post, the rerun finds the
held id still taken, takes the next free id again, and files the same entry a second time. This was
run: one nit ended as both `2026-12-02-2` and `2026-12-02-3`, and close exited 0. The same spec says a
rerun after any stop writes nothing twice. A change landed directly runs the same code
(`_step_register()`).

So the two can't simply share today's code: the local close would gain the second fault.

**A direct landing's `--check` lists one step too few.** With the register on GitHub issues,
`_finish_direct()` runs a `register` step, and `_check_direct()` keeps a list of its own that leaves
it out. What the person is shown is one step short of what runs.

- **Moves O2:** an entry is filed exactly once, and the id the person is told is the one it has.
- **Moves O3:** a local close no longer stops for an id edited by hand.

## Outcome

- With the register on GitHub issues, closing a change whose held entry's id another entry took files
  it under the day's next free id, whether the change lands locally, through a pull request or
  directly. What the change's other held entries say of that id follows it.
- Stopped after any single write and run again, each of the three leaves the entry on GitHub once, and
  the rerun gives it the id the first run gave.
- Close's report names each entry filed under another id, the old id and the new, in all three ways,
  and `/sdlc:close` tells the person.
- `--check` writes nothing and records nothing. When it shows a new id, it says the id can still
  change if someone files another entry first.
- A direct landing's `--check` lists exactly the steps its finish runs, `register` among them only
  when the register is on GitHub issues. A test fails if the two lists part again.
- `./check.sh` passes.

## Adds or removes

It adds one thing to remember, the id a held entry was given, and removes a refusal, a hand edit and a
second list of steps. The memory can't be left out: the held file still says the old id after the post,
so nothing else in the clone tells a rerun which entry on GitHub is its own.

## Affected

- **Area:** close, in its three ways of landing, and the register on GitHub issues.
- **Files & components:** `scripts/closing.py` (`_branch_register_plan()`, `_close_commit()`, the
  close's own check), `scripts/land_change.py` (`_pr_register()`, `_step_register()`,
  `_check_direct()`, `_finish_direct()`), perhaps `scripts/register_github.py`, `skills/close/`,
  `docs/REFERENCE.md`, and their tests.
- **Downstream:** every host with its register on GitHub issues. A factory landing closes through the
  same code.
- **Contracts:** close's order of steps, where a rerun resumes and nothing is written twice; ids
  handed out once; the register read and written only through its backend.

## Constraints

- The id is remembered before the post, never after: a stop between the two would lose it.
- Ids given at the proposal or in `--check` are only shown. Nothing holds an id for a change that
  hasn't landed.
- An id once used, a retired entry's included, is never given again.
- A held entry whose id nobody took is filed exactly as now, with no further read of GitHub.
- A register that is unreadable still refuses before the merge where it does today, and writes
  nothing.
- The local close's `Close` commit stays the last thing written after the register, and its first
  parent stays the change's commit.
- 737 is open and changes `register_github.py` in the same area: it records the id a rename takes when
  two clones post at the same moment (`rename:<id>:<comment>`), and checks each recorded write
  against its issue. This change covers a clash seen before the post. The two must not each give one
  entry an id.

## Open questions

- ~~Where is the given id remembered?~~ Resolved: in `sdlc-register-sends.json`, written before the
  first write (R4), with the entry's text as the fallback for a clone that has no record (R5).
- ~~When a change is finished on another machine than the one that stopped, what then?~~ Resolved: it
  finds the entry by its text (R5). One edited or retired in between is filed again, a gap accepted.
- ~~Does a local close with a file register get the same rename?~~ Resolved: yes, the same code
  covers it (R2).
- ~~Should close's report name a rename `write()` makes itself alike?~~ Resolved: yes (R9).
