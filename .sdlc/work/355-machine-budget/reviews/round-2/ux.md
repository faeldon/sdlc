VERDICT: PASS

## Notes

**The kept change from round 1 was made.** A waiting agent now prints the agents' own room first: `waiting for an agent slot (4 of the 4 slots agents may hold in use; 4 of 10 in the pool)` (`_use_text()`, `plugins/factory/scripts/factory.py:5162`). On a pool of 10 the agents' room is slots 6–9, so the count matches what the person is told. The README quotes the same line, and gate lines are unchanged.

**What I read**
- Both round-2 `index` screenshots (1280x800 and 390x844). The task can still be done at phone width, with "Needs you" first.
- The intent, spec, decisions (D1–D9), my round-1 review, the round-2 builder report and the gate record (PASS, round scope, 625.8s).
- The slot planning and wait messages in `factory.py`, including the agent's past-the-wait report.
- The README's *One machine budget* and *The gate queue* bullets.

**What I couldn't see**
- Nothing is waiting in either screenshot, so I didn't see the board's queue strip. The rework's file list doesn't include `board.html`.
- I judged the terminal wait, place and timeout messages from the code and ran nothing.

**Smaller findings**
1. `plugins/factory/scripts/factory.py:5165`: a host that still sets `gate_jobs = 2` on 10 slots can see a third gate print `waiting for 3 gate slots (6 of 10 in use)` with 4 slots free. Both gate turns are taken, and the line doesn't say so. Adding "both gate turns are taken" would explain it. It only affects the deprecated key.
2. `plugins/factory/scripts/factory.py:6663`: the past-the-wait report still gives no next step. "Rerun the step once the queue has drained (`sdlc.py status`)" would help.
3. Round 1's other small points on wording were notes only, not kept changes: the bare number in `status`'s `agent (1)`, the `gate_jobs` warning that doesn't say what to do, and the internal name in `7 accept slots`. They are still optional.

**What it does well**
- The agent's waiting line answers the question a person would ask ("why, with slots free?") before they ask it.
- The README now describes the queue as holding every kind of step. It says plainly which steps record nothing past the wait, which one parks the change and which one stops the train.
- `urgent` is now described as moving a change's agent sessions as well as its gates, so the person knows what the command will do.
