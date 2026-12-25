# 555-factory-lands-through-prs — entries

## [2026-12-25-25] [nit] `closed_on_base()` trusts a commit subject alone; also check the `Close` commit's trailers or its parent shape against `proposed.commits`

Raised by the security review of 555-factory-lands-through-prs, round 1: plugins/factory/scripts/landing.py:3600: `closed_on_base()` trusts a commit subject alone; also check the `Close` commit's trailers or its parent shape against `proposed.commits`

Theme: robustness
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 555-factory-lands-through-prs (contract)

## [2026-12-25-26] [nit] a resumed proposal falls through to `close --approved` on `stale` without knowing why it is stale; stop for `/sdlc:close` unless the stale is close's own unfinished push

Raised by the security review of 555-factory-lands-through-prs, round 1: plugins/factory/scripts/landing.py:3530: a resumed proposal falls through to `close --approved` on `stale` without knowing why it is stale; stop for `/sdlc:close` unless the stale is close's own unfinished push

Theme: robustness
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 555-factory-lands-through-prs (contract)
