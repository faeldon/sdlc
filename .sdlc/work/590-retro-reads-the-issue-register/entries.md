# 590-retro-reads-the-issue-register — entries

Retire 2026-12-26-12: taken in by 590-retro-reads-the-issue-register

## [2026-12-26-31] [nit] `issue_drop()` takes an overflow `intent.md` comment from any author; keep only `authorAssociation` in `TRUSTED`, as `history_of()` and `view()` do

Raised by the security review of 590-retro-reads-the-issue-register, round 1: scripts/sdlc.py:9512: `issue_drop()` takes an overflow `intent.md` comment from any author; keep only `authorAssociation` in `TRUSTED`, as `history_of()` and `view()` do

Theme: robustness
Paths: scripts/sdlc.py
Cost: S
Value: med
Raised by: 590-retro-reads-the-issue-register (contract)
