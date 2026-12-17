# 422-landing-robustness-undo-first-ignored-digest-checks-proof — entries

Retire 2026-12-14-32: taken in by 422-landing-robustness-undo-first-ignored-digest-checks-proof
Retire 2026-12-17-12: taken in by 422-landing-robustness-undo-first-ignored-digest-checks-proof
Retire 2026-12-17-13: taken in by 422-landing-robustness-undo-first-ignored-digest-checks-proof

## [2026-12-17-19] [nit] the test runs `cmd_train(root)` between `land` and `--stop`, which sets `mine["pre"]`, so deleting the `or _landing_commit(tree, name) is not None` half of `committed` in `_train_stop()` would still pass it; add a stop straight after `land`, before any `cmd_train(root)`, asserting no `moved_undo`

Raised by the test review of 422-landing-robustness-undo-first-ignored-digest-checks-proof, round 2: tests/test_land.py:4652: the test runs `cmd_train(root)` between `land` and `--stop`, which sets `mine["pre"]`, so deleting the `or _landing_commit(tree, name) is not None` half of `committed` in `_train_stop()` would still pass it; add a stop straight after `land`, before any `cmd_train(root)`, asserting no `moved_undo`

Theme: tests
Paths: tests/test_land.py
Cost: S
Value: med
Raised by: 422-landing-robustness-undo-first-ignored-digest-checks-proof (correctness)
