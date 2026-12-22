# 521-board-page-tests-under-node — entries

## [2026-12-22-10] [bug] Clicking a deploy card on the board opens nothing, and the board then misses a change

Found by the review of 521-board-page-tests-under-node.
pre-existing: scripts/board.html:1940: `paintDeploy()` writes to `$("d-needs")`, but the markup's id is `d-yours` (line 523), so clicking a deploy card throws. This is the same bug as the builder's D2 and the unticked line in `notes.md`, so file it once. The fix is that one word, plus removing the `xfail` on `test_the_deploy_drawer_is_built_by_h`.

Severity: med
Paths: scripts/board.html, tests/test_board.py

## [2026-12-22-11] [nit] `raises=RuntimeError` accepts any node failure (a syntax error, or a different throw in the drawer), so the `xfail` can hide a second bug.

Raised by the code review of 521-board-page-tests-under-node, round 1: tests/test_board.py:6781: `raises=RuntimeError` accepts any node failure (a syntax error, or a different throw in the drawer), so the `xfail` can hide a second bug. Have it check that the error is the `replaceChildren` of null thrown in `paintDeploy`

Theme: tests
Paths: tests/test_board.py
Cost: S
Value: med
Raised by: 521-board-page-tests-under-node (correctness)
