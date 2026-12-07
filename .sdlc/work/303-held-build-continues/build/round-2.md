# 303 round 1: every kept change addressed

I fixed both correctness findings, filled all eight test gaps, made both UX changes and took both nits. The affected test files pass on the final code (1435 passed, 29 skipped), and so do the landing and train files, now run in the foreground (356 passed, 1 skipped). Lint and format are clean.

**The two code fixes:**
- **Mixed waits now release.** An approving `hold` now writes a vouched `SEEN:` line naming the other overlaps its question said the train absorbs. A release no longer counts those as a new wait, so the run starts once the holding change closes. An overlap that appears after the yes still blocks, as D3 has it.
- **`hold --wait` survives a removed change.** If the held change is dropped and closed while the supervisor waits, it now prints `released: null` instead of a traceback.

## The kept changes, one line each

- **code, mixed wait (factory.py:2287):** `cmd_hold()` reads `waits_on()` and records the overlaps beside its own ids as `SEEN:`. `release_state()` leaves the `HELD:` and `SEEN:` ids out of its new-wait check. New test `test_a_mixed_wait_releases_once_the_holding_change_closes`: hold on 288 with 289 overlapping, close 288, and `starts` is true. A change 290 opened afterwards still blocks with "a new wait the yes didn't weigh". It failed with `SEEN:` taken out of the check.
- **code, `hold_wait()` (factory.py:5604):** the loop stops when the record is gone or the intent won't read. When the folder is gone it prints `released: null` and never reads `start`. New test `test_hold_wait_returns_when_the_folder_goes` removes the folder during a pause; its stand-in `_start_out()` fails the test if called.
- **test, R12 autopilot:** every `autopilot*` case of `test_hold_refuses` now checks that the refusal is exactly "never under autopilot".
- **test, R2/R5 `_run_fields()`:** new `test_the_run_fields_are_the_run_start_names`. The host's base branch sets reviewers, rounds, mode, light, models and ui in `factory.toml`, plus a sensitive list. It checks `_run_fields()[k] == start[k]` for every `RUN_KEYS`, that `start`'s `hold.run` is the digest, and that after the sensitive list changes the digest differs and `hold` refuses the old one.
- **test, R5 sixth condition:** new `test_a_hold_past_where_it_stands_never_releases`. A `start` carrying a restart, an upgrade or a reask gives `starts` false, and at `stage: build`, `hold --release` refuses and writes nothing. It failed with both checks in `release_state()` disabled.
- **test, R3 rerun:** the approving-hold test now moves `factory._clock` an hour forward before the rerun, so a rewrite would change `SINCE:`.
- **test, R7 stage and bound:** a shared pause stand-in fails the test past three calls. New `test_hold_wait_returns_when_the_change_moves_on` moves the change to `build` in the first pause: one pause, then it returns. New `test_hold_wait_returns_at_its_bound_still_waiting` sets `HOLD_WAIT = 0`: no pause, `starts` false, "still waits on 288".
- **test, test_land.py R8:** adds 006, held approving on 001 and 005, with 005 then dropped. Closing 001 reports `{"starts": False, "why": ["005 was dropped, not landed"]}` for it.
- **test, test_train.py R8:** the loop now runs two closes with different `released` lists, and the exit carries all three entries. It failed when the loop kept only the last close's list.
- **test, test_board.py R9:** new `test_an_approving_hold_names_its_run_on_status_and_the_board`, with a real approving `runs/held.md`. Both `status` and the board's card give `held_approves` and "builds on its approved run". After `RELEASED:`, neither does. It failed with the board's `held_approves` line replaced by `None`.
- **ux, SKILL.md:490:** the report after the hold now says the run starts by itself only while this session stays open. Otherwise the person runs `/sdlc-factory:build NNN` once those changes land, and it asks no question.
- **ux, SKILL.md:499:** when the wait exits, the skill reads its `released` first. If the only `why` is "still waits on", it runs `hold <NNN> --wait` again, with no Step 0, no `fresh` and no question. Otherwise it runs Step 0 again.

**Nits:**
- The `hold --wait` step now passes `timeout: 7200000`. `test_the_build_skill_waits_out_a_hold_in_the_open` pins it along with both UX lines.
- `land --close` now catches any exception from `released_by()`, so a report on another change's tree can't fail a finished close.

**Docs and plan:** the README's `runs/held.md` row names `SEEN:`. `plan.md` records the `SEEN:` line and the wait's `released: null` among the departures.

**Tests not seen failing:** the autopilot message check, the clock stub, the `_run_fields()` test, and the three new wait tests other than the folder one. I only saw them pass.

No new decisions. D3 stands as raised: a wait the yes didn't see still blocks, and `SEEN:` only keeps the overlaps the yes did see from reading as new.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 6 tests/test_factory.py tests/test_factory_seed.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_board.py tests/test_registry.py tests/test_defaults.py tests/test_nothing_local.py tests/test_windows.py
$ uv run --group dev pytest -q -n 8 tests/test_land.py tests/test_train.py
$ uv run --group dev ruff format tests/test_board.py tests/test_land.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .

I fixed the round 2 gate failure. I haven't rerun the whole suite; the gate's next run will.

**What failed:** `tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses`. My round 1 test `test_the_build_skill_waits_out_a_hold_in_the_open` in `tests/test_factory.py` took a `tmp_path` fixture it never used.

**The fix:** I removed the argument. Nothing else changed, and `plan.md` and `notes.md` are as they were.

**What I ran:** `tests/test_suite_shape.py` with that one test passed (3 tests). `ruff check` and `ruff format --check` on `tests/test_factory.py` are clean.

No new decisions this round.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_suite_shape.py tests/test_factory.py::test_the_build_skill_waits_out_a_hold_in_the_open && uv run --group dev ruff check tests/test_factory.py && uv run --group dev ruff format --check tests/test_factory.py
