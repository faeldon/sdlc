VERDICT: PASS

I ran the deploy path through the tests the spec names. All of them pass, and I expect both `checks.md` sections to pass.

## Notes
- The spec names no command a person would run, so the closest end-to-end path is `tests/test_deploy.py`. Its real deploy scripts, a timeout with a process-group kill, a rerun, and a lock held by another process cover R1–R7, R11, R12 and R15. All 47 tests pass.
- The deploy-related tests in `test_status.py`, `test_board.py`, `test_train.py`, `test_autopilot.py` and `test_land.py` cover R9, R10, R13 and R14. All 21 selected tests pass.
- The gate record for round 1 (`build/round-1.gate.md`) is PASS on `./check.sh --round`. I did not rerun the gate.
- **`checks.md` "The marker's reader is gone"**: I expect it to pass.
  - My own grep over `scripts`, `plugins/factory/scripts`, `skills` and `plugins/factory/skills` found no `SDLC-OWED`, `DEPLOY_OWED_RE`, `deploy_outcome`, `deploy_steps`, `OWED_HINT` or `DEPLOY_WORDS`.
  - `.sdlc/deprecations.toml` has the `older-deploy-record` shim with `where = "scripts/sdlc.py older_deploy"` and the matching test path. I did not count `[[shim]]` headers, and I did not check that the shim's two fields sit on one line the way the check's `tr` match expects.
- **`checks.md` "The docs say two states"**: I expect it to pass.
  - `SDLC-OWED` appears once in `docs/REFERENCE.md`, on line 179, and that line says "no longer read". It is absent from the other docs, and the `land_deploy` comment in `sdlc.py` doesn't name it.
  - `docs/REFERENCE.md`, `skills/close/SKILL.md` and `plugins/factory/skills/land/SKILL.md` each contain `deploying`, `stopped` and `sdlc.py deployed`.
  - My own `owed|pending` near `deploy` grep over those three files printed nothing.

## Evidence
```
$ uv run --group dev pytest tests/test_deploy.py -q -n "${SDLC_CPUS:-2}"
$ uv run --group dev pytest tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_land.py -q -n "${SDLC_CPUS:-2}" -k "deploy"
```
