---
id: 245
slug: board-shows-what-runs
tier: 2
impact: minor
stage: shipped
created: 2026-12-04
opened: 2026-12-04T02:48Z
updated: 2026-12-04
shipped: 2026-12-04
idea: [2026-12-04-8, 2026-11-21-34]
depends_on:
fixes: [2026-11-22-37]
serves: [O6]
origin: host
---

# 245 — The board shows what is running, and only what needs you under Needs you

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The board misreports a change's state three ways, each of which leaves a person looking at it
unable to tell "waiting on you" from "running":

- **A stale `sdlc.py` errors every card (2026-11-22-37).** `board.py` is reloaded on each request
  (`_load_board()`, `sdlc.py:7002`), but the board keeps the `sdlc.py` it started with. After a
  landing changes `sdlc.py`, every card errors (seen: `'_Names' object has no attribute
  '_park_deadline_at'`) and shows under Needs you until someone restarts the board, as this
  repo's own session did by hand after each landing that touched `sdlc.py`.
- **A ship done by hand reads as Needs you (2026-12-04-8).** While a change was shipped by hand
  (rebase, fixes, gates, five review rounds, about two hours), its card stayed under Needs you. The
  board reads only the change's files (`stage: test`, `DECISION: ESCALATE`, `STEP: done`), and
  `/sdlc:ship` writes nothing it watches until `sdlc.py ship` stamps it shipped at the end. The
  factory closed the same gap for mends (23a75e2).
- **An autopilot run is invisible (2026-11-21-34).** Nothing on the board says
  `/sdlc-factory:autopilot` is running: its time, its cost against its cap, its risk budgets, the
  wave under way, or the changes it opened, built, landed and parked. Nothing marks a card autopilot
  opened apart from one the person started.

## Outcome

- When `sdlc.py` has changed since the board loaded it, the board reloads it or says plainly it
  needs a restart; it never shows errored cards under Needs you.
- Ship's own script steps (`base`/`resolve`, `preflight`, `gate`/`accept`, `findings`, `preflight
  --question`) write a step marker the board reads, `shipping: <rebase | gate | review | asking>`,
  so a change being shipped shows as shipping, and "Needs you" means only ship's question is open.
- While autopilot runs, a red border and a band at the top show its time used and left, its cost
  against its cap, each risk budget against its limit, the wave under way, and the changes it has
  opened, built, landed and parked, with its calls waiting for review linked to the escalations
  file. It is read from autopilot's run state in the git common dir, read-only, as the board reads
  the train's run lock today, never created or written. Once the run stops, the band says how it
  ended and where its summary is. A card autopilot opened carries a small mark.
- **Moves O6:** the board says what is running unattended and what is waiting, so "Needs you" is
  only ever a real question.

## Affected

- `scripts/board.py` and `scripts/board.html` (`[ui]` paths, so the UI and UX reviewers join);
  `scripts/sdlc.py`: `_load_board()`, the board's state, and the `column()`/`needs_of()` rule
  `status` shares.
- Ship's script steps in `sdlc.py` and `skills/ship/SKILL.md`, wherever a marker is written.
- `scripts/factory_records.py`, if the board reads autopilot's state through a pinned copy.
- The board fixture under `tests/fixtures/board/`, and `docs/REFERENCE.md` (*The board*).
- Read by anyone running `/sdlc:dashboard` in any host, and, through `column()`, `/sdlc:status`.

## Constraints

- The board writes nothing, serves `127.0.0.1` only, and opens autopilot's state and the train's
  lock read-only, never creating either.
- The page builds every node with `textContent`, never from a string of HTML.
- Core reads factory records only through `factory_records.py`'s pinned copies, never imports
  `factory.py`.
- `status` and the board keep one rule for columns (`column()`), so a change sits under the same
  heading in both.
- A ship marker is a run record: it never reaches the change's commit as an artifact, or is removed
  before ship commits.

## Open questions

- ~~A stale `sdlc.py`: reload in place, or refuse and say "restart me"?~~ Resolved: reload as a
  pair, and keep the old pair saying "restart the board" when the fresh one won't load (spec R1–R2).
- ~~Where does ship's marker live, and how is it cleared when a ship is interrupted?~~ Resolved:
  the git common dir, one file per change, removed by `ship` and stale after 3 hours (spec R3–R6).
- ~~The autopilot band: keep it or split it?~~ Resolved: kept, as part C, built last (spec
  R11–R18).
