# 604-marshal-adds-ready-changes — entries

Retire 2026-12-27-2: taken in by 604-marshal-adds-ready-changes

## [2026-12-27-8] [nit] `name in state.get("ready_at_begin") or []` is read by Python as `(name in …) or []`, so it raises TypeError if `ready_at_begin` is None.

Raised by the security review of 604-marshal-adds-ready-changes, round 1: plugins/factory/scripts/train.py:2566: `name in state.get("ready_at_begin") or []` is read by Python as `(name in …) or []`, so it raises TypeError if `ready_at_begin` is None. Today `_no_additions()` always runs first and guarantees a list. Write `name in (state.get("ready_at_begin") or [])`.

Theme: robustness
Paths: plugins/factory/scripts/train.py
Cost: S
Value: med
Raised by: 604-marshal-adds-ready-changes (contract)
