# 484-landing-reuses-a-green-build-gate — entries

## [2026-12-20-28] [nit] remeasure STEP_GIT_BOUND and restate its comment

Left undone by 484-landing-reuses-a-green-build-gate, filed as a nit when it landed: `STEP_GIT_BOUND` (`tests/test_train.py`) says it was measured at 142 plus 10%. The base commit already measures 156, exactly at the bound, so any later change that adds one git call to `land`, `gate --land` or `land --close` fails it. Measure again and restate the bound and its comment.
See .sdlc/work/484-landing-reuses-a-green-build-gate/notes.md in its commit.

Theme: tests
Paths: tests/test_train.py
Cost: S
Value: med
Raised by: 484-landing-reuses-a-green-build-gate

## [2026-12-20-29] [idea] Fold factory._unseen_paths() and landing._all_untracked_outside() into one reader. They are copies in two modules, so this needs a pinned-copy decision.

Left undone by 484-landing-reuses-a-green-build-gate, carried forward when it landed: `factory._unseen_paths()` (484) and `landing._all_untracked_outside()` both list untracked paths outside a change, each with its own exemptions. Folding them into one would keep their rules in step.
See .sdlc/work/484-landing-reuses-a-green-build-gate/notes.md in its commit.
Raised 2026-12-20.
