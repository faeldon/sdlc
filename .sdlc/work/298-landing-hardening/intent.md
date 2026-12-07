---
id: 298
slug: landing-hardening
tier: 2
impact: patch
stage: shipped
created: 2026-12-07
opened: 2026-12-07T09:34Z
updated: 2026-12-08
shipped: 2026-12-08
idea: [2026-12-07-16, 2026-12-04-36, 2026-12-04-37, 2026-12-05-2, 2026-12-05-5]
depends_on: [294, 295, 296, 301]
serves: [O6]
origin: self
fixes: [2026-12-07-16]
---

# 298 — The landing reads a wrapped recovery line, vouches the records it trusts, and closes five small gaps

## Problem

The landing code in `plugins/factory/scripts/landing.py`, which ejected the most changes in the
window the retrospective of 2026-12-07 read, has ten small faults left open on the register:

- **A recovery line it misses (2026-12-07-16).** `RECOVER_RE` (`factory.py`) and `RECOVER_START`
  (`landing.py`), read by `read_recover()`, take only a bare `- RECOVER: <path>: …` line, while an
  `- ESCALATED:` line in one pair of backticks is read through `unwrapped()`. On 2026-12-07 289's
  approver wrapped its line for an irreversible path in backticks, and `land-check` excluded 289 as
  having no recovery, so it went to `/sdlc:ship` by hand.
- **Two records nothing vouches (2026-12-04-36, 2026-12-05-5).** `build/land-<k>.untracked` and
  `runs/unrecorded` sit in the change's folder, where an agent's session could edit them, and
  `RECORD_GLOBS` leaves both out of the records ledger: a deleted `runs/unrecorded` line lets a
  reply be judged on a record whose later write failed.
- **A duplicated list (2026-12-04-37).** `_ship_args()` builds the "untracked outside the folder
  and `STATE_FILES`" list inline instead of calling `_untracked_outside()`.
- **A refusal naming the wrong command (2026-12-05-2).** `cmd_resolve()`'s conflict-marker refusal
  for a train change names `sdlc.py resolve <n> --continue`, where its siblings name
  `factory.py resolve <n> --continue`.
- **Five nits:** brace expansion in `recover_subjects()` has no cap (2026-12-04-7); the suggested
  `rm -- …` joins paths without `shlex.join` (2026-12-05-3); `_conflict_stages()` drops the mode,
  so `_replay()` can write through a symlink at a conflicted path (2026-12-07-17); `staged_gone`
  reads `_status_entries()` a second time (2026-11-20-44); a GNU or BSD grep refusal says
  "makes ugrep …" (2026-11-21-26).

## Outcome

- A `- RECOVER:` line in one pair of backticks counts as written, as an `- ESCALATED:` line does,
  so a change whose approver wrapped it isn't excluded from the landing.
- `build/land-<k>.untracked` and `runs/unrecorded` are vouched for in the records ledger by the
  code that writes them, and a copy the ledger doesn't vouch for is read as none, as for the other
  records.
- `_ship_args()` uses `_untracked_outside()`, with the same result.
- Every refusal for a train change names `factory.py resolve`.
- Each of the five nits is fixed: a capped brace expansion that refuses past its cap, quoted
  `rm` paths, no replay through a symlink, one status read, and grep-neutral wording.
- Every other behaviour of the landing is unchanged, and each fix has a test that fails without it.
- **Moves O6:** a landing stops only for what needs its person, and the records it reads as
  verdicts are ones the script wrote.
