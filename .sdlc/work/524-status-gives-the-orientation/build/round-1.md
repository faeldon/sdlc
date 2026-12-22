`/sdlc:status` now gives the three-part report in every host, and reads a side file of factory judgment only when the factory is enabled. All five slices are built and uncommitted, with `HEAD` still at `856d6961`.

I ran the full check once. It failed on one test: my `AGENTS.md` edit made the factory paragraph a line too long. I fixed that and reran the affected tests by name, but not the whole suite, so R19 rests on the round's gate.

**Slices**
1. **Factory line (R1, R2).** `status` prints `■ Factory: enabled` as its second line when the factory is enabled. Otherwise it never mentions the factory.
2. **A run with no owed record (R3, R4, R8).** `status`, `--json` and the board all call it stalled, at the step in `runs/step.md`, or `build` if there is none.
3. **The train (R5 to R8).** There is a new `■ Train` section, and `--json` has the same reading as `train`. `run_records.train_members()` does the parsing.
4. **The skill and `factory.md` (R9 to R16).** Step 3 is rewritten, and nit 2026-12-22-8 is covered.
5. **`orienting.md` and the docs (R17, R18).** The orientation's update section now points at status's report for its layout.

**One change outside the spec's design:** R8's test showed that `status`'s own `git status` call could rewrite the git index. `_status_entries()` now runs it with `--no-optional-locks`; other callers of that function get this too.

**What I broke, and which test went red**
- **R1, R2:** flipped the enabled condition. `test_status_says_the_plugin_is_enabled_right_after_its_first_line` and `test_status_without_the_plugin_never_names_it` failed.
- **R3:** stopped honouring a recorded stop or park. `test_stalled_of_leaves_a_run_with_no_owed_record` and `test_a_run_with_no_record_that_moves_is_stalled_nowhere` failed.
- **R4:** stopped `--json` reading the last touch. `test_a_run_killed_before_its_first_record_is_stalled_everywhere` failed. It first failed on a `TypeError`, so I tightened it to fail on its own assertion.
- **R5:** swapped "landed" and "put back". `test_status_prints_the_train_and_json_carries_it` failed.
- **R6:** emptied `--json`'s train. The same test failed.
- **R7:** sorted the train's order. `test_train_members_reads_as_read_train` failed.
- **R8:** made the train reading create the lock file. `test_reading_the_train_writes_nothing` failed. For the stalled reading, `test_reading_a_run_with_no_record_writes_nothing` failed on the index rewrite before I fixed it.
- **R18:** removed "missing owed record" from the factory README. `test_the_readme_names_cores_reads_of_the_factory` failed.
- **R9 to R17, and the rest of R18:** proved by the seven `checks.md` sections, so they needed no broken run.

**`plan.md`:** I added the `git status` change and a fixture change in `tests/test_stage_lifecycle.py`. That fixture had no owed record, so on the board's fixed clock it now counts as stalled.

There are no open decisions, and I left no `notes.md`.

- PERSON: with the factory enabled, run `/sdlc:status` from this worktree's plugin (`claude --plugin-dir`) and check the three parts, a numbered step for everything under Needs you, and land now or wait for a ready change, the maintainer
- PERSON: run the same in a repo without the factory and check the groups are the board's columns, nothing names the factory and `factory.md` is never read, the maintainer
- PERSON: after a context summary in a supervisor session, check the next update has `/sdlc:status`'s layout, the maintainer

## Evidence

```
$ uv run --group dev pytest -q tests/test_status.py tests/test_stalled.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py tests/test_modules.py tests/test_supervisor.py tests/test_prompts.py
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py tests/test_skills.py tests/test_nothing_local.py
$ uv run --quiet --script scripts/sdlc.py accept 524
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ ! git grep -n -e "one thing to do next" -e "one next action" -- README.md docs plugins/factory/README.md
```
