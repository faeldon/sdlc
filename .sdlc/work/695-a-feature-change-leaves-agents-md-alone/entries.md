# 695-a-feature-change-leaves-agents-md-alone — entries

## [2026-12-31-8] [nit] `WRITES_BEFORE_A_WAIT` and `WRITES_WITH_NO_WAIT` are hand lists.

Raised by the test review of 695-a-feature-change-leaves-agents-md-alone, round 1: tests/test_modules.py:3280: `WRITES_BEFORE_A_WAIT` and `WRITES_WITH_NO_WAIT` are hand lists. A new write that carries the tag but isn't added to them passes silently, and a new write with no tag at all still fails nothing. Something that scans the sources for the tag and compares that set with the lists would make a new write fail the gate, as the old `AGENTS.md` list did.

Theme: tests
Paths: tests/test_modules.py
Cost: M
Value: med
Raised by: 695-a-feature-change-leaves-agents-md-alone (correctness)
