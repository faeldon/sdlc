---
id: 418
slug: landing-fix-to-own-records-is-a-fix
tier: 1
impact: patch
stage: shipped
created: 2026-12-17
opened: 2026-12-17T03:47Z
updated: 2026-12-17
shipped: 2026-12-17
idea: 2026-12-17-8
depends_on:
serves: [O3]
origin: host
fixes: [2026-12-17-8]
---

# 418 — A landing fix that edits only the change's own checks.md, plan.md or intent.md is taken as stacked

## Problem

A landing train of one stops with "gate named twice" when the person's fix at landing (`yes, with
a change`) edits only the change's own `checks.md`, `plan.md` or `intent.md` (bug 2026-12-17-8).
`_tree_changed()` in `plugins/factory/scripts/landing.py` (line ~3025) diffs the stacked commit
against the fixed one with `.sdlc/work/` excluded, so a fix confined to the change's own records
reads as no change. `_train_reading()` (line ~3459) then never takes the amended commit as
`stacked`: the tip's gate runs on the amended `HEAD` but is never found against the recorded
stacked commit, and the loop stops because it named the same step twice. Yet the landing's own
rules say an edit to the change's own `checks.md`, `plan.md` or `intent.md` is a fix (a
`checks.md` one going through `checks` before any `accept`). Seen using the plugin in another repo.

## Outcome

- A fix at landing that changes only the change's own `checks.md`, `plan.md` or `intent.md` is taken
  as the stacked commit, so the tip's gate runs once on it and is found, and a train of one lands.
- A difference anywhere else under `.sdlc/work/` (its run records, another change's folder, the
  `Close` commits' removals) still counts as no change, as today.
- A test lands a train of one whose stored fix edits only its `checks.md`: the checks are judged
  (`checks`), one gate runs after the fix, nothing stops, and the `Close` commit carries the shorter
  `checks.md`. It fails before the fix and passes after.
- `./check.sh` passes.
- **Moves O3:** a landing fix to a change's own records no longer stops the train for the person.

## Affected

- **Area:** the factory's landing train.
- **Files & components:** `plugins/factory/scripts/landing.py` (`_tree_changed()`,
  `_train_reading()`), `tests/test_train.py`.
- **Downstream:** every landing with a fix, by hand or by autopilot.
- **Contracts:** `landing.py` is on `[review] sensitive`; the train re-stacks what is above a change
  on its fixed commit; an exclude pathspec in `git diff` wins over a path named beside it.

## Constraints

- No other path under `.sdlc/work/` starts counting as a change.
- Git calls go through `factory._git_call()`, as today.

## Open questions

- None.

## Approach

Give `_tree_changed()` an optional change name. When the diff outside `.sdlc/work/` is empty and a
name is given, run a second `git diff --quiet` over that change's own three files alone
(`<work>/<name>/checks.md`, `plan.md`, `intent.md`), in a call of its own, since an exclude
pathspec wins over a path named beside it. Pass the name from `_train_reading()`'s
amended-commit check. Add `test_a_train_of_one_whose_fix_edits_only_its_checks_reaches_the_gate`
to `tests/test_train.py`, beside `test_a_train_fix_that_removes_a_check_reaches_the_gate`, as the
bug describes it.
