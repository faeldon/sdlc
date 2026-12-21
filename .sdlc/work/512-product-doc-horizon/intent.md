---
id: 512
slug: product-doc-horizon
tier: 1
impact: minor
stage: shipped
created: 2026-12-21
opened: 2026-12-21T12:50Z
updated: 2026-12-21
shipped: 2026-12-21
idea: 2026-12-21-7
depends_on:
serves: [O4]
origin: self
---

# 512 — A Horizon section in the product doc for long-term ideas

## Problem

A long-term idea, a concept or a stage of a roadmap that nobody will build for months, has
nowhere to live but the register, `.sdlc/work/inbox.md`. There every entry reads as work pending:
`status` lists it under *Next up* (a `Priority: low` one is still counted, as `(16 low)`), the
retrospective's direction pass re-ranks it, and a person who works the register down towards
empty feels it as something owed. On 2026-12-21 this repo retired two such entries for that
reason: `2026-11-21-33`, autopilot levels 2 to 4 (releases, retrospectives, direction), as
superseded, and `2026-10-24-6`, landing through pull requests, as declined, then filed the second
again (`2026-12-21-6`) once it was clear it was meant to wait, not to go. Retiring a concept
loses the roadmap it gives; keeping it in the register keeps a pressure it hasn't earned.

The product doc (`defaults/PRODUCT.md`, a host's `.sdlc/PRODUCT.md`) is the doc that already
holds what is believed but not yet built (its `## Bets`), the plugin reads only its `- O<n>.`
outcome lines, and the retrospective reads it whole when it sets direction but never edits its
prose. It has no place for an idea the product is heading towards.

## Outcome

- `defaults/PRODUCT.md` has a `## Horizon` section after `## Bets`, with a `<…>` prompt saying
  what goes there: long-term ideas, each a short paragraph, with no ids, priorities or themes,
  and that nothing in the plugin counts them. `tests/test_defaults.py` passes on its shape, and
  `.sdlc/setup.json` is recorded again, so `sdlc.py drift` reports nothing here and a host's
  setup proposes the new block.
- The retrospective's skill (`skills/retro/SKILL.md`) reads the Horizon with the product doc
  (Step 1), and its product or direction pass may propose, for a horizon idea the evidence or the
  new goals make due, a milestone or a seed for its first buildable piece, never the idea whole;
  it never edits the Horizon, as it never edits the users, problem or bets.
- `status`, the register, `vet` and `retro`'s figures never read it: nothing in `scripts/` parses
  the section, and an idea there is never a candidate, a count or a finding.
- Setup drafts no Horizon (`skills/setup/drafts.md`, beside *Bets*): it is the person's own.
- `docs/REFERENCE.md`'s *The product doc* says what the Horizon is for, and how an idea leaves it
  (a seed through `/sdlc:idea`, or a retrospective's proposal); `docs/FEATURES.md` names it where
  it names the product doc, so `tests/test_feature_map.py` still passes.
- This repo's own `.sdlc/PRODUCT.md` gets a `## Horizon` with its first entry: autopilot levels 2
  to 4, in the words of the retired entry `2026-11-21-33`.
- `./check.sh` passes.
- **Moves O4:** a retrospective sets direction from a roadmap it can read, not only from the
  register: the next retrospective after this lands cites a Horizon idea where one bears on its
  goals, and the register holds no entry that is only a concept.

## Adds or removes

Adds one section to a shipped doc, one reading to the retrospective's Step 1 and a sentence to
its passes, and a paragraph of reference. It removes nothing, and nothing underneath would do
instead: the register's whole point is that every entry is work to rank, and a `Priority:` lower
than `low` would still be an entry `status` counts. The direction doc is written only by
`retro-commit`, so it can't hold the person's own ideas between retrospectives.

## Affected

- **Area:** the shipped product doc, the retrospective's skill, setup's drafting notes, the docs.
- **Files & components:** `defaults/PRODUCT.md`, `skills/retro/SKILL.md`,
  `skills/setup/drafts.md`, `docs/REFERENCE.md` (*The product doc*), `docs/FEATURES.md`,
  `.sdlc/PRODUCT.md`, `.sdlc/setup.json` (by `sdlc.py record`).
- **Downstream:** every host that runs setup after the release: setup's drift proposes the new
  section to a host with a product doc, and a host's retrospective reads it. `defaults/` is
  `[review] irreversible`: a host that took the block keeps it after a revert.
- **Contracts:** the shipped docs' one shape (`tests/test_defaults.py`: one `##` section with its
  prompt inside it, no prose outside); the product doc's contract that the plugin reads only the
  outcome lines (unchanged); the retrospective never edits the product doc's prose (unchanged);
  a change to `defaults/` runs `sdlc.py record` in the same change.

## Constraints

- No script reads the Horizon: no parser, no figure, no `status` line, no `vet` problem.
- The retrospective proposes from it and never writes it; its WAIT and what that WAIT approves
  are unchanged.
- A product doc with no Horizon section is as valid as today's: an older host's doc is never
  flagged for lacking one.
- The prompt names no host and no example from this repo's history.

## Open questions

- Should `retro`'s JSON say whether a Horizon section exists (a bare boolean, no text), so the
  report can mention it, or is the skill's reading of the doc enough?

## Approach

Add `## Horizon` to `defaults/PRODUCT.md` after `## Bets`, its prompt in the doc's own voice:
what you see coming but won't build soon, a short paragraph each, no ids, priorities or themes;
the plugin counts none of it, and a retrospective may propose the first buildable piece of one as
a seed or a milestone. Run `sdlc.py record` so `.sdlc/setup.json` matches. In
`skills/retro/SKILL.md`, name the Horizon in Step 1's product doc line, add a sentence to the
direction pass (a horizon idea the new goals make due gets a seed or milestone for its first
piece, never the idea whole), and name it in *Out of scope* beside the users, problem and bets.
In `skills/setup/drafts.md`, one line beside *Bets*: no question and no draft, the person's own.
In `docs/REFERENCE.md`'s *The product doc*, a paragraph on what it is for and how an idea leaves
it; in `docs/FEATURES.md`, the product doc's line names it. Add this repo's `## Horizon` to
`.sdlc/PRODUCT.md` with the autopilot levels' text from `2026-11-21-33`. The open question is
answered in the plan: default no new JSON field, since the skill reads the doc whole already.
