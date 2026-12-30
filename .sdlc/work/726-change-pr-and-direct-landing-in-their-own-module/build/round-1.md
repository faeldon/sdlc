I've moved a change's pull request and its direct landing out of `scripts/closing.py` into the new `scripts/land_change.py`, a pure move, and the full gate passed. Nothing is committed.

## Slices built

**1. The move.** Scripts in `/tmp/b726/` did the split, so no function body was retyped by hand.
- **What moved:** I started from `_close_pr()` and `cmd_pr_check()` and moved every name used only by those two and by each other. That is 100 names; `land_change.py` is 1,995 lines.
- **`closing.py`:** went from 4,769 to 2,878 lines. It keeps no copy or alias of what moved.
- **Prefixes:** each of the 248 reads of a name that stayed in `closing.py` became `sdlc.closing.<name>`. `cmd_close()` calls `sdlc.land_change._close_pr()`, its one call into the new file.
- **Over-long lines:** 13 hand-wrapped `# fmt: skip` lines and one f-string went over 100 columns once the prefix was added, so I rewrapped them. The syntax trees didn't change (the proof below checks this).
- **Comment headers:** where a section's header now belongs to both files, its dashed header line is in both.
- **Where the calls and the seed's list disagreed, the calls decided:**
  - `REMADE` stays in `closing.py`. It is built from `LANDED_VIA`, which the kept `proposed_entry()` reads. Moving it would make `land_change.py` read `sdlc` while it loads; `test_the_modules_read_nothing_while_loading` caught that on the first try.
  - `_step_register()` moves. It sits among close's steps, but only the pull request's finish and the direct finish call it.
- **`sdlc.py`:** gets `_load_land_change()` beside `_load_land_release()`, and `pr-check` calls `land_change.cmd_pr_check()`.

**2. Guards widened to the new file.**
- **`test_modules.py`:** a `land_change` row in each table the other two landing modules have. It is also added to `LANDING_WAYS` (the 100-line cap and the no-name-defined-twice test, each with its own plant) and to the docs-pointer test. I repointed nine git-override keys.
- **`test_skills.py`:** `CORE_SOURCES` takes the new file, with two planted-push rows for it. The two rows that planted into `closing.py` now use functions that stayed there (`_push_plan`, `_step_cleanup`). `_question` is read from its new home.
- **Lifecycle readers:** in the proposal, deploy and stage readers, every rule keyed to `module == "closing"` now covers `land_change` too, and each listed `closing.<moved name>` became `land_change.<name>`.
- **File lists:** the new file is added in `test_sdlc.py`, `test_work_folder.py`, `test_windows.py`, `test_factory_depth.py`, `test_feature_map.py` and `test_pr_reading.py`.
- **`.sdlc/config.toml`:** `[review] sensitive` names it.
- **Stand-ins:** I repointed every one that patches a moved name. The ones whose name is in a variable now go through a small `pr._owner(name)` helper. `test_checkout.py`'s `skipif(hasattr(closing, "_sort_fixups"))` would have skipped silently, and is repointed too.

**3. Docs.**
- `closing.py`'s docstring keeps the landing contract and points to the new file. What only the pull request and the direct landing do moved into `land_change.py`'s docstring.
- `AGENTS.md`: *Modules loaded by path*, the pull request paragraph and the push rule.
- `CONTRIBUTING.md`: a Layout row for the new file.
- `metrics.py`'s and `pr_reading.py`'s docstrings now name the new file where they named `closing.py` for this code. My first rewording of `pr_reading.py` broke a phrase its docstring test pins, which the first gate run caught; the second wording keeps it.

