
Questions I answered from the code:
- **What a ready change can wait on.** No factory gate runs between ready and the landing. Build gates end before it (`verdicts`), and landing gates start after it. The only slot wait is the hand gate's `Waited:`, at `stage: test` alone (`sdlc.py cmd_gate()`).
- **Whether the landing's question is already in a change's records.** It is, as an `answer` event with `waited` (`metrics._supervised()`), so nothing new is written before the land WAIT.
- **"Run again before the question, as today".** Today a stale or missing record is run at Step 3, after the yes (`skills/land/SKILL.md`; `_land_readiness()` refuses `land` until it passes). The design keeps exactly that (R12).
- **Why a check run before ready can't use `accept`.** `cmd_accept()` records the landing step `checks`, which would move the landing mark. And `accept_build()` hashes the uncommitted build only at `stage: test`. Hence `precheck` (R7) and R6.
- **`verdicts` must not run a process.** `run_state.py`'s docstring rules it out, so the read-only judgement runs in `precheck`, not in the reading (R8).

Left for you:
- **The bar for running agent-written checks during a supervised build.**
  - *Design default:* the read-only list alone, autopilot's bar. No extra cost, and a check off the list waits for the landing as today.
  - *Alternative:* the list plus the approver's judgement, the train's bar for checks the person's yes didn't cover. Safer, but one more paid session per change, and a new autopilot step.
- **Whether `asked` may include `decide` questions at `stage: test`** as well as the landing's yes.
  - *Design default:* include them. The events don't say which skill asked, and both are the person's answer.
  - *Strict alternative:* the landing's yes alone needs a skill-span reading in `metrics.py`, a transcript-shape change that REVIEW.md asks to pin with a real transcript.
- **Whether autopilot's wait for a batch to form should be its own cause** rather than part of `rest`. Recording it needs a write from autopilot's loop, which this change doesn't add.
- **Whether a failed `precheck` should go back to the builder** rather than land as today. The intent says as today, and this spec keeps that.
