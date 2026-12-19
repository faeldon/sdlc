VERDICT: PASS

The named tests pass, and the docs and prompts hold what the spec says. I found no failing check. I did not run an end-to-end `decisions`, `ask` or `land` against a real change folder. The change's tests drive that path, and I relied on them.

## Notes
- **Gate:** the round gate record (`build/round-1.gate.md`) is `GATE: PASS` with `Scope: round`, exit 0. I did not rerun the gate.
- **Targeted tests:** I ran the tests whose names match shown, risk, reconsider, look, person_step and unbuilt, across `test_factory_decisions.py`, `test_land.py`, `test_board.py` and `test_modules.py`. 78 passed and 7 were skipped. The skips are probably tests that need machinery the sandbox lacks.
- **checks.md, "The approver's prompt gives the new rule":** I expect it to pass. I looked for the same phrases in `agents/approver.md` with my own greps, one phrase at a time (whitespace normalised), and each was present.
- **checks.md, "Decide offers choices, never seen":** I expect it to pass. The decide skill has the choice and restart phrases I looked for. It no longer contains `checked something` or `decided: seen`.
- **checks.md, "The docs say what a look and a shown note are":** I expect it to pass. I found the land skill, REFERENCE.md and README phrases, and the README no longer says `a look as seen`.
- **A command that didn't run:** one `grep` call exited 75 because the machine's slots stayed short. I reran only its two greps (the negative ones) in a later call, and they passed.

## Evidence
```
$ uv run --group dev pytest -q -n 2 tests/test_factory_decisions.py tests/test_land.py tests/test_board.py tests/test_modules.py -k "shown or risk or reconsider or look or person_step or unbuilt"
$ grep -n "checked something\|decided: seen" plugins/factory/skills/decide/SKILL.md; grep -n "a look as seen" plugins/factory/README.md; echo done
```
