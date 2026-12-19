# Notes

> The builder's notes on the change: what it noticed on the way that this change leaves alone,
> each an unticked line for a later change to weigh.

## Left for later

- [x] After an `agent` that parked, autopilot's `build`/`fix`/`rework` steps still run their → seed: 2026-12-19-33
  `snapshot` (`AUTOPILOT_STEPS`), which writes `build/round-<N>.files` for a round nothing built
  yet. It is harmless, since the next real build snapshots over it, but it is a write a parked
  step needn't make; `autopilot.py` is left unchanged here, as the spec says (R17).
- [x] A gate attempt that isn't busy removes `runs/parked.md` whatever its step (`_gate_step()`), → nit: 2026-12-19-34
  so it would also remove an agent park. They can't both be live, since an agent park stands only
  in front of a step that starts a session, but the gate could check `PARKED: gate` first.
- [x] Reviewers start together: one that reads no outside pressure removes the agent park a → seed: 2026-12-19-35
  sibling just wrote (`drop_agent_park()`). The next `verdicts` names `review` with that role
  missing, and its `agent` reads memory again, so nothing is lost, but the park's `ATTEMPTS`
  restarts at 1.

## Round 1

- [x] The ux reviewer's C2 asked to drop the culprit once the reading is stale. R15 says the → dropped: the person decides it in D3 and D4, and the spec's R14 and R15 settle the current behaviour.
  board shows it "fresh or stale (a stale strip already says its age)", and R14 prints it while
  the last reading says pressure, with no age bound. So the board now mutes a stale culprit as
  it mutes `cpu stale · mem stale`, and `status` dates its Machine heading whenever it prints the
  culprit, rather than leave the line out. Dropping it past `MACHINE_STALE_SECONDS` would need
  R14 and R15 changed (raised as a decision in round 1's report).
