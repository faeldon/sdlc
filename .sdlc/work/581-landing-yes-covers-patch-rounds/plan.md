---
id: 581
slug: landing-yes-covers-patch-rounds
kind: plan
created: 2026-12-26
updated: 2026-12-26
---

# 581 — The landing's yes covers its patch rounds · plan

> Written by the builder after reading `train.py`, `patch_round.py`, `landing.py`, the patch and
> agent parts of `factory.py`, `run_records.py`'s patch and train tables, `tests/train_driver.py`
> and the land skill.

## Files to change

- `scripts/run_records.py`: the ask record's new lines (`PATCH_OPENED_RE`, `PATCH_CAUSE_RE`,
  `PATCH_GATE_RE`, `PATCH_TERMS_RE`), read by `patch_ask_builds()`; `patch_opener()` (R5);
  `PATCH_LIFECYCLE`'s two `train --patch` moves; `LAND_STEPS` gains `patch` (R17).
- `scripts/retro.py`: `EJECT_CAUSES` gains `patch` (R5).
- `plugins/factory/scripts/factory.py`: `read_patch_ask()` reads the new lines (`opened`, `cause`,
  `gate`, `terms`); `TRAIN_PATCHES = 3`; `PATCH_STEPS` gains `check` and `arbitrate`;
  `PATCH_TASKS`, `TASKS`, `TASK_ROLE`, `TASK_PURPOSE`, `TASK_PROMPTS`, `PATCH_TASK_STEP` gain
  `patch-arbitrate`; `PROMPT_PARTS` gains `patch`'s `train`, `gate`, `decide`, `patch-review`'s
  `train`, `land-arbitrate`'s `patch`; `agent --task patch-review` records the build it reads
  (`reviews/patch-<k>/<role>.build`, vouched) as its session starts (R6); the `train --patch` and
  `land --patched` arguments.
