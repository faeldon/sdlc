# 679-broken-base-config-refuses-a-landing — entries

## [2026-12-30-11] [nit] `_config_at(main, trunk)` reads the bare branch name while the new check beside it reads `refs/heads/{trunk}`, so a tag with the base branch's name splits the two; read `refs/heads/{trunk}` in both

Raised by the security review of 679-broken-base-config-refuses-a-landing, round 1: scripts/closing.py:2239: `_config_at(main, trunk)` reads the bare branch name while the new check beside it reads `refs/heads/{trunk}`, so a tag with the base branch's name splits the two; read `refs/heads/{trunk}` in both

Theme: robustness
Paths: scripts/closing.py
Cost: S
Value: med
Raised by: 679-broken-base-config-refuses-a-landing (contract)
