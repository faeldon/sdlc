VERDICT: PASS

## Notes

- **`## The build skill runs the person's stop on their word`:** I expect it to pass. I read the check without running it. I matched each of its phrases against `words.md`, `SKILL.md` and `rerun.md` with the check's whitespace squeeze, and every one matched once. `words.md` has no `factory.py stop` inside a code fence.
- **`## The factory README names the stop`:** I expect it to pass. All six *Mechanism* phrases and the *Autopilot* phrase "Autopilot never spends a person" matched once each.
- **Not run:**
  - I did not run the paid end-to-end the spec keeps for the person: a real build stopped mid-session.
  - I did not run the whole suite. `build/land-1.gate.md` records `GATE: PASS` for `./check.sh --remote`, so that record stands for it.

## Evidence

- **Stop tests:** `pytest tests/test_factory_stop.py` ran 19 tests and all passed. They cover the stop's end-to-end path, a real `factory.py agent` under a fake `claude` that is stopped with `ended: true`. `pytest tests/test_skills.py -k stop` ran 31 and all passed.
- **Refusal in an agent's session:** I ran `factory.py stop 629` from this session. It refused and wrote nothing. It printed `stop is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set`. That matches R8.
- **Checks.md phrases:** the `grep -F` matches above are how I read the two checks without running them.
- **Process limits:** I ran nothing in the background, and `SDLC_CPUS` was 1.
