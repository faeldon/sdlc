---
id: 311
slug: kept-change-back-to-factory
kind: plan
created: 2026-12-07
updated: 2026-12-08
---

# 311 — A change the landing review kept goes back to the factory, not to ship by hand · plan

> Written after reading `landing.py`'s `land_verdict()`, `land_signals()`, `cmd_land_check()`,
> `land_shown()`, `cmd_land_fix()`, `_amend_record()`, `cmd_land_close()` and the train's
> reading, and the tests that drive them (`tests/train_driver.py`).

## Files to change

- `plugins/factory/scripts/landing.py`:
  - `land_reviews(path, roles)` (new): the reply parsing lifted out of `land_verdict()`.
  - `_fix_tried(folder, k)` (new): the earlier kept round a fix in `land-<k>` followed, or None.
  - `kept_at_landing(folder)` (new): the newest answered landing round's kept changes and offer.
  - `land_verdict()`: its kept branch words the factory's way on, or `ship it by hand` once tried.
  - `SIGNAL_KINDS` gains `kept`; `land_signals()` adds it, or excludes a tried change.
  - `cmd_land_check()`: each entry carries `kept`; `land_shown()` renders it.
  - `_say_fixed(root, folder, k, words)` (new), called from `cmd_land_fix()`'s commit branch.
  - `_relanded_by_person()` (new, D2), called first in `cmd_land_close()`: a change already a
    landing commit when a train the person began took it (`relanded`, recorded per change by
    `train --begin`) has its `Sdlc-Landed: by=auto|autopilot` rewritten `by=person`, the line's
    other keys kept, so close takes the fix. A change landed by=auto inside the person's own train
    (181 R9) isn't `relanded`, and close still refuses its fix.
- `plugins/factory/skills/land/SKILL.md`: Steps 1, 2, 3 (*Resuming*) and 4 (R9).
- `plugins/factory/README.md`: the landing section (R10).
- `tests/test_land.py`: R1, R2, R3, R4, R5, R6, R8 tests.
- `tests/test_train.py`: R7's end-to-end test.
- `tests/test_autopilot.py`: `test_every_signal_has_a_kind` reaches `kept`.
- `tests/test_skills.py`: `test_land_sends_a_kept_change_back_to_its_builder` (R9, R10).

Reused, never re-derived: `factory.read_verified()`, `factory.KEPT_RE`, `factory.land_ask()`,
`factory.land_round()`, `read_fix_words()` (R1's round trip), `_amend_record()`.

## Work order

1. `land_reviews()` refactor, behaviour unchanged (existing `land_verdict` tests stay green).
2. `kept_at_landing()` + `_fix_tried()`, tested by R1 and R2 on hand-written round folders.
3. `land_verdict()`'s kept wording (R5), and the pin on every other stop (R6).
4. `kept` signal and exclusion (R3), the entry's `kept` and the preview block (R4).
5. `_say_fixed()` in `land-fix --commit` (R8).
6. The end-to-end train (R7): first train (passing itself, by auto) keeps change 2, the rerun by
   person with the offered fix lands it, recorded `by=person` (D2).
7. Skill and README text (R9, R10), with their pin.

## Tests

- R1: `test_land.py::test_kept_at_landing_reads_the_newest_answered_round`
- R2: `test_land.py::test_a_fix_after_a_kept_round_counts_as_tried`
- R3: `test_land.py::test_land_check_signals_or_excludes_a_kept_change`;
  `test_autopilot.py::test_every_signal_has_a_kind` extended
- R4: `test_land.py::test_land_shown_offers_the_kept_lines`
- R5: `test_land.py::test_a_kept_landing_round_points_back_to_the_factory`
- R6: `test_land.py::test_only_a_kept_change_goes_back_to_the_factory`
- R7: `test_train.py::test_a_kept_change_lands_through_a_fix_at_its_next_landing`
- R8: `test_land.py::test_a_landing_fix_is_said_in_the_commit`
- R9, R10: `test_skills.py::test_land_sends_a_kept_change_back_to_its_builder`

## Rollback

`git revert` undoes all of it. Nothing is written outside the repo but the commit-message
paragraph `_say_fixed()` adds to a change landed after this ships, which stays in that change's
history (harmless prose, never a trailer).
