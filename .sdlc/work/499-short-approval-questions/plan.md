---
id: 499
slug: short-approval-questions
kind: plan
created: 2026-12-20
updated: 2026-12-20
---

# 499 — Approval questions are short and plain, with the full terms one answer away · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/factory.py`: `DETAILS_ANSWER`, `SHORT_ASK`; `dialog_answers()`
  (R5's order and cut), `short_question()` (R2's lines) and `ask_fields()`, which splits a long
  question into `details` and its answers (the `rpartition(" (")` `held_question()` already
  makes) and returns the three keys; `build_short()`, `seed_short()`, `patch_short()`, each the
  opening line and the `⚠ ` lines from the same dict its long builder reads; `cmd_start()` and
  `cmd_seed_start()` set `details`, `question`, `typed` where they set `question` today
  (`_start_out()` and the seed's `out` start all three at None). The long builders are untouched.
- `plugins/factory/scripts/holding.py`: `held_lines(waits, hold)`, the hold's `⚠ ` lines (each
  holding wait by `wait_text()`, what the hold answer does, each overlap by `same_code()`).
  `held_question()` is untouched.
- `plugins/factory/scripts/landing.py`: `land_short(batch, base, gated)`; `cmd_land_check()`
  emits `details` and `typed` beside `question`, all None with no batch. `land_question()` is
  untouched.
- `plugins/factory/skills/build/SKILL.md`, `plugins/factory/skills/land/SKILL.md`: the WAIT asks
  `question`, offers `show the details` (prints `details`, asks the same dialog again, writes
  nothing), takes an answer in `typed`; quotes the short form and keeps the details' fullest form
  (without its answers, which are no longer part of it).
- `plugins/factory/README.md`: one paragraph on the shape; "the question names" sentences for
  facts R4 doesn't list read "the question's details name".
- `AGENTS.md`: one clause in the skills invariant.
- `.sdlc/work/499-short-approval-questions/checks.md` (new): R8's and R9's checks.
- Tests: `tests/test_factory_depth.py`, `tests/test_factory_seed.py`, `tests/test_holding.py`,
  `tests/test_patch_round.py`, `tests/test_land.py` (goldens move from `question` to `details`;
  the new R1–R5, R7 tests), `tests/test_metrics.py` (R6), `tests/test_skills.py` and
  `tests/test_land.py`'s skill-quote tests (read the details' quote), and any other test reading
  `start`'s or `land-check`'s `question` for long-form text (`test_factory_agent.py`'s reask).
  New tests for the shape go in `tests/test_short_questions.py` (new), which builds each form
  from the existing fixtures' helpers where it can and from `start`-shaped dicts otherwise.

## Work order

1. **The helpers.** `dialog_answers()`, `short_question()`, `ask_fields()` with unit tests: R2's
   line parse and `metrics._ends_with_question()`, R5's four points on literal answer lists
   (build, Tier 2 seed, landing, patch with `words_required`, both held forms).
2. **The build forms.** `build_short()` and `holding.held_lines()`, wired into `cmd_start()` for
   plain, spec, restart (with and without the Fable offer), upgraded, reask, Fable chosen and
   held. Move the goldens in `test_factory_depth.py` and `test_holding.py` to `details`; add R1's
   clause check, R3's fixture test and R4's per-fact tests for the build.
3. **The seed.** `seed_short()` wired into `cmd_seed_start()`, held and `hold_only` included;
   goldens in `test_factory_seed.py` move to `details`; R3 for the Tier 2 seed, R4's seed facts
   (ids, tier, GitHub issue, worktree and branch, setup, nits beyond), R7's `SEED_SHOWN` keys.
4. **The patch round.** `patch_short()`; `test_patch_round.py`'s question checks to `details`.
5. **The landing.** `land_short()` in `cmd_land_check()`; `test_land.py`'s goldens to `details`;
   R4's landing facts (signals per change, not gated, cases' ceiling).
6. **Metrics.** R6's two span tests; no code change.
7. **Skills and docs.** R8's WAIT text in both skills, the two skill-quote tests read the
   details' quote, R9's README paragraph and AGENTS.md clause, `checks.md`, and a `git grep` of
   the docs for each list this changes.

## Tests

- R1: the moved goldens pin `details` byte for byte; a test per form asserts `details ==
  long.rpartition(" (")[0]` where `long` is the long builder's result for the same `out`.
- R2: `test_short_questions.py` parses each form's `question` into opening / `⚠ ` / `Also,
  typed:` / last line, fails on any other line, and checks `metrics._ends_with_question()`.
- R3: a fixture base with check, round_check, sensitive, full `[ui]`, `ids_from: github` and
  `worktree_setup`; its build and Tier 2 seed `question` name none of the listed terms, ≤70 words.
- R4: one test per fact, each fixture with the fact, asserting it is in `question`.
- R5: parametrized over every form's answers.
- R6: `tests/test_metrics.py`, a build span and a land span, `show the details` then `yes`.
- R7: the existing `hold.run` and `shown` tests unchanged; a new test of `SEED_SHOWN`'s keys,
  in `tests/test_factory_seed.py` beside them, since its fixture (`_seeded()`) lives there.
- R8, R9: `checks.md` sections (only a deliberate revert could fail them). The skill-quote tests
  read the details' quote, and `test_every_gate_offers_two_to_four_answers` passes over the
  details quotes (`DETAILS_QUOTES`), which no dialog asks and so carry no answers.

## Rollback

`git revert` undoes it all: nothing is written outside the repo, and no record's shape changes
(`hold.run` and `SEED_SHOWN` hash the same inputs). A skill session started before the revert
would ask the short form once more; nothing it wrote differs.
