# 539 — The factory edits a spec whose requirements are numbered 1., 2., … · plan

Tier 1: the intent's Approach is the spec. This plan is here because it touches several files.

## Files to change

- `plugins/factory/scripts/factory.py`: `requirement_items()`, `amend_spec()`, `rewrite_spec()`
  and the patterns beside `REQ_ITEM_RE`; `cmd_instruct_set()`, `cli_instruct()` and the argument.
  `move_spec()` works as it is, since it writes the item's own prefix. `run_state.py`'s readers
  all go through `requirement_items()`, so they need nothing.
- `plugins/factory/skills/instruct/SKILL.md`: its change step and its write step.
- Docs that restate either: `plugins/factory/README.md`, `docs/REFERENCE.md`, `docs/FEATURES.md`,
  `plugins/factory/skills/build/answers.md`.
- Tests: `tests/test_factory_loop.py`, `tests/test_supervisor.py`, `tests/test_skills.py`.

`run_records.instruction_state()` already applies a null part, so it is reused unchanged.

## What the code showed

- **When a section is plain.** `REQ_ITEM_RE` misses `R1:` and `**R1**`, shapes a spec may hold
  beside a plain sub-list. The constraint says any `R<n>` item keeps today's reading, so the plain
  reading also needs no line shaped as such an id (`REQ_SHAPE_RE`, `_plain_section()`). Prose that
  opens with an id is no item: a line opening `R3 says`, a `<n>.` item opening `R3 (the list)`, and
  an indented line under a plain item, whatever id it opens with.
- **Where a rewritten block ends.** `rewrite_spec()` stops at the next `R<n>` id. On a plain spec it
  must stop at the next `<n>.` item, or a change would swallow the items straight under it.
- **Words that carry an id.** An answer `change R2 to: R2. …` would put an `R2.` in a plain list,
  and every other item would vanish at the next reading. `REQ_LABEL` is both what makes a `<n>.`
  line an `R<n>` item and what an edit takes off the words, so none it writes can do that. It takes
  in a bold title, `1. **R1. Title.** text`, which reads as today, and never a number, `R2.5` (D2).

## Work order

1. The plain reading and the four edits, with `verdicts`.
2. `instruct --set --clear`, then the skill's step.
3. The docs.

## Tests

- The reading, and a section with any `R<n>` item read as today: `test_a_plain_list_*`.
- Each edit through its function, and `verdicts` past a change: `test_*_plain_*` in
  `tests/test_factory_loop.py`.
- `--clear` for each part, both, and its refusals: `tests/test_supervisor.py`. The skill's form of
  it: `tests/test_skills.py`.

## Rollback

`git revert` undoes it all. A `set` row with a null part stays in the ledger, and older code reads
it already.
