I added a `per_version` split to the retrospective's `cost` and a matching table in the report's `## Cost` section. The new tests and the related test files pass. Nothing is committed; the work is left in the worktree for the landing.

**What it does now**
- **Grouping:** `_cost()` in `scripts/retro.py` groups the landed changes with dollars by tier and then by the plugin version each ran on, read from its `Sdlc-Runtime` `plugin=` line. A change that names more than one version is counted as `mixed`, and one that names none as `unrecorded`.
- **Same shape:** each group has the same shape as a `per_change` entry. I moved that shape into a shared helper, `_cost_group()`, so `per_change` is built the same way and keeps its values.
- **Order:** versions within a tier are sorted by their numbers (1.9.0 before 1.10.0), with `mixed` and then `unrecorded` last.
- **Report:** a "By plugin version" table (Tier, Plugin, Changes, Median dollars, Total dollars) follows the per-tier table. When no change with dollars recorded a version, it shows one line saying so instead. When no landed change reported dollars at all, the table is left out, because the line above already says that. A report from before this change, with no `per_version`, still renders.
- **Docs:** `docs/REFERENCE.md`'s *Retrospectives* section now describes `per_version` and the report's table. `docs/FEATURES.md` doesn't list retro's JSON keys, so it is unchanged.

**Tests added** (in `tests/test_retro.py`), both seen failing first: the first on the missing `per_version` key, the second on the missing table.
- `test_retro_splits_cost_per_change_by_plugin_version` checks the groups for two versions, a `mixed` change and an `unrecorded` one, with their medians and totals. It also checks that a change with no dollars is in no group and that `per_change` keeps its values.
- `test_the_cost_section_shows_the_split_by_plugin_version` checks that the table comes after the tier table, its row order and one row's values, and the one-line fallback when no change recorded a version.

**Tests run:**
- The two new tests: 2 passed.
- All of `test_retro.py` plus `test_feature_map.py`: 321 passed.
- The doc and invariant test files: 825 passed.
- `ruff check` and `ruff format --check` are clean.

I didn't write a `plan.md`: this Tier 1 change touches only three files. Nothing was added to `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_retro.py tests/test_feature_map.py
$ uv run --group dev ruff check scripts/retro.py tests/test_retro.py && uv run --group dev ruff format --check scripts/retro.py tests/test_retro.py
$ uv run --group dev pytest -q -n auto tests/test_defaults.py tests/test_factory_docs.py tests/test_modules.py tests/test_nothing_local.py tests/test_skills.py

The gate's one failure wasn't caused by this change, so I changed no code; the test passes when rerun as the branch stands.

**What failed:** of 4762 tests, one failed: `tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist`. The test runs `sdlc.py close` with a `PATH` holding only `git`, `uv` and `python3`. Its `Close` commit failed with "cannot run gpg", so git was trying to sign the commit when the gate ran. All 4761 other tests passed, the retro ones included.

**Why it isn't this change:** this change touches only `scripts/retro.py`, `tests/test_retro.py` and `docs/REFERENCE.md`, none of which commits or signs anything. The signing came from the machine's global git config:
- `~/.gitconfig` was changed at 14:17 today and now has `commit.gpgsign=false`.
- At that same time, main gained 207a4a8a, "The no-tracker adoption test reads no global git config, so a person's commit signing can't fail it". That is the fix for this exact failure.

I didn't copy that fix into this change: the same edit on two branches would only conflict when this one lands, and I don't rebase. The landing's train moves this change onto main, which brings the fix in.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist
