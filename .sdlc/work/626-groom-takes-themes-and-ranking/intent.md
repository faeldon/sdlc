---
id: 626
slug: groom-takes-themes-and-ranking
tier: 2
impact: minor
stage: shipped
created: 2026-12-27
opened: 2026-12-27T04:54Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-27-14
depends_on: [614, 616]
serves: [O7]
origin: self
---

# 626 — The groom takes over the themes pass and asks the person to rank the unranked seeds

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The register has two passes over the same entries, each with its own nudge, question and commit.
`/sdlc:idea --groom` (`skills/idea/groom.md`) checks the seeds whose code moved and proposes which
to build together; `/sdlc:idea --themes` (`skills/idea/SKILL.md`, Step 2) proposes a `Theme:` line
for every idea and bug that has none, and `status` nudges it on its own once five lack one
(`THEMELESS_NUDGE` in `scripts/sdlc.py`, the line `N ideas and bugs have no theme: /sdlc:idea
--themes proposes them`). Grouping work that can be taken on together is what a theme is for, and
the groom already proposes groups, so the person meets one job as two passes.

Nor does any pass ask the person to rank what nobody has ranked. `status` splits *Next up* into
`Ready to build`, what a person or a review weighed, and `Needs a decision`, the seeds no one has
ranked. Those wait until a retrospective re-ranks the register's ideas and bugs, or until someone
edits a `Priority:` line by hand. The groom reads every one of them against the code and says
nothing about which matter.

## Outcome

- `/sdlc:idea --groom` proposes a `Theme:` for every open idea and bug that has none, whether or not
  its code moved, in the same table and behind the same WAIT as the rest of the groom, and the one
  commit (or, on GitHub issues, the one record) carries them.
- The groom lists the `Needs a decision` seeds with the evidence for each (the milestone it fits,
  its cost and value as far as the entry and the code show, its age), for the person to rank in
  their own answers or leave unranked. A `Priority:` line is written only where the person gave it;
  the groom never proposes one.
- `--themes` is gone from `/sdlc:idea`, and `status` no longer prints its nudge: the untagged count
  is something `■ Groom due`'s pass takes up.
- The docs that name `--themes` (`docs/REFERENCE.md`, `skills/status/SKILL.md`, `skills/bug/SKILL.md`)
  name the groom instead, and the tests that pin the old pass pin the new one.

## Adds or removes

It removes a pass, an argument and a status nudge, and adds two parts to an existing pass: themes
for untagged entries, and a ranking question. Removing the themes pass outright would leave new
entries untagged except as `/sdlc:idea` and `/sdlc:bug` tag them when filed, so the groom takes its
job rather than nobody. The ranking part adds a question to the groom; nothing underneath does it
today but the retrospective, which runs far less often than the groom.

## Affected

- **Area:** the register's passes: the idea skill and the script's register commands.
- **Files & components:** `skills/idea/SKILL.md`, `skills/idea/groom.md`, `scripts/sdlc.py`
  (`THEMELESS_NUDGE` and status's line, `cmd_groom()`'s facts, `_groom_refusals()`, the groom's
  `inbox-commit --groomed` path), `skills/status/SKILL.md`, `skills/bug/SKILL.md`,
  `docs/REFERENCE.md`, `tests/test_next_up.py`, `tests/test_skills.py`, the groom's tests.
- **Downstream:** every host that types `/sdlc:idea --themes`, or reads status's themes line; the
  groom's WAIT, which now approves theme and priority lines too; a register on GitHub issues, where
  the groom's edits are made on issues.
- **Contracts:** a skill's WAIT step (what the groom's yes approves); a skill argument a host
  already uses (`--themes`); `_groom_refusals()`, which refuses any edit of a bug's words today,
  while `--themes` was the one edit of a bug that isn't `/sdlc:bug`'s.

## Constraints

- A priority is the person's: the groom never proposes or writes a `Priority:` line they didn't
  give, and a seed they leave unranked stays under `Needs a decision`.
- The groom still never edits a bug's or a nit's words, nor any entry's tag; a `Theme:` (and a
  `Priority:` the person gave) is the only line it adds to a bug.
- One WAIT, one commit for the groom, as now; a groom whose every row is `keep` and which adds no
  theme or priority stays the `Groom register` record that changes nothing.
- The register on GitHub issues gets the same pass, through the same backend interface.

## Open questions

- ~~Does the groom write themes and priorities through `Set <id> Theme:` and `Set <id> Priority:`
  lines, which `inbox-commit` already takes from the retrospective (`skills/retro/SKILL.md`, Step 6),
  and does `_groom_refusals()` let a `Set` line through on a bug while still refusing its words?~~
  Resolved: through `Set` lines (a reworded idea carries them in its `Update`), and
  `_groom_refusals()` lets a bug's `RERANK_KEYS` lines alone through (spec R1, R7).
- ~~The retrospective already proposes `Priority:` lines for the person to approve. Does the groom's
  rule (the person ranks, the groom never proposes) leave the retrospective's re-rank as it is, and
  say why the two differ?~~ Resolved: the retrospective's re-rank stays; it ranks from a direction
  the person has just set, and the groom has no such decision behind it (spec, Alternatives).
- ~~How the person gives a ranking in the groom: a typed answer per seed, or one table they edit at
  `edit a row`, within the one WAIT the skill may have.~~ Resolved: at `edit a row`, which the
  no-edit question offers too (spec R6, R8).
- Is the themes part of the groom due on its own (status's `Groom due` counts closes, not untagged
  entries), or do untagged entries simply wait for the next groom?
- ~~`--themes` typed after the change: refused with a line naming `--groom`, or read as an idea in the
  person's words, as any other argument is?~~ Resolved: refused, as any `--` argument the skill
  doesn't take, naming `--retire` and `--groom` (spec R9).
