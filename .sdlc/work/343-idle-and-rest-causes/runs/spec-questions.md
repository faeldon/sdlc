
I drafted the spec. It splits idle into five causes. It names one new cause in the ready wait (the hand gate's own run time, `wait_gate`), but most of what the ready wait leaves unexplained can't be named from the records that exist. The factory itself isn't changed: everything comes from records it already writes. No nits are taken in; neither the intent nor you named one.

**What I settled from the code:**
- **Which causes the records can time for idle:**
  - **The person's or autopilot's answers:** the gap before a `decided`, `direct` or `reask` agent run (from `runs/costs.jsonl`). This catches the time before the person even opened the decision, not just the dialog.
  - **Dialogs naming the change:** the same answer events the ready split already uses.
  - **The round gate's run time and its slot wait:** from `build/round-<N>.gate.md`. They have no clock times, so they are capped like ready's `slot`.
  - **A park:** can't be timed, because `runs/parked.md` is deleted by the next attempt that isn't busy, so it stays in `rest`.
  - **A hold:** falls before the first agent run, so it is `queued` time, not idle.
- **"Outside working hours" as a cause:** no, it stays in the remainder. Your constraint already rules out guessing from the clock.
- **Where the new fields go:** on `Sdlc-Lead`, right after `idle=`, the way the `wait_*` fields sit after `ready_wait=`. `parse_trailers()` already reads them and the existing parts don't change.

**Your call:**
- **Most of the ready wait still has no name.** It is probably the time between a change becoming ready and someone starting its landing, and no record says why. Naming it would mean having the factory write a new record, which is a factory change I left out. Without it, `wait_gate` will likely take only a small bite out of the 95%.
- **Autopilot's answers.** `idle_decide` also counts waits on autopilot's answers, so the report calls it "a decision", not "the person". Separating out the person's own waits would mean reading who answered each `decisions.md` line.
- **Restarts.** The wait before a build restarted from an ESCALATE isn't counted as `decide`; it stays in `rest`. Counting it would mean matching the restart record's round numbering.
- **Older commits in the retro.** I kept them readable by giving each ready cause its own change count, so `gate`'s share is taken over fewer changes until older commits age out of the window. The other option is to require all six fields, which would drop every earlier commit from the ready split.
