All eleven files are merged and no conflict markers are left. I ran the tests the conflicts touch, plus ruff, and they pass. I did not run the full suite.

Both changes touch the supervisor's instruction lines. 497 adds `clarified_from`. 499 is also on the base side of this conflict, but none of the conflicted hunks held 499's own question-shortening code, so nothing from 499 was merged or changed by hand. The conflicts were with a `name` field that is already in the base side's text. So in every file I kept the base side's `name` code as it was and added 497's `clarified_from` next to it.

**`plugins/factory/scripts/factory.py`** (nine hunks):
- Both constants are now there: `INSTRUCTION_NAME_FILE` and `INSTRUCTION_FROM_FILE`.
- The row check accepts a `name` and a `clarified_from`, each as text, null or absent.
- `instruction_state()` returns `name` and `clarified_from`.
- `open_instructions()` returns both keys.
- `cmd_instruct()` reads the name file and the from-file and writes `name` and `clarified_from` on the row. It then removes the instruction, check, name and from-files.
- Its output carries `name` and `clarified_from`.

**`scripts/factory_records.py`:** the same merges in `read_instructions()` and `instruction_state()`, so the pinned copies match `factory.py`'s.

**`scripts/sdlc.py`:**
- `instructions()` returns both keys.
- `instruction_line()` keeps the name-led first line, then prints `clarified from:` before `how to check:`.
- I first dropped the `words`/`first, *more` lines by mistake. ruff flagged it and I restored them.

**`scripts/board.py`:** the docstring now names `name` (shown in the panel) and `clarified_from` (carried, not shown).

**Docs and prompts** (`docs/REFERENCE.md`, `plugins/factory/README.md`, `plugins/factory/prompts/orienting.md`, `plugins/factory/skills/build/SKILL.md`): each states both the name file and the clarified flow, on top of the base's wording of names, the focus panel, and the say-back of `name`.

**Tests** (`tests/test_modules.py`, `tests/test_status.py`, `tests/test_supervisor.py`):
- Both sides' tests are kept, since each side only added tests.
- The list-keys assertion in `test_supervisor.py` now expects both `name` and `clarified_from`.

**Left out:** nothing from either change.

**Left alone:** in `factory.py` and `factory_records.py` I rewrapped the `instruction_state` docstring so it fits ruff's line limit. That was my own line.

## Evidence

```
$ uv run --quiet --group dev ruff check .
$ uv run --quiet --group dev ruff format --check .
$ uv run --group dev pytest -q -n 2 tests/test_supervisor.py tests/test_status.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py
```