- `plugins/factory/scripts/patch_round.py`: `open_train_round()` (R4, R13's before-reading),
  `train_round_reviewers()` and `TEST_PATH_RE` (R7), `terms_reading()`/`terms_changed()` (R13),
  `fixed_lines()` (R12a), `undone_lines()` (R12c), `stop_train_round()` (R15); `patch_verdicts()`
  gains the train branch (`check`, `arbitrate`, kept lines, loops b and c, terms) and
  `_record_patch_end()` the done record's `KEPT:` and `DONE-TREE:` lines; `_patch_task()` the train
  prompts and `patch-arbitrate`.
- `plugins/factory/scripts/train.py`: the reading names a running or unamended train round's step
  first; `patch` in place of a gate eject or a kept-lines stop under `person`/`auto`; the cap, loop
  (a) and (b), `regate` (R10); `train --patch` (`_train_patch()`); `TRAIN_STEPS`, `RUN_STEPS`,
  `_run_plan()`'s one group for `patch-check`; `_put_back()` carries done train rounds (R15).
- `plugins/factory/scripts/landing.py`: `land --patched` (R9); `land_verdict()` reads kept lines
  answered by a done train round, and names its kept lines (R2, R9); `land_question()`'s clause and
  `land_short()`'s line (R16).
- `plugins/factory/prompts/patch.md`, `patch-review.md`, `land-arbitrate.md`: the new parts.
- `plugins/factory/skills/land/SKILL.md`, `resume.md`, `plugins/factory/skills/build/patch-round.md`,
  `plugins/factory/README.md`, `docs/REFERENCE.md`, `docs/PROCESS.md`, `AGENTS.md`: the train
  patches in place (R18).
- Tests: `tests/test_train.py` (R1–R4, R6, R9–R12, R14, R15, R17's commands), `tests/test_patch_round.py`
  (R5, R7, R8, R12's FIXED shapes, R13), `tests/test_land.py` and `tests/test_short_questions.py`
  (R16), `tests/test_patch_lifecycle.py`, `tests/test_train_lifecycle.py` (R17),
  `tests/test_retro.py` (R5), `tests/train_driver.py` (the `patch*` steps, a builder stand-in).
- `.sdlc/work/581-landing-yes-covers-patch-rounds/checks.md`: *The landing's docs say the train
  patches* (R18).

## Work order

1. **The ask record and its readers** (R4's lines, R5): regexes, `read_patch_ask()`,
   `patch_ask_builds()`, `patch_opener()`, `EJECT_CAUSES`. Tested alone, before any reading uses it.
2. **Opening a round from the train** (R1, R2, R3, R4, R11, R12 a/b, R17's `patch`): the reading's
   `patch` for a red laid on a change and for kept lines alone, the cap and loops, `train --patch`
   and `open_train_round()` with its terms reading. Tested by readings with the round's steps
   stood in.
3. **The round's steps under the train** (R6, R7, R8, R12c, R13, R17): `patch_verdicts()`'s train
   branch, `train_round_reviewers()`, the `.build` record, `patch-arbitrate`, the done record,
   `_run_plan()`'s one group. Tested on `patch_verdicts()` and `_run_plan()` directly.
4. **Ending a round** (R9, R10, R14): `patch-end`, `land --patched`, the restack, `regate`, kept
   lines answered. Driven end to end with `drive_train()` and a builder stand-in; then the loop
   killed after `patch-build`.
5. **Putting back** (R15).
6. **The question and the docs** (R16, R18), the existing tests that asserted ejection under
   `person`/`auto` moved to the new behaviour or to autopilot, then `checks.md`.

## Tests

- R1 `test_a_red_laid_on_a_change_patches_it_in_place`; R2 `test_kept_lines_alone_patch_and_other_stops_eject`;
  R3 `test_autopilot_s_train_never_opens_a_round`; R4 `test_train_patch_opens_only_what_the_reading_names`;
  R6 `test_a_train_round_gates_and_reviews_in_one_group`, `test_a_fix_after_a_review_reviews_again`;
  R9 `test_a_done_round_is_amended_then_the_stack_moves`; R10 `test_an_empty_gate_round_gates_again`;
  R11 `test_a_fourth_round_stops_the_train`; R12 `test_each_loop_stops_the_train`;
  R14 `test_a_killed_round_resumes_from_its_records`; R15 `test_a_put_back_keeps_the_train_s_patches`,
  `test_a_put_back_that_cannot_carry_them_refuses`; R17 `test_every_train_step_has_its_commands`
  — all in `tests/test_train.py`.
- R5 `test_a_train_round_reads_as_the_train_s`, R7 `test_train_round_reviewers_by_kind`, R8
  `test_a_train_round_s_asks_are_arbitrated`, R12 `test_fixed_lines_read_in_several_shapes`, R13
  `test_a_patch_that_changes_the_terms_stops` — `tests/test_patch_round.py`; R5's count in
  `tests/test_retro.py`.
- R16: `tests/test_land.py`'s question assertions, `tests/test_short_questions.py`.
- R17: `tests/test_patch_lifecycle.py`, `tests/test_train_lifecycle.py`.
- R18: `checks.md`, and `tests/test_feature_map.py`.

## As built: where it departs from the above

- **Names.** `patch_round.py`'s helpers are `terms_reading()`/`terms_stop()`, `fixed_lines()`,
  `round_lines()`, `same_line()`, `kept_before()` and one `loop_stop()` for loops (b) and (c), with
  `done_record()`, `review_build()`/`record_review_build()` and `train_rounds()`. `TEST_PATH_RE`,
  `FIXED_RE` and `TERMS_SAID` live in `factory.py` (`patch_round.py` defines no constants,
  `tests/test_modules.py`).
- **`open_train_round()`** refuses a stopped round, and a running or done-but-unamended one, before
  it reads the terms; `_train_patch()` relies on it rather than checking again.
- **`patch_kept()`** also offers a done train round's `KEPT:` lines, so a person's later patch round
  can take them up.
- **`_round_step()`** sets the change's `stacked` commit once per done round, after its amend: an
  empty round's amend (records alone) otherwise left `stacked` stale and the regate looped.
- **R15's put-back** carries each done train round's own diff, its `BASE-TREE` to its `DONE-TREE`
  (`_round_diffs()`), not the stacked tip against the first round's base, so a change below's
  patch or a base move never rides along. The diffs are tried on a scratch index before anything
  moves, and the put-back refuses a round done but not yet amended (the loop's `patch-end` amends
  it). The carry is `_carry_rounds()` in `train.py`, amending through `landing._amend_message()`
  (`_amend_record()` uses it too); `train.py` never calls `_amend_patch()` (`tests/test_modules.py`).
- **A train round's replies are bound to the script's write (round 2).** `record_review_build()`
  vouches `<name>.build` beside each reply `agent` writes in a train round (a reviewer's, a
  reviewer's mend, the arbiter's `verified.md`) as the build its session read and the reply's
  hash, and `_reply_current()` compares both. A reply the round's builder rewrites after it reads
  as missing and is asked for again, and `_train_verdicts()` weighs only a `verified.md` current
  that way, else names `arbitrate` again.
- **`fixed_lines()`** also reads each backticked name in a `- FIXED:` line as a part of its own,
  the shape real builder reports give their tagged lines.
- **AGENTS.md (patch round 1):** the 581 sentence is a one-line block of its own between *Landing
  through a pull request* and *Dropping*. The base branch has since rewritten the factory and
  Autopilot blocks, so an edit there conflicted when stacked, and the train's resolver left a line
  past 100 columns. The new place has unchanged lines on both sides, so it merges clean. The
  *skills' cases* block, which the base branch kept as it was, is rewrapped to give back the two
  lines the 400-line Architecture section needs.
- **R10:** a second empty gate round in a row halts the train (`eject`, `cause` `patch`).
- **R16:** the ungated question names the kept-lines patch too (`PATCHED_KEPT_SAID`).
- **The existing ejection tests** keep their subject under an `ejecting` fixture
  (`TRAIN_PATCHERS = ()`), and the 456 put-back test moved to an autopilot train.
- **The prompts' golden copies:** `tests/test_prompts.py` gains `patch-train`, `patch-review-train`
  and `patch-arbitrate`, recorded in `tests/prompts/`, so every new part is rendered; the person's
  patch prompts are unchanged byte for byte.
- **The land skill** stays under its 33,000-byte budget: Step 3's records-ledger bullet moved to
  `resume.md`'s *Where the loop stops*, and the `patch` bullet names the round's first and last
  steps alone.

## Rollback

`git revert` undoes the code. Nothing is written outside the repo but by a landing that runs: a
train state file in the git common dir mid-round would hold `patching`/`regate` keys an older
`train.py` ignores, and a change folder may hold `build/patch-<k>.*` records with `OPENED-BY:` lines
an older `read_patch_ask()` refuses as unread. Undo: finish or `train --stop` any train under way
before reverting; a change with such a round is patched again by hand (`/sdlc-factory:build NNN`).
