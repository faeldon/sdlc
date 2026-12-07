VERDICT: PASS

I found no requirement without a test that would fail without it, and no test that can't fail. I made one assumption: R14's check, `tests/test_skills.py` unchanged and passing, rests on the gate's run.

## Notes

- **Coverage by requirement:**
  - R1 and R9 are `test_start_reports_what_a_change_waits_on` and `test_start_offers_the_build_once_what_it_waits_on_closed`. The first covers open, shipped-not-closed, closed, dropped and unknown ids. It also checks that `28` never matches 288, so the `names_change()` rule is pinned.
  - R2 has four tests: the overlap, the shared basename, the cycle, and `named_paths` (tracked-only, change folders excluded).
  - R3 is covered on all four question forms. It asserts the hold-first order, the cut to four answers, and `typed`.
  - R4 checks the byte-for-byte plain question and preview in four situations: nothing waiting, a rerun at `build`, an upgraded run and a restart.
  - R5 also checks the `PREVIEW_LINES` cut.
  - R6 asserts that `id: 001` and the other lines keep their bytes, that no `*.sessions` file appears, that HEAD is unchanged, and that a rerun changes nothing. It also covers adding the line when `depends_on:` is absent.
  - R7 is parametrized over autopilot, no such change, wrong stage, empty `--on`, itself, closed, dropped and unknown. Each case checks that nothing was written, and the closed, dropped and unknown ones check the "run start NNN again" text.
  - R8 to R13 are `test_a_held_seed_opens_with_depends_on_and_no_builder_run`, `test_core_and_factory_agree_on_what_waits`, `test_the_held_record_is_one_name`, `test_status_names_what_a_held_change_waits_on` and `test_a_held_card_names_its_wait_then_the_build`. The board test adds a `held` row to `PRECEDENCE`, and `test_status_records_only_gain_keys` lists the new keys. All five exist.
- **Gate:** `build/round-1.gate.md` records `GATE: PASS` with `Exit: 0`, from `./check.sh`.
- **Tests I ran:** `uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_factory_seed.py tests/test_modules.py tests/test_board.py tests/test_sdlc.py -k "held or waits or hold or wait or core_and_factory"` gave 78 passed. I ran only tests selected by name, not the whole suite.
- **Checks:** there is no `checks.md` in the change folder, and the spec asks for none.
- **Level:** the tests use real scratch git hosts and worktrees, and the only monkeypatches are at the boundaries (`autopilot_running`, `read_upgrade`, `restart_state`). The `_seed_start` fixture builds the seed form without a repo, which is acceptable.
- **Independence:** each test makes its own host under `tmp_path`.
- NIT: tests/test_factory.py:340: `test_hold_writes_depends_on_in_place_and_starts_nothing` only checks that `SINCE:` starts with `20`, not that it is a UTC stamp. A format check would be tighter. {tests S low}
