
Resolved:
- **Refuse `--task decided` once a decision is in, or void it?** Refuse. Voiding a READY would
  give `decision-<n>.md` a second meaning that `restart_state()` and core's copies don't have, and
  it would let autopilot approve a run twice unseen. The answer is kept in `decisions.md`, and
  the existing roads (`restart` for an ESCALATE, `/sdlc:ship` for a READY, which is what `ask
  --answered` already names) handle it. A `verdicts` stop on any builder report after
  `decision.md` backs the refusal up (R5).
- **Does `direct` have the same gap?** No. `TASK_STEP["direct"]` requires `verdicts` to name
  `direct`, and `loop_state()` names it only in branches after `elif decision:`
  (`plugins/factory/scripts/run_state.py`). R7 pins it with a test.
- **Does autopilot need code?** No. `finish()` answers post-decision defaults with
  `carry_on=False` (`autopilot.py`, `answer_calls`), and a refused step or a stop is already a
  hold. R8 pins that the refusal applies under autopilot.

Left for the person:
- Should a READY whose carried default the person answers differently ever go back to the factory
  (a "READY restart"), rather than to `/sdlc:ship` by hand? This spec keeps today's rule, since
  `restart` takes only an ESCALATE. Changing that would be its own seed.
- Nits: none were offered for this change's paths, and none are taken in.
