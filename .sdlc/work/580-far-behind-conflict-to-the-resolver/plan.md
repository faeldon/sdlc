---
id: 580
slug: far-behind-conflict-to-the-resolver
kind: plan
created: 2026-12-26
updated: 2026-12-26
---

# 580 — A far-behind change's conflict at train --begin goes to the resolver · plan

> Written after reading `_train_begin()`, `_bring_up_behind()`, `_back_to()` and `_train_stop()`
> in `train.py`, `fresh_branch()` and `cmd_fresh()` in `factory.py`, `BEHIND_SAID`,
> `closed_on_base()` and `_pr_waiting()` in `landing.py`, and the 415/422 tests in
> `tests/test_land.py`.

## Files to change

- `plugins/factory/scripts/factory.py`: `fresh_branch()` returns `("conflict", None, "<name>
  conflicts with <base> in <files>")` when `resolve --abort` reports `aborted`; the failed abort
  stays `"refused"` with today's full words. `cmd_fresh()` appends today's person suffix to a
  `conflict`'s why, so its output is unchanged. Docstrings of both.
- `plugins/factory/scripts/train.py`: `_bring_up_behind()` returns a third dict, `kept`, for a
  `conflict`; `_train_begin()` neither ejects nor counts those, and reports them as `to_resolve`.
  Docstring. Reuses `_back_to()`, `_train_stop()` and every stack step unchanged.
- `plugins/factory/scripts/landing.py`: `BEHIND_SAID` reworded, and the comment above it;
  `closed_on_base()` keeps a `Close <name>` only with one parent and `Sdlc-LandedVia: way=pr
  commits=<n>` (read by `factory._words()`), `n` equal to `proposed.commits` when recorded and
  non-zero. `train.py`'s step-0 stop reworded to "no Close <name> that close proposed".
- `tests/test_land.py`: R1/R2 test replacing the 415 left-out test; R3, R4, R6 tests; R8's
  extra asserts in `test_a_far_behind_change_signals_behind`.
- `tests/test_factory_gate.py`: R5's test, beside the existing `fresh` tests.
- `tests/test_train_lifecycle.py`: the `conflicts` way renamed `refused`, returning `("refused",
  None, …)`, and a `conflict` way beside it, a kept change taking `None → live`; `_through_pr()`'s
  stand-in `Close` carries `Sdlc-LandedVia: way=pr commits=1`.
- `tests/test_land_pr.py`: R10's test.
- `plugins/factory/skills/land/SKILL.md` (Step 1's signal list, Step 3's `--begin` paragraph naming
  `to_resolve`), `plugins/factory/README.md` (the far-behind sentence).
- `.sdlc/work/580-…/checks.md` (new): R9's check.

## Work order

1. **`fresh_branch()` tells a conflict from a refusal (R5).** Test that `cmd_fresh` on a real
   conflict says `state: refused` and today's words; split the return; `cmd_fresh` keeps its text.
2. **Begin keeps a conflicting far-behind change (R1, R2, R4, R6, R7).** Replace the 415 left-out
   test with the kept one, driven through `land` and `resolve --onto` to `resolve`; add the
   other-refusals test and the stop test; change `_bring_up_behind()` and `_train_begin()`; rename
   the lifecycle stand-in. The four 415/422 tests run unchanged.
3. **The resolution is reviewed before close (R3).** Drive the kept change through
   `resolve --continue` to the round's `review`, never `close` before it passes. No code expected:
   the stack's path already does it.
4. **The question says so (R8).** Reword `BEHIND_SAID`; extend the signal test.
5. **`closed_on_base()` checks the commit's shape (R10).** Test with trailerless, miscounted,
   two-parent and correct `Close` commits; implement; fix the lifecycle stand-in.
6. **Docs (R9).** Skill, README, docstrings, comment; write `checks.md`; grep the docs for every
   other restatement.

## Tests

- R1, R2: `test_a_far_behind_change_git_cant_bring_up_stays_in_the_train` (`tests/test_land.py`),
  with `factory.agent` stood in to raise during `--begin`.
- R3: `test_a_far_behind_conflict_is_reviewed_again_before_it_closes`, landed `--by auto` so
  `land --close` refuses the unreviewed resolution too (under `--by person` only the reading holds
  it back).
- R4: `test_a_begin_move_refused_otherwise_is_left_out` (each of `fresh_branch()`'s four other
  refusals is `refused`, then begin with one stood in), and
  `test_each_command_makes_a_changes_declared_moves_and_no_other` with its `refused` way.
- R5: `test_fresh_refuses_a_real_conflict_for_the_person` (`tests/test_factory_gate.py`).
- R6: `test_a_kept_far_behind_change_stops_where_it_was`.
- R7: the existing 415/422 tests, unchanged.
- R8: `test_a_far_behind_change_signals_behind`'s added asserts, and the 415 brought-up test.
- R9: `checks.md`, `## No doc leaves a far-behind conflict to the person`.
- R10: `test_a_close_subject_alone_never_finishes_a_proposed_change` (`tests/test_land_pr.py`).

## Rollback

`git revert` covers it all: no data is written outside the repo, no record's shape changes (a kept
change's `moved` record reads as a refused one did), and no lifecycle state is added. A train
under way when the revert lands holds a kept change as a plain live member, which the reverted code
stacks and hands to the resolver the same way.
