I've fixed all five kept items and the six nits. The main one was a real hole: a change could choose the tree its own probe runs from. A change that put its own branch in its `[git] base` setting had its own edited `probe.sh` answer, so it could pass itself. `run_probe()` now takes the base branch from the main checkout for both the merge base and the tip, and the new test that showed the hole now passes. I didn't run the full suite this round; the tests below were run by name.

**Kept lines:**
- **C1 (security) and C4 (behaviour):** fixed in `run_probe()` as above, the same fix `sdlc.py`'s cases scope uses. New test `test_a_change_naming_its_own_base_still_gets_the_base_branchs_probe` sets the change's own branch as base and edits the probe script. It failed before the fix (the change's script answered `pass`) and passes after. plan.md now records this departure from the spec's Design, which named the change's own config.
- **C2 (test):** new parametrised test `test_an_unread_probe_is_a_signal_that_stops_an_auto_landing` covers a non-zero exit and an unrecognised last line. It checks land-check's `probe` signal starts `the host's probe didn't read: `, carries kind `probe`, appears under `Host's probe:`, leaves `clear` false, and that `land --by auto` refuses with it.
- **C3 (test):** new test `test_the_probe_runs_the_base_branchs_tip_given_the_fork` moves `main` after the change forks. It checks the probe runs the tip's script while `{base}` is still the fork. It passed on first run, so the code was already right there; the test now pins it.
- **C5 (docs):** the AGENTS.md sentence now says scope and the probe are "the only host commands a read-only reading (`preflight`, `land-check`) runs, each with no prompt".

**Nits:**
- **Base from the main checkout (code):** the same change as C1.
- **Empty stdin (test):** `test_the_probe_gets_no_loop_marker` now puts text on this process's own stdin and asserts none of it reaches the probe.
- **Non-UTF-8 output (test):** new test `test_a_probe_printing_bytes_that_arent_utf8_is_still_read`.
- **`--by autopilot` (test):** the person-landing test now also asserts a landing by autopilot runs no probe.
- **README risk-signal list (docs):** now names the probe refusing or not reading.
- **README autopilot holds list (docs):** now names a change the probe refuses or can't read.

To check the stdin and non-UTF-8 tests can actually fail, I removed `stdin=DEVNULL` and `errors="replace"` for one run. Both tests went red; I put the code back and they pass.

**Runs on the final tree:**
- `tests/test_land.py -k probe`: 40 passed.
- docs, feature-map, Windows, modules and the git-runner test: 442 passed. This round's AGENTS.md rewrite had first pushed a line past 100 columns; it's rewrapped.
- ruff check and format: clean.

Nothing new in `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_land.py -k probe
$ uv run --group dev pytest -q tests/test_factory_docs.py tests/test_feature_map.py tests/test_windows.py tests/test_modules.py tests/test_train.py::test_landing_starts_git_only_through_its_runner
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
