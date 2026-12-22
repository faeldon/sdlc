All five phases of 523 are built and uncommitted in the worktree, and the whole gate passes. There are no open decisions; one step is yours, looking at the diagrams on GitHub.

## Slices
1. **Harness:** `tests/lifecycles.py` holds the checks every lifecycle shares, and `tests/test_lifecycles.py` shows each one failing on a sample. The patch round's tests now use it, with their cells unchanged.
2. **Deploy:** `DEPLOY_LIFECYCLE` and `deploy_state()`; close reads `closes`.
3. **Train:** `TRAIN_LIFECYCLE` and `MEMBER_LIFECYCLE`; `train --begin` reads `begins`, and builds read `builds`.
4. **Stages:** `STAGE_LIFECYCLE`; both `STAGES`, `STARTS`, `HOLDS`, `UPGRADE_FROM` and every guard in R13 read from it.
5. **Docs:** five diagrams under *Lifecycles* in `docs/PROCESS.md`, *The lifecycle tables* in `docs/CONTRIBUTING.md`, and the tables named in `AGENTS.md` and the factory README.

## Guards fixed
These three now refuse something they used to allow:
- **R11:** `start --for build`, `patch` and `restart` refuse a change still live in a landing train.
- **R15:** `factory.py stage` refuses a move the table doesn't declare, and writes nothing.
- **R16:** `sdlc.py ship` refuses a dropped change and names `/sdlc:close`.

Two existing tests, in `test_factory_agent.py` and `test_factory_seed.py`, made moves R15 now refuses. They now go through `build`.

## What I broke, and which test went red
- **R1:** the harness's check for undeclared moves; `test_a_move_not_declared_or_never_seen_is_named`.
- **R2:** an undeclared state in a guard; `test_every_table_is_well_formed`.
- **R3:** `deploy_state()` ignoring the lock; `test_the_state_is_read_from_the_record_and_the_lock[running]`.
- **R4:** a transition removed, then `deployed`'s refusal while running turned off; `test_each_command_makes_its_declared_transitions_and_no_other`.
- **R5:** the `waiting` line of `deploy_line()`; `test_every_reader_says_what_its_cell_does[waiting]`.
- **R6:** a literal list letting `waiting` through; `test_a_close_goes_ahead_only_in_the_states_the_table_lets_it`.
- **R7:** `train_state()` ignoring the lock; the train's moves test and its `[running]` cells.
- **R8:** the `ejected` to none row removed; `test_each_command_makes_a_changes_declared_moves_and_no_other`.
- **R9:** `persons_impact()` skipping the train; the member cells for `landed` and `ejected`.
- **R10:** the `begins` check turned off; `test_a_train_begins_only_in_the_states_the_table_lets_it`.
- **R11:** the refusal turned off in each of the three commands; `test_no_build_starts_on_a_change_live_in_a_train`. It was also red before the fix.
- **R12:** two stages swapped, then a literal list in `sdlc.py`; `test_the_stages_and_their_order_are_the_tables`.
- **R13, R18:** a wrong or shortened stage list put in each guard's code, one at a time; `test_a_guarded_step_refuses_every_stage_its_guard_leaves_out` and `test_no_guard_holds_a_stage_list_of_its_own`.
- **R14:** a `ship` row and a `close` row removed, `restart` sent to the wrong stage, `drop` allowed on a shipped change; `test_each_command_makes_its_declared_moves_and_no_other`. For the by-hand rows, `ship` left out of `STAGES`; `test_vet_accepts_each_move_a_person_makes`.
- **R15:** the refusal turned off; `test_stage_makes_only_a_declared_move`, also red before the fix. A move the factory makes removed; `test_no_move_the_factory_makes_is_refused`.
- **R16:** the refusal turned off; `test_ship_refuses_a_dropped_change`. I wrote this code before its test, so this is the only time it was seen red.
- **R17:** an unlisted reader added, a function naming one stage more, two readers changed, and a stage added to the table. In order: `test_no_function_that_decides_by_a_stage_is_left_out`, `test_a_function_names_the_stages_its_entry_says`, the two changed cells, and `test_every_reader_has_a_cell_for_every_stage`.
- **R19:** an arrow, a heading, a state's text and a table row removed; `test_every_table_is_drawn_in_the_process_doc`.
- **R20:** proved by `checks.md`, *the docs name each table*, so no broken run.
- **R21:** proved by `tests/test_modules.py`, unchanged and passing; I didn't break anything for it.

**One state taken out of each guard in the tables:** every one went red.
- **Stage guards:** `starts`, `holds`, `patches`, `prechecks`, `owes_spec`, `owes_plan`, `lands`, `closes`, and where `restart` and `upgrade` begin. The step follows the table, so I added a test that writes out what each guard allows.
- **Other tables:** the patch round's `lands`, the deploy's `closes` and a train member's `builds`.
- **Exception:** the train's `begins` failed while its fixture was being built, not on an assertion, because no train can then begin.

## Time
- **The four lifecycle files:** 100 tests in 66 s run one after another. The slowest test takes 6.7 s; the stage file alone took about 32 s.
- **Whole suite:** 455 s now, 7,901 passed. I have no clean "before" run; the landing gates of the last three changes took 430 to 481 s, so any growth is within that spread.

## Plan
`plan.md` now names `starts_from()` and `moves_to()`, says `analyze()` reads `closes`, and lists the two edited tests and `README.md`. I left no `notes.md`.

- PERSON: R19: look at the five diagrams in `docs/PROCESS.md` as GitHub renders them, the stages' most of all, the maintainer

## Evidence

```
$ uv run --group dev pytest -q --durations=15 tests/test_patch_lifecycle.py tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py
$ uv run --group dev pytest -q tests/test_lifecycles.py tests/test_feature_map.py tests/test_modules.py tests/test_skills.py
$ uv run --quiet --script scripts/sdlc.py accept 523
$ ! git grep -n "patch round's states" -- docs AGENTS.md README.md plugins/factory/README.md
$ git grep -n "_LIFECYCLE" -- docs AGENTS.md README.md plugins/factory/README.md
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 523
```
