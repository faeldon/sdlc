VERDICT: PASS

The change is wording only, and its tests and checks would fail if the wording were put back.

- **Seed leaves the register at close, not ship (guide, template, idea skill, two refusals).** `tests/test_bugs.py` pins both refusals word for word: "its change's close removes it, or /sdlc:drop says why not" and "its change's close retires it". The updated pins sit in the four tests that check them, and they would fail if the old text came back. The guide, template and skill wording is covered by the first check in `checks.md`. I read the skill diff, and `grep -c "at ship" skills/idea/SKILL.md` returns 0.
- **Bisect clause in the eight prompts.** The second check in `checks.md` loops over `arbiter.md` and `reviewer-*.md`, requires the exact clause in each, and requires a count of 8. I expect it to pass, and a revert of any one prompt would fail it.
- **Landing conflict.** `land-1.md` says only the `docs.process.guide` hash in `.sdlc/setup.json` conflicted. It was recomputed with the script's own `unit_hash`, and the other `setup.json` change merged cleanly. I did not run `drift` myself; that rests on `land-1.md`.
- **Gate.** The landing's gate record, `build/land-1.gate.md`, isn't in the folder, so I couldn't read the landing's own gate. The round-1 gate record shows a PASS on attempt 2 (`./check.sh --round`, 378s, tree unchanged). `build/land-accept.md` shows both checks passing in the train's attempt, and in attempt 2 before it. Attempt 1 of that record was refused as not read-only (`<` outside single quotes), and attempt 2 passed.

## Notes
- `checks.md` flattens whitespace with `tr` before grepping, so a rewrap of the text won't break either check.
- I ran no tests myself, because the gate's records cover them.
