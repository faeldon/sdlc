---
id: 284
slug: status-recommends-build
tier: 1
impact: patch
stage: shipped
created: 2026-12-05
opened: 2026-12-04T20:39Z
updated: 2026-12-06
shipped: 2026-12-06
idea: 2026-12-05-8
depends_on:
serves: [O6]
origin: self
---

# 284 — With the factory on, status recommends build for a seed, not intent

## Problem

`sdlc.py status` hard-codes every seed's command as `/sdlc:intent <id>` (the `seed()` row in
`scripts/sdlc.py`, a theme's group `/sdlc:intent <id> <id>`, and "pay down the [<theme>] nits"),
which status's `SKILL.md` repeats and the board shows; idea's, bug's and triage's reports and
descriptions name it as the next step too. So a repo with `sdlc-factory` enabled is steered to
intent, then `yes, for the factory`, then a separate `/sdlc-factory:build NNN`: two questions where
build's seed path asks one. On 2026-12-05 the supervisor still had to suggest intent for a seed,
though `/sdlc-factory:build <id>` opens and builds it behind one question.

## Outcome

- With `factory_enabled()` true, `status` names `/sdlc-factory:build <id…>` for a seed (or a group)
  that build's seed path takes, and `/sdlc:intent …` otherwise; it never names build with the
  factory off.
- A seed neither path can open names its fix instead of a command: `/sdlc:setup` when
  `.sdlc/work/` is ignored, fixing the entry when its `Issue:` line isn't `#N`. `;` batches stay
  with intent.
- idea's, bug's and triage's reports and status's `SKILL.md` defer to the command `status` names
  instead of a fixed one; their descriptions say "the change that builds it", not one command.
- Tests: with the factory enabled, a seed's and a theme group's `command` is build's; with it off,
  intent's; an ignored work dir or a malformed `Issue:` names its fix; no skill names
  `/sdlc:intent <id>` as the only way on.
- **Moves O6:** a factory repo starts a change from the register in one question.

## Affected

- **Area:** `status`'s recommendations and the skills that hand off from a seed.
- **Files & components:** `scripts/sdlc.py` (the `seed()` row, the theme group's and nits'
  `command`, a helper choosing it), `skills/status/SKILL.md`, `skills/idea/SKILL.md`,
  `skills/bug/SKILL.md`, `skills/triage/SKILL.md`, README, `docs/REFERENCE.md`, `docs/PROCESS.md`,
  `tests/test_sdlc.py` / `tests/test_skills.py`.
- **Downstream:** the person reading `status` or the board; `status --json`'s `command` field keeps
  its meaning ("the command that starts it"), only its value changes.
- **Contracts:** core knows the factory only through `factory_enabled()` and never runs
  `factory.py`; the build command is text, as intent's `yes, for the factory` is.

## Constraints

- Follows the change that opens seed 2026-12-05-7 (build taking several seeds and
  `worktree_setup`): until it lands, `status` names build only for what build takes today (one
  seed, a repo with no `worktree_setup`).
- Core keeps its copy of build's refusal rules, pinned by a test against `factory.py`'s, never by
  importing it.
- Nothing is ever recommended that would be refused.

## Open questions

- Should `status` also show intent as the alternative ("or `/sdlc:intent <id>` by hand"), or only
  the one command?

## Approach

- In `scripts/sdlc.py`, a `seed_command(ids, cfg)` choosing build when the factory is enabled and
  build's seed path would take the ids (one seed, or a group once 2026-12-05-7 lands; no
  `worktree_setup` until then), intent otherwise, or the fix when neither can; used by the `seed()`
  row and the theme's `command`, its copy of build's refusals pinned by a test against
  `cmd_seed()`.
- Reword status's `SKILL.md` (lines 3, 75–77, 188) and idea's, bug's and triage's Step 6,
  descriptions and Out of scope to "the command `status` names".
- README, REFERENCE and PROCESS where they name intent for a seed.
