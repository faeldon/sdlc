---
id: 294
slug: open-a-waiting-seed-held
kind: plan
created: 2026-12-07
updated: 2026-12-07
---

# 294 — A seed waiting on opened seeds can be opened now and held on their changes · plan

> The builder's plan, written after reading `next_up()` in `scripts/sdlc.py` and the seed path in
> `plugins/factory/scripts/factory.py` (`cmd_seed()`, `cmd_seed_start()`, `_shown_refusals()`,
> `_group_closed()`, `cmd_open_seed()`, `held_question()`, `waits_on()`).

## Files to change

- `scripts/sdlc.py`: `next_up()` builds `seeds` from its own `holder`, `states` and `known`, with a
  `live` holder map that leaves out changes at `stage: dropped` (R1–R3). `cli_status --json` adds
  `next_up.seeds` (R4); its `--json` help names it.
- `plugins/factory/scripts/factory.py`:
  - `_seed_items()` returns `seeds` as well (its three callers updated).
  - `not_open(i, seeds)` (new): the one wording of R6's three reasons, shared by `cmd_seed()` and
    `_group_closed()` (R6, R7).
  - `cmd_seed()` gives `depends_on` (the group's union, ascending by integer) and a warning for a
    taken `After:` seed with no change (R5).
  - `missing_waits(folder, seeds)` (new), beside `missing_nits()`: the group's `depends_on`
    numbers the draft's `depends_on:` leaves out (R8).
  - `cmd_seed_start()`: the R8 refusal; the Tier 2 no-spec refusal moved after `waits_on()` and
    skipped for R9's hold-only form; `hold_only` on the output and in `shown`.
  - `held_question()` gains `spec_on_release`; `seed_question()` drops its spec clause with no spec.
  - `_shown_refusals()` reads `hold_only` (R10).
- `tests/test_next_up.py`: R1–R4 tests; `test_next_up_is_empty_without_registers` gains `seeds`.
- `tests/test_factory_seed.py`: R5–R11 tests; the existing refusal cases' expected words change
  from `isn't among` to R6's.
- `plugins/factory/skills/build/SKILL.md`: S1 names `depends_on`, S2 writes it, the S3 skip, the
  `draft the spec now` answer, Step 3's hold-only paragraph (R11).
- `skills/intent/SKILL.md`: Step 0 for register ids reads `status --json`'s `next_up.seeds` (R11).
- `docs/REFERENCE.md` and `plugins/factory/README.md`: what R1, R5, R9 and R10 do.

Reused, not re-derived: `holder`/`states`/`known` in `next_up()`; `dep_states()` and `waits_on()`
for the hold; `depends_ids()` to read the draft; `seed_entries()`/`ENTRY_TAG_RE` for the group's
nits; `DIR_RE` for change numbers; `cmd_open_seed()`'s existing no-draft path and `cmd_hold()`.

## Work order

1. **Standing in `next_up()`** (R1–R4): `seeds` and `status --json`. Tested through `_next()` and
   `status --json`.
2. **`seed` reads it** (R5–R7): `_seed_items()` passes `seeds`; `not_open()`; `depends_on` and its
   warning; `_group_closed()`'s wording.
3. **`start` checks and asks** (R8, R9): `missing_waits()`, the hold-only form.
4. **`open-seed` opens a hold-only Tier 2** (R10), then `hold` and `start` on the opened change.
5. **The skills and docs** (R11).

## Tests

- R1 `test_a_seeds_standing_names_each_after_seed_and_its_change` (test_next_up.py)
- R2 `test_an_after_seed_held_only_by_a_dropped_change_still_waits`
- R3 `test_an_opened_and_held_seed_is_building_not_waiting`, plus the two existing placement tests
- R4 `test_status_json_carries_each_seeds_standing`
- R5 `test_seed_gives_the_after_seeds_changes_as_depends_on` (test_factory_seed.py)
- R6 `test_seed_refusals_say_why_a_seed_is_not_open`
- R7 `test_open_seed_says_why_a_seed_is_no_longer_open`
- R8 `test_seed_start_refuses_a_draft_that_drops_an_after_wait`
- R9 `test_seed_start_offers_the_hold_alone_to_a_tier_2_with_no_spec`
- R10 `test_a_held_seed_opens_at_plan_with_no_spec_and_holds`
- R11 `test_build_and_intent_write_the_after_wait`, and `tests/test_skills.py` as it stands

## Rollback

`git revert` undoes all of it. Nothing is written outside the repo: `status --json` gains a key
that its readers ignore, and seed folders under `.sdlc/reports/seeds/` are private and ignored. A
change already opened hold-only stays a Tier 2 at `stage: plan` with `runs/held.md`. That is a
state 291's code already handles, so a revert leaves nothing to undo by hand.
