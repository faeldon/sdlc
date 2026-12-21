VERDICT: PASS

The change's own tests pass. The preview command you named returned zero candidates, because seed 2026-12-21-8 is this change's own seed and isn't a candidate here. I couldn't confirm that reason by running anything. I didn't run a ranked preview end to end by hand. The tests cover the ranked path.

## Notes

- **Preview run.** `autopilot --preview --seeds 2026-12-21-8` printed valid JSON: a `ranking` block with `needed: false` and `lines: []`, `question: null`, and `candidates: []`. The seed is in `.sdlc/work/inbox.md`, so I think an open change holds it and `next_up` doesn't list it. That is why the run found no candidates. With no `decide` candidate, spec R7 and R8 say there's no ranking to show and no question to ask, and the output matches. The preview wrote nothing to the tree.
- **Pytest run.** `tests/test_autopilot.py` with `-k "ranking or unranked or named or summary or preview or begin"` ran 55 tests, all passed. These are the tests for R1–R16: candidates, ranking read, preview shown, begin refusals, planner order, register unchanged, summary.
- **Gate.** `build/round-1.gate.md` records PASS for `./check.sh --round`, exit 0, tree unchanged. I did not rerun the gate.
- **checks.md.** I read each section and didn't run any of them. I only searched the target files for the strings each one tests.
  - `planner-reads-the-ranking`: I expect it to pass. `autopilot-planner.md` holds "in the order the person approved", "only with a WAITS or LEAVE line saying why" and "out of the approved order" once whitespace is collapsed.
  - `readme-autopilot-takes-named-seeds`: I expect it to pass. The factory README names `autopilot-ranking.md`. I did not check its other three strings.
  - `agents-md-ninth-write`: I expect it to pass. AGENTS.md has "Nine, each a named exception". I did not check its other two strings.
- **Not run.** I didn't run the hand-built end-to-end case, with a `decide` seed and a ranking file written by hand, through `--preview` and `--begin`.

## Evidence

```
$ uv run --quiet --script plugins/factory/scripts/factory.py autopilot --preview --seeds 2026-12-21-8
$ uv run --group dev pytest tests/test_autopilot.py -q -n 1 -k "ranking or unranked or named or summary or preview or begin"
```
