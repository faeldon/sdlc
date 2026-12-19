DECISION: ESCALATE

**Why:** Round 3 is all `VERDICT: PASS`, with no Critical or High findings open. It builds the person's R1 as R27: autopilot's `land_batch()` holds any change with an `unbuilt` signal, and a test proves it. It also builds R28 for D9. The decision escalates only because D2 is a default about scope, which I may not settle or confirm, and this diff touches sensitive paths.

**Open items**
- None. The round-3 CHANGE lines are empty. The remaining nits are docs wording and `checks.md` grep fragility, all minor.

**Decisions to confirm**
- `- SETTLED: D1: R2's own purpose is that a run from before the `BUILT` rule reads its loop answers as built, and `agent --task decided` is how most of those answers reach the builder. The round-3 code reviewer judged the widening reasonable, and R28 and `built_after_raise()` cover the same ground.`
- `- ESCALATED: D2: Making `fresh` return `held` for a change `start` offers a patch round, instead of rebasing it, is a scope call about how the build flow treats a branch. Only the person can decide it.`
  - OPTION: hold, leaving the branch where it is — the build skill's `start` → `fresh` → question flow works; the landing rebases and gates the change anyway
  - OPTION: rebase it onto the base first — the patch is built on current code, but it moves a branch whose rounds were reviewed on the old base, with the build's work uncommitted
  - WHY: without it, `fresh` refuses a READY at stage test and the skill stops before every patch round
- D7 is an unticked finding, not a blocking decision. R1 answers it, and R27 is built and tested, so it can be ticked. D5, D6, D8 and D9 are decided.

**Every other reason you escalate for:** none.

**For the person at ship**
- Look first at `plugins/factory/scripts/autopilot.py: land_batch()` and the R27 hold, then `test_autopilot_holds_a_change_with_an_unbuilt_signal`. After that, look at `factory.py: unbuilt_answers()` and `built_after_raise()` with core's copy in `factory_records.py`. `fresh` is where D2 applies.
- No published interface needs the person's approval. R27 and R28 were added by the person's own answers D8 and D9.

- IMPACT: minor — a change answered or kept at the landing now gets a patch round, and autopilot holds a change with an `unbuilt` signal instead of landing it.

**Each undone item's disposition:** `notes.md` doesn't exist, so there are no unticked items.
