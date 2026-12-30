
**Open questions resolved**
- *How does the script know the build follows a default?* From the code: `unbuilt_answers()`'s rule for a kept non-builder default (218, 456), applied to the open line. A builder's raise is built. Anyone else's is followed only once a later builder report, or a done patch round, says `- BUILT: D<n>` (R3).
- *Where does a reviewer's default the build doesn't follow go?* To the builder while rounds remain (R4). Otherwise it is escalated and asked in decide, and a kept answer is built by a patch round (R5–R7). It is not made a look: see Alternatives. That was a choice I made, so say if you want the look route.
- *Where does the person overturn a settled call?* In `/sdlc-factory:decide NNN D<n>`, by naming it (R11, R12). The landing's settled heading says so (R15).
- *What counts as shown?* The settled calls a person's landing yes showed, recorded by that yes (R16), plus any overturned before it. That is the intent's recommendation, recorded so old windows read as unmeasured (R18).
- *Split more than five defaults?* No: every one is shown, so nothing changes.

**Left for you**
- **May the approver settle scope, policy or cost defaults, or only carry them?** I kept settling barred, so those defaults are always confirmed by your landing yes. Allowing settling would drop them from the landing's "to confirm" list too, but an agent's policy call would then stand unless you overturn it.
- **An unfollowed default at the landing excludes the change (R7), so it can only land through decide and a patch round, or by hand.** An `unbuilt` signal would keep it in the batch, but then your yes would confirm it. Say if you'd rather the landing ask about it in its own question.
- **Decide no longer asks carried defaults unless you name them (R10).** That drops the two questions the intent counts, but a person running decide for something else no longer sees them there, only at the landing.

**Design notes**: the prompt named none.

**Nits**
- Took 2026-12-30-47 (S, low): `_landing_hashes()` is in `factory.py`, which this design edits. Its other half is in `train.py`, which R16 edits anyway (R20).
- Left 2026-12-30-46 (S, low): `panel_reading()` isn't edited here, and the nit's premise doesn't hold at its callers. `cfg` there is the worktree's own config (`load_config(where)` in `land_parts()`, and the `cfg` `loop_state()` passes), so reading the floor from `cfg` would let a change's own `[light] reviewers` set its panel's floor, against 569. It needs its own look, not a ride on an autonomy change.
