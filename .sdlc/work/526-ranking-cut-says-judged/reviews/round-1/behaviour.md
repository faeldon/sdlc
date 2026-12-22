VERDICT: PASS

I ran the real `factory.py autopilot --preview` from the worktree against a scratch repo with 30 register seeds and a ranking file. It printed what the intent's Outcome asks for:

| Ranking | Last line of `shown` |
|---|---|
| 30 seeds, 4 judged past the cut and 3 judged above it | `- … 10 more (4 judged in scope by the supervisor) in .sdlc/reports/autopilot-ranking.md` |
| 30 seeds, the 20 shown judged and the 10 cut ones named | `- … 10 more in .sdlc/reports/autopilot-ranking.md` |
| 20 seeds | no "… more" line |

In all three runs the ranking had no problems and the preview asked its question. The two tests the change rests on also pass.

## Notes

- **Checks:** the change folder has no `checks.md`, so there is no check to predict. It is Tier 1, with no `spec.md` or `plan.md`, so I took the path from the intent's Approach.
- **Gate:** the gate record for round 1 says PASS for `./check.sh --round` (scope: round). I did not rerun it, and the whole suite is the landing gate's.
- **Not run:** I did not run `--begin`. The diff changes only `ranking_block()`'s last line, not the hash or `lines`, and the gate covers the existing test that passes the preview's hash to `--begin`.
- **Docs:** the factory README and the autopilot skill now describe the judged count, matching what the preview printed.
- **First command:** my first shell call exited 75 because the machine's slots stayed short. The retry ran.
- **Scratch script:** `run.sh` sits in my scratch directory. It builds the repo, writes each of the three rankings, runs the preview and prints the problems, the question and the last lines of `shown`.

## Evidence

```
$ bash /tmp/behav526.txfNqk/run.sh /tmp/behav526.txfNqk "$PWD"
$ uv run --group dev pytest -q tests/test_autopilot.py::test_a_cut_ranking_says_how_many_it_hides_were_judged tests/test_autopilot.py::test_a_long_ranking_never_hides_the_bounds
```
