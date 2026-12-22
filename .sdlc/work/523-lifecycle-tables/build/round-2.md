All three KEPT changes and all three nits are done, and the work is uncommitted. I ran the touched tests by name; I haven't run the full suite since this rework, so round 1's full run predates these edits.

## Kept changes

- **C1, `docs/PROCESS.md`:** it now says which states are stored:
  - a change's stage, on its `stage:` line
  - a deploy's `deploying`, `stopped` or `waiting`, in its record
  - a train member's `landed` or `ejected`, in the train's file

  The rest, a deploy's `running` included, are worked out on each read. Naming the train member's fields follows the arbiter's note that the deploy record isn't the only one.
- **C2, `docs/CONTRIBUTING.md`:** it states the same facts and ends with "no record gains a field for a table". The guard sentence beside it now says that a step with a guard in a table reads it from there. A command with no guard there (`mark-spec`, `write-spec`, `tell`) still compares the stage itself.
- **C3, `AGENTS.md`:** the tables are now "where their states, moves and guards are declared", with the same exception naming all three commands. I changed the wording, not `mark-spec`'s code.

## Nits

- **Security, `cmd_fresh()`:** it now asks `train_refusal()` just before `fresh_branch()`, so a change live in a train is refused and its branch stays put. No skill's behaviour should change, because the build skill runs `start` first, and that already refuses. I added `fresh` to the factory README's list of commands that refuse, to both docstrings and to `plan.md`.
- **Test, stage guards:** `stage`'s refusal test and the guard loop now run over `STATES`, so a change with no readable stage is covered and must be refused.
- **Test, train lock:** with the train gone and its loop's lock still held, the test now asserts that `train --begin` refuses and writes no train.

I also corrected the docstring of `tests/lifecycles.py`, which made the same "never stored" claim as C1 and C2.

## Broken runs

Each break was put back afterwards.

- **R11, `fresh`:** `test_fresh_never_moves_the_branch_of_a_change_live_in_a_train[live]` is new. It went red before the guard existed, and again with the guard taken out, because the branch had moved.
- **R15, `stage`:** I let a change with no stage through, and `test_stage_makes_only_a_declared_move` went red.
- **R18, guarded steps:** I let no stage through in `_close_refusals()`, `patch_offer()`, `_land_readiness()` and `ready()`, one at a time. `test_a_guarded_step_refuses_every_stage_its_guard_leaves_out` went red for each. My first break of `_land_readiness()` stayed green because a blank `stage:` line reads there as `""`, not `None`; letting both through turned it red.
- **R10, the train's lock:** I dropped `begin` from the lock's refusal, and `test_the_trains_state_is_read_from_its_file_and_its_lock[None]` went red.

## Test runs

- The five lifecycle test files: 129 passed.
- The docs, skills, modules, gate and decisions test files: 1124 passed.
- The acceptance check, `ruff format --check` and `ruff check` pass.
- A search of the docs finds none of the old claims.

There are no decisions to raise, and nothing is left in `notes.md`.

## Evidence

```
$ uv run --group dev pytest -q tests/test_train_lifecycle.py tests/test_stage_lifecycle.py tests/test_lifecycles.py tests/test_deploy_lifecycle.py tests/test_patch_lifecycle.py
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py tests/test_skills.py tests/test_factory_docs.py tests/test_nothing_local.py tests/test_factory_gate.py tests/test_factory_decisions.py
$ uv run --quiet --script scripts/sdlc.py accept 523
$ uv run --group dev ruff format --check .
$ uv run --group dev ruff check .
$ ! git grep -n -e "Nothing but the stage is stored" -e "but a change's stage is stored" -e "never holds a list of its own" -e "no guarded function holds" -- docs AGENTS.md README.md plugins/factory/README.md
```
