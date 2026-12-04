# 242-recover-items-as-written — entries

## [2026-12-04-7] [nit] brace expansion in `recover_subjects()` has no cap; a subject with many `{a,b}` groups grows exponentially; return None past a fixed count so the refusal quotes it

Raised by the security review of 242-recover-items-as-written, round 1: plugins/factory/scripts/landing.py:384: brace expansion in `recover_subjects()` has no cap; a subject with many `{a,b}` groups grows exponentially; return None past a fixed count so the refusal quotes it

Theme: robustness
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 242-recover-items-as-written (contract)
