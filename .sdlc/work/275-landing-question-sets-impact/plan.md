---
id: 275
slug: landing-question-sets-impact
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 275 — The landing's question lets the person change the impact · plan

> Written after reading `landing.py` (`land_shown()`, `land_question()`, `_land_readiness()`,
> `cmd_land()`, `land_message()`, `_land_commit()`, `train_names()`, `_train_begin()`),
> `factory.py`'s `cli_train` and `IMPACT_RE`, `metrics.py`'s `parse_trailers()` and docstring, the
> land skill and the factory README.

## Files to change

- `plugins/factory/scripts/factory.py`: `IMPACTS = ("major", "minor", "patch", "none")` beside
  `IMPACT_RE`; `cli_train` gains `--impact NNN=<part>` (`action="append"`), passed to `cmd_train`.
- `plugins/factory/scripts/landing.py`:
  - `land_shown()`: an `  Impact: <part> (its approver's)` / `  Impact: none proposed` line right
    under each change's title (R1).
  - `land_question()`: first clause `each shipped with its approver's impact as shown, or the one
    you give`; answers `(yes / yes, with a change / leave one out / no)`; docstring (R2).
  - `cmd_train()` / `_train_begin()`: take `impacts: list[str] | None`; `_persons_impacts()`
    (new) checks each against `factory.IMPACTS`, the batch (`names_change()`), `--by person` and
    one value a change, and drops one equal to `read_impact()`; the rest are stored as
    `changes[name]["impact"]` (R3).
  - `persons_impact(root, folder)` (new, small): the train entry's `impact` via `train_names()`,
    else None. `_land_readiness()` returns it as `persons`, the approver's as `proposed`. Used by `_land_readiness()` (R6: the impact it checks is the person's, else the
    approver's) and `cmd_land()` (R4: `_set_impact()` with it).
  - `land_message()` / `_land_commit()`: an optional `persons` impact and the approver's; the
    trailer gains `impact=<p> proposed=<a|unset>` before any `unreviewed=` (R5). Both the first
    run and the rerun after a failed commit pass it, so a rerun's message is the same.
  - `land_signals()` untouched (R7).
- `scripts/metrics.py`: docstring documents `impact=` and `proposed=` on `Sdlc-Landed` (R5);
  `parse_trailers()` already reads `key=value` fields, so no code.
- `plugins/factory/skills/land/SKILL.md`: description, Step 2's quoted question and its
  `yes, with a change` paragraph, Step 3's `--impact <NNN>=<part>` handling and `commit` bullet
  (R8, R9).
- `plugins/factory/README.md`: line on what a batch ships with, and the `yes, with a fix` line
  (R9).
- Tests: `tests/test_land.py` (R1, R2 updates, R4–R9 new), `tests/test_train.py` (R2 update, R3
  new), `tests/test_metrics.py` (R5 read-back).

Reused: `read_impact()`, `_set_impact()`, `train_names()`, `factory.names_change()`, the `--fix`
checking pattern in `_train_begin()`, `parse_trailers()`.

## Work order

1. **The dialog and the question (R1, R2).** `land_shown()` impact line; `land_question()` words.
   Update the exact-text tests in `test_land.py`/`test_train.py`; add
   `test_land_shown_names_each_changes_impact`.
2. **`--begin --impact` (R3).** `IMPACTS`, the flag, the checks and the stored value. Tests:
   stores, refuses not-person, refuses outside batch/values/two values, pin to `sdlc.py`.
3. **Landing with it (R4, R5, R6).** `_persons_impact()`, `_land_readiness()`, `cmd_land()`,
   `land_message()`. Tests: changed impact stamped and on the trailer, unchanged keeps approver's
   and today's trailer bytes, none proposed lands with the person's, metrics read-back.
4. **Still a signal (R7).** Test only: an approver's `major` with a person's `minor` stays
   `impact: major`, not clear, `land --by auto` refused, `--begin --by auto --impact` refused.
5. **The skill and the docs (R8, R9).** SKILL.md, README.md; tests on the skill and on no
   `yes, with a fix` left.

## Tests

- R1: `test_land_shown_names_each_changes_impact`; exact-text `land_shown` tests updated.
- R2: the question tests in `test_land.py` and `test_train.py`, updated to the new words.
- R3: `test_train_begin_stores_the_persons_impact`, `test_train_begin_refuses_an_impact_not_by_person`,
  `test_train_begin_refuses_an_impact_outside_the_batch_or_the_values`, `test_factory_impacts_match_sdlcs`.
- R4: `test_a_batch_landed_with_a_changed_impact_stamps_it`,
  `test_a_batch_landed_without_a_change_keeps_the_approvers`.
- R5: `test_a_changed_impact_is_recorded_on_sdlc_landed`,
  `test_sdlc_landed_reads_back_impact_and_proposed`.
- R6: `test_a_persons_impact_lands_a_change_with_none_proposed`.
- R7: `test_a_changed_impact_never_clears_a_batch`.
- R8: `test_the_land_skill_passes_a_changed_impact_by_value`.
- R9: `test_no_doc_names_yes_with_a_fix`.

## Rollback

`git revert` undoes everything. A train state file in the git common dir written by this version
may carry an `impact` key on a change's entry; an older script ignores it (it reads keys by name),
so a train begun before a revert lands with the approver's impact. Commits already landed keep their
`impact=`/`proposed=` fields; `parse_trailers()` reads unknown fields harmlessly, so nothing needs
undoing there.
