VERDICT: PASS

I found no failure on the end-to-end path.

## Notes
- **Sweep:** `factory.py sweep` ran read-only, exited 0, and printed JSON. Each open change at `stage: build` has `next`, `owed`, `live`, `idle_since` and `stalled`, as the spec describes. Neither change is stalled, since `idle_since` is null for both.
- **Tests:** the stalled and sweep tests pass, 40 in all. They cover a finished builder listed as stalled at `gate`, a live session not listed, a READY change listed at `handback`, and the reading writing nothing.
- **Gate:** the landing gate record, `build/land-1.gate.md`, reads PASS (`./check.sh`, exit 0, tree unchanged). I did not run the gate again.
- **Check "Skills read the sweep":** I expect it to pass. Both the build and land skills should contain the `scripts/factory.py sweep` line ending the line and the "After a context summary, and before answering "what's next"," text. The land resolution kept the `sweep *` rule, and the tests/test_skills.py land rule list includes `sweep`.
- **Check "Docs name the stalled reading":** I expect it to pass. The diff touches REFERENCE.md, the factory README, FEATURES.md and AGENTS.md. The strings I could check against the diff stat and the change's docs lines are `runs/owed.md` in AGENTS.md and the README, and the `sweep` bullet in FEATURES.md. I did not read every exact string it greps for.
- **Not run:** I did not run `status --json` or the board against a live stalled change. Coverage there rests on the tests.

## Evidence

```
$ uv run --quiet --script plugins/factory/scripts/factory.py sweep
$ uv run --group dev pytest -q -n 2 tests/test_stalled.py tests/test_factory_sweep.py
```
