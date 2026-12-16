---
id: 400
slug: landing-keeps-fix-and-retries-refusal
kind: plan
created: 2026-12-16
updated: 2026-12-16
---

# 400 — A landing keeps its fix through an ejection, and retries a refusal whose cause is gone · plan

> Written after reading `landing.py`'s train (`_put_back()`, `_train_eject()`, `_train_stop()`,
> `_train_fail()`, `_train_cleared()`, `_train_reading()`, `_run_plan()`, `cmd_land_fix()`,
> `land_signals()`, `land_shown()`, `land_question()`, `cmd_land_check()`), autopilot's
> `land_batch()`, and the train tests' driver (`tests/train_driver.py`).

## Files to change

- `plugins/factory/scripts/landing.py`: `FIX_DOCS` loses `spec.md` (R12); `_put_back()` restores
  each `FIX_DOCS` path from `pre` or removes it (R1); new `LAND_FIX_CARRIED`, `_carry_fix()`
  called from `_train_eject()`/`_train_stop()` (R2); new `carried_fix()` read by `land_signals()`
  (a `fixed` signal), `cmd_land_check()` (`carried` on the entry), `land_shown()` and
  `land_question()` (R3); `_stored_fixes()` takes the carried fixes and refuses them off
  `--by person` (R4); `cmd_land_fix --commit` unlinks the carried file (R5); new
  `_worktree_print()`, `_train_fail()` storing `failed_print`/`failed_in_rebase`/`retried`,
  `_train_reading()` comparing prints, its `resolve` reading's `retried`, `_run_plan()` skipping
  the resolver on `retried`, `resolve --onto` and `_train_cleared()` clearing it (R7–R11).
- `plugins/factory/scripts/autopilot.py`: `land_batch()` holds an entry with `carried` (R6).
- `plugins/factory/skills/land/SKILL.md`: what a put-back keeps, the carried fix, a rerun after a
  refusal, Step 2's fullest form gains the clause (R14). No bash block or rule changes.
- `plugins/factory/README.md`: the same, `runs/land-fix-carried` in the run-files table, and the
  *Per-command slots* paragraph's scope (R13, R14).
- `tests/test_train.py`: R1, R2, R4, R5, R7–R11 tests; `test_train_run_stops_at_a_refusal`
  replaced.
- `tests/test_land.py`: R3's tests, the `land_question()` case, R12's `spec.md` case.
- `tests/test_autopilot.py`: R6's test.
- `.sdlc/work/400-…/checks.md` (new): R13's and R14's acceptance checks.

Reused, not re-derived: `factory._vouch()`/`vouched()`, `read_fix_words()`, `_status_entries()`,
`_git_run(binary=True)`, `factory._rebasing()`, `_amend_record()`, the existing `fix` step.

## Work order

1. **Put-back takes the fix's documents (R1, R12).** Test an ejection after `land-fix --commit`
   added a code file and a `checks.md` section; then the `_put_back()` restore. `FIX_DOCS` drops
   `spec.md` with its `test_land.py` case.
2. **Carry (R2).** `_carry_fix()` from eject and stop, vouched, amended in; parametrized test.
3. **Show (R3).** `carried_fix()`, the signal, `carried`, `shown`, the question's clause; tests in
   `test_land.py`.
4. **Begin (R4) and replay (R5).** `_stored_fixes()` with carried fixes; `land-fix --commit`
   removes the file; the end-to-end test with the fake `claude`.
5. **Autopilot (R6).** The hold in `land_batch()`; its test.
6. **Print and retry (R7, R8, R9, R11).** `_worktree_print()`, `_train_fail()`, the reading; the
   tests replacing `test_train_run_stops_at_a_refusal`.
7. **Retried resolution (R10).** `retried` through the reading and `_run_plan()`.
8. **Docs and checks (R13, R14).** SKILL.md, README, `checks.md`.

## Tests

- R1: `test_a_put_back_takes_a_landing_fixs_documents_with_its_code`.
- R2: `test_a_put_back_carries_its_fix` (eject/stop × done/not reached).
- R3: `test_land_check_shows_a_carried_fix_and_is_never_clear`,
  `test_a_carried_fix_it_cant_vouch_for_is_none`, a `land_question()` case
  (`test_the_question_names_a_carried_fix_only_with_one`).
- R4: `test_train_begin_stores_a_carried_fix_and_a_given_fix_replaces_it`,
  `test_train_begin_refuses_a_carried_fix_not_by_person`.
- R5: `test_an_ejected_fix_is_made_again_at_the_next_landing`.
- R6: `test_autopilot_holds_a_change_carrying_a_fix`.
- R7: `test_a_refusal_records_its_worktree_print`.
- R8: `test_a_refusal_whose_cause_is_removed_resumes_at_its_step`,
  `test_a_refused_commit_whose_stray_is_removed_commits`,
  `test_a_refusal_with_nothing_changed_stays_an_eject_naming_it`.
- R9: `test_a_gate_or_review_fault_is_never_retried`.
- R10: `test_a_retried_resolution_runs_only_resolve_continue`.
- R11: `test_a_refusal_with_no_print_stays_an_eject`.
- R12: the `spec.md` case in `test_a_fix_to_the_changes_own_documents_is_a_fix`.
- R13, R14: `checks.md` sections.
- R15: the `check` command.

As built, beside the plan: `test_resolve_continue_reads_status_once` stands in for the refusal's
print, which reads `git status` itself after `--continue`'s own checks; the unticked case of
`test_a_carried_fix_it_cant_vouch_for_is_none` reads `carried_fix()` alone, since an unticked line
is an open-decision signal of its own; R5's end-to-end test gives the fake approver a
`CHECKS: HARMLESS` reply, since the replayed fix changes `checks.md` after the yes.

## Rollback

`git revert` undoes the code. Not covered: a live train's state file in the git common dir may hold
`failed_print`, `failed_in_rebase` and `retried` keys, which the old code ignores (a `failed` still
ejects); a change folder may hold `runs/land-fix-carried` and its ledger line, which the old code
never reads: delete the file by hand (`git rm <folder>/runs/land-fix-carried` in that change's
worktree) if the person wants its next landing to forget the fix.
