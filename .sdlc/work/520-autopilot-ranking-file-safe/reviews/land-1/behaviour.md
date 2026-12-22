VERDICT: PASS

## Notes

**End to end.** The intent names no single command, so I ran the path it describes: `autopilot --preview`, write the ranking, preview again, then `--begin`. I used a new scratch repo with 30 unranked seeds and no `.sdlc/reports/`.

- **First preview:** it asked no question and left only `.sdlc/reports/.gitignore` (`*`). `git status --porcelain` was empty, and stayed empty after the ranking file was written.
- **Second preview:** the bounds, budgets and guards were on lines 4 to 10 of `shown`, ahead of the ranking head on line 12.
- **The cap:** seeds 1 to 20 were on lines 13 to 32, then `- … 10 more in .sdlc/reports/autopilot-ranking.md`. The whole text was 34 lines.
- **Approval:** the question offered `change the ranking`. `--begin` took the preview's hash, fixed all 30 seeds and removed the ranking file.

**First script run.** My first script, `e2e.sh`, left out `--usd` and `--hours`, so `--begin` refused for the missing dollar cap and hours, as it should. `e2e2.sh` is the same script with `--usd 20 --hours 6` added to each call.

**Line width.** The 40-line limit holds by line count. The `seeds:`, budget and guard lines are long and would wrap in a narrow dialog. They sit above the ranking, so this doesn't change the verdict.

**Checks.** The change folder has no `checks.md`, so there was nothing to read.

**Suite.** The gate record `build/land-1.gate.md` is green (`./check.sh`, exit 0), and I did not run the gate again. I ran only the autopilot preview and ranking tests, and all 41 passed.

## Evidence

```
$ sh <tmp>/tmp.1rVDt9GVwj/e2e2.sh
$ uv run --group dev pytest -q tests/test_autopilot.py -k "preview or ranking or long_ranking"
```
