---
id: 846
slug: cards-follow-the-work
tier: 2
impact: patch
stage: shipped
created: 2027-01-02
opened: 2027-01-02T00:09Z
updated: 2027-01-02
shipped: 2027-01-02
idea: [2027-01-02-7, 2027-01-02-2]
depends_on:
serves: [O6]
origin: host
fixes: [2027-01-02-7, 2027-01-02-2]
---

# 846 — A change being fixed after a stopped landing shows as building, then ready, and a retired seed's draft leaves the board

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two kinds of card stay where they were after the work has moved on, on the board and in
`/sdlc:status`.

- **A change whose landing stopped stays under Needs you (2027-01-02-7).** A patch round fixes it,
  and the change still asks for its person, though nothing is theirs to do. Once the round is done,
  the card says `Landing stopped at gate · fix it, then land again`, when the fix is made and only
  the landing is left. A person using the plugin in another repo reported it, and both were
  reproduced in a scratch repo. The stop is recorded in `runs/land-step.md`, which a patch round
  never changes, and `needs_of()` in `scripts/sdlc.py` asks for the person whenever that record
  exists.
- **A change a train put back shows less still.** With no recorded stop, it is under Landing while a
  patch round runs and after it is done. When its patch round stops, no need names the round or
  why.
- **A retired seed's draft stays under Designing (2027-01-02-2).** Retiring a seed whose build was
  being prepared leaves its draft folder behind. Its card stays on the board, and a seed still open
  in the same draft reads `held by seed <id>'s draft`, so the factory won't build it on its own.
  `run_records.seed_draft()` decides from the folder alone and never looks at the register.

## Outcome

On the board and in `/sdlc:status` alike:

- A change whose landing stopped, or that a train put back, is under Building while a patch round
  opened since runs on it, and under Ready once that round is done. Its card then says the fix is
  done and names the landing as the next step, never `fix it`.
- When that round stops instead, the change is under Needs you, naming the round and why it stopped.
- A landing that stops after the round puts the change back under Needs you, as today. So does a
  stop no patch round has been opened for.
- A draft whose seeds have all left the register shows no card and holds no seed. A draft with some
  of its seeds retired keeps its card, says which have gone, and those no longer count as part of
  the group.
- When the register can't be read, every draft's card stays, so a failed read never hides a live
  draft.
- Tests show each, and `./check.sh` passes.
- **Moves O6:** a factory-built change asks for its person only when something is theirs to do.

## Adds or removes

It adds no config key, command or refusal. It changes two rules underneath: what clears a stopped
landing's need, and which draft folders count as live. Having a patch round delete the stop's record
would be smaller, but the landing and the retrospective read that record, and a round that stopped
would lose why the landing did. Having a retirement delete the draft folder would be smaller too,
but the folder may hold a spec draft someone paid for.

## Affected

- **Area:** the board, `status`, and the factory's seed path.
- **Files & components:** `scripts/sdlc.py` (`needs_of()`, `column()`, `patching_step()`,
  `seed_context()`, `cli_status()`), `scripts/board.py` (`yours()`, `next_action()`, the seed
  drafts), `scripts/board.html` if a card's words need it, `scripts/run_records.py` (the stop, the
  patch round and the draft readers), `plugins/factory/scripts/factory.py` (`_other_folders()`),
  `plugins/factory/scripts/patch_round.py` if a round records the stop it answers,
  `docs/REFERENCE.md`, `skills/status/SKILL.md` and `tests/`.
- **Downstream:** every host's board and `/sdlc:status`, and the supervisor, which takes its next
  step from them.
- **Contracts:** `column()` and `needs_of()` are the one rule the board and `status` share, and read
  nothing themselves. `run_records.py` stays pure. `seed_command()` is a copy of `factory.py`'s
  refusals, pinned by a test. `PATCH_LIFECYCLE`'s readers each have a cell for every state. No
  landing rule changes: what a landing takes, refuses or asks is as today.

## Constraints

- A stop is cleared only by a patch round opened after it. A round done before the landing stopped
  clears nothing.
- A record written before this change still reads, and an older copy of either script still reads
  what this one writes. Where the order of a stop and a round can't be told, the change stays under
  Needs you.
- Nothing is deleted: a retired seed's draft folder stays until `--discard`.
- Reading the register for the board and `status` adds no network call beyond those they make now.

## Open questions

- ~~How is a patch round known to have been opened after the stop?~~ Resolved: by number. Each stop
  records how many patch rounds came before it, and a later round has a higher number (R1, R3).
- ~~Does a round a train set aside (`aside`) leave the stop as it was?~~ Resolved: yes, it counts as
  no round (R3).
- ~~What should a done round show after a stop a code fix can't answer, such as a branch behind the
  base?~~ Resolved: Ready, naming the landing, which checks it again (R6).
- ~~Ready is described as "nothing committed", and a put-back change is committed on its branch. What
  should its description say?~~ Resolved: built and checked, waiting for its landing (R9).
- ~~Does a seed taken up by `/sdlc:intent`, after its draft was prepared, leave the same card beside
  its change's?~~ Resolved: yes, and the same rule covers it: a seed an open change takes counts as
  gone (R10).
