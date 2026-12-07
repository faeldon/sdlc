# 303 round 3 rework: the AGENTS.md change made, and the `SEEN:` nit fixed

I made the one kept change and the nit. On the final code, the hold, release and `SEEN:` tests pass (48), as do the doc and map tests that read AGENTS.md (663), and lint and format are clean.

## The kept change

- **docs, AGENTS.md:116 / 130 / 257:** done as worded:
  - "Seven" is now "Eight".
  - The new sentence about the factory's `start --for build` on an approving hold that doesn't start comes before "Never a stash". It says the write adds `RELEASED:` to `runs/held.md`, vouched, before the build question, only takes the earlier yes away, and never runs under autopilot (`cmd_start()`, `spend_hold()`).
  - "outside the seven above" is now "outside the eight above".

## The nit

- **code, factory.py `SEEN:`:** fixed. `cmd_hold()` now records as `SEEN:` only the waits whose `hold` is false, the ones the question could name as the train's to absorb. A change in the same code that opens while the dialog is up is no longer recorded as seen, so it still blocks the release. `cmd_hold()`'s docstring and `plan.md`'s `SEEN:` bullet say so.
- **New test:** `test_seen_names_only_what_the_train_absorbs` opens a change in the same code (291) between `start` and `hold`. It then checks that the record says `SEEN: 289` alone, and that after 288 closes the release is blocked with "a new wait the yes didn't weigh: 291-open-four".
- **Red first:** before the fix it failed with `SEEN: 289, 291`. The existing mixed-wait test still passes.

**Files changed this round:** AGENTS.md, `plugins/factory/scripts/factory.py` (the `SEEN:` filter, plus rewrapping `cmd_hold()`'s docstring to fit the line limit), `tests/test_factory.py` and `plan.md`. `notes.md` is unchanged.

No new decisions.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory.py::test_seen_names_only_what_the_train_absorbs tests/test_factory.py::test_a_mixed_wait_releases_once_the_holding_change_closes
$ uv run --group dev pytest -q -n 6 tests/test_factory_docs.py tests/test_skills.py tests/test_modules.py tests/test_nothing_local.py tests/test_feature_map.py
$ uv run --group dev pytest -q -n 6 tests/test_factory.py -k "hold or released or release or run_fields or stop_that_asks or held or seen or mixed"
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
