# 364-ci-machine-free-tests — entries

## [2026-12-14-4] [bug] REFERENCE.md still calls the `vet` audit `check`

Found by the review of 364-ci-machine-free-tests.
pre-existing: [context] docs/REFERENCE.md:658: lines 658-659, 680, 696, 706, 710, 752, 762, 816 and 1303 still call the change-folder and register audit `check` (`sdlc.py check`). Line 577 says it was renamed to `sdlc.py vet` with no alias, so each of these should say `vet`. The `[commands] check` mentions elsewhere are correct and stay.

Severity: low
Paths: docs/REFERENCE.md
