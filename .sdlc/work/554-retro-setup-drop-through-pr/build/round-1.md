## Round 1 isn't ready for review: commands run now, and four tests and one acceptance check fail

**The two new test files pass (199 tests) and ruff is clean. But four tests in the existing suites fail, the *Its limits* check fails because `docs/REFERENCE.md` was never edited, and none of the R1–R25 broken-run proofs have been done.** Commands ran this time, though some calls still waited five minutes for a slot and were refused with exit 75. I changed no file in this session, as asked, so the tree is the one the earlier session left.

### What is built
The code appears to cover slices 1 to 6 of `plan.md`: the window, the tables and record file, setup through a pull request, the retrospective, the drop, and what `status` shows. The retro, setup, close and drop skills are edited too, with new `pull-request.md` side files for retro and setup, and `docs/PROCESS.md` has the two lifecycle diagrams. Slice 7 is only partly done: none of `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md` or `AGENTS.md` is changed.

### Tests run, and what failed
- **The two new test files** (`tests/test_record_pull_request.py`, `tests/test_record_lifecycle.py`): 199 passed. Their test names map to R1–R25, plus R8 in the lifecycle file.
- **The existing suites the plan names**, plus the proposal and release lifecycle files: 1975 passed, 4 failed, 1 skipped. I reran the four by name, and each fails for this reason:
  1. `tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills`: line 785 pins retro's side files to `{"insights.md"}`. The new `skills/retro/pull-request.md`, which R25 asks for, isn't in that pin.
  2. `tests/test_retro.py::test_a_retrospective_repeats_no_kept_read`: `retro()` now reads `rev-parse --verify -q refs/heads/main` twice. The second read comes from the new code.
  3. `tests/test_skills.py::test_setup_s_skill_stays_under_its_budget`: `skills/setup/SKILL.md` is 155 lines, over its 150-line budget.
  4. `tests/test_modules.py::test_each_override_is_passed_where_it_is_set`: `GIT_PASSED` lists `("closing.py", "_remake_record"): [("_commit_tree", "env")]`, but the test's walk of the code doesn't find that call.
- **The acceptance checks** (`sdlc.py accept 554`):
  - *pr-check* (R27) passes.
  - *Its limits* (R26) fails: `docs/REFERENCE.md` has no edit, and nothing in `docs/`, `AGENTS.md` or `README.md` names `Sdlc-Counted`, `sdlc-records.json`, `sdlc-retro-` or `refs/sdlc/dropped/`.
- **`sdlc.py drift`** reports nothing: no breaking change and nothing to refresh.

### The broken-run proofs
None was run, for R1 to R25. I had a break planned for each, such as returning `True` from `_record_agreed()` for R10, or dropping `made[:7]` from the branch name for R3. But I was asked to build nothing new, and slots kept refusing commands. R26 and R27 are proved by `checks.md`, and R26's check is the one failing.

### The lists the docs restate
Not done. The docs search depends on the doc edits slice 7 still owes, so the next round should do both together.

### Still owed, for the next round
- Fix the four test failures above: two pins to update, one repeated read to remove, and setup's `SKILL.md` to bring back to 150 lines.
- Write slice 7's doc edits (`docs/REFERENCE.md` *Its limits* and the new way, `docs/CONTRIBUTING.md`, `docs/FEATURES.md`, `AGENTS.md`), so *Its limits* passes.
- Run the R1–R25 broken-run proofs, and search the docs for restated lists.

`plan.md` is unchanged since round 1's one fix, which named the drop function `_close_apart()`. There is no `notes.md`.

### For the person
- FINDING: commands are still refused at times when the machine's slots run short. Three calls in this session each waited five minutes and exited 75, so the next round may be slowed again. D1, "wait and resume later", still stands, and I'm not raising it again.
- PERSON: In a scratch GitHub repo with `land = "pr"` and a protected base branch, take a retrospective and a setup refresh from proposal to finish, and drop a change, as the spec's Verification says, the maintainer
- PERSON: Run `sdlc.py run-cases` for the retro, setup, close and drop skills' cases, the maintainer

The red runs behind the failures above are `uv run --group dev pytest -q tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills tests/test_retro.py::test_a_retrospective_repeats_no_kept_read tests/test_skills.py::test_setup_s_skill_stays_under_its_budget tests/test_modules.py::test_each_override_is_passed_where_it_is_set` (4 failed) and `uv run --quiet --script scripts/sdlc.py accept 554` (exit 1, *Its limits*).

## Evidence

```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" --dist worksteal tests/test_record_pull_request.py tests/test_record_lifecycle.py
$ uv run --group dev ruff check .
$ git status --short
$ uv run --quiet --script scripts/sdlc.py drift
```

## The gate is green now: all seven failures are fixed

