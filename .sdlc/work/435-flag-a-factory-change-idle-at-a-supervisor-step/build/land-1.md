All four files are resolved and no conflict markers remain. The tests I ran pass.

**What I kept from each side**
- **`plugins/factory/skills/land/SKILL.md`:** I kept both `allowed-tools` rules, `factory.py instruct *` from main and `factory.py sweep *` from 435.
- **`scripts/sdlc.py`:**
  - I kept main's `_alive()` and 435's `_stalled_changes()` as two separate functions.
  - In `status --json` I kept main's `instructions` key and 435's `changes` key, and both are now in the printed object.
- **`tests/test_modules.py`:**
  - `RECORD_FILES` now holds main's `"sdlc-factory-supervisor"` plus 435's `"owed.md"` and `"sdlc-factory-busy"`.
  - I kept main's 434 `test_the_instruction_readers_are_the_factorys` and `INSTRUCTION_TEXTS`, and 435's `test_the_stall_records_names_stay_pinned`.
- **`tests/test_skills.py`:** the land rule list is now `config`, `sdlc-path`, `land-check`, `train`, `instruct` and `sweep`, with 435's R13 comment.

**A mistake I fixed along the way:** a first scripted edit cut the tails off `tests/test_modules.py` and `tests/test_skills.py`. I rebuilt both from the index stages with read-only `git show`. The final diff against `HEAD` is additions only: 34 lines in `test_modules.py` and a 4-line change in `test_skills.py`.

I noticed nothing else to flag.

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_skills.py
$ uv run --group dev pytest -q -n 4 tests/test_sdlc.py -k "status or stall or instruction"
```
