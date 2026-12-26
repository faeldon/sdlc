---
id: 608
slug: grilling-marks-a-spike
kind: plan
created: 2026-12-26
updated: 2026-12-26
---

# 608 — Grilling marks a question that needs a spike, and the build offers it · plan

> Written after reading `cmd_seed()`, `cmd_seed_start()`, `seed_question()`, `seed_short()`,
> `seed_preview()`, the spike's `SPIKE_HEADING`, `spike_section()`, `_spike_append()` and
> `_spike_seed_why()`, `seeds_notes()`, `run_records.joined_notes()`, the idea skill's grilling
> (`skills/idea/SKILL.md` Step 3, `grill.md`), the build skill's `seed.md`, and the notes tests
> in `tests/test_factory_seed.py`.

## Files to change

- `plugins/factory/scripts/factory.py`:
  - `spike_marks(text)` (new), beside `SPIKE_HEADING`: the pure reader (R3). Reuses `FENCE_RE`
    and builds its heading regex from `SPIKE_HEADING`, so it can't drift from `spike_section()`.
  - `notes_by_seed(main, ids)` (new): `(id, text)` for each seed with filed notes, the reading
    `seeds_notes()` did, which now returns its texts (R4).
  - `cmd_seed()`: a `without_spike` argument; reads the notes before its first write, gives
    `spikes`, gives `spike_offer` and returns writing nothing (R5), warns on issues (R7);
    `cli_seed` gains `--without-spike`.
  - `cmd_seed_start()`: `spikes` (`findings`, `unanswered`) from the folder's `notes.md` (R8).
  - `seed_short()`, `seed_question()`, `seed_preview()`: read `start["spikes"]`, through one
    helper, `spike_days()` (new), unchanged when it is empty (R8).
  - The comment above `SEED_NOTES` (R11).
- `scripts/run_records.py`: the comment above `FILED_NOTES` (R11).
- `skills/idea/SKILL.md`: the marked bullet in the grilling notes template (R1).
- `skills/idea/grill.md`: the mark in *A round* and *What it hands Step 3* (R1); the feasibility
  stop in *When it stops* (R10).
- `plugins/factory/skills/build/seed.md`: S1's `spike_offer` paragraph and `--without-spike` (R9),
  in prose beside S1's block, which stays as `test_the_build_skill_runs_the_same_commands` pins it.
  `SKILL.md`'s `argument-hint` is left as it is: naming the flag there took the skill past its
  byte budget (`test_the_factory_build_and_land_skills_stay_under_their_budgets`).
- `docs/REFERENCE.md`: the design notes paragraph and the `/sdlc-factory:build <id> takes it` row
  (R11).
- `plugins/factory/README.md`: the seed paragraph and the `/sdlc-factory:spike` bullet (R11).
- `tests/test_factory_seed.py`: R2–R8 tests; `NOTES_CODE` gains `spike_marks`, `notes_by_seed`,
  and `seed_question` and `seed_short`, whose words now name the design notes (R11);
  `_sdlc_on_issues` gains a way to pass other calls through (R7).
- `tests/test_factory_spike.py`: the reader reads `spike_section()`'s own output as findings (R3).
- `.sdlc/work/608-grilling-marks-a-spike/checks.md` (new): R1, R9, R10, R11's prose checks.

## Work order

1. **The reader.** `spike_marks()` with its parametrized shapes test and the `spike_section()`
   round trip (R3), then the template pin (R2) once the idea template holds the marked line (R1's
   template half). Stops with the reader pure and tested, nothing calling it.
2. **`seed` reports and offers.** `notes_by_seed()`, `seeds_notes()` on top of it, `spikes` in
   `seed`'s output (R4), the offer and its write-nothing return (R5), the three ways on (R6), the
   issues warnings (R7), `--without-spike` on the CLI. Stops with `seed`'s JSON carrying both facts.
3. **`start` and the question.** `spikes` in `start`'s output and the three wordings (R8), the
   existing notes test unchanged.
4. **The prose.** `grill.md` (R1, R10), `seed.md` (R9), the two comments, REFERENCE.md and the
   factory README (R11), `NOTES_CODE`, and `checks.md` for the prose requirements.

## Tests

- R1: *checks.md* `## Grilling writes the marked line`.
- R2: `test_the_grilling_template_holds_one_spike_mark` (`tests/test_factory_seed.py`).
- R3: `test_spike_marks_reads_the_shapes_a_model_writes` (parametrized, `portable`) and
  `test_spike_marks_reads_a_spikes_own_section` (`tests/test_factory_spike.py`, `portable`).
- R4: `test_seed_lists_each_seeds_spike_marks`.
- R5: `test_seed_offers_a_spike_and_writes_nothing`.
- R6: `test_seed_goes_on_past_a_mark` (parametrized: `--without-spike`, folder held, answered).
- R7: `test_seed_on_issues_warns_rather_than_offers`.
- R8: `test_the_seed_question_names_what_the_notes_hold` (findings, unanswered, neither), with
  `test_the_seed_question_shows_the_notes` left as it is.
- R9: *checks.md* `## The build skill says the offer`, and `tests/test_skills.py` as it stands.
- R10: *checks.md* `## A feasibility question stops the filing`.
- R11: `test_nothing_else_names_the_notes`, and *checks.md* `## The docs say the offer`.
- R12: `./check.sh`, through `factory.py check`.

## Rollback

`git revert` undoes all of it. Nothing is written outside the repo: the offer writes nothing, and
a marked line already filed in a seed's notes stays a plain bullet the spec-writer reads as prose,
which a revert leaves harmless.
