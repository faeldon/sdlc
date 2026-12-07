---
id: 291
slug: hold-until-dependencies-land
kind: plan
created: 2026-12-07
updated: 2026-12-07
---

# 291 — Build can open a change and hold it until what it depends on lands · plan

> Written by the builder after reading `cmd_start()`, `cmd_seed_start()`, `build_question()`,
> `seed_question()`, `build_preview()`, `seed_preview()`, `ready()`, `closes()`, `worktrees()`,
> `_changed_paths()` and `cmd_stage()` in `factory.py`; `load_change()`, `analyze()`,
> `ready_to_close()`, `cli_status`, `_change_lines()`, `needs_of()` and `column()` in `sdlc.py`;
> `state()`, `_entry()` and `next_action()` in `board.py`; and the build skill.

## Files to change

- `plugins/factory/scripts/factory.py`: new `HELD`, `HELD_RE`, `HOLDS`, `held()`,
  `depends_ids()` (the `depends_on:` line or block list, as text), `_change_trees()`,
  `dep_states()`, `named_paths(tracked, texts)` (pure: the caller lists the base branch's tracked
  files with `_tracked()`, `ls-tree -z`), `change_texts()`, `waits_on()`, `wait_lines()`,
  `held_question()` (the clause, the answers reordered and cut, and `hold` in one function),
  `set_depends()`, `cmd_hold()`/`cli_hold()` (`hold` in `HELP_ORDER`). `cmd_start()` and
  `cmd_seed_start()` call `waits_on()` and, with a hold, `held_question()`; `build_preview()` and
  `seed_preview()` take `waits`. Reused: `worktrees()`, `closes()`, `_changed_paths()`,
  `names_change()`, `frontmatter()`, `find_change()`, `autopilot_running()`, `_listed()`,
  `_preview_cut()`, `_scaffold()`, `_clock()`/`_stamp_of()`.
- `scripts/factory_records.py`: `HELD`, `HELD_RE`, `held()`, copies of the factory's.
- `scripts/sdlc.py`: `waiting_on(rec, open_changes)` and `held_step(rec)` (the `→`/next-step
  text both readers share) beside `needs_of()`; `cli_status` sets `waits_on` and `held` on each
  open record; `_change_lines()` prints the mark and the `→` line.
- `scripts/board.py`: `_mark_waits()`, called from `state()`, sets `waits_on` on each card from
  the cards themselves and recomputes a held card's `next`; `_entry()` reads `held`;
  `next_action()` returns `held_step()` before the stage fallbacks.
- `plugins/factory/skills/build/SKILL.md`: the `hold` rule, the hold answer in Step 2, the
  hold's commands in Step 3.
- Tests: `tests/test_factory.py` (new: R1–R7, R9), `tests/test_factory_seed.py` (R8),
  `tests/test_modules.py` (R10, R11, and the new names in `RECORD_NAMES`), `tests/test_sdlc.py`
  (R12), `tests/test_board.py` (R13, and a `held` row in `PRECEDENCE`).
- Docs: `plugins/factory/README.md` (command table, `runs/held.md`), `docs/REFERENCE.md` (status
  and board wait line), `docs/PROCESS.md` (`hold` on the build node's `calls:`).

## Work order

1. **What a change waits on** (R1, R9 half): `dep_states()` classifies each `depends_on:` id
   against the open worktrees and the base branch's `Close` commits; `waits_on()` turns it into
   `[{change, why}]` and warnings; `cmd_start()` reports `waits_on`. Tests: R1's five fixtures.
2. **What it may overlap** (R2): `named_paths()` over the intent and spec (or draft), set against
   each other open change's `_changed_paths()`; the seed's `start` too. Tests: unique basename,
   shared basename, cycle.
3. **The question and preview** (R3–R5): `hold_of()`, `held_question()`, the `Waits on:` lines.
   Tests: the four answer forms, nothing waiting byte for byte, the preview.
4. **`hold`** (R6, R7): the in-place `depends_on:` edit and `runs/held.md`; each refusal.
5. **A held seed** (R8) and **the build once it's over** (R9): through `open-seed`, `write-spec`,
   `stage design`, `hold`; then a `Close` commit and `start` again.
6. **Core** (R10–R12): `factory_records.held()`, `sdlc.waiting_on()`, `status`'s lines.
7. **Board** (R13): `waits_on`, `held`, the next step.
8. **Skill and docs** (R14).

## Tests

- R1 `test_start_reports_what_a_change_waits_on` (open, shipped-not-closed, closed, dropped,
  unknown).
- R2 `test_start_proposes_an_open_change_whose_diff_touches_a_named_path`, with the shared
  basename and the cycle as their own tests (`test_a_basename_two_files_share_proposes_nothing`,
  `test_a_change_waiting_on_this_one_is_never_proposed`), and the pure
  `test_named_paths_keeps_only_tracked_paths_and_never_the_change_folders`.
- R3 `test_a_held_question_puts_the_hold_first_in_four_answers_at_most` (four forms).
- R4 `test_nothing_waiting_leaves_the_question_as_it_was`.
- R5 `test_the_preview_names_each_wait`.
- R6 `test_hold_writes_depends_on_in_place_and_starts_nothing`.
- R7 `test_hold_refuses` (six cases).
- R8 `test_a_held_seed_opens_with_depends_on_and_no_builder_run` (`tests/test_factory_seed.py`).
- R9 `test_start_offers_the_build_once_what_it_waits_on_closed`.
- R10 `test_core_and_factory_agree_on_what_waits`; R11 `test_the_held_record_is_one_name`
  (`tests/test_modules.py`).
- R12 `test_status_names_what_a_held_change_waits_on` (`tests/test_sdlc.py`).
- R13 `test_a_held_card_names_its_wait_then_the_build` (`tests/test_board.py`), a `held` row
  in `PRECEDENCE`, and `waits_on`/`held` added to `test_status_records_only_gain_keys`'s list of
  the keys `status` adds.
- R14 `tests/test_skills.py`, unchanged, passes.

## Rollback

`git revert` undoes it all. A hold writes only `depends_on:` in a change's own `intent.md` and
`runs/held.md` in its folder: a change held before the revert keeps its `depends_on:` (which
`ready` and `land-check` already read) and a stray `runs/held.md` nothing reads; remove that file
by hand if wanted. Nothing is published or written outside the change folders.
