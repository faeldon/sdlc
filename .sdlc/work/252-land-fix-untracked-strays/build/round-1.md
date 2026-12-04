I built it as one slice in `landing.py`. `land-fix --commit` now amends only what the builder changed: every tracked path outside the change's folder, plus untracked files that weren't there when `--ask` opened the round. A stray untracked file stops the step: the step names it and amends nothing. The new test and the other land-fix tests pass, and ruff is clean. This is Tier 1 and touches two files, so there is no `plan.md` and no `checks.md`.

**What changed (`plugins/factory/scripts/landing.py`)**
- **At `--ask`:** `cmd_land_fix()` now reads `git status` first and refuses if it can't. It writes `build/land-<k>.untracked`, one path a line: the untracked files outside the folder, leaving out `STATE_FILES` (`.sdlc/last-id`). It writes that file only when it doesn't exist yet, so a rerun after the builder has run doesn't count the builder's own files as strays.
- **At `--commit`:** `fixed` is every tracked path outside the folder, plus each untracked one not on that list. If a listed path is still there, or there's no list and anything outside the folder is untracked, the step refuses before amending. The refusal has a plain line, `FIX_STRAYS` ("untracked files the fix didn't write: remove each, or stage it with git add, then rerun land-fix --commit"), and then names each stray.
- **Helpers:** two small ones beside `cmd_land_fix()`: `_fix_untracked_path()` and `_untracked_outside()`. The docstring is updated. `_amend_record()`, its other callers and the empty-fix path (`_not_already_made()`) are unchanged.

**Test added (`tests/test_land.py`)**
- `test_a_fix_amends_the_builders_new_files_and_refuses_a_stray` covers the Outcome. A `stray.txt` written before `--ask` is listed, and `--commit` refuses it by name while `HEAD` stays put. The builder's `new.txt` is never called a stray. With the list removed, every untracked file is refused. Once the stray is gone, `--commit` amends `README.md` and `new.txt` into the one commit and leaves the worktree clean.
- It failed first for the expected reason (`FileNotFoundError` on `land-1.untracked`), then passed after the change.

**Tests run, each on its own**
- The new test: 1 passed.
- `tests/test_land.py -k "fix or land_fix"`: 8 passed.
- `tests/test_train.py -k fix`: 3 passed.
- `ruff check` and `ruff format --check` on both files: clean.

The run of all five related files together (land, train, agent, modules, indicators) went over the 600s foreground limit and was moved to the background, so it isn't cited. Its earlier piped run showed 547 passed, 1 skipped, but that pipe hides the exit code, so it isn't cited either. The gate's whole-suite run will settle it.

**Left in `notes.md`**
- `- [ ]` The `.untracked` list is in the change's folder and the records ledger doesn't vouch for it. It catches an accidental stray, not a builder that edits the list on purpose.
- `- [ ]` `_ship_args()` could reuse `_untracked_outside()`. I left it alone because it's out of scope and 250 is editing nearby.

- UNTESTABLE: none

No decisions raised, and no contract or relaxed invariant.

## Evidence

$ uv run --group dev pytest -q tests/test_land.py::test_a_fix_amends_the_builders_new_files_and_refuses_a_stray
$ uv run --group dev pytest -q -n 4 tests/test_land.py -k "fix or land_fix"
$ uv run --group dev pytest -q -n 4 tests/test_train.py -k fix
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py
$ uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py
