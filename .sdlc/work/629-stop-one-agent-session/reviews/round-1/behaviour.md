VERDICT: PASS

## Notes

- **`## The build skill runs the person's stop on their word`:** I expect it to pass. I read the check without running it and matched each of its phrases against the files with the same whitespace squeeze.
  - `words.md` holds all five required phrases.
  - `words.md` has no `factory.py stop` inside a code fence.
  - `SKILL.md` has the `reask`, `stopped` or `fable` pointer to `rerun.md`.
  - `rerun.md`'s Step 3 has the "gave `stopped`" sentence and ends the block with `factory.py rerun <NNN>`.
  - The one exception is the awk fence test, which printed 0 where the check wants no `bad` flag. That is the passing result.
- **`## The factory README names the stop`:** I expect it to pass. All six phrases are in *Mechanism*, and "Autopilot never spends a person" is in *Autopilot*.
- I did not run the paid end-to-end the spec's Verification keeps for the person: a real build stopped mid-session. I also did not run the whole suite. The gate record `build/round-1.gate.md` already covers it (`GATE: PASS`, `Scope: round`).

## Evidence

- **Stop tests:** `pytest tests/test_factory_stop.py` ran 17 tests and all passed. They cover R1–R12 and R14, including a real `factory.py agent` under a fake `claude` that is stopped with `ended: true`. `pytest tests/test_skills.py -k stop` ran 31 and all passed (R13). `pytest -m portable -k stop` ran 160 with 5 skipped and no failures (R11).
- **Command refusal:** I ran `factory.py stop 629` from this agent session. It refused and wrote nothing. It printed `stop is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set`. That matches R8's refusal in an agent's session.
- **Process limits:** I ran nothing in the background, and `SDLC_CPUS` was 1.
