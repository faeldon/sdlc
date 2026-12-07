# Plan

> How 306 is built: the files it touches, the order of its slices, the tests that prove each
> outcome, and what a revert wouldn't undo.

## Files to change

- `scripts/sdlc.py`
  - `seed_command()` takes a fourth argument, `drafts` (each draft folder's lead to its ids, from
    `factory_records.seed_drafts()`), and gives a seed another lead's draft holds the words
    `held by seed <lead>'s draft` instead of a command; a lone seed leading a draft that holds a
    larger group names that group on build's line (`/sdlc-factory:build <draft ids>`), the one
    `seed` call that resumes it rather than refusing it (`_other_folders()` in `factory.py`).
  - `next_up()` reads `factory_records.seed_drafts(home, time.time())` once, passes it to
    `seed_command()` through its `command()` closure, and hands `_next_themes()` the ids no group
    may take: every id a draft holds, and every nit an open change takes (`_nit_claims()`, reused,
    and the `idea:`/`fixes:` refs `next_up()` already reads).
  - `_next_themes()`: a theme's group is its ranked ideas and bugs, then its nits, less the ids
    taken; offered when it holds two or more entries, one of them an idea or a bug (the lead, so
    a theme of nits alone keeps its nits line).
  - `status --all`'s group line reads `(the theme as one change)`, no longer `its ideas`.
- `docs/REFERENCE.md`: *Next up*'s command rules and the `--all` group, and the board's drawer
  sentence.
- `scripts/board.html`: the comment naming the group command.
- `skills/status/SKILL.md` (round 1): a `held by seed <lead>'s draft` line is no command to
  recommend (the lead's line is), and the group's new rule; `tests/test_skills.py` pins both.
- A nit counts as taken by an `idea:`/`fixes:` line only when the change isn't dropped (round 1),
  proved by `test_a_nit_on_a_dropped_changes_line_stays_in_its_group`.
- Reused, not re-derived: `factory_records.seed_drafts()`, `_nit_claims()`, `ref_matches()`.

## Work order

1. **A drafted seed.** Test in `tests/test_next_up.py` (draft folders written by hand) and the
   pinning test in `tests/test_factory_seed.py` (folders written by `factory.cmd_seed()` itself,
   so status's copy of the refusal stays pinned to `_other_folders()`); then `seed_command()` and
   `next_up()`.
2. **A theme's whole group.** Tests in `tests/test_next_up.py`: a theme's ideas, bugs and nits on
   one command, ranked seeds first; a nit an open change takes, and a seed a draft holds, left
   out; a theme of one idea and one nit offered, one of nits alone not. Then `_next_themes()`,
   the print line, the docs.

## Tests

- Outcome 1: `test_a_seed_another_draft_holds_names_its_draft` (next_up),
  `test_status_names_build_only_where_seed_takes_it` extended (pinned against `cmd_seed()`).
- Outcome 2: `test_a_themes_group_takes_its_bugs_and_nits`,
  `test_a_themes_group_leaves_out_what_is_taken`.
- Outcome 3: the existing next-up tests, unchanged but for the group's print words and the
  theme test whose group now takes its nit.

## Rollback

Nothing outside the code: status writes nothing. `git revert` undoes it all.
