I've built all of it: `/sdlc-factory:spec` is retired, and `factory.py rewrite` changes or drops a requirement when the person answers `change R<n> to:` or `drop R<n>`. The full gate passes (7612 passed, 69 skipped, both plugin manifests validate), and the three acceptance checks in `checks.md` pass. Everything is uncommitted.

This reply replaces the last one: the lint-and-module-tests command it cited had only run piped. I reran it unpiped and it passed: ruff clean, 486 tests passed. Ruff's file count moved from 443 to 448 between runs, but the tree has nothing new beyond the removed skill file and the change folder.

## Slices built

1. **The edit.** `rewrite_answers()`, `rewrite_marks()`, `changed_by()`/`dropped_by()` and `rewrite_spec()` sit beside `amend`'s and `move`'s in `factory.py`. `requirement_items()` now reports `dropped`. In `run_state.py`, `_rewrites()` and `_moved_text()` were added, `loop_state()` names `rewrite` after `move` and `amend`, `_amends()` finds `(added by D<n>)` anywhere in an item, and `early_stop()` skips dropped requirements. `rewrite` was added to `STEPS`, `OWED_WRITERS`, `HELP_ORDER`, `run_records.PAUSES`, the README's step table and sweep's tables.
2. **The command.** `cmd_rewrite()`/`cli_rewrite()` work like `cmd_amend()`, and `decided` refuses while `verdicts` names `rewrite`.
3. **Autopilot.** It leaves any blocking line whose first option starts `change R<n> to:` or `drop R<n>` to the person (`AUTOPILOT_REWRITES`), and `build_step()` holds on `rewrite`.
4. **The offer and the skill.** `builder.md` and `prompts/common.md` now offer `change R<n> to: …` (or `drop R<n>`) first and `keep R<n>` second; `follow R<k> over R<n>` is gone. `tests/prompts/direct.txt` was re-recorded. The build skill gained the answer, the `rewrite` step and its `allowed-tools` rule.
5. **Retiring the skill.** The folder is removed. `STARTS` holds `build` alone, and `spec_question()` and the spec branches are gone. So are two refusals no caller can now reach, in `fable_refusals()` (which also lost its `purpose` parameter) and `cmd_seed_start()`. The board's two next steps name `/sdlc-factory:build <id>`, and `metrics.py` has the kept-for-good comment.
6. **The docs.** AGENTS.md, the factory README (including a new paragraph, *A direction that contradicts a requirement changes it*), FEATURES.md, PROCESS.md, REFERENCE.md, the spec-writer's description and `RETIRED_NAMES` are updated.

## Test changes the spec didn't list

- **More `--for spec` tests:** `tests/test_factory_loop.py`'s start table, its behind-the-base test and its Tier 1 spec refusal, and one line of `tests/test_factory_decisions.py`, were removed or narrowed to `build`.
- **`tests/test_surface.py`:**
  - `SKILL_STAGE` is allowed to keep the retired name (R5).
  - `write-spec` now reads as `runs outside a change's sessions`, because its only remaining caller, the build, is supervised.
- **`tests/test_skills.py`:** the build half of the old factory-spec `fresh` test is kept in `test_build_brings_the_change_up_to_date_before_its_spec_writer`.

## Each requirement's broken run

- **R7:** I removed the `decided_by` check in `rewrite_answers()`; `[autopilot]` went red.
- **R8:** I disabled the `rewrite` branch in `loop_state()`; `test_a_decided_rewrite_names_the_rewrite_step` went red (`'review' != 'rewrite'`).
- **R9:** I stopped the block from taking the lines after the item; `[sub-bullet]` went red.
- **R10:** I removed the `~~` around a drop; `test_rewrite_drops_one_requirement_and_keeps_its_number` went red.
- **R11:** I disabled the "already made" check in `_rewrites()`; `test_rewrite_rerun_writes_nothing` went red.
- **R12:**
  - I disabled the moved-to-Verification problem; `[moved]` went red. It first raised `KeyError` on the assertion line, so I changed that assertion to `.get("way")` and it then failed on the assertion.
  - I dropped autopilot's reason from the refusal; `test_rewrite_refuses_and_writes_nothing` went red.
- **R13:**
  - I reverted `_amends()` to `endswith`; `test_changing_an_added_requirement_never_adds_it_again` went red.
  - I blanked a moved requirement's Verification text; `test_move_takes_a_changed_requirements_words` went red.
  - I put the prefix inside the strike; `test_amend_after_a_drop_numbers_past_it` went red (`'R3' == 'R4'`), after I reordered it to check the number first.
  - I took dropped ids out of `early_stop()`; the dropped-untestable test went red.
- **R14:** I disabled the `decided` refusal; `test_decided_waits_for_the_rewrite` went red. I didn't break `test_rewrite_never_trips_the_builder_s_next_session`; it guards the same way `move`'s twin does.
- **R15:** I took `rewrite` out of `build_step()`'s held steps; `[drop R3]` went red.
- **R18:** I took `rewrite` out of PROCESS.md's calls; `test_tell_and_amend_are_on_both_maps` went red.
- **R1, R3, R6, R16, R17:** each went red on its assertion before the code or text existed, but I didn't break them again after they went green.
- **R5:** the metrics tests pass unchanged; it added no code.
- **R2, R4, R19:** proved by `checks.md`.

Every break was restored with Edit and its tests rerun green, and the diff holds no `and False` or `False and`.

**plan.md:** it now records `_moved_text()` living in `run_state.py` (the module-line test requires it), the extra start tests, the surface tests, and `rewrite` joining REFERENCE.md's and the README's lists of who writes `runs/owed.md`. The README's "Three answers change the change" is now "Four". Nothing went into `notes.md`.

- DECISION: [default] When a requirement was changed and then later moved to Verification, the change counts as made if `## Verification` shows its mark (`(changed by D<n>)`), rather than every moved requirement being a stop. Going ahead with this unless told otherwise.
  - OPTION: read the mark on the Verification line — R13's "move of a changed requirement" then never stops the run; a change answered alongside a move of the same requirement, with the move run first, still stops for an edit by hand
  - OPTION: stop on every moved requirement, as R12 reads alone — simpler, but every change followed by a move stops the run for good, and editing by hand can't clear it
  - WHY: R12 read literally contradicts R13; this reading keeps R12's stop for the case it is for
  - REASON: spec

- PERSON: settle `impact: major` at ship, since a skill is removed (spec, Verification), the person

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 517
$ uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev pytest -q tests/test_modules.py tests/test_windows.py -n 1
$ uv run --quiet --script scripts/sdlc.py accept 517
$ ! git grep -nE "sdlc-factory:spec([^-]|$)" -- docs README.md AGENTS.md plugins/factory/README.md plugins/factory/skills plugins/factory/agents plugins/factory/prompts .claude-plugin plugins/factory/.claude-plugin
$ ! git grep -n -- "--for spec" -- plugins docs README.md AGENTS.md tests
$ ! git grep -n "follow R<k> over R<n>" -- plugins docs README.md AGENTS.md tests/prompts
$ ! git grep -nE "Three answers change the change|move\`, \`amend\`, \`upgrade\`, \`restart\`|move, amend, upgrade," -- docs plugins/factory/README.md
```
