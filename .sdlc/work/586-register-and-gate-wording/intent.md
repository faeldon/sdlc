---
id: 586
slug: register-and-gate-wording
tier: 1
impact: none
stage: shipped
created: 2026-12-26
opened: 2026-12-26T02:22Z
updated: 2026-12-26
shipped: 2026-12-26
idea: [2026-12-25-2, 2026-12-25-12]
depends_on:
serves: [O2]
origin: self
---

# 586 — Say close retires a seed, and name the bisect attempt in the gate clause

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two texts say something the code stopped doing. Each was left undone by the change that moved
the code, and carried forward when it landed.

- **Where a seed leaves the register (2026-12-25-2, from 553):** since 553, ship and the factory's
  landing only hold what a change files or retires, in its `entries.md`. Close takes the entry out
  of the register, in its `Close` commit (`held_entries()`, `_close_commit()`). These places still
  say ship does it:
  - **The guide:** `guide/process.md`, under *Seeds*: "When `/sdlc:ship` closes a seed,
    `sdlc.py ship` deletes the entry its `idea:` names and stages it with the rest of the change".
  - **The template:** `templates/inbox.md`'s note: "that change's commit deletes the entry".
  - **The idea skill:** `skills/idea/SKILL.md`, in three places: "its change removes it at ship"
    and "that change's to retire at ship" in *Editing or retiring instead*, and "its change takes
    it out of the register at ship" in *Themes for what has none*.
  - **The refusals:** the ones `inbox-commit` prints in `scripts/sdlc.py`: "its change removes it
    at ship, or /sdlc:drop says why not" and "its change retires it at ship". `tests/test_bugs.py`
    pins them word for word.

  A person or agent reading any of these looks for the register edit on the change's own commit,
  where it never is.
- **The gate clause in the factory's prompts (2026-12-25-12, from 564):** every reviewer prompt
  and the arbiter's (`plugins/factory/agents/*.md`) say a round's gate is `Scope: round` "(a
  landing round always runs `check`)". Since 564 a red tip is bisected, so a change under it holds
  `Scope: bisect` attempts in its own `build/land-<n>.gate.md`. A landing reviewer reading that
  record could take a bisect attempt for the landing's gate, which is the tip's `check`.

## Outcome

- Every place above says close takes the entry out of the register, in its `Close` commit, from
  what the change holds in `entries.md`. `grep -rn "at ship" skills/idea/SKILL.md` and the
  refusals name no register edit at ship.
- Each reviewer and arbiter prompt's clause also says a `Scope: bisect` attempt in a landing's
  gate record is the bisect's, which lands nothing, never the landing's gate.
- `./check.sh` passes, with the pinned refusal texts in `tests/test_bugs.py` updated to match.
- `sdlc.py drift` reports nothing for this repo after the guide edit.
- **Moves O2:** a seed's way out of the register reads as it happens, so nobody hunts for it on
  the wrong commit.

## Adds or removes

Nothing is added: it corrects wording in six files and the tests that pin two of them. No
behaviour changes.

## Approach

**The wording.**

- **`guide/process.md`, *Seeds*:** the open change's `idea:` line marks the seed taken. Close
  takes the entry out of the register in the change's `Close` commit (on GitHub issues, it closes
  the seed's issue), and history keeps the rest.
- **`templates/inbox.md`'s note:** "that change's close removes the entry, in its `Close`
  commit".
- **`skills/idea/SKILL.md`:** each of the three sentences says "close", not "ship".
- **The two refusals in `cmd_inbox_commit()`'s check:** "its change's close removes it" and "its
  change's close retires it", each kept otherwise as it is. Update `tests/test_bugs.py`'s pinned
  strings to match.

**The prompts.** In each of the eight reviewer prompts and the arbiter's, extend the parenthesis
once, in the same words everywhere: "(a landing round always runs `check`; a `Scope: bisect`
attempt in its record is the bisect's, which lands nothing)". Keep the files' shared block
identical where a test pins it (`tests/test_skills.py`).

**The record.**

- The guide edit needs `uv run --quiet --script scripts/sdlc.py record`, run from the change's own
  checkout, so `.sdlc/setup.json` matches what it ships. The gate fails while `sdlc.py drift`
  reports anything.
- `templates/` is `[review] irreversible`, so the change needs a `- RECOVER:` line. Reverting the
  commit restores the old note, and no host's copy reads it.
