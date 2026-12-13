
Open questions resolved:
- **Does the hand gate (`sdlc.py gate`) take from the same pool?** Yes, from the code. `cmd_gate()` in `scripts/sdlc.py` already takes one of the factory's slots while the factory is enabled (`_hand_slot()`). The spec keeps that and makes it a gate's weight (R14). Without the factory, nothing changes.

Open questions left for the person:
- **The default pool and the gate's weight.** The draft uses pool = usable cores, with a gate at three quarters of it (7 of 10), so a gate runs beside up to three agents and two gates never run at once.
  - "All of the pool" would make a gate run alone: the fastest gates, but every agent stalls during each one.
  - "Half" would let two gates run at once, which this repo's own `.sdlc/factory.toml` records as having filled its swap.
- **Whether an agent holds its slot for its whole session.** The draft holds it for the whole session and counts it towards a check the agent runs (R7). The cost: on a busy machine, agents mostly waiting on the model still hold one slot each, which can leave cores idle. Holding only around commands would need the agent's own promise, since the script can't see its commands.
- **What `gate_jobs` means from now on (new).** The intent calls it an alias. The draft instead keeps its old meaning, the most gates at once, inside the pool. A plain alias of `slots` would hold every agent behind one slot under this repo's `gate_jobs = 1`.
- **The shim's `remove_in` (new).** It needs a version: the next major is the natural one, but releases are the person's to plan.
