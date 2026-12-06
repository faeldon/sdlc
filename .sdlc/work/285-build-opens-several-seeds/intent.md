---
id: 285
slug: build-opens-several-seeds
tier: 2
impact: minor
stage: shipped
created: 2026-12-05
opened: 2026-12-04T20:43Z
updated: 2026-12-06
shipped: 2026-12-06
idea: 2026-12-05-7
depends_on:
serves: [O6]
origin: self
---

# 285 — Build opens several seeds as one change, and runs worktree_setup after its yes

## Problem

`/sdlc-factory:build` opens one seed only. `cmd_seed()` in `plugins/factory/scripts/factory.py`
refuses a `;` batch and any argument that isn't one register id (`ENTRY_ID_RE`), so a theme's ideas,
which `sdlc.py status` offers as one change (`/sdlc:intent <id> <id>`), and "pay down the [theme]
nits" can only start through `/sdlc:intent` and its `yes, for the factory`, then a second
`/sdlc-factory:build NNN`: two questions where the seed path asks one.

`seed` also refuses any repo that sets `commands.worktree_setup` ("a host command the factory never
runs"), so in such a repo no seed can start through build at all, though `/sdlc:intent` runs the same
command after its own yes (its Step 5). Until build takes both, `status` can't recommend build for a
seed when the factory is on (seed 2026-12-05-8, which waits on this one).

## Outcome

- `/sdlc-factory:build <id> <id> …` opens the named seeds as one change behind its one question, as
  `/sdlc:intent <id> <id>` does: every idea on the intent's `idea:` line, every bug on `fixes:`,
  every issue on `closes:`, drafted, shown and opened the way a single seed is.
- Build takes a theme's nits as one change too, each nit on the intent's `Nits taken in:` line (a
  Tier 1's Approach, or the spec's Requirements), so `status`'s "pay down the [theme] nits" has a
  build form.
- In a repo with `commands.worktree_setup`, `seed` no longer refuses: `open-seed` runs it after the
  yes, from the main checkout, as `/sdlc:intent` does, and the question names the command, so the
  yes covers it. A failed setup is reported, not a stop, as intent's is.
- A `;` batch is still refused, pointing to `/sdlc:intent`.
- Tests: a two-idea seed opens one change with both ids on `idea:`; a bug and an idea together land
  on `idea:` and `fixes:`; a nit group lands on `Nits taken in:`; a repo with `worktree_setup` runs it
  after `open-seed`'s `new` and never before the yes; the question names it.
- **Moves O6:** a factory change starts from the register in one question, whatever the seed.

## Affected

- **Area:** the factory's seed path.
- **Files & components:** `plugins/factory/scripts/factory.py` (`cmd_seed()`, `cmd_seed_spec()`,
  `cmd_seed_start()`, `cmd_open_seed()`, `seed_folder()`, `seed_question()`, `seeded_intent()`),
  `plugins/factory/skills/build/SKILL.md` (the seed section and its WAIT, `argument-hint`, the
  description), `plugins/factory/README.md`, `AGENTS.md` (the factory paragraph and *Writes before
  a WAIT*), `docs/REFERENCE.md` where it names the seed path, `tests/test_seed*.py`.
- **Downstream:** a person running build from the register; `sdlc.py status`'s commands once
  2026-12-05-8 lands; the board, which reads the seed folder.
- **Contracts:** the factory runs a host's command only in `_run_check()` (`check`, `build`):
  `worktree_setup` becomes a third, run once after a person's yes, never by an agent or autopilot.
  The seed path's no-write-before-the-yes rule (AGENTS.md, *Writes before a WAIT*). Build's WAIT
  (one heading, the question worded by the script, its preview).

## Constraints

- Nothing exists but the seed folder before the yes: no `new`, no issue, no `worktree_setup` run.
- `worktree_setup` runs only through `open-seed`, after the person's yes, from the main checkout,
  never under autopilot (which never opens a seed with it unless its own policy says so).
- A seed id already taken by an open change, or any id that isn't an open seed, refuses the whole
  group, writing nothing.
- `open-seed` stays safe to rerun after a stop part way, never running `new` or `worktree_setup`
  twice.

## Open questions

- ~~What names the seed folder for a group: the ids joined, the first id, or a hash of the set?~~ Resolved: the first id, the group's lead (spec R1, Design).
- ~~Does a nit group take the theme (`build --nits <theme>`) or the nits' ids?~~ Resolved: the nits' ids; a theme shorthand is left for a seed of its own (spec R1, questions).
- ~~Does a mixed group (ideas, bugs and nits) open as one change, or only one kind at a time?~~ Resolved: one change, as `/sdlc:intent <id> <id>` takes any kinds (spec R8, Alternatives).
- ~~Should autopilot, which opens seeds by itself, ever run `worktree_setup`, or keep refusing such a
  repo?~~ Resolved: out of scope; `open-seed` refuses under autopilot (spec R11), and autopilot's own opening is a change of its own.
