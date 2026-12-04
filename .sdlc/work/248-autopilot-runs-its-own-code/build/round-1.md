I've built change 248 and left it uncommitted. Autopilot now holds any change to the plugin's own code, whatever `guards` says, and ends a run if that code changes under it. All 767 tests in the four affected test files pass, and ruff's lint and format checks are clean on the two changed Python files. Earlier in the session the full gate passed through `factory.py check 248`, but I ran it with a redirect, so it isn't cited below and the script's own gate will run it again.

**Plan.** `plan.md` is written. It records two places where the build goes beyond the spec's wording:
- The fingerprints skip `__pycache__/` and `*.pyc`. Python writes these next to `scripts/` whenever a step loads a module, so hashing them would end every run after its first step.
- The loop compares the fingerprints on every pass, not only at the two points R5 names. A resumed `--run` on changed code also ends at once.

**Slices built, each test seen failing first** (all in `plugins/factory/scripts/autopilot.py`):
1. **What counts as the run's own code (R1).** `own_paths(main)` lists the `sdlc` directories (`scripts/`, `templates/`, `guide/`, `hooks/`, `.claude-plugin/`) and the factory's (`scripts/`, `agents/`, `prompts/`, `.claude-plugin/`), but only where the plugin sits inside the main checkout. For a plugin installed from the marketplace cache it returns nothing.
2. **The hold (R2, R3).** `hold_causes()` adds `touches the code this run runs: <paths> (held whatever guards says: …)`. This applies even with `guards = []`.
3. **Fingerprints at `--begin` (R4, R6).** `--begin` stores a sha256 of every one of those files under `code` in the run's state, which lives in the git common dir, so no tree is written. A run with no `code` key, such as one begun before this change, is never checked.
4. **Ending the run (R5).** When a fingerprint differs, `run_loop()` acts as a cancel does: it starts nothing new and runs `train --cancel` once. `end_reason()` then gives `the plugin's own code changed under the run: <files>`.
5. **Preview (R8).** The *Budgets* section gets one line from a new helper, `own_line()`. The WAIT's question is unchanged.
6. **Docs (R9, R7).** I updated the README (*What it holds* and the budgets paragraph), the autopilot `SKILL.md`, `AGENTS.md`, `_default_guards()`'s docstring, and the docstring of `test_default_guards_hold_the_sensitive_paths`.

**Tests added to `tests/test_autopilot.py`:**
- `test_own_paths_are_the_running_plugins_dirs_inside_main` and `test_own_paths_are_none_for_a_plugin_read_from_outside` (both `portable`): prove R1.
- `test_a_change_to_the_running_code_is_held_whatever_the_guards` and `test_a_change_outside_the_running_code_is_not_held_for_it`: prove R2.
- `test_a_run_never_lands_the_code_it_runs`: proves R3. Before the fix it failed because the change landed.
- `test_begin_fixes_the_running_codes_digests`: proves R4.
- `test_a_run_ends_when_its_code_changes_under_it`: proves R5, including the resumed run.
- `test_a_run_begun_without_digests_runs_as_before`: proves R6.
- `test_preview_names_the_code_the_run_never_lands`: proves R8.
- `test_the_docs_hold_the_running_code_whatever_the_guards`: proves R9.
- R7 holds because every existing autopilot test passes with only the one docstring edited.

I left nothing in `notes.md`.

- DECISION: [default] Leave `__pycache__/` and `*.pyc` out of the code fingerprints (contrary to R4's "every file")? Going ahead with leaving them out.
  - OPTION: skip them — they are bytecode of sources already hashed, and gitignored; a run isn't ended by Python's own cache writes
  - OPTION: hash every file — matches R4 word for word; any step that loads a module rewrites `.pyc` and ends the run
  - WHY: hashing them would end every run at its first step

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_autopilot.py tests/test_modules.py tests/test_windows.py tests/test_skills.py
$ uv run --group dev ruff check plugins/factory/scripts/autopilot.py tests/test_autopilot.py
$ uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py tests/test_autopilot.py
