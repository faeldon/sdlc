# Decisions

- [x] D1 (builder round 1, default): (in `.sdlc/function-heat.py`) Lower the heat indicator's `TOP` from 8 to 7 so 13 files' rows stay under `EVIDENCE_LIMIT`? Going ahead with 7 unless told otherwise. OPTION: `TOP = 7`: every factory module stays in the heat indicator, as `test_heat_reads_every_factory_module` requires; each file shows one fewer hot function. OPTION: raise core's `retro.EVIDENCE_LIMIT`: every file keeps 8 rows, but it changes a limit every host's retrospective reads. OPTION: leave `tuning.py` out of `FILES`: no change to the output, but the test that keeps every factory module in fails. → decided: the assumed default, confirmed
  - OPTION: `TOP = 7` — every factory module stays in the heat indicator, as `test_heat_reads_every_factory_module` requires. 13 files' rows stay under `EVIDENCE_LIMIT`. Each file shows one fewer hot function.
  - OPTION: raise core's `retro.EVIDENCE_LIMIT` — every file keeps 8 rows. It changes a limit every host's retrospective reads, which is a wider and published effect.
  - OPTION: leave `tuning.py` out of `FILES` — the output doesn't change, but the test that keeps every factory module in fails.
  - WHY: 7461f321 lowered `TOP` from 10 to 8 the same way when `train.py` and `patch_round.py` joined. It is the smallest change that keeps the test green and touches nothing a host reads.
  - WHY: 7461f321 lowered `TOP` from 10 to 8 the same way when `train.py` and `patch_round.py` joined.
  - REASON: scope
