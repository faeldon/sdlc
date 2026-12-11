# Decisions

- [x] D1 (builder round 1, blocking): With `holding.py` in `.sdlc/function-heat.py`'s `FILES`, the heat output at its widest is 20,866 characters, over `retro.EVIDENCE_LIMIT` (20,000). Lower `TOP` from 12 to 11? Recommend lowering `TOP` to 11. → decided: lower `TOP` to 11
  - OPTION: lower `TOP` to 11 — 19,156 characters at the widest, under the limit; each file shows 11 functions instead of 12
  - OPTION: raise `EVIDENCE_LIMIT` in `scripts/retro.py` — every file keeps 12 functions; it changes what core's retrospective accepts from every indicator, for one file of this repo
  - OPTION: leave `holding.py` out of `FILES` — no limit moves; `test_heat_reads_every_factory_module` fails, and R10 is unmet
  - WHY: the spec's boundary puts both `TOP` and the limit with the person; `TOP` is this repo's own indicator setting, and the limit is core's
