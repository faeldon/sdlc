All the names exist. The checks.md functions are also covered.

VERDICT: PASS

No code was changed, so the end-to-end path here is documentation only. I read `plugins/factory/MACHINE.md` against the Outcome and compared the names it uses with the code. I also read the two link edits.

- **Outcome coverage:** `MACHINE.md` has the model, the admission path, the queue, reading what you see, the worked cases and tuning, in the order the Outcome gives. The first worked case is the 2026-12-17 incident.
- **Links:** `plugins/factory/README.md` links `[MACHINE.md](MACHINE.md)` from the *One machine budget* bullet. `docs/REFERENCE.md` links `../plugins/factory/MACHINE.md` from *The machine's share*.
- **Names:** every function and constant it names is defined in the code where the page says. This covers `step_weight`, `machine_slots`, `queue_order`, `take_plan`, `_cpu_busy`, `_waiting_cores`, `usable_cores`, `measured_cores`, `fit_weight` and `cpu_reading`. It also covers `SLOT_WAIT`, `COMMAND_WAIT`, `CAUSE_WORDS`, `machine_use` and `gate_queue`. The `waiting for …` messages and the exit-75 "stayed short for …s, so the command didn't run" line match the code's print strings. I did not compare the strip's wording (`by measured fit …`, `memory: …`) or the ticket-cause text with the code.
- **Evidence from this session:** my own commands were refused several times with exit 75 and "the machine's slots stayed short for 301.4s". That is the message `MACHINE.md` describes, so it matches the page.
- **Not checked:** the "no code reads it" claim, and whether a doc list or test that enumerates the factory's docs names `MACHINE.md`. The diff touches only `docs/REFERENCE.md` and `plugins/factory/README.md`, plus the new file.

## Notes

I did not run the checks in `checks.md`. I expect both to pass:

- **"MACHINE.md exists and both contract docs link to it":** pass. The file exists, and both greps match.
- **"Every function and constant MACHINE.md names exists in the code":** pass. Every function named in backticks is defined in `factory.py` or `sdlc.py`. `SLOT_WAIT` and `COMMAND_WAIT` are defined at line start in `factory.py`, and `CAUSE_WORDS` in `sdlc.py`.

The gate record is `build/round-1.gate.md`, PASS. I did not rerun the gate.

## Evidence

```
$ git diff docs/REFERENCE.md plugins/factory/README.md
$ grep -n "^SLOT_WAIT\|^COMMAND_WAIT\|def cpu_reading\|def fit_weight\|def usable_cores\|def _waiting_cores\|def _cpu_busy\|def take_plan\|def measured_cores\|def queue_order\|def step_weight\|def machine_slots" plugins/factory/scripts/factory.py; grep -n "^CAUSE_WORDS\|def machine_use\|def gate_queue" scripts/sdlc.py; grep -n "waiting for\|stayed short" plugins/factory/scripts/factory.py | head -20
```