## Each requirement broken on purpose
- **Moved exactly:** `/tmp/b726/prove.py` checks that every old top-level name is in exactly one file and its syntax tree is equal, docstrings included, once the prefixes come off. It also checks that the comments are the old ones, in order. Result: "moved 100 names; stayed 134; faults 0". Setting `GIT_NEEDED` to `(2, 41)` made it fail with `AST GIT_NEEDED`; restored, it passes again.
- **No copy or alias:** planting `_close_pr = None` in `closing.py` turned `test_no_name_is_defined_twice_across_the_landing_ways` red on `('closing.py', '_close_pr')`.
- **Reads go to the right module:** pointing `sdlc.py` back at `closing.cmd_pr_check` turned `test_every_name_read_through_a_core_module_exists` red.
- **`[review] sensitive`:** removing the new file from `.sdlc/config.toml` turned `test_the_landing_code_is_reviewed_in_depth` red (`'light' == 'full'`).
- **Push guard and lifecycle readers:** a planted `_planted(c, h)` in `land_change.py`, pushing and reading `c.state`, turned two tests red:
  - `test_only_the_named_steps_push`, with `[3, 1, 1]`;
  - `test_no_reader_of_the_state_is_left_out`, with "land_change._planted reads the state".
- **100-line cap:** the test plants a 101-line function in each of the four files itself.
- **Old landings finish:** a temporary test, since deleted, ran the base commit's scripts (extracted to `/tmp/b726/base`). They proposed a change, and separately stopped a direct landing after its push. This tree's code then finished both: 2 passed. Making the new `_finish()` refuse turned the first red (`1 == 0`).

Every plant was undone with Edit, and the five guards passed again together (5 passed).

## Tests run
- `test_modules`, `test_feature_map`, `test_sdlc`, `test_skills`, `test_factory_docs`, `test_run_records`, `test_round_gate`, `test_config_resolution`: 1,547 passed.
- `test_pull_request`, `test_record_pull_request`, `test_proposal_lifecycle`: 754 passed, 1 skipped.
- The lifecycle, direct-landing, checkout, register-lands and train tests: 355 passed and 8 failed, all 8 in `test_proposal_lifecycle`. They patched names held in a variable; fixed through `pr._owner()`, and the 754-pass run above includes them.
- Collected test ids: 11,909 before, 11,922 after, with only additions. My first ordering renumbered four push-guard ids; the new rows now come last.

## `notes.md`
- One `- [ ]` line to file: the push guard misses a push written `sdlc._git(c.main, "push", …)`, because its regex wants a bare name as git's first argument. That limit was there before this change, and nothing written today escapes it.
- Findings: why `REMADE` stays and why `_step_register()` moves.

- UNTESTABLE: none

## Evidence

- **Proof script:** `uv run --group dev python /tmp/b726/prove.py /tmp/b726/closing.old.py scripts/closing.py scripts/land_change.py` gave "moved 100 names; stayed 134; faults 0" (exit 0). With `GIT_NEEDED = (2, 41)` it gave "faults 1 / AST GIT_NEEDED" (exit 1).
- **Broken runs:**
  - `pytest tests/test_factory_depth.py::test_the_landing_code_is_reviewed_in_depth tests/test_modules.py::test_every_name_read_through_a_core_module_exists`: 2 failed on their assertions.
  - The defined-twice and lifecycle-reader tests: 2 failed. The push-guard test: 1 failed with `[3, 1, 1]`.
  - All five guards after the restore: 5 passed.
- **Old landings:** `pytest tests/test_zz726_scratch.py`: 2 passed. With `_finish()` broken: 1 failed, 1 passed. Restored: 2 passed, then the file was deleted.
- **Test runs:** the four runs listed under *Tests run* above.
- **Collection:** `pytest --collect-only` diffed before and after: 0 `<` lines, 13 `>` lines.
- **Lint:** `ruff check scripts tests`: all checks passed. `ruff format --check scripts tests`: 245 files already formatted.
- **Doc search:** `git grep` for `closing.py` and each moved name across `AGENTS.md`, `README.md`, `docs/`, `skills/` and the scripts' docstrings. What it found is updated above. The rest is retrospective history, or the trailers in `docs/FEATURES.md` that are still written in `closing.py`.
- **Full gate:** `factory.py check 726`, first run, was red on the remote gate (`test_the_pr_reading_docstring_holds_the_rules`). After the fix, the second run ended "✔ Validation passed".
