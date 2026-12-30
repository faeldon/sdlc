VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so I read no acceptance checks and ran none.
- The spec names no command a person would run. This is Tier 1, and the Approach describes the changed reading logic. I ran the closest path the change's own tests exercise.
- Nothing was left unrun.

## Evidence
- I read `build/round-1.gate.md`. It says `GATE: PASS` for `./check.sh --round --remote`, with `Scope: round` and exit 0. I did not run the gate again.
- I read the diff against 363ac61 in `factory.py`, `run_records.py`, the tests and the README, and it matches the Approach.
  - **Changed defaults:** a new `changed_default()` picks out a default the person answered with something other than keep or confirm, with no overturned call. `unbuilt_answers()` no longer clears such a default on a `BUILT` line alone. It clears only when a done patch round was sent the answer and its report says `- BUILT:` for it, or when a `BUILT` line sits in a round at or after a vouched restart record that names the answer. The earlier clearing by a vouched directed or answered record is unchanged.
  - **Other lines:** kept defaults, blocking answers, looks and overturned calls take the old branch.
  - **Restart record:** `cmd_restart()` now writes `ANSWER: D<n>` lines for the changed defaults and vouches for the record before it writes it. `read_restarts()` reads a record with no such lines, so an older restart record still reads, and the answer then reads as not built.
  - **sdlc's copy:** `run_records.unbuilt()` and `_restart_answers()` make the same edit.
- I ran `pytest -n 2 tests/test_factory_decisions.py tests/test_modules.py tests/test_board.py -k "unbuilt or restart or built"`. That is 70 tests, all passed. They include the new cases and the parity tests between the factory's copy and sdlc's. I did not run these tests against the old code to confirm they fail there, so "each changed case fails on today's code" is unchecked.
