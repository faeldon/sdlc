I resolved all three conflicts. Each was two sides adding entries to the same list, so each now holds both sides' entries. Nothing had to be left out, and neither spec is left short.

**`plugins/factory/scripts/factory.py`, `HELP_ORDER`**
- From main: `"urgent"`, between `"hold"` and `"restart"`.
- From 308: `"precheck"`, after `"move"`.
- The merged line is `"urgent", "restart", "upgrade", "move", "precheck",`.

**`tests/test_modules.py`, `RECORD_NAMES`**
- From main: the 307 names (`AUTOPILOT_NOTES`, `AUTOPILOT_NOTE_RE`) and the 303 names (`APPROVES_RE`, `RELEASED_RE`, `held_approves`).
- From 308: `READY_WAITS`, `TRAIN_LOG`, `ready_waits`, `train_spans`, `PRECHECK_BY` and `landing_accepts`.
- Both blocks keep their comments, main's first.

**`tests/test_modules.py`, `RECORD_FILES`**
- From main: `"autopilot.md"`.
- From 308: `"ready-waits.jsonl"` and `"sdlc-factory-trains"`.

No conflict markers remain in either file, and both pass `ruff check` and `ruff format --check`. The test files I ran for the merge gave 2077 passed and 1 skipped. I didn't run the full suite, which the gate runs at the train's tip.

**Noticed and left alone:** `git diff --stat` showed `runs/land-step.md` in the change's folder as modified before I edited anything. I didn't touch it.

## Evidence

$ ! grep -nE '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/scripts/factory.py tests/test_modules.py

$ uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_land.py tests/test_train.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_skills.py tests/test_feature_map.py tests/test_factory_docs.py tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_factory_depth.py

$ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_modules.py
