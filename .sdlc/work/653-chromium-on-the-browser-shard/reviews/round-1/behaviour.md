VERDICT: PASS

The change does what the intent's Approach says, and no `checks.md` exists for this change.

## Notes
- **`checks.md`:** there is none, so there are no acceptance checks to read.
- **Gate record:** `build/round-1.gate.md` shows PASS from `./check.sh`, exit 0. I did not run the gate again.
- **Not run:** the real remote gate. The mirror still runs its own older `gate.yml` until the person copies this one there, so a remote run now falls back to local, as the intent says. The by-hand `./check.sh --remote` after that copy is the proof it runs, and it is still to do.
- **Open questions:** D1 and D2 in `decisions.md` are the builder's defaults, both for scope. I left them alone: `check.yml` has no `SDLC_BROWSER: required` yet, and shard 1 has no starting weight for the install.

## Evidence
- **Workflow:** `gate.yml` now has a step named `playwright install` whose `run` is `if [ "$SHARD" = 1 ]; then …; fi`. It has no `if:` key and keeps `timeout-minutes: 4`. `SHARD` is set in the job env (line 51), and the ruff steps use the same guard.
- **Split, no times:** I called `split()` from `tests/remote_gate.py` with `tests/test_board_browser.py` (10 bytes) and three larger files. With no times, the browser file sat alone on shard 1 and the others went to shards 2, 3 and 4.
- **Split, with times:** when `tests/a.py` was the light file and `test_board_browser.py` measured 1 second, the browser file was still on shard 1. The rest dealt around it.
- **Split, without the browser file:** the three other files split as before: `a`, `b`, `c` on shards 1 to 3, and shard 4 empty.
- **Targeted tests:** I ran `tests/test_remote_gate.py` and `tests/test_board_browser.py` with `-k "browser or workflow or split or shard or timeout or step"`, which picked 48 tests, and all 48 passed. They include the new `test_a_missing_browser_fails_where_it_is_required` and the existing install-timeout test.
- **Fixture:** by reading the diff, `_missing()` calls `pytest.fail` when `SDLC_BROWSER=required` and `pytest.skip` otherwise, with the same reason text. `shard_command()` puts `SDLC_BROWSER=required` in `run_env` for every shard.
- **Docs:** `docs/CONTRIBUTING.md` was updated in both paragraphs.