The full run passes: 9,316 tests, with 89 skipped. Lint, format and plugin validation pass too, and both `checks.md` sections (R26, R27) pass through `accept`. The shell worked this round, apart from some waits for slots.

**One gap remains.** I didn't break the code for R1–R24 to prove each test can fail; that is still owed. The proof was done only for the two tests I added, both for R25.

### The seven failures, and what I changed
- **`test_stage_lifecycle`, 13 functions flagged as reading a change's stage.** In `closing.py`, any read of `.kind` counts as a close's kind (`shipped` or `dropped`). The record's `.kind` (`retro` or `setup`) tripped that rule. I renamed the attribute to `_RecordPr.of` rather than add an exception to the test, so the rule stays true. The `"kind"` key in the yes's key and in the saved records is unchanged.
- **`test_stage_lifecycle`, `_through_pr`.** It now checks for `"dropped"` as well as `"shipped"`, so I moved it to the `shipped dropped` group.
- **`test_modules`, a missing git-override call.** The override test only follows calls to names in its list, and `_commit_tree` wasn't there. I added it, at the argument position of its `env`.
- **`test_feature_map`.** `Sdlc-Counted` had no feature-map entry, so I added one to `docs/FEATURES.md`.
- **`test_skills`, setup's `SKILL.md` at 155 lines against its limit of 150.** I tightened the lines this change added and merged the two hand-commit code blocks into one, keeping every rule. It is now at 150.
- **`test_retro`, the skills' side files.** Two tests list each skill's side files, and the retro and setup skills now have `pull-request.md`, so I added it to both lists.
- **`test_retro`, a git read asked twice.** `_unmeasured()` read the land setting from the base branch's own config, repeating a git call `load_config()` had already made. It now reads `cfg`, like every other setting the retrospective uses. That only decides one line of the report, and nothing here pushes.

### Also done this round
- **The docs, which round 1 never touched.**
  - `docs/REFERENCE.md`: three paragraphs on the retrospective and setup refresh through a pull request, the retrospective's window and `Sdlc-Counted`, and a drop with no commit. *Its limits* now names only `/sdlc:idea`, `/sdlc:bug` and `/sdlc:triage`, and setup's two passages say how PR mode differs.
  - Smaller edits: `README.md` ("never pushes the base branch"), `/sdlc:drop`'s entry in `FEATURES.md`, and the drop node in `PROCESS.md`.
- **`AGENTS.md`.**
  - I made the three edits approving the spec approved: the new callers of the one forced push, setup's commit, and dropping.
  - Its Architecture section is capped at 400 lines and was at exactly 400 before this change. My first wording reached 407, so I tightened it.
  - Two things you might not expect: I dropped a Retrospectives edit the spec didn't ask for, and to make room I rewrapped the Metrics paragraph with no word changed.
- **Tests for R25** in `test_skills.py`:
  - `test_a_record_s_pull_request_is_looked_for_before_anything_is_drafted`. Broken run: changing `proposal` to `pending` in setup's Step 0 turned it red on its assertion.
  - `test_a_drop_with_no_commit_is_asked_in_the_script_s_words`. Broken run: changing "word for word" to "in your own words" in drop's WAIT turned it red. Both edits were put back, and both tests pass.
- **`plan.md`** records the `of` rename and the change to `_unmeasured()`. I wrote no `notes.md`.

The decision I raised last round, about restarting the Mac to free memory, is moot now: commands run on this machine.

### Before landing
- **R1–R24 still lack their broken runs.** Every test I ran passes, but none of these was broken to see it fail.
- FINDING: `.sdlc/work/554-retro-setup-drop-through-pr/` is untracked on this branch; `HEAD` is `Close 550…`. The gate counted it under `Untracked: 4`, and the landing's commit must take it in.
- PERSON: In a scratch GitHub repo with `land = "pr"` and a protected base branch, take a retrospective and a setup refresh from proposal to finish, and drop a change, as the spec's Verification says, the maintainer
- PERSON: Run `sdlc.py run-cases` for the retro, setup, close and drop skills' cases, the maintainer

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 554
$ uv run --quiet --script scripts/sdlc.py accept 554
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" --dist worksteal tests/test_record_pull_request.py tests/test_record_lifecycle.py
$ uv run --group dev pytest -q -p no:randomly tests/test_skills.py::test_a_drop_with_no_commit_is_asked_in_the_script_s_words tests/test_skills.py::test_a_record_s_pull_request_is_looked_for_before_anything_is_drafted
$ uv run --group dev ruff check .
$ ! git grep -n "setup, a retrospective and a \`Drop\` still commit there" -- README.md docs AGENTS.md
$ ! git grep -n "It never pushes and is never in" -- AGENTS.md docs README.md
```
