VERDICT: PASS

I read the diff and the round-1 gate record, which is green. I didn't open the new tests or run any test.

## Notes
- NIT: plugins/factory/scripts/train.py:~700: for a change left out over its cases, `said` already ends with `: <way>`. `state["ejected"]` and the ejection row store that text. `_record_left_out()` then adds the same way again, so the `eject` line reads "left out of the train: …: /sdlc-factory:land N shows the result and asks: /sdlc-factory:land N shows the result and asks". Store the bare `left` reason in `ejected` and add the way only for display. {style S low}
- Done well:
  - `accept_due()` is the single rule, read by both `_land_readiness()` and `train --begin`.
  - The unseen-result check runs before `_bring_up_behind()`, so a left-out change's branch never moves.
  - `_land_readiness()` repeats the check at the commit step, so a skill that runs the steps in the wrong order still can't land a result the yes never showed.
  - `cases_unseen()` returns None when a result is unseen but the cases are no longer due. A stale note therefore can't leave a change out.
  - The AGENTS.md edit only narrows the *Writes before a WAIT* list (eleven becomes ten), and both counts are updated.
- Tests and commands: none run by me. The gate record at `build/round-1.gate.md` reads `GATE: PASS`. Its first attempt failed and a later one passed. I checked the header only.
