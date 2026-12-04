# 281 — Plan

> Tier 1, written because the Approach touches more than a couple of files.

## Files to change

- `plugins/factory/skills/build/SKILL.md`: the `description`'s "ready for the person to ship" and
  its "Not for committing or shipping (/sdlc:ship, which the person runs)".
- `plugins/factory/skills/land/SKILL.md`: the `description`'s "factory changes that are ready to
  ship".
- `plugins/factory/skills/decide/SKILL.md`: the `stage: test` refusal's "reports the change ready
  to ship", and the `ship` outcome's hand-off, which gets "only for a change land refuses".
- `skills/status/SKILL.md`: "is ready to ship" for an escalated factory change with every question
  answered.
- `plugins/factory/README.md`: the commands paragraph's "the changes ready to ship and their order
  (`ready`)", the overview diagram's last column (`/sdlc:ship ── /sdlc:close` as a factory
  change's end) and the approvals bullet, which named ship before land.
- `README.md`: the factory bullet's "ready to ship; you land them, one at a time with
  `/sdlc:ship` or as a batch with `/sdlc-factory:land`".
- `plugins/factory/scripts/factory.py`: `ready`'s `@command` help text and `cmd_ready`'s
  docstring. The command's name and output are unchanged.
- `tests/test_skills.py`: one test.

Reused: `BY_ID`, `ROOT`, `FACTORY` and `frontmatter` from `tests/test_skills.py`; the wording 258
gave build's Step 4 ("ready to land", "`/sdlc:ship` … only for a change land refuses").

## Work order

1. The test, red on today's wording.
2. Each file reworded, the test green, with `test_skills.py`'s description rules
   (`>80` characters, says when not to use it) still holding.

## Tests

- `test_no_factory_hand_off_says_ready_to_ship`: every file above holds no "ready to ship",
  "ready for the person to ship" or "order to ship them" (whitespace folded), and build's
  description and the root README's factory bullet name `/sdlc-factory:land` before `/sdlc:ship`.
  Proves both Outcome bullets.

## Rollback

Text only: `git revert` undoes it all.
