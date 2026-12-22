
**Resolved from the code**

- **Should the landing flag a patch round's paths as unreviewed when it ran no review?** Yes, and it already does at `stage: test` (`land_unreviewed()`, 456 R17). It misses a change a train put back, because `_unreviewed_at_test()` returns nothing once the landing commit exists. The README promises the signal without that exception, so I read it as a gap, not a design choice, and R5 builds it.
- **Where does the declaration live?** In `run_records.py`, beside `patch_reading()`. Both scripts already load it, so there is nothing to pin. The intent's Outcome says "beside `patch_state()`", which is in `factory.py`; I followed its open question instead.
- **Is a running round its own signal kind?** No, it is `unbuilt`. Autopilot already holds and weighs that kind, so nothing there changes.

**Added beyond the intent's words**

- **R4, offering kept lines again after a stopped round.** Today a round that stops on a red gate loses the landing's kept lines: the next round is never offered them. With the intent's stricter clearing rule, that change's signal would never clear.

**Left for you**

1. **Should your own yes be able to land a change while its patch round runs?** As drafted it can: you see the wait, and `land --by person` still goes ahead, as with every other signal. A round opened between your yes and the commit isn't caught either. Refusing in `land` would close both, but the train would eject the change, which your constraint rules out ("never shown as a landing stop or a failure"). I followed the intent.
2. **Should a put-back change's commit also record the unreviewed count?** R5 shows the paths in the question, but the amended commit keeps its first `Sdlc-Landed` line, so retro won't count them. The commit still holds the round's `REVIEWED: no` record. Adding the count means rewriting a trailer the metrics read, so I left it out.
3. **Should a stopped round on a put-back change send you to build?** `status` and the board would both still say `/sdlc-factory:land NNN`, and `land-check` then says to build again. The intent doesn't mention this case, so I kept today's behaviour. Changing it is one more case in the shared function.

**Design notes**

- Every decision in them is a requirement or under *Alternatives rejected*. The diagram and the other lifecycles stay with seed 2026-12-22-7.
- **One disagreement:** the notes say a guarded step "refuses" in each state its guard refuses, while the intent asks for a signal. The intent wins, which is what question 1 is about.
- They name no image or file I couldn't read, and no nits were offered.
