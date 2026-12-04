DECISION: ESCALATE

**Why:** All seven round-1 reviews (code, test, security, docs, ui, ux, behaviour) are `VERDICT: PASS`. No finding is open and there is no `notes.md`, so nothing is left undone. The one thing holding it back is D1, which is about sequencing this change against 265. I read that as a scope call, and the diff touches the sensitive `plugins/factory/scripts/autopilot.py`, so I can't settle or confirm it.

**Open items:** none.

**Decisions to confirm:**
- ESCALATED: D1: Whether 272 ships independently of 265, in either order, is a scope and sequencing call that only the person can make. The intent left it as an open question, and the diff touches autopilot.py.
  - OPTION: Ship 272 independently, in either order (the default). Autopilot sends `handback` to the same `finish()` as `done`, so a held change still stays at `stage: build`. The downside is that a held change reads `handback` instead of `done` until 265 lands.
  - OPTION: Ship after 265. 265 could then build on `handback` directly, but this fix waits on 265.
  - WHY: The intent's open question, and nothing in this change depends on 265.

**For the person at ship:** Look first at `loop_state()` in `plugins/factory/scripts/run_state.py`, where `handback` now comes before `done`. Then look at build's `SKILL.md` Step 3 and the autopilot.py `finish()` handling of `handback`. I found no published interface touched beyond what the intent names.

- IMPACT: patch — the hand-back is now a step the loop names, so finished changes land at `stage: test` more reliably. Nothing a holder of the previous release must do differently or can newly do.
