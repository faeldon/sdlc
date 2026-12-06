Both kept changes from round 1 are done. A change autopilot holds and hands back at `stage: test` now carries a `held` signal in `land-check`, so `/sdlc-factory:land` always asks instead of approving itself. A new test pins that a held ESCALATE moves to `stage: test` too.

- **security C1:** I added a `held` signal kind in `plugins/factory/scripts/landing.py`.
  - A new `autopilot_holds()` reads each `- <stamp> held: <why>` line that autopilot's `hold()` already writes into the change's `runs/autopilot.md`.
  - `land_signals()` adds one signal per line, worded `autopilot held it: <why>`, so `clear` is false and `land.auto` can't approve the batch.
  - Notes I added this round, "handed back at stage: test" and "not handed back…", don't match that pattern, so they raise no signal.
  - `test_a_held_ready_change_is_handed_back_at_stage_test` now runs the real `cmd_land_check` on the handed-back change. The `held` signal names the guarded-path cause, and `clear` is `False`. It failed before the fix: no `held` signal.
  - `test_every_signal_has_a_kind` now writes a hold line, so the new kind is reached.
  - I didn't copy the reader into `factory_records.py`, because nothing in core reads landing signals. Autopilot's own `land_batch()` doesn't check for the new kind either: a held change never becomes ready within its run.
- **test C2:** I added `test_a_held_escalate_is_handed_back_at_stage_test`. It holds a change whose `decision.md` reads ESCALATE and asserts it ends at `stage: test`, still held and not landed. It passes on the current code; its job is to fail if the move is ever narrowed to READY only.

`plan.md` now lists the `landing.py` change, the landing-signal step and the two new tests. The README's list of landing signals now includes an autopilot hold, and its *What it holds* sentence says the landing always asks for a held change. Nothing was left in `notes.md`.

Lint and format are clean on the three changed Python files. 299 tests passed across `test_autopilot.py`, `test_modules.py`, `test_feature_map.py`, `test_nothing_local.py` and `test_land.py`; I didn't run the whole suite, which the gate runs.

- UNTESTABLE: none

## Evidence

$ uv run --group dev ruff check plugins/factory/scripts/autopilot.py plugins/factory/scripts/landing.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py plugins/factory/scripts/landing.py tests/test_autopilot.py
$ uv run --group dev pytest -q -n auto tests/test_autopilot.py tests/test_modules.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_land.py
