DECISION: READY

**Why**
All four reviewers passed round 2, and both code findings and all five test findings kept from round 1 are fixed and tested. The behaviour check found that the causes add up exactly to `waste.parts.rework` on this repo's history, and I found no departure from the spec that `plan.md` doesn't explain. The two open defaults change how a new figure is counted, and you can weigh both at the landing.

**Open items**
No CHANGE is unresolved. The remaining items are nits:
- The report line reads "1 rounds, 1 runs" (code).
- No test has one change with two different `unattributed` reasons, so their priority order is untested (test).
- In `docs/REFERENCE.md`, the `changes` sentence about `--metrics` reads ambiguously next to `causes`' own `changes` key (docs).

**Decisions to confirm**
- CONFIRM: D1: the build sets `rework_causes.n` to every weighed change with a rework run, including ones with some `unattributed` share, so `n` can be higher than coverage's measured count (`waste.n` equals its own measured count). This matches the changes whose dollars the block sums, but R7 doesn't say which count `n` is. On the history the behaviour check read, both counts were 3, and your yes at the landing is enough.
- CONFIRM: D2: the build counts every `decided` or `direct` run tagged `round: R` as sending round R back, even one made before round R was reviewed. That follows R3 and the spec's Design, but the Design assumed such a run always writes round R+1, and the code reviewer showed it doesn't. An answer given mid-build can therefore take a share of the next round's review and arbitration, which can inflate `answer` or `direction`. Records are unchanged, so the rule can be tightened later and past figures recomputed.

**For the person at ship**
- Look first at `rework_causes()` in `scripts/factory_records.py` (the sender map and D2), then `_rework_causes()` in `scripts/retro.py` (`n` and D1).
- `cost.waste` in `retro`'s JSON gains the `rework_causes` key, and the report gains a `Rework by cause:` line and a coverage line. You approved this in the spec (R7, R9 and *Contracts touched*). `costs.jsonl`, the trailers and `factory.py` are unchanged.
- Both gate records are round scope (`./round-check.sh`), and no reviewer ran the full suite.
- The spec leaves one check to you: run `retro` and `retro --report` in the main checkout and see that `unattributed` is a minority.

- IMPACT: minor — `retro` now shows rework spend split by what sent the build back; nothing existing changes value or needs action.

`notes.md` doesn't exist for this change, so there are no undone items to dispose of.
