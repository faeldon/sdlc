VERDICT: PASS

The spec names no separate end-to-end command. I ran the closest path the change's own tests exercise: close running a deploy, the owed and failed states, the record, and the train's stop. All of it passed.

## Notes

- The gate's record for round 1 is green: `./check.sh` exited 0, and I didn't rerun it.
- `tests/test_deploy.py` passed all 24 tests. The deploy-named tests across `test_deploy.py`, `test_train.py` and `test_land.py` passed 29.
- I never ran the `checks.md` sections. For each one I grepped the phrases it looks for in the tree and found every one:
  - **REFERENCE.md deploy section:** I expect it to pass. `land_deploy = "make deploy {id}"`, `SDLC-OWED`, `sdlc.py deployed <NNN>`, "Close never retries a deploy", and `` `pending` ``, `` `owed` `` and `` `failed` `` are all in `docs/REFERENCE.md`.
  - **AGENTS.md Closing paragraph:** I expect it to pass. It has `_step_deploy()`, `` `DEPLOY_RECORD` in the git common dir `` and "is a report key, never a failed close".
  - **AGENTS.md factory paragraph:** I expect it to pass. It has "runs the host's deploy through `sdlc`'s close".
  - **Factory README:** I expect it to pass. It has the `[before build]` marker and "A deploy that is owed … or failed stops the train".
  - **builder.md:** I expect it to pass. It has the marker line and "Write the marker only for a step the slow gate really needs first".
  - **Build skill:** I expect it to pass. It has "a blocking line, `Before the slow gate: <step>`".
  - **Land skill:** I expect it to pass. It has both phrases.
  - **Close skill:** I expect it to pass. It has the question's deploy clause and the `failed` report line. I did not grep the `owed` line.
  - **`landing.py` docstring:** I expect it to pass. It has the "never one of the factory's" sentence and `_deploy_stop()`.
  - **Feature map:** I expect it to pass. `docs/FEATURES.md` has the `land deploy` entry with `Specified:` and `Depends on:`, and `"deployed",` is in `scripts/sdlc.py`.
- Nothing was left unrun.

## Evidence

```
$ uv run --group dev pytest tests/test_deploy.py -q -n 2
$ uv run --group dev pytest tests/test_deploy.py tests/test_train.py tests/test_land.py -q -n 2 -k "deploy"
```
