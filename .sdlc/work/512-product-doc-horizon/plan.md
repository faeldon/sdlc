# 512 — Plan

> Written after reading `defaults/PRODUCT.md`, `skills/retro/SKILL.md` (Step 1, the product and
> direction passes, the draft, *Out of scope*), `skills/setup/drafts.md` (the product doc),
> `docs/REFERENCE.md` (*The product doc*), `docs/FEATURES.md`, `cmd_record()` and `drift()`.

## Files to change

- `defaults/PRODUCT.md`: a `## Horizon` section after `## Bets`, one `<…>` prompt. `doc_units()`
  splits it into its own unit, so `cmd_record()` hashes it and `drift()` offers it to a host's
  product doc that lacks it; nothing new to write in the script.
- `.sdlc/setup.json`: rewritten by `sdlc.py record` from this checkout (no hand edit).
- `.sdlc/PRODUCT.md`: this repo's `## Horizon`, its first paragraph autopilot levels 2 to 4, from
  the retired entry `2026-11-21-33` (`git show 7236b28b9`).
- `skills/retro/SKILL.md`: Step 1's product doc line names the Horizon; the direction pass gets a
  sentence (a horizon idea the goals or evidence make due gets a seed or milestone for its first
  buildable piece, never the idea whole); the draft's "users, problem, measures or bets" and
  *Out of scope*'s same list name the Horizon.
- `skills/setup/drafts.md`: one line after *Bets*: no question and no draft.
- `docs/REFERENCE.md` (*The product doc*): the section list names the Horizon, and a paragraph on
  what it is for and how an idea leaves it.
- `docs/FEATURES.md`: the `product doc` line names the Horizon.

Reused, not re-derived: `doc_units()` / `cmd_record()` / `drift()` carry the new block to hosts.
No script changes: the Horizon is never parsed.

## Open question

`retro`'s JSON gets no Horizon field: the skill reads the product doc whole in Step 1 already, and
a field would be a script reading the section, which the constraints rule out.

## Work order

1. The shipped doc and its record: `defaults/PRODUCT.md`, then `sdlc.py record`; prove with
   `tests/test_defaults.py` and `sdlc.py drift`.
2. The retrospective and setup's prose.
3. The docs (`REFERENCE.md`, `FEATURES.md`), and this repo's own `## Horizon`.

## Tests

Every requirement is prose or a doc's shape, which only a deliberate revert could break, so each
is an acceptance check in `checks.md`, not a suite test:

- the default has `## Horizon` after `## Bets`, with its prompt;
- the retro skill names the Horizon in Step 1, the direction pass and *Out of scope*;
- setup's drafts name it as no draft;
- REFERENCE.md and FEATURES.md name it;
- this repo's product doc has a Horizon naming the autopilot levels;
- no script reads it (`! git grep -n Horizon -- scripts`).

The suite tests that already cover the contracts: `tests/test_defaults.py` (one shape, prompts
inside sections, setup.json matching), `tests/test_feature_map.py`, `tests/test_skills.py`.

## Rollback

`defaults/` is `[review] irreversible`: a host whose setup took the Horizon block keeps it after a
revert. Harmless, since nothing reads it; a host deletes the section by hand if it wants.
