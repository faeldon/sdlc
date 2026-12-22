VERDICT: PASS

## Notes

**Requirements (Tier 1, from the intent's Outcome)**
- **The drawer opens and a poll repaints it:** `paintDeploy()` now writes `said` to `d-yours`, which the markup has and which sits inside `.d-head`. `test_the_deploy_drawer_is_built_by_h` no longer carries the `xfail` mark, so any throw fails it again.
- **No `$("…")` lookup names a missing id:** `test_every_id_the_script_looks_up_is_in_the_markup` covers this and would fail on the old `d-needs`.
- **D1, clearing `d-row`:** this is an open default. It is implemented in `openDeploy()`, matches what `openSeeds()` already does, and `test_a_deploys_drawer_keeps_nothing_of_the_change_before_it` covers it.
- **Constraints:** `said` is still passed to `h()` as text, so it stays text. `board.py` and `/state.json` are unchanged.
- **`./check.sh` passes:** the gate record is green, but it ran with `Scope: round` (`./check.sh --round`). The full check is left to the landing.

**What is done well**
- The id test guards against this whole kind of rename, including lines that no test drives.
- `test_closing_a_deploys_drawer_returns_to_its_card` now clicks the card instead of setting the drawer's state by hand, so it exercises the real path.

**What I ran**
- `uv run --group dev pytest -q tests/test_board.py -k 'deploy or looks_up'`: 11 passed.
- I did not run the gate or the whole suite.
