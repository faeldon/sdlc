DECISION: READY

**Why:** All seven round-2 reviews pass and the round-2 gate record is green (`./check.sh`, exit 0). The test review maps each Outcome bullet, and your D1 answer (`add it here`), to a test, and the landing case is built as you decided. `notes.md` has no unticked item.

**Open items**
- No `CHANGE` is unresolved.
- Minor, from the UX reviewer: the `mend` sentence in `WAYS_WHY` takes a second read. "or held no answer line the script reads" would be clearer.
- Minor, from the security reviewer (F1 in `findings.md`): `unanswered()` would raise on a reply that isn't valid UTF-8, as `_disagrees()` already does.

**Decisions to confirm**
- None open. D1 is your own answer, and the build follows it.

**For the person at ship**
- Look first at `land_verdict()` in `plugins/factory/scripts/landing.py`, a sensitive path you brought into scope with D1. A landing reply with no `VERDICT:` line now goes to mend, then reask, then a stop naming `/sdlc:ship`.
- Then look at `unanswered()`, `verdict_unread()` and `verdict_told()` in `plugins/factory/scripts/factory.py`, and where `loop_state()` in `run_state.py` uses them.
- Some existing tests that expected `rerun` or `stop` for these replies now expect `mend`, as `plan.md` explains.

- IMPACT: patch — a factory run or landing now asks again for a reply with no verdict or decision line instead of leaving you to remove it by hand, and nobody has to do anything differently.
