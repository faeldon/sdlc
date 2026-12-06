---
id: 285
slug: build-opens-several-seeds
kind: plan
created: 2026-12-05
updated: 2026-12-05
---

# 285 — Build opens several seeds as one change, and runs worktree_setup after its yes · plan

> Written after reading `factory.py`'s seed path (`cmd_seed()` to `cmd_open_seed()`), `sdlc.py`'s
> `_nits_report()` and `_nit_claims()`, `tests/test_factory_seed.py`, `tests/test_nits.py` and the
> build skill's seed section.

## Files to change

- `scripts/sdlc.py`: `_nits_report()` adds `taken_by` from the existing `_nit_claims()` (R3).
- `plugins/factory/scripts/factory.py`:
  - `seed_entries(text)` (new): `entry.md` split by `ENTRY_RE` into `(id, text)` pairs.
  - `_seed_nits(main)` (new): `sdlc.py nits` through `_sdlc()`, the open, unclaimed nits by id.
  - `_base_setup(main, base)` (new): `_base_command(main, base, "worktree_setup")`, reused, so
    `seed`, `start` and `open-seed` read one source, and `open-seed` runs no `config` (its
    taken-since-shown test still sees `ran == ["status"]`).
  - `_group_refusals()` (new) and `cmd_seed()` taking `ids: list[str]`; the `worktree_setup`
    refusal goes (R1, R2, R4, R12).
  - `seed_question()` and `seed_preview()` gain keyword `ids`/`setup`, defaults keeping today's
    text byte for byte (R5).
  - `cmd_seed_start()`: ids from `entry.md`, R7's nit check, `shown` with `ids` and `setup` (R5–R7).
  - `_shown_refusals()`: ids and setup against `shown` (R6).
  - `_run_setup()` (new), `SETUP_TIMEOUT`, and `cmd_open_seed()`: autopilot refusal, the group's
    open-check, setup once under its `setup` marker, R8's lines (R8–R11).
  - `cli_seed`: `id` takes `nargs="+"`.
- `plugins/factory/skills/build/SKILL.md`: argument-hint, description, S1, S2, S4, Step 3 (R13).
- `AGENTS.md`, `plugins/factory/README.md`, `docs/REFERENCE.md` (R14).
- `tests/test_factory_seed.py`: the R-named tests; the register gains two nits.
- `tests/test_nits.py`: `test_nits_names_the_change_that_takes_each_on_its_line`.

Reused, not re-derived: `entry_text()`, `entry_fields()` per entry, `_listed()`, `taken_lines()`
and `_section()`, `_fill()`, `_sh()`, `autopilot_running()`, `seeded_intent()`, `_base_command()`.

## Work order

1. **R3 `taken_by`** in `sdlc.py`, its test red then green.
2. **R1/R2/R4/R12 `seed` takes a group**: `seed_entries`, `_seed_nits`, `_base_setup`, the
   refusals; tests for the group folder, each refusal, setup running nothing, discard.
3. **R5–R7 `start`**: the question and preview for a group and setup, `shown`'s new keys, the nit
   check; tests for each.
4. **R6, R8–R11 `open-seed`**: shown checks, open-check, autopilot refusal, setup once, the group's
   lines; tests for each.
5. **R13 skill, R14 docs**, their tests.
6. ruff, format, the named tests; one `factory.py check 285` for R15.

## Tests

- R1 `test_seed_takes_a_group_into_one_folder`; R2 `test_seed_refuses_each_case_writing_nothing`'s
  new cases; R3 `test_nits_names_the_change_that_takes_each_on_its_line` (tests/test_nits.py);
  R4 `test_seed_with_worktree_setup_runs_nothing`; R5 `test_seed_question_names_every_id_and_the_setup`
  and `test_seed_question_offers_two_to_four_answers` on a group with setup; R6
  `test_open_seed_refuses_a_setup_or_group_changed_since_shown`; R7
  `test_seed_start_refuses_a_nit_not_taken_in` (both tiers); R8
  `test_open_seed_writes_a_group_on_idea_fixes_and_closes`; R9
  `test_open_seed_refuses_a_group_member_taken_since_shown`; R10
  `test_worktree_setup_runs_once_after_new_and_never_before_the_yes` and
  `test_a_failed_worktree_setup_is_reported_not_a_stop`; R11 `test_open_seed_refuses_under_autopilot`;
  R12 `test_discard_removes_only_the_seed_folder`'s group case; R13
  `test_build_skill_opens_a_group_and_reports_its_setup`; R14 `test_seed_commands_are_documented`;
  R15 the gate.

## As built

- `worktree_setup` is read from the base branch's committed `.sdlc/config.toml`
  (`_base_setup()`, through `_base_command()`) by `seed`, `start` and `open-seed`, not from
  `sdlc.py config`: one source for what is shown and what runs, and `open-seed` keeps running
  only `status` (and `nits`) before `new`. Raised as a default.
- New helpers beside the plan's: `seed_ids()`, `missing_nits()` (R7), `_group_of()`,
  `_group_closed()` (R9; `_still_open` was already taken), `_shown_setup()`, `_listed_value()`,
  `ENTRY_TITLE_RE` (a nit's title, which `status` doesn't list), `SEED_SETUP`.
- `seed_question()` and `seed_preview()` take `setup` as a keyword; `seed_question()` reads
  `start["ids"]`, falling back to `start["seed"]`.

## Rollback

`git revert` undoes it all: nothing is written outside the repo but the seed folders under
`.sdlc/reports/` (ignored), and a seed folder written by this version is removed by
`factory.py seed <lead> --discard`. A host's `worktree_setup` run by `open-seed` did what that
host's own `/sdlc:intent` would have done; it is the host's to undo.
