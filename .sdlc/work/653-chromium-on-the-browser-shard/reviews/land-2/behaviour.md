VERDICT: PASS

## Notes
- `checks.md`: the change has none, so there is nothing to read or run.
- Open question 1, `SDLC_BROWSER: required` in `check.yml`'s Linux job: the diff doesn't touch `check.yml`. The intent marks this question as recommended but not decided, so I don't count it as a failure. The CONTRIBUTING.md text still says CI's Linux job installs Chromium, "so they always run there". That claim is true only because the job installs it, which the change leaves alone.
- Open question 2, counting the install as shard 1's starting weight: the diff has no such weight (`loads` starts at 0). It is also undecided in the intent, so I don't count it either.
- Not run: a live remote gate. The mirror's `gate.yml` isn't updated yet, so the intent says this change's own remote gates fall back to local. The land-2 gate record shows that fallback. The by-hand `./check.sh --remote` after the mirror update is the proof it runs on a runner.

## Evidence
- I read `git diff 2d738c9...HEAD` for the workflow, `tests/remote_gate.py`, the `chromium` fixture, CONTRIBUTING.md and `pyproject.toml`.
  - **`split()`:** it seats each `BROWSER_FILES` file on `BROWSER_SHARD` (1) before the greedy deal. If the file is absent from the input, the split is unchanged.
  - **`shard_command()`:** it sets `SDLC_BROWSER=required` in every shard's env.
  - **`gate.yml`:** the install step is named `playwright install`. Its guard is the shell `if [ "$SHARD" = 1 ]; then …; fi`, with no YAML `if:`. It keeps `timeout-minutes: 4`, and `SHARD` is defined at line 51.
  - **Fixture:** `chromium` calls `pytest.fail` under `required` and `pytest.skip` otherwise, with the same reason text.
- The gate record `round-2.gate.md` shows `./check.sh` PASS, exit 0, at `Scope: check`. `land-2.gate.md` is also PASS, exit 0, through the local fallback described above.
- I ran only the focused tests: `pytest tests/test_remote_gate.py tests/test_board_browser.py -k "browser or split or chromium or workflow or required or install"`. 35 passed. They include the fixture's fail-vs-skip test across both the no-library and no-chromium cases, and the install-timeout test.
- Importing `tests/remote_gate.py` shows `BROWSER_FILES == ('tests/test_board_browser.py',)` and `BROWSER_SHARD == 1`.
