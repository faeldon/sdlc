DECISION: ESCALATE

**Why:** The build meets R1–R19. Round 2 is all `VERDICT: PASS`, the gate is green, and the round-1 kept changes were made. One unticked ledger line, D4, is not an open default. The behaviour reviewer filed it as a finding, and the person decides what a stale culprit shows. I won't let it land unseen.

**Open items**
- None. Round 2 raised no CHANGE. Its nits are below, and the ones the notes don't carry are listed under SHOWN.

**Decisions to confirm**
- SETTLED: D1: R8 calls an agent park stale only in front of a step that starts no session, and a `mend` stop starts one, so leaving the park in place at a stop is what the spec says.
- SETTLED: D2: R12 gives the outside mark only when every refused call carries the outside line, and a bare 75 with no room line is never unrun; the round 2 `tests/test_unrun.py` cases pin this.
- SETTLED: D3: R14 and R15 say the culprit shows "fresh or stale", and the board mutes it and `status` dates it; the ux, ui, test and code reviewers all accepted this in round 2.
- ESCALATED: D4: the ledger line is unticked and isn't marked as a default. It says the culprit stays visible once the reading is stale, where the ux reviewer asked for it to be hidden. The spec's R15 permits the current behaviour, but the choice of what the person sees is theirs.

**Other reasons I escalate**
- ESCALATED: look: scripts/board.html `machineLine` and scripts/sdlc.py `culprit_line()` — whether a stale reading should still name a process or hide it. R14 and R15 as written allow showing it, and hiding it needs a spec change.
  - RISK: low: a process name is shown muted beside its age rather than hidden.

**SHOWN**
- SHOWN: `board.html`'s `.flag` class is renamed to `.reg-problem` and `.deploy-failed` — this is spec R19 (nit 2026-12-19-23), so the code reviewer's NIT to revert it is answered by the spec.
- SHOWN: `_read_memory()` runs `ps` on every pressure reading, including each gate wait poll — it costs one extra `ps` per poll, which no one needs to act on.
- SHOWN: `drop_agent_park()` runs before `_claude()`, so a session that fails to start loses its park — the next `agent` call re-reads memory and re-parks it.
- SHOWN: three `grep -qF` lines in `checks.md` break if the `factory.py` comments are rewrapped — the check could fail with no real fault.
- SHOWN: `docs/REFERENCE.md:419` doesn't point to the new README section — a docs gap that does no harm.

**PERSON**
- PERSON: Run the spec's real-machine check, with no paid run. Hold memory from a separate `python` until `sysctl kern.memorystatus_vm_pressure_level` reads 2 or more, then run a build to a review step. The Machine section and the board should name the process and the factory's own share, and the change should park on `memory held outside the factory`.

**For the person at ship**
- Look first at `plugins/factory/scripts/factory.py`: `cmd_agent()`'s memory read, `_read_memory()` and `outside_pressure()`. Then look at `parking.py`'s `_agent_busy()` and `_park_state()`, and `scripts/board.html`'s `machineLine`.
- The change touches no published interface the person hasn't approved. The spec's *Contracts touched* names the pinned copies in `factory_records.py`.

- IMPACT: patch — a factory run now parks under memory held outside the factory and names the cause, and nothing anyone holding the previous release must do changes.

- UNDONE: After an `agent` that parked, autopilot's `build`/`fix`/`rework` steps still run their `snapshot` (`AUTOPILOT_STEPS`), which writes `build/round-<N>.files` for a round nothing built yet. It is harmless, since the next real build snapshots over it, but it is a write a parked step needn't make; `autopilot.py` is left unchanged here, as the spec says (R17). → seed: Skip autopilot's snapshot after a parked agent step
- UNDONE: A gate attempt that isn't busy removes `runs/parked.md` whatever its step (`_gate_step()`), so it would also remove an agent park. They can't both be live, since an agent park stands only in front of a step that starts a session, but the gate could check `PARKED: gate` first. → nit: plugins/factory/scripts/factory.py: Check for a gate park before `_gate_step()` removes `runs/parked.md` {robustness S low}
- UNDONE: Reviewers start together: one that reads no outside pressure removes the agent park a sibling just wrote (`drop_agent_park()`). The next `verdicts` names `review` with that role missing, and its `agent` reads memory again, so nothing is lost, but the park's `ATTEMPTS` restarts at 1. → seed: Keep an agent park's ATTEMPTS when reviewers start together
- UNDONE: The ux reviewer's C2 asked to drop the culprit once the reading is stale. R15 says the board shows it "fresh or stale (a stale strip already says its age)", and R14 prints it while the last reading says pressure, with no age bound. So the board now mutes a stale culprit as it mutes `cpu stale · mem stale`, and `status` dates its Machine heading whenever it prints the culprit, rather than leave the line out. Dropping it past `MACHINE_STALE_SECONDS` would need R14 and R15 changed (raised as a decision in round 1's report). → dropped: the person decides it in D3 and D4, and the spec's R14 and R15 settle the current behaviour.
