VERDICT: PASS

No failures. The spec names no command a person would run. I ran the closest path, the change's own train, land and skill tests, and they pass.

## Notes
- **Gate:** `build/round-1.gate.md` shows attempt 1 FAIL and attempt 2 PASS, so the file's top line is `GATE: PASS`. I did not rerun the gate.
- **`checks.md`, *Writes before a WAIT* (R10):** I expect it to pass. I ran each of its `grep` conditions by hand. AGENTS.md has "Writes before a WAIT. Ten, each" and "outside the ten above", and no longer lists the factory's `cases` line. `factory.py` has "It runs after `land`'s yes" and no longer has the old named-exception wording.
- **`checks.md`, *Landing docs* (R11):** I expect it to pass. All four README phrases and the CONTRIBUTING phrase are present.
- **Decisions:** D1 and D2 are builder defaults. Neither is blocking, and I raise nothing new.

## Evidence
I ran the new and affected tests directly:
- `pytest tests/test_train.py tests/test_land.py -k "unseen or begin or cases or accept"` passed 60 tests. They cover `--begin` leaving out unseen case failures, the `accept` list, and the question's wording.
- `pytest tests/test_skills.py -k land` passed 29 tests. They cover the land skill's order: cases, then `train --begin`, then `accept`.
- I ran the nine phrase checks behind the two `checks.md` sections with `grep -cF`. Every check that needs a phrase present counted 1, and both removed phrases counted 0.

I did not run the whole suite, `checks.md`, or any paid cases run.
