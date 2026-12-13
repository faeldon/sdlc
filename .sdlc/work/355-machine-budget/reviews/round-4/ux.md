VERDICT: PASS

## Notes

**What the rework changed.** The `gate-jobs` shim now goes in 1.16.0 instead of 2.0.0 (`.sdlc/deprecations.toml:15`), which follows your D4 answer, "a later minor". The test now pins that. No change was kept from last round, and no screen or wait message was reworked. I found nothing in the rework that stops a person doing what the spec says.

**What I read**
- Both round-4 `index` screenshots (1280x800 and 390x844). At phone width "Needs you" comes first, and each card shown says what to do next.
- The intent, spec, decisions (D1–D9), my round-3 review, the round-4 builder report and the gate record (PASS, round scope, 586.8s).
- The `gate_jobs` warning in `factory.py`, its line in the factory README, and the shim entry.

**What I couldn't see**
- Nothing is waiting in either screenshot, so the board's queue strip isn't shown. The rework doesn't touch `board.html`.
- I didn't reread the terminal wait messages this round, since their code wasn't reworked. I ran nothing.

**Smaller findings** (all optional)
1. `plugins/factory/scripts/factory.py:971`: the `gate_jobs` warning doesn't say the key goes away, or in which release. With removal now as soon as 1.16.0, a host would be helped by "remove it; it stops being read in 1.16.0". The same applies to `plugins/factory/README.md:762`.
2. `plugins/factory/scripts/factory.py:5166` (carried over): with `gate_jobs = 2`, a third gate can see free slots without being told that both gate turns are taken. This only affects the deprecated key.
3. `plugins/factory/scripts/factory.py:6663` (carried over): an agent's past-the-wait report gives no next step, such as rerunning once `sdlc.py status` shows the queue has drained.

**What it does well**
- The `gate_jobs` warning names the replacement, `[machine] slots`, and says the old key still limits how many gates run at once. A host that hasn't migrated can tell that nothing has stopped working.
