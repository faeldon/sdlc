# Plan — 284 status recommends build for a seed

> Tier 1, written because the Approach reaches the script, four skills and three docs.

## Files to change

- `scripts/sdlc.py`: a new `seed_command(rows, factory, ignored)` beside `next_up()`, reading
  the rows `next_up()`'s `seed()` already builds (`id`, `title`, `issues`). `next_up()` reads
  `factory_enabled(home)[0]` and `work_ignored(home)` once and passes them down; `_next_themes()`
  takes the chooser as a parameter for the theme group's `command`. Reuses `ENTRY_ID_RE`,
  `entry_issues()` (already on each row as `issues`, None when malformed), `factory_enabled()`,
  `work_ignored()`.
- The nits lines (`pay down the [<theme>] nits`) stay intent's, free words build can't take, but
  turn into `/sdlc:setup` when `.sdlc/work/` is ignored, since intent is refused then too.
- `skills/status/SKILL.md`, `skills/idea/SKILL.md`, `skills/bug/SKILL.md`,
  `skills/triage/SKILL.md`: description, next-action step and Out of scope say "the command
  `status` names" / "the change that builds it", never `/sdlc:intent <id>` alone.
- `README.md`, `docs/REFERENCE.md` (Next up's command lines), `docs/PROCESS.md` (`seeds --> next`).

## Work order

1. **The chooser and the seed row.** Test first in `tests/test_next_up.py`: with the factory
   enabled (monkeypatched `factory_enabled`), a seed's `command` is
   `/sdlc-factory:build <id>`; off, `/sdlc:intent <id>`; a malformed `Issue:` names its fix; an
   ignored work dir names `/sdlc:setup`. Then `seed_command()` and its use in `seed()`.
2. **The theme group.** Test: `status --all` with the factory on prints
   `/sdlc-factory:build <id> <id>` under a theme; off, intent's (the existing test, pinned off).
3. **The pin against `cmd_seed()`.** In `tests/test_factory_seed.py`: for one seed, a group, a
   bad `Issue:` and an ignored work dir, status names build exactly when `factory.cmd_seed()`
   takes the ids (needs uv, as the file's other seed tests).
4. **Skills and docs.** Test in `tests/test_skills.py`: idea, bug, triage and status never name
   `/sdlc:intent <id>` as the way on. Then the rewording.

Existing tests that assert `/sdlc:intent <id>` (`test_next_up.py`, `test_inbox.py`) read
`~/.claude/settings.json` through `factory_enabled()`; they get an autouse fixture holding the
factory off so a machine with it enabled doesn't flip them.

## Tests

| Test | Proves |
| --- | --- |
| `test_next_up.py::test_a_seed_names_build_with_the_factory_on` | Outcome 1, seed row |
| `test_next_up.py::test_a_seed_neither_path_opens_names_its_fix` | Outcome 2 |
| `test_next_up.py::test_status_all_names_build_for_a_theme_with_the_factory_on` | Outcome 1, theme |
| `test_factory_seed.py::test_status_names_build_only_where_seed_takes_it` | Constraint: never recommends a refusal; pins the copy |
| `test_skills.py::test_no_skill_names_intent_as_the_only_way_from_a_seed` | Outcome 3 |

## Rollback

Nothing outside the repo: `git revert` undoes it all.
