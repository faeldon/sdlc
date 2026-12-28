VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The kept change is done. `test_a_missing_browser_fails_where_it_is_required` now calls `chromium.__wrapped__()`, the fixture's own function. It covers both branches: `playwright` set to `None` makes the import fail, and a stand-in whose `launch` raises "Executable doesn't exist" covers the Chromium branch. Under `SDLC_BROWSER=required` the fixture fails with the exact reason. With the variable unset, empty, or set to `no`, it skips with the same reason. If the fixture went back to a bare `pytest.skip` or `importorskip`, this test would fail. The previous round's gap is closed.
- I didn't run the full suite. The gate record `build/round-N.gate.md` shows `GATE: PASS` for `./check.sh`, exit 0.

## Evidence
I read `tests/test_board_browser.py` as it stands. Then I ran `uv run --group dev pytest tests/test_board_browser.py -k "missing_browser or no_plugin"` with `SDLC_CPUS=2`. It gave 3 passed and 21 deselected: the two parametrized cases (`no-library`, `no-chromium`) plus `test_no_plugin_script_names_playwright`. The test marks `portable` and uses stand-ins rather than the real Playwright, so it runs on any machine. The spec doesn't name a separate end-to-end command, so I used the closest path the change's own tests exercise: the fixture's two missing-browser branches, driven under each value of `SDLC_BROWSER`.
