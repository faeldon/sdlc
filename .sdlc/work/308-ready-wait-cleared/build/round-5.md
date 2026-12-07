I fixed the one kept change from round 4. A change that was shipped but whose commit failed no longer shows its checks as passed after a later `accept` fails. The landing tests, the docs and module pins, and the signal-kind test all pass (292), and lint is clean.

## Kept change

- **behaviour, `FAIL` after a refused commit:** in this case `land_parts()` now marks the checks passed only while the latest vouched attempt is still `PASS`. It reads that with `_accept_state(where, folder, settled=True)`, as the reviewer suggested. So when `accept` fails after the refused commit, the checks show unpassed, the "acceptance checks to run" signal is back, and `land --by auto` is refused. This follows R12.

## Test added

- **`test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed`** (`tests/test_land.py`) repeats the reviewer's steps:
  - precheck passes the checks, and a commit hook refuses the `auto` landing;
  - `checks.md` is then changed to fail, and `factory.py accept` records `FAIL`;
  - the test asserts the checks are unpassed and the `auto` rerun is refused on "acceptance checks to run: 1".
- **Red first:** before the fix it failed because the check still showed `passed: True`.

## plan.md and notes.md

- **plan.md:** step 10 has a round-5 note, and the D3 line under Tests names the new test.
- **notes.md:** unchanged. Its one `pre-existing:` item is still open, and the approver has already proposed filing it as a bug.

- UNTESTABLE: none

## Evidence

$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev pytest -q -n 8 tests/test_land.py tests/test_factory_docs.py tests/test_modules.py tests/test_autopilot.py::test_every_signal_has_a_kind
