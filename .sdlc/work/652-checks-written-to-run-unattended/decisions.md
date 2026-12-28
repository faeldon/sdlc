# Decisions

- [x] D1 (builder round 1, default): Leave `build/round-<N>.off-list.md` and `runs/checks-told` out of `RECORD_GLOBS`, so the landing doesn't refuse a hand-edited copy? Going ahead with leaving them out unless told otherwise. → settled by the approver: The spec answers it. Neither new record, `build/round-<N>.off-list.md` or `runs/checks-told`, is a verdict. An unvouched copy reads as none, which is today's behaviour. The code reviewer confirmed this, and `run_state._off_list()` reads the record only when the ledger vouches for it.
  - OPTION: leave them out — like `round-<N>.panel.md`; a forged record only asks for one extra fix session or skips a tell, and the precheck still holds any off-list check; a hand edit never stops a landing
  - OPTION: add them — `land` refuses a change with a forged copy of either; one more way a stray edit stops the landing
  - WHY: neither record is a verdict: an unvouched one reads as none, which is today's behaviour
  - REASON: spec
