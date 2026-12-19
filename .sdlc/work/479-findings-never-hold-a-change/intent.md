---
id: 479
slug: findings-never-hold-a-change
tier: 2
impact: patch
stage: shipped
created: 2026-12-20
opened: 2026-12-19T16:33Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-1
depends_on:
serves: [O3, O6]
origin: self
---

# 479 — An informational finding never holds a change in Needs you; the landing lists it and its yes records it as seen

## Problem

An agent's `- FINDING:` line is information for the person: it asks nothing of the build and
stops nothing (378 R7). Yet `needs_of()` (`scripts/sdlc.py`) turns every open finding into
`read finding D<n>` (378 R9), at `build` and at `test` alike, so `column()` puts the change in
Needs you on the board and in `status` while the note waits to be read. `decide_step()` then names
`/sdlc-factory:decide NNN`, as for a decision. On 2026-12-20, 476's D3 was a builder saying why
half its intent's Approach needed no code: the person had to stop, open a dialog and answer
`seen` before the change looked ready, although nothing in it needed them. 471 already stopped
`- FINDING: none.` from being filed, and made an escalation whose reasons are all ticked read as
Ready; a real finding still holds the card.

The landing doesn't show the finding itself either. `land_signals()` (`landing.py`) adds a
`finding` signal, `a finding no person has read: D3`, but `land_shown()` lists no finding's words,
and `land --by person` ticks the assumed decisions it confirms but never a finding, so even after a
landing the ledger reads it as unread, and nothing on the commit says it was shown.

## Outcome

- A change whose only open ledger lines are findings is where its work puts it: Building while it
  builds, and at `stage: test` with nothing else open, Ready, on the board and in `status`. Its
  `needs you:` line names no `read finding D<n>`, and `decide_step()` names no
  `/sdlc-factory:decide` for findings alone.
- The landing's question lists each unread finding of each change under its own heading
  (`Findings to read:`), by id, who raised it and its words, and its question says the yes reads
  them (`its agents' findings read as shown`), as it does for the approver's `- SHOWN:` notes.
- `land --by person` ticks each finding it showed `→ decided: seen at landing`, and the change's
  commit lists them under `Findings seen:`, so the landing's yes is the acknowledgement and the
  ledger says so.
- `/sdlc-factory:decide NNN` still offers an open finding to a person who wants to answer it
  first, with their own words if they give any, as today.

## Adds or removes

Removes the findings clause from `needs_of()`, so a finding stops deciding a column. Adds the
findings to what the landing shows and to what its yes writes, beside the `- SHOWN:` notes and the
assumed decisions it already handles; nothing new to run. The `finding` landing signal stays: a
batch holding an unread finding still never approves itself (`--by auto`), so the person's yes
is the one that reads it.

## Affected

- **Area:** core's board and `status` reading, and the factory's landing.
- **Files & components:** `scripts/sdlc.py` (`needs_of()`, `decide_step()`, their docstrings);
  `plugins/factory/scripts/landing.py` (`land_shown()`, the question's parts, `land --by person`'s
  ticks and the commit message's sections); `plugins/factory/skills/land/SKILL.md` (what the yes
  approves); `plugins/factory/skills/build/SKILL.md` and `decide/SKILL.md` where they say a finding
  is the person's to read; `docs/REFERENCE.md` and the factory README where they describe Needs
  you; tests in `tests/test_board.py`, `tests/test_status.py` and the factory's landing tests.
- **Downstream:** the person reading the board and `status`; `/sdlc-factory:land`'s question,
  which is its WAIT; the retrospective, which reads the `Close` commit's message.
- **Contracts:** a skill's WAIT step (what `/sdlc-factory:land`'s yes approves) is always Tier 2
  in `.sdlc/SDLC.md`; the ledger's line shape (`→ decided:`), read by `factory_records.py`'s
  copies and pinned by `tests/test_modules.py`; `Sdlc-Landed:` and the trailers stay as they are.

## Constraints

- A finding is never ticked by an agent, by autopilot or by `--by auto`: only the person's yes, in
  the landing or in `/sdlc-factory:decide`. Autopilot's hold on an unseen finding
  (`hold_causes()`) is unchanged.
- The supervisor still tells the person each finding the first time a reading lists it; only the
  column changes.
- A finding the person already answered in `decide` keeps their words, and the landing neither
  lists it again nor overwrites it.
- Nothing else that holds a change in Needs you moves: a blocking decision, a look, a stop, an
  escalation still open.

## Open questions

- ~~Should a finding at `stage: build` still show on the card as a badge (unread, not blocking),
  or only in the change's detail?~~ Resolved: the card's existing `N open finding(s)` meta line
  stays, read from `c.findings` and not the needs; nothing new is added.
- ~~Is `Findings seen:` the right heading on the commit, beside `Shown at landing:`, or do they
  share one section?~~ Resolved: a paragraph of its own right after `Shown at landing:`, since the
  two come from different files and speakers.
