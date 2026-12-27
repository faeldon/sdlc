# 596-marshal-plans-the-train — entries

Retire 2026-12-26-27: taken in by 596-marshal-plans-the-train
Retire 2026-12-26-33: taken in by 596-marshal-plans-the-train

## [2026-12-27-2] [nit] `_fault_refusal` checks each `EVIDENCE:` line with `line not in tail`, a substring test.

Raised by the code review of 596-marshal-plans-the-train, round 1: plugins/factory/scripts/train.py:2332: `_fault_refusal` checks each `EVIDENCE:` line with `line not in tail`, a substring test. A very short line such as `error` passes the "word for word" check and also matches the evidence's own-gate-record test. Require the evidence to match a whole output line, or set a minimum length.

Theme: robustness
Paths: plugins/factory/scripts/train.py
Cost: S
Value: med
Raised by: 596-marshal-plans-the-train (correctness)
