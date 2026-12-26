# 612-tracker-sends-bodies-as-bytes — entries

## [2026-12-27-1] [nit] the new test isn't marked `@pytest.mark.portable` the way the intent's Outcome asks (unless the module marks it portable as a whole), so CI's Windows job might skip the one platform where the bug happens

Raised by the security review of 612-tracker-sends-bodies-as-bytes, round 1: tests/test_windows.py:257: the new test isn't marked `@pytest.mark.portable` the way the intent's Outcome asks (unless the module marks it portable as a whole), so CI's Windows job might skip the one platform where the bug happens

Theme: tests
Paths: tests/test_windows.py
Cost: S
Value: med
Raised by: 612-tracker-sends-bodies-as-bytes (contract)
