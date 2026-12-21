VERDICT: PASS

The five changed tests pass, and the diff touches no production code. The spec names no end-to-end command for a tests-only change, so I ran the changed tests themselves. They are the closest path to the intent's Outcome.

## Notes
- **Reask branch:** `tests/train_driver.py` now calls `_recorded(reply)` in the default reask branch. The `tests/test_train.py` additions pass.
- **Step check:** `DRIVER_STEPS` is gone. The step check now reads `nxt == "<step>"` and `nxt in (…)` from `inspect.getsource(drive_train)`. A grep finds no remaining use of `DRIVER_STEPS`.
- **Seed routing:** `test_start_routes_a_seed_to_its_form` also asserts that change number `008` goes to `cmd_start` with its purpose and model, and that the seed form is not called for it.
- **Docs-round "unlisted" half:** it now asserts `factory._docs_round_can(out)`, so the omission of a docs round is only a result of there being no sensitive list. The helper exists in `factory.py`, and the test passes.
- **Indicators:** `tests/test_indicators.py` has new tests for `repeat_runs` and `rework_chains` that cover their thresholds. The `bullet_leads` and `prompt_keys` tests are in the diff, but the output truncated them, so I did not read them. They ran and passed with the file.
- **checks.md:** this change has none, so there was nothing to read.
- **Gate:** I did not rerun it. Its record is `build/round-1.gate.md`.
- **Machine slots:** one follow-up command, a grep and a diffstat, hit exit 75 (machine slots short). I reran it and it succeeded.

## Evidence
```
$ SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_indicators.py tests/test_factory_seed.py::test_start_routes_a_seed_to_its_form tests/test_factory_depth.py::test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full tests/test_train.py
$ grep -rn "_docs_round_can\|DRIVER_STEPS" tests plugins scripts | head; git diff 9344ca681d863bdefffbe657a5a1c2d31232e1ff...HEAD --stat -- scripts plugins | tail -2
```
