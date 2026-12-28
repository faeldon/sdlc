VERDICT: CHANGES

- CHANGE: tests/test_board_browser.py:44: R4 ("the fixture fails under `required` and skips without it") is tested only through the `_missing` helper, not through the `chromium` fixture. If the fixture's two calls went back to `pytest.skip(...)` or `pytest.importorskip`, every test would still pass, and the hollow green would be back. Add a test that goes through the fixture. For example, set `SDLC_BROWSER=required` and `monkeypatch.setitem(sys.modules, "playwright", None)`, which makes the fixture's import raise `ImportError`. Then call the fixture's underlying function (`chromium.__wrapped__()`) or use a `pytester` run, and assert it fails under `required` and skips without it. Do the same for the "Executable doesn't exist" launch branch if that is cheap.

## Notes

- Covered: R1 (pin to shard 1) by `test_the_browser_file_rides_shard_one`. That test varies sizes, the light set, times, order and shard count, and it includes the real suite. `test_the_browser_file_still_weighs_on_its_shard` covers the pinned file's weight.
- Covered: R2 (shell-guarded install, no `if:`, 4-minute timeout) by `test_only_shard_one_installs_chromium_in_the_shell`. It also relies on `STEP_NAMES` being updated, and `SHARD` is defined at the job level (`gate.yml:51`).
- Covered: R3 (every shard's env carries `required`) by `test_every_shard_requires_the_browser`. It includes a caller env with `SDLC_BROWSER=no`.
- Covered: R5 (every browser-marked file is in `BROWSER_FILES`) by `test_every_browser_file_is_pinned`. The regex matches `@pytest.mark.browser` and a `pytestmark` line. It asserts the set is non-empty, so it can't pass on a glob that matches nothing.
- Gate record `build/round-1.gate.md`: `GATE: PASS`, attempt 1, `./check.sh`, exit 0, tree unchanged. I did not rerun any tests.
- `checks.md`: none exists, and none is needed. Nothing here is a revert-only check.
- The two open questions the intent raised are recorded as `[default: scope]` decisions in the report. I agree with leaving both out, so I raise nothing on them.
- NIT: tests/test_board_browser.py:44: the loop in the new test could use `pytest.mark.parametrize`, so a failure names the failing value {tests S low}
