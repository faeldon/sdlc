
Resolved from the code:
- **What "the round's fork point" is.** It is `SDLC_FORK`, which the factory already gives every round check beside `SDLC_CHANGED` (`ROUND_ENV`, `_round_command()` and `_patch_command()` in `factory.py`). It reaches the remote helper's env but not the runner, so the local side checks ancestry before it carries anything.
- **Whether the runner can check ancestry.** No. `gate.yml`'s checkout is shallow, so the runner skips it and applies the other checks (Design).
- **Why the scratch builder doesn't fit the constraint.** It read pytest-cov's `nodeid|run` contexts, which `--with coverage` alone doesn't give. The spec has the builder set contexts itself through coverage's API.
- **A bug in the scratch hook.** It never matched the repo root itself (`startswith(root + sep)`), so it couldn't record a root listing. R9 fixes that.
- **Import-time reads.** Coverage drops lines run at import (an empty context), and with `__pycache__` present no import opens the source. So a test that reads only a helper's constants, or a data file read at module level, would map to nothing. The measurement found no escape from this, but it is a structural hole, so I added R8. It can only add tests to a round, so the saving may fall slightly below 0.60. This is my design, not the person's, so please weigh it.
- **New hazards I found while designing:**
  - A shard left with nothing after narrowing would exit 5, which reads as red. R6 handles it.
  - A narrowed shard's times would overwrite whole-file times. R12 handles it.
  - Tests that spawn `pytest --round` in this checkout would read the machine's map. R5 handles it.
- **Nits:** the prompt offered none and the intent names none, so none are taken in, and the Requirements section has no `Nits taken in:` line.

Left for the person (the spec follows the recommendation in each case):
- **Intersect with `TRIGGERS` or replace it?** The spec intersects (0.60). Replacing it would select 0.68 and would have caught 590.
- **The age limit.** The spec uses 2 days (`MAX_AGE`). Shorter means more rebuilds by hand; longer means more drift accepted.
- **No static scan of test source** beyond R8's module-level import closure. Dropping R8 too would match the measured 0.60, with the hole described above.
- **No adaptive shard count.** The seed entry says "on as many shards as the selected seconds need", but the intent fixes 4 shards and leaves `gate.yml` alone. The intent wins, so the spec keeps 4.
- **`ALWAYS_FILES`.** The intent names "the shape files" but nothing in the repo defines them. The spec proposes the three `STATIC` files plus `test_defaults.py`, `test_windows.py`, `test_modules.py` and `test_output_checks.py`. Please confirm this matches what the measurement counted.
- **`WHOLE_DIRS` = 20.** This is my threshold, not a measured one.
- **New files.** Per the intent, any changed path the map doesn't know stops narrowing, so a round that adds a new test file runs today's `--round`. An exemption for new `tests/test_*.py` files (their tests are unmapped and always run anyway) would save more. I didn't take it because the intent's rule is explicit.

How I handled the design notes:
- **Taken as requirements:** 653's browser pin and `SDLC_BROWSER=required` (R11), drift bounded by the age limit (R3), the measurement's tooling turned into the builder (R7–R9), and the intersection with `TRIGGERS` (R1).
- **Under Alternatives rejected:** function-level selection, adding base-changed paths, the static scan, the planner agent, and building the map automatically.
- **Nothing in the spec:** the person's choice to build this before the release, and the note that the $100 cap turns the saving into extra remote days. Both are about timing and value, not design.
- **Unread:** the notes name the measurement's scratch files (`tia/`, its `map.json`, `opens.json` and `durations.json`) as not kept, so I couldn't read them.
