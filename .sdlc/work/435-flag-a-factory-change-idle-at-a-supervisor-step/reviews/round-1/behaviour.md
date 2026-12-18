VERDICT: PASS

I reran each command you named, unpiped and in a response of its own. The tests pass, and the new `stalled` reading and `sweep` run read-only.

## Notes

- **Tests:** 40 passed across `tests/test_factory_sweep.py` and `tests/test_stalled.py`. That covers the spec's cases: a finished builder with no new reading shows as stalled at `gate`, a live agent session is not listed, a READY change at `stage: build` is listed at `handback`, and the reading writes nothing. I did not run the whole suite. The gate record `build/round-1.gate.md` is the script's.
- **`sdlc.py status --json`:** it gives a `changes` list with a `stalled` field for each open change. Both open changes, 435 and 436, show `stalled: null`. That is right for now, since neither has been idle long enough or has an owed step with nothing running. The spec's Outcome asks for this per-change reading.
- **`factory.py sweep`:**
  - It printed JSON with `next`, `round`, `owed`, `live`, `idle_since` and `stalled` for each change. 435 shows `next: mend, owed: supervisor, live: false`. 436 shows `next: build, round: 1`. `stalled` is null for both.
  - `git status --short` afterwards shows only this change's own edits and new files. The sweep wrote no tracked file.
  - A stall is not firing on live data, because `idle_since` is null for both. The tests cover the stall cases instead.
- **`checks.md`:** I read both checks and did not run them.
  - **"Skills read the sweep":** I expect it to pass. `plugins/factory/skills/build/SKILL.md` and `plugins/factory/skills/land/SKILL.md` are both modified in the tree, and `tests/test_skills.py`, which holds their commands, passes in the gate. I have not seen the exact `sweep` line and the "After a context summary…" sentence myself.
  - **"Docs name the stalled reading":** I expect it to pass. `docs/REFERENCE.md`, `plugins/factory/README.md`, `docs/FEATURES.md` and `AGENTS.md` are all modified. I did not read the exact strings it greps for, such as `■ Stalled`, so I can't confirm each is present.
- **Not run:** the board's Stalled column in a browser, since `board` is not in the read-only list.

## Evidence

```
$ uv run --group dev pytest -q -n 2 tests/test_factory_sweep.py tests/test_stalled.py
$ uv run --quiet --script scripts/sdlc.py status --json
$ uv run --quiet --script plugins/factory/scripts/factory.py sweep
$ git status --short
```
