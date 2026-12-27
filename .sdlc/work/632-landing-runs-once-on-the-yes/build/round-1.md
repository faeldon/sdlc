# 632 — round 1 build report

The landing now asks one question. The skills' cases (paid runs of the plugin's skill evals) run after its yes, before `train --begin`. Acceptance checks run after `--begin`, so a far-behind change's checks run once, on the tree that gets committed. A case result that the question never showed keeps its change out of the train; the rest of the batch lands. Every cited command was run again on its own in this session and passed. I didn't run the whole suite: with one core it doesn't fit in a 15-minute run, so the round's gate will be its first full run. The work is uncommitted, and `HEAD` is still `750ee5ac`.

## What changed

**The rules, in `landing.py`**
- **`accept_due(root, folder, checks)`** says whether a change's acceptance checks must run before its commit: it has checks, isn't committed yet, and has no current `PASS`. `_land_readiness()` and `train --begin` both call it; neither keeps its own copy (R5).
- **`unseen_cases()` and `cases_unseen()`** compare the results in a change's cases note (failed, hit the environment, inconclusive, skipped) with the lines the last recorded question showed (`LAND_SHOWN`). A missing record, or a change missing from it, counts as unseen. To tell whether cases are due, `--begin` runs preflight only when a result is unseen; `_land_readiness()` already has it.
- **`_land_readiness()`** refuses a change at `stage: test` whose cases gave an unseen result, naming the result and `/sdlc-factory:land <NNN>`. The train's reading ejects it with cause `refusal` (R7).

**`train --begin`, in `train.py`**
- It checks each change's cases before any branch moves. A change with an unseen result is never brought up to date and goes into `left_out` with its result and its way on. `_record_left_out()` now takes a way on for each change; the bring-up refusal keeps its old words (R6).
- If every change is left out, it refuses and names each one with its way on.
- It now always prints `accept`: the live changes whose checks are still due, read after the bring-up (R3).

**The question**
- When any change's cases haven't run yet (in scope, not yet `noted`), the full terms carry one new clause (`CASES_AFTER_SAID`) and the short form one new `⚠` line (`CASES_AFTER_SHORT`). The change's own line says `to run after your yes`. Both totals count only the cases still to run.
- When every change's cases are already noted, the question is word for word what it was (R8).
- A change with cases still to run keeps its `cases` signal, so the batch is never clear and `--by auto` or autopilot never lands it (R9).

**The skill**
- `cases.md` is now one `## Step 3` section.
- Step 1 says to read `cases.md` before Step 3, and nothing runs a case before the question.
- Step 3's order is: cases, `train --begin`, `factory.py accept <NNN>` for each change `accept` names, then `train --run` (R1, R2).
- `allowed-tools` is unchanged.

**Docs**
- **AGENTS.md:** *Writes before a WAIT* now lists ten, without `cases`, and "outside the ten above" follows. This is the policy text the spec flagged.
- **`cmd_cases()`:** its docstring no longer calls it an exception (R10).
- **Factory README and CONTRIBUTING:** both describe the new order and the leave-out rule (R11).
- I searched for other places that restate the old order or the count; there were none. I narrowed the search to drop a pattern that matched an unrelated `setup-commit` line in REFERENCE.md, and now cite it negated (Evidence).

## Tests and what each proves

