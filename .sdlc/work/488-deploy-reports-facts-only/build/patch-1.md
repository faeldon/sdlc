I built both answers and the full gate passes. One thing to check before release: with `remove_in = "2.1.0"`, `/sdlc:release` will refuse the next release until the shim is removed (the finding below).

**D4: no deploy runs twice.** Before writing `started`, `_step_deploy()` in `scripts/closing.py` now reads the entry again under `_main_lock()`, where `started` is written. If the entry is gone, is no longer `deploying`, or already has `started`, close runs nothing and writes nothing. It reports `ran: false`, `why: "another close started its deploy"`. This shuts the gap where the lock is unlocked before its file is removed, letting two reruns each take a lock and both deploy.
- New test: `test_a_deploy_another_close_started_in_the_gap_is_never_run`. Another close writes `started` between this close taking its lock and writing its own `started`.
- It failed before the fix: the deploy ran and reported `done`. It passes now.

**D2:** the `older-deploy-record` shim in `.sdlc/deprecations.toml` now has `remove_in = "2.1.0"`.

**Other updates:** `plan.md` lists the D4 re-read among its departures from the spec. `notes.md` is unchanged.

**Runs:**
- the D4 test alone: 1 passed
- `test_deploy.py` and `test_deprecations.py`: 76 passed
- ruff check and format on the patched files: clean
- `accept 488`: both checks pass
- full gate: ruff clean, 7379 passed, 69 skipped, both plugins validate

- BUILT: D2: the `older-deploy-record` shim in `.sdlc/deprecations.toml` has `remove_in = "2.1.0"`
- BUILT: D4: `_step_deploy()` reads the deploy entry again under `_main_lock()` before it writes `started`, and runs nothing (`ran: false`, "another close started its deploy") when it is gone, no longer `deploying`, or already started
- FINDING: This change is meant to ship as `impact: major`, so the next release from 2.0.0 is 3.0.0. A shim with `remove_in = "2.1.0"` is due in any release at or past 2.1.0, so `/sdlc:release` will refuse that release until `older_deploy()` and its entry are removed. That release is also the one an upgrading host takes, and it would then carry no reader for its older records. Shipping at `impact: minor` (2.1.0) would hit the same refusal.

## Evidence

```
$ uv run --group dev pytest -q tests/test_deploy.py::test_a_deploy_another_close_started_in_the_gap_is_never_run
$ uv run --group dev pytest -q tests/test_deploy.py tests/test_deprecations.py
$ uv run --group dev ruff check scripts/closing.py tests/test_deploy.py && uv run --group dev ruff format --check scripts/closing.py tests/test_deploy.py
$ uv run --quiet --script scripts/sdlc.py accept 488
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 488
```
