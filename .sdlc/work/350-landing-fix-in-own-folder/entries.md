# 350-landing-fix-in-own-folder — entries

## [2026-12-13-3] [nit] no case covers `spec.md`, so dropping it from `FIX_DOCS` fails no test, although the intent names it; add a `("spec.md", ...)` case, or drop it from the tuple if D2's `runs/edited.md` stop makes it unreachable

Raised by the test review of 350-landing-fix-in-own-folder, round 1: tests/test_land.py:5528: no case covers `spec.md`, so dropping it from `FIX_DOCS` fails no test, although the intent names it; add a `("spec.md", ...)` case, or drop it from the tuple if D2's `runs/edited.md` stop makes it unreachable

Theme: tests
Paths: tests/test_land.py
Cost: S
Value: med
Raised by: 350-landing-fix-in-own-folder (correctness)
