---
id: 412
slug: three-guards-the-factory-lacks
tier: 1
impact: patch
stage: shipped
created: 2026-12-17
opened: 2026-12-16T22:33Z
updated: 2026-12-17
shipped: 2026-12-17
idea: [2026-12-14-23, 2026-12-15-3, 2026-12-16-12]
depends_on:
serves: [O3, O6]
origin: self
closes: [394]
---

# 412 — Three guards the factory lacks: a nit claimed twice, a removed direction, a register edited on a branch

## Problem

Three checks the factory makes too late, or not at all, each found by an earlier change or a host:

- **A nit taken in beyond the group can be claimed twice (2026-12-14-23).** `start` refuses a seed
  group whose drafts take in a nit another open change already claims (`nits_beyond()`,
  `_seed_nits()`, 371 R14), but `open-seed` (`cmd_open_seed()`, `plugins/factory/scripts/factory.py`)
  doesn't check again at the yes. A change opened between the question and the yes can claim the
  same nit, and both would then retire it at landing.
- **A builder that removes a direction told mid-session goes unnoticed (2026-12-15-3).**
  `session_edits()` compares each watched file's text as the session started with its text as it
  ended. A builder that removes a direction `tell` wrote into `decisions.md` during its session,
  leaving exactly the text the session started with, reads as no change, so the person's direction
  is lost without a stop. 378's notes name the fix: note the records ledger's newest person's-write
  row for the change when the session starts, and stop when one was added during the session but
  the file ends as it began.
- **A build that edits the register reaches the landing before it's refused (2026-12-16-12,
  #394).** A change's branch never edits `.sdlc/work/inbox.md`, but that rule is checked only at the
  landing's `commit`, after the build, every review round and the approver have read a diff that
  can never land. One host saw two changes "fix" a red check by editing the register on their
  branch; each reached ready and was refused at `commit`, one at the cost of an escalation and a
  paid reask.

## Outcome

- `open-seed` refuses, writing nothing, a group whose drafts take in a nit beyond the group that an
  open change has claimed since `start` asked, naming the nit and the change, as `start` refuses it.
- A builder or resolver session that removes a direction the person told during that session is a
  stop, recorded as `session_edits()` records its other stops (`runs/edited.md`, vouched), with
  words naming the direction; a session that leaves the direction in place, or a direction told
  before the session started, changes nothing.
- A round whose working tree changes the register is stopped before any reviewer reads it (at
  `gate` or `verdicts`), naming the file and the way out: entries go in the change's `entries.md`,
  which close files. The builder's brief says the same beside "never commit".
- Tests pin each: a nit claimed between `start` and `open-seed`, a direction removed during a
  session, and a round whose diff touches the register.
- `./check.sh` passes.
- **Moves O3:** a change meant to be refused is refused at its first gate, not after every review.
- **Moves O6:** the person's direction can't be silently undone by an agent.

## Affected

- **Area:** the factory's seed path, its session-edit check and its round gate.
- **Files & components:** `plugins/factory/scripts/factory.py` (`cmd_open_seed()`,
  `session_edits()` and its caller in `agent`, `verdicts` or `gate`), `plugins/factory/agents/builder.md`,
  the factory README if it lists the stops, and tests beside each.
- **Downstream:** every factory build and seed group; autopilot, which takes the same stops.
- **Contracts:** `session_edits()` reads a change chaining through person's-write rows as the
  person's, never the agent's; the records ledger is the vouching source; `verdicts` reads only the
  state files it lists (a new one would be named there); a new stop's `way` follows the existing
  rules, and `STEPS`/`WAYS` change only if a new one is needed, with the README's table.

## Constraints

- No register edit by the factory: the check refuses, it never restores the file.
- A direction the person removes themselves (by `tell` or by hand) is no agent's stop.

## Open questions

- Should the register check live in `gate` (before the gate runs) or in `verdicts` (as a problem
  that stops the round)? The builder picks the one that keeps `STEPS` and `WAYS` unchanged, and says
  why in `plan.md`.

## Approach

In `cmd_open_seed()`, rerun the beyond-group nit check `start` makes (`nits_beyond()` against
`_seed_nits()`) before `new`, refusing with `start`'s words. Where `agent` starts a builder or
resolver session, note the newest person's-write ledger row for the change; in `session_edits()`,
when a row was added during the session but `decisions.md` ends with that direction's line gone,
record a stop naming it. In `verdicts` (or `gate`), when the round's tree changes the register
relative to the change's base, add a problem naming `.sdlc/work/inbox.md` and `entries.md`. Add the
rule to `builder.md` beside "never commit".
