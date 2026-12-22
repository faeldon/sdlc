VERDICT: PASS

## Notes

**End to end.** The intent names no single command, so I ran the path it describes: `autopilot --preview`, write the ranking, preview again, then `--begin`. I ran it with 30 unranked seeds in a new scratch repo that had no `.sdlc/reports/`.

- The first preview left only `.sdlc/reports/.gitignore`, asked no question, and `git status --porcelain` was empty. It stayed empty after the ranking was written.
- In the second preview, `shown` put the bounds, budgets and guards on lines 5 to 12. The ranking head was on line 13 and seeds 1 to 20 on lines 14 to 33. Line 34 read `- … 10 more in .sdlc/reports/autopilot-ranking.md`, and the whole text was 35 lines.
- The question asked for the ranking's order and offered `change the ranking`.
- `--begin` took the preview's ranking hash, fixed all 30 seeds and removed the ranking file.

**Line count and wrapping.** The 40-line limit holds by line count. The `seeds:`, budget and guard lines are long and would wrap in a narrow dialog. They still sit above the ranking, so this changes nothing in the verdict.

**Checks.** The change folder has no `checks.md`, so there was nothing to read or predict.

**Suite.** The gate record `build/round-1.gate.md` is green (`./check.sh --round`, exit 0), and I did not run the gate again. My first run of the targeted autopilot tests exited 75 because the machine's slots stayed short. The retry passed with 41 tests.

## Evidence

```
$ sh <tmp>/tmp.glTn4fSWZt/e2e.sh
$ cd <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe && uv run --group dev pytest -q tests/test_autopilot.py -k "preview or ranking or long_ranking"
```
