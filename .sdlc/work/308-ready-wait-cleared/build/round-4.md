I addressed both kept changes and the nit from round 3. The final run of `tests/test_land.py` with the docs, modules and signal-kind tests passed (291), and the changed files lint clean.

## Kept changes

- **code, failed `auto` commit:** an `auto` landing whose checks had passed, and whose commit then failed, now commits on its rerun. The fault: once ship stamps the change, the passed record no longer matches the build, so the rerun raised "acceptance checks to run" and was refused. `land_parts()` now treats a change that is shipped but whose landing commit failed (new `_shipped_uncommitted()`) as having passed its checks. That holds because `cmd_land()` refuses to run ship until the checks pass. The new test `test_an_auto_landing_with_passed_checks_commits_on_rerun` lets precheck pass the checks and makes a commit hook refuse the first `land --by auto`. The rerun then commits once, with `Sdlc-Landed: by=auto`.
- **docs, README signal list:** `plugins/factory/README.md` now lists "acceptance checks not already passed on the build as it stands" among the risk signals.

## Nit

- **code, `passed` from an unvouched record:** `land_parts()` now marks a check `passed` only when `build/land-accept.md` is vouched. A hand-edited record therefore keeps its "acceptance checks to run: 1" signal, and the batch is not `clear`. `test_an_unvouched_pass_is_not_passed` covers this.

## Runs

- **Red first:** both new tests failed before the fix. The auto rerun was refused with "the gate is the person's: acceptance checks to run: 1", and the unvouched record still showed `passed: True`.
- **A failure on the way:** my first fix read `intent.md` unconditionally, and two existing tests call `land_parts()` on a folder without one. The stage is now read only when the change has checks, and the final run is green.

## plan.md and notes.md

- **plan.md:** step 10 gains a round-4 note, and the D3 line under Tests names the two new tests.
- **notes.md:** unchanged. Its one `pre-existing:` item is still open, and the approver has already proposed filing it as a bug.

- UNTESTABLE: none

## Evidence

$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev pytest -q -n 8 tests/test_land.py tests/test_factory_docs.py tests/test_modules.py tests/test_autopilot.py::test_every_signal_has_a_kind
