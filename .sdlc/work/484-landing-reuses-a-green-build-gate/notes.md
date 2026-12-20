# Notes

- [x] `STEP_GIT_BOUND` (`tests/test_train.py`) says it was measured at 142 plus 10%. The base → nit: 2026-12-20-28
  commit already measures 156, exactly at the bound, so any later change that adds one git call to
  `land`, `gate --land` or `land --close` fails it. Measure again and restate the bound and its
  comment.
- [x] `factory._unseen_paths()` (484) and `landing._all_untracked_outside()` both list untracked → seed: 2026-12-20-29
  paths outside a change, each with its own exemptions. Folding them into one would keep their
  rules in step.
