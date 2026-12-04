No security findings; finishing the review now.

VERDICT: PASS

## Notes

**Trust boundaries the diff touches.** The diff touches two, and it opens no new way in:
- **The change's own `stage:` frontmatter**, which `loop_state()` now reads to choose between `handback` and `done`. The function already read it on line 174, and it is a value in the change's own folder, so this adds no new input.
- **Autopilot's `build_step()`**, which now sends `handback` to the same `finish()` that `done` already reached.

**STRIDE, by threat:**
- **Tampering / elevation of privilege:** The one thing that could matter is whether `handback` gives autopilot a way to move a change to `stage: test` without its holds being checked. It doesn't. `finish()` still runs `hold_causes()` first: guarded paths, `own_paths()`, `CONTRACT`/`RELAX` lines, a reconsider or gate ESCALATE, unbuilt defaults, refused checks. Only after that does it answer open defaults and run `stage <NNN> test`. A held change stays at `stage: build`, as before.
- **Repudiation:** `verdicts` still never writes `stage:`. `factory.py stage` is still its only writer, and that keeps the record honest.
- **Denial of service:** `apply_change()` already exempted `done` from the "verdicts named X twice with nothing changed" hold, and now exempts `handback` too. A held change reads `handback` again on every pass, the same way it used to read `done`. The run's own budgets still bound that loop, so this adds no new unbounded loop.
- **Spoofing / information disclosure:** Not relevant. Nothing here authenticates, and no secret or personal data is logged or returned.

**Destructive operations:** None added. The build skill's `handback` step runs `factory.py stage <NNN> test`, the same command the old Step 3 ran. The step is now one the loop names, and a refusal is reported as a stop. That is safer than before, when the supervisor had to remember the step.

**Other readers of `next`:** `board.py` treats `handback` as past every position on the track. `landing.py`'s `nxt == "done"` reads the *train's* own `next`, not `verdicts`, so this change doesn't affect it.

**What I checked:** I read `intent.md`, `decisions.md`, the full diff, `round-1.gate.md` (`GATE: PASS`, exit 0), `run_state.py` around the new branch, and `autopilot.py`'s `finish()` and `hold_causes()`. I also searched `sdlc.py`, `factory_records.py` and the factory scripts for other readers of `"done"`. I ran nothing beyond those reads.

**Done well:** Autopilot's `handback` goes through the existing `finish()` and adds no second path to `stage: test`, so every hold still applies.
