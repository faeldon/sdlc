VERDICT: PASS

## Notes

**The kept change was made.** A waiting step now reads memory only when it could take a free slot, or has just been given its slots. `slot_pick()` decides the first case in both `machine_slots()` (`plugins/factory/scripts/factory.py:5241`) and the hand gate (`scripts/sdlc.py:3942`). For the person, a second gate behind a held turn now reads `waiting for N gate slots (…in use)` under memory pressure, not `waiting for memory`. Past the wait it names the gate slot, which is the real reason.

**What I read**
- Both round-3 `index` screenshots (1280x800 and 390x844). At phone width "Needs you" comes first and each card still says what to do next.
- The spec, the decisions (D1–D9), my round-2 review, the round-3 builder report and the gate record (PASS, round scope, 606.6s).
- The wait loop and its messages in `factory.py`, and the hand gate's copy in `sdlc.py`.

**What I couldn't see**
- Nothing is waiting in either screenshot, so the board's queue strip isn't shown. The rework doesn't touch `board.html`.
- I judged the terminal messages for slot, memory, place and timeout from the code and ran nothing.

**Smaller findings** (carried over from round 2, still optional)
1. `plugins/factory/scripts/factory.py:5165`: with `gate_jobs = 2`, a third gate can see free slots without being told that both gate turns are taken. This only affects the deprecated key.
2. `plugins/factory/scripts/factory.py:6663`: the past-the-wait report for an agent gives no next step, such as rerunning once `sdlc.py status` shows the queue has drained.

**What it does well**
- The wait message now matches its cause, so someone watching a stalled gate looks at the other gate rather than the machine's memory.
- The hand gate and the factory's gate apply the same rule, so both kinds of user are told the same thing in the same situation.