**In `tests/test_train.py` (new)**
- `test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed[after|before|passing|skipped|unrecorded]` (R6): a failure noted after the question, a `--skip "declined at landing"`, and a failure with no record are left out. The branch isn't moved, nothing is recorded as moved, and the way on is `/sdlc-factory:land 001`, not `/sdlc:ship`. A failure the question showed, or a passing run, stays in and is brought up to date.
- `test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result` (R6).
- `test_a_stale_cases_note_of_a_change_with_no_cases_due_leaves_nothing_out` (R6's "under its cases").
- `test_a_cases_failure_after_begin_is_ejected_never_committed` (R7).
- `test_begin_names_the_checks_still_to_run_after_the_bring_up` and `test_begin_lists_no_check_for_a_change_kept_to_resolve_or_left_out` (R3).
- `test_a_far_behind_changes_checks_run_once_after_begin_and_the_commit_needs_nothing` (R4, bug 2026-12-27-21).
- `test_one_rule_says_whether_a_changes_checks_are_due[True|False]` (R5).

**In `tests/test_land.py` (new)**
- `test_the_question_says_cases_not_yet_run_run_after_the_yes` (R8).
- `test_the_question_is_todays_when_every_changes_cases_are_noted` (R8).
- `test_a_change_with_cases_still_to_run_is_never_clear` (R9).

**Rewritten tests**
- In `tests/test_skills.py`: `test_the_land_skill_runs_cases_after_the_yes` replaces `test_land_runs_the_cases_before_its_question` (R1). `test_land_runs_the_train_unattended` now checks the order cases → `--begin` → `accept` → `--run` (R2). `_land_as_run()` now splices in `cases.md`'s single section ahead of `--begin`.
- Five tests in `tests/test_land.py` that pinned the old wording for cases without a `noted` key now pass `noted: True`, or expect the new wording.
- `test_a_failed_case_is_a_signal_not_a_refusal` now records the person's question with `land-check --asking` before `land --by person`. Without it, R7 correctly refuses.

**Spec mismatch:** R3 asks for "a change not behind whose precheck passed". `_ready()` leaves changes at `stage: test`, where precheck refuses to run, so the test gets its `PASS` from `factory.py accept`. That writes the same record on the same build.

## Proving each test can fail

Each break went in with Edit, the test was run by name and failed on its assertion, then the code was put back with Edit and the test passed again. The diff holds none of the breaks.

- **R1:** I added "Run `factory.py cases <NNN>` before the question" to Step 1. The test failed on "nothing runs a case before the question". Separately, changing Step 1's pointer back to "before the question" failed it on "read `cases.md` before Step 3".
- **R2:** I put `factory.py accept <NNN>` at the head of Step 3's run order. The order assertion failed: `[949, 2441, 180, 3923]`.
- **R3:** I built `accept` from `state["order"]` instead of `train_live(state)`. The kept-or-left-out test failed with `['002-bb'] == []`. Separately, having `accept_due()` read the stale `PASS` (`settled=True`) failed the bring-up test with `['003-cc'] == ['001-aa', '003-cc']`.
- **R4:** The same stale-`PASS` break failed it with `[] == ['001-aa']`.
- **R5:** I replaced the `accept_due()` call in `_land_readiness()` with an inline copy of the rule. Both parameters failed on `('accept' in …) is due`.
- **R6:** Ignoring the record (`seen = set()`) failed `[before]`: the change was left out. Dropping the due check failed the stale-note test: the begin was refused.
- **R7:** I turned off the refusal in `_land_readiness()`. The reading named `commit`.
- **R8:** Turning off the new clause failed the question assertion. Turning off `, to run after your yes` failed the line assertion.
- **R9:** I turned off the `cases` signal. The test failed with `'cases' in []`.
- **R10, R11:** Proved by the `checks.md` sections *Writes before a WAIT* and *Landing docs*, both passing through `sdlc.py accept`.

## Named runs and counts
- The new train tests: 13 passed.
- The new and rewritten land and skill tests: 6 passed.
- `test_skills.py`: 681 passed.
- The retired-phrasing test and the two land skill tests: 3 passed.
- Board tests for begin, left-out and eject: 6 passed.
- Formatting and lint are clean, and both acceptance checks pass.
- Earlier in the round, the module-boundary, Windows, nothing-local, feature-map, short-question and lifecycle tests gave 750 passed and 1 failed. The failure was a bare "its checks" phrasing in the skill; after fixing it, the run above shows that test passing.

## plan.md and notes.md
- `plan.md` is the scaffold the change was opened with. I didn't fill it; a factory build doesn't owe one.
- `notes.md` has one item: when every change is left out, a bring-up refusal doesn't name its change or way on, while a cases refusal does.

- DECISION: [default: spec] Only a result under cases that are due leaves a change out (R6, R7). A stale note on a change whose diff no longer reaches a case is ignored. Going ahead with this unless told otherwise.
  - OPTION: only when due — matches "under its cases"; costs one preflight at `--begin`, and only when an unseen result exists
  - OPTION: any note result — simpler; but a stale failure the question can never show leaves the change out every time, so it never lands
  - WHY: the second option would leave that change stuck for good, since no question could ever show the result
- DECISION: [default: spec] When `--begin` refuses because every change is left out, a cases refusal reads `<NNN-slug>: <reason>: <way on>`, while a bring-up refusal keeps its old words. Going ahead with this unless told otherwise.
  - OPTION: name only the new ones — R6 asks for each to be named with its way on; the existing refusal text is untouched
  - OPTION: name all — reads alike; changes a refusal this change wasn't asked to change
  - WHY: the spec covers only changes left out over their cases

- UNTESTABLE: none
- PERSON: land a batch with skills' cases in scope through `/sdlc-factory:land`, and check that you're asked one question showing "to run after your yes", that the cases run after your yes behind one harness prompt, and that a failing change shows up in `--begin`'s `left_out`, the maintainer
- PERSON: land a far-behind change that has acceptance checks, and check that `--begin` lists it under `brought_up` and `accept`, that `factory.py accept` runs once, and that `train --run` reaches `close` without stopping at `commit`, the maintainer

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_train.py -k "cases_result or every_change_has_an_unseen or stale_cases or after_begin_is_ejected or still_to_run_after or kept_to_resolve_or_left_out or run_once_after_begin or one_rule_says"
$ uv run --group dev pytest -q -n 1 tests/test_land.py::test_the_question_says_cases_not_yet_run_run_after_the_yes tests/test_land.py::test_the_question_is_todays_when_every_changes_cases_are_noted tests/test_land.py::test_a_change_with_cases_still_to_run_is_never_clear tests/test_land.py::test_a_failed_case_is_a_signal_not_a_refusal tests/test_skills.py::test_the_land_skill_runs_cases_after_the_yes tests/test_skills.py::test_land_runs_the_train_unattended
$ uv run --group dev pytest -q -n 1 tests/test_skills.py
$ uv run --group dev pytest -q -n 0 tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing tests/test_skills.py::test_land_runs_the_train_unattended tests/test_skills.py::test_the_land_skill_runs_cases_after_the_yes
$ uv run --group dev pytest -q -n 1 tests/test_board.py -k "left or begin or eject"
$ uv run --group dev ruff format --check plugins/factory/scripts/ tests/test_train.py tests/test_land.py tests/test_skills.py
$ uv run --group dev ruff check plugins/factory/scripts/ tests/test_train.py tests/test_land.py tests/test_skills.py
$ uv run --quiet --script scripts/sdlc.py accept 632
$ ! git diff -- plugins/ | grep -nE '^\+.*(if False|settled=True|seen = set\(\)$|in state\["order"\]:|later = ""$|Run `factory.py cases|order: factory.py accept)'
$ ! git grep -n -i -E "cases.{0,60}before (the|its) question|before (the|its) question.{0,60}cases" -- README.md docs/ plugins/ AGENTS.md scripts/ evals/ .sdlc/*.md
$ ! git grep -n -E "accept.{0,40}before .?train --begin|eleven" -- README.md docs/ plugins/ AGENTS.md
```

# 632 — round 1, gate fix

The gate was red on three tests, none of them in the change's behaviour. All three are fixed, and the tests that failed now pass.

1. **`test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out`**
   - **Cause:** the new `landing.accept_due()` reads a change's stage (`stage: test`), and every function that does must be listed in the stage table.
   - **Fix:** it now sits in `NAMES`'s `test` group, beside `factory._before_commit`.
   - `test_a_function_names_the_stages_its_entry_says` passes with it there, which confirms the source names `test` alone.
2. **`test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses`**
   - **Cause:** `test_a_stale_cases_note_of_a_change_with_no_cases_due_leaves_nothing_out` took a `monkeypatch` argument it never used.
   - **Fix:** I removed the argument.
3. **`test_land.py::test_the_land_skill_runs_accept_only_for_checks_not_passed`** (308 R11)
   - **Cause:** this test pinned the old Step 3 wording, "for a change with `checks` not `passed`", ahead of `factory.py accept <NNN>`.
   - **Fix:** that condition is now `train --begin`'s `accept` list (632 R2, R3), so the test asserts the new rule: Step 3 says `Its accept names each change whose acceptance checks are still to run` before the command, and `A change it doesn't name needs no run here` after it. Its docstring says so.
   - **Proof it can fail:** with that last sentence removed from Step 3, the test failed on its assertion; with the sentence put back, it passes.

`test_stage_lifecycle.py` and `test_suite_shape.py` pass whole (58 tests), as do the gate's three failures and their neighbours (6 tests). Lint is clean. The code under test is unchanged since the round-1 report, so its decisions, `notes.md` and `PERSON` steps stand as they were.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_land.py::test_the_land_skill_runs_accept_only_for_checks_not_passed tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out tests/test_stage_lifecycle.py::test_a_function_names_the_stages_its_entry_says tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses tests/test_train.py::test_a_stale_cases_note_of_a_change_with_no_cases_due_leaves_nothing_out tests/test_skills.py::test_land_runs_the_train_unattended
$ uv run --group dev pytest -q -n 1 tests/test_stage_lifecycle.py tests/test_suite_shape.py
$ uv run --group dev ruff check tests/test_stage_lifecycle.py tests/test_train.py tests/test_land.py
```
