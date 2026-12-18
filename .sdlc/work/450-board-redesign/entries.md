# 450-board-redesign — entries

## [2026-12-18-24] [nit] the Copy assertion accepts either `Copied` or `Copy failed`, so it can't tell the failure branch from the success branch.

Raised by the test review of 450-board-redesign, round 1: tests/test_board_browser.py:541: the Copy assertion accepts either `Copied` or `Copy failed`, so it can't tell the failure branch from the success branch. R10's "failed copy says so" has no test that forces a rejected `writeText`.

Theme: tests
Paths: tests/test_board_browser.py
Cost: S
Value: med
Raised by: 450-board-redesign (correctness)
